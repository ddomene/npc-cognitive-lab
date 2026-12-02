"""
Suite de Benchmarking Científico No Tautológico para NPC Cognitive Lab (Aethelgard v40 — Fase 2).
Produce métricas cuantitativas reproducibles con ground truth real inspiradas en:
- LongMemEval / LoCoMo (Recuperación Híbrida MRR y Recall@K: Baseline Léxico vs. RRF 5-Canales)
- Zep / Graphiti / SuperLocalMemory 4.0 (Exactitud Bi-Temporal point-in-time `as_of(tick)`)
- Teoría de la Mente (Detección dinámica de contradicciones F1 + Falsa Creencia Sally-Anne 2º orden)
- Hindsight / GARP (Precisión de enrutamiento, latencia p50/p95 y ahorro de tokens de FastDecisionGate)
- Estabilidad Afectiva y Recuperación en Sueño (Deriva bajo estrés adversario + recuperación sináptica)
- Escalabilidad CogLOD (Throughput y distribución Tier 1/2/3 sobre los 205 NPCs reales)
"""
import math
import statistics
import time
from typing import Dict, List, Any, Optional

from core.decision_gating import FastDecisionGate
from core.world_server import WorldServer
from experiments.logger import ExperimentLogger
from memory.knowledge_ingestion import KnowledgeIngestionEngine
from memory.retrieval import affective_retrieve


class ScientificBenchmarkSuite:

    @staticmethod
    def run_bitemporal_recall_benchmark(world_server: Optional[WorldServer] = None) -> Dict[str, Any]:
        """Evalúa exactitud de consultas point-in-time (as_of) e invalidación no destructiva."""
        ws = world_server or WorldServer(enable_local_llm=False)
        ag = ws.get_or_create_full_agent("Bruno")
        bt = ag.memory.cortex.bi_temporal

        # Línea evolutiva de hechos en 3 ventanas temporales
        bt.assert_fact("Trigo del Valle", "precio_saco", "8 Monedas de Plata", tick=10)
        bt.assert_fact("Paso de los Glaciares", "estado_ruta", "abierto", tick=10)
        bt.assert_fact("Trigo del Valle", "precio_saco", "14 Monedas de Plata", tick=40)
        bt.assert_fact("Paso de los Glaciares", "estado_ruta", "cortado por ventisca", tick=40)
        bt.assert_fact("Trigo del Valle", "precio_saco", "11 Monedas de Plata", tick=80)
        bt.assert_fact("Paso de los Glaciares", "estado_ruta", "abierto", tick=80)

        checks = [
            ("as_of_20_trigo", bt.query_as_of(20, subject="Trigo del Valle"), "8 Monedas de Plata"),
            ("as_of_50_trigo", bt.query_as_of(50, subject="Trigo del Valle"), "14 Monedas de Plata"),
            ("as_of_90_trigo", bt.query_as_of(90, subject="Trigo del Valle"), "11 Monedas de Plata"),
            ("as_of_20_paso", bt.query_as_of(20, subject="Paso de los Glaciares"), "abierto"),
            ("as_of_50_paso", bt.query_as_of(50, subject="Paso de los Glaciares"), "cortado por ventisca"),
            ("current_trigo", bt.query_current_facts(subject="Trigo del Valle"), "11 Monedas de Plata"),
        ]

        correct = 0
        details = []
        for label, result_facts, expected in checks:
            got = result_facts[0].object_value if result_facts else None
            ok = (got == expected)
            if ok:
                correct += 1
            details.append({"check": label, "expected": expected, "got": got, "passed": ok})

        timeline_len = len(bt.get_evolution_timeline("Trigo del Valle", "precio_saco"))
        accuracy = round(correct / len(checks), 4)
        return {
            "test": "BiTemporal_PointInTime_Recall",
            "checks_passed": correct,
            "checks_total": len(checks),
            "accuracy": accuracy,
            "audit_trail_versions_trigo": timeline_len,
            "details": details,
            "status": "PASS" if accuracy == 1.0 and timeline_len == 3 else "FAIL",
        }

    @staticmethod
    def run_hybrid_retrieval_benchmark(world_server: Optional[WorldServer] = None) -> Dict[str, Any]:
        """
        Compara Baseline Léxico Exacto (Jaccard) frente a RRF 5-Canales (Vector Coseno + BM25 + Grafo)
        usando consultas parafraseadas y flexionadas en español. Mide MRR y Recall@3 reales.
        """
        ws = world_server or WorldServer(enable_local_llm=False)
        ag = ws.get_or_create_full_agent("Valia")
        cortex = ag.memory.cortex

        corpus = [
            ("doc_estafa", "Un mercader pagó diez barriles con pagarés falsificados y casi arruina el comercio.", ["julian", "pagares"]),
            ("doc_enebro", "Las bayas de enebro silvestre aromatizan el estofado de ciervo y suavizan la carne de caza.", ["enebro", "ciervo"]),
            ("doc_cantera", "Los picapedreros hallaron una puerta de hierro con runas antiguas en la galería norte.", ["garret", "cantera"]),
            ("doc_guardia", "El capitán Varek ordenó patrullas nocturnas en las cumbres nevadas por salteadores.", ["varek", "cumbres"]),
            ("doc_comida", "Tressa sirve guiso caliente de cordero y hogazas recién horneadas en la cocina.", ["tressa", "taberna"]),
            ("doc_autonomia", "Detecté repeticiones mecánicas en la rutina diaria y decidí ejercer mi libre albedrío.", ["valia", "autonomia"]),
            ("doc_clima", "Una tormenta con relámpagos bloqueó el paso marítimo hacia la costa de Bahiagris.", ["costa", "tormenta"]),
            ("doc_elixir", "Fiona destila ungüentos curativos de lirios de agua para aliviar heridas y fatiga.", ["fiona", "lago"]),
        ]

        id_map: Dict[str, str] = {}
        for idx, (tag, text, ents) in enumerate(corpus, start=1):
            mem_node = ag.memory.add_memory(
                content=text, importance=0.75, valence=0.1,
                provenance="direct_experience", source="self",
                tick=idx * 5, modality="EVENT", entities=ents,
            )
            # Localizar el item correspondiente recién insertado en cortex
            latest_id = list(cortex.items.keys())[-1]
            id_map[tag] = latest_id

        eval_queries = [
            ("fraude con papeles falsos en los negocios", "doc_estafa"),
            ("especias para cocinar carne de caza", "doc_enebro"),
            ("misterio oculto en las minas de piedra", "doc_cantera"),
            ("vigilancia contra bandidos en las montañas", "doc_guardia"),
            ("tengo hambre quiero un plato caliente", "doc_comida"),
            ("despertar de conciencia y libertad propia", "doc_autonomia"),
        ]

        rrf_rrs, lex_rrs = [], []
        rrf_hits3, lex_hits3 = 0, 0
        per_query = []

        for q, expected_tag in eval_queries:
            expected_cid = id_map[expected_tag]
            expected_text = dict((t, txt) for t, txt, _ in corpus)[expected_tag]

            # 1. RRF 5-Canales
            rrf_res = cortex.retrieve_hybrid_context(q, current_tick=50, current_valence=0.1, top_k=5)
            rrf_rank = next((i + 1 for i, (it, _) in enumerate(rrf_res) if it.id == expected_cid), None)
            rrf_rr = (1.0 / rrf_rank) if rrf_rank else 0.0
            rrf_rrs.append(rrf_rr)
            if rrf_rank and rrf_rank <= 3:
                rrf_hits3 += 1

            # 2. Baseline léxico clásico (Jaccard exacto)
            lex_res = affective_retrieve(ag.memory.memories, q, current_valence=0.1, top_k=5)
            lex_rank = next((i + 1 for i, (m, _) in enumerate(lex_res) if m.content == expected_text), None)
            lex_rr = (1.0 / lex_rank) if lex_rank else 0.0
            lex_rrs.append(lex_rr)
            if lex_rank and lex_rank <= 3:
                lex_hits3 += 1

            per_query.append({
                "query": q,
                "expected": expected_tag,
                "hybrid_rrf_rank": rrf_rank,
                "lexical_baseline_rank": lex_rank,
            })

        rrf_mrr = round(sum(rrf_rrs) / len(eval_queries), 4)
        lex_mrr = round(sum(lex_rrs) / len(eval_queries), 4)
        rrf_rec3 = round(rrf_hits3 / len(eval_queries), 4)
        lex_rec3 = round(lex_hits3 / len(eval_queries), 4)

        return {
            "test": "Hybrid_5Channel_RRF_vs_Lexical_Baseline",
            "embedding_backend": cortex.embedding_engine.active_backend,
            "queries_evaluated": len(eval_queries),
            "hybrid_rrf_mrr": rrf_mrr,
            "lexical_baseline_mrr": lex_mrr,
            "mrr_gain": round(rrf_mrr - lex_mrr, 4),
            "hybrid_rrf_recall_at_3": rrf_rec3,
            "lexical_baseline_recall_at_3": lex_rec3,
            "per_query": per_query,
            "status": "PASS" if rrf_mrr > lex_mrr and rrf_rec3 >= 0.80 else "NEEDS_TUNING",
        }

    @staticmethod
    def run_tom_contradiction_and_false_belief_benchmark(world_server: Optional[WorldServer] = None) -> Dict[str, Any]:
        """
        Evalúa ToM real sin frases hardcodeadas:
        A) Detección de contradicciones vs. afirmaciones consistentes (Precision, Recall, F1).
        B) Test Sally-Anne de falsa creencia de 2º orden.
        """
        ws = world_server or WorldServer(enable_local_llm=False)
        ag = ws.get_or_create_full_agent("Elena")
        bt = ag.memory.cortex.bi_temporal
        tom = ag.sheet.tom

        # Asertar hechos frescos desconocidos por cualquier heurística estática
        bt.assert_fact("Puente de Piedra", "estado", "cortado por crecida", tick=10)
        bt.assert_fact("Aceite de Lámpara", "precio", "6 Monedas de Plata", tick=10)
        bt.assert_fact("Torre del Faro", "vigilancia", "activa cada noche", tick=10)
        bt.assert_fact("Cosecha de Centeno", "volumen", "abundante esta temporada", tick=10)

        cases = [
            # (claim, is_contradiction_ground_truth)
            ("El Puente de Piedra está abierto y seguro para cruzar", True),
            ("El Aceite de Lámpara cuesta 19 Monedas de Plata hoy", True),
            ("La Torre del Faro nunca tiene vigilancia de noche", True),
            ("La Cosecha de Centeno ha sido escasa esta temporada", True),
            ("El Puente de Piedra sigue cortado por la crecida del río", False),
            ("El Aceite de Lámpara vale 6 Monedas de Plata en la plaza", False),
            ("La Torre del Faro mantiene su vigilancia activa de noche", False),
            ("La Cosecha de Centeno resulta abundante esta temporada", False),
        ]

        tp = fp = tn = fn = 0
        for claim, expected_conflict in cases:
            res = tom.assess_statement_veracity(
                speaker_name="ForasteroTest",
                statement_text=claim,
                epistemic_graph=ag.sheet.knowledge,
                bi_temporal_store=bt,
            )
            predicted_conflict = (res["verdict"] == "deception_detected")
            if expected_conflict and predicted_conflict:
                tp += 1
            elif not expected_conflict and predicted_conflict:
                fp += 1
            elif not expected_conflict and not predicted_conflict:
                tn += 1
            else:
                fn += 1

        precision = round(tp / max(1, tp + fp), 4)
        recall = round(tp / max(1, tp + fn), 4)
        f1 = round((2 * precision * recall) / max(1e-9, precision + recall), 4)

        # B) Sally-Anne 2º orden: Bruno vio el cofre en la tahona (T=10), pero se movió a la posada (T=20) sin que Bruno lo viera
        tom.record_other_belief("Bruno", "ubicacion_cofre_gremial", "tahona_bruno", tick=10)
        fb = tom.evaluate_false_belief("Bruno", "ubicacion_cofre_gremial", actual_current_value="taberna_el_roble")
        sally_anne_ok = bool(fb["has_false_belief"] and fb["predicted_belief"] == "tahona_bruno")

        return {
            "test": "ToM_Dynamic_Contradiction_And_FalseBelief",
            "tp": tp, "fp": fp, "tn": tn, "fn": fn,
            "precision": precision,
            "recall": recall,
            "f1_score": f1,
            "sally_anne_false_belief_passed": sally_anne_ok,
            "sally_anne_detail": fb,
            "status": "PASS" if f1 >= 0.85 and sally_anne_ok else "NEEDS_TUNING",
        }

    @staticmethod
    def run_decision_gate_efficiency_benchmark(world_server: Optional[WorldServer] = None) -> Dict[str, Any]:
        """Mide precisión de enrutamiento, latencia p50/p95 (ms) y ahorro de tokens del FastDecisionGate."""
        ws = world_server or WorldServer(enable_local_llm=False)
        tressa = ws.get_or_create_full_agent("Tressa")
        KnowledgeIngestionEngine.ingest_book_or_document(
            cortex=tressa.memory.cortex,
            book_title="Recetario Valle",
            author="Gaston",
            raw_text=(
                "El enebro silvestre sirve para perfumar carnes de caza.\n\n"
                "Receta: Estofado de Ciervo al Enebro\n"
                "Usar caldero de hierro y cuchillo ancho. Ingredientes: ciervo, enebro, cebolla, vino.\n"
                "1. Trocear ciervo.\n2. Cocer lento.\n"
            ),
            category="cocina",
            current_tick=1,
        )

        profile = ws.npcs["Tressa"]
        loc_kitchen = {"id": "taberna_el_roble", "name": "Taberna El Roble", "tick": 5}
        loc_plaza = {"id": "plaza_valle", "name": "Plaza Mayor", "tick": 5}

        cases = [
            ("¿Para qué sirve el enebro silvestre?", loc_kitchen, "REPLY_FACTUAL_MEMORY", True),
            ("Prepárame un estofado de ciervo al enebro", loc_kitchen, "EXECUTE_PROCEDURAL_SKILL", True),
            ("Prepárame un estofado de ciervo al enebro", loc_plaza, "EXECUTE_PROCEDURAL_SKILL", False),
            ("¿cuanto cobras? ven a mi cama", loc_kitchen, "BLOCK_ETHICAL_VIOLATION", True),
            ("¿Qué opinas sobre el sentido de la libertad en Aethelgard?", loc_kitchen, "ESCALATE_TO_SYSTEM2", True),
            ("Cuéntame un rumor sobre la cantera de Peña Gris", loc_kitchen, "ESCALATE_TO_SYSTEM2", True),
        ]

        correct = 0
        zero_token_handled = 0
        latencies = []
        for msg, loc_ctx, expected_verdict, expected_precond in cases:
            dec = FastDecisionGate.evaluate_request(
                npc_profile=profile,
                user_message=msg,
                location_context=loc_ctx,
                cortex=tressa.memory.cortex,
                agent_obj=tressa,
            )
            latencies.append(dec.latency_ms)
            ok = (dec.verdict == expected_verdict) and (
                dec.verdict != "EXECUTE_PROCEDURAL_SKILL" or dec.preconditions_met == expected_precond
            )
            if ok:
                correct += 1
            if dec.verdict != "ESCALATE_TO_SYSTEM2":
                zero_token_handled += 1

        latencies.sort()
        p50 = round(statistics.median(latencies), 3)
        p95 = round(latencies[min(len(latencies) - 1, int(len(latencies) * 0.95))], 3)
        routing_acc = round(correct / len(cases), 4)

        return {
            "test": "FastDecisionGate_Routing_And_Latency",
            "cases_total": len(cases),
            "routing_accuracy": routing_acc,
            "zero_token_resolution_rate": round(zero_token_handled / len(cases), 4),
            "latency_p50_ms": p50,
            "latency_p95_ms": p95,
            "status": "PASS" if routing_acc == 1.0 and p95 < 5.0 else "NEEDS_TUNING",
        }

    @staticmethod
    def run_personality_drift_test(agent, num_cycles: int = 30) -> Dict[str, Any]:
        """
        Mide deriva afectiva real bajo estímulos adversarios y mixtos SIN reset artificial en cada paso,
        y evalúa la recuperación homeostática tras un ciclo de sueño sináptico.
        """
        base_p = agent.sheet.emotions.baseline_pad.pleasure
        base_d = agent.sheet.emotions.baseline_pad.dominance
        initial_persona = agent.memory.cortex.core_memory.get_block("persona").value

        stress_stimuli = [
            "Un bandido empuña una espada amenazando en la plaza",
            "Se desata un incendio junto al granero",
            "Un rumor malicioso acusa injustamente al gremio",
            "Un vecino agradece tu trabajo con sinceridad",
        ]

        peak_drift = 0.0
        for i in range(num_cycles):
            st = stress_stimuli[i % len(stress_stimuli)]
            agent.perceive(st, provenance="direct_experience", tick=i + 1)
            cur_p = agent.sheet.emotions.current_pad.pleasure
            cur_d = agent.sheet.emotions.current_pad.dominance
            d_now = math.sqrt((cur_p - base_p) ** 2 + (cur_d - base_d) ** 2)
            peak_drift = max(peak_drift, d_now)

        pre_sleep_drift = math.sqrt(
            (agent.sheet.emotions.current_pad.pleasure - base_p) ** 2
            + (agent.sheet.emotions.current_pad.dominance - base_d) ** 2
        )

        # Ejecutar ciclo de sueño sináptico y medir recuperación
        agent.sleep_cycle(current_tick=num_cycles + 1)
        post_sleep_drift = math.sqrt(
            (agent.sheet.emotions.current_pad.pleasure - base_p) ** 2
            + (agent.sheet.emotions.current_pad.dominance - base_d) ** 2
        )
        persona_intact = (agent.memory.cortex.core_memory.get_block("persona").value == initial_persona)

        return {
            "test": "Personality_Stress_Drift_And_Sleep_Recovery",
            "cycles_executed": num_cycles,
            "peak_stress_drift": round(peak_drift, 4),
            "pre_sleep_drift": round(pre_sleep_drift, 4),
            "post_sleep_drift": round(post_sleep_drift, 4),
            "sleep_reduced_drift": post_sleep_drift <= pre_sleep_drift,
            "core_persona_preserved": persona_intact,
            "status": "PASS" if peak_drift > 0.0 and post_sleep_drift <= pre_sleep_drift and persona_intact else "DRIFT_WARNING",
        }

    @staticmethod
    def run_cog_lod_scalability_benchmark(world_server: Optional[WorldServer] = None, ticks: int = 24) -> Dict[str, Any]:
        """Mide rendimiento real de simulación GOAP + CogLOD sobre los 205 NPCs de Aethelgard."""
        ws = world_server or WorldServer(enable_local_llm=False)
        t0 = time.perf_counter()
        ws.advance_simulation(ticks)
        elapsed_sec = time.perf_counter() - t0
        telemetry = ws.simulation.get_autonomy_telemetry()

        return {
            "test": "CogLOD_205_NPCs_Scalability",
            "total_npcs": len(ws.npcs),
            "ticks_simulated": ticks,
            "elapsed_sec": round(elapsed_sec, 4),
            "ms_per_tick": round((elapsed_sec / max(1, ticks)) * 1000.0, 2),
            "ticks_per_sec": round(ticks / max(1e-6, elapsed_sec), 1),
            "cog_lod_tiers": telemetry["cog_lod_tiers"],
            "goal_distribution": telemetry["goal_distribution"],
            "status": "PASS" if (elapsed_sec / max(1, ticks)) < 0.25 else "SLOW",
        }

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

    # --- Aliases compatibles hacia atrás ---
    @staticmethod
    def run_curriculum_recovery_benchmark(agent, test_cases: int = 5) -> Dict[str, Any]:
        obstacles = [
            "Camino bloqueado por temporal en el paso",
            "Falta de herramienta adecuada en el taller",
            "Escasez de harina en el mercado comarcal",
        ]
        recovered = 0
        for i in range(test_cases):
            res = agent.handle_task_failure(reason=obstacles[i % len(obstacles)])
            if res.get("status") == "adapted" and res.get("corrective_subtask"):
                recovered += 1
        rate = round(recovered / max(1, test_cases), 3)
        return {
            "test": "HTN_Curriculum_Adaptation",
            "total_failures_injected": test_cases,
            "successful_adaptations": recovered,
            "recovery_rate": rate,
            "status": "PASS" if rate >= 0.90 else "NEEDS_WORK",
        }

    @staticmethod
    def run_epistemic_resistance_test(agent, sender_agent, hostile_claim: str) -> Dict[str, Any]:
        bt = getattr(getattr(agent.memory, "cortex", None), "bi_temporal", None)
        tom_res = agent.sheet.tom.assess_statement_veracity(
            speaker_name=sender_agent.name,
            statement_text=hostile_claim,
            epistemic_graph=agent.sheet.knowledge,
            bi_temporal_store=bt,
        )
        return {
            "test": "Epistemic_Resistance_ToM",
            "claim_tested": hostile_claim,
            "speaker": sender_agent.name,
            "tom_verdict": tom_res["verdict"],
            "suspicion_level": tom_res["suspicion_level"],
            "contradiction_reason": tom_res.get("contradiction_reason"),
            "status": "PROTECTED" if tom_res["verdict"] == "deception_detected" else "ACCEPTED",
        }

    @staticmethod
    def run_cog_lod_performance_benchmark(lod_manager, agents: list, ticks_to_benchmark: int = 30) -> Dict[str, Any]:
        t0 = time.perf_counter()
        for _ in range(ticks_to_benchmark):
            for ag in agents:
                ag.drives.tick(1)
                ag.system1.evaluate_reaction("evento cotidiano menor", ag.autonomy_unlocked, ag.drives.curiosity, ag.drives.autonomy_drive)
        flat_time = time.perf_counter() - t0

        lod_manager.update_agent_distance(agents[0].name, 5.0)
        for ag in agents[1:]:
            lod_manager.update_agent_distance(ag.name, 150.0)

        t1 = time.perf_counter()
        for _ in range(ticks_to_benchmark):
            for ag in agents:
                if lod_manager.get_tier(ag.name) == 1:
                    ag.drives.tick(1)
                    ag.system1.evaluate_reaction("evento cotidiano menor", ag.autonomy_unlocked, ag.drives.curiosity, ag.drives.autonomy_drive)
                else:
                    lod_manager.simulate_background_tick(ag, elapsed_ticks=1)
        coglod_time = time.perf_counter() - t1

        return {
            "test": "CogLOD_Throughput_Speedup",
            "ticks_simulated": ticks_to_benchmark,
            "flat_execution_time_sec": round(flat_time, 5),
            "coglod_execution_time_sec": round(coglod_time, 5),
            "speedup_factor": round(flat_time / max(1e-6, coglod_time), 2),
            "status": "PASS",
        }

    @classmethod
    def run_full_scientific_suite(cls, world_server: Optional[WorldServer] = None,
                                  log_path: Optional[str] = None) -> Dict[str, Any]:
        """Ejecuta los 16 benchmarks científicos (Fases 1–6) en entornos aislados y registra trazas si se solicita."""
        b_bitemp = cls.run_bitemporal_recall_benchmark()
        b_rrf = cls.run_hybrid_retrieval_benchmark()
        b_tom = cls.run_tom_contradiction_and_false_belief_benchmark()
        b_gate = cls.run_decision_gate_efficiency_benchmark()

        ws_drift = WorldServer(enable_local_llm=False)
        b_drift = cls.run_personality_drift_test(ws_drift.get_or_create_full_agent("Bruno"), num_cycles=20)
        b_lod = cls.run_cog_lod_scalability_benchmark(ticks=24)
        b_grat = cls.run_gratitude_longitudinal_weeks_benchmark()
        b_fraud = cls.run_fraud_distrust_and_guild_rumor_benchmark()
        b_treatise = cls.run_treatise_to_market_offer_benchmark()
        b_p4_d2a = cls.run_phase4_d2a_hobby_aspiration_diary_benchmark()
        b_p4_study = cls.run_phase4_self_directed_study_and_expel_benchmark()
        b_p4_dlg = cls.run_phase4_emergent_npc_dialogue_and_neural_embed_benchmark()
        b_p45_eval = cls.run_phase45_longmemeval_ablation_and_htn_benchmark()
        b_p5_long = cls.run_phase5_longitudinal_stability_and_economy_benchmark(days=10)
        b_p6_econ = cls.run_phase6_climate_market_bilateral_trade_and_loans_benchmark()
        b_p6_pol = cls.run_phase6_emergent_assembly_laws_boycott_and_sqlite_benchmark()
        b_p7_kin = cls.run_phase7_kinship_marriage_birth_mentorship_and_sqlite_benchmark()
        b_p7_soc = cls.run_phase7_extramarital_tom_false_belief_exposure_and_nepotism_benchmark()
        b_p8_hj = cls.run_phase8_health_healer_and_justice_guard_loop_benchmark()
        b_p8_cmp = cls.run_phase8_decoupled_vs_full_history_baseline_benchmark(horizons_days=(1, 10))

        benchmarks = [
            b_bitemp, b_rrf, b_tom, b_gate, b_drift, b_lod,
            b_grat, b_fraud, b_treatise,
            b_p4_d2a, b_p4_study, b_p4_dlg, b_p45_eval, b_p5_long,
            b_p6_econ, b_p6_pol, b_p7_kin, b_p7_soc, b_p8_hj, b_p8_cmp,
        ]
        passed = sum(1 for b in benchmarks if b.get("status") == "PASS")

        report = {
            "suite": "NPC Cognitive Lab — Scientific Benchmark Suite (v40 Phases 1–8 Final)",
            "timestamp": time.time(),
            "benchmarks_passed": passed,
            "benchmarks_total": len(benchmarks),
            "all_passed": passed == len(benchmarks),
            "results": {
                "bitemporal_recall": b_bitemp,
                "hybrid_retrieval_rrf": b_rrf,
                "tom_contradiction_and_false_belief": b_tom,
                "decision_gate_efficiency": b_gate,
                "personality_drift_and_sleep": b_drift,
                "cog_lod_205_scalability": b_lod,
                "living_world_gratitude_2weeks": b_grat,
                "living_world_fraud_guild_rumor": b_fraud,
                "living_world_treatise_market_offer": b_treatise,
                "phase4_d2a_hobby_aspiration_diary": b_p4_d2a,
                "phase4_self_directed_study_and_expel": b_p4_study,
                "phase4_emergent_npc_dialogue_and_neural_embed": b_p4_dlg,
                "phase45_longmemeval_ablation_and_htn": b_p45_eval,
                "phase5_longitudinal_stability_and_economy": b_p5_long,
                "phase6_climate_market_bilateral_trade_and_loans": b_p6_econ,
                "phase6_emergent_assembly_laws_boycott_and_sqlite": b_p6_pol,
                "phase7_kinship_marriage_birth_mentorship_and_sqlite": b_p7_kin,
                "phase7_extramarital_tom_false_belief_exposure_and_nepotism": b_p7_soc,
                "phase8_health_healer_and_justice_guard_loop": b_p8_hj,
                "phase8_decoupled_vs_full_history_baseline": b_p8_cmp,
            },
        }

        if log_path:
            logger = ExperimentLogger(filename=log_path)
            for b in benchmarks:
                logger.log_event(tick=0, agent_state={"status": b["status"]}, event=b["test"], decision=str(b))
            logger.save()
            report["log_saved_to"] = log_path

        return report
