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
from typing import Dict, Any, Optional, Callable, List
import http.client
import json
import re
import urllib.request
import urllib.error
from urllib.parse import urlparse
import time
from memory.memory_tools import MemoryToolExecutor

class LMBionicClient:
    """
    Cliente avanzado para interactuar con LM Bionic y endpoints locales OpenAI-compatibles.
    Soporta conmutación en caliente de modelos y telemetría de inferencia multi-turno.
    """

    DEFAULT_CATALOG = [
        {"id": "google/gemma-4-e2b", "name": "Google Gemma 4 E2B", "size": "2B", "context_window": 8192, "recommended": True},
        {"id": "google/gemma-4-e4b", "name": "Google Gemma 4 E4B", "size": "4B", "context_window": 8192, "recommended": True},
        {"id": "gemma-4-e2b", "name": "Gemma 4 E2B (Alias)", "size": "2B", "context_window": 8192, "recommended": True},
        {"id": "gemma-2-2b-it", "name": "Gemma 2 2B Instruct", "size": "2B", "context_window": 8192, "recommended": True},
        {"id": "llama-3.2-3b-instruct", "name": "Llama 3.2 3B Instruct", "size": "3B", "context_window": 8192, "recommended": True},
        {"id": "mistral-7b-instruct-v0.3", "name": "Mistral 7B Instruct v0.3", "size": "7B", "context_window": 8192, "recommended": False}
    ]

    def __init__(self, endpoint_url: str = "http://localhost:1234/v1",
                 model_name: str = "google/gemma-4-e2b",
                 timeout_sec: float = 105.0,
                 enable_local_llm: bool = True):
        self.endpoint_url = endpoint_url.rstrip("/")
        self.model_name = model_name
        self.timeout_sec = timeout_sec
        self.enable_local_llm = enable_local_llm
        self._server_online: Optional[bool] = None
        self._last_ping_time: float = 0.0
        self._detected_models: List[Dict[str, Any]] = []
        self.model_metrics: Dict[str, Dict[str, Any]] = {}
        self._init_model_metrics(model_name)

    def _init_model_metrics(self, model_id: str):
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

        ping_url = f"{self.endpoint_url}/models"
        try:
            req = urllib.request.Request(ping_url, headers={"User-Agent": "NPCCognitiveLab/1.0"})
            with urllib.request.urlopen(req, timeout=4.0) as resp:
                if resp.status == 200:
                    self._server_online = True
                    self._last_ping_time = now
                    data = json.loads(resp.read().decode("utf-8"))
                    raw_list = data.get("data", [])
                    detected = []
                    for m in raw_list:
                        m_id = m.get("id", "")
                        if m_id:
                            detected.append({
                                "id": m_id,
                                "name": m_id.replace("-", " ").title(),
                                "size": "Detectado",
                                "context_window": m.get("max_model_len", 8192),
                                "recommended": "gemma" in m_id.lower() or "3b" in m_id.lower() or "2b" in m_id.lower()
                            })
                    if detected:
                        self._detected_models = detected
                    return {
                        "online": True,
                        "endpoint": self.endpoint_url,
                        "active_model": self.model_name,
                        "models_count": len(self._detected_models)
                    }
        except Exception:
            pass

        self._server_online = False
        self._last_ping_time = now
        return {
            "online": False,
            "endpoint": self.endpoint_url,
            "active_model": self.model_name,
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

        old_model = self.model_name
        self.model_name = clean_id
        self._init_model_metrics(clean_id)

        return {
            "success": True,
            "previous_model": old_model,
            "active_model": self.model_name,
            "endpoint_url": self.endpoint_url,
            "message": f"Modelo activo conmutado con éxito a '{self.model_name}'. Las siguientes interacciones de NPCs usarán este modelo."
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

        prev_active = self.model_name
        self.model_name = target_model

        start_time = time.perf_counter()
        resp = self.generate_npc_response(
            npc_profile=dummy_npc,
            user_message=test_prompt,
            context_location=dummy_loc,
            interlocutor_name="Evaluador",
            interaction_mode="benchmark_test"
        )
        elapsed_sec = time.perf_counter() - start_time
        self.model_name = prev_active

        latency_ms = round(elapsed_sec * 1000, 2)
        speech_text = resp.get("speech", "")
        stage_dir = resp.get("stage_direction", "")
        tokens_count = max(1, len(f"({stage_dir}) {speech_text}") // 4)
        tokens_per_sec = round(tokens_count / max(0.001, elapsed_sec), 1)

        stats = self.model_metrics[target_model]
        stats["queries_total"] += 1
        stats["last_latency_ms"] = latency_ms
        stats["total_latency_ms"] += latency_ms
        stats["avg_latency_ms"] = round(stats["total_latency_ms"] / stats["queries_total"], 2)
        stats["min_latency_ms"] = min(stats["min_latency_ms"], latency_ms)
        stats["max_latency_ms"] = max(stats["max_latency_ms"], latency_ms)
        stats["total_tokens_generated"] += tokens_count
        stats["last_tokens"] = tokens_count
        stats["avg_tokens_per_sec"] = tokens_per_sec
        stats["last_response_sample"] = f"({stage_dir}) \"{speech_text}\""
        stats["last_updated"] = time.time()

        if "fallback" in resp.get("engine_used", ""):
            stats["queries_fallback"] += 1
        else:
            stats["queries_success"] += 1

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
                         max_tokens: int = 700) -> Dict[str, Any]:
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
        # Si es modelo tipo reasoning/thinking, enviar parámetros opcionales de LM Studio si aplican
        return payload

    def test_direct_query(self, prompt: str, system_override: Optional[str] = None, model_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Envía una petición de prueba directa y arbitraria al LLM local (LM Bionic)
        para verificar de forma interactiva que esté en funcionamiento, midiendo latencia exacta y tokens.
        """
        target_m = (model_id or self.model_name).strip()
        sys_text = system_override or (
            "Eres un modelo de lenguaje local ligero integrado en el simulador cognitivo de Aethelgard. "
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
            req_data = json.dumps(payload).encode("utf-8")
            url = f"{self.endpoint_url}/chat/completions"
            req = urllib.request.Request(
                url,
                data=req_data,
                headers={"Content-Type": "application/json", "User-Agent": "NPCCognitiveLab/1.0"}
            )
            with urllib.request.urlopen(req, timeout=self.timeout_sec * 1.5) as resp:
                if resp.status == 200:
                    t_elapsed = time.perf_counter() - t_start
                    latency_ms = round(t_elapsed * 1000, 2)
                    data = json.loads(resp.read().decode("utf-8"))
                    msg = data["choices"][0]["message"]
                    answer = (msg.get("content") or "").strip()
                    reasoning = (msg.get("reasoning_content") or "").strip()
                    if not answer and reasoning:
                        answer = f"[Razonamiento del modelo]: {reasoning}"
                    tokens_est = max(1, len(answer) // 4)
                    tok_sec = round(tokens_est / max(0.001, t_elapsed), 1)

                    return {
                        "online": True,
                        "success": True,
                        "model": target_m,
                        "prompt": prompt,
                        "response": answer,
                        "latency_ms": latency_ms,
                        "tokens_generated": tokens_est,
                        "tokens_per_sec": tok_sec,
                        "engine_used": f"lm_bionic ({target_m})",
                        "status_message": "✔ Respuesta recibida exitosamente desde LM Bionic local."
                    }
        except urllib.error.HTTPError as e:
            t_elapsed = time.perf_counter() - t_start
            err_body = ""
            try:
                err_body = e.read().decode("utf-8")
            except Exception:
                pass
            return {
                "online": True,  # El servidor está activo porque respondió HTTPError
                "success": False,
                "model": target_m,
                "prompt": prompt,
                "error": f"HTTP {e.code}: {e.reason} -> {err_body}",
                "latency_ms": round(t_elapsed * 1000, 2),
                "engine_used": "http_error_diagnostic",
                "status_message": f"⚠ LM Bionic respondió con HTTP {e.code} ({e.reason}): {err_body}"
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
                                max_tokens: int = 350, timeout_sec: float = 12.0) -> Optional[Any]:
        """
        Envía una consulta compacta al LLM local esperando una respuesta JSON estricta
        para tareas cognitivas internas (Sistema 2, Dreaming, Knowledge Ingestion, ToM NLI).
        Devuelve None de forma limpia si el servidor está offline o deshabilitado.
        """
        if not self.enable_local_llm:
            return None
        if self._server_online is False and (time.time() - self._last_ping_time < 20.0):
            return None

        sys_text = system_prompt or "Eres un módulo cognitivo interno. Devuelve EXCLUSIVAMENTE JSON válido sin texto adicional."
        payload = self._prepare_payload(
            model_id=self.model_name,
            sys_prompt=sys_text,
            user_message=prompt,
            conversation_history=None,
            max_tokens=max_tokens,
        )
        payload["temperature"] = 0.2

        try:
            parsed = urlparse(f"{self.endpoint_url}/chat/completions")
            host = parsed.hostname or "127.0.0.1"
            if host == "localhost":
                host = "127.0.0.1"
            port = parsed.port or (443 if parsed.scheme == "https" else 80)
            path = parsed.path or "/v1/chat/completions"

            conn_cls = http.client.HTTPSConnection if parsed.scheme == "https" else http.client.HTTPConnection
            conn = conn_cls(host, port, timeout=timeout_sec)
            conn.request(
                "POST",
                path,
                body=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json", "User-Agent": "NPCCognitiveLab/40"},
            )
            resp = conn.getresponse()
            raw_body = resp.read().decode("utf-8", errors="replace")
            conn.close()

            if resp.status == 200:
                self._server_online = True
                self._last_ping_time = time.time()
                data = json.loads(raw_body)
                content = (data["choices"][0]["message"].get("content") or "").strip()
                # Extraer JSON limpio aunque venga envuelto en bloques ```json ... ```
                fenced = re.search(r"```(?:json)?\s*([\s\S]*?)```", content, re.IGNORECASE)
                candidate = fenced.group(1).strip() if fenced else content
                start = min((i for i in (candidate.find("{"), candidate.find("[")) if i != -1), default=-1)
                if start != -1:
                    candidate = candidate[start:]
                return json.loads(candidate)
        except Exception:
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
        atmo = context_location.get("atmosphere", {})
        atmo_str = atmo.get("environment_headline", "Tiempo sereno en Aethelgard")

        if interaction_mode == "general_room_primary":
            turn_instruction = "TURNO: Eres el INTERLOCUTOR PRINCIPAL. Responde directamente a la petición desde tu oficio y personalidad."
        elif interaction_mode == "general_room_secondary":
            turn_instruction = "TURNO: Eres INTERLOCUTOR SECUNDARIO. Intervén en 1 sola frase breve al margen sin quitar protagonismo."
        else:
            turn_instruction = "TURNO: Conversación PRIVADA cara a cara. Habla con atención exclusiva y confidencialidad."

        # Contexto condicional ESTRICTAMENTE ligado al rol/sala de ESTE NPC (0 tokens desperdiciados en otros NPCs)
        role_context_lines = []
        if any(k in role_low for k in ("posader", "taberner", "cociner", "cervecer")) or "taberna" in loc_id:
            role_context_lines.append(
                "- Contexto laboral: Taberna El Roble atiende de 07:00 a 00:00 (cierra a medianoche). "
                "Atiende pedidos concretos de comida/bebida con presteza (moneda: Monedas de Plata)."
            )
        elif any(k in role_low for k in ("madame", "dama", "cantora", "doncella")) or "meretrices" in loc_id:
            role_context_lines.append(
                "- Contexto de salón: Velada distinguida de tertulia, naipes, vino y laúd; "
                "corresponde galantería educada con ingenio, rechaza tajantemente cualquier zafiedad."
            )
        elif any(k in role_low for k in ("rondador", "sargento", "guardia", "centinela")):
            role_context_lines.append(
                "- Contexto de guardia: Mantén porte sobrio y protector usando tu utilería real (farol, capa, vara/lanza)."
            )
        role_block = ("\n" + "\n".join(role_context_lines)) if role_context_lines else ""

        continuity_line = (
            "\n- CONTINUIDAD: Ya habéis iniciado la charla; NO vuelvas a saludar ni repetir presentaciones."
            if has_prior_interaction else ""
        )

        sys_prompt = f"""Eres {name} ({age} años), {role} en Aethelgard.
ESTADO PAD: Placer={p:+.2f}, Arousal={a:.2f}, Dominancia={d:+.2f} ({emotion_desc} | {dominance_desc}).
Valores: {values} | Afición: {hobby} | Tono: {tone}.{inner_life_block}
ENTORNO: '{loc_name}' ({loc_type}) | Interlocutor: {interlocutor_name} | Clima/Hora: {atmo_str}.
{turn_instruction}{role_block}

DIRECTRICES DE INTERPRETACIÓN:
1. Habla con espontaneidad propia de tu oficio ({role}); evita saludos robóticos y lore-dumping.
2. Responde en 1-2 frases naturales (1 si eres secundario) concluyendo siempre con puntuación final.
3. Empieza con una breve acotación escénica entre paréntesis en TERCERA PERSONA referida a {name}.
4. Mantén límites morales firmes e inercia emocional coherente con tu estado PAD y memoria.{continuity_line}
5. AUTO-EDICIÓN DE MEMORIA (opcional): Si aprendes un dato relevante sobre {interlocutor_name} o un hecho verificable, puedes añadir al final:
<memory_ops>[{{"tool":"core_memory_append","label":"human","content":"..."}},{{"tool":"assert_bitemporal_fact","subject":"...","predicate":"...","object_value":"..."}}]</memory_ops>"""

        if memory_briefing:
            sys_prompt += f"\n\n[MEMORIA ACTIVA (Core Memory, Bi-Temporal & RRF)]:\n{memory_briefing}\n"
        return sys_prompt

    def generate_npc_response(self, npc_profile: Dict[str, Any],
                              user_message: str,
                              context_location: Dict[str, Any],
                              interlocutor_name: str = "Jugador",
                              interaction_mode: str = "direct",
                              conversation_history: Optional[List[Dict[str, Any]]] = None,
                              fallback_handler: Optional[Callable[[], Dict[str, Any]]] = None) -> Dict[str, Any]:
        """
        Envía la petición a LM Bionic con el modelo activo incluyendo el historial multi-turno.
        Si falla o está offline, ejecuta transparentemente el fallback determinista.
        """
        self._init_model_metrics(self.model_name)
        stats = self.model_metrics[self.model_name]

        has_prior = bool(conversation_history and len(conversation_history) > 0)

        if not self.enable_local_llm:
            stats["queries_total"] += 1
            stats["queries_fallback"] += 1
            if fallback_handler:
                fb = fallback_handler()
                fb["engine_used"] = "heuristic_cognitive_engine"
                return fb

        memory_briefing = ""
        cortex = npc_profile.get("cortex")
        if cortex and hasattr(cortex, "assemble_context_briefing"):
            try:
                p_val = npc_profile.get("pad", {}).get("pleasure", 0.0)
                atmo_tick = context_location.get("atmosphere", {}).get("tick", 0)
                memory_briefing = cortex.assemble_context_briefing(
                    query=user_message,
                    current_tick=atmo_tick,
                    current_valence=p_val,
                    token_budget=350
                )
            except Exception as e:
                pass

        sys_prompt = self.assemble_cognitive_system_prompt(
            npc_profile=npc_profile,
            context_location=context_location,
            interlocutor_name=interlocutor_name,
            interaction_mode=interaction_mode,
            has_prior_interaction=has_prior,
            memory_briefing=memory_briefing
        )

        payload = self._prepare_payload(
            model_id=self.model_name,
            sys_prompt=sys_prompt,
            user_message=f"{interlocutor_name} te dice: \"{user_message}\"",
            conversation_history=conversation_history,
            max_tokens=700
        )

        t_start = time.perf_counter()
        try:
            req_data = json.dumps(payload).encode("utf-8")
            url = f"{self.endpoint_url}/chat/completions"
            req = urllib.request.Request(
                url,
                data=req_data,
                headers={"Content-Type": "application/json", "User-Agent": "NPCCognitiveLab/1.0"}
            )
            with urllib.request.urlopen(req, timeout=self.timeout_sec) as resp:
                if resp.status == 200:
                    t_elapsed = time.perf_counter() - t_start
                    latency_ms = round(t_elapsed * 1000, 2)
                    data = json.loads(resp.read().decode("utf-8"))
                    msg_obj = data["choices"][0]["message"]
                    raw_content = (msg_obj.get("content") or "").strip()
                    reasoning = (msg_obj.get("reasoning_content") or "").strip()
                    finish_reason = data["choices"][0].get("finish_reason", "")

                    # Salvaguarda: Si el modelo agotó tokens en reasoning_content y content quedó vacío
                    if not raw_content:
                        # Si quedó vacío y tenemos fallback, activar fallback transparente para no mostrar comillas vacías
                        if fallback_handler:
                            fb = fallback_handler()
                            fb["engine_used"] = f"lm_bionic_fallback ({self.model_name}: reasoning exhausted tokens)"
                            return fb
                        raw_content = f"Te escucho con atención, {interlocutor_name}."

                    # Extraer y ejecutar <memory_ops> emitidas por el propio LLM (Letta self-editing)
                    clean_raw, mem_ops = MemoryToolExecutor.extract_memory_ops_from_text(raw_content)
                    applied_ops = []
                    if cortex and mem_ops:
                        atmo_tick = context_location.get("atmosphere", {}).get("tick", context_location.get("tick", 0))
                        applied_ops = MemoryToolExecutor.execute_operations(cortex, mem_ops, current_tick=atmo_tick)
                    raw_content = clean_raw

                    stage_dir = "mantiene contacto visual y responde con naturalidad"
                    speech_text = raw_content
                    if raw_content.startswith("(") and ")" in raw_content:
                        end_paren = raw_content.find(")")
                        stage_dir = raw_content[1:end_paren].strip()
                        speech_text = raw_content[end_paren + 1:].strip(' :\"\\n')

                    if not speech_text or len(speech_text.strip()) < 2:
                        if fallback_handler:
                            fb = fallback_handler()
                            fb["engine_used"] = f"lm_bionic_fallback ({self.model_name}: empty speech extracted)"
                            return fb
                        speech_text = f"Te escucho con atención, {interlocutor_name}."

                    tokens_est = max(1, len(raw_content) // 4)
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
                        "engine_used": f"lm_bionic ({self.model_name})",
                        "latency_ms": latency_ms,
                        "tokens_per_sec": tok_sec,
                        "memory_ops_applied": applied_ops
                    }
        except Exception:
            pass

        t_elapsed = time.perf_counter() - t_start
        stats["queries_total"] += 1
        stats["queries_fallback"] += 1

        if fallback_handler:
            fb = fallback_handler()
            fb["engine_used"] = "cognitive_heuristic_fallback"
            fb["latency_ms"] = round(t_elapsed * 1000, 2)
            return fb

        return {
            "npc": npc_profile.get("name"),
            "role": npc_profile.get("role"),
            "stage_direction": "asiente con sobriedad",
            "speech": f"Te sigo escuchando, {interlocutor_name}. Dime qué más te inquieta.",
            "engine_used": "safe_default_fallback",
            "latency_ms": round(t_elapsed * 1000, 2)
        }
