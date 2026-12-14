"""
DSL Seguro y Sandbox de Extensiones Controladas de Reglas del Mundo
(`core/world_rules_dsl.py`) — v2 Bloque 4.

Implementa el Documento Conceptual *Ciencia, invención y evolución tecnológica autónomas* (§§8.2–8.3):
  - Registro formal de anomalías experimentales que los modelos actuales no explican.
  - Propuesta declarativa (sin `eval`/`exec`) de nuevas reglas físicas en un DSL restringido:
    dominios `material_blend`, `energy_conversion` y `process_efficiency`.
  - Validación aislada en Sandbox (`copy.deepcopy` del `PhysicalWorldModel`):
      1. Comprueba justificación científica (anomalía registrada + >=2 hipótesis competidoras + ensayo).
      2. Comprueba lista blanca estricta de condiciones y efectos numéricos finitos.
      3. Verifica invariantes físicas universales (conservación de energía `eff <= 1.0`,
         acotación de dureza/temperatura/tasa de defectos).
      4. Ejecuta pruebas de regresión sobre TODAS las tecnologías previamente validadas
         para asegurar que la extensión no rompe el universo previo.
  - Si pasa todas las puertas, versiona el modelo físico (`1.0.0 -> 1.1.0`), activa la regla
    y la inscribe en `WorldHistory`. Si viola invariantes, la rechaza sin mutar el mundo vivo.
"""
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional
import copy
import math


ALLOWED_RULE_DOMAINS = ("material_blend", "energy_conversion", "process_efficiency")

ALLOWED_EFFECT_KEYS: Dict[str, Dict[str, tuple]] = {
    "material_blend": {
        "add_thermal_resistance_c": (-400.0, 900.0),
        "add_hardness": (-3.0, 4.0),
        "add_defect_rate": (-0.25, 0.40),
    },
    "energy_conversion": {
        "efficiency_multiplier": (0.20, 1.35),
        "wear_multiplier": (0.30, 2.50),
    },
    "process_efficiency": {
        "efficiency_multiplier": (0.20, 1.35),
        "wear_multiplier": (0.30, 2.50),
    },
}


@dataclass
class WorldAnomaly:
    """Anomalía reproducible detectada que motiva investigar una extensión de regla física."""
    anomaly_id: str
    observer_npc: str
    tick: int
    location_id: str
    domain: str
    description: str
    observed_discrepancy: float
    trial_ids: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class WorldRuleExtension:
    """Propuesta declarativa de extensión de regla física sometida a validación en Sandbox."""
    rule_id: str
    name: str
    domain: str
    proposer_npc: str
    created_tick: int
    condition: Dict[str, Any]
    effect: Dict[str, Any]
    justifying_anomalies: List[str] = field(default_factory=list)
    competing_hypothesis_ids: List[str] = field(default_factory=list)
    supporting_trial_ids: List[str] = field(default_factory=list)
    status: str = "proposed"            # proposed | sandbox_tested | active | rejected
    invariants_checked: List[str] = field(default_factory=list)
    sandbox_report: Dict[str, Any] = field(default_factory=dict)
    applied_model_version: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class WorldRuleExtensionEngine:
    """
    Gestor de anomalías y validador Sandbox para extensiones declarativas del `PhysicalWorldModel`.
    """

    def __init__(self):
        self.anomalies: Dict[str, WorldAnomaly] = {}
        self.rules: Dict[str, WorldRuleExtension] = {}
        self._counters: Dict[str, int] = {"anom": 0, "rule": 0}

    def _next_id(self, prefix: str, tick: int) -> str:
        self._counters[prefix] = self._counters.get(prefix, 0) + 1
        return f"{prefix}_{tick}_{self._counters[prefix]:04d}"

    @staticmethod
    def _bump_minor_version(ver: str) -> str:
        parts = str(ver).split(".")
        if len(parts) != 3 or not all(p.isdigit() for p in parts):
            return "1.1.0"
        return f"{parts[0]}.{int(parts[1]) + 1}.0"

    def register_anomaly(self, observer_npc: str, domain: str, description: str,
                         observed_discrepancy: float, tick: int,
                         location_id: str = "world",
                         trial_ids: Optional[List[str]] = None) -> WorldAnomaly:
        aid = self._next_id("anom", tick)
        anom = WorldAnomaly(
            anomaly_id=aid,
            observer_npc=observer_npc,
            tick=tick,
            location_id=location_id,
            domain=domain,
            description=description,
            observed_discrepancy=round(float(observed_discrepancy), 4),
            trial_ids=list(trial_ids or []),
        )
        self.anomalies[aid] = anom
        return anom

    def propose_rule_extension(self, name: str, domain: str, proposer_npc: str,
                               condition: Dict[str, Any], effect: Dict[str, Any],
                               justifying_anomalies: List[str],
                               competing_hypothesis_ids: List[str],
                               supporting_trial_ids: List[str],
                               tick: int) -> WorldRuleExtension:
        rid = self._next_id("rule", tick)
        rule = WorldRuleExtension(
            rule_id=rid,
            name=name,
            domain=domain,
            proposer_npc=proposer_npc,
            created_tick=tick,
            condition=dict(condition),
            effect=dict(effect),
            justifying_anomalies=list(justifying_anomalies),
            competing_hypothesis_ids=list(competing_hypothesis_ids),
            supporting_trial_ids=list(supporting_trial_ids),
            status="proposed",
        )
        self.rules[rid] = rule
        return rule

    def sandbox_validate_and_activate(self, rule_id: str, science_engine: Any, tick: int,
                                      world_server: Optional[Any] = None,
                                      activate_on_pass: bool = True) -> Dict[str, Any]:
        """
        Ejecuta las 4 puertas de seguridad de PDF 1 §§8.2–8.3 sobre una copia aislada
        del `PhysicalWorldModel`. Nunca muta el mundo vivo si falla alguna comprobación.
        """
        rule = self.rules.get(rule_id)
        if not rule:
            return {"success": False, "error": f"Regla desconocida: '{rule_id}'."}

        errors: List[str] = []
        invariants_checked: List[str] = []

        # --- PUERTA 1: JUSTIFICACIÓN CIENTÍFICA (ANOMALÍA + HIPÓTESIS COMPETIDORAS + ENSAYO) ---
        valid_anoms = [aid for aid in rule.justifying_anomalies if aid in self.anomalies]
        if not valid_anoms:
            errors.append("Falta al menos una anomalía experimental registrada que justifique la extensión.")
        valid_hyps = [hid for hid in rule.competing_hypothesis_ids if hid in science_engine.hypotheses]
        if len(valid_hyps) < 2:
            errors.append(
                f"Se requieren al menos 2 hipótesis competidoras registradas (recibidas: {len(valid_hyps)})."
            )
        valid_trials = [tid for tid in rule.supporting_trial_ids if tid in science_engine.trials]
        if not valid_trials:
            errors.append("Se requiere al menos un ensayo experimental registrado en el motor científico.")
        invariants_checked.append("scientific_justification_gate")

        # --- PUERTA 2: SEGURIDAD DECLARATIVA DEL DSL (LISTA BLANCA ESTRICTA, CERO EXEC/EVAL) ---
        if rule.domain not in ALLOWED_RULE_DOMAINS:
            errors.append(f"Dominio DSL no permitido: '{rule.domain}'. Permitidos: {ALLOWED_RULE_DOMAINS}.")
        else:
            allowed_eff = ALLOWED_EFFECT_KEYS[rule.domain]
            if not rule.effect:
                errors.append("La extensión debe declarar al menos un efecto físico medible.")
            for ek, ev in rule.effect.items():
                if ek not in allowed_eff:
                    errors.append(f"Clave de efecto no autorizada en DSL '{rule.domain}': '{ek}'.")
                    continue
                if not isinstance(ev, (int, float)) or isinstance(ev, bool) or not math.isfinite(float(ev)):
                    errors.append(f"Valor no numérico o no finito para '{ek}': {ev!r}.")
                    continue
                lo, hi = allowed_eff[ek]
                if not (lo <= float(ev) <= hi):
                    errors.append(
                        f"Violación de invariante física/rango en '{ek}': {ev} fuera de [{lo}, {hi}]."
                    )
        invariants_checked.append("dsl_whitelist_and_bounds")

        # --- PUERTA 3: INVARIANTES FÍSICAS EN SANDBOX AISLADO ---
        sandbox_physics = copy.deepcopy(science_engine.physics)
        candidate_mod = {
            "rule_id": rule.rule_id,
            "name": rule.name,
            "domain": rule.domain,
            "condition": dict(rule.condition),
            "effect": dict(rule.effect),
        }
        sandbox_physics.active_rule_modifiers.append(candidate_mod)

        if rule.domain == "material_blend" and not errors:
            raw_req = rule.condition.get("required_materials", [])
            if not isinstance(raw_req, list) or not all(isinstance(m, str) and m.strip() for m in raw_req):
                errors.append("Regla `material_blend` requiere `required_materials` como lista de nombres de materiales.")
            elif not raw_req:
                errors.append("Regla `material_blend` debe declarar `required_materials` no vacío.")
            else:
                req_mats = list(raw_req)
                raw_min_t = rule.condition.get("min_temp_c", 750.0)
                if isinstance(raw_min_t, bool) or not isinstance(raw_min_t, (int, float)) or not math.isfinite(float(raw_min_t)):
                    errors.append(f"Condición `min_temp_c` inválida en DSL: {raw_min_t!r}.")
                else:
                    unknown_m = [m for m in req_mats if m not in sandbox_physics.materials]
                    if unknown_m:
                        errors.append(f"Materiales desconocidos en condición DSL: {unknown_m}.")
                    else:
                        ratios = {m: 1.0 / len(req_mats) for m in req_mats}
                        test_temp = max(750.0, min(4000.0, float(raw_min_t) + 20.0))
                        probe = sandbox_physics.evaluate_material_blend(
                            ratios=ratios, firing_temp_c=test_temp, duration_ticks=8, seed_tag=f"sbx_{rule.rule_id}"
                        )
                        if not probe.get("valid"):
                            errors.append("La prueba física en sandbox para la mezcla propuesta resultó inválida/dañada.")
                        else:
                            props = probe["properties"]
                            if not (50.0 <= props["thermal_resistance_c"] <= 4500.0):
                                errors.append(f"Resistencia térmica fuera de rango físico: {props['thermal_resistance_c']} °C.")
                            if not (0.5 <= props["hardness"] <= 10.0):
                                errors.append(f"Dureza fuera de escala física [0.5, 10.0]: {props['hardness']}.")
                            if not (0.01 <= props["defect_rate"] <= 0.98):
                                errors.append(f"Tasa de defectos fuera de rango [0.01, 0.98]: {props['defect_rate']}.")
            invariants_checked.append("material_blend_physical_invariants")

        if rule.domain in ("energy_conversion", "process_efficiency") and not errors:
            eff_mult = float(rule.effect.get("efficiency_multiplier", 1.0))
            # Comprobar conservación de energía ACUMULADA (incluyendo modificadores ya activos — M2)
            req_energy = rule.condition.get("energy_source_id")
            if req_energy is not None and not isinstance(req_energy, str):
                errors.append(f"Condición `energy_source_id` inválida: {req_energy!r}.")
            elif req_energy and req_energy not in sandbox_physics.energy_sources:
                errors.append(f"Fuente energética desconocida en condición DSL: '{req_energy}'.")
            else:
                sources = (
                    [sandbox_physics.energy_sources[req_energy]]
                    if (req_energy and req_energy in sandbox_physics.energy_sources)
                    else list(sandbox_physics.energy_sources.values())
                )
                for src in sources:
                    cumulative_mult = 1.0
                    for active_mod in sandbox_physics.active_rule_modifiers:
                        if active_mod.get("domain") not in ("energy_conversion", "process_efficiency"):
                            continue
                        mod_e = (active_mod.get("condition") or {}).get("energy_source_id")
                        if mod_e and mod_e != src.source_id:
                            continue
                        cumulative_mult *= float((active_mod.get("effect") or {}).get("efficiency_multiplier", 1.0))
                    if src.efficiency * cumulative_mult > 1.0:
                        errors.append(
                            f"Violación de conservación de energía acumulada: '{src.source_id}' "
                            f"({src.efficiency:.2f}) * {cumulative_mult:.3f} = {src.efficiency * cumulative_mult:.3f} > 1.0."
                        )
                        break
            invariants_checked.append("energy_conservation_invariant")

        # --- PUERTA 4: COMPATIBILIDAD REGRESIVA CON TECNOLOGÍAS PREVIAMENTE VALIDADAS ---
        regressed_techs: List[str] = []
        if not errors:
            for tid, tech in science_engine.technologies.items():
                if tech.maturity not in ("validated", "reproducible", "industrializable", "diffused"):
                    continue
                check = sandbox_physics.validate_machine_graph(
                    components=tech.components,
                    connections=tech.connections,
                    energy_source_id=tech.inputs.get("energy_source", "fuerza_humana"),
                    operating_temp_c=float(tech.inputs.get("operating_temp_c", 100.0)),
                )
                if not check["valid"]:
                    regressed_techs.append(tid)
            if regressed_techs:
                errors.append(f"Regresión incompatible: la regla invalida tecnologías previas {regressed_techs}.")
            invariants_checked.append("prior_technologies_regression_gate")

        passed = len(errors) == 0
        rule.invariants_checked = invariants_checked
        rule.sandbox_report = {
            "passed": passed,
            "errors": errors,
            "regressed_technologies": regressed_techs,
            "tested_tick": tick,
        }

        if not passed:
            rule.status = "rejected"
            return {"success": False, "rule": rule.to_dict(), "errors": errors}

        rule.status = "sandbox_tested"
        new_version = self._bump_minor_version(science_engine.physics.model_version)
        if activate_on_pass:
            science_engine.physics.active_rule_modifiers.append(candidate_mod)
            science_engine.physics.model_version = new_version
            rule.status = "active"
            rule.applied_model_version = new_version
            if world_server is not None and hasattr(world_server, "world_history"):
                world_server.world_history.record_event(
                    event_type="rule_extension",
                    tick=tick,
                    calendar_year=world_server.chronos.calendar_year,
                    location_id="world",
                    region="global",
                    action_summary=(
                        f"Extensión controlada del modelo físico ({rule.name}, dominio {rule.domain}) "
                        f"validada en sandbox y activada -> versión del modelo {new_version}."
                    ),
                    participants=[rule.proposer_npc],
                    metadata={
                        "rule_id": rule.rule_id,
                        "model_version": new_version,
                        "anomalies": valid_anoms,
                    },
                )

        return {
            "success": True,
            "rule": rule.to_dict(),
            "model_version": science_engine.physics.model_version,
            "invariants_checked": invariants_checked,
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "_counters": dict(self._counters),
            "anomalies": {k: v.to_dict() for k, v in self.anomalies.items()},
            "rules": {k: v.to_dict() for k, v in self.rules.items()},
        }

    def load_dict(self, data: Dict[str, Any]):
        if not isinstance(data, dict):
            return
        self._counters = dict(data.get("_counters", self._counters))
        self.anomalies = {k: WorldAnomaly(**v) for k, v in data.get("anomalies", {}).items()}
        self.rules = {k: WorldRuleExtension(**v) for k, v in data.get("rules", {}).items()}
