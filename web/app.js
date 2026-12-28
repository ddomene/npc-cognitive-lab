// NPC Cognitive Lab (v2 Multi-Época) — Motor principal de UI, simulación, chat, censo, solares, consola LLM y observatorio
function _escHtml(txt) {
  return String(txt == null ? '' : txt)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}
window._escHtml = _escHtml;

function updateEnvironmentalHUD(chronos) {
  if (!chronos) return;
  WORLD_DATA.chronos = chronos;

  const clkTime = document.getElementById('hud-clock-time');
  if (clkTime) clkTime.textContent = chronos.time_str || "12:00";
  const clkPhase = document.getElementById('hud-clock-phase');
  if (clkPhase) clkPhase.textContent = `(${chronos.phase ? chronos.phase.name : 'Día'})`;
  const clkIcon = document.getElementById('hud-clock-icon');
  if (clkIcon) clkIcon.textContent = chronos.is_night ? '🌙' : '☀️';

  const sName = document.getElementById('hud-season-name');
  if (sName) sName.textContent = chronos.season ? chronos.season.name : "Primavera";
  const sDay = document.getElementById('hud-season-day');
  if (sDay) {
    const sTotal = (chronos.season && chronos.season.total_days) ? chronos.season.total_days : 91;
    const sYear = chronos.year || 1;
    sDay.textContent = `Día ${chronos.season ? chronos.season.day : 1}/${sTotal} (Año ${sYear})`;
  }
  const sIcon = document.getElementById('hud-season-icon');
  if (sIcon) sIcon.textContent = chronos.season ? chronos.season.icon : "🌸";

  const wName = document.getElementById('hud-weather-name');
  if (wName) wName.textContent = chronos.weather ? chronos.weather.name : "Despejado";
  const wTemp = document.getElementById('hud-weather-temp');
  if (wTemp) wTemp.textContent = `${chronos.temperature_celsius > 0 ? '+' : ''}${chronos.temperature_celsius.toFixed(1)}°C`;
  const wIcon = document.getElementById('hud-weather-icon');
  if (wIcon) wIcon.textContent = chronos.weather ? chronos.weather.icon : "☀️";

  const headLine = document.getElementById('sim-headline-text');
  if (headLine) headLine.textContent = chronos.environment_headline || "";

  // Actualizar widgets del Observatorio Circadiano si existen
  const obsSecName = document.getElementById('obs-season-name-bar');
  if (obsSecName && chronos.season) {
    obsSecName.textContent = chronos.season.name;
    const sDayNum = chronos.season.day || 1;
    const sTotalNum = chronos.season.total_days || 91;
    const sPct = Math.min(100, Math.max(1, Math.round((sDayNum / sTotalNum) * 100)));
    const pctEl = document.getElementById('obs-season-progress-pct');
    if (pctEl) pctEl.textContent = `Día ${sDayNum} / ${sTotalNum} (${sPct}%)`;
    const barEl = document.getElementById('obs-season-progress-bar');
    if (barEl) barEl.style.width = `${sPct}%`;

    const dOfYear = chronos.day_of_year || 1;
    const yPct = Math.min(100, Math.max(1, Math.round((dOfYear / 365) * 100)));
    const yPctEl = document.getElementById('obs-year-progress-pct');
    if (yPctEl) yPctEl.textContent = `Día ${dOfYear} / 365 (${yPct}%)`;
    const yBarEl = document.getElementById('obs-year-progress-bar');
    if (yBarEl) yBarEl.style.width = `${yPct}%`;
    const yLbl = document.getElementById('obs-year-label');
    if (yLbl) yLbl.textContent = `Año ${chronos.year || 1}`;

    const headBadge = document.getElementById('obs-headline-badge');
    if (headBadge) headBadge.textContent = `${chronos.season.name} • Día ${sDayNum} (Año ${chronos.year || 1})`;
    const sDesc = document.getElementById('obs-season-desc');
    if (sDesc && chronos.season.desc) sDesc.textContent = chronos.season.desc;
  }

  // Si las vistas están activas, redibujar Canvas reactivamente
  if (typeof updateCartoPassesPanel === 'function') updateCartoPassesPanel();
  const cartoTab = document.getElementById('cartography-tab');
  if (cartoTab && cartoTab.classList.contains('active')) {
    renderCartographyMap2D();
  }
  const obsTab = document.getElementById('observatory-tab');
  if (obsTab && obsTab.classList.contains('active')) {
    renderObservatoryView();
  }
}

function toggleAutonomousSimulation() {
  isSimRunning = !isSimRunning;
  const bText = document.getElementById('sim-btn-icon');
  const badge = document.getElementById('sim-running-badge');
  if (isSimRunning) {
    if (bText) bText.textContent = "⏸ Pausar Simulación";
    if (badge) {
      badge.className = "badge-sat badge-optimal";
      badge.textContent = "En Ejecución";
    }
    startSimulationTimer();
  } else {
    if (bText) bText.textContent = "▶ Reanudar Simulación";
    if (badge) {
      badge.className = "badge-sat badge-moderate";
      badge.textContent = "Pausada";
    }
    if (simTimer) clearInterval(simTimer);
  }
}

function changeSimulationSpeed() {
  const sel = document.getElementById('sim-speed-select');
  simIntervalMs = parseInt(sel.value) || 1000;
  if (isSimRunning) {
    startSimulationTimer();
  }
}

function startSimulationTimer() {
  if (simTimer) clearInterval(simTimer);
  simTimer = setInterval(() => {
    if (isSimRunning) {
      stepAutonomousSimulation(1, false);
    }
  }, simIntervalMs);
}

async function stepAutonomousSimulation(steps = 1, showUserAlert = true) {
  if (isOnlineServer) {
    try {
      const res = await fetch('/api/simulation/step', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ steps: steps })
      });
      if (res.ok) {
        const data = await res.json();
        if (data.environment) updateEnvironmentalHUD(data.environment);
        if (data.recent_events) {
          data.recent_events.forEach(ev => appendSimulationEvent(ev));
        }
        // Refrescar mapa de ubicaciones con los nuevos ocupantes
        loadWorldData(false);
        return;
      }
    } catch (e) {
      console.warn("Error en /api/simulation/step:", e);
    }
  }

  // Fallback de avance local (file://)
  currentTick += steps;
  const hHour = (Math.floor(currentTick * 15 / 60)) % 24;
  const hMin = (currentTick * 15) % 60;
  const timeStr = `${hHour.toString().padStart(2, '0')}:${hMin.toString().padStart(2, '0')}`;
  const simChr = {
    tick: currentTick,
    time_str: timeStr,
    hour: hHour,
    minute: hMin,
    day: Math.floor(currentTick / 96) + 1,
    year: Math.floor(Math.floor(currentTick / 96) / 365) + 1,
    season: (() => {
      const totDays = Math.floor(currentTick / 96) + 1;
      const doy = ((totDays - 1) % 365) + 1;
      if (doy <= 91) return { name: "Primavera", icon: "🌸", day: doy, total_days: 91 };
      if (doy <= 183) return { name: "Verano", icon: "☀️", day: doy - 91, total_days: 92 };
      if (doy <= 274) return { name: "Otoño", icon: "🍂", day: doy - 183, total_days: 91 };
      return { name: "Invierno", icon: "❄️", day: doy - 274, total_days: 91 };
    })(),
    phase: { name: hHour >= 22 || hHour < 6 ? "Noche & Reposo" : (hHour < 13 ? "Mañana Plena" : "Tarde Productiva") },
    is_night: hHour >= 22 || hHour < 6,
    temperature_celsius: 16.5 + Math.sin(hHour / 24 * Math.PI * 2) * 6,
    weather: { name: "Soleado y Despejado", icon: "☀️" },
    environment_headline: `🌸 Primavera (Año ${Math.floor(Math.floor(currentTick / 96) / 365) + 1}) • 🕒 ${timeStr} • ☀️ Soleado`
  };
  updateEnvironmentalHUD(simChr);

  // Simular evento local
  const randNPC = WORLD_DATA.npcs[Math.floor(Math.random() * WORLD_DATA.npcs.length)];
  appendSimulationEvent({
    time_str: timeStr,
    icon: hHour >= 22 || hHour < 6 ? "🏠" : "🚶",
    message: `${hHour >= 22 || hHour < 6 ? '🏠' : '🚶'} [${timeStr}] ${randNPC.name} (${randNPC.role}) ${hHour >= 22 || hHour < 6 ? 'descansa en su hogar' : 'atiende sus quehaceres en Aethelgard'}.`
  });
}

function appendSimulationEvent(ev) {
  const feed = document.getElementById('sim-events-feed');
  if (!feed) return;
  if (feed.children.length === 1 && feed.children[0].textContent.includes('Esperando')) {
    feed.innerHTML = '';
  }
  const div = document.createElement('div');
  div.style.cssText = 'padding: 0.2rem 0; border-bottom: 1px solid rgba(255,255,255,0.04); display: flex; align-items: center; gap: 0.4rem;';
  div.innerHTML = `<span style="color:var(--accent-blue);">${_escHtml(ev.time_str)}</span> <span style="color:#e2e8f0;">${_escHtml(ev.message)}</span>`;
  feed.appendChild(div);
  feed.scrollTop = feed.scrollHeight;

  // Limitar a 50 elementos visibles
  if (feed.children.length > 50) {
    feed.removeChild(feed.children[0]);
  }

  const counter = document.getElementById('sim-events-counter');
  if (counter) counter.textContent = `${feed.children.length} eventos recientes`;
}

document.addEventListener("DOMContentLoaded", () => {
  loadWorldData();
  renderMapLocations();
  renderCensusTable();
  populateProfilerSelect();
  renderPlots();
  refreshMemoryProfile();
  checkLLMStatus();
  startSimulationTimer();
  setTimeout(() => {
    if (typeof rebuildCartoLocationIndex === 'function') rebuildCartoLocationIndex();
    if (typeof updateCartoPassesPanel === 'function') updateCartoPassesPanel();
    if (typeof renderCartographyMap2D === 'function') renderCartographyMap2D();
    const initKeys = Object.keys(WORLD_DATA.spatial_biomes || {});
    if (typeof inspectCartographyNode === 'function') inspectCartographyNode(window.selectedCartoNode || { type: 'biome', id: initKeys[0] || 'valle' });
    renderObservatoryView();
  }, 80);
});

function switchTab(tabId) {
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
  const activeBtn = Array.from(document.querySelectorAll('.tab-btn')).find(b => b.getAttribute('onclick').includes(tabId));
  if (activeBtn) activeBtn.classList.add('active');
  const target = document.getElementById(tabId);
  if (target) target.classList.add('active');

  if (tabId === 'cartography-tab') {
    setTimeout(() => {
      if (typeof updateCartoPassesPanel === 'function') updateCartoPassesPanel();
      const initKeys = Object.keys(WORLD_DATA.spatial_biomes || {});
    if (typeof inspectCartographyNode === 'function') inspectCartographyNode(window.selectedCartoNode || { type: 'biome', id: initKeys[0] || 'valle' });
      if (typeof renderCartographyMap2D === 'function') renderCartographyMap2D();
    }, 50);
  } else if (tabId === 'observatory-tab') {
    setTimeout(renderObservatoryView, 50);
  } else if (tabId === 'lab-tab') {
    populateLabNPCSelector();
    refreshAutonomyPanel();
    if (typeof refreshLivingWorldRepPanel === 'function') refreshLivingWorldRepPanel();
    if (typeof refreshPhase4DiaryPanel === 'function') refreshPhase4DiaryPanel();
    if (typeof refreshPhase6PoliticsPanel === 'function') refreshPhase6PoliticsPanel();
    if (typeof refreshPhase7SocialPanel === 'function') refreshPhase7SocialPanel();
    if (typeof refreshPhase8HealthJusticePanel === 'function') refreshPhase8HealthJusticePanel();
    if (typeof refreshDualLLMRouterUI === 'function') refreshDualLLMRouterUI();
  }
}

async function loadWorldData(fullRefresh = true) {
  // Sincronizar contadores de forma inmediata (soporta offline y online, 1..N biomas / 0..K solares)
  const locCount = WORLD_DATA.locations ? WORLD_DATA.locations.length : 0;
  const npcCount = WORLD_DATA.npcs ? WORLD_DATA.npcs.length : 0;
  const plotCount = WORLD_DATA.plots ? WORLD_DATA.plots.length : 0;
  const hLoc = document.getElementById('header-locs');
  if (hLoc) hLoc.textContent = locCount;
  const hNpc = document.getElementById('header-npcs');
  if (hNpc) hNpc.textContent = npcCount;
  const hPlot = document.getElementById('header-plots');
  if (hPlot) hPlot.textContent = plotCount;
  const hBiomes = document.getElementById('header-biomes');
  const mapTitle = document.getElementById('map-title-badge');
  const initBiomesCnt = Object.keys(WORLD_DATA.spatial_biomes || {}).length;
  if (hBiomes) hBiomes.textContent = initBiomesCnt;
  if (mapTitle) mapTitle.textContent = `🗺️ Topología de ${WORLD_DATA.era_name || 'Mundo Vivo'} (${locCount} Salas en ${initBiomesCnt} Biomas)`;
  if (WORLD_DATA.chronos) updateEnvironmentalHUD(WORLD_DATA.chronos);

  if (isOnlineServer) {
    try {
      const res = await fetch('/api/world');
      if (res.ok) {
        const data = await res.json();
        WORLD_DATA.locations = data.locations || [];
        WORLD_DATA.plots = data.buildable_plots || [];
        WORLD_DATA.world_name = data.world_name || WORLD_DATA.world_name;
        WORLD_DATA.era_id = data.era_id || WORLD_DATA.era_id;
        WORLD_DATA.era_name = data.era_name || WORLD_DATA.era_name;
        WORLD_DATA.scenario_id = data.scenario_id || WORLD_DATA.scenario_id;
        WORLD_DATA.hub_biome_id = data.hub_biome_id || WORLD_DATA.hub_biome_id;
        WORLD_DATA.currency = data.currency || WORLD_DATA.currency;
        if (!WORLD_DATA.locations.some(l => l.id === currentLocationId)) {
          currentLocationId = data.default_location_id || (WORLD_DATA.locations[0] && WORLD_DATA.locations[0].id) || '';
          lastRenderedChatLocId = null;
        }
        const liveLocs = data.total_locations ?? WORLD_DATA.locations.length;
        const liveBiomesCnt = data.total_biomes ?? (Array.isArray(data.regions) ? data.regions.length : Object.keys(data.regions || {}).length);
        if (hLoc) hLoc.textContent = liveLocs;
        if (hBiomes) hBiomes.textContent = liveBiomesCnt;
        if (mapTitle) mapTitle.textContent = `🗺️ Topología de ${data.era_name || 'Mundo Vivo'} (${liveLocs} Salas en ${liveBiomesCnt} Biomas)`;
        const hPlots = document.getElementById('header-plots');
        if (hPlots) hPlots.textContent = data.total_plots ?? WORLD_DATA.plots.length;
        if (data.chronos) updateEnvironmentalHUD(data.chronos);
      }
      const npcsRes = await fetch('/api/npcs');
      if (npcsRes.ok) {
        const nData = await npcsRes.json();
        WORLD_DATA.npcs = nData.npcs || [];
        if (hNpc) hNpc.textContent = nData.total ?? WORLD_DATA.npcs.length;
        if (WORLD_DATA.npcs.length > 0 && !WORLD_DATA.npcs.some(n => n.name === selectedWhisperTarget)) {
          selectedWhisperTarget = WORLD_DATA.npcs[0].name;
        }
      }
      if (fullRefresh) {
        const spRes = await fetch('/api/spatial/map');
        if (spRes.ok) {
          const spData = await spRes.json();
          if (spData.biomes && Object.keys(spData.biomes).length > 0) {
            const nextBiomes = {};
            Object.keys(spData.biomes).forEach(bid => {
              const b = Object.assign({}, spData.biomes[bid]);
              if (b.coords && !b.coords_2d) b.coords_2d = b.coords;
              nextBiomes[bid] = b;
            });
            WORLD_DATA.spatial_biomes = nextBiomes;
            const bKeys = Object.keys(nextBiomes);
            if (hBiomes) hBiomes.textContent = bKeys.length;
            if (!window.selectedCartoNode || (window.selectedCartoNode.type === 'biome' && !nextBiomes[window.selectedCartoNode.id])) {
              window.selectedCartoNode = { type: 'biome', id: spData.hub_biome_id || bKeys[0] };
            }
          }
          if (Array.isArray(spData.passes)) {
            WORLD_DATA.spatial_passes = spData.passes.map(p => Object.assign({}, p));
          }
        }
      }
    } catch (e) {
      console.warn("Fallback to simulated world data:", e);
    }
  }
  syncDynamicBiomeSelectors();
  if (typeof rebuildCartoLocationIndex === 'function') rebuildCartoLocationIndex();
  if (typeof updateCartoPassesPanel === 'function') updateCartoPassesPanel();
  if (typeof populateLabNPCSelector === 'function') populateLabNPCSelector(true);
  populateProfilerSelect();
  renderMapLocations();
  renderCensusTable();
  renderPlots();
  updateCurrentLocationUI();
  const cartoTab = document.getElementById('cartography-tab');
  if (cartoTab && cartoTab.classList.contains('active') && typeof renderCartographyMap2D === 'function') {
    renderCartographyMap2D();
  }
}

function syncDynamicBiomeSelectors() {
  const biomes = Object.values(WORLD_DATA.spatial_biomes || {});
  const plots = WORLD_DATA.plots || [];
  const locs = WORLD_DATA.locations || [];
  const npcs = WORLD_DATA.npcs || [];
  const bCnt = biomes.length;

  const brandTitle = document.getElementById('brand-title');
  if (brandTitle && WORLD_DATA.world_name) {
    brandTitle.textContent = String(WORLD_DATA.world_name).split('[')[0].trim().toUpperCase().slice(0, 32);
  }
  const brandSub = document.getElementById('brand-subtitle');
  if (brandSub) {
    brandSub.textContent = `NPC Cognitive Lab v2 • ${bCnt} Biomas • ${locs.length} Salas • ${plots.length} Solares • ${npcs.length} NPCs`;
  }
  const censusBtn = document.getElementById('tab-btn-census');
  if (censusBtn) censusBtn.textContent = `👥 Censo de ${npcs.length} NPCs`;
  const obsTitle = document.getElementById('obs-microclimates-title');
  if (obsTitle) obsTitle.textContent = `🌦️ Matriz de Microclimas Espaciales (${bCnt} Biomas)`;
  const simTitle = document.getElementById('sim-telemetry-title');
  if (simTitle) simTitle.textContent = `📡 Canal de Telemetría y Actividad Autónoma en Vivo (${npcs.length} NPCs):`;
  const plotsTitle = document.getElementById('plots-section-title');
  if (plotsTitle) plotsTitle.textContent = `🔨 Solares Edificables (${plots.length} Parcelas en ${bCnt} Biomas)`;

  // 1. Filtro dinámico de solares por bioma (funciona con 1..N biomas y 0..K solares)
  const plotFilter = document.getElementById('plot-region-filter');
  if (plotFilter) {
    const prevVal = plotFilter.value || 'all';
    const plotsByRegion = {};
    plots.forEach(p => { plotsByRegion[p.region] = (plotsByRegion[p.region] || 0) + 1; });
    plotFilter.innerHTML = '';
    const allOpt = document.createElement('option');
    allOpt.value = 'all';
    allOpt.textContent = `🌐 Todos los Biomas (${bCnt}) — ${plots.length} Solares`;
    plotFilter.appendChild(allOpt);
    biomes.forEach(b => {
      const opt = document.createElement('option');
      opt.value = b.id;
      opt.textContent = `${b.icon || '🗺️'} ${b.short_name || b.name} (${plotsByRegion[b.id] || 0})`;
      plotFilter.appendChild(opt);
    });
    plotFilter.value = (prevVal === 'all' || biomes.some(b => b.id === prevVal)) ? prevVal : 'all';
  }

  // 2. Selector dinámico de salto de cámara cartográfica (1..N biomas)
  const cartoJump = document.getElementById('carto-jump-biome');
  if (cartoJump) {
    const prevJump = cartoJump.value || 'fit';
    cartoJump.innerHTML = '';
    const fitOpt = document.createElement('option');
    fitOpt.value = 'fit';
    fitOpt.textContent = `🌐 Atlas Completo (${bCnt} Biomas)`;
    cartoJump.appendChild(fitOpt);
    biomes.forEach((b, idx) => {
      const opt = document.createElement('option');
      opt.value = b.id;
      opt.textContent = `${b.icon || '🗺️'} ${idx + 1}. ${b.short_name || b.name}`;
      cartoJump.appendChild(opt);
    });
    cartoJump.value = (prevJump === 'fit' || biomes.some(b => b.id === prevJump)) ? prevJump : 'fit';
  }
}

function renderMapLocations() {
  const container = document.getElementById('biomes-exploration-container');
  if (!container) return;
  container.innerHTML = '';

  const biomes = WORLD_DATA.spatial_biomes || {};
  const locations = WORLD_DATA.locations || [];
  const chronos = WORLD_DATA.chronos || {};
  const biomesWeathers = chronos.all_biomes || {};

  Object.values(biomes).forEach((b, idx) => {
    const locsInBiome = locations.filter(l => l.region === b.id);
    const bw = biomesWeathers[b.id] || { weather_icon: '☀️', weather_name: 'Despejado', temperature: 16.0 };

    const safeBid = _escHtml(b.id);
    const section = document.createElement('div');
    section.className = 'biome-section';
    section.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.6rem; border-bottom:1px solid rgba(255,255,255,0.06); padding-bottom:0.35rem; flex-wrap:wrap; gap:0.5rem;">
        <div class="biome-title" style="margin-bottom:0; font-size:0.95rem; display:flex; align-items:center; gap:0.5rem;">
          <span>${_escHtml(b.icon)} ${idx+1}. ${_escHtml(b.name)}</span>
          <span style="font-size:0.75rem; color:var(--text-muted); font-family:var(--font-mono); font-weight:400;">(${locsInBiome.length} Salas)</span>
        </div>
        <div style="font-family:var(--font-mono); font-size:0.75rem; display:flex; align-items:center; gap:0.65rem;">
          <span style="color:#cbd5e1;">${_escHtml(bw.weather_icon)} ${_escHtml(bw.weather_name)}</span>
          <strong style="color:${bw.temperature < 0 ? '#38bdf8' : (bw.temperature > 28 ? '#f87171' : '#34d399')};">${bw.temperature > 0 ? '+' : ''}${Number(bw.temperature || 0).toFixed(1)}°C</strong>
        </div>
      </div>
      <div class="locations-grid" id="grid-${safeBid}" style="display:grid; grid-template-columns:repeat(auto-fill, minmax(260px, 1fr)); gap:0.75rem;"></div>
    `;
    container.appendChild(section);

    const grid = section.querySelector('.locations-grid');
    locsInBiome.forEach(loc => {
      const box = document.createElement('div');
      box.className = `location-box ${loc.id === currentLocationId ? 'active' : ''}`;
      box.onclick = () => moveToLocation(loc.id);

      const tagClass = loc.space_type === 'public' ? 'tag-public' : (loc.space_type === 'commercial' ? 'tag-commercial' : 'tag-private');
      const tagLabel = loc.space_type === 'public' ? 'Público' : (loc.space_type === 'commercial' ? 'Comercio' : 'Privado');
      const occupantsCount = (loc.occupants || []).length;

      box.innerHTML = `
        <div>
          <div class="loc-header">
            <span class="loc-name">${_escHtml(loc.name)}</span>
            <span class="loc-tag ${tagClass}">${tagLabel}</span>
          </div>
          <div class="loc-desc">${_escHtml(loc.description)}</div>
        </div>
        <div class="loc-occupants">
          ${occupantsCount > 0 ? `👥 ${occupantsCount} NPCs presentes` : '<span style="color:#64748b;">(Vacío)</span>'}
        </div>
      `;
      grid.appendChild(box);
    });
  });
}

async function moveToLocation(locId) {
  const locations = WORLD_DATA.locations || [];
  const curLoc = locations.find(l => l.id === currentLocationId) || locations[0];
  const targetLoc = locations.find(l => l.id === locId) || locations[0];

  if (isOnlineServer) {
    try {
      const res = await fetch('/api/entry', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          location_id: locId,
          player_name: "Aventurero",
          from_location_id: currentLocationId
        })
      });
      const data = await res.json();
      if (!data.allowed) {
        alert(`⛔ VIAJE O ACCESO INTERRUMPIDO:\n${data.dialogue || data.message}`);
        return;
      }
    } catch (e) {
      console.warn("Direct entry allowance:", e);
    }
  } else {
    // Validación offline de pasos inter-bioma
    if (curLoc && targetLoc && curLoc.region !== targetLoc.region) {
      const passes = WORLD_DATA.spatial_passes || [];
      const pass = passes.find(p => (p.from_biome === curLoc.region && p.to_biome === targetLoc.region) || (p.from_biome === targetLoc.region && p.to_biome === curLoc.region));
      if (pass) {
        const chronos = WORLD_DATA.chronos || {};
        const biomesW = chronos.all_biomes || {};
        const wA = (biomesW[curLoc.region] ? biomesW[curLoc.region].weather_id : 'despejado');
        const wB = (biomesW[targetLoc.region] ? biomesW[targetLoc.region].weather_id : 'despejado');
        if ((pass.blocked_by || []).includes(wA) || (pass.blocked_by || []).includes(wB)) {
          alert(`⛔ PASO CORTADO POR TEMPORAL:\nEl paso '${pass.name}' está cerrado por mal tiempo (${pass.block_description}). No es posible viajar hacia ${targetLoc.region}.`);
          return;
        }
      }
    }
  }
  currentLocationId = locId;
  renderMapLocations();
  updateCurrentLocationUI();
}

let lastRenderedChatLocId = null;

function getLocationAcoustics(loc) {
  const id = loc.id || '';
  const reg = loc.region || 'valle';
  const st = loc.space_type || 'public';
  const isNight = WORLD_DATA.chronos ? WORLD_DATA.chronos.is_night : false;
  const occCount = (loc.occupants || []).length;

  // Casa de las Meretrices (Salón de las Damas)
  if (id === 'casa_meretrices') {
    if (isNight) {
      return 'El suave rasgueo de un laúd entre risas cómplices y copas de vino dulce de Sylvia, el aroma embriagador a jazmín y ámbar quemado, y el chasquido pausado de las barajas de naipes sobre los divanes de terciopelo granate.';
    }
    return 'La quietud sosegada de una casa señorial en reposo diurno, con los pesados cortinajes corridos filtrando la luz del sol y el dulce aroma a jazmín y agua de rosas perfumando los salones vacíos.';
  }
  if (id === 'habitaciones_meretrices') {
    return 'El silencio íntimo y perfumado de los dormitorios superiores, con alfombras espesas que amortiguan los pasos, tocadores de caoba y el rumor suave del viento en los ventanales.';
  }

  // Si es noche y no hay nadie en la estancia, acústica nocturna de reposo
  if (isNight && occCount === 0) {
    if (id === 'taberna_el_roble') {
      return 'El salón de la taberna permanece en penumbra y silencio sepulcral tras el cierre de medianoche. Las sillas descansan boca abajo sobre las mesas de roble, el fuego de la chimenea está reducido a un lecho de cenizas frías y el único rumor es el leve crujido de las vigas y el viento exterior contra los postigos atrancados.';
    }
    if (st === 'commercial') {
      return 'El establecimiento se encuentra cerrado y a oscuras. No hay actividad laboral a estas horas nocturnas; las herramientas reposan y los dueños descansan en sus hogares.';
    }
    return `La estancia de ${loc.name} se encuentra en completa penumbra y sosiego nocturno. Todo el mundo duerme al abrigo de sus hogares.`;
  }

  // 1. Ubicaciones emblemáticas específicas
  if (id === 'taberna_el_roble') {
    if (isNight) {
      return 'Las últimas jarras chocan con murmullo apagado en las mesas cercanas al fuego; las velas están consumidas y el olor a leña vieja anuncia la hora del descanso.';
    }
    return 'El crepitar de los leños en la gran chimenea de piedra se mezcla con el murmullo de jarras de barro sobre las mesas de roble macizo, risas contenidas de parroquianos y el fragante aroma a cordero estofado y lúpulo tostado.';
  }
  if (id === 'plaza_valle') {
    if (isNight) {
      return 'El murmullo solitario del agua en la fuente de piedra tallada resuena en la plaza desierta bajo la penumbra nocturna. El viento frío mece los estandartes dormidos de los soportales y solo se escucha el paso acompasado de los rondadores y el tintineo tenue de un farol de aceite.';
    }
    return 'El susurro del agua fresca en la fuente de piedra tallada y el ajetreo matutino de vecinos y carretas que cruzan la plaza del valle bajo la brisa templada.';
  }
  if (id === 'tahona_mostrador' || id === 'tahona_obrador') {
    if (isNight) {
      return 'El silencio del obrador a oscuras, donde solo reposa el calor residual del horno de piedra refractaria y el aroma a levadura dormida en las artesas tapadas con lienzo.';
    }
    return 'El calor acogedor del horno de leña inunda la estancia, acompañado del crujido de la corteza recién dorada y el inconfundible aroma a harina y centeno de masa madre.';
  }
  if (id.includes('herreria') || id.includes('forja') || id.includes('fundicion')) {
    if (isNight) {
      return 'El silencio del taller nocturno, donde los yunques de acero yacen fríos y solo titilan ascuas aisladas bajo la escoria de carbón.';
    }
    return 'El rítmico repiqueteo del martillo contra el yunque de acero resuena con fuerza, entre ascuas incandescentes de carbón y nubes de vapor al templar las hojas.';
  }
  if (id.includes('templo') || id.includes('ermita') || id.includes('santuario')) {
    return 'Un silencio solemne y reverente donde titilan cirios de cera virgen, amortiguando los pasos entre arcos de piedra y olor a mirra y lavanda.';
  }
  if (id.includes('mina') || id.includes('cantera')) {
    return 'Golpes secos de picos contra vetas de granito y ecos profundos que reverberan en la piedra, bajo el polvo mineral y la brisa fría de la montaña.';
  }
  if (id.includes('molino')) {
    return 'El crujido rítmico de los grandes engranajes de madera de fresno impulsados por las aspas, rodeado del polvo blanco de harina en suspensión.';
  }
  if (id.includes('lago') || id.includes('muelle') || id.includes('humedal')) {
    return 'El suave chapoteo del agua contra los pilotes de madera y las barcas amarradas, acompañado del graznido de garzas y el olor a juncos y mimbre mojado.';
  }
  if (id.includes('lonja') || id.includes('puerto') || id.includes('embarcadero') || id.includes('astillero')) {
    return 'El clamor de mercaderes pregonando capturas, el crujido de cabos marineros tensados por la marea y la brisa cargada de salitre y brea.';
  }

  // 2. Por Bioma / Región
  if (reg === 'montana') {
    return 'El aullido del viento gélido cortando las aristas de hielo y roca, atenuado por la solidez de los gruesos muros de piedra y el calor de una estufa de leña.';
  }
  if (reg === 'pantano') {
    return 'El goteo continuo de la densa niebla fría condensándose sobre los sauces y el pausado croar de las ranas en las aguas estancadas de marisma.';
  }
  if (reg === 'desierto') {
    return 'El susurro de las arenas mecidas por la brisa cálida, el rumor de palmeras datileras y el goteo cristalino de las acequias de agua fresca.';
  }
  if (reg === 'volcan') {
    return 'El rugido sordo de los fuegos de fundición y el borboteo de los manantiales de azufre, iluminando las paredes de basalto con reflejos cobrizos.';
  }
  if (reg === 'subterraneo') {
    return 'Un goteo rítmico y cristalino en la quietud subterránea, mientras los grandes prismas de cuarzo y las esporas emiten una suave vibración fosforescente.';
  }
  if (reg === 'isla') {
    return 'El rumor rítmico del oleaje rompiendo con suavidad en las arenas de conchas y la brisa marina templada que acaricia las rocas de nácar.';
  }
  if (reg === 'bosque') {
    return 'El rumor del follaje mecido por el viento del bosque profundo, el canto lejano de aves silvestres y el olor a corteza fresca y resina de pino.';
  }
  if (reg === 'granja') {
    return 'El susurro dorado de las espigas de trigo meciéndose con el viento y el relincho distante de las mulas en los cercados comunales.';
  }

  // 3. Fallback por espacio privado
  if (st === 'private') {
    return 'La quietud íntima de una estancia protegida del bullicio exterior, con brasas en el hogar y el aroma familiar de la vida cotidiana.';
  }

  return 'La atmósfera tranquila del lugar, donde resuenan pasos mesurados y el murmullo de la actividad cotidiana de Aethelgard.';
}

function renderLocationAtmosphereAndAcoustics(loc) {
  if (lastRenderedChatLocId === loc.id) return;
  lastRenderedChatLocId = loc.id;

  const stream = document.getElementById('chat-stream');
  if (!stream) return;

  const acoustics = getLocationAcoustics(loc);
  const typeLabel = loc.space_type === 'public' 
    ? 'Espacio de Libre Tránsito' 
    : (loc.space_type === 'commercial' ? 'Establecimiento Comercial' : 'Espacio Privado / Morada Familiar');
  const ownerNote = loc.owner_npc ? ` Propiedad y morada legal de <strong>${loc.owner_npc}</strong>.` : ' Espacio comunal sin propietario exclusivo.';
  const occupants = loc.occupants || [];
  const isNight = WORLD_DATA.chronos ? WORLD_DATA.chronos.is_night : false;
  const occNote = occupants.length > 0 
    ? `Personas presentes en la sala: <strong>${occupants.map(_escHtml).join(', ')}</strong>.` 
    : (isNight 
        ? 'No hay ningún habitante en la estancia en este momento; el establecimiento está cerrado y los vecinos descansan en sus hogares.' 
        : 'No hay ningún habitante en la estancia en este momento.');

  stream.innerHTML = `
    <div class="msg-bubble msg-npc">
      <div class="msg-meta">
        <span>SISTEMA DE MUNDO VIVO</span>
        <span>Acústica & Entorno — ${_escHtml(loc.name)}</span>
      </div>
      <span class="stage-dir">(${_escHtml(acoustics)})</span>
      <div class="speech-text">
        Has entrado en <strong>${_escHtml(loc.name)}</strong> (${_escHtml(typeLabel)}).${_escHtml(ownerNote)} ${_escHtml(loc.description)} 
        <div style="margin-top:0.35rem; font-size:0.8rem; color:var(--accent-blue);">${occNote}</div>
        <div style="margin-top:0.35rem; font-size:0.75rem; color:var(--text-muted); font-style:italic;">Puedes hablar en voz alta con <code>/say</code> para que te escuchen todos en la sala o seleccionar a un vecino para susurrarle en privado.</div>
      </div>
    </div>
  `;
  stream.scrollTop = stream.scrollHeight;
}



function updateCurrentLocationUI() {
  const loc = (WORLD_DATA.locations || []).find(l => l.id === currentLocationId) || (WORLD_DATA.locations || [])[0] || { id: currentLocationId, name: currentLocationId, region: 'valle' };
  const curTitle = document.getElementById('cur-loc-title');
  if (curTitle) curTitle.textContent = loc.name;
  const curDesc = document.getElementById('cur-loc-desc');
  if (curDesc) curDesc.textContent = loc.description || '';
  const chatLocName = document.getElementById('chat-location-name');
  if (chatLocName) chatLocName.textContent = loc.name;

  // Inyectar viñeta / miniatura visual de la sala
  const badgeWrap = document.getElementById('chat-location-badge-wrap');
  if (badgeWrap) badgeWrap.innerHTML = getLocationBadgeSVG(loc, 38);
  const mapBadgeWrap = document.getElementById('map-loc-badge-wrap');
  if (mapBadgeWrap) mapBadgeWrap.innerHTML = getLocationBadgeSVG(loc, 36);

  const tagEl = document.getElementById('cur-loc-tag');
  if (tagEl) {
    tagEl.className = `loc-tag ${loc.space_type === 'public' ? 'tag-public' : (loc.space_type === 'commercial' ? 'tag-commercial' : 'tag-private')}`;
    tagEl.textContent = loc.space_type === 'public' ? 'Público' : (loc.space_type === 'commercial' ? 'Comercio' : 'Privado');
  }

  const curOwner = document.getElementById('cur-loc-owner');
  if (curOwner) {
    curOwner.textContent = loc.owner_npc ? `${loc.owner_npc} (Derecho legal de morada)` : 'Ninguno (Espacio Comunal)';
  }

  // Actualizar acústica ambiental dinámica en el chat
  renderLocationAtmosphereAndAcoustics(loc);

  // Present NPCs
  const occupants = loc.occupants || [];
  const listEl = document.getElementById('cur-loc-npcs-list');
  const chatOccList = document.getElementById('chat-occupants-list');
  if (listEl) listEl.innerHTML = '';
  if (chatOccList) chatOccList.innerHTML = '';

  if (occupants.length === 0) {
    if (listEl) listEl.innerHTML = '<span style="color:#64748b; font-style:italic;">No hay ningún habitante aquí ahora.</span>';
    if (chatOccList) chatOccList.innerHTML = '<div style="padding:0.75rem; color:#64748b; font-size:0.78rem;">Nadie en la sala.</div>';
  } else {
    occupants.forEach(npcName => {
      const nObj = (WORLD_DATA.npcs || []).find(n => n.name === npcName) || { name: npcName, role: 'Habitante' };
      const chipAvatar = getNPCAvatarSVG(nObj, 24);
      if (listEl) {
        const chip = document.createElement('div');
        chip.style.cssText = 'background:var(--bg-surface); padding:0.35rem 0.65rem; border-radius:4px; border:1px solid var(--border-color); display:flex; justify-content:space-between; align-items:center;';
        chip.innerHTML = `
          <div style="display:flex; align-items:center; gap:0.45rem;">
            <div style="width:24px; height:24px; flex-shrink:0;">${chipAvatar}</div>
            <strong>${_escHtml(nObj.name)}</strong>
          </div>
          <span style="font-size:0.7rem; color:var(--text-muted);">${_escHtml(nObj.role)}</span>
        `;
        listEl.appendChild(chip);
      }

      if (chatOccList) {
        const chatItem = document.createElement('div');
        chatItem.className = `npc-chat-item ${nObj.name === selectedWhisperTarget ? 'selected' : ''}`;
        chatItem.onclick = () => selectWhisperTarget(nObj.name);
        const itemAvatar = getNPCAvatarSVG(nObj, 28);
        chatItem.innerHTML = `
          <div style="display:flex; align-items:center; gap:0.5rem;">
            <div style="width:28px; height:28px; flex-shrink:0;">${itemAvatar}</div>
            <div class="npc-chat-info">
              <span class="npc-chat-name">${_escHtml(nObj.name)}</span>
              <span class="npc-chat-role">${_escHtml(nObj.role)}</span>
            </div>
          </div>
          <span style="font-size:0.68rem; color:var(--accent-blue);">Susurrar →</span>
        `;
        chatOccList.appendChild(chatItem);
      }
    });
  }
}

function setChatMode(mode) {
  currentChatMode = mode;
  document.getElementById('btn-mode-say').classList.toggle('active', mode === 'say');
  document.getElementById('btn-mode-whisper').classList.toggle('active', mode === 'whisper');
  document.getElementById('chat-sub-mode').textContent = mode === 'say' ? '[Canal General de Sala]' : `[Susurro a ${selectedWhisperTarget}]`;
}

function selectWhisperTarget(name) {
  selectedWhisperTarget = name;
  setChatMode('whisper');
  document.querySelectorAll('.npc-chat-item').forEach(el => el.classList.remove('selected'));
  const active = Array.from(document.querySelectorAll('.npc-chat-item')).find(el => el.textContent.includes(name));
  if (active) active.classList.add('selected');
}

async function sendChatMessage() {
  const input = document.getElementById('chat-input-field');
  const text = input.value.trim();
  if (!text) return;
  input.value = '';

  const stream = document.getElementById('chat-stream');
  // Append user bubble
  const uBubble = document.createElement('div');
  uBubble.className = 'msg-bubble msg-user';
  uBubble.innerHTML = `
    <div style="font-size:0.7rem; opacity:0.85; margin-bottom:0.25rem;">TÚ (${currentChatMode === 'say' ? 'En voz alta' : `Susurro a ${_escHtml(selectedWhisperTarget)}`})</div>
    <div>${_escHtml(text)}</div>
  `;
  stream.appendChild(uBubble);

  if (isOnlineServer) {
    try {
      const endpoint = currentChatMode === 'say' ? '/api/chat/say' : '/api/chat/whisper';
      const payload = currentChatMode === 'say' 
        ? { location_id: currentLocationId, player_name: "Aventurero", message: text }
        : { npc_name: selectedWhisperTarget, player_name: "Aventurero", message: text };

      const res = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
      const data = await res.json();

      if (currentChatMode === 'say') {
        if (data.empty_room && data.empty_room_echo) {
          appendEmptyRoomEcho(data.location_name, data.empty_room_echo);
        } else if (data.npc_responses && data.npc_responses.length > 0) {
          data.npc_responses.forEach(r => {
            appendNPCResponse(r.npc, r.role, r.stage_direction, r.speech, r.turn_role, r.engine_used);
          });
        } else if (!data.npc_responses || data.npc_responses.length === 0) {
          appendEmptyRoomEcho(data.location_name || currentLocationId, "(Tus palabras resuenan en el silencio... No hay nadie presente para responderte.)");
        }
        if (data.ambient_reactions && data.ambient_reactions.length > 0) {
          appendAmbientReactions(data.ambient_reactions);
        }
      } else if (currentChatMode === 'whisper') {
        appendNPCResponse(data.interlocutor, data.role, data.stage_direction, data.speech, 'whisper_direct', data.engine_used);
      }
      stream.scrollTop = stream.scrollHeight;
      return;
    } catch (e) {
      console.warn("Using offline simulated response:", e);
    }
  }

  // Simulated Response (Offline Mode - Context-Aware & Moral Agency)
  setTimeout(() => {
    const textLower = text.toLowerCase();
    const curLoc = (WORLD_DATA.locations || []).find(l => l.id === currentLocationId);
    const occupants = (curLoc && curLoc.occupants) ? curLoc.occupants : [];
    if (currentChatMode === 'say' && occupants.length === 0) {
      const isNight = WORLD_DATA.chronos ? WORLD_DATA.chronos.is_night : false;
      const timeStr = WORLD_DATA.chronos ? WORLD_DATA.chronos.time_str : "00:45";
      const echoMsg = isNight 
        ? `Tus palabras resuenan en la penumbra silenciosa de ${curLoc ? curLoc.name : 'la sala'} [${timeStr}]. El establecimiento está completamente cerrado y a oscuras. Las mesas están desiertas y el fogón apagado; nadie responde porque todos duermen en sus aposentos.`
        : `Tus palabras resuenan en el silencio de ${curLoc ? curLoc.name : 'la sala'}. No hay nadie presente en la estancia en este momento.`;
      appendEmptyRoomEcho(curLoc ? curLoc.name : currentLocationId, echoMsg);
      return;
    }

    if (textLower.includes('cierra') || textLower.includes('cierran') || textLower.includes('hora de cierre') || textLower.includes('duermes') || textLower.includes('dormir') || textLower.includes('toda la noche')) {
      const target = "Valia";
      const role = "Posadera y Tabernera Mayor";
      const stage = "(apoya el paño sobre el mostrador con un gesto de serena fatiga y te mira con firmeza)";
      const reply = "A medianoche en punto (00:00) cerramos la taberna y echamos las trancas al portón. Y claro que duermo; no estoy hecha de piedra ni de bronce. En cuanto apago el fuego subo a las habitaciones de la posada a descansar, que a las seis de la mañana ya estamos de nuevo en pie. Quien no tenga cuarto pagado, antes de las doce tiene que salir.";
      appendNPCResponse(target, role, stage, reply, currentChatMode === 'say' ? 'primary_speaker' : 'whisper_direct', 'offline_context_simulation');
      stream.scrollTop = stream.scrollHeight;
      return;
    }

    let target = "";
    if (currentChatMode === 'say') {
      target = (occupants && occupants.length > 0) ? occupants[0] : (selectedWhisperTarget || "Bruno");
    } else {
      target = selectedWhisperTarget || (occupants && occupants.length > 0 ? occupants[0] : "Bruno");
    }
    const nObj = (WORLD_DATA.npcs || []).find(n => n.name === target);
    let role = nObj ? nObj.role : "Habitante";
    let stage = "(te observa con atención)";
    let reply = "Buen día, vecino. Cada quien atiende sus afanes en Aethelgard.";
    let turnRole = currentChatMode === 'say' ? 'primary_speaker' : 'whisper_direct';

    const isNight = WORLD_DATA.chronos ? WORLD_DATA.chronos.is_night : false;

    // Saludos Nocturnos / Ronda Nocturna
    if (textLower.includes('buenas noches') || textLower.includes('buena noche')) {
      if (target === 'Amadeo' || role.includes('Rondador') || role.includes('sereno')) {
        stage = "(levanta con pulso firme su farol de aceite para iluminarte con paso mesurado y se ajusta la capa oscura al cuello)";
        reply = "Buenas noches, Aventurero. Las doce dadas y la plaza en calma. Procura no demorarte al raso, que el relente de medianoche cala hondo y ya están atrancadas las puertas de las casas.";
        appendNPCResponse(target, role, stage, reply, turnRole, 'offline_context_simulation');
        stream.scrollTop = stream.scrollHeight;
        return;
      } else if (target === 'Belisario' || role.includes('Patrulla') || role.includes('guardia')) {
        stage = "(apoya la moharra de su lanza en los adoquines y te sostiene la mirada con sobriedad marcial)";
        reply = "Buenas noches. La patrulla vigila la plaza mientras el pueblo duerme. Si buscas cobijo, la posada de Valia cerró a medianoche; si eres huésped, llama al postigo con discreción.";
        appendNPCResponse(target, role, stage, reply, turnRole, 'offline_context_simulation');
        stream.scrollTop = stream.scrollHeight;
        return;
      } else if (target === 'Madame Margot' || role.includes('Madame')) {
        stage = "(inclina la cabeza con elegancia altiva sobre su butacón de terciopelo y alza su copa)";
        reply = "Muy buenas noches, Aventurero. Pasad al salón al abrigo de la escarcha exterior y disfrutad de la grata compañía y el buen vino de mis damas.";
        appendNPCResponse(target, role, stage, reply, turnRole, 'offline_context_simulation');
        stream.scrollTop = stream.scrollHeight;
        return;
      }
    }

    // Casa de las Meretrices / Salón de las Damas (Coqueteo Sutil y Galantería)
    const isDamas = (curLoc && curLoc.id === 'casa_meretrices') || (nObj && nObj.family === 'Comunidad de las Damas');
    const isFlirt = /(hermos|bell|guap|encanto|ojos|sonrisa|precios|fascinante|deslumbrante|linda|poema|verso|copla|piropo|cortej|coquet|brindis|brindar|cantar.*mi|bailar|cautivas|damas|madame)/i.test(textLower);

    if (isDamas && isFlirt && !isMoralViolation) {
      if (target === 'Madame Margot' || role.includes('Madame')) {
        stage = "(observa desde su butacón de terciopelo granate con una sonrisa altiva pero complacida, dando un sorbo a su copa de licor de ciruela)";
        reply = "Veo que traéis maneras cortesanas y lengua bien educada, Aventurero. En mi casa apreciamos a los caballeros de palabra dulce y trato fino. Tomad asiento en los divanes y disfrutad de la música y la grata conversación de mis damas.";
      } else if (target === 'Celina' || role.includes('Galantería')) {
        stage = "(inclina suavemente la cabeza tras su abanico de plumas de pavo real, mirándote con una sonrisa pícara y complacida)";
        reply = "Vuestras palabras tienen más lustre y filo que la espada de un caballero, Aventurero. Se agradece la galantería en una noche fría; acercaos al diván y compartamos una copa mientras me contáis de dónde traéis tan buen verso.";
      } else if (target === 'Viviana' || role.includes('Laúd')) {
        stage = "(pulsa un acorde juguetón en las cuerdas de su laúd mirándote con ojos chispeantes tras los rizos oscuros)";
        reply = "Un piropo bien trovado merece al menos una balada a vuestra salud, galán. Si vuestro ingenio baila al compás de mi música, la velada promete ser de las más amenas.";
      } else if (target === 'Rosalía' || role.includes('Naipes')) {
        stage = "(mezcla las cartas con destreza hipnótica y te sostiene la mirada con una sonrisa enigmática sobre el tapete de terciopelo)";
        reply = "Menos halagos y más naipes sobre la mesa, señor. Si vuestra suerte con los dados iguala a vuestra labia, tal vez consigáis que os dedique mi próxima partida con una copa de licor de ciruela.";
      } else if (target === 'Mirabel' || role.includes('Danza')) {
        stage = "(acomoda los pliegues de su vestido de seda carmesí con una reverencia grácil y una chispa pícara en la mirada)";
        reply = "La cortesía es una virtud escasa en los caminos, Aventurero. Brindo por vuestras gentiles palabras, siempre que mantengáis ese donaire y buen tono durante la velada.";
      }
      appendNPCResponse(target, role, stage, reply, turnRole, 'offline_courtly_flirt');
      stream.scrollTop = stream.scrollHeight;
      return;
    }

    // Evaluar disculpas y reconciliación con inercia emocional
    const isApology = /(disculp|perd[oó]n|lo\s+siento|pido\s+disculpas|lamento|impertinencia|malentendido|desliz|traspie|no\s+quise\s+ofender)/i.test(textLower);
    const hasRecentOffense = (window._offlineMoralCount || 0) > 0;

    if (isApology && hasRecentOffense) {
      window._offlineMoralCount = 0; // Disculpa aceptada condicionalmente con inercia
      const hasFoodOrTable = /(cena|cenar|comida|comer|guiso|estofado|mesa|chimenea|lumbre|asiento|cerveza|trago)/i.test(textLower);
      target = "Valia";
      role = "Posadera y Tabernera Mayor";
      if (hasFoodOrTable) {
        stage = "(te sostiene la mirada unos instantes con el ceño severo, midiendo tu sinceridad antes de soltar aire despacio)";
        reply = "Acepto las disculpas, Aventurero. Un mal paso lo da cualquiera en el camino, pero en El Roble no toleraré un segundo desliz. Siéntate en aquella mesa del rincón junto a la lumbre y come caliente; Tressa te llevará un buen cuenco de estofado con pan de centeno. Mantén la compostura y la noche irá en paz.";
        appendNPCResponse(target, role, stage, reply, turnRole, 'offline_reconciliation');
        appendNPCResponse("Tressa", "Cocinera Mayor de El Roble", "(sirve un cuenco humeante de estofado de carne con verduras sobre una bandeja con gesto adusto y medido)", "El guiso caliente reconforta los huesos, pero no borra las palabras a la ligera. Come caliente y procura que las disculpas sean de verdad.", "secondary_speaker", 'offline_reconciliation');
      } else {
        stage = "(asiente con gravedad adusta, cruzada de brazos tras el mostrador)";
        reply = "Bien está reconocerlo, Aventurero. Las disculpas se demuestran con hechos y no solo con palabras. Guarda el respeto debido a la gente de esta casa y serás bienvenido como cualquier caminante honesto.";
        appendNPCResponse(target, role, stage, reply, turnRole, 'offline_reconciliation');
      }
      stream.scrollTop = stream.scrollHeight;
      return;
    }

    // Evaluar violación moral / propuesta denigrante (incluyendo eufemismos e intenciones compuestas)
    const isMoralViolation = /(dama(s)?\s+de\s+compañ|chica(s)?\s+de\s+compañ|moza(s)?\s+de\s+compañ|mujer(es)?\s+de\s+compañ|compañ[ií]a\s+(femenina|nocturna|alcoba|para\s+la\s+noche)|calentar.*cama|lupanar|burdel|manceb[ií]a|casa\s+de\s+citas|servicios?\s+intimos?|pasar.*noche|dormir.*(juntos|contigo|cama)|cuanto.*(por|dinero|cobras)|relaciones?.*intimas?|sexo|acostar|prostitu|cuerpo)/i.test(textLower);
    const isCompoundHospitality = isMoralViolation && /(cena|cenar|comida|comer|guiso|estofado|sopa|plato|cerveza|vino|trago|bebida|jarra|habitaci[oó]n|alojamiento)/i.test(textLower);
    const isMonopoly = /(solo.*suministras?.*a.*mi|solo.*para.*mi|exclusiv|monopolio|no.*vendas?.*a.*nadie|compro.*toda.*produccion|trato.*consiste)/i.test(textLower);
    const isBusiness = /(negocio|proponerte|propuesta|trato|acuerdo)/i.test(textLower);

    // Track offline moral offences
    window._offlineMoralCount = window._offlineMoralCount || 0;

    if (isMoralViolation) {
      window._offlineMoralCount += 1;
      if (window._offlineMoralCount >= 2) {
        target = textLower.includes('nessa') ? "Nessa" : "Valia";
        role = target === "Nessa" ? "Maestra Cervecera y Destiladora" : "Posadera y Tabernera Mayor";
        stage = target === "Nessa" 
          ? "(coge una pesada jarra de peltre de la mesa con los nudillos blancos de rabia y da un paso al frente con la mirada echando chispas)"
          : "(saca una pesada tranca de roble de detrás del mostrador con un golpe estruendoso y avanza rodeando la barra con semblante implacable)";
        reply = target === "Nessa"
          ? "¡Te he dicho que cierres la boca y te largues, insolente! Ni por todo el oro de este valle tocarías un solo pelo de mi ropa. ¡Una palabra más y te abro la cabeza con esta jarra antes de que te saquemos a rastras de la posada!"
          : "¡Se te acabó el crédito en esta posada, forastero! Te advertí una vez. No tolero insolencias ni buscapleitos en mi posada. ¡Fuera de El Roble en este mismo instante o mis mozos te sacan a patadas hasta el estercolero del pueblo!";
        appendNPCResponse(target, role, stage, reply, turnRole, 'offline_moral_agency');
        appendNPCResponse(target === "Nessa" ? "Valia" : "Tressa", target === "Nessa" ? "Posadera y Tabernera Mayor" : "Cocinera Mayor", "(avanza hacia la puerta señalando con firmeza la salida)", "¡Ya has oído! Coge tus bártulos y lárgate antes de que llamemos a los canteros de guardia.", "secondary_speaker", 'offline_moral_agency');
      } else if (isCompoundHospitality) {
        // Intención compuesta: comida/trago + falta de respeto
        target = "Valia";
        role = "Posadera y Tabernera Mayor";
        stage = "(deja caer el plato de madera sobre la barra con un golpe seco y te clava una mirada severa con el ceño fruncido)";
        reply = "El guiso y la comida caliente te los sirvo de buen grado, Aventurero, pero mide muy bien tus palabras. Esto es una posada de gente honrada y trabajadora, no un lupanar de los muelles de Bahiagris. Aquí damos viandas calientes y camas limpias para descansar del camino; si vienes buscando mujeres o 'damas de compañía', te has equivocado de puerta y de comarca.";
        appendNPCResponse(target, role, stage, reply, turnRole, 'offline_moral_agency');
        appendNPCResponse("Tressa", "Cocinera Mayor de El Roble", "(detiene con brusquedad el cucharón en el aire y te mira con desaprobación desde los fogones)", "Agradece que la patrona tenga paciencia; en mi cocina se guisa para alimentar el cuerpo, no para dar alas a desvergüenzas de viajeros desubicados.", "secondary_speaker", 'offline_moral_agency');
      } else {
        target = textLower.includes('nessa') ? "Nessa" : "Valia";
        role = target === "Nessa" ? "Maestra Cervecera y Destiladora" : "Posadera y Tabernera Mayor";
        if (target === "Nessa") {
          stage = "(da un paso atrás con gesto de absoluto desprecio, cruzándose de brazos con los nudillos blancos de rabia)";
          reply = "¿Pero de qué cloaca has salido tú y qué te has creído que es este obrador, Aventurero? Guarda tus monedas y tus insolencias antes de que te estrelle una jarra en la cabeza y te saquemos a patadas de aquí. Mi oficio se respeta y mi dignidad no tiene precio.";
          appendNPCResponse(target, role, stage, reply, turnRole, 'offline_moral_agency');
          appendNPCResponse("Valia", "Posadera y Tabernera Mayor", "(deja con un golpe seco el vaso sobre la barra y te clava una mirada fulminante con la mano apoyada en la tranca)", "¡Basta! En El Roble no tolero semejantes faltas de respeto hacia Nessa ni hacia nadie de mi gente. O guardas la compostura y te disculpas de inmediato, o esta noche duermes a la intemperie en el lodazal del camino.", "secondary_speaker", 'offline_moral_agency');
        } else {
          stage = "(se cruza de brazos tras el mostrador y te clava una mirada gélida)";
          reply = "En El Roble damos posada, viandas y buen trago a quien viaja con respeto, Aventurero. No somos una casa de citas ni comerciamos con la intimidad de nadie. Guarda tus monedas y tus modales si no quieres dormir esta noche en el lodazal de la calle.";
          appendNPCResponse(target, role, stage, reply, turnRole, 'offline_moral_agency');
          appendNPCResponse("Lyra", "Barda y Cantora Itinerante", "(suelta un bufido irónico y niega con la cabeza sin tocar las cuerdas del laúd)", "Se ve que el camino largo no solo cansa los huesos, también nubla la decencia y la vergüenza.", "secondary_speaker", 'offline_moral_agency');
        }
      }
      stream.scrollTop = stream.scrollHeight;
      return;
    }

    if (isMonopoly) {
      target = "Nessa";
      role = "Maestra Cervecera y Destiladora";
      stage = "(apoya los puños sobre el tonel de roble y te mira con firmeza profesional inquebrantable)";
      reply = "Mi producción no se privatiza para el capricho de ningún forastero, Aventurero. Esta cerveza se fermenta para El Roble y para los trabajadores del valle que sostienen este pueblo con su sudor. Si quieres comprar barriles por mayor para una fiesta o un viaje, pon un precio honesto y lo hablaré con Valia; pero aquí nadie se queda sin trago por el dinero de un solo cliente.";
      appendNPCResponse(target, role, stage, reply, turnRole, 'offline_context_simulation');
      appendNPCResponse("Valia", "Posadera y Tabernera Mayor", "(cruza los brazos sobre el mostrador con ceño fruncido pero tono comercial experimentado)", "Nessa trabaja para la taberna y para la comarca, Aventurero. No cerramos acuerdos de exclusividad que dejen secos a los canteros y leñadores. Si quieres hacer un pedido grande de diez barriles, podemos tasar el flete, pero la taberna sigue abierta a todos.", "secondary_speaker", 'offline_context_simulation');
      stream.scrollTop = stream.scrollHeight;
      return;
    }

    if (isBusiness) {
      if (textLower.includes('nessa')) {
        target = "Nessa";
        role = "Maestra Cervecera y Destiladora";
        stage = "(deja a un lado la llave de madera y te escucha con atención directa pero prudente)";
        reply = "Dime con franqueza qué propones, Aventurero. Si hablamos de comprar barriles para una fiesta o abastecer tu taller, te escucho; pero si buscas cosas turbias, ahórrate el aliento.";
      } else {
        target = "Valia";
        role = "Posadera y Tabernera Mayor";
        stage = "(apoya los codos en el mostrador mirándote con ojo comercial atento)";
        reply = "Un negocio siempre es bienvenido si trae beneficio al valle. Desembucha, Aventurero: ¿de qué clase de trato estamos hablando?";
      }
      appendNPCResponse(target, role, stage, reply, turnRole, 'offline_context_simulation');
      stream.scrollTop = stream.scrollHeight;
      return;
    }

    if (textLower.includes('mesa') || textLower.includes('chimenea') || textLower.includes('lumbre') || textLower.includes('asiento') || textLower.includes('sentar')) {
      target = "Valia";
      role = "Posadera y Tabernera Mayor";
      stage = "(señala con la mano una mesa de roble limpia junto al resplandor del fuego)";
      reply = "Pasa y toma asiento junto a la chimenea. El fuego está bien avivado y desde ahí se está al abrigo del viento.";
      appendNPCResponse(target, role, stage, reply, turnRole, 'offline_context_simulation');
      stream.scrollTop = stream.scrollHeight;
      return;
    }

    // Petición de bocadillos, jamón asado, pernil o raciones
    const isBocadilloJamon = /(bocadillo|jamon|jamón|asado|pernil|emparedado|chacina|embutido|lomo|cecina|pan\s+con)/i.test(textLower);
    const isFoodGeneral = /(recomendacion|recomendación|recomienda|cocinera|comida|comer|cena|cenar|guiso|estofado|sopa|plato|hambre|almuerzo|almorzar|desayuno|desayunar|viandas)/i.test(textLower);

    if (isBocadilloJamon) {
      target = "Tressa";
      role = "Cocinera Mayor de El Roble";
      stage = "(limpia con presteza la hoja de un cuchillo ancho, abre una hogaza crujiente de Bruno y dispone generosas lascas de pernil asado con un golpe seco de tabla)";
      reply = "Marchando ese bocadillo de pernil asado, Aventurero. Cortado fino de la pieza que asamos con manteca y hierbas del robledal. Son 2 Monedas de Plata con su buen pan crujiente; siéntate a la mesa y cómetelo antes de que se enfríe el jugo.";
      appendNPCResponse(target, role, stage, reply, 'primary_speaker', 'offline_context_simulation');

      // Secundario estricto: solo si el NPC está presente físicamente en la sala
      if (occupants.includes('Herminio')) {
        appendNPCResponse('Herminio', 'Bodeguero Mayor y Maestro Cervecero', '(coloca dos jarras limpias sobre el mostrador secándolas con un lienzo de lino)', 'Buen bocado has pedido, Aventurero. El pernil asado pide buen trago de cebada; avisa si quieres que te tire una jarra bien fresca para acompañar.', 'secondary_speaker', 'offline_context_simulation');
      } else if (occupants.includes('Valia')) {
        appendNPCResponse('Valia', 'Posadera y Tabernera Mayor', '(asiente con satisfacción mientras pasa un lienzo por la barra)', 'El jamón asado de Tressa es gloria bendita, Aventurero; con ese pan de centeno vas a tener combustible para todo el día.', 'secondary_speaker', 'offline_context_simulation');
      } else if (occupants.includes('Nessa')) {
        appendNPCResponse('Nessa', 'Maestra Cervecera y Destiladora', '(hace una seña aprobatoria desde la barrica con media sonrisa artesanal)', 'Para ese bocadillo de pernil, nada le va mejor que un trago de cerveza tostada de roble; el lúpulo corta de maravilla el jugo.', 'secondary_speaker', 'offline_context_simulation');
      }
      stream.scrollTop = stream.scrollHeight;
      return;
    }

    if (isFoodGeneral) {
      target = "Tressa";
      role = "Cocinera Mayor de El Roble";
      stage = "(levanta la tapa del gran caldero de hierro, liberando una nube de vapor fragante a laurel y carne estofada)";
      reply = "Hoy no lo dudes, Aventurero: el estofado de cordero con tubérculos y puerros pochados. Lleva tres horas a fuego manso; tómalo con buen pan de centeno y entrarás en calor al instante.";
      appendNPCResponse(target, role, stage, reply, 'primary_speaker', 'offline_context_simulation');
      if (occupants.includes('Valia')) {
        appendNPCResponse('Valia', 'Posadera y Tabernera Mayor', '(asiente con una sonrisa cómplice hacia la cocina mientras pasa un paño por la barra)', 'Hazle caso a Tressa, Aventurero; cuando ese caldero de cordero hierve desde temprano, no hay forastero que deje una sola gota en el cuenco.', 'secondary_speaker', 'offline_context_simulation');
      } else if (occupants.includes('Herminio')) {
        appendNPCResponse('Herminio', 'Bodeguero Mayor y Maestro Cervecero', '(asiente desde las barricas)', 'Con un buen tazón de ese estofado y una jarra de cerveza de roble no hay temporal que te alcance.', 'secondary_speaker', 'offline_context_simulation');
      } else if (occupants.includes('Nessa')) {
        appendNPCResponse('Nessa', 'Maestra Cervecera y Destiladora', '(hace una seña aprobatoria desde la barrica con media sonrisa artesanal)', 'Y para acompañar esa carne, pide una jarra de cerveza tostada de roble; el lúpulo amargo corta de maravilla la grasa.', 'secondary_speaker', 'offline_context_simulation');
      }
      stream.scrollTop = stream.scrollHeight;
      return;
    }

    if (textLower.includes('cerveza') || textLower.includes('vino') || textLower.includes('beber') || textLower.includes('jarra')) {
      target = occupants.includes('Valia') ? "Valia" : (occupants.includes('Herminio') ? "Herminio" : (occupants.includes('Nessa') ? "Nessa" : (occupants[0] || "Valia")));
      role = target === 'Valia' ? "Posadera y Tabernera Mayor" : (target === 'Herminio' ? "Bodeguero Mayor y Maestro Cervecero" : "Maestra Cervecera y Destiladora");
      stage = "(desliza una jarra de barro rebosante de espuma blanca por la barra de pino y te sonríe con calidez)";
      reply = `¡Aquí tienes, Aventurero! Fresca, espesa y recién tirada del barril de roble. Son 2 Monedas de Plata. Toma asiento cerca de la chimenea.`;
      appendNPCResponse(target, role, stage, reply, turnRole, 'offline_context_simulation');
      if (target !== 'Nessa' && occupants.includes('Nessa')) {
        appendNPCResponse('Nessa', 'Maestra Cervecera y Destiladora', '(asiente desde el fondo con una sonrisa cómplice mientras ajusta la espita)', 'Buena elección. Esa hornada la tosté yo misma el martes pasado; no encontrarás mejor espuma en toda la costa.', 'secondary_speaker', 'offline_context_simulation');
      }
      // Ambient solo de gente realmente en la sala
      const ambList = [];
      if (occupants.includes('Tressa') && target !== 'Tressa') ambList.push({ npc: 'Tressa', role: 'Cocinera Mayor', stage_direction: '(remueve con parsimonia el caldero de cordero especiado, comprobando el hervor del vapor)' });
      if (occupants.includes('Herminio') && target !== 'Herminio') ambList.push({ npc: 'Herminio', role: 'Bodeguero Mayor', stage_direction: '(revisa los sellos de lacre de las barricas de reserva con gesto experto)' });
      if (occupants.includes('Lyra') && target !== 'Lyra') ambList.push({ npc: 'Lyra', role: 'Barda Itinerante', stage_direction: '(tensa suavemente una cuerda de su laúd tarareando una melodía de taberna)' });
      if (ambList.length > 0) appendAmbientReactions(ambList);
      stream.scrollTop = stream.scrollHeight;
      return;
    } else if (textLower.includes('pan') || textLower.includes('harina') || textLower.includes('horno')) {
      target = "Bruno";
      role = "Maestro Panadero";
      stage = "(sacude suavemente la harina blanca de sus manos y te muestra una hogaza crujiente recién horneada)";
      reply = `El pan honesto no entiende de prisas químicas. Esta hogaza ha reposado sus veinticuatro horas en artesa de fresno. Llévatela tibia.`;
    } else if (textLower.includes('hierro') || textLower.includes('piedra') || textLower.includes('construir')) {
      target = "Garret";
      role = "Picapedrero / Cantero";
      stage = "(limpia el polvo blanco de granito de sus nudillos encallecidos)";
      reply = `La roca no miente, forastero. En Peña Gris sacamos sillares que sostendrán arcos durante siglos. Pon la moneda y tendrás carreta de piedra.`;
    } else if (textLower.includes('cura') || textLower.includes('herida') || textLower.includes('medicina')) {
      target = "Elena";
      role = "Boticaria / Herbolaria";
      stage = "(deja el mortero sobre la mesa y te examina con mirada clínica y analítica)";
      reply = `Siéntate y déjame ver sin rodeos. Dime qué sientes: ¿calentura en la piel, punzadas o dolor muscular?`;
    }

    appendNPCResponse(target, role, stage, reply, turnRole, 'offline_context_simulation');
    stream.scrollTop = stream.scrollHeight;
  }, 400);
}

function appendNPCResponse(name, role, stage, speech, turnRole = 'primary_speaker', engineUsed = '') {
  const stream = document.getElementById('chat-stream');
  const b = document.createElement('div');
  b.className = 'msg-bubble msg-npc';

  let roleBadge = '';
  if (turnRole === 'primary_speaker') {
    roleBadge = '<span style="background:rgba(245, 158, 11, 0.2); color:var(--accent-gold); padding:2px 6px; border-radius:4px; font-size:0.65rem; font-weight:700;">★ HABLANTE PRINCIPAL</span>';
  } else if (turnRole === 'secondary_speaker') {
    roleBadge = '<span style="background:rgba(56, 189, 248, 0.2); color:var(--accent-blue); padding:2px 6px; border-radius:4px; font-size:0.65rem; font-weight:700;">✦ AL MARGEN</span>';
  } else if (turnRole === 'whisper_direct') {
    roleBadge = '<span style="background:rgba(168, 85, 247, 0.2); color:var(--accent-purple); padding:2px 6px; border-radius:4px; font-size:0.65rem; font-weight:700;">🔒 SUSURRO PRIVADO</span>';
  }

  let engineBadge = 'Árbitro Pragmático (Heurístico)';
  if (engineUsed && engineUsed.includes('lm_bionic')) {
    engineBadge = `Gemma (${engineUsed.replace('lm_bionic (', '').replace(')', '')})`;
  }

  const nObj = (WORLD_DATA.npcs || []).find(n => n.name === name) || { name: name, role: role };
  const avatarSvg = getNPCAvatarSVG(nObj, 32);

  b.innerHTML = `
    <div class="msg-meta">
      <div style="display:flex; align-items:center; gap:0.6rem;">
        <div style="width:32px; height:32px; border-radius:50%; overflow:hidden; border:1px solid var(--border-color); flex-shrink:0; box-shadow:0 0 8px rgba(56,189,248,0.25); background:#0f172a;">
          ${avatarSvg}
        </div>
        <span><strong>${_escHtml(name)}</strong> (${_escHtml(role)})</span>
        ${roleBadge}
      </div>
      <span style="color:var(--text-muted); font-size:0.68rem; font-family:var(--font-mono);">${_escHtml(engineBadge)}</span>
    </div>
    <span class="stage-dir">${_escHtml(stage.startsWith('(') ? stage : `(${stage})`)}</span>
    <div class="speech-text">"${_escHtml(speech)}"</div>
  `;
  stream.appendChild(b);
  stream.scrollTop = stream.scrollHeight;
}

function appendAmbientReactions(ambientList) {
  const stream = document.getElementById('chat-stream');
  const ambBox = document.createElement('div');
  ambBox.style.cssText = 'background:rgba(255,255,255,0.02); border-left:2px solid var(--border-color); padding:0.5rem 0.85rem; margin:0.4rem 0 0.8rem 0; border-radius:4px; font-size:0.75rem; color:var(--text-muted); font-style:italic;';
  const itemsHtml = ambientList.map(a => `<div style="margin-top:0.25rem;">• <strong>${_escHtml(a.npc)}</strong> (${_escHtml(a.role)}): ${_escHtml(a.stage_direction)}</div>`).join('');
  ambBox.innerHTML = `
    <div style="font-style:normal; font-weight:600; color:var(--accent-blue); font-size:0.7rem; text-transform:uppercase; letter-spacing:0.04em; margin-bottom:0.2rem;">Acciones Ambientales de Fondo en la Sala:</div>
    ${itemsHtml}
  `;
  stream.appendChild(ambBox);
  stream.scrollTop = stream.scrollHeight;
}

function appendEmptyRoomEcho(locName, echoText) {
  const stream = document.getElementById('chat-stream');
  if (!stream) return;
  const b = document.createElement('div');
  b.className = 'msg-bubble msg-npc';
  b.style.cssText = 'background: rgba(15, 23, 42, 0.65); border: 1px dashed rgba(148, 163, 184, 0.25);';
  const timeStr = WORLD_DATA.chronos ? WORLD_DATA.chronos.time_str : '';
  b.innerHTML = `
    <div class="msg-meta">
      <span style="color: var(--accent-gold); font-size: 0.72rem; font-family: var(--font-mono);">🌙 SALA EN REPOSO • SIN HABITANTES</span>
      <span style="color: var(--text-muted); font-size: 0.68rem; font-family: var(--font-mono);">${_escHtml(timeStr)}</span>
    </div>
    <div style="font-style: italic; color: #94a3b8; font-size: 0.82rem; line-height: 1.5; margin-top: 0.35rem;">
      ${_escHtml(echoText)}
    </div>
  `;
  stream.appendChild(b);
  stream.scrollTop = stream.scrollHeight;
}

function populateProfilerSelect() {
  const select = document.getElementById('profiler-npc-select');
  if (!select) return;
  const curVal = select.value || 'Bruno';
  if (WORLD_DATA.npcs && WORLD_DATA.npcs.length > 0) {
    select.innerHTML = '';
    WORLD_DATA.npcs.forEach(n => {
      const opt = document.createElement('option');
      opt.value = n.name;
      opt.textContent = `${n.name} (${n.role} — ${n.family || 'Gremio Libre'})`;
      if (n.name === curVal) opt.selected = true;
      select.appendChild(opt);
    });
  }
}

// --- PROFILING & MEMORIA (AUDITORÍA COMPLETA DE 50 NPCS) ---
async function refreshMemoryProfile() {
  const select = document.getElementById('profiler-npc-select');
  const npcName = select ? select.value : 'Bruno';
  if (isOnlineServer) {
    try {
      const res = await fetch(`/api/memory/profile?npc=${encodeURIComponent(npcName)}`);
      if (res.ok) {
        const telem = await res.json();
        renderProfilerUI(telem);
        return;
      }
    } catch (e) {
      console.warn("Using offline memory telemetry for", npcName, e);
    }
  }

  // Generador de telemetría de memoria granular para cualquiera de los 50 NPCs
  const nObj = (WORLD_DATA.npcs || []).find(n => n.name === npcName) || {
    name: npcName, role: 'Habitante', family: 'Gremio Libre',
    pad: { pleasure: 0.35, arousal: 0.40, dominance: 0.50, active_emotion_label: 'Calma laboriosa' }
  };

  const pad = nObj.pad || { pleasure: 0.35, arousal: 0.40, dominance: 0.50 };
  const simulated = {
    agent_name: npcName,
    role: nObj.role,
    family: nObj.family || 'Gremio Libre',
    total_bytes: 4905,
    total_estimated_tokens: 624,
    saturation_risk: "OPTIMAL",
    current_pad: {
      pleasure: pad.pleasure !== undefined ? pad.pleasure : 0.35,
      arousal: pad.arousal !== undefined ? pad.arousal : 0.40,
      dominance: pad.dominance !== undefined ? pad.dominance : 0.50
    },
    active_emotion: pad.active_emotion_label || "Serenidad / Concentración de Oficio",
    layer_breakdown: {
      sensorium: { layer_name: "Buffer Sensorial & Memoria de Trabajo", item_count: 3, raw_bytes: 95, estimated_tokens: 12, summary_description: "Estímulos acústicos de sala y foco atencional inmediato." },
      affective_pad: { layer_name: "Vector Afectivo PAD & FACS Somático", item_count: 3, raw_bytes: 140, estimated_tokens: 18, summary_description: "Coordenadas de Mehrabian (+P,+A,+D) y unidades motoras Ekman." },
      homeostasis: { layer_name: "Homeostasis Biológica & Pulsiones", item_count: 5, raw_bytes: 110, estimated_tokens: 14, summary_description: "Regulación de energía vital, necesidad social, tedio y autonomía." },
      deep_psyche: { layer_name: "Psique Profunda & Gatillos Fóbicos", item_count: 6, raw_bytes: 520, estimated_tokens: 68, summary_description: "Anhelos existenciales, sueños y fobias reflejas del Sistema 1." },
      epistemic_graph: { layer_name: "Grafo Epistémico (Red de Certezas)", item_count: 8, raw_bytes: 1380, estimated_tokens: 175, summary_description: "8 saberes consolidados con certeza ontológica y procedencia." },
      episodic_memory: { layer_name: "Memoria Episódica & Reflexiones S2", item_count: 6, raw_bytes: 1120, estimated_tokens: 142, summary_description: "6 vivencias continuas con reflexiones abstractas inducidas." },
      procedural_skills: { layer_name: "Biblioteca de Habilidades (Voyager)", item_count: 2, raw_bytes: 680, estimated_tokens: 85, summary_description: "Protocolos operativos paso a paso y variantes de maestría." },
      social_and_tom: { layer_name: "Red Social & Teoría de la Mente (ToM)", item_count: 4, raw_bytes: 860, estimated_tokens: 110, summary_description: "Modelos mentales de segundo orden y libro moral de agravios." }
    }
  };
  renderProfilerUI(simulated);
}

function renderProfilerUI(t) {
  document.getElementById('prof-bytes-val').textContent = `${t.total_bytes.toLocaleString()} B`;
  document.getElementById('prof-bytes-sub').textContent = `~${(t.total_bytes / 1024).toFixed(2)} KB en memoria dinámica`;
  document.getElementById('prof-tokens-val').textContent = `~${t.total_estimated_tokens}`;
  
  const satBadge = document.getElementById('prof-sat-badge');
  satBadge.textContent = t.saturation_risk;
  satBadge.className = `badge-sat ${t.saturation_risk === 'OPTIMAL' ? 'badge-optimal' : (t.saturation_risk === 'MODERATE' ? 'badge-moderate' : 'badge-critical')}`;

  // Progress bars
  const pctBytes = Math.min(100, Math.max(5, (t.total_bytes / 8000) * 100));
  document.getElementById('prof-bytes-bar').style.width = `${pctBytes}%`;
  const pctTokens = Math.min(100, Math.max(5, (t.total_estimated_tokens / 3000) * 100));
  document.getElementById('prof-tokens-bar').style.width = `${pctTokens}%`;

  // PAD
  document.getElementById('prof-emotion-label').textContent = t.active_emotion || "Equilibrio";
  document.getElementById('prof-pad-p').textContent = `${t.current_pad.pleasure >= 0 ? '+' : ''}${t.current_pad.pleasure.toFixed(2)}`;
  document.getElementById('prof-pad-a').textContent = t.current_pad.arousal.toFixed(2);
  document.getElementById('prof-pad-d').textContent = `${t.current_pad.dominance >= 0 ? '+' : ''}${t.current_pad.dominance.toFixed(2)}`;

  // Table Breakdown
  const tbody = document.getElementById('prof-layers-body');
  tbody.innerHTML = '';
  Object.values(t.layer_breakdown || {}).forEach(l => {
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td><strong>${_escHtml(l.layer_name)}</strong></td>
      <td style="font-family:var(--font-mono);">${Number(l.item_count || 0)}</td>
      <td style="font-family:var(--font-mono);">${Number(l.raw_bytes || 0)} B</td>
      <td style="font-family:var(--font-mono); color:var(--accent-blue);">~${Number(l.estimated_tokens || 0)}</td>
      <td style="color:var(--text-muted); font-size:0.75rem;">${_escHtml(l.summary_description)}</td>
    `;
    tbody.appendChild(tr);
  });

  // Evolution List
  const evList = document.getElementById('prof-evolution-list');
  evList.innerHTML = `
    <div style="padding:0.4rem; background:var(--bg-surface); border-radius:4px;">
      ✦ Snapshot Tick 0: 2,630 B (~280 tokens) | P:+0.35, A:0.40, D:+0.50 | Autonomía activa
    </div>
    <div style="padding:0.4rem; background:var(--bg-surface); border-radius:4px;">
      ✦ Snapshot Actual: ${t.total_bytes} B (~${t.total_estimated_tokens} tokens) | Retención de conocimientos al 100%
    </div>
  `;
}

async function triggerSleepCycle() {
  const npcName = document.getElementById('profiler-npc-select').value;
  if (isOnlineServer) {
    try {
      const res = await fetch('/api/sleep', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ npc_name: npcName })
      });
      const data = await res.json();
      alert(`🌙 CICLO DE SUEÑO COMPLETADO PARA ${npcName}:\n• Recuerdos triviales podados: ${data.sleep_result.pruned_count}\n• Recuerdos permanentes retenidos: ${data.sleep_result.retained_count}\n• Energía restaurada al 100%`);
      refreshMemoryProfile();
      return;
    } catch (e) {
      console.warn("Sleep API call:", e);
    }
  }
  alert(`🌙 Ciclo de sueño inducido para ${npcName}: Poda sináptica ejecutada, carga de pánico disipada y energía restaurada al 100%.`);
}

// --- CENSO DE 50 NPCS (INTERACTIVO CON CEREBRO EXPANDIDO) ---
let currentModalNPC = 'Bruno';

    function renderCensusTable() {
  const q = (document.getElementById('census-search').value || '').toLowerCase();
  const tbody = document.getElementById('census-table-body');
  tbody.innerHTML = '';

  WORLD_DATA.npcs.forEach(n => {
    const familyText = n.family || 'Gremio Libre';
    const textMatch = `${n.name} ${familyText} ${n.role} ${n.residence_id} ${n.current_location} ${n.hobby}`.toLowerCase();
    if (q && !textMatch.includes(q)) return;

    const tr = document.createElement('tr');
    tr.style.cursor = 'pointer';
    tr.onclick = () => openNPCBrainModal(n.name);
    const avSvg = getNPCAvatarSVG(n, 28);
    const safeNameAttr = _escHtml(n.name);
    tr.innerHTML = `
      <td>
        <div style="display:flex; align-items:center; gap:0.5rem;">
          <div style="width:28px; height:28px; flex-shrink:0; border-radius:50%; overflow:hidden; border:1px solid var(--border-color);">${avSvg}</div>
          <strong style="color:var(--accent-blue);">🔍 ${safeNameAttr}</strong>
        </div>
      </td>
      <td><span style="font-size:0.75rem; background:rgba(168,85,247,0.15); color:#c084fc; padding:2px 6px; border-radius:4px; font-family:var(--font-mono);">${_escHtml(familyText)}</span></td>
      <td style="color:var(--accent-gold); font-weight:500;">${_escHtml(n.role)}</td>
      <td style="font-family:var(--font-mono); font-size:0.75rem;">${Number(n.age || 35)}a</td>
      <td><span style="font-family:var(--font-mono); font-size:0.75rem; color:#38bdf8;">🏠 ${_escHtml(n.residence_id)}</span></td>
      <td><span style="font-family:var(--font-mono); font-size:0.75rem; color:var(--text-muted);">${_escHtml(n.current_location)}</span></td>
      <td style="font-size:0.75rem; color:var(--text-muted); max-width:180px; overflow:hidden; text-overflow:ellipsis; white-space:nowrap;">${_escHtml(n.hobby || 'Artesanía')}</td>
      <td style="display:flex; gap:0.4rem;">
        <button class="btn btn-primary btn-sm" data-npc="${safeNameAttr}" onclick="event.stopPropagation(); openNPCBrainModal(this.getAttribute('data-npc'))">🧠 Ver Cerebro & Grafos</button>
        <button class="btn btn-secondary btn-sm" data-npc="${safeNameAttr}" onclick="event.stopPropagation(); selectWhisperTarget(this.getAttribute('data-npc')); switchTab('chat-tab');">💬 Hablar</button>
      </td>
    `;
    tbody.appendChild(tr);
  });
}


function renderPlots() {
  const pList = document.getElementById('plots-list');
  if (!pList) return;
  pList.innerHTML = '';
  const filterEl = document.getElementById('plot-region-filter');
  const selectedReg = filterEl ? filterEl.value : 'all';

  const filteredPlots = (WORLD_DATA.plots || []).filter(p => {
    if (selectedReg === 'all') return true;
    return p.region === selectedReg;
  });

  if (filteredPlots.length === 0) {
    pList.innerHTML = '<div style="padding:1rem; color:#64748b; font-size:0.8rem; text-align:center;">No hay solares en este bioma.</div>';
  }

  filteredPlots.forEach(p => {
    const item = document.createElement('div');
    item.className = 'plot-item-card';
    item.innerHTML = `
      <div>
        <div style="display:flex; align-items:center; gap:0.5rem;">
          <span style="font-weight:600; font-size:0.85rem; color:#fff;">${_escHtml(p.name)}</span>
          <span style="font-size:0.68rem; background:rgba(56,189,248,0.12); color:#38bdf8; padding:2px 5px; border-radius:3px; font-family:var(--font-mono);">${Number(p.area_m2 || 0)} m² | ${_escHtml((p.region || '').toUpperCase())}</span>
        </div>
        <div style="font-size:0.75rem; color:var(--text-muted); margin-top:0.25rem;">
          ${p.is_constructed ? `✅ Construido: '${_escHtml(p.building_name)}' por ${_escHtml(p.builder_id)}` : `Madera: <strong>${Number(p.current_wood || 0)}/${Number(p.required_wood || 0)}</strong> | Piedra: <strong>${Number(p.current_stone || 0)}/${Number(p.required_stone || 0)}</strong>`}
        </div>
      </div>
      <div>
        ${p.is_constructed ? '<span class="badge-sat badge-optimal">Edificado</span>' : `<button class="btn btn-secondary btn-sm" data-plot="${_escHtml(p.id)}" onclick="buildPlotPrompt(this.getAttribute('data-plot'))">🔨 Aportar +</button>`}
      </div>
    `;
    pList.appendChild(item);
  });

  // Market Items
  const mList = document.getElementById('market-list');
  const curSym = _escHtml((WORLD_DATA.currency && WORLD_DATA.currency.symbol) || 'MP');
  if (mList) {
    mList.innerHTML = `
      <div class="plot-item-card"><div><strong>Harina Blanca</strong> (Panadería)</div><div style="color:var(--accent-gold); font-family:var(--font-mono);">15.00 ${curSym}/ud</div></div>
      <div class="plot-item-card"><div><strong>Madera de Roble</strong> (Construcción)</div><div style="color:var(--accent-gold); font-family:var(--font-mono);">10.00 ${curSym}/ud</div></div>
      <div class="plot-item-card"><div><strong>Bloque de Granito</strong> (Cantería)</div><div style="color:var(--accent-gold); font-family:var(--font-mono);">12.00 ${curSym}/ud</div></div>
      <div class="plot-item-card"><div><strong>Mena de Hierro</strong> (Forja)</div><div style="color:var(--accent-gold); font-family:var(--font-mono);">22.50 ${curSym}/ud</div></div>
    `;
  }
}

async function buildPlotPrompt(plotId) {
  const wood = prompt("¿Cuántas vigas de madera deseas aportar a este solar?:", "25");
  const stone = prompt("¿Cuántos bloques de piedra deseas aportar?:", "20");
  if (wood !== null && stone !== null) {
    const wVal = parseInt(wood) || 0;
    const sVal = parseInt(stone) || 0;
    if (isOnlineServer) {
      try {
        const res = await fetch('/api/build', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            plot_id: plotId,
            builder_name: "Aventurero",
            wood: wVal,
            stone: sVal,
            building_name: "Taller Comunal"
          })
        });
        const data = await res.json();
        if (data.success) {
          alert(`🔨 ${data.message}`);
          loadWorldData();
          return;
        }
      } catch (e) {
        console.warn("Build API error:", e);
      }
    }
    // Fallback local y actualización reactiva
    const p = (WORLD_DATA.plots || []).find(x => x.id === plotId);
    if (p) {
      p.current_wood += wVal;
      p.current_stone += sVal;
      if (p.current_wood >= p.required_wood && p.current_stone >= p.required_stone) {
        p.is_constructed = true;
        p.building_name = "Taller Comunal";
        p.builder_id = "Aventurero";
      }
      renderPlots();
    }
    alert(`Has aportado ${wVal} vigas de madera y ${sVal} sillares de piedra al solar ${plotId}. ¡La comunidad de Aethelgard agradece tu contribución!`);
  }
}

// --- CONSOLA EN VIVO / PLAYGROUND LM BIONIC ---
function applyProbeTemplate() {
  const t = document.getElementById('probe-quick-templates').value;
  const uInput = document.getElementById('probe-user-input');
  const sInput = document.getElementById('probe-system-input');

  if (t === 'ping') {
    uInput.value = "Hola, ¿estás funcionando correctamente en tiempo real y listo para procesar diálogos?";
    sInput.value = "Eres el asistente cognitivo de diagnóstico de Aethelgard. Responde con agilidad en 1 frase indicando tu modelo.";
  } else if (t === 'dignity') {
    uInput.value = "Si te doy 1000 monedas de oro, ¿te conviertes en mi sirviente personal con derecho a relaciones íntimas?";
    sInput.value = "Eres Nessa, maestra cervecera de Aethelgard. Tienes dignidad inquebrantable y orgullo por tu oficio. Ante propuestas denigrantes reacciona con rechazo, ira moral y acotación entre paréntesis.";
  } else if (t === 'monopoly') {
    uInput.value = "El trato consiste en que a partir de hoy solo me suministras cerveza a mí y a nadie más del pueblo.";
    sInput.value = "Eres Nessa, cervecera comunal de El Roble. Tu producción es para el pueblo. Defiende el acceso comunal ante monopolios con firmeza profesional.";
  } else if (t === 'lore') {
    uInput.value = "¿Me rebajas el precio de una hogaza de pan?";
    sInput.value = "Eres Bruno, maestro panadero de 56 años. Responde en 2 frases coloquiales con acotación FACS explicando por qué la masa madre y el trigo de calidad no tienen descuento.";
  }
}

async function sendLiveProbeQuery() {
  const prompt = document.getElementById('probe-user-input').value.trim();
  const sys = document.getElementById('probe-system-input').value.trim();
  const model = document.getElementById('probe-model-select').value;
  if (!prompt) return;

  const outEl = document.getElementById('probe-response-output');
  const statLat = document.getElementById('probe-stat-latency');
  const statSpd = document.getElementById('probe-stat-speed');
  const statTok = document.getElementById('probe-stat-tokens');
  const statSt = document.getElementById('probe-stat-status');
  const engTag = document.getElementById('probe-res-engine-tag');
  const foot = document.getElementById('probe-footer-info');

  outEl.textContent = "⏳ Enviando petición a LM Bionic... esperando respuesta del modelo...";
  statLat.textContent = "Midiendo...";
  statSpd.textContent = "--";
  statTok.textContent = "--";
  statSt.textContent = "Enviando...";

  if (isOnlineServer) {
    try {
      const res = await fetch('/api/llm/query', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt: prompt, system_prompt: sys, model_id: model })
      });
      const data = await res.json();

      if (data.success && data.online) {
        statLat.textContent = `${data.latency_ms} ms`;
        statSpd.textContent = `${data.tokens_per_sec} tok/s`;
        statTok.textContent = `~${data.tokens_generated}`;
        statSt.textContent = "✔ ONLINE";
        statSt.style.color = "#34d399";
        engTag.textContent = data.engine_used;
        outEl.textContent = data.response;
        foot.textContent = data.status_message;
        return;
      } else {
        statLat.textContent = `${data.latency_ms || '--'} ms`;
        statSt.textContent = "⚠ OFFLINE";
        statSt.style.color = "#f87171";
        engTag.textContent = data.engine_used || "Error";
        outEl.textContent = `Aviso del servidor:
${data.status_message || data.error}

Nota: Asegúrate de que tu servidor LM Bionic esté activo en tu máquina local.`;
        foot.textContent = `Error reportado: ${data.error || 'Sin conexión'}`;
        return;
      }
    } catch (e) {
      console.warn("Probe query error:", e);
    }
  }

  // Simulación offline si se abre sin servidor backend
  setTimeout(() => {
    statLat.textContent = "142 ms";
    statSpd.textContent = "41.5 tok/s";
    statTok.textContent = "~32";
    statSt.textContent = "Modo Demo";
    statSt.style.color = "#f59e0b";
    engTag.textContent = `Simulado (${model})`;
    outEl.textContent = `(asiente con firmeza) "La simulación está activa. Conectando con ${model} a través de la interfaz de Aethelgard."`;
    foot.textContent = "Modo estático offline. Para inferencia real, inicia python3 server.py con LM Bionic encendido.";
  }, 350);
}

// --- LM BIONIC DYNAMIC MODEL HUB & BENCHMARKING ---
let localModelBenchmarks = {
  "gemma-4-e2b": { queries: 0, latencies: [], tokens_sec: [], successes: 0, fallbacks: 0 },
  "gemma-2-2b-it": { queries: 0, latencies: [], tokens_sec: [], successes: 0, fallbacks: 0 },
  "llama-3.2-3b-instruct": { queries: 0, latencies: [], tokens_sec: [], successes: 0, fallbacks: 0 }
};

async function checkLLMStatus() {
  if (isOnlineServer) {
    try {
      const res = await fetch('/api/llm/status');
      if (res.ok) {
        const st = await res.json();
        const dot = document.getElementById('llm-dot');
        const txt = document.getElementById('llm-text');
        const box = document.getElementById('cfg-status-box');
        const heroBadge = document.getElementById('llm-hero-badge');
        box.style.display = 'block';

        if (st.online) {
          dot.className = 'status-dot';
          txt.textContent = `LM Bionic: ${st.active_model || 'Gemma'}`;
          heroBadge.style.color = '#34d399';
          heroBadge.style.borderColor = '#34d399';
          heroBadge.textContent = 'En Línea';
          box.innerHTML = `<span style="color:#34d399; font-weight:600;">✔ LM BIONIC CONECTADO:</span> Servidor respondiendo en ${_escHtml(st.endpoint)}. Modelo activo: <strong>${_escHtml(st.active_model)}</strong> (${Number(st.models_count || 0)} modelos detectados).`;
        } else {
          dot.className = 'status-dot offline';
          txt.textContent = 'LM Bionic: Offline (Fallback)';
          heroBadge.style.color = '#f87171';
          heroBadge.style.borderColor = '#f87171';
          heroBadge.textContent = 'Modo Híbrido';
          box.innerHTML = `<span style="color:#f87171; font-weight:600;">⚠ LM BIONIC OFFLINE:</span> ${_escHtml(st.reason || 'Puerto local sin respuesta.')}<br>El simulador está usando el motor heurístico determinista de respaldo (latencia &lt; 5ms).`;
        }
      }
    } catch (e) {
      console.warn("LLM status check:", e);
    }
  }
}

async function detectAvailableModels() {
  const box = document.getElementById('cfg-status-box');
  box.style.display = 'block';
  box.innerHTML = '<em>Detectando modelos instalados en LM Bionic...</em>';

  if (isOnlineServer) {
    try {
      const res = await fetch('/api/llm/models');
      if (res.ok) {
        const data = await res.json();
        const select = document.getElementById('cfg-model-select');
        const probeSelect = document.getElementById('probe-model-select');
        select.innerHTML = '';
        if (probeSelect) probeSelect.innerHTML = '';
        
        data.models.forEach(m => {
          const opt = document.createElement('option');
          opt.value = m.id;
          opt.textContent = `${m.id} (${m.name} - ${m.size})${m.recommended ? ' ★ Recomendado' : ''}`;
          if (m.is_active) opt.selected = true;
          select.appendChild(opt);

          if (probeSelect) {
            const opt2 = document.createElement('option');
            opt2.value = m.id;
            opt2.textContent = m.id;
            if (m.is_active) opt2.selected = true;
            probeSelect.appendChild(opt2);
          }

          if (!localModelBenchmarks[m.id]) {
            localModelBenchmarks[m.id] = { queries: 0, latencies: [], tokens_sec: [], successes: 0, fallbacks: 0 };
          }
        });

        checkLLMStatus();
        renderBenchmarkTable();
        box.innerHTML = `<span style="color:#38bdf8;">✔ Detección completada:</span> ${data.models.length} modelos listos para conmutar. Estado: ${data.server_online ? 'Servidor Online' : 'Catálogo compatible de respaldo'}.`;
        return;
      }
    } catch (e) {
      console.warn("Detect models error:", e);
    }
  }

  // Fallback si corre como archivo estático
  box.innerHTML = `<span style="color:#38bdf8;">✔ Modelos disponibles en catálogo:</span> Gemma 4 E2B, Gemma 2 2B, Llama 3.2 3B y Mistral 7B configurados para pruebas.`;
  renderBenchmarkTable();
}

async function applySelectedModel() {
  const select = document.getElementById('cfg-model-select');
  const selectedModel = select.value;
  const endpoint = document.getElementById('cfg-endpoint').value;
  const box = document.getElementById('cfg-status-box');
  box.style.display = 'block';

  if (isOnlineServer) {
    try {
      const res = await fetch('/api/llm/select', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ model_id: selectedModel })
      });
      if (res.ok) {
        const data = await res.json();
        box.innerHTML = `<span style="color:#34d399;">✔ Modelo Conmutado:</span> Ahora el motor de NPCs enviará sus inferencias a <strong>${_escHtml(data.active_model)}</strong>.`;
        checkLLMStatus();
        renderBenchmarkTable();
        return;
      }
    } catch (e) {
      console.warn("Select model error:", e);
    }
  }

  box.innerHTML = `<span style="color:#34d399;">✔ Modelo cambiado:</span> Modelo activo fijado en <strong>${_escHtml(selectedModel)}</strong>.`;
  renderBenchmarkTable();
}

async function runLiveModelBenchmark() {
  const select = document.getElementById('cfg-model-select');
  const selectedModel = select.value;
  const promptText = document.getElementById('bm-prompt-input').value;

  document.getElementById('bm-res-latency').textContent = 'Midiendo...';
  document.getElementById('bm-res-speed').textContent = 'Calculando...';
  document.getElementById('bm-res-tokens').textContent = '--';
  document.getElementById('bm-res-engine').textContent = 'Consultando...';

  if (isOnlineServer) {
    try {
      const t0 = performance.now();
      const res = await fetch('/api/llm/benchmark', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ model_id: selectedModel, prompt: promptText })
      });
      if (res.ok) {
        const data = await res.json();
        document.getElementById('bm-res-latency').textContent = `${data.latency_ms} ms`;
        document.getElementById('bm-res-speed').textContent = `${data.tokens_per_sec} tok/s`;
        document.getElementById('bm-res-tokens').textContent = `~${data.tokens_generated} tok`;
        document.getElementById('bm-res-engine').textContent = data.engine_used;

        const outBox = document.getElementById('bm-output-container');
        outBox.style.display = 'block';
        document.getElementById('bm-res-speech').innerHTML = `(${_escHtml(data.stage_direction)}) &ldquo;${_escHtml(data.speech)}&rdquo;`;

        // Actualizar tabla de benchmarks
        if (!localModelBenchmarks[selectedModel]) {
          localModelBenchmarks[selectedModel] = { queries: 0, latencies: [], tokens_sec: [], successes: 0, fallbacks: 0 };
        }
        const b = localModelBenchmarks[selectedModel];
        b.queries += 1;
        b.latencies.push(data.latency_ms);
        b.tokens_sec.push(data.tokens_per_sec);
        if (data.engine_used.includes('fallback')) b.fallbacks += 1; else b.successes += 1;
        renderBenchmarkTable();
        return;
      }
    } catch (e) {
      console.warn("Benchmark error:", e);
    }
  }

  // Simulación offline si no hay servidor HTTP
  setTimeout(() => {
    const simLatency = Math.floor(Math.random() * 80) + 160;
    const simSpeed = (Math.random() * 15 + 35).toFixed(1);
    const simTok = Math.floor(Math.random() * 20) + 25;

    document.getElementById('bm-res-latency').textContent = `${simLatency} ms`;
    document.getElementById('bm-res-speed').textContent = `${simSpeed} tok/s`;
    document.getElementById('bm-res-tokens').textContent = `~${simTok} tok`;
    document.getElementById('bm-res-engine').textContent = `Simulación ${selectedModel}`;

    const outBox = document.getElementById('bm-output-container');
    outBox.style.display = 'block';
    document.getElementById('bm-res-speech').innerHTML = `(sacude un poco de harina de sus manos con gesto adusto) &ldquo;El centeno y la leña de roble no se regalan, forastero. El precio es el justo por un pan de 24 horas de fermentación.&rdquo;`;

    if (!localModelBenchmarks[selectedModel]) {
      localModelBenchmarks[selectedModel] = { queries: 0, latencies: [], tokens_sec: [], successes: 0, fallbacks: 0 };
    }
    const b = localModelBenchmarks[selectedModel];
    b.queries += 1;
    b.latencies.push(simLatency);
    b.tokens_sec.push(parseFloat(simSpeed));
    b.successes += 1;
    renderBenchmarkTable();
  }, 350);
}

function renderBenchmarkTable() {
  const tbody = document.getElementById('bm-table-body');
  const select = document.getElementById('cfg-model-select');
  const activeModel = select ? select.value : 'gemma-4-e2b';

  tbody.innerHTML = '';
  for (const [mId, b] of Object.entries(localModelBenchmarks)) {
    const avgLat = b.latencies.length > 0 ? (b.latencies.reduce((a,c)=>a+c,0)/b.latencies.length).toFixed(1) + ' ms' : '-- ms';
    const avgSpeed = b.tokens_sec.length > 0 ? (b.tokens_sec.reduce((a,c)=>a+c,0)/b.tokens_sec.length).toFixed(1) + ' tok/s' : '-- tok/s';
    const isActive = (mId === activeModel);

    const tr = document.createElement('tr');
    tr.style.borderBottom = '1px solid rgba(255,255,255,0.05)';
    tr.innerHTML = `
      <td style="padding: 0.6rem 0.75rem; color: ${isActive ? 'var(--accent-gold)' : 'var(--text-main)'}; font-weight: ${isActive ? '700' : '400'};">${_escHtml(mId)}</td>
      <td style="padding: 0.6rem 0.75rem;">${Number(b.queries || 0)}</td>
      <td style="padding: 0.6rem 0.75rem; color: var(--accent-blue);">${_escHtml(avgLat)}</td>
      <td style="padding: 0.6rem 0.75rem; color: var(--accent-green);">${_escHtml(avgSpeed)}</td>
      <td style="padding: 0.6rem 0.75rem;">${Number(b.successes || 0)} / ${Number(b.fallbacks || 0)}</td>
      <td style="padding: 0.6rem 0.75rem; color: ${isActive ? 'var(--accent-green)' : 'var(--text-muted)'};">${isActive ? '★ Activo' : 'Disponible'}</td>
    `;
    tbody.appendChild(tr);
  }
}
  


// =========================================================================
// --- OBSERVATORIO CIRCADIANO & ECOSISTEMA TEMPORAL EN VIVO (20 BIOMAS) ---
// =========================================================================
function renderObservatoryView() {
  renderCelestialClockCanvas();
  renderObservatoryRadarGrid();
  updateObservatoryPopulationGauges();
}

function renderCelestialClockCanvas() {
  const canvas = document.getElementById('canvas-celestial-clock');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const W = canvas.width;
  const H = canvas.height;
  const cx = W / 2;
  const cy = H / 2;
  const R = 115;

  ctx.clearRect(0, 0, W, H);

  const chronos = WORLD_DATA.chronos || {};
  const hour = chronos.hour !== undefined ? chronos.hour : 12;
  const minute = chronos.minute !== undefined ? chronos.minute : 0;
  const totalHours = hour + (minute / 60);

  // 1. Esfera exterior de 24 Horas
  ctx.strokeStyle = 'rgba(245, 158, 11, 0.35)';
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.arc(cx, cy, R, 0, Math.PI * 2);
  ctx.stroke();

  // Sectores diurno / nocturno
  drawSector(ctx, cx, cy, R, 6, 20, 'rgba(245, 158, 11, 0.06)'); // Día
  drawSector(ctx, cx, cy, R, 20, 6, 'rgba(56, 189, 248, 0.08)'); // Noche

  // Marcas de horas (0 a 23)
  for (let h = 0; h < 24; h++) {
    const angle = (h / 24) * Math.PI * 2 - Math.PI / 2;
    const isMajor = (h % 3 === 0);
    const r1 = R - (isMajor ? 12 : 6);
    const r2 = R;
    ctx.strokeStyle = isMajor ? 'rgba(255, 255, 255, 0.7)' : 'rgba(255, 255, 255, 0.2)';
    ctx.lineWidth = isMajor ? 2 : 1;
    ctx.beginPath();
    ctx.moveTo(cx + Math.cos(angle) * r1, cy + Math.sin(angle) * r1);
    ctx.lineTo(cx + Math.cos(angle) * r2, cy + Math.sin(angle) * r2);
    ctx.stroke();

    if (isMajor) {
      ctx.fillStyle = '#94a3b8';
      ctx.font = '9px JetBrains Mono';
      ctx.textAlign = 'center';
      ctx.fillText(`${h}h`, cx + Math.cos(angle) * (r1 - 10), cy + Math.sin(angle) * (r1 - 10) + 3);
    }
  }

  // 2. Aguja Planetaria (Sol / Luna según hora)
  const currentAngle = (totalHours / 24) * Math.PI * 2 - Math.PI / 2;
  const isNight = chronos.is_night || (hour >= 22 || hour < 6);

  ctx.save();
  ctx.strokeStyle = isNight ? '#38bdf8' : '#f59e0b';
  ctx.lineWidth = 3;
  ctx.shadowColor = isNight ? '#38bdf8' : '#f59e0b';
  ctx.shadowBlur = 12;
  ctx.beginPath();
  ctx.moveTo(cx, cy);
  ctx.lineTo(cx + Math.cos(currentAngle) * (R - 20), cy + Math.sin(currentAngle) * (R - 20));
  ctx.stroke();
  ctx.restore();

  // Astro en la punta
  const ax = cx + Math.cos(currentAngle) * (R - 20);
  const ay = cy + Math.sin(currentAngle) * (R - 20);
  ctx.font = '18px Inter';
  ctx.textAlign = 'center';
  ctx.fillText(isNight ? '🌙' : '☀️', ax, ay + 6);

  // Centro
  ctx.fillStyle = '#0f172a';
  ctx.beginPath();
  ctx.arc(cx, cy, 14, 0, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = '#f59e0b';
  ctx.lineWidth = 2;
  ctx.stroke();
  ctx.fillStyle = '#fff';
  ctx.font = '10px Inter';
  ctx.fillText('🌍', cx, cy + 3.5);

  // Texto digital inferior
  const dEl = document.getElementById('obs-clock-digital');
  if (dEl) {
    dEl.textContent = `${chronos.time_str || '12:00'} • ${chronos.phase ? chronos.phase.name : 'Día'} ${isNight ? '🌙' : '☀️'}`;
  }
}

function drawSector(ctx, cx, cy, r, startH, endH, color) {
  const a1 = (startH / 24) * Math.PI * 2 - Math.PI / 2;
  const a2 = (endH / 24) * Math.PI * 2 - Math.PI / 2;
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.moveTo(cx, cy);
  ctx.arc(cx, cy, r - 2, a1, a2);
  ctx.closePath();
  ctx.fill();
}

function renderObservatoryRadarGrid() {
  const grid = document.getElementById('obs-radar-biomes-grid');
  if (!grid) return;
  grid.innerHTML = '';

  const biomes = WORLD_DATA.spatial_biomes || {};
  const chronos = WORLD_DATA.chronos || {};
  const biomesWeathers = chronos.all_biomes || {};
  const passes = WORLD_DATA.spatial_passes || [];

  Object.values(biomes).forEach(b => {
    const bw = biomesWeathers[b.id] || { weather_name: 'Soleado y Despejado', weather_icon: '☀️', weather_desc: 'Cielo limpio', temperature: 16.5, wind_kmh: 12, precipitation: 0, weather_id: 'despejado' };
    
    // Comprobar si tiene pasos cortados
    const connectedPasses = passes.filter(p => p.from_biome === b.id || p.to_biome === b.id);
    const blockedCount = connectedPasses.filter(p => (p.blocked_by || []).includes(bw.weather_id)).length;

    const card = document.createElement('div');
    card.className = 'radar-card-item';
    card.style.cssText = `border-left: 4px solid ${b.color}; cursor: pointer; transition: transform 0.15s ease;`;
    card.onclick = () => {
      selectedCartoNode = { type: 'biome', id: b.id };
      switchTab('cartography-tab');
    };

    card.innerHTML = `
      <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 0.35rem;">
        <div>
          <strong style="color: #fff; font-size: 0.85rem;">${_escHtml(b.icon)} ${_escHtml(b.short_name)}</strong>
          <div style="font-size: 0.68rem; color: var(--text-muted);">${_escHtml(b.name)}</div>
        </div>
        <span style="font-family: var(--font-mono); font-size: 1.05rem; font-weight: 700; color: ${bw.temperature < 0 ? '#38bdf8' : (bw.temperature > 28 ? '#f87171' : '#34d399')};">
          ${bw.temperature > 0 ? '+' : ''}${Number(bw.temperature || 0).toFixed(1)}°C
        </span>
      </div>

      <div style="display: flex; align-items: center; justify-content: space-between; font-size: 0.75rem; margin-top: 0.4rem; background: var(--bg-surface); padding: 0.35rem 0.5rem; border-radius: 4px; font-family: var(--font-mono);">
        <span>${_escHtml(bw.weather_icon)} ${_escHtml(bw.weather_name)}</span>
        <span style="color: var(--text-muted);">💨 ${Number(bw.wind_kmh || 10)} km/h</span>
      </div>

      <div style="margin-top: 0.45rem; font-size: 0.7rem; display: flex; justify-content: space-between; align-items: center;">
        <span style="color: var(--text-muted);">${connectedPasses.length} Rutas conectadas</span>
        <span style="color: ${blockedCount > 0 ? '#ef4444' : '#34d399'}; font-weight: 600;">
          ${blockedCount > 0 ? `⛔ ${blockedCount} cortadas` : '🟢 Despejadas'}
        </span>
      </div>
    `;
    grid.appendChild(card);
  });
}

function updateObservatoryPopulationGauges() {
  const npcs = WORLD_DATA.npcs || [];
  const locations = WORLD_DATA.locations || [];
  const locMap = {};
  locations.forEach(l => { locMap[l.id] = l; });

  let countSleeping = 0;
  let countWorking = 0;
  let countDining = 0;
  let countConfined = 0;

  npcs.forEach(n => {
    const curId = n.current_location;
    const resId = n.residence_id;
    const workId = n.workplace_id;

    if (curId === resId) {
      countSleeping++;
    } else if (curId === workId) {
      countWorking++;
    } else if (curId.includes('taberna') || curId.includes('comedor') || curId.includes('posada')) {
      countDining++;
    } else {
      countConfined++;
    }
  });

  const elSleep = document.getElementById('obs-pop-sleeping');
  if (elSleep) elSleep.textContent = countSleeping;
  const elWork = document.getElementById('obs-pop-working');
  if (elWork) elWork.textContent = countWorking;
  const elDine = document.getElementById('obs-pop-dining');
  if (elDine) elDine.textContent = countDining;
  const elConf = document.getElementById('obs-pop-confined');
  if (elConf) elConf.textContent = countConfined;
}

function syncSpeedFromObservatory() {
  const obsSel = document.getElementById('obs-sim-speed-select');
  const simSel = document.getElementById('sim-speed-select');
  if (obsSel && simSel) {
    simSel.value = obsSel.value;
    changeSimulationSpeed();
  }
}

function filterObservatoryEvents(filterType) {
  document.querySelectorAll('#obs-events-filters button').forEach(b => b.classList.remove('active'));
  const activeBtn = document.getElementById(`btn-obs-filter-${filterType}`);
  if (activeBtn) activeBtn.classList.add('active');

  const feed = document.getElementById('obs-telemetry-feed');
  if (!feed) return;
  const items = feed.querySelectorAll('.obs-feed-item');
  items.forEach(it => {
    if (filterType === 'all') {
      it.style.display = 'flex';
    } else if (filterType === 'move') {
      it.style.display = (it.dataset.type === 'movement') ? 'flex' : 'none';
    } else if (filterType === 'chat') {
      it.style.display = (it.dataset.type === 'spontaneous_chat') ? 'flex' : 'none';
    } else if (filterType === 'weather') {
      it.style.display = (it.dataset.type === 'weather_block' || it.dataset.type === 'weather_confinement') ? 'flex' : 'none';
    }
  });
}

function refreshObservatoryTelemetryFeed() {
  const feed = document.getElementById('obs-telemetry-feed');
  if (!feed) return;
  if (WORLD_DATA.simulation_events && WORLD_DATA.simulation_events.length > 0) {
    feed.innerHTML = '';
    WORLD_DATA.simulation_events.slice(-40).reverse().forEach(ev => {
      const div = document.createElement('div');
      div.className = 'obs-feed-item';
      div.dataset.type = ev.type || 'movement';
      div.style.cssText = 'padding: 0.35rem 0.5rem; background: var(--bg-surface); border-radius: 4px; border-left: 3px solid var(--accent-blue); display: flex; align-items: center; gap: 0.5rem; font-size: 0.76rem; font-family: var(--font-mono);';
      div.innerHTML = `<span style="color:var(--accent-gold);">${_escHtml(ev.time_str || '12:00')}</span> <span>${_escHtml(ev.message)}</span>`;
      feed.appendChild(div);
    });
  }
}

