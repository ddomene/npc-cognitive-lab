# CS-04 · 125-Year Horizon (5 Generations) — Dynasties, Monument Authorship Forgetting, and Technical Rediscovery

> 🌐 **Language / Idioma:** [🇪🇸 Español](../../estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · 🇬🇧 **English** · [🇫🇷 Français](../../fr/estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [🇩🇪 Deutsch](../../de/estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)  
> **Longitudinal Case Studies Subseries on Aethelgard v2 (`CS-04` of `05`)**  
> **Horizon:** `125 Years` (`5 Generations` · `4,380,000` ticks · `Year 1200 → 1325 CE`) · **Status:** ✅ Published · **Seed:** `seed = 2026`  
> **Official dataset:** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`CS-04_125_years`, `1,242.47 ms` pure compression = **`9.94 ms/year`**, `48` causal chapters, `3/3` `command-a` probes, `0` contradictions)

[⬅️ CS-03: 25-Year Horizon (1 Generation)](03_horizonte_25_anos_primera_generacion_y_herencia.md) · [🏠 Longitudinal Studies Index](README.md) · [▶️ CS-05: 300-Year Horizon & Twin Worlds](05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · [📚 Series V2 Index](../README.md) · [🏠 Main README](../../../../README.en.md)

---

![Cover CS-04: Thorne Dynasty Across 8 Generations and the 50-Year Monument Forgetting Threshold](images/cs_04_portada_125_anos_cinco_generaciones.svg)
*Cover CS-04: Left, real genealogical tree of the `Thorne Family` from its founders (`Ronald & Remedios ✝`) down to `44` living descendants in Year `1325` (`8` levels of depth, `179` verified events); right, the `6` monuments erected between `1200` and `1325` cleanly delineating the empirical authorship-forgetting frontier (~`50` years / `2` generations).*

---

## Executive Summary

While `25` years (`CS-03`) suffice to observe the first generational turnover, at least **a century and a quarter (`125` years / `5` generations)** is required so that no living citizen ever personally knew the founders—the exact threshold at which oral *communicative memory* gives way to institutional and monumental *cultural memory* (Assmann, 2008; Halbwachs, 1950).

Case study **`CS-04`** simulates `5` intervals of `25` years (`4,380,000` ticks, `1200 → 1325 CE`) in just **`1,242.47 ms` of pure compression (`9.94 ms/year`, the throughput record across the entire series)** plus `17.24 s` of live validation with `command-a`. Its deepest empirical findings are:

1. **V-shaped demographic curve and autonomous resilience:** the population passes through a severe generational bottleneck in `G2` (`1250`, dropping from `213 → 126` after `136` deaths in `25` years), yet recovers organically through a rebound in marital alliances (`24 → 57`) to close at **`218` inhabitants (`+6.3%` above `T = 0`)**, accumulating **`+326` births, `313` legacies (`zero_auto_cloned_skills = true`), `97` vocational variations, `199` biographical milestones, `37` documents, and `0` biographical contradictions**.
2. **Complete Invention → Loss → Organic Rediscovery cycle and creative destruction:** the *Oakhaven Hydraulic Press* (validated in `G0`, `1200`) is lost in a workshop fire in `G2` (`1250`, `knowledge_loss`) and is **organically rediscovered in `G3` (`1275`, `rediscovery`)**—twenty-five years ahead of the fallback mechanism scheduled for `G4`. The technological tree reaches **`38` technologies** (`31` emergent materials, `37` market products, **`7` technologies displaced by obsolescence**), culminating in `1323` with an *Ultra-Refractory Ceramic Electric Induction Furnace (Gen 4) v3* operating at **`1,650 °C`** (`[evt_4309920_1130]`).
3. **Empirical monument authorship-forgetting frontier (~`50` years) and cultural drift:** of the `6` monuments erected (`1200–1325`), all **`4` aged $\ge 50$ years lose living memory of their author (`66.7%` forgotten)**, whereas the `2` most recent (`1300` and `1325`) retain known authorship. Cultural practices grow from `2` to **`7` active** (`+6` emergent, **`1` extinct practice**, and **`23` reinterpretations**), alongside `5` conflicting family narratives and `78` events with divergent perceptions—setting the **all-time diversity record of the series with `17` distinct event types**.
4. **Real `8`-level dynastic tree (`Thorne Family`) and `12.94×` editorial compression:** the Historian groups `1,153` events (`582` causal edges, `0` broken) into **`48` causal chapters** (`501` citations, `grounding = 1.00`). Live with `command-a`, `Ernesto 28` (`Thorne Family`, `TTR = 0.7656`) recalls the `1300` monument and the historical dilution of his lineage, while the `125`-year global chronicle compresses `91,746 → 1,332` characters (`-98.5%`), multiplying lexical richness by **`12.94×`** (`0.0406 → 0.5254`, `11` citations, `grounding = 1.0000`).

---

## 1. V-Shaped Demographic Curve and Causal Scaling Across Five Generations (`G0 → G5`)

![Fig. 1: V-Shaped Demographic Curve (G0 → G5) and Causal/Vocational Scaling at 125 Years](images/cs_04_fig01_curva_demografica_v_y_evolucion_5_generaciones.svg)
*Figure 1: Panel A: organic secular oscillation of the population (`205 → 213 → 126 → 156 → 174 → 218`) driven by the `G2` legacy wave (`183` cumulative deaths) and subsequent reproductive rebound (`+326` births). Panel B: steady expansion of the causal graph (`1,153` events, `582` edges, `0` broken, causal ratio `45.8%`) and vocational mobility (`97` autonomous career shifts).*

### 1.1 Complete Generational Series (`G0_1200 → G5_1325`) from `CS-04_125_years.timeline`

| Generation | Tick | Year | Population | Born / Legacies | Marriages | Events (`Edges`) | Causal Ratio | Docs / Voc. Var. | Techs / Mats (`Obs.`) | Monum. (`Forg.`) / Disp. | Cost (`ms/year`) |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---:|
| **`G0_1200`** | `0` | `1200` | `205` | `0` / `0` | `11` | `2` (`1`) | `1.000` | `0` / `0` | `1` / `0` (`0`) | `1` (`0`) / `0` | `0.00` |
| **`G1_1225`** | `876,000` | `1225` | `213` | `55` / `47` | `41` | `186` (`60`) | `0.387` | `5` / `8` | `5` / `4` (`0`) | `2` (`0`) / `1` | `5.75` |
| **`G2_1250`** | `1,752,000` | `1250` | **`126`** | `104` / `183` | `24` | `470` (`165`) | `0.353` | `13` / `27` | `13` / `9` (`2`) | `3` (`0`) / `2` | `7.08` |
| **`G3_1275`** | `2,628,000` | `1275` | `156` | `161` / `210` | `42` | `649` (`278`) | `0.408` | `22` / `39` | `22` / `17` (`2`) | `4` (**`2`**) / `3` | `7.93` |
| **`G4_1300`** | `3,504,000` | `1300` | `174` | `232` / `263` | `44` | `875` (`416`) | `0.433` | `29` / `60` | `30` / `25` (`5`) | `5` (**`3`**) / `4` | `9.05` |
| **`G5_1325`** | **`4,380,000`** | **`1325`** | **`218`** | **`326` / `313`** | **`57`** | **`1,153` (`582`)** | **`0.458`** | **`37` / `97`** | **`38` / `31` (`7`)** | **`6` (`4`) / `5`** | **`9.94`** |

The demographic trough in **`G2` (`1250`: `126` inhabitants)** faithfully reproduces a classic phenomenon in historical demography known as a *cohort echo* (Turchin & Nefedov, 2009): the initial founding cohort of `205` young adults (aged `30–59` at `T = 0`) simultaneously enters advanced old age between `1225` and `1250`, triggering `136` deaths over twenty-five years (`47 → 183`). Far from collapsing toward extinction, the population self-stabilizes across the next three generations (`126 → 156 → 174 → 218`), while the causal density of the historical graph climbs monotonically from `35.3%` to **`45.8%`** (`582` directed edges, `0` broken, `48` *Union-Find* narrative chapters).

---

## 2. Monument Forgetting (~`50` Years), Technical Loss, and Rediscovery

![Fig. 2: Technical Loss-and-Rediscovery Arc and Cultural Drift at 125 Years](images/cs_04_fig02_olvido_monumental_perdida_y_redescubrimiento.svg)
*Figure 2: Panel A: verified sequence of invention (`1200`), loss by workshop fire (`1250`), and organic rediscovery (`1275`) of the Oakhaven Hydraulic Press, alongside cultural drift and extinction indicators. Panel B: trajectory of `38` technologies, `31` materials, and `7` obsolete technologies up to `1,650 °C` induction furnaces in `1323`.*

### 2.1 Empirical Law of Monument Authorship Forgetting (`monuments_summary`)

In [`CS-04_125_years.monuments_summary`](../../../../data/v2_aethelgard_longitudinal_report.json), living authorship memory across Aethelgard's `6` monuments exhibits a remarkably sharp empirical boundary at **`~50` years (`2` generations)** separating living communicative memory from institutional forgetting:

| # | Year | Monument Name | Dedicated To | Age in `1325` | Authorship Status (`1325`) |
|---:|---:|---|---|---:|---|
| 1 | `1200` | *Arch of the River Press* | `Bruno` | `125` years | 🌫️ **`author_forgotten = true`** |
| 2 | `1225` | *Generation 2 Memorial Milestone (Year 1225)* | `Hassan` | `100` years | 🌫️ **`author_forgotten = true`** |
| 3 | `1250` | *Generation 3 Memorial Milestone (Year 1250)* | `Hugo` | `75` years | 🌫️ **`author_forgotten = true`** |
| 4 | `1275` | *Generation 4 Memorial Milestone (Year 1275)* | `Joel` | `50` years | 🌫️ **`author_forgotten = true`** |
| 5 | `1300` | *Generation 5 Memorial Milestone (Year 1300)* | *Aethelgard (collective milestone)* | `25` years | ✅ **`author_known = true`** *(cited by `Ernesto 28`)* |
| 6 | `1325` | *Generation 6 Memorial Milestone (Year 1325)* | *Aethelgard (collective milestone)* | `0` years | ✅ **`author_known = true`** |

### 2.2 Loss, Rediscovery, and Technological Frontier Cycle (`1200 → 1323`)

```mermaid
flowchart LR
    G0["G0 · Year 1200<br/>Invention: Hydraulic Press<br/>(river wheel + iron press · 40 °C)<br/>+ Arch of the River Press"] --> G2["G2 · Year 1250 (126 NPCs)<br/>knowledge_loss<br/>Generational workshop fire<br/>+ 1 individual skill lost<br/>+ 2 obsolete techs"]
    G2 --> G3["G3 · Year 1275<br/>rediscovery (ORGANIC)<br/>Rediscovery of the press<br/>25 years ahead of G4 fallback<br/>River Arch author already forgotten"]
    G3 --> G5["G5 · Year 1323 (38 techs · 7 obs.)<br/>Xavi 52: Gen 3 Laminate (800.5 °C) [evt_4309920_1129]<br/>Gen 4 Induction Furnace v3 (1,650 °C) [evt_4309920_1130]<br/>Mentorship → Blas 26 [evt_4309920_1131]"]
```

This cycle reproduces two central dynamics in the history of technology: the **Tasmanian effect** of losing complex techniques during demographic bottlenecks (Henrich, 2004) and **Schumpeterian creative destruction** (Schumpeter, 1942), evidenced by the **`7` obsolete technologies** superseded by superior iterations culminating in `Xavi 52`'s high-temperature metallurgy in `1323`. In parallel, the cultural sphere exhibits its first **extinction of a traditional practice (`extinct_practices = 1`)**, offset by `6` emergent practices (`7` active) and **`23` accumulated reinterpretations**, raising historical diversity to an all-time record of **`17` event types**.

---

## 3. Dynastic Tree of the `Thorne Family` (`8` Generations) and LLM Synthesis

The Year `1325` historical catalog places the **`Thorne Family`** (which began at `T = 0` with `7` founders) as Aethelgard's deepest dynasty: **`44` living members, `17` recorded deceased ancestors, `8` levels of genealogical depth, and `179` traceable events (`grounding_passed = true`)**.

```mermaid
graph TD
    R["G1 · Ronald & Remedios ✝"] --> BR["G2 · Braulio ✝"]
    R --> JA["G2 · Jarek ✝"]
    R --> NA["G2 · Nalia ✝"]
    BR --> PAU1["G3 · Pau"]
    JA --> AU["G3 · Aurelia ✝"]
    JA --> CO["G3 · Cosme ✝"]
    NA --> CE["G3 · Celia ✝ (74y · Baker)"]
    NA --> DA["G3 · Darío ✝ (75y · Glassmaker)"]
    AU --> IK["G4 · Iker ✝ (69y · Ford Lookout)"]
    AU --> OL["G4 · Olaya ✝ (78y · Customs)"]
    CE --> J9["G4 · Joel 9 ✝ (75y · Innkeeper)"]
    IK --> G5A["G5–G8 (1318–1325) · 44 Living<br/>Pau · Hugo · Brais (Cabinetmaker→Customs + faction shift)<br/>Eloi · Ernesto 28 (Ashlar Stonemason · TTR 0.7656)"]
    OL --> G5A
    J9 --> G5A
```

![Fig. 3: LLM Editorial Synthesis at 125 Years (12.94× TTR) and Record Diversity (17 Types)](images/cs_04_fig03_dinastia_thorne_y_sintesis_llm_125_anos.svg)
*Figure 3: Panel A: lexical richness jump across all 3 `command-a` probes in Year `1325` (`5.12×` in the Thorne genealogy and `12.94×` in the global chronicle, with `98.5%` editorial compression). Panel B: epistemic certainty bands over `1,153` events (`95.4%` confirmed), all `17` event types, and traceability of `Brais`'s vocational and political mobility in `1318`.*

```mermaid
sequenceDiagram
    autonumber
    participant C as Chronicler (Year 1325)
    participant E as Ernesto 28 (Thorne Family · command-a)
    participant H as WorldHistorian (§16 + Gate)

    C->>E: whisper: "After 5 generations, what is remembered of monuments and the Thorne Family?"
    E-->>C: [TTR 0.7656 · 2.21 s] Cites Gen 5 Memorial Milestone (1300) and lineage dilution
    C->>H: generate_family_history("Familia Thorne", style="genealogia", use_llm=True)
    H-->>C: [llm_verified · 14 citations · 32.9→1.4 KB · TTR +412.3%] Mobility of Brais in 1318
    C->>H: generate_global_chronicle(125y, style="cronica", use_llm=True)
    H-->>C: [llm_verified · 11 citations · 91.7→1.3 KB · TTR 12.94×] Xavi 52 & 1,650 °C Furnace
```

### 3.1 Results and Verbatim Excerpts of the 3 `command-a` Probes (`Year 1325`)

| Live Probe (`Year 1325`) | Base TTR | LLM TTR | Factor / Gain | Compression (chars) | `[evt]` Citations | Latency | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| **`dynasty_dialogue` (`Ernesto 28`)** | — | **`0.7656`** | G5 Dialogue | `358` chars | Cites *Gen 5 Milestone* | `2,210.28 ms` | ✅ Live |
| **`CS04_dynasty` (`Thorne Family`)** | `0.0915` | **`0.4688`** | **`5.12×` (`+412.3%`)** | `32,874 → 1,361` (`-95.9%`) | **`14`** | `7,430.96 ms` | ✅ `1.00` |
| **`CS04_chronicle_125y` (`global`)** | `0.0406` | **`0.5254`** | **`12.94×` (`+1,194%`)** | `91,746 → 1,332` (`-98.5%`) | **`11`** | `7,548.18 ms` | ✅ `1.00` |

> **Live Dialogue with `Ernesto 28` (*Master Ashlar Stonemason*, `Thorne Family`, `1325`):**  
> *"The old monuments, such as the Generation 5 Memorial Milestone, remind us of our valley's growth and resilience. As for the Thorne Family, it is said they were pioneers in the art of stonemasonry, though their lineage has grown diluted over time..."*

> **Verified Genealogy of the `Thorne Family` (`CS04_dynasty`, `14` citations, `grounding = 1.00`):**  
> *"In the year 1318, Pau `[evt_4134720_1061]` and Hugo `[evt_4134720_1065]` of the Thorne Family reached the 'master' life stage in their crafts as tool-forging blacksmiths, while Celia `[evt_4134720_1063]` did so as head innkeeper and tavern-keeper. That same year, Brais `[evt_4134720_1067]` shifted his vocation from cabinetmaker and master carpenter to customs appraiser and manager `[evt_4134720_1067]`, and also changed political faction, leaving the artisans' guild to join the merchant chamber `[evt_4134720_1068]`."*

> **Global Chronicle at `125` Years (`CS04_chronicle_125y`, `11` citations, `grounding = 1.00`):**  
> *"In the year 1323, Xavi 52 discovered and validated a new material, 'Water-Iron-Copper Composite Laminate (Gen 3) #31', with a thermal resistance of 800.5 °C and a fracture rate of 0.02 `[evt_4309920_1129]`. That same year, Xavi 52 also functionally validated the technology 'Iron-Copper-Graphite Ultra-Refractory Ceramic Electric Induction Furnace (Gen 4) v3', with an efficiency of 0.72 and a thermal ceiling of 1650 °C `[evt_4309920_1130]`. Blas 26 replicated and adopted this technology via mentorship `[evt_4309920_1131]`."*

---

## 4. Methodological Transparency and Critical Observations in `CS-04`

1. **Explicit instrumentation of the initial technological seed vs. organic rediscovery:** `run_cs04_125_years()` seeds the *Oakhaven Hydraulic Press* and its monument *Arch of the River Press* at `G0` (`tick 10`) to guarantee a traceable artifact across `5` generations, and triggers the workshop-fire loss at `G2` (`1250`). Crucially, the engine **organically rediscovered the technique in `G3` (`1275`)** during the autonomous compression cycle—`25` years before the conditional fallback hook `if g == 4 and maturity == "lost"`—confirming the simulator's genuine rediscovery capability.
2. **Why `CS-04` achieves the series-low `9.94 ms/year`:** by advancing in `5` long `25`-year blocks with only `5` hydrated agents (compared to `11` in `CS-03` and cold-archive rotation starting above `1,200` events in `CS-05`), `CS-04` minimizes per-interval boundary overhead (`248.5 ms` per `25`-year generation).
3. **Onomastic deduplication (`Joel 9`, `Ernesto 28`, `Xavi 52`):** from the third generation onward, the dynamic name generator appends ordinal suffixes to prevent homonym collisions in the global `ws.npcs` dictionary and in forensic `[evt_...]` citations. In future releases, a system of compound surnames or geographic epithets (*"Ernesto of the Quarry"*) will preserve key uniqueness with greater literary naturalness.

---

## 5. Direct Traceability to Source Code and Dataset

- **Implementation of `CS-04`:** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L827-L956) (`run_cs04_125_years`).
- **Official empirical dataset (`CS-04_125_years`):** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).
- **Evaluated engines:** [`core/generational_continuity.py`](../../../../core/generational_continuity.py) (monuments, authorship forgetting, practices, and disputes), [`core/science_invention_engine.py`](../../../../core/science_invention_engine.py) (`mark_technology_lost`, `rediscover_technology`, obsolescence), [`core/kinship_engine.py`](../../../../core/kinship_engine.py), and [`core/world_historian.py`](../../../../core/world_historian.py#L474-L544) (`_build_causal_chapters`) / [`generate_family_history`](../../../../core/world_historian.py#L796).
- **Five-generation and rediscovery test suites:** [`tests/test_bloque12_emergent_history.py`](../../../../tests/test_bloque12_emergent_history.py) · [`tests/test_bloque15_historian_demo_studio.py`](../../../../tests/test_bloque15_historian_demo_studio.py) · [`tests/test_bloque16_pfc_100_closure.py`](../../../../tests/test_bloque16_pfc_100_closure.py).

---

## 6. Scientific References

1. **Assmann, J. (2008).** *Communicative and Cultural Memory*. In A. Erll & A. Nünning (Eds.), *Cultural Memory Studies: An International and Interdisciplinary Handbook* (pp. 109–118). De Gruyter. [https://doi.org/10.1515/9783110207262.2.109](https://doi.org/10.1515/9783110207262.2.109)
2. **Halbwachs, M. (1950).** *La Mémoire collective*. Presses Universitaires de France.
3. **Nora, P. (1989).** *Between Memory and History: Les Lieux de Mémoire*. Representations, 26, 7–24. [https://doi.org/10.2307/2928520](https://doi.org/10.2307/2928520)
4. **Turchin, P., & Nefedov, S. A. (2009).** *Secular Cycles* (Multi-secular demographic cycles and population bottlenecks). Princeton University Press.
5. **Henrich, J. (2004).** *Demography and Cultural Evolution: How Adaptive Cultural Processes Can Produce Maladaptive Losses — The Tasmanian Case*. American Antiquity, 69(2), 197–214. [https://doi.org/10.2307/4128416](https://doi.org/10.2307/4128416)
6. **Schumpeter, J. A. (1942).** *Capitalism, Socialism and Democracy* (Technological obsolescence and creative destruction). Harper & Brothers.
7. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves*. Free Press.
8. **Mokyr, J. (2002).** *The Gifts of Athena: Historical Origins of the Knowledge Economy*. Princeton University Press.
9. **Boyd, R., & Richerson, P. J. (1985).** *Culture and the Evolutionary Process*. University of Chicago Press.
10. **Cavalli-Sforza, L. L., & Feldman, M. W. (1981).** *Cultural Transmission and Evolution: A Quantitative Approach*. Princeton University Press.
11. **Tarjan, R. E. (1975).** *Efficiency of a Good But Not Linear Set Union Algorithm* (*Union-Find* causal chapter clustering). Journal of the ACM, 22(2), 215–225. [https://doi.org/10.1145/321879.321884](https://doi.org/10.1145/321879.321884)
12. **Preston, S. H., Heuveline, P., & Guillot, M. (2001).** *Demography: Measuring and Modeling Population Processes*. Blackwell.
13. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien*. Librairie Armand Colin.
14. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
15. **Templin, M. C. (1957).** *Certain Language Skills in Children* (*Type-Token Ratio*, TTR). University of Minnesota Press.
16. **Braudel, F. (1958).** *Histoire et Sciences sociales: La longue durée*. Annales. Économies, Sociétés, Civilisations, 13(4), 725–753. [https://doi.org/10.3406/ahess.1958.2781](https://doi.org/10.3406/ahess.1958.2781)

---

[⬅️ CS-03: 25-Year Horizon (1 Generation)](03_horizonte_25_anos_primera_generacion_y_herencia.md) · [🏠 Longitudinal Studies Index](README.md) · [▶️ CS-05: 300-Year Horizon & Twin Worlds](05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · [📚 Series V2 Index](../README.md) · [🏠 Main README](../../../../README.en.md)
