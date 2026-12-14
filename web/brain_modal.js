// NPC Cognitive Lab (v2 Multi-Época) — Inspector cerebral, memoria Core/Bi-Temporal, grafos Canvas y seeding
function _bmEsc(txt) {
  if (typeof window._escHtml === 'function') return window._escHtml(txt);
  return String(txt == null ? '' : txt)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

// --- MANEJO DEL MODAL DEL CEREBRO Y GRAFOS COGNITIVOS ---
async function openNPCBrainModal(npcName) {
  currentModalNPC = npcName;
  const modal = document.getElementById('brain-modal');
  if (!modal) {
    console.error("No se encontró el elemento #brain-modal en el DOM.");
    return;
  }
  modal.classList.add('active');

  document.getElementById('modal-npc-name').textContent = npcName;
  document.getElementById('modal-npc-sub').textContent = 'Cargando arquitectura cognitiva en tiempo real...';
  const rrfIn = document.getElementById('bm-rrf-query');
  if (rrfIn) rrfIn.value = '';
  const rrfOut = document.getElementById('bm-rrf-results');
  if (rrfOut) rrfOut.innerHTML = '<div style="color:var(--text-muted); font-size:0.8rem;">Escribe una consulta para evaluar el peso exacto de cada canal RRF sobre los recuerdos reales de este personaje.</div>';
  const avBox = document.getElementById('modal-npc-avatar-box');
  if (avBox) {
    avBox.innerHTML = getNPCAvatarSVG(npcName, 72);
  }

  let brain = null;
  if (isOnlineServer) {
    try {
      const res = await fetch(`/api/npc/brain?name=${encodeURIComponent(npcName)}`);
      if (res.ok) {
        brain = await res.json();
      }
    } catch (e) {
      console.warn("No se pudo conectar a la API del servidor, usando generador cognitivo offline:", e);
    }
  }

  if (!brain) {
    brain = generateDynamicOfflineBrain(npcName);
  }

  renderBrainDataIntoModal(brain);
}

function closeNPCBrainModal() {
  const modal = document.getElementById('brain-modal');
  if (modal) modal.classList.remove('active');
  if (epistemicSimulation) cancelAnimationFrame(epistemicSimulation);
  if (episodicSimulation) cancelAnimationFrame(episodicSimulation);
}

function modalDirectChat() {
  selectWhisperTarget(currentModalNPC);
  closeNPCBrainModal();
  switchTab('chat-tab');
}

async function modalReadBook() {
  const defaultText = `Compendio Culinario de Aethelgard: Secretos de los Grandes Fogones
Por Maestro Gaston de Sylvia

La carne de ciervo requiere fuego manso y paciencia de tres horas.
Las bayas de enebro aportan un aroma balsámico y cortan la grasa del venado.
La carne de ciervo casa a la perfección con vino de Sylvia.

Receta: Estofado Montañés de Ciervo con Bayas de Enebro
Paso 1. Trocear la carne de ciervo en dados sobre la tabla de roble.
Paso 2. Sofreír en el caldero de hierro con manteca y cebollas picadas.
Paso 3. Añadir las bayas de enebro trituradas y un chorro de vino de Sylvia.
Paso 4. Cocer a fuego lento durante tres horas hasta espesar la salsa.
Paso 5. Emplatar en cuencos de barro caliente y servir con pan de centeno.`;

  const promptRes = prompt(`Ingresa el texto del libro o receta para que ${currentModalNPC} lo lea y asimile:`, defaultText);
  if (!promptRes) return;

  if (isOnlineServer) {
    try {
      const res = await fetch('/api/npc/read_book', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          npc_name: currentModalNPC,
          book_title: "Compendio Culinario de Aethelgard",
          author: "Maestro Gaston de Sylvia",
          raw_text: promptRes,
          category: "cocina"
        })
      });
      const data = await res.json();
      if (data.success) {
        alert(`📖 ¡Libro asimilado por ${currentModalNPC}!

${data.result.summary}

• Habilidades aprendidas: ${data.result.skills_acquired.join(', ')}
• Hechos ontológicos: ${data.result.semantic_facts_count}
• Conexiones en el grafo: ${data.result.graph_edges_created}`);
        openNPCBrainModal(currentModalNPC);
        return;
      } else {
        alert(`Error: ${data.error}`);
      }
    } catch (e) {
      console.error("Error al leer libro:", e);
    }
  }
  alert(`📖 ${currentModalNPC} ha leído el compendio y registrado la habilidad en su biblioteca procedimental.`);
  openNPCBrainModal(currentModalNPC);
}

async function triggerSocialDiffusion() {
  if (isOnlineServer) {
    try {
      const res = await fetch('/api/social/diffuse', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ location_id: currentLocationId })
      });
      const data = await res.json();
      if (data.success) {
        if (data.total_diffusions === 0) {
          alert(`👥 Difusión Social: Los presentes en la sala conversaron amistosamente, pero no hubo transmisión de secretos o habilidades nuevas.`);
        } else {
          const summaries = data.events.map(e => `• ${e.summary}`).join('\n');
          alert(`👥 ¡Difusión Social Exitosa (${data.total_diffusions} intercambios)!\n\n${summaries}`);
        }
        return;
      }
    } catch (e) {
      console.error("Error en difusión social:", e);
    }
  }
  alert("👥 Difusión social completada en la sala.");
}

async function modalTriggerSleep() {
  if (isOnlineServer) {
    try {
      const res = await fetch('/api/sleep', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ npc_name: currentModalNPC })
      });
      const d = await res.json();
      alert(`🌙 Sueño profundo y poda sináptica completados con éxito para ${currentModalNPC}.`);
      openNPCBrainModal(currentModalNPC);
      return;
    } catch (e) {
      console.warn("Error en /api/sleep:", e);
    }
  }
  alert(`🌙 Sueño profundo y poda sináptica completados para ${currentModalNPC}: Recuerdos triviales podados, energía al 100% y homeostasis restaurada.`);
  openNPCBrainModal(currentModalNPC);
}

function renderBrainDataIntoModal(brain) {
  currentBrainData = brain;

  // Encabezado
  document.getElementById('modal-npc-name').textContent = brain.name;
  const modalAvBox = document.getElementById('modal-npc-avatar-box');
  if (modalAvBox) {
    modalAvBox.innerHTML = getNPCAvatarSVG(brain, 72);
  }
  const famTag = document.getElementById('modal-npc-family-tag');
  if (famTag) famTag.textContent = brain.family || 'Gremio Libre';

  const roleTag = document.getElementById('modal-npc-role-tag');
  if (roleTag) roleTag.textContent = brain.role;

  const autTag = document.getElementById('modal-npc-autonomy-tag');
  if (autTag) {
    autTag.className = brain.autonomy_unlocked ? 'badge-sat badge-optimal' : 'badge-sat badge-moderate';
    autTag.textContent = brain.autonomy_unlocked ? '★ Agente Libre' : '○ En Guion';
  }

  const subEl = document.getElementById('modal-npc-sub');
  if (subEl) {
    subEl.textContent = `${brain.age} años (${brain.gender}) | Hogar: ${brain.residence_id} | Trabajo: ${brain.workplace_id} | Afición: ${brain.hobby}`;
  }

  // Vector PAD
  const pad = brain.pad || { pleasure: 0.3, arousal: 0.35, dominance: 0.4 };
  const p = pad.pleasure !== undefined ? pad.pleasure : 0.3;
  const a = pad.arousal !== undefined ? pad.arousal : 0.35;
  const d = pad.dominance !== undefined ? pad.dominance : 0.4;

  const pEl = document.getElementById('m-pad-p');
  if (pEl) pEl.textContent = (p >= 0 ? '+' : '') + p.toFixed(2);
  const aEl = document.getElementById('m-pad-a');
  if (aEl) aEl.textContent = a.toFixed(2);
  const dEl = document.getElementById('m-pad-d');
  if (dEl) dEl.textContent = (d >= 0 ? '+' : '') + d.toFixed(2);

  const bP = document.getElementById('m-bar-p');
  if (bP) bP.style.width = Math.min(100, Math.max(5, ((p + 1) / 2) * 100)) + '%';
  const bA = document.getElementById('m-bar-a');
  if (bA) bA.style.width = Math.min(100, Math.max(5, a * 100)) + '%';
  const bD = document.getElementById('m-bar-d');
  if (bD) bD.style.width = Math.min(100, Math.max(5, ((d + 1) / 2) * 100)) + '%';

  const emAct = document.getElementById('m-emotion-active');
  if (emAct) emAct.textContent = `Emoción Activa: ${pad.active_emotion_label || 'Serenidad laboriosa'}`;

  // Homeostasis
  const drv = brain.homeostasis_drives || { energy: 0.85, social_need: 0.5, curiosity: 0.6, autonomy_drive: 0.7, surprise_charge: 0.0 };
  const eN = document.getElementById('m-drv-energy');
  if (eN) eN.textContent = Math.round(drv.energy * 100) + '%';
  const sN = document.getElementById('m-drv-social');
  if (sN) sN.textContent = Math.round(drv.social_need * 100) + '%';
  const cN = document.getElementById('m-drv-curiosity');
  if (cN) cN.textContent = Math.round(drv.curiosity * 100) + '%';
  const aN = document.getElementById('m-drv-autonomy');
  if (aN) aN.textContent = Math.round(drv.autonomy_drive * 100) + '%';
  const shN = document.getElementById('m-drv-shock');
  if (shN) shN.textContent = drv.surprise_charge.toFixed(2);

  // Memoria y Tokens
  const telem = brain.memory_telemetry || { total_bytes: 1090, total_estimated_tokens: 135, saturation_risk: 'OPTIMAL' };
  const mbEl = document.getElementById('m-mem-bytes');
  if (mbEl) mbEl.textContent = `${telem.total_bytes} B`;
  const mtEl = document.getElementById('m-mem-tokens');
  if (mtEl) mtEl.textContent = `~${telem.total_estimated_tokens} tok`;
  const msEl = document.getElementById('m-mem-sat');
  if (msEl) {
    msEl.className = telem.saturation_risk === 'OPTIMAL' ? 'badge-sat badge-optimal' : 'badge-sat badge-moderate';
    msEl.textContent = telem.saturation_risk;
  }
  const mcEl = document.getElementById('m-mem-concepts');
  if (mcEl) mcEl.textContent = (brain.knowledge_nodes || []).length;
  const mskEl = document.getElementById('m-mem-skills');
  if (mskEl) mskEl.textContent = (brain.skills || []).length;

  // Psique Profunda
  const psy = brain.psyche || {
    existential_longing: "Perfeccionar el oficio y vivir en paz con la comunidad",
    dreams_and_hopes: ["Legar un nombre respetado en Aethelgard", "Prosperidad familiar"],
    rational_fears: ["Sequía o desabastecimiento de materias primas", "Impuestos abusivos"],
    irrational_phobias: [{ name: "Pánico a catástrofes y fuego", triggers: ["incendio", "derrumbe"], intensity: 0.70 }],
    passions: [brain.hobby || "Artesanía"],
    aversiones: ["Usura", "Holgazanería"]
  };

  const plEl = document.getElementById('m-psy-longing');
  if (plEl) plEl.textContent = `"${psy.existential_longing}"`;
  const pdEl = document.getElementById('m-psy-dreams');
  if (pdEl) pdEl.innerHTML = (psy.dreams_and_hopes || []).map(d => `<li>✦ ${_bmEsc(d)}</li>`).join('');
  const pfEl = document.getElementById('m-psy-fears');
  if (pfEl) pfEl.innerHTML = (psy.rational_fears || []).map(f => `<li>▲ ${_bmEsc(f)}</li>`).join('');
  const pphEl = document.getElementById('m-psy-phobias');
  if (pphEl) pphEl.innerHTML = (psy.irrational_phobias || []).map(ph => `• <strong>${_bmEsc(ph.name)}</strong> (Disparadores: <em>${_bmEsc((ph.triggers||[]).join(', '))}</em> | Intensidad: ${Number(ph.intensity || 0)})`).join('<br>');
  const pasEl = document.getElementById('m-psy-passions');
  if (pasEl) pasEl.textContent = (psy.passions || []).join(', ');
  const pavEl = document.getElementById('m-psy-aversions');
  if (pavEl) pavEl.textContent = (psy.aversiones || []).join(', ');

  // Habilidades Voyager & Procedimentales Asimiladas
  const sList = document.getElementById('m-skills-list');
  if (sList) {
    let allSkills = brain.skills || [];
    if (brain.vanguard_diagnostics && brain.vanguard_diagnostics.skills && brain.vanguard_diagnostics.skills.length > 0) {
      const vgSkills = brain.vanguard_diagnostics.skills.map(sk => ({
        name: sk.name,
        description: `${sk.description} (Maestría: ${Math.round((sk.mastery_level || 0.2) * 100)}% | Práctica: ${sk.times_practiced || 0})`,
        steps: (sk.steps || []).map(st => `${st.action} en ${st.target}`)
      }));
      allSkills = [...allSkills, ...vgSkills];
    }
    if (allSkills.length === 0) {
      sList.innerHTML = '<span style="color:var(--text-muted); font-style:italic;">No hay habilidades registradas. Pulsa "📖 Leer Libro / Manual" para que este NPC asimile una receta o técnica.</span>';
    } else {
      sList.innerHTML = allSkills.map(sk => `
        <div style="background:var(--bg-card); padding:0.45rem 0.65rem; border-radius:4px; border-left:2px solid var(--accent-blue); margin-bottom:0.4rem;">
          <div style="font-weight:600; color:#fff;">${_bmEsc(sk.name)}</div>
          <div style="color:var(--text-muted); font-size:0.72rem; margin-top:0.15rem;">${_bmEsc(sk.description)}</div>
          <div style="font-family:var(--font-mono); font-size:0.7rem; color:var(--accent-gold); margin-top:0.25rem;">Pasos: ${_bmEsc((sk.steps || []).join(' → '))}</div>
        </div>
      `).join('');
    }
  }

  // Teoría de la Mente (ToM)
  const tomList = document.getElementById('m-tom-list');
  if (tomList) {
    const toms = brain.tom_models || [];
    if (toms.length === 0) {
      tomList.innerHTML = '<span style="color:var(--text-muted); font-style:italic; font-size:0.75rem;">Modelos ToM de 2º orden en reposo contextual.</span>';
    } else {
      tomList.innerHTML = toms.map(tm => `
        <div style="background:var(--bg-card); padding:0.6rem 0.75rem; border-radius:4px; border:1px solid var(--border-color);">
          <div style="display:flex; justify-content:space-between; margin-bottom:0.25rem;">
            <strong style="color:var(--accent-blue);">${_bmEsc(tm.target_name)}</strong>
            <span style="font-family:var(--font-mono); font-size:0.7rem; color:${tm.suspicion_level > 0.5 ? '#f87171' : '#34d399'};">Sospecha: ${Math.round(Number(tm.suspicion_level || 0) * 100)}%</span>
          </div>
          <div style="font-size:0.72rem; color:var(--text-muted); margin-bottom:0.25rem;">Intención: <em>${_bmEsc(tm.inferred_role_intent)}</em></div>
        </div>
      `).join('');
    }
  }

  // Registro cronológico
  const evoList = document.getElementById('m-evolution-history');
  if (evoList) {
    const snaps = brain.evolution_snapshots || [];
    if (snaps.length > 0) {
      evoList.innerHTML = snaps.map(s => `
        <div>Tick ${s.tick}: ${s.total_bytes} bytes (~${s.total_tokens} tokens) | PAD (${s.pleasure.toFixed(1)}, ${s.arousal.toFixed(1)}, ${s.dominance.toFixed(1)}) | ${s.autonomy_unlocked ? 'Agente Libre' : 'En Guion'}</div>
      `).join('');
    } else {
      evoList.innerHTML = '<div>Registro inicial en Tick 0 capturado. Los snapshots evolucionan con cada /tick o interacción.</div>';
    }
  }

  // Activar subpestaña actual y renderizar el canvas interactivo
  switchBrainSubTab(activeBrainSubTab || 'epistemic');
}

function generateDynamicOfflineBrain(npcName) {
  const nObj = WORLD_DATA.npcs.find(n => n.name === npcName) || {
    name: npcName, role: 'Habitante', family: 'Gremio Libre', age: 35,
    residence_id: 'casa_comunal', workplace_id: 'valle', hobby: 'Pasear al atardecer',
    values: ['Trabajo honesto', 'Respeto comunitario']
  };

  const role = nObj.role;
  const fam = nObj.family || 'Gremio Libre';
  const hobby = nObj.hobby || 'Artesanía';
  const clean = npcName.toLowerCase();

  // Construcción del Grafo Epistémico
  const epiNodes = [
    { id: `kn_${clean}_1`, label: `Maestría en ${role}`, provenance: 'empirical', confidence: 0.94, weight: 1.0, tags: ['oficio', 'maestria'], insight: `El dominio de ${role} exige dedicación constante, precisión en cada herramienta y lealtad a la palabra dada.` },
    { id: `kn_${clean}_2`, label: `Herencia de ${fam}`, provenance: 'mentor', confidence: 0.96, weight: 0.9, tags: ['familia', 'linaje'], insight: `Enseñanza transmitida por los mayores de ${fam}: el sustento de la familia reposa en el trabajo honesto y la honra comunal.` },
    { id: `kn_${clean}_3`, label: `Práctica de ${hobby.substring(0, 16)}`, provenance: 'empirical', confidence: 0.82, weight: 0.7, tags: ['ocio', 'equilibrio'], insight: `Dedicarse a ${hobby} durante el crepúsculo renueva la serenidad interior y despeja la fatiga de la labor.` },
    { id: `kn_${clean}_4`, label: `Tratados Clásicos de ${role.split(' ')[0]}`, provenance: 'literature', confidence: 0.88, weight: 0.8, tags: ['tratado', 'lectura'], insight: `Los antiguos textos de Aethelgard enseñan que ningún trabajo perdura si se abaratan los materiales o se apresura la obra.` },
    { id: `kn_${clean}_5`, label: `Tensiones y Rumores de Aethelgard`, provenance: 'social', confidence: 0.76, weight: 0.6, tags: ['rumores', 'valle'], insight: `Las deudas del banco, los misterios tapiados de la cantera de Peña Gris y el precio del trigo exigen mantenerse cauto y solidario.` }
  ];

  const epiEdges = [
    { source: `kn_${clean}_1`, target: `kn_${clean}_4`, label: 'Aplica en práctica' },
    { source: `kn_${clean}_2`, target: `kn_${clean}_1`, label: 'Guía moral' },
    { source: `kn_${clean}_1`, target: `kn_${clean}_3`, label: 'Complemento vital' },
    { source: `kn_${clean}_2`, target: `kn_${clean}_5`, label: 'Defensa mutua' }
  ];

  // Construcción del Grafo Episódico
  const xpiEvents = [
    { id: `ev_${clean}_1`, title: `Inicio de la Jornada de ${role.split(' ')[0]}`, description: `${npcName} preparó sus herramientas y materiales al despuntar el alba, afinando su rutina para los nuevos pedidos.`, tick: 0, emotional_valence: 0.5, importance: 0.75, system2_reflection: `La preparación minuciosa al inicio de la jornada previene mermas y asegura la reputación del oficio.`, memory_node_link: `kn_${clean}_1` },
    { id: `ev_${clean}_2`, title: `Sobrecarga de Pedidos e Inquietud`, description: `Llegó una orden imprevista de fletes y materiales desde la costa, tensionando los suministros y la paciencia de la cuadrilla.`, tick: 0, emotional_valence: -0.6, importance: 0.85, system2_reflection: `Las prisas forzadas por intermediarios comerciales ponen en riesgo la calidad; jamás se debe abaratar el trabajo.`, memory_node_link: `kn_${clean}_4` },
    { id: `ev_${clean}_3`, title: `Tertulia Vecinal en la Posada El Roble`, description: `Conversación distendida al calor de la lumbre de El Roble compartiendo opiniones sobre el precio del grano y los caminos.`, tick: 0, emotional_valence: 0.6, importance: 0.70, system2_reflection: `La solidaridad entre artesanos y vecinos es el único escudo verdadero frente a las presiones monetarias de Bahiagris.`, memory_node_link: `kn_${clean}_5` },
    { id: `ev_${clean}_4`, title: `Jornada de Ocio y Dedicación a ${hobby.substring(0, 16)}`, description: `${npcName} se tomó unas horas de calma para practicar su afición personal, recuperando serenidad y perspectiva vital.`, tick: 0, emotional_valence: 0.7, importance: 0.60, system2_reflection: `El trabajo dignifica, pero el sosiego en la naturaleza renueva las fuerzas para mantener la templanza.`, memory_node_link: `kn_${clean}_3` }
  ];

  const xpiEdges = [
    { source: `ev_${clean}_1`, target: `ev_${clean}_2`, label: 'Desencadena' },
    { source: `ev_${clean}_2`, target: `ev_${clean}_3`, label: 'Busca consejo' },
    { source: `ev_${clean}_3`, target: `ev_${clean}_4`, label: 'Alivia tensión' }
  ];

  // Curva de Evolución de Agencia
  const evoTraj = [
    { tick: 0, dominance: 0.30, pleasure: 0.20, arousal: 0.50, total_bytes: 980, total_tokens: 120, state: '○ En Guion Rutinario' },
    { tick: 1, dominance: 0.45, pleasure: 0.30, arousal: 0.60, total_bytes: 1120, total_tokens: 142, state: '○ Crecimiento Epistémico' },
    { tick: 2, dominance: 0.60, pleasure: 0.25, arousal: 0.70, total_bytes: 1280, total_tokens: 165, state: '◐ Auto-Currículo Activo' },
    { tick: 3, dominance: 0.50, pleasure: 0.35, arousal: 0.40, total_bytes: 1390, total_tokens: 178, state: '★ Agencia Plena Consolidada' }
  ];

  const cogArch = {
    layers: [
      { id: "layer_sensorium", name: "Buffer Sensorial & Memoria de Trabajo", function: "Captura inmediata de estímulos espaciales, ruido acústico y foco visual.", bytes: 95, tokens: 12, status: "Activo (Tiempo Real)", color: "#38bdf8" },
      { id: "layer_pad", name: "Vector Afectivo PAD & FACS Somático", function: "Mapeo continuo de Placer, Arousal y Dominancia a unidades motoras faciales (Ekman).", bytes: 140, tokens: 18, status: "Dinámico", color: "#10b981" },
      { id: "layer_homeostasis", name: "Homeostasis Biológica & Pulsiones", function: "Regulación de energía vital, necesidad social, tedio/curiosidad y autonomía.", bytes: 110, tokens: 14, status: "Homeostático", color: "#f59e0b" },
      { id: "layer_psyche", name: "Psique Profunda & Gatillos Fóbicos Inconscientes", function: "Anhelos existenciales, sueños a largo plazo, miedos racionales y fobias reflejas (S1).", bytes: 520, tokens: 68, status: "Inmutable / Profundo", color: "#ec4899" },
      { id: "layer_epistemic", name: "Grafo Epistémico Semántico (Red de Certezas)", function: "Conceptos consolidados con porcentaje de verosimilitud y procedencia ontológica.", bytes: 1380, tokens: 175, status: "Indexado en Memoria", color: "#c084fc" },
      { id: "layer_episodic", name: "Memoria Episódica & Reflexiones Sistema 2", function: "Flujo continuo de vivencias con valencia emocional y síntesis abstractas reflexivas.", bytes: 1120, tokens: 142, status: "Sintetizado en Sueño", color: "#06b6d4" },
      { id: "layer_skills", name: "Biblioteca de Habilidades Procedimentales (Voyager)", function: "Protocolos de acción paso a paso, maestría operativa y adaptaciones ante fallos.", bytes: 680, tokens: 85, status: "Ejecutable", color: "#eab308" },
      { id: "layer_tom", name: "Teoría de la Mente (ToM) & Red Social", function: "Modelos mentales de segundo orden sobre vecinos, índices de sospecha y moral ledger.", bytes: 860, tokens: 110, status: "Interpersonal", color: "#f43f5e" }
    ],
    total_bytes: 4905,
    total_tokens: 624,
    architecture_framework: "GARP Dual-Tier (Sistema 1 Heurístico + Sistema 2 LLM Local)"
  };

  return {
    name: nObj.name,
    family: fam,
    role: nObj.role,
    age: nObj.age || 35,
    gender: nObj.gender || (['Valia','Elena','Marta','Sira','Fiona','Maeve','Elowen','Lyra','Tressa','Nessa','Mira','Casilda','Clara','Freya','Samira','Selene','Thalia','Isabel','Beatrice','Yvaine'].includes(npcName) ? 'Femenino' : 'Masculino'),
    cognitive_style: nObj.dialogue_tone || 'Cotidiano, sereno y sobrio',
    core_values: nObj.values || ['Trabajo honesto', 'Respeto comunitario'],
    residence_id: nObj.residence_id || 'casa_valle',
    workplace_id: nObj.workplace_id || 'plaza_valle',
    hobby: hobby,
    autonomy_unlocked: npcName === 'Guy',
    pad: nObj.pad || { pleasure: 0.35, arousal: 0.40, dominance: 0.50, active_emotion_label: 'Calma rutinaria' },
    homeostasis_drives: { energy: 0.85, social_need: 0.50, curiosity: 0.60, autonomy_drive: 0.70, surprise_charge: 0.00 },
    psyche: {
      dreams_and_hopes: [
        `Perfeccionar la labor de ${role} y legar un oficio respetado en Aethelgard`,
        `Disfrutar de su afición (${hobby}) con tranquilidad al final de la jornada`
      ],
      existential_longing: `Ser reconocido como alguien justo y diestro en su oficio de ${role}.`,
      rational_fears: ['Pérdida de sustento por carestía de materiales o sequía en el valle', 'Conflictos violentos o abusos de autoridad burocrática'],
      irrational_phobias: [{ name: 'Pánico a catástrofes y fuego', triggers: ['incendio', 'derrumbe', 'ruina'], intensity: 0.70 }],
      passions: [hobby, 'Trato honesto con los vecinos'],
      aversiones: ['Usura', 'Holgazanería', 'Falsos rumores']
    },
    knowledge_nodes: epiNodes.map(n => ({ id: n.id, topic: n.label, insight: n.insight, provenance: n.provenance, confidence: n.confidence })),
    skills: [
      { name: `Maestría en ${role}`, description: `Protocolo de ejecución práctica de las tareas de ${role}.`, steps: ['Preparar herramientas del oficio', 'Evaluar calidad de materias primas', 'Ejecutar la labor con esmero artesanal'], mastery: 'Años de oficio en Aethelgard' }
    ],
    tom_models: [
      { target_name: 'Valia', inferred_role_intent: 'Posadera protectora y aliada comunal', suspicion_level: 0.05, second_order_beliefs: { 'imagen_de_mi': 'Un habitante honrado y de confianza' }, deceptions_detected_count: 0 },
      { target_name: 'Julian', inferred_role_intent: 'Recaudador de aduanas severo y calculador', suspicion_level: 0.65, second_order_beliefs: { 'imagen_de_mi': 'Un ciudadano más sujeto al cobro de tasas' }, deceptions_detected_count: 0 }
    ],
    memory_telemetry: {
      total_bytes: 4905,
      total_estimated_tokens: 624,
      saturation_risk: 'OPTIMAL'
    },
    evolution_snapshots: [
      { tick: 0, total_bytes: 980, total_tokens: 120, pleasure: 0.20, arousal: 0.50, dominance: 0.30, autonomy_unlocked: false },
      { tick: 1, total_bytes: 1120, total_tokens: 142, pleasure: 0.30, arousal: 0.60, dominance: 0.45, autonomy_unlocked: false },
      { tick: 2, total_bytes: 1280, total_tokens: 165, pleasure: 0.25, arousal: 0.70, dominance: 0.60, autonomy_unlocked: false },
      { tick: 3, total_bytes: 1390, total_tokens: 178, pleasure: 0.35, arousal: 0.40, dominance: 0.50, autonomy_unlocked: false }
    ],
    epistemic_graph: { nodes: epiNodes, edges: epiEdges, total_nodes: epiNodes.length, total_edges: epiEdges.length, avg_confidence: 0.89 },
    episodic_experience_graph: { events: xpiEvents, edges: xpiEdges, total_events: xpiEvents.length, total_edges: xpiEdges.length },
    evolution_trajectory: evoTraj,
    cognitive_architecture: cogArch,
    core_memory_blocks: {
      persona: {
        label: "persona",
        description: "Detalles inquebrantables sobre tu identidad, oficio y tono de voz.",
        value: `Eres ${nObj.name}, ${role} en Aethelgard. Clan: ${fam}. ${nObj.dialogue_tone || 'Cotidiano y sobrio'}. Valores: ${(nObj.values || []).join(', ')}.`,
        chars_current: 240,
        char_limit: 2000,
        read_only: false
      },
      human: {
        label: "human",
        description: "Información e impresiones acumuladas sobre el interlocutor (Aventurero).",
        value: "Nombre: Aventurero. Viajero que recorre el valle en busca de encargos y víveres. Actitud: prudente y respetuosa.",
        chars_current: 110,
        char_limit: 1200,
        read_only: false
      },
      active_task: {
        label: "active_task",
        description: "Misión o quehacer inmediato que guía tus acciones en este turno.",
        value: `Atender las labores cotidianas de ${role} en su puesto de labor.`,
        chars_current: 75,
        char_limit: 800,
        read_only: false
      },
      scratchpad: {
        label: "scratchpad",
        description: "Notas de trabajo en curso y deducciones inmediatas.",
        value: `Revisar el estado de las herramientas y materias primas antes de que avance el ciclo temporal.`,
        chars_current: 95,
        char_limit: 800,
        read_only: false
      }
    },
    bi_temporal_facts: {
      total_facts: 5,
      current_facts_count: 4,
      historical_facts_count: 1,
      facts: [
        { id: `fact_${clean}_01`, subject: nObj.name, predicate: "oficio_oficial", object_value: role, confidence: 0.98, event_tick: 0, asserted_tick: 0, valid_until_tick: null, superseded_by_id: null, is_current: true },
        { id: `fact_${clean}_02`, subject: nObj.name, predicate: "residencia_habitual", object_value: nObj.residence_id || "casa_valle", confidence: 0.95, event_tick: 0, asserted_tick: 0, valid_until_tick: null, superseded_by_id: null, is_current: true },
        { id: `fact_${clean}_03`, subject: "Cerveza de Nessa", predicate: "precio_jarra", object_value: "2 Monedas de Plata", confidence: 0.95, event_tick: 0, asserted_tick: 0, valid_until_tick: null, superseded_by_id: null, is_current: true },
        { id: `fact_${clean}_04`, subject: "Bruno Miller", predicate: "deuda_aduanas", object_value: "200 Monedas de Plata con prórroga solicitada", confidence: 0.90, event_tick: 12, asserted_tick: 12, valid_until_tick: null, superseded_by_id: null, is_current: true },
        { id: `fact_${clean}_05`, subject: "Bruno Miller", predicate: "deuda_aduanas", object_value: "200 Monedas de Plata con embargo inminente", confidence: 0.85, event_tick: 0, asserted_tick: 0, valid_until_tick: 12, superseded_by_id: `fact_${clean}_04`, is_current: false }
      ]
    }
  };
}



// --- MOTOR DE GRAFOS INTERACTIVOS EN CANVAS (EPISTÉMICO, EPISÓDICO & EVOLUCIÓN) ---
let activeBrainSubTab = 'epistemic';
let currentBrainData = null;
let epistemicSimulation = null;
let episodicSimulation = null;

let epistemicZoom = 1.0;
let epistemicPanX = 0;
let epistemicPanY = 0;
let epistemicFilterCategory = 'all';
let epistemicSearchQuery = '';
let draggedNode = null;

function switchBrainSubTab(tab) {
  activeBrainSubTab = tab;
  ['epistemic', 'episodic', 'coremem', 'bitemporal', 'architecture', 'evolution', 'psyche', 'seeding', 'rrfsearch'].forEach(t => {
    const btn = document.getElementById(`btn-bm-${t}`);
    const pane = document.getElementById(`bm-tab-${t}`);
    if (btn) btn.classList.toggle('active', t === tab);
    if (pane) pane.style.display = (t === tab) ? 'block' : 'none';
  });

  // Redibujar según la pestaña activa
  setTimeout(() => {
    if (!currentBrainData) return;
    if (tab === 'epistemic') initEpistemicCanvasGraph(currentBrainData.epistemic_graph);
    else if (tab === 'episodic') initEpisodicCanvasGraph(currentBrainData.episodic_experience_graph);
    else if (tab === 'coremem') renderCoreMemoryBlocks(currentBrainData.core_memory_blocks);
    else if (tab === 'bitemporal') renderBiTemporalTable(currentBrainData.bi_temporal_facts);
    else if (tab === 'architecture') renderArchitectureLayers(currentBrainData.cognitive_architecture);
    else if (tab === 'evolution') renderEvolutionChart(currentBrainData.evolution_trajectory || currentBrainData.evolution_snapshots);
    else if (tab === 'rrfsearch') {
      const b = document.getElementById('bm-rrf-backend');
      if (b && currentBrainData.vanguard_diagnostics) {
        b.textContent = `Backend: ${currentBrainData.vanguard_diagnostics.embedding_backend || 'híbrido'}`;
      }
    }
  }, 50);
}

function renderCoreMemoryBlocks(coreBlocks) {
  const grid = document.getElementById('core-memory-blocks-grid');
  if (!grid) return;
  grid.innerHTML = '';

  if (!coreBlocks || Object.keys(coreBlocks).length === 0) {
    grid.innerHTML = '<div style="color:var(--text-muted); padding:1rem;">No hay bloques de memoria central inicializados.</div>';
    return;
  }

  let totalChars = 0;
  let maxTotalChars = 0;

  const blockIcons = {
    persona: '🎭',
    human: '👤',
    active_task: '🎯',
    scratchpad: '📝'
  };

  for (const [lbl, b] of Object.entries(coreBlocks)) {
    totalChars += (b.chars_current || (b.value || '').length);
    maxTotalChars += (b.char_limit || 1000);
    const icon = blockIcons[lbl] || '📦';
    const curLen = b.chars_current || (b.value || '').length;
    const maxLen = b.char_limit || 1000;
    const pct = Math.min(100, Math.round((curLen / maxLen) * 100));

    const card = document.createElement('div');
    card.style.cssText = 'background:var(--bg-card); border:1px solid var(--border-color); border-radius:var(--radius-sm); padding:1rem; display:flex; flex-direction:column; gap:0.6rem;';
    card.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <strong style="color:var(--accent-blue); font-size:0.9rem; text-transform:uppercase;">${icon} &lt;${_bmEsc(b.label)}&gt;</strong>
        <span style="font-size:0.72rem; font-family:var(--font-mono); color:${pct > 85 ? '#ef4444' : '#34d399'};">${curLen} / ${maxLen} car. (${pct}%)</span>
      </div>
      <div style="font-size:0.72rem; color:var(--text-muted); line-height:1.35;"><em>${_bmEsc(b.description)}</em></div>
      <div class="progress-bar-wrap" style="height:4px;">
        <div class="progress-bar-fill" style="width:${pct}%; background:${pct > 85 ? '#ef4444' : 'var(--accent-blue)'};"></div>
      </div>
      <textarea id="cm-editor-${_bmEsc(b.label)}" style="background:#080c14; border:1px solid var(--border-color); color:#f1f5f9; padding:0.6rem; border-radius:4px; font-family:var(--font-mono); font-size:0.78rem; width:100%; height:130px; resize:vertical;">${_bmEsc(b.value || '')}</textarea>
      <div style="display:flex; justify-content:flex-end; gap:0.5rem;">
        <button class="btn btn-primary btn-sm" data-label="${_bmEsc(b.label)}" onclick="saveCoreMemoryBlock(this.getAttribute('data-label'))" style="font-size:0.72rem;">💾 Guardar &lt;${_bmEsc(b.label)}&gt;</button>
      </div>
    `;
    grid.appendChild(card);
  }

  const badge = document.getElementById('cm-total-chars-badge');
  if (badge) badge.textContent = `${totalChars.toLocaleString()} / ${maxTotalChars.toLocaleString()} car.`;
}

async function saveCoreMemoryBlock(label) {
  const txtArea = document.getElementById(`cm-editor-${label}`);
  if (!txtArea) return;
  const newVal = txtArea.value.trim();

  if (currentBrainData && currentBrainData.core_memory_blocks && currentBrainData.core_memory_blocks[label]) {
    currentBrainData.core_memory_blocks[label].value = newVal;
    currentBrainData.core_memory_blocks[label].chars_current = newVal.length;
  }

  if (isOnlineServer) {
    try {
      const res = await fetch('/api/memory/core/rewrite', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ npc_name: currentModalNPC, label: label, new_value: newVal })
      });
      const d = await res.json();
      if (d.success) {
        alert(`✔ Bloque <${label}> actualizado con éxito en la memoria central del NPC.`);
        return;
      }
    } catch (e) {
      console.warn("Error saving core memory online:", e);
    }
  }
  alert(`✔ Bloque <${label}> actualizado para ${currentModalNPC} (Modo Local).`);
  renderCoreMemoryBlocks(currentBrainData.core_memory_blocks);
}

function renderBiTemporalTable(factsData) {
  const tbody = document.getElementById('bt-facts-table-body');
  if (!tbody) return;
  tbody.innerHTML = '';

  const facts = (factsData && factsData.facts) ? factsData.facts : [];
  const curCount = facts.filter(f => f.is_current).length;
  const histCount = facts.length - curCount;

  const curEl = document.getElementById('bt-current-count');
  if (curEl) curEl.textContent = curCount;
  const histEl = document.getElementById('bt-historical-count');
  if (histEl) histEl.textContent = histCount;

  if (facts.length === 0) {
    tbody.innerHTML = '<tr><td colspan="8" style="text-align:center; color:var(--text-muted); padding:1rem;">Sin aserciones bi-temporales registradas aún.</td></tr>';
    return;
  }

  facts.forEach(f => {
    const tr = document.createElement('tr');
    const stBadge = f.is_current
      ? '<span style="background:rgba(16,185,129,0.15); color:#34d399; padding:2px 6px; border-radius:3px; font-family:var(--font-mono); font-size:0.7rem;">🟢 Vigente</span>'
      : '<span style="background:rgba(239,68,68,0.15); color:#f87171; padding:2px 6px; border-radius:3px; font-family:var(--font-mono); font-size:0.7rem;">🔴 Superado</span>';

    tr.innerHTML = `
      <td>${stBadge}</td>
      <td><strong style="color:#fff;">${_bmEsc(f.subject)}</strong></td>
      <td style="color:var(--accent-gold); font-family:var(--font-mono);">${_bmEsc(f.predicate)}</td>
      <td style="color:#e2e8f0;">${_bmEsc(f.object_value)}</td>
      <td style="font-family:var(--font-mono); color:var(--accent-green);">${Math.round((f.confidence||0.9)*100)}%</td>
      <td style="font-family:var(--font-mono);">T-${Number(f.event_tick || 0)}</td>
      <td style="font-family:var(--font-mono); color:${f.valid_until_tick ? '#f87171' : 'var(--text-muted)'};">${f.valid_until_tick ? `T-${Number(f.valid_until_tick)}` : 'Infinito (Vigente)'}</td>
      <td style="font-family:var(--font-mono); font-size:0.7rem; color:var(--accent-blue);">${_bmEsc(f.superseded_by_id || '—')}</td>
    `;
    tbody.appendChild(tr);
  });
}

function filterBiTemporalAsOf() {
  const input = document.getElementById('bt-asof-input');
  const asOfTick = parseInt(input.value) || 0;
  if (!currentBrainData || !currentBrainData.bi_temporal_facts) return;

  const facts = currentBrainData.bi_temporal_facts.facts || [];
  const asOfFacts = facts.filter(f => {
    return f.event_tick <= asOfTick && (f.valid_until_tick === null || f.valid_until_tick === undefined || f.valid_until_tick > asOfTick);
  });

  renderBiTemporalTable({ facts: asOfFacts });
}

function setEpistemicCategoryFilter(cat) {
  epistemicFilterCategory = cat;
  ['all', 'core_mastery', 'theory', 'family_heritage', 'territory_biome', 'social_awareness', 'craft_secret', 'existential_purpose'].forEach(c => {
    const b = document.getElementById(`filter-ep-${c}`);
    if (b) b.classList.toggle('active', c === cat);
  });
}

function filterEpistemicNodes() {
  const q = (document.getElementById('epistemic-search-box').value || '').toLowerCase().trim();
  epistemicSearchQuery = q;
}

function zoomEpistemicGraph(scaleFactor) {
  epistemicZoom = Math.max(0.6, Math.min(2.2, epistemicZoom * scaleFactor));
}

function resetEpistemicGraphView() {
  epistemicZoom = 1.0;
  epistemicPanX = 0;
  epistemicPanY = 0;
  epistemicFilterCategory = 'all';
  epistemicSearchQuery = '';
  const sBox = document.getElementById('epistemic-search-box');
  if (sBox) sBox.value = '';
  setEpistemicCategoryFilter('all');
}

function renderArchitectureLayers(arch) {
  const grid = document.getElementById('arch-layers-cards-grid');
  if (!grid) return;
  if (!arch || !arch.layers) {
    grid.innerHTML = '<div style="color:var(--text-muted); padding:1rem;">Arquitectura modular en reposo.</div>';
    return;
  }

  document.getElementById('arch-total-bytes').textContent = `${arch.total_bytes.toLocaleString()} B`;
  document.getElementById('arch-total-tokens').textContent = `~${arch.total_tokens} tokens`;
  const fBadge = document.getElementById('arch-framework-badge');
  if (fBadge) fBadge.textContent = arch.architecture_framework || "GARP Dual-Tier Architecture";

  grid.innerHTML = arch.layers.map(l => `
    <div style="background:var(--bg-card); border:1px solid var(--border-color); border-left:4px solid ${_bmEsc(l.color || '#38bdf8')}; border-radius:var(--radius-sm); padding:0.85rem; display:flex; flex-direction:column; justify-content:space-between; gap:0.5rem; transition:transform 0.15s ease;" onmouseenter="this.style.transform='translateY(-2px)'" onmouseleave="this.style.transform='none'">
      <div>
        <div style="display:flex; justify-content:space-between; align-items:start; margin-bottom:0.35rem;">
          <strong style="color:#fff; font-size:0.85rem;">${_bmEsc(l.name)}</strong>
          <span style="font-size:0.65rem; background:rgba(255,255,255,0.08); color:${_bmEsc(l.color || '#38bdf8')}; padding:2px 5px; border-radius:3px; font-family:var(--font-mono);">${_bmEsc(l.status)}</span>
        </div>
        <div style="font-size:0.75rem; color:var(--text-muted); line-height:1.4;">${_bmEsc(l.function)}</div>
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center; background:var(--bg-surface); padding:0.4rem 0.6rem; border-radius:4px; font-family:var(--font-mono); font-size:0.75rem; margin-top:0.35rem;">
        <span>RAM: <strong style="color:var(--accent-gold);">${Number(l.bytes || 0)} B</strong></span>
        <span>Tokens: <strong style="color:var(--accent-blue);">~${Number(l.tokens || 0)}</strong></span>
      </div>
    </div>
  `).join('');
}

// --- 1. RENDERIZADO DEL GRAFO EPISTÉMICO (RED DE CONOCIMIENTOS CON FÍSICA & DRAG) ---
function initEpistemicCanvasGraph(graphData) {
  const canvas = document.getElementById('canvas-epistemic-graph');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const rect = canvas.getBoundingClientRect();
  canvas.width = rect.width * window.devicePixelRatio || 750;
  canvas.height = rect.height * window.devicePixelRatio || 420;
  ctx.scale(window.devicePixelRatio || 1, window.devicePixelRatio || 1);
  const W = rect.width || 750;
  const H = rect.height || 420;

  if (epistemicSimulation) cancelAnimationFrame(epistemicSimulation);

  if (!graphData || !graphData.nodes || graphData.nodes.length === 0) {
    ctx.fillStyle = '#64748b';
    ctx.font = '14px JetBrains Mono';
    ctx.fillText('Sin nodos epistémicos disponibles.', W/2 - 100, H/2);
    return;
  }

  // Inicializar posiciones de los nodos
  const nodes = graphData.nodes.map((n, idx) => {
    const angle = (idx / graphData.nodes.length) * Math.PI * 2;
    const radius = Math.min(W, H) * 0.34;
    return {
      ...n,
      x: W/2 + Math.cos(angle) * radius,
      y: H/2 + Math.sin(angle) * radius,
      vx: 0,
      vy: 0,
      radius: 20 + (n.weight || 0.8) * 12
    };
  });

  let selectedNode = nodes[0];
  renderEpistemicNodeDetails(selectedNode, graphData);

  // Colores por categoría y procedencia
  const provColors = {
    literature: '#38bdf8', // Azul cian
    empirical: '#10b981',  // Verde esmeralda
    mentor: '#c084fc',     // Púrpura linaje
    social: '#f59e0b',     // Dorado rumores
    epiphany: '#ec4899'    // Magenta reflexión S2
  };

  // Manejo de interacción de ratón (Selección y Arrastre libre con Física)
  canvas.onmousedown = (e) => {
    const cRect = canvas.getBoundingClientRect();
    const mx = (e.clientX - cRect.left - W/2) / epistemicZoom + W/2;
    const my = (e.clientY - cRect.top - H/2) / epistemicZoom + H/2;
    for (let n of nodes) {
      const dist = Math.hypot(n.x - mx, n.y - my);
      if (dist <= n.radius + 10) {
        draggedNode = n;
        selectedNode = n;
        renderEpistemicNodeDetails(n, graphData);
        break;
      }
    }
  };

  canvas.onmousemove = (e) => {
    if (!draggedNode) return;
    const cRect = canvas.getBoundingClientRect();
    const mx = (e.clientX - cRect.left - W/2) / epistemicZoom + W/2;
    const my = (e.clientY - cRect.top - H/2) / epistemicZoom + H/2;
    draggedNode.x = mx;
    draggedNode.y = my;
    draggedNode.vx = 0;
    draggedNode.vy = 0;
  };

  window.addEventListener('mouseup', () => { draggedNode = null; });

  // Bucle de animación con fuerzas físicas suaves
  function animate() {
    ctx.clearRect(0, 0, W, H);
    ctx.save();
    ctx.translate(W/2, H/2);
    ctx.scale(epistemicZoom, epistemicZoom);
    ctx.translate(-W/2, -H/2);

    // Fuerza de atracción al centro y repulsión entre nodos
    for (let i = 0; i < nodes.length; i++) {
      const n1 = nodes[i];
      if (n1 === draggedNode) continue;
      n1.vx += (W/2 - n1.x) * 0.0015;
      n1.vy += (H/2 - n1.y) * 0.0015;

      for (let j = i + 1; j < nodes.length; j++) {
        const n2 = nodes[j];
        const dx = n2.x - n1.x;
        const dy = n2.y - n1.y;
        const dist = Math.hypot(dx, dy) || 1;
        if (dist < 190) {
          const force = (190 - dist) / 190 * 0.40;
          n1.vx -= (dx / dist) * force;
          n1.vy -= (dy / dist) * force;
          n2.vx += (dx / dist) * force;
          n2.vy += (dy / dist) * force;
        }
      }
    }

    // Dibujar Aristas
    (graphData.edges || []).forEach(edge => {
      const src = nodes.find(n => n.id === edge.source);
      const tgt = nodes.find(n => n.id === edge.target);
      if (src && tgt) {
        // Fuerza elástica de arista
        const dx = tgt.x - src.x;
        const dy = tgt.y - src.y;
        const dist = Math.hypot(dx, dy) || 1;
        const spring = (dist - 150) * 0.006;
        if (src !== draggedNode) { src.vx += (dx / dist) * spring; src.vy += (dy / dist) * spring; }
        if (tgt !== draggedNode) { tgt.vx -= (dx / dist) * spring; tgt.vy -= (dy / dist) * spring; }

        ctx.strokeStyle = (src === selectedNode || tgt === selectedNode) ? 'rgba(56, 189, 248, 0.45)' : 'rgba(255, 255, 255, 0.12)';
        ctx.lineWidth = (src === selectedNode || tgt === selectedNode) ? 2.2 : 1.2;
        ctx.beginPath();
        ctx.moveTo(src.x, src.y);
        ctx.lineTo(tgt.x, tgt.y);
        ctx.stroke();

        // Etiqueta de la arista en el punto medio
        const midX = (src.x + tgt.x) / 2;
        const midY = (src.y + tgt.y) / 2;
        ctx.fillStyle = 'rgba(148, 163, 184, 0.75)';
        ctx.font = '9px JetBrains Mono';
        ctx.fillText(edge.label || '', midX - 18, midY - 4);
      }
    });

    // Actualizar y dibujar Nodos
    nodes.forEach(n => {
      if (n !== draggedNode) {
        n.x += n.vx;
        n.y += n.vy;
        n.vx *= 0.88;
        n.vy *= 0.88;

        n.x = Math.max(n.radius + 20, Math.min(W - n.radius - 20, n.x));
        n.y = Math.max(n.radius + 20, Math.min(H - n.radius - 20, n.y));
      }

      const col = provColors[n.provenance] || '#38bdf8';
      const isSel = (n === selectedNode);

      // Filtro por categoría o búsqueda
      let isDimmed = false;
      if (epistemicFilterCategory !== 'all' && n.category !== epistemicFilterCategory) {
        isDimmed = true;
      }
      if (epistemicSearchQuery && !n.label.toLowerCase().includes(epistemicSearchQuery) && !(n.insight||'').toLowerCase().includes(epistemicSearchQuery)) {
        isDimmed = true;
      }

      ctx.globalAlpha = isDimmed ? 0.22 : 1.0;

      // Aura de selección
      if (isSel) {
        ctx.fillStyle = 'rgba(245, 158, 11, 0.28)';
        ctx.beginPath();
        ctx.arc(n.x, n.y, n.radius + 10, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = 'var(--accent-gold)';
        ctx.lineWidth = 2.5;
        ctx.stroke();
      }

      // Círculo principal del nodo
      const grad = ctx.createRadialGradient(n.x - 4, n.y - 4, 3, n.x, n.y, n.radius);
      grad.addColorStop(0, '#ffffff');
      grad.addColorStop(0.35, col);
      grad.addColorStop(1, '#090d16');

      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(n.x, n.y, n.radius, 0, Math.PI * 2);
      ctx.fill();

      ctx.strokeStyle = col;
      ctx.lineWidth = 2;
      ctx.stroke();

      // Etiqueta del nodo
      ctx.fillStyle = isSel ? '#fff' : '#f1f5f9';
      ctx.font = isSel ? 'bold 11px Inter' : '10px Inter';
      ctx.textAlign = 'center';
      const shortLabel = n.label.length > 20 ? n.label.substring(0, 18) + '...' : n.label;
      ctx.fillText(shortLabel, n.x, n.y + n.radius + 14);

      // Certeza %
      ctx.fillStyle = col;
      ctx.font = 'bold 9px JetBrains Mono';
      ctx.fillText(`${Math.round(n.confidence * 100)}%`, n.x, n.y + 4);
    });

    ctx.restore();
    ctx.globalAlpha = 1.0;
    epistemicSimulation = requestAnimationFrame(animate);
  }
  animate();

  const statsEl = document.getElementById('epistemic-summary-stats');
  if (statsEl) {
    statsEl.textContent = `Nodos: ${graphData.total_nodes || nodes.length} | Aristas: ${graphData.total_edges || (graphData.edges||[]).length} | Certeza Media: ${Math.round((graphData.avg_confidence || 0.91)*100)}%`;
  }
}

function renderEpistemicNodeDetails(node, graphData) {
  const el = document.getElementById('epistemic-node-details');
  if (!el || !node) return;
  const provIcons = {
    literature: '📚 Tratado / Crónicas de Gremio',
    empirical: '🧪 Práctica Empírica Cotidiana',
    mentor: '🎓 Transmisión de Linaje y Mentor',
    social: '🗣️ Intercambio Social y Rumores',
    epiphany: '💡 Convicción Existencial (Sistema 2)'
  };

  // Buscar aristas conectadas
  const edges = (graphData && graphData.edges) ? graphData.edges.filter(e => e.source === node.id || e.target === node.id) : [];
  const edgePills = edges.map(e => {
    const otherId = (e.source === node.id) ? e.target : e.source;
    const otherNode = (graphData && graphData.nodes) ? graphData.nodes.find(n => n.id === otherId) : null;
    const otherLabel = otherNode ? otherNode.label : otherId;
    return `<span style="display:inline-block; background:rgba(56,189,248,0.12); color:#38bdf8; padding:2px 6px; border-radius:3px; font-size:0.7rem; margin:2px;" title="${_bmEsc(e.label || '')}">➔ ${_bmEsc(otherLabel)}</span>`;
  }).join(' ');

  el.innerHTML = `
    <div style="font-weight:700; color:#fff; font-size:1rem; margin-bottom:0.35rem;">${_bmEsc(node.label)}</div>
    <div style="font-size:0.75rem; color:var(--accent-gold); font-family:var(--font-mono); margin-bottom:0.6rem;">
      ${_bmEsc(provIcons[node.provenance] || node.provenance)}
    </div>
    <div style="background:var(--bg-surface); padding:0.75rem; border-radius:var(--radius-sm); border-left:3px solid var(--accent-blue); margin-bottom:0.75rem;">
      <div style="font-size:0.7rem; color:var(--text-muted); text-transform:uppercase; font-family:var(--font-mono); margin-bottom:0.3rem;">Insight Asimilado:</div>
      <div style="font-style:italic; color:#e2e8f0; font-size:0.82rem; line-height:1.45;">"${_bmEsc(node.insight)}"</div>
    </div>
    <div style="font-family:var(--font-mono); font-size:0.75rem; display:flex; justify-content:space-between; margin-bottom:0.35rem;">
      <span>Certeza Epistémica:</span>
      <strong style="color:var(--accent-green); font-size:0.85rem;">${Math.round(Number(node.confidence || 0) * 100)}%</strong>
    </div>
    <div class="progress-bar-wrap" style="height:6px; margin-bottom:0.8rem;">
      <div class="progress-bar-fill" style="width:${Math.round(Number(node.confidence || 0) * 100)}%; background:var(--accent-green);"></div>
    </div>
    <div style="font-size:0.72rem; color:var(--text-muted); margin-bottom:0.6rem;">
      <strong>Categoría:</strong> <span style="color:#cbd5e1;">${_bmEsc(node.category_label || node.category || 'General')}</span>
    </div>
    <div style="font-size:0.72rem; color:var(--text-muted); margin-bottom:0.6rem;">
      <strong>Conceptos Conectados:</strong><br>${edgePills || '<span style="font-style:italic;">Nodo terminal</span>'}
    </div>
    <div style="font-size:0.7rem; color:var(--text-muted);">
      <strong>Etiquetas:</strong> ${(node.tags || []).map(_bmEsc).join(', ')}
    </div>
  `;
}

// --- 2. RENDERIZADO DEL GRAFO EPISÓDICO (EXPERIENCIAS) ---
function initEpisodicCanvasGraph(xpData) {
  const canvas = document.getElementById('canvas-episodic-graph');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const rect = canvas.getBoundingClientRect();
  canvas.width = rect.width * window.devicePixelRatio || 750;
  canvas.height = rect.height * window.devicePixelRatio || 420;
  ctx.scale(window.devicePixelRatio || 1, window.devicePixelRatio || 1);
  const W = rect.width || 750;
  const H = rect.height || 420;

  if (episodicSimulation) cancelAnimationFrame(episodicSimulation);

  if (!xpData || !xpData.events || xpData.events.length === 0) {
    ctx.fillStyle = '#64748b';
    ctx.font = '14px JetBrains Mono';
    ctx.fillText('Sin registros episódicos capturados.', W/2 - 100, H/2);
    return;
  }

  const events = xpData.events.map((ev, idx) => {
    const stepX = (W - 140) / Math.max(1, xpData.events.length - 1);
    return {
      ...ev,
      x: 70 + idx * stepX,
      y: H/2 + (ev.emotional_valence > 0 ? -45 : (ev.emotional_valence < 0 ? 45 : 0)),
      radius: 18 + (ev.importance || 0.6) * 12
    };
  });

  let selectedEvent = events[events.length - 1];
  renderEpisodicEventDetails(selectedEvent);

  canvas.onmousedown = (e) => {
    const cRect = canvas.getBoundingClientRect();
    const mx = e.clientX - cRect.left;
    const my = e.clientY - cRect.top;
    for (let ev of events) {
      if (Math.hypot(ev.x - mx, ev.y - my) <= ev.radius + 8) {
        selectedEvent = ev;
        renderEpisodicEventDetails(ev);
        break;
      }
    }
  };

  function draw() {
    ctx.clearRect(0, 0, W, H);

    // Línea temporal base
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.12)';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(40, H/2);
    ctx.lineTo(W - 40, H/2);
    ctx.stroke();

    // Enlaces causales entre sucesos
    for (let i = 0; i < events.length - 1; i++) {
      const e1 = events[i];
      const e2 = events[i+1];
      ctx.strokeStyle = 'rgba(56, 189, 248, 0.35)';
      ctx.lineWidth = 2;
      ctx.setLineDash([4, 4]);
      ctx.beginPath();
      ctx.moveTo(e1.x, e1.y);
      ctx.lineTo(e2.x, e2.y);
      ctx.stroke();
      ctx.setLineDash([]);
    }

    // Dibujar cada hito vivencial
    events.forEach(ev => {
      const isSel = (ev === selectedEvent);
      const col = ev.emotional_valence > 0 ? '#10b981' : (ev.emotional_valence < 0 ? '#ef4444' : '#f59e0b');

      if (isSel) {
        ctx.fillStyle = 'rgba(245, 158, 11, 0.25)';
        ctx.beginPath();
        ctx.arc(ev.x, ev.y, ev.radius + 8, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = 'var(--accent-gold)';
        ctx.lineWidth = 2;
        ctx.stroke();
      }

      ctx.fillStyle = col;
      ctx.beginPath();
      ctx.arc(ev.x, ev.y, ev.radius, 0, Math.PI * 2);
      ctx.fill();

      ctx.strokeStyle = '#fff';
      ctx.lineWidth = 1.5;
      ctx.stroke();

      // Icono interior
      ctx.fillStyle = '#000';
      ctx.font = 'bold 11px Inter';
      ctx.textAlign = 'center';
      ctx.fillText(ev.emotional_valence > 0 ? '▲' : '▼', ev.x, ev.y + 4);

      // Título del evento
      ctx.fillStyle = '#cbd5e1';
      ctx.font = '10px Inter';
      ctx.fillText(ev.title.length > 18 ? ev.title.substring(0, 16) + '..' : ev.title, ev.x, ev.y + ev.radius + 14);

      ctx.fillStyle = 'var(--text-muted)';
      ctx.font = '9px JetBrains Mono';
      ctx.fillText(`Tick ${ev.tick}`, ev.x, ev.y - ev.radius - 6);
    });

    episodicSimulation = requestAnimationFrame(draw);
  }
  draw();
}

function renderEpisodicEventDetails(ev) {
  const el = document.getElementById('episodic-event-details');
  if (!el || !ev) return;
  el.innerHTML = `
    <div style="font-weight:700; color:#fff; font-size:0.95rem; margin-bottom:0.25rem;">${_bmEsc(ev.title)}</div>
    <div style="font-size:0.75rem; color:var(--accent-blue); font-family:var(--font-mono); margin-bottom:0.5rem;">Tick Registrado: ${Number(ev.tick || 0)} | Peso Mnémico: ${(Number(ev.importance || 0)*10).toFixed(1)}/10</div>
    
    <div style="background:var(--bg-surface); padding:0.65rem; border-radius:4px; border-left:3px solid ${ev.emotional_valence>0?'#10b981':'#ef4444'}; margin-bottom:0.75rem;">
      <div style="font-size:0.72rem; color:var(--text-muted); text-transform:uppercase; margin-bottom:0.2rem;">Suceso Vivido:</div>
      <div style="color:#f1f5f9; font-size:0.8rem;">"${_bmEsc(ev.event_text)}"</div>
    </div>

    <div style="background:rgba(245, 158, 11, 0.08); padding:0.65rem; border-radius:4px; border:1px solid rgba(245, 158, 11, 0.25); margin-bottom:0.75rem;">
      <div style="font-size:0.72rem; color:var(--accent-gold); font-weight:700; text-transform:uppercase; margin-bottom:0.2rem;">✦ Reflexión Inducida (Sistema 2):</div>
      <div style="font-style:italic; color:#e2e8f0; font-size:0.78rem;">"${_bmEsc(ev.reflection_generated || 'Consolidado sin disonancia cognitiva.')}"</div>
    </div>

    <div style="font-size:0.75rem; font-family:var(--font-mono); color:var(--text-muted);">
      <strong>Capa:</strong> ${_bmEsc(ev.memory_layer || 'consolidated_permanent')}<br>
      <strong>Valencia Afectiva:</strong> <span style="color:${ev.emotional_valence>0?'#10b981':'#ef4444'}">${ev.emotional_valence > 0 ? '+'+ev.emotional_valence : ev.emotional_valence}</span>
    </div>
  `;
}

// --- 3. RENDERIZADO DE LA CURVA DE EVOLUCIÓN TEMPORAL ---
function renderEvolutionChart(trajectory) {
  const canvas = document.getElementById('canvas-evolution-chart');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const rect = canvas.getBoundingClientRect();
  canvas.width = rect.width * window.devicePixelRatio || 750;
  canvas.height = rect.height * window.devicePixelRatio || 280;
  ctx.scale(window.devicePixelRatio || 1, window.devicePixelRatio || 1);
  const W = rect.width || 750;
  const H = rect.height || 280;

  ctx.clearRect(0, 0, W, H);

  if (!trajectory || trajectory.length === 0) {
    ctx.fillStyle = '#64748b';
    ctx.font = '14px JetBrains Mono';
    ctx.fillText('Sin datos cronológicos suficientes.', W/2 - 100, H/2);
    return;
  }

  const paddingLeft = 50;
  const paddingRight = 40;
  const paddingTop = 30;
  const paddingBottom = 40;
  const graphW = W - paddingLeft - paddingRight;
  const graphH = H - paddingTop - paddingBottom;

  // Ejes y rejilla
  ctx.strokeStyle = 'rgba(255, 255, 255, 0.08)';
  ctx.lineWidth = 1;
  for (let i = 0; i <= 4; i++) {
    const y = paddingTop + (graphH / 4) * i;
    ctx.beginPath();
    ctx.moveTo(paddingLeft, y);
    ctx.lineTo(W - paddingRight, y);
    ctx.stroke();

    ctx.fillStyle = '#64748b';
    ctx.font = '9px JetBrains Mono';
    ctx.textAlign = 'right';
    ctx.fillText((1.0 - (i * 0.5)).toFixed(1), paddingLeft - 8, y + 3);
  }

  // Dibujar series: Dominancia (Agencia), Placer, Arousal
  function drawSeries(key, color, minV, maxV) {
    ctx.strokeStyle = color;
    ctx.lineWidth = 2.5;
    ctx.beginPath();

    trajectory.forEach((pt, idx) => {
      const x = paddingLeft + (idx / Math.max(1, trajectory.length - 1)) * graphW;
      const val = pt[key] !== undefined ? pt[key] : 0.0;
      const normY = (val - minV) / (maxV - minV);
      const y = paddingTop + (1 - normY) * graphH;
      if (idx === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    });
    ctx.stroke();

    // Puntos
    trajectory.forEach((pt, idx) => {
      const x = paddingLeft + (idx / Math.max(1, trajectory.length - 1)) * graphW;
      const val = pt[key] !== undefined ? pt[key] : 0.0;
      const normY = (val - minV) / (maxV - minV);
      const y = paddingTop + (1 - normY) * graphH;
      ctx.fillStyle = color;
      ctx.beginPath();
      ctx.arc(x, y, 4, 0, Math.PI * 2);
      ctx.fill();
    });
  }

  drawSeries('dominance', '#38bdf8', -1.0, 1.0);
  drawSeries('pleasure', '#10b981', -1.0, 1.0);
  drawSeries('arousal', '#f59e0b', 0.0, 1.0);

  // Etiquetas X
  ctx.fillStyle = '#94a3b8';
  ctx.font = '10px JetBrains Mono';
  ctx.textAlign = 'center';
  trajectory.forEach((pt, idx) => {
    const x = paddingLeft + (idx / Math.max(1, trajectory.length - 1)) * graphW;
    ctx.fillText(`T-${pt.tick}`, x, H - paddingBottom + 18);
  });
}

// --- FUNCIONES DE SEEDING Y ACELERACIÓN COGNITIVA (v40) ---
function modalOpenSeeding() {
  switchBrainSubTab('seeding');
  const targetEl = document.getElementById('seeding-target-npc-name');
  if (targetEl) targetEl.textContent = currentModalNPC;
}

async function applySeedingPreset(presetId) {
  if (!currentModalNPC) return;
  if (!confirm(`¿Deseas inyectar el arquetipo de memoria '${presetId}' en el córtex de ${currentModalNPC}?`)) return;

  if (isOnlineServer) {
    try {
      const res = await fetch('/api/npc/inject_memory', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          npc_name: currentModalNPC,
          preset_id: presetId
        })
      });
      const data = await res.json();
      if (data.success) {
        showSeedingFeedback(`✔ Sembrado exitoso: ${data.status_message} (Eventos: ${data.injected_counts.events}, Reflexiones: ${data.injected_counts.reflections}, Hechos: ${data.injected_counts.facts})`);
        openNPCBrainModal(currentModalNPC);
        setTimeout(() => switchBrainSubTab('seeding'), 100);
        return;
      } else {
        alert(`Error: ${data.error}`);
        return;
      }
    } catch (e) {
      console.error("Error al inyectar preset:", e);
    }
  }
  showSeedingFeedback(`✔ Arquetipo '${presetId}' simulado en ${currentModalNPC}.`);
  openNPCBrainModal(currentModalNPC);
  setTimeout(() => switchBrainSubTab('seeding'), 100);
}

async function submitCustomSeeding() {
  if (!currentModalNPC) return;
  const narr = document.getElementById('seeding-custom-narrative').value.trim();
  const aff = document.getElementById('seeding-custom-affinity').value;
  const aut = document.getElementById('seeding-custom-autonomy').checked;

  if (!narr && !aff && !aut) {
    alert("Por favor escribe una vivencia narrativa o selecciona una afinidad para inyectar.");
    return;
  }

  if (isOnlineServer) {
    try {
      const res = await fetch('/api/npc/inject_memory', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          npc_name: currentModalNPC,
          custom_data: {
            narrative_biography: narr,
            player_affinity: aff || null,
            unlock_autonomy: aut
          }
        })
      });
      const data = await res.json();
      if (data.success) {
        document.getElementById('seeding-custom-narrative').value = '';
        showSeedingFeedback(`✔ Inyección personalizada aplicada en ${currentModalNPC}: ${data.status_message}`);
        openNPCBrainModal(currentModalNPC);
        setTimeout(() => switchBrainSubTab('seeding'), 100);
        return;
      } else {
        alert(`Error: ${data.error}`);
        return;
      }
    } catch (e) {
      console.error("Error al inyectar custom seeding:", e);
    }
  }
  showSeedingFeedback(`✔ Memoria personalizada inyectada en ${currentModalNPC}.`);
  openNPCBrainModal(currentModalNPC);
  setTimeout(() => switchBrainSubTab('seeding'), 100);
}

function showSeedingFeedback(msg) {
  const box = document.getElementById('seeding-feedback-box');
  if (box) {
    box.style.display = 'block';
    box.textContent = msg;
    setTimeout(() => { box.style.display = 'none'; }, 6000);
  }
}

// [Motor Cartográfico 2D v40 cargado desde web/cartography_engine.js]

