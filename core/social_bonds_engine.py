"""
Motor de Red de Vínculos Sociales Multidimensionales, Amistad, Cortejo, Rivalidad y Mentoría
(core/social_bonds_engine.py — Fase 7, inspirado en CiF/Comme il Faut y Talk of the Town).

Características:
1. Vector social continuo entre pares: affinity (-1..+1), trust (0..1), romantic (0..1),
   respect (0..1), familiarity (0..1) y etapa relacional emergente.
2. Etapas: stranger -> acquaintance -> friend -> close_friend / courting -> partner / rival -> enemy.
3. Mentoría real (`MentorshipRecord`): transferencia efectiva de `ExecutableSkill` (clonada)
   o lecciones ExpeL de maestro/padre a aprendiz/hijo.
4. Sesgo político-social auditable para `GovernanceEngine` (lealtad familiar/amistad vs. rivalidad).
"""
from dataclasses import dataclass, asdict
from typing import Any, Dict, List, Optional, Tuple
import copy


@dataclass
class SocialBond:
    npc_a: str
    npc_b: str
    affinity: float = 0.0       # -1.0 (odio) a +1.0 (afecto profundo)
    trust: float = 0.35         # 0.0 a 1.0
    romantic: float = 0.0       # 0.0 a 1.0 (siempre 0.0 si hay consanguinidad cercana)
    respect: float = 0.40       # 0.0 a 1.0
    familiarity: float = 0.05   # 0.0 a 1.0
    stage: str = "acquaintance" # stranger, acquaintance, friend, close_friend, courting, partner, rival, enemy
    last_interaction_tick: int = 0
    interactions_count: int = 0


@dataclass
class MentorshipRecord:
    mentorship_id: str
    mentor: str
    apprentice: str
    domain: str
    started_tick: int
    lessons_transferred: int = 0
    skills_transferred: int = 0
    active: bool = True


class SocialBondsEngine:
    """Gestiona vínculos afectivos, romance, rivalidades y mentoría entre habitantes de Aethelgard."""

    def __init__(self):
        self.bonds: Dict[str, SocialBond] = {}
        self.mentorships: List[MentorshipRecord] = []
        self._mentorship_counter: int = 0

    @staticmethod
    def pair_key(a: str, b: str) -> str:
        x, y = sorted([a.strip(), b.strip()])
        return f"{x}::{y}"

    def get_bond(self, a: str, b: str) -> Optional[SocialBond]:
        if a == b:
            return None
        return self.bonds.get(self.pair_key(a, b))

    def get_or_create_bond(self, a: str, b: str, tick: int = 0) -> SocialBond:
        key = self.pair_key(a, b)
        if key not in self.bonds:
            x, y = sorted([a.strip(), b.strip()])
            self.bonds[key] = SocialBond(npc_a=x, npc_b=y, last_interaction_tick=tick)
        return self.bonds[key]

    def initialize_family_bonds(self, kinship: Any):
        """Siembra vínculos afectivos base realistas a partir del grafo genealógico inicial."""
        for a, b in kinship.spouses.items():
            if a < b:
                bd = self.get_or_create_bond(a, b, tick=0)
                bd.affinity = 0.72
                bd.trust = 0.78
                bd.romantic = 0.75
                bd.respect = 0.70
                bd.familiarity = 0.90
                bd.stage = "partner"
        for parent, children in kinship.children_of.items():
            for child in children:
                bd = self.get_or_create_bond(parent, child, tick=0)
                bd.affinity = max(bd.affinity, 0.70)
                bd.trust = max(bd.trust, 0.76)
                bd.romantic = 0.0
                bd.respect = max(bd.respect, 0.65)
                bd.familiarity = max(bd.familiarity, 0.85)
                bd.stage = "close_friend"
            # Hermanos entre sí
            for i in range(len(children)):
                for j in range(i + 1, len(children)):
                    bd = self.get_or_create_bond(children[i], children[j], tick=0)
                    bd.affinity = max(bd.affinity, 0.55)
                    bd.trust = max(bd.trust, 0.65)
                    bd.romantic = 0.0
                    bd.familiarity = max(bd.familiarity, 0.80)
                    bd.stage = "friend"

    def _compute_stage(self, bd: SocialBond, is_spouse: bool, close_blood: bool) -> str:
        if is_spouse:
            return "partner" if bd.affinity > -0.25 else "rival"
        if bd.affinity <= -0.60:
            return "enemy"
        if bd.affinity <= -0.25:
            return "rival"
        if not close_blood:
            if bd.romantic >= 0.72 and bd.affinity >= 0.50:
                return "partner"
            if bd.romantic >= 0.42 and bd.affinity >= 0.30:
                return "courting"
        if bd.affinity >= 0.68 and bd.trust >= 0.60:
            return "close_friend"
        if bd.affinity >= 0.32:
            return "friend"
        if bd.familiarity >= 0.15:
            return "acquaintance"
        return "stranger"

    def record_social_interaction(self, a: str, b: str,
                                  delta_affinity: float = 0.0,
                                  delta_trust: float = 0.0,
                                  delta_romantic: float = 0.0,
                                  delta_respect: float = 0.0,
                                  tick: int = 0,
                                  kinship: Optional[Any] = None,
                                  force_stage: Optional[str] = None,
                                  world_server: Optional[Any] = None) -> Optional[SocialBond]:
        if a == b:
            return None
        bd = self.get_or_create_bond(a, b, tick=tick)
        prev_stage = bd.stage
        close_blood = bool(kinship and kinship.are_closely_related(a, b))
        is_spouse = bool(kinship and kinship.spouses.get(a) == b)

        bd.affinity = round(max(-1.0, min(1.0, bd.affinity + delta_affinity)), 3)
        bd.trust = round(max(0.0, min(1.0, bd.trust + delta_trust)), 3)
        if close_blood:
            bd.romantic = 0.0
        else:
            bd.romantic = round(max(0.0, min(1.0, bd.romantic + delta_romantic)), 3)
        bd.respect = round(max(0.0, min(1.0, bd.respect + delta_respect)), 3)
        bd.familiarity = round(min(1.0, bd.familiarity + 0.06), 3)
        bd.last_interaction_tick = tick
        bd.interactions_count += 1
        bd.stage = force_stage or self._compute_stage(bd, is_spouse=is_spouse, close_blood=close_blood)
        # Registrar hitos relacionales significativos (alianza estrecha o enemistad abierta) en WorldHistory (PFC §10/§16)
        if world_server is not None and hasattr(world_server, "world_history") and bd.stage != prev_stage:
            if bd.stage in ("close_friend", "enemy"):
                loc_id = world_server.npcs.get(a, {}).get("current_location", "world")
                ev_t = "social_alliance" if bd.stage == "close_friend" else "conflict"
                summary = (
                    f"{a} y {b} consolidan una alianza de estrecha confianza (afinidad={bd.affinity:+.2f})."
                    if bd.stage == "close_friend"
                    else f"Ruptura y enemistad abierta entre {a} y {b} (afinidad={bd.affinity:+.2f})."
                )
                world_server.world_history.record_event(
                    event_type=ev_t,
                    tick=tick,
                    calendar_year=world_server.chronos.calendar_year,
                    location_id=loc_id,
                    region="global",
                    action_summary=summary,
                    participants=[a, b],
                    participant_roles={a: "actor", b: "actor"},
                    preconditions={"previous_stage": prev_stage, "affinity": bd.affinity},
                )
        if len(self.bonds) > 2500:
            self.prune_stale_stranger_bonds(current_tick=tick, max_bonds=2500)
        return bd

    def prune_stale_stranger_bonds(self, current_tick: int, max_bonds: int = 2500) -> int:
        """Purga vínculos superficiales antiguos ('stranger'/'acquaintance' neutros) para acotar crecimiento O(N^2)."""
        if len(self.bonds) <= max_bonds:
            return 0
        prunable = [
            (bd.last_interaction_tick, bd.familiarity, k)
            for k, bd in self.bonds.items()
            if bd.stage in ("stranger", "acquaintance")
            and abs(bd.affinity) < 0.20
            and bd.romantic == 0.0
            and bd.interactions_count <= 2
            and (current_tick - bd.last_interaction_tick) >= 288
        ]
        prunable.sort()
        to_remove = min(len(prunable), max(1, len(self.bonds) - int(max_bonds * 0.85)))
        for _, _, key in prunable[:to_remove]:
            self.bonds.pop(key, None)
        return to_remove

    def get_bonds_for_npc(self, npc_name: str, limit: int = 12) -> List[Dict[str, Any]]:
        out: List[Dict[str, Any]] = []
        for bd in self.bonds.values():
            if bd.npc_a == npc_name or bd.npc_b == npc_name:
                other = bd.npc_b if bd.npc_a == npc_name else bd.npc_a
                out.append({
                    "other": other,
                    "stage": bd.stage,
                    "affinity": bd.affinity,
                    "trust": bd.trust,
                    "romantic": bd.romantic,
                    "respect": bd.respect,
                    "familiarity": bd.familiarity,
                    "interactions": bd.interactions_count,
                })
        out.sort(key=lambda x: (abs(x["affinity"]) + x["romantic"]), reverse=True)
        return out[:limit]

    # ------------------------------------------------------------------
    # MENTORÍA REAL (TRANSFERENCIA DE SKILLS VOYAGER Y LECCIONES EXPEL)
    # ------------------------------------------------------------------
    def establish_mentorship(self, mentor_agent: Any, apprentice_agent: Any,
                             tick: int, kinship: Optional[Any] = None) -> Dict[str, Any]:
        if mentor_agent.name == apprentice_agent.name:
            return {"success": False, "reason": "No puede ser mentor de sí mismo."}
        existing = next(
            (m for m in self.mentorships if m.active and m.mentor == mentor_agent.name and m.apprentice == apprentice_agent.name),
            None,
        )
        if existing:
            res = self.transfer_mentorship_knowledge(mentor_agent, apprentice_agent, tick, existing)
            return {"success": True, "mentorship": asdict(existing), **res}

        self._mentorship_counter += 1
        rec = MentorshipRecord(
            mentorship_id=f"ment_{tick}_{self._mentorship_counter:03d}",
            mentor=mentor_agent.name,
            apprentice=apprentice_agent.name,
            domain=mentor_agent.role,
            started_tick=tick,
        )
        self.mentorships.append(rec)
        if len(self.mentorships) > 250:
            actives = [m for m in self.mentorships if m.active]
            inactives = [m for m in self.mentorships if not m.active]
            if len(inactives) > 200:
                self.mentorships = actives + inactives[-200:]
        self.record_social_interaction(
            mentor_agent.name, apprentice_agent.name,
            delta_affinity=+0.22, delta_trust=+0.25, delta_respect=+0.35,
            tick=tick, kinship=kinship,
        )
        for ag, other, rtype in (
            (mentor_agent, apprentice_agent.name, "MENTOR_OF"),
            (apprentice_agent, mentor_agent.name, "APPRENTICE_OF"),
        ):
            cx = getattr(ag.memory, "cortex", None)
            if cx:
                cx.add_entity_relation(ag.name, other, rtype, weight=0.88, sentiment=+0.55, tick=tick, notes=f"Mentoría en {mentor_agent.role}")
        res = self.transfer_mentorship_knowledge(mentor_agent, apprentice_agent, tick, rec)
        return {"success": True, "mentorship": asdict(rec), **res}

    def transfer_mentorship_knowledge(self, mentor_agent: Any, apprentice_agent: Any,
                                      tick: int, rec: Optional[MentorshipRecord] = None) -> Dict[str, Any]:
        """Transfiere realmente una ExecutableSkill (clonada) y/o una lección ExpeL del mentor al aprendiz."""
        m_cx = getattr(mentor_agent.memory, "cortex", None)
        a_cx = getattr(apprentice_agent.memory, "cortex", None)
        transferred_skill: Optional[str] = None
        transferred_lesson: Optional[str] = None

        if m_cx and a_cx:
            # 1. Transferir habilidad Voyager no poseída aún por el aprendiz
            for sid, sk in getattr(m_cx.skill_library, "skills", {}).items():
                if sid not in a_cx.skill_library.skills:
                    cloned = copy.deepcopy(sk)
                    cloned.mastery_level = round(max(0.25, sk.mastery_level * 0.65), 2)
                    cloned.times_practiced = 1
                    cloned.source_origin = f"Mentoría de {mentor_agent.name}"
                    a_cx.skill_library.register_skill(cloned)
                    transferred_skill = cloned.name
                    if rec:
                        rec.skills_transferred += 1
                    break

            # 2. Transferir lección experiencial ExpeL/Reflexion
            for item in m_cx.items.values():
                if item.is_active and item.modality == "REFLECTION" and item.metadata.get("expel_lesson"):
                    lesson_txt = item.content
                    already = any(lesson_txt[:45].lower() in x.content.lower() for x in a_cx.items.values() if x.is_active)
                    if not already:
                        a_cx.record_reflection(
                            reflection_text=f"[Aprendido de mi mentor {mentor_agent.name}] {lesson_txt}",
                            tick=tick,
                            importance=0.78,
                            entities=[apprentice_agent.name, mentor_agent.name, "mentoria"],
                            metadata={"expel_lesson": True, "from_mentor": mentor_agent.name},
                            lazy_embed=True,
                        )
                        transferred_lesson = lesson_txt
                        if rec:
                            rec.lessons_transferred += 1
                        break

            # 3. Si no había skill ni lección previa, enseñar protocolo práctico del oficio
            if not transferred_skill and not transferred_lesson:
                a_cx.bi_temporal.assert_fact(
                    subject=apprentice_agent.name,
                    predicate=f"oficio_aprendido:{mentor_agent.role.lower()[:28]}",
                    object_value=f"Instruido por {mentor_agent.name} en prácticas de {mentor_agent.role}",
                    tick=tick,
                    source_type="social_transmission",
                    source_agent=mentor_agent.name,
                    confidence=0.90,
                    tags=["mentoria", "oficio"],
                )
                if rec:
                    rec.lessons_transferred += 1

            a_cx.record_event(
                event_text=(
                    f"Sesión de mentoría (T-{tick}): {mentor_agent.name} me instruyó en su oficio"
                    + (f" y me enseñó la técnica '{transferred_skill}'." if transferred_skill else ".")
                ),
                tick=tick, importance=0.74, valence=+0.45,
                entities=[apprentice_agent.name, mentor_agent.name, "mentoria"],
                provenance="social_transmission", source_agent=mentor_agent.name, lazy_embed=True,
            )

        return {
            "transferred_skill": transferred_skill,
            "transferred_lesson": transferred_lesson,
        }

    # ------------------------------------------------------------------
    # SESGO SOCIAL/FAMILIAR AUDITABLE EN VOTACIONES POLÍTICAS
    # ------------------------------------------------------------------
    def get_political_social_bias(self, voter_name: str, proposer_name: str,
                                  kinship: Optional[Any] = None) -> Tuple[float, Optional[str]]:
        """Devuelve (delta_score, rationale) reflejando lealtad familiar, amistad o rivalidad en asambleas."""
        if voter_name == proposer_name:
            return 0.0, None
        delta = 0.0
        reasons: List[str] = []

        if kinship is not None:
            rel = kinship.get_relationship(voter_name, proposer_name)
            code = rel["code"]
            if code in ("spouse", "parent", "child", "sibling"):
                delta += 0.28
                reasons.append(f"lealtad familiar ({rel['label_es']})")
            elif code in ("grandparent", "grandchild", "uncle_aunt", "nephew_niece", "cousin", "in_law"):
                delta += 0.14
                reasons.append(f"parentesco ({rel['label_es']})")
            elif code == "ex_spouse":
                delta -= 0.35
                reasons.append("ruptura matrimonial previa")

        bd = self.get_bond(voter_name, proposer_name)
        if bd is not None:
            if bd.stage in ("enemy", "rival") or bd.affinity <= -0.30:
                delta -= 0.32
                reasons.append(f"rivalidad social ({bd.stage}, af={bd.affinity:+.2f})")
            elif bd.stage in ("close_friend", "partner") and "lealtad familiar" not in " ".join(reasons):
                delta += 0.16
                reasons.append(f"vínculo estrecho ({bd.stage})")

        return round(max(-0.55, min(0.45, delta)), 3), ("; ".join(reasons) if reasons else None)

    def get_snapshot(self) -> Dict[str, Any]:
        stage_counts: Dict[str, int] = {}
        for bd in self.bonds.values():
            stage_counts[bd.stage] = stage_counts.get(bd.stage, 0) + 1
        top_rivals = [asdict(b) for b in self.bonds.values() if b.stage in ("rival", "enemy")][:6]
        top_courting = [asdict(b) for b in self.bonds.values() if b.stage == "courting"][:6]
        return {
            "total_bonds": len(self.bonds),
            "stages_distribution": stage_counts,
            "active_mentorships": [asdict(m) for m in self.mentorships if m.active][-10:],
            "courting_pairs": top_courting,
            "rivalries": top_rivals,
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "bonds": [asdict(b) for b in self.bonds.values()],
            "mentorships": [asdict(m) for m in self.mentorships],
            "_mentorship_counter": self._mentorship_counter,
        }

    def load_dict(self, data: Dict[str, Any]):
        if not isinstance(data, dict):
            return
        self.bonds = {}
        for b in data.get("bonds", []):
            sb = SocialBond(**b)
            self.bonds[self.pair_key(sb.npc_a, sb.npc_b)] = sb
        self.mentorships = [MentorshipRecord(**m) for m in data.get("mentorships", [])]
        self._mentorship_counter = int(data.get("_mentorship_counter", len(self.mentorships)))
