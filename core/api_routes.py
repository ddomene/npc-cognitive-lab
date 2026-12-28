"""
Tablas de despacho y manejadores puros de la API REST de NPC Cognitive Lab (v40 - Aethelgard).
Desacopla el enrutamiento de `server.py` en 4 tablas explícitas:
  - GET_UNLOCKED_ROUTES  (consultas I/O-bound de LLM y benchmarks independientes sin retener state_lock)
  - GET_LOCKED_ROUTES    (lecturas del estado del mundo protegidas por state_lock)
  - POST_UNLOCKED_ROUTES (chat con locking fino interno y operaciones de LLM local)
  - POST_LOCKED_ROUTES   (mutaciones del mundo, memoria, economía, política, familia, salud y persistencia)

Cada manejador devuelve:
  - (payload_dict_or_list, status_code) para respuestas JSON, o
  - ("__svg__", svg_string, status_code) para respuestas image/svg+xml.
"""
from dataclasses import asdict, dataclass
import ipaddress
import json
import math
import os
import re
import socket
import threading
import time
from typing import Any, Callable, Dict, Optional, Tuple
from urllib.parse import urlparse

from core.emergent_economy import EmergentEconomyEngine
from core.memory_profiler import MemoryEvolutionTracker, MemoryProfiler, PopulationMemoryAudit
from core.spatial_topology import SpatialTopologyNetwork
from core.visual_assets import generate_location_badge_svg, generate_npc_avatar_svg
from experiments.benchmarks import ScientificBenchmarkSuite
from memory.cognitive_seeding import CognitiveSeedingEngine

MAX_HTTP_BODY_BYTES = 2 * 1024 * 1024  # 2 MB anti-DoS cap
MAX_CONCURRENT_SSE = 16
_SSE_SEMAPHORE = threading.BoundedSemaphore(MAX_CONCURRENT_SSE)


def parse_json_request_body(headers: Any, rfile: Any, max_bytes: int = MAX_HTTP_BODY_BYTES) -> Tuple[Optional[Dict[str, Any]], Optional[Tuple[Dict[str, Any], int]]]:
    """Lee y valida el cuerpo JSON de una petición POST (anti-OOM, UTF-8 y tipo dict)."""
    raw_len = headers.get("Content-Length", "0")
    try:
        content_length = int(raw_len)
    except (TypeError, ValueError):
        return None, ({"error": "Cabecera Content-Length inválida."}, 400)
    if content_length < 0:
        return None, ({"error": "Content-Length no puede ser negativo."}, 400)
    if content_length > max_bytes:
        return None, ({"error": f"Payload demasiado grande (máximo {max_bytes} bytes)."}, 413)
    if content_length == 0:
        return {}, None
    try:
        body = rfile.read(content_length).decode("utf-8")
    except UnicodeDecodeError:
        return None, ({"error": "Cuerpo de petición no es UTF-8 válido."}, 400)
    if not body.strip():
        return {}, None
    try:
        parsed = json.loads(body)
    except json.JSONDecodeError:
        return None, ({"error": "JSON malformado en el cuerpo de la petición."}, 400)
    if not isinstance(parsed, dict):
        return None, ({"error": "El cuerpo JSON debe ser un objeto (dict)."}, 400)
    return parsed, None


def _parse_str(raw: Any, default: str = "") -> str:
    """Convierte de forma segura cualquier valor JSON a str limpio sin fallar ante None o números."""
    if raw is None:
        return default
    if isinstance(raw, (dict, list)):
        return default
    return str(raw).strip()


def _parse_int(raw: Any, default: int, min_v: int, max_v: int, field: str) -> Tuple[Optional[int], Optional[Tuple[Dict[str, Any], int]]]:
    if raw is None or raw == "":
        return default, None
    if isinstance(raw, bool):
        return None, ({"success": False, "error": f"Parámetro '{field}' debe ser un número entero."}, 400)
    try:
        val = int(raw)
    except (TypeError, ValueError):
        return None, ({"success": False, "error": f"Parámetro '{field}' debe ser un número entero válido."}, 400)
    if val < min_v or val > max_v:
        return None, ({"success": False, "error": f"Parámetro '{field}' fuera de rango ({min_v}..{max_v})."}, 400)
    return val, None


def _parse_float(raw: Any, default: float, min_v: float, max_v: float, field: str) -> Tuple[Optional[float], Optional[Tuple[Dict[str, Any], int]]]:
    if raw is None or raw == "":
        return default, None
    if isinstance(raw, bool):
        return None, ({"success": False, "error": f"Parámetro '{field}' debe ser numérico."}, 400)
    try:
        val = float(raw)
    except (TypeError, ValueError):
        return None, ({"success": False, "error": f"Parámetro '{field}' debe ser un número válido."}, 400)
    if not math.isfinite(val) or val < min_v or val > max_v:
        return None, ({"success": False, "error": f"Parámetro '{field}' fuera de rango ({min_v}..{max_v})."}, 400)
    return val, None


def _is_blocked_metadata_or_unsafe_ip(ip_obj: Any) -> bool:
    """Comprueba si una dirección IP (incluyendo IPv4-mapped IPv6) es de metadatos, link-local o no especificada."""
    if isinstance(ip_obj, ipaddress.IPv6Address) and ip_obj.ipv4_mapped is not None:
        ip_obj = ip_obj.ipv4_mapped
    if ip_obj.is_unspecified or ip_obj.is_link_local or ip_obj.is_multicast:
        return True
    if str(ip_obj) in ("169.254.169.254", "100.100.100.200", "fd00:ec2::254"):
        return True
    return False


def _validate_llm_endpoint_url(raw_url: str) -> Tuple[Optional[str], Optional[str]]:
    """Valida URL de servidor LLM contra SSRF, CRLF injection, IPv4-mapped IPv6, 0.0.0.0 y metadata cloud."""
    raw = str(raw_url or "").strip()
    if not raw or any(ch in raw for ch in ("\r", "\n", "\x00", "\t", " ")):
        return None, "URL de endpoint LLM inválida: contiene caracteres de control o espacios prohibidos."
    cleaned = raw.rstrip("/")
    parsed = urlparse(cleaned)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        return None, "URL de endpoint LLM inválida: solo se permiten esquemas http/https con host válido."
    if parsed.username or parsed.password:
        return None, "URL de endpoint LLM inválida: no se permiten credenciales embebidas en la URL."
    if parsed.fragment:
        return None, "URL de endpoint LLM inválida: no se permiten fragmentos '#'."
    try:
        _ = parsed.port
    except ValueError:
        return None, "URL de endpoint LLM inválida: puerto fuera de rango."

    host = parsed.hostname.lower().rstrip(".")
    if not host:
        return None, "URL de endpoint LLM inválida: host vacío."
    if host in ("169.254.169.254", "metadata.google.internal", "metadata.goog", "100.100.100.200", "0.0.0.0", "::"):
        return None, "URL bloqueada por política anti-SSRF (endpoint de metadatos o dirección no especificada)."
    # Bloquear notaciones numéricas ambiguas de IPv4 (decimal pura, octal con 0 inicial, hexadecimal 0x...)
    if re.fullmatch(r"(?:0x[0-9a-f]+|\d+)", host):
        return None, "URL bloqueada por política anti-SSRF (notación numérica de IP no canónica)."
    if re.fullmatch(r"(?:0[0-7]+|\d+)(?:\.(?:0[0-7]+|\d+)){1,3}", host):
        octets = host.split(".")
        if len(octets) != 4 or any(len(o) > 1 and o.startswith("0") for o in octets):
            return None, "URL bloqueada por política anti-SSRF (notación IPv4 octal/abreviada prohibida)."

    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        ip = None

    if ip is not None:
        if _is_blocked_metadata_or_unsafe_ip(ip):
            return None, "URL bloqueada por política anti-SSRF (IP de metadatos, link-local o no especificada)."
        eff_ip = ip.ipv4_mapped if (isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped is not None) else ip
        if os.environ.get("NPC_ALLOW_REMOTE_LLM_URL") == "1":
            return cleaned, None
        if eff_ip.is_loopback or eff_ip.is_private:
            return cleaned, None
        return None, (
            "Por seguridad anti-SSRF, endpoint_url debe ser local/LAN privada "
            "(define NPC_ALLOW_REMOTE_LLM_URL=1 para habilitar hosts remotos)."
        )

    if host in ("localhost", "host.docker.internal"):
        return cleaned, None
    if os.environ.get("NPC_ALLOW_REMOTE_LLM_URL") == "1":
        # Si resuelve DNS localmente, bloquear cualquier destino hacia metadatos o link-local
        try:
            infos = socket.getaddrinfo(host, parsed.port or (443 if parsed.scheme == "https" else 80), type=socket.SOCK_STREAM)
        except OSError:
            infos = []
        for info in infos:
            cand_ip = ipaddress.ip_address(info[4][0])
            if _is_blocked_metadata_or_unsafe_ip(cand_ip):
                return None, "URL bloqueada por política anti-SSRF (el host resuelve a IP de metadatos/link-local)."
        return cleaned, None
    return None, (
        "Por seguridad anti-SSRF, endpoint_url debe ser local/LAN privada "
        "(define NPC_ALLOW_REMOTE_LLM_URL=1 para habilitar hosts remotos)."
    )


@dataclass
class APIContext:
    """Contexto por petición inyectado desde `server.py` (respeta monkeypatches en tests)."""
    world_server: Any
    city_market: Any
    multiplayer_engine: Any
    resolve_safe_path: Callable[[Optional[str], Tuple[str, ...]], Optional[str]]
    pre_llm_status: Optional[Dict[str, Any]] = None


def _default_npc(ws: Any, idx: int = 0) -> str:
    """Resuelve dinámicamente un NPC existente en el mundo/época activos sin hardcoding medieval (PFC §3)."""
    names = list(getattr(ws, "npcs", {}).keys())
    if not names:
        return "Habitante"
    return names[idx] if idx < len(names) else names[0]


def _default_loc(ws: Any) -> str:
    """Resuelve dinámicamente la primera sala del mundo/época activos."""
    return next(iter(getattr(ws, "locations", {}).keys()), "world")


def _default_healer(ws: Any) -> str:
    hj = getattr(ws, "health_justice", None)
    if hj is not None and hasattr(hj, "get_healers"):
        healers = hj.get_healers(ws.npcs)
        if healers:
            return healers[0]
    return _default_npc(ws)


def _default_guard(ws: Any) -> str:
    hj = getattr(ws, "health_justice", None)
    if hj is not None and hasattr(hj, "get_guards"):
        guards = hj.get_guards(ws.npcs)
        if guards:
            return guards[0]
    return _default_npc(ws)


def _default_commodity(ctx: APIContext) -> str:
    mkt = ctx.city_market or getattr(ctx.world_server, "city_market", None)
    if mkt is not None:
        staples = getattr(mkt, "staple_commodity_ids", None) or []
        for s in staples:
            if s in getattr(mkt, "commodities", {}):
                return s
        if getattr(mkt, "commodities", None):
            return next(iter(mkt.commodities.keys()))
    return "suministro_basico"


# =============================================================================
# 1. GET UNLOCKED ROUTES (I/O LLM y benchmarks autónomos)
# =============================================================================

def _get_llm_status(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.llm_client.check_server_status(force_refresh=True), 200


def _get_llm_models(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.llm_client.fetch_available_models(force_refresh=True), 200


def _get_llm_router(ctx: APIContext, params: Dict[str, Any]):
    ctx.world_server.llm_client.check_server_status(force_refresh=True)
    return ctx.world_server.llm_client.get_router_status(), 200


def _get_benchmarks_run(ctx: APIContext, params: Dict[str, Any]):
    return ScientificBenchmarkSuite.run_full_scientific_suite(), 200


def _get_benchmarks_ablation(ctx: APIContext, params: Dict[str, Any]):
    from experiments.ablation_and_external_eval import ExternalEvalAndAblationSuite
    ev20 = ExternalEvalAndAblationSuite.run_longmemeval_locomo_eval(seed=42)
    abl = ExternalEvalAndAblationSuite.run_ablation_study(seeds=(42, 101, 2026))
    return {"longmemeval_20q": ev20, "ablation_study": abl}, 200


def _get_benchmarks_compare_baseline(ctx: APIContext, params: Dict[str, Any]):
    from experiments.comparative_llm_eval import ComparativeArchitectureEvaluator
    days_p, err = _parse_int(params.get("days", ["30"])[0], 30, 1, 90, "days")
    if err:
        return err
    horizons = (1, 7, 14, days_p) if days_p > 14 else (1, 7, days_p)
    live_flag = _parse_str(params.get("live_llm", ["false"])[0], "false").lower() in ("1", "true", "yes")
    rep = ComparativeArchitectureEvaluator.run_multi_horizon_comparison(
        horizons_days=horizons,
        try_live_llm=live_flag,
        llm_endpoint=ctx.world_server.llm_client.endpoint_url,
    )
    return rep, 200


GET_UNLOCKED_ROUTES: Dict[str, Callable[[APIContext, Dict[str, Any]], Tuple]] = {
    "/api/llm/status": _get_llm_status,
    "/api/llm/models": _get_llm_models,
    "/api/llm/router": _get_llm_router,
    "/api/benchmarks/run": _get_benchmarks_run,
    "/api/benchmarks/ablation": _get_benchmarks_ablation,
    "/api/benchmarks/compare_baseline": _get_benchmarks_compare_baseline,
}


# =============================================================================
# 2. GET LOCKED ROUTES (Estado vivo del mundo y telemetría)
# =============================================================================

def _get_status(ctx: APIContext, params: Dict[str, Any]):
    ws = ctx.world_server
    use_default = getattr(getattr(ws, "scenario", None), "use_default_aethelgard_catalog", True)
    world_name = (
        "Aethelgard (Mundo Vivo Orgánico a Gran Escala)"
        if use_default
        else f"{ws.scenario.name} [{ws.era_package.name}]"
    )
    version_lbl = (
        "v40 - Aethelgard Cognitive Lab"
        if use_default
        else f"v{getattr(ws, 'engine_version', '2.0.0')} - NPC Cognitive Lab"
    )
    return {
        "world_name": world_name,
        "version": version_lbl,
        "era_id": getattr(getattr(ws, "era_package", None), "era_id", "aethelgard_medieval"),
        "current_tick": ws.chronos.tick,
        "chronos": ws.chronos.get_atmospheric_state(),
        "total_locations": len(ws.locations),
        "total_plots": len(ws.buildable_plots),
        "total_npcs": len(ws.npcs),
        "instantiated_agents": len(ws.active_agents),
        "llm_engine": ctx.pre_llm_status,
        "simulation_events_count": len(ws.simulation.autonomous_events_log),
    }, 200


def _get_simulation_status(ctx: APIContext, params: Dict[str, Any]):
    ws = ctx.world_server
    return {
        "chronos": ws.chronos.get_atmospheric_state(),
        "total_events": len(ws.simulation.autonomous_events_log),
        "events": ws.simulation.autonomous_events_log[-30:],
        "is_running": getattr(ws.simulation, "is_running", False),
    }, 200


def _get_simulation_events(ctx: APIContext, params: Dict[str, Any]):
    log = ctx.world_server.simulation.autonomous_events_log
    return {"total": len(log), "events": log[-50:]}, 200


def _get_world(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.get_world_map(), 200


def _get_spatial_map(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.get_spatial_map(), 200


def _get_spatial_transit(ctx: APIContext, params: Dict[str, Any]):
    ws = ctx.world_server
    topo = getattr(ws, "topology", SpatialTopologyNetwork)
    biomes = list(getattr(topo, "biomes", SpatialTopologyNetwork.BIOMES).keys())
    default_from = getattr(topo, "hub_biome_id", None) or (biomes[0] if biomes else "valle")
    default_to = next((b for b in biomes if b != default_from), default_from)
    from_b = params.get("from", [default_from])[0]
    to_b = params.get("to", [default_to])[0]
    t_prof = ws.era_package.get_travel_profile()
    resil = float(t_prof.get("weather_resilience", 0.0))
    route_res = topo.find_travel_route(
        from_b,
        to_b,
        ws.chronos.biome_weathers,
        weather_resilience=resil,
    )
    return {
        "era_id": ws.era_package.era_id,
        "scenario_id": ws.scenario.scenario_id,
        "from_biome": from_b,
        "to_biome": to_b,
        "travel_profile": t_prof,
        "weather_destination": ws.chronos.biome_weathers.get(to_b, "despejado"),
        **route_res,
    }, 200


def _get_locations(ctx: APIContext, params: Dict[str, Any]):
    return [asdict(loc) for loc in ctx.world_server.locations.values()], 200


def _get_avatar(ctx: APIContext, params: Dict[str, Any]):
    fallback = _default_npc(ctx.world_server)
    name = params.get("npc", [fallback])[0].strip() or fallback
    size, err = _parse_int(params.get("size", [64])[0], 64, 16, 512, "size")
    if err:
        return err
    npc = ctx.world_server.npcs.get(name, {"name": name, "role": "Habitante"})
    return "__svg__", generate_npc_avatar_svg(npc, size=size), 200


def _get_location_image(ctx: APIContext, params: Dict[str, Any]):
    fallback_loc = _default_loc(ctx.world_server)
    loc_id = _parse_str(params.get("id", [fallback_loc])[0], fallback_loc).lower()
    size, err = _parse_int(params.get("size", [36])[0], 36, 16, 512, "size")
    if err:
        return err
    loc = ctx.world_server.locations.get(loc_id)
    loc_dict = asdict(loc) if loc else {"id": loc_id, "name": loc_id}
    return "__svg__", generate_location_badge_svg(loc_dict, size=size), 200


def _get_location(ctx: APIContext, params: Dict[str, Any]):
    fallback_loc = _default_loc(ctx.world_server)
    loc_id = params.get("id", [fallback_loc])[0] or fallback_loc
    return ctx.world_server.get_location_details(loc_id), 200


def _get_npcs(ctx: APIContext, params: Dict[str, Any]):
    q = params.get("q", [""])[0].lower()
    results = []
    for name, npc in ctx.world_server.npcs.items():
        summary = f"{name} {npc['role']} {npc['residence_id']} {npc['workplace_id']} {npc['hobby']}".lower()
        if not q or q in summary:
            results.append(npc)
    return {"total": len(results), "npcs": results}, 200


def _get_npc_brain(ctx: APIContext, params: Dict[str, Any]):
    fallback = _default_npc(ctx.world_server)
    name = params.get("name", [fallback])[0].strip() or fallback
    brain_data = ctx.world_server.get_npc_full_brain(name, current_tick=ctx.world_server.chronos.tick)
    if brain_data:
        return brain_data, 200
    return {"error": f"NPC '{name}' no encontrado."}, 404


def _get_npc(ctx: APIContext, params: Dict[str, Any]):
    ws = ctx.world_server
    fallback = _default_npc(ws)
    name = params.get("name", [fallback])[0].strip() or fallback
    npc_data = ws.npcs.get(name)
    if not npc_data:
        return {"error": f"NPC '{name}' no encontrado."}, 404
    agent_obj = ws.active_agents.get(name)
    telem = asdict(MemoryProfiler.profile_agent(agent_obj, current_tick=ws.chronos.tick)) if agent_obj else None
    return {"npc": npc_data, "telemetry": telem}, 200


def _get_memory_profile(ctx: APIContext, params: Dict[str, Any]):
    ws = ctx.world_server
    default_npc = _default_npc(ws)
    name = _parse_str(params.get("npc", [default_npc])[0], default_npc) or default_npc
    agent_obj = ws.get_or_create_full_agent(name)
    if agent_obj is None:
        return {"error": f"NPC '{name}' no encontrado."}, 404
    return asdict(MemoryProfiler.profile_agent(agent_obj, current_tick=ws.chronos.tick)), 200


def _get_memory_audit(ctx: APIContext, params: Dict[str, Any]):
    ws = ctx.world_server
    return PopulationMemoryAudit.audit_population(ws.active_agents, current_tick=ws.chronos.tick), 200


def _get_memory_evolution(ctx: APIContext, params: Dict[str, Any]):
    fallback = _default_npc(ctx.world_server)
    name = params.get("npc", [fallback])[0].strip() or fallback
    ctx.world_server.get_or_create_full_agent(name)
    history = MemoryEvolutionTracker.get_history(name)
    return {"npc": name, "snapshots": [asdict(s) for s in history]}, 200


def _get_plots(ctx: APIContext, params: Dict[str, Any]):
    return {"plots": [asdict(p) for p in ctx.world_server.buildable_plots.values()]}, 200


def _get_memory_as_of(ctx: APIContext, params: Dict[str, Any]):
    fallback = _default_npc(ctx.world_server)
    name = params.get("npc", [fallback])[0].strip() or fallback
    as_of_tick, err = _parse_int(params.get("tick", [0])[0], 0, 0, 10_000_000_000, "tick")
    if err:
        return err
    ag = ctx.world_server.get_or_create_full_agent(name)
    if ag and hasattr(ag.memory, "cortex"):
        facts = ag.memory.cortex.bi_temporal.query_as_of(as_of_tick)
        return {"npc": name, "as_of_tick": as_of_tick, "facts": [asdict(f) for f in facts]}, 200
    return {"error": f"NPC '{name}' no encontrado."}, 404


def _get_market(ctx: APIContext, params: Dict[str, Any]):
    report = ctx.city_market.dump_market_report()
    comms = [asdict(c) for c in ctx.city_market.commodities.values()]
    return {"report": report, "commodities": comms}, 200


def _get_bounties(ctx: APIContext, params: Dict[str, Any]):
    bounties = ctx.multiplayer_engine.generate_emergent_bounties_and_contracts(
        ctx.world_server.active_agents, ctx.city_market
    )
    return {"bounties": bounties}, 200


def _get_seeding_presets(ctx: APIContext, params: Dict[str, Any]):
    return {"presets": CognitiveSeedingEngine.get_available_presets_info()}, 200


def _get_npc_skills(ctx: APIContext, params: Dict[str, Any]):
    fallback = _default_npc(ctx.world_server)
    name = params.get("name", [fallback])[0].strip() or fallback
    ag = ctx.world_server.get_or_create_full_agent(name)
    if ag and hasattr(ag.memory, "cortex") and hasattr(ag.memory.cortex, "skill_library"):
        skills = [asdict(s) for s in ag.memory.cortex.skill_library.skills.values()]
        return {"npc": name, "total_skills": len(skills), "skills": skills}, 200
    return {"npc": name, "total_skills": 0, "skills": []}, 200


def _get_persistence_export(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.export_state_json(city_market=ctx.city_market), 200


def _get_autonomy_status(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.simulation.get_autonomy_telemetry(), 200


def _get_reputation(ctx: APIContext, params: Dict[str, Any]):
    fallback = _default_npc(ctx.world_server)
    npc_name = params.get("npc", [fallback])[0].strip() or fallback
    p_name = params.get("player", ["Aventurero"])[0].strip()
    rep_st = ctx.world_server.get_reputation_status(npc_name, player_name=p_name, city_market=ctx.city_market)
    return rep_st, (404 if "error" in rep_st else 200)


def _get_npc_diary(ctx: APIContext, params: Dict[str, Any]):
    fallback = _default_npc(ctx.world_server)
    npc_name = _parse_str(params.get("name", [fallback])[0], fallback) or fallback
    win, err = _parse_int(params.get("window_ticks", ["96"])[0], 96, 1, 100000, "window_ticks")
    if err:
        return err
    diary_st = ctx.world_server.get_npc_daily_diary(npc_name, window_ticks=win)
    return diary_st, (404 if "error" in diary_st else 200)


def _get_politics(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.get_political_status(city_market=ctx.city_market), 200


def _get_social(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.get_social_overview(), 200


def _get_family(ctx: APIContext, params: Dict[str, Any]):
    fallback = _default_npc(ctx.world_server)
    npc_name = params.get("npc", [fallback])[0].strip() or fallback
    fam = ctx.world_server.get_npc_family_tree(npc_name)
    return fam, (200 if "error" not in fam else 404)


def _get_health_justice(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.get_health_justice_status(), 200


# --- v2 GET ROUTES (Multi-Era, Historia Causal, Continuidad, Ciencia, Multiescala, Reglas DSL) ---

def _get_v2_era(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.get_era_status(), 200


def _get_v2_history(ctx: APIContext, params: Dict[str, Any]):
    wh = ctx.world_server.world_history
    ev_type = params.get("event_type", [None])[0]
    participant = params.get("participant", [None])[0]
    region = params.get("region", [None])[0]
    limit, err = _parse_int(params.get("limit", ["100"])[0], 100, 1, 1000, "limit")
    if err:
        return err
    events = wh.query_events(event_type=ev_type, participant=participant, region=region, limit=limit)
    return {
        "metrics": wh.get_metrics(),
        "events_count": len(events),
        "events": [e.to_dict() for e in events],
    }, 200


def _get_v2_chronicle(ctx: APIContext, params: Dict[str, Any]):
    level = params.get("level", ["global"])[0].strip().lower()
    subject = params.get("subject", [""])[0].strip()
    fmt = params.get("format", ["structured"])[0].strip().lower()
    style = params.get("style", [""])[0].strip().lower() or None
    use_llm = params.get("use_llm", ["false"])[0].strip().lower() in ("1", "true", "yes")
    export_fmt = params.get("export", [""])[0].strip().lower() or None
    format_mode = "narrative" if fmt == "narrative" else "structured"
    ws = ctx.world_server
    hist = ws.historian

    tick_from = 0
    tick_to = None
    if level not in ("biography", "family", "local", "institutional", "technological") or not subject:
        if params.get("tick_from", [""])[0] != "":
            tick_from, err_f = _parse_int(params.get("tick_from", ["0"])[0], 0, 0, 100_000_000, "tick_from")
            if err_f:
                return err_f
        if params.get("tick_to", [""])[0] != "":
            tick_to, err_t = _parse_int(params.get("tick_to", ["0"])[0], 0, 0, 100_000_000, "tick_to")
            if err_t:
                return err_t

    # FASE 1 (con lock fino): compilar crónica determinista y snapshot inmutable de eventos fuente
    with ws.state_lock:
        if level == "biography" and subject:
            chron = hist.generate_biography(subject, format_mode=format_mode, style=style, use_llm=False)
        elif level == "family" and subject:
            chron = hist.generate_family_history(subject, format_mode=format_mode, style=style, use_llm=False)
        elif level == "local" and subject:
            chron = hist.generate_local_history(subject, format_mode=format_mode, style=style, use_llm=False)
        elif level == "institutional" and subject:
            chron = hist.generate_institutional_history(subject, format_mode=format_mode, style=style, use_llm=False)
        elif level == "technological":
            chron = hist.generate_technological_history(tech_id=subject or None, format_mode=format_mode, style=style, use_llm=False)
        else:
            chron = hist.generate_global_chronicle(
                tick_from=tick_from, tick_to=tick_to, format_mode=format_mode, style=style, use_llm=False
            )
        events_snap = []
        if use_llm:
            wh = ws.world_history
            for ent in (chron.get("entries") or []):
                ev_obj = wh.get_event(ent.get("event_id", ""))
                if ev_obj is not None:
                    events_snap.append(ev_obj)

    # FASE 2 (sin retener state_lock durante E/S de red hacia LM Studio — H4)
    if use_llm and events_snap:
        chron = hist.polish_chronicle_unlocked(chron, events_snap)

    if export_fmt in ("markdown", "md", "html", "htm", "json"):
        exp = hist.export_chronicle(chron, export_format=export_fmt)
        safe_subj = "".join(ch if ch.isalnum() or ch in ("-", "_") else "_" for ch in str(chron.get("subject", "mundo"))[:36]).strip("_") or "mundo"
        chron = {
            **chron,
            "export": {
                **exp,
                "filename": f"cronica_{chron.get('level', 'global')}_{safe_subj}{exp['extension']}",
            },
        }
    return chron, 200


def _get_v2_historian_catalog(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.historian.get_subject_catalog(), 200


def _get_v2_historian_event(ctx: APIContext, params: Dict[str, Any]):
    ev_id = params.get("event_id", [""])[0].strip()
    if not ev_id:
        return {"success": False, "error": "Falta parámetro obligatorio 'event_id'."}, 400
    export_fmt = params.get("export", [""])[0].strip().lower() or None
    hist = ctx.world_server.historian
    dossier = hist.reconstruct_event_dossier(ev_id)
    if not dossier.get("success"):
        return dossier, 404
    if export_fmt in ("markdown", "md", "html", "htm", "json"):
        exp = hist.export_event_dossier(dossier, export_format=export_fmt)
        dossier = {
            **dossier,
            "export": {
                **exp,
                "filename": f"expediente_{ev_id}{exp['extension']}",
            },
        }
    return dossier, 200


def _get_v2_pfc_metrics(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.historian.compute_pfc_history_metrics(), 200


def _get_v2_continuity(ctx: APIContext, params: Dict[str, Any]):
    cont = ctx.world_server.continuity
    return {
        "institutions_count": len(cont.institutions),
        "documents_count": len(cont.documents),
        "cultural_practices_count": len(cont.cultural_practices),
        "lost_knowledge_count": len(cont.lost_knowledge_records),
        "state": cont.to_dict(),
    }, 200


def _get_v2_science(ctx: APIContext, params: Dict[str, Any]):
    sci = ctx.world_server.science
    drv = getattr(getattr(ctx.world_server, "simulation", None), "science_driver", None)
    return {
        "metrics": sci.get_metrics(),
        "autonomy_driver": drv.to_dict() if (drv is not None and hasattr(drv, "to_dict")) else {},
        "emergent_materials": [asdict(m) for m in sci.physics.materials.values() if m.is_emergent],
        "technologies": [t.to_dict() for t in sci.technologies.values()],
        "investigations_count": len(sci.investigations),
        "hypotheses_count": len(sci.hypotheses),
        "trials_count": len(sci.trials),
    }, 200


def _get_v2_multiscale(ctx: APIContext, params: Dict[str, Any]):
    ws = ctx.world_server
    out = ws.multiscale.get_summary()
    target_era = _parse_str(params.get("target_era", [None])[0], "")
    if target_era:
        from core.era_engine import EraRegistry
        valid_eras = set(EraRegistry.list_era_ids())
        if target_era not in valid_eras:
            return {"success": False, "error": f"Época destino desconocida: '{target_era}'. Válidas: {sorted(valid_eras)}"}, 400
        out["era_transition_readiness"] = ws.era_transitions.evaluate_transition_readiness(ws, target_era)
    return out, 200


def _get_v2_rules(ctx: APIContext, params: Dict[str, Any]):
    ws = ctx.world_server
    return {
        "model_version": ws.science.physics.model_version,
        "active_modifiers_count": len(ws.science.physics.active_rule_modifiers),
        "state": ws.rule_extensions.to_dict(),
    }, 200


def _get_v2_societies(ctx: APIContext, params: Dict[str, Any]):
    return ctx.world_server.multi_society.get_overview(), 200


def _get_v2_worlds(ctx: APIContext, params: Dict[str, Any]):
    from core.era_engine import EraRegistry
    ws = ctx.world_server
    return {
        "active_scenario_id": ws.scenario.scenario_id,
        "active_era_id": ws.era_package.era_id,
        "active_society_id": getattr(ws.scenario, "society_id", None),
        "worlds": EraRegistry.list_worlds_summary(),
    }, 200


def _get_v2_experiments(ctx: APIContext, params: Dict[str, Any]):
    from experiments.v2_experiments import V2ComparativeExperimentSuite
    return V2ComparativeExperimentSuite.run_all_v2_experiments(), 200


def _get_v2_compare_seeds(ctx: APIContext, params: Dict[str, Any]):
    from core.services.era_world_service import compare_civilization_seeds
    from core.era_engine import EraRegistry
    era_id = str(params.get("era_id", ["antiquity_100ce"])[0]).strip()
    valid_eras = set(EraRegistry.list_era_ids())
    if era_id not in valid_eras:
        return {"success": False, "error": f"Época desconocida: '{era_id}'. Válidas: {sorted(valid_eras)}"}, 400
    seed_a, err_a = _parse_int(params.get("seed_a", ["101"])[0], 101, 0, 10_000_000, "seed_a")
    if err_a:
        return err_a
    seed_b, err_b = _parse_int(params.get("seed_b", ["202"])[0], 202, 0, 10_000_000, "seed_b")
    if err_b:
        return err_b
    decades, err_d = _parse_int(params.get("decades", ["5"])[0], 5, 1, 20, "decades")
    if err_d:
        return err_d
    return compare_civilization_seeds(era_id=era_id, seed_a=seed_a, seed_b=seed_b, decades=decades), 200


def build_v2_stream_event(ws: Any) -> Dict[str, Any]:
    """Construye un paquete compacto de telemetría viva para streaming SSE (/api/v2/stream)."""
    techs = list(ws.science.technologies.values()) if hasattr(ws, "science") else []
    latest_tech = techs[-1] if techs else None
    hist_evs = list(ws.world_history.events.values()) if hasattr(ws, "world_history") else []
    latest_ev = hist_evs[-1] if hist_evs else None
    drv = getattr(getattr(ws, "simulation", None), "science_driver", None)
    return {
        "tick": ws.chronos.tick,
        "calendar_year": ws.chronos.calendar_year,
        "formatted_year": ws.chronos.formatted_calendar_year,
        "era_id": ws.era_package.era_id,
        "population": len(ws.npcs),
        "emergent_materials_count": sum(1 for m in ws.science.physics.materials.values() if m.is_emergent) if hasattr(ws, "science") else 0,
        "technologies_count": len(techs),
        "latest_tech": {"name": latest_tech.name, "version": latest_tech.version, "maturity": latest_tech.maturity} if latest_tech else None,
        "latest_event": {"year": latest_ev.calendar_year, "type": latest_ev.event_type, "summary": latest_ev.action_summary} if latest_ev else None,
        "autonomy_inventions": getattr(drv, "autonomous_inventions_count", 0),
    }


def stream_v2_sse(handler: Any, world_server: Any, state_lock: Any, params: Dict[str, Any]):
    """Emite eventos Server-Sent Events (SSE) en tiempo real con cupo concurrente acotado y CORS configurable."""
    max_events, err_m = _parse_int(params.get("max_events", ["0"])[0], 0, 0, 1000, "max_events")
    if err_m:
        handler._emit_route_result(err_m)
        return
    interval_ms, err_i = _parse_int(params.get("interval_ms", ["2000"])[0], 2000, 50, 30000, "interval_ms")
    if err_i:
        handler._emit_route_result(err_i)
        return
    if not _SSE_SEMAPHORE.acquire(blocking=False):
        handler._emit_route_result(({"error": f"Límite de conexiones SSE simultáneas alcanzado ({MAX_CONCURRENT_SSE})."}, 429))
        return

    cors_origin = os.environ.get("NPC_CORS_ORIGIN", "*")
    try:
        handler.send_response(200)
        handler.send_header("Content-Type", "text/event-stream; charset=utf-8")
        handler.send_header("Cache-Control", "no-cache")
        handler.send_header("Connection", "close" if max_events > 0 else "keep-alive")
        handler.send_header("Access-Control-Allow-Origin", cors_origin)
        handler.end_headers()
        if max_events > 0:
            handler.close_connection = True

        sent = 0
        while True:
            with state_lock:
                payload = build_v2_stream_event(world_server)
            chunk = f"event: v2_state\ndata: {json.dumps(payload, ensure_ascii=False)}\n\n".encode("utf-8")
            try:
                handler.wfile.write(chunk)
                handler.wfile.flush()
            except (BrokenPipeError, ConnectionResetError, OSError):
                break
            sent += 1
            if max_events > 0 and sent >= max_events:
                break
            time.sleep(interval_ms / 1000.0)
    finally:
        _SSE_SEMAPHORE.release()


GET_LOCKED_ROUTES: Dict[str, Callable[[APIContext, Dict[str, Any]], Tuple]] = {
    "/api/status": _get_status,
    "/api/simulation/status": _get_simulation_status,
    "/api/simulation/events": _get_simulation_events,
    "/api/world": _get_world,
    "/api/spatial/map": _get_spatial_map,
    "/api/spatial/transit": _get_spatial_transit,
    "/api/locations": _get_locations,
    "/api/avatar": _get_avatar,
    "/api/location/image": _get_location_image,
    "/api/location": _get_location,
    "/api/npcs": _get_npcs,
    "/api/npc/brain": _get_npc_brain,
    "/api/npc": _get_npc,
    "/api/memory/profile": _get_memory_profile,
    "/api/memory/audit": _get_memory_audit,
    "/api/memory/evolution": _get_memory_evolution,
    "/api/plots": _get_plots,
    "/api/memory/as_of": _get_memory_as_of,
    "/api/market": _get_market,
    "/api/bounties": _get_bounties,
    "/api/npc/seeding_presets": _get_seeding_presets,
    "/api/npc/skills": _get_npc_skills,
    "/api/persistence/export": _get_persistence_export,
    "/api/autonomy/status": _get_autonomy_status,
    "/api/reputation": _get_reputation,
    "/api/npc/diary": _get_npc_diary,
    "/api/politics": _get_politics,
    "/api/social": _get_social,
    "/api/family": _get_family,
    "/api/health_justice": _get_health_justice,
}

GET_V2_UNLOCKED_ROUTES: Dict[str, Callable[[APIContext, Dict[str, Any]], Tuple]] = {
    "/api/v2/experiments/run": _get_v2_experiments,
    "/api/v2/compare_seeds": _get_v2_compare_seeds,
}

GET_V2_LOCKED_ROUTES: Dict[str, Callable[[APIContext, Dict[str, Any]], Tuple]] = {
    "/api/v2/era": _get_v2_era,
    "/api/v2/worlds": _get_v2_worlds,
    "/api/v2/history": _get_v2_history,
    "/api/v2/chronicle": _get_v2_chronicle,
    "/api/v2/historian/catalog": _get_v2_historian_catalog,
    "/api/v2/historian/event": _get_v2_historian_event,
    "/api/v2/pfc_metrics": _get_v2_pfc_metrics,
    "/api/v2/continuity": _get_v2_continuity,
    "/api/v2/science": _get_v2_science,
    "/api/v2/multiscale": _get_v2_multiscale,
    "/api/v2/rules": _get_v2_rules,
    "/api/v2/societies": _get_v2_societies,
}


# =============================================================================
# 3. POST UNLOCKED ROUTES (Chat con lock fino interno + operaciones LLM local)
# =============================================================================

def _post_chat_say(ctx: APIContext, data: Dict[str, Any]):
    loc_id = _parse_str(data.get("location_id"), "")
    if not loc_id:
        with ctx.world_server.state_lock:
            loc_id = _default_loc(ctx.world_server)
    return ctx.world_server.broadcast_general_room_chat(
        loc_id,
        _parse_str(data.get("player_name"), "Aventurero") or "Aventurero",
        _parse_str(data.get("message"), "Hola") or "Hola",
    ), 200


def _post_chat_whisper(ctx: APIContext, data: Dict[str, Any]):
    npc_name = _parse_str(data.get("npc_name"), "")
    if not npc_name:
        with ctx.world_server.state_lock:
            npc_name = _default_npc(ctx.world_server)
    return ctx.world_server.whisper_direct_npc_chat(
        npc_name,
        _parse_str(data.get("player_name"), "Aventurero") or "Aventurero",
        _parse_str(data.get("message"), "Hola...") or "Hola...",
    ), 200


def _post_llm_config(ctx: APIContext, data: Dict[str, Any]):
    llm = ctx.world_server.llm_client
    endpoint = _parse_str(data.get("endpoint_url"), "")
    model = _parse_str(data.get("model_name"), "") or None
    fast_model = _parse_str(data.get("fast_model_name"), "") if data.get("fast_model_name") is not None else None
    r_mode = _parse_str(data.get("routing_mode"), "") or None
    if endpoint:
        valid_ep, ep_err = _validate_llm_endpoint_url(endpoint)
        if ep_err:
            return {"success": False, "error": ep_err}, 400
        with getattr(llm, "_lock", ctx.world_server.state_lock):
            llm.endpoint_url = valid_ep
    if model or fast_model is not None or r_mode:
        llm.configure_router(primary_model=model, fast_model=fast_model, routing_mode=r_mode)
    llm.enable_local_llm = True
    return llm.check_server_status(force_refresh=True), 200


def _post_llm_router(ctx: APIContext, data: Dict[str, Any]):
    p_mod = _parse_str(data.get("primary_model"), "") or None
    f_mod = _parse_str(data.get("fast_model"), "") if data.get("fast_model") is not None else None
    r_mod = _parse_str(data.get("routing_mode"), "") or None
    return ctx.world_server.llm_client.configure_router(
        primary_model=p_mod,
        fast_model=f_mod,
        routing_mode=r_mod,
    ), 200


def _post_llm_select(ctx: APIContext, data: Dict[str, Any]):
    return ctx.world_server.llm_client.select_model(_parse_str(data.get("model_id"), "")), 200


def _post_llm_benchmark(ctx: APIContext, data: Dict[str, Any]):
    llm = ctx.world_server.llm_client
    model_id = _parse_str(data.get("model_id"), "") or None
    prompt = _parse_str(data.get("prompt"), "Un vecino te saluda cordialmente y te pide consejo sobre el día.")
    if data.get("compare_dual"):
        return llm.run_dual_model_benchmark(test_prompt=prompt), 200
    return llm.run_model_benchmark_test(model_id=model_id, test_prompt=prompt), 200


def _post_llm_query(ctx: APIContext, data: Dict[str, Any]):
    return ctx.world_server.llm_client.test_direct_query(
        prompt=_parse_str(data.get("prompt"), "Hola, ¿estás funcionando correctamente?"),
        system_override=_parse_str(data.get("system_prompt"), "") or None,
        model_id=_parse_str(data.get("model_id"), "") or None,
    ), 200


POST_UNLOCKED_ROUTES: Dict[str, Callable[[APIContext, Dict[str, Any]], Tuple]] = {
    "/api/chat/say": _post_chat_say,
    "/api/chat/whisper": _post_chat_whisper,
    "/api/llm/config": _post_llm_config,
    "/api/llm/router": _post_llm_router,
    "/api/llm/select": _post_llm_select,
    "/api/llm/benchmark": _post_llm_benchmark,
    "/api/llm/query": _post_llm_query,
}


# =============================================================================
# 4. POST LOCKED ROUTES (Mutaciones de estado del mundo y persistencia)
# =============================================================================

def _post_entry(ctx: APIContext, data: Dict[str, Any]):
    default_loc = _default_loc(ctx.world_server)
    from_loc = _parse_str(data.get("from_location_id") or data.get("current_location_id"), "") or None
    return ctx.world_server.request_entry_permission(
        _parse_str(data.get("location_id"), default_loc) or default_loc,
        _parse_str(data.get("player_name"), "Aventurero") or "Aventurero",
        from_location_id=from_loc,
    ), 200


def _post_build(ctx: APIContext, data: Dict[str, Any]):
    wood, err_w = _parse_int(data.get("wood", 0), 0, 0, 10000, "wood")
    if err_w:
        return err_w
    stone, err_s = _parse_int(data.get("stone", 0), 0, 0, 10000, "stone")
    if err_s:
        return err_s
    return ctx.world_server.contribute_to_buildable_plot(
        _parse_str(data.get("plot_id"), "") or None,
        _parse_str(data.get("builder_name"), "Aventurero") or "Aventurero",
        wood,
        stone,
        _parse_str(data.get("building_name"), "Taller Comunal") or "Taller Comunal",
    ), 200


def _post_tick(ctx: APIContext, data: Dict[str, Any]):
    ws = ctx.world_server
    steps, err = _parse_int(data.get("steps", data.get("ticks", 1)), 1, 1, 500, "steps")
    if err:
        return err
    sim_res = ws.advance_simulation(steps)
    cur_tick = ws.chronos.tick
    mkt_climate = ws.step_market_with_climate_and_politics(ctx.city_market, elapsed_ticks=steps)
    for _, ag in list(ws.active_agents.items()):
        MemoryProfiler.profile_agent(ag, current_tick=cur_tick)
    return {
        "current_tick": cur_tick,
        "time_str": ws.chronos.formatted_time,
        "chronos": ws.chronos.get_atmospheric_state(),
        "market_climate": mkt_climate,
        "message": f"Avanzaron {steps} ticks en la simulación autónoma.",
        "simulation": sim_res,
    }, 200


def _post_simulation_step(ctx: APIContext, data: Dict[str, Any]):
    ws = ctx.world_server
    steps, err = _parse_int(data.get("steps", data.get("ticks", 1)), 1, 1, 500, "steps")
    if err:
        return err
    sim_res = ws.advance_simulation(steps)
    sim_res["market_climate"] = ws.step_market_with_climate_and_politics(ctx.city_market, elapsed_ticks=steps)
    artisan_batches = []
    for ag in list(ws.active_agents.values()):
        artisan_batches.extend(
            EmergentEconomyEngine.execute_npc_autonomous_production(ag, ctx.city_market, current_tick=ws.chronos.tick)
        )
    if artisan_batches:
        sim_res["artisan_production"] = artisan_batches
    return sim_res, 200


def _post_sleep(ctx: APIContext, data: Dict[str, Any]):
    ws = ctx.world_server
    default_npc = _default_npc(ws)
    npc_name = _parse_str(data.get("npc_name"), default_npc) or default_npc
    ag = ws.get_or_create_full_agent(npc_name)
    if not ag:
        return {"error": f"NPC '{npc_name}' no encontrado."}, 404
    cur_tick = ws.chronos.tick
    res = ag.sleep_cycle(current_tick=cur_tick, llm_client=ws.llm_client)
    t = MemoryProfiler.profile_agent(ag, current_tick=cur_tick)
    return {"success": True, "sleep_result": res, "telemetry": asdict(t)}, 200


def _post_memory_search(ctx: APIContext, data: Dict[str, Any]):
    top_k, err_k = _parse_int(data.get("top_k", 5), 5, 1, 50, "top_k")
    if err_k:
        return err_k
    mf = data.get("modal_filter")
    if mf is not None and not isinstance(mf, list):
        return {"success": False, "error": "Parámetro 'modal_filter' debe ser una lista o null."}, 400
    default_npc = _default_npc(ctx.world_server)
    return ctx.world_server.search_npc_memory(
        _parse_str(data.get("npc_name"), default_npc) or default_npc,
        _parse_str(data.get("query"), ""),
        top_k=top_k,
        modal_filter=mf,
    ), 200


def _post_core_rewrite(ctx: APIContext, data: Dict[str, Any]):
    default_npc = _default_npc(ctx.world_server)
    npc_name = _parse_str(data.get("npc_name"), default_npc) or default_npc
    ag = ctx.world_server.get_or_create_full_agent(npc_name)
    if ag and hasattr(ag.memory, "cortex"):
        res = ag.memory.cortex.core_memory.rewrite(
            _parse_str(data.get("label"), "persona") or "persona",
            _parse_str(data.get("new_value"), ""),
        )
        return {"success": True, "result": res}, 200
    return {"error": f"NPC '{npc_name}' o memoria no encontrada."}, 404


def _post_core_append(ctx: APIContext, data: Dict[str, Any]):
    default_npc = _default_npc(ctx.world_server)
    npc_name = _parse_str(data.get("npc_name"), default_npc) or default_npc
    ag = ctx.world_server.get_or_create_full_agent(npc_name)
    if ag and hasattr(ag.memory, "cortex"):
        res = ag.memory.cortex.core_memory.append(
            _parse_str(data.get("label"), "human") or "human",
            _parse_str(data.get("content"), ""),
        )
        return {"success": True, "result": res}, 200
    return {"error": f"NPC '{npc_name}' o memoria no encontrada."}, 404


def _post_fact_assert(ctx: APIContext, data: Dict[str, Any]):
    ws = ctx.world_server
    tick_val, err_t = _parse_int(data.get("tick", ws.chronos.tick), ws.chronos.tick, 0, 10_000_000_000, "tick")
    if err_t:
        return err_t
    conf_val, err_c = _parse_float(data.get("confidence", 0.95), 0.95, 0.0, 1.0, "confidence")
    if err_c:
        return err_c
    default_npc = _default_npc(ws)
    npc_name = _parse_str(data.get("npc_name"), default_npc) or default_npc
    ag = ws.get_or_create_full_agent(npc_name)
    if ag and hasattr(ag.memory, "cortex"):
        f_res = ag.memory.cortex.bi_temporal.assert_fact(
            subject=_parse_str(data.get("subject"), ""),
            predicate=_parse_str(data.get("predicate"), ""),
            object_value=_parse_str(data.get("object_value"), ""),
            tick=tick_val,
            source_type=_parse_str(data.get("source_type"), "direct_observation") or "direct_observation",
            confidence=conf_val,
        )
        return {"success": True, "fact": asdict(f_res)}, 200
    return {"error": f"NPC '{npc_name}' o memoria no encontrada."}, 404


def _post_read_book(ctx: APIContext, data: Dict[str, Any]):
    ws = ctx.world_server
    tick_val, err_t = _parse_int(data.get("tick", ws.chronos.tick), ws.chronos.tick, 0, 10_000_000_000, "tick")
    if err_t:
        return err_t
    default_npc = _default_npc(ws)
    npc_name = _parse_str(data.get("npc_name"), default_npc) or default_npc
    res = ws.ingest_treatise_and_update_offer(
        npc_name=npc_name,
        book_title=_parse_str(data.get("book_title"), "Compendio Técnico"),
        author=_parse_str(data.get("author"), "Autor Anónimo"),
        raw_text=_parse_str(data.get("raw_text"), ""),
        category=_parse_str(data.get("category"), "oficio"),
        city_market=ctx.city_market,
        tick_override=tick_val,
    )
    if res.get("success"):
        return res, 200
    return {"error": res.get("error", f"NPC '{npc_name}' o Córtex no encontrado.")}, 404


def _post_inject_memory(ctx: APIContext, data: Dict[str, Any]):
    try:
        default_npc = _default_npc(ctx.world_server)
        res = ctx.world_server.inject_npc_cognitive_memory(
            npc_name=_parse_str(data.get("npc_name"), default_npc) or default_npc,
            preset_id=_parse_str(data.get("preset_id"), "") or None,
            custom_data=data.get("custom_data") if isinstance(data.get("custom_data"), dict) else None,
        )
        return res, 200
    except Exception as ex:
        return {"error": str(ex)}, 400


def _post_social_diffuse(ctx: APIContext, data: Dict[str, Any]):
    events = ctx.world_server.diffuse_social_knowledge(location_id=data.get("location_id"))
    return {"success": True, "total_diffusions": len(events), "events": events}, 200


def _post_persistence_save(ctx: APIContext, data: Dict[str, Any]):
    try:
        db_path = ctx.resolve_safe_path(data.get("db_path"), (".db", ".sqlite", ".sqlite3"))
    except ValueError as ve:
        return {"error": str(ve)}, 400
    return ctx.world_server.save_state(db_path=db_path, city_market=ctx.city_market), 200


def _post_persistence_load(ctx: APIContext, data: Dict[str, Any]):
    try:
        db_path = ctx.resolve_safe_path(data.get("db_path"), (".db", ".sqlite", ".sqlite3"))
    except ValueError as ve:
        return {"error": str(ve)}, 400
    return ctx.world_server.load_state(db_path=db_path, city_market=ctx.city_market), 200


def _post_persistence_export(ctx: APIContext, data: Dict[str, Any]):
    try:
        out_path = ctx.resolve_safe_path(data.get("output_path"), (".json",))
    except ValueError as ve:
        return {"error": str(ve)}, 400
    return ctx.world_server.export_state_json(output_path=out_path, city_market=ctx.city_market), 200


def _post_reputation_deed(ctx: APIContext, data: Dict[str, Any]):
    silver_amt, err_s = _parse_float(data.get("silver_amount", 0.0), 0.0, 0.0, 1_000_000.0, "silver_amount")
    if err_s:
        return err_s
    default_npc = _default_npc(ctx.world_server)
    res = ctx.world_server.record_reputation_deed(
        npc_name=_parse_str(data.get("npc_name"), default_npc) or default_npc,
        player_name=_parse_str(data.get("player_name"), "Aventurero") or "Aventurero",
        deed_type=_parse_str(data.get("deed_type"), "help_aid") or "help_aid",
        description=_parse_str(data.get("description"), "Acción del jugador en la comunidad"),
        silver_amount=silver_amt,
    )
    return res, (200 if res.get("success") else 404)


def _post_trade_buy(ctx: APIContext, data: Dict[str, Any]):
    qty, err_q = _parse_float(data.get("quantity", 1.0), 1.0, 0.01, 10000.0, "quantity")
    if err_q:
        return err_q
    funds, err_f = _parse_float(data.get("player_funds", 999.0), 999.0, 0.0, 1_000_000.0, "player_funds")
    if err_f:
        return err_f
    default_npc = _default_npc(ctx.world_server)
    default_comm = _default_commodity(ctx)
    return ctx.world_server.execute_player_trade(
        npc_name=_parse_str(data.get("npc_name"), default_npc) or default_npc,
        player_name=_parse_str(data.get("player_name"), "Aventurero") or "Aventurero",
        commodity_id=_parse_str(data.get("commodity_id"), default_comm) or default_comm,
        quantity=qty,
        city_market=ctx.city_market,
        player_funds=funds,
    ), 200


def _post_politics_assembly(ctx: APIContext, data: Dict[str, Any]):
    res = ctx.world_server.trigger_civic_assembly(
        proposer_name=_parse_str(data.get("proposer_name"), "") or None,
        forced_type=_parse_str(data.get("motion_type"), "") or None,
        target_entity=_parse_str(data.get("target_entity"), "") or None,
        city_market=ctx.city_market,
    )
    return res, (200 if res.get("success") else 400)


def _post_agency_execute(ctx: APIContext, data: Dict[str, Any]):
    raw_params = data.get("params")
    if raw_params is not None and not isinstance(raw_params, dict):
        return {"success": False, "error": "Parámetro 'params' debe ser un objeto JSON (dict)."}, 400
    default_npc = _default_npc(ctx.world_server)
    res = ctx.world_server.execute_npc_agency_tool(
        npc_name=_parse_str(data.get("npc_name"), default_npc) or default_npc,
        tool_name=_parse_str(data.get("tool_name"), "TRADE_WITH_NPC") or "TRADE_WITH_NPC",
        params=raw_params or {},
        city_market=ctx.city_market,
    )
    return res, (200 if res.get("success") else 400)


def _post_social_marry(ctx: APIContext, data: Dict[str, Any]):
    res = ctx.world_server.trigger_marriage(_parse_str(data.get("name_a"), ""), _parse_str(data.get("name_b"), ""))
    return res, (200 if res.get("success") else 400)


def _post_social_conceive(ctx: APIContext, data: Dict[str, Any]):
    res = ctx.world_server.trigger_conception(
        _parse_str(data.get("mother_name"), ""),
        _parse_str(data.get("father_name"), ""),
        allow_extramarital=bool(data.get("allow_extramarital", False)),
    )
    return res, (200 if res.get("success") else 400)


def _post_social_affair(ctx: APIContext, data: Dict[str, Any]):
    res = ctx.world_server.trigger_extramarital_affair(_parse_str(data.get("name_a"), ""), _parse_str(data.get("name_b"), ""))
    return res, (200 if res.get("success") else 400)


def _post_social_expose(ctx: APIContext, data: Dict[str, Any]):
    res = ctx.world_server.trigger_expose_affair(
        _parse_str(data.get("affair_id"), ""),
        _parse_str(data.get("discoverer_name"), ""),
        witness_name=_parse_str(data.get("witness_name"), "") or None,
    )
    return res, (200 if res.get("success") else 400)


def _post_social_mentor(ctx: APIContext, data: Dict[str, Any]):
    res = ctx.world_server.trigger_mentorship(_parse_str(data.get("mentor_name"), ""), _parse_str(data.get("apprentice_name"), ""))
    return res, (200 if res.get("success") else 400)


def _post_social_demography(ctx: APIContext, data: Dict[str, Any]):
    max_pop = data.get("max_population")
    if max_pop is not None and max_pop != "":
        max_pop, err_mp = _parse_int(max_pop, 260, 10, 5000, "max_population")
        if err_mp:
            return err_mp
    else:
        max_pop = None
    mode = _parse_str(data.get("mode"), "") or None
    res = ctx.world_server.configure_demography(
        mode=mode,
        mortality_enabled=data.get("mortality_enabled") if isinstance(data.get("mortality_enabled"), bool) else None,
        max_population=max_pop,
    )
    return res, 200


def _post_health_outbreak(ctx: APIContext, data: Dict[str, Any]):
    default_npc = _default_npc(ctx.world_server)
    res = ctx.world_server.trigger_health_ailment(
        _parse_str(data.get("npc_name"), default_npc) or default_npc,
        ailment_type=_parse_str(data.get("ailment_type"), "fiebre_estacional") or "fiebre_estacional",
        cause=_parse_str(data.get("cause"), "brote estacional") or "brote estacional",
    )
    return res, (200 if res.get("success") else 400)


def _post_health_treat(ctx: APIContext, data: Dict[str, Any]):
    default_npc = _default_npc(ctx.world_server)
    default_healer = _default_healer(ctx.world_server)
    res = ctx.world_server.trigger_healer_treatment(
        _parse_str(data.get("healer_name"), default_healer) or default_healer,
        _parse_str(data.get("patient_name"), default_npc) or default_npc,
    )
    return res, (200 if res.get("success") else 400)


def _post_justice_report(ctx: APIContext, data: Dict[str, Any]):
    default_loc = _default_loc(ctx.world_server)
    default_offender = _default_npc(ctx.world_server, idx=0)
    default_victim = _default_npc(ctx.world_server, idx=1)
    res = ctx.world_server.report_crime_incident(
        _parse_str(data.get("offender_name"), default_offender) or default_offender,
        _parse_str(data.get("victim_name"), default_victim) or default_victim,
        _parse_str(data.get("crime_type"), "fraude_comercial") or "fraude_comercial",
        _parse_str(data.get("location_id"), default_loc) or default_loc,
        _parse_str(data.get("description"), "Denuncia vecinal registrada."),
    )
    return res, (200 if res.get("success") else 400)


def _post_justice_enforce(ctx: APIContext, data: Dict[str, Any]):
    default_guard = _default_guard(ctx.world_server)
    res = ctx.world_server.enforce_justice_incident(
        _parse_str(data.get("guard_name"), default_guard) or default_guard,
        _parse_str(data.get("incident_id"), ""),
    )
    return res, (200 if res.get("success") else 400)


# --- v2 POST ROUTES ---

def _post_v2_era_switch(ctx: APIContext, data: Dict[str, Any]):
    from core.era_engine import EraRegistry
    ws = ctx.world_server
    target_era = _parse_str(data.get("target_era_id"), "")
    if not target_era:
        return {"success": False, "error": "Falta 'target_era_id'."}, 400
    valid_eras = set(EraRegistry.list_era_ids())
    if target_era not in valid_eras:
        return {"success": False, "error": f"Época desconocida: '{target_era}'. Válidas: {sorted(valid_eras)}"}, 400
    choice = _parse_str(data.get("societal_choice"), "")
    reason = _parse_str(data.get("reason"), "api_v2_transition") or "api_v2_transition"
    if choice == "auto":
        res = ws.era_transitions.deliberate_era_transition_autonomously(ws, target_era, reason=reason)
        return res, (200 if res.get("success") else 400)
    if choice:
        res = ws.era_transitions.enact_or_defer_transition(
            ws, target_era, societal_choice=choice,
            reason=reason, force_override=bool(data.get("force", False)),
        )
        return res, (200 if res.get("success") else 400)
    res = ws.switch_era(target_era, force=bool(data.get("force", False)), reason=reason)
    return res, (200 if res.get("success") else 400)


def _post_v2_world_reset(ctx: APIContext, data: Dict[str, Any]):
    from core.era_engine import EraRegistry
    from core.services.era_world_service import reset_world_to_era
    target_era = _parse_str(data.get("era_id", data.get("target_era_id")), "") or None
    scenario_id = _parse_str(data.get("scenario_id", data.get("world_id")), "") or None
    if not target_era and not scenario_id:
        return {"success": False, "error": "Falta 'era_id' o 'scenario_id'."}, 400
    if target_era:
        valid_eras = set(EraRegistry.list_era_ids())
        if target_era not in valid_eras:
            return {"success": False, "error": f"Época desconocida: '{target_era}'. Válidas: {sorted(valid_eras)}"}, 400
    if scenario_id:
        valid_scenarios = set(EraRegistry.list_scenario_ids())
        if scenario_id not in valid_scenarios:
            return {"success": False, "error": f"Escenario/mundo desconocido: '{scenario_id}'. Válidos: {sorted(valid_scenarios)}"}, 400
    demo_mode = _parse_str(data.get("demography_mode"), "") or None
    mode_override = _parse_str(data.get("mode"), "") or None
    start_yr = None
    if data.get("start_year") is not None and data.get("start_year") != "":
        start_yr, err_y = _parse_int(data.get("start_year"), 1200, -5000, 10000, "start_year")
        if err_y:
            return err_y
    max_pop = None
    if data.get("max_population") is not None and data.get("max_population") != "":
        max_pop, err_p = _parse_int(data.get("max_population"), 260, 20, 1000, "max_population")
        if err_p:
            return err_p
    seed_val = None
    if data.get("seed") is not None and data.get("seed") != "":
        seed_val, err_s = _parse_int(data.get("seed"), 42, 0, 10_000_000, "seed")
        if err_s:
            return err_s
    try:
        res = reset_world_to_era(
            ctx.world_server, era_id=target_era, scenario_id=scenario_id,
            city_market=ctx.city_market, demography_mode=demo_mode,
            start_year_override=start_yr, mode_override=mode_override,
            max_population=max_pop, world_seed=seed_val,
        )
    except ValueError as ve:
        return {"success": False, "error": str(ve)}, 400
    return res, 200


def _post_v2_science_investigate(ctx: APIContext, data: Dict[str, Any]):
    ws = ctx.world_server
    default_lead = next(iter(ws.npcs.keys()), "Investigador")
    lead = _parse_str(data.get("lead_npc"), default_lead) or default_lead
    loc_id = _parse_str(data.get("location_id"), "") or ws.npcs.get(lead, {}).get("current_location", "world")
    inv = ws.science.start_investigation(
        lead_npc=lead,
        location_id=loc_id,
        observation=_parse_str(data.get("observation"), "Observación experimental registrada."),
        question=_parse_str(data.get("question"), "¿Qué relación causal explica esta observación?"),
        tick=ws.chronos.tick,
        world_server=ws,
    )
    return {"success": True, "investigation": asdict(inv)}, 200


def _post_v2_science_invent(ctx: APIContext, data: Dict[str, Any]):
    ws = ctx.world_server
    op_temp, err_t = _parse_float(data.get("operating_temp_c", 60.0), 60.0, -273.0, 5000.0, "operating_temp_c")
    if err_t:
        return err_t
    raw_comps = data.get("components")
    if raw_comps is None:
        raw_comps = []
    if not isinstance(raw_comps, list) or not all(isinstance(c, dict) for c in raw_comps):
        return {"success": False, "error": "Parámetro 'components' debe ser una lista de objetos."}, 400
    raw_conns = data.get("connections")
    if raw_conns is None:
        raw_conns = []
    if not isinstance(raw_conns, list) or not all(isinstance(c, dict) for c in raw_conns):
        return {"success": False, "error": "Parámetro 'connections' debe ser una lista de objetos."}, 400
    raw_outputs = data.get("outputs")
    if raw_outputs is not None and not isinstance(raw_outputs, dict):
        return {"success": False, "error": "Parámetro 'outputs' debe ser un objeto JSON (dict)."}, 400
    claimed_eff = data.get("claimed_efficiency")
    if claimed_eff is not None and claimed_eff != "":
        claimed_eff, err_eff = _parse_float(claimed_eff, 0.5, 0.0, 100.0, "claimed_efficiency")
        if err_eff:
            return err_eff
    else:
        claimed_eff = None
    default_inv = next(iter(ws.npcs.keys()), "Inventor")
    inventor = _parse_str(data.get("inventor_npc"), default_inv) or default_inv
    loc_id = _parse_str(data.get("location_id"), "") or ws.npcs.get(inventor, {}).get("current_location", "world")
    inv_name = _parse_str(data.get("name"), "Prototipo Experimental") or "Prototipo Experimental"
    res = ws.science.propose_and_validate_invention(
        name=inv_name,
        description=_parse_str(data.get("description"), "Dispositivo propuesto vía API v2."),
        inventor_npc=inventor,
        location_id=loc_id,
        problem_solved=_parse_str(data.get("problem_solved"), "optimizacion_tecnica"),
        components=list(raw_comps),
        connections=list(raw_conns),
        energy_source_id=_parse_str(data.get("energy_source_id"), "fuerza_humana") or "fuerza_humana",
        operating_temp_c=op_temp,
        outputs=dict(raw_outputs or {"product_name": inv_name}),
        tick=ws.chronos.tick,
        claimed_efficiency=claimed_eff,
        secret_guild_id=_parse_str(data.get("secret_guild_id"), "") or None,
        world_server=ws,
    )
    return res, (200 if res.get("success") else 400)


def _post_v2_multiscale_advance(ctx: APIContext, data: Dict[str, Any]):
    ws = ctx.world_server
    scale = str(data.get("scale", "year")).strip().lower()
    max_steps_by_scale = {
        "tick": 500,
        "day": 365,
        "week": 520,
        "month": 240,
        "year": 250,
        "decade": 50,
        "century": 10,
    }
    if scale not in max_steps_by_scale:
        return {"success": False, "error": f"Escala temporal desconocida: '{scale}'. Válidas: {list(max_steps_by_scale.keys())}"}, 400
    max_allowed = max_steps_by_scale[scale]
    steps, err_steps = _parse_int(data.get("steps", 1), 1, 1, max_allowed, "steps")
    if err_steps:
        return err_steps
    seed_raw = data.get("seed")
    seed_val = None
    if seed_raw is not None and seed_raw != "":
        seed_val, err_seed = _parse_int(seed_raw, 42, -10_000_000, 10_000_000, "seed")
        if err_seed:
            return err_seed
    res = ws.multiscale.advance_compressed(
        world_server=ws,
        steps=steps,
        scale=scale,
        stop_on_critical_event=bool(data.get("stop_on_critical_event", False)),
        enable_mortality=data.get("enable_mortality"),
        seed=seed_val,
        enable_autonomous_science=bool(data.get("enable_autonomous_science", True)),
    )
    return res, (200 if res.get("success") else 400)


def _post_v2_rules_propose(ctx: APIContext, data: Dict[str, Any]):
    ws = ctx.world_server
    raw_cond = data.get("condition")
    if raw_cond is not None and not isinstance(raw_cond, dict):
        return {"success": False, "error": "Parámetro 'condition' debe ser un objeto JSON (dict)."}, 400
    raw_eff = data.get("effect")
    if raw_eff is not None and not isinstance(raw_eff, dict):
        return {"success": False, "error": "Parámetro 'effect' debe ser un objeto JSON (dict)."}, 400
    for lf in ("justifying_anomalies", "competing_hypothesis_ids", "supporting_trial_ids"):
        lv = data.get(lf)
        if lv is not None and not isinstance(lv, list):
            return {"success": False, "error": f"Parámetro '{lf}' debe ser una lista."}, 400
    default_prop = next(iter(ws.npcs.keys()), "Investigador")
    rule = ws.rule_extensions.propose_rule_extension(
        name=_parse_str(data.get("name"), "Extensión DSL") or "Extensión DSL",
        domain=_parse_str(data.get("domain"), "material_blend") or "material_blend",
        proposer_npc=_parse_str(data.get("proposer_npc"), default_prop) or default_prop,
        condition=dict(raw_cond or {}),
        effect=dict(raw_eff or {}),
        justifying_anomalies=list(data.get("justifying_anomalies") or []),
        competing_hypothesis_ids=list(data.get("competing_hypothesis_ids") or []),
        supporting_trial_ids=list(data.get("supporting_trial_ids") or []),
        tick=ws.chronos.tick,
    )
    if bool(data.get("validate_now", True)):
        res = ws.rule_extensions.sandbox_validate_and_activate(
            rule.rule_id, ws.science, tick=ws.chronos.tick, world_server=ws
        )
        return res, (200 if res.get("success") else 400)
    return {"success": True, "rule": rule.to_dict()}, 200


def _post_v2_societies_step(ctx: APIContext, data: Dict[str, Any]):
    ws = ctx.world_server
    years, err = _parse_int(data.get("years", 5), 5, 1, 200, "years")
    if err:
        return err
    return ws.multi_society.step_inter_society_cycle(world_server=ws, years=years, tick=ws.chronos.tick), 200


def _post_v2_science_process(ctx: APIContext, data: Dict[str, Any]):
    ws = ctx.world_server
    temp_c, err_t = _parse_float(data.get("ambient_temp_c", 24.0), 24.0, -273.0, 4000.0, "ambient_temp_c")
    if err_t:
        return err_t
    dur, err_d = _parse_int(data.get("duration_ticks", 8), 8, 1, 500, "duration_ticks")
    if err_d:
        return err_d
    raw_inputs = data.get("inputs")
    if raw_inputs is not None and not isinstance(raw_inputs, dict):
        return {"success": False, "error": "Parámetro 'inputs' debe ser un objeto JSON (dict)."}, 400
    res = ws.science.physics.evaluate_process(
        process_type=_parse_str(data.get("process_type"), "fermentacion") or "fermentacion",
        inputs=dict(raw_inputs or {}),
        energy_source_id=_parse_str(data.get("energy_source_id"), "") or None,
        ambient_temp_c=temp_c,
        duration_ticks=dur,
    )
    return res, (200 if res.get("valid") else 400)


POST_LOCKED_ROUTES: Dict[str, Callable[[APIContext, Dict[str, Any]], Tuple]] = {
    "/api/entry": _post_entry,
    "/api/build": _post_build,
    "/api/tick": _post_tick,
    "/api/simulation/step": _post_simulation_step,
    "/api/sleep": _post_sleep,
    "/api/memory/search": _post_memory_search,
    "/api/memory/core/rewrite": _post_core_rewrite,
    "/api/memory/core/append": _post_core_append,
    "/api/memory/fact/assert": _post_fact_assert,
    "/api/npc/read_book": _post_read_book,
    "/api/npc/inject_memory": _post_inject_memory,
    "/api/social/diffuse": _post_social_diffuse,
    "/api/persistence/save": _post_persistence_save,
    "/api/persistence/load": _post_persistence_load,
    "/api/persistence/export": _post_persistence_export,
    "/api/reputation/deed": _post_reputation_deed,
    "/api/trade/buy": _post_trade_buy,
    "/api/politics/assembly": _post_politics_assembly,
    "/api/agency/execute": _post_agency_execute,
    "/api/social/marry": _post_social_marry,
    "/api/social/conceive": _post_social_conceive,
    "/api/social/affair": _post_social_affair,
    "/api/social/expose": _post_social_expose,
    "/api/social/mentor": _post_social_mentor,
    "/api/social/demography": _post_social_demography,
    "/api/health/outbreak": _post_health_outbreak,
    "/api/health/treat": _post_health_treat,
    "/api/justice/report": _post_justice_report,
    "/api/justice/enforce": _post_justice_enforce,
}

def _post_v2_societies_trade(ctx: APIContext, data: Dict[str, Any]):
    ws = ctx.world_server
    soc_id = _parse_str(data.get("society_id"), "")
    if not soc_id and ws.multi_society.societies:
        soc_id = next(iter(ws.multi_society.societies.keys()))
    res = ws.multi_society.execute_inter_society_trade(
        world_server=ws,
        society_id=soc_id,
        action=_parse_str(data.get("action"), "import_specialty").lower() or "import_specialty",
        tech_id=_parse_str(data.get("tech_id"), "") or None,
        tick=ws.chronos.tick,
    )
    return res, (200 if res.get("success") else 400)


def _post_v2_historian_demo(ctx: APIContext, data: Dict[str, Any]):
    """Ejecuta en vivo un guión de demostración auditable del Historiador (`crisis_chain` o `five_generations`)."""
    from core.resource_market import CityResourceMarket
    ws = ctx.world_server
    mkt = ctx.city_market or getattr(ws, "city_market", None)
    if mkt is None:
        mkt = CityResourceMarket(era_package=ws.era_package)
        ws.city_market = mkt
    demo_id = _parse_str(data.get("demo"), "crisis_chain").lower() or "crisis_chain"
    seed_val, err_s = _parse_int(data.get("seed", 2026), 2026, 0, 10_000_000, "seed")
    if err_s:
        return err_s

    if demo_id == "five_generations":
        years, err_y = _parse_int(data.get("years", 125), 125, 25, 200, "years")
        if err_y:
            return err_y
        ms_res = ws.multiscale.advance_compressed(
            ws, steps=years, scale="year", enable_mortality=True, seed=seed_val, enable_autonomous_science=True
        )
        cat = ws.historian.get_subject_catalog()
        deceased_npcs = [n for n in cat["npcs"] if not n["alive"]]
        featured_ancestor = deceased_npcs[0]["id"] if deceased_npcs else (cat["npcs"][0]["id"] if cat["npcs"] else None)
        featured_family = cat["families"][0]["id"] if cat["families"] else None
        featured_event_id = cat["featured_events"][0]["event_id"] if cat["featured_events"] else None
        chron = ws.historian.generate_global_chronicle(style="cronica")
        return {
            "success": True,
            "demo": "five_generations",
            "interval": ms_res.get("interval"),
            "featured_ancestor": featured_ancestor,
            "featured_family": featured_family,
            "featured_event_id": featured_event_id,
            "dossier": ws.historian.reconstruct_event_dossier(featured_event_id) if featured_event_id else None,
            "chronicle": chron,
            "catalog": cat,
            "pfc_metrics": ws.historian.compute_pfc_history_metrics(),
        }, 200

    # Demo por defecto: `crisis_chain` (Prueba de Acontecimiento PFC §18.2: tormenta -> escasez -> ley -> rumor comercial)
    topo = getattr(ws, "topology", None)
    hub_id = getattr(topo, "hub_biome_id", "valle")
    supply_biome = next((b for b in getattr(topo, "biomes", {}).keys() if b != hub_id), hub_id)
    ws.chronos.biome_weathers[supply_biome] = "tormenta"
    ws.chronos.tick += max(24, int(getattr(ws.chronos, "ticks_per_day", 96)))
    staple_id = next(iter(getattr(mkt, "staple_commodity_ids", [])), next(iter(mkt.commodities.keys()), None))
    if staple_id and staple_id in mkt.commodities:
        mkt.commodities[staple_id].total_stock = 1.0
    mk_step = ws.step_market_with_climate_and_politics(city_market=mkt, elapsed_ticks=48)
    crisis_eid = mk_step.get("crisis_event_id")
    if not crisis_eid:
        ev_c = ws.world_history.record_event(
            event_type="economic_crisis",
            tick=ws.chronos.tick,
            calendar_year=ws.chronos.calendar_year,
            location_id=next(iter(ws.locations.keys()), "world"),
            region=supply_biome,
            action_summary=f"Temporal severo en {supply_biome} interrumpe el abastecimiento de {staple_id or 'suministros básicos'}.",
            preconditions={"blocked_biomes": [supply_biome], "weather": "tormenta"},
        )
        crisis_eid = ev_c.event_id

    voters = [ws.get_or_create_full_agent(n) for n in list(ws.npcs.keys())[:7]]
    voters = [v for v in voters if v is not None]
    ws.chronos.tick += 16
    law_eid = crisis_eid
    if voters:
        mot = ws.governance.propose_contextual_motion(
            voters[0], ws, mkt, current_tick=ws.chronos.tick, forced_type="EMERGENCY_SUBSIDY"
        )
        if mot is not None:
            ws.governance.conduct_assembly_vote(mot, voters, ws, mkt, current_tick=ws.chronos.tick)
            laws = ws.world_history.query_events(event_type="political_law", limit=1)
            if laws:
                law_eid = laws[-1].event_id
                if crisis_eid not in laws[-1].causes:
                    ws.world_history.link_causal_chain(crisis_eid, law_eid)
        # Propagar rumor divergente sobre un tercero sin corromper el hecho objetivo (§10.4)
        ws.world_history.propagate_social_perception(
            world_server=ws,
            event_id=law_eid,
            observer="Facción Especuladora del Mercado",
            belief_text=f"Rumorean que {voters[0].name} acaparó reservas durante la tormenta para lucrar con la crisis.",
            tick=ws.chronos.tick + 2,
            distortion_type="propaganda",
            target_entity=voters[0].name,
            trust_delta=-0.35,
            region=supply_biome,
        )

    chron = ws.historian.generate_global_chronicle(style="cronica")
    return {
        "success": True,
        "demo": "crisis_chain",
        "crisis_event_id": crisis_eid,
        "featured_event_id": law_eid,
        "dossier": ws.historian.reconstruct_event_dossier(law_eid),
        "chronicle": chron,
        "catalog": ws.historian.get_subject_catalog(),
        "pfc_metrics": ws.historian.compute_pfc_history_metrics(),
    }, 200


POST_V2_LOCKED_ROUTES: Dict[str, Callable[[APIContext, Dict[str, Any]], Tuple]] = {
    "/api/v2/era/switch": _post_v2_era_switch,
    "/api/v2/world/reset": _post_v2_world_reset,
    "/api/v2/science/investigate": _post_v2_science_investigate,
    "/api/v2/science/invent": _post_v2_science_invent,
    "/api/v2/multiscale/advance": _post_v2_multiscale_advance,
    "/api/v2/rules/propose": _post_v2_rules_propose,
    "/api/v2/societies/step": _post_v2_societies_step,
    "/api/v2/societies/trade": _post_v2_societies_trade,
    "/api/v2/science/process": _post_v2_science_process,
    "/api/v2/historian/demo": _post_v2_historian_demo,
}
