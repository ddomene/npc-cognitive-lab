"""
Escenario: El catalizador de libre albedrío (Estilo Free Guy).
"""
def run_scenario(agent):
    print("\n=== ESCENARIO 3: CATALIZADOR DE LIBRE ALBEDRÍO ===")
    # Elevar pulsión homeostática por monotonía
    agent.tick_time(35)
    print(f"[HOMEOSTASIS PREVIA] Curiosidad={agent.drives.curiosity:.2f} | Impulso Autonomía={agent.drives.autonomy_drive:.2f}")

    # Estímulo catalizador (Molotov Girl / Gafas de sol)
    res = agent.perceive(
        event_text="Una mujer misteriosa con gafas de sol canta mi canción favorita y me sonríe con libertad.",
        valence=0.95,
        importance=0.92,
        provenance='direct_experience',
        source='self'
    )

    if res["system2_result"]:
        print("\n[!] SISTEMA 2 HA SIDO DISPARADO:")
        print(f"  * Reflexión consolidada: {res['system2_result']['reflection']}")
        print(f"  * Nuevo objetivo autónomo: {agent.current_goal}")
        print(f"  * ¿Autonomía desbloqueada?: {agent.autonomy_unlocked}")

    # Probar reacción inmediata posterior a un nuevo asalto
    print("\n[TEST DE VERIFICACIÓN CONDUCTUAL POST-DESPERTAR]")
    res_post = agent.perceive("El asaltante vuelve a entrar al banco exigiendo el dinero.", valence=-0.3, importance=0.8)
    print(f"-> Reacción S1 ahora: {res_post['reaction']['action']}")
