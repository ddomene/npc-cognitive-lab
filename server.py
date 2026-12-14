#!/usr/bin/env python3
"""
Servidor Web HTTP / REST API Integrado para NPC Cognitive Lab (v40 - Aethelgard).
Sirve el Frontend Web modular (`web/index.html` + CSS/JS) y despacha todas las rutas REST
vía tablas explícitas en `core/api_routes.py` con locking fino no bloqueante sobre `state_lock`.

Uso:
    python server.py [puerto] (por defecto: 8000)
    Abrir en navegador: http://localhost:8000
"""
import json
import logging
import os
import sys
import tempfile
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Optional, Tuple
from urllib.parse import parse_qs, urlparse

logger = logging.getLogger(__name__)

# Configurar codificación UTF-8 en Windows (evita caracteres corruptos en terminal CMD/PowerShell)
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
DATA_DIR = os.path.realpath(os.path.join(BASE_DIR, "data"))
TEMP_DIR = os.path.realpath(tempfile.gettempdir())
CORS_ORIGIN = os.environ.get("NPC_CORS_ORIGIN", "*")
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from core.api_routes import (
    APIContext, GET_LOCKED_ROUTES, GET_UNLOCKED_ROUTES, GET_V2_LOCKED_ROUTES,
    GET_V2_UNLOCKED_ROUTES, POST_LOCKED_ROUTES, POST_UNLOCKED_ROUTES,
    POST_V2_LOCKED_ROUTES, parse_json_request_body, stream_v2_sse,
)
from core.memory_profiler import MemoryProfiler
from core.multiplayer_influence import MultiplayerInfluenceEngine
from core.resource_market import CityResourceMarket
from core.services.era_world_service import parse_server_cli_options, reset_world_to_era
from core.world_server import WorldServer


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


# Instancias compartidas del servidor de simulación (fuente única de verdad: world_server.active_agents)
world_server = WorldServer(enable_local_llm=True)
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


def _build_api_context(pre_llm_status: Optional[dict] = None) -> APIContext:
    return APIContext(
        world_server=world_server,
        city_market=city_market,
        multiplayer_engine=multiplayer_engine,
        resolve_safe_path=_resolve_safe_persistence_path,
        pre_llm_status=pre_llm_status,
    )


class NPCWorldAPIHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "SAMEORIGIN")
        super().end_headers()

    def __init__(self, *args, **kwargs):
        web_dir = os.path.join(BASE_DIR, "web")
        super().__init__(*args, directory=web_dir, **kwargs)

    def guess_type(self, path):
        ctype = super().guess_type(path)
        if (ctype.startswith("text/") or ctype in ("application/javascript", "application/json")) and "charset" not in ctype:
            return f"{ctype}; charset=utf-8"
        return ctype

    def _send_svg_response(self, svg_str: str, status: int = 200):
        self.send_response(status)
        self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; sandbox")
        self.send_header("Access-Control-Allow-Origin", CORS_ORIGIN)
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.end_headers()
        self.wfile.write(svg_str.encode("utf-8"))

    def _send_json_response(self, data: Any, status: int = 200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", CORS_ORIGIN)
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False, default=str).encode("utf-8"))

    def _emit_route_result(self, result: Tuple):
        if len(result) == 3 and result[0] == "__svg__":
            self._send_svg_response(result[1], status=result[2])
        else:
            self._send_json_response(result[0], status=result[1])

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", CORS_ORIGIN)
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        params = parse_qs(parsed.query)

        if not path.startswith("/api/"):
            super().do_GET()
            return
        if path == "/api/v2/stream":
            stream_v2_sse(self, world_server, state_lock, params)
            return

        # 1. Rutas I/O-bound o con locking fino interno (/api/v2/chronicle usa state_lock solo en el snapshot)
        unlocked_handler = GET_UNLOCKED_ROUTES.get(path) or GET_V2_UNLOCKED_ROUTES.get(path) or (GET_V2_LOCKED_ROUTES.get(path) if path == "/api/v2/chronicle" else None)
        if unlocked_handler is not None:
            try:
                self._emit_route_result(unlocked_handler(_build_api_context(), params))
            except Exception as exc:
                logger.exception("Error GET unlocked en %s", path)
                self._send_json_response({"error": str(exc)}, status=500)
            return

        # 2. Para /api/status, sondear caché LLM antes de adquirir state_lock
        pre_llm_status = (
            world_server.llm_client.check_server_status(force_refresh=False)
            if path == "/api/status" else None
        )

        # 3. Rutas protegidas por state_lock (v1 + v2)
        locked_handler = GET_LOCKED_ROUTES.get(path) or GET_V2_LOCKED_ROUTES.get(path)
        with state_lock:
            try:
                if locked_handler is None:
                    self._send_json_response({"error": f"Endpoint desconocido: {path}"}, status=404)
                else:
                    self._emit_route_result(locked_handler(_build_api_context(pre_llm_status), params))
            except Exception as exc:
                logger.exception("Error GET locked en %s", path)
                self._send_json_response({"error": str(exc)}, status=500)

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if not path.startswith("/api/"):
            self.send_error(405, "Método no permitido.")
            return

        data, body_err = parse_json_request_body(self.headers, self.rfile)
        if body_err is not None:
            self._emit_route_result(body_err)
            return

        # 1. Rutas con E/S de red hacia LLM local (fuera del state_lock global)
        unlocked_handler = POST_UNLOCKED_ROUTES.get(path)
        if unlocked_handler is not None:
            try:
                self._emit_route_result(unlocked_handler(_build_api_context(), data))
            except Exception as exc:
                logger.exception("Error POST unlocked en %s", path)
                self._send_json_response({"error": str(exc)}, status=500)
            return

        # 2. Rutas de mutación protegidas por state_lock (v1 + v2)
        locked_handler = POST_LOCKED_ROUTES.get(path) or POST_V2_LOCKED_ROUTES.get(path)
        with state_lock:
            try:
                if locked_handler is None:
                    self._send_json_response({"error": f"Endpoint POST desconocido: {path}"}, status=404)
                else:
                    self._emit_route_result(locked_handler(_build_api_context(), data))
            except Exception as exc:
                logger.exception("Error POST locked en %s", path)
                self._send_json_response({"error": str(exc)}, status=500)


def run_server(port: Optional[int] = None, host: Optional[str] = None,
               era_id: Optional[str] = None, scenario_id: Optional[str] = None,
               world_seed: Optional[int] = None, mode: Optional[str] = None):
    opts = parse_server_cli_options(sys.argv[1:]) if port is None else {"port": port, "host": host or os.environ.get("NPC_HOST", "127.0.0.1"), "era_id": era_id, "scenario_id": scenario_id, "seed": world_seed, "mode": mode}
    bind_port, bind_host = (opts["port"] if port is None else port), (host if host is not None else opts["host"])
    t_era, t_scen = era_id or opts["era_id"], scenario_id or opts["scenario_id"]
    t_seed, t_mode = (world_seed if world_seed is not None else opts.get("seed")), (mode or opts.get("mode"))
    if t_scen or (t_era and t_era != world_server.era_package.era_id) or t_seed is not None or t_mode:
        reset_world_to_era(world_server, era_id=t_era or world_server.era_package.era_id, scenario_id=t_scen, city_market=city_market, mode_override=t_mode, world_seed=t_seed)
    httpd = ThreadingHTTPServer((bind_host, bind_port), NPCWorldAPIHandler)
    print(f"NPC COGNITIVE LAB v2 | http://{bind_host}:{bind_port} | {world_server.scenario.scenario_id} ({world_server.era_package.era_id}) | {len(world_server.topology.biomes)} biomas, {len(world_server.npcs)} NPCs")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        httpd.server_close()


if __name__ == "__main__":
    run_server()
