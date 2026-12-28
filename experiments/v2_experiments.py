"""
Batería Oficial de Experimentos Comparativos y Métricas Longitudinales v2
(`experiments/v2_experiments.py`).

Implementa rigurosamente los diseños experimentales de ambos documentos conceptuales:
  1. PDF 1 §13.1 — Comparativa científica de 4 regímenes bajo las mismas condiciones iniciales:
       - `control`: sin generación autónoma de hipótesis/invenciones.
       - `expressive_only`: generación narrativa de ideas sin validación operativa del motor.
       - `scientific_autonomous`: ciclo científico autónomo completo + validación física determinista.
       - `mixed_society`: sociedad con élite investigadora y barreras de secreto gremial.
     Mide las 9 dimensiones de PDF 1 Tabla §13 (novedad, validez funcional, reproducibilidad,
     adopción, impacto, diversidad, calidad científica, continuidad y eficiencia).

  2. PDF 2 §18.2 — Batería Multiépoca, Mundos Gemelos y Continuidad Generacional:
       - Universalidad multiépoca en las 4 épocas (`antiquity_100ce`, `aethelgard_medieval`,
         `contemporary_2026`, `future_2500`).
       - Mundos gemelos divergentes bajo decisiones opuestas.
       - Prueba longitudinal de múltiples generaciones (60 años comprimidos + pérdida/redescubrimiento
         tecnológico + desfase asíncrono inter-civilizatorio).
       - Invarianza de pausa y reanudación en SQLite.

Uso CLI directo:
    python -m experiments.v2_experiments
"""
import json
import os
import tempfile
import time
from typing import Any, Dict

from core.world_server import WorldServer
from core.resource_market import CityResourceMarket
from memory.persistence import SQLiteStateStore


class V2ComparativeExperimentSuite:
    """Ejecutor reproducible y auditable de experimentos científicos y multiépoca v2."""

    @staticmethod
    def run_four_regime_science_comparison(sim_days: int = 5) -> Dict[str, Any]:
        """
        Ejecuta los 4 regímenes de PDF 1 §13.1 sobre condiciones iniciales idénticas
        (`sim_days` días en ticks rápidos con pulsos científicos autónomos).
        """
        regimes = ("control", "expressive_only", "scientific_autonomous", "mixed_society")
        steps = max(96, int(sim_days) * 96)
        results: Dict[str, Any] = {}

        for regime in regimes:
            t0 = time.perf_counter()
            ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
            ws.city_market = CityResourceMarket()
            # Hidratar 4 ciudadanos iniciales con liquidez equivalente en los 4 regímenes
            for name in list(ws.npcs.keys())[:4]:
                ag = ws.get_or_create_full_agent(name)
                if ag:
                    ag.sheet.inventory.silver_coins = 120.0
            ws.simulation.science_driver.regime = regime
            ws.simulation.science_driver.pulse_interval_ticks = 96

            ws.advance_simulation(steps)
            elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            metrics = ws.science.get_metrics()
            market_emergent = sum(
                1 for c in ws.city_market.commodities.values() if getattr(c, "category", "") == "tecnologia_emergente"
            )
            results[regime] = {
                "regime": regime,
                "elapsed_ms": elapsed_ms,
                "expressive_ideas_count": len(ws.simulation.science_driver.expressive_ideas_log),
                "market_emergent_products": market_emergent,
                "active_rule_modifiers": len(ws.science.physics.active_rule_modifiers),
                "metrics": metrics,
            }

        # Verificaciones científicas estructurales del experimento comparativo
        ctrl_techs = results["control"]["metrics"]["novelty_emergent_technologies"]
        expr_techs = results["expressive_only"]["metrics"]["novelty_emergent_technologies"]
        expr_ideas = results["expressive_only"]["expressive_ideas_count"]
        sci_techs = results["scientific_autonomous"]["metrics"]["novelty_emergent_technologies"]
        sci_mats = results["scientific_autonomous"]["metrics"]["novelty_emergent_materials"]
        mix_techs = results["mixed_society"]["metrics"]["novelty_emergent_technologies"]

        passed = bool(
            ctrl_techs == 0
            and expr_techs == 0
            and expr_ideas >= 1
            and sci_techs >= 1
            and sci_mats >= 1
            and mix_techs >= 1
            and results["scientific_autonomous"]["metrics"]["scientific_calibration_ratio"] >= 0.90
        )
        return {
            "experiment": "pdf1_four_regime_science_comparison",
            "sim_days": sim_days,
            "passed": passed,
            "regimes": results,
        }

    @staticmethod
    def run_multi_era_and_generations_suite() -> Dict[str, Any]:
        """
        Ejecuta las pruebas recomendadas de PDF 2 §18.2:
        4 épocas universales + mundos gemelos + 60 años generacionales + pérdida/redescubrimiento
        + desfase multi-sociedad + pausa/reanudación SQLite.
        """
        t0 = time.perf_counter()

        # 1. Universalidad en las 4 épocas (100 d. C., 1200, 2026, 2500)
        eras_checked = {}
        for eid in ("antiquity_100ce", "aethelgard_medieval", "contemporary_2026", "future_2500"):
            ws_e = WorldServer(enable_local_llm=False, era_id=eid)
            st = ws_e.get_era_status()
            eras_checked[eid] = {
                "calendar_year": st["calendar_year"],
                "currency": st["currency"]["symbol"],
                "npcs_count": st["npcs_count"],
                "cross_region_media": st["communication_profile"]["cross_region_enabled"],
                "travel_speed": st["travel_profile"]["speed_multiplier"],
            }

        # 2. Mundos gemelos divergentes (mismas condiciones iniciales, decisiones distintas)
        tw_a = WorldServer(enable_local_llm=False, era_id="contemporary_2026")
        tw_b = WorldServer(enable_local_llm=False, era_id="contemporary_2026")
        tw_a.city_market = CityResourceMarket()
        tw_b.city_market = CityResourceMarket()
        for nm in list(tw_a.npcs.keys())[:5]:
            tw_a.get_or_create_full_agent(nm)
            tw_b.get_or_create_full_agent(nm)
        tw_a.trigger_civic_assembly(forced_type="subsidio_escasez", city_market=tw_a.city_market)
        tw_b.trigger_civic_assembly(forced_type="arancel_comercial", city_market=tw_b.city_market)
        twin_diverged = (
            len(tw_a.world_history.events) >= 2
            and len(tw_b.world_history.events) >= 2
            and tw_a.governance.to_dict() != tw_b.governance.to_dict()
        )

        # 3. Continuidad generacional (60 años) + pérdida/redescubrimiento + multi-sociedad
        ws_long = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
        ws_long.city_market = CityResourceMarket()
        lead = next(iter(ws_long.npcs.keys()))
        loc_id = ws_long.npcs[lead]["current_location"]
        t_res = ws_long.science.propose_and_validate_invention(
            name="Prensa Fluvial Histórica",
            description="Prensa mecánica impulsada por rueda hidráulica.",
            inventor_npc=lead, location_id=loc_id, problem_solved="prensado_hidraulico",
            components=[
                {"component_id": "r", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1},
                {"component_id": "p", "mechanism_id": "prensa_palanca", "material_id": "hierro", "quantity": 1},
            ],
            connections=[{"from_comp": "r", "from_port": "mechanical", "to_comp": "p", "to_port": "mechanical"}],
            energy_source_id="corriente_fluvial", operating_temp_c=40.0,
            outputs={"product_name": "Lámina Histórica"},
            tick=10, world_server=ws_long,
        )
        orig_tid = t_res["technology"]["tech_id"]
        ws_long.science.mark_technology_lost(orig_tid, reason="extincion_taller_guerra", tick=50, world_server=ws_long)

        ms_res = ws_long.multiscale.advance_compressed(ws_long, steps=6, scale="decade", seed=2026)
        new_lead = next(iter(ws_long.npcs.keys()))
        redisc = ws_long.science.rediscover_technology(
            orig_tid, new_lead, ws_long.npcs[new_lead]["current_location"],
            tick=ws_long.chronos.tick, world_server=ws_long,
        )
        soc_ov = ws_long.multi_society.get_overview()

        # 4. Prueba de acontecimiento causal (PFC §18.2): tormenta -> escasez -> ley -> crónica narrativa
        ws_ev = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
        ws_ev.city_market = CityResourceMarket(era_package=ws_ev.era_package)
        ws_ev.chronos.biome_weathers["granja"] = "tormenta"
        ws_ev.chronos.tick = 144
        ws_ev.city_market.commodities["harina"].total_stock = 1.0
        st_mk = ws_ev.step_market_with_climate_and_politics(city_market=ws_ev.city_market, elapsed_ticks=48)
        crisis_eid = st_mk.get("crisis_event_id")
        voters = [ws_ev.get_or_create_full_agent(n) for n in list(ws_ev.npcs.keys())[:7]]
        mot = ws_ev.governance.propose_contextual_motion(voters[0], ws_ev, ws_ev.city_market, current_tick=160, forced_type="EMERGENCY_SUBSIDY")
        ws_ev.governance.conduct_assembly_vote(mot, voters, ws_ev, ws_ev.city_market, current_tick=160)
        law_evs = ws_ev.world_history.query_events(event_type="political_law")
        chron_narr = ws_ev.historian.generate_global_chronicle(format_mode="narrative")
        event_proof_ok = bool(
            crisis_eid
            and law_evs
            and crisis_eid in law_evs[-1].causes
            and chron_narr.get("grounded_only_in_recorded_facts") is True
            and len(chron_narr.get("chapters", [])) >= 1
        )

        # 5. Invarianza de pausa/reanudación SQLite + Métricas PFC §18.1
        pfc_metrics = ws_long.historian.compute_pfc_history_metrics()
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, "v2_exp_roundtrip.db")
            store = SQLiteStateStore(db_path)
            store.save_world(ws_long, city_market=ws_long.city_market)
            ws_reloaded = WorldServer(enable_local_llm=False)
            ws_reloaded.city_market = CityResourceMarket()
            load_res = store.load_world(ws_reloaded, city_market=ws_reloaded.city_market)
            sqlite_invariant = bool(
                load_res.get("success")
                and ws_reloaded.chronos.calendar_year == ws_long.chronos.calendar_year
                and len(ws_reloaded.world_history.events) == len(ws_long.world_history.events)
                and len(ws_reloaded.multi_society.societies) == len(ws_long.multi_society.societies)
                and redisc["technology"]["tech_id"] in ws_reloaded.science.technologies
            )

        passed = bool(
            len(eras_checked) == 4
            and twin_diverged
            and event_proof_ok
            and pfc_metrics["biographical_coherence"]["contradictions_count"] == 0
            and pfc_metrics["causal_traceability"]["integrity_ok"] is True
            and ms_res["interval"]["births_count"] >= 5
            and ms_res["interval"]["deaths_count"] >= 5
            and redisc.get("success") is True
            and soc_ov["has_asynchronous_era_lag"] is True
            and sqlite_invariant
        )
        return {
            "experiment": "pdf2_multi_era_generations_suite",
            "passed": passed,
            "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
            "eras_checked": eras_checked,
            "twin_worlds_diverged": twin_diverged,
            "event_causal_proof_ok": event_proof_ok,
            "compressed_interval": ms_res["interval"],
            "rediscovery_success": bool(redisc.get("success")),
            "multi_society_era_spread": soc_ov["era_spread"],
            "multi_society_asynchronous_lag": soc_ov["has_asynchronous_era_lag"],
            "sqlite_pause_resume_invariant": sqlite_invariant,
            "history_metrics": ws_long.world_history.get_metrics(),
            "pfc_metrics": pfc_metrics,
        }

    @staticmethod
    def run_five_generation_emergent_simulation(era_id: str = "aethelgard_medieval", seed: int = 2026) -> Dict[str, Any]:
        """Simulación longitudinal emergente de 5 generaciones (125 años, PFC §17) con auditoría §18.1."""
        t0 = time.perf_counter()
        ws = WorldServer(enable_local_llm=False, era_id=era_id, demography_mode="realistic")
        ws.city_market = CityResourceMarket(era_package=ws.era_package)
        ms_res = ws.multiscale.advance_compressed(ws, steps=125, scale="year", enable_mortality=True, seed=seed)
        pfc = ws.historian.compute_pfc_history_metrics()
        chron = ws.historian.generate_global_chronicle(format_mode="narrative")
        passed = bool(
            ms_res.get("success")
            and ms_res["interval"]["births_count"] >= 10
            and ms_res["interval"]["deaths_count"] >= 10
            and pfc["biographical_coherence"]["contradictions_count"] == 0
            and pfc["causal_traceability"]["integrity_ok"] is True
            and pfc["generational_continuity"]["zero_auto_cloned_skills"] is True
            and pfc["cultural_and_institutional_evolution"]["reinterpretations_total"] >= 1
            and pfc["historical_diversity"]["multi_society_hybrid_techs"] >= 1
        )
        return {
            "experiment": "pfc_section17_five_generation_emergent_simulation",
            "era_id": era_id,
            "passed": passed,
            "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
            "interval": ms_res["interval"],
            "pfc_metrics": pfc,
            "narrative_chapters_count": len(chron.get("chapters", [])),
        }

    @classmethod
    def run_all_v2_experiments(cls) -> Dict[str, Any]:
        exp1 = cls.run_four_regime_science_comparison(sim_days=4)
        exp2 = cls.run_multi_era_and_generations_suite()
        return {
            "all_passed": bool(exp1["passed"] and exp2["passed"]),
            "experiments_passed": int(exp1["passed"]) + int(exp2["passed"]),
            "experiments_total": 2,
            "science_4_regimes": exp1,
            "multi_era_and_generations": exp2,
        }


if __name__ == "__main__":
    report = V2ComparativeExperimentSuite.run_all_v2_experiments()
    print(json.dumps(report, ensure_ascii=False, indent=2))
