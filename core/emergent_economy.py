"""
Módulo de Economía Emergente y Competencia de NPCs por Recursos Escasos en Aethelgard.
Gestiona cómo panaderos, posaderas, herreros, tasadores y cronistas compiten,
compran suministros o afrontan crisis de insolvencia en Monedas de Plata (MP).
"""
from typing import Dict, Any, List
import time
from core.spatial_affordances import PhysicalItem


class EmergentEconomyEngine:
    """Motor de toma de decisiones económicas y competencia entre NPCs de Aethelgard."""

    @staticmethod
    def evaluate_npc_resource_needs(agent, market) -> List[Dict[str, Any]]:
        """Determina qué recursos necesita con urgencia el NPC según su oficio."""
        needs = []
        role_lower = agent.role.lower()

        if "panader" in role_lower or "horner" in role_lower:
            harina = market.get_commodity("harina")
            lena = market.get_commodity("madera_roble")
            if harina and harina.total_stock < 15.0:
                urgency = 0.90 if harina.total_stock < 5.0 else 0.70
                needs.append({
                    "commodity_id": "harina",
                    "desired_quantity": 5.0,
                    "urgency": urgency,
                    "rationale": "Sin harina la tahona se paraliza y el cultivo de masa madre peligra."
                })
            if lena and lena.total_stock < 10.0:
                needs.append({
                    "commodity_id": "madera_roble",
                    "desired_quantity": 4.0,
                    "urgency": 0.85,
                    "rationale": "El horno refractario requiere leña seca de roble para no apagarse."
                })

        elif any(k in role_lower for k in ("posader", "taberner", "cervecer", "cociner")):
            cebada = market.get_commodity("cebada_malta")
            if cebada and cebada.total_stock < 12.0:
                needs.append({
                    "commodity_id": "cebada_malta",
                    "desired_quantity": 3.0,
                    "urgency": 0.75,
                    "rationale": "La Taberna El Roble necesita malta y lúpulo para mantener las barricas."
                })

        elif any(k in role_lower for k in ("tasador", "aduanas", "banquer", "mercader")):
            trigo = market.get_commodity("trigo")
            herr = market.get_commodity("herramientas_hierro")
            if trigo and trigo.current_price < trigo.base_price * 1.5:
                needs.append({
                    "commodity_id": "trigo",
                    "desired_quantity": 10.0,
                    "urgency": 0.80,
                    "rationale": "Acaparar grano en temporada de oferta para controlar los fletes portuarios."
                })
            if herr and herr.total_stock < 10.0:
                needs.append({
                    "commodity_id": "herramientas_hierro",
                    "desired_quantity": 3.0,
                    "urgency": 0.75,
                    "rationale": "Asegurar utillaje de forja para arrendarlo a los talleres de la comarca."
                })

        elif any(k in role_lower for k in ("herrer", "canter", "picapedrer", "carpinter")):
            herr = market.get_commodity("herramientas_hierro")
            lena = market.get_commodity("madera_roble")
            if herr and herr.total_stock < 8.0:
                needs.append({
                    "commodity_id": "herramientas_hierro",
                    "desired_quantity": 1.0,
                    "urgency": 0.85,
                    "rationale": "Reposición crítica de útiles de forja y extracción."
                })
            if lena and lena.total_stock < 12.0:
                needs.append({
                    "commodity_id": "madera_roble",
                    "desired_quantity": 3.0,
                    "urgency": 0.70,
                    "rationale": "Madera seca necesaria para carbón, mangos y entramados."
                })

        elif "cronista" in role_lower or "aprendiz" in role_lower:
            harina = market.get_commodity("harina")
            if harina and harina.current_price > harina.base_price * 1.8:
                needs.append({
                    "commodity_id": "harina",
                    "desired_quantity": 1.0,
                    "urgency": 0.90,
                    "rationale": "El encarecimiento de la harina evidencia especulación aduanera que debe documentarse."
                })

        return needs

    @staticmethod
    def execute_npc_market_decision(agent, market) -> List[Dict[str, Any]]:
        """El NPC ejecuta compras autónomas en el mercado según sus Monedas de Plata y urgencia."""
        needs = EmergentEconomyEngine.evaluate_npc_resource_needs(agent, market)
        actions_taken = []

        for nd in needs:
            comm_id = nd["commodity_id"]
            comm = market.get_commodity(comm_id)
            if not comm:
                continue

            available_funds = agent.sheet.inventory.silver_coins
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
                        agent.sheet.inventory.silver_coins = round(agent.sheet.inventory.silver_coins - tx_res["total_cost"], 2)
                        item_obj = PhysicalItem(
                            id=f"stock_{comm_id}_{int(time.time() * 1000) % 100000}",
                            name=comm.name,
                            display_name=f"{qty_to_buy:.0f}x {comm.name}",
                            weight_kg=min(5.0, qty_to_buy * 0.5),
                            affordances=["examinar", "usar", "ofrecer", "almacenar"],
                            properties={"commodity_id": comm_id, "quantity": qty_to_buy}
                        )
                        agent.sheet.inventory.add_item(item_obj)
                        agent.sheet.emotions.apply_emotional_event(delta_pleasure=+0.15, delta_arousal=-0.1, delta_dominance=+0.1)
                        agent.perceive(
                            f"He comprado {qty_to_buy:.0f} unidades de '{comm.name}' por {tx_res['total_cost']:.2f} Monedas de Plata para mi oficio.",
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
                agent.sheet.emotions.apply_emotional_event(delta_pleasure=-0.35, delta_arousal=+0.4, delta_dominance=-0.2)
                agent.perceive(
                    f"Crisis económica: el precio de '{comm.name}' subió a {comm.current_price:.2f} MP y solo tengo {available_funds:.2f} MP.",
                    valence=-0.7, importance=0.9, provenance='direct_experience'
                )
                actions_taken.append({
                    "action": "crisis_insolvency",
                    "commodity": comm_id,
                    "price": comm.current_price,
                    "funds": available_funds
                })

        return actions_taken

    @staticmethod
    def execute_npc_autonomous_production(agent, market, current_tick: int = 0) -> List[Dict[str, Any]]:
        """
        Producción artesanal autónoma: si el NPC posee habilidades en su SkillLibrary con productos
        registrados en el mercado y el stock baja de 6 unidades, produce un nuevo lote orgánicamente.
        """
        produced: List[Dict[str, Any]] = []
        cortex = getattr(agent.memory, "cortex", None)
        if not cortex or not getattr(cortex, "skill_library", None) or market is None:
            return produced

        my_products = market.get_products_by_producer(agent.name)
        for comm in my_products:
            if comm.total_stock >= 6.0:
                continue
            skill = cortex.skill_library.skills.get(comm.source_skill_id) if comm.source_skill_id else None
            batch_qty = 2.0
            market.produce_artisan_batch(comm.id, quantity=batch_qty)
            if skill:
                skill.execute_procedural_task(executor_name=agent.name)
            cortex.record_event(
                event_text=(
                    f"Producción artesanal autónoma (T-{current_tick}): elaboró {batch_qty:.0f} uds de "
                    f"'{comm.name}' para reponer su oferta comercial (precio actual {comm.current_price:.2f} MP)."
                ),
                tick=current_tick,
                importance=0.58,
                valence=+0.25,
                entities=[agent.name, comm.name, "oferta_comercial"],
                provenance="direct_experience",
            )
            produced.append({
                "npc": agent.name,
                "commodity_id": comm.id,
                "commodity_name": comm.name,
                "batch_quantity": batch_qty,
                "new_stock": comm.total_stock,
                "current_price": comm.current_price,
            })
        return produced
