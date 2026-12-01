"""
Módulo de Cognitive Level of Detail (CogLOD).
Gestiona la fidelidad computacional adaptativa para escalar a decenas o cientos de NPCs
sin comprometer la ilusión de vida ni saturar la CPU/inferencia.
Inspirado en GARP (2026) y Project Sid (2024).
"""
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
import time

@dataclass
class LODTierConfig:
    tier: int
    name: str
    max_distance_m: float
    enable_full_tom: bool
    enable_deep_reflection: bool
    enable_spatial_acoustics: bool
    enable_htn_atomic: bool
    update_interval_ticks: int  # Ticks entre actualizaciones completas

class CognitiveLODManager:
    """
    Controlador central de Nivel de Detalle Cognitivo.
    - Tier 1 (Foco Activo, 0-30m): Inferencia completa, ToM recursiva, HTN atómico, FACS y percepción física.
    - Tier 2 (Proximidad Media, 30-100m): Sistema 1 reactivo rápido, necesidades homeostáticas y rutinas SLM.
    - Tier 3 (Fondo Urbano, >100m): Cadenas de Markov y simulaciones estadísticas O(1).
    """
    TIERS = {
        1: LODTierConfig(tier=1, name="Foco_Activo_Inmersivo", max_distance_m=30.0,
                         enable_full_tom=True, enable_deep_reflection=True,
                         enable_spatial_acoustics=True, enable_htn_atomic=True, update_interval_ticks=1),
        2: LODTierConfig(tier=2, name="Proximidad_Barrio", max_distance_m=100.0,
                         enable_full_tom=False, enable_deep_reflection=False,
                         enable_spatial_acoustics=False, enable_htn_atomic=False, update_interval_ticks=3),
        3: LODTierConfig(tier=3, name="Fondo_Estadistico_Distrito", max_distance_m=9999.0,
                         enable_full_tom=False, enable_deep_reflection=False,
                         enable_spatial_acoustics=False, enable_htn_atomic=False, update_interval_ticks=10)
    }

    def __init__(self):
        self.agent_tiers: Dict[str, int] = {}
        self.agent_distances: Dict[str, float] = {}
        self.dehydrated_state_cache: Dict[str, Dict[str, Any]] = {}

    def set_agent_distance(self, agent_name: str, distance_to_player_m: float) -> int:
        return self.update_agent_distance(agent_name, distance_to_player_m)

    def update_agent_distance(self, agent_name: str, distance_to_player_m: float) -> int:
        """Determina y asigna el Tier óptimo según la distancia del jugador y eventos focales."""
        self.agent_distances[agent_name] = distance_to_player_m
        if distance_to_player_m <= self.TIERS[1].max_distance_m:
            new_tier = 1
        elif distance_to_player_m <= self.TIERS[2].max_distance_m:
            new_tier = 2
        else:
            new_tier = 3

        old_tier = self.agent_tiers.get(agent_name, 1)
        if old_tier != new_tier:
            self._handle_tier_transition(agent_name, old_tier, new_tier)
        self.agent_tiers[agent_name] = new_tier
        return new_tier

    def get_tier(self, agent_name: str) -> int:
        return self.agent_tiers.get(agent_name, 1)

    def get_tier_config(self, agent_name: str) -> LODTierConfig:
        tier_num = self.get_tier(agent_name)
        return self.TIERS[tier_num]

    def _handle_tier_transition(self, agent_name: str, old_tier: int, new_tier: int):
        """Maneja la deshidratación al alejarse o la rehidratación al entrar en rango."""
        pass

    def simulate_background_tick(self, agent, elapsed_ticks: int) -> Dict[str, Any]:
        """
        Simulación estadística rápida para agentes en Tier 3.
        Avanza el balance, fatiga y ocupación sin llamadas de inferencia pesada.
        """
        tier = self.get_tier(agent.name)
        if tier != 3:
            return {"simulated": False, "reason": "No es Tier 3"}

        # Desgaste homeostático y progresión de oficio
        agent.drives.energy = max(0.2, agent.drives.energy - 0.002 * elapsed_ticks)
        agent.drives.curiosity = min(0.9, agent.drives.curiosity + 0.003 * elapsed_ticks)
        
        # Simular producción o ingresos en Monedas de Plata según oficio en Aethelgard
        role_low = agent.role.lower()
        if "panader" in role_low or "horner" in role_low:
            agent.sheet.inventory.silver_coins += 1.5 * elapsed_ticks
            summary = f"Horneó hogazas en la tahona (+{1.5 * elapsed_ticks:.1f} MP)"
        elif any(k in role_low for k in ("posader", "taberner", "cociner", "cervecer")):
            agent.sheet.inventory.silver_coins += 1.2 * elapsed_ticks
            summary = f"Atendió mesas y barricas en la posada (+{1.2 * elapsed_ticks:.1f} MP)"
        elif any(k in role_low for k in ("herrer", "canter", "carpinter", "albanil")):
            agent.sheet.inventory.silver_coins += 1.4 * elapsed_ticks
            summary = f"Completó encargos de taller y obra (+{1.4 * elapsed_ticks:.1f} MP)"
        elif any(k in role_low for k in ("tasador", "banquer", "mercader")):
            agent.sheet.inventory.silver_coins += 3.5 * elapsed_ticks
            summary = f"Gestionó aranceles y transacciones portuarias (+{3.5 * elapsed_ticks:.1f} MP)"
        else:
            agent.sheet.inventory.silver_coins += 0.6 * elapsed_ticks
            summary = f"Atendió labores cotidianas de {agent.role} (+{0.6 * elapsed_ticks:.1f} MP)"

        return {
            "simulated": True,
            "agent": agent.name,
            "tier": 3,
            "elapsed_ticks": elapsed_ticks,
            "summary": summary,
            "new_balance": round(agent.sheet.inventory.silver_coins, 2)
        }
