import sys, os
if sys.platform == 'win32':
    try:
        os.system('chcp 65001 >nul 2>&1')
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        if hasattr(sys.stderr, 'reconfigure'):
            sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
#!/usr/bin/env python3
"""
Herramienta de Línea de Comandos (CLI) para Inspeccionar el Cerebro de NPCs.
Uso:
    python3 inspect_brain.py [NombreNPC]
    python3 inspect_brain.py --all
    python3 inspect_brain.py --json [NombreNPC]
    python3 inspect_brain.py --interactive
"""

import sys
import os
import json

# Asegurar path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from core.world_server import WorldServer
from core.brain_inspector import BrainInspector

def print_summary_table(world_server: WorldServer, active_agents: dict):
    print("=" * 95)
    print("  PANORAMA COGNITIVO DE LA POBLACIÓN DE AETHELGARD (200 NPCs)")
    print("=" * 95)
    print(f"{'NPC':<12} | {'Rol / Oficio':<32} | {'Afecto PAD':<16} | {'RAM (Bytes)':<12} | {'Tokens':<8} | {'Estado'}")
    print("-" * 95)
    
    count = 0
    for name in list(world_server.npcs.keys()):
        brain = world_server.get_npc_full_brain(name, active_agents)
        if not brain:
            continue
        pad = brain.get("pad", {})
        pad_str = f"{pad.get('pleasure', 0):+.1f},{pad.get('arousal', 0):.1f},{pad.get('dominance', 0):+.1f}"
        telem = brain.get("memory_telemetry", {})
        ram_b = f"{telem.get('total_bytes', 0):,} B"
        tok = f"~{telem.get('total_estimated_tokens', 0)}"
        st = "Libre" if brain.get("autonomy_unlocked") else "Guion"
        print(f"{name:<12} | {brain.get('role', ''):<32} | {pad_str:<16} | {ram_b:<12} | {tok:<8} | {st}")
        count += 1
        if count >= 20: # Limitar a 20 para visualización limpia
            print(f"... y {len(world_server.npcs) - count} NPCs más en el censo. Usa 'python3 inspect_brain.py <Nombre>' para ver cualquiera.")
            break
    print("=" * 95)

def main():
    world_server = WorldServer(enable_local_llm=False)
    active_agents = {}

    args = sys.argv[1:]

    if not args:
        target = "Valia"
        print(f"[!] Ningún NPC especificado. Mostrando cerebro de '{target}' por defecto.\n")
        brain = world_server.get_npc_full_brain(target, active_agents)
        if brain:
            print(BrainInspector.render_ascii_dashboard(brain))
        else:
            print(f"Error: No se pudo obtener el cerebro de {target}.")
        print("\nConsejo: Usa 'python3 inspect_brain.py <Nombre>' o 'python3 inspect_brain.py --all'.")
        return

    first_arg = args[0].strip()

    if first_arg in ("--all", "-a"):
        print_summary_table(world_server, active_agents)
        return

    if first_arg in ("--interactive", "-i"):
        print("=" * 60)
        print("  BRAIN INSPECTOR INTERACTIVO")
        print("=" * 60)
        names = list(world_server.npcs.keys())
        for idx, n in enumerate(names[:25], 1):
            npc_data = world_server.npcs[n]
            print(f"  {idx:2d}. {n:<12} ({npc_data.get('role')})")
        print("  ... escribe cualquier nombre para inspeccionar.")
        while True:
            try:
                choice = input("\nIngresa el nombre del NPC a inspeccionar (o 'exit' para salir): ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if not choice or choice.lower() in ("exit", "quit", "q"):
                break
            target_name = choice.capitalize()
            brain = world_server.get_npc_full_brain(target_name, active_agents)
            if brain:
                print(BrainInspector.render_ascii_dashboard(brain))
            else:
                print(f"NPC '{choice}' no encontrado en Aethelgard.")
        return

    if first_arg in ("--json", "-j"):
        target_name = args[1].capitalize() if len(args) > 1 else "Valia"
        brain = world_server.get_npc_full_brain(target_name, active_agents)
        if brain:
            print(json.dumps(brain, ensure_ascii=False, indent=2))
        else:
            print(json.dumps({"error": f"NPC '{target_name}' no encontrado."}, ensure_ascii=False))
        return

    target_match = None
    for n in world_server.npcs:
        if n.lower() == first_arg.strip().lower():
            target_match = n
            break
    target_name = target_match if target_match else first_arg.strip()
    brain = world_server.get_npc_full_brain(target_name, active_agents)
    if brain:
        print(BrainInspector.render_ascii_dashboard(brain))
    else:
        print(f"Error: El NPC '{first_arg}' no existe en Aethelgard. Usa '--all' para ver la lista de 50 habitantes.")

if __name__ == "__main__":
    main()
