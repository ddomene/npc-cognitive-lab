"""
Pruebas de Fase 7: Genealogía, Matrimonios, Nacimientos Dinámicos, Crecimiento,
Vínculos Multidimensionales, Mentoría, Relaciones Extramatrimoniales (ToM),
Nepotismo Político, Ritos Estacionales y Herencia (tests/test_phase7_social_family.py).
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


def test_phase7a_kinship_marriage_birth_growth_mentorship_and_sqlite():
    res = ScientificBenchmarkSuite.run_phase7_kinship_marriage_birth_mentorship_and_sqlite_benchmark()
    assert res["status"] == "PASS", f"Benchmark 7A falló: {res}"
    assert res["kinship_inference_complete"] is True
    assert res["consanguinity_blocked"] is True
    assert res["marriage_recorded"] is True
    assert res["population_after_birth"] == 206
    assert res["child_life_stage_after_growth"] == "aprendiz"
    assert res["mentorship_transferred_skill"] is True
    assert res["persisted_in_sqlite"] is True


def test_phase7b_extramarital_tom_false_belief_exposure_nepotism_and_inheritance():
    res = ScientificBenchmarkSuite.run_phase7_extramarital_tom_false_belief_exposure_and_nepotism_benchmark()
    assert res["status"] == "PASS", f"Benchmark 7B falló: {res}"
    assert res["false_belief_before_exposure"] is True
    assert res["witness_detected_affair"] is True
    assert res["gossip_exposed_and_divorced"] is True
    assert res["bitemporal_divorce_verified"] is True
    assert res["political_social_bias_verified"] is True
    assert res["optional_inheritance_verified"] is True


def test_phase7_family_zero_interest_loan_and_seasonal_festival():
    ws = WorldServer(enable_local_llm=False)
    mkt = CityResourceMarket()
    ws.city_market = mkt

    # Préstamo familiar directo sin interés (0%) entre padre (Bruno) e hijo (Hal)
    bruno = ws.get_or_create_full_agent("Bruno")
    hal = ws.get_or_create_full_agent("Hal")
    bruno.sheet.inventory.silver_coins = 80.0
    hal.sheet.inventory.silver_coins = 5.0
    ln = ws.execute_npc_agency_tool(
        "Hal", "REQUEST_LOAN",
        {"lender_name": "Bruno", "amount_silver": 20.0, "duration_ticks": 96},
        city_market=mkt,
    )
    assert ln["success"] is True
    assert ln["loan"]["repayment_due"] == 20.0, "Préstamo familiar directo debe tener 0% interés"

    # Festival estacional automático al cambiar de estación (Primavera -> Verano en día 92)
    ws.chronos.tick = (91 * 96) - 2
    festival_seen = False
    for _ in range(5):
        step_r = ws.advance_simulation(1)
        if any(e.get("type") == "seasonal_festival" for e in step_r.get("recent_events", [])):
            festival_seen = True
    assert festival_seen is True
    assert any(aid.startswith("attr_festival_") for aid in ws.simulation.narrative_fields.attractors)


def test_phase7_http_api_and_cli_commands():
    # 1. CLI Fase 7
    cli = AethelgardCLI(enable_local_llm=False, starter_npc="Ronald")
    assert cli.execute_command("/family Ronald") is True
    assert cli.execute_command("/bonds Ronald") is True
    assert cli.execute_command("/marry Nalia Gervasio") is True
    assert cli.execute_command("/conceive Nalia Gervasio") is True
    assert cli.execute_command("/affair Gervasio Valia") is True
    assert cli.execute_command("/secrets") is True
    assert cli.execute_command("/mentor Bruno Hal") is True
    assert cli.execute_command("/demography realistic mortality_on") is True
    assert cli.execute_command("/demography lab mortality_off") is True

    # 2. HTTP REST API Fase 7
    prev_llm = api_server.world_server.llm_client.enable_local_llm
    api_server.world_server.llm_client.enable_local_llm = False
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=15)

        conn.request("GET", "/api/social")
        r1 = conn.getresponse()
        d1 = json.loads(r1.read().decode("utf-8"))
        assert r1.status == 200
        assert d1["total_population"] >= 205
        assert d1["kinship"]["parent_child_edges"] > 20

        conn.request("GET", "/api/family?npc=Ronald")
        r2 = conn.getresponse()
        d2 = json.loads(r2.read().decode("utf-8"))
        assert r2.status == 200
        assert "Jarek" in d2["family_tree"]["children"]
        assert "Aurelia" in d2["family_tree"]["grandchildren"]

        conn.request(
            "POST", "/api/social/mentor",
            body=json.dumps({"mentor_name": "Bruno", "apprentice_name": "Hal"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        r3 = conn.getresponse()
        d3 = json.loads(r3.read().decode("utf-8"))
        assert r3.status == 200 and d3["success"] is True

        conn.request(
            "POST", "/api/social/demography",
            body=json.dumps({"mode": "lab", "mortality_enabled": False}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        r4 = conn.getresponse()
        d4 = json.loads(r4.read().decode("utf-8"))
        assert r4.status == 200 and d4["config"]["mode"] == "lab"

        conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()
        api_server.world_server.llm_client.enable_local_llm = prev_llm
