"""
Pruebas del Enrutador Dual LLM Local (Gemma 4 E2B + LFM3 1.7B)
(tests/test_dual_llm_router.py):
- Auto-detección y enlace automático de modelo primario (Gemma 4 E2B) y rápido (LFM3 1.7B).
- Protección anti-thrashing cuando solo hay 1 modelo cargado en `auto_dual`.
- Enrutamiento real por `task_type` / `interaction_mode` sobre servidor mock OpenAI-compatible.
- Endpoints HTTP (`/api/llm/router`, `/api/llm/benchmark` dual) y comandos CLI (`/llm_router`).
"""
import http.client
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import server as api_server
from core.llm_client import LMBionicClient
from main import AethelgardCLI


def test_auto_detection_anti_thrashing_and_task_routing():
    client = LMBionicClient(enable_local_llm=False)

    # 1. Con un solo modelo cargado en auto_dual -> NO activa dual (evita thrashing en disco)
    client._auto_bind_detected_models(["google/gemma-4-e2b", "text-embedding-nomic-embed"])
    assert client.model_name == "google/gemma-4-e2b"
    assert client.fast_model_name is None
    assert client.is_dual_routing_active() is False
    m_sec, tier_sec = client.resolve_model_for_task("general_room_secondary")
    assert m_sec == "google/gemma-4-e2b" and tier_sec == "primary"

    # 2. Al cargar ambos modelos simultáneamente (Gemma 4 E2B + LFM3 1.7B) -> activa reparto dual automático
    client._auto_bind_detected_models([
        "google/gemma-4-e2b",
        "liquid/lfm3-1.7b",
        "text-embedding-nomic-embed",
    ])
    assert client.model_name == "google/gemma-4-e2b"
    assert client.fast_model_name == "liquid/lfm3-1.7b"
    assert client.is_dual_routing_active() is True

    # Tareas primarias -> Gemma 4 E2B
    for task in ("general_room_primary", "direct_whisper", "dreaming", "system2_deep"):
        m, tier = client.resolve_model_for_task(task)
        assert m == "google/gemma-4-e2b" and tier == "primary", f"Falló tarea primaria {task}: {(m, tier)}"

    # Tareas rápidas/estructuradas -> LFM3 1.7B
    for task in ("general_room_secondary", "npc_dialogue", "expel_reflection", "book_ingestion", "tom_nli", "structured_json"):
        m, tier = client.resolve_model_for_task(task)
        assert m == "liquid/lfm3-1.7b" and tier == "fast", f"Falló tarea rápida {task}: {(m, tier)}"

    # 3. Modo single desactiva reparto explícitamente
    client.configure_router(routing_mode="single")
    assert client.is_dual_routing_active() is False
    m_json, _ = client.resolve_model_for_task("structured_json")
    assert m_json == "google/gemma-4-e2b"


def test_dual_router_end_to_end_against_mock_openai_server():
    received_models = []

    class MockLMStudioHandler(BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):
            pass

        def do_GET(self):
            if self.path.endswith("/models"):
                payload = {
                    "data": [
                        {"id": "google/gemma-4-e2b", "max_model_len": 8192},
                        {"id": "liquid/lfm3-1.7b", "max_model_len": 8192},
                    ]
                }
                raw = json.dumps(payload).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)

        def do_POST(self):
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            req_model = body.get("model", "")
            received_models.append(req_model)
            # Responder JSON si es petición de baja temperatura (structured_json), o diálogo FACS si es charla
            if body.get("temperature", 0.7) <= 0.3:
                content = json.dumps({"lesson": "Comprobar el horno antes del temporal", "ok": True})
            else:
                content = f"(sonríe con temple desde {req_model}) Buenos días, viajero."
            resp = {
                "choices": [{"message": {"content": content}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 120, "completion_tokens": 24},
            }
            raw = json.dumps(resp).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

    mock_srv = ThreadingHTTPServer(("127.0.0.1", 0), MockLMStudioHandler)
    port = mock_srv.server_address[1]
    t = threading.Thread(target=mock_srv.serve_forever, daemon=True)
    t.start()
    try:
        client = LMBionicClient(endpoint_url=f"http://127.0.0.1:{port}/v1", enable_local_llm=True)
        st = client.check_server_status(force_refresh=True)
        assert st["online"] is True
        assert st["dual_active"] is True
        assert st["active_model"] == "google/gemma-4-e2b"
        assert st["fast_model"] == "liquid/lfm3-1.7b"

        npc_prof = {"name": "Valia", "role": "Posadera", "age": 34, "pad": {"pleasure": 0.4, "arousal": 0.3, "dominance": 0.4}}
        loc = {"name": "Taberna El Roble", "space_type": "commercial"}

        # 1. Diálogo principal -> Gemma 4 E2B
        r_prim = client.generate_npc_response(npc_prof, "Hola Valia", loc, "Aventurero", interaction_mode="general_room_primary")
        assert r_prim["routed_model"] == "google/gemma-4-e2b" and r_prim["route_tier"] == "primary"

        # 2. Intervención secundaria -> LFM3 1.7B
        r_sec = client.generate_npc_response(npc_prof, "Hola a todos", loc, "Aventurero", interaction_mode="general_room_secondary")
        assert r_sec["routed_model"] == "liquid/lfm3-1.7b" and r_sec["route_tier"] == "fast"

        # 3. JSON ExpeL -> LFM3 1.7B; JSON Dreaming -> Gemma 4 E2B
        j_fast = client.request_structured_json("Extrae lección", task_type="expel_reflection")
        j_dream = client.request_structured_json("Consolida sueño", task_type="dreaming")
        assert isinstance(j_fast, dict) and j_fast.get("ok") is True
        assert isinstance(j_dream, dict) and j_dream.get("ok") is True

        assert received_models == [
            "google/gemma-4-e2b",
            "liquid/lfm3-1.7b",
            "liquid/lfm3-1.7b",
            "google/gemma-4-e2b",
        ]
        # Telemetría independiente registrada para ambos modelos
        assert client.model_metrics["google/gemma-4-e2b"]["queries_success"] == 2
        assert client.model_metrics["liquid/lfm3-1.7b"]["queries_success"] == 2

        # 4. Benchmark dual comparativo
        b_dual = client.run_dual_model_benchmark()
        assert b_dual["primary_benchmark"]["model_tested"] == "google/gemma-4-e2b"
        assert b_dual["fast_benchmark"]["model_tested"] == "liquid/lfm3-1.7b"
    finally:
        mock_srv.shutdown()
        mock_srv.server_close()


def test_router_http_api_and_cli():
    cli = AethelgardCLI(enable_local_llm=False, starter_npc="Valia")
    assert cli.execute_command("/llm_router dual_forced google/gemma-4-e2b liquid/lfm3-1.7b") is True
    assert cli.world_server.llm_client.is_dual_routing_active() is True
    assert cli.execute_command("/llm") is True

    prev_llm = api_server.world_server.llm_client.enable_local_llm
    api_server.world_server.llm_client.enable_local_llm = False
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=15)
        conn.request(
            "POST", "/api/llm/router",
            body=json.dumps({
                "routing_mode": "dual_forced",
                "primary_model": "google/gemma-4-e2b",
                "fast_model": "liquid/lfm3-1.7b",
            }).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        r1 = conn.getresponse()
        d1 = json.loads(r1.read().decode("utf-8"))
        assert r1.status == 200 and d1["dual_active"] is True
        assert d1["primary_model"] == "google/gemma-4-e2b"
        assert d1["fast_model"] == "liquid/lfm3-1.7b"

        conn.request("GET", "/api/llm/router")
        r2 = conn.getresponse()
        d2 = json.loads(r2.read().decode("utf-8"))
        assert r2.status == 200 and d2["routing_mode"] == "dual_forced"
        conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()
        api_server.world_server.llm_client.enable_local_llm = prev_llm
