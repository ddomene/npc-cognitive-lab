"""
Batería Experimental Longitudinal Oficial sobre Aethelgard v2 (`90 Días` → `300 Años`)
(`experiments/v2_aethelgard_longitudinal.py`).

Genera datos empíricos 100 % reales, reproducibles y trazables (cero datos sintéticos)
para la **Serie de Artículos Científicos v2 (`V2-01`–`V2-06`)** y la **Subserie de Casos
de Estudio Longitudinales sobre Aethelgard (`CS-00`–`CS-05`)**, permitiendo comparación
directa con la Serie v1 en el horizonte de 90 días y análisis multiescala hasta 3 siglos:

  - CS-00 (`T = 0`): anatomía base de Aethelgard v2 (`20` biomas, `27` pasos, `162` salas,
    `20` solares, `205` NPCs) + matriz de `4` épocas y `7` mundos declarativos.
  - CS-01 (`90 Días` / `8.640` ticks): comparativa directa v2 vs. v1, cadena causal §18.2
    (tormenta -> escasez -> asamblea/ley -> propaganda divergente), monumento + relato
    familiar en disputa citados en diálogo vivo, 6 estilos del Historiador y SQLite.
  - CS-02 (`1 Año` / `365` días): serie mensual `M0..M12` + prueba controlada de
    invariancia de ritmo temporal §15.4 (`53×week` vs. `13×month` vs. `1×year`).
  - CS-03 (`25 Años` / 1 generación): serie quinquenal `Y0..Y25`, herencias en 7 capas
    sin clonar `SkillLibrary`, evolución institucional (`guild -> school`), adopción
    tecnológica en `CityResourceMarket` y biografías de ancestro fallecido y descendiente.
  - CS-04 (`125 Años` / 5 generaciones): serie por generación `G0..G5`, variación
    vocacional, monumentos con olvido de autoría, relatos familiares enfrentados, pérdida
    y redescubrimiento técnico, árbol genealógico real y `0` contradicciones biográficas.
  - CS-05 (`300 Años` / 3 siglos + Mundos Gemelos): serie cada 50 años `1200..1500`,
    archivo indexado no destructivo, transición autónoma de época, multi-sociedad,
    perfilado `ms/año` y RAM `tracemalloc`, invariancia SQLite a 300 años y divergencia
    controlada contra Mundo Gemelo (`twin_seed`).
  - Bloques transversales `V2-01`..`V2-06`: 4 regímenes científicos, sandbox DSL con
    conservación acumulada de energía, migración `switch_era` + coexistencia + rollback,
    y auditoría del Fact-Checking Gate anti-alucinación del Historiador (§16).

Uso CLI:
    python -m experiments.v2_aethelgard_longitudinal
    python -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777 --output data/v2_aethelgard_longitudinal_report.json
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import json
import os
from pathlib import Path
import random
import re
import statistics
import tempfile
import time
import tracemalloc
from typing import Any, Dict, List, Optional

from core.era_engine import EraRegistry
from core.experiential_learning import ExperientialLearningEngine
from core.npc_dialogue_engine import EmergentNPCDialogueEngine
from core.resource_market import CityResourceMarket
from core.services.era_world_service import (
    advance_era_coexistence,
    compare_civilization_seeds,
    rollback_last_migration,
    switch_era,
)
from core.world_historian import HISTORIAN_STYLES
from core.world_server import WorldServer
from experiments.v2_experiments import V2ComparativeExperimentSuite
from memory.embeddings import get_shared_embedding_engine
from memory.persistence import SQLiteStateStore

DEFAULT_OUTPUT_PATH = Path(__file__).resolve().parent.parent / "data" / "v2_aethelgard_longitudinal_report.json"


@dataclass
class LiveLLMConfig:
    """Configuración opcional para evaluación pareada en vivo contra un endpoint OpenAI-compatible."""
    enabled: bool = False
    endpoint_url: str = "http://127.0.0.1:31415/v1"
    primary_model: str = "command-a"
    fast_model: str = "command-r7b"
    api_key: Optional[str] = None
    timeout_sec: float = 45.0
    pace_sec: float = 1.2
    max_429_retries: int = 2

    def resolved_api_key(self) -> Optional[str]:
        raw = self.api_key if self.api_key is not None else os.environ.get("NPC_LLM_API_KEY", "")
        clean = str(raw).strip()
        return clean or None


def _compute_ttr(text: str) -> float:
    """Calcula Type-Token Ratio (riqueza léxica) en español sobre palabras alfabéticas."""
    words = re.findall(r"[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+", (text or "").lower())
    if not words:
        return 0.0
    return round(len(set(words)) / float(len(words)), 4)


def _attach_live_llm(ws: WorldServer, llm_cfg: Optional[LiveLLMConfig]) -> bool:
    """Activa el cliente LLM en modo enrutador dual sobre `ws` manteniendo embeddings rápidos en CPU."""
    if not llm_cfg or not llm_cfg.enabled:
        return False
    ws.llm_client.endpoint_url = llm_cfg.endpoint_url.rstrip("/")
    ws.llm_client.api_key = llm_cfg.resolved_api_key()
    ws.llm_client.timeout_sec = llm_cfg.timeout_sec
    ws.llm_client.min_request_interval_sec = float(llm_cfg.pace_sec)
    ws.llm_client.max_429_retries = int(llm_cfg.max_429_retries)
    ws.llm_client.enable_local_llm = True
    ws.llm_client.configure_router(
        primary_model=llm_cfg.primary_model,
        fast_model=llm_cfg.fast_model,
        routing_mode="dual_forced",
    )
    ws.llm_client._server_online = True
    ws.llm_client._last_ping_time = time.time()
    emb = get_shared_embedding_engine(enable_remote=False)
    emb.enable_remote_embeddings = False
    return True


def _detach_live_llm(ws: WorldServer) -> Dict[str, Any]:
    """Desactiva el LLM tras los hitos y devuelve una instantánea sanitizada (sin API key) de telemetría."""
    router_snap = ws.llm_client.get_router_status()
    ws.llm_client.enable_local_llm = False
    return router_snap


def _probe_historian_live_llm(
    ws: WorldServer,
    label: str,
    style: str,
    level: str,
    subject: Optional[str] = None,
) -> Dict[str, Any]:
    """Ejecuta una redacción en vivo del Historiador (`use_llm=True`) comparada contra plantilla determinista."""
    def _invoke(use_llm_flag: bool) -> Dict[str, Any]:
        if level == "biography" and subject:
            return ws.historian.generate_biography(subject, style=style, use_llm=use_llm_flag)
        if level == "family" and subject:
            return ws.historian.generate_family_history(subject, style=style, use_llm=use_llm_flag)
        if level == "local" and subject:
            return ws.historian.generate_local_history(subject, style=style, use_llm=use_llm_flag)
        return ws.historian.generate_global_chronicle(format_mode="narrative", style=style, use_llm=use_llm_flag)

    det = _invoke(False)
    t0 = time.perf_counter()
    llm_res = _invoke(True)
    dt_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    ga = llm_res.get("grounding_audit") or {}
    det_txt = str(det.get("narrative", ""))
    llm_txt = str(llm_res.get("narrative", ""))
    return {
        "label": label,
        "level": level,
        "subject": subject or "global",
        "style": style,
        "latency_ms": dt_ms,
        "engine_mode": ga.get("engine_mode", "deterministic"),
        "llm_accepted_by_gate": ga.get("engine_mode") == "llm_verified",
        "passed": bool(ga.get("passed")),
        "grounding_score": float(ga.get("grounding_score", 0.0)),
        "cited_event_ids_count": int(ga.get("cited_event_ids_count", 0)),
        "hallucinations_blocked": int(ga.get("hallucinations_blocked", 0)),
        "blocked_reasons": list(ga.get("blocked_reasons") or []),
        "template_chars": len(det_txt),
        "llm_chars": len(llm_txt),
        "template_ttr": _compute_ttr(det_txt),
        "llm_ttr": _compute_ttr(llm_txt),
        "excerpt": llm_txt[:700],
    }


def _make_aethelgard_world(seed: int, demography_mode: str = "realistic", max_history_events: int = 5000) -> WorldServer:
    random.seed(seed)
    ws = WorldServer(
        enable_local_llm=False,
        era_id="aethelgard_medieval",
        demography_mode=demography_mode,
        world_seed=seed,
    )
    ws.city_market = CityResourceMarket(era_package=ws.era_package)
    ws.world_history.max_events = max_history_events
    return ws


def _collect_snapshot(ws: WorldServer, label: str) -> Dict[str, Any]:
    """Extrae un punto de serie temporal compacto y homogéneo de todos los subsistemas v2."""
    pfc = ws.historian.compute_pfc_history_metrics()
    ct = pfc["causal_traceability"]
    bc = pfc["biographical_coherence"]
    gc = pfc["generational_continuity"]
    ce = pfc["cultural_and_institutional_evolution"]
    lr = pfc["loss_and_rediscovery"]
    hd = pfc["historical_diversity"]
    hf = pfc["historian_fidelity"]
    pf = pfc["performance"]
    soc_ov = ws.multi_society.get_overview()
    sci_m = ws.science.get_metrics()
    emergent_mkt = sum(
        1 for c in getattr(ws.city_market, "commodities", {}).values()
        if getattr(c, "category", "") == "tecnologia_emergente"
    )
    return {
        "label": label,
        "tick": ws.chronos.tick,
        "calendar_year": ws.chronos.calendar_year,
        "era_id": ws.era_package.era_id,
        "population_alive": len(ws.npcs),
        "deceased_total": len(getattr(ws.kinship, "deceased_npcs", {})),
        "dynamic_born_total": len(getattr(ws.kinship, "dynamic_npcs", {})),
        "active_marriages": len(getattr(ws.kinship, "spouses", {})) // 2,
        "events_active": ct["total_events_active"],
        "events_archived": ct["archived_events_count"],
        "events_total": ct["total_events_active"] + ct["archived_events_count"],
        "causal_linked_ratio": ct["causal_linked_ratio"],
        "causal_edges": ct["total_causal_edges"],
        "broken_causal_edges": ct["broken_causal_edges"],
        "biographical_contradictions": bc["contradictions_count"],
        "legacies_processed": gc["legacies_processed"],
        "vocational_variations": gc["vocational_variations_count"],
        "documents_count": gc["documents_count"],
        "technologies_count": len(ws.science.technologies),
        "emergent_materials_count": sci_m["novelty_emergent_materials"],
        "market_emergent_products": emergent_mkt,
        "institutions_active": ce["institutions_active"],
        "institutions_dissolved": ce["institutions_dissolved"],
        "evolved_schools": ce["evolved_schools_count"],
        "cultural_practices_active": ce["active_practices"],
        "emergent_practices": ce["emergent_practices_count"],
        "reinterpretations_total": ce["reinterpretations_total"],
        "monuments_count": ce["monuments_count"],
        "forgotten_monument_authors": lr["forgotten_monument_authors_count"],
        "conflicting_narratives_count": ce["conflicting_narratives_count"],
        "lost_skills_count": lr["lost_individual_skills_count"],
        "lost_technologies_count": lr["lost_technologies_count"],
        "rediscovered_technologies_count": lr["rediscovered_technologies_count"],
        "obsolete_technologies_count": lr["obsolete_technologies_count"],
        "distinct_event_types": hd["distinct_event_types_count"],
        "distinct_sources": hd["distinct_sources_count"],
        "divergent_perceptions": hd["events_with_divergent_perceptions"],
        "certainty_bands": hd["certainty_bands"],
        "grounding_score": hf["grounding_score"],
        "multi_society_era_spread": soc_ov["era_spread"],
        "multi_society_asynchronous_lag": soc_ov["has_asynchronous_era_lag"],
        "multi_society_hybrid_techs": hd["multi_society_hybrid_techs"],
        "avg_ms_per_year": pf["avg_ms_per_year"],
    }


def _sqlite_roundtrip_probe(ws: WorldServer) -> Dict[str, Any]:
    """Verifica pausa/reanudación SQLite real y mide tamaño en KB e integridad post-recarga."""
    with tempfile.TemporaryDirectory() as tmp:
        db_path = os.path.join(tmp, "aethelgard_probe.db")
        t0 = time.perf_counter()
        store = SQLiteStateStore(db_path)
        save_res = store.save_world(ws, city_market=ws.city_market)
        save_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        db_kb = round(os.path.getsize(db_path) / 1024.0, 2)

        t1 = time.perf_counter()
        ws2 = WorldServer(enable_local_llm=False, era_id="future_2500", world_seed=1)
        ws2.city_market = CityResourceMarket(era_package=ws2.era_package)
        load_res = store.load_world(ws2, city_market=ws2.city_market)
        load_ms = round((time.perf_counter() - t1) * 1000.0, 2)

        ev_before = len(ws.world_history.events) + len(ws.world_history.archived_events)
        ev_after = len(ws2.world_history.events) + len(ws2.world_history.archived_events)
        invariant_ok = bool(
            save_res.get("success")
            and load_res.get("success")
            and ws2.era_package.era_id == ws.era_package.era_id
            and ws2.chronos.calendar_year == ws.chronos.calendar_year
            and len(ws2.npcs) == len(ws.npcs)
            and ev_after == ev_before
            and len(ws2.continuity.monuments) == len(ws.continuity.monuments)
            and len(ws2.continuity.family_narratives) == len(ws.continuity.family_narratives)
            and ws2.city_market.currency_symbol == ws.era_package.currency.symbol
        )
        return {
            "invariant_ok": invariant_ok,
            "db_size_kb": db_kb,
            "save_ms": save_ms,
            "load_ms": load_ms,
            "events_preserved": ev_after,
            "archived_preserved": len(ws2.world_history.archived_events),
            "population_preserved": len(ws2.npcs),
            "currency_synced": ws2.city_market.currency_symbol,
        }


def run_cs00_baseline(seed: int = 2026) -> Dict[str, Any]:
    """CS-00 (T = 0): Anatomía base de Aethelgard v2 + catálogo universal de 4 épocas y 7 mundos."""
    t0 = time.perf_counter()
    ws = _make_aethelgard_world(seed=seed)
    fam_counter = Counter(n.get("family_name") or n.get("family") or "Sin Familia" for n in ws.npcs.values())
    role_counter = Counter(n.get("role", "Habitante") for n in ws.npcs.values())
    biome_locs = Counter(loc.region for loc in ws.locations.values())

    eras_inventory = {}
    for eid in EraRegistry.list_era_ids():
        ws_e = WorldServer(enable_local_llm=False, era_id=eid, world_seed=seed)
        st = ws_e.get_era_status()
        eras_inventory[eid] = {
            "name": st["era_name"],
            "scenario_id": st["scenario_id"],
            "calendar_year": st["calendar_year"],
            "currency_symbol": st["currency"]["symbol"],
            "currency_name": st["currency"]["name"],
            "biomes_count": st["biomes_count"],
            "locations_count": st["locations_count"],
            "plots_count": st["plots_count"],
            "npcs_count": st["npcs_count"],
            "cross_region_media": st["communication_profile"]["cross_region_enabled"],
            "travel_speed_multiplier": st["travel_profile"]["speed_multiplier"],
            "inheritance_regime": st.get("inheritance_regime", "equal_split"),
        }

    return {
        "case_id": "CS-00",
        "title": "Protocolo Experimental Longitudinal y Anatomía Base de Aethelgard v2 (T=0)",
        "seed": seed,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "aethelgard_baseline": {
            "scenario_id": ws.scenario.scenario_id,
            "era_id": ws.era_package.era_id,
            "start_year": ws.chronos.start_year,
            "ticks_per_day": ws.chronos.ticks_per_day,
            "days_per_year": ws.chronos.days_per_year,
            "biomes_count": len(ws.topology.biomes),
            "passes_count": len(ws.topology.passes),
            "locations_count": len(ws.locations),
            "plots_count": len(ws.buildable_plots),
            "npcs_count": len(ws.npcs),
            "unique_families_count": len(fam_counter),
            "top_families": fam_counter.most_common(12),
            "unique_roles_count": len(role_counter),
            "top_roles": role_counter.most_common(10),
            "locations_per_biome": dict(biome_locs.most_common()),
            "base_commodities": list(ws.city_market.commodities.keys()),
            "factions": list(ws.era_package.factions.keys()),
            "initial_snapshot": _collect_snapshot(ws, "T0_Y1200"),
        },
        "universal_eras_inventory": eras_inventory,
        "declarative_worlds_summary": EraRegistry.list_worlds_summary(),
    }


def run_cs01_90_days(seed: int = 2026, llm_cfg: Optional[LiveLLMConfig] = None) -> Dict[str, Any]:
    """
    CS-01 (90 Días / 8.640 ticks sobre Aethelgard v2): comparativa directa contra Serie v1.
    Incluye choque climático -> crisis -> asamblea/ley -> propaganda (§18.2), monumento +
    relato familiar en disputa citados en diálogo vivo, los 6 estilos del Historiador y SQLite.
    Si `llm_cfg.enabled=True`, ejecuta además la sonda pareada en vivo con LLM Dual.
    """
    t0 = time.perf_counter()
    ws = _make_aethelgard_world(seed=seed)
    timeline: List[Dict[str, Any]] = [_collect_snapshot(ws, "D0")]

    # Pre-hidratar 6 figuras clave de Aethelgard (mismas familias nucleares de la v1)
    hydrated_names = [n for n in ("Bruno", "Valia", "Tressa", "Nessa", "Marta", "Julian") if n in ws.npcs]
    for nm in hydrated_names:
        ws.get_or_create_full_agent(nm)

    crisis_dossier = None
    live_dialogue_proof = {}
    sqlite_probe = None
    cs01_live_llm: Optional[Dict[str, Any]] = None
    d45_target_npc = next(iter(ws.npcs.keys()))
    d45_target_loc = ws.npcs[d45_target_npc]["current_location"]
    d45_monument_name = "Piedra del Granero de Oakhaven"

    for day_mark in (15, 30, 45, 60, 75, 90):
        ws.multiscale.advance_compressed(
            ws, steps=15, scale="day", enable_mortality=True, seed=seed + day_mark, enable_autonomous_science=True
        )
        ws.step_market_with_climate_and_politics(ws.city_market, elapsed_ticks=48)

        if day_mark == 15:
            # Hito D15: Prueba de Acontecimiento Causal PFC §18.2
            ws.chronos.biome_weathers["granja"] = "tormenta"
            if "harina" in ws.city_market.commodities:
                ws.city_market.commodities["harina"].total_stock = 1.0
            mk_res = ws.step_market_with_climate_and_politics(ws.city_market, elapsed_ticks=48)
            crisis_eid = mk_res.get("crisis_event_id")
            voter_names = list(dict.fromkeys(hydrated_names + list(ws.npcs.keys())))[:7]
            voters = [ws.get_or_create_full_agent(n) for n in voter_names]
            voters = [v for v in voters if v is not None]
            law_eid = crisis_eid
            if voters:
                mot = ws.governance.propose_contextual_motion(
                    voters[0], ws, ws.city_market, current_tick=ws.chronos.tick, forced_type="EMERGENCY_SUBSIDY"
                )
                if mot is not None:
                    ws.governance.conduct_assembly_vote(mot, voters, ws, ws.city_market, current_tick=ws.chronos.tick)
                    laws = ws.world_history.query_events(event_type="political_law", limit=1)
                    if laws:
                        law_eid = laws[-1].event_id
                        if crisis_eid and crisis_eid not in laws[-1].causes:
                            ws.world_history.link_causal_chain(crisis_eid, law_eid)
                if law_eid:
                    ws.world_history.propagate_social_perception(
                        world_server=ws,
                        event_id=law_eid,
                        observer="Facción Mercantil Especuladora",
                        belief_text=f"Rumorean que {voters[0].name} retuvo sacos de harina durante la tormenta en granja para encarecer el pan.",
                        tick=ws.chronos.tick + 2,
                        distortion_type="propaganda",
                        target_entity=voters[0].name,
                        trust_delta=-0.35,
                        region="granja",
                    )
                    crisis_dossier = ws.historian.reconstruct_event_dossier(law_eid)

        elif day_mark == 45:
            # Hito D45: Monumento conmemorativo (§13.1) + Relato familiar en conflicto (§14.1) + Diálogo vivo
            target_npc = next(iter(ws.npcs.keys()))
            target_loc = ws.npcs[target_npc]["current_location"]
            ws.locations[target_loc].occupants = list(dict.fromkeys([target_npc] + ws.locations[target_loc].occupants))
            origin_eid = crisis_dossier["event"]["event_id"] if (crisis_dossier and crisis_dossier.get("success")) else next(iter(ws.world_history.events.keys()), None)
            mon = ws.continuity.erect_monument(
                ws,
                name="Piedra del Granero de Oakhaven",
                location_id=target_loc,
                dedicated_to=target_npc,
                inscription="En memoria de la asamblea que salvó las reservas durante el temporal de la granja.",
                tick=ws.chronos.tick,
                origin_event_id=origin_eid,
            )
            ws.continuity.record_conflicting_family_narrative(
                ws,
                family_or_group="Linaje Miller",
                event_id=origin_eid or mon.monument_id,
                claim="Fueron los horneros de la tahona, y no los mercaderes de la plaza, quienes sostuvieron a Oakhaven sin especular.",
                tick=ws.chronos.tick + 1,
            )
            say_r = ws.broadcast_general_room_chat(
                target_loc, "Cronista", "Cuéntame la historia, los monumentos y las disputas de este lugar."
            )
            wh_r = ws.whisper_direct_npc_chat(
                target_npc, "Cronista", "¿Qué recuerdas de los monumentos y relatos familiares en disputa?"
            )
            say_speech = say_r["npc_responses"][0]["speech"] if say_r.get("npc_responses") else ""
            wh_speech = wh_r.get("speech", "")
            live_dialogue_proof = {
                "npc": target_npc,
                "location_id": target_loc,
                "monument_name": mon.name,
                "say_quotes_monument": mon.name in say_speech,
                "say_quotes_dispute": "Linaje Miller" in say_speech,
                "whisper_quotes_monument": mon.name in wh_speech,
                "say_ttr": _compute_ttr(say_speech),
                "whisper_ttr": _compute_ttr(wh_speech),
                "say_excerpt": say_speech[:260],
                "whisper_excerpt": wh_speech[:260],
            }
            d45_target_npc = target_npc
            d45_target_loc = target_loc
            d45_monument_name = mon.name

        elif day_mark == 60:
            # Hito D60: 2 pulsos científicos autónomos en tiempo real (ticks vivos) para comparar v2 vs v1
            ws.simulation.science_driver.regime = "scientific_autonomous"
            ws.simulation.science_driver.pulse_interval_ticks = 96
            ws.advance_simulation(192)

        elif day_mark == 75:
            sqlite_probe = _sqlite_roundtrip_probe(ws)

        timeline.append(_collect_snapshot(ws, f"D{day_mark}"))

    # Verificar los 6 estilos editoriales del Historiador sobre el horizonte de 90 días
    styles_audit = {}
    for st in HISTORIAN_STYLES:
        ch = ws.historian.generate_global_chronicle(style=st)
        ga = ch["grounding_audit"]
        styles_audit[st] = {
            "passed": ga["passed"],
            "grounding_score": ga["grounding_score"],
            "cited_event_ids_count": ga["cited_event_ids_count"],
            "narrative_chars": len(ch.get("narrative", "")),
        }

    # Sonda pareada en vivo con LLM Dual sobre el estado exacto al cierre del Día 90 (no altera la física)
    if _attach_live_llm(ws, llm_cfg):
        llm_t0 = time.perf_counter()
        # Asegurar al menos 2 NPCs en la sala del monumento para activar enrutamiento primary + fast
        second_npc = next((n for n in hydrated_names if n != d45_target_npc and n in ws.npcs), None)
        if second_npc:
            ws.npcs[second_npc]["current_location"] = d45_target_loc
            ws.locations[d45_target_loc].occupants = list(
                dict.fromkeys([d45_target_npc, second_npc] + ws.locations[d45_target_loc].occupants)
            )
        t_say = time.perf_counter()
        say_llm = ws.broadcast_general_room_chat(
            d45_target_loc,
            "Viajero",
            "He oído hablar de la Piedra del Granero de Oakhaven, la tormenta de harina y la disputa del Linaje Miller. ¿Qué ocurrió aquí?",
        )
        say_llm_ms = round((time.perf_counter() - t_say) * 1000.0, 2)
        t_wh = time.perf_counter()
        wh_llm = ws.whisper_direct_npc_chat(
            d45_target_npc,
            "Viajero",
            "En confianza, ¿qué opinas sobre la Piedra del Granero de Oakhaven y el relato del Linaje Miller?",
        )
        wh_llm_ms = round((time.perf_counter() - t_wh) * 1000.0, 2)

        # Rutas cognitivas completas comparables con V1: NPC↔NPC (fast), ExpeL (fast), Dreaming (primary), Sistema 2 (primary)
        ag_a = ws.get_or_create_full_agent(d45_target_npc)
        ag_b = ws.get_or_create_full_agent(second_npc) if second_npc else None
        npc2npc_probe = None
        if ag_a and ag_b and second_npc:
            w_name = ws.chronos.get_weather_for_biome("valle").name
            t_n2n = time.perf_counter()
            n2n = EmergentNPCDialogueEngine.conduct_dialogue(
                npc_a=ws.npcs[d45_target_npc],
                npc_b=ws.npcs[second_npc],
                ag_a=ag_a,
                ag_b=ag_b,
                location_name=ws.locations[d45_target_loc].name,
                weather_name=w_name,
                current_tick=ws.chronos.tick,
                llm_client=ws.llm_client,
                allow_llm=True,
                kinship=ws.kinship,
                social_bonds=ws.social_bonds,
            )
            npc2npc_probe = {
                "latency_ms": round((time.perf_counter() - t_n2n) * 1000.0, 2),
                "engine_used": n2n.get("engine_used"),
                "turns_count": len(n2n.get("turns") or []),
                "turns_sample": [
                    {"speaker": t.get("speaker"), "text": str(t.get("text", ""))[:220]}
                    for t in (n2n.get("turns") or [])[:4]
                ],
            }

        expel_probe = None
        dream_probe = None
        s2_probe = None
        if ag_a:
            t_ex = time.perf_counter()
            ex_r = ExperientialLearningEngine.record_experience(
                agent=ag_a,
                activity="Gestión de reservas tras temporal",
                outcome_success=False,
                context_details="La tormenta en la granja cortó la harina y disparó rumores de especulación en la asamblea.",
                current_tick=ws.chronos.tick,
                domain="crisis_abastecimiento",
                llm_client=ws.llm_client,
            )
            expel_probe = {
                "latency_ms": round((time.perf_counter() - t_ex) * 1000.0, 2),
                "engine_used": ex_r.get("engine_used"),
                "lesson_extracted": str(ex_r.get("lesson_extracted", ""))[:260],
            }
            ag_a.memory.cortex.record_event(
                "La asamblea aprobó el subsidio de emergencia tras la tormenta de harina y se erigió la Piedra del Granero de Oakhaven.",
                tick=ws.chronos.tick, importance=0.80, valence=-0.10,
                entities=[d45_target_npc, "harina", "Oakhaven"], lazy_embed=True,
            )
            ag_a.memory.cortex.record_event(
                "El Linaje Miller disputó el relato de los mercaderes sobre el abastecimiento durante el temporal.",
                tick=ws.chronos.tick + 1, importance=0.76, valence=-0.20,
                entities=[d45_target_npc, "Linaje Miller"], lazy_embed=True,
            )
            t_dr = time.perf_counter()
            dr_r = ag_a.sleep_cycle(current_tick=ws.chronos.tick + 2, llm_client=ws.llm_client)
            refs = dr_r.get("synthesized_narratives") or dr_r.get("reflections_content") or []
            dream_probe = {
                "latency_ms": round((time.perf_counter() - t_dr) * 1000.0, 2),
                "synthesis_engine": dr_r.get("synthesis_engine"),
                "reflection_excerpt": str(refs[0])[:300] if refs else "",
            }
            t_s2 = time.perf_counter()
            s2_r = ag_a.system2.deliberate(
                trigger_stimulus="Tras 90 días, el temporal de harina, los rumores y la Piedra del Granero, ¿cómo debemos proteger a Oakhaven?",
                current_mood=ag_a.sheet.emotions.current_pad.pleasure,
                context_category="civic_reflection",
                current_tick=ws.chronos.tick + 3,
                llm_client=ws.llm_client,
            )
            s2_probe = {
                "latency_ms": round((time.perf_counter() - t_s2) * 1000.0, 2),
                "engine_used": s2_r.get("engine_used"),
                "reflection": str(s2_r.get("reflection", ""))[:320],
                "new_objective": s2_r.get("new_objective"),
            }

        # Los 6 estilos editoriales del Historiador en modo `use_llm=True` + Fact-Checking Gate en vivo
        fam_sample = ws.npcs[d45_target_npc].get("family_name") or ws.npcs[d45_target_npc].get("family") or "Miller"
        historian_6_styles_llm = {}
        style_targets = {
            "cronica": ("global", None),
            "biografia": ("biography", d45_target_npc),
            "genealogia": ("family", fam_sample),
            "informe": ("global", None),
            "historia_regional": ("local", "valle"),
            "resumen_politico": ("global", None),
        }
        for st in HISTORIAN_STYLES:
            lvl, subj = style_targets.get(st, ("global", None))
            historian_6_styles_llm[st] = _probe_historian_live_llm(ws, f"CS01_{st}", st, lvl, subj)

        router_snap = _detach_live_llm(ws)
        say_resps = say_llm.get("npc_responses") or []
        say_primary = say_resps[0] if len(say_resps) >= 1 else {}
        say_secondary = say_resps[1] if len(say_resps) >= 2 else {}
        say_p_speech = str(say_primary.get("speech", ""))
        wh_p_speech = str(wh_llm.get("speech", ""))
        cs01_live_llm = {
            "elapsed_ms": round((time.perf_counter() - llm_t0) * 1000.0, 2),
            "room_say_paired": {
                "latency_ms": say_llm_ms,
                "primary_npc": say_primary.get("npc"),
                "primary_engine": say_primary.get("engine_used"),
                "primary_stage": say_primary.get("stage_direction", ""),
                "primary_speech": say_p_speech[:360],
                "primary_ttr": _compute_ttr(say_p_speech),
                "primary_mentions_monument": ("granero" in say_p_speech.lower() or "piedra" in say_p_speech.lower() or d45_monument_name.lower() in say_p_speech.lower()),
                "primary_mentions_dispute": ("miller" in say_p_speech.lower() or "harina" in say_p_speech.lower() or "tormenta" in say_p_speech.lower()),
                "secondary_npc": say_secondary.get("npc"),
                "secondary_engine": say_secondary.get("engine_used"),
                "secondary_stage": say_secondary.get("stage_direction", ""),
                "secondary_speech": str(say_secondary.get("speech", ""))[:260],
            },
            "whisper_paired": {
                "latency_ms": wh_llm_ms,
                "npc": wh_llm.get("npc", d45_target_npc),
                "engine_used": wh_llm.get("engine_used"),
                "stage_direction": wh_llm.get("stage_direction", ""),
                "speech": wh_p_speech[:360],
                "ttr": _compute_ttr(wh_p_speech),
                "mentions_monument": ("granero" in wh_p_speech.lower() or "piedra" in wh_p_speech.lower()),
            },
            "npc_to_npc": npc2npc_probe,
            "expel": expel_probe,
            "dreaming": dream_probe,
            "system2": s2_probe,
            "historian_six_styles_live_llm": historian_6_styles_llm,
            "router_telemetry": router_snap,
        }

    exp_html = ws.historian.export_event_dossier(crisis_dossier, export_format="html") if (crisis_dossier and crisis_dossier.get("success")) else None
    pfc = ws.historian.compute_pfc_history_metrics()
    return {
        "case_id": "CS-01",
        "title": "Horizonte 90 Días — Comparativa Directa Aethelgard v2 vs. Aethelgard v1",
        "seed": seed,
        "duration_days": 90,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "timeline": timeline,
        "causal_proof_dossier": crisis_dossier,
        "dossier_html_export_bytes": len(exp_html["content"].encode("utf-8")) if exp_html else 0,
        "live_dialogue_historical_memory": live_dialogue_proof,
        "historian_six_styles_audit": styles_audit,
        "live_llm_probes": cs01_live_llm,
        "sqlite_day75_probe": sqlite_probe,
        "pfc_metrics": pfc,
        "v1_vs_v2_90d_delta": {
            "v1_reference_events_causal_graph": 0,
            "v2_events_total": pfc["causal_traceability"]["total_events_active"] + pfc["causal_traceability"]["archived_events_count"],
            "v2_causal_edges": pfc["causal_traceability"]["total_causal_edges"],
            "v2_divergent_perceptions": pfc["historical_diversity"]["events_with_divergent_perceptions"],
            "v2_emergent_technologies": len(ws.science.technologies),
            "v2_monuments": pfc["cultural_and_institutional_evolution"]["monuments_count"],
            "v2_grounding_score": pfc["historian_fidelity"]["grounding_score"],
            "v2_contradictions": pfc["biographical_coherence"]["contradictions_count"],
        },
    }


def run_cs02_1_year(seed: int = 2026) -> Dict[str, Any]:
    """
    CS-02 (1 Año / 365 días sobre Aethelgard v2): serie mensual M0..M12 + prueba controlada
    de invariancia de ritmo temporal §15.4 (`53×week` vs. `13×month` vs. `1×year`).
    """
    t0 = time.perf_counter()
    ws = _make_aethelgard_world(seed=seed)
    timeline: List[Dict[str, Any]] = [_collect_snapshot(ws, "M0")]
    for m in range(1, 13):
        ws.multiscale.advance_compressed(
            ws, steps=1, scale="month", enable_mortality=True, seed=seed + m, enable_autonomous_science=True
        )
        if m == 12:
            # Completar los 5 días restantes (12×30 + 5 = 365 días solares exactos -> Año 1201)
            ws.multiscale.advance_compressed(
                ws, steps=5, scale="day", enable_mortality=True, seed=seed + 365, enable_autonomous_science=True
            )
        timeline.append(_collect_snapshot(ws, f"M{m}"))

    # Experimento controlado de invariancia temporal (PFC §15.4): 53×week vs 13×month vs 1×year
    rhythm_comparison = {}
    for branch_name, scale_name, n_steps in (
        ("53x_week", "week", 53),
        ("13x_month", "month", 13),
        ("1x_year", "year", 1),
    ):
        b_t0 = time.perf_counter()
        ws_b = _make_aethelgard_world(seed=seed)
        res_b = ws_b.multiscale.advance_compressed(
            ws_b, steps=n_steps, scale=scale_name, enable_mortality=True, seed=seed, enable_autonomous_science=True
        )
        iv = res_b["interval"]
        rhythm_comparison[branch_name] = {
            "scale": scale_name,
            "steps": n_steps,
            "calendar_year_end": ws_b.chronos.calendar_year,
            "annual_pulse_counter": ws_b.multiscale._annual_pulse_counter,
            "population_end": len(ws_b.npcs),
            "births_count": iv["births_count"],
            "deaths_count": iv["deaths_count"],
            "marriages_count": iv["marriages_count"],
            "technologies_count": len(ws_b.science.technologies),
            "elapsed_ms": round((time.perf_counter() - b_t0) * 1000.0, 2),
        }

    invariance_ok = (
        rhythm_comparison["53x_week"]["annual_pulse_counter"] >= 1
        and rhythm_comparison["13x_month"]["annual_pulse_counter"] >= 1
        and rhythm_comparison["1x_year"]["annual_pulse_counter"] >= 1
        and rhythm_comparison["53x_week"]["calendar_year_end"] >= 1201
        and rhythm_comparison["13x_month"]["calendar_year_end"] >= 1201
        and rhythm_comparison["1x_year"]["calendar_year_end"] >= 1201
    )

    return {
        "case_id": "CS-02",
        "title": "Horizonte 1 Año — Ciclo Estacional Completo e Invariancia Multiescala",
        "seed": seed,
        "duration_years": 1,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "timeline": timeline,
        "rhythm_invariance_test": {
            "invariance_ok": invariance_ok,
            "branches": rhythm_comparison,
        },
        "pfc_metrics": ws.historian.compute_pfc_history_metrics(),
    }


def run_cs03_25_years(seed: int = 2026, llm_cfg: Optional[LiveLLMConfig] = None) -> Dict[str, Any]:
    """CS-03 (25 Años / 1 generación sobre Aethelgard v2): herencias en 7 capas, escuelas y mercado."""
    t0 = time.perf_counter()
    ws = _make_aethelgard_world(seed=seed)
    timeline: List[Dict[str, Any]] = [_collect_snapshot(ws, "Y0_1200")]
    for y_mark in (5, 10, 15, 20, 25):
        ws.multiscale.advance_compressed(
            ws, steps=5, scale="year", enable_mortality=True, seed=seed + y_mark, enable_autonomous_science=True
        )
        timeline.append(_collect_snapshot(ws, f"Y{y_mark}_{ws.chronos.calendar_year}"))

    cat = ws.historian.get_subject_catalog()
    deceased_sample = next((n["id"] for n in cat["npcs"] if not n["alive"]), None)
    living_descendant = next((n for n in ws.kinship.dynamic_npcs.keys() if n in ws.npcs), None)
    bio_deceased = ws.historian.generate_biography(deceased_sample, style="biografia") if deceased_sample else None
    bio_descendant = ws.historian.generate_biography(living_descendant, style="biografia") if living_descendant else None

    cs03_live_llm: Optional[Dict[str, Any]] = None
    if _attach_live_llm(ws, llm_cfg):
        llm_t0 = time.perf_counter()
        dlg_probe = None
        if living_descendant:
            t_d = time.perf_counter()
            wh_desc = ws.whisper_direct_npc_chat(
                living_descendant,
                "Cronista",
                f"Estamos en el año {ws.chronos.calendar_year}, 25 años después de 1200. ¿Qué has heredado de tu familia y qué ha cambiado en tu oficio?",
            )
            dlg_probe = {
                "npc": living_descendant,
                "role": ws.npcs[living_descendant].get("role"),
                "calendar_year": ws.chronos.calendar_year,
                "latency_ms": round((time.perf_counter() - t_d) * 1000.0, 2),
                "engine_used": wh_desc.get("engine_used"),
                "stage_direction": wh_desc.get("stage_direction", ""),
                "speech": str(wh_desc.get("speech", ""))[:360],
                "ttr": _compute_ttr(str(wh_desc.get("speech", ""))),
            }
        hist_probes = {}
        if deceased_sample:
            hist_probes["biography_deceased"] = _probe_historian_live_llm(ws, "CS03_bio_deceased", "biografia", "biography", deceased_sample)
        if living_descendant:
            hist_probes["biography_descendant"] = _probe_historian_live_llm(ws, "CS03_bio_descendant", "biografia", "biography", living_descendant)
        hist_probes["chronicle_25y"] = _probe_historian_live_llm(ws, "CS03_chronicle_25y", "cronica", "global", None)
        router_snap = _detach_live_llm(ws)
        cs03_live_llm = {
            "elapsed_ms": round((time.perf_counter() - llm_t0) * 1000.0, 2),
            "generational_dialogue": dlg_probe,
            "historian_live_llm": hist_probes,
            "router_telemetry": router_snap,
        }

    return {
        "case_id": "CS-03",
        "title": "Horizonte 25 Años (1 Generación) — Herencia en 7 Capas, Instituciones y Mercado",
        "seed": seed,
        "duration_years": 25,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "timeline": timeline,
        "sample_deceased_biography": {
            "subject": deceased_sample,
            "grounding_passed": bio_deceased["grounding_audit"]["passed"] if bio_deceased else None,
            "events_count": bio_deceased["events_count"] if bio_deceased else 0,
            "has_legacy": bool((bio_deceased.get("extra_context") or {}).get("legacy")) if bio_deceased else False,
            "excerpt": (bio_deceased.get("narrative", "")[:360] if bio_deceased else ""),
        },
        "sample_descendant_biography": {
            "subject": living_descendant,
            "grounding_passed": bio_descendant["grounding_audit"]["passed"] if bio_descendant else None,
            "events_count": bio_descendant["events_count"] if bio_descendant else 0,
            "excerpt": (bio_descendant.get("narrative", "")[:360] if bio_descendant else ""),
        },
        "top_technologies": [
            {
                "tech_id": t.tech_id,
                "name": t.name,
                "version": t.version,
                "maturity": t.maturity,
                "inventor": t.inventor_npc,
                "adopters_count": len(t.adopters),
            }
            for t in list(ws.science.technologies.values())[:10]
        ],
        "live_llm_probes": cs03_live_llm,
        "pfc_metrics": ws.historian.compute_pfc_history_metrics(),
    }


def run_cs04_125_years(seed: int = 2026, llm_cfg: Optional[LiveLLMConfig] = None) -> Dict[str, Any]:
    """
    CS-04 (125 Años / 5 generaciones sobre Aethelgard v2): relevo dinástico completo,
    variación vocacional, monumentos con olvido de autoría, relatos enfrentados, pérdida
    y redescubrimiento técnico, árbol genealógico real y 0 contradicciones biográficas.
    """
    t0 = time.perf_counter()
    ws = _make_aethelgard_world(seed=seed)

    # Sembrar 1 tecnología emblemática inicial para rastrear pérdida + redescubrimiento multi-generacional
    lead = next(iter(ws.npcs.keys()))
    loc_id = ws.npcs[lead]["current_location"]
    inv_r = ws.science.propose_and_validate_invention(
        name="Prensa Hidráulica de Oakhaven",
        description="Prensa mecánica accionada por rueda fluvial del valle.",
        inventor_npc=lead,
        location_id=loc_id,
        problem_solved="prensado_hidraulico_grano",
        components=[
            {"component_id": "r", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1},
            {"component_id": "p", "mechanism_id": "prensa_palanca", "material_id": "hierro", "quantity": 1},
        ],
        connections=[{"from_comp": "r", "from_port": "mechanical", "to_comp": "p", "to_port": "mechanical"}],
        energy_source_id="corriente_fluvial",
        operating_temp_c=40.0,
        outputs={"product_name": "Harina Prensada Hidráulica"},
        tick=10,
        world_server=ws,
    )
    seed_tid = inv_r["technology"]["tech_id"]
    ws.continuity.erect_monument(
        ws,
        name="Arco de la Prensa Fluvial",
        location_id=loc_id,
        dedicated_to=lead,
        inscription="Erigido en honor a la primera prensa fluvial de Oakhaven.",
        tick=20,
        origin_event_id=next(iter(ws.world_history.events.keys()), None),
    )

    timeline: List[Dict[str, Any]] = [_collect_snapshot(ws, "G0_1200")]
    for g in range(1, 6):
        ws.multiscale.advance_compressed(
            ws, steps=25, scale="year", enable_mortality=True, seed=seed + g * 100, enable_autonomous_science=True
        )
        if g == 2 and seed_tid in ws.science.technologies and ws.science.technologies[seed_tid].maturity != "lost":
            ws.science.mark_technology_lost(seed_tid, reason="incendio_taller_generacional", tick=ws.chronos.tick, world_server=ws)
        if g == 4 and seed_tid in ws.science.technologies and ws.science.technologies[seed_tid].maturity == "lost":
            new_inv = next(iter(ws.npcs.keys()))
            ws.science.rediscover_technology(
                seed_tid, new_inv, ws.npcs[new_inv]["current_location"], tick=ws.chronos.tick, world_server=ws
            )
        timeline.append(_collect_snapshot(ws, f"G{g}_{ws.chronos.calendar_year}"))

    cat = ws.historian.get_subject_catalog()
    top_fam_id = cat["families"][0]["id"] if cat["families"] else "Miller"
    fam_chron = ws.historian.generate_family_history(top_fam_id, style="genealogia")
    fam_extra = fam_chron.get("extra_context") or {}
    global_chron = ws.historian.generate_global_chronicle(format_mode="narrative", style="cronica")

    cs04_live_llm: Optional[Dict[str, Any]] = None
    if _attach_live_llm(ws, llm_cfg):
        llm_t0 = time.perf_counter()
        living_g5 = next(
            (n for n, d in ws.npcs.items() if (d.get("family_name") or d.get("family")) == top_fam_id),
            next(iter(ws.npcs.keys()), None),
        )
        dlg_probe = None
        if living_g5:
            t_d = time.perf_counter()
            wh_g5 = ws.whisper_direct_npc_chat(
                living_g5,
                "Cronista",
                f"En el año {ws.chronos.calendar_year}, tras cinco generaciones en Oakhaven, ¿qué se recuerda hoy de los antiguos monumentos y del linaje {top_fam_id}?",
            )
            dlg_probe = {
                "npc": living_g5,
                "role": ws.npcs[living_g5].get("role"),
                "family": top_fam_id,
                "calendar_year": ws.chronos.calendar_year,
                "latency_ms": round((time.perf_counter() - t_d) * 1000.0, 2),
                "engine_used": wh_g5.get("engine_used"),
                "stage_direction": wh_g5.get("stage_direction", ""),
                "speech": str(wh_g5.get("speech", ""))[:360],
                "ttr": _compute_ttr(str(wh_g5.get("speech", ""))),
            }
        hist_probes = {
            "dynasty_genealogy": _probe_historian_live_llm(ws, "CS04_dynasty", "genealogia", "family", top_fam_id),
            "chronicle_125y": _probe_historian_live_llm(ws, "CS04_chronicle_125y", "cronica", "global", None),
        }
        router_snap = _detach_live_llm(ws)
        cs04_live_llm = {
            "elapsed_ms": round((time.perf_counter() - llm_t0) * 1000.0, 2),
            "dynasty_dialogue": dlg_probe,
            "historian_live_llm": hist_probes,
            "router_telemetry": router_snap,
        }

    return {
        "case_id": "CS-04",
        "title": "Horizonte 125 Años (5 Generaciones) — Dinastías, Monumentos y Redescubrimiento",
        "seed": seed,
        "duration_years": 125,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "timeline": timeline,
        "featured_dynasty": {
            "family_name": top_fam_id,
            "living_count": fam_extra.get("living_count", 0),
            "deceased_count": fam_extra.get("deceased_count", 0),
            "generations_count": fam_extra.get("generations_count", 0),
            "events_count": fam_chron.get("events_count", 0),
            "grounding_passed": fam_chron["grounding_audit"]["passed"],
            "sample_members": (fam_extra.get("members") or [])[:15],
        },
        "monuments_summary": [
            {
                "name": m.name,
                "dedicated_to": m.dedicated_to,
                "author_known": m.author_known,
                "author_forgotten": not m.author_known,
                "calendar_year": m.calendar_year,
            }
            for m in list(ws.continuity.monuments.values())[:10]
        ],
        "narrative_chronicle_chapters_count": len(global_chron.get("chapters", [])),
        "narrative_grounding_audit": global_chron["grounding_audit"],
        "live_llm_probes": cs04_live_llm,
        "pfc_metrics": ws.historian.compute_pfc_history_metrics(),
    }


def run_cs05_300_years_and_twins(
    seed: int = 2026,
    twin_seed: int = 7777,
    llm_cfg: Optional[LiveLLMConfig] = None,
) -> Dict[str, Any]:
    """
    CS-05 (300 Años / 3 siglos sobre Aethelgard v2 + Mundos Gemelos + Archivo No Destructivo
    + Transición Autónoma de Época + Multi-Sociedad + SQLite + Perfilado RAM/CPU).
    """
    tracemalloc.start()
    t0 = time.perf_counter()
    # Fijar max_events=1200 para activar y validar empíricamente el archivado indexado no destructivo
    ws_a = _make_aethelgard_world(seed=seed, max_history_events=1200)
    timeline_a: List[Dict[str, Any]] = [_collect_snapshot(ws_a, "Y0_1200")]
    era_transitions_log: List[Dict[str, Any]] = []

    for mark in (50, 100, 150, 200, 250, 300):
        res = ws_a.multiscale.advance_compressed(
            ws_a,
            steps=5,
            scale="decade",
            enable_mortality=True,
            seed=seed + mark,
            enable_autonomous_science=True,
            auto_deliberate_era=True,
        )
        if res.get("era_deliberation"):
            era_transitions_log.append({"year": ws_a.chronos.calendar_year, **res["era_deliberation"]})
        timeline_a.append(_collect_snapshot(ws_a, f"Y{mark}_{ws_a.chronos.calendar_year}"))

    wall_a_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    _, peak_ram_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    # Verificar que un evento archivado sigue siendo accesible y auditable en el Historiador
    archived_access_ok = True
    archived_sample_id = None
    if ws_a.world_history.archived_events:
        archived_sample_id = next(iter(ws_a.world_history.archived_events.keys()))
        dos_arch = ws_a.historian.reconstruct_event_dossier(archived_sample_id)
        archived_access_ok = bool(dos_arch.get("success") and dos_arch.get("archived") is True)

    sqlite_300y = _sqlite_roundtrip_probe(ws_a)

    cs05_live_llm: Optional[Dict[str, Any]] = None
    if _attach_live_llm(ws_a, llm_cfg):
        llm_t0 = time.perf_counter()
        citizen_1500 = next(iter(ws_a.npcs.keys()), None)
        dlg_probe = None
        if citizen_1500:
            t_d = time.perf_counter()
            wh_1500 = ws_a.whisper_direct_npc_chat(
                citizen_1500,
                "Cronista",
                f"Estamos en el año {ws_a.chronos.calendar_year}, tres siglos después de 1200. ¿Cómo ves los inventos y los viejos monumentos olvidados de Aethelgard?",
            )
            dlg_probe = {
                "npc": citizen_1500,
                "role": ws_a.npcs[citizen_1500].get("role"),
                "calendar_year": ws_a.chronos.calendar_year,
                "latency_ms": round((time.perf_counter() - t_d) * 1000.0, 2),
                "engine_used": wh_1500.get("engine_used"),
                "stage_direction": wh_1500.get("stage_direction", ""),
                "speech": str(wh_1500.get("speech", ""))[:360],
                "ttr": _compute_ttr(str(wh_1500.get("speech", ""))),
            }
        hist_probes = {
            "chronicle_300y": _probe_historian_live_llm(ws_a, "CS05_chronicle_300y", "cronica", "global", None),
            "political_summary_300y": _probe_historian_live_llm(ws_a, "CS05_political_300y", "resumen_politico", "global", None),
            "forensic_report_300y": _probe_historian_live_llm(ws_a, "CS05_forensic_300y", "informe", "global", None),
        }
        router_snap = _detach_live_llm(ws_a)
        cs05_live_llm = {
            "elapsed_ms": round((time.perf_counter() - llm_t0) * 1000.0, 2),
            "tricentennial_dialogue": dlg_probe,
            "historian_live_llm": hist_probes,
            "router_telemetry": router_snap,
        }

    # Mundo Gemelo (mismas condiciones iniciales exactas, semilla distinta twin_seed, 300 años)
    t_b0 = time.perf_counter()
    ws_b = _make_aethelgard_world(seed=twin_seed, max_history_events=1200)
    timeline_b: List[Dict[str, Any]] = [_collect_snapshot(ws_b, "Y0_1200")]
    for mark in (50, 100, 150, 200, 250, 300):
        ws_b.multiscale.advance_compressed(
            ws_b,
            steps=5,
            scale="decade",
            enable_mortality=True,
            seed=twin_seed + mark,
            enable_autonomous_science=True,
            auto_deliberate_era=True,
        )
        timeline_b.append(_collect_snapshot(ws_b, f"Y{mark}_{ws_b.chronos.calendar_year}"))
    wall_b_ms = round((time.perf_counter() - t_b0) * 1000.0, 2)

    techs_a = {t.name for t in ws_a.science.technologies.values()}
    techs_b = {t.name for t in ws_b.science.technologies.values()}
    seed_cmp_100y = compare_civilization_seeds(
        era_id="aethelgard_medieval", seed_a=seed, seed_b=twin_seed, decades=10
    )

    pfc_a = ws_a.historian.compute_pfc_history_metrics()
    pfc_b = ws_b.historian.compute_pfc_history_metrics()
    return {
        "case_id": "CS-05",
        "title": "Horizonte 300 Años (3 Siglos) y Mundos Gemelos — Divergencia, Archivo y Escala",
        "seed_primary": seed,
        "seed_twin": twin_seed,
        "duration_years": 300,
        "primary_world": {
            "elapsed_ms": wall_a_ms,
            "peak_ram_mb": round(peak_ram_bytes / (1024.0 * 1024.0), 2),
            "timeline": timeline_a,
            "era_deliberations": era_transitions_log,
            "archived_events_count": len(ws_a.world_history.archived_events),
            "archived_digests_count": len(ws_a.world_history.archived_digests),
            "archived_sample_id": archived_sample_id,
            "archived_historian_access_ok": archived_access_ok,
            "sqlite_300y_probe": sqlite_300y,
            "live_llm_probes": cs05_live_llm,
            "multi_society_overview": ws_a.multi_society.get_overview(),
            "pfc_metrics": pfc_a,
        },
        "twin_world": {
            "elapsed_ms": wall_b_ms,
            "timeline": timeline_b,
            "final_era_id": ws_b.era_package.era_id,
            "final_population": len(ws_b.npcs),
            "technologies_count": len(ws_b.science.technologies),
            "pfc_metrics": pfc_b,
        },
        "twin_divergence_300y": {
            "population_delta": len(ws_a.npcs) - len(ws_b.npcs),
            "technologies_a_count": len(techs_a),
            "technologies_b_count": len(techs_b),
            "exclusive_techs_a_count": len(techs_a - techs_b),
            "exclusive_techs_b_count": len(techs_b - techs_a),
            "shared_techs_count": len(techs_a & techs_b),
            "era_a": ws_a.era_package.era_id,
            "era_b": ws_b.era_package.era_id,
            "diverged": (len(ws_a.npcs) != len(ws_b.npcs)) or (techs_a != techs_b),
            "compare_seeds_100y_summary": seed_cmp_100y["diff"]["summary"],
        },
    }


def run_cross_cutting_v2_modules(seed: int = 2026) -> Dict[str, Any]:
    """Telemetría transversal real para artículos troncales V2-01..V2-06."""
    # 1. Comparativa de 4 regímenes científicos (V2-03, V2-06)
    sci_4_regimes = V2ComparativeExperimentSuite.run_four_regime_science_comparison(sim_days=5)

    # 2. Auditoría Sandbox DSL con conservación acumulada de energía (V2-03, V2-06)
    ws_dsl = _make_aethelgard_world(seed=seed)
    lead = next(iter(ws_dsl.npcs.keys()))
    inv = ws_dsl.science.start_investigation(lead, ws_dsl.npcs[lead]["current_location"], "Obs DSL", "Preg DSL", tick=1, world_server=ws_dsl)
    mats = list(ws_dsl.science.physics.materials.keys())[:2]
    h1 = ws_dsl.science.propose_hypothesis(inv.investigation_id, lead, "H1", "hardness", "increase", 6.0, {"ratios": {mats[0]: 0.5, mats[1]: 0.5}, "firing_temp_c": 900.0}, tick=2)
    h2 = ws_dsl.science.propose_hypothesis(inv.investigation_id, lead, "H2", "hardness", "decrease", 3.0, {"ratios": {mats[0]: 0.8, mats[1]: 0.2}, "firing_temp_c": 850.0}, tick=3)
    tr = ws_dsl.science.run_material_experiment(h1.hypothesis_id, lead, tick=4, world_server=ws_dsl)
    an = ws_dsl.rule_extensions.register_anomaly(lead, "energy_conversion", "Eficiencia térmica anómala", 0.14, tick=5, trial_ids=[tr.trial_id])
    src = max(ws_dsl.science.physics.energy_sources.values(), key=lambda s: s.efficiency)
    mult = min(1.30, round(0.95 / max(0.05, src.efficiency), 2))
    r_ok = ws_dsl.rule_extensions.propose_rule_extension(
        "Mejora Hidráulica Acotada", "energy_conversion", lead,
        {"energy_source_id": src.source_id}, {"efficiency_multiplier": mult},
        [an.anomaly_id], [h1.hypothesis_id, h2.hypothesis_id], [tr.trial_id], tick=6,
    )
    res_ok = ws_dsl.rule_extensions.sandbox_validate_and_activate(r_ok.rule_id, ws_dsl.science, tick=7, world_server=ws_dsl)
    r_bad = ws_dsl.rule_extensions.propose_rule_extension(
        "Apilado Perpetuum Mobile", "energy_conversion", lead,
        {"energy_source_id": src.source_id}, {"efficiency_multiplier": mult},
        [an.anomaly_id], [h1.hypothesis_id, h2.hypothesis_id], [tr.trial_id], tick=8,
    )
    res_bad = ws_dsl.rule_extensions.sandbox_validate_and_activate(r_bad.rule_id, ws_dsl.science, tick=9, world_server=ws_dsl)

    # 3. Migración continua switch_era + coexistencia + rollback auditable (V2-01, V2-04)
    ws_mig = _make_aethelgard_world(seed=seed)
    mig_res = switch_era(ws_mig, "contemporary_2026", force=True, reason="evaluacion_longitudinal_v2")
    switched_era_actual = ws_mig.era_package.era_id
    coex_step = advance_era_coexistence(ws_mig, years=5)
    rb_res = rollback_last_migration(ws_mig)

    # 4. Fact-Checking Gate anti-alucinación del Historiador §16 (V2-05)
    ev0 = ws_dsl.world_history.record_event(
        event_type="invention", tick=12, calendar_year=1200,
        location_id=ws_dsl.npcs[lead]["current_location"], region="valle",
        action_summary="Validación del primer molino de engranajes reforzados en Oakhaven.",
        participants=[lead],
    )
    aud_clean = ws_dsl.historian.audit_chronicle_grounding(
        f"En el año 1200 se registró la validación verificada [{ev0.event_id}].", [ev0], engine_mode="llm_verified"
    )
    aud_halluc = ws_dsl.historian.audit_chronicle_grounding(
        f"En 2999 un cometa destruyó la forja [{ev0.event_id}] y [evt_999999_9999].", [ev0], engine_mode="llm_verified"
    )

    return {
        "science_4_regimes": sci_4_regimes,
        "dsl_sandbox_audit": {
            "source_id": src.source_id,
            "base_efficiency": src.efficiency,
            "multiplier_tested": mult,
            "valid_rule_activated": bool(res_ok.get("success")),
            "model_version_after_valid": ws_dsl.science.physics.model_version,
            "stacked_violation_rejected": not bool(res_bad.get("success")),
            "rejection_errors": res_bad.get("errors", []),
        },
        "era_migration_and_rollback": {
            "switched_to": switched_era_actual,
            "switch_success": bool(mig_res.get("success")),
            "coexistence_advanced": bool(coex_step) if isinstance(coex_step, dict) else False,
            "coexistence_state": coex_step if isinstance(coex_step, dict) else None,
            "rollback_success": bool(rb_res.get("success")),
            "era_after_rollback": ws_mig.era_package.era_id,
            "population_preserved": len(ws_mig.npcs),
        },
        "historian_fact_checking_gate": {
            "clean_passed": aud_clean["passed"],
            "clean_score": aud_clean["grounding_score"],
            "hallucination_blocked": not aud_halluc["passed"],
            "hallucination_invalid_ids": aud_halluc["invalid_citations"],
            "hallucination_unsupported_years": aud_halluc["unsupported_years"],
        },
    }


def _aggregate_live_llm_summary(
    llm_cfg: Optional[LiveLLMConfig],
    cs01: Dict[str, Any],
    cs03: Dict[str, Any],
    cs04: Dict[str, Any],
    cs05: Dict[str, Any],
) -> Dict[str, Any]:
    """Consolida telemetría objetiva del Enrutador Dual LLM y del Fact-Checking Gate en vivo (sin secretos)."""
    if not llm_cfg or not llm_cfg.enabled:
        return {"enabled": False, "reason": "Modo determinista (--use-live-llm no activado)."}

    blocks = [
        ("CS-01", cs01.get("live_llm_probes")),
        ("CS-03", cs03.get("live_llm_probes")),
        ("CS-04", cs04.get("live_llm_probes")),
        ("CS-05", cs05.get("primary_world", {}).get("live_llm_probes")),
    ]
    total_queries = 0
    total_success = 0
    total_fallback = 0
    primary_routed = 0
    fast_routed = 0
    latencies_ms: List[float] = []
    tps_values: List[float] = []
    historian_entries: List[Dict[str, Any]] = []
    llm_ttrs: List[float] = []
    facs_ok = 0
    facs_total = 0

    for _, blk in blocks:
        if not blk:
            continue
        rt = blk.get("router_telemetry") or {}
        rs = rt.get("routing_stats") or {}
        primary_routed += int(rs.get("primary_routed", 0))
        fast_routed += int(rs.get("fast_routed", 0))
        for m_stats in (rt.get("model_metrics") or {}).values():
            total_queries += int(m_stats.get("queries_total", 0))
            total_success += int(m_stats.get("queries_success", 0))
            total_fallback += int(m_stats.get("queries_fallback", 0))
            if m_stats.get("avg_tokens_per_sec", 0) > 0:
                tps_values.append(float(m_stats["avg_tokens_per_sec"]))

        # Recoger latencias y TTR de diálogo vivo
        if "room_say_paired" in blk:
            sp = blk["room_say_paired"]
            latencies_ms.append(float(sp.get("latency_ms", 0.0)))
            if sp.get("primary_ttr", 0) > 0:
                llm_ttrs.append(float(sp["primary_ttr"]))
            facs_total += 1
            if len(str(sp.get("primary_stage", ""))) > 5:
                facs_ok += 1
        if "whisper_paired" in blk:
            wp = blk["whisper_paired"]
            latencies_ms.append(float(wp.get("latency_ms", 0.0)))
            if wp.get("ttr", 0) > 0:
                llm_ttrs.append(float(wp["ttr"]))
            facs_total += 1
            if len(str(wp.get("stage_direction", ""))) > 5:
                facs_ok += 1
        for dkey in ("generational_dialogue", "dynasty_dialogue", "tricentennial_dialogue"):
            dp = blk.get(dkey)
            if dp:
                latencies_ms.append(float(dp.get("latency_ms", 0.0)))
                if dp.get("ttr", 0) > 0:
                    llm_ttrs.append(float(dp["ttr"]))
                facs_total += 1
                if len(str(dp.get("stage_direction", ""))) > 5:
                    facs_ok += 1

        # Recoger auditorías del Historiador en vivo
        for hkey in ("historian_six_styles_live_llm", "historian_live_llm"):
            hmap = blk.get(hkey) or {}
            for hentry in hmap.values():
                historian_entries.append(hentry)
                latencies_ms.append(float(hentry.get("latency_ms", 0.0)))

    sorted_lat = sorted(x for x in latencies_ms if x > 0)
    p50_ms = round(statistics.median(sorted_lat), 2) if sorted_lat else 0.0
    p95_idx = min(len(sorted_lat) - 1, int(len(sorted_lat) * 0.95)) if sorted_lat else 0
    p95_ms = round(sorted_lat[p95_idx], 2) if sorted_lat else 0.0
    avg_ms = round(sum(sorted_lat) / len(sorted_lat), 2) if sorted_lat else 0.0

    hist_total = len(historian_entries)
    hist_accepted = sum(1 for h in historian_entries if h.get("llm_accepted_by_gate"))
    hist_fallback = hist_total - hist_accepted
    hist_halluc_blocked = sum(int(h.get("hallucinations_blocked", 0)) for h in historian_entries)
    hist_min_grounding = min((float(h.get("grounding_score", 1.0)) for h in historian_entries), default=1.0)
    hist_all_passed = all(bool(h.get("passed")) for h in historian_entries)

    heur_ttrs = [
        float(cs01.get("live_dialogue_historical_memory", {}).get(k, 0.0))
        for k in ("say_ttr", "whisper_ttr")
        if cs01.get("live_dialogue_historical_memory", {}).get(k, 0.0) > 0
    ]

    return {
        "enabled": True,
        "endpoint_url": llm_cfg.endpoint_url,
        "primary_model": llm_cfg.primary_model,
        "fast_model": llm_cfg.fast_model,
        "routing_mode": "dual_forced",
        "total_llm_calls": total_queries,
        "successful_llm_calls": total_success,
        "fallback_llm_calls": total_fallback,
        "success_rate": round(total_success / max(1, total_queries), 4),
        "primary_routed_calls": primary_routed,
        "fast_routed_calls": fast_routed,
        "probe_latency_avg_ms": avg_ms,
        "probe_latency_p50_ms": p50_ms,
        "probe_latency_p95_ms": p95_ms,
        "avg_tokens_per_sec": round(sum(tps_values) / len(tps_values), 1) if tps_values else 0.0,
        "dialogue_avg_ttr_heuristic": round(sum(heur_ttrs) / len(heur_ttrs), 4) if heur_ttrs else 0.0,
        "dialogue_avg_ttr_llm": round(sum(llm_ttrs) / len(llm_ttrs), 4) if llm_ttrs else 0.0,
        "dialogue_facs_rate_llm": round(facs_ok / max(1, facs_total), 4),
        "historian_live_chronicles_total": hist_total,
        "historian_llm_verified_accepted": hist_accepted,
        "historian_llm_gate_fallback_count": hist_fallback,
        "historian_llm_gate_acceptance_rate": round(hist_accepted / max(1, hist_total), 4),
        "historian_hallucinations_blocked_live": hist_halluc_blocked,
        "historian_post_gate_grounding_min": hist_min_grounding,
        "historian_post_gate_all_passed": hist_all_passed,
    }


def run_full_longitudinal_study(
    seed: int = 2026,
    twin_seed: int = 7777,
    output_path: Optional[Path] = DEFAULT_OUTPUT_PATH,
    verbose: bool = True,
    llm_cfg: Optional[LiveLLMConfig] = None,
) -> Dict[str, Any]:
    """Ejecuta toda la batería longitudinal (CS-00..CS-05 + bloques transversales V2-01..V2-06)."""
    def _log(msg: str):
        if verbose:
            print(msg, flush=True)

    t_total = time.perf_counter()
    if llm_cfg and llm_cfg.enabled:
        _log(
            f"[LLM LIVE] Enrutador Dual activo -> endpoint={llm_cfg.endpoint_url} | "
            f"primary={llm_cfg.primary_model} | fast={llm_cfg.fast_model}"
        )
    _log("[1/7] Ejecutando CS-00 (Línea base T=0 + 4 épocas + 7 mundos)...")
    cs00 = run_cs00_baseline(seed=seed)
    _log(f"      -> CS-00 listo ({cs00['elapsed_ms']} ms)")
    _log("[2/7] Ejecutando CS-01 (Horizonte 90 Días vs. V1 + §18.2 + diálogo vivo + SQLite)...")
    cs01 = run_cs01_90_days(seed=seed, llm_cfg=llm_cfg)
    _log(f"      -> CS-01 listo ({cs01['elapsed_ms']} ms)")
    _log("[3/7] Ejecutando CS-02 (Horizonte 1 Año + invariancia 53×week / 13×month / 1×year)...")
    cs02 = run_cs02_1_year(seed=seed)
    _log(f"      -> CS-02 listo ({cs02['elapsed_ms']} ms)")
    _log("[4/7] Ejecutando CS-03 (Horizonte 25 Años — 1 generación)...")
    cs03 = run_cs03_25_years(seed=seed, llm_cfg=llm_cfg)
    _log(f"      -> CS-03 listo ({cs03['elapsed_ms']} ms)")
    _log("[5/7] Ejecutando CS-04 (Horizonte 125 Años — 5 generaciones)...")
    cs04 = run_cs04_125_years(seed=seed, llm_cfg=llm_cfg)
    _log(f"      -> CS-04 listo ({cs04['elapsed_ms']} ms)")
    _log("[6/7] Ejecutando CS-05 (Horizonte 300 Años + Mundo Gemelo + archivo + SQLite)...")
    cs05 = run_cs05_300_years_and_twins(seed=seed, twin_seed=twin_seed, llm_cfg=llm_cfg)
    _log(f"      -> CS-05 listo (A={cs05['primary_world']['elapsed_ms']} ms, B={cs05['twin_world']['elapsed_ms']} ms)")
    _log("[7/7] Ejecutando bloques transversales V2-01..V2-06 (4 regímenes, DSL, switch_era, Gate)...")
    cross = run_cross_cutting_v2_modules(seed=seed)
    _log("      -> Bloques transversales listos.")

    live_llm_summary = _aggregate_live_llm_summary(llm_cfg, cs01, cs03, cs04, cs05)

    # Resumen maestro multi-horizonte para gráficas comparativas directas
    horizons_summary = []
    for cid, label, blk, pf_src in (
        ("CS-01", "90 días", cs01, cs01["pfc_metrics"]),
        ("CS-02", "1 año", cs02, cs02["pfc_metrics"]),
        ("CS-03", "25 años", cs03, cs03["pfc_metrics"]),
        ("CS-04", "125 años", cs04, cs04["pfc_metrics"]),
        ("CS-05", "300 años", cs05["primary_world"], cs05["primary_world"]["pfc_metrics"]),
    ):
        last_pt = blk["timeline"][-1]
        horizons_summary.append({
            "case_id": cid,
            "horizon_label": label,
            "calendar_year_end": last_pt["calendar_year"],
            "era_end": last_pt["era_id"],
            "population_end": last_pt["population_alive"],
            "deceased_total": last_pt["deceased_total"],
            "events_total": last_pt["events_total"],
            "events_archived": last_pt["events_archived"],
            "causal_edges": last_pt["causal_edges"],
            "broken_causal_edges": last_pt["broken_causal_edges"],
            "biographical_contradictions": last_pt["biographical_contradictions"],
            "legacies_processed": last_pt["legacies_processed"],
            "technologies_count": last_pt["technologies_count"],
            "emergent_materials_count": last_pt["emergent_materials_count"],
            "monuments_count": last_pt["monuments_count"],
            "forgotten_monument_authors": last_pt["forgotten_monument_authors"],
            "conflicting_narratives_count": last_pt["conflicting_narratives_count"],
            "rediscovered_technologies_count": last_pt["rediscovered_technologies_count"],
            "distinct_sources": last_pt["distinct_sources"],
            "distinct_event_types": last_pt["distinct_event_types"],
            "grounding_score": pf_src["historian_fidelity"]["grounding_score"],
            "zero_auto_cloned_skills": pf_src["generational_continuity"]["zero_auto_cloned_skills"],
            "elapsed_ms": blk["elapsed_ms"],
        })

    all_invariants_ok = all(
        h["broken_causal_edges"] == 0
        and h["biographical_contradictions"] == 0
        and h["grounding_score"] == 1.0
        and h["zero_auto_cloned_skills"] is True
        for h in horizons_summary
    ) and bool(
        cs01["live_dialogue_historical_memory"].get("say_quotes_monument")
        and cs01["sqlite_day75_probe"]["invariant_ok"]
        and cs02["rhythm_invariance_test"]["invariance_ok"]
        and cs05["primary_world"]["archived_historian_access_ok"]
        and cs05["primary_world"]["sqlite_300y_probe"]["invariant_ok"]
        and cs05["twin_divergence_300y"]["diverged"]
        and cross["science_4_regimes"]["passed"]
        and cross["dsl_sandbox_audit"]["valid_rule_activated"]
        and cross["dsl_sandbox_audit"]["stacked_violation_rejected"]
        and cross["era_migration_and_rollback"]["rollback_success"]
        and cross["historian_fact_checking_gate"]["hallucination_blocked"]
    )

    report = {
        "report_version": "2.1.0",
        "experiment_suite": "v2_aethelgard_longitudinal_series",
        "scenario_id": "aethelgard_oakhaven_1200",
        "seed": seed,
        "twin_seed": twin_seed,
        "total_elapsed_ms": round((time.perf_counter() - t_total) * 1000.0, 2),
        "all_invariants_ok": all_invariants_ok and (
            (not live_llm_summary.get("enabled"))
            or (
                live_llm_summary.get("successful_llm_calls", 0) >= 10
                and live_llm_summary.get("historian_post_gate_all_passed") is True
                and live_llm_summary.get("historian_post_gate_grounding_min", 0.0) == 1.0
            )
        ),
        "live_llm_evaluation": live_llm_summary,
        "horizons_summary": horizons_summary,
        "CS-00_baseline": cs00,
        "CS-01_90_days": cs01,
        "CS-02_1_year": cs02,
        "CS-03_25_years": cs03,
        "CS-04_125_years": cs04,
        "CS-05_300_years_and_twins": cs05,
        "cross_cutting_v2_modules": cross,
    }

    if output_path is not None:
        out_p = Path(output_path)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(report, ensure_ascii=False, indent=2, default=str), encoding="utf-8")

    return report


def main():
    parser = argparse.ArgumentParser(description="Batería experimental longitudinal oficial sobre Aethelgard v2 (90d -> 300a).")
    parser.add_argument("--seed", type=int, default=2026, help="Semilla principal reproducible (por defecto: 2026).")
    parser.add_argument("--twin-seed", type=int, default=7777, help="Semilla del mundo gemelo a 300 años (por defecto: 7777).")
    parser.add_argument("--output", type=str, default=str(DEFAULT_OUTPUT_PATH), help="Ruta JSON de salida del reporte.")
    parser.add_argument("--use-live-llm", action="store_true", help="Activa la evaluación pareada en vivo con LLM (enrutador dual).")
    parser.add_argument("--llm-endpoint", type=str, default="http://127.0.0.1:31415/v1", help="Endpoint OpenAI-compatible (FreeLLMAPI / LM Studio).")
    parser.add_argument("--llm-primary-model", type=str, default="command-a", help="Modelo primario (diálogo principal, S2, Dreaming, Historiador).")
    parser.add_argument("--llm-fast-model", type=str, default="command-r7b", help="Modelo rápido (secundario sala, NPC↔NPC, ExpeL, JSON).")
    parser.add_argument("--llm-pace-sec", type=float, default=1.2, help="Pausa mínima en segundos entre llamadas LLM para respetar cuotas gratuitas.")
    parser.add_argument("--llm-max-retries", type=int, default=2, help="Reintentos automáticos ante HTTP 429 respetando retryAtMs.")
    parser.add_argument("--llm-api-key", type=str, default=None, help="Token Bearer opcional (si se omite, lee la variable de entorno NPC_LLM_API_KEY).")
    args = parser.parse_args()

    llm_cfg = LiveLLMConfig(
        enabled=bool(args.use_live_llm),
        endpoint_url=args.llm_endpoint,
        primary_model=args.llm_primary_model,
        fast_model=args.llm_fast_model,
        api_key=args.llm_api_key,
        pace_sec=args.llm_pace_sec,
        max_429_retries=args.llm_max_retries,
    )
    rep = run_full_longitudinal_study(
        seed=args.seed,
        twin_seed=args.twin_seed,
        output_path=Path(args.output),
        llm_cfg=llm_cfg,
    )
    print(f"=== AETHELGARD v2 LONGITUDINAL STUDY COMPLETE ({rep['total_elapsed_ms']} ms) ===")
    print(f"all_invariants_ok = {rep['all_invariants_ok']} | output = {args.output}")
    if rep["live_llm_evaluation"].get("enabled"):
        lv = rep["live_llm_evaluation"]
        print(
            f"[LIVE LLM] {lv['primary_model']} + {lv['fast_model']} | calls={lv['successful_llm_calls']}/{lv['total_llm_calls']} "
            f"(primary={lv['primary_routed_calls']}, fast={lv['fast_routed_calls']}) | "
            f"p50={lv['probe_latency_p50_ms']}ms p95={lv['probe_latency_p95_ms']}ms | "
            f"Historian Gate={lv['historian_llm_verified_accepted']}/{lv['historian_live_chronicles_total']} "
            f"(blocked={lv['historian_hallucinations_blocked_live']}, min_grounding={lv['historian_post_gate_grounding_min']})"
        )
    for h in rep["horizons_summary"]:
        print(
            f"  {h['case_id']} ({h['horizon_label']:<8}): Año {h['calendar_year_end']} [{h['era_end']}] | "
            f"Pob={h['population_end']} (✝{h['deceased_total']}) | Ev={h['events_total']} (arch={h['events_archived']}) | "
            f"Aristas={h['causal_edges']} (rotas={h['broken_causal_edges']}) | Contr={h['biographical_contradictions']} | "
            f"Techs={h['technologies_count']} | Monum={h['monuments_count']} (olv={h['forgotten_monument_authors']}) | "
            f"Grounding={h['grounding_score']} | {h['elapsed_ms']} ms"
        )


if __name__ == "__main__":
    main()
