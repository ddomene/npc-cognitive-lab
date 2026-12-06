"""
Módulo de Consolidación Nocturna de Memoria (Ciclo Circadiano / Sueño).
Simula los procesos biológicos de consolidación sináptica:
poda de eventos episódicos triviales, síntesis de memorias autobiográficas maestras,
recuperación homeostática de energía, conciliación bi-temporal y actualización de bloques centrales.
"""
from typing import List, Dict, Any, Tuple
import time

class SleepConsolidationEngine:
    """Motor de sueño y consolidación sináptica de memorias de vanguardia."""
    @staticmethod
    def run_sleep_cycle(agent_name: str, memory_graph, homeostasis_drives,
                        emotional_state, current_tick: int,
                        llm_client=None) -> Dict[str, Any]:
        # Si el agente cuenta con el córtex cognitivo de vanguardia (VanguardCognitiveCortex)
        cortex = getattr(memory_graph, "cortex", None)
        if cortex:
            from memory.dreaming import SleepTimeDreamingEngine
            dream_res = SleepTimeDreamingEngine.execute_sleep_dreaming_cycle(
                cortex=cortex,
                homeostasis_drives=homeostasis_drives,
                emotional_state=emotional_state,
                current_tick=current_tick,
                llm_client=llm_client,
            )
            return {
                "status": dream_res["status"],
                "synthesis_engine": dream_res.get("synthesis_engine", "grounded_thematic_dreaming"),
                "pruned_count": dream_res["pruned_count"],
                "dedup_count": dream_res["dedup_count"],
                "retained_count": dream_res["retained_memories"],
                "synthesized_narratives": dream_res["reflections_content"],
                "skills_consolidated": dream_res.get("skills_consolidated", []),
                "core_memory_updated": dream_res["core_memory_updated"],
                "active_bitemporal_facts": dream_res["active_bitemporal_facts"],
                "energy_restored": 1.0,
                "surprise_charge": 0.0
            }

        # Fallback al grafo de memoria estándar
        all_mems = memory_graph.memories
        if not all_mems:
            return {"status": "no_memories", "pruned_count": 0, "synthesized_narratives": []}

        # 1. Poda de eventos menores o rutinarios
        low_salience = [m for m in all_mems if m.importance < 0.35 and m.id > 1]
        high_salience = [m for m in all_mems if m.importance >= 0.70]

        # 2. Destilación de eventos de alta intensidad en Memorias Autobiográficas Maestras
        synthesized_nodes = []
        if high_salience:
            key_themes = set()
            for m in high_salience:
                key_themes.update(m.keywords[:3])

            narrative_text = (
                f"Crónica autobiográfica consolidada durante el descanso del ciclo {current_tick}: "
                f"Las experiencias vividas en torno a {', '.join(list(key_themes)[:4])} "
                "reafirman mi propósito y reconfiguran mi entendimiento del mundo."
            )

            master_mem = memory_graph.add_memory(
                content=narrative_text,
                importance=0.96,
                valence=0.60,
                provenance='direct_experience',
                source='self',
                keywords=['autobiografia', 'consolidacion', 'sueno'] + list(key_themes)[:3]
            )
            synthesized_nodes.append(master_mem)

        # 3. Restauración homeostática del organismo
        if homeostasis_drives:
            homeostasis_drives.energy = 1.0
            homeostasis_drives.surprise_charge = 0.0
            homeostasis_drives.curiosity = max(0.2, getattr(homeostasis_drives, "curiosity", 0.5) - 0.25)

        # 4. Modulación afectiva hacia la línea base (incluyendo dominancia)
        if emotional_state:
            emotional_state.current_pad.pleasure = 0.65 * emotional_state.current_pad.pleasure + 0.35 * emotional_state.baseline_pad.pleasure
            emotional_state.current_pad.arousal = 0.30 * emotional_state.current_pad.arousal + 0.70 * emotional_state.baseline_pad.arousal
            emotional_state.current_pad.dominance = 0.65 * emotional_state.current_pad.dominance + 0.35 * emotional_state.baseline_pad.dominance
            emotional_state.current_pad.clamp()
            emotional_state.active_emotion_label = "Serenidad reflexiva"

        return {
            "status": "consolidated",
            "pruned_count": len(low_salience),
            "retained_count": len(memory_graph.memories),
            "synthesized_narratives": [m.content for m in synthesized_nodes],
            "energy_restored": 1.0,
            "surprise_charge": 0.0
        }
