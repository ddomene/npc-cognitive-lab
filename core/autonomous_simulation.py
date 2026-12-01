from core.spatial_topology import SpatialTopologyNetwork
"""
Módulo de Simulación Autónoma y Rutinas Circadianas (core/autonomous_simulation.py).
Permite que los 200 NPCs de Aethelgard:
1. Se desplacen de forma 100% autónoma entre salas según la hora, estación, clima y oficio.
2. Vuelvan a sus hogares para descansar y ejecutar la consolidación sináptica de memoria nocturna.
3. Se encuentren en tabernas, plazas, talleres y templos, iniciando conversaciones espontáneas NPC-NPC.
4. Generen nuevos recuerdos vivenciales (grafo episódico) y actualicen su Teoría de la Mente (ToM).
5. Mantengan un registro cronológico de eventos autónomos accesible en tiempo real por la interfaz web.
"""
from typing import Dict, List, Any, Optional, Tuple
import random
import time
import math

class AutonomousSimulationEngine:
    """
    Motor de simulación multi-agente que orquesta el libre albedrío,
    desplazamientos y diálogos espontáneos entre los 200 habitantes.
    """

    # Tópicos temáticos para intercambios espontáneos entre NPCs
    SPONTANEOUS_TOPICS = [
        {"domain": "comercio", "desc": "el precio del trigo y los aranceles de aduanas", "keywords": ["trigo", "monedas", "flete", "mercado"]},
        {"domain": "oficio", "desc": "el estado de las herramientas y materias primas", "keywords": ["herramientas", "madera", "hierro", "calidad"]},
        {"domain": "clima", "desc": "las nubes que bajan de las cumbres y el pronóstico del tiempo", "keywords": ["viento", "lluvia", "nieve", "solsticio"]},
        {"domain": "vecindad", "desc": "los rumores sobre la puerta sellada de la cantera y la salud del pueblo", "keywords": ["rumores", "cantera", "salud", "vecinos"]},
        {"domain": "solidaridad", "desc": "organizar el acopio de víveres y leña para los meses fríos", "keywords": ["leña", "acopio", "comunidad", "apoyo"]}
    ]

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
        "selva": "campamento_arqueologia_selva"
    }

    def __init__(self, world_server):
        self.world_server = world_server
        self.is_running = False
        self.tick_delay_sec = 1.0  # Velocidad de simulación en segundo plano
        self.autonomous_events_log: List[Dict[str, Any]] = []
        self.last_interactions: Dict[Tuple[str, str], int] = {}  # (npc_a, npc_b) -> tick de última charla
        self._last_sleep_day: Dict[str, int] = {}  # npc_name -> último día con consolidación de sueño
        self._step_counter = 0

    def step(self, steps: int = 1) -> Dict[str, Any]:
        """
        Ejecuta N pasos de simulación autónoma:
        1. Avanza el reloj circadiano y el clima.
        2. Actualiza rutinas de movimiento de los 200 NPCs.
        3. Simula diálogos espontáneos en salas con 2+ NPCs.
        4. Ejecuta homeostasis y descanso en hogares.
        """
        new_events = []

        for _ in range(steps):
            self._step_counter += 1
            # 1. Avanzar tiempo circadiano
            atmo = self.world_server.chronos.advance_time(1)
            cur_tick = self.world_server.chronos.tick
            hour = self.world_server.chronos.hour
            minute = self.world_server.chronos.minute
            time_str = self.world_server.chronos.formatted_time

            # 2. Movimiento de NPCs según horario
            move_events = self._evaluate_and_move_npcs(cur_tick, hour, minute, time_str)
            new_events.extend(move_events)

            # 3. Interacciones espontáneas NPC-to-NPC
            chat_events = self._simulate_spontaneous_interactions(cur_tick, time_str)
            new_events.extend(chat_events)

            # 4. Homeostasis y sueño nocturno
            self._process_homeostasis_and_rest(cur_tick, hour)

        # Mantener los últimos 150 eventos en el log histórico
        self.autonomous_events_log.extend(new_events)
        if len(self.autonomous_events_log) > 150:
            self.autonomous_events_log = self.autonomous_events_log[-150:]

        return {
            "ticks_advanced": steps,
            "current_tick": self.world_server.chronos.tick,
            "time_str": self.world_server.chronos.formatted_time,
            "environment": self.world_server.chronos.get_atmospheric_state(),
            "new_events_count": len(new_events),
            "recent_events": new_events[-10:] if new_events else []
        }

    def _determine_target_location(self, npc: Dict[str, Any], hour: int, weather_id: str) -> str:
        """Determina a qué sala debe dirigirse el NPC según la hora, bioma y su turno."""
        res_id = npc.get("residence_id", "plaza_valle")
        work_id = npc.get("workplace_id", "plaza_valle")
        shift = npc.get("shift_type", "diurnal")
        
        # Obtener región del lugar de trabajo
        work_loc = self.world_server.locations.get(work_id)
        region = work_loc.region if work_loc else "valle"

        # NPCs Nocturnos (guardias, astrólogos, pescadores nocturnos)
        if shift == "nocturnal":
            if 6 <= hour < 14:
                return res_id  # Dormir en casa
            elif 14 <= hour < 17:
                # Comida / Preparación
                return self.LEISURE_SPOTS.get(region, res_id)
            else:
                return work_id  # Turno nocturno activo

        # NPCs Diurnos (la gran mayoría)
        if 22 <= hour or hour < 6:
            # Noche cerrada: Descanso en su hogar
            return res_id
        elif 6 <= hour < 8:
            # Alba: Levantarse, desayuno en casa o taller
            return work_id if (hour == 7 and npc.get("age", 30) > 40) else res_id
        elif 8 <= hour < 13:
            # Mañana plena: Trabajo en su taller / campo / lonja
            return work_id
        elif 13 <= hour < 15:
            # Mediodía / Comida: Tabernas, comedores o plaza
            if "taberna" in work_id or "posada" in work_id or "comedor" in work_id:
                return work_id
            # 40% probabilidad de ir a comer a la taberna / lugar social de su zona
            if random.random() < 0.40:
                return self.LEISURE_SPOTS.get(region, work_id)
            return work_id
        elif 15 <= hour < 19:
            # Tarde: Segunda jornada laboral / artesanía
            return work_id
        else: # 19 <= hour < 22
            # Ocaso / Velada: Ocio en taberna, plaza, templo o visita
            if random.random() < 0.45:
                return self.LEISURE_SPOTS.get(region, res_id)
            return res_id

    def _evaluate_and_move_npcs(self, cur_tick: int, hour: int, minute: int, time_str: str) -> List[Dict[str, Any]]:
        """Evalúa si los NPCs deben desplazarse a su destino programado."""
        events = []
        weather_id = self.world_server.chronos.current_weather_id

        # Para no mover a todos en el mismo instante, evaluamos con cierta dispersión
        for name, npc in self.world_server.npcs.items():
            cur_loc_id = npc.get("current_location")
            target_loc_id = self._determine_target_location(npc, hour, weather_id)

            if cur_loc_id != target_loc_id:
                # Transición a destino:
                # Si es noche cerrada (23:00 a 06:00) y el destino es el hogar a descansar, prioridad 100% (cierre inmediato)
                is_night_retreat = (23 <= hour or hour < 6) and (target_loc_id == npc.get("residence_id"))
                prob = 1.0 if is_night_retreat else 0.35
                if random.random() < prob:
                    old_loc = self.world_server.locations.get(cur_loc_id)
                    new_loc = self.world_server.locations.get(target_loc_id)
                    if not old_loc or not new_loc:
                        continue

                    cur_biome = old_loc.region
                    target_biome = new_loc.region

                    # EVALUACIÓN DE TRANSITABILIDAD Y BLOQUEO DE RUTAS INTER-BIOMA
                    route_eval = SpatialTopologyNetwork.find_travel_route(
                        cur_biome, target_biome, self.world_server.chronos.biome_weathers
                    )

                    if not route_eval.get("can_travel", True):
                        # Ruta cortada por temporal: confinamiento local y búsqueda de refugio en el bioma actual
                        refuge_id = route_eval.get("recommended_refuge_id")
                        refuge_loc = self.world_server.locations.get(refuge_id)
                        if refuge_loc and cur_loc_id != refuge_id:
                            if name in old_loc.occupants:
                                old_loc.occupants.remove(name)
                            if name not in refuge_loc.occupants:
                                refuge_loc.occupants.append(name)
                            npc["current_location"] = refuge_id

                            ev = {
                                "type": "weather_block",
                                "tick": cur_tick,
                                "time_str": time_str,
                                "icon": "⛔",
                                "actor": name,
                                "role": npc.get("role", "Habitante"),
                                "from_loc": old_loc.name,
                                "to_loc": refuge_loc.name,
                                "message": f"⛔ [{time_str}] {name} ({npc.get('role')}) no pudo viajar hacia '{new_loc.name}' por temporal ({route_eval.get('blocked_reason')}). Se refugia en '{refuge_loc.name}'."
                            }
                            events.append(ev)
                        continue

                    # Ruta despejada o desplazamiento local dentro del mismo bioma
                    if name in old_loc.occupants:
                        old_loc.occupants.remove(name)

                    if name not in new_loc.occupants:
                        new_loc.occupants.append(name)
                    npc["current_location"] = target_loc_id

                    # Determinar motivo narrativo del viaje
                    if target_loc_id == npc.get("residence_id"):
                        action_desc = "regresó a su hogar a descansar"
                        act_icon = "🏠"
                    elif target_loc_id == npc.get("workplace_id"):
                        action_desc = f"acudió a su puesto de trabajo en '{new_loc.name}'"
                        act_icon = "🔨"
                    elif "taberna" in target_loc_id or "comedor" in target_loc_id:
                        action_desc = f"se dirigió a '{new_loc.name}' para almorzar o compartir un trago"
                        act_icon = "🍻"
                    else:
                        action_desc = f"se desplazó a '{new_loc.name}' para atender quehaceres"
                        act_icon = "🚶"

                    ev = {
                        "type": "movement",
                        "tick": cur_tick,
                        "time_str": time_str,
                        "icon": act_icon,
                        "actor": name,
                        "role": npc.get("role", "Habitante"),
                        "from_loc": old_loc.name,
                        "to_loc": new_loc.name,
                        "message": f"{act_icon} [{time_str}] {name} ({npc.get('role')}) {action_desc}."
                    }
                    events.append(ev)

        return events

    def _simulate_spontaneous_interactions(self, cur_tick: int, time_str: str) -> List[Dict[str, Any]]:
        """Genera diálogos autónomos entre dos NPCs presentes en la misma habitación."""
        events = []

        # Recorrer salas con 2 o más ocupantes
        candidate_rooms = [loc for loc in self.world_server.locations.values() if len(loc.occupants) >= 2]
        if not candidate_rooms:
            return events

        # Seleccionar al azar 1 a 3 salas por tick para simular charlas
        selected_rooms = random.sample(candidate_rooms, min(len(candidate_rooms), random.randint(1, 3)))

        for loc in selected_rooms:
            occupants = list(loc.occupants)
            if len(occupants) < 2:
                continue

            # Elegir dos NPCs
            p_a_name, p_b_name = random.sample(occupants, 2)
            pair_key = tuple(sorted([p_a_name, p_b_name]))

            # Evitar que los mismos dos hablen dos veces seguidas en menos de 8 ticks (2 horas)
            last_t = self.last_interactions.get(pair_key, -999)
            if cur_tick - last_t < 8:
                continue

            self.last_interactions[pair_key] = cur_tick

            npc_a = self.world_server.npcs.get(p_a_name)
            npc_b = self.world_server.npcs.get(p_b_name)
            if not npc_a or not npc_b:
                continue

            # Elegir tópico
            topic_obj = random.choice(self.SPONTANEOUS_TOPICS)
            topic_desc = topic_obj["desc"]

            # Generar acotaciones y réplicas coloquiales basadas en sus oficios
            role_a = npc_a.get("role", "Vecino")
            role_b = npc_b.get("role", "Vecina")

            stage_a = f"(asiente con gesto afable mientras intercambia unas palabras sobre {topic_obj['keywords'][0]})"
            speech_a = f"Salud, {p_b_name}. ¿Cómo marchan hoy las cosas con {topic_desc}?"

            stage_b = f"(le responde mirándole a los ojos con la franqueza propia de su oficio de {role_b})"
            speech_b = f"Cada quien atiende lo suyo, {p_a_name}, pero no podemos descuidar la calidad de nuestro trabajo ni la solidaridad comunal."

            # Registrar como recuerdo en los grafos episódicos de ambos NPCs
            self._consolidate_npc_memory(npc_a, npc_b, loc.name, cur_tick, topic_desc)

            ev = {
                "type": "conversation",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "💬",
                "actor": p_a_name,
                "interlocutor": p_b_name,
                "location": loc.name,
                "topic": topic_desc,
                "dialogue": [
                    {"speaker": p_a_name, "stage": stage_a, "text": speech_a},
                    {"speaker": p_b_name, "stage": stage_b, "text": speech_b}
                ],
                "message": f"💬 [{time_str} | {loc.name}]: {p_a_name} ({role_a}) y {p_b_name} ({role_b}) conversaron sobre {topic_desc}."
            }
            events.append(ev)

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
                    importance=0.45,
                    valence=0.15,
                    entities=[self_name, other_name, loc_name],
                    provenance="social_transmission",
                    source_agent=other_name
                )
                agent.drives.satisfy_social(0.15)

    def _process_homeostasis_and_rest(self, cur_tick: int, hour: int):
        """Restaura energía y ejecuta consolidación sináptica nocturna/diurna una vez por ciclo de descanso."""
        diurnal_sleep = (hour >= 23 or hour <= 5)
        nocturnal_sleep = (6 <= hour < 14)
        current_day = self.world_server.chronos.total_days
        active_agents = getattr(self.world_server, "active_agents", {})

        for name, npc in self.world_server.npcs.items():
            loc = npc.get("current_location")
            home = npc.get("residence_id")
            shift = npc.get("shift_type", "diurnal")
            is_resting_at_home = (loc == home) and (
                (shift == "diurnal" and diurnal_sleep) or (shift == "nocturnal" and nocturnal_sleep)
            )

            agent = active_agents.get(name)
            if agent:
                agent.tick_time(1, current_tick=cur_tick)

            if is_resting_at_home:
                pad = npc.get("pad", {})
                pad["arousal"] = round(max(0.15, pad.get("arousal", 0.4) - 0.05), 2)
                pad["pleasure"] = round(min(0.85, pad.get("pleasure", 0.3) + 0.02), 2)

                if agent and self._last_sleep_day.get(name) != current_day:
                    agent.sleep_cycle(current_tick=cur_tick)
                    self._last_sleep_day[name] = current_day
                    npc["pad"] = {
                        "pleasure": round(agent.sheet.emotions.current_pad.pleasure, 2),
                        "arousal": round(agent.sheet.emotions.current_pad.arousal, 2),
                        "dominance": round(agent.sheet.emotions.current_pad.dominance, 2),
                    }
