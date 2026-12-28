"""
Tests del Bloque 13 — Transiciones autónomas/graduales, Multi-Sociedad profunda,
escalas intermedias auditables, Historiador narrativo por capítulos causales,
mundos independientes (Modalidad A), métricas PFC §18.1 y simulación de 5 generaciones (§17).
"""
import os
import tempfile

from core.agency_tools import LoanRecord
from core.api_routes import APIContext, GET_V2_LOCKED_ROUTES, POST_V2_LOCKED_ROUTES
from core.multiplayer_influence import MultiplayerInfluenceEngine
from core.resource_market import CityResourceMarket
from core.services.era_world_service import advance_era_coexistence
from core.world_server import WorldServer
from experiments.v2_experiments import V2ComparativeExperimentSuite
from memory.persistence import SQLiteStateStore


def test_autonomous_era_deliberation_and_gradual_regional_coexistence():
    """PFC §§6.2–6.3, §8.2: voto autónomo de ciudadanos/facciones y coexistencia regional gradual."""
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    # Sin condiciones listas -> la deliberación autónoma NO debe forzar transición
    delib = ws.era_transitions.deliberate_era_transition_autonomously(ws, "aethelgard_medieval")
    assert delib["success"] is True
    assert delib["autonomous_deliberation"] is True
    assert delib["transitioned"] is False
    assert delib["societal_choice"] in ("debate", "resist")
    assert sum(delib["vote_tally"].values()) >= 4

    # Al aplicar transición -> nace coexistencia regional gradual (centro adopta, periferia conserva prácticas)
    sw = ws.switch_era("aethelgard_medieval", reason="prueba_coexistencia")
    assert sw["success"] is True
    coex = ws.era_coexistence
    assert coex is not None
    assert coex["active"] is True
    assert len(coex["adopted_regions"]) >= 1
    assert len(coex["traditional_regions"]) >= 1
    assert 0.0 < coex["integration_progress"] < 1.0

    # Persistencia SQLite conserva era_coexistence
    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = os.path.join(tmpdir, "coex.db")
        pm = SQLiteStateStore(db_path=db_path)
        pm.save_world(ws)
        ws2 = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
        pm.load_world(ws2)
        assert ws2.era_coexistence is not None
        assert ws2.era_coexistence["new_era_id"] == "aethelgard_medieval"

    # Difusión gradual completa la integración tras varios ciclos
    for _ in range(8):
        advance_era_coexistence(ws, years=5)
    assert ws.era_coexistence["active"] is False
    assert ws.era_coexistence["integration_progress"] == 1.0


def test_deep_multi_society_hybridization_conflict_collapse_and_micro_sync():
    """PFC §§7–7.1: hibridación tecnológica, conflicto de rutas, pivotaje, colapso y sync macro<->micro."""
    ws = WorldServer(enable_local_llm=False, scenario_id="soc_forja_alta")
    ms = ws.multi_society
    # 1. Sincronización macro <-> micro con escenario de sociedad activo
    sync_res = ms.sync_society_with_world(ws)
    assert sync_res is not None
    assert sync_res["society_id"] == "soc_forja_alta"

    # 2. Paso inter-sociedad: soc_forja_alta (metalurgia) y soc_valle_fluvial (hidráulica) hibridan tecnología nueva
    step1 = ms.step_inter_society_cycle(world_server=ws, years=5, tick=100)
    assert step1["success"] is True
    hybrids = [e for e in step1["events"] if e.get("type") == "inter_society_hybridization"]
    assert len(hybrids) >= 1
    assert len(ms.societies["soc_forja_alta"].hybrid_tech_ids) >= 1

    # 3. Conflicto de rutas por hostilidad diplomática
    ms.set_relation("soc_forja_alta", "soc_isla_bruma", diplomacy=-0.75)
    step2 = ms.step_inter_society_cycle(world_server=ws, years=3, tick=200)
    confs = [e for e in step2["events"] if e.get("type") == "inter_society_conflict"]
    assert len(confs) >= 1
    assert any(e.event_type == "conflict" for e in ws.world_history.events.values())

    # 4. Colapso socioeconómico y emigración de especialistas
    bruma = ms.societies["soc_isla_bruma"]
    bruma.wealth = 15.0
    bruma.population = 10
    bruma.crisis_pressure = 0.90
    step3 = ms.step_inter_society_cycle(world_server=ws, years=2, tick=300)
    assert bruma.status == "collapsed"
    assert any(e.get("type") == "society_collapse" for e in step3["events"])


def test_intermediate_scales_loan_settlement_uncertainties_and_relevance_promotion():
    """PFC §§15.1, 15.3–15.4: escalas day/month liquidan préstamos, trazan incertidumbres y promueven NPCs."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    mkt = CityResourceMarket(era_package=ws.era_package)
    ws.city_market = mkt

    names = list(ws.npcs.keys())
    borrower, lender = names[0], names[1]
    b_ag = ws.get_or_create_full_agent(borrower)
    l_ag = ws.get_or_create_full_agent(lender)
    b_ag.sheet.inventory.silver_coins = 80.0
    l_before = l_ag.sheet.inventory.silver_coins

    ln = LoanRecord(
        loan_id="ln_sub_1", borrower=borrower, lender=lender,
        principal=20.0, repayment_due=22.0, issued_tick=0, due_tick=150, status="active",
    )
    ws.agency_toolbox.loans.append(ln)

    res = ws.multiscale.advance_compressed(ws, steps=3, scale="day", seed=55)
    assert res["success"] is True
    iv = res["interval"]
    assert ln.status == "repaid"
    assert round(l_ag.sheet.inventory.silver_coins - l_before, 2) == 22.0
    assert any("prestamos_liquidados" in p for p in iv["resolved_processes"])
    assert len(iv["uncertainties"]) >= 1


def test_narrative_historian_custom_world_api_and_pfc_metrics_endpoint():
    """PFC §§5A, 16.4, 18.1: Historiador narrativo por capítulos, Modalidad A custom y /api/v2/pfc_metrics."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    mkt = CityResourceMarket(era_package=ws.era_package)
    ws.city_market = mkt
    ctx = APIContext(
        world_server=ws,
        city_market=mkt,
        multiplayer_engine=MultiplayerInfluenceEngine(),
        resolve_safe_path=lambda p, ext: p,
    )

    # 1. Modalidad A: crear mundo independiente con año inicial, semilla y demografía propios
    reset_res, status = POST_V2_LOCKED_ROUTES["/api/v2/world/reset"](
        ctx,
        {"era_id": "contemporary_2026", "start_year": 2042, "demography_mode": "realistic", "mode": "closed_era", "seed": 777},
    )
    assert status == 200
    assert reset_res["success"] is True
    assert ws.chronos.calendar_year == 2042
    assert ws.scenario.mode == "closed_era"
    assert ws.kinship.config.mode == "realistic"

    # 2. Cadena causal + Crónica narrativa por capítulos (sin inventar hechos)
    e1 = ws.world_history.record_event(
        event_type="economic_crisis", tick=10, calendar_year=2042, location_id="hub", region="centro",
        action_summary="Escasez energética inicial en la red metropolitana.",
    )
    e2 = ws.world_history.record_event(
        event_type="political_law", tick=20, calendar_year=2042, location_id="hub", region="centro",
        action_summary="El ayuntamiento aprueba tarifa solidaria temporal.",
        causes=[e1.event_id],
    )
    ws.world_history.record_perception(
        e2.event_id, "Cámara Comercial", "Sostienen que la tarifa frena la inversión privada.", tick=21, distortion_type="propaganda"
    )
    chron, c_status = GET_V2_LOCKED_ROUTES["/api/v2/chronicle"](ctx, {"level": ["global"], "format": ["narrative"]})
    assert c_status == 200
    assert chron["format"] == "narrative"
    assert chron["grounded_only_in_recorded_facts"] is True
    assert len(chron["chapters"]) >= 1
    assert e1.event_id in chron["narrative"] and e2.event_id in chron["narrative"]
    assert "Versiones y percepciones sociales" in chron["narrative"]

    # 3. Endpoint de métricas formales PFC §18.1
    pfc, p_status = GET_V2_LOCKED_ROUTES["/api/v2/pfc_metrics"](ctx, {})
    assert p_status == 200
    assert pfc["causal_traceability"]["integrity_ok"] is True
    assert pfc["biographical_coherence"]["contradictions_count"] == 0
    assert pfc["generational_continuity"]["zero_auto_cloned_skills"] is True


def test_five_generation_emergent_simulation_pfc_section_17():
    """PFC §17 y §18.2: Simulación emergente de 5 generaciones (125 años) con 0 contradicciones."""
    rep = V2ComparativeExperimentSuite.run_five_generation_emergent_simulation(
        era_id="aethelgard_medieval", seed=2026
    )
    assert rep["passed"] is True
    pfc = rep["pfc_metrics"]
    assert pfc["biographical_coherence"]["contradictions_count"] == 0
    assert pfc["causal_traceability"]["integrity_ok"] is True
    assert pfc["generational_continuity"]["zero_auto_cloned_skills"] is True
    assert pfc["cultural_and_institutional_evolution"]["reinterpretations_total"] >= 1
    assert rep["narrative_chapters_count"] >= 1
