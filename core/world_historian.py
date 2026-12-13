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
                           extra_facts: Optional[Dict[str, Any]] = None,
                           format_mode: str = "structured") -> Dict[str, Any]:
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
            chapters: List[Dict[str, Any]] = []
        elif format_mode == "narrative":
            # Síntesis narrativa por capítulos causales agrupados (PFC §16.4): prosa fluida citando event_ids verificables
            chapters = self._build_causal_chapters(events, wh)
            chap_blocks: List[str] = []
            for idx, ch in enumerate(chapters, 1):
                chap_blocks.append(f"Capítulo {idx} — {ch['title']} ({ch['year_span']}):\n{ch['prose']}")
            narrative = "\n\n".join(chap_blocks)
            if divergent_versions:
                notes = [
                    f"- Según {d['observer']} ({d['distortion_type']}, sobre {d['event_id']}): «{d['belief']}»"
                    for d in divergent_versions[:6]
                ]
                narrative += "\n\nVersiones y percepciones sociales registradas (separadas de los hechos):\n" + "\n".join(notes)
        else:
            chapters = []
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
            "format": format_mode,
            "era_id": self.world_server.era_package.era_id,
            "current_calendar_year": self.world_server.chronos.calendar_year,
            "events_count": len(entries),
            "source_event_ids": source_ids,
            "entries": entries,
            "chapters": chapters,
            "divergent_perceptions": divergent_versions,
            "extra_context": extra_facts or {},
            "narrative": narrative,
            "grounded_only_in_recorded_facts": True,
        }

    @staticmethod
    def _build_causal_chapters(events: List[Any], wh: Optional[Any]) -> List[Dict[str, Any]]:
        """Agrupa eventos conectados causalmente en capítulos narrativos verificables (PFC §16.4)."""
        if not events:
            return []
        ev_by_id = {e.event_id: e for e in events}
        parent_map: Dict[str, str] = {}

        def _find(x: str) -> str:
            while parent_map.get(x, x) != x:
                parent_map[x] = parent_map.get(parent_map[x], parent_map[x])
                x = parent_map[x]
            return x

        def _union(a: str, b: str):
            ra, rb = _find(a), _find(b)
            if ra != rb:
                parent_map[rb] = ra

        for e in events:
            parent_map.setdefault(e.event_id, e.event_id)
            for c in e.causes:
                if c in ev_by_id:
                    _union(c, e.event_id)
            for eff in e.consequences:
                if eff in ev_by_id:
                    _union(e.event_id, eff)

        groups: Dict[str, List[Any]] = {}
        for e in events:
            groups.setdefault(_find(e.event_id), []).append(e)

        chapters: List[Dict[str, Any]] = []
        # Agrupar cadenas causales reales primero y agrupar eventos sueltos por bloques de época
        loose: List[Any] = []
        for grp in sorted(groups.values(), key=lambda g: g[0].tick):
            grp_sorted = sorted(grp, key=lambda x: (x.tick, x.event_id))
            if len(grp_sorted) == 1:
                loose.append(grp_sorted[0])
                continue
            y0, y1 = grp_sorted[0].calendar_year, grp_sorted[-1].calendar_year
            span = f"Año {y0}" if y0 == y1 else f"Años {y0}–{y1}"
            sentences: List[str] = []
            for idx, ev in enumerate(grp_sorted):
                prefix = "Como consecuencia directa, en " if (idx > 0 and ev.causes) else "En "
                sentences.append(f"{prefix}el año {ev.calendar_year} [{ev.event_id}], {ev.action_summary}")
            chapters.append({
                "title": f"Cadena causal ({grp_sorted[0].event_type} → {grp_sorted[-1].event_type})",
                "year_span": span,
                "event_ids": [e.event_id for e in grp_sorted],
                "prose": " ".join(sentences),
            })
        if loose:
            loose.sort(key=lambda x: (x.tick, x.event_id))
            y0, y1 = loose[0].calendar_year, loose[-1].calendar_year
            span = f"Año {y0}" if y0 == y1 else f"Años {y0}–{y1}"
            prose = " ".join(f"En el año {e.calendar_year} [{e.event_id}], {e.action_summary}" for e in loose)
            chapters.append({
                "title": "Acontecimientos cronológicos del periodo",
                "year_span": span,
                "event_ids": [e.event_id for e in loose],
                "prose": prose,
            })
        return chapters

    def generate_biography(self, npc_name: str, format_mode: str = "structured") -> Dict[str, Any]:
        wh = self.world_server.world_history
        events = wh.query_events(participant=npc_name, limit=200)
        npc = self.world_server.npcs.get(npc_name, {})
        kin = getattr(self.world_server, "kinship", None)
        is_alive = npc.get("alive", True) and (npc_name not in getattr(kin, "deceased_npcs", {}))
        extra = {
            "role": npc.get("role"),
            "age": npc.get("age"),
            "career_tier": npc.get("career_tier"),
            "alive": is_alive,
            "family_name": npc.get("family_name") or npc.get("family") or npc_name.split()[-1],
            "parents": list(kin.parents_of.get(npc_name, [])) if kin else [],
            "children": list(kin.children_of.get(npc_name, [])) if kin else [],
            "spouse": kin.spouses.get(npc_name) if kin else None,
        }
        return self._compile_chronicle("biography", npc_name, events, extra_facts=extra, format_mode=format_mode)

    def generate_family_history(self, family_name: str, format_mode: str = "structured") -> Dict[str, Any]:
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
            format_mode=format_mode,
        )

    def generate_local_history(self, region_or_location: str, format_mode: str = "structured") -> Dict[str, Any]:
        wh = self.world_server.world_history
        by_region = wh.query_events(region=region_or_location, limit=250)
        by_loc = wh.query_events(location_id=region_or_location, limit=250)
        merged_map = {e.event_id: e for e in (by_region + by_loc)}
        events = sorted(merged_map.values(), key=lambda e: (e.tick, e.event_id))
        return self._compile_chronicle("local_history", region_or_location, events, format_mode=format_mode)

    def generate_institutional_history(self, institution_id: str, format_mode: str = "structured") -> Dict[str, Any]:
        wh = self.world_server.world_history
        events = wh.query_events(institution=institution_id, limit=250)
        cont = getattr(self.world_server, "continuity", None)
        inst = cont.institutions.get(institution_id) if cont else None
        extra = {
            "name": inst.name if inst else institution_id,
            "kind": inst.kind if inst else "unknown",
            "status": inst.status if inst else "unknown",
            "stored_docs_count": len(inst.stored_doc_ids) if inst else 0,
            "members": list(inst.members) if inst else [],
        }
        return self._compile_chronicle(
            "institutional_history", institution_id, events, extra_facts=extra, format_mode=format_mode
        )

    def generate_technological_history(self, tech_id: Optional[str] = None, format_mode: str = "structured") -> Dict[str, Any]:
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
            format_mode=format_mode,
        )

    def generate_global_chronicle(self, tick_from: int = 0, tick_to: Optional[int] = None,
                                  format_mode: str = "structured") -> Dict[str, Any]:
        wh = self.world_server.world_history
        events = wh.query_events(tick_from=tick_from, tick_to=tick_to, limit=400)
        return self._compile_chronicle(
            "global_history",
            self.world_server.scenario.name,
            events,
            extra_facts={"history_metrics": wh.get_metrics()},
            format_mode=format_mode,
        )

    def compute_pfc_history_metrics(self) -> Dict[str, Any]:
        """
        Calcula las 5 familias de métricas de evaluación histórica del documento PFC (§18.1):
        trazabilidad causal, coherencia biográfica (0 contradicciones), continuidad generacional,
        evolución cultural/institucional y diversidad histórica.
        """
        ws = self.world_server
        wh = ws.world_history
        cont = ws.continuity
        kin = getattr(ws, "kinship", None)
        ms = getattr(ws, "multi_society", None)

        h_metrics = wh.get_metrics()
        all_evs = list(wh.events.values()) + list(wh.archived_events.values())

        # 1. Trazabilidad causal (verifica también que ningún cause_id apunte a un evento inexistente)
        broken_links = 0
        total_links = 0
        for ev in all_evs:
            for cid in ev.causes:
                total_links += 1
                if wh.get_event(cid) is None:
                    broken_links += 1

        # 2. Coherencia biográfica (cero contradicciones: ningún fallecido activo tras su tick de muerte, ningún hijo mayor que progenitor)
        contradictions: List[str] = []
        deceased_map = getattr(kin, "deceased_npcs", {}) if kin else {}
        for d_name, d_info in deceased_map.items():
            d_tick = int(d_info.get("death_tick", d_info.get("died_tick", 0)))
            if d_name in ws.npcs and ws.npcs[d_name].get("alive", True):
                contradictions.append(f"fallecido_aun_vivo:{d_name}")
            for ev in wh.events.values():
                if ev.tick > d_tick and d_name in ev.participants and ev.event_type not in ("death_legacy", "knowledge_transmission", "cultural_shift"):
                    contradictions.append(f"accion_postmortem:{d_name}@{ev.event_id}")
        if kin is not None:
            for child, parents in kin.parents_of.items():
                if child in ws.npcs:
                    c_age = int(ws.npcs[child].get("age", 0))
                    for par in parents:
                        if par in ws.npcs and int(ws.npcs[par].get("age", 99)) <= c_age:
                            contradictions.append(f"hijo_mayor_que_progenitor:{child}>={par}")

        # 3. Continuidad generacional
        legacies = cont.legacy_records
        zero_auto_cloned = all(
            not (l.get("layers", {}).get("cientifica_tecnologica", {}).get("skills_auto_cloned_to_heir", False))
            for l in legacies
        )
        vocational_variations = sum(1 for e in all_evs if e.event_type == "generational_variation")
        biographical_milestones = sum(1 for e in all_evs if e.event_type == "biographical_milestone")

        # 4. Evolución cultural e institucional
        active_practices = sum(1 for p in cont.cultural_practices.values() if not p.is_extinct)
        extinct_practices = sum(1 for p in cont.cultural_practices.values() if p.is_extinct)
        reinterpretations_total = sum(len(p.reinterpretations) for p in cont.cultural_practices.values())
        active_inst = sum(1 for i in cont.institutions.values() if i.status == "active")
        dissolved_inst = sum(1 for i in cont.institutions.values() if i.status != "active")
        evolved_schools = sum(1 for i in cont.institutions.values() if i.kind == "school")

        # 5. Diversidad histórica y multi-sociedad
        distinct_event_types = sorted({e.event_type for e in all_evs})
        ms_ov = ms.get_overview() if ms is not None else {}

        return {
            "era_id": ws.era_package.era_id,
            "scenario_id": ws.scenario.scenario_id,
            "calendar_year": ws.chronos.calendar_year,
            "causal_traceability": {
                "total_events_active": h_metrics["total_events"],
                "archived_events_count": h_metrics.get("archived_events_count", 0),
                "causal_linked_ratio": h_metrics["causal_linked_ratio"],
                "total_causal_edges": total_links,
                "broken_causal_edges": broken_links,
                "integrity_ok": broken_links == 0,
            },
            "biographical_coherence": {
                "contradictions_count": len(contradictions),
                "contradictions_sample": contradictions[:10],
                "coherence_score": 1.0 if not contradictions else round(max(0.0, 1.0 - len(contradictions) * 0.1), 3),
            },
            "generational_continuity": {
                "legacies_processed": len(legacies),
                "documents_count": len(cont.documents),
                "lost_knowledge_count": len(cont.lost_knowledge_records),
                "vocational_variations_count": vocational_variations,
                "biographical_milestones_count": biographical_milestones,
                "zero_auto_cloned_skills": zero_auto_cloned,
                "regional_reputation_regions": len(cont.regional_reputations),
            },
            "cultural_and_institutional_evolution": {
                "active_practices": active_practices,
                "extinct_practices": extinct_practices,
                "reinterpretations_total": reinterpretations_total,
                "institutions_active": active_inst,
                "institutions_dissolved": dissolved_inst,
                "evolved_schools_count": evolved_schools,
            },
            "historical_diversity": {
                "distinct_event_types_count": len(distinct_event_types),
                "distinct_event_types": distinct_event_types,
                "events_with_divergent_perceptions": h_metrics["events_with_divergent_perceptions"],
                "multi_society_era_lag": bool(ms_ov.get("has_asynchronous_era_lag", False)),
                "multi_society_hybrid_techs": int(ms_ov.get("hybrid_technologies_count", 0)),
            },
        }
