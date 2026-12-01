"""
Escenario: Rutina bancaria monótona con atracos sucesivos.
Compara el comportamiento en modo guionado vs. modo autónomo.
"""
def run_scenario(agent):
    print("\n=== ESCENARIO 1: RUTINA BANCARIA Y ASALTO ===")
    print(f"Estado inicial de {agent.name}: {agent.current_goal}")

    # 1. Rutina de atención al cliente
    res1 = agent.perceive("Un cliente se acerca a la ventanilla y saluda con cortesía.", valence=0.2, importance=0.3)
    print(f"-> Acción S1: {res1['reaction']['action']}")

    # 2. Paso del tiempo y monotonía
    agent.tick_time(15)
    print(f"-> Tras 15 ticks de rutina: Curiosidad={agent.drives.curiosity:.2f}, Autonomía={agent.drives.autonomy_drive:.2f}")

    # 3. Asalto armado al banco
    res2 = agent.perceive("Entra un asaltante con pasamontañas apuntando con una escopeta.", valence=-0.6, importance=0.85)
    print(f"-> Acción S1 ante atraco: {res2['reaction']['action']}")
