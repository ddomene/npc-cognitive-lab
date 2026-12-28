"""
Tests del Bloque 12 — Historia emergente viva, cadenas causales automáticas, percepciones
divergentes con impacto real, reputación regional/familiar, evolución biográfica, herencia
completa en 7 capas por régimen de época, variación generacional autónoma, cultura viva
y ciclo orgánico de instituciones (PFC Motor Multiépoca §§9–14, §17).
"""
from core.agency_tools import LoanRecord
from core.reputation_commerce import SocialReputationEngine
from core.resource_market import CityResourceMarket
from core.social_institutions import SocialContract
from core.world_server import WorldServer
from memory.skill_library import ExecutableSkill


def test_automatic_causal_chains_crisis_to_law_and_crime_to_enforcement():
    """PFC §10.2–§10.3: crisis climática -> ley política y denuncia -> sanción se enlazan automáticamente."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    mkt = CityResourceMarket(era_package=ws.era_package)
    ws.city_market = mkt

    # Forzar tormenta severa en granja para provocar corte de suministros y crisis económica
    ws.chronos.biome_weathers["granja"] = "tormenta"
    ws.chronos.tick = 120
    mkt.commodities["harina"].total_stock = 1.5
    step_res = ws.step_market_with_climate_and_politics(city_market=mkt, elapsed_ticks=48)
    crisis_eid = step_res.get("crisis_event_id")
    assert crisis_eid is not None
    crisis_ev = ws.world_history.get_event(crisis_eid)
    assert crisis_ev is not None
    assert crisis_ev.event_type == "economic_crisis"
    assert "granja" in crisis_ev.preconditions.get("blocked_biomes", [])

    # Asamblea vota subsidio de emergencia -> debe heredar crisis_eid en `causes`
    names = list(ws.npcs.keys())[:7]
    voters = [ws.get_or_create_full_agent(n) for n in names]
    motion = ws.governance.propose_contextual_motion(
        voters[0], ws, mkt, current_tick=140, forced_type="EMERGENCY_SUBSIDY"
    )
    assert motion is not None
    ws.governance.conduct_assembly_vote(motion, voters, ws, mkt, current_tick=140)
    law_events = ws.world_history.query_events(event_type="political_law")
    assert len(law_events) >= 1
    assert crisis_eid in law_events[-1].causes

    # Cadena delito -> sanción + rumor divergente automático
    guards = ws.health_justice.get_guards(ws.npcs)
    offender = next(n for n in ws.npcs if n not in guards)
    victim = next(n for n in ws.npcs if n not in guards and n != offender)
    loc_id = next(iter(ws.locations.keys()))
    rep = ws.health_justice.report_crime(offender, victim, "hurto_desesperado", loc_id, "Robo de grano", ws, tick=150)
    inc_id = rep["incident"]["incident_id"]
    crime_eid = ws.health_justice.incidents[inc_id].history_event_id
    assert crime_eid is not None
    assert len(ws.world_history.get_event(crime_eid).perceptions) >= 1

    enf = ws.health_justice.investigate_and_enforce(guards[0], inc_id, ws, tick=160)
    assert enf["success"] is True
    enf_events = ws.world_history.query_events(event_type="legal_enforcement")
    assert crime_eid in enf_events[-1].causes


def test_divergent_perception_rumor_causes_real_commercial_distrust_without_altering_fact():
    """PFC §10.4: un rumor falso altera desconfianza/precios reales sin modificar el hecho objetivo."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    merchant_name = next(iter(ws.npcs.keys()))
    merchant = ws.get_or_create_full_agent(merchant_name)
    loc = ws.locations[ws.npcs[merchant_name]["current_location"]]

    ev = ws.world_history.record_event(
        event_type="economic_event",
        tick=50,
        calendar_year=ws.chronos.calendar_year,
        location_id=loc.id,
        region=loc.region,
        action_summary="Balanza comercial revisada sin irregularidades por el gremio.",
        participants=["MercaderErrante"],
    )
    objective_before = ev.action_summary

    pol_before = SocialReputationEngine.evaluate_commercial_policy(
        merchant, merchant.memory.cortex, "MercaderErrante",
        continuity=ws.continuity, region=loc.region,
    )
    assert pol_before.tier == "NEUTRAL"
    assert pol_before.price_multiplier == 1.0

    # Propagar rumor malicioso sobre el evento objetivo
    prop = ws.world_history.propagate_social_perception(
        world_server=ws,
        event_id=ev.event_id,
        observer="Rival del Mercado",
        belief_text="Dicen que MercaderErrante usó monedas_falsas y engañó en el peso.",
        tick=60,
        distortion_type="rumor",
        target_entity="MercaderErrante",
        trust_delta=-0.65,
        region=loc.region,
    )
    assert prop["success"] is True
    # El hecho objetivo permanece intacto
    assert ws.world_history.get_event(ev.event_id).action_summary == objective_before
    assert "Rival del Mercado" in ws.world_history.get_event(ev.event_id).perceptions

    # Pero la política comercial real del mercader ahora penaliza a MercaderErrante
    pol_after = SocialReputationEngine.evaluate_commercial_policy(
        merchant, merchant.memory.cortex, "MercaderErrante",
        continuity=ws.continuity, region=loc.region,
    )
    assert pol_after.trust_score < pol_before.trust_score
    assert pol_after.tier in ("SUSPICIOUS", "BLACKLISTED_FRAUDSTER")


def test_regional_reputation_diverges_across_biomes_and_evolves_life_goals():
    """PFC §11.2–§11.3: prestigio opuesto por bioma y evolución biográfica de metas vitales."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    ws.continuity.update_regional_reputation("valle", "ViajeroReal", +0.80, "salvó el granero", tick=20)
    ws.continuity.update_regional_reputation("costa", "ViajeroReal", -0.80, "disputa portuaria", tick=25)

    rep_valle = ws.continuity.get_effective_reputation("ViajeroReal", region="valle")
    rep_costa = ws.continuity.get_effective_reputation("ViajeroReal", region="costa")
    assert rep_valle["commercial_bias"] > 0.25
    assert rep_costa["commercial_bias"] < -0.25

    npc_name = next(iter(ws.npcs.keys()))
    ws.npcs[npc_name]["age"] = 20
    m1 = ws.continuity.evolve_npc_life_goals(ws, npc_name, tick=30)
    assert m1 is not None and m1["new_tier"] == "aprendiz"

    ws.npcs[npc_name]["age"] = 50
    ag = ws.get_or_create_full_agent(npc_name)
    ag.sheet.inventory.silver_coins = 200.0
    m2 = ws.continuity.evolve_npc_life_goals(ws, npc_name, tick=100)
    assert m2 is not None and m2["new_tier"] == "patrocinador_referente"
    assert m2["event_id"] is not None
    assert "legado" in ws.npcs[npc_name]["existential_longing"].lower()


def test_full_inheritance_regimes_loans_properties_contracts_and_no_skill_cloning():
    """PFC §§12.2–12.3, §13.1–§13.2: herencia completa por régimen de época sin clonar skills."""
    # 1. Régimen equal_split (contemporary_2026) + préstamos, contratos, propiedades y memoria familiar
    ws = WorldServer(enable_local_llm=False, era_id="contemporary_2026", demography_mode="realistic")
    names = list(ws.npcs.keys())
    parent, heir1, heir2, third = names[0], names[1], names[2], names[3]
    ws.kinship.children_of[parent] = [heir1, heir2]
    ws.kinship.parents_of[heir1] = [parent]
    ws.kinship.parents_of[heir2] = [parent]

    p_ag = ws.get_or_create_full_agent(parent)
    h1_ag = ws.get_or_create_full_agent(heir1)
    h2_ag = ws.get_or_create_full_agent(heir2)
    p_ag.sheet.inventory.silver_coins = 200.0
    h1_before = h1_ag.sheet.inventory.silver_coins
    h2_before = h2_ag.sheet.inventory.silver_coins

    # Habilidad individual NO documentada -> NO debe clonarse al heredero
    p_ag.memory.cortex.skill_library.register_skill(
        ExecutableSkill(
            skill_id="algoritmo_privado_x",
            name="Algoritmo Privado X",
            category="tecnologia",
            description="Técnica no archivada.",
            source_origin="direct_experience",
            produced_item_name="Módulo X",
            market_value_silver=90.0,
        )
    )
    # Préstamo activo, contrato, deuda moral, local en propiedad y solar construido
    loan = LoanRecord(
        loan_id="ln_test_1", borrower=parent, lender=third,
        principal=50.0, repayment_due=55.0, issued_tick=10, due_tick=500, status="active",
    )
    ws.agency_toolbox.loans.append(loan)
    p_ag.sheet.institutions.active_contracts.append(
        SocialContract(
            id="ctr_test_1", initiator_name=parent, counterparty_name=third,
            description_terms="Suministro técnico", compensation_terms="40 EUR",
            deadline_tick=600, created_tick=10, status="active",
        )
    )
    p_ag.sheet.institutions.moral_ledger.record_favor(third, 0.80, "Rescate financiero")
    sample_loc = next(iter(ws.locations.values()))
    sample_loc.owner_npc = parent
    sample_plot = next(iter(ws.buildable_plots.values()))
    sample_plot.builder_id = parent

    res = ws.continuity.process_npc_death_legacy(ws, parent, tick=200, cause_of_death="vejez")
    assert res["success"] is True
    leg = res["legacy"]
    econ = leg["layers"]["economica"]
    assert leg["inheritance_regime"] == "equal_split"
    assert round(h1_ag.sheet.inventory.silver_coins - h1_before, 2) == 100.0
    assert round(h2_ag.sheet.inventory.silver_coins - h2_before, 2) == 100.0
    assert loan.borrower == heir1
    assert sample_loc.owner_npc == heir1
    assert sample_plot.builder_id == heir1
    assert "ctr_test_1" in econ["inherited_contracts"]
    assert leg["layers"]["social"]["inherited_moral_obligations"] >= 1
    assert heir1 in leg["layers"]["social"]["remembered_by_survivors"]
    # Regla estricta PFC §12.3: la skill individual NO se clona
    assert leg["layers"]["cientifica_tecnologica"]["skills_auto_cloned_to_heir"] is False
    assert "algoritmo_privado_x" not in h1_ag.memory.cortex.skill_library.skills
    # Memoria familiar registrada en córtex del heredero
    assert any(m.provenance_type == "family_memory" for m in h1_ag.memory.cortex.items.values())

    # 2. Régimen communal_trust (future_2500): 50% a tesorería comunal
    ws_f = WorldServer(enable_local_llm=False, era_id="future_2500", demography_mode="realistic")
    f_names = list(ws_f.npcs.keys())
    ws_f.kinship.children_of[f_names[0]] = [f_names[1]]
    f_parent = ws_f.get_or_create_full_agent(f_names[0])
    f_heir = ws_f.get_or_create_full_agent(f_names[1])
    f_parent.sheet.inventory.silver_coins = 100.0
    treas_before = ws_f.governance.treasury_silver
    h_before_f = f_heir.sheet.inventory.silver_coins
    r_f = ws_f.continuity.process_npc_death_legacy(ws_f, f_names[0], tick=100)
    assert r_f["legacy"]["inheritance_regime"] == "communal_trust"
    assert round(ws_f.governance.treasury_silver - treas_before, 2) == 50.0
    assert round(f_heir.sheet.inventory.silver_coins - h_before_f, 2) == 50.0


def test_autonomous_generational_variation_and_living_culture_extinction():
    """PFC §12.4, §14.4: variación vocacional autónoma y extinción cultural si desaparecen practicantes."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval", demography_mode="realistic")
    # Verificar siembra inicial de prácticas culturales vivas
    assert len(ws.continuity.cultural_practices) >= 2

    # Crear práctica con 1 único practicante y comprobar extinción al fallecer
    lone = next(iter(ws.npcs.keys()))
    ws.continuity.register_cultural_practice(
        practice_id="canto_antiguo",
        name="Canto de los Molinos Antiguos",
        original_meaning="Rito solitario del viejo molino",
        tick=10,
        practitioners=[lone],
    )
    ws.continuity.process_npc_death_legacy(ws, lone, tick=50)
    assert ws.continuity.cultural_practices["canto_antiguo"].is_extinct is True

    # Avanzar 35 años con nacimientos -> debe ocurrir variación vocacional autónoma (generational_variation)
    ws2 = WorldServer(enable_local_llm=False, era_id="contemporary_2026", demography_mode="realistic")
    ws2.multiscale.advance_compressed(ws2, steps=35, scale="year", enable_mortality=True, seed=99)
    var_events = ws2.world_history.query_events(event_type="generational_variation")
    assert len(var_events) >= 1


def test_organic_institution_founding_evolution_and_dissolution():
    """PFC §14.3, §17: adopción >=3 funda asociación -> madura a escuela -> disuelve si queda sin miembros."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    names = list(ws.npcs.keys())[:5]
    loc_id = next(iter(ws.locations.keys()))
    # Registrar tecnología validada e inducir 3 adoptantes -> debe fundarse asociación orgánica
    prop = ws.science.propose_and_validate_invention(
        name="Horno de Cocción Controlada",
        description="Cámara cerámica eficiente para cocción estable a 680 °C.",
        inventor_npc=names[0],
        location_id=loc_id,
        problem_solved="coccion_estable",
        components=[
            {"component_id": "camara", "mechanism_id": "horno_barro", "material_id": "arcilla", "quantity": 1},
        ],
        connections=[],
        energy_source_id="carbon_horno",
        operating_temp_c=680.0,
        outputs={"product_name": "Cerámica Esmaltada"},
        tick=20,
        world_server=ws,
    )
    assert prop["success"] is True
    assert prop["validation"]["valid"] is True
    tech_id = prop["technology"]["tech_id"]
    ws.science.replicate_and_adopt_technology(tech_id, names[1], tick=30, world_server=ws)
    ws.science.replicate_and_adopt_technology(tech_id, names[2], tick=40, world_server=ws)

    cand_iid = f"inst_tech_{tech_id}"
    assert cand_iid in ws.continuity.institutions
    inst = ws.continuity.institutions[cand_iid]
    assert inst.kind == "guild"
    assert len(inst.stored_doc_ids) >= 1

    # Añadir un segundo documento y avanzar >10 años -> debe evolucionar orgánicamente a 'school'
    ws.science.replicate_and_adopt_technology(tech_id, names[3], tick=50, world_server=ws)
    tpy = ws.chronos.ticks_per_day * ws.chronos.days_per_year
    evo = ws.continuity.evolve_institutions_cycle(ws, tick=50 + tpy * 12, calendar_year=ws.chronos.calendar_year + 12)
    assert cand_iid in evo["evolved"]
    assert ws.continuity.institutions[cand_iid].kind == "school"

    # Crear institución sin miembros vivos y verificar disolución orgánica tras >15 años
    ws.continuity.register_institution(
        institution_id="inst_huerfana", name="Taller Huérfano", kind="workshop",
        location_id="world", founder_npc="FantasmaInexistente", tick=100, members=[],
    )
    evo2 = ws.continuity.evolve_institutions_cycle(ws, tick=100 + tpy * 20, calendar_year=ws.chronos.calendar_year + 20)
    assert "inst_huerfana" in evo2["dissolved"]
    assert ws.continuity.institutions["inst_huerfana"].status == "dissolved"
