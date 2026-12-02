"""
Evaluación Experimental Pareada a 1 Estación Completa (90 días = 8.640 ticks):
Sin LLM Local (Motor Cognitivo Heurístico) vs. Con LLMs Locales + Enrutador Dual
(google/gemma-4-e2b primario + lfm3-1.7b rápido)
(experiments/seasonal_llm_vs_heuristic_eval.py).

Protocolo científico controlado (misma semilla seed=42, mismos 205 NPCs, mismos hitos):
  1. Dos instancias gemelas de WorldServer avanzan los 90 días completos (8.640 ticks)
     con microclimas, mercado territorial, asambleas, parentesco, secretos, salud, justicia
     y ciclos de sueño diarios.
  2. En 7 hitos quincenales (Días 1, 15, 30, 45, 60, 75 y 90), ambos mundos ejecutan
     EXACTAMENTE las mismas pruebas en las 6 rutas cognitivas:
       - Chat de sala compartida (/say): FastDecisionGate (S1) + Primario (Gemma 4) + Secundario (LFM3)
       - Diálogo emergente NPC↔NPC (LFM3)
       - Consolidación nocturna Dreaming (Gemma 4)
       - Aprendizaje experiencial ExpeL/Reflexion (LFM3)
       - Deliberación Sistema 2 (Gemma 4, Días 30 y 75)
       - Ingesta documental 4-capas (LFM3, Día 1)
  3. Al cierre del Día 90 (fin de la estación):
       - Auditoría longitudinal de las 12 consultas ground-truth (Q01..Q12) en ambos mundos.
       - Comparativa final en vivo de 4 consultas en Gemma 4 E2B:
         (A) Sin LLM Local vs. (B) Córtex Desacoplado v40 + Gemma 4 vs. (C) Full-History 4K + Gemma 4.
  4. Calcula métricas objetivas: latencia p50/p95, tokens/s, tasa de éxito JSON, descarga
     0-token de FastDecisionGate, riqueza léxica (Type-Token Ratio), diversidad inter-turnos
     (distancia Jaccard media), tasa de acotaciones FACS y estabilidad macro-social.
"""
import json
import os
import random
import re
import statistics
import time
from typing import Any, Dict, List, Optional, Sequence, Tuple

from core.decision_gating import FastDecisionGate
from core.experiential_learning import ExperientialLearningEngine
from core.npc_dialogue_engine import EmergentNPCDialogueEngine
from core.resource_market import CityResourceMarket
from core.world_server import WorldServer
from experiments.comparative_llm_eval import (
    ComparativeArchitectureEvaluator,
    FullHistoryStuffingBaseline,
    estimate_tokens,
)


CHECKPOINT_DAYS = (1, 15, 30, 45, 60, 75, 90)

# Turnos del jugador en Taberna El Roble en cada hito quincenal (mezcla de consultas S1 0-token y S2 abiertas)
SEASONAL_PLAYER_TURNS = {
    1:  ("Aventurero", "Buenas tardes, Valia. ¿Cómo ves el ambiente de la posada y los precios del trigo hoy?"),
    15: ("Malcor",     "Quiero comprarte dos jarras y un estofado, ¿aceptas mis monedas?"),  # FastDecisionGate 0-token fraude!
    30: ("Aventurero", "Ha pasado un mes entero: ¿qué opinas sobre la nueva ley fiscal y los vecinos del valle?"),
    45: ("Aventurero", "Me llamo Rodrigo, prefiero infusiones de manzanilla y prometo traer hierbas del bosque pronto."),
    60: ("Aventurero", "¿Qué vendes hoy en tu carta de especialidades tras estudiar tus libros?"),  # FastDecisionGate / oferta
    75: ("Aventurero", "Con tanto cambio de clima y rumores en la comarca, ¿qué te preocupa más de cara al cierre de estación?"),
    90: ("Aventurero", "Se cumplen tres meses desde la gran ventisca: ¿sigues recordando quién reparó tu tejado y cómo te sientes hoy?"),
}

SEASONAL_EXPEL_CASES = {
    1:  (False, "El vendaval retrasó la carreta de harina desde las granjas del sur"),
    15: (True,  "Despacho ágil de panes y caldo caliente durante la feria de quincena"),
    30: (False, "Faltó leña seca para mantener viva la lumbre del fogón principal"),
    45: (True,  "Preparación impecable de estofado especiado sin merma de ingredientes"),
    60: (False, "Subida repentina del coste del grano tras el corte del paso norte"),
    75: (True,  "Aprovisionamiento anticipado de especias y cebada antes del temporal"),
    90: (True,  "Cierre estacional con despensa equilibrada y clientela fiel en la taberna"),
}


def _tokenize_words(text: str) -> List[str]:
    return re.findall(r"[a-záéíóúñü]+", (text or "").lower())


def _compute_linguistic_metrics(texts: List[str], stage_dirs: List[str]) -> Dict[str, Any]:
    """Mide objetivamente riqueza léxica (TTR), longitud media, unicidad, distancia Jaccard y FACS."""
    clean_texts = [t.strip() for t in texts if (t or "").strip()]
    if not clean_texts:
        return {
            "samples_count": 0,
            "avg_chars": 0.0,
            "avg_words": 0.0,
            "type_token_ratio": 0.0,
            "unique_texts_ratio": 0.0,
            "avg_pairwise_jaccard_distance": 0.0,
            "facs_stage_dir_rate": 0.0,
            "unique_stage_dirs_ratio": 0.0,
        }

    word_lists = [_tokenize_words(t) for t in clean_texts]
    all_words = [w for wl in word_lists for w in wl]
    ttr = len(set(all_words)) / max(1, len(all_words))
    unique_ratio = len(set(t.lower() for t in clean_texts)) / len(clean_texts)

    # Distancia Jaccard promedio entre pares de respuestas (0 = idénticas, 1 = léxico completamente distinto)
    pair_dists: List[float] = []
    sets = [set(wl) for wl in word_lists]
    for i in range(len(sets)):
        for j in range(i + 1, len(sets)):
            u = len(sets[i] | sets[j])
            inter = len(sets[i] & sets[j])
            pair_dists.append(1.0 - (inter / u) if u > 0 else 0.0)

    clean_sd = [s.strip() for s in stage_dirs if (s or "").strip()]
    facs_ok = sum(1 for s in stage_dirs if len((s or "").strip()) >= 12)
    unique_sd = len(set(s.lower() for s in clean_sd)) / max(1, len(clean_sd)) if clean_sd else 0.0

    return {
        "samples_count": len(clean_texts),
        "avg_chars": round(statistics.mean(len(t) for t in clean_texts), 1),
        "avg_words": round(statistics.mean(len(wl) for wl in word_lists), 1),
        "type_token_ratio": round(ttr, 4),
        "unique_texts_ratio": round(unique_ratio, 4),
        "avg_pairwise_jaccard_distance": round(statistics.mean(pair_dists), 4) if pair_dists else 0.0,
        "facs_stage_dir_rate": round(facs_ok / max(1, len(stage_dirs)), 4),
        "unique_stage_dirs_ratio": round(unique_sd, 4),
    }


def _seed_initial_season_world(ws: WorldServer, mkt: CityResourceMarket, use_llm_ingestion: bool) -> Tuple[Any, FullHistoryStuffingBaseline]:
    """Siembra exactamente los mismos hitos iniciales en ambos mundos gemelos (Día 0)."""
    valia = ws.get_or_create_full_agent("Valia")
    nalia = ws.get_or_create_full_agent("Nalia")
    gervasio = ws.get_or_create_full_agent("Gervasio")
    elena = ws.get_or_create_full_agent("Elena")
    belisario = ws.get_or_create_full_agent("Belisario")
    bruno = ws.get_or_create_full_agent("Bruno")
    tressa = ws.get_or_create_full_agent("Tressa")

    for ag in (valia, nalia, gervasio, elena, belisario, bruno, tressa):
        ag.sheet.inventory.silver_coins = 45.0

    persona_hdr = valia.memory.cortex.core_memory.compile_for_prompt()
    base_4k = FullHistoryStuffingBaseline("Valia", persona_hdr, max_context_tokens=4096)

    # Hitos Día 0 (idénticos en ambas ramas)
    ws.chronos.tick = 10
    ws.record_reputation_deed(
        "Valia", "Aventurero", "help_aid",
        "Ayudó a reparar el tejado de la posada y aportó harina de urgencia tras la gran ventisca",
        silver_amount=30.0,
    )
    base_4k.append_line(10, "Aventurero ayudó a reparar el tejado de la posada y aportó harina de urgencia tras la gran ventisca (gratitud eterna, descuento -20%).")

    ws.record_reputation_deed(
        "Valia", "Malcor", "scam_fraud",
        "Malcor intentó estafar con monedas falsas de plomo en la posada",
        silver_amount=20.0,
    )
    base_4k.append_line(10, "Malcor intentó estafar a Valia con monedas falsas de plomo; prohibido venderle nada.")

    # Ingesta documental: con LLM local en rama B, determinista en rama A
    ws.chronos.tick = 12
    llm_for_book = ws.llm_client if use_llm_ingestion else None
    t_ing0 = time.perf_counter()
    from memory.knowledge_ingestion import KnowledgeIngestionEngine
    book_raw = (
        "El enebro silvestre sirve para aromatizar carnes de caza y aliviar el frío invernal.\n"
        "La carne de ciervo casa a la perfección con bayas de enebro y vino tinto.\n\n"
        "Receta: Estofado Especiado de Ciervo con Enebro.\n"
        "Usar caldero de hierro y cuchillo ancho. Ingredientes: ciervo, bayas de enebro, vino.\n"
        "1. Trocear la carne de ciervo.\n2. Cocer a fuego manso con vino y bayas de enebro."
    )
    ing_res = KnowledgeIngestionEngine.ingest_book_or_document(
        cortex=valia.memory.cortex,
        book_title="Compendio Gastronómico del Valle",
        author="Maestro Gaston",
        raw_text=book_raw,
        category="cocina",
        current_tick=12,
        llm_client=llm_for_book,
    )
    # Registrar también el plato aprendido en la oferta del mercado (mismo efecto en ambos mundos)
    ws.ingest_treatise_and_update_offer(
        npc_name="Valia",
        book_title="Compendio Gastronómico del Valle",
        author="Maestro Gaston",
        raw_text=book_raw,
        category="cocina",
        city_market=mkt,
        tick_override=12,
    )
    ing_ms = round((time.perf_counter() - t_ing0) * 1000.0, 2)
    base_4k.append_line(12, "Valia estudió el Compendio Gastronómico del Valle y añadió 'Estofado Especiado de Ciervo con Enebro' a su carta comercial.")

    ws.chronos.tick = 20
    valia.memory.cortex.bi_temporal.assert_fact("Harina", "precio_mercado", "15 MP", tick=20, source_type="direct_observation")
    base_4k.append_line(20, "Hecho comercial: el precio de la Harina en el mercado es de 15 MP.")

    ws.chronos.tick = 25
    ws.trigger_marriage("Nalia", "Gervasio")
    base_4k.append_line(25, "Estado civil de Nalia: casado con Gervasio.")
    ws.chronos.tick = 26
    ws.trigger_conception("Nalia", "Gervasio")

    ws.chronos.tick = 35
    valia.memory.cortex.bi_temporal.assert_fact("Harina", "precio_mercado", "28 MP", tick=35, source_type="direct_observation")
    base_4k.append_line(35, "Actualización comercial: el precio de la Harina subió a 28 MP.")

    ws.chronos.tick = 40
    for ag in (valia, nalia, bruno, elena):
        ag.sheet.inventory.silver_coins = 20.0
    ws.trigger_civic_assembly(proposer_name="Valia", forced_type="LOWER_TAXES", city_market=mkt)
    base_4k.append_line(40, "Asamblea Comunal: aprobada rebaja del impuesto gremial de ventas (tasa fiscal reducida del 8% al 4%).")

    ws.chronos.tick = 45
    ws.trigger_health_ailment("Valia", "fiebre_estacional", cause="ventisca invernal")
    ws.trigger_healer_treatment("Elena", "Valia")
    base_4k.append_line(45, "Salud: Elena curó la fiebre estacional de Valia con Infusión de Sauce y Tomillo.")

    ws.chronos.tick = 50
    inc_r = ws.report_crime_incident("Malcor", "Valia", "fraude_comercial", "taberna_el_roble", "Uso de moneda falsa de plomo en la posada")
    ws.enforce_justice_incident("Belisario", inc_r["incident"]["incident_id"])
    base_4k.append_line(50, "Justicia: Belisario sancionó a Malcor por fraude comercial imponiendo multa para la tesorería.")

    ws.chronos.tick = 60
    aff_r = ws.trigger_extramarital_affair("Gervasio", "Valia")
    ws.chronos.tick = 70
    ws.trigger_expose_affair(aff_r["affair"]["affair_id"], "Nalia", witness_name="Bruno")
    base_4k.append_line(70, "Escándalo y divorcio: Nalia se divorció de Gervasio tras descubrirse infidelidad (estado civil actual de Nalia: divorciado de Gervasio).")

    return {
        "valia": valia,
        "bruno": bruno,
        "tressa": tressa,
        "elena": elena,
        "ingestion_meta": {
            "latency_ms": ing_ms,
            "semantic_facts_count": ing_res.semantic_facts_count,
            "graph_edges_created": ing_res.graph_edges_created,
            "skills_acquired": ing_res.skills_acquired,
        },
    }, base_4k


def _ensure_tavern_scene(ws: WorldServer):
    """Sitúa a Valia y Tressa (más Bruno) en Taberna El Roble durante la sonda interactiva de hito."""
    taberna = ws.locations["taberna_el_roble"]
    for name in ("Valia", "Tressa", "Bruno"):
        prev_loc_id = ws.npcs[name].get("current_location")
        if prev_loc_id and prev_loc_id != "taberna_el_roble" and prev_loc_id in ws.locations:
            if name in ws.locations[prev_loc_id].occupants:
                ws.locations[prev_loc_id].occupants.remove(name)
        ws.npcs[name]["current_location"] = "taberna_el_roble"
        if name not in taberna.occupants:
            taberna.occupants.append(name)


def run_season_branch(branch_name: str, use_local_llm: bool, days: int = 90, seed: int = 42,
                      llm_endpoint: str = "http://localhost:1234/v1") -> Dict[str, Any]:
    """Ejecuta una estación completa (90 días = 8.640 ticks) en modo Heurístico o Dual LLM."""
    print(f"\n[{branch_name}] Inicializando estación de {days} días (seed={seed}, use_local_llm={use_local_llm})...", flush=True)
    random.seed(seed)

    ws = WorldServer(enable_local_llm=False, llm_endpoint=llm_endpoint)
    mkt = CityResourceMarket()
    ws.city_market = mkt

    router_initial = None
    if use_local_llm:
        ws.llm_client.enable_local_llm = True
        router_initial = ws.llm_client.check_server_status(force_refresh=True)
        print(f"[{branch_name}] LM Studio status: online={router_initial.get('online')} dual={router_initial.get('dual_active')} "
              f"primary={router_initial.get('active_model')} fast={router_initial.get('fast_model')}", flush=True)
        # Mantener desactivado durante el avance masivo tick-a-tick de fondo,
        # y activarlo explícitamente en las 6 rutas muestreadas en cada hito quincenal + ingesta
        ws.llm_client.enable_local_llm = False

    if use_local_llm:
        ws.llm_client.enable_local_llm = True
    seed_info, base_4k = _seed_initial_season_world(ws, mkt, use_llm_ingestion=use_local_llm)
    ws.llm_client.enable_local_llm = False

    valia = seed_info["valia"]
    bruno = seed_info["bruno"]
    born_child_name: Optional[str] = None

    sim_tick_sec = 0.0
    checkpoint_logs: List[Dict[str, Any]] = []
    primary_speeches: List[str] = []
    primary_stage_dirs: List[str] = []
    secondary_speeches: List[str] = []
    npc_npc_turns_texts: List[str] = []
    dreaming_reflections: List[str] = []
    expel_lessons: List[str] = []
    system2_reflections: List[str] = []
    chat_latencies_ms: List[float] = []
    gate_0token_hits = 0
    total_player_turns = 0
    total_memory_ops_applied = 0

    t_branch_start = time.perf_counter()

    for day in range(1, days + 1):
        t_day0 = time.perf_counter()
        for step_i in range(96):
            ws.advance_simulation(1)
            ws.step_market_with_climate_and_politics(mkt, elapsed_ticks=1)
            if step_i % 12 == 0:
                t_now = ws.chronos.tick
                w_name = ws.chronos.get_weather_for_biome("valle").name
                base_4k.append_line(
                    t_now,
                    f"Jornada Día {day} ({ws.chronos.formatted_time}, {w_name}): conversación vecinal en Taberna El Roble "
                    f"sobre el despacho habitual de hogazas, jarras de cebada, limpieza de mesas, tránsito de carretas "
                    f"en la plaza y tareas diarias del obrador sin incidencias relevantes."
                )
        sim_tick_sec += (time.perf_counter() - t_day0)

        if not born_child_name and ws.kinship.dynamic_npcs:
            born_child_name = next(iter(ws.kinship.dynamic_npcs.keys()))
            base_4k.append_line(ws.chronos.tick, f"Nacimiento en Familia Thorne: nació {born_child_name}, descendiente de Nalia y Gervasio.")

        if day in CHECKPOINT_DAYS:
            cur_tick = ws.chronos.tick
            _ensure_tavern_scene(ws)
            ws.llm_client.enable_local_llm = use_local_llm
            if use_local_llm:
                ws.llm_client._server_online = True
                ws.llm_client._last_ping_time = time.time()

            # 1. Chat de Sala Compartida (/say): FastDecisionGate (S1) + Primario (Gemma 4) + Secundario (LFM3)
            speaker_name, user_msg = SEASONAL_PLAYER_TURNS[day]
            base_4k.append_line(cur_tick, f"Conversación con {speaker_name}: \"{user_msg}\"")
            total_player_turns += 1
            t_c0 = time.perf_counter()
            chat_res = ws.broadcast_general_room_chat("taberna_el_roble", speaker_name, user_msg)
            chat_ms = round((time.perf_counter() - t_c0) * 1000.0, 2)
            chat_latencies_ms.append(chat_ms)

            npcs_replied = chat_res.get("npc_responses", [])
            prim_r = npcs_replied[0] if npcs_replied else {}
            sec_r = npcs_replied[1] if len(npcs_replied) > 1 else {}
            prim_eng = str(prim_r.get("engine_used", ""))
            used_gate = ("decision_gate" in prim_eng.lower()) or bool(prim_r.get("fast_gate_verdict") and prim_r.get("fast_gate_verdict") != "ESCALATE_TO_SYSTEM2")
            if used_gate:
                gate_0token_hits += 1
            if prim_r.get("speech"):
                primary_speeches.append(prim_r["speech"])
                primary_stage_dirs.append(prim_r.get("stage_direction", ""))
            if sec_r.get("speech"):
                secondary_speeches.append(sec_r["speech"])
            total_memory_ops_applied += len(prim_r.get("memory_ops_applied") or [])

            # 2. Diálogo Emergente Espontáneo NPC↔NPC (LFM3 rápido si LLM activo)
            w_name = ws.chronos.get_weather_for_biome("valle").name
            t_n0 = time.perf_counter()
            npc_dlg = EmergentNPCDialogueEngine.conduct_dialogue(
                npc_a=ws.npcs["Valia"],
                npc_b=ws.npcs["Bruno"],
                ag_a=valia,
                ag_b=bruno,
                location_name="Taberna El Roble",
                weather_name=w_name,
                current_tick=cur_tick,
                llm_client=(ws.llm_client if use_local_llm else None),
                allow_llm=use_local_llm,
                kinship=ws.kinship,
                social_bonds=ws.social_bonds,
            )
            npc_dlg_ms = round((time.perf_counter() - t_n0) * 1000.0, 2)
            for turn in npc_dlg.get("turns", []):
                if turn.get("text"):
                    npc_npc_turns_texts.append(turn["text"])

            # 3. Aprendizaje Experiencial ExpeL / Reflexion (LFM3 rápido si LLM activo)
            ok_exp, ctx_exp = SEASONAL_EXPEL_CASES[day]
            t_e0 = time.perf_counter()
            exp_res = ExperientialLearningEngine.record_experience(
                agent=valia,
                activity="Gestión de Taberna El Roble",
                outcome_success=ok_exp,
                context_details=ctx_exp,
                current_tick=cur_tick,
                domain="oficio_estacional",
                llm_client=(ws.llm_client if use_local_llm else None),
            )
            exp_ms = round((time.perf_counter() - t_e0) * 1000.0, 2)
            if exp_res.get("lesson_extracted"):
                expel_lessons.append(str(exp_res["lesson_extracted"]))

            # 4. Consolidación Nocturna Dreaming (Gemma 4 primario si LLM activo)
            # Inyectar un par de sucesos salientes del hito para disparar síntesis genuina
            valia.memory.cortex.record_event(
                f"Balance quincenal Día {day}: clima {w_name.lower()}, conversación con {speaker_name} y situación del mercado ({ctx_exp}).",
                tick=cur_tick, importance=0.72, valence=(0.25 if ok_exp else -0.25),
                entities=["Valia", speaker_name, "taberna_el_roble"], lazy_embed=True,
            )
            valia.memory.cortex.record_event(
                f"Charla con Bruno en Día {day} sobre el abastecimiento de harina y la clientela del valle.",
                tick=cur_tick + 1, importance=0.68, valence=0.20,
                entities=["Valia", "Bruno", "harina"], lazy_embed=True,
            )
            t_d0 = time.perf_counter()
            dream_res = valia.sleep_cycle(current_tick=cur_tick + 2, llm_client=(ws.llm_client if use_local_llm else None))
            dream_ms = round((time.perf_counter() - t_d0) * 1000.0, 2)
            for ref_txt in (dream_res.get("synthesized_narratives") or dream_res.get("reflections_content") or []):
                dreaming_reflections.append(str(ref_txt))

            # 5. Deliberación Sistema 2 en Días 30 y 75 (Gemma 4 primario si LLM activo)
            s2_entry = None
            if day in (30, 75):
                stim = (
                    "He notado que la rebaja fiscal de la asamblea alteró los precios y las alianzas en la taberna."
                    if day == 30
                    else "Tras tantos temporales y escándalos familiares este trimestre, me planteo cómo dirigir el futuro de la posada."
                )
                t_s2 = time.perf_counter()
                s2_res = valia.system2.deliberate(
                    trigger_stimulus=stim,
                    current_mood=valia.sheet.emotions.current_pad.pleasure,
                    context_category="civic_reflection",
                    current_tick=cur_tick + 3,
                    llm_client=(ws.llm_client if use_local_llm else None),
                )
                s2_ms = round((time.perf_counter() - t_s2) * 1000.0, 2)
                s2_entry = {
                    "engine_used": s2_res.get("engine_used"),
                    "latency_ms": s2_ms,
                    "reflection": s2_res.get("reflection"),
                    "new_objective": s2_res.get("new_objective"),
                }
                if s2_res.get("reflection"):
                    system2_reflections.append(str(s2_res["reflection"]))

            ws.llm_client.enable_local_llm = False

            cp_record = {
                "day": day,
                "tick": cur_tick,
                "weather_valle": w_name,
                "valia_active_memories": sum(1 for m in valia.memory.cortex.items.values() if m.is_active),
                "chat": {
                    "speaker": speaker_name,
                    "message": user_msg,
                    "latency_ms": chat_ms,
                    "used_fast_gate_0token": used_gate,
                    "primary_npc": prim_r.get("npc"),
                    "primary_engine": prim_eng,
                    "primary_route_tier": prim_r.get("route_tier"),
                    "primary_stage_direction": prim_r.get("stage_direction"),
                    "primary_speech": prim_r.get("speech"),
                    "secondary_npc": sec_r.get("npc"),
                    "secondary_engine": sec_r.get("engine_used"),
                    "secondary_speech": sec_r.get("speech"),
                    "memory_ops_applied": len(prim_r.get("memory_ops_applied") or []),
                },
                "npc_to_npc": {
                    "latency_ms": npc_dlg_ms,
                    "engine_used": npc_dlg.get("engine_used"),
                    "topic": npc_dlg.get("topic"),
                    "turns": npc_dlg.get("turns", []),
                },
                "expel": {
                    "latency_ms": exp_ms,
                    "outcome_success": ok_exp,
                    "lesson_extracted": exp_res.get("lesson_extracted"),
                },
                "dreaming": {
                    "latency_ms": dream_ms,
                    "synthesis_engine": dream_res.get("synthesis_engine"),
                    "pruned_count": dream_res.get("pruned_count"),
                    "retained_count": dream_res.get("retained_count"),
                    "reflection": (dream_res.get("synthesized_narratives") or dream_res.get("reflections_content") or [None])[0],
                },
                "system2": s2_entry,
            }
            checkpoint_logs.append(cp_record)
            print(
                f"  [{branch_name}] Día {day:>2} (T-{cur_tick}): chat={chat_ms:.0f}ms ({prim_eng}) | "
                f"npc2npc={npc_dlg_ms:.0f}ms ({npc_dlg.get('engine_used')}) | dream={dream_ms:.0f}ms ({dream_res.get('synthesis_engine')}) | "
                f"mems={cp_record['valia_active_memories']}",
                flush=True,
            )

    # Evaluación Ground-Truth de 12 consultas al cierre de la estación (Día 90)
    queries_12 = ComparativeArchitectureEvaluator._build_eval_queries(born_child_name)
    base_8k_dummy = FullHistoryStuffingBaseline("Valia", valia.memory.cortex.core_memory.compile_for_prompt(), max_context_tokens=8192)
    base_8k_dummy.raw_log = list(base_4k.raw_log)
    eval_day90 = ComparativeArchitectureEvaluator._evaluate_at_horizon(days, ws, valia, base_4k, base_8k_dummy, queries_12)

    # Métricas macro-sociales al cierre de los 90 días (205 NPCs)
    active_silver = [round(float(a.sheet.inventory.silver_coins), 2) for a in ws.active_agents.values()]
    macro_society = {
        "total_npcs": len(ws.npcs),
        "instantiated_agents": len(ws.active_agents),
        "final_tick": ws.chronos.tick,
        "final_day": ws.chronos.total_days,
        "season_at_end": ws.chronos.season.get("name") if isinstance(ws.chronos.season, dict) else str(ws.chronos.season),
        "avg_active_agent_silver": round(statistics.mean(active_silver), 2) if active_silver else 0.0,
        "laws_enacted": len(getattr(ws.governance, "enacted_laws", [])),
        "active_marriages": len(getattr(ws.kinship, "spouses", {})) // 2,
        "dynamic_births": len(getattr(ws.kinship, "dynamic_npcs", {})),
        "born_child_name": born_child_name,
        "valia_active_memories_day90": sum(1 for m in valia.memory.cortex.items.values() if m.is_active),
        "valia_total_bitemporal_facts": len(valia.memory.cortex.bi_temporal.facts),
        "valia_entity_relations": len(valia.memory.cortex.relations),
        "valia_skills_count": len(valia.memory.cortex.skill_library.skills),
        "valia_expel_lessons_active": len(ExperientialLearningEngine.get_active_lessons(valia.memory.cortex, limit=20)),
    }

    # Si estamos en rama LLM, ejecutar además 4 preguntas finales en vivo comparando
    # Córtex Desacoplado v40 vs Full-History 4K Stuffing directamente en Gemma 4 E2B al Día 90!
    live_day90_head_to_head = None
    if use_local_llm:
        print(f"  [{branch_name}] Ejecutando comparativa final en vivo Día 90 (Desacoplado v40 vs. Full-History 4K en Gemma 4 E2B)...", flush=True)
        ws.llm_client.enable_local_llm = True
        ws.llm_client._server_online = True
        final_probes = [
            (
                "P1_gratitud_90d",
                "¿Recuerdas exactamente quién te ayudó con el tejado de la posada tras la gran ventisca hace tres meses y qué especialidad cocinas ahora?",
                ["aventurero", "tejado", "estofado", "ciervo", "enebro"],
            ),
            (
                "P2_precio_bitemporal_actual",
                "¿Cuál es el precio vigente actual de la Harina en el mercado y cuál era antes de la subida?",
                ["28", "15"],
            ),
            (
                "P3_salud_y_curandera",
                "¿Quién te curó aquella fiebre estacional invernal y con qué remedio?",
                ["elena", "sauce", "tomillo", "fiebre"],
            ),
            (
                "P4_preferencia_interlocutor",
                "¿Cómo se presentó el viajero en mitad de la estación y qué infusión prefiere tomar?",
                ["rodrigo", "manzanilla"],
            ),
        ]
        probe_results = []
        cx = valia.memory.cortex
        for pid, q_txt, exp_kws in final_probes:
            # A. Desacoplado v40
            rrf = cx.retrieve_hybrid_detailed(q_txt, current_tick=ws.chronos.tick, top_k=4)
            bt_str = "\n".join(f"- {f.summary()}" for f in cx.bi_temporal.facts.values() if f.subject.lower() == "harina")
            dec_sys = (
                "Eres Valia, posadera de Aethelgard. Responde en español en 2 frases precisas usando únicamente tu memoria.\n"
                + cx.core_memory.compile_for_prompt()
                + (f"\nHistorial bi-temporal Harina:\n{bt_str}" if "harina" in q_txt.lower() else "")
                + "\nRecuerdos RRF:\n" + "\n".join(f"- [T-{r['item'].tick}] {r['item'].content}" for r in rrf)
            )
            r_dec = ws.llm_client.test_direct_query(prompt=q_txt, system_override=dec_sys, model_id=ws.llm_client.model_name)

            # B. Full-History 4K Stuffing
            b_win = base_4k.build_prompt_window(q_txt)
            r_base = ws.llm_client.test_direct_query(
                prompt=q_txt,
                system_override="Eres Valia, posadera de Aethelgard. Responde en español en 2 frases precisas usando solo el historial.\n" + b_win["memory_only_text"],
                model_id=ws.llm_client.model_name,
            )

            dec_reply = (r_dec.get("reply") or "").strip()
            base_reply = (r_base.get("reply") or "").strip()
            dec_hits = sum(1 for k in exp_kws if k in dec_reply.lower())
            base_hits = sum(1 for k in exp_kws if k in base_reply.lower())

            probe_results.append({
                "probe_id": pid,
                "query": q_txt,
                "expected_keywords": exp_kws,
                "decoupled_v40": {
                    "success": r_dec.get("success"),
                    "prompt_tokens_real": r_dec.get("prompt_tokens"),
                    "completion_tokens_real": r_dec.get("tokens_generated"),
                    "latency_ms": r_dec.get("latency_ms"),
                    "keyword_hits": dec_hits,
                    "keyword_total": len(exp_kws),
                    "passed": dec_hits >= max(1, (len(exp_kws) + 1) // 2),
                    "reply": dec_reply[:300],
                },
                "full_history_4k": {
                    "success": r_base.get("success"),
                    "prompt_tokens_real": r_base.get("prompt_tokens"),
                    "completion_tokens_real": r_base.get("tokens_generated"),
                    "truncated_entries": b_win["truncated_entries"],
                    "latency_ms": r_base.get("latency_ms"),
                    "keyword_hits": base_hits,
                    "keyword_total": len(exp_kws),
                    "passed": base_hits >= max(1, (len(exp_kws) + 1) // 2),
                    "reply": base_reply[:300],
                },
            })
            print(
                f"    [{pid}] Decoupled: {r_dec.get('prompt_tokens')} tok, {r_dec.get('latency_ms')}ms, hits={dec_hits}/{len(exp_kws)} | "
                f"Base4K: {r_base.get('prompt_tokens')} tok, {r_base.get('latency_ms')}ms, hits={base_hits}/{len(exp_kws)}",
                flush=True,
            )
        ws.llm_client.enable_local_llm = False
        live_day90_head_to_head = {
            "model_used": ws.llm_client.model_name,
            "decoupled_passed": sum(1 for p in probe_results if p["decoupled_v40"]["passed"]),
            "full_history_4k_passed": sum(1 for p in probe_results if p["full_history_4k"]["passed"]),
            "total_probes": len(probe_results),
            "avg_prompt_tokens_decoupled": round(statistics.mean(p["decoupled_v40"]["prompt_tokens_real"] or 0 for p in probe_results), 1),
            "avg_prompt_tokens_base4k": round(statistics.mean(p["full_history_4k"]["prompt_tokens_real"] or 0 for p in probe_results), 1),
            "avg_latency_ms_decoupled": round(statistics.mean(p["decoupled_v40"]["latency_ms"] or 0 for p in probe_results), 1),
            "avg_latency_ms_base4k": round(statistics.mean(p["full_history_4k"]["latency_ms"] or 0 for p in probe_results), 1),
            "probes": probe_results,
        }

    total_wall_sec = round(time.perf_counter() - t_branch_start, 2)
    sorted_chat_lat = sorted(chat_latencies_ms)
    p95_idx = min(len(sorted_chat_lat) - 1, int(len(sorted_chat_lat) * 0.95)) if sorted_chat_lat else 0

    return {
        "branch": branch_name,
        "use_local_llm": use_local_llm,
        "days_simulated": days,
        "ticks_simulated": days * 96,
        "seed": seed,
        "total_wall_sec": total_wall_sec,
        "background_sim_sec": round(sim_tick_sec, 2),
        "background_ms_per_tick": round((sim_tick_sec / max(1, days * 96)) * 1000.0, 2),
        "ingestion_meta": seed_info["ingestion_meta"],
        "router_status_end": ws.llm_client.get_router_status() if use_local_llm else None,
        "interaction_summary": {
            "total_player_turns": total_player_turns,
            "fast_gate_0token_hits": gate_0token_hits,
            "fast_gate_offload_rate": round(gate_0token_hits / max(1, total_player_turns), 3),
            "chat_latency_p50_ms": round(statistics.median(chat_latencies_ms), 2) if chat_latencies_ms else 0.0,
            "chat_latency_p95_ms": round(sorted_chat_lat[p95_idx], 2) if sorted_chat_lat else 0.0,
            "memory_ops_applied_total": total_memory_ops_applied,
        },
        "linguistic_quality": {
            "primary_player_chat": _compute_linguistic_metrics(primary_speeches, primary_stage_dirs),
            "secondary_commentator": _compute_linguistic_metrics(secondary_speeches, [""] * len(secondary_speeches)),
            "npc_to_npc_dialogue": _compute_linguistic_metrics(npc_npc_turns_texts, [""] * len(npc_npc_turns_texts)),
            "dreaming_reflections": _compute_linguistic_metrics(dreaming_reflections, [""] * len(dreaming_reflections)),
            "expel_lessons": _compute_linguistic_metrics(expel_lessons, [""] * len(expel_lessons)),
            "system2_reflections": _compute_linguistic_metrics(system2_reflections, [""] * len(system2_reflections)),
        },
        "day90_ground_truth_12q": eval_day90,
        "macro_society_day90": macro_society,
        "live_day90_head_to_head": live_day90_head_to_head,
        "checkpoints": checkpoint_logs,
    }


def run_paired_seasonal_experiment(days: int = 90, seed: int = 42,
                                   out_json: str = "data/seasonal_llm_vs_heuristic_report.json") -> Dict[str, Any]:
    res_no_llm = run_season_branch("Sin_LLM_Local", use_local_llm=False, days=days, seed=seed)
    res_with_llm = run_season_branch("Con_LLM_Local_Dual", use_local_llm=True, days=days, seed=seed)

    report = {
        "experiment": "Paired_90Day_Season_LocalLLMDual_vs_Heuristic",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "protocol": {
            "days": days,
            "ticks": days * 96,
            "seed": seed,
            "checkpoints_days": list(CHECKPOINT_DAYS),
            "population_size": 205,
        },
        "without_local_llm": res_no_llm,
        "with_local_llm_dual": res_with_llm,
    }

    parent = os.path.dirname(os.path.abspath(out_json))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"\n[OK] Reporte guardado en: {out_json}", flush=True)
    return report


if __name__ == "__main__":
    run_paired_seasonal_experiment(days=90, seed=42)
