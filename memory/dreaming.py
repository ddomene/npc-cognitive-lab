"""
Módulo de Consolidación Sináptica en Reposo y Computación de Sueño ('Dreaming' Engine — Fase 2).
Inspirado en Letta (Sleep-Time Compute & Dreaming), MemGPT y SuperLocalMemory 4.0:
1. Poda selectiva de eventos triviales y deduplicación semántica/léxica.
2. Clustering temático de recuerdos salientes y síntesis reflexiva inductiva (LLM si está online,
   o síntesis multi-memoria grounded en los hechos reales vividos si está offline).
3. Actualización de Bloques de Memoria Central (<human>, <scratchpad>).
4. Consolidación realista de habilidades procedimentales (solo habilidades practicadas o recién
   estudiadas desde el último ciclo de sueño, evitando inflación pasiva infinita).
5. Conciliación bi-temporal y restauración homeostática/afectiva.
"""
from typing import Dict, List, Any, Optional, Set
from memory.cognitive_cortex import VanguardCognitiveCortex


class SleepTimeDreamingEngine:
    """Motor de consolidación sináptica y reconfiguración mental autónoma durante el sueño."""

    @classmethod
    def execute_sleep_dreaming_cycle(cls, cortex: VanguardCognitiveCortex,
                                     homeostasis_drives, emotional_state,
                                     current_tick: int,
                                     llm_client: Optional[Any] = None) -> Dict[str, Any]:
        active_items = list(cortex.items.values())
        if not active_items:
            return {
                "status": "dormant_no_memories",
                "pruned_count": 0,
                "dedup_count": 0,
                "retained_memories": 0,
                "reflections_synthesized": 0,
                "reflections_content": [],
                "skills_consolidated": [],
                "core_memory_updated": False,
                "active_bitemporal_facts": 0,
                "homeostasis_restored": True,
            }

        # --- FASE 1: PODA DE EVENTOS MENORES Y DEDUPLICACIÓN ---
        pruned_count = 0
        dedup_count = 0
        seen_texts: Set[str] = set()

        for item in active_items:
            if not item.is_active:
                continue
            # Los hitos emocionales/comerciales protegidos (gratitud, estafa, tratados) sobreviven a semanas de poda
            if item.metadata.get("protected_landmark"):
                continue
            if item.modality in ("EVENT", "DIALOGUE") and item.importance < 0.30:
                item.is_active = False
                pruned_count += 1
                continue

            norm_content = item.content.strip().lower()[:70]
            if norm_content in seen_texts:
                item.is_active = False
                dedup_count += 1
            else:
                seen_texts.add(norm_content)

        # --- FASE 2: CLUSTERING Y SÍNTESIS REFLEXIVA INDUCTIVA (SISTEMA 2) ---
        high_salience = [
            m for m in cortex.items.values()
            if m.is_active and m.importance >= 0.60 and m.modality in ("EVENT", "DIALOGUE")
        ]
        high_salience.sort(key=lambda m: (m.tick, m.importance), reverse=True)

        synthesized_reflections: List[str] = []
        synthesis_engine = "none"

        if len(high_salience) >= 2:
            top_batch = high_salience[:5]
            avg_valence = sum(m.emotional_valence for m in top_batch) / len(top_batch)

            # Intentar síntesis reflexiva con el LLM local si está disponible
            llm_ref = None
            if llm_client and hasattr(llm_client, "request_structured_json"):
                ev_lines = "\n".join(f"- [T-{m.tick} | val={m.emotional_valence:+.2f}] {m.content}" for m in top_batch)
                prompt = (
                    f"Eres el proceso de consolidación nocturna (Dreaming) de {cortex.agent_name} ({cortex.role}).\n"
                    f"Experiencias recientes salientes:\n{ev_lines}\n\n"
                    "Sintetiza una conclusión psicológica o práctica breve en JSON:\n"
                    "{\"reflection\": \"1-2 frases concretas que integren los sucesos\", "
                    "\"human_summary\": \"impresión breve sobre el interlocutor si aplica o cadena vacía\"}"
                )
                llm_ref = llm_client.request_structured_json(prompt, max_tokens=220)

            if isinstance(llm_ref, dict) and llm_ref.get("reflection"):
                reflection_text = str(llm_ref["reflection"]).strip()
                synthesis_engine = "llm_dreaming_synthesis"
            else:
                # Síntesis grounded en entidades y sucesos concretos del lote
                entity_freq: Dict[str, int] = {}
                for m in top_batch:
                    for ent in m.associated_entities:
                        if ent != cortex.agent_name.lower():
                            entity_freq[ent] = entity_freq.get(ent, 0) + 1
                top_entities = sorted(entity_freq.items(), key=lambda x: x[1], reverse=True)
                focus_entities = ", ".join(e.capitalize() for e, _ in top_entities[:3]) or "la comunidad"
                tone_concl = (
                    "refuerzan la confianza y la cooperación mutua"
                    if avg_valence > 0.15
                    else ("exigen cautela, verificación y defensa del propio criterio" if avg_valence < -0.15 else "invitan a observar con atención antes de comprometerse")
                )
                lead_summary = top_batch[0].content[:100]
                reflection_text = (
                    f"Consolidación nocturna (T-{current_tick}) sobre {focus_entities}: "
                    f"tras {len(top_batch)} vivencias relevantes (destacando \"{lead_summary}\"), "
                    f"estos episodios {tone_concl}."
                )
                synthesis_engine = "grounded_thematic_dreaming"

            ref_item = cortex.record_reflection(
                insight=reflection_text,
                tick=current_tick,
                inductive_basis=[m.id for m in top_batch],
                valence=round(max(-0.8, min(0.8, avg_valence)), 2),
                importance=0.90,
            )
            synthesized_reflections.append(ref_item.content)

        # --- FASE 3: ACTUALIZACIÓN DE BLOQUES DE MEMORIA CENTRAL (LETTA STYLE) ---
        core_updated = False
        player_dialogues = [
            m for m in cortex.items.values()
            if m.is_active and m.modality == "DIALOGUE" and cortex.player_name.lower() in m.associated_entities
        ]
        if player_dialogues:
            last_diag = player_dialogues[-1]
            avg_p_val = sum(d.emotional_valence for d in player_dialogues[-4:]) / len(player_dialogues[-4:])
            tone_lbl = "favorable" if avg_p_val > 0.15 else ("tenso/desconfiado" if avg_p_val < -0.15 else "prudente")
            # Reemplazar únicamente la línea previa de resumen de consolidación para no saturar <human> en semanas simuladas
            human_blk = cortex.core_memory.get_block("human")
            if human_blk:
                preserved_lines = [
                    ln for ln in human_blk.value.splitlines()
                    if not ln.strip().startswith("- Consolidación T-")
                ]
                preserved_lines.append(
                    f"- Consolidación T-{current_tick}: {len(player_dialogues)} diálogos acumulados; trato {tone_lbl} (último tema: {last_diag.metadata.get('topic', 'general')})."
                )
                cortex.core_memory.rewrite("human", "\n".join(preserved_lines))
                core_updated = True

        if synthesized_reflections:
            cortex.core_memory.rewrite(
                label="scratchpad",
                new_value=f"Síntesis de sueño T-{current_tick}: {synthesized_reflections[0][:240]}"
            )
            core_updated = True

        # --- FASE 3.5: CONSOLIDACIÓN REALISTA DE HABILIDADES PROCEDIMENTALES ---
        # Solo consolidan habilidades practicadas recientemente o recién leídas (mastery <= 0.35),
        # marcando la práctica consolidada para evitar inflación pasiva sin práctica.
        consolidated_skills: List[Dict[str, Any]] = []
        if hasattr(cortex, "skill_library") and cortex.skill_library:
            for skill in cortex.skill_library.skills.values():
                last_cons_pr = getattr(skill, "_last_consolidated_practices", -1)
                newly_studied = (last_cons_pr == -1 and skill.mastery_level <= 0.45)
                practiced_since_sleep = skill.times_practiced > max(0, last_cons_pr)

                if skill.mastery_level < 0.98 and (newly_studied or practiced_since_sleep):
                    prev_m = skill.mastery_level
                    boost = 0.08 if practiced_since_sleep else 0.05
                    skill.mastery_level = min(1.0, round(skill.mastery_level + boost, 3))
                    setattr(skill, "_last_consolidated_practices", skill.times_practiced)
                    consolidated_skills.append({
                        "skill_name": skill.name,
                        "previous_mastery": prev_m,
                        "new_mastery": skill.mastery_level,
                        "reason": "practiced" if practiced_since_sleep else "initial_study",
                    })
            if consolidated_skills:
                cortex.record_reflection(
                    insight=(
                        f"Ensayo sináptico nocturno (T-{current_tick}): afianzadas "
                        f"{len(consolidated_skills)} habilidades ({', '.join(s['skill_name'] for s in consolidated_skills[:3])})."
                    ),
                    tick=current_tick,
                    inductive_basis=[s["skill_name"] for s in consolidated_skills],
                    valence=+0.45,
                    importance=0.82,
                )

        # --- FASE 4: CONCILIACIÓN BI-TEMPORAL ---
        current_facts_count = len(cortex.bi_temporal.query_current_facts())

        # --- FASE 5: RESTAURACIÓN HOMEOSTÁTICA Y AFECTIVA ---
        if homeostasis_drives:
            homeostasis_drives.energy = 1.0
            homeostasis_drives.surprise_charge = 0.0
            homeostasis_drives.curiosity = max(0.2, getattr(homeostasis_drives, "curiosity", 0.5) - 0.20)

        if emotional_state:
            base_p = emotional_state.baseline_pad.pleasure
            base_a = emotional_state.baseline_pad.arousal
            emotional_state.current_pad.pleasure = round(0.75 * emotional_state.current_pad.pleasure + 0.25 * base_p, 3)
            emotional_state.current_pad.arousal = round(base_a, 3)
            emotional_state.active_emotion_label = "Serenidad restaurada tras el reposo"

        return {
            "status": "synaptic_consolidation_complete",
            "tick": current_tick,
            "synthesis_engine": synthesis_engine,
            "pruned_count": pruned_count,
            "dedup_count": dedup_count,
            "retained_memories": len([m for m in cortex.items.values() if m.is_active]),
            "reflections_synthesized": len(synthesized_reflections),
            "reflections_content": synthesized_reflections,
            "skills_consolidated": consolidated_skills,
            "core_memory_updated": core_updated,
            "active_bitemporal_facts": current_facts_count,
            "homeostasis_restored": True,
        }
