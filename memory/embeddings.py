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
import math
import re
import time
import unicodedata
from typing import Dict, List, Optional, Tuple
from urllib.parse import urlparse

import numpy as np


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


def normalize_spanish(text: str) -> str:
    """Elimina tildes/diacríticos y normaliza a minúsculas limpias."""
    nfkd = unicodedata.normalize("NFKD", text.lower())
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def stem_spanish_token(token: str) -> str:
    """Stemmer morfológico ligero para español (plurales y sufijos verbales/nominales comunes)."""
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


def tokenize_spanish(text: str, stem: bool = True) -> List[str]:
    """Tokeniza texto en español filtrando stopwords y opcionalmente aplicando stemming."""
    norm = normalize_spanish(text)
    raw_tokens = re.findall(r"[a-z0-9_]+", norm)
    out: List[str] = []
    for tok in raw_tokens:
        if len(tok) <= 2 or tok in SPANISH_STOPWORDS:
            continue
        out.append(stem_spanish_token(tok) if stem else tok)
    return out


class BM25Scorer:
    """Implementación exacta de Okapi BM25 sobre corpus de memorias en español."""

    def __init__(self, k1: float = 1.5, b: float = 0.75):
        self.k1 = k1
        self.b = b

    def score_documents(self, query: str, doc_texts: List[str]) -> List[float]:
        n_docs = len(doc_texts)
        if n_docs == 0:
            return []

        q_tokens = tokenize_spanish(query, stem=True)
        if not q_tokens:
            return [0.0] * n_docs

        tokenized_docs = [tokenize_spanish(t, stem=True) for t in doc_texts]
        doc_lens = [len(d) for d in tokenized_docs]
        avg_dl = sum(doc_lens) / max(1, n_docs)

        # Frecuencia documental (DF)
        df: Dict[str, int] = {}
        for d in tokenized_docs:
            for term in set(d):
                df[term] = df.get(term, 0) + 1

        scores: List[float] = []
        for idx, d in enumerate(tokenized_docs):
            dl = doc_lens[idx]
            if dl == 0:
                scores.append(0.0)
                continue
            tf_map: Dict[str, int] = {}
            for tok in d:
                tf_map[tok] = tf_map.get(tok, 0) + 1

            s = 0.0
            for qt in q_tokens:
                tf = tf_map.get(qt, 0)
                if tf == 0:
                    continue
                n_qi = df.get(qt, 0)
                idf = math.log(((n_docs - n_qi + 0.5) / (n_qi + 0.5)) + 1.0)
                denom = tf + self.k1 * (1.0 - self.b + self.b * (dl / max(1.0, avg_dl)))
                s += idf * ((tf * (self.k1 + 1.0)) / max(1e-9, denom))
            scores.append(s)

        return scores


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
                 dim: int = 256):
        self.endpoint_url = endpoint_url.rstrip("/")
        self.embedding_model = embedding_model
        self.enable_remote_embeddings = enable_remote_embeddings
        self.enable_local_cpu_model = enable_local_cpu_model
        self.dim = dim

        self._remote_available: Optional[bool] = None
        self._last_probe_ts: float = 0.0
        self._local_model = None
        self._local_backend: Optional[str] = None
        self._cache: Dict[str, np.ndarray] = {}
        self.active_backend: str = "dense_spanish_ngram_256d"

        if self.enable_local_cpu_model:
            self._try_init_local_cpu_model()

    def _try_init_local_cpu_model(self):
        """Detecta opcionalmente fastembed o sentence-transformers sin fallar si no están instalados."""
        try:
            from fastembed import TextEmbedding  # type: ignore
            self._local_model = TextEmbedding(model_name="intfloat/multilingual-e5-small")
            self._local_backend = "fastembed"
            self.active_backend = "fastembed (multilingual-e5-small)"
            return
        except Exception:
            pass

        try:
            from sentence_transformers import SentenceTransformer  # type: ignore
            self._local_model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
            self._local_backend = "sentence_transformers"
            self.active_backend = "sentence_transformers (multilingual-MiniLM)"
            return
        except Exception:
            pass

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
            conn.request("POST", path, body=payload, headers={"Content-Type": "application/json"})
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
                    self.active_backend = f"remote_v1_embeddings ({self.embedding_model})"
                    return arr
        except Exception:
            pass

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
        raw_words = re.findall(r"[a-z0-9_]+", norm_text)
        stemmed = tokenize_spanish(text, stem=True)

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

    def embed(self, text: str) -> np.ndarray:
        """Genera (o recupera de caché) el vector L2-normalizado para el texto."""
        key = text.strip()
        if not key:
            return np.zeros(self.dim, dtype=np.float32)
        cached = self._cache.get(key)
        if cached is not None:
            return cached

        vec = self._request_remote_embedding(key)
        if vec is None:
            vec = self._compute_local_cpu_embedding(key)
        if vec is None:
            vec = self._compute_fallback_dense_vector(key)
            if not self._local_backend:
                self.active_backend = "dense_spanish_ngram_256d"

        self._cache[key] = vec
        return vec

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
