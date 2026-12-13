"""
Catálogo de Herramientas de Agencia Socio-Económica y Política para NPCs
(core/agency_tools.py — Fase 6: Action Affordances ejecutables).

Proporciona acciones causales reales con impacto en el mundo, la tesorería, el mercado,
los solares edificables, los contratos bilaterales y el córtex cognitivo:
  1. TRADE_WITH_NPC           — Comercio bilateral directo NPC↔NPC con impuesto fiscal y relación TRADES_WITH.
  2. PROPOSE_CONTRACT         — Acuerdo bilateral formal en SocialInstitutionsManager con plazo real.
  3. SETTLE_CONTRACTS         — Liquidación automática de contratos vencidos (cumplimiento vs. incumplimiento/agravio).
  4. REQUEST_LOAN / REPAY     — Préstamo formal entre NPCs o desde Tesorería con interés y mora en MoralLedger.
  5. CONTRIBUTE_COMMUNAL_BUILD — Aporte autónomo de NPCs a los 100 solares edificables del mapa.
  6. PROPOSE_LAW / VOTE       — Iniciativa legislativa y asamblea gremial conectada a GovernanceEngine.
"""
from dataclasses import dataclass, asdict
from typing import Any, Dict, List, Optional

from core.reputation_commerce import SocialReputationEngine


@dataclass
class LoanRecord:
    loan_id: str
    borrower: str
    lender: str              # Nombre de NPC o "Tesorería Comunal"
    principal: float
    repayment_due: float
    issued_tick: int
    due_tick: int
    status: str = "active"   # "active", "repaid", "defaulted"


TOOL_SCHEMAS: List[Dict[str, str]] = [
    {"tool": "TRADE_WITH_NPC", "desc": "Compra directa de producto/insumo entre dos NPCs aplicando reputación e impuesto."},
    {"tool": "PROPOSE_CONTRACT", "desc": "Firma un contrato bilateral de suministro o servicio con plazo y pago acordado."},
    {"tool": "REQUEST_LOAN", "desc": "Solicita un préstamo formal con plazo de devolución a un prestamista solvente o a la tesorería."},
    {"tool": "CONTRIBUTE_COMMUNAL_BUILD", "desc": "Aporta madera y piedra a un solar edificable del bioma pagando materiales con plata propia."},
    {"tool": "PROPOSE_LAW", "desc": "Convoca una asamblea gremial para votar una moción fiscal, subsidio, obra o boicot."},
]


class NPCAgencyToolbox:
    """Ejecutor auditable de herramientas socio-económicas y políticas para los NPCs de Aethelgard."""

    def __init__(self):
        self.loans: List[LoanRecord] = []
        self.bilateral_trades_log: List[Dict[str, Any]] = []
        self.communal_builds_log: List[Dict[str, Any]] = []
        self._loan_counter: int = 0

    @staticmethod
    def _currency_symbol(world_server: Optional[Any], governance: Optional[Any] = None) -> str:
        if world_server is not None and getattr(world_server, "era_package", None) is not None:
            return world_server.era_package.currency.symbol
        if governance is not None and getattr(governance, "era_package", None) is not None:
            return governance.era_package.currency.symbol
        return "MP"

    # --- 1. COMERCIO BILATERAL DIRECTO NPC <-> NPC ---
    def trade_with_npc(self, buyer_agent: Any, seller_agent: Any,
                       commodity_id: str, quantity: float,
                       city_market: Any, governance: Optional[Any],
                       current_tick: int,
                       world_server: Optional[Any] = None) -> Dict[str, Any]:
        if buyer_agent.name == seller_agent.name:
            return {"success": False, "reason": "No puede comerciar consigo mismo."}
        if city_market is None:
            return {"success": False, "reason": "Mercado no disponible."}

        csym = self._currency_symbol(world_server, governance)
        buyer_cortex = getattr(buyer_agent.memory, "cortex", None)
        seller_cortex = getattr(seller_agent.memory, "cortex", None)

        # Evaluar política de reputación del vendedor respecto al comprador + boicot oficial
        pol = SocialReputationEngine.evaluate_commercial_policy(seller_agent, seller_cortex, buyer_agent.name)
        if not pol.allow_trade or (governance and governance.is_boycotted(buyer_agent.name)):
            return {
                "success": False,
                "blocked": True,
                "reason": f"{seller_agent.name} rechaza comerciar con {buyer_agent.name} por desconfianza o boicot oficial.",
            }

        comm = city_market.get_commodity(commodity_id)
        if not comm or comm.total_stock < quantity:
            return {"success": False, "reason": f"Stock insuficiente de '{commodity_id}'."}

        unit_price = round(max(comm.min_price, comm.current_price * pol.price_multiplier), 2)
        gross_cost = round(unit_price * quantity, 2)
        if buyer_agent.sheet.inventory.silver_coins < gross_cost:
            return {"success": False, "reason": f"{buyer_agent.name} no tiene {gross_cost:.2f} {csym}."}

        # Ejecutar transferencia real de stock, moneda e impuesto fiscal hacia la tesorería comunal
        comm.total_stock = round(comm.total_stock - quantity, 3)
        comm.update_price_from_scarcity()
        tax_paid = governance.collect_tax(gross_cost, reason="comercio_bilateral") if governance else 0.0
        net_to_seller = round(max(0.0, gross_cost - tax_paid), 2)

        buyer_agent.sheet.inventory.silver_coins = round(buyer_agent.sheet.inventory.silver_coins - gross_cost, 2)
        seller_agent.sheet.inventory.silver_coins = round(seller_agent.sheet.inventory.silver_coins + net_to_seller, 2)

        # Reforzar grafo relacional TRADES_WITH y registrar en diarios (lazy para velocidad O(1))
        if buyer_cortex:
            buyer_cortex.add_entity_relation(buyer_agent.name, seller_agent.name, "TRADES_WITH", weight=0.75, sentiment=+0.25, tick=current_tick, notes=f"Compró {comm.name}")
            buyer_cortex.record_event(
                event_text=f"Comercio bilateral (T-{current_tick}): compré {quantity:g}x '{comm.name}' a {seller_agent.name} por {gross_cost:.2f} {csym} (impuesto {tax_paid:.2f} {csym}).",
                tick=current_tick, importance=0.56, valence=+0.22,
                entities=[buyer_agent.name, seller_agent.name, comm.name, "comercio"],
                provenance="direct_experience", source_agent=seller_agent.name, lazy_embed=True,
            )
        if seller_cortex:
            seller_cortex.add_entity_relation(seller_agent.name, buyer_agent.name, "TRADES_WITH", weight=0.75, sentiment=+0.25, tick=current_tick, notes=f"Vendió {comm.name}")
            seller_cortex.record_event(
                event_text=f"Comercio bilateral (T-{current_tick}): vendí {quantity:g}x '{comm.name}' a {buyer_agent.name} recibiendo {net_to_seller:.2f} {csym} netos (impuesto {tax_paid:.2f} {csym}).",
                tick=current_tick, importance=0.56, valence=+0.28,
                entities=[seller_agent.name, buyer_agent.name, comm.name, "comercio"],
                provenance="direct_experience", source_agent=buyer_agent.name, lazy_embed=True,
            )

        rec = {
            "tick": current_tick,
            "buyer": buyer_agent.name,
            "seller": seller_agent.name,
            "commodity_id": comm.id,
            "commodity_name": comm.name,
            "quantity": quantity,
            "gross_cost": gross_cost,
            "tax_paid": tax_paid,
            "net_to_seller": net_to_seller,
        }
        self.bilateral_trades_log.append(rec)
        if len(self.bilateral_trades_log) > 80:
            self.bilateral_trades_log = self.bilateral_trades_log[-80:]

        if world_server is not None and hasattr(world_server, "world_history") and gross_cost >= 20.0:
            loc_id = world_server.npcs.get(buyer_agent.name, {}).get("current_location", "world")
            world_server.world_history.record_event(
                event_type="economic_event",
                tick=current_tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=loc_id,
                region="global",
                action_summary=(
                    f"Operación comercial destacada: {buyer_agent.name} adquiere {quantity:g}x '{comm.name}' "
                    f"de {seller_agent.name} por {gross_cost:.2f} {csym}."
                ),
                participants=[buyer_agent.name, seller_agent.name],
                participant_roles={buyer_agent.name: "buyer", seller_agent.name: "seller"},
                preconditions={"unit_price": unit_price, "commodity_id": comm.id},
                metadata=rec,
            )

        return {"success": True, **rec}

    # --- 2. CONTRATOS BILATERALES FORMALES (SocialInstitutionsManager) ---
    def propose_contract(self, initiator_agent: Any, counterparty_agent: Any,
                         terms: str, compensation_silver: float,
                         current_tick: int, duration_ticks: int = 96,
                         world_server: Optional[Any] = None) -> Dict[str, Any]:
        csym = self._currency_symbol(world_server)
        c_init = initiator_agent.sheet.institutions.create_contract(
            counterparty=counterparty_agent.name,
            terms=terms,
            compensation=f"{compensation_silver:.2f} {csym}",
            current_tick=current_tick,
            duration_ticks=duration_ticks,
        )
        # Registrar copia espejo en la contraparte
        c_cp = counterparty_agent.sheet.institutions.create_contract(
            counterparty=initiator_agent.name,
            terms=terms,
            compensation=f"{compensation_silver:.2f} {csym}",
            current_tick=current_tick,
            duration_ticks=duration_ticks,
        )
        c_cp.id = c_init.id
        c_cp.initiator_name = initiator_agent.name
        c_cp.counterparty_name = counterparty_agent.name

        for ag, other in ((initiator_agent, counterparty_agent), (counterparty_agent, initiator_agent)):
            cortex = getattr(ag.memory, "cortex", None)
            if cortex:
                cortex.record_event(
                    event_text=f"Contrato firmado (T-{current_tick}): '{terms}' con {other.name} por {compensation_silver:.2f} {csym} (vence T-{c_init.deadline_tick}).",
                    tick=current_tick, importance=0.68, valence=+0.15,
                    entities=[ag.name, other.name, "contrato"],
                    provenance="direct_experience", source_agent=other.name, lazy_embed=True,
                )
        return {"success": True, "contract": asdict(c_init)}

    def settle_due_contracts(self, active_agents: Dict[str, Any], city_market: Optional[Any],
                             governance: Optional[Any], current_tick: int,
                             world_server: Optional[Any] = None) -> List[Dict[str, Any]]:
        """Evalúa contratos próximos a vencer: liquida cumplimiento si hay fondos/stock o registra incumplimiento real."""
        events: List[Dict[str, Any]] = []
        processed_ids = set()
        for ag in active_agents.values():
            inst = getattr(ag.sheet, "institutions", None)
            if not inst:
                continue
            for c in list(inst.active_contracts):
                if c.status != "active" or c.id in processed_ids:
                    continue
                if current_tick < c.deadline_tick:
                    continue
                processed_ids.add(c.id)
                init_ag = active_agents.get(c.initiator_name)
                cp_ag = active_agents.get(c.counterparty_name)
                if not init_ag or not cp_ag:
                    c.status = "breached"
                    continue

                # Extraer monto numérico del contrato
                try:
                    payout = float(c.compensation_terms.split()[0])
                except Exception:
                    payout = 10.0

                # Si el iniciador tiene fondos y la contraparte tiene buena disposición/producto -> cumplir
                can_fulfill = (init_ag.sheet.inventory.silver_coins >= payout)
                if can_fulfill:
                    tax = governance.collect_tax(payout, reason="contrato") if governance else 0.0
                    init_ag.sheet.inventory.silver_coins = round(init_ag.sheet.inventory.silver_coins - payout, 2)
                    cp_ag.sheet.inventory.silver_coins = round(cp_ag.sheet.inventory.silver_coins + max(0.0, payout - tax), 2)
                    init_ag.sheet.institutions.fulfill_contract(c.id)
                    cp_ag.sheet.institutions.fulfill_contract(c.id)
                    events.append({
                        "type": "contract_fulfilled",
                        "contract_id": c.id,
                        "initiator": init_ag.name,
                        "counterparty": cp_ag.name,
                        "payout": payout,
                        "tax_paid": tax,
                    })
                else:
                    # Incumplimiento real -> agravio en MoralLedger y aumento de sospecha ToM
                    for target_ag, culprit in ((init_ag, cp_ag.name), (cp_ag, init_ag.name)):
                        for cc in target_ag.sheet.institutions.active_contracts:
                            if cc.id == c.id:
                                cc.status = "breached"
                        target_ag.sheet.institutions.moral_ledger.record_grievance(
                            agent_name=culprit, magnitude=0.40,
                            reason=f"Incumplió contrato '{c.description_terms}' (T-{current_tick})."
                        )
                        if hasattr(target_ag.sheet, "tom"):
                            tm = target_ag.sheet.tom.get_or_create_model(culprit, default_intent="Incumplidor de contratos")
                            tm.suspicion_level = min(1.0, tm.suspicion_level + 0.22)
                    events.append({
                        "type": "contract_breached",
                        "contract_id": c.id,
                        "initiator": init_ag.name,
                        "counterparty": cp_ag.name,
                    })
                    if world_server is not None and hasattr(world_server, "world_history"):
                        loc_id = world_server.npcs.get(init_ag.name, {}).get("current_location", "world")
                        world_server.world_history.record_event(
                            event_type="conflict",
                            tick=current_tick,
                            calendar_year=world_server.chronos.calendar_year,
                            location_id=loc_id,
                            region="global",
                            action_summary=f"Incumplimiento contractual entre {init_ag.name} y {cp_ag.name} ('{c.description_terms}').",
                            participants=[init_ag.name, cp_ag.name],
                            participant_roles={init_ag.name: "actor", cp_ag.name: "affected"},
                            metadata={"contract_id": c.id},
                        )
        return events

    # --- 3. PRÉSTAMOS FORMALES Y MORA ---
    def request_loan(self, borrower_agent: Any, amount_silver: float,
                     lender_agent: Optional[Any], governance: Optional[Any],
                     current_tick: int, duration_ticks: int = 192,
                     kinship: Optional[Any] = None,
                     world_server: Optional[Any] = None) -> Dict[str, Any]:
        # Impedir préstamos múltiples simultáneos activos para el mismo deudor
        if any(l.borrower == borrower_agent.name and l.status == "active" for l in self.loans):
            return {"success": False, "reason": f"{borrower_agent.name} ya tiene un préstamo activo."}

        amt = round(max(5.0, float(amount_silver)), 2)
        lender_name = "Tesorería Comunal"
        is_family_loan = False
        if lender_agent is not None and lender_agent.name != borrower_agent.name and lender_agent.sheet.inventory.silver_coins >= amt + 15.0:
            # Verificar reputación del deudor ante el prestamista
            l_cortex = getattr(lender_agent.memory, "cortex", None)
            pol = SocialReputationEngine.evaluate_commercial_policy(lender_agent, l_cortex, borrower_agent.name)
            if not pol.allow_trade:
                return {"success": False, "reason": f"{lender_agent.name} deniega el crédito a {borrower_agent.name} por desconfianza."}
            lender_agent.sheet.inventory.silver_coins = round(lender_agent.sheet.inventory.silver_coins - amt, 2)
            lender_name = lender_agent.name
            if kinship is not None and kinship.get_relationship(borrower_agent.name, lender_agent.name)["code"] in ("spouse", "parent", "child", "sibling"):
                is_family_loan = True
        elif governance is not None and governance.treasury_silver >= amt + 25.0:
            governance.treasury_silver = round(governance.treasury_silver - amt, 2)
            lender_name = "Tesorería Comunal"
        else:
            return {"success": False, "reason": "Sin prestamista ni liquidez en tesorería."}

        borrower_agent.sheet.inventory.silver_coins = round(borrower_agent.sheet.inventory.silver_coins + amt, 2)
        # Préstamo familiar directo sin interés (0%) vs. préstamo comercial/tesorería (10%)
        repay_due = round(amt if is_family_loan else (amt * 1.10), 2)
        self._loan_counter += 1
        loan = LoanRecord(
            loan_id=f"loan_{current_tick}_{self._loan_counter:03d}",
            borrower=borrower_agent.name,
            lender=lender_name,
            principal=amt,
            repayment_due=repay_due,
            issued_tick=current_tick,
            due_tick=current_tick + duration_ticks,
        )
        self.loans.append(loan)
        if len(self.loans) > 80:
            self.loans = self.loans[-80:]

        csym = self._currency_symbol(world_server, governance)
        b_cortex = getattr(borrower_agent.memory, "cortex", None)
        if b_cortex:
            b_cortex.bi_temporal.assert_fact(
                subject=borrower_agent.name,
                predicate="deuda_formal",
                object_value=f"{repay_due:.2f} {csym} con {lender_name} (vence T-{loan.due_tick})",
                tick=current_tick, source_type="direct_observation", source_agent=lender_name, confidence=0.98,
                tags=["deuda", "prestamo", "economia"],
            )
            b_cortex.record_event(
                event_text=f"Préstamo formal (T-{current_tick}): recibí {amt:.2f} {csym} de {lender_name}; debo devolver {repay_due:.2f} {csym} antes de T-{loan.due_tick}.",
                tick=current_tick, importance=0.72, valence=+0.10,
                entities=[borrower_agent.name, lender_name, "prestamo", "deuda"],
                provenance="direct_experience", source_agent=lender_name, lazy_embed=True,
            )

        return {"success": True, "loan": asdict(loan)}

    def settle_due_loans(self, active_agents: Dict[str, Any], governance: Optional[Any],
                         current_tick: int,
                         world_server: Optional[Any] = None) -> List[Dict[str, Any]]:
        csym = self._currency_symbol(world_server, governance)
        events: List[Dict[str, Any]] = []
        for loan in self.loans:
            if loan.status != "active" or current_tick < loan.due_tick:
                continue
            borrower = active_agents.get(loan.borrower)
            if not borrower:
                continue
            lender = active_agents.get(loan.lender) if loan.lender != "Tesorería Comunal" else None

            if borrower.sheet.inventory.silver_coins >= loan.repayment_due + 2.0:
                borrower.sheet.inventory.silver_coins = round(borrower.sheet.inventory.silver_coins - loan.repayment_due, 2)
                if lender is not None:
                    lender.sheet.inventory.silver_coins = round(lender.sheet.inventory.silver_coins + loan.repayment_due, 2)
                    lender.sheet.institutions.moral_ledger.record_favor(
                        borrower.name, 0.35, f"Devolvió puntualmente el préstamo de {loan.repayment_due:.2f} {csym}."
                    )
                elif governance is not None:
                    governance.treasury_silver = round(governance.treasury_silver + loan.repayment_due, 2)
                loan.status = "repaid"
                b_cortex = getattr(borrower.memory, "cortex", None)
                if b_cortex:
                    b_cortex.bi_temporal.assert_fact(
                        subject=borrower.name, predicate="deuda_formal", object_value="saldada",
                        tick=current_tick, source_type="direct_observation", source_agent=borrower.name,
                    )
                events.append({"type": "loan_repaid", "loan_id": loan.loan_id, "borrower": loan.borrower, "lender": loan.lender, "amount": loan.repayment_due})
            else:
                loan.status = "defaulted"
                if lender is not None:
                    lender.sheet.institutions.moral_ledger.record_grievance(
                        borrower.name, 0.55, f"Impagó préstamo vencido de {loan.repayment_due:.2f} {csym} (T-{current_tick})."
                    )
                    if hasattr(lender.sheet, "tom"):
                        tm = lender.sheet.tom.get_or_create_model(borrower.name, default_intent="Deudor moroso")
                        tm.suspicion_level = min(1.0, tm.suspicion_level + 0.30)
                if world_server is not None and hasattr(world_server, "world_history"):
                    loc_id = world_server.npcs.get(loan.borrower, {}).get("current_location", "world")
                    parts = [loan.borrower] + ([loan.lender] if loan.lender in world_server.npcs else [])
                    world_server.world_history.record_event(
                        event_type="economic_event",
                        tick=current_tick,
                        calendar_year=world_server.chronos.calendar_year,
                        location_id=loc_id,
                        region="global",
                        action_summary=f"Impago de préstamo formal: {loan.borrower} incurre en mora de {loan.repayment_due:.2f} {csym} con {loan.lender}.",
                        participants=parts,
                        participant_roles={loan.borrower: "debtor", **({loan.lender: "creditor"} if loan.lender in world_server.npcs else {})},
                        metadata={"loan_id": loan.loan_id, "amount": loan.repayment_due},
                    )
                events.append({"type": "loan_defaulted", "loan_id": loan.loan_id, "borrower": loan.borrower, "lender": loan.lender, "amount": loan.repayment_due})
        return events

    # --- 4. APORTE AUTÓNOMO DE NPCS A SOLARES EDIFICABLES ---
    def contribute_to_communal_build(self, agent: Any, world_server: Any,
                                     current_tick: int, plot_id: Optional[str] = None,
                                     silver_budget: float = 12.0) -> Dict[str, Any]:
        if agent.sheet.inventory.silver_coins < silver_budget + 8.0:
            return {"success": False, "reason": "Sin excedente de plata suficiente para patrocinar obra comunal."}

        target_plot = world_server.buildable_plots.get(plot_id) if plot_id else None
        if target_plot is None or target_plot.is_constructed:
            npc_info = world_server.npcs.get(agent.name, {})
            w_loc = world_server.locations.get(npc_info.get("workplace_id", ""))
            pref_region = w_loc.region if w_loc else "valle"
            same_biome = [p for p in world_server.buildable_plots.values() if (not p.is_constructed) and p.region == pref_region]
            any_unbuilt = [p for p in world_server.buildable_plots.values() if not p.is_constructed]
            pool = same_biome or any_unbuilt
            target_plot = pool[0] if pool else None

        if target_plot is None:
            return {"success": False, "reason": "Todos los solares disponibles están edificados."}

        wood_add = 12
        stone_add = 10
        agent.sheet.inventory.silver_coins = round(agent.sheet.inventory.silver_coins - silver_budget, 2)
        res = world_server.contribute_to_buildable_plot(
            plot_id=target_plot.id,
            builder_name=agent.name,
            wood=wood_add,
            stone=stone_add,
            building_name=f"Obra Gremial de {agent.name}",
        )
        csym = self._currency_symbol(world_server)
        era_id_now = getattr(getattr(world_server, "era_package", None), "era_id", "aethelgard_medieval")
        mat_label = (
            "módulos estructurales y aleación" if era_id_now == "future_2500"
            else ("acero y hormigón" if era_id_now == "contemporary_2026" else "madera y piedra")
        )
        cortex = getattr(agent.memory, "cortex", None)
        if cortex:
            cortex.record_event(
                event_text=f"Obra comunal (T-{current_tick}): patrociné {wood_add + stone_add} uds de {mat_label} (-{silver_budget:.0f} {csym}) para '{target_plot.name}'.",
                tick=current_tick, importance=0.66, valence=+0.40,
                entities=[agent.name, target_plot.name, "obra_comunal"],
                provenance="direct_experience", lazy_embed=True,
            )
        rec = {
            "tick": current_tick,
            "actor": agent.name,
            "plot_id": target_plot.id,
            "plot_name": target_plot.name,
            "wood": wood_add,
            "stone": stone_add,
            "silver_spent": silver_budget,
            "completed": bool(res.get("completed")),
        }
        self.communal_builds_log.append(rec)
        if len(self.communal_builds_log) > 60:
            self.communal_builds_log = self.communal_builds_log[-60:]
        if rec["completed"] and hasattr(world_server, "world_history"):
            world_server.world_history.record_event(
                event_type="infrastructure_built",
                tick=current_tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=target_plot.id,
                region=target_plot.region,
                action_summary=f"{agent.name} culmina la construcción de '{target_plot.building_name or target_plot.name}' en {target_plot.region}.",
                participants=[agent.name],
                participant_roles={agent.name: "patron_builder"},
                metadata=rec,
            )
        return {"success": True, **rec, "plot_result": res}

    # --- DISPATCHER UNIFICADO DE HERRAMIENTAS DE AGENCIA ---
    def execute_action_tool(self, tool_name: str, agent: Any, params: Dict[str, Any],
                            world_server: Any, city_market: Optional[Any],
                            governance: Optional[Any], current_tick: int) -> Dict[str, Any]:
        t = (tool_name or "").strip().upper()
        fallback_peer = next((n for n in world_server.npcs if n != agent.name), agent.name)
        fallback_comm = next(iter(city_market.commodities.keys()), "harina") if (city_market and getattr(city_market, "commodities", None)) else "harina"
        if t == "TRADE_WITH_NPC":
            seller = world_server.get_or_create_full_agent(params.get("seller_name", fallback_peer))
            if not seller:
                return {"success": False, "reason": "Vendedor no encontrado."}
            return self.trade_with_npc(
                agent, seller, params.get("commodity_id", fallback_comm),
                float(params.get("quantity", 1.0)), city_market, governance, current_tick,
                world_server=world_server,
            )
        if t == "PROPOSE_CONTRACT":
            cp = world_server.get_or_create_full_agent(params.get("counterparty_name", fallback_peer))
            if not cp:
                return {"success": False, "reason": "Contraparte no encontrada."}
            return self.propose_contract(
                agent, cp, params.get("terms", "Acuerdo de suministro acordado"),
                float(params.get("compensation_silver", 12.0)),
                current_tick, int(params.get("duration_ticks", 96)),
                world_server=world_server,
            )
        if t == "REQUEST_LOAN":
            lender_name = params.get("lender_name")
            lender = world_server.get_or_create_full_agent(lender_name) if lender_name else None
            return self.request_loan(
                agent, float(params.get("amount_silver", 18.0)),
                lender, governance, current_tick, int(params.get("duration_ticks", 192)),
                kinship=getattr(world_server, "kinship", None),
                world_server=world_server,
            )
        if t == "CONTRIBUTE_COMMUNAL_BUILD":
            return self.contribute_to_communal_build(
                agent, world_server, current_tick,
                plot_id=params.get("plot_id"), silver_budget=float(params.get("silver_budget", 12.0)),
            )
        if t == "PROPOSE_LAW" and governance is not None:
            motion = governance.propose_contextual_motion(
                agent, world_server, city_market, current_tick,
                forced_type=params.get("motion_type"), target_entity=params.get("target_entity"),
            )
            if not motion:
                return {"success": False, "reason": "No se pudo formular moción."}
            voters = list(world_server.active_agents.values())
            res = governance.conduct_assembly_vote(motion, voters, world_server, city_market, current_tick)
            return {"success": True, **res}
        return {"success": False, "reason": f"Herramienta de agencia desconocida: '{tool_name}'."}

    def to_dict(self) -> Dict[str, Any]:
        return {
            "loans": [asdict(l) for l in self.loans],
            "bilateral_trades_log": self.bilateral_trades_log[-40:],
            "communal_builds_log": self.communal_builds_log[-40:],
            "_loan_counter": self._loan_counter,
        }

    def load_dict(self, data: Dict[str, Any]):
        if not isinstance(data, dict):
            return
        self.loans = [LoanRecord(**l) for l in data.get("loans", [])]
        self.bilateral_trades_log = list(data.get("bilateral_trades_log", []))
        self.communal_builds_log = list(data.get("communal_builds_log", []))
        self._loan_counter = int(data.get("_loan_counter", 0))
