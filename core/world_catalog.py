# -*- coding: utf-8 -*-
"""
Catálogo Dinámico de Mundos y Territorios (`core/world_catalog.py`).

Carga dinámicamente biomas/regiones, salas (`LocationSpace`), solares edificables (`BuildablePlot`)
y población inicial (`npcs`) desde los paquetes declarativos en `worlds/<world_id>/` mediante
`core/world_loader.py`, sin imponer recuentos estáticos de biomas, salas ni solares.

Por retrocompatibilidad con v40, las funciones sin argumentos (`REGIONS`, `get_all_locations()`,
`get_all_plots()`, `get_all_npcs()`) cargan el paquete por defecto `aethelgard_oakhaven_1200`.
"""
import copy
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional, Tuple

from core.world_loader import WORLDS_DIR, load_world_package


@dataclass
class LocationSpace:
    id: str
    name: str
    region: str
    space_type: str  # 'public', 'commercial', 'private'
    owner_npc: Optional[str] = None
    description: str = ""
    capacity: int = 35
    occupants: List[str] = field(default_factory=list)
    is_locked: bool = False


@dataclass
class BuildablePlot:
    id: str
    name: str
    region: str
    area_m2: int
    required_wood: int
    required_stone: int
    current_wood: int = 0
    current_stone: int = 0
    is_constructed: bool = False
    building_name: Optional[str] = None
    builder_id: Optional[str] = None
    cost_silver: Optional[float] = None
    description: str = ""


DEFAULT_WORLD_ID = "aethelgard_oakhaven_1200"


def _location_from_dict(ld: Dict[str, Any]) -> LocationSpace:
    return LocationSpace(
        id=ld["id"],
        name=ld["name"],
        region=ld["region"],
        space_type=ld.get("space_type", "public"),
        owner_npc=ld.get("owner_npc"),
        description=ld.get("description", ""),
        capacity=int(ld.get("capacity", 35)),
        occupants=list(ld.get("occupants") or []),
        is_locked=bool(ld.get("is_locked", False)),
    )


def _plot_from_dict(pd: Dict[str, Any]) -> BuildablePlot:
    return BuildablePlot(
        id=pd["id"],
        name=pd["name"],
        region=pd["region"],
        area_m2=int(pd.get("area_m2", 120)),
        required_wood=int(pd.get("required_wood", 40)),
        required_stone=int(pd.get("required_stone", 50)),
        current_wood=int(pd.get("current_wood", 0)),
        current_stone=int(pd.get("current_stone", 0)),
        is_constructed=bool(pd.get("is_constructed", False)),
        building_name=pd.get("building_name"),
        builder_id=pd.get("builder_id"),
        cost_silver=pd.get("cost_silver"),
        description=pd.get("description", ""),
    )


def get_regions(world_id: str = DEFAULT_WORLD_ID, worlds_dir: str = WORLDS_DIR) -> List[Dict[str, str]]:
    """Devuelve copias frescas de las regiones/biomas declarados en `worlds/<world_id>/biomes.json`."""
    pkg = load_world_package(world_id, worlds_dir=worlds_dir)
    return [
        {
            "id": b["id"],
            "name": b["name"],
            "bioma": b.get("bioma") or b.get("description", ""),
        }
        for b in pkg["biomes"]
    ]


def get_all_locations(world_id: str = DEFAULT_WORLD_ID, worlds_dir: str = WORLDS_DIR) -> List[LocationSpace]:
    """Devuelve copias frescas de todas las salas/ubicaciones de un paquete de mundo."""
    pkg = load_world_package(world_id, worlds_dir=worlds_dir)
    return [_location_from_dict(ld) for ld in pkg["locations"]]


def get_all_plots(world_id: str = DEFAULT_WORLD_ID, worlds_dir: str = WORLDS_DIR) -> List[BuildablePlot]:
    """Devuelve copias frescas de todos los solares edificables de un paquete de mundo."""
    pkg = load_world_package(world_id, worlds_dir=worlds_dir)
    return [_plot_from_dict(pd) for pd in pkg["plots"]]


def get_all_npcs(world_id: str = DEFAULT_WORLD_ID, worlds_dir: str = WORLDS_DIR) -> List[Dict[str, Any]]:
    """Devuelve copias frescas e independientes de la población NPC de un paquete de mundo."""
    pkg = load_world_package(world_id, worlds_dir=worlds_dir)
    return copy.deepcopy(pkg["npcs"])


def get_world_catalog(
    world_id: str = DEFAULT_WORLD_ID,
    worlds_dir: str = WORLDS_DIR,
) -> Tuple[List[Dict[str, str]], List[LocationSpace], List[BuildablePlot], List[Dict[str, Any]]]:
    """Carga en una sola llamada (regiones, salas, solares, npcs) de cualquier mundo en `worlds/`."""
    pkg = load_world_package(world_id, worlds_dir=worlds_dir)
    regions = [
        {"id": b["id"], "name": b["name"], "bioma": b.get("bioma") or b.get("description", "")}
        for b in pkg["biomes"]
    ]
    locations = [_location_from_dict(ld) for ld in pkg["locations"]]
    plots = [_plot_from_dict(pd) for pd in pkg["plots"]]
    npcs = copy.deepcopy(pkg["npcs"])
    return regions, locations, plots, npcs


# Regiones por defecto (Aethelgard Oakhaven) cargadas dinámicamente desde worlds/aethelgard_oakhaven_1200/
REGIONS: List[Dict[str, str]] = get_regions(DEFAULT_WORLD_ID)
