"""
Tests del Bloque 14 — Motor Forense del Historiador del Mundo (§16), Registro Histórico
Integral (activos + archivados, auto-enriquecimiento de bioma/familias/testigos, emisores
económicos/sociales/matrimoniales), 6 estilos editoriales, Expediente Forense, Verificador
Anti-Alucinación con Fact-Checking Gate para LLM, Exportador MD/HTML/JSON y cierre de flecos core.
"""
import os
import tempfile

from core.resource_market import CityResourceMarket
from core.world_historian import HISTORIAN_STYLES
from core.world_server import WorldServer
from memory.persistence import SQLiteStateStore


def test_h1_historian_reads_archived_events_and_reconstructs_dossier():
    """H1: query_events y WorldHistorian ven eventos archivados sin perder el origen histórico."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    ws.world_history.max_events = 4
    ids = []
    prev = None
    for i in range(9):
        ev = ws.world_history.record_event(
            event_type="economic_event",
            tick=10 + i * 10,
            calendar_year=1200 + i,
            location_id=next(iter(ws.locations.keys())),
            region="global",
            action_summary=f"Hito comercial histórico #{i}.",
            causes=[prev] if prev else [],
        )
        ids.append(ev.event_id)
        prev = ev.event_id

    assert len(ws.world_history.archived_events) >= 5
    chron = ws.historian.generate_global_chronicle(format_mode="narrative")
    assert ids[0] in chron["source_event_ids"]
    assert chron["grounding_audit"]["passed"] is True

    dossier = ws.historian.reconstruct_event_dossier(ids[0])
    assert dossier["success"] is True
    assert dossier["archived"] is True
    assert len(dossier["causal_descendants"]) == 8


def test_h2_h3_h4_deceased_biography_multigen_family_and_local_biome_resolution():
    """H2/H3/H4: biografía de fallecidos con legado, familias vivos+fallecidos y auto-resolución de bioma."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval", demography_mode="realistic")
    first_loc = next(iter(ws.locations.values()))
    target_biome = first_loc.region

    # Auto-resolución de bioma cuando se pasa region="global" y de apellidos desde participantes
    actor = next(iter(ws.npcs.keys()))
    actor_fam = ws.npcs[actor].get("family_name") or ws.npcs[actor].get("family") or actor.split()[-1]
    ev_auto = ws.world_history.record_event(
        event_type="economic_event",
        tick=50,
        calendar_year=1200,
        location_id=first_loc.id,
        region="global",
        action_summary=f"{actor} inaugura taller en {first_loc.name}.",
        participants=[actor],
        participant_roles={actor: "actor"},
    )
    assert ev_auto.region == target_biome
    assert actor_fam in ev_auto.families

    local_hist = ws.historian.generate_local_history(target_biome, style="historia_regional")
    assert ev_auto.event_id in local_hist["source_event_ids"]
    assert local_hist["style"] == "historia_regional"

    # Forzar muerte de un ancestro y avanzar 30 años para generar matrimonios y descendencia
    ws.npcs[actor]["age"] = 96
    ws.multiscale.advance_compressed(ws, steps=30, scale="year", enable_mortality=True, seed=77)
    assert actor not in ws.npcs  # ya falleció y fue retirado del censo vivo

    bio = ws.historian.generate_biography(actor, style="biografia")
    assert bio["extra_context"]["alive"] is False
    assert bio["extra_context"]["family_name"] == actor_fam
    assert bio["extra_context"]["legacy"] is not None
    assert "Legado Documentado" in bio["narrative"]
    assert bio["grounding_audit"]["passed"] is True

    fam_hist = ws.historian.generate_family_history(actor_fam, style="genealogia")
    assert fam_hist["extra_context"]["deceased_count"] >= 1
    assert any(m["name"] == actor and m["alive"] is False for m in fam_hist["extra_context"]["members"])
    assert ev_auto.event_id in fam_hist["source_event_ids"]
    assert "MEMORIA GENEALÓGICA" in fam_hist["narrative"]

    # Verificar que se registran matrimonios comprimidos en WorldHistory
    marriages = ws.world_history.query_events(event_type="marriage", include_archived=True)
    assert len(marriages) >= 1


def test_h5_witness_vs_causality_distinction_and_event_dossier_truth_vs_rumor():
    """H5 (§16.3): separa actores, afectados y testigos presenciales; contrasta verdad vs. rumor."""
    ws = WorldServer(enable_local_llm=False, era_id="contemporary_2026")
    names = list(ws.npcs.keys())
    actor, affected, bystander = names[0], names[1], names[2]
    loc = next(iter(ws.locations.values()))
    if bystander not in loc.occupants:
        loc.occupants.append(bystander)

    ev = ws.world_history.record_event(
        event_type="conflict",
        tick=100,
        calendar_year=2026,
        location_id=loc.id,
        region=loc.region,
        action_summary=f"Disputa comercial directa entre {actor} y {affected}.",
        participants=[actor, affected],
        participant_roles={actor: "actor", affected: "affected"},
        witnesses=[bystander],
        preconditions={"market_tension": "alta"},
    )
    ws.world_history.record_perception(
        ev.event_id, "Prensa Sensacionalista", f"Afirman falsamente que {bystander} instigó la disputa.", tick=105, distortion_type="rumor"
    )

    dossier = ws.historian.reconstruct_event_dossier(ev.event_id)
    assert dossier["success"] is True
    assert actor in dossier["participants_by_role"]["actors"]
    assert affected in dossier["participants_by_role"]["affected"]
    assert bystander in dossier["participants_by_role"]["witnesses"]
    assert bystander in dossier["causal_caution_note"]
    assert dossier["truth_vs_perceptions"]["has_social_distortion"] is True

    # La biografía del testigo debe clasificarlo como testigo sin atribución causal
    bio_w = ws.historian.generate_biography(bystander, style="biografia")
    assert bio_w["extra_context"]["participation_breakdown"]["witness_only_count"] >= 1


def test_h6_agency_tools_decontaminated_currency_and_emits_world_history():
    """H6 + §4: agency_tools usa divisa de época (0 'MP' en 2026) y emite eventos a WorldHistory."""
    ws = WorldServer(enable_local_llm=False, era_id="contemporary_2026")
    mkt = CityResourceMarket(era_package=ws.era_package)
    ws.city_market = mkt
    names = list(ws.npcs.keys())
    buyer = ws.get_or_create_full_agent(names[0])
    seller = ws.get_or_create_full_agent(names[1])
    buyer.sheet.inventory.silver_coins = 500.0
    seller.sheet.inventory.silver_coins = 200.0

    first_comm = next(iter(mkt.commodities.keys()))
    mkt.commodities[first_comm].base_price = 25.0
    mkt.commodities[first_comm].current_price = 25.0
    mkt.commodities[first_comm].total_stock = 20.0

    tr = ws.agency_toolbox.trade_with_npc(buyer, seller, first_comm, 2.0, mkt, ws.governance, current_tick=50, world_server=ws)
    assert tr["success"] is True
    # Verificar cero contaminación 'MP' en memorias recientes del comprador (moneda EUR en 2026)
    recent_mem = [m.content for m in buyer.memory.cortex.items.values() if "Comercio bilateral" in m.content]
    assert recent_mem and "EUR" in recent_mem[-1] and " MP" not in recent_mem[-1]
    assert any(e.event_type == "economic_event" for e in ws.world_history.events.values())


def test_h7_all_six_styles_llm_fact_checking_gate_and_exports():
    """H7 (§16.1, §18.3): 6 estilos editoriales, Fact-Checking Gate bloquea alucinaciones LLM y exporta MD/HTML/JSON."""
    ws = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
    e1 = ws.world_history.record_event(
        event_type="economic_crisis", tick=20, calendar_year=1200,
        location_id="plaza_valle", region="valle",
        action_summary="Sequía breve encarece el grano en el valle.",
    )
    e2 = ws.world_history.record_event(
        event_type="political_law", tick=40, calendar_year=1200,
        location_id="plaza_valle", region="valle",
        action_summary="El consejo aprueba reparto de reservas comunales.",
        causes=[e1.event_id],
    )
    ws.world_history.record_perception(e2.event_id, "Oposición Mercantil", "Aseguran que el reparto beneficia a allegados.", tick=42, distortion_type="propaganda")

    for st in HISTORIAN_STYLES:
        ch = ws.historian.generate_global_chronicle(style=st)
        assert ch["style"] == st
        assert ch["grounding_audit"]["passed"] is True
        assert ch["grounding_audit"]["grounding_score"] == 1.0

    # Simular LLM alucinado que inventa un event_id falso -> el Fact-Checking Gate DEBE bloquearlo y hacer fallback
    class _HallucinatingLLM:
        enable_local_llm = True
        def generate_response(self, **kwargs):
            return "En el año 1999 [evt_999999_9999], un dragón destruyó la ciudad sin pruebas."

    ws.llm_client = _HallucinatingLLM()
    ch_llm = ws.historian.generate_global_chronicle(style="cronica", use_llm=True)
    assert ch_llm["grounding_audit"]["engine_mode"] == "llm_fallback_deterministic"
    assert ch_llm["grounding_audit"]["hallucinations_blocked"] >= 1
    assert ch_llm["grounding_audit"]["passed"] is True
    assert "dragón" not in ch_llm["narrative"]

    # Exportaciones MD, HTML y JSON
    md = ws.historian.export_chronicle(ch_llm, "markdown")
    html = ws.historian.export_chronicle(ch_llm, "html")
    js = ws.historian.export_chronicle(ch_llm, "json")
    assert md["extension"] == ".md" and e2.event_id in md["content"]
    assert html["extension"] == ".html" and "<!DOCTYPE html>" in html["content"] and "VERIFICADO" in html["content"]
    assert js["extension"] == ".json" and e1.event_id in js["content"]


def test_core_gaps_pending_inheritance_hydration_orphan_guardianship_and_seed_persistence():
    """Cierre de flecos core: herencia acreditada al hidratar, tutela de huérfanos y persistencia de world_seed."""
    ws = WorldServer(enable_local_llm=False, era_id="contemporary_2026", demography_mode="realistic")
    ws.world_seed = 424242
    names = list(ws.npcs.keys())
    parent, orphan = names[0], names[1]
    ws.npcs[parent]["age"] = 96
    ws.npcs[orphan]["age"] = 8
    ws.npcs[orphan]["life_stage"] = "niño"
    ws.kinship.children_of[parent] = [orphan]
    ws.kinship.parents_of[orphan] = [parent]

    # El huérfano NO está hidratado aún; al morir el padre hereda en pending_inheritance_silver y recibe tutor
    p_ag = ws.get_or_create_full_agent(parent)
    p_ag.sheet.inventory.silver_coins = 180.0
    ws.multiscale.advance_compressed(ws, steps=2, scale="year", enable_mortality=True, seed=11)
    assert orphan in ws.npcs
    # Al hidratar al huérfano, su herencia pendiente se acredita en silver_coins
    o_ag = ws.get_or_create_full_agent(orphan)
    assert o_ag.sheet.inventory.silver_coins >= 180.0
    assert any(orphan in wards for wards in ws.kinship.adopted_children_of.values())
    assert any(e.event_type == "family_guardianship" for e in ws.world_history.events.values())

    # Persistencia de world_seed en SQLite
    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = os.path.join(tmpdir, "seed_save.db")
        pm = SQLiteStateStore(db_path=db_path)
        pm.save_world(ws)
        ws2 = WorldServer(enable_local_llm=False, era_id="aethelgard_medieval")
        pm.load_world(ws2)
        assert ws2.world_seed == 424242
