"""
Driver Autónomo de Ciencia, Invención, Estudio de Legados y Enrutamiento 2B/4B
(`core/science_autonomy.py`) — cierra el bucle autónomo de PDF 1 §§3–5, 12, 13.1 y 14.

Conecta `ScienceAndInventionEngine`, `GenerationalContinuityEngine` y `WorldRuleExtensionEngine`
directamente al bucle `AutonomousSimulationEngine.step()` para que los NPCs, por iniciativa
propia y sin comandos externos:
  1. Estudien cuadernos técnicos heredados (`study_inherited_document`) y adquieran habilidades reales.
  2. Observen problemas prácticos de su entorno/época, inicien investigaciones científicas,
     formulen hipótesis competidoras (usando enrutamiento 2B/4B si el LLM está online o síntesis
     grounded determinista offline), ejecuten experimentos respetando presupuestos individuales,
     registren materiales emergentes, validen invenciones funcionales (consumiendo recursos reales)
     y repliquen innovaciones de pares respetando barreras de secreto gremial.
  3. Detecten anomalías persistentes y propongan extensiones de reglas físicas evaluadas en Sandbox.
  4. Soporten los 4 regímenes experimentales de PDF 1 §13.1:
     - `control`: sin investigación científica autónoma.
     - `expressive_only`: los NPCs expresan ideas narrativas sin validación operativa ni registro.
     - `scientific_autonomous`: ciclo científico completo + validación física determinista.
     - `mixed_society`: solo una facción/élite investiga y protege sus inventos con secreto gremial.
"""
from typing import Any, Dict, List, Optional
import logging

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

# Problemas prácticos reales del mundo que los NPCs pueden observar según su época/oficio
_AUTONOMOUS_RESEARCH_PROBES: List[Dict[str, Any]] = [
    {
        "probe_id": "refractory_kiln",
        "observation": "Los hornos de barro común se agrietan al superar 800 °C y elevan las piezas rotas.",
        "question": "¿Qué combinación mineral soporta más de 1200 °C sin fracturarse?",
        "false_hyp": ("Añadir viruta de roble a la arcilla endurece la cámara a 880 °C.", {"ratios": {"arcilla": 0.60, "madera_roble": 0.40}, "firing_temp_c": 880.0, "duration_ticks": 8}),
        "true_hyp": ("Sinterizar arcilla con arena de sílice y cal crea un compuesto refractario (>1200 °C).", {"ratios": {"arcilla": 0.45, "arena_silice": 0.40, "cal": 0.15}, "firing_temp_c": 880.0, "duration_ticks": 8}),
        "target_prop": "thermal_resistance_c",
        "target_val": 1200.0,
        "material_id": "refractario_autonomo",
        "material_name": "Compuesto Refractario de Sílice y Cal",
        "invention": {
            "name": "Horno Refractario de Alta Temperatura",
            "description": "Horno con revestimiento refractario descubierto autónomamente.",
            "problem_solved": "coccion_alta_temperatura",
            "components": [
                {"component_id": "forro", "mechanism_id": "revestimiento_termico", "material_id": "refractario_autonomo", "quantity": 2},
                {"component_id": "camara", "mechanism_id": "horno_barro", "material_id": "arcilla", "quantity": 1},
            ],
            "connections": [{"from_comp": "forro", "from_port": "contained_thermal", "to_comp": "camara", "to_port": "thermal"}],
            "energy_source_id": "carbon_horno",
            "operating_temp_c": 1050.0,
            "outputs": {"product_name": "Cerámica Vitrificada Refractaria"},
        },
    },
    {
        "probe_id": "bronze_alloy_press",
        "observation": "Las piezas de cobre puro se deforman bajo carga mecánica repetida en el taller.",
        "question": "¿Aleando cobre con estaño aumenta la dureza por encima de 5.0?",
        "false_hyp": ("Cocer cobre con fibras de lino a 900 °C eleva su dureza por encima de 5.0.", {"ratios": {"cobre": 0.65, "fibras_lino": 0.35}, "firing_temp_c": 900.0, "duration_ticks": 8}),
        "true_hyp": ("Fundir 88% cobre con 12% estaño a 900 °C produce una aleación dura (>5.0).", {"ratios": {"cobre": 0.88, "estano": 0.12}, "firing_temp_c": 900.0, "duration_ticks": 8}),
        "target_prop": "hardness",
        "target_val": 5.0,
        "material_id": "aleacion_cobre_estano_emergente",
        "material_name": "Aleación Endurecida de Cobre y Estaño",
        "invention": {
            "name": "Prensa Hidráulica de Husillo Reforzado",
            "description": "Prensa mecánica accionada por corriente hidráulica con engranajes endurecidos.",
            "problem_solved": "prensado_mecanico_continuo",
            "components": [
                {"component_id": "rueda", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1},
                {"component_id": "prensa", "mechanism_id": "prensa_palanca", "material_id": "aleacion_cobre_estano_emergente", "quantity": 1},
            ],
            "connections": [{"from_comp": "rueda", "from_port": "mechanical", "to_comp": "prensa", "to_port": "mechanical"}],
            "energy_source_id": "corriente_fluvial",
            "operating_temp_c": 45.0,
            "outputs": {"product_name": "Pieza Metálica Prensada"},
        },
    },
    {
        "probe_id": "carburized_iron",
        "observation": "El hierro forjado simple pierde filo rápido al trabajar piedra dura.",
        "question": "¿Carburar hierro con carbón vegetal a 1100 °C eleva su dureza por encima de 6.5?",
        "false_hyp": ("Mezclar hierro con madera de roble a 1100 °C endurece la hoja (>6.5).", {"ratios": {"hierro": 0.70, "madera_roble": 0.30}, "firing_temp_c": 1100.0, "duration_ticks": 8}),
        "true_hyp": ("Carburar 92% hierro con 8% carbón vegetal a 1100 °C supera dureza 6.5.", {"ratios": {"hierro": 0.92, "carbon_vegetal": 0.08}, "firing_temp_c": 1100.0, "duration_ticks": 8}),
        "target_prop": "hardness",
        "target_val": 6.5,
        "material_id": "acero_carburado_emergente",
        "material_name": "Hierro Carburado de Alta Dureza",
        "invention": {
            "name": "Transmisión de Engranajes de Acero Carburado",
            "description": "Tren mecánico de alta resistencia acoplado a generador o rueda.",
            "problem_solved": "transmision_alta_carga",
            "components": [
                {"component_id": "rueda", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1},
                {"component_id": "eje", "mechanism_id": "eje_engranaje", "material_id": "acero_carburado_emergente", "quantity": 1},
            ],
            "connections": [{"from_comp": "rueda", "from_port": "mechanical", "to_comp": "eje", "to_port": "mechanical"}],
            "energy_source_id": "corriente_fluvial",
            "operating_temp_c": 55.0,
            "outputs": {"product_name": "Engranaje de Precisión Carburado"},
        },
    },
]


class ScienceAutonomyDriver:
    """
    Ejecuta el ciclo científico autónomo de los NPCs durante la simulación continua,
    enrutando tareas creativas a 2B/4B cuando el LLM local está disponible y validando
    siempre con `PhysicalWorldModel` determinista.
    """

    def __init__(self, regime: str = "scientific_autonomous", pulse_interval_ticks: int = 96):
        self.regime: str = regime   # control | expressive_only | scientific_autonomous | mixed_society
        self.pulse_interval_ticks: int = max(8, int(pulse_interval_ticks))
        self._last_pulse_tick: int = -999
        self._probe_cursor: int = 0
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
        self._open_combo_cursor: int = 0
        self._anomaly_proposed: bool = False

    def _select_research_candidates(self, world_server: Any) -> List[str]:
        """Selecciona NPCs con inclinación técnica/erudita/artesanal (respetando `mixed_society`)."""
        active_names = list(world_server.active_agents.keys())
        if len(active_names) < 2:
            # Si todavía hay pocos agentes hidratados, tomar candidatos del censo vivo
            active_names = list(world_server.npcs.keys())[:6]
        if not active_names:
            return []

        tech_kws = ("herrer", "artes", "ingenier", "científ", "cientif", "físic", "fisic", "erudit", "alquim", "técnic", "tecnic", "maestr", "panad", "botic", "médic", "medic", "archiv")
        prioritized = [
            n for n in active_names
            if any(k in (world_server.npcs.get(n, {}).get("role") or "").lower() for k in tech_kws)
        ]
        pool = prioritized if len(prioritized) >= 2 else active_names
        if self.regime == "mixed_society":
            # En sociedad mixta, solo la mitad (élite/gremio investigador) conduce ciencia activa
            half = max(1, len(pool) // 2)
            return pool[:half]
        return pool

    def _optional_llm_frame_hypothesis(self, world_server: Any, task_key: str,
                                       fallback_statement: str) -> str:
        """
        Enruta redacción creativa al router dual 2B/4B real de `LMBionicClient.request_structured_json`
        (PDF 1 §12: fast 2B para clasificación/variación, primary 4B para hipótesis/contradicciones)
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
        mats = list(sci.physics.materials.keys())[:10]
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
                                                  loc_id: str, cur_tick: int, time_str: str) -> List[Dict[str, Any]]:
        """
        Más allá de las 3 sondas iniciales, combina dinámicamente procesos físicos no térmicos
        y mecanismos del catálogo disponibles en la época activa (o propuestas abiertas del LLM 4B).
        """
        sci = getattr(world_server, "science", None)
        if sci is None:
            return []

        # 1. Si el LLM local está online, intentar primero un diseño completamente abierto vía 4B
        llm_res = self.propose_open_ended_invention_via_llm(world_server, lead, loc_id, cur_tick)
        if llm_res is not None:
            t_name = llm_res["technology"]["name"]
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

        # 2. Exploración combinatoria determinista sobre procesos y mecanismos reales del catálogo
        combos = [
            {
                "kind": "process",
                "process_type": "destilacion_refinado",
                "inputs": {"agua": 6.0, "fibras_lino": 2.0},
                "energy_source_id": "lena_fuego",
                "ambient_temp_c": 95.0,
                "tech_name": "Alambique Modular de Refinado",
                "problem": "refinado_extractos",
                "components": [{"component_id": "alamb", "mechanism_id": "recipiente_destilacion", "material_id": "cobre", "quantity": 1}],
                "connections": [],
                "operating_temp_c": 120.0,
                "product": "Extracto Destilado Puro",
            },
            {
                "kind": "process",
                "process_type": "circuito_electrico",
                "inputs": {"cobre": 2.0, "silicio_puro": 1.0},
                "energy_source_id": "red_electrica",
                "ambient_temp_c": 25.0,
                "tech_name": "Generador Hidromecánico Modular",
                "problem": "generacion_electrica",
                "components": [
                    {"component_id": "rueda", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1},
                    {"component_id": "gen", "mechanism_id": "turbina_generador", "material_id": "cobre", "quantity": 1},
                ],
                "connections": [{"from_comp": "rueda", "from_port": "mechanical", "to_comp": "gen", "to_port": "mechanical"}],
                "operating_temp_c": 65.0,
                "product": "Módulo Generador de Corriente",
            },
            {
                "kind": "process",
                "process_type": "hilado_textil",
                "inputs": {"fibras_lino": 8.0},
                "energy_source_id": "corriente_fluvial",
                "ambient_temp_c": 22.0,
                "tech_name": "Telar de Transmisión Hidráulica",
                "problem": "produccion_textil_escalable",
                "components": [
                    {"component_id": "rueda", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1},
                    {"component_id": "eje", "mechanism_id": "eje_engranaje", "material_id": "hierro", "quantity": 1},
                ],
                "connections": [{"from_comp": "rueda", "from_port": "mechanical", "to_comp": "eje", "to_port": "mechanical"}],
                "operating_temp_c": 35.0,
                "product": "Paño Hilado Mecánicamente",
            },
        ]
        if self._open_combo_cursor >= len(combos):
            return []
        c = combos[self._open_combo_cursor]
        self._open_combo_cursor += 1
        self.open_ended_explorations_count += 1

        proc_eval = sci.physics.evaluate_process(
            process_type=c["process_type"],
            inputs=c["inputs"],
            energy_source_id=c["energy_source_id"],
            ambient_temp_c=c["ambient_temp_c"],
            seed_tag=f"open_{cur_tick}_{self._open_combo_cursor}",
        )
        if not proc_eval.get("valid"):
            return []

        tech_res = sci.propose_and_validate_invention(
            name=c["tech_name"],
            description=f"Combinación exploratoria validada sobre proceso '{c['process_type']}' (rendimiento {proc_eval.get('yield_ratio')}).",
            inventor_npc=lead,
            location_id=loc_id,
            problem_solved=c["problem"],
            components=c["components"],
            connections=c["connections"],
            energy_source_id="corriente_fluvial" if c["energy_source_id"] == "red_electrica" and "rueda_hidraulica" in str(c["components"]) else c["energy_source_id"],
            operating_temp_c=c["operating_temp_c"],
            outputs={"product_name": c["product"], "process_eval": proc_eval},
            tick=cur_tick,
            world_server=world_server,
            charge_resources=False,
        )
        if tech_res.get("success"):
            return [{
                "type": "open_ended_combinatorial_invention",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "⚗️",
                "actor": lead,
                "process_type": c["process_type"],
                "tech_id": tech_res["technology"]["tech_id"],
                "message": f"⚗️ [{time_str} | EXPLORACIÓN ABIERTA] {lead} validó proceso '{c['process_type']}' y construyó '{c['tech_name']}'.",
            }]
        return []

    def step_autonomous_science(self, world_server: Any, cur_tick: int, time_str: str) -> List[Dict[str, Any]]:
        """Pulso periódico de estudio de documentos heredados, ciencia autónoma e invención."""
        if self.regime == "control":
            return []
        if (cur_tick - self._last_pulse_tick) < self.pulse_interval_ticks:
            return []
        self._last_pulse_tick = cur_tick

        events: List[Dict[str, Any]] = []

        # 1. Estudio autónomo de documentos técnicos heredados (PDF 2 §12.3: heredar != saber)
        cont = getattr(world_server, "continuity", None)
        if cont is not None and cont.documents:
            for doc in list(cont.documents.values()):
                owner = doc.owner_npc
                if not owner or owner not in world_server.npcs:
                    continue
                if doc.skill_snapshot:
                    sid = doc.skill_snapshot.get("skill_id")
                    ag = world_server.active_agents.get(owner)
                    already = bool(ag and getattr(ag.memory, "cortex", None) and sid in ag.memory.cortex.skill_library.skills)
                    if not already:
                        st_res = cont.study_inherited_document(world_server, owner, doc.doc_id, tick=cur_tick)
                        if st_res.get("success"):
                            events.append({
                                "type": "inherited_doc_studied",
                                "tick": cur_tick,
                                "time_str": time_str,
                                "icon": "📖",
                                "actor": owner,
                                "doc_id": doc.doc_id,
                                "message": f"📖 [{time_str} | LEGADO] {owner} estudió el cuaderno heredado '{doc.title}' y dominó la técnica.",
                            })
                            break

        candidates = self._select_research_candidates(world_server)
        if not candidates:
            return events

        lead = candidates[cur_tick % len(candidates)]
        loc_id = world_server.npcs.get(lead, {}).get("current_location", next(iter(world_server.locations.keys())))

        # 2. Régimen `expressive_only` (PDF 1 §13.1): solo ideas narrativas, cero validación operativa
        if self.regime == "expressive_only":
            probe = _AUTONOMOUS_RESEARCH_PROBES[self._probe_cursor % len(_AUTONOMOUS_RESEARCH_PROBES)]
            self._probe_cursor += 1
            idea = {
                "tick": cur_tick,
                "npc": lead,
                "statement": self._optional_llm_frame_hypothesis(world_server, "classify_observation", probe["true_hyp"][0]),
                "validated": False,
            }
            self.expressive_ideas_log.append(idea)
            events.append({
                "type": "expressive_idea_only",
                "tick": cur_tick,
                "time_str": time_str,
                "icon": "💭",
                "actor": lead,
                "message": f"💭 [{time_str} | IDEA NO VALIDADA] {lead} imaginó: {idea['statement']}",
            })
            return events

        # 3. Regímenes científicos reales (`scientific_autonomous` y `mixed_society`)
        sci = getattr(world_server, "science", None)
        if sci is None:
            return events

        # 3a. Si existe una tecnología validada aún sin suficiente replicación, un par intenta replicarla
        for tid, tech in list(sci.technologies.items()):
            if tech.maturity in ("validated", "reproducible", "industrializable") and len(tech.adopters) < 3:
                peers = [n for n in (list(world_server.active_agents.keys()) or list(world_server.npcs.keys())[:8]) if n not in tech.adopters]
                if peers:
                    adopter = peers[0]
                    inst_id = next(iter(cont.institutions.keys()), None) if (cont and cont.institutions) else None
                    rep = sci.replicate_and_adopt_technology(
                        tech_id=tid,
                        adopter_npc=adopter,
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
                            "actor": adopter,
                            "tech_id": tid,
                            "maturity": rep["maturity"],
                            "message": f"⚙️ [{time_str} | CIENCIA] {adopter} replicó y adoptó '{tech.name}' (madurez: {rep['maturity']}).",
                        })
                        return events

        # 3b. Avanzar el ciclo de investigación/descubrimiento/invención sobre la sonda actual
        if self._probe_cursor < len(_AUTONOMOUS_RESEARCH_PROBES):
            probe = _AUTONOMOUS_RESEARCH_PROBES[self._probe_cursor]
            if not sci.check_and_consume_research_budget(lead, cur_tick, enforce=True):
                return events

            # Comprobar si ya se investigó esta sonda
            inv = sci.start_investigation(
                lead_npc=lead,
                location_id=loc_id,
                observation=probe["observation"],
                question=probe["question"],
                tick=cur_tick,
                world_server=world_server,
            )
            f_stmt = self._optional_llm_frame_hypothesis(world_server, "generate_competing_hypotheses", probe["false_hyp"][0])
            t_stmt = self._optional_llm_frame_hypothesis(world_server, "generate_competing_hypotheses", probe["true_hyp"][0])

            h_false = sci.propose_hypothesis(
                inv.investigation_id, lead, f_stmt,
                probe["target_prop"], "threshold_gt", probe["target_val"],
                probe["false_hyp"][1], tick=cur_tick, initial_confidence=0.68, world_server=world_server,
            )
            h_true = sci.propose_hypothesis(
                inv.investigation_id, lead, t_stmt,
                probe["target_prop"], "threshold_gt", probe["target_val"],
                probe["true_hyp"][1], tick=cur_tick, initial_confidence=0.55, world_server=world_server,
            )
            sci.run_material_experiment(h_false.hypothesis_id, lead, tick=cur_tick, world_server=world_server)
            t_ok = sci.run_material_experiment(h_true.hypothesis_id, lead, tick=cur_tick, world_server=world_server)

            if t_ok.passed:
                # Replicación independiente por un segundo candidato si existe
                if len(candidates) >= 2:
                    peer = [c for c in candidates if c != lead][0]
                    sci.run_material_experiment(h_true.hypothesis_id, peer, tick=cur_tick, world_server=world_server)
                sci.register_discovered_material(
                    inv.investigation_id, probe["material_id"], probe["material_name"],
                    t_ok.trial_id, lead, tick=cur_tick, world_server=world_server,
                )
                inv_spec = probe["invention"]
                secret_gid = None
                if self.regime == "mixed_society" and cont and cont.institutions:
                    secret_gid = next(iter(cont.institutions.keys()))
                    # Asegurar que el inventor pertenece a esa institución protectora
                    if lead not in cont.institutions[secret_gid].members:
                        cont.institutions[secret_gid].members.append(lead)
                tech_res = sci.propose_and_validate_invention(
                    name=inv_spec["name"],
                    description=inv_spec["description"],
                    inventor_npc=lead,
                    location_id=loc_id,
                    problem_solved=inv_spec["problem_solved"],
                    components=inv_spec["components"],
                    connections=inv_spec["connections"],
                    energy_source_id=inv_spec["energy_source_id"],
                    operating_temp_c=inv_spec["operating_temp_c"],
                    outputs=inv_spec["outputs"],
                    tick=cur_tick,
                    investigation_id=inv.investigation_id,
                    secret_guild_id=secret_gid,
                    world_server=world_server,
                    charge_resources=True,
                )
                self._probe_cursor += 1
                events.append({
                    "type": "autonomous_scientific_breakthrough",
                    "tick": cur_tick,
                    "time_str": time_str,
                    "icon": "🔬",
                    "actor": lead,
                    "material_id": probe["material_id"],
                    "tech_validated": bool(tech_res.get("success")),
                    "message": (
                        f"🔬 [{time_str} | DESCUBRIMIENTO AUTÓNOMO] {lead} refutó hipótesis errónea, descubrió "
                        f"'{probe['material_name']}' y validó '{inv_spec['name']}'."
                    ),
                })
                return events

        # 3c. Anomalía autónoma -> propuesta de extensión de reglas DSL evaluada en Sandbox
        re_eng = getattr(world_server, "rule_extensions", None)
        if re_eng is not None and not self._anomaly_proposed and len(sci.hypotheses) >= 2 and sci.trials:
            self._anomaly_proposed = True
            h_ids = list(sci.hypotheses.keys())[:2]
            t_id = next(iter(sci.trials.keys()))
            anom = re_eng.register_anomaly(
                observer_npc=lead,
                domain="material_blend",
                description="Discrepancia térmica observada en compuestos de grafito y arena de sílice a >=950 °C.",
                observed_discrepancy=0.16,
                tick=cur_tick,
                location_id=loc_id,
                trial_ids=[t_id],
            )
            rule = re_eng.propose_rule_extension(
                name="Sinergia Carburo-Silícica Autónoma",
                domain="material_blend",
                proposer_npc=lead,
                condition={"required_materials": ["grafito", "arena_silice"], "min_temp_c": 950.0},
                effect={"add_thermal_resistance_c": 180.0, "add_hardness": 0.6},
                justifying_anomalies=[anom.anomaly_id],
                competing_hypothesis_ids=h_ids,
                supporting_trial_ids=[t_id],
                tick=cur_tick,
            )
            val = re_eng.sandbox_validate_and_activate(rule.rule_id, sci, tick=cur_tick, world_server=world_server)
            if val.get("success"):
                events.append({
                    "type": "autonomous_rule_extension",
                    "tick": cur_tick,
                    "time_str": time_str,
                    "icon": "📐",
                    "actor": lead,
                    "rule_id": rule.rule_id,
                    "model_version": val.get("model_version"),
                    "message": f"📐 [{time_str} | MODELO FÍSICO] {lead} amplió el modelo físico en sandbox -> v{val.get('model_version')}.",
                })
                return events

        # 3d. Exploración abierta (LLM 4B o combinatoria sobre procesos no térmicos del catálogo)
        open_evs = self._run_open_ended_combinatorial_exploration(world_server, lead, loc_id, cur_tick, time_str)
        events.extend(open_evs)
        return events
