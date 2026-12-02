"""
Suite de verificación del Bloque 3 — Descomposición limpia de monolitos Backend (patrón Facade):
  1. WorldServer Facade + core/services/{chat,agent_brain,economy_politics}_service.py
  2. Paquete modular experiments/benchmarks/{__init__,memory_benchmarks,autonomy_benchmarks,society_benchmarks}.py
  3. server.py + tablas explícitas en core/api_routes.py
  4. main.py + tabla de comandos O(1) en core/cli_commands.py
"""
import ast
import inspect
import pathlib

from core.api_routes import (
    GET_LOCKED_ROUTES,
    GET_UNLOCKED_ROUTES,
    POST_LOCKED_ROUTES,
    POST_UNLOCKED_ROUTES,
)
from core.cli_commands import CLI_COMMAND_HANDLERS
from core.world_server import WorldServer
from experiments.benchmarks import ScientificBenchmarkSuite
from main import AethelgardCLI


def test_world_server_facade_and_services_integrity():
    ws_src = pathlib.Path("core/world_server.py").read_text(encoding="utf-8")
    assert len(ws_src.splitlines()) < 600, "core/world_server.py debe permanecer como Facade compacto"

    for svc in ("chat_service.py", "agent_brain_service.py", "economy_politics_service.py"):
        assert pathlib.Path("core/services", svc).exists()

    expected_methods = (
        "get_spatial_map", "get_world_map", "advance_simulation", "get_simulation_events",
        "get_location_details", "request_entry_permission", "broadcast_general_room_chat",
        "whisper_direct_npc_chat", "contribute_to_buildable_plot", "get_or_create_full_agent",
        "get_npc_full_brain", "diffuse_social_knowledge", "inject_npc_cognitive_memory",
        "search_npc_memory", "get_reputation_status", "record_reputation_deed",
        "ingest_treatise_and_update_offer", "execute_player_trade", "get_npc_daily_diary",
        "get_climate_disrupted_biomes", "step_market_with_climate_and_politics",
        "get_political_status", "trigger_civic_assembly", "execute_npc_agency_tool",
        "get_social_overview", "get_npc_family_tree", "configure_demography",
        "trigger_marriage", "trigger_conception", "trigger_extramarital_affair",
        "trigger_expose_affair", "trigger_mentorship", "get_health_justice_status",
        "trigger_health_ailment", "trigger_healer_treatment", "report_crime_incident",
        "enforce_justice_incident", "save_state", "load_state", "export_state_json",
    )
    for m in expected_methods:
        assert callable(getattr(WorldServer, m, None)), f"Método público ausente en WorldServer Facade: {m}"


def test_benchmarks_modular_package_exports_all_20_benchmarks():
    pkg_dir = pathlib.Path("experiments/benchmarks")
    assert pkg_dir.is_dir()
    assert not pathlib.Path("experiments/benchmarks.py").exists()
    for mod in ("__init__.py", "__main__.py", "memory_benchmarks.py", "autonomy_benchmarks.py", "society_benchmarks.py"):
        assert (pkg_dir / mod).exists()

    bench_methods = [
        name for name, _ in inspect.getmembers(ScientificBenchmarkSuite, predicate=callable)
        if name.startswith("run_")
    ]
    # 20 benchmarks + 3 utilidades históricas + run_full_scientific_suite = 24
    assert len(bench_methods) == 24, f"Métodos encontrados: {len(bench_methods)}"
    assert hasattr(ScientificBenchmarkSuite, "run_full_scientific_suite")


def test_server_and_main_use_compact_dispatch_tables():
    srv_src = pathlib.Path("server.py").read_text(encoding="utf-8")
    main_src = pathlib.Path("main.py").read_text(encoding="utf-8")
    assert len(srv_src.splitlines()) < 260
    assert len(main_src.splitlines()) < 180

    # Tablas HTTP completas sin solapamiento
    assert not (set(GET_UNLOCKED_ROUTES) & set(GET_LOCKED_ROUTES))
    assert not (set(POST_UNLOCKED_ROUTES) & set(POST_LOCKED_ROUTES))
    assert len(GET_UNLOCKED_ROUTES) + len(GET_LOCKED_ROUTES) == 36
    assert len(POST_UNLOCKED_ROUTES) + len(POST_LOCKED_ROUTES) == 36

    # execute_command en main.py dejó de ser un bloque gigante if/elif
    exec_lines = inspect.getsourcelines(AethelgardCLI.execute_command)[0]
    assert len(exec_lines) < 30

    # Comandos clave presentes en la tabla O(1)
    for cmd in (
        "/exit", "/help", "/world", "/where", "/goto", "/say", "/whisper", "/tick",
        "/brain", "/facts", "/search", "/seed", "/read_book", "/market", "/trade",
        "/reputation", "/diary", "/lessons", "/politics", "/assembly", "/agency",
        "/family", "/bonds", "/marry", "/conceive", "/affair", "/secrets", "/mentor",
        "/health", "/justice", "/treat", "/crime", "/llm", "/llm_router",
        "/save", "/load", "/export", "/benchmark", "/compare_baseline",
    ):
        assert cmd in CLI_COMMAND_HANDLERS, f"Falta comando CLI en tabla de despacho: {cmd}"


def test_zero_silent_except_pass_in_block3_modules():
    paths = [
        "main.py",
        "server.py",
        "core/api_routes.py",
        "core/cli_commands.py",
        "core/world_server.py",
        "core/services/chat_service.py",
        "core/services/agent_brain_service.py",
        "core/services/economy_politics_service.py",
    ]
    silent = []
    for f in paths:
        tree = ast.parse(pathlib.Path(f).read_text(encoding="utf-8"), filename=f)
        for node in ast.walk(tree):
            if isinstance(node, ast.ExceptHandler) and len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                silent.append(f"{f}:{node.lineno}")
    assert silent == [], f"Bloques except-pass silenciosos encontrados: {silent}"
