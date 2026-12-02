"""
Motor de Aprendizaje Experiencial por Práctica Laboral y Reflexión ante Fallos (core/experiential_learning.py — Fase 4).
Inspirado en ExpeL (arXiv:2308.10144) y Reflexion (arXiv:2303.11366):
- Cada jornada laboral, elaboración artesanal, práctica de hobby o fallo causal (temporal, falta de
  material, insolvencia, falta de técnica) se registra como trayectoria episódica real.
- Ante fallos (Reflexion): genera una autorreflexión correctiva verificable y asienta una regla
  'leccion_experiencial' en BiTemporalMemoryStore, elevando además epistemic_hunger para motivar
  estudio autodirigido (STUDY_SELF_DIRECTED).
- Tras práctica repetida exitosa (ExpeL): destila insights de maestría práctica que incrementan la
  destreza real del oficio, actualizan <scratchpad> e influyen en decisiones futuras del GOAP.
"""
from typing import Any, Dict, List, Optional
from core.llm_client import call_structured_json


class ExperientialLearningEngine:
    """Extrae lecciones reutilizables de la práctica diaria del oficio y de los fallos reales."""

    @classmethod
    def get_active_lessons(cls, cortex: Any, limit: int = 5) -> List[str]:
        """Recupera las lecciones experienciales vigentes aprendidas por el NPC."""
        if not cortex or not hasattr(cortex, "bi_temporal"):
            return []
        facts = [
            f for f in cortex.bi_temporal.query_current_facts()
            if f.predicate.startswith("leccion_experiencial")
        ]
        return [f.object_value for f in facts[-limit:]]

    @classmethod
    def record_experience(cls,
                          agent: Any,
                          activity: str,
                          outcome_success: bool,
                          context_details: str,
                          current_tick: int,
                          domain: str = "oficio",
                          llm_client: Optional[Any] = None,
                          skill_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Registra una trayectoria de práctica/trabajo/fallo y destila una lección ExpeL o Reflexion.
        """
        cortex = getattr(agent.memory, "cortex", None)
        if not cortex:
            return {"recorded": False, "lesson_extracted": None}

        ctx_low = f"{activity} {context_details}".lower()
        val = +0.28 if outcome_success else -0.35
        imp = 0.55 if outcome_success else 0.72

        clean_dom = "".join(ch if ch.isalnum() else "_" for ch in domain.lower()).strip("_") or "general"
        pred_key = f"leccion_experiencial:{clean_dom}"
        prev_ref_map = getattr(cortex, "_last_reflexion_by_domain", {})
        last_ref_tick, last_ref_text = prev_ref_map.get(clean_dom, (-9999, ""))

        # Evitar explosión de eventos ONNX cuando un fallo recurrente (ej. temporal) se repite en ticks cercanos
        is_repeat_failure = (not outcome_success) and ((current_tick - last_ref_tick) < 96)

        ev_text = (
            f"Práctica de {domain} (T-{current_tick}): {activity} — resultado={'éxito' if outcome_success else 'contratiempo'}. "
            f"Detalle: {context_details}."
        )
        ev_item = cortex.record_event(
            event_text=ev_text,
            tick=current_tick,
            importance=0.52 if is_repeat_failure else imp,
            valence=val,
            entities=[agent.name, domain, activity[:40]],
            provenance="direct_experience",
            metadata={"experience_domain": domain, "outcome_success": outcome_success},
            lazy_embed=(outcome_success or is_repeat_failure),
        )

        # Contador O(1) de trayectorias exitosas por dominio (evita escanear cortex.items en cada tick)
        succ_map = getattr(cortex, "_exp_success_counts", None)
        if succ_map is None:
            succ_map = {}
            cortex._exp_success_counts = succ_map
        if domain not in succ_map:
            succ_map[domain] = sum(
                1 for m in cortex.items.values()
                if m.is_active and m.metadata.get("experience_domain") == domain and m.metadata.get("outcome_success") is True
            )
        elif outcome_success:
            succ_map[domain] += 1
        domain_successes = succ_map[domain]

        lesson_text: Optional[str] = None
        lesson_type = "none"

        # 1. REFLEXION ante fallo o contratiempo real (con cooldown y deduplicación por dominio)
        if not outcome_success:
            lesson_type = "reflexion_failure"
            if is_repeat_failure:
                # Ya se destiló una lección reciente en este dominio: actualizar pulsión sin duplicar REFLECTION ni ONNX
                if hasattr(agent, "drives"):
                    agent.drives.inject_surprise(0.30)
                return {
                    "recorded": True,
                    "event_id": ev_item.id,
                    "lesson_type": "reflexion_cooldown_skipped",
                    "lesson_extracted": None,
                    "domain_successes": domain_successes,
                }
            # Intentar extracción estructurada con LLM local si está online
            if llm_client and hasattr(llm_client, "request_structured_json"):
                prompt = (
                    f"Eres {agent.name} ({agent.role}). Acabas de sufrir un contratiempo en tu labor:\n"
                    f"- Actividad: {activity}\n- Detalle: {context_details}\n"
                    "Extrae en 1 sola frase concreta la lección práctica para evitarlo en el futuro en JSON:\n"
                    "{\"lesson\": \"regla práctica breve y accionable\"}"
                )
                llm_out = call_structured_json(llm_client, prompt, max_tokens=110, task_type="expel_reflection")
                if isinstance(llm_out, dict) and llm_out.get("lesson"):
                    lesson_text = str(llm_out["lesson"]).strip()

            if not lesson_text:
                if any(k in ctx_low for k in ("tormenta", "nieve", "temporal", "cortad", "viento", "lluvia")):
                    lesson_text = f"Ante temporales en {activity}, acopiar suministros antes y buscar refugio a tiempo."
                elif any(k in ctx_low for k in ("stock", "escas", "plata", "insolv", "harina", "madera", "hierro", "material")):
                    lesson_text = f"Reservar margen de Monedas de Plata y reponer insumos críticos antes de iniciar {activity}."
                elif any(k in ctx_low for k in ("técnica", "tecnica", "receta", "desconoc", "herramienta", "habilidad")):
                    lesson_text = f"Estudiar un tratado técnico en la Academia antes de asumir encargos complejos de {activity}."
                else:
                    lesson_text = f"Ajustar la preparación de {activity} revisando entorno y recursos ({context_details[:60]})."

            # Un fallo real despierta hambre epistémica (impulsa STUDY_SELF_DIRECTED)
            if hasattr(agent, "drives"):
                agent.drives.inject_surprise(0.55)
                if hasattr(agent.drives, "epistemic_hunger"):
                    agent.drives.epistemic_hunger = min(1.0, agent.drives.epistemic_hunger + 0.28)

        # 2. EXPEL tras acumulación de prácticas exitosas en hitos espaciados (2, 5, 10, 20 sesiones)
        elif domain_successes in (2, 5, 10, 20):
            lesson_type = "expel_practice_insight"
            if llm_client and hasattr(llm_client, "request_structured_json"):
                prompt = (
                    f"Eres {agent.name} ({agent.role}). Has completado {domain_successes} sesiones exitosas de '{activity}'.\n"
                    f"Contexto reciente: {context_details}\n"
                    "Destila 1 insight práctico de maestría artesanal en JSON: {\"lesson\": \"...\"}"
                )
                llm_out = call_structured_json(llm_client, prompt, max_tokens=110, task_type="expel_reflection")
                if isinstance(llm_out, dict) and llm_out.get("lesson"):
                    lesson_text = str(llm_out["lesson"]).strip()

            if not lesson_text:
                clean_ctx = context_details.strip().rstrip(".")
                if len(clean_ctx) > 80:
                    clean_ctx = clean_ctx[:80].rsplit(" ", 1)[0].rstrip(",;: ")
                if domain_successes == 2:
                    lesson_text = f"Base práctica en {activity} ({domain_successes} sesiones): confirmar que '{clean_ctx}' mantiene calidad constante."
                elif domain_successes == 5:
                    lesson_text = f"Oficio afianzado ({domain_successes} sesiones de {activity}): encadenar tiempos tras '{clean_ctx}' evita mermas."
                else:
                    lesson_text = f"Maestría probada ({domain_successes} sesiones en {activity}): '{clean_ctx}' consolida reputación sin desperdicio."

            # Elevar maestría SOLO de la habilidad realmente practicada (por skill_id o coincidencia semántica)
            if getattr(cortex, "skill_library", None) and cortex.skill_library.skills:
                target_sk = None
                if skill_id and skill_id in cortex.skill_library.skills:
                    target_sk = cortex.skill_library.skills[skill_id]
                else:
                    act_blob = f"{activity} {context_details}".lower()
                    best_hits = 0
                    for sk in cortex.skill_library.skills.values():
                        sk_tokens = [w for w in f"{sk.name} {sk.category} {sk.produced_item_name}".lower().split() if len(w) > 3]
                        hits = sum(1 for tok in sk_tokens if tok in act_blob)
                        if hits > best_hits:
                            best_hits = hits
                            target_sk = sk
                if target_sk is not None:
                    target_sk.mastery_level = min(1.0, round(target_sk.mastery_level + 0.04, 3))

        if lesson_text:
            # Si la misma lección ya está vigente en este dominio, no duplicar REFLECTION ni bloquear poda
            is_duplicate_lesson = (lesson_text.strip().lower() == last_ref_text.strip().lower())
            if hasattr(cortex, "_last_reflexion_by_domain") and not outcome_success:
                cortex._last_reflexion_by_domain[clean_dom] = (current_tick, lesson_text)

            if not is_duplicate_lesson:
                cortex.bi_temporal.assert_fact(
                    subject=agent.name,
                    predicate=pred_key,
                    object_value=lesson_text,
                    tick=current_tick,
                    source_type="deduction",
                    source_agent=agent.name,
                    confidence=0.92,
                    tags=["expel", "reflexion", domain],
                )
                # Solo proteger la lección más reciente de cada dominio (desproteger versiones previas del mismo dominio)
                for prev_m in cortex.items.values():
                    if prev_m.is_active and prev_m.modality == "REFLECTION" and prev_m.metadata.get("expel_domain") == clean_dom:
                        prev_m.metadata["protected_landmark"] = False

                ref = cortex.record_reflection(
                    insight=f"[{lesson_type.upper()} T-{current_tick}] {lesson_text}",
                    tick=current_tick,
                    inductive_basis=[ev_item.id],
                    valence=+0.35 if outcome_success else -0.10,
                    importance=0.86,
                    lazy_embed=(llm_client is None),
                )
                ref.metadata["protected_landmark"] = True
                ref.metadata["expel_domain"] = clean_dom
                cortex.core_memory.rewrite(
                    label="scratchpad",
                    new_value=f"Lección práctica (T-{current_tick}): {lesson_text[:220]}",
                )

        return {
            "recorded": True,
            "event_id": ev_item.id,
            "lesson_type": lesson_type,
            "lesson_extracted": lesson_text,
            "domain_successes": domain_successes,
        }
