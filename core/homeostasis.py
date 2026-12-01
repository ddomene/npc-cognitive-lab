"""
Módulo de Homeostasis Artificial y Motivaciones Intrínsecas (core/homeostasis.py — Fase 4).
Inspirado en D2A (Desire-Driven Autonomy, arXiv:2412.06435) y Humanoid Agents (arXiv:2310.05418):
Gestiona pulsiones fisiológicas, sociales, recreativas (hobbies), epistémicas (lectura/aprendizaje)
y de autorrealización (sueños y esperanzas) para que las metas nazcan orgánicamente del propio NPC.
"""
from dataclasses import dataclass, asdict
from typing import Dict, Any


@dataclass
class HomeostaticDrive:
    energy: float = 0.80
    social_need: float = 0.50
    curiosity: float = 0.60
    autonomy_drive: float = 0.70
    surprise_charge: float = 0.00      # Tensión o perplejidad acumulada ante anomalías
    # Pulsiones intrínsecas D2A / Humanoid Agents (Fase 4)
    sustenance: float = 0.80           # Saciedad / sustento físico (baja con el tiempo)
    recreation_need: float = 0.40      # Necesidad acumulada de practicar hobbies / disfrute (sube con la rutina)
    self_actualization: float = 0.45   # Impulso por avanzar hacia sueños y esperanzas personales (sube)
    epistemic_hunger: float = 0.35     # Hambre de conocimiento / leer tratados o resolver dudas (sube)

    @property
    def surprise_load(self) -> float:
        return self.surprise_charge

    def tick(self, elapsed_ticks: int = 1):
        """Simula el desgaste biológico y la acumulación orgánica de deseos intrínsecos."""
        from config import ENERGY_DECAY, SOCIAL_DECAY, CURIOSITY_GAIN, AUTONOMY_GAIN
        dt = max(0, int(elapsed_ticks))
        self.energy = max(0.0, self.energy - ENERGY_DECAY * dt)
        self.social_need = max(0.0, self.social_need - SOCIAL_DECAY * dt)
        self.curiosity = min(1.0, self.curiosity + CURIOSITY_GAIN * dt)
        self.autonomy_drive = min(1.0, self.autonomy_drive + AUTONOMY_GAIN * dt)
        self.surprise_charge = max(0.0, self.surprise_charge - 0.05 * dt)

        # Dinámica D2A: sustento decae; deseos de ocio/hobby, autorrealización y estudio crecen orgánicamente
        self.sustenance = max(0.0, self.sustenance - 0.018 * dt)
        self.recreation_need = min(1.0, self.recreation_need + 0.025 * dt)
        self.self_actualization = min(1.0, self.self_actualization + 0.018 * dt)
        self.epistemic_hunger = min(1.0, self.epistemic_hunger + 0.015 * dt)

    def satisfy_curiosity(self, amount: float = 0.30):
        self.curiosity = max(0.0, self.curiosity - amount)

    def satisfy_social(self, amount: float = 0.40):
        self.social_need = min(1.0, self.social_need + amount)

    def satisfy_sustenance(self, amount: float = 0.45):
        self.sustenance = min(1.0, self.sustenance + amount)

    def satisfy_recreation(self, amount: float = 0.55):
        self.recreation_need = max(0.0, self.recreation_need - amount)

    def satisfy_actualization(self, amount: float = 0.45):
        self.self_actualization = max(0.0, self.self_actualization - amount)

    def satisfy_epistemic(self, amount: float = 0.55):
        self.epistemic_hunger = max(0.0, self.epistemic_hunger - amount)
        self.curiosity = max(0.0, self.curiosity - amount * 0.4)

    def inject_surprise(self, anomaly_score: float):
        """Perturbación homeostática ante eventos anómalos o fallos inesperados."""
        if anomaly_score > 0.3:
            self.surprise_charge = min(1.0, self.surprise_charge + anomaly_score * 0.4)
            self.curiosity = min(1.0, self.curiosity + anomaly_score * 0.25)
            self.autonomy_drive = min(1.0, self.autonomy_drive + anomaly_score * 0.20)
            self.epistemic_hunger = min(1.0, self.epistemic_hunger + anomaly_score * 0.22)

    def accumulate_shock(self, shock_amount: float):
        self.inject_surprise(shock_amount)

    def reset_autonomy_pressure(self):
        self.autonomy_drive = 0.3
        self.surprise_charge = 0.1

    def to_dict(self) -> Dict[str, float]:
        return {k: round(float(v), 4) for k, v in asdict(self).items()}

    def load_dict(self, data: Dict[str, Any]):
        for field_name in (
            "energy", "social_need", "curiosity", "autonomy_drive", "surprise_charge",
            "sustenance", "recreation_need", "self_actualization", "epistemic_hunger",
        ):
            if field_name in data and data[field_name] is not None:
                setattr(self, field_name, float(data[field_name]))
