"""
Tests de cierre completo de las brechas v2 (PDF 1 + PDF 2):
  1. Eventos en vivo (Kinship, adopción/tutela social, Health/Justice, Secrets) -> WorldHistory + 7 capas.
  2. Paquete futurista `future_2500`, descontaminación léxica/monetaria y difusión inter-regional por época.
  3. Procesos físicos no térmicos (balance de masas y residuos), presupuestos de investigación,
     consumo real en prototipos, bucle científico autónomo de NPCs, estudio de cuadernos heredados y redescubrimiento.
  4. Motor Multi-Sociedad (divergencia, resistencia cultural, migración de especialistas, desfase de épocas).
  5. Suite experimental comparativa v2 (`V2ComparativeExperimentSuite`) y activo web `web/v2_panel.js`.
"""
import pathlib

from core.world_server import WorldServer
from core.resource_market import CityResourceMarket
from core.api_routes import APIContext, GET_V2_LOCKED_ROUTES, POST_V2_LOCKED_ROUTES
from memory.skill_library import ExecutableSkill, SkillStep
from memory.social_diffusion import SocialKnowledgeDiffusionEngine
from memory.persistence import SQLiteStateStore
from experiments.v2_experiments import V2ComparativeExperimentSuite


def test_live_world_events_adoption_and_era_2500():
    # 1. Paquete futurista Año 2500
    ws_f = WorldServer(enable_local_llm=False, era_id="future_2500")
    st = ws_f.get_era_status()
    assert st["era_id"] == "future_2500"
    assert st["calendar_year"] == 2500
    assert st["currency"]["symbol"] == "CS"
    assert st["communication_profile"]["cross_region_enabled"] is True
    assert st["travel_profile"]["speed_multiplier"] == 6.0
    assert len(ws_f.npcs) == 8

    # 2. Adopción / tutela social distinta del parentesco biológico (PDF 2 §12.1)
    names = list(ws_f.npcs.keys())
    ad_res = ws_f.kinship.adopt_or_assign_guardian(names[0], names[5], kind="adoption", world_server=ws_f, tick=10)
    assert ad_res["success"] is True
    rel = ws_f.kinship.get_relationship(names[0], names[5], ws_f.npcs)
    assert rel["code"] == "adoptive_parent"
    assert rel["blood_related"] is False

    # 3. Eventos en vivo de Salud, Justicia, Secretos y Kinship se inscriben en WorldHistory
    ws = WorldServer(enable_local_llm=False)
    ws.health_justice.infect_npc("Valia", "fiebre_estacional", ws, tick=20)
    ws.health_justice.treat_patient("Elena", "Valia", ws, tick=25)
    c_res = ws.health_justice.report_crime("Malcor", "Valia", "hurto_desesperado", "plaza_valle", "Robo de pan", ws, tick=30)
    ws.health_justice.investigate_and_enforce("Belisario", c_res["incident"]["incident_id"], ws, tick=32)

    # Secreto expuesto -> WorldHistory con percepción sesgada separada
    married_name = next(iter(ws.kinship.spouses.keys()))
    other_adult = next(n for n in ws.npcs if n != married_name and n != ws.kinship.spouses[married_name] and int(ws.npcs[n].get("age", 30)) >= 20)
    aff = ws.secrets_drama.start_extramarital_affair(married_name, other_adult, ws, ws.kinship, ws.social_bonds, tick=40)
    assert aff["success"] is True
    ws.secrets_drama.expose_affair(aff["affair"]["affair_id"], ws.kinship.spouses[married_name], ws, ws.kinship, ws.social_bonds, tick=45)

    ev_types = {e.event_type for e in ws.world_history.events.values()}
    assert {"health_event", "social_aid", "crime", "legal_enforcement", "scandal"}.issubset(ev_types)
    scandals = [e for e in ws.world_history.events.values() if e.event_type == "scandal"]
    assert len(scandals[0].perceptions) >= 1

    # 4. Fallecimiento natural en tiempo real dispara continuidad en 7 capas (documentos heredados)
    target_elder = names[0]
    elder_ag = ws_f.get_or_create_full_agent(target_elder)
    sk = ExecutableSkill(
        skill_id="sk_fusion_manual", name="Calibración de Bobina", category="ingenieria",
        description="Ajuste de bobinas magnéticas.", source_origin="experimento",
        required_tools=["herramienta"], required_materials={"cobre": 1}, required_station="taller",
        steps=[SkillStep(1, "calibrar", "bobina", 4)], produced_item="bobina", produced_item_name="Bobina",
        market_value_silver=30.0, mastery_level=0.8,
    )
    doc = ws_f.continuity.create_document_from_skill(target_elder, sk, tick=5, owner_npc=target_elder)
    ws_f.kinship._process_natural_passing(target_elder, ws_f, tick=50)
    assert doc.owner_npc == names[5]  # Hija adoptiva hereda el cuaderno técnico


def test_era_lexicon_decontamination_and_cross_region_media():
    # 1. Comercio en 2026 usa EUR/Euros, NO MP ni Monedas de Plata ni Aethelgard
    ws_26 = WorldServer(enable_local_llm=False, era_id="contemporary_2026")
    ws_26.city_market = CityResourceMarket()
    npc_26 = next(iter(ws_26.npcs.keys()))
    trade = ws_26.execute_player_trade(npc_26, "Visitante", "harina", 1.0, city_market=ws_26.city_market, player_funds=500.0)
    assert trade["success"] is True
    assert "Euros" in trade["npc_speech"] or "EUR" in trade["npc_speech"]
    assert "Monedas de Plata" not in trade["npc_speech"]

    # 2. Difusión inter-regional vía medios de época: bloqueada en época oral, activa en 2026 digital
    ws_med = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    a1, a2 = list(ws_med.npcs.keys())[:2]
    ag1 = ws_med.get_or_create_full_agent(a1)
    ws_med.get_or_create_full_agent(a2)
    ag1.memory.cortex.bi_temporal.assert_fact("mercado", "noticia", "llegó cargamento de sal", tick=10)
    assert SocialKnowledgeDiffusionEngine.diffuse_cross_region_via_era_media(ws_med, current_tick=12) == []

    n1, n2 = list(ws_26.npcs.keys())[:2]
    ws_26.npcs[n1]["current_location"] = "laboratorio_campus"
    ws_26.npcs[n2]["current_location"] = "centro_logistico"
    ag_n1 = ws_26.get_or_create_full_agent(n1)
    ws_26.get_or_create_full_agent(n2)
    ag_n1.memory.cortex.bi_temporal.assert_fact("red_solar", "estado", "excedente energético del 20%", tick=10)
    cr_evs = SocialKnowledgeDiffusionEngine.diffuse_cross_region_via_era_media(ws_26, current_tick=12)
    assert len(cr_evs) >= 1
    assert "cross_region" in cr_evs[0].location_id


def test_autonomous_npc_science_loop_processes_budget_and_rediscovery():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws.city_market = CityResourceMarket()

    # 1. Procesos físicos no térmicos con balance de masas y residuos (PDF 1 §§5–6)
    ferm_ok = ws.science.physics.evaluate_process("fermentacion", {"agua": 4.0, "trigo": 6.0}, ambient_temp_c=25.0)
    assert ferm_ok["valid"] is True and abs((ferm_ok["output_mass"] + ferm_ok["waste_mass"]) - 10.0) < 0.02
    ferm_bad = ws.science.physics.evaluate_process("fermentacion", {"agua": 4.0}, ambient_temp_c=90.0)
    assert ferm_bad["valid"] is False

    spin_ok = ws.science.physics.evaluate_process("hilado_textil", {"fibras_lino": 5.0}, energy_source_id="fuerza_humana")
    assert spin_ok["valid"] is True and spin_ok["waste_mass"] > 0

    dist_ok = ws.science.physics.evaluate_process("destilacion_refinado", {"agua": 8.0}, energy_source_id="lena_fuego", ambient_temp_c=95.0)
    assert dist_ok["valid"] is True and dist_ok["purity"] >= 0.70

    elec_ok = ws.science.physics.evaluate_process("circuito_electrico", {"cobre": 2.0}, energy_source_id="red_electrica")
    assert elec_ok["valid"] is True and elec_ok["delivered_power"] > 0
    elec_bad = ws.science.physics.evaluate_process("circuito_electrico", {"arcilla": 2.0}, energy_source_id="red_electrica")
    assert elec_bad["valid"] is False

    # 2. Presupuesto de investigación por agente (cap = 3 por ventana)
    lead = next(iter(ws.npcs.keys()))
    assert ws.science.check_and_consume_research_budget(lead, 10) is True
    assert ws.science.check_and_consume_research_budget(lead, 15) is True
    assert ws.science.check_and_consume_research_budget(lead, 20) is True
    assert ws.science.check_and_consume_research_budget(lead, 25) is False  # Presupuesto agotado

    # 3. Consumo real de fondos al fabricar prototipo (`charge_resources=True`)
    broke_ag = ws.get_or_create_full_agent(lead)
    broke_ag.sheet.inventory.silver_coins = 0.5
    no_funds = ws.science.propose_and_validate_invention(
        name="Prensa Sin Fondos", description="Test fondos", inventor_npc=lead,
        location_id=ws.npcs[lead]["current_location"], problem_solved="prensado",
        components=[{"component_id": "r", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1}],
        connections=[], energy_source_id="corriente_fluvial", operating_temp_c=40.0,
        outputs={"product_name": "Nada"}, tick=30, world_server=ws, charge_resources=True,
    )
    assert no_funds["success"] is False
    assert any("Fondos insuficientes" in e for e in no_funds["validation"]["errors"])

    # 4. Bucle científico autónomo durante `advance_simulation`: estudia cuaderno heredado + descubre e inventa solo
    for nm in list(ws.npcs.keys())[:4]:
        ag = ws.get_or_create_full_agent(nm)
        ag.sheet.inventory.silver_coins = 150.0
    heir = list(ws.npcs.keys())[1]
    sk_leg = ExecutableSkill(
        skill_id="sk_mortero_antiguo", name="Mortero Puzolánico", category="construccion",
        description="Mezcla hidráulica resistente al mar.", source_origin="experimento",
        required_tools=["paleta"], required_materials={"cal": 2}, required_station="taller",
        steps=[SkillStep(1, "mezclar", "mortero", 4)], produced_item="mortero", produced_item_name="Mortero Marino",
        market_value_silver=18.0, mastery_level=0.75,
    )
    ws.continuity.create_document_from_skill("Ancestro", sk_leg, tick=1, owner_npc=heir)
    ws.simulation.science_driver.pulse_interval_ticks = 48
    ws.advance_simulation(240)

    assert "sk_mortero_antiguo" in ws.active_agents[heir].memory.cortex.skill_library.skills
    assert ws.science.get_metrics()["novelty_emergent_materials"] >= 1
    assert ws.science.get_metrics()["novelty_emergent_technologies"] >= 1
    assert ws.science.get_metrics()["hypotheses_falsified"] >= 1

    # 5. Pérdida tecnológica y redescubrimiento posterior
    tid = next(iter(ws.science.technologies.keys()))
    lost_res = ws.science.mark_technology_lost(tid, reason="incendio_archivo", tick=300, world_server=ws)
    assert lost_res["success"] is True
    assert ws.science.technologies[tid].maturity == "obsolete"
    redisc = ws.science.rediscover_technology(tid, heir, ws.npcs[heir]["current_location"], tick=500, world_server=ws)
    assert redisc["success"] is True
    assert ws.science.technologies[redisc["technology"]["tech_id"]].limits["rediscovered_from"] == tid


def test_multi_society_divergence_migration_and_v2_experiments_suite(tmp_path):
    ws = WorldServer(enable_local_llm=False)
    step_res = ws.multi_society.step_inter_society_cycle(world_server=ws, years=20, tick=100)
    assert step_res["success"] is True
    assert step_res["has_asynchronous_era_lag"] is True
    assert "metalurgia_y_maquinaria" in ws.multi_society.societies["soc_forja_alta"].specializations
    assert "irrigacion_e_hidraulica" in ws.multi_society.societies["soc_valle_fluvial"].specializations
    assert len(ws.multi_society.societies["soc_isla_bruma"].rejected_tech_ids) >= 1

    mig = ws.multi_society.migrate_specialist(
        "soc_forja_alta", "soc_valle_fluvial", "Maestra Ingrid",
        carried_tech_id="forja_alta_presion", tick=120, world_server=ws,
    )
    assert mig["success"] is True and "Maestra Ingrid" in ws.multi_society.societies["soc_valle_fluvial"].specialists

    # SQLite roundtrip multi-sociedad + adopción
    db_path = str(tmp_path / "v2_multi_soc.db")
    store = SQLiteStateStore(db_path)
    store.save_world(ws)
    ws2 = WorldServer(enable_local_llm=False)
    assert store.load_world(ws2)["success"] is True
    assert ws2.multi_society.get_overview()["era_spread"] == ws.multi_society.get_overview()["era_spread"]

    # Suite experimental comparativa completa (PDF 1 §13.1 + PDF 2 §18.2)
    exp_rep = V2ComparativeExperimentSuite.run_all_v2_experiments()
    assert exp_rep["all_passed"] is True
    assert exp_rep["experiments_passed"] == 2


def test_v2_web_panel_and_new_api_routes():
    assert pathlib.Path("web/v2_panel.js").exists()
    html = pathlib.Path("web/index.html").read_text(encoding="utf-8")
    assert 'src="v2_panel.js"' in html
    assert 'id="v2-tab"' in html

    ws = WorldServer(enable_local_llm=False)
    ctx = APIContext(ws, CityResourceMarket(), None, lambda p, e: p)
    soc_p, s1 = GET_V2_LOCKED_ROUTES["/api/v2/societies"](ctx, {})
    assert s1 == 200 and len(soc_p["societies"]) == 3
    step_p, s2 = POST_V2_LOCKED_ROUTES["/api/v2/societies/step"](ctx, {"years": 15})
    assert s2 == 200 and step_p["has_asynchronous_era_lag"] is True
    proc_p, s3 = POST_V2_LOCKED_ROUTES["/api/v2/science/process"](
        ctx, {"process_type": "fermentacion", "inputs": {"agua": 3.0, "trigo": 5.0}, "ambient_temp_c": 24.0}
    )
    assert s3 == 200 and proc_p["valid"] is True


def test_real_2b_4b_dual_router_and_open_ended_science_and_era_resilience():
    import http.client
    import json
    import threading
    from http.server import ThreadingHTTPServer
    import server as api_server
    from core.llm_client import LMBionicClient
    from core.spatial_topology import SpatialTopologyNetwork

    # 1. Enrutamiento real 2B (fast) vs 4B (primary) en LMBionicClient
    llm = LMBionicClient(
        model_name="google/gemma-4-e4b",
        fast_model_name="google/gemma-4-e2b",
        routing_mode="dual_forced",
        enable_local_llm=True,
    )
    llm._server_online = True
    m_fast, tier_fast = llm.resolve_model_for_task("science_classify")
    m_prim, tier_prim = llm.resolve_model_for_task("science_hypothesis")
    m_des, tier_des = llm.resolve_model_for_task("science_invention_design")
    assert tier_fast == "fast" and m_fast == "google/gemma-4-e2b"
    assert tier_prim == "primary" and m_prim == "google/gemma-4-e4b"
    assert tier_des == "primary" and m_des == "google/gemma-4-e4b"

    # 2. ScienceAutonomyDriver invoca realmente request_structured_json y valida diseños abiertos LLM deterministamente
    ws = WorldServer(enable_local_llm=False, era_id="future_2500")
    recorded_tasks = []

    def _fake_structured_json(prompt, system_prompt=None, max_tokens=200, timeout_sec=20.0, task_type="structured_json"):
        recorded_tasks.append(task_type)
        if task_type == "science_invention_design":
            return {
                "name": "Destilador Orbital de Cobre",
                "description": "Propuesta abierta sintetizada por 4B.",
                "problem_solved": "purificacion_agua_orbital",
                "energy_source_id": "red_electrica",
                "operating_temp_c": 110.0,
                "components": [
                    {"component_id": "alamb", "mechanism_id": "recipiente_destilacion", "material_id": "cobre", "quantity": 1},
                ],
                "connections": [],
                "product_name": "Agua Ultrapura Orbital",
            }
        return {"statement": "Hipótesis falsable generada vía router dual 2B/4B sobre conductividad térmica."}

    ws.llm_client.enable_local_llm = True
    ws.llm_client._server_online = True
    ws.llm_client.request_structured_json = _fake_structured_json

    lead = next(iter(ws.npcs.keys()))
    loc_id = ws.npcs[lead]["current_location"]
    framed = ws.simulation.science_driver._optional_llm_frame_hypothesis(ws, "generate_competing_hypotheses", "base")
    assert "router dual 2B/4B" in framed
    assert "science_hypothesis" in recorded_tasks
    assert ws.simulation.science_driver.llm_routed_calls["science_hypothesis"] == 1

    open_res = ws.simulation.science_driver.propose_open_ended_invention_via_llm(ws, lead, loc_id, tick=40)
    assert open_res is not None and open_res["success"] is True
    assert "science_invention_design" in recorded_tasks
    assert ws.simulation.science_driver.open_ended_explorations_count >= 1

    # 3. Exploración combinatoria abierta (offline) más allá de las 3 sondas base
    ws.llm_client.enable_local_llm = False
    ws.simulation.science_driver._probe_cursor = 99
    combo_evs = ws.simulation.science_driver._run_open_ended_combinatorial_exploration(ws, lead, loc_id, cur_tick=80, time_str="08:00")
    assert len(combo_evs) == 1 and combo_evs[0]["type"] == "open_ended_combinatorial_invention"

    # 4. Resiliencia climática de transporte por época (bloqueo en 1200 vs tránsito abierto en 2026 y 2500)
    storm_weathers = {b: "tormenta" for b in SpatialTopologyNetwork.BIOMES}
    r_med = SpatialTopologyNetwork.find_travel_route("valle", "cantera", storm_weathers, weather_resilience=0.25)
    r_2026 = SpatialTopologyNetwork.find_travel_route("valle", "cantera", storm_weathers, weather_resilience=0.75)
    r_2500 = SpatialTopologyNetwork.find_travel_route("anillo_biodomo", "sector_ciencia", {"anillo_biodomo": "tormenta", "sector_ciencia": "tormenta"}, weather_resilience=0.90)
    assert r_med["can_travel"] is False
    assert r_2026["can_travel"] is True and r_2026.get("infrastructure_resilient") is True
    assert r_2500["can_travel"] is True and r_2500.get("infrastructure_resilient") is True

    # 5. Agente hidratado en future_2500 no arrastra "Aethelgard" ni en skills, knowledge ni despertar
    ag_f = ws.get_or_create_full_agent(lead)
    assert ag_f.world_name == "Estación Helios"
    assert all("Aethelgard" not in sk.mastery_narrative for sk in ag_f.sheet.skills.values())

    # 6. Prueba E2E real sobre servidor HTTP live (v2_panel.js + /api/v2/* GET & POST)
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    try:
        for path, mime in (
            ("/v2_panel.js", "javascript"),
            ("/api/v2/era", "application/json"),
            ("/api/v2/science", "application/json"),
            ("/api/v2/societies", "application/json"),
            ("/api/v2/chronicle?level=global", "application/json"),
            ("/api/v2/rules", "application/json"),
        ):
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            conn.request("GET", path)
            r = conn.getresponse()
            body = r.read().decode("utf-8")
            ctype = (r.getheader("Content-Type") or "").lower()
            conn.close()
            assert r.status == 200, f"GET {path} -> {r.status}"
            assert mime in ctype
            assert len(body) > 20

        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        payload = json.dumps({"process_type": "circuito_electrico", "inputs": {"cobre": 2.0}, "energy_source_id": "red_electrica"})
        conn.request("POST", "/api/v2/science/process", body=payload, headers={"Content-Type": "application/json"})
        r = conn.getresponse()
        resp = json.loads(r.read().decode("utf-8"))
        conn.close()
        assert r.status == 200 and resp["valid"] is True
    finally:
        httpd.shutdown()
        httpd.server_close()
