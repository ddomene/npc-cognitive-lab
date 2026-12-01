"""
Suite de tests Fase 1 — Persistencia SQLite, Exportación JSON, CLI v40 y API REST.
"""
import http.client
import json
import threading
from http.server import ThreadingHTTPServer

from core.resource_market import CityResourceMarket
from core.world_server import WorldServer
from main import AethelgardCLI
from memory.knowledge_ingestion import KnowledgeIngestionEngine
import server as api_server


def test_sqlite_roundtrip_and_json_export(tmp_path):
    db_file = str(tmp_path / "test_aethelgard.db")
    export_file = str(tmp_path / "export_snapshot.json")

    ws1 = WorldServer(enable_local_llm=False)
    mkt1 = CityResourceMarket()
    first_plot_id = next(iter(ws1.buildable_plots.keys()))
    ws1.advance_simulation(12)
    ws1.contribute_to_buildable_plot(first_plot_id, "Aventurero", 1000, 1000, "Biblioteca del Valle")

    ws1.inject_npc_cognitive_memory("Valia", preset_id="awakened_existential")
    tressa = ws1.get_or_create_full_agent("Tressa")
    KnowledgeIngestionEngine.ingest_book_or_document(
        cortex=tressa.memory.cortex,
        book_title="Manual de Caldos",
        author="Gaston",
        raw_text="El tomillo sirve para dar aroma.\n\nReceta: Sopa de Cordero\n1. Cocer cordero.\n",
        category="cocina",
        current_tick=ws1.chronos.tick,
    )
    ws1.whisper_direct_npc_chat("Valia", "Aventurero", "Hola Valia, ¿cómo va la posada?")

    save_res = ws1.save_state(db_path=db_file, city_market=mkt1)
    assert save_res["success"] is True
    assert save_res["agents_saved"] >= 2

    exp_res = ws1.export_state_json(output_path=export_file, db_path=db_file, city_market=mkt1)
    assert exp_res["success"] is True
    with open(export_file, encoding="utf-8") as fh:
        exported = json.load(fh)
    assert exported["chronos"]["tick"] == 12
    assert "Valia" in exported["agents"]
    assert "Tressa" in exported["agents"]

    # Restaurar en una instancia completamente nueva de WorldServer
    ws2 = WorldServer(enable_local_llm=False)
    mkt2 = CityResourceMarket()
    load_res = ws2.load_state(db_path=db_file, city_market=mkt2)
    assert load_res["success"] is True
    assert ws2.chronos.tick == 12
    assert ws2.buildable_plots[first_plot_id].is_constructed is True
    assert ws2.buildable_plots[first_plot_id].building_name == "Biblioteca del Valle"

    valia2 = ws2.active_agents["Valia"]
    assert valia2.autonomy_unlocked is True
    assert any(m.modality == "DIALOGUE" for m in valia2.memory.cortex.items.values())
    assert any("reloj circadiano" in f.object_value for f in valia2.memory.cortex.bi_temporal.query_current_facts())

    tressa2 = ws2.active_agents["Tressa"]
    assert len(tressa2.memory.cortex.skill_library.skills) == 1
    assert len(tressa2.memory.cortex.archival_documents) == 1


def test_cli_v40_commands(tmp_path, capsys):
    cli = AethelgardCLI(enable_local_llm=False, starter_npc="Valia")
    db_file = str(tmp_path / "cli_state.db")
    json_file = str(tmp_path / "cli_export.json")

    commands = [
        "/world",
        "/where",
        "/npcs Valia",
        "/presets",
        "/seed awakened_existential",
        "/facts",
        "/coremem persona",
        "/brain Valia",
        "/market",
        "/tick 4",
        "/scenario 1",
        "/scenario 3",
        f"/save {db_file}",
        f"/export {json_file}",
        f"/load {db_file}",
    ]
    for c in commands:
        assert cli.execute_command(c) is True
    assert cli.execute_command("/exit") is False

    out = capsys.readouterr().out
    assert "Aethelgard" in out
    assert "Monedas de Plata" in out or "MP" in out


def test_http_api_integration(tmp_path):
    # Desactivar LLM externo durante el test HTTP para respuestas deterministas rápidas
    prev_llm = api_server.world_server.llm_client.enable_local_llm
    api_server.world_server.llm_client.enable_local_llm = False

    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()

    try:
        def get_json(path):
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            conn.request("GET", path)
            r = conn.getresponse()
            body = r.read().decode("utf-8")
            conn.close()
            assert r.status == 200, f"GET {path} -> {r.status}: {body}"
            return json.loads(body)

        def post_json(path, payload):
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            conn.request("POST", path, body=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"})
            r = conn.getresponse()
            body = r.read().decode("utf-8")
            conn.close()
            assert r.status == 200, f"POST {path} -> {r.status}: {body}"
            return json.loads(body)

        status = get_json("/api/status")
        assert status["total_npcs"] == 205
        assert status["total_locations"] == 162

        audit = get_json("/api/memory/audit")
        assert audit["population_count"] >= 1

        inj = post_json("/api/npc/inject_memory", {"npc_name": "Rosalía", "preset_id": "court_diplomat_secrets"})
        assert inj["success"] is True

        # Chat inmediato debe ver los hechos sembrados por /api/npc/inject_memory
        w_res = post_json("/api/chat/whisper", {
            "npc_name": "Rosalía",
            "player_name": "Aventurero",
            "message": "¿Qué sabes de La puerta rúnica de Peña Gris?"
        })
        assert "decision_gate" in w_res["engine_used"]
        assert "dinastía imperial" in w_res["speech"]

        brain = get_json("/api/npc/brain?name=Rosal%C3%ADa")
        assert brain["epistemic_graph"]["data_source"] == "real_cognitive_cortex"

        step_res = post_json("/api/simulation/step", {"steps": 10})
        assert step_res["ticks_advanced"] == 10

        db_path = str(tmp_path / "api_test.db")
        save_res = post_json("/api/persistence/save", {"db_path": db_path})
        assert save_res["success"] is True
        assert save_res["agents_saved"] >= 1

    finally:
        httpd.shutdown()
        httpd.server_close()
        api_server.world_server.llm_client.enable_local_llm = prev_llm
