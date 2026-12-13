"""
Motor de Continuidad Generacional en 7 Capas, Instituciones como Memoria Externa
y Cultura Viva (`core/generational_continuity.py`) — v2 Bloque 2.

Implementa Parte II §§11–14 del documento *Motor para cualquier época e historia emergente entre generaciones*:
  - Distinción tajante entre HEREDAR (propiedad, recursos, deudas, reputación familiar, contactos,
    documentos/cuadernos físicos) y APRENDER (habilidades prácticas, interpretación de documentos,
    creencias personales y memoria episódica).
  - Variación generacional: un descendiente puede continuar el oficio, adaptarlo o abandonarlo.
  - 7 capas de continuidad tras el fallecimiento de un NPC:
    familiar, social, económica, institucional, cultural, científica/tecnológica e histórica.
  - Instituciones como memoria externa (talleres, escuelas, archivos, gremios) cuya disolución
    puede causar pérdida/olvido histórico real de conocimientos no replicados.
  - Cultura como práctica viva sujeta a transmisión y reinterpretación entre generaciones.
"""
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional, Tuple
import copy

from memory.skill_library import ExecutableSkill, SkillStep


@dataclass
class InheritedDocument:
    """Cuaderno, plano, receta o archivo físico que puede heredarse o custodiarse en una institución."""
    doc_id: str
    title: str
    author_npc: str
    created_tick: int
    content_summary: str
    skill_snapshot: Optional[Dict[str, Any]] = None     # Receta/técnica documentada (requiere estudio para aprenderla)
    tech_id: Optional[str] = None
    owner_npc: Optional[str] = None
    institution_id: Optional[str] = None
    studied_by: List[str] = field(default_factory=list)


@dataclass
class InstitutionalRecord:
    """Institución viva que actúa como memoria externa y sucesión de procedimientos."""
    institution_id: str
    name: str
    kind: str                                           # guild, school, archive, workshop, council, chamber, research_center
    location_id: str
    founded_tick: int = 0
    founder_npc: str = "Comunidad"
    status: str = "active"                              # active | dissolved
    dissolved_tick: Optional[int] = None
    leaders: List[str] = field(default_factory=list)
    members: List[str] = field(default_factory=list)
    stored_doc_ids: List[str] = field(default_factory=list)
    preserved_tech_ids: List[str] = field(default_factory=list)
    standards_and_rules: List[str] = field(default_factory=list)
    succession_rule: str = "senior_member"              # senior_member | elected | hereditary


@dataclass
class CulturalPractice:
    """Práctica cultural viva susceptible de transmisión y reinterpretación entre generaciones."""
    practice_id: str
    name: str
    origin_event_id: Optional[str]
    origin_tick: int
    original_meaning: str
    current_meaning: str
    region: str = "global"
    practitioners: List[str] = field(default_factory=list)
    reinterpretations: List[Dict[str, Any]] = field(default_factory=list)
    is_extinct: bool = False


class GenerationalContinuityEngine:
    """
    Orquesta qué sobrevive (y qué se pierde) cuando fallecen NPCs, cambian generaciones
    o se fundan/disuelven instituciones.
    """

    def __init__(self):
        self.institutions: Dict[str, InstitutionalRecord] = {}
        self.documents: Dict[str, InheritedDocument] = {}
        self.cultural_practices: Dict[str, CulturalPractice] = {}
        self.legacy_records: List[Dict[str, Any]] = []
        self.lost_knowledge_records: List[Dict[str, Any]] = []
        self.inherited_reputations: Dict[str, Dict[str, Any]] = {}   # family_name -> {score, notes}
        self._doc_counter: int = 0

    def initialize_from_era(self, era_package: Any, world_history: Optional[Any] = None,
                            calendar_year: int = 1200):
        """Crea las instituciones fundacionales definidas en el EraPackage activo."""
        for inst in getattr(era_package, "institutions", []) or []:
            iid = inst["id"]
            if iid not in self.institutions:
                self.institutions[iid] = InstitutionalRecord(
                    institution_id=iid,
                    name=inst["name"],
                    kind=inst.get("kind", "guild"),
                    location_id=inst.get("location_id", "world"),
                    founded_tick=0,
                    founder_npc=era_package.lexicon.get("settlement_name", "Comunidad"),
                )

    def register_institution(self, institution_id: str, name: str, kind: str,
                             location_id: str, founder_npc: str, tick: int,
                             members: Optional[List[str]] = None,
                             standards: Optional[List[str]] = None,
                             world_history: Optional[Any] = None,
                             calendar_year: int = 1200,
                             cause_event_ids: Optional[List[str]] = None) -> InstitutionalRecord:
        rec = InstitutionalRecord(
            institution_id=institution_id,
            name=name,
            kind=kind,
            location_id=location_id,
            founded_tick=tick,
            founder_npc=founder_npc,
            leaders=[founder_npc],
            members=list(dict.fromkeys([founder_npc] + list(members or []))),
            standards_and_rules=list(standards or []),
        )
        self.institutions[institution_id] = rec
        if world_history is not None:
            world_history.record_event(
                event_type="institution_change",
                tick=tick,
                calendar_year=calendar_year,
                location_id=location_id,
                region="global",
                action_summary=f"Se funda la institución '{name}' ({kind}) impulsada por {founder_npc}.",
                participants=rec.members,
                institutions=[institution_id],
                causes=cause_event_ids or [],
            )
        return rec

    def create_document_from_skill(self, author_npc: str, skill: ExecutableSkill, tick: int,
                                   owner_npc: Optional[str] = None,
                                   institution_id: Optional[str] = None,
                                   tech_id: Optional[str] = None) -> InheritedDocument:
        """Plasma una técnica o receta en un cuaderno/documento físico transmisible entre generaciones."""
        self._doc_counter += 1
        doc_id = f"doc_leg_{tick}_{self._doc_counter:04d}"
        doc = InheritedDocument(
            doc_id=doc_id,
            title=f"Cuaderno técnico de {skill.name} (por {author_npc})",
            author_npc=author_npc,
            created_tick=tick,
            content_summary=skill.description,
            skill_snapshot=asdict(skill),
            tech_id=tech_id,
            owner_npc=owner_npc or author_npc,
            institution_id=institution_id,
        )
        self.documents[doc_id] = doc
        if institution_id and institution_id in self.institutions:
            inst = self.institutions[institution_id]
            if doc_id not in inst.stored_doc_ids:
                inst.stored_doc_ids.append(doc_id)
            if tech_id and tech_id not in inst.preserved_tech_ids:
                inst.preserved_tech_ids.append(tech_id)
        return doc

    def deposit_document_in_institution(self, doc_id: str, institution_id: str) -> bool:
        doc = self.documents.get(doc_id)
        inst = self.institutions.get(institution_id)
        if not doc or not inst or inst.status != "active":
            return False
        doc.institution_id = institution_id
        if doc_id not in inst.stored_doc_ids:
            inst.stored_doc_ids.append(doc_id)
        if doc.tech_id and doc.tech_id not in inst.preserved_tech_ids:
            inst.preserved_tech_ids.append(doc.tech_id)
        return True

    def dissolve_institution(self, institution_id: str, tick: int, reason: str,
                             transfer_to_institution_id: Optional[str] = None,
                             world_history: Optional[Any] = None,
                             calendar_year: int = 1200) -> Dict[str, Any]:
        """
        Disuelve una institución. Si sus archivos no se transfieren a otra institución activa,
        los documentos custodiados se pierden históricamente (PDF 2 §13.3 y §14.3).
        """
        inst = self.institutions.get(institution_id)
        if not inst or inst.status != "active":
            return {"success": False, "error": "Institución no encontrada o ya disuelta."}
        inst.status = "dissolved"
        inst.dissolved_tick = tick
        lost_docs: List[str] = []
        transferred_docs: List[str] = []

        target_inst = self.institutions.get(transfer_to_institution_id) if transfer_to_institution_id else None
        for doc_id in list(inst.stored_doc_ids):
            doc = self.documents.get(doc_id)
            if not doc:
                continue
            if target_inst and target_inst.status == "active":
                doc.institution_id = target_inst.institution_id
                target_inst.stored_doc_ids.append(doc_id)
                transferred_docs.append(doc_id)
            else:
                doc.institution_id = None
                if not doc.owner_npc:
                    lost_docs.append(doc_id)
                    self.lost_knowledge_records.append({
                        "type": "institutional_archive_loss",
                        "doc_id": doc_id,
                        "title": doc.title,
                        "tech_id": doc.tech_id,
                        "lost_tick": tick,
                        "calendar_year": calendar_year,
                        "cause": f"Disolución de '{inst.name}' ({reason})",
                    })

        if world_history is not None:
            world_history.record_event(
                event_type="institution_change",
                tick=tick,
                calendar_year=calendar_year,
                location_id=inst.location_id,
                region="global",
                action_summary=(
                    f"La institución '{inst.name}' se disuelve ({reason}). "
                    f"Documentos transferidos: {len(transferred_docs)}; archivos perdidos: {len(lost_docs)}."
                ),
                participants=list(inst.members),
                institutions=[institution_id],
                metadata={"lost_doc_ids": lost_docs, "transferred_doc_ids": transferred_docs},
            )
        return {
            "success": True,
            "institution_id": institution_id,
            "lost_docs": lost_docs,
            "transferred_docs": transferred_docs,
        }

    def register_cultural_practice(self, practice_id: str, name: str, original_meaning: str,
                                   tick: int, region: str = "global",
                                   origin_event_id: Optional[str] = None,
                                   practitioners: Optional[List[str]] = None) -> CulturalPractice:
        pr = CulturalPractice(
            practice_id=practice_id,
            name=name,
            origin_event_id=origin_event_id,
            origin_tick=tick,
            original_meaning=original_meaning,
            current_meaning=original_meaning,
            region=region,
            practitioners=list(practitioners or []),
        )
        self.cultural_practices[practice_id] = pr
        return pr

    def reinterpret_practice(self, practice_id: str, new_meaning: str, generation: int,
                             tick: int, world_history: Optional[Any] = None,
                             calendar_year: int = 1200) -> bool:
        """Una tradición perdura entre generaciones pero su significado evoluciona (PDF 2 §14.4)."""
        pr = self.cultural_practices.get(practice_id)
        if not pr or pr.is_extinct:
            return False
        prev_meaning = pr.current_meaning
        pr.current_meaning = new_meaning
        pr.reinterpretations.append({
            "generation": generation,
            "tick": tick,
            "calendar_year": calendar_year,
            "previous_meaning": prev_meaning,
            "new_meaning": new_meaning,
        })
        if world_history is not None:
            world_history.record_event(
                event_type="cultural_shift",
                tick=tick,
                calendar_year=calendar_year,
                location_id=pr.region,
                region=pr.region,
                action_summary=f"La tradición '{pr.name}' se reinterpreta en la generación {generation}: pasa de '{prev_meaning}' a '{new_meaning}'.",
                causes=[pr.origin_event_id] if pr.origin_event_id else [],
                metadata={"practice_id": practice_id, "generation": generation},
            )
        return True

    def process_npc_death_legacy(self, world_server: Any, deceased_name: str,
                                 tick: int, cause_of_death: str = "vejez",
                                 transfer_silver: bool = True) -> Dict[str, Any]:
        """
        Ejecuta la continuidad en 7 capas al fallecer un NPC (PDF 2 §§12–13):
        - Hereda propiedades, saldo, deudas, reputación familiar, contactos y documentos físicos.
        - NO clona automáticamente habilidades prácticas ni creencias/memorias episódicas en los herederos.
        - Detecta pérdida de conocimiento si una técnica solo existía en la memoria individual del fallecido.
        """
        npc = world_server.npcs.get(deceased_name)
        if not npc:
            return {"success": False, "error": f"NPC '{deceased_name}' no encontrado."}

        kin = getattr(world_server, "kinship", None)
        bonds = getattr(world_server, "social_bonds", None)
        wh = getattr(world_server, "world_history", None)
        cal_year = world_server.chronos.calendar_year
        family_name = npc.get("family_name") or npc.get("family") or deceased_name.split()[-1]

        # 1. Identificar herederos vivos (hijos > cónyuge > hermanos) usando el grafo real de KinshipEngine
        heirs: List[str] = []
        if kin is not None:
            candidates: List[str] = list(kin.children_of.get(deceased_name, []))
            for ward in getattr(kin, "adopted_children_of", {}).get(deceased_name, []):
                if ward not in candidates:
                    candidates.append(ward)
            sp = kin.spouses.get(deceased_name)
            if sp:
                candidates.append(sp)
            # Hermanos (hijos de los mismos progenitores)
            for par in kin.parents_of.get(deceased_name, []):
                for sib in kin.children_of.get(par, []):
                    if sib != deceased_name and sib not in candidates:
                        candidates.append(sib)
            heirs = [
                h for h in candidates
                if h in world_server.npcs and h not in kin.deceased_npcs and world_server.npcs[h].get("alive", True)
            ]
            kin.deceased_npcs[deceased_name] = {
                "name": deceased_name,
                "death_tick": tick,
                "cause": cause_of_death,
                "age": npc.get("age", 60),
            }

        primary_heir = heirs[0] if heirs else None
        npc["alive"] = False
        npc["death_tick"] = tick

        # 2. Capa Económica: transferir saldo líquido y taller (NO habilidades)
        agent = world_server.active_agents.get(deceased_name)
        estate_silver = float(agent.sheet.inventory.silver_coins) if agent else 25.0
        inherited_workplace = npc.get("workplace_id")
        if transfer_silver and primary_heir and estate_silver > 0.0:
            heir_agent = world_server.active_agents.get(primary_heir)
            if heir_agent:
                heir_agent.sheet.inventory.silver_coins = round(heir_agent.sheet.inventory.silver_coins + estate_silver, 2)
            if agent:
                agent.sheet.inventory.silver_coins = 0.0

        # 3. Capa Documental vs. Conocimiento Individual (Heredar documentos != heredar skills)
        inherited_docs: List[str] = []
        lost_individual_skills: List[str] = []
        preserved_via_others_or_docs: List[str] = []

        for doc in self.documents.values():
            if doc.owner_npc == deceased_name:
                doc.owner_npc = primary_heir
                if primary_heir:
                    inherited_docs.append(doc.doc_id)

        if agent and getattr(agent.memory, "cortex", None) and getattr(agent.memory.cortex, "skill_library", None):
            for sid, sk in agent.memory.cortex.skill_library.skills.items():
                # ¿Existe otro NPC vivo con esta habilidad o un documento/institución que la preserve?
                other_knows = any(
                    (aname != deceased_name)
                    and world_server.npcs.get(aname, {}).get("alive", True)
                    and getattr(getattr(ag.memory, "cortex", None), "skill_library", None)
                    and sid in ag.memory.cortex.skill_library.skills
                    for aname, ag in world_server.active_agents.items()
                )
                doc_exists = any(
                    d.skill_snapshot and d.skill_snapshot.get("skill_id") == sid and (d.owner_npc or d.institution_id)
                    for d in self.documents.values()
                )
                if other_knows or doc_exists:
                    preserved_via_others_or_docs.append(sk.name)
                else:
                    lost_individual_skills.append(sk.name)
                    self.lost_knowledge_records.append({
                        "type": "individual_skill_lost_on_death",
                        "skill_id": sid,
                        "skill_name": sk.name,
                        "deceased_npc": deceased_name,
                        "lost_tick": tick,
                        "calendar_year": cal_year,
                        "cause": f"Fallecimiento de {deceased_name} sin aprendiz ni cuaderno archivado.",
                    })

        # 4. Capa Institucional: sucesión en liderazgo si el fallecido lideraba instituciones
        institution_successions: List[Dict[str, Any]] = []
        for inst in self.institutions.values():
            if deceased_name in inst.members:
                inst.members = [m for m in inst.members if m != deceased_name]
            if deceased_name in inst.leaders:
                inst.leaders = [l for l in inst.leaders if l != deceased_name]
                successor = primary_heir if (primary_heir and primary_heir in inst.members) else (inst.members[0] if inst.members else None)
                if successor:
                    inst.leaders.append(successor)
                institution_successions.append({
                    "institution_id": inst.institution_id,
                    "institution_name": inst.name,
                    "new_leader": successor,
                })

        # 5. Capa Social y Familiar: reputación familiar heredada (pero creencias personales NO se clonan)
        close_contacts: List[str] = []
        if bonds:
            for pair, b in bonds.bonds.items():
                if deceased_name in pair and b.affinity >= 0.40:
                    other = pair[1] if pair[0] == deceased_name else pair[0]
                    close_contacts.append(other)

        fam_rep = self.inherited_reputations.setdefault(family_name, {"score": 0.5, "notable_ancestors": []})
        fam_rep["notable_ancestors"].append(deceased_name)
        fam_rep["score"] = round(min(1.0, fam_rep["score"] + (0.08 if preserved_via_others_or_docs else 0.03)), 3)

        # 6. Capa Cultural: prácticas en las que participaba
        cultural_links = [
            pr.practice_id for pr in self.cultural_practices.values()
            if deceased_name in pr.practitioners
        ]

        # 7. Ensamblar las 7 capas de continuidad + distinguir legado individual vs. colectivo
        legacy_entry = {
            "deceased_npc": deceased_name,
            "family_name": family_name,
            "tick": tick,
            "calendar_year": cal_year,
            "cause_of_death": cause_of_death,
            "primary_heir": primary_heir,
            "all_heirs": heirs,
            "layers": {
                "familiar": {"family_name": family_name, "heirs": heirs, "inherited_reputation": fam_rep["score"]},
                "social": {"contacts_network": close_contacts[:10]},
                "economica": {"estate_transferred": round(estate_silver, 2), "workplace_id": inherited_workplace},
                "institucional": {"successions": institution_successions},
                "cultural": {"practices": cultural_links},
                "cientifica_tecnologica": {
                    "inherited_doc_ids": inherited_docs,
                    "preserved_skills": preserved_via_others_or_docs,
                    "lost_individual_skills": lost_individual_skills,
                    "skills_auto_cloned_to_heir": False,   # Regla estricta PDF 2 §12.3
                },
                "historica": {"event_id": None},
            },
            "individual_legacy": f"Recuerdo de {deceased_name} ({npc.get('role', 'Habitante')}) entre {len(close_contacts)} allegados y la familia {family_name}.",
            "collective_legacy": (
                f"Procedimientos preservados ({len(preserved_via_others_or_docs)}), documentos heredados ({len(inherited_docs)}) "
                f"y sucesión en {len(institution_successions)} instituciones."
            ),
        }

        if wh is not None:
            ev = wh.record_event(
                event_type="death_legacy",
                tick=tick,
                calendar_year=cal_year,
                location_id=npc.get("current_location") or npc.get("residence_id", "world"),
                region="global",
                action_summary=(
                    f"Fallece {deceased_name} ({cause_of_death}). "
                    f"Heredero principal: {primary_heir or 'ninguno'} ({estate_silver:.1f} en bienes, {len(inherited_docs)} documentos). "
                    f"Conocimientos perdidos por falta de transmisión: {len(lost_individual_skills)}."
                ),
                participants=[p for p in [deceased_name, primary_heir] if p],
                families=[family_name],
                institutions=[s["institution_id"] for s in institution_successions],
                metadata=legacy_entry["layers"],
            )
            legacy_entry["layers"]["historica"]["event_id"] = ev.event_id

        self.legacy_records.append(legacy_entry)
        return {"success": True, "legacy": legacy_entry}

    def study_inherited_document(self, world_server: Any, learner_name: str,
                                 doc_id: str, tick: int) -> Dict[str, Any]:
        """
        Un heredero o miembro institucional aprende activamente una técnica desde un cuaderno/documento.
        Demuestra la separación entre poseer un cuaderno y aprender realmente la habilidad (PDF 2 §12.3).
        """
        doc = self.documents.get(doc_id)
        if not doc:
            return {"success": False, "error": f"Documento '{doc_id}' no encontrado."}
        # Comprobar acceso (es propietario o miembro de la institución custodia)
        has_access = (doc.owner_npc == learner_name)
        if not has_access and doc.institution_id and doc.institution_id in self.institutions:
            inst = self.institutions[doc.institution_id]
            has_access = (inst.status == "active" and learner_name in inst.members)
        if not has_access:
            return {"success": False, "error": f"{learner_name} no tiene acceso al documento '{doc.title}'."}
        if not doc.skill_snapshot:
            return {"success": False, "error": "El documento no contiene un procedimiento ejecutable."}

        agent = world_server.get_or_create_full_agent(learner_name)
        if not agent:
            return {"success": False, "error": f"No se pudo hidratar a '{learner_name}'."}

        sdata = copy.deepcopy(doc.skill_snapshot)
        steps = [SkillStep(**st) for st in sdata.pop("steps", [])]
        learned_skill = ExecutableSkill(steps=steps, **sdata)
        learned_skill.mastery_level = 0.24   # Aprendizaje inicial realista desde texto (no hereda 1.00)
        learned_skill.times_practiced = 0
        learned_skill.source_origin = f"documento:{doc.title}"
        learned_skill.notes = f"Reconstruido mediante estudio activo del documento '{doc.doc_id}' (autor: {doc.author_npc})."

        agent.memory.cortex.skill_library.register_skill(learned_skill)
        if learner_name not in doc.studied_by:
            doc.studied_by.append(learner_name)

        wh = getattr(world_server, "world_history", None)
        if wh is not None:
            wh.record_event(
                event_type="knowledge_transmission",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=world_server.npcs.get(learner_name, {}).get("current_location", "world"),
                region="global",
                action_summary=f"{learner_name} estudió el documento '{doc.title}' (autor: {doc.author_npc}) y reconstruyó la habilidad '{learned_skill.name}' (maestría inicial 24%).",
                participants=[learner_name, doc.author_npc],
                institutions=[doc.institution_id] if doc.institution_id else [],
                metadata={"doc_id": doc_id, "skill_id": learned_skill.skill_id},
            )
        return {
            "success": True,
            "learner": learner_name,
            "doc_id": doc_id,
            "skill_id": learned_skill.skill_id,
            "skill_name": learned_skill.name,
            "initial_mastery": learned_skill.mastery_level,
        }

    def change_generational_vocation(self, world_server: Any, npc_name: str,
                                     new_role: str, reason: str, tick: int) -> Dict[str, Any]:
        """Permite variación generacional real: un descendiente cambia de oficio o abandona la tradición familiar."""
        npc = world_server.npcs.get(npc_name)
        if not npc:
            return {"success": False, "error": f"NPC '{npc_name}' no encontrado."}
        old_role = npc.get("role", "Habitante")
        npc["role"] = new_role
        agent = world_server.active_agents.get(npc_name)
        if agent:
            agent.role = new_role
            agent.sheet.change_role(new_role, reason=reason)
        wh = getattr(world_server, "world_history", None)
        if wh is not None:
            wh.record_event(
                event_type="generational_variation",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=npc.get("current_location", "world"),
                region="global",
                action_summary=f"{npc_name} cambió de vocación de '{old_role}' a '{new_role}' ({reason}).",
                participants=[npc_name],
                families=[npc.get("family_name")] if npc.get("family_name") else [],
            )
        return {"success": True, "npc": npc_name, "old_role": old_role, "new_role": new_role}

    def get_summary(self) -> Dict[str, Any]:
        active_inst = [i for i in self.institutions.values() if i.status == "active"]
        dissolved_inst = [i for i in self.institutions.values() if i.status != "active"]
        return {
            "institutions_active": len(active_inst),
            "institutions_dissolved": len(dissolved_inst),
            "documents_count": len(self.documents),
            "cultural_practices_count": len(self.cultural_practices),
            "legacy_records_count": len(self.legacy_records),
            "lost_knowledge_count": len(self.lost_knowledge_records),
            "institutions": [asdict(i) for i in self.institutions.values()],
            "cultural_practices": [asdict(p) for p in self.cultural_practices.values()],
            "lost_knowledge": list(self.lost_knowledge_records[-20:]),
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "_doc_counter": self._doc_counter,
            "institutions": {k: asdict(v) for k, v in self.institutions.items()},
            "documents": {k: asdict(v) for k, v in self.documents.items()},
            "cultural_practices": {k: asdict(v) for k, v in self.cultural_practices.items()},
            "legacy_records": list(self.legacy_records),
            "lost_knowledge_records": list(self.lost_knowledge_records),
            "inherited_reputations": dict(self.inherited_reputations),
        }

    def load_dict(self, data: Dict[str, Any]):
        if not isinstance(data, dict):
            return
        self._doc_counter = int(data.get("_doc_counter", 0))
        self.institutions = {k: InstitutionalRecord(**v) for k, v in data.get("institutions", {}).items()}
        self.documents = {k: InheritedDocument(**v) for k, v in data.get("documents", {}).items()}
        self.cultural_practices = {k: CulturalPractice(**v) for k, v in data.get("cultural_practices", {}).items()}
        self.legacy_records = list(data.get("legacy_records", []))
        self.lost_knowledge_records = list(data.get("lost_knowledge_records", []))
        self.inherited_reputations = dict(data.get("inherited_reputations", {}))
