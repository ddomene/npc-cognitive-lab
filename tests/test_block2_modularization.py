"""
Suite de verificación del Bloque 2 — Modularización de catálogo JSON (core/world_catalog.py)
y descomposición del frontend monolítico (web/index.html -> styles.css + módulos JS).
"""
import http.client
import json
import pathlib
import re
import threading
from http.server import ThreadingHTTPServer

import server as api_server
from core.world_catalog import REGIONS, get_all_locations, get_all_npcs, get_all_plots


def test_world_catalog_json_extraction_and_isolation():
    """El catálogo de 205 NPCs vive en core/data/world_catalog_npcs.json y devuelve copias aisladas."""
    catalog_py = pathlib.Path("core/world_catalog.py").read_text(encoding="utf-8")
    assert len(catalog_py.splitlines()) < 600, "core/world_catalog.py debería permanecer compacto"

    json_path = pathlib.Path("core/data/world_catalog_npcs.json")
    assert json_path.exists()
    raw_npcs = json.loads(json_path.read_text(encoding="utf-8"))
    assert len(raw_npcs) == 205

    a = get_all_npcs()
    b = get_all_npcs()
    assert len(a) == 205 and a == b == raw_npcs

    # Verificar aislamiento profundo (mutar una copia no contamina llamadas posteriores)
    a[0]["age"] = 999
    a[0]["pad"]["pleasure"] = -9.9
    a[0]["values"].append("TEST_MUTATION")
    assert b[0]["age"] != 999
    assert b[0]["pad"]["pleasure"] != -9.9
    assert "TEST_MUTATION" not in b[0]["values"]

    assert len(get_all_locations()) == 162
    assert len(get_all_plots()) == 100
    assert len(REGIONS) == 20


def test_frontend_modular_assets_integrity_and_onclick_resolution():
    """web/index.html enlaza CSS y 6 módulos JS válidos; todos los handlers onclick existen en los módulos."""
    html_path = pathlib.Path("web/index.html")
    html = html_path.read_text(encoding="utf-8")

    # 1. index.html dejó de ser un monolito de 7.300+ líneas
    assert len(html.splitlines()) < 2000
    assert "<style>" not in html, "Los estilos deben residir en web/styles.css"
    assert "<script>" not in html, "No deben quedar bloques <script> inline en web/index.html"

    # 2. Todos los archivos CSS y JS locales referenciados existen
    css_hrefs = [
        h for h in re.findall(r'<link[^>]+href=["\']([^"\']+\.css)["\']', html)
        if not h.startswith(("http://", "https://"))
    ]
    js_srcs = [
        s for s in re.findall(r'<script\s+src=["\']([^"\']+\.js)["\']', html)
        if not s.startswith(("http://", "https://"))
    ]
    assert "styles.css" in css_hrefs
    for expected_js in ("offline_data.js", "avatars_svg.js", "app.js", "brain_modal.js", "lab_ui.js", "cartography_engine.js"):
        assert expected_js in js_srcs, f"Falta <script src=\"{expected_js}\"> en web/index.html"

    js_bundle_parts = []
    for asset in css_hrefs + js_srcs:
        asset_path = pathlib.Path("web", asset)
        assert asset_path.exists() and asset_path.stat().st_size > 100, f"Asset faltante o vacío: {asset}"
        if asset.endswith(".js"):
            js_bundle_parts.append(asset_path.read_text(encoding="utf-8"))
    js_bundle = "\n".join(js_bundle_parts)

    # 3. Todas las funciones invocadas en onclick="..." de index.html están definidas en el bundle JS
    defined_fns = set(re.findall(r"(?:async\s+)?function\s+([A-Za-z_$][\w$]*)\s*\(", js_bundle))
    defined_fns |= set(re.findall(r"window\.([A-Za-z_$][\w$]*)\s*=", js_bundle))

    builtins = {"alert", "confirm", "prompt", "console", "event", "document", "window", "navigator"}
    missing_handlers = set()
    for expr in re.findall(r'\bonclick=["\']([^"\']+)["\']', html):
        for fn_name in re.findall(r"(?<![.\w$])([A-Za-z_$][\w$]*)\s*\(", expr):
            if fn_name in builtins or fn_name in ("if", "for", "while", "switch", "return"):
                continue
            if fn_name not in defined_fns:
                missing_handlers.add(fn_name)
    assert not missing_handlers, f"Handlers onclick sin función definida en web/*.js: {missing_handlers}"


def test_http_server_serves_all_modular_static_assets():
    """El servidor HTTP sirve index.html, styles.css y todos los módulos JS con 200 OK y charset UTF-8."""
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        assets = [
            ("/index.html", "text/html"),
            ("/styles.css", "text/css"),
            ("/offline_data.js", "javascript"),
            ("/avatars_svg.js", "javascript"),
            ("/app.js", "javascript"),
            ("/brain_modal.js", "javascript"),
            ("/lab_ui.js", "javascript"),
            ("/cartography_engine.js", "javascript"),
        ]
        for path, expected_mime in assets:
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            conn.request("GET", path)
            r = conn.getresponse()
            body = r.read()
            ctype = (r.getheader("Content-Type") or "").lower()
            conn.close()
            assert r.status == 200, f"GET {path} -> {r.status}"
            assert expected_mime in ctype, f"Content-Type inesperado para {path}: {ctype}"
            assert "charset=utf-8" in ctype, f"Falta charset=utf-8 para {path}: {ctype}"
            assert len(body) > 100
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_zero_free_city_legacy_in_new_json_css_js_assets():
    """Garantiza cero referencias legadas en core/data/*.json y web/*.{css,js,html}."""
    forbidden = re.compile(r"free\s*city|free\s*guy|freebucks|free_bucks|\bBuddy\b", re.I)
    offenders = []
    for p in list(pathlib.Path("core/data").glob("*.json")) + list(pathlib.Path("web").glob("*")):
        if p.is_file() and p.suffix in (".json", ".css", ".js", ".html"):
            if forbidden.search(p.read_text(encoding="utf-8", errors="replace")):
                offenders.append(str(p))
    assert offenders == [], f"Referencias legacy encontradas en: {offenders}"
