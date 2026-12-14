# Artículo V2-04 — Simulación Multiescala, Transiciones No Deterministas y Ecosistema Multi-Sociedad

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Índice de la Serie Científica v2](README.md) · ◀️ [Artículo V2-03: Ciencia Autónoma y Sandbox DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · ▶️ [Artículo V2-05: El Historiador del Mundo (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · ⏳ [Casos de Estudio Longitudinales (90d → 300a)](estudios_longitudinales/README.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](en/04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🇫🇷 Français](fr/04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🇩🇪 Deutsch](de/04_simulacion_multiescala_transiciones_y_multi_sociedad.md)
>
> **Serie:** NPC Cognitive Lab v2.0 — Documentación Científica Integral (Artículo **V2-04** de 06)  
> **Módulos auditados:** [`core/multiscale_engine.py`](../../core/multiscale_engine.py) · [`core/multi_society_engine.py`](../../core/multi_society_engine.py) · [`core/services/era_world_service.py`](../../core/services/era_world_service.py) · [`core/resource_market.py`](../../core/resource_market.py)  
> **Estado de verificación:** `182/182` tests `pytest` en verde · `all_invariants_ok = true` · Dataset empírico reproducible en [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`, `twin_seed=7777`)

![Portada editorial de V2-04 — Relojería multiescala de ticks a siglos y archipiélago de tres civilizaciones en desfase asíncrono de época](images/v2_04_portada_multiescala_multisociedad.jpg)

---

## Resumen (*Abstract*)

Estudiar la historia emergente de una civilización plantea una paradoja computacional clásica: en tiempo real (`1 tick = 15 minutos`), simular `300 años` requeriría **`10 512 000` ticks** —inviable en hardware doméstico si cada tick evalúa rutinas detalladas—; pero comprimir el tiempo de forma ingenua suele introducir dos artefactos graves: (1) **dependencia del tamaño de paso** (avanzar semana a semana arroja una población o natalidad distinta que avanzar año a año) y (2) **determinismo teleológico** (las civilizaciones saltan automáticamente de época al cruzar una fecha del calendario, ignorando la resistencia social o la asimetría entre vecinos).

Este cuarto artículo de la **Serie v2** presenta los tres subsistemas diseñados en los Bloques `4`, `8`, `12`, `13` y `16` para dominar la *longue durée* [1] con rigor algorítmico: (1) [`MultiscaleSimulationEngine`](../../core/multiscale_engine.py#L546), que unifica **7 escalas temporales continuas** (`tick → day → week → month → year → decade → century`) bajo un **acumulador de pulso anual invariante** (`_annual_pulse_counter`) y registros auditables [`CompressionIntervalLog`](../../core/multiscale_engine.py#L37-L71); (2) [`EraTransitionEvaluator`](../../core/multiscale_engine.py#L74-L543), que evalúa **6 condiciones estructurales escaladas por distancia evolutiva** (`forced_by_calendar = False`) y resuelve la transición mediante **deliberación ciudadana autónoma** (`adopt`, `debate` o `resist`), registrando el disenso minoritario en `WorldHistory`; y (3) [`MultiSocietyEngine`](../../core/multi_society_engine.py#L62-L691), que co-simula sociedades vecinas con dotaciones distintas (`soc_forja_alta`, `soc_valle_fluvial`, `soc_isla_bruma`), generando especialización divergente, intercambio y regalías comerciales, embargos, conflictos, **hibridación tecnológica**, **desfase asíncrono de épocas** y **diáspora de especialistas por colapso**.

Validamos empíricamente las tres garantías en [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json): (a) en `CS-02` (1 año, `seed=2026`), las tres ramas **`53×week`, `13×month` y `1×year` resultan bit-idénticas** (`calendar_year_end = 1201`, `annual_pulse_counter = 1`, `population_end = 206`, `births = 1`, `deaths = 0`, `marriages = 0`); (b) en `CS-05` (`300 años`, `1200 → 1500`), el motor procesa `850` nacimientos dinámicos, `795` defunciones con herencia en 7 capas y `3 100` eventos con un coste sublineal contenido de **`38,1–52,1 ms/año`** bajo perfilado `tracemalloc` (**`12,18 ms/año`** reales sin perfilador en el mundo gemelo, `3,65 s` para 3 siglos), un pico de RAM **`13,91 MB`** (`tracemalloc`) y una base SQLite de **`7,16 MB`** (`save = 555 ms`, `load = 227 ms`); y (c) en el ecosistema multi-sociedad, `soc_forja_alta` (`openness = 0,72`) y `soc_valle_fluvial` (`openness = 0,78`) intercambian técnicas, hibridan `hybrid_irrigacion_e_hid__metalurgia_y_maq` y alcanzan **`future_2500`** (`wealth = 16 978` y `17 382`), mientras `soc_isla_bruma` (`openness = 0,22`, barrera `0,72–0,88`) **rechaza las 3 innovaciones por resistencia cultural** y permanece en **`aethelgard_medieval`**, demostrando un desfase asíncrono real de `2` épocas (`brecha de riqueza = 2,16×`, `población = 4,50×`).

**Palabras clave:** *Simulación Multiescala, Invarianza de Ritmo Temporal, Longue Durée, Transiciones No Deterministas, Deliberación Social Autónoma, Ecosistema Multi-Sociedad, Hibridación Tecnológica, Desfase Asíncrono, Cliodinámica Computacional.*

---

## 1. Motivación Científica: Dominar la *Longue Durée* sin Sacrificar la Agencia

El historiador Fernand Braudel [1] distinguió tres ritmos simultáneos en la historia humana: el tiempo corto del acontecimiento (*événementielle*: un diálogo, una tormenta, una votación), el tiempo medio de la coyuntura (*conjoncture*: cosechas, ciclos de precios, carreras profesionales) y la **larga duración** (*longue durée*: relevos generacionales, maduración institucional, divergencia entre civilizaciones vecinas). En simulación basada en agentes y teoría de sistemas discretos (*DEVS*, Zeigler et al. [2]), acoplar estas tres escalas sin incoherencias numéricas exige resolver tres problemas centrales:

1. **Invarianza respecto a la granularidad de paso (PFC §15.4):** si un investigador observa un año avanzando `53` veces en pasos semanales (`week`), otro avanza `13` meses (`month`) y un tercero da un único salto anual (`year`), el resultado macro-demográfico y calendario debe ser consistente e invariante —nunca multiplicar por `52×` las tasas de natalidad o ciencia solo por haber elegido una escala fina—.
2. **Rechazo al determinismo cronológico (PFC §6.1–6.2):** como documentan Diamond [3], Mokyr [4], Acemoglu & Robinson [5] y la cliodinámica de Turchin (*Seshat* [6]), el cambio de etapa tecnológica o institucional **no es una función del número de año**. Una sociedad con alta capacidad técnica pero fuerte resistencia gremial puede aplazar o rechazar una transición que otra sociedad más abierta adopta décadas antes.
3. **Interacción asíncrona entre civilizaciones heterogéneas (PFC §7):** ninguna sociedad evoluciona en el vacío. El comercio, las barreras culturales, la migración de especialistas, las hibridaciones tecnológicas y las diásporas tras crisis producen asimetrías reales donde sociedades en distintas épocas coexisten, comercian o se bloquean mutuamente [3, 7, 8].

---

## 2. Arquitectura Multiescala, Deliberación y Multi-Sociedad

La **Figura 1** resume los tres bloques integrados en [`core/multiscale_engine.py`](../../core/multiscale_engine.py) y [`core/multi_society_engine.py`](../../core/multi_society_engine.py).

![Arquitectura Multiescala, Transiciones No Deterministas y Ecosistema Multi-Sociedad](images/v2_04_fig01_arquitectura_multiescala_y_multisociedad.svg)

*Figura 1. Integración de las tres capas temporales y civilizatorias de NPC Cognitive Lab v2.0: (1) escalera continua de 7 escalas con acumulador de pulso anual invariante, (2) evaluador no determinista de 6 condiciones + deliberación ciudadana autónoma (`adopt`/`debate`/`resist`), y (3) ecosistema multi-sociedad con especialización, hibridación, desfase asíncrono y diáspora por colapso.*

---

## 3. Compresión Temporal Continua e Invarianza de Ritmo (§15.4)

### 3.1. Las 7 Escalas Continuas y el Acumulador de Pulso Anual

[`TIME_SCALES_TICKS`](../../core/multiscale_engine.py#L25-L33) define un continuo exacto sobre el calendario operativo de cada época (`96` ticks/día, `365` días/año en Aethelgard, configurable dinámicamente vía `ws.chronos`):

| Escala (`scale`) | Ticks por paso | Equivalencia temporal | Uso principal en simulación |
| :--- | :---: | :---: | :--- |
| `tick` | `1` | `15` minutos | Diálogo en sala, movimiento, micro-eventos |
| `day` | `96` | `24` horas | Ciclos circadianos, mercado diario, sueño *Dreaming* |
| `week` | `672` | `7` días | Evolución de crisis climáticas, comercio semanal |
| `month` | `2 880` | `30` días | Seguimiento estacional (`CS-02`), ensayos talleres |
| `year` | `35 040` | `365` días | Pulsos demográficos, carreras vitales, ciencia autónoma |
| `decade` | `350 400` | `10` años | Relevos generacionales (`CS-03`), evolución institucional |
| `century` | `3 504 000` | `100` años | Historia secular (`CS-04`, `CS-05`), olvido de monumentos |

Para garantizar la **invarianza de ritmo temporal**, [`MultiscaleSimulationEngine.advance_compressed()`](../../core/multiscale_engine.py#L564) desacopla el avance fino del reloj (`ws.chronos.tick`) del disparo de procesos anuales (envejecimiento, mortalidad con herencia en 7 capas, matrimonios no consanguíneos que respetan `CLOSE_BLOOD_CODES`, nacimientos, pulsos científicos comprimidos y ciclos multi-sociedad):

```mermaid
flowchart TD
    REQ["advance_compressed(scale, steps, seed)"] --> TICKS["Calcular total_ticks = steps * TIME_SCALES_TICKS[scale]"]
    TICKS --> ACC["Actualizar acumulador temporal continuo + calendario Chronos"]
    ACC --> CHK{"¿Se cruzó un umbral anual completo (days_per_year)?"}
    CHK -->|"No (p. ej. week 1..51)"| SUB["Solo avance continuo de reloj/clima + registrar intervalo"]
    CHK -->|"Sí (cada año exacto cruzado)"| PULSE["Incrementar _annual_pulse_counter y sembrar RNG(seed, pulse_idx)"]
    PULSE --> DEMO["Envejecer -> Mortalidad (7 capas) -> Matrimonios -> Nacimientos"]
    DEMO --> SCI["Pulso científico comprimido + evolución institucional + monumentos (50a)"]
    SCI --> MSOC["step_inter_society_cycle() + advance_era_coexistence()"]
    MSOC --> INT{"¿Interrupción por evento crítico o deliberación auto_deliberate_era?"}
    INT -->|"Sí"| LOG["Cerrar CompressionIntervalLog auditable (ms, nac., def., eventos)"]
    INT -->|"No"| LOG
```

Cada ejecución produce un [`CompressionIntervalLog`](../../core/multiscale_engine.py#L37-L71) con `start_tick`, `end_tick`, `population_start/end`, `births_count`, `deaths_count`, `legacies_processed`, `lost_skills_count`, `inventions_count`, `elapsed_wall_ms` e identificadores de eventos generados.

### 3.2. Verificación Empírica de Invarianza (`CS-02`) y Perfilado a 300 Años (`CS-05`)

La **Figura 2** presenta las dos pruebas cuantitativas más exigentes del motor multiescala: la invarianza bit-idéntica en `CS-02` (Panel A) y la estabilidad demográfica, de CPU (`ms/año`) y de RAM (`tracemalloc`) a lo largo de tres siglos en `CS-05` (Panel B).

![Invarianza de Ritmo Temporal y Perfilado de Escala a 300 Años](images/v2_04_fig02_invarianza_ritmo_y_rendimiento_300a.svg)

*Figura 2. Panel A: prueba controlada PFC §15.4 (`CS-02`, `seed=2026`) demostrando resultados bit-idénticos entre `53×week`, `13×month` y `1×year`, junto a la huella real a 300 años (`13,91 MB` RAM, `52,05 ms/año`, SQLite `7,16 MB`). Panel B: dinámica poblacional completa de Aethelgard (`1200 → 1500`: cuello de botella generacional en `1250`, recuperación y equilibrio sostenible en techo `260`) y latencia estable por año simulado.*

| Hito Temporal (`CS-05`, `seed=2026`) | Año | Población Viva | Nacidos Acum. | Fallecidos Acum. | Eventos Totales (Archiv.) | Latencia Media (`ms/año`) | Desfase Multi-Sociedad (`lag`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Y0` (Inicio)** | `1200` | `205` | `0` | `0` | `0` (`0`) | `—` | `False` (`3/3` medieval) |
| **`Y50` (Relevo cohorte fundadora)** | `1250` | `93` | `71` | `183` | `412` (`0`) | `44,32` | **`True`** (`2` en `2500`, `1` en `1200`) |
| **`Y100` (Expansión generacional)** | `1300` | `128` | `164` | `241` | `739` (`0`) | `38,09` | **`True`** |
| **`Y150` (Recuperación plena)** | `1350` | `207` | `317` | `315` | `1 192` (`0`) | `41,24` | **`True`** |
| **`Y200` (Techo sostenible)** | `1400` | `260` | `502` | `447` | `1 804` (`604`) | `45,47` | **`True`** |
| **`Y250` (Archivo activo)** | `1450` | `260` | `681` | `626` | `2 448` (`1 248`) | `49,89` | **`True`** |
| **`Y300` (Tricentenario)** | `1500` | **`260`** | **`850`** | **`795`** | **`3 100` (`1 900`)** | **`52,05`** | **`True`** · RAM pico **`13,91 MB`** |

Dos observaciones científicas sobresalen en esta serie:
1. **Curva demográfica no trivial (cuello de botella + recuperación):** entre `1200` y `1250`, al fallecer la cohorte fundadora inicial de 205 habitantes, la población desciende orgánicamente a `93` vivos antes de recuperarse hasta `207` (año `1350`) y estabilizarse en el techo configurado de `260` habitantes (`850` nacimientos frente a `795` defunciones en tres siglos), sin extinción ni explosión descontrolada.
2. **Escalabilidad computacional sublineal:** gracias al archivado indexado no destructivo (`max_events = 1200` en `CS-05`), el coste por año simulado oscila únicamente entre `38,09` y `52,05 ms/año` bajo `tracemalloc` —`15,61 s` de compresión pura (`17,57 s` de pared total) con pico de **`13,91 MB`** de RAM; sin la sobrecarga del trazador `tracemalloc`, el mundo gemelo (`twin_world`) completa los **3 siglos en `3,65 s` de compresión pura (`12,18 ms/año`)**— y persistencia SQLite íntegra de **`7 328 KB`** (`save = 555 ms`, `load = 227 ms`, `invariant_ok = True`).

---

## 4. Transiciones de Época No Deterministas y Deliberación Ciudadana Autónoma (§6)

![Ilustración de Deliberación Social Autónoma de Época y Desfase Inter-Sociedad](images/v2_04_deliberacion_y_desfase_asincrono.jpg)

*Figura 3. Representación visual de la deliberación ciudadana no determinista sobre el cambio de época y la frontera de intercambio/embargo entre sociedades con distinto grado de apertura cultural.*

### 4.1. Las 6 Condiciones Estructurales Escaladas por Distancia Evolutiva

[`EraTransitionEvaluator.evaluate_transition_readiness()`](../../core/multiscale_engine.py#L187-L347) audita seis dimensiones objetivas del mundo vivo con requisitos dinámicos según `era_distance = max(0, rank(target) - rank(current))` ([`_requirements_for_transition()`](../../core/multiscale_engine.py#L88-L184)):

1. **`technical_capacity` (obligatoria):** número mínimo de tecnologías validadas (`1` a `12`), materiales emergentes (`1` a `8`), iteraciones `v2+` (`0` a `4`), energía de alta temperatura (`≥ 900 °C`, obligatoria para saltos `≥ 2` o destino `future_2500`) y capacidad eléctrica/generación avanzada (obligatoria para saltos de distancia `3` o `→ future_2500` desde distancia `2`).
2. **`economic_capacity`:** diversidad de bienes en `CityResourceMarket` y liquidez media de los habitantes.
3. **`institutional_capacity`:** mínimo de instituciones activas (`2` a `4`: escuelas, archivos, consejos, gremios).
4. **`demand_pressure`:** problemas resueltos distintos, mociones votadas y masa demográfica.
5. **`diffusion_reach`:** adoptantes acumulados (`3` a `18`) y documentos técnicos archivados.
6. **`stability_or_pressure`:** volumen mínimo de eventos históricos trazables (`5` a `60`) y población viva.

El booleano `eligible` solo se activa si se satisface **obligatoriamente** `technical_capacity` más al menos `min_met ∈ {4, 5, 6}` de las 6 condiciones, declarando explícitamente **`forced_by_calendar = False`**.

### 4.2. Votación Ciudadana Autónoma y Registro del Disenso Minoritario

Incluso cuando `eligible = True`, la transición **no es automática**: [`deliberate_era_transition_autonomously()`](../../core/multiscale_engine.py#L430-L543) convoca una muestra representativa de hasta `12` ciudadanos vivos (priorizando agentes hidratados) y calcula la postura individual `stance` a partir de su estado real:

$$\text{stance}_i = \underbrace{(+0{,}28 \text{ si eligible else } -0{,}25)}_{\text{madurez estructural}} + \underbrace{0{,}35 \cdot \mathbb{I}[\text{adoptante}]}_{\text{práctica técnica}} + \underbrace{0{,}28 \cdot \mathbb{I}[\text{valores innov.}]}_{\text{apertura}} - \underbrace{0{,}26 \cdot \mathbb{I}[\text{cautela/orden}]}_{\text{conservadurismo}} + \underbrace{(+0{,}14 \text{ si } S_i \ge 65;\; -0{,}16 \text{ si } S_i < 20)}_{\text{solvencia}}$$

Cada votante emite `adopt` ($\text{stance} \ge 0{,}22$ y `eligible`), `resist` ($\text{stance} \le -0{,}18$) o `debate` (zona intermedia). La resolución colectiva sigue el diagrama de secuencia siguiente, inscribiendo además la **percepción divergente de la minoría disidente** en `WorldHistoryEngine` ([`lines 522-537`](../../core/multiscale_engine.py#L522-L537)):

```mermaid
sequenceDiagram
    participant Sim as "Multiscale / API / CLI"
    participant Eval as "EraTransitionEvaluator"
    participant Pop as "Hasta 12 Votantes Vivos + Governance"
    participant WS as "WorldServer (switch_era)"
    participant Hist as "WorldHistoryEngine"

    Sim->>Eval: deliberate_era_transition_autonomously(ws, target_era_id)
    Eval->>Eval: evaluate_transition_readiness() -> 6 condiciones (forced_by_calendar=False)
    Eval->>Pop: Evaluar stance_i (valores, facción, adopción tech, liquidez)
    Pop-->>Eval: vote_tally { adopt, debate, resist } + rationales individuales
    alt eligible Y adopt > resist + 0.5 * debate
        Eval->>WS: switch_era(target_era_id) -> inicia coexistencia gradual
    else resist > adopt Y resist >= debate
        Eval->>Hist: record_event("political_decision", "Sociedad resiste transición")
    else Sin mayoría vinculante
        Eval->>Hist: record_event("political_decision", "Asambleas debaten sin acuerdo")
    end
    Eval->>Hist: record_perception(last_eid, observer="Sector minoría", distortion="interpretation")
    Eval-->>Sim: resultado + vote_tally + votos trazables
```

---

## 5. Ecosistema Multi-Sociedad: Divergencia, Hibridación, Desfase Asíncrono y Diáspora (`core/multi_society_engine.py`)

El bloque final de la arquitectura secular co-simula **múltiples sociedades vecinas simultáneas** —cada una respaldada además por su propio paquete territorial JSON completo en [`worlds/soc_forja_alta/`](../../worlds/soc_forja_alta/manifest.json), [`worlds/soc_valle_fluvial/`](../../worlds/soc_valle_fluvial/manifest.json) y [`worlds/soc_isla_bruma/`](../../worlds/soc_isla_bruma/manifest.json)—.

### 5.1. Ecuación de Adopción Selectiva vs. Resistencia Cultural

En [`step_inter_society_cycle()`](../../core/multi_society_engine.py#L204-L463), cada par de sociedades con ruta abierta evalúa la transferencia de cada tecnología conocida `tid` mediante el índice de empuje de adopción:

$$\text{adoption\_drive} = \text{openness}_{\text{dst}} \cdot (1 - \text{knowledge\_barrier}) \cdot \bigl(0{,}6 + 0{,}4 \cdot \max(0,\, \text{diplomacy})\bigr)$$

- Si $\text{adoption\_drive} \ge 0{,}35$: la sociedad destino **adopta** la técnica (`inter_society_tech_exchange`).
- Si $\text{adoption\_drive} < 0{,}35$ y $\text{openness}_{\text{dst}} < 0{,}30$: la sociedad destino la **rechaza explícitamente por resistencia cultural** (`rejected_tech_ids`, `inter_society_tech_resistance`).
- **Hibridación tecnológica ([`lines 369-416`](../../core/multi_society_engine.py#L369-L416)):** cuando dos sociedades abiertas ($\text{openness} \ge 0{,}55$) mantienen buena diplomacia ($\ge 0{,}25$) y baja barrera ($\le 0{,}50$) con especializaciones complementarias (`spec_a ≠ spec_b`), sintetizan una **tecnología híbrida nueva** (`hybrid_<spec_a>__<spec_b>`), elevan su `innovation_index` (`+0,40`), registran un evento `innovation` (`certainty = 0,92`) y generan una **nueva práctica cultural emergente** (`Encuentro de Saberes ...`) en `GenerationalContinuityEngine`.
- **Avance asíncrono de época ([`lines 419-436`](../../core/multi_society_engine.py#L419-L436)):** cada sociedad asciende de forma independiente en `ERA_STAGE_ORDER` cuando cumple simultáneamente `innovation_index ≥ 1,6`, `wealth ≥ 800`, `openness ≥ 0,55` y `≥ 2` tecnologías conocidas.
- **Comercio vivo, regalías, embargos y diáspora por colapso:** [`execute_inter_society_trade()`](../../core/multi_society_engine.py#L498-L595) permite importar especialidades vecinas directamente a `CityResourceMarket` (*Lingote Templado de Cumbres Altas*, *Compuerta y Grano Selecto del Valle*, *Cartografía y Conservas de la Bruma*), exportar tecnologías locales generando regalías o activar embargos; mientras que si una sociedad cae a `wealth ≤ 20` o `population ≤ 12` (`status = "collapsed"`), sus especialistas supervivientes emigran automáticamente (`migrate_specialist()`) hacia una sociedad vecina abierta portando su tecnología.

### 5.2. Resultados Empíricos Reales tras 300 Años (`CS-05`, Año `1500`)

La **Figura 4** y el diagrama relacional siguiente muestran el estado exacto alcanzado por las tres sociedades en [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) (`CS-05_300_years_and_twins.primary_world.multi_society_overview`):

![Ecosistema Multi-Sociedad Real tras 300 Años — Desfase Asíncrono e Hibridación](images/v2_04_fig03_ecosistema_multisociedad_y_desfase.svg)

*Figura 4. Panel A: grafo real de intercambio, hibridación y resistencia cultural al año `1500` (`CS-05`). Panel B: brecha socioeconómica acumulada en 3 siglos entre sociedades abiertas (`future_2500`) y sociedad aislada (`aethelgard_medieval`). Panel C: matriz de requisitos dinámicos por distancia evolutiva en `EraTransitionEvaluator`.*

```mermaid
graph LR
    FA["Confederación Forja Alta<br/>Época: future_2500 · Pob: 416<br/>Riqueza: 16 978 · Innov: 40.0"]
    VF["Liga Valle Fluvial<br/>Época: future_2500 · Pob: 1 378<br/>Riqueza: 17 382 · Innov: 34.0"]
    IB["Enclave Isla de la Bruma<br/>Época: aethelgard_medieval (LAG -2)<br/>Pob: 306 · Riqueza: 8 048 · Innov: 12.0"]

    FA <-->|"Alianza dipl=+0.65 · barrera=0.20<br/>vol=897.5 · drive=0.54<br/>HIBRIDAN hybrid_irrigacion__metalurgia"| VF
    VF -.->|"dipl=+0.15 · barrera=0.72 · vol=495.5<br/>drive=0.04 -> 3 TECHS RECHAZADAS"| IB
    FA x--x|"Ruta cerrada · dipl=-0.10 · barrera=0.88<br/>vol=2.0 (embargo de facto)"| IB
```

| Sociedad (`society_id`) | Época Inicial → Final (`1500`) | Apertura (`openness`) | Población (`1200 → 1500`) | Riqueza (`1200 → 1500`) | `innovation_index` | Tecnologías Conocidas (`Rechazadas`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`soc_forja_alta`** | `medieval` → **`future_2500`** | `0,72` | `95` → **`416`** | `640` → **`16 978`** | **`40,0`** | `forja_alta_presion`, `canales_hidraulicos`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** (`0` rechaz.) |
| **`soc_valle_fluvial`** | `medieval` → **`future_2500`** | `0,78` | `140` → **`1 378`** | `720` → **`17 382`** | **`34,0`** | `canales_hidraulicos`, `forja_alta_presion`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** (`0` rechaz.) |
| **`soc_isla_bruma`** | `medieval` → **`aethelgard_medieval`** | **`0,22`** | `55` → **`306`** | `310` → **`8 048`** | `12,0` | `navegacion_estelar_local` (**`3` rechazadas:** `canales`, `forja`, `híbrida`) |

El resultado valida empíricamente una hipótesis central de la historia económica comparada [3, 5]: bajo exactamente las mismas reglas universales, **el aislamiento cultural (`openness = 0,22`) y las barreras epistémicas (`0,72–0,88`) bastan para generar un desfase civilizatorio de dos épocas completas**, una brecha de riqueza de **`2,16×`** (`17 382` vs. `8 048`) y una brecha poblacional de **`4,50×`** (`1 378` vs. `306`), preservando al mismo tiempo la identidad y autonomía técnica local del enclave insular (*navegación estelar*).

---

## 6. Límites Conocidos y Conexión con la Serie v2

1. **Resolución macro vs. micro en sociedades vecinas:** mientras el mundo protagonista (`Aethelgard`) simula sus `205–260` NPCs individuales con genealogías, córtex 6-modal y herencias en 7 capas, las sociedades vecinas dentro de `MultiSocietyEngine` evolucionan en un plano meso-macro altamente eficiente (`O(S²)` por pulso) que se acopla al mercado y a la historia del mundo principal. Cualquier sociedad vecina puede, no obstante, promoverse a mundo protagonista completo cargando su paquete `worlds/soc_*/` vía `POST /api/v2/world/reset` o `--world soc_forja_alta`.
2. **Umbral determinista de avance en sociedades vecinas:** en `MultiSocietyEngine`, la transición de época vecina utiliza un criterio compacto (`innovation_index ≥ 1,6`, `wealth ≥ 800`, `openness ≥ 0,55`, `≥ 2` techs) que aceleró el paso de `Forja Alta` y `Valle Fluvial` a `future_2500` dentro de los primeros `50` años comprimidos; calibrar la pendiente de `innovation_index` por escala de década permitirá afinar transiciones más escalonadas (`medieval → 2026 → 2500`) a lo largo de varios siglos.
3. **Puente hacia `V2-05` y `V2-06`:**
   - En **[V2-05](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** diseccionamos el **Historiador del Mundo (§16)**, que sintetiza todo este tapiz secular (`3 100` eventos, `1 900` archivados, `3` sociedades, `8` generaciones) en crónicas forenses auditables con `100 %` de *grounding* verificado en vivo (`14/14` con `command-a`).
   - En **[V2-06](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md)** cerramos la serie troncal con las 8 dimensiones PFC §18.1, ingeniería de producción y el post-mortem de seguridad del Bloque 18.

---

## 7. Referencias Bibliográficas, Código Fuente y Datasets

### 7.1. Literatura Científica y Técnica

1. **Braudel, F. (1958).** *Histoire et Sciences sociales : La longue durée.* Annales. Histoire, Sciences Sociales, 13(4), 725–753. https://doi.org/10.3406/ahess.1958.2781
2. **Zeigler, B. P., Muzy, A., & Kofman, E. (2018).** *Theory of Modeling and Simulation: Discrete Event & Iterative System Computational Foundations* (3.ª ed.). Academic Press. https://doi.org/10.1016/C2016-0-03987-6
3. **Diamond, J. (1997).** *Guns, Germs, and Steel: The Fates of Human Societies.* W. W. Norton & Company.
4. **Mokyr, J. (1990).** *The Lever of Riches: Technological Creativity and Economic Progress.* Oxford University Press.
5. **Acemoglu, D., & Robinson, J. A. (2012).** *Why Nations Fail: The Origins of Power, Prosperity, and Poverty.* Crown Business.
6. **Turchin, P., Whitehouse, H., François, P., Slingerland, E., & Collard, M. (2012).** *A Historical Database of Sociocultural Evolution (Cliodynamics / Seshat).* Cliodynamics, 3(2), 271–293. https://doi.org/10.21237/C7clio3215770
7. **Turchin, P., Currie, T. E., Whitehouse, H., et al. (2018).** *Quantitative Historical Analysis Uncovers a Single Dimension of Complexity That Structures Global Variation in Human Social Organization.* PNAS, 115(2), E144–E151. https://doi.org/10.1073/pnas.1708800115
8. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5.ª ed.). Free Press.
9. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up.* MIT Press.
10. **Schelling, T. C. (1978).** *Micromotives and Macrobehavior.* W. W. Norton & Company.
11. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves.* Free Press.
12. **Ostrom, E. (1990).** *Governing the Commons: The Evolution of Institutions for Collective Action.* Cambridge University Press. https://doi.org/10.1017/CBO9780511807763
13. **North, D. C. (1990).** *Institutions, Institutional Change and Economic Performance.* Cambridge University Press.
14. **Grimm, V., Railsback, S. F., Vincenot, C. E., et al. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models.* JASSS, 23(2), 7. https://doi.org/10.18564/jasss.4259
15. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
16. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691
17. **Weinan, E. (2011).** *Principles of Multiscale Modeling.* Cambridge University Press. https://doi.org/10.1017/CBO9780511977329
18. **Boyd, R., & Richerson, P. J. (1985).** *Culture and the Evolutionary Process.* University of Chicago Press.

### 7.2. Trazabilidad Directa al Código Fuente, Paquetes, Tests y Datasets

- **Motor Multiescala y Evaluador No Determinista:** [`core/multiscale_engine.py`](../../core/multiscale_engine.py) (`TIME_SCALES_TICKS`, `CompressionIntervalLog`, `EraTransitionEvaluator._requirements_for_transition`, `evaluate_transition_readiness`, `enact_or_defer_transition`, `deliberate_era_transition_autonomously`, `MultiscaleSimulationEngine.advance_compressed`).
- **Motor Multi-Sociedad:** [`core/multi_society_engine.py`](../../core/multi_society_engine.py) (`ERA_STAGE_ORDER`, `SocietyProfile`, `InterSocietyRelation`, `MultiSocietyEngine`, `migrate_specialist`, `step_inter_society_cycle`, `execute_inter_society_trade`, `_inject_inter_society_imports`).
- **Paquetes Territoriales de las 3 Sociedades Vecinas:** [`worlds/soc_forja_alta/manifest.json`](../../worlds/soc_forja_alta/manifest.json), [`worlds/soc_valle_fluvial/manifest.json`](../../worlds/soc_valle_fluvial/manifest.json), [`worlds/soc_isla_bruma/manifest.json`](../../worlds/soc_isla_bruma/manifest.json).
- **Rutas API REST y Comparador de Semillas:** [`core/api_routes.py`](../../core/api_routes.py) (`GET /api/v2/multiscale`, `/api/v2/societies`, `/api/v2/compare_seeds`, `POST /api/v2/multiscale/advance`, `/api/v2/societies/step`, `/api/v2/societies/trade`) y [`core/services/era_world_service.py`](../../core/services/era_world_service.py) (`compare_civilization_seeds`).
- **Baterías Experimentales y Dataset Empírico Oficial:** [`experiments/v2_aethelgard_longitudinal.py`](../../experiments/v2_aethelgard_longitudinal.py) (`run_cs02_1_year`, `run_cs05_300_years_and_twins`) · [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json).
- **Suites de Tests Automatizados:** [`tests/test_bloque4_multiscale_rules.py`](../../tests/test_bloque4_multiscale_rules.py), [`tests/test_bloque8_v2_product_leap.py`](../../tests/test_bloque8_v2_product_leap.py), [`tests/test_bloque13_pfc_complete.py`](../../tests/test_bloque13_pfc_complete.py), [`tests/test_bloque16_pfc_100_closure.py`](../../tests/test_bloque16_pfc_100_closure.py).
- **Artículos relacionados:** [Artículo V2-01 — Motor Universal Multiépoca](01_motor_multiepoca_y_topologia_declarativa.md) · [Artículo V2-02 — Historia Causal y Continuidad](02_historia_causal_percepciones_y_continuidad_generacional.md) · [Artículo V2-03 — Ciencia Autónoma y Sandbox DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [Artículo V2-05 — El Historiador del Mundo (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md).

---

[⬅️ V2-03: Ciencia Autónoma y Sandbox DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [🏠 Índice Serie V2](README.md) · [▶️ V2-05: El Historiador del Mundo (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [⏳ Estudios Longitudinales](estudios_longitudinales/README.md) · [📚 README Principal](../../README.md)
