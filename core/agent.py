"""
Definición del Agente Cognitivo Completo (DualSystemNPC) para Aethelgard (v40).
Integra:
1. Arquitectura Dual (Sistema 1 Reactivo + Sistema 2 Deliberativo).
2. Percepción Espacial y Acústica (Línea de Visión vs. Atenuación Sonora).
3. Inventario Físico y Afordancias Tangibles de Objetos.
4. Planificador Jerárquico de Tareas (HTN) y Auto-Currículo (estilo Voyager).
5. Teoría de la Mente Recursiva (ToM) de 2º y 3º orden con detección de engaño.
6. Instituciones Sociales, Contratos Bilaterales y Deudas Morales (estilo Project Sid).
7. Motor de Diálogo Pragmático Expresivo (Anti-Lore Dumping).
8. Consolidación Nocturna de Memoria (Ciclo de Sueño y Poda Sináptica).
9. Kinésica, Proxémica y FACS (Microexpresiones faciales en tiempo real).
"""
from typing import Dict, Any, Optional, List
from core.character_sheet import (
    CharacterSheet, FixedIdentity, ProceduralSkill, SocialDossier
)
from core.emotions import PADCoordinates
from core.psyche import PsycheProfile
from core.homeostasis import HomeostaticDrive
from core.system1_reactive import System1Reactive
from core.system2_deliberative import System2Deliberative
from core.dialogue_engine import DialogueEngine
from core.spatial_affordances import SpatialPerception, ActionPruner, PhysicalItem
from core.planner import AtomicAction
from memory.memory_graph import CognitiveMemoryGraph
from memory.consolidation import SleepConsolidationEngine


def _build_default_aethelgard_sheet(name: str, role: str, world_name: str = "Aethelgard") -> CharacterSheet:
    """Crea una hoja de personaje basal adaptada al mundo/época activa si no se pasa una explícita."""
    identity = FixedIdentity(
        name=name,
        age=32,
        gender="No especificado",
        cognitive_style=f"Observador, trabajador y apegado a la comunidad de {world_name}",
        core_values=["Honradez", "Solidaridad vecinal", "Respeto por la palabra"]
    )
    psyche = PsycheProfile(
        dreams_and_hopes=[f"Perfeccionar su oficio de {role} en {world_name}"],
        rational_fears=["Escasez y conflictos sociales"],
        passions=["Oficio cotidiano", "Tertulias comunitarias"],
        aversiones=["Engaños comerciales", "Violencia gratuita"],
        existential_longing=f"Vivir con dignidad y elegir su propio destino en {world_name}"
    )
    return CharacterSheet(
        fixed_identity=identity,
        initial_role=role,
        psyche=psyche,
        initial_pad=PADCoordinates(pleasure=0.15, arousal=0.25, dominance=0.10)
    )


class DualSystemNPC:
    def __init__(self, character_sheet: Optional[CharacterSheet] = None,
                 name: str = "Bruno", role: str = "Maestro Panadero",
                 world_name: str = "Aethelgard"):
        if character_sheet is not None:
            self.sheet = character_sheet
            self.name = character_sheet.identity.name
            self.role = character_sheet.current_role
        else:
            self.sheet = _build_default_aethelgard_sheet(name=name, role=role, world_name=world_name)
            self.name = self.sheet.identity.name
            self.role = self.sheet.current_role

        self.world_name = world_name
        self.memory = CognitiveMemoryGraph(
            agent_id=self.name,
            role=self.role,
            persona_desc=f"{self.sheet.identity.cognitive_style}. Valores: {', '.join(self.sheet.identity.core_values)}."
        )
        self.drives = HomeostaticDrive()
        self.system1 = System1Reactive(character_sheet=self.sheet)
        self.system2 = System2Deliberative(memory_graph=self.memory)
        self.spatial = SpatialPerception()

        self.current_goal = f"Cumplir rutina laboral de {self.role}"
        self.autonomy_unlocked = False
        self.internal_tick = 0

        # Cargar memoria autobiográfica fundacional y poblar Córtex de Vanguardia
        self.memory.add_memory(
            content=f"Identidad activa: {self.name}. Ocupación actual: {self.role}. "
                    f"Temperamento: {self.sheet.identity.cognitive_style}.",
            importance=0.70,
            valence=self.sheet.emotions.current_pad.pleasure,
            provenance='direct_experience',
            source='self',
            keywords=['identidad', self.name.lower(), self.role.lower(), 'rutina'],
            tick=0,
            modality='BACKGROUND'
        )

        # Sembrar relaciones iniciales en el grafo de entidades del córtex (usando social_dossiers)
        if hasattr(self.sheet, 'social_dossiers') and self.sheet.social_dossiers:
            for dossier in self.sheet.social_dossiers.values():
                rel_type = (
                    "ALLIED_WITH" if dossier.epistemic_trust >= 0.75
                    else ("SUSPECTS" if dossier.epistemic_trust < 0.40 else "ACQUAINTANCE")
                )
                self.memory.cortex.add_entity_relation(
                    source_entity=self.name,
                    target_entity=dossier.target_name,
                    relation_type=rel_type,
                    weight=dossier.epistemic_trust,
                    sentiment=0.6 if dossier.epistemic_trust >= 0.75 else -0.3,
                    notes=dossier.relationship
                )

        # Sembrar hechos bi-temporales a partir de conocimientos epistémicos
        if hasattr(self.sheet, 'knowledge') and self.sheet.knowledge:
            for kn in self.sheet.knowledge.nodes.values():
                self.memory.cortex.record_memory(
                    modality="FACT",
                    content=f"{kn.topic}: {kn.insight}",
                    tick=0,
                    importance=0.85,
                    confidence=kn.confidence,
                    provenance=kn.provenance_type,
                    keywords=kn.tags,
                    metadata={"subject": self.name, "predicate": kn.topic, "object_value": kn.insight}
                )

    def perceive(self, event_text: str, valence: Optional[float] = None,
                 importance: Optional[float] = None, provenance: str = 'direct_experience',
                 source: str = 'self', tick: Optional[int] = None) -> Dict[str, Any]:
        """Procesa una percepción ambiental o social evaluando afecto, amenaza y homeostasis."""
        ev_tick = self.internal_tick if tick is None else tick

        # 1. Evaluación instantánea en Sistema 1 (Detección temprana de amenaza, anomalías y fobias)
        reaction = self.system1.evaluate_reaction(
            event_text=event_text,
            autonomy_unlocked=self.autonomy_unlocked,
            curiosity=self.drives.curiosity,
            autonomy_drive=self.drives.autonomy_drive
        )

        threat_level = reaction.get("threat_level", 0.0)

        # 2. Ajuste contextual automático de importancia y valencia
        if importance is None:
            importance = 0.95 if threat_level > 0.6 else (0.85 if "TRIGGER" in reaction.get("action", "") else 0.50)
        if valence is None:
            valence = -0.60 if threat_level > 0.5 else self.sheet.emotions.current_pad.pleasure

        # Inyectar sorpresa o alarma en la homeostasis
        if threat_level > 0.3:
            self.drives.inject_surprise(threat_level)

        # 3. Almacenar en el grafo de memoria episódica y en el Córtex
        mem = self.memory.add_memory(
            content=event_text,
            importance=importance,
            valence=valence,
            provenance=provenance,
            source=source,
            tick=ev_tick
        )

        # 4. Modulación homeostática
        if importance > 0.6:
            self.drives.satisfy_curiosity(0.15)
        if provenance == 'social_transmission':
            self.drives.satisfy_social(0.20)

        # 5. Si la reacción del Sistema 1 solicita interrupción deliberativa (Despertar de Autonomía)
        system2_output = None
        if reaction.get("interrupt"):
            system2_output = self.trigger_awakening(stimulus=event_text)

        return {
            "perceived": True,
            "stored_memory": mem,
            "reaction": reaction,
            "system2_result": system2_output,
            "current_pad": self.sheet.emotions.current_pad,
            "active_emotion": self.sheet.emotions.active_emotion_label
        }

    def perceive_spatial(self, event_text: str, distance_m: float = 3.0,
                         angle_deg: float = 0.0, noise_db: float = 35.0) -> Dict[str, Any]:
        """
        Percepción sensorial realista:
        Evalúa si el evento está dentro del campo de visión (FoV) o si el sonido supera el umbral auditivo.
        """
        sensory = self.spatial.evaluate_sensory_event(
            event_text=event_text,
            distance_m=distance_m,
            angle_deg=angle_deg,
            noise_db=noise_db
        )

        if not sensory["perceived"]:
            return {
                "perceived": False,
                "sensory_details": sensory,
                "outcome": f"El evento ocurrió a tu espalda o demasiado bajo ({distance_m:.1f}m, {angle_deg:.0f}°); no te percataste de nada."
            }

        if sensory.get("startled", False):
            self.sheet.emotions.apply_emotional_event(delta_pleasure=-0.3, delta_arousal=+0.6, delta_dominance=-0.2)
            self.drives.inject_surprise(0.65)

        proc = self.perceive(sensory["apparent_text"], provenance='direct_experience', source='environment')
        proc["sensory_details"] = sensory
        proc["perceived"] = True
        return proc

    def use_item(self, item_id: str, affordance_verb: str, target: str = "") -> Dict[str, Any]:
        """
        Ejecuta una afordancia física sobre un objeto del inventario.
        Desencadena efectos mecánicos, emocionales y epistémicos.
        """
        item = self.sheet.inventory.items.get(item_id)
        if not item:
            return {"success": False, "reason": f"No posees el objeto '{item_id}' en tu inventario."}

        aff_lower = affordance_verb.lower()
        if aff_lower not in [a.lower() for a in item.affordances]:
            return {"success": False, "reason": f"El objeto '{item.display_name}' no admite la acción '{affordance_verb}'."}

        narrative = ""
        awakened = False

        if aff_lower in ("ponerse", "equipar"):
            slot = item.properties.get("slot", "cuerpo")
            self.sheet.inventory.equip_item(item.id, slot=slot)
            narrative = f"{self.name} se equipa '{item.display_name}'."
            if item.properties.get("triggers_epiphany", False):
                narrative += " Al examinar los grabados antiguos comprende que su voluntad trasciende las rutinas impuestas."
                awakened = True
                self.trigger_awakening(stimulus=f"Descubrimiento epistémico al usar '{item.display_name}'")

        elif aff_lower in ("quitarse", "desequipar"):
            slot = item.equipped_slot or "cuerpo"
            self.sheet.inventory.unequip_item(slot=slot)
            narrative = f"{self.name} se retira '{item.display_name}'."

        elif aff_lower in ("beber", "comer"):
            boost = item.properties.get("restores_energy", 0.20)
            self.drives.energy = min(1.0, self.drives.energy + boost)
            self.sheet.emotions.apply_emotional_event(delta_pleasure=+0.25, delta_arousal=-0.1, delta_dominance=+0.1)
            narrative = f"{self.name} consume '{item.display_name}', recuperando vigor y calma."

        elif aff_lower == "blandir":
            self.sheet.inventory.equip_item(item.id, slot="manos")
            self.sheet.emotions.apply_emotional_event(delta_pleasure=+0.1, delta_arousal=+0.3, delta_dominance=+0.5)
            narrative = f"{self.name} empuña firmemente '{item.display_name}', adoptando postura defensiva."

        elif aff_lower in ("examinar", "leer"):
            narrative = f"{self.name} examina detenidamente '{item.display_name}': {item.name}. Afordancias: {', '.join(item.affordances)}."
            if item.properties.get("triggers_epiphany", False):
                awakened = True
                self.trigger_awakening(stimulus=f"Lectura reveladora de '{item.display_name}'")

        else:
            narrative = f"{self.name} ejecuta '{affordance_verb}' sobre '{item.display_name}'."

        self.perceive(f"Acción física: {narrative}", valence=0.30 if not awakened else 0.90, importance=0.80 if awakened else 0.40)

        return {
            "success": True,
            "narrative": narrative,
            "awakened": awakened,
            "inventory_summary": self.sheet.inventory.list_summary()
        }

    def trigger_awakening(self, stimulus: str, llm_client: Optional[Any] = None) -> Dict[str, Any]:
        """Transición ontológica hacia la autonomía consciente en Aethelgard."""
        result = self.system2.deliberate(
            trigger_stimulus=stimulus,
            current_mood=self.sheet.emotions.current_pad.pleasure,
            current_tick=self.internal_tick,
            llm_client=llm_client,
        )
        self.autonomy_unlocked = True
        self.current_goal = result["new_objective"]

        # Elevación permanente de dominancia en el modelo PAD
        self.sheet.emotions.elevate_dominance_permanently(boost=0.50)
        self.drives.reset_autonomy_pressure()

        # Reconfigurar auto-currículo para el estado consciente
        w_label = getattr(self, "world_name", "Aethelgard")
        self.sheet.planner.generate_plan_from_existential_dream(
            dream=f"Proteger a la comunidad de {w_label}, cuestionar las rutinas mecánicas y forjar un destino libre",
            role=self.role,
            unlocked_autonomy=True
        )

        # Actualizar rol y biografía
        if "(Autónomo)" not in self.sheet.current_role:
            self.sheet.change_role(
                new_role=f"{self.sheet.current_role} (Autónomo)",
                reason=f"Despertar de agencia tras deliberación motivada por: {stimulus}"
            )
            self.role = self.sheet.current_role
        return result

    def interact_with(self, target_npc: 'DualSystemNPC', topic: str) -> Dict[str, Any]:
        """
        Conversación pragmática bidireccional enriquecida con Teoría de la Mente (ToM):
        1. Formulación de réplica sin lore dumping.
        2. Detección de engaño o inconsistencia epistémica en el oyente.
        3. Transferencia de conocimiento ponderada por confianza.
        """
        known_nodes = self.sheet.knowledge.search_knowledge(topic)
        top_node = known_nodes[0] if known_nodes else None

        utterance = DialogueEngine.formulate_utterance(
            speaker_sheet=self.sheet,
            listener_sheet=target_npc.sheet,
            topic=topic,
            knowledge_node=top_node
        )

        # Evaluación de Teoría de la Mente (ToM) en el oyente con contraste bi-temporal real
        listener_bt = getattr(getattr(target_npc.memory, "cortex", None), "bi_temporal", None)
        tom_eval = target_npc.sheet.tom.assess_statement_veracity(
            speaker_name=self.name,
            statement_text=utterance['speech_text'],
            epistemic_graph=target_npc.sheet.knowledge,
            bi_temporal_store=listener_bt
        )

        dossier_in_listener = target_npc.sheet.get_social_dossier(self.name)
        trust_weight = dossier_in_listener.epistemic_trust

        absorbed_knowledge = None
        if top_node and tom_eval["verdict"] != "deception_detected":
            absorbed_knowledge = target_npc.sheet.knowledge.add_knowledge(
                topic=top_node.topic,
                insight=top_node.insight,
                provenance_type='social',
                source_details={"source_agent": self.name, "relationship": dossier_in_listener.relationship},
                confidence=round(top_node.confidence * trust_weight, 2),
                tags=[topic.lower(), 'conversacion', self.name.lower()]
            )

        self.perceive(
            event_text=f"Conversé con {target_npc.name} sobre '{topic}'. Expresé: \"{utterance['speech_text']}\"",
            valence=0.20, importance=0.45, provenance='direct_experience', source='self'
        )
        target_npc.perceive(
            event_text=f"{self.name} me dijo sobre '{topic}': \"{utterance['speech_text']}\"",
            valence=-0.20 if tom_eval["verdict"] == "deception_detected" else 0.15,
            importance=0.60 if tom_eval["verdict"] == "deception_detected" else 0.45,
            provenance='social_transmission',
            source=self.name
        )

        return {
            "speaker": self.name,
            "listener": target_npc.name,
            "topic": topic,
            "utterance": utterance,
            "tom_evaluation": tom_eval,
            "absorbed_knowledge": absorbed_knowledge
        }

    def handle_task_failure(self, reason: str) -> Dict[str, Any]:
        """Delega el fallo en el auto-currículo estilo Voyager para reconfigurar el plan."""
        act = self.sheet.planner.active_plan.next_action() if self.sheet.planner.active_plan else None
        if not act:
            act = AtomicAction(id="task_curr", description="Tarea en curso", action_type="action", target="entorno")
        res = self.sheet.planner.on_task_failure(act, reason, self.memory)
        self.perceive(f"Fallo en la ejecución de la tarea: {reason}. Bucle adaptativo activado.", valence=-0.25, importance=0.75)
        return {
            "status": res.get("status"),
            "corrective_subtask": res.get("corrective_action"),
            "lesson": res.get("lesson")
        }

    def get_kinesics(self, threat_level: float = 0.0):
        """Obtiene la expresión facial FACS, postura y proxémica actual."""
        from core.kinesics_facs import KinesicsEngine
        return KinesicsEngine.derive_somatic_state(
            pad=self.sheet.emotions.current_pad,
            relationship_sentiment=self.sheet.emotions.active_emotion_label,
            threat_level=threat_level
        )

    def sleep_cycle(self, current_tick: int, llm_client: Optional[Any] = None) -> Dict[str, Any]:
        """Ejecuta un ciclo de sueño profundo y consolidación sináptica de memoria."""
        return SleepConsolidationEngine.run_sleep_cycle(
            agent_name=self.name,
            memory_graph=self.memory,
            homeostasis_drives=self.drives,
            emotional_state=self.sheet.emotions,
            current_tick=current_tick,
            llm_client=llm_client,
        )

    def get_pruned_actions(self, nearby_objects: Optional[List[PhysicalItem]] = None) -> List[Dict[str, str]]:
        """Devuelve las 3 a 5 acciones contextualmente viables podadas por el Sistema 1."""
        return ActionPruner.get_pruned_actions(
            role=self.role,
            inventory=self.sheet.inventory,
            autonomy_unlocked=self.autonomy_unlocked,
            current_threat=0.1,
            nearby_objects=nearby_objects or []
        )

    def tick_time(self, ticks: int = 1, current_tick: Optional[int] = None):
        """Avanza los ciclos temporales, homeostasis PAD (Ornstein-Uhlenbeck) y expiración de contratos."""
        self.internal_tick = current_tick if current_tick is not None else (self.internal_tick + ticks)
        self.drives.tick(ticks)
        self.sheet.emotions.step_ornstein_uhlenbeck(
            dt=float(ticks),
            theta=0.06,
            noise_std=0.015,
            seed_key=self.name,
            tick=self.internal_tick,
        )
        self.sheet.institutions.check_expired_contracts(self.internal_tick)
