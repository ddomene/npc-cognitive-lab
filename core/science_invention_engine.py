"""
Motor de Ciencia, Invención Composable y Validación Física Determinista
(`core/science_invention_engine.py`) — v2 Bloque 3.

Implementa el Documento Conceptual *Ciencia, invención y evolución tecnológica autónomas* (§§1–17):
  - Separación rigurosa de 3 capas: Realidad física del mundo (`PhysicalWorldModel`),
    conocimiento/hipótesis individuales de los NPCs y conocimiento institucional.
  - Representación composable de materiales (con propiedades medibles), fuentes de energía,
    mecanismos con puertos tipados de entrada/salida y procesos físicos.
  - Ciclo de investigación científica de 8 fases (observación -> pregunta -> hipótesis competidoras
    -> diseño -> prueba -> repetición -> revisión -> comunicación), permitiendo teorías erróneas
    hasta que la evidencia experimental las refuta.
  - Ciclo de invención e innovación funcional (`concept -> prototype -> validated -> reproducible
    -> industrializable -> diffused -> obsolete`) con validador determinista independiente del LLM,
    integración real con `SkillLibrary`, `ResourceMarket` y `GenerationalContinuityEngine`.
"""
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional, Set, Tuple
import math
import zlib

from memory.skill_library import ExecutableSkill, SkillStep
from core.resource_market import MarketCommodity

MATURITY_STATES = (
    "concept",
    "prototype",
    "validated",
    "reproducible",
    "industrializable",
    "diffused",
    "obsolete",
)

EPISTEMIC_LEVELS = (
    "heard_of",
    "claims_to_know",
    "performed_once",
    "reproducible_mastery",
)


@dataclass
class MaterialSpec:
    """Material físico con propiedades cuantitativas medibles (no etiquetas narrativas)."""
    material_id: str
    name: str
    hardness: float                 # 0.0 a 10.0 (escala tipo Mohs)
    brittleness: float              # 0.0 (dúctil) a 1.0 (muy frágil)
    density: float                  # g/cm³ aproximada
    elasticity: float               # 0.0 a 1.0
    thermal_resistance_c: float     # Temperatura máxima operativa en °C antes de fallo
    conductivity: float             # 0.0 (aislante) a 1.0 (conductor)
    corrosion_resistance: float     # 0.0 a 1.0
    processing_cost: float          # Coste base en unidades monetarias de la época
    defect_rate: float = 0.12       # Probabilidad base de rotura/defecto en fabricación
    composition: Dict[str, float] = field(default_factory=dict)
    discovered_by: Optional[str] = None
    discovered_tick: int = 0
    is_emergent: bool = False


@dataclass
class EnergySourceSpec:
    """Fuente de energía modelada con consumo, potencia, eficiencia y temperatura máxima."""
    source_id: str
    name: str
    energy_type: str                # thermal, mechanical, hydraulic, chemical, electrical
    fuel_consumed: str
    power_output: float             # Unidades de potencia
    efficiency: float               # 0.0 a 1.0 (invariante física: nunca > 1.0)
    max_duration_ticks: int
    max_temp_c: float = 100.0
    restrictions: List[str] = field(default_factory=list)


@dataclass
class MechanismSpec:
    """Componente mecánico/térmico/eléctrico composable con puertos tipados de entrada y salida."""
    mechanism_id: str
    name: str
    input_ports: List[str]          # p. ej. ["thermal", "material"] o ["mechanical"]
    output_ports: List[str]         # p. ej. ["heated_material"] o ["rotational_motion"]
    efficiency: float               # 0.0 a 1.0
    max_load: float
    thermal_limit_c: float
    wear_rate: float                # Desgaste por ciclo
    base_cost: float


@dataclass
class ExperimentTrial:
    """Resultado auditable de un experimento controlado ejecutado por el motor determinista."""
    trial_id: str
    experimenter_npc: str
    tick: int
    hypothesis_id: Optional[str]
    variables: Dict[str, Any]
    predicted: Dict[str, Any]
    observed: Dict[str, Any]
    passed: bool
    discrepancy_score: float
    notes: str = ""


@dataclass
class HypothesisRecord:
    """Hipótesis falsable propuesta por un NPC (puede ser correcta o errónea)."""
    hypothesis_id: str
    investigation_id: str
    author_npc: str
    statement: str
    predicted_property: str         # p. ej. "thermal_resistance_c", "defect_rate", "efficiency"
    predicted_direction: str        # "increase" | "decrease" | "threshold_gt" | "threshold_lt"
    predicted_target_value: float
    test_variables: Dict[str, Any]
    confidence: float = 0.50
    status: str = "untested"        # untested | supported | falsified | revised
    trial_ids: List[str] = field(default_factory=list)
    created_tick: int = 0


@dataclass
class ScientificInvestigation:
    """Ciclo completo de investigación científica de 8 fases (PDF 1 §4)."""
    investigation_id: str
    lead_npc: str
    location_id: str
    observation: str
    question: str
    current_phase: str = "observation"   # observation, question, hypothesis, design, trial, replication, revision, communication
    hypothesis_ids: List[str] = field(default_factory=list)
    trial_ids: List[str] = field(default_factory=list)
    replicated_by: List[str] = field(default_factory=list)
    outcome_summary: str = ""
    resulting_material_id: Optional[str] = None
    resulting_tech_id: Optional[str] = None
    causal_event_ids: List[str] = field(default_factory=list)
    created_tick: int = 0


@dataclass
class TechnologyRecord:
    """Ficha tecnológica estructurada completa (PDF 1 Tabla §7 y ciclo §7.1)."""
    tech_id: str
    name: str
    description: str
    inventor_npc: str
    created_tick: int
    location_id: str
    problem_solved: str
    components: List[Dict[str, Any]]        # [{component_id, mechanism_id, material_id, quantity}]
    connections: List[Dict[str, str]]       # [{from_comp, from_port, to_comp, to_port}]
    inputs: Dict[str, Any]
    outputs: Dict[str, Any]
    performance: Dict[str, float]
    limits: Dict[str, Any]
    manufacturing: Dict[str, Any]
    evidence: Dict[str, Any]
    version: int = 1
    parent_tech_id: Optional[str] = None
    maturity: str = "concept"               # concept -> prototype -> validated -> reproducible -> industrializable -> diffused -> obsolete
    adopters: List[str] = field(default_factory=list)
    replicated_by: List[str] = field(default_factory=list)
    unintended_uses: List[str] = field(default_factory=list)
    secret_guild_id: Optional[str] = None   # Barrera de difusión (secreto gremial)
    causal_chain: List[str] = field(default_factory=list)
    is_emergent: bool = True

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class PhysicalWorldModel:
    """
    Capa 1: Realidad física determinista y composable del universo simulado.
    Evalúa combinaciones de materiales, energía y redes de mecanismos de forma repetible.
    """

    def __init__(self, era_id: str = "aethelgard_medieval"):
        self.model_version: str = "1.0.0"
        self.materials: Dict[str, MaterialSpec] = {}
        self.energy_sources: Dict[str, EnergySourceSpec] = {}
        self.mechanisms: Dict[str, MechanismSpec] = {}
        self.active_rule_modifiers: List[Dict[str, Any]] = []   # Extensiones de reglas validadas (Bloque 4)
        self._bootstrap_base_physics(era_id)

    def _bootstrap_base_physics(self, era_id: str):
        base_materials = [
            MaterialSpec("arcilla", "Arcilla Común", 2.2, 0.58, 1.9, 0.15, 780.0, 0.18, 0.72, 2.0, 0.18),
            MaterialSpec("arena_silice", "Arena de Sílice", 6.5, 0.70, 2.6, 0.05, 1450.0, 0.12, 0.92, 2.5, 0.10),
            MaterialSpec("cal", "Cal Viva / Caliza", 3.0, 0.50, 2.5, 0.08, 1100.0, 0.15, 0.65, 2.2, 0.14),
            MaterialSpec("madera_roble", "Madera de Roble", 3.2, 0.25, 0.75, 0.62, 240.0, 0.10, 0.45, 3.0, 0.08),
            MaterialSpec("piedra_granito", "Piedra de Granito", 6.8, 0.42, 2.7, 0.08, 920.0, 0.22, 0.88, 4.0, 0.10),
            MaterialSpec("cobre", "Cobre Nativo", 3.5, 0.12, 8.9, 0.55, 1050.0, 0.92, 0.78, 8.0, 0.07),
            MaterialSpec("estano", "Estaño", 2.0, 0.15, 7.3, 0.45, 232.0, 0.60, 0.82, 9.0, 0.08),
            MaterialSpec("hierro", "Hierro Forjado", 5.5, 0.22, 7.8, 0.48, 1380.0, 0.68, 0.48, 10.0, 0.10),
            MaterialSpec("carbon_vegetal", "Carbón Vegetal", 1.8, 0.80, 0.45, 0.05, 1200.0, 0.35, 0.85, 3.5, 0.05),
            MaterialSpec("agua", "Agua de Manantial", 0.0, 0.0, 1.0, 1.0, 100.0, 0.25, 1.0, 0.5, 0.01),
            MaterialSpec("fibras_lino", "Fibras de Lino", 1.2, 0.10, 0.9, 0.85, 160.0, 0.06, 0.55, 2.0, 0.06),
            MaterialSpec("marmol", "Mármol Blanco", 4.0, 0.48, 2.7, 0.08, 850.0, 0.20, 0.80, 6.0, 0.11),
            MaterialSpec("acero_inoxidable", "Acero Inoxidable", 7.4, 0.14, 7.9, 0.62, 1450.0, 0.58, 0.95, 16.0, 0.04),
            MaterialSpec("silicio_puro", "Silicio Cristalino", 6.5, 0.68, 2.33, 0.12, 1410.0, 0.72, 0.96, 22.0, 0.05),
            MaterialSpec("grafito", "Grafito Técnico", 1.5, 0.40, 2.2, 0.18, 2200.0, 0.85, 0.94, 14.0, 0.05),
        ]
        for m in base_materials:
            self.materials[m.material_id] = m

        base_energy = [
            EnergySourceSpec("lena_fuego", "Combustión de Leña", "thermal", "madera_roble", 45.0, 0.42, 48, 820.0),
            EnergySourceSpec("carbon_horno", "Brasa de Carbón Forzado", "thermal", "carbon_vegetal", 85.0, 0.58, 64, 1320.0),
            EnergySourceSpec("fuerza_humana", "Tracción / Trabajo Manual", "mechanical", "energia_humana", 18.0, 0.65, 24, 40.0),
            EnergySourceSpec("corriente_fluvial", "Corriente Hidráulica", "hydraulic", "agua", 70.0, 0.72, 960, 35.0),
            EnergySourceSpec("red_electrica", "Red Eléctrica Industrial", "electrical", "electricidad", 240.0, 0.88, 960, 1800.0),
        ]
        for e in base_energy:
            self.energy_sources[e.source_id] = e

        base_mechs = [
            MechanismSpec("horno_barro", "Cámara de Horno de Barro", ["thermal", "material"], ["fired_material", "heat"], 0.55, 40.0, 820.0, 0.06, 18.0),
            MechanismSpec("revestimiento_termico", "Revestimiento Refractario Interior", ["thermal"], ["contained_thermal"], 0.86, 80.0, 1300.0, 0.02, 14.0),
            MechanismSpec("fuelle_aire", "Fuelle de Aire Forzado", ["mechanical"], ["thermal_boost"], 0.74, 30.0, 450.0, 0.04, 12.0),
            MechanismSpec("rueda_hidraulica", "Rueda Hidráulica de Paletas", ["hydraulic"], ["mechanical"], 0.72, 120.0, 90.0, 0.02, 28.0),
            MechanismSpec("eje_engranaje", "Transmisión de Eje y Engranajes", ["mechanical"], ["mechanical"], 0.84, 95.0, 220.0, 0.03, 15.0),
            MechanismSpec("prensa_palanca", "Prensa de Palanca y Husillo", ["mechanical", "material"], ["shaped_material"], 0.78, 85.0, 180.0, 0.03, 14.0),
            MechanismSpec("recipiente_destilacion", "Alambique y Condensador", ["thermal", "material"], ["refined_liquid"], 0.68, 25.0, 380.0, 0.04, 20.0),
            MechanismSpec("turbina_generador", "Generador Electromecánico", ["mechanical"], ["electrical"], 0.80, 160.0, 260.0, 0.02, 42.0),
            MechanismSpec("horno_induccion", "Horno de Inducción Eléctrica", ["electrical", "material"], ["fired_material"], 0.82, 120.0, 1650.0, 0.02, 60.0),
        ]
        for mc in base_mechs:
            self.mechanisms[mc.mechanism_id] = mc

    @staticmethod
    def _deterministic_jitter(seed_str: str, magnitude: float = 0.03) -> float:
        u = (zlib.crc32(seed_str.encode("utf-8")) & 0xFFFFFFFF) / 4294967295.0
        return (2.0 * u - 1.0) * magnitude

    def evaluate_material_blend(self, ratios: Dict[str, float], firing_temp_c: float = 750.0,
                                duration_ticks: int = 8, seed_tag: str = "blend") -> Dict[str, Any]:
        """
        Calcula de forma determinista las propiedades físicas emergentes de una mezcla de materiales
        sometida a temperatura y tiempo de cocción (soporta descubrimiento de materiales refractarios,
        aleaciones como bronce cobre+estaño, morteros y cerámicas sin recetas cerradas predefinidas).
        """
        if not ratios:
            return {"valid": False, "error": "Mezcla vacía."}
        total_w = sum(max(0.0, float(v)) for v in ratios.values())
        if total_w <= 0.0:
            return {"valid": False, "error": "Proporciones no válidas."}

        norm: Dict[str, float] = {}
        for mid, w in ratios.items():
            if mid not in self.materials:
                return {"valid": False, "error": f"Material desconocido en el universo físico: '{mid}'."}
            if w > 0:
                norm[mid] = float(w) / total_w

        # Propiedades base ponderadas linealmente
        hardness = sum(self.materials[m].hardness * f for m, f in norm.items())
        brittleness = sum(self.materials[m].brittleness * f for m, f in norm.items())
        density = sum(self.materials[m].density * f for m, f in norm.items())
        elasticity = sum(self.materials[m].elasticity * f for m, f in norm.items())
        thermal_res = sum(self.materials[m].thermal_resistance_c * f for m, f in norm.items())
        conductivity = sum(self.materials[m].conductivity * f for m, f in norm.items())
        corrosion_res = sum(self.materials[m].corrosion_resistance * f for m, f in norm.items())
        proc_cost = sum(self.materials[m].processing_cost * f for m, f in norm.items()) + (firing_temp_c / 400.0)
        defect_rate = sum(self.materials[m].defect_rate * f for m, f in norm.items())

        synergies: List[str] = []

        # Sinergia física 1: Sinterización refractaria (arcilla + arena de sílice, reforzada con cal a >= 700 °C)
        if "arcilla" in norm and "arena_silice" in norm:
            clay_f = norm["arcilla"]
            sil_f = norm["arena_silice"]
            cal_f = norm.get("cal", 0.0)
            if 0.25 <= clay_f <= 0.75 and 0.20 <= sil_f <= 0.65 and firing_temp_c >= 700.0:
                sinter_factor = min(1.0, (firing_temp_c - 650.0) / 300.0) * min(1.0, duration_ticks / 6.0)
                flux_bonus = 1.0 + (0.22 if 0.05 <= cal_f <= 0.25 else 0.0)
                thermal_res += 320.0 * sinter_factor * flux_bonus
                hardness += 1.6 * sinter_factor
                brittleness = max(0.18, brittleness - 0.18 * sinter_factor)
                defect_rate = max(0.03, defect_rate - 0.09 * sinter_factor)
                synergies.append("sinterizacion_refractaria_silice_arcilla")

        # Sinergia física 2: Aleación metálica (cobre + estaño a >= 850 °C -> dureza superior al cobre puro)
        if "cobre" in norm and "estano" in norm:
            cu_f, sn_f = norm["cobre"], norm["estano"]
            if 0.75 <= cu_f <= 0.94 and 0.06 <= sn_f <= 0.25 and firing_temp_c >= 850.0:
                hardness += 2.4
                brittleness = max(0.10, brittleness - 0.05)
                corrosion_res = min(0.96, corrosion_res + 0.12)
                defect_rate = max(0.04, defect_rate - 0.04)
                synergies.append("aleacion_metalica_cobre_estano")

        # Sinergia física 3: Carburación térmica (hierro + carbón vegetal a >= 1050 °C -> mayor dureza y elasticidad)
        if "hierro" in norm and "carbon_vegetal" in norm:
            fe_f, c_f = norm["hierro"], norm["carbon_vegetal"]
            if 0.82 <= fe_f <= 0.98 and 0.02 <= c_f <= 0.18 and firing_temp_c >= 1050.0:
                hardness += 2.2
                elasticity = min(0.85, elasticity + 0.15)
                thermal_res += 90.0
                synergies.append("carburacion_ferrosa_alta_temp")

        # --- LEYES FÍSICAS GENERALES BASADAS EN PROPIEDADES (Bloque 5: composición abierta y recursiva) ---
        mats_in_blend = [(mid, f, self.materials[mid]) for mid, f in norm.items() if f >= 0.05]
        if len(mats_in_blend) >= 2:
            # Ley A: Sinterización de matriz mineral/refractaria (cualquier mineral/emergente de alta temp + aglutinante)
            minerals = [(mid, f, m) for mid, f, m in mats_in_blend if m.conductivity <= 0.35 and m.thermal_resistance_c >= 750.0]
            if (
                len(minerals) >= 2
                and firing_temp_c >= 800.0
                and any(m.thermal_resistance_c >= 1100.0 for _, _, m in minerals)
                and "sinterizacion_refractaria_silice_arcilla" not in synergies
            ):
                s_fac = min(1.0, (firing_temp_c - 750.0) / 350.0) * min(1.0, duration_ticks / 6.0)
                thermal_res += 195.0 * s_fac
                hardness += 1.15 * s_fac
                brittleness = max(0.14, brittleness - 0.12 * s_fac)
                defect_rate = max(0.02, defect_rate - 0.06 * s_fac)
                synergies.append("sinterizacion_matriz_refractaria")

            # Ley B: Aleación metálica por solución sólida (dos metales conductores de distinta dureza/densidad a >= 850 °C)
            metals = [(mid, f, m) for mid, f, m in mats_in_blend if m.conductivity >= 0.50 and m.density >= 6.5]
            if (
                len(metals) >= 2
                and firing_temp_c >= 850.0
                and "aleacion_metalica_cobre_estano" not in synergies
            ):
                h_spread = max(m.hardness for _, _, m in metals) - min(m.hardness for _, _, m in metals)
                alloy_boost = min(1.85, 1.05 + 0.22 * h_spread)
                hardness += alloy_boost
                corrosion_res = min(0.97, corrosion_res + 0.09)
                brittleness = max(0.08, brittleness - 0.05)
                defect_rate = max(0.02, defect_rate - 0.035)
                synergies.append("aleacion_solucion_solida")

            # Ley C: Refuerzo intersticial carbono/grafito con matriz metálica o cerámica a >= 980 °C
            carbons = [(mid, f, m) for mid, f, m in mats_in_blend if m.thermal_resistance_c >= 1200.0 and m.density <= 2.5 and 0.05 <= f <= 0.45]
            hosts = [(mid, f, m) for mid, f, m in mats_in_blend if m.hardness >= 4.0 and m.thermal_resistance_c >= 800.0 and m.density > 2.0]
            if (
                carbons
                and hosts
                and firing_temp_c >= 980.0
                and "carburacion_ferrosa_alta_temp" not in synergies
            ):
                c_fac = min(1.0, (firing_temp_c - 900.0) / 350.0)
                thermal_res += 185.0 * c_fac
                hardness += 1.25 * c_fac
                defect_rate = max(0.02, defect_rate - 0.04 * c_fac)
                synergies.append("refuerzo_intersticial_carbono")

            # Ley D: Laminación compuesta en frío/baja temperatura (fibra elástica + matriz rígida <= 220 °C)
            elastics = [(mid, f, m) for mid, f, m in mats_in_blend if m.elasticity >= 0.55 and 0.20 <= f <= 0.65]
            rigids = [(mid, f, m) for mid, f, m in mats_in_blend if m.hardness >= 4.0 and 0.25 <= f <= 0.80]
            if elastics and rigids and firing_temp_c <= 220.0:
                elasticity = min(0.92, elasticity + 0.14)
                brittleness = max(0.06, brittleness - 0.16)
                hardness += 0.85
                defect_rate = max(0.02, defect_rate - 0.045)
                synergies.append("laminacion_compuesta_baja_temp")

        # Fallo térmico si algún componente orgánico arde por encima de su límite
        thermal_damage = False
        for m, f in norm.items():
            if f >= 0.25 and self.materials[m].thermal_resistance_c < 300.0 and firing_temp_c > 350.0:
                thermal_damage = True
                hardness *= 0.35
                defect_rate = min(0.95, defect_rate + 0.55)
                thermal_res *= 0.45

        # Aplicar extensiones de reglas físicas validadas y activas (Bloque 4 DSL)
        for mod in self.active_rule_modifiers:
            if mod.get("domain") == "material_blend":
                cond = mod.get("condition", {})
                req_mats = cond.get("required_materials", [])
                min_t = float(cond.get("min_temp_c", 0.0))
                if all(rm in norm for rm in req_mats) and firing_temp_c >= min_t:
                    eff = mod.get("effect", {})
                    thermal_res += float(eff.get("add_thermal_resistance_c", 0.0))
                    hardness += float(eff.get("add_hardness", 0.0))
                    defect_rate = max(0.01, defect_rate + float(eff.get("add_defect_rate", 0.0)))
                    synergies.append(f"rule_ext:{mod.get('rule_id')}")

        jitter = self._deterministic_jitter(f"{seed_tag}|{sorted(norm.items())}|{firing_temp_c}|{duration_ticks}", 0.02)
        thermal_res = round(max(50.0, min(3200.0, thermal_res * (1.0 + jitter))), 1)
        hardness = round(max(0.5, min(10.0, hardness * (1.0 + jitter))), 2)
        brittleness = round(max(0.02, min(0.98, brittleness)), 3)
        defect_rate = round(max(0.01, min(0.98, defect_rate)), 3)

        return {
            "valid": not thermal_damage,
            "thermal_damage": thermal_damage,
            "composition": {k: round(v, 3) for k, v in norm.items()},
            "firing_temp_c": firing_temp_c,
            "duration_ticks": duration_ticks,
            "properties": {
                "hardness": hardness,
                "brittleness": brittleness,
                "density": round(density, 2),
                "elasticity": round(elasticity, 3),
                "thermal_resistance_c": thermal_res,
                "conductivity": round(conductivity, 3),
                "corrosion_resistance": round(corrosion_res, 3),
                "processing_cost": round(proc_cost, 2),
                "defect_rate": defect_rate,
            },
            "synergies_detected": synergies,
        }

    def validate_machine_graph(self, components: List[Dict[str, Any]],
                               connections: List[Dict[str, str]],
                               energy_source_id: str,
                               operating_temp_c: float = 200.0,
                               claimed_efficiency: Optional[float] = None) -> Dict[str, Any]:
        """
        Valida deterministamente una red de componentes conectados (PDF 1 §6.1 y §14):
        - Verifica que todos los mecanismos, materiales y fuente de energía existan.
        - Comprueba compatibilidad de puertos de entrada/salida entre componentes.
        - Comprueba límites térmicos reales de materiales y mecanismos.
        - Rechaza explícitamente máquinas imposibles (p. ej. eficiencia > 1.0 / movimiento perpetuo).
        """
        errors: List[str] = []
        if energy_source_id not in self.energy_sources:
            errors.append(f"Fuente de energía desconocida: '{energy_source_id}'.")
            return {"valid": False, "errors": errors, "performance": {}}
        if not components:
            errors.append("El diseño no contiene componentes físicos.")
            return {"valid": False, "errors": errors, "performance": {}}

        energy = self.energy_sources[energy_source_id]
        if claimed_efficiency is not None and float(claimed_efficiency) > 1.0:
            errors.append(f"Violación de conservación de energía: eficiencia reclamada ({claimed_efficiency}) > 1.0.")

        comp_map: Dict[str, Tuple[MechanismSpec, MaterialSpec, int]] = {}
        total_cost = 0.0
        net_efficiency = energy.efficiency
        min_thermal_limit = 9999.0
        max_wear = 0.0
        has_refractory_liner = False

        for comp in components:
            cid = comp.get("component_id") or comp.get("mechanism_id")
            mid = comp.get("mechanism_id")
            mat_id = comp.get("material_id")
            qty = max(1, int(comp.get("quantity", 1)))
            if mid not in self.mechanisms:
                errors.append(f"Mecanismo desconocido: '{mid}'.")
                continue
            if mat_id not in self.materials:
                errors.append(f"Material desconocido: '{mat_id}'.")
                continue
            mech = self.mechanisms[mid]
            mat = self.materials[mat_id]
            comp_map[cid] = (mech, mat, qty)
            total_cost += (mech.base_cost + mat.processing_cost * 2.0) * qty
            net_efficiency *= mech.efficiency
            eff_thermal = max(mech.thermal_limit_c, mat.thermal_resistance_c) if mid == "revestimiento_termico" else min(mech.thermal_limit_c, mat.thermal_resistance_c)
            if mid == "revestimiento_termico" and mat.thermal_resistance_c >= 1000.0:
                has_refractory_liner = True
            min_thermal_limit = min(min_thermal_limit, eff_thermal)
            max_wear = max(max_wear, mech.wear_rate * (1.0 + mat.brittleness * 0.5))

        # Si existe revestimiento refractario conectado al horno, eleva el límite térmico del horno
        if has_refractory_liner:
            liner_mats = [mat.thermal_resistance_c for _, (mech, mat, _) in comp_map.items() if mech.mechanism_id == "revestimiento_termico"]
            if liner_mats:
                min_thermal_limit = max(min_thermal_limit, min(liner_mats))

        # Comprobar compatibilidad de puertos en todas las conexiones
        port_compat = {
            "contained_thermal": {"thermal", "thermal_boost"},
            "thermal_boost": {"thermal"},
            "thermal": {"thermal"},
            "mechanical": {"mechanical"},
            "hydraulic": {"hydraulic"},
            "electrical": {"electrical"},
            "fired_material": {"material"},
            "shaped_material": {"material"},
        }
        for conn in connections:
            fc, fp = conn.get("from_comp"), conn.get("from_port")
            tc, tp = conn.get("to_comp"), conn.get("to_port")
            if fc not in comp_map or tc not in comp_map:
                errors.append(f"Conexión rota: {fc} -> {tc}.")
                continue
            src_mech = comp_map[fc][0]
            dst_mech = comp_map[tc][0]
            if fp not in src_mech.output_ports:
                errors.append(f"Puerto de salida '{fp}' inexistente en '{fc}' ({src_mech.output_ports}).")
            if tp not in dst_mech.input_ports:
                errors.append(f"Puerto de entrada '{tp}' inexistente en '{tc}' ({dst_mech.input_ports}).")
            allowed_targets = port_compat.get(fp, {fp})
            if tp not in allowed_targets and fp != tp:
                errors.append(f"Puertos incompatibles: salida '{fp}' de '{fc}' no puede alimentar entrada '{tp}' de '{tc}'.")

        # Comprobar límite térmico operativo real
        if operating_temp_c > min_thermal_limit:
            errors.append(
                f"Fallo térmico estructural: temperatura operativa ({operating_temp_c:.0f} °C) "
                f"excede límite del conjunto ({min_thermal_limit:.0f} °C)."
            )
        if energy.energy_type == "thermal" and operating_temp_c > energy.max_temp_c + (250.0 if any(m.mechanism_id == "fuelle_aire" for m, _, _ in comp_map.values()) else 0.0):
            errors.append(
                f"Fuente energética '{energy.name}' insuficiente para alcanzar {operating_temp_c:.0f} °C."
            )

        # Aplicar extensiones de reglas activas de dominio energy_conversion / process_efficiency (Bloque 4 DSL)
        for mod in self.active_rule_modifiers:
            dom = mod.get("domain")
            if dom in ("energy_conversion", "process_efficiency"):
                cond = mod.get("condition", {})
                req_energy = cond.get("energy_source_id")
                req_mechs = cond.get("required_mechanisms", [])
                present_mechs = {m.mechanism_id for m, _, _ in comp_map.values()}
                if (not req_energy or req_energy == energy_source_id) and all(rm in present_mechs for rm in req_mechs):
                    eff = mod.get("effect", {})
                    net_efficiency *= float(eff.get("efficiency_multiplier", 1.0))
                    max_wear = max(0.005, max_wear * float(eff.get("wear_multiplier", 1.0)))

        net_efficiency = round(min(0.98, max(0.01, net_efficiency)), 4)
        capacity = round(energy.power_output * net_efficiency, 2)
        valid = len(errors) == 0
        return {
            "valid": valid,
            "errors": errors,
            "performance": {
                "net_efficiency": net_efficiency,
                "output_capacity": capacity,
                "max_operating_temp_c": round(min_thermal_limit, 1),
                "wear_rate": round(max_wear, 4),
                "manufacturing_cost": round(total_cost, 2),
                "energy_source": energy_source_id,
            },
        }

    def evaluate_process(self, process_type: str, inputs: Dict[str, float],
                         energy_source_id: Optional[str] = None,
                         ambient_temp_c: float = 24.0,
                         duration_ticks: int = 8,
                         seed_tag: str = "proc") -> Dict[str, Any]:
        """
        Evalúa procesos físicos/químicos/biológicos/eléctricos generales con balance de masas,
        rendimiento y generación de residuos (PDF 1 §§5–6).
        Soporta: `fermentacion`, `hilado_textil`, `destilacion_refinado`, `riego_agricola`, `circuito_electrico`.
        """
        if not inputs or sum(max(0.0, float(v)) for v in inputs.values()) <= 0.0:
            return {"valid": False, "error": "Entradas vacías para el proceso."}
        total_in = sum(max(0.0, float(v)) for v in inputs.values())
        jitter = self._deterministic_jitter(f"{seed_tag}|{process_type}|{sorted(inputs.items())}|{ambient_temp_c}", 0.025)

        if process_type == "fermentacion":
            if "agua" not in inputs:
                return {"valid": False, "error": "La fermentación requiere agua como medio reactivo."}
            if not (8.0 <= ambient_temp_c <= 45.0):
                return {"valid": False, "error": f"Temperatura inviable para fermentación ({ambient_temp_c} °C fuera de [8, 45] °C)."}
            temp_opt = max(0.35, 1.0 - abs(ambient_temp_c - 26.0) / 28.0)
            yield_ratio = round(min(0.88, max(0.15, 0.72 * temp_opt * min(1.0, duration_ticks / 8.0) * (1.0 + jitter))), 3)
            out_mass = round(total_in * yield_ratio, 3)
            waste_mass = round(max(0.0, total_in - out_mass), 3)
            return {
                "valid": True, "process_type": process_type,
                "yield_ratio": yield_ratio, "output_mass": out_mass, "waste_mass": waste_mass,
                "waste_type": "residuo_organico_y_co2", "quality": round(min(0.98, 0.65 + 0.3 * temp_opt), 3),
            }

        if process_type == "hilado_textil":
            if "fibras_lino" not in inputs:
                return {"valid": False, "error": "El hilado textil requiere fibras vegetales (ej. 'fibras_lino')."}
            mat = self.materials["fibras_lino"]
            energy = self.energy_sources.get(energy_source_id or "fuerza_humana")
            eff = energy.efficiency if energy else 0.65
            yield_ratio = round(min(0.94, max(0.30, (0.75 + 0.15 * mat.elasticity) * (0.7 + 0.3 * eff) * (1.0 + jitter))), 3)
            out_mass = round(total_in * yield_ratio, 3)
            waste_mass = round(max(0.0, total_in - out_mass), 3)
            return {
                "valid": True, "process_type": process_type,
                "yield_ratio": yield_ratio, "output_mass": out_mass, "waste_mass": waste_mass,
                "waste_type": "borra_y_fibra_corta", "quality": round(min(0.97, 0.60 + 0.35 * eff), 3),
            }

        if process_type == "destilacion_refinado":
            energy = self.energy_sources.get(energy_source_id or "lena_fuego")
            if not energy or energy.energy_type not in ("thermal", "electrical"):
                return {"valid": False, "error": "La destilación requiere una fuente térmica o eléctrica válida."}
            if ambient_temp_c < 78.0:
                return {"valid": False, "error": f"Temperatura ({ambient_temp_c} °C) insuficiente para evaporación/destilación (>= 78 °C)."}
            yield_ratio = round(min(0.85, max(0.20, 0.68 * energy.efficiency * (1.0 + jitter))), 3)
            out_mass = round(total_in * yield_ratio, 3)
            waste_mass = round(max(0.0, total_in - out_mass), 3)
            return {
                "valid": True, "process_type": process_type,
                "yield_ratio": yield_ratio, "output_mass": out_mass, "waste_mass": waste_mass,
                "waste_type": "residuo_destilacion_y_vapor", "purity": round(min(0.99, 0.72 + 0.25 * energy.efficiency), 3),
            }

        if process_type == "riego_agricola":
            if "agua" not in inputs:
                return {"valid": False, "error": "El riego agrícola requiere aporte de 'agua'."}
            energy = self.energy_sources.get(energy_source_id or "corriente_fluvial")
            eff = energy.efficiency if energy else 0.60
            evap_loss = min(0.45, max(0.05, (ambient_temp_c - 10.0) / 80.0))
            yield_ratio = round(min(0.95, max(0.25, (1.0 - evap_loss) * (0.75 + 0.25 * eff))), 3)
            return {
                "valid": True, "process_type": process_type,
                "yield_ratio": yield_ratio, "output_mass": round(total_in * yield_ratio, 3),
                "waste_mass": round(total_in * (1.0 - yield_ratio), 3),
                "waste_type": "evaporacion_y_escorrentia", "crop_yield_multiplier": round(1.0 + 0.55 * yield_ratio, 3),
            }

        if process_type == "circuito_electrico":
            energy = self.energy_sources.get(energy_source_id or "red_electrica")
            if not energy or energy.energy_type != "electrical":
                return {"valid": False, "error": "Un circuito eléctrico requiere una fuente de energía eléctrica."}
            conds = [self.materials[m].conductivity for m in inputs if m in self.materials]
            if not conds or max(conds) < 0.35:
                return {"valid": False, "error": "Ningún material conductor válido (conductividad >= 0.35) en el circuito."}
            max_cond = max(conds)
            net_eff = round(min(0.96, energy.efficiency * max_cond), 3)
            return {
                "valid": True, "process_type": process_type,
                "yield_ratio": net_eff, "delivered_power": round(energy.power_output * net_eff, 2),
                "waste_heat_power": round(energy.power_output * (1.0 - net_eff), 2),
                "waste_type": "perdida_joule_calor",
            }

        return {"valid": False, "error": f"Tipo de proceso desconocido: '{process_type}'."}


class ScienceAndInventionEngine:
    """
    Orquestador del ciclo científico de 8 fases, registro de tecnologías emergentes,
    difusión con barreras, epistemología individual vs. institucional y métricas §13.
    """

    def __init__(self, era_id: str = "aethelgard_medieval"):
        self.physics = PhysicalWorldModel(era_id=era_id)
        self.investigations: Dict[str, ScientificInvestigation] = {}
        self.hypotheses: Dict[str, HypothesisRecord] = {}
        self.trials: Dict[str, ExperimentTrial] = {}
        self.technologies: Dict[str, TechnologyRecord] = {}
        # Epistemología separada por NPC: npc -> tech_id/material_id -> epistemic_level
        self.npc_knowledge: Dict[str, Dict[str, str]] = {}
        # Presupuesto de investigación por agente (PDF 1 §14: evita explosión combinatoria)
        self.max_experiments_per_window: int = 3
        self.budget_window_ticks: int = 96
        self.experiment_history_ticks: Dict[str, List[int]] = {}
        self.lost_technologies: List[Dict[str, Any]] = []
        self._counters: Dict[str, int] = {"inv": 0, "hyp": 0, "trl": 0, "tech": 0}

    def check_and_consume_research_budget(self, npc_name: str, tick: int, enforce: bool = True) -> bool:
        """Verifica si el NPC tiene presupuesto experimental disponible en la ventana actual (PDF 1 §14)."""
        hist = [t for t in self.experiment_history_ticks.get(npc_name, []) if (tick - t) < self.budget_window_ticks]
        if enforce and len(hist) >= self.max_experiments_per_window:
            self.experiment_history_ticks[npc_name] = hist
            return False
        hist.append(tick)
        self.experiment_history_ticks[npc_name] = hist
        return True

    def _next_id(self, prefix: str, tick: int) -> str:
        self._counters[prefix] = self._counters.get(prefix, 0) + 1
        return f"{prefix}_{tick}_{self._counters[prefix]:04d}"

    # ------------------------------------------------------------------
    # 1. CICLO DE INVESTIGACIÓN CIENTÍFICA DE 8 FASES (PDF 1 §4)
    # ------------------------------------------------------------------
    def start_investigation(self, lead_npc: str, location_id: str, observation: str,
                            question: str, tick: int, world_server: Optional[Any] = None) -> ScientificInvestigation:
        inv_id = self._next_id("inv", tick)
        inv = ScientificInvestigation(
            investigation_id=inv_id,
            lead_npc=lead_npc,
            location_id=location_id,
            observation=observation,
            question=question,
            current_phase="question",
            created_tick=tick,
        )
        self.investigations[inv_id] = inv
        self._record_scientific_memory(
            world_server, lead_npc,
            content=f"Observación científica ({inv_id}): {observation} | Pregunta: {question}",
            tick=tick, provenance="scientific_observation",
            metadata={"investigation_id": inv_id, "preserve_evidence": True},
        )
        if world_server is not None and hasattr(world_server, "world_history"):
            ev = world_server.world_history.record_event(
                event_type="discovery",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=location_id,
                region="global",
                action_summary=f"{lead_npc} registra observación experimental: {observation}",
                participants=[lead_npc],
                metadata={"investigation_id": inv_id},
            )
            inv.causal_event_ids.append(ev.event_id)
        return inv

    def propose_hypothesis(self, investigation_id: str, author_npc: str, statement: str,
                           predicted_property: str, predicted_direction: str,
                           predicted_target_value: float, test_variables: Dict[str, Any],
                           tick: int, initial_confidence: float = 0.55,
                           world_server: Optional[Any] = None) -> HypothesisRecord:
        inv = self.investigations[investigation_id]
        hid = self._next_id("hyp", tick)
        hyp = HypothesisRecord(
            hypothesis_id=hid,
            investigation_id=investigation_id,
            author_npc=author_npc,
            statement=statement,
            predicted_property=predicted_property,
            predicted_direction=predicted_direction,
            predicted_target_value=float(predicted_target_value),
            test_variables=dict(test_variables),
            confidence=round(max(0.05, min(0.95, float(initial_confidence))), 3),
            status="untested",
            created_tick=tick,
        )
        self.hypotheses[hid] = hyp
        inv.hypothesis_ids.append(hid)
        inv.current_phase = "hypothesis"
        self._record_scientific_memory(
            world_server, author_npc,
            content=f"Hipótesis NO confirmada ({hid}, confianza {int(hyp.confidence*100)}%): {statement}",
            tick=tick, provenance="hypothesis",
            metadata={"hypothesis_id": hid, "investigation_id": investigation_id, "preserve_evidence": True, "confirmed": False},
        )
        return hyp

    def run_material_experiment(self, hypothesis_id: str, experimenter_npc: str, tick: int,
                                override_variables: Optional[Dict[str, Any]] = None,
                                world_server: Optional[Any] = None) -> ExperimentTrial:
        """Ejecuta una prueba controlada contra `PhysicalWorldModel` y actualiza confianza bayesiana simple."""
        hyp = self.hypotheses[hypothesis_id]
        inv = self.investigations[hyp.investigation_id]
        vars_used = dict(hyp.test_variables)
        if override_variables:
            vars_used.update(override_variables)

        ratios = vars_used.get("ratios", {})
        temp_c = float(vars_used.get("firing_temp_c", 750.0))
        dur = int(vars_used.get("duration_ticks", 8))

        obs = self.physics.evaluate_material_blend(
            ratios=ratios, firing_temp_c=temp_c, duration_ticks=dur,
            seed_tag=f"{hypothesis_id}|{experimenter_npc}|{tick}",
        )
        props = obs.get("properties", {})
        actual_val = float(props.get(hyp.predicted_property, 0.0))
        target = hyp.predicted_target_value

        if not obs.get("valid", False):
            passed = False
        elif hyp.predicted_direction in ("increase", "threshold_gt"):
            passed = actual_val >= target
        elif hyp.predicted_direction in ("decrease", "threshold_lt"):
            passed = actual_val <= target
        else:
            passed = abs(actual_val - target) <= max(0.1 * abs(target), 0.05)

        discrepancy = round(abs(actual_val - target) / max(abs(target), 1.0), 4)
        tid = self._next_id("trl", tick)
        trial = ExperimentTrial(
            trial_id=tid,
            experimenter_npc=experimenter_npc,
            tick=tick,
            hypothesis_id=hypothesis_id,
            variables=vars_used,
            predicted={"property": hyp.predicted_property, "direction": hyp.predicted_direction, "target": target},
            observed=obs,
            passed=passed,
            discrepancy_score=discrepancy,
            notes=f"{hyp.predicted_property} observado={actual_val} vs objetivo={target} ({'PASS' if passed else 'FAIL'})",
        )
        self.trials[tid] = trial
        hyp.trial_ids.append(tid)
        inv.trial_ids.append(tid)

        # Actualizar fase, replicación y confianza (permitiendo refutar teorías erróneas)
        if experimenter_npc != hyp.author_npc and passed and experimenter_npc not in inv.replicated_by:
            inv.replicated_by.append(experimenter_npc)
            inv.current_phase = "replication"
        elif inv.current_phase in ("hypothesis", "design", "question"):
            inv.current_phase = "trial"

        if passed:
            hyp.confidence = round(min(0.98, hyp.confidence + 0.18 * (1.0 - hyp.confidence) + 0.08), 3)
            hyp.status = "supported"
        else:
            hyp.confidence = round(max(0.05, hyp.confidence * 0.45), 3)
            hyp.status = "falsified"

        self._record_scientific_memory(
            world_server, experimenter_npc,
            content=f"Experimento ({tid}) sobre {hypothesis_id}: {trial.notes}. Confianza actualizada: {int(hyp.confidence*100)}%.",
            tick=tick, provenance="experiment",
            metadata={"trial_id": tid, "hypothesis_id": hypothesis_id, "passed": passed, "preserve_evidence": True},
        )
        return trial

    def register_discovered_material(self, investigation_id: str, material_id: str, name: str,
                                     trial_id: str, discoverer_npc: str, tick: int,
                                     world_server: Optional[Any] = None) -> Dict[str, Any]:
        """Registra formalmente un material nuevo descubierto tras superar pruebas repetibles."""
        trial = self.trials.get(trial_id)
        inv = self.investigations.get(investigation_id)
        if not trial or not trial.passed or not trial.observed.get("valid"):
            return {"success": False, "error": "No se puede registrar un material sin prueba física superada."}
        props = trial.observed["properties"]
        mat = MaterialSpec(
            material_id=material_id,
            name=name,
            hardness=props["hardness"],
            brittleness=props["brittleness"],
            density=props["density"],
            elasticity=props["elasticity"],
            thermal_resistance_c=props["thermal_resistance_c"],
            conductivity=props["conductivity"],
            corrosion_resistance=props["corrosion_resistance"],
            processing_cost=props["processing_cost"],
            defect_rate=props["defect_rate"],
            composition=dict(trial.observed["composition"]),
            discovered_by=discoverer_npc,
            discovered_tick=tick,
            is_emergent=True,
        )
        self.physics.materials[material_id] = mat
        if inv:
            inv.resulting_material_id = material_id
            inv.current_phase = "communication"
            inv.outcome_summary = f"Material emergente '{name}' registrado ({props['thermal_resistance_c']} °C, dureza {props['hardness']})."
        self.set_npc_epistemic_level(discoverer_npc, material_id, "reproducible_mastery")

        if world_server is not None and hasattr(world_server, "world_history"):
            ev = world_server.world_history.record_event(
                event_type="discovery",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=inv.location_id if inv else "world",
                region="global",
                action_summary=f"{discoverer_npc} descubre y valida un nuevo material: '{name}' (resistencia térmica {props['thermal_resistance_c']} °C, rotura {props['defect_rate']}).",
                participants=[discoverer_npc],
                causes=list(inv.causal_event_ids) if inv else [],
                metadata={"material_id": material_id, "trial_id": trial_id, "investigation_id": investigation_id},
            )
            if inv:
                inv.causal_event_ids.append(ev.event_id)
        return {"success": True, "material": asdict(mat)}

    # ------------------------------------------------------------------
    # 2. CICLO DE INVENCIÓN FUNCIONAL Y REGISTRO TECNOLÓGICO (PDF 1 §§5–7)
    # ------------------------------------------------------------------
    def propose_and_validate_invention(self,
                                       name: str,
                                       description: str,
                                       inventor_npc: str,
                                       location_id: str,
                                       problem_solved: str,
                                       components: List[Dict[str, Any]],
                                       connections: List[Dict[str, str]],
                                       energy_source_id: str,
                                       operating_temp_c: float,
                                       outputs: Dict[str, Any],
                                       tick: int,
                                       parent_tech_id: Optional[str] = None,
                                       investigation_id: Optional[str] = None,
                                       claimed_efficiency: Optional[float] = None,
                                       secret_guild_id: Optional[str] = None,
                                       world_server: Optional[Any] = None,
                                       charge_resources: bool = False) -> Dict[str, Any]:
        """
        Crea un prototipo de invención y lo somete al validador físico determinista.
        Una invención imposible queda rechazada en estado `concept` (nunca `validated`).
        Si `charge_resources=True`, descuenta el coste de prototipado del inventario real del inventor.
        """
        tech_id = self._next_id("tech", tick)
        validation = self.physics.validate_machine_graph(
            components=components,
            connections=connections,
            energy_source_id=energy_source_id,
            operating_temp_c=operating_temp_c,
            claimed_efficiency=claimed_efficiency,
        )
        prototype_cost = round(float(validation.get("performance", {}).get("manufacturing_cost", 12.0)) * 0.25, 2)
        if charge_resources and world_server is not None:
            ag_inv = world_server.active_agents.get(inventor_npc)
            if ag_inv is not None:
                if float(ag_inv.sheet.inventory.silver_coins) < prototype_cost:
                    validation = {
                        "valid": False,
                        "errors": list(validation.get("errors", [])) + [
                            f"Fondos insuficientes para fabricar el prototipo ({ag_inv.sheet.inventory.silver_coins:.2f} < {prototype_cost:.2f})."
                        ],
                        "performance": validation.get("performance", {}),
                    }
                else:
                    ag_inv.sheet.inventory.silver_coins = round(float(ag_inv.sheet.inventory.silver_coins) - prototype_cost, 2)
        causal_chain: List[str] = []
        if investigation_id and investigation_id in self.investigations:
            causal_chain.extend(self.investigations[investigation_id].causal_event_ids)
        if parent_tech_id and parent_tech_id in self.technologies:
            causal_chain.extend(self.technologies[parent_tech_id].causal_chain[-3:])

        perf = validation.get("performance", {})
        maturity = "validated" if validation["valid"] else "concept"
        version = (self.technologies[parent_tech_id].version + 1) if (parent_tech_id and parent_tech_id in self.technologies) else 1

        rec = TechnologyRecord(
            tech_id=tech_id,
            name=name,
            description=description,
            inventor_npc=inventor_npc,
            created_tick=tick,
            location_id=location_id,
            problem_solved=problem_solved,
            components=list(components),
            connections=list(connections),
            inputs={"energy_source": energy_source_id, "operating_temp_c": operating_temp_c},
            outputs=dict(outputs),
            performance=perf,
            limits={
                "max_operating_temp_c": perf.get("max_operating_temp_c", 0.0),
                "wear_rate": perf.get("wear_rate", 1.0),
                "validation_errors": list(validation["errors"]),
            },
            manufacturing={
                "cost": perf.get("manufacturing_cost", 0.0),
                "time_ticks": max(8, len(components) * 6),
                "required_station": "taller",
            },
            evidence={
                "validated_by_engine": validation["valid"],
                "validation_errors": list(validation["errors"]),
                "replications": 0,
                "confidence": 0.85 if validation["valid"] else 0.15,
            },
            version=version,
            parent_tech_id=parent_tech_id,
            maturity=maturity,
            adopters=[inventor_npc] if validation["valid"] else [],
            secret_guild_id=secret_guild_id,
            causal_chain=causal_chain,
            is_emergent=True,
        )
        self.technologies[tech_id] = rec
        self.set_npc_epistemic_level(inventor_npc, tech_id, "performed_once" if validation["valid"] else "claims_to_know")

        if validation["valid"]:
            if investigation_id and investigation_id in self.investigations:
                self.investigations[investigation_id].resulting_tech_id = tech_id
            if world_server is not None:
                self._deploy_technology_to_npc_and_market(world_server, inventor_npc, rec, tick)
                if hasattr(world_server, "world_history"):
                    ev = world_server.world_history.record_event(
                        event_type="innovation" if parent_tech_id else "invention",
                        tick=tick,
                        calendar_year=world_server.chronos.calendar_year,
                        location_id=location_id,
                        region="global",
                        action_summary=(
                            f"{inventor_npc} valida funcionalmente la tecnología '{name}' (v{version}, "
                            f"eficiencia {perf.get('net_efficiency', 0):.2f}, tope térmico {perf.get('max_operating_temp_c', 0):.0f} °C)."
                        ),
                        participants=[inventor_npc],
                        causes=causal_chain,
                        metadata={"tech_id": tech_id, "parent_tech_id": parent_tech_id},
                    )
                    rec.causal_chain.append(ev.event_id)
                    self._diffuse_invention_rumor(world_server, rec, inventor_npc, tick, event_id=ev.event_id)
                else:
                    self._diffuse_invention_rumor(world_server, rec, inventor_npc, tick, event_id=None)

        return {"success": validation["valid"], "technology": rec.to_dict(), "validation": validation}

    def replicate_and_adopt_technology(self, tech_id: str, adopter_npc: str, tick: int,
                                       channel: str = "mentorship",
                                       institution_id: Optional[str] = None,
                                       unintended_use: Optional[str] = None,
                                       world_server: Optional[Any] = None) -> Dict[str, Any]:
        """
        Otro especialista replica y adopta una tecnología validada, elevando su madurez
        (`validated -> reproducible -> industrializable -> diffused`) y respetando secretos gremiales.
        """
        rec = self.technologies.get(tech_id)
        if not rec or rec.maturity == "concept":
            return {"success": False, "error": "Tecnología inexistente o aún no validada."}
        if rec.maturity == "obsolete":
            return {"success": False, "error": "La tecnología fue archivada como obsoleta."}

        # Respetar barrera de secreto gremial (PDF 1 §10.1) salvo espionaje o pertenencia a la institución
        if rec.secret_guild_id and channel != "espionage" and world_server is not None and hasattr(world_server, "continuity"):
            inst = world_server.continuity.institutions.get(rec.secret_guild_id)
            if inst and adopter_npc not in inst.members and adopter_npc != rec.inventor_npc:
                return {
                    "success": False,
                    "blocked_by_secrecy": True,
                    "error": f"La tecnología '{rec.name}' está protegida por secreto de '{inst.name}'.",
                }

        if adopter_npc not in rec.replicated_by and adopter_npc != rec.inventor_npc:
            rec.replicated_by.append(adopter_npc)
            rec.evidence["replications"] = len(rec.replicated_by)
        if adopter_npc not in rec.adopters:
            rec.adopters.append(adopter_npc)
        if unintended_use and unintended_use not in rec.unintended_uses:
            rec.unintended_uses.append(unintended_use)

        # Progresión de madurez tecnológica basada en replicación y adopción reales
        n_rep = len(rec.replicated_by)
        n_adp = len(rec.adopters)
        if n_adp >= 4 or institution_id is not None:
            rec.maturity = "diffused"
        elif n_rep >= 2 and rec.performance.get("wear_rate", 1.0) <= 0.15:
            rec.maturity = "industrializable"
        elif n_rep >= 1:
            rec.maturity = "reproducible"

        self.set_npc_epistemic_level(adopter_npc, tech_id, "reproducible_mastery")
        self.set_npc_epistemic_level(rec.inventor_npc, tech_id, "reproducible_mastery")

        if world_server is not None:
            skill = self._deploy_technology_to_npc_and_market(world_server, adopter_npc, rec, tick)
            # Formación orgánica de institución/gremio al alcanzar masa crítica de >=3 adoptantes (PFC §14.3, §17)
            auto_inst_id = institution_id
            if not auto_inst_id and n_adp >= 3 and hasattr(world_server, "continuity"):
                cand_iid = f"inst_tech_{tech_id}"
                if cand_iid not in world_server.continuity.institutions:
                    world_server.continuity.register_institution(
                        institution_id=cand_iid,
                        name=f"Asociación Técnica de {rec.name}",
                        kind="guild",
                        location_id=rec.location_id or "world",
                        founder_npc=rec.inventor_npc,
                        tick=tick,
                        members=list(rec.adopters),
                        standards=[f"Estándar técnico y replicación de {rec.name}"],
                        world_history=getattr(world_server, "world_history", None),
                        calendar_year=world_server.chronos.calendar_year,
                        cause_event_ids=rec.causal_chain[-2:] if rec.causal_chain else [],
                    )
                else:
                    inst_obj = world_server.continuity.institutions[cand_iid]
                    if adopter_npc not in inst_obj.members:
                        inst_obj.members.append(adopter_npc)
                auto_inst_id = cand_iid
            if auto_inst_id and hasattr(world_server, "continuity") and skill is not None:
                world_server.continuity.create_document_from_skill(
                    author_npc=rec.inventor_npc,
                    skill=skill,
                    tick=tick,
                    owner_npc=adopter_npc,
                    institution_id=auto_inst_id,
                    tech_id=tech_id,
                )
            if hasattr(world_server, "world_history"):
                ev = world_server.world_history.record_event(
                    event_type="knowledge_transmission",
                    tick=tick,
                    calendar_year=world_server.chronos.calendar_year,
                    location_id=world_server.npcs.get(adopter_npc, {}).get("current_location", rec.location_id),
                    region="global",
                    action_summary=(
                        f"{adopter_npc} replica y adopta '{rec.name}' vía {channel} "
                        f"(madurez actual: {rec.maturity}; adoptantes: {n_adp})."
                    ),
                    participants=[rec.inventor_npc, adopter_npc],
                    institutions=[auto_inst_id] if auto_inst_id else [],
                    causes=rec.causal_chain[-1:] if rec.causal_chain else [],
                    metadata={"tech_id": tech_id, "channel": channel, "maturity": rec.maturity},
                )
                rec.causal_chain.append(ev.event_id)
                self._diffuse_invention_rumor(world_server, rec, adopter_npc, tick, event_id=ev.event_id)
            else:
                self._diffuse_invention_rumor(world_server, rec, adopter_npc, tick, event_id=None)

        return {"success": True, "tech_id": tech_id, "maturity": rec.maturity, "adopters_count": len(rec.adopters)}

    def mark_technology_obsolete(self, tech_id: str, reason: str, tick: int,
                                 superseded_by_tech_id: Optional[str] = None,
                                 world_server: Optional[Any] = None) -> bool:
        rec = self.technologies.get(tech_id)
        if not rec:
            return False
        rec.maturity = "obsolete"
        rec.limits["obsolete_reason"] = reason
        rec.limits["superseded_by"] = superseded_by_tech_id
        # Destrucción creativa económica (v2 Bloque 6): cae la demanda y precio del producto obsoleto
        if world_server is not None:
            market = getattr(world_server, "city_market", None)
            if market is not None and hasattr(market, "commodities"):
                prod_id = f"techprod_{tech_id}"
                comm = market.commodities.get(prod_id)
                if comm is not None:
                    comm.daily_consumption = max(0.15, round(comm.daily_consumption * 0.25, 3))
                    comm.base_price = max(comm.min_price, round(comm.base_price * 0.55, 2))
                    comm.origin_book = f"obsoleta_por:{superseded_by_tech_id or 'version_superior'}"
                    comm.update_price_from_scarcity()
        if world_server is not None and hasattr(world_server, "world_history"):
            sup_causes: List[str] = []
            if superseded_by_tech_id and superseded_by_tech_id in self.technologies:
                sup_rec = self.technologies[superseded_by_tech_id]
                if sup_rec.causal_chain:
                    sup_causes.append(sup_rec.causal_chain[-1])
            if rec.causal_chain and rec.causal_chain[-1] not in sup_causes:
                sup_causes.append(rec.causal_chain[-1])
            world_server.world_history.record_event(
                event_type="innovation",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=rec.location_id,
                region="global",
                action_summary=f"La tecnología '{rec.name}' queda obsoleta ({reason}).",
                causes=sup_causes,
                metadata={"tech_id": tech_id, "superseded_by": superseded_by_tech_id},
            )
        return True

    def mark_technology_lost(self, tech_id: str, reason: str, tick: int,
                             world_server: Optional[Any] = None) -> Dict[str, Any]:
        """Registra la pérdida histórica de una tecnología (desaparición de especialistas/archivos — PDF 1 §11.2)."""
        rec = self.technologies.get(tech_id)
        if not rec:
            return {"success": False, "error": f"Tecnología '{tech_id}' no encontrada."}
        rec.maturity = "obsolete"
        rec.limits["lost"] = True
        rec.limits["lost_reason"] = reason
        rec.limits["lost_tick"] = tick
        loss_ev_id = None
        if world_server is not None and hasattr(world_server, "world_history"):
            ev = world_server.world_history.record_event(
                event_type="knowledge_loss",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=rec.location_id,
                region="global",
                action_summary=f"Se pierde la tecnología '{rec.name}' ({tech_id}) por {reason}.",
                causes=rec.causal_chain[-1:] if rec.causal_chain else [],
                metadata={"tech_id": tech_id, "reason": reason},
            )
            loss_ev_id = ev.event_id
            rec.causal_chain.append(loss_ev_id)
        entry = {
            "tech_id": tech_id,
            "name": rec.name,
            "reason": reason,
            "lost_tick": tick,
            "loss_event_id": loss_ev_id,
            "rediscovered_by_tech_id": None,
        }
        self.lost_technologies.append(entry)
        return {"success": True, "lost_record": entry}

    def rediscover_technology(self, lost_tech_id: str, rediscoverer_npc: str, location_id: str,
                              tick: int, variant_name: Optional[str] = None,
                              world_server: Optional[Any] = None) -> Dict[str, Any]:
        """Redescubrimiento posterior de una tecnología perdida, re-validada físicamente (PDF 1 §11.2)."""
        old = self.technologies.get(lost_tech_id)
        if not old or not old.limits.get("lost"):
            return {"success": False, "error": f"'{lost_tech_id}' no figura como tecnología perdida."}
        res = self.propose_and_validate_invention(
            name=variant_name or f"{old.name} (Redescubierta)",
            description=f"Redescubrimiento funcional de '{old.name}' por {rediscoverer_npc}. {old.description}",
            inventor_npc=rediscoverer_npc,
            location_id=location_id,
            problem_solved=old.problem_solved,
            components=old.components,
            connections=old.connections,
            energy_source_id=old.inputs.get("energy_source", "fuerza_humana"),
            operating_temp_c=float(old.inputs.get("operating_temp_c", 100.0)),
            outputs=dict(old.outputs),
            tick=tick,
            parent_tech_id=lost_tech_id,
            world_server=world_server,
        )
        if res.get("success"):
            new_tid = res["technology"]["tech_id"]
            self.technologies[new_tid].limits["rediscovered_from"] = lost_tech_id
            for lt in self.lost_technologies:
                if lt["tech_id"] == lost_tech_id:
                    lt["rediscovered_by_tech_id"] = new_tid
            if world_server is not None and hasattr(world_server, "world_history"):
                world_server.world_history.record_event(
                    event_type="rediscovery",
                    tick=tick,
                    calendar_year=world_server.chronos.calendar_year,
                    location_id=location_id,
                    region="global",
                    action_summary=f"{rediscoverer_npc} redescubre y valida '{self.technologies[new_tid].name}' tras la pérdida previa de '{old.name}'.",
                    participants=[rediscoverer_npc],
                    causes=old.causal_chain[-1:] if old.causal_chain else [],
                    metadata={"tech_id": new_tid, "rediscovered_from": lost_tech_id},
                )
        return res

    def _deploy_technology_to_npc_and_market(self, world_server: Any, npc_name: str,
                                             rec: TechnologyRecord, tick: int) -> Optional[ExecutableSkill]:
        """Convierte una invención validada en habilidad ejecutable real y producto en el mercado."""
        in_compressed = bool(getattr(world_server, "_in_compressed_mode", False))
        agent = (
            world_server.active_agents.get(npc_name)
            if in_compressed
            else world_server.get_or_create_full_agent(npc_name)
        )
        prod_name = str(rec.outputs.get("product_name") or rec.name)
        prod_id = f"techprod_{rec.tech_id}"
        unit_cost = max(2.0, round(rec.manufacturing.get("cost", 12.0) * 0.45, 2))

        skill = ExecutableSkill(
            skill_id=f"skill_{rec.tech_id}",
            name=rec.name,
            category="tecnologia_emergente",
            description=rec.description,
            source_origin="experimento" if npc_name == rec.inventor_npc else f"maestro:{rec.inventor_npc}",
            required_tools=[c["mechanism_id"] for c in rec.components[:2]],
            required_materials={c["material_id"]: int(c.get("quantity", 1)) for c in rec.components[:2]},
            required_station="taller",
            steps=[
                SkillStep(i + 1, "ensamblar_y_operar", c["mechanism_id"], duration_ticks=4)
                for i, c in enumerate(rec.components)
            ],
            produced_item=prod_id,
            produced_item_name=prod_name,
            market_value_silver=round(unit_cost * 1.45, 2),
            mastery_level=0.72 if npc_name == rec.inventor_npc else 0.48,
            notes=f"Tecnología emergente validada {rec.tech_id} (v{rec.version}, madurez={rec.maturity}).",
        )
        if agent and getattr(agent.memory, "cortex", None):
            agent.memory.cortex.skill_library.register_skill(skill)

        # Impacto real en el mercado si city_market está activo (independiente de hidratación micro)
        market = getattr(world_server, "city_market", None)
        if market is not None and hasattr(market, "commodities"):
            if prod_id not in market.commodities:
                market.commodities[prod_id] = MarketCommodity(
                    id=prod_id,
                    name=prod_name,
                    base_price=round(unit_cost * 1.35, 2),
                    current_price=round(unit_cost * 1.35, 2),
                    total_stock=4.0,
                    daily_consumption=1.2,
                    min_price=max(1.0, round(unit_cost * 0.7, 2)),
                    max_price=round(unit_cost * 6.0, 2),
                    producer_npc=npc_name,
                    source_skill_id=skill.skill_id,
                    category="tecnologia_emergente",
                    origin_book=f"invencion:{rec.tech_id}",
                )
            else:
                market.commodities[prod_id].total_stock += 2.0
        return skill

    def set_npc_epistemic_level(self, npc_name: str, concept_id: str, level: str):
        if level not in EPISTEMIC_LEVELS:
            return
        cur = self.npc_knowledge.setdefault(npc_name, {})
        old = cur.get(concept_id)
        if old is None or EPISTEMIC_LEVELS.index(level) >= EPISTEMIC_LEVELS.index(old):
            cur[concept_id] = level

    def _diffuse_invention_rumor(self, world_server: Any, rec: TechnologyRecord,
                                 source_npc: str, tick: int, event_id: Optional[str] = None):
        """
        Propaga socialmente la noticia de un invento a vecinos presentes o agentes hidratados
        como rumor epistémico (con leve distorsión narrativa en WorldHistory y memoria episódica).
        """
        if world_server is None:
            return
        loc_id = world_server.npcs.get(source_npc, {}).get("current_location") or rec.location_id
        loc = world_server.locations.get(loc_id)
        listeners: List[str] = []
        if loc and getattr(loc, "occupants", None):
            for occ in loc.occupants:
                if occ != source_npc and occ not in rec.adopters and occ in world_server.npcs:
                    listeners.append(occ)
        if len(listeners) < 2:
            for aname in world_server.active_agents.keys():
                if aname != source_npc and aname not in rec.adopters and aname not in listeners and aname in world_server.npcs:
                    listeners.append(aname)
                if len(listeners) >= 2:
                    break
        prod_name = str(rec.outputs.get("product_name") or rec.name)
        wh = getattr(world_server, "world_history", None)
        for listener in listeners[:2]:
            self.set_npc_epistemic_level(listener, rec.tech_id, "rumor")
            rumor_text = (
                f"Se comenta en {loc.name if loc else 'la ciudad'} que {source_npc} puso en marcha "
                f"'{rec.name}' (v{rec.version}) capaz de fabricar {prod_name} en gran cantidad."
            )
            if event_id and wh is not None and hasattr(wh, "record_perception"):
                wh.record_perception(
                    event_id=event_id,
                    observer=listener,
                    belief_text=rumor_text,
                    tick=tick,
                    distortion_type="rumor",
                )
            self._record_scientific_memory(
                world_server,
                listener,
                content=rumor_text,
                tick=tick,
                provenance="rumor",
                metadata={"tech_id": rec.tech_id, "source_npc": source_npc, "version": rec.version},
            )

    @staticmethod
    def _record_scientific_memory(world_server: Optional[Any], npc_name: str,
                                  content: str, tick: int, provenance: str,
                                  metadata: Dict[str, Any]):
        if world_server is None:
            return
        agent = world_server.active_agents.get(npc_name)
        if agent and getattr(agent.memory, "cortex", None):
            agent.memory.cortex.record_memory(
                modality="FACT" if provenance == "experiment" else "EVENT",
                content=content,
                tick=tick,
                importance=0.78,
                valence=0.20,
                provenance=provenance,
                source_agent=npc_name,
                entities=[npc_name],
                metadata=metadata,
                lazy_embed=True,
            )

    def get_metrics(self) -> Dict[str, Any]:
        """Las 9 dimensiones de evaluación científica y tecnológica (PDF 1 Tabla §13)."""
        all_techs = list(self.technologies.values())
        validated = [t for t in all_techs if t.maturity in ("validated", "reproducible", "industrializable", "diffused")]
        reproducible = [t for t in all_techs if len(t.replicated_by) >= 1]
        diffused = [t for t in all_techs if len(t.adopters) >= 2]
        emergent_mats = [m for m in self.physics.materials.values() if m.is_emergent]

        # Calibración científica: hipótesis falsadas deben tener confianza baja (< 0.45) y soportadas alta (>= 0.65)
        evaluated_hyps = [h for h in self.hypotheses.values() if h.status in ("supported", "falsified")]
        well_calibrated = sum(
            1 for h in evaluated_hyps
            if (h.status == "supported" and h.confidence >= 0.60)
            or (h.status == "falsified" and h.confidence <= 0.45)
        )
        problems = {t.problem_solved for t in validated}

        return {
            "novelty_emergent_technologies": sum(1 for t in all_techs if t.is_emergent),
            "novelty_emergent_materials": len(emergent_mats),
            "functional_validity_rate": round(len(validated) / len(all_techs), 4) if all_techs else 0.0,
            "reproducibility_count": len(reproducible),
            "adoption_diffused_count": len(diffused),
            "total_adopters_across_techs": sum(len(t.adopters) for t in validated),
            "solution_diversity_problems_solved": len(problems),
            "scientific_calibration_ratio": round(well_calibrated / len(evaluated_hyps), 4) if evaluated_hyps else 1.0,
            "investigations_count": len(self.investigations),
            "hypotheses_count": len(self.hypotheses),
            "hypotheses_falsified": sum(1 for h in self.hypotheses.values() if h.status == "falsified"),
            "trials_count": len(self.trials),
            "model_version": self.physics.model_version,
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "_counters": dict(self._counters),
            "model_version": self.physics.model_version,
            "active_rule_modifiers": list(self.physics.active_rule_modifiers),
            "emergent_materials": {k: asdict(v) for k, v in self.physics.materials.items() if v.is_emergent},
            "investigations": {k: asdict(v) for k, v in self.investigations.items()},
            "hypotheses": {k: asdict(v) for k, v in self.hypotheses.items()},
            "trials": {k: asdict(v) for k, v in self.trials.items()},
            "technologies": {k: v.to_dict() for k, v in self.technologies.items()},
            "npc_knowledge": dict(self.npc_knowledge),
            "lost_technologies": list(self.lost_technologies),
            "experiment_history_ticks": {k: list(v) for k, v in self.experiment_history_ticks.items()},
        }

    def load_dict(self, data: Dict[str, Any]):
        if not isinstance(data, dict):
            return
        self._counters = dict(data.get("_counters", self._counters))
        self.physics.model_version = data.get("model_version", self.physics.model_version)
        self.physics.active_rule_modifiers = list(data.get("active_rule_modifiers", []))
        for k, v in data.get("emergent_materials", {}).items():
            self.physics.materials[k] = MaterialSpec(**v)
        self.investigations = {k: ScientificInvestigation(**v) for k, v in data.get("investigations", {}).items()}
        self.hypotheses = {k: HypothesisRecord(**v) for k, v in data.get("hypotheses", {}).items()}
        self.trials = {k: ExperimentTrial(**v) for k, v in data.get("trials", {}).items()}
        self.technologies = {k: TechnologyRecord(**v) for k, v in data.get("technologies", {}).items()}
        self.npc_knowledge = dict(data.get("npc_knowledge", {}))
        self.lost_technologies = list(data.get("lost_technologies", []))
        self.experiment_history_ticks = {k: list(v) for k, v in data.get("experiment_history_ticks", {}).items()}
