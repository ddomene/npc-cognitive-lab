"""
Servicio de Hidratación de Agentes, Radiografía Cerebral, Seeding, Búsqueda RRF y Diario
(core/services/agent_brain_service.py).
"""
from dataclasses import asdict
from typing import Any, Dict, List, Optional

from core.cognitive_graphs import CognitiveGraphGenerator
from core.experiential_learning import ExperientialLearningEngine
from core.governance_engine import FACTIONS_CATALOG
from memory.cognitive_seeding import CognitiveSeedingEngine


def get_or_create_full_agent(ws, npc_name: str, active_agents: Optional[Dict[str, Any]] = None) -> Any:
    """
    Obtiene el agente DualSystemNPC desde la fuente única de verdad (ws.active_agents),
    o lo instancia con una CharacterSheet completa a partir del catálogo de 205 NPCs de Aethelgard.
    """
    registry = ws.active_agents if active_agents is None else active_agents
    target_match = None
    for n in ws.npcs:
        if n.lower() == npc_name.strip().lower():
            target_match = n
            break
    clean_name = target_match if target_match else npc_name.strip()
    if clean_name in registry:
        ws.active_agents[clean_name] = registry[clean_name]
        return registry[clean_name]
    if clean_name in ws.active_agents:
        registry[clean_name] = ws.active_agents[clean_name]
        return ws.active_agents[clean_name]

    npc_info = ws.npcs.get(clean_name)
    if not npc_info:
        return None

    from core.character_sheet import (
        CharacterSheet, FixedIdentity, ProceduralSkill, SocialDossier
    )
    from core.psyche import PsycheProfile, PhobiaTrigger
    from core.agent import DualSystemNPC
    from core.emotions import EmotionalState, PADCoordinates

    pad_data = npc_info.get("pad", {"pleasure": 0.2, "arousal": 0.3, "dominance": 0.3})
    role = npc_info.get("role", "Habitante")
    values = npc_info.get("values", ["Trabajo honesto", "Respeto comunitario"])
    hobby = npc_info.get("hobby", "Pasear al atardecer")
    work_loc = ws.locations.get(npc_info.get("workplace_id", ""))
    biome_id = work_loc.region if work_loc else "valle"

    # Respetar el anhelo existencial ÚNICO del catálogo de Aethelgard (sin sobrescribir con plantilla genérica)
    catalog_longing = str(npc_info.get("existential_longing") or "").strip()
    longing = catalog_longing or f"Ser reconocido como alguien justo y diestro en su oficio de {role}."
    from core.era_engine import era_terms
    world_label = era_terms(ws)["world_name"]
    dreams = [
        longing,
        f"Dedicar tiempo sereno a su afición personal: {hobby}",
        f"Honrar sus principios ({values[0]}) junto a los vecinos de {world_label}" if values else "Vivir en una comunidad justa y próspera",
    ]

    # Fobias y miedos racionales diferenciados según oficio y bioma (en vez de clonar la misma fobia a los 205 NPCs)
    role_low = role.lower()
    if any(k in role_low for k in ("posader", "taberner", "cociner", "panader", "horner", "carpint", "ebanist")):
        phobias = [
            PhobiaTrigger(
                name="Pánico a incendios en el obrador",
                keywords=["incendio", "fuego", "llamas", "ceniza"],
                reaction_narrative="se sobresalta mirando hacia la chimenea y busca agua o la salida con respiración agitada",
                intensity=0.72,
            )
        ]
        fears = [
            f"Que un incendio o una escasez súbita arruine su labor de {role}",
            "Perder la confianza de los clientes por mercancía adulterada",
        ]
    elif any(k in role_low for k in ("miner", "canter", "picapedr", "espele", "subterr")) or biome_id in ("cantera", "subterraneo"):
        phobias = [
            PhobiaTrigger(
                name="Claustrofobia por derrumbes subterráneos",
                keywords=["derrumbe", "encierro", "oscuridad", "claustrofobia"],
                reaction_narrative="se queda rígido mirando el techo y retrocede buscando cielo abierto",
                intensity=0.78,
            )
        ]
        fears = [
            "Quedar atrapado en una galería hundida sin relevo",
            "Siniestros por sobrecarga de extracción sin entibado",
        ]
    elif any(k in role_low for k in ("marin", "pescad", "barquer", "naveg", "farer", "puerto")) or biome_id in ("costa", "lago", "isla", "delta", "fiordos"):
        phobias = [
            PhobiaTrigger(
                name="Aversión a naufragios y galernas en niebla",
                keywords=["naufragio", "ahogamiento", "niebla", "tormenta"],
                reaction_narrative="aprieta los puños vigilando el oleaje y evita acercarse al borde del muelle",
                intensity=0.74,
            )
        ]
        fears = [
            "Perder la embarcación o la carga en una galerna inesperada",
            "Quedar aislado en la bruma lejos de la costa",
        ]
    elif any(k in role_low for k in ("curand", "botic", "sanad", "herbor", "alquim", "médic")) or biome_id in ("pantano", "selva"):
        phobias = [
            PhobiaTrigger(
                name="Terror a plagas y contaminación de remedios",
                keywords=["plaga", "veneno", "contagio", "podredumbre"],
                reaction_narrative="retrocede cubriéndose boca y nariz mientras inspecciona sus frascos con inquietud",
                intensity=0.68,
            )
        ]
        fears = [
            "No llegar a tiempo con un antídoto o infusión ante una fiebre grave",
            "Contaminación de las aguas o de las hierbas medicinales",
        ]
    elif any(k in role_low for k in ("tasador", "aduan", "banquer", "mercader", "comerc", "notari")):
        phobias = [
            PhobiaTrigger(
                name="Ansiedad aguda ante motines y saqueos",
                keywords=["saqueo", "motín", "incendio", "ruina"],
                reaction_narrative="palidece y protege instintivamente sus registros buscando a la guardia",
                intensity=0.70,
            )
        ]
        fears = [
            "Insolvencia repentina, falsificación de moneda o quiebra de rutas",
            "Perder los libros de cuentas o el crédito gremial",
        ]
    elif any(k in role_low for k in ("montañ", "cazad", "vigía", "explor", "astrón", "erudit", "cronist")) or biome_id in ("montana", "canon", "tundra"):
        phobias = [
            PhobiaTrigger(
                name="Vértigo ante abismos y tormentas de altura",
                keywords=["abismo", "alturas", "caida", "tormenta"],
                reaction_narrative="se aferra a un punto firme evitando mirar al vacío con pulso acelerado",
                intensity=0.66,
            )
        ]
        fears = [
            "Quedar atrapado en un paso cerrado por ventisca o desprendimiento",
            "Perder los cuadernos de campo o la memoria de lo documentado",
        ]
    else:
        phobias = [
            PhobiaTrigger(
                name="Sobresalto ante tormentas violentas y fuego",
                keywords=["tormenta", "incendio", "derrumbe"],
                reaction_narrative="busca resguardo bajo techo firme con expresión tensa",
                intensity=0.62,
            )
        ]
        fears = [
            f"Pérdida de sustento o herramientas esenciales para {role}",
            "Conflictos violentos o abusos de autoridad en la comarca",
        ]

    passions = [hobby, values[0] if values else "Trato honesto", f"Excelencia en {role}"]
    aversions = ["Engaños comerciales", "Usura", "Deslealtad"]

    psyche = PsycheProfile(
        dreams_and_hopes=dreams,
        existential_longing=longing,
        rational_fears=fears,
        irrational_phobias=phobias,
        passions=passions,
        aversiones=aversions
    )

    identity = FixedIdentity(
        name=clean_name,
        age=npc_info.get("age", 35),
        gender=npc_info.get("gender", "Femenino" if clean_name in ["Valia", "Elena", "Marta", "Sira", "Fiona", "Maeve", "Elowen", "Lyra", "Tressa", "Nessa", "Mira"] else "Masculino"),
        cognitive_style=npc_info.get("dialogue_tone", "Cotidiano y sobrio"),
        core_values=values
    )

    init_pad = PADCoordinates(
        pleasure=pad_data.get("pleasure", 0.2),
        arousal=pad_data.get("arousal", 0.3),
        dominance=pad_data.get("dominance", 0.3)
    )
    sheet = CharacterSheet(
        fixed_identity=identity,
        initial_role=role,
        psyche=psyche,
        initial_pad=init_pad
    )
    sheet.emotions.current_pad = PADCoordinates(
        pleasure=pad_data.get("pleasure", 0.2),
        arousal=pad_data.get("arousal", 0.3),
        dominance=pad_data.get("dominance", 0.3)
    )

    # Habilidad inicial de oficio
    sheet.add_skill(ProceduralSkill(
        name=f"Maestría en {role}",
        description=f"Protocolo de ejecución práctica de las tareas de {role}.",
        steps=["Preparar herramientas del oficio", "Evaluar calidad de materias primas", "Ejecutar la labor con esmero artesanal", "Inspeccionar el resultado final"],
        prerequisites=[f"Taller en {npc_info.get('workplace_id', 'valle')}"],
        mastery_narrative=f"Experiencia práctica acumulada en {world_label}."
    ))

    # Conocimiento de partida en el Grafo Epistémico
    sheet.knowledge.add_knowledge(
        topic=role.lower(),
        insight=f"En el oficio de {role}, el secreto reside en: {values[0] if values else 'la constancia'}.",
        provenance_type="empirical",
        source_details={"origen": f"Práctica cotidiana en {world_label}"},
        confidence=0.92,
        tags=[role.lower(), "oficio", clean_name.lower()]
    )

    # Asignar facción/gremio oficial en SocialInstitutionsManager (Fase 6)
    faction_id = ws.governance.get_faction(clean_name, role, biome_id)
    if faction_id not in sheet.institutions.factions:
        sheet.institutions.factions.append(faction_id)

    # Crear agente cognitivo dual y registrarlo en el registro único
    new_agent = DualSystemNPC(character_sheet=sheet, name=clean_name, role=role, world_name=world_label)
    # Acreditar herencia monetaria acumulada mientras el NPC no estaba hidratado (PFC §12.2, §15.3)
    pending_inh = float(npc_info.pop("pending_inheritance_silver", 0.0) or 0.0)
    if pending_inh > 0.0:
        new_agent.sheet.inventory.silver_coins = round(new_agent.sheet.inventory.silver_coins + pending_inh, 2)
    # Sincronizar árbol genealógico real y estado civil en el Córtex (Fase 7)
    ws.kinship.sync_kinship_to_cortex(new_agent, ws.npcs, tick=ws.chronos.tick)
    ws.active_agents[clean_name] = new_agent
    registry[clean_name] = new_agent

    # Sincronizar tecnologías emergentes inventadas/adoptadas en modo comprimido hacia el Córtex (v2 Bloque 6)
    sci = getattr(ws, "science", None)
    if sci is not None and getattr(new_agent.memory, "cortex", None):
        for tid, tech in sci.technologies.items():
            if tech.maturity in ("validated", "reproducible", "industrializable", "diffused") and (
                tech.inventor_npc == clean_name or clean_name in tech.adopters
            ):
                sid = f"skill_{tid}"
                if sid not in new_agent.memory.cortex.skill_library.skills:
                    sci._deploy_technology_to_npc_and_market(ws, clean_name, tech, tick=ws.chronos.tick)
                new_agent.memory.cortex.record_memory(
                    modality="FACT",
                    content=(
                        f"{'Inventé' if tech.inventor_npc == clean_name else 'Adopté'} la tecnología "
                        f"'{tech.name}' (v{tech.version}, estado {tech.maturity}) para producir "
                        f"{tech.outputs.get('product_name', tech.name)}."
                    ),
                    tick=tech.created_tick,
                    importance=0.80,
                    valence=0.25,
                    provenance="experiment" if tech.inventor_npc == clean_name else "mentorship",
                    source_agent=tech.inventor_npc,
                    metadata={"tech_id": tid, "version": tech.version},
                    lazy_embed=True,
                )
    return new_agent


def get_npc_full_brain(ws, npc_name: str, active_agents: Optional[Dict[str, Any]] = None, current_tick: Optional[int] = None) -> Optional[Dict[str, Any]]:
    """
    Construye la radiografía cognitiva completa y multidimensional de cualquier NPC
    para inspeccionar su psique, afecto PAD, pulsiones, grafo de memoria, ToM y evolución.
    """
    tick_val = ws.chronos.tick if current_tick is None else current_tick
    agent = ws.get_or_create_full_agent(npc_name, active_agents)
    if not agent:
        return None

    from core.memory_profiler import MemoryProfiler, MemoryEvolutionTracker
    from dataclasses import asdict

    telem = MemoryProfiler.profile_agent(agent, current_tick=tick_val)
    history = MemoryEvolutionTracker.get_history(agent.name)

    npc_info = ws.npcs.get(agent.name, {})

    # Extraer modelos ToM
    tom_models = []
    if hasattr(agent.sheet, 'tom') and agent.sheet.tom:
        for target, model in agent.sheet.tom.mental_models.items():
            tom_models.append({
                "target_name": model.target_name,
                "inferred_role_intent": model.inferred_role_intent,
                "suspicion_level": round(model.suspicion_level, 2),
                "second_order_beliefs": model.second_order_beliefs,
                "deceptions_detected_count": len(model.detected_deceptions)
            })

    # Extraer conocimientos epistémicos
    knowledge_list = []
    if hasattr(agent.sheet, 'knowledge') and agent.sheet.knowledge:
        for k in agent.sheet.knowledge.nodes.values():
            knowledge_list.append({
                "id": k.id,
                "topic": k.topic,
                "insight": k.insight,
                "provenance": k.provenance_type,
                "confidence": round(k.confidence, 2)
            })

    # Extraer habilidades
    skills_list = []
    if hasattr(agent.sheet, 'skills'):
        for s in agent.sheet.skills.values():
            skills_list.append({
                "name": s.name,
                "description": s.description,
                "steps": s.steps,
                "mastery": s.mastery_narrative
            })

    # Extraer contratos e instituciones
    contracts_list = []
    if hasattr(agent.sheet, 'institutions') and agent.sheet.institutions:
        for c in agent.sheet.institutions.active_contracts:
            contracts_list.append({
                "id": c.id,
                "with": c.counterparty_name,
                "terms": c.description_terms,
                "status": c.status,
                "deadline_tick": c.deadline_tick
            })
    # Generar grafos epistémico, episódico, evolución y arquitectura desde la memoria REAL del agente
    ep_graph = CognitiveGraphGenerator.build_epistemic_graph(npc_info, agent=agent)
    xp_graph = CognitiveGraphGenerator.build_episodic_experience_graph(npc_info, current_tick=tick_val, agent=agent)
    evo_traj = CognitiveGraphGenerator.build_evolution_trajectory(npc_info, current_tick=tick_val, history=history, agent=agent)
    cog_arch = CognitiveGraphGenerator.build_cognitive_architecture_matrix(npc_info, telemetry=telem)

    # Incluir habilidades ejecutables de SkillLibrary junto a las de oficio
    cortex_obj = getattr(agent.memory, "cortex", None)
    if cortex_obj and getattr(cortex_obj, "skill_library", None):
        for esk in cortex_obj.skill_library.skills.values():
            skills_list.append({
                "name": esk.name,
                "description": esk.description,
                "steps": [st.narrative_detail or f"{st.action} ({st.target})" for st in esk.steps],
                "mastery": f"{int(esk.mastery_level * 100)}% ({esk.times_practiced} prácticas | {esk.source_origin})"
            })

    fid = ws.governance.get_faction(agent.name, agent.role)
    f_catalog = getattr(ws.governance, "factions_catalog", None) or FACTIONS_CATALOG
    f_entry = f_catalog.get(fid) or FACTIONS_CATALOG.get(fid) or {}
    faction_name = f_entry.get("name", fid.replace("_", " ").title())

    return {
        "name": agent.name,
        "family": npc_info.get("family", "Gremio Libre"),
        "faction_id": fid,
        "faction_name": faction_name,
        "role": agent.role,
        "age": agent.sheet.identity.age,
        "gender": agent.sheet.identity.gender,
        "cognitive_style": agent.sheet.identity.cognitive_style,
        "core_values": agent.sheet.identity.core_values,
        "residence_id": npc_info.get("residence_id", ""),
        "workplace_id": npc_info.get("workplace_id", ""),
        "hobby": npc_info.get("hobby", ""),
        "dialogue_tone": npc_info.get("dialogue_tone", ""),
        "autonomy_unlocked": agent.autonomy_unlocked,
        "current_goal": agent.current_goal,
        "pad": {
            "pleasure": round(agent.sheet.emotions.current_pad.pleasure, 2),
            "arousal": round(agent.sheet.emotions.current_pad.arousal, 2),
            "dominance": round(agent.sheet.emotions.current_pad.dominance, 2),
            "active_emotion_label": agent.sheet.emotions.active_emotion_label
        },
        "homeostasis_drives": agent.drives.to_dict(),
        "daily_diary": cortex_obj.get_daily_diary(current_tick=tick_val, window_ticks=96) if cortex_obj else [],
        "experiential_lessons": ExperientialLearningEngine.get_active_lessons(cortex_obj, limit=10) if cortex_obj else [],
        "amem_links_total": sum(len(m.metadata.get("linked_memory_ids", [])) for m in cortex_obj.items.values() if m.is_active) if cortex_obj else 0,
        "psyche": {
            "dreams_and_hopes": agent.sheet.psyche.dreams_and_hopes,
            "existential_longing": agent.sheet.psyche.existential_longing,
            "rational_fears": agent.sheet.psyche.rational_fears,
            "irrational_phobias": [
                {"name": p.name, "triggers": p.keywords, "intensity": round(p.intensity, 2)}
                for p in agent.sheet.psyche.irrational_phobias
            ],
            "passions": agent.sheet.psyche.passions,
            "aversiones": agent.sheet.psyche.aversiones
        },
        "knowledge_nodes": knowledge_list,
        "skills": skills_list,
        "tom_models": tom_models,
        "contracts": contracts_list,
        "memory_telemetry": asdict(telem),
        "evolution_snapshots": [asdict(s) for s in history[-10:]],
        "epistemic_graph": ep_graph,
        "episodic_experience_graph": xp_graph,
        "evolution_trajectory": evo_traj,
        "cognitive_architecture": cog_arch,
        "core_memory_blocks": getattr(agent.memory, "cortex", None).core_memory.to_dict() if getattr(agent.memory, "cortex", None) else {},
        "bi_temporal_facts": getattr(agent.memory, "cortex", None).bi_temporal.to_dict() if getattr(agent.memory, "cortex", None) else {},
        "entity_relations": [asdict(r) for r in getattr(agent.memory, "cortex", None).relations] if getattr(agent.memory, "cortex", None) else [],
        "vanguard_diagnostics": getattr(agent.memory, "cortex", None).to_diagnostics_dict() if getattr(agent.memory, "cortex", None) else {},
        "kinship_tree": ws.kinship.get_family_tree_summary(agent.name, ws.npcs),
        "social_bonds": ws.social_bonds.get_bonds_for_npc(agent.name, limit=12),
    }


def inject_npc_cognitive_memory(ws, npc_name: str, preset_id: Optional[str] = None,
                                custom_data: Optional[Dict[str, Any]] = None,
                                active_agents: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Ejecuta el sembrado cognitivo (Cognitive Seeding / Memory Injection) en un NPC.
    Aplica un arquetipo preconfigurado o un paquete libre de recuerdos, reflexiones y hechos.
    """
    target_match = None
    for n in ws.npcs:
        if n.lower() == npc_name.strip().lower():
            target_match = n
            break
    clean_name = target_match if target_match else npc_name.strip()

    agent = ws.get_or_create_full_agent(clean_name, active_agents)
    if not agent:
        raise ValueError(f"No se pudo inicializar el agente cognitivo '{npc_name}'.")

    npc_dict = ws.npcs.get(clean_name)
    if not npc_dict:
        raise ValueError(f"NPC '{npc_name}' no existe en el catálogo del mundo.")

    current_tick = ws.chronos.tick

    if preset_id:
        res = CognitiveSeedingEngine.apply_preset_to_agent(
            agent_name=clean_name,
            agent_obj=agent,
            npc_dict=npc_dict,
            preset_id=preset_id,
            current_tick=current_tick
        )
    elif custom_data:
        res = CognitiveSeedingEngine.apply_custom_injection(
            agent_name=clean_name,
            agent_obj=agent,
            npc_dict=npc_dict,
            custom_data=custom_data,
            current_tick=current_tick
        )
    else:
        raise ValueError("Debes especificar un 'preset_id' o 'custom_data' para inyectar memoria.")

    # Registrar snapshot en el tracker de evolución de memoria
    from core.memory_profiler import MemoryProfiler
    telem = MemoryProfiler.profile_agent(agent, current_tick=current_tick)

    res["telemetry"] = asdict(telem)
    return res


def search_npc_memory(ws, npc_name: str, query: str, top_k: int = 5,
                      modal_filter: Optional[List[str]] = None) -> Dict[str, Any]:
    """Ejecuta búsqueda híbrida 5-canales RRF (Vector + BM25 + Grafo + Recencia + PAD) sobre un NPC."""
    agent = ws.get_or_create_full_agent(npc_name)
    if not agent or not getattr(agent.memory, "cortex", None):
        return {"error": f"NPC '{npc_name}' no encontrado."}
    cortex = agent.memory.cortex
    detailed = cortex.retrieve_hybrid_detailed(
        query=query,
        current_tick=ws.chronos.tick,
        current_valence=agent.sheet.emotions.current_pad.pleasure,
        modal_filter=modal_filter,
        top_k=top_k,
    )
    return {
        "npc": agent.name,
        "query": query,
        "tick": ws.chronos.tick,
        "embedding_backend": cortex.embedding_engine.active_backend,
        "results": [
            {
                "id": r["item"].id,
                "modality": r["item"].modality,
                "content": r["item"].content,
                "tick": r["item"].tick,
                "rrf_score": r["rrf_score"],
                "channels": r["channels"],
            }
            for r in detailed
        ],
    }


def get_npc_daily_diary(ws, npc_name: str, window_ticks: int = 96) -> Dict[str, Any]:
    """Devuelve el diario episódico de la jornada actual, lecciones ExpeL, pulsiones D2A y enlaces A-MEM."""
    agent = ws.get_or_create_full_agent(npc_name)
    if not agent or not getattr(agent.memory, "cortex", None):
        return {"error": f"NPC '{npc_name}' no encontrado."}
    cortex = agent.memory.cortex
    cur_tick = ws.chronos.tick
    diary = cortex.get_daily_diary(current_tick=cur_tick, window_ticks=window_ticks)
    lessons = ExperientialLearningEngine.get_active_lessons(cortex, limit=10)
    amem_links = sum(len(m.metadata.get("linked_memory_ids", [])) for m in cortex.items.values() if m.is_active)
    books_read = [
        {"title": d.get("title", ""), "author": d.get("author", ""), "category": d.get("category", "")}
        for d in getattr(cortex, "archival_documents", {}).values()
    ]
    return {
        "npc": agent.name,
        "role": agent.role,
        "tick": cur_tick,
        "time_str": ws.chronos.formatted_time,
        "embedding_backend": cortex.embedding_engine.active_backend,
        "d2a_drives": agent.drives.to_dict(),
        "dreams_and_hopes": agent.sheet.psyche.dreams_and_hopes,
        "hobby": ws.npcs.get(agent.name, {}).get("hobby", ""),
        "daily_diary": diary,
        "diary_count": len(diary),
        "experiential_lessons": lessons,
        "lessons_count": len(lessons),
        "amem_links_total": amem_links,
        "books_read": books_read,
    }
