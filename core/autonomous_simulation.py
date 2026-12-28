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
from typing import Dict, List, Any, Optional, Set, Tuple
import random

from core.autonomy_engine import UtilityGOAPPlanner
from core.cog_lod import CognitiveLODManager
from core.emergent_economy import EmergentEconomyEngine
from core.experiential_learning import ExperientialLearningEngine
from core.narrative_attractors import NarrativeFieldManager
from core.npc_dialogue_engine import EmergentNPCDialogueEngine
from core.spatial_topology import SpatialTopologyNetwork
from core.world_books import WORLD_TREATISES, select_book_for_npc
from core.science_autonomy import ScienceAutonomyDriver
from memory.social_diffusion import SocialKnowledgeDiffusionEngine


class AutonomousSimulationEngine:
    """Motor multi-agente con Utility/GOAP + Cognitive LOD adaptable a cualquier mundo/sociedad."""

    # Derivado dinámicamente del catálogo de biomas por defecto (solo fallback retrocompatible)
    LEISURE_SPOTS: Dict[str, str] = {
        bid: (b.leisure_location_id or b.refuge_location_id)
        for bid, b in SpatialTopologyNetwork.BIOMES.items()
    }

    def __init__(self, world_server):
        self.world_server = world_server
        w_seed = getattr(world_server, "world_seed", None)
        self._rng = random.Random(int(w_seed) * 7919 + 17) if w_seed is not None else random.Random()
        self.is_running = False
        self.tick_delay_sec = 1.0
        self.autonomous_events_log: List[Dict[str, Any]] = []
        self.last_interactions: Dict[Tuple[str, str], int] = {}
        self._last_sleep_day: Dict[str, int] = {}
        self._last_goal_action_tick: Dict[str, int] = {}
        self._last_htn_completed_tick: Dict[str, int] = {}
        self._last_market_buy_tick: Dict[str, int] = {}
        self._last_civic_action_tick: int = -999
        self._last_contract_tick: int = -999
        self._last_social_lifecycle_tick: int = -999
        s0 = self.world_server.chronos.season
        self._last_season: str = s0.get("name", str(s0)) if isinstance(s0, dict) else str(s0)
        self._step_counter = 0

        # Motores de Fase 2–4 y v2 integrados en la simulación poblacional
        self.lod_manager = CognitiveLODManager()
        self.narrative_fields = NarrativeFieldManager(world_server=world_server)
        self.science_driver = ScienceAutonomyDriver(regime="scientific_autonomous", pulse_interval_ticks=96)
        self.player_focus_location: str = (
            "plaza_valle"
            if getattr(getattr(world_server, "scenario", None), "use_default_aethelgard_catalog", True)
            else next(iter(getattr(world_server, "locations", {}).keys()), "plaza_valle")
        )
        self.last_decisions: Dict[str, Dict[str, Any]] = {}
        self._valid_location_ids: Set[str] = set()
        self._valid_locations_len: int = -1
        self._unhydrated_decision_cache: Dict[str, Tuple[Tuple[Any, ...], Dict[str, Any]]] = {}

    def _get_valid_location_ids(self) -> Set[str]:
        """Devuelve el conjunto cacheado de IDs de salas válidas (solo se reconstruye si cambia el mapa)."""
        locs = self.world_server.locations
        cur_len = len(locs)
        if cur_len != self._valid_locations_len:
            self._valid_location_ids = set(locs.keys())
            self._valid_locations_len = cur_len
        return self._valid_location_ids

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
        """Asigna Tiers CogLOD a todos los NPCs según distancia topológica al foco del jugador."""
        locs = self.world_server.locations
        topo = getattr(self.world_server, "topology", SpatialTopologyNetwork)
        hub = getattr(topo, "hub_biome_id", "valle")
        focus_loc_id = self.player_focus_location
        if focus_loc_id not in locs and locs:
            focus_loc_id = next(iter(locs.keys()))
            self.player_focus_location = focus_loc_id
        p_loc = locs.get(focus_loc_id)
        p_biome = p_loc.region if p_loc else hub
        adjacent_biomes = topo.get_adjacent_biomes(p_biome)
        update_dist = self.lod_manager.update_agent_distance

        for name, npc in self.world_server.npcs.items():
            cur_loc_id = npc.get("current_location", focus_loc_id)
            if cur_loc_id == focus_loc_id:
                dist = 5.0
            else:
                cur_loc = locs.get(cur_loc_id)
                npc_biome = cur_loc.region if cur_loc else hub
                if npc_biome == p_biome:
                    dist = 22.0
                elif npc_biome in adjacent_biomes:
                    dist = 65.0
                else:
                    dist = 180.0
            update_dist(name, dist)

    def _determine_target_location(self, npc: Dict[str, Any], hour: int, weather_id: str) -> str:
        """Determina el destino óptimo usando UtilityGOAPPlanner (compatible con inicialización)."""
        npc_name = npc["name"]
        default_loc = next(iter(self.world_server.locations.keys()), "plaza_valle")
        work_id = npc.get("workplace_id", default_loc)
        res_id = npc.get("residence_id", default_loc)
        topo = getattr(self.world_server, "topology", SpatialTopologyNetwork)
        hub = getattr(topo, "hub_biome_id", "valle")
        work_loc = self.world_server.locations.get(work_id) or self.world_server.locations.get(res_id)
        region = work_loc.region if work_loc else hub
        b_node = getattr(topo, "biomes", SpatialTopologyNetwork.BIOMES).get(region)
        if b_node is not None:
            refuge_id = b_node.refuge_location_id or res_id
            leisure_id = b_node.leisure_location_id or refuge_id
        else:
            refuge_id = res_id
            leisure_id = self.LEISURE_SPOTS.get(region, res_id)

        agent_obj = self.world_server.active_agents.get(npc_name)
        biome_weather = self.world_server.chronos.biome_weathers.get(region, weather_id)
        valid_locs = self._get_valid_location_ids()

        # Memoización sin pérdida para NPCs no hidratados: agrupa horas con idéntico régimen circadiano
        cache_key: Optional[Tuple[Any, ...]] = None
        if agent_obj is None:
            pad = npc.get("pad") or {}
            shift = npc.get("shift_type", "diurnal")
            if shift == "nocturnal":
                sched_regime = (
                    6 <= hour < 14,
                    hour >= 17 or hour < 6,
                    14 <= hour < 17,
                    15 <= hour < 18,
                    (13 <= hour < 15 or 19 <= hour < 22),
                    (12 <= hour <= 14 or 19 <= hour <= 21),
                    17 <= hour <= 20,
                )
            else:
                sched_regime = (
                    hour >= 22 or hour < 6,
                    (7 <= hour < 13) or (15 <= hour < 18),
                    (13 <= hour < 15) or (19 <= hour < 22),
                    17 <= hour < 20,
                    (12 <= hour <= 14 or 19 <= hour <= 21),
                    17 <= hour <= 20,
                )
            cur_loc = npc.get("current_location", res_id)
            cur_day_bucket = int(self.world_server.chronos.total_days) % 7
            is_night_venue = (hour >= 18 or hour < 4)
            cache_key = (
                sched_regime,
                biome_weather,
                len(valid_locs),
                res_id,
                work_id,
                shift,
                pad.get("pleasure", 0.2) < 0.10,
                pad.get("arousal", 0.3) < 0.25,
                is_night_venue,
                cur_day_bucket,
                cur_loc if biome_weather in ("tormenta", "nieve", "viento_fuerte") else "",
            )
            cached = self._unhydrated_decision_cache.get(npc_name)
            if cached is not None and cached[0] == cache_key:
                dec_dict = cached[1]
                self.last_decisions[npc_name] = dec_dict
                return dec_dict["target_location_id"]

        # AutoCurriculum HTN vivo con cooldown longitudinal (5 días = 480 ticks tras completar un plan)
        # para evitar bucles infinitos de regeneración del mismo plan cada día.
        if agent_obj is not None and getattr(agent_obj.sheet, "planner", None):
            cur_plan = agent_obj.sheet.planner.active_plan
            cur_t = self.world_server.chronos.tick
            last_htn_t = self._last_htn_completed_tick.get(agent_obj.name, -9999)
            can_spawn_htn = (cur_plan is None) or (
                cur_plan.status != "active" and (cur_t - last_htn_t) >= 480
            )
            if can_spawn_htn and (
                agent_obj.autonomy_unlocked or getattr(agent_obj.drives, "self_actualization", 0.0) >= 0.68
            ):
                longing = getattr(agent_obj.sheet.psyche, "existential_longing", "")
                agent_obj.sheet.planner.generate_plan_from_existential_dream(
                    dream=longing,
                    role=agent_obj.role,
                    unlocked_autonomy=agent_obj.autonomy_unlocked,
                    workplace_id=work_id,
                    leisure_spot_id=leisure_id,
                )

        decision = UtilityGOAPPlanner.choose_action(
            npc_dict=npc,
            hour=hour,
            biome_weather_id=biome_weather,
            leisure_spot_id=leisure_id,
            refuge_spot_id=refuge_id,
            valid_location_ids=valid_locs,
            agent_obj=agent_obj,
            narrative_fields=self.narrative_fields if agent_obj is not None else None,
            locations_map=self.world_server.locations,
            current_day=self.world_server.chronos.total_days,
        )
        dec_dict = {
            "npc": npc_name,
            "selected_goal": decision.selected_goal,
            "target_location_id": decision.target_location_id,
            "utility_score": decision.utility_score,
            "rationale": decision.rationale,
            "metadata": decision.metadata,
        }
        self.last_decisions[npc_name] = dec_dict
        if cache_key is not None:
            self._unhydrated_decision_cache[npc_name] = (cache_key, dec_dict)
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

            # Fase 6: Gobernanza emergente, expiración de atractores dinámicos y agencia socio-económica
            self.narrative_fields.prune_expired_attractors(cur_tick)
            if hasattr(self.world_server, "governance"):
                self.world_server.governance.tick_policies(cur_tick)
            civic_events = self._process_civic_and_economic_agency(cur_tick, time_str)
            new_events.extend(civic_events)

            # Fase 7: Ciclo demográfico (nacimientos, crecimiento, envejecimiento), secretos y ritos
            social_events = self._process_social_and_family_lifecycle(cur_tick, time_str)
            new_events.extend(social_events)

            # Fase 8: Salud/Boticaria y Orden/Guardia Comarcal
            if hasattr(self.world_server, "health_justice"):
                hj_events = self.world_server.health_justice.tick_health_and_justice(self.world_server, cur_tick, time_str)
                new_events.extend(hj_events)

            # Fase v2: Ciencia autónoma, estudio de cuadernos heredados e invención en bucle vivo
            if cur_tick >= self.science_driver.pulse_interval_ticks:
                sci_events = self.science_driver.step_autonomous_science(self.world_server, cur_tick, time_str)
                new_events.extend(sci_events)

        self.autonomous_events_log.extend(new_events)
        if len(self.autonomous_events_log) > 150:
            self.autonomous_events_log = self.autonomous_events_log[-150:]
        if len(self.last_interactions) > 2000:
            cutoff_t = self.world_server.chronos.tick - 192
            self.last_interactions = {k: v for k, v in self.last_interactions.items() if v >= cutoff_t}

        return {
            "ticks_advanced": steps,
            "current_tick": self.world_server.chronos.tick,
            "time_str": self.world_server.chronos.formatted_time,
            "environment": self.world_server.chronos.get_atmospheric_state(),
            "new_events_count": len(new_events),
            "recent_events": new_events[-10:] if new_events else [],
            "autonomy_summary": self.get_autonomy_telemetry()["cog_lod_tiers"],
        }

    def _execute_goal_consequences(self,
                                   npc: Dict[str, Any],
                                   agent: Any,
                                   dec: Dict[str, Any],
                                   loc: Any,
                                   cur_tick: int,
                                   time_str: str,
                                   just_arrived: bool = False) -> List[Dict[str, Any]]:
        """
        Ejecuta consecuencias reales y registra el diario episódico de la meta elegida por el NPC:
        - STUDY_SELF_DIRECTED: lee autónomamente un tratado no leído en la biblioteca/academia -> nueva habilidad + producto en CityResourceMarket.
        - WORK_CRAFT: practica el oficio, produce lote artesanal si corresponde y destila lecciones ExpeL / Reflexion.
        - PURSUE_HOBBY: practica su afición personal, satisface recreación y registra recuerdo episódico positivo.
        - PURSUE_ASPIRATION: avanza activamente en sus sueños/anhelos, satisface autorrealización y registra diario.
        - SOCIALIZE_LEISURE / SEEK_SHELTER: repone sustento/ánimo y registra la vivencia del día.
        """
        out_events: List[Dict[str, Any]] = []
        cortex = getattr(agent.memory, "cortex", None)
        if not cortex:
            return out_events

        goal = dec.get("selected_goal", "ROUTINE")
        meta = dec.get("metadata") or {}
        last_t = self._last_goal_action_tick.get(agent.name, -999)
        if not just_arrived and goal != "STUDY_SELF_DIRECTED" and (cur_tick - last_t) < 2:
            return out_events

        city_market = getattr(self.world_server, "city_market", None)
        llm_client = getattr(self.world_server, "llm_client", None)
        allow_llm = bool(llm_client and getattr(llm_client, "enable_local_llm", False) and getattr(llm_client, "_server_online", False))
        llm_for_expel = llm_client if allow_llm else None

        if goal == "STUDY_SELF_DIRECTED":
            read_titles = {d.get("title", "") for d in getattr(cortex, "archival_documents", {}).values()}
            book = None
            book_id = meta.get("book_id")
            if book_id:
                for b in WORLD_TREATISES:
                    if b.book_id == book_id and b.title not in read_titles:
                        book = b
                        break
            if book is None:
                dreams_txt = ""
                if hasattr(agent.sheet, "psyche"):
                    dreams_txt = " ".join(getattr(agent.sheet.psyche, "dreams_and_hopes", []) or [])
                book = select_book_for_npc(
                    npc_role=agent.role,
                    hobby=npc.get("hobby", ""),
                    dreams_text=dreams_txt,
                    already_read_titles=read_titles,
                    valid_location_ids=self._get_valid_location_ids(),
                )
            if book is not None and loc.id == book.location_id:
                ing = self.world_server.ingest_treatise_and_update_offer(
                    npc_name=agent.name,
                    book_title=book.title,
                    author=book.author,
                    raw_text=book.raw_text,
                    category=book.category,
                    city_market=city_market,
                    tick_override=cur_tick,
                )
                agent.drives.satisfy_epistemic(0.65)
                agent.sheet.emotions.apply_emotional_event(delta_pleasure=+0.28, delta_arousal=+0.12, delta_dominance=+0.15)
                self._last_goal_action_tick[agent.name] = cur_tick
                added_prods = [p["name"].rstrip(".") for p in ing.get("market_products_added", [])]
                prod_str = f" Nueva oferta en mercado: {', '.join(added_prods)}." if added_prods else ""
                out_events.append({
                    "type": "self_directed_study",
                    "tick": cur_tick,
                    "time_str": time_str,
                    "icon": "📚",
                    "actor": agent.name,
                    "role": agent.role,
                    "location": loc.name,
                    "book_title": book.title,
                    "market_products_added": added_prods,
                    "message": f"📚 [{time_str} | ESTUDIO AUTÓNOMO] {agent.name} leyó por iniciativa propia '{book.title}' en '{loc.name}'.{prod_str}",
                })

        elif goal == "WORK_CRAFT":
            produced = EmergentEconomyEngine.execute_npc_autonomous_production(agent, city_market, current_tick=cur_tick) if city_market else []
            w_obj = self.world_server.chronos.get_weather_for_biome(loc.region)
            severe_weather = w_obj.id in ("tormenta", "nieve", "viento_fuerte")

            # Comprobar escasez real de insumos o insolvencia en CityResourceMarket como contratiempo laboral genuino
            market_shortage_detail = ""
            if city_market is not None and not produced:
                needs = EmergentEconomyEngine.evaluate_npc_resource_needs(agent, city_market)
                for n in needs:
                    comm = city_market.get_commodity(n["commodity_id"])
                    if comm is None:
                        continue
                    needed_cost = comm.current_price * min(2.0, float(n.get("desired_quantity", 1.0)))
                    if comm.total_stock <= 1.5:
                        market_shortage_detail = f"Escasez crítica de {comm.name} en mercado (stock={comm.total_stock:.1f})"
                        break
                    elif n.get("urgency", 0.0) >= 0.85 and agent.sheet.inventory.silver_coins < needed_cost:
                        from core.era_engine import era_terms
                        csym = era_terms(self.world_server)["currency_symbol"]
                        market_shortage_detail = (
                            f"Insolvencia al reponer {comm.name}: cuesta {needed_cost:.1f} {csym} y solo dispone de "
                            f"{agent.sheet.inventory.silver_coins:.1f} {csym}"
                        )
                        break

            tech_bonuses = EmergentEconomyEngine.get_agent_emergent_tech_bonuses(agent)
            weather_mitigated = severe_weather and tech_bonuses.get("weather_shield", 0.0) >= 0.25
            outcome_ok = ((not severe_weather) or weather_mitigated) and (not market_shortage_detail)
            used_skill_id = None
            if produced:
                detail = f"Produjo lote de {', '.join(p['commodity_name'] for p in produced)} en {loc.name} ({w_obj.name})"
                if city_market:
                    p_comm = city_market.get_commodity(produced[0]["commodity_id"])
                    used_skill_id = getattr(p_comm, "source_skill_id", None) if p_comm else None
            elif market_shortage_detail:
                detail = market_shortage_detail
            elif severe_weather and not weather_mitigated:
                detail = f"El temporal ({w_obj.name}) dificultó las entregas y el trabajo en {loc.name}"
            else:
                detail = f"Jornada regular de {agent.role} en {loc.name} con clima {w_obj.name.lower()}"
            exp_res = ExperientialLearningEngine.record_experience(
                agent=agent,
                activity=f"Oficio de {agent.role}",
                outcome_success=outcome_ok,
                context_details=detail,
                current_tick=cur_tick,
                domain="oficio",
                llm_client=llm_for_expel,
                skill_id=used_skill_id,
            )
            if outcome_ok:
                base_wage = 3.2 if produced else 2.0
                wage = round(base_wage * tech_bonuses.get("wage_multiplier", 1.0), 2)
                agent.sheet.inventory.silver_coins = round(agent.sheet.inventory.silver_coins + wage, 2)
                # Sumidero económico real: compra periódica de insumos y adopción de tecnologías emergentes (cada ~48 ticks)
                if city_market is not None and agent.sheet.inventory.silver_coins >= 10.0:
                    last_buy = self._last_market_buy_tick.get(agent.name, -999)
                    if (cur_tick - last_buy) >= 48:
                        self._last_market_buy_tick[agent.name] = cur_tick
                        if agent.sheet.inventory.silver_coins >= 14.0:
                            EmergentEconomyEngine.execute_npc_market_decision(agent, city_market)
                        tech_buy = EmergentEconomyEngine.execute_emergent_tech_adoption(
                            agent, city_market, world_server=self.world_server,
                            cur_tick=cur_tick, severe_weather=severe_weather,
                        )
                        if tech_buy:
                            out_events.append({
                                "type": "emergent_tech_adoption",
                                "tick": cur_tick,
                                "time_str": time_str,
                                "icon": "⚙️",
                                "actor": agent.name,
                                "role": agent.role,
                                "commodity_id": tech_buy["commodity_id"],
                                "commodity_name": tech_buy["commodity_name"],
                                "effect_domain": tech_buy["effect_domain"],
                                "message": (
                                    f"⚙️ [{time_str} | ADOPCIÓN TECNOLÓGICA] {agent.name} adquirió y aplicó "
                                    f"'{tech_buy['commodity_name']}' ({tech_buy['effect_domain']})."
                                ),
                            })
            self._last_goal_action_tick[agent.name] = cur_tick
            if exp_res.get("lesson_extracted"):
                out_events.append({
                    "type": "experiential_lesson",
                    "tick": cur_tick,
                    "time_str": time_str,
                    "icon": "🧠",
                    "actor": agent.name,
                    "role": agent.role,
                    "lesson_type": exp_res["lesson_type"],
                    "lesson": exp_res["lesson_extracted"],
                    "message": f"🧠 [{time_str} | {exp_res['lesson_type'].upper()}] {agent.name} aprendió: \"{exp_res['lesson_extracted']}\"",
                })

        elif goal == "EXECUTE_HTN_STEP":
            planner = getattr(agent.sheet, "planner", None)
            if planner and planner.active_plan and planner.active_plan.status == "active":
                next_act = planner.active_plan.next_action()
                if next_act and next_act.target == loc.id:
                    step_done = planner.complete_current_action()
                    if step_done:
                        if step_done["plan_completed"]:
                            self._last_htn_completed_tick[agent.name] = cur_tick
                        cortex.record_event(
                            event_text=(
                                f"Paso HTN completado (T-{cur_tick}): {step_done['action_description']} en {loc.name} "
                                f"(plan: {step_done['plan_title']})."
                            ),
                            tick=cur_tick,
                            importance=0.74,
                            valence=+0.38,
                            entities=[agent.name, loc.name, "plan_htn"],
                            provenance="direct_experience",
                            metadata={"goal": "EXECUTE_HTN_STEP", "plan_completed": step_done["plan_completed"]},
                            lazy_embed=True,
                        )
                        agent.drives.satisfy_actualization(0.40)
                        agent.sheet.emotions.apply_emotional_event(delta_pleasure=+0.20, delta_arousal=+0.08, delta_dominance=+0.15)
                        self._last_goal_action_tick[agent.name] = cur_tick
                        out_events.append({
                            "type": "htn_step_completed",
                            "tick": cur_tick,
                            "time_str": time_str,
                            "icon": "🎯",
                            "actor": agent.name,
                            "role": agent.role,
                            "location": loc.name,
                            "action": step_done["action_description"],
                            "plan_completed": step_done["plan_completed"],
                            "message": f"🎯 [{time_str} | HTN] {agent.name} completó paso de su plan en '{loc.name}': {step_done['action_description']}.",
                        })

        elif goal == "PURSUE_HOBBY":
            hobby_name = meta.get("hobby") or npc.get("hobby", "su afición personal")
            cortex.record_event(
                event_text=f"Afición personal (T-{cur_tick}): dediqué tiempo a '{hobby_name}' en {loc.name}, recobrando el ánimo.",
                tick=cur_tick,
                importance=0.58,
                valence=+0.45,
                entities=[agent.name, hobby_name, loc.name, "aficion"],
                provenance="direct_experience",
                metadata={"goal": "PURSUE_HOBBY", "hobby": hobby_name},
                lazy_embed=True,
            )
            agent.drives.satisfy_recreation(0.58)
            agent.sheet.emotions.apply_emotional_event(delta_pleasure=+0.22, delta_arousal=+0.05, delta_dominance=+0.08)
            self._last_goal_action_tick[agent.name] = cur_tick
            out_events.append({
                "type": "hobby_activity",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "🎨",
                "actor": agent.name,
                "role": agent.role,
                "hobby": hobby_name,
                "location": loc.name,
                "message": f"🎨 [{time_str} | AFICIÓN] {agent.name} dedicó un rato a '{hobby_name}' en '{loc.name}'.",
            })

        elif goal == "PURSUE_ASPIRATION":
            aspiration = meta.get("aspiration") or (
                agent.sheet.psyche.dreams_and_hopes[0]
                if hasattr(agent.sheet, "psyche") and agent.sheet.psyche.dreams_and_hopes
                else f"superarse en {agent.role}"
            )
            cortex.record_event(
                event_text=f"Propósito personal (T-{cur_tick}): trabajé en '{loc.name}' para acercarme a mi sueño: {aspiration}.",
                tick=cur_tick,
                importance=0.72,
                valence=+0.42,
                entities=[agent.name, loc.name, "aspiracion", "proposito"],
                provenance="direct_experience",
                metadata={"goal": "PURSUE_ASPIRATION", "aspiration": aspiration},
                lazy_embed=True,
            )
            agent.drives.satisfy_actualization(0.55)
            agent.sheet.emotions.apply_emotional_event(delta_pleasure=+0.24, delta_arousal=+0.10, delta_dominance=+0.18)
            self._last_goal_action_tick[agent.name] = cur_tick
            out_events.append({
                "type": "aspiration_progress",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "✨",
                "actor": agent.name,
                "role": agent.role,
                "aspiration": aspiration,
                "location": loc.name,
                "message": f"✨ [{time_str} | ASPIRACIÓN] {agent.name} dio un paso en '{loc.name}' hacia su sueño: {aspiration}.",
            })

        elif goal == "SOCIALIZE_LEISURE":
            agent.drives.satisfy_sustenance(0.45)
            agent.drives.satisfy_social(0.18)
            if agent.sheet.inventory.silver_coins > 6.0:
                agent.sheet.inventory.silver_coins = round(agent.sheet.inventory.silver_coins - 1.0, 2)
            cortex.record_event(
                event_text=f"Descanso y sustento (T-{cur_tick}): compartí un respiro y alimento en {loc.name}.",
                tick=cur_tick,
                importance=0.42,
                valence=+0.20,
                entities=[agent.name, loc.name, "sustento"],
                provenance="direct_experience",
                metadata={"goal": "SOCIALIZE_LEISURE"},
                lazy_embed=True,
            )
            self._last_goal_action_tick[agent.name] = cur_tick

        elif goal == "SEEK_SHELTER":
            cortex.record_event(
                event_text=f"Refugio ante el temporal (T-{cur_tick}): me resguardé en {loc.name} evitando riesgos mayores.",
                tick=cur_tick,
                importance=0.55,
                valence=-0.08,
                entities=[agent.name, loc.name, "refugio"],
                provenance="direct_experience",
                metadata={"goal": "SEEK_SHELTER"},
                lazy_embed=True,
            )
            self._last_goal_action_tick[agent.name] = cur_tick

        elif goal == "RESEARCH_AND_INVENT":
            if (cur_tick - self._last_goal_action_tick.get(agent.name, -999)) >= 48:
                res_evs = self.science_driver.run_agent_autonomous_research(
                    self.world_server, agent.name, loc.id, cur_tick, time_str, charge_resources=True
                )
                agent.drives.curiosity = round(max(0.25, agent.drives.curiosity - 0.18), 3)
                agent.drives.satisfy_actualization(0.45)
                self._last_goal_action_tick[agent.name] = cur_tick
                out_events.extend(res_evs)

        return out_events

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
            agent_obj = self.world_server.active_agents.get(name)

            if cur_loc_id != target_loc_id:
                is_urgent = (
                    (goal_tag in ("SEEK_SHELTER", "REST_AT_HOME") and (23 <= hour or hour < 6 or goal_tag == "SEEK_SHELTER"))
                    or (agent_obj is not None and goal_tag in ("STUDY_SELF_DIRECTED", "PURSUE_HOBBY", "PURSUE_ASPIRATION", "EXECUTE_HTN_STEP") and dec.get("utility_score", 0.0) >= 0.60)
                )
                prob = 1.0 if is_urgent else (0.65 if tier == 1 else 0.40)
                if self._rng.random() < prob:
                    old_loc = self.world_server.locations.get(cur_loc_id)
                    new_loc = self.world_server.locations.get(target_loc_id)
                    if not old_loc or not new_loc:
                        continue

                    resilience = float(self.world_server.era_package.get_travel_profile().get("weather_resilience", 0.0)) if hasattr(self.world_server, "era_package") else 0.0
                    topo = getattr(self.world_server, "topology", SpatialTopologyNetwork)
                    route_eval = topo.find_travel_route(
                        old_loc.region, new_loc.region, self.world_server.chronos.biome_weathers, weather_resilience=resilience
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
                            if agent_obj is not None:
                                ExperientialLearningEngine.record_experience(
                                    agent=agent_obj,
                                    activity=f"Cruce hacia {new_loc.name}",
                                    outcome_success=False,
                                    context_details=f"Paso cortado por temporal ({route_eval.get('blocked_reason')}); refugio en {refuge_loc.name}",
                                    current_tick=cur_tick,
                                    domain="viaje",
                                )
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

                    dec_meta = dec.get("metadata") or {}
                    goal_meta = {
                        "REST_AT_HOME": ("🏠", "regresó a su hogar a descansar"),
                        "WORK_CRAFT": ("🔨", f"acudió a trabajar en '{new_loc.name}'"),
                        "SOCIALIZE_LEISURE": ("🍻", f"acudió a '{new_loc.name}' para socializar"),
                        "SEEK_SHELTER": ("⛈️", f"buscó refugio en '{new_loc.name}' ante el temporal"),
                        "INVESTIGATE_ATTRACTOR": ("🧭", f"se desplazó a '{new_loc.name}' atraído por los sucesos locales"),
                        "EXECUTE_HTN_STEP": ("🎯", f"avanzó su plan propio dirigiéndose a '{new_loc.name}'"),
                        "PURSUE_HOBBY": ("🎨", f"acudió a '{new_loc.name}' para practicar su afición ({dec_meta.get('hobby', npc.get('hobby', 'ocio'))})"),
                        "PURSUE_ASPIRATION": ("✨", f"se encaminó a '{new_loc.name}' persiguiendo su anhelo personal"),
                        "STUDY_SELF_DIRECTED": ("📚", f"acudió a '{new_loc.name}' por iniciativa propia a estudiar '{dec_meta.get('book_title', 'un tratado')}'"),
                        "RESEARCH_AND_INVENT": ("🔬", f"acudió a '{new_loc.name}' para investigar e inventar por iniciativa propia"),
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

                    if agent_obj is not None:
                        cortex = getattr(agent_obj.memory, "cortex", None)
                        if cortex:
                            cortex.record_event(
                                event_text=f"Desplazamiento (T-{cur_tick}): me trasladé desde {old_loc.name} hacia {new_loc.name} ({goal_tag}).",
                                tick=cur_tick,
                                importance=0.40,
                                valence=+0.05,
                                entities=[name, old_loc.name, new_loc.name, goal_tag],
                                provenance="direct_experience",
                                metadata={"goal": goal_tag, "from_loc": old_loc.id, "to_loc": new_loc.id},
                                lazy_embed=True,
                            )
                        events.extend(self._execute_goal_consequences(npc, agent_obj, dec, new_loc, cur_tick, time_str, just_arrived=True))
            elif agent_obj is not None:
                cur_loc_obj = self.world_server.locations.get(cur_loc_id)
                if cur_loc_obj:
                    events.extend(self._execute_goal_consequences(npc, agent_obj, dec, cur_loc_obj, cur_tick, time_str, just_arrived=False))

        return events

    def _simulate_spontaneous_interactions(self, cur_tick: int, time_str: str) -> List[Dict[str, Any]]:
        """Genera diálogos emergentes multi-turno grounded en memoria RRF, psique, ExpeL y difusión social (cero plantillas fijas)."""
        events = []
        candidate_rooms = [loc for loc in self.world_server.locations.values() if len(loc.occupants) >= 2]
        if not candidate_rooms:
            return events

        # Priorizar salas del foco del jugador (Tier 1) + 1–2 salas aleatorias
        focus_rooms = [l for l in candidate_rooms if l.id == self.player_focus_location]
        other_rooms = [l for l in candidate_rooms if l.id != self.player_focus_location]
        selected_rooms = focus_rooms + self._rng.sample(other_rooms, min(len(other_rooms), self._rng.randint(1, 2)))

        llm_client = getattr(self.world_server, "llm_client", None)
        llm_ready = bool(llm_client and getattr(llm_client, "enable_local_llm", False) and getattr(llm_client, "_server_online", False))

        for loc in selected_rooms:
            occupants = list(loc.occupants)
            if len(occupants) < 2:
                continue

            p_a_name, p_b_name = self._rng.sample(occupants, 2)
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
                    location_id=loc.id, present_agents=[ag_a, ag_b], current_tick=cur_tick,
                    diffusion_probability=0.55, era_package=getattr(self.world_server, "era_package", None),
                )
                if diff_evs:
                    diffused_summary = diff_evs[0]

            role_a = npc_a.get("role", "Vecino")
            role_b = npc_b.get("role", "Vecina")
            w_obj = self.world_server.chronos.get_weather_for_biome(loc.region)
            allow_llm_here = llm_ready and self.lod_manager.get_tier(p_a_name) == 1 and self.lod_manager.get_tier(p_b_name) == 1

            dlg_res = EmergentNPCDialogueEngine.conduct_dialogue(
                npc_a=npc_a,
                npc_b=npc_b,
                ag_a=ag_a,
                ag_b=ag_b,
                location_name=loc.name,
                weather_name=w_obj.name,
                current_tick=cur_tick,
                diffused_summary=diffused_summary,
                llm_client=llm_client,
                allow_llm=allow_llm_here,
                kinship=getattr(self.world_server, "kinship", None),
                social_bonds=getattr(self.world_server, "social_bonds", None),
            )

            # Fase 7: Evolucionar vínculo afectivo y comprobar filtración selectiva de secretos
            kin = getattr(self.world_server, "kinship", None)
            bonds = getattr(self.world_server, "social_bonds", None)
            secrets = getattr(self.world_server, "secrets_drama", None)
            if bonds is not None and kin is not None:
                is_single_pair = (p_a_name not in kin.spouses) and (p_b_name not in kin.spouses)
                adults_ok = int(npc_a.get("age", 25)) >= 18 and int(npc_b.get("age", 25)) >= 18
                age_gap_ok = abs(int(npc_a.get("age", 25)) - int(npc_b.get("age", 25))) <= 16
                rom_spark = 0.08 if (is_single_pair and adults_ok and age_gap_ok and not kin.are_closely_related(p_a_name, p_b_name) and npc_a.get("gender") != npc_b.get("gender")) else 0.0
                bonds.record_social_interaction(
                    p_a_name, p_b_name,
                    delta_affinity=+0.06, delta_trust=+0.04, delta_romantic=rom_spark, delta_respect=+0.03,
                    tick=cur_tick, kinship=kin,
                )
            if secrets is not None and kin is not None and bonds is not None and secrets.affairs:
                leak = secrets.attempt_gossip_leak(p_a_name, p_b_name, self.world_server, kin, bonds, cur_tick) or secrets.attempt_gossip_leak(p_b_name, p_a_name, self.world_server, kin, bonds, cur_tick)
                if leak:
                    from core.era_engine import era_terms
                    wname = era_terms(self.world_server)["world_name"]
                    events.append({
                        "type": leak.get("type", "secret_exposed"),
                        "tick": cur_tick,
                        "time_str": time_str,
                        "icon": "🤫",
                        "actor": p_a_name,
                        "interlocutor": p_b_name,
                        "message": f"🤫 [{time_str} | SECRETO] Una confidencia entre {p_a_name} y {p_b_name} agitó un secreto de {wname}.",
                    })

            topic_desc = dlg_res["topic"]
            events.append({
                "type": "conversation",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "💬",
                "actor": p_a_name,
                "interlocutor": p_b_name,
                "location": loc.name,
                "topic": topic_desc,
                "engine_used": dlg_res["engine_used"],
                "knowledge_diffused": bool(diffused_summary),
                "dialogue": dlg_res["turns"],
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
                    lazy_embed=True,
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
                npc["pad"] = {
                    "pleasure": round(agent.sheet.emotions.current_pad.pleasure, 2),
                    "arousal": round(agent.sheet.emotions.current_pad.arousal, 2),
                    "dominance": round(agent.sheet.emotions.current_pad.dominance, 2),
                }

            if is_resting_at_home:
                if not agent:
                    pad = npc.get("pad", {})
                    base_pad = npc.setdefault("baseline_pad", dict(pad) if pad else {"pleasure": 0.25, "arousal": 0.35, "dominance": 0.25})
                    pad["pleasure"] = round(pad.get("pleasure", 0.3) + 0.12 * (base_pad.get("pleasure", 0.25) - pad.get("pleasure", 0.3)), 2)
                    pad["arousal"] = round(pad.get("arousal", 0.4) + 0.15 * (base_pad.get("arousal", 0.35) - pad.get("arousal", 0.4)), 2)
                    pad["dominance"] = round(pad.get("dominance", 0.3) + 0.12 * (base_pad.get("dominance", 0.25) - pad.get("dominance", 0.3)), 2)

                if agent and self._last_sleep_day.get(name) != current_day:
                    # Sumidero económico diario (manutención, sustento, alquiler de taller y diezmo gremial progresivo)
                    cur_mp = float(agent.sheet.inventory.silver_coins)
                    role_low = agent.role.lower()
                    base_upkeep = 3.2 if any(k in role_low for k in ("posader", "panader", "tasador", "mercader", "cervecer", "herrer")) else 2.4
                    guild_tithe = max(0.0, (cur_mp - 95.0) * 0.04)
                    if cur_mp > 3.0:
                        agent.sheet.inventory.silver_coins = round(max(3.0, cur_mp - base_upkeep - guild_tithe), 2)
                        if guild_tithe > 0.0 and hasattr(self.world_server, "governance"):
                            self.world_server.governance.deposit_tithe(guild_tithe)

                    agent.sleep_cycle(current_tick=cur_tick, llm_client=getattr(self.world_server, "llm_client", None))
                    self._last_sleep_day[name] = current_day
                    npc["pad"] = {
                        "pleasure": round(agent.sheet.emotions.current_pad.pleasure, 2),
                        "arousal": round(agent.sheet.emotions.current_pad.arousal, 2),
                        "dominance": round(agent.sheet.emotions.current_pad.dominance, 2),
                    }

    def _process_civic_and_economic_agency(self, cur_tick: int, time_str: str) -> List[Dict[str, Any]]:
        """
        Orquesta la vida socio-económica y política autónoma de Fase 6 (ligera y acotada):
        1. Liquida contratos y préstamos vencidos (cumplimiento o mora con impacto en MoralLedger/ToM).
        2. Cada 48 ticks (12h): comercio bilateral NPC↔NPC, solicitud de préstamos ante iliquidez
           y patrocinio autónomo de solares edificables por agentes con excedente.
        3. Cada 96 ticks (24h): firma periódica de un contrato bilateral de suministro.
        4. Asambleas y votaciones emergentes ante crisis reales (estafador sin boicot o carestía)
           o convocatoria gremial quincenal (cada 14 días = 1.344 ticks).
        """
        events: List[Dict[str, Any]] = []
        active_agents = getattr(self.world_server, "active_agents", {})
        if not active_agents:
            return events

        gov = getattr(self.world_server, "governance", None)
        toolbox = getattr(self.world_server, "agency_toolbox", None)
        city_market = getattr(self.world_server, "city_market", None)
        if not gov or not toolbox:
            return events

        # 1. Liquidar contratos y préstamos que vencen en este tick
        for ev in toolbox.settle_due_contracts(active_agents, city_market, gov, cur_tick, world_server=self.world_server):
            events.append({
                "type": ev["type"],
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "📜" if ev["type"] == "contract_fulfilled" else "⚠️",
                "actor": ev.get("initiator", ""),
                "message": (
                    f"📜 [{time_str} | CONTRATO] {ev['initiator']} y {ev['counterparty']} "
                    f"{'cumplieron' if ev['type'] == 'contract_fulfilled' else 'incumplieron'} su acuerdo ({ev['contract_id']})."
                ),
            })

        from core.era_engine import era_terms
        terms = era_terms(self.world_server)
        csym = terms["currency_symbol"]
        for ev in toolbox.settle_due_loans(active_agents, gov, cur_tick, world_server=self.world_server):
            events.append({
                "type": ev["type"],
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "💰" if ev["type"] == "loan_repaid" else "🚨",
                "actor": ev.get("borrower", ""),
                "message": (
                    f"💰 [{time_str} | PRÉSTAMO] {ev['borrower']} "
                    f"{'saldó' if ev['type'] == 'loan_repaid' else 'impagó'} {ev['amount']:.2f} {csym} con {ev['lender']}."
                ),
            })

        agents_list = list(active_agents.values())

        # 2. Acciones económicas bilaterales y obras comunales (cada 48 ticks = 12h)
        if len(agents_list) >= 2 and (cur_tick - self._last_civic_action_tick) >= 48:
            self._last_civic_action_tick = cur_tick

            # 2a. Comercio bilateral NPC <-> NPC (priorizando productos artesanales o harina/madera)
            if city_market is not None:
                solvent = [a for a in agents_list if a.sheet.inventory.silver_coins >= 16.0]
                if len(solvent) >= 2:
                    buyer = solvent[cur_tick % len(solvent)]
                    artisan_comms = [
                        c for c in city_market.commodities.values()
                        if c.producer_npc and c.producer_npc != buyer.name and c.producer_npc in active_agents and c.total_stock >= 1.0
                    ]
                    if artisan_comms:
                        c_pick = artisan_comms[0]
                        seller = active_agents[c_pick.producer_npc]
                        cid = c_pick.id
                    else:
                        others = [a for a in agents_list if a.name != buyer.name]
                        seller = others[cur_tick % len(others)]
                        cid = "harina" if city_market.get_commodity("harina") and city_market.get_commodity("harina").total_stock >= 1.0 else "trigo"

                    tx_res = toolbox.trade_with_npc(buyer, seller, cid, 1.0, city_market, gov, cur_tick)
                    if tx_res.get("success"):
                        events.append({
                            "type": "bilateral_trade",
                            "tick": cur_tick,
                            "time_str": time_str,
                            "icon": "🤝",
                            "actor": buyer.name,
                            "interlocutor": seller.name,
                            "commodity_id": cid,
                            "gross_cost": tx_res["gross_cost"],
                            "tax_paid": tx_res["tax_paid"],
                            "message": (
                                f"🤝 [{time_str} | COMERCIO NPC↔NPC] {buyer.name} compró 1x {tx_res['commodity_name']} "
                                f"a {seller.name} por {tx_res['gross_cost']:.2f} {csym} (tasa fiscal: {tx_res['tax_paid']:.2f} {csym})."
                            ),
                        })

            # 2b. Solicitud autónoma de préstamo si algún agente cae por debajo de 12 MP
            needy = [
                a for a in agents_list
                if a.sheet.inventory.silver_coins < 12.0
                and not any(l.borrower == a.name and l.status == "active" for l in toolbox.loans)
            ]
            if needy:
                borrower = needy[0]
                rich_lenders = sorted(
                    [a for a in agents_list if a.name != borrower.name and a.sheet.inventory.silver_coins >= 40.0],
                    key=lambda x: x.sheet.inventory.silver_coins,
                    reverse=True,
                )
                lender = rich_lenders[0] if rich_lenders else None
                loan_res = toolbox.request_loan(borrower, 15.0, lender, gov, cur_tick, duration_ticks=192)
                if loan_res.get("success"):
                    ln = loan_res["loan"]
                    events.append({
                        "type": "loan_issued",
                        "tick": cur_tick,
                        "time_str": time_str,
                        "icon": "🏦",
                        "actor": borrower.name,
                        "message": f"🏦 [{time_str} | PRÉSTAMO] {borrower.name} obtuvo {ln['principal']:.0f} {csym} de {ln['lender']} (vence T-{ln['due_tick']}).",
                    })

            # 2c. Patrocinio autónomo de solares edificables por NPCs con excedente (> 48 MP)
            patrons = sorted(
                [a for a in agents_list if a.sheet.inventory.silver_coins >= 48.0],
                key=lambda x: x.sheet.inventory.silver_coins,
                reverse=True,
            )
            if patrons:
                b_res = toolbox.contribute_to_communal_build(patrons[0], self.world_server, cur_tick, silver_budget=12.0)
                if b_res.get("success"):
                    events.append({
                        "type": "communal_build_contribution",
                        "tick": cur_tick,
                        "time_str": time_str,
                        "icon": "🏗️",
                        "actor": patrons[0].name,
                        "plot_id": b_res["plot_id"],
                        "completed": b_res["completed"],
                        "message": (
                            f"🏗️ [{time_str} | OBRA COMUNAL] {patrons[0].name} aportó madera y piedra (-12 {csym}) "
                            f"al solar '{b_res['plot_name']}'{' [¡INAUGURADO!]' if b_res['completed'] else ''}."
                        ),
                    })

        # 3. Contrato bilateral de suministro (cada 96 ticks = 1 día, máximo 3 activos)
        if len(agents_list) >= 2 and (cur_tick - self._last_contract_tick) >= 96:
            active_c = sum(
                1 for a in agents_list for c in getattr(a.sheet.institutions, "active_contracts", []) if c.status == "active"
            ) // 2
            if active_c < 3:
                solvent = [a for a in agents_list if a.sheet.inventory.silver_coins >= 18.0]
                if len(solvent) >= 2:
                    self._last_contract_tick = cur_tick
                    init_ag = solvent[cur_tick % len(solvent)]
                    cp_ag = solvent[(cur_tick + 1) % len(solvent)]
                    c_res = toolbox.propose_contract(
                        init_ag, cp_ag,
                        terms=f"Entrega gremial de insumos entre {init_ag.role} y {cp_ag.role}",
                        compensation_silver=10.0, current_tick=cur_tick, duration_ticks=96,
                    )
                    if c_res.get("success"):
                        events.append({
                            "type": "contract_signed",
                            "tick": cur_tick,
                            "time_str": time_str,
                            "icon": "🖋️",
                            "actor": init_ag.name,
                            "interlocutor": cp_ag.name,
                            "message": f"🖋️ [{time_str} | CONTRATO] {init_ag.name} y {cp_ag.name} firmaron suministro por 10 {csym}.",
                        })

        # 4. Asambleas legislativas emergentes (ante crisis aguda cada >= 384 ticks, o quincenal cada 1.344 ticks)
        if len(agents_list) >= 3:
            since_last = cur_tick - gov.last_assembly_tick
            crisis_proposer = None
            crisis_trigger = False

            if since_last >= 384:
                # 4a. ¿Algún agente tiene constancia bi-temporal de un estafador aún no boicoteado?
                for ag in agents_list:
                    cx = getattr(ag.memory, "cortex", None)
                    if cx:
                        for f in cx.bi_temporal.query_current_facts():
                            if f.predicate in ("alerta_estafa", "reputacion_estafa") and not gov.is_boycotted(f.subject):
                                crisis_proposer = ag
                                crisis_trigger = True
                                break
                    if crisis_trigger:
                        break
                # 4b. ¿Carestía severa de harina sin subsidio?
                if not crisis_trigger and city_market is not None:
                    harina = city_market.get_commodity("harina")
                    if harina and harina.current_price >= harina.base_price * 1.45 and not gov.flour_subsidy_active:
                        crisis_proposer = agents_list[cur_tick % len(agents_list)]
                        crisis_trigger = True

            regular_assembly = (cur_tick >= 1344 and since_last >= 1344)
            if crisis_trigger or regular_assembly:
                proposer = crisis_proposer or agents_list[(cur_tick // 96) % len(agents_list)]
                motion = gov.propose_contextual_motion(proposer, self.world_server, city_market, cur_tick)
                if motion:
                    a_res = gov.conduct_assembly_vote(motion, agents_list, self.world_server, city_market, cur_tick)
                    m_dict = a_res["motion"]
                    events.append({
                        "type": "civic_assembly",
                        "tick": cur_tick,
                        "time_str": time_str,
                        "icon": "🏛️",
                        "actor": proposer.name,
                        "motion_id": m_dict["motion_id"],
                        "motion_type": m_dict["motion_type"],
                        "passed": a_res["passed"],
                        "yes_count": m_dict["yes_count"],
                        "no_count": m_dict["no_count"],
                        "enacted_effect": a_res["enacted_effect"],
                        "message": (
                            f"🏛️ [{time_str} | ASAMBLEA] {proposer.name} propuso '{m_dict['title']}': "
                            f"{'APROBADA' if a_res['passed'] else 'RECHAZADA'} ({m_dict['yes_count']} Sí / {m_dict['no_count']} No). "
                            f"{a_res['enacted_effect']}"
                        ),
                    })

        return events

    def _process_social_and_family_lifecycle(self, cur_tick: int, time_str: str) -> List[Dict[str, Any]]:
        """
        Orquesta la vida familiar, demográfica, mentorías, ritos estacionales y testigos de secretos (Fase 7):
        1. Ejecuta `kinship.tick_demography` (partos, crecimiento infante->adulto, envejecimiento, herencia opcional).
        2. Detecta cambio de estación -> Festival Comunitario Estacional (atractor narrativo dinámico).
        3. Comprueba testigos presenciales si existen relaciones extramatrimoniales activas.
        4. Una vez al día (cada 96 ticks): formaliza bodas emergentes tras cortejo suficiente,
           evalúa crecimiento familiar orgánico y realiza mentorías intergeneracionales.
        """
        events: List[Dict[str, Any]] = []
        kin = getattr(self.world_server, "kinship", None)
        bonds = getattr(self.world_server, "social_bonds", None)
        secrets = getattr(self.world_server, "secrets_drama", None)
        if not kin or not bonds:
            return events

        # 1. Demografía viva (partos, etapas vitales, envejecimiento y herencia opcional)
        for dev in kin.tick_demography(self.world_server, cur_tick):
            if dev["type"] == "birth":
                events.append({
                    **dev,
                    "time_str": time_str,
                    "icon": "👶",
                    "actor": dev["child_name"],
                    "message": f"👶 [{time_str} | NACIMIENTO] Nació {dev['child_name']} ({dev['family']}), descendiente de {dev['mother']} y {dev['father']}.",
                })
            elif dev["type"] == "life_stage_transition":
                events.append({
                    **dev,
                    "time_str": time_str,
                    "icon": "🌱",
                    "actor": dev["npc"],
                    "message": f"🌱 [{time_str} | CRECIMIENTO] {dev['npc']} pasó de {dev['old_stage']} a {dev['new_stage']} ({dev['age']} años).",
                })
            elif dev["type"] == "natural_passing":
                events.append({
                    **dev,
                    "time_str": time_str,
                    "icon": "🕯️",
                    "actor": dev["npc"],
                    "message": f"🕯️ [{time_str} | LUTO] Falleció {dev['npc']} a los {dev['age']} años; herencia repartida a {dev['heirs']}.",
                })

        # 2. Festival estacional comunitario al cambiar de estación
        s_raw = self.world_server.chronos.season
        cur_season = s_raw.get("name", str(s_raw)) if isinstance(s_raw, dict) else str(s_raw)
        if cur_season != self._last_season:
            self._last_season = cur_season
            season_slug = cur_season.lower().replace(" ", "_")
            from core.era_engine import era_terms
            terms_fest = era_terms(self.world_server)
            kin._emit_ritual(
                self.world_server, cur_tick,
                ritual_type="seasonal_festival",
                attractor_id=f"attr_festival_{season_slug}_{self.world_server.chronos.year}",
                title=f"Gran Festival de {cur_season} en {terms_fest['settlement_name']}",
                description=f"Familias, gremios y viajeros celebran el cambio de estación hacia {cur_season} con música y feria.",
                location_id="plaza_valle",
                location_name="Plaza Mayor del Valle",
                tags=["familia", "amistad", "comercio", "cultura", "solidaridad", "posada"],
                valence=+0.50,
                duration_ticks=144,
            )
            events.append({
                "type": "seasonal_festival",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "🎉",
                "season": cur_season,
                "message": f"🎉 [{time_str} | FESTIVAL] Comienza el Gran Festival de {cur_season} en la Plaza Mayor del Valle.",
            })

        # 3. Testigos presenciales de secretos activos (O(1) si no hay affairs activos)
        if secrets is not None and any(a.status == "active" for a in secrets.affairs.values()):
            for loc in self.world_server.locations.values():
                if len(loc.occupants) >= 3:
                    w_evs = secrets.check_secret_witnessing(loc.id, loc.occupants, self.world_server, kin, bonds, cur_tick)
                    for we in w_evs:
                        events.append({
                            **we,
                            "time_str": time_str,
                            "icon": "👁️",
                            "message": f"👁️ [{time_str} | TESTIGO] Evento de secreto detectado en '{loc.name}'.",
                        })

        # 4. Ciclo social diario (cada 96 ticks): bodas emergentes, natalidad orgánica y mentorías
        if (cur_tick - self._last_social_lifecycle_tick) >= 96:
            self._last_social_lifecycle_tick = cur_tick

            # 4a. Bodas emergentes cuando una pareja soltera supera umbral de cortejo y afinidad
            for bd in list(bonds.bonds.values()):
                if bd.romantic >= 0.68 and bd.affinity >= 0.55 and bd.npc_a not in kin.spouses and bd.npc_b not in kin.spouses:
                    m_res = kin.marry(bd.npc_a, bd.npc_b, self.world_server, cur_tick)
                    if m_res.get("success"):
                        from core.era_engine import era_terms
                        wname_m = era_terms(self.world_server)["world_name"]
                        events.append({
                            "type": "marriage",
                            "tick": cur_tick,
                            "time_str": time_str,
                            "icon": "💍",
                            "actors": [bd.npc_a, bd.npc_b],
                            "message": f"💍 [{time_str} | BODA] {bd.npc_a} y {bd.npc_b} contrajeron matrimonio tras su cortejo en {wname_m}.",
                        })
                        break  # Máx 1 boda por día para fluidez natural

            # 4b. Natalidad orgánica acotada (solo si hay espacio bajo max_population y < 4 gestaciones activas)
            active_pregs = sum(1 for p in kin.pregnancies if p.status == "active")
            if active_pregs < 4 and len(self.world_server.npcs) < kin.config.max_population and self._rng.random() < 0.08:
                seen_couples = set()
                for a, b in list(kin.spouses.items()):
                    pair = tuple(sorted([a, b]))
                    if pair in seen_couples:
                        continue
                    seen_couples.add(pair)
                    na, nb = self.world_server.npcs.get(a), self.world_server.npcs.get(b)
                    if not na or not nb or na.get("gender") == nb.get("gender"):
                        continue
                    mother = a if na.get("gender") == "Femenino" else b
                    father = b if mother == a else a
                    bd = bonds.get_bond(a, b)
                    if bd and bd.affinity >= 0.50 and int(self.world_server.npcs[mother].get("age", 30)) <= 42:
                        c_res = kin.conceive_child(mother, father, self.world_server, cur_tick)
                        if c_res.get("success"):
                            break

            # 4c. Mentoría autónoma entre agentes hidratados (cada 2 días: maestro >= 32 años -> aprendiz más joven)
            active_list = list(self.world_server.active_agents.values())
            if len(active_list) >= 2 and ((cur_tick // 96) % 2 == 0):
                seniors = [ag for ag in active_list if int(self.world_server.npcs.get(ag.name, {}).get("age", 30)) >= 32]
                juniors = [ag for ag in active_list if int(self.world_server.npcs.get(ag.name, {}).get("age", 30)) < 36]
                if seniors and juniors:
                    m_ag = seniors[(cur_tick // 96) % len(seniors)]
                    cands = [j for j in juniors if j.name != m_ag.name]
                    if cands:
                        a_ag = cands[0]
                        ment_res = bonds.establish_mentorship(m_ag, a_ag, cur_tick, kinship=kin)
                        if ment_res.get("success") and (ment_res.get("transferred_skill") or ment_res.get("transferred_lesson")):
                            events.append({
                                "type": "mentorship_lesson",
                                "tick": cur_tick,
                                "time_str": time_str,
                                "icon": "🎓",
                                "mentor": m_ag.name,
                                "apprentice": a_ag.name,
                                "message": f"🎓 [{time_str} | MENTORÍA] {m_ag.name} transmitió saber práctico a {a_ag.name}.",
                            })

        return events
