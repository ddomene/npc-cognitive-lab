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
                    # Determinar quién tiene conocimientos o alertas urgentes para compartir
                    def _has_rep(cx):
                        if not hasattr(cx, "bi_temporal"):
                            return False
                        return any(
                            f.predicate in ("alerta_estafa", "estatus_confianza")
                            and ("estafador" in f.object_value.lower() or f.predicate == "alerta_estafa" or "benefactor" in f.object_value.lower())
                            for f in cx.bi_temporal.query_current_facts()
                        )

                    sender, receiver = (cortex_a, cortex_b)
                    a_has_rep = _has_rep(cortex_a)
                    b_has_rep = _has_rep(cortex_b)
                    a_has_skills = bool(hasattr(cortex_a, "skill_library") and cortex_a.skill_library and cortex_a.skill_library.skills)
                    b_has_skills = bool(hasattr(cortex_b, "skill_library") and cortex_b.skill_library and cortex_b.skill_library.skills)

                    if a_has_rep and not b_has_rep:
                        sender, receiver = (cortex_a, cortex_b)
                    elif b_has_rep and not a_has_rep:
                        sender, receiver = (cortex_b, cortex_a)
                    elif not a_has_skills and b_has_skills:
                        sender, receiver = (cortex_b, cortex_a)
                    elif a_has_skills and not b_has_skills:
                        sender, receiver = (cortex_a, cortex_b)
                    elif random.random() < 0.5:
                        sender, receiver = (cortex_b, cortex_a)

                    sender_name = sender.agent_name
                    receiver_name = receiver.agent_name

                    # 0. PRIORIDAD GREMIAL: Difundir alertas de estafa o reputación de alto impacto
                    reputation_diffused = False
                    sender_agent_obj = ag_a if sender is cortex_a else ag_b
                    receiver_agent_obj = ag_b if receiver is cortex_b else ag_a
                    if hasattr(sender, "bi_temporal") and hasattr(receiver, "bi_temporal"):
                        rep_facts = [
                            f for f in sender.bi_temporal.query_current_facts()
                            if f.predicate in ("alerta_estafa", "estatus_confianza")
                            and ("estafador" in f.object_value.lower() or f.predicate == "alerta_estafa" or "benefactor" in f.object_value.lower())
                        ]
                        existing_recv_keys = {
                            (f.subject.lower(), f.predicate.lower(), f.object_value.lower())
                            for f in receiver.bi_temporal.query_current_facts()
                        }
                        unseen_rep = [
                            f for f in rep_facts
                            if (f.subject.lower(), f.predicate.lower(), f.object_value.lower()) not in existing_recv_keys
                        ]
                        if unseen_rep:
                            rf = unseen_rep[-1]
                            is_fraud_alert = (rf.predicate == "alerta_estafa" or "estafador" in rf.object_value.lower())
                            receiver.bi_temporal.assert_fact(
                                subject=rf.subject,
                                predicate=rf.predicate,
                                object_value=rf.object_value,
                                tick=current_tick,
                                source_type="social_transmission",
                                source_agent=sender_name,
                                confidence=round(rf.confidence * 0.88, 3),
                                tags=list(set(rf.tags + ["social_rumor", "gremio"])),
                            )
                            receiver.record_memory(
                                modality="FACT",
                                content=(
                                    f"Aviso gremial de {sender_name}: sobre {rf.subject} consta '{rf.predicate}: {rf.object_value}'."
                                ),
                                tick=current_tick,
                                importance=0.86 if is_fraud_alert else 0.72,
                                valence=-0.55 if is_fraud_alert else +0.35,
                                provenance="social_transmission",
                                source_agent=sender_name,
                                entities=[receiver_name, sender_name, rf.subject, "reputacion"],
                                lazy_embed=True,
                            )
                            if is_fraud_alert:
                                receiver.add_entity_relation(
                                    source_entity=receiver_name,
                                    target_entity=rf.subject,
                                    relation_type="SUSPECTS",
                                    weight=0.35,
                                    sentiment=-0.45,
                                    tick=current_tick,
                                    notes=f"Advertencia de estafa recibida de {sender_name}",
                                )
                                if hasattr(receiver_agent_obj, "sheet") and hasattr(receiver_agent_obj.sheet, "tom"):
                                    tm = receiver_agent_obj.sheet.tom.get_or_create_model(rf.subject)
                                    tm.suspicion_level = round(min(1.0, tm.suspicion_level + 0.25), 3)
                                    tm.inferred_role_intent = f"Reportado por estafa por {sender_name}"
                                receiver.core_memory.append(
                                    label="human",
                                    content=f"- [AVISO GREMIAL T-{current_tick}] {sender_name} advierte de estafa de {rf.subject}; vigilar sus monedas.",
                                )
                            else:
                                receiver.add_entity_relation(
                                    source_entity=receiver_name,
                                    target_entity=rf.subject,
                                    relation_type="TRUSTS",
                                    weight=0.60,
                                    sentiment=+0.45,
                                    tick=current_tick,
                                    notes=f"Buena referencia recibida de {sender_name}",
                                )

                            ev = SocialDiffusionEvent(
                                sender_npc=sender_name,
                                receiver_npc=receiver_name,
                                location_id=location_id,
                                knowledge_type="REPUTATION_ALERT" if is_fraud_alert else "REPUTATION_ENDORSEMENT",
                                content=f"{rf.subject}: {rf.object_value}",
                                tick=current_tick,
                                affinity_score=affinity,
                                success=True,
                                summary=f"{sender_name} transmitió a {receiver_name} aviso de reputación sobre {rf.subject} ({rf.object_value}).",
                            )
                            events.append(ev)
                            reputation_diffused = True

                    # 1. Intentar difundir una HABILIDAD PROCEDIMENTAL (si el emisor tiene alguna que el receptor no conozca)
                    skill_diffused = reputation_diffused
                    if not skill_diffused and hasattr(sender, "skill_library") and sender.skill_library and hasattr(receiver, "skill_library") and receiver.skill_library:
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
                                    content=(
                                        f"{sender_name} me enseñó nociones de '{skill.name}' "
                                        f"(habilidad secundaria aprendida de {sender_name}; NO sustituye mi oficio principal ni mis útiles propios): "
                                        f"{skill.description}"
                                    ),
                                    tick=current_tick,
                                    importance=0.82,
                                    valence=+0.5,
                                    provenance="social_transmission",
                                    source_agent=sender_name,
                                    entities=[receiver_name, sender_name, skill.name],
                                    lazy_embed=True,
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
                                entities=[receiver_name, sender_name, fact_to_share.subject],
                                lazy_embed=True,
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
