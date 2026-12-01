"""
Módulo de Homeostasis Artificial.
Gestiona las pulsiones y motivaciones intrínsecas del NPC para evitar la pasividad,
así como la acumulación de sorpresa/alarma ante errores de predicción perceptual.
"""
from dataclasses import dataclass

@dataclass
class HomeostaticDrive:
    energy: float = 0.8
    social_need: float = 0.5
    curiosity: float = 0.6
    autonomy_drive: float = 0.7
    surprise_charge: float = 0.0  # Tensión o perplejidad acumulada ante anomalías

    @property
    def surprise_load(self) -> float:
        return self.surprise_charge

    def tick(self, elapsed_ticks: int = 1):
        """Simula el desgaste biológico y la acumulación de tedio/curiosidad."""
        from config import ENERGY_DECAY, SOCIAL_DECAY, CURIOSITY_GAIN, AUTONOMY_GAIN
        self.energy = max(0.0, self.energy - ENERGY_DECAY * elapsed_ticks)
        self.social_need = max(0.0, self.social_need - SOCIAL_DECAY * elapsed_ticks)
        self.curiosity = min(1.0, self.curiosity + CURIOSITY_GAIN * elapsed_ticks)
        self.autonomy_drive = min(1.0, self.autonomy_drive + AUTONOMY_GAIN * elapsed_ticks)
        # La sorpresa se disipa gradualmente con el tiempo si no hay nuevos eventos
        self.surprise_charge = max(0.0, self.surprise_charge - 0.05 * elapsed_ticks)

    def satisfy_curiosity(self, amount: float = 0.3):
        self.curiosity = max(0.0, self.curiosity - amount)

    def satisfy_social(self, amount: float = 0.4):
        self.social_need = min(1.0, self.social_need + amount)

    def inject_surprise(self, anomaly_score: float):
        """
        Inyecta una perturbación homeostática cuando ocurre un evento con alto
        error de predicción o incongruencia contextual.
        """
        if anomaly_score > 0.3:
            self.surprise_charge = min(1.0, self.surprise_charge + anomaly_score * 0.4)
            # Un evento anómalo despierta curiosidad y tensión por romper la rutina
            self.curiosity = min(1.0, self.curiosity + anomaly_score * 0.25)
            self.autonomy_drive = min(1.0, self.autonomy_drive + anomaly_score * 0.20)

    def accumulate_shock(self, shock_amount: float):
        self.inject_surprise(shock_amount)

    def reset_autonomy_pressure(self):
        self.autonomy_drive = 0.3
        self.surprise_charge = 0.1
