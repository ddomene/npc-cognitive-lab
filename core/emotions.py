"""
Módulo de Afecto Complejo y Emociones (Modelo PAD de Mehrabian + Dinámica Emocional).
Modela Placer (Valencia), Arousal (Activación) y Dominancia (Sensación de control/agencia),
así como emociones discretas y decaimiento afectivo.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Optional
import time

@dataclass
class PADCoordinates:
    """Coordenadas tridimensionales del espacio afectivo de Mehrabian."""
    pleasure: float = 0.0     # -1.0 (profundo malestar/dolor) a +1.0 (éxtasis/alegría)
    arousal: float = 0.2      # 0.0 (calma/letargo/apatía) a 1.0 (máxima alerta/hiperactivación)
    dominance: float = -0.4   # -1.0 (sumisión/indefensión/timidez) a +1.0 (liderazgo/control/agencia)

    def clamp(self):
        self.pleasure = max(-1.0, min(1.0, self.pleasure))
        self.arousal = max(0.0, min(1.0, self.arousal))
        self.dominance = max(-1.0, min(1.0, self.dominance))

    def summary(self) -> str:
        return f"Placer={self.pleasure:+.2f}, Arousal={self.arousal:.2f}, Dominancia={self.dominance:+.2f}"

@dataclass
class EmotionalState:
    """Estado emocional dinámico integrado con el modelo PAD y memoria de humor."""
    baseline_pad: PADCoordinates = field(default_factory=lambda: PADCoordinates(0.0, 0.2, -0.4))
    current_pad: PADCoordinates = field(default_factory=lambda: PADCoordinates(0.0, 0.2, -0.4))
    active_emotion_label: str = "Calma rutinaria"
    last_update: float = field(default_factory=time.time)

    def update_from_stimulus(self, delta_p: float, delta_a: float, delta_d: float, label: Optional[str] = None):
        """Aplica una perturbación afectiva inmediata ante un evento."""
        self.current_pad.pleasure += delta_p
        self.current_pad.arousal += delta_a
        self.current_pad.dominance += delta_d
        self.current_pad.clamp()
        if label:
            self.active_emotion_label = label
        else:
            self.active_emotion_label = self._derive_label()
        self.last_update = time.time()

    def apply_emotional_event(self, delta_pleasure: float, delta_arousal: float, delta_dominance: float, label: Optional[str] = None):
        """Alias amigable para update_from_stimulus."""
        self.update_from_stimulus(delta_p=delta_pleasure, delta_a=delta_arousal, delta_d=delta_dominance, label=label)

    def decay_towards_baseline(self, rate: float = 0.15):
        """Inercia afectiva: el estado emocional regresa paulatinamente al temperamento basal."""
        self.current_pad.pleasure += (self.baseline_pad.pleasure - self.current_pad.pleasure) * rate
        self.current_pad.arousal += (self.baseline_pad.arousal - self.current_pad.arousal) * rate
        self.current_pad.dominance += (self.baseline_pad.dominance - self.current_pad.dominance) * rate
        self.current_pad.clamp()
        self.active_emotion_label = self._derive_label()

    def elevate_dominance_permanently(self, boost: float = 0.3):
        """Aumento permanente de agencia/dominancia (despertar existencial tipo Free Guy)."""
        self.baseline_pad.dominance = min(0.8, self.baseline_pad.dominance + boost)
        self.current_pad.dominance = min(1.0, self.current_pad.dominance + boost)
        self.current_pad.clamp()

    def _derive_label(self) -> str:
        p = self.current_pad.pleasure
        a = self.current_pad.arousal
        d = self.current_pad.dominance

        if a > 0.7:
            if p < -0.3:
                return "Pánico / Alarma extrema" if d < 0 else "Ira / Agresividad defensiva"
            elif p > 0.3:
                return "Euforia / Entusiasmo desbordante"
            else:
                return "Sobresalto / Estupefacción alerta"
        elif a > 0.4:
            if p < -0.3:
                return "Angustia / Inseguridad" if d < 0 else "Frustración / Hostilidad"
            elif p > 0.3:
                return "Alegría activa / Inspiración"
            else:
                return "Curiosidad intensa / Vigilancia"
        else:
            if p < -0.3:
                return "Resignación sumisa / Melancolía" if d < 0 else "Desprecio frío"
            elif p > 0.3:
                return "Serenidad / Orgullo artesanal"
            else:
                return "Calma rutinaria / Letargo laboral"

    def describe(self) -> str:
        return (f"{self.active_emotion_label} [PAD: Placer={self.current_pad.pleasure:+.2f}, "
                f"Arousal={self.current_pad.arousal:.2f}, Dominancia={self.current_pad.dominance:+.2f}]")
