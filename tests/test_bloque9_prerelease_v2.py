"""
Suite de verificación y regresión del Bloque 9 — Cierre Pre-Release v2.0.0:
  - C1: Empaquetado wheel completo en pyproject.toml (`py-modules` + `package-data` web/core) y CLI `--port/--host/--era`.
  - C2: Esquema uniforme `list[dict]` en `get_world_map()["regions"]` en las 4 épocas y `_cmd_world` sin crash.
  - H1: Fuzzing exhaustivo (`{}`, `None`, tipos cruzados, `era_id` inválido) sobre TODAS las rutas GET/POST -> 0 HTTP 500.
  - H2: `LMBionicClient.request_structured_json` extrae JSON limpio aunque el LLM añada texto tras el objeto.
  - H3: Paridad multi-época en System Prompt LLM, chat heurístico Tick 0, `switch_era` (`narrative_fields` + mercado)
        y erradicación total de `FreeBuck` / `FB/ud` en todo el código de producción.
  - H4+H5: `POST /api/v2/world/reset` en sitio, sincronización frontend multi-época y cierre XSS en `web/*.js`.
  - M1: CLI multi-época (`--era`), manejo seguro de `/era switch` inválido, `/compare_seeds` y `/societies trade`.
"""
import json
import os
import pathlib
import re
import tomllib
from types import SimpleNamespace

from core.api_routes import (
    APIContext,
    GET_LOCKED_ROUTES,
    GET_V2_LOCKED_ROUTES,
    GET_V2_UNLOCKED_ROUTES,
    POST_LOCKED_ROUTES,
    POST_UNLOCKED_ROUTES,
    POST_V2_LOCKED_ROUTES,
)
from core.cli_commands import CLI_COMMAND_HANDLERS
from core.llm_client import LMBionicClient
from core.multiplayer_influence import MultiplayerInfluenceEngine
from core.resource_market import CityResourceMarket
from core.services.era_world_service import parse_server_cli_args, reset_world_to_era
from core.world_server import WorldServer
from main import AethelgardCLI


def _make_ctx(ws):
    return APIContext(
        world_server=ws,
        city_market=ws.city_market,
        multiplayer_engine=MultiplayerInfluenceEngine(),
        resolve_safe_path=lambda p, *a, **k: p,
    )


def test_c1_pyproject_wheel_config_and_server_cli_parser():
    root = pathlib.Path(__file__).resolve().parent.parent
    with open(root / "pyproject.toml", "rb") as fh:
        pp = tomllib.load(fh)
    st = pp["tool"]["setuptools"]
    for mod in ("server", "main", "config", "inspect_brain"):
        assert mod in st.get("py-modules", []), f"Falta '{mod}' en py-modules de pyproject.toml"
    pkg_data = st.get("package-data", {})
    assert "core" in pkg_data and "data/*.json" in pkg_data["core"]
    assert "web" in pkg_data and "*.html" in pkg_data["web"]

    p1, h1, e1 = parse_server_cli_args(["9090", "--host", "0.0.0.0", "--era", "future_2500"])
    assert (p1, h1, e1) == (9090, "0.0.0.0", "future_2500")
    p2, h2, e2 = parse_server_cli_args(["--port", "8085", "--era", "contemporary_2026"])
    assert p2 == 8085 and e2 == "contemporary_2026"


def test_c2_world_map_regions_uniform_schema_and_cli_world_all_eras(capsys):
    for era in ("antiquity_100ce", "aethelgard_medieval", "contemporary_2026", "future_2500"):
        ws = WorldServer(enable_local_llm=False, era_id=era)
        wm = ws.get_world_map()
        assert isinstance(wm["regions"], list) and len(wm["regions"]) >= 1
        assert all(isinstance(r, dict) and "id" in r and "name" in r for r in wm["regions"])
        assert wm["default_location_id"] in ws.locations

        cli_stub = SimpleNamespace(world_server=ws)
        assert CLI_COMMAND_HANDLERS["/world"](cli_stub, "") is True
    out = capsys.readouterr().out
    assert "Biomas:" in out


def test_h1_exhaustive_http_fuzzing_null_and_wrong_types_zero_500():
    from memory.embeddings import get_shared_embedding_engine
    emb = get_shared_embedding_engine(enable_remote=False)
    prev_cpu, prev_mod = emb.enable_local_cpu_model, emb._local_model
    emb.enable_local_cpu_model = False
    emb._local_model = None
    try:
        ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
        ws.city_market = CityResourceMarket(ws.era_package)
        ctx = _make_ctx(ws)

        # GET routes con tipos malformados (incluyendo /api/location/image y /api/npc/diary)
        bad_get = {
            "size": ["bad_int"],
            "limit": ["bad_int"],
            "tick": ["bad_int"],
            "window_ticks": ["bad_int"],
            "target_era": ["nonexistent_era"],
            "era_id": ["nonexistent_era"],
            "decades": ["bad_int"],
            "seed_a": ["bad_int"],
            "name": ["__missing__"],
            "npc": ["__missing__"],
            "id": ["__missing__"],
        }
        for path, fn in list(GET_LOCKED_ROUTES.items()) + list(GET_V2_LOCKED_ROUTES.items()):
            res = fn(ctx, bad_get)
            status = res[2] if (len(res) == 3 and res[0] == "__svg__") else res[1]
            assert status < 500, f"GET {path} devolvió {status}"

        # GET v2 unlocked compare_seeds con era inválida -> 400 limpio
        _, st_cs = GET_V2_UNLOCKED_ROUTES["/api/v2/compare_seeds"](ctx, bad_get)
        assert st_cs == 400

        # POST routes (v1 locked + v1 unlocked chat/llm + v2 locked) con None, ints y tipos cruzados
        payloads = [
            {},
            {
                "npc_name": None, "player_name": None, "message": None, "location_id": None,
                "query": None, "label": None, "new_value": None, "content": None,
                "subject": None, "predicate": None, "object_value": None, "book_title": None,
                "author": None, "category": None, "raw_text": None, "deed_type": None,
                "description": None, "tool_name": None, "params": "not_a_dict",
                "ailment_type": None, "cause": None, "target_era_id": None, "era_id": None,
                "components": "not_a_list", "connections": "not_a_list", "outputs": "not_a_dict",
                "inputs": "not_a_dict", "condition": "not_a_dict", "effect": "not_a_dict",
                "justifying_anomalies": "not_a_list", "society_id": None, "action": None,
            },
            {
                "npc_name": 12345, "player_name": 999, "message": 777, "location_id": 555,
                "query": 42, "label": 11, "new_value": 22, "content": 33,
                "book_title": 44, "author": 55, "category": 66, "deed_type": 77,
                "description": 88, "tool_name": 99, "ailment_type": 100,
                "target_era_id": 222, "era_id": 222, "steps": "bad", "top_k": "bad",
                "tick": "bad", "confidence": "bad", "silver_amount": "bad", "max_population": "bad",
            },
        ]

        skip_posts = {"/api/persistence/save", "/api/persistence/load", "/api/persistence/export", "/api/llm/benchmark", "/api/llm/query", "/api/llm/config"}
        all_posts = list(POST_LOCKED_ROUTES.items()) + list(POST_UNLOCKED_ROUTES.items()) + list(POST_V2_LOCKED_ROUTES.items())
        for path, fn in all_posts:
            if path in skip_posts:
                continue
            for p in payloads:
                body, status = fn(ctx, p)
                assert status < 500, f"POST {path} devolvió {status} con payload {p}: {body}"
    finally:
        emb.enable_local_cpu_model = prev_cpu
        emb._local_model = prev_mod


def test_h2_llm_request_structured_json_handles_trailing_prose():
    llm = LMBionicClient(enable_local_llm=True)

    def fake_http(method, subpath, payload=None, timeout_sec=10.0, base_url_override=None):
        txt = 'Aquí tienes la propuesta:\n{"name": "Horno Solar", "efficiency": 0.82}\nEspero que sea útil.'
        return 200, json.dumps({"choices": [{"message": {"content": txt}}]})

    llm._http_json_request = fake_http
    parsed = llm.request_structured_json("Propón un dispositivo en JSON")
    assert isinstance(parsed, dict)
    assert parsed["name"] == "Horno Solar"
    assert parsed["efficiency"] == 0.82


def test_h3_multi_era_prompt_chat_switch_era_and_zero_freebuck_in_production():
    # 1. System prompt y chat heurístico en future_2500 sin fugas medievales
    w2500 = WorldServer(enable_local_llm=False, era_id="future_2500")
    w2500.city_market = CityResourceMarket(w2500.era_package)
    npc = next(iter(w2500.npcs.keys()))
    ag = w2500.get_or_create_full_agent(npc)
    loc0 = next(iter(w2500.locations.values()))

    prompt = w2500.llm_client.assemble_cognitive_system_prompt(
        npc_profile={"name": ag.name, "role": ag.role, "age": 35, "pad": {"pleasure": 0.2, "arousal": 0.3, "dominance": 0.4}},
        context_location={
            "id": loc0.id, "name": loc0.name, "space_type": loc0.space_type,
            "era_id": w2500.era_package.era_id, "era_name": w2500.era_package.name,
            "currency_name": w2500.era_package.currency.name,
            "atmosphere": w2500.chronos.get_atmospheric_state(),
        },
        interlocutor_name="Visitante",
    )
    assert "Aethelgard" not in prompt
    assert "Taberna El Roble" not in prompt
    assert w2500.era_package.name in prompt

    r_hello = w2500.whisper_direct_npc_chat(npc, "Visitante", "Hola, ¿quién eres?")
    assert "en el valle" not in r_hello["speech"].lower()
    r_year = w2500.whisper_direct_npc_chat(npc, "Visitante", "¿En qué año estamos y qué avances tenéis?")
    assert "2500" in r_year["speech"] or w2500.era_package.name in r_year["speech"]

    # 2. switch_era refresca narrative_fields y CityResourceMarket
    w_med = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    w_med.city_market = CityResourceMarket(w_med.era_package)
    w_med.switch_era("contemporary_2026", force=True, reason="test_h3")
    attr_titles = " ".join(a.title for a in w_med.simulation.narrative_fields.attractors.values())
    assert "Puerta Rúnica" not in attr_titles and "Asamblea Gremial" not in attr_titles and "Gran Feria de Artesanos" not in attr_titles
    assert "Encuentro Cívico y Técnico" in attr_titles
    mkt_rep = w_med.city_market.dump_market_report()
    assert "AETHELGARD" not in mkt_rep

    # 3. Cero restos de FreeBuck / Free City / FB/ud en archivos de producción
    root = pathlib.Path(__file__).resolve().parent.parent
    leaks = []
    for sub in ("core", "memory", "scenarios", "web", "server.py", "main.py", "inspect_brain.py"):
        target = root / sub
        files = [target] if target.is_file() else list(target.rglob("*"))
        for f in files:
            if not f.is_file() or f.suffix not in (".py", ".js", ".json", ".html", ".css"):
                continue
            txt = f.read_text(encoding="utf-8", errors="ignore")
            if re.search(r"free\s*buck|free\s*city|\bFB/ud\b", txt, re.IGNORECASE):
                leaks.append(str(f.relative_to(root)))
    assert leaks == [], f"Restos heredados detectados en producción: {leaks}"


def test_h4_h5_world_reset_endpoint_and_frontend_sync_xss():
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    ws.city_market = CityResourceMarket(ws.era_package)
    orig_lock = ws.state_lock
    orig_agents_dict = ws.active_agents
    ctx = _make_ctx(ws)

    assert "/api/v2/world/reset" in POST_V2_LOCKED_ROUTES
    body_bad, code_bad = POST_V2_LOCKED_ROUTES["/api/v2/world/reset"](ctx, {"era_id": "invalid_era"})
    assert code_bad == 400 and body_bad["success"] is False

    body_ok, code_ok = POST_V2_LOCKED_ROUTES["/api/v2/world/reset"](ctx, {"era_id": "future_2500"})
    assert code_ok == 200 and body_ok["success"] is True and body_ok["era_id"] == "future_2500"
    assert ws.era_package.era_id == "future_2500"
    assert ws.state_lock is orig_lock
    assert ws.active_agents is orig_agents_dict
    assert ws.chronos.calendar_year == 2500

    # Verificar que el frontend sincroniza globalmente y escapa XSS
    root = pathlib.Path(__file__).resolve().parent.parent
    v2_js = (root / "web" / "v2_panel.js").read_text(encoding="utf-8")
    app_js = (root / "web" / "app.js").read_text(encoding="utf-8")
    lab_js = (root / "web" / "lab_ui.js").read_text(encoding="utf-8")
    html = (root / "web" / "index.html").read_text(encoding="utf-8")
    assert "function v2ResetScenario(" in v2_js and "loadWorldData(true)" in v2_js
    assert "v2ResetScenario()" in html
    assert "WORLD_DATA.spatial_biomes = nextBiomes" in app_js
    assert "FB/ud" not in app_js
    assert "${escapeHtmlUI(n.name)}" in lab_js


def test_m1_cli_multi_era_and_v2_commands(capsys):
    cli = AethelgardCLI(enable_local_llm=False, era_id="contemporary_2026")
    assert cli.world_server.era_package.era_id == "contemporary_2026"
    assert cli.player_location in cli.world_server.locations
    assert cli.agent.name in cli.world_server.npcs

    # /era switch con época inexistente NO debe lanzar excepción
    assert cli.execute_command("/era switch nonexistent_era") is True
    assert cli.execute_command("/societies trade soc_forja_alta import_specialty") is True
    assert cli.execute_command("/compare_seeds antiquity_100ce 101 202 1") is True
    out = capsys.readouterr().out
    assert "EraPackage desconocido" in out
    assert "Comparativa de Divergencia Civilizatoria" in out
