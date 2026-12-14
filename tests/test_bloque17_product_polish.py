"""
Bloque 17 — Pulido Final de Producto, Demos Multiépoca, Diálogo Histórico Vivo, CI y Documentación
(`tests/test_bloque17_product_polish.py`).

Verifica los 6 frentes de pulido (P1–P6):
  - P1: sincronización multiépoca del Lab Científico (5 selectores dinámicos, divisa real,
        demos sin targets medievales hardcodeados, auto-sync del Historiador, footer v2).
  - P2: memoria histórica profunda (monumentos + relatos familiares en disputa) inyectada en
        `build_era_and_tech_briefing()` y citada en diálogo vivo (chat de sala y susurro).
  - P3: CI de GitHub Actions actualizado a Bloques 0–17 y smoke test del wheel con Historiador.
  - P4: 4 READMEs (`ES/EN/FR/DE`) sincronizados con v2.0, cifras reales y guía de demo en 60 s.
  - P5: `--seed`/`--mode` en arranque de servidor/CLI, `/demo` y `/event <id> --export` en CLI.
  - P6: cabeceras HTTP de seguridad (`X-Content-Type-Options`, `X-Frame-Options`, `CORS`) y
        presupuestos estrictos de líneas (`server.py < 260`, `main.py < 180`, `index.html < 2000`).
"""
import http.client
from http.server import ThreadingHTTPServer
from pathlib import Path
import tempfile
import threading

from core.resource_market import CityResourceMarket
from core.services.era_world_service import build_era_and_tech_briefing, parse_server_cli_options
from core.world_server import WorldServer
from main import AethelgardCLI
import server as server_mod


ROOT = Path(__file__).resolve().parent.parent


def test_p1_lab_ui_multi_era_sync_and_no_hardcoded_demo_targets():
    """Lab UI sincroniza sus 5 selectores de NPC, divisa dinámica y auto-sync del Historiador."""
    lab_js = (ROOT / "web" / "lab_ui.js").read_text(encoding="utf-8")
    v2_js = (ROOT / "web" / "v2_panel.js").read_text(encoding="utf-8")
    html = (ROOT / "web" / "index.html").read_text(encoding="utf-8")

    assert "function _labCurrencySymbol()" in lab_js
    assert "function _labResolveNpc(" in lab_js
    for sel_id in ("lab-rrf-npc-select", "lab-rep-npc-select", "lab-p4-npc-select", "lab-p6-proposer-select", "lab-p7-npc-select"):
        assert sel_id in lab_js
    assert "npc_name: 'Valia'" not in lab_js
    assert "healer_name: 'Elena'" not in lab_js
    assert "guard_name: 'Belisario'" not in lab_js
    assert "hsInitStudio" in v2_js
    assert "Aethelgard Cognitive Lab v40 (Fase 2)" not in html
    assert len(html.splitlines()) < 2000


def test_p2_live_dialogue_quotes_monuments_and_conflicting_narratives():
    """En diálogo vivo (sala y susurro), un NPC cita monumentos y relatos familiares en disputa reales."""
    ws = WorldServer(enable_local_llm=False, era_id="future_2500", world_seed=2500)
    ws.city_market = CityResourceMarket(era_package=ws.era_package)
    loc_id = next(iter(ws.locations.keys()))
    npc_name = next(iter(ws.npcs.keys()))
    ws.locations[loc_id].occupants = [npc_name]
    ws.npcs[npc_name]["current_location"] = loc_id

    ev0 = ws.world_history.record_event(
        event_type="invention",
        tick=20,
        calendar_year=ws.chronos.calendar_year,
        location_id=loc_id,
        region=ws.locations[loc_id].region,
        action_summary="Activación del primer purificador atmosférico de circuito cerrado en Helios.",
        participants=[npc_name],
    )
    mon = ws.continuity.erect_monument(
        ws,
        name="Obelisco del Ciclo Atmosférico",
        location_id=loc_id,
        dedicated_to=npc_name,
        inscription="En honor a quienes salvaron el suministro de oxígeno.",
        tick=25,
        origin_event_id=ev0.event_id,
    )
    ws.continuity.record_conflicting_family_narrative(
        ws,
        family_or_group="Linaje Silva",
        event_id=ev0.event_id,
        claim="El diseño del purificador nació en los cuadernos de los técnicos de mantenimiento y no del consejo.",
        tick=30,
    )

    briefing = build_era_and_tech_briefing(ws, npc_name, query="historia y monumentos")
    assert any(m["monument_id"] == mon.monument_id for m in briefing["monuments"])
    assert len(briefing["family_narratives"]) >= 1
    assert "Obelisco del Ciclo Atmosférico" in briefing["briefing_text"]
    assert "Linaje Silva" in briefing["briefing_text"]

    say_res = ws.broadcast_general_room_chat(loc_id, "Visitante", "Cuéntame la historia, monumentos y disputas de este lugar.")
    say_speech = say_res["npc_responses"][0]["speech"]
    assert "Obelisco del Ciclo Atmosférico" in say_speech
    assert "Linaje Silva" in say_speech

    wh_res = ws.whisper_direct_npc_chat(npc_name, "Visitante", "¿Qué dice el relato familiar sobre el monumento?")
    assert "Obelisco del Ciclo Atmosférico" in wh_res["speech"]


def test_p3_ci_workflow_covers_all_17_blocks_and_wheel_historian():
    """CI ejecuta Bloques 11-17 completos y verifica historian_studio.js + 8 métricas PFC en el wheel."""
    ci_txt = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    for blk in (
        "test_bloque11_universal_core.py",
        "test_bloque12_emergent_history.py",
        "test_bloque13_pfc_complete.py",
        "test_bloque14_historian_forensics.py",
        "test_bloque15_historian_demo_studio.py",
        "test_bloque16_pfc_100_closure.py",
        "test_bloque17_product_polish.py",
    ):
        assert blk in ci_txt, f"Falta {blk} en ci.yml"
    assert "historian_studio.js" in ci_txt
    assert "compute_pfc_history_metrics" in ci_txt


def test_p4_all_four_readmes_synchronized_with_v2_and_demo_guide():
    """Los 4 READMEs reflejan Bloques 0-17, 172/172 tests, Historiador §16 y guía de demo 60 s."""
    import re as _re
    for fname in ("README.md", "README.en.md", "README.fr.md", "README.de.md"):
        txt = (ROOT / fname).read_text(encoding="utf-8")
        assert _re.search(r"1[78]\d%2F1[78]\d%20PASS", txt), f"Badge desactualizado en {fname}"
        assert "67/67" not in txt, f"Cifra obsoleta 67/67 en {fname}"
        assert "historian_studio.js" in txt, f"Falta historian_studio.js en {fname}"
        assert "/demo five_generations" in txt, f"Falta guía CLI /demo en {fname}"


def test_p5_cli_seed_mode_demo_and_dossier_export():
    """parse_server_cli_options soporta --seed/--mode; CLI ejecuta /demo y /event --export."""
    opts = parse_server_cli_options(["--port", "8090", "--era", "future_2500", "--seed", "4242", "--mode", "closed_era"])
    assert opts["port"] == 8090
    assert opts["era_id"] == "future_2500"
    assert opts["seed"] == 4242
    assert opts["mode"] == "closed_era"

    cli = AethelgardCLI(enable_local_llm=False, era_id="antiquity_100ce", world_seed=4242, mode="closed_era")
    assert cli.world_server.world_seed == 4242
    assert cli.world_server.scenario.mode == "closed_era"
    assert cli.execute_command("/demo crisis_chain 4242") is True

    cat = cli.world_server.historian.get_subject_catalog()
    assert cat["featured_events"]
    ev_id = cat["featured_events"][0]["event_id"]

    with tempfile.TemporaryDirectory() as tmp:
        out_html = Path(tmp) / "dossier_cli.html"
        assert cli.execute_command(f"/event {ev_id} --export {out_html}") is True
        assert out_html.exists()
        content = out_html.read_text(encoding="utf-8")
        assert "<!DOCTYPE html>" in content and ev_id in content


def test_p6_http_security_headers_and_budgets():
    """El servidor HTTP emite cabeceras de seguridad y todos los archivos respetan sus presupuestos."""
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server_mod.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            conn.request("GET", "/api/v2/pfc_metrics")
            resp = conn.getresponse()
            resp.read()
            assert resp.status == 200
            assert resp.getheader("X-Content-Type-Options") == "nosniff"
            assert resp.getheader("X-Frame-Options") == "SAMEORIGIN"
            assert resp.getheader("Access-Control-Allow-Origin") == server_mod.CORS_ORIGIN
        finally:
            conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()

    assert len((ROOT / "core" / "world_server.py").read_text(encoding="utf-8").splitlines()) < 600
    assert len((ROOT / "server.py").read_text(encoding="utf-8").splitlines()) < 260
    assert len((ROOT / "main.py").read_text(encoding="utf-8").splitlines()) < 180
    assert len((ROOT / "web" / "index.html").read_text(encoding="utf-8").splitlines()) < 2000
