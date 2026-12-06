# Article 00 · El Salón de las Rosas (`casa_meretrices`): Nocturnal Ecosystem, 8-Layer *Cognitive Seeding*, and Paired 90-Day Experimental Study

> ⬅️ [Sub-series index](README.md) · 📚 [Core Series](../README.md) · 🌐 **Language / Idioma:** [🇪🇸 Español](../../salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · 🇬🇧 **English** · [🇫🇷 Français](../../fr/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [🇩🇪 Deutsch](../../de/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)

**Authorship:** *NPC Cognitive Lab (Aethelgard v40)* Research Team  
**Sub-Series:** Advanced Case Studies · El Salón de las Rosas (`00/05` · Room Master Study)  
**Empirical data:** [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) [10] · **Seed:** `seed=42` · **Horizon:** `90` days (`8,640` ticks × 2 branches) · **Population:** `205` NPCs  
**Local models evaluated live:** `google/gemma-4-e2b` (`Q4_K_M`, primary) + `lfm3-1.7b` (`Q8_0`, fast) via LM Studio (`http://localhost:1234/v1`)

![Editorial cover: El Salón de las Rosas — Nocturnal architecture and multi-agent cognitive constellation](../../salon_de_las_rosas/images/salon_00_portada_salon_de_las_rosas.png)

> **Executive summary.** In the core series ([Articles 01–06](../README.md)), we demonstrated that a 6-modal decoupled cognitive cortex sustains persistent worlds of 205 agents with stable recall across entire seasons. In this master study, we descend from the macroscopic scale of civilization to a **concrete micro-sociological laboratory**: a single nocturnal venue in Oakhaven —**El Salón de las Rosas (`casa_meretrices`)**— and its **five permanent residents** (`Madame Margot`, `Rosalía`, `Celina`, `Viviana`, and `Mirabel`). Through the formal injection of **8-layer *Cognitive Seeding* profiles** ([`memory/cognitive_seeding.py`](../../../../memory/cognitive_seeding.py#L342-L862)) and a controlled paired **90-day simulation (`8,640` ticks)** alongside 9 hydrated counterparts (`Silas`, `Julian`, `Dorian`, `Bruno`, `Garret`, `Valia`, `Sylvia`, `Lyra`, and `Elena`), we document five notable empirical phenomena and four genuine architectural anomalies with zero embellishment:
>
> 1. **Live semantic accuracy of `15/15` (`100.0%`) vs. `4/15` (`26.7%`)** at Day 90 on `google/gemma-4-e2b` compared with *Full-History 4K Stuffing* (`1,331.5` vs. `4,934.7` prompt tokens, **`-73.0%`**; `11.63 s` vs. `23.21 s` mean latency, **`2.0×` faster**; `0` hallucinations vs. `3` hallucinations, `2` echo-driven false positives, and `3` context-contamination loops in the 4K Baseline).
> 2. **Unscripted emergent behavioral divergence of `Celina`:** while her four sisters anchored the nocturnal core and accumulated **`577.93–588.36 MP`**, the interplay between narrative attractors (`INVESTIGATE_ATTRACTOR: 5,424` ticks) and Celina's personal longings spontaneously transformed her into a **roaming emissary** (`85.22%` at `taberna_el_roble`, `7.88%` at `embarcadero_puerto`, `2.36%` at `almacenes_aduaneros`), shrinking her balance to **`25.21 MP`** while tripling her capture of bi-temporal facts (**`61`** vs. `20–26`) and forging unexpected alliances (`Lyra +0.900 close_friend`, `Julian +0.360 friend`).
> 3. **Auditable legislative polarization in the Day 45 Communal Assembly (`T-4325`):** the tax-cut motion proposed by `Madame Margot` **passed `11 YES / 2 NO / 1 ABSTENTION`**, unanimously uniting all 5 ladies and the valley's artisans against the opposing votes of `Silas` (`-0.32`, `enemy`) and `Julian` (`-0.32`, `rival`) and the cautious abstention of `Dorian` (`0.00`).
> 4. **Emergent cultural pollination of Voyager skills (`1 → 6..9` arts per resident):** starting from a single seeded skill per character, social diffusion and formal mentorships generated `38` active skill instances across the Salon, including **two-hop** cultural transmission (`Rosalía → Mirabel → Madame Margot` in *Corte Real 21*).
> 5. **Honest audit of 4 real bottlenecks in the v40 simulator:** over-triggering of `FastDecisionGate` in `4/16` conversational turns, asymptotic `PAD` saturation toward `(1.00, 0.09, 1.00)`, absence of spontaneous external foot traffic into `casa_meretrices` (`0` unscripted visitors due to `HOBBY_SPOT_KEYWORDS` and `SEEK_SHELTER` routing first to `taberna_el_roble`), and a role-drift event during Day 60 `/say` after acquiring lute mastery through social diffusion.

---

## Table of Contents

1. [Scientific Motivation: From Anonymous Populations to Deep Seeded Identity](#1-scientific-motivation-from-anonymous-populations-to-deep-seeded-identity)
2. [Architectural Topology of El Salón de las Rosas (`casa_meretrices`)](#2-architectural-topology-of-el-salón-de-las-rosas-casa_meretrices)
3. [Eight-Layer *Cognitive Seeding* Protocol for the 5 Residents](#3-eight-layer-cognitive-seeding-protocol-for-the-5-residents)
4. [Paired 90-Day Experimental Design (`8,640` Ticks)](#4-paired-90-day-experimental-design-8640-ticks)
5. [Nocturnal Circadian Dynamics and Emergent Spatial Divergence](#5-nocturnal-circadian-dynamics-and-emergent-spatial-divergence)
6. [GOAP + D2A + HTN Autonomy: The Anchored Quartet vs. Celina the Emissary](#6-goap--d2a--htn-autonomy-the-anchored-quartet-vs-celina-the-emissary)
7. [Silver Coin Economy (`MP`), Episodic Memory, and Bi-Temporal Facts](#7-silver-coin-economy-mp-episodic-memory-and-bi-temporal-facts)
8. [Day 45 Governance, Social Bonds, and Voyager Cultural Diffusion](#8-day-45-governance-social-bonds-and-voyager-cultural-diffusion)
9. [Heuristic Engine vs. Local Dual-LLM Router: Pragmatic Metrics and Transcripts](#9-heuristic-engine-vs-local-dual-llm-router-pragmatic-metrics-and-transcripts)
10. [Day 90 Longitudinal Audit (15 Probes on `google/gemma-4-e2b`): v40 Cortex vs. 4K Baseline](#10-day-90-longitudinal-audit-15-probes-on-googlegemma-4-e2b-v40-cortex-vs-4k-baseline)
11. [Honest Diagnosis of 4 Real Architectural Anomalies (v41 Roadmap)](#11-honest-diagnosis-of-4-real-architectural-anomalies-v41-roadmap)
12. [Reading Guide to the 5 Individual Dossiers and Reproducibility](#12-reading-guide-to-the-5-individual-dossiers-and-reproducibility)
13. [References](#13-references)

---

## 1. Scientific Motivation: From Anonymous Populations to Deep Seeded Identity

One of the classic limitations of LLM-based multi-agent simulations —such as *Smallville* [1] or *Project Sid* [2]— is **cold-start flattening**: when agents enter a simulation equipped only with two biographical sentences in their *system prompt*, their longitudinal trajectories tend to converge toward generic polite-assistant archetypes, unable to sustain preexisting political tensions, shared private codes, rigorous craft rules, or asymmetric grievances against rival factions [3].

To put this hypothesis to a rigorous empirical test in **Aethelgard v40**, we formulated a concrete experimental research question:

> **Research question ($H_1$):** *What happens when we endow all five residents of a single nocturnal chamber from Tick 0 with a dense, coherent, interconnected history via **8-layer Cognitive Seeding** (core identity, bi-temporal facts, foundational episodic memories, System 2 reflections, executable Voyager procedural skills, entity-relation graph, calibrated PAD affective vector, and `SocialBondsEngine` ties), and then allow the full 205-agent simulation to evolve autonomously over a complete 90-day season (`8,640` ticks)?*

The narrative and architectural starting point draws upon the canonical chronicle of **Rosalía** (a former cardsharp from Bahiagris pursued by banker `Silas Beaumont` after refusing to defraud artisans `Bruno` and `Garret` with forged `150 MP` promissory notes), systematically extended with canonical rigor across the entire sisterhood of **`casa_meretrices`** (*El Salón de las Rosas* / *The Salon of Roses*): `Madame Margot`, `Rosalía`, `Celina`, `Viviana`, and `Mirabel`. The entire ecosystem operates strictly in Aethelgard's official currency —**Silver Coins (`MP`)**— and is permanently integrated into [`memory/cognitive_seeding.py`](../../../../memory/cognitive_seeding.py#L342-L862) so that any researcher or Web Observatory user can invoke or replicate it with a single command.

---

## 2. Architectural Topology of El Salón de las Rosas (`casa_meretrices`)

Within Aethelgard's territorial catalog (`data/world_catalog_locations.json`, region `valle`), El Salón de las Rosas constitutes a **two-phase nocturnal micro-ecosystem** (`shift_type = "nocturnal"`), composed of two coupled spatial-graph nodes diplomatically connected to four centers of economic and cultural power across Oakhaven and the Bahiagris coast:

1. **Nocturnal public hall (`casa_meretrices`):** *Casa de las Meretrices (El Salón de las Rosas)*, a `commercial` venue with capacity for `14` simultaneous occupants, presided over by `Madame Margot`. It houses the damask divans, the green baize gaming table for *Corte Real (21)*, the gallant rhetoric salon alcove, the acoustic dais for the seven-string lute, and the ceremonial jasmine tea table.
2. **Private daytime rest quarters (`habitaciones_meretrices`):** *Private Chambers of the Ladies*, a `residential` space where the five residents observe their inverted circadian sleep window (`06:00–13:59`, governed in [`core/autonomous_simulation.py`](../../../../core/autonomous_simulation.py#L832-L843)) and undergo nocturnal *Dreaming* synaptic consolidation.

```mermaid
flowchart LR
    subgraph SALON["El Salón de las Rosas · Nocturnal Regime (17:00–05:59)"]
        direction TB
        MM["Madame Margot (49)<br/>Regent · Diplomacy<br/>PAD0=(0.35, 0.45, 0.88)"]
        RO["Rosalía (29)<br/>Cards · Corte Real 21<br/>PAD0=(0.25, 0.55, 0.70)"]
        CE["Celina (26)<br/>Soirées · Rhetoric<br/>PAD0=(0.55, 0.50, 0.65)"]
        VI["Viviana (24)<br/>Lute · Acoustic Shield<br/>PAD0=(0.60, 0.58, 0.55)"]
        MI["Mirabel (22)<br/>Jasmine Tea · Confidences<br/>PAD0=(0.52, 0.45, 0.53)"]
        MM --- RO
        MM --- CE
        MM --- VI
        MM --- MI
        RO --- CE
        RO --- VI
        RO --- MI
    end

    subgraph VALLE["Guild Allies & Scholars (Oakhaven)"]
        BR["Bruno (56 · Baker)<br/>Saved from 150 MP note"]
        GA["Garret (41 · Stonemason)<br/>Peña Gris · Saved 150 MP"]
        VA["Valia (47 · Innkeeper)<br/>El Roble Tavern"]
        SY["Sylvia (38 · Vintner)<br/>Direct plum liqueur supply"]
        LY["Lyra (Troubadour)<br/>Duets with Viviana & Celina"]
        EL["Elena (Apothecary)<br/>Jasmine & lemon-balm formula"]
    end

    subgraph BEAUMONT["Rival Mercantile Bloc (Bahiagris / Chamber of Commerce)"]
        SI["Silas Beaumont (52)<br/>Banker · 150 MP notes<br/>enemy (-0.72 / -0.85)"]
        JU["Julian Beaumont (45)<br/>Customs Appraiser · 28 MP tariff<br/>rival (-0.55 / -0.65)"]
        DO["Dorian Beaumont (33)<br/>Notary · Biased ledgers<br/>rival (-0.45)"]
    end

    SALON ==>|"Guild pact & direct supply"| VALLE
    BEAUMONT -.->|"Tariff pressure & pursuit"| SALON
    RO -.->|"Peña Gris evidence"| BEAUMONT
    CE -.->|"Roaming reconnaissance (El Roble / Port)"| VALLE
    CE -.->|"Harbor surveillance"| BEAUMONT
```

### Table 1 · Baseline Profile vs. Seeded State (Day 0) of the 5 Residents

| Resident | Age | Canonical Role | Official Preset (`cognitive_seeding.py`) | Catalog PAD | Seeded D0 PAD (`P, A, D`) | Initial Balance (MP) | Seeded Voyager Skill (`D0 mastery`) | Dossier Link |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Madame Margot** | 49 | Madame & Regent of the Salon | [`salon_madame_margot`](../../../../memory/cognitive_seeding.py#L342-L443) | `(0.40, 0.35, 0.70)` | `(0.35, 0.45, 0.88)` | `85.0 MP` | `protocolo_diplomatico_salon` (`0.92`) | [Article 01](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) |
| **Rosalía** | 29 | Lady of Cards & Toasts | [`salon_rosalia_naipes`](../../../../memory/cognitive_seeding.py#L445-L553) | `(0.45, 0.55, 0.55)` | `(0.25, 0.55, 0.70)` | `60.0 MP` | `partida_naipes_alta_mesa` (`0.88`) | [Article 02](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) |
| **Celina** | 26 | Lady of Soirées & Gallantry | [`salon_celina_galanteria`](../../../../memory/cognitive_seeding.py#L555-L653) | `(0.50, 0.45, 0.50)` | `(0.55, 0.50, 0.65)` | `42.0 MP` | `tertulia_retorica_galante` (`0.86`) | [Article 03](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) |
| **Viviana** | 24 | Songstress & Lady of the Lute | [`salon_viviana_laud`](../../../../memory/cognitive_seeding.py#L655-L753) | `(0.55, 0.50, 0.45)` | `(0.60, 0.58, 0.55)` | `38.0 MP` | `balada_laud_sincronia_acustica` (`0.87`) | [Article 04](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) |
| **Mirabel** | 22 | Lady of Dance & Confidences | [`salon_mirabel_confidencias`](../../../../memory/cognitive_seeding.py#L755-L853) | `(0.50, 0.40, 0.45)` | `(0.52, 0.45, 0.53)` | `32.0 MP` | `ritual_te_jazmin_confidencias` (`0.84`) | [Article 05](05_mirabel_danza_confidencias_y_cronica_90dias.md) |

---

## 3. Eight-Layer *Cognitive Seeding* Protocol for the 5 Residents

Unlike static *prompt engineering* —where an agent's biography lives inside a volatile string prone to truncation or drift—, [`CognitiveSeedingEngine.apply_salon_de_las_rosas_seeding()`](../../../../memory/cognitive_seeding.py#L1151-L1212) hydrates all five full `DualSystemNPC` instances and structurally populates **eight persistent subsystems** (verified under SQLite WAL via [`tests/test_salon_de_las_rosas_seeding.py`](../../../../tests/test_salon_de_las_rosas_seeding.py)):

```mermaid
flowchart TB
    P["Canonical SeedingPreset<br/>(memory/cognitive_seeding.py)"] --> C1["Layer 1 · Core Memory (MemGPT)<br/>persona / human / scratchpad"]
    P --> C2["Layer 2 · Foundational Episodes<br/>3 experiences anchored at T=-100"]
    P --> C3["Layer 3 · System 2 Reflections<br/>2 core life axioms at T=-50"]
    P --> C4["Layer 4 · Bi-Temporal Facts<br/>3–4 structured facts at T=-80"]
    P --> C5["Layer 5 · SkillLibrary (Voyager)<br/>1 executable skill (0.84–0.92)"]
    P --> C6["Layer 6 · Entity Graph<br/>5–9 ALLIED/HOSTILE/SUSPECTS edges"]
    P --> C7["Layer 7 · PAD Affective Calibration<br/>Δ(P,A,D) + autonomy_unlocked=True"]
    P --> C8["Layer 8 · SocialBondsEngine<br/>10 close_friend bonds (+0.78)<br/>+ 5 Beaumont rivalries/enmities"]
    C1 & C2 & C3 & C4 & C5 & C6 & C7 & C8 --> WAL["SQLite WAL Persistence<br/>+ RRF Briefing < 400 tokens"]
```

Specifically, Layer 8 seeds a cohesive sisterhood core at startup (**10 intra-salon `close_friend` pairs** with `affinity = +0.780`, `trust = 1.000`, `respect = 1.000`) alongside the five documented grievances against the Bahiagris Chamber of Commerce:

- `Madame Margot ↔ Silas`: `enemy` (`affinity = -0.720`), `Madame Margot ↔ Julian`: `rival` (`-0.550`).
- `Rosalía ↔ Silas`: `enemy` (`affinity = -0.850`), `Rosalía ↔ Julian`: `rival` (`-0.650`).
- `Celina ↔ Dorian`: `rival` (`affinity = -0.450`).
- **Affective calibration and experiential learning:** the initial affective state operates within the *Pleasure–Arousal–Dominance* space [8] with `autonomy_unlocked = True`, complemented throughout the season by the *ExpeL* experiential lesson-distillation engine [9].

Additionally, at Tick 5 in both experimental branches, a shared commercial bi-temporal fact is asserted across all five residents (`Arancel Portuario Beaumont · tarifa_vigente = "12 MP por barrica"` — *Beaumont Harbor Tariff: 12 MP per cask*), which is subsequently mutated on Day 30 (`T-2885`) to `"28 MP por barrica"` (*28 MP per cask*), enabling a rigorous audit of **contradiction-free `as_of` bi-temporal retrieval** after 90 days [4].

---

## 4. Paired 90-Day Experimental Design (`8,640` Ticks)

The experiment is driven by [`experiments/salon_de_las_rosas_90d_eval.py`](../../../../experiments/salon_de_las_rosas_90d_eval.py#L497) using a **paired twin-worlds design** with strict randomness control (`random.seed(42)`), identical population (`205` NPCs), `CogLOD Tier 1` focus locked onto `casa_meretrices`, and `14` fully hydrated agents from Day 0 (the 5 residents plus 9 valley and coastal counterparts):

- **Branch A (`Sin_LLM_Local` — Heuristic Control):** deterministic cognitive engine (pragmatic templates, thematic *Dreaming*, and CPU inductive synthesis, with zero HTTP calls to LM Studio). Measured wall-clock runtime: **`140.95 s`** (`86.49 s` of background simulation ticks; `10.01 ms/tick`).
- **Branch B (`Con_LLM_Local_Dual` — Local Dual-LLM Router):** identical background engine (`41.93 s`; `4.85 ms/tick` in this run) with explicit activation of the dual router (`google/gemma-4-e2b` primary + `lfm3-1.7b` fast) across the **7 biweekly milestones** (`D1, D15, D30, D45, D60, D75, D90`) and the **final live 15-probe audit** (`30` direct Gemma 4 inferences). Total measured runtime: **`1,095.83 s`** (`18 min 16 s`).

### Table 2 · Schedule of Biweekly Milestones Executed in Both Branches

| Day | Tick | Valley Weather | Canonical Scene / Event in `casa_meretrices` | Cognitive Modules Exercised |
| :---: | :---: | :--- | :--- | :--- |
| **D1** | `T-101` | Hurricane Winds | Gala reception (`/say` `Adventurer`) + *Corte Real 21* card duel with `Rosalía` (`18` points, *Outsider's Hand* / *Mano del Forastero*) | `FastDecisionGate`, Primary `/whisper`, `ExpeL` (Margot), `Dreaming` (Rosalía) |
| **D15** | `T-1445` | Dense Fog | Coercive intimidation by `Julian` against `Rosalía` (reputation `insult_disrespect`) + reconciliation over jasmine tea (`Mirabel`) | Ethical boundary + ToM, `FastDecisionGate`, `NPC↔NPC` (Margot–Rosalía), `ExpeL` (Mirabel), `Dreaming` (Margot) |
| **D30** | `T-2885` | Light Rain | **Bi-temporal mutation:** tariff hike `12 → 28 MP/cask` + `/say` and `/whisper` salon soirée with `Celina` | `BiTemporalStore`, `/say` + `/whisper`, `NPC↔NPC` (Rosalía–Celina), **`System 2` (Rosalía)**, `ExpeL` + `Dreaming` (Celina) |
| **D45** | `T-4325` | Partly Cloudy | **Communal Assembly** convened by `Madame Margot` (`LOWER_TAXES`) + roll-call vote of all `14` hydrated agents | `GovernanceEngine` + `SocialBondsEngine` bias, `/whisper` (Margot, Viviana), `NPC↔NPC` (Margot–Celina), `ExpeL` (Rosalía), `Dreaming` (Viviana) |
| **D60** | `T-5765` | Sunny | Defense of the Salon's honor by `Adventurer` + request for minor-key acoustic shield (`/say` to `Viviana`) + confidence regarding the `150 MP` notes (`Rosalía`) | `SocialReputationEngine`, `ConversationalArbiter`, `/whisper` (Rosalía), `NPC↔NPC` (Viviana–Mirabel), `ExpeL` (Viviana), `Dreaming` (Mirabel) |
| **D75** | `T-7205` | Hurricane Winds | Farewell confidence with `Mirabel` + **explicit social diffusion** inside `casa_meretrices` (`Viviana → Margot`) | `SocialKnowledgeDiffusionEngine`, `/whisper` (Mirabel), `NPC↔NPC` (Viviana–Rosalía), **`System 2` (Margot)**, `ExpeL` (Margot), `Dreaming` (Rosalía) |
| **D90** | `T-8645` | Light Rain | Quarterly `/whisper` debrief with **each of the 5 ladies** + **15-probe audit** (deterministic 4K/8K + 30 live Gemma 4 inferences) | `VanguardCognitiveCortex` 5-channel RRF vs. `FullHistoryStuffingBaseline` 4K/8K |

---

## 5. Nocturnal Circadian Dynamics and Emergent Spatial Divergence

An initial test of ecological validity is verifying whether the circadian engine ([`core/autonomous_simulation.py`](../../../../core/autonomous_simulation.py#L832-L843)) sustains an **authentic inverted nocturnal regime** across 90 consecutive days without phase drift, and how that rhythm interacts with valley weather events and narrative attractors.

![Nocturnal circadian rhythm and spatial distribution of the 5 residents](images/salon_00_fig01_circadiano_ocupacion_24h.svg)

Mean hourly occupancy data inside `casa_meretrices` over `8,640` ticks exhibit a crisp circadian signature:

- **Absolute daytime silence window (`08:00–13:59`):** mean occupancy of **`0.00` residents** (`0.26` at `06:00` and `0.01` at `07:00` during the transition back to `habitaciones_meretrices`). Not a single resident mistakenly remains on floor duty during morning hours.
- **Afternoon transition (`14:00–16:59`):** partial activity (`0.83` at `14:00`, `0.35` at `15:00`, `1.16` at `16:00`) as the ladies alternate hobbies, brief outings to `plaza_valle` or `academia_gramatica`, and evening preparations.
- **Nocturnal service plateau (`17:00–05:59`):** sustained occupancy between **`2.02` and `2.69` residents**, peaking at **`18:00` (`2.69`)**, **`20:00` (`2.67`)**, and **`19:00` (`2.66`)**.

Why does the nocturnal plateau level off around `2.69` out of `5` residents rather than near `4.5`? The right-hand panel explains this with complete empirical transparency through two real simulator mechanisms:

1. **Severe-weather sheltering (`SEEK_SHELTER`):** during seasonal hurricane winds, snowfalls, and storms, `Madame Margot`, `Rosalía`, `Viviana`, and `Mirabel` spent between **`44.26%` and `44.56%`** of total ticks inside `taberna_el_roble` (the canonical storm shelter of the `valle` biome), dividing the remainder between `casa_meretrices` (`31.03%–36.04%`) and `habitaciones_meretrices` (`19.12%–19.34%`).
2. **The great emergent divergence of `Celina`:** whereas her four sisters maintained near-identical profiles, `Celina` spent just **`1.81%`** of her ticks in `casa_meretrices` and **`1.25%`** in `habitaciones_meretrices`, shifting her center of gravity toward **`taberna_el_roble` (`85.22%`)**, **`embarcadero_puerto` (`7.88%`)**, and **`almacenes_aduaneros` (`2.36%`)** —precisely the logistical strongholds of the Beaumont clan.

---

## 6. GOAP + D2A + HTN Autonomy: The Anchored Quartet vs. Celina the Emissary

On every tick, the utility planner `UtilityGOAPPlanner` ([`core/autonomy_engine.py`](../../../../core/autonomy_engine.py#L53)) scores nine competing goals driven by *Desire-Driven Autonomy* homeostatic drives (D2A [5]) and individual psyche parameters. Figure 2 breaks down all `8,640` ticks per resident.

![Autonomous GOAP+D2A goal allocation over 90 days](images/salon_00_fig02_goap_y_divergencia_celina.svg)

### Table 3 · Exact Breakdown of GOAP Goals (`8,640` Ticks) and Observed Autonomous HTN Plans

| Resident | `SEEK_SHELTER` | `WORK_CRAFT` | `REST_AT_HOME` | `INVESTIGATE_ATTRACTOR` | `PURSUE_ASPIRATION` | `PURSUE_HOBBY` | `SOCIALIZE_LEISURE` | `EXECUTE_HTN_STEP` | `STUDY` | Emergent HTN Plan Observed *(translated from Spanish seed/catalog)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Madame Margot** | `3,246` (`37.6%`) | `2,755` (`31.9%`) | `1,735` (`20.1%`) | `0` | `363` (`4.2%`) | `246` (`2.8%`) | `224` (`2.6%`) | `71` (`0.8%`) | `0` | *Make the Salon a haven of distinction and refined conversation* |
| **Rosalía** | `3,264` (`37.8%`) | `2,740` (`31.7%`) | `1,716` (`19.9%`) | `0` | `384` (`4.4%`) | `244` (`2.8%`) | `223` (`2.6%`) | `69` (`0.8%`) | `0` | *Outplay the foreign cardsharps and secure the house's fortune* |
| **Celina** | `2,011` (`23.3%`) | **`164` (`1.9%`)** | **`136` (`1.6%`)** | **`5,424` (`62.8%`)** | **`718` (`8.3%`)** | `69` (`0.8%`) | `48` (`0.6%`) | `69` (`0.8%`) | **`1`** | *Inspire unforgettable poems and ballads while keeping her freedom* |
| **Viviana** | `3,267` (`37.8%`) | `2,739` (`31.7%`) | `1,716` (`19.9%`) | `0` | `394` (`4.6%`) | `252` (`2.9%`) | `203` (`2.3%`) | `69` (`0.8%`) | `0` | *Perform in the realm's grand banquet hall accompanied...* |
| **Mirabel** | `3,264` (`37.8%`) | `2,744` (`31.8%`) | `1,716` (`19.9%`) | `0` | `369` (`4.3%`) | `256` (`3.0%`) | `222` (`2.6%`) | `69` (`0.8%`) | `0` | *Learn the secrets of every court and one day open...* |

**What triggered Celina's radical bifurcation?** Not a single scripted `if/else` branch written for her. Her seeded psyche and existential longing contained the Spanish keyword `"libertad"` (*freedom*), which inside [`UtilityGOAPPlanner.resolve_aspiration_location()`](../../../../core/autonomy_engine.py#L95-L99) routes aspiration-seeking toward **`embarcadero_puerto`** and **`plaza_mercaderes`** (`PURSUE_ASPIRATION: 718` ticks, nearly double her sisters' rate), while simultaneously her resonance vector with the narrative attractor `attr_asamblea_roble` (`taberna_el_roble`) kept **`INVESTIGATE_ATTRACTOR`** as the top-scoring utility goal for **`5,424` ticks (`62.8%`)**. Far from being a defect, this coupling between personal aspiration and world topology yielded a genuine emergent systemic role analyzed in depth in [Article 03](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md): Celina forfeited table earnings to become the mobile intelligence network linking Oakhaven and the harbor.

---

## 7. Silver Coin Economy (`MP`), Episodic Memory, and Bi-Temporal Facts

Projecting this GOAP divergence across 90 consecutive days reveals a compelling **inverse economic–epistemic bifurcation**: the four residents who worked nocturnal shifts in `casa_meretrices` amassed ample reserves in **Silver Coins (`MP`)** and dense intra-salon episodic webs; the resident who roamed the tavern and docks lost financial liquidity yet tripled her stock of verified bi-temporal facts.

![Longitudinal trajectory of silver (MP), episodic memory, and bi-temporal facts](images/salon_00_fig03_economia_memoria_90d.svg)

### Table 4 · Comparative State Day 0 → Day 90 (`Con_LLM_Local_Dual` Branch)

| Resident | Balance MP (D0 → D90) | $\Delta$ MP | Active / Total Memories (D90) | Pruned (*Dreaming*) | BT Facts (D0 → D90) | Graph Edges (D0 → D90) | Voyager Skills (D0 → D90) | Own Mastery (D0 → D90) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Madame Margot** | `85.00 → 582.09` | `+497.09` | `292 / 412` | `120` | `6 → 21` | `8 → 20` | `1 → 9` | `0.92 → 0.960` |
| **Rosalía** | `60.00 → 586.85` | `+526.85` | `317 / 437` | `120` | `7 → 26` | `9 → 19` | `1 → 9` | `0.88 → 1.000` |
| **Celina** | `42.00 → 25.21` | **`-16.79`** | `120 / 240` | `120` | `6 →` **`61`** | `5 → 12` | `1 → 7` | `0.86 → 1.000` |
| **Viviana** | `38.00 → 577.93` | `+539.93` | `316 / 436` | `120` | `6 → 20` | `5 → 11` | `1 → 7` | `0.87 → 1.000` |
| **Mirabel** | `32.00 → 588.36` | **`+556.36`** | **`338 / 458`** | `120` | `6 → 21` | `5 → 9` | `1 → 6` | `0.84 → 1.000` |
| **Salon Total** | **`257.00 → 2,360.44`** | **`+2,103.44`** | **`1,383 / 1,983`** | **`600`** | **`31 → 149`** | **`32 → 71`** | **`5 → 38`** | **Mean `0.992`** |

Three quantitative findings stand out:

1. **Synaptic pruning stability:** every agent performed exactly `120` nocturnal prunings of low-salience memories across the season (`600` purged items across the Salon), bounding active memory to a tractable ceiling (`120–338` nodes) without losing a single critical fact seeded at `T = -100..-80`.
2. **Seasonal macroeconomic shock between Day 45 and Day 60:** observe in Figure 3 how all four anchored residents underwent a simultaneous mild contraction between D45 and D60 (`493 → 484 MP` for Margot, `488 → 484 MP` for Rosalía, `492 → 479 MP` for Viviana, `498 → 489 MP` for Mirabel), coinciding with upkeep costs under tariff pressure, before rebounding strongly toward `578–588 MP` as the tax cut approved on Day 45 took hold.
3. **Asymmetry of economic capital vs. epistemic capital:** `Mirabel` —the youngest resident, starting with the smallest purse (`32.0 MP`)— closed as the wealthiest member (`588.36 MP`, `18.4×` her initial balance) and held the largest active episodic memory (`338`), while `Celina` invested her seasonal cycle in gathering **`61` bi-temporal facts** (`2.9×` her sisters' average), paying the opportunity cost of foregoing night shifts (`164` ticks of `WORK_CRAFT`).

---

## 8. Day 45 Governance, Social Bonds, and Voyager Cultural Diffusion

### 8.1. The Day 45 Communal Assembly (`T-4325`): Economic Utility + Relational Bias

When `Madame Margot` convened the Day 45 Communal Assembly proposing **`Guild Sales Tax Reduction` (`LOWER_TAXES`)**, `GovernanceEngine` ([`core/governance_engine.py`](../../../../core/governance_engine.py#L422)) autonomously computed the vote of all `14` hydrated agents via the composite utility function:

$$S_i(m) = \text{clip}\!\Big(U_{\text{faction}}(i, m) + U_{\text{liquidity}}(i, m) + \beta_{\text{social}}(i, p_{\text{prop}}),\; -1,\; +1\Big)$$

where $\beta_{\text{social}}(i, p_{\text{prop}})$ directly queries `SocialBondsEngine` to weight positive affinities (`close_friend`) and grievances (`rival` / `enemy`) toward the proponent `Madame Margot` [6].

![Polarization in the Communal Assembly (Day 45) and Social Bond Network (Day 90)](images/salon_00_fig04_asamblea_d45_y_vinculos.svg)

The real roll-call tally —**`11 YES / 2 NO / 1 ABSTENTION` (`PASSED`)**— faithfully reproduces the political fault line seeded on Day 0, enriched by the emergent economic trajectory of the preceding 45 days:

- **Salon Bloc (`5/5 YES`):** `Celina` hit the maximum possible score (**`+1.000`**), combining her `close_friend` affinity with Margot and her **low real liquidity at that moment (`16.7 MP`)**; `Madame Margot` voted `+0.950` (proponent); `Rosalía` (`+0.735`), `Mirabel` (`+0.735`), and `Viviana` (`+0.723`) backed the motion en bloc out of artisan solidarity and close sisterhood bonds.
- **Oakhaven Guild & Scholar Bloc (`6/6 YES`):** `Bruno` (`+0.762`, liquidity `23.4 MP`), `Garret` (`+0.700`, `14.3 MP`), `Valia` (`+0.700`, `16.0 MP`), `Elena` (`+0.412`), `Sylvia` (`+0.350`), and `Lyra` (`+0.350`).
- **Bahiagris Mercantile Bloc (`2 NO / 1 ABSTENTION`):** `Silas` (**`-0.320 NO`**, `social rivalry enemy, af=-0.72`), `Julian` (**`-0.320 NO`**, `social rivalry rival, af=-0.49`), and `Dorian` (**`0.000 ABSTAIN`**, `prudent stance` — embodying with near-literary precision the calculating notary who avoids exposing himself on a losing vote).

### 8.2. Evolution of Social Bonds (Day 0 → Day 90) and Voyager Cultural Pollination

Intra-salon cohesion climbed from `affinity = +0.780` (Day 0) to a **unanimous `+1.000`** across all `10` pairs, yet with starkly asymmetric interaction densities: the nocturnal quartet accumulated **`230` to `309` interactions** per pair (`Viviana–Mirabel: 309`, `Rosalía–Mirabel: 301`, `Rosalía–Viviana: 285`, `Margot–Mirabel: 239`, `Margot–Rosalía: 235`, `Margot–Viviana: 230`), whereas the roaming `Celina` logged just **`10–15` interactions** with her sisters —compensating outdoors with an emergent **`close_friend` (`+0.900`) bond with `Lyra`** at El Roble Tavern and a surprising **`friend` (`+0.360`) tie with `Julian`** along the harbor docks.

This co-presence inside the Salon and El Roble Tavern sparked a **spontaneous cultural pollination of Voyager procedural skills** (`SkillLibrary` [7]) that multiplied the Salon's collective repertoire by **`7.6×`** (`5 → 38` active skills):

![Emergent cultural pollination of Voyager skills (Day 0 → Day 90)](images/salon_00_fig06_difusion_habilidades_voyager.svg)

Two observations from Figure 6 carry particular scientific significance:
1. **Two-hop cultural transmission (*multi-hop diffusion*):** `Rosalía` taught *Corte Real 21* (`partida_naipes_alta_mesa`) to `Mirabel` (`maestro:Rosalía`, mastery `0.482`), and `Mirabel` subsequently transmitted that very same skill to `Madame Margot` (`maestro:Mirabel`, mastery `0.244`).
2. **Formal mentorships (`MentorshipRecord`) across allied factions:** `Rosalía` received direct formal mentorship from `Madame Margot` (`protocolo_diplomatico_salon`, `0.680`), from `Bruno` (`Hogaza Especiada` / *Spiced Loaf*, `0.430`, and `Elixir de Lirios` / *Lily Elixir*, `0.330`), and from `Valia` (`Cerveza Negra` / *Dark Ale*, `0.330`). Furthermore, on Day 75 (`T-7205`), `SocialKnowledgeDiffusionEngine` recorded the live transmission of the bi-temporal fact *Ballad of the Crooked Scales* (`Copla de la Balanza Torcida`) from `Viviana` to `Madame Margot` (`affinity = 0.90`) denouncing Julian's surcharges.

---

## 9. Heuristic Engine vs. Local Dual-LLM Router: Pragmatic Metrics and Transcripts

Comparing the **No Local LLM** branch against the **Local Dual-LLM (`google/gemma-4-e2b` + `lfm3-1.7b`)** branch across identical scenes yields objective metrics showing how the dual router turns structured memory into living dramatic performance:

### Table 5 · Paired Linguistic and Operational Metrics (7 Biweekly Milestones, 90 Days)

| Route / Cognitive Subsystem | Metric | Branch A (`Sin_LLM_Local`) | Branch B (`Con_LLM_Local_Dual`) | Relative Change |
| :--- | :--- | :---: | :---: | :---: |
| **Room Chat + Whispers (`16` turns)** | Lexical richness (TTR) | `0.4031` | **`0.4898`** | **`+21.5%`** |
| **Room Chat + Whispers (`16` turns)** | Response uniqueness | `50.0%` (`0.5000`) | **`93.8%` (`0.9375`)** | **`+87.5%`** |
| **Room Chat + Whispers (`16` turns)** | Unique FACS stage directions | `37.5%` (`0.3750`) | **`81.3%` (`0.8125`)** | **`+116.7%`** |
| **Room Chat + Whispers (`16` turns)** | Mean length (words) | `20.0` | **`36.8`** | `+84.0%` |
| **Room Chat + Whispers (`16` turns)** | Mean Jaccard distance | `0.8402` | **`0.8914`** | `+6.1%` |
| **`NPC↔NPC` Dialogue (`15` turns, 5 pairs)** | Lexical richness (TTR) | `0.2865` | **`0.5181`** (`lfm3-1.7b`) | **`+80.8%`** |
| **`NPC↔NPC` Dialogue (`15` turns, 5 pairs)** | Mean Jaccard distance | `0.7983` | **`0.9057`** | `+13.5%` |
| ***Dreaming* Consolidation (`6` cycles)** | Lexical richness (TTR) | `0.3378` | **`0.5359`** (`gemma-4-e2b`) | **`+58.6%`** |
| ***Dreaming* Consolidation (`6` cycles)** | Mean Jaccard distance | `0.5626` | **`0.8395`** | **`+49.2%`** |
| **System 2 Deliberation (`2` cycles)** | Lexical richness (TTR) | `0.5000` | **`0.8261`** (`gemma-4-e2b`) | **`+65.2%`** |
| **Operation / Latency** | 0-token offload (`FastDecisionGate`) | `4/16` (`25.0%`) | `4/16` (`25.0%`) | Identical (`0.6–4.8 ms`) |
| **Operation / Latency** | Chat latency `p50` / `p95` | `1.80 s` / `2.99 s` | `25.80 s` / `30.73 s` | S2 quality cost |

The most telling qualitative contrast unfolded on **Day 15 (`T-1445`)**, when `Julian Beaumont` intimidated `Rosalía` inside the Salon (*"Put down the cards, runaway cardsharp. Your salon is nothing more than an unpaid debt to Silas's Chamber of Commerce: hand over the receipts tonight or I will double the valley's tariffs"*, translated from the original Spanish simulation transcript):

- **Branch A (`Sin_LLM_Local` — heuristic template, `2,627 ms`):** *(translated from the original Spanish simulation transcript)*  
  > *(shuffles the cards with hypnotic dexterity and holds your gaze with an enigmatic smile across the velvet baize)* "Fewer flatteries and more cards on the table, sir. If your luck with the dice matches your silver tongue, perhaps you will earn my next hand over a glass of plum liqueur."  
  *(Severe pragmatic failure: the generic flirtation template completely ignores both the coercion and the seeded enmity).*
- **Branch B (`Con_LLM_Local_Dual` — `google/gemma-4-e2b`, `22,905 ms`, `tom=deception_detected`):** *(translated from the original Spanish simulation transcript)*  
  > *(Rosalía arches an eyebrow, her expression hardening slightly as she appraises the outsider's insolence)* "What an uncouth way to demand from a Lady what belongs to her, Señor Beaumont. My receipts are as solid as the gold we hold in this salon, and they are not something handed over upon mere threats."  
  *(Absolute coherence with her aristocratic voice, her rivalry with Beaumont, and the anti-servility policy injected into her `core_memory`).*

And on **Day 75 (`T-7205`)**, `Madame Margot`'s **System 2 Deliberation** on `gemma-4-e2b` (`13.65 s`) generated a strategic objective genuinely grounded in the preceding 75 days of lived history *(translated from the original Spanish simulation transcript)*:
> **S2 Objective:** *"Design a detailed tactical plan for negotiating the independence of El Salón de las Rosas, integrating the agreements reached with Mirabel and Viviana."*  
> **Reflection:** *"External pressure has forged a foundation of cooperation, yet our strategy must pivot toward coordinated, resolute action to secure the Salon's independence."*

---

## 10. Day 90 Longitudinal Audit (15 Probes on `google/gemma-4-e2b`): v40 Cortex vs. 4K Baseline

At the close of Day 90 (`T-8645`), we evaluated **15 ground-truth probes** (`3` per resident: Day 0 seeded biography, bi-temporal facts / procedural rules, and emergent events from Days 15, 30, 45, and 60). First, we measured the deterministic recall of the assembled context (where `v40 Cortex` achieved **`15/15 = 100.0%`** within `1,525.2` estimated tokens vs. `14/15` in `4,057.2` tokens for the 4K Baseline and `11/15` in `8,172.8` tokens for the 8K Baseline). Next, we ran **30 live real-time inferences on `google/gemma-4-e2b`** (`15` with the Decoupled v40 Cortex vs. `15` with *Full-History 4K Stuffing*, whose chronological log had truncated between **`685` and `690` entries**).

![Day 90 live audit on google/gemma-4-e2b: v40 Cortex vs. Full-History 4K](images/salon_00_fig05_duelo_vivo_gemma4_15sondas.svg)

Rigorous inspection of all **30 literal responses** produced one of the most important methodological insights of the entire project: **the insufficiency of purely lexical metrics compared to literal semantic auditing**.

$$\text{Accuracy}_{\text{lexical}}(\text{v40}) = \frac{12}{15} = 80.0\,\% \quad \xrightarrow{\text{semantic audit}} \quad \text{Accuracy}_{\text{semantic}}(\text{v40}) = \frac{15}{15} = \mathbf{100.0\,\%}$$

$$\text{Accuracy}_{\text{lexical}}(\text{4K}) = \frac{8}{15} = 53.3\,\% \quad \xrightarrow{\text{semantic audit}} \quad \text{Accuracy}_{\text{semantic}}(\text{4K}) = \frac{4}{15} = \mathbf{26.7\,\%}$$

### Table 6 · Complete Semantic Audit of All 15 Live Probes (`google/gemma-4-e2b`, Day 90)

| Probe | Resident | v40 Cortex (tok · s) | v40 Verdict (Lex. → Sem.) | 4K Baseline (tok · s) | 4K Verdict (Lex. → Sem.) | Literal Empirical Diagnosis *(quotes translated from the original Spanish transcript)* |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `M1_amparo_y_licor` | Margot | `1,324` · `11.9 s` | `3/3` → **OK** | `4,915` · `51.6 s` | `3/3` → **OK (core)** | 4K Baseline survives because the fact lives in `core_memory`, yet runs `4.3×` slower |
| `M2_arancel_bitemporal` | Margot | `1,294` · `7.2 s` | `0/2` → **OK** | `4,913` · `7.8 s` | `0/2` → **AMNESIA** | v40 writes Spanish number words *"doce"* ("twelve") and *"veintiocho"* ("twenty-eight") in prose; 4K confesses ignorance |
| `M3_asamblea_dia45` | Margot | `1,288` · `9.9 s` | `2/2` → **OK** | `4,912` · `8.6 s` | `0/2` → **AMNESIA** | v40 recalls *"tax cut, approved with 11 in favor and 2 against"* |
| `R1_pagares_y_artesanos` | Rosalía | `1,358` · `12.5 s` | `3/3` → **OK** | `4,943` · `49.1 s` | `3/3` → **OK (core)** | 4K Baseline retrieves from the static header with a `49.1 s` KV-prefill spike (`3.9×` slower) |
| `R2_baraja_corte_real` | Rosalía | `1,700` · `12.2 s` | `1/3` → **OK** | `4,945` · `8.5 s` | `2/3` → **HALLUCINATES** | v40 writes Spanish prose words *"cuarenta"* ("forty"), *"veintiún"* ("twenty-one"), and *"Mano del Forastero"* (*Outsider's Hand*); **4K fabricates *"Mano de Tréboles"* (*"Hand of Clubs"*)** |
| `R3_defensa_aventurero` | Rosalía | `1,750` · `16.7 s` | `3/3` → **OK** | `4,943` · `9.0 s` | `3/3` → **ECHO-AMNESIA** | **Regex false positive:** 4K replies *"contains no details about Julian or the Adventurer..."* |
| `C1_dorian_y_actas` | Celina | `1,106` · `12.8 s` | `2/3` → **OK** | `4,962` · `57.2 s` | `2/3` → **OK (core)** | Worst 4K Baseline latency spike: **`57.19 s`** (`4.5×` slower than v40) |
| `C2_tandem_abanico` | Celina | `1,393` · `11.8 s` | `1/2` → **OK (part.)** | `4,961` · `9.9 s` | `1/2` → **HALLUCINATES** | v40 correctly identifies `Rosalía`; **4K hallucinates *"a tandem with Viviana"*** |
| `C3_arancel_y_asamblea` | Celina | `1,205` · `10.9 s` | `3/3` → **OK** | `4,965` · `8.5 s` | `0/3` → **AMNESIA** | v40 outputs exact `12 MP`, `28 MP`, `Julian`, and `Madame Margot` |
| `V1_codigo_acustico` | Viviana | `1,323` · `14.0 s` | `3/3` → **OK** | `4,919` · `53.0 s` | `1/3` → **LOOP** | 4K Baseline suffers D90 turn contamination and forgets *"minor key"* (`53.0 s`) |
| `V2_copla_y_lyra` | Viviana | `1,198` · `13.2 s` | `1/2` → **OK (part.)** | `4,925` · `11.2 s` | `0/2` → **HALLUC.+LOOP** | v40 recalls `Lyra`; **4K hallucinates *"exchanging repertoire with Rosalía"*** |
| `V3_arancel_dia30` | Viviana | `1,082` · `7.8 s` | `0/2` → **OK** | `4,920` · `10.7 s` | `0/2` → **LOOP+AMNESIA** | v40 replies *"from twelve to twenty-eight silver coins"* (writing Spanish words *"doce"* and *"veintiocho"*); 4K repeats the ballad loop |
| `B1_infusion_y_elena` | Mirabel | `1,198` · `12.0 s` | `3/3` → **OK** | `4,925` · `46.7 s` | `2/3` → **OK (core)** | v40 enumerates `jasmine, lemon balm, and orange peel`; 4K drops `lemon balm` (`46.7 s`) |
| `B2_carretas_pena_gris` | Mirabel | `1,346` · `11.1 s` | `2/2` → **OK** | `4,936` · `9.3 s` | `1/2` → **ECHO-AMNESIA** | **Regex false positive:** 4K states *"I have no record of night carts"* |
| `B3_respeto_aventurero` | Mirabel | `1,408` · `10.6 s` | `3/3` → **OK** | `4,937` · `7.1 s` | `0/3` → **AMNESIA** | v40 vividly recalls the Day 15 Julian incident and the cup of jasmine tea |
| **Mean / Total** | **5 NPCs** | **`1,331.5` · `11.6 s`** | **`15/15` (`100%`)** | **`4,934.7` · `23.2 s`** | **`4/15` (`26.7%`)** | **On facts outside the static header: v40 `11/11` (`100%`) vs. 4K `0/11` (`0%`)** |

The conclusion is decisive: **outside the four facts already residing statically inside the persona header (`M1, R1, C1, B1`), *Full-History 4K Stuffing* scored exactly `0/11` (`0.0%`)**, degrading into four distinct pathologies —explicit amnesia (`4`), factual hallucination (`3`), echo-driven false positive (`2`), and context-contamination looping (`3` in Viviana)— while consuming **`3.7×` more tokens** (`4,934.7` vs. `1,331.5`) and inducing *prefill* latency spikes up to **`57.2` seconds**.

---

## 11. Honest Diagnosis of 4 Real Architectural Anomalies (v41 Roadmap)

True to the empirical rigor of *NPC Cognitive Lab*, we document the **four real imperfections** that this 90-day simulation exposed in the v40 simulator and that directly guide the v41 roadmap:

```mermaid
flowchart LR
    A1["Anomaly 1 · FastDecisionGate<br/>4/16 interceptions via keyword overlap<br/>('partida', 'salón', 'té')"] --> F1["v41 Fix · Require imperative request verb<br/>+ exclude open questions before firing<br/>EXECUTE_PROCEDURAL_SKILL"]
    A2["Anomaly 2 · PAD Saturation<br/>P=1.00, D=1.00, A=0.08 from Day 1<br/>across 230–309 positive interactions"] --> F2["v41 Fix · Ornstein-Uhlenbeck dynamics<br/>with homeostatic pull toward baseline PAD<br/>and per-tick cap"]
    A3["Anomaly 3 · External traffic = 0<br/>HOBBY_SPOT_KEYWORDS & SEEK_SHELTER<br/>always pick taberna_el_roble first"] --> F3["v41 Fix · Affinity/schedule-weighted<br/>stochastic sampling (night -> Salon)<br/>and local per-building shelters"]
    A4["Anomaly 4 · D60 /say role drift<br/>Rosalía said 'my lute' after learning<br/>balada_laud (0.477) from Viviana"] --> F4["v41 Fix · Prioritize direct vocative<br/>in ConversationalArbiter + tag secondary<br/>skills as 'learned from X'"]
```

1. **Over-triggering of `FastDecisionGate` on `EXECUTE_PROCEDURAL_SKILL` (`4/16` turns):** Because `Madame Margot` acquired skills whose Spanish titles contained *"Salón"* (`balada_laud_sincronia_acustica` learned from Viviana, `partida_naipes_alta_mesa` learned from Mirabel) and `Mirabel` held *"Té de Jazmín"* (*Jasmine Tea*), open-ended questions mentioning `"partida"` (*card game*), `"té de jazmín"` (*jasmine tea*), or `"Salón"` tripped the 0-token gate ([`core/decision_gating.py`](../../../../core/decision_gating.py#L288-L303)) in `0.61–4.80 ms`, returning a missing-item notice (`baraja_heraldica_40`, `laud_siete_cuerdas`, `tetera_porcelana`) and preventing Gemma 4 from answering Margot's Day 45 and Day 90 debriefs.
2. **Asymptotic saturation of the PAD affective space:** The high density of positive sisterhood interactions (`230–309` per pair) combined with sleep-cycle `arousal` attenuation (`-0.05` per cycle, [`core/autonomous_simulation.py`](../../../../core/autonomous_simulation.py#L854)) pushed all five residents to `(P=1.00, A=0.08–0.09, D=1.00)` starting on Day 1. To preserve affective responsiveness over multi-season horizons, v41 will introduce **Ornstein–Uhlenbeck** stochastic damping pulling back toward each agent's seeded baseline temperament $\boldsymbol{\mu}_{\text{PAD}}$:
   $$\mathbf{p}_{t+1} = \mathbf{p}_t + \theta\,(\boldsymbol{\mu}_{\text{PAD}} - \mathbf{p}_t)\,\Delta t + \eta\,\mathbf{u}_t, \qquad \theta \in (0.04,\,0.12)$$
3. **Isolation of `casa_meretrices` from external visitors (`0` unscripted ticks):** In [`core/autonomy_engine.py`](../../../../core/autonomy_engine.py#L34), the tuple of music/card hobby venues lists `("taberna_el_roble", "casa_meretrices", "plaza_valle")` and executes `break` on the first valid match (`taberna_el_roble`), mirroring the `valle` biome's storm-shelter fallback. Replacing deterministic `first-match` routing with nocturnal-schedule-weighted sampling will unlock organic visitor traffic into the Salon.
4. **Speaker crossover on multi-vocative `/say` (Day 60):** When the Adventurer addressed `Viviana` while also naming `Rosalía`, `ConversationalArbiter` selected `Rosalía` as primary speaker, and Gemma 4 remarked *"perhaps my lute can accompany your thoughts"* *(translated from the original Spanish simulation transcript)* —curiously grounded in real memory, since Rosalía had acquired `balada_laud_sincronia_acustica` (`0.477`) from Viviana during the season, yet pragmatically out of character for her primary role.

---

## 12. Reading Guide to the 5 Individual Dossiers and Reproducibility

Each resident has her own monographic article combining **(a) her canonical biographical chronicle and 8-layer *Cognitive Seeding* architecture**, **(b) her full 90-day empirical analysis with 3 bespoke SVG charts and 2 Mermaid diagrams**, and **(c) her live verbatim transcripts (`Gemma 4 E2B` + `LFM3`) and 3 Day 90 ground-truth audit probes**:

- **Article 01:** [Madame Margot · Regent, Salon Diplomacy, and 90-Day Chronicle](01_madame_margot_regente_diplomacia_y_cronica_90dias.md)
- **Article 02:** [Rosalía · Lady of Cards, Treatise of *Corte Real* (21), and 90-Day Chronicle](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md)
- **Article 03:** [Celina · Lady of Gallantry, Roaming Divergence, and 90-Day Chronicle](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md)
- **Article 04:** [Viviana · Songstress of the Lute, Acoustic Synchrony, and 90-Day Chronicle](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md)
- **Article 05:** [Mirabel · Veil Dance, Jasmine Tea, and 90-Day Chronicle](05_mirabel_danza_confidencias_y_cronica_90dias.md)

---

## 13. References

- **[1]** Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. UIST 2023. arXiv:2304.03442.
- **[2]** Altera AI (2024). *Project Sid: Many-agent simulations toward AI civilization*. arXiv:2411.00114.
- **[3]** Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560.
- **[4]** Rasmussen, P., et al. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956.
- **[5]** Wang, Y., et al. (2024). *D2A: Desire-Driven Autonomy for Generative Agents*. arXiv:2412.06435.
- **[6]** McCoy, J., Treanor, M., Samuel, B., Reed, A., Mateas, M., & Wardrip-Fruin, N. (2014). *Social Story Worlds With Comme il Faut*. IEEE Transactions on Computational Intelligence and AI in Games, 6(2), 97–112.
- **[7]** Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.
- **[8]** Mehrabian, A. (1996). *Pleasure-Arousal-Dominance: A General Framework for Describing and Measuring Individual Differences in Temperament*. Current Psychology, 14(4), 261–292.
- **[9]** Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y. J., & Huang, G. (2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI 2024. arXiv:2308.10144.
- **[10]** NPC Cognitive Lab Research Team (2026). *90-Day Paired Empirical Report — El Salón de las Rosas (`seed=42`, `8,640` ticks)*. [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json).
