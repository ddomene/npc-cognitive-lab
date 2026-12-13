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
    is_emergent: bool = False


@dataclass
class MonumentRecord:
    """Monumento o lugar conmemorativo físico persistente entre generaciones (PFC §13.1)."""
    monument_id: str
    name: str
    location_id: str
    region: str
    dedicated_to: str
    origin_event_id: Optional[str]
    created_tick: int
    calendar_year: int
    inscription: str
    author_known: bool = True


@dataclass
class FamilyNarrativeRecord:
    """Relato familiar o comunitario que puede entrar en conflicto con otras memorias o el archivo oficial (PFC §14.1)."""
    narrative_id: str
    family_or_group: str
    event_id: str
    claim: str
    stance: str = "counter_official"   # heroic_memory | grievance | disputed_credit | counter_official
    recorded_tick: int = 0
    calendar_year: int = 1200
    conflicts_with: str = "official_archive"


class GenerationalContinuityEngine:
    """
    Orquesta qué sobrevive (y qué se pierde) cuando fallecen NPCs, cambian generaciones
    o se fundan/disuelven instituciones.
    """

    def __init__(self):
        self.institutions: Dict[str, InstitutionalRecord] = {}
        self.documents: Dict[str, InheritedDocument] = {}
        self.cultural_practices: Dict[str, CulturalPractice] = {}
        self.monuments: Dict[str, MonumentRecord] = {}
        self.family_narratives: List[FamilyNarrativeRecord] = []
        self.legacy_records: List[Dict[str, Any]] = []
        self.lost_knowledge_records: List[Dict[str, Any]] = []
        self.inherited_reputations: Dict[str, Dict[str, Any]] = {}   # family_name -> {score, notes}
        self.regional_reputations: Dict[str, Dict[str, Dict[str, Any]]] = {}  # region -> entity_name -> {score, notes}
        self._doc_counter: int = 0
        self._monument_counter: int = 0
        self._narrative_counter: int = 0

    def update_regional_reputation(self, region: str, entity_name: str, delta: float,
                                   reason: str, tick: int = 0) -> float:
        """Actualiza reputación específica de una persona o familia dentro de un bioma/región (PFC §11.3)."""
        reg = (region or "global").strip() or "global"
        ent = (entity_name or "").strip()
        if not ent:
            return 0.0
        reg_bucket = self.regional_reputations.setdefault(reg, {})
        rec = reg_bucket.setdefault(ent, {"score": 0.0, "notes": []})
        rec["score"] = round(max(-1.0, min(1.0, float(rec.get("score", 0.0)) + float(delta))), 3)
        rec["notes"].append(f"T-{tick}: {reason} ({delta:+.2f})")
        if len(rec["notes"]) > 20:
            rec["notes"] = rec["notes"][-20:]
        return rec["score"]

    def get_effective_reputation(self, entity_name: str, region: Optional[str] = None,
                                 family_name: Optional[str] = None) -> Dict[str, Any]:
        """Combina reputación regional local y reputación familiar heredada para sesgo comercial/político."""
        reg_score = 0.0
        has_reg = False
        if region and region in self.regional_reputations:
            for k, rec in self.regional_reputations[region].items():
                if k.lower() == (entity_name or "").lower():
                    reg_score = float(rec.get("score", 0.0))
                    has_reg = True
                    break
        fam_score = 0.5
        has_fam = False
        if family_name and family_name in self.inherited_reputations:
            fam_score = float(self.inherited_reputations[family_name].get("score", 0.5))
            has_fam = True
        fam_centered = (fam_score - 0.5) * 0.45 if has_fam else 0.0
        bias = round(max(-0.35, min(0.35, reg_score * 0.45 + fam_centered)), 3)
        src = "regional+familiar" if (has_reg and has_fam) else ("regional" if has_reg else ("familiar" if has_fam else "neutral"))
        return {
            "regional_score": round(reg_score, 3),
            "family_score": round(fam_score, 3),
            "commercial_bias": bias,
            "source": src,
        }

    def evolve_npc_life_goals(self, world_server: Any, npc_name: str, tick: int) -> Optional[Dict[str, Any]]:
        """Evoluciona etapa de carrera y objetivo vital (`existential_longing`) a partir de experiencia real (PFC §11.2)."""
        npc = world_server.npcs.get(npc_name)
        if not npc or not npc.get("alive", True):
            return None
        age = int(npc.get("age", 25))
        ag = world_server.active_agents.get(npc_name)
        silver = float(ag.sheet.inventory.silver_coins) if ag else float(npc.get("pending_inheritance_silver", 30.0))
        skills_cnt = len(ag.memory.cortex.skill_library.skills) if (ag and getattr(ag.memory, "cortex", None)) else 0
        kin = getattr(world_server, "kinship", None)
        kids_cnt = len(kin.children_of.get(npc_name, [])) if kin else 0
        leads_inst = any(npc_name in inst.leaders for inst in self.institutions.values() if inst.status == "active")

        if age < 22:
            new_tier = "aprendiz"
        elif leads_inst or (age >= 46 and (silver >= 120.0 or skills_cnt >= 3)):
            new_tier = "patrocinador_referente"
        elif age >= 32 and (silver >= 65.0 or skills_cnt >= 2 or kids_cnt >= 1):
            new_tier = "maestro"
        else:
            new_tier = "especialista"

        old_tier = npc.get("career_tier")
        if old_tier == new_tier:
            return None

        tier_goals = {
            "aprendiz": f"Dominar los fundamentos de {npc.get('role', 'mi oficio')} y ganar autonomía.",
            "especialista": f"Consolidar mi reputación como {npc.get('role', 'especialista')} y sostener mi taller.",
            "maestro": f"Perfeccionar técnicas propias de {npc.get('role', 'mi disciplina')} y formar sucesores.",
            "patrocinador_referente": f"Asegurar el legado institucional y comunitario de {npc.get('family_name') or npc.get('family') or 'mi comunidad'}.",
        }
        new_longing = tier_goals[new_tier]
        npc["career_tier"] = new_tier
        npc["existential_longing"] = new_longing
        if ag and hasattr(ag.sheet, "identity"):
            ag.sheet.identity.existential_longing = new_longing

        ev_id = None
        wh = getattr(world_server, "world_history", None)
        if wh is not None and old_tier is not None:
            causes = wh.find_recent_events_by_type(
                ["invention", "knowledge_transmission", "political_law", "birth", "institution_change"],
                participant=npc_name, limit=2,
            ) if hasattr(wh, "find_recent_events_by_type") else []
            loc_id = npc.get("current_location") or npc.get("residence_id", "world")
            reg = world_server.locations[loc_id].region if loc_id in world_server.locations else "global"
            ev = wh.record_event(
                event_type="biographical_milestone",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=loc_id,
                region=reg,
                action_summary=f"{npc_name} alcanza el estadio vital '{new_tier}' (edad {age}, oficio '{npc.get('role', '')}').",
                participants=[npc_name],
                families=[npc.get("family_name") or npc.get("family")] if (npc.get("family_name") or npc.get("family")) else [],
                causes=causes,
                metadata={"old_tier": old_tier, "new_tier": new_tier, "age": age},
            )
            ev_id = ev.event_id
        return {"npc": npc_name, "old_tier": old_tier, "new_tier": new_tier, "existential_longing": new_longing, "event_id": ev_id}

    def initialize_from_era(self, era_package: Any, world_history: Optional[Any] = None,
                            calendar_year: int = 1200, npcs: Optional[Dict[str, Any]] = None):
        """Crea las instituciones fundacionales y prácticas culturales iniciales del EraPackage activo."""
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
        # Sembrar prácticas culturales vivas de partida si aún no hay ninguna registrada (PFC §14.4)
        if not self.cultural_practices:
            era_id = getattr(era_package, "era_id", "aethelgard_medieval")
            default_practices = {
                "antiquity_100ce": [
                    ("ludi_foro", "Juegos y Oratoria del Foro", "Celebración cívica del comercio marítimo y concordia ciudadana"),
                    ("ofrenda_puerto", "Bendición de la Flota de Ostia", "Ritual de gratitud a los navegantes al abrir la temporada"),
                ],
                "contemporary_2026": [
                    ("foro_civico", "Foro Cívico Anual de Metrópolis", "Rendición abierta de cuentas y propuestas vecinales"),
                    ("feria_innovacion", "Jornada Abierta de Ciencia Urbana", "Encuentro intergeneracional de prototipos y oficios digitales"),
                ],
                "future_2500": [
                    ("conmemoracion_orbita", "Vigilia del Ciclo Orbital", "Conmemoración de la supervivencia colectiva y reciclaje cerrado"),
                    ("asamblea_hidroponica", "Fiesta de la Cosecha Hidropónica", "Agradecimiento mutuo a bioingenieros y soporte vital"),
                ],
            }.get(era_id, [
                ("feria_cosecha", "Feria de la Cosecha y el Pan", "Encuentro anual de oficios para compartir el primer grano"),
                ("vigilia_forja", "Vigilia de los Maestros de Taller", "Ceremonia de paso donde aprendices presentan su primera obra"),
            ])
            sample_practitioners = list((npcs or {}).keys())[:6]
            for pid, pname, meaning in default_practices:
                self.register_cultural_practice(
                    practice_id=pid,
                    name=pname,
                    original_meaning=meaning,
                    tick=0,
                    region="global",
                    practitioners=list(sample_practitioners),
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
                             calendar_year: int = 1200,
                             cause_event_ids: Optional[List[str]] = None) -> bool:
        """Una tradición perdura entre generaciones pero su significado evoluciona causalmente (PDF 2 §14.4)."""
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
            causes = list(cause_event_ids or [])
            if pr.origin_event_id and pr.origin_event_id not in causes:
                causes.append(pr.origin_event_id)
            world_history.record_event(
                event_type="cultural_shift",
                tick=tick,
                calendar_year=calendar_year,
                location_id=pr.region,
                region=pr.region,
                action_summary=f"La tradición '{pr.name}' se reinterpreta en la generación {generation}: pasa de '{prev_meaning}' a '{new_meaning}'.",
                causes=causes,
                metadata={"practice_id": practice_id, "generation": generation},
            )
        return True

    def evolve_institutions_cycle(self, world_server: Any, tick: int, calendar_year: int) -> Dict[str, Any]:
        """
        Ciclo orgánico institucional (PFC §14.3, §17):
        - Evoluciona gremios/talleres maduros con archivos y miembros activos hacia escuelas/academias.
        - Disuelve orgánicamente instituciones no fundacionales que se queden sin miembros vivos.
        """
        tpy = int(getattr(world_server.chronos, "ticks_per_day", 96)) * int(getattr(world_server.chronos, "days_per_year", 365))
        evolved: List[str] = []
        dissolved: List[str] = []
        wh = getattr(world_server, "world_history", None)

        for iid, inst in list(self.institutions.items()):
            if inst.status != "active":
                continue
            living_members = [m for m in inst.members if m in world_server.npcs and world_server.npcs[m].get("alive", True)]
            inst.members = living_members
            inst.leaders = [l for l in inst.leaders if l in living_members]
            if not inst.leaders and living_members:
                inst.leaders = [living_members[0]]

            age_ticks = tick - int(inst.founded_tick)
            # Evolución orgánica: taller/gremio maduro con archivos -> escuela/academia
            if inst.kind in ("guild", "workshop") and len(living_members) >= 3 and len(inst.stored_doc_ids) >= 2 and age_ticks >= tpy * 10:
                old_kind = inst.kind
                inst.kind = "school"
                if "Escuela" not in inst.name and "Academia" not in inst.name:
                    inst.name = f"Escuela y {inst.name}"
                evolved.append(iid)
                if wh is not None:
                    causes = wh.find_recent_events_by_type(["institution_change", "knowledge_transmission"], limit=2) if hasattr(wh, "find_recent_events_by_type") else []
                    wh.record_event(
                        event_type="institution_change",
                        tick=tick,
                        calendar_year=calendar_year,
                        location_id=inst.location_id,
                        region="global",
                        action_summary=f"La institución '{inst.name}' evoluciona orgánicamente de '{old_kind}' a 'school' tras acumular {len(inst.stored_doc_ids)} documentos y {len(living_members)} miembros activos.",
                        participants=living_members[:6],
                        institutions=[iid],
                        causes=causes,
                        metadata={"old_kind": old_kind, "new_kind": "school"},
                    )
            # Disolución orgánica si nació en la simulación y pierde a todos sus miembros vivos tras >= 1 generación
            elif inst.founded_tick > 0 and len(living_members) == 0 and age_ticks >= tpy * 15:
                self.dissolve_institution(
                    institution_id=iid,
                    tick=tick,
                    reason="extinción orgánica por ausencia de miembros vivos",
                    world_history=wh,
                    calendar_year=calendar_year,
                )
                dissolved.append(iid)
        return {"evolved": evolved, "dissolved": dissolved}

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

        # 2. Capa Económica: régimen de herencia según EraPackage + saldo, préstamos, contratos y propiedades (NO habilidades)
        ep = getattr(world_server, "era_package", None)
        inheritance_regime = (getattr(ep, "social_norms", None) or {}).get("inheritance_regime", "primogeniture")
        agent = world_server.active_agents.get(deceased_name)
        estate_silver = float(agent.sheet.inventory.silver_coins) if agent else float(npc.get("pending_inheritance_silver", 25.0))
        inherited_workplace = npc.get("workplace_id")
        estate_distribution: Dict[str, float] = {}

        if transfer_silver and estate_silver > 0.0:
            if inheritance_regime == "communal_trust":
                communal_share = round(estate_silver * 0.50, 2)
                if hasattr(world_server, "governance"):
                    world_server.governance.deposit_tithe(communal_share)
                estate_distribution["Tesorería Comunal"] = communal_share
                rem = round(estate_silver - communal_share, 2)
                if heirs and rem > 0.0:
                    each = round(rem / len(heirs), 2)
                    for h in heirs:
                        hag = world_server.active_agents.get(h)
                        if hag:
                            hag.sheet.inventory.silver_coins = round(hag.sheet.inventory.silver_coins + each, 2)
                        elif h in world_server.npcs:
                            world_server.npcs[h]["pending_inheritance_silver"] = round(
                                float(world_server.npcs[h].get("pending_inheritance_silver", 0.0)) + each, 2
                            )
                        estate_distribution[h] = each
            elif inheritance_regime == "equal_split" and heirs:
                each = round(estate_silver / len(heirs), 2)
                for h in heirs:
                    hag = world_server.active_agents.get(h)
                    if hag:
                        hag.sheet.inventory.silver_coins = round(hag.sheet.inventory.silver_coins + each, 2)
                    elif h in world_server.npcs:
                        world_server.npcs[h]["pending_inheritance_silver"] = round(
                            float(world_server.npcs[h].get("pending_inheritance_silver", 0.0)) + each, 2
                        )
                    estate_distribution[h] = each
            elif primary_heir:
                heir_agent = world_server.active_agents.get(primary_heir)
                if heir_agent:
                    heir_agent.sheet.inventory.silver_coins = round(heir_agent.sheet.inventory.silver_coins + estate_silver, 2)
                elif primary_heir in world_server.npcs:
                    world_server.npcs[primary_heir]["pending_inheritance_silver"] = round(
                        float(world_server.npcs[primary_heir].get("pending_inheritance_silver", 0.0)) + estate_silver, 2
                    )
                estate_distribution[primary_heir] = round(estate_silver, 2)
            if agent:
                agent.sheet.inventory.silver_coins = 0.0

        # 2b. Herencia real de préstamos/deudas, contratos, deudas morales y propiedades físicas (PFC §12.2)
        inherited_loans: List[str] = []
        toolbox = getattr(world_server, "agency_toolbox", None)
        if toolbox is not None and hasattr(toolbox, "loans"):
            for ln in toolbox.loans:
                if ln.status != "active":
                    continue
                if ln.borrower == deceased_name:
                    if primary_heir:
                        ln.borrower = primary_heir
                        inherited_loans.append(f"{ln.loan_id}:deudor->{primary_heir}")
                    else:
                        ln.status = "defaulted"
                elif ln.lender == deceased_name:
                    if primary_heir:
                        ln.lender = primary_heir
                        inherited_loans.append(f"{ln.loan_id}:acreedor->{primary_heir}")

        inherited_properties: List[str] = []
        if primary_heir:
            for loc in getattr(world_server, "locations", {}).values():
                if getattr(loc, "owner_npc", None) == deceased_name:
                    loc.owner_npc = primary_heir
                    inherited_properties.append(f"loc:{loc.id}")
            for plot in getattr(world_server, "buildable_plots", {}).values():
                if getattr(plot, "builder_id", None) == deceased_name:
                    plot.builder_id = primary_heir
                    inherited_properties.append(f"plot:{plot.id}")

        inherited_contracts: List[str] = []
        inherited_moral_obligations: int = 0
        if agent and primary_heir:
            heir_ag = world_server.active_agents.get(primary_heir)
            if heir_ag and hasattr(agent.sheet, "institutions") and hasattr(heir_ag.sheet, "institutions"):
                for ctr in list(agent.sheet.institutions.active_contracts):
                    if ctr.status == "active":
                        if ctr.initiator_name == deceased_name:
                            ctr.initiator_name = primary_heir
                        if ctr.counterparty_name == deceased_name:
                            ctr.counterparty_name = primary_heir
                        heir_ag.sheet.institutions.active_contracts.append(ctr)
                        inherited_contracts.append(ctr.id)
                for md in list(agent.sheet.institutions.moral_ledger.entries)[-6:]:
                    if md.agent_name != primary_heir:
                        mag = round(md.magnitude * 0.60, 2)
                        if md.debt_type == "favor":
                            heir_ag.sheet.institutions.moral_ledger.record_favor(
                                md.agent_name, mag, f"Legado moral heredado de {deceased_name}: {md.narrative_reason}"
                            )
                        else:
                            heir_ag.sheet.institutions.moral_ledger.record_grievance(
                                md.agent_name, mag, f"Agravio familiar heredado de {deceased_name}: {md.narrative_reason}"
                            )
                        inherited_moral_obligations += 1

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

        # 6. Capa Cultural: prácticas en las que participaba y detección de extinción (PFC §14.4)
        cultural_links: List[str] = []
        extinct_practices: List[str] = []
        for pr in self.cultural_practices.values():
            if deceased_name in pr.practitioners:
                cultural_links.append(pr.practice_id)
                pr.practitioners = [p for p in pr.practitioners if p != deceased_name]
                living_pract = [p for p in pr.practitioners if p in world_server.npcs and world_server.npcs[p].get("alive", True)]
                if not living_pract and not pr.is_extinct:
                    pr.is_extinct = True
                    extinct_practices.append(pr.practice_id)
                    if wh is not None:
                        wh.record_event(
                            event_type="cultural_shift",
                            tick=tick,
                            calendar_year=cal_year,
                            location_id=pr.region,
                            region=pr.region,
                            action_summary=f"La tradición '{pr.name}' se extingue al fallecer su último practicante activo ({deceased_name}).",
                            participants=[deceased_name],
                            causes=[pr.origin_event_id] if pr.origin_event_id else [],
                            metadata={"practice_id": pr.practice_id, "extinct": True},
                        )

        # 6b. Legado individual en los córtex de herederos y allegados hidratados (separado del archivo oficial, PFC §13.2/§14.1)
        remembered_by_survivors: List[str] = []
        for surv in list(dict.fromkeys(heirs[:3] + close_contacts[:4])):
            s_ag = world_server.active_agents.get(surv)
            s_cx = getattr(getattr(s_ag, "memory", None), "cortex", None) if s_ag else None
            if s_cx is not None and hasattr(s_cx, "record_event"):
                mem_ev = s_cx.record_event(
                    event_text=(
                        f"Memoria familiar/personal (T-{tick}, año {cal_year}): falleció {deceased_name} "
                        f"({npc.get('role', 'Habitante')}, causa: {cause_of_death}). "
                        f"Conservo su recuerdo en nuestra historia familiar {family_name}."
                    ),
                    tick=tick,
                    importance=0.88,
                    valence=-0.45,
                    entities=[deceased_name, family_name, "legado_familiar"],
                    provenance="family_memory",
                    lazy_embed=True,
                )
                mem_ev.metadata["protected_landmark"] = True
                remembered_by_survivors.append(surv)

        # 7. Ensamblar las 7 capas de continuidad + distinguir legado individual vs. colectivo
        legacy_entry = {
            "deceased_npc": deceased_name,
            "family_name": family_name,
            "tick": tick,
            "calendar_year": cal_year,
            "cause_of_death": cause_of_death,
            "inheritance_regime": inheritance_regime,
            "primary_heir": primary_heir,
            "all_heirs": heirs,
            "layers": {
                "familiar": {"family_name": family_name, "heirs": heirs, "inherited_reputation": fam_rep["score"]},
                "social": {
                    "contacts_network": close_contacts[:10],
                    "inherited_moral_obligations": inherited_moral_obligations,
                    "remembered_by_survivors": remembered_by_survivors,
                },
                "economica": {
                    "inheritance_regime": inheritance_regime,
                    "estate_transferred": round(estate_silver, 2),
                    "distribution": estate_distribution,
                    "workplace_id": inherited_workplace,
                    "inherited_loans": inherited_loans,
                    "inherited_contracts": inherited_contracts,
                    "inherited_properties": inherited_properties,
                },
                "institucional": {"successions": institution_successions},
                "cultural": {"practices": cultural_links, "extinct_practices": extinct_practices},
                "cientifica_tecnologica": {
                    "inherited_doc_ids": inherited_docs,
                    "preserved_skills": preserved_via_others_or_docs,
                    "lost_individual_skills": lost_individual_skills,
                    "skills_auto_cloned_to_heir": False,   # Regla estricta PDF 2 §12.3
                },
                "historica": {"event_id": None},
            },
            "individual_legacy": f"Recuerdo de {deceased_name} ({npc.get('role', 'Habitante')}) entre {len(close_contacts)} allegados ({len(remembered_by_survivors)} en memoria personal activa) y la familia {family_name}.",
            "collective_legacy": (
                f"Procedimientos preservados ({len(preserved_via_others_or_docs)}), documentos heredados ({len(inherited_docs)}), "
                f"propiedades/préstamos transferidos ({len(inherited_properties) + len(inherited_loans)}) y sucesión en {len(institution_successions)} instituciones."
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

    def transfer_or_sell_property(self, world_server: Any, seller_name: str, buyer_name: str,
                                  property_id: str, price: float, tick: int,
                                  reason: str = "venta voluntaria de propiedad heredada") -> Dict[str, Any]:
        """Venta o cesión voluntaria de una propiedad/solar por un descendiente (PFC §12.4)."""
        if seller_name not in world_server.npcs or buyer_name not in world_server.npcs:
            return {"success": False, "error": "Vendedor o comprador no encontrado."}
        loc = getattr(world_server, "locations", {}).get(property_id)
        plot = getattr(world_server, "buildable_plots", {}).get(property_id)
        if loc is not None:
            if loc.owner_npc != seller_name:
                return {"success": False, "error": f"{seller_name} no figura como propietario de '{property_id}'."}
            loc.owner_npc = buyer_name
            prop_label = loc.name
            reg = loc.region
        elif plot is not None:
            if plot.builder_id != seller_name:
                return {"success": False, "error": f"{seller_name} no es titular del solar '{property_id}'."}
            plot.builder_id = buyer_name
            prop_label = plot.building_name or plot.name
            reg = plot.region
        else:
            return {"success": False, "error": f"Propiedad '{property_id}' no encontrada."}

        price_val = round(max(0.0, float(price)), 2)
        if price_val > 0.0:
            s_ag = world_server.active_agents.get(seller_name)
            b_ag = world_server.active_agents.get(buyer_name)
            if b_ag is not None:
                paid = min(price_val, float(b_ag.sheet.inventory.silver_coins))
                b_ag.sheet.inventory.silver_coins = round(b_ag.sheet.inventory.silver_coins - paid, 2)
            else:
                paid = price_val
                world_server.npcs[buyer_name]["pending_inheritance_silver"] = round(
                    max(0.0, float(world_server.npcs[buyer_name].get("pending_inheritance_silver", 0.0)) - paid), 2
                )
            if s_ag is not None:
                s_ag.sheet.inventory.silver_coins = round(s_ag.sheet.inventory.silver_coins + paid, 2)
            else:
                world_server.npcs[seller_name]["pending_inheritance_silver"] = round(
                    float(world_server.npcs[seller_name].get("pending_inheritance_silver", 0.0)) + paid, 2
                )
        else:
            paid = 0.0

        ev_id = None
        wh = getattr(world_server, "world_history", None)
        if wh is not None:
            ev = wh.record_event(
                event_type="generational_variation",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=property_id,
                region=reg,
                action_summary=f"{seller_name} transfiere voluntariamente '{prop_label}' a {buyer_name} por {paid:.1f} ({reason}).",
                participants=[seller_name, buyer_name],
                participant_roles={seller_name: "seller", buyer_name: "buyer"},
                sources=["contract_registry", "market_ledger"],
                certainty=0.96,
                metadata={"variation_kind": "property_transfer", "property_id": property_id, "price": paid},
            )
            ev_id = ev.event_id
        return {"success": True, "property_id": property_id, "seller": seller_name, "buyer": buyer_name, "paid": paid, "event_id": ev_id}

    def abandon_cultural_tradition(self, world_server: Any, npc_name: str, practice_id: str,
                                   reason: str, tick: int) -> Dict[str, Any]:
        """Un descendiente cuestiona o abandona conscientemente una tradición familiar/comunitaria (PFC §12.4)."""
        pr = self.cultural_practices.get(practice_id)
        if not pr:
            return {"success": False, "error": f"Práctica cultural '{practice_id}' no encontrada."}
        if npc_name in pr.practitioners:
            pr.practitioners = [p for p in pr.practitioners if p != npc_name]
        living_left = [p for p in pr.practitioners if p in world_server.npcs and world_server.npcs[p].get("alive", True)]
        if not living_left and not pr.is_extinct:
            pr.is_extinct = True
        ev_id = None
        wh = getattr(world_server, "world_history", None)
        if wh is not None:
            ev = wh.record_event(
                event_type="cultural_shift",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=world_server.npcs.get(npc_name, {}).get("current_location", pr.region),
                region=pr.region,
                action_summary=(
                    f"{npc_name} cuestiona y abandona la tradición '{pr.name}' ({reason})"
                    + ("; la práctica queda sin practicantes vivos y se extingue." if pr.is_extinct else ".")
                ),
                participants=[npc_name],
                participant_roles={npc_name: "actor"},
                causes=[pr.origin_event_id] if pr.origin_event_id else [],
                sources=["oral_tradition", "witness_testimony"],
                certainty=0.72,
                metadata={"practice_id": practice_id, "abandoned": True, "extinct": pr.is_extinct},
            )
            ev_id = ev.event_id
        return {"success": True, "npc": npc_name, "practice_id": practice_id, "extinct": pr.is_extinct, "event_id": ev_id}

    def change_political_faction(self, world_server: Any, npc_name: str, new_faction_id: str,
                                 reason: str, tick: int) -> Dict[str, Any]:
        """Cambio voluntario de filiación política o facción en una nueva generación (PFC §12.4)."""
        npc = world_server.npcs.get(npc_name)
        gov = getattr(world_server, "governance", None)
        if not npc or gov is None:
            return {"success": False, "error": "NPC o gobernanza no disponible."}
        valid_factions = getattr(gov, "factions_catalog", {}) or {}
        if valid_factions and new_faction_id not in valid_factions:
            return {"success": False, "error": f"Facción '{new_faction_id}' no existe en la época activa."}
        old_faction = gov.npc_factions.get(npc_name) or npc.get("faction_id") or "ciudadania"
        if old_faction == new_faction_id:
            return {"success": False, "error": f"{npc_name} ya pertenece a '{new_faction_id}'."}
        gov.npc_factions[npc_name] = new_faction_id
        npc["faction_id"] = new_faction_id
        ag = world_server.active_agents.get(npc_name)
        if ag is not None and hasattr(ag.sheet, "institutions"):
            ag.sheet.institutions.factions = [new_faction_id]
        ev_id = None
        wh = getattr(world_server, "world_history", None)
        if wh is not None:
            ev = wh.record_event(
                event_type="generational_variation",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=npc.get("current_location", "world"),
                region="global",
                action_summary=f"{npc_name} cambia voluntariamente de facción política: deja '{old_faction}' y se adhiere a '{new_faction_id}' ({reason}).",
                participants=[npc_name],
                participant_roles={npc_name: "actor"},
                sources=["assembly_record", "biographical_registry"],
                certainty=0.92,
                metadata={"variation_kind": "faction_change", "old_faction": old_faction, "new_faction": new_faction_id},
            )
            ev_id = ev.event_id
        return {"success": True, "npc": npc_name, "old_faction": old_faction, "new_faction": new_faction_id, "event_id": ev_id}

    def erect_monument(self, world_server: Any, name: str, location_id: str,
                       dedicated_to: str, inscription: str, tick: int,
                       origin_event_id: Optional[str] = None,
                       author_known: bool = True) -> MonumentRecord:
        """Erige un monumento o hito conmemorativo físico que perdura entre generaciones (PFC §13.1)."""
        self._monument_counter += 1
        mid = f"mon_{tick}_{self._monument_counter:03d}"
        loc_obj = getattr(world_server, "locations", {}).get(location_id)
        reg = loc_obj.region if loc_obj is not None else "global"
        cal_year = world_server.chronos.calendar_year
        rec = MonumentRecord(
            monument_id=mid,
            name=name,
            location_id=location_id,
            region=reg,
            dedicated_to=dedicated_to,
            origin_event_id=origin_event_id,
            created_tick=tick,
            calendar_year=cal_year,
            inscription=inscription,
            author_known=author_known,
        )
        self.monuments[mid] = rec
        wh = getattr(world_server, "world_history", None)
        if wh is not None:
            wh.record_event(
                event_type="monument",
                tick=tick,
                calendar_year=cal_year,
                location_id=location_id,
                region=reg,
                action_summary=f"Se erige el monumento conmemorativo '{name}' en honor a {dedicated_to}: «{inscription}».",
                causes=[origin_event_id] if origin_event_id else [],
                sources=["civic_inscription", "institutional_archive"],
                certainty=0.99,
                duration_ticks=12,
                metadata={"monument_id": mid, "dedicated_to": dedicated_to, "author_known": author_known},
            )
        return rec

    def record_conflicting_family_narrative(self, world_server: Any, family_or_group: str,
                                            event_id: str, claim: str, tick: int,
                                            stance: str = "counter_official",
                                            conflicts_with: str = "official_archive") -> Dict[str, Any]:
        """Registra un relato familiar/comunitario en conflicto con el archivo oficial u otra familia (PFC §14.1)."""
        wh = getattr(world_server, "world_history", None)
        ev = wh.get_event(event_id) if wh is not None else None
        if ev is None:
            return {"success": False, "error": f"Evento '{event_id}' no encontrado."}
        self._narrative_counter += 1
        nid = f"nar_{tick}_{self._narrative_counter:04d}"
        cal_year = world_server.chronos.calendar_year
        rec = FamilyNarrativeRecord(
            narrative_id=nid,
            family_or_group=family_or_group,
            event_id=event_id,
            claim=claim,
            stance=stance,
            recorded_tick=tick,
            calendar_year=cal_year,
            conflicts_with=conflicts_with,
        )
        self.family_narratives.append(rec)
        if len(self.family_narratives) > 200:
            self.family_narratives = self.family_narratives[-200:]
        wh.record_perception(
            event_id=event_id,
            observer=f"Memoria de {family_or_group}",
            belief_text=claim,
            tick=tick,
            distortion_type="legend" if stance == "heroic_memory" else "interpretation",
        )
        nar_ev = wh.record_event(
            event_type="family_narrative",
            tick=tick,
            calendar_year=cal_year,
            location_id=ev.location_id,
            region=ev.region,
            action_summary=(
                f"Memoria familiar/comunitaria de '{family_or_group}' en disputa con {conflicts_with} "
                f"sobre [{event_id}]: «{claim}»"
            ),
            families=[family_or_group],
            causes=[event_id],
            sources=["oral_tradition", "family_memory"],
            certainty=0.45,
            duration_ticks=1,
            metadata={"narrative_id": nid, "stance": stance, "conflicts_with": conflicts_with, "target_event_id": event_id},
        )
        return {"success": True, "narrative": asdict(rec), "event_id": nar_ev.event_id}

    def birth_emergent_cultural_practice(self, world_server: Any, name: str, original_meaning: str,
                                         tick: int, trigger_event_id: Optional[str] = None,
                                         region: str = "global",
                                         practitioners: Optional[List[str]] = None) -> CulturalPractice:
        """Hace nacer una práctica cultural NUEVA a partir de un invento, crisis superada o contacto inter-sociedad (PFC §14.2)."""
        slug = "".join(ch if ch.isalnum() else "_" for ch in name.lower()).strip("_")[:28] or "practica"
        pid = f"emerg_{slug}_{tick}"
        pr = CulturalPractice(
            practice_id=pid,
            name=name,
            origin_event_id=trigger_event_id,
            origin_tick=tick,
            original_meaning=original_meaning,
            current_meaning=original_meaning,
            region=region,
            practitioners=list(practitioners or list(world_server.npcs.keys())[:5]),
            is_emergent=True,
        )
        self.cultural_practices[pid] = pr
        wh = getattr(world_server, "world_history", None)
        if wh is not None:
            wh.record_event(
                event_type="cultural_shift",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=region,
                region=region,
                action_summary=f"Nace una nueva práctica cultural emergente: '{name}' — {original_meaning}.",
                participants=pr.practitioners[:4],
                causes=[trigger_event_id] if trigger_event_id else [],
                sources=["oral_tradition", "community_chronicle"],
                certainty=0.72,
                duration_ticks=96,
                metadata={"practice_id": pid, "emergent_genesis": True},
            )
        return pr

    def get_summary(self) -> Dict[str, Any]:
        active_inst = [i for i in self.institutions.values() if i.status == "active"]
        dissolved_inst = [i for i in self.institutions.values() if i.status != "active"]
        return {
            "institutions_active": len(active_inst),
            "institutions_dissolved": len(dissolved_inst),
            "documents_count": len(self.documents),
            "cultural_practices_count": len(self.cultural_practices),
            "emergent_practices_count": sum(1 for p in self.cultural_practices.values() if p.is_emergent),
            "monuments_count": len(self.monuments),
            "family_narratives_count": len(self.family_narratives),
            "legacy_records_count": len(self.legacy_records),
            "lost_knowledge_count": len(self.lost_knowledge_records),
            "institutions": [asdict(i) for i in self.institutions.values()],
            "cultural_practices": [asdict(p) for p in self.cultural_practices.values()],
            "monuments": [asdict(m) for m in self.monuments.values()],
            "family_narratives": [asdict(n) for n in self.family_narratives[-20:]],
            "lost_knowledge": list(self.lost_knowledge_records[-20:]),
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "_doc_counter": self._doc_counter,
            "_monument_counter": self._monument_counter,
            "_narrative_counter": self._narrative_counter,
            "institutions": {k: asdict(v) for k, v in self.institutions.items()},
            "documents": {k: asdict(v) for k, v in self.documents.items()},
            "cultural_practices": {k: asdict(v) for k, v in self.cultural_practices.items()},
            "monuments": {k: asdict(v) for k, v in self.monuments.items()},
            "family_narratives": [asdict(n) for n in self.family_narratives],
            "legacy_records": list(self.legacy_records),
            "lost_knowledge_records": list(self.lost_knowledge_records),
            "inherited_reputations": dict(self.inherited_reputations),
            "regional_reputations": dict(self.regional_reputations),
        }

    def load_dict(self, data: Dict[str, Any]):
        if not isinstance(data, dict):
            return
        self._doc_counter = int(data.get("_doc_counter", 0))
        self._monument_counter = int(data.get("_monument_counter", 0))
        self._narrative_counter = int(data.get("_narrative_counter", 0))
        self.institutions = {k: InstitutionalRecord(**v) for k, v in data.get("institutions", {}).items()}
        self.documents = {k: InheritedDocument(**v) for k, v in data.get("documents", {}).items()}
        self.cultural_practices = {k: CulturalPractice(**v) for k, v in data.get("cultural_practices", {}).items()}
        self.monuments = {k: MonumentRecord(**v) for k, v in data.get("monuments", {}).items()}
        self.family_narratives = [FamilyNarrativeRecord(**n) for n in data.get("family_narratives", [])]
        self.legacy_records = list(data.get("legacy_records", []))
        self.lost_knowledge_records = list(data.get("lost_knowledge_records", []))
        self.inherited_reputations = dict(data.get("inherited_reputations", {}))
        self.regional_reputations = dict(data.get("regional_reputations", {}))
