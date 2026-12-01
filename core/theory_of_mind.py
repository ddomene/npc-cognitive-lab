"""
Módulo de Teoría de la Mente Recursiva (Theory of Mind - ToM) para Aethelgard.
Modela estados mentales de 2º y 3º orden ("¿Qué cree el otro que yo sé/soy?"),
detecta engaños contrastando con el Grafo Epistémico y formula respuestas tácticas.
"""
from dataclasses import dataclass, field
from typing import Dict, Any, List
import time


@dataclass
class MentalModelOfOther:
    """Modelo mental que el agente mantiene sobre otro habitante o viajero."""
    target_name: str
    inferred_role_intent: str  # Ej: 'Tasador especulador', 'Viajero prudente', 'Aliada sincera'
    perceived_goals: List[str] = field(default_factory=list)
    second_order_beliefs: Dict[str, str] = field(default_factory=dict)
    suspicion_level: float = 0.10  # 0.0 (confianza plena) a 1.0 (sospecha crítica)
    detected_deceptions: List[Dict[str, Any]] = field(default_factory=list)


class TheoryOfMindEngine:
    """Motor de computación de estados mentales ajenos y detección de engaño."""
    def __init__(self, owner_name: str):
        self.owner_name = owner_name
        self.mental_models: Dict[str, MentalModelOfOther] = {}

    def get_or_create_model(self, target_name: str, default_intent: str = "Viajero") -> MentalModelOfOther:
        key = target_name.lower()
        if key not in self.mental_models:
            self.mental_models[key] = MentalModelOfOther(
                target_name=target_name,
                inferred_role_intent=default_intent,
                second_order_beliefs={
                    "imagen_que_tiene_de_mi": "Un habitante ordinario de Aethelgard cumpliendo su oficio"
                }
            )
        return self.mental_models[key]

    def assess_statement_veracity(self, speaker_name: str, statement_text: str,
                                  epistemic_graph) -> Dict[str, Any]:
        """
        Evalúa la veracidad de una afirmación comparándola con el Grafo Epistémico propio.
        Si contradice conocimiento verificado, dispara sospecha de engaño.
        """
        model = self.get_or_create_model(speaker_name)
        stmt_lower = statement_text.lower()

        contradiction_found = False
        reason = None

        if "la aduana perdona todas las deudas" in stmt_lower or "julian regala monedas" in stmt_lower:
            contradiction_found = True
            reason = "Los registros de Bahiagris demuestran que los aranceles y pagarés se ejecutan sin indulgencia."
        elif "la levadura quimica es mejor que la masa madre" in stmt_lower or "el pan se hace en diez minutos" in stmt_lower:
            pan_nodes = epistemic_graph.search_knowledge("masa madre") + epistemic_graph.search_knowledge("panadero")
            if pan_nodes:
                contradiction_found = True
                reason = "La práctica artesanal de la tahona demuestra que la fermentación lenta con masa madre exige reposo."
        elif "la taberna nunca cierra" in stmt_lower or "abierta toda la noche" in stmt_lower:
            contradiction_found = True
            reason = "La Taberna El Roble cierra a medianoche (00:00) para el descanso de todo su personal."
        elif "no existe ninguna puerta en la cantera" in stmt_lower:
            contradiction_found = True
            reason = "Los canteros de Peña Gris reportaron la galería sellada y el retén del capitán Varek."

        if contradiction_found:
            model.suspicion_level = min(1.0, model.suspicion_level + 0.35)
            model.detected_deceptions.append({
                "statement": statement_text,
                "contradiction_basis": reason,
                "timestamp": time.time()
            })
            verdict = "deception_detected"
            internal_thought = (
                f"ToM: Detecto inconsistencia en {speaker_name}. "
                f"'{statement_text}' contradice lo que sé. Sospecha incrementada a {model.suspicion_level:.2f}."
            )
        else:
            verdict = "verifiable" if len(statement_text) > 20 else "neutral_claim"
            internal_thought = f"ToM: La afirmación de {speaker_name} no contradice de forma evidente mi modelo de Aethelgard."

        return {
            "verdict": verdict,
            "suspicion_level": model.suspicion_level,
            "internal_thought": internal_thought,
            "contradiction_reason": reason
        }

    def formulate_tactical_deception_or_compliance(self, target_name: str,
                                                   tactical_intent: str) -> Dict[str, str]:
        """Utiliza creencias de segundo orden para adoptar una postura táctica coherente."""
        model = self.get_or_create_model(target_name)
        perceived_by_other = model.second_order_beliefs.get("imagen_que_tiene_de_mi", "Habitante tranquilo")

        if tactical_intent == "disimular_agencia":
            speech = "Solo atiendo mis modestos asuntos en la comarca; no busco problemas ni meto la nariz en cuentas ajenas..."
            stage_dir = "baja la mirada con aparente mansedumbre mientras observa cada detalle del entorno"
            rationale = f"Aprovecha la percepción de {target_name} ('{perceived_by_other}') para mantener la iniciativa en silencio."
        elif tactical_intent == "negociar_con_firmeza":
            speech = "Sé bien qué pretendes y conozco el valor real de lo que hay en juego. Hablemos con claridad y de igual a igual."
            stage_dir = "mantiene contacto visual inquebrantable con postura erguida"
            rationale = "Rompe deliberadamente cualquier expectativa de sumisión que el interlocutor asumía."
        else:
            speech = "Entendido, obraré según dicte la prudencia."
            stage_dir = "asiente con cortesía sobria"
            rationale = "Mantiene la coherencia superficial sin revelar planes."

        return {
            "speech": speech,
            "stage_direction": stage_dir,
            "strategic_rationale": rationale
        }
