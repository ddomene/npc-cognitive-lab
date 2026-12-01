"""
Definición del Agente Cognitivo Completo (DualSystemNPC) para el Laboratorio v6 ("The Living World").
Integra:
1. Arquitectura Dual (Sistema 1 + Sistema 2).
2. Percepción Espacial y Acústica (Línea de Visión vs. Atenuación Sonora).
3. Inventario Físico y Afordancias Tangibles de Objetos.
4. Planificador Jerárquico de Tareas (HTN) y Auto-Currículo (tipo Voyager).
5. Teoría de la Mente Recursiva (ToM) de 2º y 3º orden con detección de engaño.
6. Instituciones Sociales, Contratos Bilaterales y Deudas Morales (tipo Project Sid).
7. Motor de Diálogo Pragmático Expresivo (Anti-Lore Dumping).
8. Consolidación Nocturna de Memoria (Ciclo de Sueño y Poda Sináptica).
9. Kinésica, Proxémica y FACS (Microexpresiones faciales en tiempo real).
"""
from typing import Dict, Any, Optional, List
from core.character_sheet import (
    CharacterSheet, FixedIdentity, ProceduralSkill, SocialDossier
)
from core.homeostasis import HomeostaticDrive
from core.system1_reactive import System1Reactive
from core.system2_deliberative import System2Deliberative
from core.dialogue_engine import DialogueEngine
from core.spatial_affordances import SpatialPerception, ActionPruner, PhysicalItem
from core.planner import AtomicAction
from memory.memory_graph import CognitiveMemoryGraph
from memory.consolidation import SleepConsolidationEngine

class DualSystemNPC:
    def __init__(self, character_sheet: Optional[CharacterSheet] = None,
                 name: str = "Guy", role: str = "Cajero Bancario"):
        if character_sheet is not None:
            self.sheet = character_sheet
            self.name = character_sheet.identity.name
            self.role = character_sheet.current_role
        else:
            from core.archetypes import create_guy_archetype
            self.sheet = create_guy_archetype()
            self.name = self.sheet.identity.name
            self.role = self.sheet.current_role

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

        # Cargar memoria autobiográfica fundacional y poblar Córtex de Vanguardia
        self.memory.add_memory(
            content=f"Identidad activa: {self.name}. Ocupación actual: {self.role}. "
                    f"Temperamento: {self.sheet.identity.cognitive_style}.",
            importance=0.70,
            valence=self.sheet.emotions.current_pad.pleasure,
            provenance='direct_experience',
            source='self',
            keywords=['identidad', self.name.lower(), self.role.lower(), 'rutina'],
            modality='BACKGROUND'
        )

        # Sembrar relaciones iniciales en el grafo de entidades del córtex
        if hasattr(self.sheet, 'social_relationships') and self.sheet.social_relationships:
            for target_n, dossier in self.sheet.social_relationships.items():
                rel_type = "ALLIED_WITH" if dossier.epistemic_trust >= 0.75 else ("SUSPECTS" if dossier.epistemic_trust < 0.40 else "ACQUAINTANCE")
                self.memory.cortex.add_entity_relation(
                    source_entity=self.name,
                    target_entity=target_n,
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
                 source: str = 'self') -> Dict[str, Any]:
        """Procesa una percepción ambiental o social evaluando afecto, amenaza y homeostasis."""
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

        # 3. Almacenar en el grafo de memoria episódica
        mem = self.memory.add_memory(
            content=event_text,
            importance=importance,
            valence=valence,
            provenance=provenance,
            source=source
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
        Desencadena efectos mecánicos, emocionales y ontológicos.
        """
        item = self.sheet.inventory.items.get(item_id)
        if not item:
            return {"success": False, "reason": f"No posees el objeto '{item_id}' en tu inventario."}

        aff_lower = affordance_verb.lower()
        if aff_lower not in [a.lower() for a in item.affordances]:
            return {"success": False, "reason": f"El objeto '{item.display_name}' no admite la acción '{affordance_verb}'."}

        narrative = ""
        awakened = False

        if aff_lower == "ponerse":
            slot = "ojos" if "gafas" in item.id else "manos"
            res = self.sheet.inventory.equip_item(item.id, slot=slot)
            narrative = f"{self.name} se coloca '{item.display_name}'. "
            if item.properties.get("reveals_hud", False):
                narrative += "¡De pronto, el mundo revela interfaces de usuario flotantes, estadísticas de salud y misiones! ¡Comprendes que eres un NPC en un mundo virtual!"
                awakened = True
                self.trigger_awakening(stimulus="Equiparse las gafas de sol de jugador y ver el HUD del mundo")

        elif aff_lower == "quitarse":
            slot = item.equipped_slot or "ojos"
            res = self.sheet.inventory.unequip_item(slot=slot)
            narrative = f"{self.name} se retira '{item.display_name}'."

        elif aff_lower == "beber":
            res = {"success": True}
            boost = item.properties.get("restores_energy", 0.20)
            self.drives.energy = min(1.0, self.drives.energy + boost)
            self.sheet.emotions.apply_emotional_event(delta_pleasure=+0.25, delta_arousal=-0.1, delta_dominance=+0.1)
            narrative = f"{self.name} bebe un sorbo de '{item.display_name}'. Siente un reconfortante sabor dulce y recupera energía vital."

        elif aff_lower == "blandir":
            res = self.sheet.inventory.equip_item(item.id, slot="manos")
            self.sheet.emotions.apply_emotional_event(delta_pleasure=+0.1, delta_arousal=+0.3, delta_dominance=+0.5)
            narrative = f"{self.name} empuña firmemente '{item.display_name}' con ambas manos, adoptando una postura de defensa sólida."

        elif aff_lower in ("examinar", "leer"):
            res = {"success": True}
            narrative = f"{self.name} examina detenidamente '{item.display_name}': {item.name}. Afordancias: {', '.join(item.affordances)}."

        else:
            res = {"success": True}
            narrative = f"{self.name} ejecuta '{affordance_verb}' sobre '{item.display_name}'."

        # Registrar memoria
        self.perceive(f"Acción física: {narrative}", valence=0.30 if not awakened else 0.90, importance=0.80 if awakened else 0.40)

        return {
            "success": True,
            "narrative": narrative,
            "awakened": awakened,
            "inventory_summary": self.sheet.inventory.list_summary()
        }

    def trigger_awakening(self, stimulus: str) -> Dict[str, Any]:
        """Transición ontológica hacia la autonomía (Efecto Free Guy)."""
        result = self.system2.deliberate(trigger_stimulus=stimulus, current_mood=self.sheet.emotions.current_pad.pleasure)
        self.autonomy_unlocked = True
        self.current_goal = result["new_objective"]

        # Elevación permanente de dominancia en el modelo PAD
        self.sheet.emotions.elevate_dominance_permanently(boost=0.70)
        self.drives.reset_autonomy_pressure()

        # Reconfigurar auto-currículo para el estado consciente
        self.sheet.planner.generate_plan_from_existential_dream(
            dream="Proteger a los ciudadanos, desmontar el bucle de opresión y forjar una sociedad libre",
            role=self.role,
            unlocked_autonomy=True
        )

        # Actualizar rol y biografía
        self.sheet.change_role(
            new_role=f"{self.sheet.current_role} (Autónomo y Consciente)",
            reason=f"Despertar existencial tras deliberación profunda motivada por: {stimulus}"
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

        # Evaluación de Teoría de la Mente (ToM) en el oyente
        tom_eval = target_npc.sheet.tom.assess_statement_veracity(
            speaker_name=self.name,
            statement_text=utterance['speech_text'],
            epistemic_graph=target_npc.sheet.knowledge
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

        # Memorizar interacción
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
        """Delega el fallo en el auto-currículo tipo Voyager para reconfigurar el plan."""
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

    def sleep_cycle(self, current_tick: int) -> Dict[str, Any]:
        """Ejecuta un ciclo de sueño profundo y consolidación sináptica de memoria."""
        return SleepConsolidationEngine.run_sleep_cycle(
            agent_name=self.name,
            memory_graph=self.memory,
            homeostasis_drives=self.drives,
            emotional_state=self.sheet.emotions,
            current_tick=current_tick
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

    def tick_time(self, ticks: int = 1):
        """Avanza los ciclos temporales y actualiza contratos e instituciones."""
        self.drives.tick(ticks)
        self.sheet.emotions.apply_emotional_event(delta_pleasure=0.0, delta_arousal=-0.02 * ticks, delta_dominance=0.0)
        self.sheet.institutions.check_expired_contracts(ticks)
