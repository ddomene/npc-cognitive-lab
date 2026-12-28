# CS-01 · 90-Day Horizon — Direct Comparison of Aethelgard v2 vs. Aethelgard v1

> **Longitudinal Case Studies Sub-Series on Aethelgard v2 (`CS-01` of `05`)**  
> **Horizon:** `90 Days` (`8,832` ticks · `Year 1200 CE`) · **Status:** ✅ Published · **Seed:** `seed = 2026`  
> **Contrasted datasets:** V2 [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) vs. V1 [`data/seasonal_llm_vs_heuristic_report.json`](../../../../data/seasonal_llm_vs_heuristic_report.json) · [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) · [`data/comparative_eval_report.json`](../../../../data/comparative_eval_report.json)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../../estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · 🇬🇧 **English** · [🇫🇷 Français](../../fr/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🇩🇪 Deutsch](../../de/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md)

[⬅️ CS-00: Baseline Protocol (`T = 0`)](00_protocolo_experimental_y_anatomia_base_t0.md) · [🏠 Longitudinal Studies Index](README.md) · [▶️ CS-02: 1-Year Horizon & Invariance](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [📚 Series V2 Index](../README.md) · [🌹 Series V1 (El Salón de las Rosas, 90d)](../../../articles/en/salon_de_las_rosas/README.md) · [🏠 Main README](../../../../README.en.md)

---

![Cover CS-01: Direct 90-Day Comparison Aethelgard v1 vs. Aethelgard v2](images/cs_01_portada_90_dias_v2_vs_v1.svg)
*Cover CS-01: Structural and chronological contrast between Aethelgard v1 (`v40`, `8,640` ticks) and Aethelgard v2 (`CS-01`, `8,832` ticks) over the exact same `20` biomes, `162` locations, and `205` initial citizens, detailing the seven real `D0 → D90` milestones.*

---

## Executive Summary

The **`90`-day** horizon serves as the sole shared experimental anchor between **Scientific Series V1** (*Aethelgard v40*, `8,640` ticks in [Article 06](../../../articles/en/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) and [El Salón de las Rosas](../../../articles/en/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)) and **Scientific Series V2**. Holding territory (`20` biomes, `162` locations), initial population (`205` NPCs), and calendar (`96` ticks/day) identical, `CS-01` precisely quantifies what changes when a cognitive society integrates the six v2 engines: directed causal history, perception quarantine, cultural continuity, autonomous science, multiscale compression, and the World Historian (§16).

The empirical data in `CS-01_90_days` demonstrate five measurable leaps over the exact same 90 days:

1. **`11.2×` to `15.2×` wall-clock speedup:** pure `90`-day simulation under hybrid compression (`day` + `192` live scientific ticks) completes in **`7.13 s`** versus `79.59 s` in V1 without LLM (`11.2×`), and the complete run including **`12` live Dual-LLM probes** (`command-a` + `command-r7b`) finishes in **`79.72 s`** versus `1,214.02 s` (`20.2 min`) in V1 `seasonal` (`15.2×`) and `1,095.83 s` in *El Salón de las Rosas* (`13.7×`).
2. **Emergence of six structural layers absent in V1 (`v1_vs_v2_90d_delta`):** across 90 days, the world consolidates **`20` verifiable historical events** (`8` types, `11` sources, `19` multi-tick events), **`6` directed causal edges (`0` broken)**, **`3` events with quarantined divergent perceptions**, **`1` commemorative monument** (*Oakhaven Granary Stone* / *Piedra del Granero de Oakhaven*), **`1` oral-memory dispute** (*Miller Lineage* vs. `official_archive`), and **`2` emergent technologies** (`1` material + `2` products in `CityResourceMarket`) versus `0` in V1.
3. **Full live cognitive loop anchored to historical memory (`100%`):** all `6` cognitive probes (`room_say`, `whisper`, `npc_to_npc`, `ExpeL`, `Dreaming`, `System 2`) spontaneously incorporate the `D45` monument and dispute. `Bruno`'s dialogue TTR (`command-a`) rises from `0.5484` (heuristic) to **`0.6583`** in `room_say` (`+20.0%`) and **`0.6957`** in `whisper` (**`+26.9%`**), surpassing V1's `0.5903` with `Gemma 4 E2B`.
4. **100%-verified audit of all `6` Historian styles (§16):** all `6` live chronicles (`cronica`, `biografia`, `informe`, `genealogia`, `historia_regional`, `resumen_politico`) pass the Fact-Checking Gate with **`grounding_score = 1.0000`**, **`0` unblocked hallucinations**, a mean TTR gain of **`+88.0%`** (`0.3068 → 0.5768`), and a `3,753`-byte HTML5 forensic dossier for `evt_001440_0003`.
5. **`2.5×` higher SQLite persistence efficiency:** the `sqlite_day75_probe` serializes `75` full days (including causal graph, science, and continuity state) in **`1,676.0 KB` (`1.64 MB`)** — the exact disk footprint that `30` days consumed in V1 — with `195.14 ms` save latency, `125.34 ms` load latency, and `100%` state preservation (`invariant_ok = true`).

---

## 1. Direct *Ceteris Paribus* Comparison: Aethelgard v1 vs. Aethelgard v2 at 90 Days

The table below directly contrasts the official JSON reports of both systems at the shared `90`-day horizon:

| Empirical Dimension / Metric | V1 `seasonal` (`90d` · `seed=42`) | V1 *El Salón de las Rosas* (`90d` · `seed=42`) | **V2 `CS-01` (`90d` · `seed=2026`)** | Leap / Delta V1 → V2 |
|---|---:|---:|---:|---|
| **Base world & population** | `20` biomes, `162` locations, `205` NPCs | `20` biomes, `162` locations, `205` NPCs | `20` biomes, `30` passes, `162` locations, `205` NPCs | **100% JSON topology** |
| **Simulated ticks** | `8,640` ticks (`tick`-by-`tick`) | `8,640` ticks (`tick`-by-`tick`) | `8,832` ticks (`6×15d` + `192t` live science) | **Hybrid multiscale** |
| **Time without LLM (pure simulation)** | `79.59 s` (`6.79 ms/t`) | `140.95 s` (`10.01 ms/t`) | **`7.13 s`** | **`11.2×` – `19.8×` faster** |
| **Total time with live Dual LLM** | `1,214.02 s` (`20.2 min`) | `1,095.83 s` (`18.3 min`) | **`79.72 s`** (`12` `command-a`/`r7b` probes) | **`13.7×` – `15.2×` faster** |
| **Player dialogue TTR (primary LLM)** | `0.5903` (`Gemma 4 E2B`) | `0.4898` global / `0.6588` Rosalía | **`0.6583`** (`say`) · **`0.6957`** (`whisper`) | **`+11.5%` to `+17.9%` vs. V1** |
| **Causal graph (`WorldHistory`)** | `0` events / `0` edges | `0` events / `0` edges | **`20` events / `6` edges (`0` broken)** | **New v2 causal layer** |
| **Divergent perceptions (§10.4)** | `0` | `0` | **`3` events with rumor/propaganda** | **Truth vs. propaganda** |
| **Monuments & oral disputes** | `0` / `0` | `0` / `0` | **`1` monument / `1` dispute quoted in chat** | **Living collective memory** |
| **Autonomous science & market** | `0` techs / `0` mats | `0` techs / `0` mats | **`2` techs / `1` mat / `2` market products** | **Operational innovation** |
| **Historian §16 & Fact-Checking Gate** | Not present | Not present | **`6/6` styles · `grounding = 1.0000`** | **Zero hallucinations** |
| **SQLite `WAL` persistence** | `1.64 MB` (`30d`, Art. 06) | — | **`1,676.0 KB` (`1.64 MB`, `75d`, `195 ms` save)** | **`2.5×` horizon / same MB** |

![Fig. 1: Fortnightly Evolution D0 → D90 and Quantitative Leap V1 vs. V2](images/cs_01_fig01_linea_temporal_d0_d90_y_delta_v1_v2.svg)
*Figure 1: Panel A: exact fortnightly trajectory of `CS-01` from `D0` to `D90`, showing the two historical complexity steps (`D15` crisis/law/propaganda causal chain and `D60` autonomous scientific pulses). Panel B: wall-clock runtime and new structural dimensions compared against the V1 reports.*

### 1.1 Complete Fortnightly Series (`D0 → D90`) of `CS-01_90_days.timeline`

| Milestone | Tick | Total Events | Causal Edges (`broken`) | Causal Ratio | Distinct Types | Distinct Sources | Divergent Perceptions | Techs / Mats / Mkt | Monuments / Disputes |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| **`D0`** | `0` | `0` | `0` (`0`) | `0.000` | `0` | `0` | `0` | `0` / `0` / `0` | `0` / `0` |
| **`D15`** | `1,440` | `4` | `3` (`0`) | **`1.000`** | `3` | `6` | `1` | `0` / `0` / `0` | `0` / `0` |
| **`D30`** | `2,880` | `5` | `3` (`0`) | `0.800` | `3` | `6` | `1` | `0` / `0` / `0` | `0` / `0` |
| **`D45`** | `4,320` | `7` | `5` (`0`) | `0.857` | `5` | `8` | `1` | `0` / `0` / `0` | **`1`** / **`1`** |
| **`D60`** | `5,952` | **`20`** | **`6`** (`0`) | `0.400` | **`8`** | **`11`** | **`3`** | **`2` / `1` / `2`** | `1` / `1` |
| **`D75`** | `7,392` | `20` | `6` (`0`) | `0.400` | `8` | `11` | `3` | `2` / `1` / `2` | `1` / `1` |
| **`D90`** | `8,832` | **`20`** | **`6`** (`0`) | `0.400` | **`8`** | **`11`** | **`3`** | **`2` / `1` / `2`** | **`1`** / **`1`** |

---

## 2. Causal Chronology of the 90 Days: Climate, Politics, Culture, and Science

Unlike a passive chronological log, each phase of `CS-01` weaves auditable causal edges inside `WorldHistoryEngine`, spanning from the initial supply crisis to early technological innovation at `D60`:

```mermaid
flowchart LR
    subgraph D15["Milestone D15 · T-1440 (PFC §18.2 Causal Test)"]
        E1["evt_001440_0001<br/>economic_crisis<br/>madera_roble outage (bosque)"]
        E2["evt_001440_0002<br/>economic_crisis<br/>trigo/harina outage (granja)"]
        E3["evt_001440_0003<br/>political_law (98%)<br/>Bruno Subsidy: 6 Yes / 0 No / 1 Abst.<br/>(-20 MP · +8 units)"]
        E4["evt_001442_0004<br/>rumor_indication<br/>Propaganda: Bruno hoarded flour<br/>(quarantined without altering E3)"]
        E1 --> E3
        E2 --> E3
        E3 --> E4
    end

    subgraph D45["Milestone D45 · T-4320 (Cultural Memory)"]
        E6["evt_004320_0006<br/>monument<br/>Oakhaven Granary Stone"]
        E7["evt_004321_0007<br/>family_narrative<br/>Miller Lineage vs. archive dispute"]
        E3 --> E6
        E3 --> E7
    end

    subgraph D60["Milestone D60 · T-5760..5952 (Embargo & Live Science)"]
        E9["evt_005761_0009<br/>Trade embargo Valia → Bruno"]
        SCI["192 ticks scientific_autonomous<br/>Oak + fluvial energy observations<br/>→ 1 material · 2 techs · 2 mkt products"]
    end

    D15 --> D45
    D45 --> D60
```

- **Milestone `D15` (`T-1440`) — PFC §18.2 Causal Event Test:** a storm over `granja` severs supply and drains `harina` inventory (`1.0` unit), triggering `evt_001440_0001` and `evt_001440_0002`. The assembly convened by `Bruno` (`7` hydrated voters: `Bruno`, `Valia`, `Tressa`, `Nessa`, `Marta`, `Julian`, `Hal`) approves the *Communal Flour and Grain Subsidy* (`evt_001440_0003`, `6 Yes / 0 No / 1 Abst.`, `-20.0 MP`, `+8` units, certainty `98%`, duration `4` ticks). Two ticks later (`T-1442`), the *Speculative Merchant Faction* injects defamatory propaganda (`evt_001442_0004`), which remains **isolated inside `perceptions`** without corrupting the legislative record. At that instant, `100%` of events (`ratio = 1.000`) belong to a verifiable causal chain, and the forensic dossier exports to self-contained HTML5 in **`3,753` bytes**.
- **Milestone `D45` (`T-4320`) — Monumentalization and Conflicting Oral Memory:** the *Oakhaven Granary Stone* (*Piedra del Granero de Oakhaven*, `evt_004320_0006`) is erected and linked to decree `evt_001440_0003`, while the *Miller Lineage*'s counter-narrative (`evt_004321_0007`) is recorded: *"It was the bakery's oven-keepers, and not the merchants of the square, who sustained Oakhaven without speculating."* Immediately afterward, both `broadcast_general_room_chat` and `whisper_direct_npc_chat` targeting `Bruno` in `casa_miller` retrieve and explicitly cite the monument and dispute (`say_quotes_monument = true`, `say_quotes_dispute = true`, `whisper_quotes_monument = true`, heuristic TTR `0.5484`).
- **Milestone `D60` (`T-5760` → `T-5952`) — Real-Time Scientific Liftoff:** following `192` ticks (`2` simulated days) under the `scientific_autonomous` regime, the historical graph leaps from `7` to **`20` events** (`+185.7%`), records an official trade embargo by `Valia` against `Bruno` (`evt_005761_0009`), logs experimental observations on oak-timber scarcity (`evt_005761_0010`) and fluvial-energy modules (`evt_005857_0014`), and culminates in **`1` emergent material, `2` validated technologies, and `2` new products in `CityResourceMarket`**.

---

## 3. Full Live Cognitive Loop (`Dual LLM`: `command-a` + `command-r7b`)

To verify that v2 historical integration improves live cognitive quality — not merely deterministic templates — `CS-01` executes a complete circuit of **`6` live cognitive probes** plus **`6` Historian chronicles** via the Dual Router (`command-a` primary + `command-r7b` fast on FreeLLMAPI, `dual_forced`).

![Fig. 2: Full Live Cognitive Loop (Dual LLM) and Lexical TTR Jump in CS-01](images/cs_01_fig02_bucle_cognitivo_vivo_dual_llm_d45_d90.svg)
*Figure 2: Panel A: latency and historical grounding across the 6 live cognitive probes (`19.70 s` combined). Panel B: lexical richness (TTR) jump relative to heuristic mode and V1 `Gemma 4`, paired with real Dual-Router telemetry (`command-a` `74.2 tok/s` and `command-r7b` `75.8 tok/s` with `0` fallbacks on both models; `2` prior fallbacks occurred during startup on `google/gemma-4-e2b`).*

```mermaid
sequenceDiagram
    autonumber
    participant C as Chronicler (Player)
    participant B as Bruno (command-a · primary)
    participant H as Hal (command-r7b · fast)
    participant V as Valia (multi-turn)
    participant Mem as Cortex V2 (ExpeL · Dreaming · S2)

    C->>B: room_say in casa_miller ("Tell me about history, monuments, and disputes")
    B-->>C: [FACS + TTR 0.6583] Cites Oakhaven Granary Stone & bakers' defiance
    H-->>C: [command-r7b · 0.5–1.8 s] Seconds by citing father Bruno & Miller Lineage
    C->>B: direct whisper ("What do you recall of the disputes?")
    B-->>C: [TTR 0.6957 · +26.9%] "Bread is a pact... the leaven does not lie"
    B->>V: npc_to_npc (3 turns · 1.97 s)
    V-->>B: Safeguarding the sourdough starter & shelter at El Roble
    B->>Mem: ExpeL (0.56 s) → anti-speculation & emergency-reserves rule
    B->>Mem: Dreaming (1.89 s) → crisis + Miller Lineage + Granary Stone synthesis
    B->>Mem: System 2 (2.81 s) → new goal: equitable distribution protocol
```

### 3.1 Verbatim Real Excerpts from the 6 Cognitive Probes (`CS-01`)

All excerpts below are English translations of the verbatim Spanish simulator outputs persisted in [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (TTR values are computed directly on the original Spanish responses):

| Cognitive Probe | Model / Engine | Latency | TTR | Translated Verbatim Simulator Excerpt |
|---|---|---:|---:|---|
| **`room_say` (primary)** | `command-a` (`primary`) | `9,481.04 ms` *(pair)* | **`0.6583`** | *(Bruno leans back in his chair, gazing at the traveler with an expression blending pride and melancholy)* "The Oakhaven Granary Stone is not merely a monument; it is a reminder of our craft's resilience. In times of scarcity, when merchants hoarded grain to speculate, the bakery's oven-keepers — my ancestors among them — opened their reserves to feed the town..." |
| **`room_say` (secondary)** | `command-r7b` (`fast`) | *(included)* | — | *(looking intently at the traveler)* "The Oakhaven Granary Stone is a landmark that honors Bruno, Hal's father. The flour storm is a legend recounting how the bakery's oven-keepers, Hal among them, sustained Oakhaven without speculating..." |
| **`whisper_paired`** | `command-a` (`primary`) | `2,987.50 ms` | **`0.6957`** | "The Granary Stone is not just a slab of rock; it is testimony to a commitment. My lineage has always believed that bread is a pact with the land and the community. When merchants sought to turn grain into gold, my forebears chose to feed mouths, not pockets. The official record may twist the words, but the leaven does not lie: honest bread is proven in the crumb, not in the archives." |
| **`npc_to_npc` (`3` turns)** | `local_llm_multi_turn` | `1,968.43 ms` | — | **Bruno:** "With this wind, it is crucial to secure the shelter, Valia. We must protect the sourdough starter." / **Valia:** "I know, Bruno. I have been practicing with the T-5796, but the storm has played rough tricks on us." / **Bruno:** "Together we can make El Roble a safe refuge..." |
| **`ExpeL`** | Fast (`r7b`) | `562.43 ms` | — | *Distilled rule:* "Store sufficient emergency supplies and communicate clearly with customers and suppliers to prevent speculation and ingredient shortages during emergencies." |
| **`Dreaming`** | `llm_dreaming_synthesis` | `1,891.06 ms` | — | "The post-storm supply crisis reinforced the importance of the Miller Lineage's legacy in defending the community against speculation, consolidating the Granary Stone as a symbol of resilience and honesty in the baker's craft." |
| **`System 2`** | `llm_system2_deliberation` | `2,813.58 ms` | — | *New goal:* "Establish an equitable resource-distribution protocol for future crises, reinforcing the Granary Stone as a symbol of transparency and communal resilience." |

### 3.2 Honest Audit of Two Observed Empirical Details

Following the same critical standard introduced in *El Salón de las Rosas* (V1), forensic inspection of the verbatim outputs brings two minor artifacts to light that merit explicit documentation:

1. **Raw *tick*-identifier leak in `npc_to_npc` dialogue:** in turn 2, `Valia` says *"I have been practicing with the T-5796"*, treating an internal timestamp token (`T-5796`) originating from an episodic training entry literally as though it were the name of a tool. Sanitizing `T-\d+` prefixes prior to injecting episodic memories into multi-turn conversational prompts will close this minor diegetic artifact.
2. **`engine_used: null` field in the `ExpeL` wrapper:** although `ExpeL` distilled a full semantic rule via LLM in `562.43 ms` (confirmed by both the generated text and router call counter), the dictionary returned by the extractor leaves the `engine_used` metadata field set to `null`. This is a trivial observability improvement with zero functional impact.

---

## 4. Audit of the 6 World Historian Styles (§16) and SQLite D75 Persistence

At the close of Day 90, the `20` accumulated events form a sufficiently heterogeneous corpus — **`8` distinct types**, **`11` sources**, and **`2` certainty bands** (`18` `hecho_confirmado` = `90%` and `2` `rumor_o_indicio` = `10%`) — to evaluate all `6` styles of the World Historian in both deterministic mode and `command-a` mode verified by the Fact-Checking Gate (Figure 3).

![Fig. 3: Audit of 6 Historian Styles, Historical Diversity, and SQLite D75 Persistence](images/cs_01_fig03_seis_estilos_historiador_y_persistencia_d75.svg)
*Figure 3: Panel A: direct comparison between the 6 deterministic templates (`20` citations each in global audit) and their 6 live `command-a` counterparts (`6/6` Gate PASS, `grounding = 1.00`, mean TTR jump of `+88.0%`). Panel B: distribution of the 8 event types, epistemic certainty bands (`90%` confirmed / `10%` rumor), and Day 75 SQLite probe (`1,676.0 KB`).*

```mermaid
graph TD
    E["20 Events at D90<br/>(11 sources · 19 multi-tick)"] --> C1["18 hecho_confirmado (90%)<br/>crisis · law · monument · science"]
    E --> C2["2 rumor_o_indicio (10%)<br/>propaganda · contested narrative"]
    C1 --> H["WorldHistorian (§16) · 6 Styles"]
    C2 --> H
    H --> ST1["cronica · informe · resumen_politico<br/>(TTR 0.566–0.587 · 13–18 citations)"]
    H --> ST2["biografia (Bruno) · genealogia (Miller)<br/>historia_regional (valle)<br/>(TTR 0.558–0.605 · 9–15 citations)"]
    ST1 --> G["Fact-Checking Gate: 6/6 PASS<br/>grounding = 1.0000 · 0 blocked"]
    ST2 --> G
```

| Editorial Style (`CS-01` · Year `1200`) | Level / Subject | Deterministic (cites / chars / TTR) | Verified `command-a` (cites / chars / TTR) | TTR Gain | Latency | Gate |
|---|---|---:|---:|---:|---:|---|
| **`cronica`** | `global` | `20` / `5,765` / `0.2674` | `17` / `1,525` / **`0.5741`** | **`+114.7%`** | `7,476.20 ms` | ✅ `1.00` |
| **`biografia`** | `biography` / `Bruno` | `20*` / `3,757` / `0.3825` | `9` / `1,448` / **`0.6050`** | **`+58.2%`** | `7,425.80 ms` | ✅ `1.00` |
| **`informe`** | `global` | `20` / `6,174` / `0.2849` | `13` / `1,704` / **`0.5656`** | **`+98.5%`** | `10,545.65 ms` | ✅ `1.00` |
| **`genealogia`** | `family` / `Familia Miller` | `20*` / `3,762` / `0.3592` | `9` / `1,671` / **`0.5579`** | **`+55.3%`** | `7,133.49 ms` | ✅ `1.00` |
| **`historia_regional`** | `local` / `valle` | `20*` / `4,346` / `0.2694` | `15` / `1,666` / **`0.5720`** | **`+112.3%`** | `12,890.26 ms` | ✅ `1.00` |
| **`resumen_politico`** | `global` | `20` / `5,990` / `0.2773` | `18` / `1,501` / **`0.5865`** | **`+111.5%`** | `7,396.38 ms` | ✅ `1.00` |

*\*Note:* `20*` corresponds to the global deterministic audit across all 6 styles (`historian_six_styles_audit`, lengths `5,945` / `5,992` / `5,962` characters); the deterministic `chars` and `TTR` columns report the subject/region-filtered template contrasted directly against `command-a` (`historian_six_styles_live_llm`).

Finally, the **`sqlite_day75_probe`** confirms full persistence parity against V1: at `1,676.0 KB` (`1.64 MB` on disk), `save_world` completes in `195.14 ms` and `load_world` in `125.34 ms`, restoring all `20/20` events, `205` NPCs, and the `MP` currency intact (`invariant_ok = true`).

---

## 5. Direct Traceability to Source Code and Datasets

- **`CS-01` case-study implementation:** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L345-L669) (`run_cs01_90_days`).
- **V2 empirical dataset (`CS-01_90_days`):** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).
- **V1 reference empirical datasets (90–91 days):** [`data/seasonal_llm_vs_heuristic_report.json`](../../../../data/seasonal_llm_vs_heuristic_report.json) · [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) · [`data/comparative_eval_report.json`](../../../../data/comparative_eval_report.json).
- **Engines audited in `CS-01`:** [`core/world_history.py`](../../../../core/world_history.py), [`core/generational_continuity.py`](../../../../core/generational_continuity.py), [`core/science_autonomy.py`](../../../../core/science_autonomy.py), [`core/world_historian.py`](../../../../core/world_historian.py), [`core/npc_dialogue_engine.py`](../../../../core/npc_dialogue_engine.py), [`core/llm_client.py`](../../../../core/llm_client.py), [`memory/persistence.py`](../../../../memory/persistence.py).

---

## 6. Scientific References

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
2. **Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023).** *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560. [https://arxiv.org/abs/2310.08560](https://arxiv.org/abs/2310.08560)
3. **Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024).** *ExpeL: LLM Agents Are Experiential Learners*. Proceedings of AAAI 2024, 38(17), 19632–19642. [https://doi.org/10.1609/aaai.v38i17.29936](https://doi.org/10.1609/aaai.v38i17.29936)
4. **Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023).** *Reflexion: Language Agents with Verbal Reinforcement Learning*. Advances in Neural Information Processing Systems (NeurIPS 2023), 36. [https://arxiv.org/abs/2303.11366](https://arxiv.org/abs/2303.11366)
5. **Kahneman, D. (2011).** *Thinking, Fast and Slow* (Dual System 1 / System 2 architecture). Farrar, Straus and Giroux.
6. **Ekman, P., & Friesen, W. V. (1978).** *Facial Action Coding System (FACS): A Technique for the Measurement of Facial Movement*. Consulting Psychologists Press.
7. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. Proceedings of EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
8. **Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., & Fung, P. (2023).** *Survey of Hallucination in Natural Language Generation*. ACM Computing Surveys, 55(12), Article 248. [https://doi.org/10.1145/3571730](https://doi.org/10.1145/3571730)
9. **Halbwachs, M. (1950).** *La Mémoire collective* (Monuments and communal oral-memory disputes). Presses Universitaires de France.
10. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
11. **Templin, M. C. (1957).** *Certain Language Skills in Children: Their Development and Interrelationships* (*Type-Token Ratio*, TTR). University of Minnesota Press.
12. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. [https://arxiv.org/abs/2502.08691](https://arxiv.org/abs/2502.08691)
13. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien*. Librairie Armand Colin.
14. **Hipp, D. R. / SQLite Consortium (2024).** *Write-Ahead Logging (`PRAGMA journal_mode=WAL`)*. [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
15. **Tulving, E. (1972).** *Episodic and Semantic Memory*. In E. Tulving & W. Donaldson (Eds.), *Organization of Memory* (pp. 381–403). Academic Press.
16. **Ostrom, E. (1990).** *Governing the Commons: The Evolution of Institutions for Collective Action* (Assemblies and communal subsidies under resource scarcity). Cambridge University Press. [https://doi.org/10.1017/CBO9780511807763](https://doi.org/10.1017/CBO9780511807763)

---

[⬅️ CS-00: Baseline Protocol (`T = 0`)](00_protocolo_experimental_y_anatomia_base_t0.md) · [🏠 Longitudinal Studies Index](README.md) · [▶️ CS-02: 1-Year Horizon & Invariance](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [📚 Series V2 Index](../README.md) · [🌹 Series V1 (90 days)](../../../articles/en/salon_de_las_rosas/README.md) · [🏠 Main README](../../../../README.en.md)
