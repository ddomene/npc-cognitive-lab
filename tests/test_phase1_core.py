"""
Suite de tests Fase 1 — Motor Cognitivo, Memoria, Simulación y Limpieza Free City.
"""
import os
import re
import pytest

from core.agent import DualSystemNPC
from core.character_sheet import CharacterSheet, FixedIdentity, SocialDossier
from core.decision_gating import FastDecisionGate
from core.emergent_economy import EmergentEconomyEngine
from core.memory_profiler import MemoryProfiler, PopulationMemoryAudit
from core.resource_market import CityResourceMarket
from core.spatial_affordances import PhysicalItem
from core.world_server import WorldServer
from memory.knowledge_ingestion import KnowledgeIngestionEngine
from memory.skill_library import ExecutableSkill, SkillStep
from memory.social_diffusion import SocialKnowledgeDiffusionEngine


def test_world_catalog_integrity():
    ws = WorldServer(enable_local_llm=False)
    assert len(ws.npcs) == 205
    assert len(ws.locations) == 162
    assert len(ws.buildable_plots) == 100
    for npc in ws.npcs.values():
        assert npc["residence_id"] in ws.locations
        assert npc["workplace_id"] in ws.locations


def test_single_source_of_truth_seeding_to_chat():
    ws = WorldServer(enable_local_llm=False)
    res = ws.inject_npc_cognitive_memory("Valia", preset_id="awakened_existential")
    assert res["success"] is True
    assert ws.active_agents["Valia"].autonomy_unlocked is True

    # El chat directo debe leer el mismo agente persistente (sin amnesia) y responder desde memoria bi-temporal
    reply = ws.whisper_direct_npc_chat("Valia", "Aventurero", "¿Qué sabes de El Valle de Aethelgard?")
    assert "decision_gate" in reply["engine_used"]
    assert "reloj circadiano" in reply["speech"]

    # Y debe haber registrado el susurro en el córtex del agente persistente
    dialogues = [m for m in ws.active_agents["Valia"].memory.cortex.items.values() if m.modality == "DIALOGUE"]
    assert len(dialogues) == 1


def test_knowledge_ingestion_no_self_invalidation_and_skill_gating():
    ws = WorldServer(enable_local_llm=False)
    tressa = ws.get_or_create_full_agent("Tressa")
    tressa_workplace = ws.npcs["Tressa"]["workplace_id"]

    book = (
        "El enebro silvestre sirve para aromatizar carnes de caza.\n"
        "La carne de ciervo casa a la perfección con bayas de enebro.\n\n"
        "Receta: Estofado de Ciervo al Enebro\n"
        "Usar caldero de hierro y cuchillo ancho. Ingredientes: carne de ciervo, bayas de enebro, cebolla, vino.\n"
        "1. Trocear la carne de ciervo.\n"
        "2. Sofreír cebolla.\n"
        "3. Cocer a fuego lento.\n"
        "4. Emplatar caliente.\n"
    )
    ing = KnowledgeIngestionEngine.ingest_book_or_document(
        cortex=tressa.memory.cortex,
        book_title="Compendio del Valle",
        author="Maestro Gaston",
        raw_text=book,
        category="cocina",
        current_tick=5,
    )
    assert ing.semantic_facts_count == 1
    assert len(ing.skills_acquired) == 1

    # Verificar que el hecho NO fue autoinvalidado ni duplicado
    enebro_facts = [
        f for f in tressa.memory.cortex.bi_temporal.facts.values()
        if "enebro" in f.subject.lower()
    ]
    assert len(enebro_facts) == 1
    assert enebro_facts[0].is_current is True
    assert enebro_facts[0].object_value == "aromatizar carnes de caza"

    # Fuera de su cocina (p. ej. en la plaza) debe reportar fallo causal de precondiciones
    ws.npcs["Tressa"]["current_location"] = "plaza_valle"
    fail_res = ws.whisper_direct_npc_chat("Tressa", "Aventurero", "Prepárame un estofado de ciervo al enebro")
    assert "falta:" in fail_res["speech"].lower()

    # En su puesto de trabajo debe ejecutar procedimentalmente la receta
    ws.npcs["Tressa"]["current_location"] = tressa_workplace
    order_res = ws.whisper_direct_npc_chat("Tressa", "Aventurero", "Prepárame un estofado de ciervo al enebro")
    assert "decision_gate (execute_procedural_skill)" == order_res["engine_used"]
    assert "Monedas de Plata" in order_res["speech"]


def test_autonomous_simulation_full_24h_cycle_no_crash():
    ws = WorldServer(enable_local_llm=False)
    valia = ws.get_or_create_full_agent("Valia")
    valia.memory.cortex.record_event("Evento menor rutinario", tick=1, importance=0.15)

    # Avanzar 96 ticks (24h completas, incluyendo 13:00-15:00 y 19:00-22:00 donde antes crasheaba LEISURE_SPOTS)
    res = ws.advance_simulation(96)
    assert res["current_tick"] == 96
    assert res["ticks_advanced"] == 96


def test_social_diffusion_clones_skills_independently():
    ws = WorldServer(enable_local_llm=False)
    master = ws.get_or_create_full_agent("Tressa")
    apprentice = ws.get_or_create_full_agent("Nessa")

    skill = ExecutableSkill(
        skill_id="skill_caldo_montana",
        name="Caldo de Montaña",
        category="cocina",
        description="Caldo caliente reconstituyente.",
        source_origin="libro:Recetario",
        steps=[SkillStep(1, "hervir", "caldero_hierro", 5, "Hervir ingredientes.")],
        mastery_level=0.80,
        times_practiced=10,
    )
    master.memory.cortex.skill_library.register_skill(skill)

    events = SocialKnowledgeDiffusionEngine.diffuse_knowledge_in_location(
        location_id="taberna_el_roble",
        present_agents=[master, apprentice],
        current_tick=10,
        diffusion_probability=1.0,
    )
    assert len(events) == 1
    assert events[0].knowledge_type == "SKILL"

    learned = apprentice.memory.cortex.skill_library.get_skill("skill_caldo_montana")
    assert learned is not None
    assert learned is not skill
    assert learned.times_practiced == 0
    assert learned.mastery_level < skill.mastery_level

    # Practicar en el aprendiz no debe mutar al maestro
    learned.execute_procedural_task("Nessa")
    assert learned.times_practiced == 1
    assert skill.times_practiced == 10


def test_core_bug_regressions():
    # 1. social_dossiers sembrados en cortex.relations al inicializar DualSystemNPC
    sheet = CharacterSheet(
        fixed_identity=FixedIdentity(name="Aldo", age=40, gender="Masculino", cognitive_style="Prudente", core_values=["Lealtad"]),
        initial_role="Herrero",
    )
    sheet.add_social_relationship(
        SocialDossier(target_name="Bruno", relationship="Vecino aliado", sentiment="Confianza", epistemic_trust=0.9)
    )
    ag = DualSystemNPC(character_sheet=sheet)
    assert any(r.target_entity == "bruno" and r.relation_type == "ALLIED_WITH" for r in ag.memory.cortex.relations)

    # 2. Inventory.remove_item desequipa el objeto sin dejar referencias fantasma
    hammer = PhysicalItem(id="martillo_hierro", name="Martillo", display_name="Martillo de Forja", weight_kg=2.0, affordances=["blandir"])
    ag.sheet.inventory.add_item(hammer)
    ag.sheet.inventory.equip_item("martillo_hierro", slot="manos")
    assert "manos" in ag.sheet.inventory.equipped
    ag.sheet.inventory.remove_item("martillo_hierro")
    assert "manos" not in ag.sheet.inventory.equipped

    # 3. tick_time usa tick absoluto y expira contratos correctamente
    c = ag.sheet.institutions.create_contract("Julian", "Entrega de herraduras", "15 MP", current_tick=0, duration_ticks=5)
    for _ in range(6):
        ag.tick_time(1)
    assert c.status == "breached"

    # 4. EmergentEconomyEngine usa PhysicalItem y silver_coins sin crashear
    ws = WorldServer(enable_local_llm=False)
    bruno = ws.get_or_create_full_agent("Bruno")
    bruno.sheet.inventory.silver_coins = 200.0
    market = CityResourceMarket()
    market.commodities["harina"].total_stock = 8.0
    eco_actions = EmergentEconomyEngine.execute_npc_market_decision(bruno, market)
    assert any(a["action"] == "purchase_success" for a in eco_actions)

    # 5. FastDecisionGate da respuesta acorde al rol (sin abanico de salón en un herrero)
    decision = FastDecisionGate.evaluate_request(
        npc_profile={"name": "Aldo", "role": "Herrero Forjador de Herramientas"},
        user_message="¿cuanto cobras? ven a mi cama",
        location_context={"name": "Forja", "id": "forja", "tick": 1},
        cortex=ag.memory.cortex,
        agent_obj=ag,
    )
    assert decision.verdict == "BLOCK_ETHICAL_VIOLATION"
    assert "abanico" not in (decision.stage_direction or "").lower()


def test_brain_inspector_uses_real_cortex_data():
    ws = WorldServer(enable_local_llm=False)
    before = ws.get_npc_full_brain("Bruno")
    assert before["epistemic_graph"]["data_source"] == "real_cognitive_cortex"
    assert before["episodic_experience_graph"]["data_source"] == "real_cognitive_cortex"
    assert before["cognitive_architecture"]["data_source"] == "real_memory_profiler"

    nodes_before = before["epistemic_graph"]["total_nodes"]
    exp_before = before["episodic_experience_graph"]["total_experiences"]
    bytes_before = before["cognitive_architecture"]["total_bytes"]

    ws.inject_npc_cognitive_memory("Bruno", preset_id="master_artisan_polymath")
    after = ws.get_npc_full_brain("Bruno")

    assert after["epistemic_graph"]["total_nodes"] > nodes_before
    assert after["episodic_experience_graph"]["total_experiences"] > exp_before
    assert after["cognitive_architecture"]["total_bytes"] > bytes_before

    # PopulationMemoryAudit serializable
    audit = PopulationMemoryAudit.audit_population(ws.active_agents, current_tick=ws.chronos.tick)
    assert audit["population_count"] >= 1
    assert isinstance(audit["agents"]["Bruno"], dict)


def test_zero_free_city_legacy_remaining():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    assert not os.path.exists(os.path.join(root, "core", "archetypes.py"))
    assert not os.path.exists(os.path.join(root, "scenarios", "bank_routine.py"))

    forbidden = re.compile(r"free\s*city|free\s*guy|freebucks|free_bucks|\bBuddy\b", re.I)
    offenders = []
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in ("__pycache__", ".git", "tests", "data")]
        for f in fn:
            if f.endswith((".py", ".html", ".md")):
                p = os.path.join(dp, f)
                txt = open(p, encoding="utf-8", errors="replace").read()
                if forbidden.search(txt):
                    offenders.append(os.path.relpath(p, root))
    assert offenders == [], f"Referencias legacy encontradas en: {offenders}"
