"""
Escenario 1 (Aethelgard v40): Ingestión de Conocimiento y Ejecución Procedimental en Taberna El Roble.
Demuestra: lectura de tratado culinario -> hechos bi-temporales -> SkillLibrary -> FastDecisionGate (0 tokens).
"""
from memory.knowledge_ingestion import KnowledgeIngestionEngine


def run_scenario(world_server, npc_name: str = "Tressa"):
    print("\n=== ESCENARIO 1 (AETHELGARD v40): TRATADO CULINARIO Y DECISION GATING ===")
    agent = world_server.get_or_create_full_agent(npc_name)
    if not agent:
        print(f"Error: NPC '{npc_name}' no encontrado en Aethelgard.")
        return

    # Situar a la cocinera en su puesto de trabajo para verificar la ejecución procedimental
    if npc_name in world_server.npcs:
        world_server.npcs[npc_name]["current_location"] = world_server.npcs[npc_name].get("workplace_id", "taberna_el_roble")

    book_text = (
        "El enebro silvestre sirve para aromatizar carnes de caza y equilibrar caldos montañeses.\n"
        "La carne de ciervo casa a la perfección con bayas de enebro.\n\n"
        "Receta: Estofado de Ciervo al Enebro\n"
        "Usar caldero de hierro y cuchillo ancho. Ingredientes: carne de ciervo, bayas de enebro, cebolla y vino.\n"
        "1. Trocear la carne de ciervo en dados regulares.\n"
        "2. Sofreír cebolla picada y sellar la carne en el caldero.\n"
        "3. Cocer a fuego lento con vino y bayas de enebro machacadas.\n"
        "4. Emplatar bien caliente en cuenco de barro.\n"
    )
    ing = KnowledgeIngestionEngine.ingest_book_or_document(
        cortex=agent.memory.cortex,
        book_title="Compendio Culinario del Valle",
        author="Maestro Gaston de Sylvia",
        raw_text=book_text,
        category="cocina",
        current_tick=world_server.chronos.tick
    )
    print(f"-> Ingestión completada: {ing.summary}")

    res_fact = world_server.whisper_direct_npc_chat(npc_name, "Aventurero", "¿Para qué sirve el enebro silvestre?")
    print(f"-> Consulta fáctica [{res_fact.get('engine_used')}]: {res_fact.get('stage_direction')} \"{res_fact.get('speech')}\"")

    res_skill = world_server.whisper_direct_npc_chat(npc_name, "Aventurero", "Prepárame un estofado de ciervo al enebro")
    print(f"-> Ejecución procedimental [{res_skill.get('engine_used')}]: {res_skill.get('stage_direction')} \"{res_skill.get('speech')}\"")
