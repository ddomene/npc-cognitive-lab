"""
Escenario: Transmisión de rumores e influencia de otros agentes.
Prueba la ponderación de procedencia (confianza reducida).
"""
def run_scenario(agent):
    print("\n=== ESCENARIO 2: TRANSMISIÓN SOCIAL DE RUMORES ===")
    res = agent.perceive(
        event_text="Buddy susurra: 'He oído que fuera de la ciudad no hay nada, el mundo se acaba ahí.'",
        valence=-0.4,
        importance=0.7,
        provenance='social_transmission',
        source='Buddy'
    )
    mem = res["stored_memory"]
    print(f"Recuerdo almacenado: ID={mem.id} | Procedencia={mem.provenance_type} | Confianza={mem.confidence}")
    print(f"-> Reacción inmediata: {res['reaction']['action']}")
