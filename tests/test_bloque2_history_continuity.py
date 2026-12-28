"""
Pruebas del Bloque 2 (v2): WorldHistory Causal, Continuidad Generacional en 7 Capas,
Instituciones como Memoria Externa, Cultura Viva e Historiador del Mundo (PDF 2 Parte II §§9–17).
"""
from core.world_server import WorldServer
from memory.skill_library import ExecutableSkill, SkillStep
from memory.persistence import SQLiteStateStore


def test_causal_chains_multiple_causes_and_fact_vs_perception():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    wh = ws.world_history

    e1 = wh.record_event(
        event_type="economic_crisis",
        tick=100, calendar_year=100, location_id="villa_olivar", region="campos_olivo",
        action_summary="Sequía severa reduce en un 40% la cosecha de aceite en las colinas.",
        participants=["Quinto"],
    )
    e2 = wh.record_event(
        event_type="political_law",
        tick=120, calendar_year=100, location_id="curia_foro", region="foro_ciudad",
        action_summary="El Senado duplica los aranceles portuarios para cubrir el déficit.",
        participants=["Lucio Valerio", "Cayo Navio"],
        causes=[e1.event_id],
    )
    e3 = wh.record_event(
        event_type="conflict",
        tick=250, calendar_year=100, location_id="muelle_antiguo", region="puerto_antiguo",
        action_summary="Huelga de estibadores y protesta del Collegium en los muelles.",
        participants=["Flavia", "Cayo Navio", "Lucio Valerio"],
        causes=[e1.event_id, e2.event_id],   # Múltiples causas directas e indirectas
    )
    # Separación estricta hecho vs. percepción social (propaganda / rumor)
    wh.record_perception(
        e3.event_id, observer="Senado Patricio",
        belief_text="La revuelta fue financiada por navieros extranjeros para derrocar la Curia.",
        tick=255, distortion_type="propaganda",
    )

    ancestors = wh.trace_causal_ancestry(e3.event_id)
    assert {a["event_id"] for a in ancestors} == {e1.event_id, e2.event_id}
    descendants = wh.trace_causal_descendants(e1.event_id)
    assert {d["event_id"] for d in descendants} == {e2.event_id, e3.event_id}

    # El hecho real permanece intacto pese a la propaganda
    assert "Huelga de estibadores" in wh.get_event(e3.event_id).action_summary
    assert "Senado Patricio" in wh.get_event(e3.event_id).perceptions
    metrics = wh.get_metrics()
    assert metrics["causal_linked_ratio"] > 0.5
    assert metrics["events_with_divergent_perceptions"] >= 1


def test_death_legacy_7_layers_inherit_vs_learn_and_knowledge_loss():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    flavia = ws.get_or_create_full_agent("Flavia")
    marco = ws.get_or_create_full_agent("Marco Fabia")
    sabina = ws.get_or_create_full_agent("Sabina")

    # Establecer vínculo madre -> hijo en KinshipEngine (Marco heredero principal)
    ws.kinship._add_parent_child("Flavia", "Marco Fabia")

    # Flavia domina 2 habilidades: una la plasma en un cuaderno físico y otra queda solo en su memoria individual
    documented_skill = ExecutableSkill(
        skill_id="horno_anfora_sellada",
        name="Sellado Térmico de Ánforas",
        category="ceramica",
        description="Mezcla de arcilla y sílice para sellar ánforas de alta presión térmica.",
        source_origin="deduccion_propia",
        required_station="taller",
        steps=[SkillStep(1, "mezclar", "arcilla_silice")],
        produced_item="anfora_sellada",
        produced_item_name="Ánfora Sellada",
        mastery_level=0.92,
    )
    unarchived_skill = ExecutableSkill(
        skill_id="esmalte_secreto_flavia",
        name="Esmalte Purpúreo Secreto de Flavia",
        category="ceramica",
        description="Pigmento mineral único jamás escrito ni enseñado.",
        source_origin="deduccion_propia",
        required_station="taller",
        steps=[SkillStep(1, "moler", "pigmento")],
        produced_item="esmalte_purpureo",
        produced_item_name="Esmalte Purpúreo",
        mastery_level=0.95,
    )
    flavia.memory.cortex.skill_library.register_skill(documented_skill)
    flavia.memory.cortex.skill_library.register_skill(unarchived_skill)
    flavia.sheet.inventory.silver_coins = 180.0

    doc = ws.continuity.create_document_from_skill("Flavia", documented_skill, tick=50, owner_npc="Flavia")
    marco_coins_before = marco.sheet.inventory.silver_coins

    # Fallece Flavia: se activan las 7 capas de continuidad
    res = ws.continuity.process_npc_death_legacy(ws, "Flavia", tick=300, cause_of_death="vejez")
    assert res["success"] is True
    leg = res["legacy"]
    assert leg["primary_heir"] == "Marco Fabia"
    assert set(leg["layers"].keys()) == {
        "familiar", "social", "economica", "institucional",
        "cultural", "cientifica_tecnologica", "historica",
    }

    # 1. Hereda plata y cuaderno físico, pero NO clona automáticamente la habilidad práctica (PDF 2 §12.3)
    assert marco.sheet.inventory.silver_coins == round(marco_coins_before + 180.0, 2)
    assert doc.doc_id in leg["layers"]["cientifica_tecnologica"]["inherited_doc_ids"]
    assert leg["layers"]["cientifica_tecnologica"]["skills_auto_cloned_to_heir"] is False
    assert marco.memory.cortex.skill_library.get_skill("horno_anfora_sellada") is None

    # 2. La habilidad jamás documentada ni enseñada se PIERDE al morir Flavia
    assert "Esmalte Purpúreo Secreto de Flavia" in leg["layers"]["cientifica_tecnologica"]["lost_individual_skills"]
    assert any(r["skill_id"] == "esmalte_secreto_flavia" for r in ws.continuity.lost_knowledge_records)

    # 3. Marco debe ESTUDIAR el cuaderno heredado para reconstruir la habilidad (maestría inicial 0.24, no 0.92)
    study_res = ws.continuity.study_inherited_document(ws, "Marco Fabia", doc.doc_id, tick=340)
    assert study_res["success"] is True
    assert study_res["initial_mastery"] == 0.24
    assert marco.memory.cortex.skill_library.get_skill("horno_anfora_sellada") is not None

    # 4. Variación generacional: Sabina abandona su oficio previo para abrir una red comercial (PDF 2 §12.4)
    voc = ws.continuity.change_generational_vocation(ws, "Sabina", "Mercader de Rutas Costeras", "eleccion_generacional", tick=360)
    assert voc["success"] is True
    assert sabina.role == "Mercader de Rutas Costeras"


def test_institutional_dissolution_forgetting_and_cultural_reinterpretation():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    sk = ExecutableSkill(
        skill_id="hidraulica_puerto",
        name="Compuerta Hidráulica de Muelle",
        category="ingenieria",
        description="Regulación de mareas en dársenas.",
        source_origin="experimento",
        steps=[SkillStep(1, "ensamblar", "compuerta")],
        mastery_level=0.80,
    )
    inst = ws.continuity.register_institution(
        institution_id="inst_taller_muelle",
        name="Taller Hidráulico del Muelle",
        kind="workshop",
        location_id="muelle_antiguo",
        founder_npc="Cayo Navio",
        tick=20,
        members=["Cayo Navio", "Sexto"],
        world_history=ws.world_history,
        calendar_year=100,
    )
    doc = ws.continuity.create_document_from_skill("Cayo Navio", sk, tick=25, owner_npc=None, institution_id=inst.institution_id)
    doc.owner_npc = None   # Solo existía en el archivo institucional

    # Al disolverse sin transferencia, el archivo se pierde históricamente
    dis = ws.continuity.dissolve_institution(
        inst.institution_id, tick=400, reason="quiebra_por_crisis",
        transfer_to_institution_id=None, world_history=ws.world_history, calendar_year=101,
    )
    assert dis["success"] is True
    assert doc.doc_id in dis["lost_docs"]
    assert ws.continuity.institutions[inst.institution_id].status == "dissolved"

    # Cultura viva y reinterpretación entre generaciones (PDF 2 §14.4)
    pr = ws.continuity.register_cultural_practice(
        practice_id="fiesta_anforas",
        name="Procesión de las Ánforas Encendidas",
        original_meaning="Conmemorar la salvación del puerto tras la tormenta del año 100",
        tick=150, region="puerto_antiguo", practitioners=["Flavia", "Tulia"],
    )
    ok = ws.continuity.reinterpret_practice(
        pr.practice_id,
        new_meaning="Festividad comercial anual que celebra el inicio de la navegación estival",
        generation=3, tick=12000, world_history=ws.world_history, calendar_year=160,
    )
    assert ok is True
    assert pr.original_meaning != pr.current_meaning
    assert len(pr.reinterpretations) == 1


def test_world_historian_6_levels_and_sqlite_roundtrip(tmp_path):
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    e1 = ws.world_history.record_event(
        event_type="discovery", tick=50, calendar_year=100, location_id="taller_anforas", region="foro_ciudad",
        action_summary="Flavia observa menor rotura térmica al mezclar arcilla con sílice.",
        participants=["Flavia"], families=["Fabia"], institutions=["inst_collegium_alfareros"],
        metadata={"tech_id": "arcilla_refractaria_v1"},
    )
    e2 = ws.world_history.record_event(
        event_type="invention", tick=90, calendar_year=100, location_id="taller_anforas", region="foro_ciudad",
        action_summary="Flavia y Sexto validan un revestimiento refractario para hornos.",
        participants=["Flavia", "Sexto"], families=["Fabia"], institutions=["inst_collegium_alfareros"],
        causes=[e1.event_id], metadata={"tech_id": "arcilla_refractaria_v1"},
    )
    ws.world_history.record_perception(e2.event_id, "Cayo Navio", "Dicen que usaron ceniza mágica volcánica.", tick=95, distortion_type="rumor")

    # Los 6 niveles del Historiador (solo lectura, estrictamente anclados en event_ids)
    bio = ws.historian.generate_biography("Flavia")
    fam = ws.historian.generate_family_history("Fabia")
    loc = ws.historian.generate_local_history("foro_ciudad")
    inst = ws.historian.generate_institutional_history("inst_collegium_alfareros")
    tech = ws.historian.generate_technological_history("arcilla_refractaria_v1")
    glob = ws.historian.generate_global_chronicle()

    for report in (bio, fam, loc, inst, tech, glob):
        assert report["grounded_only_in_recorded_facts"] is True
        assert report["events_count"] >= 2
        assert e2.event_id in report["source_event_ids"]
    assert "ceniza mágica" in tech["narrative"]
    assert len(tech["divergent_perceptions"]) == 1

    # Persistencia SQLite WAL roundtrip de WorldHistory + Continuity
    db_path = str(tmp_path / "bloque2_history.db")
    store = SQLiteStateStore(db_path=db_path)
    store.save_world(ws)

    ws2 = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    store.load_world(ws2)
    assert ws2.world_history.get_event(e2.event_id) is not None
    assert ws2.world_history.get_event(e2.event_id).causes == [e1.event_id]
