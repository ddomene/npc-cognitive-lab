#!/usr/bin/env python3
"""
Consola Interactiva (CLI) para NPC Cognitive Lab (v40 - Aethelgard).
Opera directamente sobre la fuente única de verdad (WorldServer.active_agents),
los 205 NPCs, 162 salas, 20 biomas, Córtex Cognitivo de Vanguardia, Cognitive Seeding,
Ingestión Documental, Difusión Social, Economía Gremial en Monedas de Plata y Persistencia SQLite.
"""
import sys
import os
import re
from typing import Optional

if sys.platform == 'win32':
    try:
        os.system('chcp 65001 >nul 2>&1')
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        if hasattr(sys.stderr, 'reconfigure'):
            sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from core.world_server import WorldServer
from core.brain_inspector import BrainInspector
from core.memory_profiler import MemoryProfiler, PopulationMemoryAudit, MemoryEvolutionTracker
from core.cog_lod import CognitiveLODManager
from core.narrative_attractors import NarrativeFieldManager
from core.epidemic_rumors import RumorEpidemicEngine
from core.resource_market import CityResourceMarket
from core.emergent_economy import EmergentEconomyEngine
from core.multiplayer_influence import MultiplayerInfluenceEngine
from memory.knowledge_ingestion import KnowledgeIngestionEngine
from memory.cognitive_seeding import CognitiveSeedingEngine
from experiments.benchmarks import ScientificBenchmarkSuite
import scenarios.tavern_commerce as sc1
import scenarios.social_diffusion_scenario as sc2
import scenarios.awakening_aethelgard as sc3


def parse_perceive_args(raw_args: str):
    val = None
    imp = None
    prov = "direct_experience"
    num_matches = re.findall(r'([+-]?\d+(?:\.\d+)?)', raw_args)
    if num_matches:
        try:
            c0 = float(num_matches[0])
            if -1.0 <= c0 <= 1.0:
                val = c0
        except ValueError:
            pass
        if len(num_matches) >= 2:
            try:
                c1 = float(num_matches[1])
                if 0.0 <= c1 <= 1.0:
                    imp = c1
            except ValueError:
                pass

    if re.search(r'\bsocial\b', raw_args, re.IGNORECASE):
        prov = "social_transmission"
    elif re.search(r'\bdirect\b', raw_args, re.IGNORECASE):
        prov = "direct_experience"

    clean_text = re.sub(r'\b(social|direct)\b', '', raw_args, flags=re.IGNORECASE)
    clean_text = re.sub(r'([+-]?\d+(?:\.\d+)?)', '', clean_text).strip(" \"'\t\n\r")
    if not clean_text:
        clean_text = "Estímulo ambiental neutro"
    return clean_text, val, imp, prov


class AethelgardCLI:
    """Sesión interactiva CLI v40 alineada con el motor de Aethelgard."""

    def __init__(self, enable_local_llm: bool = True, starter_npc: str = "Valia"):
        self.world_server = WorldServer(enable_local_llm=enable_local_llm)
        self.city_market = CityResourceMarket()
        self.world_server.city_market = self.city_market
        self.multiplayer_engine = MultiplayerInfluenceEngine()
        self.lod_manager = CognitiveLODManager()
        self.narrative_fields = NarrativeFieldManager()
        self.rumor_engine = RumorEpidemicEngine()

        self.player_name = "Aventurero"
        self.player_location = "plaza_valle"

        for name in ("Valia", "Bruno", "Tressa", "Nessa", "Marta", "Julian", "Guy"):
            ag = self.world_server.get_or_create_full_agent(name)
            if ag:
                MemoryProfiler.profile_agent(ag, current_tick=self.world_server.chronos.tick)

        self.lod_manager.set_agent_distance("Valia", 8.0)
        self.lod_manager.set_agent_distance("Bruno", 18.0)
        self.lod_manager.set_agent_distance("Marta", 45.0)
        self.lod_manager.set_agent_distance("Julian", 120.0)

        self.agent = self.world_server.get_or_create_full_agent(starter_npc) or next(iter(self.world_server.active_agents.values()))

    @property
    def current_tick(self) -> int:
        return self.world_server.chronos.tick

    def print_banner(self):
        print("=" * 88)
        print("  NPC COGNITIVE LAB (v40 - AETHELGARD) — CONSOLA INTERACTIVA DE INVESTIGACIÓN")
        print(f"  [{len(self.world_server.npcs)} NPCs | {len(self.world_server.locations)} Salas | 20 Biomas | Monedas de Plata | SQLite]")
        print("=" * 88)
        print("Navegación, Mundo y Diálogo:")
        print("  /world, /where, /goto <sala>, /npcs [filtro], /switch <NPC>")
        print("  /say <mensaje>, /whisper <NPC> <mensaje>, /talk_to <OtroNPC> <Tema>")
        print("  /weather (/clima, /time), /tick [N], /plots, /build <plot_id> <madera> <piedra> [nom]")
        print("  /llm, /llm_model <model_id>, /llm_router <auto_dual|dual_forced|single> [prim] [fast], /llm_bench_dual")
        print("-" * 88)
        print("Memoria Vanguardista v40, Seeding, Libros y Difusión:")
        print("  /brain [NPC], /memprof [NPC], /memaudit, /evolution [NPC]")
        print("  /coremem [bloque], /coremem_set <bloque> <texto>")
        print("  /facts [as_of_tick], /assert_fact <sujeto> | <predicado> | <valor>")
        print("  /entities [query], /skills, /search <consulta>, /sleep")
        print("  /read_book <titulo> | <autor> | <categoria> | <texto>")
        print("  /presets, /seed <preset_id>, /seed_custom <narrativa>")
        print("  /diffuse [loc_id]")
        print("-" * 88)
        print("Cognición, Economía Gremial, Escenarios y Persistencia:")
        print("  /perceive <texto> [val] [imp] [direct|social]")
        print("  /perceive_spatial <texto> | <dist_m> | <ang_deg> | <ruido_db>")
        print("  /psyche, /kinesics, /plan, /fail_task <razon>, /inventory, /actions")
        print("  /tom [NPC], /contracts, /propose_contract <NPC> | <terminos> | <pago>")
        print("  /attractors, /rumor <receptor> | <tema> | <afirmacion>, /lod [dist_m]")
        print("  /market, /buy <recurso> <qty>, /trade <comm_id> [qty], /npc_economy, /bounties")
        print("  /reputation [NPC], /deed <help|scam|fair_trade> <descripcion>")
        print("  /diary [NPC], /lessons [NPC]")
        print("  /politics, /laws, /treasury, /loans, /assembly [NPC] [tipo], /agency <tool> [params]")
        print("  /family [NPC], /bonds [NPC], /marry <A> <B>, /conceive <Madre> <Padre>")
        print("  /affair <A> <B>, /secrets, /mentor <Mentor> <Aprendiz>, /demography [lab|realistic] [mortality_on|off]")
        print("  /health, /treat <Curandera> <Paciente>, /crime <Infractor> <tipo>, /justice, /compare_baseline [dias]")
        print("  /save [db_path], /load [db_path], /export [json_path]")
        print("  /scenario <1|2|3>, /autonomy, /benchmark, /ablation, /help, /exit")
        print("=" * 88)

    def execute_command(self, cmd: str) -> bool:
        """Ejecuta un comando CLI. Devuelve False si el usuario solicita salir."""
        cmd = cmd.strip()
        if not cmd:
            return True

        parts = cmd.split(maxsplit=1)
        action = parts[0].lower()
        args = parts[1].strip() if len(parts) > 1 else ""

        if action in ("/exit", "exit", "quit"):
            print("Cerrando sesión de Aethelgard Cognitive Lab.")
            return False

        elif action in ("/help", "help"):
            self.print_banner()

        elif action in ("/npcs", "/agents"):
            q = args.lower()
            matches = [
                n for name, n in self.world_server.npcs.items()
                if not q or q in f"{name} {n['role']} {n['residence_id']} {n['workplace_id']}".lower()
            ]
            print(f"\nCenso de Aethelgard ({len(matches)} coincidencias de {len(self.world_server.npcs)} NPCs):")
            for n in matches[:25]:
                inst = "●" if n["name"] in self.world_server.active_agents else "○"
                print(f"  {inst} {n['name']:<14} | {n['role']:<34} | Sala: {n.get('current_location')}")
            if len(matches) > 25:
                print(f"  ... y {len(matches) - 25} más. Usa '/npcs <filtro>' para acotar.")

        elif action == "/switch":
            if not args:
                print("Uso: /switch <NombreNPC>")
            else:
                ag = self.world_server.get_or_create_full_agent(args)
                if ag:
                    self.agent = ag
                    print(f"NPC activo cambiado a: {self.agent.name} ({self.agent.role}) | Sala: {self.world_server.npcs[self.agent.name].get('current_location')}")
                else:
                    print(f"NPC '{args}' no encontrado en Aethelgard.")

        elif action == "/world":
            wm = self.world_server.get_world_map()
            print(f"\n=== {wm['world_name']} ===")
            print(f"Clima/Hora: {wm['chronos']['environment_headline']}")
            print(f"Biomas: {len(wm['regions'])} | Salas: {wm['total_locations']} | Solares: {wm['total_plots']} | NPCs: {wm['total_npcs']}")
            for r in wm["regions"]:
                cnt = sum(1 for l in self.world_server.locations.values() if l.region == r["id"])
                print(f"  • [{r['id']:<11}] {r['name']} ({cnt} salas)")

        elif action == "/where":
            det = self.world_server.get_location_details(self.player_location)
            if "error" in det:
                print(det["error"])
            else:
                loc = det["location"]
                occ = loc.get("occupants", [])
                print(f"\nUbicación actual: {loc['name']} ({loc['id']} | Bioma: {loc['region']} | Acceso: {loc['space_type']})")
                print(f"Descripción: {loc['description']}")
                print(f"Presentes ({len(occ)}): {', '.join(occ) if occ else 'Sala vacía'}")

        elif action == "/goto":
            if not args:
                print("Uso: /goto <id_sala>")
            else:
                res = self.world_server.request_entry_permission(args, self.player_name, from_location_id=self.player_location)
                if res.get("allowed"):
                    self.player_location = args
                    print(f"✔ Te desplazas a '{args}'. {res.get('message', res.get('dialogue', ''))}")
                else:
                    print(f"✖ Acceso denegado: {res.get('message', res.get('dialogue', res.get('reason')))}")

        elif action == "/say":
            if not args:
                print("Uso: /say <mensaje>")
            else:
                res = self.world_server.broadcast_general_room_chat(self.player_location, self.player_name, args)
                if res.get("empty_room"):
                    print(res["empty_room_echo"])
                else:
                    print(f"\n[Sala: {res.get('location_name')} | Dominio: {res.get('domain')}]")
                    for r in res.get("npc_responses", []):
                        tag = "★ PRINCIPAL" if r.get("turn_role") == "primary_speaker" else "○ SECUNDARIO"
                        print(f"  [{tag} | {r.get('engine_used')}] {r['npc']} ({r['role']}) {r['stage_direction']}: \"{r['speech']}\"")
                    for amb in res.get("ambient_reactions", []):
                        print(f"  [Ambiente] {amb.get('npc')}: {amb.get('action')}")

        elif action == "/whisper":
            w_parts = args.split(maxsplit=1)
            if len(w_parts) < 2:
                print("Uso: /whisper <NombreNPC> <mensaje>")
            else:
                res = self.world_server.whisper_direct_npc_chat(w_parts[0], self.player_name, w_parts[1])
                if "error" in res:
                    print(res["error"])
                else:
                    print(f"\n[Susurro | {res.get('engine_used')}] {res['interlocutor']} ({res['role']}) {res['stage_direction']}: \"{res['speech']}\"")

        elif action == "/talk_to":
            t_parts = args.split(maxsplit=1)
            if len(t_parts) < 2:
                print("Uso: /talk_to <OtroNPC> <Tema>")
            else:
                other = self.world_server.get_or_create_full_agent(t_parts[0])
                if not other:
                    print(f"NPC '{t_parts[0]}' no encontrado.")
                else:
                    out = self.agent.interact_with(other, topic=t_parts[1])
                    print(f"\n{out['utterance']['full_dialogue']}")
                    print(f"  [ToM de {other.name}]: {out['tom_evaluation']['verdict']} — {out['tom_evaluation']['internal_thought']}")

        elif action in ("/weather", "/clima", "/time"):
            loc = self.world_server.locations.get(self.player_location)
            biome = loc.region if loc else "valle"
            atmo = self.world_server.chronos.get_atmospheric_state(biome)
            print(f"\n{atmo['environment_headline']}")
            print(f"  Tick: {atmo['tick']} | Pasos bloqueados por temporal: {atmo['blocked_routes_count']}")

        elif action == "/tick":
            steps = int(args) if args.isdigit() else 1
            sim = self.world_server.advance_simulation(steps)
            mkt_cl = self.world_server.step_market_with_climate_and_politics(self.city_market, elapsed_ticks=steps)
            print(f"✔ Avanzados {steps} tick(s) -> Tick {sim['current_tick']} ({sim['time_str']}) | Eventos: {sim['new_events_count']}")
            if mkt_cl.get("disruptions"):
                print(f"  ⚠️ Cortes climáticos en mercado: {', '.join(mkt_cl['disruptions'])}")
            for ev in sim.get("recent_events", [])[-5:]:
                print(f"  {ev.get('message')}")

        elif action == "/brain":
            target = args if args else self.agent.name
            brain = self.world_server.get_npc_full_brain(target)
            if brain:
                print(BrainInspector.render_ascii_dashboard(brain))
            else:
                print(f"NPC '{target}' no encontrado.")

        elif action == "/memprof":
            target_ag = self.world_server.get_or_create_full_agent(args) if args else self.agent
            if target_ag:
                tel = MemoryProfiler.profile_agent(target_ag, current_tick=self.current_tick)
                print(MemoryProfiler.format_telemetry_report(tel))
            else:
                print(f"NPC '{args}' no encontrado.")

        elif action == "/memaudit":
            audit = PopulationMemoryAudit.audit_all(self.world_server.active_agents, current_tick=self.current_tick)
            print(PopulationMemoryAudit.format_population_report(audit))

        elif action == "/evolution":
            target = args if args else self.agent.name
            print(MemoryEvolutionTracker.format_evolution_report(target))

        elif action == "/coremem":
            blocks = self.agent.memory.cortex.core_memory.blocks
            if args and args.lower() in blocks:
                print(blocks[args.lower()].to_xml())
            else:
                print(self.agent.memory.cortex.core_memory.compile_for_prompt())

        elif action == "/coremem_set":
            c_parts = args.split(maxsplit=1)
            if len(c_parts) < 2:
                print("Uso: /coremem_set <persona|human|active_task|scratchpad> <nuevo texto>")
            else:
                res = self.agent.memory.cortex.core_memory.rewrite(c_parts[0], c_parts[1])
                print(res)

        elif action == "/facts":
            bt = self.agent.memory.cortex.bi_temporal
            if args.isdigit():
                as_of = int(args)
                facts = bt.query_as_of(as_of)
                print(f"\nHechos bi-temporales de {self.agent.name} válidos en Tick {as_of} ({len(facts)}):")
            else:
                facts = bt.query_current_facts()
                print(f"\nHechos bi-temporales vigentes de {self.agent.name} ({len(facts)}):")
            for f in facts:
                print(f"  • {f.summary()}")

        elif action == "/assert_fact":
            f_parts = [p.strip() for p in args.split("|")]
            if len(f_parts) < 3:
                print("Uso: /assert_fact <sujeto> | <predicado> | <valor>")
            else:
                f_obj = self.agent.memory.cortex.bi_temporal.assert_fact(
                    subject=f_parts[0], predicate=f_parts[1], object_value=f_parts[2],
                    tick=self.current_tick, source_type="direct_observation"
                )
                print(f"✔ Hecho asertado: {f_obj.summary()}")

        elif action == "/entities":
            cortex = self.agent.memory.cortex
            print(f"\nEntidades ({len(cortex.entities)}): {', '.join(sorted(cortex.entities)[:20])}")
            for rel in cortex.relations[:15]:
                print(f"  • {rel.source_entity} --[{rel.relation_type} w={rel.weight:.2f}]--> {rel.target_entity} ({rel.notes})")
            if args:
                act = cortex.spreading_activation([w.strip().lower() for w in args.split(",") if w.strip()])
                print(f"  Spreading Activation para '{args}': {act}")

        elif action == "/skills":
            sks = self.agent.memory.cortex.skill_library.skills
            print(f"\nSkillLibrary ejecutable de {self.agent.name} ({len(sks)}):")
            for sk in sks.values():
                print(f"  ⚙ {sk.name} [{sk.category}] | Maestría: {int(sk.mastery_level*100)}% | Precio: {sk.market_value_silver:.0f} MP | Estación: {sk.required_station}")
            print(f"Habilidades de oficio ({len(self.agent.sheet.skills)}): {', '.join(self.agent.sheet.skills.keys())}")

        elif action == "/read_book":
            b_parts = [p.strip() for p in args.split("|")]
            if len(b_parts) < 4:
                print("Uso: /read_book <titulo> | <autor> | <categoria> | <texto>")
            else:
                res = self.world_server.ingest_treatise_and_update_offer(
                    npc_name=self.agent.name,
                    book_title=b_parts[0], author=b_parts[1], category=b_parts[2],
                    raw_text=b_parts[3].replace("\\n", "\n"),
                    city_market=self.city_market,
                    tick_override=self.current_tick,
                )
                if res.get("success"):
                    print(f"✔ {res['result']['summary']}")
                    for mp in res.get("market_products_added", []):
                        print(f"  🛒 Nuevo producto en mercado: {mp['name']} ({mp['id']}) a {mp['current_price']:.2f} MP | Stock: {mp['total_stock']:.0f}")
                else:
                    print(f"✖ {res.get('error')}")

        elif action == "/presets":
            print("\nPresets de Cognitive Seeding disponibles:")
            for p in CognitiveSeedingEngine.get_available_presets_info():
                print(f"  • {p['id']:<25} {p['icon']} {p['title']} — {p['subtitle']}")

        elif action == "/seed":
            if not args:
                print("Uso: /seed <preset_id>  (usa /presets para ver IDs)")
            else:
                try:
                    res = self.world_server.inject_npc_cognitive_memory(self.agent.name, preset_id=args)
                    print(f"{res['status_message']} | PAD: {res['new_pad']} | Autonomía: {res['autonomy_unlocked']}")
                except Exception as ex:
                    print(f"Error: {ex}")

        elif action == "/seed_custom":
            if not args:
                print("Uso: /seed_custom <vivencia biográfica libre>")
            else:
                res = self.world_server.inject_npc_cognitive_memory(
                    self.agent.name, custom_data={"narrative_biography": args}
                )
                print(res["status_message"])

        elif action == "/diffuse":
            loc_id = args if args else self.player_location
            evs = self.world_server.diffuse_social_knowledge(location_id=loc_id)
            print(f"Difusión social en '{loc_id}': {len(evs)} eventos.")
            for e in evs:
                print(f"  • [{e['knowledge_type']}] {e['summary']}")

        elif action == "/sleep":
            res = self.agent.sleep_cycle(current_tick=self.current_tick)
            print(f"✔ Sueño sináptico de {self.agent.name}: {res}")

        elif action == "/perceive":
            text, val, imp, prov = parse_perceive_args(args)
            res = self.agent.perceive(text, valence=val, importance=imp, provenance=prov, tick=self.current_tick)
            print(f"-> Reacción S1: {res['reaction']['action']} | Emoción: {res['active_emotion']}")
            if res.get("system2_result"):
                print(f"-> Sistema 2 activado: {res['system2_result']['reflection']}")

        elif action == "/perceive_spatial":
            sp = [p.strip() for p in args.split("|")]
            if len(sp) < 4:
                print("Uso: /perceive_spatial <texto> | <distancia_m> | <angulo_deg> | <ruido_db>")
            else:
                res = self.agent.perceive_spatial(sp[0], float(sp[1]), float(sp[2]), float(sp[3]))
                print(res.get("outcome") or res.get("sensory_details"))

        elif action == "/psyche":
            print(f"\n=== Psique de {self.agent.name} ===")
            print(self.agent.sheet.psyche.format_summary())

        elif action == "/kinesics":
            k = self.agent.get_kinesics()
            print(f"\nKinésica FACS de {self.agent.name}: postura={k.posture} | mirada={k.gaze_target} | proxémica={k.proxemic_comfort_distance_m}m")
            print(f"  {k.somatic_description}")

        elif action == "/plan":
            plan = self.agent.sheet.planner.active_plan
            if not plan:
                plan = self.agent.sheet.planner.generate_plan_from_existential_dream(
                    self.agent.sheet.psyche.existential_longing, self.agent.role, self.agent.autonomy_unlocked
                )
            print(f"\nPlan HTN de {self.agent.name}: {plan.goal_title}")
            for ms in plan.milestones:
                print(f"  [{'✓' if ms.completed else ' '}] {ms.title}")
                for act in ms.actions:
                    print(f"      - ({act.action_type}) {act.description}")

        elif action == "/fail_task":
            reason = args or "Obstáculo imprevisto en el taller"
            res = self.agent.handle_task_failure(reason)
            print(f"✔ Auto-currículo adaptado: {res['corrective_subtask']}")

        elif action in ("/inventory", "/items"):
            print(f"Inventario de {self.agent.name}: {self.agent.sheet.inventory.list_summary()}")

        elif action == "/actions":
            for a in self.agent.get_pruned_actions():
                print(f"  • [{a['category']}] {a['action']} (objetivo: {a['target']})")

        elif action == "/tom":
            target = args or self.player_name
            m = self.agent.sheet.tom.get_or_create_model(target)
            print(f"Modelo ToM de {self.agent.name} sobre {m.target_name}: intención='{m.inferred_role_intent}' | sospecha={m.suspicion_level:.2f}")

        elif action == "/contracts":
            inst = self.agent.sheet.institutions
            print(f"Contratos activos ({len(inst.active_contracts)}):")
            for c in inst.active_contracts:
                print(f"  • [{c.status}] {c.id} con {c.counterparty_name}: {c.description_terms} ({c.compensation_terms}) hasta T-{c.deadline_tick}")
            for entry in inst.moral_ledger.list_summary():
                print(f"  {entry}")

        elif action == "/propose_contract":
            cp = [p.strip() for p in args.split("|")]
            if len(cp) < 3:
                print("Uso: /propose_contract <NPC> | <terminos> | <pago>")
            else:
                c = self.agent.sheet.institutions.create_contract(cp[0], cp[1], cp[2], current_tick=self.current_tick)
                print(f"✔ Contrato creado: {c.id} (vence en tick {c.deadline_tick})")

        elif action == "/attractors":
            for r in self.narrative_fields.evaluate_resonance(self.agent):
                print(f"  • [{r['resonance_score']:.2f}] {r['title']} ({r['location']})")

        elif action == "/rumor":
            rp = [p.strip() for p in args.split("|")]
            if len(rp) < 3:
                print("Uso: /rumor <receptor> | <tema> | <afirmacion>")
            else:
                recv = self.world_server.get_or_create_full_agent(rp[0])
                if not recv:
                    print(f"Receptor '{rp[0]}' no encontrado.")
                else:
                    rum = self.rumor_engine.seed_rumor(self.agent.name, rp[1], rp[2])
                    out = self.rumor_engine.transmit_rumor(rum.id, self.agent, recv)
                    print(f"Rumor transmitido a {recv.name}: aceptado={out['accepted']} | contenido='{out['content']}'")

        elif action == "/lod":
            if args:
                try:
                    t = self.lod_manager.update_agent_distance(self.agent.name, float(args))
                    print(f"CogLOD de {self.agent.name} actualizado a Tier {t} ({self.lod_manager.get_tier_config(self.agent.name).name})")
                except ValueError:
                    print("Uso: /lod <distancia_metros>")
            else:
                cfg = self.lod_manager.get_tier_config(self.agent.name)
                print(f"CogLOD actual de {self.agent.name}: Tier {cfg.tier} ({cfg.name})")

        elif action == "/market":
            print(self.city_market.dump_market_report())

        elif action == "/buy":
            bp = args.split()
            if len(bp) < 2:
                print("Uso: /buy <recurso> <cantidad>")
            else:
                res = self.city_market.execute_transaction(
                    self.agent.name, bp[0], float(bp[1]), self.agent.sheet.inventory.silver_coins
                )
                if res.get("success"):
                    self.agent.sheet.inventory.silver_coins = round(self.agent.sheet.inventory.silver_coins - res["total_cost"], 2)
                print(res)

        elif action == "/npc_economy":
            for ag in list(self.world_server.active_agents.values()):
                acts = EmergentEconomyEngine.execute_npc_market_decision(ag, self.city_market)
                if acts:
                    print(f"  • {ag.name}: {acts}")

        elif action == "/bounties":
            bs = self.multiplayer_engine.generate_emergent_bounties_and_contracts(self.world_server.active_agents, self.city_market)
            for b in bs:
                print(f"  • [{b['issuer_npc']}] {b['title']} -> {b['bounty_payout']}")
            if not bs:
                print("Sin encargos urgentes en el mercado actual.")

        elif action == "/plots":
            for p in list(self.world_server.buildable_plots.values())[:15]:
                st = f"CONSTRUIDO: {p.building_name}" if p.is_constructed else f"Madera {p.current_wood}/{p.required_wood}, Piedra {p.current_stone}/{p.required_stone}"
                print(f"  • {p.id:<20} | {p.name} ({p.region}) -> {st}")

        elif action == "/build":
            bp = args.split(maxsplit=3)
            if len(bp) < 3:
                print("Uso: /build <plot_id> <madera> <piedra> [nombre_edificio]")
            else:
                bname = bp[3] if len(bp) > 3 else "Taller Comunal"
                res = self.world_server.contribute_to_buildable_plot(bp[0], self.player_name, int(bp[1]), int(bp[2]), bname)
                print(res)

        elif action == "/llm":
            st = self.world_server.llm_client.fetch_available_models(force_refresh=True)
            rt = self.world_server.llm_client.get_router_status()
            print(
                f"LLM Local: online={st['server_online']} | endpoint={st['endpoint_url']}\n"
                f"  Enrutador Dual: modo={rt['routing_mode']} | dual_activo={rt['dual_active']} | "
                f"Primario={rt['primary_model']} | Rápido={rt['fast_model'] or 'N/A'}\n"
                f"  Estadísticas de enrutado: {rt['routing_stats']}"
            )
            for m in st["models"]:
                mark = "★" if m["id"] == rt["primary_model"] else ("⚡" if m["id"] == rt["fast_model"] else " ")
                print(f"  {mark} {m['id']} ({m['size']})")

        elif action == "/llm_model":
            if not args:
                print("Uso: /llm_model <model_id>")
            else:
                print(self.world_server.llm_client.select_model(args))

        elif action == "/llm_router":
            rp = args.split()
            if not rp:
                print(self.world_server.llm_client.get_router_status())
            else:
                mode = rp[0] if rp[0] in ("auto_dual", "dual_forced", "single") else None
                prim = rp[1] if len(rp) >= 2 else None
                fast = rp[2] if len(rp) >= 3 else None
                print(self.world_server.llm_client.configure_router(primary_model=prim, fast_model=fast, routing_mode=mode))

        elif action == "/llm_bench_dual":
            print(self.world_server.llm_client.run_dual_model_benchmark())

        elif action == "/save":
            res = self.world_server.save_state(db_path=args or None, city_market=self.city_market)
            print(f"✔ Estado guardado en {res['db_path']} (Tick {res['tick']} | {res['agents_saved']} agentes | {res['memories_saved']} memorias | {res['facts_saved']} hechos).")

        elif action == "/load":
            res = self.world_server.load_state(db_path=args or None, city_market=self.city_market)
            if res.get("success"):
                self.agent = self.world_server.get_or_create_full_agent(self.agent.name) or next(iter(self.world_server.active_agents.values()))
                print(f"✔ Estado restaurado desde {res['db_path']} (Tick {res['tick']} | {res['agents_loaded']} agentes).")
            else:
                print(f"✖ {res.get('reason')}")

        elif action == "/export":
            res = self.world_server.export_state_json(output_path=args or None, city_market=self.city_market)
            print(f"✔ Volcado JSON exportado a {res['export_path']} ({res['instantiated_agents']} agentes).")

        elif action == "/scenario":
            if args == "1":
                sc1.run_scenario(self.world_server)
            elif args == "2":
                sc2.run_scenario(self.world_server)
            elif args == "3":
                sc3.run_scenario(self.world_server)
            else:
                print("Uso: /scenario <1|2|3>")

        elif action == "/search":
            if not args:
                print("Uso: /search <consulta semántica en español>")
            else:
                res = self.world_server.search_npc_memory(self.agent.name, args, top_k=5)
                print(f"\nBúsqueda híbrida 5-canales RRF en {self.agent.name} (backend: {res.get('embedding_backend')}):")
                for r in res.get("results", []):
                    ch = r["channels"]
                    print(
                        f"  • [RRF={r['rrf_score']:.4f} | vec={ch['vector_cosine']:.2f} bm25={ch['bm25']:.2f} "
                        f"graph={ch['entity_graph']:.2f}] [{r['modality']}] {r['content']}"
                    )

        elif action == "/autonomy":
            tel = self.world_server.simulation.get_autonomy_telemetry()
            tiers = tel["cog_lod_tiers"]
            print(f"\nTelemetría de Autonomía GOAP + CogLOD (Foco: {tel['player_focus_location']}):")
            print(
                f"  Tiers ({tel['total_npcs']} NPCs): Tier1={tiers['tier_1_active_focus']} | "
                f"Tier2={tiers['tier_2_adjacent_biomes']} | Tier3={tiers['tier_3_statistical_background']}"
            )
            print(f"  Distribución de metas: {tel['goal_distribution']}")

        elif action == "/benchmark":
            rep = ScientificBenchmarkSuite.run_full_scientific_suite()
            print(f"\n=== {rep['suite']} ({rep['benchmarks_passed']}/{rep['benchmarks_total']} PASS) ===")
            for key, res in rep["results"].items():
                print(f"  • {res['test']}: [{res['status']}] -> { {k: v for k, v in res.items() if k not in ('details', 'per_query', 'sally_anne_detail')} }")

        elif action == "/ablation":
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

        elif action == "/reputation":
            target = args if args else self.agent.name
            st = self.world_server.get_reputation_status(target, player_name=self.player_name, city_market=self.city_market)
            if "error" in st:
                print(st["error"])
            else:
                pol = st["policy"]
                print(
                    f"\nReputación de {self.player_name} ante {st['npc']} ({st['role']}): "
                    f"Tier={pol['tier']} | Trust={pol['trust_score']:+.2f} | Sospecha ToM={pol['suspicion_level']:.2f} | "
                    f"Multiplicador precio={pol['price_multiplier']:.2f}x | Comercio={'PERMITIDO' if pol['allow_trade'] else 'BLOQUEADO'}"
                )
                print(f"  Evidencia: {pol['evidence_summary']}")
                if st["artisan_market_products"]:
                    print("  Oferta artesanal en mercado:", [f"{p['name']} ({p['id']} @ {p['current_price']} MP)" for p in st["artisan_market_products"]])

        elif action == "/deed":
            dp = args.split(maxsplit=1)
            if len(dp) < 2:
                print("Uso: /deed <help|scam|fair_trade> <descripción>")
            else:
                res = self.world_server.record_reputation_deed(
                    npc_name=self.agent.name,
                    player_name=self.player_name,
                    deed_type=dp[0],
                    description=dp[1],
                )
                pol = res.get("policy", {})
                print(f"✔ {res.get('npc_reaction')}")
                print(f"  Política actualizada: {pol.get('tier')} | Trust={pol.get('trust_score', 0):+.2f} | Multiplicador={pol.get('price_multiplier', 1):.2f}x")

        elif action == "/diary":
            target = args if args else self.agent.name
            d = self.world_server.get_npc_daily_diary(target)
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

        elif action == "/lessons":
            target = args if args else self.agent.name
            d = self.world_server.get_npc_daily_diary(target)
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

        elif action == "/trade":
            tp = args.split()
            if not tp:
                print("Uso: /trade <commodity_id> [cantidad]")
            else:
                cid = tp[0]
                qty = float(tp[1]) if len(tp) > 1 else 1.0
                res = self.world_server.execute_player_trade(
                    npc_name=self.agent.name,
                    player_name=self.player_name,
                    commodity_id=cid,
                    quantity=qty,
                    city_market=self.city_market,
                )
                if res.get("blocked_by_distrust"):
                    print(f"⛔ BLOQUEADO ({res['policy']['tier']}): {res['npc_speech']}")
                elif res.get("success"):
                    print(f"✔ {res['npc_speech']} (Stock restante: {res['transaction']['remaining_stock']} | Tasa: {res.get('tax_paid', 0):.2f} MP)")
                else:
                    print(f"✖ {res.get('reason') or res.get('error')}")

        elif action in ("/politics", "/laws", "/treasury"):
            st = self.world_server.get_political_status(city_market=self.city_market)
            g = st["governance"]
            print(f"\n=== Gobernanza, Facciones y Tesorería de Aethelgard (Tick {st['tick']} | {st['time_str']}) ===")
            print(
                f"  Tesorería Comunal: {g['treasury_silver']:.2f} MP | Impuesto Ventas: {int(g['sales_tax_rate']*100)}% | "
                f"Arancel Caravanas: {int(g['caravan_tariff_rate']*100)}% | Tope Precios: {g['price_cap_multiplier']}x | "
                f"Subsidio Harina: {'ACTIVO' if g['flour_subsidy_active'] else 'inactivo'}"
            )
            print("  Facciones (205 habitantes):", ", ".join(f"{f['icon']} {f['id']}={f['members_count']}" for f in g["factions"]))
            if st["climate_disrupted_biomes"]:
                print(f"  ⚠️ Biomas con rutas cortadas por temporal: {', '.join(st['climate_disrupted_biomes'])}")
            if g["boycotted_entities"]:
                print("  ⛔ Embargos Gremiales:", [b["entity"] for b in g["boycotted_entities"]])
            print(f"  Comercios NPC↔NPC: {st['bilateral_trades_count']} | Préstamos activos: {st['active_loans_count']} | Obras NPC: {st['communal_builds_count']}")
            if g["recent_motions"]:
                print("  Leyes y Asambleas recientes:")
                for m in g["recent_motions"][-5:]:
                    print(f"    • [{m['status'].upper()} {m['yes_count']}-{m['no_count']}] {m['title']} (por {m['proposer_name']}): {m['enacted_summary']}")

        elif action == "/loans":
            st = self.world_server.get_political_status(city_market=self.city_market)
            print(f"\n=== Préstamos Formales en Aethelgard ({len(st['loans'])}) ===")
            if not st["loans"]:
                print("  (No hay préstamos registrados todavía.)")
            for ln in st["loans"][-10:]:
                print(f"  • [{ln['status'].upper()}] {ln['borrower']} <- {ln['lender']}: {ln['principal']:.1f} MP (devolver {ln['repayment_due']:.1f} MP | vence T-{ln['due_tick']})")

        elif action == "/assembly":
            ap = args.split()
            prop = ap[0] if len(ap) >= 1 else self.agent.name
            mtype = ap[1].upper() if len(ap) >= 2 else None
            target_e = ap[2] if len(ap) >= 3 else None
            res = self.world_server.trigger_civic_assembly(
                proposer_name=prop, forced_type=mtype, target_entity=target_e, city_market=self.city_market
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

        elif action == "/agency":
            ap = args.split()
            if not ap:
                print("Uso: /agency <TRADE_WITH_NPC|PROPOSE_CONTRACT|REQUEST_LOAN|CONTRIBUTE_COMMUNAL_BUILD|PROPOSE_LAW> [arg1] [arg2]")
            else:
                tool = ap[0].upper()
                params = {}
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
                res = self.world_server.execute_npc_agency_tool(self.agent.name, tool, params, city_market=self.city_market)
                print(f"{'✔' if res.get('success') else '✖'} Agencia [{tool}] de {self.agent.name}: {res}")

        elif action == "/family":
            target = args if args else self.agent.name
            res = self.world_server.get_npc_family_tree(target)
            if "error" in res:
                print(res["error"])
            else:
                t = res["family_tree"]
                print(f"\n=== Árbol Genealógico de {t['npc']} ({t['family_name']} | {t['age']}a | {t['life_stage']} | {t['marital_status']}) ===")
                print(f"  Cónyuge: {t['spouse'] or 'Ninguno'} | Ex-cónyuges: {t['ex_spouses']}")
                print(f"  Padres: {t['parents']} | Hijos: {t['children']} | Hermanos: {t['siblings']}")
                print(f"  Abuelos: {t['grandparents']} | Nietos: {t['grandchildren']}")
                print(f"  Tíos: {t['uncles_aunts']} | Sobrinos: {t['nephews_nieces']} | Primos: {t['cousins']} | Políticos: {t['in_laws']}")

        elif action == "/bonds":
            target = args if args else self.agent.name
            res = self.world_server.get_npc_family_tree(target)
            if "error" in res:
                print(res["error"])
            else:
                print(f"\n=== Red de Vínculos Sociales de {res['family_tree']['npc']} ===")
                for b in res["social_bonds"][:10]:
                    print(f"  • {b['other']:<14} [{b['stage']:<12}] af={b['affinity']:+.2f} trust={b['trust']:.2f} rom={b['romantic']:.2f} resp={b['respect']:.2f}")

        elif action == "/marry":
            mp = args.split()
            if len(mp) < 2:
                print("Uso: /marry <NombreA> <NombreB>")
            else:
                res = self.world_server.trigger_marriage(mp[0], mp[1])
                print(f"{'💍' if res.get('success') else '✖'} {res}")

        elif action == "/conceive":
            cp = args.split()
            if len(cp) < 2:
                print("Uso: /conceive <Madre> <Padre>")
            else:
                res = self.world_server.trigger_conception(cp[0], cp[1])
                print(f"{'👶' if res.get('success') else '✖'} {res}")

        elif action == "/affair":
            ap = args.split()
            if len(ap) < 2:
                print("Uso: /affair <NombreA> <NombreB>")
            else:
                res = self.world_server.trigger_extramarital_affair(ap[0], ap[1])
                print(f"{'🤫' if res.get('success') else '✖'} {res}")

        elif action == "/secrets":
            ov = self.world_server.get_social_overview()
            sd = ov["secrets_drama"]
            print(f"\n=== Secretos y Dramas de Aethelgard (Ocultos/Rumor: {sd['hidden_secrets_count']} | Expuestos: {sd['exposed_secrets_count']}) ===")
            for s in sd["recent_secrets"]:
                print(f"  • [{s['status'].upper()}] {s['secret_id']}: {s['description']} | Conocedores: {s['knowers']}")

        elif action == "/mentor":
            mp = args.split()
            if len(mp) < 2:
                print("Uso: /mentor <Mentor> <Aprendiz>")
            else:
                res = self.world_server.trigger_mentorship(mp[0], mp[1])
                print(f"{'🎓' if res.get('success') else '✖'} {res}")

        elif action == "/demography":
            dp = args.split()
            mode = dp[0].lower() if len(dp) >= 1 and dp[0].lower() in ("lab", "realistic") else None
            mort = None
            if any(x.lower() == "mortality_on" for x in dp):
                mort = True
            elif any(x.lower() == "mortality_off" for x in dp):
                mort = False
            res = self.world_server.configure_demography(mode=mode, mortality_enabled=mort)
            print(f"⚙ Configuración demográfica: {res['config']}")

        elif action in ("/health", "/justice"):
            hj = self.world_server.get_health_justice_status()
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

        elif action == "/treat":
            tp = args.split()
            h_name = tp[0] if len(tp) >= 1 else "Elena"
            p_name = tp[1] if len(tp) >= 2 else self.agent.name
            res = self.world_server.trigger_healer_treatment(h_name, p_name)
            print(f"{'🌿' if res.get('success') else '✖'} {res}")

        elif action == "/crime":
            cp = args.split(maxsplit=2)
            off = cp[0] if len(cp) >= 1 else "Malcor"
            ct = cp[1] if len(cp) >= 2 else "hurto_desesperado"
            desc = cp[2] if len(cp) >= 3 else "Denuncia vecinal registrada desde CLI."
            res = self.world_server.report_crime_incident(off, self.agent.name, ct, self.player_location, desc)
            print(f"🚨 {res}")

        elif action == "/compare_baseline":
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

        else:
            print(f"Comando desconocido: '{action}'. Usa /help para ver todos los comandos v40.")

        return True

    def run_repl(self):
        self.print_banner()
        print(f"NPC Activo: {self.agent.name} ({self.agent.role}) | Sala jugador: {self.player_location}\n")
        while True:
            try:
                prompt = f"[Tick {self.current_tick} ({self.world_server.chronos.formatted_time}) | {self.agent.name}]> "
                cmd = input(prompt)
            except (EOFError, KeyboardInterrupt):
                print("\nCerrando sesión de Aethelgard Cognitive Lab.")
                break
            if not self.execute_command(cmd):
                break


def main():
    cli = AethelgardCLI(enable_local_llm=("--no-llm" not in sys.argv))
    if "--cmd" in sys.argv:
        idx = sys.argv.index("--cmd")
        if idx + 1 < len(sys.argv):
            cli.execute_command(sys.argv[idx + 1])
            return
    cli.run_repl()


if __name__ == "__main__":
    main()
