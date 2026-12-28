"""
Servicio de Reputación Comercial, Tratados->Mercado, Choques Climáticos, Gobernanza y Agencia
(core/services/economy_politics_service.py — Fases 3 y 6).
"""
from dataclasses import asdict
from typing import Any, Dict, List, Optional
import re

from core.agency_tools import TOOL_SCHEMAS
from core.reputation_commerce import SocialReputationEngine
from core.spatial_topology import SpatialTopologyNetwork
from memory.knowledge_ingestion import KnowledgeIngestionEngine


def get_reputation_status(ws, npc_name: str, player_name: str = "Aventurero",
                          city_market: Optional[Any] = None) -> Dict[str, Any]:
    """Consulta el estado real de confianza, política comercial y catálogo propio de un NPC."""
    agent = ws.get_or_create_full_agent(npc_name)
    if not agent:
        return {"error": f"NPC '{npc_name}' no encontrado."}
    cortex = getattr(agent.memory, "cortex", None)
    npc_loc = ws.locations.get(ws.npcs.get(agent.name, {}).get("current_location", ""))
    npc_reg = npc_loc.region if npc_loc else None
    p_fam = ws.npcs.get(player_name, {}).get("family_name") or ws.npcs.get(player_name, {}).get("family")
    policy = SocialReputationEngine.evaluate_commercial_policy(
        agent, cortex, player_name,
        continuity=getattr(ws, "continuity", None), region=npc_reg, family_name=p_fam,
    )
    artisan_products = []
    if city_market is not None:
        for c in city_market.get_products_by_producer(agent.name):
            artisan_products.append(asdict(c))
    skills_summary = []
    if cortex and getattr(cortex, "skill_library", None):
        for sk in cortex.skill_library.skills.values():
            skills_summary.append({
                "skill_id": sk.skill_id,
                "name": sk.name,
                "produced_item_name": sk.produced_item_name,
                "base_price_silver": sk.market_value_silver,
                "effective_price_silver": round(max(1.0, sk.market_value_silver * policy.price_multiplier), 2) if policy.allow_trade else 0.0,
                "mastery_level": sk.mastery_level,
                "source_origin": sk.source_origin,
            })
    return {
        "npc": agent.name,
        "role": agent.role,
        "tick": ws.chronos.tick,
        "silver_coins": round(float(agent.sheet.inventory.silver_coins), 2),
        "policy": policy.to_dict(),
        "artisan_market_products": artisan_products,
        "skills_catalog": skills_summary,
    }

def record_reputation_deed(ws, npc_name: str, player_name: str, deed_type: str,
                           description: str, silver_amount: float = 0.0) -> Dict[str, Any]:
    """Registra un acto de ayuda, estafa o comercio justo sobre un NPC y actualiza su PAD."""
    agent = ws.get_or_create_full_agent(npc_name)
    if not agent:
        return {"success": False, "error": f"NPC '{npc_name}' no encontrado."}
    res = SocialReputationEngine.record_player_deed(
        agent_obj=agent,
        interlocutor_name=player_name,
        deed_type=deed_type,
        description=description,
        current_tick=ws.chronos.tick,
        silver_amount=silver_amount,
    )
    if agent.name in ws.npcs:
        ws.npcs[agent.name]["pad"] = {
            "pleasure": round(agent.sheet.emotions.current_pad.pleasure, 2),
            "arousal": round(agent.sheet.emotions.current_pad.arousal, 2),
            "dominance": round(agent.sheet.emotions.current_pad.dominance, 2),
        }
    return res

def ingest_treatise_and_update_offer(ws, npc_name: str, book_title: str, author: str,
                                     raw_text: str, category: str = "cocina",
                                     city_market: Optional[Any] = None,
                                     tick_override: Optional[int] = None) -> Dict[str, Any]:
    """
    Bucle cerrado de aprendizaje documental -> cambio orgánico de oferta comercial:
    1. El NPC lee e ingiere el tratado en las 4 capas de KnowledgeIngestionEngine.
    2. Cada ExecutableSkill adquirida registra automáticamente su producto artesanal
       en CityResourceMarket (vinculado a producer_npc y origin_book).
    3. Asienta un hecho bi-temporal 'oferta_comercial' y actualiza el scratchpad del NPC.
    """
    agent = ws.get_or_create_full_agent(npc_name)
    if not agent or not getattr(agent.memory, "cortex", None):
        return {"success": False, "error": f"NPC '{npc_name}' o Córtex no encontrado."}

    cortex = agent.memory.cortex
    cur_tick = ws.chronos.tick if tick_override is None else int(tick_override)
    before_skills = set(cortex.skill_library.skills.keys()) if getattr(cortex, "skill_library", None) else set()

    ing_res = KnowledgeIngestionEngine.ingest_book_or_document(
        cortex=cortex,
        book_title=book_title,
        author=author,
        raw_text=raw_text,
        category=category,
        current_tick=cur_tick,
        llm_client=ws.llm_client,
    )

    from core.era_engine import era_terms
    csym = era_terms(ws)["currency_symbol"]
    market_products_added: List[Dict[str, Any]] = []
    if getattr(cortex, "skill_library", None):
        for sid, sk in cortex.skill_library.skills.items():
            is_new = sid not in before_skills or sk.name in ing_res.skills_acquired
            if not is_new:
                continue
            slug = re.sub(r"[^a-z0-9]+", "_", sk.produced_item_name.lower()).strip("_")[:36] or sid
            comm_id = f"artesania_{slug}"
            if city_market is not None:
                comm = city_market.register_artisan_product(
                    comm_id=comm_id,
                    name=sk.produced_item_name,
                    base_price=sk.market_value_silver,
                    initial_stock=4.0,
                    producer_npc=agent.name,
                    source_skill_id=sk.skill_id,
                    category=category,
                    origin_book=book_title,
                )
                market_products_added.append(asdict(comm))

            # Registrar oferta comercial en memoria bi-temporal y protegida
            cortex.bi_temporal.assert_fact(
                subject=agent.name,
                predicate="oferta_comercial",
                object_value=f"{sk.produced_item_name} ({sk.market_value_silver:.0f} {csym}, aprendido de '{book_title}')",
                tick=cur_tick,
                source_type="direct_observation",
                source_agent=agent.name,
                confidence=0.96,
                tags=["oferta_comercial", "comercio", category],
            )
            ev_item = cortex.record_event(
                event_text=(
                    f"Nueva oferta comercial (T-{cur_tick}): tras estudiar '{book_title}', incorporé "
                    f"'{sk.produced_item_name}' a mi catálogo a {sk.market_value_silver:.0f} {csym}."
                ),
                tick=cur_tick,
                importance=0.90,
                valence=+0.65,
                entities=[agent.name, sk.produced_item_name, book_title, "oferta_comercial"],
                provenance="direct_experience",
            )
            ev_item.metadata["protected_landmark"] = True

    if market_products_added:
        names_str = ", ".join(p["name"] for p in market_products_added[:3])
        cortex.core_memory.append(
            label="active_task",
            content=f"- Oferta comercial ampliada (T-{cur_tick}): ofrecer {names_str} en mi puesto.",
        )
        if hasattr(ws, "world_history"):
            loc_id = ws.npcs.get(agent.name, {}).get("current_location", "world")
            ws.world_history.record_event(
                event_type="knowledge_transmission",
                tick=cur_tick,
                calendar_year=ws.chronos.calendar_year,
                location_id=loc_id,
                region="global",
                action_summary=f"{agent.name} asimila el tratado '{book_title}' (autor: {author}) e incorpora {names_str} a la economía local.",
                participants=[agent.name],
                participant_roles={agent.name: "learner"},
                metadata={"book_title": book_title, "author": author, "products": [p["id"] for p in market_products_added]},
            )

    return {
        "success": True,
        "result": asdict(ing_res),
        "market_products_added": market_products_added,
    }

def execute_player_trade(ws, npc_name: str, player_name: str, commodity_id: str,
                         quantity: float = 1.0, city_market: Optional[Any] = None,
                         player_funds: float = 999.0) -> Dict[str, Any]:
    """
    Ejecuta una compra comercial directa con un NPC aplicando su política de reputación:
    - BLACKLISTED_FRAUDSTER -> bloqueo inmediato (0 tokens, sin venta).
    - SUSPICIOUS            -> +30% de recargo y aviso de verificación de monedas.
    - TRUSTED_BENEFACTOR    -> -20% descuento de gratitud.
    """
    agent = ws.get_or_create_full_agent(npc_name)
    if not agent or not getattr(agent.memory, "cortex", None):
        return {"success": False, "error": f"NPC '{npc_name}' no encontrado."}

    cortex = agent.memory.cortex
    npc_loc = ws.locations.get(ws.npcs.get(agent.name, {}).get("current_location", ""))
    npc_reg = npc_loc.region if npc_loc else None
    p_fam = ws.npcs.get(player_name, {}).get("family_name") or ws.npcs.get(player_name, {}).get("family")
    policy = SocialReputationEngine.evaluate_commercial_policy(
        agent, cortex, player_name,
        continuity=getattr(ws, "continuity", None), region=npc_reg, family_name=p_fam,
    )

    from core.era_engine import era_terms
    terms = era_terms(ws)
    csym = terms["currency_symbol"]
    cname = terms["currency_name"]
    wname = terms["world_name"]
    alabel = terms["assembly_label"]

    if ws.governance.is_boycotted(player_name):
        return {
            "success": False,
            "blocked_by_distrust": True,
            "blocked_by_boycott": True,
            "npc": agent.name,
            "interlocutor": player_name,
            "policy": policy.to_dict(),
            "npc_speech": (
                f"Lo siento, {player_name}, pero pesa sobre ti un embargo oficial aprobado en {alabel} de {wname}. "
                f"Ningún comercio local puede venderte hasta que se levante el boicot."
            ),
        }

    if not policy.allow_trade:
        return {
            "success": False,
            "blocked_by_distrust": True,
            "blocked_by_boycott": False,
            "npc": agent.name,
            "interlocutor": player_name,
            "policy": policy.to_dict(),
            "npc_speech": (
                f"No te venderé ni una sola pieza, {player_name}. Recuerdo bien cómo intentaste estafarme "
                f"y no me fío de tus monedas."
            ),
        }

    if city_market is None:
        return {"success": False, "error": "Mercado gremial no disponible."}

    tx = city_market.execute_transaction(
        buyer_name=player_name,
        comm_id=commodity_id,
        quantity=float(quantity),
        buyer_funds=float(player_funds),
        price_multiplier=policy.price_multiplier,
    )
    if not tx.get("success"):
        return {**tx, "npc": agent.name, "policy": policy.to_dict()}

    # Recaudar tasa fiscal comunal (Fase 6) y acreditar monto neto al NPC
    tax_paid = ws.governance.collect_tax(tx["total_cost"], reason="venta_jugador")
    net_to_npc = round(max(0.0, tx["total_cost"] - tax_paid), 2)
    agent.sheet.inventory.silver_coins = round(agent.sheet.inventory.silver_coins + net_to_npc, 2)
    cortex.record_event(
        event_text=(
            f"Venta comercial (T-{ws.chronos.tick}): vendió {quantity:g}x '{tx['commodity_name']}' a "
            f"{player_name} por {tx['total_cost']:.2f} {csym} (neto {net_to_npc:.2f} {csym}, tasa {tax_paid:.2f} {csym} | política {policy.tier})."
        ),
        tick=ws.chronos.tick,
        importance=0.68,
        valence=+0.35 if policy.trust_score >= 0 else -0.05,
        entities=[agent.name, player_name, tx["commodity_name"], "comercio"],
        provenance="direct_experience",
        source_agent=player_name,
    )

    if policy.tier == "TRUSTED_BENEFACTOR":
        speech = (
            f"Aquí tienes {quantity:g}x {tx['commodity_name']}, {player_name}. "
            f"Con mi descuento de gratitud del 20% son solo {tx['total_cost']:.2f} {csym} (precio normal {tx['base_unit_price'] * quantity:.2f} {csym})."
        )
    elif policy.tier == "SUSPICIOUS":
        speech = (
            f"Te entrego {quantity:g}x {tx['commodity_name']}, pero verifico el pago primero por los avisos que corren. "
            f"Son {tx['total_cost']:.2f} {csym} con el recargo de caución (+30%)."
        )
    else:
        speech = f"Trato hecho, {player_name}: {quantity:g}x {tx['commodity_name']} por {tx['total_cost']:.2f} {cname}."

    return {
        "success": True,
        "blocked_by_distrust": False,
        "blocked_by_boycott": False,
        "npc": agent.name,
        "interlocutor": player_name,
        "transaction": tx,
        "tax_paid": tax_paid,
        "net_to_npc": net_to_npc,
        "treasury_after": ws.governance.treasury_silver,
        "npc_silver_after": agent.sheet.inventory.silver_coins,
        "policy": policy.to_dict(),
        "npc_speech": speech,
    }


def get_climate_disrupted_biomes(ws) -> List[str]:
    """
    Determina qué biomas proveedores sufren cortes de ruta hacia el nodo central (`hub_biome_id`)
    por condiciones meteorológicas adversas, operando dinámicamente sobre `ws.topology`.
    """
    weathers = ws.chronos.biome_weathers
    resil = float(ws.era_package.get_travel_profile().get("weather_resilience", 0.25)) if hasattr(ws, "era_package") else 0.0
    if resil >= 0.70:
        return []

    topo = getattr(ws, "topology", None) or SpatialTopologyNetwork
    biomes = getattr(topo, "biomes", SpatialTopologyNetwork.BIOMES)
    hub = getattr(topo, "hub_biome_id", "valle") or next(iter(biomes.keys()), "valle")

    supply_biomes = set()
    if ws.city_market is not None:
        for c in ws.city_market.commodities.values():
            ob = getattr(c, "origin_biome", None)
            if ob and ob in biomes:
                supply_biomes.add(ob)
    for classic in ("granja", "bosque", "cantera", "costa"):
        if classic in biomes:
            supply_biomes.add(classic)
    if not supply_biomes:
        supply_biomes = {bid for bid in biomes if bid != hub}

    disrupted: List[str] = []
    for b_id in sorted(supply_biomes):
        if b_id == hub:
            continue
        route = topo.find_travel_route(b_id, hub, weathers, weather_resilience=resil)
        if not route.get("can_travel", True):
            disrupted.append(b_id)
            continue
        direct_pass = topo.get_pass_between(b_id, hub)
        if direct_pass is not None:
            is_open, _ = SpatialTopologyNetwork.check_pass_transit(
                direct_pass, weathers.get(b_id, "despejado"), weathers.get(hub, "despejado")
            )
            if not is_open:
                disrupted.append(b_id)
        elif b_id == "costa" and "lago" in biomes and hub == "valle":
            p1 = topo.get_pass_between("costa", "lago")
            p2 = topo.get_pass_between("lago", "valle")
            ok1 = SpatialTopologyNetwork.check_pass_transit(p1, weathers.get("costa", "despejado"), weathers.get("lago", "despejado"))[0] if p1 else True
            ok2 = SpatialTopologyNetwork.check_pass_transit(p2, weathers.get("lago", "despejado"), weathers.get("valle", "despejado"))[0] if p2 else True
            if not (ok1 and ok2):
                disrupted.append(b_id)
    return disrupted

def step_market_with_climate_and_politics(ws, city_market: Optional[Any] = None,
                                          elapsed_ticks: int = 1) -> Dict[str, Any]:
    """Avanza el mercado acoplando cortes climáticos de pasos, aranceles, subsidios y topes de precios."""
    mkt = city_market or ws.city_market
    if mkt is None:
        return {"blocked_biomes": [], "disruptions": []}
    blocked = ws.get_climate_disrupted_biomes()
    init_pop = max(1.0, float(getattr(ws, "_initial_population_count", len(ws.npcs) or 50)))
    pop_scale = round(max(0.25, min(3.0, len(ws.npcs) / init_pop)), 3)
    mkt.simulate_consumption_and_replenishment(
        elapsed_ticks=elapsed_ticks,
        blocked_biomes=blocked,
        tariff_rate=ws.governance.caravan_tariff_rate,
        flour_subsidy=ws.governance.flour_subsidy_active,
        price_cap_multiplier=ws.governance.price_cap_multiplier,
        ticks_per_day=int(getattr(ws.chronos, "ticks_per_day", 96)),
        population_scale=pop_scale,
    )
    disruptions = list(getattr(mkt, "last_supply_disruptions", []))
    crisis_event_id = None
    if disruptions and hasattr(ws.simulation, "narrative_fields"):
        hub_biome = getattr(getattr(ws, "topology", None), "hub_biome_id", "valle")
        hub_loc = next((l for l in ws.locations.values() if l.region == hub_biome), next(iter(ws.locations.values()), None))
        staple_tags = list(getattr(mkt, "staple_commodity_ids", ["suministro"]))[:2]
        tpd = int(getattr(ws.chronos, "ticks_per_day", 96))
        ws.simulation.narrative_fields.spawn_dynamic_attractor(
            attractor_id="attr_escasez_climatica",
            title="Carestía por Cortes Climáticos en el Mercado",
            description=f"Rutas de abastecimiento afectadas: {', '.join(disruptions[:3])}.",
            location_id=hub_loc.id if hub_loc else "plaza_valle",
            location_name=hub_loc.name if hub_loc else "Plaza Central",
            thematic_tags=["comercio", *staple_tags, "solidaridad", "precios"],
            valence_impact=-0.30,
            intensity=0.84,
            expires_at_tick=ws.chronos.tick + tpd,
        )
        # Registrar crisis de abastecimiento en WorldHistory (con deduplicación temporal) para encadenar leyes/delitos
        if hasattr(ws, "world_history"):
            last_crisis_tick = int(getattr(ws, "_last_supply_crisis_tick", -9999))
            last_crisis_biomes = tuple(getattr(ws, "_last_supply_crisis_biomes", ()))
            cur_biomes_key = tuple(sorted(blocked))
            if (ws.chronos.tick - last_crisis_tick) >= max(24, tpd // 2) or cur_biomes_key != last_crisis_biomes:
                clim_causes = ws.world_history.find_recent_events_by_type(
                    ["climate_disruption", "crisis"], current_tick=ws.chronos.tick, max_age_ticks=tpd * 3, limit=2
                )
                ev_c = ws.world_history.record_event(
                    event_type="economic_crisis",
                    tick=ws.chronos.tick,
                    calendar_year=ws.chronos.calendar_year,
                    location_id=hub_loc.id if hub_loc else "world",
                    region=hub_biome or "global",
                    action_summary=(
                        f"Escasez en el mercado por cortes climáticos en rutas ({', '.join(blocked[:3])}): "
                        f"{'; '.join(disruptions[:3])}."
                    ),
                    preconditions={
                        "blocked_biomes": list(blocked),
                        "weathers": {b: ws.chronos.biome_weathers.get(b, "despejado") for b in blocked},
                        "population_scale": pop_scale,
                    },
                    causes=clim_causes,
                    sources=["market_ledger", "climate_observation"],
                    certainty=0.94,
                    duration_ticks=max(24, int(elapsed_ticks)),
                    metadata={"disruptions": disruptions[:4], "blocked_biomes": list(blocked)},
                )
                crisis_event_id = ev_c.event_id
                ws._last_supply_crisis_tick = ws.chronos.tick
                ws._last_supply_crisis_biomes = cur_biomes_key
    return {"blocked_biomes": blocked, "disruptions": disruptions, "crisis_event_id": crisis_event_id}

def get_political_status(ws, city_market: Optional[Any] = None) -> Dict[str, Any]:
    """Devuelve estado completo de Gobernanza, Tesorería, Facciones, Leyes, Préstamos y Agencia (Fase 6)."""
    mkt = city_market or ws.city_market
    snap = ws.governance.get_policy_snapshot()
    active_contracts: List[Dict[str, Any]] = []
    seen_cids = set()
    for ag in ws.active_agents.values():
        inst = getattr(ag.sheet, "institutions", None)
        if not inst:
            continue
        for c in inst.active_contracts:
            if c.id not in seen_cids:
                seen_cids.add(c.id)
                active_contracts.append(asdict(c))

    return {
        "tick": ws.chronos.tick,
        "time_str": ws.chronos.formatted_time,
        "governance": snap,
        "climate_disrupted_biomes": ws.get_climate_disrupted_biomes(),
        "market_disruptions": list(getattr(mkt, "last_supply_disruptions", [])) if mkt else [],
        "loans": [asdict(l) for l in ws.agency_toolbox.loans[-20:]],
        "active_loans_count": sum(1 for l in ws.agency_toolbox.loans if l.status == "active"),
        "bilateral_trades_count": len(ws.agency_toolbox.bilateral_trades_log),
        "recent_bilateral_trades": ws.agency_toolbox.bilateral_trades_log[-10:],
        "communal_builds_count": len(ws.agency_toolbox.communal_builds_log),
        "recent_communal_builds": ws.agency_toolbox.communal_builds_log[-10:],
        "contracts_count": len(active_contracts),
        "recent_contracts": active_contracts[-10:],
        "active_attractors": ws.simulation.narrative_fields.list_active_attractors(),
        "tool_schemas": TOOL_SCHEMAS,
    }

def trigger_civic_assembly(ws, proposer_name: Optional[str] = None,
                           forced_type: Optional[str] = None,
                           target_entity: Optional[str] = None,
                           city_market: Optional[Any] = None) -> Dict[str, Any]:
    """Convoca una asamblea gremial y somete a votación racional entre los agentes hidratados."""
    mkt = city_market or ws.city_market
    # Garantizar quórum mínimo de 4 agentes representativos si hay pocos hidratados (multi-época)
    if len(ws.active_agents) < 4:
        for default_name in ("Valia", "Bruno", "Tressa", "Julian", "Belisario", "Elena"):
            if default_name in ws.npcs:
                ws.get_or_create_full_agent(default_name)
            if len(ws.active_agents) >= 5:
                break
        if len(ws.active_agents) < 4:
            for living_name in list(ws.npcs.keys()):
                if living_name not in ws.active_agents:
                    ws.get_or_create_full_agent(living_name)
                if len(ws.active_agents) >= 5:
                    break

    proposer = ws.get_or_create_full_agent(proposer_name) if proposer_name else next(iter(ws.active_agents.values()), None)
    if not proposer:
        return {"success": False, "error": "No hay agentes disponibles para convocar la asamblea."}

    motion = ws.governance.propose_contextual_motion(
        proposer_agent=proposer,
        world_server=ws,
        city_market=mkt,
        current_tick=ws.chronos.tick,
        forced_type=forced_type,
        target_entity=target_entity,
    )
    if not motion:
        return {"success": False, "error": "No se pudo formular moción legislativa."}

    voters = list(ws.active_agents.values())
    res = ws.governance.conduct_assembly_vote(
        motion=motion,
        voter_agents=voters,
        world_server=ws,
        city_market=mkt,
        current_tick=ws.chronos.tick,
    )
    return {"success": True, **res}

def execute_npc_agency_tool(ws, npc_name: str, tool_name: str,
                            params: Optional[Dict[str, Any]] = None,
                            city_market: Optional[Any] = None) -> Dict[str, Any]:
    """Ejecuta una herramienta formal de agencia (NPCAgencyToolbox) en nombre de un NPC."""
    agent = ws.get_or_create_full_agent(npc_name)
    if not agent:
        return {"success": False, "error": f"NPC '{npc_name}' no encontrado."}
    return ws.agency_toolbox.execute_action_tool(
        tool_name=tool_name,
        agent=agent,
        params=params or {},
        world_server=ws,
        city_market=city_market or ws.city_market,
        governance=ws.governance,
        current_tick=ws.chronos.tick,
    )
