#!/usr/bin/env python3
"""
Servidor Web HTTP / REST API Integrado para NPC Cognitive Lab (v40 - Aethelgard).
Sirve el Frontend Web (web/index.html) y conecta en tiempo real sobre una fuente única de verdad:
- Mapa topológico de 20 biomas, 30 pasos inter-bioma y 162 salas con régimen de acceso.
- Chat General de Sala (/say) y Chat Directo (/whisper) conectados al Córtex persistente.
- Telemetría y Profiling de Memoria en Tiempo Real (MemoryProfiler).
- Censo completo de 205 NPCs Orgánicos de Aethelgard con estados PAD y rutinas circadianas.
- Integración con LLM local (LM Studio / OpenAI-compatible) y FastDecisionGate.
- Persistencia SQLite (data/aethelgard.db) y exportación JSON.

Uso:
    python server.py [puerto] (por defecto: 8000)
    Abrir en navegador: http://localhost:8000
"""

import sys
import os
import json
import logging
import tempfile
import time
import threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from dataclasses import asdict
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)

# Configurar codificación UTF-8 en Windows (evita caracteres corruptos en terminal CMD/PowerShell)
if sys.platform == 'win32':
    try:
        os.system('chcp 65001 >nul 2>&1')
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        if hasattr(sys.stderr, 'reconfigure'):
            sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception as exc:
        logger.debug("No se pudo reconfigurar consola UTF-8 en Windows: %s", exc)


# Añadir el directorio raíz al path para importar módulos de core/ y memory/
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.realpath(os.path.join(BASE_DIR, "data"))
TEMP_DIR = os.path.realpath(tempfile.gettempdir())
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)


def _resolve_safe_persistence_path(raw_path: Optional[str],
                                   allowed_extensions: Tuple[str, ...]) -> Optional[str]:
    """
    Valida y confina rutas recibidas por API HTTP (/api/persistence/*) para evitar path traversal
    y escritura arbitraria fuera de `data/` (o del directorio temporal de sistema usado por tests).
    """
    if raw_path is None:
        return None
    cleaned = str(raw_path).strip()
    if not cleaned:
        return None

    p = Path(cleaned)
    if ".." in p.parts:
        raise ValueError("Ruta rechazada: no se permiten segmentos de recorrido '..'.")

    resolved = os.path.realpath(str(p)) if p.is_absolute() else os.path.realpath(os.path.join(DATA_DIR, cleaned))
    ext = os.path.splitext(resolved)[1].lower()
    if ext not in allowed_extensions:
        raise ValueError(f"Extensión '{ext or '(vacía)'}' no permitida; permitidas: {', '.join(allowed_extensions)}.")

    in_data = False
    in_temp = False
    try:
        in_data = os.path.commonpath([resolved, DATA_DIR]) == DATA_DIR
    except ValueError:
        in_data = False
    try:
        in_temp = os.path.commonpath([resolved, TEMP_DIR]) == TEMP_DIR
    except ValueError:
        in_temp = False

    if not (in_data or in_temp):
        raise ValueError("Ruta rechazada: los archivos de persistencia HTTP deben residir dentro de 'data/'.")
    return resolved

from core.spatial_topology import SpatialTopologyNetwork
from core.world_server import WorldServer
from core.memory_profiler import MemoryProfiler, MemoryEvolutionTracker, PopulationMemoryAudit
from core.resource_market import CityResourceMarket
from core.emergent_economy import EmergentEconomyEngine
from core.multiplayer_influence import MultiplayerInfluenceEngine
from core.visual_assets import generate_npc_avatar_svg, generate_location_badge_svg
from memory.knowledge_ingestion import KnowledgeIngestionEngine
from memory.cognitive_seeding import CognitiveSeedingEngine
from experiments.benchmarks import ScientificBenchmarkSuite

# Instancias compartidas del servidor de simulación (fuente única de verdad: world_server.active_agents)
world_server = WorldServer(enable_local_llm=True)
# Lock reentrante compartido con WorldServer para proteger el estado bajo ThreadingHTTPServer
state_lock = world_server.state_lock
city_market = CityResourceMarket()
world_server.city_market = city_market
multiplayer_engine = MultiplayerInfluenceEngine()
active_agents = world_server.active_agents

# Pre-instanciar núcleos clave de Aethelgard en el registro único
for starter_npc in ("Bruno", "Valia", "Tressa", "Nessa", "Marta", "Julian", "Guy"):
    ag = world_server.get_or_create_full_agent(starter_npc)
    if ag:
        MemoryProfiler.profile_agent(ag, current_tick=world_server.chronos.tick)

class NPCWorldAPIHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        # Desactivar completamente la caché del navegador para servir siempre la versión más reciente
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()
    def __init__(self, *args, **kwargs):
        # Servir archivos estáticos desde la carpeta 'web'
        web_dir = os.path.join(BASE_DIR, "web")
        super().__init__(*args, directory=web_dir, **kwargs)
    def guess_type(self, path):
        ctype = super().guess_type(path)
        if (ctype.startswith('text/') or ctype in ('application/javascript', 'application/json')) and 'charset' not in ctype:
            return f'{ctype}; charset=utf-8'
        return ctype


    def _send_svg_response(self, svg_str: str, status: int = 200):
        self.send_response(status)
        self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.end_headers()
        self.wfile.write(svg_str.encode("utf-8"))

    def _send_json_response(self, data: Any, status: int = 200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        json_str = json.dumps(data, ensure_ascii=False, default=str)
        self.wfile.write(json_str.encode("utf-8"))

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        params = parse_qs(parsed.query)

        if path.startswith("/api/"):
            # Endpoints I/O-bound o independientes del estado vivo: ejecutar SIN retener state_lock
            try:
                if path == "/api/llm/status":
                    status = world_server.llm_client.check_server_status(force_refresh=True)
                    self._send_json_response(status)
                    return

                elif path == "/api/llm/models":
                    models_data = world_server.llm_client.fetch_available_models(force_refresh=True)
                    self._send_json_response(models_data)
                    return

                elif path == "/api/llm/router":
                    world_server.llm_client.check_server_status(force_refresh=True)
                    self._send_json_response(world_server.llm_client.get_router_status())
                    return

                elif path == "/api/benchmarks/run":
                    rep = ScientificBenchmarkSuite.run_full_scientific_suite()
                    self._send_json_response(rep)
                    return

                elif path == "/api/benchmarks/ablation":
                    from experiments.ablation_and_external_eval import ExternalEvalAndAblationSuite
                    ev20 = ExternalEvalAndAblationSuite.run_longmemeval_locomo_eval(seed=42)
                    abl = ExternalEvalAndAblationSuite.run_ablation_study(seeds=(42, 101, 2026))
                    self._send_json_response({"longmemeval_20q": ev20, "ablation_study": abl})
                    return

                elif path == "/api/benchmarks/compare_baseline":
                    from experiments.comparative_llm_eval import ComparativeArchitectureEvaluator
                    days_p = int(params.get("days", ["30"])[0])
                    horizons = (1, 7, 14, days_p) if days_p > 14 else (1, 7, days_p)
                    live_flag = params.get("live_llm", ["false"])[0].lower() in ("1", "true", "yes")
                    rep = ComparativeArchitectureEvaluator.run_multi_horizon_comparison(
                        horizons_days=horizons,
                        try_live_llm=live_flag,
                        llm_endpoint=world_server.llm_client.endpoint_url,
                    )
                    self._send_json_response(rep)
                    return
            except Exception as e:
                self._send_json_response({"error": str(e)}, status=500)
                return

            # Para /api/status, sondear caché de LLM fuera del lock antes de leer el estado del mundo
            pre_llm_status = (
                world_server.llm_client.check_server_status(force_refresh=False)
                if path == "/api/status" else None
            )

            with state_lock:
                cur_tick = world_server.chronos.tick
                try:
                    if path == "/api/status":
                        self._send_json_response({
                            "world_name": "Aethelgard (Mundo Vivo Orgánico a Gran Escala)",
                            "version": "v40 - Aethelgard Cognitive Lab",
                            "current_tick": cur_tick,
                            "chronos": world_server.chronos.get_atmospheric_state(),
                            "total_locations": len(world_server.locations),
                            "total_plots": len(world_server.buildable_plots),
                            "total_npcs": len(world_server.npcs),
                            "instantiated_agents": len(world_server.active_agents),
                            "llm_engine": pre_llm_status,
                            "simulation_events_count": len(world_server.simulation.autonomous_events_log)
                        })

                    elif path == "/api/simulation/status":
                        self._send_json_response({
                            "chronos": world_server.chronos.get_atmospheric_state(),
                            "total_events": len(world_server.simulation.autonomous_events_log),
                            "events": world_server.simulation.autonomous_events_log[-30:],
                            "is_running": getattr(world_server.simulation, "is_running", False)
                        })

                    elif path == "/api/simulation/events":
                        self._send_json_response({
                            "total": len(world_server.simulation.autonomous_events_log),
                            "events": world_server.simulation.autonomous_events_log[-50:]
                        })

                    elif path == "/api/world":
                        wm = world_server.get_world_map()
                        self._send_json_response(wm)

                    elif path == "/api/spatial/map":
                        s_map = world_server.get_spatial_map()
                        self._send_json_response(s_map)

                    elif path == "/api/spatial/transit":
                        from_b = params.get("from", ["valle"])[0]
                        to_b = params.get("to", ["montana"])[0]
                        t_eval = SpatialTopologyNetwork.find_travel_route(from_b, to_b, world_server.chronos.biome_weathers)
                        self._send_json_response(t_eval)

                    elif path == "/api/locations":
                        locs = [asdict(loc) for loc in world_server.locations.values()]
                        self._send_json_response(locs)

                    elif path == "/api/avatar":
                        name = params.get("npc", ["Bruno"])[0].strip()
                        size = int(params.get("size", [64])[0])
                        npc = world_server.npcs.get(name, {"name": name, "role": "Habitante"})
                        svg = generate_npc_avatar_svg(npc, size=size)
                        self._send_svg_response(svg)

                    elif path == "/api/location/image":
                        loc_id = params.get("id", ["plaza_valle"])[0].strip().lower()
                        size = int(params.get("size", [36])[0])
                        loc = world_server.locations.get(loc_id)
                        loc_dict = asdict(loc) if loc else {"id": loc_id, "name": loc_id}
                        svg = generate_location_badge_svg(loc_dict, size=size)
                        self._send_svg_response(svg)

                    elif path == "/api/location":
                        loc_id = params.get("id", ["plaza_valle"])[0]
                        det = world_server.get_location_details(loc_id)
                        self._send_json_response(det)

                    elif path == "/api/npcs":
                        q = params.get("q", [""])[0].lower()
                        results = []
                        for name, npc in world_server.npcs.items():
                            summary = f"{name} {npc['role']} {npc['residence_id']} {npc['workplace_id']} {npc['hobby']}".lower()
                            if not q or q in summary:
                                results.append(npc)
                        self._send_json_response({"total": len(results), "npcs": results})

                    elif path == "/api/npc/brain":
                        name = params.get("name", ["Bruno"])[0].strip()
                        brain_data = world_server.get_npc_full_brain(name, current_tick=cur_tick)
                        if brain_data:
                            self._send_json_response(brain_data)
                        else:
                            self._send_json_response({"error": f"NPC '{name}' no encontrado."}, status=404)

                    elif path == "/api/npc":
                        name = params.get("name", ["Bruno"])[0].strip()
                        npc_data = world_server.npcs.get(name)
                        if npc_data:
                            agent_obj = world_server.active_agents.get(name)
                            telem = None
                            if agent_obj:
                                t_obj = MemoryProfiler.profile_agent(agent_obj, current_tick=cur_tick)
                                telem = asdict(t_obj)
                            self._send_json_response({"npc": npc_data, "telemetry": telem})
                        else:
                            self._send_json_response({"error": f"NPC '{name}' no encontrado."}, status=404)

                    elif path == "/api/memory/profile":
                        name = params.get("npc", ["Bruno"])[0].strip()
                        agent_obj = world_server.get_or_create_full_agent(name)
                        if not agent_obj:
                            agent_obj = next(iter(world_server.active_agents.values()))
                        telemetry = MemoryProfiler.profile_agent(agent_obj, current_tick=cur_tick)
                        self._send_json_response(asdict(telemetry))

                    elif path == "/api/memory/audit":
                        audit = PopulationMemoryAudit.audit_population(world_server.active_agents, current_tick=cur_tick)
                        self._send_json_response(audit)

                    elif path == "/api/memory/evolution":
                        name = params.get("npc", ["Bruno"])[0].strip()
                        world_server.get_or_create_full_agent(name)
                        history = MemoryEvolutionTracker.get_history(name)
                        snaps = [asdict(s) for s in history]
                        self._send_json_response({"npc": name, "snapshots": snaps})

                    elif path == "/api/plots":
                        plots = [asdict(p) for p in world_server.buildable_plots.values()]
                        self._send_json_response({"plots": plots})

                    elif path == "/api/memory/as_of":
                        name = params.get("npc", ["Bruno"])[0].strip()
                        as_of_tick = int(params.get("tick", [0])[0])
                        ag = world_server.get_or_create_full_agent(name)
                        if ag and hasattr(ag.memory, "cortex"):
                            facts = ag.memory.cortex.bi_temporal.query_as_of(as_of_tick)
                            self._send_json_response({"npc": name, "as_of_tick": as_of_tick, "facts": [asdict(f) for f in facts]})
                        else:
                            self._send_json_response({"error": f"NPC '{name}' no encontrado."}, status=404)

                    elif path == "/api/market":
                        report = city_market.dump_market_report()
                        comms = [asdict(c) for c in city_market.commodities.values()]
                        self._send_json_response({"report": report, "commodities": comms})

                    elif path == "/api/bounties":
                        bounties = multiplayer_engine.generate_emergent_bounties_and_contracts(world_server.active_agents, city_market)
                        self._send_json_response({"bounties": bounties})

                    elif path == "/api/npc/seeding_presets":
                        presets = CognitiveSeedingEngine.get_available_presets_info()
                        self._send_json_response({"presets": presets})

                    elif path == "/api/npc/skills":
                        name = params.get("name", ["Bruno"])[0].strip()
                        ag = world_server.get_or_create_full_agent(name)
                        if ag and hasattr(ag.memory, "cortex") and hasattr(ag.memory.cortex, "skill_library"):
                            skills = [asdict(s) for s in ag.memory.cortex.skill_library.skills.values()]
                            self._send_json_response({"npc": name, "total_skills": len(skills), "skills": skills})
                        else:
                            self._send_json_response({"npc": name, "total_skills": 0, "skills": []})

                    elif path == "/api/persistence/export":
                        exp = world_server.export_state_json(city_market=city_market)
                        self._send_json_response(exp)

                    elif path == "/api/autonomy/status":
                        self._send_json_response(world_server.simulation.get_autonomy_telemetry())

                    elif path == "/api/reputation":
                        npc_name = params.get("npc", ["Valia"])[0].strip()
                        p_name = params.get("player", ["Aventurero"])[0].strip()
                        rep_st = world_server.get_reputation_status(npc_name, player_name=p_name, city_market=city_market)
                        if "error" in rep_st:
                            self._send_json_response(rep_st, status=404)
                        else:
                            self._send_json_response(rep_st)

                    elif path == "/api/npc/diary":
                        npc_name = params.get("name", ["Valia"])[0].strip()
                        win = int(params.get("window_ticks", ["96"])[0])
                        diary_st = world_server.get_npc_daily_diary(npc_name, window_ticks=win)
                        if "error" in diary_st:
                            self._send_json_response(diary_st, status=404)
                        else:
                            self._send_json_response(diary_st)

                    elif path == "/api/politics":
                        self._send_json_response(world_server.get_political_status(city_market=city_market))

                    elif path == "/api/social":
                        self._send_json_response(world_server.get_social_overview())

                    elif path == "/api/family":
                        npc_name = params.get("npc", ["Ronald"])[0].strip()
                        fam = world_server.get_npc_family_tree(npc_name)
                        self._send_json_response(fam, status=200 if "error" not in fam else 404)

                    elif path == "/api/health_justice":
                        self._send_json_response(world_server.get_health_justice_status())

                    else:
                        self._send_json_response({"error": f"Endpoint desconocido: {path}"}, status=404)

                except Exception as e:
                    self._send_json_response({"error": str(e)}, status=500)
            return

        # Si no es /api/, servir archivos estáticos con SimpleHTTPRequestHandler
        super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path.startswith("/api/"):
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length).decode("utf-8") if content_length > 0 else "{}"
            try:
                data = json.loads(body) if body else {}
            except json.JSONDecodeError:
                data = {}

            # Endpoints con E/S de red hacia LLM local: ejecutar fuera del state_lock global
            # (broadcast_general_room_chat y whisper_direct_npc_chat usan locking fino interno)
            try:
                if path == "/api/chat/say":
                    loc_id = data.get("location_id", "plaza_valle")
                    p_name = data.get("player_name", "Aventurero")
                    msg = data.get("message", "Hola")
                    res = world_server.broadcast_general_room_chat(loc_id, p_name, msg)
                    self._send_json_response(res)
                    return

                elif path == "/api/chat/whisper":
                    npc_name = data.get("npc_name", "Bruno").strip()
                    p_name = data.get("player_name", "Aventurero")
                    msg = data.get("message", "Hola...")
                    res = world_server.whisper_direct_npc_chat(npc_name, p_name, msg)
                    self._send_json_response(res)
                    return

                elif path == "/api/llm/config":
                    endpoint = data.get("endpoint_url")
                    model = data.get("model_name")
                    fast_model = data.get("fast_model_name")
                    r_mode = data.get("routing_mode")
                    if endpoint:
                        world_server.llm_client.endpoint_url = endpoint.rstrip("/")
                    if model or fast_model is not None or r_mode:
                        world_server.llm_client.configure_router(
                            primary_model=model, fast_model=fast_model, routing_mode=r_mode
                        )
                    world_server.llm_client.enable_local_llm = True
                    st = world_server.llm_client.check_server_status(force_refresh=True)
                    self._send_json_response(st)
                    return

                elif path == "/api/llm/router":
                    res = world_server.llm_client.configure_router(
                        primary_model=data.get("primary_model"),
                        fast_model=data.get("fast_model"),
                        routing_mode=data.get("routing_mode"),
                    )
                    self._send_json_response(res)
                    return

                elif path == "/api/llm/select":
                    model_id = data.get("model_id", "")
                    res = world_server.llm_client.select_model(model_id)
                    self._send_json_response(res)
                    return

                elif path == "/api/llm/benchmark":
                    model_id = data.get("model_id")
                    prompt = data.get("prompt", "Un vecino te saluda cordialmente y te pide consejo sobre el día.")
                    if data.get("compare_dual"):
                        res = world_server.llm_client.run_dual_model_benchmark(test_prompt=prompt)
                    else:
                        res = world_server.llm_client.run_model_benchmark_test(model_id=model_id, test_prompt=prompt)
                    self._send_json_response(res)
                    return

                elif path == "/api/llm/query":
                    prompt = data.get("prompt", "Hola, ¿estás funcionando correctamente?")
                    system_override = data.get("system_prompt")
                    model_id = data.get("model_id")
                    res = world_server.llm_client.test_direct_query(prompt=prompt, system_override=system_override, model_id=model_id)
                    self._send_json_response(res)
                    return
            except Exception as e:
                self._send_json_response({"error": str(e)}, status=500)
                return

            with state_lock:
                try:
                    if path == "/api/entry":
                        loc_id = data.get("location_id", "plaza_valle")
                        from_id = data.get("from_location_id") or data.get("current_location_id")
                        p_name = data.get("player_name", "Aventurero")
                        res = world_server.request_entry_permission(loc_id, p_name, from_location_id=from_id)
                        self._send_json_response(res)

                    elif path == "/api/build":
                        plot_id = data.get("plot_id")
                        builder = data.get("builder_name", "Aventurero")
                        wood = int(data.get("wood", 0))
                        stone = int(data.get("stone", 0))
                        b_name = data.get("building_name", "Taller Comunal")
                        res = world_server.contribute_to_buildable_plot(plot_id, builder, wood, stone, b_name)
                        self._send_json_response(res)

                    elif path == "/api/tick":
                        steps = int(data.get("steps", 1))
                        sim_res = world_server.advance_simulation(steps)
                        cur_tick = world_server.chronos.tick
                        mkt_climate = world_server.step_market_with_climate_and_politics(city_market, elapsed_ticks=steps)
                        for name, ag in list(world_server.active_agents.items()):
                            MemoryProfiler.profile_agent(ag, current_tick=cur_tick)
                        self._send_json_response({
                            "current_tick": cur_tick,
                            "time_str": world_server.chronos.formatted_time,
                            "chronos": world_server.chronos.get_atmospheric_state(),
                            "market_climate": mkt_climate,
                            "message": f"Avanzaron {steps} ticks en la simulación autónoma.",
                            "simulation": sim_res
                        })

                    elif path == "/api/simulation/step":
                        steps = int(data.get("steps", 1))
                        sim_res = world_server.advance_simulation(steps)
                        mkt_climate = world_server.step_market_with_climate_and_politics(city_market, elapsed_ticks=steps)
                        sim_res["market_climate"] = mkt_climate
                        artisan_batches = []
                        for ag in list(world_server.active_agents.values()):
                            artisan_batches.extend(
                                EmergentEconomyEngine.execute_npc_autonomous_production(
                                    ag, city_market, current_tick=world_server.chronos.tick
                                )
                            )
                        if artisan_batches:
                            sim_res["artisan_production"] = artisan_batches
                        self._send_json_response(sim_res)

                    elif path == "/api/sleep":
                        npc_name = data.get("npc_name", "Bruno").strip()
                        ag = world_server.get_or_create_full_agent(npc_name)
                        if ag:
                            cur_tick = world_server.chronos.tick
                            res = ag.sleep_cycle(current_tick=cur_tick, llm_client=world_server.llm_client)
                            t = MemoryProfiler.profile_agent(ag, current_tick=cur_tick)
                            self._send_json_response({"success": True, "sleep_result": res, "telemetry": asdict(t)})
                        else:
                            self._send_json_response({"error": f"NPC '{npc_name}' no encontrado."}, status=404)

                    elif path == "/api/memory/search":
                        npc_name = data.get("npc_name", "Valia").strip()
                        query = data.get("query", "").strip()
                        top_k = int(data.get("top_k", 5))
                        modal_filter = data.get("modal_filter")
                        res = world_server.search_npc_memory(npc_name, query, top_k=top_k, modal_filter=modal_filter)
                        self._send_json_response(res)

                    elif path == "/api/memory/core/rewrite":
                        npc_name = data.get("npc_name", "Bruno").strip()
                        label = data.get("label", "persona")
                        new_val = data.get("new_value", "")
                        ag = world_server.get_or_create_full_agent(npc_name)
                        if ag and hasattr(ag.memory, "cortex"):
                            res = ag.memory.cortex.core_memory.rewrite(label, new_val)
                            self._send_json_response({"success": True, "result": res})
                        else:
                            self._send_json_response({"error": f"NPC '{npc_name}' o memoria no encontrada."}, status=404)

                    elif path == "/api/memory/core/append":
                        npc_name = data.get("npc_name", "Bruno").strip()
                        label = data.get("label", "human")
                        content_to_add = data.get("content", "")
                        ag = world_server.get_or_create_full_agent(npc_name)
                        if ag and hasattr(ag.memory, "cortex"):
                            res = ag.memory.cortex.core_memory.append(label, content_to_add)
                            self._send_json_response({"success": True, "result": res})
                        else:
                            self._send_json_response({"error": f"NPC '{npc_name}' o memoria no encontrada."}, status=404)

                    elif path == "/api/memory/fact/assert":
                        npc_name = data.get("npc_name", "Bruno").strip()
                        subj = data.get("subject", "")
                        pred = data.get("predicate", "")
                        obj_v = data.get("object_value", "")
                        tick_val = int(data.get("tick", world_server.chronos.tick))
                        ag = world_server.get_or_create_full_agent(npc_name)
                        if ag and hasattr(ag.memory, "cortex"):
                            f_res = ag.memory.cortex.bi_temporal.assert_fact(
                                subject=subj,
                                predicate=pred,
                                object_value=obj_v,
                                tick=tick_val,
                                source_type=data.get("source_type", "direct_observation"),
                                confidence=float(data.get("confidence", 0.95))
                            )
                            self._send_json_response({"success": True, "fact": asdict(f_res)})
                        else:
                            self._send_json_response({"error": f"NPC '{npc_name}' o memoria no encontrada."}, status=404)

                    elif path == "/api/npc/read_book":
                        npc_name = data.get("npc_name", "Tressa").strip()
                        title = data.get("book_title", "Compendio Culinario de Aethelgard").strip()
                        author = data.get("author", "Maestro Gaston de Sylvia").strip()
                        raw_text = data.get("raw_text", "")
                        category = data.get("category", "cocina").strip()
                        tick_val = int(data.get("tick", world_server.chronos.tick))

                        res = world_server.ingest_treatise_and_update_offer(
                            npc_name=npc_name,
                            book_title=title,
                            author=author,
                            raw_text=raw_text,
                            category=category,
                            city_market=city_market,
                            tick_override=tick_val,
                        )
                        if res.get("success"):
                            self._send_json_response(res)
                        else:
                            self._send_json_response({"error": res.get("error", f"NPC '{npc_name}' o Córtex no encontrado.")}, status=404)

                    elif path == "/api/npc/inject_memory":
                        npc_name = data.get("npc_name", "Rosalía").strip()
                        preset_id = data.get("preset_id")
                        custom_data = data.get("custom_data")
                        try:
                            res = world_server.inject_npc_cognitive_memory(
                                npc_name=npc_name,
                                preset_id=preset_id,
                                custom_data=custom_data
                            )
                            self._send_json_response(res)
                        except Exception as ex:
                            self._send_json_response({"error": str(ex)}, status=400)

                    elif path == "/api/social/diffuse":
                        loc_id = data.get("location_id")
                        events = world_server.diffuse_social_knowledge(location_id=loc_id)
                        self._send_json_response({"success": True, "total_diffusions": len(events), "events": events})

                    elif path == "/api/persistence/save":
                        try:
                            db_path = _resolve_safe_persistence_path(data.get("db_path"), (".db", ".sqlite", ".sqlite3"))
                        except ValueError as ve:
                            self._send_json_response({"error": str(ve)}, status=400)
                            return
                        res = world_server.save_state(db_path=db_path, city_market=city_market)
                        self._send_json_response(res)

                    elif path == "/api/persistence/load":
                        try:
                            db_path = _resolve_safe_persistence_path(data.get("db_path"), (".db", ".sqlite", ".sqlite3"))
                        except ValueError as ve:
                            self._send_json_response({"error": str(ve)}, status=400)
                            return
                        res = world_server.load_state(db_path=db_path, city_market=city_market)
                        self._send_json_response(res)

                    elif path == "/api/persistence/export":
                        try:
                            out_path = _resolve_safe_persistence_path(data.get("output_path"), (".json",))
                        except ValueError as ve:
                            self._send_json_response({"error": str(ve)}, status=400)
                            return
                        res = world_server.export_state_json(output_path=out_path, city_market=city_market)
                        self._send_json_response(res)

                    elif path == "/api/reputation/deed":
                        npc_name = data.get("npc_name", "Valia").strip()
                        p_name = data.get("player_name", "Aventurero").strip()
                        deed_type = data.get("deed_type", "help_aid").strip()
                        desc = data.get("description", "Acción del jugador en Aethelgard").strip()
                        silver = float(data.get("silver_amount", 0.0))
                        res = world_server.record_reputation_deed(
                            npc_name=npc_name,
                            player_name=p_name,
                            deed_type=deed_type,
                            description=desc,
                            silver_amount=silver,
                        )
                        self._send_json_response(res, status=200 if res.get("success") else 404)

                    elif path == "/api/trade/buy":
                        npc_name = data.get("npc_name", "Valia").strip()
                        p_name = data.get("player_name", "Aventurero").strip()
                        comm_id = data.get("commodity_id", "harina").strip()
                        qty = float(data.get("quantity", 1.0))
                        funds = float(data.get("player_funds", 999.0))
                        res = world_server.execute_player_trade(
                            npc_name=npc_name,
                            player_name=p_name,
                            commodity_id=comm_id,
                            quantity=qty,
                            city_market=city_market,
                            player_funds=funds,
                        )
                        self._send_json_response(res)

                    elif path == "/api/politics/assembly":
                        proposer = data.get("proposer_name")
                        forced_type = data.get("motion_type")
                        target_ent = data.get("target_entity")
                        res = world_server.trigger_civic_assembly(
                            proposer_name=proposer,
                            forced_type=forced_type,
                            target_entity=target_ent,
                            city_market=city_market,
                        )
                        self._send_json_response(res, status=200 if res.get("success") else 400)

                    elif path == "/api/agency/execute":
                        npc_name = data.get("npc_name", "Valia").strip()
                        tool_name = data.get("tool_name", "TRADE_WITH_NPC").strip()
                        tool_params = data.get("params") or {}
                        res = world_server.execute_npc_agency_tool(
                            npc_name=npc_name,
                            tool_name=tool_name,
                            params=tool_params,
                            city_market=city_market,
                        )
                        self._send_json_response(res, status=200 if res.get("success") else 400)

                    elif path == "/api/social/marry":
                        res = world_server.trigger_marriage(data.get("name_a", ""), data.get("name_b", ""))
                        self._send_json_response(res, status=200 if res.get("success") else 400)

                    elif path == "/api/social/conceive":
                        res = world_server.trigger_conception(
                            data.get("mother_name", ""),
                            data.get("father_name", ""),
                            allow_extramarital=bool(data.get("allow_extramarital", False)),
                        )
                        self._send_json_response(res, status=200 if res.get("success") else 400)

                    elif path == "/api/social/affair":
                        res = world_server.trigger_extramarital_affair(data.get("name_a", ""), data.get("name_b", ""))
                        self._send_json_response(res, status=200 if res.get("success") else 400)

                    elif path == "/api/social/expose":
                        res = world_server.trigger_expose_affair(
                            data.get("affair_id", ""),
                            data.get("discoverer_name", ""),
                            witness_name=data.get("witness_name"),
                        )
                        self._send_json_response(res, status=200 if res.get("success") else 400)

                    elif path == "/api/social/mentor":
                        res = world_server.trigger_mentorship(data.get("mentor_name", ""), data.get("apprentice_name", ""))
                        self._send_json_response(res, status=200 if res.get("success") else 400)

                    elif path == "/api/social/demography":
                        res = world_server.configure_demography(
                            mode=data.get("mode"),
                            mortality_enabled=data.get("mortality_enabled"),
                            max_population=data.get("max_population"),
                        )
                        self._send_json_response(res)

                    elif path == "/api/health/outbreak":
                        res = world_server.trigger_health_ailment(
                            data.get("npc_name", "Valia"),
                            ailment_type=data.get("ailment_type", "fiebre_estacional"),
                            cause=data.get("cause", "brote estacional"),
                        )
                        self._send_json_response(res, status=200 if res.get("success") else 400)

                    elif path == "/api/health/treat":
                        res = world_server.trigger_healer_treatment(
                            data.get("healer_name", "Elena"),
                            data.get("patient_name", "Valia"),
                        )
                        self._send_json_response(res, status=200 if res.get("success") else 400)

                    elif path == "/api/justice/report":
                        res = world_server.report_crime_incident(
                            data.get("offender_name", "Malcor"),
                            data.get("victim_name", "Valia"),
                            data.get("crime_type", "fraude_comercial"),
                            data.get("location_id", "taberna_el_roble"),
                            data.get("description", "Denuncia vecinal registrada."),
                        )
                        self._send_json_response(res, status=200 if res.get("success") else 400)

                    elif path == "/api/justice/enforce":
                        res = world_server.enforce_justice_incident(
                            data.get("guard_name", "Belisario"),
                            data.get("incident_id", ""),
                        )
                        self._send_json_response(res, status=200 if res.get("success") else 400)

                    else:
                        self._send_json_response({"error": f"Endpoint POST desconocido: {path}"}, status=404)

                except Exception as e:
                    self._send_json_response({"error": str(e)}, status=500)
            return

        self.send_error(405, "Método no permitido.")

def run_server(port: int = 8000):
    server_address = ("", port)
    httpd = ThreadingHTTPServer(server_address, NPCWorldAPIHandler)
    print("=" * 80)
    print("  NPC COGNITIVE LAB (v40 - AETHELGARD) - SERVIDOR WEB Y API REST INICIADO")
    print(f"  • Frontend Web disponible en:  http://localhost:{port}")
    print(f"  • API REST endpoints en:       http://localhost:{port}/api/world")
    print(f"  • Integración LLM local:       {world_server.llm_client.endpoint_url} ({world_server.llm_client.model_name})")
    print(f"  • Mundo cargado:               {len(world_server.npcs)} NPCs | {len(world_server.locations)} salas | {len(world_server.buildable_plots)} solares")
    print("  • Presiona Ctrl+C para detener el servidor.")
    print("=" * 80)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nDeteniendo servidor web...")
        httpd.server_close()
        print("Servidor detenido correctamente.")

if __name__ == "__main__":
    p = 8000
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        p = int(sys.argv[1])
    run_server(p)
