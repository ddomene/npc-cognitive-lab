"""
Tests del Bloque 15 — Estudio Interactivo del Historiador del Mundo (§16):
API v2 (`/api/v2/historian/catalog`, `/api/v2/historian/event`, `/api/v2/historian/demo`,
`/api/v2/chronicle?style=...&export=...`), comandos CLI (`/chronicle`, `/event`, `/pfc_metrics`)
y verificación de la pestaña protagonista `historian-tab` + `web/historian_studio.js`.
"""
import os
import pathlib
import tempfile

from core.api_routes import APIContext, GET_V2_LOCKED_ROUTES, POST_V2_LOCKED_ROUTES
from core.multiplayer_influence import MultiplayerInfluenceEngine
from core.resource_market import CityResourceMarket
from core.world_server import WorldServer
from main import AethelgardCLI


def _build_ctx(era_id: str = "aethelgard_medieval"):
    ws = WorldServer(enable_local_llm=False, era_id=era_id)
    mkt = CityResourceMarket(era_package=ws.era_package)
    ws.city_market = mkt
    ctx = APIContext(
        world_server=ws,
        city_market=mkt,
        multiplayer_engine=MultiplayerInfluenceEngine(),
        resolve_safe_path=lambda p, ext: p,
    )
    return ws, ctx


def test_v2_historian_demo_crisis_chain_catalog_event_dossier_and_exports():
    """Demo 1 en 1 clic (`crisis_chain`): genera cadena causal, expediente Verdad vs. Rumor y exportaciones."""
    ws, ctx = _build_ctx("aethelgard_medieval")

    demo_res, st = POST_V2_LOCKED_ROUTES["/api/v2/historian/demo"](ctx, {"demo": "crisis_chain"})
    assert st == 200
    assert demo_res["success"] is True
    assert demo_res["demo"] == "crisis_chain"
    feat_eid = demo_res["featured_event_id"]
    assert feat_eid is not None
    assert demo_res["chronicle"]["grounding_audit"]["passed"] is True
    assert demo_res["dossier"]["truth_vs_perceptions"]["has_social_distortion"] is True
    assert len(demo_res["dossier"]["causal_ancestry"]) >= 1

    # Catálogo poblado con NPCs, familias, regiones, instituciones y eventos destacados
    cat, st_c = GET_V2_LOCKED_ROUTES["/api/v2/historian/catalog"](ctx, {})
    assert st_c == 200
    assert len(cat["npcs"]) >= 10
    assert len(cat["families"]) >= 1
    assert len(cat["regions"]) >= 1
    assert len(cat["featured_events"]) >= 1

    # Expediente forense por HTTP GET
    ev_res, st_e = GET_V2_LOCKED_ROUTES["/api/v2/historian/event"](ctx, {"event_id": [feat_eid]})
    assert st_e == 200
    assert ev_res["event"]["event_id"] == feat_eid
    assert len(ev_res["causal_ancestry"]) >= 1

    # 404 para event_id inexistente y 400 si falta parámetro
    _, st_missing = GET_V2_LOCKED_ROUTES["/api/v2/historian/event"](ctx, {})
    assert st_missing == 400
    _, st_404 = GET_V2_LOCKED_ROUTES["/api/v2/historian/event"](ctx, {"event_id": ["evt_000000_9999"]})
    assert st_404 == 404

    # Exportación HTML y Markdown desde GET /api/v2/chronicle
    ch_html, st_h = GET_V2_LOCKED_ROUTES["/api/v2/chronicle"](
        ctx, {"level": ["global"], "style": ["informe"], "export": ["html"]}
    )
    assert st_h == 200
    assert ch_html["style"] == "informe"
    assert ch_html["export"]["extension"] == ".html"
    assert "<!DOCTYPE html>" in ch_html["export"]["content"]


def test_v2_historian_demo_five_generations_and_deceased_ancestor_biography():
    """Demo 2 en 1 clic (`five_generations`): 5 generaciones, 0 contradicciones y biografía de ancestro fallecido."""
    ws, ctx = _build_ctx("aethelgard_medieval")
    demo_res, st = POST_V2_LOCKED_ROUTES["/api/v2/historian/demo"](
        ctx, {"demo": "five_generations", "years": 100, "seed": 2026}
    )
    assert st == 200
    assert demo_res["success"] is True
    pfc = demo_res["pfc_metrics"]
    assert pfc["biographical_coherence"]["contradictions_count"] == 0
    assert pfc["causal_traceability"]["integrity_ok"] is True
    assert pfc["historian_fidelity"]["grounding_passed"] is True

    # Consultar biografía del ancestro fallecido destacado devuelto por la demo
    ancestor = demo_res["featured_ancestor"]
    assert ancestor is not None
    bio, st_b = GET_V2_LOCKED_ROUTES["/api/v2/chronicle"](
        ctx, {"level": ["biography"], "subject": [ancestor], "style": ["biografia"]}
    )
    assert st_b == 200
    assert bio["extra_context"]["alive"] is False
    assert bio["grounding_audit"]["passed"] is True


def test_cli_historian_commands_and_export(capsys):
    """CLI soporta /chronicle --style --export, /event y /pfc_metrics."""
    cli = AethelgardCLI(enable_local_llm=False, era_id="aethelgard_medieval")
    ev = cli.world_server.world_history.record_event(
        event_type="political_law", tick=48, calendar_year=1200,
        location_id="plaza_valle", region="valle",
        action_summary="Ordenanza de pesos y medidas en la plaza.",
    )
    with tempfile.TemporaryDirectory() as tmpdir:
        out_md = os.path.join(tmpdir, "informe_demo.md")
        assert cli.execute_command(f"/chronicle global --style informe --export {out_md}") is True
        assert os.path.exists(out_md)
        txt = pathlib.Path(out_md).read_text(encoding="utf-8")
        assert ev.event_id in txt and "VERIFICADO" in txt

    assert cli.execute_command(f"/event {ev.event_id}") is True
    assert cli.execute_command("/pfc_metrics") is True
    captured = capsys.readouterr().out
    assert "Expediente Forense" in captured
    assert "historian_fidelity" in captured


def test_historian_studio_frontend_tab_and_assets_within_budget():
    """La pestaña protagonista `historian-tab` y `web/historian_studio.js` cumplen presupuestos e integridad."""
    html = pathlib.Path("web/index.html").read_text(encoding="utf-8")
    js = pathlib.Path("web/historian_studio.js").read_text(encoding="utf-8")
    assert len(html.splitlines()) < 2000
    assert 'id="historian-tab"' in html
    assert '<script src="historian_studio.js"></script>' in html
    for fn in ("hsInitStudio", "hsGenerateChronicle", "hsInspectEvent", "hsExportChronicle", "hsRunDemo", "hsOnLevelChange"):
        assert f"function {fn}(" in js
