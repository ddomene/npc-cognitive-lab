"""
Driver Autónomo de Ciencia, Invención Abierta, Estudio de Legados y Enrutamiento 2B/4B
(`core/science_autonomy.py`) — Bloque 5 (sin lista cerrada ni techo artificial).

Conecta `OpenMaterialSynthesizer`, `OpenMachineGraphSynthesizer`, `OpenProcessInnovator`,
`WorldNeedSensor`, `ScienceAndInventionEngine`, `GenerationalContinuityEngine` y
`WorldRuleExtensionEngine` tanto al bucle tick-a-tick (`AutonomousSimulationEngine`, incluida
la meta GOAP `RESEARCH_AND_INVENT`) como a la compresión multiescala de décadas y siglos
(`MultiscaleSimulationEngine`):
  1. Estudian cuadernos técnicos heredados (`study_inherited_document`) para aprender de ancestros.
  2. Detectan necesidades reales del mundo (escasez de mercado, clima, brotes sanitarios, fallos
     de taller, curiosidad o serendipia) y sintetizan combinaciones ABIERTAS de materiales
     (incluyendo composición recursiva de materiales emergentes previos) con falsación real.
  3. Sintetizan grafos composables de máquinas por compatibilidad de puertos (o vía LLM 4B JSON
     cuando está online), iteran `v1 -> v2 -> v3`, jubilan versiones inferiores y crean ítems
     nuevos comerciables en `CityResourceMarket` y `SkillLibrary`.
  4. Soportan los 4 regímenes experimentales de PDF 1 §13.1:
     `control` | `expressive_only` | `scientific_autonomous` | `mixed_society`.
"""
from typing import Any, Dict, List, Optional
import logging
import random

from core.open_invention_generator import (
    WorldNeedSensor,
    OpenMaterialSynthesizer,
    OpenMachineGraphSynthesizer,
    OpenProcessInnovator,
)

logger = logging.getLogger(__name__)


# Tabla de asignación de modelos por complejidad y coste del error (PDF 1 §12),
# alineada directamente con `LMBionicClient.FAST_TASK_TYPES` (2B) y `PRIMARY_TASK_TYPES` (4B).
SCIENTIFIC_TASK_ROUTING: Dict[str, str] = {
    "classify_observation": "science_classify",
    "propose_design_variation": "science_variation",
    "generate_competing_hypotheses": "science_hypothesis",
    "interpret_contradiction": "science_contradiction",
    "design_open_invention": "science_invention_design",
    "validate_physics_and_limits": "deterministic_engine",
    "consolidate_evidence_memory": "sleep_dreaming_preserving",
}


class ScienceAutonomyDriver:
    """
    Orquestador de autonomía científica e inventiva abierta (sin techo de recetas fijas).
    """

    def __init__(self, regime: str = "scientific_autonomous", pulse_interval_ticks: int = 96):
        self.regime: str = regime   # control | expressive_only | scientific_autonomous | mixed_society
        self.pulse_interval_ticks: int = max(8, int(pulse_interval_ticks))
        self._last_pulse_tick: int = -999
        self._rng: Optional[random.Random] = None
        self._step_seq: int = 0
        self.expressive_ideas_log: List[Dict[str, Any]] = []
        self.llm_routed_calls: Dict[str, int] = {
            "science_classify": 0,
            "science_variation": 0,
            "science_hypothesis": 0,
            "science_contradiction": 0,
            "science_invention_design": 0,
            "deterministic_fallback": 0,
        }
        self.open_ended_explorations_count: int = 0
        self.autonomous_discoveries_count: int = 0
        self.autonomous_inventions_count: int = 0
        self.autonomous_iterations_v2_count: int = 0
        self.autonomous_obsoleted_count: int = 0
        self.autonomous_rediscoveries_count: int = 0
        self._anomaly_rules_proposed: int = 0

    def _get_rng(self, world_server: Any, seed_override: Optional[int] = None) -> random.Random:
        if seed_override is not None:
            return random.Random(seed_override)
        if self._rng is None:
            base_seed = int(getattr(getattr(world_server, "scenario", None), "seed", 42))
            self._rng = random.Random(base_seed * 1009 + 17)
        return self._rng

    def _select_research_candidates(self, world_server: Any, rng: Optional[random.Random] = None) -> List[str]:
        """
        Selecciona NPCs vivos elegibles de TODA la población (sin corte fijo [:12]),
        priorizando roles técnicos/eruditos/artesanales y respetando `mixed_society`.
        """
        all_living = [
            n for n, d in world_server.npcs.items()
            if d.get("alive", True) and int(d.get("age", 30)) >= 14
        ]
        if not all_living:
            return []

        tech_kws = (
            "herrer", "artes", "ingenier", "científ", "cientif", "físic", "fisic",
            "erudit", "alquim", "técnic", "tecnic", "maestr", "panad", "botic",
            "médic", "medic", "archiv", "biólog", "biolog", "alfar", "carpint",
            "agrim", "escrib", "arquitect", "analist", "herbol",
        )
        prioritized = [
            n for n in all_living
            if any(k in (world_server.npcs.get(n, {}).get("role") or "").lower() for k in tech_kws)
        ]
        # Si estamos en bucle tick-a-tick (rng is None) con agentes ya hidratados, priorizar los activos
        # sin excluir al resto de la población en rotaciones sucesivas
        active_living = [n for n in world_server.active_agents.keys() if n in world_server.npcs and world_server.npcs[n].get("alive", True)]
        if rng is None and len(active_living) >= 2:
            active_tech = [n for n in active_living if n in prioritized]
            pool = active_tech if len(active_tech) >= 2 else active_living
        else:
            pool = prioritized if len(prioritized) >= 2 else all_living

        if self.regime == "mixed_society":
            half = max(1, len(pool) // 2)
            return pool[:half]
        return pool

    def _optional_llm_frame_hypothesis(self, world_server: Any, task_key: str,
                                       fallback_statement: str) -> str:
        """
        Enruta redacción creativa al router dual 2B/4B real de `LMBionicClient.request_structured_json`
        cuando el LLM local está online; cae limpiamente al fallback determinista si está offline.
        """
        task_type = SCIENTIFIC_TASK_ROUTING.get(task_key, "deterministic_engine")
        llm = getattr(world_server, "llm_client", None)
        if (
            task_type != "deterministic_engine"
            and llm is not None
            and getattr(llm, "enable_local_llm", False)
            and getattr(llm, "_server_online", False) is True
            and hasattr(llm, "request_structured_json")
        ):
            try:
                parsed = llm.request_structured_json(
                    prompt=(
                        f"Formula en español una hipótesis científica falsable y concisa a partir de:\n"
                        f"{fallback_statement}\n"
                        f"Responde SOLO JSON: {{\"statement\": \"...\"}}"
                    ),
                    system_prompt="Módulo de formulación científica. Devuelve exclusivamente JSON válido.",
                    max_tokens=140,
                    timeout_sec=20.0,
                    task_type=task_type,
                )
                if isinstance(parsed, dict) and isinstance(parsed.get("statement"), str) and len(parsed["statement"].strip()) >= 12:
                    self.llm_routed_calls[task_type] = self.llm_routed_calls.get(task_type, 0) + 1
                    return parsed["statement"].strip()[:220]
            except Exception as exc:
                logger.debug("Fallback determinista en framing científico (%s): %s", task_type, exc)
        self.llm_routed_calls["deterministic_fallback"] += 1
        return fallback_statement

    def propose_open_ended_invention_via_llm(self, world_server: Any, inventor_npc: str,
                                             location_id: str, tick: int) -> Optional[Dict[str, Any]]:
        """
        Solicita al modelo primario (4B, `science_invention_design`) un diseño abierto de máquina
        composable en JSON a partir del catálogo físico vigente, y lo somete SIEMPRE al validador
        determinista `PhysicalWorldModel` (el LLM propone, el motor decide si funciona).
        """
        llm = getattr(world_server, "llm_client", None)
        sci = getattr(world_server, "science", None)
        if not (
            llm and sci and getattr(llm, "enable_local_llm", False)
            and getattr(llm, "_server_online", False) is True
            and hasattr(llm, "request_structured_json")
        ):
            return None
        mats = list(sci.physics.materials.keys())[-12:]
        mechs = list(sci.physics.mechanisms.keys())
        energies = list(sci.physics.energy_sources.keys())
        try:
            spec = llm.request_structured_json(
                prompt=(
                    f"Diseña una máquina física funcional combinando:\n"
                    f"- Materiales: {mats}\n- Mecanismos: {mechs}\n- Energías: {energies}\n"
                    f"Devuelve SOLO JSON con claves: name, description, problem_solved, energy_source_id, "
                    f"operating_temp_c, components ([{{component_id, mechanism_id, material_id, quantity}}]), "
                    f"connections ([{{from_comp, from_port, to_comp, to_port}}]), product_name."
                ),
                system_prompt="Ingeniero creativo de inventos composables. Devuelve exclusivamente JSON válido.",
                max_tokens=320,
                timeout_sec=25.0,
                task_type="science_invention_design",
            )
            if not isinstance(spec, dict) or not isinstance(spec.get("components"), list) or not spec["components"]:
                return None
            self.llm_routed_calls["science_invention_design"] += 1
            self.open_ended_explorations_count += 1
            return sci.propose_and_validate_invention(
                name=str(spec.get("name") or "Invención Abierta LLM")[:80],
                description=str(spec.get("description") or "Diseño abierto propuesto por agente."),
                inventor_npc=inventor_npc,
                location_id=location_id,
                problem_solved=str(spec.get("problem_solved") or "innovacion_abierta"),
                components=spec["components"],
                connections=list(spec.get("connections") or []),
                energy_source_id=str(spec.get("energy_source_id") or "fuerza_humana"),
                operating_temp_c=float(spec.get("operating_temp_c", 60.0)),
                outputs={"product_name": str(spec.get("product_name") or spec.get("name") or "Prototipo")},
                tick=tick,
                claimed_efficiency=spec.get("claimed_efficiency"),
                world_server=world_server,
                charge_resources=False,
            )
        except Exception as exc:
            logger.debug("Diseño abierto LLM omitido por error de parseo/validación: %s", exc)
            return None

    def _run_open_ended_combinatorial_exploration(self, world_server: Any, lead: str,
                                                  loc_id: str, cur_tick: int, time_str: str,
                                                  rng: Optional[random.Random] = None) -> List[Dict[str, Any]]:
        """Ejecuta síntesis abierta (LLM 4B si está online, o proceso/grafo combinatorio determinista)."""
        use_rng = rng or self._get_rng(world_server)
        need = WorldNeedSensor.detect_need(world_server, lead, cur_tick, use_rng)

        llm_res = self.propose_open_ended_invention_via_llm(world_server, lead, loc_id, cur_tick)
        if llm_res is not None:
            t_name = llm_res["technology"]["name"]
            if llm_res.get("success"):
                self.autonomous_inventions_count += 1
            return [{
                "type": "open_ended_llm_invention",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "🧪" if llm_res["success"] else "⚠️",
                "actor": lead,
                "validated": bool(llm_res["success"]),
                "message": (
                    f"🧪 [{time_str} | DISEÑO ABIERTO 4B] {lead} propuso '{t_name}' -> "
                    f"{'VALIDADO físicamente' if llm_res['success'] else 'RECHAZADO por el validador físico'}."
                ),
            }]

        self.open_ended_explorations_count += 1
        p_res = OpenProcessInnovator.run_process_innovation(world_server, lead, loc_id, need, cur_tick, use_rng)
        if p_res.get("success"):
            self.autonomous_inventions_count += 1
            return [{
                "type": "open_ended_combinatorial_invention",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "⚗️",
                "actor": lead,
                "process_type": p_res.get("process_type"),
                "tech_id": p_res["technology"]["tech_id"],
                "message": f"⚗️ [{time_str} | EXPLORACIÓN ABIERTA] {lead} validó proceso '{p_res.get('process_type')}' y creó '{p_res['technology']['name']}'.",
            }]
        return []

    def _maybe_propose_autonomous_rule_extension(self, world_server: Any, lead: str,
                                                 loc_id: str, cur_tick: int, time_str: str) -> Optional[Dict[str, Any]]:
        """Propone una extensión declarativa del modelo físico en Sandbox cuando hay suficientes evidencias."""
        sci = getattr(world_server, "science", None)
        re_eng = getattr(world_server, "rule_extensions", None)
        if sci is None or re_eng is None or self._anomaly_rules_proposed >= 2:
            return None
        if len(sci.hypotheses) < 2 or not sci.trials:
            return None

        candidate_rules = [
            ("Sinergia Carburo-Silícica Autónoma", ["grafito", "arena_silice"], 950.0, {"add_thermal_resistance_c": 180.0, "add_hardness": 0.6}),
            ("Refuerzo Granítico-Calizo Autónomo", ["piedra_granito", "cal"], 860.0, {"add_thermal_resistance_c": 140.0, "add_hardness": 0.5}),
        ]
        r_name, req_mats, min_t, eff = candidate_rules[self._anomaly_rules_proposed]
        self._anomaly_rules_proposed += 1
        h_ids = list(sci.hypotheses.keys())[:2]
        t_id = next(iter(sci.trials.keys()))
        anom = re_eng.register_anomaly(
            observer_npc=lead,
            domain="material_blend",
            description=f"Discrepancia térmica reproducible observada en {' + '.join(req_mats)} a >= {min_t:.0f} °C.",
            observed_discrepancy=0.16,
            tick=cur_tick,
            location_id=loc_id,
            trial_ids=[t_id],
        )
        rule = re_eng.propose_rule_extension(
            name=r_name,
            domain="material_blend",
            proposer_npc=lead,
            condition={"required_materials": req_mats, "min_temp_c": min_t},
            effect=eff,
            justifying_anomalies=[anom.anomaly_id],
            competing_hypothesis_ids=h_ids,
            supporting_trial_ids=[t_id],
            tick=cur_tick,
        )
        val = re_eng.sandbox_validate_and_activate(rule.rule_id, sci, tick=cur_tick, world_server=world_server)
        if val.get("success"):
            return {
                "type": "autonomous_rule_extension",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "📐",
                "actor": lead,
                "rule_id": rule.rule_id,
                "model_version": val.get("model_version"),
                "message": f"📐 [{time_str} | MODELO FÍSICO] {lead} amplió el modelo físico en sandbox -> v{val.get('model_version')}.",
            }
        return None

    def run_agent_autonomous_research(self, world_server: Any, lead: str, loc_id: str,
                                      cur_tick: int, time_str: str,
                                      rng: Optional[random.Random] = None,
                                      charge_resources: bool = False) -> List[Dict[str, Any]]:
        """
        Ejecuta un ciclo inventivo completo iniciado de abajo hacia arriba por un NPC concreto
        (vía meta GOAP `RESEARCH_AND_INVENT`, pulso diario o pulso generacional multiescala).
        """
        if self.regime == "control":
            return []

        use_rng = rng or self._get_rng(world_server)
        self._step_seq += 1
        events: List[Dict[str, Any]] = []
        cont = getattr(world_server, "continuity", None)
        sci = getattr(world_server, "science", None)

        # 1. Estudio autónomo de cuadernos heredados si el NPC posee alguno aún no dominado
        if cont is not None and cont.documents:
            for doc in list(cont.documents.values()):
                if doc.owner_npc == lead and doc.skill_snapshot:
                    sid = doc.skill_snapshot.get("skill_id")
                    ag = world_server.active_agents.get(lead)
                    already = bool(ag and getattr(ag.memory, "cortex", None) and sid in ag.memory.cortex.skill_library.skills)
                    if not already:
                        st_res = cont.study_inherited_document(world_server, lead, doc.doc_id, tick=cur_tick)
                        if st_res.get("success"):
                            events.append({
                                "type": "inherited_doc_studied",
                                "tick": cur_tick,
                                "time_str": time_str,
                                "icon": "📖",
                                "actor": lead,
                                "doc_id": doc.doc_id,
                                "message": f"📖 [{time_str} | LEGADO] {lead} estudió el cuaderno heredado '{doc.title}' y dominó la técnica.",
                            })
                            return events

        need = WorldNeedSensor.detect_need(world_server, lead, cur_tick, use_rng)

        # 2. Régimen `expressive_only` (PDF 1 §13.1): solo imaginación narrativa, cero validación operativa
        if self.regime == "expressive_only":
            stmt = self._optional_llm_frame_hypothesis(world_server, "classify_observation", need.description)
            idea = {"tick": cur_tick, "npc": lead, "statement": stmt, "pressure": need.pressure_type, "validated": False}
            self.expressive_ideas_log.append(idea)
            events.append({
                "type": "expressive_idea_only",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "💭",
                "actor": lead,
                "message": f"💭 [{time_str} | IDEA NO VALIDADA] {lead} imaginó: {stmt}",
            })
            return events

        if sci is None or not sci.check_and_consume_research_budget(lead, cur_tick, enforce=True):
            return events

        candidates = self._select_research_candidates(world_server)
        peer = next((c for c in candidates if c != lead), None)

        # 3. Redescubrimiento espontáneo si existe una tecnología perdida históricamente (PDF 1 §11.2)
        unrecovered = [lt for lt in sci.lost_technologies if not lt.get("rediscovered_by_tech_id")]
        if unrecovered and use_rng.random() < 0.30:
            lt = unrecovered[0]
            redisc = sci.rediscover_technology(lt["tech_id"], lead, loc_id, tick=cur_tick, world_server=world_server)
            if redisc.get("success"):
                self.autonomous_rediscoveries_count += 1
                events.append({
                    "type": "autonomous_rediscovery",
                    "tick": cur_tick,
                    "time_str": time_str,
                    "icon": "🏺",
                    "actor": lead,
                    "tech_id": redisc["technology"]["tech_id"],
                    "message": f"🏺 [{time_str} | REDESCUBRIMIENTO] {lead} redescubrió '{redisc['technology']['name']}'.",
                })
                return events

        # 4. Replicación entre pares de tecnologías validadas aún poco difundidas (respetando secreto gremial)
        if self._step_seq % 3 == 0:
            for tid, tech in list(sci.technologies.items()):
                if tech.maturity in ("validated", "reproducible", "industrializable") and len(tech.adopters) < 3 and lead not in tech.adopters:
                    inst_id = next(iter(cont.institutions.keys()), None) if (cont and cont.institutions) else None
                    rep = sci.replicate_and_adopt_technology(
                        tech_id=tid,
                        adopter_npc=lead,
                        tick=cur_tick,
                        channel="mentorship",
                        institution_id=inst_id if len(tech.adopters) >= 2 else None,
                        world_server=world_server,
                    )
                    if rep.get("success"):
                        events.append({
                            "type": "autonomous_tech_replication",
                            "tick": cur_tick,
                            "time_str": time_str,
                            "icon": "⚙️",
                            "actor": lead,
                            "tech_id": tid,
                            "maturity": rep["maturity"],
                            "message": f"⚙️ [{time_str} | DIFUSIÓN] {lead} replicó y adoptó '{tech.name}' (madurez: {rep['maturity']}).",
                        })
                        return events

        # 5. Extensión de regla física en Sandbox cuando ya hay corpus empírico suficiente
        if self._step_seq >= 3 and self._step_seq % 4 == 0 and self._anomaly_rules_proposed < 2:
            rule_ev = self._maybe_propose_autonomous_rule_extension(world_server, lead, loc_id, cur_tick, time_str)
            if rule_ev is not None:
                events.append(rule_ev)
                return events

        # 6. Síntesis abierta de nuevo material (incluyendo composición recursiva de materiales emergentes)
        mat_res = OpenMaterialSynthesizer.run_autonomous_material_discovery(
            world_server=world_server,
            lead_npc=lead,
            loc_id=loc_id,
            need=need,
            tick=cur_tick,
            rng=use_rng,
            frame_fn=self._optional_llm_frame_hypothesis,
            peer_npc=peer,
        )
        inv_id = mat_res.get("investigation_id")
        if mat_res.get("discovered"):
            self.autonomous_discoveries_count += 1

        # 7. Invención composable abierta (LLM 4B si online; si no, grafo por puertos tipados o proceso no térmico)
        secret_gid = None
        if self.regime == "mixed_society" and cont and cont.institutions:
            secret_gid = next(iter(cont.institutions.keys()))
            if lead not in cont.institutions[secret_gid].members:
                cont.institutions[secret_gid].members.append(lead)

        llm_open = self.propose_open_ended_invention_via_llm(world_server, lead, loc_id, cur_tick)
        if llm_open is not None:
            tech_res = llm_open
        elif need.pressure_type == "health_pressure" or (self._step_seq % 4 == 2):
            tech_res = OpenProcessInnovator.run_process_innovation(world_server, lead, loc_id, need, cur_tick, use_rng)
            if not tech_res.get("success"):
                tech_res = OpenMachineGraphSynthesizer.synthesize_and_validate(
                    world_server=world_server, inventor_npc=lead, location_id=loc_id,
                    need=need, tick=cur_tick, rng=use_rng,
                    investigation_id=inv_id, secret_guild_id=secret_gid, charge_resources=charge_resources,
                )
        else:
            tech_res = OpenMachineGraphSynthesizer.synthesize_and_validate(
                world_server=world_server, inventor_npc=lead, location_id=loc_id,
                need=need, tick=cur_tick, rng=use_rng,
                investigation_id=inv_id, secret_guild_id=secret_gid, charge_resources=charge_resources,
            )

        if tech_res.get("success"):
            self.autonomous_inventions_count += 1
            if tech_res.get("is_iteration"):
                self.autonomous_iterations_v2_count += 1
            if tech_res.get("obsoleted_tech_id"):
                self.autonomous_obsoleted_count += 1
            t_obj = tech_res["technology"]
            events.append({
                "type": "autonomous_scientific_breakthrough",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "🔬",
                "actor": lead,
                "pressure": need.pressure_type,
                "material_id": mat_res.get("material_id"),
                "tech_id": t_obj["tech_id"],
                "tech_validated": True,
                "is_iteration": bool(tech_res.get("is_iteration")),
                "obsoleted_tech_id": tech_res.get("obsoleted_tech_id"),
                "message": (
                    f"🔬 [{time_str} | INNOVACIÓN ABIERTA ({need.pressure_type})] {lead} "
                    + (f"descubrió '{mat_res['material_name']}' y " if mat_res.get("discovered") else "")
                    + f"validó '{t_obj['name']}' (v{t_obj['version']} -> nuevo ítem '{t_obj['outputs'].get('product_name')}')."
                ),
            })
        elif mat_res.get("discovered"):
            events.append({
                "type": "autonomous_material_discovery",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "⚗️",
                "actor": lead,
                "pressure": need.pressure_type,
                "material_id": mat_res["material_id"],
                "recursive": mat_res.get("recursive", False),
                "message": f"⚗️ [{time_str} | MATERIAL EMERGENTE] {lead} descubrió '{mat_res['material_name']}'.",
            })

        return events

    def step_autonomous_science(self, world_server: Any, cur_tick: int, time_str: str) -> List[Dict[str, Any]]:
        """Pulso periódico autónomo en el bucle tick-a-tick (sin intervención del usuario)."""
        if self.regime == "control":
            return []
        if (cur_tick - self._last_pulse_tick) < self.pulse_interval_ticks:
            return []
        self._last_pulse_tick = cur_tick

        # Comprobar primero cualquier cuaderno heredado de cualquier NPC vivo
        cont = getattr(world_server, "continuity", None)
        if cont is not None and cont.documents:
            for doc in list(cont.documents.values()):
                owner = doc.owner_npc
                if owner and owner in world_server.npcs and doc.skill_snapshot:
                    sid = doc.skill_snapshot.get("skill_id")
                    ag = world_server.active_agents.get(owner)
                    already = bool(ag and getattr(ag.memory, "cortex", None) and sid in ag.memory.cortex.skill_library.skills)
                    if not already:
                        loc_o = world_server.npcs[owner].get("current_location", next(iter(world_server.locations.keys())))
                        doc_evs = self.run_agent_autonomous_research(world_server, owner, loc_o, cur_tick, time_str)
                        if doc_evs:
                            return doc_evs

        candidates = self._select_research_candidates(world_server)
        if not candidates:
            return []
        lead = candidates[(cur_tick // max(1, self.pulse_interval_ticks) + self._step_seq) % len(candidates)]
        loc_id = world_server.npcs.get(lead, {}).get("current_location", next(iter(world_server.locations.keys())))
        return self.run_agent_autonomous_research(world_server, lead, loc_id, cur_tick, time_str, charge_resources=True)

    def run_compressed_generation_pulse(self, world_server: Any, tick: int, rng: random.Random) -> Dict[str, Any]:
        """
        Pulso científico generacional para `MultiscaleSimulationEngine` (décadas/siglos):
        los especialistas vivos de cada generación investigan, inventan, iteran v1->v2->v3,
        replican y archivan conocimientos de forma orgánica sin órdenes externas.
        """
        if self.regime == "control":
            return {"discoveries": 0, "inventions": 0, "iterations": 0, "obsoleted": 0, "rediscoveries": 0}
        candidates = self._select_research_candidates(world_server, rng=rng)
        if not candidates:
            return {"discoveries": 0, "inventions": 0, "iterations": 0, "obsoleted": 0, "rediscoveries": 0}

        lead = rng.choice(candidates)
        loc_id = world_server.npcs.get(lead, {}).get("current_location", next(iter(world_server.locations.keys())))
        before_d = self.autonomous_discoveries_count
        before_i = self.autonomous_inventions_count
        before_it = self.autonomous_iterations_v2_count
        before_ob = self.autonomous_obsoleted_count
        before_rd = self.autonomous_rediscoveries_count

        evs = self.run_agent_autonomous_research(
            world_server=world_server,
            lead=lead,
            loc_id=loc_id,
            cur_tick=tick,
            time_str=f"Año {world_server.chronos.calendar_year}",
            rng=rng,
            charge_resources=False,
        )
        # Además, si existe una tecnología recién validada, permitir que un compañero la replique e institucionalice
        sci = getattr(world_server, "science", None)
        cont = getattr(world_server, "continuity", None)
        if sci is not None and len(candidates) >= 2:
            peer = next((c for c in candidates if c != lead), None)
            if peer:
                for tid, tech in list(sci.technologies.items()):
                    if tech.maturity in ("validated", "reproducible") and peer not in tech.adopters:
                        inst_id = next(iter(cont.institutions.keys()), None) if (cont and cont.institutions) else None
                        sci.replicate_and_adopt_technology(
                            tech_id=tid, adopter_npc=peer, tick=tick,
                            channel="mentorship", institution_id=inst_id, world_server=world_server,
                        )
                        break

        return {
            "events_count": len(evs),
            "discoveries": self.autonomous_discoveries_count - before_d,
            "inventions": self.autonomous_inventions_count - before_i,
            "iterations": self.autonomous_iterations_v2_count - before_it,
            "obsoleted": self.autonomous_obsoleted_count - before_ob,
            "rediscoveries": self.autonomous_rediscoveries_count - before_rd,
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "regime": self.regime,
            "pulse_interval_ticks": self.pulse_interval_ticks,
            "_last_pulse_tick": self._last_pulse_tick,
            "_step_seq": self._step_seq,
            "expressive_ideas_log": list(self.expressive_ideas_log[-50:]),
            "llm_routed_calls": dict(self.llm_routed_calls),
            "open_ended_explorations_count": self.open_ended_explorations_count,
            "autonomous_discoveries_count": self.autonomous_discoveries_count,
            "autonomous_inventions_count": self.autonomous_inventions_count,
            "autonomous_iterations_v2_count": self.autonomous_iterations_v2_count,
            "autonomous_obsoleted_count": self.autonomous_obsoleted_count,
            "autonomous_rediscoveries_count": self.autonomous_rediscoveries_count,
            "_anomaly_rules_proposed": self._anomaly_rules_proposed,
        }

    def load_dict(self, data: Dict[str, Any]):
        if not data:
            return
        self.regime = str(data.get("regime", self.regime))
        self.pulse_interval_ticks = max(8, int(data.get("pulse_interval_ticks", self.pulse_interval_ticks)))
        self._last_pulse_tick = int(data.get("_last_pulse_tick", -999))
        self._step_seq = int(data.get("_step_seq", 0))
        self.expressive_ideas_log = list(data.get("expressive_ideas_log", []))
        if isinstance(data.get("llm_routed_calls"), dict):
            self.llm_routed_calls.update({k: int(v) for k, v in data["llm_routed_calls"].items()})
        self.open_ended_explorations_count = int(data.get("open_ended_explorations_count", 0))
        self.autonomous_discoveries_count = int(data.get("autonomous_discoveries_count", 0))
        self.autonomous_inventions_count = int(data.get("autonomous_inventions_count", 0))
        self.autonomous_iterations_v2_count = int(data.get("autonomous_iterations_v2_count", 0))
        self.autonomous_obsoleted_count = int(data.get("autonomous_obsoleted_count", 0))
        self.autonomous_rediscoveries_count = int(data.get("autonomous_rediscoveries_count", 0))
        self._anomaly_rules_proposed = int(data.get("_anomaly_rules_proposed", 0))
