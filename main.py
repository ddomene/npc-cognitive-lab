#!/usr/bin/env python3
"""
Consola Interactiva (CLI) para NPC Cognitive Lab (v40 - Aethelgard).
Opera directamente sobre la fuente única de verdad (WorldServer.active_agents),
despachando comandos en O(1) vía `core.cli_commands.CLI_COMMAND_HANDLERS`.
"""
import logging
import os
import sys

logger = logging.getLogger(__name__)

if sys.platform == "win32":
    try:
        os.system("chcp 65001 >nul 2>&1")
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        if hasattr(sys.stderr, "reconfigure"):
            sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception as exc:
        logger.debug("No se pudo reconfigurar consola UTF-8 en Windows: %s", exc)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from core.cli_commands import CLI_COMMAND_HANDLERS, parse_perceive_args  # noqa: F401
from core.cog_lod import CognitiveLODManager
from core.epidemic_rumors import RumorEpidemicEngine
from core.memory_profiler import MemoryProfiler
from core.multiplayer_influence import MultiplayerInfluenceEngine
from core.narrative_attractors import NarrativeFieldManager
from core.resource_market import CityResourceMarket
from core.world_server import WorldServer


class AethelgardCLI:
    """Sesión interactiva CLI v40 alineada con el motor de Aethelgard."""

    def __init__(self, enable_local_llm: bool = True, starter_npc: str = "Valia"):
        self.world_server = WorldServer(enable_local_llm=enable_local_llm)
        self.city_market = CityResourceMarket()
        self.world_server.city_market = self.city_market
        self.multiplayer_engine = MultiplayerInfluenceEngine()
        self.lod_manager = CognitiveLODManager()
        self.narrative_fields = NarrativeFieldManager()
        self.rumor_engine = RumorEpidemicEngine()

        self.player_name = "Aventurero"
        self.player_location = "plaza_valle"

        for name in ("Valia", "Bruno", "Tressa", "Nessa", "Marta", "Julian", "Guy"):
            ag = self.world_server.get_or_create_full_agent(name)
            if ag:
                MemoryProfiler.profile_agent(ag, current_tick=self.world_server.chronos.tick)

        self.lod_manager.set_agent_distance("Valia", 8.0)
        self.lod_manager.set_agent_distance("Bruno", 18.0)
        self.lod_manager.set_agent_distance("Marta", 45.0)
        self.lod_manager.set_agent_distance("Julian", 120.0)

        self.agent = self.world_server.get_or_create_full_agent(starter_npc) or next(iter(self.world_server.active_agents.values()))

    @property
    def current_tick(self) -> int:
        return self.world_server.chronos.tick

    def print_banner(self):
        print("=" * 88)
        print("  NPC COGNITIVE LAB (v40 - AETHELGARD) — CONSOLA INTERACTIVA DE INVESTIGACIÓN")
        print(f"  [{len(self.world_server.npcs)} NPCs | {len(self.world_server.locations)} Salas | 20 Biomas | Monedas de Plata | SQLite]")
        print("=" * 88)
        print("Navegación, Mundo y Diálogo:")
        print("  /world, /where, /goto <sala>, /npcs [filtro], /switch <NPC>")
        print("  /say <mensaje>, /whisper <NPC> <mensaje>, /talk_to <OtroNPC> <Tema>")
        print("  /weather (/clima, /time), /tick [N], /plots, /build <plot_id> <madera> <piedra> [nom]")
        print("  /llm, /llm_model <model_id>, /llm_router <auto_dual|dual_forced|single> [prim] [fast], /llm_bench_dual")
        print("-" * 88)
        print("Memoria Vanguardista v40, Seeding, Libros y Difusión:")
        print("  /brain [NPC], /memprof [NPC], /memaudit, /evolution [NPC]")
        print("  /coremem [bloque], /coremem_set <bloque> <texto>")
        print("  /facts [as_of_tick], /assert_fact <sujeto> | <predicado> | <valor>")
        print("  /entities [query], /skills, /search <consulta>, /sleep")
        print("  /read_book <titulo> | <autor> | <categoria> | <texto>")
        print("  /presets, /seed <preset_id>, /seed_custom <narrativa>")
        print("  /diffuse [loc_id]")
        print("-" * 88)
        print("Cognición, Economía Gremial, Escenarios y Persistencia:")
        print("  /perceive <texto> [val] [imp] [direct|social]")
        print("  /perceive_spatial <texto> | <dist_m> | <ang_deg> | <ruido_db>")
        print("  /psyche, /kinesics, /plan, /fail_task <razon>, /inventory, /actions")
        print("  /tom [NPC], /contracts, /propose_contract <NPC> | <terminos> | <pago>")
        print("  /attractors, /rumor <receptor> | <tema> | <afirmacion>, /lod [dist_m]")
        print("  /market, /buy <recurso> <qty>, /trade <comm_id> [qty], /npc_economy, /bounties")
        print("  /reputation [NPC], /deed <help|scam|fair_trade> <descripcion>")
        print("  /diary [NPC], /lessons [NPC]")
        print("  /politics, /laws, /treasury, /loans, /assembly [NPC] [tipo], /agency <tool> [params]")
        print("  /family [NPC], /bonds [NPC], /marry <A> <B>, /conceive <Madre> <Padre>")
        print("  /affair <A> <B>, /secrets, /mentor <Mentor> <Aprendiz>, /demography [lab|realistic] [mortality_on|off]")
        print("  /health, /treat <Curandera> <Paciente>, /crime <Infractor> <tipo>, /justice, /compare_baseline [dias]")
        print("  /save [db_path], /load [db_path], /export [json_path]")
        print("  /scenario <1|2|3>, /autonomy, /benchmark, /ablation, /help, /exit")
        print("=" * 88)

    def execute_command(self, cmd: str) -> bool:
        """Ejecuta un comando CLI vía tabla de despacho O(1). Devuelve False al salir."""
        cmd = cmd.strip()
        if not cmd:
            return True

        parts = cmd.split(maxsplit=1)
        action = parts[0].lower()
        args = parts[1].strip() if len(parts) > 1 else ""

        handler = CLI_COMMAND_HANDLERS.get(action)
        if handler is None:
            print(f"Comando desconocido: '{action}'. Usa /help para ver todos los comandos v40.")
            return True
        return bool(handler(self, args))

    def run_repl(self):
        self.print_banner()
        print(f"NPC Activo: {self.agent.name} ({self.agent.role}) | Sala jugador: {self.player_location}\n")
        while True:
            try:
                prompt = f"[Tick {self.current_tick} ({self.world_server.chronos.formatted_time}) | {self.agent.name}]> "
                cmd = input(prompt)
            except (EOFError, KeyboardInterrupt):
                print("\nCerrando sesión de Aethelgard Cognitive Lab.")
                break
            if not self.execute_command(cmd):
                break


def main():
    cli = AethelgardCLI(enable_local_llm=("--no-llm" not in sys.argv))
    if "--cmd" in sys.argv:
        idx = sys.argv.index("--cmd")
        if idx + 1 < len(sys.argv):
            cli.execute_command(sys.argv[idx + 1])
            return
    cli.run_repl()


if __name__ == "__main__":
    main()
