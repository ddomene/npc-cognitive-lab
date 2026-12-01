"""
Módulo de Simulación Autónoma Multi-Agente con Utility GOAP + CogLOD Tier 1–3 (core/autonomous_simulation.py).
Orquesta los 205 NPCs de Aethelgard:
1. Asigna dinámicamente Tiers CogLOD (Tier 1: foco activo en el bioma del jugador,
   Tier 2: biomas adyacentes, Tier 3: fondo estadístico O(1) en biomas lejanos).
2. Toma decisiones de desplazamiento vía UtilityGOAPPlanner (homeostasis, clima, plata,
   atractores narrativos y plan HTN) respetando cortes meteorológicos inter-bioma.
3. Genera conversaciones espontáneas NPC-NPC grounded en memoria bi-temporal, rumores reales
   y difusión social (SocialKnowledgeDiffusionEngine), sin plantillas rígidas repetitivas.
4. Ejecuta consolidación sináptica nocturna/diurna (SleepTimeDreamingEngine) y economía gremial.
"""
from typing import Dict, List, Any, Optional, Tuple
import random

from core.autonomy_engine import UtilityGOAPPlanner
from core.cog_lod import CognitiveLODManager
from core.narrative_attractors import NarrativeFieldManager
from core.spatial_topology import SpatialTopologyNetwork
from memory.social_diffusion import SocialKnowledgeDiffusionEngine


class AutonomousSimulationEngine:
    """Motor multi-agente con Utility/GOAP + Cognitive LOD para los 205 habitantes de Aethelgard."""

    LEISURE_SPOTS = {
        "valle": "taberna_el_roble",
        "costa": "plaza_mercaderes",
        "cantera": "barracones_mineros",
        "desierto": "oasis_caravasar",
        "lago": "lago_muelle",
        "granja": "granja_campos",
        "bosque": "santuario_arbol_antiguo",
        "montana": "refugio_frostborn",
        "pantano": "cenaga_muelle_turba",
        "volcan": "gran_fundicion_volcan",
        "subterraneo": "bosque_esporas_luminosas",
        "isla": "torre_faro_coral",
        "fiordos": "puerto_fiordos",
        "tundra": "campamento_taiga",
        "monolitos": "santuario_monolitos",
        "estepa": "campamento_nomada_yurtas",
        "canon": "poblado_meseta_roja",
        "ceniza": "fortaleza_basalto_ceniza",
        "delta": "aldea_palafitos_delta",
        "selva": "campamento_arqueologia_selva",
    }

    SPONTANEOUS_TOPICS = [
        {"domain": "comercio", "desc": "el precio del trigo y los aranceles de Bahiagris", "keywords": ["trigo", "plata", "flete", "mercado"]},
        {"domain": "oficio", "desc": "el estado de las herramientas y materias primas del gremio", "keywords": ["herramientas", "madera", "hierro", "calidad"]},
        {"domain": "clima", "desc": "los frentes meteorológicos y los pasos entre biomas", "keywords": ["viento", "lluvia", "nieve", "temporal"]},
        {"domain": "vecindad", "desc": "los hallazgos en la cantera de Peña Gris y el orden en la comarca", "keywords": ["rumores", "cantera", "guardia", "vecinos"]},
        {"domain": "solidaridad", "desc": "el acopio comunal de víveres y leña para los meses fríos", "keywords": ["leña", "acopio", "comunidad", "apoyo"]},
    ]

    def __init__(self, world_server):
        self.world_server = world_server
        self.is_running = False
        self.tick_delay_sec = 1.0
        self.autonomous_events_log: List[Dict[str, Any]] = []
        self.last_interactions: Dict[Tuple[str, str], int] = {}
        self._last_sleep_day: Dict[str, int] = {}
        self._step_counter = 0

        # Motores de Fase 2 integrados en la simulación poblacional
        self.lod_manager = CognitiveLODManager()
        self.narrative_fields = NarrativeFieldManager()
        self.player_focus_location: str = "plaza_valle"
        self.last_decisions: Dict[str, Dict[str, Any]] = {}

    def set_player_focus_location(self, location_id: str):
        if location_id in self.world_server.locations:
            self.player_focus_location = location_id
            self._refresh_cog_lod_tiers()

    def get_autonomy_telemetry(self) -> Dict[str, Any]:
        """Devuelve distribución CogLOD actual y decisiones GOAP recientes de la población."""
        if len(self.lod_manager.agent_tiers) < len(self.world_server.npcs):
            self._refresh_cog_lod_tiers()
        tier_counts = {1: 0, 2: 0, 3: 0}
        for name in self.world_server.npcs:
            t = self.lod_manager.get_tier(name)
            tier_counts[t] = tier_counts.get(t, 0) + 1

        goal_counts: Dict[str, int] = {}
        for dec in self.last_decisions.values():
            g = dec.get("selected_goal", "UNKNOWN")
            goal_counts[g] = goal_counts.get(g, 0) + 1

        return {
            "player_focus_location": self.player_focus_location,
            "total_npcs": len(self.world_server.npcs),
            "instantiated_agents": len(self.world_server.active_agents),
            "cog_lod_tiers": {
                "tier_1_active_focus": tier_counts[1],
                "tier_2_adjacent_biomes": tier_counts[2],
                "tier_3_statistical_background": tier_counts[3],
            },
            "goal_distribution": goal_counts,
            "sample_decisions": list(self.last_decisions.values())[:15],
        }

    def _refresh_cog_lod_tiers(self):
        """Asigna Tiers CogLOD a los 205 NPCs según distancia topológica al foco del jugador."""
        p_loc = self.world_server.locations.get(self.player_focus_location)
        p_biome = p_loc.region if p_loc else "valle"

        for name, npc in self.world_server.npcs.items():
            cur_loc_id = npc.get("current_location", "plaza_valle")
            cur_loc = self.world_server.locations.get(cur_loc_id)
            npc_biome = cur_loc.region if cur_loc else "valle"
            dist = UtilityGOAPPlanner.compute_cog_lod_distance(cur_loc_id, npc_biome, self.player_focus_location, p_biome)
            self.lod_manager.update_agent_distance(name, dist)

    def _determine_target_location(self, npc: Dict[str, Any], hour: int, weather_id: str) -> str:
        """Determina el destino óptimo usando UtilityGOAPPlanner (compatible con inicialización)."""
        work_id = npc.get("workplace_id", "plaza_valle")
        work_loc = self.world_server.locations.get(work_id)
        region = work_loc.region if work_loc else "valle"
        b_node = SpatialTopologyNetwork.BIOMES.get(region)
        refuge_id = b_node.refuge_location_id if b_node else npc.get("residence_id", "plaza_valle")
        leisure_id = self.LEISURE_SPOTS.get(region, npc.get("residence_id", "plaza_valle"))

        agent_obj = self.world_server.active_agents.get(npc.get("name"))
        biome_weather = self.world_server.chronos.biome_weathers.get(region, weather_id)

        decision = UtilityGOAPPlanner.choose_action(
            npc_dict=npc,
            hour=hour,
            biome_weather_id=biome_weather,
            leisure_spot_id=leisure_id,
            refuge_spot_id=refuge_id,
            valid_location_ids=set(self.world_server.locations.keys()),
            agent_obj=agent_obj,
            narrative_fields=self.narrative_fields if agent_obj is not None else None,
        )
        self.last_decisions[npc["name"]] = {
            "npc": npc["name"],
            "selected_goal": decision.selected_goal,
            "target_location_id": decision.target_location_id,
            "utility_score": decision.utility_score,
            "rationale": decision.rationale,
        }
        return decision.target_location_id

    def step(self, steps: int = 1) -> Dict[str, Any]:
        """
        Ejecuta N pasos de simulación autónoma gobernada por Utility GOAP + CogLOD:
        1. Avanza reloj circadiano y microclimas.
        2. Recalcula Tiers CogLOD para los 205 NPCs.
        3. Evalúa decisiones de movimiento GOAP (Tier 1/2 en cada tick, Tier 3 cada 4 ticks).
        4. Simula charlas espontáneas grounded en memoria/difusión social.
        5. Procesa homeostasis, economía de fondo Tier 3 y consolidación en sueño.
        """
        new_events = []

        for _ in range(steps):
            self._step_counter += 1
            self.world_server.chronos.advance_time(1)
            cur_tick = self.world_server.chronos.tick
            hour = self.world_server.chronos.hour
            minute = self.world_server.chronos.minute
            time_str = self.world_server.chronos.formatted_time

            self._refresh_cog_lod_tiers()
            move_events = self._evaluate_and_move_npcs(cur_tick, hour, minute, time_str)
            new_events.extend(move_events)

            chat_events = self._simulate_spontaneous_interactions(cur_tick, time_str)
            new_events.extend(chat_events)

            self._process_homeostasis_and_rest(cur_tick, hour)

        self.autonomous_events_log.extend(new_events)
        if len(self.autonomous_events_log) > 150:
            self.autonomous_events_log = self.autonomous_events_log[-150:]

        return {
            "ticks_advanced": steps,
            "current_tick": self.world_server.chronos.tick,
            "time_str": self.world_server.chronos.formatted_time,
            "environment": self.world_server.chronos.get_atmospheric_state(),
            "new_events_count": len(new_events),
            "recent_events": new_events[-10:] if new_events else [],
            "autonomy_summary": self.get_autonomy_telemetry()["cog_lod_tiers"],
        }

    def _evaluate_and_move_npcs(self, cur_tick: int, hour: int, minute: int, time_str: str) -> List[Dict[str, Any]]:
        events = []
        weather_id = self.world_server.chronos.current_weather_id

        for name, npc in self.world_server.npcs.items():
            tier = self.lod_manager.get_tier(name)
            # CogLOD: Tier 3 actualiza desplazamientos solo cada 4 ticks (ahorro computacional O(1))
            if tier == 3 and (cur_tick % 4 != 0):
                continue

            cur_loc_id = npc.get("current_location")
            target_loc_id = self._determine_target_location(npc, hour, weather_id)
            dec = self.last_decisions.get(name, {})
            goal_tag = dec.get("selected_goal", "ROUTINE")

            if cur_loc_id != target_loc_id:
                is_urgent = goal_tag in ("SEEK_SHELTER", "REST_AT_HOME") and (23 <= hour or hour < 6 or goal_tag == "SEEK_SHELTER")
                prob = 1.0 if is_urgent else (0.65 if tier == 1 else 0.40)
                if random.random() < prob:
                    old_loc = self.world_server.locations.get(cur_loc_id)
                    new_loc = self.world_server.locations.get(target_loc_id)
                    if not old_loc or not new_loc:
                        continue

                    route_eval = SpatialTopologyNetwork.find_travel_route(
                        old_loc.region, new_loc.region, self.world_server.chronos.biome_weathers
                    )
                    if not route_eval.get("can_travel", True):
                        refuge_id = route_eval.get("recommended_refuge_id")
                        refuge_loc = self.world_server.locations.get(refuge_id)
                        if refuge_loc and cur_loc_id != refuge_id:
                            if name in old_loc.occupants:
                                old_loc.occupants.remove(name)
                            if name not in refuge_loc.occupants:
                                refuge_loc.occupants.append(name)
                            npc["current_location"] = refuge_id
                            events.append({
                                "type": "weather_block",
                                "tick": cur_tick,
                                "time_str": time_str,
                                "icon": "⛔",
                                "actor": name,
                                "role": npc.get("role", "Habitante"),
                                "goal": "SEEK_SHELTER",
                                "from_loc": old_loc.name,
                                "to_loc": refuge_loc.name,
                                "message": f"⛔ [{time_str}] {name} ({npc.get('role')}) no pudo cruzar hacia '{new_loc.name}' por temporal ({route_eval.get('blocked_reason')}). Se refugia en '{refuge_loc.name}'."
                            })
                        continue

                    if name in old_loc.occupants:
                        old_loc.occupants.remove(name)
                    if name not in new_loc.occupants:
                        new_loc.occupants.append(name)
                    npc["current_location"] = target_loc_id

                    goal_meta = {
                        "REST_AT_HOME": ("🏠", "regresó a su hogar a descansar"),
                        "WORK_CRAFT": ("🔨", f"acudió a trabajar en '{new_loc.name}'"),
                        "SOCIALIZE_LEISURE": ("🍻", f"acudió a '{new_loc.name}' para socializar"),
                        "SEEK_SHELTER": ("⛈️", f"buscó refugio en '{new_loc.name}' ante el temporal"),
                        "INVESTIGATE_ATTRACTOR": ("🧭", f"se desplazó a '{new_loc.name}' atraído por los sucesos locales"),
                        "EXECUTE_HTN_STEP": ("🎯", f"avanzó su plan propio dirigiéndose a '{new_loc.name}'"),
                    }
                    act_icon, action_desc = goal_meta.get(goal_tag, ("🚶", f"se desplazó a '{new_loc.name}'"))

                    events.append({
                        "type": "movement",
                        "tick": cur_tick,
                        "time_str": time_str,
                        "icon": act_icon,
                        "actor": name,
                        "role": npc.get("role", "Habitante"),
                        "goal": goal_tag,
                        "tier": tier,
                        "rationale": dec.get("rationale", ""),
                        "from_loc": old_loc.name,
                        "to_loc": new_loc.name,
                        "message": f"{act_icon} [{time_str} | {goal_tag}] {name} ({npc.get('role')}) {action_desc}."
                    })

        return events

    def _simulate_spontaneous_interactions(self, cur_tick: int, time_str: str) -> List[Dict[str, Any]]:
        """Genera diálogos autónomos grounded en memoria real, clima local y difusión social."""
        events = []
        candidate_rooms = [loc for loc in self.world_server.locations.values() if len(loc.occupants) >= 2]
        if not candidate_rooms:
            return events

        # Priorizar salas del foco del jugador (Tier 1) + 1–2 salas aleatorias
        focus_rooms = [l for l in candidate_rooms if l.id == self.player_focus_location]
        other_rooms = [l for l in candidate_rooms if l.id != self.player_focus_location]
        selected_rooms = focus_rooms + random.sample(other_rooms, min(len(other_rooms), random.randint(1, 2)))

        for loc in selected_rooms:
            occupants = list(loc.occupants)
            if len(occupants) < 2:
                continue

            p_a_name, p_b_name = random.sample(occupants, 2)
            pair_key = tuple(sorted([p_a_name, p_b_name]))
            if cur_tick - self.last_interactions.get(pair_key, -999) < 8:
                continue
            self.last_interactions[pair_key] = cur_tick

            npc_a = self.world_server.npcs.get(p_a_name)
            npc_b = self.world_server.npcs.get(p_b_name)
            if not npc_a or not npc_b:
                continue

            ag_a = self.world_server.active_agents.get(p_a_name)
            ag_b = self.world_server.active_agents.get(p_b_name)

            # Si ambos están instanciados, intentar difusión social real de hechos o habilidades
            diffused_summary = None
            if ag_a and ag_b:
                diff_evs = SocialKnowledgeDiffusionEngine.diffuse_knowledge_in_location(
                    location_id=loc.id, present_agents=[ag_a, ag_b], current_tick=cur_tick, diffusion_probability=0.55
                )
                if diff_evs:
                    diffused_summary = diff_evs[0]

            role_a = npc_a.get("role", "Vecino")
            role_b = npc_b.get("role", "Vecina")
            w_obj = self.world_server.chronos.get_weather_for_biome(loc.region)

            if diffused_summary:
                topic_desc = f"transmisión de {diffused_summary.knowledge_type.lower()}: {diffused_summary.content}"
                stage_a = "(se inclina con atención compartiendo conocimiento contrastado)"
                speech_a = f"{diffused_summary.receiver_npc}, escucha esto que conviene tener presente: {diffused_summary.content}."
                stage_b = f"(asiente tomando buena nota desde su experiencia como {role_b})"
                speech_b = f"Agradezco el aviso, {diffused_summary.sender_npc}; lo tendré muy en cuenta en mis decisiones."
            else:
                # Si ag_a tiene un hecho bi-temporal reciente, conversar sobre ese hecho real
                shared_fact = None
                if ag_a and getattr(ag_a.memory, "cortex", None):
                    facts = ag_a.memory.cortex.bi_temporal.query_current_facts()
                    if facts:
                        shared_fact = facts[0]

                if shared_fact:
                    topic_desc = f"{shared_fact.subject} ({shared_fact.predicate})"
                    stage_a = "(comenta en voz mesurada un dato que recuerda con claridad)"
                    speech_a = f"Oye, {p_b_name}, ten presente que {shared_fact.subject} {shared_fact.predicate} {shared_fact.object_value}."
                    stage_b = f"(pondera el dato con el criterio de {role_b})"
                    speech_b = f"Buen apunte, {p_a_name}; con el tiempo que corre ({w_obj.name.lower()}) conviene no improvisar."
                else:
                    topic_obj = random.choice(self.SPONTANEOUS_TOPICS)
                    topic_desc = topic_obj["desc"]
                    stage_a = f"(intercambia impresiones sobre {topic_obj['keywords'][0]} mientras observa el entorno)"
                    speech_a = f"¿Cómo ves hoy {topic_desc}, {p_b_name}? Con {w_obj.name.lower()} hay que medir bien la jornada."
                    stage_b = f"(responde con franqueza desde su labor de {role_b})"
                    speech_b = f"Haciendo lo posible en {loc.name}, {p_a_name}; lo importante es sostener el oficio y ayudarnos."

            self._consolidate_npc_memory(npc_a, npc_b, loc.name, cur_tick, topic_desc)

            events.append({
                "type": "conversation",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "💬",
                "actor": p_a_name,
                "interlocutor": p_b_name,
                "location": loc.name,
                "topic": topic_desc,
                "knowledge_diffused": bool(diffused_summary),
                "dialogue": [
                    {"speaker": p_a_name, "stage": stage_a, "text": speech_a},
                    {"speaker": p_b_name, "stage": stage_b, "text": speech_b},
                ],
                "message": f"💬 [{time_str} | {loc.name}]: {p_a_name} ({role_a}) y {p_b_name} ({role_b}) conversaron sobre {topic_desc}."
            })

        return events

    def _consolidate_npc_memory(self, npc_a: Dict[str, Any], npc_b: Dict[str, Any], loc_name: str, tick: int, topic: str):
        """Registra la interacción espontánea en el Córtex real de los agentes instanciados."""
        active_agents = getattr(self.world_server, "active_agents", {})
        name_a = npc_a["name"]
        name_b = npc_b["name"]

        for self_name, other_name in ((name_a, name_b), (name_b, name_a)):
            agent = active_agents.get(self_name)
            if agent and getattr(agent.memory, "cortex", None):
                agent.memory.cortex.record_event(
                    event_text=f"Conversación vecinal con {other_name} en {loc_name} sobre {topic}.",
                    tick=tick,
                    importance=0.48,
                    valence=0.15,
                    entities=[self_name, other_name, loc_name],
                    provenance="social_transmission",
                    source_agent=other_name,
                )
                agent.drives.satisfy_social(0.15)

    def _process_homeostasis_and_rest(self, cur_tick: int, hour: int):
        """Procesa homeostasis, progresión económica CogLOD Tier 3 y sueño sináptico."""
        diurnal_sleep = (hour >= 23 or hour <= 5)
        nocturnal_sleep = (6 <= hour < 14)
        current_day = self.world_server.chronos.total_days
        active_agents = getattr(self.world_server, "active_agents", {})

        for name, npc in self.world_server.npcs.items():
            loc = npc.get("current_location")
            home = npc.get("residence_id")
            shift = npc.get("shift_type", "diurnal")
            tier = self.lod_manager.get_tier(name)
            is_resting_at_home = (loc == home) and (
                (shift == "diurnal" and diurnal_sleep) or (shift == "nocturnal" and nocturnal_sleep)
            )

            agent = active_agents.get(name)
            if agent:
                if tier == 3:
                    self.lod_manager.simulate_background_tick(agent, elapsed_ticks=1)
                else:
                    agent.tick_time(1, current_tick=cur_tick)

            if is_resting_at_home:
                pad = npc.get("pad", {})
                pad["arousal"] = round(max(0.15, pad.get("arousal", 0.4) - 0.05), 2)
                pad["pleasure"] = round(min(0.85, pad.get("pleasure", 0.3) + 0.02), 2)

                if agent and self._last_sleep_day.get(name) != current_day:
                    agent.sleep_cycle(current_tick=cur_tick, llm_client=getattr(self.world_server, "llm_client", None))
                    self._last_sleep_day[name] = current_day
                    npc["pad"] = {
                        "pleasure": round(agent.sheet.emotions.current_pad.pleasure, 2),
                        "arousal": round(agent.sheet.emotions.current_pad.arousal, 2),
                        "dominance": round(agent.sheet.emotions.current_pad.dominance, 2),
                    }
