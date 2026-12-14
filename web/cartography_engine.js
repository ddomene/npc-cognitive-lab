/* ============================================================================
 * ORBIS AETHELGARDIS — Motor Cartográfico 2D Procedural de Alta Fidelidad (v40)
 * ----------------------------------------------------------------------------
 * Características:
 *  - Terreno procedural determinista (fBm 4-octavas + elevación por 20 biomas)
 *  - Sombreado orográfico direccional NW-315° (hillshade) y 5 niveles batimétricos
 *  - Extracción vectorial Marching Squares de costas, isobatas e isohipsas
 *  - Hidrografía esculpida (ríos, Lago Espejo, Delta Salino) y relieves vectoriales
 *  - 2 temas profesionales: Atlas Nocturno (oscuro) y Pergamino Clásico (impresión)
 *  - 6 tipologías de pasos inter-bioma (30 pasos), caravanas vivas y alertas clima
 *  - Zoom semántico inteligente para las 162 salas y capa científica CogLOD T1-T3
 *  - Exportación directa a PNG de alta resolución para informes y artículos
 * ============================================================================ */

(function () {
  'use strict';

  // --- ESPACIO DE COORDENADAS CANÓNICO DEL MUNDO ---
  const WORLD_X0 = -90;
  const WORLD_Y0 = -75;
  const WORLD_W = 1260;   // [-90 .. 1170]
  const WORLD_H = 895;    // [-75 .. 820]
  const WORLD_CX = 540;
  const WORLD_CY = 372;

  // Acceso seguro a variables globales léxicas (const/let) definidas en index.html
  function getWD() {
    try { return WORLD_DATA; } catch (_) { return window.WORLD_DATA || {}; }
  }
  function getDefaultLocId(locations) {
    if (Array.isArray(locations) && locations.length > 0) return locations[0].id;
    const wd = getWD();
    if (wd && Array.isArray(wd.locations) && wd.locations.length > 0) return wd.locations[0].id;
    return 'plaza_valle';
  }
  function getDefaultBiomeId(biomes) {
    if (biomes && typeof biomes === 'object') {
      if (biomes.valle) return 'valle';
      const ks = Object.keys(biomes);
      if (ks.length > 0) return ks[0];
    }
    return 'valle';
  }
  function getCurLocId() {
    try { return currentLocationId || getDefaultLocId(); } catch (_) { return window._fallbackCurLocId || getDefaultLocId(); }
  }
  function setCurLocId(id) {
    try { currentLocationId = id; } catch (_) {}
    window._fallbackCurLocId = id;
  }

  // --- ESTADO DE CÁMARA Y CAPAS ---
  let cartoZoom = 0.92;
  let cartoPanX = 0;
  let cartoPanY = 0;
  let cartoTargetZoom = 0.92;
  let cartoTargetPanX = 0;
  let cartoTargetPanY = 0;
  let cartoAnimatingCam = false;
  let cartoInitializedZoom = false;

  let isCartoDragging = false;
  let cartoDragStartX = 0;
  let cartoDragStartY = 0;
  let cartoDragDist = 0;
  let cartoMouseWorld = { x: WORLD_CX, y: WORLD_CY };

  window.selectedCartoNode = window.selectedCartoNode || { type: 'biome', id: 'valle' };
  let hoveredCartoItem = null;
  let cartoPulseTick = 0;
  let cartoAnimFrame = null;
  let cartoTheme = 'dark'; // 'dark' | 'parchment'

  // Capas configurables
  let cartoShowRoads = true;
  let cartoShowWeather = true;
  let cartoShowLocations = true;
  let cartoShowTerrain = true;
  let cartoShowParticles = true;
  let cartoShowCogLOD = false;

  // Cachés de alto rendimiento
  let cartoTerrainCache = {};        // { dark: canvas, parchment: canvas }
  let cartoTerrainSignature = '';    // Invalida el relieve si cambia la topología de biomas del mundo activo
  let cartoVectorOverlayCache = {};  // { dark: canvas, parchment: canvas }
  let cartoLocationsByBiome = {};    // { biomeId: [loc, ...] }
  let cartoBiomePopulation = {};     // { biomeId: int }
  let cartoLastCanvasW = 0;
  let cartoLastCanvasH = 0;

  // Partículas atmosféricas localizadas y caravanas comerciales
  const cartoTradeCaravans = [];
  for (let c = 0; c < 24; c++) {
    cartoTradeCaravans.push({
      passIdx: c,
      progress: (c * 0.137) % 1.0,
      direction: c % 2 === 0 ? 1 : -1,
      speed: 0.0014 + ((c * 17) % 10) * 0.00018
    });
  }

  const cartoWeatherParticles = [];
  for (let i = 0; i < 90; i++) {
    cartoWeatherParticles.push({
      seed: i * 19.37,
      ox: ((i * 73) % 160) - 80,
      oy: ((i * 47) % 130) - 65,
      phase: (i * 0.41) % (Math.PI * 2),
      speed: 0.35 + ((i * 29) % 10) * 0.08,
      size: 1.2 + ((i * 13) % 5) * 0.42
    });
  }

  // --- PALETAS CARTOGRÁFICAS (DARK & PARCHMENT) ---
  const CARTO_THEMES = {
    dark: {
      oceanAbyss: [4, 15, 30],
      oceanDeep: [7, 25, 48],
      oceanMid: [11, 39, 69],
      oceanShelf: [16, 58, 92],
      oceanShallow: [25, 92, 125],
      beach: [132, 118, 92],
      snow: [215, 228, 240],
      coastGlow: 'rgba(94, 212, 238, 0.28)',
      coastInk: 'rgba(218, 184, 122, 0.85)',
      isobath: 'rgba(86, 178, 224, 0.14)',
      contour: 'rgba(226, 206, 168, 0.14)',
      contourMajor: 'rgba(226, 206, 168, 0.24)',
      rhumb: 'rgba(214, 175, 96, 0.045)',
      grid: 'rgba(125, 190, 230, 0.045)',
      river: 'rgba(52, 174, 214, 0.88)',
      riverGlow: 'rgba(125, 220, 248, 0.25)',
      lakeFill: 'rgba(22, 112, 154, 0.88)',
      lakeInner: 'rgba(58, 178, 216, 0.55)',
      seaLabel: 'rgba(138, 194, 228, 0.38)',
      roadCasing: 'rgba(10, 15, 24, 0.88)',
      roadCore: '#f2c777',
      mountainPassCore: '#cbd5e1',
      forestTrailCore: '#74c69d',
      fordCore: '#5eead4',
      maritimeCore: '#38bdf8',
      mineCore: '#c084fc',
      blockedGlow: 'rgba(239, 68, 68, 0.42)',
      blockedCore: '#f87171',
      labelBg: 'rgba(9, 15, 27, 0.90)',
      labelBgSelected: 'rgba(19, 32, 54, 0.97)',
      labelText: '#f8fafc',
      labelSub: '#94a3b8',
      halo: 'rgba(4, 9, 18, 0.92)',
      neatlineOuter: 'rgba(214, 168, 86, 0.55)',
      neatlineInner: 'rgba(255, 255, 255, 0.12)',
      titleFill: '#fef08a',
      titleSub: '#cbd5e1',
      compassLight: '#f5b942',
      compassDark: '#7c4d14',
      scaleFillA: '#f5b942',
      scaleFillB: '#e2e8f0',
      scaleText: '#fde68a',
      mountainShadow: '#233043',
      mountainLit: '#52657d',
      mountainSnow: '#e6eff8',
      biomes: {
        valle: [46, 98, 66],
        granja: [118, 108, 52],
        cantera: [88, 94, 104],
        montana: [112, 134, 156],
        bosque: [28, 76, 52],
        pantano: [56, 78, 48],
        lago: [38, 94, 88],
        costa: [78, 96, 86],
        isla: [54, 118, 98],
        desierto: [148, 112, 62],
        volcan: [72, 42, 42],
        subterraneo: [78, 58, 106],
        fiordos: [78, 106, 128],
        tundra: [104, 128, 138],
        monolitos: [82, 72, 114],
        estepa: [98, 114, 58],
        canon: [134, 72, 46],
        ceniza: [66, 62, 64],
        delta: [42, 92, 82],
        selva: [24, 86, 48]
      }
    },
    parchment: {
      oceanAbyss: [176, 198, 204],
      oceanDeep: [188, 208, 212],
      oceanMid: [200, 217, 218],
      oceanShelf: [212, 226, 224],
      oceanShallow: [224, 235, 228],
      beach: [228, 214, 178],
      snow: [244, 241, 233],
      coastGlow: 'rgba(116, 152, 158, 0.35)',
      coastInk: 'rgba(84, 58, 34, 0.88)',
      isobath: 'rgba(92, 126, 134, 0.24)',
      contour: 'rgba(114, 82, 48, 0.18)',
      contourMajor: 'rgba(94, 64, 34, 0.32)',
      rhumb: 'rgba(122, 88, 48, 0.09)',
      grid: 'rgba(104, 78, 48, 0.08)',
      river: 'rgba(66, 128, 156, 0.88)',
      riverGlow: 'rgba(255, 255, 255, 0.35)',
      lakeFill: 'rgba(136, 184, 198, 0.90)',
      lakeInner: 'rgba(182, 216, 224, 0.65)',
      seaLabel: 'rgba(72, 98, 108, 0.55)',
      roadCasing: 'rgba(74, 48, 24, 0.72)',
      roadCore: '#b45309',
      mountainPassCore: '#475569',
      forestTrailCore: '#3f6212',
      fordCore: '#0f766e',
      maritimeCore: '#1d4ed8',
      mineCore: '#6d28d9',
      blockedGlow: 'rgba(185, 28, 28, 0.35)',
      blockedCore: '#b91c1c',
      labelBg: 'rgba(246, 238, 220, 0.92)',
      labelBgSelected: 'rgba(255, 249, 232, 0.98)',
      labelText: '#2c1d11',
      labelSub: '#6b4f35',
      halo: 'rgba(248, 241, 224, 0.92)',
      neatlineOuter: 'rgba(104, 68, 34, 0.82)',
      neatlineInner: 'rgba(104, 68, 34, 0.32)',
      titleFill: '#3b2410',
      titleSub: '#6b4c2e',
      compassLight: '#8c5319',
      compassDark: '#3b2410',
      scaleFillA: '#5c3a18',
      scaleFillB: '#f4ead2',
      scaleText: '#3b2410',
      mountainShadow: '#8c7860',
      mountainLit: '#c9b79c',
      mountainSnow: '#f5f0e4',
      biomes: {
        valle: [176, 198, 148],
        granja: [216, 202, 144],
        cantera: [184, 180, 170],
        montana: [198, 206, 212],
        bosque: [148, 178, 134],
        pantano: [164, 178, 142],
        lago: [168, 196, 178],
        costa: [204, 198, 168],
        isla: [188, 208, 172],
        desierto: [228, 202, 152],
        volcan: [164, 138, 132],
        subterraneo: [182, 168, 194],
        fiordos: [180, 196, 202],
        tundra: [202, 212, 208],
        monolitos: [188, 178, 198],
        estepa: [204, 208, 152],
        canon: [212, 164, 128],
        ceniza: [168, 160, 154],
        delta: [162, 188, 168],
        selva: [138, 176, 126]
      }
    }
  };

  // Elevaciones escultóricas base para cada bioma (modela penínsulas, cordilleras y valles)
  const BIOME_TOPO = {
    montana:     { r: 162, h: 0.90, ridge: 1.0, cold: 1.0 },
    fiordos:     { r: 138, h: 0.56, ridge: 0.75, cold: 0.85 },
    tundra:      { r: 162, h: 0.50, ridge: 0.35, cold: 0.90 },
    subterraneo: { r: 152, h: 0.56, ridge: 0.45, cold: 0.25 },
    monolitos:   { r: 150, h: 0.56, ridge: 0.40, cold: 0.20 },
    cantera:     { r: 156, h: 0.66, ridge: 0.65, cold: 0.30 },
    bosque:      { r: 168, h: 0.44, ridge: 0.20, cold: 0.0 },
    valle:       { r: 185, h: 0.40, ridge: 0.10, cold: 0.0 },
    granja:      { r: 175, h: 0.46, ridge: 0.15, cold: 0.0 },
    estepa:      { r: 166, h: 0.44, ridge: 0.15, cold: 0.0 },
    pantano:     { r: 165, h: 0.34, ridge: 0.05, cold: 0.0 },
    lago:        { r: 178, h: 0.36, ridge: 0.08, cold: 0.0 },
    desierto:    { r: 168, h: 0.46, ridge: 0.25, cold: 0.0 },
    canon:       { r: 154, h: 0.64, ridge: 0.55, cold: 0.0 },
    volcan:      { r: 132, h: 0.84, ridge: 0.85, cold: 0.0, volcanic: 1.0 },
    ceniza:      { r: 138, h: 0.56, ridge: 0.45, cold: 0.0, volcanic: 0.7 },
    costa:       { r: 148, h: 0.38, ridge: 0.12, cold: 0.0 },
    delta:       { r: 148, h: 0.33, ridge: 0.08, cold: 0.0 },
    selva:       { r: 142, h: 0.44, ridge: 0.20, cold: 0.0 },
    isla:        { r: 52,  h: 0.42, ridge: 0.15, cold: 0.0 }
  };

  function smoothMax(a, b, k = 0.16) {
    const h = Math.max(k - Math.abs(a - b), 0.0) / k;
    return Math.max(a, b) + h * h * k * 0.25;
  }

  function ridgedFbm(x, y, octaves = 4) {
    let sum = 0;
    let amp = 0.52;
    let freq = 1;
    let norm = 0;
    for (let o = 0; o < octaves; o++) {
      const n = valueNoise2D(x * freq, y * freq);
      const ridge = 1.0 - Math.abs(n * 2.0 - 1.0);
      sum += ridge * ridge * amp;
      norm += amp;
      amp *= 0.48;
      freq *= 2.08;
    }
    return sum / norm;
  }

  // --- UTILIDADES DETERMINISTAS DE RUIDO fBm ---
  function hash2D(ix, iy) {
    let n = Math.imul(ix, 374761393) + Math.imul(iy, 668265263) + 1442695041;
    n = (n ^ (n >>> 13)) * 1274126177;
    return ((n ^ (n >>> 16)) >>> 0) / 4294967295;
  }

  function valueNoise2D(x, y) {
    const ix = Math.floor(x);
    const iy = Math.floor(y);
    const fx = x - ix;
    const fy = y - iy;
    const ux = fx * fx * (3 - 2 * fx);
    const uy = fy * fy * (3 - 2 * fy);
    const a = hash2D(ix, iy);
    const b = hash2D(ix + 1, iy);
    const c = hash2D(ix, iy + 1);
    const d = hash2D(ix + 1, iy + 1);
    return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy;
  }

  function fbm(x, y, octaves = 4) {
    let sum = 0;
    let amp = 0.5;
    let freq = 1;
    let norm = 0;
    for (let o = 0; o < octaves; o++) {
      sum += valueNoise2D(x * freq, y * freq) * amp;
      norm += amp;
      amp *= 0.5;
      freq *= 2.04;
    }
    return sum / norm;
  }

  function getBiomeCoords(b) {
    if (!b) return { x: WORLD_CX, y: WORLD_CY };
    return b.coords_2d || b.coords || { x: WORLD_CX, y: WORLD_CY };
  }

  function distToSegmentSq(px, py, ax, ay, bx, by) {
    const dx = bx - ax;
    const dy = by - ay;
    const lenSq = dx * dx + dy * dy || 1;
    let t = ((px - ax) * dx + (py - ay) * dy) / lenSq;
    if (t < 0) t = 0;
    else if (t > 1) t = 1;
    const cx = ax + t * dx;
    const cy = ay + t * dy;
    const ex = px - cx;
    const ey = py - cy;
    return ex * ex + ey * ey;
  }

  function computePassControlPoint(p1, p2) {
    const midX = (p1.x + p2.x) * 0.5;
    const midY = (p1.y + p2.y) * 0.5;
    const dx = p2.x - p1.x;
    const dy = p2.y - p1.y;
    const dist = Math.hypot(dx, dy) || 1;
    const seed = Math.sin((p1.x * 7.3 + p2.y * 13.1 + p2.x * 3.7) * 0.018);
    const curveDist = seed * Math.min(34, dist * 0.16);
    return {
      cx: midX - (dy / dist) * curveDist,
      cy: midY + (dx / dist) * curveDist
    };
  }

  function getPassWeatherState(pass, biomesWeathers, transitById) {
    if (transitById && transitById[pass.id]) {
      const tr = transitById[pass.id];
      return {
        isBlocked: tr.is_open === false,
        reason: tr.block_reason || pass.hazard_narrative || 'Paso cerrado por temporal.'
      };
    }
    const wA = biomesWeathers[pass.from_biome] ? biomesWeathers[pass.from_biome].weather_id : 'despejado';
    const wB = biomesWeathers[pass.to_biome] ? biomesWeathers[pass.to_biome].weather_id : 'despejado';
    const blockedBy = pass.blocked_by || [];
    const isBlocked = blockedBy.includes(wA) || blockedBy.includes(wB);
    return {
      isBlocked,
      reason: isBlocked ? (pass.block_reason || pass.hazard_narrative || 'Paso cortado por inclemencia climática.') : null
    };
  }

  // --- CONSTRUCCIÓN DEL CAMPO DE ELEVACIÓN & HORNEADO DE ATLAS ---
  function buildHeightfield(biomes, passes) {
    const gw = 310;
    const gh = 220;
    const grid = new Float32Array(gw * gh);
    const biomeList = Object.values(biomes);
    const landPasses = (passes || []).filter(p => p.pass_type !== 'maritime_channel');

    // Archipiélago de Coral (isla) esculpido en 5 islotes y atolones claramente rodeados de mar
    const islaCoords = getBiomeCoords(biomes.isla || { coords_2d: { x: 660, y: 650 } });
    const coralIsles = [
      { x: islaCoords.x,      y: islaCoords.y + 4,  r: 44, h: 0.44 },
      { x: islaCoords.x + 56, y: islaCoords.y + 28, r: 24, h: 0.30 },
      { x: islaCoords.x - 48, y: islaCoords.y + 26, r: 22, h: 0.28 },
      { x: islaCoords.x + 82, y: islaCoords.y - 8,  r: 16, h: 0.24 },
      { x: islaCoords.x + 12, y: islaCoords.y + 46, r: 18, h: 0.24 }
    ];

    const lagoCoords = getBiomeCoords(biomes.lago || { coords_2d: { x: 420, y: 480 } });
    const fiordosCoords = getBiomeCoords(biomes.fiordos || { coords_2d: { x: 120, y: 100 } });

    for (let gy = 0; gy < gh; gy++) {
      const wy = WORLD_Y0 + (gy / (gh - 1)) * WORLD_H;
      for (let gx = 0; gx < gw; gx++) {
        const wx = WORLD_X0 + (gx / (gw - 1)) * WORLD_W;

        // Deformación de dominio orgánica (domain warping) para costas y cordilleras naturales
        const warpX = (fbm(wx * 0.0065 + 3.1, wy * 0.0065 + 8.4, 3) - 0.5) * 68;
        const warpY = (fbm(wx * 0.0065 + 19.7, wy * 0.0065 + 2.3, 3) - 0.5) * 68;
        const qx = wx + warpX;
        const qy = wy + warpY;

        // 1. Suma suave C1 (smoothMax) de masas continentales sin costuras artificiales
        let hMain = 0;
        let ridgeFactor = 0;
        for (let i = 0; i < biomeList.length; i++) {
          const b = biomeList[i];
          if (b.id === 'isla') continue;
          const bc = getBiomeCoords(b);
          const topo = BIOME_TOPO[b.id] || { r: 150, h: 0.45, ridge: 0.2 };
          const dx = qx - bc.x;
          const dy = qy - bc.y;
          const d2 = dx * dx + dy * dy;
          const r2 = topo.r * topo.r;
          if (d2 < r2 * 4.5) {
            const g = Math.exp(-d2 / (r2 * 0.78));
            const contrib = topo.h * g;
            hMain = smoothMax(hMain, contrib, 0.22);
            ridgeFactor = Math.max(ridgeFactor, (topo.ridge || 0) * g);
          }
        }

        // 2. Corredores terrestres suaves a lo largo de rutas no marítimas
        for (let i = 0; i < landPasses.length; i++) {
          const p = landPasses[i];
          const b1 = biomes[p.from_biome];
          const b2 = biomes[p.to_biome];
          if (!b1 || !b2) continue;
          const c1 = getBiomeCoords(b1);
          const c2 = getBiomeCoords(b2);
          const dSq = distToSegmentSq(qx, qy, c1.x, c1.y, c2.x, c2.y);
          if (dSq < 9500) {
            const bridge = 0.34 * Math.exp(-dSq / 2900);
            hMain = smoothMax(hMain, bridge, 0.20);
          }
        }

        // 3. Tallado natural de golfos, fiordos y el Estrecho del Coral (separa isla del continente)
        const dCoralStrait = Math.hypot((wx - (islaCoords.x + 12)) / 1.15, (wy - (islaCoords.y - 10)) / 1.0);
        const straitCarve = Math.exp(-Math.pow((dCoralStrait - 96) / 36, 2)) * 0.48;
        hMain -= straitCarve;

        // Gran Bahía de Bahiagris (entre Costa y Archipiélago)
        const dBay = Math.hypot((wx - 555) / 1.05, (wy - 705) / 1.25);
        hMain -= Math.exp(-(dBay * dBay) / 8600) * 0.38;

        // Entrante marítimo del Golfo del Dosel (suroeste entre bosque y selva)
        const dGulfSW = Math.hypot((wx - 68) / 1.1, (wy - 485) / 1.4);
        hMain -= Math.exp(-(dGulfSW * dGulfSW) / 4800) * 0.24;

        // Entrante glaciar en los Fiordos del Norte
        const dFjord = Math.hypot((wx - (fiordosCoords.x - 58)), (wy - (fiordosCoords.y + 48)));
        hMain -= Math.exp(-(dFjord * dFjord) / 3400) * 0.26;

        // 4. Archipiélago de Coral (isla) independiente con costas irregulares de atolón
        let hIsles = 0;
        for (let i = 0; i < coralIsles.length; i++) {
          const isl = coralIsles[i];
          const dx = ((wx + warpX * 0.58) - isl.x) / (i === 0 ? 1.28 : 1.12);
          const dy = ((wy + warpY * 0.58) - isl.y) / (i === 0 ? 0.88 : 1.0);
          const d2 = dx * dx + dy * dy;
          const c = isl.h * Math.exp(-d2 / (isl.r * isl.r * 0.65));
          hIsles = smoothMax(hIsles, c, 0.12);
        }

        let h = Math.max(hMain, hIsles);

        // 5. Relieve alpino con ruido de crestas multifractal (ridged fBm) + detalle fino
        const nCoarse = fbm(wx * 0.009 + 11.3, wy * 0.009 + 4.7, 4) - 0.5;
        const nRidge = ridgedFbm(wx * 0.015 + 7.1, wy * 0.015 + 13.9, 4);
        const nFine = fbm(wx * 0.032 + 31.7, wy * 0.032 + 19.2, 3) - 0.5;
        h += nCoarse * 0.20 + nFine * 0.075 + (nRidge - 0.38) * 0.34 * ridgeFactor;

        // 6. Atenuación elíptica orgánica hacia mar abierto (ZERO cortes rectangulares)
        const ex = (qx - WORLD_CX) / 575;
        const ey = (qy - WORLD_CY) / 405;
        const ellipR = Math.sqrt(ex * ex + ey * ey);
        if (ellipR > 0.84) {
          const t = Math.min(1, (ellipR - 0.84) / 0.34);
          const smoothT = t * t * (3 - 2 * t);
          h = h * (1 - smoothT * 0.85) - smoothT * 0.34;
        }

        // 7. Nivel del mar (0.0 = costa)
        let elev = h - 0.235;

        // Suave depresión interior para Lago Espejo sin romper tierra firme alrededor
        const dLake = Math.hypot((wx - (lagoCoords.x + 8)) / 34, (wy - (lagoCoords.y + 18)) / 20);
        if (dLake < 1.25) {
          elev -= Math.exp(-dLake * dLake * 2.4) * 0.09;
        }

        grid[gy * gw + gx] = elev;
      }
    }

    return { grid, gw, gh };
  }

  // --- MARCHING SQUARES PARA COSTAS, ISOBATAS E ISOHIPSAS ---
  function traceContourSegments(ctx, grid, gw, gh, level) {
    const stepX = WORLD_W / (gw - 1);
    const stepY = WORLD_H / (gh - 1);

    function interp(x1, y1, v1, x2, y2, v2) {
      const denom = v2 - v1;
      const t = Math.abs(denom) < 1e-6 ? 0.5 : (level - v1) / denom;
      return [x1 + t * (x2 - x1), y1 + t * (y2 - y1)];
    }

    ctx.beginPath();
    for (let gy = 0; gy < gh - 1; gy++) {
      const y0 = WORLD_Y0 + gy * stepY;
      const y1 = y0 + stepY;
      const row0 = gy * gw;
      const row1 = row0 + gw;
      for (let gx = 0; gx < gw - 1; gx++) {
        const tl = grid[row0 + gx];
        const tr = grid[row0 + gx + 1];
        const br = grid[row1 + gx + 1];
        const bl = grid[row1 + gx];

        const idx =
          (tl >= level ? 8 : 0) |
          (tr >= level ? 4 : 0) |
          (br >= level ? 2 : 0) |
          (bl >= level ? 1 : 0);

        if (idx === 0 || idx === 15) continue;

        const x0 = WORLD_X0 + gx * stepX;
        const x1 = x0 + stepX;
        const pts = [];

        if ((tl >= level) !== (tr >= level)) pts.push(interp(x0, y0, tl, x1, y0, tr)); // top
        if ((tr >= level) !== (br >= level)) pts.push(interp(x1, y0, tr, x1, y1, br)); // right
        if ((br >= level) !== (bl >= level)) pts.push(interp(x1, y1, br, x0, y1, bl)); // bottom
        if ((bl >= level) !== (tl >= level)) pts.push(interp(x0, y1, bl, x0, y0, tl)); // left

        if (pts.length >= 2) {
          ctx.moveTo(pts[0][0], pts[0][1]);
          ctx.lineTo(pts[1][0], pts[1][1]);
        }
        if (pts.length === 4) {
          ctx.moveTo(pts[2][0], pts[2][1]);
          ctx.lineTo(pts[3][0], pts[3][1]);
        }
      }
    }
    ctx.stroke();
  }

  function bakeAtlasLayers(themeKey, biomes, passes) {
    const theme = CARTO_THEMES[themeKey] || CARTO_THEMES.dark;
    const { grid, gw, gh } = buildHeightfield(biomes, passes);
    const biomeList = Object.values(biomes);

    // 1. CAPA RASTER DE BATIMETRÍA + RELIEVE HIPSOMÉTRICO + HILLSHADE NW-315°
    const rasterW = 580;
    const rasterH = 410;
    const rasterCanvas = document.createElement('canvas');
    rasterCanvas.width = rasterW;
    rasterCanvas.height = rasterH;
    const rctx = rasterCanvas.getContext('2d');
    const imgData = rctx.createImageData(rasterW, rasterH);
    const buf = imgData.data;

    function sampleGrid(fx, fy) {
      const x0 = Math.max(0, Math.min(gw - 2, Math.floor(fx)));
      const y0 = Math.max(0, Math.min(gh - 2, Math.floor(fy)));
      const tx = fx - x0;
      const ty = fy - y0;
      const i0 = y0 * gw + x0;
      const v00 = grid[i0];
      const v10 = grid[i0 + 1];
      const v01 = grid[i0 + gw];
      const v11 = grid[i0 + gw + 1];
      return (v00 * (1 - tx) + v10 * tx) * (1 - ty) + (v01 * (1 - tx) + v11 * tx) * ty;
    }

    function lerpRGB(a, b, t) {
      const ct = Math.max(0, Math.min(1, t));
      return [
        a[0] + (b[0] - a[0]) * ct,
        a[1] + (b[1] - a[1]) * ct,
        a[2] + (b[2] - a[2]) * ct
      ];
    }

    const bCoords = biomeList.map(b => {
      const topo = BIOME_TOPO[b.id] || {};
      return {
        id: b.id,
        x: getBiomeCoords(b).x,
        y: getBiomeCoords(b).y,
        rgb: theme.biomes[b.id] || theme.biomes.valle,
        cold: topo.cold || 0,
        volcanic: topo.volcanic || 0
      };
    });

    for (let py = 0; py < rasterH; py++) {
      const fy = (py / (rasterH - 1)) * (gh - 1);
      const wy = WORLD_Y0 + (py / (rasterH - 1)) * WORLD_H;
      for (let px = 0; px < rasterW; px++) {
        const fx = (px / (rasterW - 1)) * (gw - 1);
        const wx = WORLD_X0 + (px / (rasterW - 1)) * WORLD_W;

        const elev = sampleGrid(fx, fy);
        const off = (py * rasterW + px) * 4;
        let r, g, b;

        if (elev < 0) {
          // Batimetría oceánica en 5 peldaños suaves
          let col;
          if (elev < -0.34) col = theme.oceanAbyss;
          else if (elev < -0.20) col = lerpRGB(theme.oceanAbyss, theme.oceanDeep, (elev + 0.34) / 0.14);
          else if (elev < -0.10) col = lerpRGB(theme.oceanDeep, theme.oceanMid, (elev + 0.20) / 0.10);
          else if (elev < -0.035) col = lerpRGB(theme.oceanMid, theme.oceanShelf, (elev + 0.10) / 0.065);
          else col = lerpRGB(theme.oceanShelf, theme.oceanShallow, (elev + 0.035) / 0.035);

          // Textura sutil de grano marino / pergamino
          const grain = (hash2D(px, py) - 0.5) * (themeKey === 'parchment' ? 7 : 4);
          r = col[0] + grain;
          g = col[1] + grain;
          b = col[2] + grain;
        } else {
          // Mezcla territorial suave de biomas por distancia inversa ponderada
          let wSum = 0, br = 0, bg = 0, bb = 0, coldW = 0, volcW = 0;
          for (let i = 0; i < bCoords.length; i++) {
            const bc = bCoords[i];
            const dx = wx - bc.x;
            const dy = wy - bc.y;
            const d2 = dx * dx + dy * dy + 2800;
            const w = 1 / (d2 * Math.sqrt(d2));
            wSum += w;
            br += bc.rgb[0] * w;
            bg += bc.rgb[1] * w;
            bb += bc.rgb[2] * w;
            coldW += bc.cold * w;
            volcW += bc.volcanic * w;
          }
          let col = [br / wSum, bg / wSum, bb / wSum];
          const localCold = coldW / wSum;
          const localVolc = volcW / wSum;

          // Playa / línea costera cálida
          if (elev < 0.038) {
            col = lerpRGB(theme.beach, col, elev / 0.038);
          } else if (elev > 0.44 && localCold > 0.22) {
            // Nieves perpetuas SOLO en cordilleras frías del norte (nunca en el volcán)
            const snowT = Math.min(0.88, ((elev - 0.44) / 0.26) * Math.min(1, localCold * 1.4));
            col = lerpRGB(col, theme.snow, snowT);
          } else if (elev > 0.42 && localVolc > 0.30) {
            // Basalto negro y vetas magmáticas en la Caldera de Obsidiana
            const basalt = themeKey === 'parchment' ? [124, 96, 90] : [48, 28, 30];
            const lavaRim = themeKey === 'parchment' ? [188, 76, 48] : [186, 62, 32];
            const vT = Math.min(1, (elev - 0.42) / 0.28);
            col = lerpRGB(col, basalt, vT * 0.72);
            if (elev > 0.64) {
              col = lerpRGB(col, lavaRim, Math.min(0.75, (elev - 0.64) / 0.16));
            }
          }

          // Sombreado orográfico direccional NW-315° (analytical hillshade)
          const gx1 = sampleGrid(Math.min(gw - 1.01, fx + 0.8), fy);
          const gx0 = sampleGrid(Math.max(0.01, fx - 0.8), fy);
          const gy1 = sampleGrid(fx, Math.min(gh - 1.01, fy + 0.8));
          const gy0 = sampleGrid(fx, Math.max(0.01, fy - 0.8));
          const slopeX = (gx1 - gx0) * 10.5;
          const slopeY = (gy1 - gy0) * 10.5;
          const invLen = 1 / Math.sqrt(slopeX * slopeX + slopeY * slopeY + 1);
          const nx = -slopeX * invLen;
          const ny = -slopeY * invLen;
          const nz = invLen;
          const shade = Math.max(0.56, Math.min(1.32, 0.72 + (nx * -0.64 + ny * -0.58 + nz * 0.50) * 0.64));
          const grain = (hash2D(px, py) - 0.5) * (themeKey === 'parchment' ? 9 : 5);

          r = col[0] * shade + grain;
          g = col[1] * shade + grain;
          b = col[2] * shade + grain;
        }

        buf[off]     = Math.max(0, Math.min(255, r));
        buf[off + 1] = Math.max(0, Math.min(255, g));
        buf[off + 2] = Math.max(0, Math.min(255, b));
        buf[off + 3] = 255;
      }
    }
    rctx.putImageData(imgData, 0, 0);

    // 2. CAPA VECTORIAL DE ALTA DEFINICIÓN (Costas, Isohipsas, Ríos, Relieves y Mares)
    const vecCanvas = document.createElement('canvas');
    vecCanvas.width = WORLD_W;
    vecCanvas.height = WORLD_H;
    const vctx = vecCanvas.getContext('2d');
    vctx.save();
    vctx.translate(-WORLD_X0, -WORLD_Y0);

    // 2a. Retícula geográfica y líneas de rumbo portulanas
    vctx.strokeStyle = theme.grid;
    vctx.lineWidth = 0.85;
    for (let x = 0; x <= 1080; x += 90) {
      vctx.beginPath(); vctx.moveTo(x, WORLD_Y0); vctx.lineTo(x, WORLD_Y0 + WORLD_H); vctx.stroke();
    }
    for (let y = 0; y <= 760; y += 90) {
      vctx.beginPath(); vctx.moveTo(WORLD_X0, y); vctx.lineTo(WORLD_X0 + WORLD_W, y); vctx.stroke();
    }
    vctx.strokeStyle = theme.rhumb;
    vctx.lineWidth = 0.75;
    [{ x: 1020, y: 120 }, { x: 80, y: 695 }].forEach(rc => {
      for (let a = 0; a < Math.PI * 2; a += Math.PI / 8) {
        vctx.beginPath();
        vctx.moveTo(rc.x, rc.y);
        vctx.lineTo(rc.x + Math.cos(a) * 1400, rc.y + Math.sin(a) * 1400);
        vctx.stroke();
      }
    });

    // 2b. Isobatas batimétricas
    vctx.strokeStyle = theme.isobath;
    vctx.lineWidth = 0.9;
    vctx.setLineDash([4, 5]);
    [-0.32, -0.18, -0.07].forEach(lvl => traceContourSegments(vctx, grid, gw, gh, lvl));
    vctx.setLineDash([]);

    // 2c. Isohipsas topográficas (curvas de nivel)
    vctx.lineWidth = 0.85;
    [0.18, 0.34, 0.50, 0.66].forEach((lvl, idx) => {
      vctx.strokeStyle = idx % 2 === 1 ? theme.contourMajor : theme.contour;
      traceContourSegments(vctx, grid, gw, gh, lvl);
    });

    // 2d. Línea de costa de doble trazo (halo litoral + trazo cartográfico)
    vctx.strokeStyle = theme.coastGlow;
    vctx.lineWidth = 4.6;
    vctx.lineCap = 'round';
    vctx.lineJoin = 'round';
    traceContourSegments(vctx, grid, gw, gh, 0.0);

    vctx.strokeStyle = theme.coastInk;
    vctx.lineWidth = 1.65;
    traceContourSegments(vctx, grid, gw, gh, 0.0);

    // 2e. Sistema hidrográfico real (Río de las Cumbres -> Lago Espejo -> Delta & Bahiagris)
    drawBakedHydrology(vctx, theme, biomes);

    // 2f. Relieves grabados y simbología geográfica por bioma
    biomeList.forEach(b => drawBakedBiomeFeatures(vctx, theme, b));

    // 2g. Toponimia oceánica y golfos en tipografía clásica
    drawBakedSeaLabels(vctx, theme);

    vctx.restore();

    cartoTerrainCache[themeKey] = rasterCanvas;
    cartoVectorOverlayCache[themeKey] = vecCanvas;
  }

  function drawBakedHydrology(ctx, theme, biomes) {
    const pMont = getBiomeCoords(biomes.montana || { coords_2d: { x: 300, y: 90 } });
    const pCant = getBiomeCoords(biomes.cantera || { coords_2d: { x: 420, y: 210 } });
    const pVall = getBiomeCoords(biomes.valle   || { coords_2d: { x: 460, y: 340 } });
    const pLago = getBiomeCoords(biomes.lago    || { coords_2d: { x: 420, y: 480 } });
    const pCost = getBiomeCoords(biomes.costa   || { coords_2d: { x: 460, y: 640 } });
    const pDelt = getBiomeCoords(biomes.delta   || { coords_2d: { x: 280, y: 640 } });
    const pBosq = getBiomeCoords(biomes.bosque  || { coords_2d: { x: 220, y: 290 } });
    const pPant = getBiomeCoords(biomes.pantano || { coords_2d: { x: 190, y: 490 } });

    ctx.save();
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';

    const drawRiver = (pts, width) => {
      const trace = () => {
        ctx.beginPath();
        ctx.moveTo(pts[0][0], pts[0][1]);
        for (let i = 1; i < pts.length - 1; i++) {
          const xc = (pts[i][0] + pts[i + 1][0]) * 0.5;
          const yc = (pts[i][1] + pts[i + 1][1]) * 0.5;
          ctx.quadraticCurveTo(pts[i][0], pts[i][1], xc, yc);
        }
        const last = pts[pts.length - 1];
        ctx.lineTo(last[0], last[1]);
      };
      ctx.strokeStyle = theme.riverGlow;
      ctx.lineWidth = width + 3.2;
      trace(); ctx.stroke();
      ctx.strokeStyle = theme.river;
      ctx.lineWidth = width;
      trace(); ctx.stroke();
    };

    // Río Principal de Aethelgard: Cumbres -> Valle -> Lago Espejo
    drawRiver([
      [pMont.x + 12, pMont.y + 18],
      [pCant.x - 36, pCant.y + 10],
      [pVall.x - 34, pVall.y - 20],
      [pVall.x - 16, pVall.y + 52],
      [pLago.x + 4,  pLago.y + 8]
    ], 2.7);

    // Desembocadura Sur -> Puerto de Bahiagris
    drawRiver([
      [pLago.x + 14, pLago.y + 28],
      [pLago.x + 30, pLago.y + 92],
      [pCost.x + 6,  pCost.y + 26],
      [pCost.x + 14, pCost.y + 60]
    ], 3.1);

    // Brazo Occidental -> Delta Salino (meandros)
    drawRiver([
      [pLago.x - 14, pLago.y + 24],
      [pLago.x - 70, pLago.y + 84],
      [pDelt.x + 26, pDelt.y - 12],
      [pDelt.x - 12, pDelt.y + 34]
    ], 2.3);

    // Afluente Occidental: Sombraverde -> Ciénaga -> Delta
    drawRiver([
      [pBosq.x - 20, pBosq.y + 24],
      [pBosq.x - 35, pBosq.y + 105],
      [pPant.x + 12, pPant.y + 18],
      [pDelt.x - 16, pDelt.y - 8]
    ], 1.75);

    // Lago Espejo esculpido (cuenca orgánica bicameral)
    const lx = pLago.x + 8;
    const ly = pLago.y + 18;
    ctx.beginPath();
    ctx.moveTo(lx - 38, ly - 4);
    ctx.bezierCurveTo(lx - 34, ly - 24, lx + 12, ly - 24, lx + 34, ly - 8);
    ctx.bezierCurveTo(lx + 46, ly + 4,  lx + 32, ly + 22, lx + 8,  ly + 20);
    ctx.bezierCurveTo(lx - 14, ly + 26, lx - 44, ly + 14, lx - 38, ly - 4);
    ctx.closePath();
    ctx.fillStyle = theme.lakeFill;
    ctx.fill();
    ctx.strokeStyle = theme.coastInk;
    ctx.lineWidth = 1.2;
    ctx.stroke();

    // Brillo interior del Lago Espejo
    ctx.beginPath();
    ctx.ellipse(lx - 2, ly - 2, 22, 10, -0.15, 0, Math.PI * 2);
    ctx.fillStyle = theme.lakeInner;
    ctx.fill();

    ctx.restore();
  }

  function drawEngravedPeak(ctx, theme, x, y, w, h, snowy) {
    // Vertiente iluminada (Oeste)
    ctx.beginPath();
    ctx.moveTo(x, y - h);
    ctx.lineTo(x - w * 0.55, y);
    ctx.lineTo(x + w * 0.05, y + 2);
    ctx.closePath();
    ctx.fillStyle = theme.mountainLit;
    ctx.fill();

    // Vertiente en sombra (Este)
    ctx.beginPath();
    ctx.moveTo(x, y - h);
    ctx.lineTo(x + w * 0.55, y);
    ctx.lineTo(x + w * 0.05, y + 2);
    ctx.closePath();
    ctx.fillStyle = theme.mountainShadow;
    ctx.fill();

    // Casquete nival
    if (snowy) {
      ctx.beginPath();
      ctx.moveTo(x, y - h);
      ctx.lineTo(x - w * 0.22, y - h * 0.56);
      ctx.lineTo(x - w * 0.04, y - h * 0.48);
      ctx.lineTo(x + w * 0.12, y - h * 0.54);
      ctx.lineTo(x + w * 0.24, y - h * 0.58);
      ctx.closePath();
      ctx.fillStyle = theme.mountainSnow;
      ctx.fill();
    }

    // Arista dorsal grabada
    ctx.strokeStyle = 'rgba(0,0,0,0.32)';
    ctx.lineWidth = 0.85;
    ctx.beginPath();
    ctx.moveTo(x, y - h);
    ctx.lineTo(x + w * 0.05, y + 2);
    ctx.stroke();
  }

  function drawBakedBiomeFeatures(ctx, theme, b) {
    const c = getBiomeCoords(b);
    const cx = c.x;
    const cy = c.y;
    const isParch = theme === CARTO_THEMES.parchment;
    ctx.save();

    if (b.id === 'montana' || b.id === 'fiordos' || b.id === 'cantera') {
      const snowy = b.id !== 'cantera';
      drawEngravedPeak(ctx, theme, cx - 44, cy - 28, 30, 32, snowy);
      drawEngravedPeak(ctx, theme, cx + 44, cy - 26, 26, 28, snowy);
      drawEngravedPeak(ctx, theme, cx - 22, cy - 38, 36, 40, snowy);
      drawEngravedPeak(ctx, theme, cx + 18, cy - 35, 32, 34, snowy);
    } else if (b.id === 'volcan' || b.id === 'ceniza') {
      drawEngravedPeak(ctx, theme, cx - 34, cy - 24, 38, 36, false);
      drawEngravedPeak(ctx, theme, cx + 30, cy - 20, 30, 28, false);
      // Cráter incandescente
      ctx.strokeStyle = isParch ? 'rgba(185, 28, 28, 0.72)' : 'rgba(249, 115, 22, 0.85)';
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.arc(cx - 34, cy - 58, 5, 0, Math.PI * 2);
      ctx.stroke();
    } else if (b.id === 'bosque' || b.id === 'selva' || b.id === 'tundra') {
      const fill = b.id === 'tundra'
        ? (isParch ? 'rgba(84, 116, 108, 0.55)' : 'rgba(56, 112, 110, 0.70)')
        : (b.id === 'selva'
          ? (isParch ? 'rgba(64, 118, 62, 0.58)' : 'rgba(22, 112, 58, 0.72)')
          : (isParch ? 'rgba(72, 112, 68, 0.55)' : 'rgba(20, 96, 62, 0.72)'));
      const offsets = [[-46, -26], [-30, -36], [34, -30], [48, -18], [-38, 34], [36, 32]];
      offsets.forEach(([ox, oy]) => {
        ctx.fillStyle = fill;
        ctx.beginPath();
        ctx.arc(cx + ox, cy + oy, 7.5, 0, Math.PI * 2);
        ctx.arc(cx + ox + 6, cy + oy - 3, 6.5, 0, Math.PI * 2);
        ctx.arc(cx + ox - 5, cy + oy - 2, 6.0, 0, Math.PI * 2);
        ctx.fill();
      });
    } else if (b.id === 'desierto' || b.id === 'canon') {
      ctx.strokeStyle = b.id === 'canon'
        ? (isParch ? 'rgba(148, 64, 34, 0.52)' : 'rgba(234, 108, 56, 0.45)')
        : (isParch ? 'rgba(154, 112, 48, 0.50)' : 'rgba(224, 178, 92, 0.42)');
      ctx.lineWidth = 1.5;
      [[-42, -32], [22, -36], [-34, 34], [28, 30]].forEach(([ox, oy]) => {
        ctx.beginPath();
        ctx.moveTo(cx + ox - 16, cy + oy);
        ctx.quadraticCurveTo(cx + ox, cy + oy - 9, cx + ox + 16, cy + oy);
        ctx.stroke();
      });
    } else if (b.id === 'monolitos' || b.id === 'subterraneo') {
      ctx.fillStyle = isParch ? 'rgba(98, 64, 138, 0.55)' : 'rgba(168, 128, 245, 0.65)';
      [[-36, -34, 5, 16], [32, -32, 5, 15], [0, -44, 6, 18]].forEach(([ox, oy, w, h]) => {
        ctx.beginPath();
        ctx.moveTo(cx + ox, cy + oy - h);
        ctx.lineTo(cx + ox + w, cy + oy - h * 0.72);
        ctx.lineTo(cx + ox + w * 0.8, cy + oy);
        ctx.lineTo(cx + ox - w * 0.8, cy + oy);
        ctx.lineTo(cx + ox - w, cy + oy - h * 0.72);
        ctx.closePath();
        ctx.fill();
      });
    } else if (b.id === 'granja') {
      ctx.strokeStyle = isParch ? 'rgba(138, 106, 38, 0.45)' : 'rgba(234, 198, 92, 0.35)';
      ctx.lineWidth = 1.1;
      for (let r = 0; r < 4; r++) {
        ctx.beginPath();
        ctx.moveTo(cx - 48, cy - 36 + r * 5);
        ctx.lineTo(cx - 16, cy - 36 + r * 5);
        ctx.moveTo(cx + 18, cy + 28 + r * 5);
        ctx.lineTo(cx + 50, cy + 28 + r * 5);
        ctx.stroke();
      }
    } else if (b.id === 'pantano' || b.id === 'delta') {
      ctx.strokeStyle = isParch ? 'rgba(62, 104, 86, 0.50)' : 'rgba(72, 180, 158, 0.40)';
      ctx.lineWidth = 1.2;
      [[-38, -28], [32, -26], [-26, 34]].forEach(([ox, oy]) => {
        ctx.beginPath();
        ctx.moveTo(cx + ox - 10, cy + oy);
        ctx.lineTo(cx + ox + 10, cy + oy);
        ctx.moveTo(cx + ox - 5, cy + oy - 5);
        ctx.lineTo(cx + ox - 3, cy + oy);
        ctx.moveTo(cx + ox + 4, cy + oy - 6);
        ctx.lineTo(cx + ox + 5, cy + oy);
        ctx.stroke();
      });
    } else if (b.id === 'isla') {
      ctx.strokeStyle = isParch ? 'rgba(46, 134, 148, 0.42)' : 'rgba(56, 212, 232, 0.35)';
      ctx.lineWidth = 1.3;
      ctx.setLineDash([3, 4]);
      ctx.beginPath();
      ctx.ellipse(cx + 10, cy + 12, 74, 48, 0.14, 0, Math.PI * 2);
      ctx.stroke();
      ctx.setLineDash([]);
    }

    ctx.restore();
  }

  function drawBakedSeaLabels(ctx, theme) {
    ctx.save();
    ctx.fillStyle = theme.seaLabel;
    ctx.textAlign = 'center';
    const labels = [
      { text: 'M A R   S E P T E N T R I O N A L', x: 640, y: 14, size: 11, rot: 0 },
      { text: 'BAHÍA DE LOS FIORDOS', x: 56, y: 245, size: 9.5, rot: -0.18 },
      { text: 'GOLFO DEL DOSEL', x: 34, y: 545, size: 9.5, rot: 0.12 },
      { text: 'M A R   D E   B A H I A G R I S', x: 510, y: 744, size: 11.5, rot: 0 },
      { text: 'ESTRECHO DEL CORAL', x: 562, y: 695, size: 8.5, rot: -0.05 },
      { text: 'MAR DE LAS CENIZAS', x: 960, y: 726, size: 9.5, rot: -0.08 }
    ];
    labels.forEach(l => {
      ctx.save();
      ctx.translate(l.x, l.y);
      ctx.rotate(l.rot);
      ctx.font = `italic 600 ${l.size}px Cinzel, Georgia, serif`;
      ctx.fillText(l.text, 0, 0);
      ctx.restore();
    });
    ctx.restore();
  }

  // --- PRE-INDEXADO DE SALAS Y POBLACIÓN POR BIOMA (O(1) EN RENDER) ---
  function rebuildCartoLocationIndex() {
    const locations = getWD().locations || [];
    const biomes = getWD().spatial_biomes || {};
    const topoSig = Object.keys(biomes).sort().join('|');
    if (topoSig !== cartoTerrainSignature) {
      cartoTerrainCache = {};
      cartoTerrainSignature = topoSig;
    }
    const byBiome = {};
    const popByBiome = {};

    locations.forEach(loc => {
      const reg = loc.region || 'valle';
      if (!byBiome[reg]) byBiome[reg] = [];
      byBiome[reg].push(loc);
      popByBiome[reg] = (popByBiome[reg] || 0) + ((loc.occupants && loc.occupants.length) || 0);
    });

    // Asignar coordenadas orbitales deterministas sin colisión con la placa del bioma
    Object.keys(byBiome).forEach(reg => {
      const list = byBiome[reg];
      const b = biomes[reg];
      const bc = getBiomeCoords(b);
      const count = list.length;
      const goldenOffset = reg.length * 0.57;

      list.forEach((loc, idx) => {
        const ring = count > 8 ? (idx < 6 ? 0 : 1) : 0;
        const ringCount = ring === 0 ? Math.min(count, 6) : (count - 6);
        const posInRing = ring === 0 ? idx : (idx - 6);
        const angle = (posInRing / Math.max(1, ringCount)) * Math.PI * 2 + goldenOffset + ring * 0.52;
        const rx = ring === 0 ? 54 : 76;
        const ry = ring === 0 ? 40 : 58;
        loc._render_coords = {
          x: bc.x + Math.cos(angle) * rx,
          y: bc.y + Math.sin(angle) * ry
        };
      });
    });

    cartoLocationsByBiome = byBiome;
    cartoBiomePopulation = popByBiome;
  }

  // --- CONVERSIONES DE CÁMARA UNIFICADAS ---
  function screenToWorld(sx, sy, W, H) {
    return {
      x: (sx - W * 0.5 - cartoPanX) / cartoZoom + WORLD_CX,
      y: (sy - H * 0.5 - cartoPanY) / cartoZoom + WORLD_CY
    };
  }

  function fitCartographyMapToScreen(animate = false) {
    const canvas = document.getElementById('canvas-cartography-2d');
    if (!canvas) return;
    const rect = canvas.getBoundingClientRect();
    const W = rect.width || 1100;
    const H = rect.height || 740;
    const padX = 54;
    const padY = 82;
    const zX = (W - padX * 2) / (WORLD_W - 70);
    const zY = (H - padY * 2) / (WORLD_H - 50);
    const z = Math.max(0.55, Math.min(zX, zY, 2.2));
    if (animate) {
      cartoTargetZoom = z;
      cartoTargetPanX = 0;
      cartoTargetPanY = 10;
      cartoAnimatingCam = true;
    } else {
      cartoZoom = cartoTargetZoom = z;
      cartoPanX = cartoTargetPanX = 0;
      cartoPanY = cartoTargetPanY = 10;
      cartoAnimatingCam = false;
    }
  }

  // --- PANEL LATERAL DE PASOS CORTADOS Y ABIERTOS (30 PASOS) ---
  function updateCartoPassesPanel() {
    const listEl = document.getElementById('carto-blocked-passes-list');
    const badgeEl = document.getElementById('carto-passes-badge');
    if (!listEl && !badgeEl) return;

    const biomes = getWD().spatial_biomes || {};
    const passes = getWD().spatial_passes || [];
    const chronos = getWD().chronos || {};
    const biomesWeathers = chronos.all_biomes || {};
    const transitById = {};
    if (chronos.transit_matrix && Array.isArray(chronos.transit_matrix.passes)) {
      chronos.transit_matrix.passes.forEach(p => { transitById[p.id] = p; });
    }

    const blocked = [];
    const open = [];
    passes.forEach(p => {
      const st = getPassWeatherState(p, biomesWeathers, transitById);
      const entry = { pass: p, isBlocked: st.isBlocked, reason: st.reason };
      if (st.isBlocked) blocked.push(entry);
      else open.push(entry);
    });

    if (badgeEl) {
      badgeEl.textContent = `${open.length} Abiertos / ${blocked.length} Cortados`;
      badgeEl.className = blocked.length > 0 ? 'badge-sat badge-moderate' : 'badge-sat badge-optimal';
    }

    if (!listEl) return;
    const esc = (s) => (typeof escapeHtmlUI === 'function' ? escapeHtmlUI(s) : String(s || ''));
    const typeLabel = {
      road: 'Calzada',
      high_mountain_pass: 'Puerto Alpino',
      forest_trail: 'Senda Forestal',
      wetland_ford: 'Vado',
      maritime_channel: 'Ruta Naval',
      mine_shaft: 'Galería Minera'
    };

    let html = '';
    if (blocked.length === 0) {
      const passMsg = passes.length > 0
        ? `✔ Los ${passes.length} paso(s) inter-bioma del mundo activo están despejados.`
        : '✔ Territorio sin pasos inter-bioma bloqueados.';
      html += `<div style="padding:0.5rem; background:rgba(16,185,129,0.1); border:1px solid rgba(16,185,129,0.35); border-radius:5px; color:#34d399;">${passMsg}</div>`;
    } else {
      blocked.forEach(({ pass, reason }) => {
        const b1 = biomes[pass.from_biome];
        const b2 = biomes[pass.to_biome];
        html += `
          <div data-pass="${esc(pass.id)}" onclick="focusCartographyPass(this.getAttribute('data-pass'))" style="cursor:pointer; padding:0.48rem 0.6rem; background:rgba(239,68,68,0.10); border:1px solid rgba(239,68,68,0.38); border-left:3px solid #ef4444; border-radius:5px; transition:background 0.15s;" title="Clic para centrar en el mapa">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:0.4rem;">
              <strong style="color:#fca5a5;">⛔ ${esc(pass.name)}</strong>
              <span style="color:#94a3b8; font-size:0.68rem;">${Number(pass.distance_km || 0).toFixed(1)} km</span>
            </div>
            <div style="color:#cbd5e1; font-size:0.68rem; margin-top:0.15rem;">
              ${esc(b1 ? b1.short_name : pass.from_biome)} ⇄ ${esc(b2 ? b2.short_name : pass.to_biome)} • ${typeLabel[pass.pass_type] || pass.pass_type}
            </div>
            <div style="color:#fda4af; font-size:0.66rem; margin-top:0.2rem; line-height:1.3;">${esc(reason)}</div>
          </div>`;
      });
    }

    // Mostrar también rutas abiertas clicables debajo
    html += `<div style="margin-top:0.3rem; color:var(--text-muted); font-size:0.68rem; text-transform:uppercase; letter-spacing:0.04em;">Rutas Abiertas (${open.length}):</div>`;
    open.forEach(({ pass }) => {
      const b1 = biomes[pass.from_biome];
      const b2 = biomes[pass.to_biome];
      html += `
        <div data-pass="${esc(pass.id)}" onclick="focusCartographyPass(this.getAttribute('data-pass'))" style="cursor:pointer; display:flex; justify-content:space-between; align-items:center; padding:0.32rem 0.55rem; background:var(--bg-surface); border:1px solid var(--border-color); border-left:2px solid ${pass.pass_type === 'maritime_channel' ? '#38bdf8' : '#10b981'}; border-radius:4px;" title="Clic para enfocar esta ruta">
          <span style="color:#e2e8f0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; max-width:225px;">${pass.pass_type === 'maritime_channel' ? '⚓' : '🟢'} ${esc(pass.name)}</span>
          <span style="color:#94a3b8; font-size:0.67rem; flex-shrink:0;">${esc(b1 ? b1.id : pass.from_biome)}↔${esc(b2 ? b2.id : pass.to_biome)}</span>
        </div>`;
    });

    listEl.innerHTML = html;
  }

  // --- CÁLCULO DE TIERS COGLOD DESDE LA POSICIÓN DEL JUGADOR ---
  function computePlayerCogLODMap(biomes, passes) {
    const locations = getWD().locations || [];
    const curLoc = locations.find(l => l.id === getCurLocId()) || locations[0];
    const focusBiome = (curLoc && curLoc.region) || 'valle';
    const neighbors = new Set();
    (passes || []).forEach(p => {
      if (p.from_biome === focusBiome) neighbors.add(p.to_biome);
      if (p.to_biome === focusBiome) neighbors.add(p.from_biome);
    });
    const tiers = {};
    Object.keys(biomes).forEach(bid => {
      if (bid === focusBiome) tiers[bid] = 1;
      else if (neighbors.has(bid)) tiers[bid] = 2;
      else tiers[bid] = 3;
    });
    return { focusBiome, tiers };
  }

  // --- RENDERIZADO PRINCIPAL 60 FPS (SOLO CUANDO LA PESTAÑA ESTÁ ACTIVA) ---
  function renderCartographyMap2D() {
    const canvas = document.getElementById('canvas-cartography-2d');
    if (!canvas) return;

    const cartoTab = document.getElementById('cartography-tab');
    const isVisible = !cartoTab || cartoTab.classList.contains('active');
    if (!isVisible) {
      if (cartoAnimFrame) {
        cancelAnimationFrame(cartoAnimFrame);
        cartoAnimFrame = null;
      }
      return;
    }

    const rect = canvas.getBoundingClientRect();
    const W = Math.max(320, Math.round(rect.width || 1100));
    const H = Math.max(320, Math.round(rect.height || 720));
    const dpr = Math.min(window.devicePixelRatio || 1, 2);

    // Redimensionar el búfer solo cuando cambian las dimensiones reales
    const targetPixW = Math.round(W * dpr);
    const targetPixH = Math.round(H * dpr);
    if (canvas.width !== targetPixW || canvas.height !== targetPixH) {
      canvas.width = targetPixW;
      canvas.height = targetPixH;
      cartoLastCanvasW = W;
      cartoLastCanvasH = H;
    }

    const ctx = canvas.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    const biomes = getWD().spatial_biomes || {};
    const passes = getWD().spatial_passes || [];
    const locations = getWD().locations || [];
    const chronos = getWD().chronos || {};
    const biomesWeathers = chronos.all_biomes || {};
    const transitById = {};
    if (chronos.transit_matrix && Array.isArray(chronos.transit_matrix.passes)) {
      chronos.transit_matrix.passes.forEach(p => { transitById[p.id] = p; });
    }

    if (Object.keys(cartoLocationsByBiome).length === 0 && locations.length > 0) {
      rebuildCartoLocationIndex();
    }

    if (!cartoInitializedZoom) {
      fitCartographyMapToScreen(false);
      cartoInitializedZoom = true;
    }

    // Interpolación suave de cámara si está animando
    if (cartoAnimatingCam) {
      cartoZoom += (cartoTargetZoom - cartoZoom) * 0.16;
      cartoPanX += (cartoTargetPanX - cartoPanX) * 0.16;
      cartoPanY += (cartoTargetPanY - cartoPanY) * 0.16;
      if (
        Math.abs(cartoTargetZoom - cartoZoom) < 0.002 &&
        Math.abs(cartoTargetPanX - cartoPanX) < 0.5 &&
        Math.abs(cartoTargetPanY - cartoPanY) < 0.5
      ) {
        cartoZoom = cartoTargetZoom;
        cartoPanX = cartoTargetPanX;
        cartoPanY = cartoTargetPanY;
        cartoAnimatingCam = false;
      }
    }

    // Hornear mapa base procedural (una sola vez por tema)
    if (!cartoTerrainCache[cartoTheme] && Object.keys(biomes).length > 0) {
      bakeAtlasLayers(cartoTheme, biomes, passes);
    }

    const theme = CARTO_THEMES[cartoTheme] || CARTO_THEMES.dark;
    cartoPulseTick += 0.032;

    // --- 1. FONDO OCEÁNICO DE MARCO ---
    const bgGrad = ctx.createRadialGradient(W * 0.5, H * 0.5, 60, W * 0.5, H * 0.5, Math.max(W, H) * 0.82);
    if (cartoTheme === 'parchment') {
      bgGrad.addColorStop(0, '#c8d8dc');
      bgGrad.addColorStop(1, '#a9c0c6');
    } else {
      bgGrad.addColorStop(0, '#07182c');
      bgGrad.addColorStop(0.65, '#040e1d');
      bgGrad.addColorStop(1, '#020710');
    }
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, W, H);

    // --- TRANSFORMACIÓN DE CÁMARA MUNDIAL ---
    ctx.save();
    ctx.translate(W * 0.5 + cartoPanX, H * 0.5 + cartoPanY);
    ctx.scale(cartoZoom, cartoZoom);
    ctx.translate(-WORLD_CX, -WORLD_CY);

    // --- 2. TERRENO PROCEDURAL + RELIEVE VECTORIAL HORNEADO ---
    if (cartoShowTerrain && cartoTerrainCache[cartoTheme]) {
      ctx.imageSmoothingEnabled = true;
      ctx.drawImage(cartoTerrainCache[cartoTheme], WORLD_X0, WORLD_Y0, WORLD_W, WORLD_H);
      if (cartoVectorOverlayCache[cartoTheme]) {
        ctx.drawImage(cartoVectorOverlayCache[cartoTheme], WORLD_X0, WORLD_Y0, WORLD_W, WORLD_H);
      }
    } else {
      // Fondo mínimo analítico si se oculta el relieve
      ctx.strokeStyle = theme.grid;
      ctx.lineWidth = 1;
      for (let x = 0; x <= 1080; x += 90) {
        ctx.beginPath(); ctx.moveTo(x, WORLD_Y0); ctx.lineTo(x, WORLD_Y0 + WORLD_H); ctx.stroke();
      }
      for (let y = 0; y <= 760; y += 90) {
        ctx.beginPath(); ctx.moveTo(WORLD_X0, y); ctx.lineTo(WORLD_X0 + WORLD_W, y); ctx.stroke();
      }
    }

    // --- 3. CAPA CIENTÍFICA COGLOD (TIER 1 / 2 / 3) ---
    let cogMap = null;
    if (cartoShowCogLOD) {
      cogMap = computePlayerCogLODMap(biomes, passes);
      drawCogLODLayer(ctx, biomes, cogMap);
    }

    // --- 4. RED DE 30 PASOS INTER-BIOMA & CARAVANAS COMERCIALES ---
    if (cartoShowRoads) {
      drawPassesAndCaravans(ctx, theme, biomes, passes, biomesWeathers, transitById);
    }

    // --- 5. SALAS (162) CON ZOOM SEMÁNTICO INTELIGENTE ---
    if (cartoShowLocations) {
      drawLocationsLayer(ctx, theme, biomes, locations);
    }

    // --- 6. PARTÍCULAS ATMOSFÉRICAS LOCALIZADAS POR MICROCLIMA ---
    if (cartoShowParticles) {
      drawLocalizedAtmosphere(ctx, theme, biomes, biomesWeathers);
    }

    // --- 7. CARTELAS DE LOS 20 BIOMAS ---
    drawBiomeMedallions(ctx, theme, biomes, biomesWeathers, cogMap);

    ctx.restore();

    // --- 8. MARCO CARTOGRÁFICO DE PANTALLA, ROSA DE LOS VIENTOS Y ESCALA DINÁMICA ---
    drawScreenSpaceAtlasFrame(ctx, theme, W, H);

    // Actualizar lectura de zoom/coordenadas y conteo dinámico
    const readout = document.getElementById('carto-coords-readout');
    if (readout) {
      const zoomPct = Math.round(cartoZoom * 100);
      readout.textContent = `X:${Math.round(cartoMouseWorld.x)} Y:${Math.round(cartoMouseWorld.y)} • Zoom ${zoomPct}% • ${Object.keys(biomes).length} Biomas · ${passes.length} Pasos • ${cartoTheme === 'dark' ? 'Nocturno' : 'Pergamino'}`;
    }

    setupCartographyCanvasEvents(canvas);

    if (!cartoAnimFrame) {
      cartoAnimFrame = requestAnimationFrame(() => {
        cartoAnimFrame = null;
        renderCartographyMap2D();
      });
    }
  }

  function drawCogLODLayer(ctx, biomes, cogMap) {
    ctx.save();
    Object.values(biomes).forEach(b => {
      const c = getBiomeCoords(b);
      const tier = cogMap.tiers[b.id] || 3;
      const rad = tier === 1 ? 84 : (tier === 2 ? 70 : 54);
      const fill = tier === 1
        ? 'rgba(245, 158, 11, 0.17)'
        : (tier === 2 ? 'rgba(56, 189, 248, 0.13)' : 'rgba(139, 92, 246, 0.08)');
      const stroke = tier === 1
        ? 'rgba(245, 158, 11, 0.85)'
        : (tier === 2 ? 'rgba(56, 189, 248, 0.65)' : 'rgba(139, 92, 246, 0.35)');

      ctx.fillStyle = fill;
      ctx.beginPath();
      ctx.arc(c.x, c.y, rad, 0, Math.PI * 2);
      ctx.fill();

      ctx.strokeStyle = stroke;
      ctx.lineWidth = tier === 1 ? 2.2 : 1.3;
      ctx.setLineDash(tier === 3 ? [4, 5] : (tier === 2 ? [7, 4] : []));
      ctx.stroke();
      ctx.setLineDash([]);
    });
    ctx.restore();
  }

  function drawPassesAndCaravans(ctx, theme, biomes, passes, biomesWeathers, transitById) {
    ctx.save();
    const passCurves = [];

    passes.forEach((p, idx) => {
      const bFrom = biomes[p.from_biome];
      const bTo = biomes[p.to_biome];
      if (!bFrom || !bTo) return;
      const p1 = getBiomeCoords(bFrom);
      const p2 = getBiomeCoords(bTo);
      const { cx, cy } = computePassControlPoint(p1, p2);
      const st = getPassWeatherState(p, biomesWeathers, transitById);
      const isHovered = hoveredCartoItem && hoveredCartoItem.type === 'pass' && hoveredCartoItem.id === p.id;
      const isSelected = window.selectedCartoNode && window.selectedCartoNode.type === 'pass' && window.selectedCartoNode.id === p.id;

      passCurves[idx] = { p, p1, p2, cx, cy, isBlocked: st.isBlocked };

      const traceCurve = () => {
        ctx.beginPath();
        ctx.moveTo(p1.x, p1.y);
        ctx.quadraticCurveTo(cx, cy, p2.x, p2.y);
      };

      if (st.isBlocked) {
        // Barrera de paso cortado (alta visibilidad CVD-safe)
        ctx.lineWidth = isHovered || isSelected ? 8 : 6;
        ctx.strokeStyle = theme.blockedGlow;
        traceCurve(); ctx.stroke();

        ctx.lineWidth = isHovered || isSelected ? 3.2 : 2.3;
        ctx.strokeStyle = theme.blockedCore;
        ctx.setLineDash([7, 5]);
        traceCurve(); ctx.stroke();
        ctx.setLineDash([]);

        const mx = (p1.x + 2 * cx + p2.x) * 0.25;
        const my = (p1.y + 2 * cy + p2.y) * 0.25;
        const pulse = 1 + Math.sin(cartoPulseTick * 3 + idx) * 0.14;

        ctx.fillStyle = '#dc2626';
        ctx.beginPath();
        ctx.arc(mx, my, 9.5 * pulse, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = '#fff';
        ctx.lineWidth = 1.6;
        ctx.stroke();

        // Barra horizontal blanca estilo señal de paso prohibido
        ctx.fillStyle = '#fff';
        ctx.fillRect(mx - 5, my - 1.6, 10, 3.2);
      } else {
        // Estilizado diferenciado según las 6 tipologías de paso
        if (isHovered || isSelected) {
          ctx.lineWidth = 7.5;
          ctx.strokeStyle = 'rgba(56, 189, 248, 0.35)';
          traceCurve(); ctx.stroke();
        }

        if (p.pass_type === 'maritime_channel') {
          ctx.lineWidth = isHovered || isSelected ? 2.6 : 1.7;
          ctx.strokeStyle = theme.maritimeCore;
          ctx.setLineDash([6, 6]);
          traceCurve(); ctx.stroke();
          ctx.setLineDash([]);
        } else if (p.pass_type === 'high_mountain_pass') {
          ctx.lineWidth = 3.8;
          ctx.strokeStyle = theme.roadCasing;
          traceCurve(); ctx.stroke();
          ctx.lineWidth = 1.8;
          ctx.strokeStyle = theme.mountainPassCore;
          ctx.setLineDash([3, 4]);
          traceCurve(); ctx.stroke();
          ctx.setLineDash([]);
        } else if (p.pass_type === 'forest_trail') {
          ctx.lineWidth = 3.2;
          ctx.strokeStyle = theme.roadCasing;
          traceCurve(); ctx.stroke();
          ctx.lineWidth = 1.6;
          ctx.strokeStyle = theme.forestTrailCore;
          ctx.setLineDash([5, 4]);
          traceCurve(); ctx.stroke();
          ctx.setLineDash([]);
        } else if (p.pass_type === 'wetland_ford') {
          ctx.lineWidth = 3.4;
          ctx.strokeStyle = theme.roadCasing;
          traceCurve(); ctx.stroke();
          ctx.lineWidth = 1.8;
          ctx.strokeStyle = theme.fordCore;
          ctx.setLineDash([2.5, 4.5]);
          traceCurve(); ctx.stroke();
          ctx.setLineDash([]);
        } else if (p.pass_type === 'mine_shaft') {
          ctx.lineWidth = 3.6;
          ctx.strokeStyle = theme.roadCasing;
          traceCurve(); ctx.stroke();
          ctx.lineWidth = 1.8;
          ctx.strokeStyle = theme.mineCore;
          ctx.setLineDash([9, 3]);
          traceCurve(); ctx.stroke();
          ctx.setLineDash([]);
        } else {
          // Calzada real
          ctx.lineWidth = isHovered || isSelected ? 5.2 : 4.2;
          ctx.strokeStyle = theme.roadCasing;
          traceCurve(); ctx.stroke();
          ctx.lineWidth = isHovered || isSelected ? 2.4 : 1.85;
          ctx.strokeStyle = theme.roadCore;
          traceCurve(); ctx.stroke();
        }

        // Mojón de kilometraje (visible al acercar o al posar el cursor)
        if (cartoZoom >= 1.05 || isHovered || isSelected) {
          const mx = (p1.x + 2 * cx + p2.x) * 0.25;
          const my = (p1.y + 2 * cy + p2.y) * 0.25;
          ctx.fillStyle = theme.labelBg;
          ctx.beginPath();
          ctx.roundRect(mx - 15, my - 7.5, 30, 15, 7);
          ctx.fill();
          ctx.strokeStyle = isHovered || isSelected ? '#38bdf8' : theme.neatlineOuter;
          ctx.lineWidth = 1;
          ctx.stroke();
          ctx.fillStyle = theme.labelText;
          ctx.font = '600 7.5px JetBrains Mono, monospace';
          ctx.textAlign = 'center';
          ctx.fillText(`${Number(p.distance_km || 0).toFixed(0)}km`, mx, my + 2.6);
        }
      }
    });

    // Caravanas mercantes animadas únicamente en pasos ABIERTOS
    cartoTradeCaravans.forEach(caravan => {
      const info = passCurves[caravan.passIdx % Math.max(1, passCurves.length)];
      if (!info || info.isBlocked) return;

      caravan.progress = (caravan.progress + caravan.speed * caravan.direction + 1) % 1;
      const t = caravan.progress;
      const omt = 1 - t;
      const x = omt * omt * info.p1.x + 2 * omt * t * info.cx + t * t * info.p2.x;
      const y = omt * omt * info.p1.y + 2 * omt * t * info.cy + t * t * info.p2.y;

      const isShip = info.p.pass_type === 'maritime_channel';
      ctx.fillStyle = isShip ? '#7dd3fc' : '#fde68a';
      ctx.beginPath();
      ctx.arc(x, y, isShip ? 2.5 : 2.2, 0, Math.PI * 2);
      ctx.fill();
    });

    ctx.restore();
  }

  function drawLocationsLayer(ctx, theme, biomes, locations) {
    ctx.save();
    const fallbackBiome = getDefaultBiomeId(biomes);
    const curLocId = getCurLocId() || getDefaultLocId(locations);
    const curLocObj = locations.find(l => l.id === curLocId);
    const playerBiomeId = curLocObj ? curLocObj.region : fallbackBiome;

    const focusedBiomeId =
      (hoveredCartoItem && hoveredCartoItem.type === 'biome' && hoveredCartoItem.id) ||
      (window.selectedCartoNode && window.selectedCartoNode.type === 'biome' && window.selectedCartoNode.id) ||
      (window.selectedCartoNode && window.selectedCartoNode.type === 'location' &&
        (locations.find(l => l.id === window.selectedCartoNode.id) || {}).region) ||
      null;

    const showDetailedGlobal = cartoZoom >= 1.06;

    locations.forEach((loc, idx) => {
      if (!loc._render_coords) return;
      const px = loc._render_coords.x;
      const py = loc._render_coords.y;
      const occCount = (loc.occupants && loc.occupants.length) || 0;
      const isCurrentLoc = loc.id === curLocId;
      const isHovered = hoveredCartoItem && hoveredCartoItem.type === 'location' && hoveredCartoItem.id === loc.id;
      const isSelected = window.selectedCartoNode && window.selectedCartoNode.type === 'location' && window.selectedCartoNode.id === loc.id;
      const isDetailed = showDetailedGlobal || loc.region === focusedBiomeId || loc.region === playerBiomeId || isCurrentLoc || isHovered || isSelected;

      // En vista macro, las salas de biomas no enfocados se muestran como discretas balizas de densidad
      if (!isDetailed) {
        if (occCount > 0) {
          ctx.fillStyle = 'rgba(52, 211, 153, 0.72)';
          ctx.beginPath();
          ctx.arc(px, py, Math.min(4.8, 2.5 + occCount * 0.35), 0, Math.PI * 2);
          ctx.fill();
        } else {
          ctx.fillStyle = cartoTheme === 'parchment' ? 'rgba(92, 64, 34, 0.22)' : 'rgba(148, 163, 184, 0.22)';
          ctx.beginPath();
          ctx.arc(px, py, 2.0, 0, Math.PI * 2);
          ctx.fill();
        }
        return;
      }

      // Línea sutil de anclaje al centro del bioma
      const b = biomes[loc.region];
      if (b && (loc.region === focusedBiomeId || cartoZoom >= 1.2)) {
        const bc = getBiomeCoords(b);
        ctx.strokeStyle = cartoTheme === 'parchment' ? 'rgba(92, 64, 34, 0.22)' : 'rgba(148, 163, 184, 0.18)';
        ctx.lineWidth = 0.85;
        ctx.beginPath();
        ctx.moveTo(bc.x, bc.y);
        ctx.lineTo(px, py);
        ctx.stroke();
      }

      // Halo de actividad viva
      if (occCount > 0) {
        const pulseR = 8.5 + Math.sin(cartoPulseTick * 3 + idx * 0.7) * 2.5;
        ctx.fillStyle = 'rgba(16, 185, 129, 0.24)';
        ctx.beginPath();
        ctx.arc(px, py, pulseR, 0, Math.PI * 2);
        ctx.fill();
      }

      // Baliza dorada del jugador ("Tú estás aquí")
      if (isCurrentLoc) {
        ctx.strokeStyle = '#f59e0b';
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        ctx.arc(px, py, 12.5 + Math.sin(cartoPulseTick * 4) * 2.2, 0, Math.PI * 2);
        ctx.stroke();
      }

      // Color y forma vectorial por tipo de sala (sin emojis borrosos)
      let fillCol = '#10b981';
      let strokeCol = '#ecfdf5';
      if (loc.space_type === 'private') {
        fillCol = '#d97706'; strokeCol = '#fef3c7';
      } else if (loc.space_type === 'commercial') {
        fillCol = '#0284c7'; strokeCol = '#e0f2fe';
      }
      if (isCurrentLoc) { fillCol = '#f59e0b'; strokeCol = '#ffffff'; }
      else if (isSelected) { fillCol = '#38bdf8'; strokeCol = '#fde68a'; }
      else if (isHovered) { fillCol = '#ffffff'; strokeCol = '#f59e0b'; }

      const r = isSelected || isHovered || isCurrentLoc ? 7.2 : 5.4;
      ctx.fillStyle = fillCol;
      ctx.strokeStyle = strokeCol;
      ctx.lineWidth = isSelected || isCurrentLoc ? 2 : 1.25;

      ctx.beginPath();
      if (loc.space_type === 'public') {
        // Rombo heráldico para plazas y santuarios
        ctx.moveTo(px, py - r - 1);
        ctx.lineTo(px + r + 1, py);
        ctx.lineTo(px, py + r + 1);
        ctx.lineTo(px - r - 1, py);
        ctx.closePath();
      } else if (loc.space_type === 'commercial') {
        // Cuadrado redondeado para comercios y talleres
        ctx.roundRect(px - r, py - r, r * 2, r * 2, 2.2);
      } else {
        // Círculo para residencias privadas
        ctx.arc(px, py, r, 0, Math.PI * 2);
      }
      ctx.fill();
      ctx.stroke();

      // Contador de ocupantes sobre la sala
      if (occCount > 0) {
        ctx.fillStyle = isHovered ? '#0f172a' : '#ffffff';
        ctx.font = '700 7px JetBrains Mono, monospace';
        ctx.textAlign = 'center';
        ctx.fillText(String(occCount), px, py + 2.4);
      }

      // Etiqueta con halo a zoom táctico alto o selección
      if (cartoZoom >= 1.48 || isCurrentLoc || isSelected) {
        const shortTitle = loc.name.length > 22 ? loc.name.slice(0, 21) + '…' : loc.name;
        ctx.font = `${isCurrentLoc ? '700' : '600'} 8.5px Inter, sans-serif`;
        ctx.textAlign = 'center';
        ctx.lineWidth = 3;
        ctx.strokeStyle = theme.halo;
        ctx.strokeText(shortTitle, px, py - r - 5);
        ctx.fillStyle = isCurrentLoc ? '#fde68a' : theme.labelText;
        ctx.fillText(shortTitle, px, py - r - 5);
      }
    });

    ctx.restore();
  }

  function drawLocalizedAtmosphere(ctx, theme, biomes, biomesWeathers) {
    ctx.save();
    Object.values(biomes).forEach(b => {
      const bw = biomesWeathers[b.id];
      const wid = bw ? bw.weather_id : 'despejado';
      const c = getBiomeCoords(b);
      const isVolc = b.id === 'volcan' || b.id === 'ceniza';
      if (!['nieve', 'tormenta', 'niebla', 'lluvia_suave', 'ola_calor'].includes(wid) && !isVolc) return;

      for (let i = 0; i < 8; i++) {
        const p = cartoWeatherParticles[(b.id.charCodeAt(0) * 7 + i * 11) % cartoWeatherParticles.length];
        const t = cartoPulseTick * p.speed + p.phase;
        const px = c.x + p.ox * 0.7 + Math.sin(t) * 14;
        const py = c.y + ((p.oy + t * 18) % 100) - 50;

        if (wid === 'nieve') {
          ctx.fillStyle = cartoTheme === 'parchment' ? 'rgba(255,255,255,0.85)' : 'rgba(224,242,254,0.75)';
          ctx.beginPath();
          ctx.arc(px, py, p.size * 0.9, 0, Math.PI * 2);
          ctx.fill();
        } else if (wid === 'tormenta' || wid === 'lluvia_suave') {
          ctx.strokeStyle = wid === 'tormenta' ? 'rgba(125,211,252,0.55)' : 'rgba(147,197,253,0.40)';
          ctx.lineWidth = 1.1;
          ctx.beginPath();
          ctx.moveTo(px, py);
          ctx.lineTo(px - 3, py + 7);
          ctx.stroke();
        } else if (wid === 'niebla') {
          ctx.fillStyle = cartoTheme === 'parchment' ? 'rgba(248,245,235,0.28)' : 'rgba(203,213,225,0.12)';
          ctx.beginPath();
          ctx.ellipse(px, py, 18, 7, 0, 0, Math.PI * 2);
          ctx.fill();
        } else if (isVolc || wid === 'ola_calor') {
          const pyUp = c.y + 42 - ((t * 14 + i * 13) % 84);
          ctx.fillStyle = isVolc ? 'rgba(251, 146, 60, 0.75)' : 'rgba(245, 158, 11, 0.45)';
          ctx.beginPath();
          ctx.arc(px, pyUp, p.size * 0.75, 0, Math.PI * 2);
          ctx.fill();
        }
      }
    });
    ctx.restore();
  }

  function drawBiomeMedallions(ctx, theme, biomes, biomesWeathers, cogMap) {
    ctx.save();
    Object.values(biomes).forEach(b => {
      const c = getBiomeCoords(b);
      const cx = c.x;
      const cy = c.y;
      const isHovered = hoveredCartoItem && hoveredCartoItem.type === 'biome' && hoveredCartoItem.id === b.id;
      const isSelected = window.selectedCartoNode && window.selectedCartoNode.type === 'biome' && window.selectedCartoNode.id === b.id;
      const bw = biomesWeathers[b.id] || { weather_icon: '☀️', weather_name: 'Despejado', temperature: 16.0, weather_id: 'despejado' };
      const hasSevere = ['nieve', 'tormenta', 'ola_calor', 'viento_fuerte', 'niebla'].includes(bw.weather_id);
      const pop = cartoBiomePopulation[b.id] || 0;

      // Alerta climática perimetral discreta
      if (hasSevere && cartoShowWeather) {
        ctx.strokeStyle = `rgba(239, 68, 68, ${0.42 + Math.sin(cartoPulseTick * 2.5) * 0.22})`;
        ctx.lineWidth = 1.6;
        ctx.setLineDash([4, 4]);
        ctx.beginPath();
        ctx.ellipse(cx, cy, 62, 26, 0, 0, Math.PI * 2);
        ctx.stroke();
        ctx.setLineDash([]);
      }

      const cardW = 114;
      const cardH = cartoShowWeather ? 38 : 24;
      const x0 = cx - cardW * 0.5;
      const y0 = cy - cardH * 0.5;

      // Sombra proyectada sutil
      ctx.fillStyle = cartoTheme === 'parchment' ? 'rgba(44, 29, 17, 0.22)' : 'rgba(0, 0, 0, 0.55)';
      ctx.beginPath();
      ctx.roundRect(x0 + 2, y0 + 2.5, cardW, cardH, 6);
      ctx.fill();

      // Placa arquitectónica limpia
      ctx.fillStyle = isSelected ? theme.labelBgSelected : theme.labelBg;
      ctx.beginPath();
      ctx.roundRect(x0, y0, cardW, cardH, 6);
      ctx.fill();

      ctx.strokeStyle = isSelected ? '#f59e0b' : (isHovered ? '#38bdf8' : (b.color || '#94a3b8'));
      ctx.lineWidth = isSelected ? 2.1 : (isHovered ? 1.7 : 1.15);
      ctx.stroke();

      // Barra lateral de acento cromático del bioma
      ctx.fillStyle = b.color || '#38bdf8';
      ctx.beginPath();
      ctx.roundRect(x0, y0, 4.2, cardH, [6, 0, 0, 6]);
      ctx.fill();

      // Título en Cinzel serif legible
      ctx.fillStyle = theme.labelText;
      ctx.font = '700 9.4px Cinzel, Georgia, serif';
      ctx.textAlign = 'left';
      const titleText = b.short_name || b.name;
      ctx.fillText(titleText.length > 17 ? titleText.slice(0, 16) + '…' : titleText, x0 + 9, y0 + 14.5);

      // Fila inferior: Microclima + Población viva (+ Tier CogLOD si está activo)
      if (cartoShowWeather) {
        const temp = typeof bw.temperature === 'number' ? bw.temperature : 16.0;
        const tempCol = temp < 0
          ? (cartoTheme === 'parchment' ? '#0369a1' : '#38bdf8')
          : (temp > 26
            ? (cartoTheme === 'parchment' ? '#b91c1c' : '#f87171')
            : (cartoTheme === 'parchment' ? '#15803d' : '#34d399'));
        ctx.font = '700 8.5px JetBrains Mono, monospace';
        ctx.fillStyle = tempCol;
        ctx.textAlign = 'left';
        ctx.fillText(`${bw.weather_icon || '☀️'} ${temp > 0 ? '+' : ''}${temp.toFixed(1)}°C`, x0 + 9, y0 + 30);

        ctx.fillStyle = theme.labelSub;
        ctx.textAlign = 'right';
        const rightTag = cogMap ? `T${cogMap.tiers[b.id] || 3} · ${pop}👥` : `${pop} 👥`;
        ctx.fillText(rightTag, x0 + cardW - 6, y0 + 30);
      }
    });
    ctx.restore();
  }

  // --- MARCO FIJO DE PANTALLA, ROSA DE LOS VIENTOS Y ESCALA DINÁMICA ---
  function drawScreenSpaceAtlasFrame(ctx, theme, W, H) {
    ctx.save();

    // 1. Doble filete cartográfico perimetral (Neatline)
    ctx.strokeStyle = theme.neatlineOuter;
    ctx.lineWidth = 1.6;
    ctx.strokeRect(6, 6, W - 12, H - 12);

    ctx.strokeStyle = theme.neatlineInner;
    ctx.lineWidth = 0.8;
    ctx.strokeRect(10, 10, W - 20, H - 20);

    // 2. Rosa de los Vientos Vectorial de 16 Puntas (esquina superior derecha)
    drawVectorCompassRose(ctx, theme, W - 58, 60, 34);

    // 3. Escala Gráfica Dinámica (ajustada en vivo al zoom actual)
    const kmPerWorldPx = 4.5 / 145; // ~0.031 km/px derivado de las distancias reales entre biomas
    const targetScreenPx = 110;
    const rawKm = (targetScreenPx / cartoZoom) * kmPerWorldPx;
    const niceSteps = [1, 2, 5, 10, 15, 20, 30, 50];
    let niceKm = niceSteps[0];
    for (let i = 0; i < niceSteps.length; i++) {
      if (niceSteps[i] <= rawKm * 1.35) niceKm = niceSteps[i];
    }
    const barPx = Math.max(54, Math.min(165, (niceKm / kmPerWorldPx) * cartoZoom));
    drawDynamicScaleBar(ctx, theme, W - barPx - 22, H - 48, barPx, niceKm);

    // 4. Cartela de título discreta centrada abajo (nunca pisa controles ni biomas)
    if (W > 760) {
      const bw = 270;
      const bh = 28;
      const bx = (W - bw) * 0.5;
      const by = H - bh - 14;
      ctx.fillStyle = theme.labelBg;
      ctx.beginPath();
      ctx.roundRect(bx, by, bw, bh, 5);
      ctx.fill();
      ctx.strokeStyle = theme.neatlineOuter;
      ctx.lineWidth = 1;
      ctx.stroke();

      const wd = getWD();
      const bCnt = Object.keys(wd.spatial_biomes || {}).length;
      const lCnt = (wd.locations || []).length;
      const pCnt = (wd.plots || []).length;
      const nCnt = (wd.npcs || []).length;
      const atlasTitle = String(wd.world_name || 'ATLAS COGNITIVO').split('[')[0].trim().toUpperCase().slice(0, 28);
      ctx.fillStyle = theme.titleFill;
      ctx.font = '700 10.5px Cinzel, Georgia, serif';
      ctx.textAlign = 'center';
      ctx.fillText(atlasTitle || 'ATLAS COGNITIVO', W * 0.5, by + 13);

      ctx.fillStyle = theme.titleSub;
      ctx.font = '600 7.0px JetBrains Mono, monospace';
      ctx.fillText(`ATLAS v2 • ${bCnt} BIOMAS • ${lCnt} SALAS • ${pCnt} SOLARES • ${nCnt} NPCs`, W * 0.5, by + 23.5);
    }

    ctx.restore();
  }

  function drawVectorCompassRose(ctx, theme, cx, cy, R) {
    ctx.save();
    // Disco sutil tras la rosa
    ctx.fillStyle = theme.labelBg;
    ctx.beginPath();
    ctx.arc(cx, cy, R + 12, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = theme.neatlineOuter;
    ctx.lineWidth = 1.4;
    ctx.stroke();

    ctx.strokeStyle = theme.neatlineInner;
    ctx.lineWidth = 0.8;
    ctx.beginPath();
    ctx.arc(cx, cy, R + 7, 0, Math.PI * 2);
    ctx.stroke();

    for (let i = 0; i < 16; i++) {
      const a = (i * Math.PI) / 8 - Math.PI / 2;
      const isCard = i % 4 === 0;
      const isSemi = i % 2 === 0;
      const len = isCard ? R : (isSemi ? R * 0.72 : R * 0.48);
      const halfW = isCard ? 5.2 : 3.0;
      const tx = cx + Math.cos(a) * len;
      const ty = cy + Math.sin(a) * len;
      const p1x = cx + Math.cos(a + Math.PI / 2) * halfW;
      const p1y = cy + Math.sin(a + Math.PI / 2) * halfW;
      const p2x = cx + Math.cos(a - Math.PI / 2) * halfW;
      const p2y = cy + Math.sin(a - Math.PI / 2) * halfW;

      ctx.fillStyle = isCard ? theme.compassLight : theme.neatlineOuter;
      ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(tx, ty); ctx.lineTo(p1x, p1y); ctx.closePath(); ctx.fill();
      ctx.fillStyle = theme.compassDark;
      ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(tx, ty); ctx.lineTo(p2x, p2y); ctx.closePath(); ctx.fill();
    }

    // Punto cardinal Norte destacado
    ctx.fillStyle = '#ef4444';
    ctx.beginPath();
    ctx.arc(cx, cy, 3, 0, Math.PI * 2);
    ctx.fill();

    ctx.font = '700 8.5px Cinzel, Georgia, serif';
    ctx.textAlign = 'center';
    ctx.fillStyle = theme.titleFill;
    ctx.fillText('N', cx, cy - R - 1.5);
    ctx.fillStyle = theme.titleSub;
    ctx.fillText('S', cx, cy + R + 9);
    ctx.fillText('E', cx + R + 7, cy + 3);
    ctx.fillText('O', cx - R - 7, cy + 3);
    ctx.restore();
  }

  function drawDynamicScaleBar(ctx, theme, x, y, widthPx, kmTotal) {
    ctx.save();
    ctx.fillStyle = theme.labelBg;
    ctx.beginPath();
    ctx.roundRect(x - 8, y - 16, widthPx + 16, 26, 4);
    ctx.fill();
    ctx.strokeStyle = theme.neatlineInner;
    ctx.lineWidth = 0.8;
    ctx.stroke();

    const segs = 4;
    const sw = widthPx / segs;
    for (let i = 0; i < segs; i++) {
      ctx.fillStyle = i % 2 === 0 ? theme.scaleFillA : theme.scaleFillB;
      ctx.fillRect(x + i * sw, y, sw, 4);
    }
    ctx.strokeStyle = theme.neatlineOuter;
    ctx.lineWidth = 0.9;
    ctx.strokeRect(x, y, widthPx, 4);

    ctx.fillStyle = theme.scaleText;
    ctx.font = '700 7.5px JetBrains Mono, monospace';
    ctx.textAlign = 'left';
    ctx.fillText('0', x, y - 4);
    ctx.textAlign = 'center';
    ctx.fillText(`${(kmTotal / 2).toFixed(kmTotal < 5 ? 1 : 0)} km`, x + widthPx * 0.5, y - 4);
    ctx.textAlign = 'right';
    ctx.fillText(`${kmTotal} km`, x + widthPx, y - 4);
    ctx.restore();
  }

  // --- HIT-TESTING & TOOLTIP FLOTANTE ---
  function findHoveredCartoEntity(worldX, worldY) {
    const biomes = getWD().spatial_biomes || {};
    const passes = getWD().spatial_passes || [];
    const locations = getWD().locations || [];

    // 1. Salas cercanas (prioridad en zoom táctico o sobre su bioma)
    if (cartoShowLocations) {
      const hitRad = cartoZoom >= 1.06 ? 12 : 9;
      let bestLoc = null;
      let bestDist = hitRad;
      for (let i = 0; i < locations.length; i++) {
        const loc = locations[i];
        if (!loc._render_coords) continue;
        const d = Math.hypot(loc._render_coords.x - worldX, loc._render_coords.y - worldY);
        if (d < bestDist) {
          bestDist = d;
          bestLoc = loc;
        }
      }
      if (bestLoc) return { type: 'location', id: bestLoc.id };
    }

    // 2. Placas de Biomas
    for (const b of Object.values(biomes)) {
      const c = getBiomeCoords(b);
      if (Math.abs(worldX - c.x) <= 58 && Math.abs(worldY - c.y) <= 22) {
        return { type: 'biome', id: b.id };
      }
    }

    // 3. Pasos Inter-Bioma (muestreo sobre curva Bézier)
    if (cartoShowRoads) {
      for (let i = 0; i < passes.length; i++) {
        const p = passes[i];
        const b1 = biomes[p.from_biome];
        const b2 = biomes[p.to_biome];
        if (!b1 || !b2) continue;
        const p1 = getBiomeCoords(b1);
        const p2 = getBiomeCoords(b2);
        const { cx, cy } = computePassControlPoint(p1, p2);
        for (let s = 1; s <= 7; s++) {
          const t = s / 8;
          const omt = 1 - t;
          const qx = omt * omt * p1.x + 2 * omt * t * cx + t * t * p2.x;
          const qy = omt * omt * p1.y + 2 * omt * t * cy + t * t * p2.y;
          if (Math.hypot(qx - worldX, qy - worldY) <= 10) {
            return { type: 'pass', id: p.id };
          }
        }
      }
    }

    return null;
  }

  function updateHoverTooltip(item, mx, my, W, H) {
    const tip = document.getElementById('carto-hover-tooltip');
    if (!tip) return;
    if (!item) {
      tip.style.display = 'none';
      return;
    }

    const esc = (s) => (typeof escapeHtmlUI === 'function' ? escapeHtmlUI(s) : String(s || ''));
    const biomes = getWD().spatial_biomes || {};
    const passes = getWD().spatial_passes || [];
    const locations = getWD().locations || [];
    const chronos = getWD().chronos || {};
    const biomesWeathers = chronos.all_biomes || {};
    const transitById = {};
    if (chronos.transit_matrix && Array.isArray(chronos.transit_matrix.passes)) {
      chronos.transit_matrix.passes.forEach(p => { transitById[p.id] = p; });
    }

    let content = '';
    if (item.type === 'location') {
      const loc = locations.find(l => l.id === item.id);
      if (!loc) { tip.style.display = 'none'; return; }
      const b = biomes[loc.region];
      const occ = (loc.occupants && loc.occupants.length) || 0;
      content = `
        <div style="font-weight:700; color:#fef08a;">${esc(loc.name)}</div>
        <div style="color:#94a3b8; font-size:0.68rem;">${esc(b ? b.short_name : loc.region)} • ${esc((loc.space_type || '').toUpperCase())}</div>
        <div style="margin-top:0.25rem; color:#34d399; font-family:var(--font-mono); font-size:0.69rem;">👥 ${occ} presentes ${loc.owner_npc ? '• Titular: ' + esc(loc.owner_npc) : ''}</div>`;
    } else if (item.type === 'biome') {
      const b = biomes[item.id];
      if (!b) { tip.style.display = 'none'; return; }
      const bw = biomesWeathers[b.id] || { weather_icon: '☀️', weather_name: 'Despejado', temperature: 16.0, wind_kmh: 10 };
      const pop = cartoBiomePopulation[b.id] || 0;
      const roomsN = (cartoLocationsByBiome[b.id] || []).length;
      content = `
        <div style="font-weight:700; color:#fef08a;">${esc(b.icon)} ${esc(b.name)}</div>
        <div style="color:#cbd5e1; font-size:0.69rem; margin-top:0.15rem;">${esc(bw.weather_icon)} ${esc(bw.weather_name)} (${bw.temperature > 0 ? '+' : ''}${Number(bw.temperature || 16).toFixed(1)}°C • 💨 ${bw.wind_kmh || 10} km/h)</div>
        <div style="color:#94a3b8; font-family:var(--font-mono); font-size:0.67rem; margin-top:0.2rem;">${roomsN} salas • ${pop} habitantes • Refugio: ${esc(b.refuge_name)}</div>`;
    } else if (item.type === 'pass') {
      const p = passes.find(x => x.id === item.id);
      if (!p) { tip.style.display = 'none'; return; }
      const st = getPassWeatherState(p, biomesWeathers, transitById);
      const b1 = biomes[p.from_biome];
      const b2 = biomes[p.to_biome];
      content = `
        <div style="font-weight:700; color:${st.isBlocked ? '#fca5a5' : '#38bdf8'};">${st.isBlocked ? '⛔' : '🛤️'} ${esc(p.name)}</div>
        <div style="color:#cbd5e1; font-size:0.68rem;">${esc(b1 ? b1.short_name : p.from_biome)} ⇄ ${esc(b2 ? b2.short_name : p.to_biome)} • ${Number(p.distance_km || 0).toFixed(1)} km</div>
        <div style="color:${st.isBlocked ? '#fda4af' : '#34d399'}; font-size:0.67rem; margin-top:0.2rem;">${st.isBlocked ? esc(st.reason) : '🟢 Ruta transitable y activa.'}</div>`;
    }

    tip.innerHTML = content;
    tip.style.display = 'block';
    const left = mx + 16 + 260 > W ? Math.max(12, mx - 275) : mx + 16;
    const top = my + 16 + 95 > H ? Math.max(58, my - 98) : my + 16;
    tip.style.left = `${left}px`;
    tip.style.top = `${top}px`;
  }

  // --- INTERACCIÓN DE RATÓN Y TECLADO ---
  function setupCartographyCanvasEvents(canvas) {
    if (canvas._hasCartoEvents) return;
    canvas._hasCartoEvents = true;

    canvas.addEventListener('mousedown', (e) => {
      isCartoDragging = true;
      cartoAnimatingCam = false;
      cartoDragDist = 0;
      cartoDragStartX = e.clientX - cartoPanX;
      cartoDragStartY = e.clientY - cartoPanY;
      canvas.style.cursor = 'grabbing';
    });

    window.addEventListener('mouseup', () => {
      isCartoDragging = false;
      if (canvas) canvas.style.cursor = hoveredCartoItem ? 'pointer' : 'grab';
    });

    window.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        const wrap = document.getElementById('carto-map-wrap');
        if (wrap && wrap.classList.contains('fullscreen-atlas')) {
          toggleAtlasFullscreen();
        }
      }
    });

    canvas.addEventListener('mouseleave', () => {
      hoveredCartoItem = null;
      updateHoverTooltip(null, 0, 0, 0, 0);
    });

    canvas.addEventListener('mousemove', (e) => {
      const rect = canvas.getBoundingClientRect();
      const mx = e.clientX - rect.left;
      const my = e.clientY - rect.top;
      const W = rect.width || 1100;
      const H = rect.height || 720;

      if (isCartoDragging) {
        const nextPanX = e.clientX - cartoDragStartX;
        const nextPanY = e.clientY - cartoDragStartY;
        cartoDragDist += Math.hypot(nextPanX - cartoPanX, nextPanY - cartoPanY);
        cartoPanX = cartoTargetPanX = nextPanX;
        cartoPanY = cartoTargetPanY = nextPanY;
        updateHoverTooltip(null, 0, 0, 0, 0);
        return;
      }

      const wpt = screenToWorld(mx, my, W, H);
      cartoMouseWorld = wpt;
      const found = findHoveredCartoEntity(wpt.x, wpt.y);
      hoveredCartoItem = found;
      canvas.style.cursor = found ? 'pointer' : 'grab';
      updateHoverTooltip(found, mx, my, W, H);
    });

    canvas.addEventListener('click', () => {
      if (cartoDragDist > 6) return;
      if (hoveredCartoItem) {
        window.selectedCartoNode = hoveredCartoItem;
        inspectCartographyNode(window.selectedCartoNode);
      }
    });

    canvas.addEventListener('wheel', (e) => {
      e.preventDefault();
      const rect = canvas.getBoundingClientRect();
      const mx = e.clientX - rect.left;
      const my = e.clientY - rect.top;
      const W = rect.width || 1100;
      const H = rect.height || 720;
      const before = screenToWorld(mx, my, W, H);

      const factor = e.deltaY < 0 ? 1.15 : 0.87;
      const newZoom = Math.max(0.48, Math.min(3.2, cartoZoom * factor));
      cartoAnimatingCam = false;
      cartoZoom = cartoTargetZoom = newZoom;
      // Mantener el punto bajo el cursor fijo en pantalla
      cartoPanX = cartoTargetPanX = mx - W * 0.5 - (before.x - WORLD_CX) * cartoZoom;
      cartoPanY = cartoTargetPanY = my - H * 0.5 - (before.y - WORLD_CY) * cartoZoom;
    }, { passive: false });
  }

  // --- CONTROLES PÚBLICOS DE LA BARRA DE CARTOGRAFÍA ---
  function zoomCartographyMap(factor) {
    cartoTargetZoom = Math.max(0.48, Math.min(3.2, cartoTargetZoom * factor));
    cartoAnimatingCam = true;
    renderCartographyMap2D();
  }

  function resetCartographyMap() {
    fitCartographyMapToScreen(true);
    const sel = document.getElementById('carto-jump-biome');
    if (sel) sel.value = 'fit';
    renderCartographyMap2D();
  }

  function toggleAtlasFullscreen() {
    const wrap = document.getElementById('carto-map-wrap') || document.querySelector('.canvas-map-wrap');
    if (!wrap) return;
    wrap.classList.toggle('fullscreen-atlas');
    const btn = document.getElementById('btn-toggle-atlas-fullscreen');
    if (btn) {
      btn.textContent = wrap.classList.contains('fullscreen-atlas') ? '🗗 Salir (ESC)' : '🗖 Panorámico';
    }
    setTimeout(() => {
      fitCartographyMapToScreen(false);
      renderCartographyMap2D();
    }, 80);
  }

  function toggleCartoTheme() {
    cartoTheme = cartoTheme === 'dark' ? 'parchment' : 'dark';
    const wrap = document.getElementById('carto-map-wrap');
    if (wrap) wrap.classList.toggle('theme-parchment', cartoTheme === 'parchment');
    const btn = document.getElementById('btn-carto-theme');
    if (btn) btn.textContent = cartoTheme === 'dark' ? '📜 Pergamino' : '🌙 Nocturno';
    renderCartographyMap2D();
  }

  function toggleCartoLegend() {
    const body = document.getElementById('carto-legend-body');
    const btn = document.getElementById('btn-toggle-legend');
    if (!body) return;
    const hidden = body.style.display === 'none';
    body.style.display = hidden ? 'flex' : 'none';
    if (btn) btn.textContent = hidden ? '▾' : '▸';
  }

  function toggleMapLayer(layer) {
    const getChk = (id) => { const el = document.getElementById(id); return el ? el.checked : true; };
    if (layer === 'roads') cartoShowRoads = getChk('chk-map-roads');
    if (layer === 'weather') cartoShowWeather = getChk('chk-map-weather');
    if (layer === 'locations') cartoShowLocations = getChk('chk-map-locations');
    if (layer === 'terrain') cartoShowTerrain = getChk('chk-map-terrain');
    if (layer === 'particles') cartoShowParticles = getChk('chk-map-particles');
    if (layer === 'coglod') cartoShowCogLOD = getChk('chk-map-coglod');
    renderCartographyMap2D();
  }

  function jumpCameraToBiome(biomeId) {
    if (biomeId === 'fit') {
      resetCartographyMap();
      return;
    }
    const biomes = getWD().spatial_biomes || {};
    const b = biomes[biomeId];
    if (!b) return;
    const c = getBiomeCoords(b);

    window.selectedCartoNode = { type: 'biome', id: biomeId };
    inspectCartographyNode(window.selectedCartoNode);

    cartoTargetZoom = 1.65;
    cartoTargetPanX = (WORLD_CX - c.x) * cartoTargetZoom;
    cartoTargetPanY = (WORLD_CY - c.y) * cartoTargetZoom;
    cartoAnimatingCam = true;
    renderCartographyMap2D();
  }

  function focusCartographyPass(passId) {
    const biomes = getWD().spatial_biomes || {};
    const passes = getWD().spatial_passes || [];
    const p = passes.find(x => x.id === passId);
    if (!p) return;
    const b1 = biomes[p.from_biome];
    const b2 = biomes[p.to_biome];
    if (!b1 || !b2) return;
    const c1 = getBiomeCoords(b1);
    const c2 = getBiomeCoords(b2);
    const mx = (c1.x + c2.x) * 0.5;
    const my = (c1.y + c2.y) * 0.5;

    window.selectedCartoNode = { type: 'pass', id: passId };
    inspectCartographyNode(window.selectedCartoNode);

    cartoTargetZoom = 1.45;
    cartoTargetPanX = (WORLD_CX - mx) * cartoTargetZoom;
    cartoTargetPanY = (WORLD_CY - my) * cartoTargetZoom;
    cartoAnimatingCam = true;
    renderCartographyMap2D();
  }

  function exportCartographyPNG() {
    const canvas = document.getElementById('canvas-cartography-2d');
    if (!canvas) return;
    try {
      const tick = (getWD().chronos && getWD().chronos.tick) || 0;
      const link = document.createElement('a');
      link.download = `aethelgard_atlas_${cartoTheme}_tick${tick}.png`;
      link.href = canvas.toDataURL('image/png');
      link.click();
      if (typeof showPhase2Toast === 'function') {
        showPhase2Toast(`📸 Atlas exportado: ${link.download}`);
      }
    } catch (e) {
      console.warn('Error exportando atlas PNG:', e);
    }
  }

  // --- INSPECTOR LATERAL (BIOMA, SALA O PASO) ---
  function inspectCartographyNode(nodeRef) {
    if (!nodeRef) return;
    const biomes = getWD().spatial_biomes || {};
    const passes = getWD().spatial_passes || [];
    const locations = getWD().locations || [];
    const chronos = getWD().chronos || {};
    const biomesWeathers = chronos.all_biomes || {};
    const transitById = {};
    if (chronos.transit_matrix && Array.isArray(chronos.transit_matrix.passes)) {
      chronos.transit_matrix.passes.forEach(p => { transitById[p.id] = p; });
    }

    const titleEl = document.getElementById('carto-node-title');
    const tagEl = document.getElementById('carto-node-tag');
    const descEl = document.getElementById('carto-node-desc');
    const wIcon = document.getElementById('carto-node-weather-icon');
    const wName = document.getElementById('carto-node-weather-name');
    const wDesc = document.getElementById('carto-node-weather-desc');
    const wTemp = document.getElementById('carto-node-weather-temp');
    const occList = document.getElementById('carto-occupants-list');
    const evalBox = document.getElementById('carto-travel-evaluation-box');
    const evalText = document.getElementById('carto-travel-evaluation-text');
    const btnTravel = document.getElementById('btn-carto-travel');
    if (!titleEl) return;

    const esc = (s) => (typeof escapeHtmlUI === 'function' ? escapeHtmlUI(s) : (typeof window._escHtml === 'function' ? window._escHtml(s) : String(s || '')));
    const fallbackBiome = getDefaultBiomeId(biomes);
    const fallbackLoc = getDefaultLocId(locations);
    let targetBiomeId = fallbackBiome;
    let locIdToTravel = fallbackLoc;

    const renderOccupantChips = (names) => {
      if (!names || names.length === 0) {
        occList.innerHTML = '<span style="color:#64748b; font-style:italic;">No hay habitantes presentes en este instante.</span>';
        return;
      }
      occList.innerHTML = names.map(name => {
        const nObj = (getWD().npcs || []).find(n => n.name === name) || { name, role: 'Habitante' };
        return `<span style="display:inline-flex; align-items:center; gap:0.3rem; background:var(--bg-card); border:1px solid var(--border-color); padding:2px 7px; border-radius:4px; font-size:0.73rem; color:#fff;">
          <a href="javascript:void(0)" data-npc="${esc(name)}" onclick="openNPCBrainModal(this.getAttribute('data-npc'))" style="color:#38bdf8; text-decoration:none; font-weight:700;" title="Abrir Inspector Cerebral de ${esc(name)}">🧠 ${esc(name)}</a>
          <span style="color:#94a3b8;">(${esc(nObj.role)})</span>
          <a href="javascript:void(0)" data-npc="${esc(name)}" onclick="selectWhisperTarget(this.getAttribute('data-npc')); switchTab('chat-tab');" style="color:#fbbf24; text-decoration:none;" title="Hablar con ${esc(name)}">💬</a>
        </span>`;
      }).join('');
    };

    if (nodeRef.type === 'pass') {
      const p = passes.find(x => x.id === nodeRef.id);
      if (!p) return;
      const b1 = biomes[p.from_biome] || biomes[fallbackBiome];
      const b2 = biomes[p.to_biome] || biomes[fallbackBiome];
      const st = getPassWeatherState(p, biomesWeathers, transitById);
      targetBiomeId = b2.id;
      const destLocs = cartoLocationsByBiome[b2.id] || [];
      locIdToTravel = destLocs[0] ? destLocs[0].id : fallbackLoc;

      titleEl.textContent = `${st.isBlocked ? '⛔' : '🛤️'} ${p.name}`;
      tagEl.className = `loc-tag ${st.isBlocked ? 'tag-private' : 'tag-public'}`;
      tagEl.textContent = `${Number(p.distance_km || 0).toFixed(1)} km • ${st.isBlocked ? 'CORTADO' : 'ABIERTO'}`;
      descEl.textContent = `Conecta ${b1.short_name} con ${b2.short_name}. ${st.isBlocked ? st.reason : 'Tránsito comercial y peatonal expedito.'}`;
      renderOccupantChips([]);
    } else if (nodeRef.type === 'location') {
      const loc = locations.find(l => l.id === nodeRef.id) || locations[0];
      if (!loc) return;
      targetBiomeId = loc.region;
      locIdToTravel = loc.id;
      const b = biomes[loc.region] || {};

      if (typeof getLocationBadgeSVG === 'function') {
        titleEl.innerHTML = `<div style="display:flex; align-items:center; gap:0.55rem;"><div style="width:28px; height:28px; flex-shrink:0;">${getLocationBadgeSVG(loc, 28)}</div><span>${esc(loc.name)}</span></div>`;
      } else {
        titleEl.textContent = loc.name;
      }
      tagEl.className = `loc-tag ${loc.space_type === 'public' ? 'tag-public' : (loc.space_type === 'commercial' ? 'tag-commercial' : 'tag-private')}`;
      tagEl.textContent = `${b.short_name || loc.region} • ${(loc.space_type || '').toUpperCase()}`;
      descEl.textContent = loc.description || 'Ubicación detallada del escenario activo.';
      renderOccupantChips(loc.occupants || []);
    } else {
      const b = biomes[nodeRef.id] || biomes[fallbackBiome];
      if (!b) return;
      targetBiomeId = b.id;
      const locsInBiome = cartoLocationsByBiome[b.id] || locations.filter(l => l.region === b.id);
      const centralLoc = locsInBiome.find(l => l.space_type === 'public') || locsInBiome[0];
      locIdToTravel = centralLoc ? centralLoc.id : fallbackLoc;

      titleEl.textContent = `${b.icon} ${b.name}`;
      tagEl.className = 'loc-tag tag-public';
      tagEl.textContent = `Bioma • ${locsInBiome.length} Salas`;
      descEl.textContent = `${b.description} Refugio ante temporal: '${b.refuge_name}'.`;

      const occSet = [];
      locsInBiome.forEach(l => (l.occupants || []).forEach(n => { if (!occSet.includes(n)) occSet.push(n); }));
      renderOccupantChips(occSet);
    }

    // Microclima local
    const bw = biomesWeathers[targetBiomeId] || { weather_icon: '☀️', weather_name: 'Despejado', description: 'Condiciones estables', temperature: 16.0 };
    if (wIcon) wIcon.textContent = bw.weather_icon || '☀️';
    if (wName) wName.textContent = bw.weather_name || 'Despejado';
    if (wDesc) wDesc.textContent = bw.weather_desc || bw.description || 'Condiciones estables';
    if (wTemp) {
      const tNum = Number(bw.temperature ?? 16.0);
      wTemp.textContent = `${tNum > 0 ? '+' : ''}${tNum.toFixed(1)}°C`;
      wTemp.style.color = tNum < 0 ? '#38bdf8' : (tNum > 26 ? '#f87171' : '#10b981');
    }

    // Evaluación de ruta desde posición actual
    const currentLoc = locations.find(l => l.id === getCurLocId()) || locations[0];
    const curRegion = (currentLoc && currentLoc.region) || 'valle';
    if (curRegion === targetBiomeId) {
      evalBox.style.borderColor = 'var(--accent-green)';
      evalBox.style.background = 'rgba(16, 185, 129, 0.08)';
      evalText.innerHTML = '🟢 <strong>Te encuentras en este bioma.</strong> Desplazamiento local libre.';
      if (btnTravel) btnTravel.disabled = false;
    } else {
      let pathBlocked = false;
      let blockedReason = '';
      passes.forEach(p => {
        const connects = (p.from_biome === curRegion && p.to_biome === targetBiomeId) || (p.to_biome === curRegion && p.from_biome === targetBiomeId);
        if (connects) {
          const st = getPassWeatherState(p, biomesWeathers, transitById);
          if (st.isBlocked) {
            pathBlocked = true;
            blockedReason = st.reason;
          }
        }
      });

      if (pathBlocked) {
        evalBox.style.borderColor = 'var(--accent-red)';
        evalBox.style.background = 'rgba(239, 68, 68, 0.08)';
        evalText.innerHTML = `⛔ <strong>Paso Inter-Bioma Cortado:</strong> ${esc(blockedReason)}`;
        if (btnTravel) btnTravel.disabled = true;
      } else {
        evalBox.style.borderColor = 'var(--accent-blue)';
        evalBox.style.background = 'rgba(56, 189, 248, 0.08)';
        evalText.innerHTML = '🟢 <strong>Ruta Despejada:</strong> Conexión inter-bioma transitable sin cortes activos.';
        if (btnTravel) btnTravel.disabled = false;
      }
    }

    window._currentCartoTargetLocationId = locIdToTravel;
  }

  async function cartoTravelToCurrent() {
    const targetId = window._currentCartoTargetLocationId || 'plaza_valle';
    if (typeof moveToLocation === 'function') {
      await moveToLocation(targetId);
    }
    inspectCartographyNode(window.selectedCartoNode);
    renderCartographyMap2D();
  }

  function cartoOpenChatCurrent() {
    const targetId = window._currentCartoTargetLocationId || getCurLocId();
    setCurLocId(targetId);
    if (typeof updateCurrentLocationUI === 'function') updateCurrentLocationUI();
    if (typeof switchTab === 'function') switchTab('chat-tab');
  }

  // Exponer API global para los handlers HTML y sincronización con index.html
  window.selectedCartoNode = window.selectedCartoNode;
  window.renderCartographyMap2D = renderCartographyMap2D;
  window.fitCartographyMapToScreen = fitCartographyMapToScreen;
  window.zoomCartographyMap = zoomCartographyMap;
  window.resetCartographyMap = resetCartographyMap;
  window.toggleAtlasFullscreen = toggleAtlasFullscreen;
  window.toggleCartoTheme = toggleCartoTheme;
  window.toggleCartoLegend = toggleCartoLegend;
  window.toggleMapLayer = toggleMapLayer;
  window.jumpCameraToBiome = jumpCameraToBiome;
  window.focusCartographyPass = focusCartographyPass;
  window.exportCartographyPNG = exportCartographyPNG;
  window.inspectCartographyNode = inspectCartographyNode;
  window.cartoTravelToCurrent = cartoTravelToCurrent;
  window.cartoOpenChatCurrent = cartoOpenChatCurrent;
  window.rebuildCartoLocationIndex = rebuildCartoLocationIndex;
  window.updateCartoPassesPanel = updateCartoPassesPanel;
})();
