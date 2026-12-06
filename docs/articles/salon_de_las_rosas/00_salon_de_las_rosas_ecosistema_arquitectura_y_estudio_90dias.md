# Artículo 00 · El Salón de las Rosas (`casa_meretrices`): Ecosistema Nocturno, *Cognitive Seeding* de 8 Capas y Estudio Experimental Pareado a 90 Días

> ⬅️ [Índice de la Subserie](README.md) · 📚 [Serie Principal](../README.md) · 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](../en/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [🇫🇷 Français](../fr/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [🇩🇪 Deutsch](../de/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)

**Autoría:** Equipo de Investigación *NPC Cognitive Lab (Aethelgard v40)*  
**Subserie:** Casos de Estudio Avanzados · El Salón de las Rosas (`00/05` · Estudio Maestro de Sala)  
**Datos empíricos:** [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json) [10] · **Semilla:** `seed=42` · **Horizonte:** `90` días (`8.640` ticks × 2 ramas) · **Población:** `205` NPCs  
**Modelos locales evaluados en vivo:** `google/gemma-4-e2b` (`Q4_K_M`, primario) + `lfm3-1.7b` (`Q8_0`, rápido) sobre LM Studio (`http://localhost:1234/v1`)

![Portada editorial: El Salón de las Rosas — Arquitectura nocturna y constelación cognitiva multiagente](images/salon_00_portada_salon_de_las_rosas.png)

> **Resumen ejecutivo.** En la serie troncal ([Artículos 01–06](../README.md)) demostramos que un córtex cognitivo desacoplado de 6 modalidades permite sostener mundos persistentes de 205 agentes con recuperación estable durante estaciones completas. En este estudio maestro descendemos desde la escala macroscópica de civilización hasta un **laboratorio micro-sociológico concreto**: una única estancia nocturna de Oakhaven —**El Salón de las Rosas (`casa_meretrices`)**— y sus **cinco residentes permanentes** (`Madame Margot`, `Rosalía`, `Celina`, `Viviana` y `Mirabel`). Mediante la inyección formal de perfiles de ***Cognitive Seeding* de 8 capas** ([`memory/cognitive_seeding.py`](../../../memory/cognitive_seeding.py#L342-L862)) y una simulación pareada controlada de **90 días (`8.640` ticks)** frente a 9 contrapartes hidratadas (`Silas`, `Julian`, `Dorian`, `Bruno`, `Garret`, `Valia`, `Sylvia`, `Lyra` y `Elena`), documentamos cinco fenómenos empíricos notables y cuatro anomalías arquitectónicas reales sin maquillaje:
>
> 1. **Precisión semántica en vivo de `15/15` (`100,0 %`) vs. `4/15` (`26,7 %`)** al Día 90 en `google/gemma-4-e2b` frente a *Full-History 4K Stuffing* (`1.331,5` vs. `4.934,7` tokens de prompt, **`-73,0 %`**; `11,63 s` vs. `23,21 s` de latencia media, **`2,0×` más rápido**; `0` alucinaciones frente a `3` alucinaciones, `2` falsos positivos por eco y `3` bucles de contaminación de contexto en Base 4K).
> 2. **Divergencia comportamental emergente no guionizada de `Celina`:** mientras sus cuatro hermanas mantuvieron el núcleo nocturno acumulando **`577,93–588,36 MP`**, la interacción entre los atractores narrativos (`INVESTIGATE_ATTRACTOR: 5.424` ticks) y los anhelos de Celina la transformó espontáneamente en una **emisaria itinerante** (`85,22 %` en `taberna_el_roble`, `7,88 %` en `embarcadero_puerto`, `2,36 %` en `almacenes_aduaneros`), reduciendo su saldo a **`25,21 MP`** pero triplicando su captura de hechos bi-temporales (**`61`** frente a `20–26`) y forjando alianzas inesperadas (`Lyra +0,900 close_friend`, `Julian +0,360 friend`).
> 3. **Polarización legislativa auditable en la Asamblea Comunal del Día 45 (`T-4325`):** la moción de rebaja fiscal propuesta por `Madame Margot` fue **aprobada `11 SÍ / 2 NO / 1 ABSTENCIÓN`**, alineando unánimemente a las 5 damas y los artesanos frente al voto negativo de `Silas` (`-0,32`, `enemy`) y `Julian` (`-0,32`, `rival`) y la abstención cautelosa de `Dorian` (`0,00`).
> 4. **Polinización cultural emergente de habilidades Voyager (`1 → 6..9` artes por residente):** desde una única habilidad sembrada por personaje, la difusión social y las mentorías formales generaron `38` instancias de habilidades activas en el Salón, incluyendo transmisión cultural en **dos saltos** (`Rosalía → Mirabel → Madame Margot` en *Corte Real 21*).
> 5. **Auditoría honesta de 4 cuellos de botella reales del simulador v40:** sobre-disparo de `FastDecisionGate` en `4/16` turnos conversacionales, saturación asintótica de `PAD` hacia `(1,00; 0,09; 1,00)`, ausencia de tráfico externo espontáneo en `casa_meretrices` (`0` visitantes no guionizados por enrutamiento de `HOBBY_SPOT_KEYWORDS` y `SEEK_SHELTER` a `taberna_el_roble`), y deriva de rol en `/say` del Día 60 tras aprender el laúd por difusión social.

---

## Tabla de Contenidos

1. [Motivación Científica: De la Población Anónima a la Identidad Profunda Sembrada](#1-motivación-científica-de-la-población-anónima-a-la-identidad-profunda-sembrada)
2. [Topología Arquitectónica del Salón de las Rosas (`casa_meretrices`)](#2-topología-arquitectónica-del-salón-de-las-rosas-casa_meretrices)
3. [Protocolo de *Cognitive Seeding* de 8 Capas para las 5 Residentes](#3-protocolo-de-cognitive-seeding-de-8-capas-para-las-5-residentes)
4. [Diseño Experimental Pareado a 90 Días (`8.640` Ticks)](#4-diseño-experimental-pareado-a-90-días-8640-ticks)
5. [Dinámica Circadiana Nocturna y Divergencia Espacial Emergente](#5-dinámica-circadiana-nocturna-y-divergencia-espacial-emergente)
6. [Autonomía GOAP + D2A + HTN: El Cuarteto Anclado frente a Celina la Emisaria](#6-autonomía-goap--d2a--htn-el-cuarteto-anclado-frente-a-celina-la-emisaria)
7. [Economía en Monedas de Plata (MP), Memoria Episódica y Hechos Bi-Temporales](#7-economía-en-monedas-de-plata-mp-memoria-episódica-y-hechos-bi-temporales)
8. [Gobernanza en el Día 45, Vínculos Sociales y Difusión Cultural Voyager](#8-gobernanza-en-el-día-45-vínculos-sociales-y-difusión-cultural-voyager)
9. [Motor Heurístico vs. Enrutador Dual LLM Local: Métricas Pragmáticas y Transcripciones](#9-motor-heurístico-vs-enrutador-dual-llm-local-métricas-pragmáticas-y-transcripciones)
10. [Auditoría Longitudinal Día 90 (15 Sondas en `google/gemma-4-e2b`): Córtex v40 vs. Base 4K](#10-auditoría-longitudinal-día-90-15-sondas-en-googlegemma-4-e2b-córtex-v40-vs-base-4k)
11. [Diagnóstico Honesto de 4 Anomalías Arquitectónicas Reales (Hoja de Ruta v41)](#11-diagnóstico-honesto-de-4-anomalías-arquitectónicas-reales-hoja-de-ruta-v41)
12. [Guía de Lectura de los 5 Dossieres Individuales y Reproducibilidad](#12-guía-de-lectura-de-los-5-dossieres-individuales-y-reproducibilidad)
13. [Referencias Bibliográficas](#13-referencias-bibliográficas)

---

## 1. Motivación Científica: De la Población Anónima a la Identidad Profunda Sembrada

Uno de los límites clásicos de las simulaciones multiagente con grandes modelos de lenguaje —como *Smallville* [1] o *Project Sid* [2]— consiste en la llamada **homogeneización por arranque frío (*cold-start flattening*)**: cuando los agentes inician una simulación únicamente con dos frases biográficas en el *system prompt*, sus trayectorias longitudinales tienden a converger hacia arquetipos genéricos de asistente cortés, incapaces de sostener tensiones políticas previas, códigos privados compartidos, reglas de oficio rigurosas ni agravios asimétricos frente a facciones rivales [3].

Para someter esta hipótesis a prueba rigurosa en **Aethelgard v40**, formulamos una pregunta experimental concreta:

> **Pregunta de investigación ($H_1$):** *¿Qué sucede cuando dotamos desde el Tick 0 a las cinco residentes de una misma sala nocturna de un pasado denso, coherente e interconectado mediante **Cognitive Seeding de 8 capas** (identidad núcleo, hechos bi-temporales, memorias episódicas fundacionales, reflexiones de Sistema 2, habilidades procedimentales Voyager, grafo de entidades, vector afectivo PAD calibrado y vínculos `SocialBondsEngine`), y dejamos que la simulación de 205 agentes evolucione autónomamente durante una estación completa de 90 días (`8.640` ticks)?*

El punto de partida narrativo y arquitectónico se inspira en la crónica original de **Rosalía** (ex-tahúr de Bahiagris perseguida por el banquero `Silas Beaumont` tras negarse a estafar con pagarés manipulados de `150 MP` a los artesanos `Bruno` y `Garret`), extendida con rigor canónico a toda la hermandad de **`casa_meretrices`** (*El Salón de las Rosas*): `Madame Margot`, `Rosalía`, `Celina`, `Viviana` y `Mirabel`. Todo el ecosistema emplea estrictamente la moneda oficial de Aethelgard —**Monedas de Plata (`MP`)**— y se integra de forma permanente en [`memory/cognitive_seeding.py`](../../../memory/cognitive_seeding.py#L342-L862) para que cualquier investigador o usuario del Observatorio Web pueda invocarlo o replicarlo con un solo comando.

---

## 2. Topología Arquitectónica del Salón de las Rosas (`casa_meretrices`)

En el catálogo territorial de Aethelgard (`data/world_catalog_locations.json`, región `valle`), el Salón de las Rosas constituye un **micro-ecosistema bifásico de régimen nocturno** (`shift_type = "nocturnal"`), integrado por dos nodos acoplados en el grafo espacial y conectado diplomáticamente con cuatro focos de poder económico y cultural de Oakhaven y la costa de Bahiagris:

1. **Estancia pública nocturna (`casa_meretrices`):** *Casa de las Meretrices (Salón de las Rosas)*, espacio de tipo `commercial`, capacidad para `14` ocupantes simultáneos, regentado por `Madame Margot`. Aloja los divanes de damasco, el tapete verde de fieltro para el *Corte Real (21)*, el rincón de tertulia retórica, la tarima acústica del laúd de siete cuerdas y la mesa ceremonial de té de jazmín.
2. **Estancia privada de descanso diurno (`habitaciones_meretrices`):** *Aposentos Privados de las Damas*, espacio de tipo `residential`, donde las cinco residentes ejecutan su ventana circadiana de sueño invertido (`06:00–13:59`, regulado en [`core/autonomous_simulation.py`](../../../core/autonomous_simulation.py#L832-L843)) y la consolidación sináptica *Dreaming*.

```mermaid
flowchart LR
    subgraph SALON["El Salón de las Rosas · Régimen Nocturno (17:00–05:59)"]
        direction TB
        MM["Madame Margot (49)<br/>Regente · Diplomacia<br/>PAD0=(0.35, 0.45, 0.88)"]
        RO["Rosalía (29)<br/>Naipes · Corte Real 21<br/>PAD0=(0.25, 0.55, 0.70)"]
        CE["Celina (26)<br/>Tertulia · Retórica<br/>PAD0=(0.55, 0.50, 0.65)"]
        VI["Viviana (24)<br/>Laúd · Escudo Acústico<br/>PAD0=(0.60, 0.58, 0.55)"]
        MI["Mirabel (22)<br/>Té de Jazmín · Confidencias<br/>PAD0=(0.52, 0.45, 0.53)"]
        MM --- RO
        MM --- CE
        MM --- VI
        MM --- MI
        RO --- CE
        RO --- VI
        RO --- MI
    end

    subgraph VALLE["Aliados Gremiales y Eruditos (Oakhaven)"]
        BR["Bruno (56 · Panadero)<br/>Salvado de pagaré 150 MP"]
        GA["Garret (41 · Cantero)<br/>Peña Gris · Salvado 150 MP"]
        VA["Valia (47 · Posadera)<br/>Taberna El Roble"]
        SY["Sylvia (38 · Vinícola)<br/>Licor de ciruela directo"]
        LY["Lyra (Trovadora)<br/>Duetos con Viviana y Celina"]
        EL["Elena (Boticaria)<br/>Fórmula jazmín y melisa"]
    end

    subgraph BEAUMONT["Bloque Mercantil Rival (Bahiagris / Cámara Mercantil)"]
        SI["Silas Beaumont (52)<br/>Banquero · Pagarés 150 MP<br/>enemy (-0.72 / -0.85)"]
        JU["Julian Beaumont (45)<br/>Tasador Aduanas · Arancel 28 MP<br/>rival (-0.55 / -0.65)"]
        DO["Dorian Beaumont (33)<br/>Escribano · Actas sesgadas<br/>rival (-0.45)"]
    end

    SALON ==>|"Pacto gremial y suministro"| VALLE
    BEAUMONT -.->|"Presión arancelaria y persecución"| SALON
    RO -.->|"Pruebas de Peña Gris"| BEAUMONT
    CE -.->|"Sondeo itinerante (El Roble / Puerto)"| VALLE
    CE -.->|"Vigilancia portuaria"| BEAUMONT
```

### Tabla 1 · Ficha Basal vs. Estado Sembrado (Día 0) de las 5 Residentes

| Residente | Edad | Rol canónico | Preset oficial (`cognitive_seeding.py`) | PAD catálogo | PAD sembrado D0 (`P, A, D`) | Saldo inicial (MP) | Habilidad Voyager sembrada (`maestría D0`) | Enlace al dossier |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Madame Margot** | 49 | Madame y Regente del Salón | [`salon_madame_margot`](../../../memory/cognitive_seeding.py#L342-L443) | `(0,40; 0,35; 0,70)` | `(0,35; 0,45; 0,88)` | `85,0 MP` | `protocolo_diplomatico_salon` (`0,92`) | [Artículo 01](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) |
| **Rosalía** | 29 | Dama de Naipes y Brindis | [`salon_rosalia_naipes`](../../../memory/cognitive_seeding.py#L445-L553) | `(0,45; 0,55; 0,55)` | `(0,25; 0,55; 0,70)` | `60,0 MP` | `partida_naipes_alta_mesa` (`0,88`) | [Artículo 02](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) |
| **Celina** | 26 | Dama de Tertulia y Galantería | [`salon_celina_galanteria`](../../../memory/cognitive_seeding.py#L555-L653) | `(0,50; 0,45; 0,50)` | `(0,55; 0,50; 0,65)` | `42,0 MP` | `tertulia_retorica_galante` (`0,86`) | [Artículo 03](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) |
| **Viviana** | 24 | Cantora y Dama del Laúd | [`salon_viviana_laud`](../../../memory/cognitive_seeding.py#L655-L753) | `(0,55; 0,50; 0,45)` | `(0,60; 0,58; 0,55)` | `38,0 MP` | `balada_laud_sincronia_acustica` (`0,87`) | [Artículo 04](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) |
| **Mirabel** | 22 | Dama de Danza y Confidencias | [`salon_mirabel_confidencias`](../../../memory/cognitive_seeding.py#L755-L853) | `(0,50; 0,40; 0,45)` | `(0,52; 0,45; 0,53)` | `32,0 MP` | `ritual_te_jazmin_confidencias` (`0,84`) | [Artículo 05](05_mirabel_danza_confidencias_y_cronica_90dias.md) |

---

## 3. Protocolo de *Cognitive Seeding* de 8 Capas para las 5 Residentes

A diferencia del *prompt engineering* estático —donde toda la biografía reside en una cadena volátil susceptible de ser olvidada o sobrescrita—, [`CognitiveSeedingEngine.apply_salon_de_las_rosas_seeding()`](../../../memory/cognitive_seeding.py#L1151-L1212) hidrata los cinco `DualSystemNPC` completos y puebla de manera estructurada **ocho subsistemas persistentes** (verificados en SQLite WAL mediante [`tests/test_salon_de_las_rosas_seeding.py`](../../../tests/test_salon_de_las_rosas_seeding.py)):

```mermaid
flowchart TB
    P["SeedingPreset canónico<br/>(memory/cognitive_seeding.py)"] --> C1["Capa 1 · Core Memory (MemGPT)<br/>persona / human / scratchpad"]
    P --> C2["Capa 2 · Episodios Fundacionales<br/>3 vivencias ancladas en T=-100"]
    P --> C3["Capa 3 · Reflexiones Sistema 2<br/>2 axiomas vitales en T=-50"]
    P --> C4["Capa 4 · Hechos Bi-Temporales<br/>3–4 hechos estructurados en T=-80"]
    P --> C5["Capa 5 · SkillLibrary (Voyager)<br/>1 habilidad ejecutable (0.84–0.92)"]
    P --> C6["Capa 6 · Grafo de Entidades<br/>5–9 aristas ALLIED/HOSTILE/SUSPECTS"]
    P --> C7["Capa 7 · Calibración Afectiva PAD<br/>Δ(P,A,D) + autonomy_unlocked=True"]
    P --> C8["Capa 8 · SocialBondsEngine<br/>10 vínculos close_friend (+0.78)<br/>+ 5 rivalidades/enemistades Beaumont"]
    C1 & C2 & C3 & C4 & C5 & C6 & C7 & C8 --> WAL["Persistencia SQLite WAL<br/>+ Briefing RRF < 400 tokens"]
```

En concreto, la capa 8 siembra de salida un bloque de hermandad cohesivo (**10 pares `close_friend`** intra-salón con `affinity = +0,780`, `trust = 1,000`, `respect = 1,000`) junto con las cinco tensiones documentadas contra la Cámara Mercantil de Bahiagris:

- `Madame Margot ↔ Silas`: `enemy` (`affinity = -0,720`), `Madame Margot ↔ Julian`: `rival` (`-0,550`).
- `Rosalía ↔ Silas`: `enemy` (`affinity = -0,850`), `Rosalía ↔ Julian`: `rival` (`-0,650`).
- `Celina ↔ Dorian`: `rival` (`affinity = -0,450`).
- **Calibración afectiva y aprendizaje:** el vector afectivo inicial responde al espacio *Pleasure–Arousal–Dominance* [8] con `autonomy_unlocked = True`, complementado a lo largo de la estación por el motor de lecciones experienciales *ExpeL* [9].

Adicionalmente, en el Tick 5 de ambas ramas experimentales se aserta un hecho bi-temporal comercial común a las cinco residentes (`Arancel Portuario Beaumont · tarifa_vigente = "12 MP por barrica"`) que será mutado en el Día 30 (`T-2885`) a `"28 MP por barrica"`, permitiendo auditar la **recuperación bi-temporal `as_of` sin contradicción** tras 90 días [4].

---

## 4. Diseño Experimental Pareado a 90 Días (`8.640` Ticks)

El experimento se ejecuta mediante [`experiments/salon_de_las_rosas_90d_eval.py`](../../../experiments/salon_de_las_rosas_90d_eval.py#L497) siguiendo un **diseño de mundos gemelos pareados** con control estricto de aleatoriedad (`random.seed(42)`), idéntica población (`205` NPCs), foco `CogLOD Tier 1` fijado en `casa_meretrices` y `14` agentes completos hidratados desde el Día 0 (las 5 residentes + 9 contrapartes del valle y la costa):

- **Rama A (`Sin_LLM_Local` — Control Heurístico):** motor cognitivo determinista (plantillas pragmáticas, *Dreaming* temático y síntesis inductiva en CPU, sin llamadas HTTP a LM Studio). Duración real medida: **`140,95 s`** (`86,49 s` de avance de simulación de fondo; `10,01 ms/tick`).
- **Rama B (`Con_LLM_Local_Dual` — Enrutador Dual LM Studio):** idéntico motor de fondo (`41,93 s`; `4,85 ms/tick` en esta corrida) con activación explícita del enrutador dual (`google/gemma-4-e2b` primario + `lfm3-1.7b` rápido) en los **7 hitos quincenales** (`D1, D15, D30, D45, D60, D75, D90`) y en la **auditoría en vivo final de 15 sondas** (`30` inferencias directas en Gemma 4). Duración total medida: **`1.095,83 s`** (`18 min 16 s`).

### Tabla 2 · Cronograma de Hitos Quincenales Ejecutados en Ambas Ramas

| Día | Tick | Clima Valle | Escena / Evento Canónico en `casa_meretrices` | Módulos Cognitivos Ejercitados |
| :---: | :---: | :--- | :--- | :--- |
| **D1** | `T-101` | Viento Huracanado | Recepción de gala (`/say` `Aventurero`) + duelo de *Corte Real 21* con `Rosalía` (`18` puntos, *Mano del Forastero*) | `FastDecisionGate`, `/whisper` Primario, `ExpeL` (Margot), `Dreaming` (Rosalía) |
| **D15** | `T-1445` | Niebla Densa | Intimidación coercitiva de `Julian` a `Rosalía` (reputación `insult_disrespect`) + reconciliación con té de jazmín (`Mirabel`) | Límite ético + ToM, `FastDecisionGate`, `NPC↔NPC` (Margot–Rosalía), `ExpeL` (Mirabel), `Dreaming` (Margot) |
| **D30** | `T-2885` | Lluvia Fina | **Mutación bi-temporal:** subida arancelaria `12 → 28 MP/barrica` + tertulia `/say` y `/whisper` con `Celina` | `BiTemporalStore`, `/say` + `/whisper`, `NPC↔NPC` (Rosalía–Celina), **`System 2` (Rosalía)**, `ExpeL` + `Dreaming` (Celina) |
| **D45** | `T-4325` | Parc. Nublado | **Asamblea Comunal** convocada por `Madame Margot` (`LOWER_TAXES`) + votación nominal de los `14` agentes hidratados | `GovernanceEngine` + sesgo `SocialBondsEngine`, `/whisper` (Margot, Viviana), `NPC↔NPC` (Margot–Celina), `ExpeL` (Rosalía), `Dreaming` (Viviana) |
| **D60** | `T-5765` | Soleado | Defensa del honor del Salón por `Aventurero` + petición de escudo acústico en modo menor (`/say` a `Viviana`) + confidencia de los `150 MP` (`Rosalía`) | `SocialReputationEngine`, `ConversationalArbiter`, `/whisper` (Rosalía), `NPC↔NPC` (Viviana–Mirabel), `ExpeL` (Viviana), `Dreaming` (Mirabel) |
| **D75** | `T-7205` | Viento Huracanado | Confidencia de despedida con `Mirabel` + **difusión social explícita** en `casa_meretrices` (`Viviana → Margot`) | `SocialKnowledgeDiffusionEngine`, `/whisper` (Mirabel), `NPC↔NPC` (Viviana–Rosalía), **`System 2` (Margot)**, `ExpeL` (Margot), `Dreaming` (Rosalía) |
| **D90** | `T-8645` | Lluvia Fina | Balance trimestral `/whisper` con **cada una de las 5 damas** + **Auditoría de 15 sondas** (determinista 4K/8K + 30 inferencias vivas Gemma 4) | `VanguardCognitiveCortex` 5-canales RRF vs. `FullHistoryStuffingBaseline` 4K/8K |

---

## 5. Dinámica Circadiana Nocturna y Divergencia Espacial Emergente

Una primera prueba de validez ecológica consiste en comprobar si el motor circadiano ([`core/autonomous_simulation.py`](../../../core/autonomous_simulation.py#L832-L843)) logra sostener un **régimen nocturno invertido auténtico** durante 90 días completos sin desincronizarse, y cómo interactúa dicho ritmo con los factores climáticos y los atractivos narrativos del valle.

![Ritmo circadiano nocturno y distribución espacial de las 5 residentes](images/salon_00_fig01_circadiano_ocupacion_24h.svg)

Los datos de ocupación horaria media en `casa_meretrices` a lo largo de `8.640` ticks revelan una firma circadiana cristalina:

- **Ventana de silencio diurno absoluto (`08:00–13:59`):** ocupación media de **`0,00` residentes** (`0,26` a las `06:00` y `0,01` a las `07:00` durante la transición hacia `habitaciones_meretrices`). Ninguna residente permanece erróneamente de guardia en horario matinal.
- **Transición vespertina (`14:00–16:59`):** actividad parcial (`0,83` a las `14:00`, `0,35` a las `15:00`, `1,16` a las `16:00`) mientras las damas alternan aficiones, visitas breves a `plaza_valle` o `academia_gramatica` y preparativos del salón.
- **Meseta nocturna de servicio (`17:00–05:59`):** ocupación sostenida entre **`2,02` y `2,69` residentes**, alcanzando su pico máximo a las **`18:00` (`2,69`)**, **`20:00` (`2,67`)** y **`19:00` (`2,66`)**.

¿Por qué la meseta nocturna se sitúa en torno a `2,69` sobre `5` residentes y no cerca de `4,5`? La figura de la derecha responde con total transparencia empírica a través de dos mecanismos reales del simulador:

1. **Refugio climático severo (`SEEK_SHELTER`):** durante los temporales de viento huracanado, nieve y tormentas de la estación, `Madame Margot`, `Rosalía`, `Viviana` y `Mirabel` invirtieron entre **`44,26 %` y `44,56 %`** de los ticks totales en `taberna_el_roble` (el refugio canónico del bioma `valle`), repartiendo el resto entre `casa_meretrices` (`31,03 %–36,04 %`) y `habitaciones_meretrices` (`19,12 %–19,34 %`).
2. **La gran divergencia emergente de `Celina`:** mientras sus cuatro hermanas mantuvieron perfiles casi gemelos, `Celina` pasó únicamente el **`1,81 %`** de los ticks en `casa_meretrices` y el **`1,25 %`** en `habitaciones_meretrices`, desplazando su centro de gravedad vital hacia **`taberna_el_roble` (`85,22 %`)**, **`embarcadero_puerto` (`7,88 %`)** y **`almacenes_aduaneros` (`2,36 %`)** —precisamente los nodos logísticos del clan Beaumont.

---

## 6. Autonomía GOAP + D2A + HTN: El Cuarteto Anclado frente a Celina la Emisaria

El planificador de utilidad `UtilityGOAPPlanner` ([`core/autonomy_engine.py`](../../../core/autonomy_engine.py#L53)) evalúa en cada tick nueve metas competitivas alimentadas por las pulsiones homeostáticas *Desire-Driven Autonomy* (D2A [5]) y la psique individual. La Figura 2 desglosa los `8.640` ticks completos por residente.

![Asignación autónoma de metas GOAP+D2A durante 90 días](images/salon_00_fig02_goap_y_divergencia_celina.svg)

### Tabla 3 · Desglose Exacto de Metas GOAP (`8.640` Ticks) y Planes HTN Autónomos Emergentes

| Residente | `SEEK_SHELTER` | `WORK_CRAFT` | `REST_AT_HOME` | `INVESTIGATE_ATTRACTOR` | `PURSUE_ASPIRATION` | `PURSUE_HOBBY` | `SOCIALIZE_LEISURE` | `EXECUTE_HTN_STEP` | `STUDY` | Plan HTN emergente observado |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Madame Margot** | `3.246` (`37,6%`) | `2.755` (`31,9%`) | `1.735` (`20,1%`) | `0` | `363` (`4,2%`) | `246` (`2,8%`) | `224` (`2,6%`) | `71` (`0,8%`) | `0` | *Hacer del Salón un refugio de distinción y alta conversa* |
| **Rosalía** | `3.264` (`37,8%`) | `2.740` (`31,7%`) | `1.716` (`19,9%`) | `0` | `384` (`4,4%`) | `244` (`2,8%`) | `223` (`2,6%`) | `69` (`0,8%`) | `0` | *Desbancar a los tahúres forasteros y asegurar el patrimonio* |
| **Celina** | `2.011` (`23,3%`) | **`164` (`1,9%`)** | **`136` (`1,6%`)** | **`5.424` (`62,8%`)** | **`718` (`8,3%`)** | `69` (`0,8%`) | `48` (`0,6%`) | `69` (`0,8%`) | **`1`** | *Inspirar poemas y baladas memorables manteniendo su libertad* |
| **Viviana** | `3.267` (`37,8%`) | `2.739` (`31,7%`) | `1.716` (`19,9%`) | `0` | `394` (`4,6%`) | `252` (`2,9%`) | `203` (`2,3%`) | `69` (`0,8%`) | `0` | *Tocar en el gran salón de fiestas del reino acompañada...* |
| **Mirabel** | `3.264` (`37,8%`) | `2.744` (`31,8%`) | `1.716` (`19,9%`) | `0` | `369` (`4,3%`) | `256` (`3,0%`) | `222` (`2,6%`) | `69` (`0,8%`) | `0` | *Aprender los secretos de todas las cortes y abrir algún...* |

**¿Qué provocó la bifurcación radical de Celina?** Ningún *if/else* programado para ella. Su psique sembrada y su anhelo existencial contenían la palabra clave `"libertad"`, que en [`UtilityGOAPPlanner.resolve_aspiration_location()`](../../../core/autonomy_engine.py#L95-L99) activa la ruta hacia **`embarcadero_puerto`** y **`plaza_mercaderes`** (`PURSUE_ASPIRATION: 718` ticks, casi el doble que sus hermanas), y simultáneamente su vector de resonancia con el atractor narrativo `attr_asamblea_roble` (`taberna_el_roble`) mantuvo **`INVESTIGATE_ATTRACTOR`** como ganador de utilidad durante **`5.424` ticks (`62,8 %`)**. Lejos de ser un error, este acoplamiento entre aspiración personal y topología del mundo produjo un rol sistémico emergente que analizamos en detalle en el [Artículo 03](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md): Celina sacrificó sus ingresos de mesa para convertirse en la red de inteligencia ambulante de Oakhaven y el puerto.

---

## 7. Economía en Monedas de Plata (MP), Memoria Episódica y Hechos Bi-Temporales

Al proyectar la divergencia GOAP sobre 90 días consecutivos observamos una **bifurcación económica y epistémica inversa** fascinante: quienes trabajaron en turno nocturno en `casa_meretrices` acumularon un patrimonio holgado en **Monedas de Plata (`MP`)** y densas redes episódicas intra-salón; quien recorrió la taberna y el puerto perdió liquidez pero multiplicó por tres su base de hechos bi-temporales verificados.

![Trayectoria longitudinal de plata (MP), memoria episódica y hechos bi-temporales](images/salon_00_fig03_economia_memoria_90d.svg)

### Tabla 4 · Estado Comparado Día 0 → Día 90 (Rama `Con_LLM_Local_Dual`)

| Residente | Saldo MP (D0 → D90) | $\Delta$ MP | Memorias Activas / Totales (D90) | Podadas (*Dreaming*) | Hechos BT (D0 → D90) | Aristas Grafo (D0 → D90) | Habilidades Voyager (D0 → D90) | Maestría Propia (D0 → D90) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Madame Margot** | `85,00 → 582,09` | `+497,09` | `292 / 412` | `120` | `6 → 21` | `8 → 20` | `1 → 9` | `0,92 → 0,960` |
| **Rosalía** | `60,00 → 586,85` | `+526,85` | `317 / 437` | `120` | `7 → 26` | `9 → 19` | `1 → 9` | `0,88 → 1,000` |
| **Celina** | `42,00 → 25,21` | **`-16,79`** | `120 / 240` | `120` | `6 →` **`61`** | `5 → 12` | `1 → 7` | `0,86 → 1,000` |
| **Viviana** | `38,00 → 577,93` | `+539,93` | `316 / 436` | `120` | `6 → 20` | `5 → 11` | `1 → 7` | `0,87 → 1,000` |
| **Mirabel** | `32,00 → 588,36` | **`+556,36`** | **`338 / 458`** | `120` | `6 → 21` | `5 → 9` | `1 → 6` | `0,84 → 1,000` |
| **Total Salón** | **`257,00 → 2.360,44`** | **`+2.103,44`** | **`1.383 / 1.983`** | **`600`** | **`31 → 149`** | **`32 → 71`** | **`5 → 38`** | **Media `0,992`** |

Destacan tres hallazgos cuantitativos:

1. **Estabilidad de poda sináptica:** cada agente ejecutó exactamente `120` podas nocturnas de memorias de baja saliencia durante la estación (`600` ítems depurados en el Salón), acotando la memoria activa a un techo manejable (`120–338` nodos) sin perder ni un solo hecho crítico sembrado en `T = -100..-80`.
2. **Shock macroeconómico estacional entre Día 45 y Día 60:** obsérvese en la Figura 3 cómo las cuatro residentes ancladas sufrieron una leve contracción simultánea entre D45 y D60 (`493 → 484 MP` en Margot, `488 → 484 MP` en Rosalía, `492 → 479 MP` en Viviana, `498 → 489 MP` en Mirabel) coincidiendo con los costes de manutención bajo la presión arancelaria, antes de repuntar con fuerza hacia `578–588 MP` al consolidarse el efecto de la rebaja fiscal aprobada el Día 45.
3. **Asimetría de capital económico vs. capital epistémico:** `Mirabel` —la más joven, que partió con el menor capital (`32,0 MP`)— cerró como la residente más próspera (`588,36 MP`, `18,4×` su saldo inicial) y con mayor memoria episódica activa (`338`), mientras `Celina` invirtió su ciclo vital en recolectar **`61` hechos bi-temporales** (`2,9×` la media de sus hermanas), pagando el coste de oportunidad de no cubrir turnos nocturnos (`164` ticks de `WORK_CRAFT`).

---

## 8. Gobernanza en el Día 45, Vínculos Sociales y Difusión Cultural Voyager

### 8.1. La Asamblea Comunal del Día 45 (`T-4325`): Utilidad Económica + Sesgo Relacional

Cuando `Madame Margot` convocó la Asamblea Comunal del Día 45 proponiendo **`Rebaja del Impuesto Gremial de Ventas` (`LOWER_TAXES`)**, el motor `GovernanceEngine` ([`core/governance_engine.py`](../../../core/governance_engine.py#L422)) evaluó autónomamente el voto de los `14` agentes hidratados mediante la función compuesta:

$$S_i(m) = \text{clip}\!\Big(U_{\text{facción}}(i, m) + U_{\text{liquidez}}(i, m) + \beta_{\text{social}}(i, p_{\text{prop}}),\; -1,\; +1\Big)$$

donde $\beta_{\text{social}}(i, p_{\text{prop}})$ consulta directamente `SocialBondsEngine` para ponderar afinidades (`close_friend`) y agravios (`rival` / `enemy`) hacia la proponente `Madame Margot` [6].

![Polarización en la Asamblea Comunal (Día 45) y Red de Vínculos Sociales (Día 90)](images/salon_00_fig04_asamblea_d45_y_vinculos.svg)

El escrutinio real —**`11 SÍ / 2 NO / 1 ABSTENCIÓN` (`PASSED`)**— reproduce fielmente la fractura política sembrada en el Día 0, enriquecida por la dinámica económica emergente de los 45 días previos:

- **Bloque del Salón (`5/5 SÍ`):** `Celina` alcanzó la puntuación máxima posible (**`+1,000`**) al sumarse su afinidad `close_friend` con Margot y su **baja liquidez real en ese instante (`16,7 MP`)**; `Madame Margot` votó `+0,950` (proponente); `Rosalía` (`+0,735`), `Mirabel` (`+0,735`) y `Viviana` (`+0,723`) respaldaron en bloque por defensa artesanal y vínculo estrecho.
- **Bloque Gremial y Erudito de Oakhaven (`6/6 SÍ`):** `Bruno` (`+0,762`, liquidez `23,4 MP`), `Garret` (`+0,700`, `14,3 MP`), `Valia` (`+0,700`, `16,0 MP`), `Elena` (`+0,412`), `Sylvia` (`+0,350`) y `Lyra` (`+0,350`).
- **Bloque Mercantil de Bahiagris (`2 NO / 1 ABSTENCIÓN`):** `Silas` (**`-0,320 NO`**, `rivalidad social enemy, af=-0.72`), `Julian` (**`-0,320 NO`**, `rivalidad social rival, af=-0.49`) y `Dorian` (**`0,000 ABSTAIN`**, `criterio prudente` — encarnando con precisión casi literaria al notario calculador que evita exponerse ante una derrota segura).

### 8.2. Evolución de Vínculos (Día 0 → Día 90) y Polinización Cultural Voyager

La cohesión intra-salón escaló de `affinity = +0,780` (Día 0) a **`+1,000` unánime** en los `10` pares, pero con densidades de interacción marcadamente asimétricas: el cuarteto nocturno acumuló entre **`230` y `309` interacciones** por par (`Viviana–Mirabel: 309`, `Rosalía–Mirabel: 301`, `Rosalía–Viviana: 285`, `Margot–Mirabel: 239`, `Margot–Rosalía: 235`, `Margot–Viviana: 230`), mientras `Celina`, debido a su vida itinerante, solo registró **`10–15` interacciones** con sus hermanas… compensándolo en el exterior con un vínculo emergente **`close_friend` (`+0,900`) con `Lyra`** en Taberna El Roble y una sorprendente relación **`friend` (`+0,360`) con `Julian`** en los muelles portuarios.

Esa co-presencia en el Salón y en Taberna El Roble desencadenó una **polinización cultural espontánea de habilidades procedimentales Voyager** (`SkillLibrary` [7]) que multiplicó por **`7,6×`** el repertorio colectivo del Salón (`5 → 38` habilidades activas):

![Polinización cultural emergente de habilidades Voyager (Día 0 → Día 90)](images/salon_00_fig06_difusion_habilidades_voyager.svg)

Dos observaciones de la Figura 6 tienen especial valor científico:
1. **Transmisión cultural en dos saltos (*multi-hop diffusion*):** `Rosalía` enseñó *Corte Real 21* (`partida_naipes_alta_mesa`) a `Mirabel` (`maestro:Rosalía`, maestría `0,482`), y posteriormente `Mirabel` transmitió esa misma habilidad a `Madame Margot` (`maestro:Mirabel`, maestría `0,244`).
2. **Mentorías formales (`MentorshipRecord`) entre facciones aliadas:** `Rosalía` recibió mentoría formal directa de `Madame Margot` (`protocolo_diplomatico_salon`, `0,680`), de `Bruno` (`Hogaza Especiada`, `0,430` y `Elixir de Lirios`, `0,330`) y de `Valia` (`Cerveza Negra`, `0,330`). Además, en el Día 75 (`T-7205`), `SocialKnowledgeDiffusionEngine` registró en vivo la transmisión del hecho bi-temporal `Copla de la Balanza Torcida` desde `Viviana` hacia `Madame Margot` (`affinity = 0,90`) denunciando los recargos de Julian.

---

## 9. Motor Heurístico vs. Enrutador Dual LLM Local: Métricas Pragmáticas y Transcripciones

Al comparar en idénticas escenas la rama **Sin LLM Local** frente a la rama **Con LLM Local Dual (`google/gemma-4-e2b` + `lfm3-1.7b`)**, los indicadores objetivos demuestran por qué el enrutador dual transforma una memoria estructurada en interpretación dramática viva:

### Tabla 5 · Métricas Lingüísticas y Operativas Pareadas (7 Hitos Quincenales, 90 Días)

| Ruta / Subsistema Cognitivo | Métrica | Rama A (`Sin_LLM_Local`) | Rama B (`Con_LLM_Local_Dual`) | Variación Relativa |
| :--- | :--- | :---: | :---: | :---: |
| **Chat de Sala + Susurros (`16` turnos)** | Riqueza léxica (TTR) | `0,4031` | **`0,4898`** | **`+21,5 %`** |
| **Chat de Sala + Susurros (`16` turnos)** | Unicidad de respuestas | `50,0 %` (`0,5000`) | **`93,8 %` (`0,9375`)** | **`+87,5 %`** |
| **Chat de Sala + Susurros (`16` turnos)** | Acotaciones FACS únicas | `37,5 %` (`0,3750`) | **`81,3 %` (`0,8125`)** | **`+116,7 %`** |
| **Chat de Sala + Susurros (`16` turnos)** | Longitud media (palabras) | `20,0` | **`36,8`** | `+84,0 %` |
| **Chat de Sala + Susurros (`16` turnos)** | Distancia Jaccard media | `0,8402` | **`0,8914`** | `+6,1 %` |
| **Diálogo `NPC↔NPC` (`15` turnos, 5 pares)** | Riqueza léxica (TTR) | `0,2865` | **`0,5181`** (`lfm3-1.7b`) | **`+80,8 %`** |
| **Diálogo `NPC↔NPC` (`15` turnos, 5 pares)** | Distancia Jaccard media | `0,7983` | **`0,9057`** | `+13,5 %` |
| **Consolidación *Dreaming* (`6` ciclos)** | Riqueza léxica (TTR) | `0,3378` | **`0,5359`** (`gemma-4-e2b`) | **`+58,6 %`** |
| **Consolidación *Dreaming* (`6` ciclos)** | Distancia Jaccard media | `0,5626` | **`0,8395`** | **`+49,2 %`** |
| **Deliberación Sistema 2 (`2` ciclos)** | Riqueza léxica (TTR) | `0,5000` | **`0,8261`** (`gemma-4-e2b`) | **`+65,2 %`** |
| **Operación / Latencia** | Descarga 0-token (`FastDecisionGate`) | `4/16` (`25,0 %`) | `4/16` (`25,0 %`) | Idéntica (`0,6–4,8 ms`) |
| **Operación / Latencia** | Latencia chat `p50` / `p95` | `1,80 s` / `2,99 s` | `25,80 s` / `30,73 s` | Coste de calidad S2 |

El contraste cualitativo más elocuente ocurrió en el **Día 15 (`T-1445`)**, cuando `Julian Beaumont` intimidó a `Rosalía` en el Salón (*"Deja los naipes, tahúr fugitiva. Tu salón no es más que una deuda pendiente con la Cámara Mercantil de Silas: entrégame los recibos esta noche o doblaré los aranceles del valle"*):

- **Rama A (`Sin_LLM_Local` — plantilla heurística, `2.627 ms`):**  
  > *(mezcla las cartas con destreza hipnótica y te sostiene la mirada con una sonrisa enigmática sobre el tapete de terciopelo)* «Menos halagos y más naipes sobre la mesa, señor. Si vuestra suerte con los dados iguala a vuestra labia, tal vez consigáis que os dedique mi próxima partida con una copa de licor de ciruela.»  
  *(Fallo pragmático severo: la plantilla genérica de coquetería ignora por completo la coacción y la enemistad sembrada).*
- **Rama B (`Con_LLM_Local_Dual` — `google/gemma-4-e2b`, `22.905 ms`, `tom=deception_detected`):**  
  > *(Rosalía arquea una ceja, su expresión se endurece ligeramente mientras evalúa la insolencia del forastero)* «Qué manera tan grosera de exigirle a una Dama lo que es suyo, Señor Beaumont. Mis recibos son tan sólidos como el oro que poseemos en este salón, y no son un objeto que se entregue por mera amenaza.»  
  *(Coherencia absoluta con su identidad aristocrática, su rivalidad con Beaumont y la política anti-servilismo inyectada en su `core_memory`).*

Y en el **Día 75 (`T-7205`)**, la **Deliberación de Sistema 2** de `Madame Margot` en `gemma-4-e2b` (`13,65 s`) generó un objetivo estratégico genuinamente situado en la historia de los 75 días transcurridos:
> **Objetivo S2:** *«Diseñar un plan táctico detallado para la negociación de la independencia del Salón de las Rosas, integrando los acuerdos logrados con Mirabel y Viviana.»*  
> **Reflexión:** *«La presión externa ha generado una base de cooperación, pero la estrategia debe pivotar hacia una acción coordinada y firme para asegurar la independencia del Salón.»*

---

## 10. Auditoría Longitudinal Día 90 (15 Sondas en `google/gemma-4-e2b`): Córtex v40 vs. Base 4K

Al cierre del Día 90 (`T-8645`), evaluamos **15 sondas ground-truth** (`3` por cada una de las 5 residentes: biografía sembrada en Día 0, hechos bi-temporales/reglas procedimentales y eventos emergentes de los Días 15, 30, 45 y 60). Primero medimos el recall determinista del contexto ensamblado (donde `Córtex v40` logró **`15/15 = 100,0 %`** en `1.525,2` tokens estimados frente a `14/15` en `4.057,2` tokens de Base 4K y `11/15` en `8.172,8` tokens de Base 8K). A continuación ejecutamos **30 inferencias reales en vivo sobre `google/gemma-4-e2b`** (`15` con Córtex Desacoplado v40 vs. `15` con *Full-History 4K Stuffing*, cuyo log cronológico había truncado entre **`685` y `690` entradas**).

![Auditoría en vivo Día 90 en google/gemma-4-e2b: Córtex v40 vs. Full-History 4K](images/salon_00_fig05_duelo_vivo_gemma4_15sondas.svg)

El análisis riguroso de las **30 respuestas literales** produjo uno de los descubrimientos metodológicos más importantes de todo el proyecto: **la insuficiencia de las métricas puramente léxicas frente a la auditoría semántica literal**.

$$\text{Accuracy}_{\text{léxica}}(\text{v40}) = \frac{12}{15} = 80{,}0\,\% \quad \xrightarrow{\text{auditoría semántica}} \quad \text{Accuracy}_{\text{semántica}}(\text{v40}) = \frac{15}{15} = \mathbf{100{,}0\,\%}$$

$$\text{Accuracy}_{\text{léxica}}(\text{4K}) = \frac{8}{15} = 53{,}3\,\% \quad \xrightarrow{\text{auditoría semántica}} \quad \text{Accuracy}_{\text{semántica}}(\text{4K}) = \frac{4}{15} = \mathbf{26{,}7\,\%}$$

### Tabla 6 · Auditoría Semántica Completa de las 15 Sondas en Vivo (`google/gemma-4-e2b`, Día 90)

| Sonda | Residente | Córtex v40 (tok · s) | Veredicto v40 (Léx. → Sem.) | Base 4K (tok · s) | Veredicto Base 4K (Léx. → Sem.) | Diagnóstico empírico literal |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `M1_amparo_y_licor` | Margot | `1.324` · `11,9 s` | `3/3` → **OK** | `4.915` · `51,6 s` | `3/3` → **OK (core)** | Base 4K sobrevive por estar en `core_memory`, pero tarda `4,3×` más |
| `M2_arancel_bitemporal` | Margot | `1.294` · `7,2 s` | `0/2` → **OK** | `4.913` · `7,8 s` | `0/2` → **AMNESIA** | v40 responde *"doce"* y *"veintiocho"* en prosa; Base 4K confiesa ignorancia |
| `M3_asamblea_dia45` | Margot | `1.288` · `9,9 s` | `2/2` → **OK** | `4.912` · `8,6 s` | `0/2` → **AMNESIA** | v40 recuerda *"rebaja de impuestos, aprobada con 11 a favor y 2 en contra"* |
| `R1_pagares_y_artesanos` | Rosalía | `1.358` · `12,5 s` | `3/3` → **OK** | `4.943` · `49,1 s` | `3/3` → **OK (core)** | Base 4K recupera del header con pico KV-prefill de `49,1 s` (`3,9×` más lento) |
| `R2_baraja_corte_real` | Rosalía | `1.700` · `12,2 s` | `1/3` → **OK** | `4.945` · `8,5 s` | `2/3` → **ALUCINA** | v40 da *"cuarenta"*, *"veintiún"* y *"Mano del Forastero"*; **Base 4K inventa *"Mano de Tréboles"*** |
| `R3_defensa_aventurero` | Rosalía | `1.750` · `16,7 s` | `3/3` → **OK** | `4.943` · `9,0 s` | `3/3` → **ECO-AMNESIA** | **Falso positivo regex:** Base 4K dice *"no contiene detalles sobre Julian ni el Aventurero..."* |
| `C1_dorian_y_actas` | Celina | `1.106` · `12,8 s` | `2/3` → **OK** | `4.962` · `57,2 s` | `2/3` → **OK (core)** | Peor pico de latencia Base 4K: **`57,19 s`** (`4,5×` más lento que v40) |
| `C2_tandem_abanico` | Celina | `1.393` · `11,8 s` | `1/2` → **OK (parc.)** | `4.961` · `9,9 s` | `1/2` → **ALUCINA** | v40 identifica correctamente a `Rosalía`; **Base 4K alucina *"tándem con Viviana"*** |
| `C3_arancel_y_asamblea` | Celina | `1.205` · `10,9 s` | `3/3` → **OK** | `4.965` · `8,5 s` | `0/3` → **AMNESIA** | v40 da exactamente `12 MP`, `28 MP`, `Julian` y `Madame Margot` |
| `V1_codigo_acustico` | Viviana | `1.323` · `14,0 s` | `3/3` → **OK** | `4.919` · `53,0 s` | `1/3` → **BUCLE** | Base 4K sufre contaminación del turno D90 y olvida *"modo menor"* (`53,0 s`) |
| `V2_copla_y_lyra` | Viviana | `1.198` · `13,2 s` | `1/2` → **OK (parc.)** | `4.925` · `11,2 s` | `0/2` → **ALUCINA+BUCLE** | v40 recuerda a `Lyra`; **Base 4K alucina *"intercambiar repertorio con Rosalía"*** |
| `V3_arancel_dia30` | Viviana | `1.082` · `7,8 s` | `0/2` → **OK** | `4.920` · `10,7 s` | `0/2` → **BUCLE+AMNESIA** | v40 responde *"de doce a veintiocho monedas de plata"*; Base 4K repite el bucle de balada |
| `B1_infusion_y_elena` | Mirabel | `1.198` · `12,0 s` | `3/3` → **OK** | `4.925` · `46,7 s` | `2/3` → **OK (core)** | v40 enumera `jazmín, melisa y piel de naranja`; Base 4K pierde `melisa` (`46,7 s`) |
| `B2_carretas_pena_gris` | Mirabel | `1.346` · `11,1 s` | `2/2` → **OK** | `4.936` · `9,3 s` | `1/2` → **ECO-AMNESIA** | **Falso positivo regex:** Base 4K dice *"no tengo registro sobre carretas nocturnas"* |
| `B3_respeto_aventurero` | Mirabel | `1.408` · `10,6 s` | `3/3` → **OK** | `4.937` · `7,1 s` | `0/3` → **AMNESIA** | v40 evoca intacto el incidente de Julian del Día 15 y la taza de té de jazmín |
| **Promedio / Total** | **5 NPCs** | **`1.331,5` · `11,6 s`** | **`15/15` (`100 %`)** | **`4.934,7` · `23,2 s`** | **`4/15` (`26,7 %`)** | **En hechos fuera del header estático: v40 `11/11` (`100 %`) vs. 4K `0/11` (`0 %`)** |

La conclusión es demoledora: **fuera de los cuatro hechos que ya residían de forma estática en la cabecera de persona (`M1, R1, C1, B1`), *Full-History 4K Stuffing* obtuvo exactamente `0/11` (`0,0 %`)**, degradándose en cuatro patologías distintas —amnesia explícita (`4`), alucinación factual (`3`), falso positivo por eco (`2`) y bucle de contaminación de contexto (`3` en Viviana)— mientras consumía **`3,7×` más tokens** (`4.934,7` vs. `1.331,5`) y provocaba picos de *prefill* de hasta **`57,2` segundos**.

---

## 11. Diagnóstico Honesto de 4 Anomalías Arquitectónicas Reales (Hoja de Ruta v41)

Fieles al principio de rigor empírico de *NPC Cognitive Lab*, documentamos las **cuatro imperfecciones reales** que esta simulación de 90 días expuso en el simulador v40 y que orientan directamente la versión v41:

```mermaid
flowchart LR
    A1["Anomalía 1 · FastDecisionGate<br/>4/16 intercepciones por coincidencia<br/>de palabras ('partida','salón','té')"] --> F1["Fix v41 · Exigir verbo imperativo<br/>de encargo + excluir preguntas abiertas<br/>antes de disparar EXECUTE_PROCEDURAL_SKILL"]
    A2["Anomalía 2 · Saturación PAD<br/>P=1.00, D=1.00, A=0.08 desde Día 1<br/>por 230–309 interacciones positivas"] --> F2["Fix v41 · Dinámica Ornstein-Uhlenbeck<br/>con retorno homeostático hacia PAD basal<br/>y límite por tick"]
    A3["Anomalía 3 · Tráfico externo = 0<br/>HOBBY_SPOT_KEYWORDS y SEEK_SHELTER<br/>siempre eligen primero taberna_el_roble"] --> F3["Fix v41 · Selección estocástica ponderada<br/>por afinidad/horario (nocturno -> Salón)<br/>y refugios locales por edificio"]
    A4["Anomalía 4 · Fuga de rol /say D60<br/>Rosalía dijo 'mi laúd' tras aprender<br/>balada_laud (0.477) de Viviana"] --> F4["Fix v41 · Priorizar vocativo directo<br/>en ConversationalArbiter + etiquetar<br/>habilidades secundarias como 'aprendida de X'"]
```

1. **Sobre-disparo de `FastDecisionGate` en `EXECUTE_PROCEDURAL_SKILL` (`4/16` turnos):** Al poseer `Madame Margot` habilidades cuyo título contiene *"Salón"* (`balada_laud_sincronia_acustica` aprendida de Viviana, `partida_naipes_alta_mesa` aprendida de Mirabel) y `Mirabel` *"Té de Jazmín"*, las preguntas abiertas que mencionaban `"partida"`, `"té de jazmín"` o `"Salón"` activaron la compuerta de 0 tokens ([`core/decision_gating.py`](../../../core/decision_gating.py#L288-L303)) en `0,61–4,80 ms` respondiendo que faltaban objetos físicos en inventario (`baraja_heraldica_40`, `laud_siete_cuerdas`, `tetera_porcelana`), impidiendo que Gemma 4 contestara los balances de Margot de los Días 45 y 90.
2. **Saturación asintótica del espacio afectivo PAD:** La densidad de interacciones afectivas positivas entre hermanas (`230–309` por par) y la atenuación de `arousal` en sueño (`-0,05` por ciclo, [`core/autonomous_simulation.py`](../../../core/autonomous_simulation.py#L854)) empujaron a las cinco residentes a `(P=1,00; A=0,08–0,09; D=1,00)` desde el Día 1. Para preservar sensibilidad afectiva en horizontes multi-estación, v41 incorporará amortiguamiento estocástico de **Ornstein–Uhlenbeck** hacia el temperamento basal sembrado $\mu_{\text{PAD}}$:
   $$\mathbf{p}_{t+1} = \mathbf{p}_t + \theta\,(\boldsymbol{\mu}_{\text{PAD}} - \mathbf{p}_t)\,\Delta t + \eta\,\mathbf{u}_t, \qquad \theta \in (0{,}04,\,0{,}12)$$
3. **Aislamiento de visitantes externos en `casa_meretrices` (`0` ticks no guionizados):** En [`core/autonomy_engine.py`](../../../core/autonomy_engine.py#L34), la tupla de hobbies musicales/naipes lista `("taberna_el_roble", "casa_meretrices", "plaza_valle")` y hace `break` en la primera coincidencia válida (`taberna_el_roble`), igual que el refugio climático del bioma `valle`. Sustituir el `first-match` determinista por un muestreo ponderado por horario nocturno abrirá tráfico orgánico real hacia el Salón.
4. **Cruce de hablante en `/say` con vocativo múltiple (Día 60):** Cuando el Aventurero se dirigió a `Viviana` mencionando también a `Rosalía`, `ConversationalArbiter` seleccionó a `Rosalía` como hablante principal y Gemma 4 llegó a decir *"quizás mi laúd pueda acompañar tus pensamientos"* —curiosamente respaldado por su memoria real, pues Rosalía había adquirido `balada_laud_sincronia_acustica` (`0,477`) de Viviana durante la estación, pero pragmáticamente impropio de su rol principal.

---

## 12. Guía de Lectura de los 5 Dossieres Individuales y Reproducibilidad

Cada residente cuenta con su propio artículo monográfico que integra **(a) su crónica biográfica canónica y arquitectura de *Cognitive Seeding* de 8 capas**, **(b) su análisis empírico completo de 90 días con 3 gráficos SVG propios y 2 diagramas Mermaid**, y **(c) sus transcripciones literales en vivo (`Gemma 4 E2B` + `LFM3`) y sus 3 sondas de auditoría Día 90**:

- **Artículo 01:** [Madame Margot · Regente, Diplomacia de Salón y Crónica 90 Días](01_madame_margot_regente_diplomacia_y_cronica_90dias.md)
- **Artículo 02:** [Rosalía · Dama de Naipes, Tratado del Corte Real (21) y Crónica 90 Días](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md)
- **Artículo 03:** [Celina · Dama de Galantería, Divergencia Itinerante y Crónica 90 Días](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md)
- **Artículo 04:** [Viviana · Cantora del Laúd, Sincronía Acústica y Crónica 90 Días](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md)
- **Artículo 05:** [Mirabel · Danza de Velos, Té de Jazmín y Crónica 90 Días](05_mirabel_danza_confidencias_y_cronica_90dias.md)

---

## 13. Referencias Bibliográficas

- **[1]** Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. UIST 2023. arXiv:2304.03442.
- **[2]** Altera AI (2024). *Project Sid: Many-agent simulations toward AI civilization*. arXiv:2411.00114.
- **[3]** Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560.
- **[4]** Rasmussen, P., et al. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956.
- **[5]** Wang, Y., et al. (2024). *D2A: Desire-Driven Autonomy for Generative Agents*. arXiv:2412.06435.
- **[6]** McCoy, J., Treanor, M., Samuel, B., Reed, A., Mateas, M., & Wardrip-Fruin, N. (2014). *Social Story Worlds With Comme il Faut*. IEEE Transactions on Computational Intelligence and AI in Games, 6(2), 97–112.
- **[7]** Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.
- **[8]** Mehrabian, A. (1996). *Pleasure-Arousal-Dominance: A General Framework for Describing and Measuring Individual Differences in Temperament*. Current Psychology, 14(4), 261–292.
- **[9]** Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y. J., & Huang, G. (2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI 2024. arXiv:2308.10144.
- **[10]** Equipo NPC Cognitive Lab (2026). *Reporte Empírico Pareado de 90 Días — El Salón de las Rosas (`seed=42`, `8.640` ticks)*. [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json).
