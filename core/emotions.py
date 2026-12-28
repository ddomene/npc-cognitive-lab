"""
Módulo de Afecto Complejo y Emociones (Modelo PAD de Mehrabian + Dinámica Emocional).
Modela Placer (Valencia), Arousal (Activación) y Dominancia (Sensación de control/agencia),
así como emociones discretas y decaimiento afectivo.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Optional
import math
import time
import zlib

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
    """Estado emocional dinámico integrado con el modelo PAD y retorno homeostático Ornstein-Uhlenbeck."""
    baseline_pad: PADCoordinates = field(default_factory=lambda: PADCoordinates(0.0, 0.2, -0.4))
    current_pad: PADCoordinates = field(default_factory=lambda: PADCoordinates(0.0, 0.2, -0.4))
    active_emotion_label: str = "Calma rutinaria"
    last_update: float = field(default_factory=time.time)

    # Parámetros por defecto de la dinámica Ornstein-Uhlenbeck (bloque 0 / v41)
    MAX_DELTA_PER_STIMULUS: float = 0.45

    @staticmethod
    def _damp_axis_delta(current: float, delta: float, low: float, high: float, cap: float = 0.45) -> float:
        """
        Comprime suavemente los impulsos que empujan hacia los límites extremos para evitar
        saturación asintótica permanente (ej. P=1.00, D=1.00, A=0.00), preservando respuestas
        nítidas a choques afectivos reales.
        """
        d = max(-cap, min(cap, float(delta)))
        if d == 0.0:
            return 0.0
        span = high - low
        margin = 0.30 * span
        if d > 0.0 and current > (high - margin):
            room_ratio = max(0.12, (high - current) / margin)
            d *= room_ratio
        elif d < 0.0 and current < (low + margin):
            room_ratio = max(0.12, (current - low) / margin)
            d *= room_ratio
        return d

    @staticmethod
    def _deterministic_ou_noise(seed_key: str, tick: int, axis: str) -> float:
        """Ruido quasi-gaussiano determinista en [-1, +1] sin mutar el estado global de random."""
        acc = 0.0
        for sample_idx in range(3):
            token = f"{seed_key}|{tick}|{axis}|{sample_idx}".encode("utf-8")
            u = (zlib.crc32(token) & 0xFFFFFFFF) / 4294967295.0
            acc += (2.0 * u - 1.0)
        return acc / 3.0

    def update_from_stimulus(self, delta_p: float, delta_a: float, delta_d: float, label: Optional[str] = None):
        """Aplica una perturbación afectiva inmediata con amortiguación cerca de extremos."""
        cap = self.MAX_DELTA_PER_STIMULUS
        self.current_pad.pleasure += self._damp_axis_delta(self.current_pad.pleasure, delta_p, -1.0, 1.0, cap)
        self.current_pad.arousal += self._damp_axis_delta(self.current_pad.arousal, delta_a, 0.0, 1.0, cap)
        self.current_pad.dominance += self._damp_axis_delta(self.current_pad.dominance, delta_d, -1.0, 1.0, cap)
        self.current_pad.clamp()
        if label:
            self.active_emotion_label = label
        else:
            self.active_emotion_label = self._derive_label()
        self.last_update = time.time()

    def apply_emotional_event(self, delta_pleasure: float, delta_arousal: float, delta_dominance: float, label: Optional[str] = None):
        """Alias amigable para update_from_stimulus."""
        self.update_from_stimulus(delta_p=delta_pleasure, delta_a=delta_arousal, delta_d=delta_dominance, label=label)

    def step_ornstein_uhlenbeck(self, dt: float = 1.0, theta: float = 0.06,
                                noise_std: float = 0.015,
                                seed_key: Optional[str] = None,
                                tick: int = 0) -> None:
        """
        Evolución estocástica de Ornstein-Uhlenbeck hacia el temperamento basal:
            p_{t+1} = p_t + theta * (mu_PAD - p_t) * dt + sigma * sqrt(dt) * eps_t
        Evita que el afecto quede fijado en (1.00, 0.00, 1.00) en simulaciones de 90+ días.
        """
        dt_eff = max(0.0, float(dt))
        if dt_eff == 0.0:
            return
        # Retorno exponencial exacto: 1 - exp(-theta * dt), incondicionalmente estable para cualquier dt
        reversion = 1.0 - math.exp(-max(0.0, theta) * dt_eff)
        sigma_dt = max(0.0, float(noise_std)) * math.sqrt(min(dt_eff, 4.0))

        eps_p = eps_a = eps_d = 0.0
        if sigma_dt > 0.0 and seed_key is not None:
            eps_p = sigma_dt * self._deterministic_ou_noise(seed_key, tick, "P")
            eps_a = sigma_dt * self._deterministic_ou_noise(seed_key, tick, "A")
            eps_d = sigma_dt * self._deterministic_ou_noise(seed_key, tick, "D")

        self.current_pad.pleasure += (self.baseline_pad.pleasure - self.current_pad.pleasure) * reversion + eps_p
        self.current_pad.arousal += (self.baseline_pad.arousal - self.current_pad.arousal) * reversion + eps_a
        self.current_pad.dominance += (self.baseline_pad.dominance - self.current_pad.dominance) * reversion + eps_d
        self.current_pad.clamp()
        self.active_emotion_label = self._derive_label()
        self.last_update = time.time()

    def decay_towards_baseline(self, rate: float = 0.15):
        """Inercia afectiva: el estado emocional regresa paulatinamente al temperamento basal."""
        self.current_pad.pleasure += (self.baseline_pad.pleasure - self.current_pad.pleasure) * rate
        self.current_pad.arousal += (self.baseline_pad.arousal - self.current_pad.arousal) * rate
        self.current_pad.dominance += (self.baseline_pad.dominance - self.current_pad.dominance) * rate
        self.current_pad.clamp()
        self.active_emotion_label = self._derive_label()

    def elevate_dominance_permanently(self, boost: float = 0.3):
        """Aumento permanente de agencia/dominancia tras un despertar de autonomía."""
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
