"""
Bloque 18 — Hardening Integral de Seguridad, Persistencia SQLite y Concurrencia
(`tests/test_bloque18_security_and_bugfixes.py`).

Tests de regresión para los 14 hallazgos reales de la auditoría forense post-Bloque 17:
  - C1 & L1: Reflected XSS en `/api/avatar` y `/api/location/image`, CSP sandbox y tocados SVG.
  - C2: clave primaria compuesta `(agent_name, id)` en SQLite, migración automática de BDs
        legacy, hashes en IDs de memoria/hechos (sin colisión `Mira`/`Mirabel` ni `Dra.`) y
        restauración exacta de contadores tras podas.
  - H1 & L2: eliminación de interpolaciones `${...}` en atributos `onclick` de `web/*.js`,
        escape en `brain_modal.js`, recorte previo al escape en `historian_studio.js` e IDs
        reales del Observatorio en `web/app.js`.
  - H2: protección SSRF y anti-CRLF en `_validate_llm_endpoint_url`.
  - H3: bloqueo de path traversal en `load_world_package`.
  - H4 & M1: `LMBionicClient.generate_response()` real + `RLock` + `GET /api/v2/chronicle?use_llm=true`
        sin retener `state_lock` durante la inferencia de red.
  - H5: carga SQLite entre épocas sincronizando `city_market`, calendario y topología expandida.
  - H6, M2, M3 & M4: CORS + límite concurrente SSE (HTTP 429), validación defensiva y energía
        acumulada en sandbox DSL, rechazo de `bool` en `multiscale/advance`, `configure_demography`
        multiépoca, detección ampliada de años en `WorldHistorian` y límites seguros en CLI.
"""
import http.client
from http.server import ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import sqlite3
import tempfile
import threading

import pytest

from core.api_routes import (
    APIContext,
    MAX_CONCURRENT_SSE,
    POST_V2_LOCKED_ROUTES,
    _SSE_SEMAPHORE,
    _validate_llm_endpoint_url,
)
from core.llm_client import LMBionicClient
from core.resource_market import CityResourceMarket
from core.visual_assets import generate_npc_avatar_svg
from core.world_catalog import BuildablePlot, LocationSpace
from core.world_loader import load_world_package
from core.world_server import WorldServer
from main import AethelgardCLI
from memory.persistence import SQLiteStateStore
import server as server_mod

ROOT = Path(__file__).resolve().parent.parent


def test_c1_l1_svg_reflected_xss_blocked_csp_and_headgear_drawn():
    """C1 & L1: /api/avatar y /api/location/image bloquean XSS reflejado, emiten CSP sandbox y dibujan tocados."""
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server_mod.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    try:
        for path in (
            "/api/avatar?npc=%22%3E%3Cscript%3Ealert(1)%3C/script%3E%3Cg%20x=%22",
            "/api/location/image?id=%22%3E%3Cscript%3Ealert(1)%3C/script%3E%3Cg%20x=%22",
        ):
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            try:
                conn.request("GET", path)
                resp = conn.getresponse()
                body = resp.read().decode("utf-8", errors="replace")
                assert resp.status == 200
                assert "<script" not in body.lower()
                assert "alert(1)" not in body
                csp = resp.getheader("Content-Security-Policy") or ""
                assert "sandbox" in csp and "default-src 'none'" in csp
            finally:
                conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()

    # L1: ramas de tocado antes inalcanzables ahora se dibujan
    svg_madame = generate_npc_avatar_svg({"name": "Madame Margot", "gender": "Femenino", "role": "Madame y Regente del Salón"})
    svg_dama = generate_npc_avatar_svg({"name": "Rosalia", "gender": "Femenino", "role": "Dama de Tertulia y Galantería"})
    svg_sereno = generate_npc_avatar_svg({"name": "Rondador", "gender": "Masculino", "role": "Rondador de Faroles y Puertas"})
    assert "Peinado Alto Señorial" in svg_madame
    assert "Abanico de Plumas" in svg_dama
    assert "Sombrero de Ala de Sereno Nocturno" in svg_sereno


def test_c2_sqlite_composite_pk_colliding_names_legacy_migration_and_counters():
    """C2: Guardar NPCs con prefijo común no lanza IntegrityError; migra BDs legacy y restaura contadores."""
    # 1. Colisión real de catálogo en Aethelgard (Mira + Mirabel)
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval", world_seed=42)
    ws.city_market = CityResourceMarket(era_package=ws.era_package)
    ag1 = ws.get_or_create_full_agent("Mira")
    ag2 = ws.get_or_create_full_agent("Mirabel")
    assert ag1 is not None and ag2 is not None
    # Añadir memorias extra y simular poda de la primera para probar recuperación de contador
    m_extra = ag1.memory.cortex.record_memory("episodic", "Evento posterior a poda", tick=50, lazy_embed=True)
    first_id = next(iter(ag1.memory.cortex.items.keys()))
    ag1.memory.cortex.items.pop(first_id, None)
    max_num_before = int(m_extra.id.rsplit("_", 1)[-1])

    with tempfile.TemporaryDirectory() as tmp:
        db_path = str(Path(tmp) / "colliding.db")
        res_save = ws.save_state(db_path, city_market=ws.city_market)
        assert res_save["success"] is True

        ws_reloaded = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval", world_seed=42)
        ws_reloaded.city_market = CityResourceMarket(era_package=ws_reloaded.era_package)
        ws_reloaded.load_state(db_path, city_market=ws_reloaded.city_market)
        ag1_r = ws_reloaded.active_agents["Mira"]
        ag2_r = ws_reloaded.active_agents["Mirabel"]
        assert m_extra.id in ag1_r.memory.cortex.items
        assert len(ag2_r.memory.cortex.items) >= 2
        assert ag1_r.memory.cortex._item_counter >= max_num_before
        m_next = ag1_r.memory.cortex.record_memory("episodic", "Sin colisión", tick=55, lazy_embed=True)
        assert m_next.id != m_extra.id

        # 2. Migración automática no destructiva desde una BD legacy con id TEXT PRIMARY KEY simple
        legacy_db = str(Path(tmp) / "legacy_pk.db")
        conn = sqlite3.connect(legacy_db)
        conn.executescript(
            """
            CREATE TABLE agents (name TEXT PRIMARY KEY, role TEXT, current_goal TEXT, autonomy_unlocked INTEGER,
                internal_tick INTEGER, pad_json TEXT, baseline_pad_json TEXT, active_emotion TEXT,
                drives_json TEXT, silver_coins REAL, beliefs_json TEXT, updated_at REAL);
            CREATE TABLE cortex_memories (id TEXT PRIMARY KEY, agent_name TEXT NOT NULL, modality TEXT NOT NULL,
                content TEXT NOT NULL, tick INTEGER NOT NULL, timestamp REAL NOT NULL, importance REAL NOT NULL,
                emotional_valence REAL NOT NULL, confidence REAL NOT NULL, provenance_type TEXT NOT NULL,
                source_agent TEXT NOT NULL, entities_json TEXT NOT NULL, keywords_json TEXT NOT NULL,
                metadata_json TEXT NOT NULL, is_active INTEGER NOT NULL);
            CREATE TABLE bitemporal_facts (id TEXT PRIMARY KEY, agent_name TEXT NOT NULL, subject TEXT NOT NULL,
                predicate TEXT NOT NULL, object_value TEXT NOT NULL, confidence REAL NOT NULL,
                event_tick INTEGER NOT NULL, asserted_tick INTEGER NOT NULL, valid_until_tick INTEGER,
                superseded_by_id TEXT, is_current INTEGER NOT NULL, source_type TEXT NOT NULL,
                source_agent TEXT NOT NULL, tags_json TEXT NOT NULL);
            """
        )
        conn.commit()
        conn.close()
        SQLiteStateStore(db_path=legacy_db)
        conn2 = sqlite3.connect(legacy_db)
        cm_pk_cols = [r[1] for r in conn2.execute("PRAGMA table_info(cortex_memories);") if r[5] > 0]
        bf_pk_cols = [r[1] for r in conn2.execute("PRAGMA table_info(bitemporal_facts);") if r[5] > 0]
        conn2.close()
        assert set(cm_pk_cols) == {"agent_name", "id"}
        assert set(bf_pk_cols) == {"agent_name", "id"}


def test_h1_l2_frontend_no_onclick_js_interpolation_escaped_brain_and_observatory_ids():
    """H1 & L2: Cero interpolaciones `${...}` dentro de onclick en web/*.js, escape en brain_modal e IDs válidos."""
    for js_file in sorted((ROOT / "web").glob("*.js")):
        for idx, line in enumerate(js_file.read_text(encoding="utf-8").splitlines(), 1):
            for m in re.finditer(r'onclick="([^"]*)"', line):
                assert "${" not in m.group(1), f"Interpolación JS peligrosa en onclick ({js_file.name}:{idx}): {m.group(0)}"

    bm_txt = (ROOT / "web" / "brain_modal.js").read_text(encoding="utf-8")
    assert "${_bmEsc(l.name)}" in bm_txt
    assert "${_bmEsc(l.function)}" in bm_txt

    hs_txt = (ROOT / "web" / "historian_studio.js").read_text(encoding="utf-8")
    assert 'String(m.name || "").slice(0, 14)' in hs_txt
    assert "safeName.slice(" not in hs_txt

    app_txt = (ROOT / "web" / "app.js").read_text(encoding="utf-8")
    v2_txt = (ROOT / "web" / "v2_panel.js").read_text(encoding="utf-8")
    html_txt = (ROOT / "web" / "index.html").read_text(encoding="utf-8")
    for real_id in ("obs-radar-biomes-grid", "obs-sim-speed-select", "obs-telemetry-feed"):
        assert f'id="{real_id}"' in html_txt
        assert real_id in app_txt
    assert "header-tick" not in app_txt and "header-tick" not in v2_txt


def test_h2_ssrf_and_crlf_hardening(monkeypatch):
    """H2: _validate_llm_endpoint_url bloquea CRLF, 0.0.0.0, ::, IPv4-mapped metadata, trailing dot y decimal/octal."""
    blocked_always = [
        "http://localhost:1234/v1\r\nX-Injected: yes",
        "http://127.0.0.1:1234/v1#frag",
        "http://user:pass@127.0.0.1:1234/v1",
        "http://0.0.0.0:1234/v1",
        "http://[::]:1234/v1",
        "http://169.254.169.254/latest/meta-data/",
        "http://169.254.169.254./latest/meta-data/",
        "http://metadata.google.internal./computeMetadata/v1/",
        "http://[::ffff:169.254.169.254]/latest/meta-data/",
        "http://[::ffff:a9fe:a9fe]/latest/meta-data/",
        "http://2852039166/latest/meta-data/",
        "http://0177.0.0.1:1234/v1",
    ]
    for mode in ("0", "1"):
        monkeypatch.setenv("NPC_ALLOW_REMOTE_LLM_URL", mode)
        for bad_url in blocked_always:
            ok, err = _validate_llm_endpoint_url(bad_url)
            assert ok is None and err, f"Debió bloquear {bad_url!r} con NPC_ALLOW_REMOTE_LLM_URL={mode}"

    monkeypatch.setenv("NPC_ALLOW_REMOTE_LLM_URL", "0")
    for good_url in ("http://127.0.0.1:1234/v1", "http://localhost:1234/v1", "http://192.168.1.25:1234/v1"):
        ok, err = _validate_llm_endpoint_url(good_url)
        assert ok == good_url and err is None


def test_h3_world_loader_blocks_path_traversal():
    """H3: load_world_package bloquea path traversal con '/' o '\\' y rutas absolutas."""
    for bad in ("../eras/future_2500", "..\\eras\\future_2500", "../../pyproject", "/etc/passwd", "a/b", ""):
        with pytest.raises(ValueError):
            load_world_package(bad, validate=False)
    ok_pkg = load_world_package("estacion_helios_2500", validate=True)
    assert ok_pkg["era_id"] == "future_2500"


def test_h4_m1_historian_llm_generate_response_lock_free_and_llm_rlock(monkeypatch):
    """H4 & M1: LMBionicClient.generate_response funciona con RLock y /api/v2/chronicle?use_llm=true no retiene state_lock."""
    ws = WorldServer(enable_local_llm=True, era_id="future_2500", world_seed=77)
    assert hasattr(ws.llm_client, "generate_response")
    assert hasattr(ws.llm_client, "_lock")
    ev0 = next(iter(ws.world_history.events.values()))

    lock_was_free_during_io = {"checked": False, "was_free": False}

    def fake_http(method, subpath, payload=None, timeout_sec=10.0, base_url_override=None):
        # Comprobar desde otro hilo si state_lock está libre mientras corre la E/S HTTP del LLM
        def _probe():
            acquired = server_mod.state_lock.acquire(blocking=False)
            lock_was_free_during_io["checked"] = True
            lock_was_free_during_io["was_free"] = acquired
            if acquired:
                server_mod.state_lock.release()
        pt = threading.Thread(target=_probe)
        pt.start()
        pt.join(timeout=2)
        reply = f"En el año {ev0.calendar_year} se consolidó el inicio verificado [{ev0.event_id}]."
        return 200, json.dumps({"choices": [{"message": {"content": reply}}]})

    # 1. Prueba directa en LMBionicClient.generate_response + WorldHistorian
    monkeypatch.setattr(ws.llm_client, "_http_json_request", fake_http)
    chron = ws.historian.generate_global_chronicle(style="cronica", use_llm=True)
    assert chron["grounding_audit"]["engine_mode"] == "llm_verified"
    assert chron["grounding_audit"]["passed"] is True

    # 2. Prueba HTTP real de que GET /api/v2/chronicle?use_llm=true NO retiene server_mod.state_lock durante red
    if not server_mod.world_server.world_history.events:
        srv_ev = server_mod.world_server.world_history.record_event(
            event_type="founding", tick=1, calendar_year=server_mod.world_server.chronos.calendar_year,
            location_id=next(iter(server_mod.world_server.locations)), region="valle",
            action_summary="Registro inicial de verificación lock-free.",
        )
    else:
        srv_ev = next(iter(server_mod.world_server.world_history.events.values()))

    def fake_http_srv(method, subpath, payload=None, timeout_sec=10.0, base_url_override=None):
        def _probe():
            acquired = server_mod.state_lock.acquire(blocking=False)
            lock_was_free_during_io["checked"] = True
            lock_was_free_during_io["was_free"] = acquired
            if acquired:
                server_mod.state_lock.release()
        pt = threading.Thread(target=_probe)
        pt.start()
        pt.join(timeout=2)
        reply = f"En el año {srv_ev.calendar_year} se documentó el acontecimiento [{srv_ev.event_id}]."
        return 200, json.dumps({"choices": [{"message": {"content": reply}}]})

    monkeypatch.setattr(server_mod.world_server.llm_client, "enable_local_llm", True)
    monkeypatch.setattr(server_mod.world_server.llm_client, "_http_json_request", fake_http_srv)
    lock_was_free_during_io = {"checked": False, "was_free": False}

    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server_mod.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            conn.request("GET", "/api/v2/chronicle?level=global&style=cronica&use_llm=true")
            resp = conn.getresponse()
            body = json.loads(resp.read().decode("utf-8"))
            assert resp.status == 200
            assert body["grounding_audit"]["engine_mode"] == "llm_verified"
            assert lock_was_free_during_io["checked"] is True
            assert lock_was_free_during_io["was_free"] is True
        finally:
            conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_h5_cross_era_sqlite_syncs_market_calendar_and_expanded_topology():
    """H5: Cargar SQLite de future_2500 sobre servidor medieval sincroniza divisa, staples, calendario y topología."""
    ws = WorldServer(enable_local_llm=False, era_id="future_2500", world_seed=2525)
    ws.city_market = CityResourceMarket(era_package=ws.era_package)
    ws.chronos.configure_calendar(ticks_per_day=48, days_per_year=200)
    ws.topology.add_biome({
        "id": "orbita_baja",
        "name": "Órbita Baja",
        "short_name": "Órbita",
        "icon": "🛰️",
        "color": "#38bdf8",
        "neighbors": [next(iter(ws.topology.biomes))],
    })
    ws.locations["muelle_orbital_x"] = LocationSpace(
        id="muelle_orbital_x", name="Muelle Orbital X", region="orbita_baja", space_type="commercial"
    )
    ws.buildable_plots["solar_orbital_1"] = BuildablePlot(
        id="solar_orbital_1", name="Solar Orbital 1", region="orbita_baja", area_m2=150, required_wood=10, required_stone=10
    )

    with tempfile.TemporaryDirectory() as tmp:
        db = str(Path(tmp) / "cross_era.db")
        ws.save_state(db, city_market=ws.city_market)

        ws2 = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval", world_seed=1)
        ws2.city_market = CityResourceMarket(era_package=ws2.era_package)
        ws2.load_state(db, city_market=ws2.city_market)

        assert ws2.era_package.era_id == "future_2500"
        assert ws2.city_market.currency_symbol == "CS"
        assert ws2.city_market.staple_commodity_ids != ["harina", "trigo"]
        assert ws2.chronos.ticks_per_day == 48
        assert ws2.chronos.days_per_year == 200
        assert "orbita_baja" in ws2.topology.biomes
        assert "muelle_orbital_x" in ws2.locations
        assert "solar_orbital_1" in ws2.buildable_plots


def test_h6_m2_m3_m4_sse_cors_limit_dsl_bounds_demography_grounding_and_cli(monkeypatch):
    """H6, M2, M3, M4: SSE CORS+429, DSL defensivo+energía acumulada, bools, demografía, grounding y límites CLI."""
    # H6: SSE respeta NPC_CORS_ORIGIN y responde 429 si se agota el semáforo
    monkeypatch.setenv("NPC_CORS_ORIGIN", "https://lab.example.test")
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server_mod.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            conn.request("GET", "/api/v2/stream?max_events=1&interval_ms=50")
            resp = conn.getresponse()
            resp.read()
            assert resp.status == 200
            assert resp.getheader("Access-Control-Allow-Origin") == "https://lab.example.test"
        finally:
            conn.close()

        # Agotar todos los permisos SSE y verificar HTTP 429 limpio
        acquired = 0
        while _SSE_SEMAPHORE.acquire(blocking=False):
            acquired += 1
        try:
            assert acquired == MAX_CONCURRENT_SSE
            conn2 = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            try:
                conn2.request("GET", "/api/v2/stream?max_events=1&interval_ms=50")
                resp2 = conn2.getresponse()
                resp2.read()
                assert resp2.status == 429
            finally:
                conn2.close()
        finally:
            for _ in range(acquired):
                _SSE_SEMAPHORE.release()
    finally:
        httpd.shutdown()
        httpd.server_close()

    # M2: DSL defensivo (no 500) + conservación acumulada de energía + rechazo bool en multiscale
    ws = WorldServer(enable_local_llm=False, era_id="future_2500", world_seed=19)
    ws.city_market = CityResourceMarket(era_package=ws.era_package)
    ctx = APIContext(world_server=ws, city_market=ws.city_market, multiplayer_engine=None, resolve_safe_path=lambda p, e: None)
    inv = ws.science.start_investigation("Dr. Mateo Silva", next(iter(ws.locations)), "Obs", "Preg", tick=1, world_server=ws)
    mat_ids = list(ws.science.physics.materials.keys())[:2]
    h1 = ws.science.propose_hypothesis(
        inv.investigation_id, "Dr. Mateo Silva", "H1", "hardness", "increase", 6.0,
        {"ratios": {mat_ids[0]: 0.5, mat_ids[1]: 0.5}, "firing_temp_c": 900.0}, tick=2,
    )
    h2 = ws.science.propose_hypothesis(
        inv.investigation_id, "Dr. Mateo Silva", "H2", "hardness", "decrease", 3.0,
        {"ratios": {mat_ids[0]: 0.8, mat_ids[1]: 0.2}, "firing_temp_c": 850.0}, tick=3,
    )
    tr = ws.science.run_material_experiment(h1.hypothesis_id, "Dr. Mateo Silva", tick=4, world_server=ws)
    an = ws.rule_extensions.register_anomaly("Dr. Mateo Silva", "material_blend", "Anomalía", 0.15, tick=5, trial_ids=[tr.trial_id])

    bad_dsl_res, bad_dsl_code = POST_V2_LOCKED_ROUTES["/api/v2/rules/propose"](ctx, {
        "name": "BadDSL", "domain": "material_blend",
        "condition": {"required_materials": 123, "min_temp_c": "no_num"},
        "effect": {"add_hardness": 1.0},
        "justifying_anomalies": [an.anomaly_id],
        "competing_hypothesis_ids": [h1.hypothesis_id, h2.hypothesis_id],
        "supporting_trial_ids": [tr.trial_id],
    })
    assert bad_dsl_code == 400 and bad_dsl_res["success"] is False

    # Energía acumulada: buscar una fuente con eficiencia >= 0.70 y apilar dos multiplicadores 1.25x
    src = max(ws.science.physics.energy_sources.values(), key=lambda s: s.efficiency)
    mult = min(1.30, round(0.95 / max(0.05, src.efficiency), 2))
    r1_res, r1_code = POST_V2_LOCKED_ROUTES["/api/v2/rules/propose"](ctx, {
        "name": "Eff1", "domain": "energy_conversion",
        "condition": {"energy_source_id": src.source_id},
        "effect": {"efficiency_multiplier": mult},
        "justifying_anomalies": [an.anomaly_id],
        "competing_hypothesis_ids": [h1.hypothesis_id, h2.hypothesis_id],
        "supporting_trial_ids": [tr.trial_id],
    })
    assert r1_code == 200 and r1_res["success"] is True
    # Segunda regla igual: src.efficiency * mult * mult > 1.0 -> debe ser rechazada
    r2_res, r2_code = POST_V2_LOCKED_ROUTES["/api/v2/rules/propose"](ctx, {
        "name": "Eff2Stack", "domain": "energy_conversion",
        "condition": {"energy_source_id": src.source_id},
        "effect": {"efficiency_multiplier": mult},
        "justifying_anomalies": [an.anomaly_id],
        "competing_hypothesis_ids": [h1.hypothesis_id, h2.hypothesis_id],
        "supporting_trial_ids": [tr.trial_id],
    })
    assert r2_code == 400 and r2_res["success"] is False

    # Rechazo de booleano en /api/v2/multiscale/advance
    _, ms_bool_code = POST_V2_LOCKED_ROUTES["/api/v2/multiscale/advance"](ctx, {"scale": "year", "steps": True})
    assert ms_bool_code == 400

    # M3: configure_demography sin piso medieval 210 + grounding detecta 'En 2999' + biografía vacía segura
    demo_cfg = ws.configure_demography(mode="realistic", max_population=40)
    assert demo_cfg["config"]["max_population"] == 40

    ev0 = next(iter(ws.world_history.events.values()))
    aud_fake = ws.historian.audit_chronicle_grounding(
        f"En 2999 ocurrió un evento inventado [{ev0.event_id}].", [ev0], engine_mode="llm_verified"
    )
    assert aud_fake["passed"] is False and 2999 in aud_fake["unsupported_years"]
    empty_bio = ws.historian.generate_biography("   ")
    assert empty_bio["level"] == "biography"

    # M4: CLI rechaza iteraciones desmesuradas y semillas malformadas sin colgarse ni lanzar ValueError
    cli = AethelgardCLI(enable_local_llm=False, era_id="future_2500", world_seed=19)
    assert cli.execute_command("/timeskip 99999 century") is True
    assert cli.execute_command("/societies step 999999") is True
    assert cli.execute_command("/compare_seeds future_2500 1 2 999") is True
    assert cli.execute_command("/demo crisis_chain --5") is True


def test_llm_client_bearer_auth_redaction_and_reasoning_strip():
    """Verifica soporte Bearer API Key sin fuga en get_router_status(), strip de <think> y clasificación tier."""
    from http.server import BaseHTTPRequestHandler
    from core.llm_client import LMBionicClient

    captured_headers = {}

    class _StubHandler(BaseHTTPRequestHandler):
        def do_POST(self):
            captured_headers["auth"] = self.headers.get("Authorization")
            length = int(self.headers.get("Content-Length", "0"))
            _ = self.rfile.read(length)
            body = json.dumps({
                "choices": [{"message": {"content": "<think>razonamiento oculto</think>Texto limpio [evt_1]."}}],
                "usage": {"completion_tokens": 12},
            }).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format, *args):
            return

    httpd = ThreadingHTTPServer(("127.0.0.1", 0), _StubHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    try:
        secret = "test-bearer-secret-xyz-999"
        client = LMBionicClient(
            endpoint_url=f"http://127.0.0.1:{port}/v1",
            model_name="command-a",
            fast_model_name="command-r7b",
            routing_mode="dual_forced",
            enable_local_llm=True,
            api_key=secret,
        )
        status = client.get_router_status()
        assert status["has_api_key"] is True
        assert secret not in json.dumps(status)
        assert client._classify_model_tier("command-r7b") == "fast"
        assert client._classify_model_tier("gemini-flash-lite") == "fast"
        assert client._classify_model_tier("command-a") == "primary"

        out = client.generate_response("Sys", "User", max_tokens=64)
        assert out == "Texto limpio [evt_1]."
        assert captured_headers.get("auth") == f"Bearer {secret}"
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_continuous_mode_triggers_autonomous_era_deliberation_and_returns_audit():
    """Regresión CS-05: 'mode: continuous' (manifiestos worlds/) y 'continuous_evolution' activan
    deliberación autónoma de época en advance_compressed() y devuelven 'era_deliberation(s)';
    'closed_era' e 'independent' la bloquean estrictamente."""
    from core.services.era_world_service import parse_server_cli_options

    # 1. El parser CLI/servidor acepta los 4 modos documentados
    for m in ("closed_era", "independent", "continuous", "continuous_evolution"):
        assert parse_server_cli_options(["--mode", m])["mode"] == m

    # 2. Aethelgard por defecto tiene mode == "continuous": debe deliberar y devolver el acta
    ws_cont = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval", world_seed=2026)
    ws_cont.city_market = CityResourceMarket(era_package=ws_cont.era_package)
    assert ws_cont.scenario.mode == "continuous"
    res_cont = ws_cont.multiscale.advance_compressed(
        ws_cont,
        steps=5,
        scale="decade",
        enable_mortality=True,
        seed=2076,
        enable_autonomous_science=True,
        auto_deliberate_era=True,
    )
    assert res_cont["success"] is True
    assert res_cont["era_deliberation"] is not None
    assert len(res_cont["era_deliberations"]) >= 1
    first_delib = res_cont["era_deliberations"][0]
    assert first_delib["autonomous_deliberation"] is True
    assert first_delib["target_era_id"] == "contemporary_2026"
    assert first_delib["societal_choice"] in ("adopt", "debate", "resist")
    assert sum(first_delib["vote_tally"].values()) > 0
    assert any(p.startswith("deliberacion_epoca:contemporary_2026:") for p in res_cont["interval"]["resolved_processes"])

    # 3. En 'closed_era' e 'independent', auto_deliberate_era=True NO debe deliberar
    for blocked_mode in ("closed_era", "independent"):
        ws_blk = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval", world_seed=2026)
        ws_blk.city_market = CityResourceMarket(era_package=ws_blk.era_package)
        ws_blk.scenario.mode = blocked_mode
        res_blk = ws_blk.multiscale.advance_compressed(
            ws_blk,
            steps=5,
            scale="decade",
            enable_mortality=True,
            seed=2076,
            enable_autonomous_science=True,
            auto_deliberate_era=True,
        )
        assert res_blk["success"] is True
        assert res_blk["era_deliberation"] is None
        assert res_blk["era_deliberations"] == []
        assert ws_blk.era_package.era_id == "aethelgard_medieval"

