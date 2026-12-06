from core.spatial_topology import SpatialTopologyNetwork
"""
Servidor Backend REST / WebSocket para la Simulación del Mundo Vivo a Gran Escala (Aethelgard).
Gestiona:
- 28 Ubicaciones en 6 Biomas/Regiones (Poblado, Cantera, Granja, Bosque, Lago/Río, Puerto).
- 26 Solares Edificables con seguimiento de materiales y licencias comunales.
- Población Completa de 50 NPCs Orgánicos con residencias, lugares de trabajo, aficiones,
  estados emocionales PAD y roles productivos/sociales interconectados.
- Integración nativa con LM Bionic (Gemma) mediante LMBionicClient con fallback cognitivo resiliente.
- Régimen de Acceso (Público, Comercial, Privado) y control de allanamiento.
- Chat General Acústico de Sala vs. Chat Directo (Susurro ToM).
"""
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Any, Optional
import logging
import re
import threading
import time

logger = logging.getLogger(__name__)
from core.llm_client import LMBionicClient
from core.conversational_arbiter import ConversationalArbiter
from core.world_catalog import (
    REGIONS, LocationSpace, BuildablePlot,
    get_all_locations, get_all_npcs, get_all_plots
)
from core.cognitive_graphs import CognitiveGraphGenerator
from core.chronos_weather import ChronosWeatherEngine
from core.autonomous_simulation import AutonomousSimulationEngine
from core.decision_gating import FastDecisionGate
from core.experiential_learning import ExperientialLearningEngine
from core.governance_engine import GovernanceEngine, FACTIONS_CATALOG
from core.agency_tools import NPCAgencyToolbox, TOOL_SCHEMAS
from core.kinship_engine import KinshipEngine, DemographyConfig
from core.social_bonds_engine import SocialBondsEngine
from core.secrets_and_drama_engine import SecretsAndDramaEngine
from core.health_justice_engine import HealthAndJusticeEngine
from core.reputation_commerce import SocialReputationEngine
from core.era_engine import (
    ENGINE_VERSION, SCHEMA_VERSION, EraPackage, Scenario, MigrationRecord,
    EraRegistry, build_locations_and_plots_from_scenario,
)
from core.world_history import WorldHistoryEngine
from core.generational_continuity import GenerationalContinuityEngine
from core.world_historian import WorldHistorian
from core.science_invention_engine import ScienceAndInventionEngine
from core.multiscale_engine import MultiscaleSimulationEngine, EraTransitionEvaluator
from core.world_rules_dsl import WorldRuleExtensionEngine
from memory.knowledge_ingestion import KnowledgeIngestionEngine
from memory.social_diffusion import SocialKnowledgeDiffusionEngine
from memory.cognitive_seeding import CognitiveSeedingEngine
from memory.memory_tools import MemoryToolExecutor
from memory.embeddings import get_shared_embedding_engine

from core.services import chat_service as _chat_service
from core.services import agent_brain_service as _agent_brain_service
from core.services import economy_politics_service as _economy_politics_service

class WorldServer:
    def __init__(self, enable_local_llm: bool = True,
                 llm_endpoint: str = "http://localhost:1234/v1",
                 era_id: str = "aethelgard_medieval",
                 scenario_id: Optional[str] = None,
                 era_package: Optional[EraPackage] = None,
                 scenario: Optional[Scenario] = None,
                 demography_mode: Optional[str] = None):
        self.state_lock = threading.RLock()
        self.engine_version: str = ENGINE_VERSION
        self.schema_version: int = SCHEMA_VERSION
        self.era_package: EraPackage = era_package if era_package is not None else EraRegistry.get_era(era_id)
        self.scenario: Scenario = (
            scenario
            if scenario is not None
            else EraRegistry.get_scenario(scenario_id=scenario_id, era_id=self.era_package.era_id)
        )
        self.migrations: List[MigrationRecord] = []

        self.locations: Dict[str, LocationSpace] = {}
        self.buildable_plots: Dict[str, BuildablePlot] = {}
        self.npcs: Dict[str, Dict[str, Any]] = {}
        # Fuente única de verdad para todos los agentes DualSystemNPC instanciados (chat, seeding, libros, simulación, difusión, API)
        self.active_agents: Dict[str, Any] = {}
        self._active_agents_cache = self.active_agents
        self.city_market: Optional[Any] = None
        self.llm_client = LMBionicClient(endpoint_url=llm_endpoint, enable_local_llm=enable_local_llm)
        emb = get_shared_embedding_engine(enable_remote=enable_local_llm)
        emb.endpoint_url = llm_endpoint.rstrip("/")
        emb.enable_remote_embeddings = enable_local_llm
        self.location_dialogue_history: Dict[str, List[Dict[str, Any]]] = {}
        self.whisper_dialogue_history: Dict[str, List[Dict[str, Any]]] = {}

        start_year = self.scenario.start_year if self.scenario.start_year is not None else self.era_package.calendar.start_year
        custom_biomes = self.scenario.biomes if (not self.scenario.use_default_aethelgard_catalog and self.scenario.biomes) else None
        self.chronos = ChronosWeatherEngine(
            start_tick=0,
            start_year=start_year,
            year_suffix=self.era_package.calendar.year_suffix,
            custom_biomes=custom_biomes,
        )
        self.governance = GovernanceEngine(
            factions_catalog=self.era_package.factions,
            era_package=self.era_package,
        )
        self.agency_toolbox = NPCAgencyToolbox()
        eff_demo_mode = demography_mode or self.scenario.demography_mode or "lab"
        self.kinship = KinshipEngine(
            DemographyConfig(
                mode=eff_demo_mode,
                mortality_enabled=(eff_demo_mode == "realistic"),
                max_population=260,
            )
        )
        self.social_bonds = SocialBondsEngine()
        self.secrets_drama = SecretsAndDramaEngine()
        self.health_justice = HealthAndJusticeEngine()
        # v2 Bloque 2: Historia causal, continuidad generacional en 7 capas e Historiador de solo lectura
        self.world_history = WorldHistoryEngine()
        self.continuity = GenerationalContinuityEngine()
        self.historian = WorldHistorian(self)
        # v2 Bloque 3: Ciencia, invención composable y validación física determinista
        self.science = ScienceAndInventionEngine(era_id=self.era_package.era_id)
        # v2 Bloque 4: Simulación multiescala, transiciones no deterministas y DSL seguro de reglas
        self.multiscale = MultiscaleSimulationEngine()
        self.era_transitions = EraTransitionEvaluator()
        self.rule_extensions = WorldRuleExtensionEngine()
        self.simulation = AutonomousSimulationEngine(self)
        self._initialize_world_state()

    def _initialize_world_state(self):
        if self.scenario.use_default_aethelgard_catalog:
            # 1. Cargar las 162 Ubicaciones en los 20 Biomas desde world_catalog
            for loc in get_all_locations():
                self.locations[loc.id] = loc

            # 2. Cargar los 100 Solares Edificables en los 20 Biomas
            for p in get_all_plots():
                self.buildable_plots[p.id] = p

            # 3. Cargar el Censo Completo de los 205 NPCs con Clanes y Familias
            for n in get_all_npcs():
                self.npcs[n["name"]] = n
        else:
            locs, plots = build_locations_and_plots_from_scenario(self.scenario)
            for loc in locs:
                self.locations[loc.id] = loc
            for p in plots:
                self.buildable_plots[p.id] = p
            for n in self.scenario.npcs:
                self.npcs[n["name"]] = dict(n)

        # 3b. Fase 6: Asignar facciones / gremios reales según el EraPackage vigente
        self.governance.register_population_factions(self.npcs, self.locations)

        # 3c. Fase 7: Inicializar árbol genealógico real y vínculos familiares base
        self.kinship.initialize_from_catalog(self.npcs, self.locations)
        self.social_bonds.initialize_family_bonds(self.kinship)

        # 3d. v2 Bloque 2: Inicializar instituciones de época y eventos fundacionales del escenario
        self.continuity.initialize_from_era(
            self.era_package,
            world_history=self.world_history,
            calendar_year=self.chronos.calendar_year,
        )
        for init_ev in getattr(self.scenario, "initial_events", []) or []:
            self.world_history.record_event(
                event_type=init_ev.get("event_type", "founding"),
                tick=0,
                calendar_year=self.chronos.calendar_year,
                location_id=init_ev.get("location_id", init_ev.get("region", "world")),
                region=init_ev.get("region", "global"),
                action_summary=init_ev.get("summary", f"Fundación de {self.scenario.name}."),
            )

        # Sincronizar la ubicación inicial de cada NPC según el horario circadiano actual
        cur_hour = self.chronos.hour
        cur_weather = self.chronos.current_weather_id
        for npc in self.npcs.values():
            target_loc_id = self.simulation._determine_target_location(npc, cur_hour, cur_weather)
            npc["current_location"] = target_loc_id
            loc = self.locations.get(target_loc_id)
            if loc and npc["name"] not in loc.occupants:
                loc.occupants.append(npc["name"])

    def get_era_status(self) -> Dict[str, Any]:
        """Devuelve el estado auditable del paquete de época, escenario y migraciones aplicadas."""
        return {
            "engine_version": self.engine_version,
            "schema_version": self.schema_version,
            "era_id": self.era_package.era_id,
            "era_name": self.era_package.name,
            "era_version": self.era_package.version,
            "scenario_id": self.scenario.scenario_id,
            "scenario_name": self.scenario.name,
            "mode": self.scenario.mode,
            "calendar_year": self.chronos.calendar_year,
            "formatted_calendar_year": self.chronos.formatted_calendar_year,
            "currency": asdict(self.era_package.currency),
            "factions_count": len(self.era_package.factions),
            "institutions_count": len(self.era_package.institutions),
            "locations_count": len(self.locations),
            "npcs_count": len(self.npcs),
            "migrations": [m.to_dict() for m in self.migrations],
            "available_eras": EraRegistry.list_eras_summary(),
        }

    def switch_era(self, target_era_id: str, force: bool = False, reason: str = "evolucion_continua") -> Dict[str, Any]:
        """
        Migra el mundo vivo a otro EraPackage conservando NPCs, familias, relaciones,
        memorias y cronología (PDF 2 §8.2: cambiar de época sin borrar la identidad del mundo).
        """
        with self.state_lock:
            target_era = EraRegistry.get_era(target_era_id)
            compat = EraRegistry.evaluate_compatibility(self.era_package, target_era)
            if not compat["compatible"] and not force:
                return {
                    "success": False,
                    "error": f"Transición directa '{self.era_package.era_id}' -> '{target_era_id}' requiere regla explícita o force=True.",
                    "compatibility": compat,
                }
            old_era_id = self.era_package.era_id
            faction_map = compat.get("faction_map", {})
            remapped = self.governance.remap_factions_for_era(
                target_era, faction_map, self.npcs, self.locations
            )
            self.era_package = target_era
            self.chronos.year_suffix = target_era.calendar.year_suffix
            # Re-etiquetar facciones en agentes ya hidratados sin borrar su memoria ni vínculos
            for aname, ag in self.active_agents.items():
                if hasattr(ag.sheet, "institutions"):
                    new_fid = self.governance.npc_factions.get(aname)
                    if new_fid:
                        ag.sheet.institutions.factions = [new_fid]

            rec = MigrationRecord(
                migration_id=f"mig_{self.chronos.tick}_{len(self.migrations) + 1:03d}",
                from_engine_version=self.engine_version,
                to_engine_version=self.engine_version,
                from_era_id=old_era_id,
                to_era_id=target_era.era_id,
                applied_tick=self.chronos.tick,
                changes=[
                    f"Paquete de época actualizado: {old_era_id} -> {target_era.era_id} ({reason})",
                    f"Facciones remapeadas para {remapped} habitantes sin pérdida de memoria ni genealogía.",
                    f"Moneda operativa: {target_era.currency.name} ({target_era.currency.symbol}).",
                ],
                compatibility_mode=compat.get("mode", "transition_rule"),
            )
            self.migrations.append(rec)
            if hasattr(self, "world_history"):
                self.world_history.record_event(
                    event_type="era_transition",
                    tick=self.chronos.tick,
                    calendar_year=self.chronos.calendar_year,
                    location_id="world",
                    region="global",
                    action_summary=f"Transición de época '{old_era_id}' -> '{target_era.era_id}' ({reason}); {remapped} habitantes migrados sin pérdida de historia.",
                    metadata={"migration_id": rec.migration_id, "from_era": old_era_id, "to_era": target_era.era_id},
                )
            return {
                "success": True,
                "migration": rec.to_dict(),
                "remapped_npcs": remapped,
                "era_status": self.get_era_status(),
            }

    # --- ENDPOINTS Y MÉTODOS DEL SERVIDOR ---


    def get_spatial_map(self) -> Dict[str, Any]:
        """
        Devuelve el Grafo Espacial Completo de Aethelgard con:
        - Los 20 Biomas con coordenadas 2D, colores, microclimas locales y temperaturas.
        - Las 30 Conexiones / Pasos inter-bioma con estado en tiempo real (abierto / cortado).
        - Las 160 Ubicaciones situadas en sus biomas correspondientes con sus ocupantes.
        """
        active_biomes = (
            self.scenario.biomes
            if (not self.scenario.use_default_aethelgard_catalog and self.scenario.biomes)
            else SpatialTopologyNetwork.BIOMES
        )
        default_biome_id = next(iter(active_biomes.keys()))
        biomes_dict = {}
        for b_id, b_node in active_biomes.items():
            w_obj = self.chronos.get_weather_for_biome(b_id)
            temp = self.chronos.calculate_temperature(b_id)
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
                    "description": w_obj.description
                }
            }

        if self.scenario.use_default_aethelgard_catalog:
            transit_info = SpatialTopologyNetwork.evaluate_transit_matrix(self.chronos.biome_weathers)
        else:
            passes = []
            seen_edges = set()
            for b_id, b_node in active_biomes.items():
                for nb in getattr(b_node, "neighbors", []):
                    edge = tuple(sorted((b_id, nb)))
                    if edge in seen_edges or nb not in active_biomes:
                        continue
                    seen_edges.add(edge)
                    blocked = self.chronos.biome_weathers.get(b_id) == "tormenta" and self.chronos.biome_weathers.get(nb) == "tormenta"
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

        # Distribuir ubicaciones con coordenadas relativas dentro de su bioma para el renderizado 2D
        locations_data = []
        locs_by_biome = {}
        for loc in self.locations.values():
            locs_by_biome.setdefault(loc.region, []).append(loc)

        import math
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
                    "coords_2d": {"x": lx, "y": ly}
                })

        return {
            "era_id": self.era_package.era_id,
            "scenario_id": self.scenario.scenario_id,
            "biomes": biomes_dict,
            "passes": transit_info["passes"],
            "total_passes": transit_info["total_passes"],
            "open_passes": transit_info["open_passes"],
            "blocked_passes": transit_info["blocked_passes"],
            "locations": locations_data,
            "total_locations": len(locations_data),
            "chronos": self.chronos.get_atmospheric_state(default_biome_id)
        }

    def get_world_map(self) -> Dict[str, Any]:
        """Devuelve la topología de regiones, lugares y parcelas de construcción."""
        world_title = (
            "Aethelgard (Mundo Vivo Orgánico a Gran Escala)"
            if self.scenario.use_default_aethelgard_catalog
            else f"{self.scenario.name} [{self.era_package.name}]"
        )
        return {
            "world_name": world_title,
            "era_id": self.era_package.era_id,
            "scenario_id": self.scenario.scenario_id,
            "regions": REGIONS if self.scenario.use_default_aethelgard_catalog else {bid: b.name for bid, b in self.scenario.biomes.items()},
            "locations": [asdict(loc) for loc in self.locations.values()],
            "buildable_plots": [asdict(p) for p in self.buildable_plots.values()],
            "total_locations": len(self.locations),
            "total_plots": len(self.buildable_plots),
            "total_npcs": len(self.npcs),
            "chronos": self.chronos.get_atmospheric_state(),
            "simulation_events_count": len(self.simulation.autonomous_events_log)
        }

    def advance_simulation(self, steps: int = 1) -> Dict[str, Any]:
        """Avanza la simulación autónoma: reloj, clima, movimientos y charlas NPC-NPC."""
        return self.simulation.step(steps)

    def get_simulation_events(self) -> List[Dict[str, Any]]:
        """Devuelve el registro histórico de eventos autónomos del mundo."""
        return self.simulation.autonomous_events_log

    def get_location_details(self, location_id: str) -> Dict[str, Any]:
        """Devuelve el estado de una sala, régimen de acceso y NPCs presentes."""
        loc = self.locations.get(location_id)
        if not loc:
            return {"error": f"La ubicación '{location_id}' no existe."}
        present_npcs = [self.npcs[name] for name in loc.occupants if name in self.npcs]
        return {
            "location": asdict(loc),
            "present_npcs": present_npcs,
            "requires_permission": loc.space_type == "private"
        }

    def request_entry_permission(self, location_id: str, player_name: str, from_location_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Evalúa si el jugador puede desplazarse y acceder a un espacio:
        1. Comprueba si el camino inter-bioma está cortado por temporal (ventisca, tormenta, oleaje).
        2. Si el espacio es privado, comprueba si el dueño concede acceso o detecta allanamiento.
        """
        loc = self.locations.get(location_id)
        if not loc:
            return {"allowed": False, "reason": "Lugar desconocido."}

        # Comprobación de corte de rutas climáticas entre biomas
        if from_location_id and from_location_id in self.locations:
            from_loc = self.locations[from_location_id]
            if from_loc.region != loc.region:
                route_res = SpatialTopologyNetwork.find_travel_route(
                    from_loc.region, loc.region, self.chronos.biome_weathers
                )
                if not route_res.get("can_travel", True):
                    return {
                        "allowed": False,
                        "weather_blocked": True,
                        "reason": "camino_cortado_por_temporal",
                        "blocked_reason": route_res.get("blocked_reason"),
                        "message": f"⛔ PASO BLOQUEADO POR TEMPORAL: {route_res.get('blocked_reason')}",
                        "dialogue": f"Un retén de guardias y vecinos bloquea el paso: '¡Alto ahí, viajero! {route_res.get('blocked_reason')} Nadie puede cruzar hacia {SpatialTopologyNetwork.BIOMES.get(loc.region, loc).name} hasta que amanse el temporal. Se aconseja tomar refugio en {route_res.get('recommended_refuge_name')}.'",
                        "recommended_refuge_id": route_res.get("recommended_refuge_id"),
                        "recommended_refuge_name": route_res.get("recommended_refuge_name")
                    }

        if loc.space_type != "private":
            self.simulation.set_player_focus_location(location_id)
            return {"allowed": True, "message": f"{loc.name} es un espacio de libre acceso."}

        owner = self.npcs.get(loc.owner_npc)
        if not owner:
            return {"allowed": True, "message": "No hay ningún propietario presente que impida el paso."}

        # Dueño presente en el lugar
        if owner["name"] in loc.occupants:
            if owner["pad"]["pleasure"] < -0.2:
                return {
                    "allowed": False,
                    "owner": owner["name"],
                    "dialogue": f"{owner['name']} frunce el ceño: 'Ahora no es momento, forastero. Este es mi espacio íntimo y necesito calma.'"
                }
            return {
                "allowed": True,
                "owner": owner["name"],
                "dialogue": f"{owner['name']} asiente con cortesía y abre la puerta: 'Adelante, {player_name}. Pasa, pero respeta el lugar.'"
            }
        else:
            return {
                "allowed": False,
                "trespassing_warning": True,
                "message": f"La puerta de {loc.name} está cerrada y {owner['name']} no está en casa. Forzar la entrada se considerará allanamiento de morada."
            }

    def broadcast_general_room_chat(self, location_id: str, player_name: str, message: str) -> Dict[str, Any]:
        """Chat General de Sala (delegado a core.services.chat_service con E/S LLM lock-free)."""
        return _chat_service.broadcast_general_room_chat(self, location_id, player_name, message)

    def whisper_direct_npc_chat(self, npc_name: str, player_name: str, message: str) -> Dict[str, Any]:
        """Chat Directo / Susurro (delegado a core.services.chat_service con E/S LLM lock-free)."""
        return _chat_service.whisper_direct_npc_chat(self, npc_name, player_name, message)

    def contribute_to_buildable_plot(self, plot_id: str, builder_name: str, wood: int, stone: int, building_name: str = "Taller Comunal") -> Dict[str, Any]:
        """Aporta materiales a un solar libre para edificar una nueva estructura."""
        plot = self.buildable_plots.get(plot_id)
        if not plot:
            return {"success": False, "reason": "Parcela no encontrada."}

        if plot.is_constructed:
            return {"success": False, "reason": f"La parcela ya cuenta con el edificio '{plot.building_name}'."}

        plot.current_wood += max(0, wood)
        plot.current_stone += max(0, stone)

        completed = False
        if plot.current_wood >= plot.required_wood and plot.current_stone >= plot.required_stone:
            plot.is_constructed = True
            plot.building_name = building_name
            plot.builder_id = builder_name
            completed = True

        return {
            "success": True,
            "plot_id": plot.id,
            "plot_name": plot.name,
            "current_wood": f"{plot.current_wood}/{plot.required_wood}",
            "current_stone": f"{plot.current_stone}/{plot.required_stone}",
            "is_completed": completed,
            "message": f"¡Construcción finalizada con éxito: '{building_name}'!" if completed else "Materiales aportados al solar correctamente."
        }


    def get_or_create_full_agent(self, npc_name: str, active_agents: Optional[Dict[str, Any]] = None) -> Any:
        """Obtiene o hidrata el DualSystemNPC completo (delegado a core.services.agent_brain_service)."""
        return _agent_brain_service.get_or_create_full_agent(self, npc_name, active_agents=active_agents)

    def get_npc_full_brain(self, npc_name: str, active_agents: Optional[Dict[str, Any]] = None, current_tick: Optional[int] = None) -> Optional[Dict[str, Any]]:
        """Radiografía cognitiva completa del NPC (delegado a core.services.agent_brain_service)."""
        return _agent_brain_service.get_npc_full_brain(self, npc_name, active_agents=active_agents, current_tick=current_tick)

    def diffuse_social_knowledge(self, location_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Ejecuta la propagación social de conocimientos (rumores y habilidades) en una sala o en todo el mundo.
        """
        target_locs = [self.locations[location_id]] if (location_id and location_id in self.locations) else list(self.locations.values())
        all_events = []
        for loc in target_locs:
            if len(loc.occupants) >= 2:
                agents_in_room = [self.get_or_create_full_agent(name) for name in loc.occupants]
                valid_agents = [ag for ag in agents_in_room if ag is not None]
                if len(valid_agents) >= 2:
                    evs = SocialKnowledgeDiffusionEngine.diffuse_knowledge_in_location(
                        location_id=loc.id,
                        present_agents=valid_agents,
                        current_tick=self.chronos.tick
                    )
                    all_events.extend([asdict(e) for e in evs])
        return all_events


    def inject_npc_cognitive_memory(self, npc_name: str, preset_id: Optional[str] = None,
                                    custom_data: Optional[Dict[str, Any]] = None,
                                    active_agents: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Sembrado cognitivo (delegado a core.services.agent_brain_service)."""
        return _agent_brain_service.inject_npc_cognitive_memory(
            self, npc_name, preset_id=preset_id, custom_data=custom_data, active_agents=active_agents
        )

    def search_npc_memory(self, npc_name: str, query: str, top_k: int = 5,
                          modal_filter: Optional[List[str]] = None) -> Dict[str, Any]:
        """Búsqueda híbrida 5-canales RRF (delegado a core.services.agent_brain_service)."""
        return _agent_brain_service.search_npc_memory(self, npc_name, query, top_k=top_k, modal_filter=modal_filter)

    # =========================================================================
    # FASE 3 & 6: REPUTACIÓN, COMERCIO, TRATADOS, CLIMA->MERCADO Y GOBERNANZA
    # =========================================================================

    def get_reputation_status(self, npc_name: str, player_name: str = "Aventurero",
                              city_market: Optional[Any] = None) -> Dict[str, Any]:
        return _economy_politics_service.get_reputation_status(self, npc_name, player_name=player_name, city_market=city_market)

    def record_reputation_deed(self, npc_name: str, player_name: str, deed_type: str,
                               description: str, silver_amount: float = 0.0) -> Dict[str, Any]:
        return _economy_politics_service.record_reputation_deed(
            self, npc_name, player_name, deed_type, description, silver_amount=silver_amount
        )

    def ingest_treatise_and_update_offer(self, npc_name: str, book_title: str, author: str,
                                         raw_text: str, category: str = "cocina",
                                         city_market: Optional[Any] = None,
                                         tick_override: Optional[int] = None) -> Dict[str, Any]:
        return _economy_politics_service.ingest_treatise_and_update_offer(
            self, npc_name, book_title, author, raw_text, category=category, city_market=city_market, tick_override=tick_override
        )

    def execute_player_trade(self, npc_name: str, player_name: str, commodity_id: str,
                             quantity: float = 1.0, city_market: Optional[Any] = None,
                             player_funds: float = 999.0) -> Dict[str, Any]:
        return _economy_politics_service.execute_player_trade(
            self, npc_name, player_name, commodity_id, quantity=quantity, city_market=city_market, player_funds=player_funds
        )

    def get_npc_daily_diary(self, npc_name: str, window_ticks: int = 96) -> Dict[str, Any]:
        return _agent_brain_service.get_npc_daily_diary(self, npc_name, window_ticks=window_ticks)

    def get_climate_disrupted_biomes(self) -> List[str]:
        return _economy_politics_service.get_climate_disrupted_biomes(self)

    def step_market_with_climate_and_politics(self, city_market: Optional[Any] = None,
                                              elapsed_ticks: int = 1) -> Dict[str, Any]:
        return _economy_politics_service.step_market_with_climate_and_politics(
            self, city_market=city_market, elapsed_ticks=elapsed_ticks
        )

    def get_political_status(self, city_market: Optional[Any] = None) -> Dict[str, Any]:
        return _economy_politics_service.get_political_status(self, city_market=city_market)

    def trigger_civic_assembly(self, proposer_name: Optional[str] = None,
                               forced_type: Optional[str] = None,
                               target_entity: Optional[str] = None,
                               city_market: Optional[Any] = None) -> Dict[str, Any]:
        return _economy_politics_service.trigger_civic_assembly(
            self, proposer_name=proposer_name, forced_type=forced_type, target_entity=target_entity, city_market=city_market
        )

    def execute_npc_agency_tool(self, npc_name: str, tool_name: str,
                                params: Optional[Dict[str, Any]] = None,
                                city_market: Optional[Any] = None) -> Dict[str, Any]:
        return _economy_politics_service.execute_npc_agency_tool(
            self, npc_name, tool_name, params=params, city_market=city_market
        )

    # =========================================================================
    # FASE 7: GENEALOGÍA, MATRIMONIOS, NACIMIENTOS, VÍNCULOS, MENTORÍA Y SECRETOS
    # =========================================================================

    def _resolve_npc_name(self, raw_name: str) -> str:
        low = (raw_name or "").strip().lower()
        for n in self.npcs:
            if n.lower() == low:
                return n
        return (raw_name or "").strip()

    def get_social_overview(self) -> Dict[str, Any]:
        """Devuelve la panorámica completa de demografía, familias, vínculos, mentorías y secretos (Fase 7)."""
        return {
            "tick": self.chronos.tick,
            "time_str": self.chronos.formatted_time,
            "total_population": len(self.npcs),
            "kinship": self.kinship.get_snapshot(),
            "social_bonds": self.social_bonds.get_snapshot(),
            "secrets_drama": self.secrets_drama.get_snapshot(),
        }

    def get_npc_family_tree(self, npc_name: str) -> Dict[str, Any]:
        clean = self._resolve_npc_name(npc_name)
        if clean not in self.npcs:
            return {"error": f"NPC '{npc_name}' no encontrado."}
        tree = self.kinship.get_family_tree_summary(clean, self.npcs)
        bonds = self.social_bonds.get_bonds_for_npc(clean, limit=15)
        known_secrets = [
            {
                "secret_id": s.secret_id,
                "secret_type": s.secret_type,
                "description": s.description,
                "status": s.status,
                "actors": s.actors,
            }
            for s in self.secrets_drama.secrets.values()
            if clean in s.knowers
        ]
        return {"family_tree": tree, "social_bonds": bonds, "known_secrets": known_secrets}

    def configure_demography(self, mode: Optional[str] = None,
                             mortality_enabled: Optional[bool] = None,
                             max_population: Optional[int] = None) -> Dict[str, Any]:
        if mode in ("lab", "realistic"):
            self.kinship.config.mode = mode
        if mortality_enabled is not None:
            self.kinship.config.mortality_enabled = bool(mortality_enabled)
        if max_population is not None:
            self.kinship.config.max_population = max(210, int(max_population))
        return {"success": True, "config": asdict(self.kinship.config)}

    def trigger_marriage(self, name_a: str, name_b: str) -> Dict[str, Any]:
        ca = self._resolve_npc_name(name_a)
        cb = self._resolve_npc_name(name_b)
        return self.kinship.marry(ca, cb, self, self.chronos.tick)

    def trigger_conception(self, mother_name: str, father_name: str, allow_extramarital: bool = False) -> Dict[str, Any]:
        cm = self._resolve_npc_name(mother_name)
        cf = self._resolve_npc_name(father_name)
        return self.kinship.conceive_child(cm, cf, self, self.chronos.tick, allow_extramarital=allow_extramarital)

    def trigger_extramarital_affair(self, name_a: str, name_b: str) -> Dict[str, Any]:
        ca = self._resolve_npc_name(name_a)
        cb = self._resolve_npc_name(name_b)
        return self.secrets_drama.start_extramarital_affair(ca, cb, self, self.kinship, self.social_bonds, self.chronos.tick)

    def trigger_expose_affair(self, affair_id: str, discoverer_name: str, witness_name: Optional[str] = None) -> Dict[str, Any]:
        cd = self._resolve_npc_name(discoverer_name)
        cw = self._resolve_npc_name(witness_name) if witness_name else None
        return self.secrets_drama.expose_affair(affair_id, cd, self, self.kinship, self.social_bonds, self.chronos.tick, witness_name=cw)

    def trigger_mentorship(self, mentor_name: str, apprentice_name: str) -> Dict[str, Any]:
        m_ag = self.get_or_create_full_agent(mentor_name)
        a_ag = self.get_or_create_full_agent(apprentice_name)
        if not m_ag or not a_ag:
            return {"success": False, "reason": "Mentor o aprendiz no encontrado."}
        return self.social_bonds.establish_mentorship(m_ag, a_ag, self.chronos.tick, kinship=self.kinship)

    # =========================================================================
    # FASE 8: SALUD / BOTICARIA Y JUSTICIA / GUARDIA COMARCAL
    # =========================================================================

    def get_health_justice_status(self) -> Dict[str, Any]:
        return {
            "tick": self.chronos.tick,
            "time_str": self.chronos.formatted_time,
            "healers_count": len(self.health_justice.get_healers(self.npcs)),
            "guards_count": len(self.health_justice.get_guards(self.npcs)),
            **self.health_justice.get_snapshot(current_tick=self.chronos.tick),
        }

    def trigger_health_ailment(self, npc_name: str, ailment_type: str = "fiebre_estacional",
                               cause: str = "brote estacional") -> Dict[str, Any]:
        clean = self._resolve_npc_name(npc_name)
        return self.health_justice.infect_npc(clean, ailment_type, self, self.chronos.tick, cause=cause)

    def trigger_healer_treatment(self, healer_name: str, patient_name: str) -> Dict[str, Any]:
        ch = self._resolve_npc_name(healer_name)
        cp = self._resolve_npc_name(patient_name)
        return self.health_justice.treat_patient(ch, cp, self, self.chronos.tick)

    def report_crime_incident(self, offender_name: str, victim_name: str, crime_type: str,
                              location_id: str, description: str) -> Dict[str, Any]:
        co = self._resolve_npc_name(offender_name)
        cv = self._resolve_npc_name(victim_name)
        return self.health_justice.report_crime(co, cv, crime_type, location_id, description, self, self.chronos.tick)

    def enforce_justice_incident(self, guard_name: str, incident_id: str) -> Dict[str, Any]:
        cg = self._resolve_npc_name(guard_name)
        return self.health_justice.investigate_and_enforce(cg, incident_id, self, self.chronos.tick)

    def save_state(self, db_path: Optional[str] = None, city_market: Optional[Any] = None) -> Dict[str, Any]:
        """Persiste el estado completo del mundo y agentes en SQLite."""
        from memory.persistence import SQLiteStateStore, DEFAULT_DB_PATH
        store = SQLiteStateStore(db_path=db_path or DEFAULT_DB_PATH)
        return store.save_world(self, city_market=city_market)

    def load_state(self, db_path: Optional[str] = None, city_market: Optional[Any] = None) -> Dict[str, Any]:
        """Restaura el estado del mundo y agentes desde SQLite."""
        from memory.persistence import SQLiteStateStore, DEFAULT_DB_PATH
        store = SQLiteStateStore(db_path=db_path or DEFAULT_DB_PATH)
        return store.load_world(self, city_market=city_market)

    def export_state_json(self, output_path: Optional[str] = None, db_path: Optional[str] = None,
                          city_market: Optional[Any] = None) -> Dict[str, Any]:
        """Exporta un volcado científico JSON del estado actual."""
        from memory.persistence import SQLiteStateStore, DEFAULT_DB_PATH
        store = SQLiteStateStore(db_path=db_path or DEFAULT_DB_PATH)
        return store.export_json(self, output_path=output_path, city_market=city_market)
