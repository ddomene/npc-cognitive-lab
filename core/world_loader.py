"""
Cargador y Validador Declarativo de Mundos / Sociedades (`core/world_loader.py`).

Desacopla por completo los biomas, pasos/rutas inter-bioma, salas (locations), solares
edificables (plots) y población inicial (npcs) del código Python, permitiendo que cada
época, escenario o sociedad cargue su propia geografía desde `worlds/<world_id>/` con
cantidades completamente arbitrarias de biomas (1..N), salas (1..M) y solares (0..K).
"""
from __future__ import annotations

import copy
import json
import os
from typing import Any, Dict, List, Optional, Tuple

WORLDS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "worlds",
)

# Caché de cadenas JSON sin mutar (cada carga devuelve copias frescas vía json.loads)
_RAW_WORLD_CACHE: Dict[str, str] = {}


def _read_json_cached(path: str) -> Any:
    mtime = os.path.getmtime(path)
    cache_key = f"{path}::{mtime}"
    raw = _RAW_WORLD_CACHE.get(cache_key)
    if raw is None:
        with open(path, "r", encoding="utf-8") as fh:
            raw = fh.read()
        _RAW_WORLD_CACHE[cache_key] = raw
    return json.loads(raw)


def clear_world_loader_cache():
    """Limpia la caché de archivos JSON (útil si se editan mundos en disco en caliente)."""
    _RAW_WORLD_CACHE.clear()


def discover_world_ids(worlds_dir: str = WORLDS_DIR) -> List[str]:
    """Descubre dinámicamente todos los paquetes territoriales válidos dentro de `worlds/`."""
    if not os.path.isdir(worlds_dir):
        return []
    found: List[str] = []
    for entry in sorted(os.listdir(worlds_dir)):
        full = os.path.join(worlds_dir, entry)
        if os.path.isdir(full) and os.path.isfile(os.path.join(full, "manifest.json")):
            found.append(entry)
        elif os.path.isfile(full) and entry.endswith(".json"):
            found.append(entry[:-5])
    return found


def validate_world_package(pkg: Dict[str, Any]) -> List[str]:
    """
    Valida la integridad referencial de un paquete territorial sin imponer recuentos fijos
    de biomas, salas ni solares (admite 1..N biomas, 1..M salas, 0..K solares).
    Devuelve una lista de errores (vacía si el paquete es válido).
    """
    errors: List[str] = []
    biomes = pkg.get("biomes") or []
    passes = pkg.get("passes") or []
    locations = pkg.get("locations") or []
    plots = pkg.get("plots") or []
    npcs = pkg.get("npcs") or []

    if not isinstance(biomes, list) or len(biomes) == 0:
        errors.append("El paquete debe definir al menos 1 bioma en 'biomes'.")
        return errors

    biome_ids = set()
    for idx, b in enumerate(biomes):
        bid = b.get("id") if isinstance(b, dict) else None
        if not bid:
            errors.append(f"Bioma #{idx} sin 'id'.")
            continue
        if bid in biome_ids:
            errors.append(f"Bioma duplicado: '{bid}'.")
        biome_ids.add(bid)

    for p in passes:
        fa, fb = p.get("from_biome"), p.get("to_biome")
        if fa not in biome_ids or fb not in biome_ids:
            errors.append(f"Paso '{p.get('id')}' referencia bioma inexistente ({fa} -> {fb}).")

    if not isinstance(locations, list) or len(locations) == 0:
        errors.append("El paquete debe definir al menos 1 sala en 'locations'.")
    loc_ids = set()
    for loc in locations:
        lid = loc.get("id")
        reg = loc.get("region")
        if not lid:
            errors.append("Sala sin 'id'.")
            continue
        if lid in loc_ids:
            errors.append(f"Sala duplicada: '{lid}'.")
        loc_ids.add(lid)
        if reg not in biome_ids:
            errors.append(f"Sala '{lid}' apunta a bioma inexistente '{reg}'.")

    plot_ids = set()
    for pl in plots:
        pid = pl.get("id")
        reg = pl.get("region")
        if not pid:
            errors.append("Solar sin 'id'.")
            continue
        if pid in plot_ids:
            errors.append(f"Solar duplicado: '{pid}'.")
        plot_ids.add(pid)
        if reg not in biome_ids:
            errors.append(f"Solar '{pid}' apunta a bioma inexistente '{reg}'.")

    for npc in npcs:
        nname = npc.get("name", "?")
        for field_key in ("residence_id", "workplace_id"):
            val = npc.get(field_key)
            if val and loc_ids and val not in loc_ids:
                errors.append(f"NPC '{nname}' tiene {field_key}='{val}' que no existe en locations.")

    return errors


def _normalize_biomes_and_passes(raw_biomes: List[Dict[str, Any]],
                                 raw_passes: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Sincroniza bidireccionalmente `biomes[*].neighbors` y `passes` para que ambos sean consistentes."""
    biomes = [copy.deepcopy(b) for b in raw_biomes]
    passes = [copy.deepcopy(p) for p in raw_passes]
    by_id = {b["id"]: b for b in biomes if "id" in b}

    # Si no se declararon passes explícitos, derivarlos desde neighbors
    seen_edges = set()
    for p in passes:
        a, b = p.get("from_biome"), p.get("to_biome")
        if a in by_id and b in by_id:
            edge = tuple(sorted((a, b)))
            seen_edges.add(edge)
            by_id[a].setdefault("neighbors", [])
            by_id[b].setdefault("neighbors", [])
            if b not in by_id[a]["neighbors"]:
                by_id[a]["neighbors"].append(b)
            if a not in by_id[b]["neighbors"]:
                by_id[b]["neighbors"].append(a)

    for b in biomes:
        bid = b["id"]
        for nb in list(b.get("neighbors") or []):
            if nb not in by_id or nb == bid:
                continue
            edge = tuple(sorted((bid, nb)))
            if edge not in seen_edges:
                seen_edges.add(edge)
                passes.append({
                    "id": f"pass_{edge[0]}_{edge[1]}",
                    "from_biome": edge[0],
                    "to_biome": edge[1],
                    "name": f"Ruta {by_id[edge[0]].get('short_name', edge[0])} — {by_id[edge[1]].get('short_name', edge[1])}",
                    "pass_type": "road",
                    "distance_km": 4.0,
                    "blocked_by": ["tormenta"],
                    "hazard_narrative": f"Temporal severo corta temporalmente la conexión entre {by_id[edge[0]].get('name', edge[0])} y {by_id[edge[1]].get('name', edge[1])}.",
                })
    return biomes, passes


def _validate_safe_world_id(world_id: str, worlds_dir: str) -> Tuple[str, str]:
    """Confina `world_id` dentro de `worlds_dir` para impedir path traversal (H3)."""
    cleaned = str(world_id or "").strip()
    if not cleaned or "/" in cleaned or "\\" in cleaned or ".." in cleaned or "\x00" in cleaned:
        raise ValueError(f"Identificador de mundo inválido o inseguro: '{world_id}'.")
    if os.path.isabs(cleaned) or ":" in cleaned:
        raise ValueError(f"Identificador de mundo no puede ser una ruta absoluta: '{world_id}'.")
    base_real = os.path.realpath(worlds_dir)
    dir_real = os.path.realpath(os.path.join(base_real, cleaned))
    file_real = os.path.realpath(os.path.join(base_real, f"{cleaned}.json"))
    for cand in (dir_real, file_real):
        try:
            inside = os.path.commonpath([cand, base_real]) == base_real
        except ValueError:
            inside = False
        if not inside or cand == base_real:
            raise ValueError(f"Ruta de mundo fuera del directorio autorizado: '{world_id}'.")
    return dir_real, file_real


def load_world_package(world_id: str, worlds_dir: str = WORLDS_DIR, validate: bool = True) -> Dict[str, Any]:
    """
    Carga un paquete territorial completo desde:
      - Directorio `worlds/<world_id>/` (`manifest.json`, `biomes.json`, `locations.json`, `plots.json`, `npcs.json` o `npcs_file`), o
      - Fichero único `worlds/<world_id>.json`.
    Devuelve copias frescas e independientes listas para construir `Scenario` / `SpatialTopologyNetwork`.
    """
    dir_path, single_file = _validate_safe_world_id(world_id, worlds_dir)

    if os.path.isdir(dir_path) and os.path.isfile(os.path.join(dir_path, "manifest.json")):
        manifest = _read_json_cached(os.path.join(dir_path, "manifest.json"))
        biomes_path = os.path.join(dir_path, manifest.get("biomes_file", "biomes.json"))
        locs_path = os.path.join(dir_path, manifest.get("locations_file", "locations.json"))
        plots_path = os.path.join(dir_path, manifest.get("plots_file", "plots.json"))
        npcs_rel = manifest.get("npcs_file", "npcs.json")
        npcs_path = os.path.normpath(os.path.join(dir_path, npcs_rel))

        biomes_doc = _read_json_cached(biomes_path) if os.path.isfile(biomes_path) else {}
        if isinstance(biomes_doc, list):
            raw_biomes, raw_passes = biomes_doc, []
        else:
            raw_biomes = biomes_doc.get("biomes", [])
            raw_passes = biomes_doc.get("passes", [])
        locations = _read_json_cached(locs_path) if os.path.isfile(locs_path) else []
        plots = _read_json_cached(plots_path) if os.path.isfile(plots_path) else []
        npcs = _read_json_cached(npcs_path) if os.path.isfile(npcs_path) else []
    elif os.path.isfile(single_file):
        doc = _read_json_cached(single_file)
        manifest = doc.get("manifest", doc)
        raw_biomes = doc.get("biomes", [])
        raw_passes = doc.get("passes", [])
        locations = doc.get("locations", [])
        plots = doc.get("plots", [])
        npcs = doc.get("npcs", [])
    else:
        raise FileNotFoundError(
            f"Paquete de mundo '{world_id}' no encontrado en '{worlds_dir}'. "
            f"Disponibles: {discover_world_ids(worlds_dir)}"
        )

    biomes, passes = _normalize_biomes_and_passes(raw_biomes, raw_passes)
    hub_biome = manifest.get("hub_biome_id") or (biomes[0]["id"] if biomes else "valle")
    pkg = {
        "scenario_id": manifest.get("scenario_id", world_id),
        "era_id": manifest.get("era_id", "aethelgard_medieval"),
        "society_id": manifest.get("society_id"),
        "name": manifest.get("name", world_id),
        "description": manifest.get("description", ""),
        "mode": manifest.get("mode", "independent"),
        "start_year": manifest.get("start_year"),
        "seed": int(manifest.get("seed", 42)),
        "demography_mode": manifest.get("demography_mode", "lab"),
        "hub_biome_id": hub_biome,
        "use_default_aethelgard_catalog": bool(manifest.get("use_default_aethelgard_catalog", False)),
        "initial_events": list(manifest.get("initial_events") or []),
        "biomes": biomes,
        "passes": passes,
        "locations": locations,
        "plots": plots,
        "npcs": npcs,
    }
    if validate:
        errs = validate_world_package(pkg)
        if errs:
            raise ValueError(f"Paquete de mundo '{world_id}' inválido: {'; '.join(errs)}")
    return pkg


def list_worlds_summary(worlds_dir: str = WORLDS_DIR) -> List[Dict[str, Any]]:
    """Devuelve resumen ligero (conteos reales dinámicos) de todos los mundos/sociedades en `worlds/`."""
    out: List[Dict[str, Any]] = []
    for wid in discover_world_ids(worlds_dir):
        pkg = load_world_package(wid, worlds_dir=worlds_dir, validate=False)
        out.append({
            "world_id": wid,
            "scenario_id": pkg["scenario_id"],
            "era_id": pkg["era_id"],
            "society_id": pkg.get("society_id"),
            "name": pkg["name"],
            "description": pkg["description"],
            "mode": pkg["mode"],
            "start_year": pkg["start_year"],
            "hub_biome_id": pkg["hub_biome_id"],
            "biomes_count": len(pkg["biomes"]),
            "passes_count": len(pkg["passes"]),
            "locations_count": len(pkg["locations"]),
            "plots_count": len(pkg["plots"]),
            "npcs_count": len(pkg["npcs"]),
        })
    return out


def save_world_package(world_id: str, pkg: Dict[str, Any], worlds_dir: str = WORLDS_DIR,
                       npcs_file: Optional[str] = None) -> str:
    """Guarda un paquete territorial en `worlds/<world_id>/` tras validar integridad referencial."""
    errs = validate_world_package(pkg)
    if errs:
        raise ValueError(f"No se puede guardar mundo '{world_id}': {'; '.join(errs)}")
    out_dir = os.path.join(worlds_dir, world_id)
    os.makedirs(out_dir, exist_ok=True)
    manifest = {
        "scenario_id": pkg.get("scenario_id", world_id),
        "era_id": pkg.get("era_id", "aethelgard_medieval"),
        "society_id": pkg.get("society_id"),
        "name": pkg.get("name", world_id),
        "description": pkg.get("description", ""),
        "mode": pkg.get("mode", "independent"),
        "start_year": pkg.get("start_year"),
        "seed": int(pkg.get("seed", 42)),
        "demography_mode": pkg.get("demography_mode", "lab"),
        "hub_biome_id": pkg.get("hub_biome_id") or pkg["biomes"][0]["id"],
        "use_default_aethelgard_catalog": bool(pkg.get("use_default_aethelgard_catalog", False)),
        "initial_events": pkg.get("initial_events") or [],
    }
    if npcs_file:
        manifest["npcs_file"] = npcs_file
    with open(os.path.join(out_dir, "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    with open(os.path.join(out_dir, "biomes.json"), "w", encoding="utf-8") as fh:
        json.dump({"biomes": pkg["biomes"], "passes": pkg.get("passes", [])}, fh, ensure_ascii=False, indent=2)
    with open(os.path.join(out_dir, "locations.json"), "w", encoding="utf-8") as fh:
        json.dump(pkg["locations"], fh, ensure_ascii=False, indent=2)
    with open(os.path.join(out_dir, "plots.json"), "w", encoding="utf-8") as fh:
        json.dump(pkg.get("plots", []), fh, ensure_ascii=False, indent=2)
    if not npcs_file:
        with open(os.path.join(out_dir, "npcs.json"), "w", encoding="utf-8") as fh:
            json.dump(pkg.get("npcs", []), fh, ensure_ascii=False, indent=2)
    clear_world_loader_cache()
    return out_dir
