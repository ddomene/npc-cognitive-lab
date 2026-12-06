"""
Tests automatizados para el sembrado cognitivo canónico del Salón de las Rosas
(`casa_meretrices`: Madame Margot, Rosalía, Celina, Viviana y Mirabel).
"""
import os
import tempfile

from core.resource_market import CityResourceMarket
from core.world_server import WorldServer
from memory.cognitive_seeding import CognitiveSeedingEngine
from memory.persistence import SQLiteStateStore


def test_salon_de_las_rosas_presets_registered_and_clean():
    presets_info = {p["id"]: p for p in CognitiveSeedingEngine.get_available_presets_info()}
    expected_ids = list(CognitiveSeedingEngine.SALON_DE_LAS_ROSAS_MAP.values())
    assert len(expected_ids) == 5
    for pid in expected_ids:
        assert pid in presets_info, f"Falta preset canónico {pid}"
        preset = CognitiveSeedingEngine.PRESETS[pid]
        assert len(preset.events) >= 3
        assert len(preset.reflections) >= 2
        assert len(preset.facts) >= 3
        assert len(preset.skills) >= 1
        assert len(preset.relations) >= 5
        # Cero referencias a la moneda legacy eliminada
        serialized = str(preset).lower()
        assert "freebuck" not in serialized, f"Moneda legacy detectada en {pid}"


def test_salon_de_las_rosas_room_seeding_and_bitemporal_pad():
    ws = WorldServer(enable_local_llm=False)
    report = CognitiveSeedingEngine.apply_salon_de_las_rosas_seeding(ws, current_tick=0)

    assert report["success"] is True
    assert report["room_id"] == "casa_meretrices"
    assert report["seeded_count"] == 5

    # Verificar PAD canónico exacto de Rosalía (P=+0.25, A=0.55, D=+0.70)
    rosalia_pad = ws.npcs["Rosalía"]["pad"]
    assert abs(rosalia_pad["pleasure"] - 0.25) < 0.01
    assert abs(rosalia_pad["arousal"] - 0.55) < 0.01
    assert abs(rosalia_pad["dominance"] - 0.70) < 0.01

    # Verificar habilidades Voyager y hechos bi-temporales as_of(0) en las 5 damas
    for name in CognitiveSeedingEngine.SALON_DE_LAS_ROSAS_MAP:
        ag = ws.active_agents[name]
        cx = ag.memory.cortex
        assert ag.autonomy_unlocked is True
        assert len(cx.skill_library.skills) >= 1
        facts_t0 = cx.bi_temporal.query_as_of(0)
        assert len(facts_t0) >= 3, f"{name} debe poseer >=3 hechos bi-temporales válidos en T-0"

    # Verificar hermandad estrecha y rivalidad con Silas en SocialBondsEngine
    bd_sisters = ws.social_bonds.get_bond("Madame Margot", "Rosalía")
    assert bd_sisters is not None and bd_sisters.stage == "close_friend"
    bd_enemy = ws.social_bonds.get_bond("Rosalía", "Silas")
    assert bd_enemy is not None and bd_enemy.stage == "enemy"


def test_salon_de_las_rosas_sqlite_persistence_roundtrip():
    ws = WorldServer(enable_local_llm=False)
    mkt = CityResourceMarket()
    ws.city_market = mkt
    CognitiveSeedingEngine.apply_salon_de_las_rosas_seeding(ws, current_tick=0)

    with tempfile.TemporaryDirectory() as tmp:
        db_path = os.path.join(tmp, "salon_rosas.db")
        store = SQLiteStateStore(db_path=db_path)
        store.save_world(ws, city_market=mkt)

        ws2 = WorldServer(enable_local_llm=False)
        mkt2 = CityResourceMarket()
        ws2.city_market = mkt2
        store.load_world(ws2, city_market=mkt2)

        for name in CognitiveSeedingEngine.SALON_DE_LAS_ROSAS_MAP:
            assert name in ws2.active_agents
            cx2 = ws2.active_agents[name].memory.cortex
            assert len(cx2.skill_library.skills) >= 1
            assert len(cx2.bi_temporal.query_as_of(0)) >= 3
        assert ws2.social_bonds.get_bond("Rosalía", "Silas").stage == "enemy"
