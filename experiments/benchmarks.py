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
        """Ejecuta los 6 benchmarks científicos en entornos aislados y registra trazas si se solicita."""
        b_bitemp = cls.run_bitemporal_recall_benchmark()
        b_rrf = cls.run_hybrid_retrieval_benchmark()
        b_tom = cls.run_tom_contradiction_and_false_belief_benchmark()
        b_gate = cls.run_decision_gate_efficiency_benchmark()

        ws_drift = WorldServer(enable_local_llm=False)
        b_drift = cls.run_personality_drift_test(ws_drift.get_or_create_full_agent("Bruno"), num_cycles=20)
        b_lod = cls.run_cog_lod_scalability_benchmark(ticks=24)

        benchmarks = [b_bitemp, b_rrf, b_tom, b_gate, b_drift, b_lod]
        passed = sum(1 for b in benchmarks if b.get("status") == "PASS")

        report = {
            "suite": "NPC Cognitive Lab — Scientific Benchmark Suite (v40 Phase 2)",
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
            },
        }

        if log_path:
            logger = ExperimentLogger(filename=log_path)
            for b in benchmarks:
                logger.log_event(tick=0, agent_state={"status": b["status"]}, event=b["test"], decision=str(b))
            logger.save()
            report["log_saved_to"] = log_path

        return report
