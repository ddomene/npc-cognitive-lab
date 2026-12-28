# CS-00 · Longitudinal Experimental Protocol and Baseline Anatomy of Aethelgard v2 (`T = 0`)

> **Longitudinal Case Studies Sub-Series on Aethelgard v2 (`CS-00` of `05`)**  
> **Horizon:** `T = 0` (`Year 1200 CE`, `tick = 0`) · **Status:** ✅ Published · **Engine:** `NPC Cognitive Lab v2.0.0` (`182/182` `pytest` tests PASS)  
> **Reproducible script:** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py) · **Official dataset:** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`report_version = 2.1.0`, `seed = 2026`, `twin_seed = 7777`, `all_invariants_ok = true`)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../../estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · 🇬🇧 **English** · [🇫🇷 Français](../../fr/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [🇩🇪 Deutsch](../../de/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md)

[⬅️ V2-06: PFC §18 Evaluation & Security](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🏠 Longitudinal Studies Index](README.md) · [▶️ CS-01: 90-Day Horizon (V2 vs. V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [📚 Series V2 Index](../README.md) · [🌹 Compare with Series V1 (90 days)](../../../articles/en/salon_de_las_rosas/README.md) · [🏠 Main README](../../../../README.en.md)

---

![Cartographic Cover CS-00: Real Topological Graph of Aethelgard T=0 and Three-Century Longitudinal Ladder](images/cs_00_portada_protocolo_aethelgard_t0.svg)
*Cartographic cover CS-00: Actual topological graph of Aethelgard's 20 biomes and 30 passes at `T = 0` (`aethelgard_oakhaven_1200`, number in each node = resident NPCs) projected onto the six milestones of the longitudinal protocol (`CS-00` through `CS-05`, from `0` to `10.51` million ticks) and its counterfactual bifurcation toward the Twin World (`twin_seed = 7777`).*

---

## Executive Summary

In Agent-Based Modeling (ABM) of social systems, reporting results over an extended time horizon without first establishing a transparent methodological contract — specifying the exact initial state, pseudorandom seed, correspondence with prior baselines, and falsification invariants — makes it difficult to distinguish genuine emergence from selection bias (Grimm et al., 2006, 2020; Peng, 2011).

This inaugural document (`CS-00`) establishes the **reproducible experimental protocol** and the **exact baseline anatomy at `T = 0` (`Year 1200 CE`)** shared by all five subsequent longitudinal case studies in Part II (`CS-01`: `90 days`, `CS-02`: `1 year`, `CS-03`: `25 years`, `CS-04`: `125 years`, and `CS-05`: `300 years` + Twin Worlds). The defining characteristics of the experiment are:

1. ***Ceteris paribus* equivalence with Series V1 at `90` days:** the study uses the exact same base world as *Aethelgard v40* — **`20` biomes, `30` passes, `162` locations, `100` buildable plots, `205` initial citizens holding `205` unique occupations (`100%`), `92` lineages, and a `96` ticks/day calendar (`8,640` ticks in `90` days)** — now loaded 100% declaratively from [`worlds/aethelgard_oakhaven_1200/`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json).
2. **Clean isolation across horizons and fixed seeds:** each case study (`CS-01`..`CS-05`) initializes from a fresh instance at `T = 0` under primary seed **`seed = 2026`** (plus **`twin_seed = 7777`** for the `300`-year counterfactual experiment in `CS-05`), preventing any residual cross-contamination between horizons.
3. **Hybrid deterministic + live Dual-LLM evaluation:** the full benchmark battery executes in `184,676.67 ms` (`3 min 05 s`), integrating reproducible deterministic simulation with **`26` live inference rounds** (`command-a` primary + `command-r7b` fast via FreeLLMAPI, `24/26` success = `92.31%`, `73.6 tok/s`, decoupled local CPU embeddings, and `0` credential leaks).
4. **Contract of `12` hard invariants (`all_invariants_ok = true`):** the script certifies the report only when all twelve checks pass simultaneously: `0` broken causal edges, `0` biographical contradictions, `0` automatic skill cloning, `grounding_score = 1.0`, annual rhythm invariance, intact SQLite persistence at `300` years, and verified Twin-World divergence.

---

## 1. Why Aethelgard (`aethelgard_oakhaven_1200`) and V1 vs. V2 Correspondence

Although **NPC Cognitive Lab v2** is a universal multi-era engine capable of running Classical Antiquity (`100 CE`), the Contemporary Era (`2026`), and an Orbital Station (`2500`), selecting **Aethelgard (`aethelgard_oakhaven_1200`)** as the protagonist setting of the longitudinal sub-series reflects a deliberate methodological choice: it enables a **direct empirical comparison against Series V1** ([Articles 01–06](../../../articles/en/README.md) and [El Salón de las Rosas, 90 days](../../../articles/en/salon_de_las_rosas/README.md)) at the shared anchor point of **`90` days (`8,640` ticks)** and then extends that exact same society to timescales **up to `1,217×` longer** (`300` years = `10,512,000` ticks).

### 1.1 Metric Correspondence Matrix: Series V1 (`v40`) vs. Series V2 (`v2.0`)

| Measurement Axis | Series V1 (`Aethelgard v40`, up to `90–91` days) | Series V2 (`Aethelgard v2.0`, `90 days → 300 years`) | Direct Comparison Point |
|---|---|---|---|
| **Topology & initial scale** | `20` hardcoded biomes, `162` locations, `205` NPCs (`96` ticks/day) | Same `20` biomes, `30` passes, `162` locations, `100` plots, and `205` NPCs loaded from declarative JSON | `CS-00` (`T=0`) and `CS-01` (`90d`) |
| **Individual memory & dialogue** | 6-modal cortex, *Bi-Temporal*, *Core Memory*, *Dreaming*, *ExpeL*, `FastDecisionGate`, TTR, and FACS in dialogue | Same cortex + automatic citations of monuments and contested family narratives in live dialogue (`say`/`whisper` + `command-a`/`command-r7b`) | `CS-01` (`90d`), `CS-03` (`25y`), `CS-04` (`125y`) |
| **History & causality** | Flat per-session event log (no causal graph or separate perceptions) | `WorldHistoryEngine` (directed causal DAG, `0` broken edges, non-destructive cold archive, Fact vs. Propaganda quarantine) | `CS-01` (`evt_001440_0003`) → `CS-05` (`3,100` ev.) |
| **Demography & continuity** | Isolated `3`-year test (`Art. 05`) without multi-layer inheritance or cultural evolution | `7`-layer inheritance without cloning `SkillLibrary`, vocational variation, monuments with authorship forgetting, `5`–`13` generations | `CS-03` (`25y`), `CS-04` (`125y`), `CS-05` (`300y`) |
| **Science & economy** | Territorial weather→passes→prices market with static commodities | 8-phase science engine + `OpenInventionGenerator` + adoption of emergent inventions in `CityResourceMarket` + DSL sandbox | `CS-01` → `CS-05` (`85` techs, `74` materials) |
| **Narration & verification** | Manual summaries / point-in-time memory tests (`LongMemEval` `19/20`) | `WorldHistorian (§16)`: `6` levels × `6` styles, mathematical Fact-Checking Gate (`14/14` live `grounding = 1.0`), `.html`/`.md`/`.json` export | `CS-01`, `CS-03`, `CS-04`, `CS-05` |
| **Persistence & performance** | SQLite `WAL` `30` days (`1.64 MB`), `tracemalloc` (`4.02 MB`) | SQLite `WAL` composite PK `300` years (`7.16 MB`, `555 ms` save / `227 ms` load), `13.91 MB` peak RAM, `12.18 ms/year` (`52.05 ms/year` with `tracemalloc`) | `CS-01` → `CS-05` |

---

## 2. Exact Baseline Anatomy of Aethelgard at `T = 0` (`Year 1200 CE`)

Every number in this section comes directly from the `CS-00_baseline` snapshot in [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) and from the deterministic loading of [`worlds/aethelgard_oakhaven_1200/`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json) (baseline initialization and audit time: `4,269.35 ms`).

### 2.1 Declarative Hydration of `T = 0`

```mermaid
graph TD
    subgraph PKG["Declarative Package worlds/aethelgard_oakhaven_1200/"]
        M["manifest.json<br/>(era=aethelgard_medieval · year 1200 · hub=valle)"]
        B["biomes.json<br/>(20 biomes · 30 climatic passes)"]
        L["locations.json<br/>(162 traversable locations)"]
        P["plots.json<br/>(100 buildable plots)"]
    end

    subgraph CORE["WorldServer at T = 0 (tick = 0 · seed = 2026)"]
        TOP["SpatialTopology<br/>(20-node · 30-edge graph)"]
        POP["Initial Population<br/>(205 NPCs · 205 trades · 92 lineages)"]
        KIN["KinshipSystem<br/>(11 marriages · 30 descendants / 47 links)"]
        CONT["ContinuityEngine<br/>(4 institutions · 2 practices)"]
        SCI["ScienceEngine v1.0.0<br/>(15 materials · 5 energy sources)"]
        MS["MultiSocietyEngine<br/>(3 neighboring societies in year 1200)"]
    end

    PKG --> TOP
    PKG --> POP
    POP --> KIN
    M --> CONT
    M --> SCI
    M --> MS
    CORE --> SNAP["Snapshot T0_Y1200<br/>events=0 · contradictions=0 · grounding=1.0"]
```

### 2.2 Territorial Structure: 12 Core Biomes vs. 8 Frontier Biomes

Aethelgard's geography is not uniform: it is deliberately organized into **two structural rings** that govern trade routes, storm impacts on market prices, and demographic dispersion across three centuries (Figure 1):

![Fig. 1: Territorial Anatomy of Aethelgard at T = 0 (20 Biomes, 162 Locations, 100 Plots, and 205 NPCs)](images/cs_00_fig01_anatomia_territorial_20_biomas.svg)
*Figure 1: Exact distribution of residents (`205`), locations (`162`), and buildable plots (`100`) across Aethelgard's 20 biomes at `T = 0`. The 12 core biomes (blue) concentrate `91.2%` of the population (`187` NPCs) and `100%` of urban/productive plots; the 8 frontier biomes (amber) act as remote enclaves (`18` NPCs, `8.8%`) and resource reserves.*

| Territorial Ring | Included Biomes | Locations (`Σ=162`) | Plots (`Σ=100`) | NPCs at `T=0` (`Σ=205`) | Systemic Role in the Simulation |
|---|---|---:|---:|---:|---|
| **Central Hub (`1`)** | `valle` (*Valley Settlement — Oakhaven*) | `14` | `9` | **`27`** (`13.2%`) | Main square, legislative assembly, central market, and pass convergence node |
| **Core Ring (`11`)** | `costa` (`20`), `bosque` (`19`), `granja` (`18`), `cantera` (`16`), `volcan` (`16`), `lago` (`15`), `desierto` (`15`), `montana` (`14`), `pantano` (`14`), `isla` (`10`), `subterraneo` (`3`) | `119` | `91` | **`160`** (`78.0%`) | Primary supply (`trigo`, `harina`, `madera_roble`, minerals) and real-estate expansion (`8–9` plots each) |
| **Frontier Ring (`8`)** | `fiordos` (`3`), `ceniza` (`3`), `monolitos` (`3`), `tundra` (`3`), `delta` (`2`), `canon` (`2`), `estepa` (`1`), `selva` (`1`) | `29` | `0` | **`18`** (`8.8%`) | Low-density peripheral zones (`3–4` locations each), long trade routes, and delayed diffusion of innovations and rumors |
| **Total Aethelgard** | **`20` biomes connected by `30` `SpatialPass` edges** | **`162`** | **`100`** | **`205`** (`100%`) | 100% declarative topology with zero hardcoded counts |

### 2.3 Baseline Demography, Factions, Institutions, and Founding Lineages at `T = 0`

![Fig. 2: Initial Demographic, Political, and Genealogical Structure of Aethelgard at T = 0](images/cs_00_fig02_demografia_facciones_y_linajes_t0.svg)
*Figure 2: Initial age pyramid (mean `38.04` years), political distribution across the four founding factions, cultural institutions/practices, and the 12 largest lineages among the 92 registered at `T = 0`.*

The exact parameters of the `T = 0` census guarantee occupational diversity and demographic viability without requiring artificial interventions across multi-century horizons:

- **Initial demographic cohort (`205` NPCs):** age range `18–68` years (**mean `38.04` years**): `18–29` years (`63` · `30.7%`), `30–44` years (`75` · `36.6%`), `45–59` years (`57` · `27.8%`), and `60–68` years (`10` · `4.9%`); life stages `203` adults and `2` elders; gender `120` male (`58.5%`) and `85` female (`41.5%`); circadian rhythms **`180` diurnal (`87.8%`) and `25` nocturnal (`12.2%`)** (including the nocturnal ecosystem of *El Salón de las Rosas* studied in Series V1).
- **Occupations and founding kinship:** **`205` unique occupations (`100%` initial specialization)** grouped into **`92` families and communities** (led by `Familia Thorne` with `7` members, followed by `Beaumont`, `Sterling`, `Vane`, `Al-Khatib`, `Frostborn`, and `Comunidad El Roble` with `6` members each), **`11` active marriages (`22` married / `183` unmarried)**, and **`30` descendants with recorded parentage (`47` parental links)** pre-registered in `KinshipSystem`.
- **Political and institutional balance (`T = 0`):**
  - *Factions:* `Gremio de Artesanos y Obradores del Valle` (*Valley Artisans & Workshops Guild*, **`148`**, `72.2%`), `Cámara Mercantil y Aduanas de Bahiagris` (*Bahiagris Merchant Chamber & Customs*, **`27`**, `13.2%`), `Guardia Comarcal y Patrulla de Pasos` (*Regional Guard & Pass Patrol*, **`18`**, `8.8%`), and `Círculo Erudito y Sacerdotal del Alba` (*Scholarly & Priestly Circle of the Dawn*, **`12`**, `5.9%`).
  - *Founding institutions (`4` active):* `Gremio de Obradores de Oakhaven` (`guild`), `Academia de Gramática y Tratados` (`school`), `Archivo del Templo del Alba` (`archive`), and `Cámara Mercantil de Bahiagris` (`chamber`).
  - *Cultural practices (`2` active):* `Feria de la Cosecha y el Pan` (*Harvest & Bread Fair*, `feria_cosecha`) and `Vigilia de los Maestros de Taller` (*Vigil of the Workshop Masters*, `vigilia_forja`).
- **Economic and physical substrate (`model_version = "1.0.0"`):** `5` essential commodities in `CityResourceMarket` (`trigo`, `harina`, `madera_roble`, `herramientas_hierro`, `cebada_malta`; currency `MP`, *Silver Coins* / *Monedas de Plata*), **`15` base physical materials** (`acero_inoxidable`, `agua`, `arcilla`, `arena_silice`, `cal`, `carbon_vegetal`, `cobre`, `estano`, `fibras_lino`, `grafito`, `hierro`, `madera_roble`, `marmol`, `piedra_granito`, `silicio_puro`), and **`5` energy sources** (`fuerza_humana`, `lena_fuego`, `carbon_horno`, `corriente_fluvial`, `red_electrica`), starting with `0` emergent technologies and `0` recorded events at launch (`tick = 0`).

---

## 3. Longitudinal Experimental Protocol, Seeds, and Invariant Contract

The entire Part II longitudinal study runs via a single deterministic, auditable script ([`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py), `1,493` lines) following the ODD protocol guidelines (*Overview, Design concepts, Details*; Grimm et al., 2020) and FAIR principles for computational reproducibility (Wilkinson et al., 2016; Sandve et al., 2013).

![Fig. 3: Longitudinal Experimental Protocol (CS-00 → CS-05) and 7 Declarative Worlds](images/cs_00_fig03_protocolo_longitudinal_y_ecosistema_7_mundos.svg)
*Figure 3: Panel A: logarithmic ladder of the 6 experimental milestones from `T = 0` to `300` years (`10.51` million ticks) with bifurcation to the Twin World (`twin_seed = 7777`). Panel B: comparative inventory of the 7 declarative world packages loaded in `CS-00`, situating Aethelgard (`205` NPCs) within the universal multi-era and multi-society ecosystem.*

### 3.1 Isolated Execution Pipeline and Live Dual-LLM Mode

```mermaid
flowchart LR
    CLI["CLI: python -m experiments.v2_aethelgard_longitudinal<br/>--seed 2026 --twin-seed 7777 [--use-live-llm]"] --> C0["CS-00 (T=0)<br/>Anatomy + 4 Eras<br/>+ 7 Worlds (4.27 s)"]
    C0 --> C1["CS-01 (90d · 8,832t)<br/>§18.2 Chain + Dialogue<br/>+ 6 LLM Styles"]
    C1 --> C2["CS-02 (1y · 365d)<br/>M0..M12 Series +<br/>53w=13m=1y Invariance"]
    C2 --> C3["CS-03 (25y · 1G)<br/>7-Layer Inheritance +<br/>4 LLM Probes (3 chron. + 1 dial.)"]
    C3 --> C4["CS-04 (125y · 5G)<br/>Monuments + Forgetting +<br/>3 LLM Probes (2 chron. + 1 dial.)"]
    C4 --> C5["CS-05 (300y · 3 Centuries)<br/>1,900 Archive + SQLite +<br/>4 LLM + Twin seed=7777"]
    C5 --> CC["Cross-Cutting Blocks<br/>4 Regimes + DSL +<br/>switch_era + Gate"]
    CC --> GATE{"Verifier of<br/>12 Hard Invariants"}
    GATE -- "all_invariants_ok = true" --> OUT["data/v2_aethelgard_longitudinal_report.json<br/>(~193 KB · 0 secrets)"]
```

Each horizon (`CS-01`..`CS-05`) constructs a **completely fresh `WorldServer`** at `T = 0` with an explicit `random.seed(seed)` before advancing the clock. When `--use-live-llm` is enabled, `LiveLLMConfig` (`core/llm_client.py`) connects the dual router to the local OpenAI-compatible provider (`http://127.0.0.1:31415/v1`):

- **Primary model:** `command-a` (primary dialogues, System 2, *Dreaming*, *ExpeL*, and all `14` verified Historian chronicles).
- **Fast model:** `command-r7b` (rapid secondary replies in `dual_forced` mode).
- **Quota control and credential hygiene:** polite request pacing `pace_sec = 1.2`, automatic retries on `HTTP 429` (`max_429_retries = 2` honoring `retryAtMs`), local CPU embeddings (`enable_remote_embeddings = False`), and API key read exclusively from the `NPC_LLM_API_KEY` environment variable (never written to source code or JSON; `_detach_live_llm()` redacts router state, exposing only `has_api_key`).

### 3.2 The 12 Hard Certification Invariants (`all_invariants_ok = true`)

No result is published if any of these twelve automated checks fails at the close of the benchmark:

| # | Invariant Verified in Code | Acceptance Criterion | Status in Report `v2.1.0` |
|---:|---|---|---|
| 1 | **Global causal integrity** | `broken_causal_edges == 0` across all `5` horizons (`CS-01`..`CS-05`) | ✅ `0` broken across `1,649` edges (`CS-05`) |
| 2 | **Zero-contradiction biographical coherence** | `biographical_contradictions == 0` (no post-mortem actions, no children older than parents) | ✅ `0` in `5/5` horizons |
| 3 | **Zero skill cloning in inheritance** | `zero_auto_cloned_skills == true` across all `795` legacies over `300` years | ✅ `true` across all legacies |
| 4 | **Mathematical fidelity of the Historian** | `grounding_score == 1.0` in deterministic mode and in `14/14` live LLM chronicles | ✅ `1.0000` minimum |
| 5 | **Adversarial blocking by Fact-Checking Gate** | Injection of `evt_999999_9999` + year `2999` blocked at `100%` | ✅ `hallucination_blocked = true` |
| 6 | **Temporal rhythm invariance (§15.4)** | `53×week == 13×month == 1×year` yield identical population and invariants | ✅ Verified in `CS-02` |
| 7 | **Transparent cold-archive access** | `reconstruct_event_dossier("evt_035040_0001")` resolves across `1,900` archived events | ✅ `archived_historian_access_ok = true` |
| 8 | **SQLite round-trip at `300` years** | `save_world` + `load_world` preserves `3,100` events, `260` NPCs, and `MP` currency | ✅ `invariant_ok = true` (`7,328 KB`) |
| 9 | **Non-deterministic divergence (Twin Worlds)** | `seed = 2026` vs. `twin_seed = 7777` produce divergent technological trajectories | ✅ `94%` divergence at `100`y (`CS-05`) |
| 10 | **Cumulative energy conservation (DSL)** | Valid rule accepted (`v1.1.0`) and stacked `1.026 > 1.0` violation rejected | ✅ `stacked_violation_rejected = true` |
| 11 | **Multi-era migration & auditable rollback** | `switch_era` to `contemporary_2026` → coexistence → `rollback` with `205` NPCs intact | ✅ `rollback_success = true` |
| 12 | **Scientific superiority across 4 regimes** | `scientific_autonomous` and `mixed_society` validate technologies; `expressive_only` = `0` | ✅ `passed = true` |

---

## 4. Universal Context Ecosystem: 4 Eras and 7 Worlds at `T = 0`

To demonstrate that Aethelgard's baseline does not rely on medieval-specific hardcoding, `CS-00` simultaneously loads and audits all **`7` declarative packages** present in `worlds/` — the **`4` universal eras** and the **`3` neighboring societies** coupled to Aethelgard's `MultiSocietyEngine`:

| `world_id` (`worlds/`) | `era_id` | Start Year | Currency | Biomes / Passes | Locations / Plots | NPCs | Mode / Role in the Sub-Series |
|---|---|---:|---|---:|---:|---:|---|
| **`aethelgard_oakhaven_1200`** | `aethelgard_medieval` | `1200` | `MP` | **`20` / `30`** | **`162` / `100`** | **`205`** | `continuous` · **Protagonist scenario (`CS-00`–`CS-05`)** |
| `ostia_nova_100ce` | `antiquity_100ce` | `100` | `DN` | `4` / `4` | `12` / `3` | `12` | `continuous` · Classical Antiquity universal reference |
| `metropolis_nova_2026` | `contemporary_2026` | `2026` | `EUR` | `4` / `4` | `10` / `2` | `10` | `independent` · Target for `switch_era` migration + rollback |
| `estacion_helios_2500` | `future_2500` | `2500` | `CS` | `3` / `3` | `6` / `1` | `8` | `independent` · Orbital reference (`travel_speed = 6.0×`) |
| `soc_forja_alta` | `aethelgard_medieval` | `1200` | `MP` | `3` / `2` | `7` / `3` | `8` | `continuous` · Metallurgical neighbor (*High Peaks*) |
| `soc_valle_fluvial` | `aethelgard_medieval` | `1200` | `MP` | `3` / `3` | `7` / `3` | `8` | `continuous` · Hydraulic neighbor (*Agrarian League*) |
| `soc_isla_bruma` | `aethelgard_medieval` | `1200` | `MP` | `2` / `1` | `5` / `2` | `6` | `continuous` · Isolated neighbor (*Insular Enclave*) |

At `T = 0`, all three neighboring societies start **synchronously** in the same era (`aethelgard_medieval`, `multi_society_asynchronous_lag = false`, `multi_society_hybrid_techs = 0`), establishing a clean starting point before their differing resource endowments and trade openness generate era lags, royalties, and technological hybridization from `CS-03`–`CS-05` onward:

```mermaid
graph LR
    AET["Aethelgard — Oakhaven Valley<br/>(20 biomes · 205 NPCs · Year 1200)"]
    FA["soc_forja_alta<br/>Mining Confederation<br/>(3 biomes · 8 NPCs · Year 1200)"]
    VF["soc_valle_fluvial<br/>Riverine Agrarian League<br/>(3 biomes · 8 NPCs · Year 1200)"]
    IB["soc_isla_bruma<br/>Mist Island Enclave<br/>(2 biomes · 6 NPCs · Year 1200)"]

    AET <-->|"Trade · Migration · Diffusion"| FA
    AET <-->|"Trade · Hydraulics · Know-how"| VF
    AET <-.->|"Partial isolation · Sea routes"| IB
    FA <-->|"Mining-agrarian exchange"| VF
```

---

## 5. Threats to Validity, Exact Reproduction, and Traceability

To preserve the methodological honesty of the longitudinal sub-series, three known limitations of the `CS-00` protocol are documented explicitly:

1. **External stochasticity in the live LLM subset:** while the deterministic simulation and the `T0..T300` archive are bit-for-bit reproducible with `--seed 2026 --twin-seed 7777`, the `26` live generative text probes (`--use-live-llm`, `temperature = 0.2`) depend on the local `command-a`/`command-r7b` provider and its network latency; accordingly, the report stores all verbatim excerpts, citations, and exact TTR metrics alongside the deterministic baseline.
2. **Temporal compression in multi-century horizons:** as required by the multiscale architecture (`V2-04`), `CS-01` simulates at `tick`/`day` granularity (`8,640` ticks), whereas `CS-03`–`CS-05` employ calibrated `year`/`decade`/`century` compression validated beforehand via the invariance test in `CS-02`.
3. **Single primary seed + one counterfactual twin seed:** the counterfactual analysis in `CS-05` contrasts a pair of worlds (`seed = 2026` vs. `twin_seed = 7777`) over `300` years alongside a dedicated `100`-year comparison (`compare_civilization_seeds`); future statistical studies of variance distributions will require sweeps of `N ≥ 20` seeds.

### Exact Reproduction Commands

```bash
# 1. Full deterministic reproduction (CS-00 through CS-05 + cross-cutting blocks, ~28 s without LLM)
python -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777

# 2. Full reproduction with live Dual-LLM probes (requires NPC_LLM_API_KEY in environment)
python -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777 \
  --use-live-llm --llm-url http://127.0.0.1:31415/v1 \
  --primary-model command-a --fast-model command-r7b
```

### Direct Repository Traceability

- **Base declarative package:** [`worlds/aethelgard_oakhaven_1200/manifest.json`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json), [`biomes.json`](../../../../worlds/aethelgard_oakhaven_1200/biomes.json), [`locations.json`](../../../../worlds/aethelgard_oakhaven_1200/locations.json), [`plots.json`](../../../../worlds/aethelgard_oakhaven_1200/plots.json).
- **Engine and services initialized at `T = 0`:** [`core/world_server.py`](../../../../core/world_server.py), [`core/spatial_topology.py`](../../../../core/spatial_topology.py), [`core/era_engine.py`](../../../../core/era_engine.py), [`core/generational_continuity.py`](../../../../core/generational_continuity.py), [`core/science_invention_engine.py`](../../../../core/science_invention_engine.py), [`core/multi_society_engine.py`](../../../../core/multi_society_engine.py).
- **Experimental harness and official empirical report:** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).

---

## 6. Scientific and Methodological References

1. **Grimm, V., Berger, U., Bastiansen, F., Eliassen, S., Ginot, V., Giske, J., Goss-Custard, J., Grand, T., Heinz, S. K., Huse, G., Huth, A., Jepsen, J. U., Jørgensen, C., Mooij, W. M., Müller, B., Pe'er, G., Piou, C., Railsback, S. F., Robbins, A. M., Robbins, M. M., Rossmanith, E., Rüger, N., Strand, E., Souissi, S., Stillman, R. A., Vabø, R., Visser, U., & DeAngelis, D. L. (2006).** *A standard protocol for describing individual-based and agent-based models (ODD)*. Ecological Modelling, 198(1–2), 115–126. [https://doi.org/10.1016/j.ecolmodel.2006.04.023](https://doi.org/10.1016/j.ecolmodel.2006.04.023)
2. **Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., Edmonds, B., Ge, J., Giske, J., Groeneveld, J., Johnston, A. S. A., Milles, A., Nabe-Nielsen, J., Polhill, J. G., Radchuk, V., Rohwäder, M.-S., Stillman, R. A., Thiele, J. C., & Ayllón, D. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models: A Second Update to Improve Clarity, Replication, and Structural Realism*. Journal of Artificial Societies and Social Simulation (JASSS), 23(2), 7. [https://doi.org/10.18564/jasss.4259](https://doi.org/10.18564/jasss.4259)
3. **Railsback, S. F., & Grimm, V. (2019).** *Agent-Based and Individual-Based Modeling: A Practical Introduction* (2nd ed.). Princeton University Press.
4. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press. [https://doi.org/10.7551/mitpress/3374.001.0001](https://doi.org/10.7551/mitpress/3374.001.0001)
5. **Axelrod, R. (1997).** *Advancing the Art of Simulation in the Social Sciences*. In R. Conte, R. Hegselmann, & P. Terna (Eds.), *Simulating Social Phenomena* (pp. 21–40). Springer. [https://doi.org/10.1007/978-3-662-03366-1_2](https://doi.org/10.1007/978-3-662-03366-1_2)
6. **Sargent, R. G. (2013).** *Verification and Validation of Simulation Models*. Journal of Simulation, 7(1), 12–24. [https://doi.org/10.1057/jos.2012.20](https://doi.org/10.1057/jos.2012.20)
7. **Peng, R. D. (2011).** *Reproducible Research in Computational Science*. Science, 334(6060), 1226–1227. [https://doi.org/10.1126/science.1213847](https://doi.org/10.1126/science.1213847)
8. **Sandve, G. K., Nekrutenko, A., Taylor, J., & Hovig, E. (2013).** *Ten Simple Rules for Reproducible Computational Research*. PLoS Computational Biology, 9(10), e1003285. [https://doi.org/10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285)
9. **Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., Appleton, G., Axton, M., Baak, A., Blomberg, N., Boiten, J.-W., da Silva Santos, L. B., Bourne, P. E., Bouwman, J., Brookes, A. J., Clark, T., Crosas, M., Dillo, I., Dumon, O., Edmunds, S., Evelo, C. T., Finkers, R., ... & Mons, B. (2016).** *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data, 3, 160018. [https://doi.org/10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18)
10. **Wilensky, U., & Rand, W. (2015).** *An Introduction to Agent-Based Modeling: Modeling Natural, Social, and Engineered Complex Systems with NetLogo*. MIT Press.
11. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
12. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. [https://arxiv.org/abs/2502.08691](https://arxiv.org/abs/2502.08691)
13. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization*. arXiv:2411.00114. [https://arxiv.org/abs/2411.00114](https://arxiv.org/abs/2411.00114)
14. **Gilbert, N. (2019).** *Agent-Based Models* (2nd ed.). SAGE Publications. [https://doi.org/10.4135/9781526477095](https://doi.org/10.4135/9781526477095)
15. **Turchin, P. (2018).** *Historical Dynamics: Why States Rise and Fall* (Multi-century quantitative dynamics of populations and institutions). Princeton University Press.
16. **Templin, M. C. (1957).** *Certain Language Skills in Children: Their Development and Interrelationships* (*Type-Token Ratio*, TTR). University of Minnesota Press.
17. **Campbell, D. T., & Stanley, J. C. (1963).** *Experimental and Quasi-Experimental Designs for Research* (Internal/external validity and baseline controls). Houghton Mifflin.
18. **L'Ecuyer, P. (2012).** *Random Number Generation* (Reproducible seeds and independent streams for twin experiments). In J. E. Gentle, W. K. Härdle, & Y. Mori (Eds.), *Handbook of Computational Statistics* (pp. 35–71). Springer. [https://doi.org/10.1007/978-3-642-21551-3_3](https://doi.org/10.1007/978-3-642-21551-3_3)

---

[⬅️ V2-06: PFC §18 Evaluation & Security](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🏠 Longitudinal Studies Index](README.md) · [▶️ CS-01: 90-Day Horizon (V2 vs. V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [📚 Series V2 Index](../README.md) · [🌹 Compare with Series V1 (90 days)](../../../articles/en/salon_de_las_rosas/README.md) · [🏠 Main README](../../../../README.en.md)
