"""
Módulo de Teoría de la Mente Recursiva (Theory of Mind - ToM).
Permite modelar estados mentales de 2º y 3º orden ("¿Qué cree él que yo sé/soy?"),
detectar engaños o manipulaciones contrastando con el Grafo Epistémico,
y planificar estrategias de persuasión y apariencia táctica.
"""
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional
import time

@dataclass
class MentalModelOfOther:
    """Modelo mental que el agente tiene sobre otro individuo."""
    target_name: str
    inferred_role_intent: str  # Ej: 'Depredador financiero', 'Criminal oportunista', 'Aliada sincera'
    perceived_goals: List[str] = field(default_factory=list)
    second_order_beliefs: Dict[str, str] = field(default_factory=dict)
    # "¿Qué cree target_name sobre MÍ?":
    # Ej: {'mi_capacidad_de_defensa': 'nula_es_un_cajero_asustadizo', 'mi_inteligencia': 'simple'}
    suspicion_level: float = 0.10  # 0.0 (confianza ciega) a 1.0 (sospecha crítica)
    detected_deceptions: List[Dict[str, Any]] = field(default_factory=list)

class TheoryOfMindEngine:
    """Motor de computación de estados mentales ajenos y detección de engaño."""
    def __init__(self, owner_name: str):
        self.owner_name = owner_name
        self.mental_models: Dict[str, MentalModelOfOther] = {}

    def get_or_create_model(self, target_name: str, default_intent: str = "Transeúnte") -> MentalModelOfOther:
        key = target_name.lower()
        if key not in self.mental_models:
            self.mental_models[key] = MentalModelOfOther(
                target_name=target_name,
                inferred_role_intent=default_intent,
                second_order_beliefs={
                    "imagen_que_tiene_de_mi": "Un ciudadano ordinario cumpliendo su función previsible"
                }
            )
        return self.mental_models[key]

    def assess_statement_veracity(self, speaker_name: str, statement_text: str,
                                  epistemic_graph) -> Dict[str, Any]:
        """
        Evalúa la veracidad de una afirmación comparándola con el Grafo Epistémico propio.
        Si la afirmación contradice conocimientos de alta certeza, dispara sospecha de engaño.
        """
        model = self.get_or_create_model(speaker_name)
        stmt_lower = statement_text.lower()

        # Buscar si el agente tiene conocimiento epistémico contrastable
        contradiction_found = False
        relevant_node = None

        # Patrones de contradicciones conocidas en Free City
        if "el banco regala dinero" in stmt_lower or "dinero gratis en ventanilla" in stmt_lower:
            contradiction_found = True
            reason = "El reglamento bancario prohíbe donaciones no autorizadas y exige balance estricto."
        elif "la levadura quimica es mejor que la masa madre" in stmt_lower or "el pan se hace en diez minutos" in stmt_lower:
            # Si el agente tiene conocimientos panaderos (Bruno / Marta)
            pan_nodes = epistemic_graph.search_knowledge("masa madre")
            if pan_nodes:
                contradiction_found = True
                relevant_node = pan_nodes[0]
                reason = "El Tratado de Tahonas demuestra que la fermentación biológica requiere 24h a temperatura fresca."
        elif "no hay nadie con gafas en la ciudad" in stmt_lower:
            contradiction_found = True
            reason = "He visto personalmente transeúntes singulares portando gafas de sol."

        if contradiction_found:
            model.suspicion_level = min(1.0, model.suspicion_level + 0.35)
            deception_record = {
                "statement": statement_text,
                "contradiction_basis": reason,
                "timestamp": time.time()
            }
            model.detected_deceptions.append(deception_record)
            verdict = "deception_detected"
            internal_thought = f"ToM: Detecto inconsistencia en {speaker_name}. Sé que '{statement_text}' es falso según mi conocimiento. Sospecha incrementada a {model.suspicion_level:.2f}."
        else:
            verdict = "verifiable" if len(statement_text) > 20 else "neutral_claim"
            internal_thought = f"ToM: La afirmación de {speaker_name} no entra en conflicto evidente con mi modelo de mundo."

        return {
            "verdict": verdict,
            "suspicion_level": model.suspicion_level,
            "internal_thought": internal_thought,
            "contradiction_reason": reason if contradiction_found else None
        }

    def formulate_tactical_deception_or_compliance(self, target_name: str,
                                                   tactical_intent: str) -> Dict[str, str]:
        """
        Utiliza las creencias de segundo orden para formular una apariencia conveniente:
        Ej: si el atracador cree que Guy es cobarde, Guy finge miedo exagerado para ganar tiempo
        y ponerse en posición de arrebatarle las gafas de sol o desarmarlo.
        """
        model = self.get_or_create_model(target_name)
        perceived_by_other = model.second_order_beliefs.get("imagen_que_tiene_de_mi", "Inofensivo")

        if tactical_intent == "disimular_agencia":
            speech = "¡P-por favor, no dispare! Solo soy el cajero... aquí tiene el cajón, no mire hacia mí..."
            stage_dir = "tiembla de forma ostensible y baja la mirada, moviendo lentamente una mano hacia el mostrador"
            rationale = f"Explota la creencia de {target_name} ('{perceived_by_other}') para relajar su guardia antes de maniobrar."
        elif tactical_intent == "negociar_con_firmeza":
            speech = "Sé exactamente lo que pretendes, pero ambos sabemos que esa vía solo termina en un reinicio del ciclo. Hablemos de igual a igual."
            stage_dir = "mantiene contacto visual inquebrantable con postura erguida"
            rationale = "Rompe deliberadamente la creencia de sumisión que el interlocutor tenía asumida."
        else:
            speech = "Entendido, haré lo que esté en mi mano."
            stage_dir = "asiente con cortesía neutra"
            rationale = "Mantiene la coherencia superficial."

        return {
            "speech": speech,
            "stage_direction": stage_dir,
            "strategic_rationale": rationale
        }
