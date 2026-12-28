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
import math
import re
from typing import Dict, List, Any, Optional, Set
from memory.cognitive_cortex import VanguardCognitiveCortex


_TICK_TAG_RE = re.compile(r"\(t-\d+\)|t-\d+|\[\w+\s+t-\d+\]", re.IGNORECASE)


class SleepTimeDreamingEngine:
    """Motor de consolidación sináptica y reconfiguración mental autónoma durante el sueño."""

    MAX_ACTIVE_EPISODIC = 110       # Techo fisiológico de EVENT/DIALOGUE no protegidos activos
    MAX_ACTIVE_REFLECTIONS = 14     # Techo de reflexiones no protegidas activas
    MAX_INACTIVE_ARCHIVE = 120      # Compactación de archivo inactivo para mantener RAM y SQLite O(1) en años

    @classmethod
    def _dedup_fingerprint(cls, content: str) -> str:
        """Normaliza texto ignorando marcas temporales (T-XXXX) para detectar rutinas duplicadas entre días."""
        clean = _TICK_TAG_RE.sub("", content.strip().lower())
        clean = re.sub(r"\s+", " ", clean).strip()
        return clean[:75]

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

        # --- FASE 1: PODA EBBINGHAUS, DEDUPLICACIÓN SIN TIMESTAMPS Y TECHO FISIOLÓGICO ---
        pruned_count = 0
        dedup_count = 0
        seen_texts: Set[str] = set()

        # Recorrer del más reciente al más antiguo para conservar la instancia más fresca de cada rutina duplicada
        ordered_active = sorted(
            (m for m in active_items if m.is_active),
            key=lambda m: (m.tick, m.importance),
            reverse=True,
        )

        unprotected_episodic = []
        unprotected_reflections = []

        for item in ordered_active:
            # Hitos protegidos (gratitud, estafa, tratados, primera lección ExpeL),
            # evidencia científica/hipótesis (v2 Bloque 3 PDF 1 §10.3) y BACKGROUND/FACT/SKILL sobreviven meses
            if (
                item.metadata.get("protected_landmark")
                or item.metadata.get("preserve_evidence")
                or item.provenance_type in ("experiment", "hypothesis", "scientific_observation")
                or item.modality in ("BACKGROUND", "FACT", "SKILL")
            ):
                continue

            age_ticks = max(0, current_tick - item.tick)

            # 1a. Ruido trivial inmediato (<0.30)
            if item.modality in ("EVENT", "DIALOGUE") and item.importance < 0.30:
                item.is_active = False
                pruned_count += 1
                continue

            # 1b. Decaimiento Ebbinghaus longitudinal: rutinas antiguas (>2 días = 192 ticks) con importancia moderada (<0.68)
            if item.modality in ("EVENT", "DIALOGUE") and age_ticks > 192 and item.importance < 0.68:
                item.is_active = False
                pruned_count += 1
                continue

            # 1c. Eventos rutinarios/moderados muy antiguos (>7 días = 672 ticks) salvo recuerdos biográficos salientes (>=0.75)
            if item.modality in ("EVENT", "DIALOGUE") and age_ticks > 672 and item.importance < 0.75:
                item.is_active = False
                pruned_count += 1
                continue

            # 1d. Deduplicación normalizada ignorando (T-XXXX)
            fp = cls._dedup_fingerprint(item.content)
            if fp in seen_texts:
                item.is_active = False
                dedup_count += 1
                continue
            seen_texts.add(fp)

            if item.modality in ("EVENT", "DIALOGUE"):
                unprotected_episodic.append(item)
            elif item.modality == "REFLECTION":
                unprotected_reflections.append(item)

        # 1e. Techo fisiológico de memoria episódica activa (retiene los MAX_ACTIVE_EPISODIC de mayor fuerza Ebbinghaus)
        if len(unprotected_episodic) > cls.MAX_ACTIVE_EPISODIC:
            unprotected_episodic.sort(
                key=lambda m: m.importance * math.exp(-max(0, current_tick - m.tick) / 288.0),
                reverse=True,
            )
            for extra in unprotected_episodic[cls.MAX_ACTIVE_EPISODIC:]:
                extra.is_active = False
                pruned_count += 1

        # 1f. Techo de reflexiones no protegidas (conserva las 14 más recientes/salientes)
        if len(unprotected_reflections) > cls.MAX_ACTIVE_REFLECTIONS:
            unprotected_reflections.sort(key=lambda m: (m.tick, m.importance), reverse=True)
            for extra_r in unprotected_reflections[cls.MAX_ACTIVE_REFLECTIONS:]:
                extra_r.is_active = False
                pruned_count += 1

        # 1g. Compactación de archivo inactivo antiguo (evita crecimiento infinito de RAM y SQLite tras meses/años)
        inactive_evictable = [
            m for m in cortex.items.values()
            if (not m.is_active)
            and (not m.metadata.get("protected_landmark"))
            and (not m.metadata.get("preserve_evidence"))
            and m.provenance_type not in ("experiment", "hypothesis", "scientific_observation")
            and m.modality in ("EVENT", "DIALOGUE", "REFLECTION")
        ]
        if len(inactive_evictable) > cls.MAX_INACTIVE_ARCHIVE:
            inactive_evictable.sort(key=lambda m: m.tick)
            to_drop = inactive_evictable[:len(inactive_evictable) - cls.MAX_INACTIVE_ARCHIVE]
            drop_ids = {m.id for m in to_drop}
            for m_id in drop_ids:
                cortex.items.pop(m_id, None)
                if hasattr(cortex, "_bm25_tokens_cache"):
                    cortex._bm25_tokens_cache.pop(m_id, None)
            # Limpiar referencias A-MEM colgantes hacia ítems purgados
            for m in cortex.items.values():
                if m.is_active and m.metadata.get("linked_memory_ids"):
                    m.metadata["linked_memory_ids"] = [
                        lid for lid in m.metadata["linked_memory_ids"] if lid not in drop_ids
                    ]

        # --- FASE 2: CLUSTERING Y SÍNTESIS REFLEXIVA INDUCTIVA (SISTEMA 2) ---
        last_sleep_t = getattr(cortex, "_last_sleep_tick", -1)
        high_salience = [
            m for m in cortex.items.values()
            if m.is_active and m.importance >= 0.60 and m.modality in ("EVENT", "DIALOGUE")
            and (last_sleep_t < 0 or m.tick > last_sleep_t)
        ]
        high_salience.sort(key=lambda m: (m.tick, m.importance), reverse=True)

        synthesized_reflections: List[str] = []
        synthesis_engine = "none"

        if len(high_salience) >= 2:
            top_batch = high_salience[:5]
            avg_valence = sum(m.emotional_valence for m in top_batch) / len(top_batch)

            # Intentar síntesis reflexiva con el LLM local si está disponible
            llm_ref = None
            if llm_client and getattr(llm_client, "enable_local_llm", False) and hasattr(llm_client, "request_structured_json"):
                ev_lines = "\n".join(f"- [T-{m.tick} | val={m.emotional_valence:+.2f}] {m.content}" for m in top_batch)
                prompt = (
                    f"Eres el proceso de consolidación nocturna (Dreaming) de {cortex.agent_name} ({cortex.role}).\n"
                    f"Experiencias recientes salientes:\n{ev_lines}\n\n"
                    "Sintetiza una conclusión psicológica o práctica breve en JSON:\n"
                    "{\"reflection\": \"1-2 frases concretas que integren los sucesos\", "
                    "\"human_summary\": \"impresión breve sobre el interlocutor si aplica o cadena vacía\"}"
                )
                from core.llm_client import call_structured_json
                llm_ref = call_structured_json(llm_client, prompt, max_tokens=220, task_type="dreaming")

            if isinstance(llm_ref, dict) and llm_ref.get("reflection"):
                reflection_text = str(llm_ref["reflection"]).strip()
                synthesis_engine = "llm_dreaming_synthesis"
            else:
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
                importance=0.88,
                lazy_embed=(llm_ref is None),
            )
            synthesized_reflections.append(ref_item.content)

        cortex._last_sleep_tick = current_tick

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
            base_d = emotional_state.baseline_pad.dominance
            emotional_state.current_pad.pleasure = round(0.65 * emotional_state.current_pad.pleasure + 0.35 * base_p, 3)
            emotional_state.current_pad.arousal = round(0.30 * emotional_state.current_pad.arousal + 0.70 * base_a, 3)
            emotional_state.current_pad.dominance = round(0.65 * emotional_state.current_pad.dominance + 0.35 * base_d, 3)
            emotional_state.current_pad.clamp()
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
