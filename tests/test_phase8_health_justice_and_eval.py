"""
Pruebas de Fase 8 Final: Salud/Boticaria, Justicia/Guardia Comarcal y
Evaluación Comparativa Córtex Desacoplado v40 vs. Full-History Baseline
(tests/test_phase8_health_justice_and_eval.py).
"""
import http.client
import json
import threading
from http.server import ThreadingHTTPServer

import server as api_server
from experiments.benchmarks import ScientificBenchmarkSuite
from main import AethelgardCLI


def test_phase8a_health_healer_and_justice_guard_sqlite():
    res = ScientificBenchmarkSuite.run_phase8_health_healer_and_justice_guard_loop_benchmark()
    assert res["status"] == "PASS", f"Benchmark 8A falló: {res}"
    assert res["patient_infected"] is True
    assert res["healer_cured_patient"] is True
    assert res["guard_fined_to_treasury"] is True
    assert res["criminal_record_bitemporal"] is True
    assert res["persisted_in_sqlite"] is True


def test_phase8b_decoupled_cortex_beats_full_history_baseline():
    res = ScientificBenchmarkSuite.run_phase8_decoupled_vs_full_history_baseline_benchmark(horizons_days=(1, 7, 14))
    assert res["status"] == "PASS", f"Benchmark 8B falló: {res}"
    assert res["decoupled_accuracy"] >= 0.90
    assert res["decoupled_accuracy"] > res["baseline_4k_accuracy"]
    assert res["token_savings_pct"] >= 75.0
    assert res["baseline_4k_truncated_entries"] > 0


def test_phase8_http_api_and_cli_commands():
    # 1. CLI Fase 8
    cli = AethelgardCLI(enable_local_llm=False, starter_npc="Valia")
    assert cli.execute_command("/health") is True
    assert cli.execute_command("/justice") is True
    cli.world_server.trigger_health_ailment("Valia", "fiebre_estacional")
    assert cli.execute_command("/treat Elena Valia") is True
    assert cli.execute_command("/crime Malcor fraude_comercial Monedas falsas") is True
    assert cli.execute_command("/compare_baseline 10") is True

    # 2. HTTP REST API Fase 8
    prev_llm = api_server.world_server.llm_client.enable_local_llm
    api_server.world_server.llm_client.enable_local_llm = False
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=120)

        conn.request("GET", "/api/health_justice")
        r1 = conn.getresponse()
        d1 = json.loads(r1.read().decode("utf-8"))
        assert r1.status == 200
        assert d1["healers_count"] >= 2
        assert d1["guards_count"] >= 5

        conn.request(
            "POST", "/api/health/outbreak",
            body=json.dumps({"npc_name": "Bruno", "ailment_type": "catarro_humedo"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        r2 = conn.getresponse()
        d2 = json.loads(r2.read().decode("utf-8"))
        assert r2.status == 200 and d2["success"] is True

        conn.request(
            "POST", "/api/health/treat",
            body=json.dumps({"healer_name": "Elena", "patient_name": "Bruno"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        r3 = conn.getresponse()
        d3 = json.loads(r3.read().decode("utf-8"))
        assert r3.status == 200 and d3["success"] is True

        conn.request(
            "POST", "/api/justice/report",
            body=json.dumps({
                "offender_name": "Malcor", "victim_name": "Valia",
                "crime_type": "fraude_comercial", "location_id": "taberna_el_roble",
                "description": "Pago con monedas falsas"
            }).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        r4 = conn.getresponse()
        d4 = json.loads(r4.read().decode("utf-8"))
        assert r4.status == 200 and d4["success"] is True

        conn.request(
            "POST", "/api/justice/enforce",
            body=json.dumps({"guard_name": "Belisario", "incident_id": d4["incident"]["incident_id"]}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        r5 = conn.getresponse()
        d5 = json.loads(r5.read().decode("utf-8"))
        assert r5.status == 200 and d5["success"] is True

        conn.request("GET", "/api/benchmarks/compare_baseline?days=10")
        r6 = conn.getresponse()
        d6 = json.loads(r6.read().decode("utf-8"))
        assert r6.status == 200 and d6["status"] == "PASS"

        conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()
        api_server.world_server.llm_client.enable_local_llm = prev_llm
