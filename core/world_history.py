"""
Motor de Acontecimientos Históricos y Cadenas Causales (`core/world_history.py`) — v2 Bloque 2.

Implementa Parte II §§9–10 del documento *Motor para cualquier época e historia emergente entre generaciones*:
  - Registro estructurado de acontecimientos verificables (`HistoricalEvent`) con causas directas e
    indirectas múltiples, consecuencias inmediatas y diferidas, condiciones previas y evidencia.
  - Separación estricta entre el HECHO REAL registrado por el simulador y la PERCEPCIÓN SOCIAL
    (lo que cada NPC, familia o facción cree que ocurrió: rumores, propaganda, leyendas).
  - Reconstrucción de grafos causales (ancestros y descendientes) y métricas de trazabilidad histórica.
"""
from dataclasses import dataclass, field, asdict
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
        return cls(**data)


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
                     certainty: float = 1.0,
                     duration_ticks: int = 1,
                     metadata: Optional[Dict[str, Any]] = None) -> HistoricalEvent:
        """Registra un acontecimiento histórico real y enlaza sus causas previas bidireccionalmente."""
        self._counter += 1
        eid = f"evt_{tick:06d}_{self._counter:04d}"
        cause_list = list(causes or [])
        ev = HistoricalEvent(
            event_id=eid,
            event_type=event_type,
            tick=int(tick),
            calendar_year=int(calendar_year),
            duration_ticks=int(duration_ticks),
            location_id=location_id or "world",
            region=region or "global",
            participants=list(participants or []),
            families=list(families or []),
            institutions=list(institutions or []),
            action_summary=action_summary,
            preconditions=dict(preconditions or {}),
            causes=cause_list,
            consequences=list(consequences or []),
            evidence={
                "sources": list(sources or ["simulator_state"]),
                "witnesses": list(witnesses or []),
                "certainty": round(max(0.0, min(1.0, float(certainty))), 3),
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
                                    region: Optional[str] = None) -> Dict[str, Any]:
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
        return {
            "success": True,
            "event_id": event_id,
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
                     limit: int = 200) -> List[HistoricalEvent]:
        """Consulta filtrada y cronológicamente ordenada del registro histórico."""
        out: List[HistoricalEvent] = []
        p_low = participant.lower() if participant else None
        f_low = family.lower() if family else None
        for eid in self.event_order:
            ev = self.events.get(eid)
            if not ev:
                continue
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
            if p_low and not any(p_low == x.lower() for x in ev.participants):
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
        for e in self.events.values():
            by_type[e.event_type] = by_type.get(e.event_type, 0) + 1
        return {
            "total_events": total,
            "archived_events_count": len(self.archived_events),
            "causal_linked_ratio": round(linked / total, 4),
            "events_with_causes": with_causes,
            "events_with_consequences": with_cons,
            "events_with_divergent_perceptions": with_perc,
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
