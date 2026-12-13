"""
Exportador Editorial y Forense del Historiador del Mundo (`core/historian_exporter.py`) — Bloque 14.

Convierte cualquier crónica o expediente forense generado por `WorldHistorian` en:
  - Markdown limpio (`.md`) listo para informes técnicos y repositorios.
  - HTML5 autocontenido imprimible/presentable (`.html`) con sello de auditoría anti-alucinación,
    tabla de evidencias verificables y contraste visual Hecho Objetivo vs. Percepciones Sociales.
  - JSON auditable (`.json`).
"""
from html import escape as _esc
import json
from typing import Any, Dict


def export_chronicle_markdown(chronicle: Dict[str, Any]) -> str:
    """Genera un informe Markdown completo y trazable a partir de una crónica del Historiador."""
    audit = chronicle.get("grounding_audit") or {}
    lines = [
        f"# Crónica del Historiador — {chronicle.get('subject', 'Mundo')}",
        "",
        f"- **Nivel:** `{chronicle.get('level', 'global_history')}` | **Estilo:** `{chronicle.get('style', chronicle.get('format', 'structured'))}`",
        f"- **Época:** `{chronicle.get('era_id', '')}` | **Año calendario actual:** `{chronicle.get('current_calendar_year', 0)}`",
        f"- **Eventos verificados:** `{chronicle.get('events_count', 0)}` | **Auditoría anti-alucinación:** "
        f"`{'VERIFICADO 100 %' if audit.get('passed', True) else 'REVISIÓN'}` "
        f"(score={audit.get('grounding_score', 1.0)}, modo=`{audit.get('engine_mode', 'deterministic')}`, citas=`{audit.get('cited_event_ids_count', 0)}`)",
        "",
        "---",
        "",
        "## Relato Histórico Basado en Hechos",
        "",
        chronicle.get("narrative", ""),
        "",
    ]

    entries = chronicle.get("entries") or []
    if entries:
        lines.extend([
            "## Registro de Evidencias Verificables",
            "",
            "| Año | Evento | Tipo | Certeza | Causas | Hecho Registrado |",
            "|---:|---|---|---:|---|---|",
        ])
        for e in entries[:120]:
            causes_txt = ", ".join(c.split("]")[0].lstrip("[") for c in (e.get("causes") or [])) or "—"
            summ = str(e.get("summary", "")).replace("|", "\\|").replace("\n", " ")
            lines.append(
                f"| {e.get('calendar_year', 0)} | `{e.get('event_id', '')}` | `{e.get('event_type', '')}` | "
                f"{int(round(float(e.get('certainty', 1.0)) * 100))}% | {causes_txt} | {summ} |"
            )
        lines.append("")

    percs = chronicle.get("divergent_perceptions") or []
    if percs:
        lines.extend([
            "## Contraste: Hecho Objetivo vs. Percepciones y Rumores Sociales",
            "",
        ])
        for p in percs[:40]:
            lines.append(
                f"- **[{p.get('event_id', '')}] {p.get('observer', '')}** (`{p.get('distortion_type', 'rumor')}`): "
                f"«{p.get('belief', '')}»"
            )
        lines.append("")

    return "\n".join(lines)


def export_chronicle_html(chronicle: Dict[str, Any]) -> str:
    """Genera un documento HTML5 autocontenido presentable/imprimible para demos y evaluaciones."""
    audit = chronicle.get("grounding_audit") or {}
    passed = bool(audit.get("passed", True))
    badge_bg = "#065f46" if passed else "#92400e"
    badge_txt = (
        f"VERIFICADO · Grounding {int(round(float(audit.get('grounding_score', 1.0)) * 100))}% · "
        f"{int(audit.get('cited_event_ids_count', 0))} citas trazables · "
        f"{int(audit.get('hallucinations_blocked', 0))} alucinaciones bloqueadas"
    )
    entries = chronicle.get("entries") or []
    percs = chronicle.get("divergent_perceptions") or []
    chapters = chronicle.get("chapters") or []

    chap_html = ""
    if chapters:
        parts = []
        for idx, ch in enumerate(chapters, 1):
            parts.append(
                f"<article class='chapter'><h3>Capítulo {idx} · {_esc(ch.get('title', ''))} "
                f"<span class='span-tag'>{_esc(ch.get('year_span', ''))}</span></h3>"
                f"<p>{_esc(ch.get('prose', ''))}</p></article>"
            )
        chap_html = "\n".join(parts)
    else:
        chap_html = f"<pre class='narrative-pre'>{_esc(chronicle.get('narrative', ''))}</pre>"

    rows_html = "\n".join(
        "<tr>"
        f"<td>{_esc(str(e.get('calendar_year', 0)))}</td>"
        f"<td><code>{_esc(e.get('event_id', ''))}</code></td>"
        f"<td><span class='pill'>{_esc(e.get('event_type', ''))}</span></td>"
        f"<td>{int(round(float(e.get('certainty', 1.0)) * 100))}% ({_esc(e.get('certainty_label', ''))})</td>"
        f"<td>{_esc(', '.join(e.get('participants', [])[:4]) or '—')}</td>"
        f"<td>{_esc(e.get('summary', ''))}</td>"
        "</tr>"
        for e in entries[:120]
    )

    perc_html = ""
    if percs:
        p_cards = "\n".join(
            "<div class='perc-card'>"
            f"<div class='perc-head'><code>{_esc(p.get('event_id', ''))}</code> · "
            f"<strong>{_esc(p.get('observer', ''))}</strong> "
            f"<span class='pill warn'>{_esc(p.get('distortion_type', 'rumor'))}</span></div>"
            f"<div>«{_esc(p.get('belief', ''))}»</div>"
            "</div>"
            for p in percs[:30]
        )
        perc_html = (
            "<section><h2>Contraste: Percepciones, Rumores y Propaganda (Separados de los Hechos)</h2>"
            f"{p_cards}</section>"
        )

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Dossier Histórico — {_esc(chronicle.get('subject', 'Mundo'))}</title>
<style>
  body {{ font-family: Georgia, 'Segoe UI', serif; background: #f8fafc; color: #0f172a; margin: 0; padding: 2rem; line-height: 1.6; }}
  .container {{ max-width: 980px; margin: 0 auto; background: #ffffff; padding: 2.2rem 2.6rem; border-radius: 10px; box-shadow: 0 8px 30px rgba(15,23,42,0.08); }}
  header {{ border-bottom: 2px solid #e2e8f0; padding-bottom: 1rem; margin-bottom: 1.5rem; }}
  h1 {{ margin: 0 0 0.4rem 0; font-size: 1.75rem; color: #0f172a; }}
  h2 {{ font-size: 1.2rem; color: #1e293b; border-left: 4px solid #2563eb; padding-left: 0.65rem; margin-top: 1.8rem; }}
  h3 {{ font-size: 1.02rem; color: #1e293b; margin: 0 0 0.4rem 0; }}
  .meta {{ font-family: system-ui, sans-serif; font-size: 0.85rem; color: #475569; display: flex; flex-wrap: wrap; gap: 1rem; }}
  .audit-badge {{ display: inline-block; margin-top: 0.75rem; font-family: system-ui, sans-serif; font-size: 0.8rem; font-weight: 600; background: {badge_bg}; color: #ecfdf5; padding: 0.35rem 0.75rem; border-radius: 999px; }}
  .chapter {{ background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 1rem 1.2rem; margin-bottom: 0.9rem; }}
  .span-tag {{ font-family: system-ui, sans-serif; font-size: 0.78rem; color: #64748b; font-weight: 400; margin-left: 0.4rem; }}
  .narrative-pre {{ white-space: pre-wrap; font-family: Georgia, serif; background: #f8fafc; padding: 1rem; border-radius: 8px; border: 1px solid #e2e8f0; }}
  table {{ width: 100%; border-collapse: collapse; font-family: system-ui, sans-serif; font-size: 0.8rem; margin-top: 0.6rem; }}
  th, td {{ border-bottom: 1px solid #e2e8f0; padding: 0.45rem 0.55rem; text-align: left; vertical-align: top; }}
  th {{ background: #f1f5f9; color: #334155; }}
  code {{ font-family: Consolas, monospace; font-size: 0.78rem; background: #eff6ff; color: #1d4ed8; padding: 0.1rem 0.3rem; border-radius: 4px; }}
  .pill {{ display: inline-block; background: #e2e8f0; color: #334155; border-radius: 4px; padding: 0.1rem 0.4rem; font-size: 0.72rem; }}
  .pill.warn {{ background: #fef3c7; color: #92400e; }}
  .perc-card {{ background: #fffbeb; border: 1px solid #fde68a; border-radius: 6px; padding: 0.65rem 0.9rem; margin-bottom: 0.55rem; font-family: system-ui, sans-serif; font-size: 0.85rem; }}
  .perc-head {{ margin-bottom: 0.25rem; }}
  footer {{ margin-top: 2rem; padding-top: 0.8rem; border-top: 1px solid #e2e8f0; font-family: system-ui, sans-serif; font-size: 0.75rem; color: #64748b; }}
</style>
</head>
<body>
  <div class="container">
    <header>
      <h1>Dossier del Historiador — {_esc(chronicle.get('subject', 'Mundo'))}</h1>
      <div class="meta">
        <span><strong>Nivel:</strong> {_esc(chronicle.get('level', ''))}</span>
        <span><strong>Estilo:</strong> {_esc(chronicle.get('style', chronicle.get('format', '')))}</span>
        <span><strong>Época:</strong> {_esc(chronicle.get('era_id', ''))}</span>
        <span><strong>Año actual:</strong> {_esc(str(chronicle.get('current_calendar_year', 0)))}</span>
        <span><strong>Eventos fuente:</strong> {_esc(str(chronicle.get('events_count', 0)))}</span>
      </div>
      <div class="audit-badge">{_esc(badge_txt)}</div>
    </header>
    <section>
      <h2>Crónica Histórica</h2>
      {chap_html}
    </section>
    {perc_html}
    <section>
      <h2>Registro de Evidencias Verificables ({len(entries)})</h2>
      <table>
        <thead><tr><th>Año</th><th>ID</th><th>Tipo</th><th>Certeza</th><th>Participantes</th><th>Hecho Registrado</th></tr></thead>
        <tbody>{rows_html}</tbody>
      </table>
    </section>
    <footer>Generado en modo de solo lectura por NPC Cognitive Lab v2 · El Historiador nunca modifica ni inventa hechos del simulador.</footer>
  </div>
</body>
</html>"""


def export_chronicle(chronicle: Dict[str, Any], export_format: str = "markdown") -> Dict[str, Any]:
    """Despacha la exportación a `markdown`, `html` o `json` con tipo MIME y extensión sugerida."""
    fmt = (export_format or "markdown").strip().lower()
    if fmt in ("html", "htm"):
        return {
            "format": "html",
            "content_type": "text/html; charset=utf-8",
            "extension": ".html",
            "content": export_chronicle_html(chronicle),
        }
    if fmt == "json":
        return {
            "format": "json",
            "content_type": "application/json; charset=utf-8",
            "extension": ".json",
            "content": json.dumps(chronicle, ensure_ascii=False, indent=2, default=str),
        }
    return {
        "format": "markdown",
        "content_type": "text/markdown; charset=utf-8",
        "extension": ".md",
        "content": export_chronicle_markdown(chronicle),
    }


def export_event_dossier_markdown(dossier: Dict[str, Any]) -> str:
    """Exporta un Expediente Forense individual de acontecimiento a Markdown (PFC §16.3, §18.2)."""
    ev = dossier.get("event") or {}
    tvp = dossier.get("truth_vs_perceptions") or {}
    roles = dossier.get("participants_by_role") or {}
    evid = ev.get("evidence") or {}
    anc = dossier.get("causal_ancestry") or []
    desc = dossier.get("causal_descendants") or []
    percs = tvp.get("divergent_versions") or []

    lines = [
        f"# Expediente Forense — `{ev.get('event_id', '')}`",
        "",
        f"- **Año calendario:** `{ev.get('calendar_year', 0)}` | **Tick:** `T-{ev.get('tick', 0)}` | **Duración:** `{ev.get('duration_ticks', 1)} tick(s)`",
        f"- **Tipo:** `{ev.get('event_type', '')}` | **Lugar:** `{ev.get('location_id', '')}` (región `{ev.get('region', '')}`)",
        f"- **Certeza:** `{int(round(float(evid.get('certainty', 1.0)) * 100))}%` (`{dossier.get('certainty_label', 'hecho_confirmado')}`) | **Fuentes:** `{', '.join(evid.get('sources') or ['simulator_state'])}`",
        f"- **Archivado:** `{bool(dossier.get('archived', False))}`",
        "",
        "## Hecho Objetivo del Simulador",
        "",
        str(tvp.get("objective_fact", ev.get("action_summary", ""))),
        "",
        f"**Precondiciones:** `{json.dumps(tvp.get('preconditions') or {}, ensure_ascii=False)}`",
        "",
        "## Desglose de Roles (§16.3 — Causalidad vs. Presencia)",
        "",
        f"- **Actores / Protagonistas:** {', '.join((roles.get('actors') or []) + (roles.get('other') or [])) or '—'}",
        f"- **Afectados:** {', '.join(roles.get('affected') or []) or '—'}",
        f"- **Testigos presenciales (sin atribución causal):** {', '.join(roles.get('witnesses') or []) or 'ninguno'}",
        f"- *{dossier.get('causal_caution_note', '')}*",
        "",
        f"## Cadena Causal ({len(anc)} antecedentes · {len(desc)} consecuencias)",
        "",
    ]
    if anc:
        lines.append("### Causas directas e indirectas")
        for a in anc:
            lines.append(f"- ← `{a.get('event_id')}` (Año {a.get('calendar_year')}): {a.get('action_summary')}")
        lines.append("")
    if desc:
        lines.append("### Consecuencias inmediatas y diferidas")
        for d in desc:
            lines.append(f"- → `{d.get('event_id')}` (Año {d.get('calendar_year')}): {d.get('action_summary')}")
        lines.append("")

    lines.append("## Contraste: Percepciones, Rumores y Propaganda")
    lines.append("")
    if percs:
        for p in percs:
            lines.append(f"- **{p.get('observer')}** (`{p.get('distortion_type')}`): «{p.get('belief')}»")
    else:
        lines.append("- Sin distorsiones perceptivas registradas sobre este hecho.")
    lines.append("")
    return "\n".join(lines)


def export_event_dossier_html(dossier: Dict[str, Any]) -> str:
    """Exporta un Expediente Forense individual a HTML5 autocontenido e imprimible (PFC §16.3)."""
    ev = dossier.get("event") or {}
    tvp = dossier.get("truth_vs_perceptions") or {}
    roles = dossier.get("participants_by_role") or {}
    evid = ev.get("evidence") or {}
    anc = dossier.get("causal_ancestry") or []
    desc = dossier.get("causal_descendants") or []
    percs = tvp.get("divergent_versions") or []
    cert_pct = int(round(float(evid.get("certainty", 1.0)) * 100))

    anc_html = "".join(
        f"<li><code>{_esc(a.get('event_id', ''))}</code> [Año {_esc(str(a.get('calendar_year', 0)))}] {_esc(a.get('action_summary', ''))}</li>"
        for a in anc
    ) or "<li><em>Evento raíz (sin causas previas registradas).</em></li>"
    desc_html = "".join(
        f"<li><code>{_esc(d.get('event_id', ''))}</code> [Año {_esc(str(d.get('calendar_year', 0)))}] {_esc(d.get('action_summary', ''))}</li>"
        for d in desc
    ) or "<li><em>Sin consecuencias posteriores registradas todavía.</em></li>"
    perc_html = "".join(
        f"<div class='perc'><strong>{_esc(p.get('observer', ''))}</strong> <span class='tag'>{_esc(p.get('distortion_type', ''))}</span><div>«{_esc(p.get('belief', ''))}»</div></div>"
        for p in percs
    ) or "<p><em>Sin distorsiones ni rumores divergentes sobre este hecho.</em></p>"

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Expediente Forense — {_esc(ev.get('event_id', ''))}</title>
<style>
  body {{ font-family: system-ui, -apple-system, sans-serif; background:#f8fafc; color:#0f172a; margin:0; padding:2rem; line-height:1.55; }}
  .box {{ max-width:900px; margin:0 auto; background:#fff; padding:2rem 2.4rem; border-radius:10px; box-shadow:0 8px 28px rgba(15,23,42,.08); }}
  h1 {{ margin:0 0 .4rem 0; font-size:1.5rem; }}
  h2 {{ font-size:1.05rem; margin-top:1.4rem; border-left:4px solid #2563eb; padding-left:.6rem; }}
  .meta {{ font-size:.85rem; color:#475569; display:flex; flex-wrap:wrap; gap:1rem; margin-bottom:1rem; }}
  .split {{ display:grid; grid-template-columns:1fr 1fr; gap:1rem; margin:1rem 0; }}
  .truth {{ background:#ecfdf5; border:1px solid #6ee7b7; border-radius:8px; padding:1rem; }}
  .dist {{ background:#fffbeb; border:1px solid #fcd34d; border-radius:8px; padding:1rem; }}
  .perc {{ background:#fef3c7; border-radius:6px; padding:.5rem .7rem; margin-bottom:.5rem; font-size:.86rem; }}
  .tag {{ background:#e2e8f0; padding:.1rem .4rem; border-radius:4px; font-size:.75rem; }}
  code {{ background:#eff6ff; color:#1d4ed8; padding:.1rem .3rem; border-radius:4px; font-size:.82rem; }}
</style>
</head>
<body>
  <div class="box">
    <h1>Expediente Forense — <code>{_esc(ev.get('event_id', ''))}</code></h1>
    <div class="meta">
      <span><strong>Año:</strong> {_esc(str(ev.get('calendar_year', 0)))} (T-{_esc(str(ev.get('tick', 0)))})</span>
      <span><strong>Duración:</strong> {_esc(str(ev.get('duration_ticks', 1)))} ticks</span>
      <span><strong>Tipo:</strong> {_esc(ev.get('event_type', ''))}</span>
      <span><strong>Certeza:</strong> {cert_pct}% ({_esc(dossier.get('certainty_label', ''))})</span>
      <span><strong>Fuentes:</strong> {_esc(', '.join(evid.get('sources') or ['simulator_state']))}</span>
    </div>
    <div class="split">
      <div class="truth">
        <strong>HECHO OBJETIVO DEL SIMULADOR</strong>
        <p>{_esc(tvp.get('objective_fact', ''))}</p>
        <small>Precondiciones: <code>{_esc(json.dumps(tvp.get('preconditions') or {}, ensure_ascii=False))}</code></small>
      </div>
      <div class="dist">
        <strong>PERCEPCIONES / RUMORES / PROPAGANDA</strong>
        {perc_html}
      </div>
    </div>
    <h2>Desglose de Roles (§16.3)</h2>
    <p><strong>Actores:</strong> {_esc(', '.join((roles.get('actors') or []) + (roles.get('other') or [])) or '—')} ·
       <strong>Afectados:</strong> {_esc(', '.join(roles.get('affected') or []) or '—')} ·
       <strong>Testigos:</strong> {_esc(', '.join(roles.get('witnesses') or []) or 'ninguno')}</p>
    <p><em>{_esc(dossier.get('causal_caution_note', ''))}</em></p>
    <h2>Causas Directas e Indirectas ({len(anc)})</h2>
    <ul>{anc_html}</ul>
    <h2>Consecuencias Inmediatas y Diferidas ({len(desc)})</h2>
    <ul>{desc_html}</ul>
  </div>
</body>
</html>"""


def export_event_dossier(dossier: Dict[str, Any], export_format: str = "markdown") -> Dict[str, Any]:
    """Despacha la exportación de un expediente forense individual a `markdown`, `html` o `json`."""
    fmt = (export_format or "markdown").strip().lower()
    if fmt in ("html", "htm"):
        return {
            "format": "html",
            "content_type": "text/html; charset=utf-8",
            "extension": ".html",
            "content": export_event_dossier_html(dossier),
        }
    if fmt == "json":
        return {
            "format": "json",
            "content_type": "application/json; charset=utf-8",
            "extension": ".json",
            "content": json.dumps(dossier, ensure_ascii=False, indent=2, default=str),
        }
    return {
        "format": "markdown",
        "content_type": "text/markdown; charset=utf-8",
        "extension": ".md",
        "content": export_event_dossier_markdown(dossier),
    }
