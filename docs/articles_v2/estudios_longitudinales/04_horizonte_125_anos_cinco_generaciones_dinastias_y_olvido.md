# CS-04 · Horizonte 125 Años (5 Generaciones) — Dinastías, Monumentos con Olvido de Autoría y Redescubrimiento Técnico

> **Subserie de Casos de Estudio Longitudinales sobre Aethelgard v2 (`CS-04` de `05`)**  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](../en/estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [🇫🇷 Français](../fr/estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [🇩🇪 Deutsch](../de/estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)  
> **Horizonte:** `125 Años` (`5 Generaciones` · `4.380.000` ticks · `Año 1200 → 1325 d. C.`) · **Estado:** ✅ Publicado · **Semilla:** `seed = 2026`  
> **Dataset oficial:** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`CS-04_125_years`, `1.242,47 ms` compresión pura = **`9,94 ms/año`**, `48` capítulos causales, `3/3` sondas `command-a`, `0` contradicciones)

[⬅️ CS-03: Horizonte 25 Años (1 Generación)](03_horizonte_25_anos_primera_generacion_y_herencia.md) · [🏠 Índice Estudios Longitudinales](README.md) · [▶️ CS-05: Horizonte 300 Años y Mundos Gemelos](05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · [📚 Índice Serie V2](../README.md) · [🏠 README Principal](../../../README.md)

---

![Portada CS-04: Dinastía Thorne en 8 Generaciones y Umbral de Olvido Monumental de 50 Años](images/cs_04_portada_125_anos_cinco_generaciones.svg)
*Portada CS-04: A la izquierda, árbol genealógico real de la `Familia Thorne` desde sus fundadores (`Ronald & Remedios ✝`) hasta `44` descendientes vivos en el Año `1325` (`8` niveles de profundidad, `179` eventos verificados); a la derecha, los `6` monumentos erigidos entre `1200` y `1325` trazando con nitidez la frontera empírica de olvido de autoría (~`50` años / `2` generaciones).*

---

## Resumen Ejecutivo

Si `25` años (`CS-03`) bastan para observar el primer relevo generacional, se requiere al menos **un siglo y cuarto (`125` años / `5` generaciones)** para que ningún ciudadano vivo haya conocido personalmente a los fundadores —el umbral exacto en que la *memoria comunicativa* oral cede paso a la *memoria cultural* institucional y monumental (Assmann, 2008; Halbwachs, 1950).

El caso de estudio **`CS-04`** simula `5` intervalos de `25` años (`4.380.000` ticks, `1200 → 1325 d. C.`) en apenas **`1.242,47 ms` de compresión pura (`9,94 ms/año`, récord de rendimiento de toda la serie)** más `17,24 s` de validación en vivo con `command-a`. Los hallazgos empíricos más profundos son:

1. **Curva demográfica en V y resiliencia autónoma:** la población atraviesa un severo cuello de botella generacional en `G2` (`1250`, cayendo de `213 → 126` tras `136` fallecimientos en `25` años), pero se recupera orgánicamente mediante el rebote de alianzas matrimoniales (`24 → 57`) hasta cerrar en **`218` habitantes (`+6,3 %` sobre `T = 0`)**, acumulando **`+326` nacimientos, `313` legados (`zero_auto_cloned_skills = true`), `97` variaciones vocacionales, `199` hitos biográficos, `37` documentos y `0` contradicciones biográficas**.
2. **Ciclo completo de Invención → Pérdida → Redescubrimiento orgánico y destrucción creativa:** la *Prensa Hidráulica de Oakhaven* (validada en `G0`, `1200`) se pierde por incendio de taller en `G2` (`1250`, `knowledge_loss`) y es **redescubierta orgánicamente en `G3` (`1275`, `rediscovery`)** —veinticinco años antes del mecanismo de respaldo previsto en `G4`—. El árbol tecnológico alcanza **`38` tecnologías** (`31` materiales emergentes, `37` productos de mercado, **`7` tecnologías desplazadas por obsolescencia**) llegando en `1323` a un *Horno de Inducción Eléctrica de Cerámica Ultrarrefractaria (Gen 4) v3* a **`1.650 °C`** (`[evt_4309920_1130]`).
3. **Frontera empírica de olvido monumental (~`50` años) y deriva cultural:** de los `6` monumentos erigidos (`1200–1325`), los **`4` con antigüedad $\ge 50$ años pierden la memoria viva de su autor (`66,7 %` olvidados)**, mientras los `2` más recientes (`1300` y `1325`) conservan autoría conocida. Las prácticas culturales pasan de `2` a **`7` activas** (`+6` emergentes, **`1` práctica extinta** y **`23` reinterpretaciones**), junto a `5` relatos familiares enfrentados y `78` eventos con percepciones divergentes, marcando el **récord de diversidad de toda la serie con `17` tipos de evento distintos**.
4. **Árbol dinástico real de `8` niveles (`Familia Thorne`) y compresión editorial `12,94×`:** el Historiador agrupa `1.153` eventos (`582` aristas causales, `0` rotas) en **`48` capítulos causales** (`501` citas, `grounding = 1.00`). En vivo con `command-a`, `Ernesto 28` (`Familia Thorne`, `TTR = 0,7656`) recuerda el monumento de `1300` y la dilución histórica de su linaje, mientras la crónica global de `125` años comprime `91.746 → 1.332` caracteres (`-98,5 %`) multiplicando la riqueza léxica **`12,94×`** (`0,0406 → 0,5254`, `11` citas, `grounding = 1.0000`).

---

## 1. Curva Demográfica en V y Escalado Causal en Cinco Generaciones (`G0 → G5`)

![Fig. 1: Curva Demográfica en V (G0 → G5) y Escalado Causal/Vocacional a 125 Años](images/cs_04_fig01_curva_demografica_v_y_evolucion_5_generaciones.svg)
*Figura 1: Panel A: oscilación secular orgánica de la población (`205 → 213 → 126 → 156 → 174 → 218`) impulsada por la onda de legados de `G2` (`183` fallecimientos acumulados) y el posterior rebote reproductivo (`+326` nacimientos). Panel B: crecimiento sostenido del grafo causal (`1.153` eventos, `582` aristas, `0` rotas, ratio `45,8 %`) y de la movilidad vocacional (`97` cambios autónomos de oficio).*

### 1.1 Serie Generacional Completa (`G0_1200 → G5_1325`) de `CS-04_125_years.timeline`

| Generación | Tick | Año | Población | Nacidos / Legados | Matrimonios | Eventos (`Aristas`) | Ratio causal | Docs / Var. voc. | Techs / Mats (`Obs.`) | Monum. (`Olv.`) / Disp. | Coste (`ms/año`) |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---:|
| **`G0_1200`** | `0` | `1200` | `205` | `0` / `0` | `11` | `2` (`1`) | `1,000` | `0` / `0` | `1` / `0` (`0`) | `1` (`0`) / `0` | `0,00` |
| **`G1_1225`** | `876.000` | `1225` | `213` | `55` / `47` | `41` | `186` (`60`) | `0,387` | `5` / `8` | `5` / `4` (`0`) | `2` (`0`) / `1` | `5,75` |
| **`G2_1250`** | `1.752.000` | `1250` | **`126`** | `104` / `183` | `24` | `470` (`165`) | `0,353` | `13` / `27` | `13` / `9` (`2`) | `3` (`0`) / `2` | `7,08` |
| **`G3_1275`** | `2.628.000` | `1275` | `156` | `161` / `210` | `42` | `649` (`278`) | `0,408` | `22` / `39` | `22` / `17` (`2`) | `4` (**`2`**) / `3` | `7,93` |
| **`G4_1300`** | `3.504.000` | `1300` | `174` | `232` / `263` | `44` | `875` (`416`) | `0,433` | `29` / `60` | `30` / `25` (`5`) | `5` (**`3`**) / `4` | `9,05` |
| **`G5_1325`** | **`4.380.000`** | **`1325`** | **`218`** | **`326` / `313`** | **`57`** | **`1.153` (`582`)** | **`0,458`** | **`37` / `97`** | **`38` / `31` (`7`)** | **`6` (`4`) / `5`** | **`9,94`** |

El valle demográfico de **`G2` (`1250`: `126` habitantes)** reproduce con notable realismo un fenómeno clásico de demografía histórica conocido como *eco de cohorte* (Turchin & Nefedov, 2009): la cohorte fundadora inicial de `205` adultos jóvenes (`30–59` años en `T = 0`) alcanza simultáneamente la senectud avanzada entre los años `1225` y `1250`, disparando `136` fallecimientos en veinticinco años (`47 → 183`). Lejos de colapsar hacia la extinción, la población se auto-estabiliza en las tres generaciones siguientes (`126 → 156 → 174 → 218`) mientras la densidad causal del grafo histórico asciende de forma monótona desde `35,3 %` hasta **`45,8 %`** (`582` aristas dirigidas, `0` rotas, `48` capítulos narrativos *Union-Find*).

---

## 2. Olvido Monumental (~`50` Años), Pérdida Técnica y Redescubrimiento

![Fig. 2: Arco de Pérdida y Redescubrimiento Técnico y Deriva Cultural a 125 Años](images/cs_04_fig02_olvido_monumental_perdida_y_redescubrimiento.svg)
*Figura 2: Panel A: secuencia verificada de invención (`1200`), pérdida por incendio (`1250`) y redescubrimiento orgánico (`1275`) de la Prensa Hidráulica de Oakhaven, junto a los indicadores de deriva y extinción cultural. Panel B: trayectoria de `38` tecnologías, `31` materiales y `7` tecnologías desplazadas por obsolescencia hasta alcanzar hornos de inducción de `1.650 °C` en `1323`.*

### 2.1 Ley Empírica del Olvido de Autoría Monumental (`monuments_summary`)

En [`CS-04_125_years.monuments_summary`](../../../data/v2_aethelgard_longitudinal_report.json), la memoria de autoría sobre los `6` monumentos de Aethelgard revela un umbral empírico extraordinariamente limpio de **`~50` años (`2` generaciones)** entre memoria comunicativa viva y olvido institucional:

| # | Año | Nombre del monumento | Dedicado a | Antigüedad en `1325` | Estado de autoría (`1325`) |
|---:|---:|---|---|---:|---|
| 1 | `1200` | *Arco de la Prensa Fluvial* | `Bruno` | `125` años | 🌫️ **`author_forgotten = true`** |
| 2 | `1225` | *Hito Memorial de la Generación 2 (Año 1225)* | `Hassan` | `100` años | 🌫️ **`author_forgotten = true`** |
| 3 | `1250` | *Hito Memorial de la Generación 3 (Año 1250)* | `Hugo` | `75` años | 🌫️ **`author_forgotten = true`** |
| 4 | `1275` | *Hito Memorial de la Generación 4 (Año 1275)* | `Joel` | `50` años | 🌫️ **`author_forgotten = true`** |
| 5 | `1300` | *Hito Memorial de la Generación 5 (Año 1300)* | *Aethelgard (hito colectivo)* | `25` años | ✅ **`author_known = true`** *(citado por `Ernesto 28`)* |
| 6 | `1325` | *Hito Memorial de la Generación 6 (Año 1325)* | *Aethelgard (hito colectivo)* | `0` años | ✅ **`author_known = true`** |

### 2.2 Ciclo de Pérdida, Redescubrimiento y Frontera Tecnológica (`1200 → 1323`)

```mermaid
flowchart LR
    G0["G0 · Año 1200<br/>Invención: Prensa Hidráulica<br/>(rueda fluvial + prensa hierro · 40 °C)<br/>+ Arco de la Prensa Fluvial"] --> G2["G2 · Año 1250 (126 NPCs)<br/>knowledge_loss<br/>Incendio de taller generacional<br/>+ 1 habilidad individual perdida<br/>+ 2 techs obsoletas"]
    G2 --> G3["G3 · Año 1275<br/>rediscovery (ORGÁNICO)<br/>Redescubrimiento de la prensa<br/>25 años antes del respaldo G4<br/>Arco Fluvial ya sin autor recordado"]
    G3 --> G5["G5 · Año 1323 (38 techs · 7 obs.)<br/>Xavi 52: Laminado Gen 3 (800,5 °C) [evt_4309920_1129]<br/>Horno Inducción Gen 4 v3 (1650 °C) [evt_4309920_1130]<br/>Mentoría → Blas 26 [evt_4309920_1131]"]
```

Este ciclo reproduce dos dinámicas centrales de la historia de la tecnología: el **efecto Tasmania** de pérdida de técnicas complejas durante cuellos de botella poblacionales (Henrich, 2004) y la **destrucción creativa schumpeteriana** (Schumpeter, 1942), evidenciada en las **`7` tecnologías obsoletas** desplazadas por iteraciones superiores hasta culminar en la metalurgia de alta temperatura de `Xavi 52` en `1323`. En paralelo, la esfera cultural exhibe su primera **extinción de práctica tradicional (`extinct_practices = 1`)** compensada por `6` prácticas emergentes (`7` activas) y **`23` reinterpretaciones acumuladas**, elevando la diversidad histórica al récord absoluto de **`17` tipos de acontecimiento**.

---

## 3. Árbol Dinástico de `Familia Thorne` (`8` Generaciones) y Síntesis LLM

El catálogo histórico en el Año `1325` sitúa a la **`Familia Thorne`** (que comenzó en `T = 0` con `7` fundadores) como la dinastía más profunda de Aethelgard: **`44` miembros vivos, `17` antepasados fallecidos registrados, `8` niveles de profundidad genealógica y `179` acontecimientos trazables (`grounding_passed = true`)**.

```mermaid
graph TD
    R["G1 · Ronald & Remedios ✝"] --> BR["G2 · Braulio ✝"]
    R --> JA["G2 · Jarek ✝"]
    R --> NA["G2 · Nalia ✝"]
    BR --> PAU1["G3 · Pau"]
    JA --> AU["G3 · Aurelia ✝"]
    JA --> CO["G3 · Cosme ✝"]
    NA --> CE["G3 · Celia ✝ (74a · Panadera)"]
    NA --> DA["G3 · Darío ✝ (75a · Vidriero)"]
    AU --> IK["G4 · Iker ✝ (69a · Vigía Vado)"]
    AU --> OL["G4 · Olaya ✝ (78a · Aduanas)"]
    CE --> J9["G4 · Joel 9 ✝ (75a · Tabernera)"]
    IK --> G5A["G5–G8 (1318–1325) · 44 Vivos<br/>Pau · Hugo · Brais (Ebanista→Aduanas + cambio facción)<br/>Eloi · Ernesto 28 (Cantero de Sillería · TTR 0,7656)"]
    OL --> G5A
    J9 --> G5A
```

![Fig. 3: Síntesis Editorial LLM a 125 Años (12,94× TTR) y Récord de Diversidad (17 Tipos)](images/cs_04_fig03_dinastia_thorne_y_sintesis_llm_125_anos.svg)
*Figura 3: Panel A: salto de riqueza léxica en las 3 sondas `command-a` del Año `1325` (`5,12×` en la genealogía Thorne y `12,94×` en la crónica global, con compresión editorial del `98,5 %`). Panel B: bandas de certeza sobre `1.153` eventos (`95,4 %` confirmados), los `17` tipos de evento y trazabilidad de la movilidad vocacional y política de `Brais` en `1318`.*

```mermaid
sequenceDiagram
    autonumber
    participant C as Cronista (Año 1325)
    participant E as Ernesto 28 (Familia Thorne · command-a)
    participant H as WorldHistorian (§16 + Gate)

    C->>E: whisper: "Tras 5 generaciones, ¿qué se recuerda de monumentos y Familia Thorne?"
    E-->>C: [TTR 0,7656 · 2,21 s] Cita Hito Memorial Gen 5 (1300) y dilución del linaje
    C->>H: generate_family_history("Familia Thorne", style="genealogia", use_llm=True)
    H-->>C: [llm_verified · 14 citas · 32,9→1,4 KB · TTR +412,3%] Movilidad de Brais en 1318
    C->>H: generate_global_chronicle(125a, style="cronica", use_llm=True)
    H-->>C: [llm_verified · 11 citas · 91,7→1,3 KB · TTR 12,94×] Xavi 52 y Horno 1650 °C
```

### 3.1 Resultados y Extractos Verbatim de las 3 Sondas `command-a` (`Año 1325`)

| Sonda en vivo (`Año 1325`) | TTR Base | TTR LLM | Factor / Ganancia | Compresión (chars) | Citas `[evt]` | Latencia | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| **`dynasty_dialogue` (`Ernesto 28`)** | — | **`0,7656`** | Diálogo G5 | `358` chars | Cita *Hito Gen 5* | `2.210,28 ms` | ✅ En vivo |
| **`CS04_dynasty` (`Familia Thorne`)** | `0,0915` | **`0,4688`** | **`5,12×` (`+412,3 %`)** | `32.874 → 1.361` (`-95,9 %`) | **`14`** | `7.430,96 ms` | ✅ `1.00` |
| **`CS04_chronicle_125y` (`global`)** | `0,0406` | **`0,5254`** | **`12,94×` (`+1.194 %`)** | `91.746 → 1.332` (`-98,5 %`) | **`11`** | `7.548,18 ms` | ✅ `1.00` |

> **Diálogo Vivo con `Ernesto 28` (*Maestro Cantero de Sillería*, `Familia Thorne`, `1325`):**  
> *«Los antiguos monumentos, como el Hito Memorial de la Generación 5, nos recuerdan el crecimiento y la resiliencia de nuestro valle. En cuanto a la Familia Thorne, se dice que fueron pioneros en el arte de la cantería, aunque su linaje se ha diluido con el tiempo...»*

> **Genealogía Verificada de `Familia Thorne` (`CS04_dynasty`, `14` citas, `grounding = 1.00`):**  
> *«En el año 1318, Pau `[evt_4134720_1061]` y Hugo `[evt_4134720_1065]` de la Familia Thorne alcanzaron el estadio vital de 'maestro' en sus oficios de herrero forjador, mientras que Celia `[evt_4134720_1063]` lo hizo como posadera y tabernera mayor. Ese mismo año, Brais `[evt_4134720_1067]` cambió su vocación de ebanista y maestro carpintero a tasador y gerente de aduanas `[evt_4134720_1067]`, y también se cambió de facción política, dejando el gremio de artesanos para unirse a la cámara mercantil `[evt_4134720_1068]`.»*

> **Crónica Global a `125` Años (`CS04_chronicle_125y`, `11` citas, `grounding = 1.00`):**  
> *«En el año 1323, Xavi 52 descubrió y validó un nuevo material, el 'Laminado Compuesto de Agua-Hierro-Cobre (Gen 3) #31', con una resistencia térmica de 800.5 °C y una rotura de 0.02 `[evt_4309920_1129]`. Ese mismo año, Xavi 52 también validó funcionalmente la tecnología 'Horno de Inducción Eléctrica de Cerámica Ultrarrefractaria de Hierro-Cobre-Grafito (Gen 4) v3', con una eficiencia de 0.72 y un tope térmico de 1650 °C `[evt_4309920_1130]`. Blas 26 replicó y adoptó esta tecnología a través de mentorship `[evt_4309920_1131]`.»*

---

## 4. Transparencia Metodológica y Observaciones Críticas en `CS-04`

1. **Instrumentación explícita de la semilla tecnológica inicial vs. redescubrimiento orgánico:** `run_cs04_125_years()` siembra en `G0` (`tick 10`) la *Prensa Hidráulica de Oakhaven* y su monumento *Arco de la Prensa Fluvial* para garantizar un objeto trazable durante `5` generaciones, y dispara la pérdida por incendio en `G2` (`1250`). Significativamente, el motor **redescubrió orgánicamente la técnica en `G3` (`1275`)** durante el ciclo autónomo de compresión —`25` años antes del gancho condicional `if g == 4 and maturity == "lost"`—, confirmando la capacidad genuina de redescubrimiento del simulador.
2. **Por qué `CS-04` marca el mínimo de `9,94 ms/año`:** al avanzar en `5` bloques largos de `25` años con apenas `5` agentes hidratados (frente a `11` en `CS-03` y la rotación de archivo frío a partir de `1.200` eventos en `CS-05`), `CS-04` minimiza la sobrecarga por frontera de intervalo (`248,5 ms` por generación de `25` años).
3. **Deduplicación onomástica (`Joel 9`, `Ernesto 28`, `Xavi 52`):** a partir de la tercera generación, el generador dinámico de nombres añade sufijos ordinales para evitar colisiones homónimas en el diccionario global `ws.npcs` y en las citas forenses `[evt_...]`. En futuras versiones, un sistema de apellidos compuestos o sobrenombres geográficos (*"Ernesto de la Cantera"*) preservará esa unicidad de clave con mayor naturalidad literaria.

---

## 5. Trazabilidad Directa al Código Fuente y Dataset

- **Implementación de `CS-04`:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py#L827-L956) (`run_cs04_125_years`).
- **Dataset empírico oficial (`CS-04_125_years`):** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Motores evaluados:** [`core/generational_continuity.py`](../../../core/generational_continuity.py) (monumentos, olvido de autoría, prácticas y disputas), [`core/science_invention_engine.py`](../../../core/science_invention_engine.py) (`mark_technology_lost`, `rediscover_technology`, obsolescencia), [`core/kinship_engine.py`](../../../core/kinship_engine.py) y [`core/world_historian.py`](../../../core/world_historian.py#L474-L544) (`_build_causal_chapters`) / [`generate_family_history`](../../../core/world_historian.py#L796).
- **Tests de cinco generaciones y redescubrimiento:** [`tests/test_bloque12_emergent_history.py`](../../../tests/test_bloque12_emergent_history.py) · [`tests/test_bloque15_historian_demo_studio.py`](../../../tests/test_bloque15_historian_demo_studio.py) · [`tests/test_bloque16_pfc_100_closure.py`](../../../tests/test_bloque16_pfc_100_closure.py).

---

## 6. Referencias Científicas

1. **Assmann, J. (2008).** *Communicative and Cultural Memory*. En A. Erll & A. Nünning (Eds.), *Cultural Memory Studies: An International and Interdisciplinary Handbook* (pp. 109–118). De Gruyter. [https://doi.org/10.1515/9783110207262.2.109](https://doi.org/10.1515/9783110207262.2.109)
2. **Halbwachs, M. (1950).** *La Mémoire collective*. Presses Universitaires de France.
3. **Nora, P. (1989).** *Between Memory and History: Les Lieux de Mémoire*. Representations, 26, 7–24. [https://doi.org/10.2307/2928520](https://doi.org/10.2307/2928520)
4. **Turchin, P., & Nefedov, S. A. (2009).** *Secular Cycles* (Ciclos demográficos multiseculares y cuellos de botella poblacionales). Princeton University Press.
5. **Henrich, J. (2004).** *Demography and Cultural Evolution: How Adaptive Cultural Processes Can Produce Maladaptive Losses — The Tasmanian Case*. American Antiquity, 69(2), 197–214. [https://doi.org/10.2307/4128416](https://doi.org/10.2307/4128416)
6. **Schumpeter, J. A. (1942).** *Capitalism, Socialism and Democracy* (Obsolescencia tecnológica y destrucción creativa). Harper & Brothers.
7. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves*. Free Press.
8. **Mokyr, J. (2002).** *The Gifts of Athena: Historical Origins of the Knowledge Economy*. Princeton University Press.
9. **Boyd, R., & Richerson, P. J. (1985).** *Culture and the Evolutionary Process*. University of Chicago Press.
10. **Cavalli-Sforza, L. L., & Feldman, M. W. (1981).** *Cultural Transmission and Evolution: A Quantitative Approach*. Princeton University Press.
11. **Tarjan, R. E. (1975).** *Efficiency of a Good But Not Linear Set Union Algorithm* (Agrupación de capítulos causales *Union-Find*). Journal of the ACM, 22(2), 215–225. [https://doi.org/10.1145/321879.321884](https://doi.org/10.1145/321879.321884)
12. **Preston, S. H., Heuveline, P., & Guillot, M. (2001).** *Demography: Measuring and Modeling Population Processes*. Blackwell.
13. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien*. Librairie Armand Colin.
14. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
15. **Templin, M. C. (1957).** *Certain Language Skills in Children* (*Type-Token Ratio*, TTR). University of Minnesota Press.
16. **Braudel, F. (1958).** *Histoire et Sciences sociales: La longue durée*. Annales. Économies, Sociétés, Civilisations, 13(4), 725–753. [https://doi.org/10.3406/ahess.1958.2781](https://doi.org/10.3406/ahess.1958.2781)

---

[⬅️ CS-03: Horizonte 25 Años (1 Generación)](03_horizonte_25_anos_primera_generacion_y_herencia.md) · [🏠 Índice Estudios Longitudinales](README.md) · [▶️ CS-05: Horizonte 300 Años y Mundos Gemelos](05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · [📚 Índice Serie V2](../README.md) · [🏠 README Principal](../../../README.md)
