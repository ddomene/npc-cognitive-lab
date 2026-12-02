// NPC Cognitive Lab (Aethelgard v40) — Generador procedimental de avatares SVG y viñetas de salas
// =========================================================================
// --- GENERADOR PROCEDIMENTAL DE AVATARES DE NPCS Y VIÑETAS DE SALAS ---
// =========================================================================
function _hashString(str) {
  let hash = 0;
  for (let i = 0; i < str.length; i++) {
    hash = (hash << 5) - hash + str.charCodeAt(i);
    hash |= 0;
  }
  return Math.abs(hash);
}

function getNPCAvatarSVG(npc, size = 32) {
  if (!npc) return '';
  const name = typeof npc === 'string' ? npc : (npc.name || 'Habitante');
  const nObj = typeof npc === 'object' ? npc : ((WORLD_DATA.npcs || []).find(n => n.name === name) || { name: name });
  
  const gender = (nObj.gender || (['Valia','Elena','Marta','Sira','Fiona','Maeve','Elowen','Lyra','Tressa','Nessa','Mira','Casilda','Clara','Freya','Samira','Selene','Thalia','Isabel','Beatrice','Yvaine','Nalia','Greta','Sylvia','Amparo','Beatriz','Dalia','Dorotea','Esmeralda','Genoveva','Gisela','Lia','Melania','Remedios','Saturnina','Teodora','Trinidad','Celedonia','Apolonia','Corina'].includes(name) ? 'Femenino' : 'Masculino'));
  const age = parseInt(nObj.age || 35);
  const role = (nObj.role || 'Habitante').toLowerCase();
  const family = nObj.family || 'Gremio Libre';
  
  const seed = _hashString(name);
  
  // 1. Tono de piel
  const skinTones = ["#f8d5b8", "#f3c7a3", "#e0b08a", "#d49a70", "#c68656"];
  let skinColor = skinTones[seed % skinTones.length];
  if (/vidriero|especias|caravana|oasis|dunas|árabe|samira|tariq/.test(role)) {
    skinColor = (seed % 2 === 0) ? "#c68656" : "#d49a70";
  } else if (/glaciar|hielo|nieve|montañ|cumbres|frostborn|freya|bjorn/.test(role + name.toLowerCase())) {
    skinColor = (gender === "Femenino") ? "#fce2cf" : "#f3c7a3";
  } else if (/minero|cantero|fundidor|carbonero|herrador|forjador/.test(role)) {
    skinColor = "#d9a780";
  }
  const skinShadow = (skinColor === "#c68656" || skinColor === "#d49a70") ? "#b87c56" : "#cda180";

  // 2. Cabello según edad
  let hairColor = "#78350f";
  if (age >= 55) {
    const elderHairs = ["#cbd5e1", "#e2e8f0", "#94a3b8", "#f1f5f9"];
    hairColor = elderHairs[seed % elderHairs.length];
  } else if (age >= 45) {
    const matureHairs = ["#475569", "#57534e", "#3f3f46", "#78716c"];
    hairColor = matureHairs[seed % matureHairs.length];
  } else {
    const youngHairs = ["#78350f", "#451a03", "#172554", "#18181b", "#854d0e", "#b45309", "#292524"];
    hairColor = youngHairs[seed % youngHairs.length];
  }

  // 3. Paleta de clan / oficio
  const familyColors = {
    "Familia Miller": ["#fef3c7", "#d97706"],
    "Familia Thorne": ["#ecfccb", "#65a30d"],
    "Familia Lindqvist": ["#e0f2fe", "#0284c7"],
    "Familia Stonehammer": ["#f1f5f9", "#475569"],
    "Familia Beaumont": ["#f3e8ff", "#9333ea"],
    "Familia Sterling": ["#ffedd5", "#ea580c"],
    "Familia Hawthorne": ["#dcfce7", "#16a34a"],
    "Familia Vane": ["#e0e7ff", "#4338ca"],
    "Familia Ravenwood": ["#dcfce7", "#15803d"],
    "Familia Al-Khatib": ["#fef3c7", "#b45309"],
    "Familia Frostborn": ["#e0f2fe", "#0284c7"],
    "Familia Calderón": ["#fee2e2", "#dc2626"],
    "Familia Morla": ["#ecfccb", "#4d7c0f"],
    "Comunidad El Roble": ["#fef3c7", "#d97706"],
    "Templo del Alba": ["#fffbeb", "#f59e0b"],
    "Academia del Valle": ["#ede9fe", "#7c3aed"],
    "Comunidad de las Damas": ["#fce7f3", "#be123c"]
  };
  const famEntry = familyColors[family] || ["#e2e8f0", "#334155"];
  const tunicLight = famEntry[0];
  const tunicDark = famEntry[1];

  // Arquetipos de oficio
  const isCookBaker = /panader|cociner|horner|amasad|tahona/.test(role);
  const isSmith = /herrer|forjad|fundid|calderer|acer/.test(role);
  const isMiner = /miner|canter|picapedrer|barrenist|geoda|cuarz/.test(role);
  const isSailor = /pescad|patron|capit|navegan|barcaz|reder|buzo|mar/.test(role);
  const isScholar = /profesor|escriban|notari|rector|cronist|astrólog|archiver|estudiant/.test(role);
  const isDoctor = /boticari|herbolar|curander|alquimist/.test(role);
  const isPriest = /sacerdot|prior|novici|templ|alba/.test(role);
  const isBard = /barda|cantor|juglar|laud/.test(role);
  const isGuard = /guardi|sargent|vigí|centinel|patrull|cazador/.test(role);
  const isNightWatch = /rondador|sereno|patrulla.*nocturna|farol/.test(role);
  const isCourtesan = /madame|damas|galantería|cantora y dama|naipes y brindis|danza y confidencias|meretriz|cortesana/.test(role) || family.includes("Damas");

  const uid = `av_${seed}_${size}`;
  let bodySvg = '';

  if (isCookBaker) {
    bodySvg = `
      <path d="M 20 100 Q 24 70 50 70 Q 76 70 80 100 Z" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
      <path d="M 44 70 L 50 82 L 56 70 Z" fill="#dc2626"/>
      <circle cx="50" cy="88" r="2.5" fill="#94a3b8"/>
    `;
  } else if (isSmith || isMiner) {
    bodySvg = `
      <path d="M 18 100 Q 24 68 50 68 Q 76 68 82 100 Z" fill="#78350f" stroke="#451a03" stroke-width="1.5"/>
      <path d="M 32 68 L 36 100 M 68 68 L 64 100" stroke="#b45309" stroke-width="3"/>
      <rect x="42" y="74" width="16" height="20" rx="2" fill="#57534e" stroke="#292524" stroke-width="1"/>
    `;
  } else if (isCourtesan) {
    bodySvg = `
      <path d="M 18 100 Q 24 66 50 66 Q 76 66 82 100 Z" fill="#9f1239" stroke="#4c0519" stroke-width="1.5"/>
      <path d="M 34 66 Q 50 80 66 66 L 70 100 L 30 100 Z" fill="#881337"/>
      <path d="M 38 68 Q 50 76 62 68" stroke="#f59e0b" stroke-width="2" fill="none"/>
      <circle cx="50" cy="74" r="3" fill="#fbbf24" stroke="#d97706" stroke-width="1"/>
    `;
  } else if (isNightWatch) {
    bodySvg = `
      <path d="M 16 100 Q 22 64 50 64 Q 78 64 84 100 Z" fill="#1e293b" stroke="#0f172a" stroke-width="2"/>
      <path d="M 22 66 Q 50 78 78 66 L 80 82 Q 50 90 20 82 Z" fill="#0f172a" opacity="0.8"/>
      <rect x="74" y="68" width="10" height="15" rx="2" fill="#d97706" stroke="#78350f" stroke-width="1.2"/>
      <circle cx="79" cy="75" r="3.5" fill="#fef08a"/>
      <circle cx="79" cy="75" r="9" fill="#fbbf24" opacity="0.35"/>
      <line x1="79" y1="68" x2="79" y2="62" stroke="#d97706" stroke-width="1.5"/>
    `;
  } else if (isGuard) {
    bodySvg = `
      <path d="M 18 100 Q 24 66 50 66 Q 76 66 82 100 Z" fill="#475569" stroke="#1e293b" stroke-width="1.5"/>
      <path d="M 16 75 Q 32 65 42 74 Q 30 84 16 75 Z" fill="#94a3b8" stroke="#334155" stroke-width="1.2"/>
      <path d="M 84 75 Q 68 65 58 74 Q 70 84 84 75 Z" fill="#94a3b8" stroke="#334155" stroke-width="1.2"/>
      <circle cx="50" cy="78" r="4" fill="#f59e0b" stroke="#78350f" stroke-width="1"/>
    `;
  } else if (isPriest) {
    bodySvg = `
      <path d="M 20 100 Q 25 68 50 68 Q 75 68 80 100 Z" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
      <path d="M 42 68 L 44 100 L 56 100 L 58 68 Z" fill="#f59e0b" stroke="#b45309" stroke-width="1"/>
      <circle cx="50" cy="78" r="3" fill="#ffffff"/>
    `;
  } else if (isScholar) {
    bodySvg = `
      <path d="M 18 100 Q 24 66 50 66 Q 76 66 82 100 Z" fill="${tunicDark}" stroke="#0f172a" stroke-width="1.5"/>
      <path d="M 36 68 Q 50 82 64 68 L 68 100 L 32 100 Z" fill="${tunicLight}" opacity="0.9"/>
      <path d="M 48 74 L 52 74 L 50 88 Z" fill="#f59e0b"/>
    `;
  } else {
    bodySvg = `
      <path d="M 18 100 Q 24 68 50 68 Q 76 68 82 100 Z" fill="${tunicDark}" stroke="#1e293b" stroke-width="1.5"/>
      <path d="M 40 68 L 50 78 L 60 68 Z" fill="${tunicLight}"/>
    `;
  }

  // Rostro
  let faceSvg = '';
  if (gender === 'Femenino') {
    faceSvg = `
      <path d="M 32 40 C 32 25 68 25 68 40 C 68 56 58 65 50 65 C 42 65 32 56 32 40 Z" fill="${skinColor}" stroke="${skinShadow}" stroke-width="1"/>
      <circle cx="37" cy="48" r="4.5" fill="#f43f5e" opacity="0.25"/>
      <circle cx="63" cy="48" r="4.5" fill="#f43f5e" opacity="0.25"/>
      <path d="M 37 38 Q 42 35 46 38" stroke="#1e293b" stroke-width="1.8" fill="none"/>
      <circle cx="41.5" cy="40" r="2.5" fill="#0f172a"/>
      <circle cx="42.5" cy="39" r="0.8" fill="#ffffff"/>
      <path d="M 54 38 Q 58 35 63 38" stroke="#1e293b" stroke-width="1.8" fill="none"/>
      <circle cx="58.5" cy="40" r="2.5" fill="#0f172a"/>
      <circle cx="59.5" cy="39" r="0.8" fill="#ffffff"/>
      <path d="M 36 34 Q 42 31 47 33" stroke="${hairColor}" stroke-width="1.4" fill="none"/>
      <path d="M 53 33 Q 58 31 64 34" stroke="${hairColor}" stroke-width="1.4" fill="none"/>
      <path d="M 44 54 Q 50 56 56 54" stroke="#e11d48" stroke-width="1.8" fill="none"/>
    `;
  } else {
    faceSvg = `
      <path d="M 30 38 C 30 24 70 24 70 38 C 70 55 64 66 50 66 C 36 66 30 55 30 38 Z" fill="${skinColor}" stroke="${skinShadow}" stroke-width="1"/>
      <ellipse cx="41" cy="39" rx="2.5" ry="2.2" fill="#0f172a"/>
      <circle cx="42" cy="38" r="0.8" fill="#ffffff"/>
      <ellipse cx="59" cy="39" rx="2.5" ry="2.2" fill="#0f172a"/>
      <circle cx="60" cy="38" r="0.8" fill="#ffffff"/>
      <path d="M 35 34 Q 41 31 47 34" stroke="${hairColor}" stroke-width="2.2" fill="none"/>
      <path d="M 53 34 Q 59 31 65 34" stroke="${hairColor}" stroke-width="2.2" fill="none"/>
      <path d="M 44 55 Q 50 57 56 55" stroke="#99583d" stroke-width="1.5" fill="none"/>
    `;
  }

  // Barba si es hombre maduro
  let beardSvg = '';
  if (gender === 'Masculino' && (age >= 38 || isSmith || isMiner || isSailor)) {
    if (isSmith || family.toLowerCase().includes('frostborn') || age >= 52) {
      beardSvg = `
        <path d="M 32 46 Q 30 68 50 72 Q 70 68 68 46 Q 60 52 50 52 Q 40 52 32 46 Z" fill="${hairColor}" stroke="#1e293b" stroke-width="1"/>
        <path d="M 41 52 Q 50 50 50 54 Q 50 50 59 52 Q 50 58 41 52 Z" fill="${hairColor}"/>
      `;
    } else {
      beardSvg = `
        <path d="M 42 53 Q 50 51 50 54 Q 50 51 58 53 Q 50 57 42 53 Z" fill="${hairColor}"/>
        <path d="M 46 59 Q 50 64 54 59 Z" fill="${hairColor}"/>
      `;
    }
  }

  // Cabello
  let hairSvg = '';
  if (gender === 'Femenino') {
    hairSvg = `
      <path d="M 28 38 C 24 16 76 16 72 38 C 66 22 34 22 28 38 Z" fill="${hairColor}"/>
      <path d="M 26 38 C 22 55 24 72 32 78 C 34 68 30 52 32 38 Z" fill="${hairColor}"/>
      <path d="M 74 38 C 78 55 76 72 68 78 C 66 68 70 52 68 38 Z" fill="${hairColor}"/>
    `;
  } else {
    hairSvg = `
      <path d="M 28 36 C 26 18 74 18 72 36 C 66 24 54 22 50 25 C 44 22 32 24 28 36 Z" fill="${hairColor}"/>
      <path d="M 29 36 L 27 48 L 31 46 Z" fill="${hairColor}"/>
      <path d="M 71 36 L 73 48 L 69 46 Z" fill="${hairColor}"/>
    `;
  }

  // Sombrero / Accesorio
  let hatSvg = '';
  if (isCookBaker) {
    hatSvg = `
      <ellipse cx="50" cy="24" rx="22" ry="7" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
      <path d="M 30 24 C 28 12 36 6 50 6 C 64 6 72 12 70 24 Z" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
      <line x1="42" y1="9" x2="42" y2="22" stroke="#e2e8f0" stroke-width="1"/>
      <line x1="50" y1="8" x2="50" y2="22" stroke="#e2e8f0" stroke-width="1"/>
      <line x1="58" y1="9" x2="58" y2="22" stroke="#e2e8f0" stroke-width="1"/>
    `;
  } else if (isCourtesan) {
    if (role.includes('madame')) {
      hatSvg = `
        <ellipse cx="50" cy="18" rx="16" ry="7" fill="${hairColor}"/>
        <path d="M 40 16 Q 50 8 60 16" stroke="#f59e0b" stroke-width="2.5" fill="none"/>
        <path d="M 58 14 Q 72 2 76 6 Q 68 14 60 16 Z" fill="#f43f5e"/>
      `;
    } else {
      hatSvg = `
        <circle cx="27" cy="48" r="2.2" fill="#ffffff" stroke="#cbd5e1" stroke-width="0.8"/>
        <circle cx="73" cy="48" r="2.2" fill="#ffffff" stroke="#cbd5e1" stroke-width="0.8"/>
        <path d="M 44 18 Q 50 12 56 18 L 60 22 L 40 22 Z" fill="#e11d48"/>
        <path d="M 68 62 Q 80 50 86 64 Z" fill="#f43f5e" opacity="0.9"/>
        <line x1="68" y1="62" x2="86" y2="64" stroke="#f59e0b" stroke-width="1.2"/>
      `;
    }
  } else if (isNightWatch) {
    hatSvg = `
      <ellipse cx="50" cy="26" rx="24" ry="6" fill="#0f172a" stroke="#334155" stroke-width="1.3"/>
      <path d="M 32 26 C 34 16 66 16 68 26 Z" fill="#1e293b"/>
    `;
  } else if (isGuard) {
    hatSvg = `
      <path d="M 28 30 C 28 14 72 14 72 30 L 74 34 L 26 34 Z" fill="#64748b" stroke="#334155" stroke-width="1.5"/>
      <path d="M 48 8 Q 50 4 52 8 L 52 20 L 48 20 Z" fill="#ef4444"/>
      <rect x="47" y="28" width="6" height="10" fill="#94a3b8"/>
    `;
  } else if (isSailor) {
    hatSvg = `
      <path d="M 26 28 C 30 15 70 15 74 28 Z" fill="#1e3a8a" stroke="#172554" stroke-width="1.5"/>
      <rect x="25" y="27" width="50" height="5" rx="2" fill="#1d4ed8"/>
    `;
  } else if (isScholar) {
    hatSvg = `
      <circle cx="41.5" cy="40" r="4.5" fill="none" stroke="#f59e0b" stroke-width="1.3"/>
      <circle cx="58.5" cy="40" r="4.5" fill="none" stroke="#f59e0b" stroke-width="1.3"/>
      <path d="M 46 40 L 54 40" stroke="#f59e0b" stroke-width="1.3"/>
    `;
  } else if (isPriest) {
    hatSvg = `
      <path d="M 32 25 Q 50 16 68 25" stroke="#f59e0b" stroke-width="2.5" fill="none"/>
      <circle cx="50" cy="18" r="3.5" fill="#fef08a" stroke="#d97706" stroke-width="1"/>
    `;
  } else if (isBard) {
    hatSvg = `
      <path d="M 28 26 C 26 12 70 12 74 22 C 76 28 40 28 28 26 Z" fill="#7c3aed" stroke="#5b21b6" stroke-width="1.5"/>
      <path d="M 68 18 Q 80 4 84 2 Q 78 12 70 22 Z" fill="#f59e0b"/>
    `;
  }

  // Arrugas si edad >= 50
  let wrinkleSvg = '';
  if (age >= 50) {
    wrinkleSvg = `
      <path d="M 43 28 Q 50 27 57 28" stroke="${skinShadow}" stroke-width="1" opacity="0.6" fill="none"/>
      <path d="M 44 31 Q 50 30 56 31" stroke="${skinShadow}" stroke-width="0.8" opacity="0.6" fill="none"/>
    `;
  }

  return `
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="${size}" height="${size}" style="border-radius:50%; display:block;">
      <defs>
        <radialGradient id="${uid}_grad" cx="50%" cy="40%" r="60%">
          <stop offset="0%" stop-color="${tunicDark}" stop-opacity="0.85"/>
          <stop offset="100%" stop-color="#0b1320" stop-opacity="1"/>
        </radialGradient>
        <clipPath id="${uid}_clip">
          <circle cx="50" cy="50" r="46"/>
        </clipPath>
      </defs>
      <circle cx="50" cy="50" r="48" fill="url(#${uid}_grad)" stroke="${tunicDark}" stroke-width="2.5"/>
      <g clip-path="url(#${uid}_clip)">
        ${bodySvg}
        <rect x="42" y="55" width="16" height="18" rx="2" fill="${skinShadow}"/>
        ${faceSvg}
        <path d="M 49 41 L 47 48 L 53 48" stroke="${skinShadow}" stroke-width="1.3" fill="none"/>
        ${wrinkleSvg}
        ${beardSvg}
        ${hairSvg}
        ${hatSvg}
      </g>
    </svg>
  `;
}

function getLocationBadgeSVG(location, size = 36) {
  if (!location) return '';
  const locId = typeof location === 'string' ? location.toLowerCase() : ((location.id || 'plaza_valle').toLowerCase());
  const lObj = typeof location === 'object' ? location : ((WORLD_DATA.locations || []).find(l => l.id === locId) || { id: locId, name: locId, region: 'valle' });
  
  const region = (lObj.region || 'valle').toLowerCase();
  const seed = _hashString(locId);

  const biomeThemes = {
    "valle": ["#065f46", "#10b981", "#34d399"],
    "cantera": ["#334155", "#64748b", "#94a3b8"],
    "granja": ["#854d0e", "#ca8a04", "#eab308"],
    "bosque": ["#064e3b", "#059669", "#10b981"],
    "lago": ["#155e75", "#0891b2", "#06b6d4"],
    "costa": ["#1e3a8a", "#2563eb", "#3b82f6"],
    "montana": ["#0f172a", "#38bdf8", "#7dd3fc"],
    "pantano": ["#365314", "#65a30d", "#84cc16"],
    "desierto": ["#9a3412", "#d97706", "#f59e0b"],
    "volcan": ["#450a0a", "#dc2626", "#ef4444"],
    "subterraneo": ["#3b0764", "#9333ea", "#a855f7"],
    "isla": ["#075985", "#0284c7", "#38bdf8"],
    "fiordos": ["#164e63", "#06b6d4", "#22d3ee"],
    "tundra": ["#134e4a", "#0d9488", "#14b8a6"],
    "monolitos": ["#4c1d95", "#7c3aed", "#8b5cf6"],
    "estepa": ["#3f6212", "#65a30d", "#84cc16"],
    "canon": ["#7c2d12", "#ea580c", "#f97316"],
    "ceniza": ["#18181b", "#52525b", "#71717a"],
    "delta": ["#115e59", "#0d9488", "#14b8a6"],
    "selva": ["#14532d", "#16a34a", "#22c55e"]
  };

  const bTheme = biomeThemes[region] || ["#1e293b", "#3b82f6", "#60a5fa"];
  const bgDark = bTheme[0];
  const primaryCol = bTheme[1];
  const accentCol = bTheme[2];

  const uid = `loc_${seed}_${size}`;
  let innerSvg = '';

  if (/meretriz|damas/.test(locId)) {
    innerSvg = `
      <path d="M 15 95 L 15 48 L 50 18 L 85 48 L 85 95 Z" fill="#4c0519" stroke="#9f1239" stroke-width="2"/>
      <path d="M 10 48 L 50 14 L 90 48 L 84 54 L 50 24 L 16 54 Z" fill="#881337"/>
      <rect x="32" y="44" width="36" height="18" rx="2" fill="#1e1b4b" stroke="#f59e0b" stroke-width="1.5"/>
      <line x1="36" y1="44" x2="36" y2="62" stroke="#f59e0b" stroke-width="1"/>
      <line x1="44" y1="44" x2="44" y2="62" stroke="#f59e0b" stroke-width="1"/>
      <line x1="56" y1="44" x2="56" y2="62" stroke="#f59e0b" stroke-width="1"/>
      <line x1="64" y1="44" x2="64" y2="62" stroke="#f59e0b" stroke-width="1"/>
      <rect x="36" y="70" width="28" height="25" rx="3" fill="#831843" stroke="#f59e0b" stroke-width="1.5"/>
      <circle cx="24" cy="62" r="5" fill="#f43f5e"/>
      <circle cx="24" cy="62" r="10" fill="#f43f5e" opacity="0.3"/>
      <circle cx="76" cy="62" r="5" fill="#f43f5e"/>
      <circle cx="76" cy="62" r="10" fill="#f43f5e" opacity="0.3"/>
      <circle cx="50" cy="32" r="4" fill="#e11d48"/>
      <circle cx="50" cy="32" r="2" fill="#fef08a"/>
    `;
  } else if (/taberna|posada|albergue|caravasar|comedor/.test(locId)) {
    innerSvg = `
      <path d="M 15 95 L 15 50 L 50 20 L 85 50 L 85 95 Z" fill="#292524" stroke="#78350f" stroke-width="2"/>
      <path d="M 8 50 L 50 14 L 92 50 L 85 56 L 50 24 L 15 56 Z" fill="#991b1b"/>
      <rect x="62" y="24" width="12" height="24" fill="#57534e"/>
      <path d="M 68 20 Q 72 12 70 6" stroke="#e2e8f0" stroke-width="2" fill="none" opacity="0.7"/>
      <rect x="38" y="65" width="24" height="30" rx="4" fill="#451a03" stroke="#f59e0b" stroke-width="1.5"/>
      <rect x="24" y="60" width="16" height="16" rx="2" fill="#f59e0b" stroke="#78350f" stroke-width="1.2"/>
      <circle cx="32" cy="68" r="14" fill="#fbbf24" opacity="0.3"/>
    `;
  } else if (/plaza|mercado|lonja|zoco/.test(locId)) {
    innerSvg = `
      <path d="M 0 100 L 0 75 Q 50 68 100 75 L 100 100 Z" fill="#334155"/>
      <ellipse cx="50" cy="82" rx="30" ry="10" fill="#1e293b" stroke="#64748b" stroke-width="2"/>
      <ellipse cx="50" cy="80" rx="26" ry="7" fill="#0284c7"/>
      <rect x="47" y="55" width="6" height="26" fill="#94a3b8"/>
      <ellipse cx="50" cy="55" rx="14" ry="5" fill="#64748b"/>
      <path d="M 50 55 Q 42 42 45 35 Q 50 42 50 55" fill="#38bdf8" opacity="0.8"/>
      <path d="M 50 55 Q 58 42 55 35 Q 50 42 50 55" fill="#38bdf8" opacity="0.8"/>
      <polygon points="20,32 30,34 25,44" fill="#ef4444"/>
      <polygon points="40,35 50,36 45,46" fill="#3b82f6"/>
      <polygon points="60,35 70,34 65,45" fill="#10b981"/>
      <polygon points="78,33 88,30 83,42" fill="#f59e0b"/>
    `;
  } else if (/tahona|horno|molino/.test(locId)) {
    innerSvg = `
      <path d="M 30 95 L 35 45 L 65 45 L 70 95 Z" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>
      <polygon points="50,25 32,45 68,45" fill="#991b1b"/>
      <line x1="50" y1="36" x2="16" y2="18" stroke="#78350f" stroke-width="3"/>
      <line x1="50" y1="36" x2="84" y2="54" stroke="#78350f" stroke-width="3"/>
      <line x1="50" y1="36" x2="68" y2="4" stroke="#78350f" stroke-width="3"/>
      <line x1="50" y1="36" x2="32" y2="68" stroke="#78350f" stroke-width="3"/>
      <circle cx="50" cy="36" r="4" fill="#f59e0b"/>
      <path d="M 18 95 Q 26 80 32 95 M 82 95 Q 74 80 68 95" stroke="#f59e0b" stroke-width="2.5" fill="none"/>
    `;
  } else if (/mina|cantera|socavon|galeria|cueva/.test(locId)) {
    innerSvg = `
      <path d="M 0 100 L 0 35 L 30 15 L 70 20 L 100 40 L 100 100 Z" fill="#1e293b"/>
      <path d="M 28 95 L 28 50 Q 50 35 72 50 L 72 95 Z" fill="#000000" stroke="#78350f" stroke-width="3"/>
      <line x1="28" y1="52" x2="72" y2="52" stroke="#b45309" stroke-width="3"/>
      <line x1="42" y1="88" x2="65" y2="65" stroke="#78350f" stroke-width="2.5"/>
      <path d="M 58 60 Q 66 64 72 72" stroke="#94a3b8" stroke-width="3.5" fill="none"/>
      <polygon points="50,70 54,75 50,80 46,75" fill="#38bdf8"/>
    `;
  } else if (/templo|santuario|monolito|ermita|circulo/.test(locId)) {
    innerSvg = `
      <path d="M 15 95 L 15 45 L 50 15 L 85 45 L 85 95 Z" fill="#1e293b" stroke="#64748b" stroke-width="1.5"/>
      <path d="M 40 95 L 40 55 Q 50 42 60 55 L 60 95 Z" fill="#fef08a" opacity="0.3"/>
      <polygon points="50,15 32,95 68,95" fill="#fef3c7" opacity="0.15"/>
      <circle cx="50" cy="32" r="5" fill="#f59e0b"/>
      <line x1="50" y1="22" x2="50" y2="42" stroke="#f59e0b" stroke-width="1.5"/>
      <line x1="40" y1="32" x2="60" y2="32" stroke="#f59e0b" stroke-width="1.5"/>
    `;
  } else if (/puerto|muelle|astillero|embarcadero|faro|drakkar|cala/.test(locId)) {
    innerSvg = `
      <path d="M 0 100 L 0 65 Q 25 60 50 65 Q 75 70 100 65 L 100 100 Z" fill="#0284c7"/>
      <path d="M 0 78 Q 25 72 50 78 Q 75 84 100 78" stroke="#38bdf8" stroke-width="1.8" fill="none"/>
      <polygon points="44,22 56,22 60,75 40,75" fill="#f8fafc" stroke="#dc2626" stroke-width="2"/>
      <polygon points="46,14 54,14 56,22 44,22" fill="#1e293b"/>
      <circle cx="50" cy="18" r="3" fill="#fef08a"/>
      <polygon points="50,18 100,5 100,35" fill="#fef08a" opacity="0.35"/>
      <polygon points="50,18 0,5 0,35" fill="#fef08a" opacity="0.35"/>
    `;
  } else if (/forja|fundicion|herrer|taller|acer/.test(locId)) {
    innerSvg = `
      <path d="M 22 55 L 78 55 L 72 65 L 62 65 L 64 85 L 72 90 L 72 95 L 28 95 L 28 90 L 36 85 L 38 65 L 28 65 Z" fill="#475569" stroke="#1e293b" stroke-width="2"/>
      <rect x="42" y="50" width="16" height="5" rx="1" fill="#ef4444" stroke="#f97316" stroke-width="1"/>
      <circle cx="38" cy="42" r="1.5" fill="#fbbf24"/>
      <circle cx="50" cy="38" r="2" fill="#f59e0b"/>
      <circle cx="62" cy="44" r="1.5" fill="#ef4444"/>
      <line x1="50" y1="50" x2="48" y2="35" stroke="#fef08a" stroke-width="1"/>
    `;
  } else if (/casa|chalet|palafito|cabaña|refugio|vivienda|aposento/.test(locId)) {
    innerSvg = `
      <path d="M 20 95 L 20 55 L 50 28 L 80 55 L 80 95 Z" fill="#334155" stroke="#1e293b" stroke-width="2"/>
      <path d="M 14 55 L 50 22 L 86 55 L 80 60 L 50 32 L 20 60 Z" fill="#b45309"/>
      <rect x="62" y="30" width="8" height="18" fill="#57534e"/>
      <path d="M 66 28 Q 70 18 68 10" stroke="#cbd5e1" stroke-width="1.8" fill="none" opacity="0.6"/>
      <rect x="42" y="70" width="16" height="25" rx="2" fill="#78350f" stroke="#451a03"/>
      <rect x="28" y="65" width="10" height="10" rx="1" fill="#fef08a" stroke="#78350f"/>
    `;
  } else {
    innerSvg = `
      <path d="M 0 100 L 0 65 Q 25 50 50 68 Q 75 80 100 60 L 100 100 Z" fill="${primaryCol}"/>
      <circle cx="75" cy="28" r="12" fill="${accentCol}" opacity="0.8"/>
      <circle cx="50" cy="55" r="16" fill="rgba(15, 23, 42, 0.75)" stroke="#ffffff" stroke-width="1.5"/>
      <circle cx="50" cy="55" r="8" fill="${accentCol}"/>
    `;
  }

  return `
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="${size}" height="${size}" style="border-radius:8px; display:block; flex-shrink:0;">
      <defs>
        <linearGradient id="${uid}_grad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="${bgDark}"/>
          <stop offset="100%" stop-color="#050a14"/>
        </linearGradient>
        <clipPath id="${uid}_clip">
          <rect x="0" y="0" width="100" height="100" rx="18"/>
        </clipPath>
      </defs>
      <rect width="100" height="100" rx="18" fill="url(#${uid}_grad)" stroke="${primaryCol}" stroke-width="3"/>
      <g clip-path="url(#${uid}_clip)">
        ${innerSvg}
      </g>
    </svg>
  `;
}


