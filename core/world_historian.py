"""
El Historiador del Mundo: Crónicas Forenses y Narrativas Basadas Estrictamente en Hechos
(`core/world_historian.py`) — v2 Bloques 2, 13 y 14.

Implementa integralmente Parte II §16 del documento *Motor para cualquier época e historia
emergente entre generaciones*:
  - Estrictamente de SOLO LECTURA: nunca modifica el mundo ni inventa sucesos.
  - 6 niveles de narración sobre hechos activos y archivados (`include_archived=True`):
      1. Biografía individual (vivos y antepasados fallecidos con legado en 7 capas)
      2. Historia familiar / genealógica (vivos + fallecidos, generaciones, alianzas, herencias)
      3. Historia local / regional (bioma + salas + obras + coexistencia de épocas)
      4. Historia institucional (fundación, evolución, sucesión, archivos, disolución)
      5. Historia científica y tecnológica (investigaciones, hipótesis falsadas/confirmadas,
         ensayos, iteraciones v1->v2, obsolescencia y redescubrimiento)
      6. Historia global / crónica de época (incl. multi-sociedad y coexistencia)
  - 6 estilos editoriales (§16.1): `cronica`, `biografia`, `informe`, `genealogia`,
    `historia_regional`, `resumen_politico`.
  - Distinción rigurosa causalidad vs. mera presencia (§16.3): separa actores, afectados y testigos.
  - Expediente forense por acontecimiento (`reconstruct_event_dossier`) con contraste
    Hecho Objetivo del Simulador vs. Percepciones/Rumores/Propaganda (§10.4, §16.3).
  - Verificador matemático anti-alucinación (`audit_chronicle_grounding`) con redacción
    opcional asistida por LLM local sometida a Fact-Checking Gate determinista.
  - Exportación profesional (`markdown`, `html`, `json`) y catálogo interactivo de sujetos.
"""
import logging
import re
from typing import Any, Dict, List, Optional, Set

from core.historian_exporter import (
    export_chronicle as _export_chronicle_file,
    export_event_dossier as _export_event_dossier_file,
)

logger = logging.getLogger(__name__)

HISTORIAN_STYLES = (
    "cronica",
    "biografia",
    "informe",
    "genealogia",
    "historia_regional",
    "resumen_politico",
)

_EVENT_ID_RE = re.compile(r"\bevt_\d+_\d+\b")
_YEAR_RE = re.compile(
    r"\b(?:año|años)\s+(-?\d{1,5})\b|\b(?:en|hacia|desde|hasta|durante)\s+(?:el\s+)?(\d{3,4})\b",
    re.IGNORECASE,
)


class WorldHistorian:
    """Generador forense y narrativo de crónicas de solo lectura ancladas en `WorldHistoryEngine`."""

    def __init__(self, world_server: Any):
        self.world_server = world_server

    @staticmethod
    def _classify_certainty(certainty: float) -> str:
        if certainty >= 0.80:
            return "hecho_confirmado"
        if certainty >= 0.50:
            return "testimonio"
        return "rumor_o_indicio"

    @staticmethod
    def _classify_participant_roles(ev: Any) -> Dict[str, List[str]]:
        """Separa estrictamente protagonistas/actores, afectados y testigos presenciales (PFC §16.3)."""
        roles_map = getattr(ev, "participant_roles", None) or {}
        witnesses_ev = list((ev.evidence or {}).get("witnesses") or [])
        actors: List[str] = []
        affected: List[str] = []
        witnesses: List[str] = list(witnesses_ev)
        other: List[str] = []

        for p in ev.participants:
            r = str(roles_map.get(p, "participant")).lower()
            if r == "witness":
                if p not in witnesses:
                    witnesses.append(p)
            elif r in ("affected", "victim", "patient", "ward", "debtor"):
                if p not in affected:
                    affected.append(p)
            elif r in ("actor", "proposer", "buyer", "seller", "patron_builder", "guardian", "spouse", "learner", "inventor", "creditor", "founder"):
                if p not in actors:
                    actors.append(p)
            else:
                if p not in other:
                    other.append(p)
        for p, r in roles_map.items():
            if str(r).lower() == "witness" and p not in witnesses:
                witnesses.append(p)
        return {"actors": actors, "affected": affected, "witnesses": witnesses, "other": other}

    def audit_chronicle_grounding(self, narrative_text: str, events: List[Any],
                                  engine_mode: str = "deterministic",
                                  hallucinations_blocked: int = 0) -> Dict[str, Any]:
        """
        Verificador matemático anti-alucinación (PFC §16.3, §18.3):
        comprueba que cada `[evt_...]` y año citado en la narrativa existe realmente en `WorldHistory`.
        """
        wh = getattr(self.world_server, "world_history", None)
        source_ids: Set[str] = {e.event_id for e in events}
        valid_years: Set[int] = {int(e.calendar_year) for e in events}
        if wh is not None:
            for ev_all in wh.events.values():
                valid_years.add(int(ev_all.calendar_year))
            for ev_arch in wh.archived_events.values():
                valid_years.add(int(ev_arch.calendar_year))
        valid_years.add(int(self.world_server.chronos.calendar_year))
        if hasattr(self.world_server.chronos, "start_year"):
            valid_years.add(int(self.world_server.chronos.start_year))

        cited_ids = list(dict.fromkeys(_EVENT_ID_RE.findall(narrative_text or "")))
        invalid_ids = [
            cid for cid in cited_ids
            if (cid not in source_ids) and (wh is None or wh.get_event(cid) is None)
        ]
        cited_years = [int(m[0] or m[1]) for m in _YEAR_RE.findall(narrative_text or "") if (m[0] or m[1])]
        unsupported_years = [y for y in cited_years if valid_years and y not in valid_years]

        notes: List[str] = []
        if events and not cited_ids:
            notes.append("La narrativa no incluyó citas explícitas de event_id verificables.")
        if invalid_ids:
            notes.append(f"Se detectaron {len(invalid_ids)} identificadores de evento inexistentes: {invalid_ids[:5]}.")
        if unsupported_years:
            notes.append(f"Se detectaron años fuera del registro verificado: {unsupported_years[:5]}.")

        passed = (len(invalid_ids) == 0) and (len(unsupported_years) == 0) and (not events or len(cited_ids) >= 1)
        if not events:
            score = 1.0
            passed = True
        else:
            valid_cnt = max(0, len(cited_ids) - len(invalid_ids))
            denom = max(1, len(cited_ids) + len(unsupported_years))
            score = round(valid_cnt / float(denom), 4) if cited_ids else 0.0

        return {
            "passed": passed,
            "grounding_score": score,
            "cited_event_ids_count": len(cited_ids),
            "source_events_count": len(events),
            "invalid_citations": invalid_ids,
            "unsupported_years": unsupported_years,
            "hallucinations_blocked": int(hallucinations_blocked),
            "engine_mode": engine_mode,
            "notes": notes,
        }

    def _try_llm_verified_polish(self, style: str, level: str, subject: str,
                                 events: List[Any], deterministic_text: str) -> Dict[str, Any]:
        """
        Redacción opcional asistida por LLM local sometida a Fact-Checking Gate determinista:
        si el LLM inventa cualquier `event_id`, año o no cita los hechos registrados, se descarta
        y se devuelve el texto determinista verificado con registro de alucinación bloqueada.
        """
        llm = getattr(self.world_server, "llm_client", None)
        if llm is None or not getattr(llm, "enable_local_llm", False):
            return {"text": deterministic_text, "engine_mode": "deterministic", "hallucinations_blocked": 0}

        facts_lines = [
            f"- [{e.event_id}] Año {e.calendar_year} ({e.event_type}, certeza={e.evidence.get('certainty', 1.0):.2f}): "
            f"{e.action_summary} | causas={e.causes}"
            for e in events[-25:]
        ]
        prompt = (
            f"Redacta un texto breve en español con estilo '{style}' ({level} de '{subject}') "
            f"usando EXCLUSIVAMENTE los hechos verificados listados abajo.\n"
            f"REGLAS ESTRICTAS:\n"
            f"1. Cita obligatoriamente los identificadores exactos [evt_...] en cada afirmación.\n"
            f"2. NO inventes fechas, nombres, causas ni eventos que no figuren en la lista.\n"
            f"3. Si un personaje solo aparece como testigo, no afirmes que provocó el hecho.\n\n"
            f"HECHOS VERIFICADOS:\n" + "\n".join(facts_lines)
        )
        try:
            draft = llm.generate_response(
                system_prompt="Eres un historiador forense estricto. Solo redactas hechos verificables citando [evt_...].",
                user_prompt=prompt,
                temperature=0.2,
                max_tokens=550,
            )
        except Exception as exc:
            logger.debug("LLM no disponible para redacción verificada del Historiador: %s", exc)
            return {"text": deterministic_text, "engine_mode": "deterministic", "hallucinations_blocked": 0}

        if not draft or not isinstance(draft, str) or len(draft.strip()) < 25:
            return {"text": deterministic_text, "engine_mode": "deterministic", "hallucinations_blocked": 0}

        check = self.audit_chronicle_grounding(draft.strip(), events, engine_mode="llm_verified")
        if check["passed"] and check["cited_event_ids_count"] >= 1:
            return {"text": draft.strip(), "engine_mode": "llm_verified", "hallucinations_blocked": 0}
        return {
            "text": deterministic_text,
            "engine_mode": "llm_fallback_deterministic",
            "hallucinations_blocked": max(1, len(check["invalid_citations"]) + len(check["unsupported_years"])),
            "blocked_reasons": list(check.get("notes") or []),
        }

    def polish_chronicle_unlocked(self, chronicle: Dict[str, Any], events_snapshot: List[Any]) -> Dict[str, Any]:
        """
        Ejecuta la redacción opcional asistida por LLM y su Fact-Checking Gate fuera de `state_lock` (H4).
        """
        if not events_snapshot:
            return chronicle
        polish = self._try_llm_verified_polish(
            style=str(chronicle.get("style", "cronica")),
            level=str(chronicle.get("level", "global_history")),
            subject=str(chronicle.get("subject", "Mundo")),
            events=events_snapshot,
            deterministic_text=str(chronicle.get("narrative", "")),
        )
        new_text = polish["text"]
        audit = self.audit_chronicle_grounding(
            new_text,
            events_snapshot,
            engine_mode=polish["engine_mode"],
            hallucinations_blocked=polish["hallucinations_blocked"],
        )
        if polish.get("blocked_reasons"):
            audit["blocked_reasons"] = list(polish["blocked_reasons"])
        return {
            **chronicle,
            "narrative": new_text,
            "grounding_audit": audit,
        }

    def _render_style_prose(self, style: str, level: str, subject: str,
                            events: List[Any], chapters: List[Dict[str, Any]],
                            extra_facts: Dict[str, Any],
                            divergent_versions: List[Dict[str, Any]]) -> str:
        """Genera redacción determinista diferenciada según los 6 estilos editoriales de PFC §16.1."""
        if not events and not extra_facts:
            return f"No existen acontecimientos registrados todavía para {level} '{subject}'."

        header_lines: List[str] = []
        era_name = getattr(self.world_server.era_package, "name", self.world_server.era_package.era_id)

        if style == "biografia":
            alive_txt = "Vivo" if extra_facts.get("alive", True) else f"Fallecido (✝ {extra_facts.get('cause_of_death', 'vejez')})"
            header_lines.append(
                f"RETRATO BIOGRÁFICO DE {subject.upper()} — {era_name}\n"
                f"Estado: {alive_txt} | Oficio: {extra_facts.get('role') or 'No registrado'} | "
                f"Edad: {extra_facts.get('age') if extra_facts.get('age') is not None else '—'} | "
                f"Familia: {extra_facts.get('family_name') or '—'} | Estadio: {extra_facts.get('career_tier') or '—'}"
            )
            if extra_facts.get("parents") or extra_facts.get("children") or extra_facts.get("spouse"):
                header_lines.append(
                    f"Red familiar: progenitores={extra_facts.get('parents') or ['—']}, "
                    f"cónyuge={extra_facts.get('spouse') or 'ninguno'}, "
                    f"descendencia={extra_facts.get('children') or ['ninguna']}."
                )
            role_stats = extra_facts.get("participation_breakdown") or {}
            if role_stats:
                header_lines.append(
                    f"Desglose causal (§16.3): protagonista/actor en {role_stats.get('protagonist_count', 0)} hechos, "
                    f"afectado en {role_stats.get('affected_count', 0)}, "
                    f"mero testigo presencial en {role_stats.get('witness_only_count', 0)} (sin atribución causal)."
                )
        elif style == "genealogia":
            mems = extra_facts.get("members") or []
            living = sum(1 for m in mems if m.get("alive"))
            deceased = len(mems) - living
            max_gen = max((int(m.get("generation", 1)) for m in mems), default=1)
            header_lines.append(
                f"MEMORIA GENEALÓGICA DEL LINAJE '{subject}' — {era_name}\n"
                f"Miembros registrados: {len(mems)} ({living} vivos, {deceased} fallecidos ✝) · "
                f"Profundidad: {max_gen} generación(es) · "
                f"Reputación heredada: {(extra_facts.get('inherited_reputation') or {}).get('score', 0.5)}"
            )
            if mems:
                tree_lines = [
                    f"  - Gen {m.get('generation', 1)} · {'●' if m.get('alive') else '✝'} {m['name']} "
                    f"({m.get('role') or 'Habitante'})"
                    + (f" · padres: {', '.join(m['parents'])}" if m.get("parents") else "")
                    + (f" · hijos: {', '.join(m['children'])}" if m.get("children") else "")
                    for m in mems[:20]
                ]
                header_lines.append("Árbol familiar documentado:\n" + "\n".join(tree_lines))
        elif style == "informe":
            by_type: Dict[str, int] = {}
            linked_cnt = 0
            cert_sum = 0.0
            for e in events:
                by_type[e.event_type] = by_type.get(e.event_type, 0) + 1
                if e.causes or e.consequences:
                    linked_cnt += 1
                cert_sum += float(e.evidence.get("certainty", 1.0))
            avg_cert = round((cert_sum / len(events)) * 100.0, 1) if events else 100.0
            top_types = ", ".join(f"{k}={v}" for k, v in sorted(by_type.items(), key=lambda x: -x[1])[:8])
            header_lines.append(
                f"INFORME FORENSE DE HISTORIA VERIFICABLE — {subject} ({era_name})\n"
                f"Eventos analizados: {len(events)} | Enlazados causalmente: {linked_cnt} | "
                f"Certeza documental media: {avg_cert}% | Percepciones divergentes: {len(divergent_versions)}\n"
                f"Distribución por categoría: {top_types or 'sin eventos'}."
            )
        elif style == "historia_regional":
            header_lines.append(
                f"HISTORIA TERRITORIAL Y LOCAL — {subject} ({era_name})\n"
                f"Salas en territorio: {extra_facts.get('locations_count', 0)} | "
                f"Obras completadas: {extra_facts.get('built_plots_count', 0)} | "
                f"Coexistencia de época: {extra_facts.get('era_coexistence_status', 'integrada')}"
            )
        elif style == "resumen_politico":
            pol_evs = [e for e in events if e.event_type in ("political_law", "political_decision", "era_transition", "institution_change", "conflict", "society_divergence")]
            header_lines.append(
                f"RESUMEN POLÍTICO E INSTITUCIONAL — {subject} ({era_name})\n"
                f"Hechos políticos/institucionales/conflictos: {len(pol_evs)} de {len(events)} eventos totales | "
                f"Disenso/propaganda documentada: {len(divergent_versions)}"
            )

        body_blocks: List[str] = []
        if chapters:
            for idx, ch in enumerate(chapters, 1):
                body_blocks.append(f"Capítulo {idx} — {ch['title']} ({ch['year_span']}):\n{ch['prose']}")
        elif events:
            for ev in events:
                cert_lbl = self._classify_certainty(float(ev.evidence.get("certainty", 1.0)))
                body_blocks.append(f"[Año {ev.calendar_year} · T-{ev.tick} · {cert_lbl} · {ev.event_id}] {ev.action_summary}")

        # Bloque de legado individual vs. colectivo en biografías de fallecidos (PFC §13.2)
        legacy = extra_facts.get("legacy")
        if isinstance(legacy, dict):
            body_blocks.append(
                "Legado Documentado (§13.2):\n"
                f"  • Legado individual: {legacy.get('individual_legacy', '—')}\n"
                f"  • Legado colectivo: {legacy.get('collective_legacy', '—')}"
            )

        sections = [s for s in ("\n\n".join(header_lines), "\n\n".join(body_blocks)) if s.strip()]
        text = "\n\n".join(sections) if sections else f"No existen acontecimientos registrados todavía para {level} '{subject}'."
        if divergent_versions:
            notes = [
                f"- Según {d['observer']} ({d['distortion_type']}, sobre {d['event_id']}): «{d['belief']}»"
                for d in divergent_versions[:8]
            ]
            text += "\n\nVersiones y percepciones sociales registradas (separadas de los hechos):\n" + "\n".join(notes)
        return text

    def _compile_chronicle(self, level: str, subject: str, events: List[Any],
                           extra_facts: Optional[Dict[str, Any]] = None,
                           format_mode: str = "structured",
                           style: Optional[str] = None,
                           use_llm: bool = False) -> Dict[str, Any]:
        wh = getattr(self.world_server, "world_history", None)
        entries: List[Dict[str, Any]] = []
        paragraphs: List[str] = []
        source_ids: List[str] = []
        divergent_versions: List[Dict[str, Any]] = []

        for ev in events:
            cert = float(ev.evidence.get("certainty", 1.0))
            cert_label = self._classify_certainty(cert)
            source_ids.append(ev.event_id)
            roles = self._classify_participant_roles(ev)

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
                "location_id": ev.location_id,
                "region": ev.region,
                "certainty": cert,
                "certainty_label": cert_label,
                "summary": ev.action_summary,
                "causes": cause_summaries,
                "cause_ids": list(ev.causes),
                "consequence_ids": list(ev.consequences),
                "consequences_count": len(ev.consequences),
                "participants": list(ev.participants),
                "participants_by_role": roles,
                "witnesses": roles["witnesses"],
                "preconditions": dict(ev.preconditions or {}),
                "perceptions_count": len(ev.perceptions),
            }
            entries.append(entry)

            cause_clause = ""
            if len(cause_summaries) == 1:
                cause_clause = f" Causa registrada: {cause_summaries[0]}."
            elif len(cause_summaries) > 1:
                cause_clause = f" Factores contribuyentes múltiples ({len(cause_summaries)}): {'; '.join(cause_summaries)}."
            wit_clause = f" [Testigos presenciales sin atribución causal: {', '.join(roles['witnesses'][:3])}]" if roles["witnesses"] else ""

            paragraphs.append(
                f"[Año {ev.calendar_year} · T-{ev.tick} · {cert_label} · {ev.event_id}] {ev.action_summary}{cause_clause}{wit_clause}"
            )

            for obs, pdata in ev.perceptions.items():
                if pdata.get("distortion_type") != "accurate":
                    divergent_versions.append({
                        "event_id": ev.event_id,
                        "observer": obs,
                        "distortion_type": pdata.get("distortion_type"),
                        "belief": pdata.get("belief"),
                    })

        eff_style = (style or "").strip().lower()
        if eff_style not in HISTORIAN_STYLES:
            eff_style = ""

        chapters: List[Dict[str, Any]] = []
        if eff_style:
            chapters = self._build_causal_chapters(events, wh)
            narrative = self._render_style_prose(
                eff_style, level, subject, events, chapters, extra_facts or {}, divergent_versions
            )
            format_mode = "narrative"
        elif not paragraphs:
            narrative = f"No existen acontecimientos registrados todavía para {level} '{subject}'."
        elif format_mode == "narrative":
            chapters = self._build_causal_chapters(events, wh)
            chap_blocks = [f"Capítulo {idx} — {ch['title']} ({ch['year_span']}):\n{ch['prose']}" for idx, ch in enumerate(chapters, 1)]
            narrative = "\n\n".join(chap_blocks)
            if divergent_versions:
                notes = [
                    f"- Según {d['observer']} ({d['distortion_type']}, sobre {d['event_id']}): «{d['belief']}»"
                    for d in divergent_versions[:8]
                ]
                narrative += "\n\nVersiones y percepciones sociales registradas (separadas de los hechos):\n" + "\n".join(notes)
        else:
            narrative = "\n".join(paragraphs)
            if divergent_versions:
                notes = [
                    f"- Según {d['observer']} ({d['distortion_type']}, sobre {d['event_id']}): «{d['belief']}»"
                    for d in divergent_versions[:8]
                ]
                narrative += "\n\nVersiones y percepciones sociales registradas (separadas de los hechos):\n" + "\n".join(notes)

        engine_mode = "deterministic"
        hallucinations_blocked = 0
        if use_llm and events:
            pol = self._try_llm_verified_polish(eff_style or "cronica", level, subject, events, narrative)
            narrative = pol["text"]
            engine_mode = pol["engine_mode"]
            hallucinations_blocked = pol["hallucinations_blocked"]

        audit = self.audit_chronicle_grounding(
            narrative_text=narrative,
            events=events,
            engine_mode=engine_mode,
            hallucinations_blocked=hallucinations_blocked,
        )

        return {
            "level": level,
            "subject": subject,
            "format": format_mode,
            "style": eff_style or ("cronica" if format_mode == "narrative" else "structured"),
            "era_id": self.world_server.era_package.era_id,
            "current_calendar_year": self.world_server.chronos.calendar_year,
            "events_count": len(entries),
            "source_event_ids": source_ids,
            "entries": entries,
            "chapters": chapters,
            "divergent_perceptions": divergent_versions,
            "extra_context": extra_facts or {},
            "narrative": narrative,
            "grounding_audit": audit,
            "grounded_only_in_recorded_facts": bool(audit["passed"]),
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
                cert = float(ev.evidence.get("certainty", 1.0))
                cert_tag = "" if cert >= 0.80 else f" ({WorldHistorian._classify_certainty(cert)})"
                if idx == 0:
                    prefix = "El ciclo se abre en "
                elif len(ev.causes) > 1:
                    prefix = f"Por confluencia de {len(ev.causes)} factores previos, en "
                elif ev.causes:
                    prefix = "Como consecuencia documentada, en "
                else:
                    prefix = "Posteriormente, en "
                sentences.append(f"{prefix}el año {ev.calendar_year} [{ev.event_id}]{cert_tag}, {ev.action_summary}")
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

    # =========================================================================
    # EXPEDIENTE FORENSE DE ACONTECIMIENTO (PFC §10.4, §16.3, §18.2)
    # =========================================================================
    def reconstruct_event_dossier(self, event_id: str) -> Dict[str, Any]:
        """Reconstruye el expediente verificable completo de un acontecimiento (activo o archivado)."""
        wh = self.world_server.world_history
        ev = wh.get_event(event_id)
        if ev is None:
            return {"success": False, "error": f"Acontecimiento '{event_id}' no encontrado en el registro histórico."}
        roles = self._classify_participant_roles(ev)
        cert = float(ev.evidence.get("certainty", 1.0))
        ancestry = wh.trace_causal_ancestry(event_id, max_depth=12)
        descendants = wh.trace_causal_descendants(event_id, max_depth=12)
        divergent = [
            {
                "observer": obs,
                "distortion_type": pdata.get("distortion_type", "interpretation"),
                "belief": pdata.get("belief", ""),
                "recorded_tick": pdata.get("recorded_tick", ev.tick),
            }
            for obs, pdata in ev.perceptions.items()
        ]
        causal_caution = (
            f"Nota metodológica (§16.3): {', '.join(roles['witnesses'])} figuran solo como testigos presenciales; "
            f"los datos no respaldan atribuirles autoría causal."
            if roles["witnesses"]
            else "Todos los participantes listados poseen rol directo registrado en el acontecimiento."
        )
        return {
            "success": True,
            "event": ev.to_dict(),
            "archived": event_id in wh.archived_events,
            "certainty_label": self._classify_certainty(cert),
            "participants_by_role": roles,
            "causal_caution_note": causal_caution,
            "causal_ancestry": ancestry,
            "causal_descendants": descendants,
            "truth_vs_perceptions": {
                "objective_fact": ev.action_summary,
                "preconditions": dict(ev.preconditions or {}),
                "divergent_versions": divergent,
                "has_social_distortion": any(d["distortion_type"] != "accurate" for d in divergent),
            },
        }

    # =========================================================================
    # CATÁLOGO NAVEGABLE DE SUJETOS PARA WEB UI Y CLI
    # =========================================================================
    def get_subject_catalog(self) -> Dict[str, Any]:
        """Construye el índice navegable de todas las entidades (vivas y fallecidas) consultables."""
        ws = self.world_server
        wh = ws.world_history
        kin = getattr(ws, "kinship", None)
        cont = getattr(ws, "continuity", None)
        sci = getattr(ws, "science", None)

        all_evs = wh.query_events(limit=0, include_archived=True)
        ev_count_by_npc: Dict[str, int] = {}
        ev_count_by_fam: Dict[str, int] = {}
        ev_count_by_reg: Dict[str, int] = {}
        for ev in all_evs:
            for p in ev.participants:
                ev_count_by_npc[p] = ev_count_by_npc.get(p, 0) + 1
            for f in ev.families:
                ev_count_by_fam[f] = ev_count_by_fam.get(f, 0) + 1
            if ev.region:
                ev_count_by_reg[ev.region] = ev_count_by_reg.get(ev.region, 0) + 1

        # NPCs vivos + fallecidos
        npc_entries: List[Dict[str, Any]] = []
        seen_npcs: Set[str] = set()
        for name, d in ws.npcs.items():
            seen_npcs.add(name)
            npc_entries.append({
                "id": name,
                "label": name,
                "alive": True,
                "role": d.get("role", "Habitante"),
                "family_name": d.get("family_name") or d.get("family") or name.split()[-1],
                "age": d.get("age"),
                "events_count": ev_count_by_npc.get(name, 0),
            })
        if kin is not None:
            for d_name, d_info in getattr(kin, "deceased_npcs", {}).items():
                if d_name in seen_npcs:
                    continue
                seen_npcs.add(d_name)
                dyn = getattr(kin, "dynamic_npcs", {}).get(d_name, {})
                leg = next((l for l in (cont.legacy_records if cont else []) if l.get("deceased_npc") == d_name), None)
                fam = (leg.get("family_name") if leg else None) or dyn.get("family_name") or dyn.get("family") or d_name.split()[-1]
                npc_entries.append({
                    "id": d_name,
                    "label": f"✝ {d_name}",
                    "alive": False,
                    "role": dyn.get("role") or "Antepasado",
                    "family_name": fam,
                    "age": d_info.get("age"),
                    "events_count": ev_count_by_npc.get(d_name, 0),
                })
        npc_entries.sort(key=lambda x: (-x["events_count"], not x["alive"], x["id"]))

        # Familias (vivos + fallecidos)
        fam_stats: Dict[str, Dict[str, Any]] = {}
        for n in npc_entries:
            fn = n["family_name"]
            b = fam_stats.setdefault(fn, {"id": fn, "living": 0, "deceased": 0, "events_count": ev_count_by_fam.get(fn, 0)})
            if n["alive"]:
                b["living"] += 1
            else:
                b["deceased"] += 1
        families_list = sorted(fam_stats.values(), key=lambda x: (-(x["living"] + x["deceased"]), -x["events_count"], x["id"]))

        # Biomas / regiones
        topo = getattr(ws, "topology", None)
        biomes = getattr(topo, "biomes", {}) if topo else {}
        regions_list = [
            {"id": bid, "name": bnode.name, "events_count": ev_count_by_reg.get(bid, 0)}
            for bid, bnode in biomes.items()
        ]

        # Instituciones (activas y disueltas)
        inst_list = [
            {
                "id": inst.institution_id,
                "name": inst.name,
                "kind": inst.kind,
                "status": inst.status,
                "docs_count": len(inst.stored_doc_ids),
                "members_count": len(inst.members),
            }
            for inst in (cont.institutions.values() if cont else [])
        ]

        # Tecnologías
        tech_list = [
            {
                "id": t.tech_id,
                "name": t.name,
                "version": t.version,
                "maturity": t.maturity,
                "inventor": t.inventor_npc,
                "adopters_count": len(t.adopters),
            }
            for t in (sci.technologies.values() if sci else [])
        ]

        # Eventos destacados (mayor riqueza causal o percepciones divergentes)
        scored_evs = sorted(
            all_evs,
            key=lambda e: (len(e.causes) + len(e.consequences) + len(e.perceptions) * 2, e.tick),
            reverse=True,
        )[:20]
        featured_events = [
            {
                "event_id": e.event_id,
                "calendar_year": e.calendar_year,
                "event_type": e.event_type,
                "causes_count": len(e.causes),
                "consequences_count": len(e.consequences),
                "perceptions_count": len(e.perceptions),
                "summary": e.action_summary[:120],
            }
            for e in scored_evs
        ]

        return {
            "era_id": ws.era_package.era_id,
            "scenario_id": ws.scenario.scenario_id,
            "styles": list(HISTORIAN_STYLES),
            "npcs": npc_entries[:150],
            "families": families_list[:80],
            "regions": regions_list,
            "institutions": inst_list,
            "technologies": tech_list,
            "featured_events": featured_events,
        }

    # =========================================================================
    # LOS 6 NIVELES DEL HISTORIADOR (PFC §16.2)
    # =========================================================================
    def generate_biography(self, npc_name: str, format_mode: str = "structured",
                           style: Optional[str] = None, use_llm: bool = False) -> Dict[str, Any]:
        npc_name = (npc_name or "").strip()
        if not npc_name:
            return self._compile_chronicle(
                "biography", "Desconocido", [], extra_facts={"alive": False, "family_name": "—"},
                format_mode=format_mode, style=style, use_llm=False,
            )
        wh = self.world_server.world_history
        events = wh.query_events(participant=npc_name, limit=250, include_archived=True)
        kin = getattr(self.world_server, "kinship", None)
        cont = getattr(self.world_server, "continuity", None)
        npc = self.world_server.npcs.get(npc_name) or {}
        dec_info = getattr(kin, "deceased_npcs", {}).get(npc_name) if kin else None
        dyn_info = getattr(kin, "dynamic_npcs", {}).get(npc_name) if kin else None
        legacy_rec = next((l for l in (cont.legacy_records if cont else []) if l.get("deceased_npc") == npc_name), None)

        is_alive = bool(npc) and npc.get("alive", True) and (dec_info is None)
        role = npc.get("role") or (dyn_info.get("role") if dyn_info else None)
        age = npc.get("age") if "age" in npc else (dec_info.get("age") if dec_info else None)
        name_parts = npc_name.split()
        fam_name = (
            npc.get("family_name") or npc.get("family")
            or (legacy_rec.get("family_name") if legacy_rec else None)
            or (dyn_info.get("family_name") or dyn_info.get("family") if dyn_info else None)
            or (name_parts[-1] if name_parts else "—")
        )

        # Desglose causal por rol (PFC §16.3)
        protagonist_cnt = 0
        affected_cnt = 0
        witness_only_cnt = 0
        low_n = npc_name.lower()
        for ev in events:
            roles = self._classify_participant_roles(ev)
            in_wit = any(w.lower() == low_n for w in roles["witnesses"])
            in_aff = any(a.lower() == low_n for a in roles["affected"])
            in_act = any(a.lower() == low_n for a in (roles["actors"] + roles["other"]))
            if in_wit and not (in_act or in_aff):
                witness_only_cnt += 1
            elif in_aff and not in_act:
                affected_cnt += 1
            else:
                protagonist_cnt += 1

        extra = {
            "role": role,
            "age": age,
            "career_tier": npc.get("career_tier"),
            "alive": is_alive,
            "cause_of_death": (dec_info.get("cause") if dec_info else None) or (legacy_rec.get("cause_of_death") if legacy_rec else None),
            "death_tick": (dec_info.get("death_tick") or dec_info.get("died_tick")) if dec_info else None,
            "death_year": legacy_rec.get("calendar_year") if legacy_rec else None,
            "family_name": fam_name,
            "parents": list(kin.parents_of.get(npc_name, [])) if kin else [],
            "children": list(kin.children_of.get(npc_name, [])) if kin else [],
            "adopted_children": list(getattr(kin, "adopted_children_of", {}).get(npc_name, [])) if kin else [],
            "spouse": kin.spouses.get(npc_name) if kin else None,
            "legacy": legacy_rec,
            "participation_breakdown": {
                "protagonist_count": protagonist_cnt,
                "affected_count": affected_cnt,
                "witness_only_count": witness_only_cnt,
            },
        }
        return self._compile_chronicle(
            "biography", npc_name, events, extra_facts=extra,
            format_mode=format_mode, style=style, use_llm=use_llm,
        )

    def generate_family_history(self, family_name: str, format_mode: str = "structured",
                                style: Optional[str] = None, use_llm: bool = False) -> Dict[str, Any]:
        wh = self.world_server.world_history
        kin = getattr(self.world_server, "kinship", None)
        cont = getattr(self.world_server, "continuity", None)
        fam_low = family_name.lower()

        # Recopilar miembros VIVOS + FALLECIDOS del linaje
        members_map: Dict[str, Dict[str, Any]] = {}
        for name, n in self.world_server.npcs.items():
            fn = (n.get("family_name") or n.get("family") or name.split()[-1]).lower()
            if fn == fam_low:
                members_map[name] = {
                    "name": name,
                    "role": n.get("role", "Habitante"),
                    "age": n.get("age"),
                    "alive": n.get("alive", True) and (name not in getattr(kin, "deceased_npcs", {})),
                    "parents": list(kin.parents_of.get(name, [])) if kin else [],
                    "children": list(kin.children_of.get(name, [])) if kin else [],
                    "spouse": kin.spouses.get(name) if kin else None,
                }
        if kin is not None:
            for d_name, dyn in getattr(kin, "dynamic_npcs", {}).items():
                if d_name in members_map:
                    continue
                fn = (dyn.get("family_name") or dyn.get("family") or d_name.split()[-1]).lower()
                if fn == fam_low:
                    dec = getattr(kin, "deceased_npcs", {}).get(d_name, {})
                    members_map[d_name] = {
                        "name": d_name,
                        "role": dyn.get("role", "Antepasado"),
                        "age": dec.get("age"),
                        "alive": False,
                        "parents": list(kin.parents_of.get(d_name, [])),
                        "children": list(kin.children_of.get(d_name, [])),
                        "spouse": kin.spouses.get(d_name),
                    }
        if cont is not None:
            for leg in cont.legacy_records:
                if str(leg.get("family_name", "")).lower() == fam_low:
                    d_name = leg.get("deceased_npc")
                    if d_name and d_name not in members_map:
                        members_map[d_name] = {
                            "name": d_name,
                            "role": "Antepasado",
                            "age": None,
                            "alive": False,
                            "parents": list(kin.parents_of.get(d_name, [])) if kin else [],
                            "children": list(kin.children_of.get(d_name, [])) if kin else [],
                            "spouse": None,
                        }

        # Calcular generación aproximada dentro del árbol del linaje
        def _gen_depth(m_name: str, seen: Set[str]) -> int:
            if m_name in seen:
                return 1
            seen.add(m_name)
            pars = [p for p in members_map.get(m_name, {}).get("parents", []) if p in members_map]
            if not pars:
                return 1
            return 1 + max(_gen_depth(p, seen) for p in pars)

        members = list(members_map.values())
        for m in members:
            m["generation"] = _gen_depth(m["name"], set())
        members.sort(key=lambda x: (x["generation"], not x["alive"], x["name"]))

        # Unir eventos etiquetados con family=family_name + eventos donde participó cualquier miembro
        by_fam = wh.query_events(family=family_name, limit=300, include_archived=True)
        merged: Dict[str, Any] = {e.event_id: e for e in by_fam}
        member_names_low = {m["name"].lower() for m in members}
        if member_names_low:
            for ev in wh.query_events(limit=600, include_archived=True):
                if any(p.lower() in member_names_low for p in ev.participants):
                    merged[ev.event_id] = ev
        events = sorted(merged.values(), key=lambda e: (e.tick, e.event_id))[-300:]

        rep = cont.inherited_reputations.get(family_name, {}) if cont else {}
        return self._compile_chronicle(
            "family_history",
            family_name,
            events,
            extra_facts={
                "members": members,
                "living_count": sum(1 for m in members if m["alive"]),
                "deceased_count": sum(1 for m in members if not m["alive"]),
                "generations_count": max((m["generation"] for m in members), default=0),
                "inherited_reputation": rep,
            },
            format_mode=format_mode,
            style=style,
            use_llm=use_llm,
        )

    def generate_local_history(self, region_or_location: str, format_mode: str = "structured",
                               style: Optional[str] = None, use_llm: bool = False) -> Dict[str, Any]:
        wh = self.world_server.world_history
        ws = self.world_server
        by_region = wh.query_events(region=region_or_location, limit=300, include_archived=True)
        by_loc = wh.query_events(location_id=region_or_location, limit=300, include_archived=True)
        merged_map = {e.event_id: e for e in (by_region + by_loc)}
        # Incluir eventos en todas las salas y solares pertenecientes a ese bioma
        child_loc_ids = {lid for lid, loc in ws.locations.items() if loc.region == region_or_location}
        child_plot_ids = {pid for pid, pl in ws.buildable_plots.items() if pl.region == region_or_location}
        all_target_ids = child_loc_ids | child_plot_ids
        if all_target_ids:
            for ev in wh.query_events(limit=600, include_archived=True):
                if ev.location_id in all_target_ids:
                    merged_map[ev.event_id] = ev
        events = sorted(merged_map.values(), key=lambda e: (e.tick, e.event_id))[-300:]

        coex = getattr(ws, "era_coexistence", None) or {}
        coex_status = "integrada"
        if coex.get("active"):
            if region_or_location in (coex.get("traditional_regions") or []):
                coex_status = f"tradicional (conserva prácticas de {coex.get('previous_era_id')})"
            elif region_or_location in (coex.get("adopted_regions") or []):
                coex_status = f"adoptada ({coex.get('new_era_id')})"
        built_cnt = sum(1 for pl in ws.buildable_plots.values() if pl.region == region_or_location and pl.is_constructed)
        cont = getattr(ws, "continuity", None)
        reg_reps = dict((cont.regional_reputations.get(region_or_location) or {})) if cont else {}
        reg_monuments = [
            {"monument_id": m.monument_id, "name": m.name, "dedicated_to": m.dedicated_to, "calendar_year": m.calendar_year, "author_known": m.author_known}
            for m in (cont.monuments.values() if (cont and hasattr(cont, "monuments")) else [])
            if m.region == region_or_location or m.location_id == region_or_location
        ]

        return self._compile_chronicle(
            "local_history",
            region_or_location,
            events,
            extra_facts={
                "locations_count": len(child_loc_ids),
                "built_plots_count": built_cnt,
                "era_coexistence_status": coex_status,
                "regional_reputations": reg_reps,
                "monuments": reg_monuments,
            },
            format_mode=format_mode,
            style=style,
            use_llm=use_llm,
        )

    def generate_institutional_history(self, institution_id: str, format_mode: str = "structured",
                                       style: Optional[str] = None, use_llm: bool = False) -> Dict[str, Any]:
        wh = self.world_server.world_history
        events = wh.query_events(institution=institution_id, limit=300, include_archived=True)
        cont = getattr(self.world_server, "continuity", None)
        inst = cont.institutions.get(institution_id) if cont else None
        extra = {
            "name": inst.name if inst else institution_id,
            "kind": inst.kind if inst else "unknown",
            "status": inst.status if inst else "unknown",
            "founded_tick": inst.founded_tick if inst else 0,
            "dissolved_tick": inst.dissolved_tick if inst else None,
            "leaders": list(inst.leaders) if inst else [],
            "stored_docs_count": len(inst.stored_doc_ids) if inst else 0,
            "preserved_tech_ids": list(inst.preserved_tech_ids) if inst else [],
            "members": list(inst.members) if inst else [],
        }
        return self._compile_chronicle(
            "institutional_history", institution_id, events, extra_facts=extra,
            format_mode=format_mode, style=style, use_llm=use_llm,
        )

    def generate_technological_history(self, tech_id: Optional[str] = None, format_mode: str = "structured",
                                       style: Optional[str] = None, use_llm: bool = False) -> Dict[str, Any]:
        wh = self.world_server.world_history
        sci_types = {"discovery", "invention", "innovation", "knowledge_transmission", "knowledge_loss", "rediscovery", "rule_extension"}
        events = [
            ev for ev in wh.query_events(limit=500, include_archived=True)
            if ev.event_type in sci_types
            and (tech_id is None or ev.metadata.get("tech_id") == tech_id or ev.metadata.get("superseded_by") == tech_id)
        ]
        sci = getattr(self.world_server, "science", None)
        cont = getattr(self.world_server, "continuity", None)
        extra: Dict[str, Any] = {}
        if sci is not None:
            if tech_id and tech_id in sci.technologies:
                t_rec = sci.technologies[tech_id]
                extra["technology"] = t_rec.to_dict()
                extra["lineage_children"] = [t.tech_id for t in sci.technologies.values() if t.parent_tech_id == tech_id]
                extra["associated_institutions"] = [
                    i.name for i in (cont.institutions.values() if cont else [])
                    if tech_id in i.preserved_tech_ids or i.institution_id == f"inst_tech_{tech_id}"
                ]
                extra["archived_documents"] = [
                    {"doc_id": d.doc_id, "title": d.title, "studied_by": list(d.studied_by)}
                    for d in (cont.documents.values() if cont else [])
                    if d.tech_id == tech_id
                ]
            else:
                extra["technologies_count"] = len(sci.technologies)
                extra["validated_count"] = sum(
                    1 for t in sci.technologies.values()
                    if t.maturity in ("validated", "reproducible", "industrializable", "diffused")
                )
                extra["obsolete_count"] = sum(1 for t in sci.technologies.values() if t.maturity == "obsolete")
                extra["investigations_count"] = len(sci.investigations)
                extra["hypotheses_supported"] = sum(1 for h in sci.hypotheses.values() if h.status == "supported")
                extra["hypotheses_falsified"] = sum(1 for h in sci.hypotheses.values() if h.status == "falsified")
                extra["trials_count"] = len(sci.trials)
        return self._compile_chronicle(
            "technological_history",
            tech_id or "all_technologies",
            events,
            extra_facts=extra,
            format_mode=format_mode,
            style=style,
            use_llm=use_llm,
        )

    def generate_global_chronicle(self, tick_from: int = 0, tick_to: Optional[int] = None,
                                  format_mode: str = "structured",
                                  style: Optional[str] = None,
                                  use_llm: bool = False) -> Dict[str, Any]:
        wh = self.world_server.world_history
        ws = self.world_server
        events = wh.query_events(tick_from=tick_from, tick_to=tick_to, limit=500, include_archived=True)
        ms = getattr(ws, "multi_society", None)
        cont = getattr(ws, "continuity", None)
        extra = {
            "history_metrics": wh.get_metrics(),
            "era_coexistence": getattr(ws, "era_coexistence", None),
            "multi_society_overview": ms.get_overview() if ms is not None else {},
            "lost_knowledge_count": len(cont.lost_knowledge_records) if cont is not None else 0,
            "monuments_count": len(getattr(cont, "monuments", {})) if cont is not None else 0,
            "conflicting_narratives_count": len(getattr(cont, "family_narratives", [])) if cont is not None else 0,
        }
        return self._compile_chronicle(
            "global_history",
            ws.scenario.name,
            events,
            extra_facts=extra,
            format_mode=format_mode,
            style=style,
            use_llm=use_llm,
        )

    @staticmethod
    def export_chronicle(chronicle: Dict[str, Any], export_format: str = "markdown") -> Dict[str, Any]:
        """Exporta una crónica del Historiador a `markdown`, `html` o `json`."""
        return _export_chronicle_file(chronicle, export_format=export_format)

    @staticmethod
    def export_event_dossier(dossier: Dict[str, Any], export_format: str = "markdown") -> Dict[str, Any]:
        """Exporta un Expediente Forense individual a `markdown`, `html` o `json`."""
        return _export_event_dossier_file(dossier, export_format=export_format)

    # =========================================================================
    # MÉTRICAS FORMALES PFC §18.1 + FIDELIDAD DEL HISTORIADOR
    # =========================================================================
    def compute_pfc_history_metrics(self) -> Dict[str, Any]:
        """
        Calcula las métricas de evaluación histórica del documento PFC (§18.1):
        trazabilidad causal, coherencia biográfica (0 contradicciones), continuidad generacional,
        evolución cultural/institucional, diversidad histórica y fidelidad verificada del Historiador.
        """
        ws = self.world_server
        wh = ws.world_history
        cont = ws.continuity
        kin = getattr(ws, "kinship", None)
        ms = getattr(ws, "multi_society", None)

        h_metrics = wh.get_metrics()
        all_evs = list(wh.events.values()) + list(wh.archived_events.values())

        broken_links = 0
        total_links = 0
        for ev in all_evs:
            for cid in ev.causes:
                total_links += 1
                if wh.get_event(cid) is None:
                    broken_links += 1

        contradictions: List[str] = []
        deceased_map = getattr(kin, "deceased_npcs", {}) if kin else {}
        for d_name, d_info in deceased_map.items():
            d_tick = int(d_info.get("death_tick", d_info.get("died_tick", 0)))
            if d_name in ws.npcs and ws.npcs[d_name].get("alive", True):
                contradictions.append(f"fallecido_aun_vivo:{d_name}")
            for ev in wh.events.values():
                if ev.tick > d_tick and d_name in ev.participants and ev.event_type not in ("death_legacy", "knowledge_transmission", "cultural_shift", "family_guardianship"):
                    contradictions.append(f"accion_postmortem:{d_name}@{ev.event_id}")
        if kin is not None:
            for child, parents in kin.parents_of.items():
                if child in ws.npcs:
                    c_age = int(ws.npcs[child].get("age", 0))
                    for par in parents:
                        if par in ws.npcs and int(ws.npcs[par].get("age", 99)) <= c_age:
                            contradictions.append(f"hijo_mayor_que_progenitor:{child}>={par}")

        legacies = cont.legacy_records
        zero_auto_cloned = all(
            not (l.get("layers", {}).get("cientifica_tecnologica", {}).get("skills_auto_cloned_to_heir", False))
            for l in legacies
        )
        vocational_variations = sum(1 for e in all_evs if e.event_type == "generational_variation")
        biographical_milestones = sum(1 for e in all_evs if e.event_type == "biographical_milestone")

        active_practices = sum(1 for p in cont.cultural_practices.values() if not p.is_extinct)
        extinct_practices = sum(1 for p in cont.cultural_practices.values() if p.is_extinct)
        emergent_practices = sum(1 for p in cont.cultural_practices.values() if getattr(p, "is_emergent", False))
        reinterpretations_total = sum(len(p.reinterpretations) for p in cont.cultural_practices.values())
        active_inst = sum(1 for i in cont.institutions.values() if i.status == "active")
        dissolved_inst = sum(1 for i in cont.institutions.values() if i.status != "active")
        evolved_schools = sum(1 for i in cont.institutions.values() if i.kind == "school")
        monuments_map = getattr(cont, "monuments", {}) or {}
        family_narratives_list = getattr(cont, "family_narratives", []) or []

        sci = getattr(ws, "science", None)
        lost_techs = list(getattr(sci, "lost_technologies", []) or []) if sci is not None else []
        rediscovered_techs = [lt for lt in lost_techs if lt.get("rediscovered_by_tech_id")]
        obsolete_techs_cnt = sum(1 for t in (sci.technologies.values() if sci is not None else []) if t.maturity == "obsolete")
        lost_indiv_cnt = sum(1 for r in cont.lost_knowledge_records if r.get("type") == "individual_skill_lost_on_death")
        lost_arch_cnt = sum(1 for r in cont.lost_knowledge_records if r.get("type") == "institutional_archive_loss")
        loss_ev_cnt = sum(1 for e in all_evs if e.event_type == "knowledge_loss")
        redisc_ev_cnt = sum(1 for e in all_evs if e.event_type == "rediscovery")
        forgotten_mon_authors = sum(1 for m in monuments_map.values() if not getattr(m, "author_known", True))

        ms_eng = getattr(ws, "multiscale", None)
        comp_logs = list(getattr(ms_eng, "compression_logs", []) or []) if ms_eng is not None else []
        total_wall_ms = round(sum(float(getattr(l, "elapsed_wall_ms", 0.0)) for l in comp_logs), 2)
        total_comp_years = round(float(getattr(ms_eng, "total_compressed_years", 0.0)), 3) if ms_eng is not None else 0.0
        avg_ms_per_year = round(total_wall_ms / total_comp_years, 2) if total_comp_years > 0.0 else 0.0

        distinct_event_types = sorted({e.event_type for e in all_evs})
        ms_ov = ms.get_overview() if ms is not None else {}

        # Auditoría en vivo de fidelidad del Historiador sobre la crónica global
        sample_chron = self.generate_global_chronicle(format_mode="narrative")
        hist_audit = sample_chron.get("grounding_audit") or {}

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
                "emergent_practices_count": emergent_practices,
                "reinterpretations_total": reinterpretations_total,
                "institutions_active": active_inst,
                "institutions_dissolved": dissolved_inst,
                "evolved_schools_count": evolved_schools,
                "monuments_count": len(monuments_map),
                "conflicting_narratives_count": len(family_narratives_list),
            },
            "loss_and_rediscovery": {
                "lost_individual_skills_count": lost_indiv_cnt,
                "lost_institutional_archives_count": lost_arch_cnt,
                "lost_technologies_count": len(lost_techs),
                "rediscovered_technologies_count": len(rediscovered_techs),
                "obsolete_technologies_count": obsolete_techs_cnt,
                "knowledge_loss_events_count": loss_ev_cnt,
                "rediscovery_events_count": redisc_ev_cnt,
                "forgotten_monument_authors_count": forgotten_mon_authors,
            },
            "historical_diversity": {
                "distinct_event_types_count": len(distinct_event_types),
                "distinct_event_types": distinct_event_types,
                "events_with_divergent_perceptions": h_metrics["events_with_divergent_perceptions"],
                "certainty_bands": h_metrics.get("certainty_bands", {}),
                "distinct_sources_count": int(h_metrics.get("distinct_sources_count", 0)),
                "multi_tick_events_count": int(h_metrics.get("multi_tick_events_count", 0)),
                "multi_society_era_lag": bool(ms_ov.get("has_asynchronous_era_lag", False)),
                "multi_society_hybrid_techs": int(ms_ov.get("hybrid_technologies_count", 0)),
            },
            "historian_fidelity": {
                "grounding_passed": bool(hist_audit.get("passed", True)),
                "grounding_score": float(hist_audit.get("grounding_score", 1.0)),
                "cited_event_ids_count": int(hist_audit.get("cited_event_ids_count", 0)),
                "invalid_citations_count": len(hist_audit.get("invalid_citations", [])),
                "hallucinations_blocked": int(hist_audit.get("hallucinations_blocked", 0)),
                "read_only_observer": True,
            },
            "performance": {
                "compressed_years_total": total_comp_years,
                "compression_intervals_count": len(comp_logs),
                "total_compression_wall_ms": total_wall_ms,
                "avg_ms_per_year": avg_ms_per_year,
                "estimated_ms_per_generation_25y": round(avg_ms_per_year * 25.0, 2),
                "active_events_in_ram": len(wh.events),
                "archived_events_indexed": len(wh.archived_events),
                "active_population": len(ws.npcs),
                "hydrated_agents_count": len(ws.active_agents),
            },
        }
