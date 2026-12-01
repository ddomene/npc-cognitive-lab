"""
Sistema 1: Módulo reactivo de alta frecuencia (compatible con ticks de 60 FPS).
Responde instantáneamente a eventos físicos, evalúa error de predicción perceptual,
activa detección temprana de amenazas (solucionando el sesgo pasivo tipo GTA V)
y procesa detonantes fóbicos de la psique individual.
"""
from typing import Dict, Any, Optional
from core.character_sheet import CharacterSheet

class System1Reactive:
    def __init__(self, character_sheet: CharacterSheet):
        self.sheet = character_sheet

    def evaluate_reaction(self, event_text: str, autonomy_unlocked: bool,
                          curiosity: float, autonomy_drive: float) -> Dict[str, Any]:
        from config import CURIOSITY_THRESHOLD, AUTONOMY_THRESHOLD

        ev_lower = event_text.lower()
        role = self.sheet.current_role.lower()

        # 1. Comprobación de Ruptura Homeostática (Despertar de Autonomía)
        if curiosity >= CURIOSITY_THRESHOLD and autonomy_drive >= AUTONOMY_THRESHOLD and not autonomy_unlocked:
            return {
                "action": "TRIGGER_SYSTEM2_DELIBERATION",
                "reason": "Presión homeostática crítica: Curiosidad y necesidad de autonomía saturadas.",
                "interrupt": True,
                "threat_level": 0.0
            }

        # 2. Detección de Fobia Irracional / Vulnerabilidad Psíquica
        phobia_result = self.sheet.psyche.check_phobia_trigger(event_text)
        if phobia_result:
            phobia, reason = phobia_result
            self.sheet.emotions.update_from_stimulus(
                delta_p=-0.6, delta_a=+0.7, delta_d=-0.5, label="Pánico fóbico irracional"
            )
            return {
                "action": f"Reacción fóbica involuntaria: {phobia.reaction_narrative}",
                "reason": reason,
                "interrupt": False,
                "threat_level": 0.8
            }

        # 3. Detección Temprana de Amenaza Ambiental (Anti-Síndrome GTA V)
        # En GTA V los transeúntes ignoran a alguien con un fusil hasta que les apuntan.
        # Aquí, portar armas abiertamente o manifestar hostilidad altera el estado de alarma de inmediato.
        threat_keywords = ["arma", "fusil", "pistola", "rifle", "escopeta", "cuchillo", "granada", "atracador", "asaltante", "disparo", "fuego"]
        is_early_threat = any(tw in ev_lower for tw in threat_keywords)

        if is_early_threat:
            self.sheet.emotions.update_from_stimulus(
                delta_p=-0.5, delta_a=+0.6, delta_d=-0.2, label="Alarma defensiva temprana"
            )

            # Si el agente ya despertó a la autonomía (tipo Free Guy con gafas)
            if autonomy_unlocked:
                return {
                    "action": "Intervenir autónomamente: Ponerse las gafas de sol, desarmar al agresor y cuestionar la violencia sin armas",
                    "reason": "Agencia adquirida; negativa activa a tolerar la violencia en su entorno.",
                    "interrupt": False,
                    "threat_level": 0.9
                }

            # Reacción según rol y perfil psíquico
            if "panadero" in role:
                return {
                    "action": "Refugiarse de inmediato tras el mostrador de madera maciza, tomar la pala de hierro como defensa y asegurar el horno",
                    "reason": "Detección temprana de peligro: el artesano protege su negocio y busca cobertura física sólida.",
                    "interrupt": False,
                    "threat_level": 0.75
                }
            elif "paro" in role or "aspirante" in role:
                return {
                    "action": "Agacharse sigilosamente, mantener distancia visual y dirigirse con paso rápido hacia la salida del callejón",
                    "reason": "Supervivencia urbana pragmática: retirada táctica discreta sin llamar la atención.",
                    "interrupt": False,
                    "threat_level": 0.70
                }
            elif "banquero" in role or "gerente" in role:
                return {
                    "action": "Pulsar disimuladamente el pedal de alarma bajo el escritorio y exigir protección a gritos a los guardias privados",
                    "reason": "Reacción corporativa de clase alta: delega la contención física en la seguridad privada.",
                    "interrupt": False,
                    "threat_level": 0.80
                }
            else:  # Cajero bancario estándar (Guy pre-despertar)
                return {
                    "action": "Tirarse al suelo boca abajo con las manos entrelazadas en la nuca (Protocolo de víctima de ventanilla)",
                    "reason": "Script prefijado de sumisión dócil ante asaltos a mano armada.",
                    "interrupt": False,
                    "threat_level": 0.85
                }

        # 4. Detección de Anomalías Absurdas / Error de Predicción Alto
        bizarre_keywords = ["desnudo", "desnuda", "volando", "levitando", "monstruo", "extraterrestre", "bailando en calzoncillos"]
        is_bizarre = any(bw in ev_lower for bw in bizarre_keywords)
        if is_bizarre:
            self.sheet.emotions.update_from_stimulus(
                delta_p=-0.1, delta_a=+0.4, delta_d=-0.1, label="Estupefacción desconcertada"
            )
            return {
                "action": "Respuesta de orientación estupefacta: Quedarse congelado, parpadear incrédulo y exclamar '¿Pero qué...? ¿Por qué alguien actuaría así aquí?'",
                "reason": "Ruptura del modelo predictivo contextual (Prediction Error alto sin amenaza física directa).",
                "interrupt": False,
                "threat_level": 0.3
            }

        # 5. Interacciones Sociales y Rutina Ordinaria
        if any(sw in ev_lower for sw in ["hola", "buenos días", "buenas tardes", "saludo"]):
            self.sheet.emotions.update_from_stimulus(delta_p=+0.1, delta_a=+0.05, delta_d=0.0)
            if "panadero" in role:
                return {
                    "action": "Saludar con un movimiento de cabeza cordial mientras revisa la bandeja de pan recién horneado",
                    "reason": "Cortesía del gremio de comerciantes.",
                    "interrupt": False,
                    "threat_level": 0.0
                }
            elif "banquero" in role:
                return {
                    "action": "Asentir con frialdad calculada mientras revisa documentos en su carpeta de cuero",
                    "reason": "Distancia formal y jerárquica.",
                    "interrupt": False,
                    "threat_level": 0.0
                }
            else:
                return {
                    "action": "Saludar cortésmente: '¡Buenos días! ¡Que no tengas un buen día, ten un gran día!'",
                    "reason": "Fórmula de cortesía automatizada del rol bancario.",
                    "interrupt": False,
                    "threat_level": 0.0
                }

        # 6. Comportamiento Basal por Defecto
        if "panadero" in role:
            action_desc = "Monitorear la temperatura de fermentación y amasar piezas en el obrador"
        elif "paro" in role:
            action_desc = "Anotar observaciones en su cuaderno de notas y buscar ofertas de aprendizaje artesanal"
        elif "banquero" in role:
            action_desc = "Revisar balances financieros, contratos de crédito y rentabilidad de depósitos"
        else:
            action_desc = f"Continuar labor habitual en el banco ({self.sheet.current_role})"

        return {
            "action": action_desc,
            "reason": "Ciclo laboral y rutinario estándar del personaje.",
            "interrupt": False,
            "threat_level": 0.0
        }
