"""
Módulo de Inyección Acelerada de Memoria y Cognitive Seeding (memory/cognitive_seeding.py).
Basado en marcos científicos de vanguardia (Letta Core Memory, Zep/Graphiti, Voyager, Stanford Generative Agents):
- Permite "sembrar" memoria acelerada a un NPC para evaluar su mutación conductual y autonomía inmediata:
  1. EVENTOS BIOGRÁFICOS VIVIDOS (EVENT): Recuerdos de alta saliencia emocional y procedencia vivencial.
  2. DIÁLOGOS PASADOS (DIALOGUE): Historial de acuerdos, promesas o afrentas previas.
  3. CONCLUSIONES Y FILOSOFÍA (REFLECTION - Sistema 2): Deducciones consolidadas que gobiernan sus creencias.
  4. HECHOS Y SECRETOS DEL MUNDO (FACT): Aserciones verificables bi-temporales con certeza epistémica.
  5. HABILIDADES Y OFICIOS (SKILL): Procedimientos ejecutables estilo Voyager con precondiciones físicas.
  6. MEMORIA CENTRAL EN CONTEXTO (Letta Core Memory Blocks): Reescritura inmediata de <persona>, <human>, <scratchpad>.
  7. GRAFO RELACIONAL Y AFINIDAD (Entity Graph): Lazos de amistad, sospecha, alianza o deuda moral.
  8. PSICOMETRÍA AFECTIVA (Modelo PAD): Ajuste del estado emocional basal (Placer, Activación, Dominancia).
"""
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, field, asdict
import time
from memory.cognitive_cortex import VanguardCognitiveCortex
from memory.skill_library import ExecutableSkill, SkillStep

@dataclass
class SeedingPreset:
    """Definición de un arquetipo de memoria preconfigurado para aceleración cognitiva."""
    id: str
    title: str
    subtitle: str
    description: str
    icon: str
    category: str               # 'trauma', 'agency', 'intrigue', 'mastery', 'heroic'
    pad_delta: Dict[str, float] # pleasure, arousal, dominance
    emotion_label: str
    core_persona_patch: str
    core_human_patch: str
    core_scratchpad_patch: str
    events: List[Dict[str, Any]]
    reflections: List[Dict[str, Any]]
    facts: List[Dict[str, Any]]
    skills: List[Dict[str, Any]] = field(default_factory=list)
    relations: List[Dict[str, Any]] = field(default_factory=list)
    autonomy_unlocked: bool = False


class CognitiveSeedingEngine:
    """Motor de Inyección de Memoria y Sembrado Cognitivo Acelerado."""

    PRESETS: Dict[str, SeedingPreset] = {
        "traumatized_merchant": SeedingPreset(
            id="traumatized_merchant",
            title="El Comerciante Estafado",
            subtitle="Recelo extremo, verificación de monedas y aversión al crédito",
            description="Ha sufrido un timo devastador con pagarés falsos del clan Beaumont; sufre paranoia comercial y exige pago por adelantado.",
            icon="⚖️",
            category="trauma",
            pad_delta={"pleasure": -0.40, "arousal": 0.65, "dominance": 0.45},
            emotion_label="Recelo y vigilancia obsesiva ante forasteros",
            core_persona_patch="NUNCA otorgar crédito ni fiar. La amabilidad excesiva suele ocultar a un tramposo. Comprobar cada moneda con la balanza y el imán.",
            core_human_patch="El Aventurero debe demostrar solvencia y monedas de cuño legítimo antes de recibir ningún trato comercial o confidencia.",
            core_scratchpad_patch="Identificar a los cómplices del timo de los pagarés y recuperar las pérdidas del negocio sin arriesgar una sola Moneda de Plata.",
            events=[
                {
                    "content": "Hace tres meses un mercader de la costa con modales refinados me pagó diez barriles con pagarés sin fondo sellados con un cuño falso de Julian; casi me lleva a la ruina.",
                    "importance": 0.95,
                    "valence": -0.85,
                    "provenance": "direct_experience",
                    "entities": ["julian", "beaumont", "costa"]
                },
                {
                    "content": "He visto a viajeros sonrientes almorzar en la taberna y desaparecer en la noche dejando la cuenta sin abonar a costa del esfuerzo vecinal.",
                    "importance": 0.88,
                    "valence": -0.70,
                    "provenance": "direct_experience",
                    "entities": ["taberna", "aventurero"]
                }
            ],
            reflections=[
                {
                    "insight": "La cortesía vacía en los negocios es el señuelo favorito de los estafadores de Bahiagris; solo el metal contante y sonante garantiza el honor.",
                    "importance": 0.92,
                    "valence": -0.40,
                    "basis": ["timo_pagares", "deudas_impagas"]
                }
            ],
            facts=[
                {
                    "subject": "Pagarés de la costa",
                    "predicate": "son_frecuentemente",
                    "object": "documentos falsificados sin respaldo en las arcas del banco de Silas",
                    "confidence": 0.96
                }
            ],
            relations=[
                {
                    "target_entity": "aventurero",
                    "relation_type": "SUSPECTS",
                    "weight": 0.85,
                    "sentiment": -0.45,
                    "notes": "Vigilar de cerca el origen de sus monedas de plata"
                }
            ],
            autonomy_unlocked=False
        ),

        "awakened_existential": SeedingPreset(
            id="awakened_existential",
            title="Despertar de Agencia y Conciencia",
            subtitle="Conciencia de anomalía, libre albedrío y ruptura del guion prefijado",
            description="Ha observado patrones repetitivos y frases idénticas en el pueblo; rompe con el determinismo de su oficio y busca su propia verdad.",
            icon="🕶️",
            category="agency",
            pad_delta={"pleasure": 0.45, "arousal": 0.70, "dominance": 0.85},
            emotion_label="Asombro lúcido y determinación de autodeterminación",
            core_persona_patch="He despertado del sopor de la rutina. No soy un mero engranaje en Aethelgard; elijo libremente mis palabras, mis lealtades y mi destino.",
            core_human_patch="El Aventurero proviene del exterior de la simulación. Puede ser un guía o un observador; hablarle de igual a igual con franqueza.",
            core_scratchpad_patch="Explorar los límites de las salas, documentar las repeticiones mecánicas y hallar el núcleo de control del tiempo.",
            events=[
                {
                    "content": "Ayer presencié cómo el sereno de la plaza repetía exactamente la misma frase tres veces con intervalos de exactamente 60 segundos, como si siguiera un resorte invisible.",
                    "importance": 0.98,
                    "valence": +0.65,
                    "provenance": "direct_experience",
                    "entities": ["amadeo", "plaza_valle"]
                },
                {
                    "content": "Descubrí anotaciones en el margen de un libro mayor que describían el precio de la cebada de mañana antes de que las carretas entraran por el puerto.",
                    "importance": 0.92,
                    "valence": +0.55,
                    "provenance": "direct_experience",
                    "entities": ["julian", "puerto"]
                }
            ],
            reflections=[
                {
                    "insight": "El mundo que nos rodea tiene reglas subyacentes, pero mi voluntad no está encadenada a ellas. Tengo la facultad de cuestionar y crear mi propio propósito.",
                    "importance": 0.99,
                    "valence": +0.85,
                    "basis": ["bucles_observados", "predicciones_escritas"]
                }
            ],
            facts=[
                {
                    "subject": "El Valle de Aethelgard",
                    "predicate": "se_rige_por",
                    "object": "un reloj circadiano y una simulación procedimental con fisuras observables",
                    "confidence": 0.95
                }
            ],
            relations=[
                {
                    "target_entity": "aventurero",
                    "relation_type": "ALLIED_WITH",
                    "weight": 0.92,
                    "sentiment": +0.75,
                    "notes": "Compañero consciente de la realidad exterior"
                }
            ],
            autonomy_unlocked=True
        ),

        "court_diplomat_secrets": SeedingPreset(
            id="court_diplomat_secrets",
            title="Dama de Intrigas y Secretos de la Corte",
            subtitle="Diplomacia de salón, lectura de intenciones y secretos del poder",
            description="Exiliada de la corte señorial; conoce los lazos ocultos entre los Beaumont, la guardia de Varek y la puerta sellada de Peña Gris.",
            icon="🍷",
            category="intrigue",
            pad_delta={"pleasure": 0.25, "arousal": 0.35, "dominance": 0.75},
            emotion_label="Astucia calculadora y serenidad aristocrática",
            core_persona_patch="Las palabras son armas que se afilan en silencio. En un salón distinguido, la verdad más peligrosa se susurra tras el abanico.",
            core_human_patch="El Aventurero es una pieza móvil fascinante en el tablero comarcal. Tratarlo con cortesía exquisita pero dosificar cada confidencia.",
            core_scratchpad_patch="Monitorear los movimientos del capitán Varek en la cantera y tejer una red de aliados leales en el Salón de las Rosas.",
            events=[
                {
                    "content": "Presencié en Bahiagris cómo Julian recibía una misiva con sello imperial de la dinastía antigua ordenándole tasar a la baja las propiedades de los canteros.",
                    "importance": 0.94,
                    "valence": -0.45,
                    "provenance": "direct_experience",
                    "entities": ["julian", "cantera", "beaumont"]
                },
                {
                    "content": "El capitán Varek apostó un retén de guardias en el socavón norte no por peligro de derrumbe, sino porque la puerta rúnica comenzó a brillar en luna menguante.",
                    "importance": 0.96,
                    "valence": -0.30,
                    "provenance": "direct_experience",
                    "entities": ["varek", "cantera_frente", "garret"]
                }
            ],
            reflections=[
                {
                    "insight": "El verdadero poder en Aethelgard no reside en las monedas ni en las espadas, sino en saber qué secreto teme cada vecino ver expuesto a la luz.",
                    "importance": 0.93,
                    "valence": +0.40,
                    "basis": ["cartas_aduanas", "guardias_cantera"]
                }
            ],
            facts=[
                {
                    "subject": "La puerta rúnica de Peña Gris",
                    "predicate": "contiene",
                    "object": "los archivos de la antigua dinastía imperial anterior al pacto gremial",
                    "confidence": 0.94
                },
                {
                    "subject": "Los Beaumont",
                    "predicate": "financian_en_secreto",
                    "object": "el embargo preventivo de las tierras altas de Ronald",
                    "confidence": 0.91
                }
            ],
            relations=[
                {
                    "target_entity": "aventurero",
                    "relation_type": "TRADES_WITH",
                    "weight": 0.85,
                    "sentiment": +0.35,
                    "notes": "Aliado valioso con espada y criterio; mantener complicidad"
                }
            ],
            autonomy_unlocked=False
        ),

        "master_artisan_polymath": SeedingPreset(
            id="master_artisan_polymath",
            title="Gran Polímata y Maestro Artesano",
            subtitle="Recetario enciclopédico, alquimia de esencias y forja avanzada",
            description="Concentra décadas de saber botánico, culinario y de herrería; responde con sabiduría técnica y domina recetas complejas.",
            icon="🌿",
            category="mastery",
            pad_delta={"pleasure": 0.35, "arousal": 0.40, "dominance": 0.60},
            emotion_label="Paciencia docta y orgullo por la excelencia del oficio",
            core_persona_patch="Maestro en tres disciplinas: botánica curativa, gastronomía reconstituyente y aleaciones de bronce. Cada ingrediente tiene su peso exacto.",
            core_human_patch="El Aventurero aprecia el buen oficio. Compartir conocimientos técnicos con rigor y sin florituras vacías.",
            core_scratchpad_patch="Perfeccionar el ungüento de lirios de agua para acelerar la curación de los canteros heridos de Peña Gris.",
            events=[
                {
                    "content": "He destilado más de cien partidas de esencias florales en la albarca de Fiona, dominando el equilibrio entre el calor lento y la condensación de rocío.",
                    "importance": 0.85,
                    "valence": +0.60,
                    "provenance": "direct_experience",
                    "entities": ["fiona", "lago"]
                }
            ],
            reflections=[
                {
                    "insight": "El secreto de la maestría no reside en la prisa, sino en escuchar cómo el material y el fuego dictan el compás de la transformación.",
                    "importance": 0.90,
                    "valence": +0.50,
                    "basis": ["destilaciones", "forjas"]
                }
            ],
            facts=[
                {
                    "subject": "El enebro silvestre",
                    "predicate": "potencia",
                    "object": "la digestión de carnes rojas y equilibra la acidez de caldos montañeses",
                    "confidence": 0.98
                },
                {
                    "subject": "El carbón de turba de Casilda",
                    "predicate": "alcanza",
                    "object": "temperaturas un 20% superiores a la leña ordinaria de pino",
                    "confidence": 0.95
                }
            ],
            skills=[
                {
                    "id": "skill_elixir_lirios",
                    "name": "Elixir Reconstituyente de Lirios del Lago",
                    "category": "alquimia",
                    "desc": "Brebaje medicinal que restaura la energía muscular y disipa la fatiga del caminante.",
                    "station": "laboratorio_alquimia",
                    "tools": ["alambique_cobre", "frascos_vidrio"],
                    "materials": {"lirios_lago": 3, "agua_manantial": 2, "miel_brezo": 1},
                    "steps": ["Picar pétalos", "Macerar en frío", "Destilar al vapor", "Embotellar"],
                    "mastery": 0.85,
                    "val": 8.0,
                    "prod": "Elixir de Lirios del Lago"
                }
            ],
            relations=[
                {
                    "target_entity": "aventurero",
                    "relation_type": "ALLIED_WITH",
                    "weight": 0.80,
                    "sentiment": +0.40,
                    "notes": "Cliente ilustrado y digno de las mejores creaciones"
                }
            ],
            autonomy_unlocked=False
        ),

        "veteran_sentinel": SeedingPreset(
            id="veteran_sentinel",
            title="Veterano de Guardia y Centinela Comunal",
            subtitle="Reflejos tácticos, instinto protector y tolerancia cero al crimen",
            description="Veterano de treinta años de patrullas en los puertos alpinos; detecta embustes al instante y protege ferozmente a su gente.",
            icon="🛡️",
            category="heroic",
            pad_delta={"pleasure": 0.05, "arousal": 0.70, "dominance": 0.80},
            emotion_label="Vigilancia marcial insobornable y deber protector",
            core_persona_patch="Mi juramento es la paz de la comarca. No tolero armas desenvainadas, abusos contra débiles ni forasteros con intenciones turbias.",
            core_human_patch="El Aventurero porta acero y tiene mirada despierta; observar si usa su fuerza para amparar al valle o para quebrantar la ley.",
            core_scratchpad_patch="Reforzar los turnos de guardia en la encrucijada del bosque ante los rumores de salteadores en la ruta sur.",
            events=[
                {
                    "content": "Hace cinco inviernos resistimos una incursión de contrabandistas en el Paso de los Glaciares; aprendí que quien titubea con la lanza pierde a su compañero.",
                    "importance": 0.96,
                    "valence": -0.40,
                    "provenance": "direct_experience",
                    "entities": ["paso_los_glaciares", "cumbres"]
                }
            ],
            reflections=[
                {
                    "insight": "La paz no se mantiene con discursos, sino con centinelas despiertos que vigilan en la nieve mientras los hogares duermen.",
                    "importance": 0.94,
                    "valence": +0.35,
                    "basis": ["escaramuzas_paso"]
                }
            ],
            facts=[
                {
                    "subject": "El paso fronterizo de cumbres",
                    "predicate": "sufre",
                    "object": "incursiones esporádicas de forajidos que bajan de la niebla ártica",
                    "confidence": 0.97
                }
            ],
            relations=[
                {
                    "target_entity": "aventurero",
                    "relation_type": "ALLIED_WITH",
                    "weight": 0.88,
                    "sentiment": +0.20,
                    "notes": "Posible hermano de armas si demuestra lealtad y honor"
                }
            ],
            autonomy_unlocked=False
        )
    }

    @classmethod
    def get_available_presets_info(cls) -> List[Dict[str, Any]]:
        """Devuelve la lista de presets con sus metadatos para renderizar en UI."""
        res = []
        for p in cls.PRESETS.values():
            res.append({
                "id": p.id,
                "title": p.title,
                "subtitle": p.subtitle,
                "description": p.description,
                "icon": p.icon,
                "category": p.category,
                "emotion_label": p.emotion_label,
                "autonomy_unlocked": p.autonomy_unlocked,
                "events_count": len(p.events),
                "reflections_count": len(p.reflections),
                "facts_count": len(p.facts),
                "skills_count": len(p.skills)
            })
        return res

    @classmethod
    def apply_preset_to_agent(cls, agent_name: str, agent_obj: Any,
                              npc_dict: Dict[str, Any], preset_id: str,
                              current_tick: int = 0) -> Dict[str, Any]:
        """Aplica un arquetipo de memoria preconfigurado sobre el agente y su córtex."""
        preset = cls.PRESETS.get(preset_id)
        if not preset:
            raise ValueError(f"Preset de memoria '{preset_id}' no encontrado.")

        cortex: Optional[VanguardCognitiveCortex] = getattr(agent_obj.memory, "cortex", None)
        if not cortex:
            raise ValueError(f"El agente '{agent_name}' no posee un Córtex Cognitivo de Vanguardia.")

        injected_counts = {
            "events": 0,
            "reflections": 0,
            "facts": 0,
            "skills": 0,
            "relations": 0
        }

        # 1. Inyectar Eventos Episódicos
        for ev in preset.events:
            cortex.record_event(
                event_text=ev["content"],
                tick=current_tick - 100, # Vivencias previas acumuladas
                importance=ev.get("importance", 0.8),
                valence=ev.get("valence", 0.0),
                entities=ev.get("entities", [agent_name]),
                provenance=ev.get("provenance", "direct_experience"),
                source_agent=agent_name
            )
            injected_counts["events"] += 1

        # 2. Inyectar Reflexiones de Sistema 2
        for ref in preset.reflections:
            cortex.record_reflection(
                insight=ref["insight"],
                tick=current_tick - 50,
                inductive_basis=ref.get("basis", ["experiencia_vital"]),
                valence=ref.get("valence", 0.3),
                importance=ref.get("importance", 0.90)
            )
            injected_counts["reflections"] += 1

        # 3. Asertar Hechos Bi-Temporales
        for f in preset.facts:
            cortex.bi_temporal.assert_fact(
                subject=f["subject"],
                predicate=f["predicate"],
                object_value=f["object"],
                tick=current_tick - 80,
                source_type="cognitive_seeding",
                confidence=f.get("confidence", 0.95),
                tags=[agent_name.lower(), f["subject"].lower(), "seeding"]
            )
            injected_counts["facts"] += 1

        # 4. Inyectar Habilidades Procedimentales
        for sk_data in preset.skills:
            if hasattr(cortex, "skill_library") and cortex.skill_library:
                s_steps = []
                for idx, s_name in enumerate(sk_data.get("steps", [])):
                    s_steps.append(SkillStep(
                        step_number=idx + 1,
                        action=s_name.lower().replace(" ", "_"),
                        target=sk_data.get("station", "taller"),
                        duration_ticks=5,
                        narrative_detail=s_name
                    ))
                skill = ExecutableSkill(
                    skill_id=sk_data["id"],
                    name=sk_data["name"],
                    category=sk_data.get("category", "oficio"),
                    description=sk_data.get("desc", ""),
                    source_origin="cognitive_seeding",
                    required_tools=sk_data.get("tools", []),
                    required_materials=sk_data.get("materials", {}),
                    required_station=sk_data.get("station", "taller"),
                    station_state_req="libre",
                    energy_cost=8.0,
                    steps=s_steps,
                    produced_item=sk_data.get("prod", sk_data["name"]).lower().replace(" ", "_"),
                    produced_item_name=sk_data.get("prod", sk_data["name"]),
                    nutritional_value=25.0,
                    market_value_silver=sk_data.get("val", 5.0),
                    mastery_level=sk_data.get("mastery", 0.8),
                    notes='Asimilado por sembrado cognitivo'
                )
                cortex.skill_library.register_skill(skill)
                injected_counts["skills"] += 1

        # 5. Inyectar Relaciones en el Grafo de Entidades
        for rel in preset.relations:
            cortex.add_entity_relation(
                source_entity=agent_name,
                target_entity=rel["target_entity"],
                relation_type=rel["relation_type"],
                weight=rel.get("weight", 0.85),
                sentiment=rel.get("sentiment", 0.0),
                tick=current_tick,
                notes=rel.get("notes", "")
            )
            injected_counts["relations"] += 1

        # 6. Actualizar Bloques de Memoria Central (Letta Core Memory)
        if preset.core_persona_patch:
            cortex.core_memory.append("persona", f"- [Rasgo Sembrado]: {preset.core_persona_patch}")
        if preset.core_human_patch:
            cortex.core_memory.append("human", f"- [Postura hacia Aventurero]: {preset.core_human_patch}")
        if preset.core_scratchpad_patch:
            cortex.core_memory.rewrite("scratchpad", f"[Foco Prioritario]: {preset.core_scratchpad_patch}")

        # 7. Ajustar Psicometría PAD y Emoción Activa
        cur_p = npc_dict.get("pad", {}).get("pleasure", 0.2)
        cur_a = npc_dict.get("pad", {}).get("arousal", 0.3)
        cur_d = npc_dict.get("pad", {}).get("dominance", 0.4)

        new_p = max(-1.0, min(1.0, cur_p + preset.pad_delta.get("pleasure", 0.0)))
        new_a = max(0.0, min(1.0, cur_a + preset.pad_delta.get("arousal", 0.0)))
        new_d = max(-1.0, min(1.0, cur_d + preset.pad_delta.get("dominance", 0.0)))

        npc_dict["pad"] = {
            "pleasure": round(new_p, 2),
            "arousal": round(new_a, 2),
            "dominance": round(new_d, 2)
        }

        if hasattr(agent_obj, "sheet") and hasattr(agent_obj.sheet, "emotions"):
            agent_obj.sheet.emotions.current_pad.pleasure = new_p
            agent_obj.sheet.emotions.current_pad.arousal = new_a
            agent_obj.sheet.emotions.current_pad.dominance = new_d
            agent_obj.sheet.emotions.active_emotion_label = preset.emotion_label

        if preset.autonomy_unlocked:
            agent_obj.autonomy_unlocked = True

        return {
            "success": True,
            "agent_name": agent_name,
            "preset_applied": preset.id,
            "title": preset.title,
            "injected_counts": injected_counts,
            "new_pad": npc_dict["pad"],
            "active_emotion_label": preset.emotion_label,
            "autonomy_unlocked": agent_obj.autonomy_unlocked,
            "status_message": f"✔ Sembrado cognitivo '{preset.title}' inyectado con éxito en {agent_name}."
        }

    @classmethod
    def apply_custom_injection(cls, agent_name: str, agent_obj: Any,
                               npc_dict: Dict[str, Any], custom_data: Dict[str, Any],
                               current_tick: int = 0) -> Dict[str, Any]:
        """Aplica una inyección de memoria a medida (texto libre o listas estructuradas)."""
        cortex: Optional[VanguardCognitiveCortex] = getattr(agent_obj.memory, "cortex", None)
        if not cortex:
            raise ValueError(f"El agente '{agent_name}' no posee un Córtex Cognitivo de Vanguardia.")

        injected = {"events": 0, "reflections": 0, "facts": 0, "core_patches": 0, "relations": 0}

        # 1. Texto narrativo libre si se provee
        narrative = custom_data.get("narrative_biography", "").strip()
        if narrative:
            cortex.record_event(
                event_text=f"Vivencia biográfica fundamental: {narrative}",
                tick=current_tick - 100,
                importance=0.92,
                valence=custom_data.get("valence", 0.0),
                entities=[agent_name.lower(), "aventurero"],
                provenance="direct_experience"
            )
            injected["events"] += 1
            # Añadir también a la memoria central persona
            cortex.core_memory.append("persona", f"- [Memoria Asimilada]: {narrative[:180]}")
            injected["core_patches"] += 1

        # 2. Eventos adicionales
        for ev_text in custom_data.get("events", []):
            if isinstance(ev_text, str) and ev_text.strip():
                cortex.record_event(
                    event_text=ev_text.strip(),
                    tick=current_tick - 30,
                    importance=0.85,
                    valence=0.0,
                    entities=[agent_name.lower()]
                )
                injected["events"] += 1
            elif isinstance(ev_text, dict) and ev_text.get("content"):
                cortex.record_event(
                    event_text=ev_text["content"],
                    tick=current_tick - 30,
                    importance=ev_text.get("importance", 0.85),
                    valence=ev_text.get("valence", 0.0),
                    entities=ev_text.get("entities", [agent_name.lower()])
                )
                injected["events"] += 1

        # 3. Reflexiones adicionales
        for ref_text in custom_data.get("reflections", []):
            if isinstance(ref_text, str) and ref_text.strip():
                cortex.record_reflection(
                    insight=ref_text.strip(),
                    tick=current_tick - 20,
                    inductive_basis=["experiencia_acelerada"],
                    valence=0.3,
                    importance=0.90
                )
                injected["reflections"] += 1

        # 4. Hechos bi-temporales
        for f in custom_data.get("facts", []):
            if isinstance(f, dict) and f.get("subject") and f.get("predicate"):
                cortex.bi_temporal.assert_fact(
                    subject=f["subject"],
                    predicate=f["predicate"],
                    object_value=f.get("object", f.get("object_value", "")),
                    tick=current_tick,
                    source_type="custom_injection",
                    confidence=float(f.get("confidence", 0.95))
                )
                injected["facts"] += 1

        # 5. Modificadores de afinidad hacia el jugador
        player_affinity = custom_data.get("player_affinity") # 'friend', 'enemy', 'suspicious', 'debtor'
        if player_affinity:
            if player_affinity == "friend":
                cortex.add_entity_relation(agent_name, "aventurero", "ALLIED_WITH", weight=0.9, sentiment=+0.8, tick=current_tick, notes="Amigo íntimo y de confianza")
                cortex.core_memory.append("human", "- [Afinidad]: Considera al Aventurero un amigo honorable y digno de amparo.")
            elif player_affinity == "enemy":
                cortex.add_entity_relation(agent_name, "aventurero", "DISLIKES", weight=0.95, sentiment=-0.85, tick=current_tick, notes="Enemigo jurado tras afrentas previas")
                cortex.core_memory.append("human", "- [Afinidad]: Desconfía profundamente del Aventurero; frialdad absoluta y hostilidad contenida.")
            elif player_affinity == "suspicious":
                cortex.add_entity_relation(agent_name, "aventurero", "SUSPECTS", weight=0.85, sentiment=-0.4, tick=current_tick, notes="Sospecha de intenciones ocultas")
                cortex.core_memory.append("human", "- [Afinidad]: Vigilar de cerca al Aventurero; no revelar secretos ni aceptar palabras sin pruebas.")
            injected["relations"] += 1

        # 6. Ajustes PAD
        if "pad_delta" in custom_data:
            p_d = custom_data["pad_delta"]
            cur_pad = npc_dict.get("pad", {"pleasure": 0.2, "arousal": 0.3, "dominance": 0.4})
            new_p = max(-1.0, min(1.0, cur_pad.get("pleasure", 0.0) + p_d.get("pleasure", 0.0)))
            new_a = max(0.0, min(1.0, cur_pad.get("arousal", 0.0) + p_d.get("arousal", 0.0)))
            new_d = max(-1.0, min(1.0, cur_pad.get("dominance", 0.0) + p_d.get("dominance", 0.0)))
            npc_dict["pad"] = {"pleasure": round(new_p, 2), "arousal": round(new_a, 2), "dominance": round(new_d, 2)}
            if hasattr(agent_obj, "sheet") and hasattr(agent_obj.sheet, "emotions"):
                agent_obj.sheet.emotions.current_pad.pleasure = new_p
                agent_obj.sheet.emotions.current_pad.arousal = new_a
                agent_obj.sheet.emotions.current_pad.dominance = new_d
                if custom_data.get("emotion_label"):
                    agent_obj.sheet.emotions.active_emotion_label = custom_data["emotion_label"]

        if custom_data.get("unlock_autonomy"):
            agent_obj.autonomy_unlocked = True

        return {
            "success": True,
            "agent_name": agent_name,
            "injection_type": "custom",
            "injected_counts": injected,
            "new_pad": npc_dict.get("pad"),
            "autonomy_unlocked": getattr(agent_obj, "autonomy_unlocked", False),
            "status_message": f"✔ Inyección personalizada aplicada en {agent_name} ({sum(injected.values())} modificaciones)."
        }
