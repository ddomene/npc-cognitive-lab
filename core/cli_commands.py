"""
Tabla de despacho y manejadores de comandos CLI para AethelgardCLI (core/cli_commands.py — Bloque 3).
Sustituye la cadena monolítica de 772 líneas `if/elif` en `main.py` por funciones cohesivas
enrutadas en O(1) mediante `CLI_COMMAND_HANDLERS`.
"""
import logging
import re
from typing import Any, Callable, Dict

from core.brain_inspector import BrainInspector
from core.emergent_economy import EmergentEconomyEngine
from core.memory_profiler import MemoryEvolutionTracker, MemoryProfiler, PopulationMemoryAudit
from experiments.benchmarks import ScientificBenchmarkSuite
from memory.cognitive_seeding import CognitiveSeedingEngine
import scenarios.awakening_aethelgard as sc3
import scenarios.social_diffusion_scenario as sc2
import scenarios.tavern_commerce as sc1

logger = logging.getLogger(__name__)


def parse_perceive_args(raw_args: str):
    val = None
    imp = None
    prov = "direct_experience"
    num_matches = re.findall(r"([+-]?\d+(?:\.\d+)?)", raw_args)
    if num_matches:
        try:
            c0 = float(num_matches[0])
            if -1.0 <= c0 <= 1.0:
                val = c0
        except ValueError as exc:
            logger.debug("Argumento de valencia no numérico ignorado: %s", exc)
        if len(num_matches) >= 2:
            try:
                c1 = float(num_matches[1])
                if 0.0 <= c1 <= 1.0:
                    imp = c1
            except ValueError as exc:
                logger.debug("Argumento de importancia no numérico ignorado: %s", exc)

    if re.search(r"\bsocial\b", raw_args, re.IGNORECASE):
        prov = "social_transmission"
    elif re.search(r"\bdirect\b", raw_args, re.IGNORECASE):
        prov = "direct_experience"

    clean_text = re.sub(r"\b(social|direct)\b", "", raw_args, flags=re.IGNORECASE)
    clean_text = re.sub(r"([+-]?\d+(?:\.\d+)?)", "", clean_text).strip(" \"'\t\n\r")
    if not clean_text:
        clean_text = "Estímulo ambiental neutro"
    return clean_text, val, imp, prov


# =============================================================================
# 1. NAVEGACIÓN, MUNDO, CLIMA Y DIÁLOGO
# =============================================================================

def _cmd_exit(cli: Any, args: str) -> bool:
    print("Cerrando sesión de Aethelgard Cognitive Lab.")
    return False


def _cmd_help(cli: Any, args: str) -> bool:
    cli.print_banner()
    return True


def _cmd_npcs(cli: Any, args: str) -> bool:
    q = args.lower()
    matches = [
        n for name, n in cli.world_server.npcs.items()
        if not q or q in f"{name} {n['role']} {n['residence_id']} {n['workplace_id']}".lower()
    ]
    print(f"\nCenso de Aethelgard ({len(matches)} coincidencias de {len(cli.world_server.npcs)} NPCs):")
    for n in matches[:25]:
        inst = "●" if n["name"] in cli.world_server.active_agents else "○"
        print(f"  {inst} {n['name']:<14} | {n['role']:<34} | Sala: {n.get('current_location')}")
    if len(matches) > 25:
        print(f"  ... y {len(matches) - 25} más. Usa '/npcs <filtro>' para acotar.")
    return True


def _cmd_switch(cli: Any, args: str) -> bool:
    if not args:
        print("Uso: /switch <NombreNPC>")
    else:
        ag = cli.world_server.get_or_create_full_agent(args)
        if ag:
            cli.agent = ag
            print(f"NPC activo cambiado a: {cli.agent.name} ({cli.agent.role}) | Sala: {cli.world_server.npcs[cli.agent.name].get('current_location')}")
        else:
            print(f"NPC '{args}' no encontrado en Aethelgard.")
    return True


def _cmd_world(cli: Any, args: str) -> bool:
    wm = cli.world_server.get_world_map()
    print(f"\n=== {wm['world_name']} ===")
    print(f"Clima/Hora: {wm['chronos']['environment_headline']}")
    print(f"Biomas: {len(wm['regions'])} | Salas: {wm['total_locations']} | Solares: {wm['total_plots']} | NPCs: {wm['total_npcs']}")
    for r in wm["regions"]:
        cnt = sum(1 for l in cli.world_server.locations.values() if l.region == r["id"])
        print(f"  • [{r['id']:<11}] {r['name']} ({cnt} salas)")
    return True


def _cmd_where(cli: Any, args: str) -> bool:
    det = cli.world_server.get_location_details(cli.player_location)
    if "error" in det:
        print(det["error"])
    else:
        loc = det["location"]
        occ = loc.get("occupants", [])
        print(f"\nUbicación actual: {loc['name']} ({loc['id']} | Bioma: {loc['region']} | Acceso: {loc['space_type']})")
        print(f"Descripción: {loc['description']}")
        print(f"Presentes ({len(occ)}): {', '.join(occ) if occ else 'Sala vacía'}")
    return True


def _cmd_goto(cli: Any, args: str) -> bool:
    if not args:
        print("Uso: /goto <id_sala>")
    else:
        res = cli.world_server.request_entry_permission(args, cli.player_name, from_location_id=cli.player_location)
        if res.get("allowed"):
            cli.player_location = args
            print(f"✔ Te desplazas a '{args}'. {res.get('message', res.get('dialogue', ''))}")
        else:
            print(f"✖ Acceso denegado: {res.get('message', res.get('dialogue', res.get('reason')))}")
    return True


def _cmd_say(cli: Any, args: str) -> bool:
    if not args:
        print("Uso: /say <mensaje>")
    else:
        res = cli.world_server.broadcast_general_room_chat(cli.player_location, cli.player_name, args)
        if res.get("empty_room"):
            print(res["empty_room_echo"])
        else:
            print(f"\n[Sala: {res.get('location_name')} | Dominio: {res.get('domain')}]")
            for r in res.get("npc_responses", []):
                tag = "★ PRINCIPAL" if r.get("turn_role") == "primary_speaker" else "○ SECUNDARIO"
                print(f"  [{tag} | {r.get('engine_used')}] {r['npc']} ({r['role']}) {r['stage_direction']}: \"{r['speech']}\"")
            for amb in res.get("ambient_reactions", []):
                print(f"  [Ambiente] {amb.get('npc')}: {amb.get('action')}")
    return True


def _cmd_whisper(cli: Any, args: str) -> bool:
    w_parts = args.split(maxsplit=1)
    if len(w_parts) < 2:
        print("Uso: /whisper <NombreNPC> <mensaje>")
    else:
        res = cli.world_server.whisper_direct_npc_chat(w_parts[0], cli.player_name, w_parts[1])
        if "error" in res:
            print(res["error"])
        else:
            print(f"\n[Susurro | {res.get('engine_used')}] {res['interlocutor']} ({res['role']}) {res['stage_direction']}: \"{res['speech']}\"")
    return True


def _cmd_talk_to(cli: Any, args: str) -> bool:
    t_parts = args.split(maxsplit=1)
    if len(t_parts) < 2:
        print("Uso: /talk_to <OtroNPC> <Tema>")
    else:
        other = cli.world_server.get_or_create_full_agent(t_parts[0])
        if not other:
            print(f"NPC '{t_parts[0]}' no encontrado.")
        else:
            out = cli.agent.interact_with(other, topic=t_parts[1])
            print(f"\n{out['utterance']['full_dialogue']}")
            print(f"  [ToM de {other.name}]: {out['tom_evaluation']['verdict']} — {out['tom_evaluation']['internal_thought']}")
    return True


def _cmd_weather(cli: Any, args: str) -> bool:
    loc = cli.world_server.locations.get(cli.player_location)
    biome = loc.region if loc else "valle"
    atmo = cli.world_server.chronos.get_atmospheric_state(biome)
    print(f"\n{atmo['environment_headline']}")
    print(f"  Tick: {atmo['tick']} | Pasos bloqueados por temporal: {atmo['blocked_routes_count']}")
    return True


def _cmd_tick(cli: Any, args: str) -> bool:
    steps = int(args) if args.isdigit() else 1
    sim = cli.world_server.advance_simulation(steps)
    mkt_cl = cli.world_server.step_market_with_climate_and_politics(cli.city_market, elapsed_ticks=steps)
    print(f"✔ Avanzados {steps} tick(s) -> Tick {sim['current_tick']} ({sim['time_str']}) | Eventos: {sim['new_events_count']}")
    if mkt_cl.get("disruptions"):
        print(f"  ⚠️ Cortes climáticos en mercado: {', '.join(mkt_cl['disruptions'])}")
    for ev in sim.get("recent_events", [])[-5:]:
        print(f"  {ev.get('message')}")
    return True


# =============================================================================
# 2. MEMORIA VANGUARDISTA, SEEDING, LIBROS Y DIFUSIÓN
# =============================================================================

def _cmd_brain(cli: Any, args: str) -> bool:
    target = args if args else cli.agent.name
    brain = cli.world_server.get_npc_full_brain(target)
    if brain:
        print(BrainInspector.render_ascii_dashboard(brain))
    else:
        print(f"NPC '{target}' no encontrado.")
    return True


def _cmd_memprof(cli: Any, args: str) -> bool:
    target_ag = cli.world_server.get_or_create_full_agent(args) if args else cli.agent
    if target_ag:
        tel = MemoryProfiler.profile_agent(target_ag, current_tick=cli.current_tick)
        print(MemoryProfiler.format_telemetry_report(tel))
    else:
        print(f"NPC '{args}' no encontrado.")
    return True


def _cmd_memaudit(cli: Any, args: str) -> bool:
    audit = PopulationMemoryAudit.audit_all(cli.world_server.active_agents, current_tick=cli.current_tick)
    print(PopulationMemoryAudit.format_population_report(audit))
    return True


def _cmd_evolution(cli: Any, args: str) -> bool:
    target = args if args else cli.agent.name
    print(MemoryEvolutionTracker.format_evolution_report(target))
    return True


def _cmd_coremem(cli: Any, args: str) -> bool:
    blocks = cli.agent.memory.cortex.core_memory.blocks
    if args and args.lower() in blocks:
        print(blocks[args.lower()].to_xml())
    else:
        print(cli.agent.memory.cortex.core_memory.compile_for_prompt())
    return True


def _cmd_coremem_set(cli: Any, args: str) -> bool:
    c_parts = args.split(maxsplit=1)
    if len(c_parts) < 2:
        print("Uso: /coremem_set <persona|human|active_task|scratchpad> <nuevo texto>")
    else:
        print(cli.agent.memory.cortex.core_memory.rewrite(c_parts[0], c_parts[1]))
    return True


def _cmd_facts(cli: Any, args: str) -> bool:
    bt = cli.agent.memory.cortex.bi_temporal
    if args.isdigit():
        as_of = int(args)
        facts = bt.query_as_of(as_of)
        print(f"\nHechos bi-temporales de {cli.agent.name} válidos en Tick {as_of} ({len(facts)}):")
    else:
        facts = bt.query_current_facts()
        print(f"\nHechos bi-temporales vigentes de {cli.agent.name} ({len(facts)}):")
    for f in facts:
        print(f"  • {f.summary()}")
    return True


def _cmd_assert_fact(cli: Any, args: str) -> bool:
    f_parts = [p.strip() for p in args.split("|")]
    if len(f_parts) < 3:
        print("Uso: /assert_fact <sujeto> | <predicado> | <valor>")
    else:
        f_obj = cli.agent.memory.cortex.bi_temporal.assert_fact(
            subject=f_parts[0], predicate=f_parts[1], object_value=f_parts[2],
            tick=cli.current_tick, source_type="direct_observation",
        )
        print(f"✔ Hecho asertado: {f_obj.summary()}")
    return True


def _cmd_entities(cli: Any, args: str) -> bool:
    cortex = cli.agent.memory.cortex
    print(f"\nEntidades ({len(cortex.entities)}): {', '.join(sorted(cortex.entities)[:20])}")
    for rel in cortex.relations[:15]:
        print(f"  • {rel.source_entity} --[{rel.relation_type} w={rel.weight:.2f}]--> {rel.target_entity} ({rel.notes})")
    if args:
        act = cortex.spreading_activation([w.strip().lower() for w in args.split(",") if w.strip()])
        print(f"  Spreading Activation para '{args}': {act}")
    return True


def _cmd_skills(cli: Any, args: str) -> bool:
    sks = cli.agent.memory.cortex.skill_library.skills
    print(f"\nSkillLibrary ejecutable de {cli.agent.name} ({len(sks)}):")
    for sk in sks.values():
        print(f"  ⚙ {sk.name} [{sk.category}] | Maestría: {int(sk.mastery_level*100)}% | Precio: {sk.market_value_silver:.0f} MP | Estación: {sk.required_station}")
    print(f"Habilidades de oficio ({len(cli.agent.sheet.skills)}): {', '.join(cli.agent.sheet.skills.keys())}")
    return True


def _cmd_read_book(cli: Any, args: str) -> bool:
    b_parts = [p.strip() for p in args.split("|")]
    if len(b_parts) < 4:
        print("Uso: /read_book <titulo> | <autor> | <categoria> | <texto>")
    else:
        res = cli.world_server.ingest_treatise_and_update_offer(
            npc_name=cli.agent.name,
            book_title=b_parts[0], author=b_parts[1], category=b_parts[2],
            raw_text=b_parts[3].replace("\\n", "\n"),
            city_market=cli.city_market,
            tick_override=cli.current_tick,
        )
        if res.get("success"):
            print(f"✔ {res['result']['summary']}")
            for mp in res.get("market_products_added", []):
                print(f"  🛒 Nuevo producto en mercado: {mp['name']} ({mp['id']}) a {mp['current_price']:.2f} MP | Stock: {mp['total_stock']:.0f}")
        else:
            print(f"✖ {res.get('error')}")
    return True


def _cmd_presets(cli: Any, args: str) -> bool:
    print("\nPresets de Cognitive Seeding disponibles:")
    for p in CognitiveSeedingEngine.get_available_presets_info():
        print(f"  • {p['id']:<25} {p['icon']} {p['title']} — {p['subtitle']}")
    return True


def _cmd_seed(cli: Any, args: str) -> bool:
    if not args:
        print("Uso: /seed <preset_id>  (usa /presets para ver IDs)")
    else:
        try:
            res = cli.world_server.inject_npc_cognitive_memory(cli.agent.name, preset_id=args)
            print(f"{res['status_message']} | PAD: {res['new_pad']} | Autonomía: {res['autonomy_unlocked']}")
        except Exception as ex:
            print(f"Error: {ex}")
    return True


def _cmd_seed_custom(cli: Any, args: str) -> bool:
    if not args:
        print("Uso: /seed_custom <vivencia biográfica libre>")
    else:
        res = cli.world_server.inject_npc_cognitive_memory(
            cli.agent.name, custom_data={"narrative_biography": args}
        )
        print(res["status_message"])
    return True


def _cmd_diffuse(cli: Any, args: str) -> bool:
    loc_id = args if args else cli.player_location
    evs = cli.world_server.diffuse_social_knowledge(location_id=loc_id)
    print(f"Difusión social en '{loc_id}': {len(evs)} eventos.")
    for e in evs:
        print(f"  • [{e['knowledge_type']}] {e['summary']}")
    return True


def _cmd_sleep(cli: Any, args: str) -> bool:
    res = cli.agent.sleep_cycle(current_tick=cli.current_tick)
    print(f"✔ Sueño sináptico de {cli.agent.name}: {res}")
    return True


def _cmd_search(cli: Any, args: str) -> bool:
    if not args:
        print("Uso: /search <consulta semántica en español>")
    else:
        res = cli.world_server.search_npc_memory(cli.agent.name, args, top_k=5)
        print(f"\nBúsqueda híbrida 5-canales RRF en {cli.agent.name} (backend: {res.get('embedding_backend')}):")
        for r in res.get("results", []):
            ch = r["channels"]
            print(
                f"  • [RRF={r['rrf_score']:.4f} | vec={ch['vector_cosine']:.2f} bm25={ch['bm25']:.2f} "
                f"graph={ch['entity_graph']:.2f}] [{r['modality']}] {r['content']}"
            )
    return True


# =============================================================================
# 3. COGNICIÓN, PLANIFICACIÓN HTN, TOM, RUMORES Y COGLOD
# =============================================================================

def _cmd_perceive(cli: Any, args: str) -> bool:
    text, val, imp, prov = parse_perceive_args(args)
    res = cli.agent.perceive(text, valence=val, importance=imp, provenance=prov, tick=cli.current_tick)
    print(f"-> Reacción S1: {res['reaction']['action']} | Emoción: {res['active_emotion']}")
    if res.get("system2_result"):
        print(f"-> Sistema 2 activado: {res['system2_result']['reflection']}")
    return True


def _cmd_perceive_spatial(cli: Any, args: str) -> bool:
    sp = [p.strip() for p in args.split("|")]
    if len(sp) < 4:
        print("Uso: /perceive_spatial <texto> | <distancia_m> | <angulo_deg> | <ruido_db>")
    else:
        try:
            res = cli.agent.perceive_spatial(sp[0], float(sp[1]), float(sp[2]), float(sp[3]))
            print(res.get("outcome") or res.get("sensory_details"))
        except ValueError:
            print("✖ Distancia, ángulo y ruido deben ser valores numéricos.")
    return True


def _cmd_psyche(cli: Any, args: str) -> bool:
    print(f"\n=== Psique de {cli.agent.name} ===")
    print(cli.agent.sheet.psyche.format_summary())
    return True


def _cmd_kinesics(cli: Any, args: str) -> bool:
    k = cli.agent.get_kinesics()
    print(f"\nKinésica FACS de {cli.agent.name}: postura={k.posture} | mirada={k.gaze_target} | proxémica={k.proxemic_comfort_distance_m}m")
    print(f"  {k.somatic_description}")
    return True


def _cmd_plan(cli: Any, args: str) -> bool:
    plan = cli.agent.sheet.planner.active_plan
    if not plan:
        plan = cli.agent.sheet.planner.generate_plan_from_existential_dream(
            cli.agent.sheet.psyche.existential_longing, cli.agent.role, cli.agent.autonomy_unlocked
        )
    print(f"\nPlan HTN de {cli.agent.name}: {plan.goal_title}")
    for ms in plan.milestones:
        print(f"  [{'✓' if ms.completed else ' '}] {ms.title}")
        for act in ms.actions:
            print(f"      - ({act.action_type}) {act.description}")
    return True


def _cmd_fail_task(cli: Any, args: str) -> bool:
    reason = args or "Obstáculo imprevisto en el taller"
    res = cli.agent.handle_task_failure(reason)
    print(f"✔ Auto-currículo adaptado: {res['corrective_subtask']}")
    return True


def _cmd_inventory(cli: Any, args: str) -> bool:
    print(f"Inventario de {cli.agent.name}: {cli.agent.sheet.inventory.list_summary()}")
    return True


def _cmd_actions(cli: Any, args: str) -> bool:
    for a in cli.agent.get_pruned_actions():
        print(f"  • [{a['category']}] {a['action']} (objetivo: {a['target']})")
    return True


def _cmd_tom(cli: Any, args: str) -> bool:
    target = args or cli.player_name
    m = cli.agent.sheet.tom.get_or_create_model(target)
    print(f"Modelo ToM de {cli.agent.name} sobre {m.target_name}: intención='{m.inferred_role_intent}' | sospecha={m.suspicion_level:.2f}")
    return True


def _cmd_contracts(cli: Any, args: str) -> bool:
    inst = cli.agent.sheet.institutions
    print(f"Contratos activos ({len(inst.active_contracts)}):")
    for c in inst.active_contracts:
        print(f"  • [{c.status}] {c.id} con {c.counterparty_name}: {c.description_terms} ({c.compensation_terms}) hasta T-{c.deadline_tick}")
    for entry in inst.moral_ledger.list_summary():
        print(f"  {entry}")
    return True


def _cmd_propose_contract(cli: Any, args: str) -> bool:
    cp = [p.strip() for p in args.split("|")]
    if len(cp) < 3:
        print("Uso: /propose_contract <NPC> | <terminos> | <pago>")
    else:
        c = cli.agent.sheet.institutions.create_contract(cp[0], cp[1], cp[2], current_tick=cli.current_tick)
        print(f"✔ Contrato creado: {c.id} (vence en tick {c.deadline_tick})")
    return True


def _cmd_attractors(cli: Any, args: str) -> bool:
    for r in cli.narrative_fields.evaluate_resonance(cli.agent):
        print(f"  • [{r['resonance_score']:.2f}] {r['title']} ({r['location']})")
    return True


def _cmd_rumor(cli: Any, args: str) -> bool:
    rp = [p.strip() for p in args.split("|")]
    if len(rp) < 3:
        print("Uso: /rumor <receptor> | <tema> | <afirmacion>")
    else:
        recv = cli.world_server.get_or_create_full_agent(rp[0])
        if not recv:
            print(f"Receptor '{rp[0]}' no encontrado.")
        else:
            rum = cli.rumor_engine.seed_rumor(cli.agent.name, rp[1], rp[2])
            out = cli.rumor_engine.transmit_rumor(rum.id, cli.agent, recv)
            print(f"Rumor transmitido a {recv.name}: aceptado={out['accepted']} | contenido='{out['content']}'")
    return True


def _cmd_lod(cli: Any, args: str) -> bool:
    if args:
        try:
            t = cli.lod_manager.update_agent_distance(cli.agent.name, float(args))
            print(f"CogLOD de {cli.agent.name} actualizado a Tier {t} ({cli.lod_manager.get_tier_config(cli.agent.name).name})")
        except ValueError:
            print("Uso: /lod <distancia_metros>")
    else:
        cfg = cli.lod_manager.get_tier_config(cli.agent.name)
        print(f"CogLOD actual de {cli.agent.name}: Tier {cfg.tier} ({cfg.name})")
    return True


# =============================================================================
# 4. ECONOMÍA, REPUTACIÓN, DIARIO, SOLARES Y LLM DUAL
# =============================================================================

def _cmd_market(cli: Any, args: str) -> bool:
    print(cli.city_market.dump_market_report())
    return True


def _cmd_buy(cli: Any, args: str) -> bool:
    bp = args.split()
    if len(bp) < 2:
        print("Uso: /buy <recurso> <cantidad>")
    else:
        try:
            qty = float(bp[1])
        except ValueError:
            print("✖ La cantidad debe ser numérica.")
            return True
        res = cli.city_market.execute_transaction(
            cli.agent.name, bp[0], qty, cli.agent.sheet.inventory.silver_coins
        )
        if res.get("success"):
            cli.agent.sheet.inventory.silver_coins = round(cli.agent.sheet.inventory.silver_coins - res["total_cost"], 2)
        print(res)
    return True


def _cmd_npc_economy(cli: Any, args: str) -> bool:
    for ag in list(cli.world_server.active_agents.values()):
        acts = EmergentEconomyEngine.execute_npc_market_decision(ag, cli.city_market)
        if acts:
            print(f"  • {ag.name}: {acts}")
    return True


def _cmd_bounties(cli: Any, args: str) -> bool:
    bs = cli.multiplayer_engine.generate_emergent_bounties_and_contracts(cli.world_server.active_agents, cli.city_market)
    for b in bs:
        print(f"  • [{b['issuer_npc']}] {b['title']} -> {b['bounty_payout']}")
    if not bs:
        print("Sin encargos urgentes en el mercado actual.")
    return True


def _cmd_plots(cli: Any, args: str) -> bool:
    for p in list(cli.world_server.buildable_plots.values())[:15]:
        st = f"CONSTRUIDO: {p.building_name}" if p.is_constructed else f"Madera {p.current_wood}/{p.required_wood}, Piedra {p.current_stone}/{p.required_stone}"
        print(f"  • {p.id:<20} | {p.name} ({p.region}) -> {st}")
    return True


def _cmd_build(cli: Any, args: str) -> bool:
    bp = args.split(maxsplit=3)
    if len(bp) < 3:
        print("Uso: /build <plot_id> <madera> <piedra> [nombre_edificio]")
    else:
        try:
            wood, stone = int(bp[1]), int(bp[2])
        except ValueError:
            print("✖ Madera y piedra deben ser enteros.")
            return True
        bname = bp[3] if len(bp) > 3 else "Taller Comunal"
        print(cli.world_server.contribute_to_buildable_plot(bp[0], cli.player_name, wood, stone, bname))
    return True


def _cmd_llm(cli: Any, args: str) -> bool:
    st = cli.world_server.llm_client.fetch_available_models(force_refresh=True)
    rt = cli.world_server.llm_client.get_router_status()
    print(
        f"LLM Local: online={st['server_online']} | endpoint={st['endpoint_url']}\n"
        f"  Enrutador Dual: modo={rt['routing_mode']} | dual_activo={rt['dual_active']} | "
        f"Primario={rt['primary_model']} | Rápido={rt['fast_model'] or 'N/A'}\n"
        f"  Estadísticas de enrutado: {rt['routing_stats']}"
    )
    for m in st["models"]:
        mark = "★" if m["id"] == rt["primary_model"] else ("⚡" if m["id"] == rt["fast_model"] else " ")
        print(f"  {mark} {m['id']} ({m['size']})")
    return True


def _cmd_llm_model(cli: Any, args: str) -> bool:
    if not args:
        print("Uso: /llm_model <model_id>")
    else:
        print(cli.world_server.llm_client.select_model(args))
    return True


def _cmd_llm_router(cli: Any, args: str) -> bool:
    rp = args.split()
    if not rp:
        print(cli.world_server.llm_client.get_router_status())
    else:
        mode = rp[0] if rp[0] in ("auto_dual", "dual_forced", "single") else None
        prim = rp[1] if len(rp) >= 2 else None
        fast = rp[2] if len(rp) >= 3 else None
        print(cli.world_server.llm_client.configure_router(primary_model=prim, fast_model=fast, routing_mode=mode))
    return True


def _cmd_llm_bench_dual(cli: Any, args: str) -> bool:
    print(cli.world_server.llm_client.run_dual_model_benchmark())
    return True


def _cmd_save(cli: Any, args: str) -> bool:
    res = cli.world_server.save_state(db_path=args or None, city_market=cli.city_market)
    print(f"✔ Estado guardado en {res['db_path']} (Tick {res['tick']} | {res['agents_saved']} agentes | {res['memories_saved']} memorias | {res['facts_saved']} hechos).")
    return True


def _cmd_load(cli: Any, args: str) -> bool:
    res = cli.world_server.load_state(db_path=args or None, city_market=cli.city_market)
    if res.get("success"):
        cli.agent = cli.world_server.get_or_create_full_agent(cli.agent.name) or next(iter(cli.world_server.active_agents.values()))
        print(f"✔ Estado restaurado desde {res['db_path']} (Tick {res['tick']} | {res['agents_loaded']} agentes).")
    else:
        print(f"✖ {res.get('reason')}")
    return True


def _cmd_export(cli: Any, args: str) -> bool:
    res = cli.world_server.export_state_json(output_path=args or None, city_market=cli.city_market)
    print(f"✔ Volcado JSON exportado a {res['export_path']} ({res['instantiated_agents']} agentes).")
    return True


def _cmd_scenario(cli: Any, args: str) -> bool:
    scenarios = {"1": sc1, "2": sc2, "3": sc3}
    mod = scenarios.get(args)
    if mod is not None:
        mod.run_scenario(cli.world_server)
    else:
        print("Uso: /scenario <1|2|3>")
    return True


def _cmd_autonomy(cli: Any, args: str) -> bool:
    tel = cli.world_server.simulation.get_autonomy_telemetry()
    tiers = tel["cog_lod_tiers"]
    print(f"\nTelemetría de Autonomía GOAP + CogLOD (Foco: {tel['player_focus_location']}):")
    print(
        f"  Tiers ({tel['total_npcs']} NPCs): Tier1={tiers['tier_1_active_focus']} | "
        f"Tier2={tiers['tier_2_adjacent_biomes']} | Tier3={tiers['tier_3_statistical_background']}"
    )
    print(f"  Distribución de metas: {tel['goal_distribution']}")
    return True


def _cmd_benchmark(cli: Any, args: str) -> bool:
    rep = ScientificBenchmarkSuite.run_full_scientific_suite()
    print(f"\n=== {rep['suite']} ({rep['benchmarks_passed']}/{rep['benchmarks_total']} PASS) ===")
    for _, res in rep["results"].items():
        print(f"  • {res['test']}: [{res['status']}] -> { {k: v for k, v in res.items() if k not in ('details', 'per_query', 'sally_anne_detail')} }")
    return True


def _cmd_ablation(cli: Any, args: str) -> bool:
    from experiments.ablation_and_external_eval import ExternalEvalAndAblationSuite
    ev20 = ExternalEvalAndAblationSuite.run_longmemeval_locomo_eval(seed=42)
    abl = ExternalEvalAndAblationSuite.run_ablation_study(seeds=(42, 101, 2026))
    print(f"\n=== LongMemEval / LoCoMo Style (20Q): {ev20['items_passed']}/{ev20['items_total']} ({ev20['overall_accuracy']*100:.1f}%) [{ev20['status']}] ===")
    for cat, st in ev20["categories"].items():
        print(f"  • {cat:<30}: {st['passed']}/{st['total']} ({st['accuracy']*100:.0f}%)")
    print(f"\n=== Estudio de Ablación Multi-Semilla {abl['seeds']} [{abl['status']}] ===")
    for vname, m in abl["variants"].items():
        print(
            f"  • {vname:<26}: MRR={m['mrr_mean']:.3f}±{m['mrr_std']:.3f} | "
            f"R@3={m['recall_at_3_mean']*100:.1f}% | Temp={m['temporal_acc_mean']*100:.0f}% | "
            f"Comp={m['composite_score_mean']:.3f}±{m['composite_score_std']:.3f}"
        )
    return True


def _cmd_reputation(cli: Any, args: str) -> bool:
    target = args if args else cli.agent.name
    st = cli.world_server.get_reputation_status(target, player_name=cli.player_name, city_market=cli.city_market)
    if "error" in st:
        print(st["error"])
    else:
        pol = st["policy"]
        print(
            f"\nReputación de {cli.player_name} ante {st['npc']} ({st['role']}): "
            f"Tier={pol['tier']} | Trust={pol['trust_score']:+.2f} | Sospecha ToM={pol['suspicion_level']:.2f} | "
            f"Multiplicador precio={pol['price_multiplier']:.2f}x | Comercio={'PERMITIDO' if pol['allow_trade'] else 'BLOQUEADO'}"
        )
        print(f"  Evidencia: {pol['evidence_summary']}")
        if st["artisan_market_products"]:
            print("  Oferta artesanal en mercado:", [f"{p['name']} ({p['id']} @ {p['current_price']} MP)" for p in st["artisan_market_products"]])
    return True


def _cmd_deed(cli: Any, args: str) -> bool:
    dp = args.split(maxsplit=1)
    if len(dp) < 2:
        print("Uso: /deed <help|scam|fair_trade> <descripción>")
    else:
        res = cli.world_server.record_reputation_deed(
            npc_name=cli.agent.name, player_name=cli.player_name, deed_type=dp[0], description=dp[1],
        )
        pol = res.get("policy", {})
        print(f"✔ {res.get('npc_reaction')}")
        print(f"  Política actualizada: {pol.get('tier')} | Trust={pol.get('trust_score', 0):+.2f} | Multiplicador={pol.get('price_multiplier', 1):.2f}x")
    return True


def _cmd_diary(cli: Any, args: str) -> bool:
    target = args if args else cli.agent.name
    d = cli.world_server.get_npc_daily_diary(target)
    if "error" in d:
        print(d["error"])
    else:
        print(f"\n=== Diario Episódico de {d['npc']} ({d['role']}) | Tick {d['tick']} ({d['time_str']}) ===")
        print(f"  Embeddings: {d['embedding_backend']} | Enlaces A-MEM: {d['amem_links_total']} | Afición: {d['hobby']}")
        print(f"  Pulsiones D2A: {d['d2a_drives']}")
        if d["daily_diary"]:
            for item in d["daily_diary"][-12:]:
                links = f" [A-MEM:{len(item['linked_memory_ids'])}]" if item.get("linked_memory_ids") else ""
                print(f"  • [T-{item['tick']} | {item['modality']}{links}] {item['content']}")
        else:
            print("  (Sin sucesos registrados en las últimas 24h; avanza el tiempo con /tick o interactúa.)")
    return True


def _cmd_lessons(cli: Any, args: str) -> bool:
    target = args if args else cli.agent.name
    d = cli.world_server.get_npc_daily_diary(target)
    if "error" in d:
        print(d["error"])
    else:
        print(f"\n=== Lecciones Experienciales ExpeL / Reflexion de {d['npc']} ({d['lessons_count']}) ===")
        if d["experiential_lessons"]:
            for idx, les in enumerate(d["experiential_lessons"], 1):
                print(f"  {idx}. {les}")
        else:
            print("  (Aún sin lecciones destiladas; trabaja con /tick o afronta contratiempos para extraer reglas.)")
        if d["books_read"]:
            print(f"  Tratados leídos ({len(d['books_read'])}):", [b["title"] for b in d["books_read"]])
    return True


def _cmd_trade(cli: Any, args: str) -> bool:
    tp = args.split()
    if not tp:
        print("Uso: /trade <commodity_id> [cantidad]")
    else:
        cid = tp[0]
        qty = float(tp[1]) if len(tp) > 1 else 1.0
        res = cli.world_server.execute_player_trade(
            npc_name=cli.agent.name, player_name=cli.player_name,
            commodity_id=cid, quantity=qty, city_market=cli.city_market,
        )
        if res.get("blocked_by_distrust"):
            print(f"⛔ BLOQUEADO ({res['policy']['tier']}): {res['npc_speech']}")
        elif res.get("success"):
            print(f"✔ {res['npc_speech']} (Stock restante: {res['transaction']['remaining_stock']} | Tasa: {res.get('tax_paid', 0):.2f} MP)")
        else:
            print(f"✖ {res.get('reason') or res.get('error')}")
    return True


# =============================================================================
# 5. FASES 6–8: POLÍTICA, FAMILIA/SOCIAL, SALUD/JUSTICIA Y COMPARATIVA
# =============================================================================

def _cmd_politics(cli: Any, args: str) -> bool:
    st = cli.world_server.get_political_status(city_market=cli.city_market)
    g = st["governance"]
    print(f"\n=== Gobernanza, Facciones y Tesorería de Aethelgard (Tick {st['tick']} | {st['time_str']}) ===")
    print(
        f"  Tesorería Comunal: {g['treasury_silver']:.2f} MP | Impuesto Ventas: {int(g['sales_tax_rate']*100)}% | "
        f"Arancel Caravanas: {int(g['caravan_tariff_rate']*100)}% | Tope Precios: {g['price_cap_multiplier']}x | "
        f"Subsidio Harina: {'ACTIVO' if g['flour_subsidy_active'] else 'inactivo'}"
    )
    print(f"  Facciones ({len(cli.world_server.npcs)} habitantes):", ", ".join(f"{f['icon']} {f['id']}={f['members_count']}" for f in g["factions"]))
    if st["climate_disrupted_biomes"]:
        print(f"  ⚠️ Biomas con rutas cortadas por temporal: {', '.join(st['climate_disrupted_biomes'])}")
    if g["boycotted_entities"]:
        print("  ⛔ Embargos Gremiales:", [b["entity"] for b in g["boycotted_entities"]])
    print(f"  Comercios NPC↔NPC: {st['bilateral_trades_count']} | Préstamos activos: {st['active_loans_count']} | Obras NPC: {st['communal_builds_count']}")
    if g["recent_motions"]:
        print("  Leyes y Asambleas recientes:")
        for m in g["recent_motions"][-5:]:
            print(f"    • [{m['status'].upper()} {m['yes_count']}-{m['no_count']}] {m['title']} (por {m['proposer_name']}): {m['enacted_summary']}")
    return True


def _cmd_loans(cli: Any, args: str) -> bool:
    st = cli.world_server.get_political_status(city_market=cli.city_market)
    print(f"\n=== Préstamos Formales en Aethelgard ({len(st['loans'])}) ===")
    if not st["loans"]:
        print("  (No hay préstamos registrados todavía.)")
    for ln in st["loans"][-10:]:
        print(f"  • [{ln['status'].upper()}] {ln['borrower']} <- {ln['lender']}: {ln['principal']:.1f} MP (devolver {ln['repayment_due']:.1f} MP | vence T-{ln['due_tick']})")
    return True


def _cmd_assembly(cli: Any, args: str) -> bool:
    ap = args.split()
    prop = ap[0] if len(ap) >= 1 else cli.agent.name
    mtype = ap[1].upper() if len(ap) >= 2 else None
    target_e = ap[2] if len(ap) >= 3 else None
    res = cli.world_server.trigger_civic_assembly(
        proposer_name=prop, forced_type=mtype, target_entity=target_e, city_market=cli.city_market
    )
    if res.get("success"):
        m = res["motion"]
        print(f"\n🏛️ Asamblea Comunal: '{m['title']}' (proponente: {m['proposer_name']})")
        print(f"  Resultado: {'APROBADA' if res['passed'] else 'RECHAZADA'} ({m['yes_count']} Sí / {m['no_count']} No / {m['abstain_count']} Abst.)")
        print(f"  Efecto: {res['enacted_effect']}")
        for v in m.get("votes", [])[:8]:
            print(f"    - {v['voter_name']} [{v['faction_id']}]: {v['vote']} ({v['score']:+.2f}) -> {v['rationale']}")
    else:
        print(f"✖ {res.get('error')}")
    return True


def _cmd_agency(cli: Any, args: str) -> bool:
    ap = args.split()
    if not ap:
        print("Uso: /agency <TRADE_WITH_NPC|PROPOSE_CONTRACT|REQUEST_LOAN|CONTRIBUTE_COMMUNAL_BUILD|PROPOSE_LAW> [arg1] [arg2]")
    else:
        tool = ap[0].upper()
        params: Dict[str, Any] = {}
        if tool == "TRADE_WITH_NPC":
            params = {"seller_name": ap[1] if len(ap) > 1 else "Bruno", "commodity_id": ap[2] if len(ap) > 2 else "harina", "quantity": 1.0}
        elif tool == "PROPOSE_CONTRACT":
            params = {"counterparty_name": ap[1] if len(ap) > 1 else "Bruno", "terms": "Suministro gremial CLI", "compensation_silver": 12.0}
        elif tool == "REQUEST_LOAN":
            params = {"amount_silver": float(ap[1]) if len(ap) > 1 else 15.0}
        elif tool == "CONTRIBUTE_COMMUNAL_BUILD":
            params = {"silver_budget": 12.0}
        elif tool == "PROPOSE_LAW":
            params = {"motion_type": ap[1].upper() if len(ap) > 1 else None}
        res = cli.world_server.execute_npc_agency_tool(cli.agent.name, tool, params, city_market=cli.city_market)
        print(f"{'✔' if res.get('success') else '✖'} Agencia [{tool}] de {cli.agent.name}: {res}")
    return True


def _cmd_family(cli: Any, args: str) -> bool:
    target = args if args else cli.agent.name
    res = cli.world_server.get_npc_family_tree(target)
    if "error" in res:
        print(res["error"])
    else:
        t = res["family_tree"]
        print(f"\n=== Árbol Genealógico de {t['npc']} ({t['family_name']} | {t['age']}a | {t['life_stage']} | {t['marital_status']}) ===")
        print(f"  Cónyuge: {t['spouse'] or 'Ninguno'} | Ex-cónyuges: {t['ex_spouses']}")
        print(f"  Padres: {t['parents']} | Hijos: {t['children']} | Hermanos: {t['siblings']}")
        print(f"  Abuelos: {t['grandparents']} | Nietos: {t['grandchildren']}")
        print(f"  Tíos: {t['uncles_aunts']} | Sobrinos: {t['nephews_nieces']} | Primos: {t['cousins']} | Políticos: {t['in_laws']}")
    return True


def _cmd_bonds(cli: Any, args: str) -> bool:
    target = args if args else cli.agent.name
    res = cli.world_server.get_npc_family_tree(target)
    if "error" in res:
        print(res["error"])
    else:
        print(f"\n=== Red de Vínculos Sociales de {res['family_tree']['npc']} ===")
        for b in res["social_bonds"][:10]:
            print(f"  • {b['other']:<14} [{b['stage']:<12}] af={b['affinity']:+.2f} trust={b['trust']:.2f} rom={b['romantic']:.2f} resp={b['respect']:.2f}")
    return True


def _cmd_marry(cli: Any, args: str) -> bool:
    mp = args.split()
    if len(mp) < 2:
        print("Uso: /marry <NombreA> <NombreB>")
    else:
        res = cli.world_server.trigger_marriage(mp[0], mp[1])
        print(f"{'💍' if res.get('success') else '✖'} {res}")
    return True


def _cmd_conceive(cli: Any, args: str) -> bool:
    cp = args.split()
    if len(cp) < 2:
        print("Uso: /conceive <Madre> <Padre>")
    else:
        res = cli.world_server.trigger_conception(cp[0], cp[1])
        print(f"{'👶' if res.get('success') else '✖'} {res}")
    return True


def _cmd_affair(cli: Any, args: str) -> bool:
    ap = args.split()
    if len(ap) < 2:
        print("Uso: /affair <NombreA> <NombreB>")
    else:
        res = cli.world_server.trigger_extramarital_affair(ap[0], ap[1])
        print(f"{'🤫' if res.get('success') else '✖'} {res}")
    return True


def _cmd_secrets(cli: Any, args: str) -> bool:
    ov = cli.world_server.get_social_overview()
    sd = ov["secrets_drama"]
    print(f"\n=== Secretos y Dramas de Aethelgard (Ocultos/Rumor: {sd['hidden_secrets_count']} | Expuestos: {sd['exposed_secrets_count']}) ===")
    for s in sd["recent_secrets"]:
        print(f"  • [{s['status'].upper()}] {s['secret_id']}: {s['description']} | Conocedores: {s['knowers']}")
    return True


def _cmd_mentor(cli: Any, args: str) -> bool:
    mp = args.split()
    if len(mp) < 2:
        print("Uso: /mentor <Mentor> <Aprendiz>")
    else:
        res = cli.world_server.trigger_mentorship(mp[0], mp[1])
        print(f"{'🎓' if res.get('success') else '✖'} {res}")
    return True


def _cmd_demography(cli: Any, args: str) -> bool:
    dp = args.split()
    mode = dp[0].lower() if len(dp) >= 1 and dp[0].lower() in ("lab", "realistic") else None
    mort = None
    if any(x.lower() == "mortality_on" for x in dp):
        mort = True
    elif any(x.lower() == "mortality_off" for x in dp):
        mort = False
    res = cli.world_server.configure_demography(mode=mode, mortality_enabled=mort)
    print(f"⚙ Configuración demográfica: {res['config']}")
    return True


def _cmd_health_justice(cli: Any, args: str) -> bool:
    hj = cli.world_server.get_health_justice_status()
    print(f"\n=== Salud y Justicia Comarcal (Tick {hj['tick']} | {hj['time_str']}) ===")
    print(
        f"  Curanderas: {hj['healers_count']} | Enfermos activos: {hj['active_ailments_count']} | Curaciones totales: {hj['total_treatments']}"
    )
    print(
        f"  Guardias: {hj['guards_count']} | Denuncias abiertas: {hj['open_incidents_count']} | Resueltas: {hj['resolved_incidents_count']} | "
        f"Multas a tesorería: {hj['total_fines_collected']:.2f} MP | Detenidos: {hj['detained_now']}"
    )
    for a in hj["active_ailments"]:
        print(f"    🤒 {a['npc_name']}: {a['ailment_type']} (desde T-{a['started_tick']})")
    for inc in hj["recent_incidents"][-5:]:
        print(f"    🛡️ [{inc['status'].upper()}] {inc['incident_id']} {inc['crime_type']}: {inc['offender']} -> {inc['victim']} (multa={inc['fine_collected']} MP)")
    return True


def _cmd_treat(cli: Any, args: str) -> bool:
    tp = args.split()
    h_name = tp[0] if len(tp) >= 1 else "Elena"
    p_name = tp[1] if len(tp) >= 2 else cli.agent.name
    res = cli.world_server.trigger_healer_treatment(h_name, p_name)
    print(f"{'🌿' if res.get('success') else '✖'} {res}")
    return True


def _cmd_crime(cli: Any, args: str) -> bool:
    cp = args.split(maxsplit=2)
    off = cp[0] if len(cp) >= 1 else "Malcor"
    ct = cp[1] if len(cp) >= 2 else "hurto_desesperado"
    desc = cp[2] if len(cp) >= 3 else "Denuncia vecinal registrada desde CLI."
    res = cli.world_server.report_crime_incident(off, cli.agent.name, ct, cli.player_location, desc)
    print(f"🚨 {res}")
    return True


def _cmd_compare_baseline(cli: Any, args: str) -> bool:
    from experiments.comparative_llm_eval import ComparativeArchitectureEvaluator
    max_d = int(args) if args.isdigit() else 30
    horizons = (1, 7, 14, max_d) if max_d > 14 else (1, 7, max_d)
    rep = ComparativeArchitectureEvaluator.run_multi_horizon_comparison(horizons_days=horizons, try_live_llm=False)
    print(f"\n=== Comparativa Científica: Córtex Desacoplado v40 vs. Full-History Stuffing [{rep['status']}] ===")
    for h in rep["horizons"]:
        d = h["decoupled_v40"]
        b4 = h["full_history_4k"]
        print(
            f"  Día {h['day']:>2}: Desacoplado={d['passed']} ({d['accuracy']*100:.1f}%, {d['avg_prompt_tokens']} tok, p95={d['latency_p95_ms']}ms) | "
            f"Full-History 4K={b4['passed']} ({b4['accuracy']*100:.1f}%, {b4['avg_prompt_tokens_sent']}/{b4['uncapped_history_tokens']} tok, trunc={b4['truncated_entries']}) | "
            f"Ahorro={h['token_savings_vs_uncapped_pct']}%"
        )
    return True


# =============================================================================
# 7. MOTOR MULTIÉPOCA v2: ÉPOCAS, CRÓNICAS, CIENCIA, MULTIESCALA Y REGLAS DSL
# =============================================================================

def _cmd_era(cli: Any, args: str) -> bool:
    ws = cli.world_server
    parts = args.split()
    if len(parts) >= 2 and parts[0].lower() == "switch":
        force = any(p.lower() == "--force" for p in parts[2:])
        try:
            res = ws.switch_era(parts[1], force=force, reason="cli_switch")
            print(f"{'✔' if res.get('success') else '✖'} {res}")
        except ValueError as ve:
            print(f"✖ {ve}")
        return True
    if len(parts) >= 2 and parts[0].lower() == "readiness":
        try:
            r = ws.era_transitions.evaluate_transition_readiness(ws, parts[1])
            print(
                f"\n=== Preparación No Determinista hacia '{parts[1]}' (Elegible={r['eligible']}, "
                f"{r['conditions_met_count']}/{r['conditions_total']}, score={r['overall_readiness']:.2f}) ==="
            )
            for k, v in r["conditions"].items():
                print(f"  [{'✓' if v['met'] else ' '}] {k}: {v['detail']}")
        except ValueError as ve:
            print(f"✖ {ve}")
        return True
    if len(parts) >= 2 and parts[0].lower() == "reset":
        from core.era_engine import EraRegistry
        from core.services.era_world_service import reset_world_to_era
        target = parts[1].strip()
        try:
            if target in set(EraRegistry.list_scenario_ids()):
                res = reset_world_to_era(ws, scenario_id=target, city_market=cli.city_market)
            else:
                res = reset_world_to_era(ws, era_id=target, city_market=cli.city_market)
            cli.player_location = res["default_location_id"]
            if ws.active_agents:
                cli.agent = next(iter(ws.active_agents.values()))
            st_new = res["era_status"]
            print(
                f"✔ Mundo recargado: {st_new['scenario_name']} ({st_new['scenario_id']}) · "
                f"{st_new['biomes_count']} biomas, {st_new['locations_count']} salas, "
                f"{st_new['plots_count']} solares, {st_new['npcs_count']} NPCs."
            )
        except ValueError as ve:
            print(f"✖ {ve}")
        return True
    st = ws.get_era_status()
    print(
        f"\n=== Motor Multiépoca v{st['engine_version']} (Esquema v{st['schema_version']}) ===\n"
        f"  Época: {st['era_name']} ({st['era_id']}) | Escenario: {st['scenario_name']} ({st['scenario_id']})\n"
        f"  Año calendario: {st['formatted_calendar_year']} | Moneda: {st['currency']['name']} ({st['currency']['symbol']})\n"
        f"  Biomas: {st['biomes_count']} | Pasos: {st['passes_count']} | Salas: {st['locations_count']} | Solares: {st['plots_count']} | Población: {st['npcs_count']}"
    )
    return True


def _cmd_worlds(cli: Any, args: str) -> bool:
    from core.era_engine import EraRegistry
    parts = args.split()
    if len(parts) >= 2 and parts[0].lower() in ("load", "use", "reset"):
        return _cmd_era(cli, f"reset {parts[1]}")
    worlds = EraRegistry.list_worlds_summary()
    active_sid = cli.world_server.scenario.scenario_id
    print(f"\n=== Catálogo Declarativo de Mundos y Sociedades (`worlds/` — {len(worlds)} paquetes) ===")
    for w in worlds:
        mark = "★" if w["scenario_id"] == active_sid else "•"
        soc_tag = f" [sociedad:{w['society_id']}]" if w.get("society_id") else ""
        print(
            f"  {mark} {w['scenario_id']:<26} | {w['name']} ({w['era_id']}{soc_tag}) — "
            f"{w['biomes_count']} biomas, {w['passes_count']} pasos, {w['locations_count']} salas, "
            f"{w['plots_count']} solares, {w['npcs_count']} NPCs"
        )
    print("  Usa `/worlds load <world_id>` para cargar cualquier mundo o sociedad en caliente.")
    return True


def _cmd_chronicle(cli: Any, args: str) -> bool:
    import os
    ws = cli.world_server
    tokens = args.split()
    style = None
    fmt = "structured"
    use_llm = False
    export_path = None
    clean_tokens = []
    i = 0
    while i < len(tokens):
        tk = tokens[i]
        if tk == "--style" and i + 1 < len(tokens):
            style = tokens[i + 1].strip().lower()
            i += 2
        elif tk == "--format" and i + 1 < len(tokens):
            fmt = tokens[i + 1].strip().lower()
            i += 2
        elif tk == "--llm":
            use_llm = True
            i += 1
        elif tk == "--export" and i + 1 < len(tokens):
            export_path = tokens[i + 1].strip()
            i += 2
        else:
            clean_tokens.append(tk)
            i += 1

    level = clean_tokens[0].lower() if clean_tokens else "global"
    subject = " ".join(clean_tokens[1:]).strip() if len(clean_tokens) > 1 else ""
    hist = ws.historian
    if level == "biography" and subject:
        out = hist.generate_biography(subject, format_mode=fmt, style=style, use_llm=use_llm)
    elif level == "family" and subject:
        out = hist.generate_family_history(subject, format_mode=fmt, style=style, use_llm=use_llm)
    elif level == "local" and subject:
        out = hist.generate_local_history(subject, format_mode=fmt, style=style, use_llm=use_llm)
    elif level == "institutional" and subject:
        out = hist.generate_institutional_history(subject, format_mode=fmt, style=style, use_llm=use_llm)
    elif level == "technological":
        out = hist.generate_technological_history(tech_id=subject or None, format_mode=fmt, style=style, use_llm=use_llm)
    else:
        out = hist.generate_global_chronicle(format_mode=fmt, style=style, use_llm=use_llm)

    aud = out.get("grounding_audit") or {}
    print(
        f"\n=== Crónica del Historiador [{out['level']} · estilo={out.get('style')} · {out['subject']} · "
        f"{out['events_count']} eventos · Grounding={'OK' if aud.get('passed') else 'REVISIÓN'} ({int(aud.get('grounding_score', 1.0)*100)}%)] ==="
    )
    print(out["narrative"][:2400])
    if export_path:
        ext = os.path.splitext(export_path)[1].lower()
        efmt = "html" if ext in (".html", ".htm") else ("json" if ext == ".json" else "markdown")
        exp = hist.export_chronicle(out, export_format=efmt)
        parent = os.path.dirname(os.path.abspath(export_path))
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(export_path, "w", encoding="utf-8") as fh:
            fh.write(exp["content"])
        print(f"✔ Dossier exportado en '{export_path}' ({efmt}).")
    return True


def _cmd_event(cli: Any, args: str) -> bool:
    import os
    tokens = args.split()
    export_path = None
    clean_tokens = []
    i = 0
    while i < len(tokens):
        if tokens[i] == "--export" and i + 1 < len(tokens):
            export_path = tokens[i + 1].strip()
            i += 2
        else:
            clean_tokens.append(tokens[i])
            i += 1
    ev_id = clean_tokens[0].strip() if clean_tokens else ""
    if not ev_id:
        cat = cli.world_server.historian.get_subject_catalog()
        print("\n=== Eventos Destacados (usa `/event <event_id> [--export file.html|md]` para Expediente Forense) ===")
        for fe in cat["featured_events"][:10]:
            print(f"  • {fe['event_id']} [Año {fe['calendar_year']} | {fe['event_type']} | causas={fe['causes_count']} | perc={fe['perceptions_count']}] {fe['summary']}")
        return True
    dos = cli.world_server.historian.reconstruct_event_dossier(ev_id)
    if not dos.get("success"):
        print(f"✖ {dos.get('error')}")
        return True
    ev = dos["event"]
    tvp = dos["truth_vs_perceptions"]
    evid = ev.get("evidence") or {}
    print(f"\n=== Expediente Forense [{ev['event_id']}] · Año {ev['calendar_year']} · {ev['event_type']} ({dos['certainty_label']}, fuentes={evid.get('sources', [])}) ===")
    print(f"  Hecho objetivo: {tvp['objective_fact']}")
    print(f"  Precondiciones: {tvp['preconditions']}")
    print(f"  Roles (§16.3):  {dos['participants_by_role']}")
    print(f"  Cautela causal: {dos['causal_caution_note']}")
    print(f"  Ancestros causales ({len(dos['causal_ancestry'])}): {[a['event_id'] for a in dos['causal_ancestry'][:6]]}")
    print(f"  Consecuencias ({len(dos['causal_descendants'])}): {[d['event_id'] for d in dos['causal_descendants'][:6]]}")
    if tvp["divergent_versions"]:
        print("  Percepciones/Rumores divergentes:")
        for v in tvp["divergent_versions"]:
            print(f"    - [{v['distortion_type']}] {v['observer']}: «{v['belief']}»")
    if export_path:
        ext = os.path.splitext(export_path)[1].lower()
        efmt = "html" if ext in (".html", ".htm") else ("json" if ext == ".json" else "markdown")
        exp = cli.world_server.historian.export_event_dossier(dos, export_format=efmt)
        parent = os.path.dirname(os.path.abspath(export_path))
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(export_path, "w", encoding="utf-8") as fh:
            fh.write(exp["content"])
        print(f"✔ Expediente forense exportado en '{export_path}' ({efmt}).")
    return True


def _cmd_demo(cli: Any, args: str) -> bool:
    """Ejecuta en CLI una de las 2 demostraciones guiadas del Historiador (`crisis_chain` | `five_generations`)."""
    from core.api_routes import APIContext, POST_V2_LOCKED_ROUTES
    parts = args.split()
    demo_id = parts[0].lower() if parts else "crisis_chain"
    if demo_id not in ("crisis_chain", "five_generations"):
        print("Uso: /demo <crisis_chain|five_generations> [seed]")
        return True
    payload = {"demo": demo_id}
    if len(parts) >= 2:
        try:
            payload["seed"] = int(parts[1])
        except ValueError:
            print(f"✖ Semilla inválida '{parts[1]}': debe ser un número entero.")
            return True
    ctx = APIContext(
        world_server=cli.world_server,
        city_market=cli.city_market,
        multiplayer_engine=cli.multiplayer_engine,
        resolve_safe_path=lambda p, exts: p,
    )
    res, code = POST_V2_LOCKED_ROUTES["/api/v2/historian/demo"](ctx, payload)
    if code != 200 or not res.get("success"):
        print(f"✖ Error en demo '{demo_id}': {res}")
        return True
    m = res.get("pfc_metrics") or {}
    hf = m.get("historian_fidelity") or {}
    bc = m.get("biographical_coherence") or {}
    ct = m.get("causal_traceability") or {}
    print(f"\n=== Demo Guiada '{demo_id}' Completada (Año {cli.world_server.chronos.calendar_year}) ===")
    print(
        f"  Grounding: {int(round(float(hf.get('grounding_score', 1.0)) * 100))}% | "
        f"Contradicciones: {bc.get('contradictions_count', 0)} | "
        f"Aristas rotas: {ct.get('broken_causal_edges', 0)} | "
        f"Evento destacado: {res.get('featured_event_id')}"
    )
    if res.get("chronicle"):
        print("\n" + str(res["chronicle"].get("narrative", ""))[:1200])
    return True


def _cmd_pfc_metrics(cli: Any, args: str) -> bool:
    import json
    m = cli.world_server.historian.compute_pfc_history_metrics()
    print("\n=== Métricas Formales PFC §18.1 + Fidelidad del Historiador ===")
    print(json.dumps(m, ensure_ascii=False, indent=2))
    return True


def _cmd_science(cli: Any, args: str) -> bool:
    sci = cli.world_server.science
    m = sci.get_metrics()
    print(
        f"\n=== Motor Científico e Invención (Modelo físico v{m['model_version']}) ===\n"
        f"  Investigaciones: {m['investigations_count']} | Hipótesis: {m['hypotheses_count']} (falsadas: {m['hypotheses_falsified']}) | Ensayos: {m['trials_count']}\n"
        f"  Materiales emergentes: {m['novelty_emergent_materials']} | Tecnologías emergentes: {m['novelty_emergent_technologies']} "
        f"(validez={m['functional_validity_rate']*100:.1f}%, calibración={m['scientific_calibration_ratio']*100:.1f}%)"
    )
    for t in list(sci.technologies.values())[-6:]:
        print(f"  • [{t.maturity.upper()}] {t.tech_id} '{t.name}' v{t.version} por {t.inventor_npc} (adoptantes={len(t.adopters)})")
    return True


def _cmd_timeskip(cli: Any, args: str) -> bool:
    parts = args.split()
    max_by_scale = {"tick": 500, "day": 365, "week": 520, "month": 240, "year": 250, "decade": 50, "century": 10}
    steps = int(parts[0]) if (len(parts) >= 1 and parts[0].isdigit()) else 1
    scale = parts[1].lower() if len(parts) >= 2 else "year"
    if scale not in max_by_scale:
        print(f"✖ Escala desconocida '{scale}'. Válidas: {list(max_by_scale.keys())}")
        return True
    if steps < 1 or steps > max_by_scale[scale]:
        print(f"✖ Pasos fuera de rango para '{scale}' (permitido: 1..{max_by_scale[scale]}).")
        return True
    res = cli.world_server.multiscale.advance_compressed(cli.world_server, steps=steps, scale=scale)
    if not res.get("success"):
        print(f"✖ {res.get('error')}")
    elif scale == "tick":
        print(f"✔ Avanzados {steps} ticks.")
    else:
        iv = res["interval"]
        print(f"⏩ {iv['summary']} ({iv['elapsed_wall_ms']} ms)")
    return True


def _cmd_rules(cli: Any, args: str) -> bool:
    ws = cli.world_server
    re_eng = ws.rule_extensions
    print(
        f"\n=== Extensiones de Reglas Físicas DSL (Modelo v{ws.science.physics.model_version}) ===\n"
        f"  Anomalías registradas: {len(re_eng.anomalies)} | Reglas propuestas: {len(re_eng.rules)} | Modificadores activos: {len(ws.science.physics.active_rule_modifiers)}"
    )
    for r in list(re_eng.rules.values())[-6:]:
        print(f"  • [{r.status.upper()}] {r.rule_id} '{r.name}' ({r.domain}) -> v{r.applied_model_version or '-'}")
    return True


def _cmd_societies(cli: Any, args: str) -> bool:
    ws = cli.world_server
    parts = args.split()
    if parts and parts[0].lower() == "step":
        yrs = int(parts[1]) if (len(parts) > 1 and parts[1].isdigit()) else 5
        if yrs < 1 or yrs > 200:
            print("✖ Años fuera de rango para /societies step (permitido: 1..200).")
            return True
        res = ws.multi_society.step_inter_society_cycle(world_server=ws, years=yrs, tick=ws.chronos.tick)
        print(f"🌍 Evolución multi-sociedad ({yrs} años): épocas={res['era_spread']} | desfase={res['has_asynchronous_era_lag']} | eventos={len(res['events'])}")
        return True
    if parts and parts[0].lower() == "trade":
        soc_id = parts[1] if len(parts) > 1 else next(iter(ws.multi_society.societies.keys()), "")
        action = parts[2].lower() if len(parts) > 2 else "import_specialty"
        tech_id = parts[3] if len(parts) > 3 else None
        res = ws.multi_society.execute_inter_society_trade(
            world_server=ws, society_id=soc_id, action=action, tech_id=tech_id, tick=ws.chronos.tick
        )
        print(f"{'🤝' if res.get('success') else '✖'} {res}")
        return True
    ov = ws.multi_society.get_overview()
    print(f"\n=== Panorama Multi-Sociedad (Desfase de épocas={ov['has_asynchronous_era_lag']}) ===")
    for s in ov["societies"]:
        print(f"  • {s['name']} [{s['era_id']}] | Pob={s['population']} | Apertura={s['openness']} | Espec={s['specializations']} | Techs={s['known_tech_ids']}")
    return True


def _cmd_compare_seeds(cli: Any, args: str) -> bool:
    from core.era_engine import EraRegistry
    from core.services.era_world_service import compare_civilization_seeds
    parts = args.split()
    era_id = parts[0] if len(parts) >= 1 else cli.world_server.era_package.era_id
    if era_id not in set(EraRegistry.list_era_ids()):
        print(f"✖ Época desconocida: '{era_id}'. Disponibles: {EraRegistry.list_era_ids()}")
        return True
    seed_a = int(parts[1]) if len(parts) >= 2 and parts[1].isdigit() else 101
    seed_b = int(parts[2]) if len(parts) >= 3 and parts[2].isdigit() else 202
    decades = int(parts[3]) if len(parts) >= 4 and parts[3].isdigit() else 5
    if decades < 1 or decades > 20:
        print("✖ Décadas fuera de rango para /compare_seeds (permitido: 1..20).")
        return True
    rep = compare_civilization_seeds(era_id=era_id, seed_a=seed_a, seed_b=seed_b, decades=decades)
    print(f"\n=== Comparativa de Divergencia Civilizatoria ({era_id}) ===")
    print(f"  {rep['diff']['summary']}")
    print(f"  Semilla A ({seed_a}): {rep['world_a']['technologies_count']} techs, {rep['world_a']['materials_count']} mats, pob={rep['world_a']['population_end']}")
    print(f"  Semilla B ({seed_b}): {rep['world_b']['technologies_count']} techs, {rep['world_b']['materials_count']} mats, pob={rep['world_b']['population_end']}")
    return True


def _cmd_v2_benchmark(cli: Any, args: str) -> bool:
    from experiments.v2_experiments import V2ComparativeExperimentSuite
    rep = V2ComparativeExperimentSuite.run_all_v2_experiments()
    print(f"\n=== Suite Experimental Comparativa v2: {rep['experiments_passed']}/{rep['experiments_total']} PASS (all_passed={rep['all_passed']}) ===")
    for rname, rdata in rep["science_4_regimes"]["regimes"].items():
        m = rdata["metrics"]
        print(f"  • Régimen {rname:<22}: techs={m['novelty_emergent_technologies']} mats={m['novelty_emergent_materials']} ideas_expr={rdata['expressive_ideas_count']} ({rdata['elapsed_ms']} ms)")
    mg = rep["multi_era_and_generations"]
    print(f"  • Multiépoca 4 eras={list(mg['eras_checked'].keys())} | Gemelos divergen={mg['twin_worlds_diverged']} | Redescubrimiento={mg['rediscovery_success']} | Desfase={mg['multi_society_asynchronous_lag']} | SQLite={mg['sqlite_pause_resume_invariant']}")
    return True


CLI_COMMAND_HANDLERS: Dict[str, Callable[[Any, str], bool]] = {
    "/exit": _cmd_exit, "exit": _cmd_exit, "quit": _cmd_exit,
    "/help": _cmd_help, "help": _cmd_help,
    "/npcs": _cmd_npcs, "/agents": _cmd_npcs,
    "/switch": _cmd_switch,
    "/world": _cmd_world,
    "/where": _cmd_where,
    "/goto": _cmd_goto,
    "/say": _cmd_say,
    "/whisper": _cmd_whisper,
    "/talk_to": _cmd_talk_to,
    "/weather": _cmd_weather, "/clima": _cmd_weather, "/time": _cmd_weather,
    "/tick": _cmd_tick,
    "/brain": _cmd_brain,
    "/memprof": _cmd_memprof,
    "/memaudit": _cmd_memaudit,
    "/evolution": _cmd_evolution,
    "/coremem": _cmd_coremem,
    "/coremem_set": _cmd_coremem_set,
    "/facts": _cmd_facts,
    "/assert_fact": _cmd_assert_fact,
    "/entities": _cmd_entities,
    "/skills": _cmd_skills,
    "/read_book": _cmd_read_book,
    "/presets": _cmd_presets,
    "/seed": _cmd_seed,
    "/seed_custom": _cmd_seed_custom,
    "/diffuse": _cmd_diffuse,
    "/sleep": _cmd_sleep,
    "/search": _cmd_search,
    "/perceive": _cmd_perceive,
    "/perceive_spatial": _cmd_perceive_spatial,
    "/psyche": _cmd_psyche,
    "/kinesics": _cmd_kinesics,
    "/plan": _cmd_plan,
    "/fail_task": _cmd_fail_task,
    "/inventory": _cmd_inventory, "/items": _cmd_inventory,
    "/actions": _cmd_actions,
    "/tom": _cmd_tom,
    "/contracts": _cmd_contracts,
    "/propose_contract": _cmd_propose_contract,
    "/attractors": _cmd_attractors,
    "/rumor": _cmd_rumor,
    "/lod": _cmd_lod,
    "/market": _cmd_market,
    "/buy": _cmd_buy,
    "/npc_economy": _cmd_npc_economy,
    "/bounties": _cmd_bounties,
    "/plots": _cmd_plots,
    "/build": _cmd_build,
    "/llm": _cmd_llm,
    "/llm_model": _cmd_llm_model,
    "/llm_router": _cmd_llm_router,
    "/llm_bench_dual": _cmd_llm_bench_dual,
    "/save": _cmd_save,
    "/load": _cmd_load,
    "/export": _cmd_export,
    "/scenario": _cmd_scenario,
    "/autonomy": _cmd_autonomy,
    "/benchmark": _cmd_benchmark,
    "/ablation": _cmd_ablation,
    "/reputation": _cmd_reputation,
    "/deed": _cmd_deed,
    "/diary": _cmd_diary,
    "/lessons": _cmd_lessons,
    "/trade": _cmd_trade,
    "/politics": _cmd_politics, "/laws": _cmd_politics, "/treasury": _cmd_politics,
    "/loans": _cmd_loans,
    "/assembly": _cmd_assembly,
    "/agency": _cmd_agency,
    "/family": _cmd_family,
    "/bonds": _cmd_bonds,
    "/marry": _cmd_marry,
    "/conceive": _cmd_conceive,
    "/affair": _cmd_affair,
    "/secrets": _cmd_secrets,
    "/mentor": _cmd_mentor,
    "/demography": _cmd_demography,
    "/health": _cmd_health_justice, "/justice": _cmd_health_justice,
    "/treat": _cmd_treat,
    "/crime": _cmd_crime,
    "/compare_baseline": _cmd_compare_baseline,
    "/era": _cmd_era,
    "/worlds": _cmd_worlds,
    "/chronicle": _cmd_chronicle,
    "/event": _cmd_event,
    "/demo": _cmd_demo,
    "/pfc_metrics": _cmd_pfc_metrics,
    "/science": _cmd_science,
    "/timeskip": _cmd_timeskip,
    "/rules": _cmd_rules,
    "/societies": _cmd_societies,
    "/compare_seeds": _cmd_compare_seeds,
    "/v2_benchmark": _cmd_v2_benchmark,
}
