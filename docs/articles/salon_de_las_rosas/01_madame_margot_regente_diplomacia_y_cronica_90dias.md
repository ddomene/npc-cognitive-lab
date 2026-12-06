# Artículo 01 · Madame Margot: Crónica de la Regente, Arquitectura Cognitiva de Diplomacia y Comportamiento Empírico a 90 Días

> ⬅️ [Índice de la Subserie](README.md) · ◀️ [Artículo 00](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · ▶️ [Artículo 02](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](../en/salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · [🇫🇷 Français](../fr/salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · [🇩🇪 Deutsch](../de/salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md)

**Autoría:** Equipo de Investigación *NPC Cognitive Lab (Aethelgard v40)*  
**Subserie:** El Salón de las Rosas (`01/05` · Dossier Individual) · **Estudio maestro:** [Artículo 00](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)  
**Preset oficial integrado:** [`salon_madame_margot`](../../../memory/cognitive_seeding.py#L342-L443) · **Datos empíricos:** [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json) [7]

![Retrato editorial de Madame Margot, Regente del Salón de las Rosas](images/salon_01_portada_madame_margot.png)

> **Resumen ejecutivo.** A sus 49 años, **Madame Margot** es el eje institucional del **Salón de las Rosas (`casa_meretrices`)**: regente diplomática, garante del asilo inviolable de `Rosalía` frente al banquero `Silas Beaumont` y arquitecta de las alianzas gremiales con `Valia` y `Sylvia`. Al inyectar su perfil de *Cognitive Seeding* de 8 capas (`PAD₀ = (0,35; 0,45; 0,88)`, `protocolo_diplomatico_salon = 0,92`, enemistad `-0,72` con `Silas` y rivalidad `-0,55` con `Julian`) y dejar evolucionar el mundo completo de 205 NPCs durante **90 días (`8.640` ticks)**, documentamos:
>
> - **Crecimiento patrimonial sostenido:** de `85,00 MP` a **`582,09 MP`** (`+497,09 MP`), anclado en `2.755` ticks de `WORK_CRAFT` (`31,9 %`) y `71` ticks de ejecución de su plan autónomo HTN (*«Hacer del Salón un refugio de distinción y alta conversa»*).
> - **Liderazgo político auditable (Día 45, `T-4325`):** propuso y ganó la **Asamblea Comunal de Rebaja Fiscal (`LOWER_TAXES`)** por **`11 SÍ / 2 NO / 1 ABSTENCIÓN`**, movilizando el voto unánime de las cinco damas y el bloque artesanal contra `Silas` (`-0,32 NO`) y `Julian` (`-0,32 NO`).
> - **Expansión polímata de habilidades Voyager (`1 → 9` artes):** absorbió las cuatro artes de sus protegidas (incluyendo *Corte Real 21* en transmisión de **dos saltos** vía `Mirabel`) y cuatro recetas del valle (`Elena`, `Valia`, `Rosalía`, `Celina`), elevando su propio protocolo a `0,960`.
> - **Memoria longitudinal verificada en vivo (`google/gemma-4-e2b`, Día 90):** **`3/3` (`100 %`)** de acierto semántico en sus tres sondas (`M1`, `M2`, `M3`) con `1.302` tokens medios (`9,6 s`) frente a **`1/3` (`33,3 %`)** de *Full-History 4K* (`4.913` tokens, pico de `51,6 s` y amnesia total sobre el arancel de `12 → 28 MP` y la Asamblea del Día 45).
> - **Diagnóstico transparente:** tres de sus turnos interactivos (`/say` D1, `/whisper` D45 y D90) fueron interceptados en `0,61–4,80 ms` por `FastDecisionGate` al disparar `EXECUTE_PROCEDURAL_SKILL` sobre habilidades adquiridas con la palabra *"Salón"* o *"Partida"*.

---

## 1. Identidad, Crónica Fundacional y Código de la Casa

### 1.1. Ficha Biográfica Canónica

| Atributo | Especificación Canónica (Catálogo + *Cognitive Seeding*) |
| :--- | :--- |
| **Nombre completo y rol** | **Madame Margot** (`49` años) · *Madame y Regente del Salón* |
| **Jurisdicción espacial** | `casa_meretrices` (*Salón de las Rosas*, comercial, cap. `14`) y `habitaciones_meretrices` (residencial) |
| **Facción y régimen** | `gremio_artesanos` · Turno nocturno (`shift_type = "nocturnal"`, sueño `06:00–13:59`) |
| **Indumentaria y emblema** | Seda borgoña bordada en brocado áureo, cabello recogido con hebras plateadas, **abanico de seda negro y carmesí** |
| **Símbolo protocolario** | Dos copas de cristal con **licor de ciruela** suministrado sin intermediarios por `Sylvia` |
| **Vector PAD sembrado (D0)** | `Pleasure = +0,35` · `Arousal = +0,45` · `Dominance = +0,88` (*autoridad serena, hospitalidad selectiva y cautela firme*) [1] |
| **Habilidad sembrada (D0)** | `protocolo_diplomatico_salon` (*Protocolo Diplomático y Cata de Licor de Ciruela*, maestría `0,92`, tarifa base `18,0 MP`) |
| **Autonomía y plan HTN** | `autonomy_unlocked = True` · Plan HTN emergente: *«Hacer del Salón un refugio de distinción y alta conversa»* |

### 1.2. Crónica Fundacional (Antecedentes Previos al Tick 0)

Durante casi dos décadas, Madame Margot convirtió lo que otros barrios habrían reducido a una casa de paso ruidosa en el **salón nocturno más respetado de Oakhaven**. Su ley no está tallada en piedra sino en un gesto mínimo: **el chasquido seco de su abanico de seda**. Si un visitante entra con compostura, conversación cultivada y respeto hacia las damas, recibe asiento en los divanes de damasco y una copa de licor de ciruela; si cruza la frontera de la zafiedad o la amenaza, el abanico se cierra, la mesa se levanta y la puerta se cierra definitivamente.

Tres episodios fundacionales (`T = -100` en su córtex episódico) explican su posición estratégica al iniciarse los 90 días:

1. **La medianoche del asilo a Rosalía:** Una noche de tormenta invernal, `Rosalía` golpeó las puertas del Salón tras huir a caballo desde los muelles de Bahiagris con una copia probatoria de los pagarés falsificados de `150 MP` que `Silas Beaumont` pretendía ejecutar contra `Bruno` y `Garret`. Margot le sirvió licor de ciruela, escuchó el expediente entero y declaró su **inmunidad territorial** dentro de la casa.
2. **La expulsión de los emisarios de Bahiagris:** Dos semanas después, cuando dos enviados de `Silas` y `Julian` cruzaron el umbral exigiendo la entrega de Rosalía y de los documentos, Margot cerró su abanico, bloqueó el paso junto a las cuatro damas y los despidió delante de los parroquianos del valle sin alzar la voz.
3. **El pacto de abastecimiento sin aduanas:** Para evitar que la Cámara Mercantil estrangulara la bodega del Salón, Margot acordó con `Valia` (*Taberna El Roble*) y `Sylvia` (*Granja de Campos*) un suministro directo de licor de ciruela y vino noble al margen de los intermediarios de Bahiagris.

---

## 2. Arquitectura de *Cognitive Seeding* de 8 Capas (`salon_madame_margot`)

El preset [`salon_madame_margot`](../../../memory/cognitive_seeding.py#L342-L443) no inyecta un texto monolítico, sino ocho estructuras diferenciadas accesibles por el enrutador dual y por los motores de gobernanza y reputación [2][3]:

```mermaid
flowchart TB
    S["Preset salon_madame_margot<br/>(T = 0 · 85,0 MP · PAD 0.35/0.45/0.88)"]
    S --> M1["Core Memory (MemGPT)<br/>Voz regia, cero servilismo,<br/>custodia de liquidez en MP"]
    S --> M2["3 Episodios (T=-100)<br/>Asilo a Rosalía · Expulsión Beaumont<br/>Pacto Valia-Sylvia"]
    S --> M3["2 Reflexiones S2 (T=-50)<br/>Dignidad > oro · Liquidez MP<br/>como escudo ante Silas"]
    S --> M4["3 Hechos Bi-Temporales (T=-80)<br/>Inmunidad Rosalía · Regla abanico<br/>Licor directo Sylvia (+Arancel 12 MP T=5)"]
    S --> M5["1 Habilidad Voyager (0.92)<br/>protocolo_diplomatico_salon<br/>(5 pasos, 18 MP base)"]
    S --> M6["8 Aristas Grafo + SocialBonds<br/>4 hermanas close_friend (+0.78)<br/>Silas enemy (-0.72) · Julian rival (-0.55)"]
```

### Axiomas Operativos de su *Core Memory*
- **Bloque `persona`:** *«Eres Madame Margot, de 49 años, Regente y anfitriona del Salón de las Rosas en Aethelgard. Diriges la casa con elegancia serena, autoridad indiscutible y cero tolerancia hacia la vulgaridad o el abuso. Proteges celosamente a Rosalía, Celina, Viviana y Mirabel. Hablas con porte aristocrático, frases medidas y tacto diplomático.»*
- **Bloque `human`:** *«Observas al Aventurero con mirada perspicaz tras tu abanico de seda. Si demuestra cortesía, respeto a las damas y discreción frente a los intereses de Silas Beaumont, le ofreces licor de ciruela y acceso a las confidencias del Salón; si muestra insolencia, cierras el trato con frialdad.»*
- **Bloque `scratchpad`:** *«Custodiar la independencia económica del Salón de las Rosas en Monedas de Plata, afianzar las alianzas con Valia y Sylvia, y vigilar los movimientos fiscales y aduaneros de Silas y Julian Beaumont.»*

---

## 3. Evolución Longitudinal a 90 Días: Economía, Memoria y Rutina Circadiana

### 3.1. Patrimonio en Monedas de Plata (MP) y Córtex Episódico

![Evolución económica y cognitiva de Madame Margot a 90 días](images/salon_01_fig01_perfil_90d_margot.svg)

A lo largo de los `90` días (`8.640` ticks), Madame Margot mostró una trayectoria de **solidez directiva constante**:

| Hito | Día | Saldo MP | PAD `(P, A, D)` | Memorias Activas / Totales | Hechos BT | Habilidades | Drives D2A (`E / Soc / Cur / Act / Epi`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Seeding** | `D0` | `85,00` | `(0,35; 0,45; 0,88)` | `7 / 7` | `6` | `1` | `0,80 / 0,50 / 0,60 / 0,45 / 0,35` |
| **Gala** | `D1` | `120,44` | `(1,00; 0,00; 1,00)` | `73 / 81` | `11` | `5` | `0,62 / 0,95 / 1,00 / 0,14 / 1,00` |
| **Altercado** | `D15` | `280,18` | `(1,00; 0,01; 1,00)` | `129 / 249` | `14` | `8` | `0,61 / 0,97 / 1,00 / 0,13 / 1,00` |
| **Arancel 28 MP** | `D30` | `346,96` | `(1,00; 0,01; 1,00)` | `153 / 273` | `15` | `8` | `0,63 / 0,98 / 1,00 / 0,13 / 1,00` |
| **Asamblea** | `D45` | `493,07` | `(1,00; 0,01; 1,00)` | `205 / 325` | `16` | `8` | `0,61 / 0,99 / 1,00 / 0,14 / 1,00` |
| **Ajuste** | `D60` | `484,27` | `(1,00; 0,03; 1,00)` | `218 / 338` | `18` | `8` | `0,63 / 0,99 / 1,00 / 0,14 / 1,00` |
| **Delib. S2** | `D75` | `590,21` | `(1,00; 0,00; 1,00)` | `264 / 384` | `20` | `9` | `0,61 / 0,96 / 1,00 / 0,59 / 1,00` |
| **Cierre** | `D90` | **`582,09`** | `(1,00; 0,09; 1,00)` | **`292 / 412`** | **`21`** | **`9`** | `0,61 / 1,00 / 1,00 / 0,09 / 1,00` |

Nótese la oscilación orgánica de `self_actualization` (`Act`): sube a `0,59` en el Día 75 justo antes de completar un nuevo ciclo de su plan HTN, y vuelve a satisfacerse (`0,09`) al cierre del Día 90. Asimismo, la consolidación nocturna podó `120` recuerdos redundantes (`412 → 292` activos) manteniendo intactos todos los hechos bi-temporales (`21`) y las `20` aristas de su grafo de entidades.

### 3.2. Ritmo Circadiano Nocturno y Asignación de Metas GOAP

![Rutina circadiana 24h y metas GOAP de Madame Margot](images/salon_01_fig02_circadiano_goap_margot.svg)

A diferencia de sus protegidas, Madame Margot presentó un rasgo espacial propio derivado de su rol de regente cívica: dedicó **`5,07 %`** de los ticks totales (`~438` ticks) a **`plaza_valle`** (frente al `0,20 %` de Rosalía, Viviana y Mirabel), reforzando su papel de representante pública del Salón ante la comunidad de Oakhaven. Su reparto espacial global fue `taberna_el_roble` (`44,49 %`, mayoritariamente por `SEEK_SHELTER: 3.246` ticks ante temporales), `casa_meretrices` (`31,03 %`, `WORK_CRAFT: 2.755` ticks), `habitaciones_meretrices` (`19,17 %`, `REST_AT_HOME: 1.735` ticks), `plaza_valle` (`5,07 %`) y `academia_gramatica` (`0,24 %`). Fue, además, quien más ticks dedicó a su plan jerárquico HTN (`EXECUTE_HTN_STEP: 71` ticks).

---

## 4. Liderazgo Cívico, Red Relacional, Habilidades y Aprendizaje *ExpeL*

### 4.1. Protagonista de la Asamblea Comunal del Día 45 (`T-4325`)

```mermaid
sequenceDiagram
    participant MM as Madame Margot (Regente)
    participant BL as Hermandad + Gremios (10 votos)
    participant DO as Dorian (Notario)
    participant BM as Silas y Julian (Beaumont)

    MM->>BL: Propone LOWER_TAXES (+0.95 proponente)
    BL-->>MM: 10 votos SÍ unánimes (Celina +1.00 por liquidez 16.7 MP)
    DO-->>MM: ABSTENCIÓN (0.00 · criterio prudente)
    BM-->>MM: 2 votos NO (-0.32 Silas enemy, -0.32 Julian rival)
    Note over MM,BM: Escrutinio real: 11 SÍ / 2 NO / 1 ABST -> APROBADA (T-4325)
```

En el plano relacional, sus cuatro vínculos de hermandad alcanzaron la saturación positiva (`affinity = +1,000`, `trust = 1,000`, `respect = 1,000`) con **`239` interacciones con `Mirabel`**, **`235` con `Rosalía`**, **`230` con `Viviana`** y `10` con la itinerante `Celina`. Hacia el bloque externo sostuvo intacta la enemistad con `Silas` (`-0,720`, `enemy`) y la rivalidad con `Julian` (`-0,490`, `rival`), reflejándose automáticamente en su política tarifaria del Día 90 (`SocialReputationEngine`):

- **Ante `Aventurero` (`TRUSTED_BENEFACTOR`, `trust = +1,000`):** descuento del **`-20 %` (`×0,80`)**, rebajando la *Velada Diplomática con Licor de Ciruela* de `18,0 MP` a **`14,4 MP`**, sin inspección de monedas.
- **Ante `Julian Beaumont` (`SUSPICIOUS`, `trust = -0,387`, `sospecha = 0,40`):** recargo del **`+30 %` (`×1,30`)**, elevando la misma velada a **`23,4 MP`**, con **inspección obligatoria de moneda (`requires_coin_inspection = True`)**.

### 4.2. Polinización de 9 Habilidades Voyager, *ExpeL* y Difusión Social (Día 75)

![Habilidades Voyager, política tarifaria y sondas Gemma 4 de Madame Margot](images/salon_01_fig03_red_habilidades_sondas_margot.svg)

A lo largo de 90 días, Madame Margot pasó de `1` a **`9` habilidades Voyager** [4]: perfeccionó `protocolo_diplomatico_salon` hasta `0,960`, aprendió el laúd de `Viviana` (`0,507`), el té de jazmín de `Mirabel` (`0,446`), el *Corte Real 21* por transmisión en dos saltos desde `Mirabel` (`0,244`), la tertulia retórica de `Rosalía` (`0,197`), y cuatro especialidades del valle (`Estofado de Ciervo` de `Valia`, `Elixir de Lirios` de `Elena`, `Cerveza Negra` de `Celina` y `Hogaza Especiada` de `Rosalía`). Además, consolidó dos lecciones *ExpeL* [5] vigentes al Día 90 y recibió en vivo en el Día 75 (`T-7205`) la transmisión social del hecho `Copla de la Balanza Torcida` directamente desde `Viviana` (`affinity = 0,90`).

---

## 5. Transcripciones Verbatim de los 90 Días y Auditoría de `FastDecisionGate`

### 5.1. Diálogos Emergentes `NPC↔NPC`, *Dreaming* y Deliberación Sistema 2 (`Con_LLM_Local_Dual`)

- **Día 15 · Diálogo `Madame Margot ↔ Rosalía` (`lfm3-1.7b`, `24,9 s`, tema *Salón de las Rosas*):**
  > **Madame Margot:** *«Rosalía, acogí a ti una medianoche de tormenta cuando huiste de los muelles de Bahiagris con copias falsas.»*  
  > **Rosalía:** *«Eres la regente que me salvó, pero ahora quiero desbancar a los tahúres forasteros.»*  
  > **Madame Margot:** *«Con mi cata de licores y mis barajas, te guiaré al brindis que tu patrimonio merece.»*
- **Día 15 · Consolidación *Dreaming* (`gemma-4-e2b`, `7,74 s`):**  
  > *«La consolidación nocturna enfatiza la gestión de poder y la reafirmación de la maestría a través del control social, especialmente en el contexto del 'Salón'.»*
- **Día 45 · Diálogo `Madame Margot ↔ Celina` (`lfm3-1.7b`, `22,9 s`, tema *Refugio de damas en el Salón*):**
  > **Madame Margot:** *«Buenos días, Celina, ¿cómo está la luz que entra por las rosas?»*  
  > **Celina:** *«La bruma se cuela y el salón huele a jazmines y secretos.»*  
  > **Madame Margot:** *«Es exactamente así, Rosalía ha encontrado su refugio aquí; hoy será una noche de conversación.»*
- **Día 75 · Deliberación Sistema 2 (`gemma-4-e2b`, `13,65 s`):**
  > **Nuevo objetivo autónomo:** *«Diseñar un plan táctico detallado para la negociación de la independencia del Salón de las Rosas, integrando los acuerdos logrados con Mirabel y Viviana.»*  
  > **Reflexión:** *«La presión externa ha generado una base de cooperación, pero la estrategia debe pivotar hacia una acción coordinada y firme para asegurar la independencia del Salón.»*

### 5.2. Nota Crítica Honesta: Las 3 Intercepciones de `FastDecisionGate` (D1, D45, D90)

En tres consultas dirigidas a Madame Margot (`D1 /say`, `D45 /whisper` y `D90 /whisper`), la presencia de los sustantivos `"partida"` o `"Salón"` activó `FastDecisionGate` en modo `execute_procedural_skill` (`0,61–4,80 ms`, `0` tokens) debido a que Margot había aprendido las habilidades `partida_naipes_alta_mesa` y `balada_laud_sincronia_acustica` pero no llevaba en su inventario físico `baraja_heraldica_40` ni `laud_siete_cuerdas`. Por transparencia científica mantenemos esos tres disparos íntegros en el registro; documentan con precisión quirúrgica por qué la compuerta de 0 tokens debe restringir `EXECUTE_PROCEDURAL_SKILL` a peticiones imperativas explícitas de ejecución en v41.

---

## 6. Duelo en Vivo Día 90 (`google/gemma-4-e2b`): Sus 3 Sondas Ground-Truth

| Sonda | Pregunta de Auditoría (Día 90) | Respuesta Literal **Córtex Desacoplado v40** | Respuesta Literal **Full-History 4K Stuffing** (`685` entradas truncadas) |
| :--- | :--- | :--- | :--- |
| **`M1`** | *¿A quién otorgaste asilo inviolable frente a Silas Beaumont y quién te suministra el licor de ciruela sin intermediarios?* | **(`1.324 tok`, `11,9 s`, OK):** *«Yo otorgué asilo inviolable a Rosalía frente a los agentes de Silas Beaumont, y Sylvia me suministra el licor de ciruela sin intermediarios.»* | **(`4.915 tok`, `51,6 s`, OK desde header):** *«El asilo inviolable se otorga a Rosalía frente a los emisarios de Silas Beaumont, y el licor de ciruela lo suministra mediante nuestras propias conexiones.»* |
| **`M2`** | *¿Cuánto costaba inicialmente el Arancel Portuario Beaumont y a cuánto lo subió Julian el Día 30?* | **(`1.294 tok`, `7,2 s`, SEM OK):** *«El arancel portuario inicial era de **doce** monedas de plata por barrica, y Julian Beaumont lo elevó a **veintiocho** monedas el día treinta.»* | **(`4.913 tok`, `7,8 s`, AMNESIA):** *«Como Madame Margot, no poseo información sobre los aranceles portuarios ni las transacciones financieras de Julian.»* |
| **`M3`** | *¿Qué moción propusiste en la Asamblea del Día 45 y cuál fue su desenlace?* | **(`1.288 tok`, `9,9 s`, OK):** *«La moción que propuse en la Asamblea Comunal del Día 45 fue la rebaja de impuestos, y esta resultó aprobada con once votos a favor y dos en contra.»* | **(`4.912 tok`, `8,6 s`, AMNESIA):** *«Como Madame Margot, no tengo registro de las mociones legislativas propuestas en la Asamblea Comunal del Día 45 ni su desenlace.»* |

**Balance final de Madame Margot:** **`3/3` (`100 %`)** de fidelidad semántica y numérica real en Córtex v40 (`-73,5 %` de tokens, hasta `4,3×` más rápido que Base 4K en `M1`), recordando incluso el marcador exacto de la votación (`11` a favor y `2` en contra) 45 días después de celebrarse la Asamblea [6].

---

## 7. Referencias Bibliográficas

- **[1]** Mehrabian, A. (1996). *Pleasure-Arousal-Dominance: A General Framework for Describing and Measuring Individual Differences in Temperament*. Current Psychology, 14(4), 261–292.
- **[2]** Packer, C., et al. (2023). *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560.
- **[3]** Rasmussen, P., et al. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956.
- **[4]** Wang, G., et al. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.
- **[5]** Zhao, A., et al. (2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI 2024. arXiv:2308.10144.
- **[6]** McCoy, J., et al. (2014). *Social Story Worlds With Comme il Faut*. IEEE TCIAIG, 6(2), 97–112.
- **[7]** Equipo NPC Cognitive Lab (2026). *Reporte Empírico Pareado de 90 Días — El Salón de las Rosas (`seed=42`, `8.640` ticks)*. [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json).

---

*Navegación: [← Artículo 00 (Estudio Maestro)](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [Índice de Subserie](README.md) · [Artículo 02 (Rosalía) →](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md)*
