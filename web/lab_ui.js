// NPC Cognitive Lab (Aethelgard v40) — Laboratorio Científico (Fases 2-8, RRF, Benchmarks, Política, Familia, Salud/Justicia y Router Dual LLM)
// =========================================================================
// VISTAS FASE 2: AUTONOMÍA GOAP/COGLOD, RRF 5-CANALES, BENCHMARKS & SQLITE
// =========================================================================

function escapeHtmlUI(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function showPhase2Toast(msg, isError = false) {
  let el = document.getElementById('phase2-toast-banner');
  if (!el) {
    el = document.createElement('div');
    el.id = 'phase2-toast-banner';
    el.style.cssText = 'position:fixed; bottom:18px; right:18px; z-index:9999; max-width:460px; padding:0.75rem 1rem; border-radius:8px; font-family:var(--font-mono); font-size:0.78rem; box-shadow:0 10px 30px rgba(0,0,0,0.45); transition:opacity 0.25s ease;';
    document.body.appendChild(el);
  }
  el.style.background = isError ? 'rgba(127, 29, 29, 0.96)' : 'rgba(15, 23, 42, 0.96)';
  el.style.border = isError ? '1px solid #f87171' : '1px solid #34d399';
  el.style.color = isError ? '#fecaca' : '#d1fae5';
  el.textContent = msg;
  el.style.opacity = '1';
  clearTimeout(el._hideTimer);
  el._hideTimer = setTimeout(() => { el.style.opacity = '0'; }, 4800);
}

function appendPersistLog(msg) {
  const box = document.getElementById('lab-persistence-log');
  const ts = new Date().toLocaleTimeString();
  if (box) {
    if (box.textContent.includes('Esperando operación')) box.textContent = '';
    box.textContent = `[${ts}] ${msg}\n` + box.textContent;
  }
}

async function persistSaveSQLite() {
  if (!isOnlineServer) {
    showPhase2Toast('La persistencia SQLite requiere ejecutar: python server.py', true);
    return;
  }
  try {
    const res = await fetch('/api/persistence/save', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({})
    });
    const data = await res.json();
    if (data.success) {
      const line = `✔ SQLite guardado (Tick ${data.tick}): ${data.agents_saved} agentes | ${data.memories_saved} memorias | ${data.facts_saved} hechos | ${data.skills_saved} skills.`;
      appendPersistLog(line);
      showPhase2Toast(line);
    } else {
      const err = `✖ Error al guardar: ${data.error || data.reason}`;
      appendPersistLog(err);
      showPhase2Toast(err, true);
    }
  } catch (e) {
    appendPersistLog(`✖ Fallo de red guardando SQLite: ${e}`);
    showPhase2Toast(`✖ Fallo de red guardando SQLite`, true);
  }
}

async function persistLoadSQLite() {
  if (!isOnlineServer) {
    showPhase2Toast('La carga desde SQLite requiere ejecutar: python server.py', true);
    return;
  }
  try {
    const res = await fetch('/api/persistence/load', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({})
    });
    const data = await res.json();
    if (data.success) {
      const line = `✔ SQLite restaurado (Tick ${data.tick} - ${data.time_str}): ${data.agents_loaded} agentes | ${data.memories_loaded} memorias | ${data.facts_loaded} hechos.`;
      appendPersistLog(line);
      await loadWorldData(true);
      await refreshAutonomyPanel();
      showPhase2Toast(line);
    } else {
      const err = `⚠ ${data.reason || data.error || 'No hay sesión guardada aún.'}`;
      appendPersistLog(err);
      showPhase2Toast(err, true);
    }
  } catch (e) {
    appendPersistLog(`✖ Fallo de red cargando SQLite: ${e}`);
    showPhase2Toast(`✖ Fallo de red cargando SQLite`, true);
  }
}

async function persistExportJSON() {
  if (!isOnlineServer) {
    showPhase2Toast('La exportación JSON requiere ejecutar: python server.py', true);
    return;
  }
  try {
    const res = await fetch('/api/persistence/export', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({})
    });
    const data = await res.json();
    if (data.success) {
      const line = `📤 Volcado JSON exportado (Tick ${data.tick}, ${data.instantiated_agents} agentes): ${data.export_path}`;
      appendPersistLog(line);
      showPhase2Toast(line);
    } else {
      const err = `✖ Error exportando JSON: ${data.error}`;
      appendPersistLog(err);
      showPhase2Toast(err, true);
    }
  } catch (e) {
    appendPersistLog(`✖ Fallo de red exportando JSON: ${e}`);
    showPhase2Toast(`✖ Fallo de red exportando JSON`, true);
  }
}

function _labCurrencySymbol() {
  return (typeof WORLD_DATA !== 'undefined' && WORLD_DATA.currency && WORLD_DATA.currency.symbol)
    ? String(WORLD_DATA.currency.symbol)
    : 'MP';
}

function _labFirstNpc(idx = 0) {
  const list = (typeof WORLD_DATA !== 'undefined' && Array.isArray(WORLD_DATA.npcs)) ? WORLD_DATA.npcs : [];
  if (!list.length) return '';
  return (list[idx] || list[0]).name || '';
}

function _labResolveNpc(preferred, fallbackIdx = 0) {
  const list = (typeof WORLD_DATA !== 'undefined' && Array.isArray(WORLD_DATA.npcs)) ? WORLD_DATA.npcs : [];
  if (preferred && list.some(n => n.name === preferred)) return preferred;
  return _labFirstNpc(fallbackIdx) || preferred || '';
}

function populateLabNPCSelector(force = false) {
  if (typeof WORLD_DATA === 'undefined' || !WORLD_DATA.npcs || WORLD_DATA.npcs.length === 0) return;
  const targetIds = [
    'lab-rrf-npc-select',
    'lab-rep-npc-select',
    'lab-p4-npc-select',
    'lab-p6-proposer-select',
    'lab-p7-npc-select',
  ];
  const optsHtml = WORLD_DATA.npcs
    .map(n => `<option value="${escapeHtmlUI(n.name)}">${escapeHtmlUI(n.name)} — ${escapeHtmlUI(n.role)}</option>`)
    .join('');
  targetIds.forEach((id) => {
    const sel = document.getElementById(id);
    if (!sel) return;
    if (!force && sel.options.length === WORLD_DATA.npcs.length && WORLD_DATA.npcs.some(n => n.name === sel.value)) return;
    const prev = sel.value;
    sel.innerHTML = optsHtml;
    sel.value = WORLD_DATA.npcs.some(n => n.name === prev) ? prev : WORLD_DATA.npcs[0].name;
  });
}

async function refreshAutonomyPanel() {
  if (!isOnlineServer) return;
  try {
    const res = await fetch('/api/autonomy/status');
    if (!res.ok) return;
    const data = await res.json();
    const tiers = data.cog_lod_tiers || {};
    document.getElementById('lab-tier1-count').textContent = tiers.tier_1_active_focus ?? 0;
    document.getElementById('lab-tier2-count').textContent = tiers.tier_2_adjacent_biomes ?? 0;
    document.getElementById('lab-tier3-count').textContent = tiers.tier_3_statistical_background ?? 0;
    document.getElementById('lab-instantiated-count').textContent = data.instantiated_agents ?? 0;
    document.getElementById('lab-focus-loc').textContent = data.player_focus_location || 'plaza_valle';

    const goalsWrap = document.getElementById('lab-goap-goals-bars');
    const goals = data.goal_distribution || {};
    const entries = Object.entries(goals).sort((a, b) => b[1] - a[1]);
    const totalGoals = entries.reduce((acc, [, v]) => acc + v, 0) || 1;
    const goalColors = {
      WORK_CRAFT: '#f59e0b',
      REST_AT_HOME: '#818cf8',
      SOCIALIZE_LEISURE: '#10b981',
      SEEK_SHELTER: '#ef4444',
      INVESTIGATE_ATTRACTOR: '#38bdf8',
      EXECUTE_HTN_STEP: '#ec4899',
      PURSUE_HOBBY: '#14b8a6',
      PURSUE_ASPIRATION: '#eab308',
      STUDY_SELF_DIRECTED: '#a855f7'
    };
    if (entries.length === 0) {
      goalsWrap.innerHTML = '<div style="color:var(--text-muted); font-size:0.78rem;">Avanza ticks para observar la distribución de metas GOAP.</div>';
    } else {
      goalsWrap.innerHTML = entries.map(([g, cnt]) => {
        const pct = Math.round((cnt / totalGoals) * 100);
        const col = goalColors[g] || '#94a3b8';
        return `
          <div style="display:flex; align-items:center; gap:0.65rem; font-family:var(--font-mono); font-size:0.74rem;">
            <span style="width:175px; color:#e2e8f0;">${escapeHtmlUI(g)}</span>
            <div style="flex:1; height:10px; background:var(--bg-surface); border-radius:4px; overflow:hidden; border:1px solid var(--border-color);">
              <div style="width:${pct}%; height:100%; background:${col};"></div>
            </div>
            <span style="width:72px; text-align:right; color:${col}; font-weight:600;">${Number(cnt || 0)} (${pct}%)</span>
          </div>`;
      }).join('');
    }

    const tbl = document.getElementById('lab-goap-decisions-table');
    const sample = data.sample_decisions || [];
    if (sample.length === 0) {
      tbl.innerHTML = '<div style="color:var(--text-muted);">Sin decisiones registradas todavía.</div>';
    } else {
      tbl.innerHTML = sample.map(d => `
        <div style="display:flex; justify-content:space-between; align-items:center; gap:0.5rem; padding:0.35rem 0.55rem; background:var(--bg-surface); border-radius:4px; border-left:3px solid ${goalColors[d.selected_goal] || '#38bdf8'};">
          <div style="display:flex; gap:0.5rem; align-items:center; flex-wrap:wrap;">
            <a href="javascript:void(0)" data-npc="${escapeHtmlUI(d.npc)}" onclick="openNPCBrainModal(this.getAttribute('data-npc'))" style="color:#38bdf8; font-weight:700; text-decoration:none;">${escapeHtmlUI(d.npc)}</a>
            <span style="color:${goalColors[d.selected_goal] || '#fff'};">[${escapeHtmlUI(d.selected_goal)}]</span>
            <span style="color:#94a3b8;">➔ ${escapeHtmlUI(d.target_location_id)}</span>
            <span style="color:var(--text-muted);">(${escapeHtmlUI(d.rationale || '')})</span>
          </div>
          <span style="color:var(--accent-gold); font-weight:600;">U=${Number(d.utility_score || 0).toFixed(2)}</span>
        </div>`).join('');
    }
  } catch (e) {
    console.warn('Error cargando telemetría de autonomía:', e);
  }
}

async function stepAndRefreshAutonomy(steps = 4) {
  if (!isOnlineServer) return;
  try {
    await fetch('/api/simulation/step', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ steps })
    });
    await loadWorldData(true);
    await refreshAutonomyPanel();
  } catch (e) {
    console.warn('Error avanzando simulación desde Lab:', e);
  }
}

function renderRRFResultCards(container, data) {
  if (!data || !data.results || data.results.length === 0) {
    container.innerHTML = '<div style="color:var(--text-muted); font-size:0.8rem;">Sin memorias coincidentes en el córtex.</div>';
    return;
  }
  container.innerHTML = data.results.map((r, idx) => {
    const ch = r.channels || {};
    const bar = (lbl, val, maxV, col) => {
      const pct = Math.min(100, Math.round((Math.max(0, val || 0) / maxV) * 100));
      return `
        <div style="display:flex; flex-direction:column; gap:2px;">
          <div style="display:flex; justify-content:space-between; font-size:0.66rem; color:var(--text-muted);">
            <span>${lbl}</span><strong style="color:${col};">${Number(val || 0).toFixed(3)}</strong>
          </div>
          <div style="height:5px; background:#0f172a; border-radius:3px; overflow:hidden;">
            <div style="width:${pct}%; height:100%; background:${col};"></div>
          </div>
        </div>`;
    };
    return `
      <div style="background:var(--bg-surface); border:1px solid var(--border-color); border-left:3px solid #38bdf8; border-radius:var(--radius-sm); padding:0.7rem; display:flex; flex-direction:column; gap:0.45rem;">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:0.5rem; font-family:var(--font-mono); font-size:0.74rem;">
          <div>
            <span style="color:var(--accent-gold); font-weight:700;">#${idx + 1}</span>
            <span class="loc-tag" style="margin-left:0.35rem; background:rgba(168,85,247,0.18); color:#c084fc;">${escapeHtmlUI(r.modality)}</span>
            <span style="color:var(--text-muted); margin-left:0.4rem;">Tick ${Number(r.tick || 0)}</span>
          </div>
          <strong style="color:#34d399;">RRF = ${Number(r.rrf_score).toFixed(4)}</strong>
        </div>
        <div style="font-size:0.82rem; color:#f1f5f9; line-height:1.4;">${escapeHtmlUI(r.content)}</div>
        <div style="display:grid; grid-template-columns: repeat(5, 1fr); gap:0.5rem; margin-top:0.2rem; font-family:var(--font-mono);">
          ${bar('Vector', ch.vector_cosine, 1.0, '#38bdf8')}
          ${bar('BM25', ch.bm25, 4.0, '#f59e0b')}
          ${bar('Grafo', ch.entity_graph, 1.0, '#c084fc')}
          ${bar('Recencia', ch.recency, 1.0, '#10b981')}
          ${bar('PAD/Sal.', ch.salience_pad, 1.0, '#ec4899')}
        </div>
      </div>`;
  }).join('');
}

async function runLabRRFSearch() {
  const npc = document.getElementById('lab-rrf-npc-select').value || 'Valia';
  const query = document.getElementById('lab-rrf-query-input').value.trim();
  const mod = document.getElementById('lab-rrf-modal-select').value;
  const out = document.getElementById('lab-rrf-results');
  if (!query) {
    out.innerHTML = '<div style="color:var(--accent-gold); font-size:0.8rem;">Escribe una consulta para buscar en el córtex.</div>';
    return;
  }
  out.innerHTML = '<div style="color:var(--text-muted); font-size:0.8rem;">Ejecutando fusión RRF 5-canales...</div>';
  try {
    const res = await fetch('/api/memory/search', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ npc_name: npc, query, top_k: 5, modal_filter: mod ? [mod] : null })
    });
    const data = await res.json();
    const badge = document.getElementById('lab-rrf-backend-badge');
    if (badge) badge.textContent = `Backend: ${data.embedding_backend || 'híbrido'}`;
    renderRRFResultCards(out, data);
  } catch (e) {
    out.innerHTML = `<div style="color:#f87171; font-size:0.8rem;">Error consultando /api/memory/search: ${escapeHtmlUI(e)}</div>`;
  }
}

async function runModalRRFSearch() {
  if (!currentModalNPC) return;
  const query = document.getElementById('bm-rrf-query').value.trim();
  const out = document.getElementById('bm-rrf-results');
  if (!query) return;
  out.innerHTML = '<div style="color:var(--text-muted); font-size:0.8rem;">Consultando los 5 canales RRF...</div>';
  try {
    const res = await fetch('/api/memory/search', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ npc_name: currentModalNPC, query, top_k: 5 })
    });
    const data = await res.json();
    const badge = document.getElementById('bm-rrf-backend');
    if (badge) badge.textContent = `Backend: ${data.embedding_backend || 'híbrido'}`;
    renderRRFResultCards(out, data);
  } catch (e) {
    out.innerHTML = `<div style="color:#f87171; font-size:0.8rem;">Error: ${escapeHtmlUI(e)}</div>`;
  }
}

async function runScientificBenchmarksUI() {
  const btn = document.getElementById('btn-run-sci-bench');
  const grid = document.getElementById('lab-bench-cards-grid');
  const badge = document.getElementById('lab-bench-summary-badge');
  if (btn) btn.disabled = true;
  grid.innerHTML = '<div style="color:var(--text-muted); font-size:0.82rem;">Ejecutando los 20 benchmarks científicos completos (Fases 1–8: Memoria, Autonomía, Política, Familia, Salud/Justicia y Comparativa Full-History)...</div>';

  try {
    const res = await fetch('/api/benchmarks/run');
    const rep = await res.json();
    if (badge) {
      badge.textContent = `${rep.benchmarks_passed}/${rep.benchmarks_total} PASS`;
      badge.style.background = rep.all_passed ? 'rgba(16,185,129,0.2)' : 'rgba(245,158,11,0.2)';
      badge.style.color = rep.all_passed ? '#34d399' : '#fbbf24';
    }

    const r = rep.results || {};
    const cards = [
      {
        title: '⏱️ Bi-Temporal Point-in-Time (as_of)',
        status: r.bitemporal_recall?.status,
        lines: [
          `Exactitud: ${((r.bitemporal_recall?.accuracy || 0) * 100).toFixed(0)}% (${r.bitemporal_recall?.checks_passed}/${r.bitemporal_recall?.checks_total})`,
          `Versiones audit trail (Trigo): ${r.bitemporal_recall?.audit_trail_versions_trigo}`
        ]
      },
      {
        title: '🔍 Hybrid RRF 5-Canales vs. Léxico',
        status: r.hybrid_retrieval_rrf?.status,
        lines: [
          `MRR Híbrido: ${r.hybrid_retrieval_rrf?.hybrid_rrf_mrr} vs Léxico: ${r.hybrid_retrieval_rrf?.lexical_baseline_mrr} (+${r.hybrid_retrieval_rrf?.mrr_gain})`,
          `Recall@3: ${((r.hybrid_retrieval_rrf?.hybrid_rrf_recall_at_3 || 0) * 100).toFixed(1)}% vs ${((r.hybrid_retrieval_rrf?.lexical_baseline_recall_at_3 || 0) * 100).toFixed(1)}%`
        ]
      },
      {
        title: '🧠 ToM Contradicciones + Sally-Anne',
        status: r.tom_contradiction_and_false_belief?.status,
        lines: [
          `F1 = ${r.tom_contradiction_and_false_belief?.f1_score} (P=${r.tom_contradiction_and_false_belief?.precision}, R=${r.tom_contradiction_and_false_belief?.recall})`,
          `Falsa Creencia 2º orden (Sally-Anne): ${r.tom_contradiction_and_false_belief?.sally_anne_false_belief_passed ? '✔ PASS' : '✖ FAIL'}`
        ]
      },
      {
        title: '⚡ FastDecisionGate (Enrutamiento)',
        status: r.decision_gate_efficiency?.status,
        lines: [
          `Precisión: ${((r.decision_gate_efficiency?.routing_accuracy || 0) * 100).toFixed(0)}% | 0-Token: ${((r.decision_gate_efficiency?.zero_token_resolution_rate || 0) * 100).toFixed(1)}%`,
          `Latencia p50: ${r.decision_gate_efficiency?.latency_p50_ms} ms | p95: ${r.decision_gate_efficiency?.latency_p95_ms} ms`
        ]
      },
      {
        title: '🌙 Deriva bajo Estrés y Sueño',
        status: r.personality_drift_and_sleep?.status,
        lines: [
          `Deriva pico: ${r.personality_drift_and_sleep?.peak_stress_drift} ➔ Post-sueño: ${r.personality_drift_and_sleep?.post_sleep_drift}`,
          `Identidad <persona> preservada: ${r.personality_drift_and_sleep?.core_persona_preserved ? '✔ Sí' : '✖ No'}`
        ]
      },
      {
        title: '🧭 Escalabilidad CogLOD (205 NPCs)',
        status: r.cog_lod_205_scalability?.status,
        lines: [
          `${r.cog_lod_205_scalability?.ms_per_tick} ms/tick (${r.cog_lod_205_scalability?.ticks_per_sec} ticks/s)`,
          `Tiers: T1=${r.cog_lod_205_scalability?.cog_lod_tiers?.tier_1_active_focus} | T2=${r.cog_lod_205_scalability?.cog_lod_tiers?.tier_2_adjacent_biomes} | T3=${r.cog_lod_205_scalability?.cog_lod_tiers?.tier_3_statistical_background}`
        ]
      },
      {
        title: '🤝 Gratitud 2 Semanas + Sueño + SQLite',
        status: r.living_world_gratitude_2weeks?.status,
        lines: [
          `Ruido podado: ${r.living_world_gratitude_2weeks?.noise_memories_pruned} | Recuerdo Top-3: ${r.living_world_gratitude_2weeks?.gratitude_recalled_top3_after_sqlite ? '✔ Sí' : '✖ No'}`,
          `Política: ${r.living_world_gratitude_2weeks?.policy_tier} | Descuento -20%: ${r.living_world_gratitude_2weeks?.discount_applied ? '✔ Aplicado' : '✖ No'}`
        ]
      },
      {
        title: '🎭 Estafa ➔ Bloqueo + Rumor Gremial',
        status: r.living_world_fraud_guild_rumor?.status,
        lines: [
          `Víctima bloquea (0-tok): ${r.living_world_fraud_guild_rumor?.victim_trade_blocked_0tokens ? '✔ Sí' : '✖ No'} | Rumor gremial: ${r.living_world_fraud_guild_rumor?.guild_rumor_propagated ? '✔ Sí' : '✖ No'}`,
          `Colega (${r.living_world_fraud_guild_rumor?.peer_merchant_tier}): Trust=${r.living_world_fraud_guild_rumor?.peer_merchant_trust} | Recargo +30%: ${r.living_world_fraud_guild_rumor?.peer_surcharge_applied ? '✔ Sí' : '✖ No'}`
        ]
      },
      {
        title: '📖 Tratado Técnico ➔ Oferta Mercado',
        status: r.living_world_treatise_market_offer?.status,
        lines: [
          `Producto: ${r.living_world_treatise_market_offer?.new_commodity_id} | Gate 0-tok: ${r.living_world_treatise_market_offer?.advertised_via_0token_gate ? '✔ Sí' : '✖ No'}`,
          `Compra y abono: ${r.living_world_treatise_market_offer?.purchase_executed_and_credited ? '✔ Sí' : '✖ No'} | SQLite: ${r.living_world_treatise_market_offer?.persisted_in_sqlite ? '✔ Sí' : '✖ No'}`
        ]
      },
      {
        title: '🎨 D2A Hobby/Aspiración, Fobias & Diario A-MEM',
        status: r.phase4_d2a_hobby_aspiration_diary?.status,
        lines: [
          `Hobby: ${r.phase4_d2a_hobby_aspiration_diary?.hobby_goal_selected ? '✔' : '✖'} | Aspiración: ${r.phase4_d2a_hobby_aspiration_diary?.aspiration_goal_selected ? '✔' : '✖'} | Fobia evitada: ${r.phase4_d2a_hobby_aspiration_diary?.phobia_penalty_applied ? '✔' : '✖'}`,
          `Diario hoy: ${r.phase4_d2a_hobby_aspiration_diary?.daily_diary_entries} entradas | Enlaces A-MEM: ${r.phase4_d2a_hobby_aspiration_diary?.amem_links_created}`
        ]
      },
      {
        title: '📚 Estudio Autodirigido & ExpeL / Reflexion',
        status: r.phase4_self_directed_study_and_expel?.status,
        lines: [
          `Estudio autónomo: ${r.phase4_self_directed_study_and_expel?.autonomous_study_book_read || 'N/A'} | Producto: ${r.phase4_self_directed_study_and_expel?.market_product_registered ? '✔' : '✖'}`,
          `Lecciones ExpeL/Reflexion: ${r.phase4_self_directed_study_and_expel?.expel_lessons_count} | Cautela temporal: ${r.phase4_self_directed_study_and_expel?.expel_boosted_shelter_utility ? '✔' : '✖'}`
        ]
      },
      {
        title: '💬 Diálogo Emergente NPC-NPC & Neural 384d',
        status: r.phase4_emergent_npc_dialogue_and_neural_embed?.status,
        lines: [
          `Turnos grounded: ${r.phase4_emergent_npc_dialogue_and_neural_embed?.dialogue_turns_count} | Cero plantillas: ${r.phase4_emergent_npc_dialogue_and_neural_embed?.zero_legacy_boilerplate ? '✔' : '✖'}`,
          `Backend: ${r.phase4_emergent_npc_dialogue_and_neural_embed?.embedding_backend} (dim=${r.phase4_emergent_npc_dialogue_and_neural_embed?.embedding_dim})`
        ]
      },
      {
        title: '🧪 LongMemEval/LoCoMo 20Q + Ablación + HTN',
        status: r.phase45_longmemeval_ablation_and_htn?.status,
        lines: [
          `LongMemEval 20Q: ${r.phase45_longmemeval_ablation_and_htn?.longmemeval_items} (${((r.phase45_longmemeval_ablation_and_htn?.longmemeval_accuracy || 0) * 100).toFixed(1)}%) | Ablación: ${r.phase45_longmemeval_ablation_and_htn?.ablation_full_composite} vs ${r.phase45_longmemeval_ablation_and_htn?.ablation_lexical_composite}`,
          `Psique única: ${r.phase45_longmemeval_ablation_and_htn?.unique_psyche_preserved ? '✔' : '✖'} | Libros afines: ${r.phase45_longmemeval_ablation_and_htn?.book_specialization_strict ? '✔' : '✖'} | HTN pasos: ${r.phase45_longmemeval_ablation_and_htn?.htn_steps_completed}`
        ]
      },
      {
        title: '⏳ Fase 5: Estabilidad O(1), Poda & Economía',
        status: r.phase5_longitudinal_stability_and_economy?.status,
        lines: [
          `Latencia: Día 1 = ${r.phase5_longitudinal_stability_and_economy?.day1_ms_per_tick} ms/t ➔ Día ${r.phase5_longitudinal_stability_and_economy?.days_simulated} = ${r.phase5_longitudinal_stability_and_economy?.last_day_ms_per_tick} ms/t | Activas: ${r.phase5_longitudinal_stability_and_economy?.valia_active_memories}`,
          `Stock vivo: ${r.phase5_longitudinal_stability_and_economy?.all_base_commodities_in_stock ? '✔' : '✖'} | Tier3 Plata: ${r.phase5_longitudinal_stability_and_economy?.tier3_julian_silver} MP | Gratitud -20%: ${r.phase5_longitudinal_stability_and_economy?.discount_applied_live_market ? '✔' : '✖'}`
        ]
      },
      {
        title: '🌾 Fase 6A: Clima➔Mercado, Comercio NPC↔NPC & Créditos',
        status: r.phase6_climate_market_bilateral_trade_and_loans?.status,
        lines: [
          `Shock climático (Granja): precio harina ${r.phase6_climate_market_bilateral_trade_and_loans?.harina_price_normal} ➔ ${r.phase6_climate_market_bilateral_trade_and_loans?.harina_price_under_storm} MP | Subsidio: ${r.phase6_climate_market_bilateral_trade_and_loans?.harina_price_after_subsidy} MP`,
          `Comercio NPC↔NPC + tasa: ${r.phase6_climate_market_bilateral_trade_and_loans?.bilateral_trade_tax_collected ? '✔' : '✖'} | Mora ToM: ${r.phase6_climate_market_bilateral_trade_and_loans?.loan_default_recorded_in_moral_ledger ? '✔' : '✖'} | Obra NPC: ${r.phase6_climate_market_bilateral_trade_and_loans?.communal_build_funded ? '✔' : '✖'}`
        ]
      },
      {
        title: '🏛️ Fase 6B: Asamblea, Leyes Bi-Temporales, Boicot & SQLite',
        status: r.phase6_emergent_assembly_laws_boycott_and_sqlite?.status,
        lines: [
          `Facciones 205 NPCs: ${r.phase6_emergent_assembly_laws_boycott_and_sqlite?.population_assigned_factions}/205 | Tasa tras voto: ${r.phase6_emergent_assembly_laws_boycott_and_sqlite?.tax_before_pct}% ➔ ${r.phase6_emergent_assembly_laws_boycott_and_sqlite?.tax_after_pct}%`,
          `Boicot bloquea estafador: ${r.phase6_emergent_assembly_laws_boycott_and_sqlite?.boycott_enforced_on_trade ? '✔' : '✖'} | Persistencia SQLite: ${r.phase6_emergent_assembly_laws_boycott_and_sqlite?.persisted_in_sqlite ? '✔' : '✖'}`
        ]
      },
      {
        title: '🌳 Fase 7A: Genealogía, Boda, Nacimiento, Mentoría & SQLite',
        status: r.phase7_kinship_marriage_birth_mentorship_and_sqlite?.status,
        lines: [
          `Linaje 3 gen (padres/tíos/abuelos/nietos): ${r.phase7_kinship_marriage_birth_mentorship_and_sqlite?.kinship_inference_complete ? '✔' : '✖'} | Anti-consanguinidad: ${r.phase7_kinship_marriage_birth_mentorship_and_sqlite?.consanguinity_blocked ? '✔' : '✖'}`,
          `Hijo nacido: ${r.phase7_kinship_marriage_birth_mentorship_and_sqlite?.born_child_name || 'N/A'} (${r.phase7_kinship_marriage_birth_mentorship_and_sqlite?.child_life_stage_after_growth || ''}) | Mentoría: ${r.phase7_kinship_marriage_birth_mentorship_and_sqlite?.mentorship_transferred_skill ? '✔' : '✖'} | SQLite: ${r.phase7_kinship_marriage_birth_mentorship_and_sqlite?.persisted_in_sqlite ? '✔' : '✖'}`
        ]
      },
      {
        title: '🤫 Fase 7B: Extramatrimonial ToM, Testigos, Divorcio & Nepotismo',
        status: r.phase7_extramarital_tom_false_belief_exposure_and_nepotism?.status,
        lines: [
          `Falsa creencia ToM previa: ${r.phase7_extramarital_tom_false_belief_exposure_and_nepotism?.false_belief_before_exposure ? '✔' : '✖'} | Testigo ➔ Divorcio bi-temporal: ${r.phase7_extramarital_tom_false_belief_exposure_and_nepotism?.bitemporal_divorce_verified ? '✔' : '✖'}`,
          `Sesgo familiar/rivalidad en voto: ${r.phase7_extramarital_tom_false_belief_exposure_and_nepotism?.political_social_bias_verified ? '✔' : '✖'} | Mortalidad/Herencia: ${r.phase7_extramarital_tom_false_belief_exposure_and_nepotism?.optional_inheritance_verified ? '✔' : '✖'}`
        ]
      },
      {
        title: '🌿 Fase 8A: Salud/Boticaria, Guardia/Justicia & SQLite',
        status: r.phase8_health_healer_and_justice_guard_loop?.status,
        lines: [
          `Brote ➔ Curación Elena: ${r.phase8_health_healer_and_justice_guard_loop?.healer_cured_patient ? '✔' : '✖'} | Guardia multa ➔ Tesorería: ${r.phase8_health_healer_and_justice_guard_loop?.guard_fined_to_treasury ? '✔' : '✖'}`,
          `Antecedente bi-temporal: ${r.phase8_health_healer_and_justice_guard_loop?.criminal_record_bitemporal ? '✔' : '✖'} | Persistencia SQLite: ${r.phase8_health_healer_and_justice_guard_loop?.persisted_in_sqlite ? '✔' : '✖'}`
        ]
      },
      {
        title: '⚖️ Fase 8B: Córtex Desacoplado v40 vs. Full-History Baseline',
        status: r.phase8_decoupled_vs_full_history_baseline?.status,
        lines: [
          `Exactitud Día 30: Desacoplado ${r.phase8_decoupled_vs_full_history_baseline?.decoupled_passed} (${((r.phase8_decoupled_vs_full_history_baseline?.decoupled_accuracy || 0)*100).toFixed(1)}%) vs Full-History 4K ${r.phase8_decoupled_vs_full_history_baseline?.baseline_4k_passed}`,
          `Tokens/turno: ${r.phase8_decoupled_vs_full_history_baseline?.decoupled_avg_tokens} vs ${r.phase8_decoupled_vs_full_history_baseline?.baseline_uncapped_tokens} (Ahorro: ${r.phase8_decoupled_vs_full_history_baseline?.token_savings_pct}%)`
        ]
      }
    ];

    grid.innerHTML = cards.map(c => {
      const ok = c.status === 'PASS';
      return `
        <div style="background:var(--bg-surface); border:1px solid ${ok ? 'rgba(16,185,129,0.4)' : 'rgba(245,158,11,0.4)'}; border-left:4px solid ${ok ? '#10b981' : '#f59e0b'}; border-radius:var(--radius-sm); padding:0.8rem; display:flex; flex-direction:column; gap:0.4rem;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:0.84rem; color:#fff;">${escapeHtmlUI(c.title)}</strong>
            <span style="font-family:var(--font-mono); font-size:0.7rem; padding:2px 6px; border-radius:4px; background:${ok ? 'rgba(16,185,129,0.2)' : 'rgba(245,158,11,0.2)'}; color:${ok ? '#34d399' : '#fbbf24'};">${escapeHtmlUI(c.status || 'N/A')}</span>
          </div>
          ${c.lines.map(l => `<div style="font-family:var(--font-mono); font-size:0.74rem; color:#cbd5e1;">${escapeHtmlUI(l)}</div>`).join('')}
        </div>`;
    }).join('');

    const rawWrap = document.getElementById('lab-bench-raw-wrap');
    const rawPre = document.getElementById('lab-bench-raw-json');
    if (rawWrap && rawPre) {
      rawWrap.style.display = 'block';
      rawPre.textContent = JSON.stringify(rep, null, 2);
    }
  } catch (e) {
    grid.innerHTML = `<div style="color:#f87171; font-size:0.82rem;">Error ejecutando benchmarks: ${escapeHtmlUI(e)}</div>`;
  } finally {
    if (btn) btn.disabled = false;
  }
}

// --- FASE 3: CONTROLES DEL LABORATORIO MUNDO VIVO (REPUTACIÓN, ESTAFA Y OFERTA ORGÁNICA) ---
function appendLabRepLog(msg) {
  const box = document.getElementById('lab-rep-log');
  if (!box) return;
  const ts = new Date().toLocaleTimeString();
  if (box.textContent.includes('Consola causal Fase 3 lista')) box.textContent = '';
  box.textContent = `[${ts}] ${msg}\n` + box.textContent;
}

async function refreshLivingWorldRepPanel() {
  if (!isOnlineServer) return;
  const npc = (document.getElementById('lab-rep-npc-select') || {}).value || 'Valia';
  try {
    const res = await fetch(`/api/reputation?npc=${encodeURIComponent(npc)}&player=Aventurero`);
    if (!res.ok) return;
    const data = await res.json();
    const pol = data.policy || {};
    const badge = document.getElementById('lab-rep-tier-badge');
    if (badge) {
      badge.textContent = `Política: ${pol.tier} (${Number(pol.price_multiplier || 0).toFixed(2)}x)`;
      badge.style.color = pol.allow_trade ? (pol.trust_score >= 0.4 ? '#34d399' : (pol.trust_score < 0 ? '#fbbf24' : '#cbd5e1')) : '#fca5a5';
    }
    const mBox = document.getElementById('lab-rep-metrics');
    if (mBox) {
      mBox.innerHTML = `
        <div><strong>${escapeHtmlUI(data.npc)}</strong> (${escapeHtmlUI(data.role)}) • Plata: <span style="color:#fbbf24;">${data.silver_coins} MP</span></div>
        <div>Confianza: <strong>${Number(pol.trust_score || 0).toFixed(2)}</strong> | Sospecha ToM: <strong>${Number(pol.suspicion_level || 0).toFixed(2)}</strong> | Comercio: <strong>${pol.allow_trade ? '✔ ACTIVO' : '⛔ BLOQUEADO'}</strong></div>
        <div style="color:var(--text-muted); margin-top:0.2rem;">Evidencia: ${escapeHtmlUI(pol.evidence_summary || '')}</div>`;
    }
    const cBox = document.getElementById('lab-rep-catalog');
    if (cBox) {
      const prods = data.artisan_market_products || [];
      if (prods.length === 0) {
        cBox.innerHTML = '<div style="color:var(--text-muted);">Sin especialidades artesanales aún en mercado. Ingiere un tratado para crear una oferta orgánica.</div>';
      } else {
        cBox.innerHTML = prods.map(p => `
          <div style="display:flex; justify-content:space-between; align-items:center; gap:0.4rem; padding:0.25rem 0; border-bottom:1px solid rgba(255,255,255,0.06);">
            <span><strong>${escapeHtmlUI(p.name)}</strong> (${Number(p.current_price || 0)} ${escapeHtmlUI(_labCurrencySymbol())} • Stock ${Number(p.total_stock || 0)})</span>
            <button class="btn btn-secondary btn-sm" style="padding:2px 7px; font-size:0.68rem;" data-prod="${escapeHtmlUI(p.id)}" onclick="triggerLabBuyProduct(this.getAttribute('data-prod'))">🛒 Comprar</button>
          </div>`).join('');
      }
    }
  } catch (e) {
    appendLabRepLog(`✖ Error consultando reputación: ${e}`);
  }
}

async function triggerLabDeed(deedType) {
  if (!isOnlineServer) { showPhase2Toast('Requiere servidor activo (python server.py)', true); return; }
  const npc = _labResolveNpc((document.getElementById('lab-rep-npc-select') || {}).value, 0);
  const desc = deedType === 'help_aid'
    ? 'Ayudó saldando deudas de suministros del taller'
    : 'Intentó pagar con comprobantes o valores falsificados';
  try {
    const res = await fetch('/api/reputation/deed', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ npc_name: npc, player_name: 'Aventurero', deed_type: deedType, description: desc, silver_amount: 25 })
    });
    const data = await res.json();
    appendLabRepLog(`${npc}: "${data.npc_reaction || ''}" -> [${data.policy?.tier} | Trust=${data.policy?.trust_score}]`);
    await refreshLivingWorldRepPanel();
  } catch (e) {
    appendLabRepLog(`✖ Error registrando acción: ${e}`);
  }
}

async function triggerLabGuildDiffuse() {
  if (!isOnlineServer) return;
  try {
    const res = await fetch('/api/social/diffuse', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({})
    });
    const data = await res.json();
    appendLabRepLog(`📣 Difusión gremial ejecutada: ${data.total_diffusions || 0} transmisiones inter-NPC.`);
    (data.events || []).slice(0, 4).forEach(ev => appendLabRepLog(`   • [${ev.knowledge_type}] ${ev.summary}`));
    await refreshLivingWorldRepPanel();
  } catch (e) {
    appendLabRepLog(`✖ Error en difusión gremial: ${e}`);
  }
}

async function triggerLabTreatiseToMarket() {
  if (!isOnlineServer) return;
  const npc = _labResolveNpc((document.getElementById('lab-rep-npc-select') || {}).value, 0);
  const eraTitle = (typeof WORLD_DATA !== 'undefined' && WORLD_DATA.era_name) ? WORLD_DATA.era_name : 'Época Activa';
  const rawText = 'Receta técnica: Preparado Nutritivo Especializado de Alto Rendimiento.\nIngredientes: suministros base locales, extractos aromáticos y destilado purificado.\nPreparación: Combinar los componentes en proporción precisa, estabilizar térmicamente y envasar para distribución comercial.';
  try {
    const res = await fetch('/api/npc/read_book', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        npc_name: npc,
        book_title: `Tratado Técnico de Oficios (${eraTitle})`,
        author: 'Archivo Técnico Regional',
        category: 'oficio',
        raw_text: rawText
      })
    });
    const data = await res.json();
    const added = data.market_products_added || [];
    appendLabRepLog(`📖 ${npc} asimiló el tratado -> ${added.length} nuevo(s) producto(s) añadidos a CityResourceMarket.`);
    await refreshLivingWorldRepPanel();
  } catch (e) {
    appendLabRepLog(`✖ Error ingiriendo tratado: ${e}`);
  }
}

async function triggerLabBuyProduct(commId) {
  if (!isOnlineServer) return;
  const npc = _labResolveNpc((document.getElementById('lab-rep-npc-select') || {}).value, 0);
  const sym = _labCurrencySymbol();
  try {
    const res = await fetch('/api/trade/buy', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ npc_name: npc, player_name: 'Aventurero', commodity_id: commId, quantity: 1 })
    });
    const data = await res.json();
    if (data.blocked_by_distrust) {
      appendLabRepLog(`⛔ COMPRA BLOQUEADA por ${npc}: "${data.npc_speech}"`);
      showPhase2Toast(`⛔ ${npc} rechazó la transacción (${data.policy?.tier})`, true);
    } else if (data.success) {
      appendLabRepLog(`🛒 COMPRA EXITOSA con ${npc}: "${data.npc_speech}"`);
      showPhase2Toast(`✔ Compra completada (${data.transaction?.total_cost} ${sym})`);
    } else {
      appendLabRepLog(`⚠ ${data.reason || data.error}`);
    }
    await refreshLivingWorldRepPanel();
  } catch (e) {
    appendLabRepLog(`✖ Error en compra: ${e}`);
  }
}

// --- FASE 4: DIARIO EPISÓDICO, PULSIONES D2A, LECCIONES EXPEL & A-MEM ---
async function refreshPhase4DiaryPanel() {
  if (!isOnlineServer) return;
  const npc = _labResolveNpc((document.getElementById('lab-p4-npc-select') || {}).value, 0);
  try {
    const res = await fetch(`/api/npc/diary?name=${encodeURIComponent(npc)}&window_ticks=96`);
    if (!res.ok) return;
    const data = await res.json();
    const badge = document.getElementById('lab-p4-meta-badge');
    if (badge) {
      badge.textContent = `${data.embedding_backend || 'neural'} | Enlaces A-MEM: ${data.amem_links_total || 0}`;
    }
    const dGrid = document.getElementById('lab-p4-drives-grid');
    if (dGrid) {
      const drives = data.d2a_drives || {};
      const labels = [
        ['energy', 'Energía', '#38bdf8'],
        ['sustenance', 'Sustento', '#10b981'],
        ['social_need', 'Social', '#818cf8'],
        ['curiosity', 'Curiosidad', '#f59e0b'],
        ['recreation_need', 'Afición', '#14b8a6'],
        ['self_actualization', 'Anhelo', '#eab308'],
        ['epistemic_hunger', 'Estudio', '#a855f7'],
        ['autonomy_drive', 'Autonomía', '#ec4899']
      ];
      dGrid.innerHTML = labels.map(([k, lbl, col]) => {
        const v = Number(drives[k] ?? 0);
        const pct = Math.min(100, Math.max(0, Math.round(v * 100)));
        return `
          <div style="background:var(--bg-surface); border:1px solid var(--border-color); border-radius:4px; padding:0.4rem 0.5rem;">
            <div style="display:flex; justify-content:space-between; margin-bottom:3px;">
              <span style="color:#94a3b8;">${lbl}</span>
              <strong style="color:${col};">${v.toFixed(2)}</strong>
            </div>
            <div style="height:5px; background:#0f172a; border-radius:3px; overflow:hidden;">
              <div style="width:${pct}%; height:100%; background:${col};"></div>
            </div>
          </div>`;
      }).join('');
    }
    const diaryBox = document.getElementById('lab-p4-diary-list');
    if (diaryBox) {
      const entries = data.daily_diary || [];
      if (entries.length === 0) {
        diaryBox.innerHTML = '<div style="color:var(--text-muted);">Sin sucesos recientes aún. Pulsa "Avanzar +4 Ticks" o interactúa con este NPC.</div>';
      } else {
        diaryBox.innerHTML = entries.slice(-10).reverse().map(e => {
          const linkTag = (e.linked_memory_ids && e.linked_memory_ids.length)
            ? `<span style="color:#c084fc; margin-left:0.35rem;">[A-MEM:${e.linked_memory_ids.length}]</span>` : '';
          return `
            <div style="padding:0.35rem 0.5rem; background:#0b1220; border-left:2px solid #38bdf8; border-radius:3px;">
              <div style="font-family:var(--font-mono); font-size:0.68rem; color:#94a3b8;">Tick ${e.tick} • ${escapeHtmlUI(e.modality)}${linkTag}</div>
              <div style="color:#e2e8f0; margin-top:2px;">${escapeHtmlUI(e.content)}</div>
            </div>`;
        }).join('');
      }
    }
    const lesBox = document.getElementById('lab-p4-lessons-list');
    if (lesBox) {
      const lessons = data.experiential_lessons || [];
      const books = data.books_read || [];
      let html = '';
      if (lessons.length > 0) {
        html += lessons.map(l => `
          <div style="padding:0.35rem 0.5rem; background:#0b1220; border-left:2px solid #fbbf24; border-radius:3px;">
            🧠 ${escapeHtmlUI(l)}
          </div>`).join('');
      } else {
        html += '<div style="color:var(--text-muted);">Sin lecciones ExpeL destiladas todavía (emergen al practicar oficio o superar contratiempos).</div>';
      }
      if (books.length > 0) {
        html += '<div style="margin-top:0.45rem; font-family:var(--font-mono); font-size:0.7rem; color:#a855f7;">TRATADOS LEÍDOS:</div>';
        html += books.map(b => `<div style="font-size:0.74rem; color:#e2e8f0;">📖 ${escapeHtmlUI(b.title)} <span style="color:#94a3b8;">(${escapeHtmlUI(b.category)})</span></div>`).join('');
      }
      lesBox.innerHTML = html;
    }
  } catch (e) {
    console.warn('Error cargando diario Fase 4:', e);
  }
}

async function stepAndRefreshPhase4(steps = 4) {
  await stepAndRefreshAutonomy(steps);
  await refreshPhase4DiaryPanel();
  if (typeof refreshPhase6PoliticsPanel === 'function') await refreshPhase6PoliticsPanel();
}

// --- FASE 6: GOBERNANZA EMERGENTE, TESORERÍA, LEYES & ECONOMÍA BILATERAL ---
async function refreshPhase6PoliticsPanel() {
  if (!isOnlineServer) return;
  try {
    const res = await fetch('/api/politics');
    if (!res.ok) return;
    const data = await res.json();
    const g = data.governance || {};

    const sym = escapeHtmlUI(_labCurrencySymbol());
    const badge = document.getElementById('lab-p6-policy-badge');
    if (badge) {
      const taxPct = Math.round((g.sales_tax_rate || 0) * 100);
      const subTag = g.flour_subsidy_active ? ' | Subsidio: ACTIVO' : '';
      badge.textContent = `Tesorería: ${Number(g.treasury_silver || 0).toFixed(1)} ${_labCurrencySymbol()} | Tasa: ${taxPct}% | Tope: ${g.price_cap_multiplier || 3.5}x${subTag}`;
    }

    const fGrid = document.getElementById('lab-p6-factions-grid');
    if (fGrid) {
      const factions = g.factions || [];
      fGrid.innerHTML = factions.map(f => `
        <div style="background:var(--bg-surface); border:1px solid var(--border-color); border-radius:4px; padding:0.45rem 0.6rem;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="color:#fff; font-weight:700;">${f.icon || '🏛️'} ${escapeHtmlUI(f.id)}</span>
            <strong style="color:#38bdf8;">${f.members_count || 0} NPCs</strong>
          </div>
          <div style="font-size:0.68rem; color:#94a3b8; margin-top:2px;">${escapeHtmlUI(f.name || '')}</div>
        </div>`).join('');
    }

    const mBox = document.getElementById('lab-p6-motions-list');
    if (mBox) {
      const motions = g.recent_motions || [];
      const boycotts = g.boycotted_entities || [];
      let html = '';
      if (boycotts.length > 0) {
        html += `<div style="padding:0.35rem 0.5rem; background:rgba(239,68,68,0.14); border-left:3px solid #ef4444; border-radius:3px; color:#fca5a5; font-size:0.74rem;">⛔ Embargos vigentes: ${boycotts.map(b => escapeHtmlUI(b.entity)).join(', ')}</div>`;
      }
      if (motions.length === 0) {
        html += '<div style="color:var(--text-muted);">Aún no se han votado leyes en esta sesión. Pulsa "Convocar Asamblea & Votar".</div>';
      } else {
        html += motions.slice(-8).reverse().map(m => {
          const ok = m.status === 'passed';
          return `
            <div style="padding:0.4rem 0.55rem; background:#0b1220; border-left:3px solid ${ok ? '#10b981' : '#f59e0b'}; border-radius:3px;">
              <div style="font-family:var(--font-mono); font-size:0.69rem; color:${ok ? '#34d399' : '#fbbf24'};">
                [${ok ? 'APROBADA' : 'RECHAZADA'} ${m.yes_count} Sí / ${m.no_count} No] • Proponente: ${escapeHtmlUI(m.proposer_name)} (T-${m.proposed_tick})
              </div>
              <div style="color:#fff; font-weight:600; margin-top:2px;">${escapeHtmlUI(m.title)}</div>
              <div style="color:#cbd5e1; font-size:0.72rem; margin-top:2px;">${escapeHtmlUI(m.enacted_summary || m.description || '')}</div>
            </div>`;
        }).join('');
      }
      mBox.innerHTML = html;
    }

    const aBox = document.getElementById('lab-p6-agency-list');
    if (aBox) {
      const lines = [];
      const disrupted = data.climate_disrupted_biomes || [];
      if (disrupted.length > 0) {
        lines.push(`<div style="color:#fbbf24;">⚠️ Rutas climáticas cortadas: ${disrupted.map(escapeHtmlUI).join(', ')}</div>`);
      } else {
        lines.push('<div style="color:#34d399;">☀️ Todas las rutas de abastecimiento regional están abiertas.</div>');
      }
      lines.push(`<div style="font-family:var(--font-mono); color:#94a3b8;">Comercios NPC↔NPC: <strong style="color:#fff;">${data.bilateral_trades_count || 0}</strong> | Contratos: <strong style="color:#fff;">${data.contracts_count || 0}</strong> | Préstamos activos: <strong style="color:#fff;">${data.active_loans_count || 0}</strong> | Obras NPC: <strong style="color:#fff;">${data.communal_builds_count || 0}</strong></div>`);
      (data.recent_bilateral_trades || []).slice(-4).reverse().forEach(t => {
        lines.push(`<div style="padding:0.25rem 0.45rem; background:#0b1220; border-left:2px solid #38bdf8; border-radius:3px;">🤝 ${escapeHtmlUI(t.buyer)} ➔ ${escapeHtmlUI(t.seller)}: ${t.quantity}x ${escapeHtmlUI(t.commodity_name)} (${t.gross_cost} ${sym} | tasa ${t.tax_paid} ${sym})</div>`);
      });
      (data.loans || []).slice(-3).reverse().forEach(l => {
        lines.push(`<div style="padding:0.25rem 0.45rem; background:#0b1220; border-left:2px solid #c084fc; border-radius:3px;">🏦 [${escapeHtmlUI(l.status)}] ${escapeHtmlUI(l.borrower)} ⟵ ${escapeHtmlUI(l.lender)}: ${l.principal} ${sym} (dev. ${l.repayment_due} ${sym})</div>`);
      });
      (data.recent_communal_builds || []).slice(-3).reverse().forEach(b => {
        lines.push(`<div style="padding:0.25rem 0.45rem; background:#0b1220; border-left:2px solid #10b981; border-radius:3px;">🏗️ ${escapeHtmlUI(b.actor)} patrocinó '${escapeHtmlUI(b.plot_name)}' (-${b.silver_spent} ${sym})</div>`);
      });
      aBox.innerHTML = lines.join('');
    }
  } catch (e) {
    console.warn('Error cargando panel política Fase 6:', e);
  }
}

async function triggerLabCivicAssembly() {
  if (!isOnlineServer) return;
  const proposer = _labResolveNpc((document.getElementById('lab-p6-proposer-select') || {}).value, 0);
  const motionType = (document.getElementById('lab-p6-motion-select') || {}).value || null;
  try {
    const res = await fetch('/api/politics/assembly', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ proposer_name: proposer, motion_type: motionType })
    });
    await res.json();
    await refreshPhase6PoliticsPanel();
  } catch (e) {
    console.warn('Error convocando asamblea:', e);
  }
}

async function triggerLabAgencyTool(toolName, npcName, params) {
  if (!isOnlineServer) return;
  const resolvedActor = _labResolveNpc(npcName, 0);
  const effParams = Object.assign({}, params || {});
  if (effParams.seller_name) {
    effParams.seller_name = _labResolveNpc(effParams.seller_name, 1);
  }
  if (typeof WORLD_DATA !== 'undefined' && WORLD_DATA.era_id && WORLD_DATA.era_id !== 'aethelgard_medieval' && effParams.commodity_id === 'harina') {
    delete effParams.commodity_id;
  }
  try {
    const res = await fetch('/api/agency/execute', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ npc_name: resolvedActor, tool_name: toolName, params: effParams })
    });
    await res.json();
    await refreshPhase6PoliticsPanel();
  } catch (e) {
    console.warn('Error ejecutando herramienta de agencia:', e);
  }
}

// --- FASE 7: GENEALOGÍA, MATRIMONIOS, NACIMIENTOS, VÍNCULOS Y SECRETOS ---
let currentDemoMode = 'lab';

async function refreshPhase7SocialPanel() {
  if (!isOnlineServer) return;
  const npc = _labResolveNpc((document.getElementById('lab-p7-npc-select') || {}).value, 0);
  try {
    const [ovRes, famRes] = await Promise.all([
      fetch('/api/social'),
      fetch(`/api/family?npc=${encodeURIComponent(npc)}`)
    ]);
    if (!ovRes.ok || !famRes.ok) return;
    const ov = await ovRes.json();
    const fam = await famRes.json();
    const kin = ov.kinship || {};
    const cfg = kin.config || {};
    currentDemoMode = cfg.mode || 'lab';

    const badge = document.getElementById('lab-p7-demo-badge');
    if (badge) {
      badge.textContent = `Población: ${ov.total_population || 205} (+${kin.dynamic_births_count || 0} nac.) | Modo: ${currentDemoMode} | Mortalidad: ${cfg.mortality_enabled ? 'ON' : 'OFF'}`;
    }

    const fBox = document.getElementById('lab-p7-family-box');
    if (fBox && fam.family_tree) {
      const t = fam.family_tree;
      const bonds = fam.social_bonds || [];
      const listOr = arr => (arr && arr.length ? arr.map(escapeHtmlUI).join(', ') : '<span style="color:#64748b;">—</span>');
      let html = `
        <div style="font-weight:700; color:#fff;">${escapeHtmlUI(t.npc)} <span style="color:#94a3b8; font-weight:400;">(${escapeHtmlUI(t.family_name)} • ${t.age}a • ${escapeHtmlUI(t.life_stage)} • ${escapeHtmlUI(t.marital_status)})</span></div>
        <div style="font-family:var(--font-mono); font-size:0.72rem; line-height:1.55; color:#cbd5e1;">
          <div>💍 Cónyuge: <strong style="color:#f472b6;">${escapeHtmlUI(t.spouse || 'Ninguno')}</strong></div>
          <div>👨‍👩‍👧 Padres: ${listOr(t.parents)} | Hijos: ${listOr(t.children)}</div>
          <div>🧑 Hermanos: ${listOr(t.siblings)}</div>
          <div>👴 Abuelos: ${listOr(t.grandparents)} | Nietos: ${listOr(t.grandchildren)}</div>
          <div>🏡 Tíos: ${listOr(t.uncles_aunts)} | Sobrinos: ${listOr(t.nephews_nieces)} | Primos: ${listOr(t.cousins)}</div>
        </div>`;
      if (bonds.length > 0) {
        html += '<div style="margin-top:0.35rem; font-family:var(--font-mono); font-size:0.69rem; color:#38bdf8;">VÍNCULOS DESTACADOS:</div>';
        html += bonds.slice(0, 6).map(b => `
          <div style="padding:0.2rem 0.45rem; background:#0b1220; border-left:2px solid ${b.affinity >= 0 ? '#10b981' : '#ef4444'}; border-radius:3px; font-size:0.72rem;">
            ${escapeHtmlUI(b.other)} <strong>[${escapeHtmlUI(b.stage)}]</strong> • af=${Number(b.affinity).toFixed(2)} • conf=${Number(b.trust).toFixed(2)} • rom=${Number(b.romantic).toFixed(2)}
          </div>`).join('');
      }
      fBox.innerHTML = html;
    }

    const wBox = document.getElementById('lab-p7-world-box');
    if (wBox) {
      const sb = ov.social_bonds || {};
      const sd = ov.secrets_drama || {};
      const lines = [];
      lines.push(`<div style="font-family:var(--font-mono); font-size:0.72rem; color:#94a3b8;">Matrimonios activos: <strong style="color:#fff;">${kin.active_marriages_count || 0}</strong> | Embarazos: <strong style="color:#fff;">${(kin.active_pregnancies || []).length}</strong> | Nacidos: <strong style="color:#34d399;">${kin.dynamic_births_count || 0}</strong> | Mentorías: <strong style="color:#38bdf8;">${(sb.active_mentorships || []).length}</strong></div>`);
      lines.push(`<div style="font-family:var(--font-mono); font-size:0.72rem; color:#94a3b8;">Secretos ocultos/rumor: <strong style="color:#fbbf24;">${sd.hidden_secrets_count || 0}</strong> | Escándalos expuestos: <strong style="color:#f87171;">${sd.exposed_secrets_count || 0}</strong></div>`);
      (kin.dynamic_births || []).slice(-4).reverse().forEach(b => {
        lines.push(`<div style="padding:0.25rem 0.45rem; background:#0b1220; border-left:2px solid #34d399; border-radius:3px;">👶 ${escapeHtmlUI(b.name)} (${escapeHtmlUI(b.family)}, ${b.age}a, ${escapeHtmlUI(b.life_stage)}) — padres: ${(b.parents || []).map(escapeHtmlUI).join(' & ')}</div>`);
      });
      (sd.recent_secrets || []).slice(-4).reverse().forEach(s => {
        lines.push(`<div style="padding:0.25rem 0.45rem; background:#0b1220; border-left:2px solid #f472b6; border-radius:3px;">🤫 [${escapeHtmlUI(s.status)}] ${escapeHtmlUI(s.description)} (saben: ${(s.knowers || []).length})</div>`);
      });
      (kin.recent_rituals || []).slice(-3).reverse().forEach(r => {
        lines.push(`<div style="padding:0.25rem 0.45rem; background:#0b1220; border-left:2px solid #fbbf24; border-radius:3px;">🎉 ${escapeHtmlUI(r.title)} (T-${r.tick})</div>`);
      });
      wBox.innerHTML = lines.join('');
    }
  } catch (e) {
    console.warn('Error cargando panel social Fase 7:', e);
  }
}

async function triggerLabMentorship(mentor, apprentice) {
  if (!isOnlineServer) return;
  const mName = _labResolveNpc(mentor, 0);
  const aName = _labResolveNpc(apprentice, 1);
  try {
    await fetch('/api/social/mentor', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ mentor_name: mName, apprentice_name: aName })
    });
    await refreshPhase7SocialPanel();
  } catch (e) {
    console.warn('Error en mentoría:', e);
  }
}

async function toggleLabDemographyMode() {
  if (!isOnlineServer) return;
  const nextMode = currentDemoMode === 'lab' ? 'realistic' : 'lab';
  try {
    await fetch('/api/social/demography', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ mode: nextMode })
    });
    await refreshPhase7SocialPanel();
  } catch (e) {
    console.warn('Error cambiando modo demográfico:', e);
  }
}

// --- FASE 8: SALUD/BOTICARIA, GUARDIA/JUSTICIA Y COMPARATIVA FULL-HISTORY ---
async function refreshPhase8HealthJusticePanel() {
  if (!isOnlineServer) return;
  try {
    const res = await fetch('/api/health_justice');
    if (!res.ok) return;
    const d = await res.json();
    const sym = _labCurrencySymbol();
    const symEsc = escapeHtmlUI(sym);
    const badge = document.getElementById('lab-p8-hj-badge');
    if (badge) {
      badge.textContent = `Enfermos: ${d.active_ailments_count || 0} | Curaciones: ${d.total_treatments || 0} | Multas: ${Number(d.total_fines_collected || 0).toFixed(1)} ${sym}`;
    }
    const box = document.getElementById('lab-p8-hj-box');
    if (box) {
      const lines = [];
      lines.push(`<div style="font-family:var(--font-mono); color:#94a3b8;">Sanitarios: <strong style="color:#34d399;">${d.healers_count || 0}</strong> | Seguridad: <strong style="color:#38bdf8;">${d.guards_count || 0}</strong> | Abiertas: <strong style="color:#fbbf24;">${d.open_incidents_count || 0}</strong> | Resueltas: <strong style="color:#fff;">${d.resolved_incidents_count || 0}</strong></div>`);
      (d.active_ailments || []).forEach(a => {
        lines.push(`<div style="padding:0.25rem 0.45rem; background:#0b1220; border-left:2px solid #f59e0b; border-radius:3px;">🤒 ${escapeHtmlUI(a.npc_name)} sufre ${escapeHtmlUI(a.ailment_type)}</div>`);
      });
      (d.recent_treatments || []).slice(-3).reverse().forEach(t => {
        lines.push(`<div style="padding:0.25rem 0.45rem; background:#0b1220; border-left:2px solid #10b981; border-radius:3px;">🌿 ${escapeHtmlUI(t.healer)} curó a ${escapeHtmlUI(t.patient)} (${escapeHtmlUI(t.remedy)})</div>`);
      });
      (d.recent_incidents || []).slice(-4).reverse().forEach(i => {
        lines.push(`<div style="padding:0.25rem 0.45rem; background:#0b1220; border-left:2px solid ${i.status === 'resolved' ? '#38bdf8' : '#ef4444'}; border-radius:3px;">🛡️ [${escapeHtmlUI(i.status)}] ${escapeHtmlUI(i.crime_type)}: ${escapeHtmlUI(i.offender)} (multa ${i.fine_collected} ${symEsc})</div>`);
      });
      box.innerHTML = lines.join('');
    }
  } catch (e) {
    console.warn('Error cargando panel Fase 8:', e);
  }
}

async function triggerLabHealerDemo() {
  if (!isOnlineServer) return;
  const patient = _labFirstNpc(0);
  await fetch('/api/health/outbreak', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ npc_name: patient || undefined, ailment_type: 'fiebre_estacional', cause: 'exposición climática regional' })
  });
  await fetch('/api/health/treat', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ patient_name: patient || undefined })
  });
  await refreshPhase8HealthJusticePanel();
}

async function triggerLabGuardDemo() {
  if (!isOnlineServer) return;
  const r = await fetch('/api/justice/report', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ crime_type: 'fraude_comercial', description: 'Intento de fraude en intercambio comercial local' })
  });
  const d = await r.json();
  if (d.incident && d.incident.incident_id) {
    await fetch('/api/justice/enforce', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ incident_id: d.incident.incident_id })
    });
  }
  await refreshPhase8HealthJusticePanel();
  if (typeof refreshPhase6PoliticsPanel === 'function') await refreshPhase6PoliticsPanel();
}

async function runComparativeBaselineUI() {
  const btn = document.getElementById('btn-run-comparative-eval');
  const box = document.getElementById('lab-p8-compare-box');
  if (btn) btn.disabled = true;
  if (box) box.innerHTML = '<div style="color:#94a3b8;">Ejecutando comparativa longitudinal 30 días (Córtex Desacoplado v40 vs. Full-History 4K/8K)...</div>';
  try {
    const res = await fetch('/api/benchmarks/compare_baseline?days=30');
    const rep = await res.json();
    if (box) {
      const rows = (rep.horizons || []).map(h => {
        const dv = h.decoupled_v40 || {};
        const b4 = h.full_history_4k || {};
        const b8 = h.full_history_8k || {};
        return `<div style="padding:0.25rem 0.4rem; background:#0b1220; border-left:2px solid #38bdf8; border-radius:3px; margin-bottom:4px;">
          <strong>Día ${h.day}</strong>: Desacoplado <strong style="color:#34d399;">${dv.passed} (${(dv.accuracy*100).toFixed(0)}%)</strong> · ${dv.avg_prompt_tokens} tok (p95 ${dv.latency_p95_ms}ms) |
          Base 4K <strong style="color:#fbbf24;">${b4.passed}</strong> (trunc=${b4.truncated_entries}, bruto=${b4.uncapped_history_tokens} tok) | Base 8K ${b8.passed} |
          <strong style="color:#c084fc;">Ahorro ${h.token_savings_vs_uncapped_pct}%</strong>
        </div>`;
      }).join('');
      box.innerHTML = `<div style="margin-bottom:4px; color:${rep.status === 'PASS' ? '#34d399' : '#f87171'}; font-weight:700;">Veredicto: ${escapeHtmlUI(rep.status)}</div>` + rows;
    }
  } catch (e) {
    if (box) box.innerHTML = `<div style="color:#f87171;">Error: ${escapeHtmlUI(e)}</div>`;
  } finally {
    if (btn) btn.disabled = false;
  }
}

// --- ENRUTADOR DUAL LLM (GEMMA 4 E2B + LFM3 1.7B) ---
async function refreshDualLLMRouterUI() {
  if (!isOnlineServer) return;
  try {
    const res = await fetch('/api/llm/router');
    if (!res.ok) return;
    const rt = await res.json();
    const badge = document.getElementById('lab-router-badge');
    if (badge) {
      badge.textContent = `Modo: ${rt.routing_mode} | Dual: ${rt.dual_active ? 'ACTIVO' : '1 modelo'} | LM Studio: ${rt.server_online ? 'ONLINE' : 'OFFLINE'}`;
      badge.style.color = rt.dual_active ? '#34d399' : '#38bdf8';
    }
    const mSel = document.getElementById('lab-router-mode');
    if (mSel && rt.routing_mode) mSel.value = rt.routing_mode;
    const pIn = document.getElementById('lab-router-primary');
    if (pIn && !pIn.value) pIn.value = rt.primary_model || '';
    const fIn = document.getElementById('lab-router-fast');
    if (fIn && !fIn.value) fIn.value = rt.fast_model || '';
    const box = document.getElementById('lab-router-status-box');
    if (box) {
      const st = rt.routing_stats || {};
      const det = (rt.detected_chat_models || []).length ? rt.detected_chat_models.join(', ') : '(ninguno detectado todavía)';
      box.innerHTML = `
        <div>★ <strong>Primario (Diálogo/Whisper/S2/Dreaming):</strong> <span style="color:#fbbf24;">${escapeHtmlUI(rt.primary_model || 'N/A')}</span></div>
        <div>⚡ <strong>Rápido (Secundario/NPC↔NPC/JSON/ExpeL/ToM):</strong> <span style="color:#34d399;">${escapeHtmlUI(rt.fast_model || 'Sin asignar')}</span></div>
        <div style="color:#94a3b8; margin-top:3px;">Detectados en /v1/models: ${escapeHtmlUI(det)}</div>
        <div style="color:#94a3b8; margin-top:2px;">Enrutados ➔ Primario: <strong>${st.primary_routed || 0}</strong> | Rápido: <strong>${st.fast_routed || 0}</strong> | Modo único: <strong>${st.single_fallback || 0}</strong></div>`;
    }
  } catch (e) {
    console.warn('Error leyendo estado del enrutador LLM:', e);
  }
}

async function saveDualLLMRouterUI() {
  if (!isOnlineServer) return;
  const mode = (document.getElementById('lab-router-mode') || {}).value || 'auto_dual';
  const prim = (document.getElementById('lab-router-primary') || {}).value || null;
  const fast = (document.getElementById('lab-router-fast') || {}).value ?? null;
  await fetch('/api/llm/router', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ routing_mode: mode, primary_model: prim, fast_model: fast })
  });
  await refreshDualLLMRouterUI();
}

async function runDualLLMModelBenchUI() {
  const btn = document.getElementById('btn-dual-llm-bench');
  const box = document.getElementById('lab-router-status-box');
  if (btn) btn.disabled = true;
  if (box) box.innerHTML = '<div style="color:#fbbf24;">Ejecutando benchmark comparativo entre Primario y Rápido en LM Studio...</div>';
  try {
    const res = await fetch('/api/llm/benchmark', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ compare_dual: true })
    });
    const d = await res.json();
    const p = d.primary_benchmark;
    const f = d.fast_benchmark;
    let html = '';
    if (p) html += `<div>★ Primario (<strong>${escapeHtmlUI(p.model_tested)}</strong>): ${p.latency_ms} ms | ${p.tokens_per_sec} tok/s | engine=${escapeHtmlUI(p.engine_used)}</div>`;
    if (f) html += `<div>⚡ Rápido (<strong>${escapeHtmlUI(f.model_tested)}</strong>): ${f.latency_ms} ms | ${f.tokens_per_sec} tok/s | engine=${escapeHtmlUI(f.engine_used)}</div>`;
    else html += '<div style="color:#94a3b8;">Solo hay 1 modelo configurado/detectado; carga ambos en LM Studio para comparar.</div>';
    if (box) box.innerHTML = html;
  } catch (e) {
    if (box) box.innerHTML = `<div style="color:#f87171;">Error en benchmark dual: ${escapeHtmlUI(e)}</div>`;
  } finally {
    if (btn) btn.disabled = false;
  }
}

