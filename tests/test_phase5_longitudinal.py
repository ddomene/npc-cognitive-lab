"""
Pruebas de Fase 5 — Estabilidad Longitudinal O(1), Poda Ebbinghaus, Cooldown HTN y Economía Elástica:
1. BM25 pre-tokenizado cacheado mantiene equivalencia numérica con score_documents.
2. Poda nocturna Ebbinghaus deduplica rutinas ignorando (T-XXXX), acota memoria activa y compacta inactivos
   preservando hitos protegidos (gratitud, estafa, tratados).
3. Cooldown de Reflexion evita fuga de reflexiones ante fallos repetidos en el mismo dominio.
4. Mercado con oferta elástica de caravanas mantiene stock vivo tras 30 días (2.880 ticks) y Tier 3 mantiene plata acotada.
5. Benchmark #14 de estabilidad longitudinal multi-semana PASS.
"""
from core.cog_lod import CognitiveLODManager
from core.experiential_learning import ExperientialLearningEngine
from core.resource_market import CityResourceMarket
from core.world_server import WorldServer
from experiments.benchmarks import ScientificBenchmarkSuite
from memory.embeddings import BM25Scorer, tokenize_spanish_tuple


def test_bm25_pretokenized_matches_standard_scoring():
    scorer = BM25Scorer()
    docs = [
        "El panadero Bruno hornea centeno en la tahona del valle.",
        "Valia administra la Taberna El Roble y las barricas de cerveza.",
        "Los bandidos merodean los pasos montañosos durante la tormenta.",
    ]
    q = "panadero centeno tahona"
    s_direct = scorer.score_documents(q, docs)
    s_pretok = scorer.score_pretokenized(q, [tokenize_spanish_tuple(d, stem=True) for d in docs])
    assert len(s_direct) == len(s_pretok) == 3
    for a, b in zip(s_direct, s_pretok):
        assert abs(a - b) < 1e-9
    assert s_pretok[0] > s_pretok[1] and s_pretok[0] > s_pretok[2]


def test_ebbinghaus_pruning_dedup_ignores_ticks_and_preserves_landmarks():
    ws = WorldServer(enable_local_llm=False)
    valia = ws.get_or_create_full_agent("Valia")
    cortex = valia.memory.cortex

    ws.record_reputation_deed(
        npc_name="Valia", player_name="Aventurero", deed_type="help_aid",
        description="Ayudó a reparar el tejado tras la gran tormenta", silver_amount=30.0,
    )

    # Inyectar 220 eventos rutinarios repetidos con distintos timestamps (T-XXX)
    for i in range(220):
        cortex.record_event(
            event_text=f"Desplazamiento (T-{i * 4}): me trasladé desde Taberna El Roble hacia Plaza Mayor del Valle (WORK_CRAFT).",
            tick=i * 4,
            importance=0.40,
            valence=0.05,
            entities=["Valia", "Taberna El Roble", "Plaza Mayor del Valle"],
            lazy_embed=True,
        )

    res = valia.sleep_cycle(current_tick=1200)
    active_after = sum(1 for m in cortex.items.values() if m.is_active)
    total_after = len(cortex.items)

    assert res["pruned_count"] + res["dedup_count"] >= 200
    assert active_after <= 140
    assert total_after <= 260  # Compactación de inactivos operativa
    # El hito protegido de gratitud sobrevive intacto
    assert any(m.is_active and "tejado" in m.content.lower() for m in cortex.items.values())


def test_reflexion_cooldown_prevents_reflection_explosion():
    ws = WorldServer(enable_local_llm=False)
    bruno = ws.get_or_create_full_agent("Bruno")
    cortex = bruno.memory.cortex

    for t in range(10, 80, 4):
        ExperientialLearningEngine.record_experience(
            agent=bruno,
            activity="Cruce hacia Puerto Bahiagris",
            outcome_success=False,
            context_details="Temporal severo cortó el paso montañoso",
            current_tick=t,
            domain="viaje",
        )

    refs = [m for m in cortex.items.values() if m.is_active and m.modality == "REFLECTION"]
    assert len(refs) == 1, f"Se esperaba 1 sola reflexión con cooldown, obtenidas {len(refs)}"


def test_elastic_market_and_tier3_silver_equilibrium_over_30_days():
    mkt = CityResourceMarket()
    for _ in range(30 * 96):  # 30 días completos (2.880 ticks)
        mkt.simulate_consumption_and_replenishment(elapsed_ticks=1)

    for cid in ("trigo", "harina", "madera_roble", "herramientas_hierro", "cebada_malta"):
        c = mkt.get_commodity(cid)
        assert c.total_stock > 0.0, f"Recurso {cid} agotado permanentemente tras 30 días"

    # Verificar que Tier 3 no genera hiperinflación de plata (+5800 MP)
    ws = WorldServer(enable_local_llm=False)
    julian = ws.get_or_create_full_agent("Julian")
    start_mp = julian.sheet.inventory.silver_coins
    lod = CognitiveLODManager()
    lod.update_agent_distance("Julian", 200.0)
    for _ in range(96):  # 1 día completo en Tier 3
        lod.simulate_background_tick(julian, elapsed_ticks=1)
    gained = julian.sheet.inventory.silver_coins - start_mp
    assert 4.0 <= gained <= 20.0, f"Ingreso diario Tier 3 fuera de rango realista: +{gained:.2f} MP"


def test_phase5_longitudinal_benchmark_passes():
    res = ScientificBenchmarkSuite.run_phase5_longitudinal_stability_and_economy_benchmark(days=10)
    assert res["status"] == "PASS", f"Benchmark Fase 5 falló: {res}"
    assert res["latency_o1_stable"] is True
    assert res["all_base_commodities_in_stock"] is True
    assert res["gratitude_recalled_top3"] is True
    assert res["discount_applied_live_market"] is True
    assert res["fraudster_still_blocked"] is True
