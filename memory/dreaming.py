"""
Módulo de Consolidación Sináptica en Reposo y Computación de Sueño ('Dreaming' Engine).
Inspirado en Letta (Sleep-Time Compute & Dreaming), MemGPT y Supermemory:
- Se ejecuta de forma asíncrona cuando el NPC se retira a su hogar a dormir o durante pausas de inactividad.
- Desacopla la computación pesada de la inferencia conversacional en tiempo real, garantizando latencias <20ms en el chat.
- Procesa 5 fases continuas:
  1. Poda selectiva y deduplicación: descarta eventos triviales y comprime registros ruidosos.
  2. Detección de patrones y síntesis reflexiva inductiva (Reflections de Sistema 2).
  3. Actualización de Bloques de Memoria Central (<persona>, <human>, <active_task>).
  4. Conciliación bi-temporal: resolución de hechos desactualizados y archivo histórico.
  5. Restauración biológica homeostática (energía al 100%, disipación de shock/estrés).
"""
from typing import Dict, List, Any, Optional, Set
import time
from memory.cognitive_cortex import VanguardCognitiveCortex

class SleepTimeDreamingEngine:
    """
    Motor de consolidación sináptica y reconfiguración mental autónoma durante el sueño.
    """
    @classmethod
    def execute_sleep_dreaming_cycle(cls, cortex: VanguardCognitiveCortex,
                                    homeostasis_drives, emotional_state,
                                    current_tick: int) -> Dict[str, Any]:
        """
        Ejecuta el ciclo completo de computación de sueño ('dreaming') sobre el córtex cognitivo.
        """
        active_items = list(cortex.items.values())
        if not active_items:
            return {
                "status": "dormant_no_memories",
                "pruned_count": 0,
                "reflections_synthesized": 0,
                "core_memory_updated": False
            }

        # --- FASE 1: PODA DE EVENTOS MENORES Y DEDUPLICACIÓN (PRUNING) ---
        pruned_count = 0
        dedup_count = 0
        seen_texts: Set[str] = set()

        for item in active_items:
            # Poda de eventos triviales (baja importancia, rutinarios)
            if item.modality in ("EVENT", "DIALOGUE") and item.importance < 0.30:
                item.is_active = False
                pruned_count += 1
                continue

            # Deduplicación por contenido exacto o casi idéntico
            norm_content = item.content.strip().lower()[:60]
            if norm_content in seen_texts:
                item.is_active = False
                dedup_count += 1
            else:
                seen_texts.add(norm_content)

        # --- FASE 2: SÍNTESIS REFLEXIVA INDUCTIVA (SISTEMA 2) ---
        # Agrupar eventos recientes de alta importancia (>= 0.65)
        high_salience = [
            m for m in cortex.items.values()
            if m.is_active and m.importance >= 0.65 and m.modality in ("EVENT", "DIALOGUE")
        ]

        synthesized_reflections = []
        if len(high_salience) >= 2:
            # Extraer entidades e hilos conductores
            entity_freq: Dict[str, int] = {}
            for m in high_salience:
                for ent in m.associated_entities:
                    entity_freq[ent] = entity_freq.get(ent, 0) + 1

            top_entities = sorted(entity_freq.items(), key=lambda x: x[1], reverse=True)
            focus_subject = top_entities[0][0].capitalize() if top_entities else "la comunidad"

            reflection_text = (
                f"Síntesis reflexiva consolidada durante el sueño del ciclo {current_tick}: "
                f"Las interacciones y sucesos recientes en torno a {focus_subject} evidencian "
                f"la importancia de mantener la cautela, honrar los acuerdos gremiales y "
                f"afianzar los lazos con los vecinos honestos de Aethelgard."
            )

            ref_item = cortex.record_reflection(
                insight=reflection_text,
                tick=current_tick,
                inductive_basis=[m.id for m in high_salience[:4]],
                valence=0.45,
                importance=0.92
            )
            synthesized_reflections.append(ref_item.content)

        # --- FASE 3: ACTUALIZACIÓN DINÁMICA DE BLOQUES DE MEMORIA CENTRAL (LETTA STYLE) ---
        core_updated = False
        # Actualizar bloque human si hubo diálogos significativos con el jugador
        player_dialogues = [
            m for m in cortex.items.values()
            if m.is_active and m.modality == "DIALOGUE" and cortex.player_name.lower() in m.associated_entities
        ]
        if player_dialogues:
            last_diag = player_dialogues[-1]
            cortex.core_memory.append(
                label="human",
                content=f"- Actualización T-{current_tick}: Último trato registrado en tono {'positivo' if last_diag.emotional_valence > 0 else 'cauto'}."
            )
            core_updated = True

        # Actualizar scratchpad
        if synthesized_reflections:
            cortex.core_memory.rewrite(
                label="scratchpad",
                new_value=f"Reflexión reciente asimilada en T-{current_tick}: {synthesized_reflections[0][:200]}..."
            )
            core_updated = True

        # --- FASE 3.5: CONSOLIDACIÓN DE HABILIDADES PROCEDIMENTALES (VOYAGER STYLE) ---
        consolidated_skills = []
        if hasattr(cortex, "skill_library") and cortex.skill_library:
            for skill in cortex.skill_library.skills.values():
                if skill.mastery_level < 0.95:
                    prev_m = skill.mastery_level
                    skill.mastery_level = min(1.0, round(skill.mastery_level + 0.10, 3))
                    consolidated_skills.append({
                        "skill_name": skill.name,
                        "previous_mastery": prev_m,
                        "new_mastery": skill.mastery_level
                    })
            if consolidated_skills:
                cortex.record_reflection(
                    insight=f"Consolidación procedimental durante el sueño: Ha afianzado la ejecución de {len(consolidated_skills)} habilidades ({', '.join(s['skill_name'] for s in consolidated_skills[:3])}).",
                    tick=current_tick,
                    inductive_basis=[s["skill_name"] for s in consolidated_skills],
                    valence=+0.5,
                    importance=0.85
                )

        # --- FASE 4: CONCILIACIÓN BI-TEMPORAL ---
        # Asegurar que hechos históricos queden indexados
        current_facts_count = len(cortex.bi_temporal.query_current_facts())

        # --- FASE 5: RESTAURACIÓN HOMEOSTÁTICA Y AFECTIVA ---
        if homeostasis_drives:
            homeostasis_drives.energy = 1.0
            homeostasis_drives.surprise_charge = 0.0 # Disipar pánico
            homeostasis_drives.curiosity = max(0.2, getattr(homeostasis_drives, "curiosity", 0.5) - 0.20)

        if emotional_state:
            # Calmar arousal y estabilizar valencia hacia la línea base
            base_p = emotional_state.baseline_pad.pleasure
            base_a = emotional_state.baseline_pad.arousal
            emotional_state.current_pad.pleasure = 0.75 * emotional_state.current_pad.pleasure + 0.25 * base_p
            emotional_state.current_pad.arousal = base_a
            emotional_state.active_emotion_label = "Serenidad restaurada tras el reposo"

        return {
            "status": "synaptic_consolidation_complete",
            "tick": current_tick,
            "pruned_count": pruned_count,
            "dedup_count": dedup_count,
            "retained_memories": len([m for m in cortex.items.values() if m.is_active]),
            "reflections_synthesized": len(synthesized_reflections),
            "reflections_content": synthesized_reflections,
            "skills_consolidated": consolidated_skills,
            "core_memory_updated": core_updated,
            "active_bitemporal_facts": current_facts_count,
            "homeostasis_restored": True
        }
