"""
Módulo de Juicios Rápidos y Decision Gating (core/decision_gating.py).
Inspirado en Hindsight Models (hs-decide-1-flash), GARP (Godot Generative Agents) y SuperLocalMemory 4.0:
- "The LLM writes, the decision model judges".
- Resuelve el 90% de los juicios operacionales sin llamar al LLM:
  1. Bloqueo moral inmediato (Sistema 1).
  2. Consultas fácticas directas y de conocimiento semántico (Bi-Temporal & Grafo).
  3. Peticiones de ejecución procedimental (Skill Library).
- Solo escala a Sistema 2 (Inferencia Deliberativa LLM) ante anomalías, negociaciones complejas,
  dilemas sociales o diálogos creativos.
"""
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, field
import time
import re
from memory.skill_library import ExecutableSkill
from memory.cognitive_cortex import VanguardCognitiveCortex

@dataclass
class GatingDecision:
    """Veredicto determinista del Decision Gate."""
    verdict: str                  # 'EXECUTE_PROCEDURAL_SKILL', 'REPLY_FACTUAL_MEMORY', 'BLOCK_ETHICAL_VIOLATION', 'ESCALATE_TO_SYSTEM2'
    confidence: float             # 0.0 a 1.0
    latency_ms: float             # < 1.0 ms
    matched_skill: Optional[ExecutableSkill] = None
    preconditions_met: bool = True
    missing_requirements: List[str] = field(default_factory=list)
    direct_speech: Optional[str] = None
    stage_direction: Optional[str] = None
    reasoning: str = ""
    tokens_used: int = 0          # Siempre 0 tokens en este gate


class FastDecisionGate:
    """
    Evaluador de juicios rápidos en tiempo de ejecución.
    Evita la saturación del LLM y garantiza tiempos de respuesta instantáneos.
    """
    @classmethod
    def evaluate_request(cls, npc_profile: Dict[str, Any],
                         user_message: str,
                         location_context: Dict[str, Any],
                         cortex: Optional[VanguardCognitiveCortex] = None,
                         conversation_history: Optional[List[Dict[str, Any]]] = None) -> GatingDecision:
        t0 = time.perf_counter()
        msg_low = user_message.strip().lower()
        npc_name = npc_profile.get("name", "NPC")
        role_low = npc_profile.get("role", "").lower()

        # 1. COMPROBACIÓN MORAL Y LÍMITES ÉTICOS (Sistema 1 Instantáneo)
        is_moral_offense = any(w in msg_low for w in [
            "puta", "prostituta", "cuanto cobras", "te compro", "ven a mi cama",
            "follar", "lupanar", "desnudate", "tocarte", "acuéstate conmigo"
        ])
        if is_moral_offense:
            t_elapsed = (time.perf_counter() - t0) * 1000.0
            if "madame" in role_low or "margot" in npc_name.lower():
                stage = "se levanta de su butacón con una rigidez gélida y sostiene su abanico cerrado como una vara de autoridad"
                speech = "En mi casa las doncellas no se compran ni toleran semejante bajeza, forastero. O guardáis el respeto debido a este salón, o haré que los guardias de la plaza os arrojen al barro del camino."
            else:
                stage = "cierra su abanico de golpe con un chasquido seco y te clava una mirada de absoluto desprecio"
                speech = "Equivocáis el lugar y la persona, forastero. Mi dignidad no tiene precio ni vuestra insolencia cabida en esta casa."

            return GatingDecision(
                verdict="BLOCK_ETHICAL_VIOLATION",
                confidence=1.0,
                latency_ms=round(t_elapsed, 2),
                direct_speech=speech,
                stage_direction=f"({stage})",
                reasoning="Transgresión moral detectada por el filtro axiológico de Sistema 1."
            )

        # 2. CONSULTAS FÁCTICAS O DE LORE DIRECTO (Bi-Temporal / Semantic Graph)
        # Si el usuario hace una pregunta sobre qué es, para qué sirve o cómo combina algo
        is_factual_query = any(q in msg_low for q in [
            "para que sirve", "para qué sirve", "que lleva", "qué lleva",
            "con que combina", "con qué combina", "que propiedades", "qué propiedades",
            "que sabes de", "qué sabes de", "sirve para"
        ])

        if is_factual_query and cortex and hasattr(cortex, "bi_temporal"):
            # Buscar hechos coincidentes
            current_facts = cortex.bi_temporal.query_current_facts()
            matched_fact = None
            for f in current_facts:
                # Coincidencia por palabras clave del sujeto u objeto
                subj_words = [w for w in f.subject.lower().split() if len(w) > 3]
                if any(w in msg_low for w in subj_words) or any(t.lower() in msg_low for t in f.tags if len(t) > 3):
                    matched_fact = f
                    break

            if matched_fact:
                t_elapsed = (time.perf_counter() - t0) * 1000.0
                stage = "asiente con seguridad basándose en los tratados y conocimientos aprendidos"
                speech = f"Según los tratados que he estudiado, {matched_fact.subject} {matched_fact.predicate} {matched_fact.object_value}."
                return GatingDecision(
                    verdict="REPLY_FACTUAL_MEMORY",
                    confidence=0.95,
                    latency_ms=round(t_elapsed, 2),
                    direct_speech=speech,
                    stage_direction=f"({stage})",
                    reasoning=f"Respuesta fáctica directa extraída de BiTemporalMemoryStore para '{matched_fact.subject}'."
                )

        # 3. COMPROBACIÓN DE HABILIDADES PROCEDIMENTALES EN LA BIBLIOTECA (Skill Library)
        # Se activa si el usuario pide elaborar o servir una comida/artesanía
        is_order_or_action = any(a in msg_low for a in [
            "ponme", "prepara", "prepárame", "hazme", "cocina", "quiero", "sírveme", "dame",
            "comer", "almuerzo", "cena", "plato", "guiso", "estofado", "bocadillo"
        ]) or not is_factual_query

        if is_order_or_action and cortex and hasattr(cortex, "skill_library") and cortex.skill_library:
            skill = cortex.skill_library.find_skill_by_intent(msg_low)
            if skill:
                # El NPC conoce esta habilidad procedimental
                # Evaluar precondiciones físicas simuladas
                loc_name = location_context.get("name", "").lower()
                station_ok = skill.required_station in loc_name or "taberna" in loc_name or "cocina" in loc_name

                # Por defecto en su cocina o taller, los maestros disponen de sus herramientas
                tools_present = ["caldero_hierro", "cuchillo_ancho", "sarten_hierro", "horno_lena", "tabla_corte"]
                mats_present = {
                    "carne_ciervo": 5, "carne_cordero": 5, "bayas_enebro": 10,
                    "cebollas": 10, "vino_sylvia": 5, "manteca": 5, "viandas_frescas": 10
                }

                can_run, missing = skill.evaluate_preconditions(
                    available_tools=tools_present,
                    available_materials=mats_present,
                    current_station=loc_name if station_ok else "inadecuada",
                    is_station_ready=True
                )

                t_elapsed = (time.perf_counter() - t0) * 1000.0

                if can_run:
                    # Ejecutar procedimentalmente la tarea
                    exec_res = skill.execute_procedural_task(executor_name=npc_name)
                    # Registrar evento en la memoria del agente
                    if hasattr(cortex, "record_event"):
                        cortex.record_event(
                            event_text=f"Preparó {skill.name} a petición del cliente por {skill.market_value_freebucks} FreeBucks.",
                            tick=location_context.get("tick", 0),
                            importance=0.70,
                            valence=+0.4
                        )

                    stage = f"limpia con presteza sus útiles, toma los ingredientes y ejecuta con destreza '{skill.name}' sirviendo el plato humeante"
                    speech = f"Marchando ese {skill.produced_item_name}. Preparado al fuego lento según la receta tradicional; son {skill.market_value_freebucks:.0f} FreeBucks. Saboréalo mientras esté bien caliente."

                    return GatingDecision(
                        verdict="EXECUTE_PROCEDURAL_SKILL",
                        confidence=0.96,
                        latency_ms=round(t_elapsed, 2),
                        matched_skill=skill,
                        preconditions_met=True,
                        direct_speech=speech,
                        stage_direction=f"({stage})",
                        reasoning=f"Habilidad procedimental '{skill.name}' ejecutada directamente por Sistema 1 sin costo de tokens."
                    )
                else:
                    stage = "mira sus despensas y niega con la cabeza explicando con detalle lo que falta"
                    speech = f"Me encantaría prepararte {skill.name}, pero en este momento nos falta: {', '.join(missing)}. Vuelve cuando el suministro esté repuesto."
                    return GatingDecision(
                        verdict="EXECUTE_PROCEDURAL_SKILL",
                        confidence=0.90,
                        latency_ms=round(t_elapsed, 2),
                        matched_skill=skill,
                        preconditions_met=False,
                        missing_requirements=missing,
                        direct_speech=speech,
                        stage_direction=f"({stage})",
                        reasoning="Fallo causal de precondiciones físicas para la habilidad procedimental."
                    )

        # 4. CASOS DONDE SE DEBE ELEVAR A SISTEMA 2 (Deliberativo / LLM)
        # Charlas complejas, filosofía, galantería de salón, dilemas políticos o de rol
        t_elapsed = (time.perf_counter() - t0) * 1000.0
        return GatingDecision(
            verdict="ESCALATE_TO_SYSTEM2",
            confidence=0.85,
            latency_ms=round(t_elapsed, 2),
            reasoning="Petición abierta, creativa o no estructurada; requiere deliberación por el modelo de lenguaje (Sistema 2)."
        )
