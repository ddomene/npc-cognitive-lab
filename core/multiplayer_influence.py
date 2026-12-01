"""
Módulo de Influencia de Jugadores Humanos y Red Multijugador en Tiempo Real.
Modela el impacto asimétrico de jugadores individuales o clanes:
acaparamiento, reputación gremial, boicots colectivos y contratos orgánicos de rescate.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
import time

@dataclass
class PlayerProfile:
    """Perfil de un jugador humano en la red del mundo de Aethelgard."""
    player_id: str
    reputation_score: float = 0.50  # 0.0 (Criminal odiado) a 1.0 (Héroe benefactor)
    total_spent_silver: float = 0.0
    known_crimes: List[str] = field(default_factory=list)
    known_benefactions: List[str] = field(default_factory=list)
    faction_allegiance: str = "Independiente"

class MultiplayerInfluenceEngine:
    """Gestiona el impacto de jugadores humanos concurrentes sobre el ecosistema de NPCs."""
    def __init__(self):
        self.players: Dict[str, PlayerProfile] = {}
        self.community_embargos: List[Dict[str, Any]] = []

    def get_or_create_player(self, player_id: str) -> PlayerProfile:
        if player_id not in self.players:
            self.players[player_id] = PlayerProfile(player_id=player_id)
        return self.players[player_id]

    def player_bulk_buy(self, player_id: str, comm_id: str, quantity: float,
                        player_funds: float, market, active_agents: dict) -> Dict[str, Any]:
        """
        Un jugador compra masivamente un recurso escaso, provocando escasez e hiperinflación.
        Los NPCs perciben la maniobra y reaccionan social y emocionalmente.
        """
        player = self.get_or_create_player(player_id)
        comm = market.get_commodity(comm_id)
        if not comm:
            return {"success": False, "reason": f"Recurso '{comm_id}' no encontrado."}

        actual_qty = min(quantity, comm.total_stock)
        tx = market.execute_transaction(buyer_name=player_id, comm_id=comm_id, quantity=actual_qty, buyer_funds=player_funds)
        if not tx["success"]:
            return tx

        player.total_spent_silver += tx["total_cost"]

        # Si compró más del 50% del stock restante o dejó stock crítico, es acaparamiento predatorio
        is_hoarding = (actual_qty >= comm.daily_consumption * 1.5) or (comm.total_stock < comm.daily_consumption)
        if is_hoarding:
            player.reputation_score = max(0.05, player.reputation_score - 0.25)
            player.known_crimes.append(f"Acaparamiento predatorio de '{comm.name}' causando escasez artificial.")

        # Notificar y alterar a todos los NPCs relevantes en Aethelgard
        affected_npcs = []
        for agent in active_agents.values():
            if is_hoarding:
                tom_model = agent.sheet.tom.get_or_create_model(player_id, default_intent="Especulador hostil")
                tom_model.suspicion_level = min(1.0, tom_model.suspicion_level + 0.40)
                agent.sheet.institutions.moral_ledger.record_grievance(
                    agent_name=player_id,
                    magnitude=0.75,
                    reason=f"Acaparó el suministro de '{comm.name}', elevando el precio a {comm.current_price:.2f} MP"
                )
                agent.perceive(
                    f"¡Alerta en Aethelgard! El viajero '{player_id}' ha comprado masivamente '{comm.name}'. "
                    f"El stock cayó a {comm.total_stock:.1f} y el precio subió a {comm.current_price:.2f} MP.",
                    valence=-0.65, importance=0.85, provenance='social_transmission', source='mercado'
                )
                affected_npcs.append(agent.name)

        return {
            "success": True,
            "player_id": player_id,
            "commodity": comm.name,
            "quantity_bought": actual_qty,
            "total_spent": tx["total_cost"],
            "new_market_price": comm.current_price,
            "stock_left": comm.total_stock,
            "is_hoarding": is_hoarding,
            "player_reputation": player.reputation_score,
            "affected_npcs": affected_npcs
        }

    def generate_emergent_bounties_and_contracts(self, active_agents: dict, market) -> List[Dict[str, Any]]:
        """
        Los NPCs con necesidades críticas insatisfechas formulan encargos y contratos
        orgánicos dirigidos a viajeros para sostener sus oficios.
        """
        contracts = []
        for agent in active_agents.values():
            role = agent.role.lower()

            if "panader" in role:
                harina = market.get_commodity("harina")
                madera = market.get_commodity("madera_roble")
                if harina and harina.total_stock < 10.0:
                    reward = round(harina.current_price * 1.35, 2)
                    contracts.append({
                        "issuer_npc": agent.name,
                        "role": agent.role,
                        "title": f"Suministro urgente de harina para el obrador de {agent.name}",
                        "required_item": "harina",
                        "quantity": 5.0,
                        "bounty_payout": f"{reward * 5.0:.2f} Monedas de Plata + Aprendizaje artesanal",
                        "motivation": "La escasez amenaza con apagar el horno tradicional y destruir el cultivo de masa madre."
                    })
                if madera and madera.total_stock < 8.0:
                    contracts.append({
                        "issuer_npc": agent.name,
                        "role": agent.role,
                        "title": "Leña seca de roble para mantener el horno encendido",
                        "required_item": "madera_roble",
                        "quantity": 4.0,
                        "bounty_payout": "35.00 Monedas de Plata + Hogaza rústica caliente",
                        "motivation": "El horno de piedra refractaria no puede enfriarse o se agrietará la cúpula."
                    })

            elif "posader" in role or "cervecer" in role:
                cebada = market.get_commodity("cebada_malta")
                if cebada and cebada.total_stock < 10.0:
                    contracts.append({
                        "issuer_npc": agent.name,
                        "role": agent.role,
                        "title": f"Abastecimiento de cebada malteada para {agent.name}",
                        "required_item": "cebada_malta",
                        "quantity": 4.0,
                        "bounty_payout": "42.00 Monedas de Plata + Posada gratuita",
                        "motivation": "Las barricas de Taberna El Roble necesitan cebada fresca antes del fin de semana."
                    })

            elif "cronista" in role or "aprendiz" in role:
                contracts.append({
                    "issuer_npc": agent.name,
                    "role": agent.role,
                    "title": "Auditoría de aranceles y pruebas de especulación portuaria",
                    "required_item": "informacion_aduanas",
                    "quantity": 1.0,
                    "bounty_payout": "Lealtad gremial + Crónicas reservadas de Aethelgard",
                    "motivation": "Recopilar pruebas de que los precios del grano están siendo manipulados en Bahiagris."
                })

        return contracts
