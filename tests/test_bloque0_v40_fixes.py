"""
Pruebas de regresión del Bloque 0 (v40.1 / inicio rama v2):
Verifica las 4 correcciones arquitectónicas diagnosticadas en El Salón de las Rosas:
  1. FastDecisionGate + SkillLibrary: exige encargo imperativo explícito, filtra stopwords
     de lugar y escala a Sistema 2 cuando faltan útiles en skills aprendidas (`maestro:*`).
  2. Dinámica PAD Ornstein-Uhlenbeck: evita saturación asintótica en (1.00, 0.00, 1.00)
     y preserva el temperamento basal sembrado.
  3. SEEK_SHELTER en refugios interiores locales + enrutamiento nocturno ponderado que abre
     tráfico orgánico adulto hacia `casa_meretrices`.
  4. ConversationalArbiter con prioridad real de vocativo + etiquetado explícito de habilidades
     secundarias (`maestro:*`) en `<procedural_skills>` del briefing LLM.
"""
import copy

from core.world_server import WorldServer
from core.decision_gating import FastDecisionGate
from core.emotions import EmotionalState, PADCoordinates
from core.autonomy_engine import UtilityGOAPPlanner
from core.conversational_arbiter import ConversationalArbiter
from core.world_books import WORLD_TREATISES
from memory.cognitive_seeding import CognitiveSeedingEngine
from memory.knowledge_ingestion import KnowledgeIngestionEngine


def test_fast_decision_gate_no_misfire_on_open_salon_prompts_and_diffused_skills():
    ws = WorldServer(enable_local_llm=False)
    CognitiveSeedingEngine.apply_salon_de_las_rosas_seeding(ws)

    margot = ws.get_or_create_full_agent("Madame Margot")
    viviana = ws.get_or_create_full_agent("Viviana")
    rosalia = ws.get_or_create_full_agent("Rosalía")

    # Clonar habilidades de Viviana y Rosalía hacia Margot como difusión social (`maestro:*`)
    lute_clone = copy.deepcopy(viviana.memory.cortex.skill_library.get_skill("balada_laud_sincronia_acustica"))
    lute_clone.source_origin = "maestro:Viviana"
    lute_clone.mastery_level = 0.50
    margot.memory.cortex.skill_library.register_skill(lute_clone)

    cards_clone = copy.deepcopy(rosalia.memory.cortex.skill_library.get_skill("partida_naipes_alta_mesa"))
    cards_clone.source_origin = "maestro:Mirabel"
    cards_clone.mastery_level = 0.25
    margot.memory.cortex.skill_library.register_skill(cards_clone)

    loc_salon = {"id": "casa_meretrices", "name": "Casa de las Meretrices (Salón de las Rosas)", "tick": 8640, "player_name": "Aventurero"}

    # 1. Preguntas abiertas y balances de 90 días NO deben ser interceptados por FastDecisionGate
    open_prompts = [
        "Dame tu balance de estos 90 días en el Salón de las Rosas",
        "¿Cómo va la partida y la asamblea en el Salón?",
        "Quiero saber qué opinas sobre el arancel y el Salón",
        "Cuéntame cómo fue la velada del té de jazmín y la música en el Salón",
    ]
    for prompt in open_prompts:
        dec = FastDecisionGate.evaluate_request(
            npc_profile=ws.npcs["Madame Margot"],
            user_message=prompt,
            location_context=loc_salon,
            cortex=margot.memory.cortex,
            agent_obj=margot,
        )
        assert dec.verdict == "ESCALATE_TO_SYSTEM2", f"Interceptó falsamente '{prompt}' con {dec.verdict}: {dec.reasoning}"

    # 2. Encargo de una habilidad aprendida por difusión social (`maestro:*`) sin útiles físicos -> escala a S2
    dec_diffused = FastDecisionGate.evaluate_request(
        npc_profile=ws.npcs["Madame Margot"],
        user_message="Prepárame una balada de laúd ahora mismo",
        location_context=loc_salon,
        cortex=margot.memory.cortex,
        agent_obj=margot,
    )
    assert dec_diffused.verdict == "ESCALATE_TO_SYSTEM2"

    # 3. Encargo imperativo explícito de una habilidad propia/estudiada SIGUE resolviendo a 0 tokens
    tressa = ws.get_or_create_full_agent("Tressa")
    treatise = WORLD_TREATISES[0]
    KnowledgeIngestionEngine.ingest_book_or_document(
        cortex=tressa.memory.cortex,
        book_title=treatise.title,
        author=treatise.author,
        raw_text=treatise.raw_text,
        category=treatise.category,
        current_tick=1,
    )
    dec_kitchen = FastDecisionGate.evaluate_request(
        npc_profile=ws.npcs["Tressa"],
        user_message="Prepárame un estofado de ciervo al enebro",
        location_context={"id": "taberna_el_roble", "name": "Taberna El Roble", "tick": 5},
        cortex=tressa.memory.cortex,
        agent_obj=tressa,
    )
    assert dec_kitchen.verdict == "EXECUTE_PROCEDURAL_SKILL"
    assert dec_kitchen.preconditions_met is True
    assert dec_kitchen.tokens_used == 0

    # Y fuera de cocina sigue detectando fallo físico de precondiciones para habilidad propia/estudiada
    dec_plaza = FastDecisionGate.evaluate_request(
        npc_profile=ws.npcs["Tressa"],
        user_message="Prepárame un estofado de ciervo al enebro",
        location_context={"id": "plaza_valle", "name": "Plaza Mayor", "tick": 5},
        cortex=tressa.memory.cortex,
        agent_obj=tressa,
    )
    assert dec_plaza.verdict == "EXECUTE_PROCEDURAL_SKILL"
    assert dec_plaza.preconditions_met is False


def test_ornstein_uhlenbeck_pad_prevents_asymptotic_saturation():
    ws = WorldServer(enable_local_llm=False)
    CognitiveSeedingEngine.apply_salon_de_las_rosas_seeding(ws)
    margot = ws.get_or_create_full_agent("Madame Margot")

    # Baseline sembrado debe coincidir con el temperamento de Madame Margot (0.35, 0.45, 0.88)
    assert abs(margot.sheet.emotions.baseline_pad.pleasure - 0.35) <= 0.02
    assert abs(margot.sheet.emotions.baseline_pad.arousal - 0.45) <= 0.02
    assert abs(margot.sheet.emotions.baseline_pad.dominance - 0.88) <= 0.02

    # Simular 300 ticks con impulsos sociales positivos frecuentes + ciclos de sueño
    for t in range(1, 301):
        if t % 8 == 0:
            margot.sheet.emotions.apply_emotional_event(
                delta_pleasure=+0.22, delta_arousal=+0.06, delta_dominance=+0.12
            )
        margot.tick_time(1, current_tick=t)
        if t % 96 == 0:
            margot.sleep_cycle(current_tick=t)

    p = margot.sheet.emotions.current_pad.pleasure
    a = margot.sheet.emotions.current_pad.arousal
    d = margot.sheet.emotions.current_pad.dominance

    # Sin saturación rígida en (1.00, 0.00, 1.00): mantiene margen y arousal vivo cerca del basal
    assert p < 0.96, f"Pleasure saturado en {p}"
    assert d < 0.99, f"Dominance saturado en {d}"
    assert 0.25 <= a <= 0.75, f"Arousal colapsó o saturó en {a}"

    # Determinismo estricto del micro-ruido OU por semilla y convergencia exacta con noise_std=0
    e1 = EmotionalState(baseline_pad=PADCoordinates(0.3, 0.4, 0.5), current_pad=PADCoordinates(0.95, 0.05, 0.95))
    e2 = EmotionalState(baseline_pad=PADCoordinates(0.3, 0.4, 0.5), current_pad=PADCoordinates(0.95, 0.05, 0.95))
    for t in range(1, 25):
        e1.step_ornstein_uhlenbeck(dt=1.0, theta=0.06, noise_std=0.015, seed_key="TestNPC", tick=t)
        e2.step_ornstein_uhlenbeck(dt=1.0, theta=0.06, noise_std=0.015, seed_key="TestNPC", tick=t)
    assert e1.current_pad.pleasure == e2.current_pad.pleasure
    assert e1.current_pad.arousal == e2.current_pad.arousal
    assert e1.current_pad.dominance == e2.current_pad.dominance

    e_det = EmotionalState(baseline_pad=PADCoordinates(0.2, 0.4, 0.3), current_pad=PADCoordinates(0.95, 0.05, 0.95))
    for t in range(1, 80):
        e_det.step_ornstein_uhlenbeck(dt=1.0, theta=0.08, noise_std=0.0, seed_key="Det", tick=t)
    assert abs(e_det.current_pad.pleasure - 0.2) < 0.01
    assert abs(e_det.current_pad.arousal - 0.4) < 0.01
    assert abs(e_det.current_pad.dominance - 0.3) < 0.01


def test_seek_shelter_uses_local_indoor_refuge_and_nocturnal_organic_traffic():
    ws = WorldServer(enable_local_llm=False)
    CognitiveSeedingEngine.apply_salon_de_las_rosas_seeding(ws)
    margot = ws.get_or_create_full_agent("Madame Margot")
    valid_locs = set(ws.locations.keys())

    # 1. En turno nocturno bajo tormenta, Margot se resguarda en su propio Salón (`casa_meretrices`), no sale a `taberna_el_roble`
    margot.drives.energy = 0.85
    ws.npcs["Madame Margot"]["current_location"] = "casa_meretrices"
    dec_night_storm = UtilityGOAPPlanner.choose_action(
        npc_dict=ws.npcs["Madame Margot"],
        hour=20,
        biome_weather_id="tormenta",
        leisure_spot_id="taberna_el_roble",
        refuge_spot_id="taberna_el_roble",
        valid_location_ids=valid_locs,
        agent_obj=margot,
        locations_map=ws.locations,
        current_day=5,
    )
    assert dec_night_storm.selected_goal == "SEEK_SHELTER"
    assert dec_night_storm.target_location_id == "casa_meretrices"

    # 2. En ventana diurna de descanso bajo tormenta, se resguarda en `habitaciones_meretrices`
    dec_day_storm = UtilityGOAPPlanner.choose_action(
        npc_dict=ws.npcs["Madame Margot"],
        hour=10,
        biome_weather_id="tormenta",
        leisure_spot_id="taberna_el_roble",
        refuge_spot_id="taberna_el_roble",
        valid_location_ids=valid_locs,
        agent_obj=margot,
        locations_map=ws.locations,
        current_day=5,
    )
    assert dec_day_storm.selected_goal == "SEEK_SHELTER"
    assert dec_day_storm.target_location_id == "habitaciones_meretrices"

    # 3. Un trabajador a la intemperie (sin techo local) sí busca el refugio del bioma (`taberna_el_roble`)
    outdoor_npc = {
        "name": "CanteroExterno",
        "role": "Cantero",
        "hobby": "Caminar",
        "residence_id": "cantera_frente",
        "workplace_id": "cantera_frente",
        "current_location": "cantera_frente",
        "shift_type": "diurnal",
        "age": 34,
        "pad": {"pleasure": 0.2, "arousal": 0.3, "dominance": 0.3},
    }
    dec_outdoor = UtilityGOAPPlanner.choose_action(
        npc_dict=outdoor_npc,
        hour=11,
        biome_weather_id="tormenta",
        leisure_spot_id="taberna_el_roble",
        refuge_spot_id="taberna_el_roble",
        valid_location_ids=valid_locs,
        locations_map=ws.locations,
        current_day=5,
    )
    assert dec_outdoor.selected_goal == "SEEK_SHELTER"
    assert dec_outdoor.target_location_id == "taberna_el_roble"

    # 4. Aficiones musicales/naipes de noche abren tráfico orgánico hacia `casa_meretrices` para adultos (y 0 para menores)
    night_destinations = [
        UtilityGOAPPlanner.resolve_hobby_location(
            "Tocar el laúd y jugar a los naipes",
            valid_locs,
            "taberna_el_roble",
            "casa_miller",
            hour=21,
            npc_name=f"Vecino_{i}",
            day=d,
            age=28,
        )
        for i in range(25)
        for d in range(3)
    ]
    assert "casa_meretrices" in night_destinations
    assert "taberna_el_roble" in night_destinations

    minor_destinations = [
        UtilityGOAPPlanner.resolve_hobby_location(
            "Tocar el laúd y jugar a los naipes",
            valid_locs,
            "taberna_el_roble",
            "casa_miller",
            hour=21,
            npc_name=f"Aprendiz_{i}",
            day=d,
            age=15,
        )
        for i in range(25)
        for d in range(3)
    ]
    assert "casa_meretrices" not in minor_destinations


def test_conversational_arbiter_vocative_priority_over_list_order():
    present_npcs = [
        {"name": "Rosalía", "role": "Dama de Naipes y Brindis"},
        {"name": "Madame Margot", "role": "Madame y Regente del Salón"},
        {"name": "Celina", "role": "Dama de Tertulia y Galantería"},
        {"name": "Viviana", "role": "Cantora y Dama del Laúd"},
        {"name": "Mirabel", "role": "Dama de Danza y Confidencias"},
    ]
    loc = {"id": "casa_meretrices", "name": "Casa de las Meretrices", "owner_npc": "Madame Margot"}

    # Caso exacto del Día 60: Rosalía precede a Viviana en present_npcs, pero el vocativo es Viviana
    res = ConversationalArbiter.arbitrate_turn_taking(
        present_npcs=present_npcs,
        message="Viviana, ¿podrías templar un acorde en modo menor mientras converso con Rosalía sobre los pagarés?",
        location=loc,
    )
    assert res["primary_speaker"]["name"] == "Viviana"
    assert res["locked_target"] == "Viviana"
    assert res["secondary_speaker"] is not None
    assert res["secondary_speaker"]["name"] == "Rosalía"

    # Saludo + vocativo con nombre compuesto ("Madame Margot") mencionando a Celina después
    res2 = ConversationalArbiter.arbitrate_turn_taking(
        present_npcs=present_npcs,
        message="Buenas noches, Madame Margot: quisiera comentarte lo que averiguó Celina en el puerto.",
        location=loc,
    )
    assert res2["primary_speaker"]["name"] == "Madame Margot"
    assert res2["secondary_speaker"] is not None
    assert res2["secondary_speaker"]["name"] == "Celina"

    # Vocativo único: no fuerza hablante secundario
    res3 = ConversationalArbiter.arbitrate_turn_taking(
        present_npcs=present_npcs,
        message="Viviana, ¿qué tal la velada esta noche?",
        location=loc,
    )
    assert res3["primary_speaker"]["name"] == "Viviana"
    assert res3["secondary_speaker"] is None


def test_secondary_diffused_skills_labeled_explicitly_in_briefing():
    ws = WorldServer(enable_local_llm=False)
    CognitiveSeedingEngine.apply_salon_de_las_rosas_seeding(ws)

    rosalia = ws.get_or_create_full_agent("Rosalía")
    viviana = ws.get_or_create_full_agent("Viviana")

    lute_clone = copy.deepcopy(viviana.memory.cortex.skill_library.get_skill("balada_laud_sincronia_acustica"))
    lute_clone.source_origin = "maestro:Viviana"
    lute_clone.mastery_level = 0.477
    rosalia.memory.cortex.skill_library.register_skill(lute_clone)

    briefing = rosalia.memory.cortex.assemble_context_briefing(
        query="¿Puedes tocar el laúd mientras repartes las cartas?",
        current_tick=5765,
    )
    assert "<procedural_skills>" in briefing
    assert "[OFICIO PROPIO]" in briefing
    assert "HABILIDAD SECUNDARIA · aprendida de Viviana; NO es tu oficio principal" in briefing
