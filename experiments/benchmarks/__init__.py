"""
Suite de Benchmarking Científico No Tautológico para NPC Cognitive Lab (Aethelgard v40).
Organizada en paquete modular (memory_benchmarks, autonomy_benchmarks, society_benchmarks)
manteniendo 100% retrocompatibilidad en `from experiments.benchmarks import ScientificBenchmarkSuite`.
"""
import time
from typing import Any, Dict, Optional

from core.world_server import WorldServer
from experiments.logger import ExperimentLogger
from experiments.benchmarks.memory_benchmarks import MemoryBenchmarksMixin
from experiments.benchmarks.autonomy_benchmarks import AutonomyBenchmarksMixin
from experiments.benchmarks.society_benchmarks import SocietyBenchmarksMixin


class ScientificBenchmarkSuite(
    MemoryBenchmarksMixin,
    AutonomyBenchmarksMixin,
    SocietyBenchmarksMixin,
):
    """Fachada unificada de los 20 benchmarks científicos (Fases 1–8)."""

    @classmethod
    def run_full_scientific_suite(cls, world_server: Optional[WorldServer] = None,
                                  log_path: Optional[str] = None) -> Dict[str, Any]:
        """Ejecuta los 20 benchmarks científicos (Fases 1–8) en entornos aislados y registra trazas si se solicita."""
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


__all__ = ["ScientificBenchmarkSuite"]
