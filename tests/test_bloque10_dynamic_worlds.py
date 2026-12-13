# -*- coding: utf-8 -*-
"""
Suite de verificación del Bloque 10 — Mundos y Sociedades Declarativos con Topología 100 % Dinámica.

Verifica:
1. Descubrimiento y validación de todos los paquetes declarativos en `worlds/` (4 escenarios + 3 sociedades vecinas).
2. Cero recuentos estáticos: mundos arbitrarios con 1 bioma / 0 pasos / 0 solares y 7 biomas / 8 pasos / 5 solares
   funcionan íntegros en `WorldServer`, `SpatialTopologyNetwork`, `ChronosWeatherEngine`, CogLOD, GOAP y API.
3. Integridad referencial y formato de fichero único en `core/world_loader.py`.
4. Sociedades vecinas jugables (`soc_forja_alta`, `soc_valle_fluvial`, `soc_isla_bruma`), bloqueos climáticos
   y refugios propios (cero fuga a `"valle"` o `"taberna_el_roble"`).
5. Expansión dinámica en caliente (añadir bioma, sala y solar a un mundo ya cargado).
6. Endpoints `GET /api/v2/worlds`, `POST /api/v2/world/reset` por `scenario_id`, CLI `/worlds` y `--scenario`.
7. Frontend Web & Cartografía sin selectores ni contadores estáticos.
"""
import http.client
import json
import pathlib
import re
import threading
from http.server import ThreadingHTTPServer

import pytest

import server as api_server
from core.era_engine import EraRegistry, Scenario
from core.services.era_world_service import (
    add_biome_to_world,
    add_location_to_world,
    add_plot_to_world,
    parse_server_cli_options,
    reset_world_to_era,
)
from core.world_loader import (
    discover_world_ids,
    list_worlds_summary,
    load_world_package,
    save_world_package,
    validate_world_package,
)
from core.world_server import WorldServer
from main import AethelgardCLI


def _http_json(port: int, method: str, path: str, body=None):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    headers = {"Content-Type": "application/json"} if body is not None else {}
    payload = json.dumps(body).encode("utf-8") if body is not None else None
    conn.request(method, path, body=payload, headers=headers)
    resp = conn.getresponse()
    raw = resp.read().decode("utf-8")
    conn.close()
    return resp.status, json.loads(raw)


def test_all_seven_declarative_worlds_discovered_and_valid():
    """Todos los paquetes de `worlds/` son válidos y tienen recuentos no estáticos variados."""
    ids = discover_world_ids()
    expected = {
        "aethelgard_oakhaven_1200",
        "ostia_nova_100ce",
        "metropolis_nova_2026",
        "estacion_helios_2500",
        "soc_forja_alta",
        "soc_valle_fluvial",
        "soc_isla_bruma",
    }
    assert expected.issubset(set(ids))

    summaries = {w["scenario_id"]: w for w in list_worlds_summary()}
    assert {summaries[k]["biomes_count"] for k in expected} == {2, 3, 4, 20}
    assert {summaries[k]["plots_count"] for k in expected} == {1, 2, 3, 100}
    assert summaries["aethelgard_oakhaven_1200"]["locations_count"] == 162
    assert summaries["aethelgard_oakhaven_1200"]["npcs_count"] == 205

    for wid in expected:
        pkg = load_world_package(wid, validate=True)
        assert validate_world_package(pkg) == []

    # Verificar que BuildablePlot preserva cost_silver y description desde plots.json
    ws_ostia = WorldServer(enable_local_llm=False, scenario_id="ostia_nova_100ce")
    acueducto = ws_ostia.buildable_plots["solar_acueducto"]
    assert acueducto.cost_silver == 80.0
    assert "agua" in acueducto.description.lower()


def test_arbitrary_non_static_worlds_and_runtime_expansion(tmp_path):
    """Mundos con 1 bioma / 0 solares y 7 biomas / 5 solares funcionan sin asumir 20 biomas ni 'valle'."""
    worlds_root = str(tmp_path)

    # Mundo A: 1 único bioma, 0 pasos, 2 salas, 0 solares, 3 NPCs
    pkg_one = {
        "scenario_id": "islote_solitario",
        "era_id": "aethelgard_medieval",
        "name": "Islote Solitario del Faro",
        "hub_biome_id": "roca_faro",
        "biomes": [
            {
                "id": "roca_faro",
                "name": "Peñón del Faro",
                "short_name": "Faro",
                "icon": "🗼",
                "coords_2d": {"x": 500, "y": 350},
                "color": "#0284c7",
                "description": "Islote rocoso único en mitad del océano.",
                "refuge_location_id": "torre_faro",
                "refuge_name": "Torre del Faro",
                "leisure_location_id": "torre_faro",
                "terrain_type": "insular",
                "temperature_offset": -1.5,
                "initial_weather": "viento_fuerte",
                "climate_weights": {"viento_fuerte": 60, "despejado": 40},
                "neighbors": [],
            }
        ],
        "passes": [],
        "locations": [
            {"id": "torre_faro", "name": "Torre del Faro", "region": "roca_faro", "space_type": "public", "capacity": 12},
            {"id": "caseta_fareros", "name": "Caseta de Fareros", "region": "roca_faro", "space_type": "private", "owner_npc": "Anselmo", "capacity": 6},
        ],
        "plots": [],
        "npcs": [
            {"name": "Anselmo", "age": 48, "gender": "Masculino", "role": "Farero Mayor", "residence_id": "caseta_fareros", "workplace_id": "torre_faro", "hobby": "Observar mareas", "shift_type": "nocturnal", "pad": {"pleasure": 0.4, "arousal": 0.4, "dominance": 0.6}},
            {"name": "Celia", "age": 30, "gender": "Femenino", "role": "Cartógrafa Marina", "residence_id": "caseta_fareros", "workplace_id": "torre_faro", "hobby": "Medir corrientes", "shift_type": "diurnal", "pad": {"pleasure": 0.5, "arousal": 0.4, "dominance": 0.5}},
            {"name": "Paco", "age": 25, "gender": "Masculino", "role": "Pescador de Bajura", "residence_id": "caseta_fareros", "workplace_id": "torre_faro", "hobby": "Reparar redes", "shift_type": "diurnal", "pad": {"pleasure": 0.45, "arousal": 0.45, "dominance": 0.5}},
        ],
    }
    save_world_package("islote_solitario", pkg_one, worlds_dir=worlds_root)

    loaded_one = load_world_package("islote_solitario", worlds_dir=worlds_root)
    ws_one = WorldServer(enable_local_llm=False, scenario=Scenario.from_dict(loaded_one))
    assert list(ws_one.topology.biomes.keys()) == ["roca_faro"]
    assert len(ws_one.topology.passes) == 0
    assert len(ws_one.locations) == 2
    assert len(ws_one.buildable_plots) == 0
    assert ws_one.chronos.hub_biome_id == "roca_faro"
    assert set(ws_one.chronos.biome_weathers.keys()) == {"roca_faro"}

    atm = ws_one.chronos.advance_time(32)
    assert set(ws_one.chronos.biome_weathers.keys()) == {"roca_faro"}
    assert "valle" not in ws_one.chronos.biome_weathers
    assert atm["transit_matrix"]["total_passes"] == 0
    assert atm["local_biome"] == "roca_faro"

    ws_one.advance_simulation(4)
    wmap = ws_one.get_world_map()
    assert wmap["total_biomes"] == 1
    assert wmap["total_locations"] == 2
    assert wmap["total_plots"] == 0

    # Expansión dinámica en tiempo de ejecución: 1->2 biomas, 2->3 salas, 0->1 solar
    r_b = add_biome_to_world(
        ws_one,
        {
            "id": "arrecife_sur",
            "name": "Arrecife del Sur",
            "short_name": "Arrecife",
            "icon": "🪸",
            "coords_2d": {"x": 650, "y": 420},
            "color": "#14b8a6",
            "refuge_location_id": "muelle_sur",
            "refuge_name": "Muelle Sur",
            "neighbors": ["roca_faro"],
        },
    )
    assert r_b["success"] and r_b["biomes_count"] == 2 and r_b["passes_count"] == 1
    assert "arrecife_sur" in ws_one.chronos.biome_weathers
    r_l = add_location_to_world(ws_one, {"id": "muelle_sur", "name": "Muelle Sur", "region": "arrecife_sur"})
    assert r_l["success"] and r_l["total_locations"] == 3
    r_p = add_plot_to_world(ws_one, {"id": "solar_astillero_sur", "name": "Solar del Astillero", "region": "arrecife_sur", "area_m2": 90})
    assert r_p["success"] and r_p["total_plots"] == 1

    # Mundo B: fichero único `.json` con 7 biomas en anillo + enlace cruzado = 8 pasos, 14 salas, 5 solares
    biomes_7 = []
    locs_14 = []
    for i in range(7):
        bid = f"isla_{i}"
        nbs = [f"isla_{(i + 1) % 7}", f"isla_{(i - 1) % 7}"]
        if i == 0:
            nbs.append("isla_3")
        biomes_7.append({
            "id": bid,
            "name": f"Isla {i}",
            "short_name": f"I{i}",
            "icon": "🏝️",
            "coords_2d": {"x": 200 + i * 90, "y": 250 + (i % 2) * 120},
            "color": "#0ea5e9",
            "description": f"Territorio insular #{i}",
            "refuge_location_id": f"plaza_{i}",
            "refuge_name": f"Plaza {i}",
            "leisure_location_id": f"plaza_{i}",
            "terrain_type": "insular",
            "neighbors": nbs,
        })
        locs_14.append({"id": f"plaza_{i}", "name": f"Plaza {i}", "region": bid, "space_type": "public"})
        locs_14.append({"id": f"casa_{i}", "name": f"Casa {i}", "region": bid, "space_type": "private", "owner_npc": f"Habitante_{i}"})
    plots_5 = [{"id": f"solar_{i}", "name": f"Solar {i}", "region": f"isla_{i}", "area_m2": 80, "required_wood": 20, "required_stone": 20} for i in range(5)]
    npcs_7 = [
        {"name": f"Habitante_{i}", "age": 28 + i, "gender": "Femenino", "role": "Navegante", "residence_id": f"casa_{i}", "workplace_id": f"plaza_{i}", "hobby": "Cartografía", "shift_type": "diurnal", "pad": {"pleasure": 0.4, "arousal": 0.4, "dominance": 0.5}}
        for i in range(7)
    ]
    single_file_path = tmp_path / "archipielago_7.json"
    single_file_path.write_text(
        json.dumps({
            "scenario_id": "archipielago_7",
            "era_id": "aethelgard_medieval",
            "name": "Archipiélago de las 7 Islas",
            "hub_biome_id": "isla_0",
            "biomes": biomes_7,
            "locations": locs_14,
            "plots": plots_5,
            "npcs": npcs_7,
        }, ensure_ascii=False),
        encoding="utf-8",
    )

    loaded_7 = load_world_package("archipielago_7", worlds_dir=worlds_root)
    ws_7 = WorldServer(enable_local_llm=False, scenario=Scenario.from_dict(loaded_7))
    assert len(ws_7.topology.biomes) == 7
    assert len(ws_7.topology.passes) == 8
    assert len(ws_7.locations) == 14
    assert len(ws_7.buildable_plots) == 5
    sp_map = ws_7.get_spatial_map()
    assert sp_map["biomes_count"] == 7
    assert sp_map["total_passes"] == 8
    assert sp_map["total_locations"] == 14
    assert sp_map["total_plots"] == 5

    # BFS sobre el grafo de 7 biomas (sin usar el grafo estático de 20 biomas)
    route = ws_7.topology.find_travel_route("isla_0", "isla_4", ws_7.chronos.biome_weathers)
    assert route["can_travel"] is True
    assert route["route"][0] == "isla_0" and route["route"][-1] == "isla_4"
    assert len(route["route"]) == 3  # isla_0 -> isla_3 -> isla_4


def test_world_loader_validation_rejects_broken_references():
    """validate_world_package detecta biomas vacíos, duplicados y referencias rotas."""
    assert validate_world_package({"biomes": []})

    broken = {
        "biomes": [
            {"id": "b1", "name": "B1"},
            {"id": "b1", "name": "B1 Dup"},
        ],
        "passes": [{"id": "p1", "from_biome": "b1", "to_biome": "no_existe"}],
        "locations": [{"id": "l1", "name": "L1", "region": "region_fantasma"}],
        "plots": [{"id": "s1", "name": "S1", "region": "region_fantasma"}],
        "npcs": [{"name": "Test", "residence_id": "sala_inexistente", "workplace_id": "l1"}],
    }
    errs = validate_world_package(broken)
    joined = " | ".join(errs)
    assert "duplicado" in joined.lower()
    assert "no_existe" in joined
    assert "region_fantasma" in joined
    assert "sala_inexistente" in joined


def test_neighboring_societies_playable_with_own_topology_and_weather_blocks():
    """Las 3 sociedades vecinas tienen sus propios biomas, salas, solares, refugios y bloqueos climáticos."""
    ws_base = WorldServer(enable_local_llm=False)
    for soc_id in ("soc_forja_alta", "soc_valle_fluvial", "soc_isla_bruma"):
        assert ws_base.multi_society.societies[soc_id].scenario_id == soc_id

    ws_forja = WorldServer(enable_local_llm=False, scenario_id="soc_forja_alta")
    assert len(ws_forja.topology.biomes) == 3
    assert len(ws_forja.topology.passes) == 2
    assert len(ws_forja.locations) == 7
    assert len(ws_forja.buildable_plots) == 3
    assert "Maestra Ingrid" in ws_forja.npcs

    # Forzar nieve en vetas_hierro_azul -> bloquea pass_forja_vetas y recomienda refugio propio de la sociedad
    ws_forja.chronos.biome_weathers["vetas_hierro_azul"] = "nieve"
    ws_forja.chronos.biome_weathers["ciudadela_forja"] = "despejado"
    perm = ws_forja.request_entry_permission(
        location_id="mina_hierro_azul",
        player_name="Viajero",
        from_location_id="salon_fragua_mayor",
    )
    assert perm["allowed"] is False
    assert perm["weather_blocked"] is True
    assert perm["recommended_refuge_id"] == "salon_fragua_mayor"
    assert "taberna_el_roble" not in json.dumps(perm).lower()
    assert "vetas_hierro_azul" in ws_forja.get_climate_disrupted_biomes()

    # Verificar también las otras dos sociedades vecinas
    ws_valle = WorldServer(enable_local_llm=False, scenario_id="soc_valle_fluvial")
    assert len(ws_valle.topology.biomes) == 3 and "Hidróloga Mireia" in ws_valle.npcs
    ws_isla = WorldServer(enable_local_llm=False, scenario_id="soc_isla_bruma")
    assert len(ws_isla.topology.biomes) == 2 and len(ws_isla.topology.passes) == 1 and "Navegante Orfeo" in ws_isla.npcs


def test_http_api_v2_worlds_reset_by_scenario_and_cli_worlds():
    """GET /api/v2/worlds, POST /api/v2/world/reset con scenario_id y CLI /worlds + --scenario."""
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    try:
        st, w_list = _http_json(port, "GET", "/api/v2/worlds")
        assert st == 200
        assert len(w_list["worlds"]) >= 7
        ids = {w["scenario_id"] for w in w_list["worlds"]}
        assert {"aethelgard_oakhaven_1200", "soc_forja_alta", "soc_isla_bruma"}.issubset(ids)

        # Resetear directamente por scenario_id (sin pasar era_id) a una sociedad vecina de 2 biomas
        st_r, res_r = _http_json(port, "POST", "/api/v2/world/reset", {"scenario_id": "soc_isla_bruma"})
        assert st_r == 200 and res_r["success"] is True
        assert res_r["scenario_id"] == "soc_isla_bruma"
        assert res_r["era_status"]["biomes_count"] == 2
        assert res_r["era_status"]["locations_count"] == 5
        assert res_r["era_status"]["plots_count"] == 2

        st_w, w_map = _http_json(port, "GET", "/api/world")
        assert st_w == 200 and w_map["total_biomes"] == 2 and w_map["total_locations"] == 5 and w_map["total_plots"] == 2

        st_sp, sp_map = _http_json(port, "GET", "/api/spatial/map")
        assert st_sp == 200 and sp_map["biomes_count"] == 2 and sp_map["total_passes"] == 1

        st_tr, tr_res = _http_json(port, "GET", "/api/spatial/transit")
        assert st_tr == 200 and tr_res["scenario_id"] == "soc_isla_bruma"

        # Scenario inexistente -> HTTP 400 limpio (nunca 500)
        st_bad, bad_res = _http_json(port, "POST", "/api/v2/world/reset", {"scenario_id": "mundo_inexistente_xyz"})
        assert st_bad == 400 and bad_res["success"] is False
    finally:
        reset_world_to_era(api_server.world_server, era_id="aethelgard_medieval", city_market=api_server.city_market)
        httpd.shutdown()
        httpd.server_close()

    # CLI --scenario y /worlds
    opts = parse_server_cli_options(["--port", "8099", "--host", "127.0.0.1", "--scenario", "soc_forja_alta"])
    assert opts == {
        "port": 8099,
        "host": "127.0.0.1",
        "era_id": None,
        "scenario_id": "soc_forja_alta",
        "seed": None,
        "mode": None,
    }

    cli = AethelgardCLI(enable_local_llm=False, scenario_id="soc_forja_alta")
    assert cli.world_server.scenario.scenario_id == "soc_forja_alta"
    assert len(cli.world_server.topology.biomes) == 3
    assert cli.execute_command("/worlds") is True
    assert cli.execute_command("/worlds load soc_valle_fluvial") is True
    assert cli.world_server.scenario.scenario_id == "soc_valle_fluvial"
    assert len(cli.world_server.topology.biomes) == 3


def test_frontend_dynamic_selectors_and_line_budgets():
    """Verifica selectores dinámicos en frontend y que todos los budgets arquitectónicos se respeten."""
    html = pathlib.Path("web/index.html").read_text(encoding="utf-8")
    assert len(html.splitlines()) < 2000
    assert 'id="v2-world-select"' in html
    assert "v2LoadSelectedWorld()" in html

    # `#plot-region-filter` y `#carto-jump-biome` ya no hardcodean 12/20 opciones fijas en HTML
    plot_sel = re.search(r'<select[^>]+id="plot-region-filter"[^>]*>(.*?)</select>', html, re.S)
    assert plot_sel and len(re.findall(r"<option\b", plot_sel.group(1))) == 1
    jump_sel = re.search(r'<select[^>]+id="carto-jump-biome"[^>]*>(.*?)</select>', html, re.S)
    assert jump_sel and len(re.findall(r"<option\b", jump_sel.group(1))) == 1

    # Invalidación dinámica de caché de terreno en cartography_engine.js y sin texto fijo "20 BIOMAS • 162 SALAS"
    carto_js = pathlib.Path("web/cartography_engine.js").read_text(encoding="utf-8")
    assert "cartoTerrainSignature" in carto_js
    assert "20 BIOMAS • 162 SALAS" not in carto_js

    # Budgets estrictos de arquitectura
    assert len(pathlib.Path("core/world_server.py").read_text(encoding="utf-8").splitlines()) < 600
    assert len(pathlib.Path("server.py").read_text(encoding="utf-8").splitlines()) < 260
    assert len(pathlib.Path("main.py").read_text(encoding="utf-8").splitlines()) < 180
