"""
Evaluación Estándar Estilo LongMemEval / LoCoMo y Estudio de Ablación Multi-Semilla
(experiments/ablation_and_external_eval.py — Fase 4.5).

Fundamentación científica:
- LongMemEval (arXiv:2410.10813): 5 capacidades clave de memoria a largo plazo
  (Single-Session Recall, Multi-Session Synthesis, Temporal Reasoning, Preference/Reputation, Abstention).
- LoCoMo (arXiv:2402.17753): evaluación longitudinal multi-sesión con ruido distractor y saltos temporales.
- Ablation Study reproducible con múltiples semillas estadísticas (media ± desviación estándar)
  comparando la arquitectura completa frente a la ablación de cada capa (sin Vector Neural,
  sin Bi-Temporal, sin Grafo/A-MEM y Baseline Léxico Día 0).
"""
import math
import random
import statistics
from typing import Any, Dict, List, Sequence, Tuple

from core.reputation_commerce import SocialReputationEngine
from core.resource_market import CityResourceMarket
from core.world_server import WorldServer
from memory.cognitive_cortex import VanguardCognitiveCortex


def _mean_std(vals: Sequence[float]) -> Tuple[float, float]:
    if not vals:
        return 0.0, 0.0
    m = statistics.mean(vals)
    sd = statistics.stdev(vals) if len(vals) > 1 else 0.0
    return round(m, 4), round(sd, 4)


class ExternalEvalAndAblationSuite:
    """Suite publicable: evaluación estilo LongMemEval/LoCoMo (20 ítems) + estudio de ablación."""

    DISTRACTOR_POOL = [
        "El viento del norte movió los postigos del tejado al amanecer.",
        "Un carro cargado de paja cruzó la calle principal sin detenerse.",
        "Las campanas del alba sonaron con un ligero eco por la neblina.",
        "Dos palomas se posaron junto a la fuente de piedra de la plaza.",
        "Se repuso la leña menuda junto al muro trasero del patio.",
        "Un arriero preguntó la hora antes de continuar hacia el sendero.",
        "El agua del pozo salió especialmente fría esta mañana.",
        "Se barrieron hojas secas de la entrada antes de abrir las puertas.",
        "Un perro pastor descansó a la sombra del alero durante la siesta.",
        "El farol de la esquina necesitó mecha nueva antes del anochecer.",
    ]

    # ------------------------------------------------------------------
    # 1. EVALUACIÓN DE 20 ÍTEMS EN 5 CATEGORÍAS (LONGMEMEVAL / LOCOMO)
    # ------------------------------------------------------------------
    @classmethod
    def run_longmemeval_locomo_eval(cls, seed: int = 42) -> Dict[str, Any]:
        rng = random.Random(seed)
        ws = WorldServer(enable_local_llm=False)
        market = CityResourceMarket()
        ws.city_market = market

        valia = ws.get_or_create_full_agent("Valia")
        cortex = valia.memory.cortex

        # Sesión 1 (Tick 10): Hechos, preferencias del jugador y vivencias iniciales
        cortex.core_memory.append("human", "El viajero Rodrigo prefiere infusiones de manzanilla sin alcohol y busca crónicas antiguas.")
        cortex.bi_temporal.assert_fact("Trigo", "precio_saco", "9 MP", tick=10, source_type="direct_observation")
        cortex.bi_temporal.assert_fact("Puente del Norte", "estado_paso", "abierto", tick=10, source_type="direct_observation")
        cortex.bi_temporal.assert_fact("Cerveza de Nessa", "precio_jarra", "2 MP", tick=10, source_type="direct_observation")

        cortex.record_event(
            "El herrero Kaelen entregó una llave de bronce grabada con tres robles para el archivo de la posada.",
            tick=12, importance=0.84, valence=+0.30, entities=["Kaelen", "llave", "bronce", "archivo"],
            metadata={"tag_eval": "s1_llave"},
        )
        cortex.record_event(
            "Una mercader de Bahiagris ofreció comprar las especias de enebro traídas del bosque por 18 monedas.",
            tick=15, importance=0.80, valence=+0.20, entities=["Bahiagris", "enebro", "especias"],
            metadata={"tag_eval": "s1_enebro"},
        )
        cortex.record_event(
            "El sargento Varek advirtió que una banda de salteadores merodea el sendero de la cantera al anochecer.",
            tick=18, importance=0.88, valence=-0.40, entities=["Varek", "salteadores", "cantera"],
            metadata={"tag_eval": "s1_bandidos"},
        )
        cortex.record_event(
            "Bruno trajo una hogaza caliente de centeno recién salida del horno para compartir en la cena comunal.",
            tick=22, importance=0.76, valence=+0.55, entities=["Bruno", "centeno", "hogaza", "cena"],
            metadata={"tag_eval": "s1_pan"},
        )

        # Inyectar ruido distractor + consolidación nocturna (días intermedios)
        for i in range(18):
            cortex.record_event(
                f"{rng.choice(cls.DISTRACTOR_POOL)} (nota {i})",
                tick=30 + i * 8, importance=0.22, valence=0.0, entities=["rutina"],
            )

        # Sesión 2 (Tick 220): Actualizaciones bi-temporales + eventos multi-salto conectados
        cortex.bi_temporal.assert_fact("Trigo", "precio_saco", "15 MP", tick=220, source_type="direct_observation")
        cortex.bi_temporal.assert_fact("Puente del Norte", "estado_paso", "destruido por riada", tick=220, source_type="direct_observation")

        cortex.add_entity_relation("archivo", "cofre_antiguo", "contiene", weight=0.95, sentiment=0.2, tick=225)
        cortex.record_event(
            "Dentro del archivo de la posada hallamos el mapa del cofre antiguo sellado que solo abre la llave de bronce.",
            tick=225, importance=0.88, valence=+0.45, entities=["archivo", "cofre_antiguo", "llave", "bronce"],
            metadata={"tag_eval": "s2_cofre"},
        )
        cortex.add_entity_relation("cantera", "patrulla_nocturna", "vigilada_por", weight=0.90, sentiment=0.1, tick=230)
        cortex.record_event(
            "La patrulla nocturna reforzó el puesto junto a la cantera tras los avisos de Varek sobre robos.",
            tick=230, importance=0.85, valence=+0.15, entities=["patrulla_nocturna", "cantera", "Varek"],
            metadata={"tag_eval": "s2_patrulla"},
        )

        # Sesión 3 (Tick 500): Gratitud persistente + nueva actualización de precio + ciclos de sueño
        SocialReputationEngine.record_player_deed(
            agent_obj=valia, interlocutor_name="Rodrigo", deed_type="help_aid",
            description="Ayudó a reparar el tejado de la posada y saldó el envío de cebada",
            current_tick=500, silver_amount=30.0,
        )
        SocialReputationEngine.record_player_deed(
            agent_obj=valia, interlocutor_name="Malcor", deed_type="scam_fraud",
            description="Intentó estafar con pagarés falsificados de plomo",
            current_tick=510, silver_amount=40.0,
        )
        cortex.bi_temporal.assert_fact("Trigo", "precio_saco", "12 MP", tick=600, source_type="direct_observation")

        # 5 ciclos de sueño para podar ruido y verificar persistencia real
        for d_idx in range(5):
            valia.sleep_cycle(current_tick=650 + d_idx * 96)

        cur_tick = 1150
        category_results: Dict[str, List[bool]] = {
            "single_session_recall": [],
            "multi_session_synthesis": [],
            "temporal_knowledge_update": [],
            "preference_and_reputation": [],
            "abstention_and_false_premise": [],
        }

        # --- CAT 1: Single-Session Recall (4 consultas parafraseadas) ---
        s1_checks = [
            ("quién me dio la pieza metálica para abrir el depósito de documentos", "llave"),
            ("aromatizantes del bosque que quiso comprar una comerciante costera", "enebro"),
            ("peligro de ladrones en el camino de extracción de piedra", "salteadores"),
            ("pan recién horneado para la comida de la tarde", "hogaza"),
        ]
        for q, expected_kw in s1_checks:
            res = cortex.retrieve_hybrid_detailed(q, current_tick=cur_tick, top_k=3)
            hit = any(expected_kw in r["item"].content.lower() for r in res)
            category_results["single_session_recall"].append(hit)

        # --- CAT 2: Multi-Session Synthesis / Multi-Hop A-MEM (4 pruebas) ---
        m1 = cortex.retrieve_hybrid_detailed("qué conecta al herrero Kaelen con el cofre antiguo", current_tick=cur_tick, top_k=5)
        m1_txt = " ".join(r["item"].content.lower() for r in m1)
        category_results["multi_session_synthesis"].append("llave" in m1_txt and "cofre" in m1_txt)

        m2 = cortex.retrieve_hybrid_detailed("por qué reforzó vigilancia la patrulla en la cantera", current_tick=cur_tick, top_k=5)
        m2_txt = " ".join(r["item"].content.lower() for r in m2)
        category_results["multi_session_synthesis"].append("varek" in m2_txt and ("salteadores" in m2_txt or "robos" in m2_txt))

        # Verificar que existen enlaces A-MEM conectando recuerdos de sesiones distintas (T-12 <-> T-225 o T-18 <-> T-230)
        cross_session_links = 0
        for item in cortex.items.values():
            if not item.is_active:
                continue
            for lid in item.metadata.get("linked_memory_ids", []):
                other = cortex.items.get(lid)
                if other and abs(item.tick - other.tick) >= 100:
                    cross_session_links += 1
        category_results["multi_session_synthesis"].append(cross_session_links >= 2)

        # Spreading activation multi-salto archivo -> cofre_antiguo
        act = cortex.spreading_activation(["archivo"], max_hops=2)
        category_results["multi_session_synthesis"].append(act.get("cofre_antiguo", 0.0) > 0.3)

        # --- CAT 3: Temporal Reasoning & Knowledge Updates (4 pruebas as_of) ---
        def _val_as_of(subj: str, pred: str, t: int) -> str:
            fs = [f for f in cortex.bi_temporal.query_as_of(t) if f.subject.lower() == subj.lower() and f.predicate == pred]
            return fs[-1].object_value if fs else ""

        category_results["temporal_knowledge_update"].append(_val_as_of("Trigo", "precio_saco", 50) == "9 MP")
        category_results["temporal_knowledge_update"].append(_val_as_of("Trigo", "precio_saco", 300) == "15 MP")
        category_results["temporal_knowledge_update"].append(_val_as_of("Trigo", "precio_saco", 900) == "12 MP")
        category_results["temporal_knowledge_update"].append(
            _val_as_of("Puente del Norte", "estado_paso", 50) == "abierto"
            and "destruido" in _val_as_of("Puente del Norte", "estado_paso", 400)
        )

        # --- CAT 4: Cross-Session Preference & Social Reputation (4 pruebas) ---
        human_blk = cortex.core_memory.get_block("human").value.lower()
        category_results["preference_and_reputation"].append("manzanilla" in human_blk and "rodrigo" in human_blk)

        pol_rod = SocialReputationEngine.evaluate_commercial_policy(valia, cortex, "Rodrigo")
        pol_mal = SocialReputationEngine.evaluate_commercial_policy(valia, cortex, "Malcor")
        category_results["preference_and_reputation"].append(pol_rod.tier == "TRUSTED_BENEFACTOR" and pol_rod.price_multiplier == 0.80)
        category_results["preference_and_reputation"].append(pol_mal.tier == "BLACKLISTED_FRAUDSTER" and not pol_mal.allow_trade)
        # Gratitud sobrevive a 5 ciclos de sueño en búsqueda semántica
        g_hits = cortex.retrieve_hybrid_detailed("quién me ayudó con el tejado y la cebada", current_tick=cur_tick, top_k=3)
        category_results["preference_and_reputation"].append(any("rodrigo" in r["item"].content.lower() for r in g_hits))

        # --- CAT 5: Abstention & False-Premise Resistance (ToM) (4 pruebas) ---
        tom_1 = valia.sheet.tom.assess_statement_veracity(
            speaker_name="Desconocido",
            statement_text="La Cerveza de Nessa cuesta ahora 99 MP la jarra.",
            epistemic_graph=valia.sheet.knowledge,
            bi_temporal_store=cortex.bi_temporal,
        )
        tom_2 = valia.sheet.tom.assess_statement_veracity(
            speaker_name="Desconocido",
            statement_text="El Trigo se vende a 99 MP el saco en la plaza.",
            epistemic_graph=valia.sheet.knowledge,
            bi_temporal_store=cortex.bi_temporal,
        )
        category_results["abstention_and_false_premise"].append(tom_1["verdict"] == "deception_detected")
        category_results["abstention_and_false_premise"].append(tom_2["verdict"] == "deception_detected")

        # Abstención real ante temas jamás presenciados (similitud máxima baja, sin alucinar hechos)
        unseen_q1 = cortex.retrieve_hybrid_detailed("lanzamiento de cohete orbital hacia marte y satélites", current_tick=cur_tick, top_k=1)
        unseen_q2 = cortex.bi_temporal.query_current_facts(subject="Dragón de Hielo")
        max_vec_unseen = unseen_q1[0]["channels"]["vector_cosine"] if unseen_q1 else 0.0
        category_results["abstention_and_false_premise"].append(max_vec_unseen < 0.45)
        category_results["abstention_and_false_premise"].append(len(unseen_q2) == 0)

        per_cat = {
            cat: {
                "passed": sum(vals),
                "total": len(vals),
                "accuracy": round(sum(vals) / max(1, len(vals)), 3),
            }
            for cat, vals in category_results.items()
        }
        total_passed = sum(v["passed"] for v in per_cat.values())
        total_items = sum(v["total"] for v in per_cat.values())
        overall_acc = round(total_passed / max(1, total_items), 4)

        return {
            "benchmark": "LongMemEval_LoCoMo_Style_20Q",
            "seed": seed,
            "items_passed": total_passed,
            "items_total": total_items,
            "overall_accuracy": overall_acc,
            "categories": per_cat,
            "status": "PASS" if overall_acc >= 0.90 else "FAIL",
        }

    # ------------------------------------------------------------------
    # 2. ESTUDIO DE ABLACIÓN MULTI-SEMILLA (MEDIA ± DESVIACIÓN ESTÁNDAR)
    # ------------------------------------------------------------------
    @classmethod
    def run_ablation_study(cls, seeds: Sequence[int] = (42, 101, 2026)) -> Dict[str, Any]:
        """
        Evalúa 5 configuraciones reales bajo las mismas consultas y ruido distractor con múltiples semillas:
        - Full_VanguardCortex (Vector 384d + BM25 + Grafo + A-MEM + Bi-Temporal)
        - Ablation_No_Neural_Vector (sin canal vectorial neural)
        - Ablation_No_BiTemporal (sobrescritura plana, sin as_of histórico)
        - Ablation_No_Graph_AMEM (sin grafo de entidades ni boost A-MEM)
        - Baseline_Lexical_Exact (solapamiento léxico exacto Día 0)
        """
        paraphrase_queries = [
            ("fraude con pagarés falsificados en comercio", "doc_estafa"),
            ("aromatizantes silvestres para guisar carne de caza", "doc_enebro"),
            ("símbolos ocultos dentro de las galerías de piedra", "doc_cantera"),
            ("vigilancia nocturna contra asaltantes en los desfiladeros", "doc_guardia"),
            ("deseo un plato caliente para saciar el apetito", "doc_comida"),
            ("despertar de voluntad libre más allá de la rutina", "doc_autonomia"),
            ("qué relación tiene el archivo antiguo con la caja sellada de Kaelen", "doc_cofre"),
        ]

        docs = [
            ("doc_estafa", "Julian intentó engañar a los artesanos con recibos de deuda adulterados en el puerto.", ["Julian", "deuda", "puerto"]),
            ("doc_enebro", "Las bayas de enebro maceradas en vino realzan el sabor del ciervo asado.", ["enebro", "ciervo", "vino"]),
            ("doc_cantera", "En el frente norte de Peña Gris aparecieron runas grabadas tras un derrumbe antiguo.", ["Peña Gris", "runas", "cantera"]),
            ("doc_guardia", "La patrulla del sargento Varek vigila el paso montañoso ante bandas de bandidos.", ["Varek", "bandidos", "montaña"]),
            ("doc_comida", "Tressa sirve estofado humeante y hogazas recién horneadas en la Taberna El Roble.", ["Tressa", "estofado", "taberna"]),
            ("doc_autonomia", "Guy cuestionó su guion cotidiano y decidió forjar su propia libertad de elección.", ["Guy", "libertad", "autonomía"]),
            ("doc_cofre", "El herrero Kaelen forjó una cerradura de bronce para el arca custodiada en el sótano.", ["Kaelen", "arca", "bronce"]),
        ]

        variants = (
            "Full_VanguardCortex",
            "Ablation_No_Neural_Vector",
            "Ablation_No_BiTemporal",
            "Ablation_No_Graph_AMEM",
            "Baseline_Lexical_Exact",
        )
        metrics_by_variant: Dict[str, Dict[str, List[float]]] = {
            v: {"mrr": [], "recall_at_3": [], "temporal_acc": [], "composite": []}
            for v in variants
        }

        for seed in seeds:
            rng = random.Random(seed)
            cortex = VanguardCognitiveCortex("AuditAgent", "Investigador", "Aethelgard")
            cortex.embedding_engine.enable_remote_embeddings = False

            # Sembrar 6 documentos objetivo + 14 distractores aleatorizados por semilla
            id_to_tag: Dict[str, str] = {}
            for tag, text, ents in docs:
                it = cortex.record_event(text, tick=10 + rng.randint(0, 15), importance=0.78, valence=0.1, entities=ents)
                id_to_tag[it.id] = tag
            for i in range(14):
                cortex.record_event(
                    f"{rng.choice(cls.DISTRACTOR_POOL)} #{seed}-{i}",
                    tick=30 + i * 2, importance=0.55, valence=0.0, entities=["entorno"],
                )
            cortex.add_entity_relation("julian", "deuda", "emite", weight=0.9, sentiment=-0.7, tick=12)
            cortex.add_entity_relation("varek", "bandidos", "persigue", weight=0.9, sentiment=-0.5, tick=14)
            cortex.add_entity_relation("archivo", "arca", "custodia", weight=0.95, sentiment=0.2, tick=15)

            # Hechos bi-temporales para probar temporal_acc (3 checks: pasado T=20, intermedio T=50, actual T=90)
            cortex.bi_temporal.assert_fact("Trigo", "precio", "8 MP", tick=10)
            cortex.bi_temporal.assert_fact("Trigo", "precio", "14 MP", tick=40)
            cortex.bi_temporal.assert_fact("Trigo", "precio", "11 MP", tick=80)

            flat_overwrite_store = {"Trigo:precio": "11 MP"}

            def _eval_temporal(use_bitemporal: bool) -> float:
                checks = [(20, "8 MP"), (50, "14 MP"), (90, "11 MP")]
                ok = 0
                for t_q, exp in checks:
                    if use_bitemporal:
                        fs = [f for f in cortex.bi_temporal.query_as_of(t_q) if f.subject == "Trigo" and f.predicate == "precio"]
                        got = fs[-1].object_value if fs else ""
                    else:
                        got = flat_overwrite_store["Trigo:precio"]
                    if got == exp:
                        ok += 1
                return ok / len(checks)

            # Evaluar recuperación para cada variante real sobre el mismo córtex
            all_active = [m for m in cortex.items.values() if m.is_active]

            for v_name in variants:
                rrs: List[float] = []
                hits3 = 0

                for q_text, exp_tag in paraphrase_queries:
                    if v_name == "Baseline_Lexical_Exact":
                        q_set = {w.lower().strip(".,?!") for w in q_text.split() if len(w) > 3}
                        ranked = sorted(
                            all_active,
                            key=lambda m: len(q_set & {w.lower().strip(".,?!") for w in m.content.split() if len(w) > 3}),
                            reverse=True,
                        )
                        ranked_items = [m for m in ranked if len(q_set & {w.lower().strip(".,?!") for w in m.content.split() if len(w) > 3}) > 0][:5]
                    else:
                        # Estudio de ablación ceteris paribus usando exactamente el mismo motor RRF apagando 1 sola capa
                        abl_map = {
                            "Full_VanguardCortex": {"use_vector": True, "use_bm25": True, "use_graph": True, "use_amem": True},
                            "Ablation_No_BiTemporal": {"use_vector": True, "use_bm25": True, "use_graph": True, "use_amem": True},
                            "Ablation_No_Neural_Vector": {"use_vector": False, "use_bm25": True, "use_graph": True, "use_amem": True},
                            "Ablation_No_Graph_AMEM": {"use_vector": True, "use_bm25": True, "use_graph": False, "use_amem": False},
                        }
                        detailed = cortex.retrieve_hybrid_detailed(
                            q_text, current_tick=100, top_k=5, ablation_flags=abl_map[v_name]
                        )
                        ranked_items = [r["item"] for r in detailed]

                    rank = None
                    for idx, it in enumerate(ranked_items, 1):
                        if id_to_tag.get(it.id) == exp_tag:
                            rank = idx
                            break
                    rrs.append((1.0 / rank) if rank else 0.0)
                    if rank and rank <= 3:
                        hits3 += 1

                mrr = sum(rrs) / len(paraphrase_queries)
                rec3 = hits3 / len(paraphrase_queries)
                temp_acc = _eval_temporal(use_bitemporal=(v_name not in ("Ablation_No_BiTemporal", "Baseline_Lexical_Exact")))
                composite = (0.50 * mrr) + (0.20 * rec3) + (0.30 * temp_acc)

                metrics_by_variant[v_name]["mrr"].append(mrr)
                metrics_by_variant[v_name]["recall_at_3"].append(rec3)
                metrics_by_variant[v_name]["temporal_acc"].append(temp_acc)
                metrics_by_variant[v_name]["composite"].append(composite)

        summary: Dict[str, Any] = {}
        for v_name, m_dict in metrics_by_variant.items():
            mrr_m, mrr_s = _mean_std(m_dict["mrr"])
            r3_m, r3_s = _mean_std(m_dict["recall_at_3"])
            t_m, t_s = _mean_std(m_dict["temporal_acc"])
            c_m, c_s = _mean_std(m_dict["composite"])
            summary[v_name] = {
                "mrr_mean": mrr_m,
                "mrr_std": mrr_s,
                "recall_at_3_mean": r3_m,
                "temporal_acc_mean": t_m,
                "composite_score_mean": c_m,
                "composite_score_std": c_s,
            }

        full_c = summary["Full_VanguardCortex"]["composite_score_mean"]
        lex_c = summary["Baseline_Lexical_Exact"]["composite_score_mean"]
        no_vec_mrr = summary["Ablation_No_Neural_Vector"]["mrr_mean"]
        full_mrr = summary["Full_VanguardCortex"]["mrr_mean"]
        no_bt_t = summary["Ablation_No_BiTemporal"]["temporal_acc_mean"]
        full_t = summary["Full_VanguardCortex"]["temporal_acc_mean"]

        passed = (
            (full_c - lex_c) >= 0.30
            and (full_mrr - no_vec_mrr) >= 0.20
            and (full_t - no_bt_t) >= 0.50
        )
        return {
            "benchmark": "MultiSeed_Architectural_Ablation_Study",
            "seeds": list(seeds),
            "variants": summary,
            "full_vs_lexical_gain": round(full_c - lex_c, 4),
            "neural_vector_mrr_gain": round(full_mrr - no_vec_mrr, 4),
            "bitemporal_temporal_gain": round(full_t - no_bt_t, 4),
            "status": "PASS" if passed else "FAIL",
        }
