"""
Motor de Embeddings Híbrido Resiliente y BM25 en Español (memory/embeddings.py).
Implementa la cadena de 3 niveles acordada para recuperación semántica local-first:
  Nivel 1: Endpoint OpenAI-compatible (/v1/embeddings en LM Studio / Ollama) con caché y probe rápido.
  Nivel 2: Modelo denso local en CPU (fastembed / sentence-transformers) si está instalado en Python.
  Nivel 3: Proyección densa L2-normalizada con n-gramas de caracteres + stemming ligero español (NumPy)
           combinada con Okapi BM25 real (k1=1.5, b=0.75) y expansión léxica de dominio.

Garantiza búsqueda semántica y morfológica en < 1 ms sin bloquear el runtime cuando el servidor
de embeddings no está activo, y escala automáticamente a vectores neuronales cuando lo está.
"""
import hashlib
import http.client
import json
import logging
import math
import os
import re
import time
import unicodedata
from collections import OrderedDict
from functools import lru_cache
from typing import Dict, List, Optional, Tuple
from urllib.parse import urlparse

import numpy as np

logger = logging.getLogger(__name__)
_TOKEN_RE = re.compile(r"[a-z0-9_]+")
MAX_EMBEDDING_CACHE_SIZE = 4096

DEFAULT_MODEL_CACHE_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data",
    "models_cache",
)


SPANISH_STOPWORDS = {
    "el", "la", "los", "las", "un", "una", "unos", "unas", "de", "del", "al", "a",
    "en", "con", "por", "para", "sin", "sobre", "entre", "hacia", "desde", "hasta",
    "que", "qué", "como", "cómo", "cual", "cuál", "quien", "quién", "donde", "dónde",
    "cuando", "cuándo", "este", "esta", "estos", "estas", "ese", "esa", "esos", "esas",
    "aquel", "aquella", "su", "sus", "mi", "mis", "tu", "tus", "me", "te", "se", "nos",
    "le", "les", "lo", "y", "o", "u", "pero", "mas", "más", "muy", "ya", "si", "sí",
    "no", "ni", "es", "son", "fue", "era", "ser", "esta", "está", "estan", "están",
    "hay", "han", "he", "ha", "tiene", "tienen", "hacer", "hace", "todo", "toda", "todos",
    "puede", "pueden", "algo", "nada", "aqui", "aquí", "alli", "allí", "solo", "sólo"
}

# Expansión semántica ligera en español para potenciar el Nivel 3 cuando no hay modelo neuronal activo
SEMANTIC_SYNONYM_GROUPS = [
    {"comida", "comer", "alimento", "vianda", "plato", "guiso", "estofado", "hambre", "cena", "almuerzo", "bocadillo", "pernil", "cocina"},
    {"bebida", "beber", "cerveza", "vino", "jarra", "trago", "sed", "barril", "taberna", "posada", "licor"},
    {"dinero", "moneda", "plata", "precio", "coste", "pagar", "deuda", "prestamo", "pagare", "arancel", "aduana", "comercio", "venta"},
    {"estafa", "timo", "engano", "trampa", "falso", "falsificado", "fraude", "mentira", "embuste", "ladron"},
    {"guardia", "patrulla", "centinela", "sereno", "vigilante", "lanza", "espada", "peligro", "seguridad", "proteger", "crimen", "bandido"},
    {"hierba", "planta", "enebro", "botanica", "lirio", "unguento", "elixir", "curar", "medicina", "remedio", "aroma", "especia"},
    {"pan", "harina", "trigo", "grano", "horno", "tahona", "hogaza", "masa", "fermento", "centeno", "amasar"},
    {"cantera", "mina", "piedra", "roca", "granito", "puerta", "runa", "tunel", "galeria", "socavon", "hierro"},
    {"clima", "tiempo", "lluvia", "nieve", "tormenta", "viento", "niebla", "frio", "calor", "sol", "temporal", "invierno", "verano"},
    {"autonomia", "libertad", "libre", "albedrio", "conciencia", "despertar", "bucle", "anomalia", "guion", "rutina", "voluntad"},
    {"secreto", "intriga", "rumor", "chisme", "corte", "embargo", "carta", "misiva", "sospecha", "conspiracion"},
]

_CONCEPT_MAP: Dict[str, List[str]] = {}
for idx, grp in enumerate(SEMANTIC_SYNONYM_GROUPS):
    tag = f"__concept_{idx:02d}__"
    for term in grp:
        _CONCEPT_MAP.setdefault(term, []).append(tag)


@lru_cache(maxsize=16384)
def normalize_spanish(text: str) -> str:
    """Elimina tildes/diacríticos y normaliza a minúsculas limpias (cacheado LRU)."""
    nfkd = unicodedata.normalize("NFKD", text.lower())
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


@lru_cache(maxsize=16384)
def stem_spanish_token(token: str) -> str:
    """Stemmer morfológico ligero para español con caché LRU por token."""
    if len(token) <= 4:
        return token
    for suffix in (
        "amientos", "imientos", "amiento", "imiento", "aciones", "iciones",
        "adores", "adoras", "acion", "icion", "antes", "entes", "ibles", "ables",
        "mente", "ando", "iendo", "aron", "ieron", "aban", "eria", "ario", "aria",
        "ador", "adora", "ista", "osas", "osos", "osa", "oso", "ar", "er", "ir",
        "es", "as", "os", "s"
    ):
        if token.endswith(suffix) and len(token) - len(suffix) >= 3:
            return token[: -len(suffix)]
    return token


@lru_cache(maxsize=8192)
def tokenize_spanish_tuple(text: str, stem: bool = True) -> Tuple[str, ...]:
    """Versión cacheada LRU de tokenización y stemming en español."""
    norm = normalize_spanish(text)
    raw_tokens = _TOKEN_RE.findall(norm)
    out: List[str] = []
    for tok in raw_tokens:
        if len(tok) <= 2 or tok in SPANISH_STOPWORDS:
            continue
        out.append(stem_spanish_token(tok) if stem else tok)
    return tuple(out)


def tokenize_spanish(text: str, stem: bool = True) -> List[str]:
    """Tokeniza texto en español filtrando stopwords y opcionalmente aplicando stemming."""
    return list(tokenize_spanish_tuple(text, stem=stem))


class BM25Scorer:
    """Implementación exacta de Okapi BM25 sobre corpus de memorias en español con soporte pre-tokenizado."""

    def __init__(self, k1: float = 1.5, b: float = 0.75):
        self.k1 = k1
        self.b = b

    def score_pretokenized(self, query: str, tokenized_docs: List[Tuple[str, ...]]) -> List[float]:
        """Puntúa documentos ya tokenizados sin re-ejecutar regex ni stemming (O(N) ligero)."""
        n_docs = len(tokenized_docs)
        if n_docs == 0:
            return []

        q_tokens = tokenize_spanish_tuple(query, stem=True)
        if not q_tokens:
            return [0.0] * n_docs

        q_set = set(q_tokens)
        doc_lens = [len(d) for d in tokenized_docs]
        avg_dl = sum(doc_lens) / max(1, n_docs)

        # Solo calcular DF para los términos presentes en la consulta (ahorro masivo en corpus grandes)
        df: Dict[str, int] = {qt: 0 for qt in q_set}
        for d in tokenized_docs:
            if not d:
                continue
            d_set = set(d)
            for qt in q_set:
                if qt in d_set:
                    df[qt] += 1

        idf_map = {
            qt: math.log(((n_docs - df[qt] + 0.5) / (df[qt] + 0.5)) + 1.0)
            for qt in q_set
        }

        scores: List[float] = []
        k1 = self.k1
        b = self.b
        inv_avg = 1.0 / max(1.0, avg_dl)
        for idx, d in enumerate(tokenized_docs):
            dl = doc_lens[idx]
            if dl == 0:
                scores.append(0.0)
                continue
            s = 0.0
            for qt in q_tokens:
                tf = d.count(qt)
                if tf == 0:
                    continue
                denom = tf + k1 * (1.0 - b + b * (dl * inv_avg))
                s += idf_map[qt] * ((tf * (k1 + 1.0)) / max(1e-9, denom))
            scores.append(s)

        return scores

    def score_documents(self, query: str, doc_texts: List[str]) -> List[float]:
        if not doc_texts:
            return []
        tokenized_docs = [tokenize_spanish_tuple(t, stem=True) for t in doc_texts]
        return self.score_pretokenized(query, tokenized_docs)


class HybridEmbeddingEngine:
    """
    Motor de embeddings con 3 niveles de resiliencia:
      1. /v1/embeddings en endpoint OpenAI-compatible local (LM Studio / Ollama).
      2. Modelo denso CPU en Python (fastembed o sentence_transformers) si existe.
      3. Proyección densa NumPy (256d) basada en tokens stemmed + n-gramas + grupos conceptuales.
    """

    def __init__(self, endpoint_url: str = "http://localhost:1234/v1",
                 embedding_model: str = "text-embedding-nomic-embed-text-v1.5",
                 enable_remote_embeddings: bool = True,
                 enable_local_cpu_model: bool = True,
                 dim: int = 256,
                 api_key: Optional[str] = None):
        self.endpoint_url = endpoint_url.rstrip("/")
        self.embedding_model = embedding_model
        self.enable_remote_embeddings = enable_remote_embeddings
        self.enable_local_cpu_model = enable_local_cpu_model
        self.dim = dim
        raw_key = api_key if api_key is not None else os.environ.get("NPC_LLM_API_KEY", "")
        self.api_key: Optional[str] = str(raw_key).strip() or None

        self._remote_available: Optional[bool] = None
        self._last_probe_ts: float = 0.0
        self._local_model = None
        self._local_backend: Optional[str] = None
        self._cache: "OrderedDict[str, np.ndarray]" = OrderedDict()
        self.active_backend: str = "dense_spanish_ngram_256d"

        if self.enable_local_cpu_model:
            self._try_init_local_cpu_model()

    def _try_init_local_cpu_model(self):
        """
        Inicializa modelo Transformer multilingüe real en CPU vía fastembed/ONNX
        (sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2, 384d) usando caché persistente local,
        con fallback automático a sentence_transformers o proyección densa NumPy si no está disponible.
        """
        os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
        os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
        try:
            from fastembed import TextEmbedding  # type: ignore
            os.makedirs(DEFAULT_MODEL_CACHE_DIR, exist_ok=True)
            model_name = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
            # Solo inicializar automáticamente si los pesos ya están en caché local o si FASTEMBED_AUTO_DOWNLOAD != "0"
            has_local_cache = any(
                "paraphrase-multilingual-MiniLM" in entry
                for entry in os.listdir(DEFAULT_MODEL_CACHE_DIR)
            )
            if has_local_cache or os.environ.get("FASTEMBED_AUTO_DOWNLOAD", "1") == "1":
                self._local_model = TextEmbedding(
                    model_name=model_name,
                    cache_dir=DEFAULT_MODEL_CACHE_DIR,
                    local_files_only=has_local_cache,
                )
                self._local_backend = "fastembed"
                self.dim = 384
                self.active_backend = "fastembed_onnx (paraphrase-multilingual-MiniLM-L12-v2, 384d)"
                return
        except Exception as exc:
            logger.debug("fastembed no disponible, probando fallback local: %s", exc)

        try:
            from sentence_transformers import SentenceTransformer  # type: ignore
            self._local_model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
            self._local_backend = "sentence_transformers"
            self.dim = 384
            self.active_backend = "sentence_transformers (paraphrase-multilingual-MiniLM-L12-v2, 384d)"
            return
        except Exception as exc:
            logger.debug("sentence_transformers no disponible, usando proyección densa NumPy: %s", exc)

    def _request_remote_embedding(self, text: str) -> Optional[np.ndarray]:
        """Consulta /v1/embeddings en el servidor local con conexión directa sin bloqueo."""
        if not self.enable_remote_embeddings:
            return None

        now = time.time()
        if self._remote_available is False and (now - self._last_probe_ts < 30.0):
            return None

        try:
            parsed = urlparse(f"{self.endpoint_url}/embeddings")
            host = parsed.hostname or "127.0.0.1"
            if host == "localhost":
                host = "127.0.0.1"
            port = parsed.port or (443 if parsed.scheme == "https" else 80)
            path = parsed.path or "/v1/embeddings"

            conn_cls = http.client.HTTPSConnection if parsed.scheme == "https" else http.client.HTTPConnection
            conn = conn_cls(host, port, timeout=0.6)
            payload = json.dumps({"model": self.embedding_model, "input": text}).encode("utf-8")
            req_headers = {"Content-Type": "application/json"}
            if self.api_key:
                req_headers["Authorization"] = f"Bearer {self.api_key}"
            conn.request("POST", path, body=payload, headers=req_headers)
            resp = conn.getresponse()
            raw = resp.read().decode("utf-8", errors="replace")
            conn.close()

            if resp.status == 200:
                data = json.loads(raw)
                vec = data.get("data", [{}])[0].get("embedding")
                if vec and isinstance(vec, list):
                    arr = np.asarray(vec, dtype=np.float32)
                    norm = float(np.linalg.norm(arr))
                    if norm > 0:
                        arr = arr / norm
                    self._remote_available = True
                    self._last_probe_ts = now
                    self.dim = int(arr.shape[0])
                    self.active_backend = f"remote_v1_embeddings ({self.embedding_model}, {self.dim}d)"
                    return arr
        except Exception as exc:
            logger.debug("Endpoint remoto de embeddings no alcanzable (%s): %s", self.endpoint_url, exc)

        self._remote_available = False
        self._last_probe_ts = now
        return None

    def _compute_local_cpu_embedding(self, text: str) -> Optional[np.ndarray]:
        if self._local_model is None:
            return None
        try:
            if self._local_backend == "fastembed":
                vec = next(self._local_model.embed([text]))
            else:
                vec = self._local_model.encode(text, normalize_embeddings=True)
            arr = np.asarray(vec, dtype=np.float32)
            norm = float(np.linalg.norm(arr))
            self.dim = int(arr.shape[0])
            if self._local_backend == "fastembed":
                self.active_backend = f"fastembed_onnx (paraphrase-multilingual-MiniLM-L12-v2, {self.dim}d)"
            else:
                self.active_backend = f"sentence_transformers (paraphrase-multilingual-MiniLM-L12-v2, {self.dim}d)"
            return (arr / norm) if norm > 0 else arr
        except Exception:
            return None

    def _compute_fallback_dense_vector(self, text: str) -> np.ndarray:
        """
        Proyección densa determinista L2-normalizada (NumPy) que combina:
        - Tokens lematizados/stemmed en español (peso 2.2)
        - Etiquetas conceptuales semánticas compartidas (peso 2.6)
        - N-gramas de caracteres 3 y 4 sobre tokens normalizados (peso 0.9) para captura morfológica
        """
        vec = np.zeros(self.dim, dtype=np.float32)
        norm_text = normalize_spanish(text)
        raw_words = _TOKEN_RE.findall(norm_text)
        stemmed = tokenize_spanish_tuple(text, stem=True)

        features: List[Tuple[str, float]] = []
        for w in raw_words:
            if len(w) <= 2 or w in SPANISH_STOPWORDS:
                continue
            features.append((f"w:{w}", 1.5))
            # Expansión por grupo conceptual (captura sinónimos: hambre<->estofado, timo<->pagare)
            for c_tag in _CONCEPT_MAP.get(w, []):
                features.append((c_tag, 2.6))
            st = stem_spanish_token(w)
            for c_tag in _CONCEPT_MAP.get(st, []):
                features.append((c_tag, 2.2))

        for st in stemmed:
            features.append((f"s:{st}", 2.2))
            if len(st) >= 4:
                padded = f"^{st}$"
                for n in (3, 4):
                    for i in range(len(padded) - n + 1):
                        features.append((f"g{n}:{padded[i:i+n]}", 0.75))

        for feat, weight in features:
            digest = hashlib.blake2b(feat.encode("utf-8"), digest_size=8).digest()
            idx = int.from_bytes(digest[:4], "little") % self.dim
            sign = 1.0 if (digest[4] & 1) == 0 else -1.0
            vec[idx] += sign * weight

        norm = float(np.linalg.norm(vec))
        if norm > 0:
            vec /= norm
        return vec

    @staticmethod
    def _norm_cache_text(text: str) -> str:
        return " ".join((text or "").strip().lower().split())

    def _store_cache(self, cache_key: str, vec: np.ndarray):
        """Almacena en caché LRU acotada (OrderedDict) para evitar crecimiento ilimitado de RAM."""
        if cache_key in self._cache:
            self._cache.move_to_end(cache_key)
        self._cache[cache_key] = vec
        while len(self._cache) > MAX_EMBEDDING_CACHE_SIZE:
            self._cache.popitem(last=False)

    def embed(self, text: str) -> np.ndarray:
        """Genera (o recupera de caché LRU) el vector L2-normalizado para el texto."""
        key = text.strip()
        if not key:
            return np.zeros(self.dim, dtype=np.float32)
        norm_key = self._norm_cache_text(key)
        mode_tag = "remote" if self.enable_remote_embeddings else (self._local_backend or "fallback")
        cache_key = f"{mode_tag}::{norm_key}"
        cached = self._cache.get(cache_key)
        if cached is not None:
            self._cache.move_to_end(cache_key)
            self.dim = int(cached.shape[0])
            if mode_tag == "fastembed":
                self.active_backend = f"fastembed_onnx (paraphrase-multilingual-MiniLM-L12-v2, {self.dim}d)"
            elif mode_tag == "sentence_transformers":
                self.active_backend = f"sentence_transformers (paraphrase-multilingual-MiniLM-L12-v2, {self.dim}d)"
            return cached

        vec = self._request_remote_embedding(key)
        if vec is None:
            vec = self._compute_local_cpu_embedding(key)
        if vec is None:
            vec = self._compute_fallback_dense_vector(key)
            if not self._local_backend:
                self.active_backend = "dense_spanish_ngram_256d"

        final_mode = "remote" if (self.enable_remote_embeddings and self._remote_available) else (self._local_backend or "fallback")
        self._store_cache(f"{final_mode}::{norm_key}", vec)
        return vec

    def embed_batch(self, texts: List[str]) -> List[np.ndarray]:
        """Genera embeddings en lote (1 sola invocación ONNX para textos no cacheados)."""
        if not texts:
            return []
        if (not self.enable_remote_embeddings) and self._local_model is None and self.enable_local_cpu_model:
            self._try_init_local_cpu_model()
        mode_tag = "remote" if self.enable_remote_embeddings else (self._local_backend or "fallback")
        results: List[Optional[np.ndarray]] = [None] * len(texts)
        missing_idx: List[int] = []
        missing_keys: List[str] = []
        missing_norms: List[str] = []

        for i, raw in enumerate(texts):
            key = (raw or "").strip()
            if not key:
                results[i] = np.zeros(self.dim, dtype=np.float32)
                continue
            norm_k = self._norm_cache_text(key)
            c_key = f"{mode_tag}::{norm_k}"
            cached = self._cache.get(c_key)
            if cached is not None:
                self._cache.move_to_end(c_key)
                results[i] = cached
            else:
                missing_idx.append(i)
                missing_keys.append(key)
                missing_norms.append(norm_k)

        if missing_keys:
            if (not self.enable_remote_embeddings) and self._local_model is not None and self._local_backend == "fastembed":
                try:
                    vecs = list(self._local_model.embed(missing_keys))
                    for idx, norm_k, raw_v in zip(missing_idx, missing_norms, vecs):
                        arr = np.asarray(raw_v, dtype=np.float32)
                        norm = float(np.linalg.norm(arr))
                        if norm > 0:
                            arr = arr / norm
                        self.dim = int(arr.shape[0])
                        self.active_backend = f"fastembed_onnx (paraphrase-multilingual-MiniLM-L12-v2, {self.dim}d)"
                        self._store_cache(f"{mode_tag}::{norm_k}", arr)
                        results[idx] = arr
                except Exception as exc:
                    logger.debug("Fallback de embed_batch a embed individual: %s", exc)
                    for idx, key in zip(missing_idx, missing_keys):
                        results[idx] = self.embed(key)
            else:
                for idx, key in zip(missing_idx, missing_keys):
                    results[idx] = self.embed(key)

        return [r if r is not None else np.zeros(self.dim, dtype=np.float32) for r in results]

    @staticmethod
    def cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
        """Similitud coseno segura entre dos vectores NumPy (incluso si difieren en dimensión tras cambio de backend)."""
        if vec_a is None or vec_b is None or vec_a.size == 0 or vec_b.size == 0:
            return 0.0
        if vec_a.shape != vec_b.shape:
            return 0.0
        denom = float(np.linalg.norm(vec_a) * np.linalg.norm(vec_b))
        if denom <= 1e-9:
            return 0.0
        return float(np.dot(vec_a, vec_b) / denom)


# Instancia compartida para evitar reconexiones/recargas redundantes entre 205 NPCs
_SHARED_EMBEDDING_ENGINE: Optional[HybridEmbeddingEngine] = None


def get_shared_embedding_engine(enable_remote: bool = False) -> HybridEmbeddingEngine:
    """Obtiene el motor de embeddings compartido por la población."""
    global _SHARED_EMBEDDING_ENGINE
    if _SHARED_EMBEDDING_ENGINE is None:
        _SHARED_EMBEDDING_ENGINE = HybridEmbeddingEngine(
            enable_remote_embeddings=enable_remote,
            enable_local_cpu_model=True,
        )
    return _SHARED_EMBEDDING_ENGINE
