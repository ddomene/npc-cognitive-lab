"""Benchmarks científicos #7-#14: Mundo Vivo (Fases 3-5), D2A, ExpeL, Diálogo Emergente, Ablación y Estabilidad Longitudinal."""
import math
import statistics
import time
from typing import Dict, List, Any, Optional

from core.decision_gating import FastDecisionGate
from core.world_server import WorldServer
from experiments.logger import ExperimentLogger
from memory.knowledge_ingestion import KnowledgeIngestionEngine
from memory.retrieval import affective_retrieve


class AutonomyBenchmarksMixin:
    # ------------------------------------------------------------------
    # 7. FASE 3: GRATITUD LONGITUDINAL A SEMANAS VISTA (SUEÑO + PODA + SQLITE)
    # ------------------------------------------------------------------
    @staticmethod
    def run_gratitude_longitudinal_weeks_benchmark() -> Dict[str, Any]:
        """
        Prueba causal longitudinal (2 semanas simuladas = 1.344 ticks + 14 ciclos de sueño + recarga SQLite):
        El jugador ayuda a Bruno en T-10, pasan 14 días con 28 sucesos triviales de ruido y 14 ciclos
        de poda sináptica Dreaming, se guarda y restaura desde SQLite en un WorldServer nuevo:
        el recuerdo de ayuda debe sobrevivir y aplicar -20% de descuento en < 1 ms (0 tokens).
        """
        import tempfile, pathlib
        from core.resource_market import CityResourceMarket

        ws = WorldServer(enable_local_llm=False)
        market = CityResourceMarket()
        bruno = ws.get_or_create_full_agent("Bruno")
        ws.chronos.tick = 10

        # 1. El jugador ayuda a Bruno en T-10
        deed = ws.record_reputation_deed(
            npc_name="Bruno",
            player_name="Aventurero",
            deed_type="help_aid",
            description="Pagó la deuda aduanera de harina para salvar la tahona",
            silver_amount=40.0,
        )

        # 2. Simular 14 días (1.344 ticks) con ruido diario + 14 ciclos circadianos de sueño y poda
        total_pruned = 0
        for day in range(1, 15):
            day_tick = 10 + day * 96
            ws.chronos.tick = day_tick
            # Inyectar ruido cotidiano de baja saliencia
            bruno.memory.cortex.record_event(
                event_text=f"Día {day}: barrió migas del mostrador y revisó el pestillo de la ventana.",
                tick=day_tick - 12, importance=0.18, valence=0.0,
            )
            bruno.memory.cortex.record_event(
                event_text=f"Día {day}: pasó una carreta vacía por la plaza rumbo a los campos.",
                tick=day_tick - 6, importance=0.20, valence=0.0,
            )
            sl = bruno.sleep_cycle(current_tick=day_tick)
            total_pruned += sl.get("pruned_count", 0)

        # 3. Persistencia SQLite y recarga en un WorldServer completamente limpio
        with tempfile.TemporaryDirectory() as td:
            db_path = str(pathlib.Path(td) / "weeks_gratitude.db")
            ws.save_state(db_path=db_path, city_market=market)

            ws_reloaded = WorldServer(enable_local_llm=False)
            mkt_reloaded = CityResourceMarket()
            load_res = ws_reloaded.load_state(db_path=db_path, city_market=mkt_reloaded)

        # 4. Dos semanas después, tras recargar de disco: consulta RRF + compra comercial
        search = ws_reloaded.search_npc_memory("Bruno", "ayuda deuda aduanera harina tahona", top_k=3)
        recalled_top3 = any("ayud" in r["content"].lower() or "gratitud" in r["content"].lower() for r in search.get("results", []))

        rep_after = ws_reloaded.get_reputation_status("Bruno", player_name="Aventurero", city_market=mkt_reloaded)
        pol = rep_after["policy"]
        trade = ws_reloaded.execute_player_trade("Bruno", "Aventurero", "harina", quantity=1.0, city_market=mkt_reloaded)
        discount_applied = bool(
            trade.get("success")
            and trade["transaction"]["price_multiplier"] == 0.80
            and trade["transaction"]["unit_price"] < trade["transaction"]["base_unit_price"]
        )

        passed = (
            bool(deed.get("success"))
            and bool(load_res.get("success"))
            and total_pruned >= 20
            and recalled_top3
            and pol["tier"] == "TRUSTED_BENEFACTOR"
            and discount_applied
        )
        return {
            "test": "LivingWorld_Gratitude_2Weeks_Persistence",
            "ticks_elapsed": ws_reloaded.chronos.tick - 10,
            "sleep_cycles_executed": 14,
            "noise_memories_pruned": total_pruned,
            "gratitude_recalled_top3_after_sqlite": recalled_top3,
            "trust_score_after_2weeks": pol["trust_score"],
            "policy_tier": pol["tier"],
            "discount_applied": discount_applied,
            "status": "PASS" if passed else "FAIL",
        }

    # ------------------------------------------------------------------
    # 8. FASE 3: ESTAFA -> BLOQUEO + DIFUSIÓN GREMIAL DE DESCONFIANZA
    # ------------------------------------------------------------------
    @staticmethod
    def run_fraud_distrust_and_guild_rumor_benchmark() -> Dict[str, Any]:
        """
        Prueba causal de estafa y reputación emergente en red de mercaderes:
        1. El jugador estafa a Valia -> bloqueo comercial inmediato (0 tokens, BLACKLISTED_FRAUDSTER).
        2. Valia coincide con Bruno en taberna -> SocialKnowledgeDiffusionEngine propaga alerta_estafa.
        3. El jugador acude a Bruno (a quien nunca estafó) -> Bruno ya desconfía (+30% caución).
        """
        from core.resource_market import CityResourceMarket
        from memory.social_diffusion import SocialKnowledgeDiffusionEngine

        ws = WorldServer(enable_local_llm=False)
        market = CityResourceMarket()
        valia = ws.get_or_create_full_agent("Valia")
        bruno = ws.get_or_create_full_agent("Bruno")

        # 1. Estafa directa a Valia
        ws.record_reputation_deed(
            npc_name="Valia",
            player_name="Aventurero",
            deed_type="scam_fraud",
            description="Intentó pagar barricas con monedas de plomo bañadas en plata",
            silver_amount=25.0,
        )
        trade_valia = ws.execute_player_trade("Valia", "Aventurero", "cebada_malta", 1.0, city_market=market)
        valia_blocked = bool(trade_valia.get("blocked_by_distrust"))

        # 2. Difusión social gremial Valia -> Bruno en la taberna
        diff_evs = SocialKnowledgeDiffusionEngine.diffuse_knowledge_in_location(
            location_id="taberna_el_roble",
            present_agents=[valia, bruno],
            current_tick=ws.chronos.tick + 2,
            diffusion_probability=1.0,
        )
        rumor_sent = any(e.knowledge_type == "REPUTATION_ALERT" and e.receiver_npc == "Bruno" for e in diff_evs)

        # 3. Evaluación sobre Bruno (sin haberle estafado directamente)
        rep_bruno = ws.get_reputation_status("Bruno", player_name="Aventurero", city_market=market)
        b_pol = rep_bruno["policy"]
        trade_bruno = ws.execute_player_trade("Bruno", "Aventurero", "harina", 1.0, city_market=market)
        surcharge_applied = bool(
            trade_bruno.get("success")
            and trade_bruno["transaction"]["price_multiplier"] == 1.30
            and trade_bruno["transaction"]["unit_price"] > trade_bruno["transaction"]["base_unit_price"]
        )

        passed = valia_blocked and rumor_sent and b_pol["tier"] == "SUSPICIOUS" and surcharge_applied
        return {
            "test": "LivingWorld_Fraud_Distrust_And_Guild_Rumor",
            "victim_trade_blocked_0tokens": valia_blocked,
            "guild_rumor_propagated": rumor_sent,
            "peer_merchant_tier": b_pol["tier"],
            "peer_merchant_trust": b_pol["trust_score"],
            "peer_merchant_suspicion_tom": b_pol["suspicion_level"],
            "peer_surcharge_applied": surcharge_applied,
            "status": "PASS" if passed else "FAIL",
        }

    # ------------------------------------------------------------------
    # 9. FASE 3: LECTURA DE TRATADO TÉCNICO -> CAMBIO ORGÁNICO DE OFERTA COMERCIAL
    # ------------------------------------------------------------------
    @staticmethod
    def run_treatise_to_market_offer_benchmark() -> Dict[str, Any]:
        """
        Prueba causal de aprendizaje documental -> catálogo de mercado vivo:
        1. Tressa lee un tratado técnico culinario.
        2. Compila ExecutableSkill Y añade orgánicamente el nuevo producto a CityResourceMarket.
        3. FastDecisionGate anuncia la nueva especialidad al preguntarle "¿qué vendes hoy?" (0 tokens).
        4. El jugador compra el producto recién creado, reduciendo stock y acreditando plata al artesano.
        5. El producto artesanal dinámico sobrevive a guardar y recargar en SQLite.
        """
        import tempfile, pathlib
        from core.resource_market import CityResourceMarket

        ws = WorldServer(enable_local_llm=False)
        market = CityResourceMarket()
        tressa = ws.get_or_create_full_agent("Tressa")
        silver_before = tressa.sheet.inventory.silver_coins

        treatise_text = (
            "Receta: Estofado Especiado de Ciervo del Bosque.\n"
            "Ingredientes: carne de ciervo, bayas de enebro, cebollas y vino de Sylvia.\n"
            "Preparación: Sellar la carne en caldero de hierro, añadir bayas y vino, y cocer a fuego lento."
        )
        ing = ws.ingest_treatise_and_update_offer(
            npc_name="Tressa",
            book_title="Tratado Gastronómico de las Tierras Altas",
            author="Maestro Gaston",
            raw_text=treatise_text,
            category="cocina",
            city_market=market,
        )
        added = ing.get("market_products_added", [])
        product_added = len(added) >= 1
        new_comm_id = added[0]["id"] if product_added else ""

        # FastDecisionGate debe reflejar la nueva especialidad a 0 tokens
        gate = FastDecisionGate.evaluate_request(
            npc_profile={**ws.npcs["Tressa"], "cortex": tressa.memory.cortex},
            user_message="¿Qué vendes y qué especialidades ofreces hoy?",
            location_context={"id": "taberna_el_roble", "name": "Taberna El Roble", "tick": 5, "player_name": "Aventurero"},
            cortex=tressa.memory.cortex,
            agent_obj=tressa,
        )
        advertised_in_gate = (
            gate.verdict == "QUERY_COMMERCIAL_OFFER"
            and gate.tokens_used == 0
            and ("ciervo" in (gate.direct_speech or "").lower() or "estofado" in (gate.direct_speech or "").lower())
        )

        # Compra real del producto recién nacido en el mercado
        trade = ws.execute_player_trade("Tressa", "Aventurero", new_comm_id, quantity=1.0, city_market=market) if product_added else {"success": False}
        stock_decreased = bool(trade.get("success") and trade["transaction"]["remaining_stock"] == 3.0)
        silver_credited = tressa.sheet.inventory.silver_coins > silver_before

        # Sobrevive a SQLite save + reload
        persisted_product = False
        with tempfile.TemporaryDirectory() as td:
            db_path = str(pathlib.Path(td) / "treatise_market.db")
            ws.save_state(db_path=db_path, city_market=market)
            ws2 = WorldServer(enable_local_llm=False)
            mkt2 = CityResourceMarket()
            ws2.load_state(db_path=db_path, city_market=mkt2)
            comm2 = mkt2.get_commodity(new_comm_id) if new_comm_id else None
            persisted_product = bool(comm2 and comm2.producer_npc == "Tressa" and comm2.total_stock == 3.0)

        passed = product_added and advertised_in_gate and stock_decreased and silver_credited and persisted_product
        return {
            "test": "LivingWorld_Treatise_To_Organic_Market_Offer",
            "new_commodity_id": new_comm_id,
            "market_products_added": len(added),
            "advertised_via_0token_gate": advertised_in_gate,
            "purchase_executed_and_credited": stock_decreased and silver_credited,
            "persisted_in_sqlite": persisted_product,
            "status": "PASS" if passed else "FAIL",
        }

    # ------------------------------------------------------------------
    # 10. FASE 4: D2A HOBBY / ASPIRACIÓN, EVITACIÓN FÓBICA Y DIARIO A-MEM
    # ------------------------------------------------------------------
    @staticmethod
    def run_phase4_d2a_hobby_aspiration_diary_benchmark() -> Dict[str, Any]:
        """
        Evalúa la autonomía intrínseca D2A + Humanoid Agents + A-MEM:
        1. Elevada recreation_need -> elige PURSUE_HOBBY y la ejecuta dejando rastro en diario.
        2. Elevada self_actualization -> elige PURSUE_ASPIRATION hacia sus sueños/anhelos reales.
        3. Destino con disparadores fóbicos (fuego/volcán) -> penalización causal real > 0.25.
        4. Diario episódico 24h y enlaces retrospectivos A-MEM operativos.
        """
        from core.autonomy_engine import UtilityGOAPPlanner

        ws = WorldServer(enable_local_llm=False)
        ws.chronos.tick = 18 * 4  # 18:00
        ws.chronos.biome_weathers = {b: "despejado" for b in ws.chronos.biome_weathers}

        valia = ws.get_or_create_full_agent("Valia")
        valia.drives.energy = 0.85
        valia.drives.social_need = 0.88
        valia.drives.sustenance = 0.88
        valia.drives.epistemic_hunger = 0.10
        valia.drives.self_actualization = 0.15
        valia.drives.recreation_need = 0.96

        valid_locs = set(ws.locations.keys())
        dec_hobby = UtilityGOAPPlanner.choose_action(
            npc_dict=ws.npcs["Valia"],
            hour=18,
            biome_weather_id="despejado",
            leisure_spot_id="taberna_el_roble",
            refuge_spot_id="taberna_el_roble",
            valid_location_ids=valid_locs,
            agent_obj=valia,
        )
        hobby_selected = dec_hobby.selected_goal == "PURSUE_HOBBY"

        # Avanzar 2 ticks para ejecutar la afición y escribir en el diario episódico
        ws.advance_simulation(2)

        # Ahora elevar autorrealización para perseguir sueños/esperanzas personales
        valia.drives.energy = 0.85
        valia.drives.social_need = 0.88
        valia.drives.sustenance = 0.88
        valia.drives.recreation_need = 0.12
        valia.drives.epistemic_hunger = 0.10
        valia.drives.self_actualization = 0.98
        valia.autonomy_unlocked = True

        dec_asp = UtilityGOAPPlanner.choose_action(
            npc_dict=ws.npcs["Valia"],
            hour=15,
            biome_weather_id="despejado",
            leisure_spot_id="taberna_el_roble",
            refuge_spot_id="taberna_el_roble",
            valid_location_ids=valid_locs,
            agent_obj=valia,
        )
        asp_selected = dec_asp.selected_goal == "PURSUE_ASPIRATION"

        # Evitación fóbica real ante fuego/volcán (Valia tiene fobia a catástrofes y fuego)
        phobia_pen, phobia_reason = UtilityGOAPPlanner.compute_phobia_penalty(
            valia, "gran_fundicion_volcan", "despejado"
        )
        phobia_ok = phobia_pen >= 0.25 and bool(phobia_reason)

        # Verificar diario episódico y enlace retrospectivo A-MEM con 2 recuerdos afines de la jornada
        cur_t = ws.chronos.tick
        valia.memory.cortex.record_event(
            event_text="Hoy revisé las barricas de vino especiado y las cuentas de la posada en el Valle.",
            tick=cur_t,
            importance=0.65,
            valence=+0.25,
            entities=["Valia", "vino", "posada", "Valle"],
        )
        valia.memory.cortex.record_event(
            event_text="Al atardecer comenté con los vecinos el precio del vino especiado y el orden en la posada.",
            tick=cur_t + 1,
            importance=0.68,
            valence=+0.30,
            entities=["Valia", "vino", "posada", "vecinos"],
        )

        diary = valia.memory.cortex.get_daily_diary(current_tick=cur_t + 1, window_ticks=96)
        amem_links = sum(len(m.metadata.get("linked_memory_ids", [])) for m in valia.memory.cortex.items.values() if m.is_active)

        passed = hobby_selected and asp_selected and phobia_ok and len(diary) >= 3 and amem_links >= 2
        return {
            "test": "Phase4_D2A_Hobby_Aspiration_Phobia_AMEM_Diary",
            "hobby_goal_selected": hobby_selected,
            "aspiration_goal_selected": asp_selected,
            "phobia_penalty_applied": phobia_ok,
            "phobia_penalty_value": phobia_pen,
            "daily_diary_entries": len(diary),
            "amem_links_created": amem_links,
            "status": "PASS" if passed else "FAIL",
        }

    # ------------------------------------------------------------------
    # 11. FASE 4: ESTUDIO AUTODIRIGIDO -> MERCADO + EXPEL / REFLEXION
    # ------------------------------------------------------------------
    @staticmethod
    def run_phase4_self_directed_study_and_expel_benchmark() -> Dict[str, Any]:
        """
        Verifica dos cierres cognitivos reales sin intervención del usuario:
        1. Un NPC con hambre epistémica (Tressa) decide STUDY_SELF_DIRECTED, va a academia_gramatica,
           lee autónomamente un tratado no leído y registra un producto nuevo en CityResourceMarket.
        2. Experiencias reales de fallo meteorológico (Reflexion) y práctica laboral (ExpeL)
           destilan lecciones que incrementan la cautela real (SEEK_SHELTER) en el GOAP.
        """
        from core.autonomy_engine import UtilityGOAPPlanner
        from core.experiential_learning import ExperientialLearningEngine
        from core.resource_market import CityResourceMarket

        ws = WorldServer(enable_local_llm=False)
        market = CityResourceMarket()
        ws.city_market = market
        ws.chronos.tick = 16 * 4  # 16:00
        ws.chronos.biome_weathers = {b: "despejado" for b in ws.chronos.biome_weathers}

        tressa = ws.get_or_create_full_agent("Tressa")
        tressa.drives.energy = 0.88
        tressa.drives.social_need = 0.88
        tressa.drives.sustenance = 0.88
        tressa.drives.recreation_need = 0.12
        tressa.drives.self_actualization = 0.15
        tressa.drives.curiosity = 0.85
        tressa.drives.epistemic_hunger = 0.98
        tressa.autonomy_unlocked = True

        # Simular 2 ticks autónomos: Tressa debe ir a academia_gramatica y leer por iniciativa propia
        ws.advance_simulation(2)

        books_read = [d.get("title", "") for d in tressa.memory.cortex.archival_documents.values()]
        tressa_products = market.get_products_by_producer("Tressa")
        book_read_ok = len(books_read) >= 1
        market_prod_ok = len(tressa_products) >= 1

        # Verificar Reflexion (fallo temporal) + ExpeL (2 éxitos laborales)
        ExperientialLearningEngine.record_experience(
            agent=tressa,
            activity="Cruce hacia Puerto Bahiagris",
            outcome_success=False,
            context_details="Temporal severo y tormenta cortaron el camino de suministros",
            current_tick=ws.chronos.tick + 1,
            domain="viaje",
        )
        ExperientialLearningEngine.record_experience(
            agent=tressa,
            activity="Cocina de caldero",
            outcome_success=True,
            context_details="Preparó estofado aromático con precisión de fuego",
            current_tick=ws.chronos.tick + 2,
            domain="oficio",
        )
        ExperientialLearningEngine.record_experience(
            agent=tressa,
            activity="Cocina de caldero",
            outcome_success=True,
            context_details="Optimizó consumo de especias y tiempo de cocción",
            current_tick=ws.chronos.tick + 3,
            domain="oficio",
        )
        lessons = ExperientialLearningEngine.get_active_lessons(tressa.memory.cortex, limit=10)

        # Comprobar que la lección Reflexion de tormenta elevó realmente SEEK_SHELTER (> 1.00 vs 0.92 base)
        dec_storm = UtilityGOAPPlanner.choose_action(
            npc_dict=ws.npcs["Tressa"],
            hour=11,
            biome_weather_id="tormenta",
            leisure_spot_id="taberna_el_roble",
            refuge_spot_id="taberna_el_roble",
            valid_location_ids=set(ws.locations.keys()),
            agent_obj=tressa,
        )
        shelter_boosted = dec_storm.all_scores.get("SEEK_SHELTER", 0.0) >= 1.02

        passed = book_read_ok and market_prod_ok and len(lessons) >= 2 and shelter_boosted
        return {
            "test": "Phase4_SelfDirected_Study_And_ExpeL_Reflexion",
            "autonomous_study_book_read": books_read[0] if books_read else "",
            "market_product_registered": market_prod_ok,
            "market_products_count": len(tressa_products),
            "expel_lessons_count": len(lessons),
            "expel_boosted_shelter_utility": shelter_boosted,
            "shelter_score_under_storm": dec_storm.all_scores.get("SEEK_SHELTER", 0.0),
            "status": "PASS" if passed else "FAIL",
        }

    # ------------------------------------------------------------------
    # 12. FASE 4: DIÁLOGO EMERGENTE NPC-NPC + EMBEDDINGS NEURALES 384D
    # ------------------------------------------------------------------
    @staticmethod
    def run_phase4_emergent_npc_dialogue_and_neural_embed_benchmark() -> Dict[str, Any]:
        """
        Verifica la eliminación de plantillas fijas en conversaciones NPC-NPC y la
        discriminación semántica real del modelo transformer multilingüe local (384d ONNX).
        """
        from core.experiential_learning import ExperientialLearningEngine
        from core.npc_dialogue_engine import EmergentNPCDialogueEngine
        from memory.embeddings import get_shared_embedding_engine, HybridEmbeddingEngine

        ws = WorldServer(enable_local_llm=False)
        valia = ws.get_or_create_full_agent("Valia")
        bruno = ws.get_or_create_full_agent("Bruno")

        ExperientialLearningEngine.record_experience(
            agent=valia,
            activity="Gestión de bodega",
            outcome_success=False,
            context_details="Escasez de cebada obligó a racionar las barricas",
            current_tick=5,
            domain="oficio",
        )
        bruno.memory.cortex.record_event(
            event_text="Esta mañana reparé el horno de leña con ladrillo refractario de Peña Gris.",
            tick=6,
            importance=0.75,
            valence=+0.30,
            entities=["Bruno", "horno", "Peña Gris"],
        )

        dlg = EmergentNPCDialogueEngine.conduct_dialogue(
            npc_a=ws.npcs["Valia"],
            npc_b=ws.npcs["Bruno"],
            ag_a=valia,
            ag_b=bruno,
            location_name="Taberna El Roble",
            weather_name="Despejado",
            current_tick=8,
            allow_llm=False,
        )
        turns = dlg.get("turns", [])
        full_txt = " ".join(t["text"].lower() for t in turns)
        legacy_phrases = (
            "lo importante es sostener el oficio y ayudarnos",
            "conviene no improvisar",
            "haciendo lo posible en",
        )
        zero_boilerplate = not any(p in full_txt for p in legacy_phrases)
        valia_logged = any(m.modality == "DIALOGUE" and "Bruno" in m.content for m in valia.memory.cortex.items.values())
        bruno_logged = any(m.modality == "DIALOGUE" and "Valia" in m.content for m in bruno.memory.cortex.items.values())

        # Verificar embeddings neurales multilingües reales (paráfrasis en español)
        emb = get_shared_embedding_engine(enable_remote=False)
        v_q = emb.embed("estafa pagando con monedas falsas de plomo")
        v_rel = emb.embed("fraude mercantil usando dinero adulterado")
        v_irr = emb.embed("recolección de flores silvestres y hierbas en la pradera")
        sim_rel = HybridEmbeddingEngine.cosine_similarity(v_q, v_rel)
        sim_irr = HybridEmbeddingEngine.cosine_similarity(v_q, v_irr)
        margin = round(sim_rel - sim_irr, 4)

        neural_ok = (
            any(k in emb.active_backend for k in ("fastembed", "sentence_transformers", "remote_v1_embeddings"))
            and emb.dim >= 384
            and margin >= 0.15
        )
        passed = len(turns) == 3 and zero_boilerplate and valia_logged and bruno_logged and neural_ok
        return {
            "test": "Phase4_Emergent_NPC_Dialogue_And_Neural_Embeddings",
            "dialogue_turns_count": len(turns),
            "zero_legacy_boilerplate": zero_boilerplate,
            "recorded_in_both_cortices": valia_logged and bruno_logged,
            "embedding_backend": emb.active_backend,
            "embedding_dim": emb.dim,
            "paraphrase_similarity": round(sim_rel, 4),
            "unrelated_similarity": round(sim_irr, 4),
            "semantic_paraphrase_margin": margin,
            "status": "PASS" if passed else "FAIL",
        }

    # ------------------------------------------------------------------
    # 13. FASE 4.5: LONGMEMEVAL/LOCOMO (20Q) + ABLACIÓN MULTI-SEMILLA + HTN VIVO
    # ------------------------------------------------------------------
    @staticmethod
    def run_phase45_longmemeval_ablation_and_htn_benchmark() -> Dict[str, Any]:
        """
        Evalúa las 3 garantías científicas de cierre (Fase 4.5):
        1. Evaluación externa estilo LongMemEval/LoCoMo (20 preguntas en 5 categorías).
        2. Estudio de ablación ceteris paribus multi-semilla (Full vs. 4 ablaciones).
        3. Psique/fobias únicas del catálogo preservadas, especialización estricta de libros
           y ejecución real de pasos HTN (EXECUTE_HTN_STEP) en la simulación autónoma.
        """
        from core.world_books import select_book_for_npc
        from experiments.ablation_and_external_eval import ExternalEvalAndAblationSuite

        ev20 = ExternalEvalAndAblationSuite.run_longmemeval_locomo_eval(seed=42)
        abl = ExternalEvalAndAblationSuite.run_ablation_study(seeds=(42, 101, 2026))

        ws = WorldServer(enable_local_llm=False)
        ws.chronos.tick = 15 * 4  # 15:00
        ws.chronos.biome_weathers = {b: "despejado" for b in ws.chronos.biome_weathers}
        bruno = ws.get_or_create_full_agent("Bruno")
        valia = ws.get_or_create_full_agent("Valia")
        marta = ws.get_or_create_full_agent("Marta")

        unique_psyche_ok = (
            "levadura madre" in bruno.sheet.psyche.existential_longing.lower()
            and "el roble" in valia.sheet.psyche.existential_longing.lower()
            and bruno.sheet.psyche.irrational_phobias[0].name != marta.sheet.psyche.irrational_phobias[0].name
        )

        # Especialización estricta de libros: tras leer su tratado culinario, Tressa NO salta a carpintería/forja/alquimia;
        # y Bruno (hobby 'Botánica silvestre') solo puede elegir libros de panadería/alquimia/leyes/filosofía, jamás carpintería/forja.
        tressa = ws.get_or_create_full_agent("Tressa")
        next_book_tressa = select_book_for_npc(
            npc_role=tressa.role,
            hobby=ws.npcs["Tressa"]["hobby"],
            dreams_text=tressa.sheet.psyche.existential_longing,
            already_read_titles={"Compendio de Alta Cocina de Aethelgard", "Tratado de Masas Madres y Panes de Centeno"},
            valid_location_ids=set(ws.locations.keys()),
        )
        next_book_bruno = select_book_for_npc(
            npc_role=bruno.role,
            hobby=ws.npcs["Bruno"]["hobby"],
            dreams_text=bruno.sheet.psyche.existential_longing,
            already_read_titles={"Tratado de Masas Madres y Panes de Centeno", "Herbología Aplicada del Lago Espejo"},
            valid_location_ids=set(ws.locations.keys()),
        )
        book_spec_ok = (
            (next_book_tressa is None or next_book_tressa.category not in ("carpinteria", "forja", "alquimia"))
            and (next_book_bruno is None or next_book_bruno.category not in ("carpinteria", "forja"))
        )

        # Ejecución real de HTN en simulación autónoma
        bruno.autonomy_unlocked = True
        bruno.drives.energy = 0.90
        bruno.drives.social_need = 0.90
        bruno.drives.sustenance = 0.90
        bruno.drives.recreation_need = 0.10
        bruno.drives.epistemic_hunger = 0.10
        bruno.drives.self_actualization = 0.85
        ws.advance_simulation(3)
        plan = bruno.sheet.planner.active_plan
        htn_completed_steps = sum(1 for ms in plan.milestones for a in ms.actions if a.completed) if plan else 0

        full_comp = abl["variants"]["Full_VanguardCortex"]["composite_score_mean"]
        lex_comp = abl["variants"]["Baseline_Lexical_Exact"]["composite_score_mean"]

        passed = (
            ev20["status"] == "PASS"
            and abl["status"] == "PASS"
            and unique_psyche_ok
            and book_spec_ok
            and htn_completed_steps >= 1
        )
        return {
            "test": "Phase45_LongMemEval20Q_MultiSeedAblation_LiveHTN",
            "longmemeval_items": f"{ev20['items_passed']}/{ev20['items_total']}",
            "longmemeval_accuracy": ev20["overall_accuracy"],
            "ablation_full_composite": full_comp,
            "ablation_lexical_composite": lex_comp,
            "ablation_gain": abl["full_vs_lexical_gain"],
            "unique_psyche_preserved": unique_psyche_ok,
            "book_specialization_strict": book_spec_ok,
            "htn_steps_completed": htn_completed_steps,
            "status": "PASS" if passed else "FAIL",
        }

    # ------------------------------------------------------------------
    # 14. FASE 5: ESTABILIDAD LONGITUDINAL O(1), PODA EBBINGHAUS Y ECONOMÍA EQUILIBRADA
    # ------------------------------------------------------------------
    @staticmethod
    def run_phase5_longitudinal_stability_and_economy_benchmark(days: int = 10) -> Dict[str, Any]:
        """
        Verifica estabilidad longitudinal multi-semana sin degradación O(N^2):
        1. Latencia estable O(1) del Día 1 al Día N (BM25 pre-tokenizado cacheado).
        2. Poda nocturna Ebbinghaus + techo fisiológico + cooldown de Reflexion (sin fuga de memorias).
        3. Cooldown de planes HTN (sin bucle infinito diario).
        4. Mercado con oferta elástica de caravanas (sin agotamiento permanente a 0.0) y plata acotada en Tier 1-3.
        5. Gratitud del Día 1 recordada en Top-3 RRF y descuento -20% aplicado con stock vivo.
        """
        from core.resource_market import CityResourceMarket

        ws = WorldServer(enable_local_llm=False)
        mkt = CityResourceMarket()
        ws.city_market = mkt

        valia = ws.get_or_create_full_agent("Valia")
        bruno = ws.get_or_create_full_agent("Bruno")
        julian = ws.get_or_create_full_agent("Julian")

        ws.record_reputation_deed(
            npc_name="Valia", player_name="Aventurero", deed_type="help_aid",
            description="Ayudó a reparar el tejado de la posada tras la gran ventisca",
            silver_amount=30.0,
        )
        ws.record_reputation_deed(
            npc_name="Bruno", player_name="Malcor", deed_type="scam_fraud",
            description="Intentó estafar con monedas de plomo bañadas en plata",
            silver_amount=25.0,
        )

        day_ms: List[float] = []
        for d in range(1, days + 1):
            t0 = time.perf_counter()
            for _ in range(96):
                ws.advance_simulation(1)
                mkt.simulate_consumption_and_replenishment(elapsed_ticks=1)
            day_ms.append(round(((time.perf_counter() - t0) / 96.0) * 1000.0, 2))

        valia_c = valia.memory.cortex
        valia_active = sum(1 for m in valia_c.items.values() if m.is_active)
        valia_refs = sum(1 for m in valia_c.items.values() if m.is_active and m.modality == "REFLECTION")
        htn_plans = valia.sheet.planner.completed_goals_count

        base_ids = ("trigo", "harina", "madera_roble", "herramientas_hierro", "cebada_malta")
        all_base_in_stock = all(mkt.get_commodity(cid).total_stock > 0.0 for cid in base_ids)
        julian_silver = round(julian.sheet.inventory.silver_coins, 2)
        silver_bounded = julian_silver < 400.0

        rrf = ws.search_npc_memory("Valia", "quién me ayudó a reparar el tejado tras la ventisca", top_k=3)
        recalled_top3 = any("tejado" in r["content"].lower() or "ventisca" in r["content"].lower() for r in rrf.get("results", []))
        trade = ws.execute_player_trade("Valia", "Aventurero", "cebada_malta", 1.0, city_market=mkt)
        discount_ok = bool(trade.get("success") and trade["transaction"]["price_multiplier"] == 0.80)
        malcor_trade = ws.execute_player_trade("Bruno", "Malcor", "harina", 1.0, city_market=mkt)
        malcor_blocked = bool(malcor_trade.get("blocked_by_distrust"))

        latency_o1_ok = day_ms[-1] <= max(day_ms[0] * 2.5, 45.0)
        memory_bounded_ok = valia_active <= 165 and valia_refs <= 20
        htn_cooldown_ok = htn_plans <= max(3, (days // 4) + 2)

        passed = (
            latency_o1_ok
            and memory_bounded_ok
            and htn_cooldown_ok
            and all_base_in_stock
            and silver_bounded
            and recalled_top3
            and discount_ok
            and malcor_blocked
        )
        return {
            "test": "Phase5_Longitudinal_O1_Stability_Pruning_And_Economy",
            "days_simulated": days,
            "ticks_simulated": days * 96,
            "day1_ms_per_tick": day_ms[0],
            "last_day_ms_per_tick": day_ms[-1],
            "latency_o1_stable": latency_o1_ok,
            "valia_active_memories": valia_active,
            "valia_reflections": valia_refs,
            "htn_plans_completed": htn_plans,
            "all_base_commodities_in_stock": all_base_in_stock,
            "tier3_julian_silver": julian_silver,
            "gratitude_recalled_top3": recalled_top3,
            "discount_applied_live_market": discount_ok,
            "fraudster_still_blocked": malcor_blocked,
            "status": "PASS" if passed else "FAIL",
        }

    # =========================================================================
