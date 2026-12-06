// =============================================================================
// Panel Interactivo Motor v2 (Multiépoca · Historia Causal · Ciencia · Multiescala · Multi-Sociedad)
// Consume exclusivamente los endpoints REST /api/v2/*
// =============================================================================

async function _v2FetchJson(url, options) {
  const res = await fetch(url, options || {});
  const data = await res.json();
  return { ok: res.ok, status: res.status, data };
}

function _v2Esc(txt) {
  return String(txt == null ? "" : txt)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

async function refreshV2Dashboard() {
  const statusEl = document.getElementById("v2-era-summary");
  const sciEl = document.getElementById("v2-science-summary");
  const rulesEl = document.getElementById("v2-rules-summary");
  const socEl = document.getElementById("v2-societies-summary");
  if (!statusEl) return;

  try {
    const [eraR, sciR, rulesR, socR, msR] = await Promise.all([
      _v2FetchJson("/api/v2/era"),
      _v2FetchJson("/api/v2/science"),
      _v2FetchJson("/api/v2/rules"),
      _v2FetchJson("/api/v2/societies"),
      _v2FetchJson("/api/v2/multiscale?target_era=contemporary_2026"),
    ]);

    if (eraR.ok) {
      const e = eraR.data;
      const cm = e.communication_profile || {};
      const tr = e.travel_profile || {};
      statusEl.innerHTML =
        `<div><strong>${_v2Esc(e.era_name)}</strong> (<code>${_v2Esc(e.era_id)}</code> · Motor v${_v2Esc(e.engine_version)})</div>` +
        `<div style="margin-top:0.35rem; color:#94a3b8;">Año: <strong style="color:#fbbf24;">${_v2Esc(e.formatted_calendar_year)}</strong> · ` +
        `Moneda: <strong>${_v2Esc(e.currency && e.currency.name)} (${_v2Esc(e.currency && e.currency.symbol)})</strong> · ` +
        `Población: <strong>${e.npcs_count}</strong> · Instituciones: <strong>${e.institutions_count}</strong> · Migraciones: <strong>${(e.migrations || []).length}</strong></div>` +
        `<div style="margin-top:0.25rem; color:#94a3b8;">Difusión inter-regional: <strong>${cm.cross_region_enabled ? "Activa" : "Solo local/oral"}</strong> · Velocidad viaje: <strong>${tr.speed_multiplier || 1}x</strong></div>`;
    }

    if (sciR.ok && sciEl) {
      const m = sciR.data.metrics || {};
      const techs = sciR.data.technologies || [];
      const listHtml = techs.slice(-5).map((t) =>
        `<li><code>[${_v2Esc(t.maturity)}]</code> <strong>${_v2Esc(t.name)}</strong> v${t.version} (${_v2Esc(t.inventor_npc)}, adoptantes: ${(t.adopters || []).length})</li>`
      ).join("") || `<li style="color:#64748b;">Aún sin tecnologías emergentes registradas.</li>`;
      sciEl.innerHTML =
        `<div>Investigaciones: <strong>${m.investigations_count || 0}</strong> · Hipótesis: <strong>${m.hypotheses_count || 0}</strong> (falsadas: ${m.hypotheses_falsified || 0}) · Ensayos: <strong>${m.trials_count || 0}</strong></div>` +
        `<div style="margin-top:0.25rem; color:#34d399;">Materiales emergentes: <strong>${m.novelty_emergent_materials || 0}</strong> · Tecnologías: <strong>${m.novelty_emergent_technologies || 0}</strong> · Calibración: <strong>${Math.round((m.scientific_calibration_ratio || 1) * 100)}%</strong></div>` +
        `<ul style="margin:0.45rem 0 0 1.1rem; font-size:0.75rem;">${listHtml}</ul>`;
    }

    if (rulesR.ok && rulesEl) {
      const st = rulesR.data.state || {};
      const anomCnt = Object.keys(st.anomalies || {}).length;
      const rulesList = Object.values(st.rules || {});
      rulesEl.innerHTML =
        `<div>Modelo físico: <strong style="color:#38bdf8;">v${_v2Esc(rulesR.data.model_version)}</strong> · Modificadores activos: <strong>${rulesR.data.active_modifiers_count || 0}</strong> · Anomalías: <strong>${anomCnt}</strong></div>` +
        `<div style="margin-top:0.3rem; color:#94a3b8;">Reglas propuestas: ${rulesList.length} (activas: ${rulesList.filter((r) => r.status === "active").length}, rechazadas: ${rulesList.filter((r) => r.status === "rejected").length})</div>`;
    }

    if (socR.ok && socEl) {
      const ov = socR.data;
      const rows = (ov.societies || []).map((s) =>
        `<li><strong>${_v2Esc(s.name)}</strong> [<code>${_v2Esc(s.era_id)}</code>] · Pob: ${s.population} · Apertura: ${s.openness} · Espec: ${_v2Esc((s.specializations || []).join(", ") || "en desarrollo")}</li>`
      ).join("");
      socEl.innerHTML =
        `<div>Desfase asíncrono de épocas: <strong style="color:${ov.has_asynchronous_era_lag ? "#fbbf24" : "#94a3b8"};">${ov.has_asynchronous_era_lag ? "SÍ (divergencia activa)" : "Alineadas"}</strong></div>` +
        `<ul style="margin:0.4rem 0 0 1.1rem; font-size:0.75rem;">${rows}</ul>`;
    }

    if (msR.ok) {
      const msOut = document.getElementById("v2-multiscale-output");
      if (msOut && !msOut.dataset.userRan) {
        const rd = msR.data.era_transition_readiness;
        msOut.textContent =
          `Años comprimidos acumulados: ${msR.data.total_compressed_years} | Nacimientos: ${msR.data.total_births} | Fallecimientos: ${msR.data.total_deaths}` +
          (rd ? ` | Preparación hacia 2026: ${rd.conditions_met_count}/${rd.conditions_total} (${rd.eligible ? "ELEGIBLE" : "no elegible"}, sin fecha obligatoria)` : "");
      }
    }
  } catch (err) {
    statusEl.textContent = `Error al consultar /api/v2/*: ${err.message}`;
  }
}

async function v2SwitchEra(societalChoice) {
  const sel = document.getElementById("v2-target-era-select");
  const out = document.getElementById("v2-multiscale-output");
  if (!sel) return;
  const target = sel.value;
  const payload = { target_era_id: target, reason: "web_ui_v2" };
  if (societalChoice) {
    payload.societal_choice = societalChoice;
  } else {
    payload.force = true;
  }
  const r = await _v2FetchJson("/api/v2/era/switch", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (out) {
    out.dataset.userRan = "1";
    out.textContent = r.ok
      ? `Resolución de época (${societalChoice || "switch"} -> ${target}): transitioned=${r.data.transitioned !== false}`
      : `Bloqueado (${r.status}): ${r.data.error || "condiciones no cumplidas"}`;
  }
  await refreshV2Dashboard();
}

async function v2AdvanceMultiscale() {
  const stepsEl = document.getElementById("v2-ms-steps");
  const scaleEl = document.getElementById("v2-ms-scale");
  const out = document.getElementById("v2-multiscale-output");
  const steps = Math.max(1, parseInt((stepsEl && stepsEl.value) || "1", 10));
  const scale = (scaleEl && scaleEl.value) || "decade";
  const r = await _v2FetchJson("/api/v2/multiscale/advance", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ steps, scale }),
  });
  if (out) {
    out.dataset.userRan = "1";
    out.textContent = r.ok && r.data.interval
      ? `${r.data.interval.summary} (${r.data.interval.elapsed_wall_ms} ms)`
      : `Resultado: ${JSON.stringify(r.data)}`;
  }
  await refreshV2Dashboard();
}

async function v2LoadChronicle() {
  const lvlEl = document.getElementById("v2-chronicle-level");
  const subjEl = document.getElementById("v2-chronicle-subject");
  const out = document.getElementById("v2-chronicle-output");
  const level = (lvlEl && lvlEl.value) || "global";
  const subject = encodeURIComponent((subjEl && subjEl.value.trim()) || "");
  const r = await _v2FetchJson(`/api/v2/chronicle?level=${encodeURIComponent(level)}&subject=${subject}`);
  if (out) {
    out.textContent = r.ok
      ? `[${r.data.level} · ${r.data.subject} · ${r.data.events_count} eventos · grounded=${r.data.grounded_only_in_recorded_facts}]\n\n${r.data.narrative}`
      : `Error: ${JSON.stringify(r.data)}`;
  }
}

async function v2StepSocieties() {
  const r = await _v2FetchJson("/api/v2/societies/step", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ years: 5 }),
  });
  const out = document.getElementById("v2-multiscale-output");
  if (out && r.ok) {
    out.dataset.userRan = "1";
    out.textContent = `Avance multi-sociedad (+5 años): ${JSON.stringify(r.data.era_spread)} | desfase=${r.data.has_asynchronous_era_lag}`;
  }
  await refreshV2Dashboard();
}

async function v2RunExperiments() {
  const out = document.getElementById("v2-chronicle-output");
  if (out) out.textContent = "Ejecutando batería comparativa v2 (4 regímenes científicos + 4 épocas + 60 años)...";
  const r = await _v2FetchJson("/api/v2/experiments/run");
  if (out) {
    out.textContent = r.ok
      ? JSON.stringify(r.data, null, 2)
      : `Error: ${JSON.stringify(r.data)}`;
  }
}
