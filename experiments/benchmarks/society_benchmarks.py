"""Benchmarks científicos #15-#20: Gobernanza/Economía (Fase 6), Parentesco/Secretos (Fase 7) y Salud/Justicia/Comparativa (Fase 8)."""
import math
import statistics
import time
from typing import Dict, List, Any, Optional

from core.decision_gating import FastDecisionGate
from core.world_server import WorldServer
from experiments.logger import ExperimentLogger
from memory.knowledge_ingestion import KnowledgeIngestionEngine
from memory.retrieval import affective_retrieve


class SocietyBenchmarksMixin:
    # 15. FASE 6A: ECONOMÍA TERRITORIAL (CLIMA -> MERCADO), COMERCIO NPC↔NPC,
    #     CONTRATOS, PRÉSTAMOS CON MORA Y OBRAS COMUNALES AUTÓNOMAS
    # =========================================================================
    @staticmethod
    def run_phase6_climate_market_bilateral_trade_and_loans_benchmark() -> Dict[str, Any]:
        """
        Verifica causalmente el acoplamiento economía-territorio-agencia (Fase 6A):
        1. Tormenta en Granja corta el Camino Real del Grano -> caída de stock y subida real del precio de harina.
        2. Atractor dinámico de carestía generado automáticamente; subsidio comunal reduce el precio.
        3. Comercio bilateral NPC↔NPC cobra impuesto hacia Tesorería Comunal y crea relación TRADES_WITH.
        4. Contrato bilateral cumplido genera favor; impago de préstamo genera agravio en MoralLedger y sospecha ToM.
        5. NPC solvente patrocina de forma autónoma un solar edificable del mapa.
        """
        from core.resource_market import CityResourceMarket

        ws = WorldServer(enable_local_llm=False)
        mkt = CityResourceMarket()
        ws.city_market = mkt

        valia = ws.get_or_create_full_agent("Valia")
        bruno = ws.get_or_create_full_agent("Bruno")
        tressa = ws.get_or_create_full_agent("Tressa")
        valia.sheet.inventory.silver_coins = 85.0
        bruno.sheet.inventory.silver_coins = 70.0
        tressa.sheet.inventory.silver_coins = 6.0

        # 1. Shock climático: despejado -> tormenta en granja durante 3 días (288 ticks)
        ws.chronos.biome_weathers["valle"] = "despejado"
        ws.chronos.biome_weathers["granja"] = "despejado"
        harina_price_normal = mkt.get_commodity("harina").current_price
        harina_stock_normal = mkt.get_commodity("harina").total_stock

        ws.chronos.biome_weathers["granja"] = "tormenta"
        disrupted_seen = False
        for t in range(1, 289):
            ws.chronos.tick = t
            step_info = ws.step_market_with_climate_and_politics(mkt, elapsed_ticks=1)
            if "granja" in step_info.get("blocked_biomes", []):
                disrupted_seen = True

        harina_price_storm = mkt.get_commodity("harina").current_price
        harina_stock_storm = mkt.get_commodity("harina").total_stock
        shortage_attractor_spawned = "attr_escasez_climatica" in ws.simulation.narrative_fields.attractors
        climate_shock_ok = disrupted_seen and (harina_stock_storm < harina_stock_normal * 0.65) and (harina_price_storm > harina_price_normal * 1.25)

        # Activar subsidio de harina vía asamblea y medir alivio del precio tras 48 ticks
        sub_res = ws.trigger_civic_assembly(proposer_name="Valia", forced_type="EMERGENCY_SUBSIDY", city_market=mkt)
        ws.chronos.biome_weathers["granja"] = "despejado"
        for t in range(289, 337):
            ws.chronos.tick = t
            ws.step_market_with_climate_and_politics(mkt, elapsed_ticks=1)
        harina_price_after_sub = mkt.get_commodity("harina").current_price
        subsidy_relief_ok = bool(sub_res.get("passed")) and (harina_price_after_sub < harina_price_storm)

        # 2. Comercio bilateral NPC <-> NPC con impuesto a Tesorería Comunal
        treasury_before = ws.governance.treasury_silver
        tx_res = ws.execute_npc_agency_tool(
            "Valia", "TRADE_WITH_NPC",
            {"seller_name": "Bruno", "commodity_id": "harina", "quantity": 1.0},
            city_market=mkt,
        )
        tax_collected_ok = bool(tx_res.get("success") and tx_res.get("tax_paid", 0) > 0 and ws.governance.treasury_silver > treasury_before)
        trades_with_rel = any(
            r.relation_type == "TRADES_WITH" and r.target_entity == "bruno"
            for r in valia.memory.cortex.relations
        )

        # 3. Contrato bilateral cumplido + préstamo con impago -> agravio MoralLedger + sospecha ToM
        c_res = ws.execute_npc_agency_tool(
            "Valia", "PROPOSE_CONTRACT",
            {"counterparty_name": "Bruno", "terms": "Entrega de 6 hogazas calientes", "compensation_silver": 12.0, "duration_ticks": 10},
            city_market=mkt,
        )
        loan_res = ws.execute_npc_agency_tool(
            "Tressa", "REQUEST_LOAN",
            {"lender_name": "Bruno", "amount_silver": 15.0, "duration_ticks": 10},
            city_market=mkt,
        )
        # Tressa gasta casi toda su plata antes del vencimiento -> fuerza impago verificable
        tressa.sheet.inventory.silver_coins = 2.0
        ws.chronos.tick += 12
        c_settled = ws.agency_toolbox.settle_due_contracts(ws.active_agents, mkt, ws.governance, ws.chronos.tick)
        l_settled = ws.agency_toolbox.settle_due_loans(ws.active_agents, ws.governance, ws.chronos.tick)

        contract_ok = bool(c_res.get("success")) and any(e["type"] == "contract_fulfilled" for e in c_settled)
        loan_default_ok = (
            bool(loan_res.get("success"))
            and any(e["type"] == "loan_defaulted" for e in l_settled)
            and bruno.sheet.institutions.moral_ledger.get_net_moral_balance("Tressa") < 0.0
            and bruno.sheet.tom.mental_models.get("tressa") is not None
            and bruno.sheet.tom.mental_models["tressa"].suspicion_level >= 0.35
        )

        # 4. Patrocinio autónomo de solar edificable
        unbuilt_before = next((p for p in ws.buildable_plots.values() if not p.is_constructed), None)
        wood_before = unbuilt_before.current_wood if unbuilt_before else 0
        build_res = ws.execute_npc_agency_tool(
            "Valia", "CONTRIBUTE_COMMUNAL_BUILD",
            {"plot_id": unbuilt_before.id if unbuilt_before else None, "silver_budget": 12.0},
            city_market=mkt,
        )
        communal_build_ok = bool(build_res.get("success") and unbuilt_before and unbuilt_before.current_wood > wood_before)

        passed = (
            climate_shock_ok
            and shortage_attractor_spawned
            and subsidy_relief_ok
            and tax_collected_ok
            and trades_with_rel
            and contract_ok
            and loan_default_ok
            and communal_build_ok
        )
        return {
            "test": "Phase6A_Climate_Market_Bilateral_Trade_Contracts_Loans_Build",
            "harina_price_normal": harina_price_normal,
            "harina_price_under_storm": harina_price_storm,
            "harina_price_after_subsidy": harina_price_after_sub,
            "climate_supply_shock_verified": climate_shock_ok,
            "shortage_attractor_spawned": shortage_attractor_spawned,
            "subsidy_relieved_price": subsidy_relief_ok,
            "bilateral_trade_tax_collected": tax_collected_ok,
            "trades_with_relation_created": trades_with_rel,
            "bilateral_contract_fulfilled": contract_ok,
            "loan_default_recorded_in_moral_ledger": loan_default_ok,
            "communal_build_funded": communal_build_ok,
            "status": "PASS" if passed else "FAIL",
        }

    # =========================================================================
    # 16. FASE 6B: ASAMBLEA EMERGENTE, LEYES BI-TEMPORALES, BOICOT Y SQLITE
    # =========================================================================
    @staticmethod
    def run_phase6_emergent_assembly_laws_boycott_and_sqlite_benchmark() -> Dict[str, Any]:
        """
        Verifica el bucle institucional completo de Gobernanza Emergente (Fase 6B):
        1. Los 205 habitantes tienen facción asignada en las 4 facciones oficiales.
        2. Asamblea vota rebaja fiscal -> modifica tasa real, registra historial bi-temporal as_of
           y crea hecho ley_vigente + atractor narrativo dinámico en la Plaza Mayor.
        3. Un estafador detectado dispara automáticamente moción contextual GUILD_BOYCOTT
           que bloquea el comercio en toda Aethelgard (incluso con comerciantes no estafados).
        4. Todo el estado político, embargos e historial sobreviven a persistencia SQLite.
        """
        import os
        import tempfile
        from core.resource_market import CityResourceMarket

        ws = WorldServer(enable_local_llm=False)
        mkt = CityResourceMarket()
        ws.city_market = mkt

        # 1. Verificar facciones en los 205 NPCs
        pop_factions = len(ws.governance.npc_factions)
        distinct_factions = len(set(ws.governance.npc_factions.values()))
        factions_ok = (pop_factions == len(ws.npcs) == 205) and (distinct_factions == 4)

        # 2. Asamblea fiscal con mayoría de artesanos/eruditos de baja liquidez -> rebaja 8% -> 4%
        for nm in ("Valia", "Bruno", "Tressa", "Marta", "Nessa"):
            ag = ws.get_or_create_full_agent(nm)
            ag.sheet.inventory.silver_coins = 18.0

        ws.chronos.tick = 20
        tax_before = ws.governance.sales_tax_rate
        ws.chronos.tick = 50
        res_tax = ws.trigger_civic_assembly(proposer_name="Valia", forced_type="LOWER_TAXES", city_market=mkt)
        tax_after = ws.governance.sales_tax_rate
        as_of_before = ws.governance.query_policy_as_of("sales_tax_rate", 20)
        as_of_after = ws.governance.query_policy_as_of("sales_tax_rate", 50)
        valia = ws.get_or_create_full_agent("Valia")
        law_fact_stored = any(
            f.predicate == "ley_vigente:lower_taxes"
            for f in valia.memory.cortex.bi_temporal.query_current_facts()
        )
        dynamic_law_attractor = any(aid.startswith("attr_law_") for aid in ws.simulation.narrative_fields.attractors)
        tax_law_ok = (
            bool(res_tax.get("passed"))
            and tax_after < tax_before
            and as_of_before == tax_before
            and as_of_after == tax_after
            and law_fact_stored
            and dynamic_law_attractor
        )

        # 3. Detección de estafador -> moción contextual automática GUILD_BOYCOTT -> bloqueo global
        ws.chronos.tick = 90
        ws.record_reputation_deed(
            npc_name="Valia", player_name="EstafadorGremial", deed_type="scam_fraud",
            description="Intentó pagar con monedas falsas de plomo en la posada",
        )
        ws.chronos.tick = 100
        res_boycott = ws.trigger_civic_assembly(proposer_name="Valia", forced_type=None, city_market=mkt)
        boycott_auto_detected = res_boycott.get("motion", {}).get("motion_type") == "GUILD_BOYCOTT"
        boycott_passed = bool(res_boycott.get("passed")) and ws.governance.is_boycotted("EstafadorGremial")

        # Kaelen NO fue estafado directamente, pero acata el embargo gremial oficial
        tx_kaelen = ws.execute_player_trade("Kaelen", "EstafadorGremial", "herramientas_hierro", 1.0, city_market=mkt)
        boycott_enforced = (not tx_kaelen.get("success")) and bool(tx_kaelen.get("blocked_by_boycott"))

        # 4. Persistencia SQLite completa y recarga en instancia limpia
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, "phase6_governance.db")
            ws.save_state(db_path=db_path, city_market=mkt)

            ws2 = WorldServer(enable_local_llm=False)
            mkt2 = CityResourceMarket()
            load_r = ws2.load_state(db_path=db_path, city_market=mkt2)
            persisted_ok = (
                bool(load_r.get("success"))
                and ws2.governance.sales_tax_rate == tax_after
                and ws2.governance.query_policy_as_of("sales_tax_rate", 20) == tax_before
                and ws2.governance.is_boycotted("EstafadorGremial")
                and len(ws2.governance.motions_history) >= 2
            )

        passed = factions_ok and tax_law_ok and boycott_auto_detected and boycott_passed and boycott_enforced and persisted_ok
        return {
            "test": "Phase6B_Emergent_Assembly_BiTemporal_Laws_Boycott_SQLite",
            "population_assigned_factions": pop_factions,
            "distinct_factions": distinct_factions,
            "tax_before_pct": int(round(tax_before * 100)),
            "tax_after_pct": int(round(tax_after * 100)),
            "bitemporal_policy_as_of_verified": (as_of_before == tax_before and as_of_after == tax_after),
            "law_fact_and_attractor_created": (law_fact_stored and dynamic_law_attractor),
            "boycott_auto_proposed_and_passed": (boycott_auto_detected and boycott_passed),
            "boycott_enforced_on_trade": boycott_enforced,
            "persisted_in_sqlite": persisted_ok,
            "status": "PASS" if passed else "FAIL",
        }

    # =========================================================================
    # 17. FASE 7A: GENEALOGÍA 3 GENERACIONES, MATRIMONIO, NACIMIENTO DINÁMICO,
    #     CRECIMIENTO, MENTORÍA REAL Y PERSISTENCIA SQLITE
    # =========================================================================
    @staticmethod
    def run_phase7_kinship_marriage_birth_mentorship_and_sqlite_benchmark() -> Dict[str, Any]:
        """
        Verifica el motor familiar y demográfico completo (Fase 7A):
        1. Inferencia matemática de parentesco en 3 generaciones (padres, hijos, hermanos, abuelos, nietos, tíos, sobrinos, primos).
        2. Bloqueo automático anti-consanguinidad en matrimonio entre hermanos.
        3. Matrimonio real + cohabitación + concepción + nacimiento de un nuevo NPC dinámico (205 -> 206)
           y transición de etapa vital (infante -> niño -> aprendiz).
        4. Mentoría real con transferencia de ExecutableSkill clonada.
        5. Persistencia íntegra del hijo nacido y árbol genealógico en SQLite.
        """
        import os
        import tempfile
        from core.resource_market import CityResourceMarket

        ws = WorldServer(enable_local_llm=False)
        mkt = CityResourceMarket()
        ws.city_market = mkt

        # 1. Inferencia base en Familia Thorne (3 generaciones desde Tick 0)
        r_sp = ws.kinship.get_relationship("Ronald", "Remedios", ws.npcs)["code"] == "spouse"
        r_pa = ws.kinship.get_relationship("Ronald", "Jarek", ws.npcs)["code"] == "parent"
        r_sib = ws.kinship.get_relationship("Jarek", "Nalia", ws.npcs)["code"] == "sibling"
        r_gp = ws.kinship.get_relationship("Ronald", "Aurelia", ws.npcs)["code"] == "grandparent"
        r_gc = ws.kinship.get_relationship("Aurelia", "Ronald", ws.npcs)["code"] == "grandchild"
        r_ua = ws.kinship.get_relationship("Nalia", "Aurelia", ws.npcs)["code"] == "uncle_aunt"
        r_nn = ws.kinship.get_relationship("Aurelia", "Nalia", ws.npcs)["code"] == "nephew_niece"

        # 2. Bloqueo anti-consanguinidad (hermanos Jarek y Nalia no pueden casarse)
        incest_res = ws.trigger_marriage("Jarek", "Nalia")
        consanguinity_blocked = (not incest_res.get("success")) and ("consanguinidad" in incest_res.get("reason", "").lower())

        # 3. Matrimonio válido (Nalia Thorne 31F + Gervasio Miller 23M) -> concepción -> parto dinámico -> prima real de Aurelia
        ws.get_or_create_full_agent("Nalia")
        ws.get_or_create_full_agent("Gervasio")
        ws.chronos.tick = 10
        mar_res = ws.trigger_marriage("Nalia", "Gervasio")
        marriage_ok = bool(mar_res.get("success")) and ws.kinship.spouses.get("Nalia") == "Gervasio"

        conc_res = ws.trigger_conception("Nalia", "Gervasio")
        due_tick = conc_res["pregnancy"]["due_tick"]
        ws.chronos.tick = due_tick + 1
        birth_evs = ws.kinship.tick_demography(ws, ws.chronos.tick)
        born_child = next((e["child_name"] for e in birth_evs if e["type"] == "birth"), None)
        birth_ok = (born_child is not None) and (born_child in ws.npcs) and (len(ws.npcs) == 206)

        # Verificar parentesco derivado del recién nacido: primo de Aurelia, nieto de Ronald, sobrino de Jarek y Hal
        cousin_ok = bool(born_child) and ws.kinship.get_relationship(born_child, "Aurelia", ws.npcs)["code"] == "cousin"
        grandchild_ok = bool(born_child) and ws.kinship.get_relationship("Ronald", born_child, ws.npcs)["code"] == "grandparent"
        kinship_complete = all([r_sp, r_pa, r_sib, r_gp, r_gc, r_ua, r_nn, cousin_ok, grandchild_ok])

        # Crecimiento en modo lab (avanzar 2 estaciones = 2 * 91 * 96 ticks -> aprendiz)
        ws.chronos.tick = due_tick + 1 + (2 * 91 * 96)
        ws.kinship.tick_demography(ws, ws.chronos.tick)
        child_stage = ws.npcs[born_child]["life_stage"] if born_child else ""
        growth_ok = child_stage == "aprendiz"

        # 4. Mentoría real: Bruno aprende receta y la transfiere a su hijo/aprendiz Hal
        ws.ingest_treatise_and_update_offer(
            npc_name="Bruno",
            book_title="Manual de Bollería de Centeno",
            author="Gremio del Valle",
            raw_text="Receta: Trenza Dorada de Miel.\nIngredientes: harina, miel, mantequilla.\nPreparación: Amasar, trenzar y hornear.",
            category="cocina",
            city_market=mkt,
        )
        ment_res = ws.trigger_mentorship("Bruno", "Hal")
        hal_ag = ws.get_or_create_full_agent("Hal")
        mentorship_ok = bool(ment_res.get("transferred_skill")) and any(
            sk.source_origin == "Mentoría de Bruno" for sk in hal_ag.memory.cortex.skill_library.skills.values()
        )

        # 5. Persistencia SQLite completa (hijo nacido + árbol + matrimonio + mentoría)
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, "phase7_kinship.db")
            ws.save_state(db_path=db_path, city_market=mkt)
            ws2 = WorldServer(enable_local_llm=False)
            mkt2 = CityResourceMarket()
            load_r = ws2.load_state(db_path=db_path, city_market=mkt2)
            persisted_ok = (
                bool(load_r.get("success"))
                and len(ws2.npcs) == 206
                and (born_child in ws2.npcs)
                and ws2.npcs[born_child]["life_stage"] == "aprendiz"
                and ws2.kinship.spouses.get("Nalia") == "Gervasio"
                and ws2.kinship.get_relationship(born_child, "Aurelia", ws2.npcs)["code"] == "cousin"
                and len(ws2.social_bonds.mentorships) >= 1
            )

        passed = kinship_complete and consanguinity_blocked and marriage_ok and birth_ok and growth_ok and mentorship_ok and persisted_ok
        return {
            "test": "Phase7A_Kinship_Marriage_Birth_Growth_Mentorship_SQLite",
            "kinship_inference_complete": kinship_complete,
            "consanguinity_blocked": consanguinity_blocked,
            "marriage_recorded": marriage_ok,
            "born_child_name": born_child,
            "population_after_birth": len(ws.npcs),
            "child_life_stage_after_growth": child_stage,
            "mentorship_transferred_skill": mentorship_ok,
            "persisted_in_sqlite": persisted_ok,
            "status": "PASS" if passed else "FAIL",
        }

    # =========================================================================
    # 18. FASE 7B: RELACIÓN EXTRAMATRIMONIAL (FALSA CREENCIA ToM), TESTIGO,
    #     FILTRACIÓN -> DIVORCIO BI-TEMPORAL, NEPOTISMO POLÍTICO Y HERENCIA
    # =========================================================================
    @staticmethod
    def run_phase7_extramarital_tom_false_belief_exposure_and_nepotism_benchmark() -> Dict[str, Any]:
        """
        Verifica el bucle epistémico y político-social de Fase 7B:
        1. Relación extramatrimonial oculta instala falsa creencia de 2º orden (ToM) en el cónyuge engañado.
        2. Testigo involuntario en sala detecta el encuentro -> filtración selectiva al cónyuge afectado ->
           ruptura ToM, choque PAD, agravio MoralLedger y divorcio bi-temporal (`as_of` conserva historial).
        3. Sesgo familiar vs. rivalidad en votaciones de `GovernanceEngine` (hermano apoya vs. ex-esposa penaliza).
        4. Mortalidad natural opcional (>80a) con luto y herencia real de plata hacia familia directa.
        """
        from core.resource_market import CityResourceMarket

        ws = WorldServer(enable_local_llm=False)
        mkt = CityResourceMarket()
        ws.city_market = mkt

        nalia = ws.get_or_create_full_agent("Nalia")
        gervasio = ws.get_or_create_full_agent("Gervasio")
        valia = ws.get_or_create_full_agent("Valia")
        bruno = ws.get_or_create_full_agent("Bruno")
        hal = ws.get_or_create_full_agent("Hal")

        # 1. Boda en T-10 y relación extramatrimonial secreta en T-25
        ws.chronos.tick = 10
        ws.trigger_marriage("Nalia", "Gervasio")

        ws.chronos.tick = 25
        aff_res = ws.trigger_extramarital_affair("Gervasio", "Valia")
        sec_id = aff_res["secret"]["secret_id"]
        sec_obj = ws.secrets_drama.secrets[sec_id]

        fb_before = nalia.sheet.tom.evaluate_false_belief(
            target_name="Gervasio",
            fact_key="fidelidad_conyugal:gervasio",
            actual_current_value="infiel con Valia",
        )
        false_belief_ok = (
            bool(aff_res.get("success"))
            and sec_obj.status == "hidden"
            and ("Nalia" not in sec_obj.knowers)
            and bool(fb_before.get("has_false_belief"))
        )

        # 2. Testigo presencial en la taberna (T-40) + chisme selectivo hacia Nalia (T-50)
        ws.chronos.tick = 40
        w_evs = ws.secrets_drama.check_secret_witnessing(
            "taberna_el_roble", ["Gervasio", "Valia", "Bruno"], ws, ws.kinship, ws.social_bonds, 40
        )
        witness_ok = any(e["type"] == "secret_witnessed" and e["witness"] == "Bruno" for e in w_evs) and ("Bruno" in sec_obj.knowers)

        ws.chronos.tick = 50
        leak_res = ws.secrets_drama.attempt_gossip_leak("Bruno", "Nalia", ws, ws.kinship, ws.social_bonds, 50)
        exposed_ok = (
            bool(leak_res and leak_res.get("success"))
            and sec_obj.status == "exposed"
            and ("Nalia" in sec_obj.knowers)
            and nalia.sheet.tom.mental_models["gervasio"].suspicion_level >= 0.90
            and ("Nalia" not in ws.kinship.spouses)
            and ("Gervasio" in ws.kinship.ex_spouses.get("Nalia", []))
        )

        # 3. Verificación bi-temporal `as_of`: en T-15 estaba casada; en T-50 está divorciada
        facts_t15 = nalia.memory.cortex.bi_temporal.query_as_of(15)
        facts_now = nalia.memory.cortex.bi_temporal.query_current_facts()
        was_married_t15 = any(f.predicate == "estado_civil" and "casado con Gervasio" in f.object_value for f in facts_t15)
        is_divorced_now = any(f.predicate == "estado_civil" and "divorciado de Gervasio" in f.object_value for f in facts_now)
        bitemporal_divorce_ok = was_married_t15 and is_divorced_now

        # 4. Sesgo político-social: Hal (hermano de Gervasio) vs. Nalia (ex-esposa engañada) votando moción de Gervasio
        motion = ws.governance.propose_contextual_motion(gervasio, ws, mkt, 60, forced_type="LOWER_TAXES")
        hal.sheet.inventory.silver_coins = 45.0
        nalia.sheet.inventory.silver_coins = 45.0
        vote_hal = ws.governance.evaluate_voter_decision(hal, motion, mkt, world_server=ws)
        vote_nalia = ws.governance.evaluate_voter_decision(nalia, motion, mkt, world_server=ws)
        political_bias_ok = (vote_hal.score > vote_nalia.score + 0.50) and (vote_hal.vote == "YES") and (vote_nalia.vote == "NO")

        # 5. Mortalidad natural opcional y herencia de plata (Ronald -> Remedios, Jarek, Nalia, Braulio)
        ws.configure_demography(mortality_enabled=True)
        ronald = ws.get_or_create_full_agent("Ronald")
        remedios = ws.get_or_create_full_agent("Remedios")
        ronald.sheet.inventory.silver_coins = 120.0
        rem_before = remedios.sheet.inventory.silver_coins
        pass_ev = ws.kinship._process_natural_passing("Ronald", ws, tick=90)
        inheritance_ok = (
            pass_ev is not None
            and ("Ronald" in ws.kinship.deceased_npcs)
            and ("Ronald" not in ws.npcs)
            and (remedios.sheet.inventory.silver_coins > rem_before + 20.0)
        )

        passed = false_belief_ok and witness_ok and exposed_ok and bitemporal_divorce_ok and political_bias_ok and inheritance_ok
        return {
            "test": "Phase7B_Extramarital_ToM_FalseBelief_Divorce_Nepotism_Inheritance",
            "false_belief_before_exposure": false_belief_ok,
            "witness_detected_affair": witness_ok,
            "gossip_exposed_and_divorced": exposed_ok,
            "bitemporal_divorce_verified": bitemporal_divorce_ok,
            "brother_vote_score": vote_hal.score,
            "betrayed_ex_vote_score": vote_nalia.score,
            "political_social_bias_verified": political_bias_ok,
            "optional_inheritance_verified": inheritance_ok,
            "status": "PASS" if passed else "FAIL",
        }

    # =========================================================================
    # 19. FASE 8A: SALUD/BOTICARIA, GUARDIA COMARCAL/JUSTICIA Y SQLITE
    # =========================================================================
    @staticmethod
    def run_phase8_health_healer_and_justice_guard_loop_benchmark() -> Dict[str, Any]:
        """
        Verifica el bucle causal completo de Curanderas/Boticarias y Guardia Comarcal (Fase 8A):
        1. Brote de fiebre estacional -> drenaje energético + hecho bi-temporal `estado_salud: enfermo`.
        2. Boticaria (`Elena`) cura al paciente (`Valia`) -> recuperación, favor en MoralLedger,
           actualización bi-temporal (`sano`) y mejora de afinidad en SocialBondsEngine.
        3. Denuncia de fraude/hurto -> Guardia (`Belisario`) investiga, cobra multa real hacia
           `governance.treasury_silver`, impone detención temporal si es insolvente y registra `antecedente_penal`.
        4. Todo el historial de curaciones, multas e incidentes sobrevive a SQLite.
        """
        import os
        import tempfile
        from core.resource_market import CityResourceMarket

        ws = WorldServer(enable_local_llm=False)
        mkt = CityResourceMarket()
        ws.city_market = mkt

        valia = ws.get_or_create_full_agent("Valia")
        elena = ws.get_or_create_full_agent("Elena")
        belisario = ws.get_or_create_full_agent("Belisario")
        hal = ws.get_or_create_full_agent("Hal")
        valia.sheet.inventory.silver_coins = 40.0
        hal.sheet.inventory.silver_coins = 5.0  # Insolvente -> forzará detención temporal tras multa parcial

        # 1. Enfermedad + Curación por boticaria Elena
        ws.chronos.tick = 15
        inf_r = ws.trigger_health_ailment("Valia", "fiebre_estacional", cause="ventisca invernal")
        was_sick = bool(inf_r.get("success")) and ws.health_justice.is_sick("Valia")

        ws.chronos.tick = 25
        tr_r = ws.trigger_healer_treatment("Elena", "Valia")
        cured_ok = (
            bool(tr_r.get("success"))
            and (not ws.health_justice.is_sick("Valia"))
            and any(f.predicate == "estado_salud" and "sano" in f.object_value for f in valia.memory.cortex.bi_temporal.query_current_facts())
            and valia.sheet.institutions.moral_ledger.get_net_moral_balance("Elena") > 0.0
        )

        # 2. Denuncia + Guardia Belisario cobra multa a Tesorería + detención temporal por insolvencia
        ws.chronos.tick = 35
        treasury_before = ws.governance.treasury_silver
        inc_r = ws.report_crime_incident("Hal", "Valia", "hurto_desesperado", "taberna_el_roble", "Sustracción de hogazas por escasez")
        inc_id = inc_r["incident"]["incident_id"]
        enf_r = ws.enforce_justice_incident("Belisario", inc_id)

        guard_ok = (
            bool(enf_r.get("success"))
            and enf_r["fine_collected"] > 0.0
            and ws.governance.treasury_silver > treasury_before
            and ws.health_justice.is_detained("Hal", current_tick=40)
        )
        record_ok = any(
            f.predicate == "antecedente_penal"
            for f in belisario.memory.cortex.bi_temporal.query_current_facts()
        )

        # 3. Persistencia SQLite completa
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, "phase8_hj.db")
            ws.save_state(db_path=db_path, city_market=mkt)
            ws2 = WorldServer(enable_local_llm=False)
            mkt2 = CityResourceMarket()
            lr = ws2.load_state(db_path=db_path, city_market=mkt2)
            persisted_ok = (
                bool(lr.get("success"))
                and len(ws2.health_justice.treatments_log) >= 1
                and ws2.health_justice.total_fines_collected > 0.0
                and ws2.health_justice.is_detained("Hal", current_tick=40)
            )

        passed = was_sick and cured_ok and guard_ok and record_ok and persisted_ok
        return {
            "test": "Phase8A_Health_Healer_And_Justice_Guard_SQLite",
            "patient_infected": was_sick,
            "healer_cured_patient": cured_ok,
            "guard_fined_to_treasury": guard_ok,
            "fine_collected": enf_r.get("fine_collected", 0.0),
            "criminal_record_bitemporal": record_ok,
            "persisted_in_sqlite": persisted_ok,
            "status": "PASS" if passed else "FAIL",
        }

    # =========================================================================
    # 20. FASE 8B: COMPARATIVA CIENTÍFICA CÓRTEX DESACOPLADO v40 vs.
    #     BASELINE FULL-HISTORY PROMPT STUFFING (4K / 8K)
    # =========================================================================
    @staticmethod
    def run_phase8_decoupled_vs_full_history_baseline_benchmark(horizons_days: tuple = (1, 7, 14)) -> Dict[str, Any]:
        """
        Contrasta sobre exactamente la misma historia longitudinal de Aethelgard:
        - `DecoupledCortex_v40` (Gate 0-tokens + Core Memory + RRF 5-canales + Bi-Temporal `as_of`)
        - `FullHistoryStuffing_Baseline` (volcado bruto en prompt con truncamiento FIFO 4K/8K)
        Verifica ahorro real de tokens (>80%), exactitud >= 90% y superioridad clara frente al baseline.
        """
        from experiments.comparative_llm_eval import ComparativeArchitectureEvaluator

        rep = ComparativeArchitectureEvaluator.run_multi_horizon_comparison(
            horizons_days=horizons_days,
            baseline_window_tokens=4096,
            try_live_llm=False,
        )
        fin = rep["summary_final_horizon"]
        return {
            "test": "Phase8B_DecoupledCortex_v40_vs_FullHistory_Baseline",
            "final_horizon_day": fin["day"],
            "decoupled_passed": fin["decoupled_v40"]["passed"],
            "decoupled_accuracy": fin["decoupled_v40"]["accuracy"],
            "decoupled_avg_tokens": fin["decoupled_v40"]["avg_prompt_tokens"],
            "decoupled_latency_p95_ms": fin["decoupled_v40"]["latency_p95_ms"],
            "baseline_4k_passed": fin["full_history_4k"]["passed"],
            "baseline_4k_accuracy": fin["full_history_4k"]["accuracy"],
            "baseline_uncapped_tokens": fin["full_history_4k"]["uncapped_history_tokens"],
            "baseline_4k_truncated_entries": fin["full_history_4k"]["truncated_entries"],
            "token_savings_pct": fin["token_savings_vs_uncapped_pct"],
            "status": rep["status"],
        }

