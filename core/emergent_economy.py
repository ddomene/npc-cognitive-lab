"""
Módulo de Economía Emergente y Competencia de NPCs por Recursos Escasos.
Gestiona cómo los diferentes agentes (Bruno, Guy, Marta, Julian) compiten,
hacen acopio, crean alianzas o sufren crisis según su rol y necesidades.
"""
from typing import Dict, Any, List
import time

class EmergentEconomyEngine:
    """Motor de toma de decisiones económicas y competencia entre NPCs."""
    
    @staticmethod
    def evaluate_npc_resource_needs(agent, market) -> List[Dict[str, Any]]:
        """
        Determina qué recursos necesita con urgencia el NPC según su rol y ocupación.
        """
        needs = []
        role_lower = agent.role.lower()

        if "panader" in role_lower:
            # Bruno necesita harina y leña de roble para su horno
            harina = market.get_commodity("harina")
            lena = market.get_commodity("madera_roble")
            if harina and harina.total_stock < 15.0:
                urgency = 0.90 if harina.total_stock < 5.0 else 0.70
                needs.append({
                    "commodity_id": "harina",
                    "desired_quantity": 5.0,
                    "urgency": urgency,
                    "rationale": "Sin harina la tahona se paraliza y el cultivo centenario de masa madre se pierde."
                })
            if lena and lena.total_stock < 10.0:
                needs.append({
                    "commodity_id": "madera_roble",
                    "desired_quantity": 4.0,
                    "urgency": 0.85,
                    "rationale": "El horno de leña no puede apagarse; requiere leña seca para mantener la temperatura refractaria."
                })

        elif "cajer" in role_lower:
            # Guy necesita café y tranquilidad para no caer en letargo
            cafe = market.get_commodity("cafe_grano")
            if cafe and cafe.total_stock < 8.0:
                needs.append({
                    "commodity_id": "cafe_grano",
                    "desired_quantity": 1.0,
                    "urgency": 0.60,
                    "rationale": "El café matutino con dos de azúcar es su anclaje de bienestar contra la rutina monótona."
                })

        elif "inversion" in role_lower or "gerente" in role_lower:
            # Julian busca acaparar trigo o herramientas para especular y forzar quiebras
            trigo = market.get_commodity("trigo")
            herr = market.get_commodity("herramientas_hierro")
            if trigo and trigo.current_price < trigo.base_price * 1.5:
                needs.append({
                    "commodity_id": "trigo",
                    "desired_quantity": 15.0,
                    "urgency": 0.80,
                    "rationale": "Comprar grano a futuro para presionar el precio al alza y estrangular la liquidez de los artesanos."
                })
            if herr and herr.total_stock < 10.0:
                needs.append({
                    "commodity_id": "herramientas_hierro",
                    "desired_quantity": 5.0,
                    "urgency": 0.75,
                    "rationale": "Monopolizar utillaje industrial para alquilarlo a talleres en régimen de leasing."
                })

        elif "paro" in role_lower or "aspirante" in role_lower:
            # Marta busca comprar insumos baratos o apoyar a Bruno
            harina = market.get_commodity("harina")
            if harina and harina.current_price > harina.base_price * 1.8:
                needs.append({
                    "commodity_id": "harina",
                    "desired_quantity": 1.0,
                    "urgency": 0.95,
                    "rationale": "El precio de la harina es prohibitivo por la especulación bancaria; se requiere denunciar o buscar proveedores clandestinos."
                })

        return needs

    @staticmethod
    def execute_npc_market_decision(agent, market) -> List[Dict[str, Any]]:
        """
        El NPC ejecuta compras autónomas en el mercado según sus fondos y urgencia.
        """
        needs = EmergentEconomyEngine.evaluate_npc_resource_needs(agent, market)
        actions_taken = []

        for nd in needs:
            comm_id = nd["commodity_id"]
            comm = market.get_commodity(comm_id)
            if not comm:
                continue

            available_funds = agent.sheet.inventory.free_bucks
            # Si tiene fondos, intenta comprar
            if available_funds >= comm.current_price:
                qty_to_buy = min(nd["desired_quantity"], available_funds // comm.current_price)
                if qty_to_buy > 0:
                    tx_res = market.execute_transaction(
                        buyer_name=agent.name,
                        comm_id=comm_id,
                        quantity=qty_to_buy,
                        buyer_funds=available_funds
                    )
                    if tx_res["success"]:
                        agent.sheet.inventory.free_bucks -= tx_res["total_cost"]
                        # Añadir al inventario del NPC
                        agent.sheet.inventory.add_item(
                            item_id=f"stock_{comm_id}_{int(time.time())}",
                            name=comm.name,
                            weight_kg=qty_to_buy * 1.0,
                            display_name=f"{qty_to_buy:.0f}x {comm.name}",
                            affordances=["examinar", "usar", "ofrecer", "almacenar"]
                        )
                        # Impacto afectivo (alivio por conseguir recurso clave)
                        agent.sheet.emotions.apply_emotional_event(delta_pleasure=+0.15, delta_arousal=-0.1, delta_dominance=+0.1)
                        agent.perceive(
                            f"He comprado {qty_to_buy:.0f} unidades de '{comm.name}' por {tx_res['total_cost']:.2f} FreeBucks para mi subsistencia.",
                            valence=0.3, importance=0.6, provenance='direct_experience'
                        )
                        actions_taken.append({
                            "action": "purchase_success",
                            "commodity": comm_id,
                            "quantity": qty_to_buy,
                            "cost": tx_res["total_cost"]
                        })
                    else:
                        actions_taken.append({
                            "action": "purchase_failed",
                            "commodity": comm_id,
                            "reason": tx_res["reason"]
                        })
            else:
                # Fricción económica: no puede pagar el recurso esencial
                agent.sheet.emotions.apply_emotional_event(delta_pleasure=-0.35, delta_arousal=+0.4, delta_dominance=-0.2)
                agent.perceive(
                    f"¡Crisis económica! El precio de '{comm.name}' subió a {comm.current_price:.2f} FB y solo tengo {available_funds:.2f} FB. ¡No podré subsistir si continúa la escasez!",
                    valence=-0.7, importance=0.9, provenance='direct_experience'
                )
                actions_taken.append({
                    "action": "crisis_insolvency",
                    "commodity": comm_id,
                    "price": comm.current_price,
                    "funds": available_funds
                })

        return actions_taken
