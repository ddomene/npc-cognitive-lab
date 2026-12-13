"""
Motor de Acontecimientos Históricos y Cadenas Causales (`core/world_history.py`) — v2 Bloque 2.

Implementa Parte II §§9–10 del documento *Motor para cualquier época e historia emergente entre generaciones*:
  - Registro estructurado de acontecimientos verificables (`HistoricalEvent`) con causas directas e
    indirectas múltiples, consecuencias inmediatas y diferidas, condiciones previas y evidencia.
  - Separación estricta entre el HECHO REAL registrado por el simulador y la PERCEPCIÓN SOCIAL
    (lo que cada NPC, familia o facción cree que ocurrió: rumores, propaganda, leyendas).
  - Reconstrucción de grafos causales (ancestros y descendientes) y métricas de trazabilidad histórica.
"""
from dataclasses import dataclass, field, asdict, fields as dataclass_fields
from typing import Any, Dict, List, Optional, Set, Tuple
from collections import deque

HISTORY_SCHEMA_VERSION = "2.0"


@dataclass
class HistoricalEvent:
    """Registro verificable de un acontecimiento histórico con trazabilidad causal y perceptiva."""
    event_id: str
    event_type: str                     # founding, political_law, economic_crisis, discovery, invention, death_legacy, institution_change, cultural_shift, era_transition, conflict, birth, marriage
    tick: int
    calendar_year: int
    location_id: str
    region: str
    action_summary: str                 # Qué ocurrió expresado como cambio verificable
    schema_version: str = HISTORY_SCHEMA_VERSION
    duration_ticks: int = 1
    participants: List[str] = field(default_factory=list)
    participant_roles: Dict[str, str] = field(default_factory=dict)  # npc -> actor | affected | witness | beneficiary | proposer | spouse
    families: List[str] = field(default_factory=list)
    institutions: List[str] = field(default_factory=list)
    preconditions: Dict[str, Any] = field(default_factory=dict)
    causes: List[str] = field(default_factory=list)           # IDs de eventos previos o factores contribuyentes
    consequences: List[str] = field(default_factory=list)     # IDs de eventos posteriores o efectos inmediatos
    evidence: Dict[str, Any] = field(default_factory=lambda: {"sources": [], "witnesses": [], "certainty": 1.0})
    perceptions: Dict[str, Dict[str, Any]] = field(default_factory=dict)  # observer -> {belief, distortion, tick}
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "HistoricalEvent":
        valid = {f.name for f in dataclass_fields(cls)}
        clean = {k: v for k, v in (data or {}).items() if k in valid}
        return cls(**clean)


class WorldHistoryEngine:
    """
    Fuente de verdad histórica del mundo simulado.
    El mundo produce hechos aquí ANTES de que cualquier crónica o historiador los narre.
    """

    def __init__(self, max_events: int = 5000):
        self.events: Dict[str, HistoricalEvent] = {}
        self.event_order: List[str] = []
        self.archived_events: Dict[str, HistoricalEvent] = {}
        self.archived_digests: List[Dict[str, Any]] = []
        self._counter: int = 0
        self.max_events: int = max_events
        self._world_server: Optional[Any] = None

    def bind_world_server(self, world_server: Any):
        """Vincula el WorldServer para auto-resolver bioma, apellidos familiares y testigos presenciales."""
        self._world_server = world_server

    def _enrich_context(self, location_id: str, region: str, participants: List[str],
                        families: List[str], witnesses: List[str],
                        participant_roles: Dict[str, str]) -> Tuple[str, List[str], List[str], Dict[str, str]]:
        ws = self._world_server
        eff_region = region or "global"
        fam_list = list(dict.fromkeys(f for f in families if f))
        wit_list = list(dict.fromkeys(w for w in witnesses if w))
        roles_map = dict(participant_roles or {})

        if ws is not None:
            # 1. Auto-resolver bioma real desde location_id si se pasó "global" o vacío (H4)
            loc_obj = getattr(ws, "locations", {}).get(location_id)
            if loc_obj is not None and (not eff_region or eff_region == "global"):
                eff_region = getattr(loc_obj, "region", eff_region) or eff_region
            # 2. Auto-resolver apellidos familiares desde ws.npcs / kinship.dynamic_npcs (H3)
            npcs_map = getattr(ws, "npcs", {})
            kin = getattr(ws, "kinship", None)
            dyn_map = getattr(kin, "dynamic_npcs", {}) if kin is not None else {}
            for p in participants:
                info = npcs_map.get(p) or dyn_map.get(p)
                if info:
                    fn = info.get("family_name") or info.get("family")
                    if fn and fn not in fam_list:
                        fam_list.append(fn)
                if p not in roles_map:
                    roles_map[p] = "participant"
            # 3. Auto-capturar testigos presenciales (no protagonistas) en la sala sin atribuirles causalidad (PFC §16.3)
            if not wit_list and loc_obj is not None:
                part_low = {p.lower() for p in participants}
                for occ in getattr(loc_obj, "occupants", []) or []:
                    if occ.lower() not in part_low:
                        wit_list.append(occ)
                        roles_map.setdefault(occ, "witness")
                        if len(wit_list) >= 4:
                            break
        return eff_region, fam_list, wit_list, roles_map

    # Perfiles epistémicos por tipo de evento (PFC §10.1, §16.3):
    # separa hechos directos (0.90–1.0), testimonios/tradiciones (0.60–0.75) e indicios/rumores (0.38–0.48),
    # asigna fuentes verificables heterogéneas y duraciones reales (>1 tick para procesos prolongados).
    _DEFAULT_EVENT_PROFILES: Dict[str, Tuple[List[str], float, int]] = {
        "founding": (["founding_charter", "institutional_archive"], 0.99, 1),
        "political_law": (["assembly_record", "institutional_archive"], 0.98, 4),
        "political_decision": (["assembly_record", "institutional_archive"], 0.96, 4),
        "era_transition": (["institutional_archive", "civic_chronicle"], 0.99, 24),
        "economic_crisis": (["market_ledger", "climate_observation"], 0.94, 48),
        "economic_transaction": (["market_ledger", "contract_registry"], 0.98, 2),
        "economic_loan": (["market_ledger", "contract_registry"], 0.98, 2),
        "economic_building": (["guild_ledger", "civic_registry"], 0.97, 24),
        "crisis": (["environmental_telemetry", "witness_testimony"], 0.92, 72),
        "climate_disruption": (["environmental_telemetry", "witness_testimony"], 0.93, 48),
        "conflict": (["diplomatic_dispatch", "witness_testimony"], 0.85, 96),
        "crime": (["witness_testimony", "community_report"], 0.68, 4),
        "scandal": (["witness_testimony", "oral_tradition"], 0.64, 16),
        "legal_enforcement": (["guard_ledger", "institutional_archive"], 0.97, 6),
        "health_event": (["medical_registry", "witness_testimony"], 0.93, 36),
        "social_aid": (["medical_registry", "witness_testimony"], 0.95, 8),
        "discovery": (["scientific_trial", "workshop_log"], 0.96, 12),
        "invention": (["scientific_trial", "workshop_log"], 0.97, 16),
        "innovation": (["scientific_trial", "market_ledger"], 0.95, 12),
        "rediscovery": (["scientific_trial", "institutional_archive"], 0.94, 16),
        "rule_extension": (["scientific_trial", "sandbox_audit"], 0.98, 8),
        "knowledge_transmission": (["institutional_archive", "apprenticeship_record"], 0.90, 8),
        "knowledge_loss": (["institutional_archive", "oral_tradition"], 0.72, 1),
        "cultural_shift": (["oral_tradition", "community_chronicle"], 0.70, 96),
        "institution_change": (["institutional_archive", "civic_registry"], 0.97, 8),
        "generational_variation": (["biographical_registry", "witness_testimony"], 0.88, 1),
        "biographical_milestone": (["biographical_registry", "witness_testimony"], 0.91, 1),
        "death_legacy": (["civil_registry", "family_memory"], 0.98, 1),
        "birth": (["civil_registry", "family_memory"], 0.98, 1),
        "marriage": (["civil_registry", "witness_testimony"], 0.97, 4),
        "family_guardianship": (["civil_registry", "family_memory"], 0.95, 2),
        "demographic_shift": (["demographic_census", "simulator_state"], 0.95, 96),
        "society_divergence": (["trade_caravan_report", "diplomatic_dispatch"], 0.74, 96),
        "monument": (["civic_inscription", "institutional_archive"], 0.99, 12),
        "family_narrative": (["oral_tradition", "family_memory"], 0.45, 1),
        "rumor_indication": (["oral_tradition", "unverified_rumor"], 0.42, 12),
    }

    def record_event(self,
                     event_type: str,
                     tick: int,
                     calendar_year: int,
                     location_id: str,
                     region: str,
                     action_summary: str,
                     participants: Optional[List[str]] = None,
                     families: Optional[List[str]] = None,
                     institutions: Optional[List[str]] = None,
                     preconditions: Optional[Dict[str, Any]] = None,
                     causes: Optional[List[str]] = None,
                     consequences: Optional[List[str]] = None,
                     sources: Optional[List[str]] = None,
                     witnesses: Optional[List[str]] = None,
                     certainty: Optional[float] = None,
                     duration_ticks: Optional[int] = None,
                     participant_roles: Optional[Dict[str, str]] = None,
                     metadata: Optional[Dict[str, Any]] = None) -> HistoricalEvent:
        """Registra un acontecimiento histórico real y enlaza sus causas previas bidireccionalmente."""
        self._counter += 1
        eid = f"evt_{tick:06d}_{self._counter:04d}"
        cause_list = list(causes or [])
        part_list = list(participants or [])
        loc_clean = location_id or "world"
        eff_region, eff_families, eff_witnesses, eff_roles = self._enrich_context(
            loc_clean, region or "global", part_list, list(families or []),
            list(witnesses or []), dict(participant_roles or {}),
        )
        prof_sources, prof_cert, prof_dur = self._DEFAULT_EVENT_PROFILES.get(
            event_type, (["simulator_state"], 1.0, 1)
        )
        eff_sources = list(sources) if sources else list(prof_sources)
        eff_cert = float(prof_cert) if certainty is None else float(certainty)
        eff_dur = max(1, int(prof_dur) if duration_ticks is None else int(duration_ticks))
        ev = HistoricalEvent(
            event_id=eid,
            event_type=event_type,
            tick=int(tick),
            calendar_year=int(calendar_year),
            duration_ticks=eff_dur,
            location_id=loc_clean,
            region=eff_region,
            participants=part_list,
            participant_roles=eff_roles,
            families=eff_families,
            institutions=list(institutions or []),
            action_summary=action_summary,
            preconditions=dict(preconditions or {}),
            causes=cause_list,
            consequences=list(consequences or []),
            evidence={
                "sources": eff_sources,
                "witnesses": eff_witnesses,
                "certainty": round(max(0.0, min(1.0, eff_cert)), 3),
            },
            perceptions={},
            metadata=dict(metadata or {}),
        )
        self.events[eid] = ev
        self.event_order.append(eid)

        # Enlazar automáticamente como consecuencia diferida/inmediata de cada evento causa existente (activo o archivado)
        for cid in cause_list:
            cause_ev = self.get_event(cid)
            if cause_ev and eid not in cause_ev.consequences:
                cause_ev.consequences.append(eid)

        # Archivar e indexar eventos antiguos sin destruir referencias causales activas (PFC §18.3)
        if len(self.event_order) > self.max_events:
            self._archive_oldest_event()

        return ev

    def _archive_oldest_event(self):
        """Mueve el evento más antiguo a `archived_events` + índice compacto sin romper `causes`/`consequences`."""
        if not self.event_order:
            return
        oldest_id = self.event_order.pop(0)
        old_ev = self.events.pop(oldest_id, None)
        if old_ev is None:
            return
        # Conservar evento en el archivo indexado para que trace_causal_ancestry/descendants nunca pierda enlaces
        self.archived_events[oldest_id] = old_ev
        self.archived_digests.append({
            "event_id": old_ev.event_id,
            "event_type": old_ev.event_type,
            "tick": old_ev.tick,
            "calendar_year": old_ev.calendar_year,
            "participants": list(old_ev.participants[:6]),
            "causes": list(old_ev.causes),
            "consequences": list(old_ev.consequences),
            "summary": old_ev.action_summary[:180],
        })
        if len(self.archived_digests) > 2000:
            self.archived_digests = self.archived_digests[-2000:]

    def link_causal_chain(self, cause_event_id: str, effect_event_id: str) -> bool:
        """Conecta una causa directa o diferida con un acontecimiento posterior (activos o archivados)."""
        c_ev = self.get_event(cause_event_id)
        e_ev = self.get_event(effect_event_id)
        if not c_ev or not e_ev or cause_event_id == effect_event_id:
            return False
        if cause_event_id not in e_ev.causes:
            e_ev.causes.append(cause_event_id)
        if effect_event_id not in c_ev.consequences:
            c_ev.consequences.append(effect_event_id)
        return True

    def find_recent_events_by_type(self,
                                   event_types: List[str],
                                   current_tick: Optional[int] = None,
                                   max_age_ticks: Optional[int] = None,
                                   region: Optional[str] = None,
                                   participant: Optional[str] = None,
                                   limit: int = 3) -> List[str]:
        """Devuelve hasta `limit` event_ids recientes que coincidan para encadenamiento causal automático."""
        wanted = set(event_types or [])
        p_low = participant.lower() if participant else None
        matched: List[str] = []
        for eid in reversed(self.event_order):
            ev = self.events.get(eid)
            if ev is None:
                continue
            if wanted and ev.event_type not in wanted:
                continue
            if current_tick is not None and max_age_ticks is not None:
                if (current_tick - ev.tick) > max_age_ticks or ev.tick > current_tick:
                    continue
            if region and ev.region not in (region, "global"):
                continue
            if p_low and not any(p_low == x.lower() for x in ev.participants):
                continue
            matched.append(eid)
            if len(matched) >= limit:
                break
        matched.reverse()
        return matched

    def record_perception(self, event_id: str, observer: str, belief_text: str,
                          tick: int, distortion_type: str = "interpretation") -> bool:
        """
        Registra lo que un personaje, familia o facción CREE que sucedió, sin alterar el hecho real.
        Permite propaganda, leyendas, malentendidos y disputas históricas (PDF 2 §10.4).
        """
        ev = self.get_event(event_id)
        if not ev:
            return False
        ev.perceptions[observer] = {
            "observer": observer,
            "belief": belief_text,
            "distortion_type": distortion_type,   # "accurate" | "interpretation" | "rumor" | "propaganda" | "legend"
            "recorded_tick": int(tick),
        }
        return True

    def propagate_social_perception(self,
                                    world_server: Any,
                                    event_id: str,
                                    observer: str,
                                    belief_text: str,
                                    tick: int,
                                    distortion_type: str = "rumor",
                                    target_entity: Optional[str] = None,
                                    trust_delta: float = -0.25,
                                    region: Optional[str] = None,
                                    record_indication: bool = True) -> Dict[str, Any]:
        """
        Difunde una percepción subjetiva o rumor en el tejido social con consecuencias reales
        (desconfianza comercial, reputación regional o memoria social) sin corromper el hecho objetivo (PFC §10.4).
        """
        ok = self.record_perception(event_id, observer, belief_text, tick, distortion_type=distortion_type)
        if not ok:
            return {"success": False, "error": f"Evento '{event_id}' no encontrado."}
        ev = self.get_event(event_id)
        eff_region = region or (ev.region if ev else "global")
        affected_agents: List[str] = []

        if target_entity and world_server is not None:
            cont = getattr(world_server, "continuity", None)
            if cont is not None and hasattr(cont, "update_regional_reputation"):
                cont.update_regional_reputation(
                    region=eff_region,
                    entity_name=target_entity,
                    delta=trust_delta,
                    reason=f"{distortion_type} de {observer}: {belief_text[:90]}",
                    tick=tick,
                )
            for aname, ag in list(getattr(world_server, "active_agents", {}).items()):
                if aname.lower() == target_entity.lower():
                    continue
                if len(affected_agents) >= 4:
                    break
                cx = getattr(ag.memory, "cortex", None)
                if cx is not None and hasattr(cx, "bi_temporal"):
                    pred = "alerta_estafa" if trust_delta <= -0.25 else "reputacion_comercial"
                    val = f"{distortion_type} ({observer}): {belief_text[:100]}"
                    cx.bi_temporal.assert_fact(
                        subject=target_entity,
                        predicate=pred,
                        object_value=val,
                        tick=tick,
                        source_type="social_transmission",
                        source_agent=observer,
                        confidence=0.45 if distortion_type in ("rumor", "propaganda", "legend") else 0.72,
                        tags=["percepcion_social", distortion_type],
                    )
                    affected_agents.append(aname)
        indication_event_id = None
        if record_indication and ev is not None and distortion_type in ("rumor", "propaganda", "legend"):
            cal_yr = (
                world_server.chronos.calendar_year
                if (world_server is not None and hasattr(world_server, "chronos"))
                else ev.calendar_year
            )
            ind_ev = self.record_event(
                event_type="rumor_indication",
                tick=tick,
                calendar_year=cal_yr,
                location_id=ev.location_id,
                region=eff_region,
                action_summary=(
                    f"Circulación social no confirmada ({distortion_type}, origen: {observer}): "
                    f"«{belief_text[:140]}»"
                ),
                causes=[event_id],
                sources=["oral_tradition", "unverified_rumor"],
                certainty=0.42 if distortion_type != "legend" else 0.38,
                duration_ticks=12,
                metadata={
                    "source_event_id": event_id,
                    "observer": observer,
                    "distortion_type": distortion_type,
                    "target_entity": target_entity,
                },
            )
            indication_event_id = ind_ev.event_id
        return {
            "success": True,
            "event_id": event_id,
            "indication_event_id": indication_event_id,
            "observer": observer,
            "distortion_type": distortion_type,
            "region": eff_region,
            "affected_agents": affected_agents,
        }

    def get_event(self, event_id: str) -> Optional[HistoricalEvent]:
        return self.events.get(event_id) or self.archived_events.get(event_id)

    def trace_causal_ancestry(self, event_id: str, max_depth: int = 8) -> List[Dict[str, Any]]:
        """Reconstruye hacia atrás todas las causas directas e indirectas (activas y archivadas)."""
        if self.get_event(event_id) is None:
            return []
        visited: Set[str] = {event_id}
        queue: deque = deque([(event_id, 0)])
        ancestors: List[Dict[str, Any]] = []
        while queue:
            cur_id, depth = queue.popleft()
            if depth >= max_depth:
                continue
            cur = self.get_event(cur_id)
            if not cur:
                continue
            for cid in cur.causes:
                cev = self.get_event(cid)
                if cev is not None and cid not in visited:
                    visited.add(cid)
                    ancestors.append({
                        "event_id": cid,
                        "depth": depth + 1,
                        "event_type": cev.event_type,
                        "tick": cev.tick,
                        "calendar_year": cev.calendar_year,
                        "action_summary": cev.action_summary,
                        "archived": cid in self.archived_events,
                    })
                    queue.append((cid, depth + 1))
        ancestors.sort(key=lambda x: (x["tick"], x["depth"]))
        return ancestors

    def trace_causal_descendants(self, event_id: str, max_depth: int = 8) -> List[Dict[str, Any]]:
        """Reconstruye hacia adelante todas las consecuencias inmediatas y diferidas (activas y archivadas)."""
        if self.get_event(event_id) is None:
            return []
        visited: Set[str] = {event_id}
        queue: deque = deque([(event_id, 0)])
        descendants: List[Dict[str, Any]] = []
        while queue:
            cur_id, depth = queue.popleft()
            if depth >= max_depth:
                continue
            cur = self.get_event(cur_id)
            if not cur:
                continue
            for eff_id in cur.consequences:
                eev = self.get_event(eff_id)
                if eev is not None and eff_id not in visited:
                    visited.add(eff_id)
                    descendants.append({
                        "event_id": eff_id,
                        "depth": depth + 1,
                        "event_type": eev.event_type,
                        "tick": eev.tick,
                        "calendar_year": eev.calendar_year,
                        "action_summary": eev.action_summary,
                        "archived": eff_id in self.archived_events,
                    })
                    queue.append((eff_id, depth + 1))
        descendants.sort(key=lambda x: (x["tick"], x["depth"]))
        return descendants

    def query_events(self,
                     event_type: Optional[str] = None,
                     participant: Optional[str] = None,
                     family: Optional[str] = None,
                     institution: Optional[str] = None,
                     region: Optional[str] = None,
                     location_id: Optional[str] = None,
                     tick_from: Optional[int] = None,
                     tick_to: Optional[int] = None,
                     min_certainty: float = 0.0,
                     limit: int = 200,
                     include_archived: bool = True) -> List[HistoricalEvent]:
        """Consulta filtrada y cronológicamente ordenada del registro histórico (activos y archivados)."""
        out: List[HistoricalEvent] = []
        p_low = participant.lower() if participant else None
        f_low = family.lower() if family else None
        ordered_stream: List[HistoricalEvent] = []
        if include_archived and self.archived_events:
            ordered_stream.extend(sorted(self.archived_events.values(), key=lambda e: (e.tick, e.event_id)))
        for eid in self.event_order:
            ev = self.events.get(eid)
            if ev is not None:
                ordered_stream.append(ev)
        for ev in ordered_stream:
            if event_type and ev.event_type != event_type:
                continue
            if tick_from is not None and ev.tick < tick_from:
                continue
            if tick_to is not None and ev.tick > tick_to:
                continue
            if region and ev.region != region:
                continue
            if location_id and ev.location_id != location_id:
                continue
            if ev.evidence.get("certainty", 1.0) < min_certainty:
                continue
            if p_low:
                in_part = any(p_low == x.lower() for x in ev.participants)
                in_wit = any(p_low == x.lower() for x in (ev.evidence.get("witnesses") or []))
                if not (in_part or in_wit):
                    continue
            if f_low and not any(f_low == x.lower() for x in ev.families):
                continue
            if institution and institution not in ev.institutions:
                continue
            out.append(ev)
        return out[-limit:] if limit > 0 else out

    def get_metrics(self) -> Dict[str, Any]:
        """Métricas de calidad histórica y causalidad (PDF 2 §18.1)."""
        total = len(self.events)
        if total == 0:
            return {
                "total_events": 0,
                "causal_linked_ratio": 0.0,
                "events_with_causes": 0,
                "events_with_consequences": 0,
                "events_with_divergent_perceptions": 0,
                "by_type": {},
            }
        with_causes = sum(1 for e in self.events.values() if e.causes)
        with_cons = sum(1 for e in self.events.values() if e.consequences)
        linked = sum(1 for e in self.events.values() if e.causes or e.consequences)
        with_perc = sum(
            1 for e in self.events.values()
            if any(p.get("distortion_type") != "accurate" for p in e.perceptions.values())
        )
        by_type: Dict[str, int] = {}
        certainty_bands = {"hecho_confirmado": 0, "testimonio": 0, "rumor_o_indicio": 0}
        distinct_sources: Set[str] = set()
        multi_tick_events = 0
        for e in self.events.values():
            by_type[e.event_type] = by_type.get(e.event_type, 0) + 1
            c_val = float(e.evidence.get("certainty", 1.0))
            if c_val >= 0.80:
                certainty_bands["hecho_confirmado"] += 1
            elif c_val >= 0.50:
                certainty_bands["testimonio"] += 1
            else:
                certainty_bands["rumor_o_indicio"] += 1
            for src in (e.evidence.get("sources") or []):
                distinct_sources.add(str(src))
            if int(getattr(e, "duration_ticks", 1)) > 1:
                multi_tick_events += 1
        return {
            "total_events": total,
            "archived_events_count": len(self.archived_events),
            "causal_linked_ratio": round(linked / total, 4),
            "events_with_causes": with_causes,
            "events_with_consequences": with_cons,
            "events_with_divergent_perceptions": with_perc,
            "certainty_bands": certainty_bands,
            "distinct_sources_count": len(distinct_sources),
            "multi_tick_events_count": multi_tick_events,
            "by_type": by_type,
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": HISTORY_SCHEMA_VERSION,
            "_counter": self._counter,
            "event_order": list(self.event_order),
            "events": [self.events[eid].to_dict() for eid in self.event_order if eid in self.events],
            "archived_events": [ev.to_dict() for ev in self.archived_events.values()],
            "archived_digests": list(self.archived_digests[-2000:]),
        }

    def load_dict(self, data: Dict[str, Any]):
        if not isinstance(data, dict):
            return
        self.events.clear()
        self.event_order.clear()
        self.archived_events.clear()
        self.archived_digests.clear()
        self._counter = int(data.get("_counter", 0))
        for raw in data.get("events", []):
            ev = HistoricalEvent.from_dict(raw)
            self.events[ev.event_id] = ev
            self.event_order.append(ev.event_id)
        for raw_a in data.get("archived_events", []):
            aev = HistoricalEvent.from_dict(raw_a)
            self.archived_events[aev.event_id] = aev
        self.archived_digests = list(data.get("archived_digests", []))
