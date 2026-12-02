"""
Suite de regresión del Bloque 1 — Rendimiento GOAP/ONNX, concurrencia HTTP/LLM,
seguridad en /api/persistence/*, cotas de memoria y ausencia de except-pass silenciosos.
"""
import ast
import glob
import http.client
import json
import os
import threading
import time
from http.server import ThreadingHTTPServer

import server as api_server
from core.autonomy_engine import UtilityGOAPPlanner
from core.character_sheet import CharacterSheet, FixedIdentity
from core.llm_client import LMBionicClient
from core.planner import AtomicAction, AutoCurriculum
from core.social_bonds_engine import SocialBondsEngine
from core.social_institutions import SocialInstitutionsManager
from core.world_server import WorldServer
from memory.memory_graph import CognitiveMemoryGraph


def test_unhydrated_goap_memoization_is_lossless():
    """La memoización de NPCs no hidratados debe producir decisiones idénticas a choose_action."""
    ws = WorldServer(enable_local_llm=False)
    sample_npcs = list(ws.npcs.values())[:25]
    valid_locs = set(ws.locations.keys())

    for hour in (2, 8, 13, 18, 23):
        for weather in ("despejado", "tormenta"):
            for k in list(ws.chronos.biome_weathers.keys()):
                ws.chronos.biome_weathers[k] = weather
            for npc in sample_npcs:
                # 1ra llamada (puebla caché) y 2da llamada (acierto de caché)
                t1 = ws.simulation._determine_target_location(npc, hour, weather)
                d1 = dict(ws.simulation.last_decisions[npc["name"]])
                t2 = ws.simulation._determine_target_location(npc, hour, weather)
                d2 = dict(ws.simulation.last_decisions[npc["name"]])
                assert t1 == t2
                assert d1 == d2

                # Comparar contra cálculo directo sin caché
                work_loc = ws.locations.get(npc.get("workplace_id", "plaza_valle"))
                region = work_loc.region if work_loc else "valle"
                from core.spatial_topology import SpatialTopologyNetwork
                b_node = SpatialTopologyNetwork.BIOMES.get(region)
                refuge_id = b_node.refuge_location_id if b_node else npc.get("residence_id", "plaza_valle")
                leisure_id = ws.simulation.LEISURE_SPOTS.get(region, npc.get("residence_id", "plaza_valle"))
                direct = UtilityGOAPPlanner.choose_action(
                    npc_dict=npc,
                    hour=hour,
                    biome_weather_id=weather,
                    leisure_spot_id=leisure_id,
                    refuge_spot_id=refuge_id,
                    valid_location_ids=valid_locs,
                    agent_obj=None,
                    narrative_fields=None,
                )
                assert t1 == direct.target_location_id
                assert d1["selected_goal"] == direct.selected_goal


def test_llm_client_check_server_status_does_not_mutate_endpoint_url():
    """check_server_status nunca debe mutar self.endpoint_url mientras consulta /api/v0/models."""
    client = LMBionicClient(endpoint_url="http://localhost:1234/v1", enable_local_llm=True)
    observed_endpoints = []
    seen_overrides = []

    def fake_http(method, subpath, payload=None, timeout_sec=10.0, base_url_override=None):
        seen_overrides.append((subpath, base_url_override))
        time.sleep(0.08)
        if subpath == "/api/v0/models":
            return 200, json.dumps({"data": [{"id": "google/gemma-4-e2b", "state": "loaded"}]})
        return 404, "{}"

    client._http_json_request = fake_http

    stop_flag = threading.Event()

    def observer():
        while not stop_flag.is_set():
            observed_endpoints.append(client.endpoint_url)
            time.sleep(0.005)

    th = threading.Thread(target=observer, daemon=True)
    th.start()
    try:
        st = client.check_server_status(force_refresh=True)
    finally:
        stop_flag.set()
        th.join(timeout=1.0)

    assert st["online"] is True
    assert observed_endpoints, "El hilo observador debió registrar lecturas de endpoint_url"
    assert all(ep == "http://localhost:1234/v1" for ep in observed_endpoints)
    assert any(sub == "/api/v0/models" and ov == "http://localhost:1234" for sub, ov in seen_overrides)


def test_http_reads_not_blocked_by_slow_llm_chat():
    """Las peticiones GET de lectura (/api/world) no deben congelarse durante una llamada lenta al LLM en /api/chat/whisper."""
    orig_gen = api_server.world_server.llm_client.generate_npc_response
    orig_en = api_server.world_server.llm_client.enable_local_llm
    llm_entered = threading.Event()

    def slow_mock_generate(*args, **kwargs):
        llm_entered.set()
        time.sleep(0.45)
        return {
            "npc": "Valia",
            "role": "Posadera",
            "stage_direction": "(atiende con serenidad)",
            "speech": "Aquí seguimos atendiendo la posada.",
            "engine_used": "mock_slow_llm",
            "pending_memory_ops": [],
            "memory_ops_applied": [],
        }

    api_server.world_server.llm_client.enable_local_llm = True
    api_server.world_server.llm_client.generate_npc_response = slow_mock_generate

    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    srv_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    srv_thread.start()

    try:
        whisper_result = {}

        def run_slow_whisper():
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            payload = json.dumps({
                "npc_name": "Valia",
                "player_name": "Aventurero",
                "message": "Reflexiona profundamente sobre el futuro del comercio del valle y sus estaciones."
            }).encode("utf-8")
            conn.request("POST", "/api/chat/whisper", body=payload, headers={"Content-Type": "application/json"})
            r = conn.getresponse()
            whisper_result["status"] = r.status
            whisper_result["body"] = json.loads(r.read().decode("utf-8"))
            conn.close()

        chat_thread = threading.Thread(target=run_slow_whisper, daemon=True)
        chat_thread.start()

        assert llm_entered.wait(timeout=2.0), "La llamada simulada al LLM debió iniciarse"

        # Mientras el LLM duerme 450ms, GET /api/world debe responder al instante (<200ms)
        t0 = time.perf_counter()
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        conn.request("GET", "/api/world")
        r = conn.getresponse()
        _ = r.read()
        conn.close()
        read_dt = time.perf_counter() - t0

        chat_thread.join(timeout=3.0)
        assert r.status == 200
        assert read_dt < 0.25, f"GET /api/world tardó {read_dt:.3f}s y quedó bloqueado por el LLM"
        assert whisper_result.get("status") == 200
        assert whisper_result["body"]["engine_used"] == "mock_slow_llm"
    finally:
        httpd.shutdown()
        httpd.server_close()
        api_server.world_server.llm_client.generate_npc_response = orig_gen
        api_server.world_server.llm_client.enable_local_llm = orig_en


def test_persistence_endpoints_block_path_traversal_and_bad_extensions(tmp_path):
    """Los endpoints /api/persistence/* deben bloquear path traversal y extensiones arbitrarias."""
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    srv_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    srv_thread.start()

    try:
        def post_raw(path, payload):
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            conn.request("POST", path, body=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"})
            r = conn.getresponse()
            body = json.loads(r.read().decode("utf-8"))
            conn.close()
            return r.status, body

        for bad_path in (
            "../../server.py",
            "../evil.db",
            os.path.join(api_server.BASE_DIR, "server.py"),
            os.path.join(api_server.BASE_DIR, "outside_data.db"),
            "notes.txt",
        ):
            st, body = post_raw("/api/persistence/save", {"db_path": bad_path})
            assert st == 400, f"Debió rechazar {bad_path}, obtuvo {st}: {body}"
            assert "error" in body

        st_exp, _ = post_raw("/api/persistence/export", {"output_path": "../../hack.json"})
        assert st_exp == 400

        # Ruta válida en tmp_path con extensión .db sigue permitida
        valid_db = str(tmp_path / "safe_test.db")
        st_ok, body_ok = post_raw("/api/persistence/save", {"db_path": valid_db})
        assert st_ok == 200 and body_ok.get("success") is True
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_bounded_collections_prevent_unbounded_growth():
    """Las estructuras históricas acotadas no crecen sin techo en simulaciones multi-año."""
    # 1. MoralLedger y SocialInstitutionsManager
    inst = SocialInstitutionsManager("Valia")
    for i in range(320):
        inst.moral_ledger.record_favor(f"Vecino_{i}", 0.2, f"Favor {i}")
    assert len(inst.moral_ledger.entries) <= inst.moral_ledger.MAX_ENTRIES

    for i in range(100):
        c = inst.create_contract(f"Socio_{i}", f"Acuerdo {i}", "5 MP", current_tick=i, duration_ticks=5)
        if i < 95:
            inst.fulfill_contract(c.id)
    active_cnt = sum(1 for c in inst.active_contracts if c.status == "active")
    closed_cnt = sum(1 for c in inst.active_contracts if c.status != "active")
    assert active_cnt == 5
    assert closed_cnt <= inst.MAX_ARCHIVED_CONTRACTS

    # 2. CognitiveMemoryGraph.memories y VanguardCognitiveCortex.relations
    mg = CognitiveMemoryGraph("Bruno", role="Herrero")
    emb = mg.cortex.embedding_engine
    prev_cpu = emb.enable_local_cpu_model
    prev_model = emb._local_model
    emb.enable_local_cpu_model = False
    emb._local_model = None
    try:
        for i in range(280):
            mg.cortex.add_entity_relation("Bruno", f"Entidad_{i}", "KNOWS", weight=0.4, tick=i)
        assert len(mg.cortex.relations) <= 250

        for i in range(260):
            mg.add_memory(f"Evento {i}", 0.5, 0.1, tick=i)
        assert len(mg.memories) <= 250
    finally:
        emb.enable_local_cpu_model = prev_cpu
        emb._local_model = prev_model

    # 3. SocialBondsEngine pruning preserves close_friends while pruning stale strangers
    sb = SocialBondsEngine()
    close_bd = sb.record_social_interaction("Valia", "Bruno", delta_affinity=+0.8, delta_trust=+0.5, tick=10)
    assert close_bd.stage == "close_friend"
    for i in range(2550):
        sb.record_social_interaction(f"N_{i}", f"M_{i}", delta_affinity=0.01, tick=10)
    pruned = sb.prune_stale_stranger_bonds(current_tick=500, max_bonds=2500)
    assert pruned > 0
    assert sb.get_bond("Valia", "Bruno") is not None

    # 4. Planner failure_history & CharacterSheet role_history / books_read
    ac = AutoCurriculum("Bruno")
    for i in range(130):
        act = AtomicAction(id=f"a_{i}", description=f"Acción {i}", action_type="work", target="herreria_valle")
        ac.on_task_failure(act, "falta hierro", mg)
    assert len(ac.failure_history) <= 100

    cs = CharacterSheet(FixedIdentity(name="Bruno", age=40, gender="Masculino", cognitive_style="Metódico"), "Herrero")
    for i in range(130):
        cs.change_role(f"Rol_{i}", "rotación")
    assert len(cs.role_history) <= 100
    for i in range(220):
        cs.knowledge.record_book_read(f"Libro_{i}", "Autor", "oficio", [])
    assert len(cs.knowledge.books_read) <= 200


def test_zero_silent_except_pass_in_core_memory_server():
    """No debe quedar ningún bloque silencioso `except ...: pass` en core/, memory/ o server.py."""
    files = glob.glob("core/**/*.py", recursive=True) + glob.glob("memory/**/*.py", recursive=True) + ["server.py"]
    silent = []
    for f in files:
        tree = ast.parse(open(f, encoding="utf-8").read(), filename=f)
        for node in ast.walk(tree):
            if isinstance(node, ast.ExceptHandler) and len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                silent.append(f"{f}:{node.lineno}")
    assert silent == [], f"Quedan bloques except-pass silenciosos: {silent}"
