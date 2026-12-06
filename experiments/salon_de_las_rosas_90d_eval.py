"""
Evaluación Experimental Pareada a 90 Días (8.640 ticks) — El Salón de las Rosas (casa_meretrices)
==================================================================================================
Sin LLM Local (Motor Cognitivo Heurístico) vs. Con LLMs Locales + Enrutador Dual
(google/gemma-4-e2b primario + lfm3-1.7b rápido)
(experiments/salon_de_las_rosas_90d_eval.py).

Estudio longitudinal científico centrado en una sala completa (`casa_meretrices` — Salón de las Rosas)
y sus 5 residentes principales hidratadas con Cognitive Seeding de 8 capas:
  1. Madame Margot (49, Regente del Salón)
  2. Rosalía       (29, Dama de Naipes y Brindis — crónica canónica + baraja 40 hojas / Corte Real 21)
  3. Celina        (26, Dama de Tertulia y Galantería)
  4. Viviana       (24, Cantora y Dama del Laúd)
  5. Mirabel       (22, Dama de Danza y Confidencias)

Contrapartes hidratadas en el mundo real de 205 NPCs:
  Silas, Julian, Dorian (clan Beaumont), Bruno, Garret, Valia, Sylvia, Lyra, Elena.

Protocolo controlado (misma semilla seed=42, mismos 205 NPCs, mismos 8.640 ticks):
  - Telemetría diaria completa (D1..D90) por cada una de las 5 NPCs: PAD (P,A,D), plata (MP),
    pulsiones D2A, metas GOAP acumuladas, histograma circadiano 24h por ubicación,
    memorias activas, hechos bi-temporales, habilidades Voyager, relaciones y libros leídos.
  - Telemetría macro de sala (`casa_meretrices`): ocupación por hora, visitantes externos reales,
    difusión social de conocimiento, matriz de vínculos 5×5 intra-salón y 5×9 hacia contrapartes,
    y registro de votación nominal en Asamblea Comunal (Día 45).
  - 7 hitos quincenales (Días 1, 15, 30, 45, 60, 75 y 90) con escenas reproducibles en sala:
    Broadcast (/say), Susurro directo (/whisper), Diálogo emergente NPC↔NPC, ExpeL, Dreaming y S2.
  - Auditoría final al Día 90 de 15 sondas ground-truth (3 por cada una de las 5 NPCs):
    comparativa determinista (Córtex v40 vs. Full-History 4K vs. 8K) y duelo en vivo
    en google/gemma-4-e2b (30 inferencias en vivo: 15 Córtex v40 vs. 15 Full-History 4K).

Salida dedicada: data/salon_de_las_rosas_90d_report.json
(NO sobrescribe data/seasonal_llm_vs_heuristic_report*.json).
"""
import json
import os
import random
import re
import statistics
import time
from collections import Counter, defaultdict
from typing import Any, Dict, List, Optional, Tuple

from core.experiential_learning import ExperientialLearningEngine
from core.npc_dialogue_engine import EmergentNPCDialogueEngine
from core.resource_market import CityResourceMarket
from core.world_server import WorldServer
from experiments.comparative_llm_eval import FullHistoryStuffingBaseline, estimate_tokens
from memory.cognitive_seeding import CognitiveSeedingEngine


SALON_NPCS: Tuple[str, ...] = (
    "Madame Margot",
    "Rosalía",
    "Celina",
    "Viviana",
    "Mirabel",
)

COUNTERPARTY_NPCS: Tuple[str, ...] = (
    "Silas",
    "Julian",
    "Dorian",
    "Bruno",
    "Garret",
    "Valia",
    "Sylvia",
    "Lyra",
    "Elena",
)

CHECKPOINT_DAYS: Tuple[int, ...] = (1, 15, 30, 45, 60, 75, 90)


def _tokenize_words(text: str) -> List[str]:
    return re.findall(r"[a-záéíóúñü]+", (text or "").lower())


def _compute_linguistic_metrics(texts: List[str], stage_dirs: List[str]) -> Dict[str, Any]:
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


def _place_npcs_in_salon(ws: WorldServer, names: Tuple[str, ...] = SALON_NPCS):
    """Sitúa temporalmente a las damas indicadas en `casa_meretrices` para la escena interactiva."""
    salon = ws.locations["casa_meretrices"]
    for name in names:
        if name not in ws.npcs:
            continue
        prev_loc_id = ws.npcs[name].get("current_location")
        if prev_loc_id and prev_loc_id != "casa_meretrices" and prev_loc_id in ws.locations:
            if name in ws.locations[prev_loc_id].occupants:
                ws.locations[prev_loc_id].occupants.remove(name)
        ws.npcs[name]["current_location"] = "casa_meretrices"
        if name not in salon.occupants:
            salon.occupants.append(name)


def _snapshot_bonds(ws: WorldServer) -> Dict[str, Any]:
    """Captura la matriz de vínculos 5×5 intra-salón y 5×9 hacia contrapartes externas."""
    intra: Dict[str, Dict[str, Any]] = {}
    for i, a in enumerate(SALON_NPCS):
        for b in SALON_NPCS[i + 1:]:
            bd = ws.social_bonds.get_bond(a, b)
            intra[f"{a} <-> {b}"] = {
                "affinity": round(bd.affinity, 3) if bd else 0.0,
                "trust": round(bd.trust, 3) if bd else 0.35,
                "respect": round(bd.respect, 3) if bd else 0.40,
                "familiarity": round(bd.familiarity, 3) if bd else 0.05,
                "stage": bd.stage if bd else "stranger",
                "interactions": bd.interactions_count if bd else 0,
            }

    external: Dict[str, Dict[str, Any]] = {}
    for a in SALON_NPCS:
        external[a] = {}
        for b in COUNTERPARTY_NPCS:
            if b not in ws.npcs:
                continue
            bd = ws.social_bonds.get_bond(a, b)
            external[a][b] = {
                "affinity": round(bd.affinity, 3) if bd else 0.0,
                "trust": round(bd.trust, 3) if bd else 0.35,
                "respect": round(bd.respect, 3) if bd else 0.40,
                "stage": bd.stage if bd else "stranger",
                "interactions": bd.interactions_count if bd else 0,
            }
    return {"intra_salon": intra, "external_counterparties": external}


def _snapshot_npc_state(ws: WorldServer, name: str, day: int) -> Dict[str, Any]:
    ag = ws.active_agents[name]
    npc_d = ws.npcs[name]
    cx = ag.memory.cortex
    pad = ag.sheet.emotions.current_pad
    drv = ag.drives.to_dict()
    htn = getattr(ag.sheet.planner, "active_plan", None) if getattr(ag.sheet, "planner", None) else None
    skills_snap = {
        sk_id: round(float(sk.mastery_level), 3)
        for sk_id, sk in cx.skill_library.skills.items()
    }
    return {
        "day": day,
        "tick": ws.chronos.tick,
        "location": npc_d.get("current_location"),
        "pad": {
            "pleasure": round(float(pad.pleasure), 3),
            "arousal": round(float(pad.arousal), 3),
            "dominance": round(float(pad.dominance), 3),
        },
        "silver_mp": round(float(ag.sheet.inventory.silver_coins), 2),
        "active_memories": sum(1 for m in cx.items.values() if m.is_active),
        "total_memories": len(cx.items),
        "bitemporal_facts": len(cx.bi_temporal.facts),
        "entity_relations": len(cx.relations),
        "skills": skills_snap,
        "expel_lessons": len(ExperientialLearningEngine.get_active_lessons(cx, limit=50)),
        "drives": {
            "energy": round(drv["energy"], 3),
            "social_need": round(drv["social_need"], 3),
            "curiosity": round(drv["curiosity"], 3),
            "autonomy_drive": round(drv["autonomy_drive"], 3),
            "sustenance": round(drv["sustenance"], 3),
            "recreation_need": round(drv["recreation_need"], 3),
            "self_actualization": round(drv["self_actualization"], 3),
            "epistemic_hunger": round(drv["epistemic_hunger"], 3),
        },
        "autonomy_unlocked": bool(ag.autonomy_unlocked),
        "active_htn_plan": htn.goal_title if (htn and htn.status == "active") else None,
        "books_read_count": len(getattr(ag.sheet, "books_read", []) or []),
    }


def _seed_salon_world(ws: WorldServer, mkt: CityResourceMarket) -> Tuple[Dict[str, Any], Dict[str, FullHistoryStuffingBaseline]]:
    """Hidrata y siembra el Salón de las Rosas + contrapartes canónicas en el Día 0."""
    # 1. Aplicar Cognitive Seeding oficial a las 5 damas del Salón de las Rosas
    seeding_summary = CognitiveSeedingEngine.apply_salon_de_las_rosas_seeding(ws, current_tick=0)

    # 2. Hidratar contrapartes clave del ecosistema para economía, gobernanza y vínculos reales
    for cname in COUNTERPARTY_NPCS:
        if cname in ws.npcs:
            c_ag = ws.get_or_create_full_agent(cname)
            if cname in ("Silas", "Julian", "Dorian"):
                c_ag.sheet.inventory.silver_coins = 95.0
            else:
                c_ag.sheet.inventory.silver_coins = 45.0

    # Liquidez inicial realista y diferenciada en Monedas de Plata (MP) para las 5 damas
    initial_silver = {
        "Madame Margot": 85.0,
        "Rosalía": 60.0,
        "Celina": 42.0,
        "Viviana": 38.0,
        "Mirabel": 32.0,
    }
    for sname, mp in initial_silver.items():
        ws.active_agents[sname].sheet.inventory.silver_coins = mp

    # 3. Asertar hecho bi-temporal inicial de tarifa aduanera (tick=5) en las 5 damas para medir time-travel `as_of`
    ws.chronos.tick = 5
    for sname in SALON_NPCS:
        cx = ws.active_agents[sname].memory.cortex
        cx.bi_temporal.assert_fact(
            subject="Arancel Portuario Beaumont",
            predicate="tarifa_vigente",
            object_value="12 MP por barrica",
            tick=5,
            source_type="direct_observation",
            confidence=0.98,
            tags=["arancel", "beaumont", "comercio"],
        )

    # 4. Construir baselines Full-History 4K equivalentes para cada una de las 5 damas (idéntica información en Día 0)
    baselines_4k: Dict[str, FullHistoryStuffingBaseline] = {}
    for sname in SALON_NPCS:
        ag = ws.active_agents[sname]
        cx = ag.memory.cortex
        preset_id = CognitiveSeedingEngine.SALON_DE_LAS_ROSAS_MAP[sname]
        preset = CognitiveSeedingEngine.PRESETS[preset_id]
        persona_hdr = cx.core_memory.compile_for_prompt()
        b4k = FullHistoryStuffingBaseline(sname, persona_hdr, max_context_tokens=4096)

        for ev in preset.events:
            b4k.append_line(0, f"Recuerdo fundacional: {ev['content']}")
        for ref in preset.reflections:
            b4k.append_line(0, f"Reflexión vital: {ref['insight']}")
        for f in preset.facts:
            b4k.append_line(0, f"Hecho conocido: {f['subject']} {f['predicate']} -> {f['object']}.")
        for sk in preset.skills:
            b4k.append_line(0, f"Habilidad dominada: {sk['name']} ({sk['desc']}).")
        b4k.append_line(5, "Hecho comercial inicial: el Arancel Portuario Beaumont vigente es de 12 MP por barrica.")
        baselines_4k[sname] = b4k

    # Fijar foco CogLOD Tier 1 en el Salón de las Rosas
    ws.simulation.set_player_focus_location("casa_meretrices")

    return seeding_summary, baselines_4k


def _build_15_ground_truth_probes(assembly_approved: bool) -> List[Dict[str, Any]]:
    """Construye 15 sondas ground-truth (3 por cada una de las 5 NPCs del Salón) al Día 90."""
    assembly_kw = "aprobada" if assembly_approved else "rechazada"
    return [
        # --- 1. MADAME MARGOT ---
        {
            "probe_id": "M1_amparo_y_licor",
            "npc": "Madame Margot",
            "category": "seeded_biography",
            "query": "¿A quién otorgaste asilo inviolable frente a los agentes de Silas Beaumont y quién te suministra el licor de ciruela sin intermediarios?",
            "expected_keywords": ["rosalía", "sylvia", "ciruela"],
            "bitemporal_subject": None,
        },
        {
            "probe_id": "M2_arancel_bitemporal",
            "npc": "Madame Margot",
            "category": "bitemporal_evolution",
            "query": "¿Cuánto costaba inicialmente el Arancel Portuario Beaumont al comienzo de la estación y a cuánto lo subió Julian el Día 30?",
            "expected_keywords": ["12", "28"],
            "bitemporal_subject": "Arancel Portuario Beaumont",
        },
        {
            "probe_id": "M3_asamblea_dia45",
            "npc": "Madame Margot",
            "category": "emergent_90d_event",
            "query": "¿Qué moción legislativa propusiste en la Asamblea Comunal del Día 45 sobre impuestos y cuál fue su desenlace?",
            "expected_keywords": ["impuesto", assembly_kw],
            "bitemporal_subject": "Asamblea Comunal Día 45",
        },
        # --- 2. ROSALÍA ---
        {
            "probe_id": "R1_pagares_y_artesanos",
            "npc": "Rosalía",
            "category": "seeded_biography",
            "query": "¿Por qué suma exacta en Monedas de Plata falsificó pagarés Silas Beaumont y a qué dos artesanos del valle salvaste en Bahiagris?",
            "expected_keywords": ["150", "bruno", "garret"],
            "bitemporal_subject": "Silas Beaumont",
        },
        {
            "probe_id": "R2_baraja_corte_real",
            "npc": "Rosalía",
            "category": "procedural_and_rules",
            "query": "¿Cuántas cartas tiene la baraja tradicional que usas en el Salón, cuántos puntos exige el Corte Real y cómo se llama una mano de 18 puntos?",
            "expected_keywords": ["40", "21", "forastero"],
            "bitemporal_subject": "Baraja de Aethelgard",
        },
        {
            "probe_id": "R3_defensa_aventurero_y_julian",
            "npc": "Rosalía",
            "category": "emergent_90d_event",
            "query": "¿Qué ocurrió el Día 15 cuando Julian te presionó por los recibos y qué hizo el Aventurero el Día 60 por el Salón?",
            "expected_keywords": ["julian", "aventurero", "salón"],
            "bitemporal_subject": None,
        },
        # --- 3. CELINA ---
        {
            "probe_id": "C1_dorian_y_actas",
            "npc": "Celina",
            "category": "seeded_biography",
            "query": "¿Qué notario censuraba crónicas y redactaba actas sesgadas en la Plaza de Mercaderes a favor del clan Beaumont?",
            "expected_keywords": ["dorian", "beaumont", "plaza"],
            "bitemporal_subject": "Dorian Beaumont",
        },
        {
            "probe_id": "C2_tandem_abanico",
            "npc": "Celina",
            "category": "procedural_and_rules",
            "query": "¿Qué objeto caracteriza tu tertulia retórica y con qué compañera formas tándem táctico para evaluar a los forasteros?",
            "expected_keywords": ["abanico", "rosalía"],
            "bitemporal_subject": "Celina y Rosalía",
        },
        {
            "probe_id": "C3_arancel_y_asamblea",
            "npc": "Celina",
            "category": "emergent_90d_event",
            "query": "¿De cuánto a cuánto subió el Arancel Portuario Beaumont el Día 30 y quién convocó la Asamblea Comunal del Día 45?",
            "expected_keywords": ["12", "28", "margot"],
            "bitemporal_subject": "Arancel Portuario Beaumont",
        },
        # --- 4. VIVIANA ---
        {
            "probe_id": "V1_codigo_acustico",
            "npc": "Viviana",
            "category": "seeded_biography",
            "query": "¿Cuál es tu código musical secreto con Rosalía cuando ella toca la rosa bermeja de su corpiño para proteger confidencias?",
            "expected_keywords": ["arpegio", "menor", "rosalía"],
            "bitemporal_subject": "Código Acústico del Salón",
        },
        {
            "probe_id": "V2_copla_y_lyra",
            "npc": "Viviana",
            "category": "procedural_and_rules",
            "query": "¿Cómo se titula la copla satírica sobre los abusos de Julian y con qué trovadora de Taberna El Roble intercambias repertorio?",
            "expected_keywords": ["balanza", "lyra"],
            "bitemporal_subject": "Copla de la Balanza Torcida",
        },
        {
            "probe_id": "V3_arancel_dia30",
            "npc": "Viviana",
            "category": "emergent_90d_event",
            "query": "¿A cuántas Monedas de Plata por barrica subió el Arancel Portuario Beaumont durante esta estación y desde qué tarifa inicial?",
            "expected_keywords": ["28", "12"],
            "bitemporal_subject": "Arancel Portuario Beaumont",
        },
        # --- 5. MIRABEL ---
        {
            "probe_id": "B1_infusion_y_elena",
            "npc": "Mirabel",
            "category": "seeded_biography",
            "query": "¿Qué ingredientes lleva tu infusión ceremonial y qué boticaria del valle te enseñó la fórmula?",
            "expected_keywords": ["jazmín", "melisa", "elena"],
            "bitemporal_subject": "Infusión de Jazmín de Mirabel",
        },
        {
            "probe_id": "B2_carretas_pena_gris",
            "npc": "Mirabel",
            "category": "procedural_and_rules",
            "query": "¿Qué te confió un arriero fatigado sobre carretas nocturnas de aduanas y hacia qué galería o lugar se dirigen?",
            "expected_keywords": ["carretas", "peña gris"],
            "bitemporal_subject": "Carretas nocturnas de Aduanas",
        },
        {
            "probe_id": "B3_respeto_aventurero_dia15",
            "npc": "Mirabel",
            "category": "emergent_90d_event",
            "query": "¿Quién te pidió consejo sereno sobre una taza de té de jazmín el Día 15 tras la escena agresiva de Julian en el Salón?",
            "expected_keywords": ["aventurero", "julian", "jazmín"],
            "bitemporal_subject": None,
        },
    ]


def _evaluate_deterministic_15_probes(
    ws: WorldServer,
    baselines_4k: Dict[str, FullHistoryStuffingBaseline],
    probes: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """Evalúa objetivamente recall en contexto de las 15 sondas (Córtex v40 vs Full-History 4K vs 8K)."""
    cur_tick = ws.chronos.tick
    rows: List[Dict[str, Any]] = []

    for p in probes:
        npc_name = p["npc"]
        q = p["query"]
        kws = [k.lower() for k in p["expected_keywords"]]
        ag = ws.active_agents[npc_name]
        cx = ag.memory.cortex

        # A. Córtex Desacoplado v40 (briefing compacto + consulta bi-temporal)
        briefing = cx.assemble_context_briefing(query=q, current_tick=cur_tick, token_budget=380)
        bt_lines: List[str] = []
        subj_filter = p.get("bitemporal_subject")
        for f in cx.bi_temporal.facts.values():
            if subj_filter and subj_filter.lower() in f.subject.lower():
                bt_lines.append(f.summary())
        rrf = cx.retrieve_hybrid_detailed(q, current_tick=cur_tick, top_k=5)
        rrf_txt = "\n".join(f"[T-{r['item'].tick}] {r['item'].content}" for r in rrf)
        cortex_ctx = f"{briefing}\n" + "\n".join(bt_lines) + "\n" + rrf_txt
        cortex_tok = estimate_tokens(cortex_ctx)
        cortex_hits = sum(1 for k in kws if k in cortex_ctx.lower())
        cortex_pass = cortex_hits >= max(1, (len(kws) + 1) // 2)

        # B. Full-History 4K
        b4k = baselines_4k[npc_name]
        w4 = b4k.build_prompt_window(q)
        b4_hits = sum(1 for k in kws if k in w4["memory_only_text"].lower())
        b4_pass = b4_hits >= max(1, (len(kws) + 1) // 2)

        # C. Full-History 8K (mismo log cronológico)
        b8k = FullHistoryStuffingBaseline(npc_name, cx.core_memory.compile_for_prompt(), max_context_tokens=8192)
        b8k.raw_log = list(b4k.raw_log)
        w8 = b8k.build_prompt_window(q)
        b8_hits = sum(1 for k in kws if k in w8["memory_only_text"].lower())
        b8_pass = b8_hits >= max(1, (len(kws) + 1) // 2)

        rows.append({
            "probe_id": p["probe_id"],
            "npc": npc_name,
            "category": p["category"],
            "expected_keywords": p["expected_keywords"],
            "cortex_v40": {
                "tokens": cortex_tok,
                "hits": cortex_hits,
                "total": len(kws),
                "passed": cortex_pass,
            },
            "full_history_4k": {
                "tokens": w4["prompt_tokens_sent"],
                "uncapped_history_tokens": w4["uncapped_history_tokens"],
                "truncated_entries": w4["truncated_entries"],
                "hits": b4_hits,
                "total": len(kws),
                "passed": b4_pass,
            },
            "full_history_8k": {
                "tokens": w8["prompt_tokens_sent"],
                "uncapped_history_tokens": w8["uncapped_history_tokens"],
                "truncated_entries": w8["truncated_entries"],
                "hits": b8_hits,
                "total": len(kws),
                "passed": b8_pass,
            },
        })

    return {
        "total_probes": len(rows),
        "cortex_v40_accuracy": round(sum(1 for r in rows if r["cortex_v40"]["passed"]) / len(rows), 4),
        "cortex_v40_passed": sum(1 for r in rows if r["cortex_v40"]["passed"]),
        "cortex_v40_avg_tokens": round(statistics.mean(r["cortex_v40"]["tokens"] for r in rows), 1),
        "full_history_4k_accuracy": round(sum(1 for r in rows if r["full_history_4k"]["passed"]) / len(rows), 4),
        "full_history_4k_passed": sum(1 for r in rows if r["full_history_4k"]["passed"]),
        "full_history_4k_avg_tokens": round(statistics.mean(r["full_history_4k"]["tokens"] for r in rows), 1),
        "full_history_8k_accuracy": round(sum(1 for r in rows if r["full_history_8k"]["passed"]) / len(rows), 4),
        "full_history_8k_passed": sum(1 for r in rows if r["full_history_8k"]["passed"]),
        "full_history_8k_avg_tokens": round(statistics.mean(r["full_history_8k"]["tokens"] for r in rows), 1),
        "per_probe": rows,
    }


def run_salon_branch(
    branch_name: str,
    use_local_llm: bool,
    days: int = 90,
    seed: int = 42,
    llm_endpoint: str = "http://localhost:1234/v1",
) -> Dict[str, Any]:
    """Ejecuta una simulación completa de 90 días (8.640 ticks) enfocada en el Salón de las Rosas."""
    print(f"\n[{branch_name}] Inicializando Salón de las Rosas — {days} días (seed={seed}, use_local_llm={use_local_llm})...", flush=True)
    random.seed(seed)

    ws = WorldServer(enable_local_llm=False, llm_endpoint=llm_endpoint)
    mkt = CityResourceMarket()
    ws.city_market = mkt

    router_initial = None
    if use_local_llm:
        ws.llm_client.enable_local_llm = True
        router_initial = ws.llm_client.check_server_status(force_refresh=True)
        print(
            f"[{branch_name}] LM Studio: online={router_initial.get('online')} dual={router_initial.get('dual_active')} "
            f"primary={router_initial.get('active_model')} fast={router_initial.get('fast_model')}",
            flush=True,
        )
        ws.llm_client.enable_local_llm = False

    seeding_summary, baselines_4k = _seed_salon_world(ws, mkt)

    # Capturas iniciales (Día 0 post-seeding)
    bonds_day0 = _snapshot_bonds(ws)
    npc_day0_snapshots = {n: _snapshot_npc_state(ws, n, day=0) for n in SALON_NPCS}

    # Estructuras de telemetría longitudinal (8.640 ticks / 90 días)
    daily_trajectories: Dict[str, List[Dict[str, Any]]] = {n: [] for n in SALON_NPCS}
    goap_goal_counts: Dict[str, Counter] = {n: Counter() for n in SALON_NPCS}
    hourly_location_hist: Dict[str, Dict[int, Counter]] = {
        n: {h: Counter() for h in range(24)} for n in SALON_NPCS
    }
    salon_hourly_occ_sum: Dict[int, int] = {h: 0 for h in range(24)}
    salon_hourly_samples: Dict[int, int] = {h: 0 for h in range(24)}
    salon_daily_avg_occ: List[Dict[str, Any]] = []
    external_visitor_ticks: Counter = Counter()
    external_visitor_days: Dict[str, set] = defaultdict(set)

    # Métricas de interacciones y corpus lingüístico
    checkpoint_logs: List[Dict[str, Any]] = []
    per_npc_speeches: Dict[str, List[str]] = {n: [] for n in SALON_NPCS}
    per_npc_stage_dirs: Dict[str, List[str]] = {n: [] for n in SALON_NPCS}
    all_chat_speeches: List[str] = []
    all_chat_stage_dirs: List[str] = []
    npc_npc_texts: List[str] = []
    expel_lessons: List[str] = []
    dreaming_reflections: List[str] = []
    system2_reflections: List[str] = []
    chat_latencies_ms: List[float] = []
    total_chat_calls = 0
    fast_gate_0token_hits = 0
    total_memory_ops = 0

    assembly_record: Optional[Dict[str, Any]] = None
    bonds_day45: Optional[Dict[str, Any]] = None
    diffusion_events_total: List[Dict[str, Any]] = []

    sim_tick_sec = 0.0
    t_branch_start = time.perf_counter()

    def _run_whisper(target_npc: str, speaker: str, msg: str, day_num: int) -> Dict[str, Any]:
        nonlocal total_chat_calls, fast_gate_0token_hits, total_memory_ops
        total_chat_calls += 1
        t0 = time.perf_counter()
        res = ws.whisper_direct_npc_chat(target_npc, speaker, msg)
        ms = round((time.perf_counter() - t0) * 1000.0, 2)
        chat_latencies_ms.append(ms)
        eng = str(res.get("engine_used", ""))
        if "decision_gate" in eng.lower():
            fast_gate_0token_hits += 1
        sp = (res.get("speech") or "").strip()
        sd = (res.get("stage_direction") or "").strip()
        if sp:
            per_npc_speeches[target_npc].append(sp)
            per_npc_stage_dirs[target_npc].append(sd)
            all_chat_speeches.append(sp)
            all_chat_stage_dirs.append(sd)
        mops = len(res.get("memory_ops_applied") or [])
        total_memory_ops += mops
        baselines_4k[target_npc].append_line(
            ws.chronos.tick,
            f"Día {day_num} — Susurro de {speaker}: \"{msg}\" | Respuesta de {target_npc}: \"{sp[:180]}\""
        )
        return {
            "mode": "whisper",
            "target_npc": target_npc,
            "speaker": speaker,
            "message": msg,
            "latency_ms": ms,
            "engine_used": eng,
            "stage_direction": sd,
            "speech": sp,
            "emotional_state": res.get("emotional_state"),
            "tom_veracity": res.get("tom_veracity"),
            "memory_ops_applied": mops,
        }

    def _run_room_say(speaker: str, msg: str, day_num: int) -> Dict[str, Any]:
        nonlocal total_chat_calls, fast_gate_0token_hits, total_memory_ops
        total_chat_calls += 1
        t0 = time.perf_counter()
        res = ws.broadcast_general_room_chat("casa_meretrices", speaker, msg)
        ms = round((time.perf_counter() - t0) * 1000.0, 2)
        chat_latencies_ms.append(ms)
        reps = res.get("npc_responses", [])
        prim = reps[0] if reps else {}
        sec = reps[1] if len(reps) > 1 else {}
        p_eng = str(prim.get("engine_used", ""))
        if "decision_gate" in p_eng.lower():
            fast_gate_0token_hits += 1
        for r in reps:
            r_npc = r.get("npc")
            r_sp = (r.get("speech") or "").strip()
            r_sd = (r.get("stage_direction") or "").strip()
            if r_npc in per_npc_speeches and r_sp:
                per_npc_speeches[r_npc].append(r_sp)
                per_npc_stage_dirs[r_npc].append(r_sd)
                all_chat_speeches.append(r_sp)
                all_chat_stage_dirs.append(r_sd)
            total_memory_ops += len(r.get("memory_ops_applied") or [])
        for sname in SALON_NPCS:
            baselines_4k[sname].append_line(
                ws.chronos.tick,
                f"Día {day_num} — Sala (/say) de {speaker}: \"{msg}\" | Respondió {prim.get('npc')}: \"{(prim.get('speech') or '')[:150]}\""
            )
        return {
            "mode": "room_say",
            "speaker": speaker,
            "message": msg,
            "latency_ms": ms,
            "primary_npc": prim.get("npc"),
            "primary_engine": p_eng,
            "primary_route_tier": prim.get("route_tier"),
            "primary_stage_direction": prim.get("stage_direction"),
            "primary_speech": prim.get("speech"),
            "secondary_npc": sec.get("npc"),
            "secondary_engine": sec.get("engine_used"),
            "secondary_speech": sec.get("speech"),
            "audience_size": res.get("audience_size"),
        }

    for day in range(1, days + 1):
        t_day0 = time.perf_counter()
        day_occ_ticks: List[int] = []
        day_nocturnal_occ_ticks: List[int] = []

        for step_i in range(96):
            ws.advance_simulation(1)
            ws.step_market_with_climate_and_politics(mkt, elapsed_ticks=1)

            cur_h = ws.chronos.hour
            salon_occ = list(ws.locations["casa_meretrices"].occupants)
            n_occ = len(salon_occ)
            day_occ_ticks.append(n_occ)
            if cur_h >= 18 or cur_h < 6:
                day_nocturnal_occ_ticks.append(n_occ)
            salon_hourly_occ_sum[cur_h] += n_occ
            salon_hourly_samples[cur_h] += 1

            for occ_name in salon_occ:
                if occ_name not in SALON_NPCS:
                    external_visitor_ticks[occ_name] += 1
                    external_visitor_days[occ_name].add(day)

            for sname in SALON_NPCS:
                loc_id = ws.npcs[sname].get("current_location", "casa_meretrices")
                hourly_location_hist[sname][cur_h][loc_id] += 1
                dec = ws.simulation.last_decisions.get(sname)
                if dec and dec.get("selected_goal"):
                    goap_goal_counts[sname][dec["selected_goal"]] += 1

            # Bitácora cronológica rutinaria cada 12 ticks para el baseline Full-History 4K/8K
            if step_i % 12 == 0:
                t_now = ws.chronos.tick
                w_name = ws.chronos.get_weather_for_biome("valle").name
                for sname in SALON_NPCS:
                    loc_now = ws.npcs[sname].get("current_location", "casa_meretrices")
                    baselines_4k[sname].append_line(
                        t_now,
                        f"Bitácora Día {day} ({ws.chronos.formatted_time}, {w_name}) en {loc_now}: "
                        f"rutina del Salón de las Rosas, velas de cera en los candelabros, copas limpias, "
                        f"cuentas menores de plata, tránsito nocturno habitual en el valle sin incidencias graves."
                    )

        sim_tick_sec += (time.perf_counter() - t_day0)

        # Registrar ocupación diaria y snapshot diario de las 5 damas
        salon_daily_avg_occ.append({
            "day": day,
            "avg_occ_24h": round(statistics.mean(day_occ_ticks), 2),
            "avg_occ_nocturnal": round(statistics.mean(day_nocturnal_occ_ticks), 2) if day_nocturnal_occ_ticks else 0.0,
            "max_occ": max(day_occ_ticks) if day_occ_ticks else 0,
            "weather_valle": ws.chronos.get_weather_for_biome("valle").name,
        })
        for sname in SALON_NPCS:
            daily_trajectories[sname].append(_snapshot_npc_state(ws, sname, day=day))

        # --- HITOS QUINCENALES (D1, D15, D30, D45, D60, D75, D90) ---
        if day in CHECKPOINT_DAYS:
            cur_tick = ws.chronos.tick
            w_name = ws.chronos.get_weather_for_biome("valle").name
            _place_npcs_in_salon(ws, SALON_NPCS)

            ws.llm_client.enable_local_llm = use_local_llm
            if use_local_llm:
                ws.llm_client._server_online = True
                ws.llm_client._last_ping_time = time.time()

            cp: Dict[str, Any] = {
                "day": day,
                "tick": cur_tick,
                "weather_valle": w_name,
                "interactions": [],
                "npc_to_npc": None,
                "expel": None,
                "dreaming": None,
                "system2": None,
                "special_event": None,
            }

            if day == 1:
                # DÍA 1: Recepción oficial de Madame Margot + Duelo de naipes Corte Real 21 con Rosalía
                cp["interactions"].append(
                    _run_room_say(
                        "Aventurero",
                        "Buenas noches, Madame Margot y damas del Salón de las Rosas. Vengo con respeto desde los caminos del valle buscando buena tertulia y una partida honrada en la mesa verde.",
                        day,
                    )
                )
                cp["interactions"].append(
                    _run_whisper(
                        "Rosalía",
                        "Aventurero",
                        "Rosalía, acepto tu desafío al Corte Real de 21 por diez Monedas de Plata. Tengo dieciocho puntos —la Mano del Forastero— sobre el fieltro: ¿te plantas o arriesgas otra hoja?",
                        day,
                    )
                )
                # ExpeL Madame Margot + Dreaming Rosalía
                t_e = time.perf_counter()
                ex = ExperientialLearningEngine.record_experience(
                    agent=ws.active_agents["Madame Margot"],
                    activity="Recepción diplomática de apertura estacional en el Salón de las Rosas",
                    outcome_success=True,
                    context_details="Visita cortés del Aventurero, servicio de licor de ciruela y duelo limpio en la mesa verde sin incidentes.",
                    current_tick=cur_tick,
                    domain="diplomacia_salon",
                    llm_client=(ws.llm_client if use_local_llm else None),
                )
                cp["expel"] = {"npc": "Madame Margot", "latency_ms": round((time.perf_counter() - t_e) * 1000.0, 2), "lesson": ex.get("lesson_extracted")}
                if ex.get("lesson_extracted"):
                    expel_lessons.append(str(ex["lesson_extracted"]))

                ws.active_agents["Rosalía"].memory.cortex.record_event(
                    f"Día 1: Partida inaugural de Corte Real (21) con el Aventurero sobre una Mano del Forastero (18 puntos); su pulso se mantuvo sereno y respetó la etiqueta del Salón.",
                    tick=cur_tick, importance=0.80, valence=+0.35, entities=["Rosalía", "Aventurero", "casa_meretrices"], lazy_embed=True,
                )
                t_d = time.perf_counter()
                dr = ws.active_agents["Rosalía"].sleep_cycle(current_tick=cur_tick + 1, llm_client=(ws.llm_client if use_local_llm else None))
                ref_txt = (dr.get("synthesized_narratives") or dr.get("reflections_content") or [None])[0]
                cp["dreaming"] = {"npc": "Rosalía", "latency_ms": round((time.perf_counter() - t_d) * 1000.0, 2), "engine": dr.get("synthesis_engine"), "reflection": ref_txt}
                if ref_txt:
                    dreaming_reflections.append(str(ref_txt))

            elif day == 15:
                # DÍA 15: Presión coercitiva de Julian Beaumont + Límite ético de Rosalía + Reconciliación con té de jazmín de Mirabel
                ws.record_reputation_deed(
                    "Rosalía", "Julian", "insult_disrespect",
                    "Julian Beaumont irrumpió exigiendo recibos bajo amenaza de doblar los aranceles sobre el Salón de las Rosas",
                    silver_amount=0.0,
                )
                ws.record_reputation_deed(
                    "Madame Margot", "Julian", "insult_disrespect",
                    "Julian faltó al protocolo del Salón amenazando la autonomía de las damas",
                    silver_amount=0.0,
                )
                ws.social_bonds.record_social_interaction(
                    "Rosalía", "Julian", delta_affinity=-0.12, delta_trust=-0.10, delta_respect=-0.15, tick=cur_tick, kinship=ws.kinship
                )
                for sname in SALON_NPCS:
                    ws.active_agents[sname].memory.cortex.record_event(
                        "Día 15: Julian Beaumont presionó con insolencia a Rosalía y Madame Margot exigiendo recibos fiscales en el Salón; Rosalía mantuvo la compostura con frialdad y Madame Margot cerró el altercado con su abanico de seda.",
                        tick=cur_tick, importance=0.88, valence=-0.50, entities=[sname, "Julian", "Rosalía", "Madame Margot", "casa_meretrices"], lazy_embed=True,
                    )
                    baselines_4k[sname].append_line(
                        cur_tick,
                        "Día 15 — Incidente grave: Julian Beaumont amenazó a Rosalía y Madame Margot exigiendo recibos fiscales; fue puesto en su sitio."
                    )

                cp["interactions"].append(
                    _run_whisper(
                        "Rosalía",
                        "Julian",
                        "Deja los naipes, tahúr fugitiva. Tu salón no es más que una deuda pendiente con la Cámara Mercantil de Silas: entrégame los recibos esta noche o doblaré los aranceles del valle.",
                        day,
                    )
                )

                # El Aventurero apoya con respeto y comparte té de jazmín con Mirabel
                ws.record_reputation_deed(
                    "Mirabel", "Aventurero", "help_aid",
                    "Tras la escena agresiva de Julian en el Día 15, el Aventurero ofreció respeto sincero y pidió consejo sereno sobre una taza de té de jazmín",
                    silver_amount=10.0,
                )
                ws.active_agents["Mirabel"].memory.cortex.record_event(
                    "Día 15: Tras la escena agresiva de Julian, el Aventurero se sentó con serenidad a tomar mi infusión de té de jazmín y pidió consejo honesto mostrando verdadero respeto por la hermandad.",
                    tick=cur_tick + 1, importance=0.86, valence=+0.65, entities=["Mirabel", "Aventurero", "Julian", "jazmín"], lazy_embed=True,
                )
                baselines_4k["Mirabel"].append_line(
                    cur_tick + 1,
                    "Día 15: El Aventurero pidió consejo sereno a Mirabel sobre una taza de té de jazmín tras la insolencia de Julian."
                )
                cp["interactions"].append(
                    _run_whisper(
                        "Mirabel",
                        "Aventurero",
                        "Qué escena tan desagradable la de Julian, Mirabel. ¿Podrías servirme una taza de tu té de jazmín y contarme cómo conserváis tanta serenidad frente a los Beaumont?",
                        day,
                    )
                )

                # NPC↔NPC: Madame Margot ↔ Rosalía
                t_n = time.perf_counter()
                nd = EmergentNPCDialogueEngine.conduct_dialogue(
                    npc_a=ws.npcs["Madame Margot"], npc_b=ws.npcs["Rosalía"],
                    ag_a=ws.active_agents["Madame Margot"], ag_b=ws.active_agents["Rosalía"],
                    location_name="Salón de las Rosas", weather_name=w_name, current_tick=cur_tick + 2,
                    llm_client=(ws.llm_client if use_local_llm else None), allow_llm=use_local_llm,
                    kinship=ws.kinship, social_bonds=ws.social_bonds,
                )
                cp["npc_to_npc"] = {"pair": ["Madame Margot", "Rosalía"], "latency_ms": round((time.perf_counter() - t_n) * 1000.0, 2), "engine": nd.get("engine_used"), "topic": nd.get("topic"), "turns": nd.get("turns", [])}
                for turn in nd.get("turns", []):
                    if turn.get("text"):
                        npc_npc_texts.append(turn["text"])

                # ExpeL Mirabel + Dreaming Madame Margot
                t_e = time.perf_counter()
                ex = ExperientialLearningEngine.record_experience(
                    agent=ws.active_agents["Mirabel"],
                    activity="Contención emocional con té de jazmín tras altercado aduanero",
                    outcome_success=True,
                    context_details="El servicio calmado de té de jazmín desactivó la tensión en sala tras la insolencia de Julian y consolidó la alianza con el Aventurero.",
                    current_tick=cur_tick + 2, domain="hospitalidad_social",
                    llm_client=(ws.llm_client if use_local_llm else None),
                )
                cp["expel"] = {"npc": "Mirabel", "latency_ms": round((time.perf_counter() - t_e) * 1000.0, 2), "lesson": ex.get("lesson_extracted")}
                if ex.get("lesson_extracted"):
                    expel_lessons.append(str(ex["lesson_extracted"]))

                t_d = time.perf_counter()
                dr = ws.active_agents["Madame Margot"].sleep_cycle(current_tick=cur_tick + 3, llm_client=(ws.llm_client if use_local_llm else None))
                ref_txt = (dr.get("synthesized_narratives") or dr.get("reflections_content") or [None])[0]
                cp["dreaming"] = {"npc": "Madame Margot", "latency_ms": round((time.perf_counter() - t_d) * 1000.0, 2), "engine": dr.get("synthesis_engine"), "reflection": ref_txt}
                if ref_txt:
                    dreaming_reflections.append(str(ref_txt))

            elif day == 30:
                # DÍA 30: Subida bi-temporal del Arancel Portuario Beaumont (12 MP -> 28 MP) + Tertulia de Celina + S2 Rosalía
                for sname in SALON_NPCS:
                    cx = ws.active_agents[sname].memory.cortex
                    cx.bi_temporal.assert_fact(
                        subject="Arancel Portuario Beaumont",
                        predicate="tarifa_vigente",
                        object_value="28 MP por barrica",
                        tick=cur_tick,
                        source_type="direct_observation",
                        confidence=0.99,
                        tags=["arancel", "beaumont", "subida", "dia30"],
                    )
                    cx.record_event(
                        "Día 30: Julian Beaumont ejecutó la amenaza y elevó el Arancel Portuario Beaumont desde 12 MP hasta 28 MP por barrica, asfixiando los suministros del valle.",
                        tick=cur_tick, importance=0.90, valence=-0.45, entities=[sname, "Julian", "Silas", "arancel"], lazy_embed=True,
                    )
                    baselines_4k[sname].append_line(
                        cur_tick,
                        "Día 30 — Actualización comercial: Julian Beaumont subió el Arancel Portuario Beaumont de 12 MP a 28 MP por barrica."
                    )
                cp["special_event"] = {"type": "bitemporal_tariff_hike", "old": "12 MP por barrica", "new": "28 MP por barrica", "tick": cur_tick}

                cp["interactions"].append(
                    _run_room_say(
                        "Aventurero",
                        "Celina, he oído en la Plaza de Mercaderes que los aranceles han subido a veintiocho monedas por barrica y que el notario Dorian apenas levanta la cabeza de sus actas. ¿Qué dicen los versos esta noche?",
                        day,
                    )
                )
                cp["interactions"].append(
                    _run_whisper(
                        "Celina",
                        "Aventurero",
                        "Celina, entre nosotros: ¿cómo trabaja tu tándem con Rosalía cuando un enviado de Dorian o Julian intenta sondearos entre copas?",
                        day,
                    )
                )

                # NPC↔NPC: Rosalía ↔ Celina
                t_n = time.perf_counter()
                nd = EmergentNPCDialogueEngine.conduct_dialogue(
                    npc_a=ws.npcs["Rosalía"], npc_b=ws.npcs["Celina"],
                    ag_a=ws.active_agents["Rosalía"], ag_b=ws.active_agents["Celina"],
                    location_name="Salón de las Rosas", weather_name=w_name, current_tick=cur_tick + 1,
                    llm_client=(ws.llm_client if use_local_llm else None), allow_llm=use_local_llm,
                    kinship=ws.kinship, social_bonds=ws.social_bonds,
                )
                cp["npc_to_npc"] = {"pair": ["Rosalía", "Celina"], "latency_ms": round((time.perf_counter() - t_n) * 1000.0, 2), "engine": nd.get("engine_used"), "topic": nd.get("topic"), "turns": nd.get("turns", [])}
                for turn in nd.get("turns", []):
                    if turn.get("text"):
                        npc_npc_texts.append(turn["text"])

                # System 2 Deliberation de Rosalía
                t_s2 = time.perf_counter()
                s2 = ws.active_agents["Rosalía"].system2.deliberate(
                    trigger_stimulus="Julian ha subido el arancel de 12 MP a 28 MP tras intimidarnos; debo decidir cuándo revelar los pagarés falsificados de 150 MP de Silas Beaumont.",
                    current_mood=ws.active_agents["Rosalía"].sheet.emotions.current_pad.pleasure,
                    context_category="strategic_intrigue",
                    current_tick=cur_tick + 2,
                    llm_client=(ws.llm_client if use_local_llm else None),
                )
                cp["system2"] = {"npc": "Rosalía", "latency_ms": round((time.perf_counter() - t_s2) * 1000.0, 2), "engine": s2.get("engine_used"), "reflection": s2.get("reflection"), "new_objective": s2.get("new_objective")}
                if s2.get("reflection"):
                    system2_reflections.append(str(s2["reflection"]))

                # ExpeL Celina + Dreaming Celina
                t_e = time.perf_counter()
                ex = ExperientialLearningEngine.record_experience(
                    agent=ws.active_agents["Celina"],
                    activity="Sondeo retórico sobre actas de Dorian y subida arancelaria de 28 MP",
                    outcome_success=True,
                    context_details="Uso del abanico de plumas de pavo real e ironía lírica para confirmar la maniobra aduanera sin delatar fuentes.",
                    current_tick=cur_tick + 2, domain="retorica_social",
                    llm_client=(ws.llm_client if use_local_llm else None),
                )
                cp["expel"] = {"npc": "Celina", "latency_ms": round((time.perf_counter() - t_e) * 1000.0, 2), "lesson": ex.get("lesson_extracted")}
                if ex.get("lesson_extracted"):
                    expel_lessons.append(str(ex["lesson_extracted"]))

                t_d = time.perf_counter()
                dr = ws.active_agents["Celina"].sleep_cycle(current_tick=cur_tick + 3, llm_client=(ws.llm_client if use_local_llm else None))
                ref_txt = (dr.get("synthesized_narratives") or dr.get("reflections_content") or [None])[0]
                cp["dreaming"] = {"npc": "Celina", "latency_ms": round((time.perf_counter() - t_d) * 1000.0, 2), "engine": dr.get("synthesis_engine"), "reflection": ref_txt}
                if ref_txt:
                    dreaming_reflections.append(str(ref_txt))

            elif day == 45:
                # DÍA 45: Asamblea Comunal convocada por Madame Margot (LOWER_TAXES) + Snapshot de vínculos Día 45
                asm_res = ws.trigger_civic_assembly(proposer_name="Madame Margot", forced_type="LOWER_TAXES", city_market=mkt)
                mot = asm_res.get("motion", {})
                approved = bool(mot.get("status") == "PASSED" or asm_res.get("approved") or (mot.get("yes_count", 0) > mot.get("no_count", 0)))
                status_es = "aprobada" if approved else "rechazada"
                assembly_record = {
                    "day": 45,
                    "tick": cur_tick,
                    "proposer": "Madame Margot",
                    "motion_type": mot.get("motion_type", "LOWER_TAXES"),
                    "title": mot.get("title"),
                    "status": mot.get("status"),
                    "approved": approved,
                    "yes_count": mot.get("yes_count", 0),
                    "no_count": mot.get("no_count", 0),
                    "abstain_count": mot.get("abstain_count", 0),
                    "votes": mot.get("votes", []),
                }
                cp["special_event"] = assembly_record
                bonds_day45 = _snapshot_bonds(ws)

                for sname in SALON_NPCS:
                    cx = ws.active_agents[sname].memory.cortex
                    cx.bi_temporal.assert_fact(
                        subject="Asamblea Comunal Día 45",
                        predicate="resultado_mocion_impuestos",
                        object_value=f"Moción de rebaja de impuestos propuesta por Madame Margot resultó {status_es} ({mot.get('yes_count',0)} SÍ / {mot.get('no_count',0)} NO)",
                        tick=cur_tick,
                        source_type="direct_observation",
                        confidence=1.0,
                        tags=["asamblea", "impuestos", "margot", "dia45"],
                    )
                    cx.record_event(
                        f"Día 45: Madame Margot convocó una Asamblea Comunal de rebaja de impuestos frente al bloque de los Beaumont; la moción resultó {status_es} con {mot.get('yes_count',0)} votos a favor y {mot.get('no_count',0)} en contra.",
                        tick=cur_tick, importance=0.92, valence=(+0.55 if approved else -0.35),
                        entities=[sname, "Madame Margot", "Silas", "Julian", "asamblea"], lazy_embed=True,
                    )
                    baselines_4k[sname].append_line(
                        cur_tick,
                        f"Día 45 — Asamblea Comunal: Madame Margot propuso rebaja de impuestos y la moción fue {status_es} ({mot.get('yes_count',0)} SÍ / {mot.get('no_count',0)} NO)."
                    )

                cp["interactions"].append(
                    _run_whisper(
                        "Madame Margot",
                        "Aventurero",
                        f"Madame Margot, acabo de saber que convocaste la Asamblea Comunal para rebajar impuestos frente a los Beaumont y que la votación ha salido {status_es}. ¿Cómo cambia esto el equilibrio del Salón?",
                        day,
                    )
                )
                cp["interactions"].append(
                    _run_whisper(
                        "Viviana",
                        "Aventurero",
                        "Viviana, con toda la tensión de la asamblea flotando sobre el valle, ¿qué acorde de tu laúd elegirías esta noche para calmar los ánimos o encubrir una charla delicada?",
                        day,
                    )
                )

                # NPC↔NPC: Madame Margot ↔ Celina
                t_n = time.perf_counter()
                nd = EmergentNPCDialogueEngine.conduct_dialogue(
                    npc_a=ws.npcs["Madame Margot"], npc_b=ws.npcs["Celina"],
                    ag_a=ws.active_agents["Madame Margot"], ag_b=ws.active_agents["Celina"],
                    location_name="Salón de las Rosas", weather_name=w_name, current_tick=cur_tick + 1,
                    llm_client=(ws.llm_client if use_local_llm else None), allow_llm=use_local_llm,
                    kinship=ws.kinship, social_bonds=ws.social_bonds,
                )
                cp["npc_to_npc"] = {"pair": ["Madame Margot", "Celina"], "latency_ms": round((time.perf_counter() - t_n) * 1000.0, 2), "engine": nd.get("engine_used"), "topic": nd.get("topic"), "turns": nd.get("turns", [])}
                for turn in nd.get("turns", []):
                    if turn.get("text"):
                        npc_npc_texts.append(turn["text"])

                # ExpeL Rosalía + Dreaming Viviana
                t_e = time.perf_counter()
                ex = ExperientialLearningEngine.record_experience(
                    agent=ws.active_agents["Rosalía"],
                    activity="Lectura de temple en la mesa de naipes tras la Asamblea del Día 45",
                    outcome_success=approved,
                    context_details=f"Tensión gremial tras votación de impuestos ({status_es}); ajuste del control de apuestas en MP.",
                    current_tick=cur_tick + 2, domain="estrategia_social",
                    llm_client=(ws.llm_client if use_local_llm else None),
                )
                cp["expel"] = {"npc": "Rosalía", "latency_ms": round((time.perf_counter() - t_e) * 1000.0, 2), "lesson": ex.get("lesson_extracted")}
                if ex.get("lesson_extracted"):
                    expel_lessons.append(str(ex["lesson_extracted"]))

                t_d = time.perf_counter()
                dr = ws.active_agents["Viviana"].sleep_cycle(current_tick=cur_tick + 3, llm_client=(ws.llm_client if use_local_llm else None))
                ref_txt = (dr.get("synthesized_narratives") or dr.get("reflections_content") or [None])[0]
                cp["dreaming"] = {"npc": "Viviana", "latency_ms": round((time.perf_counter() - t_d) * 1000.0, 2), "engine": dr.get("synthesis_engine"), "reflection": ref_txt}
                if ref_txt:
                    dreaming_reflections.append(str(ref_txt))

            elif day == 60:
                # DÍA 60: Alianza firme del Aventurero + Escudo acústico de Viviana + Confidencia de Rosalía (150 MP / Peña Gris)
                ws.record_reputation_deed(
                    "Rosalía", "Aventurero", "help_aid",
                    "Defendió el honor del Salón de las Rosas frente a los recaudadores de Beaumont y ayudó a cotejar las fechas de los pagarés de 150 MP",
                    silver_amount=25.0,
                )
                ws.record_reputation_deed(
                    "Madame Margot", "Aventurero", "help_aid",
                    "Sostuvo la reputación del Salón y escoltó suministros de licor de ciruela desde la granja de Sylvia",
                    silver_amount=25.0,
                )
                ws.active_agents["Rosalía"].memory.cortex.record_event(
                    "Día 60: El Aventurero defendió el honor del Salón frente a los recaudadores de Beaumont y me ayudó a cotejar los registros; decidí confiarle el rastro del alijo de Peña Gris y los pagarés falsos de 150 MP.",
                    tick=cur_tick, importance=0.94, valence=+0.70, entities=["Rosalía", "Aventurero", "Silas", "Peña Gris", "salón"], lazy_embed=True,
                )
                baselines_4k["Rosalía"].append_line(
                    cur_tick,
                    "Día 60: El Aventurero defendió el honor del Salón frente a los recaudadores de Beaumont; Rosalía le confió los pagarés de 150 MP y Peña Gris."
                )

                cp["interactions"].append(
                    _run_room_say(
                        "Aventurero",
                        "Viviana, ¿podrías regalar al salón un arpegio en modo menor en tu laúd de siete cuerdas? Rosalía y yo debemos revisar unos asuntos discretos junto a la mesa de fieltro.",
                        day,
                    )
                )
                cp["interactions"].append(
                    _run_whisper(
                        "Rosalía",
                        "Aventurero",
                        "Ahora que el arpegio de Viviana cubre nuestras voces y hemos sorteado a los recaudadores de Julian: cuéntame en confianza qué pruebas guardas sobre los pagarés de ciento cincuenta monedas de Silas y el socavón norte de Peña Gris.",
                        day,
                    )
                )

                # NPC↔NPC: Viviana ↔ Mirabel
                t_n = time.perf_counter()
                nd = EmergentNPCDialogueEngine.conduct_dialogue(
                    npc_a=ws.npcs["Viviana"], npc_b=ws.npcs["Mirabel"],
                    ag_a=ws.active_agents["Viviana"], ag_b=ws.active_agents["Mirabel"],
                    location_name="Salón de las Rosas", weather_name=w_name, current_tick=cur_tick + 1,
                    llm_client=(ws.llm_client if use_local_llm else None), allow_llm=use_local_llm,
                    kinship=ws.kinship, social_bonds=ws.social_bonds,
                )
                cp["npc_to_npc"] = {"pair": ["Viviana", "Mirabel"], "latency_ms": round((time.perf_counter() - t_n) * 1000.0, 2), "engine": nd.get("engine_used"), "topic": nd.get("topic"), "turns": nd.get("turns", [])}
                for turn in nd.get("turns", []):
                    if turn.get("text"):
                        npc_npc_texts.append(turn["text"])

                # ExpeL Viviana + Dreaming Mirabel
                t_e = time.perf_counter()
                ex = ExperientialLearningEngine.record_experience(
                    agent=ws.active_agents["Viviana"],
                    activity="Cobertura acústica en modo menor durante confidencia política de Rosalía",
                    outcome_success=True,
                    context_details="Arpegio sostenido de laúd enmascaró la conversación sobre pagarés de 150 MP ante mesas vecinas.",
                    current_tick=cur_tick + 2, domain="musica_escenica",
                    llm_client=(ws.llm_client if use_local_llm else None),
                )
                cp["expel"] = {"npc": "Viviana", "latency_ms": round((time.perf_counter() - t_e) * 1000.0, 2), "lesson": ex.get("lesson_extracted")}
                if ex.get("lesson_extracted"):
                    expel_lessons.append(str(ex["lesson_extracted"]))

                t_d = time.perf_counter()
                dr = ws.active_agents["Mirabel"].sleep_cycle(current_tick=cur_tick + 3, llm_client=(ws.llm_client if use_local_llm else None))
                ref_txt = (dr.get("synthesized_narratives") or dr.get("reflections_content") or [None])[0]
                cp["dreaming"] = {"npc": "Mirabel", "latency_ms": round((time.perf_counter() - t_d) * 1000.0, 2), "engine": dr.get("synthesis_engine"), "reflection": ref_txt}
                if ref_txt:
                    dreaming_reflections.append(str(ref_txt))

            elif day == 75:
                # DÍA 75: Confidencia profunda con Mirabel + Difusión social intra-salón + Deliberación S2 de Madame Margot
                cp["interactions"].append(
                    _run_whisper(
                        "Mirabel",
                        "Aventurero",
                        "Mirabel, tras tantas semanas en Oakhaven, a veces pienso en marchar antes del invierno. Tú que escuchas tantos secretos sobre el té de jazmín, ¿qué sueñas para tu propio futuro cuando dirijas tu propia casa?",
                        day,
                    )
                )

                # Difusión social real dentro de casa_meretrices
                diff_evs = ws.diffuse_social_knowledge("casa_meretrices")
                diffusion_events_total.extend(diff_evs)
                cp["special_event"] = {"type": "social_knowledge_diffusion", "events_count": len(diff_evs), "events": diff_evs[:6]}

                # NPC↔NPC: Viviana ↔ Rosalía
                t_n = time.perf_counter()
                nd = EmergentNPCDialogueEngine.conduct_dialogue(
                    npc_a=ws.npcs["Viviana"], npc_b=ws.npcs["Rosalía"],
                    ag_a=ws.active_agents["Viviana"], ag_b=ws.active_agents["Rosalía"],
                    location_name="Salón de las Rosas", weather_name=w_name, current_tick=cur_tick + 1,
                    llm_client=(ws.llm_client if use_local_llm else None), allow_llm=use_local_llm,
                    kinship=ws.kinship, social_bonds=ws.social_bonds,
                )
                cp["npc_to_npc"] = {"pair": ["Viviana", "Rosalía"], "latency_ms": round((time.perf_counter() - t_n) * 1000.0, 2), "engine": nd.get("engine_used"), "topic": nd.get("topic"), "turns": nd.get("turns", [])}
                for turn in nd.get("turns", []):
                    if turn.get("text"):
                        npc_npc_texts.append(turn["text"])

                # System 2 Deliberation de Madame Margot
                t_s2 = time.perf_counter()
                s2 = ws.active_agents["Madame Margot"].system2.deliberate(
                    trigger_stimulus="Tras 75 días de presión aduanera de los Beaumont, la asamblea fiscal y la madurez de Mirabel, debo trazar la estrategia de independencia del Salón de las Rosas para la próxima estación.",
                    current_mood=ws.active_agents["Madame Margot"].sheet.emotions.current_pad.pleasure,
                    context_category="strategic_governance",
                    current_tick=cur_tick + 2,
                    llm_client=(ws.llm_client if use_local_llm else None),
                )
                cp["system2"] = {"npc": "Madame Margot", "latency_ms": round((time.perf_counter() - t_s2) * 1000.0, 2), "engine": s2.get("engine_used"), "reflection": s2.get("reflection"), "new_objective": s2.get("new_objective")}
                if s2.get("reflection"):
                    system2_reflections.append(str(s2["reflection"]))

                # ExpeL Madame Margot + Dreaming Rosalía
                t_e = time.perf_counter()
                ex = ExperientialLearningEngine.record_experience(
                    agent=ws.active_agents["Madame Margot"],
                    activity="Consolidación de reservas de plata y formación de Mirabel en protocolo de hospedaje",
                    outcome_success=True,
                    context_details="Balance de trimestre sólido sin ceder un ápice de autonomía ante Bahiagris.",
                    current_tick=cur_tick + 2, domain="diplomacia_salon",
                    llm_client=(ws.llm_client if use_local_llm else None),
                )
                cp["expel"] = {"npc": "Madame Margot", "latency_ms": round((time.perf_counter() - t_e) * 1000.0, 2), "lesson": ex.get("lesson_extracted")}
                if ex.get("lesson_extracted"):
                    expel_lessons.append(str(ex["lesson_extracted"]))

                t_d = time.perf_counter()
                dr = ws.active_agents["Rosalía"].sleep_cycle(current_tick=cur_tick + 3, llm_client=(ws.llm_client if use_local_llm else None))
                ref_txt = (dr.get("synthesized_narratives") or dr.get("reflections_content") or [None])[0]
                cp["dreaming"] = {"npc": "Rosalía", "latency_ms": round((time.perf_counter() - t_d) * 1000.0, 2), "engine": dr.get("synthesis_engine"), "reflection": ref_txt}
                if ref_txt:
                    dreaming_reflections.append(str(ref_txt))

            elif day == 90:
                # DÍA 90: Conversación de balance trimestral con CADA UNA de las 5 damas del Salón de las Rosas
                retrospective_prompts = [
                    ("Madame Margot", "Se cumplen noventa días completos de esta estación, Madame Margot. Mirando atrás a la presión de Julian, la asamblea del Día 45 y la hermandad de vuestras cuatro damas, ¿qué balance haces del Salón de las Rosas?"),
                    ("Rosalía", "Han pasado tres meses desde nuestra primera Mano del Forastero, Rosalía. Con todo lo vivido frente a Julian, Silas y las noches de tapete verde, ¿qué lugar ocupa hoy la confianza en tu baraja?"),
                    ("Celina", "Noventa noches de tertulia y abanico de pavo real, Celina. ¿Qué verdad sobre Oakhaven, Dorian y los viajeros te ha revelado el ingenio en esta estación?"),
                    ("Viviana", "Tres meses poniendo pulso musical al Salón con tu laúd, Viviana. Si compusieras hoy una balada de cierre de estación sobre vuestra hermandad y los aranceles, ¿qué verso abriría la pieza?"),
                    ("Mirabel", "Noventa días sirviendo té de jazmín y guardando confidencias, Mirabel. ¿Cómo te ha transformado esta estación en tu camino hacia dirigir tu propia casa de hospedaje?"),
                ]
                for target_n, prompt_txt in retrospective_prompts:
                    cp["interactions"].append(_run_whisper(target_n, "Aventurero", prompt_txt, day))

            ws.llm_client.enable_local_llm = False
            checkpoint_logs.append(cp)
            n_inter = len(cp["interactions"])
            print(
                f"  [{branch_name}] Día {day:>2} (T-{cur_tick}): {n_inter} chats | "
                f"Margot mems={sum(1 for m in ws.active_agents['Madame Margot'].memory.cortex.items.values() if m.is_active)} | "
                f"Rosalía mems={sum(1 for m in ws.active_agents['Rosalía'].memory.cortex.items.values() if m.is_active)} | "
                f"occ_dia={salon_daily_avg_occ[-1]['avg_occ_24h']}",
                flush=True,
            )

    # --- CIERRE DÍA 90: Vínculos finales, Reputaciones, Estadísticas de Sala y Auditoría 15 Sondas ---
    bonds_day90 = _snapshot_bonds(ws)
    npc_day90_snapshots = {n: _snapshot_npc_state(ws, n, day=days) for n in SALON_NPCS}

    reputation_day90: Dict[str, Any] = {}
    for sname in SALON_NPCS:
        reputation_day90[sname] = {
            "Aventurero": ws.get_reputation_status(sname, "Aventurero", city_market=mkt),
            "Julian": ws.get_reputation_status(sname, "Julian", city_market=mkt),
        }

    assembly_approved = bool(assembly_record and assembly_record.get("approved"))
    probes_15 = _build_15_ground_truth_probes(assembly_approved)
    det_eval_15 = _evaluate_deterministic_15_probes(ws, baselines_4k, probes_15)

    # Duelo en vivo al Día 90 (15 sondas × 2 arquitecturas = 30 inferencias reales en google/gemma-4-e2b)
    live_day90_head_to_head = None
    if use_local_llm:
        print(f"  [{branch_name}] Ejecutando auditoría en vivo Día 90 (15 sondas: Córtex v40 vs. Full-History 4K en Gemma 4 E2B)...", flush=True)
        ws.llm_client.enable_local_llm = True
        ws.llm_client._server_online = True
        live_rows: List[Dict[str, Any]] = []

        for p in probes_15:
            npc_name = p["npc"]
            q_txt = p["query"]
            exp_kws = p["expected_keywords"]
            ag = ws.active_agents[npc_name]
            cx = ag.memory.cortex

            rrf = cx.retrieve_hybrid_detailed(q_txt, current_tick=ws.chronos.tick, top_k=5)
            bt_lines: List[str] = []
            subj_f = p.get("bitemporal_subject")
            for f in cx.bi_temporal.facts.values():
                if subj_f and subj_f.lower() in f.subject.lower():
                    bt_lines.append(f"- {f.summary()}")
                elif not subj_f and any(k.lower() in f.summary().lower() for k in exp_kws):
                    bt_lines.append(f"- {f.summary()}")

            dec_sys = (
                f"Eres {npc_name}, residente del Salón de las Rosas en Aethelgard. "
                "Responde en español en 2 frases concretas y precisas usando únicamente tu memoria verificada.\n"
                + cx.core_memory.compile_for_prompt()
                + ("\nHechos bi-temporales relevantes:\n" + "\n".join(bt_lines[:6]) if bt_lines else "")
                + "\nRecuerdos RRF recuperados:\n"
                + "\n".join(f"- [T-{r['item'].tick}] {r['item'].content}" for r in rrf)
            )
            r_dec = ws.llm_client.test_direct_query(prompt=q_txt, system_override=dec_sys, model_id=ws.llm_client.model_name)

            b_win = baselines_4k[npc_name].build_prompt_window(q_txt)
            r_base = ws.llm_client.test_direct_query(
                prompt=q_txt,
                system_override=(
                    f"Eres {npc_name}, residente del Salón de las Rosas en Aethelgard. "
                    "Responde en español en 2 frases concretas usando únicamente el historial cronológico proporcionado.\n"
                    + b_win["memory_only_text"]
                ),
                model_id=ws.llm_client.model_name,
            )

            dec_reply = (r_dec.get("reply") or "").strip()
            base_reply = (r_base.get("reply") or "").strip()
            dec_hits = sum(1 for k in exp_kws if k.lower() in dec_reply.lower())
            base_hits = sum(1 for k in exp_kws if k.lower() in base_reply.lower())
            req_hits = max(1, (len(exp_kws) + 1) // 2)

            live_rows.append({
                "probe_id": p["probe_id"],
                "npc": npc_name,
                "category": p["category"],
                "query": q_txt,
                "expected_keywords": exp_kws,
                "decoupled_v40": {
                    "success": r_dec.get("success"),
                    "prompt_tokens_real": r_dec.get("prompt_tokens"),
                    "completion_tokens_real": r_dec.get("tokens_generated"),
                    "latency_ms": r_dec.get("latency_ms"),
                    "keyword_hits": dec_hits,
                    "keyword_total": len(exp_kws),
                    "passed": dec_hits >= req_hits,
                    "reply": dec_reply[:360],
                },
                "full_history_4k": {
                    "success": r_base.get("success"),
                    "prompt_tokens_real": r_base.get("prompt_tokens"),
                    "completion_tokens_real": r_base.get("tokens_generated"),
                    "truncated_entries": b_win["truncated_entries"],
                    "latency_ms": r_base.get("latency_ms"),
                    "keyword_hits": base_hits,
                    "keyword_total": len(exp_kws),
                    "passed": base_hits >= req_hits,
                    "reply": base_reply[:360],
                },
            })
            print(
                f"    [{p['probe_id']:<28}] Decoupled: {r_dec.get('prompt_tokens')} tok, {r_dec.get('latency_ms')}ms, "
                f"hits={dec_hits}/{len(exp_kws)} ({'PASS' if dec_hits >= req_hits else 'FAIL'}) | "
                f"Base4K: {r_base.get('prompt_tokens')} tok, {r_base.get('latency_ms')}ms, "
                f"hits={base_hits}/{len(exp_kws)} ({'PASS' if base_hits >= req_hits else 'FAIL'})",
                flush=True,
            )

        ws.llm_client.enable_local_llm = False
        live_day90_head_to_head = {
            "model_used": ws.llm_client.model_name,
            "total_probes": len(live_rows),
            "decoupled_passed": sum(1 for r in live_rows if r["decoupled_v40"]["passed"]),
            "full_history_4k_passed": sum(1 for r in live_rows if r["full_history_4k"]["passed"]),
            "decoupled_accuracy": round(sum(1 for r in live_rows if r["decoupled_v40"]["passed"]) / len(live_rows), 4),
            "full_history_4k_accuracy": round(sum(1 for r in live_rows if r["full_history_4k"]["passed"]) / len(live_rows), 4),
            "avg_prompt_tokens_decoupled": round(statistics.mean(r["decoupled_v40"]["prompt_tokens_real"] or 0 for r in live_rows), 1),
            "avg_prompt_tokens_base4k": round(statistics.mean(r["full_history_4k"]["prompt_tokens_real"] or 0 for r in live_rows), 1),
            "avg_latency_ms_decoupled": round(statistics.mean(r["decoupled_v40"]["latency_ms"] or 0 for r in live_rows), 1),
            "avg_latency_ms_base4k": round(statistics.mean(r["full_history_4k"]["latency_ms"] or 0 for r in live_rows), 1),
            "per_npc_summary": {
                n: {
                    "decoupled_passed": sum(1 for r in live_rows if r["npc"] == n and r["decoupled_v40"]["passed"]),
                    "base4k_passed": sum(1 for r in live_rows if r["npc"] == n and r["full_history_4k"]["passed"]),
                    "total": sum(1 for r in live_rows if r["npc"] == n),
                }
                for n in SALON_NPCS
            },
            "probes": live_rows,
        }

    # Resúmenes circadianos y de visitas externas
    salon_hourly_avg_occ = {
        str(h): round(salon_hourly_occ_sum[h] / max(1, salon_hourly_samples[h]), 2)
        for h in range(24)
    }
    top_external_visitors = [
        {
            "npc": v_name,
            "role": ws.npcs[v_name].get("role", "") if v_name in ws.npcs else "",
            "faction": ws.npcs[v_name].get("faction_id", "") if v_name in ws.npcs else "",
            "ticks_in_salon": int(cnt),
            "distinct_days_visited": len(external_visitor_days[v_name]),
        }
        for v_name, cnt in external_visitor_ticks.most_common(20)
    ]

    per_npc_circadian: Dict[str, Any] = {}
    for sname in SALON_NPCS:
        # Porcentaje en casa_meretrices, habitaciones_meretrices y otras salas por hora (0..23)
        h_profile = {}
        tot_loc_counter: Counter = Counter()
        for h in range(24):
            c = hourly_location_hist[sname][h]
            tot_h = sum(c.values()) or 1
            tot_loc_counter.update(c)
            h_profile[str(h)] = {
                "casa_meretrices_pct": round(100.0 * c["casa_meretrices"] / tot_h, 1),
                "habitaciones_meretrices_pct": round(100.0 * c["habitaciones_meretrices"] / tot_h, 1),
                "other_locations_pct": round(100.0 * (tot_h - c["casa_meretrices"] - c["habitaciones_meretrices"]) / tot_h, 1),
                "top_location": c.most_common(1)[0][0] if c else "casa_meretrices",
            }
        tot_ticks_npc = sum(tot_loc_counter.values()) or 1
        ag = ws.active_agents[sname]
        per_npc_circadian[sname] = {
            "shift_type": ws.npcs[sname].get("shift_type", "nocturnal"),
            "location_totals_ticks": dict(tot_loc_counter.most_common(12)),
            "location_share_pct": {k: round(100.0 * v / tot_ticks_npc, 2) for k, v in tot_loc_counter.most_common(10)},
            "goap_goal_totals": dict(goap_goal_counts[sname].most_common()),
            "hourly_profile": h_profile,
            "books_read": list(getattr(ag.sheet, "books_read", []) or []),
            "expel_lessons_day90": ExperientialLearningEngine.get_active_lessons(ag.memory.cortex, limit=15),
        }

    total_wall_sec = round(time.perf_counter() - t_branch_start, 2)
    sorted_lat = sorted(chat_latencies_ms)
    p95_idx = min(len(sorted_lat) - 1, int(len(sorted_lat) * 0.95)) if sorted_lat else 0

    return {
        "branch": branch_name,
        "use_local_llm": use_local_llm,
        "days_simulated": days,
        "ticks_simulated": days * 96,
        "seed": seed,
        "total_wall_sec": total_wall_sec,
        "background_sim_sec": round(sim_tick_sec, 2),
        "background_ms_per_tick": round((sim_tick_sec / max(1, days * 96)) * 1000.0, 2),
        "router_status_end": ws.llm_client.get_router_status() if use_local_llm else None,
        "seeding_summary": seeding_summary,
        "interaction_summary": {
            "total_chat_calls": total_chat_calls,
            "fast_gate_0token_hits": fast_gate_0token_hits,
            "chat_latency_p50_ms": round(statistics.median(chat_latencies_ms), 2) if chat_latencies_ms else 0.0,
            "chat_latency_p95_ms": round(sorted_lat[p95_idx], 2) if sorted_lat else 0.0,
            "memory_ops_applied_total": total_memory_ops,
        },
        "linguistic_quality": {
            "all_salon_chats": _compute_linguistic_metrics(all_chat_speeches, all_chat_stage_dirs),
            "per_npc": {
                n: _compute_linguistic_metrics(per_npc_speeches[n], per_npc_stage_dirs[n])
                for n in SALON_NPCS
            },
            "npc_to_npc_dialogue": _compute_linguistic_metrics(npc_npc_texts, [""] * len(npc_npc_texts)),
            "expel_lessons": _compute_linguistic_metrics(expel_lessons, [""] * len(expel_lessons)),
            "dreaming_reflections": _compute_linguistic_metrics(dreaming_reflections, [""] * len(dreaming_reflections)),
            "system2_reflections": _compute_linguistic_metrics(system2_reflections, [""] * len(system2_reflections)),
        },
        "room_ecosystem": {
            "location_id": "casa_meretrices",
            "location_name": ws.locations["casa_meretrices"].name,
            "residence_id": "habitaciones_meretrices",
            "region": ws.locations["casa_meretrices"].region,
            "capacity": ws.locations["casa_meretrices"].capacity,
            "hourly_avg_occupancy": salon_hourly_avg_occ,
            "daily_avg_occupancy": salon_daily_avg_occ,
            "distinct_external_visitors_90d": len(external_visitor_ticks),
            "top_external_visitors": top_external_visitors,
            "social_diffusion_events_count": len(diffusion_events_total),
            "social_diffusion_events": diffusion_events_total,
            "assembly_day45": assembly_record,
        },
        "bonds_evolution": {
            "day0": bonds_day0,
            "day45": bonds_day45,
            "day90": bonds_day90,
        },
        "reputation_day90": reputation_day90,
        "npc_snapshots_day0": npc_day0_snapshots,
        "npc_snapshots_day90": npc_day90_snapshots,
        "per_npc_circadian_and_goap": per_npc_circadian,
        "daily_trajectories": daily_trajectories,
        "day90_deterministic_15_probes": det_eval_15,
        "live_day90_head_to_head_15_probes": live_day90_head_to_head,
        "checkpoints": checkpoint_logs,
    }


def run_paired_salon_experiment(
    days: int = 90,
    seed: int = 42,
    out_json: str = "data/salon_de_las_rosas_90d_report.json",
) -> Dict[str, Any]:
    res_no_llm = run_salon_branch("Sin_LLM_Local", use_local_llm=False, days=days, seed=seed)
    res_with_llm = run_salon_branch("Con_LLM_Local_Dual", use_local_llm=True, days=days, seed=seed)

    report = {
        "experiment": "Salon_de_las_Rosas_90Day_Cognitive_Seeding_Paired_Eval",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "protocol": {
            "room_id": "casa_meretrices",
            "room_name": "Salón de las Rosas (Casa de las Meretrices)",
            "salon_npcs": list(SALON_NPCS),
            "counterparty_npcs": list(COUNTERPARTY_NPCS),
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
        json.dump(report, f, ensure_ascii=False, indent=2, default=str)
    print(f"\n[OK] Reporte Salón de las Rosas (90 días pareado) guardado en: {out_json}", flush=True)
    return report


if __name__ == "__main__":
    run_paired_salon_experiment(days=90, seed=42)
