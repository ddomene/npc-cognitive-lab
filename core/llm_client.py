"""
Módulo de Integración con LLM Local: LM Bionic (Modelo Gemma / Open-Weights).
Proporciona:
1. Ensamblador de Prompts Cognitivos: inyecta estado afectivo PAD, rol, hogar, oficio,
   Teoría de la Mente (ToM), aficiones y valores existenciales, evitando clonaciones y lore-dumping.
2. Detección Dinámica de Modelos (/v1/models) y Conmutación en Caliente (Hot-Swapping).
3. Benchmark Empírico: medición de latencia (ms), velocidad (Tokens/s), tokens generados y calidad FACS.
4. Soporte Multi-Turno con Historial Conversacional: evita amnesia inmediata y saludos repetitivos.
5. Resiliencia y Fallback Determinista: si LM Bionic no está en ejecución o supera el timeout,
   recurre de forma invisible al motor cognitivo heurístico.
"""
from typing import Dict, Any, Optional, Callable, List, Tuple
import http.client
import json
import logging
import os
import re
import threading
import urllib.request
import urllib.error
from urllib.parse import urlparse
import time
from memory.memory_tools import MemoryToolExecutor

logger = logging.getLogger(__name__)


def call_structured_json(llm_client: Any, prompt: str, max_tokens: int = 280,
                         task_type: str = "structured_json",
                         system_prompt: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """
    Invoca `llm_client.request_structured_json(...)` pasando `task_type` para el enrutador dual,
    con degradación segura a la firma clásica `(prompt, max_tokens=...)` para mocks/clientes legados.
    """
    if not llm_client or not hasattr(llm_client, "request_structured_json"):
        return None
    try:
        if system_prompt is not None:
            return llm_client.request_structured_json(
                prompt, system_prompt=system_prompt, max_tokens=max_tokens, task_type=task_type
            )
        return llm_client.request_structured_json(prompt, max_tokens=max_tokens, task_type=task_type)
    except TypeError:
        return llm_client.request_structured_json(prompt, max_tokens=max_tokens)

class LMBionicClient:
    """
    Cliente avanzado para interactuar con LM Bionic y endpoints locales OpenAI-compatibles.
    Soporta conmutación en caliente de modelos y telemetría de inferencia multi-turno.
    """

    DEFAULT_CATALOG = [
        {"id": "google/gemma-4-e2b", "name": "Google Gemma 4 E2B (Primario S2/Diálogo)", "size": "2B", "tier": "primary", "context_window": 8192, "recommended": True},
        {"id": "qwen3.5-2b", "name": "Qwen 3.5 2B (Primario/Rápido Multilingüe)", "size": "2B", "tier": "primary", "context_window": 8192, "recommended": True},
        {"id": "liquid/lfm3-1.7b", "name": "Liquid LFM3 1.7B (Rápido JSON/Secundario)", "size": "1.7B", "tier": "fast", "context_window": 8192, "recommended": True},
        {"id": "lfm3-1.7b", "name": "LFM3 1.7B (Alias Rápido)", "size": "1.7B", "tier": "fast", "context_window": 8192, "recommended": True},
        {"id": "google/gemma-4-e4b", "name": "Google Gemma 4 E4B", "size": "4B", "tier": "primary", "context_window": 8192, "recommended": True},
        {"id": "gemma-4-e2b", "name": "Gemma 4 E2B (Alias)", "size": "2B", "tier": "primary", "context_window": 8192, "recommended": True},
        {"id": "gemma-2-2b-it", "name": "Gemma 2 2B Instruct", "size": "2B", "tier": "primary", "context_window": 8192, "recommended": True},
        {"id": "llama-3.2-3b-instruct", "name": "Llama 3.2 3B Instruct", "size": "3B", "tier": "primary", "context_window": 8192, "recommended": True},
        {"id": "mistral-7b-instruct-v0.3", "name": "Mistral 7B Instruct v0.3", "size": "7B", "tier": "primary", "context_window": 8192, "recommended": False}
    ]

    FAST_TASK_TYPES = {
        "secondary_speaker",
        "general_room_secondary",
        "npc_dialogue",
        "structured_json",
        "expel_reflection",
        "book_ingestion",
        "tom_nli",
        "background_summary",
        "science_classify",
        "science_variation",
    }

    PRIMARY_TASK_TYPES = {
        "direct",
        "direct_whisper",
        "general_room_primary",
        "primary_speaker",
        "system2_deep",
        "dreaming",
        "benchmark_test",
        "science_hypothesis",
        "science_contradiction",
        "science_invention_design",
    }

    def __init__(self, endpoint_url: str = "http://localhost:1234/v1",
                 model_name: str = "google/gemma-4-e2b",
                 fast_model_name: Optional[str] = None,
                 routing_mode: str = "auto_dual",
                 timeout_sec: float = 105.0,
                 enable_local_llm: bool = True,
                 api_key: Optional[str] = None):
        self.endpoint_url = endpoint_url.rstrip("/")
        self.model_name = model_name                 # Modelo Primario (diálogo principal, whisper, S2, Dreaming)
        self.fast_model_name: Optional[str] = fast_model_name  # Modelo Rápido (ej. LFM3 1.7B para secundario/JSON/NPC-NPC)
        self.routing_mode: str = routing_mode if routing_mode in ("auto_dual", "dual_forced", "single") else "auto_dual"
        self.timeout_sec = timeout_sec
        self.enable_local_llm = enable_local_llm
        raw_key = api_key if api_key is not None else os.environ.get("NPC_LLM_API_KEY", "")
        self.api_key: Optional[str] = str(raw_key).strip() or None
        self.min_request_interval_sec: float = 0.0
        self.max_429_retries: int = 0
        self._last_http_req_ts: float = 0.0
        self._lock = threading.RLock()
        self._server_online: Optional[bool] = None
        self._last_ping_time: float = 0.0
        self._detected_models: List[Dict[str, Any]] = []
        self._detected_model_ids: List[str] = []
        self._loaded_model_ids: List[str] = []
        self._manual_primary_pinned: bool = False
        self._manual_fast_pinned: bool = bool(fast_model_name)
        self.routing_stats: Dict[str, int] = {
            "primary_routed": 0,
            "fast_routed": 0,
            "single_fallback": 0,
        }
        self.model_metrics: Dict[str, Dict[str, Any]] = {}
        self._init_model_metrics(model_name)
        if fast_model_name:
            self._init_model_metrics(fast_model_name)

    def _http_json_request(self, method: str, subpath: str,
                           payload: Optional[Dict[str, Any]] = None,
                           timeout_sec: float = 10.0,
                           base_url_override: Optional[str] = None) -> Tuple[int, str]:
        """
        Ejecuta peticiones HTTP/HTTPS directas con `http.client` (evita interferencias de
        proxies de sistema sobre `localhost`/`127.0.0.1` en Windows al hablar con LM Studio).
        Acepta `base_url_override` para consultas thread-safe sin mutar `self.endpoint_url`.
        """
        base_url = (base_url_override or self.endpoint_url).rstrip("/")
        full_url = f"{base_url}{subpath}"
        parsed = urlparse(full_url)
        host = parsed.hostname or "127.0.0.1"
        if host == "localhost":
            host = "127.0.0.1"
        port = parsed.port or (443 if parsed.scheme == "https" else 80)
        path = parsed.path or "/"
        if parsed.query:
            path = f"{path}?{parsed.query}"

        conn_cls = http.client.HTTPSConnection if parsed.scheme == "https" else http.client.HTTPConnection
        attempts = max(1, 1 + int(self.max_429_retries))
        last_status, last_raw = 0, ""
        for attempt in range(attempts):
            if self.min_request_interval_sec > 0.0:
                elapsed_since = time.monotonic() - self._last_http_req_ts
                if elapsed_since < self.min_request_interval_sec:
                    time.sleep(self.min_request_interval_sec - elapsed_since)
            self._last_http_req_ts = time.monotonic()

            conn = conn_cls(host, port, timeout=timeout_sec)
            try:
                headers = {"User-Agent": "NPCCognitiveLab/40"}
                if self.api_key:
                    headers["Authorization"] = f"Bearer {self.api_key}"
                body = None
                if payload is not None:
                    body = json.dumps(payload).encode("utf-8")
                    headers["Content-Type"] = "application/json"
                conn.request(method.upper(), path, body=body, headers=headers)
                resp = conn.getresponse()
                raw = resp.read().decode("utf-8", errors="replace")
                last_status, last_raw = resp.status, raw
            finally:
                try:
                    conn.close()
                except Exception as exc:
                    logger.debug("Error cerrando conexión HTTP con LLM local: %s", exc)

            if last_status != 429 or attempt >= attempts - 1:
                return last_status, last_raw

            # Backoff cortés si el proveedor devuelve HTTP 429 (honra `retryAtMs` acotado a 65 s)
            wait_sec = min(15.0 * (attempt + 1), 65.0)
            try:
                err_obj = json.loads(last_raw).get("error") or {}
                retry_at_ms = err_obj.get("retryAtMs")
                if retry_at_ms:
                    delta = (float(retry_at_ms) / 1000.0) - time.time() + 1.0
                    if 0.5 <= delta <= 68.0:
                        wait_sec = delta
            except Exception as exc:
                logger.debug("No se pudo leer retryAtMs de respuesta 429: %s", exc)
            logger.info("HTTP 429 en %s; esperando %.1fs antes de reintento %d/%d", subpath, wait_sec, attempt + 1, attempts - 1)
            time.sleep(wait_sec)
        return last_status, last_raw

    @staticmethod
    def _strip_reasoning_tags(text: str) -> str:
        """Elimina bloques `<think>...</think>` si un endpoint OpenAI-compatible los incluye en `content`."""
        if not text:
            return ""
        cleaned = re.sub(r"<think>[\s\S]*?</think>", "", text, flags=re.IGNORECASE).strip()
        return cleaned

    @staticmethod
    def _classify_model_tier(model_id: str) -> str:
        low = (model_id or "").lower()
        if any(k in low for k in ("lfm", "liquid", "1.7b", "1.5b", "1.2b", "1b", "0.5b", "nano", "mini", "tiny", "flash-lite", "-lite", "r7b")):
            return "fast"
        return "primary"

    def _auto_bind_detected_models(self, detected_ids: List[str], loaded_ids: Optional[List[str]] = None):
        """
        Asocia automáticamente los modelos reales en LM Studio:
        - Si se conoce qué modelos están en estado `loaded` en RAM (`/api/v0/models`), prioriza
          los cargados en RAM para evitar *thrashing* (descarga/recarga desde disco).
        - Gemma 4 E2B (u otro modelo primario) -> `self.model_name`
        - LFM3 1.7B (u otro modelo rápido) -> `self.fast_model_name`
        """
        def _is_chat(m: str) -> bool:
            low = m.lower()
            return not any(k in low for k in ("embed", "minilm", "nomic", "phonon", "whisper", "tts"))

        chat_ids = [m for m in detected_ids if _is_chat(m)]
        loaded_chat = [m for m in (loaded_ids or []) if _is_chat(m)]
        self._detected_model_ids = chat_ids
        self._loaded_model_ids = loaded_chat
        if not chat_ids:
            return

        # Pool prioritario: si hay modelos realmente cargados en RAM, usar solo esos para auto_dual
        active_pool = loaded_chat if loaded_chat else chat_ids
        primaries = [m for m in active_pool if self._classify_model_tier(m) == "primary"]
        fasts = [m for m in active_pool if self._classify_model_tier(m) == "fast"]

        if not self._manual_primary_pinned or self.model_name not in active_pool:
            gemma4_e2b = next((m for m in primaries if "gemma-4-e2b" in m.lower() or "gemma4-e2b" in m.lower()), None)
            gemma4 = next((m for m in primaries if "gemma-4" in m.lower() or "gemma4" in m.lower()), None)
            any_gemma = next((m for m in primaries if "gemma" in m.lower()), None)
            chosen_primary = gemma4_e2b or gemma4 or any_gemma or (primaries[0] if primaries else active_pool[0])
            self.model_name = chosen_primary
            self._init_model_metrics(self.model_name)

        if not self._manual_fast_pinned or (self.fast_model_name and self.fast_model_name not in active_pool):
            lfm_match = next((m for m in fasts if "lfm" in m.lower()), None)
            chosen_fast = lfm_match or (fasts[0] if fasts else None)
            if chosen_fast and chosen_fast != self.model_name:
                self.fast_model_name = chosen_fast
                self._init_model_metrics(self.fast_model_name)
            elif len(active_pool) >= 2 and not self._manual_fast_pinned:
                other = next((m for m in active_pool if m != self.model_name), None)
                self.fast_model_name = other
                if other:
                    self._init_model_metrics(other)
            elif not self._manual_fast_pinned:
                # Si solo hay 1 modelo cargado en RAM, no activar segundo modelo para evitar thrashing
                self.fast_model_name = None

    def is_dual_routing_active(self) -> bool:
        """Indica si el balanceo dual está activo (protege contra thrashing si solo hay 1 modelo cargado en RAM)."""
        if self.routing_mode == "single" or not self.fast_model_name or self.fast_model_name == self.model_name:
            return False
        if self.routing_mode == "dual_forced":
            return True
        if self._loaded_model_ids:
            return (self.model_name in self._loaded_model_ids) and (self.fast_model_name in self._loaded_model_ids)
        if self._detected_model_ids:
            return (self.model_name in self._detected_model_ids) and (self.fast_model_name in self._detected_model_ids)
        return self._manual_fast_pinned

    def resolve_model_for_task(self, task_type: str = "direct",
                               explicit_model: Optional[str] = None) -> Tuple[str, str]:
        """
        Enruta cada tarea al modelo óptimo (Gemma 4 E2B vs. LFM3 1.7B):
        - Tareas rápidas (secundario en sala, NPC↔NPC, ExpeL, JSON, ToM NLI, libros) -> `fast_model_name`
        - Tareas primarias (jugador principal, susurro, Sistema 2, Dreaming) -> `model_name`
        """
        with self._lock:
            if explicit_model and explicit_model.strip():
                m = explicit_model.strip()
                self._init_model_metrics(m)
                return m, "explicit"

            t_key = (task_type or "direct").strip().lower()
            dual_on = self.is_dual_routing_active()

            if dual_on and t_key in self.FAST_TASK_TYPES and self.fast_model_name:
                self.routing_stats["fast_routed"] += 1
                self._init_model_metrics(self.fast_model_name)
                return self.fast_model_name, "fast"

            if dual_on:
                self.routing_stats["primary_routed"] += 1
            else:
                self.routing_stats["single_fallback"] += 1
            self._init_model_metrics(self.model_name)
            return self.model_name, "primary"

    def configure_router(self, primary_model: Optional[str] = None,
                         fast_model: Optional[str] = None,
                         routing_mode: Optional[str] = None) -> Dict[str, Any]:
        """Configura manualmente el enrutador dual de modelos en caliente."""
        with self._lock:
            if primary_model is not None and primary_model.strip():
                self.model_name = primary_model.strip()
                self._manual_primary_pinned = True
                self._init_model_metrics(self.model_name)
            if fast_model is not None:
                clean_fast = fast_model.strip()
                self.fast_model_name = clean_fast if clean_fast else None
                self._manual_fast_pinned = bool(clean_fast)
                if clean_fast:
                    self._init_model_metrics(clean_fast)
            if routing_mode in ("auto_dual", "dual_forced", "single"):
                self.routing_mode = routing_mode
            return {"success": True, **self.get_router_status()}

    def get_router_status(self) -> Dict[str, Any]:
        """Devuelve el estado auditable del enrutador dual y las métricas independientes de cada modelo."""
        with self._lock:
            return {
                "endpoint_url": self.endpoint_url,
                "has_api_key": bool(self.api_key),
                "server_online": bool(self._server_online),
                "routing_mode": self.routing_mode,
                "dual_active": self.is_dual_routing_active(),
                "primary_model": self.model_name,
                "fast_model": self.fast_model_name,
                "detected_chat_models": list(self._detected_model_ids),
                "loaded_chat_models": list(self._loaded_model_ids),
                "routing_stats": dict(self.routing_stats),
                "fast_task_types": sorted(self.FAST_TASK_TYPES),
                "primary_task_types": sorted(self.PRIMARY_TASK_TYPES),
                "model_metrics": {
                    k: dict(v) for k, v in self.model_metrics.items()
                    if k in {self.model_name, self.fast_model_name} or v.get("queries_total", 0) > 0
                },
            }

    def _init_model_metrics(self, model_id: str):
        with self._lock:
            if model_id not in self.model_metrics:
                self.model_metrics[model_id] = {
                    "model_id": model_id,
                    "queries_total": 0,
                    "queries_success": 0,
                    "queries_fallback": 0,
                    "last_latency_ms": 0.0,
                    "total_latency_ms": 0.0,
                    "avg_latency_ms": 0.0,
                    "min_latency_ms": 99999.0,
                    "max_latency_ms": 0.0,
                    "total_tokens_generated": 0,
                    "last_tokens": 0,
                    "avg_tokens_per_sec": 0.0,
                    "last_response_sample": "",
                    "last_updated": time.time()
                }

    def check_server_status(self, force_refresh: bool = False) -> Dict[str, Any]:
        """Comprueba si el servidor local de LM Bionic está activo y respondiendo."""
        now = time.time()
        if not force_refresh and self._server_online is not None and (now - self._last_ping_time < 15.0):
            return {
                "online": self._server_online,
                "endpoint": self.endpoint_url,
                "active_model": self.model_name,
                "models_count": len(self._detected_models)
            }

        if not self.enable_local_llm:
            self._server_online = False
            return {"online": False, "reason": "LLM local deshabilitado en configuración.", "endpoint": self.endpoint_url}

        try:
            # 1. Intentar primero `/api/v0/models` (LM Studio nativo) para distinguir modelos `loaded` en RAM vs `not-loaded`
            loaded_ids: List[str] = []
            raw_list: List[Dict[str, Any]] = []
            try:
                parsed_ep = urlparse(self.endpoint_url)
                base_root = f"{parsed_ep.scheme}://{parsed_ep.netloc}"
                v0_code, v0_body = self._http_json_request(
                    "GET", "/api/v0/models", payload=None, timeout_sec=3.0, base_url_override=base_root
                )
                if v0_code == 200:
                    v0_data = json.loads(v0_body)
                    raw_list = v0_data.get("data", [])
                    loaded_ids = [m.get("id", "") for m in raw_list if m.get("state") == "loaded" and m.get("id")]
            except Exception as exc:
                logger.debug("Endpoint /api/v0/models no disponible, probando /v1/models: %s", exc)

            # 2. Fallback estándar OpenAI-compatible `/v1/models`
            if not raw_list:
                status_code, raw_body = self._http_json_request("GET", "/models", payload=None, timeout_sec=4.0)
                if status_code == 200:
                    raw_list = json.loads(raw_body).get("data", [])

            if raw_list:
                self._server_online = True
                self._last_ping_time = now
                detected = []
                detected_ids = []
                for m in raw_list:
                    m_id = m.get("id", "")
                    if m_id:
                        detected_ids.append(m_id)
                        tier = self._classify_model_tier(m_id)
                        m_state = m.get("state", "available")
                        detected.append({
                            "id": m_id,
                            "name": m_id.replace("-", " ").title(),
                            "size": m.get("quantization") or "Detectado",
                            "tier": tier,
                            "state": m_state,
                            "context_window": m.get("max_context_length") or m.get("max_model_len", 8192),
                            "recommended": ("gemma" in m_id.lower() or "lfm" in m_id.lower() or "3b" in m_id.lower() or "2b" in m_id.lower())
                        })
                if detected:
                    self._detected_models = detected
                    self._auto_bind_detected_models(detected_ids, loaded_ids=loaded_ids)
                return {
                    "online": True,
                    "endpoint": self.endpoint_url,
                    "active_model": self.model_name,
                    "fast_model": self.fast_model_name,
                    "loaded_chat_models": list(self._loaded_model_ids),
                    "routing_mode": self.routing_mode,
                    "dual_active": self.is_dual_routing_active(),
                    "models_count": len(self._detected_models)
                }
        except Exception as exc:
            logger.debug("Probe de estado LLM local falló (%s): %s", self.endpoint_url, exc)

        self._server_online = False
        self._last_ping_time = now
        return {
            "online": False,
            "endpoint": self.endpoint_url,
            "active_model": self.model_name,
            "fast_model": self.fast_model_name,
            "routing_mode": self.routing_mode,
            "dual_active": self.is_dual_routing_active(),
            "models_count": len(self._detected_models),
            "reason": "Servidor LM Bionic offline o inalcanzable. Se utilizará el motor heurístico de respaldo."
        }

    def fetch_available_models(self, force_refresh: bool = True) -> Dict[str, Any]:
        """Detecta dinámicamente los modelos instalados en LM Bionic."""
        status = self.check_server_status(force_refresh=force_refresh)
        is_online = status.get("online", False)

        if is_online and self._detected_models:
            models_list = self._detected_models
        else:
            models_list = self.DEFAULT_CATALOG

        enriched = []
        for m in models_list:
            m_id = m["id"]
            bench = self.model_metrics.get(m_id, {
                "queries_total": 0,
                "avg_latency_ms": 0.0,
                "avg_tokens_per_sec": 0.0,
                "queries_success": 0
            })
            enriched.append({
                "id": m_id,
                "name": m.get("name", m_id),
                "size": m.get("size", "Custom"),
                "context_window": m.get("context_window", 8192),
                "recommended": m.get("recommended", False),
                "is_active": (m_id == self.model_name),
                "benchmark": bench
            })

        return {
            "success": True,
            "server_online": is_online,
            "endpoint_url": self.endpoint_url,
            "active_model": self.model_name,
            "models": enriched,
            "all_benchmarks": self.model_metrics,
            "recommendation": "Para NPCs en tiempo real se recomienda Gemma 4 E2B o Gemma 2 2B por su relación óptima entre latencia (<300ms) y apego al perfil psicológico."
        }

    def select_model(self, model_id: str) -> Dict[str, Any]:
        """Conmuta dinámicamente el modelo activo en caliente."""
        clean_id = model_id.strip()
        if not clean_id:
            return {"success": False, "reason": "ID de modelo no proporcionado."}

        with self._lock:
            old_model = self.model_name
            self.model_name = clean_id
            self._manual_primary_pinned = True
            self._init_model_metrics(clean_id)
            return {
                "success": True,
                "previous_model": old_model,
                "active_model": self.model_name,
                "fast_model": self.fast_model_name,
                "routing_mode": self.routing_mode,
                "dual_active": self.is_dual_routing_active(),
                "endpoint_url": self.endpoint_url,
                "message": f"Modelo primario conmutado con éxito a '{self.model_name}'."
            }

    def generate_response(self, system_prompt: str, user_prompt: str,
                          temperature: float = 0.2, max_tokens: int = 550,
                          task_type: str = "system2_deep",
                          timeout_sec: float = 45.0) -> Optional[str]:
        """
        Generación de texto directo (usado por WorldHistorian en modo `--llm` / `use_llm=true`, H4).
        Thread-safe: captura endpoint y modelo bajo `_lock` y ejecuta la E/S HTTP fuera del lock.
        """
        if not self.enable_local_llm:
            return None
        with self._lock:
            endpoint_snap = self.endpoint_url
        chosen_model, _ = self.resolve_model_for_task(task_type=task_type)
        stats = self.model_metrics[chosen_model]
        payload = self._prepare_payload(
            model_id=chosen_model,
            sys_prompt=system_prompt,
            user_message=user_prompt,
            conversation_history=None,
            max_tokens=int(max_tokens),
            reasoning_effort="none",
        )
        payload["temperature"] = float(temperature)
        payload["stream"] = False
        t_start = time.perf_counter()
        try:
            status, raw = self._http_json_request(
                "POST",
                "/chat/completions",
                payload=payload,
                timeout_sec=min(float(timeout_sec), float(self.timeout_sec)),
                base_url_override=endpoint_snap,
            )
            t_elapsed = time.perf_counter() - t_start
            if status != 200:
                stats["queries_total"] += 1
                stats["queries_fallback"] += 1
                return None
            data = json.loads(raw)
            choices = data.get("choices") or []
            if not choices:
                stats["queries_total"] += 1
                stats["queries_fallback"] += 1
                return None
            content = self._strip_reasoning_tags(str((choices[0].get("message") or {}).get("content") or ""))
            if not content:
                stats["queries_total"] += 1
                stats["queries_fallback"] += 1
                return None
            usage = data.get("usage") or {}
            tokens_est = int(usage.get("completion_tokens") or max(1, len(content) // 4))
            latency_ms = round(t_elapsed * 1000.0, 2)
            stats["queries_total"] += 1
            stats["queries_success"] += 1
            stats["last_latency_ms"] = latency_ms
            stats["total_latency_ms"] += latency_ms
            stats["avg_latency_ms"] = round(stats["total_latency_ms"] / stats["queries_total"], 2)
            stats["min_latency_ms"] = min(stats["min_latency_ms"], latency_ms)
            stats["max_latency_ms"] = max(stats["max_latency_ms"], latency_ms)
            stats["total_tokens_generated"] += tokens_est
            stats["last_tokens"] = tokens_est
            stats["avg_tokens_per_sec"] = round(tokens_est / max(0.001, t_elapsed), 1)
            stats["last_updated"] = time.time()
            return content
        except Exception as exc:
            logger.debug("Error en LMBionicClient.generate_response: %s", exc)
            stats["queries_total"] += 1
            stats["queries_fallback"] += 1
            return None

    def run_dual_model_benchmark(self, test_prompt: str = "Un vecino te saluda cordialmente y te pide consejo sobre el día.") -> Dict[str, Any]:
        """Compara empíricamente el modelo primario (p. ej. Gemma 4 E2B) vs. el modelo rápido (p. ej. LFM3 1.7B)."""
        self.check_server_status(force_refresh=True)
        res_primary = self.run_model_benchmark_test(model_id=self.model_name, test_prompt=test_prompt)
        res_fast = None
        if self.fast_model_name and self.fast_model_name != self.model_name:
            res_fast = self.run_model_benchmark_test(model_id=self.fast_model_name, test_prompt=test_prompt)
        return {
            "success": True,
            "router": self.get_router_status(),
            "primary_benchmark": res_primary,
            "fast_benchmark": res_fast,
        }

    def run_model_benchmark_test(self, model_id: Optional[str] = None,
                                 test_prompt: str = "Un vecino te saluda cordialmente y te pide consejo sobre el día.") -> Dict[str, Any]:
        """Ejecuta una prueba de benchmarking controlada sobre un modelo."""
        target_model = model_id.strip() if model_id else self.model_name
        self._init_model_metrics(target_model)

        dummy_npc = {
            "name": "Bruno",
            "role": "Maestro Panadero",
            "age": 56,
            "pad": {"pleasure": 0.35, "arousal": 0.40, "dominance": 0.50},
            "values": ["Paciencia artesanal", "Alimento honesto"],
            "hobby": "Botánica silvestre",
            "dialogue_tone": "Paternal, pausado y severo"
        }
        dummy_loc = {"name": "Tahona de Bruno", "space_type": "commercial"}

        start_time = time.perf_counter()
        resp = self.generate_npc_response(
            npc_profile=dummy_npc,
            user_message=test_prompt,
            context_location=dummy_loc,
            interlocutor_name="Evaluador",
            interaction_mode="benchmark_test",
            explicit_model=target_model,
        )
        elapsed_sec = time.perf_counter() - start_time

        latency_ms = round(resp.get("latency_ms") or (elapsed_sec * 1000), 2)
        speech_text = resp.get("speech", "")
        stage_dir = resp.get("stage_direction", "")
        stats = self.model_metrics[target_model]
        tokens_count = int(stats.get("last_tokens") or max(1, len(f"({stage_dir}) {speech_text}") // 4))
        tokens_per_sec = round(resp.get("tokens_per_sec") or (tokens_count / max(0.001, elapsed_sec)), 1)

        return {
            "success": True,
            "model_tested": target_model,
            "latency_ms": latency_ms,
            "tokens_generated": tokens_count,
            "tokens_per_sec": tokens_per_sec,
            "engine_used": resp.get("engine_used"),
            "stage_direction": stage_dir,
            "speech": speech_text,
            "has_facs_action": len(stage_dir) > 5,
            "cumulative_benchmark": stats
        }



    def _prepare_payload(self, model_id: str, sys_prompt: str, user_message: str,
                         conversation_history: Optional[List[Dict[str, Any]]] = None,
                         max_tokens: int = 700,
                         reasoning_effort: Optional[str] = "none") -> Dict[str, Any]:
        """
        Construye el payload compatible para chat completions.
        Si el modelo es de la familia Gemma (google/gemma-4-e2b, gemma-2, etc.),
        fusiona el system prompt en el primer mensaje de usuario para evitar el 'HTTP 400: System role not supported'.
        """
        is_gemma = "gemma" in model_id.lower() or "google/" in model_id.lower()
        messages = []

        if is_gemma:
            # Gemma no soporta 'system'. Fusionar instrucciones en el primer turno de usuario.
            prefix = f"[DIRECTIVAS DE PERSONAJE Y ROL]:\n{sys_prompt}\n\n[INTERACCIÓN]:\n"
            if conversation_history and len(conversation_history) > 0:
                first_turn = True
                for turn in conversation_history[-4:]:
                    sender = turn.get("speaker") or "Jugador"
                    content = turn.get("text", "")
                    if turn.get("is_user", False):
                        u_text = f"{prefix}{sender}: \"{content}\"" if first_turn else f"{sender}: \"{content}\""
                        messages.append({"role": "user", "content": u_text})
                        first_turn = False
                    else:
                        st = turn.get("stage_direction", "")
                        st_fmt = f"({st}) " if st else ""
                        messages.append({"role": "assistant", "content": f"{st_fmt}\"{content}\""})
                
                # Si el historial solo tenía respuestas de asistente, añadir el usuario con prefijo
                if first_turn:
                    messages.append({"role": "user", "content": f"{prefix}{user_message}"})
                else:
                    messages.append({"role": "user", "content": f"{user_message}"})
            else:
                messages.append({"role": "user", "content": f"{prefix}{user_message}"})
        else:
            # Modelos con soporte nativo de system prompt (Llama 3, Mistral, Qwen)
            messages.append({"role": "system", "content": sys_prompt})
            if conversation_history:
                for turn in conversation_history[-4:]:
                    sender = turn.get("speaker") or "Jugador"
                    content = turn.get("text", "")
                    if turn.get("is_user", False):
                        messages.append({"role": "user", "content": f"{sender}: \"{content}\""})
                    else:
                        st = turn.get("stage_direction", "")
                        st_fmt = f"({st}) " if st else ""
                        messages.append({"role": "assistant", "content": f"{st_fmt}\"{content}\""})
            messages.append({"role": "user", "content": f"{user_message}"})

        payload = {
            "model": model_id,
            "messages": messages,
            "temperature": 0.75,
            "max_tokens": max_tokens,
            "max_completion_tokens": max_tokens
        }
        # Desactivar reasoning verboso por defecto en tiempo real (Gemma 4 / LFM3) para evitar agotar max_tokens en reasoning_content
        if reasoning_effort:
            payload["reasoning_effort"] = reasoning_effort
        return payload

    def test_direct_query(self, prompt: str, system_override: Optional[str] = None, model_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Envía una petición de prueba directa y arbitraria al LLM local (LM Bionic)
        para verificar de forma interactiva que esté en funcionamiento, midiendo latencia exacta y tokens.
        """
        target_m = (model_id or self.model_name).strip()
        sys_text = system_override or (
            "Eres un modelo de lenguaje local ligero integrado en el simulador cognitivo NPC Cognitive Lab. "
            "Responde de forma concisa, viva y sin rodeos."
        )

        payload = self._prepare_payload(
            model_id=target_m,
            sys_prompt=sys_text,
            user_message=prompt,
            conversation_history=None,
            max_tokens=700
        )

        t_start = time.perf_counter()
        try:
            status_code, raw_body = self._http_json_request(
                "POST", "/chat/completions", payload=payload, timeout_sec=self.timeout_sec * 1.5
            )
            t_elapsed = time.perf_counter() - t_start
            latency_ms = round(t_elapsed * 1000, 2)
            if status_code == 200:
                data = json.loads(raw_body)
                msg = data["choices"][0]["message"]
                answer = (msg.get("content") or "").strip()
                reasoning = (msg.get("reasoning_content") or "").strip()
                if not answer and reasoning:
                    answer = f"[Razonamiento del modelo]: {reasoning}"
                usage = data.get("usage") or {}
                tokens_est = int(usage.get("completion_tokens") or max(1, len(answer) // 4))
                prompt_toks = int(usage.get("prompt_tokens") or max(1, len(prompt + sys_text) // 4))
                tok_sec = round(tokens_est / max(0.001, t_elapsed), 1)

                return {
                    "online": True,
                    "success": True,
                    "model": target_m,
                    "prompt": prompt,
                    "response": answer,
                    "reply": answer,
                    "latency_ms": latency_ms,
                    "prompt_tokens": prompt_toks,
                    "tokens_generated": tokens_est,
                    "tokens_per_sec": tok_sec,
                    "engine_used": f"lm_bionic ({target_m})",
                    "status_message": "✔ Respuesta recibida exitosamente desde LM Bionic local."
                }
            return {
                "online": True,
                "success": False,
                "model": target_m,
                "prompt": prompt,
                "error": f"HTTP {status_code}: {raw_body[:300]}",
                "latency_ms": latency_ms,
                "engine_used": "http_error_diagnostic",
                "status_message": f"⚠ LM Bionic respondió con HTTP {status_code}: {raw_body[:200]}"
            }
        except Exception as e:
            t_elapsed = time.perf_counter() - t_start
            return {
                "online": False,
                "success": False,
                "model": target_m,
                "prompt": prompt,
                "error": str(e),
                "latency_ms": round(t_elapsed * 1000, 2),
                "engine_used": "offline_probe",
                "status_message": f"⚠ LM Bionic offline o sin respuesta en {self.endpoint_url}: {e}"
            }

    def request_structured_json(self, prompt: str, system_prompt: Optional[str] = None,
                                max_tokens: int = 350, timeout_sec: float = 45.0,
                                task_type: str = "structured_json") -> Optional[Any]:
        """
        Envía una consulta compacta al LLM local esperando una respuesta JSON estricta
        enrutando automáticamente al modelo rápido (ej. LFM3 1.7B) o primario (ej. Gemma 4 E2B)
        según `task_type`. Devuelve None si el servidor está offline o deshabilitado.
        """
        if not self.enable_local_llm:
            return None
        if self._server_online is False and (time.time() - self._last_ping_time < 20.0):
            return None

        chosen_model, _route_tier = self.resolve_model_for_task(task_type=task_type)
        stats = self.model_metrics[chosen_model]
        sys_text = system_prompt or "Eres un módulo cognitivo interno. Devuelve EXCLUSIVAMENTE JSON válido sin texto adicional."
        payload = self._prepare_payload(
            model_id=chosen_model,
            sys_prompt=sys_text,
            user_message=prompt,
            conversation_history=None,
            max_tokens=max_tokens,
        )
        payload["temperature"] = 0.2

        t_start = time.perf_counter()
        try:
            status_code, raw_body = self._http_json_request(
                "POST", "/chat/completions", payload=payload, timeout_sec=timeout_sec
            )
            t_elapsed = time.perf_counter() - t_start
            if status_code == 200:
                self._server_online = True
                self._last_ping_time = time.time()
                data = json.loads(raw_body)
                content = self._strip_reasoning_tags((data["choices"][0]["message"].get("content") or "").strip())
                usage = data.get("usage") or {}
                tokens_est = int(usage.get("completion_tokens") or max(1, len(content) // 4))
                latency_ms = round(t_elapsed * 1000.0, 2)
                stats["queries_total"] += 1
                stats["queries_success"] += 1
                stats["last_latency_ms"] = latency_ms
                stats["total_latency_ms"] += latency_ms
                stats["avg_latency_ms"] = round(stats["total_latency_ms"] / stats["queries_total"], 2)
                stats["min_latency_ms"] = min(stats["min_latency_ms"], latency_ms)
                stats["max_latency_ms"] = max(stats["max_latency_ms"], latency_ms)
                stats["total_tokens_generated"] += tokens_est
                stats["last_tokens"] = tokens_est
                stats["avg_tokens_per_sec"] = round(tokens_est / max(0.001, t_elapsed), 1)
                stats["last_updated"] = time.time()

                fenced = re.search(r"```(?:json)?\s*([\s\S]*?)```", content, re.IGNORECASE)
                candidate = fenced.group(1).strip() if fenced else content
                decoder = json.JSONDecoder()
                parsed_obj = None
                try:
                    parsed_obj = json.loads(candidate)
                except (json.JSONDecodeError, ValueError):
                    for idx, ch in enumerate(candidate):
                        if ch in "{[":
                            try:
                                parsed_obj, _ = decoder.raw_decode(candidate, idx)
                                break
                            except (json.JSONDecodeError, ValueError):
                                continue
                if parsed_obj is not None:
                    return parsed_obj
                logger.debug("JSON estructurado no parseable (%s | %s): %s", chosen_model, task_type, candidate[:180])
                stats["queries_fallback"] += 1
                return None
        except Exception as exc:
            logger.debug("Error HTTP en request_structured_json (%s | %s): %s", chosen_model, task_type, exc)
            stats["queries_total"] += 1
            stats["queries_fallback"] += 1
            self._server_online = False
            self._last_ping_time = time.time()
        return None

    def assemble_cognitive_system_prompt(self, npc_profile: Dict[str, Any],
                                         context_location: Dict[str, Any],
                                         interlocutor_name: str,
                                         interaction_mode: str = "direct",
                                         has_prior_interaction: bool = False,
                                         memory_briefing: str = "") -> str:
        """
        Construye un System Prompt cognitivo compacto y específico del rol (Fase 2):
        - Elimina directivas hardcodeadas de otros NPCs para maximizar el presupuesto de contexto
          en modelos open-weight ligeros (2B–4B).
        - Inyecta únicamente contexto específico cuando el oficio/sala del propio NPC lo requiere.
        - Habilita el protocolo opcional <memory_ops> para auto-edición autónoma de memoria (Letta).
        """
        name = npc_profile.get("name", "Ciudadano")
        role = npc_profile.get("role", "Habitante")
        role_low = role.lower()
        age = npc_profile.get("age", 30)
        pad = npc_profile.get("pad", {"pleasure": 0.0, "arousal": 0.2, "dominance": 0.0})
        p, a, d = pad.get("pleasure", 0.0), pad.get("arousal", 0.2), pad.get("dominance", 0.0)

        if a > 0.6:
            emotion_desc = "Muy alterado / Alerta máxima" if p < 0 else "Entusiasmado / Eufórico"
        elif a < 0.3:
            emotion_desc = "Calmado / Reposado" if p >= 0 else "Resignado / Afligido"
        else:
            emotion_desc = "Sereno y atento" if p >= 0 else "Irritado / Cauteloso"

        dominance_desc = "Firme y seguro" if d > 0.3 else ("Prudente / reservado" if d < -0.3 else "Equilibrado")
        values = ", ".join(npc_profile.get("values", ["Trabajo honesto"]))
        hobby = npc_profile.get("hobby", "Pasear al atardecer")
        tone = npc_profile.get("dialogue_tone", "Cotidiano y sobrio")

        # Inyección compacta de psique real (sueños/esperanzas) y lecciones ExpeL + diario reciente (Fase 4)
        inner_life_lines = []
        psyche_obj = npc_profile.get("psyche")
        if psyche_obj is not None:
            dreams = getattr(psyche_obj, "dreams_and_hopes", None) or (psyche_obj.get("dreams_and_hopes") if isinstance(psyche_obj, dict) else [])
            longing = getattr(psyche_obj, "existential_longing", None) or (psyche_obj.get("existential_longing") if isinstance(psyche_obj, dict) else "")
            if dreams:
                inner_life_lines.append(f"Sueños/Esperanzas: {'; '.join(str(x) for x in dreams[:2])}")
            elif longing:
                inner_life_lines.append(f"Anhelo vital: {longing}")
        elif npc_profile.get("existential_longing"):
            inner_life_lines.append(f"Anhelo vital: {npc_profile['existential_longing']}")

        cortex_ref = npc_profile.get("cortex")
        if cortex_ref is not None:
            from core.experiential_learning import ExperientialLearningEngine
            lessons = ExperientialLearningEngine.get_active_lessons(cortex_ref, limit=2)
            if lessons:
                inner_life_lines.append(f"Lecciones aprendidas en la práctica (ExpeL): {' | '.join(lessons)}")
            if hasattr(cortex_ref, "get_daily_diary"):
                cur_t = context_location.get("tick", 0)
                diary = cortex_ref.get_daily_diary(current_tick=cur_t, window_ticks=96)[-3:]
                if diary:
                    diary_str = " / ".join(d["content"][:95] for d in diary)
                    inner_life_lines.append(f"Lo vivido hoy: {diary_str}")
        inner_life_block = ("\n" + "\n".join(inner_life_lines)) if inner_life_lines else ""
        loc_name = context_location.get("name", "Lugar comunal")
        loc_id = str(context_location.get("id", "")).lower()
        loc_type = context_location.get("space_type", "public")
        era_id_ctx = str(context_location.get("era_id") or "").strip().lower()
        era_name = str(context_location.get("era_name") or ("Aethelgard" if era_id_ctx in ("", "aethelgard_medieval") else era_id_ctx))
        is_medieval_aethelgard = (era_id_ctx in ("", "aethelgard_medieval") and "aethelgard" in era_name.lower())
        cur_name = str(context_location.get("currency_name") or "Monedas de Plata")
        atmo = context_location.get("atmosphere", {})
        atmo_str = atmo.get("environment_headline", f"Tiempo sereno en {era_name}")

        if interaction_mode == "general_room_primary":
            turn_instruction = "TURNO: Eres el INTERLOCUTOR PRINCIPAL. Responde directamente a la petición desde tu oficio y personalidad."
        elif interaction_mode == "general_room_secondary":
            turn_instruction = "TURNO: Eres INTERLOCUTOR SECUNDARIO. Intervén en 1 sola frase breve al margen sin quitar protagonismo."
        else:
            turn_instruction = "TURNO: Conversación PRIVADA cara a cara. Habla con atención exclusiva y confidencialidad."

        # Contexto condicional ESTRICTAMENTE ligado al rol/sala de ESTE NPC (0 tokens desperdiciados en otros NPCs)
        role_context_lines = []
        if is_medieval_aethelgard and (any(k in role_low for k in ("posader", "taberner", "cociner", "cervecer")) or "taberna" in loc_id):
            role_context_lines.append(
                f"- Contexto laboral: Taberna El Roble atiende de 07:00 a 00:00 (cierra a medianoche). "
                f"Atiende pedidos concretos de comida/bebida con presteza (moneda: {cur_name})."
            )
        elif is_medieval_aethelgard and (any(k in role_low for k in ("madame", "dama", "cantora", "doncella")) or "meretrices" in loc_id):
            role_context_lines.append(
                "- Contexto de salón: Velada distinguida de tertulia, naipes, vino y laúd; "
                "corresponde galantería educada con ingenio, rechaza tajantemente cualquier zafiedad."
            )
        elif is_medieval_aethelgard and any(k in role_low for k in ("rondador", "sargento", "guardia", "centinela")):
            role_context_lines.append(
                "- Contexto de guardia: Mantén porte sobrio y protector usando tu utilería real (farol, capa, vara/lanza)."
            )
        role_block = ("\n" + "\n".join(role_context_lines)) if role_context_lines else ""

        continuity_line = (
            "\n- CONTINUIDAD: Ya habéis iniciado la charla; NO vuelvas a saludar ni repetir presentaciones."
            if has_prior_interaction else ""
        )

        is_secondary = interaction_mode in ("general_room_secondary", "secondary_speaker")
        mem_ops_rule = (
            ""
            if is_secondary else
            f"\n5. AUTO-EDICIÓN DE MEMORIA (opcional): Si aprendes un dato relevante sobre {interlocutor_name} o un hecho verificable, puedes añadir al final:\n"
            "<memory_ops>[{\"tool\":\"core_memory_append\",\"label\":\"human\",\"content\":\"...\"},{\"tool\":\"assert_bitemporal_fact\",\"subject\":\"...\",\"predicate\":\"...\",\"object_value\":\"...\"}]</memory_ops>"
        )
        length_rule = (
            "Responde en 1 ÚNICA frase breve (máximo 25 palabras) y detente al terminar; NO escribas múltiples párrafos."
            if is_secondary else
            "Responde en 1-2 frases naturales concluyendo siempre con puntuación final."
        )

        sys_prompt = f"""Eres {name} ({age} años), {role} en {era_name}.
ESTADO PAD: Placer={p:+.2f}, Arousal={a:.2f}, Dominancia={d:+.2f} ({emotion_desc} | {dominance_desc}).
Valores: {values} | Afición: {hobby} | Tono: {tone}.{inner_life_block}
ENTORNO: '{loc_name}' ({loc_type}) | Interlocutor: {interlocutor_name} | Clima/Hora: {atmo_str}.
{turn_instruction}{role_block}

DIRECTRICES DE INTERPRETACIÓN:
1. Habla con espontaneidad propia de tu oficio ({role}); evita saludos robóticos y lore-dumping.
2. {length_rule}
3. Empieza con una breve acotación escénica entre paréntesis simples `(...)` en TERCERA PERSONA referida a {name}.
4. Mantén límites morales firmes e inercia emocional coherente con tu estado PAD y memoria.{continuity_line}{mem_ops_rule}"""

        if memory_briefing:
            trimmed_briefing = memory_briefing[:600] if is_secondary else memory_briefing
            sys_prompt += f"\n\n[MEMORIA ACTIVA (Core Memory, Bi-Temporal & RRF)]:\n{trimmed_briefing}\n"
        return sys_prompt

    @staticmethod
    def _parse_stage_direction_and_speech(raw_content: str, single_turn: bool = False) -> Tuple[str, str]:
        """
        Extrae limpiamente `(acotación escénica)` y el discurso del personaje, tolerando
        artefactos reales de modelos open-weight ligeros:
          - Dobles paréntesis exteriores `((acotación) "texto")` emitidos por Gemma 4.
          - Comillas/paréntesis huérfanos entre la acotación y el diálogo `") "`.
          - Múltiples párrafos/turnos encadenados en comentaristas secundarios (LFM3).
        """
        default_stage = "mantiene contacto visual y responde con naturalidad"
        text = (raw_content or "").strip()
        if not text:
            return default_stage, ""

        # En comentarista secundario, conservar solo el primer bloque/turno para evitar monólogos encadenados
        if single_turn:
            first_block = re.split(r"\n\s*\n+", text, maxsplit=1)[0].strip()
            if first_block:
                text = first_block

        # Desenvolver paréntesis envolvente externo si cubre toda la respuesta: ((stage) "speech")
        while text.startswith("((") and text.endswith(")"):
            inner = text[1:-1].strip()
            if inner.startswith("(") and ")" in inner:
                text = inner
            else:
                break

        stage_dir = default_stage
        speech_text = text

        if text.startswith("(") and ")" in text:
            # Consumir paréntesis de apertura duplicados al inicio: `((Acotación)`
            open_idx = 0
            while open_idx < len(text) and text[open_idx] == "(":
                open_idx += 1
            end_paren = text.find(")", open_idx)
            if end_paren != -1:
                candidate_stage = text[open_idx:end_paren].strip(" ()\"'")
                rest = text[end_paren + 1:].strip()
                # Consumir posibles restos de cierre como `)` o `")` antes del discurso real
                while rest.startswith((")", '")', '") ', ':"', ':" ')):
                    if rest.startswith('")'):
                        rest = rest[2:].strip()
                    elif rest.startswith(")"):
                        rest = rest[1:].strip()
                    elif rest.startswith(':"'):
                        rest = rest[2:].strip()
                if candidate_stage:
                    stage_dir = candidate_stage
                speech_text = rest

        # Limpiar comillas envolventes y paréntesis sueltos al cierre (`..." )` o `..."`)
        speech_text = speech_text.strip()
        while speech_text.endswith('")') or speech_text.endswith('")\"'):
            speech_text = speech_text[:-1].strip()
        if speech_text.endswith(")") and speech_text.count("(") < speech_text.count(")"):
            speech_text = speech_text[:-1].strip()
        speech_text = speech_text.strip(' :"\n\r\t')
        if speech_text.endswith(")") and speech_text.count("(") < speech_text.count(")"):
            speech_text = speech_text[:-1].strip(' :"\n\r\t')

        return stage_dir, speech_text

    def generate_npc_response(self, npc_profile: Dict[str, Any],
                              user_message: str,
                              context_location: Dict[str, Any],
                              interlocutor_name: str = "Jugador",
                              interaction_mode: str = "direct",
                              conversation_history: Optional[List[Dict[str, Any]]] = None,
                              fallback_handler: Optional[Callable[[], Dict[str, Any]]] = None,
                              explicit_model: Optional[str] = None,
                              precomputed_briefing: Optional[str] = None,
                              defer_memory_ops: bool = False) -> Dict[str, Any]:
        """
        Envía la petición a LM Bionic enrutando automáticamente entre modelo primario (Gemma 4 E2B)
        y modelo rápido (LFM3 1.7B) según `interaction_mode`, incluyendo historial multi-turno.
        Soporta `precomputed_briefing` y `defer_memory_ops` para ejecutar I/O de red fuera del `state_lock`.
        """
        chosen_model, route_tier = self.resolve_model_for_task(
            task_type=interaction_mode, explicit_model=explicit_model
        )
        stats = self.model_metrics[chosen_model]

        has_prior = bool(conversation_history and len(conversation_history) > 0)

        if not self.enable_local_llm:
            stats["queries_total"] += 1
            stats["queries_fallback"] += 1
            if fallback_handler:
                fb = fallback_handler()
                fb["engine_used"] = "heuristic_cognitive_engine"
                fb["route_tier"] = route_tier
                fb["routed_model"] = chosen_model
                return fb

        memory_briefing = precomputed_briefing or ""
        cortex = npc_profile.get("cortex")
        if precomputed_briefing is None and cortex and hasattr(cortex, "assemble_context_briefing"):
            try:
                p_val = npc_profile.get("pad", {}).get("pleasure", 0.0)
                atmo_tick = context_location.get("atmosphere", {}).get("tick", 0)
                memory_briefing = cortex.assemble_context_briefing(
                    query=user_message,
                    current_tick=atmo_tick,
                    current_valence=p_val,
                    token_budget=350
                )
            except Exception as exc:
                logger.warning("Error ensamblando memory_briefing para %s: %s", npc_profile.get("name"), exc)

        sys_prompt = self.assemble_cognitive_system_prompt(
            npc_profile=npc_profile,
            context_location=context_location,
            interlocutor_name=interlocutor_name,
            interaction_mode=interaction_mode,
            has_prior_interaction=has_prior,
            memory_briefing=memory_briefing
        )

        is_secondary_mode = interaction_mode in ("general_room_secondary", "secondary_speaker")
        if is_secondary_mode:
            max_tok_budget = 80
        elif route_tier == "fast":
            max_tok_budget = 140
        else:
            max_tok_budget = 220

        payload = self._prepare_payload(
            model_id=chosen_model,
            sys_prompt=sys_prompt,
            user_message=f"{interlocutor_name} te dice: \"{user_message}\"",
            conversation_history=conversation_history,
            max_tokens=max_tok_budget
        )

        t_start = time.perf_counter()
        try:
            status_code, raw_body = self._http_json_request(
                "POST", "/chat/completions", payload=payload, timeout_sec=self.timeout_sec
            )
            if status_code == 200:
                t_elapsed = time.perf_counter() - t_start
                latency_ms = round(t_elapsed * 1000, 2)
                data = json.loads(raw_body)
                msg_obj = data["choices"][0]["message"]
                raw_content = self._strip_reasoning_tags((msg_obj.get("content") or "").strip())

                if not raw_content:
                    if fallback_handler:
                        fb = fallback_handler()
                        fb["engine_used"] = f"lm_bionic_fallback ({chosen_model}: reasoning exhausted tokens)"
                        fb["route_tier"] = route_tier
                        return fb
                    raw_content = f"Te escucho con atención, {interlocutor_name}."

                # Extraer y ejecutar <memory_ops> emitidas por el propio LLM (Letta self-editing)
                clean_raw, mem_ops = MemoryToolExecutor.extract_memory_ops_from_text(raw_content)
                applied_ops = []
                pending_ops = []
                if mem_ops:
                    if defer_memory_ops:
                        pending_ops = mem_ops
                    elif cortex:
                        atmo_tick = context_location.get("atmosphere", {}).get("tick", context_location.get("tick", 0))
                        applied_ops = MemoryToolExecutor.execute_operations(cortex, mem_ops, current_tick=atmo_tick)
                raw_content = clean_raw

                stage_dir, speech_text = self._parse_stage_direction_and_speech(
                    raw_content, single_turn=is_secondary_mode
                )

                if not speech_text or len(speech_text.strip()) < 2:
                    if fallback_handler:
                        fb = fallback_handler()
                        fb["engine_used"] = f"lm_bionic_fallback ({chosen_model}: empty speech extracted)"
                        fb["route_tier"] = route_tier
                        return fb
                    speech_text = f"Te escucho con atención, {interlocutor_name}."

                usage = data.get("usage") or {}
                tokens_est = int(usage.get("completion_tokens") or max(1, len(raw_content) // 4))
                tok_sec = round(tokens_est / max(0.001, t_elapsed), 1)

                stats["queries_total"] += 1
                stats["queries_success"] += 1
                stats["last_latency_ms"] = latency_ms
                stats["total_latency_ms"] += latency_ms
                stats["avg_latency_ms"] = round(stats["total_latency_ms"] / stats["queries_total"], 2)
                stats["min_latency_ms"] = min(stats["min_latency_ms"], latency_ms)
                stats["max_latency_ms"] = max(stats["max_latency_ms"], latency_ms)
                stats["total_tokens_generated"] += tokens_est
                stats["last_tokens"] = tokens_est
                stats["avg_tokens_per_sec"] = tok_sec
                stats["last_response_sample"] = f"({stage_dir}) \"{speech_text}\""
                stats["last_updated"] = time.time()

                return {
                    "npc": npc_profile.get("name"),
                    "role": npc_profile.get("role"),
                    "stage_direction": stage_dir,
                    "speech": speech_text,
                    "engine_used": f"lm_bionic ({chosen_model} | {route_tier})",
                    "routed_model": chosen_model,
                    "route_tier": route_tier,
                    "latency_ms": latency_ms,
                    "tokens_per_sec": tok_sec,
                    "memory_ops_applied": applied_ops,
                    "pending_memory_ops": pending_ops,
                }
        except Exception as exc:
            logger.warning("Fallo en generate_npc_response (%s | %s), activando fallback heurístico: %s", chosen_model, route_tier, exc)

        t_elapsed = time.perf_counter() - t_start
        stats["queries_total"] += 1
        stats["queries_fallback"] += 1

        if fallback_handler:
            fb = fallback_handler()
            fb["engine_used"] = "cognitive_heuristic_fallback"
            fb["route_tier"] = route_tier
            fb["routed_model"] = chosen_model
            fb["latency_ms"] = round(t_elapsed * 1000, 2)
            return fb

        return {
            "npc": npc_profile.get("name"),
            "role": npc_profile.get("role"),
            "stage_direction": "asiente con sobriedad",
            "speech": f"Te sigo escuchando, {interlocutor_name}. Dime qué más te inquieta.",
            "engine_used": "safe_default_fallback",
            "route_tier": route_tier,
            "routed_model": chosen_model,
            "latency_ms": round(t_elapsed * 1000, 2)
        }
