"""
Tests del Bloque 11 — Saneamiento de bugs latentes B1–B4, archivo causal no destructivo,
migraciones explícitas/reversibles y descontaminación universal de mercado, gobernanza,
calendario y salud/justicia (PFC Motor Multiépoca §§4, 8, 9, 10, 12, 15, 18.3).
"""
import os
import tempfile

from core.chronos_weather import ChronosWeatherEngine
from core.era_engine import EraRegistry
from core.governance_engine import GovernanceEngine
from core.resource_market import CityResourceMarket
from core.services.era_world_service import rollback_last_migration
from core.world_history import WorldHistoryEngine
from core.world_server import WorldServer
from memory.persistence import SQLiteStateStore
from memory.skill_library import ExecutableSkill


def test_b1_subannual_compressed_day_and_month_do_not_crash():
    """Fix B1: advance_compressed en escalas 'day' y 'month' sincroniza clima sin AttributeError."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    r_day = ws.multiscale.advance_compressed(ws, steps=3, scale="day", seed=101)
    assert r_day["success"] is True
    assert ws.chronos.tick == 3 * ws.chronos.ticks_per_day
    assert r_day["interval"]["end_tick"] == 3 * ws.chronos.ticks_per_day

    r_month = ws.multiscale.advance_compressed(ws, steps=2, scale="month", seed=102)
    assert r_month["success"] is True
    assert ws.chronos.tick == (3 + 60) * ws.chronos.ticks_per_day


def test_b2_compressed_death_unpacks_lost_skills_and_event_ids():
    """Fix B2: el pulso anual comprimido contabiliza técnicas perdidas y enlaza event_id de defunción."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval", demography_mode="realistic")
    target = next(iter(ws.npcs.keys()))
    # Forzar edad avanzada para garantizar defunción natural durante el año y añadir una técnica no documentada
    ws.npcs[target]["age"] = 96
    ag = ws.get_or_create_full_agent(target)
    ag.memory.cortex.skill_library.register_skill(
        ExecutableSkill(
            skill_id="templado_secreto_acero",
            name="Templado Secreto de Acero",
            category="forja",
            description="Técnica artesanal única sin registrar en archivos.",
            source_origin="direct_experience",
            produced_item_name="Hoja Templada",
            market_value_silver=45.0,
        )
    )

    res = ws.multiscale.advance_compressed(ws, steps=3, scale="year", enable_mortality=True, seed=7)
    assert res["success"] is True
    log = res["interval"]
    assert log["deaths_count"] >= 1
    assert log["legacies_processed"] >= 1
    assert log["lost_skills_count"] >= 1
    assert len(log["historical_event_ids"]) >= 1


def test_b3_load_world_rebuilds_dynamic_topology_and_chronos():
    """Fix B3: load_world reconstruye ws.topology y ws.chronos.topology al restaurar otra sociedad."""
    ws_forja = WorldServer(enable_local_llm=False, scenario_id="soc_forja_alta")
    forja_biomes = set(ws_forja.topology.biomes.keys())
    assert len(forja_biomes) == 3

    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = os.path.join(tmpdir, "forja_save.db")
        pm = SQLiteStateStore(db_path=db_path)
        save_res = pm.save_world(ws_forja)
        assert save_res["success"] is True

        ws_target = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
        assert set(ws_target.topology.biomes.keys()) != forja_biomes

        load_res = pm.load_world(ws_target)
        assert load_res["success"] is True
        assert ws_target.scenario.scenario_id == "soc_forja_alta"
        assert set(ws_target.topology.biomes.keys()) == forja_biomes
        assert set(ws_target.chronos.topology.biomes.keys()) == forja_biomes
        assert ws_target.chronos.hub_biome_id == ws_forja.topology.hub_biome_id


def test_b4_compressed_children_and_settlers_keep_family_name_and_era_roles():
    """Fix B4: nacimientos y colonos en modo comprimido usan `family_name` coherente y oficios de época."""
    ws = WorldServer(enable_local_llm=False, era_id="future_2500", demography_mode="realistic")
    ws.multiscale.advance_compressed(ws, steps=18, scale="year", enable_mortality=True, seed=42)
    era_professions = {p["name"] for p in ws.era_package.professions if isinstance(p, dict) and p.get("name")}
    assert len(era_professions) >= 3
    for name, npc in ws.npcs.items():
        fam = npc.get("family_name") or npc.get("family")
        assert fam, f"NPC '{name}' sin apellido familiar tras compresión"
        if npc.get("family") and npc.get("family_name"):
            assert npc["family"] == npc["family_name"]

    # Verificar que el historiador de familias localiza linajes activos con sus apellidos
    sample_fam = next(iter(ws.npcs.values())).get("family_name")
    hist = ws.historian.generate_family_history(sample_fam)
    assert len(hist["extra_context"]["members"]) >= 1


def test_non_destructive_history_archiving_preserves_causal_chains():
    """PFC §18.3: compactar eventos antiguos los archiva indexados sin romper cadenas causales."""
    hist = WorldHistoryEngine(max_events=5)
    prev_id = None
    ids = []
    for i in range(12):
        ev = hist.record_event(
            event_type="economic_event",
            tick=i * 10,
            calendar_year=1200 + i,
            location_id="plaza",
            region="valle",
            action_summary=f"Eslabón histórico #{i}",
            causes=[prev_id] if prev_id else [],
        )
        ids.append(ev.event_id)
        prev_id = ev.event_id

    assert len(hist.events) == 5
    assert len(hist.archived_events) == 7
    assert hist.get_event(ids[0]) is not None

    ancestry = hist.trace_causal_ancestry(ids[-1], max_depth=20)
    anc_ids = [e["event_id"] for e in ancestry]
    assert ids[0] in anc_ids
    assert len(anc_ids) == 11
    assert ancestry[0]["archived"] is True

    # Round-trip de serialización
    hist2 = WorldHistoryEngine(max_events=5)
    hist2.load_dict(hist.to_dict())
    assert hist2.get_event(ids[0]) is not None
    assert hist2.get_metrics()["archived_events_count"] == 7


def test_market_and_governance_decontaminated_across_all_eras():
    """PFC §4.2: mercado y gobernanza usan mercancías, subsidios y moneda propios de cada época."""
    forbidden_non_medieval = ("harina", "sombraverde", "aethelgard", "piezas de plata", " mp")
    for era_id, expected_comm in (
        ("antiquity_100ce", "grano_mediterraneo"),
        ("contemporary_2026", "alimentos_frescos"),
        ("future_2500", "raciones_hidroponicas"),
    ):
        ws_era = WorldServer(enable_local_llm=False, era_id=era_id)
        era = ws_era.era_package
        mkt = CityResourceMarket(era_package=era)
        assert expected_comm in mkt.commodities
        assert "harina" not in mkt.commodities

        gov = ws_era.governance
        # Forzar escasez en bien básico para comprobar moción de subsidio adaptada a la época
        mkt.commodities[expected_comm].total_stock = 1.0
        mkt.simulate_consumption_and_replenishment(elapsed_ticks=48, ticks_per_day=era.calendar.ticks_per_day)
        report = mkt.dump_market_report().lower()
        proposer = ws_era.get_or_create_full_agent(next(iter(ws_era.npcs.keys())))
        motion = gov.propose_contextual_motion(proposer, ws_era, mkt, current_tick=100)
        assert motion is not None
        combined = f"{report} {motion.title.lower()} {motion.description.lower()}"
        for word in forbidden_non_medieval:
            assert word not in combined, f"Contaminación medieval '{word}' detectada en época '{era_id}'"

        # Comprobar que el subsidio afecta al bien básico de la época (no solo harina/trigo)
        base_price_before = mkt.commodities[expected_comm].current_price
        mkt.simulate_consumption_and_replenishment(
            elapsed_ticks=12, flour_subsidy=True, ticks_per_day=era.calendar.ticks_per_day
        )
        assert mkt.commodities[expected_comm].current_price <= base_price_before


def test_dynamic_calendar_ticks_per_day_and_days_per_year():
    """PFC §4.1: ChronosWeatherEngine respeta ticks_per_day y days_per_year configurables."""
    ch = ChronosWeatherEngine(start_tick=0, start_year=3000, ticks_per_day=48, days_per_year=200)
    ch.tick = 48 * 200
    assert ch.total_days == 201
    assert ch.year == 2
    assert ch.calendar_year == 3001
    assert ch.day_of_year == 1
    assert ch.hour == 0 and ch.minute == 0
    ch.tick += 24  # medio día con 48 ticks/día = 12:00
    assert ch.hour == 12


def test_multi_era_health_endemic_ailments_and_guards():
    """PFC §4.2: HealthAndJusticeEngine soporta dolencias endémicas de época y seguridad multiépoca."""
    ws = WorldServer(enable_local_llm=False, era_id="future_2500")
    guards = ws.health_justice.get_guards(ws.npcs)
    healers = ws.health_justice.get_healers(ws.npcs)
    assert len(guards) >= 1
    assert len(healers) >= 1

    patient = next(n for n in ws.npcs if n not in healers)
    inf = ws.health_justice.infect_npc(patient, "auto", ws, tick=48, cause="exposición orbital")
    assert inf["success"] is True
    assert inf["ailment"]["ailment_type"] in ws.era_package.environmental_risks["endemic_ailments"]

    tr = ws.health_justice.treat_patient(healers[0], patient, ws, tick=96)
    assert tr["success"] is True
    assert ws.health_justice.is_sick(patient) is False


def test_reversible_migration_rollback():
    """PFC §8.1: las migraciones marcadas como reversibles pueden deshacerse con trazabilidad histórica."""
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    sw = ws.switch_era("aethelgard_medieval", reason="prueba_reversible")
    assert sw["success"] is True
    assert ws.era_package.era_id == "aethelgard_medieval"
    assert len(ws.migrations) == 1

    rb = rollback_last_migration(ws)
    assert rb["success"] is True
    assert ws.era_package.era_id == "antiquity_100ce"
    assert len(ws.migrations) == 0
    assert any(
        ev.event_type == "era_transition" and "Reversión" in ev.action_summary
        for ev in ws.world_history.events.values()
    )
