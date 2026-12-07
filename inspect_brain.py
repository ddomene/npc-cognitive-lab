#!/usr/bin/env python3
"""
Herramienta de Línea de Comandos (CLI) para Inspeccionar el Cerebro de NPCs de Aethelgard (v40).
Uso:
    python inspect_brain.py [NombreNPC]
    python inspect_brain.py --all
    python inspect_brain.py --json [NombreNPC]
    python inspect_brain.py --interactive
"""
import json
import logging
import os
import sys

logger = logging.getLogger(__name__)

if sys.platform == 'win32':
    try:
        os.system('chcp 65001 >nul 2>&1')
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        if hasattr(sys.stderr, 'reconfigure'):
            sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception as exc:
        logger.debug("No se pudo reconfigurar consola UTF-8 en Windows: %s", exc)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from core.world_server import WorldServer
from core.brain_inspector import BrainInspector


def print_summary_table(world_server: WorldServer):
    print("=" * 95)
    print(f"  PANORAMA COGNITIVO DE LA POBLACIÓN DE AETHELGARD ({len(world_server.npcs)} NPCs)")
    print("=" * 95)
    print(f"{'NPC':<14} | {'Rol / Oficio':<32} | {'Afecto PAD':<16} | {'RAM (Bytes)':<12} | {'Tokens':<8} | {'Estado'}")
    print("-" * 95)

    for idx, name in enumerate(list(world_server.npcs.keys())):
        brain = world_server.get_npc_full_brain(name)
        if not brain:
            continue
        pad = brain.get("pad", {})
        pad_str = f"{pad.get('pleasure', 0):+.1f},{pad.get('arousal', 0):.1f},{pad.get('dominance', 0):+.1f}"
        telem = brain.get("memory_telemetry", {})
        ram_b = f"{telem.get('total_bytes', 0):,} B"
        tok = f"~{telem.get('total_estimated_tokens', 0)}"
        st = "Libre" if brain.get("autonomy_unlocked") else "Rutina"
        print(f"{name:<14} | {brain.get('role', '')[:32]:<32} | {pad_str:<16} | {ram_b:<12} | {tok:<8} | {st}")
        if idx + 1 >= 20:
            print(f"... y {len(world_server.npcs) - 20} NPCs más. Usa 'python inspect_brain.py <Nombre>' para ver cualquiera.")
            break
    print("=" * 95)


def main():
    raw_args = list(sys.argv[1:])
    era_id = "aethelgard_medieval"
    db_path = None
    args = []
    i = 0
    while i < len(raw_args):
        if raw_args[i] == "--era" and i + 1 < len(raw_args):
            era_id = raw_args[i + 1].strip() or era_id
            i += 2
        elif raw_args[i] == "--db" and i + 1 < len(raw_args):
            db_path = raw_args[i + 1].strip() or None
            i += 2
        else:
            args.append(raw_args[i])
            i += 1

    try:
        world_server = WorldServer(enable_local_llm=False, era_id=era_id)
    except ValueError as exc:
        print(f"Error: {exc}")
        return
    if db_path:
        load_res = world_server.load_state(db_path=db_path)
        if not load_res.get("success"):
            print(f"Error cargando SQLite '{db_path}': {load_res.get('reason')}")
            return

    default_npc = "Valia" if "Valia" in world_server.npcs else next(iter(world_server.npcs.keys()), "Valia")

    if not args:
        target = default_npc
        print(f"[!] Ningún NPC especificado. Mostrando cerebro de '{target}' ({world_server.era_package.name}) por defecto.\n")
        brain = world_server.get_npc_full_brain(target)
        if brain:
            print(BrainInspector.render_ascii_dashboard(brain))
        else:
            print(f"Error: No se pudo obtener el cerebro de {target}.")
        return

    first_arg = args[0].strip()

    if first_arg in ("--all", "-a"):
        print_summary_table(world_server)
        return

    if first_arg in ("--interactive", "-i"):
        print("=" * 60)
        print(f"  BRAIN INSPECTOR INTERACTIVO ({world_server.era_package.name})")
        print("=" * 60)
        for idx, n in enumerate(list(world_server.npcs.keys())[:25], 1):
            print(f"  {idx:2d}. {n:<14} ({world_server.npcs[n].get('role')})")
        print(f"  ... escribe cualquier nombre de los {len(world_server.npcs)} NPCs para inspeccionar.")
        while True:
            try:
                choice = input("\nNombre del NPC (o 'exit'): ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if not choice or choice.lower() in ("exit", "quit", "q"):
                break
            brain = world_server.get_npc_full_brain(choice)
            if brain:
                print(BrainInspector.render_ascii_dashboard(brain))
            else:
                print(f"NPC '{choice}' no encontrado en {world_server.era_package.name}.")
        return

    if first_arg in ("--json", "-j"):
        target_name = args[1] if len(args) > 1 else default_npc
        brain = world_server.get_npc_full_brain(target_name)
        if brain:
            print(json.dumps(brain, ensure_ascii=False, indent=2))
        else:
            print(json.dumps({"error": f"NPC '{target_name}' no encontrado."}, ensure_ascii=False))
        return

    brain = world_server.get_npc_full_brain(first_arg)
    if brain:
        print(BrainInspector.render_ascii_dashboard(brain))
    else:
        print(f"Error: El NPC '{first_arg}' no existe en {world_server.era_package.name} ({len(world_server.npcs)} habitantes). Usa '--all'.")


if __name__ == "__main__":
    main()
