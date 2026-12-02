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


def test_secondary_bypass_when_primary_resolved_by_fast_decision_gate():
    """Cuando FastDecisionGate resuelve al hablante primario, el secundario NO invoca al LLM (0 tokens)."""
    from core.world_server import WorldServer

    ws = WorldServer(enable_local_llm=False)
    ws.record_reputation_deed(
        "Valia", "Malcor", "scam_fraud",
        "Malcor intentó estafar con monedas falsas de plomo",
        silver_amount=20.0,
    )
    taberna = ws.locations["taberna_el_roble"]
    for name in ("Valia", "Tressa"):
        prev = ws.npcs[name].get("current_location")
        if prev and prev != "taberna_el_roble" and prev in ws.locations and name in ws.locations[prev].occupants:
            ws.locations[prev].occupants.remove(name)
        ws.npcs[name]["current_location"] = "taberna_el_roble"
        if name not in taberna.occupants:
            taberna.occupants.append(name)

    llm_calls = []
    ws.llm_client.enable_local_llm = True
    ws.llm_client._server_online = True
    orig_gen = ws.llm_client.generate_npc_response

    def spy_generate(*args, **kwargs):
        llm_calls.append(kwargs.get("interaction_mode"))
        return orig_gen(*args, **kwargs)

    ws.llm_client.generate_npc_response = spy_generate
    res = ws.broadcast_general_room_chat("taberna_el_roble", "Malcor", "Quiero comprarte dos jarras, ¿aceptas mis monedas?")
    assert len(llm_calls) == 0, f"No debía invocar al LLM cuando el primario resolvió por FastDecisionGate: {llm_calls}"
    resps = res["npc_responses"]
    assert len(resps) >= 1
    assert "decision_gate" in resps[0]["engine_used"]
    assert resps[0]["tokens_used"] == 0
    if len(resps) >= 2:
        assert resps[1]["engine_used"] == "decision_gate_secondary_bypass"
        assert resps[1]["tokens_used"] == 0


def test_secondary_budget_80_tokens_and_reasoning_effort_none():
    """Verifica que general_room_secondary acota max_tokens=80, sin <memory_ops> y con reasoning_effort='none'."""
    captured_payloads = []

    class CaptureHandler(BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):
            pass

        def do_GET(self):
            raw = json.dumps({"data": [{"id": "google/gemma-4-e2b"}, {"id": "lfm3-1.7b"}]}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode("utf-8"))
            captured_payloads.append(body)
            resp = {
                "choices": [{"message": {"content": '(asiente brevemente) "Cierto, el grano está escaso."'}}],
                "usage": {"prompt_tokens": 90, "completion_tokens": 14},
            }
            raw = json.dumps(resp).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

    srv = ThreadingHTTPServer(("127.0.0.1", 0), CaptureHandler)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        client = LMBionicClient(endpoint_url=f"http://127.0.0.1:{port}/v1", enable_local_llm=True)
        client.check_server_status(force_refresh=True)
        npc_prof = {"name": "Tressa", "role": "Cocinera", "age": 31, "pad": {"pleasure": 0.3, "arousal": 0.3, "dominance": 0.3}}
        loc = {"name": "Taberna El Roble", "space_type": "commercial"}

        client.generate_npc_response(npc_prof, "¿Cómo va la harina?", loc, "Aventurero", interaction_mode="general_room_primary")
        client.generate_npc_response(npc_prof, "¿Cómo va la harina?", loc, "Aventurero", interaction_mode="general_room_secondary")

        assert len(captured_payloads) == 2
        prim_pl, sec_pl = captured_payloads
        assert prim_pl["max_tokens"] == 220
        assert prim_pl["reasoning_effort"] == "none"
        assert sec_pl["max_tokens"] == 80
        assert sec_pl["reasoning_effort"] == "none"
        sec_sys = sec_pl["messages"][0]["content"]
        assert "<memory_ops>" not in sec_sys
    finally:
        srv.shutdown()
        srv.server_close()


def test_stage_direction_parser_cleans_gemma_double_parens_and_lfm3_multiturn():
    """Valida la limpieza de dobles paréntesis ((...)) de Gemma 4 y multi-párrafos en secundario LFM3."""
    s1, t1 = LMBionicClient._parse_stage_direction_and_speech(
        '((Valia frunce ligeramente el ceño, mirando el mostrador) "Me preocupa sobre todo la cosecha, Aventurero.")'
    )
    assert s1 == "Valia frunce ligeramente el ceño, mirando el mostrador"
    assert t1 == "Me preocupa sobre todo la cosecha, Aventurero."

    s2, t2 = LMBionicClient._parse_stage_direction_and_speech(
        '((Valia se detiene en seco, pausa reflexiva) ") "La ley fiscal es un asunto complicado, Aventurero."'
    )
    assert s2 == "Valia se detiene en seco, pausa reflexiva"
    assert t2 == "La ley fiscal es un asunto complicado, Aventurero."

    s3, t3 = LMBionicClient._parse_stage_direction_and_speech(
        '(Lyra señala la ventana) "El viento trae rumores del norte."\n\n((finge sorber su taza) "Y otro párrafo que sobra")',
        single_turn=True,
    )
    assert s3 == "Lyra señala la ventana"
    assert t3 == "El viento trae rumores del norte."

