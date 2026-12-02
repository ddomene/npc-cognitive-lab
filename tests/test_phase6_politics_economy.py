"""
Pruebas de Fase 6: Economía Territorial, Comercio Bilateral, Préstamos, Contratos,
Obras Comunales Autónomas y Gobernanza Emergente (tests/test_phase6_politics_economy.py).
"""
import http.client
import json
import threading
from http.server import ThreadingHTTPServer

import server as api_server
from core.resource_market import CityResourceMarket
from core.world_server import WorldServer
from experiments.benchmarks import ScientificBenchmarkSuite
from main import AethelgardCLI


def test_phase6_climate_market_bilateral_trade_contracts_loans_and_builds():
    res = ScientificBenchmarkSuite.run_phase6_climate_market_bilateral_trade_and_loans_benchmark()
    assert res["status"] == "PASS", f"Benchmark 6A falló: {res}"
    assert res["climate_supply_shock_verified"] is True
    assert res["shortage_attractor_spawned"] is True
    assert res["subsidy_relieved_price"] is True
    assert res["bilateral_trade_tax_collected"] is True
    assert res["trades_with_relation_created"] is True
    assert res["bilateral_contract_fulfilled"] is True
    assert res["loan_default_recorded_in_moral_ledger"] is True
    assert res["communal_build_funded"] is True


def test_phase6_emergent_assembly_laws_boycott_and_sqlite():
    res = ScientificBenchmarkSuite.run_phase6_emergent_assembly_laws_boycott_and_sqlite_benchmark()
    assert res["status"] == "PASS", f"Benchmark 6B falló: {res}"
    assert res["population_assigned_factions"] == 205
    assert res["distinct_factions"] == 4
    assert res["bitemporal_policy_as_of_verified"] is True
    assert res["law_fact_and_attractor_created"] is True
    assert res["boycott_auto_proposed_and_passed"] is True
    assert res["boycott_enforced_on_trade"] is True
    assert res["persisted_in_sqlite"] is True


def test_phase6_autonomous_simulation_drives_trades_contracts_builds_and_assemblies():
    """
    Verifica que en una simulación viva sin intervención manual de 15 días (1.440 ticks),
    los NPCs ejecutan autónomamente comercio bilateral, contratos, obras comunales y al menos una asamblea.
    """
    ws = WorldServer(enable_local_llm=False)
    mkt = CityResourceMarket()
    ws.city_market = mkt

    for nm in ("Valia", "Bruno", "Tressa", "Kaelen", "Marta"):
        ag = ws.get_or_create_full_agent(nm)
        ag.sheet.inventory.silver_coins = 55.0

    for _ in range(15 * 96):
        ws.advance_simulation(1)
        ws.step_market_with_climate_and_politics(mkt, elapsed_ticks=1)

    st = ws.get_political_status(city_market=mkt)
    assert st["bilateral_trades_count"] >= 5, f"Se esperaban comercios NPC↔NPC: {st['bilateral_trades_count']}"
    assert st["contracts_count"] >= 3, f"Se esperaban contratos bilaterales: {st['contracts_count']}"
    assert st["communal_builds_count"] >= 1, f"Se esperaba patrocinio autónomo de solares: {st['communal_builds_count']}"
    assert st["governance"]["motions_count"] >= 1, f"Se esperaba al menos 1 asamblea legislativa: {st['governance']}"
    assert st["governance"]["total_tax_collected"] > 0.0


def test_phase6_http_api_and_cli_commands():
    # 1. CLI Fase 6
    cli = AethelgardCLI(enable_local_llm=False, starter_npc="Valia")
    assert cli.execute_command("/politics") is True
    assert cli.execute_command("/laws") is True
    assert cli.execute_command("/treasury") is True
    assert cli.execute_command("/loans") is True
    assert cli.execute_command("/assembly Valia LOWER_TAXES") is True
    assert cli.execute_command("/agency TRADE_WITH_NPC Bruno harina") is True
    assert cli.execute_command("/agency CONTRIBUTE_COMMUNAL_BUILD") is True

    # 2. HTTP REST API Fase 6
    prev_llm = api_server.world_server.llm_client.enable_local_llm
    api_server.world_server.llm_client.enable_local_llm = False
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=15)

        conn.request("GET", "/api/politics")
        r1 = conn.getresponse()
        d1 = json.loads(r1.read().decode("utf-8"))
        assert r1.status == 200
        assert len(d1["governance"]["factions"]) == 4
        assert len(d1["tool_schemas"]) == 5

        conn.request(
            "POST", "/api/politics/assembly",
            body=json.dumps({"proposer_name": "Valia", "motion_type": "COMMUNAL_BUILD_GRANT"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        r2 = conn.getresponse()
        d2 = json.loads(r2.read().decode("utf-8"))
        assert r2.status == 200 and d2["success"] is True
        assert "motion" in d2 and len(d2["motion"]["votes"]) >= 4

        conn.request(
            "POST", "/api/agency/execute",
            body=json.dumps({
                "npc_name": "Valia",
                "tool_name": "TRADE_WITH_NPC",
                "params": {"seller_name": "Bruno", "commodity_id": "harina", "quantity": 1},
            }).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        r3 = conn.getresponse()
        d3 = json.loads(r3.read().decode("utf-8"))
        assert r3.status == 200 and d3["success"] is True
        assert d3["tax_paid"] > 0

        conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()
        api_server.world_server.llm_client.enable_local_llm = prev_llm
