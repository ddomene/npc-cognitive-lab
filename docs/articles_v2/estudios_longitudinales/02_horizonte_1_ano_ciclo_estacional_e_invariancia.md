# CS-02 · Horizonte 1 Año — Ciclo Estacional Completo e Invariancia Multiescala

> **Subserie de Casos de Estudio Longitudinales sobre Aethelgard v2 (`CS-02` de `05`)**  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](../en/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [🇫🇷 Français](../fr/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [🇩🇪 Deutsch](../de/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md)  
> **Horizonte:** `1 Año Solar` (`365 días` · `35.040` ticks · `Año 1200 → 1201 d. C.`) · **Estado:** ✅ Publicado · **Semilla:** `seed = 2026`  
> **Dataset oficial:** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`CS-02_1_year`, `rhythm_invariance_test.invariance_ok = true`, `160,85 ms` totales)

[⬅️ CS-01: Horizonte 90 Días (V2 vs. V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🏠 Índice Estudios Longitudinales](README.md) · [▶️ CS-03: Horizonte 25 Años (1 Generación)](03_horizonte_25_anos_primera_generacion_y_herencia.md) · [📚 Índice Serie V2](../README.md) · [🏠 README Principal](../../../README.md)

---

![Portada CS-02: Astrolabio Estacional M1-M12 e Invariancia de Ritmo Temporal 53xweek == 13xmonth == 1xyear](images/cs_02_portada_horizonte_1_ano_invariancia.svg)
*Portada CS-02: Astrolabio estacional de los 12 meses del primer año solar de Aethelgard (izquierda, mostrando los pulsos mensuales de crisis climáticas, la calma estival `M7–M9` y el pulso anual de cierre en `M12`) y convergencia exacta de los tres relojes de invariancia `53×week`, `13×month` y `1×year` hacia un estado demográfico bit-idéntico en el Año `1201` (derecha).*

---

## Resumen Ejecutivo

Mientras `CS-01` (`90 días`) validó la equivalencia y superioridad directa de V2 sobre V1 a resolución micro-diaria, saltar sin red de seguridad desde `90` días hasta `25`, `125` o `300` años implicaría un riesgo metodológico fatal en modelado multiescala: **la deriva por discretización temporal**. Si avanzar un mundo semana a semana produce una demografía distinta que avanzarlo mes a mes o año a año, cualquier conclusión histórica multicentenaria sería un artefacto del tamaño de paso y no una propiedad emergente de la sociedad (Zeigler et al., 2018; Weinan, 2011).

El caso de estudio **`CS-02` (`1 Año` = `365 días` = `35.040` ticks)** cierra ese eslabón mediante dos experimentos complementarios completamente orgánicos (sin intervenciones ni crisis forzadas) ejecutados en **`160,85 ms`** totales (`seed = 2026`):

1. **Ciclo estacional mensual completo (`M0 → M12`):** `12` pasos `month` (`30` días c/u) más `5` pasos `day` completan los `365` días solares exactos (`Año 1200 → 1201`) en **`18,27 ms` de compresión pura (`18,31 ms/año`, `0` agentes hidratados en RAM)**, proyectando apenas `457,75 ms` para una generación completa de `25` años. El año exhibe una estacionalidad climática orgánica clara (`8` shocks de rutas en invierno/primavera/otoño frente a **`0` crisis durante la calma estival `M7–M9`**) y culmina en `M12` (`T-35040`) con el primer matrimonio orgánico (`11 → 12`) y el primer nacimiento (`205 → 206`).
2. **Prueba controlada de invariancia de ritmo temporal (PFC §15.4):** tres mundos frescos idénticos avanzados mediante **`53×week`** (`35.616` ticks, `32,30 ms`), **`13×month`** (`37.440` ticks, `34,28 ms`) y **`1×year`** (`35.040` ticks, `34,34 ms`) convergen a un resultado **bit-idéntico** (`calendar_year_end = 1201`, `annual_pulse_counter = 1`, `population_end = 206`, `births = 1`, `deaths = 0`, `marriages = 0`, dispersión relativa de latencia `6,32 %` (`< 6,4 %`)), verificando `invariance_ok = true`.
3. **Honestidad estructural sin guionización:** los `11` eventos registrados en `M0..M12` (`4` tipos, `7` fuentes heterogéneas, `100 %` `hecho_confirmado`) carecen deliberadamente de aristas causales artificiales (`causal_edges = 0`), monumentos forzados (`0`) o saltos tecnológicos prematuros (`0`), manteniendo `0` contradicciones biográficas y `grounding_score = 1.0000` (`11/11` citas verificadas).

---

## 1. El Problema de la Discretización Temporal y el Acumulador Persistente (§15.4)

En simuladores de eventos discretos con múltiples escalas temporales (*Discrete Event System Specification*, DEVS; Zeigler et al., 2018), el fallo más frecuente al combinar pasos pequeños (`week`, `month`) con procesos macro-biológicos anuales (envejecimiento, natalidad, mortalidad, transmisión generacional) adopta dos formas opuestas:

- **Error por truncado (sub-muestreo):** si el motor calcula `full_years = total_ticks // ticks_per_year` de forma *sin memoria* en cada llamada, avanzar `53` veces `1 week` o `12` veces `1 month` (`360` días) evalúa `0` años completos en cada invocación: el mundo avanza en el calendario sin envejecer ni disparar jamás un pulso biológico, acumulando además `5` días perdidos por año (`15` años de deriva cada `3` siglos).
- **Error por sobre-muestreo:** si, para evitar el truncado, se ejecuta el pulso biológico en cada paso sub-anual sin escalar ni acumular, la mortalidad y fertilidad anual se disparan `12×` o `52×`, provocando extinción instantánea o explosión exponencial.

La arquitectura de [`MultiscaleSimulationEngine.advance_compressed()`](../../../core/multiscale_engine.py#L602-L621) resuelve ambas patologías mediante el acumulador entero persistente **`_pending_annual_ticks`** (serializado también en SQLite para preservar continuidad entre guardados). Sea $T_{\text{year}} = \text{days\_per\_year} \times \text{ticks\_per\_day}$ (en Aethelgard, $365 \times 96 = 35.040$ ticks) y $\Delta_{\text{scale}}$ la duración dinámica del paso solicitado:

$$
T_{\text{eff}} = P_{\text{prev}} + \text{steps} \cdot \Delta_{\text{scale}}, \qquad
Y_{\text{full}} = \left\lfloor \frac{T_{\text{eff}}}{T_{\text{year}}} \right\rfloor, \qquad
P_{\text{new}} = T_{\text{eff}} \bmod T_{\text{year}}
$$

```mermaid
flowchart TD
    IN["advance_compressed(steps, scale, seed)<br/>total_ticks = steps × dynamic_scales[scale]"] --> ACC["T_eff = _pending_annual_ticks + total_ticks<br/>full_years = T_eff // ticks_per_year<br/>new_pending = T_eff % ticks_per_year"]
    ACC --> CHK{"¿full_years >= 1 ?"}
    CHK -- "No (avance sub-anual M1..M11)" --> SUB["Avanza chronos.tick += total_ticks<br/>Evalúa clima/rutas/mercado del periodo<br/>Guarda _pending_annual_ticks = new_pending"]
    CHK -- "Sí (cruza frontera solar 35.040t)" --> LOOP["Bucle y_idx = 0 .. full_years - 1:<br/>_annual_pulse_counter += 1<br/>_run_annual_macro_pulse(rng, pulse_year_idx)"]
    LOOP --> REM["Avanza rem_ticks restantes (new_pending)<br/>Persiste _pending_annual_ticks = new_pending<br/>Registra CompressionIntervalLog"]
```

Este diseño desacopla por completo la **cadencia de observación del investigador** (`week`, `month`, `year`) de la **frecuencia física de los pulsos biológicos** (`1` pulso exacto por cada `35.040` ticks acumulados), preservando la aritmética modular entera sin errores de coma flotante.

---

## 2. Anatomía del Ciclo Estacional Completo (`M0 → M12`, Año `1200 → 1201`)

Para observar cómo evoluciona Aethelgard durante un año solar íntegro sin forzar ninguna crisis legislativa ni pulso científico manual, `run_cs02_1_year()` ([`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py#L670-L736)) avanza `12` pasos `month` (`12 × 2.880 = 34.560` ticks = `360` días) seguidos de `5` pasos `day` (`480` ticks = `5` días), totalizando exactamente **`35.040` ticks (`365` días)**.

![Fig. 1: Ciclo Estacional Mensual M0 → M12 y Estabilización de Coste de Compresión](images/cs_02_fig01_ciclo_mensual_m0_m12_y_estacionalidad.svg)
*Figura 1: Panel A: trayectoria acumulada de eventos (`0 → 11`) y pulsos mensuales (`Δ`), evidenciando los episodios climáticos de invierno/primavera/otoño, la calma estival completa en `M7–M9` (`0` crisis) y el salto demográfico al cruzar `35.040` ticks en `M12`. Panel B: convergencia del coste computacional `avg_ms_per_year` hasta estabilizarse en `18,31 ms/año`.*

### 2.1 Serie Mensual Completa (`M0 → M12`) de `CS-02_1_year.timeline`

| Mes | Tick | Año | Población | Nac. / Fall. | Matrimonios | Eventos acum. (`Δ`) | Tipos / Fuentes | Coste medio (`ms/año`) | Fase estacional / Hito observado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`M0`** | `0` | `1200` | `205` | `0` / `0` | `11` | `0` (`—`) | `0` / `0` | `0,00` | Línea base `T = 0` (`CS-00`) |
| **`M1`** | `2.880` | `1200` | `205` | `0` / `0` | `11` | `1` (`+1`) | `1` / `2` | `16,22` | Invierno · Primer corte climático en rutas |
| **`M2`** | `5.760` | `1200` | `205` | `0` / `0` | `11` | `2` (`+1`) | `1` / `2` | `16,71` | Invierno · Segundo corte climático en mercado |
| **`M3`** | `8.640` | `1200` | `205` | `0` / `0` | `11` | `2` (`0`) | `1` / `2` | `23,17` | Transición invierno→primavera (pico transitorio ms/a) |
| **`M4`** | `11.520` | `1200` | `205` | `0` / `0` | `11` | `3` (`+1`) | `1` / `2` | `22,93` | Primavera · Tercer episodio de escasez logística |
| **`M5`** | `14.400` | `1200` | `205` | `0` / `0` | `11` | `4` (`+1`) | `1` / `2` | `21,51` | Primavera · Cuarto episodio climático |
| **`M6`** | `17.280` | `1200` | `205` | `0` / `0` | `11` | `5` (`+1`) | `1` / `2` | `20,41` | Fin de primavera · Quinto episodio climático |
| **`M7`** | `20.160` | `1200` | `205` | `0` / `0` | `11` | `5` (`0`) | `1` / `2` | `19,29` | **Verano · Calma estival (`0` cortes de suministro)** |
| **`M8`** | `23.040` | `1200` | `205` | `0` / `0` | `11` | `5` (`0`) | `1` / `2` | `18,35` | **Verano · Calma estival (`0` cortes de suministro)** |
| **`M9`** | `25.920` | `1200` | `205` | `0` / `0` | `11` | `5` (`0`) | `1` / `2` | `17,68` | **Verano · Calma estival (`0` cortes de suministro)** |
| **`M10`** | `28.800` | `1200` | `205` | `0` / `0` | `11` | `6` (`+1`) | `1` / `2` | `17,23` | Otoño · Reanudación de temporales en rutas |
| **`M11`** | `31.680` | `1200` | `205` | `0` / `0` | `11` | `7` (`+1`) | `1` / `2` | `16,94` | Otoño tardío · Séptimo corte climático |
| **`M12`** | **`35.040`** | **`1201`** | **`206`** | **`+1` / `0`** | **`12`** | **`11` (`+4`)** | **`4` / `7`** | **`18,31`** | **Cierre solar (`+5d`): boda + nacimiento + censo anual** |

Tres propiedades clave destacan en esta serie mensual:

1. **Modulación estacional auténtica:** durante los once primeros meses (`M1–M11`), los únicos acontecimientos registrados provienen de los pares fuente `["market_ledger", "climate_observation"]` (cortes de rutas hacia `bosque`, `cantera` o `costa`), concentrándose en estaciones húmedas/invernales (`M1–M2`, `M4–M6`, `M10–M12`) con un trimestre completo de estabilidad estival (`M7–M9`).
2. **Transición atómica de Año Nuevo (`T = 35.040`):** al añadir los últimos `5` días solares en `M12`, `_pending_annual_ticks` cruza `35.040` exactamente una vez, disparando el pulso demográfico anual: la alianza matrimonial entre **Leoncio (`Familia Sterling`)** y **Tressa (`Comunidad El Roble`)** (certeza `97 %`, fuentes `civil_registry` + `witness_testimony`), el nacimiento de **Aarón** en la **`Familia Lindqvist`** (descendiente de `Mira` y `Torcuato`, certeza `98 %`, fuentes `civil_registry` + `family_memory`), y el registro `demographic_shift` (certeza `95 %`, fuentes `demographic_census` + `simulator_state`), elevando los tipos de evento de `1 → 4` y las fuentes heterogéneas de `2 → 7`.
3. **Presupuesto de cómputo en modo comprimido (`hydrated_agents_count = 0`):** al operar sobre registros demográficos y económicos ligeros sin hidratar córtex completos de `205` NPCs (`_in_compressed_mode = True`), el año entero consume únicamente **`18,27 ms`** de compresión (`18,31 ms/año`), frente a los `79,59 s` que requería V1 para apenas un cuarto de año (`90` días) — una aceleración efectiva superior a **`17.000×`** en modo macro comprimido.

---

## 3. Prueba Controlada de Invariancia de Ritmo Temporal (PFC §15.4)

La contribución metodológica más exigente de `CS-02` es `rhythm_invariance_test`: demostrar experimentalmente que el destino demográfico de una civilización **no depende de si el investigador elige avanzar con granularidad semanal, mensual o anual**.

![Fig. 2: Prueba Controlada de Invariancia de Ritmo Temporal (53xweek vs 13xmonth vs 1xyear)](images/cs_02_fig02_prueba_invariancia_ritmo_temporal.svg)
*Figura 2: Panel A: tiempos de ejecución prácticamente idénticos (`32,30–34,34 ms`, dispersión relativa `6,32 %` / `< 6,4 %`) en las tres ramas de prueba, junto a la explicación de los dos errores clásicos que elimina `_pending_annual_ticks`. Panel B: matriz de convergencia bit-idéntica en las siete variables de estado.*

```mermaid
sequenceDiagram
    autonumber
    participant A as Rama A · 53×week (seed=2026)
    participant B as Rama B · 13×month (seed=2026)
    participant C as Rama C · 1×year (seed=2026)
    participant Acc as Acumulador _pending_annual_ticks

    A->>Acc: 53 × 672 = 35.616 ticks → full_years = 1, resto = 576t
    B->>Acc: 13 × 2.880 = 37.440 ticks → full_years = 1, resto = 2.400t
    C->>Acc: 1 × 35.040 = 35.040 ticks → full_years = 1, resto = 0t
    Note over A,C: Las 3 ramas invocan _run_annual_macro_pulse(pulse_year_idx=1, rng=Random(2026))
    Acc-->>A: Año 1201 · pop=206 · +1 nac. · 0 fall. · 32,30 ms
    Acc-->>B: Año 1201 · pop=206 · +1 nac. · 0 fall. · 34,28 ms
    Acc-->>C: Año 1201 · pop=206 · +1 nac. · 0 fall. · 34,34 ms
```

| Variable auditada (`seed = 2026`) | Rama A (`53×week`) | Rama B (`13×month`) | Rama C (`1×year`) | Convergencia |
|---|---:|---:|---:|---|
| **Ticks totales avanzados** | `35.616` (`+576t` resto) | `37.440` (`+2.400t` resto) | `35.040` (`0t` resto) | Resto preservado en acumulador |
| **Año calendario final (`calendar_year_end`)** | **`1201`** | **`1201`** | **`1201`** | ✅ **Idéntico (`100 %`)** |
| **Pulsos anuales ejecutados (`annual_pulse_counter`)** | **`1`** | **`1`** | **`1`** | ✅ **Idéntico (`100 %`)** |
| **Población final (`population_end`)** | **`206`** | **`206`** | **`206`** | ✅ **Idéntico (`100 %`)** |
| **Nacimientos (`births_count`)** | **`1`** | **`1`** | **`1`** | ✅ **Idéntico (`100 %`)** |
| **Fallecimientos (`deaths_count`)** | **`0`** | **`0`** | **`0`** | ✅ **Idéntico (`100 %`)** |
| **Matrimonios en el pulso (`marriages_count`)** | **`0`** | **`0`** | **`0`** | ✅ **Idéntico (`100 %`)** |
| **Tecnologías emergentes (`technologies_count`)** | **`0`** | **`0`** | **`0`** | ✅ **Idéntico (`100 %`)** |
| **Tiempo de reloj (`elapsed_ms`)** | **`32,30 ms`** | **`34,28 ms`** | **`34,34 ms`** | ✅ **$\Delta = 6{,}32\,\%$ ($O(1)$/año)** |

**Nota de determinismo fino sobre matrimonios (`1` en `M12` vs. `0` en la prueba de invariancia):** la comparación revela un detalle elegante de trazabilidad de semillas. En la serie mensual `M0..M12`, el paso de cierre `5×day` recibió `seed = 2026 + 365 = 2391` (generando la boda `Leoncio–Tressa`), mientras que las tres ramas de `rhythm_invariance_test` recibieron exactamente la misma semilla `seed = 2026` —y las tres reprodujeron bit a bit el mismo resultado (`0` bodas, `1` nacimiento, `206` NPCs). Esto demuestra que la variabilidad depende exclusivamente de la semilla explícita y nunca del tamaño del paso temporal.

---

## 4. Perfil PFC §18.1 al Año 1 y Lectura Honesta de los Ceros Orgánicos

![Fig. 3: Perfil PFC §18.1 en Año 1 y Contraste Honesto CS-01 vs. CS-02 vs. CS-03](images/cs_02_fig03_perfil_pfc_1_ano_y_puente_multiescala.svg)
*Figura 3: Panel A: distribución de los 4 tipos de evento orgánicos, `100 %` de certeza confirmada (`11/11`) e hitos verificados en `M12`. Panel B: contraste honesto entre el diseño con pruebas dirigidas de `CS-01`, el año puramente orgánico de `CS-02` y el despegue generacional de `CS-03` (`25` años).*

```mermaid
graph LR
    CS1["CS-01 (90 días)<br/>Pruebas dirigidas §18.2<br/>20 ev · 6 aristas · 2 techs"] --> CS2["CS-02 (1 año orgánico)<br/>Cero intervenciones forzadas<br/>11 ev raíz · 0 aristas falsas · 100% invariancia"]
    CS2 --> CS3["CS-03 (25 años · 1 Gen)<br/>Despegue orgánico validado<br/>173 ev · 60 aristas · 47 legados · 6 techs"]
```

Un punto crucial de honestidad científica en `CS-02` consiste en explicar **cuatro observaciones reales** del reporte en lugar de maquillarlas:

1. **Por qué `causal_edges = 0` en `CS-02`:** sin una sesión parlamentaria forzada como la de `CS-01` (`D15`), las crisis de suministro por tormentas, una boda entre dos familias y un nacimiento en otro linaje son acontecimientos independientes. Que el motor registre `0` aristas causales demuestra que **`WorldHistory` nunca inventa falsas conexiones causales por mera proximidad temporal**.
2. **Por qué `technologies_count = 0` al concluir el Año `1`:** en el modo de compresión anual orgánica (`_run_annual_macro_pulse`), la ciencia autónoma acumula observaciones y ensayos sobre ciclos plurianuales para evitar una inflación irrealista de inventos en el primer año. Como veremos en `CS-03`, los primeros materiales y tecnologías emergentes cristalizan orgánicamente a partir de los años `2–3` (`6` tecnologías y `5` materiales en `25` años).
3. **Por qué `monuments_count = 0` y `legacies_processed = 0`:** con una cohorte inicial joven-adulta (media `38,04` años y solo `10` ciudadanos $\ge 60$ años en `T = 0`), el primer año transcurre con `0` fallecimientos y sin hitos generacionales conmemorativos todavía.
4. **Acoplamiento residual del RNG global en `chronos.biome_weathers`:** una auditoría de reproducción aislada reveló que, mientras el pulso demográfico de `MultiscaleSimulationEngine` usa su instancia aislada `random.Random(eff_seed)` (100 % bit-idéntico siempre), los sorteos climáticos de `chronos.biome_weathers` aún leen el generador global `random` de Python. Encapsular un `random.Random` dedicado dentro de `ChronosWeather` constituye una mejora de determinismo puro identificada gracias a este estudio longitudinal.

---

## 5. Trazabilidad Directa al Código Fuente y Tests

- **Script experimental `CS-02`:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py#L670-L736) (`run_cs02_1_year`).
- **Motor multiescala y acumulador persistente:** [`core/multiscale_engine.py`](../../../core/multiscale_engine.py#L560-L705) (`_pending_annual_ticks`, `_annual_pulse_counter`, `advance_compressed`, `_run_annual_macro_pulse`).
- **Dataset empírico oficial (`CS-02_1_year`):** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Tests automatizados de multiescala e invariancia temporal:** [`tests/test_bloque4_multiscale_rules.py`](../../../tests/test_bloque4_multiscale_rules.py) · [`tests/test_bloque16_pfc_100_closure.py`](../../../tests/test_bloque16_pfc_100_closure.py).

---

## 6. Referencias Científicas

1. **Zeigler, B. P., Muzy, A., & Kofman, E. (2018).** *Theory of Modeling and Simulation: Discrete Event & Iterative System Computational Foundations* (3rd ed., marco formal DEVS). Academic Press. [https://doi.org/10.1016/C2016-0-03987-6](https://doi.org/10.1016/C2016-0-03987-6)
2. **Weinan, E. (2011).** *Principles of Multiscale Modeling*. Cambridge University Press. [https://doi.org/10.1017/CBO9780511977329](https://doi.org/10.1017/CBO9780511977329)
3. **Fujimoto, R. M. (2000).** *Parallel and Distribution Simulation Systems* (Consistencia temporal y sincronización de relojes discretos). Wiley-Interscience.
4. **Banks, J., Carson, J. S., Nelson, B. L., & Nicol, D. M. (2010).** *Discrete-Event System Simulation* (5th ed.). Pearson.
5. **Hairer, E., Lubich, C., & Wanner, G. (2006).** *Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations* (Conservación de invariantes ante variación del tamaño de paso). Springer. [https://doi.org/10.1007/3-540-30666-8](https://doi.org/10.1007/3-540-30666-8)
6. **Grimm, V., et al. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models: A Second Update*. JASSS, 23(2), 7. [https://doi.org/10.18564/jasss.4259](https://doi.org/10.18564/jasss.4259)
7. **Sargent, R. G. (2013).** *Verification and Validation of Simulation Models*. Journal of Simulation, 7(1), 12–24. [https://doi.org/10.1057/jos.2012.20](https://doi.org/10.1057/jos.2012.20)
8. **L'Ecuyer, P. (2012).** *Random Number Generation* (Aislamiento de flujos PRNG para reproducibilidad entre ramas). Springer Handbook of Computational Statistics, 35–71. [https://doi.org/10.1007/978-3-642-21551-3_3](https://doi.org/10.1007/978-3-642-21551-3_3)
9. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up*. MIT Press. [https://doi.org/10.7551/mitpress/3374.001.0001](https://doi.org/10.7551/mitpress/3374.001.0001)
10. **Railsback, S. F., & Grimm, V. (2019).** *Agent-Based and Individual-Based Modeling: A Practical Introduction* (2nd ed.). Princeton University Press.
11. **Turchin, P. (2018).** *Historical Dynamics: Why States Rise and Fall*. Princeton University Press.
12. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (Distinción entre concurrencia estadística y arista causal). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
13. **Law, A. M. (2015).** *Simulation Modeling and Analysis* (5th ed.). McGraw-Hill Education.
14. **Preston, S. H., Heuveline, P., & Guillot, M. (2001).** *Demography: Measuring and Modeling Population Processes* (Tasas anuales de natalidad, nupcialidad y exposición). Blackwell.
15. **Wilensky, U., & Rand, W. (2015).** *An Introduction to Agent-Based Modeling*. MIT Press.
16. **Peng, R. D. (2011).** *Reproducible Research in Computational Science*. Science, 334(6060), 1226–1227. [https://doi.org/10.1126/science.1213847](https://doi.org/10.1126/science.1213847)

---

[⬅️ CS-01: Horizonte 90 Días (V2 vs. V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🏠 Índice Estudios Longitudinales](README.md) · [▶️ CS-03: Horizonte 25 Años (1 Generación)](03_horizonte_25_anos_primera_generacion_y_herencia.md) · [📚 Índice Serie V2](../README.md) · [🏠 README Principal](../../../README.md)
