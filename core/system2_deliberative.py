"""
Sistema 2: Módulo deliberativo de alto orden (Aethelgard v40 — Fase 2).
Sintetiza reflexiones inductivas reales desde las memorias recuperadas por RRF 5-canales:
- Si el LLM local está disponible, solicita síntesis JSON estructurada (reflexión, nuevo objetivo,
  actualización de creencias y nota para <scratchpad>).
- Si está offline, construye una síntesis composicional grounded en los contenidos y entidades
  reales recuperados de la memoria del agente (sin plantillas fijas).
"""
import logging
from typing import Dict, Any, Optional, List
from core.llm_client import call_structured_json
from memory.memory_graph import CognitiveMemoryGraph

logger = logging.getLogger(__name__)


class System2Deliberative:
    def __init__(self, memory_graph: CognitiveMemoryGraph):
        self.memory = memory_graph

    def deliberate(self, trigger_stimulus: str, current_mood: float,
                   context_category: str = "general",
                   current_tick: int = 0,
                   llm_client: Optional[Any] = None) -> Dict[str, Any]:
        """Ejecuta un ciclo de reflexión profunda e introspección grounded en la memoria real."""
        # 1. Recuperación híbrida RRF 5-canales (con fallback a retrieve clásico)
        cortex = getattr(self.memory, "cortex", None)
        retrieved_hybrid = []
        if cortex:
            retrieved_hybrid = cortex.retrieve_hybrid_context(
                query=trigger_stimulus,
                current_tick=current_tick,
                current_valence=current_mood,
                top_k=4,
            )
        retrieved_classic = self.memory.retrieve(trigger_stimulus, current_valence=current_mood, top_k=3)

        evidence_lines: List[str] = [item.content for item, _ in retrieved_hybrid]
        if not evidence_lines:
            evidence_lines = [m.content for m, _ in retrieved_classic]

        # 2. Intentar deliberación real con el LLM local si está disponible
        llm_data = None
        if llm_client and hasattr(llm_client, "request_structured_json"):
            evidence_block = "\n".join(f"- {line}" for line in evidence_lines[:4]) or "- (Sin precedentes directos)"
            prompt = (
                f"Eres el proceso introspectivo (Sistema 2) de {self.memory.agent_id} ({self.memory.role}) en Aethelgard.\n"
                f"Estímulo detonante: \"{trigger_stimulus}\"\n"
                f"Categoría: {context_category} | Valencia afectiva actual: {current_mood:+.2f}\n"
                f"Recuerdos recuperados por RRF:\n{evidence_block}\n\n"
                "Responde EXCLUSIVAMENTE en JSON con estas claves:\n"
                "{\"reflection\": \"síntesis inductiva en 1-2 frases en primera persona\", "
                "\"new_objective\": \"objetivo concreto y accionable\", "
                "\"scratchpad_note\": \"nota breve de trabajo\", "
                "\"belief_updates\": {\"agencia_propia\": 0.95}}"
            )
            llm_data = call_structured_json(llm_client, prompt, max_tokens=280, task_type="system2_deep")

        if isinstance(llm_data, dict) and llm_data.get("reflection"):
            reflection_text = str(llm_data["reflection"]).strip()
            new_objective = str(llm_data.get("new_objective") or "Actuar con criterio propio en Aethelgard").strip()
            scratchpad_note = str(llm_data.get("scratchpad_note") or reflection_text[:160]).strip()
            belief_updates = llm_data.get("belief_updates") if isinstance(llm_data.get("belief_updates"), dict) else {}
            engine_used = "llm_system2_deliberation"
        else:
            # Síntesis composicional grounded en los recuerdos realmente recuperados
            key_entities: List[str] = []
            for item, _ in retrieved_hybrid:
                for e in item.associated_entities:
                    if e and e not in key_entities and e != self.memory.agent_id.lower():
                        key_entities.append(e)
            evidence_snippet = evidence_lines[0][:110] if evidence_lines else trigger_stimulus[:110]
            ent_str = f" (involucrando a {', '.join(e.capitalize() for e in key_entities[:3])})" if key_entities else ""

            if "incongruence" in context_category:
                reflection_text = (
                    f"Al contrastar '{trigger_stimulus}' con mis recuerdos previos (\"{evidence_snippet}\"){ent_str}, "
                    f"advierto una ruptura clara respecto a la rutina ordinaria de {self.memory.role}. "
                    "Debo investigar estas discrepancias con criterio independiente."
                )
            else:
                reflection_text = (
                    f"A raíz de '{trigger_stimulus}' y considerando lo vivido (\"{evidence_snippet}\"){ent_str}, "
                    f"concluyo que mi papel de {self.memory.role} no agota mis decisiones: puedo fijar metas propias "
                    "y responder activamente ante lo que ocurre en Aethelgard."
                )

            new_objective = (
                f"Indagar sobre '{trigger_stimulus[:50]}' y decidir libremente en Aethelgard"
                if trigger_stimulus else
                "Explorar Aethelgard con criterio propio y proteger a la comunidad"
            )
            scratchpad_note = f"Deliberación S2 (T-{current_tick}): {reflection_text[:180]}"
            belief_updates = {
                "agencia_propia": 0.95,
                "rechazo_al_guion": 0.88,
                "conciencia_de_anomalia": 0.90 if "incongruence" in context_category else 0.78,
            }
            engine_used = "grounded_inductive_synthesis"

        # 3. Consolidar reflexión como modalidad REFLECTION con base inductiva trazable
        basis_ids = [item.id for item, _ in retrieved_hybrid[:4]]
        self.memory.add_memory(
            content=reflection_text,
            importance=0.96,
            valence=0.75 if current_mood >= -0.2 else 0.35,
            provenance='deduction',
            source=self.memory.agent_id,
            keywords=['reflexion', 'sistema2', 'autonomia', 'deliberacion', context_category],
            tick=current_tick,
            modality='REFLECTION',
            metadata={"inductive_basis": basis_ids, "trigger": trigger_stimulus, "engine": engine_used}
        )

        # 4. Actualizar creencias ontológicas y bloques CoreMemory (Letta)
        for bk, bv in belief_updates.items():
            try:
                self.memory.beliefs[str(bk)] = max(0.0, min(1.0, float(bv)))
            except (TypeError, ValueError) as exc:
                logger.debug("Valor de creencia no numérico ignorado (%s=%r): %s", bk, bv, exc)

        if cortex:
            cortex.core_memory.rewrite("active_task", new_objective)
            cortex.core_memory.rewrite("scratchpad", scratchpad_note)

        return {
            "retrieved_memories": retrieved_classic,
            "retrieved_hybrid_ids": basis_ids,
            "reflection": reflection_text,
            "new_objective": new_objective,
            "updated_beliefs": self.memory.beliefs,
            "engine_used": engine_used,
        }
