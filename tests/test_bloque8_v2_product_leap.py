"""
Tests de verificación del Bloque 8 — Salto de Producto e Investigación v2.0:
  1. Comparador de Civilizaciones / Diff de Semillas (`GET /api/v2/compare_seeds`, lock-free).
  2. Comercio y Diplomacia Multi-Sociedad viva (`import_specialty`, `export_tech`, `toggle_embargo`,
     impacto real en `CityResourceMarket` y tesorería, y `POST /api/v2/societies/trade`).
  3. Streaming SSE en tiempo real (`GET /api/v2/stream?max_events=2&interval_ms=60`) vía HTTP real.
  4. Empaquetado (`pyproject.toml`), CI (`.github/workflows/ci.yml`), docs v2 (4 idiomas) y cotas de líneas.
"""
import http.client
import json
import os
import threading
from http.server import ThreadingHTTPServer

import server as api_server
from core.world_server import WorldServer
from core.resource_market import CityResourceMarket
from core.multiplayer_influence import MultiplayerInfluenceEngine
from core.api_routes import (
    APIContext,
    GET_V2_UNLOCKED_ROUTES,
    POST_V2_LOCKED_ROUTES,
)


def _ctx(ws):
    return APIContext(
        world_server=ws,
        city_market=ws.city_market,
        multiplayer_engine=MultiplayerInfluenceEngine(),
        resolve_safe_path=lambda p, *a, **k: p,
    )


def test_seed_comparator_api_lockfree_and_validation():
    assert "/api/v2/compare_seeds" in GET_V2_UNLOCKED_ROUTES
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws.city_market = CityResourceMarket()
    ctx = _ctx(ws)

    body, code = GET_V2_UNLOCKED_ROUTES["/api/v2/compare_seeds"](
        ctx, {"era_id": ["antiquity_100ce"], "seed_a": ["101"], "seed_b": ["202"], "decades": ["3"]}
    )
    assert code == 200 and body["success"] is True
    assert body["world_a"]["technologies_count"] >= 3
    assert body["world_b"]["technologies_count"] >= 3
    assert body["diff"]["diverged"] is True

    # Validación estricta (400 en era inexistente o decades fuera de rango)
    _, code_bad_era = GET_V2_UNLOCKED_ROUTES["/api/v2/compare_seeds"](ctx, {"era_id": ["nonexistent_era"]})
    _, code_bad_dec = GET_V2_UNLOCKED_ROUTES["/api/v2/compare_seeds"](ctx, {"decades": ["99"]})
    assert code_bad_era == 400 and code_bad_dec == 400


def test_multi_society_live_trade_export_royalties_and_embargo():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws.city_market = CityResourceMarket()
    ws.multiscale.advance_compressed(ws, steps=2, scale="decade", seed=101, enable_autonomous_science=True)
    ctx = _ctx(ws)

    # 1. Importación de especialidad inyecta bien `comercio_externo` en CityResourceMarket
    res_imp, code_imp = POST_V2_LOCKED_ROUTES["/api/v2/societies/trade"](
        ctx, {"society_id": "soc_forja_alta", "action": "import_specialty"}
    )
    assert code_imp == 200 and res_imp["success"] is True
    ext_goods = [c for c in ws.city_market.commodities.values() if c.category == "comercio_externo"]
    assert len(ext_goods) >= 1

    # 2. Exportación tecnológica hacia sociedad abierta genera regalías en tesorería
    treasury_before = ws.governance.treasury_silver
    res_exp, code_exp = POST_V2_LOCKED_ROUTES["/api/v2/societies/trade"](
        ctx, {"society_id": "soc_valle_fluvial", "action": "export_tech"}
    )
    assert code_exp == 200 and res_exp["accepted"] is True
    assert res_exp["royalty_received"] > 0
    assert ws.governance.treasury_silver > treasury_before

    # 3. Embargo bloquea exportación posterior
    res_emb, code_emb = POST_V2_LOCKED_ROUTES["/api/v2/societies/trade"](
        ctx, {"society_id": "soc_valle_fluvial", "action": "toggle_embargo"}
    )
    assert code_emb == 200 and res_emb["embargoed"] is True
    res_blocked, code_blk = POST_V2_LOCKED_ROUTES["/api/v2/societies/trade"](
        ctx, {"society_id": "soc_valle_fluvial", "action": "export_tech"}
    )
    assert code_blk == 200 and res_blocked["accepted"] is False


def test_sse_live_stream_endpoint_emits_valid_v2_events():
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=15)
        conn.request("GET", "/api/v2/stream?max_events=2&interval_ms=60")
        resp = conn.getresponse()
        raw = resp.read().decode("utf-8")
        assert resp.status == 200
        assert "text/event-stream" in (resp.getheader("Content-Type") or "")
        data_lines = [ln[6:] for ln in raw.splitlines() if ln.startswith("data: ")]
        assert len(data_lines) == 2
        ev0 = json.loads(data_lines[0])
        assert "tick" in ev0 and "era_id" in ev0 and "population" in ev0 and "technologies_count" in ev0
        conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_packaging_ci_v2_docs_and_architectural_budgets():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    assert os.path.isfile(os.path.join(root, "pyproject.toml"))
    assert os.path.isfile(os.path.join(root, ".github", "workflows", "ci.yml"))

    for readme_name in ("README.md", "README.en.md", "README.fr.md", "README.de.md"):
        txt = open(os.path.join(root, readme_name), encoding="utf-8").read()
        assert "v2.0" in txt, f"{readme_name} no refleja v2.0"

    v2_js = open(os.path.join(root, "web", "v2_panel.js"), encoding="utf-8").read()
    for fn in ("v2CompareSeeds", "v2TradeSociety", "v2ToggleLiveStream"):
        assert fn in v2_js

    # Cotas arquitectónicas estrictas intactas
    assert len(open(os.path.join(root, "core", "world_server.py"), encoding="utf-8").readlines()) < 600
    assert len(open(os.path.join(root, "server.py"), encoding="utf-8").readlines()) < 260
    assert len(open(os.path.join(root, "web", "index.html"), encoding="utf-8").readlines()) < 2000
