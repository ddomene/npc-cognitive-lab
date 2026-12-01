"""
Módulo de Difusión Social de Recuerdos, Rumores y Habilidades (memory/social_diffusion.py).
Inspirado en Project Sid (Altera/MIT), Generative Agents (Park et al.) y MemoryLake:
- Permite que el conocimiento, las recetas y los eventos del valle se propaguen orgánicamente entre NPCs.
- Cuando dos NPCs coinciden en una sala (ej. en la taberna, mercado o salón):
  1. Evalúan su afinidad en el grafo relacional de entidades.
  2. Si la afinidad es positiva y hay confianza, difunden un hecho ('FACT'), rumor ('EVENT') o habilidad ('SKILL').
  3. El receptor lo almacena con procedencia 'social_transmission', enlazando la procedencia y el emisor original.
"""
from typing import Dict, List, Any, Optional, Tuple
import copy
import random
import time
from dataclasses import dataclass, field
from memory.cognitive_cortex import VanguardCognitiveCortex

@dataclass
class SocialDiffusionEvent:
    """Registro de una transmisión interpersonal de conocimiento."""
    sender_npc: str
    receiver_npc: str
    location_id: str
    knowledge_type: str        # 'FACT', 'EVENT', 'SKILL'
    content: str
    tick: int
    affinity_score: float
    success: bool
    summary: str


class SocialKnowledgeDiffusionEngine:
    """
    Motor de propagación social epidémica de conocimiento y técnicas.
    """
    @classmethod
    def diffuse_knowledge_in_location(cls, location_id: str,
                                     present_agents: List[Any],
                                     current_tick: int,
                                     diffusion_probability: float = 0.35) -> List[SocialDiffusionEvent]:
        """
        Evalúa y ejecuta intercambios espontáneos de conocimiento entre NPCs en la misma estancia.
        """
        events: List[SocialDiffusionEvent] = []
        if len(present_agents) < 2:
            return events

        # Evaluar pares de NPCs presentes
        for i in range(len(present_agents)):
            for j in range(i + 1, len(present_agents)):
                ag_a = present_agents[i]
                ag_b = present_agents[j]

                cortex_a: Optional[VanguardCognitiveCortex] = getattr(ag_a.memory, "cortex", None)
                cortex_b: Optional[VanguardCognitiveCortex] = getattr(ag_b.memory, "cortex", None)

                if not cortex_a or not cortex_b:
                    continue

                # Comprobar afinidad mutua en el grafo relacional
                affinity = 0.5 # Afinidad base neutra
                for rel in cortex_a.relations:
                    if rel.target_entity.lower() == ag_b.name.lower():
                        affinity = max(-1.0, min(1.0, 0.5 + (rel.sentiment * 0.5)))
                        break

                # Solo interactúan si no hay hostilidad abierta y supera el filtro probabilístico
                if affinity > 0.3 and random.random() <= diffusion_probability:
                    # Determinar quién tiene conocimientos para compartir
                    sender, receiver = (cortex_a, cortex_b)
                    # Si A no tiene habilidades ni hechos pero B sí, invertir los roles
                    a_has_skills = bool(hasattr(cortex_a, "skill_library") and cortex_a.skill_library and cortex_a.skill_library.skills)
                    b_has_skills = bool(hasattr(cortex_b, "skill_library") and cortex_b.skill_library and cortex_b.skill_library.skills)
                    if not a_has_skills and b_has_skills:
                        sender, receiver = (cortex_b, cortex_a)
                    elif a_has_skills and not b_has_skills:
                        sender, receiver = (cortex_a, cortex_b)
                    elif random.random() < 0.5:
                        sender, receiver = (cortex_b, cortex_a)

                    sender_name = sender.agent_name
                    receiver_name = receiver.agent_name

                    # 1. Intentar difundir una HABILIDAD PROCEDIMENTAL (si el emisor tiene alguna que el receptor no conozca)
                    skill_diffused = False
                    if hasattr(sender, "skill_library") and sender.skill_library and hasattr(receiver, "skill_library") and receiver.skill_library:
                        for skill in sender.skill_library.skills.values():
                            if skill.skill_id not in receiver.skill_library.skills and skill.mastery_level >= 0.40:
                                # Enseñar una copia independiente de la habilidad (el aprendiz parte con maestría inicial)
                                cloned_skill = copy.deepcopy(skill)
                                cloned_skill.times_practiced = 0
                                cloned_skill.mastery_level = round(max(0.15, skill.mastery_level * 0.45), 3)
                                cloned_skill.source_origin = f"maestro:{sender_name}"
                                cloned_skill.notes = f"Aprendido por transmisión social de {sender_name}."
                                receiver.skill_library.register_skill(cloned_skill)
                                receiver.record_memory(
                                    modality="SKILL",
                                    content=f"{sender_name} le ha enseñado la técnica para '{skill.name}': {skill.description}",
                                    tick=current_tick,
                                    importance=0.82,
                                    valence=+0.5,
                                    provenance="social_transmission",
                                    source_agent=sender_name,
                                    entities=[receiver_name, sender_name, skill.name]
                                )
                                # Actualizar grafo de entidades
                                receiver.add_entity_relation(
                                    source_entity=receiver_name,
                                    target_entity=sender_name,
                                    relation_type="APPRENTICE_OF",
                                    weight=0.85,
                                    sentiment=+0.6,
                                    tick=current_tick,
                                    notes=f"Le enseñó '{skill.name}'"
                                )
                                ev = SocialDiffusionEvent(
                                    sender_npc=sender_name,
                                    receiver_npc=receiver_name,
                                    location_id=location_id,
                                    knowledge_type="SKILL",
                                    content=skill.name,
                                    tick=current_tick,
                                    affinity_score=affinity,
                                    success=True,
                                    summary=f"{sender_name} enseñó la técnica '{skill.name}' a {receiver_name} en {location_id}."
                                )
                                events.append(ev)
                                skill_diffused = True
                                break

                    # 2. Si no hubo difusión de habilidad, difundir un HECHO RECIENTE (FACT)
                    if not skill_diffused and hasattr(sender, "bi_temporal") and hasattr(receiver, "bi_temporal"):
                        facts = sender.bi_temporal.query_current_facts()
                        if facts:
                            fact_to_share = facts[-1]
                            # Asentar en el receptor con procedencia social
                            receiver.bi_temporal.assert_fact(
                                subject=fact_to_share.subject,
                                predicate=fact_to_share.predicate,
                                object_value=fact_to_share.object_value,
                                tick=current_tick,
                                source_type="social_transmission",
                                source_agent=sender_name,
                                confidence=fact_to_share.confidence * 0.90,
                                tags=fact_to_share.tags + ["social_rumor"]
                            )
                            receiver.record_memory(
                                modality="FACT",
                                content=f"Según {sender_name}, {fact_to_share.subject} {fact_to_share.predicate} {fact_to_share.object_value}.",
                                tick=current_tick,
                                importance=0.60,
                                valence=0.1,
                                provenance="social_transmission",
                                source_agent=sender_name,
                                entities=[receiver_name, sender_name, fact_to_share.subject]
                            )
                            ev = SocialDiffusionEvent(
                                sender_npc=sender_name,
                                receiver_npc=receiver_name,
                                location_id=location_id,
                                knowledge_type="FACT",
                                content=f"{fact_to_share.subject} {fact_to_share.predicate} {fact_to_share.object_value}",
                                tick=current_tick,
                                affinity_score=affinity,
                                success=True,
                                summary=f"{sender_name} compartió con {receiver_name} que '{fact_to_share.subject} {fact_to_share.predicate} {fact_to_share.object_value}'."
                            )
                            events.append(ev)

        return events
