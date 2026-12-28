"""
Motor de Relaciones Extramatrimoniales, Secretos Sociales, Testigos y Chismorreo Selectivo
(core/secrets_and_drama_engine.py — Fase 7, acoplado a Theory of Mind de 2º orden).

Enfoque científico y sobrio (drama social estilo Talk of the Town / Crusader Kings):
1. Un romance extramatrimonial NO es un simple flag: crea un `SecretRecord` con un conjunto exacto
   de conocedores (`knowers`) e instala una **falsa creencia de 2º orden** en el cónyuge engañado.
2. Si un tercero sorprende a los dos implicados en la misma sala, pasa a ser testigo (`knower`)
   y registra el hallazgo en su córtex episódico.
3. Un testigo leal al cónyuge (o rival del infiel) puede filtrar el secreto → descubrimiento real:
   ruptura de la falsa creencia ToM, choque PAD, agravio en `MoralLedger`, atractor de escándalo
   y divorcio bi-temporal (`as_of`) si el vínculo se rompe.
"""
from dataclasses import dataclass, asdict, field
from typing import Any, Dict, List, Optional


@dataclass
class SecretRecord:
    secret_id: str
    secret_type: str                 # "extramarital_affair", "hidden_debt", "guild_intrigue"
    actors: List[str]
    affected_parties: List[str]
    description: str
    created_tick: int
    knowers: List[str] = field(default_factory=list)
    witnesses: List[str] = field(default_factory=list)
    exposed_to_affected: bool = False
    exposed_tick: Optional[int] = None
    exposed_by: Optional[str] = None
    status: str = "hidden"           # "hidden", "rumored", "exposed", "resolved"


@dataclass
class ExtramaritalAffair:
    affair_id: str
    partner_a: str
    partner_b: str
    betrayed_spouses: List[str]
    secret_id: str
    started_tick: int
    meetings_count: int = 1
    status: str = "active"           # "active", "exposed", "ended"


class SecretsAndDramaEngine:
    """Gestiona secretos sociales, relaciones extramatrimoniales, testigos y exposición epistémica."""

    def __init__(self):
        self.secrets: Dict[str, SecretRecord] = {}
        self.affairs: Dict[str, ExtramaritalAffair] = {}
        self._secret_counter: int = 0
        self._affair_counter: int = 0

    def start_extramarital_affair(self, name_a: str, name_b: str,
                                  world_server: Any, kinship: Any, bonds: Any,
                                  tick: int) -> Dict[str, Any]:
        """Inicia una relación extramatrimonial secreta con falsa creencia ToM en el/los cónyuges engañados."""
        if name_a not in world_server.npcs or name_b not in world_server.npcs:
            return {"success": False, "reason": "Uno o ambos NPCs no existen."}
        if name_a == name_b or kinship.are_closely_related(name_a, name_b):
            return {"success": False, "reason": "Relación prohibida por parentesco."}
        if kinship.spouses.get(name_a) == name_b:
            return {"success": False, "reason": "Ya son cónyuges legítimos."}

        na, nb = world_server.npcs[name_a], world_server.npcs[name_b]
        if int(na.get("age", 25)) < 18 or int(nb.get("age", 25)) < 18:
            return {"success": False, "reason": "Ambos implicados deben ser adultos (>= 18 años)."}

        betrayed: List[str] = []
        if name_a in kinship.spouses:
            betrayed.append(kinship.spouses[name_a])
        if name_b in kinship.spouses and kinship.spouses[name_b] not in betrayed:
            betrayed.append(kinship.spouses[name_b])
        if not betrayed:
            return {"success": False, "reason": "Ninguno de los dos está casado; no es relación extramatrimonial."}

        # Evitar duplicados activos
        for af in self.affairs.values():
            if af.status == "active" and {af.partner_a, af.partner_b} == {name_a, name_b}:
                af.meetings_count += 1
                return {"success": True, "already_active": True, "affair": asdict(af)}

        self._secret_counter += 1
        self._affair_counter += 1
        sid = f"sec_{tick}_{self._secret_counter:03d}"
        aid = f"aff_{tick}_{self._affair_counter:03d}"

        secret = SecretRecord(
            secret_id=sid,
            secret_type="extramarital_affair",
            actors=[name_a, name_b],
            affected_parties=betrayed,
            description=f"Relación secreta extramatrimonial entre {name_a} y {name_b} a espaldas de {', '.join(betrayed)}.",
            created_tick=tick,
            knowers=[name_a, name_b],
            status="hidden",
        )
        affair = ExtramaritalAffair(
            affair_id=aid,
            partner_a=name_a,
            partner_b=name_b,
            betrayed_spouses=betrayed,
            secret_id=sid,
            started_tick=tick,
        )
        self.secrets[sid] = secret
        self.affairs[aid] = affair

        # Actualizar vínculo romántico secreto entre amantes
        bonds.record_social_interaction(
            name_a, name_b, delta_affinity=+0.25, delta_trust=+0.15,
            delta_romantic=+0.50, delta_respect=+0.05, tick=tick, kinship=kinship
        )

        # Registrar vivencia privada SOLO en los dos amantes (lazy_embed para rendimiento)
        for self_n, other_n in ((name_a, name_b), (name_b, name_a)):
            ag = world_server.active_agents.get(self_n)
            if ag and getattr(ag.memory, "cortex", None):
                ag.memory.cortex.record_event(
                    event_text=f"Encuentro discreto (T-{tick}): mantengo una relación secreta con {other_n} procurando que no se entere {', '.join(betrayed)}.",
                    tick=tick, importance=0.80, valence=+0.10,
                    entities=[self_n, other_n, "secreto"], provenance="direct_experience", lazy_embed=True,
                )

        # Instalar FALSA CREENCIA de 2º orden (Sally-Anne social) en cada cónyuge engañado
        for sp_name in betrayed:
            unfaithful = kinship.spouses.get(sp_name)
            sp_ag = world_server.get_or_create_full_agent(sp_name)
            if sp_ag and hasattr(sp_ag.sheet, "tom") and unfaithful:
                sp_ag.sheet.tom.record_other_belief(
                    target_name=unfaithful,
                    fact_key=f"fidelidad_conyugal:{unfaithful.lower()}",
                    believed_value="fiel",
                    tick=tick,
                )

        return {"success": True, "affair": asdict(affair), "secret": asdict(secret)}

    def check_secret_witnessing(self, location_id: str, occupants: List[str],
                                world_server: Any, kinship: Any, bonds: Any,
                                tick: int) -> List[Dict[str, Any]]:
        """Detecta si un tercero o el cónyuge sorprende a dos amantes activos compartiendo sala."""
        events: List[Dict[str, Any]] = []
        if len(occupants) < 3:
            return events
        occ_set = set(occupants)

        for af in list(self.affairs.values()):
            if af.status != "active":
                continue
            if af.partner_a in occ_set and af.partner_b in occ_set:
                af.meetings_count += 1
                sec = self.secrets.get(af.secret_id)
                if not sec:
                    continue
                for other in occupants:
                    if other in (af.partner_a, af.partner_b):
                        continue
                    # Si el propio cónyuge engañado los sorprende -> descubrimiento directo inmediato
                    if other in af.betrayed_spouses:
                        exp = self.expose_affair(af.affair_id, discoverer_name=other, world_server=world_server, kinship=kinship, bonds=bonds, tick=tick, witness_name=other)
                        events.append({"type": "affair_caught_direct", **exp})
                        break
                    # Un tercero se convierte en testigo
                    if other not in sec.knowers:
                        sec.knowers.append(other)
                        sec.witnesses.append(other)
                        sec.status = "rumored"
                        wag = world_server.active_agents.get(other)
                        if wag and getattr(wag.memory, "cortex", None):
                            wag.memory.cortex.record_event(
                                event_text=f"Testigo involuntario (T-{tick}): sorprendí en actitud sospechosa a {af.partner_a} y {af.partner_b} en '{location_id}'.",
                                tick=tick, importance=0.82, valence=-0.15,
                                entities=[other, af.partner_a, af.partner_b, "secreto", "infidelidad"],
                                provenance="direct_experience", lazy_embed=True,
                            )
                        events.append({
                            "type": "secret_witnessed",
                            "secret_id": sec.secret_id,
                            "witness": other,
                            "actors": list(sec.actors),
                            "location_id": location_id,
                            "tick": tick,
                        })
        return events

    def attempt_gossip_leak(self, knower_name: str, listener_name: str,
                            world_server: Any, kinship: Any, bonds: Any,
                            tick: int) -> Optional[Dict[str, Any]]:
        """Un testigo evalúa si delata un secreto al cónyuge afectado o a un confidente (según afinidad/lealtad)."""
        for af in list(self.affairs.values()):
            if af.status != "active":
                continue
            sec = self.secrets.get(af.secret_id)
            if not sec or knower_name not in sec.knowers or knower_name in sec.actors:
                continue
            if listener_name in sec.actors or listener_name in sec.knowers:
                continue

            # Si el oyente es el cónyuge engañado y el testigo tiene afinidad >= 0 o parentesco con él -> revela!
            if listener_name in af.betrayed_spouses:
                bd_to_victim = bonds.get_bond(knower_name, listener_name)
                rel_to_victim = kinship.get_relationship(knower_name, listener_name)
                loyal_to_victim = (rel_to_victim["code"] != "none") or (bd_to_victim is None or bd_to_victim.affinity >= -0.05)
                if loyal_to_victim:
                    return self.expose_affair(
                        af.affair_id, discoverer_name=listener_name,
                        world_server=world_server, kinship=kinship, bonds=bonds,
                        tick=tick, witness_name=knower_name,
                    )
            else:
                # Chisme entre vecinos -> propaga el conocimiento del secreto a otro NPC
                bd_pair = bonds.get_bond(knower_name, listener_name)
                if bd_pair and bd_pair.affinity >= 0.20:
                    sec.knowers.append(listener_name)
                    sec.status = "rumored"
                    lag = world_server.active_agents.get(listener_name)
                    if lag and getattr(lag.memory, "cortex", None):
                        lag.memory.cortex.record_event(
                            event_text=f"Rumor confidencial (T-{tick}): {knower_name} me confió que {af.partner_a} y {af.partner_b} mantienen una relación secreta.",
                            tick=tick, importance=0.72, valence=-0.10,
                            entities=[listener_name, knower_name, af.partner_a, af.partner_b, "rumor", "secreto"],
                            provenance="social_transmission", source_agent=knower_name, lazy_embed=True,
                        )
                    return {
                        "type": "secret_gossip_spread",
                        "secret_id": sec.secret_id,
                        "from": knower_name,
                        "to": listener_name,
                        "tick": tick,
                    }
        return None

    def expose_affair(self, affair_id: str, discoverer_name: str,
                      world_server: Any, kinship: Any, bonds: Any,
                      tick: int, witness_name: Optional[str] = None) -> Dict[str, Any]:
        """Expone oficialmente la infidelidad: rompe falsa creencia ToM, golpea PAD/MoralLedger y puede detonar divorcio."""
        af = self.affairs.get(affair_id)
        if not af:
            return {"success": False, "reason": f"Relación '{affair_id}' no encontrada."}
        sec = self.secrets.get(af.secret_id)
        af.status = "exposed"
        if sec:
            sec.exposed_to_affected = True
            sec.exposed_tick = tick
            sec.exposed_by = witness_name or discoverer_name
            sec.status = "exposed"
            for sp in af.betrayed_spouses:
                if sp not in sec.knowers:
                    sec.knowers.append(sp)

        divorces_triggered: List[Dict[str, Any]] = []
        for sp_name in list(af.betrayed_spouses):
            unfaithful = af.partner_a if kinship.spouses.get(sp_name) == af.partner_a else (
                af.partner_b if kinship.spouses.get(sp_name) == af.partner_b else af.partner_a
            )
            third_party = af.partner_b if unfaithful == af.partner_a else af.partner_a

            # 1. Desplome de afinidad y confianza + rivalidad con el tercero
            bd_sp = bonds.record_social_interaction(
                sp_name, unfaithful, delta_affinity=-1.10, delta_trust=-0.75,
                delta_romantic=-0.85, delta_respect=-0.65, tick=tick, kinship=kinship, force_stage="enemy"
            )
            bonds.record_social_interaction(
                sp_name, third_party, delta_affinity=-0.85, delta_trust=-0.60,
                delta_romantic=0.0, delta_respect=-0.50, tick=tick, kinship=kinship, force_stage="enemy"
            )

            # 2. Ruptura de falsa creencia ToM + agravio MoralLedger + choque PAD + hito protegido
            sp_ag = world_server.get_or_create_full_agent(sp_name)
            if sp_ag:
                if hasattr(sp_ag.sheet, "tom"):
                    fb = sp_ag.sheet.tom.evaluate_false_belief(
                        target_name=unfaithful,
                        fact_key=f"fidelidad_conyugal:{unfaithful.lower()}",
                        actual_current_value=f"infiel con {third_party}",
                    )
                    tm = sp_ag.sheet.tom.get_or_create_model(unfaithful, default_intent="Cónyuge infiel")
                    tm.suspicion_level = 0.95
                    tm.inferred_role_intent = "Cónyuge desleal descubierto"
                    tm.detected_deceptions.append({
                        "tick": tick,
                        "claim": "fidelidad conyugal",
                        "reality": f"relación secreta con {third_party}",
                        "source": witness_name or discoverer_name,
                        "prior_false_belief": bool(fb.get("has_false_belief")),
                    })
                sp_ag.sheet.institutions.moral_ledger.record_grievance(
                    unfaithful, 0.95, f"Traición matrimonial descubierta con {third_party} (T-{tick})."
                )
                sp_ag.sheet.emotions.apply_emotional_event(delta_pleasure=-0.60, delta_arousal=+0.55, delta_dominance=-0.10)
                cx = getattr(sp_ag.memory, "cortex", None)
                if cx:
                    cx.bi_temporal.assert_fact(
                        subject=unfaithful,
                        predicate="fidelidad_conyugal",
                        object_value=f"infidelidad descubierta con {third_party}",
                        tick=tick,
                        source_type="direct_observation" if witness_name == sp_name else "social_transmission",
                        source_agent=witness_name or discoverer_name,
                        confidence=0.98,
                        tags=["infidelidad", "escandalo", "familia"],
                    )
                    ev = cx.record_event(
                        event_text=(
                            f"Descubrimiento de infidelidad (T-{tick}): supe por {witness_name or discoverer_name} "
                            f"que mi cónyuge {unfaithful} mantenía una relación secreta con {third_party}."
                        ),
                        tick=tick, importance=0.98, valence=-0.90,
                        entities=[sp_name, unfaithful, third_party, "infidelidad", "escandalo"],
                        provenance="direct_experience",
                    )
                    ev.metadata["protected_landmark"] = True

            # 3. Divorcio automático si estaban casados y la afinidad cayó bajo -0.25
            if kinship.spouses.get(sp_name) == unfaithful and bd_sp and bd_sp.affinity <= -0.25:
                d_res = kinship.divorce(
                    sp_name, unfaithful,
                    reason=f"Infidelidad descubierta con {third_party}",
                    world_server=world_server, tick=tick,
                )
                divorces_triggered.append(d_res)

        # Atractor dinámico de escándalo social en la taberna
        kinship._emit_ritual(
            world_server, tick,
            ritual_type="scandal",
            attractor_id=f"attr_escandalo_{af.affair_id}",
            title=f"Escándalo Comarcal: Ruptura de {af.partner_a} y {af.partner_b}",
            description=f"Se ha descubierto la relación secreta entre {af.partner_a} y {af.partner_b}, agitando los rumores en el valle.",
            location_id="taberna_el_roble",
            location_name="Taberna El Roble",
            tags=["escandalo", "posada", "rumor", "familia", "justicia"],
            valence=-0.35,
            duration_ticks=96,
        )

        if hasattr(world_server, "world_history"):
            loc_id = world_server.npcs.get(discoverer_name, {}).get("current_location", "world")
            ev = world_server.world_history.record_event(
                event_type="scandal",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=loc_id,
                region=world_server.locations[loc_id].region if loc_id in world_server.locations else "global",
                action_summary=(
                    f"Escándalo expuesto por {witness_name or discoverer_name}: sale a la luz relación secreta "
                    f"entre {af.partner_a} y {af.partner_b} (divorcios detonados: {len(divorces_triggered)})."
                ),
                participants=list(dict.fromkeys([af.partner_a, af.partner_b, witness_name or discoverer_name] + list(af.betrayed_spouses))),
                metadata={"affair_id": affair_id, "divorces_count": len(divorces_triggered)},
            )
            world_server.world_history.record_perception(
                ev.event_id,
                af.partner_a,
                belief_text=f"Un rumor malintencionado de {witness_name or discoverer_name} exageró nuestra cercanía.",
                tick=tick,
                distortion_type="rumor",
            )

        return {
            "success": True,
            "affair_id": affair_id,
            "exposed_by": witness_name or discoverer_name,
            "betrayed_spouses": list(af.betrayed_spouses),
            "divorces_triggered": divorces_triggered,
            "tick": tick,
        }

    def get_snapshot(self) -> Dict[str, Any]:
        return {
            "total_secrets": len(self.secrets),
            "hidden_secrets_count": sum(1 for s in self.secrets.values() if s.status in ("hidden", "rumored")),
            "exposed_secrets_count": sum(1 for s in self.secrets.values() if s.status == "exposed"),
            "active_affairs_count": sum(1 for a in self.affairs.values() if a.status == "active"),
            "recent_secrets": [asdict(s) for s in list(self.secrets.values())[-10:]],
            "recent_affairs": [asdict(a) for a in list(self.affairs.values())[-10:]],
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "secrets": [asdict(s) for s in self.secrets.values()],
            "affairs": [asdict(a) for a in self.affairs.values()],
            "_secret_counter": self._secret_counter,
            "_affair_counter": self._affair_counter,
        }

    def load_dict(self, data: Dict[str, Any]):
        if not isinstance(data, dict):
            return
        self.secrets = {s["secret_id"]: SecretRecord(**s) for s in data.get("secrets", [])}
        self.affairs = {a["affair_id"]: ExtramaritalAffair(**a) for a in data.get("affairs", [])}
        self._secret_counter = int(data.get("_secret_counter", len(self.secrets)))
        self._affair_counter = int(data.get("_affair_counter", len(self.affairs)))
