"""
Módulo de Hoja de Personaje (CharacterSheet) y Grafo Epistémico.
Modela identidad fija, psique profunda (sueños, miedos, fobias),
estado afectivo PAD, rol dinámico, habilidades procedimentales (tipo Voyager),
red relacional social, inventario tangible, auto-currículo (HTN),
teoría de la mente recursiva (ToM) e instituciones sociales/contratos.
"""
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import time
from core.emotions import EmotionalState, PADCoordinates
from core.psyche import PsycheProfile, PhobiaTrigger
from core.spatial_affordances import Inventory, PhysicalItem
from core.planner import AutoCurriculum
from core.theory_of_mind import TheoryOfMindEngine
from core.social_institutions import SocialInstitutionsManager

@dataclass
class FixedIdentity:
    """Atributos fijos e invariables de la identidad del NPC."""
    name: str
    age: int
    gender: str
    cognitive_style: str  # Ej: 'Metódico y escéptico', 'Intuitivo y curioso', 'Dogmático y estructurado'
    core_values: List[str] = field(default_factory=list)

@dataclass
class RoleHistoryEntry:
    """Registro biográfico de un cambio de rol u ocupación."""
    previous_role: str
    new_role: str
    reason: str
    timestamp: float = field(default_factory=time.time)

@dataclass
class KnowledgeNode:
    """Nodo en el Grafo Epistémico: concepto o aprendizaje con procedencia rigurosa."""
    id: str
    topic: str
    insight: str
    provenance_type: str  # 'literature' (libro/manual), 'mentor' (enseñanza), 'empirical' (ensayo/error), 'social' (rumor)
    source_details: Dict[str, Any]  # Título de libro, autor, nombre de mentor, etc.
    confidence: float  # Certeza epistémica (0.0 a 1.0)
    tags: List[str] = field(default_factory=list)
    timestamp: float = field(default_factory=time.time)

@dataclass
class ProceduralSkill:
    """Habilidad procedimental (estilo Voyager): protocolo de acción y maestría cualitativa."""
    name: str
    description: str
    steps: List[str]  # Pasos secuenciales de ejecución
    prerequisites: List[str]  # Requisitos de herramientas o conocimientos
    mastery_narrative: str  # Historia de práctica, aciertos y fallos superados
    creative_variants: List[str] = field(default_factory=list)  # Adaptaciones ante contingencias

@dataclass
class SocialDossier:
    """Dossier de relación interpersonal y juicio moral/epistémico."""
    target_name: str
    relationship: str  # Ej: 'Mentor respetado', 'Ex-compañero', 'Desconocido sospechoso'
    sentiment: str  # Ej: 'Afecto y lealtad', 'Desconfianza prudente', 'Curiosidad mutua'
    epistemic_trust: float  # Fiabilidad atribuida a sus palabras (0.0 a 1.0)
    shared_history: List[str] = field(default_factory=list)

class KnowledgeGraph:
    """Grafo de conocimiento semántico y epistémico del NPC."""
    def __init__(self, owner_name: str):
        self.owner_name = owner_name
        self.nodes: Dict[str, KnowledgeNode] = {}
        self.books_read: List[Dict[str, Any]] = []

    def add_knowledge(self, topic: str, insight: str, provenance_type: str,
                      source_details: Dict[str, Any], confidence: float = 0.9,
                      tags: Optional[List[str]] = None) -> KnowledgeNode:
        k_id = f"k_{len(self.nodes) + 1}_{topic.replace(' ', '_').lower()[:15]}"
        node = KnowledgeNode(
            id=k_id,
            topic=topic,
            insight=insight,
            provenance_type=provenance_type,
            source_details=source_details,
            confidence=confidence,
            tags=tags or [w.lower() for w in topic.split() if len(w) > 3]
        )
        self.nodes[k_id] = node
        return node

    def record_book_read(self, title: str, author: str, topic: str, key_insights: List[str]):
        if not any(b.get("title") == title for b in self.books_read):
            self.books_read.append({
                "title": title,
                "author": author,
                "topic": topic,
                "insights_count": len(key_insights),
                "date": time.strftime("%Y-%m-%d %H:%M")
            })
            if len(self.books_read) > 200:
                self.books_read = self.books_read[-200:]
        for ins in key_insights:
            self.add_knowledge(
                topic=topic,
                insight=ins,
                provenance_type='literature',
                source_details={"title": title, "author": author, "medium": "book"},
                confidence=0.95,
                tags=[topic.lower(), 'literatura', author.lower()]
            )

    def search_knowledge(self, query: str) -> List[KnowledgeNode]:
        q_words = set(query.lower().split())
        matched = []
        for node in self.nodes.values():
            node_text = (node.topic + " " + node.insight + " " + " ".join(node.tags)).lower()
            if any(w in node_text for w in q_words):
                matched.append(node)
        return matched

class CharacterSheet:
    """Hoja de Personaje integral con dimensiones ontológicas, cognitivas y sociales."""
    def __init__(self, fixed_identity: FixedIdentity, initial_role: str,
                 psyche: Optional[PsycheProfile] = None,
                 initial_pad: Optional[PADCoordinates] = None):
        self.identity = fixed_identity
        self.current_role = initial_role
        self.role_history: List[RoleHistoryEntry] = []
        self.knowledge = KnowledgeGraph(owner_name=fixed_identity.name)
        self.skills: Dict[str, ProceduralSkill] = {}
        self.social_dossiers: Dict[str, SocialDossier] = {}
        self.psyche = psyche or PsycheProfile()

        base_pad = initial_pad or PADCoordinates(pleasure=0.0, arousal=0.2, dominance=-0.4)
        self.emotions = EmotionalState(baseline_pad=base_pad, current_pad=PADCoordinates(base_pad.pleasure, base_pad.arousal, base_pad.dominance))

        # Subsistemas cognitivos avanzados integrados
        self.inventory = Inventory(owner_name=fixed_identity.name)
        self.planner = AutoCurriculum(agent_name=fixed_identity.name)
        self.tom = TheoryOfMindEngine(owner_name=fixed_identity.name)
        self.institutions = SocialInstitutionsManager(agent_name=fixed_identity.name)

    def change_role(self, new_role: str, reason: str):
        entry = RoleHistoryEntry(previous_role=self.current_role, new_role=new_role, reason=reason)
        self.role_history.append(entry)
        if len(self.role_history) > 100:
            self.role_history = self.role_history[-100:]
        self.current_role = new_role

    def add_skill(self, skill: ProceduralSkill):
        self.skills[skill.name.lower()] = skill

    def add_social_relationship(self, dossier: SocialDossier):
        self.social_dossiers[dossier.target_name.lower()] = dossier

    def get_social_dossier(self, target_name: str) -> SocialDossier:
        name_key = target_name.lower()
        if name_key not in self.social_dossiers:
            self.social_dossiers[name_key] = SocialDossier(
                target_name=target_name,
                relationship="Conocido superficial o transeúnte",
                sentiment="Neutralidad cotidiana",
                epistemic_trust=0.50
            )
        return self.social_dossiers[name_key]
