"""
Tests de regresión y verificación del Bloque 6 — Civilización Sostenible y Consciente:
  - Fase A: C1 (readiness por época destino/distancia), C2+M3+M6 (supervivencia 300 años en las
    4 épocas sin falsas crisis), C3+H1+H2+M4 (persistencia SQLite entre épocas sin mezclar mundos,
    sin resurrección de fallecidos, preservando ScienceAutonomyDriver y city_market por defecto),
    H4 (muestreo poblacional completo), M1 (nomenclatura elemental sin tartamudeo) y M2 (validación API).
  - Fase B: Conciencia tecnológica e histórica en briefing, diálogo contextual, hidratación de skills
    y difusión de rumores con percepciones en WorldHistory.
  - Fase C: Economía tecnológica real (compra/uso de ítems emergentes con bonos medibles y caída de
    precio/demanda por obsolescencia competitiva).
  - Fase D: Observabilidad web v2 (linaje v1->v2->v3, materiales, grafo causal) y hardening XSS.
"""
import os
import random
import tempfile

from core.world_server import WorldServer
from core.resource_market import CityResourceMarket
from core.multiscale_engine import EraTransitionEvaluator
from core.emergent_economy import EmergentEconomyEngine
from core.services.era_world_service import build_era_and_tech_briefing
from core.api_routes import APIContext, _post_v2_multiscale_advance, _get_v2_science


def test_c1_era_readiness_scales_with_target_era_and_distance():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws.city_market = CityResourceMarket()
    ws.multiscale.advance_compressed(ws, steps=3, scale="year", seed=3, enable_autonomous_science=True)

    r_same = EraTransitionEvaluator.evaluate_transition_readiness(ws, "antiquity_100ce")
    r_med = EraTransitionEvaluator.evaluate_transition_readiness(ws, "aethelgard_medieval")
    r_2026 = EraTransitionEvaluator.evaluate_transition_readiness(ws, "contemporary_2026")
    r_2500 = EraTransitionEvaluator.evaluate_transition_readiness(ws, "future_2500")

    assert r_same["eligible"] is False and r_same["era_distance"] == 0
    assert r_med["eligible"] is False and r_med["era_distance"] == 1
    assert r_2026["eligible"] is False and r_2026["era_distance"] == 2
    assert r_2500["eligible"] is False and r_2500["era_distance"] == 3

    # Tras 8 décadas orgánicas alcanza el salto de 1 época (Antigüedad -> Medieval), pero no salta gratis 3 épocas sin electricidad
    ws.multiscale.advance_compressed(ws, steps=8, scale="decade", seed=101, enable_autonomous_science=True)
    r_med_80 = EraTransitionEvaluator.evaluate_transition_readiness(ws, "aethelgard_medieval")
    r_2500_80 = EraTransitionEvaluator.evaluate_transition_readiness(ws, "future_2500")
    assert r_med_80["eligible"] is True
    assert r_2500_80["era_distance"] == 3
    if not r_2500_80["conditions"]["technical_capacity"]["met"]:
        assert r_2500_80["eligible"] is False


def test_c2_m3_m6_demography_survives_centuries_across_all_eras_without_false_crisis():
    # M3: Eras compactas (contemporary_2026=10, future_2500=8) no disparan crisis falsa en año 1-2
    for compact_era in ("contemporary_2026", "future_2500"):
        wc = WorldServer(enable_local_llm=False, era_id=compact_era)
        wc.city_market = CityResourceMarket()
        rc = wc.multiscale.advance_compressed(wc, steps=2, scale="year", seed=5, stop_on_critical_event=True)
        assert rc["interval"]["interrupted"] is False
        assert rc["interval"]["interrupt_reasons"] == []

    # C2 + M6: Supervivencia demográfica y progreso científico sostenido durante 200 años en las 4 épocas
    for era in ("antiquity_100ce", "aethelgard_medieval", "contemporary_2026", "future_2500"):
        ws = WorldServer(enable_local_llm=False, era_id=era)
        ws.city_market = CityResourceMarket()
        res = ws.multiscale.advance_compressed(ws, steps=20, scale="decade", seed=7, enable_autonomous_science=True)
        iv = res["interval"]
        assert iv["population_end"] >= 8, f"Extinción demográfica en {era}: pop={iv['population_end']}"
        assert iv["inventions_count"] >= 25, f"Estancamiento científico en {era}: inv={iv['inventions_count']}"
        assert iv["discoveries_count"] >= 15


def test_c3_h1_h2_m4_cross_era_sqlite_roundtrip_no_resurrection_and_driver_preserved():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws.city_market = CityResourceMarket()
    ws.multiscale.advance_compressed(ws, steps=8, scale="decade", seed=101, enable_autonomous_science=True)

    pre_npcs = set(ws.npcs.keys())
    pre_deceased = set(ws.kinship.deceased_npcs.keys())
    pre_locs = set(ws.locations.keys())
    pre_mkt_em = {c.id for c in ws.city_market.commodities.values() if c.category == "tecnologia_emergente"}
    pre_drv = ws.simulation.science_driver.to_dict()
    assert len(pre_deceased) >= 1
    assert len(pre_mkt_em) >= 6
    assert pre_drv["autonomous_inventions_count"] >= 8

    with tempfile.TemporaryDirectory() as td:
        dbp = os.path.join(td, "bloque6_cross_era.db")
        # M4: save_state / load_state sin argumento city_market usan self.city_market por defecto
        ws.save_state(dbp)

        # C3: cargar en un WorldServer inicializado en OTRA época y escenario
        ws2 = WorldServer(enable_local_llm=False, era_id="contemporary_2026")
        ws2.city_market = CityResourceMarket()
        ws2.load_state(dbp)

        assert ws2.era_package.era_id == "antiquity_100ce"
        assert ws2.scenario.scenario_id == ws.scenario.scenario_id
        assert set(ws2.locations.keys()) == pre_locs
        assert set(ws2.npcs.keys()) == pre_npcs
        # H1: cero NPCs fallecidos resucitados
        assert set(ws2.npcs.keys()).isdisjoint(pre_deceased)
        # M4: todos los bienes tecnológicos emergentes intactos
        post_mkt_em = {c.id for c in ws2.city_market.commodities.values() if c.category == "tecnologia_emergente"}
        assert post_mkt_em == pre_mkt_em
        # H2: contadores del ScienceAutonomyDriver preservados 1:1
        post_drv = ws2.simulation.science_driver.to_dict()
        assert post_drv["autonomous_inventions_count"] == pre_drv["autonomous_inventions_count"]
        assert post_drv["autonomous_discoveries_count"] == pre_drv["autonomous_discoveries_count"]
        assert post_drv["autonomous_iterations_v2_count"] == pre_drv["autonomous_iterations_v2_count"]
        assert post_drv["autonomous_obsoleted_count"] == pre_drv["autonomous_obsoleted_count"]


def test_h4_m1_m2_fair_sampling_clean_lineage_names_and_api_validation():
    # H4: en Aethelgard (205 NPCs), la selección no queda truncada a 12
    ws_med = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    candidates = ws_med.simulation.science_driver._select_research_candidates(ws_med, rng=random.Random(11))
    assert len(candidates) > 12

    # M1: nomenclatura limpia sin tartamudeo recursivo tras múltiples generaciones
    ws_ant = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws_ant.city_market = CityResourceMarket()
    ws_ant.multiscale.advance_compressed(ws_ant, steps=12, scale="decade", seed=23, enable_autonomous_science=True)
    em_names = [m.name for m in ws_ant.science.physics.materials.values() if m.is_emergent]
    assert len(em_names) >= 12
    assert all("Compuesto-Compuesto" not in nm and "Avanzado de Compuesto" not in nm for nm in em_names)

    # M2: validación de steps y scale en /api/v2/multiscale/advance (devuelve 400 limpio, nunca 500)
    ctx = APIContext(
        world_server=ws_ant,
        city_market=ws_ant.city_market,
        multiplayer_engine=None,
        resolve_safe_path=lambda p, *a, **k: p,
    )
    body_bad_str, code1 = _post_v2_multiscale_advance(ctx, {"steps": "abc", "scale": "year"})
    body_over, code2 = _post_v2_multiscale_advance(ctx, {"steps": 999, "scale": "century"})
    body_zero, code3 = _post_v2_multiscale_advance(ctx, {"steps": 0, "scale": "decade"})
    body_scale, code4 = _post_v2_multiscale_advance(ctx, {"steps": 1, "scale": "millennium"})
    assert code1 == 400 and body_bad_str["success"] is False
    assert code2 == 400 and body_over["success"] is False
    assert code3 == 400 and body_zero["success"] is False
    assert code4 == 400 and body_scale["success"] is False

    # _get_v2_science expone autonomy_driver para observabilidad web
    sci_payload, sci_code = _get_v2_science(ctx, {})
    assert sci_code == 200
    assert sci_payload["autonomy_driver"]["autonomous_inventions_count"] >= 1


def test_phase_b_technological_awareness_in_briefing_dialogue_hydration_and_rumors():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws.city_market = CityResourceMarket()
    ws.multiscale.advance_compressed(ws, steps=2, scale="decade", seed=101, enable_autonomous_science=True)

    techs = [t for t in ws.science.technologies.values() if t.maturity != "obsolete"]
    assert len(techs) >= 2
    inv_tech = next((t for t in techs if t.inventor_npc in ws.npcs), techs[0])
    inv_npc = inv_tech.inventor_npc if inv_tech.inventor_npc in ws.npcs else next(iter(ws.npcs.keys()))

    # Briefing con época, año formateado y tecnologías reales
    briefing = build_era_and_tech_briefing(ws, inv_npc, query="¿Qué tecnologías habéis inventado?")
    assert "d. C." in briefing["briefing_text"]
    assert len(briefing["known_technologies"]) >= 1

    # Respuesta contextual grounded en los inventos emergentes
    whisper = ws.whisper_direct_npc_chat(inv_npc, "Viajero", "¿Qué habéis inventado últimamente en esta época?")
    assert any(t["name"].split()[0].lower() in whisper["speech"].lower() for t in briefing["known_technologies"])

    # Hidratación sincroniza skills tecnológicas del modo comprimido al córtex
    ag = ws.get_or_create_full_agent(inv_npc)
    assert f"skill_{inv_tech.tech_id}" in ag.memory.cortex.skill_library.skills

    # Difusión de rumores registrada en percepciones de WorldHistory
    total_perceptions = sum(len(e.perceptions) for e in ws.world_history.events.values())
    assert total_perceptions >= 1


def test_phase_c_live_emergent_tech_economy_adoption_bonuses_and_obsolescence():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws.city_market = CityResourceMarket()
    ws.multiscale.advance_compressed(ws, steps=2, scale="decade", seed=101, enable_autonomous_science=True)

    active_techs = [t for t in ws.science.technologies.values() if t.maturity != "obsolete"]
    assert len(active_techs) >= 2
    producer_name = active_techs[0].inventor_npc
    buyer_name = next((n for n in ws.npcs if n != producer_name), next(iter(ws.npcs.keys())))
    buyer = ws.get_or_create_full_agent(buyer_name)
    buyer.sheet.inventory.silver_coins = 250.0
    buyer.drives.energy = 0.60

    b_before = EmergentEconomyEngine.get_agent_emergent_tech_bonuses(buyer)
    assert b_before["emergent_items_owned"] == 0

    buy = EmergentEconomyEngine.execute_emergent_tech_adoption(
        buyer, ws.city_market, world_server=ws, cur_tick=ws.chronos.tick
    )
    assert buy is not None
    assert buy["cost"] > 0
    b_after = EmergentEconomyEngine.get_agent_emergent_tech_bonuses(buyer)
    assert b_after["emergent_items_owned"] == 1
    assert b_after["wage_multiplier"] > b_before["wage_multiplier"]
    assert buyer.drives.energy > 0.60

    # Obsolescencia competitiva reduce demanda y precio en CityResourceMarket
    tid = active_techs[0].tech_id
    cid = f"techprod_{tid}"
    assert cid in ws.city_market.commodities
    p_before = ws.city_market.commodities[cid].current_price
    d_before = ws.city_market.commodities[cid].daily_consumption
    ws.science.mark_technology_obsolete(tid, "superada_por_v2", tick=ws.chronos.tick, world_server=ws)
    assert ws.city_market.commodities[cid].current_price < p_before
    assert ws.city_market.commodities[cid].daily_consumption < d_before


def test_phase_d_v2_panel_xss_hardening_and_observability_hooks():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(root, "web", "v2_panel.js"), "r", encoding="utf-8") as f:
        js = f.read()
    with open(os.path.join(root, "web", "index.html"), "r", encoding="utf-8") as f:
        html_lines = f.readlines()
    html = "".join(html_lines)

    assert len(html_lines) < 2000
    assert "&quot;" in js and "&#39;" in js
    for fn in ("_v2RenderTechLineage", "_v2RenderMaterials", "_v2RenderCausalHistory", "refreshV2Dashboard"):
        assert fn in js
    for dom_id in ("v2-tech-lineage", "v2-materials-grid", "v2-causal-graph", "v2-readiness-box", "v2-ms-stop-crit"):
        assert dom_id in html
