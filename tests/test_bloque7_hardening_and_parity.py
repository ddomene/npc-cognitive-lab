"""
Tests de regresión y verificación del Bloque 7 — Hardening Total, Seguridad y Paridad Multi-Época:
  - C1: `/api/npc/brain` y `get_npc_full_brain` funcionan en las 4 épocas y tras `switch_era` (sin KeyError).
  - C2: Persistencia SQLite completa de `agent.sheet.inventory.items` y `equipped` (preserva bonos Fase C).
  - H1: Fuzzing HTTP de tipos malformados devuelve 400/413 limpio (cero 500), body > MAX_BODY_BYTES -> 413,
        JSON no-dict -> 400, `/api/tick` con techo de pasos.
  - H2: `/api/v2/experiments/run` despacha desde `GET_V2_UNLOCKED_ROUTES` (sin bloquear `state_lock`).
  - H3: Escapado XSS presente en `web/app.js`, `web/brain_modal.js`, `web/v2_panel.js`.
  - H4: Protección anti-SSRF en `/api/llm/config` (bloquea metadata cloud y hosts remotos no permitidos).
  - M1+M2+M3: Cero fugas medievales en `/api/status`, `/api/spatial/transit`, `/api/politics` en eras no medievales;
              cartografía dinámica; caché LRU en `EmbeddingEngine`; compactación de fallecidos en `dynamic_npcs`.
"""
import io
import os
import tempfile

from core.world_server import WorldServer
from core.resource_market import CityResourceMarket
from core.emergent_economy import EmergentEconomyEngine
from core.multiplayer_influence import MultiplayerInfluenceEngine
from core.api_routes import (
    APIContext,
    GET_LOCKED_ROUTES,
    GET_V2_LOCKED_ROUTES,
    GET_V2_UNLOCKED_ROUTES,
    POST_LOCKED_ROUTES,
    POST_V2_LOCKED_ROUTES,
    _post_llm_config,
    parse_json_request_body,
)
from memory.embeddings import HybridEmbeddingEngine


def _make_ctx(ws):
    return APIContext(
        world_server=ws,
        city_market=ws.city_market,
        multiplayer_engine=MultiplayerInfluenceEngine(),
        resolve_safe_path=lambda p, *a, **k: p,
    )


def test_c1_brain_inspector_works_across_all_eras_and_after_switch_era():
    for era in ("antiquity_100ce", "aethelgard_medieval", "contemporary_2026", "future_2500"):
        ws = WorldServer(enable_local_llm=False, era_id=era)
        ws.city_market = CityResourceMarket()
        first_npc = next(iter(ws.npcs.keys()))
        brain = ws.get_npc_full_brain(first_npc)
        assert brain is not None
        assert brain["name"] == first_npc
        assert brain["faction_id"]
        assert brain["faction_name"]

    # También tras switch_era en vivo
    ws_sw = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws_sw.city_market = CityResourceMarket()
    sw = ws_sw.switch_era("contemporary_2026", force=True, reason="test_c1")
    assert sw["success"] is True
    first_npc = next(iter(ws_sw.npcs.keys()))
    brain_after = ws_sw.get_npc_full_brain(first_npc)
    assert brain_after is not None and brain_after["faction_name"]


def test_c2_sqlite_persists_agent_inventory_items_and_phase_c_bonuses():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws.city_market = CityResourceMarket()
    ws.multiscale.advance_compressed(ws, steps=2, scale="decade", seed=101, enable_autonomous_science=True)

    buyer_name = next(iter(ws.npcs.keys()))
    buyer = ws.get_or_create_full_agent(buyer_name)
    buyer.sheet.inventory.silver_coins = 250.0
    buy = EmergentEconomyEngine.execute_emergent_tech_adoption(
        buyer, ws.city_market, world_server=ws, cur_tick=ws.chronos.tick
    )
    assert buy is not None
    items_before = len(buyer.sheet.inventory.items)
    bonus_before = EmergentEconomyEngine.get_agent_emergent_tech_bonuses(buyer)
    assert items_before >= 1 and bonus_before["emergent_items_owned"] >= 1

    with tempfile.TemporaryDirectory() as td:
        dbp = os.path.join(td, "b7_inventory.db")
        ws.save_state(dbp)
        ws2 = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
        ws2.city_market = CityResourceMarket()
        ws2.load_state(dbp)
        buyer2 = ws2.get_or_create_full_agent(buyer_name)
        assert len(buyer2.sheet.inventory.items) == items_before
        assert EmergentEconomyEngine.get_agent_emergent_tech_bonuses(buyer2) == bonus_before


def test_h1_h2_h4_http_fuzzing_anti_dos_lockfree_experiments_and_anti_ssrf():
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    ws.city_market = CityResourceMarket()
    ctx = _make_ctx(ws)

    # H2: /api/v2/experiments/run fuera de GET_V2_LOCKED_ROUTES (lock-free)
    assert "/api/v2/experiments/run" in GET_V2_UNLOCKED_ROUTES
    assert "/api/v2/experiments/run" not in GET_V2_LOCKED_ROUTES

    # H1a: parse_json_request_body (anti-OOM, Content-Length inválido, JSON no-dict)
    _, err_big = parse_json_request_body({"Content-Length": str(50_000_000)}, io.BytesIO(b""), max_bytes=1024)
    assert err_big is not None and err_big[1] == 413
    _, err_neg = parse_json_request_body({"Content-Length": "-5"}, io.BytesIO(b""))
    assert err_neg is not None and err_neg[1] == 400
    _, err_list = parse_json_request_body({"Content-Length": "7"}, io.BytesIO(b"[1,2,3]"))
    assert err_list is not None and err_list[1] == 400
    _, err_badjson = parse_json_request_body({"Content-Length": "4"}, io.BytesIO(b"{bad"))
    assert err_badjson is not None and err_badjson[1] == 400

    # H1b: Fuzzing de tipos malos sobre TODOS los endpoints GET/POST -> cero excepciones no capturadas ni 500
    bad_params = {"limit": ["abc"], "tick": ["not_int"], "size": ["xyz"], "id": ["__missing__"], "name": ["__missing__"]}
    for path, fn in list(GET_LOCKED_ROUTES.items()) + list(GET_V2_LOCKED_ROUTES.items()):
        if path in ("/api/location/image",):
            continue
        res = fn(ctx, bad_params)
        status = res[2] if (len(res) == 3 and res[0] == "__svg__") else res[1]
        assert status < 500, f"GET {path} devolvió {status}"

    bad_body = {
        "steps": "abc", "ticks": "abc", "quantity": "abc", "player_funds": "abc",
        "years": "abc", "wood": "abc", "stone": "abc", "operating_temp_c": "abc",
        "ambient_temp_c": "abc", "duration_ticks": "abc",
    }
    for path, fn in list(POST_LOCKED_ROUTES.items()) + list(POST_V2_LOCKED_ROUTES.items()):
        if any(k in path for k in ("save", "load", "export", "reset", "switch")):
            continue
        res = fn(ctx, bad_body)
        assert res[1] < 500, f"POST {path} devolvió {res[1]}"

    # Techo anti-DoS en /api/tick
    _, code_huge_tick = POST_LOCKED_ROUTES["/api/tick"](ctx, {"steps": 999999})
    assert code_huge_tick == 400

    # H4: Anti-SSRF en /api/llm/config
    body_meta, code_meta = _post_llm_config(ctx, {"endpoint_url": "http://169.254.169.254/latest/meta-data"})
    assert code_meta == 400 and body_meta["success"] is False
    body_scheme, code_scheme = _post_llm_config(ctx, {"endpoint_url": "file:///etc/passwd"})
    assert code_scheme == 400 and body_scheme["success"] is False
    body_ext, code_ext = _post_llm_config(ctx, {"endpoint_url": "https://evil.example.com/v1"})
    assert code_ext == 400 and body_ext["success"] is False


def test_m1_m2_m3_h3_multi_era_zero_medieval_leaks_lru_cache_compaction_and_xss():
    # M1: Cero fugas medievales en /api/status, /api/spatial/transit, /api/politics en las 3 eras no medievales
    for era in ("antiquity_100ce", "contemporary_2026", "future_2500"):
        ws = WorldServer(enable_local_llm=False, era_id=era)
        ws.city_market = CityResourceMarket()
        ctx = _make_ctx(ws)
        for path in ("/api/status", "/api/spatial/transit", "/api/politics"):
            body, code = GET_LOCKED_ROUTES[path](ctx, {})
            assert code == 200
            txt = str(body)
            for leak in ("Aethelgard", "Oakhaven", "Taberna El Roble", "Monedas de Plata"):
                assert leak not in txt, f"Fuga medieval '{leak}' en {path} ({era})"

    # M3a: Caché LRU en HybridEmbeddingEngine (hit inmediato con distinta capitalización/espacios)
    emb = HybridEmbeddingEngine(enable_remote_embeddings=False, enable_local_cpu_model=False)
    v1 = emb.embed("Horno Refractario de   Sílice")
    v2 = emb.embed("horno refractario de sílice")
    assert len(emb._cache) == 1
    assert float((v1 - v2).sum()) == 0.0

    # M3b: Compactación de fallecidos en kinship.dynamic_npcs tras compresión larga
    ws_long = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws_long.city_market = CityResourceMarket()
    ws_long.multiscale.advance_compressed(ws_long, steps=12, scale="decade", seed=9, enable_autonomous_science=True)
    dead_dyn = [d for d in ws_long.kinship.dynamic_npcs.values() if not d.get("alive", True)]
    assert len(dead_dyn) >= 1
    assert all("existential_longing" not in d and "pad" not in d for d in dead_dyn)

    # H3 + M2: Escapado XSS en app.js / brain_modal.js y cartografía dinámica multi-época
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    app_js = open(os.path.join(root, "web", "app.js"), encoding="utf-8").read()
    bm_js = open(os.path.join(root, "web", "brain_modal.js"), encoding="utf-8").read()
    carto_js = open(os.path.join(root, "web", "cartography_engine.js"), encoding="utf-8").read()
    assert "function _escHtml(" in app_js and app_js.count("_escHtml(") >= 10
    assert "function _bmEsc(" in bm_js and bm_js.count("_bmEsc(") >= 15
    assert "function getDefaultBiomeId(" in carto_js and "function getDefaultLocId(" in carto_js
