"""
Suite de tests Fase 2 — Embeddings Híbridos + BM25 + RRF 5-Canales, Auto-Edición Letta,
Sistema 2 / Dreaming / Knowledge Ingestion multi-dominio, ToM dinámico + Sally-Anne,
Autonomía GOAP + CogLOD 205 NPCs y Benchmarks Científicos No Tautológicos.
"""
import http.client
import json
import threading
from http.server import ThreadingHTTPServer

from core.autonomy_engine import UtilityGOAPPlanner
from core.llm_client import LMBionicClient
from core.world_server import WorldServer
from experiments.benchmarks import ScientificBenchmarkSuite
from main import AethelgardCLI
from memory.knowledge_ingestion import KnowledgeIngestionEngine
from memory.memory_tools import MemoryToolExecutor
from memory.skill_library import ExecutableSkill, SkillStep
import server as api_server


class _FakeStructuredLLM:
    """Stub determinista para verificar la integración real de request_structured_json sin red."""
    def __init__(self, payload):
        self.payload = payload
        self.calls = 0

    def request_structured_json(self, prompt, system_prompt=None, max_tokens=350, timeout_sec=12.0):
        self.calls += 1
        return self.payload


def test_hybrid_5channel_rrf_beats_lexical_and_persists_embeddings(tmp_path):
    res = ScientificBenchmarkSuite.run_hybrid_retrieval_benchmark()
    assert res["status"] == "PASS", f"Hybrid RRF no superó baseline: {res}"
    assert res["hybrid_rrf_mrr"] > res["lexical_baseline_mrr"]
    assert res["hybrid_rrf_recall_at_3"] >= 0.80

    # Verificar que los embeddings sobreviven al ciclo guardar/cargar en SQLite
    db_file = str(tmp_path / "emb_test.db")
    ws1 = WorldServer(enable_local_llm=False)
    ag1 = ws1.get_or_create_full_agent("Valia")
    ag1.memory.cortex.record_event("Un mercader trajo especias raras de la costa.", tick=5, importance=0.8)
    assert any(m.embedding is not None and len(m.embedding) > 0 for m in ag1.memory.cortex.items.values())
    ws1.save_state(db_path=db_file)

    ws2 = WorldServer(enable_local_llm=False)
    ws2.load_state(db_path=db_file)
    ag2 = ws2.active_agents["Valia"]
    assert any(m.embedding is not None and len(m.embedding) > 0 for m in ag2.memory.cortex.items.values())


def test_memory_tool_executor_llm_tags_and_turn_extraction():
    ws = WorldServer(enable_local_llm=False)
    valia = ws.get_or_create_full_agent("Valia")
    cortex = valia.memory.cortex

    # 1. Simular salida LLM con <memory_ops>
    raw_llm = (
        "(Valia asiente con calidez) Bienvenido a la posada, viajero.\n"
        "<memory_ops>"
        '[{"tool":"core_memory_append","label":"human","content":"- Viajero de nombre Kael, aficionado al vino dulce."},'
        ' {"tool":"assert_bitemporal_fact","subject":"Kael","predicate":"bebida_favorita","object_value":"vino de Sylvia"},'
        ' {"tool":"update_entity_relation","target_entity":"Kael","relation_type":"ALLIED_WITH","sentiment":0.7,"notes":"Cliente cordial"}]'
        "</memory_ops>"
    )
    clean_speech, ops = MemoryToolExecutor.extract_memory_ops_from_text(raw_llm)
    assert "<memory_ops>" not in clean_speech
    assert len(ops) == 3

    exec_res = MemoryToolExecutor.execute_operations(cortex, ops, current_tick=12)
    assert all(r["success"] for r in exec_res)
    assert "Kael" in cortex.core_memory.get_block("human").value
    assert any(f.subject == "Kael" and f.object_value == "vino de Sylvia" for f in cortex.bi_temporal.query_current_facts())
    assert any(r.target_entity == "kael" and r.relation_type == "ALLIED_WITH" for r in cortex.relations)

    # 2. Extracción automática en susurro real (sin LLM)
    w_res = ws.whisper_direct_npc_chat(
        "Valia", "Aventurero",
        "Me llamo Dario, soy boticario y prometo traerte hierbas frescas del bosque."
    )
    assert len(w_res.get("memory_ops_applied", [])) >= 2
    assert "Dario" in cortex.core_memory.get_block("human").value
    assert "hierbas frescas" in cortex.core_memory.get_block("scratchpad").value


def test_system_prompt_is_compact_and_role_scoped():
    client = LMBionicClient(enable_local_llm=False)

    miner_prompt = client.assemble_cognitive_system_prompt(
        npc_profile={"name": "Garret", "role": "Picapedrero / Cantero", "age": 42},
        context_location={"id": "cantera_frente", "name": "Frente de la Cantera", "space_type": "public"},
        interlocutor_name="Aventurero",
    )
    assert "Madame Margot" not in miner_prompt
    assert "Taberna El Roble" not in miner_prompt
    assert "<memory_ops>" in miner_prompt
    assert len(miner_prompt) < 1600

    tavern_prompt = client.assemble_cognitive_system_prompt(
        npc_profile={"name": "Valia", "role": "Posadera y Tabernera Mayor", "age": 47},
        context_location={"id": "taberna_el_roble", "name": "Taberna El Roble", "space_type": "commercial"},
        interlocutor_name="Aventurero",
    )
    assert "Taberna El Roble" in tavern_prompt
    assert "Madame Margot" not in tavern_prompt


def test_system2_dreaming_and_multidomain_ingestion():
    ws = WorldServer(enable_local_llm=False)
    ag = ws.get_or_create_full_agent("Garret")
    ag.memory.cortex.record_event("Vimos runas brillando en la galería norte de Peña Gris.", tick=5, importance=0.9)
    ag.memory.cortex.record_event("El capitán Varek selló el paso por seguridad.", tick=8, importance=0.85)

    # 1. System 2 con LLM mock estructurado
    fake_s2 = _FakeStructuredLLM({
        "reflection": "Las runas en Peña Gris y el cordón de Varek indican un secreto antiguo que exige cautela.",
        "new_objective": "Investigar los símbolos de la galería norte con aliados de confianza",
        "scratchpad_note": "Vigilar accesos de Peña Gris",
        "belief_updates": {"agencia_propia": 0.97}
    })
    s2_res = ag.trigger_awakening("Luz rúnica en la cantera", llm_client=fake_s2)
    assert s2_res["engine_used"] == "llm_system2_deliberation"
    assert fake_s2.calls == 1
    assert "galería norte" in ag.current_goal
    assert "Peña Gris" in ag.memory.cortex.core_memory.get_block("scratchpad").value

    # 2. Ingestión multi-dominio: tratado de FORJA (no cocina)
    forge_book = (
        "El acero templado requiere carbón de fragua y enfriamiento controlado.\n\n"
        "Forja: Hoja de Acero Templado\n"
        "Usar yunque, martillo y fuelle. Materiales: lingote de acero y carbón.\n"
        "1. Calentar el acero en la fragua.\n"
        "2. Martillar sobre el yunque.\n"
    )
    ing = KnowledgeIngestionEngine.ingest_book_or_document(
        cortex=ag.memory.cortex,
        book_title="Manual de Metalurgia",
        author="Maestro Torin",
        raw_text=forge_book,
        category="forja",
        current_tick=12,
    )
    assert ing.semantic_facts_count == 1
    assert len(ing.skills_acquired) == 1
    sk = next(iter(ag.memory.cortex.skill_library.skills.values()))
    assert sk.required_station == "forja"
    assert "yunque" in sk.required_tools
    assert "lingote_acero" in sk.required_materials

    # 3. Sueño sináptico realista: consolida la noche tras estudiar, pero NO infla pasivamente sin practicar
    m_initial = sk.mastery_level
    sleep1 = ag.sleep_cycle(current_tick=20)
    assert len(sleep1["skills_consolidated"]) == 1
    m_after_night1 = sk.mastery_level
    assert m_after_night1 > m_initial

    sleep2 = ag.sleep_cycle(current_tick=116)
    assert len(sleep2["skills_consolidated"]) == 0
    assert sk.mastery_level == m_after_night1

    # Tras practicar, la siguiente noche sí vuelve a consolidar
    sk.execute_procedural_task("Garret")
    m_after_practice = sk.mastery_level
    sleep3 = ag.sleep_cycle(current_tick=212)
    assert len(sleep3["skills_consolidated"]) == 1
    assert sk.mastery_level > m_after_practice


def test_utility_goap_and_coglod_across_205_npcs():
    ws = WorldServer(enable_local_llm=False)
    bruno = ws.get_or_create_full_agent("Bruno")
    valid_locs = set(ws.locations.keys())

    # 1. Agente agotado elige descansar en casa incluso en plena mañana
    bruno.drives.energy = 0.05
    dec_tired = UtilityGOAPPlanner.choose_action(
        npc_dict=ws.npcs["Bruno"], hour=10, biome_weather_id="despejado",
        leisure_spot_id="taberna_el_roble", refuge_spot_id="taberna_el_roble",
        valid_location_ids=valid_locs, agent_obj=bruno,
    )
    assert dec_tired.selected_goal == "REST_AT_HOME"
    assert dec_tired.target_location_id == ws.npcs["Bruno"]["residence_id"]

    # 2. Temporal severo con energía alta dispara SEEK_SHELTER
    bruno.drives.energy = 0.90
    dec_storm = UtilityGOAPPlanner.choose_action(
        npc_dict=ws.npcs["Bruno"], hour=11, biome_weather_id="tormenta",
        leisure_spot_id="taberna_el_roble", refuge_spot_id="taberna_el_roble",
        valid_location_ids=valid_locs, agent_obj=bruno,
    )
    assert dec_storm.selected_goal == "SEEK_SHELTER"

    # 3. Simulación poblacional distribuye los 205 NPCs en los 3 Tiers CogLOD
    ws.simulation.set_player_focus_location("plaza_valle")
    ws.advance_simulation(6)
    tel = ws.simulation.get_autonomy_telemetry()
    tiers = tel["cog_lod_tiers"]
    assert tiers["tier_1_active_focus"] > 0
    assert tiers["tier_2_adjacent_biomes"] > 0
    assert tiers["tier_3_statistical_background"] > 0
    assert sum(tiers.values()) == 205


def test_full_scientific_benchmarks_and_phase2_api_cli(tmp_path):
    log_file = str(tmp_path / "bench_trace.json")
    report = ScientificBenchmarkSuite.run_full_scientific_suite(log_path=log_file)
    assert report["all_passed"] is True, f"Falló algún benchmark: {report}"
    assert report["benchmarks_passed"] == 20

    # Verificar CLI v40 nuevos comandos /search, /autonomy, /benchmark
    cli = AethelgardCLI(enable_local_llm=False, starter_npc="Valia")
    assert cli.execute_command("/search posada rutina") is True
    assert cli.execute_command("/autonomy") is True
    assert cli.execute_command("/benchmark") is True

    # Verificar nuevos endpoints HTTP REST Fase 2
    prev_llm = api_server.world_server.llm_client.enable_local_llm
    api_server.world_server.llm_client.enable_local_llm = False
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=120)
        conn.request(
            "POST", "/api/memory/search",
            body=json.dumps({"npc_name": "Valia", "query": "posada rutina", "top_k": 3}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        r1 = conn.getresponse()
        d1 = json.loads(r1.read().decode("utf-8"))
        assert r1.status == 200
        assert "results" in d1 and "embedding_backend" in d1

        conn.request("GET", "/api/autonomy/status")
        r2 = conn.getresponse()
        d2 = json.loads(r2.read().decode("utf-8"))
        assert r2.status == 200
        assert d2["total_npcs"] == 205

        conn.request("GET", "/api/benchmarks/run")
        r3 = conn.getresponse()
        d3 = json.loads(r3.read().decode("utf-8"))
        assert r3.status == 200
        assert d3["all_passed"] is True
        conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()
        api_server.world_server.llm_client.enable_local_llm = prev_llm


def test_web_ui_phase2_views_and_persistence_endpoints(tmp_path):
    """Verifica que web/index.html conecta todas las vistas Fase 2 y que SQLite/JSON responden vía HTTP sin fugas de handles."""
    import pathlib
    import re

    html = pathlib.Path("web/index.html").read_text(encoding="utf-8")
    # Incluir todos los módulos JS locales referenciados por <script src="..."> en web/
    script_srcs = re.findall(r'<script\s+src=["\']([^"\']+)["\']', html)
    js_bundle = "\n".join(
        pathlib.Path("web", src).read_text(encoding="utf-8")
        for src in script_srcs
        if not src.startswith(("http://", "https://"))
    )
    frontend_bundle = html + "\n" + js_bundle

    # 1. Vistas y endpoints conectados en el frontend modular (HTML + JS)
    for required_token in (
        'id="lab-tab"',
        'id="bm-tab-rrfsearch"',
        'id="btn-bm-rrfsearch"',
        "/api/autonomy/status",
        "/api/memory/search",
        "/api/benchmarks/run",
        "/api/persistence/save",
        "/api/persistence/load",
        "/api/persistence/export",
    ):
        assert required_token in frontend_bundle, f"Falta integración UI: {required_token}"

    # 2. Todos los IDs lab-* y bm-rrf-* referenciados por JS existen en el DOM de web/index.html
    all_ids = set(re.findall(r'\bid=["\']([^"\']+)["\']', html))
    ref_ids = set(re.findall(r"getElementById\(['\"]((?:lab-|bm-rrf-|btn-run-sci-bench)[^'\"]*)['\"]\)", frontend_bundle))
    assert ref_ids, "Se esperaban referencias DOM para vistas Fase 2"
    missing = ref_ids - all_ids
    assert not missing, f"IDs referenciados en JS pero ausentes en HTML: {missing}"

    # 3. Verificación HTTP en vivo de persistencia SQLite + JSON y limpieza de archivo en Windows
    prev_llm = api_server.world_server.llm_client.enable_local_llm
    api_server.world_server.llm_client.enable_local_llm = False
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        db_file = str(tmp_path / "ui_test.db")
        json_file = str(tmp_path / "ui_export.json")
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=120)

        conn.request("POST", "/api/persistence/save", body=json.dumps({"db_path": db_file}).encode("utf-8"), headers={"Content-Type": "application/json"})
        r_save = conn.getresponse()
        d_save = json.loads(r_save.read().decode("utf-8"))
        assert r_save.status == 200 and d_save["success"] is True

        conn.request("POST", "/api/persistence/load", body=json.dumps({"db_path": db_file}).encode("utf-8"), headers={"Content-Type": "application/json"})
        r_load = conn.getresponse()
        d_load = json.loads(r_load.read().decode("utf-8"))
        assert r_load.status == 200 and d_load["success"] is True

        conn.request("POST", "/api/persistence/export", body=json.dumps({"output_path": json_file}).encode("utf-8"), headers={"Content-Type": "application/json"})
        r_exp = conn.getresponse()
        d_exp = json.loads(r_exp.read().decode("utf-8"))
        assert r_exp.status == 200 and d_exp["success"] is True
        assert pathlib.Path(json_file).exists()

        # Verificar que /api/autonomy/status inicializa CogLOD Tiers en 205 NPCs incluso sin step previo
        conn.request("GET", "/api/autonomy/status")
        r_auto = conn.getresponse()
        d_auto = json.loads(r_auto.read().decode("utf-8"))
        assert r_auto.status == 200
        tiers = d_auto["cog_lod_tiers"]
        assert sum(tiers.values()) == 205
        assert tiers["tier_3_statistical_background"] > 0

        # Verificar que el motor cartográfico 2D v40 se sirve correctamente y /api/spatial/map expone 20 biomas y 30 pasos
        conn.request("GET", "/cartography_engine.js")
        r_js = conn.getresponse()
        js_body = r_js.read().decode("utf-8")
        assert r_js.status == 200
        assert "ORBIS AETHELGARDIS" in js_body
        assert "renderCartographyMap2D" in js_body
        assert not re.search(r"(?:fillStyle|strokeStyle)\s*=\s*['\"][^'\"]*var\(--", js_body)

        conn.request("GET", "/api/spatial/map")
        r_sp = conn.getresponse()
        d_sp = json.loads(r_sp.read().decode("utf-8"))
        assert r_sp.status == 200
        assert len(d_sp["biomes"]) == 20
        assert d_sp["total_passes"] == 30

        conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()
        api_server.world_server.llm_client.enable_local_llm = prev_llm

