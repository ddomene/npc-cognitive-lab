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
from memory.knowledge_ingestion import KnowledgeIngestionEngine
from memory.social_diffusion import SocialKnowledgeDiffusionEngine
from memory.cognitive_seeding import CognitiveSeedingEngine
from memory.memory_tools import MemoryToolExecutor
from memory.embeddings import get_shared_embedding_engine

class WorldServer:
    def __init__(self, enable_local_llm: bool = True, llm_endpoint: str = "http://localhost:1234/v1"):
        self.state_lock = threading.RLock()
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
        self.chronos = ChronosWeatherEngine()
        self.governance = GovernanceEngine()
        self.agency_toolbox = NPCAgencyToolbox()
        self.kinship = KinshipEngine(DemographyConfig(mode="lab", mortality_enabled=False, max_population=260))
        self.social_bonds = SocialBondsEngine()
        self.secrets_drama = SecretsAndDramaEngine()
        self.health_justice = HealthAndJusticeEngine()
        self.simulation = AutonomousSimulationEngine(self)
        self._initialize_world_state()

    def _initialize_world_state(self):
        # 1. Cargar las 160 Ubicaciones en los 20 Biomas desde world_catalog
        for loc in get_all_locations():
            self.locations[loc.id] = loc

        # 2. Cargar los 100 Solares Edificables en los 20 Biomas
        for p in get_all_plots():
            self.buildable_plots[p.id] = p

        # 3. Cargar el Censo Completo de los 205 NPCs con Clanes y Familias
        for n in get_all_npcs():
            self.npcs[n["name"]] = n

        # 3b. Fase 6: Asignar facciones / gremios reales a los 205 habitantes
        self.governance.register_population_factions(self.npcs, self.locations)

        # 3c. Fase 7: Inicializar árbol genealógico real y vínculos familiares base
        self.kinship.initialize_from_catalog(self.npcs, self.locations)
        self.social_bonds.initialize_family_bonds(self.kinship)

        # Sincronizar la ubicación inicial de cada NPC según el horario circadiano actual
        cur_hour = self.chronos.hour
        cur_weather = self.chronos.current_weather_id
        for npc in self.npcs.values():
            target_loc_id = self.simulation._determine_target_location(npc, cur_hour, cur_weather)
            npc["current_location"] = target_loc_id
            loc = self.locations.get(target_loc_id)
            if loc and npc["name"] not in loc.occupants:
                loc.occupants.append(npc["name"])

    # --- ENDPOINTS Y MÉTODOS DEL SERVIDOR ---


    def get_spatial_map(self) -> Dict[str, Any]:
        """
        Devuelve el Grafo Espacial Completo de Aethelgard con:
        - Los 20 Biomas con coordenadas 2D, colores, microclimas locales y temperaturas.
        - Las 30 Conexiones / Pasos inter-bioma con estado en tiempo real (abierto / cortado).
        - Las 160 Ubicaciones situadas en sus biomas correspondientes con sus ocupantes.
        """
        biomes_dict = {}
        for b_id, b_node in SpatialTopologyNetwork.BIOMES.items():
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

        transit_info = SpatialTopologyNetwork.evaluate_transit_matrix(self.chronos.biome_weathers)

        # Distribuir ubicaciones con coordenadas relativas dentro de su bioma para el renderizado 2D
        locations_data = []
        locs_by_biome = {}
        for loc in self.locations.values():
            locs_by_biome.setdefault(loc.region, []).append(loc)

        import math
        for b_id, loc_list in locs_by_biome.items():
            b_coords = SpatialTopologyNetwork.BIOMES.get(b_id, SpatialTopologyNetwork.BIOMES["valle"]).coords_2d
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
            "biomes": biomes_dict,
            "passes": transit_info["passes"],
            "total_passes": transit_info["total_passes"],
            "open_passes": transit_info["open_passes"],
            "blocked_passes": transit_info["blocked_passes"],
            "locations": locations_data,
            "total_locations": len(locations_data),
            "chronos": self.chronos.get_atmospheric_state("valle")
        }

    def get_world_map(self) -> Dict[str, Any]:
        """Devuelve la topología de regiones, lugares y parcelas de construcción."""
        return {
            "world_name": "Aethelgard (Mundo Vivo Orgánico a Gran Escala)",
            "regions": REGIONS,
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
        """
        Chat General de Sala gobernado por el Árbitro de Turnos e Iniciativa (ConversationalArbiter).
        Evita el 'efecto coro': selecciona al Hablante Principal por saliencia pragmática,
        un Comentarista Secundario si procede, y asigna micro-reacciones ambientales a los demás.
        Desacopla la E/S de red hacia el LLM local fuera de `self.state_lock` para no bloquear
        las lecturas concurrentes del servidor HTTP.
        """
        # FASE 1 (con lock): Resolver sala, arbitraje, hidratación del hablante primario y briefing cognitivo
        with self.state_lock:
            loc = self.locations.get(location_id)
            if not loc:
                return {"error": f"Ubicación '{location_id}' no encontrada."}
            self.simulation.set_player_focus_location(location_id)

            present_npcs = [self.npcs[n] for n in loc.occupants if n in self.npcs]
            if not present_npcs:
                time_str = self.chronos.formatted_time
                is_night = self.chronos.is_night
                if is_night:
                    if "taberna" in loc.id or "comedor" in loc.id or loc.space_type == "commercial":
                        echo_text = (
                            f"Tus palabras resuenan en la penumbra silenciosa de {loc.name} [{time_str}]. "
                            f"El establecimiento está completamente cerrado y a oscuras. Las mesas están desiertas, los bancos recogidos sobre los tablones "
                            f"y el fogón apagado en cenizas frías. Nadie responde; todo el mundo se ha retirado a dormir a sus aposentos."
                        )
                    else:
                        echo_text = (
                            f"Tus palabras resuenan en la penumbra de {loc.name} [{time_str}]. "
                            f"No hay nadie en la estancia para responderte a estas horas de la noche; los habitantes duermen al abrigo de sus hogares."
                        )
                else:
                    echo_text = (
                        f"Tus palabras resuenan en el silencio de {loc.name} [{time_str}]. "
                        f"No hay nadie presente en la estancia en este momento para responderte."
                    )
                return {
                    "location_name": loc.name,
                    "speaker": player_name,
                    "mode": "general_room_chat",
                    "message": message,
                    "audience_size": 0,
                    "empty_room": True,
                    "empty_room_echo": echo_text,
                    "primary_speaker": None,
                    "secondary_speaker": None,
                    "npc_responses": [],
                    "ambient_reactions": []
                }

            loc_snapshot = asdict(loc)
            loc_name = loc.name
            loc_region = loc.region
            audience_size = len(present_npcs)
            history_snapshot = list(self.location_dialogue_history.get(location_id, []))
            arbitration = ConversationalArbiter.arbitrate_turn_taking(
                present_npcs, message, loc_snapshot, conversation_history=history_snapshot
            )
            primary = dict(arbitration["primary_speaker"]) if arbitration["primary_speaker"] else None
            secondary = dict(arbitration["secondary_speaker"]) if arbitration["secondary_speaker"] else None
            ambient = arbitration["ambient_actors"]
            domain = arbitration["domain"]

            primary_resp: Optional[Dict[str, Any]] = None
            primary_needs_llm = False
            primary_profile: Dict[str, Any] = {}
            primary_ctx_loc: Dict[str, Any] = {}
            primary_briefing: str = ""

            if primary:
                ag_primary = self.get_or_create_full_agent(primary["name"])
                primary_cortex = getattr(ag_primary.memory, "cortex", None) if ag_primary else None
                primary_profile = {**primary, "cortex": primary_cortex, "psyche": ag_primary.sheet.psyche if ag_primary else None}
                atmo_snap = self.chronos.get_atmospheric_state(loc_region)
                cur_tick = self.chronos.tick
                primary_ctx_loc = {**loc_snapshot, "tick": cur_tick, "atmosphere": atmo_snap}

                # Evaluación previa por Fast Decision Gate (Hindsight & GARP style: 0ms, 0 tokens)
                gate_eval = FastDecisionGate.evaluate_request(
                    npc_profile=primary_profile,
                    user_message=message,
                    location_context={**loc_snapshot, "tick": cur_tick, "player_name": player_name},
                    cortex=primary_cortex,
                    conversation_history=history_snapshot,
                    agent_obj=ag_primary
                )
                if gate_eval.verdict != "ESCALATE_TO_SYSTEM2" and gate_eval.direct_speech:
                    primary_resp = {
                        "npc": primary["name"],
                        "role": primary["role"],
                        "stage_direction": gate_eval.stage_direction or "(responde con presteza)",
                        "speech": gate_eval.direct_speech,
                        "engine_used": f"decision_gate ({gate_eval.verdict.lower()})",
                        "latency_ms": gate_eval.latency_ms,
                        "tokens_used": 0,
                        "turn_role": "primary_speaker"
                    }
                else:
                    primary_needs_llm = True
                    if primary_cortex and hasattr(primary_cortex, "assemble_context_briefing"):
                        try:
                            primary_briefing = primary_cortex.assemble_context_briefing(
                                query=message,
                                current_tick=cur_tick,
                                current_valence=primary.get("pad", {}).get("pleasure", 0.0),
                                token_budget=350,
                            )
                        except Exception as exc:
                            logger.warning("Error ensamblando briefing primario para %s: %s", primary["name"], exc)

        # FASE 2 (SIN lock): Llamada de red a LM Studio / fallback para primary_speaker
        if primary and primary_needs_llm:
            def primary_fallback():
                res = ConversationalArbiter.generate_contextual_response(
                    primary, message, primary_ctx_loc, player_name, is_primary=True, domain=domain,
                    conversation_history=history_snapshot, primary_name=primary["name"]
                )
                return {
                    "npc": primary["name"],
                    "role": primary["role"],
                    "stage_direction": res["stage_direction"],
                    "speech": res["speech"],
                    "turn_role": "primary_speaker"
                }

            primary_resp = self.llm_client.generate_npc_response(
                npc_profile=primary_profile,
                user_message=message,
                context_location=primary_ctx_loc,
                interlocutor_name=player_name,
                interaction_mode="general_room_primary",
                conversation_history=history_snapshot,
                fallback_handler=primary_fallback,
                precomputed_briefing=primary_briefing,
                defer_memory_ops=True,
            )
            primary_resp["turn_role"] = "primary_speaker"

        npc_responses: List[Dict[str, Any]] = []
        secondary_profile: Dict[str, Any] = {}
        secondary_ctx_loc: Dict[str, Any] = {}
        secondary_briefing: str = ""

        # FASE 3 (con lock): Persistir estado del hablante primario y preparar secundario si aplica
        with self.state_lock:
            if primary and primary_resp is not None:
                npc_primary_live = self.npcs.get(primary["name"], primary)
                ag_primary = self.active_agents.get(primary["name"])
                primary_cortex = getattr(ag_primary.memory, "cortex", None) if ag_primary else None
                cur_tick = self.chronos.tick

                pending_ops = primary_resp.pop("pending_memory_ops", None) or []
                if primary_cortex and pending_ops:
                    primary_resp["memory_ops_applied"] = MemoryToolExecutor.execute_operations(
                        primary_cortex, pending_ops, current_tick=cur_tick
                    )

                if ag_primary:
                    npc_primary_live["pad"] = {
                        "pleasure": round(ag_primary.sheet.emotions.current_pad.pleasure, 2),
                        "arousal": round(ag_primary.sheet.emotions.current_pad.arousal, 2),
                        "dominance": round(ag_primary.sheet.emotions.current_pad.dominance, 2),
                    }

                if primary_cortex:
                    primary_cortex.record_dialogue(
                        interlocutor=player_name,
                        message_spoken=message,
                        my_reply=primary_resp["speech"],
                        tick=cur_tick,
                        valence=npc_primary_live["pad"]["pleasure"],
                        topic=domain
                    )
                    if not primary_resp.get("memory_ops_applied"):
                        ops_res = MemoryToolExecutor.extract_and_apply_from_turn(
                            cortex=primary_cortex,
                            interlocutor_name=player_name,
                            user_message=message,
                            current_tick=cur_tick,
                        )
                        if ops_res:
                            primary_resp["memory_ops_applied"] = ops_res
                    if ag_primary:
                        tom_check = ag_primary.sheet.tom.assess_statement_veracity(
                            speaker_name=player_name,
                            statement_text=message,
                            epistemic_graph=ag_primary.sheet.knowledge,
                            bi_temporal_store=primary_cortex.bi_temporal,
                        )
                        primary_resp["tom_veracity"] = tom_check["verdict"]
                        deed_hit = SocialReputationEngine.detect_deed_in_dialogue(message)
                        if deed_hit:
                            deed_res = SocialReputationEngine.record_player_deed(
                                agent_obj=ag_primary,
                                interlocutor_name=player_name,
                                deed_type=deed_hit[0],
                                description=deed_hit[1],
                                current_tick=cur_tick,
                            )
                            primary_resp["reputation_update"] = deed_res.get("policy")
                npc_responses.append(primary_resp)

            if secondary:
                ag_sec = self.get_or_create_full_agent(secondary["name"])
                sec_cortex = getattr(ag_sec.memory, "cortex", None) if ag_sec else None
                secondary_profile = {**secondary, "cortex": sec_cortex, "psyche": ag_sec.sheet.psyche if ag_sec else None}
                secondary_ctx_loc = {**loc_snapshot, "tick": self.chronos.tick, "atmosphere": self.chronos.get_atmospheric_state(loc_region)}
                if sec_cortex and hasattr(sec_cortex, "assemble_context_briefing"):
                    try:
                        secondary_briefing = sec_cortex.assemble_context_briefing(
                            query=message,
                            current_tick=self.chronos.tick,
                            current_valence=secondary.get("pad", {}).get("pleasure", 0.0),
                            token_budget=350,
                        )
                    except Exception as exc:
                        logger.warning("Error ensamblando briefing secundario para %s: %s", secondary["name"], exc)

        # FASE 4 (SIN lock): Inferencia secundaria sin bloquear el servidor
        secondary_resp: Optional[Dict[str, Any]] = None
        if secondary:
            if self.llm_client.enable_local_llm and getattr(self.llm_client, "_server_online", False):
                time.sleep(0.05)  # Breve respiro sin lock para que LM Studio libere el slot

            def secondary_fallback():
                res = ConversationalArbiter.generate_contextual_response(
                    secondary, message, secondary_ctx_loc, player_name, is_primary=False, domain=domain,
                    conversation_history=history_snapshot, primary_name=primary["name"] if primary else None
                )
                return {
                    "npc": secondary["name"],
                    "role": secondary["role"],
                    "stage_direction": res["stage_direction"],
                    "speech": res["speech"],
                    "turn_role": "secondary_speaker"
                }

            secondary_resp = self.llm_client.generate_npc_response(
                npc_profile=secondary_profile,
                user_message=message,
                context_location=secondary_ctx_loc,
                interlocutor_name=player_name,
                interaction_mode="general_room_secondary",
                conversation_history=history_snapshot,
                fallback_handler=secondary_fallback,
                precomputed_briefing=secondary_briefing,
                defer_memory_ops=True,
            )
            secondary_resp["turn_role"] = "secondary_speaker"

        # FASE 5 (con lock): Persistir secundario y actualizar historial de sala
        with self.state_lock:
            if secondary and secondary_resp is not None:
                ag_sec = self.active_agents.get(secondary["name"])
                sec_cortex = getattr(ag_sec.memory, "cortex", None) if ag_sec else None
                pending_sec_ops = secondary_resp.pop("pending_memory_ops", None) or []
                if sec_cortex and pending_sec_ops:
                    secondary_resp["memory_ops_applied"] = MemoryToolExecutor.execute_operations(
                        sec_cortex, pending_sec_ops, current_tick=self.chronos.tick
                    )
                if sec_cortex:
                    sec_cortex.record_dialogue(
                        interlocutor=player_name,
                        message_spoken=message,
                        my_reply=secondary_resp["speech"],
                        tick=self.chronos.tick,
                        topic=domain
                    )
                npc_responses.append(secondary_resp)

            history = list(self.location_dialogue_history.get(location_id, []))
            history.append({
                "speaker": player_name,
                "text": message,
                "is_user": True,
                "location": location_id,
                "domain": domain
            })
            if primary and primary_resp is not None:
                history.append({
                    "speaker": primary["name"],
                    "text": primary_resp["speech"],
                    "stage_direction": primary_resp["stage_direction"],
                    "is_user": False,
                    "location": location_id,
                    "domain": domain,
                    "is_primary": True
                })
            if secondary and secondary_resp is not None:
                history.append({
                    "speaker": secondary["name"],
                    "text": secondary_resp["speech"],
                    "stage_direction": secondary_resp["stage_direction"],
                    "is_user": False,
                    "location": location_id,
                    "domain": domain,
                    "is_primary": False
                })

            if len(history) > 10:
                history = history[-10:]
            self.location_dialogue_history[location_id] = history
            hist_len = len(history)

        return {
            "location_name": loc_name,
            "speaker": player_name,
            "mode": "general_room_chat",
            "message": message,
            "domain": domain,
            "audience_size": audience_size,
            "primary_speaker": primary["name"] if primary else None,
            "secondary_speaker": secondary["name"] if secondary else None,
            "npc_responses": npc_responses,
            "ambient_reactions": ambient,
            "dialogue_history_turns": hist_len
        }

    def whisper_direct_npc_chat(self, npc_name: str, player_name: str, message: str) -> Dict[str, Any]:
        """
        Chat Directo / Susurro con Inferencia Dual (LM Bionic Gemma + ToM + Fallback).
        Ejecuta la llamada HTTP a LM Studio fuera de `self.state_lock` para no bloquear
        peticiones de lectura concurrentes del servidor web.
        """
        # FASE 1 (con lock): Resolver NPC, hidratar agente, evaluar FastDecisionGate y precomputar briefing
        with self.state_lock:
            target_match = None
            target_low = npc_name.strip().lower()
            for n in self.npcs:
                if n.lower() == target_low:
                    target_match = n
                    break
            real_name = target_match if target_match else npc_name.strip()
            npc_live = self.npcs.get(real_name)
            if not npc_live:
                return {"error": f"NPC '{npc_name}' no encontrado."}
            npc_snap = dict(npc_live)

            loc = self.locations.get(npc_snap["current_location"], LocationSpace("valle", "El Valle", "valle", "public"))
            loc_snap = asdict(loc)
            w_key = f"{player_name}_{real_name}"
            w_hist_snap = list(self.whisper_dialogue_history.get(w_key, []))

            ag_w = self.get_or_create_full_agent(real_name)
            w_cortex = getattr(ag_w.memory, "cortex", None) if ag_w else None
            w_profile = {**npc_snap, "cortex": w_cortex, "psyche": ag_w.sheet.psyche if ag_w else None}
            cur_tick = self.chronos.tick
            ctx_loc_snap = {**loc_snap, "tick": cur_tick, "atmosphere": self.chronos.get_atmospheric_state(loc.region)}

            w_gate = FastDecisionGate.evaluate_request(
                npc_profile=w_profile,
                user_message=message,
                location_context={**loc_snap, "tick": cur_tick, "player_name": player_name},
                cortex=w_cortex,
                conversation_history=w_hist_snap,
                agent_obj=ag_w
            )

            resp: Optional[Dict[str, Any]] = None
            needs_llm = False
            w_briefing = ""
            if w_gate.verdict != "ESCALATE_TO_SYSTEM2" and w_gate.direct_speech:
                resp = {
                    "npc": npc_snap["name"],
                    "role": npc_snap["role"],
                    "stage_direction": w_gate.stage_direction or "(responde en privado)",
                    "speech": w_gate.direct_speech,
                    "engine_used": f"decision_gate ({w_gate.verdict.lower()})",
                    "latency_ms": w_gate.latency_ms,
                    "tokens_used": 0
                }
            else:
                needs_llm = True
                if w_cortex and hasattr(w_cortex, "assemble_context_briefing"):
                    try:
                        w_briefing = w_cortex.assemble_context_briefing(
                            query=message,
                            current_tick=cur_tick,
                            current_valence=npc_snap.get("pad", {}).get("pleasure", 0.0),
                            token_budget=350,
                        )
                    except Exception as exc:
                        logger.warning("Error ensamblando briefing de susurro para %s: %s", real_name, exc)

        # FASE 2 (SIN lock): Inferencia LLM local / fallback heurístico
        if needs_llm:
            def fallback_direct_builder():
                ctx_res = ConversationalArbiter.generate_contextual_response(
                    npc=npc_snap,
                    user_message=message,
                    location=loc_snap,
                    player_name=player_name,
                    is_primary=True,
                    domain="whisper_direct",
                    conversation_history=w_hist_snap
                )
                return {
                    "npc": npc_snap["name"],
                    "role": npc_snap["role"],
                    "stage_direction": ctx_res["stage_direction"],
                    "speech": ctx_res["speech"]
                }

            resp = self.llm_client.generate_npc_response(
                npc_profile=w_profile,
                user_message=message,
                context_location=ctx_loc_snap,
                interlocutor_name=player_name,
                interaction_mode="direct_whisper",
                conversation_history=w_hist_snap,
                fallback_handler=fallback_direct_builder,
                precomputed_briefing=w_briefing,
                defer_memory_ops=True,
            )

        assert resp is not None

        # FASE 3 (con lock): Persistir PAD, diálogo, memory_ops, ToM, reputación e historial
        with self.state_lock:
            npc = self.npcs.get(real_name, npc_snap)
            ag_w = self.active_agents.get(real_name)
            w_cortex = getattr(ag_w.memory, "cortex", None) if ag_w else None
            cur_tick = self.chronos.tick

            if ag_w:
                npc["pad"] = {
                    "pleasure": round(ag_w.sheet.emotions.current_pad.pleasure, 2),
                    "arousal": round(ag_w.sheet.emotions.current_pad.arousal, 2),
                    "dominance": round(ag_w.sheet.emotions.current_pad.dominance, 2),
                }

            tom_veracity = "neutral_claim"
            pending_ops = resp.pop("pending_memory_ops", None) or []
            applied_ops = list(resp.get("memory_ops_applied") or [])
            if w_cortex:
                if pending_ops:
                    applied_ops.extend(
                        MemoryToolExecutor.execute_operations(w_cortex, pending_ops, current_tick=cur_tick)
                    )
                w_cortex.record_dialogue(
                    interlocutor=player_name,
                    message_spoken=message,
                    my_reply=resp["speech"],
                    tick=cur_tick,
                    valence=npc["pad"]["pleasure"],
                    topic="whisper_direct"
                )
                if not applied_ops:
                    applied_ops = MemoryToolExecutor.extract_and_apply_from_turn(
                        cortex=w_cortex,
                        interlocutor_name=player_name,
                        user_message=message,
                        current_tick=cur_tick,
                    )
                if ag_w:
                    tom_check = ag_w.sheet.tom.assess_statement_veracity(
                        speaker_name=player_name,
                        statement_text=message,
                        epistemic_graph=ag_w.sheet.knowledge,
                        bi_temporal_store=w_cortex.bi_temporal,
                    )
                    tom_veracity = tom_check["verdict"]
                    deed_hit = SocialReputationEngine.detect_deed_in_dialogue(message)
                    if deed_hit:
                        SocialReputationEngine.record_player_deed(
                            agent_obj=ag_w,
                            interlocutor_name=player_name,
                            deed_type=deed_hit[0],
                            description=deed_hit[1],
                            current_tick=cur_tick,
                        )

            w_hist = list(self.whisper_dialogue_history.get(w_key, []))
            w_hist.append({"speaker": player_name, "text": message, "is_user": True})
            w_hist.append({"speaker": real_name, "text": resp["speech"], "stage_direction": resp["stage_direction"], "is_user": False})
            if len(w_hist) > 10:
                w_hist = w_hist[-10:]
            self.whisper_dialogue_history[w_key] = w_hist
            pad_out = dict(npc["pad"])

        return {
            "mode": "direct_whisper",
            "interlocutor": resp["npc"],
            "role": resp["role"],
            "emotional_state": pad_out,
            "stage_direction": resp["stage_direction"],
            "speech": resp["speech"],
            "engine_used": resp.get("engine_used", "hybrid_engine"),
            "memory_ops_applied": applied_ops,
            "tom_veracity": tom_veracity,
            "tom_attention": "Foco de atención individual activo; confidencialidad respetada."
        }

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
        """
        Obtiene el agente DualSystemNPC desde la fuente única de verdad (self.active_agents),
        o lo instancia con una CharacterSheet completa a partir del catálogo de 205 NPCs de Aethelgard.
        """
        registry = self.active_agents if active_agents is None else active_agents
        target_match = None
        for n in self.npcs:
            if n.lower() == npc_name.strip().lower():
                target_match = n
                break
        clean_name = target_match if target_match else npc_name.strip()
        if clean_name in registry:
            self.active_agents[clean_name] = registry[clean_name]
            return registry[clean_name]
        if clean_name in self.active_agents:
            registry[clean_name] = self.active_agents[clean_name]
            return self.active_agents[clean_name]

        npc_info = self.npcs.get(clean_name)
        if not npc_info:
            return None

        from core.character_sheet import (
            CharacterSheet, FixedIdentity, ProceduralSkill, SocialDossier
        )
        from core.psyche import PsycheProfile, PhobiaTrigger
        from core.agent import DualSystemNPC
        from core.emotions import EmotionalState, PADCoordinates

        pad_data = npc_info.get("pad", {"pleasure": 0.2, "arousal": 0.3, "dominance": 0.3})
        role = npc_info.get("role", "Habitante")
        values = npc_info.get("values", ["Trabajo honesto", "Respeto comunitario"])
        hobby = npc_info.get("hobby", "Pasear al atardecer")
        work_loc = self.locations.get(npc_info.get("workplace_id", ""))
        biome_id = work_loc.region if work_loc else "valle"

        # Respetar el anhelo existencial ÚNICO del catálogo de Aethelgard (sin sobrescribir con plantilla genérica)
        catalog_longing = str(npc_info.get("existential_longing") or "").strip()
        longing = catalog_longing or f"Ser reconocido como alguien justo y diestro en su oficio de {role}."
        dreams = [
            longing,
            f"Dedicar tiempo sereno a su afición personal: {hobby}",
            f"Honrar sus principios ({values[0]}) junto a los vecinos de Aethelgard" if values else "Vivir en una comunidad justa y próspera",
        ]

        # Fobias y miedos racionales diferenciados según oficio y bioma (en vez de clonar la misma fobia a los 205 NPCs)
        role_low = role.lower()
        if any(k in role_low for k in ("posader", "taberner", "cociner", "panader", "horner", "carpint", "ebanist")):
            phobias = [
                PhobiaTrigger(
                    name="Pánico a incendios en el obrador",
                    keywords=["incendio", "fuego", "llamas", "ceniza"],
                    reaction_narrative="se sobresalta mirando hacia la chimenea y busca agua o la salida con respiración agitada",
                    intensity=0.72,
                )
            ]
            fears = [
                f"Que un incendio o una escasez súbita arruine su labor de {role}",
                "Perder la confianza de los clientes por mercancía adulterada",
            ]
        elif any(k in role_low for k in ("miner", "canter", "picapedr", "espele", "subterr")) or biome_id in ("cantera", "subterraneo"):
            phobias = [
                PhobiaTrigger(
                    name="Claustrofobia por derrumbes subterráneos",
                    keywords=["derrumbe", "encierro", "oscuridad", "claustrofobia"],
                    reaction_narrative="se queda rígido mirando el techo y retrocede buscando cielo abierto",
                    intensity=0.78,
                )
            ]
            fears = [
                "Quedar atrapado en una galería hundida sin relevo",
                "Siniestros por sobrecarga de extracción sin entibado",
            ]
        elif any(k in role_low for k in ("marin", "pescad", "barquer", "naveg", "farer", "puerto")) or biome_id in ("costa", "lago", "isla", "delta", "fiordos"):
            phobias = [
                PhobiaTrigger(
                    name="Aversión a naufragios y galernas en niebla",
                    keywords=["naufragio", "ahogamiento", "niebla", "tormenta"],
                    reaction_narrative="aprieta los puños vigilando el oleaje y evita acercarse al borde del muelle",
                    intensity=0.74,
                )
            ]
            fears = [
                "Perder la embarcación o la carga en una galerna inesperada",
                "Quedar aislado en la bruma lejos de la costa",
            ]
        elif any(k in role_low for k in ("curand", "botic", "sanad", "herbor", "alquim", "médic")) or biome_id in ("pantano", "selva"):
            phobias = [
                PhobiaTrigger(
                    name="Terror a plagas y contaminación de remedios",
                    keywords=["plaga", "veneno", "contagio", "podredumbre"],
                    reaction_narrative="retrocede cubriéndose boca y nariz mientras inspecciona sus frascos con inquietud",
                    intensity=0.68,
                )
            ]
            fears = [
                "No llegar a tiempo con un antídoto o infusión ante una fiebre grave",
                "Contaminación de las aguas o de las hierbas medicinales",
            ]
        elif any(k in role_low for k in ("tasador", "aduan", "banquer", "mercader", "comerc", "notari")):
            phobias = [
                PhobiaTrigger(
                    name="Ansiedad aguda ante motines y saqueos",
                    keywords=["saqueo", "motín", "incendio", "ruina"],
                    reaction_narrative="palidece y protege instintivamente sus registros buscando a la guardia",
                    intensity=0.70,
                )
            ]
            fears = [
                "Insolvencia repentina, falsificación de moneda o quiebra de rutas",
                "Perder los libros de cuentas o el crédito gremial",
            ]
        elif any(k in role_low for k in ("montañ", "cazad", "vigía", "explor", "astrón", "erudit", "cronist")) or biome_id in ("montana", "canon", "tundra"):
            phobias = [
                PhobiaTrigger(
                    name="Vértigo ante abismos y tormentas de altura",
                    keywords=["abismo", "alturas", "caida", "tormenta"],
                    reaction_narrative="se aferra a un punto firme evitando mirar al vacío con pulso acelerado",
                    intensity=0.66,
                )
            ]
            fears = [
                "Quedar atrapado en un paso cerrado por ventisca o desprendimiento",
                "Perder los cuadernos de campo o la memoria de lo documentado",
            ]
        else:
            phobias = [
                PhobiaTrigger(
                    name="Sobresalto ante tormentas violentas y fuego",
                    keywords=["tormenta", "incendio", "derrumbe"],
                    reaction_narrative="busca resguardo bajo techo firme con expresión tensa",
                    intensity=0.62,
                )
            ]
            fears = [
                f"Pérdida de sustento o herramientas esenciales para {role}",
                "Conflictos violentos o abusos de autoridad en la comarca",
            ]

        passions = [hobby, values[0] if values else "Trato honesto", f"Excelencia en {role}"]
        aversions = ["Engaños comerciales", "Usura", "Deslealtad"]

        psyche = PsycheProfile(
            dreams_and_hopes=dreams,
            existential_longing=longing,
            rational_fears=fears,
            irrational_phobias=phobias,
            passions=passions,
            aversiones=aversions
        )

        identity = FixedIdentity(
            name=clean_name,
            age=npc_info.get("age", 35),
            gender=npc_info.get("gender", "Femenino" if clean_name in ["Valia", "Elena", "Marta", "Sira", "Fiona", "Maeve", "Elowen", "Lyra", "Tressa", "Nessa", "Mira"] else "Masculino"),
            cognitive_style=npc_info.get("dialogue_tone", "Cotidiano y sobrio"),
            core_values=values
        )

        init_pad = PADCoordinates(
            pleasure=pad_data.get("pleasure", 0.2),
            arousal=pad_data.get("arousal", 0.3),
            dominance=pad_data.get("dominance", 0.3)
        )
        sheet = CharacterSheet(
            fixed_identity=identity,
            initial_role=role,
            psyche=psyche,
            initial_pad=init_pad
        )
        sheet.emotions.current_pad = PADCoordinates(
            pleasure=pad_data.get("pleasure", 0.2),
            arousal=pad_data.get("arousal", 0.3),
            dominance=pad_data.get("dominance", 0.3)
        )

        # Habilidad inicial de oficio
        sheet.add_skill(ProceduralSkill(
            name=f"Maestría en {role}",
            description=f"Protocolo de ejecución práctica de las tareas de {role}.",
            steps=["Preparar herramientas del oficio", "Evaluar calidad de materias primas", "Ejecutar la labor con esmero artesanal", "Inspeccionar el resultado final"],
            prerequisites=[f"Taller en {npc_info.get('workplace_id', 'valle')}"],
            mastery_narrative="Décadas de experiencia acumulada en Aethelgard."
        ))

        # Conocimiento de partida en el Grafo Epistémico
        sheet.knowledge.add_knowledge(
            topic=role.lower(),
            insight=f"En el oficio de {role}, el secreto reside en: {values[0] if values else 'la constancia'}.",
            provenance_type="empirical",
            source_details={"origen": "Práctica cotidiana en Aethelgard"},
            confidence=0.92,
            tags=[role.lower(), "oficio", clean_name.lower()]
        )

        # Asignar facción/gremio oficial en SocialInstitutionsManager (Fase 6)
        faction_id = self.governance.get_faction(clean_name, role, biome_id)
        if faction_id not in sheet.institutions.factions:
            sheet.institutions.factions.append(faction_id)

        # Crear agente cognitivo dual y registrarlo en el registro único
        new_agent = DualSystemNPC(character_sheet=sheet, name=clean_name, role=role)
        # Sincronizar árbol genealógico real y estado civil en el Córtex (Fase 7)
        self.kinship.sync_kinship_to_cortex(new_agent, self.npcs, tick=self.chronos.tick)
        self.active_agents[clean_name] = new_agent
        registry[clean_name] = new_agent
        return new_agent

    def get_npc_full_brain(self, npc_name: str, active_agents: Optional[Dict[str, Any]] = None, current_tick: Optional[int] = None) -> Optional[Dict[str, Any]]:
        """
        Construye la radiografía cognitiva completa y multidimensional de cualquier NPC
        para inspeccionar su psique, afecto PAD, pulsiones, grafo de memoria, ToM y evolución.
        """
        tick_val = self.chronos.tick if current_tick is None else current_tick
        agent = self.get_or_create_full_agent(npc_name, active_agents)
        if not agent:
            return None

        from core.memory_profiler import MemoryProfiler, MemoryEvolutionTracker
        from dataclasses import asdict

        telem = MemoryProfiler.profile_agent(agent, current_tick=tick_val)
        history = MemoryEvolutionTracker.get_history(agent.name)

        npc_info = self.npcs.get(agent.name, {})

        # Extraer modelos ToM
        tom_models = []
        if hasattr(agent.sheet, 'tom') and agent.sheet.tom:
            for target, model in agent.sheet.tom.mental_models.items():
                tom_models.append({
                    "target_name": model.target_name,
                    "inferred_role_intent": model.inferred_role_intent,
                    "suspicion_level": round(model.suspicion_level, 2),
                    "second_order_beliefs": model.second_order_beliefs,
                    "deceptions_detected_count": len(model.detected_deceptions)
                })

        # Extraer conocimientos epistémicos
        knowledge_list = []
        if hasattr(agent.sheet, 'knowledge') and agent.sheet.knowledge:
            for k in agent.sheet.knowledge.nodes.values():
                knowledge_list.append({
                    "id": k.id,
                    "topic": k.topic,
                    "insight": k.insight,
                    "provenance": k.provenance_type,
                    "confidence": round(k.confidence, 2)
                })

        # Extraer habilidades
        skills_list = []
        if hasattr(agent.sheet, 'skills'):
            for s in agent.sheet.skills.values():
                skills_list.append({
                    "name": s.name,
                    "description": s.description,
                    "steps": s.steps,
                    "mastery": s.mastery_narrative
                })

        # Extraer contratos e instituciones
        contracts_list = []
        if hasattr(agent.sheet, 'institutions') and agent.sheet.institutions:
            for c in agent.sheet.institutions.active_contracts:
                contracts_list.append({
                    "id": c.id,
                    "with": c.counterparty_name,
                    "terms": c.description_terms,
                    "status": c.status,
                    "deadline_tick": c.deadline_tick
                })
        # Generar grafos epistémico, episódico, evolución y arquitectura desde la memoria REAL del agente
        ep_graph = CognitiveGraphGenerator.build_epistemic_graph(npc_info, agent=agent)
        xp_graph = CognitiveGraphGenerator.build_episodic_experience_graph(npc_info, current_tick=tick_val, agent=agent)
        evo_traj = CognitiveGraphGenerator.build_evolution_trajectory(npc_info, current_tick=tick_val, history=history, agent=agent)
        cog_arch = CognitiveGraphGenerator.build_cognitive_architecture_matrix(npc_info, telemetry=telem)

        # Incluir habilidades ejecutables de SkillLibrary junto a las de oficio
        cortex_obj = getattr(agent.memory, "cortex", None)
        if cortex_obj and getattr(cortex_obj, "skill_library", None):
            for esk in cortex_obj.skill_library.skills.values():
                skills_list.append({
                    "name": esk.name,
                    "description": esk.description,
                    "steps": [st.narrative_detail or f"{st.action} ({st.target})" for st in esk.steps],
                    "mastery": f"{int(esk.mastery_level * 100)}% ({esk.times_practiced} prácticas | {esk.source_origin})"
                })

        return {
            "name": agent.name,
            "family": npc_info.get("family", "Gremio Libre"),
            "faction_id": self.governance.get_faction(agent.name, agent.role),
            "faction_name": FACTIONS_CATALOG[self.governance.get_faction(agent.name, agent.role)]["name"],
            "role": agent.role,
            "age": agent.sheet.identity.age,
            "gender": agent.sheet.identity.gender,
            "cognitive_style": agent.sheet.identity.cognitive_style,
            "core_values": agent.sheet.identity.core_values,
            "residence_id": npc_info.get("residence_id", ""),
            "workplace_id": npc_info.get("workplace_id", ""),
            "hobby": npc_info.get("hobby", ""),
            "dialogue_tone": npc_info.get("dialogue_tone", ""),
            "autonomy_unlocked": agent.autonomy_unlocked,
            "current_goal": agent.current_goal,
            "pad": {
                "pleasure": round(agent.sheet.emotions.current_pad.pleasure, 2),
                "arousal": round(agent.sheet.emotions.current_pad.arousal, 2),
                "dominance": round(agent.sheet.emotions.current_pad.dominance, 2),
                "active_emotion_label": agent.sheet.emotions.active_emotion_label
            },
            "homeostasis_drives": agent.drives.to_dict(),
            "daily_diary": cortex_obj.get_daily_diary(current_tick=tick_val, window_ticks=96) if cortex_obj else [],
            "experiential_lessons": ExperientialLearningEngine.get_active_lessons(cortex_obj, limit=10) if cortex_obj else [],
            "amem_links_total": sum(len(m.metadata.get("linked_memory_ids", [])) for m in cortex_obj.items.values() if m.is_active) if cortex_obj else 0,
            "psyche": {
                "dreams_and_hopes": agent.sheet.psyche.dreams_and_hopes,
                "existential_longing": agent.sheet.psyche.existential_longing,
                "rational_fears": agent.sheet.psyche.rational_fears,
                "irrational_phobias": [
                    {"name": p.name, "triggers": p.keywords, "intensity": round(p.intensity, 2)}
                    for p in agent.sheet.psyche.irrational_phobias
                ],
                "passions": agent.sheet.psyche.passions,
                "aversiones": agent.sheet.psyche.aversiones
            },
            "knowledge_nodes": knowledge_list,
            "skills": skills_list,
            "tom_models": tom_models,
            "contracts": contracts_list,
            "memory_telemetry": asdict(telem),
            "evolution_snapshots": [asdict(s) for s in history[-10:]],
            "epistemic_graph": ep_graph,
            "episodic_experience_graph": xp_graph,
            "evolution_trajectory": evo_traj,
            "cognitive_architecture": cog_arch,
            "core_memory_blocks": getattr(agent.memory, "cortex", None).core_memory.to_dict() if getattr(agent.memory, "cortex", None) else {},
            "bi_temporal_facts": getattr(agent.memory, "cortex", None).bi_temporal.to_dict() if getattr(agent.memory, "cortex", None) else {},
            "entity_relations": [asdict(r) for r in getattr(agent.memory, "cortex", None).relations] if getattr(agent.memory, "cortex", None) else [],
            "vanguard_diagnostics": getattr(agent.memory, "cortex", None).to_diagnostics_dict() if getattr(agent.memory, "cortex", None) else {},
            "kinship_tree": self.kinship.get_family_tree_summary(agent.name, self.npcs),
            "social_bonds": self.social_bonds.get_bonds_for_npc(agent.name, limit=12),
        }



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
        """
        Ejecuta el sembrado cognitivo (Cognitive Seeding / Memory Injection) en un NPC.
        Aplica un arquetipo preconfigurado o un paquete libre de recuerdos, reflexiones y hechos.
        """
        target_match = None
        for n in self.npcs:
            if n.lower() == npc_name.strip().lower():
                target_match = n
                break
        clean_name = target_match if target_match else npc_name.strip()

        agent = self.get_or_create_full_agent(clean_name, active_agents)
        if not agent:
            raise ValueError(f"No se pudo inicializar el agente cognitivo '{npc_name}'.")

        npc_dict = self.npcs.get(clean_name)
        if not npc_dict:
            raise ValueError(f"NPC '{npc_name}' no existe en el catálogo del mundo.")

        current_tick = self.chronos.tick

        if preset_id:
            res = CognitiveSeedingEngine.apply_preset_to_agent(
                agent_name=clean_name,
                agent_obj=agent,
                npc_dict=npc_dict,
                preset_id=preset_id,
                current_tick=current_tick
            )
        elif custom_data:
            res = CognitiveSeedingEngine.apply_custom_injection(
                agent_name=clean_name,
                agent_obj=agent,
                npc_dict=npc_dict,
                custom_data=custom_data,
                current_tick=current_tick
            )
        else:
            raise ValueError("Debes especificar un 'preset_id' o 'custom_data' para inyectar memoria.")

        # Registrar snapshot en el tracker de evolución de memoria
        from core.memory_profiler import MemoryProfiler
        telem = MemoryProfiler.profile_agent(agent, current_tick=current_tick)

        res["telemetry"] = asdict(telem)
        return res

    def search_npc_memory(self, npc_name: str, query: str, top_k: int = 5,
                          modal_filter: Optional[List[str]] = None) -> Dict[str, Any]:
        """Ejecuta búsqueda híbrida 5-canales RRF (Vector + BM25 + Grafo + Recencia + PAD) sobre un NPC."""
        agent = self.get_or_create_full_agent(npc_name)
        if not agent or not getattr(agent.memory, "cortex", None):
            return {"error": f"NPC '{npc_name}' no encontrado."}
        cortex = agent.memory.cortex
        detailed = cortex.retrieve_hybrid_detailed(
            query=query,
            current_tick=self.chronos.tick,
            current_valence=agent.sheet.emotions.current_pad.pleasure,
            modal_filter=modal_filter,
            top_k=top_k,
        )
        return {
            "npc": agent.name,
            "query": query,
            "tick": self.chronos.tick,
            "embedding_backend": cortex.embedding_engine.active_backend,
            "results": [
                {
                    "id": r["item"].id,
                    "modality": r["item"].modality,
                    "content": r["item"].content,
                    "tick": r["item"].tick,
                    "rrf_score": r["rrf_score"],
                    "channels": r["channels"],
                }
                for r in detailed
            ],
        }

    # =========================================================================
    # FASE 3: MUNDO VIVO EN BUCLE CERRADO (REPUTACIÓN, COMERCIO Y TRATADOS)
    # =========================================================================

    def get_reputation_status(self, npc_name: str, player_name: str = "Aventurero",
                              city_market: Optional[Any] = None) -> Dict[str, Any]:
        """Consulta el estado real de confianza, política comercial y catálogo propio de un NPC."""
        agent = self.get_or_create_full_agent(npc_name)
        if not agent:
            return {"error": f"NPC '{npc_name}' no encontrado."}
        cortex = getattr(agent.memory, "cortex", None)
        policy = SocialReputationEngine.evaluate_commercial_policy(agent, cortex, player_name)
        artisan_products = []
        if city_market is not None:
            for c in city_market.get_products_by_producer(agent.name):
                artisan_products.append(asdict(c))
        skills_summary = []
        if cortex and getattr(cortex, "skill_library", None):
            for sk in cortex.skill_library.skills.values():
                skills_summary.append({
                    "skill_id": sk.skill_id,
                    "name": sk.name,
                    "produced_item_name": sk.produced_item_name,
                    "base_price_silver": sk.market_value_silver,
                    "effective_price_silver": round(max(1.0, sk.market_value_silver * policy.price_multiplier), 2) if policy.allow_trade else 0.0,
                    "mastery_level": sk.mastery_level,
                    "source_origin": sk.source_origin,
                })
        return {
            "npc": agent.name,
            "role": agent.role,
            "tick": self.chronos.tick,
            "silver_coins": round(float(agent.sheet.inventory.silver_coins), 2),
            "policy": policy.to_dict(),
            "artisan_market_products": artisan_products,
            "skills_catalog": skills_summary,
        }

    def record_reputation_deed(self, npc_name: str, player_name: str, deed_type: str,
                               description: str, silver_amount: float = 0.0) -> Dict[str, Any]:
        """Registra un acto de ayuda, estafa o comercio justo sobre un NPC y actualiza su PAD."""
        agent = self.get_or_create_full_agent(npc_name)
        if not agent:
            return {"success": False, "error": f"NPC '{npc_name}' no encontrado."}
        res = SocialReputationEngine.record_player_deed(
            agent_obj=agent,
            interlocutor_name=player_name,
            deed_type=deed_type,
            description=description,
            current_tick=self.chronos.tick,
            silver_amount=silver_amount,
        )
        if agent.name in self.npcs:
            self.npcs[agent.name]["pad"] = {
                "pleasure": round(agent.sheet.emotions.current_pad.pleasure, 2),
                "arousal": round(agent.sheet.emotions.current_pad.arousal, 2),
                "dominance": round(agent.sheet.emotions.current_pad.dominance, 2),
            }
        return res

    def ingest_treatise_and_update_offer(self, npc_name: str, book_title: str, author: str,
                                         raw_text: str, category: str = "cocina",
                                         city_market: Optional[Any] = None,
                                         tick_override: Optional[int] = None) -> Dict[str, Any]:
        """
        Bucle cerrado de aprendizaje documental -> cambio orgánico de oferta comercial:
        1. El NPC lee e ingiere el tratado en las 4 capas de KnowledgeIngestionEngine.
        2. Cada ExecutableSkill adquirida registra automáticamente su producto artesanal
           en CityResourceMarket (vinculado a producer_npc y origin_book).
        3. Asienta un hecho bi-temporal 'oferta_comercial' y actualiza el scratchpad del NPC.
        """
        agent = self.get_or_create_full_agent(npc_name)
        if not agent or not getattr(agent.memory, "cortex", None):
            return {"success": False, "error": f"NPC '{npc_name}' o Córtex no encontrado."}

        cortex = agent.memory.cortex
        cur_tick = self.chronos.tick if tick_override is None else int(tick_override)
        before_skills = set(cortex.skill_library.skills.keys()) if getattr(cortex, "skill_library", None) else set()

        ing_res = KnowledgeIngestionEngine.ingest_book_or_document(
            cortex=cortex,
            book_title=book_title,
            author=author,
            raw_text=raw_text,
            category=category,
            current_tick=cur_tick,
            llm_client=self.llm_client,
        )

        market_products_added: List[Dict[str, Any]] = []
        if getattr(cortex, "skill_library", None):
            for sid, sk in cortex.skill_library.skills.items():
                is_new = sid not in before_skills or sk.name in ing_res.skills_acquired
                if not is_new:
                    continue
                slug = re.sub(r"[^a-z0-9]+", "_", sk.produced_item_name.lower()).strip("_")[:36] or sid
                comm_id = f"artesania_{slug}"
                if city_market is not None:
                    comm = city_market.register_artisan_product(
                        comm_id=comm_id,
                        name=sk.produced_item_name,
                        base_price=sk.market_value_silver,
                        initial_stock=4.0,
                        producer_npc=agent.name,
                        source_skill_id=sk.skill_id,
                        category=category,
                        origin_book=book_title,
                    )
                    market_products_added.append(asdict(comm))

                # Registrar oferta comercial en memoria bi-temporal y protegida
                cortex.bi_temporal.assert_fact(
                    subject=agent.name,
                    predicate="oferta_comercial",
                    object_value=f"{sk.produced_item_name} ({sk.market_value_silver:.0f} MP, aprendido de '{book_title}')",
                    tick=cur_tick,
                    source_type="direct_observation",
                    source_agent=agent.name,
                    confidence=0.96,
                    tags=["oferta_comercial", "comercio", category],
                )
                ev_item = cortex.record_event(
                    event_text=(
                        f"Nueva oferta comercial (T-{cur_tick}): tras estudiar '{book_title}', incorporé "
                        f"'{sk.produced_item_name}' a mi catálogo artesanal a {sk.market_value_silver:.0f} MP."
                    ),
                    tick=cur_tick,
                    importance=0.90,
                    valence=+0.65,
                    entities=[agent.name, sk.produced_item_name, book_title, "oferta_comercial"],
                    provenance="direct_experience",
                )
                ev_item.metadata["protected_landmark"] = True

        if market_products_added:
            names_str = ", ".join(p["name"] for p in market_products_added[:3])
            cortex.core_memory.append(
                label="active_task",
                content=f"- Oferta comercial ampliada (T-{cur_tick}): ofrecer {names_str} en mi puesto.",
            )

        return {
            "success": True,
            "result": asdict(ing_res),
            "market_products_added": market_products_added,
        }

    def execute_player_trade(self, npc_name: str, player_name: str, commodity_id: str,
                             quantity: float = 1.0, city_market: Optional[Any] = None,
                             player_funds: float = 999.0) -> Dict[str, Any]:
        """
        Ejecuta una compra comercial directa con un NPC aplicando su política de reputación:
        - BLACKLISTED_FRAUDSTER -> bloqueo inmediato (0 tokens, sin venta).
        - SUSPICIOUS            -> +30% de recargo y aviso de verificación de monedas.
        - TRUSTED_BENEFACTOR    -> -20% descuento de gratitud.
        """
        agent = self.get_or_create_full_agent(npc_name)
        if not agent or not getattr(agent.memory, "cortex", None):
            return {"success": False, "error": f"NPC '{npc_name}' no encontrado."}

        cortex = agent.memory.cortex
        policy = SocialReputationEngine.evaluate_commercial_policy(agent, cortex, player_name)

        if self.governance.is_boycotted(player_name):
            return {
                "success": False,
                "blocked_by_distrust": True,
                "blocked_by_boycott": True,
                "npc": agent.name,
                "interlocutor": player_name,
                "policy": policy.to_dict(),
                "npc_speech": (
                    f"Lo siento, {player_name}, pero pesa sobre ti un embargo gremial oficial aprobado en Asamblea de Aethelgard. "
                    f"Ningún puesto del valle puede venderte hasta que se levante el boicot."
                ),
            }

        if not policy.allow_trade:
            return {
                "success": False,
                "blocked_by_distrust": True,
                "blocked_by_boycott": False,
                "npc": agent.name,
                "interlocutor": player_name,
                "policy": policy.to_dict(),
                "npc_speech": (
                    f"No te venderé ni una sola pieza, {player_name}. Recuerdo bien cómo intentaste estafarme "
                    f"y no me fío de tus monedas."
                ),
            }

        if city_market is None:
            return {"success": False, "error": "Mercado gremial no disponible."}

        tx = city_market.execute_transaction(
            buyer_name=player_name,
            comm_id=commodity_id,
            quantity=float(quantity),
            buyer_funds=float(player_funds),
            price_multiplier=policy.price_multiplier,
        )
        if not tx.get("success"):
            return {**tx, "npc": agent.name, "policy": policy.to_dict()}

        # Recaudar tasa fiscal comunal (Fase 6) y acreditar monto neto al NPC
        tax_paid = self.governance.collect_tax(tx["total_cost"], reason="venta_jugador")
        net_to_npc = round(max(0.0, tx["total_cost"] - tax_paid), 2)
        agent.sheet.inventory.silver_coins = round(agent.sheet.inventory.silver_coins + net_to_npc, 2)
        cortex.record_event(
            event_text=(
                f"Venta comercial (T-{self.chronos.tick}): vendió {quantity:g}x '{tx['commodity_name']}' a "
                f"{player_name} por {tx['total_cost']:.2f} MP (neto {net_to_npc:.2f} MP, tasa {tax_paid:.2f} MP | política {policy.tier})."
            ),
            tick=self.chronos.tick,
            importance=0.68,
            valence=+0.35 if policy.trust_score >= 0 else -0.05,
            entities=[agent.name, player_name, tx["commodity_name"], "comercio"],
            provenance="direct_experience",
            source_agent=player_name,
        )

        if policy.tier == "TRUSTED_BENEFACTOR":
            speech = (
                f"Aquí tienes {quantity:g}x {tx['commodity_name']}, {player_name}. "
                f"Con mi descuento de gratitud del 20% son solo {tx['total_cost']:.2f} MP (precio normal {tx['base_unit_price'] * quantity:.2f} MP)."
            )
        elif policy.tier == "SUSPICIOUS":
            speech = (
                f"Te entrego {quantity:g}x {tx['commodity_name']}, pero muerdo y peso cada moneda primero por los avisos que corren. "
                f"Son {tx['total_cost']:.2f} MP con el recargo de caución (+30%)."
            )
        else:
            speech = f"Trato hecho, {player_name}: {quantity:g}x {tx['commodity_name']} por {tx['total_cost']:.2f} Monedas de Plata."

        return {
            "success": True,
            "blocked_by_distrust": False,
            "blocked_by_boycott": False,
            "npc": agent.name,
            "interlocutor": player_name,
            "transaction": tx,
            "tax_paid": tax_paid,
            "net_to_npc": net_to_npc,
            "treasury_after": self.governance.treasury_silver,
            "npc_silver_after": agent.sheet.inventory.silver_coins,
            "policy": policy.to_dict(),
            "npc_speech": speech,
        }

    # =========================================================================
    # FASE 4: AUTONOMÍA COGNITIVA REAL (DIARIO EPISÓDICO, EXPEL Y A-MEM)
    # =========================================================================

    def get_npc_daily_diary(self, npc_name: str, window_ticks: int = 96) -> Dict[str, Any]:
        """Devuelve el diario episódico de la jornada actual, lecciones ExpeL, pulsiones D2A y enlaces A-MEM."""
        agent = self.get_or_create_full_agent(npc_name)
        if not agent or not getattr(agent.memory, "cortex", None):
            return {"error": f"NPC '{npc_name}' no encontrado."}
        cortex = agent.memory.cortex
        cur_tick = self.chronos.tick
        diary = cortex.get_daily_diary(current_tick=cur_tick, window_ticks=window_ticks)
        lessons = ExperientialLearningEngine.get_active_lessons(cortex, limit=10)
        amem_links = sum(len(m.metadata.get("linked_memory_ids", [])) for m in cortex.items.values() if m.is_active)
        books_read = [
            {"title": d.get("title", ""), "author": d.get("author", ""), "category": d.get("category", "")}
            for d in getattr(cortex, "archival_documents", {}).values()
        ]
        return {
            "npc": agent.name,
            "role": agent.role,
            "tick": cur_tick,
            "time_str": self.chronos.formatted_time,
            "embedding_backend": cortex.embedding_engine.active_backend,
            "d2a_drives": agent.drives.to_dict(),
            "dreams_and_hopes": agent.sheet.psyche.dreams_and_hopes,
            "hobby": self.npcs.get(agent.name, {}).get("hobby", ""),
            "daily_diary": diary,
            "diary_count": len(diary),
            "experiential_lessons": lessons,
            "lessons_count": len(lessons),
            "amem_links_total": amem_links,
            "books_read": books_read,
        }

    # =========================================================================
    # FASE 6: GOBERNANZA EMERGENTE, ECONOMÍA TERRITORIAL Y HERRAMIENTAS DE AGENCIA
    # =========================================================================

    def get_climate_disrupted_biomes(self) -> List[str]:
        """
        Determina qué biomas proveedores de materias primas tienen cortada su ruta principal
        hacia el Valle de Oakhaven por condiciones meteorológicas adversas.
        """
        weathers = self.chronos.biome_weathers
        supply_biomes = {"granja", "bosque", "cantera", "costa"}
        if self.city_market is not None:
            for c in self.city_market.commodities.values():
                if getattr(c, "origin_biome", None):
                    supply_biomes.add(c.origin_biome)

        disrupted: List[str] = []
        for b_id in sorted(supply_biomes):
            if b_id == "valle":
                continue
            route = SpatialTopologyNetwork.find_travel_route(b_id, "valle", weathers)
            if not route.get("can_travel", True):
                disrupted.append(b_id)
                continue
            # Si el paso directo principal hacia el valle está cerrado (obliga a rodeo largo), hay cuello de botella
            direct_pass = SpatialTopologyNetwork.get_pass_between(b_id, "valle")
            if direct_pass is not None:
                is_open, _ = SpatialTopologyNetwork.check_pass_transit(
                    direct_pass, weathers.get(b_id, "despejado"), weathers.get("valle", "despejado")
                )
                if not is_open:
                    disrupted.append(b_id)
            elif b_id == "costa":
                p1 = SpatialTopologyNetwork.get_pass_between("costa", "lago")
                p2 = SpatialTopologyNetwork.get_pass_between("lago", "valle")
                ok1 = SpatialTopologyNetwork.check_pass_transit(p1, weathers.get("costa", "despejado"), weathers.get("lago", "despejado"))[0] if p1 else True
                ok2 = SpatialTopologyNetwork.check_pass_transit(p2, weathers.get("lago", "despejado"), weathers.get("valle", "despejado"))[0] if p2 else True
                if not (ok1 and ok2):
                    disrupted.append(b_id)
        return disrupted

    def step_market_with_climate_and_politics(self, city_market: Optional[Any] = None,
                                              elapsed_ticks: int = 1) -> Dict[str, Any]:
        """Avanza el mercado acoplando cortes climáticos de pasos, aranceles, subsidios y topes de precios."""
        mkt = city_market or self.city_market
        if mkt is None:
            return {"blocked_biomes": [], "disruptions": []}
        blocked = self.get_climate_disrupted_biomes()
        mkt.simulate_consumption_and_replenishment(
            elapsed_ticks=elapsed_ticks,
            blocked_biomes=blocked,
            tariff_rate=self.governance.caravan_tariff_rate,
            flour_subsidy=self.governance.flour_subsidy_active,
            price_cap_multiplier=self.governance.price_cap_multiplier,
        )
        disruptions = list(getattr(mkt, "last_supply_disruptions", []))
        if disruptions and hasattr(self.simulation, "narrative_fields"):
            self.simulation.narrative_fields.spawn_dynamic_attractor(
                attractor_id="attr_escasez_climatica",
                title="Carestía por Cortes Climáticos en el Mercado",
                description=f"Rutas de abastecimiento afectadas: {', '.join(disruptions[:3])}.",
                location_id="plaza_valle",
                location_name="Plaza Mayor del Valle",
                thematic_tags=["comercio", "harina", "gremio", "solidaridad", "precios"],
                valence_impact=-0.30,
                intensity=0.84,
                expires_at_tick=self.chronos.tick + 96,
            )
        return {"blocked_biomes": blocked, "disruptions": disruptions}

    def get_political_status(self, city_market: Optional[Any] = None) -> Dict[str, Any]:
        """Devuelve estado completo de Gobernanza, Tesorería, Facciones, Leyes, Préstamos y Agencia (Fase 6)."""
        mkt = city_market or self.city_market
        snap = self.governance.get_policy_snapshot()
        active_contracts: List[Dict[str, Any]] = []
        seen_cids = set()
        for ag in self.active_agents.values():
            inst = getattr(ag.sheet, "institutions", None)
            if not inst:
                continue
            for c in inst.active_contracts:
                if c.id not in seen_cids:
                    seen_cids.add(c.id)
                    active_contracts.append(asdict(c))

        return {
            "tick": self.chronos.tick,
            "time_str": self.chronos.formatted_time,
            "governance": snap,
            "climate_disrupted_biomes": self.get_climate_disrupted_biomes(),
            "market_disruptions": list(getattr(mkt, "last_supply_disruptions", [])) if mkt else [],
            "loans": [asdict(l) for l in self.agency_toolbox.loans[-20:]],
            "active_loans_count": sum(1 for l in self.agency_toolbox.loans if l.status == "active"),
            "bilateral_trades_count": len(self.agency_toolbox.bilateral_trades_log),
            "recent_bilateral_trades": self.agency_toolbox.bilateral_trades_log[-10:],
            "communal_builds_count": len(self.agency_toolbox.communal_builds_log),
            "recent_communal_builds": self.agency_toolbox.communal_builds_log[-10:],
            "contracts_count": len(active_contracts),
            "recent_contracts": active_contracts[-10:],
            "active_attractors": self.simulation.narrative_fields.list_active_attractors(),
            "tool_schemas": TOOL_SCHEMAS,
        }

    def trigger_civic_assembly(self, proposer_name: Optional[str] = None,
                               forced_type: Optional[str] = None,
                               target_entity: Optional[str] = None,
                               city_market: Optional[Any] = None) -> Dict[str, Any]:
        """Convoca una asamblea gremial y somete a votación racional entre los agentes hidratados."""
        mkt = city_market or self.city_market
        # Garantizar quórum mínimo de 4 agentes representativos si hay pocos hidratados
        if len(self.active_agents) < 4:
            for default_name in ("Valia", "Bruno", "Tressa", "Julian", "Belisario", "Elena"):
                if default_name in self.npcs:
                    self.get_or_create_full_agent(default_name)
                if len(self.active_agents) >= 5:
                    break

        proposer = self.get_or_create_full_agent(proposer_name) if proposer_name else next(iter(self.active_agents.values()), None)
        if not proposer:
            return {"success": False, "error": "No hay agentes disponibles para convocar la asamblea."}

        motion = self.governance.propose_contextual_motion(
            proposer_agent=proposer,
            world_server=self,
            city_market=mkt,
            current_tick=self.chronos.tick,
            forced_type=forced_type,
            target_entity=target_entity,
        )
        if not motion:
            return {"success": False, "error": "No se pudo formular moción legislativa."}

        voters = list(self.active_agents.values())
        res = self.governance.conduct_assembly_vote(
            motion=motion,
            voter_agents=voters,
            world_server=self,
            city_market=mkt,
            current_tick=self.chronos.tick,
        )
        return {"success": True, **res}

    def execute_npc_agency_tool(self, npc_name: str, tool_name: str,
                                params: Optional[Dict[str, Any]] = None,
                                city_market: Optional[Any] = None) -> Dict[str, Any]:
        """Ejecuta una herramienta formal de agencia (NPCAgencyToolbox) en nombre de un NPC."""
        agent = self.get_or_create_full_agent(npc_name)
        if not agent:
            return {"success": False, "error": f"NPC '{npc_name}' no encontrado."}
        return self.agency_toolbox.execute_action_tool(
            tool_name=tool_name,
            agent=agent,
            params=params or {},
            world_server=self,
            city_market=city_market or self.city_market,
            governance=self.governance,
            current_tick=self.chronos.tick,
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
