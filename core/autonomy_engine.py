"""
Motor de Autonomía Orientada a Metas y Utilidad (Utility AI + GOAP + HTN) — core/autonomy_engine.py.
Sustituye las tablas horarias rígidas por evaluación dinámica de utilidad multi-criterio:
  1. Homeostasis biológica (energía, necesidad social, curiosidad, impulso de autonomía).
  2. Estado afectivo PAD y presión climática (refugio ante tormentas/ventiscas).
  3. Economía gremial (Monedas de Plata disponibles y escasez del mercado).
  4. Resonancia con Atractores Narrativos (NarrativeFieldManager).
  5. Plan jerárquico activo (AutoCurriculum HTN) para agentes despiertos o con meta explícita.
  6. Sesgo circadiano suave (diurno/nocturno) que modula, sin imponer mecánicamente, la decisión.
"""
from dataclasses import dataclass, field
from typing import Any, Dict, Optional

from core.spatial_topology import SpatialTopologyNetwork


ATTRACTOR_LOCATION_MAP = {
    "attr_feria_oakhaven": "plaza_valle",
    "attr_puerta_cantera": "cantera_frente",
    "attr_asamblea_roble": "taberna_el_roble",
}

SEVERE_WEATHERS = {"tormenta", "nieve", "viento_fuerte"}


@dataclass
class UtilityDecision:
    """Veredicto auditable del planificador de utilidad GOAP para un NPC en un tick."""
    npc_name: str
    selected_goal: str          # 'REST_AT_HOME', 'WORK_CRAFT', 'SOCIALIZE_LEISURE', 'SEEK_SHELTER', 'INVESTIGATE_ATTRACTOR', 'EXECUTE_HTN_STEP'
    target_location_id: str
    utility_score: float
    rationale: str
    all_scores: Dict[str, float] = field(default_factory=dict)


class UtilityGOAPPlanner:
    """Evalúa utilidades competitivas para dotar de agencia divergente a los 205 NPCs."""

    @classmethod
    def choose_action(cls,
                      npc_dict: Dict[str, Any],
                      hour: int,
                      biome_weather_id: str,
                      leisure_spot_id: str,
                      refuge_spot_id: str,
                      valid_location_ids: set,
                      agent_obj: Optional[Any] = None,
                      narrative_fields: Optional[Any] = None) -> UtilityDecision:
        name = npc_dict.get("name", "Habitante")
        res_id = npc_dict.get("residence_id", "plaza_valle")
        work_id = npc_dict.get("workplace_id", "plaza_valle")
        shift = npc_dict.get("shift_type", "diurnal")

        # Extraer variables homeostáticas y económicas (reales del agente si está instanciado, o estimadas en Tier 2)
        if agent_obj is not None:
            energy = agent_obj.drives.energy
            social_need = agent_obj.drives.social_need
            curiosity = agent_obj.drives.curiosity
            autonomy_drive = agent_obj.drives.autonomy_drive
            autonomy_unlocked = agent_obj.autonomy_unlocked
            silver_coins = agent_obj.sheet.inventory.silver_coins
            arousal = agent_obj.sheet.emotions.current_pad.arousal
        else:
            pad = npc_dict.get("pad", {})
            arousal = pad.get("arousal", 0.3)
            # Estimación circadiana ligera para NPCs en Tier 2 aún no hidratados
            is_rest_h = (22 <= hour or hour < 6) if shift == "diurnal" else (6 <= hour < 14)
            energy = 0.28 if is_rest_h else 0.72
            social_need = 0.35 if (13 <= hour < 15 or 19 <= hour < 22) else 0.65
            curiosity = 0.45
            autonomy_drive = 0.40
            autonomy_unlocked = False
            silver_coins = 25.0

        # Sesgos circadianos suaves según turno
        if shift == "nocturnal":
            in_rest_window = 6 <= hour < 14
            in_work_window = (hour >= 17 or hour < 6)
            in_social_window = 14 <= hour < 17
        else:
            in_rest_window = (hour >= 22 or hour < 6)
            in_work_window = (7 <= hour < 13) or (15 <= hour < 19)
            in_social_window = (13 <= hour < 15) or (19 <= hour < 22)

        scores: Dict[str, float] = {}
        targets: Dict[str, str] = {}
        rationales: Dict[str, str] = {}

        # 1. REST_AT_HOME: fatiga física + hora de reposo
        fatigue = 1.0 - energy
        rest_score = (fatigue * 0.75) + (0.45 if in_rest_window else 0.05) + (0.10 if arousal < 0.25 else 0.0)
        scores["REST_AT_HOME"] = round(min(1.2, rest_score), 3)
        targets["REST_AT_HOME"] = res_id
        rationales["REST_AT_HOME"] = f"Energía={energy:.2f}, ventana_reposo={in_rest_window}"

        # 2. WORK_CRAFT: necesidad económica + jornada laboral
        economic_pressure = 0.35 if silver_coins < 15.0 else (0.15 if silver_coins < 35.0 else 0.05)
        work_score = (0.58 if in_work_window else 0.12) + economic_pressure + (0.15 * energy)
        if in_rest_window and energy < 0.45:
            work_score *= 0.35
        scores["WORK_CRAFT"] = round(work_score, 3)
        targets["WORK_CRAFT"] = work_id
        rationales["WORK_CRAFT"] = f"Jornada={in_work_window}, plata={silver_coins:.1f} MP"

        # 3. SOCIALIZE_LEISURE: déficit social + franja de tertulia/almuerzo
        social_deficit = 1.0 - social_need
        soc_score = (social_deficit * 0.55) + (0.42 if in_social_window else 0.08)
        if in_rest_window:
            soc_score *= 0.25
        scores["SOCIALIZE_LEISURE"] = round(soc_score, 3)
        targets["SOCIALIZE_LEISURE"] = leisure_spot_id if leisure_spot_id in valid_location_ids else res_id
        rationales["SOCIALIZE_LEISURE"] = f"Déficit social={social_deficit:.2f}, ocio={in_social_window}"

        # 4. SEEK_SHELTER: prioridad alta bajo temporal severo
        is_severe = biome_weather_id in SEVERE_WEATHERS
        shelter_score = (0.88 if is_severe else 0.02)
        if in_rest_window and is_severe:
            shelter_score = 0.75  # Preferir casa propia si ya es hora de dormir
        scores["SEEK_SHELTER"] = round(shelter_score, 3)
        targets["SEEK_SHELTER"] = refuge_spot_id if refuge_spot_id in valid_location_ids else res_id
        rationales["SEEK_SHELTER"] = f"Clima local='{biome_weather_id}'"

        # 5. INVESTIGATE_ATTRACTOR: impulsado por curiosidad, autonomía y resonancia narrativa
        attr_score = 0.05
        attr_target = leisure_spot_id
        attr_reason = "Sin atractor resonante"
        if agent_obj is not None and narrative_fields is not None:
            resonances = narrative_fields.evaluate_resonance(agent_obj)
            if resonances:
                top_attr = resonances[0]
                mapped_loc = ATTRACTOR_LOCATION_MAP.get(top_attr["attractor_id"], "plaza_valle")
                if mapped_loc in valid_location_ids:
                    attr_boost = 0.32 if autonomy_unlocked else 0.0
                    attr_score = (top_attr["resonance_score"] * 0.55) + (curiosity * 0.30) + (autonomy_drive * 0.15) + attr_boost
                    if in_rest_window and energy < 0.35:
                        attr_score *= 0.4
                    attr_target = mapped_loc
                    attr_reason = f"Atractor '{top_attr['title']}' (resonancia={top_attr['resonance_score']:.2f})"
        scores["INVESTIGATE_ATTRACTOR"] = round(attr_score, 3)
        targets["INVESTIGATE_ATTRACTOR"] = attr_target
        rationales["INVESTIGATE_ATTRACTOR"] = attr_reason

        # 6. EXECUTE_HTN_STEP: si el agente posee un plan jerárquico activo con destino válido
        htn_score = 0.0
        htn_target = work_id
        htn_reason = "Sin acción HTN de desplazamiento"
        if agent_obj is not None and getattr(agent_obj.sheet.planner, "active_plan", None):
            next_act = agent_obj.sheet.planner.active_plan.next_action()
            if next_act and next_act.target in valid_location_ids:
                htn_score = (0.78 if autonomy_unlocked else 0.45) + (0.15 * curiosity)
                if energy < 0.25:
                    htn_score *= 0.4
                htn_target = next_act.target
                htn_reason = f"HTN: {next_act.description}"
        scores["EXECUTE_HTN_STEP"] = round(htn_score, 3)
        targets["EXECUTE_HTN_STEP"] = htn_target
        rationales["EXECUTE_HTN_STEP"] = htn_reason

        best_goal = max(scores.keys(), key=lambda g: scores[g])
        return UtilityDecision(
            npc_name=name,
            selected_goal=best_goal,
            target_location_id=targets[best_goal],
            utility_score=scores[best_goal],
            rationale=rationales[best_goal],
            all_scores=scores,
        )

    @classmethod
    def compute_cog_lod_distance(cls, npc_loc_id: str, npc_biome: str,
                                 player_loc_id: str, player_biome: str) -> float:
        """
        Estima la distancia cognitiva (en metros virtuales) entre el NPC y el foco del jugador
        para alimentar CognitiveLODManager (Tier 1 <= 30m, Tier 2 <= 100m, Tier 3 > 100m).
        """
        if npc_loc_id == player_loc_id:
            return 5.0
        if npc_biome == player_biome:
            return 22.0
        if npc_biome in SpatialTopologyNetwork.get_adjacent_biomes(player_biome):
            return 65.0
        return 180.0
