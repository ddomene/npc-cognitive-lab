"""
El Historiador del Mundo: Crónicas Automáticas Basadas Estrictamente en Hechos
(`core/world_historian.py`) — v2 Bloque 2.

Implementa Parte II §16 del documento *Motor para cualquier época e historia emergente entre generaciones*:
  - Funciona estrictamente como LECTOR del mundo, nunca como autor secreto de hechos.
  - Genera vistas estructuradas y narrativas en 6 niveles:
    1. Biografía individual
    2. Historia familiar / generacional
    3. Historia local / regional
    4. Historia institucional
    5. Historia tecnológica y científica
    6. Historia global / crónica de época
  - Distingue siempre entre hechos confirmados, testimonios y percepciones/rumores divergentes,
    citando los `event_id` verificables y reflejando causalidad múltiple cuando existe.
"""
from typing import Any, Dict, List, Optional


class WorldHistorian:
    """Generador determinista de crónicas de solo lectura ancladas en `WorldHistoryEngine`."""

    def __init__(self, world_server: Any):
        self.world_server = world_server

    @staticmethod
    def _classify_certainty(certainty: float) -> str:
        if certainty >= 0.80:
            return "hecho_confirmado"
        if certainty >= 0.50:
            return "testimonio"
        return "rumor_o_indicio"

    def _compile_chronicle(self, level: str, subject: str, events: List[Any],
                           extra_facts: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        wh = getattr(self.world_server, "world_history", None)
        entries: List[Dict[str, Any]] = []
        paragraphs: List[str] = []
        source_ids: List[str] = []
        divergent_versions: List[Dict[str, Any]] = []

        for ev in events:
            cert = float(ev.evidence.get("certainty", 1.0))
            cert_label = self._classify_certainty(cert)
            source_ids.append(ev.event_id)

            # Causas múltiples explícitas (nunca simplificar si existen varias causas registradas)
            cause_summaries: List[str] = []
            if wh is not None:
                for cid in ev.causes:
                    cev = wh.get_event(cid)
                    if cev:
                        cause_summaries.append(f"[{cid}] {cev.action_summary}")
                    else:
                        cause_summaries.append(str(cid))

            entry = {
                "event_id": ev.event_id,
                "tick": ev.tick,
                "calendar_year": ev.calendar_year,
                "event_type": ev.event_type,
                "certainty": cert,
                "certainty_label": cert_label,
                "summary": ev.action_summary,
                "causes": cause_summaries,
                "consequences_count": len(ev.consequences),
                "participants": list(ev.participants),
            }
            entries.append(entry)

            cause_clause = ""
            if len(cause_summaries) == 1:
                cause_clause = f" Causa registrada: {cause_summaries[0]}."
            elif len(cause_summaries) > 1:
                cause_clause = f" Factores contribuyentes múltiples ({len(cause_summaries)}): {'; '.join(cause_summaries)}."

            paragraphs.append(
                f"[Año {ev.calendar_year} · T-{ev.tick} · {cert_label} · {ev.event_id}] {ev.action_summary}{cause_clause}"
            )

            for obs, pdata in ev.perceptions.items():
                if pdata.get("distortion_type") != "accurate":
                    divergent_versions.append({
                        "event_id": ev.event_id,
                        "observer": obs,
                        "distortion_type": pdata.get("distortion_type"),
                        "belief": pdata.get("belief"),
                    })

        if not paragraphs:
            narrative = f"No existen acontecimientos registrados todavía para {level} '{subject}'."
        else:
            narrative = "\n".join(paragraphs)
            if divergent_versions:
                notes = [
                    f"- Según {d['observer']} ({d['distortion_type']}, sobre {d['event_id']}): «{d['belief']}»"
                    for d in divergent_versions[:6]
                ]
                narrative += "\n\nVersiones y percepciones sociales registradas (separadas de los hechos):\n" + "\n".join(notes)

        return {
            "level": level,
            "subject": subject,
            "era_id": self.world_server.era_package.era_id,
            "current_calendar_year": self.world_server.chronos.calendar_year,
            "events_count": len(entries),
            "source_event_ids": source_ids,
            "entries": entries,
            "divergent_perceptions": divergent_versions,
            "extra_context": extra_facts or {},
            "narrative": narrative,
            "grounded_only_in_recorded_facts": True,
        }

    def generate_biography(self, npc_name: str) -> Dict[str, Any]:
        wh = self.world_server.world_history
        events = wh.query_events(participant=npc_name, limit=200)
        npc = self.world_server.npcs.get(npc_name, {})
        kin = getattr(self.world_server, "kinship", None)
        is_alive = npc.get("alive", True) and (npc_name not in getattr(kin, "deceased_npcs", {}))
        extra = {
            "role": npc.get("role"),
            "age": npc.get("age"),
            "alive": is_alive,
            "family_name": npc.get("family_name") or npc_name.split()[-1],
            "parents": list(kin.parents_of.get(npc_name, [])) if kin else [],
            "children": list(kin.children_of.get(npc_name, [])) if kin else [],
            "spouse": kin.spouses.get(npc_name) if kin else None,
        }
        return self._compile_chronicle("biography", npc_name, events, extra_facts=extra)

    def generate_family_history(self, family_name: str) -> Dict[str, Any]:
        wh = self.world_server.world_history
        events = wh.query_events(family=family_name, limit=250)
        kin = getattr(self.world_server, "kinship", None)
        fam_low = family_name.lower()
        members = [
            {
                "name": name,
                "alive": n.get("alive", True) and (name not in getattr(kin, "deceased_npcs", {})),
                "parents": list(kin.parents_of.get(name, [])) if kin else [],
                "children": list(kin.children_of.get(name, [])) if kin else [],
            }
            for name, n in self.world_server.npcs.items()
            if (n.get("family_name") or n.get("family") or name.split()[-1]).lower() == fam_low
        ]
        cont = getattr(self.world_server, "continuity", None)
        rep = cont.inherited_reputations.get(family_name, {}) if cont else {}
        return self._compile_chronicle(
            "family_history",
            family_name,
            events,
            extra_facts={"members": members, "inherited_reputation": rep},
        )

    def generate_local_history(self, region_or_location: str) -> Dict[str, Any]:
        wh = self.world_server.world_history
        by_region = wh.query_events(region=region_or_location, limit=250)
        by_loc = wh.query_events(location_id=region_or_location, limit=250)
        merged_map = {e.event_id: e for e in (by_region + by_loc)}
        events = sorted(merged_map.values(), key=lambda e: (e.tick, e.event_id))
        return self._compile_chronicle("local_history", region_or_location, events)

    def generate_institutional_history(self, institution_id: str) -> Dict[str, Any]:
        wh = self.world_server.world_history
        events = wh.query_events(institution=institution_id, limit=250)
        cont = getattr(self.world_server, "continuity", None)
        inst = cont.institutions.get(institution_id) if cont else None
        extra = {
            "name": inst.name if inst else institution_id,
            "status": inst.status if inst else "unknown",
            "stored_docs_count": len(inst.stored_doc_ids) if inst else 0,
            "members": list(inst.members) if inst else [],
        }
        return self._compile_chronicle("institutional_history", institution_id, events, extra_facts=extra)

    def generate_technological_history(self, tech_id: Optional[str] = None) -> Dict[str, Any]:
        wh = self.world_server.world_history
        sci_types = {"discovery", "invention", "innovation", "knowledge_transmission", "rule_extension"}
        events = [
            ev for ev in wh.query_events(limit=400)
            if ev.event_type in sci_types
            and (tech_id is None or ev.metadata.get("tech_id") == tech_id)
        ]
        sci = getattr(self.world_server, "science", None)
        extra = {}
        if sci is not None:
            if tech_id and tech_id in sci.technologies:
                extra["technology"] = sci.technologies[tech_id].to_dict()
            else:
                extra["technologies_count"] = len(sci.technologies)
                extra["validated_count"] = sum(
                    1 for t in sci.technologies.values()
                    if t.maturity in ("validated", "reproducible", "industrializable", "diffused")
                )
        return self._compile_chronicle(
            "technological_history",
            tech_id or "all_technologies",
            events,
            extra_facts=extra,
        )

    def generate_global_chronicle(self, tick_from: int = 0, tick_to: Optional[int] = None) -> Dict[str, Any]:
        wh = self.world_server.world_history
        events = wh.query_events(tick_from=tick_from, tick_to=tick_to, limit=400)
        return self._compile_chronicle(
            "global_history",
            self.world_server.scenario.name,
            events,
            extra_facts={"history_metrics": wh.get_metrics()},
        )
