"""
Tests de integración y validación física para Bloque 3 (v2):
Ciencia, Invención Composable, Hipótesis Competidoras, Secreto Gremial,
Preservación de Evidencia en Dreaming y Persistencia SQLite (PDF 1 §§1–17).
"""
import pytest

from core.world_server import WorldServer
from core.resource_market import CityResourceMarket
from memory.dreaming import SleepTimeDreamingEngine
from memory.persistence import SQLiteStateStore


def _make_world_with_market():
    ws = WorldServer(enable_local_llm=False)
    ws.city_market = CityResourceMarket()
    return ws


def test_end_to_end_emergent_refractory_discovery_and_kiln_invention():
    ws = _make_world_with_market()
    lead = next(iter(ws.npcs.keys()))
    replicator = list(ws.npcs.keys())[1]
    ws.get_or_create_full_agent(lead)
    ws.get_or_create_full_agent(replicator)
    loc_id = ws.npcs[lead]["current_location"]

    # 1. Observación y pregunta inicial (PDF 1 §16)
    inv = ws.science.start_investigation(
        lead_npc=lead,
        location_id=loc_id,
        observation="Los hornos de arcilla común se agrietan al superar 800 °C.",
        question="¿Qué mezcla mineral eleva la resistencia térmica por encima de 1200 °C?",
        tick=100,
        world_server=ws,
    )
    assert inv.current_phase == "question"
    assert len(inv.causal_event_ids) == 1

    # 2. Hipótesis competidoras: una errónea con alta confianza inicial y otra físicamente correcta
    h_false = ws.science.propose_hypothesis(
        investigation_id=inv.investigation_id,
        author_npc=lead,
        statement="Añadir viruta de roble a la arcilla endurece la pared del horno a 880 °C.",
        predicted_property="thermal_resistance_c",
        predicted_direction="threshold_gt",
        predicted_target_value=1100.0,
        test_variables={
            "ratios": {"arcilla": 0.60, "madera_roble": 0.40},
            "firing_temp_c": 880.0,
            "duration_ticks": 8,
        },
        tick=102,
        initial_confidence=0.78,
        world_server=ws,
    )
    h_true = ws.science.propose_hypothesis(
        investigation_id=inv.investigation_id,
        author_npc=lead,
        statement="Sinterizar arcilla con arena de sílice y cal crea un revestimiento refractario (>1200 °C).",
        predicted_property="thermal_resistance_c",
        predicted_direction="threshold_gt",
        predicted_target_value=1200.0,
        test_variables={
            "ratios": {"arcilla": 0.45, "arena_silice": 0.40, "cal": 0.15},
            "firing_temp_c": 880.0,
            "duration_ticks": 8,
        },
        tick=103,
        initial_confidence=0.55,
        world_server=ws,
    )

    # 3. Experimentos controlados: la hipótesis falsa debe refutarse y la verdadera confirmarse
    t_false = ws.science.run_material_experiment(h_false.hypothesis_id, lead, tick=105, world_server=ws)
    assert t_false.passed is False
    assert t_false.observed["thermal_damage"] is True
    assert h_false.status == "falsified"
    assert h_false.confidence <= 0.45

    t_true = ws.science.run_material_experiment(h_true.hypothesis_id, lead, tick=108, world_server=ws)
    assert t_true.passed is True
    assert "sinterizacion_refractaria_silice_arcilla" in t_true.observed["synergies_detected"]
    assert t_true.observed["properties"]["thermal_resistance_c"] >= 1200.0
    assert h_true.status == "supported"
    assert h_true.confidence > 0.65

    # 4. Replicación independiente por un segundo especialista
    t_rep = ws.science.run_material_experiment(h_true.hypothesis_id, replicator, tick=112, world_server=ws)
    assert t_rep.passed is True
    assert replicator in inv.replicated_by
    assert inv.current_phase == "replication"

    # 5. Registro del material emergente descubierto
    mat_res = ws.science.register_discovered_material(
        investigation_id=inv.investigation_id,
        material_id="refractario_silice_cal",
        name="Ladrillo Refractario de Sílice y Cal",
        trial_id=t_true.trial_id,
        discoverer_npc=lead,
        tick=115,
        world_server=ws,
    )
    assert mat_res["success"] is True
    assert "refractario_silice_cal" in ws.science.physics.materials
    assert ws.science.physics.materials["refractario_silice_cal"].is_emergent is True
    assert ws.science.npc_knowledge[lead]["refractario_silice_cal"] == "reproducible_mastery"

    # 6. Un horno de arcilla común a 1050 °C DEBE fallar térmicamente
    fail_kiln = ws.science.propose_and_validate_invention(
        name="Horno de Barro Sobrecargado",
        description="Intento de alcanzar 1050 °C solo con arcilla común.",
        inventor_npc=lead,
        location_id=loc_id,
        problem_solved="coccion_alta_temperatura",
        components=[
            {"component_id": "camara", "mechanism_id": "horno_barro", "material_id": "arcilla", "quantity": 1},
        ],
        connections=[],
        energy_source_id="carbon_horno",
        operating_temp_c=1050.0,
        outputs={"product_name": "Cerámica Vitrificada"},
        tick=118,
        world_server=ws,
    )
    assert fail_kiln["success"] is False
    assert fail_kiln["technology"]["maturity"] == "concept"
    assert any("Fallo térmico" in e for e in fail_kiln["validation"]["errors"])

    # 7. El horno revestido con el nuevo material refractario SÍ valida a 1050 °C e impacta SkillLibrary + Market
    ok_kiln = ws.science.propose_and_validate_invention(
        name="Horno de Alta Temperatura con Revestimiento Refractario",
        description="Cámara cerámica protegida con ladrillo refractario emergente.",
        inventor_npc=lead,
        location_id=loc_id,
        problem_solved="coccion_alta_temperatura",
        components=[
            {"component_id": "forro", "mechanism_id": "revestimiento_termico", "material_id": "refractario_silice_cal", "quantity": 2},
            {"component_id": "camara", "mechanism_id": "horno_barro", "material_id": "arcilla", "quantity": 1},
        ],
        connections=[
            {"from_comp": "forro", "from_port": "contained_thermal", "to_comp": "camara", "to_port": "thermal"},
        ],
        energy_source_id="carbon_horno",
        operating_temp_c=1050.0,
        outputs={"product_name": "Loza Vitrificada Refractaria"},
        tick=120,
        investigation_id=inv.investigation_id,
        world_server=ws,
    )
    assert ok_kiln["success"] is True
    tech_id = ok_kiln["technology"]["tech_id"]
    assert ok_kiln["technology"]["maturity"] == "validated"
    assert ok_kiln["technology"]["performance"]["max_operating_temp_c"] >= 1200.0

    # Habilidad ejecutable registrada en el inventor y producto inyectado en el mercado
    inventor_agent = ws.active_agents[lead]
    assert f"skill_{tech_id}" in inventor_agent.memory.cortex.skill_library.skills
    assert f"techprod_{tech_id}" in ws.city_market.commodities

    # Cadena causal verificable en WorldHistory
    tech_hist = [e for e in ws.world_history.events.values() if e.metadata.get("tech_id") == tech_id]
    assert len(tech_hist) == 1
    assert len(tech_hist[0].causes) >= 2


def test_impossible_machines_and_port_incompatibilities_are_rejected():
    ws = WorldServer(enable_local_llm=False)
    inventor = next(iter(ws.npcs.keys()))
    loc_id = ws.npcs[inventor]["current_location"]

    # 1. Máquina de movimiento perpetuo (eficiencia > 1.0)
    perpetual = ws.science.propose_and_validate_invention(
        name="Rueda Perpetua de Oakhaven",
        description="Pretende generar más energía de la que consume.",
        inventor_npc=inventor,
        location_id=loc_id,
        problem_solved="energia_infinita",
        components=[
            {"component_id": "rueda", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1},
            {"component_id": "eje", "mechanism_id": "eje_engranaje", "material_id": "hierro", "quantity": 1},
        ],
        connections=[
            {"from_comp": "rueda", "from_port": "mechanical", "to_comp": "eje", "to_port": "mechanical"},
        ],
        energy_source_id="corriente_fluvial",
        operating_temp_c=40.0,
        outputs={"product_name": "Energía Perpetua"},
        tick=50,
        claimed_efficiency=1.25,
        world_server=ws,
    )
    assert perpetual["success"] is False
    assert perpetual["technology"]["maturity"] == "concept"
    assert any("conservación de energía" in e.lower() for e in perpetual["validation"]["errors"])

    # 2. Puertos incompatibles entre mecanismos (thermal_boost -> hydraulic)
    bad_ports = ws.science.propose_and_validate_invention(
        name="Fuelle Hidráulico Incoherente",
        description="Conecta aire caliente a una entrada hidráulica.",
        inventor_npc=inventor,
        location_id=loc_id,
        problem_solved="traccion",
        components=[
            {"component_id": "fuelle", "mechanism_id": "fuelle_aire", "material_id": "madera_roble", "quantity": 1},
            {"component_id": "rueda", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1},
        ],
        connections=[
            {"from_comp": "fuelle", "from_port": "thermal_boost", "to_comp": "rueda", "to_port": "hydraulic"},
        ],
        energy_source_id="fuerza_humana",
        operating_temp_c=60.0,
        outputs={"product_name": "Nada"},
        tick=52,
        world_server=ws,
    )
    assert bad_ports["success"] is False
    assert any("incompatibles" in e.lower() for e in bad_ports["validation"]["errors"])

    # 3. Fuente energética insuficiente para la temperatura solicitada
    weak_fuel = ws.science.propose_and_validate_invention(
        name="Horno de Leña para Acero",
        description="Pretende alcanzar 1200 °C con leña común sin fuelle.",
        inventor_npc=inventor,
        location_id=loc_id,
        problem_solved="fundicion",
        components=[
            {"component_id": "forro", "mechanism_id": "revestimiento_termico", "material_id": "arena_silice", "quantity": 1},
        ],
        connections=[],
        energy_source_id="lena_fuego",
        operating_temp_c=1200.0,
        outputs={"product_name": "Acero"},
        tick=55,
        world_server=ws,
    )
    assert weak_fuel["success"] is False
    assert any("insuficiente" in e.lower() for e in weak_fuel["validation"]["errors"])


def test_secrecy_barriers_maturity_progression_and_obsolescence():
    ws = _make_world_with_market()
    npcs = list(ws.npcs.keys())[:5]
    inventor, guild_peer, outsider, spy, institutional_adopter = npcs
    loc_id = ws.npcs[inventor]["current_location"]

    # Crear institución con secreto gremial donde solo están inventor y guild_peer
    guild = ws.continuity.register_institution(
        institution_id="gremio_prensas",
        name="Gremio de Mecánica Hidráulica",
        kind="guild",
        location_id=loc_id,
        founder_npc=inventor,
        tick=10,
        members=[inventor, guild_peer, institutional_adopter],
    )

    # Validar prensa hidráulica mecánicamente válida protegida por secreto gremial
    res = ws.science.propose_and_validate_invention(
        name="Prensa de Palanca Hidráulica",
        description="Rueda hidráulica acoplada a prensa de husillo metálico.",
        inventor_npc=inventor,
        location_id=loc_id,
        problem_solved="prensado_mecanico",
        components=[
            {"component_id": "rueda", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1},
            {"component_id": "prensa", "mechanism_id": "prensa_palanca", "material_id": "hierro", "quantity": 1},
        ],
        connections=[
            {"from_comp": "rueda", "from_port": "mechanical", "to_comp": "prensa", "to_port": "mechanical"},
        ],
        energy_source_id="corriente_fluvial",
        operating_temp_c=45.0,
        outputs={"product_name": "Chapa Prensada"},
        tick=200,
        secret_guild_id=guild.institution_id,
        world_server=ws,
    )
    assert res["success"] is True
    tech_id = res["technology"]["tech_id"]

    # Un externo NO miembro es bloqueado por el secreto gremial en mentorship normal
    blocked = ws.science.replicate_and_adopt_technology(
        tech_id=tech_id, adopter_npc=outsider, tick=205, channel="mentorship", world_server=ws
    )
    assert blocked["success"] is False
    assert blocked.get("blocked_by_secrecy") is True

    # Un miembro del gremio SÍ puede replicar -> madurez pasa a reproducible
    r1 = ws.science.replicate_and_adopt_technology(
        tech_id=tech_id, adopter_npc=guild_peer, tick=210, channel="mentorship", world_server=ws
    )
    assert r1["success"] is True
    assert r1["maturity"] == "reproducible"

    # Un espía puede romper la barrera vía canal 'espionage' -> 2 replicaciones, wear_rate <= 0.15 -> industrializable
    r2 = ws.science.replicate_and_adopt_technology(
        tech_id=tech_id, adopter_npc=spy, tick=215, channel="espionage",
        unintended_use="acuñación clandestina de fichas", world_server=ws
    )
    assert r2["success"] is True
    assert r2["maturity"] == "industrializable"
    assert "acuñación clandestina de fichas" in ws.science.technologies[tech_id].unintended_uses

    # Adopción institucional documenta el conocimiento en ContinuityEngine y lleva madurez a 'diffused'
    r3 = ws.science.replicate_and_adopt_technology(
        tech_id=tech_id, adopter_npc=institutional_adopter, tick=220, channel="institutional",
        institution_id=guild.institution_id, world_server=ws
    )
    assert r3["success"] is True
    assert r3["maturity"] == "diffused"
    assert len(ws.continuity.documents) >= 1

    # Verificar métricas científicas §13
    metrics = ws.science.get_metrics()
    assert metrics["novelty_emergent_technologies"] >= 1
    assert metrics["reproducibility_count"] >= 1
    assert metrics["adoption_diffused_count"] >= 1
    assert metrics["functional_validity_rate"] == 1.0

    # Marcar tecnología como obsoleta
    assert ws.science.mark_technology_obsolete(tech_id, reason="reemplazada_por_prensa_vapor", tick=400, world_server=ws) is True
    assert ws.science.technologies[tech_id].maturity == "obsolete"


def test_dreaming_preserves_scientific_evidence_and_sqlite_roundtrip(tmp_path):
    ws = _make_world_with_market()
    scientist = next(iter(ws.npcs.keys()))
    agent = ws.get_or_create_full_agent(scientist)
    loc_id = ws.npcs[scientist]["current_location"]

    # Generar observación, hipótesis NO confirmada y experimento en tick 10
    inv = ws.science.start_investigation(
        lead_npc=scientist,
        location_id=loc_id,
        observation="El cobre puro se dobla al golpear granito.",
        question="¿Aleando cobre con estaño aumenta la dureza?",
        tick=10,
        world_server=ws,
    )
    hyp = ws.science.propose_hypothesis(
        investigation_id=inv.investigation_id,
        author_npc=scientist,
        statement="Mezclar 88% cobre y 12% estaño a 900 °C produce aleación con dureza >= 5.0.",
        predicted_property="hardness",
        predicted_direction="threshold_gt",
        predicted_target_value=5.0,
        test_variables={"ratios": {"cobre": 0.88, "estano": 0.12}, "firing_temp_c": 900.0, "duration_ticks": 10},
        tick=12,
        world_server=ws,
    )
    trial = ws.science.run_material_experiment(hyp.hypothesis_id, scientist, tick=14, world_server=ws)
    assert trial.passed is True
    ws.science.register_discovered_material(
        inv.investigation_id, "bronce_oakhaven", "Bronce Fundido de Oakhaven",
        trial.trial_id, scientist, tick=16, world_server=ws,
    )

    # Añadir memorias triviales de ruido en tick 15
    noise_ids = []
    for i in range(6):
        m = agent.memory.cortex.record_memory(
            modality="EVENT",
            content=f"Barrí polvo rutinario sin importancia {i}",
            tick=15,
            importance=0.20,
            valence=0.0,
            provenance="experience",
            source_agent=scientist,
            lazy_embed=True,
        )
        noise_ids.append(m.id)

    # Ejecutar sueño 1500 ticks después (supera ampliamente ventana de poda Ebbinghaus de 672 ticks)
    res_sleep = SleepTimeDreamingEngine.execute_sleep_dreaming_cycle(
        cortex=agent.memory.cortex,
        homeostasis_drives=agent.drives,
        emotional_state=agent.sheet.emotions,
        current_tick=1520,
        llm_client=None,
    )
    assert res_sleep["pruned_count"] >= 6

    # Verificar que el ruido se podó pero TODA evidencia científica / hipótesis sobrevive activa
    for nid in noise_ids:
        assert agent.memory.cortex.items[nid].is_active is False

    sci_mems = [
        m for m in agent.memory.cortex.items.values()
        if m.metadata.get("preserve_evidence") or m.provenance_type in ("experiment", "hypothesis", "scientific_observation")
    ]
    assert len(sci_mems) >= 3
    assert all(m.is_active for m in sci_mems)

    # Persistencia SQLite roundtrip completo de science_state
    db_path = str(tmp_path / "v2_bloque3_science.db")
    store = SQLiteStateStore(db_path)
    store.save_world(ws, city_market=ws.city_market)

    ws2 = WorldServer(enable_local_llm=False)
    ws2.city_market = CityResourceMarket()
    loaded = store.load_world(ws2, city_market=ws2.city_market)
    assert loaded["success"] is True
    assert "bronce_oakhaven" in ws2.science.physics.materials
    assert ws2.science.physics.materials["bronce_oakhaven"].is_emergent is True
    assert inv.investigation_id in ws2.science.investigations
    assert hyp.hypothesis_id in ws2.science.hypotheses
    assert trial.trial_id in ws2.science.trials
    assert ws2.science.npc_knowledge[scientist]["bronce_oakhaven"] == "reproducible_mastery"
