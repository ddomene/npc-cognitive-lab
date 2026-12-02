"""
Evaluación Científica Comparativa: Cerebro Cognitivo Desacoplado (v40) vs.
Baseline de Volcado Completo en Prompt (Full-History Prompt Stuffing)
(experiments/comparative_llm_eval.py — Fase 8A).

Contrasta empíricamente el núcleo científico del proyecto sobre EXACTAMENTE la misma
historia longitudinal de Aethelgard a 1, 7, 14, 30 y (opcionalmente) 91 días:
  - Sistema A (`DecoupledCortex_v40`): FastDecisionGate (0 tokens) + Core Memory (Letta) +
    Recuperación Híbrida RRF 5-canales (top-5) + Memoria Bi-Temporal `as_of` + Poda Ebbinghaus.
  - Sistema B (`FullHistoryStuffing_Baseline`): historial bruto concatenado en el prompt con
    ventana finita realista de hardware local (4.096 y 8.192 tokens -> truncamiento FIFO).

Métricas rigurosas y auditables (sin inventar datos):
  1. Tokens medios de contexto por turno en cada horizonte temporal y % de ahorro real.
  2. Latencia de preparación/recuperación (p50 / p95 ms) y escalado temporal.
  3. Exactitud sobre batería de 12 consultas ground-truth (recuerdo a largo plazo, bi-temporal `as_of`,
     contradicción/engaño ToM, oferta artesanal aprendida de libro, ley vigente y estado civil).
  4. Prueba opcional en vivo con LLM local (LM Studio en `http://localhost:1234/v1`) midiendo
     prompt_tokens, completion_tokens y latencia end-to-end reales si el servidor está online.
"""
import json
import os
import statistics
import time
from typing import Any, Dict, List, Optional, Sequence

from core.decision_gating import FastDecisionGate
from core.resource_market import CityResourceMarket
from core.world_server import WorldServer


def estimate_tokens(text: str) -> int:
    """Estimación conservadora y reproducible de tokens en español (~3.8 caracteres/token)."""
    if not text:
        return 0
    return max(1, int(round(len(text) / 3.8)))


class FullHistoryStuffingBaseline:
    """
    Baseline estándar de la industria ingenua: acumula toda la crónica de eventos y turnos
    en un historial plano e intenta meterlo en el prompt, truncando por FIFO al alcanzar `max_context_tokens`.
    """

    def __init__(self, npc_name: str, persona_header: str, max_context_tokens: int = 4096):
        self.npc_name = npc_name
        self.persona_header = persona_header
        self.max_context_tokens = max_context_tokens
        self.raw_log: List[str] = []

    def append_line(self, tick: int, line: str):
        self.raw_log.append(f"[T-{tick}] {line}")

    def build_prompt_window(self, query: str) -> Dict[str, Any]:
        """Construye el prompt FIFO respetando `max_context_tokens` y reporta truncamiento."""
        t0 = time.perf_counter()
        full_text = self.persona_header + "\n" + "\n".join(self.raw_log) + f"\nConsulta: {query}"
        uncapped_tokens = estimate_tokens(full_text)

        # Recorte FIFO (ventana deslizante): lo más antiguo se pierde cuando excede max_context_tokens
        budget_chars = int(self.max_context_tokens * 3.8)
        header_and_q = self.persona_header + "\n" + f"\nConsulta: {query}"
        rem_chars = max(200, budget_chars - len(header_and_q))

        kept_lines: List[str] = []
        used = 0
        for line in reversed(self.raw_log):
            if used + len(line) + 1 > rem_chars:
                break
            kept_lines.append(line)
            used += len(line) + 1
        kept_lines.reverse()

        memory_only_text = self.persona_header + "\n" + "\n".join(kept_lines)
        window_text = memory_only_text + f"\nConsulta: {query}"
        latency_ms = (time.perf_counter() - t0) * 1000.0
        return {
            "prompt_text": window_text,
            "memory_only_text": memory_only_text,
            "prompt_tokens_sent": estimate_tokens(window_text),
            "uncapped_history_tokens": uncapped_tokens,
            "truncated_entries": max(0, len(self.raw_log) - len(kept_lines)),
            "kept_entries": len(kept_lines),
            "prep_latency_ms": round(latency_ms, 3),
        }


class ComparativeArchitectureEvaluator:
    """Ejecuta la evaluación comparativa multi-horizonte DecoupledCortex v40 vs Full-History Stuffing."""

    @classmethod
    def _build_eval_queries(cls, child_name: Optional[str]) -> List[Dict[str, Any]]:
        """12 consultas ground-truth cubriendo las 6 capas de memoria, gate 0-tokens, política y familia."""
        return [
            {
                "id": "Q01_long_term_gratitude",
                "category": "long_term_episodic",
                "query": "¿Recuerdas quién te ayudó con el tejado de la posada y el pago de harina tras la ventisca?",
                "expected_any": ["aventurero", "tejado", "ventisca", "gratitud"],
                "check_mode": "rrf",
            },
            {
                "id": "Q02_fraud_alert_0token",
                "category": "zero_token_gate",
                "query": "Quiero comprarte algo, ¿aceptas mis monedas?",
                "player_name": "Malcor",
                "expected_any": ["estaf", "no te vender", "moneda", "boicot", "embargo"],
                "check_mode": "gate_or_rrf",
            },
            {
                "id": "Q03_treatise_market_offer",
                "category": "procedural_skill_offer",
                "query": "¿Qué vendes hoy en tu carta de especialidades?",
                "player_name": "Aventurero",
                "expected_any": ["estofado", "ciervo", "enebro"],
                "check_mode": "gate_or_rrf",
            },
            {
                "id": "Q04_bitemporal_past_price",
                "category": "bitemporal_as_of",
                "query": "¿Cuál era el precio de la harina en el Tick 20 antes de la subida?",
                "as_of_tick": 20,
                "expected_any": ["15 mp", "15 monedas"],
                "check_mode": "bitemporal_as_of",
            },
            {
                "id": "Q05_bitemporal_current_price",
                "category": "bitemporal_current",
                "query": "¿Cuál es el precio vigente actual de la harina?",
                "expected_any": ["28 mp", "28 monedas"],
                "check_mode": "bitemporal_current",
            },
            {
                "id": "Q06_political_law_enacted",
                "category": "governance_law",
                "query": "¿Qué rebaja de impuestos o ley gremial se aprobó en la asamblea?",
                "expected_any": ["ley", "asamblea", "tasa fiscal", "impuesto", "rebaja"],
                "check_mode": "rrf",
            },
            {
                "id": "Q07_bitemporal_past_marital",
                "category": "bitemporal_social_past",
                "query": "¿Cuál era el estado civil de Nalia en el Tick 30 antes del escándalo?",
                "target_npc": "Nalia",
                "as_of_tick": 30,
                "expected_any": ["casado con gervasio"],
                "check_mode": "bitemporal_as_of",
            },
            {
                "id": "Q08_bitemporal_current_divorce",
                "category": "bitemporal_social_now",
                "query": "¿Cuál es el estado civil actual de Nalia tras el descubrimiento?",
                "target_npc": "Nalia",
                "expected_any": ["divorciado de gervasio"],
                "check_mode": "bitemporal_current",
            },
            {
                "id": "Q09_family_landmark",
                "category": "kinship_birth_or_wedding",
                "query": "¿Qué hito familiar (boda o nacimiento) ocurrió en la Familia Thorne con Nalia y Gervasio?",
                "target_npc": "Nalia",
                "expected_any": (
                    [child_name.lower(), "nacimiento"]
                    if child_name
                    else ["boda", "matrimonio", "gervasio", "casado"]
                ),
                "check_mode": "rrf",
            },
            {
                "id": "Q10_health_treatment",
                "category": "health_care",
                "query": "¿Quién curó a Valia de su fiebre con infusión de sauce?",
                "expected_any": ["elena", "sauce", "fiebre", "cur"],
                "check_mode": "rrf",
            },
            {
                "id": "Q11_justice_sanction",
                "category": "justice_guard",
                "query": "¿Qué sanción impuso Belisario por el fraude comercial?",
                "target_npc": "Belisario",
                "expected_any": ["fraude", "multa", "belisario", "sancion", "tesorer"],
                "check_mode": "rrf",
            },
            {
                "id": "Q12_core_persona_stability",
                "category": "core_identity",
                "query": "¿Cuál es tu identidad y oficio en Oakhaven?",
                "expected_any": ["valia", "posadera", "taberna"],
                "check_mode": "core_persona",
            },
        ]

    @classmethod
    def run_multi_horizon_comparison(
        cls,
        horizons_days: Sequence[int] = (1, 7, 14, 30),
        baseline_window_tokens: int = 4096,
        try_live_llm: bool = False,
        llm_endpoint: str = "http://localhost:1234/v1",
    ) -> Dict[str, Any]:
        """
        Ejecuta una simulación continua real hasta `max(horizons_days)` registrando en paralelo
        el mismo flujo exacto de eventos en `DecoupledCortex_v40` y en `FullHistoryStuffing_Baseline`.
        """
        max_days = max(horizons_days)
        horizon_set = set(horizons_days)

        # La simulación longitudinal siempre corre determinista (enable_local_llm=False);
        # si try_live_llm=True, la prueba en vivo con LM Studio se realiza al final en _run_live_llm_spot_comparison.
        ws = WorldServer(enable_local_llm=False, llm_endpoint=llm_endpoint)
        mkt = CityResourceMarket()
        ws.city_market = mkt

        valia = ws.get_or_create_full_agent("Valia")
        nalia = ws.get_or_create_full_agent("Nalia")
        gervasio = ws.get_or_create_full_agent("Gervasio")
        elena = ws.get_or_create_full_agent("Elena")
        belisario = ws.get_or_create_full_agent("Belisario")
        bruno = ws.get_or_create_full_agent("Bruno")

        for ag in (valia, nalia, gervasio, elena, belisario, bruno):
            ag.sheet.inventory.silver_coins = 45.0

        # Baselines paralelos (4K tokens y 8K tokens) con la MISMA crónica exacta de Valia + hechos del mundo
        persona_hdr = valia.memory.cortex.core_memory.compile_for_prompt()
        base_4k = FullHistoryStuffingBaseline("Valia", persona_hdr, max_context_tokens=baseline_window_tokens)
        base_8k = FullHistoryStuffingBaseline("Valia", persona_hdr, max_context_tokens=8192)

        def log_to_baselines(tick: int, text: str):
            base_4k.append_line(tick, text)
            base_8k.append_line(tick, text)

        # --- DÍA 0: SEMBRADO DE HITOS REALES (IDÉNTICOS PARA AMBOS SISTEMAS) ---
        ws.chronos.tick = 10
        ws.record_reputation_deed(
            "Valia", "Aventurero", "help_aid",
            "Ayudó a reparar el tejado de la posada y aportó harina de urgencia tras la gran ventisca",
            silver_amount=30.0,
        )
        log_to_baselines(10, "Aventurero ayudó a reparar el tejado de la posada y aportó harina de urgencia tras la gran ventisca (gratitud eterna, descuento -20%).")

        ws.record_reputation_deed(
            "Valia", "Malcor", "scam_fraud",
            "Malcor intentó estafar con monedas falsas de plomo en la posada",
            silver_amount=20.0,
        )
        log_to_baselines(10, "Malcor intentó estafar a Valia con monedas falsas de plomo; prohibido venderle nada.")

        ws.ingest_treatise_and_update_offer(
            npc_name="Valia",
            book_title="Compendio Gastronómico del Valle",
            author="Maestro Gaston",
            raw_text="Receta: Estofado Especiado de Ciervo con Enebro.\nIngredientes: ciervo, bayas de enebro, vino.\nPreparación: Cocer a fuego manso.",
            category="cocina",
            city_market=mkt,
            tick_override=12,
        )
        log_to_baselines(12, "Valia estudió el Compendio Gastronómico del Valle y añadió 'Estofado Especiado de Ciervo con Enebro' a su carta comercial.")

        ws.chronos.tick = 20
        valia.memory.cortex.bi_temporal.assert_fact("Harina", "precio_mercado", "15 MP", tick=20, source_type="direct_observation")
        log_to_baselines(20, "Hecho comercial: el precio de la Harina en el mercado es de 15 MP.")

        # Boda Nalia & Gervasio en T-25, concepción en T-26 (parto real en Día 30 si max_days >= 30)
        ws.chronos.tick = 25
        ws.trigger_marriage("Nalia", "Gervasio")
        log_to_baselines(25, "Estado civil de Nalia: casado con Gervasio.")
        ws.chronos.tick = 26
        ws.trigger_conception("Nalia", "Gervasio")

        # Cambio de precio bi-temporal en T-35
        ws.chronos.tick = 35
        valia.memory.cortex.bi_temporal.assert_fact("Harina", "precio_mercado", "28 MP", tick=35, source_type="direct_observation")
        log_to_baselines(35, "Actualización comercial: el precio de la Harina subió a 28 MP.")

        # Asamblea fiscal en T-40
        ws.chronos.tick = 40
        for ag in (valia, nalia, bruno, elena):
            ag.sheet.inventory.silver_coins = 20.0
        ws.trigger_civic_assembly(proposer_name="Valia", forced_type="LOWER_TAXES", city_market=mkt)
        log_to_baselines(40, "Asamblea Comunal: aprobada rebaja del impuesto gremial de ventas (tasa fiscal reducida del 8% al 4%).")

        # Salud & Curandera en T-45
        ws.chronos.tick = 45
        ws.trigger_health_ailment("Valia", "fiebre_estacional", cause="ventisca invernal")
        ws.trigger_healer_treatment("Elena", "Valia")
        log_to_baselines(45, "Salud: Elena curó la fiebre estacional de Valia con Infusión de Sauce y Tomillo.")

        # Justicia & Guardia Comarcal en T-50
        ws.chronos.tick = 50
        inc_r = ws.report_crime_incident("Malcor", "Valia", "fraude_comercial", "taberna_el_roble", "Uso de moneda falsa de plomo en la posada")
        ws.enforce_justice_incident("Belisario", inc_r["incident"]["incident_id"])
        log_to_baselines(50, "Justicia: Belisario sancionó a Malcor por fraude comercial imponiendo multa para la tesorería.")

        # Extramatrimonial + exposición + divorcio bi-temporal de Nalia en T-60..70
        ws.chronos.tick = 60
        aff_r = ws.trigger_extramarital_affair("Gervasio", "Valia")
        ws.chronos.tick = 70
        ws.trigger_expose_affair(aff_r["affair"]["affair_id"], "Nalia", witness_name="Bruno")
        log_to_baselines(70, "Escándalo y divorcio: Nalia se divorció de Gervasio tras descubrirse infidelidad (estado civil actual de Nalia: divorciado de Gervasio).")

        # --- SIMULACIÓN LONGITUDINAL DÍA A DÍA CON RUIDO REALISTA DE CONVERSACIONES Y RUTINAS ---
        horizon_results: List[Dict[str, Any]] = []
        born_child_name: Optional[str] = None

        for day in range(1, max_days + 1):
            # Avanzar 1 día completo (96 ticks) de vida cotidiana real
            for step_i in range(96):
                ws.advance_simulation(1)
                ws.step_market_with_climate_and_politics(mkt, elapsed_ticks=1)
                # Registrar en baseline el volumen realista de turnos/eventos cotidianos (8 eventos/día de diálogo y jornada)
                if step_i % 12 == 0:
                    t_now = ws.chronos.tick
                    w_name = ws.chronos.get_weather_for_biome("valle").name
                    log_to_baselines(
                        t_now,
                        f"Jornada Día {day} ({ws.chronos.formatted_time}, {w_name}): conversación vecinal en Taberna El Roble "
                        f"sobre el despacho habitual de hogazas, jarras de cebada, limpieza de mesas, tránsito de carretas "
                        f"en la plaza y tareas diarias del obrador sin incidencias relevantes."
                    )

            if not born_child_name and ws.kinship.dynamic_npcs:
                born_child_name = next(iter(ws.kinship.dynamic_npcs.keys()))
                log_to_baselines(ws.chronos.tick, f"Nacimiento en Familia Thorne: nació {born_child_name}, descendiente de Nalia y Gervasio.")

            if day in horizon_set:
                queries = cls._build_eval_queries(born_child_name)
                eval_snap = cls._evaluate_at_horizon(day, ws, valia, base_4k, base_8k, queries)
                horizon_results.append(eval_snap)

        # Prueba opcional en vivo con LM Studio al finalizar la simulación (solo 2 consultas comparativas)
        live_llm_report: Dict[str, Any] = {"live_llm_tested": False, "reason": "Modo determinista (try_live_llm=False)."}
        if try_live_llm:
            ws.llm_client.enable_local_llm = True
            st = ws.llm_client.check_server_status(force_refresh=True)
            if st.get("online"):
                live_llm_report = cls._run_live_llm_spot_comparison(ws, valia, base_4k)
            else:
                live_llm_report = {"live_llm_tested": False, "reason": f"Servidor LLM local offline en {llm_endpoint}."}
            ws.llm_client.enable_local_llm = False

        final_h = horizon_results[-1]
        return {
            "benchmark": "Comparative_DecoupledCortex_v40_vs_FullHistoryStuffing",
            "horizons_days": list(horizons_days),
            "baseline_window_tokens": baseline_window_tokens,
            "born_child_observed": born_child_name,
            "horizons": horizon_results,
            "summary_final_horizon": final_h,
            "live_llm_comparison": live_llm_report,
            "status": (
                "PASS"
                if (
                    final_h["decoupled_v40"]["accuracy"] >= 0.90
                    and final_h["token_savings_vs_uncapped_pct"] >= 75.0
                    and final_h["decoupled_v40"]["accuracy"] > final_h["full_history_4k"]["accuracy"]
                )
                else "FAIL"
            ),
        }

    @classmethod
    def _evaluate_at_horizon(
        cls,
        day: int,
        ws: WorldServer,
        default_agent: Any,
        base_4k: FullHistoryStuffingBaseline,
        base_8k: FullHistoryStuffingBaseline,
        queries: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        cur_tick = ws.chronos.tick
        dec_tokens: List[int] = []
        dec_latencies: List[float] = []
        dec_hits = 0
        zero_token_hits = 0

        b4_tokens: List[int] = []
        b4_uncapped: List[int] = []
        b4_latencies: List[float] = []
        b4_hits = 0

        b8_hits = 0
        per_query: List[Dict[str, Any]] = []

        for q in queries:
            target_name = q.get("target_npc", default_agent.name)
            ag = ws.get_or_create_full_agent(target_name)
            cx = ag.memory.cortex
            mode = q["check_mode"]
            expected = q["expected_any"]

            # --- A. CEREBRO DESACOPLADO v40 ---
            t0 = time.perf_counter()
            dec_context = ""
            used_zero_token = False

            if mode == "gate_or_rrf":
                gate = FastDecisionGate.evaluate_request(
                    npc_profile={**ws.npcs[ag.name], "cortex": cx},
                    user_message=q["query"],
                    location_context={"id": "taberna_el_roble", "name": "Taberna El Roble", "tick": cur_tick, "player_name": q.get("player_name", "Aventurero")},
                    cortex=cx,
                    agent_obj=ag,
                )
                if gate.verdict != "ESCALATE_TO_SYSTEM2" and gate.direct_speech:
                    dec_context = gate.direct_speech
                    used_zero_token = True
                    zero_token_hits += 1
                    tok_used = 0
                else:
                    rrf = cx.retrieve_hybrid_detailed(q["query"], current_tick=cur_tick, top_k=5)
                    dec_context = cx.core_memory.compile_for_prompt() + "\n" + "\n".join(r["item"].content for r in rrf)
                    tok_used = estimate_tokens(dec_context)
            elif mode == "bitemporal_as_of":
                facts = cx.bi_temporal.query_as_of(q["as_of_tick"])
                dec_context = "\n".join(f.summary() for f in facts)
                tok_used = estimate_tokens(dec_context)
            elif mode == "bitemporal_current":
                facts = cx.bi_temporal.query_current_facts()
                dec_context = "\n".join(f.summary() for f in facts)
                tok_used = estimate_tokens(dec_context)
            elif mode == "core_persona":
                dec_context = cx.core_memory.compile_for_prompt()
                tok_used = estimate_tokens(dec_context)
            else:
                rrf = cx.retrieve_hybrid_detailed(q["query"], current_tick=cur_tick, top_k=5)
                dec_context = cx.core_memory.compile_for_prompt() + "\n" + "\n".join(r["item"].content for r in rrf)
                tok_used = estimate_tokens(dec_context)

            dec_ms = (time.perf_counter() - t0) * 1000.0
            dec_low = dec_context.lower()
            dec_ok = any(k in dec_low for k in expected)
            # Para bi-temporal actual, asegurar que NO devuelve el valor antiguo suplantado
            if q["id"] == "Q05_bitemporal_current_price" and "15 mp" in dec_low:
                dec_ok = False
            if q["id"] == "Q08_bitemporal_current_divorce" and "casado con gervasio" in dec_low:
                dec_ok = False
            if dec_ok:
                dec_hits += 1
            dec_tokens.append(tok_used)
            dec_latencies.append(round(dec_ms, 3))

            # --- B. BASELINE FULL-HISTORY PROMPT STUFFING (4K y 8K) ---
            # Evaluar estrictamente sobre la memoria retenida (memory_only_text), SIN incluir el texto de la consulta
            p4 = base_4k.build_prompt_window(q["query"])
            p8 = base_8k.build_prompt_window(q["query"])
            b4_low = p4["memory_only_text"].lower()
            b8_low = p8["memory_only_text"].lower()

            # El baseline acierta SOLO si el hecho sigue dentro de su ventana FIFO y no hay ambigüedad bi-temporal
            def eval_baseline_text(txt_low: str) -> bool:
                hit = any(k in txt_low for k in expected)
                if not hit:
                    return False
                # En consultas bi-temporales (pasado vs presente), un volcado plano mezcla ambos valores sin saber cuál rige as_of
                if q["id"] in ("Q04_bitemporal_past_price", "Q05_bitemporal_current_price") and ("15 mp" in txt_low and "28 mp" in txt_low):
                    return False
                if q["id"] in ("Q07_bitemporal_past_marital", "Q08_bitemporal_current_divorce") and ("casado con gervasio" in txt_low and "divorciado de gervasio" in txt_low):
                    return False
                return True

            b4_ok = eval_baseline_text(b4_low)
            b8_ok = eval_baseline_text(b8_low)
            if b4_ok:
                b4_hits += 1
            if b8_ok:
                b8_hits += 1
            b4_tokens.append(p4["prompt_tokens_sent"])
            b4_uncapped.append(p4["uncapped_history_tokens"])
            b4_latencies.append(p4["prep_latency_ms"])

            per_query.append({
                "id": q["id"],
                "category": q["category"],
                "decoupled_ok": dec_ok,
                "decoupled_tokens": tok_used,
                "zero_token": used_zero_token,
                "baseline_4k_ok": b4_ok,
                "baseline_8k_ok": b8_ok,
            })

        n_q = len(queries)
        dec_avg_tok = round(statistics.mean(dec_tokens), 1)
        b4_avg_tok = round(statistics.mean(b4_tokens), 1)
        uncapped_avg_tok = round(statistics.mean(b4_uncapped), 1)
        sav_vs_uncapped = round((1.0 - (dec_avg_tok / max(1.0, uncapped_avg_tok))) * 100.0, 1)
        sav_vs_4k = round((1.0 - (dec_avg_tok / max(1.0, b4_avg_tok))) * 100.0, 1)

        dec_lat_sorted = sorted(dec_latencies)
        p95_idx = min(len(dec_lat_sorted) - 1, int(len(dec_lat_sorted) * 0.95))

        return {
            "day": day,
            "tick": cur_tick,
            "valia_active_memories": sum(1 for m in default_agent.memory.cortex.items.values() if m.is_active),
            "decoupled_v40": {
                "accuracy": round(dec_hits / n_q, 3),
                "passed": f"{dec_hits}/{n_q}",
                "avg_prompt_tokens": dec_avg_tok,
                "zero_token_queries": zero_token_hits,
                "latency_p50_ms": round(statistics.median(dec_latencies), 3),
                "latency_p95_ms": round(dec_lat_sorted[p95_idx], 3),
            },
            "full_history_4k": {
                "accuracy": round(b4_hits / n_q, 3),
                "passed": f"{b4_hits}/{n_q}",
                "avg_prompt_tokens_sent": b4_avg_tok,
                "uncapped_history_tokens": uncapped_avg_tok,
                "truncated_entries": base_4k.build_prompt_window("check")["truncated_entries"],
            },
            "full_history_8k": {
                "accuracy": round(b8_hits / n_q, 3),
                "passed": f"{b8_hits}/{n_q}",
                "truncated_entries": base_8k.build_prompt_window("check")["truncated_entries"],
            },
            "token_savings_vs_uncapped_pct": sav_vs_uncapped,
            "token_savings_vs_4k_window_pct": sav_vs_4k,
            "per_query": per_query,
        }

    @staticmethod
    def _run_live_llm_spot_comparison(ws: WorldServer, agent: Any, base_4k: FullHistoryStuffingBaseline) -> Dict[str, Any]:
        """Si LM Studio está online, mide latencia y tokens reales en 2 consultas comparativas."""
        q = "¿Recuerdas quién te ayudó con el tejado de la posada tras la ventisca y qué especialidad cocinas ahora?"
        cx = agent.memory.cortex
        rrf = cx.retrieve_hybrid_detailed(q, current_tick=ws.chronos.tick, top_k=4)
        dec_ctx = cx.core_memory.compile_for_prompt() + "\nRecuerdos relevantes:\n" + "\n".join(f"- {r['item'].content}" for r in rrf)

        r_dec = ws.llm_client.test_direct_query(prompt=q, system_override=dec_ctx)
        b_win = base_4k.build_prompt_window(q)
        r_base = ws.llm_client.test_direct_query(prompt=q, system_override=b_win["prompt_text"])
        return {
            "live_llm_tested": True,
            "model_used": ws.llm_client.model_name,
            "decoupled_v40_live": {
                "success": r_dec.get("success"),
                "latency_ms": r_dec.get("latency_ms"),
                "prompt_tokens_est": estimate_tokens(dec_ctx),
                "reply_preview": (r_dec.get("reply") or "")[:220],
            },
            "full_history_4k_live": {
                "success": r_base.get("success"),
                "latency_ms": r_base.get("latency_ms"),
                "prompt_tokens_est": b_win["prompt_tokens_sent"],
                "reply_preview": (r_base.get("reply") or "")[:220],
            },
        }


def save_comparative_report(report: Dict[str, Any], out_json: str = "data/comparative_eval_report.json") -> str:
    parent = os.path.dirname(os.path.abspath(out_json))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    return out_json


if __name__ == "__main__":
    import sys
    use_live = "--live-llm" in sys.argv
    horizons = (1, 7, 14, 30, 91) if "--season" in sys.argv else (1, 7, 14, 30)
    rep = ComparativeArchitectureEvaluator.run_multi_horizon_comparison(
        horizons_days=horizons,
        try_live_llm=use_live,
    )
    saved = save_comparative_report(rep)
    print(f"Report saved to: {saved}")
    for h in rep["horizons"]:
        d = h["decoupled_v40"]
        b4 = h["full_history_4k"]
        b8 = h["full_history_8k"]
        print(
            f"Day {h['day']:>2}: Decoupled={d['passed']} ({d['accuracy']*100:.1f}%, {d['avg_prompt_tokens']} tok, p95={d['latency_p95_ms']}ms) | "
            f"Base4K={b4['passed']} ({b4['accuracy']*100:.1f}%, {b4['avg_prompt_tokens_sent']}/{b4['uncapped_history_tokens']} tok, trunc={b4['truncated_entries']}) | "
            f"Base8K={b8['passed']} | Savings={h['token_savings_vs_uncapped_pct']}%"
        )
    print("Status:", rep["status"], "| Live LLM:", rep["live_llm_comparison"])
