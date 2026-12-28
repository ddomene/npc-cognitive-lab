"""
Pruebas del Bloque 1 (v2): Motor Universal Multiépoca, EraPackage, Scenario y Migraciones Versionadas.
Verifica los criterios del PDF 2 (Parte I §§1–8 y §18.2):
  1. Mismo motor universal ejecutando 3 épocas distintas (100 d. C., 1200 Aethelgard, 2026 Contemporáneo).
  2. Gobernanza y votaciones racionales funcionando con facciones no medievales sin hardcodes.
  3. Migración de época no destructiva (`switch_era`) que conserva NPCs, familias, memorias y registra MigrationRecord.
  4. Persistencia SQLite WAL con versionado de motor/esquema y migración automática v1 -> v2.
  5. Experimento de mundos gemelos: dos mundos con misma época divergen ante decisiones distintas.
"""
import os
import sqlite3

from core.world_server import WorldServer
from core.era_engine import EraRegistry, ENGINE_VERSION, SCHEMA_VERSION
from memory.persistence import SQLiteStateStore


def test_same_universal_engine_runs_three_distinct_eras():
    ws_ant = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws_mod = WorldServer(enable_local_llm=False, era_id="contemporary_2026")
    ws_med = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")

    # 1. Antigüedad 100 d. C. (Ostia Nova, Denarios)
    st_ant = ws_ant.get_era_status()
    assert st_ant["era_id"] == "antiquity_100ce"
    assert st_ant["calendar_year"] == 100
    assert st_ant["currency"]["symbol"] == "DN"
    assert "Flavia" in ws_ant.npcs and "Valia" not in ws_ant.npcs
    assert set(ws_ant.governance.factions_catalog.keys()) == {
        "colegio_artesanos", "mercaderes_maritimos", "senado_patricio", "escuela_filosofica"
    }
    ws_ant.advance_simulation(6)
    smap_ant = ws_ant.get_spatial_map()
    assert smap_ant["era_id"] == "antiquity_100ce"
    assert "foro_ciudad" in smap_ant["biomes"]

    # 2. Contemporáneo 2026 (Metrópolis Nova, Euros)
    st_mod = ws_mod.get_era_status()
    assert st_mod["era_id"] == "contemporary_2026"
    assert st_mod["calendar_year"] == 2026
    assert st_mod["currency"]["symbol"] == "EUR"
    assert "Dra. Elena Rivas" in ws_mod.npcs and "Valia" not in ws_mod.npcs
    assert set(ws_mod.governance.factions_catalog.keys()) == {
        "sindicato_tecnico", "camara_empresarial", "ayuntamiento_civico", "consorcio_academico"
    }
    ws_mod.advance_simulation(6)
    smap_mod = ws_mod.get_spatial_map()
    assert smap_mod["era_id"] == "contemporary_2026"
    assert "campus_cientifico" in smap_mod["biomes"]

    # 3. Retrocompatibilidad total con Aethelgard medieval por defecto
    assert ws_med.get_era_status()["era_id"] == "aethelgard_medieval"
    assert len(ws_med.npcs) == 205
    assert len(ws_med.locations) == 162


def test_non_medieval_governance_assembly_uses_era_factions():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    flavia = ws.get_or_create_full_agent("Flavia")
    for name in ("Lucio Valerio", "Hipatia de Ostia", "Cayo Navio", "Sexto", "Quinto"):
        ws.get_or_create_full_agent(name)

    # Confirmar asignación de facciones clásicas
    assert ws.governance.get_faction("Flavia") == "colegio_artesanos"
    assert ws.governance.get_faction("Lucio Valerio") == "senado_patricio"
    assert ws.governance.get_faction("Cayo Navio") == "mercaderes_maritimos"
    assert ws.governance.get_faction("Hipatia de Ostia") == "escuela_filosofica"

    # Ejecutar asamblea legislativa real en Ostia Nova (0 referencias medievales)
    motion = ws.governance.propose_contextual_motion(
        proposer_agent=flavia,
        world_server=ws,
        city_market=None,
        current_tick=10,
        forced_type="LOWER_TAXES",
    )
    assert motion is not None
    res = ws.governance.conduct_assembly_vote(
        motion=motion,
        voter_agents=list(ws.active_agents.values()),
        world_server=ws,
        city_market=None,
        current_tick=10,
    )
    assert len(motion.votes) >= 6
    snap = ws.governance.get_policy_snapshot()
    faction_ids = {f["id"] for f in snap["factions"]}
    assert "colegio_artesanos" in faction_ids
    assert "gremio_artesanos" not in faction_ids


def test_non_destructive_era_migration_preserves_identity_and_memory():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    flavia = ws.get_or_create_full_agent("Flavia")
    flavia.perceive("Descubrí una veta de arcilla blanca junto a la cantera de mármol.", valence=+0.6, importance=0.9, tick=12)
    mem_before = len(flavia.memory.cortex.items)
    npc_count_before = len(ws.npcs)

    mig_res = ws.switch_era("aethelgard_medieval", reason="transicion_historica_prueba")
    assert mig_res["success"] is True
    assert ws.era_package.era_id == "aethelgard_medieval"
    assert len(ws.npcs) == npc_count_before
    assert "Flavia" in ws.active_agents
    assert len(ws.active_agents["Flavia"].memory.cortex.items) == mem_before
    assert ws.governance.get_faction("Flavia") == "gremio_artesanos"
    assert len(ws.migrations) == 1
    assert ws.migrations[0].from_era_id == "antiquity_100ce"
    assert ws.migrations[0].to_era_id == "aethelgard_medieval"


def test_sqlite_versioned_persistence_and_v1_to_v2_migration(tmp_path):
    db_path = str(tmp_path / "ostia_v2.db")
    store = SQLiteStateStore(db_path=db_path)

    ws1 = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    flavia = ws1.get_or_create_full_agent("Flavia")
    flavia.perceive("Horneado exitoso de ánforas de gran resistencia.", valence=+0.5, importance=0.85, tick=15)
    ws1.advance_simulation(8)
    store.save_world(ws1)

    # Restaurar en una instancia nueva y verificar conservación exacta de época y año
    ws2 = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    load_res = store.load_world(ws2)
    assert load_res["success"] is True
    assert ws2.era_package.era_id == "antiquity_100ce"
    assert ws2.chronos.calendar_year == 100
    assert ws2.chronos.tick == ws1.chronos.tick
    assert "Flavia" in ws2.active_agents

    # Simular BD legacy v1 (sin clave `engine_metadata`) y comprobar migración automática v1 -> v2
    with sqlite3.connect(db_path) as conn:
        conn.execute("DELETE FROM world_state WHERE key = 'engine_metadata';")
        conn.commit()
    ws3 = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    store.load_world(ws3)
    assert any(m.compatibility_mode == "schema_upgrade" for m in ws3.migrations)
    assert ws3.engine_version == ENGINE_VERSION
    assert ws3.schema_version == SCHEMA_VERSION


def test_twin_worlds_diverge_on_different_decisions():
    ws_a = WorldServer(enable_local_llm=False, era_id="contemporary_2026")
    ws_b = WorldServer(enable_local_llm=False, era_id="contemporary_2026")
    for ws in (ws_a, ws_b):
        for name in ("Dra. Elena Rivas", "Javier Ortiz", "Marta Soler", "Sofía Pardo", "Clara Vega"):
            ws.get_or_create_full_agent(name)

    # Mundo A baja impuestos (iniciativa sindical/académica); Mundo B los sube (tesorería baja)
    m_a = ws_a.governance.propose_contextual_motion(ws_a.active_agents["Javier Ortiz"], ws_a, None, current_tick=10, forced_type="LOWER_TAXES")
    ws_a.governance.conduct_assembly_vote(m_a, list(ws_a.active_agents.values()), ws_a, None, current_tick=10)
    ws_b.governance.treasury_silver = 40.0
    m_b = ws_b.governance.propose_contextual_motion(ws_b.active_agents["Marta Soler"], ws_b, None, current_tick=10, forced_type="RAISE_TAXES")
    ws_b.governance.conduct_assembly_vote(m_b, list(ws_b.active_agents.values()), ws_b, None, current_tick=10)

    assert ws_a.governance.sales_tax_rate != ws_b.governance.sales_tax_rate
    assert ws_a.era_package.era_id == ws_b.era_package.era_id == "contemporary_2026"
