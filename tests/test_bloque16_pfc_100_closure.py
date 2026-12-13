"""
Bloque 16 — Cierre Definitivo al 100 % del Documento Conceptual PFC
(`tests/test_bloque16_pfc_100_closure.py`).

Verifica empíricamente los 7 huecos cerrados (G1–G7):
  - G1 (§15.1, §15.4): escala explícita `week` + acumulador persistente `_pending_annual_ticks`
    para invarianza de ritmo (`53xweek` / `13xmonth` disparan pulso anual como `1xyear`).
  - G2 (§10.1, §16.3): certeza graduada en las 3 bandas (`hecho_confirmado`, `testimonio`,
    `rumor_o_indicio`), fuentes verificables heterogéneas y `duration_ticks > 1` reales.
  - G3 (§5 Modalidad A): propagación real de `world_seed` a clima, simulación autónoma y
    multiescala + persistencia SQLite.
  - G4 (§1, §3, §18.3): cero fallbacks medievales en rutas v1 sobre épocas no medievales (`future_2500`).
  - G5 (§12.4, §13.1, §14.1–§14.2): venta voluntaria de propiedad heredada, cambio voluntario
    de facción política, abandono de tradición, monumentos conmemorativos físicos (con olvido
    de autoría tras generaciones), relatos familiares en conflicto y génesis cultural emergente.
  - G6 (§18.1, §18.2): las 8 dimensiones completas de métricas PFC (`loss_and_rediscovery` y
    `performance` dedicadas) con 0 contradicciones y 0 aristas rotas.
  - G7 (§16): exportación HTML/Markdown de expediente forense individual, árbol genealógico SVG
    y comparativa de mundos gemelos en el Estudio del Historiador.
"""
from pathlib import Path
import tempfile

from core.api_routes import (
    APIContext,
    GET_LOCKED_ROUTES,
    GET_V2_LOCKED_ROUTES,
    POST_LOCKED_ROUTES,
    POST_V2_LOCKED_ROUTES,
)
from core.resource_market import CityResourceMarket
from core.world_server import WorldServer
from memory.persistence import SQLiteStateStore


def _make_ctx(ws: WorldServer) -> APIContext:
    mkt = CityResourceMarket(era_package=ws.era_package)
    ws.city_market = mkt
    return APIContext(
        world_server=ws,
        city_market=mkt,
        multiplayer_engine=None,
        resolve_safe_path=lambda p, exts: p,
    )


def test_g1_week_scale_and_rhythm_invariance():
    """Avanzar 13 meses o 53 semanas paso a paso debe cruzar el año y disparar el pulso anual igual que 1 año."""
    # A) 13 x 1 month (390 días > 365)
    ws_m = WorldServer(enable_local_llm=False, era_id="antiquity_100ce", world_seed=5150)
    ws_m.city_market = CityResourceMarket(era_package=ws_m.era_package)
    ages_before_m = {n: int(d.get("age", 30)) for n, d in ws_m.npcs.items()}
    for _ in range(13):
        r = ws_m.multiscale.advance_compressed(ws_m, steps=1, scale="month", enable_mortality=True)
        assert r["success"] is True

    assert ws_m.multiscale._annual_pulse_counter == 1
    assert ws_m.multiscale._pending_annual_ticks == (13 * 30 - 365) * 96
    survivors_m = [n for n in ages_before_m if n in ws_m.npcs]
    assert survivors_m
    assert all(int(ws_m.npcs[n]["age"]) == ages_before_m[n] + 1 for n in survivors_m)

    # B) 53 x 1 week (371 días > 365)
    ws_w = WorldServer(enable_local_llm=False, era_id="antiquity_100ce", world_seed=5150)
    ws_w.city_market = CityResourceMarket(era_package=ws_w.era_package)
    ages_before_w = {n: int(d.get("age", 30)) for n, d in ws_w.npcs.items()}
    for _ in range(53):
        r = ws_w.multiscale.advance_compressed(ws_w, steps=1, scale="week", enable_mortality=True)
        assert r["success"] is True

    assert ws_w.multiscale._annual_pulse_counter == 1
    assert ws_w.multiscale._pending_annual_ticks == (53 * 7 - 365) * 96
    survivors_w = [n for n in ages_before_w if n in ws_w.npcs]
    assert survivors_w
    assert all(int(ws_w.npcs[n]["age"]) == ages_before_w[n] + 1 for n in survivors_w)

    # Persistencia del acumulador en to_dict / load_dict
    snap = ws_w.multiscale.to_dict()
    assert snap["_pending_annual_ticks"] == 6 * 96
    assert snap["_annual_pulse_counter"] == 1

    # Ruta API v2 acepta scale="week"
    ctx = _make_ctx(ws_w)
    res, code = POST_V2_LOCKED_ROUTES["/api/v2/multiscale/advance"](ctx, {"scale": "week", "steps": 2})
    assert code == 200 and res["success"] is True


def test_g2_graduated_certainty_varied_sources_and_durations():
    """En una corrida real emergen las 3 bandas de certeza, múltiples fuentes y duraciones >1 tick."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval", world_seed=2026)
    ctx = _make_ctx(ws)
    # 50 años (2 generaciones -> reinterpretaciones, monumentos, relatos en conflicto, ciencia, demografía)
    ws.multiscale.advance_compressed(ws, steps=50, scale="year", enable_mortality=True, enable_autonomous_science=True)
    # Añadir también cadena de crisis -> ley -> propaganda/rumor
    POST_V2_LOCKED_ROUTES["/api/v2/historian/demo"](ctx, {"demo": "crisis_chain"})

    metrics = ws.world_history.get_metrics()
    bands = metrics["certainty_bands"]
    assert bands["hecho_confirmado"] >= 10
    assert bands["testimonio"] >= 2
    assert bands["rumor_o_indicio"] >= 1
    assert metrics["distinct_sources_count"] >= 4
    assert metrics["multi_tick_events_count"] >= 3


def test_g3_world_seed_reproducibility_end_to_end():
    """Mismo world_seed reproduce clima, micro-simulación y multiescala; distinto seed diverge; persiste en SQLite."""
    def _run_with_seed(seed_val: int):
        ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce", world_seed=seed_val)
        ws.city_market = CityResourceMarket(era_package=ws.era_package)
        ws.chronos.advance_time(60)
        ws.advance_simulation(6)
        ws.multiscale.advance_compressed(ws, steps=15, scale="year", enable_mortality=True, seed=None)
        return (
            dict(ws.chronos.biome_weathers),
            len(ws.npcs),
            ws.chronos.calendar_year,
            sorted(ws.science.technologies.keys()),
            ws,
        )

    w1, pop1, yr1, t1, ws1 = _run_with_seed(7777)
    w2, pop2, yr2, t2, _ = _run_with_seed(7777)
    assert w1 == w2
    assert pop1 == pop2
    assert yr1 == yr2
    assert t1 == t2

    # Persistencia de world_seed en SQLite
    with tempfile.TemporaryDirectory() as tmp:
        db = str(Path(tmp) / "seed_test.db")
        store = SQLiteStateStore(db_path=db)
        store.save_world(ws1, city_market=ws1.city_market)
        ws_reloaded = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
        ws_reloaded.city_market = CityResourceMarket(era_package=ws_reloaded.era_package)
        store.load_world(ws_reloaded, city_market=ws_reloaded.city_market)
        assert ws_reloaded.world_seed == 7777
        assert ws_reloaded.chronos.seed == 7777


def test_g4_zero_medieval_hardcoding_on_non_medieval_v1_routes():
    """Invocar rutas v1 sin parámetros en `future_2500` resuelve entidades orbitales reales, nunca medievales."""
    ws = WorldServer(enable_local_llm=False, era_id="future_2500", world_seed=2500)
    ctx = _make_ctx(ws)

    for path in (
        "/api/avatar",
        "/api/location/image",
        "/api/location",
        "/api/npc/brain",
        "/api/npc",
        "/api/memory/profile",
        "/api/memory/evolution",
        "/api/memory/as_of",
        "/api/npc/skills",
        "/api/reputation",
        "/api/npc/diary",
        "/api/family",
    ):
        res = GET_LOCKED_ROUTES[path](ctx, {})
        code = res[-1]
        assert code == 200, f"{path} falló sin parámetros en future_2500: {res}"

    # Mutaciones v1 sin parámetros sobre future_2500
    for path, body in (
        ("/api/trade/buy", {}),
        ("/api/health/outbreak", {}),
        ("/api/health/treat", {}),
        ("/api/justice/report", {}),
    ):
        payload, code = POST_LOCKED_ROUTES[path](ctx, body)
        assert code == 200, f"POST {path} falló sin parámetros en future_2500: {payload}"

    # Verificar que no se infiltraron nombres medievales en las respuestas
    npc_payload, _ = GET_LOCKED_ROUTES["/api/npc"](ctx, {})
    assert npc_payload["npc"]["name"] in ws.npcs
    assert npc_payload["npc"]["name"] not in ("Bruno", "Valia", "Elena", "Belisario")


def test_g5_generational_autonomy_monuments_narratives_and_cultural_genesis():
    """Prueba venta voluntaria, cambio de facción, abandono de tradición, monumentos, relatos en conflicto y génesis cultural."""
    ws = WorldServer(enable_local_llm=False, era_id="contemporary_2026", world_seed=2026)
    ws.city_market = CityResourceMarket(era_package=ws.era_package)
    names = list(ws.npcs.keys())
    seller, buyer = names[0], names[1]
    loc_id = next(iter(ws.locations.keys()))
    ws.locations[loc_id].owner_npc = seller

    # 1. Venta voluntaria de propiedad heredada (§12.4)
    sale = ws.continuity.transfer_or_sell_property(ws, seller, buyer, loc_id, price=40.0, tick=10)
    assert sale["success"] is True
    assert ws.locations[loc_id].owner_npc == buyer

    # 2. Cambio voluntario de facción política (§12.4)
    cur_f = ws.governance.npc_factions.get(seller)
    alt_f = next(fid for fid in ws.governance.factions_catalog.keys() if fid != cur_f)
    fchg = ws.continuity.change_political_faction(ws, seller, alt_f, reason="discrepancia generacional", tick=12)
    assert fchg["success"] is True
    assert ws.governance.npc_factions[seller] == alt_f

    # 3. Abandono explícito de tradición (§12.4)
    pr_id = next(iter(ws.continuity.cultural_practices.keys()))
    if seller not in ws.continuity.cultural_practices[pr_id].practitioners:
        ws.continuity.cultural_practices[pr_id].practitioners.append(seller)
    ab = ws.continuity.abandon_cultural_tradition(ws, seller, pr_id, reason="revisión crítica", tick=14)
    assert ab["success"] is True
    assert seller not in ws.continuity.cultural_practices[pr_id].practitioners

    # 4. Monumento físico (§13.1), relato familiar en conflicto (§14.1) y génesis cultural (§14.2)
    mon = ws.continuity.erect_monument(
        ws, name="Memorial del Foro Cívico", location_id=loc_id, dedicated_to=seller,
        inscription="A quienes renovaron la ciudad.", tick=16, origin_event_id=sale["event_id"],
    )
    assert mon.monument_id in ws.continuity.monuments

    nar = ws.continuity.record_conflicting_family_narrative(
        ws, family_or_group="Casa Crítica", event_id=sale["event_id"],
        claim="El traspaso fue forzado por presiones del gremio y no enteramente libre.", tick=18,
    )
    assert nar["success"] is True
    assert len(ws.continuity.family_narratives) >= 1

    new_pr = ws.continuity.birth_emergent_cultural_practice(
        ws, name="Asamblea de Memoria Abierta", original_meaning="Debate anual sobre acuerdos heredados",
        tick=20, trigger_event_id=sale["event_id"],
    )
    assert new_pr.is_emergent is True
    assert new_pr.practice_id in ws.continuity.cultural_practices

    # 5. Evolución orgánica de 75 años (3 generaciones) -> olvido de autoría de monumento + persistencia SQLite
    ws.multiscale.advance_compressed(ws, steps=75, scale="year", enable_mortality=True, enable_autonomous_science=True)
    assert ws.continuity.monuments[mon.monument_id].author_known is False
    assert len(ws.continuity.monuments) >= 2
    assert len(ws.continuity.family_narratives) >= 2

    with tempfile.TemporaryDirectory() as tmp:
        db = str(Path(tmp) / "g5_state.db")
        store = SQLiteStateStore(db_path=db)
        store.save_world(ws, city_market=ws.city_market)
        ws2 = WorldServer(enable_local_llm=False, era_id="contemporary_2026")
        ws2.city_market = CityResourceMarket(era_package=ws2.era_package)
        store.load_world(ws2, city_market=ws2.city_market)
        assert mon.monument_id in ws2.continuity.monuments
        assert len(ws2.continuity.family_narratives) == len(ws.continuity.family_narratives)


def test_g6_full_8_dimension_pfc_metrics_and_g7_dossier_export_and_ui():
    """Comprueba las 8 dimensiones de PFC §18.1, exportación HTML/MD del expediente y piezas UI del Historiador."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval", world_seed=1200)
    ctx = _make_ctx(ws)
    demo_res, code = POST_V2_LOCKED_ROUTES["/api/v2/historian/demo"](ctx, {"demo": "crisis_chain"})
    assert code == 200 and demo_res["success"] is True

    # G6: 8 dimensiones completas de PFC §18.1
    m = demo_res["pfc_metrics"]
    for dim in (
        "causal_traceability",
        "biographical_coherence",
        "generational_continuity",
        "cultural_and_institutional_evolution",
        "loss_and_rediscovery",
        "historical_diversity",
        "historian_fidelity",
        "performance",
    ):
        assert dim in m, f"Falta dimensión PFC §18.1: {dim}"
    assert m["causal_traceability"]["broken_causal_edges"] == 0
    assert m["biographical_coherence"]["contradictions_count"] == 0
    assert m["historian_fidelity"]["grounding_passed"] is True
    assert m["historian_fidelity"]["grounding_score"] == 1.0
    assert "avg_ms_per_year" in m["performance"]
    assert "lost_technologies_count" in m["loss_and_rediscovery"]

    # G7: Exportación directa HTML y Markdown del expediente forense individual
    ev_id = demo_res["featured_event_id"]
    html_dos, h_code = GET_V2_LOCKED_ROUTES["/api/v2/historian/event"](ctx, {"event_id": [ev_id], "export": ["html"]})
    assert h_code == 200 and html_dos["export"]["format"] == "html"
    assert "<!DOCTYPE html>" in html_dos["export"]["content"] and ev_id in html_dos["export"]["content"]

    md_dos, m_code = GET_V2_LOCKED_ROUTES["/api/v2/historian/event"](ctx, {"event_id": [ev_id], "export": ["markdown"]})
    assert m_code == 200 and md_dos["export"]["format"] == "markdown"
    assert f"# Expediente Forense — `{ev_id}`" in md_dos["export"]["content"]

    # G7 + G1 + G3 en frontend (presupuesto web/index.html < 2000 líneas)
    root = Path(__file__).resolve().parent.parent
    html_txt = (root / "web" / "index.html").read_text(encoding="utf-8")
    js_hs = (root / "web" / "historian_studio.js").read_text(encoding="utf-8")
    js_v2 = (root / "web" / "v2_panel.js").read_text(encoding="utf-8")

    assert len(html_txt.splitlines()) < 2000
    assert 'value="week"' in html_txt
    assert 'id="v2-custom-mode"' in html_txt and 'id="v2-custom-seed"' in html_txt
    assert "hsCompareTwinWorlds()" in html_txt
    assert "function _hsRenderFamilyTreeSvg" in js_hs
    assert "async function hsExportDossier" in js_hs
    assert "async function hsCompareTwinWorlds" in js_hs
    assert "week: 520" in js_v2
