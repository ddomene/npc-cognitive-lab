# V2-05 · The World Historian (§16): Forensic Chronicles, Anti-Hallucination Fact-Checking Gate, and Interactive Studio

> **NPC Cognitive Lab V2 Scientific Series — Part I (Architecture and Foundations)**  
> **Document:** `V2-05` · **Status:** ✅ Published · **Evaluated engine:** `NPC Cognitive Lab v2` (`v2` branch, `182/182` passing tests)  
> **Empirical dataset:** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`14/14` live LLM chronicles verified with `command-a` · `grounding_score = 1.0000` · `0` unblocked hallucinations)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🇩🇪 Deutsch](../de/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)

[⬅️ V2-04: Multiscale Simulation, Transitions & Multi-Society](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🏠 V2 Series Index](README.md) · [▶️ V2-06: PFC §18 Evaluation, Engineering & Security](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [📚 Main README](../../../README.en.md)

---

![V2-05 Cover: The World Historian and the Mathematical Anti-Hallucination Gate](../images/v2_05_portada_historiador_forense.jpg)
*Editorial illustration V2-05: Read-only historiographic observatory. On the left, tablets, annals, and objective simulator records project a directed causal graph of verifiable events; in the center, the mathematical verification gate (`Fact-Checking Gate`) blocks and deflects threads of hallucination and anachronism while allowing only traceable beams to pass through into multi-format chronicles.*

---

## Executive Summary

In multi-agent simulations with prolonged historical memory, the leap from *storing events* to *explaining a society's history with scientific rigor* routinely collapses due to the same structural flaw: delegating narration to a Large Language Model (LLM) without formal verification. Without a deterministic barrier, generative narrators introduce anachronisms, conflate physical presence with causal authorship, contaminate objective facts with factional rumors, and freeze the simulation loop for seconds of network inference.

This article presents the architecture, mathematical invariants, and live empirical validation of the **World Historian (`WorldHistorian`, PFC §16)** implemented in [`core/world_historian.py`](../../../core/world_historian.py) (`1,205` lines), together with its editorial exporter ([`core/historian_exporter.py`](../../../core/historian_exporter.py)), its two-phase *lock-free* HTTP pipeline ([`core/api_routes.py`](../../../core/api_routes.py)), and its Interactive Forensic Studio ([`web/historian_studio.js`](../../../web/historian_studio.js)).

Empirical results from the Aethelgard longitudinal benchmark (`90 days` → `300 years`, with live dual inference on `command-a` via FreeLLMAPI) demonstrate four core guarantees:

1. **`100%` verified acceptance rate (`14/14` live chronicles):** all `14` chronicles authored by `command-a` across `4` temporal horizons (`CS-01`, `CS-03`, `CS-04`, `CS-05`) passed the *Fact-Checking Gate* with **`grounding_score = 1.0000`**, **`166` traceable `[evt_...]` citations** (`mean = 11.86` citations/chronicle), and **`0` unblocked hallucinations**.
2. **Massive lexical richness gain without sacrificing traceability:** mean *Type-Token Ratio* (TTR) rises from `0.2224` (deterministic template) to `0.5815` (`+161.5%`). Across the `6` editorial styles of `CS-01`, TTR increases by `+88.0%` (`0.3068 → 0.5768`); when scaling to `300` years (`CS-05`), where deterministic annals decay to TTR `0.0374` (`97.6 KB`), verified synthesis sustains TTR **`0.6223`** (**`16.64×`** richer and **`98.5%`** more compact).
3. **Deterministic adversarial blocking and cold-archive continuity:** controlled injection of a non-existent identifier (`evt_999999_9999`) and an anachronistic year (`2999`) is intercepted `100%` of the time, discarding the draft and returning the deterministic chronicle with `engine_mode = "llm_fallback_deterministic"`. At `300` years (`CS-05`), `reconstruct_event_dossier("evt_035040_0001")` reconstructs complete dossiers across **`1,900` cold-archived events** alongside `1,200` active ones (`3,100` total, `1,649` causal edges, **`0` broken edges**).
4. **Lock-free concurrency and security hardening:** LLM drafting (`3.31–12.89 s` per chronicle) executes entirely outside `ws.state_lock` (`polish_chronicle_unlocked`, Block 18 H4), while the Web Studio and HTML5 exporter (`3,753` bytes for `evt_001440_0003`) harden every output against DOM-XSS (`CWE-79`).

---

## 1. The Epistemic Problem of Synthetic Historiography

Modern academic historiography —from Leopold von Ranke's source-critical method (1824) to the source criticism and causality analyses of Marc Bloch (1949) and Edward H. Carr (1961)— rests on a non-negotiable distinction: **a historical claim is legitimate only if it points to a verifiable source, distinguishes objective fact from interested testimony, and separates mere spatial coincidence from effective causality**.

When attempting to build an "automated chronicler" inside an LLM-based multi-agent environment (such as the generative worlds pioneered by Park et al., 2023), five pathologies well documented in the hallucination and attribution literature emerge (Ji et al., 2023; Gao et al., 2023):

| Pathology in naive LLM narrators | Typical symptom in simulation | Architectural guarantee in `NPC Cognitive Lab v2` |
|---|---|---|
| **1. State contamination (*lore drift*)** | The narrator alters NPC memories or invents non-existent entities while drafting a summary | `WorldHistorian` is strictly a **read-only observer** (`read_only_observer = True`); it never writes to `WorldHistoryEngine`, `GenerationalContinuityEngine`, or `npcs` |
| **2. Citation and date hallucination** | The LLM fabricates battles, future years (`2999`), or plausible but false causal links | **Mathematical Fact-Checking Gate** (`audit_chronicle_grounding`): enforces regex `[evt_...] ∈ History`, years ∈ recorded years, and `≥ 1` citation; on failure, discards draft and returns deterministic baseline |
| **3. Conflation of presence and causality** | An NPC who merely witnessed an event appears as its culprit or instigator | Formal §16.3 separation (`_classify_participant_roles`): partitions `actors`, `affected`, `witnesses`, and emits `causal_caution_note` |
| **4. Merging truth and propaganda** | A malicious factional rumor overwrites what actually happened in the simulator | Structural §10.4 quarantine: `truth_vs_perceptions` separates `objective_fact` from `divergent_versions` (`rumor`, `propaganda`, `legend`) |
| **5. Server freeze under inference** | Calling an LLM (`5–13 s`) while holding the global lock stalls world ticks | **2-phase *lock-free* pipeline (Block 18 H4):** Phase 1 compiles snapshot under `state_lock` (`<5 ms`); Phase 2 runs LLM + Gate in `polish_chronicle_unlocked()` holding no locks |

---

## 2. Read-Only Architecture: `WorldHistorian` (§16.1–§16.5)

The module [`core/world_historian.py`](../../../core/world_historian.py) (`1,205` lines) encapsulates the `WorldHistorian` class, instantiated inside `WorldServer` as a pure inspection service. None of its methods mutates the calendar, events, kinship links, or economy.

![Fig. 1: Read-Only Architecture of the World Historian and H4 Fact-Checking Gate](images/v2_05_fig01_arquitectura_historiador_y_gate.svg)
*Figure 1: Complete architecture of `WorldHistorian` (§16), separation between Phase 1 under `state_lock` (`<5 ms`) and Phase 2 `polish_chronicle_unlocked()` holding no locks during I/O to `command-a`, plus mathematical anti-hallucination verification and consumption in the Web Studio, CLI, and multi-format export.*

### 2.1 Matrix of 6 Observation Levels × 6 Editorial Styles

To answer both micro-biographical queries ("how did Aarón change professions?") and tricentennial macro-syntheses ("how did Oakhaven Valley evolve between 1200 and 1500?"), the Historian orthogonally separates **which slice of the historical graph is queried** (`6` levels) from **which rhetorical register and document structure is adopted** (`6` styles defined in `HISTORIAN_STYLES`, [`core/world_historian.py`](../../../core/world_historian.py#L36-L43)):

```mermaid
flowchart TD
    subgraph Sources["Immutable Records (Read-Only)"]
        WH["WorldHistoryEngine<br/>(RAM events + archived_events)"]
        CE["GenerationalContinuityEngine<br/>(documents, monuments, practices)"]
        KS["KinshipEngine & Demography<br/>(lineages, trees, deceased)"]
        SC["ScienceAndInventionEngine & MultiSociety<br/>(materials, v1-v3 techs, diffusion)"]
    end

    subgraph Levels["6 Observation Levels (§16.2)"]
        L1["1. biography<br/>(living or deceased NPC)"]
        L2["2. family_history<br/>(dynasty & generations)"]
        L3["3. local_history<br/>(region / biome / location)"]
        L4["4. institutional_history<br/>(guilds, schools, laws)"]
        L5["5. technological_history<br/>(discoveries & diffusion)"]
        L6["6. global_chronicle<br/>(worldwide overview)"]
    end

    subgraph Styles["6 Editorial Styles (HISTORIAN_STYLES)"]
        S1["cronica<br/>(Union-Find causal chapters)"]
        S2["biografia<br/>(life arc & §16.3 roles)"]
        S3["informe<br/>(forensic technical dossier)"]
        S4["genealogia<br/>(family tree & transmission)"]
        S5["historia_regional<br/>(territory & monuments)"]
        S6["resumen_politico<br/>(crises, laws & factions)"]
    end

    subgraph Delivery["Safe Consumption & Export"]
        EXP["historian_exporter.py<br/>.html (_esc) · .md · .json"]
        WEB["Web Studio<br/>historian_studio.js"]
        CLI["Interactive CLI<br/>/chronicle · /event · /demo"]
    end

    Sources --> Levels
    Levels --> Styles
    Styles --> Delivery
```

| Level (`method`) | Target entity | Cross-referenced sources | Key verification detail |
|---|---|---|---|
| **Biography** (`generate_biography`) | Living or deceased NPC ✝ | `WorldHistory` + `Kinship` + `npcs` | Computes `participation_breakdown` (`protagonist_count`, `affected_count`, `witness_only_count`) to prevent false causal attribution |
| **Family history** (`generate_family_history`) | Lineage / Dynasty | `KinshipEngine` + `GenerationalContinuityEngine` | Computes generational depth `_gen_depth`, living/deceased members, and oral memory disputes (`family_narratives`) |
| **Local history** (`generate_local_history`) | Region, biome, or location | `WorldHistoryEngine` + `monuments` + `regional_reputations` | Reconstructs climate crises, public works, and accumulated territorial reputation |
| **Institutional history** (`generate_institutional_history`) | Guild, school, assembly | `GenerationalContinuityEngine.institutions` + `documents` | Tracks founding, documentary output, reforms, and dissolutions |
| **Technological history** (`generate_technological_history`) | Specific or global technology | `ScienceAndInventionEngine` + `WorldHistoryEngine` | Traces observation → hypothesis → validation → `v1→v3` iterations, loss, and rediscovery |
| **Global chronicle** (`generate_global_chronicle`) | Entire world (*tick* range) | `events ∪ archived_events` | Supports up to `500` source events per deterministic chronicle with automatic causal chapters |

### 2.2 Automatic Causal Chapters via *Union-Find* (`_build_causal_chapters`)

A chronicle that merely concatenates timestamp-sorted events (*annales*) becomes unreadable once hundreds of concurrent developments accumulate. In [`core/world_historian.py`](../../../core/world_historian.py#L474-L544), `_build_causal_chapters()` applies a Disjoint-Set (*Union-Find* with path compression; Tarjan, 1975) structure over the `causes` and `consequences` edges of the selected events:

1. Each event starts in its own singleton set (`parent_map[e.event_id] = e.event_id`).
2. For each internal causal edge $(u \to v)$, `_union(u, v)` merges both nodes into the same connected causal component.
3. Every connected component with $|C| \ge 2$ is sorted chronologically by `(tick, event_id)` and turned into a **verifiable narrative chapter** with an automated title (`"Causal chain (origin_type → destination_type)"`), temporal span (`"Years y0–y1"`), and causal connectives strictly derived from graph topology:
   - Chain root: *"The cycle opens in the year..."*
   - Multi-cause node ($|\text{causes}| > 1$): *"Through the confluence of $k$ prior factors, in the year..."*
   - Direct effect ($|\text{causes}| = 1$): *"As a documented consequence, in the year..."*
4. Every event with recorded certainty below `0.80` automatically receives its graded epistemic label via `_classify_certainty()` ([`core/world_historian.py#L59-L64`](../../../core/world_historian.py#L59-L64)): **`hecho_confirmado`** (confirmed fact, $\ge 0.80$), **`testimonio`** (testimony, $0.50\text{–}0.79$), and **`rumor_o_indicio`** (rumor or indication, $< 0.50$).

In the `125`-year longitudinal experiment (`CS-04_125_years`), this algorithm automatically extracted **`48` connected causal chapters** across `500` source events with **`501` valid `[evt_...]` citations** and **`grounding_score = 1.0000`**.

### 2.3 Formal Role Separation (§16.3): Causality vs. Mere Presence

One of the most frequent errors in automated historical writing is the *cum hoc ergo propter hoc* fallacy: if an agent merely stood inside a room during a death or unrest, an LLM tends to claim that the agent "participated in" or "triggered" the incident. `WorldHistorian._classify_participant_roles()` ([`core/world_historian.py`](../../../core/world_historian.py#L67-L93)) partitions the participants of each `HistoricalEvent` into four disjoint sets based on `participant_roles` and `evidence["witnesses"]`:

- **`actors`**: active roles (`actor`, `proposer`, `buyer`, `seller`, `patron_builder`, `guardian`, `spouse`, `learner`, `inventor`, `creditor`, `founder`).
- **`affected`**: receiving subjects (`affected`, `victim`, `patient`, `ward`, `debtor`).
- **`witnesses`**: eyewitness observers (`witness` or listed in `evidence["witnesses"]`).
- **`other`**: generic participants (`participant`, assembly voters).

Whenever `witnesses` is non-empty, the dossier explicitly emits the clause `causal_caution_note`: *"Direct causality is not attributed to eyewitnesses"*, and that exact same rule is injected as constraint #3 in the prompt of `_try_llm_verified_polish()` ([`core/world_historian.py`](../../../core/world_historian.py#L173)).

---

## 3. The Mathematical Fact-Checking Gate and the Lock-Free H4 Pipeline

### 3.1 Mathematical Formulation of `audit_chronicle_grounding()`

The core of the Historian's scientific credibility lives in [`audit_chronicle_grounding()`](../../../core/world_historian.py#L95-L149). Rather than relying on another "judge" LLM (vulnerable to correlated biases or self-confirmation), it uses two deterministic regular-expression extractors audited against the complete union of active and archived events ($\mathcal{E} = E_{\text{RAM}} \cup E_{\text{archived}}$):

- **Event citation extractor:**
  ```python
  _EVENT_ID_RE = re.compile(r"\bevt_\d+_\d+\b")
  ```
- **Explicit calendar-year mention extractor:**
  ```python
  _YEAR_RE = re.compile(
      r"\b(?:año|años)\s+(-?\d{1,5})\b|\b(?:en|hacia|desde|hasta|durante)\s+(?:el\s+)?(\d{3,4})\b",
      re.IGNORECASE,
  )
  ```

Let $C$ be the set of `[evt_...]` identifiers extracted from the narrative text, $V_{\text{id}} = \{e.\text{event\_id} \mid e \in \mathcal{E}\}$ the universe of existing identifiers, $Y$ the set of extracted years, and $V_{\text{year}} = \{e.\text{calendar\_year} \mid e \in \mathcal{E}\} \cup \{y_{\text{current}}\}$ the set of valid years. We define:

$$
I_{\text{bad}} = C \setminus V_{\text{id}}, \qquad
Y_{\text{bad}} = Y \setminus V_{\text{year}}, \qquad
C_{\text{ok}} = |C \cap V_{\text{id}}|
$$

The grounding score is computed as:

$$
\text{grounding\_score} =
\begin{cases}
1.0 & \text{if } |C| = 0 \text{ and } |Y_{\text{bad}}| = 0, \\
\dfrac{C_{\text{ok}}}{\max\!\left(1,\; |C| + |Y_{\text{bad}}|\right)} & \text{otherwise.}
\end{cases}
$$

A text passes the audit (`passed = True`) if and only if $I_{\text{bad}} = \emptyset$ and $Y_{\text{bad}} = \emptyset$. Moreover, when the text comes from an LLM (`_try_llm_verified_polish`, [`core/world_historian.py`](../../../core/world_historian.py#L190-L198)), the Gate enforces a strengthened anti-evasion condition:

$$
\text{accept\_llm}(d) \iff \text{passed}(d) \;\land\; |C(d)| \ge 1
$$

This blocks both **active hallucinations** (inventing an event ID or year) and **silent evasion** (producing generic prose that omits verifiable citations altogether). If the predicate fails, the draft is completely discarded, `hallucinations_blocked` is incremented, the exact reasons are logged in `blocked_reasons`, and the previously verified deterministic chronicle is delivered (`engine_mode = "llm_fallback_deterministic"`).

```mermaid
flowchart TD
    A["Baseline deterministic chronicle<br/>(grounding = 1.00)"] --> B{"use_llm=true and<br/>LLM enabled?"}
    B -- "No" --> Z1["Output: engine_mode = 'deterministic'<br/>passed = true · score = 1.00"]
    B -- "Yes (Phase 2 without state_lock)" --> C["Closed fact pack events[-25:]<br/>temp=0.2 · max_tokens=550"]
    C --> D["LLM inference (command-a)<br/>draft d"]
    D --> E{"len(d) >= 25<br/>without network error?"}
    E -- "No" --> Z1
    E -- "Yes" --> F["audit_chronicle_grounding(d)<br/>Regex _EVENT_ID_RE + _YEAR_RE"]
    F --> G{"I_bad == ∅ AND<br/>Y_bad == ∅ AND<br/>|C(d)| >= 1 ?"}
    G -- "YES (14/14 live)" --> Z2["ACCEPTED<br/>engine_mode = 'llm_verified'<br/>grounding_score = 1.00"]
    G -- "NO (hallucination / omission)" --> H["FULL DRAFT DISCARD<br/>hallucinations_blocked += k<br/>blocked_reasons = notes"]
    H --> Z3["VERIFIED FALLBACK<br/>engine_mode = 'llm_fallback_deterministic'<br/>Return baseline text (score = 1.00)"]
```

### 3.2 Two-Phase Lock-Free Concurrency (Block 18 H4)

During the Block 18 concurrency forensic audit, a critical bottleneck was detected in the HTTP route `GET /api/v2/chronicle`: whenever a request included `?use_llm=true`, the inference provider call could take `3.3` to `12.9` seconds. Executing that call inside `GET_LOCKED_ROUTES` held `ws.state_lock` for the entire network wait, freezing simulation ticks and all other HTTP dashboard requests.

The solution implemented in [`core/api_routes.py`](../../../core/api_routes.py#L565-L626) (registered in `GET_UNLOCKED_ROUTES`) splits request handling into **two clean phases**:

```mermaid
sequenceDiagram
    autonumber
    participant UI as "Web Studio / HTTP Client"
    participant API as "GET /api/v2/chronicle (UNLOCKED)"
    participant Lock as "ws.state_lock"
    participant Hist as "WorldHistorian"
    participant LLM as "FreeLLMAPI (command-a)"

    UI->>API: GET /api/v2/chronicle?level=global&style=cronica&use_llm=true
    rect rgb(14, 30, 52)
        Note over API,Hist: PHASE 1 — Fine-grained lock (< 5 ms)
        API->>Lock: acquire()
        API->>Hist: generate_global_chronicle(..., use_llm=False)
        Hist-->>API: chron_base (deterministic, grounding=1.00)
        API->>Hist: Extract immutable events_snap from world_history
        API->>Lock: release()
    end
    Note right of Lock: Simulator and WebSockets continue<br/>advancing without blocking
    rect rgb(28, 20, 48)
        Note over API,LLM: PHASE 2 — No state_lock (3.3–12.9 s I/O)
        API->>Hist: polish_chronicle_unlocked(chron_base, events_snap)
        Hist->>LLM: POST /v1/chat/completions (events[-25:], temp=0.2)
        LLM-->>Hist: narrative draft with [evt_...] citations
        Hist->>Hist: audit_chronicle_grounding(draft, events_snap)
        Hist-->>API: chron_final (llm_verified or deterministic fallback)
    end
    API-->>UI: 200 OK JSON (+ optional HTML/MD/JSON export)
```

### 3.3 Controlled Adversarial Test of the Fact-Checking Gate

The experimental harness (`experiments/v2_aethelgard_longitudinal.py`) explicitly subjects the Gate to two contrasting drafts under `cross_cutting_v2_modules.historian_fact_checking_gate` in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json):

| Adversarial test case | Input evaluated by `audit_chronicle_grounding` | `invalid_citations` | `unsupported_years` | Gate outcome |
|---|---|---:|---:|---|
| **Case 1 · Clean draft** | Prose with valid `[evt_...]` citations and years present in `WorldHistory` | `[]` | `[]` | ✅ `clean_passed = true` · `clean_score = 1.0` |
| **Case 2 · Injected hallucination** | *"In 2999 a comet destroyed the forge [...] and [evt_999999_9999]"* *(Spanish input: `"En 2999..."`)* | `["evt_999999_9999"]` | `[2999]` | 🛡️ `hallucination_blocked = true` → discard + deterministic fallback (`1.00`) |

---

## 4. Live Empirical Evaluation (FreeLLMAPI · `command-a`): 6 Styles and 3 Centuries

To prove that the Fact-Checking Gate is neither so restrictive that it systematically rejects real LLMs —nor so permissive that it lets fabricated citations slip through—, **`14` live historiographic probes** were executed against the primary model `command-a` (`http://127.0.0.1:31415/v1`, `temperature = 0.2`, `max_tokens = 550`) spanning four temporal horizons of Aethelgard: `CS-01` (`90 days`, year `1200`), `CS-03` (`25 years`, year `1225`), `CS-04` (`125 years`, year `1325`), and `CS-05` (`300 years`, year `1500`).

![Fig. 2: Live Empirical Evaluation (command-a) Across 6 Styles and 3 Centuries](images/v2_05_fig02_evaluacion_vivo_6_estilos_y_3_siglos.svg)
*Figure 2: Live empirical results from `command-a` across all 14 chronicles in the official report. Panel A: lexical richness leap (TTR) from deterministic templates to verified prose across all 6 editorial styles in `CS-01` (`+88.0%` mean). Panel B: longitudinal stability of verified TTR (`~0.58`) versus the decay of deterministic annals when scaling from `90 days` to `300 years` (`16.64×` in `CS-05`, `98.5%` editorial compression), alongside the breakdown of the 8 longitudinal probes.*

### 4.1 Complete Empirical Table of the 14 Live-Verified Chronicles

All values below come directly from [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) with zero interpolation or synthetic data:

| # | Horizon | Probe (`label`) | Level | Style | Subject | Base TTR | LLM TTR | TTR Gain | Length (chars) | `[evt]` Cites | Latency (ms) | Mode & Gate |
|---:|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `CS-01` (90d) | `CS01_cronica` | `global` | `cronica` | `global` | `0.2674` | `0.5741` | **`+114.7%`** | `5,765 → 1,525` | `17` | `7,476.20` | ✅ `llm_verified` (`1.00`) |
| 2 | `CS-01` (90d) | `CS01_biografia` | `biography` | `biografia` | `Bruno` | `0.3825` | `0.6050` | **`+58.2%`** | `3,757 → 1,448` | `9` | `7,425.80` | ✅ `llm_verified` (`1.00`) |
| 3 | `CS-01` (90d) | `CS01_informe` | `global` | `informe` | `global` | `0.2849` | `0.5656` | **`+98.5%`** | `6,174 → 1,704` | `13` | `10,545.65` | ✅ `llm_verified` (`1.00`) |
| 4 | `CS-01` (90d) | `CS01_genealogia` | `family` | `genealogia` | `Familia Miller` | `0.3592` | `0.5579` | **`+55.3%`** | `3,762 → 1,671` | `9` | `7,133.49` | ✅ `llm_verified` (`1.00`) |
| 5 | `CS-01` (90d) | `CS01_historia_regional` | `local` | `historia_regional` | `valle` | `0.2694` | `0.5720` | **`+112.3%`** | `4,346 → 1,666` | `15` | `12,890.26` | ✅ `llm_verified` (`1.00`) |
| 6 | `CS-01` (90d) | `CS01_resumen_politico` | `global` | `resumen_politico` | `global` | `0.2773` | `0.5865` | **`+111.5%`** | `5,990 → 1,501` | `18` | `7,396.38` | ✅ `llm_verified` (`1.00`) |
| 7 | `CS-03` (25y) | `CS03_bio_deceased` | `biography` | `biografia` | `Bruno ✝` | `0.2809` | `0.5615` | **`+99.9%`** | `4,041 → 1,274` | `6` | `5,180.37` | ✅ `llm_verified` (`1.00`) |
| 8 | `CS-03` (25y) | `CS03_bio_descendant` | `biography` | `biografia` | `Aarón` (G2) | `0.5891` | `0.6569` | **`+11.5%`** | `1,101 → 702` | `4` | `3,307.28` | ✅ `llm_verified` (`1.00`) |
| 9 | `CS-03` (25y) | `CS03_chronicle_25y` | `global` | `cronica` | `global` | `0.1564` | `0.6114` | **`+290.9%`** | `32,645 → 1,606` | `18` | `7,275.43` | ✅ `llm_verified` (`1.00`) |
| 10 | `CS-04` (125y) | `CS04_dynasty` | `family` | `genealogia` | `Familia Thorne` | `0.0915` | `0.4688` | **`+412.3%`** | `32,874 → 1,361` | `14` | `7,430.96` | ✅ `llm_verified` (`1.00`) |
| 11 | `CS-04` (125y) | `CS04_chronicle_125y` | `global` | `cronica` | `global` | `0.0406` | `0.5254` | **`12.94×`** | `91,746 → 1,332` | `11` | `7,548.18` | ✅ `llm_verified` (`1.00`) |
| 12 | `CS-05` (300y) | `CS05_chronicle_300y` | `global` | `cronica` | `global` | `0.0374` | `0.6223` | **`16.64×`** | `97,645 → 1,430` | `11` | `7,948.06` | ✅ `llm_verified` (`1.00`) |
| 13 | `CS-05` (300y) | `CS05_political_300y` | `global` | `resumen_politico` | `global` | `0.0384` | `0.5928` | **`15.44×`** | `97,872 → 1,355` | `12` | `7,528.43` | ✅ `llm_verified` (`1.00`) |
| 14 | `CS-05` (300y) | `CS05_forensic_300y` | `global` | `informe` | `global` | `0.0390` | `0.6408` | **`16.43×`** | `98,074 → 1,314` | `9` | `7,885.26` | ✅ `llm_verified` (`1.00`) |
| **Σ / μ** | **4 horizons** | **`14/14` probes** | **4 levels** | **6 styles** | **Aethelgard** | **`0.2224`** | **`0.5815`** | **`+161.5%`** | **Up to `98.7%` compression** | **`166` (`μ=11.86`)** | **`μ=7,640.84`** | **`14/14` PASS (`100%`)** |

The most significant quantitative finding is the **editorial scale-divergence phenomenon**: while the lexical richness of deterministic templates collapses logarithmically as centuries of annals accumulate (`0.2674 → 0.1564 → 0.0406 → 0.0374`) due to repeating structural boilerplate across `98 KB` of text, Gate-verified synthesis maintains stable lexical richness in the **`0.469–0.657`** band (`0.525–0.657` across global chronicles and biographies; `0.469` for the Thorne genealogy), achieving up to **`16.64×`** higher lexical diversity at `300` years with **`0` broken citations** and a median latency of `7.45 s` (executed outside the lock).

### 4.2 Verified Verbatim Excerpts Across Three Centuries (`1200–1500 CE`)

The four excerpts below are translated directly from the unedited live Spanish outputs generated by `command-a` and approved with `grounding_score = 1.00` during the official benchmark run (preserving every exact `[evt_...]` citation, entity name, and number verbatim):

> **1. Global Chronicle (`CS-01` · Year `1200`, `17` verified citations, TTR `0.5741`):**  
> *"In the year 1200 CE, the Valley of Oakhaven in Aethelgard faced a series of economic crises triggered by weather-related supply-route disruptions. Shortages of oak timber `[evt_001440_0001]` and wheat `[evt_001440_0002]` led to the passage of the 'Communal Flour and Grain Subsidy' proposed by Bruno `[evt_001440_0003]`, who was later honored with the erection of the 'Oakhaven Granary Stone' `[evt_004320_0006]`. However, unconfirmed rumors suggested that Bruno had hoarded sacks of flour to drive up the price of bread `[evt_001442_0004]`, contrasting with the family memory of the Familia Miller lineage, which credited the bakers with sustaining Oakhaven `[evt_004321_0007]`."*

> **2. G2 Descendant Biography — Compliance with §16.3 Causal Neutrality (`CS-03` · Year `1225`, `Aarón`, `4` citations):**  
> *"Aarón, born in the year 1201 `[evt_035040_0003]`, was a descendant of Clotilde and Kaelen, members of the Gremio Costurero. During his youth, he worked in smithing, specifically as a Tool-Forging Blacksmith. In the year 1219, however, Aarón changed his vocation to Customs Appraiser and Manager `[evt_665760_0112]`, a shift influenced by generational labor demand. Over his lifetime, he witnessed the deaths of Serafín in 1211 `[evt_385440_0050]` and Casiano in 1217 `[evt_595680_0095]`, both from old age and without primary heirs. These events had no direct impact on Aarón's trajectory, as he continued his career in customs administration through his last recorded entry."*

Notice how the §16.3 role rule translates faithfully into prose: `command-a` reports the deaths witnessed by Aarón **without imputing any causal responsibility to him**.

> **3. Scientific Chronicle at `125` Years (`CS-04` · Year `1325`, `11` citations, TTR `0.5254`):**  
> *"In the year 1323, Xavi 52 discovered and validated a new material, the 'Water–Iron–Copper Composite Laminate (Gen 3) #31' ('Laminado Compuesto de Agua-Hierro-Cobre (Gen 3) #31'), featuring a thermal resistance of 800.5 °C and a breakage rate of 0.02 `[evt_4309920_1129]`. That same year, Xavi 52 also functionally validated the technology 'Iron–Copper–Graphite Ultra-Refractory Ceramic Electric Induction Furnace (Gen 4) v3' ('Horno de Inducción Eléctrica de Cerámica Ultrarrefractaria de Hierro-Cobre-Grafito (Gen 4) v3'), achieving an efficiency of 0.72 and a thermal ceiling of 1,650 °C `[evt_4309920_1130]`. Blas 26 replicated and adopted this technology through mentorship `[evt_4309920_1131]`."*

> **4. Three-Century Chronicle (`CS-05` · Year `1500`, Generation 12 → 13, `11` citations, TTR `0.6223`):**  
> *"In the year 1500, the Valley of Oakhaven witnessed a series of milestone events marking the transition from generation 12 to generation 13. Among the most notable occurrences were the deaths from old age of Joel 279 and Lope 281, whose legacies were inherited by Amara 323 and Zeno 354, respectively, with zero loss of knowledge `[evt_10512000_3076, evt_10512000_3077]`. Marital alliances strengthened ties across lineages: Brais 331 (Familia Thorne) and Amara 353 (Carboneros de Marisma) `[evt_10512000_3078]`, as well as Marc 372 (Tramperos de la Taiga) and Zoe 352 (Ermitaños de Santa Bruma) `[evt_10512000_3079]`, united their families..."*

---

## 5. Forensic Dossier, Cold Archive, and Interactive Studio

![Conceptual diorama: Three-Wing Forensic Observatory of the World Historian](../images/v2_05_estudio_forense_y_gate.jpg)
*Conceptual illustration V2-05: Architectural rendering of the three wings of the Historian Studio. Left: vault of immutable archives holding dated records linked by causal filaments; center: dual-lens optical forensic bench separating the verifiable causal chain from subjective accounts and rumors (isolated inside a quarantine sphere); right: editorial gallery showcasing the six stylistic volumes, interactive family tree, and exportable dossiers.*

### 5.1 Anatomy of the Real Forensic Dossier (`evt_001440_0003`, PFC §18.2)

The "Event Test" specified in PFC §18.2 requires selecting any historical occurrence and reconstructing at a single glance: (a) its direct and indirect causes, (b) the objective fact with its exact preconditions, (c) the §16.3 role partition, (d) its immediate and deferred consequences, and (e) the contrast against distorted perceptions or social propaganda without corrupting simulator ground truth.

In scenario `CS-01`, `reconstruct_event_dossier("evt_001440_0003")` ([`core/world_historian.py`](../../../core/world_historian.py#L549-L592)) produced the complete forensic dossier depicted in Figure 3:

![Fig. 3: Adversarial Gate Test and Forensic Dossier evt_001440_0003](images/v2_05_fig03_gate_antialucinacion_y_expediente_forense.svg)
*Figure 3: Panel A: empirical outcome of the controlled Fact-Checking Gate test (clean draft vs. injected hallucination with `evt_999999_9999` and year `2999`) and verification of transparent lookups over the `1,900`-event cold archive in `CS-05`. Panel B: complete dissection of real dossier `evt_001440_0003` (`CS-01`), showing its two antecedent crises, six voters, propaganda quarantine, and downstream consequence `evt_001442_0004`.*

- **Causal antecedents (`depth = 1`):** `evt_001440_0001` (climate cut of `madera_roble` in `bosque`) and `evt_001440_0002` (simultaneous cut across `bosque` and `granja` affecting `trigo`, `harina`, and `madera_roble`).
- **Objective fact (`certainty = 0.98`, `hecho_confirmado`, `duration_ticks = 4`):** *Legislative vote 'Communal Flour and Grain Subsidy' ('Subsidio Comunal de Harina y Grano', proposed by Bruno): APPROVED (6 Yes / 0 No / 1 Abst.). Active for 7 days (`-20.0 MP`, `+8 units`), with starting treasury `100.0 MP` and sources `["assembly_record", "institutional_archive"]`.*
- **Role breakdown (§16.3):** `actors = ["Bruno"]`, `other = ["Valia", "Tressa", "Nessa", "Marta", "Julian", "Hal"]`, `affected = []`, `witnesses = []`.
- **Quarantined propaganda (`has_social_distortion = True`):** observer `Facción Mercantil Especuladora`, type `propaganda` (`T-1442`): *"Rumor has it that Bruno hoarded sacks of flour during the storm at granja to drive up the price of bread."*
- **Linked consequence (`depth = 1`):** `evt_001442_0004` (`rumor_indication`), logged as a fact of social circulation without overwriting the legislative vote.
- **Self-contained export:** `export_event_dossier_html()` generates a printable **`3,753`-byte** HTML5 dossier complete with certainty seal and visual *Objective Fact vs. Propaganda* comparison grid.

### 5.2 Forensic Continuity Across the Cold Archive After 3 Centuries (`CS-05`)

Once a simulation exceeds its active RAM event budget (`1,200` events in `WorldHistory`), the engine archives older occurrences into `archived_events` while retaining summaries and causal indices. A classic failure mode in historical engines is losing citation resolvability once older events roll out of hot memory.

In `CS-05` (Year `1500`, `300` simulated years), the system manages **`1,200` active + `1,900` archived events (`3,100` total)** and **`1,649` causal edges with `0` broken links**. A direct lookup `reconstruct_event_dossier("evt_035040_0001")` —an event from three centuries earlier— returns `success = True`, `archived = True`, and `archived_historian_access_ok = True`, demonstrating seamless traceability across the hot-memory / cold-archive boundary.

### 5.3 Interactive Forensic Studio, Anti-XSS Export, and 8-Metric PFC §18.1 Dashboard

The Historian is exposed simultaneously across three coherent interfaces:

1. **Interactive Web Studio ([`web/historian_studio.js`](../../../web/historian_studio.js), `557` lines):**
   - Synchronized selectors for all `6` levels, `6` styles, dynamic subject catalog (`get_subject_catalog`), and verified LLM drafting toggle (`use_llm`).
   - **Clickable SVG causal graph (`_hsRenderCausalGraphSvg`)** color-coded by domain (crises in red `#ef4444`, laws/transitions in amber `#f59e0b`, science in emerald `#10b981`, kinship in violet `#a855f7`) with a `👁` badge whenever divergent perceptions exist.
   - **Interactive SVG family tree (`_hsRenderFamilyTreeSvg`)** arranged by generation (`G1..Gn`), opening the verified biography of any living or deceased ancestor ✝ in one click.
   - **Anti-DOM-XSS hardening (`CWE-79`):** all clickable `[evt_...]` citations, SVG nodes, and biography buttons use `_hsEsc()` and safe DOM attributes (`data-eid` / `data-npc` read via `this.getAttribute(...)`) rather than interpolating strings into inline JavaScript `onclick` literals.
   - **One-click reproducible demos (`POST /api/v2/historian/demo`):** `crisis_chain` (storm → scarcity → emergency law → speculative propaganda) and `five_generations` (`125` compressed years + chronicle + featured dossier), plus the visual Twin Worlds comparator (`hsCompareTwinWorlds`).
2. **Multi-Format Editorial Exporter ([`core/historian_exporter.py`](../../../core/historian_exporter.py), `363` lines):**
   - Exports both full chronicles and individual forensic dossiers in **`.html`** (self-contained printable HTML5 with universal `html.escape()` across every field), **`.md`** (auditable Markdown tables), and **`.json`** (complete reproducible payload).
3. **CLI Interface ([`core/cli_commands.py`](../../../core/cli_commands.py#L1074-L1235)):**
   - Commands `/chronicle [level] [subject] [--style ...] [--llm] [--export path.html|md|json]`, `/event [event_id] [--export ...]`, `/demo <crisis_chain|five_generations> [seed]`, and `/pfc_metrics`.

#### Evolution of the Formal PFC §18.1 Dashboard (`compute_pfc_history_metrics()`) in Aethelgard

The Historian itself computes live all `8` formal historical-quality criteria specified in PFC §18.1 ([`core/world_historian.py`](../../../core/world_historian.py#L1048-L1205)). The table below reports the exact empirical values measured across all five simulated horizons:

| Horizon | Year | Events (RAM + Arch.) | Causal Edges (Broken) | Biographical Contradictions | Legacies Processed | Global Chronicle Cites | Historian Grounding | Compression Speed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`CS-01` (90 days)** | `1200` | `20` (`20 + 0`) | `6` (`0` broken) | **`0`** (`score 1.0`) | `0` | `20` | **`100%` (`1.00`)** | `38.54 ms/year` |
| **`CS-02` (1 year)** | `1201` | `11` (`11 + 0`) | `0` (`0` broken) | **`0`** (`score 1.0`) | `0` | `11` | **`100%` (`1.00`)** | `18.31 ms/year` |
| **`CS-03` (25 years)** | `1225` | `173` (`173 + 0`) | `60` (`0` broken) | **`0`** (`score 1.0`) | `47` | `173` | **`100%` (`1.00`)** | `32.63 ms/year` |
| **`CS-04` (125 years)** | `1325` | `1,153` (`1,153 + 0`) | `582` (`0` broken) | **`0`** (`score 1.0`) | `313` | `501` (`48` ch.) | **`100%` (`1.00`)** | `9.94 ms/year` |
| **`CS-05` (300 years)** | `1500` | **`3,100`** (`1,200 + 1,900`) | **`1,649`** (`0` broken) | **`0`** (`score 1.0`) | `795` | `501` | **`100%` (`1.00`)** | `52.05 ms/year` |

---

## 6. Honest Limitations and Open Frontier

Scientific rigor demands documenting not only what the system proves, but also the exact boundary of its current guarantees —as observed directly in the live empirical runs of this experiment:

1. **Structural grounding vs. fine-grained semantic entailment (*claim-level NLI*):** `audit_chronicle_grounding()` mathematically guarantees `0` apocryphal identifiers, `0` anachronistic years, and mandatory traceable citations. Nevertheless, in probe `CS01_biografia` (`Bruno`), `command-a` paraphrased the real `6 Yes / 0 No / 1 Abst.` tally of `[evt_001440_0003]` as *"unanimously approved"* (strictly true regarding cast votes without opposition, yet imprecise regarding the abstention). Eliminating this residual class of rhetorical nuance requires a second atomic claim-entailment stage (such as *FActScore* by Min et al., 2023, or lightweight local NLI verifiers).
2. **Fact-packaging prompt window (`events[-25:]`):** to keep latency bounded and avoid saturating local model context windows, `_try_llm_verified_polish()` ([`core/world_historian.py`](../../../core/world_historian.py#L165)) feeds the `25` most recent events of the query (`max_tokens = 550`). Across `125–300`-year horizons (`1,153–3,100` events), the deterministic edition covers up to `500` source events organized into causal chapters, whereas the LLM edition synthesizes the recent tail of that window. A hierarchical *map-reduce* pipeline over causal chapters (`_build_causal_chapters`) would allow uniform multi-century coverage in V3.
3. **External inference latency dependency (`3.3–12.9 s`):** although Phase 2 *lock-free* execution (Block 18 H4) guarantees that the simulation never stalls during drafting, the end user still experiences generation time whenever `use_llm=true` is enabled. Instant deterministic mode (`<5 ms`) always remains available as an auditable baseline and automatic failover under provider outages or rate limits.

---

## 7. Traceability to Source Code, Endpoints, CLI, and Test Suites

Every claim, equation, and metric in this article links directly to its implementation and automated validation in the repository:

| Component | Repository file | Lines / Verified scope |
|---|---|---|
| **Historian Engine (§16)** | [`core/world_historian.py`](../../../core/world_historian.py) | `1,205` lines · `HISTORIAN_STYLES`, `_classify_participant_roles`, `audit_chronicle_grounding`, `_try_llm_verified_polish`, `polish_chronicle_unlocked`, `_build_causal_chapters`, `reconstruct_event_dossier`, `compute_pfc_history_metrics` |
| **Editorial & Forensic Exporter** | [`core/historian_exporter.py`](../../../core/historian_exporter.py) | `363` lines · `export_chronicle_{markdown,html}`, `export_event_dossier_{markdown,html}`, `_esc` anti-XSS escaping |
| **Lock-Free H4 HTTP Routes & Demos** | [`core/api_routes.py`](../../../core/api_routes.py#L565-L656) | `GET /api/v2/chronicle` (2-phase H4), `/api/v2/historian/catalog`, `/api/v2/historian/event`, `/api/v2/pfc_metrics`, [`POST /api/v2/historian/demo`](../../../core/api_routes.py#L1589-L1690) |
| **Interactive Web Forensic Studio** | [`web/historian_studio.js`](../../../web/historian_studio.js) | `557` lines · Clickable SVG graph, SVG family tree, `data-eid`/`data-npc` anti-DOM-XSS, 8 PFC §18.1 KPIs, 1-click export |
| **Historian CLI Commands** | [`core/cli_commands.py`](../../../core/cli_commands.py#L1074-L1235) | `/chronicle`, `/event`, `/demo`, `/pfc_metrics` |
| **Longitudinal Benchmark + LLM Probes** | [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) | Reproducible `90d → 300y` run + `14` `command-a` probes + adversarial Gate test |
| **Official Empirical Dataset** | [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) | `~193 KB` (`187,896` bytes LF / `193,190` bytes CRLF) · `all_invariants_ok = true` · `14/14` `llm_verified` · `0` credential leaks |
| **Forensic & Gate-Blocking Tests** | [`tests/test_bloque14_historian_forensics.py`](../../../tests/test_bloque14_historian_forensics.py) | §16.3 roles, causal chapters, anti-hallucination Gate, `.html`/`.md`/`.json` export |
| **Demo Studio & PFC Closure Tests** | [`tests/test_bloque15_historian_demo_studio.py`](../../../tests/test_bloque15_historian_demo_studio.py) · [`tests/test_bloque16_pfc_100_closure.py`](../../../tests/test_bloque16_pfc_100_closure.py) | `crisis_chain`/`five_generations` demos, cold-archive dossier lookup, 8 PFC §18.1 metrics |
| **Security & Lock-Free H4 Tests** | [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py) | Verification of `polish_chronicle_unlocked`, XSS hardening, and regression (`182/182` PASS) |

---

## 8. Scientific and Technical References

1. **Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., & Fung, P. (2023).** *Survey of Hallucination in Natural Language Generation*. ACM Computing Surveys, 55(12), Article 248, 1–38. [https://doi.org/10.1145/3571730](https://doi.org/10.1145/3571730)
2. **Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020).** *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. Advances in Neural Information Processing Systems (NeurIPS 2020), 33, 9459–9474. [https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)
3. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. Proceedings of EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
4. **Min, S., Krishna, K., Lyu, X., Lewis, M., Yih, W., Koh, P. W., Iyyer, M., Zettlemoyer, L., & Hajishirzi, H. (2023).** *FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation*. Proceedings of EMNLP 2023, 12076–12100. [https://doi.org/10.18653/v1/2023.emnlp-main.741](https://doi.org/10.18653/v1/2023.emnlp-main.741)
5. **Manakul, P., Liusie, A., & Gales, M. J. F. (2023).** *SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models*. Proceedings of EMNLP 2023, 9004–9017. [https://doi.org/10.18653/v1/2023.emnlp-main.557](https://doi.org/10.18653/v1/2023.emnlp-main.557)
6. **Asai, A., Wu, Z., Wang, Y., Sil, A., & Hajishirzi, H. (2024).** *Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection*. International Conference on Learning Representations (ICLR 2024). [https://arxiv.org/abs/2310.11511](https://arxiv.org/abs/2310.11511)
7. **Rashkin, H., Nikolaev, V., Lamm, M., Aroyo, L., Collins, M., Das, D., Petrov, S., Tomar, G. S., Turc, I., & Reitter, D. (2023).** *Measuring Attribution in Natural Language Generation Models (AIS)*. Computational Linguistics, 49(4), 777–840. [https://doi.org/10.1162/coli_a_00486](https://doi.org/10.1162/coli_a_00486)
8. **Thorne, J., Vlachos, A., Christodoulopoulos, C., & Mittal, A. (2018).** *FEVER: a Large-scale Dataset for Fact Extraction and VERification*. Proceedings of NAACL-HLT 2018, 809–819. [https://doi.org/10.18653/v1/N18-1074](https://doi.org/10.18653/v1/N18-1074)
9. **Tang, L., Laban, P., & Durrett, G. (2024).** *MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents*. Proceedings of EMNLP 2024. [https://arxiv.org/abs/2404.10774](https://arxiv.org/abs/2404.10774)
10. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
11. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien* (*The Historian's Craft*). Librairie Armand Colin, Paris.
12. **Carr, E. H. (1961).** *What Is History?*. Macmillan / University of Cambridge (Trevelyan Lectures).
13. **von Ranke, L. (1824).** *Geschichten der romanischen und germanischen Völker von 1494 bis 1514* (Documentary criticism and primary sources). G. Reimer, Leipzig/Berlin.
14. **Halbwachs, M. (1950).** *La Mémoire collective*. Presses Universitaires de France, Paris.
15. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
16. **Tarjan, R. E. (1975).** *Efficiency of a Good But Not Linear Set Union Algorithm*. Journal of the ACM, 22(2), 215–225. [https://doi.org/10.1145/321879.321884](https://doi.org/10.1145/321879.321884)
17. **Templin, M. C. (1957).** *Certain Language Skills in Children: Their Development and Interrelationships* (Foundations of *Type-Token Ratio*, TTR). University of Minnesota Press.
18. **OWASP Foundation (2024).** *Cross Site Scripting Prevention Cheat Sheet & DOM-based XSS Prevention (CWE-79)*. [https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
19. **MITRE Corporation (2024).** *CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')*. [https://cwe.mitre.org/data/definitions/79.html](https://cwe.mitre.org/data/definitions/79.html)
20. **W3C (2013).** *PROV-DM: The PROV Data Model — W3C Recommendation* (Forensic provenance of entities, activities, and agents). [https://www.w3.org/TR/prov-dm/](https://www.w3.org/TR/prov-dm/)

---

[⬅️ V2-04: Multiscale Simulation, Transitions & Multi-Society](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🏠 V2 Series Index](README.md) · [▶️ V2-06: PFC §18 Evaluation, Engineering & Security](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [📚 Main README](../../../README.en.md)
