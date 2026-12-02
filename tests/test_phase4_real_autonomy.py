"""
Pruebas integrales de Fase 4 — Autonomía Cognitiva Real (Cero Scripts Falseados):
1. Pulsiones D2A / Humanoid Agents (9 pulsiones + persistencia SQLite), metas PURSUE_HOBBY y
   PURSUE_ASPIRATION, y aversión causal a fobias (PhobiaTrigger).
2. Biblioteca física del mundo y estudio autodirigido (STUDY_SELF_DIRECTED) -> lectura autónoma
   de tratado -> producto artesanal nuevo en CityResourceMarket sin intervención del jugador.
3. Aprendizaje experiencial ExpeL + Reflexion multi-dominio (sin sobrescritura entre dominios)
   con impacto causal real en el planificador GOAP (cautela ante temporales).
4. Enlace retrospectivo A-MEM (Zettelkasten), diario episódico 24h y embeddings neurales
   multilingües 384d (fastembed ONNX) con discriminación real de paráfrasis en español.
5. Diálogos emergentes multi-turno NPC-NPC (cero plantillas heredadas), inyección de vida
   interior en prompt LLM, API REST (/api/npc/diary), CLI (/diary, /lessons), Web UI y 12/12 benchmarks.
"""
import http.client
import json
import pathlib
import re
import threading
from http.server import ThreadingHTTPServer

import server as api_server
from core.autonomy_engine import UtilityGOAPPlanner
from core.experiential_learning import ExperientialLearningEngine
from core.llm_client import LMBionicClient
from core.npc_dialogue_engine import EmergentNPCDialogueEngine
from core.resource_market import CityResourceMarket
from core.world_server import WorldServer
from experiments.benchmarks import ScientificBenchmarkSuite
from main import AethelgardCLI
from memory.embeddings import HybridEmbeddingEngine, get_shared_embedding_engine


def test_d2a_drives_persistence_hobby_aspiration_and_phobia_avoidance(tmp_path):
    ws = WorldServer(enable_local_llm=False)
    ws.chronos.tick = 18 * 4  # 18:00
    ws.chronos.biome_weathers = {b: "despejado" for b in ws.chronos.biome_weathers}

    valia = ws.get_or_create_full_agent("Valia")
    valia.drives.energy = 0.86
    valia.drives.social_need = 0.88
    valia.drives.sustenance = 0.88
    valia.drives.epistemic_hunger = 0.10
    valia.drives.self_actualization = 0.15
    valia.drives.recreation_need = 0.95

    valid_locs = set(ws.locations.keys())
    dec_h = UtilityGOAPPlanner.choose_action(
        npc_dict=ws.npcs["Valia"], hour=18, biome_weather_id="despejado",
        leisure_spot_id="taberna_el_roble", refuge_spot_id="taberna_el_roble",
        valid_location_ids=valid_locs, agent_obj=valia,
    )
    assert dec_h.selected_goal == "PURSUE_HOBBY"

    # Avanzar simulación: Valia practica su afición, baja recreation_need y queda en diario
    ws.advance_simulation(2)
    assert valia.drives.recreation_need < 0.70

    # Aspiración personal (sueños y esperanzas)
    valia.drives.recreation_need = 0.10
    valia.drives.self_actualization = 0.97
    valia.autonomy_unlocked = True
    dec_a = UtilityGOAPPlanner.choose_action(
        npc_dict=ws.npcs["Valia"], hour=15, biome_weather_id="despejado",
        leisure_spot_id="taberna_el_roble", refuge_spot_id="taberna_el_roble",
        valid_location_ids=valid_locs, agent_obj=valia,
    )
    assert dec_a.selected_goal == "PURSUE_ASPIRATION"

    # Aversión causal por fobias (PhobiaTrigger dataclass en agent.sheet.psyche.irrational_phobias)
    pen, reason = UtilityGOAPPlanner.compute_phobia_penalty(valia, "gran_fundicion_volcan", "despejado")
    assert pen >= 0.25
    assert "evitación fóbica" in reason

    # Persistencia SQLite de las 9 pulsiones D2A
    valia.drives.sustenance = 0.42
    valia.drives.recreation_need = 0.77
    valia.drives.self_actualization = 0.63
    valia.drives.epistemic_hunger = 0.81
    db_file = str(tmp_path / "phase4_d2a.db")
    ws.save_state(db_path=db_file)

    ws2 = WorldServer(enable_local_llm=False)
    ws2.load_state(db_path=db_file)
    v2 = ws2.get_or_create_full_agent("Valia")
    assert abs(v2.drives.sustenance - 0.42) < 0.01
    assert abs(v2.drives.recreation_need - 0.77) < 0.01
    assert abs(v2.drives.self_actualization - 0.63) < 0.01
    assert abs(v2.drives.epistemic_hunger - 0.81) < 0.01


def test_self_directed_world_treatise_study_and_market_update():
    ws = WorldServer(enable_local_llm=False)
    market = CityResourceMarket()
    ws.city_market = market
    ws.chronos.tick = 16 * 4  # 16:00
    ws.chronos.biome_weathers = {b: "despejado" for b in ws.chronos.biome_weathers}

    tressa = ws.get_or_create_full_agent("Tressa")
    tressa.drives.energy = 0.90
    tressa.drives.social_need = 0.90
    tressa.drives.sustenance = 0.90
    tressa.drives.recreation_need = 0.10
    tressa.drives.self_actualization = 0.15
    tressa.drives.curiosity = 0.88
    tressa.drives.epistemic_hunger = 0.98
    tressa.autonomy_unlocked = True

    # Sin ninguna orden del jugador: Tressa decide ir a academia_gramatica y leer el compendio culinario
    ws.advance_simulation(2)

    books_read = [d.get("title", "") for d in tressa.memory.cortex.archival_documents.values()]
    assert any("Alta Cocina" in t for t in books_read), f"Libros leídos: {books_read}"
    assert tressa.drives.epistemic_hunger < 0.65
    tressa_prods = market.get_products_by_producer("Tressa")
    assert len(tressa_prods) >= 1


def test_expel_and_reflexion_multi_domain_lessons_influence_goap():
    ws = WorldServer(enable_local_llm=False)
    bruno = ws.get_or_create_full_agent("Bruno")

    # 1. Fallo real en dominio 'viaje' -> lección Reflexion
    r_fail = ExperientialLearningEngine.record_experience(
        agent=bruno,
        activity="Transporte de harina",
        outcome_success=False,
        context_details="Temporal y tormenta cortaron el puente del río",
        current_tick=10,
        domain="viaje",
    )
    assert r_fail["lesson_type"] == "reflexion_failure"
    assert r_fail["lesson_extracted"]

    # 2. Dos éxitos en dominio 'oficio' -> insight ExpeL (NO debe sobrescribir la lección de 'viaje')
    ExperientialLearningEngine.record_experience(
        agent=bruno, activity="Horneado de centeno", outcome_success=True,
        context_details="Corteza uniforme en el horno de leña", current_tick=12, domain="oficio",
    )
    r_ok2 = ExperientialLearningEngine.record_experience(
        agent=bruno, activity="Horneado de centeno", outcome_success=True,
        context_details="Ahorró un 15% de leña manteniendo la temperatura", current_tick=14, domain="oficio",
    )
    assert r_ok2["lesson_type"] == "expel_practice_insight"
    assert r_ok2["lesson_extracted"]

    lessons = ExperientialLearningEngine.get_active_lessons(bruno.memory.cortex, limit=10)
    assert len(lessons) >= 2

    # La lección de tormenta eleva realmente SEEK_SHELTER por encima del base 0.92
    dec_storm = UtilityGOAPPlanner.choose_action(
        npc_dict=ws.npcs["Bruno"], hour=11, biome_weather_id="tormenta",
        leisure_spot_id="taberna_el_roble", refuge_spot_id="taberna_el_roble",
        valid_location_ids=set(ws.locations.keys()), agent_obj=bruno,
    )
    assert dec_storm.all_scores["SEEK_SHELTER"] >= 1.02
    assert "ExpeL" in dec_storm.rationale


def test_amem_retrospective_linking_daily_diary_and_neural_384d_embeddings():
    ws = WorldServer(enable_local_llm=False)
    ws.chronos.tick = 40
    valia = ws.get_or_create_full_agent("Valia")
    cortex = valia.memory.cortex

    m1 = cortex.record_event(
        "Revisé las barricas de vino especiado y el inventario de la bodega en Taberna El Roble.",
        tick=38, importance=0.70, valence=+0.20, entities=["Valia", "vino", "bodega", "Taberna El Roble"],
    )
    m2 = cortex.record_event(
        "Los mercaderes preguntaron por el precio del vino especiado y las reservas de la bodega.",
        tick=40, importance=0.72, valence=+0.25, entities=["Valia", "vino", "bodega", "mercaderes"],
    )

    # A-MEM debe haber enlazado bidireccionalmente m1 <-> m2
    assert m1.id in m2.metadata.get("linked_memory_ids", [])
    assert m2.id in m1.metadata.get("linked_memory_ids", [])

    # Diario episódico 24h recoge ambos recuerdos
    diary = cortex.get_daily_diary(current_tick=40, window_ticks=96)
    assert len(diary) >= 2
    assert any("barricas" in d["content"].lower() for d in diary)

    # Embeddings neurales 384d+ multilingües discriminan paráfrasis reales en español
    emb = get_shared_embedding_engine(enable_remote=False)
    v_a = emb.embed("intentó estafarme pagando con monedas falsas de plomo")
    v_b = emb.embed("fraude comercial usando dinero adulterado")
    v_c = emb.embed("observación astronómica de estrellas en el observatorio")
    assert emb.dim >= 384
    assert any(k in emb.active_backend for k in ("fastembed", "sentence_transformers", "remote_v1_embeddings"))
    assert HybridEmbeddingEngine.cosine_similarity(v_a, v_b) - HybridEmbeddingEngine.cosine_similarity(v_a, v_c) >= 0.25


def test_emergent_npc_dialogue_inner_life_prompt_api_cli_and_12_benchmarks():
    ws = WorldServer(enable_local_llm=False)
    valia = ws.get_or_create_full_agent("Valia")
    bruno = ws.get_or_create_full_agent("Bruno")

    ExperientialLearningEngine.record_experience(
        agent=valia, activity="Control de bodega", outcome_success=False,
        context_details="Falta de cebada malteada retrasó la fermentación", current_tick=5, domain="oficio",
    )
    valia.memory.cortex.record_event(
        "Esta mañana revisé el libro de cuentas de la posada y abrí barricas nuevas.",
        tick=6, importance=0.70, valence=+0.25, entities=["Valia", "posada", "barricas"],
    )

    # 1. Diálogo emergente multi-turno sin plantillas heredadas
    dlg = EmergentNPCDialogueEngine.conduct_dialogue(
        npc_a=ws.npcs["Valia"], npc_b=ws.npcs["Bruno"], ag_a=valia, ag_b=bruno,
        location_name="Taberna El Roble", weather_name="Despejado", current_tick=7, allow_llm=False,
    )
    assert len(dlg["turns"]) == 3
    joined = " ".join(t["text"].lower() for t in dlg["turns"])
    assert "lo importante es sostener el oficio y ayudarnos" not in joined
    assert "conviene no improvisar" not in joined
    assert any(m.modality == "DIALOGUE" for m in valia.memory.cortex.items.values())
    assert any(m.modality == "DIALOGUE" for m in bruno.memory.cortex.items.values())

    # 2. Prompt LLM compacto incluye sueños/esperanzas, lecciones ExpeL y lo vivido hoy
    client = LMBionicClient(enable_local_llm=False)
    prompt = client.assemble_cognitive_system_prompt(
        npc_profile={**ws.npcs["Valia"], "cortex": valia.memory.cortex, "psyche": valia.sheet.psyche},
        context_location={"id": "taberna_el_roble", "name": "Taberna El Roble", "space_type": "commercial", "tick": 7},
        interlocutor_name="Aventurero",
    )
    assert "Sueños/Esperanzas:" in prompt
    assert "Lecciones aprendidas en la práctica (ExpeL)" in prompt
    assert "Lo vivido hoy" in prompt

    # 3. Comandos CLI /diary y /lessons
    cli = AethelgardCLI(enable_local_llm=False, starter_npc="Valia")
    assert cli.execute_command("/diary") is True
    assert cli.execute_command("/lessons") is True

    # 4. Endpoint HTTP GET /api/npc/diary y verificación DOM Web UI Fase 4 (HTML + módulos JS)
    import re
    html = pathlib.Path("web/index.html").read_text(encoding="utf-8")
    js_bundle = "\n".join(
        pathlib.Path("web", src).read_text(encoding="utf-8")
        for src in re.findall(r'<script\s+src=["\']([^"\']+)["\']', html)
        if not src.startswith(("http://", "https://"))
    )
    frontend_bundle = html + "\n" + js_bundle
    for token in ("/api/npc/diary", "lab-p4-diary-list", "lab-p4-lessons-list", "STUDY_SELF_DIRECTED", "PURSUE_HOBBY"):
        assert token in frontend_bundle, f"Falta integración Fase 4 en frontend web/: {token}"

    prev_llm = api_server.world_server.llm_client.enable_local_llm
    api_server.world_server.llm_client.enable_local_llm = False
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=15)
        conn.request("GET", "/api/npc/diary?name=Valia&window_ticks=96")
        r = conn.getresponse()
        d = json.loads(r.read().decode("utf-8"))
        assert r.status == 200
        assert d["npc"] == "Valia"
        assert "d2a_drives" in d and "epistemic_hunger" in d["d2a_drives"]
        assert "daily_diary" in d and "experiential_lessons" in d
        conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()
        api_server.world_server.llm_client.enable_local_llm = prev_llm

    # 5. Suite completa de 14 benchmarks científicos (Fases 1–5) al 100%
    rep = ScientificBenchmarkSuite.run_full_scientific_suite()
    assert rep["all_passed"] is True, f"Benchmarks fallidos: {rep}"
    assert rep["benchmarks_passed"] == 20 and rep["benchmarks_total"] == 20


def test_phase45_psyche_htn_market_scarcity_longmemeval_and_ablation():
    from core.world_books import select_book_for_npc
    from experiments.ablation_and_external_eval import ExternalEvalAndAblationSuite

    ws = WorldServer(enable_local_llm=False)
    market = CityResourceMarket()
    ws.city_market = market
    ws.chronos.tick = 15 * 4  # 15:00
    ws.chronos.biome_weathers = {b: "despejado" for b in ws.chronos.biome_weathers}

    bruno = ws.get_or_create_full_agent("Bruno")
    valia = ws.get_or_create_full_agent("Valia")
    marta = ws.get_or_create_full_agent("Marta")
    tressa = ws.get_or_create_full_agent("Tressa")

    # 1. Psique y fobias preservadas del catálogo (no sobrescritas por plantilla genérica)
    assert "levadura madre" in bruno.sheet.psyche.existential_longing.lower()
    assert "el roble" in valia.sheet.psyche.existential_longing.lower()
    assert bruno.sheet.psyche.irrational_phobias[0].name != marta.sheet.psyche.irrational_phobias[0].name

    # 2. Especialización estricta de libros (Tressa cocinera no salta a carpintería/forja/alquimia)
    nxt = select_book_for_npc(
        npc_role=tressa.role, hobby=ws.npcs["Tressa"]["hobby"],
        dreams_text=tressa.sheet.psyche.existential_longing,
        already_read_titles={"Compendio de Alta Cocina de Aethelgard", "Tratado de Masas Madres y Panes de Centeno"},
        valid_location_ids=set(ws.locations.keys()),
    )
    assert nxt is None or nxt.category not in ("carpinteria", "forja", "alquimia")

    # 3. Escasez real de mercado dispara Reflexion laboral durante WORK_CRAFT
    harina = market.get_commodity("harina")
    harina.total_stock = 0.5
    ws.npcs["Bruno"]["current_location"] = ws.npcs["Bruno"]["workplace_id"]
    bruno.drives.energy = 0.90
    bruno.drives.social_need = 0.90
    bruno.drives.sustenance = 0.90
    bruno.drives.recreation_need = 0.10
    bruno.drives.self_actualization = 0.10
    bruno.drives.epistemic_hunger = 0.10
    ws.chronos.tick = 10 * 4  # 10:00 (jornada laboral)
    ws.advance_simulation(2)
    lessons_b = ExperientialLearningEngine.get_active_lessons(bruno.memory.cortex, limit=10)
    assert any("escasez" in l.lower() or "insumos" in l.lower() or "harina" in l.lower() or "plata" in l.lower() for l in lessons_b), f"Lecciones Bruno: {lessons_b}"

    # 4. AutoCurriculum HTN vivo: genera plan con ubicaciones reales y completa al menos 1 paso
    ws.chronos.tick = 15 * 4
    bruno.autonomy_unlocked = True
    bruno.drives.self_actualization = 0.88
    ws.advance_simulation(3)
    plan = bruno.sheet.planner.active_plan
    assert plan is not None
    assert sum(1 for ms in plan.milestones for a in ms.actions if a.completed) >= 1

    # 5. LongMemEval/LoCoMo 20Q + Ablation Study multi-semilla ceteris paribus
    ev20 = ExternalEvalAndAblationSuite.run_longmemeval_locomo_eval(seed=42)
    assert ev20["status"] == "PASS" and ev20["overall_accuracy"] >= 0.90
    abl = ExternalEvalAndAblationSuite.run_ablation_study(seeds=(42, 101, 2026))
    assert abl["status"] == "PASS"
    assert abl["variants"]["Full_VanguardCortex"]["composite_score_mean"] > abl["variants"]["Ablation_No_Graph_AMEM"]["composite_score_mean"]
    assert abl["variants"]["Full_VanguardCortex"]["composite_score_mean"] > abl["variants"]["Ablation_No_BiTemporal"]["composite_score_mean"]
    assert abl["variants"]["Full_VanguardCortex"]["composite_score_mean"] > abl["variants"]["Ablation_No_Neural_Vector"]["composite_score_mean"]

    # 6. CLI /ablation + HTTP GET /api/benchmarks/ablation
    cli = AethelgardCLI(enable_local_llm=False, starter_npc="Valia")
    assert cli.execute_command("/ablation") is True

    prev_llm = api_server.world_server.llm_client.enable_local_llm
    api_server.world_server.llm_client.enable_local_llm = False
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), api_server.NPCWorldAPIHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=30)
        conn.request("GET", "/api/benchmarks/ablation")
        r = conn.getresponse()
        d = json.loads(r.read().decode("utf-8"))
        assert r.status == 200
        assert d["longmemeval_20q"]["status"] == "PASS"
        assert d["ablation_study"]["status"] == "PASS"
        conn.close()
    finally:
        httpd.shutdown()
        httpd.server_close()
        api_server.world_server.llm_client.enable_local_llm = prev_llm

