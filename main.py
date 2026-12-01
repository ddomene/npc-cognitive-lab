import sys, os
if sys.platform == 'win32':
    try:
        os.system('chcp 65001 >nul 2>&1')
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        if hasattr(sys.stderr, 'reconfigure'):
            sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
#!/usr/bin/env python3
"""
Punto de Entrada Interactivo (REPL CLI) para el Laboratorio Cognitivo de NPCs (v7 - Emergent Living World).
Integra:
- Planificación Jerárquica (HTN) y Auto-Currículo (tipo Voyager).
- Inventario Físico y Afordancias de Objetos Tangibles.
- Percepción Espacial y Acústica (Línea de Visión vs. Atenuación Sonora).
- Teoría de la Mente Recursiva (ToM) de 2º y 3º orden con detección de engaño.
- Instituciones Sociales, Contratos Bilaterales y Deudas Morales (Project Sid).
- Motor de Diálogo Pragmático Expresivo (Anti-Lore Dumping).
- Consolidación Nocturna de Memoria (Ciclo de Sueño y Poda Sináptica).
- Kinésica y Microexpresiones Faciales FACS (Ekman).
- Cognitive Level of Detail (CogLOD: Tiers 1, 2 y 3).
- Atractores Narrativos y Campos de Potencial.
- Epidemiología Epistémica de Rumores.
- Suite de Benchmarking Científico Automatizado.
- NUEVO: Mercado Abierto de Recursos Escasos (Resource Market).
- NUEVO: Motor de Economía Emergente y Competencia Inter-NPC (Emergent Economy).
- NUEVO: Influencia Multijugador en Tiempo Real, Acaparamiento y Encargos Dinámicos (Multiplayer Influence).
"""
import sys
import re
from typing import Dict
from core.agent import DualSystemNPC
from core.archetypes import load_default_population
from core.character_sheet import ProceduralSkill
from core.cog_lod import CognitiveLODManager
from core.narrative_attractors import NarrativeFieldManager
from core.epidemic_rumors import RumorEpidemicEngine
from core.resource_market import CityResourceMarket
from core.emergent_economy import EmergentEconomyEngine
from core.multiplayer_influence import MultiplayerInfluenceEngine
from experiments.benchmarks import ScientificBenchmarkSuite
from core.world_server import WorldServer
from core.memory_profiler import MemoryProfiler, PopulationMemoryAudit, MemoryEvolutionTracker
from core.brain_inspector import BrainInspector
import scenarios.bank_routine as sc1
import scenarios.social_influence as sc2
import scenarios.awakening_trigger as sc3

def print_banner():
    print("=" * 85)
    print("    NPC COGNITIVE LAB (v7) - EMERGENT LIVING WORLD SIMULATOR")
    print("    [Economía de Recursos Escasos, Competencia Inter-NPC e Impacto Multijugador]")
    print("=" * 85)
    print("Comandos del Ecosistema Vivo & Mercado:")
    print("  /market                    -> Estado de recursos escasos, stock físico y precios")
    print("  /buy <recurso> <cantidad>  -> El NPC activo compra recursos en el mercado abierto")
    print("  /npc_economy               -> Ejecuta un ciclo de competencia económica autónoma entre NPCs")
    print("  /player_hoard <id> <item> <qty> [funds] -> Simula acaparamiento masivo por jugador humano")
    print("  /bounties                  -> Encargos y contratos emergentes generados por las necesidades de los NPCs")
    print("  /player_rep [id]           -> Reputación gremial, crímenes conocidos y trato social del jugador")
    print("-" * 85)
    print("Control y Telemetría de Memoria en Tiempo Real (v10):")
    print("  /memprof [Nombre]          -> Radiografía profunda: bytes, tokens (Token Budget), capas y saturación")
    print("  /memaudit                  -> Auditoría comparativa de huella de memoria de toda la población de NPCs")
    print("  /evolution [Nombre]        -> Historial cronológico de aprendizaje, conceptos y evolución PAD")
    print("-" * 85)
    print("Comandos Cognitivos y Sociales:")
    print("  /agents                    -> Lista todos los NPCs en Free City")
    print("  /switch <Nombre>           -> Cambia el NPC activo (Guy, Bruno, Marta, Julian)")
    print("  /profile (o /sheet)        -> Hoja de personaje completa")
    print("  /psyche                    -> Psique profunda: Sueños, anhelos, miedos y fobias")
    print("  /brain                     -> Estado mental, vector PAD (Mehrabian) y homeostasis")
    print("  /kinesics                  -> Microexpresiones faciales FACS (Ekman) y proxémica")
    print("  /attractors                -> Evalúa resonancia con Atractores Narrativos del mundo")
    print("  /rumor <receptor> | <tema> | <afirmación> -> Propaga un rumor con mutación estocástica")
    print("  /lod [distancia_m]         -> Consulta o asigna Nivel de Detalle Cognitivo (Tier 1..3)")
    print("  /benchmark                 -> Ejecuta la suite de validación científica automatizada")
    print("  /world                     -> Mapa topológico de regiones y ubicaciones de Aethelgard")
    print("  /goto <id_lugar>           -> Viaja a una ubicación (con control de acceso público/privado)")
    print("  /where                     -> Muestra la ubicación actual y los NPCs presentes")
    print("  /say <mensaje>             -> Chat General de Sala (acústica compartida con todos los presentes)")
    print("  /whisper <NPC> <mensaje>   -> Chat Directo / Susurro a un NPC con atención ToM exclusiva")
    print("  /plots                     -> Listado de parcelas edificables y requisitos de obra")
    print("  /build <plot_id> <m> <p> [n]-> Aporta madera y piedra para erigir una nueva construcción")
    print("  /talk_to <OtroNPC> <Tema>  -> Diálogo pragmático expresivo con ToM y detección de engaño")
    print("  /plan                      -> Muestra el plan jerárquico activo (HTN) y sub-metas")
    print("  /fail_task <razon>         -> Simula fallo en la acción actual para activar auto-currículo")
    print("  /inventory (o /items)      -> Inventario tangible, objetos equipados y FreeBucks")
    print("  /use <item_id> <afordancia>-> Ejecuta una afordancia física (ponerse, beber, blandir)")
    print("  /actions                   -> Poda dinámica de acciones viables (GARP style)")
    print("  /tom [NombreNPC]           -> Modelo mental de Teoría de la Mente sobre otro agente")
    print("  /contracts                 -> Contratos activos, deudas morales y favores")
    print("  /propose_contract <NPC> | <terminos> | <pago> -> Propone un contrato social")
    print("  /sleep                     -> Ciclo de sueño profundo y consolidación de memoria")
    print("  /perceive <texto> [val] [imp] [direct|social] -> Percepción inmediata")
    print("  /perceive_spatial <texto> | <distancia_m> | <angulo_deg> | <ruido_db>")
    print("                             -> Percepción sensorial física (FoV y atenuación acústica)")
    print("  /read_book <titulo> | <autor> | <tema> | <ideas>")
    print("  /learn_skill <nombre> | <pasos> | <requisitos>")
    print("  /coremem [bloque]          -> Bloques de Memoria Central en Contexto (Letta/MemGPT)")
    print("  /facts [as_of_tick]        -> Almacén Bi-Temporal de hechos vigentes e históricos (Graphiti/Zep)")
    print("  /entities [query]          -> Grafo Relacional de Entidades & Activación Propagada")
    print("  /knowledge [query]         -> Consulta el Grafo Epistémico")
    print("  /social                    -> Red relacional y confianza epistémica")
    print("  /tick [N]                  -> Avanza la simulación N ciclos (clima, rutinas y charlas)")
    print("  /weather (o /clima, /time) -> Consulta el reloj circadiano, estación y clima actual")
    print("  /scenario <1|2|3>          -> Escenarios guiados")
    print("  /help                      -> Muestra esta ayuda")
    print("  /exit                      -> Salir del simulador")
    print("-" * 85)

def parse_perceive_args(raw_args):
    val = None
    imp = None
    prov = "direct_experience"
    num_matches = re.findall(r'([+-]?\d+(?:\.\d+)?)', raw_args)
    if num_matches:
        if len(num_matches) >= 1:
            try:
                candidate = float(num_matches[0])
                if -1.0 <= candidate <= 1.0:
                    val = candidate
            except ValueError:
                pass
        if len(num_matches) >= 2:
            try:
                candidate = float(num_matches[1])
                if 0.0 <= candidate <= 1.0:
                    imp = candidate
            except ValueError:
                pass

    if re.search(r'\bsocial\b', raw_args, re.IGNORECASE):
        prov = "social_transmission"
    elif re.search(r'\bdirect\b', raw_args, re.IGNORECASE):
        prov = "direct_experience"

    clean_text = raw_args
    clean_text = re.sub(r'\b(social|direct)\b', '', clean_text, flags=re.IGNORECASE)
    clean_text = re.sub(r'([+-]?\d+(?:\.\d+)?)', '', clean_text)
    clean_text = clean_text.strip(" \"'\t\n\r")
    if not clean_text:
        clean_text = "Estímulo ambiental neutro"

    return clean_text, val, imp, prov

def main():
    population_sheets = load_default_population()
    active_agents: Dict[str, DualSystemNPC] = {}
    for name, sheet in population_sheets.items():
        active_agents[name] = DualSystemNPC(character_sheet=sheet)

    active_name = "Guy"
    agent = active_agents[active_name]
    current_tick = 0

    lod_manager = CognitiveLODManager()
    narrative_fields = NarrativeFieldManager()
    rumor_engine = RumorEpidemicEngine()
    world_server = WorldServer()
    player_location = "plaza_valle" 
    city_market = CityResourceMarket()
    multiplayer_engine = MultiplayerInfluenceEngine()

    lod_manager.set_agent_distance("Guy", 5.0)
    lod_manager.set_agent_distance("Bruno", 20.0)
    lod_manager.set_agent_distance("Marta", 45.0)
    lod_manager.set_agent_distance("Julian", 120.0)

    # Registrar snapshot inicial de memoria en tick 0 para todos los agentes activos
    for ag_name, ag_inst in active_agents.items():
        MemoryProfiler.profile_agent(ag_inst, current_tick=0)

    print_banner()
    print(f"NPC Activo Inicial: {agent.name} | Rol: {agent.role}")
    print(f"Temperamento: {agent.sheet.identity.cognitive_style}\n")

    while True:
        try:
            cmd = input(f"[Tick {current_tick} | {agent.name} ({agent.role})]> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nCerrando sesión del laboratorio cognitivo. ¡Éxito en tus investigaciones!")
            break

        if not cmd:
            continue

        parts = cmd.split(maxsplit=1)
        action = parts[0].lower()
        args = parts[1].strip() if len(parts) > 1 else ""

        if action in ("/exit", "exit", "quit"):
            print("Cerrando sesión del laboratorio cognitivo. ¡Éxito en tus investigaciones!")
            break

        elif action in ("/help", "help"):
            print_banner()

        elif action == "/market":
            print(city_market.dump_market_report())

        elif action == "/buy":
            if not args:
                print("Uso: /buy <recurso> <cantidad> (ej: /buy harina 3)")
                continue
            b_parts = args.split()
            comm_id = b_parts[0].lower()
            qty = float(b_parts[1]) if len(b_parts) > 1 else 1.0
            funds = agent.sheet.inventory.free_bucks
            tx = city_market.execute_transaction(buyer_name=agent.name, comm_id=comm_id, quantity=qty, buyer_funds=funds)
            if tx["success"]:
                agent.sheet.inventory.free_bucks -= tx["total_cost"]
                comm = city_market.get_commodity(comm_id)
                agent.sheet.inventory.add_item(
                    item_id=f"item_{comm_id}_{current_tick}",
                    name=comm.name,
                    weight_kg=qty * 0.8,
                    display_name=f"{qty:.0f}x {comm.name}",
                    affordances=["examinar", "usar", "ofrecer"]
                )
                agent.perceive(f"He comprado {qty:.0f} de '{comm.name}' por {tx['total_cost']:.2f} FreeBucks.", valence=0.3, importance=0.6)
                print(f"\n[✓ COMPRA EXITOSA]: Adquiriste {qty:.0f}x {comm.name} por {tx['total_cost']:.2f} FB.")
                print(f"  • Saldo restante: {agent.sheet.inventory.free_bucks:.2f} FreeBucks | Stock en mercado: {tx['remaining_stock']:.1f}\n")
            else:
                print(f"\n[✗ ERROR DE COMPRA]: {tx['reason']}\n")

        elif action == "/npc_economy":
            print("=" * 75)
            print("SIMULACIÓN DE COMPETENCIA ECONÓMICA ENTRE NPCS POR RECURSOS ESCASOS")
            print("=" * 75)
            for ag in active_agents.values():
                decisions = EmergentEconomyEngine.execute_npc_market_decision(ag, city_market)
                if decisions:
                    print(f"• {ag.name} ({ag.role}):")
                    for d in decisions:
                        if d["action"] == "purchase_success":
                            print(f"    [COMPRA] Adquirió {d['quantity']:.0f}x {d['commodity']} por {d['cost']:.2f} FB (Saldo: {ag.sheet.inventory.free_bucks:.2f} FB)")
                        elif d["action"] == "crisis_insolvency":
                            print(f"    [CRISIS] ¡Insolvencia! No puede pagar {d['commodity']} ({d['price']:.2f} FB). Solo tiene {d['funds']:.2f} FB.")
                else:
                    print(f"• {ag.name} ({ag.role}): Sin urgencias críticas de compra este ciclo.")
            print("-" * 75)
            print(f"Estado del Mercado tras la ronda de compras:")
            for c in city_market.commodities.values():
                print(f"  - {c.name}: {c.total_stock:.1f} uds restantes a {c.current_price:.2f} FB/ud")
            print("=" * 75)

        elif action == "/player_hoard":
            # /player_hoard <player_id> <item> <qty> [funds]
            if not args or len(args.split()) < 3:
                print("Uso: /player_hoard <id_jugador> <recurso> <cantidad> [fondos]")
                print("Ej: /player_hoard xX_DarkLord_Xx harina 25 500")
                continue
            h_parts = args.split()
            p_id = h_parts[0]
            comm_id = h_parts[1].lower()
            qty = float(h_parts[2])
            funds = float(h_parts[3]) if len(h_parts) > 3 else 1000.0

            res = multiplayer_engine.player_bulk_buy(
                player_id=p_id,
                comm_id=comm_id,
                quantity=qty,
                player_funds=funds,
                market=city_market,
                active_agents=active_agents
            )
            print("=" * 75)
            if res["success"]:
                print(f"DISRUPCIÓN MULTIJUGADOR: Jugador '{p_id}' ejecutó compra masiva")
                print(f"  • Recurso Acaparado: {res['commodity']} ({res['quantity_bought']:.0f} unidades)")
                print(f"  • Gasto Total: {res['total_spent']:.2f} FreeBucks")
                print(f"  • Nuevo Precio Inflado: {res['new_market_price']:.2f} FB/ud (Stock Restante: {res['stock_left']:.1f})")
                print(f"  • Calificado como Acaparamiento Predatorio: {'SÍ (Alerta comunitaria)' if res['is_hoarding'] else 'NO'}")
                print(f"  • Reputación Gremial del Jugador: {res['player_reputation']:.2f} (0=Enemigo público, 1=Héroe)")
                print(f"  • NPCs que han registrado hostilidad y pánico en memoria: {', '.join(res['affected_npcs'])}")
            else:
                print(f"Error en maniobra: {res['reason']}")
            print("=" * 75)

        elif action == "/bounties":
            bounties = multiplayer_engine.generate_emergent_bounties_and_contracts(active_agents, city_market)
            print("=" * 75)
            print("TABLÓN ORGÁNICO DE ENCARGOS Y CONTRATOS (SIN QUESTS PREFABRICADAS)")
            print("Los encargos nacen de las necesidades físicas reales de los NPCs:")
            print("=" * 75)
            if not bounties:
                print("  (Los NPCs tienen cubiertas sus necesidades inmediatas este ciclo).")
            else:
                for i, b in enumerate(bounties, 1):
                    print(f"[{i}] {b['title'].upper()}")
                    print(f"    Emisor: {b['issuer_npc']} ({b['role']})")
                    print(f"    Requisito: {b['quantity']:.0f}x {b['required_item']}")
                    print(f"    Recompensa: {b['bounty_payout']}")
                    print(f"    Motivación Real del NPC: \"{b['motivation']}\"")
                    print()
            print("Cualquier jugador en la red puede cumplir estos encargos y ganarse la lealtad del NPC.")
            print("=" * 75)

        elif action == "/player_rep":
            p_id = args if args else "xX_DarkLord_Xx"
            p = multiplayer_engine.get_or_create_player(p_id)
            print("=" * 65)
            print(f"EXPEDIENTE SOCIAL Y GREMIAL DEL JUGADOR: '{p.player_id}'")
            print("=" * 65)
            print(f"  • Índice de Reputación Comunitaria: {p.reputation_score:.2f} / 1.00")
            status = "HÉROE LOCAL" if p.reputation_score > 0.8 else ("CIUDADANO CONFIABLE" if p.reputation_score > 0.5 else ("SOSPECHOSO" if p.reputation_score > 0.3 else "ENEMIGO PÚBLICO / BOICOT TOTAL"))
            print(f"  • Estatus Social en Free City: [{status}]")
            print(f"  • Total Gastado en la Ciudad: {p.total_spent_freebucks:.2f} FreeBucks")
            print("  • Crímenes o Agravios Registrados:")
            if not p.known_crimes:
                print("      (Sin registros de conducta predatoria)")
            else:
                for c in p.known_crimes:
                    print(f"      ⚠ {c}")
            print("=" * 65)

        elif action == "/agents":
            print("-" * 65)
            print("POBLACIÓN DE NPCS EN FREE CITY:")
            for n, a in active_agents.items():
                mark = "[ACTIVO]" if n == active_name else ""
                t = lod_manager.get_tier(n)
                d = lod_manager.agent_distances.get(n, 10.0)
                print(f"  • {n:8} | Rol: {a.role:35} | CogLOD: Tier {t} ({d:3.0f}m) {mark}")
            print("\nUsa /switch <Nombre> para interactuar con cualquiera de ellos.")
            print("-" * 65)

        elif action == "/switch":
            if not args:
                print(f"Indica el nombre del NPC. Opciones: {list(active_agents.keys())}")
                continue
            target_name = args.capitalize()
            if target_name in active_agents:
                active_name = target_name
                agent = active_agents[active_name]
                print(f"\n[+] Cambiaste al NPC: {agent.name} (Rol: {agent.role})")
                print(f"    Estilo Cognitivo: {agent.sheet.identity.cognitive_style}\n")
            else:
                print(f"NPC '{target_name}' no encontrado. Opciones: {list(active_agents.keys())}")

        elif action in ("/profile", "/sheet"):
            sheet = agent.sheet
            print("=" * 70)
            print(f"HOJA DE PERSONAJE COGNITIVA: {agent.name.upper()}")
            print("=" * 70)
            print("• IDENTIDAD FIJA:")
            print(f"    Edad: {sheet.identity.age} años | Sexo: {sheet.identity.gender}")
            print(f"    Temperamento: {sheet.identity.cognitive_style}")
            print(f"    Valores Nucleares: {', '.join(sheet.identity.core_values)}")
            print("• ROL Y TRAYECTORIA:")
            print(f"    Rol Actual: {sheet.current_role}")
            if not sheet.role_history:
                print("    Historial: Ha mantenido su rol original desde su creación.")
            else:
                print("    Historial de Transiciones:")
                for rh in sheet.role_history:
                    print(f"      - De '{rh.previous_role}' a '{rh.new_role}' (Motivo: {rh.reason})")
            print(f"• REPERTORIO DE HABILIDADES PROCEDIMENTALES (Tipo Voyager): {len(sheet.skills)}")
            for sk in sheet.skills.values():
                print(f"    - {sk.name.upper()}: {sk.description}")
            print("• GRAFO EPISTÉMICO:")
            print(f"    Libros Leídos: {len(sheet.knowledge.books_read)}")
            for bk in sheet.knowledge.books_read:
                print(f"      * '{bk['title']}' por {bk['author']} (Tema: {bk['topic']})")
            print(f"    Total Nodos de Conocimiento: {len(sheet.knowledge.nodes)}")
            print("• RED RELACIONAL:")
            for d in sheet.social_dossiers.values():
                print(f"    * {d.target_name}: {d.relationship} | Sentimiento: {d.sentiment} | Confianza Epistémica: {d.epistemic_trust:.2f}")
            print("=" * 70)

        elif action == "/psyche":
            p = agent.sheet.psyche
            print("=" * 68)
            print(f"PERFIL PSICO-EXISTENCIAL DE {agent.name.upper()}")
            print("=" * 68)
            print("• SUEÑOS Y ANHELOS VITALES:")
            for d in p.dreams_and_hopes:
                print(f"    ✦ {d}")
            print(f"\n• ANHELO EXISTENCIAL CENTRAL:\n    \"{p.existential_longing}\"")
            print("\n• MIEDOS RACIONALES:")
            for rf in p.rational_fears:
                print(f"    ▲ {rf}")
            print("\n• FOBIAS IRRACIONALES (Pánico Reflejo):")
            for ph in p.irrational_phobias:
                print(f"    ⚠ {ph.name} (Disparadores: {', '.join(ph.keywords)} | Intensidad: {ph.intensity:.2f})")
            print(f"\n• PASIONES: {', '.join(p.passions)}")
            print(f"• AVERSIONES: {', '.join(p.aversiones)}")
            print("=" * 68)

        elif action == "/brain":
            target_name = args.capitalize().strip() if args else agent.name
            brain = world_server.get_npc_full_brain(target_name, active_agents, current_tick=current_tick)
            if not brain:
                print(f"NPC '{target_name}' no encontrado en Aethelgard. Usa /npcs para ver el censo.")
                continue
            print(BrainInspector.render_ascii_dashboard(brain))

        elif action == "/kinesics":
            k = agent.get_kinesics()
            print("=" * 65)
            print(f"MOTOR CINÉSICO, PROXÉMICO Y FACS DE {agent.name.upper()}:")
            print("=" * 65)
            print(f"  • Expresión Somática: {k.somatic_description}")
            print(f"  • Mirada / Contacto Visual: {k.gaze_target}")
            print(f"  • Postura Corporal y Tensión: {k.posture}")
            print(f"  • Distancia de Confort Proxémico: {k.proxemic_comfort_distance_m:.2f} m")
            print(f"  • Unidades de Acción Facial (FACS Ekman AUs):")
            from dataclasses import asdict
            for au, val in asdict(k.facs).items():
                if val > 0.05:
                    print(f"      - {au}: {val:.2f}")
            print("=" * 65)

        elif action == "/attractors":
            res_list = narrative_fields.evaluate_resonance(agent)
            print("=" * 70)
            print(f"RESONANCIA DE ATRACTORES NARRATIVOS PARA {agent.name.upper()}:")
            print("=" * 70)
            for res in res_list:
                print(f"  • Atractor: {res['attractor_name']}")
                print(f"      Ubicación: {res['location']} | Coincidencias: {', '.join(res['matched_tags']) if res['matched_tags'] else 'Ninguna'}")
                print(f"      Resonancia Motivacional: {res['resonance_score']:.3f} | ¿Atraído a participar?: {'SÍ' if res['motivated_to_join'] else 'NO'}")
            print("=" * 70)

        elif action == "/rumor":
            if not args or "|" not in args:
                print("Uso: /rumor <receptor> | <tema> | <afirmación>")
                print("Ej: /rumor Bruno | bancarrota | Dicen que el banco central congelará los depósitos de los comercios")
                continue
            r_parts = [p.strip() for p in args.split("|")]
            target = r_parts[0].capitalize()
            topic = r_parts[1]
            claim = r_parts[2]
            if target not in active_agents:
                print(f"NPC '{target}' no encontrado en Free City.")
                continue
            target_npc = active_agents[target]
            r_res = rumor_engine.propagate_rumor(
                source_agent=agent,
                target_agent=target_npc,
                topic=topic,
                original_claim=claim
            )
            print("=" * 70)
            print("DIFUSIÓN EPIDÉMICA DE RUMOR (PROJECT SID & STANFORD STYLE):")
            print("=" * 70)
            print(f"  • Emisor: {agent.name} (Arousal: {agent.sheet.emotions.current_pad.arousal:.2f})")
            print(f"  • Receptor: {target_npc.name} (Confianza Epistémica: {r_res['epistemic_trust']:.2f})")
            print(f"  • Mensaje Original: \"{claim}\"")
            print(f"  • Mensaje Transmitido (Mutado por Arousal/Sesgo): \"{r_res['transmitted_claim']}\"")
            print(f"  • ¿Aceptado por {target_npc.name}?: {'SÍ (Incorporado a Grafo Epistémico)' if r_res['accepted_by_target'] else 'RECHAZADO (Filtrado por escepticismo ToM)'}")
            print("=" * 70)

        elif action == "/lod":
            if args:
                try:
                    d = float(args)
                    lod_manager.set_agent_distance(agent.name, d)
                    print(f"[+] Distancia de {agent.name} actualizada a {d:.1f} m -> CogLOD: Tier {lod_manager.get_tier(agent.name)}")
                except ValueError:
                    print("Ingresa una distancia numérica en metros.")
            else:
                d = lod_manager.agent_distances.get(agent.name, 10.0)
                t = lod_manager.get_tier(agent.name)
                print(f"CogLOD de {agent.name}: Distancia al jugador = {d:.1f} m | Nivel Computacional = Tier {t}")

        elif action == "/benchmark":
            print("Iniciando batería de pruebas científicas automatizadas...")
            ScientificBenchmarkSuite.run_full_suite()

        elif action in ("/inventory", "/items"):
            inv = agent.sheet.inventory
            print("=" * 65)
            print(f"INVENTARIO Y ECONOMÍA DE {agent.name.upper()}:")
            print(f"  • Saldo: {inv.free_bucks:.2f} FreeBucks")
            print("  • Objetos Equipados:")
            if not inv.equipped:
                print("      (Ningún objeto equipado)")
            else:
                for slot, item in inv.equipped.items():
                    print(f"      [{slot.upper()}]: {item.display_name} ({item.weight_kg} kg) - Afordancias: {', '.join(item.affordances)}")
            print("  • Objetos en Mochila:")
            backpack_items = [it for it in inv.items.values() if not it.equipped_slot]
            if not backpack_items:
                print("      (Mochila vacía)")
            else:
                for it in backpack_items:
                    print(f"      * {it.id}: {it.display_name} ({it.weight_kg} kg) - Afordancias: {', '.join(it.affordances)}")
            print("Usa: /use <item_id> <afordancia> (ej: /use gafas_de_sol_de_jugador ponerse)")
            print("=" * 65)

        elif action == "/use":
            if not args:
                print("Uso: /use <item_id> <afordancia> (ej: /use gafas_de_sol_de_jugador ponerse)")
                continue
            u_parts = args.split(maxsplit=1)
            item_id = u_parts[0]
            affordance = u_parts[1] if len(u_parts) > 1 else "examinar"
            res = agent.use_item(item_id, affordance)
            if res["success"]:
                print(f"\n[ACCIÓN FÍSICA]: {res['narrative']}")
                if res.get("awakened"):
                    print(f"✦ ¡DESPERTAR EXISTENCIAL ACTIVADO! {agent.name} ha tomado conciencia de su libre albedrío.")
                print(f"[ESTADO INVENTARIO]: {res['inventory_summary']}\n")
            else:
                print(f"Error: {res['reason']}")

        elif action == "/actions":
            pruned = agent.get_pruned_actions()
            print("-" * 60)
            print(f"ACCIONES VIABLES PODADAS (GARP STYLE) PARA {agent.name.upper()}:")
            for i, act in enumerate(pruned, 1):
                print(f"  {i}. [{act['category'].upper()}] {act['action']}")
            print("-" * 60)

        elif action == "/plan":
            plan = agent.sheet.planner.active_plan
            if not plan:
                print("No hay un plan jerárquico activo. Usa /brain o despierta al agente.")
                continue
            print("=" * 70)
            print(f"PLAN JERÁRQUICO (HTN) & AUTO-CURRÍCULO DE {agent.name.upper()}:")
            print(f"  Meta General: {plan.goal_title}")
            print(f"  Propósito Existencial: {plan.high_level_purpose}")
            print(f"  Estado del Plan: {plan.status.upper()}")
            print("-" * 70)
            for i, ms in enumerate(plan.milestones, 1):
                ms_status = "✓ COMPLETADO" if ms.completed else "▶ EN CURSO"
                print(f"  Hito {i}: {ms.title} [{ms_status}]")
                print(f"    Descripción: {ms.description}")
                for act in ms.actions:
                    act_mark = "✓" if act.completed else ("✗ (Falló)" if act.failed else "○")
                    print(f"      [{act_mark}] ({act.action_type}) {act.description}")
            print("=" * 70)

        elif action == "/fail_task":
            plan = agent.sheet.planner.active_plan
            if not plan:
                print("No hay plan activo.")
                continue
            cur_act = plan.next_action()
            if not cur_act:
                print("No hay una acción atómica pendiente en el plan.")
                continue
            reason = args or "Distancia insuficiente y falta de distracción previa"
            adapt_res = agent.handle_task_failure(reason)
            print("-" * 65)
            print(f"[BUCLE AUTO-REFLEXIVO VOYAGER - DETECCIÓN DE FALLO]:")
            print(f"  • Acción que falló: {cur_act.description}")
            print(f"  • Causa analizada: {reason}")
            print(f"  • Lección inductiva generada: {adapt_res['lesson']}")
            print(f"  • Adaptación curricular: {adapt_res['corrective_subtask']}")
            print("-" * 65)

        elif action == "/tom":
            target = args.capitalize() if args else ("Julian" if active_name != "Julian" else "Guy")
            model = agent.sheet.tom.get_or_create_model(target)
            print("=" * 65)
            print(f"TEORÍA DE LA MENTE (ToM): Lo que {agent.name} piensa sobre {target}")
            print("=" * 65)
            print(f"  • Intención inferida del rol: {model.inferred_role_intent}")
            print(f"  • Nivel de Sospecha Acumulada: {model.suspicion_level:.2f} (0.0 a 1.0)")
            print("  • Creencias de 2º Orden ('¿Qué cree él que yo soy?'):")
            for k, v in model.second_order_beliefs.items():
                print(f"      - {k}: \"{v}\"")
            if model.detected_deceptions:
                print("  • Engaños o Inconsistencias Detectadas:")
                for dec in model.detected_deceptions:
                    print(f"      ⚠ \"{dec['statement']}\" (Refutación: {dec['contradiction_basis']})")
            else:
                print("  • Engaños detectados: Ninguno hasta el momento.")
            print("=" * 65)

        elif action == "/contracts":
            inst = agent.sheet.institutions
            print("=" * 65)
            print(f"INSTITUCIONES SOCIALES Y DEUDAS MORALES DE {agent.name.upper()}:")
            print("=" * 65)
            print("• CONTRATOS SOCIALES ACTIVOS:")
            if not inst.active_contracts:
                print("    (Ningún contrato formal en vigor)")
            else:
                for c in inst.active_contracts:
                    print(f"    - [{c.id}] Con {c.counterparty_name} | Términos: {c.description_terms} | Plazo: Tick {c.deadline_tick} ({c.status})")
            print("\n• LIBRO DE DEUDAS MORALES (Project Sid style):")
            entries = inst.moral_ledger.list_summary()
            if not entries:
                print("    (Sin deudas morales pendientes)")
            else:
                for line in entries:
                    print(f"    {line}")
            print("=" * 65)

        elif action == "/propose_contract":
            if not args or "|" not in args:
                print("Uso: /propose_contract <NombreNPC> | <términos del compromiso> | <contraprestación>")
                continue
            c_parts = [p.strip() for p in args.split("|")]
            target = c_parts[0].capitalize()
            terms = c_parts[1]
            comp = c_parts[2] if len(c_parts) > 2 else "Gratitud mutua"
            if target not in active_agents:
                print(f"NPC '{target}' no encontrado en Free City.")
                continue
            contract = agent.sheet.institutions.create_contract(
                counterparty=target,
                terms=terms,
                compensation=comp,
                current_tick=current_tick,
                duration_ticks=25
            )
            active_agents[target].sheet.institutions.active_contracts.append(contract)
            print(f"\n[+] Contrato formal creado entre {agent.name} y {target}:")
            print(f"    ID: {contract.id} | Términos: {terms} | Pago: {comp} | Plazo: Tick {contract.deadline_tick}\n")

        elif action == "/sleep":
            sleep_res = agent.sleep_cycle(current_tick=current_tick)
            print("=" * 68)
            print(f"CICLO DE SUEÑO PROFUNDO Y CONSOLIDACIÓN SINÁPTICA DE {agent.name.upper()}")
            print("=" * 68)
            print(f"  • Estado: {sleep_res['status'].upper()}")
            print(f"  • Recuerdos triviales podados/comprimidos: {sleep_res['pruned_count']}")
            print(f"  • Recuerdos permanentes retenidos: {sleep_res['retained_count']}")
            print(f"  • Energía restaurada: 100% | Carga de shock disipada: 0.0")
            print("  • Síntesis Narrativa Autobiográfica Maestro:")
            for narr in sleep_res["synthesized_narratives"]:
                print(f"      ✦ \"{narr}\"")
            print("=" * 68)

        elif action == "/perceive_spatial":
            if not args or "|" not in args:
                print("Uso: /perceive_spatial <texto> | <distancia_m> | <angulo_deg> | <ruido_db>")
                continue
            s_parts = [p.strip() for p in args.split("|")]
            txt = s_parts[0]
            dist = float(s_parts[1]) if len(s_parts) > 1 else 3.0
            ang = float(s_parts[2]) if len(s_parts) > 2 else 0.0
            noise = float(s_parts[3]) if len(s_parts) > 3 else 40.0

            res = agent.perceive_spatial(event_text=txt, distance_m=dist, angle_deg=ang, noise_db=noise)
            print("-" * 65)
            print(f"[PERCEPCIÓN ESPACIAL Y SENSORIAL]:")
            sens = res["sensory_details"]
            print(f"  • Canal: {sens['channel'].upper()} | Ruido efectivo: {sens['effective_db']} dB | En campo de visión: {sens['in_fov']}")
            if not res["perceived"]:
                print(f"  • Resultado: {res['outcome']}")
            else:
                print(f"  • Percepción registrada: '{txt}'")
                print(f"  • Reacción refleja Sistema 1: {res['reaction']['action']}")
                if sens["startled"]:
                    print(f"  ⚠ SOBRESALTO ACÚSTICO: Se gira bruscamente hacia el origen del sonido.")
            print("-" * 65)

        elif action == "/talk_to":
            if not args:
                print("Uso: /talk_to <NombreNPC> <Tema> (ej: /talk_to Bruno masa madre)")
                continue
            t_parts = args.split(maxsplit=1)
            target_name = t_parts[0].capitalize()
            topic = t_parts[1] if len(t_parts) > 1 else "el día a día en Free City"
            if target_name not in active_agents:
                print(f"El personaje '{target_name}' no existe. Opciones: {list(active_agents.keys())}")
                continue
            target_agent = active_agents[target_name]
            result = agent.interact_with(target_agent, topic)

            print("-" * 70)
            print(f"INTERACCIÓN: {result['speaker']} conversa con {result['listener']} sobre '{topic}'")
            utt = result["utterance"]
            print(f"\n{result['speaker']} ({utt['stage_direction']}):\n  \"{utt['speech_text']}\"")
            print(f"\n[METADATOS PRAGMÁTICOS]:")
            print(f"  • Intención del Habla: {utt['conversational_intent']}")
            print(f"  • Registro y Jerga: {utt['linguistic_register']}")
            print(f"  • Veredicto Teoría de la Mente en {result['listener']}: {result['tom_evaluation']['verdict']}")
            if result['tom_evaluation']['verdict'] == 'deception_detected':
                print(f"  ⚠ ALERTA ToM: {result['tom_evaluation']['internal_thought']}")
            if result["absorbed_knowledge"]:
                print(f"  • {result['listener']} absorbió nuevo conocimiento en su Grafo Epistémico con procedencia social.")
            print("-" * 70)

        elif action == "/perceive":
            if not args:
                print("Error: Proporciona un texto. Ej: /perceive 'Un cliente entra al banco'")
                continue
            text, val, imp, prov = parse_perceive_args(args)
            res = agent.perceive(text, valence=val, importance=imp, provenance=prov)
            print(f"\n[PERCEPCIÓN REGISTRADA]: '{text}'")
            print(f"  -> Incongruencia Contextual (Prediction Error): {res['reaction']['incongruence_score']:.2f} [{res['reaction']['incongruence_type']}]")
            print(f"  -> Parámetros Asignados: Val={res['stored_memory'].emotional_valence:+.2f}, Imp={res['stored_memory'].importance:.2f}, Prov={prov}")
            print(f"[REACCIÓN SISTEMA 1]: {res['reaction']['action']}")
            print(f"  -> Razón Cognitiva: {res['reaction']['reason']}")
            if res.get("system2_result"):
                print(f"\n✦ [DESPERTAR SISTEMA 2 - AGENCIA LIBRE ADQUIRIDA]:")
                print(f"  • Reflexión: {res['system2_result']['reflection']}")
                print(f"  • Nuevo Objetivo Existencial: {agent.current_goal}")
                print(f"  • Dominancia Elevada Permanentemente: {agent.sheet.emotions.current_pad.dominance:+.2f}")
            print()

        elif action == "/read_book":
            if not args or "|" not in args:
                print("Uso: /read_book <titulo> | <autor> | <tema> | <idea1, idea2>")
                continue
            b_parts = [p.strip() for p in args.split("|")]
            if len(b_parts) < 4:
                print("Formato incompleto. Requiere 4 campos separados por '|'.")
                continue
            b_title, b_author, b_topic = b_parts[0], b_parts[1], b_parts[2]
            b_insights = [i.strip() for i in b_parts[3].split(",") if i.strip()]
            agent.sheet.knowledge.record_book_read(b_title, b_author, b_topic, b_insights)
            agent.perceive(f"He leído '{b_title}' de {b_author} y asimilé {len(b_insights)} nuevos conceptos sobre {b_topic}.", valence=0.5, importance=0.8)
            print(f"\n[+] '{b_title}' asimilado en el Grafo Epistémico de {agent.name}.")

        elif action == "/learn_skill":
            if not args or "|" not in args:
                print("Uso: /learn_skill <nombre> | <paso1, paso2> | <requisitos>")
                continue
            s_parts = [p.strip() for p in args.split("|")]
            s_name = s_parts[0]
            s_steps = [st.strip() for st in s_parts[1].split(",") if st.strip()]
            s_prereq = [pr.strip() for pr in s_parts[2].split(",") if pr.strip()] if len(s_parts) > 2 else []
            agent.sheet.add_skill(ProceduralSkill(
                name=s_name,
                description=f"Habilidad aprendida: {s_name}",
                steps=s_steps,
                prerequisites=s_prereq,
                mastery_narrative="Incorporada recientemente mediante práctica deliberada."
            ))
            print(f"\n[+] Nueva habilidad '{s_name}' añadida al repertorio.")

        elif action == "/tick":
            steps = 1
            if args and args.isdigit():
                steps = int(args)
            # Simular consumo y mercado
            city_market.simulate_consumption_and_replenishment(elapsed_ticks=steps)
            sim_res = world_server.advance_simulation(steps)
            current_tick = world_server.chronos.tick
            for ag in active_agents.values():
                t = lod_manager.get_tier(ag.name)
                if t == 1:
                    ag.tick_time(steps)
                else:
                    lod_manager.simulate_background_tick(ag, elapsed_ticks=steps)
                MemoryProfiler.profile_agent(ag, current_tick=current_tick)
            atmo = world_server.chronos.get_atmospheric_state()
            print(f"\n[+] Avanzaron {steps} ticks en Aethelgard. (Tick total: {current_tick})")
            print(f"    Atmósfera: {atmo['environment_headline']}")
            if sim_res.get("recent_events"):
                print("    Eventos autónomos recientes:")
                for ev in sim_res["recent_events"][-3:]:
                    print(f"      • {ev['message']}")

        elif action in ("/time", "/weather", "/clima"):
            atmo = world_server.chronos.get_atmospheric_state(world_server.locations.get(current_location_id, LocationSpace("valle","Valle","valle","public")).region)
            print("=" * 75)
            print("ESTADO DEL CLIMA, CICLO DÍA/NOCHE Y ESTACIÓN (AETHELGARD):")
            print("=" * 75)
            print(f"  • {atmo['environment_headline']}")
            print(f"  • Estación Activa: {atmo['season']['name']} (Día {atmo['season']['day']}/30) - {atmo['season']['desc']}")
            print(f"  • Momento del Día: {atmo['phase']['name']} ({atmo['phase']['desc']})")
            print(f"  • Condición Meteorológica: {atmo['weather']['name']} - {atmo['weather']['description']}")
            print(f"  • Viento: {atmo['weather']['wind_kmh']} km/h | Precipitación: {atmo['weather']['precipitation']*100:.0f}%")
            print(f"  • Eventos autónomos en histórico: {len(world_server.simulation.autonomous_events_log)}")
            print("=" * 75)

        elif action == "/coremem":
            cortex = getattr(agent.memory, "cortex", None)
            if not cortex:
                print(f"El agente {agent.name} no cuenta con córtex cognitivo avanzado.")
                continue
            cm = cortex.core_memory
            print("=" * 75)
            print(f"BLOQUES DE MEMORIA CENTRAL EN CONTEXTO (LETTA / MEMGPT): {agent.name.upper()}")
            print("=" * 75)
            target_block = args.strip().lower() if args else None
            for lbl, b in cm.blocks.items():
                if target_block and target_block != lbl:
                    continue
                print(f"📦 <{lbl}> [{b.chars_current}/{b.char_limit} caracteres]:")
                print(f"   Propósito: {b.description}")
                print(f"   Contenido:\n   {b.value}")
                print("-" * 75)
            print("=" * 75)

        elif action == "/facts":
            cortex = getattr(agent.memory, "cortex", None)
            if not cortex:
                print(f"El agente {agent.name} no cuenta con almacén bi-temporal.")
                continue
            bt = cortex.bi_temporal
            as_of_t = int(args.strip()) if args and args.strip().isdigit() else None
            print("=" * 75)
            if as_of_t is not None:
                print(f"HECHOS BI-TEMPORALES AS_OF (TICK {as_of_t}): {agent.name.upper()}")
                facts = bt.query_as_of(as_of_t)
            else:
                print(f"HECHOS BI-TEMPORALES VIGENTES E HISTÓRICOS: {agent.name.upper()}")
                facts = list(bt.facts.values())
            print("=" * 75)
            for f_item in facts:
                st = "🟢 VIGENTE" if f_item.is_current else f"🔴 SUPERADO (Hasta T-{f_item.valid_until_tick})"
                print(f"  • [{st}] {f_item.subject} -> {f_item.predicate}: '{f_item.object_value}'")
                print(f"    Certeza: {int(f_item.confidence*100)}% | Asertado: T-{f_item.asserted_tick} | Fuente: {f_item.source_type}")
            print("=" * 75)

        elif action == "/entities":
            cortex = getattr(agent.memory, "cortex", None)
            if not cortex:
                print(f"El agente {agent.name} no cuenta con grafo de entidades.")
                continue
            print("=" * 75)
            print(f"GRAFO RELACIONAL DE ENTIDADES & SPREADING ACTIVATION: {agent.name.upper()}")
            print("=" * 75)
            print(f"  • Entidades Totales ({len(cortex.entities)}): {', '.join(sorted(list(cortex.entities))[:15])}...")
            print("  • Relaciones Tipadas:")
            for r in cortex.relations[:8]:
                print(f"      🔗 {r.source_entity.capitalize()} --[{r.relation_type} (Fuerza:{r.weight:.2f})]--> {r.target_entity.capitalize()} ({r.notes})")
            if args:
                q_seed = [args.strip()]
                acts = cortex.spreading_activation(q_seed)
                print(f"  • Activación Propagada desde '{args}':")
                for e_act, sc in sorted(acts.items(), key=lambda x: x[1], reverse=True)[:5]:
                    print(f"      ★ {e_act.capitalize()}: {sc:.3f}")
            print("=" * 75)

        elif action == "/knowledge":
            query = args if args else "banco"
            results = agent.sheet.knowledge.search_knowledge(query)
            print("-" * 65)
            print(f"GRAFO EPISTÉMICO DE {agent.name.upper()} PARA: '{query}'")
            if not results:
                print("  (No se encontraron conocimientos relacionados).")
            else:
                for n in results:
                    print(f"  • [{n.provenance_type.upper()} | Conf {n.confidence:.2f}]: {n.insight}")
                    print(f"    Fuente: {n.source_details}")
            print("-" * 65)

        elif action == "/social":
            print("-" * 65)
            print(f"RED RELACIONAL Y CONFIANZA EPISTÉMICA DE {agent.name.upper()}:")
            for k, d in agent.sheet.social_dossiers.items():
                print(f"  • {d.target_name}: {d.relationship}")
                print(f"      Sentimiento: {d.sentiment}")
                print(f"      Confianza Epistémica: {d.epistemic_trust:.2f}")
            print("-" * 65)


        elif action in ("/world", "/map"):
            wm = world_server.get_world_map()
            print("=" * 75)
            print(f"MAPA TOPOLÓGICO DEL MUNDO: {wm['world_name']}")
            print("=" * 75)
            print("• REGIONES Y BIOMAS:")
            for r in wm["regions"]:
                print(f"    - [{r['id'].upper()}] {r['name']} ({r['bioma']})")
            print("\n• UBICACIONES DISPONIBLES:")
            for loc in wm["locations"]:
                owner_tag = f" | Dueño: {loc['owner_npc']}" if loc['owner_npc'] else ""
                lock_tag = " [CERRADA]" if loc['is_locked'] else ""
                print(f"    * {loc['id']:<18} | {loc['name']:<30} [{loc['space_type'].upper()}]{owner_tag}{lock_tag}")
            print(f"\nTu ubicación actual: '{player_location}'. Usa /goto <id_lugar> para desplazarte.")
            print("=" * 75)

        elif action in ("/where", "/location"):
            loc_det = world_server.get_location_details(player_location)
            loc = loc_det["location"]
            print("=" * 70)
            print(f"ESTÁS EN: {loc['name']} [{loc['space_type'].upper()}]")
            print(f"Región: {loc['region']} | Descripción: {loc['description']}")
            if loc['owner_npc']:
                print(f"Propietario legal: {loc['owner_npc']}")
            print("• NPCs PRESENTES EN ESTA SALA:")
            if not loc_det["present_npcs"]:
                print("    (No hay ningún NPC en este momento en la sala).")
            else:
                for npc in loc_det["present_npcs"]:
                    print(f"    ✦ {npc['name']} ({npc['role']}) - Afición: {npc['hobby']}")
            print("\nComandos en esta sala:")
            print("  - /say <mensaje>             -> Todos los NPCs presentes escuchan.")
            print("  - /whisper <NPC> <mensaje>   -> Conversación privada con un NPC.")
            print("=" * 70)

        elif action == "/goto":
            if not args:
                print("Uso: /goto <id_lugar> (ej: /goto taberna_el_roble, /goto casa_elena, /goto plaza_valle)")
                continue
            dest_id = args.strip()
            if dest_id not in world_server.locations:
                print(f"Ubicación '{dest_id}' no existe. Usa /world para ver el listado de IDs.")
                continue

            target_loc = world_server.locations[dest_id]
            perm = world_server.request_entry_permission(dest_id, player_name="Jugador")
            if not perm["allowed"]:
                print("=" * 65)
                print(f"ACCESO DENEGADO / ALLANAMIENTO EN {target_loc.name}:")
                if "dialogue" in perm:
                    print(f"  {perm['dialogue']}")
                else:
                    print(f"  ⚠ {perm['message']}")
                print("  No puedes entrar sin invitación del propietario.")
                print("=" * 65)
                continue

            player_location = dest_id
            print("=" * 65)
            print(f"[+] Te has desplazado a: {target_loc.name} ({target_loc.region})")
            if "dialogue" in perm:
                print(f"  Propietario: {perm['dialogue']}")
            print(f"  {target_loc.description}")
            print("=" * 65)

        elif action == "/say":
            if not args:
                print("Uso: /say <mensaje> (Hablas en voz alta en la sala actual para todos los presentes)")
                continue
            res = world_server.broadcast_general_room_chat(player_location, player_name="Jugador", message=args)
            print("=" * 78)
            print(f"CHAT GENERAL DE SALA en [{res['location_name']}]:")
            print(f"Tú dices: '{args}'")
            print("-" * 78)
            if not res.get("npc_responses"):
                echo = res.get("empty_room_echo") or "El eco de tu voz resuena en la sala vacía; nadie contesta."
                print(f"• {echo}")
            else:
                for resp in res["npc_responses"]:
                    role_tag = "[HABLANTE PRINCIPAL]" if resp.get("turn_role") == "primary_speaker" else "[AL MARGEN]"
                    engine_tag = f" [{resp.get('engine_used', '')}]" if resp.get('engine_used') else ""
                    print(f"✦ {role_tag} {resp['npc']} ({resp['role']}){engine_tag}:")
                    print(f"    {resp['stage_direction']}")
                    print(f"    \"{resp['speech']}\"")
                
                if res.get("ambient_reactions"):
                    print("-" * 78)
                    print("• AMBIENTE EN LA SALA (Acciones no verbales de fondo):")
                    for amb in res["ambient_reactions"]:
                        print(f"    * {amb['npc']} ({amb['role']}): {amb['stage_direction']}")
            print("=" * 78)

        elif action == "/whisper":
            if not args:
                print("Uso: /whisper <NombreNPC> <mensaje>")
                continue
            w_parts = args.split(maxsplit=1)
            target_npc = w_parts[0].capitalize()
            msg = w_parts[1] if len(w_parts) > 1 else "Hola..."
            res = world_server.whisper_direct_npc_chat(target_npc, player_name="Jugador", message=msg)
            if "error" in res:
                print(f"Error: {res['error']}")
                continue
            print("=" * 75)
            print(f"CHAT DIRECTO CON {res['interlocutor']} ({res['role']}):")
            print(f"Tú susurras: '{msg}'")
            print(f"• {res['interlocutor']} ({res['stage_direction']}):")
            print(f"    '{res['speech']}'")
            print(f"  [{res['tom_attention']}]")
            print("=" * 75)

        elif action == "/plots":
            wm = world_server.get_world_map()
            print("=" * 75)
            print("SOLARES EDIFICABLES EN AETHELGARD:")
            print("=" * 75)
            for p in wm["buildable_plots"]:
                status = f"Construido: '{p['building_name']}' por {p['builder_id']}" if p['is_constructed'] else f"Libre ({p['current_wood']}/{p['required_wood']} madera, {p['current_stone']}/{p['required_stone']} piedra)"
                print(f"  • {p['id']:<16} | {p['name']:<30} | {p['area_m2']} m² | {status}")
            print("\nUsa: /build <plot_id> <madera> <piedra> [nombre_edificio]")
            print("=" * 75)

        elif action == "/build":
            if not args:
                print("Uso: /build <plot_id> <madera> <piedra> [nombre_edificio]")
                print("Ej: /build solar_valle_01 50 35 Molino Harinero de la Plaza")
                continue
            b_parts = args.split(maxsplit=3)
            if len(b_parts) < 3:
                print("Requiere al menos: <plot_id> <madera> <piedra>")
                continue
            plot_id = b_parts[0]
            try:
                wood_qty = int(b_parts[1])
                stone_qty = int(b_parts[2])
            except ValueError:
                print("Madera y piedra deben ser números enteros.")
                continue
            b_name = b_parts[3] if len(b_parts) > 3 else "Taller Comunal"
            res = world_server.contribute_to_buildable_plot(plot_id, builder_name="Jugador", wood=wood_qty, stone=stone_qty, building_name=b_name)
            if not res["success"]:
                print(f"Error de obra: {res['reason']}")
            else:
                print("=" * 70)
                print(f"[OBRA]: {res['message']}")
                print(f"Parcela: {res['plot_name']} | Madera: {res['current_wood']} | Piedra: {res['current_stone']}")
                print("=" * 70)
        elif action == "/llm":
            if args.startswith("config"):
                c_parts = args.split(maxsplit=2)
                if len(c_parts) > 1:
                    world_server.llm_client.endpoint_url = c_parts[1].rstrip("/")
                if len(c_parts) > 2:
                    world_server.llm_client.model_name = c_parts[2]
                world_server.llm_client.enable_local_llm = True
                print("=" * 70)
                print(f"[+] Configuración de LM Bionic actualizada:")
                print(f"    Endpoint URL: {world_server.llm_client.endpoint_url}")
                print(f"    Modelo Activo: {world_server.llm_client.model_name}")
                print("=" * 70)
                continue

            elif args.startswith("models") or args.startswith("list"):
                data = world_server.llm_client.fetch_available_models(force_refresh=True)
                print("=" * 80)
                print("MODELOS DISPONIBLES EN LM BIONIC (DETECCIÓN DINÁMICA):")
                print("=" * 80)
                print(f"  • Endpoint: {data['endpoint_url']} | Estado: {'[ONLINE]' if data['server_online'] else '[OFFLINE / CATÁLOGO COMPATIBLE]'}")
                print(f"  • Modelo Activo Actual: {data['active_model']}")
                print("-" * 80)
                print(f"{'ID Modelo':<28} | {'Tamaño':<8} | {'Activo':<7} | {'Consultas':<9} | {'Latencia Media':<14} | {'Velocidad'}")
                print("-" * 80)
                for m in data['models']:
                    m_id = m['id']
                    active_tag = "★ SÍ" if m['is_active'] else "  No"
                    bench = m.get('benchmark', {})
                    queries = bench.get('queries_total', 0)
                    lat = f"{bench.get('avg_latency_ms', 0):.1f} ms" if queries > 0 else "-"
                    speed = f"{bench.get('avg_tokens_per_sec', 0):.1f} tok/s" if queries > 0 else "-"
                    print(f"{m_id:<28} | {m.get('size', 'N/A'):<8} | {active_tag:<7} | {queries:<9} | {lat:<14} | {speed}")
                print("=" * 80)
                print("Usa: /llm select <id_modelo> para conmutar el modelo activo en tiempo real.")
                print("Usa: /llm test [id_modelo] para ejecutar un benchmark de velocidad y latencia.")
                print("=" * 80)
                continue

            elif args.startswith("select") or args.startswith("switch") or args.startswith("use"):
                s_parts = args.split(maxsplit=1)
                if len(s_parts) < 2:
                    print("Uso: /llm select <id_modelo> (ej: /llm select gemma-4-e2b)")
                    continue
                target_m = s_parts[1].strip()
                res = world_server.llm_client.select_model(target_m)
                print("=" * 70)
                print(f"[✓ MODELO CONMUTADO DINÁMICAMENTE]:")
                print(f"  • Anterior: {res['previous_model']}")
                print(f"  • Nuevo Modelo Activo: {res['active_model']}")
                print(f"  • {res['message']}")
                print("=" * 70)
                continue

            elif args.startswith("probe") or args.startswith("query") or args.startswith("ask"):
                p_parts = args.split(maxsplit=1)
                q_text = p_parts[1].strip(' "') if len(p_parts) > 1 else "Hola, ¿estás funcionando correctamente?"
                print(f"Enviando petición de prueba a LM Bionic ({world_server.llm_client.model_name})...")
                res = world_server.llm_client.test_direct_query(prompt=q_text)
                print("=" * 75)
                print("RESPUESTA EN VIVO DE LM BIONIC (LLM PROBE):")
                print("=" * 75)
                print(f"  • Modelo Consultado:       {res['model']}")
                print(f"  • Latencia de Inferencia:  {res['latency_ms']:.2f} ms")
                print(f"  • Tokens Generados:        ~{res.get('tokens_generated', 0)} tokens ({res.get('tokens_per_sec', 0):.1f} tok/s)")
                print(f"  • Estado:                  {'✔ ONLINE' if res['online'] else '⚠ OFFLINE'}")
                print(f"  • Mensaje de Diagnóstico:  {res['status_message']}")
                print("-" * 75)
                if res['online']:
                    print(f"RÉPLICA RECIBIDA:\n\"{res['response']}\"")
                else:
                    print(f"ERROR: {res.get('error', 'Sin respuesta en puerto local')}")
                print("=" * 75)
                continue

            elif args.startswith("test") or args.startswith("benchmark"):
                t_parts = args.split(maxsplit=2)
                target_m = t_parts[1].strip() if len(t_parts) > 1 and not t_parts[1].startswith('"') else world_server.llm_client.model_name
                prompt = t_parts[2].strip(' "') if len(t_parts) > 2 else "Un vecino te saluda cordialmente y te pide consejo sobre el día."
                print(f"Ejecutando prueba de benchmark en modelo '{target_m}'...")
                res = world_server.llm_client.run_model_benchmark_test(target_m, prompt)
                print("=" * 75)
                print(f"RESULTADO DE BENCHMARK LM BIONIC: {res['model_tested']}")
                print("=" * 75)
                print(f"  • Latencia de Respuesta:    {res['latency_ms']:.2f} ms")
                print(f"  • Tokens Generados:         ~{res['tokens_generated']} tokens")
                print(f"  • Velocidad de Inferencia:  {res['tokens_per_sec']:.1f} tokens/segundo")
                print(f"  • Motor / Servidor:         {res['engine_used']}")
                print(f"  • Acotación FACS extraída:  ({res['stage_direction']})")
                print(f"  • Muestra de Réplica:       \"{res['speech']}\"")
                bench = res['cumulative_benchmark']
                print(f"  • Historial Acumulado:      {bench['queries_total']} pruebas | Latencia Media: {bench['avg_latency_ms']} ms | Éxitos: {bench['queries_success']} | Fallbacks: {bench['queries_fallback']}")
                print("=" * 75)
                continue

            status = world_server.llm_client.check_server_status(force_refresh=True)
            print("=" * 75)
            print("ESTADO DEL CLIENTE LOCAL LM BIONIC (GEMMA / OPEN-WEIGHTS):")
            print("=" * 75)
            print(f"  • Endpoint URL Configurado: {status['endpoint']}")
            print(f"  • Modelo Activo Actual:     {status['active_model']}")
            print(f"  • Estado de Conexión:       {'[EN LÍNEA / CONECTADO]' if status['online'] else '[OFFLINE / NO DETECTADO]'}")
            if not status['online']:
                print(f"  • Diagnóstico: {status.get('reason', 'Sin respuesta en puerto local.')}")
                print("  • Mecanismo de Salvaguarda: Modo Híbrido Activo (Fallback Heurístico de latencia cero).")
                print("  • Comandos disponibles:")
                print("      - /llm models          -> Lista y detecta modelos instalados en LM Bionic")
                print("      - /llm select <id>     -> Conmuta el modelo activo en tiempo real")
                print("      - /llm test [id]       -> Prueba la latencia y tokens/s de un modelo")
                print("      - /llm config <url> <id> -> Modifica la URL del endpoint local")
            else:
                print("  • ¡Las interacciones con los NPCs están siendo potenciadas con Gemma en tiempo real!")
                print("  • Usa /llm models para ver la lista de modelos instalados y cambiar entre ellos.")
            print("=" * 75)

        elif action == "/npcs":
            filter_query = args.lower().strip() if args else ""
            print("=" * 80)
            print(f"CENSO COMPLETO DE LOS 50 HABITANTES DE AETHELGARD ({'Filtro: ' + filter_query if filter_query else 'Todos'}):")
            print("=" * 80)
            matched = 0
            for name, n in world_server.npcs.items():
                summary_text = f"{name} {n['role']} {n['residence_id']} {n['workplace_id']} {n['hobby']}".lower()
                if not filter_query or filter_query in summary_text:
                    matched += 1
                    loc = world_server.locations.get(n['current_location'])
                    loc_name = loc.name if loc else n['current_location']
                    print(f"  • {name:<10} | {n['role']:<32} | {n['age']}a | Ubicación: {loc_name}")
                    print(f"      Hogar: {n['residence_id']:<20} | Trabajo: {n['workplace_id']:<20} | Afición: {n['hobby']}")
            print("-" * 80)
            print(f"Total listados: {matched} / 50 NPCs.")
            print("=" * 80)
        elif action in ("/memprof", "/memory_profile"):
            target_name = args.capitalize().strip() if args else agent.name
            target_agent = active_agents.get(target_name)
            if not target_agent:
                print(f"NPC '{target_name}' no encontrado en la simulación activa. Opciones: {list(active_agents.keys())}")
                continue
            telemetry = MemoryProfiler.profile_agent(target_agent, current_tick=current_tick)
            print(MemoryProfiler.format_telemetry_report(telemetry))

        elif action in ("/memaudit", "/memory_audit"):
            audit_report = PopulationMemoryAudit.audit_all(active_agents, current_tick=current_tick)
            print(PopulationMemoryAudit.format_population_report(audit_report))

        elif action in ("/evolution", "/learning_history"):
            target_name = args.capitalize().strip() if args else agent.name
            print(MemoryEvolutionTracker.format_evolution_report(target_name))
        elif action == "/scenario":
            if not args:
                print("Indica el escenario: 1 (Banco), 2 (Social), 3 (Despertar)")
                continue
            sc_id = args.strip()
            if sc_id == "1":
                sc1.run_scenario(agent)
            elif sc_id == "2":
                sc2.run_scenario(agent)
            elif sc_id == "3":
                sc3.run_scenario(agent)
            else:
                print("Escenario no reconocido (usa 1, 2 o 3).")

        else:
            print(f"Comando no reconocido: '{action}'. Escribe /help para ver las opciones.")

if __name__ == '__main__':
    main()
