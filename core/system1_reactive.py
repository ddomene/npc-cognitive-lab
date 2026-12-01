"""
Sistema 1: Módulo reactivo de alta frecuencia (Aethelgard v40).
Responde instantáneamente a estímulos físicos, evalúa error de predicción perceptual,
activa detección temprana de amenazas y procesa detonantes fóbicos de la psique individual.
"""
from typing import Dict, Any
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

        # 3. Detección Temprana de Amenaza Ambiental en Aethelgard
        threat_keywords = [
            "espada", "daga", "cuchillo", "lanza", "arco", "hacha", "arma",
            "bandido", "saqueador", "salteador", "incendio", "fuego", "derrumbe", "ataque"
        ]
        is_early_threat = any(tw in ev_lower for tw in threat_keywords)

        if is_early_threat:
            self.sheet.emotions.update_from_stimulus(
                delta_p=-0.5, delta_a=+0.6, delta_d=-0.2, label="Alarma defensiva temprana"
            )

            if autonomy_unlocked:
                return {
                    "action": "Intervenir autónomamente: interponerse con firmeza, alertar a la vecindad y buscar desescalar la amenaza",
                    "reason": "Agencia autónoma activa; negativa a permanecer pasivo ante peligros en Aethelgard.",
                    "interrupt": False,
                    "threat_level": 0.9
                }

            if any(k in role for k in ("guardia", "sargento", "rondador", "centinela", "capitán")):
                return {
                    "action": "Empuñar la lanza, dar la voz de alarma y avanzar para acordonar el peligro",
                    "reason": "Deber marcial de la guardia comarcal de Aethelgard.",
                    "interrupt": False,
                    "threat_level": 0.85
                }
            elif "panader" in role or "horner" in role:
                return {
                    "action": "Refugiarse tras el mostrador de roble, empuñar la pala de hierro del horno y resguardar la tahona",
                    "reason": "El artesano protege su obrador y busca cobertura física sólida.",
                    "interrupt": False,
                    "threat_level": 0.75
                }
            elif any(k in role for k in ("posader", "taberner", "cociner", "madame")):
                return {
                    "action": "Dar la voz de alerta a la sala, resguardar a los presentes y pedir apoyo a la patrulla de la plaza",
                    "reason": "Responsabilidad sobre el orden y la seguridad de su establecimiento.",
                    "interrupt": False,
                    "threat_level": 0.78
                }
            elif any(k in role for k in ("tasador", "banquer", "notari", "mercader")):
                return {
                    "action": "Asegurar los libros mayores y el cofre de monedas mientras reclama a voces la intervención de la guardia",
                    "reason": "Prioridad mercantil: proteger caudales y registros delegando el enfrentamiento en la guardia.",
                    "interrupt": False,
                    "threat_level": 0.80
                }
            else:
                return {
                    "action": "Retroceder con cautela hacia la salida más cercana y avisar a los vecinos del peligro",
                    "reason": "Instinto prudente de supervivencia comunitaria.",
                    "interrupt": False,
                    "threat_level": 0.72
                }

        # 4. Detección de Anomalías / Error de Predicción Alto
        bizarre_keywords = ["levitando", "runas brillantes", "espectro", "monstruo", "portento", "anomalía", "bucle"]
        if any(bw in ev_lower for bw in bizarre_keywords):
            self.sheet.emotions.update_from_stimulus(
                delta_p=-0.1, delta_a=+0.4, delta_d=-0.1, label="Estupefacción desconcertada"
            )
            return {
                "action": "Respuesta de orientación estupefacta: detenerse en seco, observar incrédulo y cuestionar qué está ocurriendo",
                "reason": "Ruptura del modelo predictivo contextual (alto error de predicción).",
                "interrupt": False,
                "threat_level": 0.3
            }

        # 5. Interacciones Sociales y Cortesía Ordinaria
        if any(sw in ev_lower for sw in ["hola", "buenos días", "buenas tardes", "buenas noches", "saludo"]):
            self.sheet.emotions.update_from_stimulus(delta_p=+0.1, delta_a=+0.05, delta_d=0.0)
            if "panader" in role:
                return {
                    "action": "Saludar con un gesto cordial mientras revisa la hornada de pan de centeno",
                    "reason": "Cortesía tradicional del gremio de panaderos de Oakhaven.",
                    "interrupt": False,
                    "threat_level": 0.0
                }
            elif any(k in role for k in ("tasador", "banquer")):
                return {
                    "action": "Asentir con frialdad calculada mientras repasa sus cuentas en pergamino",
                    "reason": "Distancia formal y jerárquica de aduanas.",
                    "interrupt": False,
                    "threat_level": 0.0
                }
            else:
                return {
                    "action": f"Corresponder al saludo con naturalidad desde su oficio de {self.sheet.current_role}",
                    "reason": "Trato vecinal cotidiano en Aethelgard.",
                    "interrupt": False,
                    "threat_level": 0.0
                }

        # 6. Comportamiento Basal por Defecto
        return {
            "action": f"Continuar con su labor habitual de {self.sheet.current_role} en Aethelgard",
            "reason": "Ciclo laboral y rutinario estándar del personaje.",
            "interrupt": False,
            "threat_level": 0.0
        }
