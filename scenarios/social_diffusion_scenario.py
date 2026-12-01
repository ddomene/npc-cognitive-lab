"""
Escenario 2 (Aethelgard v40): Difusión Social de Conocimientos y Habilidades entre Vecinos.
Demuestra propagación de hechos bi-temporales y técnicas artesanales con procedencia social.
"""


def run_scenario(world_server, location_id: str = "taberna_el_roble"):
    print("\n=== ESCENARIO 2 (AETHELGARD v40): DIFUSIÓN SOCIAL INTER-NPC ===")
    loc = world_server.locations.get(location_id)
    if not loc:
        print(f"Error: sala '{location_id}' no encontrada.")
        return

    print(f"Sala: {loc.name} | Ocupantes actuales ({len(loc.occupants)}): {', '.join(loc.occupants) or 'Ninguno'}")
    if len(loc.occupants) < 2:
        print("Asegurando presencia de Valia y Tressa para la demostración de difusión...")
        for n in ("Valia", "Tressa"):
            if n not in loc.occupants:
                loc.occupants.append(n)

    events = world_server.diffuse_social_knowledge(location_id=location_id)
    if not events:
        print("-> No se produjo transmisión en esta tirada probabilística; repite el escenario o avanza ticks.")
    else:
        for ev in events:
            print(f"-> [{ev['knowledge_type']}] {ev['summary']} (Afinidad: {ev['affinity_score']:.2f})")
