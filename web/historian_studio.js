// =============================================================================
// Estudio Interactivo del Historiador del Mundo (PFC §16 — Bloque 15)
// Consume exclusivamente los endpoints REST /api/v2/historian/*, /api/v2/chronicle y /api/v2/pfc_metrics.
// Escapado XSS integral en todo contenido dinámico.
// =============================================================================

let _hsCatalogCache = null;
let _hsLastChronicle = null;

function _hsEsc(txt) {
  return String(txt == null ? "" : txt)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

async function _hsFetchJson(url, options) {
  const res = await fetch(url, options || {});
  const data = await res.json();
  return { ok: res.ok, status: res.status, data };
}

function _hsLinkifyEventIds(plainText) {
  const escaped = _hsEsc(plainText || "");
  return escaped.replace(/\b(evt_\d+_\d+)\b/g, (m) => {
    return `<button type="button" class="btn btn-secondary btn-sm" style="display:inline; padding:0.04rem 0.32rem; font-size:0.7rem; color:#60a5fa; border-color:rgba(96,165,250,0.45); vertical-align:baseline;" data-eid="${m}" onclick="hsInspectEvent(this.getAttribute('data-eid'))">${m}</button>`;
  });
}

function _hsRenderAuditBadge(audit, pfcMetrics) {
  const badge = document.getElementById("hs-audit-badge");
  if (!badge) return;
  if (!audit) {
    badge.textContent = "Auditoría anti-alucinación: esperando crónica...";
    badge.style.background = "rgba(30,41,59,0.85)";
    badge.style.color = "#cbd5e1";
    return;
  }
  const ok = Boolean(audit.passed);
  const pct = Math.round(Number(audit.grounding_score || 0) * 100);
  const contr = pfcMetrics && pfcMetrics.biographical_coherence ? Number(pfcMetrics.biographical_coherence.contradictions_count || 0) : 0;
  const broken = pfcMetrics && pfcMetrics.causal_traceability ? Number(pfcMetrics.causal_traceability.broken_causal_edges || 0) : 0;
  badge.style.background = ok && contr === 0 && broken === 0 ? "rgba(6,95,70,0.88)" : "rgba(146,64,14,0.88)";
  badge.style.color = "#ecfdf5";
  badge.textContent =
    `${ok ? "✔ VERIFICADO" : "⚠ REVISIÓN"} · Grounding ${pct}% · ${Number(audit.cited_event_ids_count || 0)} citas trazables · ` +
    `${Number(audit.hallucinations_blocked || 0)} alucinaciones bloqueadas · ${contr} contradicciones · ` +
    `${broken} aristas rotas · modo=${audit.engine_mode || "deterministic"}`;
}

function _hsPopulateSubjectsForLevel() {
  const lvlEl = document.getElementById("hs-level");
  const subjSel = document.getElementById("hs-subject-select");
  if (!lvlEl || !subjSel) return;
  const lvl = lvlEl.value || "global";
  const cat = _hsCatalogCache || {};
  subjSel.innerHTML = "";

  const addOpt = (val, label) => {
    const o = document.createElement("option");
    o.value = val;
    o.textContent = label;
    subjSel.appendChild(o);
  };

  if (lvl === "global") {
    addOpt("", "Historia Global del Mundo Activo");
    return;
  }
  if (lvl === "biography") {
    (cat.npcs || []).forEach((n) => {
      const icon = n.alive ? "●" : "✝";
      addOpt(n.id, `${icon} ${n.id} (${n.role || "Habitante"} · Fam. ${n.family_name} · ${n.events_count} ev.)`);
    });
  } else if (lvl === "family") {
    (cat.families || []).forEach((f) => {
      addOpt(f.id, `Linaje ${f.id} (${f.living} vivos · ${f.deceased} ✝ · ${f.events_count} ev.)`);
    });
  } else if (lvl === "local") {
    (cat.regions || []).forEach((r) => {
      addOpt(r.id, `${r.name} [${r.id}] (${r.events_count} ev.)`);
    });
  } else if (lvl === "institutional") {
    (cat.institutions || []).forEach((inst) => {
      addOpt(inst.id, `${inst.name} [${inst.kind} · ${inst.status} · ${inst.docs_count} docs]`);
    });
  } else if (lvl === "technological") {
    addOpt("", "Todas las tecnologías y ciclo científico");
    (cat.technologies || []).forEach((t) => {
      addOpt(t.id, `${t.name} v${t.version} [${t.maturity} · ${t.inventor}]`);
    });
  }
  if (!subjSel.options.length) {
    addOpt("", "Sin entidades registradas aún para este nivel");
  }
}

function hsOnLevelChange() {
  const lvl = (document.getElementById("hs-level") || {}).value || "global";
  const stSel = document.getElementById("hs-style");
  const defaultStyle = {
    global: "cronica",
    biography: "biografia",
    family: "genealogia",
    local: "historia_regional",
    institutional: "resumen_politico",
    technological: "informe",
  }[lvl];
  if (stSel && defaultStyle) stSel.value = defaultStyle;
  _hsPopulateSubjectsForLevel();
}

function _hsRenderCausalGraphSvg(entries) {
  const box = document.getElementById("hs-causal-svg-box");
  if (!box) return;
  const list = (entries || []).slice(-18);
  if (!list.length) {
    box.innerHTML = `<div style="color:#64748b; font-size:0.76rem;">Aún no hay suficientes eventos en esta vista para dibujar el grafo causal.</div>`;
    return;
  }
  const idxById = {};
  list.forEach((e, i) => { idxById[e.event_id] = i; });
  const cols = 3;
  const cellW = 220;
  const cellH = 68;
  const padX = 16;
  const padY = 18;
  const rows = Math.ceil(list.length / cols);
  const svgW = padX * 2 + cols * cellW;
  const svgH = padY * 2 + rows * cellH;

  const pos = (i) => {
    const col = i % cols;
    const row = Math.floor(i / cols);
    return { x: padX + col * cellW + 96, y: padY + row * cellH + 24 };
  };

  const colorOf = (t) => {
    if (t === "economic_crisis" || t === "crisis" || t === "conflict" || t === "crime") return "#ef4444";
    if (t === "political_law" || t === "era_transition" || t === "institution_change") return "#f59e0b";
    if (t === "invention" || t === "discovery" || t === "innovation") return "#10b981";
    if (t === "death_legacy" || t === "birth" || t === "marriage") return "#a855f7";
    return "#38bdf8";
  };

  let edgesSvg = "";
  list.forEach((e, i) => {
    const to = pos(i);
    (e.cause_ids || []).forEach((cid) => {
      if (idxById[cid] !== undefined) {
        const fr = pos(idxById[cid]);
        edgesSvg += `<line x1="${fr.x}" y1="${fr.y}" x2="${to.x}" y2="${to.y}" stroke="#60a5fa" stroke-width="1.8" stroke-opacity="0.72" marker-end="url(#hs-arrow)" />`;
      }
    });
  });

  let nodesSvg = "";
  list.forEach((e, i) => {
    const p = pos(i);
    const col = colorOf(e.event_type);
    const eye = Number(e.perceptions_count || 0) > 0 ? " 👁" : "";
    const shortType = _hsEsc(String(e.event_type || "").slice(0, 18));
    nodesSvg +=
      `<g style="cursor:pointer;" data-eid="${_hsEsc(e.event_id)}" onclick="hsInspectEvent(this.getAttribute('data-eid'))">` +
      `<rect x="${p.x - 90}" y="${p.y - 20}" width="180" height="42" rx="6" fill="#0f172a" stroke="${col}" stroke-width="1.6" />` +
      `<text x="${p.x - 82}" y="${p.y - 4}" fill="${col}" font-size="10" font-family="monospace" font-weight="700">Año ${Number(e.calendar_year || 0)} · ${shortType}${eye}</text>` +
      `<text x="${p.x - 82}" y="${p.y + 12}" fill="#cbd5e1" font-size="9.5" font-family="monospace">${_hsEsc(e.event_id)}</text>` +
      `</g>`;
  });

  box.innerHTML =
    `<svg viewBox="0 0 ${svgW} ${svgH}" style="width:100%; height:auto; max-height:300px; background:#070b13; border-radius:6px; border:1px solid var(--border-color);">` +
    `<defs><marker id="hs-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#60a5fa"/></marker></defs>` +
    edgesSvg + nodesSvg + `</svg>`;
}

function _hsRenderFamilyTreeSvg(members, familyName) {
  const list = (members || []).slice(0, 24);
  if (!list.length) return "";
  const byGen = {};
  list.forEach((m) => {
    const g = Number(m.generation || 1);
    if (!byGen[g]) byGen[g] = [];
    byGen[g].push(m);
  });
  const gens = Object.keys(byGen).map(Number).sort((a, b) => a - b);
  const nodeW = 148;
  const nodeH = 40;
  const gapX = 18;
  const gapY = 66;
  const padX = 18;
  const padY = 22;
  const maxCols = Math.max(1, ...gens.map((g) => byGen[g].length));
  const svgW = Math.max(460, padX * 2 + maxCols * (nodeW + gapX));
  const svgH = padY * 2 + gens.length * gapY + 12;
  const coords = {};

  gens.forEach((g, rIdx) => {
    const row = byGen[g];
    const rowW = row.length * nodeW + (row.length - 1) * gapX;
    const startX = Math.max(padX, (svgW - rowW) / 2);
    row.forEach((m, cIdx) => {
      coords[m.name] = {
        x: startX + cIdx * (nodeW + gapX) + nodeW / 2,
        y: padY + rIdx * gapY + nodeH / 2,
      };
    });
  });

  let edges = "";
  list.forEach((m) => {
    const childPos = coords[m.name];
    if (!childPos) return;
    (m.parents || []).forEach((pName) => {
      const parPos = coords[pName];
      if (parPos) {
        edges += `<line x1="${parPos.x}" y1="${parPos.y + nodeH / 2}" x2="${childPos.x}" y2="${childPos.y - nodeH / 2}" stroke="#a855f7" stroke-width="1.5" stroke-opacity="0.72" />`;
      }
    });
  });

  let nodes = "";
  list.forEach((m) => {
    const p = coords[m.name];
    if (!p) return;
    const stroke = m.alive ? "#34d399" : "#f59e0b";
    const fill = m.alive ? "#062c22" : "#271a0c";
    const icon = m.alive ? "●" : "✝";
    const safeName = _hsEsc(m.name);
    const shortName = _hsEsc(String(m.name || "").slice(0, 14));
    const shortRole = _hsEsc(String(m.role || "Habitante").slice(0, 19));
    nodes +=
      `<g style="cursor:pointer;" data-npc="${safeName}" onclick="hsOpenBiography(this.getAttribute('data-npc'))">` +
      `<rect x="${p.x - nodeW / 2}" y="${p.y - nodeH / 2}" width="${nodeW}" height="${nodeH}" rx="6" fill="${fill}" stroke="${stroke}" stroke-width="1.5" />` +
      `<text x="${p.x - nodeW / 2 + 7}" y="${p.y - 3}" fill="${stroke}" font-size="10" font-family="monospace" font-weight="700">${icon} G${Number(m.generation || 1)} · ${shortName}</text>` +
      `<text x="${p.x - nodeW / 2 + 7}" y="${p.y + 12}" fill="#cbd5e1" font-size="9" font-family="sans-serif">${shortRole}</text>` +
      `</g>`;
  });

  return (
    `<div style="margin-top:0.5rem;">` +
    `<div style="font-size:0.7rem; color:#c084fc; font-weight:600; margin-bottom:0.25rem;">🌳 Árbol Genealógico Interactivo — Linaje ${_hsEsc(familyName)} (clic en un nodo para abrir su biografía)</div>` +
    `<svg viewBox="0 0 ${svgW} ${svgH}" style="width:100%; height:auto; max-height:240px; background:#070b13; border-radius:6px; border:1px solid var(--border-color);">${edges}${nodes}</svg>` +
    `</div>`
  );
}

function _hsRenderContextCard(chron) {
  const ctxEl = document.getElementById("hs-context-card");
  if (!ctxEl) return;
  const ex = (chron && chron.extra_context) || {};
  if (chron.level === "biography") {
    const status = ex.alive ? "<span style='color:#34d399;'>Vivo</span>" : `<span style='color:#f87171;'>✝ Fallecido (${_hsEsc(ex.cause_of_death || "vejez")})</span>`;
    const pb = ex.participation_breakdown || {};
    ctxEl.innerHTML =
      `<div><strong>${_hsEsc(chron.subject)}</strong> · ${status} · Oficio: <strong>${_hsEsc(ex.role || "—")}</strong> · Familia: <strong>${_hsEsc(ex.family_name || "—")}</strong></div>` +
      `<div style="margin-top:0.25rem; color:#94a3b8; font-size:0.73rem;">Roles (§16.3): actor/protagonista=<strong>${Number(pb.protagonist_count || 0)}</strong> · afectado=<strong>${Number(pb.affected_count || 0)}</strong> · solo testigo=<strong>${Number(pb.witness_only_count || 0)}</strong></div>`;
    return;
  }
  if (chron.level === "family_history") {
    const mems = ex.members || [];
    const pills = mems.slice(0, 12).map((m) =>
      `<button type="button" class="btn btn-secondary btn-sm" style="padding:0.12rem 0.4rem; font-size:0.7rem;" data-npc="${_hsEsc(m.name)}" onclick="hsOpenBiography(this.getAttribute('data-npc'))">${m.alive ? "●" : "✝"} Gen ${Number(m.generation || 1)} · ${_hsEsc(m.name)}</button>`
    ).join(" ");
    ctxEl.innerHTML =
      `<div><strong>Linaje ${_hsEsc(chron.subject)}</strong> · Vivos: <strong>${Number(ex.living_count || 0)}</strong> · Fallecidos ✝: <strong>${Number(ex.deceased_count || 0)}</strong> · Generaciones: <strong>${Number(ex.generations_count || 0)}</strong></div>` +
      `<div style="margin-top:0.35rem; display:flex; flex-wrap:wrap; gap:0.28rem;">${pills}</div>` +
      _hsRenderFamilyTreeSvg(mems, chron.subject);
    return;
  }
  const monBadge = Array.isArray(ex.monuments) && ex.monuments.length
    ? ` · Monumentos: <strong>${ex.monuments.length}</strong>`
    : (ex.monuments_count ? ` · Monumentos: <strong>${Number(ex.monuments_count)}</strong>` : "");
  ctxEl.innerHTML =
    `<div><strong>${_hsEsc(chron.subject)}</strong> · Nivel <code>${_hsEsc(chron.level)}</code> · Estilo <code>${_hsEsc(chron.style)}</code> · ` +
    `Eventos verificados: <strong>${Number(chron.events_count || 0)}</strong> · Percepciones divergentes: <strong>${(chron.divergent_perceptions || []).length}</strong>${monBadge}</div>`;
}

function _hsRenderChronicle(chron, pfcMetrics) {
  _hsLastChronicle = chron;
  _hsRenderAuditBadge(chron.grounding_audit, pfcMetrics);
  _hsRenderContextCard(chron);
  _hsRenderCausalGraphSvg(chron.entries || []);

  const narrEl = document.getElementById("hs-narrative-box");
  if (narrEl) {
    const chapters = chron.chapters || [];
    if (chapters.length && chron.style === "cronica") {
      narrEl.innerHTML = chapters.map((ch, i) =>
        `<div style="margin-bottom:0.85rem; padding:0.7rem 0.85rem; background:rgba(15,23,42,0.72); border-left:3px solid #3b82f6; border-radius:4px;">` +
        `<div style="font-weight:700; color:#93c5fd; margin-bottom:0.3rem;">Capítulo ${i + 1} · ${_hsEsc(ch.title)} <span style="color:#94a3b8; font-weight:400;">(${_hsEsc(ch.year_span)})</span></div>` +
        `<div style="line-height:1.58; color:#e2e8f0;">${_hsLinkifyEventIds(ch.prose)}</div>` +
        `</div>`
      ).join("");
    } else {
      narrEl.innerHTML = `<div style="white-space:pre-wrap; line-height:1.56; color:#e2e8f0;">${_hsLinkifyEventIds(chron.narrative || "")}</div>`;
    }
  }
}

function _hsRenderPfcMetrics(m) {
  const el = document.getElementById("hs-pfc-metrics-box");
  if (!el || !m) return;
  const ct = m.causal_traceability || {};
  const bc = m.biographical_coherence || {};
  const gc = m.generational_continuity || {};
  const ce = m.cultural_and_institutional_evolution || {};
  const lr = m.loss_and_rediscovery || {};
  const hd = m.historical_diversity || {};
  const hf = m.historian_fidelity || {};
  const pf = m.performance || {};
  el.innerHTML =
    `<div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(150px, 1fr)); gap:0.45rem; font-size:0.73rem;">` +
    `<div style="background:#080c14; padding:0.45rem; border-radius:4px; border:1px solid var(--border-color);"><div style="color:#94a3b8;">1. Trazabilidad Causal</div><strong style="color:#38bdf8;">${Math.round(Number(ct.causal_linked_ratio || 0) * 100)}%</strong> (${Number(ct.total_causal_edges || 0)} aristas · ${Number(ct.broken_causal_edges || 0)} rotas)</div>` +
    `<div style="background:#080c14; padding:0.45rem; border-radius:4px; border:1px solid var(--border-color);"><div style="color:#94a3b8;">2. Coherencia Biográfica</div><strong style="color:#34d399;">${Number(bc.contradictions_count || 0)} contradicciones</strong> (score ${Number(bc.coherence_score || 1)})</div>` +
    `<div style="background:#080c14; padding:0.45rem; border-radius:4px; border:1px solid var(--border-color);"><div style="color:#94a3b8;">3. Continuidad Generacional</div><strong>${Number(gc.legacies_processed || 0)}</strong> legados · <strong>${Number(gc.vocational_variations_count || 0)}</strong> var. voc. · 0 clon=${gc.zero_auto_cloned_skills ? "✔" : "✖"}</div>` +
    `<div style="background:#080c14; padding:0.45rem; border-radius:4px; border:1px solid var(--border-color);"><div style="color:#94a3b8;">4. Cultura e Instituciones</div><strong>${Number(ce.reinterpretations_total || 0)}</strong> reinterp. · <strong>${Number(ce.monuments_count || 0)}</strong> monum. · <strong>${Number(ce.emergent_practices_count || 0)}</strong> nuevas</div>` +
    `<div style="background:#080c14; padding:0.45rem; border-radius:4px; border:1px solid var(--border-color);"><div style="color:#94a3b8;">5. Pérdida y Redescubrimiento</div><strong>${Number(lr.lost_individual_skills_count || 0) + Number(lr.lost_technologies_count || 0)}</strong> pérd. · <strong>${Number(lr.rediscovered_technologies_count || 0)}</strong> redesc. · <strong>${Number(lr.obsolete_technologies_count || 0)}</strong> obsol.</div>` +
    `<div style="background:#080c14; padding:0.45rem; border-radius:4px; border:1px solid var(--border-color);"><div style="color:#94a3b8;">6. Diversidad Histórica</div><strong>${Number(hd.distinct_event_types_count || 0)}</strong> tipos · <strong>${Number(hd.distinct_sources_count || 0)}</strong> fuentes · <strong>${Number(hd.events_with_divergent_perceptions || 0)}</strong> perc.</div>` +
    `<div style="background:#080c14; padding:0.45rem; border-radius:4px; border:1px solid var(--border-color);"><div style="color:#94a3b8;">7. Fidelidad Historiador</div><strong style="color:#34d399;">${Math.round(Number(hf.grounding_score || 1) * 100)}%</strong> · ${Number(hf.hallucinations_blocked || 0)} aluc. bloqueadas</div>` +
    `<div style="background:#080c14; padding:0.45rem; border-radius:4px; border:1px solid var(--border-color);"><div style="color:#94a3b8;">8. Rendimiento y Escala</div><strong>${Number(pf.avg_ms_per_year || 0)} ms/año</strong> · ${Number(pf.active_events_in_ram || 0)} ev. RAM · ${Number(pf.archived_events_indexed || 0)} arch.</div>` +
    `</div>`;
}

function _hsRenderEventDossier(dos) {
  const el = document.getElementById("hs-dossier-box");
  if (!el) return;
  if (!dos || !dos.success) {
    el.innerHTML = `<div style="color:#94a3b8; font-size:0.78rem;">Haz clic en cualquier cita <code>evt_...</code> de la crónica o nodo del grafo para inspeccionar su Expediente Forense completo.</div>`;
    return;
  }
  const ev = dos.event || {};
  const tvp = dos.truth_vs_perceptions || {};
  const roles = dos.participants_by_role || {};
  const anc = dos.causal_ancestry || [];
  const desc = dos.causal_descendants || [];
  const percs = tvp.divergent_versions || [];

  const ancHtml = anc.length
    ? anc.map((a) => `<div>← <button type="button" class="btn btn-secondary btn-sm" style="padding:0.05rem 0.3rem; font-size:0.68rem;" data-eid="${_hsEsc(a.event_id)}" onclick="hsInspectEvent(this.getAttribute('data-eid'))">${_hsEsc(a.event_id)}</button> [Año ${Number(a.calendar_year || 0)}] ${_hsEsc(a.action_summary)}</div>`).join("")
    : `<div style="color:#64748b;">Evento raíz (sin causas previas registradas).</div>`;

  const descHtml = desc.length
    ? desc.map((d) => `<div>→ <button type="button" class="btn btn-secondary btn-sm" style="padding:0.05rem 0.3rem; font-size:0.68rem;" data-eid="${_hsEsc(d.event_id)}" onclick="hsInspectEvent(this.getAttribute('data-eid'))">${_hsEsc(d.event_id)}</button> [Año ${Number(d.calendar_year || 0)}] ${_hsEsc(d.action_summary)}</div>`).join("")
    : `<div style="color:#64748b;">Sin consecuencias posteriores registradas todavía.</div>`;

  const percHtml = percs.length
    ? percs.map((p) =>
        `<div style="background:rgba(120,53,15,0.28); border:1px solid rgba(251,191,36,0.4); border-radius:4px; padding:0.45rem; margin-bottom:0.35rem;">` +
        `<div style="font-size:0.7rem; color:#fbbf24;"><strong>${_hsEsc(p.observer)}</strong> · <code>${_hsEsc(p.distortion_type)}</code></div>` +
        `<div style="font-size:0.76rem; color:#fef3c7;">«${_hsEsc(p.belief)}»</div>` +
        `</div>`
      ).join("")
    : `<div style="color:#64748b; font-size:0.75rem;">Sin distorsiones ni rumores divergentes sobre este hecho.</div>`;

  const evid = ev.evidence || {};
  const srcsTxt = (evid.sources || ["simulator_state"]).join(", ");
  const certPct = Math.round(Number(evid.certainty != null ? evid.certainty : 1.0) * 100);
  const safeEid = _hsEsc(ev.event_id);

  el.innerHTML =
    `<div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.35rem; margin-bottom:0.5rem;">` +
      `<div><code style="color:#60a5fa; font-weight:700;">${safeEid}</code> · ` +
      `<strong>Año ${Number(ev.calendar_year || 0)}</strong> · <code>${_hsEsc(ev.event_type)}</code> · ` +
      `<span style="color:#34d399;">${certPct}% ${_hsEsc(dos.certainty_label)}</span>` +
      ` · <span style="color:#94a3b8; font-size:0.7rem;">dur=${Number(ev.duration_ticks || 1)}t · fuentes=[${_hsEsc(srcsTxt)}]</span>` +
      `${dos.archived ? " · <span style='color:#fbbf24;'>[Archivado]</span>" : ""}</div>` +
      `<div style="display:flex; gap:0.28rem;">` +
        `<button type="button" class="btn btn-secondary btn-sm" style="padding:0.1rem 0.4rem; font-size:0.68rem;" data-eid="${safeEid}" onclick="hsExportDossier(this.getAttribute('data-eid'),'html')">⬇ HTML</button>` +
        `<button type="button" class="btn btn-secondary btn-sm" style="padding:0.1rem 0.4rem; font-size:0.68rem;" data-eid="${safeEid}" onclick="hsExportDossier(this.getAttribute('data-eid'),'markdown')">⬇ MD</button>` +
      `</div>` +
    `</div>` +
    `<div style="display:grid; grid-template-columns:1fr 1fr; gap:0.55rem; margin-bottom:0.65rem;">` +
      `<div style="background:rgba(6,78,59,0.22); border:1px solid rgba(52,211,153,0.4); border-radius:5px; padding:0.55rem;">` +
        `<div style="font-size:0.7rem; font-weight:700; color:#34d399; margin-bottom:0.25rem;">✔ HECHO OBJETIVO DEL SIMULADOR</div>` +
        `<div style="font-size:0.78rem; color:#e2e8f0;">${_hsEsc(tvp.objective_fact)}</div>` +
        `<div style="margin-top:0.35rem; font-size:0.69rem; color:#94a3b8;">Precondiciones: <code>${_hsEsc(JSON.stringify(tvp.preconditions || {}))}</code></div>` +
      `</div>` +
      `<div style="background:rgba(120,53,15,0.16); border:1px solid rgba(251,191,36,0.35); border-radius:5px; padding:0.55rem;">` +
        `<div style="font-size:0.7rem; font-weight:700; color:#fbbf24; margin-bottom:0.25rem;">👁 PERCEPCIONES / RUMORES / PROPAGANDA</div>` +
        percHtml +
      `</div>` +
    `</div>` +
    `<div style="font-size:0.74rem; margin-bottom:0.5rem; background:#080c14; padding:0.45rem; border-radius:4px; border:1px solid var(--border-color);">` +
      `<div><strong>Roles (§16.3):</strong> Actores: ${_hsEsc((roles.actors || []).concat(roles.other || []).join(", ") || "—")} · ` +
      `Afectados: ${_hsEsc((roles.affected || []).join(", ") || "—")} · Testigos: ${_hsEsc((roles.witnesses || []).join(", ") || "ninguno")}</div>` +
      `<div style="color:#94a3b8; font-size:0.7rem; margin-top:0.2rem;">${_hsEsc(dos.causal_caution_note || "")}</div>` +
    `</div>` +
    `<div style="font-size:0.74rem; margin-bottom:0.45rem;"><strong style="color:#93c5fd;">Causas directas e indirectas (${anc.length}):</strong>${ancHtml}</div>` +
    `<div style="font-size:0.74rem;"><strong style="color:#a7f3d0;">Consecuencias inmediatas y diferidas (${desc.length}):</strong>${descHtml}</div>`;
}

async function hsInitStudio() {
  const [catR, pfcR] = await Promise.all([
    _hsFetchJson("/api/v2/historian/catalog"),
    _hsFetchJson("/api/v2/pfc_metrics"),
  ]);
  if (catR.ok) {
    _hsCatalogCache = catR.data;
    _hsPopulateSubjectsForLevel();
    const featSel = document.getElementById("hs-featured-select");
    if (featSel) {
      featSel.innerHTML = `<option value="">Eventos destacados (elige para abrir expediente)...</option>`;
      (catR.data.featured_events || []).forEach((fe) => {
        const o = document.createElement("option");
        o.value = fe.event_id;
        o.textContent = `[Año ${fe.calendar_year} · ${fe.event_type} · ←${fe.causes_count} →${fe.consequences_count} 👁${fe.perceptions_count}] ${fe.event_id} — ${fe.summary}`;
        featSel.appendChild(o);
      });
    }
  }
  if (pfcR.ok) _hsRenderPfcMetrics(pfcR.data);
  await hsGenerateChronicle();
}

async function hsGenerateChronicle() {
  const lvl = (document.getElementById("hs-level") || {}).value || "global";
  const subjSel = document.getElementById("hs-subject-select");
  const subject = (subjSel && subjSel.value) || "";
  const style = (document.getElementById("hs-style") || {}).value || "cronica";
  const useLlm = Boolean((document.getElementById("hs-use-llm") || {}).checked);
  const url =
    `/api/v2/chronicle?level=${encodeURIComponent(lvl)}&subject=${encodeURIComponent(subject)}` +
    `&style=${encodeURIComponent(style)}&use_llm=${useLlm ? "true" : "false"}`;
  const [chR, pfcR] = await Promise.all([
    _hsFetchJson(url),
    _hsFetchJson("/api/v2/pfc_metrics"),
  ]);
  if (pfcR.ok) _hsRenderPfcMetrics(pfcR.data);
  if (chR.ok) {
    _hsRenderChronicle(chR.data, pfcR.ok ? pfcR.data : null);
  }
}

async function hsInspectEvent(eventId) {
  const eid = eventId || ((document.getElementById("hs-featured-select") || {}).value || "");
  if (!eid) return;
  const r = await _hsFetchJson(`/api/v2/historian/event?event_id=${encodeURIComponent(eid)}`);
  _hsRenderEventDossier(r.data);
}

async function hsOpenBiography(npcName) {
  const lvlEl = document.getElementById("hs-level");
  const stEl = document.getElementById("hs-style");
  if (lvlEl) lvlEl.value = "biography";
  if (stEl) stEl.value = "biografia";
  _hsPopulateSubjectsForLevel();
  const subjSel = document.getElementById("hs-subject-select");
  if (subjSel) subjSel.value = npcName;
  await hsGenerateChronicle();
}

async function hsExportChronicle(exportFmt) {
  const lvl = (document.getElementById("hs-level") || {}).value || "global";
  const subj = ((document.getElementById("hs-subject-select") || {}).value || "");
  const style = (document.getElementById("hs-style") || {}).value || "cronica";
  const url =
    `/api/v2/chronicle?level=${encodeURIComponent(lvl)}&subject=${encodeURIComponent(subj)}` +
    `&style=${encodeURIComponent(style)}&export=${encodeURIComponent(exportFmt || "html")}`;
  const r = await _hsFetchJson(url);
  if (!r.ok || !r.data.export) return;
  const exp = r.data.export;
  const blob = new Blob([exp.content], { type: exp.content_type || "text/plain;charset=utf-8" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = exp.filename || `cronica.${exportFmt}`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 1500);
}

async function hsRunDemo(demoId) {
  const narrEl = document.getElementById("hs-narrative-box");
  if (narrEl) {
    narrEl.innerHTML = `<div style="color:#fbbf24;">⏳ Ejecutando demostración auditable '${_hsEsc(demoId)}' en vivo sobre el simulador...</div>`;
  }
  const r = await _hsFetchJson("/api/v2/historian/demo", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ demo: demoId }),
  });
  if (!r.ok || !r.data.success) {
    if (narrEl) narrEl.textContent = `Error en demo: ${JSON.stringify(r.data)}`;
    return;
  }
  _hsCatalogCache = r.data.catalog || _hsCatalogCache;
  _hsPopulateSubjectsForLevel();
  const featSel = document.getElementById("hs-featured-select");
  if (featSel && _hsCatalogCache) {
    featSel.innerHTML = `<option value="">Eventos destacados (elige para abrir expediente)...</option>`;
    (_hsCatalogCache.featured_events || []).forEach((fe) => {
      const o = document.createElement("option");
      o.value = fe.event_id;
      o.textContent = `[Año ${fe.calendar_year} · ${fe.event_type} · ←${fe.causes_count} →${fe.consequences_count} 👁${fe.perceptions_count}] ${fe.event_id} — ${fe.summary}`;
      featSel.appendChild(o);
    });
  }
  if (r.data.pfc_metrics) _hsRenderPfcMetrics(r.data.pfc_metrics);
  if (r.data.chronicle) _hsRenderChronicle(r.data.chronicle, r.data.pfc_metrics);
  if (r.data.dossier) _hsRenderEventDossier(r.data.dossier);
  if (typeof loadWorldData === "function") loadWorldData(true);
}

async function hsExportDossier(eventId, exportFmt) {
  if (!eventId) return;
  const r = await _hsFetchJson(`/api/v2/historian/event?event_id=${encodeURIComponent(eventId)}&export=${encodeURIComponent(exportFmt || "html")}`);
  if (!r.ok || !r.data.export) return;
  const exp = r.data.export;
  const blob = new Blob([exp.content], { type: exp.content_type || "text/plain;charset=utf-8" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = exp.filename || `expediente_${eventId}.${exportFmt}`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 1500);
}

async function hsCompareTwinWorlds() {
  const narrEl = document.getElementById("hs-narrative-box");
  const eraId = (_hsCatalogCache && _hsCatalogCache.era_id) || "antiquity_100ce";
  if (narrEl) {
    narrEl.innerHTML = `<div style="color:#fbbf24;">⏳ Simulando 2 mundos gemelos aislados en '${_hsEsc(eraId)}' (50 años · seed=101 vs seed=202) para demostrar historia emergente no determinista...</div>`;
  }
  const r = await _hsFetchJson(`/api/v2/compare_seeds?era_id=${encodeURIComponent(eraId)}&seed_a=101&seed_b=202&decades=5`);
  if (!r.ok || !r.data.diff) {
    if (narrEl) narrEl.textContent = `Error en comparativa de mundos gemelos: ${JSON.stringify(r.data)}`;
    return;
  }
  const wa = r.data.world_a || {};
  const wb = r.data.world_b || {};
  const df = r.data.diff || {};
  if (narrEl) {
    narrEl.innerHTML =
      `<div style="padding:0.75rem; background:rgba(15,23,42,0.78); border:1px solid rgba(56,189,248,0.45); border-radius:6px;">` +
        `<div style="font-weight:700; color:#38bdf8; margin-bottom:0.4rem;">⚖️ Comparativa Histórica de Mundos Gemelos (PFC §18.2)</div>` +
        `<div style="font-size:0.78rem; color:#e2e8f0; margin-bottom:0.6rem;">${_hsEsc(df.summary)}</div>` +
        `<div style="display:grid; grid-template-columns:1fr 1fr; gap:0.6rem; font-size:0.74rem;">` +
          `<div style="background:#080c14; padding:0.55rem; border-radius:5px; border:1px solid rgba(52,211,153,0.4);">` +
            `<div style="color:#34d399; font-weight:700;">Mundo A · Seed ${Number(wa.seed || 101)}</div>` +
            `<div>Población: ${Number(wa.population_start)} → ${Number(wa.population_end)} (+${Number(wa.births)} / -${Number(wa.deaths)})</div>` +
            `<div>Materiales: <strong>${Number(wa.materials_count)}</strong> · Tecnologías: <strong>${Number(wa.technologies_count)}</strong> (v2+: ${Number(wa.iterations_v2_count)})</div>` +
            `<div style="color:#94a3b8; margin-top:0.25rem;">Únicas A: ${_hsEsc((df.unique_technologies_a_sample || []).join(", ") || "—")}</div>` +
          `</div>` +
          `<div style="background:#080c14; padding:0.55rem; border-radius:5px; border:1px solid rgba(192,132,252,0.4);">` +
            `<div style="color:#c084fc; font-weight:700;">Mundo B · Seed ${Number(wb.seed || 202)}</div>` +
            `<div>Población: ${Number(wb.population_start)} → ${Number(wb.population_end)} (+${Number(wb.births)} / -${Number(wb.deaths)})</div>` +
            `<div>Materiales: <strong>${Number(wb.materials_count)}</strong> · Tecnologías: <strong>${Number(wb.technologies_count)}</strong> (v2+: ${Number(wb.iterations_v2_count)})</div>` +
            `<div style="color:#94a3b8; margin-top:0.25rem;">Únicas B: ${_hsEsc((df.unique_technologies_b_sample || []).join(", ") || "—")}</div>` +
          `</div>` +
        `</div>` +
      `</div>`;
  }
}
