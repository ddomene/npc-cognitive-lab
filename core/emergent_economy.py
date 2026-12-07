"""
Módulo de Economía Emergente y Competencia de NPCs por Recursos Escasos en Aethelgard.
Gestiona cómo panaderos, posaderas, herreros, tasadores y cronistas compiten,
compran suministros o afrontan crisis de insolvencia en Monedas de Plata (MP).
"""
from typing import Dict, Any, List, Optional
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
        bonuses = EmergentEconomyEngine.get_agent_emergent_tech_bonuses(agent)
        prod_mult = bonuses.get("production_multiplier", 1.0)
        for comm in my_products:
            if comm.total_stock >= 6.0:
                continue
            skill = cortex.skill_library.skills.get(comm.source_skill_id) if comm.source_skill_id else None
            batch_qty = round(2.0 * prod_mult, 2)
            market.produce_artisan_batch(comm.id, quantity=batch_qty)
            if skill:
                skill.execute_procedural_task(executor_name=agent.name)
            cortex.record_event(
                event_text=(
                    f"Producción artesanal autónoma (T-{current_tick}): elaboró {batch_qty:g} uds de "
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

    @staticmethod
    def _classify_emergent_effect_domain(comm_name: str, problem_solved: str = "") -> str:
        low = f"{comm_name} {problem_solved}".lower()
        if any(k in low for k in ("destilad", "remedi", "medic", "higien", "extracto", "ferment")):
            return "health_and_sustenance"
        if any(k in low for k in ("refractar", "aislam", "tejido", "hilado", "textil", "horno", "calor")):
            return "climate_and_shelter"
        return "craft_productivity"

    @staticmethod
    def get_agent_emergent_tech_bonuses(agent) -> Dict[str, float]:
        """Calcula los beneficios reales (productividad, salario, protección climática y salud) de las tecnologías emergentes en inventario."""
        wage_mult = 1.0
        prod_mult = 1.0
        weather_shield = 0.0
        health_bonus = 0.0
        inv = getattr(getattr(agent, "sheet", None), "inventory", None)
        if not inv or not getattr(inv, "items", None):
            return {
                "wage_multiplier": wage_mult,
                "production_multiplier": prod_mult,
                "weather_shield": weather_shield,
                "health_bonus": health_bonus,
                "emergent_items_owned": 0,
            }
        owned = 0
        for item in inv.items.values():
            props = getattr(item, "properties", None) or {}
            if props.get("category") != "tecnologia_emergente":
                continue
            owned += 1
            dom = props.get("effect_domain", "craft_productivity")
            if dom == "climate_and_shelter":
                weather_shield = min(0.60, weather_shield + 0.30)
                wage_mult = min(1.50, wage_mult + 0.08)
            elif dom == "health_and_sustenance":
                health_bonus = min(0.50, health_bonus + 0.25)
                wage_mult = min(1.50, wage_mult + 0.06)
            else:
                prod_mult = min(1.65, prod_mult + 0.25)
                wage_mult = min(1.50, wage_mult + 0.18)
        return {
            "wage_multiplier": round(wage_mult, 2),
            "production_multiplier": round(prod_mult, 2),
            "weather_shield": round(weather_shield, 2),
            "health_bonus": round(health_bonus, 2),
            "emergent_items_owned": owned,
        }

    @staticmethod
    def execute_emergent_tech_adoption(agent, market, world_server: Optional[Any] = None,
                                       cur_tick: int = 0,
                                       severe_weather: bool = False) -> Optional[Dict[str, Any]]:
        """
        Economía tecnológica viva (v2 Bloque 6 Fase C):
        Un NPC con liquidez compra y utiliza productos de `tecnologia_emergente` no obsoletos
        en `CityResourceMarket`, transfiriendo ingresos al productor, registrando memoria
        episódica y obteniendo beneficios medibles en energía, clima, salud y productividad.
        """
        if market is None or not getattr(market, "commodities", None):
            return None
        inv = getattr(getattr(agent, "sheet", None), "inventory", None)
        if inv is None:
            return None

        sci = getattr(world_server, "science", None) if world_server is not None else None
        owned_cids = {
            (getattr(it, "properties", None) or {}).get("commodity_id")
            for it in inv.items.values()
        }
        has_ailment = False
        hj = getattr(world_server, "health_justice", None) if world_server is not None else None
        if hj is not None and getattr(hj, "active_ailments", None):
            has_ailment = agent.name in hj.active_ailments

        candidates = []
        for cid, comm in market.commodities.items():
            if comm.category != "tecnologia_emergente":
                continue
            if comm.total_stock < 1.0 or cid in owned_cids:
                continue
            if (comm.origin_book or "").startswith("obsoleta"):
                continue
            if comm.producer_npc == agent.name:
                continue
            if inv.silver_coins < comm.current_price:
                continue
            tech_id = cid[len("techprod_"):] if cid.startswith("techprod_") else None
            problem_solved = ""
            version = 1
            if sci is not None and tech_id and tech_id in sci.technologies:
                t_rec = sci.technologies[tech_id]
                if t_rec.maturity == "obsolete":
                    continue
                problem_solved = t_rec.problem_solved
                version = t_rec.version
            dom = EmergentEconomyEngine._classify_emergent_effect_domain(comm.name, problem_solved)
            # Puntuar utilidad real según necesidad actual del agente
            score = 1.0 + (version - 1) * 0.35
            if has_ailment and dom == "health_and_sustenance":
                score += 2.2
            elif severe_weather and dom == "climate_and_shelter":
                score += 1.8
            elif dom == "craft_productivity":
                score += 1.0
            candidates.append((score, comm, tech_id, dom))

        if not candidates:
            return None
        candidates.sort(key=lambda x: x[0], reverse=True)
        _, comm, tech_id, dom = candidates[0]

        tx = market.execute_transaction(
            buyer_name=agent.name,
            comm_id=comm.id,
            quantity=1.0,
            buyer_funds=inv.silver_coins,
        )
        if not tx.get("success"):
            return None

        cost = float(tx["total_cost"])
        inv.silver_coins = round(inv.silver_coins - cost, 2)
        # Transferir ingreso comercial real al productor si está hidratado
        if world_server is not None and comm.producer_npc:
            prod_ag = world_server.active_agents.get(comm.producer_npc)
            if prod_ag is not None and hasattr(prod_ag.sheet, "inventory"):
                prod_ag.sheet.inventory.silver_coins = round(
                    prod_ag.sheet.inventory.silver_coins + round(cost * 0.90, 2), 2
                )

        item_obj = PhysicalItem(
            id=f"emtech_{comm.id}_{cur_tick}",
            name=comm.name,
            display_name=f"{comm.name} [Tecnología Emergente]",
            weight_kg=1.2,
            affordances=["examinar", "usar", "mostrar"],
            properties={
                "commodity_id": comm.id,
                "category": "tecnologia_emergente",
                "tech_id": tech_id,
                "effect_domain": dom,
                "producer_npc": comm.producer_npc,
            },
        )
        inv.add_item(item_obj)

        # Beneficios medibles inmediatos sobre pulsiones, PAD y salud
        if hasattr(agent, "drives"):
            agent.drives.energy = round(min(1.0, getattr(agent.drives, "energy", 0.7) + 0.12), 3)
            if hasattr(agent.drives, "sustenance"):
                agent.drives.sustenance = round(min(1.0, agent.drives.sustenance + 0.10), 3)
        if hasattr(agent.sheet, "emotions"):
            agent.sheet.emotions.apply_emotional_event(
                delta_pleasure=+0.14, delta_arousal=+0.03, delta_dominance=+0.08,
                label="Satisfacción por adoptar tecnología útil",
            )
        cured_ailment = False
        if has_ailment and dom == "health_and_sustenance" and hj is not None:
            ail = hj.active_ailments.get(agent.name)
            if ail is not None:
                ail.severity = max(0.0, round(ail.severity - 0.45, 2))
                if ail.severity <= 0.15:
                    hj.active_ailments.pop(agent.name, None)
                    cured_ailment = True

        # Registrar adopción real en el registro científico y memoria episódica del comprador
        if sci is not None and tech_id and tech_id in sci.technologies:
            t_rec = sci.technologies[tech_id]
            if agent.name not in t_rec.adopters:
                t_rec.adopters.append(agent.name)
            sci.set_npc_epistemic_level(agent.name, tech_id, "practical_use")

        cortex = getattr(getattr(agent, "memory", None), "cortex", None)
        if cortex is not None and hasattr(cortex, "record_memory"):
            cortex.record_memory(
                modality="EVENT",
                content=f"Compré y empecé a usar '{comm.name}' por {cost:.2f} en el mercado (beneficio: {dom}).",
                tick=cur_tick,
                importance=0.68,
                valence=+0.35,
                provenance="direct_experience",
                source_agent=agent.name,
                entities=[agent.name, comm.name, "tecnologia_emergente"],
                metadata={"commodity_id": comm.id, "tech_id": tech_id, "effect_domain": dom},
                lazy_embed=True,
            )
        return {
            "buyer": agent.name,
            "producer": comm.producer_npc,
            "commodity_id": comm.id,
            "commodity_name": comm.name,
            "tech_id": tech_id,
            "effect_domain": dom,
            "cost": cost,
            "cured_ailment": cured_ailment,
            "bonuses": EmergentEconomyEngine.get_agent_emergent_tech_bonuses(agent),
        }
