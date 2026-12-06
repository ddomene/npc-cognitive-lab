"""
Servicio Multiépoca, Migración de Época y Topología Espacial Dinámica
(`core/services/era_world_service.py`) — mantiene `WorldServer` como Facade compacto (<600 líneas).
"""
from dataclasses import asdict
from typing import Any, Dict
import math

from core.era_engine import EraRegistry, MigrationRecord
from core.spatial_topology import SpatialTopologyNetwork
from core.world_catalog import REGIONS


def get_era_status(ws: Any) -> Dict[str, Any]:
    """Devuelve el estado auditable del paquete de época, escenario y migraciones aplicadas."""
    return {
        "engine_version": ws.engine_version,
        "schema_version": ws.schema_version,
        "era_id": ws.era_package.era_id,
        "era_name": ws.era_package.name,
        "era_version": ws.era_package.version,
        "scenario_id": ws.scenario.scenario_id,
        "scenario_name": ws.scenario.name,
        "mode": ws.scenario.mode,
        "calendar_year": ws.chronos.calendar_year,
        "formatted_calendar_year": ws.chronos.formatted_calendar_year,
        "currency": asdict(ws.era_package.currency),
        "communication_profile": ws.era_package.get_communication_profile(),
        "travel_profile": ws.era_package.get_travel_profile(),
        "factions_count": len(ws.era_package.factions),
        "institutions_count": len(ws.era_package.institutions),
        "locations_count": len(ws.locations),
        "npcs_count": len(ws.npcs),
        "migrations": [m.to_dict() for m in ws.migrations],
        "available_eras": EraRegistry.list_eras_summary(),
    }


def switch_era(ws: Any, target_era_id: str, force: bool = False, reason: str = "evolucion_continua") -> Dict[str, Any]:
    """
    Migra el mundo vivo a otro EraPackage conservando NPCs, familias, relaciones,
    memorias y cronología (PDF 2 §8.2: cambiar de época sin borrar la identidad del mundo).
    """
    with ws.state_lock:
        target_era = EraRegistry.get_era(target_era_id)
        compat = EraRegistry.evaluate_compatibility(ws.era_package, target_era)
        if not compat["compatible"] and not force:
            return {
                "success": False,
                "error": f"Transición directa '{ws.era_package.era_id}' -> '{target_era_id}' requiere regla explícita o force=True.",
                "compatibility": compat,
            }
        old_era_id = ws.era_package.era_id
        faction_map = compat.get("faction_map", {})
        remapped = ws.governance.remap_factions_for_era(
            target_era, faction_map, ws.npcs, ws.locations
        )
        ws.era_package = target_era
        ws.chronos.year_suffix = target_era.calendar.year_suffix
        for aname, ag in ws.active_agents.items():
            if hasattr(ag.sheet, "institutions"):
                new_fid = ws.governance.npc_factions.get(aname)
                if new_fid:
                    ag.sheet.institutions.factions = [new_fid]

        rec = MigrationRecord(
            migration_id=f"mig_{ws.chronos.tick}_{len(ws.migrations) + 1:03d}",
            from_engine_version=ws.engine_version,
            to_engine_version=ws.engine_version,
            from_era_id=old_era_id,
            to_era_id=target_era.era_id,
            applied_tick=ws.chronos.tick,
            changes=[
                f"Paquete de época actualizado: {old_era_id} -> {target_era.era_id} ({reason})",
                f"Facciones remapeadas para {remapped} habitantes sin pérdida de memoria ni genealogía.",
                f"Moneda operativa: {target_era.currency.name} ({target_era.currency.symbol}).",
            ],
            compatibility_mode=compat.get("mode", "transition_rule"),
        )
        ws.migrations.append(rec)
        if hasattr(ws, "world_history"):
            ws.world_history.record_event(
                event_type="era_transition",
                tick=ws.chronos.tick,
                calendar_year=ws.chronos.calendar_year,
                location_id="world",
                region="global",
                action_summary=(
                    f"Transición de época '{old_era_id}' -> '{target_era.era_id}' ({reason}); "
                    f"{remapped} habitantes migrados sin pérdida de historia."
                ),
                metadata={"migration_id": rec.migration_id, "from_era": old_era_id, "to_era": target_era.era_id},
            )
        return {
            "success": True,
            "migration": rec.to_dict(),
            "remapped_npcs": remapped,
            "era_status": get_era_status(ws),
        }


def get_spatial_map(ws: Any) -> Dict[str, Any]:
    """Devuelve el Grafo Espacial Completo del escenario activo (20 biomas en Aethelgard o biomas del Scenario)."""
    active_biomes = (
        ws.scenario.biomes
        if (not ws.scenario.use_default_aethelgard_catalog and ws.scenario.biomes)
        else SpatialTopologyNetwork.BIOMES
    )
    default_biome_id = next(iter(active_biomes.keys()))
    biomes_dict = {}
    for b_id, b_node in active_biomes.items():
        w_obj = ws.chronos.get_weather_for_biome(b_id)
        temp = ws.chronos.calculate_temperature(b_id)
        biomes_dict[b_id] = {
            "id": b_id,
            "name": b_node.name,
            "short_name": b_node.short_name,
            "icon": b_node.icon,
            "coords": b_node.coords_2d,
            "color": b_node.color,
            "description": b_node.description,
            "refuge_id": b_node.refuge_location_id,
            "refuge_name": b_node.refuge_name,
            "terrain_type": b_node.terrain_type,
            "weather": {
                "id": w_obj.id,
                "name": w_obj.name,
                "icon": w_obj.icon,
                "temperature": temp,
                "wind_kmh": w_obj.wind_speed_kmh,
                "precipitation": w_obj.precipitation,
                "description": w_obj.description,
            },
        }

    if ws.scenario.use_default_aethelgard_catalog:
        transit_info = SpatialTopologyNetwork.evaluate_transit_matrix(ws.chronos.biome_weathers)
    else:
        passes = []
        seen_edges = set()
        for b_id, b_node in active_biomes.items():
            for nb in getattr(b_node, "neighbors", []):
                edge = tuple(sorted((b_id, nb)))
                if edge in seen_edges or nb not in active_biomes:
                    continue
                seen_edges.add(edge)
                resilience = float(ws.era_package.get_travel_profile().get("weather_resilience", 0.0))
                blocked = (
                    resilience < 0.70
                    and ws.chronos.biome_weathers.get(b_id) == "tormenta"
                    and ws.chronos.biome_weathers.get(nb) == "tormenta"
                )
                passes.append({
                    "id": f"pass_{edge[0]}_{edge[1]}",
                    "from_biome": edge[0],
                    "to_biome": edge[1],
                    "is_open": not blocked,
                    "status": "blocked" if blocked else "open",
                })
        open_cnt = sum(1 for p in passes if p["is_open"])
        transit_info = {
            "passes": passes,
            "total_passes": len(passes),
            "open_passes": open_cnt,
            "blocked_passes": len(passes) - open_cnt,
        }

    locations_data = []
    locs_by_biome: Dict[str, list] = {}
    for loc in ws.locations.values():
        locs_by_biome.setdefault(loc.region, []).append(loc)

    fallback_biome = active_biomes[default_biome_id]
    for b_id, loc_list in locs_by_biome.items():
        b_coords = active_biomes.get(b_id, fallback_biome).coords_2d
        radius = 65
        for idx, loc in enumerate(loc_list):
            angle = (idx / max(1, len(loc_list))) * 2 * math.pi
            lx = int(b_coords["x"] + math.cos(angle) * radius)
            ly = int(b_coords["y"] + math.sin(angle) * radius)
            locations_data.append({
                "id": loc.id,
                "name": loc.name,
                "region": loc.region,
                "space_type": loc.space_type,
                "owner_npc": loc.owner_npc,
                "description": loc.description,
                "occupants": loc.occupants,
                "occupants_count": len(loc.occupants),
                "coords_2d": {"x": lx, "y": ly},
            })

    return {
        "era_id": ws.era_package.era_id,
        "scenario_id": ws.scenario.scenario_id,
        "travel_profile": ws.era_package.get_travel_profile(),
        "communication_profile": ws.era_package.get_communication_profile(),
        "biomes": biomes_dict,
        "passes": transit_info["passes"],
        "total_passes": transit_info["total_passes"],
        "open_passes": transit_info["open_passes"],
        "blocked_passes": transit_info["blocked_passes"],
        "locations": locations_data,
        "total_locations": len(locations_data),
        "chronos": ws.chronos.get_atmospheric_state(default_biome_id),
    }


def get_world_map(ws: Any) -> Dict[str, Any]:
    """Devuelve la topología de regiones, lugares y parcelas de construcción."""
    world_title = (
        "Aethelgard (Mundo Vivo Orgánico a Gran Escala)"
        if ws.scenario.use_default_aethelgard_catalog
        else f"{ws.scenario.name} [{ws.era_package.name}]"
    )
    return {
        "world_name": world_title,
        "era_id": ws.era_package.era_id,
        "scenario_id": ws.scenario.scenario_id,
        "regions": REGIONS if ws.scenario.use_default_aethelgard_catalog else {bid: b.name for bid, b in ws.scenario.biomes.items()},
        "locations": [asdict(loc) for loc in ws.locations.values()],
        "buildable_plots": [asdict(p) for p in ws.buildable_plots.values()],
        "total_locations": len(ws.locations),
        "total_plots": len(ws.buildable_plots),
        "total_npcs": len(ws.npcs),
        "chronos": ws.chronos.get_atmospheric_state(),
        "simulation_events_count": len(ws.simulation.autonomous_events_log),
    }
