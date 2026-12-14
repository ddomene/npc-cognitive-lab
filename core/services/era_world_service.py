"""
Servicio Multiépoca, Migración de Época y Topología Espacial Dinámica
(`core/services/era_world_service.py`) — mantiene `WorldServer` como Facade compacto (<600 líneas).
"""
from dataclasses import asdict
from typing import Any, Dict, List, Optional, Tuple
import math
import os

from core.era_engine import EraRegistry, MigrationRecord
from core.spatial_topology import BiomeNode, SpatialPass, SpatialTopologyNetwork
from core.world_catalog import LocationSpace, BuildablePlot


def get_era_status(ws: Any) -> Dict[str, Any]:
    """Devuelve el estado auditable del paquete de época, escenario, topología dinámica y migraciones."""
    topo = getattr(ws, "topology", SpatialTopologyNetwork)
    biomes = getattr(topo, "biomes", SpatialTopologyNetwork.BIOMES)
    passes = getattr(topo, "passes", SpatialTopologyNetwork.PASSES)
    return {
        "engine_version": ws.engine_version,
        "schema_version": ws.schema_version,
        "era_id": ws.era_package.era_id,
        "era_name": ws.era_package.name,
        "era_version": ws.era_package.version,
        "scenario_id": ws.scenario.scenario_id,
        "scenario_name": ws.scenario.name,
        "society_id": getattr(ws.scenario, "society_id", None),
        "hub_biome_id": getattr(topo, "hub_biome_id", next(iter(biomes.keys()), "valle")),
        "mode": ws.scenario.mode,
        "world_seed": getattr(ws, "world_seed", None),
        "calendar_year": ws.chronos.calendar_year,
        "formatted_calendar_year": ws.chronos.formatted_calendar_year,
        "currency": asdict(ws.era_package.currency),
        "communication_profile": ws.era_package.get_communication_profile(),
        "travel_profile": ws.era_package.get_travel_profile(),
        "factions_count": len(ws.era_package.factions),
        "institutions_count": len(ws.era_package.institutions),
        "biomes_count": len(biomes),
        "passes_count": len(passes),
        "locations_count": len(ws.locations),
        "plots_count": len(ws.buildable_plots),
        "npcs_count": len(ws.npcs),
        "era_coexistence": getattr(ws, "era_coexistence", None),
        "migrations": [m.to_dict() for m in ws.migrations],
        "available_eras": EraRegistry.list_eras_summary(),
        "available_worlds": EraRegistry.list_worlds_summary(),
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
        if hasattr(ws.chronos, "configure_calendar"):
            ws.chronos.configure_calendar(
                ticks_per_day=target_era.calendar.ticks_per_day,
                days_per_year=target_era.calendar.days_per_year,
            )
        if getattr(ws, "simulation", None) is not None and hasattr(ws.simulation, "narrative_fields"):
            ws.simulation.narrative_fields.refresh_for_world(ws)
        if getattr(ws, "city_market", None) is not None and hasattr(ws.city_market, "set_era_context"):
            ws.city_market.set_era_context(target_era)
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

        # Coexistencia regional gradual: el centro adopta la nueva época mientras zonas periféricas conservan prácticas previas (PFC §6.3, §8.2)
        topo = getattr(ws, "topology", None)
        all_biomes = list(getattr(topo, "biomes", {}).keys()) if topo else []
        hub_id = getattr(topo, "hub_biome_id", all_biomes[0] if all_biomes else "global")
        adopted_regs = [hub_id] if hub_id in all_biomes else (all_biomes[:1] if all_biomes else ["global"])
        trad_regs = [b for b in all_biomes if b not in adopted_regs]
        ws.era_coexistence = {
            "active": bool(trad_regs),
            "previous_era_id": old_era_id,
            "new_era_id": target_era.era_id,
            "adopted_regions": adopted_regs,
            "traditional_regions": trad_regs,
            "started_tick": ws.chronos.tick,
            "integration_progress": round(len(adopted_regs) / float(max(1, len(all_biomes))), 3),
        }

        if hasattr(ws, "world_history"):
            ws.world_history.record_event(
                event_type="era_transition",
                tick=ws.chronos.tick,
                calendar_year=ws.chronos.calendar_year,
                location_id="world",
                region="global",
                action_summary=(
                    f"Transición de época '{old_era_id}' -> '{target_era.era_id}' ({reason}); "
                    f"{remapped} habitantes migrados sin pérdida de historia "
                    f"(coexistencia gradual: {len(adopted_regs)} región(es) adoptadas, {len(trad_regs)} tradicionales)."
                ),
                metadata={
                    "migration_id": rec.migration_id,
                    "from_era": old_era_id,
                    "to_era": target_era.era_id,
                    "era_coexistence": ws.era_coexistence,
                },
            )
        return {
            "success": True,
            "migration": rec.to_dict(),
            "remapped_npcs": remapped,
            "era_coexistence": ws.era_coexistence,
            "era_status": get_era_status(ws),
        }


def advance_era_coexistence(ws: Any, years: int = 1) -> Optional[Dict[str, Any]]:
    """
    Difunde gradualmente la nueva época hacia regiones tradicionales tras una transición,
    manteniendo coexistencia real de prácticas viejas y nuevas hasta completarse (PFC §6.3, §8.2).
    """
    coex = getattr(ws, "era_coexistence", None)
    if not isinstance(coex, dict) or not coex.get("active"):
        return coex
    trad = list(coex.get("traditional_regions") or [])
    adopted = list(coex.get("adopted_regions") or [])
    if not trad:
        coex["active"] = False
        coex["integration_progress"] = 1.0
        return coex
    # Cada ~5 años (o 1 región cada pulso >= 3 años) una región tradicional adopta las prácticas nuevas
    steps_to_integrate = max(1, int(years) // 3) if years >= 3 else (1 if (ws.chronos.year % 4 == 0) else 0)
    newly_adopted: List[str] = []
    for _ in range(min(steps_to_integrate, len(trad))):
        reg = trad.pop(0)
        adopted.append(reg)
        newly_adopted.append(reg)
    total = max(1, len(adopted) + len(trad))
    coex["adopted_regions"] = adopted
    coex["traditional_regions"] = trad
    coex["integration_progress"] = round(len(adopted) / float(total), 3)
    coex["active"] = bool(trad)
    if newly_adopted and hasattr(ws, "world_history"):
        ws.world_history.record_event(
            event_type="cultural_shift" if trad else "era_transition",
            tick=ws.chronos.tick,
            calendar_year=ws.chronos.calendar_year,
            location_id=newly_adopted[0],
            region=newly_adopted[0],
            action_summary=(
                f"Difusión gradual de época '{coex['new_era_id']}' hacia {', '.join(newly_adopted)} "
                f"(integración: {int(coex['integration_progress'] * 100)}%)"
                + ("; coexistencia tradicional completada." if not trad else f"; persisten prácticas previas en {', '.join(trad)}.")
            ),
            metadata={"newly_adopted": newly_adopted, "integration_progress": coex["integration_progress"]},
        )
    return coex


def rollback_last_migration(ws: Any) -> Dict[str, Any]:
    """Revierte la última migración de época marcada como `reversible=True` sin borrar historia (PFC §8.1)."""
    with ws.state_lock:
        if not getattr(ws, "migrations", None):
            return {"success": False, "error": "No existen migraciones registradas que revertir."}
        last = ws.migrations[-1]
        if not getattr(last, "reversible", False):
            return {"success": False, "error": f"La migración '{last.migration_id}' no es reversible."}
        if last.from_era_id == ws.era_package.era_id:
            return {"success": False, "error": "El mundo ya se encuentra en la época previa."}
        target_era = EraRegistry.get_era(last.from_era_id)
        remapped = ws.governance.remap_factions_for_era(target_era, {}, ws.npcs, ws.locations)
        ws.era_package = target_era
        ws.chronos.year_suffix = target_era.calendar.year_suffix
        if hasattr(ws.chronos, "configure_calendar"):
            ws.chronos.configure_calendar(
                ticks_per_day=target_era.calendar.ticks_per_day,
                days_per_year=target_era.calendar.days_per_year,
            )
        if getattr(ws, "city_market", None) is not None and hasattr(ws.city_market, "set_era_context"):
            ws.city_market.set_era_context(target_era)
        ws.migrations.pop()
        if hasattr(ws, "world_history"):
            ws.world_history.record_event(
                event_type="era_transition",
                tick=ws.chronos.tick,
                calendar_year=ws.chronos.calendar_year,
                location_id="world",
                region="global",
                action_summary=f"Reversión auditable de migración '{last.migration_id}': retorno a '{target_era.era_id}'.",
                metadata={"rolled_back_migration_id": last.migration_id, "restored_era_id": target_era.era_id},
            )
        return {"success": True, "rolled_back": last.migration_id, "restored_era_id": target_era.era_id, "remapped_npcs": remapped}


def get_spatial_map(ws: Any) -> Dict[str, Any]:
    """Devuelve el Grafo Espacial Dinámico completo del mundo/sociedad activo (1..N biomas, 0..E pasos)."""
    topo = getattr(ws, "topology", None) or SpatialTopologyNetwork.from_scenario(ws.scenario)
    active_biomes = topo.biomes
    default_biome_id = topo.hub_biome_id or next(iter(active_biomes.keys()))
    biomes_dict = {}
    for b_id, b_node in active_biomes.items():
        w_obj = ws.chronos.get_weather_for_biome(b_id)
        temp = ws.chronos.calculate_temperature(b_id)
        biomes_dict[b_id] = {
            "id": b_id,
            "name": b_node.name,
            "short_name": b_node.short_name,
            "bioma": b_node.bioma or b_node.terrain_type,
            "icon": b_node.icon,
            "coords": b_node.coords_2d,
            "color": b_node.color,
            "description": b_node.description,
            "refuge_id": b_node.refuge_location_id,
            "refuge_name": b_node.refuge_name,
            "leisure_id": b_node.leisure_location_id or b_node.refuge_location_id,
            "terrain_type": b_node.terrain_type,
            "neighbors": list(b_node.neighbors),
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

    transit_info = topo.evaluate_transit_matrix(ws.chronos.biome_weathers)
    resilience = float(ws.era_package.get_travel_profile().get("weather_resilience", 0.0))
    if resilience >= 0.70 and transit_info["blocked_passes"] > 0:
        # En épocas con transporte de alta resiliencia climática, los corredores urbanos/orbitales siguen abiertos
        for p in transit_info["passes"]:
            p["is_open"] = True
            p["status"] = "open"
            p["block_reason"] = None
        transit_info["open_passes"] = transit_info["total_passes"]
        transit_info["blocked_passes"] = 0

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
        "society_id": getattr(ws.scenario, "society_id", None),
        "hub_biome_id": default_biome_id,
        "travel_profile": ws.era_package.get_travel_profile(),
        "communication_profile": ws.era_package.get_communication_profile(),
        "biomes": biomes_dict,
        "biomes_count": len(biomes_dict),
        "passes": transit_info["passes"],
        "total_passes": transit_info["total_passes"],
        "open_passes": transit_info["open_passes"],
        "blocked_passes": transit_info["blocked_passes"],
        "locations": locations_data,
        "total_locations": len(locations_data),
        "total_plots": len(ws.buildable_plots),
        "chronos": ws.chronos.get_atmospheric_state(default_biome_id),
    }


def get_world_map(ws: Any) -> Dict[str, Any]:
    """Devuelve la topología uniforme y dinámica de regiones (1..N), salas (1..M) y solares (0..K)."""
    topo = getattr(ws, "topology", None) or SpatialTopologyNetwork.from_scenario(ws.scenario)
    is_default_medieval = bool(
        ws.scenario.use_default_aethelgard_catalog and ws.era_package.era_id == "aethelgard_medieval"
    )
    world_title = (
        "Aethelgard (Mundo Vivo Orgánico a Gran Escala)"
        if is_default_medieval
        else f"{ws.scenario.name} [{ws.era_package.name}]"
    )
    regions_list = [
        {
            "id": bid,
            "name": b.name,
            "short_name": b.short_name,
            "bioma": b.bioma or b.terrain_type,
            "color": b.color,
            "icon": b.icon,
            "description": b.description,
        }
        for bid, b in topo.biomes.items()
    ]
    return {
        "world_name": world_title,
        "era_id": ws.era_package.era_id,
        "era_name": ws.era_package.name,
        "currency": asdict(ws.era_package.currency),
        "scenario_id": ws.scenario.scenario_id,
        "society_id": getattr(ws.scenario, "society_id", None),
        "hub_biome_id": topo.hub_biome_id,
        "default_location_id": next(iter(ws.locations.keys()), "plaza_valle"),
        "regions": regions_list,
        "locations": [asdict(loc) for loc in ws.locations.values()],
        "buildable_plots": [asdict(p) for p in ws.buildable_plots.values()],
        "total_biomes": len(regions_list),
        "total_locations": len(ws.locations),
        "total_plots": len(ws.buildable_plots),
        "total_npcs": len(ws.npcs),
        "chronos": ws.chronos.get_atmospheric_state(),
        "simulation_events_count": len(ws.simulation.autonomous_events_log),
    }


def add_biome_to_world(ws: Any, biome_data: Dict[str, Any], passes: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
    """Añade dinámicamente un bioma adicional (y sus pasos) a un mundo ya cargado."""
    with ws.state_lock:
        node = ws.topology.add_biome(biome_data, new_passes=passes)
        ws.chronos.sync_biome(node.id)
        return {"success": True, "biome_id": node.id, "biomes_count": len(ws.topology.biomes), "passes_count": len(ws.topology.passes)}


def add_location_to_world(ws: Any, loc_data: Dict[str, Any]) -> Dict[str, Any]:
    """Añade dinámicamente una sala adicional a un bioma existente del mundo activo."""
    with ws.state_lock:
        reg = loc_data.get("region")
        if reg not in ws.topology.biomes:
            return {"success": False, "error": f"Bioma '{reg}' inexistente en el mundo activo."}
        loc = LocationSpace(
            id=loc_data["id"],
            name=loc_data["name"],
            region=reg,
            space_type=loc_data.get("space_type", "public"),
            owner_npc=loc_data.get("owner_npc"),
            description=loc_data.get("description", ""),
            capacity=int(loc_data.get("capacity", 30)),
        )
        ws.locations[loc.id] = loc
        return {"success": True, "location_id": loc.id, "total_locations": len(ws.locations)}


def add_plot_to_world(ws: Any, plot_data: Dict[str, Any]) -> Dict[str, Any]:
    """Añade dinámicamente un solar edificable adicional a un bioma existente del mundo activo."""
    with ws.state_lock:
        reg = plot_data.get("region")
        if reg not in ws.topology.biomes:
            return {"success": False, "error": f"Bioma '{reg}' inexistente en el mundo activo."}
        plot = BuildablePlot(
            id=plot_data["id"],
            name=plot_data["name"],
            region=reg,
            area_m2=int(plot_data.get("area_m2", 100)),
            required_wood=int(plot_data.get("required_wood", 40)),
            required_stone=int(plot_data.get("required_stone", 40)),
            cost_silver=plot_data.get("cost_silver"),
            description=plot_data.get("description", ""),
        )
        ws.buildable_plots[plot.id] = plot
        return {"success": True, "plot_id": plot.id, "total_plots": len(ws.buildable_plots)}


def reset_world_to_era(ws: Any, era_id: Optional[str] = None, scenario_id: Optional[str] = None,
                       city_market: Optional[Any] = None,
                       demography_mode: Optional[str] = None,
                       start_year_override: Optional[int] = None,
                       mode_override: Optional[str] = None,
                       max_population: Optional[int] = None,
                       world_seed: Optional[int] = None) -> Dict[str, Any]:
    """
    Reinicializa en sitio el WorldServer al escenario/sociedad nativo completo (`scenario_id` o `era_id`):
    reconstruye `ws.topology`, biomas, pasos, salas, solares, clima, población, gobernanza, ciencia,
    historia y mercado preservando `state_lock`, `llm_client`, `ws.active_agents` y `city_market`.
    """
    from core.chronos_weather import ChronosWeatherEngine
    from core.governance_engine import GovernanceEngine
    from core.kinship_engine import KinshipEngine, DemographyConfig
    from core.social_bonds_engine import SocialBondsEngine
    from core.secrets_and_drama_engine import SecretsAndDramaEngine
    from core.health_justice_engine import HealthAndJusticeEngine
    from core.world_history import WorldHistoryEngine
    from core.generational_continuity import GenerationalContinuityEngine
    from core.world_historian import WorldHistorian
    from core.science_invention_engine import ScienceAndInventionEngine
    from core.multiscale_engine import MultiscaleSimulationEngine, EraTransitionEvaluator
    from core.world_rules_dsl import WorldRuleExtensionEngine
    from core.multi_society_engine import MultiSocietyEngine
    from core.autonomous_simulation import AutonomousSimulationEngine
    from core.memory_profiler import MemoryProfiler

    if scenario_id:
        target_scenario = EraRegistry.get_scenario(scenario_id=scenario_id, era_id=era_id or "aethelgard_medieval")
        target_era = EraRegistry.get_era(era_id or target_scenario.era_id)
    else:
        if not era_id:
            raise ValueError("Debe especificarse 'era_id' o 'scenario_id'.")
        target_era = EraRegistry.get_era(era_id)
        target_scenario = EraRegistry.get_scenario(scenario_id=None, era_id=target_era.era_id)

    with ws.state_lock:
        ws.era_package = target_era
        ws.scenario = target_scenario
        if mode_override in ("closed_era", "independent", "continuous", "continuous_evolution"):
            ws.scenario.mode = mode_override
        ws.world_seed = int(world_seed) if world_seed is not None else getattr(ws, "world_seed", None)
        ws.era_coexistence = None
        ws.topology = SpatialTopologyNetwork.from_scenario(target_scenario)
        ws.migrations = []
        ws.locations = {}
        ws.buildable_plots = {}
        ws.npcs = {}
        ws.active_agents.clear()
        ws.location_dialogue_history = {}
        ws.whisper_dialogue_history = {}

        start_year = (
            int(start_year_override)
            if start_year_override is not None
            else (target_scenario.start_year if target_scenario.start_year is not None else target_era.calendar.start_year)
        )
        custom_biomes = target_scenario.biomes if (not target_scenario.use_default_aethelgard_catalog and target_scenario.biomes) else None
        ws.chronos = ChronosWeatherEngine(
            start_tick=0,
            start_year=start_year,
            year_suffix=target_era.calendar.year_suffix,
            custom_biomes=custom_biomes,
            topology=ws.topology,
            hub_biome_id=ws.topology.hub_biome_id,
            ticks_per_day=target_era.calendar.ticks_per_day,
            days_per_year=target_era.calendar.days_per_year,
            seed=ws.world_seed,
        )
        ws.governance = GovernanceEngine(
            factions_catalog=target_era.factions,
            era_package=target_era,
        )
        eff_demo = demography_mode or target_scenario.demography_mode or "lab"
        eff_max_pop = max(20, min(1000, int(max_population))) if max_population is not None else 260
        ws.kinship = KinshipEngine(
            DemographyConfig(mode=eff_demo, mortality_enabled=(eff_demo == "realistic"), max_population=eff_max_pop)
        )
        ws.social_bonds = SocialBondsEngine()
        ws.secrets_drama = SecretsAndDramaEngine()
        ws.health_justice = HealthAndJusticeEngine()
        ws.world_history = WorldHistoryEngine()
        ws.world_history.bind_world_server(ws)
        ws.continuity = GenerationalContinuityEngine()
        ws.historian = WorldHistorian(ws)
        ws.science = ScienceAndInventionEngine(era_id=target_era.era_id)
        ws.multiscale = MultiscaleSimulationEngine()
        ws.era_transitions = EraTransitionEvaluator()
        ws.rule_extensions = WorldRuleExtensionEngine()
        ws.multi_society = MultiSocietyEngine(base_era_id=target_era.era_id)
        ws.simulation = AutonomousSimulationEngine(ws)
        ws._initialize_world_state()

        mkt = city_market if city_market is not None else getattr(ws, "city_market", None)
        if mkt is not None and hasattr(mkt, "reset_for_era"):
            mkt.reset_for_era(target_era)
            ws.city_market = mkt

        for starter in list(ws.npcs.keys())[:7]:
            ag = ws.get_or_create_full_agent(starter)
            if ag:
                MemoryProfiler.profile_agent(ag, current_tick=ws.chronos.tick)

        return {
            "success": True,
            "reset": True,
            "era_id": target_era.era_id,
            "scenario_id": target_scenario.scenario_id,
            "default_location_id": next(iter(ws.locations.keys()), "plaza_valle"),
            "era_status": get_era_status(ws),
        }


def parse_server_cli_options(argv: Optional[List[str]] = None) -> Dict[str, Any]:
    """Parsea argumentos CLI/entorno del servidor (`[port]`, `--port`, `--host`, `--era`, `--scenario`, `--seed`, `--mode`)."""
    args = list(argv or [])
    port = int(os.environ.get("NPC_PORT", "8000")) if os.environ.get("NPC_PORT", "").isdigit() else 8000
    host = os.environ.get("NPC_HOST", "127.0.0.1")
    era_id = os.environ.get("NPC_ERA") or None
    scenario_id = os.environ.get("NPC_SCENARIO") or None
    seed_env = os.environ.get("NPC_SEED", "").strip()
    seed = int(seed_env) if seed_env.lstrip("-").isdigit() else None
    mode = os.environ.get("NPC_MODE") or None
    i = 0
    while i < len(args):
        tok = args[i]
        if tok == "--port" and i + 1 < len(args) and args[i + 1].isdigit():
            port = int(args[i + 1])
            i += 2
        elif tok == "--host" and i + 1 < len(args):
            host = args[i + 1].strip() or host
            i += 2
        elif tok == "--era" and i + 1 < len(args):
            era_id = args[i + 1].strip() or era_id
            i += 2
        elif tok == "--scenario" and i + 1 < len(args):
            scenario_id = args[i + 1].strip() or scenario_id
            i += 2
        elif tok == "--seed" and i + 1 < len(args) and args[i + 1].lstrip("-").isdigit():
            seed = int(args[i + 1])
            i += 2
        elif tok == "--mode" and i + 1 < len(args):
            cand = args[i + 1].strip()
            if cand in ("closed_era", "independent", "continuous", "continuous_evolution"):
                mode = cand
            i += 2
        elif tok.isdigit() and i == 0:
            port = int(tok)
            i += 1
        else:
            i += 1
    return {"port": port, "host": host, "era_id": era_id, "scenario_id": scenario_id, "seed": seed, "mode": mode}


def parse_server_cli_args(argv: Optional[List[str]] = None) -> Tuple[int, str, Optional[str]]:
    """Compatibilidad 3-tupla `(port, host, era_id)` sobre `parse_server_cli_options`."""
    opts = parse_server_cli_options(argv)
    return opts["port"], opts["host"], opts["era_id"]


def build_era_and_tech_briefing(ws: Any, npc_name: str, query: str = "") -> Dict[str, Any]:
    """
    Construye un briefing compacto y grounded de época, historia reciente e invenciones
    emergentes conocidas por el NPC (para inyectar en el prompt LLM y en respuestas contextuales).
    """
    era = getattr(ws, "era_package", None)
    chronos = getattr(ws, "chronos", None)
    sci = getattr(ws, "science", None)
    wh = getattr(ws, "world_history", None)

    era_name = era.name if era else "Aethelgard"
    cur_symbol = era.currency.symbol if era and getattr(era, "currency", None) else "MP"
    cur_name = era.currency.name if era and getattr(era, "currency", None) else "Monedas"
    year_str = getattr(chronos, "formatted_calendar_year", "") if chronos else ""

    q_tokens = {tok.strip(".,;:!?¿¡()\"'").lower() for tok in (query or "").split() if len(tok) >= 4}
    known_techs: List[Dict[str, Any]] = []
    own_techs: List[str] = []
    community_techs: List[str] = []
    rumored_techs: List[str] = []

    if sci is not None and getattr(sci, "technologies", None):
        npc_ep = sci.npc_knowledge.get(npc_name, {})
        active_techs = [
            t for t in sci.technologies.values()
            if t.maturity in ("validated", "reproducible", "industrializable", "diffused")
        ]
        # Ordenar por relevancia a la consulta, vínculo personal y madurez/versión
        def _rank_tech(t):
            t_txt = f"{t.name} {t.problem_solved} {t.outputs.get('product_name', '')}".lower()
            q_hit = sum(1 for tok in q_tokens if tok in t_txt)
            is_own = 2 if (t.inventor_npc == npc_name or npc_name in t.adopters) else 0
            is_rumor = 1 if t.tech_id in npc_ep else 0
            return (q_hit, is_own, is_rumor, t.version, len(t.adopters), t.created_tick)

        ranked = sorted(active_techs, key=_rank_tech, reverse=True)
        for t in ranked[:5]:
            rel = (
                "inventor" if t.inventor_npc == npc_name
                else ("adoptante" if npc_name in t.adopters
                      else ("rumor" if npc_ep.get(t.tech_id) == "rumor" else "comunidad"))
            )
            prod = str(t.outputs.get("product_name") or t.name)
            entry = {
                "tech_id": t.tech_id,
                "name": t.name,
                "version": t.version,
                "maturity": t.maturity,
                "inventor_npc": t.inventor_npc,
                "product_name": prod,
                "problem_solved": t.problem_solved,
                "relation": rel,
            }
            known_techs.append(entry)
            tag = f"{t.name} (v{t.version}, {t.maturity}, produce: {prod})"
            if rel in ("inventor", "adoptante"):
                own_techs.append(f"{tag} [{rel}]")
            elif rel == "rumor":
                rumored_techs.append(f"{tag} [oído en rumores sobre {t.inventor_npc}]")
            else:
                community_techs.append(f"{tag} [de {t.inventor_npc}]")

    em_mats: List[str] = []
    if sci is not None and getattr(sci, "physics", None):
        em_mats = [m.name for m in list(sci.physics.materials.values()) if m.is_emergent][-3:]

    hist_notes: List[str] = []
    if wh is not None and getattr(wh, "events", None):
        recent_evs = list(wh.events.values())[-18:]
        relevant_evs = [
            e for e in reversed(recent_evs)
            if e.event_type in ("invention", "discovery", "innovation", "era_transition", "rediscovery", "knowledge_transmission", "monument", "family_narrative", "economic_crisis", "political_law")
            or npc_name in (e.participants or [])
        ]
        for e in relevant_evs[:3]:
            hist_notes.append(f"Año {e.calendar_year}: {e.action_summary}")

    # Monumentos físicos (§13.1) y relatos familiares/comunitarios en conflicto (§14.1)
    cont = getattr(ws, "continuity", None)
    npc_meta = getattr(ws, "npcs", {}).get(npc_name) or {}
    npc_fam = (npc_meta.get("family_name") or npc_meta.get("family") or "").lower()
    npc_loc_id = npc_meta.get("current_location") or npc_meta.get("residence_id") or ""
    npc_reg = ws.locations[npc_loc_id].region if npc_loc_id in getattr(ws, "locations", {}) else ""

    monuments_brief: List[Dict[str, Any]] = []
    if cont is not None and getattr(cont, "monuments", None):
        mons = list(cont.monuments.values())
        mons.sort(key=lambda m: (m.region == npc_reg, m.created_tick), reverse=True)
        for m in mons[:3]:
            monuments_brief.append({
                "monument_id": m.monument_id,
                "name": m.name,
                "dedicated_to": m.dedicated_to,
                "calendar_year": m.calendar_year,
                "inscription": m.inscription,
                "author_known": m.author_known,
            })

    family_narratives_brief: List[Dict[str, Any]] = []
    if cont is not None and getattr(cont, "family_narratives", None):
        nars = list(cont.family_narratives)
        nars.sort(key=lambda n: (bool(npc_fam and npc_fam in n.family_or_group.lower()), n.recorded_tick), reverse=True)
        for n in nars[:3]:
            family_narratives_brief.append({
                "narrative_id": n.narrative_id,
                "family_or_group": n.family_or_group,
                "event_id": n.event_id,
                "claim": n.claim,
                "stance": n.stance,
                "conflicts_with": n.conflicts_with,
                "calendar_year": n.calendar_year,
            })

    lines: List[str] = [f"[ÉPOCA Y CONOCIMIENTO DEL MUNDO: {era_name} · {year_str} · Moneda: {cur_name} ({cur_symbol})]"]
    if own_techs:
        lines.append("- Tecnologías propias/adoptadas que dominas: " + "; ".join(own_techs[:3]))
    if rumored_techs:
        lines.append("- Inventos recientes de los que has oído hablar: " + "; ".join(rumored_techs[:2]))
    if community_techs:
        lines.append("- Avances tecnológicos conocidos en tu comunidad: " + "; ".join(community_techs[:3]))
    if em_mats:
        lines.append("- Materiales nuevos descubiertos en tu época: " + ", ".join(em_mats))
    if monuments_brief:
        mon_strs = [f"{m['name']} (año {m['calendar_year']}, dedicado a {m['dedicated_to']})" for m in monuments_brief[:2]]
        lines.append("- Monumentos y lugares conmemorativos: " + "; ".join(mon_strs))
    if family_narratives_brief:
        nar_strs = [f"{n['family_or_group']} vs {n['conflicts_with']}: «{n['claim'][:110]}»" for n in family_narratives_brief[:2]]
        lines.append("- Relatos y memorias familiares en disputa: " + " | ".join(nar_strs))
    if hist_notes:
        lines.append("- Hitos históricos recientes: " + " | ".join(hist_notes))

    briefing_text = "\n".join(lines) if (own_techs or rumored_techs or community_techs or em_mats or hist_notes or monuments_brief or family_narratives_brief or era is not None) else ""
    return {
        "briefing_text": briefing_text,
        "known_technologies": known_techs,
        "emergent_materials": em_mats,
        "monuments": monuments_brief,
        "family_narratives": family_narratives_brief,
        "recent_history_notes": hist_notes,
        "era_name": era_name,
        "year_str": year_str,
        "currency_symbol": cur_symbol,
    }


def compare_civilization_seeds(era_id: str = "antiquity_100ce",
                               seed_a: int = 101,
                               seed_b: int = 202,
                               decades: int = 5) -> Dict[str, Any]:
    """
    Laboratorio reproducible de divergencia civilizatoria (v2 Bloque 8):
    Lanza dos mundos gemelos aislados en `era_id` con semillas `seed_a` y `seed_b`,
    avanza `decades` décadas en autonomía abierta y calcula su divergencia real.
    """
    from core.world_server import WorldServer
    from core.resource_market import CityResourceMarket

    decades = max(1, min(20, int(decades)))

    def _run_world(seed_val: int) -> Dict[str, Any]:
        w = WorldServer(enable_local_llm=False, era_id=era_id, world_seed=seed_val)
        w.city_market = CityResourceMarket(era_package=w.era_package)
        res = w.multiscale.advance_compressed(
            w, steps=decades, scale="decade", seed=seed_val, enable_autonomous_science=True
        )
        iv = res["interval"]
        mats = [m.name for m in w.science.physics.materials.values() if m.is_emergent]
        techs = [
            {"name": t.name, "version": t.version, "maturity": t.maturity, "inventor": t.inventor_npc}
            for t in w.science.technologies.values()
        ]
        em_items = [c.name for c in w.city_market.commodities.values() if c.category == "tecnologia_emergente"]
        return {
            "seed": seed_val,
            "era_id": era_id,
            "start_year": iv["start_calendar_year"],
            "end_year": iv["end_calendar_year"],
            "population_start": iv["population_start"],
            "population_end": iv["population_end"],
            "births": iv["births_count"],
            "deaths": iv["deaths_count"],
            "materials_count": len(mats),
            "technologies_count": len(techs),
            "iterations_v2_count": iv["iterations_v2_count"],
            "obsoleted_count": iv["obsoleted_count"],
            "market_emergent_items_count": len(em_items),
            "era_transition_eligible": iv["era_transition_eligible"],
            "elapsed_ms": iv["elapsed_wall_ms"],
            "sample_materials": mats[:6],
            "sample_technologies": techs[:8],
            "_tech_names": {t["name"] for t in techs},
            "_mat_names": set(mats),
        }

    wa = _run_world(int(seed_a))
    wb = _run_world(int(seed_b))
    ta = wa.pop("_tech_names")
    tb = wb.pop("_tech_names")
    ma = wa.pop("_mat_names")
    mb = wb.pop("_mat_names")
    union_t = ta | tb
    shared_t = sorted(ta & tb)
    only_a = sorted(ta - tb)
    only_b = sorted(tb - ta)
    div_ratio = round(1.0 - (len(shared_t) / float(max(1, len(union_t)))), 3)
    mat_div_ratio = round(1.0 - (len(ma & mb) / float(max(1, len(ma | mb)))), 3)

    return {
        "success": True,
        "era_id": era_id,
        "decades": decades,
        "world_a": wa,
        "world_b": wb,
        "diff": {
            "tech_divergence_ratio": div_ratio,
            "material_divergence_ratio": mat_div_ratio,
            "shared_technologies_count": len(shared_t),
            "unique_technologies_a_count": len(only_a),
            "unique_technologies_b_count": len(only_b),
            "unique_technologies_a_sample": only_a[:6],
            "unique_technologies_b_sample": only_b[:6],
            "diverged": (div_ratio > 0.0 or mat_div_ratio > 0.0),
            "summary": (
                f"Comparativa {era_id} ({decades * 10} años) seed={seed_a} vs seed={seed_b}: "
                f"divergencia tecnológica {int(div_ratio * 100)}% ({len(only_a)} únicas A / {len(only_b)} únicas B / {len(shared_t)} comunes), "
                f"divergencia de materiales {int(mat_div_ratio * 100)}%."
            ),
        },
    }
