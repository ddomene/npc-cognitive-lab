"""
Escenario 3 (Aethelgard v40): Despertar de Agencia, Sembrado Cognitivo y Sueño Sináptico.
Demuestra inyección cognitiva acelerada, cambio de estado PAD, autonomía y consolidación nocturna.
"""


def run_scenario(world_server, npc_name: str = "Valia"):
    print("\n=== ESCENARIO 3 (AETHELGARD v40): DESPERTAR DE AGENCIA Y SUEÑO SINÁPTICO ===")
    res = world_server.inject_npc_cognitive_memory(npc_name=npc_name, preset_id="awakened_existential")
    print(f"-> {res['status_message']}")
    print(f"-> Autonomía desbloqueada: {res['autonomy_unlocked']} | Nuevo PAD: {res['new_pad']}")

    agent = world_server.get_or_create_full_agent(npc_name)
    sleep_res = agent.sleep_cycle(current_tick=world_server.chronos.tick)
    print(
        f"-> Ciclo de sueño sináptico: {sleep_res['status']} | "
        f"Podados: {sleep_res.get('pruned_count', 0)} | "
        f"Reflexiones: {len(sleep_res.get('synthesized_narratives', []))} | "
        f"Hechos bi-temporales activos: {sleep_res.get('active_bitemporal_facts', 0)}"
    )
