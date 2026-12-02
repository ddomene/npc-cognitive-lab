"""
Módulo de Epidemiología Epistémica y Contagio de Rumores.
Modela la propagación, distorsión y amplificación de noticias y conspiraciones en la red social
inspirado en simulaciones a gran escala (Project Sid y Stanford Generative Agents).
"""
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
import time
import random

@dataclass
class RumorMessage:
    id: str
    originator: str
    original_claim: str
    current_content: str
    topic: str
    danger_bias: float  # -1.0 a +1.0
    hops: int = 0
    transmission_chain: List[str] = field(default_factory=list)
    timestamp: float = field(default_factory=time.time)

class RumorEpidemicEngine:
    """Gestiona el contagio social de información con mutación estocástica sesgada por afecto."""
    def __init__(self):
        self.active_rumors: Dict[str, RumorMessage] = {}
        self.spread_history: List[Dict[str, Any]] = []

    def seed_rumor(self, originator: str, topic: str, claim: str, danger_bias: float = 0.0) -> RumorMessage:
        rumor_id = f"rumor_{int(time.time()*1000)%100000}_{originator.lower()}"
        r = RumorMessage(
            id=rumor_id,
            originator=originator,
            original_claim=claim,
            current_content=claim,
            topic=topic,
            danger_bias=danger_bias,
            hops=0,
            transmission_chain=[originator]
        )
        self.active_rumors[rumor_id] = r
        return r

    def transmit_rumor(self, rumor_id: str, sender_agent, receiver_agent) -> Dict[str, Any]:
        """
        Transmite un rumor de un agente a otro.
        Aplica mutación semántica en función del estado afectivo (Arousal/Miedo) del emisor
        y de la credibilidad epistémica en el receptor.
        """
        if rumor_id not in self.active_rumors:
            return {"success": False, "reason": "Rumor no encontrado"}

        rumor = self.active_rumors[rumor_id]
        sender_sheet = sender_agent.sheet
        receiver_sheet = receiver_agent.sheet

        # 1. Mutación por sesgo del emisor
        sender_arousal = sender_sheet.emotions.current_pad.arousal
        sender_pleasure = sender_sheet.emotions.current_pad.pleasure
        
        mutated_text = rumor.current_content
        # Si el emisor está muy asustado o indignado, exagera el rumor
        if sender_arousal > 0.6 and sender_pleasure < -0.2:
            exaggerations = [
                "¡Y dicen que no es un caso aislado, está pasando en toda la ciudad!",
                "¡La situación es incontrolable y la policía no interviene!",
                "¡Podríamos perderlo todo antes del mediodía!"
            ]
            if not any(ex in mutated_text for ex in exaggerations):
                mutated_text += f" {random.choice(exaggerations)}"
                rumor.danger_bias = min(1.0, rumor.danger_bias + 0.25)
        
        # 2. Filtrado epistémico en el receptor
        dossier = receiver_sheet.get_social_dossier(sender_agent.name)
        trust = dossier.epistemic_trust

        # Si el receptor es muy escéptico (como Marta) y la confianza es baja, descarta o modera
        accepted = True
        skepticism_applied = False
        if "escéptic" in receiver_sheet.identity.cognitive_style.lower() and trust < 0.6:
            skepticism_applied = True
            if trust < 0.3:
                accepted = False

        if accepted:
            rumor.hops += 1
            rumor.transmission_chain.append(receiver_agent.name)
            rumor.current_content = mutated_text
            
            # Incorporar en el Grafo Epistémico del receptor
            receiver_sheet.knowledge.add_knowledge(
                topic=rumor.topic,
                insight=mutated_text,
                provenance_type="social",
                source_details={"source_agent": sender_agent.name, "hops": rumor.hops, "originator": rumor.originator},
                confidence=round(0.7 * trust, 2),
                tags=[rumor.topic.lower(), "rumor", "contagio"]
            )

        log_entry = {
            "rumor_id": rumor.id,
            "sender": sender_agent.name,
            "receiver": receiver_agent.name,
            "hops": rumor.hops,
            "accepted": accepted,
            "skepticism_applied": skepticism_applied,
            "content": mutated_text
        }
        self.spread_history.append(log_entry)
        if len(self.spread_history) > 300:
            self.spread_history = self.spread_history[-300:]
        return log_entry
