# Article V2-04 — Multiscale Simulation, Non-Deterministic Transitions, and Multi-Society Ecosystem

> ⬅️ [Back to Main README](../../../README.en.md) · 📚 [V2 Scientific Series Index](README.md) · ◀️ [Article V2-03: Autonomous Science & DSL Sandbox](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · ▶️ [Article V2-05: The World Historian (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · ⏳ [Longitudinal Case Studies (90d → 300y)](estudios_longitudinales/README.md)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🇩🇪 Deutsch](../de/04_simulacion_multiescala_transiciones_y_multi_sociedad.md)
>
> **Series:** NPC Cognitive Lab v2.0 — Comprehensive Scientific Documentation (Article **V2-04** of 06)  
> **Audited modules:** [`core/multiscale_engine.py`](../../../core/multiscale_engine.py) · [`core/multi_society_engine.py`](../../../core/multi_society_engine.py) · [`core/services/era_world_service.py`](../../../core/services/era_world_service.py) · [`core/resource_market.py`](../../../core/resource_market.py)  
> **Verification status:** `182/182` passing `pytest` tests · `all_invariants_ok = true` · Reproducible empirical dataset in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`, `twin_seed=7777`)

![Editorial cover of V2-04 — Multiscale clockwork from ticks to centuries and archipelago of three civilizations in asynchronous era lag](../images/v2_04_portada_multiescala_multisociedad.jpg)

---

## Abstract

Studying the emergent history of a civilization poses a classic computational paradox: in real time (`1 tick = 15 minutes`), simulating `300 years` would require **`10,512,000` ticks** —infeasible on consumer hardware if every tick evaluates detailed routines—; yet naive temporal compression typically introduces two severe artifacts: (1) **step-size dependence** (advancing week by week yields a different population or birth rate than advancing year by year) and (2) **teleological determinism** (civilizations automatically jump across eras upon crossing a calendar date, ignoring social resistance or asymmetry among neighboring societies).

This fourth article in the **V2 Series** presents the three subsystems designed across Blocks `4`, `8`, `12`, `13`, and `16` to master the *longue durée* [1] with algorithmic rigor: (1) [`MultiscaleSimulationEngine`](../../../core/multiscale_engine.py#L546), which unifies **7 continuous temporal scales** (`tick → day → week → month → year → decade → century`) under a **rhythm-invariant annual pulse accumulator** (`_annual_pulse_counter`) and auditable [`CompressionIntervalLog`](../../../core/multiscale_engine.py#L37-L71) records; (2) [`EraTransitionEvaluator`](../../../core/multiscale_engine.py#L74-L543), which audits **6 structural conditions scaled by evolutionary distance** (`forced_by_calendar = False`) and resolves era shifts through **autonomous citizen deliberation** (`adopt`, `debate`, or `resist`), recording minority dissent in `WorldHistory`; and (3) [`MultiSocietyEngine`](../../../core/multi_society_engine.py#L62-L691), which co-simulates neighboring societies with distinct endowments (`soc_forja_alta`, `soc_valle_fluvial`, `soc_isla_bruma`), producing divergent specialization, trade and commercial royalties, embargoes, conflicts, **technological hybridization**, **asynchronous era lag**, and **specialist diaspora upon collapse**.

We empirically validate all three guarantees in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json): (a) in `CS-02` (1 year, `seed=2026`), the three branches **`53×week`, `13×month`, and `1×year` are bit-identical** (`calendar_year_end = 1201`, `annual_pulse_counter = 1`, `population_end = 206`, `births = 1`, `deaths = 0`, `marriages = 0`); (b) in `CS-05` (`300 years`, `1200 → 1500`), the engine processes `850` dynamic births, `795` deaths with 7-layer inheritance, and `3,100` events at a bounded sublinear cost of **`38.1–52.1 ms/year`** under `tracemalloc` profiling (**`12.18 ms/year`** real unprofiled speed in the twin world, `3.65 s` for 3 centuries), a peak RAM footprint of **`13.91 MB`** (`tracemalloc`), and a **`7.16 MB`** SQLite database (`save = 555 ms`, `load = 227 ms`); and (c) in the multi-society ecosystem, `soc_forja_alta` (`openness = 0.72`) and `soc_valle_fluvial` (`openness = 0.78`) exchange techniques, hybridize `hybrid_irrigacion_e_hid__metalurgia_y_maq`, and reach **`future_2500`** (`wealth = 16,978` and `17,382`), whereas `soc_isla_bruma` (`openness = 0.22`, barrier `0.72–0.88`) **rejects all 3 innovations due to cultural resistance** and remains in **`aethelgard_medieval`**, demonstrating a genuine asynchronous lag of `2` eras (`wealth gap = 2.16×`, `population = 4.50×`).

**Keywords:** *Multiscale Simulation, Temporal Rhythm Invariance, Longue Durée, Non-Deterministic Transitions, Autonomous Social Deliberation, Multi-Society Ecosystem, Technological Hybridization, Asynchronous Lag, Computational Cliodynamics.*

---

## 1. Scientific Motivation: Mastering the *Longue Durée* Without Sacrificing Agency

The historian Fernand Braudel [1] distinguished three simultaneous rhythms in human history: the short time of the event (*événementielle*: a conversation, a storm, a vote), the medium time of conjuncture (*conjoncture*: harvests, price cycles, vocational careers), and the **long duration** (*longue durée*: generational turnovers, institutional maturation, divergence across neighboring civilizations). In agent-based simulation and discrete-event systems theory (*DEVS*, Zeigler et al. [2]), coupling these three scales without numerical inconsistencies requires solving three core challenges:

1. **Invariance with respect to step granularity (PFC §15.4):** if one researcher observes a year by stepping `53` times in weekly increments (`week`), another steps `13` months (`month`), and a third executes a single annual jump (`year`), the macro-demographic and calendar outcome must remain consistent and invariant —never multiplying birth or scientific discovery rates by `52×` merely because a finer scale was chosen.
2. **Rejection of chronological determinism (PFC §6.1–6.2):** as documented by Diamond [3], Mokyr [4], Acemoglu & Robinson [5], and Turchin's cliodynamics (*Seshat* [6]), technological or institutional phase transitions **are not a function of the calendar year**. A society with strong technical capacity but entrenched guild resistance can postpone or reject a transition that a more open neighbor adopts decades earlier.
3. **Asynchronous interaction among heterogeneous civilizations (PFC §7):** no society evolves in isolation. Trade, cultural barriers, specialist migration, technological hybridizations, and post-crisis diasporas generate real asymmetries in which societies at different developmental stages coexist, trade, or block one another [3, 7, 8].

---

## 2. Multiscale, Deliberation, and Multi-Society Architecture

**Figure 1** summarizes the three blocks integrated in [`core/multiscale_engine.py`](../../../core/multiscale_engine.py) and [`core/multi_society_engine.py`](../../../core/multi_society_engine.py).

![Multiscale Architecture, Non-Deterministic Transitions, and Multi-Society Ecosystem](images/v2_04_fig01_arquitectura_multiescala_y_multisociedad.svg)

*Figure 1. Integration of the three temporal and civilizational layers of NPC Cognitive Lab v2.0: (1) continuous 7-scale ladder with a rhythm-invariant annual pulse accumulator, (2) non-deterministic 6-condition readiness evaluator + autonomous citizen deliberation (`adopt`/`debate`/`resist`), and (3) multi-society ecosystem featuring specialization, hybridization, asynchronous lag, and collapse-triggered diaspora.*

---

## 3. Continuous Temporal Compression and Rhythm Invariance (§15.4)

### 3.1. The 7 Continuous Scales and the Annual Pulse Accumulator

[`TIME_SCALES_TICKS`](../../../core/multiscale_engine.py#L25-L33) defines an exact continuum over the operational calendar of each era (`96` ticks/day, `365` days/year in Aethelgard, dynamically configurable via `ws.chronos`):

| Scale (`scale`) | Ticks per step | Temporal equivalence | Primary simulation use |
| :--- | :---: | :---: | :--- |
| `tick` | `1` | `15` minutes | Room dialogue, movement, micro-events |
| `day` | `96` | `24` hours | Circadian cycles, daily market, *Dreaming* consolidation |
| `week` | `672` | `7` days | Climate crisis progression, weekly trade |
| `month` | `2,880` | `30` days | Seasonal tracking (`CS-02`), workshop trials |
| `year` | `35,040` | `365` days | Demographic pulses, life careers, autonomous science |
| `decade` | `350,400` | `10` years | Generational turnovers (`CS-03`), institutional evolution |
| `century` | `3,504,000` | `100` years | Secular history (`CS-04`, `CS-05`), monument oblivion |

To enforce **temporal rhythm invariance**, [`MultiscaleSimulationEngine.advance_compressed()`](../../../core/multiscale_engine.py#L564) decouples fine clock progression (`ws.chronos.tick`) from the triggering of annual processes (aging, mortality with 7-layer inheritance, non-consanguineous marriages respecting `CLOSE_BLOOD_CODES`, births, compressed scientific pulses, and multi-society cycles):

```mermaid
flowchart TD
    REQ["advance_compressed(scale, steps, seed)"] --> TICKS["Compute total_ticks = steps * TIME_SCALES_TICKS[scale]"]
    TICKS --> ACC["Update continuous temporal accumulator + Chronos calendar"]
    ACC --> CHK{"Was a full annual threshold (days_per_year) crossed?"}
    CHK -->|"No (e.g., week 1..51)"| SUB["Advance clock/climate continuously + record interval log"]
    CHK -->|"Yes (each exact year crossed)"| PULSE["Increment _annual_pulse_counter and seed RNG(seed, pulse_idx)"]
    PULSE --> DEMO["Aging -> Mortality (7 layers) -> Marriages -> Births"]
    DEMO --> SCI["Compressed science pulse + institutional evolution + monuments (50y)"]
    SCI --> MSOC["step_inter_society_cycle() + advance_era_coexistence()"]
    MSOC --> INT{"Interrupted by critical event or auto_deliberate_era vote?"}
    INT -->|"Yes"| LOG["Close auditable CompressionIntervalLog (ms, births, deaths, events)"]
    INT -->|"No"| LOG
```

Each execution emits an auditable [`CompressionIntervalLog`](../../../core/multiscale_engine.py#L37-L71) containing `start_tick`, `end_tick`, `population_start/end`, `births_count`, `deaths_count`, `legacies_processed`, `lost_skills_count`, `inventions_count`, `elapsed_wall_ms`, and the identifiers of all generated events.

### 3.2. Empirical Verification of Invariance (`CS-02`) and 300-Year Profiling (`CS-05`)

**Figure 2** presents the two most demanding quantitative benchmarks of the multiscale engine: bit-identical invariance in `CS-02` (Panel A) and demographic, CPU (`ms/year`), and RAM (`tracemalloc`) stability over three centuries in `CS-05` (Panel B).

![Temporal Rhythm Invariance and 300-Year Scale Profiling](images/v2_04_fig02_invarianza_ritmo_y_rendimiento_300a.svg)

*Figure 2. Panel A: controlled PFC §15.4 test (`CS-02`, `seed=2026`) demonstrating bit-identical results across `53×week`, `13×month`, and `1×year`, alongside the real 300-year footprint (`13.91 MB` RAM, `52.05 ms/year`, SQLite `7.16 MB`). Panel B: full population dynamics of Aethelgard (`1200 → 1500`: generational bottleneck in `1250`, recovery, and sustainable equilibrium at the `260` ceiling) and stable latency per simulated year.*

| Temporal Milestone (`CS-05`, `seed=2026`) | Year | Living Population | Cumul. Births | Cumul. Deaths | Total Events (Archiv.) | Mean Latency (`ms/year`) | Multi-Society Era Lag (`lag`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Y0` (Start)** | `1200` | `205` | `0` | `0` | `0` (`0`) | `—` | `False` (`3/3` medieval) |
| **`Y50` (Founding cohort turnover)** | `1250` | `93` | `71` | `183` | `412` (`0`) | `44.32` | **`True`** (`2` in `2500`, `1` in `1200`) |
| **`Y100` (Generational expansion)** | `1300` | `128` | `164` | `241` | `739` (`0`) | `38.09` | **`True`** |
| **`Y150` (Full recovery)** | `1350` | `207` | `317` | `315` | `1,192` (`0`) | `41.24` | **`True`** |
| **`Y200` (Sustainable ceiling)** | `1400` | `260` | `502` | `447` | `1,804` (`604`) | `45.47` | **`True`** |
| **`Y250` (Active cold archive)** | `1450` | `260` | `681` | `626` | `2,448` (`1,248`) | `49.89` | **`True`** |
| **`Y300` (Tricentennial)** | `1500` | **`260`** | **`850`** | **`795`** | **`3,100` (`1,900`)** | **`52.05`** | **`True`** · Peak RAM **`13.91 MB`** |

Two scientific observations stand out in this series:
1. **Non-trivial demographic curve (bottleneck + recovery):** between `1200` and `1250`, as the initial founding cohort of 205 inhabitants ages out, the living population organically declines to `93` before rebounding to `207` (year `1350`) and stabilizing at the configured ceiling of `260` inhabitants (`850` births vs. `795` deaths across three centuries), with neither extinction nor runaway explosion.
2. **Sublinear computational scalability:** thanks to non-destructive indexed archiving (`max_events = 1200` in `CS-05`), cost per simulated year remains tightly bounded between `38.09` and `52.05 ms/year` under `tracemalloc` —`15.61 s` of pure compression (`17.57 s` total wall time) with a **`13.91 MB`** RAM peak; without `tracemalloc` tracing overhead, the twin world (`twin_world`) completes all **3 centuries in `3.65 s` of pure compression (`12.18 ms/year`)**— alongside full SQLite persistence of **`7,328 KB`** (`save = 555 ms`, `load = 227 ms`, `invariant_ok = True`).

---

## 4. Non-Deterministic Era Transitions and Autonomous Citizen Deliberation (§6)

![Illustration of Autonomous Social Era Deliberation and Inter-Society Lag](../images/v2_04_deliberacion_y_desfase_asincrono.jpg)

*Figure 3. Visual representation of non-deterministic citizen deliberation over an era shift and the trade/embargo frontier between societies with differing degrees of cultural openness.*

### 4.1. The 6 Structural Conditions Scaled by Evolutionary Distance

[`EraTransitionEvaluator.evaluate_transition_readiness()`](../../../core/multiscale_engine.py#L187-L347) audits six objective dimensions of the living world using dynamic thresholds scaled by `era_distance = max(0, rank(target) - rank(current))` ([`_requirements_for_transition()`](../../../core/multiscale_engine.py#L88-L184)):

1. **`technical_capacity` (mandatory):** minimum count of validated technologies (`1` to `12`), emergent materials (`1` to `8`), `v2+` iterations (`0` to `4`), high-temperature energy (`≥ 900 °C`, mandatory for jumps `≥ 2` or destination `future_2500`), and advanced electrical/generation capacity (mandatory for distance-`3` jumps or `→ future_2500` from distance `2`).
2. **`economic_capacity`:** diversity of goods in `CityResourceMarket` and average inhabitant liquidity.
3. **`institutional_capacity`:** minimum count of active institutions (`2` to `4`: schools, archives, councils, guilds).
4. **`demand_pressure`:** distinct problems solved, voted assembly motions, and demographic mass.
5. **`diffusion_reach`:** cumulative adopters (`3` to `18`) and archived technical documents.
6. **`stability_or_pressure`:** minimum volume of traceable historical events (`5` to `60`) and living population.

The `eligible` flag is activated only when `technical_capacity` is **mandatorily** satisfied together with at least `min_met ∈ {4, 5, 6}` of the 6 conditions, explicitly declaring **`forced_by_calendar = False`**.

### 4.2. Autonomous Citizen Voting and Minority Dissent Recording

Even when `eligible = True`, the transition **is never automatic**: [`deliberate_era_transition_autonomously()`](../../../core/multiscale_engine.py#L430-L543) convenes a representative sample of up to `12` living citizens (prioritizing hydrated agents) and computes each citizen's individual `stance` from their real world state:

$$\text{stance}_i = \underbrace{(+0.28 \text{ if eligible else } -0.25)}_{\text{structural maturity}} + \underbrace{0.35 \cdot \mathbb{I}[\text{adopter}]}_{\text{technical practice}} + \underbrace{0.28 \cdot \mathbb{I}[\text{innov. values}]}_{\text{openness}} - \underbrace{0.26 \cdot \mathbb{I}[\text{caution/order}]}_{\text{conservatism}} + \underbrace{(+0.14 \text{ if } S_i \ge 65;\; -0.16 \text{ if } S_i < 20)}_{\text{solvency}}$$

Each voter casts `adopt` ($\text{stance} \ge 0.22$ and `eligible`), `resist` ($\text{stance} \le -0.18$), or `debate` (intermediate zone). Collective resolution follows the sequence diagram below while also recording the **divergent perception of the dissenting minority** inside `WorldHistoryEngine` ([`lines 522-537`](../../../core/multiscale_engine.py#L522-L537)):

```mermaid
sequenceDiagram
    participant Sim as "Multiscale / API / CLI"
    participant Eval as "EraTransitionEvaluator"
    participant Pop as "Up to 12 Living Voters + Governance"
    participant WS as "WorldServer (switch_era)"
    participant Hist as "WorldHistoryEngine"

    Sim->>Eval: deliberate_era_transition_autonomously(ws, target_era_id)
    Eval->>Eval: evaluate_transition_readiness() -> 6 conditions (forced_by_calendar=False)
    Eval->>Pop: Evaluate stance_i (values, faction, tech adoption, liquidity)
    Pop-->>Eval: vote_tally { adopt, debate, resist } + individual rationales
    alt eligible AND adopt > resist + 0.5 * debate
        Eval->>WS: switch_era(target_era_id) -> initiate gradual coexistence
    else resist > adopt AND resist >= debate
        Eval->>Hist: record_event("political_decision", "Society resists transition")
    else No binding majority
        Eval->>Hist: record_event("political_decision", "Assemblies debate without agreement")
    end
    Eval->>Hist: record_perception(last_eid, observer="Minority sector", distortion="interpretation")
    Eval-->>Sim: outcome + vote_tally + traceable ballots
```

---

## 5. Multi-Society Ecosystem: Divergence, Hybridization, Asynchronous Lag, and Diaspora (`core/multi_society_engine.py`)

The final layer of the secular architecture co-simulates **multiple neighboring societies simultaneously** —each also backed by its own complete declarative JSON territorial package in [`worlds/soc_forja_alta/`](../../../worlds/soc_forja_alta/manifest.json), [`worlds/soc_valle_fluvial/`](../../../worlds/soc_valle_fluvial/manifest.json), and [`worlds/soc_isla_bruma/`](../../../worlds/soc_isla_bruma/manifest.json).

### 5.1. Selective Adoption vs. Cultural Resistance Equation

In [`step_inter_society_cycle()`](../../../core/multi_society_engine.py#L204-L463), every pair of societies connected by an open route evaluates the transfer of each known technology `tid` via the adoption-drive index:

$$\text{adoption\_drive} = \text{openness}_{\text{dst}} \cdot (1 - \text{knowledge\_barrier}) \cdot \bigl(0.6 + 0.4 \cdot \max(0,\, \text{diplomacy})\bigr)$$

- If $\text{adoption\_drive} \ge 0.35$: the destination society **adopts** the technique (`inter_society_tech_exchange`).
- If $\text{adoption\_drive} < 0.35$ and $\text{openness}_{\text{dst}} < 0.30$: the destination society **explicitly rejects it due to cultural resistance** (`rejected_tech_ids`, `inter_society_tech_resistance`).
- **Technological hybridization ([`lines 369-416`](../../../core/multi_society_engine.py#L369-L416)):** whenever two open societies ($\text{openness} \ge 0.55$) maintain positive diplomacy ($\ge 0.25$) and low epistemic barriers ($\le 0.50$) with complementary specializations (`spec_a ≠ spec_b`), they synthesize a **new hybrid technology** (`hybrid_<spec_a>__<spec_b>`), boost their `innovation_index` (`+0.40`), log an `innovation` event (`certainty = 0.92`), and generate a **new emergent cultural practice** (`Encuentro de Saberes ...`) in `GenerationalContinuityEngine`.
- **Asynchronous era advancement ([`lines 419-436`](../../../core/multi_society_engine.py#L419-L436)):** each society ascends independently along `ERA_STAGE_ORDER` once it simultaneously satisfies `innovation_index ≥ 1.6`, `wealth ≥ 800`, `openness ≥ 0.55`, and `≥ 2` known technologies.
- **Live trade, royalties, embargoes, and collapse-triggered diaspora:** [`execute_inter_society_trade()`](../../../core/multi_society_engine.py#L498-L595) enables importing neighboring specialties directly into `CityResourceMarket` (*Tempered Ingot of High Peaks* / *Lingote Templado de Cumbres Altas*, *Sluice Gate & Select Valley Grain* / *Compuerta y Grano Selecto del Valle*, *Mist Cartography & Preserves* / *Cartografía y Conservas de la Bruma*), exporting local technologies for royalties, or imposing embargoes; meanwhile, if a society drops to `wealth ≤ 20` or `population ≤ 12` (`status = "collapsed"`), its surviving specialists automatically emigrate (`migrate_specialist()`) to an open neighboring society, carrying their technology with them.

### 5.2. Real Empirical Results After 300 Years (`CS-05`, Year `1500`)

**Figure 4** and the relational diagram below display the exact state reached by all three societies in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`CS-05_300_years_and_twins.primary_world.multi_society_overview`):

![Real Multi-Society Ecosystem After 300 Years — Asynchronous Lag and Hybridization](images/v2_04_fig03_ecosistema_multisociedad_y_desfase.svg)

*Figure 4. Panel A: real graph of exchange, hybridization, and cultural resistance at year `1500` (`CS-05`). Panel B: accumulated socioeconomic gap over 3 centuries between open societies (`future_2500`) and the isolated enclave (`aethelgard_medieval`). Panel C: matrix of dynamic thresholds by evolutionary distance in `EraTransitionEvaluator`.*

```mermaid
graph LR
    FA["High Forge Confederation (soc_forja_alta)<br/>Era: future_2500 · Pop: 416<br/>Wealth: 16,978 · Innov: 40.0"]
    VF["River Valley League (soc_valle_fluvial)<br/>Era: future_2500 · Pop: 1,378<br/>Wealth: 17,382 · Innov: 34.0"]
    IB["Mist Isle Enclave (soc_isla_bruma)<br/>Era: aethelgard_medieval (LAG -2)<br/>Pop: 306 · Wealth: 8,048 · Innov: 12.0"]

    FA <-->|"Alliance dipl=+0.65 · barrier=0.20<br/>vol=897.5 · drive=0.54<br/>HYBRIDIZE hybrid_irrigacion__metalurgia"| VF
    VF -.->|"dipl=+0.15 · barrier=0.72 · vol=495.5<br/>drive=0.04 -> 3 TECHS REJECTED"| IB
    FA x--x|"Closed route · dipl=-0.10 · barrier=0.88<br/>vol=2.0 (de facto embargo)"| IB
```

| Society (`society_id`) | Initial → Final Era (`1500`) | Openness (`openness`) | Population (`1200 → 1500`) | Wealth (`1200 → 1500`) | `innovation_index` | Known Technologies (`Rejected`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`soc_forja_alta`** | `medieval` → **`future_2500`** | `0.72` | `95` → **`416`** | `640` → **`16,978`** | **`40.0`** | `forja_alta_presion`, `canales_hidraulicos`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** (`0` rejected) |
| **`soc_valle_fluvial`** | `medieval` → **`future_2500`** | `0.78` | `140` → **`1,378`** | `720` → **`17,382`** | **`34.0`** | `canales_hidraulicos`, `forja_alta_presion`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** (`0` rejected) |
| **`soc_isla_bruma`** | `medieval` → **`aethelgard_medieval`** | **`0.22`** | `55` → **`306`** | `310` → **`8,048`** | `12.0` | `navegacion_estelar_local` (**`3` rejected:** `canales`, `forja`, `hybrid`) |

This result empirically validates a central hypothesis of comparative economic history [3, 5]: under the exact same universal rules, **cultural isolation (`openness = 0.22`) and epistemic barriers (`0.72–0.88`) suffice to produce a civilizational lag of two full eras**, a **`2.16×`** wealth gap (`17,382` vs. `8,048`), and a **`4.50×`** population gap (`1,378` vs. `306`), while preserving the insular enclave's distinct local identity and technical autonomy (*stellar navigation*).

---

## 6. Known Limitations and Connection to the V2 Series

1. **Macro vs. micro resolution in neighboring societies:** while the protagonist world (`Aethelgard`) simulates its `205–260` individual NPCs with genealogies, 6-modal cortex, and 7-layer inheritances, neighboring societies inside `MultiSocietyEngine` evolve at a highly efficient meso-macro level (`O(S²)` per pulse) coupled to the main world's market and history. Any neighboring society can nevertheless be promoted to a full protagonist world by loading its `worlds/soc_*/` package via `POST /api/v2/world/reset` or `--world soc_forja_alta`.
2. **Deterministic advancement threshold in neighboring societies:** in `MultiSocietyEngine`, neighboring era advancement uses a compact criterion (`innovation_index ≥ 1.6`, `wealth ≥ 800`, `openness ≥ 0.55`, `≥ 2` techs) that accelerated `soc_forja_alta` and `soc_valle_fluvial` to `future_2500` within the first `50` compressed years; calibrating the slope of `innovation_index` on a decade scale will enable more gradual multi-century progressions (`medieval → 2026 → 2500`).
3. **Bridge to `V2-05` and `V2-06`:**
   - In **[V2-05](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** we dissect the **World Historian (§16)**, which synthesizes this entire secular tapestry (`3,100` events, `1,900` archived, `3` societies, `8` generations) into auditable forensic chronicles with `100%` live-verified grounding (`14/14` with `command-a`).
   - In **[V2-06](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md)** we close the core architecture series with the 8 PFC §18.1 evaluation dimensions, production engineering, and the Block 18 security post-mortem.

---

## 7. Bibliographic References, Source Code, and Datasets

### 7.1. Scientific and Technical Literature

1. **Braudel, F. (1958).** *Histoire et Sciences sociales : La longue durée.* Annales. Histoire, Sciences Sociales, 13(4), 725–753. https://doi.org/10.3406/ahess.1958.2781
2. **Zeigler, B. P., Muzy, A., & Kofman, E. (2018).** *Theory of Modeling and Simulation: Discrete Event & Iterative System Computational Foundations* (3rd ed.). Academic Press. https://doi.org/10.1016/C2016-0-03987-6
3. **Diamond, J. (1997).** *Guns, Germs, and Steel: The Fates of Human Societies.* W. W. Norton & Company.
4. **Mokyr, J. (1990).** *The Lever of Riches: Technological Creativity and Economic Progress.* Oxford University Press.
5. **Acemoglu, D., & Robinson, J. A. (2012).** *Why Nations Fail: The Origins of Power, Prosperity, and Poverty.* Crown Business.
6. **Turchin, P., Whitehouse, H., François, P., Slingerland, E., & Collard, M. (2012).** *A Historical Database of Sociocultural Evolution (Cliodynamics / Seshat).* Cliodynamics, 3(2), 271–293. https://doi.org/10.21237/C7clio3215770
7. **Turchin, P., Currie, T. E., Whitehouse, H., et al. (2018).** *Quantitative Historical Analysis Uncovers a Single Dimension of Complexity That Structures Global Variation in Human Social Organization.* PNAS, 115(2), E144–E151. https://doi.org/10.1073/pnas.1708800115
8. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5th ed.). Free Press.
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

### 7.2. Direct Traceability to Source Code, Packages, Tests, and Datasets

- **Multiscale Engine and Non-Deterministic Evaluator:** [`core/multiscale_engine.py`](../../../core/multiscale_engine.py) (`TIME_SCALES_TICKS`, `CompressionIntervalLog`, `EraTransitionEvaluator._requirements_for_transition`, `evaluate_transition_readiness`, `enact_or_defer_transition`, `deliberate_era_transition_autonomously`, `MultiscaleSimulationEngine.advance_compressed`).
- **Multi-Society Engine:** [`core/multi_society_engine.py`](../../../core/multi_society_engine.py) (`ERA_STAGE_ORDER`, `SocietyProfile`, `InterSocietyRelation`, `MultiSocietyEngine`, `migrate_specialist`, `step_inter_society_cycle`, `execute_inter_society_trade`, `_inject_inter_society_imports`).
- **Territorial Packages of the 3 Neighboring Societies:** [`worlds/soc_forja_alta/manifest.json`](../../../worlds/soc_forja_alta/manifest.json), [`worlds/soc_valle_fluvial/manifest.json`](../../../worlds/soc_valle_fluvial/manifest.json), [`worlds/soc_isla_bruma/manifest.json`](../../../worlds/soc_isla_bruma/manifest.json).
- **REST API Routes and Seed Comparator:** [`core/api_routes.py`](../../../core/api_routes.py) (`GET /api/v2/multiscale`, `/api/v2/societies`, `/api/v2/compare_seeds`, `POST /api/v2/multiscale/advance`, `/api/v2/societies/step`, `/api/v2/societies/trade`) and [`core/services/era_world_service.py`](../../../core/services/era_world_service.py) (`compare_civilization_seeds`).
- **Experimental Harnesses and Official Empirical Dataset:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) (`run_cs02_1_year`, `run_cs05_300_years_and_twins`) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Automated Test Suites:** [`tests/test_bloque4_multiscale_rules.py`](../../../tests/test_bloque4_multiscale_rules.py), [`tests/test_bloque8_v2_product_leap.py`](../../../tests/test_bloque8_v2_product_leap.py), [`tests/test_bloque13_pfc_complete.py`](../../../tests/test_bloque13_pfc_complete.py), [`tests/test_bloque16_pfc_100_closure.py`](../../../tests/test_bloque16_pfc_100_closure.py).
- **Related Articles:** [Article V2-01 — Universal Multi-Era Engine](01_motor_multiepoca_y_topologia_declarativa.md) · [Article V2-02 — Causal History and Continuity](02_historia_causal_percepciones_y_continuidad_generacional.md) · [Article V2-03 — Autonomous Science and DSL Sandbox](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [Article V2-05 — The World Historian (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md).

---

[⬅️ V2-03: Autonomous Science & DSL Sandbox](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [🏠 V2 Series Index](README.md) · [▶️ V2-05: The World Historian (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [⏳ Longitudinal Studies](estudios_longitudinales/README.md) · [📚 Main README](../../../README.en.md)
