// =============================================================================
// Panel Interactivo Motor v2 (Multiépoca · Historia Causal · Ciencia · Multiescala · Multi-Sociedad)
// Consume exclusivamente los endpoints REST /api/v2/* — Hardening XSS completo (Bloque 6)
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
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function _v2RenderTechLineage(techs) {
  if (!techs || !techs.length) {
    return `<div style="color:#64748b;">Aún no hay linajes tecnológicos emergentes registrados.</div>`;
  }
  const byId = {};
  const childrenMap = {};
  techs.forEach((t) => { byId[t.tech_id] = t; });
  const roots = [];
  techs.forEach((t) => {
    if (t.parent_tech_id && byId[t.parent_tech_id]) {
      if (!childrenMap[t.parent_tech_id]) childrenMap[t.parent_tech_id] = [];
      childrenMap[t.parent_tech_id].push(t);
    } else {
      roots.push(t);
    }
  });

  const badgeColor = (mat) => {
    if (mat === "obsolete") return "#f87171";
    if (mat === "diffused") return "#34d399";
    if (mat === "industrializable" || mat === "reproducible") return "#38bdf8";
    return "#fbbf24";
  };

  const renderNode = (t, depth) => {
    const pad = Math.min(depth * 14, 42);
    const arrow = depth > 0 ? "↳ " : "• ";
    const col = badgeColor(t.maturity);
    const strike = t.maturity === "obsolete" ? "text-decoration:line-through; opacity:0.72;" : "";
    const prod = (t.outputs && t.outputs.product_name) ? ` → <em>${_v2Esc(t.outputs.product_name)}</em>` : "";
    const kids = (childrenMap[t.tech_id] || []).map((k) => renderNode(k, depth + 1)).join("");
    return (
      `<div style="padding-left:${pad}px; margin:0.2rem 0; ${strike}">` +
      `${arrow}<code style="color:${col};">[${_v2Esc(t.maturity)}]</code> ` +
      `<strong>${_v2Esc(t.name)}</strong> <span style="color:#fbbf24;">v${Number(t.version || 1)}</span> ` +
      `<span style="color:#94a3b8;">(${_v2Esc(t.inventor_npc)} · adopt: ${(t.adopters || []).length})</span>${prod}` +
      `</div>${kids}`
    );
  };

  return roots.slice(-12).reverse().map((r) => renderNode(r, 0)).join("");
}

function _v2RenderMaterials(materials) {
  if (!materials || !materials.length) {
    return `<div style="color:#64748b;">Aún no hay materiales emergentes descubiertos.</div>`;
  }
  const rows = materials.slice(-8).reverse().map((m) => {
    const compKeys = Object.entries(m.composition || {})
      .map(([k, v]) => `${_v2Esc(k)} ${Math.round(Number(v) * 100)}%`)
      .join(" + ");
    return (
      `<div style="padding:0.22rem 0; border-bottom:1px dashed rgba(148,163,184,0.16);">` +
      `<strong style="color:#a7f3d0;">${_v2Esc(m.name)}</strong> ` +
      `<span style="color:#94a3b8;">(${Math.round(Number(m.thermal_resistance_c || 0))} °C · dureza ${Number(m.hardness || 0).toFixed(1)} · cond ${Number(m.conductivity || 0).toFixed(2)})</span>` +
      (compKeys ? `<div style="font-size:0.7rem; color:#64748b;">Composición: ${compKeys}</div>` : "") +
      `</div>`
    );
  }).join("");
  return `<div style="font-weight:600; color:#cbd5e1; margin-bottom:0.25rem;">Materiales emergentes recientes (${materials.length}):</div>${rows}`;
}

function _v2RenderCausalHistory(histData) {
  const evs = (histData && histData.events) || [];
  const metrics = (histData && histData.metrics) || {};
  if (!evs.length) {
    return `<div style="color:#64748b;">Sin eventos causales registrados todavía.</div>`;
  }
  const header =
    `<div style="margin-bottom:0.45rem; color:#94a3b8;">Eventos totales: <strong>${metrics.total_events || evs.length}</strong> · ` +
    `Enlace causal: <strong>${Math.round(Number(metrics.causal_linked_ratio || 0) * 100)}%</strong> · ` +
    `Con percepciones divergentes: <strong>${metrics.events_with_divergent_perceptions || 0}</strong></div>`;
  const rows = evs.slice(-12).reverse().map((e) => {
    const causesCnt = (e.causes || []).length;
    const percCnt = Object.keys(e.perceptions || {}).length;
    const metaBadges =
      (causesCnt ? ` <span style="color:#38bdf8;">[←${causesCnt} causas]</span>` : "") +
      (percCnt ? ` <span style="color:#c084fc;">[👁 ${percCnt} perc.]</span>` : "");
    return (
      `<div style="padding:0.25rem 0; border-bottom:1px dashed rgba(148,163,184,0.16);">` +
      `<code style="color:#fbbf24;">Año ${Number(e.calendar_year || 0)}</code> ` +
      `<code>[${_v2Esc(e.event_type)}]</code>${metaBadges} ` +
      `<span>${_v2Esc(e.action_summary)}</span>` +
      `</div>`
    );
  }).join("");
  return header + rows;
}

async function refreshV2Dashboard() {
  const statusEl = document.getElementById("v2-era-summary");
  const sciEl = document.getElementById("v2-science-summary");
  const rulesEl = document.getElementById("v2-rules-summary");
  const socEl = document.getElementById("v2-societies-summary");
  const lineageEl = document.getElementById("v2-tech-lineage");
  const matsEl = document.getElementById("v2-materials-grid");
  const causalEl = document.getElementById("v2-causal-graph");
  const readinessEl = document.getElementById("v2-readiness-box");
  if (!statusEl) return;

  const sel = document.getElementById("v2-target-era-select");
  const targetEra = (sel && sel.value) || "contemporary_2026";

  try {
    const [eraR, worldsR, sciR, rulesR, socR, msR, histR] = await Promise.all([
      _v2FetchJson("/api/v2/era"),
      _v2FetchJson("/api/v2/worlds"),
      _v2FetchJson("/api/v2/science"),
      _v2FetchJson("/api/v2/rules"),
      _v2FetchJson("/api/v2/societies"),
      _v2FetchJson(`/api/v2/multiscale?target_era=${encodeURIComponent(targetEra)}`),
      _v2FetchJson("/api/v2/history?limit=15"),
    ]);

    if (worldsR.ok) {
      const wSel = document.getElementById("v2-world-select");
      if (wSel && Array.isArray(worldsR.data.worlds)) {
        const prevChoice = wSel.dataset.userPicked ? wSel.value : worldsR.data.active_scenario_id;
        wSel.innerHTML = "";
        worldsR.data.worlds.forEach((w) => {
          const opt = document.createElement("option");
          opt.value = w.scenario_id;
          const tag = w.society_id ? " [Sociedad]" : "";
          opt.textContent = `${w.name}${tag} — ${w.biomes_count} biomas · ${w.locations_count} salas · ${w.plots_count} solares · ${w.npcs_count} NPCs`;
          wSel.appendChild(opt);
        });
        if (prevChoice && worldsR.data.worlds.some((w) => w.scenario_id === prevChoice)) {
          wSel.value = prevChoice;
        }
        wSel.onchange = () => { wSel.dataset.userPicked = "1"; };
      }
    }

    if (eraR.ok) {
      const e = eraR.data;
      const cm = e.communication_profile || {};
      const tr = e.travel_profile || {};
      statusEl.innerHTML =
        `<div><strong>${_v2Esc(e.scenario_name || e.era_name)}</strong> (<code>${_v2Esc(e.scenario_id)}</code> · <code>${_v2Esc(e.era_id)}</code> · Motor v${_v2Esc(e.engine_version)})</div>` +
        `<div style="margin-top:0.35rem; color:#94a3b8;">Año: <strong style="color:#fbbf24;">${_v2Esc(e.formatted_calendar_year)}</strong> · ` +
        `Modo: <code>${_v2Esc(e.mode || "continuous_evolution")}</code>` +
        (e.world_seed != null ? ` · Seed: <code>${_v2Esc(e.world_seed)}</code>` : "") + ` · ` +
        `Moneda: <strong>${_v2Esc(e.currency && e.currency.name)} (${_v2Esc(e.currency && e.currency.symbol)})</strong> · ` +
        `Biomas: <strong>${Number(e.biomes_count || 0)}</strong> · Salas: <strong>${Number(e.locations_count || 0)}</strong> · Solares: <strong>${Number(e.plots_count || 0)}</strong> · NPCs: <strong>${Number(e.npcs_count || 0)}</strong></div>` +
        `<div style="margin-top:0.25rem; color:#94a3b8;">Difusión inter-regional: <strong>${cm.cross_region_enabled ? "Activa" : "Solo local/oral"}</strong> · Velocidad viaje: <strong>${Number(tr.speed_multiplier || 1)}x</strong> · Migraciones: <strong>${(e.migrations || []).length}</strong></div>`;
    }

    if (sciR.ok && sciEl) {
      const m = sciR.data.metrics || {};
      const drv = sciR.data.autonomy_driver || {};
      const techs = sciR.data.technologies || [];
      const mats = sciR.data.emergent_materials || [];
      const listHtml = techs.slice(-5).map((t) =>
        `<li><code>[${_v2Esc(t.maturity)}]</code> <strong>${_v2Esc(t.name)}</strong> v${Number(t.version || 1)} (${_v2Esc(t.inventor_npc)}, adoptantes: ${(t.adopters || []).length})</li>`
      ).join("") || `<li style="color:#64748b;">Aún sin tecnologías emergentes registradas.</li>`;
      sciEl.innerHTML =
        `<div>Investigaciones: <strong>${Number(m.investigations_count || 0)}</strong> · Hipótesis: <strong>${Number(m.hypotheses_count || 0)}</strong> (falsadas: ${Number(m.hypotheses_falsified || 0)}) · Ensayos: <strong>${Number(m.trials_count || 0)}</strong></div>` +
        `<div style="margin-top:0.25rem; color:#34d399;">Materiales emergentes: <strong>${Number(m.novelty_emergent_materials || 0)}</strong> · Tecnologías: <strong>${Number(m.novelty_emergent_technologies || 0)}</strong> · Calibración: <strong>${Math.round(Number(m.scientific_calibration_ratio || 1) * 100)}%</strong></div>` +
        `<div style="margin-top:0.25rem; color:#38bdf8; font-size:0.74rem;">Autonomía Bloque 5 [<code>${_v2Esc(drv.regime || "scientific_autonomous")}</code>]: ` +
        `desc=${Number(drv.autonomous_discoveries_count || 0)} · inv=${Number(drv.autonomous_inventions_count || 0)} · ` +
        `v2+=${Number(drv.autonomous_iterations_v2_count || 0)} · obsoletas=${Number(drv.autonomous_obsoleted_count || 0)} · ` +
        `redesc=${Number(drv.autonomous_rediscoveries_count || 0)}</div>` +
        `<ul style="margin:0.45rem 0 0 1.1rem; font-size:0.75rem;">${listHtml}</ul>`;
      if (lineageEl) lineageEl.innerHTML = _v2RenderTechLineage(techs);
      if (matsEl) matsEl.innerHTML = _v2RenderMaterials(mats);
    }

    if (rulesR.ok && rulesEl) {
      const st = rulesR.data.state || {};
      const anomCnt = Object.keys(st.anomalies || {}).length;
      const rulesList = Object.values(st.rules || {});
      rulesEl.innerHTML =
        `<div>Modelo físico: <strong style="color:#38bdf8;">v${_v2Esc(rulesR.data.model_version)}</strong> · Modificadores activos: <strong>${Number(rulesR.data.active_modifiers_count || 0)}</strong> · Anomalías: <strong>${anomCnt}</strong></div>` +
        `<div style="margin-top:0.3rem; color:#94a3b8;">Reglas propuestas: ${rulesList.length} (activas: ${rulesList.filter((r) => r.status === "active").length}, rechazadas: ${rulesList.filter((r) => r.status === "rejected").length})</div>`;
    }

    if (socR.ok && socEl) {
      const ov = socR.data;
      const rows = (ov.societies || []).map((s) => {
        const visitBtn = s.scenario_id
          ? ` <button class="btn btn-secondary btn-sm" style="padding:0.1rem 0.45rem; font-size:0.68rem;" onclick="v2LoadWorldById('${_v2Esc(s.scenario_id)}')">🧭 Visitar</button>`
          : "";
        return `<li><strong>${_v2Esc(s.name)}</strong> [<code>${_v2Esc(s.era_id)}</code>] · Pob: ${Number(s.population || 0)} · Apertura: ${Number(s.openness || 0)} · Espec: ${_v2Esc((s.specializations || []).join(", ") || "en desarrollo")}${visitBtn}</li>`;
      }).join("");
      socEl.innerHTML =
        `<div>Desfase asíncrono de épocas: <strong style="color:${ov.has_asynchronous_era_lag ? "#fbbf24" : "#94a3b8"};">${ov.has_asynchronous_era_lag ? "SÍ (divergencia activa)" : "Alineadas"}</strong></div>` +
        `<ul style="margin:0.4rem 0 0 1.1rem; font-size:0.75rem;">${rows}</ul>`;
    }

    if (histR.ok && causalEl) {
      causalEl.innerHTML = _v2RenderCausalHistory(histR.data);
    }

    if (msR.ok) {
      const rd = msR.data.era_transition_readiness;
      if (readinessEl && rd) {
        const condPills = Object.entries(rd.conditions || {}).map(([k, c]) =>
          `<span style="margin-right:0.45rem; color:${c.met ? "#34d399" : "#94a3b8"};">${c.met ? "✔" : "✖"} ${_v2Esc(k)}</span>`
        ).join("");
        readinessEl.innerHTML =
          `<div>Preparación hacia <code>${_v2Esc(rd.target_era_id)}</code> (distancia ${Number(rd.era_distance || 0)}): ` +
          `<strong style="color:${rd.eligible ? "#34d399" : "#fbbf24"};">${rd.eligible ? "ELEGIBLE" : "NO ELEGIBLE"}</strong> ` +
          `(${Number(rd.conditions_met_count || 0)}/${Number(rd.conditions_total || 6)} · ${Math.round(Number(rd.overall_readiness || 0) * 100)}%)</div>` +
          `<div style="margin-top:0.2rem; font-size:0.7rem;">${condPills}</div>`;
      }
      const msOut = document.getElementById("v2-multiscale-output");
      if (msOut && !msOut.dataset.userRan) {
        msOut.textContent =
          `Años comprimidos acumulados: ${msR.data.total_compressed_years} | Nacimientos: ${msR.data.total_births} | Fallecimientos: ${msR.data.total_deaths}` +
          (rd ? ` | Preparación hacia ${rd.target_era_id}: ${rd.conditions_met_count}/${rd.conditions_total} (${rd.eligible ? "ELEGIBLE" : "no elegible"}, sin fecha obligatoria)` : "");
      }
    }
  } catch (err) {
    statusEl.textContent = `Error al consultar /api/v2/*: ${err.message}`;
  }
}

async function _v2SyncGlobalUI() {
  if (typeof loadWorldData === "function") {
    await loadWorldData(true);
  }
  await refreshV2Dashboard();
  if (typeof hsInitStudio === "function") {
    await hsInitStudio();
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
  await _v2SyncGlobalUI();
}

async function v2ResetScenario() {
  const sel = document.getElementById("v2-target-era-select");
  const out = document.getElementById("v2-multiscale-output");
  if (!sel) return;
  const target = sel.value;
  const r = await _v2FetchJson("/api/v2/world/reset", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ era_id: target }),
  });
  if (out) {
    out.dataset.userRan = "1";
    out.textContent = r.ok
      ? `Escenario nativo cargado: ${r.data.scenario_id} (${r.data.era_id}) · Sala inicial: ${r.data.default_location_id}`
      : `Error cargando escenario (${r.status}): ${(r.data && r.data.error) || JSON.stringify(r.data)}`;
  }
  const wSel = document.getElementById("v2-world-select");
  if (wSel) delete wSel.dataset.userPicked;
  await _v2SyncGlobalUI();
}

async function v2LoadWorldById(scenarioId) {
  const out = document.getElementById("v2-multiscale-output");
  if (!scenarioId) return;
  const yrEl = document.getElementById("v2-custom-year");
  const dmEl = document.getElementById("v2-custom-demo");
  const modeEl = document.getElementById("v2-custom-mode");
  const seedEl = document.getElementById("v2-custom-seed");
  const body = { scenario_id: scenarioId };
  if (yrEl && yrEl.value !== "") body.start_year = parseInt(yrEl.value, 10);
  if (dmEl && dmEl.value) body.demography_mode = dmEl.value;
  if (modeEl && modeEl.value) body.mode = modeEl.value;
  if (seedEl && seedEl.value !== "") body.seed = parseInt(seedEl.value, 10);
  const r = await _v2FetchJson("/api/v2/world/reset", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (out) {
    out.dataset.userRan = "1";
    const st = (r.data && r.data.era_status) || {};
    out.textContent = r.ok
      ? `Mundo cargado: ${st.scenario_name || scenarioId} (${st.biomes_count || 0} biomas · ${st.locations_count || 0} salas · ${st.plots_count || 0} solares · ${st.npcs_count || 0} NPCs)`
      : `Error cargando mundo (${r.status}): ${(r.data && r.data.error) || JSON.stringify(r.data)}`;
  }
  const wSel = document.getElementById("v2-world-select");
  if (wSel) {
    delete wSel.dataset.userPicked;
    wSel.value = scenarioId;
  }
  await _v2SyncGlobalUI();
}

async function v2LoadSelectedWorld() {
  const wSel = document.getElementById("v2-world-select");
  if (!wSel || !wSel.value) return;
  await v2LoadWorldById(wSel.value);
}

async function v2AdvanceMultiscale() {
  const stepsEl = document.getElementById("v2-ms-steps");
  const scaleEl = document.getElementById("v2-ms-scale");
  const stopEl = document.getElementById("v2-ms-stop-crit");
  const out = document.getElementById("v2-multiscale-output");
  const scale = (scaleEl && scaleEl.value) || "decade";
  const maxByScale = { tick: 500, day: 365, week: 520, month: 240, year: 250, decade: 50, century: 10 };
  const rawSteps = parseInt((stepsEl && stepsEl.value) || "1", 10);
  const maxAllowed = maxByScale[scale] || 50;
  if (!Number.isFinite(rawSteps) || rawSteps < 1 || rawSteps > maxAllowed) {
    if (out) {
      out.dataset.userRan = "1";
      out.textContent = `Valor de pasos inválido para '${scale}' (rango permitido: 1..${maxAllowed}).`;
    }
    return;
  }
  const r = await _v2FetchJson("/api/v2/multiscale/advance", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      steps: rawSteps,
      scale,
      stop_on_critical_event: Boolean(stopEl && stopEl.checked),
    }),
  });
  if (out) {
    out.dataset.userRan = "1";
    out.textContent = r.ok && r.data.interval
      ? `${r.data.interval.summary} (${r.data.interval.elapsed_wall_ms} ms)` +
        (r.data.interval.interrupted ? ` | INTERRUMPIDO: ${(r.data.interval.interrupt_reasons || []).join(", ")}` : "")
      : `Error (${r.status}): ${(r.data && r.data.error) || JSON.stringify(r.data)}`;
  }
  await _v2SyncGlobalUI();
}

async function v2LoadChronicle() {
  const lvlEl = document.getElementById("v2-chronicle-level");
  const subjEl = document.getElementById("v2-chronicle-subject");
  const fmtEl = document.getElementById("v2-chronicle-format");
  const out = document.getElementById("v2-chronicle-output");
  const level = (lvlEl && lvlEl.value) || "global";
  const subject = encodeURIComponent((subjEl && subjEl.value.trim()) || "");
  const fmt = encodeURIComponent((fmtEl && fmtEl.value) || "structured");
  const r = await _v2FetchJson(`/api/v2/chronicle?level=${encodeURIComponent(level)}&subject=${subject}&format=${fmt}`);
  if (out) {
    out.textContent = r.ok
      ? `[${r.data.level} · ${r.data.format || "structured"} · ${r.data.subject} · ${r.data.events_count} eventos · grounded=${r.data.grounded_only_in_recorded_facts}]\n\n${r.data.narrative}`
      : `Error: ${JSON.stringify(r.data)}`;
  }
}

async function v2LoadPfcMetrics() {
  const out = document.getElementById("v2-chronicle-output");
  const r = await _v2FetchJson("/api/v2/pfc_metrics");
  if (out) {
    out.textContent = r.ok
      ? JSON.stringify(r.data, null, 2)
      : `Error cargando métricas PFC: ${JSON.stringify(r.data)}`;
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

async function v2CompareSeeds() {
  const sel = document.getElementById("v2-target-era-select");
  const out = document.getElementById("v2-chronicle-output");
  const eraId = (sel && sel.value) || "antiquity_100ce";
  if (out) out.textContent = `Comparando 2 civilizaciones gemelas (${eraId}, 50 años, seed=101 vs seed=202)...`;
  const r = await _v2FetchJson(`/api/v2/compare_seeds?era_id=${encodeURIComponent(eraId)}&seed_a=101&seed_b=202&decades=5`);
  if (out) {
    if (r.ok && r.data.diff) {
      const a = r.data.world_a;
      const b = r.data.world_b;
      out.textContent =
        `${r.data.diff.summary}\n\n` +
        `[SEMILLA A = ${a.seed}] Pob: ${a.population_start}->${a.population_end} | Mat: ${a.materials_count} | Tech: ${a.technologies_count} (v2+: ${a.iterations_v2_count}, obs: ${a.obsoleted_count})\n` +
        `  Únicas A: ${(r.data.diff.unique_technologies_a_sample || []).join(" | ")}\n\n` +
        `[SEMILLA B = ${b.seed}] Pob: ${b.population_start}->${b.population_end} | Mat: ${b.materials_count} | Tech: ${b.technologies_count} (v2+: ${b.iterations_v2_count}, obs: ${b.obsoleted_count})\n` +
        `  Únicas B: ${(r.data.diff.unique_technologies_b_sample || []).join(" | ")}`;
    } else {
      out.textContent = `Error: ${JSON.stringify(r.data)}`;
    }
  }
}

async function v2TradeSociety() {
  const out = document.getElementById("v2-multiscale-output");
  const r = await _v2FetchJson("/api/v2/societies/trade", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ society_id: "soc_forja_alta", action: "import_specialty" }),
  });
  if (out) {
    out.dataset.userRan = "1";
    out.textContent = r.ok
      ? `Comercio inter-civilizatorio: ${r.data.society_name} entregó '${r.data.commodity_name}' (stock=${r.data.stock_after}, precio=${r.data.unit_price}).`
      : `Error comercio (${r.status}): ${(r.data && r.data.error) || JSON.stringify(r.data)}`;
  }
  await _v2SyncGlobalUI();
}

let _v2EventSource = null;
let _v2LastSseSig = null;

function v2ToggleLiveStream() {
  const btn = document.getElementById("v2-sse-btn");
  const st = document.getElementById("v2-sse-status");
  if (_v2EventSource) {
    _v2EventSource.close();
    _v2EventSource = null;
    _v2LastSseSig = null;
    if (btn) btn.textContent = "📡 Stream SSE";
    if (st) st.textContent = "Stream SSE: detenido";
    return;
  }
  if (typeof EventSource === "undefined") {
    if (st) st.textContent = "Stream SSE no soportado en este navegador.";
    return;
  }
  _v2EventSource = new EventSource("/api/v2/stream?interval_ms=2000");
  if (btn) btn.textContent = "⏹ Parar SSE";
  if (st) st.textContent = "Stream SSE: conectando...";
  _v2EventSource.addEventListener("v2_state", (ev) => {
    try {
      const d = JSON.parse(ev.data);
      if (st) {
        st.textContent =
          `Stream SSE activo · ${d.formatted_year} (${d.era_id}) · Pob=${d.population} · Mat=${d.emergent_materials_count} · Tech=${d.technologies_count}` +
          (d.latest_tech ? ` · Última: ${d.latest_tech.name} v${d.latest_tech.version}` : "");
      }
      const hTick = document.getElementById("header-tick");
      if (hTick && d.tick != null) hTick.textContent = d.tick;
      const hNpc = document.getElementById("header-npcs");
      if (hNpc && d.population != null) hNpc.textContent = d.population;
      const sig = `${d.era_id}:${d.calendar_year}:${d.technologies_count}:${d.emergent_materials_count}`;
      if (_v2LastSseSig !== null && sig !== _v2LastSseSig) {
        refreshV2Dashboard();
      }
      _v2LastSseSig = sig;
    } catch (_) {
      if (st) st.textContent = "Stream SSE activo (evento recibido)";
    }
  });
  _v2EventSource.onerror = () => {
    if (st) st.textContent = "Stream SSE: reconectando...";
  };
}
