"""
Tests de verificación del Bloque 5 — Autonomía Inventiva Abierta y Evolutiva:
  1. 80 años en compresión multiescala SIN órdenes externas superan el antiguo techo de 6
     descubrimientos, producen materiales emergentes, iteraciones v1->v2->v3, ítems nuevos
     en CityResourceMarket y habilitan orgánicamente la transición de época.
  2. Dos semillas distintas en la misma época divergen en materiales y tecnologías inventadas
     (cero árbol tecnológico prefijado).
  3. Meta GOAP `RESEARCH_AND_INVENT` + `WorldNeedSensor` sensible a escasez, clima y salud.
  4. Leyes físicas generalizadas basadas en propiedades (aleaciones, carbono intersticial,
     laminación compuesta en frío y composición recursiva de materiales emergentes).
  5. Bucle tick-a-tick autónomo con NPCs hidratados inventando sin órdenes externas.
"""
import random

from core.world_server import WorldServer
from core.resource_market import CityResourceMarket
from core.autonomy_engine import UtilityGOAPPlanner
from core.multiscale_engine import EraTransitionEvaluator
from core.open_invention_generator import WorldNeedSensor, OpenMaterialSynthesizer


def test_unbounded_autonomous_century_exceeds_old_cap_and_enables_era_transition():
    ws = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws.city_market = CityResourceMarket()

    # 80 años sin ninguna orden científica manual: generaciones vivas investigan, inventan e iteran solas
    res = ws.multiscale.advance_compressed(ws, steps=8, scale="decade", seed=101, enable_autonomous_science=True)
    assert res["success"] is True
    iv = res["interval"]
    assert iv["executed_years"] == 80.0
    assert iv["inventions_count"] >= 8, f"Se esperaban >=8 invenciones abiertas (sin techo de 6), obtenidas: {iv['inventions_count']}"
    assert iv["discoveries_count"] >= 4, f"Se esperaban >=4 materiales emergentes, obtenidos: {iv['discoveries_count']}"

    metrics = ws.science.get_metrics()
    assert metrics["novelty_emergent_technologies"] >= 8
    assert metrics["novelty_emergent_materials"] >= 4
    assert metrics["scientific_calibration_ratio"] >= 0.85

    # Iteraciones reales v1 -> v2+
    iterations = [t for t in ws.science.technologies.values() if t.version >= 2 and t.parent_tech_id is not None]
    assert len(iterations) >= 1, "Debe producirse evolución iterativa v1 -> v2+ sobre tecnologías previas"

    # Ítems nuevos comerciables inyectados autónomamente en CityResourceMarket
    emergent_items = [c for c in ws.city_market.commodities.values() if c.category == "tecnologia_emergente"]
    assert len(emergent_items) >= 6

    # La sociedad alcanza ORGÁNICAMENTE las condiciones de transición de época sin comandos manuales
    readiness = EraTransitionEvaluator.evaluate_transition_readiness(ws, "aethelgard_medieval")
    assert readiness["eligible"] is True
    assert iv["era_transition_eligible"] is True

    # Comprobar también interrupción por relevancia (`stop_on_critical_event=True`) al habilitarse una nueva época
    ws_int = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws_int.city_market = CityResourceMarket()
    res_int = ws_int.multiscale.advance_compressed(
        ws_int, steps=8, scale="decade", seed=101, stop_on_critical_event=True, enable_autonomous_science=True
    )
    assert res_int["interval"]["interrupted"] is True
    assert any("transicion_epoca_habilitada" in r for r in res_int["interval"]["interrupt_reasons"])


def test_different_seeds_produce_divergent_non_scripted_invented_technologies():
    ws_a = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws_b = WorldServer(enable_local_llm=False, era_id="antiquity_100ce")
    ws_a.city_market = CityResourceMarket()
    ws_b.city_market = CityResourceMarket()

    ws_a.multiscale.advance_compressed(ws_a, steps=5, scale="decade", seed=17, enable_autonomous_science=True)
    ws_b.multiscale.advance_compressed(ws_b, steps=5, scale="decade", seed=997, enable_autonomous_science=True)

    names_a = {t.name for t in ws_a.science.technologies.values()}
    names_b = {t.name for t in ws_b.science.technologies.values()}
    mats_a = {tuple(sorted(m.composition.keys())) for m in ws_a.science.physics.materials.values() if m.is_emergent}
    mats_b = {tuple(sorted(m.composition.keys())) for m in ws_b.science.physics.materials.values() if m.is_emergent}

    assert len(names_a) >= 4 and len(names_b) >= 4
    assert names_a != names_b or mats_a != mats_b, "Dos semillas distintas deben generar trayectorias tecnológicas divergentes"


def test_goap_research_and_invent_goal_and_world_need_sensor():
    ws = WorldServer(enable_local_llm=False, era_id="contemporary_2026")
    ws.city_market = CityResourceMarket()
    npc_name = "Dra. Elena Rivas"
    ag = ws.get_or_create_full_agent(npc_name)
    ag.drives.curiosity = 0.94
    ag.drives.self_actualization = 0.90
    ag.drives.epistemic_hunger = 0.88
    ag.drives.energy = 0.92
    ag.drives.social_need = 0.90
    ag.drives.sustenance = 0.90
    ag.drives.recreation_need = 0.10

    dec = UtilityGOAPPlanner.choose_action(
        npc_dict=ws.npcs[npc_name],
        hour=11,
        biome_weather_id="despejado",
        leisure_spot_id="cafe_central",
        refuge_spot_id="laboratorio_campus",
        valid_location_ids=set(ws.locations.keys()),
        agent_obj=ag,
        locations_map=ws.locations,
        current_day=2,
    )
    assert dec.all_scores["RESEARCH_AND_INVENT"] >= 0.70
    assert dec.selected_goal == "RESEARCH_AND_INVENT"

    # Sensor de necesidades reales del mundo (mercado, salud, clima)
    rng = random.Random(42)
    ws.city_market.commodities["trigo"].total_stock = 1.0
    need_short = WorldNeedSensor.detect_need(ws, npc_name, cur_tick=10, rng=rng)
    assert need_short.pressure_type == "supply_shortage"

    ws.city_market.commodities["trigo"].total_stock = 50.0
    for c in ws.city_market.commodities.values():
        c.total_stock = 50.0
        c.current_price = c.base_price
    ws.health_justice.infect_npc(npc_name, "fiebre_estacional", ws, tick=12)
    need_health = WorldNeedSensor.detect_need(ws, npc_name, cur_tick=12, rng=random.Random(1))
    assert need_health.pressure_type == "health_pressure"


def test_generalized_property_physics_and_recursive_compounding():
    ws = WorldServer(enable_local_llm=False)
    phys = ws.science.physics

    # 1. Aleación metálica generalizada (cobre + hierro -> solución sólida sin receta fija)
    alloy = phys.evaluate_material_blend({"cobre": 0.40, "hierro": 0.60}, firing_temp_c=1020.0, duration_ticks=8)
    assert alloy["valid"] is True
    assert "aleacion_solucion_solida" in alloy["synergies_detected"]
    assert alloy["properties"]["hardness"] > max(phys.materials["cobre"].hardness, phys.materials["hierro"].hardness)

    # 2. Refuerzo intersticial con grafito (grafito + piedra granito a >= 980 °C)
    carb = phys.evaluate_material_blend({"piedra_granito": 0.80, "grafito": 0.20}, firing_temp_c=1100.0, duration_ticks=8)
    assert carb["valid"] is True
    assert "refuerzo_intersticial_carbono" in carb["synergies_detected"]

    # 3. Laminación compuesta en frío (fibra de lino + granito a 160 °C sin daño térmico)
    comp = phys.evaluate_material_blend({"fibras_lino": 0.40, "piedra_granito": 0.60}, firing_temp_c=160.0, duration_ticks=6)
    assert comp["valid"] is True
    assert comp["thermal_damage"] is False
    assert "laminacion_compuesta_baja_temp" in comp["synergies_detected"]

    # 4. Descubrimiento recursivo: un material emergente puede volver a combinarse para crear otro de 2ª generación
    lead = next(iter(ws.npcs.keys()))
    loc_id = ws.npcs[lead]["current_location"]
    need = WorldNeedSensor.detect_need(ws, lead, cur_tick=20, rng=random.Random(5))
    r1 = OpenMaterialSynthesizer.run_autonomous_material_discovery(ws, lead, loc_id, need, tick=20, rng=random.Random(5))
    assert r1["discovered"] is True
    em_id = r1["material_id"]
    rec_blend = phys.evaluate_material_blend({em_id: 0.78, "grafito": 0.22}, firing_temp_c=1150.0, duration_ticks=8)
    assert rec_blend["valid"] is True
    assert rec_blend["properties"]["thermal_resistance_c"] > phys.materials[em_id].thermal_resistance_c


def test_tick_by_tick_autonomous_discovery_without_commands():
    ws = WorldServer(enable_local_llm=False, era_id="contemporary_2026")
    ws.city_market = CityResourceMarket()
    for nm in list(ws.npcs.keys())[:4]:
        ag = ws.get_or_create_full_agent(nm)
        ag.sheet.inventory.silver_coins = 180.0
        ag.drives.curiosity = 0.88
        ag.drives.self_actualization = 0.82
    ws.simulation.science_driver.pulse_interval_ticks = 48

    # 2 días en ticks reales sin ninguna instrucción externa
    ws.advance_simulation(192)
    m = ws.science.get_metrics()
    assert m["novelty_emergent_technologies"] >= 2
    assert m["investigations_count"] >= 2
    emergent_market = [c for c in ws.city_market.commodities.values() if c.category == "tecnologia_emergente"]
    assert len(emergent_market) >= 2
