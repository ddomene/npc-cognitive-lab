"""
Tests de integración para Bloque 4 (v2):
Simulación Multiescala (décadas/siglos), Transiciones de Época No Deterministas,
DSL Seguro + Sandbox de Extensiones de Reglas del Mundo y Persistencia SQLite.
"""
from core.world_server import WorldServer
from core.resource_market import CityResourceMarket
from core.multiscale_engine import EraTransitionEvaluator
from memory.persistence import SQLiteStateStore


def test_multiscale_century_simulation_with_births_deaths_legacies_and_cultural_drift():
    ws = WorldServer(enable_local_llm=False)
    # Registrar una práctica cultural viva para comprobar deriva generacional
    ws.continuity.register_cultural_practice(
        practice_id="solsticio_valle",
        name="Hoguera del Solsticio de Oakhaven",
        original_meaning="Celebración de la primera cosecha tras el deshielo",
        tick=0,
        region="valle",
        practitioners=list(ws.npcs.keys())[:5],
    )

    start_year = ws.chronos.calendar_year
    res = ws.multiscale.advance_compressed(ws, steps=8, scale="decade", seed=42)
    assert res["success"] is True
    interval = res["interval"]
    assert interval["executed_years"] == 80.0
    assert ws.chronos.calendar_year == start_year + 80
    assert interval["elapsed_wall_ms"] < 5000.0
    assert interval["births_count"] >= 10
    assert interval["deaths_count"] >= 10
    assert interval["legacies_processed"] == interval["deaths_count"]
    assert interval["marriages_count"] >= 1
    assert interval["cultural_shifts_count"] >= 2
    assert len(ws.npcs) >= 20

    # La práctica cultural se ha reinterpretado en múltiples generaciones
    pr = ws.continuity.cultural_practices["solsticio_valle"]
    assert len(pr.reinterpretations) >= 2
    assert pr.current_meaning != pr.original_meaning

    # El Historiador grounded refleja los cambios demográficos sin inventar hechos
    chronicle = ws.historian.generate_global_chronicle()
    assert chronicle["events_count"] >= 10
    assert len(chronicle["source_event_ids"]) >= 10
    assert chronicle["grounded_only_in_recorded_facts"] is True


def test_nondeterministic_era_transition_readiness_resist_and_adopt():
    ws = WorldServer(enable_local_llm=False)
    ws.city_market = CityResourceMarket()

    # 1. Avanzar 100 años SIN avances científicos NO debe habilitar transición por calendario
    ws.multiscale.advance_compressed(
        ws, steps=1, scale="century", enable_mortality=False, enable_autonomous_science=False, seed=7
    )
    r_before = EraTransitionEvaluator.evaluate_transition_readiness(ws, "contemporary_2026")
    assert r_before["forced_by_calendar"] is False
    assert r_before["conditions"]["technical_capacity"]["met"] is False
    assert r_before["eligible"] is False

    # Intentar adoptar sin condiciones estructurales falla de forma controlada
    blocked = EraTransitionEvaluator.enact_or_defer_transition(ws, "contemporary_2026", societal_choice="adopt")
    assert blocked["success"] is False
    assert blocked["transitioned"] is False
    assert ws.era_package.era_id == "aethelgard_medieval"

    # 2. Producir descubrimientos científicos, invención validada, replicación e institucionalización
    npcs = list(ws.npcs.keys())[:4]
    inv_npc, peer1, peer2, peer3 = npcs
    loc_id = ws.npcs[inv_npc]["current_location"]
    inv = ws.science.start_investigation(
        lead_npc=inv_npc, location_id=loc_id,
        observation="La sílice y arcilla sinterizan a alta temperatura.",
        question="¿Produce un refractario superior a 1200 °C?",
        tick=ws.chronos.tick, world_server=ws,
    )
    hyp = ws.science.propose_hypothesis(
        investigation_id=inv.investigation_id, author_npc=inv_npc,
        statement="Arcilla+sílice+cal supera 1200 °C.",
        predicted_property="thermal_resistance_c", predicted_direction="threshold_gt",
        predicted_target_value=1200.0,
        test_variables={"ratios": {"arcilla": 0.45, "arena_silice": 0.40, "cal": 0.15}, "firing_temp_c": 880.0, "duration_ticks": 8},
        tick=ws.chronos.tick + 1, world_server=ws,
    )
    trial = ws.science.run_material_experiment(hyp.hypothesis_id, inv_npc, tick=ws.chronos.tick + 2, world_server=ws)
    assert trial.passed is True
    ws.science.register_discovered_material(
        inv.investigation_id, "refractario_industrial", "Refractario Industrial",
        trial.trial_id, inv_npc, tick=ws.chronos.tick + 3, world_server=ws,
    )
    tech_res = ws.science.propose_and_validate_invention(
        name="Horno Continuo Industrial",
        description="Horno refractario de alta capacidad.",
        inventor_npc=inv_npc, location_id=loc_id, problem_solved="metalurgia_avanzada",
        components=[
            {"component_id": "forro", "mechanism_id": "revestimiento_termico", "material_id": "refractario_industrial", "quantity": 2},
            {"component_id": "camara", "mechanism_id": "horno_barro", "material_id": "arcilla", "quantity": 1},
        ],
        connections=[{"from_comp": "forro", "from_port": "contained_thermal", "to_comp": "camara", "to_port": "thermal"}],
        energy_source_id="carbon_horno", operating_temp_c=1080.0,
        outputs={"product_name": "Acero Industrial"},
        tick=ws.chronos.tick + 4, investigation_id=inv.investigation_id, world_server=ws,
    )
    assert tech_res["success"] is True
    tid = tech_res["technology"]["tech_id"]
    first_inst_id = next(iter(ws.continuity.institutions.keys()))
    ws.science.replicate_and_adopt_technology(tid, peer1, tick=ws.chronos.tick + 5, institution_id=first_inst_id, world_server=ws)
    ws.science.replicate_and_adopt_technology(tid, peer2, tick=ws.chronos.tick + 6, world_server=ws)

    # Ahora las condiciones estructurales SÍ habilitan la transición
    r_after = EraTransitionEvaluator.evaluate_transition_readiness(ws, "contemporary_2026")
    assert r_after["eligible"] is True
    assert r_after["conditions_met_count"] >= 4

    # 3. No determinismo real: la sociedad puede RESISTIR o DEBATIR sin cambiar de época
    resist = EraTransitionEvaluator.enact_or_defer_transition(
        ws, "contemporary_2026", societal_choice="resist", reason="oposicion_gremios_tradicionales"
    )
    assert resist["success"] is True and resist["transitioned"] is False
    assert ws.era_package.era_id == "aethelgard_medieval"

    debate = EraTransitionEvaluator.enact_or_defer_transition(
        ws, "contemporary_2026", societal_choice="debate", reason="asamblea_constituyente"
    )
    assert debate["success"] is True and debate["transitioned"] is False
    assert ws.era_package.era_id == "aethelgard_medieval"

    # 4. Cuando la sociedad decide ADOPTAR, migra conservando historia y tecnologías previas
    prev_events_count = len(ws.world_history.events)
    adopted = EraTransitionEvaluator.enact_or_defer_transition(
        ws, "contemporary_2026", societal_choice="adopt", reason="consenso_tecnico_social"
    )
    assert adopted["success"] is True and adopted["transitioned"] is True
    assert ws.era_package.era_id == "contemporary_2026"
    assert len(ws.world_history.events) > prev_events_count
    assert tid in ws.science.technologies


def test_sandboxed_rule_extension_passes_valid_and_rejects_invariant_violations():
    ws = WorldServer(enable_local_llm=False)
    researcher = next(iter(ws.npcs.keys()))
    loc_id = ws.npcs[researcher]["current_location"]

    # Crear 1 tecnología previa validada para probar regresión
    base_tech = ws.science.propose_and_validate_invention(
        name="Prensa Base",
        description="Prensa hidráulica estándar.",
        inventor_npc=researcher, location_id=loc_id, problem_solved="prensado",
        components=[
            {"component_id": "rueda", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1},
            {"component_id": "prensa", "mechanism_id": "prensa_palanca", "material_id": "hierro", "quantity": 1},
        ],
        connections=[{"from_comp": "rueda", "from_port": "mechanical", "to_comp": "prensa", "to_port": "mechanical"}],
        energy_source_id="corriente_fluvial", operating_temp_c=40.0,
        outputs={"product_name": "Lámina"},
        tick=10, world_server=ws,
    )
    assert base_tech["success"] is True

    # Crear investigación con 2 hipótesis competidoras y ensayo
    inv = ws.science.start_investigation(
        lead_npc=researcher, location_id=loc_id,
        observation="Mezcla de grafito y arena de sílice a 1000 °C muestra resistencia térmica anómala.",
        question="¿Se forma un compuesto carburo-silícico de alta resistencia?",
        tick=20, world_server=ws,
    )
    h1 = ws.science.propose_hypothesis(
        inv.investigation_id, researcher, "Efecto es solo ruido térmico.",
        "thermal_resistance_c", "threshold_lt", 1000.0,
        {"ratios": {"grafito": 0.5, "arena_silice": 0.5}, "firing_temp_c": 1000.0, "duration_ticks": 8},
        tick=21, world_server=ws,
    )
    h2 = ws.science.propose_hypothesis(
        inv.investigation_id, researcher, "Grafito + sílice a >=950 °C crea sinergia térmica adicional.",
        "thermal_resistance_c", "threshold_gt", 1500.0,
        {"ratios": {"grafito": 0.5, "arena_silice": 0.5}, "firing_temp_c": 1000.0, "duration_ticks": 8},
        tick=22, world_server=ws,
    )
    t1 = ws.science.run_material_experiment(h2.hypothesis_id, researcher, tick=25, world_server=ws)
    anom = ws.rule_extensions.register_anomaly(
        observer_npc=researcher, domain="material_blend",
        description="Resistencia térmica medida supera el modelo lineal de mezcla grafito+sílice.",
        observed_discrepancy=0.18, tick=26, location_id=loc_id, trial_ids=[t1.trial_id],
    )

    # A. Rechazo por violar justificación científica (< 2 hipótesis)
    r_no_hyps = ws.rule_extensions.propose_rule_extension(
        name="Regla Sin Alternativas", domain="material_blend", proposer_npc=researcher,
        condition={"required_materials": ["grafito", "arena_silice"], "min_temp_c": 950.0},
        effect={"add_thermal_resistance_c": 150.0},
        justifying_anomalies=[anom.anomaly_id], competing_hypothesis_ids=[h2.hypothesis_id],
        supporting_trial_ids=[t1.trial_id], tick=27,
    )
    res_a = ws.rule_extensions.sandbox_validate_and_activate(r_no_hyps.rule_id, ws.science, tick=27, world_server=ws)
    assert res_a["success"] is False
    assert r_no_hyps.status == "rejected"

    # B. Rechazo por violar conservación de energía (0.88 * 1.30 = 1.144 > 1.0)
    r_energy = ws.rule_extensions.propose_rule_extension(
        name="Amplificador Perpetuo Eléctrico", domain="energy_conversion", proposer_npc=researcher,
        condition={"energy_source_id": "red_electrica"},
        effect={"efficiency_multiplier": 1.30},
        justifying_anomalies=[anom.anomaly_id], competing_hypothesis_ids=[h1.hypothesis_id, h2.hypothesis_id],
        supporting_trial_ids=[t1.trial_id], tick=28,
    )
    res_b = ws.rule_extensions.sandbox_validate_and_activate(r_energy.rule_id, ws.science, tick=28, world_server=ws)
    assert res_b["success"] is False
    assert r_energy.status == "rejected"
    assert any("conservación de energía" in e.lower() for e in res_b["errors"])
    assert ws.science.physics.model_version == "1.0.0"

    # C. Rechazo por clave DSL no permitida / fuera de límites
    r_bad_dsl = ws.rule_extensions.propose_rule_extension(
        name="Inyección DSL Inválida", domain="material_blend", proposer_npc=researcher,
        condition={"required_materials": ["grafito", "arena_silice"], "min_temp_c": 950.0},
        effect={"exec_payload": 1.0, "add_hardness": 99.0},
        justifying_anomalies=[anom.anomaly_id], competing_hypothesis_ids=[h1.hypothesis_id, h2.hypothesis_id],
        supporting_trial_ids=[t1.trial_id], tick=29,
    )
    res_c = ws.rule_extensions.sandbox_validate_and_activate(r_bad_dsl.rule_id, ws.science, tick=29, world_server=ws)
    assert res_c["success"] is False
    assert r_bad_dsl.status == "rejected"

    # D. Regla física válida pasa las 4 puertas, versiona el modelo y cambia resultados físicos
    before_eval = ws.science.physics.evaluate_material_blend(
        {"grafito": 0.5, "arena_silice": 0.5}, firing_temp_c=1000.0, duration_ticks=8, seed_tag="cmp_test"
    )
    r_valid = ws.rule_extensions.propose_rule_extension(
        name="Sinergia Carburo-Silícica", domain="material_blend", proposer_npc=researcher,
        condition={"required_materials": ["grafito", "arena_silice"], "min_temp_c": 950.0},
        effect={"add_thermal_resistance_c": 220.0, "add_hardness": 0.8},
        justifying_anomalies=[anom.anomaly_id], competing_hypothesis_ids=[h1.hypothesis_id, h2.hypothesis_id],
        supporting_trial_ids=[t1.trial_id], tick=30,
    )
    res_d = ws.rule_extensions.sandbox_validate_and_activate(r_valid.rule_id, ws.science, tick=30, world_server=ws)
    assert res_d["success"] is True
    assert r_valid.status == "active"
    assert ws.science.physics.model_version == "1.1.0"
    assert "prior_technologies_regression_gate" in r_valid.invariants_checked

    after_eval = ws.science.physics.evaluate_material_blend(
        {"grafito": 0.5, "arena_silice": 0.5}, firing_temp_c=1000.0, duration_ticks=8, seed_tag="cmp_test"
    )
    assert f"rule_ext:{r_valid.rule_id}" in after_eval["synergies_detected"]
    assert after_eval["properties"]["thermal_resistance_c"] > before_eval["properties"]["thermal_resistance_c"] + 150.0

    # Registrado en WorldHistory
    rule_events = [e for e in ws.world_history.events.values() if e.event_type == "rule_extension"]
    assert len(rule_events) == 1


def test_bloque4_sqlite_roundtrip(tmp_path):
    ws = WorldServer(enable_local_llm=False)
    ws.multiscale.advance_compressed(ws, steps=2, scale="decade", seed=19)
    anom = ws.rule_extensions.register_anomaly(
        observer_npc="Aldous", domain="material_blend",
        description="Anomalía de prueba persistente", observed_discrepancy=0.22, tick=ws.chronos.tick,
    )
    ws.science.physics.model_version = "1.2.0"

    db_path = str(tmp_path / "v2_bloque4.db")
    store = SQLiteStateStore(db_path)
    store.save_world(ws)

    ws2 = WorldServer(enable_local_llm=False)
    loaded = store.load_world(ws2)
    assert loaded["success"] is True
    assert ws2.multiscale.total_compressed_years == ws.multiscale.total_compressed_years
    assert len(ws2.multiscale.compression_logs) == len(ws.multiscale.compression_logs)
    assert anom.anomaly_id in ws2.rule_extensions.anomalies
    assert ws2.science.physics.model_version == "1.2.0"
