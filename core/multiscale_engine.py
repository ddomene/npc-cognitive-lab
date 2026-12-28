"""
Motor de Simulación Multiescala y Transiciones de Época No Deterministas
(`core/multiscale_engine.py`) — v2 Bloque 4.

Implementa el Documento Conceptual *Motor Multiépoca, Historia Emergente y Evolución
de Sociedades a través de Generaciones* (§§5, 6, 7, 15 y 16):
  - Simulación multiescala continua: `tick` (15 min), `day` (96 ticks), `month` (30d),
    `year` (365d), `decade` (10 años) y `century` (100 años).
  - Registro auditable de cada intervalo comprimido (`CompressionIntervalLog`) con
    natalidad, mortalidad con herencia en 7 capas (`GenerationalContinuityEngine`),
    matrimonios no consanguíneos, deriva cultural e interrupciones por eventos críticos.
  - Evaluador no determinista de transiciones de época (`EraTransitionEvaluator`, PDF 2 §6.1):
    evalúa 6 condiciones estructurales (capacidad técnica, económica, institucional,
    presión/demanda, alcance de difusión y continuidad histórica) sin fechas obligatorias,
    permitiendo a la sociedad adoptar, debatir o resistir el cambio.
"""
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional
import random
import time

from core.kinship_engine import CLOSE_BLOOD_CODES


TIME_SCALES_TICKS: Dict[str, int] = {
    "tick": 1,
    "day": 96,
    "week": 7 * 96,
    "month": 30 * 96,
    "year": 365 * 96,
    "decade": 10 * 365 * 96,
    "century": 100 * 365 * 96,
}


@dataclass
class CompressionIntervalLog:
    """Registro trazable de un intervalo ejecutado en modo comprimido (PDF 2 §5)."""
    interval_id: str
    scale: str
    requested_steps: int
    executed_years: float
    start_tick: int
    end_tick: int
    start_calendar_year: int
    end_calendar_year: int
    population_start: int
    population_end: int
    births_count: int = 0
    deaths_count: int = 0
    marriages_count: int = 0
    legacies_processed: int = 0
    lost_skills_count: int = 0
    cultural_shifts_count: int = 0
    discoveries_count: int = 0
    inventions_count: int = 0
    iterations_v2_count: int = 0
    obsoleted_count: int = 0
    rediscoveries_count: int = 0
    era_transition_eligible: bool = False
    interrupted: bool = False
    interrupt_reasons: List[str] = field(default_factory=list)
    historical_event_ids: List[str] = field(default_factory=list)
    resolved_processes: List[str] = field(default_factory=list)
    uncertainties: List[str] = field(default_factory=list)
    promoted_npcs: List[str] = field(default_factory=list)
    elapsed_wall_ms: float = 0.0
    summary: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class EraTransitionEvaluator:
    """
    Evalúa las 6 condiciones estructurales no deterministas de transición de época (PDF 2 §6.1).
    Ninguna fecha de calendario fuerza una transición; solo habilita la posibilidad social.
    """

    ERA_PROGRESSION_ORDER: Dict[str, int] = {
        "antiquity_100ce": 0,
        "aethelgard_medieval": 1,
        "contemporary_2026": 2,
        "future_2500": 3,
    }

    @staticmethod
    def _requirements_for_transition(current_era_id: str, target_era_id: str) -> Dict[str, Any]:
        order = EraTransitionEvaluator.ERA_PROGRESSION_ORDER
        cur_rank = order.get(current_era_id)
        tgt_rank = order.get(target_era_id)
        if cur_rank is not None and tgt_rank is not None:
            era_distance = max(0, tgt_rank - cur_rank)
        else:
            era_distance = 0 if current_era_id == target_era_id else 1

        if current_era_id == target_era_id:
            return {
                "era_distance": 0,
                "same_era": True,
                "min_techs": 999,
                "min_mats": 999,
                "min_v2_iterations": 999,
                "min_adopters": 999,
                "min_institutions": 999,
                "min_events": 999,
                "min_met": 6,
                "require_high_energy": False,
                "require_electric": False,
            }

        if era_distance >= 3:
            # Salto de 3 épocas (p. ej. Antigüedad -> Estación Orbital 2500)
            return {
                "era_distance": era_distance,
                "same_era": False,
                "min_techs": 12,
                "min_mats": 8,
                "min_v2_iterations": 4,
                "min_adopters": 18,
                "min_institutions": 4,
                "min_events": 60,
                "min_met": 6,
                "require_high_energy": True,
                "require_electric": True,
            }
        if era_distance == 2:
            # Salto de 2 épocas (p. ej. Antigüedad -> Contemporánea o Medieval -> Futuro 2500)
            return {
                "era_distance": era_distance,
                "same_era": False,
                "min_techs": 6,
                "min_mats": 4,
                "min_v2_iterations": 2,
                "min_adopters": 8,
                "min_institutions": 3,
                "min_events": 25,
                "min_met": 5,
                "require_high_energy": True,
                "require_electric": (target_era_id == "future_2500"),
            }
        # Salto de 1 época (o migración lateral/personalizada)
        if target_era_id == "future_2500":
            return {
                "era_distance": max(1, era_distance),
                "same_era": False,
                "min_techs": 4,
                "min_mats": 2,
                "min_v2_iterations": 1,
                "min_adopters": 4,
                "min_institutions": 2,
                "min_events": 10,
                "min_met": 5,
                "require_high_energy": True,
                "require_electric": False,
            }
        if target_era_id == "aethelgard_medieval" and current_era_id == "antiquity_100ce":
            return {
                "era_distance": 1,
                "same_era": False,
                "min_techs": 3,
                "min_mats": 2,
                "min_v2_iterations": 0,
                "min_adopters": 3,
                "min_institutions": 2,
                "min_events": 8,
                "min_met": 4,
                "require_high_energy": False,
                "require_electric": False,
            }
        # Medieval -> Contemporánea (o era custom a distancia 1)
        return {
            "era_distance": max(1, era_distance),
            "same_era": False,
            "min_techs": 1,
            "min_mats": 1,
            "min_v2_iterations": 0,
            "min_adopters": 3,
            "min_institutions": 2,
            "min_events": 5,
            "min_met": 4,
            "require_high_energy": False,
            "require_electric": False,
        }

    @staticmethod
    def evaluate_transition_readiness(world_server: Any, target_era_id: str) -> Dict[str, Any]:
        science = getattr(world_server, "science", None)
        continuity = getattr(world_server, "continuity", None)
        wh = getattr(world_server, "world_history", None)
        gov = getattr(world_server, "governance", None)
        market = getattr(world_server, "city_market", None)

        current_era_id = world_server.era_package.era_id
        reqs = EraTransitionEvaluator._requirements_for_transition(current_era_id, target_era_id)

        all_techs = list(science.technologies.values()) if science else []
        validated_techs = [
            t for t in all_techs
            if t.maturity in ("validated", "reproducible", "industrializable", "diffused")
        ]
        emergent_mats = [m for m in science.physics.materials.values() if m.is_emergent] if science else []
        v2_iterations = [t for t in all_techs if t.version >= 2 and t.parent_tech_id is not None]
        total_adopters = sum(len(t.adopters) for t in validated_techs)
        solved_problems = {t.problem_solved for t in validated_techs}

        has_high_energy = any(
            float(getattr(t, "operating_temp_c", 0.0)) >= 900.0
            or getattr(t, "energy_source_id", "") in ("carbon_horno", "red_electrica", "vapor_caldera", "energia_solar", "fusion_compacta")
            for t in validated_techs
        ) or any(float(getattr(m, "thermal_resistance_c", 0.0)) >= 1300.0 for m in emergent_mats)

        has_electric = any(
            getattr(t, "energy_source_id", "") in ("red_electrica", "energia_solar", "fusion_compacta")
            or any(kw in f"{t.name} {t.problem_solved}".lower() for kw in ("eléctric", "electric", "circuito", "generador", "inducci"))
            for t in validated_techs
        )

        active_institutions = (
            [i for i in continuity.institutions.values() if i.status == "active"]
            if continuity else []
        )
        docs_count = len(continuity.documents) if continuity else 0
        commodities_count = len(market.commodities) if (market and hasattr(market, "commodities")) else 0
        avg_wealth = 0.0
        if world_server.active_agents:
            avg_wealth = sum(
                float(ag.sheet.inventory.silver_coins) for ag in world_server.active_agents.values()
            ) / len(world_server.active_agents)
        motions_count = len(getattr(gov, "motions_history", [])) if gov else 0
        history_events = len(wh.events) if wh else 0
        pop_count = len(world_server.npcs)

        min_techs = max(1, int(reqs["min_techs"]))
        min_mats = max(1, int(reqs["min_mats"]))
        min_v2 = int(reqs["min_v2_iterations"])
        min_adopters = max(1, int(reqs["min_adopters"]))
        min_inst = max(1, int(reqs["min_institutions"]))
        min_events = max(1, int(reqs["min_events"]))

        # 6 condiciones estructurales escaladas por época destino y distancia evolutiva (PDF 2 §6.1)
        tech_base_ok = (
            not reqs["same_era"]
            and len(validated_techs) >= min_techs
            and len(emergent_mats) >= min_mats
            and len(v2_iterations) >= min_v2
            and (not reqs["require_high_energy"] or has_high_energy)
            and (not reqs["require_electric"] or has_electric)
        )
        tech_score = min(
            1.0,
            (min(len(validated_techs) / float(min_techs), 1.0) * 0.45)
            + (min(len(emergent_mats) / float(min_mats), 1.0) * 0.30)
            + (1.0 if (min_v2 == 0 or len(v2_iterations) >= min_v2) else (len(v2_iterations) / float(min_v2))) * 0.15
            + (0.10 if (not reqs["require_electric"] or has_electric) and (not reqs["require_high_energy"] or has_high_energy) else 0.0),
        )
        econ_target_items = 5 + max(0, reqs["era_distance"] - 1) * 4
        econ_score = min(1.0, (commodities_count / float(max(6, econ_target_items))) * 0.55 + (min(avg_wealth, 120.0) / 120.0) * 0.45)
        inst_score = min(1.0, len(active_institutions) / float(max(2, min_inst)))
        demand_target_problems = max(1, reqs["era_distance"])
        demand_score = min(
            1.0,
            (min(pop_count, 60) / 60.0) * 0.35
            + min(len(solved_problems) / float(demand_target_problems), 1.0) * 0.50
            + min(motions_count * 0.15, 0.15),
        )
        diffusion_score = min(
            1.0,
            min(total_adopters / float(max(2, min_adopters)), 1.0) * 0.65
            + min(docs_count / float(max(2, reqs["era_distance"] * 2)), 1.0) * 0.35,
        )
        stability_score = min(
            1.0,
            min(history_events / float(max(6, min_events)), 1.0) * 0.65
            + (1.0 if pop_count >= 10 else pop_count / 10.0) * 0.35,
        )

        energy_note = ""
        if reqs["require_electric"] and not has_electric:
            energy_note = " (falta capacidad eléctrica/generación avanzada)"
        elif reqs["require_high_energy"] and not has_high_energy:
            energy_note = " (falta alta energía/térmica ≥900 °C)"

        conditions = {
            "technical_capacity": {
                "met": tech_base_ok,
                "score": round(tech_score, 3),
                "detail": (
                    f"{len(validated_techs)}/{min_techs} tecnologías validadas, "
                    f"{len(emergent_mats)}/{min_mats} materiales emergentes, "
                    f"{len(v2_iterations)}/{min_v2} iteraciones v2+{energy_note}."
                ),
            },
            "economic_capacity": {
                "met": (commodities_count >= econ_target_items or avg_wealth >= 60.0 * max(1, reqs["era_distance"])),
                "score": round(econ_score, 3),
                "detail": f"{commodities_count}/{econ_target_items} bienes en mercado, liquidez media {avg_wealth:.1f}.",
            },
            "institutional_capacity": {
                "met": len(active_institutions) >= min_inst,
                "score": round(inst_score, 3),
                "detail": f"{len(active_institutions)}/{min_inst} instituciones activas.",
            },
            "demand_pressure": {
                "met": (len(solved_problems) >= demand_target_problems or motions_count >= demand_target_problems),
                "score": round(demand_score, 3),
                "detail": f"{len(solved_problems)}/{demand_target_problems} problemas resueltos, {motions_count} mociones, población {pop_count}.",
            },
            "diffusion_reach": {
                "met": (total_adopters >= min_adopters or (reqs["era_distance"] == 1 and docs_count >= 2 and total_adopters >= 2)),
                "score": round(diffusion_score, 3),
                "detail": f"{total_adopters}/{min_adopters} adoptantes totales, {docs_count} documentos técnicos archivados.",
            },
            "stability_or_pressure": {
                "met": (history_events >= min_events and pop_count >= 8),
                "score": round(stability_score, 3),
                "detail": f"{history_events}/{min_events} eventos históricos trazables, población viva {pop_count}.",
            },
        }

        met_count = sum(1 for c in conditions.values() if c["met"])
        overall = round(sum(c["score"] for c in conditions.values()) / len(conditions), 3)
        eligible = bool(
            (not reqs["same_era"])
            and conditions["technical_capacity"]["met"]
            and met_count >= int(reqs["min_met"])
        )

        return {
            "current_era_id": current_era_id,
            "target_era_id": target_era_id,
            "era_distance": int(reqs["era_distance"]),
            "target_requirements": reqs,
            "v2_iterations_count": len(v2_iterations),
            "calendar_year": world_server.chronos.calendar_year,
            "conditions": conditions,
            "conditions_met_count": met_count,
            "conditions_total": len(conditions),
            "overall_readiness": overall,
            "eligible": eligible,
            "forced_by_calendar": False,
            "non_deterministic_note": (
                "Ninguna fecha de calendario obliga a cambiar de época: la transición solo se habilita "
                "cuando confluyen capacidades técnicas, económicas, institucionales y sociales acordes "
                "a la distancia evolutiva de la época destino, y la sociedad puede adoptarla, debatirla o resistirse."
            ),
        }

    @staticmethod
    def enact_or_defer_transition(world_server: Any, target_era_id: str,
                                  societal_choice: str = "adopt",
                                  reason: str = "decision_social_emergente",
                                  force_override: bool = False) -> Dict[str, Any]:
        """
        Resuelve socialmente una posible transición de época:
          - `adopt`: ejecuta `world_server.switch_era` si las condiciones estructurales se cumplen (o `force_override`).
          - `debate`: pospone la transición y registra el debate institucional en `WorldHistory`.
          - `resist`: rechaza/bloquea la transición por resistencia gremial o cultural sin perder historia.
        """
        readiness = EraTransitionEvaluator.evaluate_transition_readiness(world_server, target_era_id)
        wh = getattr(world_server, "world_history", None)
        tick = world_server.chronos.tick
        cal_year = world_server.chronos.calendar_year

        if societal_choice == "resist":
            if wh is not None:
                wh.record_event(
                    event_type="political_decision",
                    tick=tick,
                    calendar_year=cal_year,
                    location_id="world",
                    region="global",
                    action_summary=(
                        f"La sociedad rechaza/resiste la transición hacia '{target_era_id}' "
                        f"(preparación {int(readiness['overall_readiness']*100)}%; motivo: {reason})."
                    ),
                    metadata={"target_era_id": target_era_id, "societal_choice": "resist"},
                )
            return {
                "success": True,
                "transitioned": False,
                "societal_choice": "resist",
                "current_era_id": world_server.era_package.era_id,
                "readiness": readiness,
            }

        if societal_choice == "debate":
            if wh is not None:
                wh.record_event(
                    event_type="political_decision",
                    tick=tick,
                    calendar_year=cal_year,
                    location_id="world",
                    region="global",
                    action_summary=(
                        f"Asambleas e instituciones debaten la posible transición hacia '{target_era_id}' "
                        f"sin acuerdo vinculante todavía ({reason})."
                    ),
                    metadata={"target_era_id": target_era_id, "societal_choice": "debate"},
                )
            return {
                "success": True,
                "transitioned": False,
                "societal_choice": "debate",
                "current_era_id": world_server.era_package.era_id,
                "readiness": readiness,
            }

        if not readiness["eligible"] and not force_override:
            return {
                "success": False,
                "transitioned": False,
                "error": (
                    f"Condiciones estructurales insuficientes para migrar a '{target_era_id}' "
                    f"({readiness['conditions_met_count']}/6 cumplidas; capacidad técnica={readiness['conditions']['technical_capacity']['met']})."
                ),
                "readiness": readiness,
            }

        sw = world_server.switch_era(target_era_id, force=True, reason=reason)
        return {
            "success": bool(sw.get("success")),
            "transitioned": bool(sw.get("success")),
            "societal_choice": "adopt",
            "switch_result": sw,
            "readiness": readiness,
        }

    @staticmethod
    def deliberate_era_transition_autonomously(world_server: Any, target_era_id: str,
                                               reason: str = "deliberacion_social_autonoma") -> Dict[str, Any]:
        """
        Deliberación social autónoma de transición de época (PFC §6.2):
        los ciudadanos y facciones votan `adopt`, `debate` o `resist` según sus valores,
        apertura tecnológica, liquidez y adopción real de innovaciones.
        """
        readiness = EraTransitionEvaluator.evaluate_transition_readiness(world_server, target_era_id)
        gov = getattr(world_server, "governance", None)
        sci = getattr(world_server, "science", None)
        adopter_set = set()
        if sci is not None:
            for t in sci.technologies.values():
                adopter_set.update(t.adopters)

        living_names = [n for n, d in world_server.npcs.items() if d.get("alive", True)]
        # Priorizar agentes hidratados + muestra representativa hasta 12 votantes
        hydrated = [n for n in world_server.active_agents.keys() if n in world_server.npcs]
        voters_pool = list(dict.fromkeys(hydrated + living_names))[:12]
        if not voters_pool:
            return {"success": False, "error": "No hay ciudadanos vivos para deliberar la transición."}

        votes_detail: List[Dict[str, Any]] = []
        counts = {"adopt": 0, "debate": 0, "resist": 0}
        pro_kws = ("innov", "cienc", "progres", "conoci", "explor", "curios", "libert", "comerc")
        con_kws = ("tradic", "orden", "estabil", "cautel", "honor", "disciplin", "segur")

        for name in voters_pool:
            npc = world_server.npcs[name]
            ag = world_server.active_agents.get(name)
            vals = " ".join(
                (getattr(ag.sheet.identity, "core_values", []) if ag else npc.get("values", [])) or []
            ).lower()
            silver = float(ag.sheet.inventory.silver_coins) if ag else float(npc.get("pending_inheritance_silver", 35.0))
            fid = gov.get_faction(name, npc.get("role", "")) if gov else "ciudadania"
            prios = set(gov._faction_priorities(fid)) if (gov and hasattr(gov, "_faction_priorities")) else set()

            stance = 0.0
            rationale: List[str] = []
            if readiness["eligible"]:
                stance += 0.28
                rationale.append("condiciones estructurales listas")
            else:
                stance -= 0.25
                rationale.append("transición aún inmadura")
            if name in adopter_set:
                stance += 0.35
                rationale.append("adoptante de tecnologías emergentes")
            if any(k in vals for k in pro_kws) or bool(prios & {"innovacion", "libre_precio", "obras_comunales"}):
                stance += 0.28
                rationale.append("orientación innovadora")
            if any(k in vals for k in con_kws) or bool(prios & {"orden", "tradicion", "tesoreria_solida"}):
                stance -= 0.26
                rationale.append("cautela institucional/tradicional")
            if silver >= 65.0:
                stance += 0.14
                rationale.append("solvencia para invertir")
            elif silver < 20.0:
                stance -= 0.16
                rationale.append("teme costes de reconversión")

            if stance >= 0.22 and readiness["eligible"]:
                choice = "adopt"
            elif stance <= -0.18:
                choice = "resist"
            else:
                choice = "debate"
            counts[choice] += 1
            votes_detail.append({
                "voter": name,
                "faction_id": fid,
                "choice": choice,
                "stance": round(stance, 3),
                "rationale": "; ".join(rationale),
            })

        # Decisión colectiva sin imposición externa
        if readiness["eligible"] and counts["adopt"] > (counts["resist"] + counts["debate"] * 0.5):
            winning_choice = "adopt"
        elif counts["resist"] > counts["adopt"] and counts["resist"] >= counts["debate"]:
            winning_choice = "resist"
        else:
            winning_choice = "debate"

        outcome = EraTransitionEvaluator.enact_or_defer_transition(
            world_server=world_server,
            target_era_id=target_era_id,
            societal_choice=winning_choice,
            reason=f"{reason} (adopt={counts['adopt']}, debate={counts['debate']}, resist={counts['resist']})",
            force_override=False,
        )
        # Registrar percepción divergente de la minoría en WorldHistory
        wh = getattr(world_server, "world_history", None)
        if wh is not None and wh.event_order:
            last_eid = wh.event_order[-1]
            minority = [v for v in votes_detail if v["choice"] != winning_choice]
            if minority:
                m_v = minority[0]
                wh.record_perception(
                    event_id=last_eid,
                    observer=f"Sector '{m_v['faction_id']}' ({m_v['voter']})",
                    belief_text=(
                        f"Disenso ante la resolución '{winning_choice}' hacia '{target_era_id}': "
                        f"sostienen postura '{m_v['choice']}' ({m_v['rationale']})."
                    ),
                    tick=world_server.chronos.tick,
                    distortion_type="interpretation",
                )
        return {
            **outcome,
            "autonomous_deliberation": True,
            "vote_tally": counts,
            "votes": votes_detail,
        }


class MultiscaleSimulationEngine:
    """
    Orquestador de simulación multiescala (`tick`, `day`, `month`, `year`, `decade`, `century`)
    con continuidad generacional real, trazabilidad por intervalos e interrupciones por relevancia.
    """

    def __init__(self):
        self.active_scale: str = "tick"
        self.compression_logs: List[CompressionIntervalLog] = []
        self.total_compressed_years: float = 0.0
        self.total_births: int = 0
        self.total_deaths: int = 0
        self.total_marriages: int = 0
        self.total_interrupts: int = 0
        self._interval_counter: int = 0
        self._pending_annual_ticks: int = 0
        self._annual_pulse_counter: int = 0

    def advance_compressed(self,
                           world_server: Any,
                           steps: int = 1,
                           scale: str = "year",
                           stop_on_critical_event: bool = False,
                           enable_mortality: Optional[bool] = None,
                           seed: Optional[int] = None,
                           enable_autonomous_science: bool = True,
                           auto_deliberate_era: bool = False) -> Dict[str, Any]:
        """
        Avanza el mundo vivo `steps` unidades de la escala `scale`.
        - En `tick`, ejecuta `world_server.advance_simulation(steps)` en micro-resolución.
        - En `day`/`month`/`year`/`decade`/`century`, ejecuta compresión demográfica,
          genealógica, patrimonial (7 capas), cultural e histórica con rendimiento de segundos.
        """
        if scale not in TIME_SCALES_TICKS:
            return {"success": False, "error": f"Escala temporal desconocida: '{scale}'. Válidas: {list(TIME_SCALES_TICKS.keys())}"}

        steps = max(1, int(steps))
        self.active_scale = scale

        if scale == "tick":
            sim_res = world_server.advance_simulation(steps)
            return {"success": True, "scale": "tick", "steps": steps, "simulation": sim_res}

        t0 = time.perf_counter()
        world_seed = getattr(world_server, "world_seed", None)
        if seed is not None:
            eff_seed = int(seed)
        elif world_seed is not None:
            eff_seed = int(world_seed) * 10007 + world_server.chronos.tick + steps * 31 + len(scale)
        else:
            eff_seed = world_server.chronos.tick + steps * 31 + len(scale)
        rng = random.Random(eff_seed)
        start_tick = world_server.chronos.tick
        start_cal_year = world_server.chronos.calendar_year
        pop_start = len(world_server.npcs)

        tpd = max(1, int(getattr(world_server.chronos, "ticks_per_day", 96)))
        dpy = max(1, int(getattr(world_server.chronos, "days_per_year", 365)))
        dynamic_scales = {
            "tick": 1,
            "day": tpd,
            "week": 7 * tpd,
            "month": max(1, int(round(dpy / 12.0))) * tpd if dpy != 365 else 30 * tpd,
            "year": dpy * tpd,
            "decade": 10 * dpy * tpd,
            "century": 100 * dpy * tpd,
        }
        total_ticks = steps * dynamic_scales[scale]
        # Acumulador persistente de ticks anuales para invarianza de ritmo (`52xweek` / `13xmonth` == `1xyear`, PFC §15.4)
        ticks_per_year = dynamic_scales["year"]
        prev_pending = max(0, int(self._pending_annual_ticks))
        effective_ticks = prev_pending + total_ticks
        full_years = effective_ticks // ticks_per_year
        new_pending = effective_ticks % ticks_per_year
        rem_ticks = new_pending if full_years > 0 else total_ticks

        # Determinar si se activa mortalidad natural en este avance
        kin = world_server.kinship
        mortality_active = (
            enable_mortality
            if enable_mortality is not None
            else (kin.config.mortality_enabled or scale in ("year", "decade", "century") or full_years >= 1)
        )

        births_count = 0
        deaths_count = 0
        marriages_count = 0
        legacies_processed = 0
        lost_skills_count = 0
        cultural_shifts_count = 0
        discoveries_count = 0
        inventions_count = 0
        iterations_v2_count = 0
        obsoleted_count = 0
        rediscoveries_count = 0
        interrupted = False
        interrupt_reasons: List[str] = []
        hist_event_ids: List[str] = []
        resolved_processes: List[str] = []
        uncertainties: List[str] = []
        promoted_npcs: List[str] = []
        era_deliberations_log: List[Dict[str, Any]] = []
        executed_ticks = 0

        # Determinar siguiente época candidata para comprobar elegibilidad orgánica sin calendario
        next_era_map = {
            "antiquity_100ce": "aethelgard_medieval",
            "aethelgard_medieval": "contemporary_2026",
            "contemporary_2026": "future_2500",
        }
        next_era_target = next_era_map.get(world_server.era_package.era_id)
        was_eligible_before = bool(
            next_era_target and EraTransitionEvaluator.evaluate_transition_readiness(world_server, next_era_target)["eligible"]
        )

        # Pulsos anuales completos (marcamos modo comprimido para evitar hidratación micro innecesaria)
        prev_compressed = bool(getattr(world_server, "_in_compressed_mode", False))
        world_server._in_compressed_mode = True
        try:
            for y_idx in range(full_years):
                step_delta = (ticks_per_year - prev_pending) if (y_idx == 0 and prev_pending > 0) else ticks_per_year
                world_server.chronos.tick += step_delta
                executed_ticks += step_delta
                cur_tick = world_server.chronos.tick
                cur_year = world_server.chronos.calendar_year
                self._annual_pulse_counter += 1
                pulse_year_idx = self._annual_pulse_counter

                yr_stats = self._run_annual_macro_pulse(
                    world_server=world_server,
                    tick=cur_tick,
                    calendar_year=cur_year,
                    mortality_active=mortality_active,
                    rng=rng,
                    year_index=pulse_year_idx,
                    enable_autonomous_science=enable_autonomous_science,
                    pop_baseline=pop_start,
                )
                births_count += yr_stats["births"]
                deaths_count += yr_stats["deaths"]
                marriages_count += yr_stats["marriages"]
                legacies_processed += yr_stats["legacies"]
                lost_skills_count += yr_stats["lost_skills"]
                cultural_shifts_count += yr_stats["cultural_shifts"]
                discoveries_count += yr_stats["discoveries"]
                inventions_count += yr_stats["inventions"]
                iterations_v2_count += yr_stats["iterations"]
                obsoleted_count += yr_stats["obsoleted"]
                rediscoveries_count += yr_stats["rediscoveries"]
                hist_event_ids.extend(yr_stats["event_ids"])

                if next_era_target and (not was_eligible_before) and (yr_stats["inventions"] > 0 or yr_stats["discoveries"] > 0):
                    if EraTransitionEvaluator.evaluate_transition_readiness(world_server, next_era_target)["eligible"]:
                        was_eligible_before = True
                        yr_stats["critical_triggers"].append(
                            f"transicion_epoca_habilitada:{next_era_target}_año_{cur_year}"
                        )
                        scen_mode = getattr(world_server.scenario, "mode", "continuous_evolution")
                        if auto_deliberate_era and scen_mode in ("continuous", "continuous_evolution"):
                            delib_target = next_era_target
                            delib = EraTransitionEvaluator.deliberate_era_transition_autonomously(
                                world_server, delib_target, reason="deliberacion_automatica_evolucion_continua"
                            )
                            era_deliberations_log.append({
                                "year": cur_year,
                                "tick": cur_tick,
                                "target_era_id": delib_target,
                                **delib,
                            })
                            resolved_processes.append(
                                f"deliberacion_epoca:{delib_target}:{delib.get('societal_choice', 'unknown')}"
                            )
                            if delib.get("transitioned"):
                                next_era_target = next_era_map.get(world_server.era_package.era_id)
                                was_eligible_before = False

                if stop_on_critical_event and yr_stats["critical_triggers"]:
                    interrupted = True
                    interrupt_reasons.extend(yr_stats["critical_triggers"])
                    self.total_interrupts += 1
                    break
        finally:
            world_server._in_compressed_mode = prev_compressed

        if interrupted:
            self._pending_annual_ticks = 0
        else:
            self._pending_annual_ticks = new_pending

        # Resto sub-anual (escalas intermedias `day` / `week` / `month`: liquida préstamos/contratos, mercado y clima, PFC §15.1)
        if not interrupted and rem_ticks > 0:
            world_server.chronos.tick += rem_ticks
            executed_ticks += rem_ticks
            cur_sub_tick = world_server.chronos.tick
            for b in kin.deliver_due_births(world_server, cur_sub_tick):
                births_count += 1
                resolved_processes.append(f"parto_completado:{b.get('baby_name', 'recien_nacido')}")
            if hasattr(world_server.chronos, "sync_weather_after_jump"):
                world_server.chronos.sync_weather_after_jump(rem_ticks)
            else:
                world_server.chronos.get_atmospheric_state()
            if hasattr(world_server, "governance"):
                pol_notes = world_server.governance.tick_policies(cur_sub_tick)
                if pol_notes:
                    resolved_processes.extend(f"politica:{n[:60]}" for n in pol_notes[:4])
            if getattr(world_server, "city_market", None) is not None and hasattr(world_server, "step_market_with_climate_and_politics"):
                mk_res = world_server.step_market_with_climate_and_politics(elapsed_ticks=rem_ticks)
                resolved_processes.append(f"mercado_actualizado:{rem_ticks}_ticks")
                if mk_res.get("crisis_event_id"):
                    hist_event_ids.append(mk_res["crisis_event_id"])
            # Liquidar préstamos vencidos en modo sub-anual sin necesitar micro-simulación tick a tick
            tb = getattr(world_server, "agency_toolbox", None)
            if tb is not None and hasattr(tb, "loans"):
                settled_loans = 0
                for ln in tb.loans:
                    if ln.status == "active" and cur_sub_tick >= ln.due_tick:
                        b_ag = world_server.active_agents.get(ln.borrower)
                        l_ag = world_server.active_agents.get(ln.lender)
                        if b_ag and b_ag.sheet.inventory.silver_coins >= ln.repayment_due:
                            b_ag.sheet.inventory.silver_coins = round(b_ag.sheet.inventory.silver_coins - ln.repayment_due, 2)
                            if l_ag:
                                l_ag.sheet.inventory.silver_coins = round(l_ag.sheet.inventory.silver_coins + ln.repayment_due, 2)
                            elif ln.lender == "Tesorería Comunal" and hasattr(world_server, "governance"):
                                world_server.governance.deposit_tithe(ln.repayment_due)
                            ln.status = "repaid"
                        else:
                            ln.status = "defaulted"
                        settled_loans += 1
                if settled_loans:
                    resolved_processes.append(f"prestamos_liquidados:{settled_loans}")
            # Registrar límites e incertidumbres de aproximación comprimida (PFC §15.4)
            unhydrated_cnt = max(0, len(world_server.npcs) - len(world_server.active_agents))
            if unhydrated_cnt > 0:
                uncertainties.append(
                    f"micro_rutinas_resumidas_para_{unhydrated_cnt}_agentes_no_hidratados_en_escala_{scale}"
                )

        # Promoción por relevancia: hidratar hasta 2 protagonistas clave de eventos críticos/innovaciones (PFC §15.3)
        if hasattr(world_server, "world_history") and (interrupted or inventions_count > 0 or legacies_processed > 0):
            wh_ref = world_server.world_history
            for eid in reversed(hist_event_ids[-8:]):
                ev_p = wh_ref.get_event(eid)
                if not ev_p:
                    continue
                for actor in ev_p.participants:
                    if len(promoted_npcs) >= 2:
                        break
                    if actor in world_server.npcs and actor not in world_server.active_agents:
                        if world_server.get_or_create_full_agent(actor) is not None:
                            promoted_npcs.append(actor)
                if len(promoted_npcs) >= 2:
                    break
        if full_years > 0:
            resolved_processes.append(f"pulsos_anuales_completados:{full_years}")
            # Sincronizar estado micro de agentes ya hidratados supervivientes tras salto comprimido (PFC §15.3)
            synced_hydrated = 0
            for aname, ag in list(world_server.active_agents.items()):
                nd = world_server.npcs.get(aname)
                if not nd:
                    continue
                if nd.get("role") and ag.role != nd["role"]:
                    ag.role = nd["role"]
                if nd.get("existential_longing") and hasattr(ag.sheet, "identity"):
                    ag.sheet.identity.existential_longing = nd["existential_longing"]
                pend = float(nd.pop("pending_inheritance_silver", 0.0) or 0.0)
                if pend > 0.0:
                    ag.sheet.inventory.silver_coins = round(ag.sheet.inventory.silver_coins + pend, 2)
                cx = getattr(getattr(ag, "memory", None), "cortex", None)
                if cx is not None and hasattr(cx, "core_memory") and full_years >= 5:
                    cx.core_memory.append(
                        label="world_context",
                        content=f"- Transcurrieron {full_years} años hasta {world_server.chronos.calendar_year} (edad actual: {nd.get('age', '?')}, oficio: {ag.role}).",
                    )
                synced_hydrated += 1
            if synced_hydrated:
                resolved_processes.append(f"agentes_hidratados_sincronizados:{synced_hydrated}")
            unhydrated_cnt = max(0, len(world_server.npcs) - len(world_server.active_agents))
            if unhydrated_cnt > 0 and not uncertainties:
                uncertainties.append(
                    f"demografia_y_comercio_agregados_para_{unhydrated_cnt}_ciudadanos_comprimidos"
                )

        # Mantener coherente el reloj anual interno de KinshipEngine
        kin._last_aged_year = world_server.chronos.year

        executed_years = round(executed_ticks / ticks_per_year, 3)
        end_tick = world_server.chronos.tick
        end_cal_year = world_server.chronos.calendar_year
        pop_end = len(world_server.npcs)
        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)

        self._interval_counter += 1
        interval_id = f"cmp_{start_tick}_{self._interval_counter:04d}"
        summary = (
            f"Compresión {scale} x{steps} ({start_cal_year}->{end_cal_year}, {executed_years:.2f} años): "
            f"población {pop_start}->{pop_end}, +{births_count} nacimientos, -{deaths_count} fallecimientos "
            f"({legacies_processed} legados en 7 capas), {marriages_count} matrimonios, "
            f"+{discoveries_count} materiales, +{inventions_count} invenciones ({iterations_v2_count} iteraciones v2+, "
            f"{obsoleted_count} sustituidas), {lost_skills_count} técnicas perdidas, {cultural_shifts_count} reinterpretaciones."
        )

        # Registrar hito agregado en WorldHistory para trazabilidad macro-histórica
        if (full_years >= 1 or executed_years >= 1.0) and hasattr(world_server, "world_history"):
            ev = world_server.world_history.record_event(
                event_type="demographic_shift",
                tick=end_tick,
                calendar_year=end_cal_year,
                location_id="world",
                region="global",
                action_summary=summary,
                sources=["demographic_census", "simulator_state"],
                duration_ticks=max(1, int(executed_ticks)),
                metadata={
                    "interval_id": interval_id,
                    "scale": scale,
                    "births": births_count,
                    "deaths": deaths_count,
                    "marriages": marriages_count,
                    "population_end": pop_end,
                },
            )
            hist_event_ids.append(ev.event_id)

        log = CompressionIntervalLog(
            interval_id=interval_id,
            scale=scale,
            requested_steps=steps,
            executed_years=executed_years,
            start_tick=start_tick,
            end_tick=end_tick,
            start_calendar_year=start_cal_year,
            end_calendar_year=end_cal_year,
            population_start=pop_start,
            population_end=pop_end,
            births_count=births_count,
            deaths_count=deaths_count,
            marriages_count=marriages_count,
            legacies_processed=legacies_processed,
            lost_skills_count=lost_skills_count,
            cultural_shifts_count=cultural_shifts_count,
            discoveries_count=discoveries_count,
            inventions_count=inventions_count,
            iterations_v2_count=iterations_v2_count,
            obsoleted_count=obsoleted_count,
            rediscoveries_count=rediscoveries_count,
            era_transition_eligible=was_eligible_before,
            interrupted=interrupted,
            interrupt_reasons=interrupt_reasons,
            historical_event_ids=hist_event_ids[-30:],
            resolved_processes=resolved_processes,
            uncertainties=uncertainties,
            promoted_npcs=promoted_npcs,
            elapsed_wall_ms=elapsed_ms,
            summary=summary,
        )
        self.compression_logs.append(log)
        self.total_compressed_years = round(self.total_compressed_years + executed_years, 3)
        self.total_births += births_count
        self.total_deaths += deaths_count
        self.total_marriages += marriages_count

        return {
            "success": True,
            "interval": log.to_dict(),
            "current_calendar_year": end_cal_year,
            "population": pop_end,
            "era_deliberation": era_deliberations_log[-1] if era_deliberations_log else None,
            "era_deliberations": era_deliberations_log,
        }

    def _run_annual_macro_pulse(self, world_server: Any, tick: int, calendar_year: int,
                                mortality_active: bool, rng: random.Random,
                                year_index: int,
                                enable_autonomous_science: bool = True,
                                pop_baseline: int = 20) -> Dict[str, Any]:
        kin = world_server.kinship
        cont = getattr(world_server, "continuity", None)
        wh = getattr(world_server, "world_history", None)

        births = 0
        deaths = 0
        marriages = 0
        legacies = 0
        lost_skills = 0
        cultural_shifts = 0
        discoveries = 0
        inventions = 0
        iterations = 0
        obsoleted = 0
        rediscoveries = 0
        event_ids: List[str] = []
        critical_triggers: List[str] = []

        # 1. Envejecimiento anual + transiciones de etapa vital + variación vocacional autónoma (PFC §12.4)
        era_profs = [
            p.get("name") for p in (getattr(world_server.era_package, "professions", None) or [])
            if isinstance(p, dict) and p.get("name")
        ]
        apprenticeship_req = bool((getattr(world_server.era_package, "social_norms", None) or {}).get("apprenticeship_required", True))
        divergence_prob = 0.28 if apprenticeship_req else 0.42
        all_loc_ids = list(world_server.locations.keys())

        for name, npc in list(world_server.npcs.items()):
            new_age = int(npc.get("age", 30)) + 1
            npc["age"] = new_age
            old_stage = npc.get("life_stage", kin._stage_from_age(max(0, new_age - 1)))
            new_stage = kin._stage_from_age(new_age)
            npc["life_stage"] = new_stage
            if old_stage != new_stage:
                if new_stage == "aprendiz":
                    npc["role"] = f"Aprendiz de {npc.get('inherited_role_potential', 'Oficio Local')}"
                    npc["workplace_id"] = npc.get("parent_workplace_id", npc.get("residence_id"))
                elif new_stage == "adulto":
                    inherited_role = npc.get("inherited_role_potential", npc.get("role", "Ciudadano"))
                    if era_profs and rng.random() < divergence_prob:
                        alt_roles = [r for r in era_profs if r != inherited_role] or era_profs
                        chosen_role = rng.choice(alt_roles)
                        npc["role"] = inherited_role
                        if cont is not None:
                            cont.change_generational_vocation(
                                world_server=world_server,
                                npc_name=name,
                                new_role=chosen_role,
                                reason="vocación autónoma y demanda laboral generacional",
                                tick=tick,
                            )
                        else:
                            npc["role"] = chosen_role
                        # Posible migración a otro bioma/taller al emanciparse
                        if len(all_loc_ids) > 1 and rng.random() < 0.45:
                            new_loc = rng.choice(all_loc_ids)
                            npc["workplace_id"] = new_loc
                            npc["residence_id"] = new_loc
                            npc["current_location"] = new_loc
                        # Cambio voluntario de facción política en la nueva generación (PFC §12.4)
                        gov_ref = getattr(world_server, "governance", None)
                        if cont is not None and gov_ref is not None and rng.random() < 0.32:
                            cur_fac = gov_ref.npc_factions.get(name) or npc.get("faction_id")
                            alt_facs = [fid for fid in (gov_ref.factions_catalog or {}).keys() if fid != cur_fac]
                            if alt_facs:
                                cont.change_political_faction(
                                    world_server, name, rng.choice(alt_facs),
                                    reason="convicción política propia de la nueva generación", tick=tick,
                                )
                        # Venta/cesión voluntaria de propiedad heredada si migró de taller (PFC §12.4)
                        if cont is not None and rng.random() < 0.25:
                            owned_loc = next(
                                (lid for lid, lobj in world_server.locations.items()
                                 if getattr(lobj, "owner_npc", None) == name and lid != npc.get("workplace_id")),
                                None,
                            )
                            if owned_loc:
                                buyer = next((bn for bn in world_server.npcs.keys() if bn != name), None)
                                if buyer:
                                    cont.transfer_or_sell_property(
                                        world_server, name, buyer, owned_loc, price=35.0, tick=tick,
                                        reason="venta voluntaria de propiedad heredada al cambiar de oficio",
                                    )
                    else:
                        npc["role"] = inherited_role
                        npc["workplace_id"] = npc.get("parent_workplace_id", npc.get("residence_id"))
                    # Incorporar jóvenes adultos a una práctica cultural viva o cuestionar una heredada (PFC §12.4)
                    if cont is not None and cont.cultural_practices:
                        active_pr = [p for p in cont.cultural_practices.values() if not p.is_extinct]
                        if active_pr and rng.random() < 0.55:
                            picked_pr = rng.choice(active_pr)
                            if name not in picked_pr.practitioners:
                                picked_pr.practitioners.append(name)
                        elif active_pr and rng.random() < 0.12:
                            q_pr = rng.choice(active_pr)
                            if len(q_pr.practitioners) >= 3:
                                cont.abandon_cultural_tradition(
                                    world_server, name, q_pr.practice_id,
                                    reason="cuestionamiento generacional de antiguas costumbres", tick=tick,
                                )
            # Evolución biográfica de objetivos vitales en hitos de edad (PFC §11.2)
            if cont is not None and new_age in (22, 33, 47) and hasattr(cont, "evolve_npc_life_goals"):
                cont.evolve_npc_life_goals(world_server, name, tick)

        # 2. Mortalidad natural con herencia real en 7 capas (PDF 2 §§12–13)
        if mortality_active:
            for name in list(world_server.npcs.keys()):
                npc = world_server.npcs.get(name)
                if not npc:
                    continue
                age = int(npc.get("age", 30))
                if age < 68:
                    continue
                death_prob = 1.0 if age >= 96 else min(0.65, 0.07 + (age - 68) * 0.025)
                if rng.random() < death_prob:
                    # Ejecutar legado en 7 capas ANTES de retirar al NPC del censo activo
                    if cont is not None:
                        leg_res = cont.process_npc_death_legacy(
                            world_server=world_server,
                            deceased_name=name,
                            tick=tick,
                            cause_of_death="vejez",
                        )
                        if leg_res.get("success"):
                            legacies += 1
                            leg_data = leg_res.get("legacy") or {}
                            layers = leg_data.get("layers") or {}
                            lost_here = (layers.get("cientifica_tecnologica") or {}).get("lost_individual_skills", [])
                            lost_skills += len(lost_here)
                            h_eid = (layers.get("historica") or {}).get("event_id")
                            if h_eid:
                                event_ids.append(h_eid)
                    # Retirar del censo vivo y actualizar viudez en KinshipEngine
                    self._remove_deceased_from_active_world(world_server, name, tick)
                    deaths += 1
                    # Tutela/adopción automática de menores huérfanos si ambos progenitores han fallecido (PFC §12.1)
                    for child_name in list(kin.children_of.get(name, [])):
                        c_npc = world_server.npcs.get(child_name)
                        if not c_npc or int(c_npc.get("age", 30)) >= 16:
                            continue
                        living_parents = [p for p in kin.parents_of.get(child_name, []) if p in world_server.npcs and world_server.npcs[p].get("alive", True)]
                        if not living_parents:
                            # Buscar hermano adulto o miembro de la misma familia o adulto del bioma como tutor
                            c_fam = c_npc.get("family_name") or c_npc.get("family") or ""
                            guardian = next(
                                (an for an, ad in world_server.npcs.items()
                                 if an != child_name and int(ad.get("age", 0)) >= 20 and (ad.get("family_name") or ad.get("family")) == c_fam),
                                next((an for an, ad in world_server.npcs.items() if an != child_name and int(ad.get("age", 0)) >= 22), None),
                            )
                            if guardian:
                                wards = kin.adopted_children_of.setdefault(guardian, [])
                                if child_name not in wards:
                                    wards.append(child_name)
                                c_npc["residence_id"] = world_server.npcs[guardian].get("residence_id", c_npc.get("residence_id"))
                                if wh is not None:
                                    ev_g = wh.record_event(
                                        event_type="family_guardianship",
                                        tick=tick,
                                        calendar_year=calendar_year,
                                        location_id=c_npc.get("residence_id", "world"),
                                        region="global",
                                        action_summary=f"{guardian} asume la tutela y crianza del menor huérfano {child_name} tras el fallecimiento de {name}.",
                                        participants=[guardian, child_name],
                                        participant_roles={guardian: "guardian", child_name: "ward"},
                                        causes=[h_eid] if (cont is not None and leg_res.get("success") and h_eid) else [],
                                    )
                                    event_ids.append(ev_g.event_id)

        # 3. Matrimonios orgánicos no consanguíneos entre adultos solteros (adaptativo en comunidades pequeñas)
        small_colony = len(world_server.npcs) < 28
        min_m_age, max_m_age = (18, 46) if small_colony else (20, 44)
        singles_m = [
            n for n, d in world_server.npcs.items()
            if d.get("gender") == "Masculino" and min_m_age <= int(d.get("age", 30)) <= max_m_age and n not in kin.spouses
        ]
        singles_f = [
            n for n, d in world_server.npcs.items()
            if d.get("gender") == "Femenino" and min_m_age <= int(d.get("age", 30)) <= max_m_age and n not in kin.spouses
        ]
        rng.shuffle(singles_m)
        rng.shuffle(singles_f)
        max_new_marriages = max(1, min(4, len(singles_m) // 5 + 1))
        marriage_prob = 0.72 if small_colony else 0.45
        for ma in singles_m[:max_new_marriages]:
            if not singles_f:
                break
            partner = None
            for fe in singles_f:
                rel = kin.get_relationship(ma, fe, world_server.npcs)
                if rel["code"] not in CLOSE_BLOOD_CODES:
                    partner = fe
                    break
            if partner and rng.random() < marriage_prob:
                singles_f.remove(partner)
                loc_id = world_server.npcs[ma].get("residence_id", next(iter(world_server.locations.keys())))
                kin._link_spouses_raw(ma, partner, tick=tick, location_id=loc_id)
                world_server.npcs[ma]["marital_status"] = "casado"
                world_server.npcs[ma]["spouse_name"] = partner
                world_server.npcs[partner]["marital_status"] = "casado"
                world_server.npcs[partner]["spouse_name"] = ma
                marriages += 1
                if wh is not None and marriages <= 2:
                    ev_m = wh.record_event(
                        event_type="marriage",
                        tick=tick,
                        calendar_year=calendar_year,
                        location_id=loc_id,
                        region="global",
                        action_summary=(
                            f"Alianza matrimonial entre {ma} ({world_server.npcs[ma].get('family_name') or world_server.npcs[ma].get('family', 'Comunidad')}) "
                            f"y {partner} ({world_server.npcs[partner].get('family_name') or world_server.npcs[partner].get('family', 'Comunidad')})."
                        ),
                        participants=[ma, partner],
                        participant_roles={ma: "spouse", partner: "spouse"},
                    )
                    event_ids.append(ev_m.event_id)

        # 4. Nacimientos orgánicos en parejas casadas (manteniendo la población viable en siglos)
        seen_pairs = set()
        pop_cap = max(40, int(kin.config.max_population))
        for a, b in list(kin.spouses.items()):
            pair = tuple(sorted((a, b)))
            if pair in seen_pairs or len(world_server.npcs) >= pop_cap:
                continue
            seen_pairs.add(pair)
            na = world_server.npcs.get(a)
            nb = world_server.npcs.get(b)
            if not na or not nb:
                continue
            # Identificar madre y padre (o progenitor A/B si el escenario no define género binario)
            mother, father = (a, b) if na.get("gender") == "Femenino" else (b, a)
            m_dict = world_server.npcs[mother]
            f_dict = world_server.npcs[father]
            m_age = int(m_dict.get("age", 30))
            if not ((18 if small_colony else 20) <= m_age <= (44 if small_colony else 42)):
                continue
            existing_kids = len(kin.get_children(mother))
            if existing_kids >= (5 if small_colony else 4):
                continue
            birth_prob = (0.36 if existing_kids < 3 else 0.18) if small_colony else (0.24 if existing_kids < 2 else 0.11)
            if rng.random() < birth_prob:
                child_name = self._spawn_compressed_child(world_server, mother, father, tick, rng)
                if child_name:
                    births += 1
                    if wh is not None and births <= 2:
                        ev = wh.record_event(
                            event_type="birth",
                            tick=tick,
                            calendar_year=calendar_year,
                            location_id=m_dict.get("residence_id", "world"),
                            region="global",
                            action_summary=f"Nace {child_name}, descendiente de {mother} y {father} ({m_dict.get('family', 'Comunidad')}).",
                            participants=[mother, father, child_name],
                        )
                        event_ids.append(ev.event_id)

        # 4b. Inmigración / asentamiento orgánico desde sociedades vecinas cuando una comunidad pequeña
        # corre riesgo de extinción demográfica (garantiza continuidad secular en eras compactas)
        min_viable_pop = max(8, min(16, pop_baseline))
        young_adults = sum(1 for d in world_server.npcs.values() if 18 <= int(d.get("age", 30)) <= 42)
        if mortality_active and (len(world_server.npcs) < min_viable_pop or young_adults < 4):
            needed = max(1, min(3, min_viable_pop - len(world_server.npcs) + (2 if young_adults < 4 else 0)))
            settled_names: List[str] = []
            for _ in range(needed):
                m_cnt = sum(1 for d in world_server.npcs.values() if d.get("gender") == "Masculino" and 18 <= int(d.get("age", 30)) <= 44)
                f_cnt = sum(1 for d in world_server.npcs.values() if d.get("gender") == "Femenino" and 18 <= int(d.get("age", 30)) <= 44)
                pref_gender = "Femenino" if f_cnt <= m_cnt else "Masculino"
                settler = self._spawn_regional_settler(world_server, tick, rng, pref_gender)
                if settler:
                    settled_names.append(settler)
            if settled_names and wh is not None and year_index % 5 == 0:
                ev = wh.record_event(
                    event_type="demographic_shift",
                    tick=tick,
                    calendar_year=calendar_year,
                    location_id="world",
                    region="global",
                    action_summary=(
                        f"Llegada de colonos/migrantes desde comunidades vecinas ({', '.join(settled_names)}), "
                        f"reforzando el relevo generacional de {world_server.era_package.name}."
                    ),
                    participants=settled_names,
                )
                event_ids.append(ev.event_id)

        # 5. Acoplamiento demográfico-económico anual con densidad laboral por oficios (PFC §12.5)
        mkt = getattr(world_server, "city_market", None)
        if mkt is not None and hasattr(mkt, "simulate_consumption_and_replenishment"):
            distinct_roles = len({str(d.get("role", "")).strip().lower() for d in world_server.npcs.values() if d.get("role")})
            labor_factor = min(1.15, max(0.55, distinct_roles / max(4.0, min(12.0, float(pop_baseline) * 0.4))))
            pop_scale = round(max(0.25, min(3.0, (len(world_server.npcs) / max(1.0, float(pop_baseline))) / labor_factor)), 3)
            mkt.simulate_consumption_and_replenishment(
                elapsed_ticks=int(getattr(world_server.chronos, "ticks_per_day", 96)),
                tariff_rate=world_server.governance.caravan_tariff_rate if hasattr(world_server, "governance") else 0.05,
                flour_subsidy=world_server.governance.flour_subsidy_active if hasattr(world_server, "governance") else False,
                price_cap_multiplier=world_server.governance.price_cap_multiplier if hasattr(world_server, "governance") else 3.5,
                ticks_per_day=int(getattr(world_server.chronos, "ticks_per_day", 96)),
                population_scale=pop_scale,
            )

        if hasattr(world_server, "multi_society") and year_index % 5 == 0:
            world_server.multi_society.step_inter_society_cycle(world_server=world_server, years=5, tick=tick)
            if hasattr(world_server.multi_society, "sync_society_with_world"):
                world_server.multi_society.sync_society_with_world(world_server)
        if getattr(world_server, "era_coexistence", None) and world_server.era_coexistence.get("active"):
            from core.services.era_world_service import advance_era_coexistence
            advance_era_coexistence(world_server, years=1)
        if cont is not None and year_index % 25 == 0:
            gen_num = max(2, 1 + (year_index // 25))
            recent_ctx_ids = wh.find_recent_events_by_type(
                ["invention", "economic_crisis", "era_transition", "demographic_shift", "political_law"],
                limit=2,
            ) if (wh is not None and hasattr(wh, "find_recent_events_by_type")) else []
            ctx_note = ""
            if recent_ctx_ids and wh is not None:
                ev_ctx = wh.get_event(recent_ctx_ids[-1])
                if ev_ctx:
                    ctx_note = f" bajo el influjo de '{ev_ctx.action_summary[:64]}'"
            for pid, pr in list(cont.cultural_practices.items()):
                if not pr.is_extinct:
                    new_m = f"{pr.original_meaning} (reinterpretado en generación {gen_num}, año {calendar_year}{ctx_note})"
                    if cont.reinterpret_practice(
                        pid, new_m, generation=gen_num, tick=tick, world_history=wh,
                        calendar_year=calendar_year, cause_event_ids=recent_ctx_ids,
                    ):
                        cultural_shifts += 1
            if hasattr(cont, "evolve_institutions_cycle"):
                cont.evolve_institutions_cycle(world_server, tick=tick, calendar_year=calendar_year)
            # Monumentos físicos duraderos (§13.1), memorias en conflicto (§14.1) y génesis cultural emergente (§14.2)
            tpy_gen = max(1, int(getattr(world_server.chronos, "ticks_per_day", 96)) * int(getattr(world_server.chronos, "days_per_year", 365)))
            for m_rec in cont.monuments.values():
                if (tick - int(m_rec.created_tick)) >= tpy_gen * 50:
                    m_rec.author_known = False
            hub_loc_id = next(iter(world_server.locations.keys()), "world")
            if recent_ctx_ids and wh is not None:
                anchor_eid = recent_ctx_ids[-1]
                anchor_ev = wh.get_event(anchor_eid)
                if anchor_ev is not None:
                    # 1. Monumento conmemorativo de la generación (§13.1)
                    if hasattr(cont, "erect_monument"):
                        cont.erect_monument(
                            world_server=world_server,
                            name=f"Hito Memorial de la Generación {gen_num} (Año {calendar_year})",
                            location_id=hub_loc_id,
                            dedicated_to=anchor_ev.participants[0] if anchor_ev.participants else world_server.scenario.name,
                            inscription=f"En memoria del hito {anchor_ev.event_type} ({anchor_ev.calendar_year}): {anchor_ev.action_summary[:95]}",
                            tick=tick,
                            origin_event_id=anchor_eid,
                        )
                    # 2. Relato familiar/comunitario en conflicto con el archivo oficial (§14.1)
                    if hasattr(cont, "record_conflicting_family_narrative"):
                        sample_fam = next(
                            (d.get("family_name") or d.get("family") for d in world_server.npcs.values() if d.get("family_name") or d.get("family")),
                            "Memoria Popular",
                        )
                        cont.record_conflicting_family_narrative(
                            world_server=world_server,
                            family_or_group=sample_fam,
                            event_id=anchor_eid,
                            claim=(
                                f"La tradición oral de {sample_fam} sostiene que el mérito real tras '{anchor_ev.action_summary[:70]}' "
                                f"fue omitido en las actas oficiales de la época."
                            ),
                            tick=tick,
                            stance="disputed_credit",
                            conflicts_with="official_archive",
                        )
                    # 3. Nacimiento de una práctica cultural NUEVA por hito emergente (§14.2)
                    if hasattr(cont, "birth_emergent_cultural_practice") and len(cont.cultural_practices) < 12:
                        cont.birth_emergent_cultural_practice(
                            world_server=world_server,
                            name=f"Conmemoración Generacional de {anchor_ev.event_type.replace('_', ' ').title()} ({calendar_year})",
                            original_meaning=f"Rito colectivo nacido tras '{anchor_ev.action_summary[:75]}'",
                            tick=tick,
                            trigger_event_id=anchor_eid,
                            region=anchor_ev.region,
                        )
                        cultural_shifts += 1

        # 5b. Ciencia e invención abierta autónoma de la generación viva (cada 3 años en compresión)
        if (
            enable_autonomous_science
            and year_index % 3 == 0
            and hasattr(world_server, "simulation")
            and hasattr(world_server.simulation, "science_driver")
            and world_server.simulation.science_driver.regime != "control"
        ):
            sci_pulse = world_server.simulation.science_driver.run_compressed_generation_pulse(
                world_server=world_server, tick=tick, rng=rng
            )
            discoveries += sci_pulse.get("discoveries", 0)
            inventions += sci_pulse.get("inventions", 0)
            iterations += sci_pulse.get("iterations", 0)
            obsoleted += sci_pulse.get("obsoleted", 0)
            rediscoveries += sci_pulse.get("rediscoveries", 0)

        # 6. Evaluar disparadores de interrupción crítica (PDF 2 §5) — umbral relativo a la población inicial
        if lost_skills >= 3:
            critical_triggers.append(f"perdida_critica_conocimiento:{lost_skills}_tecnicas_año_{calendar_year}")
        crisis_floor = max(4, min(12, int(pop_baseline * 0.55)))
        if len(world_server.npcs) < crisis_floor and len(world_server.npcs) < pop_baseline:
            critical_triggers.append(f"crisis_demografica:poblacion_{len(world_server.npcs)}_año_{calendar_year}")

        return {
            "births": births,
            "deaths": deaths,
            "marriages": marriages,
            "legacies": legacies,
            "lost_skills": lost_skills,
            "cultural_shifts": cultural_shifts,
            "discoveries": discoveries,
            "inventions": inventions,
            "iterations": iterations,
            "obsoleted": obsoleted,
            "rediscoveries": rediscoveries,
            "event_ids": event_ids,
            "critical_triggers": critical_triggers,
        }

    @staticmethod
    def _remove_deceased_from_active_world(world_server: Any, npc_name: str, tick: int):
        kin = world_server.kinship
        world_server.npcs.pop(npc_name, None)
        world_server.active_agents.pop(npc_name, None)
        if npc_name in kin.dynamic_npcs:
            old_d = kin.dynamic_npcs[npc_name]
            # Compactar registro de fallecido para mantener SQLite liviano en horizontes de siglos
            kin.dynamic_npcs[npc_name] = {
                "name": npc_name,
                "family": old_d.get("family", ""),
                "gender": old_d.get("gender", ""),
                "role": old_d.get("role", ""),
                "origin": old_d.get("origin", "born_in_multiscale"),
                "born_tick": old_d.get("born_tick", 0),
                "died_tick": tick,
                "alive": False,
            }
        kin.deceased_npcs.setdefault(
            npc_name,
            {"name": npc_name, "died_tick": tick, "cause": "vejez"},
        )
        for loc in world_server.locations.values():
            if npc_name in loc.occupants:
                loc.occupants.remove(npc_name)
        sp = kin.spouses.pop(npc_name, None)
        if sp:
            kin.spouses.pop(sp, None)
            if sp in world_server.npcs:
                world_server.npcs[sp]["marital_status"] = "viudo"
                world_server.npcs[sp]["spouse_name"] = None
            for m in reversed(kin.marriages):
                if m.status == "active" and {m.spouse_a, m.spouse_b} == {npc_name, sp}:
                    m.status = "widowed"
                    m.ended_tick = tick
                    m.end_reason = f"Fallecimiento de {npc_name}"
                    break

    @staticmethod
    def _spawn_regional_settler(world_server: Any, tick: int, rng: random.Random, gender: str) -> Optional[str]:
        """Incorpora un colono joven desde sociedades vecinas (`MultiSocietyEngine`) o hinterland regional."""
        kin = world_server.kinship
        loc_ids = list(world_server.locations.keys())
        if not loc_ids:
            return None
        home_id = rng.choice(loc_ids)
        work_id = rng.choice(loc_ids)
        taken = set(world_server.npcs.keys()) | set(kin.deceased_npcs.keys())
        name = kin._pick_unique_baby_name(gender, taken)

        ms = getattr(world_server, "multi_society", None)
        origin_soc = "Región Vecina"
        if ms and getattr(ms, "societies", None):
            soc_names = [s.name for s in ms.societies.values()]
            if soc_names:
                origin_soc = rng.choice(soc_names)

        era_profs = [p.get("name") for p in (getattr(world_server.era_package, "professions", None) or []) if p.get("name")]
        roles_pool = era_profs if era_profs else ["Artesano Viajero", "Comerciante", "Investigador", "Especialista Local"]
        role = rng.choice(roles_pool)
        age = rng.randint(21, 29)
        family_name = f"Casa de {origin_soc.split()[0]}"

        settler_npc = {
            "name": name,
            "family": family_name,
            "family_name": family_name,
            "age": age,
            "gender": gender,
            "role": role,
            "inherited_role_potential": role,
            "residence_id": home_id,
            "workplace_id": work_id,
            "parent_workplace_id": work_id,
            "current_location": home_id,
            "hobby": "Explorar técnicas locales y comercio",
            "pad": {"pleasure": 0.30, "arousal": 0.25, "dominance": 0.25},
            "values": ["Cooperación", "Oficio"],
            "dialogue_tone": "Pragmático y curioso",
            "existential_longing": f"Prosperar tras migrar desde {origin_soc}",
            "shift_type": "diurnal",
            "life_stage": "adulto",
            "marital_status": "soltero",
            "spouse_name": None,
            "alive": True,
            "origin": f"settler_from_{origin_soc}",
            "born_tick": tick,
        }
        world_server.npcs[name] = settler_npc
        kin.dynamic_npcs[name] = settler_npc
        loc = world_server.locations.get(home_id)
        if loc and name not in loc.occupants:
            loc.occupants.append(name)
        if hasattr(world_server, "governance"):
            w_loc = world_server.locations.get(work_id)
            biome = w_loc.region if w_loc else "valle"
            settler_npc["faction_id"] = world_server.governance.get_faction(name, role, biome)
        return name

    @staticmethod
    def _spawn_compressed_child(world_server: Any, mother: str, father: str, tick: int, rng: random.Random) -> Optional[str]:
        kin = world_server.kinship
        m_npc = world_server.npcs.get(mother)
        f_npc = world_server.npcs.get(father)
        if not m_npc or not f_npc:
            return None
        gender = "Femenino" if rng.random() < 0.5 else "Masculino"
        child_name = kin._pick_unique_baby_name(gender, set(world_server.npcs.keys()) | set(kin.deceased_npcs.keys()))
        family_name = m_npc.get("family_name") or m_npc.get("family") or f_npc.get("family_name") or f_npc.get("family") or f"Familia {mother}"
        home_id = m_npc.get("residence_id") or next(iter(world_server.locations.keys()))
        parent_work_id = m_npc.get("workplace_id") or f_npc.get("workplace_id") or home_id
        inherited_role = f_npc.get("role") or m_npc.get("role") or "Artesano"

        new_npc = {
            "name": child_name,
            "family": family_name,
            "family_name": family_name,
            "age": 0,
            "gender": gender,
            "role": f"Infante de {family_name}",
            "inherited_role_potential": inherited_role,
            "residence_id": home_id,
            "workplace_id": home_id,
            "parent_workplace_id": parent_work_id,
            "current_location": home_id,
            "hobby": m_npc.get("hobby") or "Aprender relatos familiares",
            "pad": {"pleasure": 0.35, "arousal": 0.25, "dominance": 0.20},
            "values": list(dict.fromkeys((m_npc.get("values") or ["Familia"])[:1] + (f_npc.get("values") or ["Oficio"])[:1])),
            "dialogue_tone": "Curioso y en crecimiento",
            "existential_longing": f"Forjar su propio camino a partir del legado de {mother} y {father}",
            "shift_type": "diurnal",
            "life_stage": "infante",
            "marital_status": "soltero",
            "spouse_name": None,
            "origin": "born_in_multiscale",
            "born_tick": tick,
            "birth_parents": [mother, father],
        }
        world_server.npcs[child_name] = new_npc
        kin.dynamic_npcs[child_name] = new_npc
        loc = world_server.locations.get(home_id)
        if loc and child_name not in loc.occupants:
            loc.occupants.append(child_name)
        if hasattr(world_server, "governance"):
            w_loc = world_server.locations.get(parent_work_id)
            biome = w_loc.region if w_loc else "valle"
            new_npc["faction_id"] = world_server.governance.get_faction(child_name, inherited_role, biome)
        kin._add_parent_child(mother, child_name)
        kin._add_parent_child(father, child_name)
        return child_name

    def get_summary(self) -> Dict[str, Any]:
        return {
            "active_scale": self.active_scale,
            "total_compressed_years": self.total_compressed_years,
            "total_births": self.total_births,
            "total_deaths": self.total_deaths,
            "total_marriages": self.total_marriages,
            "total_interrupts": self.total_interrupts,
            "intervals_count": len(self.compression_logs),
            "recent_intervals": [l.to_dict() for l in self.compression_logs[-10:]],
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "active_scale": self.active_scale,
            "total_compressed_years": self.total_compressed_years,
            "total_births": self.total_births,
            "total_deaths": self.total_deaths,
            "total_marriages": self.total_marriages,
            "total_interrupts": self.total_interrupts,
            "_interval_counter": self._interval_counter,
            "_pending_annual_ticks": self._pending_annual_ticks,
            "_annual_pulse_counter": self._annual_pulse_counter,
            "compression_logs": [l.to_dict() for l in self.compression_logs[-100:]],
        }

    def load_dict(self, data: Dict[str, Any]):
        if not isinstance(data, dict):
            return
        self.active_scale = data.get("active_scale", "tick")
        self.total_compressed_years = float(data.get("total_compressed_years", 0.0))
        self.total_births = int(data.get("total_births", 0))
        self.total_deaths = int(data.get("total_deaths", 0))
        self.total_marriages = int(data.get("total_marriages", 0))
        self.total_interrupts = int(data.get("total_interrupts", 0))
        self._interval_counter = int(data.get("_interval_counter", 0))
        self._pending_annual_ticks = int(data.get("_pending_annual_ticks", 0))
        self._annual_pulse_counter = int(data.get("_annual_pulse_counter", 0))
        self.compression_logs = [
            CompressionIntervalLog(**item) for item in data.get("compression_logs", [])
        ]
