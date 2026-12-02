"""
Pruebas de Fase 3: Mundo Vivo en Bucle Cerrado (tests/test_phase3_living_world.py).
Valida de principio a fin los 3 bucles causales fundamentales del proyecto:
1. Ayuda -> Gratitud a semanas vista (14 días / 1.344 ticks + 14 ciclos de sueño/poda + SQLite).
2. Estafa -> Bloqueo comercial inmediato (0 tokens) + difusión gremial de rumor -> desconfianza en colega.
3. Lectura de tratado técnico -> ExecutableSkill + nuevo producto en CityResourceMarket +
   producción autónoma + compra real + persistencia SQLite.
4. Detección de actos en diálogo natural + endpoints HTTP REST + comandos CLI v40.
"""
import http.client
import json
import threading
from http.server import ThreadingHTTPServer

import server as api_server
from core.decision_gating import FastDecisionGate
from core.emergent_economy import EmergentEconomyEngine
from core.resource_market import CityResourceMarket
from core.world_server import WorldServer
from experiments.benchmarks import ScientificBenchmarkSuite
from main import AethelgardCLI
from memory.social_diffusion import SocialKnowledgeDiffusionEngine


def test_gratitude_survives_two_weeks_sleep_pruning_and_sqlite_reload(tmp_path):
    ws = WorldServer(enable_local_llm=False)
    market = CityResourceMarket()
    bruno = ws.get_or_create_full_agent("Bruno")
    ws.chronos.tick = 10

    res_deed = ws.record_reputation_deed(
        npc_name="Bruno",
        player_name="Aventurero",
        deed_type="help_aid",
        description="Aportó harina de urgencia y saldó la tasa aduanera de la tahona",
        silver_amount=30.0,
    )
    assert res_deed["success"] is True
    assert res_deed["policy"]["tier"] == "TRUSTED_BENEFACTOR"
    assert res_deed["policy"]["price_multiplier"] == 0.80

    # Simular 14 días (1.344 ticks) con ruido trivial y 14 ciclos nocturnos de Dreaming
    pruned_total = 0
    for day in range(1, 15):
        t = 10 + day * 96
        ws.chronos.tick = t
        bruno.memory.cortex.record_event(f"Día {day}: barrió polvo del umbral.", tick=t - 10, importance=0.15, valence=0.0)
        bruno.memory.cortex.record_event(f"Día {day}: dobló sacos vacíos.", tick=t - 5, importance=0.18, valence=0.0)
        sl = bruno.sleep_cycle(current_tick=t)
        pruned_total += sl["pruned_count"]

    assert pruned_total >= 20, f"Se esperaba poda de ruido trivial; podados={pruned_total}"

    # Persistir a SQLite y recargar en una instancia totalmente nueva
    db_file = str(tmp_path / "phase3_gratitude.db")
    ws.save_state(db_path=db_file, city_market=market)

    ws2 = WorldServer(enable_local_llm=False)
    mkt2 = CityResourceMarket()
    load_r = ws2.load_state(db_path=db_file, city_market=mkt2)
    assert load_r["success"] is True
    assert ws2.chronos.tick == 10 + 14 * 96

    # Verificar recuperación semántica del hito y descuento comercial activo
    search = ws2.search_npc_memory("Bruno", "ayuda harina tasa aduanera tahona", top_k=3)
    assert any("ayud" in r["content"].lower() or "gratitud" in r["content"].lower() for r in search["results"])

    trade = ws2.execute_player_trade("Bruno", "Aventurero", "harina", quantity=1.0, city_market=mkt2)
    assert trade["success"] is True
    assert trade["policy"]["tier"] == "TRUSTED_BENEFACTOR"
    assert trade["transaction"]["price_multiplier"] == 0.80
    assert trade["transaction"]["unit_price"] < trade["transaction"]["base_unit_price"]


def test_fraud_triggers_0token_block_and_guild_rumor_contagion(tmp_path):
    ws = WorldServer(enable_local_llm=False)
    market = CityResourceMarket()
    valia = ws.get_or_create_full_agent("Valia")
    bruno = ws.get_or_create_full_agent("Bruno")

    # 1. Estafa directa a Valia (vía diálogo natural)
    ws.whisper_direct_npc_chat("Valia", "Aventurero", "Te he timado con monedas falsas de plomo.")

    rep_valia = ws.get_reputation_status("Valia", player_name="Aventurero", city_market=market)
    assert rep_valia["policy"]["tier"] == "BLACKLISTED_FRAUDSTER"
    assert rep_valia["policy"]["allow_trade"] is False

    # Bloqueo directo en compra y en FastDecisionGate (0 tokens)
    tx_v = ws.execute_player_trade("Valia", "Aventurero", "cebada_malta", 1.0, city_market=market)
    assert tx_v["success"] is False and tx_v["blocked_by_distrust"] is True

    # 2. Difusión social gremial Valia -> Bruno
    evs = SocialKnowledgeDiffusionEngine.diffuse_knowledge_in_location(
        location_id="taberna_el_roble",
        present_agents=[valia, bruno],
        current_tick=ws.chronos.tick + 1,
        diffusion_probability=1.0,
    )
    assert any(e.knowledge_type == "REPUTATION_ALERT" and e.receiver_npc == "Bruno" for e in evs)

    # 3. Bruno (colega avisado de oídas) queda en SUSPICIOUS (+30% caución) y la sospecha ToM sobrevive a SQLite
    rep_b = ws.get_reputation_status("Bruno", player_name="Aventurero", city_market=market)
    assert rep_b["policy"]["tier"] == "SUSPICIOUS"
    assert rep_b["policy"]["price_multiplier"] == 1.30
    assert rep_b["policy"]["suspicion_level"] >= 0.30

    db_file = str(tmp_path / "phase3_fraud.db")
    ws.save_state(db_path=db_file, city_market=market)
    ws_reloaded = WorldServer(enable_local_llm=False)
    mkt_reloaded = CityResourceMarket()
    ws_reloaded.load_state(db_path=db_file, city_market=mkt_reloaded)

    rep_b_reloaded = ws_reloaded.get_reputation_status("Bruno", player_name="Aventurero", city_market=mkt_reloaded)
    assert rep_b_reloaded["policy"]["suspicion_level"] >= 0.30
    assert rep_b_reloaded["policy"]["tier"] == "SUSPICIOUS"


def test_treatise_learning_creates_market_product_and_autonomous_production(tmp_path):
    ws = WorldServer(enable_local_llm=False)
    market = CityResourceMarket()
    tressa = ws.get_or_create_full_agent("Tressa")
    initial_silver = tressa.sheet.inventory.silver_coins

    treatise = (
        "Receta: Estofado Especiado de Ciervo del Bosque.\n"
        "Ingredientes: carne de ciervo, bayas de enebro, cebollas y vino de Sylvia.\n"
        "Preparación: Sellar en caldero de hierro con bayas y cocer lentamente."
    )
    res = ws.ingest_treatise_and_update_offer(
        npc_name="Tressa",
        book_title="Compendio Gastronómico de Aethelgard",
        author="Maestro Gaston",
        raw_text=treatise,
        category="cocina",
        city_market=market,
    )
    assert res["success"] is True
    added = res["market_products_added"]
    assert len(added) >= 1
    cid = added[0]["id"]

    # Gate de 0 tokens anuncia el producto nuevo
    gate = FastDecisionGate.evaluate_request(
        npc_profile={**ws.npcs["Tressa"], "cortex": tressa.memory.cortex},
        user_message="¿Qué vendes hoy en tu cocina?",
        location_context={"id": "taberna_el_roble", "name": "Taberna El Roble", "tick": 1, "player_name": "Aventurero"},
        cortex=tressa.memory.cortex,
        agent_obj=tressa,
    )
    assert gate.verdict == "QUERY_COMMERCIAL_OFFER"
    assert gate.tokens_used == 0
    assert "ciervo" in (gate.direct_speech or "").lower()

    # Compra directa descuenta stock y acredita plata al artesano
    tx = ws.execute_player_trade("Tressa", "Aventurero", cid, quantity=2.0, city_market=market)
    assert tx["success"] is True
    assert tx["transaction"]["remaining_stock"] == 2.0
    assert tressa.sheet.inventory.silver_coins > initial_silver

    # Producción autónoma del artesano repone stock cuando baja de 6
    produced = EmergentEconomyEngine.execute_npc_autonomous_production(tressa, market, current_tick=5)
    assert len(produced) >= 1
    assert market.get_commodity(cid).total_stock == 4.0

    # Persiste en SQLite con productor y libro de origen
    db_file = str(tmp_path / "phase3_market.db")
    ws.save_state(db_path=db_file, city_market=market)
    ws2 = WorldServer(enable_local_llm=False)
    mkt2 = CityResourceMarket()
    ws2.load_state(db_path=db_file, city_market=mkt2)
    c2 = mkt2.get_commodity(cid)
    assert c2 is not None
    assert c2.producer_npc == "Tressa"
    assert c2.origin_book == "Compendio Gastronómico de Aethelgard"


def test_phase3_http_api_cli_and_9_scientific_benchmarks():
    # 1. Los 9 benchmarks científicos (Fases 1–3) pasan al 100%
    rep = ScientificBenchmarkSuite.run_full_scientific_suite()
    assert rep["all_passed"] is True, f"Benchmarks fallidos: {rep}"
    assert rep["benchmarks_passed"] == 20 and rep["benchmarks_total"] == 20

    # 2. Comandos CLI Fase 3
    cli = AethelgardCLI(enable_local_llm=False, starter_npc="Bruno")
    assert cli.execute_command("/reputation") is True
    assert cli.execute_command("/deed help Salvó la carga de harina") is True
    assert cli.execute_command("/trade harina 1") is True

    # 3. Endpoints HTTP REST Fase 3
    prev_llm = api_server.world_server.llm_client.enable_local_llm
    api_server.world_server.llm_client.enable_local_llm = False
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=15)

        conn.request("GET", "/api/reputation?npc=Kaelen&player=ViajeroTest")
        r1 = conn.getresponse()
        d1 = json.loads(r1.read().decode("utf-8"))
        assert r1.status == 200 and d1["policy"]["tier"] == "NEUTRAL"

        conn.request(
            "POST", "/api/reputation/deed",
            body=json.dumps({
                "npc_name": "Kaelen", "player_name": "ViajeroTest",
                "deed_type": "help_aid", "description": "Entregó carbón seco para la fragua"
            }).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        r2 = conn.getresponse()
        d2 = json.loads(r2.read().decode("utf-8"))
        assert r2.status == 200 and d2["policy"]["tier"] == "TRUSTED_BENEFACTOR"

        conn.request(
            "POST", "/api/trade/buy",
            body=json.dumps({
                "npc_name": "Kaelen", "player_name": "ViajeroTest",
                "commodity_id": "herramientas_hierro", "quantity": 1
            }).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        r3 = conn.getresponse()
        d3 = json.loads(r3.read().decode("utf-8"))
        assert r3.status == 200 and d3["success"] is True
        assert d3["transaction"]["price_multiplier"] == 0.80

        conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()
        api_server.world_server.llm_client.enable_local_llm = prev_llm
