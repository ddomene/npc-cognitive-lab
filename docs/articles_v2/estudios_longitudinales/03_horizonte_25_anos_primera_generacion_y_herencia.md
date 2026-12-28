# CS-03 · Horizonte 25 Años (1 Generación) — Herencia en 7 Capas, Ciencia Orgánica y Relevo Generacional

> **Subserie de Casos de Estudio Longitudinales sobre Aethelgard v2 (`CS-03` de `05`)**  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](../en/estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) · [🇫🇷 Français](../fr/estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) · [🇩🇪 Deutsch](../de/estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md)  
> **Horizonte:** `25 Años` (`1 Generación` · `876.000` ticks · `Año 1200 → 1225 d. C.`) · **Estado:** ✅ Publicado · **Semilla:** `seed = 2026`  
> **Dataset oficial:** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`CS-03_25_years`, `815,67 ms` compresión pura + `4/4` sondas `command-a` en vivo · `grounding_score = 1.0000`)

[⬅️ CS-02: Horizonte 1 Año e Invariancia](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [🏠 Índice Estudios Longitudinales](README.md) · [▶️ CS-04: Horizonte 125 Años (5 Generaciones)](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [📚 Índice Serie V2](../README.md) · [🏠 README Principal](../../../README.md)

---

![Portada CS-03: Relevo Generacional de 25 Años — Cohorte G1 Bruno a Cohorte G2 Aarón](images/cs_03_portada_25_anos_primera_generacion.svg)
*Portada CS-03: Relevo completo de la primera generación de Aethelgard (`1200 → 1225 d. C.`). De la cohorte fundadora (ejemplificada por `Bruno ✝`, fallecido a los `73` años dejando legado verificado) al surgimiento de la generación `G2` (ejemplificada por `Aarón`, nacido en `1201`, con variación vocacional en `1219` y diálogo vivo TTR `0,9024`), unidos por `47` legados sin clonación de habilidades, `6` tecnologías difundidas (`v1 → v2`) y `173` eventos verificables.*

---

## Resumen Ejecutivo

Un cuarto de siglo (`25` años = `876.000` ticks) marca el umbral mínimo en demografía histórica donde una sociedad artificial deja de ser una población estática para convertirse en una **civilización con relevo generacional real** (Preston et al., 2001; Cavalli-Sforza & Feldman, 1981). Validada la invariancia temporal en `CS-02`, el caso de estudio **`CS-03`** ejecuta `5` intervalos quinquenales completamente orgánicos (`1200 → 1225`, sin eventos forzados) en **`815,67 ms` de compresión pura (`32,63 ms/año`)**, coronados por **`4` sondas en vivo con `command-a`** (`19,09 s`, `75,5 tok/s`, `0` fallbacks).

Los resultados empíricos de `CS-03_25_years` confirman cinco fenómenos emergentes imposibles de observar en el horizonte de 90 días de la Serie V1:

1. **Onda demográfica de cohorte y `47` legados en 7 capas sin clonación:** la población crece desde `205` hasta un **pico de `221` habitantes en el Año `1215`** (impulsada por `11 → 35` matrimonios y `+27` nacimientos) antes de experimentar la primera oleada natural de mortalidad fundacional (`11 → 47` fallecimientos entre `1215` y `1225`), cerrando en **`193` ciudadanos vivos (`+35` nacidos dinámicos)**. Todos los `47` legados cumplen **`zero_auto_cloned_skills = true`**, generan `6` documentos escritos, `28` hitos biográficos, `4` variaciones vocacionales autónomas y **`0` contradicciones biográficas**.
2. **Despegue científico orgánico con iteración `v1 → v2` y `100 %` de adopción en mercado:** a diferencia del Año 1 (`CS-02`, `0` tecnologías), entre `1203` y `1221` emergen orgánicamente **`6` tecnologías difundidas** (dos de ellas ya refinadas a **`v2`** por una segunda ola de inventores) y **`5` materiales emergentes**, convirtiéndose **`6/6`** en productos activos en `CityResourceMarket`.
3. **Eclosión de la densidad causal, cultural y multi-sociedad:** el grafo histórico crece a **`173` acontecimientos**, **`60` aristas causales dirigidas (`0` rotas, `causal_linked_ratio = 0,4104`)**, **`15` tipos de evento (`3,75×` frente a `CS-02`)**, **`18` fuentes heterogéneas**, `12` eventos con percepciones divergentes, `4` prácticas culturales activas (`+2` emergentes y `3` reinterpretaciones), `1` monumento, `1` relato familiar en disputa y el primer **desfase asíncrono multi-sociedad (`multi_society_era_lag = true`) con `1` tecnología híbrida**.
4. **Récord de riqueza léxica en diálogo generacional vivo (`TTR = 0,9024`):** entrevistado en vivo en el Año `1225`, el descendiente `G2` **`Aarón`** (`24` años, `Gremio Costurero`) alcanza el TTR conversacional más alto de todo el benchmark V2, entrelazando espontáneamente el oficio familiar heredado de sus padres con la nueva *Aleación de Agua-Hierro* inventada en `1215` (`tech_525600_0004`).
5. **Trazabilidad forense de vivos y fallecidos con neutralidad causal §16.3:** las `3` crónicas en vivo de `command-a` (biografía del fundador fallecido `Bruno ✝`, biografía del descendiente `Aarón` y crónica global de `25` años) superan al **`100 %`** el Fact-Checking Gate (`grounding_score = 1.0000`, `28` citas `[evt_...]`, compresión editorial del `95,1 %` en la crónica global con salto TTR del **`+290,9 %`**) respetando explícitamente la distinción entre autoría causal y mero testigo presencial.

---

## 1. Dinámica Demográfica Quinquenal y Relevo en 7 Capas (`1200 → 1225`)

![Fig. 1: Dinámica Demográfica Quinquenal y Acumulación Causal en CS-03 (1200 → 1225)](images/cs_03_fig01_dinamica_demografica_y_legados_y0_y25.svg)
*Figura 1: Panel A: curva poblacional con pico orgánico en `1215` (`221` habitantes) seguida por la primera oleada de mortalidad de la cohorte fundadora (`47` legados) y el relevo de `+35` nacimientos dinámicos. Panel B: expansión del grafo causal (`0 → 173` eventos, `0 → 60` aristas, ratio causal `41,0 %`, `0` rotas) y métricas de continuidad generacional.*

### 1.1 Serie Quinquenal Completa (`Y0_1200 → Y25_1225`) de `CS-03_25_years.timeline`

| Hito | Tick | Año | Población | Nacidos / Fallec. | Matrimonios | Eventos (`Aristas`) | Ratio causal | Legados / Docs / Var. voc. | Techs / Mats / Mkt | Prácticas (`Reint.`) | Coste (`ms/año`) |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---:|
| **`Y0_1200`** | `0` | `1200` | `205` | `0` / `0` | `11` | `0` (`0`) | `0,000` | `0` / `0` / `0` | `0` / `0` / `0` | `2` (`0`) | `0,00` |
| **`Y5_1205`** | `175.200` | `1205` | `212` | `8` / `1` | `20` | `23` (`5`) | `0,261` | `1` / `1` / `0` | `1` / `1` / `1` | `3` (`0`) | `27,52` |
| **`Y10_1210`** | `350.400` | `1210` | `215` | `14` / `4` | `30` | `47` (`8`) | `0,255` | `4` / `3` / `0` | `3` / `2` / `3` | `3` (`0`) | `30,18` |
| **`Y15_1215`** | `525.600` | `1215` | **`221`** | `27` / `11` | `35` | `77` (`16`) | `0,260` | `11` / `4` / `0` | `4` / `3` / `4` | `3` (`0`) | `32,02` |
| **`Y20_1220`** | `700.800` | `1220` | `213` | `34` / `26` | **`36`** | `123` (`33`) | `0,366` | `26` / `5` / **`1`** | `5` / `4` / `5` | `3` (`0`) | `32,85` |
| **`Y25_1225`** | **`876.000`** | **`1225`** | **`193`** | **`35` / `47`** | **`35`** | **`173` (`60`)** | **`0,410`** | **`47` / `6` / `4`** | **`6` / `5` / `6`** | **`4` (`3`)** | **`32,63`** |

Obsérvese cómo la arquitectura de **herencia en 7 capas sin clonación automática** (`core/generational_continuity.py`) impide la transferencia mágica de destrezas procedimentales al ocurrir los `47` fallecimientos del periodo:

```mermaid
flowchart TD
    D["Fallecimiento natural de fundador G1<br/>(47 eventos death_legacy · ej. Bruno a los 73 años)"] --> L1["1. Capa Material/Económica<br/>Bienes repartidos según inheritance_regime"]
    D --> L2["2. Capa Documental<br/>Tratados y registros (6 documentos archivados)"]
    D --> L3["3. Capa Familiar y Social<br/>Linaje, tutela y red de parentesco"]
    D --> L4["4. Capa Reputacional<br/>Memoria regional del apellido"]
    D --> L5["5. Capa Cultural/Simbólica<br/>Prácticas y relatos familiares"]
    D --> L6["6. Capa Institucional<br/>Pertenencia a gremios/escuelas"]
    D --> L7["7. Capa Científica/Técnica<br/>PROHIBIDA clonación de SkillLibrary<br/>(zero_auto_cloned_skills = true ✔)"]
    L7 --> M["Solo se transmite mediante<br/>mentorship explícita en vida o<br/>estudio posterior de documentos"]
```

Esta restricción tiene una consecuencia biográfica fascinante: al no recibir clones automáticos de las habilidades de sus padres, los jóvenes `G2` responden a la demanda laboral real del valle mediante **`4` variaciones vocacionales autónomas** entre `1219` y `1225` (como `Aarón`, que pasa de *Herrero Forjador* a *Tasador y Gerente de Aduanas*), mientras que la técnica real solo sobrevive si fue enseñada por mentoría (`mentorship`) o plasmada en alguno de los `6` documentos conservados.

---

## 2. Despegue Científico Orgánico (`v1 → v2`), Mercado y Cultura

En `CS-02` comprobamos que el primer año orgánico concluía con `0` tecnologías por calibración plurianual. Al ampliar la ventana a `25` años, el motor de ciencia autónoma despliega todo su ciclo de descubrimiento, invención composable, difusión por mentoría y **refinamiento iterativo de segunda generación (`v1 → v2`)** (Arthur, 2009; Rogers, 2003):

![Fig. 2: Catálogo de 6 Tecnologías Emergentes (v1 → v2), Diversidad Epistémica y Cultura en Y25](images/cs_03_fig02_ciencia_organica_v1_v2_y_evolucion_cultural.svg)
*Figura 2: Panel A: las `6` tecnologías difundidas y adoptadas en `CityResourceMarket` entre `1203` y `1221`, destacando en azul las dos iteraciones mejoradas `v2`. Panel B: bandas de certeza epistémica (`94,8 %` confirmado), expansión de prácticas culturales (`2 → 4`, `3` reinterpretaciones) y primer desfase multi-sociedad con tecnología híbrida.*

### 2.1 Catálogo Completo de las 6 Tecnologías Emergentes de `CS-03`

| `tech_id` | Año aprox. | Nombre de la tecnología emergente | Versión | Madurez | Inventor | Adoptantes | Adopción en mercado |
|---|---:|---|---:|---|---|---:|---|
| `tech_105120_0001` | `1203` | *Prensa de Palanca y Husillo de Compuesto de Madera-Hierro* | `v1` | `diffused` | `Elena` | `2` (incl. `Bruno`) | ✅ Producto activo |
| `tech_210240_0002` | `1206` | *Proceso de Tejido Hilado Mecánico* | `v1` | `diffused` | `Tariq` | `2` (incl. `Bruno`) | ✅ Producto activo |
| `tech_315360_0003` | `1209` | *Cámara de Horno de Barro de Grafito Técnico* | `v1` | `diffused` | `Herminio` | `2` | ✅ Producto activo |
| **`tech_525600_0004`** | `1215` | *Cámara de Horno de Barro de Aleación de Agua-Hierro **v2*** | **`v2`** | `diffused` | `Teodosio` | `2` | ✅ Producto activo |
| **`tech_630720_0005`** | `1218` | *Proceso de Tejido Hilado Mecánico **v2*** | **`v2`** | `diffused` | `Guillermo` | `2` | ✅ Producto activo |
| `tech_735840_0006` | `1221` | *Rueda Hidráulica de Paletas de Grafito Técnico* | `v1` | `diffused` | `Einar` | `2` | ✅ Producto activo |

```mermaid
graph LR
    T1["1203 · Elena<br/>Prensa Madera-Hierro v1"] -->|"mentorship [evt_105120_0011]"| B["Bruno (adoptante)"]
    T2["1206 · Tariq<br/>Tejido Hilado Mecánico v1"] -->|"evolución 12 años"| T5["1218 · Guillermo<br/>Tejido Hilado Mecánico v2"]
    T3["1209 · Herminio<br/>Horno Barro Grafito v1"] -->|"nueva aleación Agua-Hierro"| T4["1215 · Teodosio<br/>Horno Barro Agua-Hierro v2"]
    T4 -->|"memoria viva en 1225"| AA["Aarón (G2) cita Agua-Hierro<br/>en diálogo TTR 0,9024"]
    MS["1205 · [evt_175200_0021]<br/>Encuentro Confederación-Liga"] --> HYB["1 Tecnología Híbrida +<br/>multi_society_era_lag = true"]
```

En paralelo, la densidad epistémica y cultural del mundo experimenta un salto cualitativo radical respecto al Año 1:

- **Diversidad histórica `3,75×` superior:** de `4` tipos de evento (`CS-02`) a **`15` tipos distintos** (`biographical_milestone`, `birth`, `cultural_shift`, `death_legacy`, `demographic_shift`, `discovery`, `family_narrative`, `generational_variation`, `innovation`, `invention`, `knowledge_transmission`, `marriage`, `monument`, `rule_extension`, `society_divergence`) respaldados por **`18` fuentes heterogéneas** y `67` eventos multi-tick.
- **Graduación epistémica y percepciones sociales:** de los `173` eventos, `164` (`94,8 %`) son `hecho_confirmado`, `8` (`4,6 %`) son `testimonio` y `1` (`0,6 %`) es `rumor_o_indicio`, con **`12` acontecimientos acompañados de percepciones sociales divergentes** separadas de la verdad del simulador.
- **Evolución cultural y vecindario multi-sociedad:** las prácticas culturales pasan de `2` a **`4` activas** (`+2` emergentes y **`3` reinterpretaciones** de significado generacional), emergen orgánicamente **`1` monumento** y **`1` relato familiar en disputa**, y el intercambio con las sociedades vecinas (como el *Encuentro de Saberes Confederación-Liga* de `1205`, `[evt_175200_0021]`) activa el primer **desfase de época inter-civilizatorio (`multi_society_era_lag = true`)** y **`1` tecnología híbrida**.

---

## 3. Retratos Forenses Cruzados y Diálogo Generacional en Vivo (`Año 1225`)

Al cumplirse el Año `1225`, el protocolo `CS-03` conecta al modelo primario **`command-a`** (`4/4` llamadas exitosas, `0` fallbacks, `1.302` tokens, `75,5 tok/s`) para someter a prueba la coherencia entre la simulación generacional y el lenguaje natural en cuatro frentes simultáneos:

![Fig. 3: Evaluación en Vivo en Año 1225 (command-a) — Biografías G1/G2, Crónica 25a y Diálogo Aarón](images/cs_03_fig03_biografias_y_dialogo_generacional_command_a.svg)
*Figura 3: Panel A: salto de riqueza léxica (TTR) en las cuatro sondas en vivo de `1225`, lideradas por el récord conversacional de `Aarón` (`0,9024`) y el salto del `+290,9 %` en la crónica global de 25 años (`32,6 KB → 1,6 KB`). Panel B: contraste biográfico forense entre el fundador fallecido `Bruno ✝` y el descendiente `G2` `Aarón`.*

```mermaid
sequenceDiagram
    autonumber
    participant C as Cronista (Año 1225)
    participant AA as Aarón (G2 · 24 años · command-a)
    participant H as WorldHistorian (§16 + Gate)

    C->>AA: whisper: "25 años después de 1200, ¿qué heredaste y qué cambió?"
    AA-->>C: [FACS · TTR 0,9024 · 3,30 s] Cita Gremio Costurero + Aleación Agua-Hierro (1215)
    C->>H: generate_biography("Bruno", use_llm=True)
    H-->>C: [llm_verified · 6 citas · TTR +99,9%] Adopciones 1203/1206 + cautela causal 1205
    C->>H: generate_biography("Aarón", use_llm=True)
    H-->>C: [llm_verified · 4 citas · §16.3 OK] Cambio vocacional 1219 + 2 muertes presenciadas
    C->>H: generate_global_chronicle(25a, use_llm=True)
    H-->>C: [llm_verified · 18 citas · -95,1% chars · TTR +290,9%] grounding = 1.0000
```

| Sonda en vivo (`Año 1225` · `command-a`) | Nivel / Tipo | TTR Base | TTR LLM | Ganancia | Longitud | Citas `[evt]` | Latencia | Gate |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **`generational_dialogue` (`Aarón`)** | `whisper` G2 | — | **`0,9024`** | **Récord V2** | `248` chars | — *(FACS ✔)* | `3.296,86 ms` | ✅ En vivo |
| **`CS03_bio_deceased` (`Bruno ✝`)** | `biography` | `0,2809` | **`0,5615`** | **`+99,9 %`** | `4.041 → 1.274` | `6` | `5.180,37 ms` | ✅ `1.00` |
| **`CS03_bio_descendant` (`Aarón`)** | `biography` | `0,5891` | **`0,6569`** | **`+11,5 %`** | `1.101 → 702` | `4` | `3.307,28 ms` | ✅ `1.00` |
| **`CS03_chronicle_25y` (`global`)** | `global` | `0,1564` | **`0,6114`** | **`+290,9 %`** | `32.645 → 1.606` | **`18`** | `7.275,43 ms` | ✅ `1.00` |

### 3.1 Extractos Verbatim Reales del Año `1225`

> **Diálogo Generacional Vivo con `Aarón` (`24` años, `Tasador y Gerente de Aduanas`, TTR `0,9024`):**  
> *(Aarón se recuesta en su silla, entrelazando los dedos con calma)*  
> *«De mi familia heredé el temple para coser lonas que resistan cualquier temporal, y en mi oficio, ahora valoramos más las aleaciones nuevas como el Agua-Hierro para reforzar las costuras. Los tiempos cambian, pero la puntada firme sigue siendo clave.»*

> **Biografía Verificada del Fundador Fallecido `Bruno ✝` (`6` citas, `grounding = 1.00`):**  
> *«En el año 1203, Bruno replicó y adoptó la "Prensa de Palanca y Husillo de Compuesto de Madera-Hierro" a través de mentorship, contribuyendo a su difusión `[evt_105120_0011]`. Dos años después, en 1205, surgió el "Encuentro de Saberes Confederación-Liga", un intercambio cultural entre la Confederación Minera de Cumbres Altas y la Liga Agraria del Valle Fluvial, aunque no se especifica su participación directa `[evt_175200_0021]`. En 1206, Bruno continuó su labor adoptando el "Proceso de Tejido Hilado Mecánico" mediante mentorship...»*

> **Biografía Verificada del Descendiente `Aarón` — Neutralidad Causal §16.3 (`4` citas, `grounding = 1.00`):**  
> *«Aarón, nacido en el año 1201 `[evt_035040_0003]`, fue descendiente de Clotilde y Kaelen, miembros del Gremio Costurero. Durante su juventud, se dedicó a la herrería, específicamente como Herrero Forjador de Herramientas. Sin embargo, en el año 1219, Aarón cambió su vocación a Tasador y Gerente de Aduanas `[evt_665760_0112]`, un cambio influenciado por la demanda laboral generacional. Durante su vida, presenció la muerte de Serafín en 1211 `[evt_385440_0050]` y de Casiano en 1217 `[evt_595680_0095]`, ambos por vejez y sin herederos principales. Estos eventos no tuvieron un impacto directo en la trayectoria de Aarón...»*

---

## 4. Auditoría Honesta de Dos Observaciones Empíricas en `CS-03`

1. **Campo `Oficio: No registrado` en la cabecera determinista post-mortem de `Bruno ✝`:** al trasladarse un personaje desde `ws.npcs` hacia `kinship.deceased_npcs`, la cabecera determinista de `generate_biography` reportó `Oficio: No registrado | Edad: 73 | Familia: Familia Miller`, aunque el legado (`has_legacy = true`) y los `7` acontecimientos históricos de `Bruno` sí se conservaron íntegros con `0` contradicciones. Persistir explícitamente el último `role` dentro del registro `deceased_npcs` eliminará este pequeño vacío cosmético.
2. **Ritmo de transformación institucional (`evolved_schools_count = 1` en `Y25`):** durante la primera generación, la sociedad mantiene sus `4` instituciones originales (`1` escuela, `0` disoluciones) mientras concentra su evolución en prácticas culturales (`2 → 4`, `3` reinterpretaciones) y adopción tecnológica (`6` inventos). Las transformaciones institucionales profundas, el olvido de autoría monumental y el redescubrimiento técnico emergen en escala plurigeneracional —precisamente el foco de **`CS-04` (`125 años` / `5` generaciones)**.

---

## 5. Trazabilidad Directa al Código Fuente y Dataset

- **Implementación de `CS-03`:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py#L739-L825) (`run_cs03_25_years`).
- **Motores evaluados en `CS-03`:** [`core/generational_continuity.py`](../../../core/generational_continuity.py) (herencia en 7 capas sin clonación), [`core/kinship_engine.py`](../../../core/kinship_engine.py), [`core/science_invention_engine.py`](../../../core/science_invention_engine.py), [`core/multi_society_engine.py`](../../../core/multi_society_engine.py), [`core/world_historian.py`](../../../core/world_historian.py).
- **Dataset empírico oficial (`CS-03_25_years`):** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Tests de continuidad generacional y ciencia orgánica:** [`tests/test_bloque2_history_continuity.py`](../../../tests/test_bloque2_history_continuity.py) · [`tests/test_bloque3_science_invention.py`](../../../tests/test_bloque3_science_invention.py) · [`tests/test_bloque6_sustainable_civilization.py`](../../../tests/test_bloque6_sustainable_civilization.py).

---

## 6. Referencias Científicas

1. **Cavalli-Sforza, L. L., & Feldman, M. W. (1981).** *Cultural Transmission and Evolution: A Quantitative Approach* (Transmisión vertical, oblicua y horizontal entre generaciones). Princeton University Press.
2. **Boyd, R., & Richerson, P. J. (1985).** *Culture and the Evolutionary Process*. University of Chicago Press.
3. **Henrich, J. (2015).** *The Secret of Our Success: How Culture Is Driving Human Evolution, Domesticating Our Species, and Making Us Smarter* (Aprendizaje social, mentoría y pérdida/conservación técnica). Princeton University Press.
4. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5th ed.). Free Press.
5. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves* (Invención combinatoria e iteración tecnológica `v1 → v2`). Free Press.
6. **North, D. C. (1990).** *Institutions, Institutional Change and Economic Performance*. Cambridge University Press. [https://doi.org/10.1017/CBO9780511808678](https://doi.org/10.1017/CBO9780511808678)
7. **Preston, S. H., Heuveline, P., & Guillot, M. (2001).** *Demography: Measuring and Modeling Population Processes* (Efectos de cohorte, relevo generacional y mortalidad). Blackwell.
8. **Mokyr, J. (2002).** *The Gifts of Athena: Historical Origins of the Knowledge Economy* (Conocimiento proposicional vs. conocimiento prescriptivo/documental). Princeton University Press.
9. **Mesoudi, A. (2011).** *Cultural Evolution: How Darwinian Theory Can Explain Human Culture and Synthesize the Social Sciences*. University of Chicago Press.
10. **Halbwachs, M. (1950).** *La Mémoire collective*. Presses Universitaires de France.
11. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien*. Librairie Armand Colin.
12. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
13. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
14. **Park, J. S., et al. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. UIST 2023. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
15. **Templin, M. C. (1957).** *Certain Language Skills in Children* (*Type-Token Ratio*, TTR). University of Minnesota Press.
16. **Turchin, P. (2018).** *Historical Dynamics: Why States Rise and Fall*. Princeton University Press.

---

[⬅️ CS-02: Horizonte 1 Año e Invariancia](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [🏠 Índice Estudios Longitudinales](README.md) · [▶️ CS-04: Horizonte 125 Años (5 Generaciones)](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [📚 Índice Serie V2](../README.md) · [🏠 README Principal](../../../README.md)
