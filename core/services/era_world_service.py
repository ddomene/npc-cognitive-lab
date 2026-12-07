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
        recent_evs = list(wh.events.values())[-12:]
        relevant_evs = [
            e for e in reversed(recent_evs)
            if e.event_type in ("invention", "discovery", "innovation", "era_transition", "rediscovery", "knowledge_transmission")
            or npc_name in (e.participants or [])
        ]
        for e in relevant_evs[:2]:
            hist_notes.append(f"Año {e.calendar_year}: {e.action_summary}")

    lines: List[str] = [f"[ÉPOCA Y CONOCIMIENTO DEL MUNDO: {era_name} · {year_str} · Moneda: {cur_name} ({cur_symbol})]"]
    if own_techs:
        lines.append("- Tecnologías propias/adoptadas que dominas: " + "; ".join(own_techs[:3]))
    if rumored_techs:
        lines.append("- Inventos recientes de los que has oído hablar: " + "; ".join(rumored_techs[:2]))
    if community_techs:
        lines.append("- Avances tecnológicos conocidos en tu comunidad: " + "; ".join(community_techs[:3]))
    if em_mats:
        lines.append("- Materiales nuevos descubiertos en tu época: " + ", ".join(em_mats))
    if hist_notes:
        lines.append("- Hitos históricos recientes: " + " | ".join(hist_notes))

    briefing_text = "\n".join(lines) if (own_techs or rumored_techs or community_techs or em_mats or hist_notes or era is not None) else ""
    return {
        "briefing_text": briefing_text,
        "known_technologies": known_techs,
        "emergent_materials": em_mats,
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
        w = WorldServer(enable_local_llm=False, era_id=era_id)
        w.city_market = CityResourceMarket()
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
