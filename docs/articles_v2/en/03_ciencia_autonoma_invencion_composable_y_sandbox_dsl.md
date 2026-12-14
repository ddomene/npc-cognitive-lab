# Article V2-03 — Autonomous Science, Composable Invention, and World-Rules DSL Sandbox

> ⬅️ [Back to main README](../../../README.en.md) · 📚 [Scientific Series v2 Index](README.md) · ◀️ [Article V2-02: Causal History and 7-Layer Continuity](02_historia_causal_percepciones_y_continuidad_generacional.md) · ▶️ [Article V2-04: Multiscale and Multi-Society](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · ⏳ [Longitudinal Case Studies (90d → 300y)](estudios_longitudinales/README.md)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [🇩🇪 Deutsch](../de/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md)
>
> **Series:** NPC Cognitive Lab v2.0 — Comprehensive Scientific Documentation (Article **V2-03** of 06)  
> **Audited modules:** [`core/science_invention_engine.py`](../../../core/science_invention_engine.py) · [`core/open_invention_generator.py`](../../../core/open_invention_generator.py) · [`core/science_autonomy.py`](../../../core/science_autonomy.py) · [`core/world_rules_dsl.py`](../../../core/world_rules_dsl.py) · [`core/resource_market.py`](../../../core/resource_market.py)  
> **Verification status:** `182/182` `pytest` tests passing · `all_invariants_ok = true` · Reproducible empirical dataset in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`, `twin_seed=7777` + live LLM validation `command-a` / `command-r7b`)

![Editorial cover of V2-03 — Scientific workshop, typed-port mechanical composition, and physical-conservation DSL Sandbox](../images/v2_03_portada_ciencia_autonoma_dsl.jpg)

---

## Abstract

One of the most common illusions in LLM-driven multi-agent simulations is mistaking **scientific rhetoric** for **functional invention**: an LLM-powered agent can eloquently proclaim that it has invented a *"perpetual-motion engine"* or *"unbreakable steel"* without conducting a single experiment or subjecting its design to verifiable physical laws. At the opposite extreme, classic video games rely on **closed, predetermined technology trees** (*tech trees*), precluding genuine emergence and forcing two parallel civilizations down the exact same pre-scripted recipes.

This third article of **Series v2** presents the architecture for **Autonomous Science, Composable Invention, and World-Rules DSL Sandbox** implemented in Blocks `3`, `4`, `5`, and `18` of **NPC Cognitive Lab v2.0**. The system rests on four pillars: (1) a **strict three-layer separation** —Deterministic Physical Reality ([`PhysicalWorldModel`](../../../core/science_invention_engine.py#L174)), Falsifiable Individual Knowledge, and Institutional Knowledge— where **`15` base materials**, **`5` energy sources**, and **`9` typed-port mechanisms** combine recursively under **3 classic synergies and 4 open property-based physical laws** (refractory sintering, solid-solution alloying, interstitial carbon reinforcement, and cold composite lamination); (2) an **8-phase scientific cycle** (`observation → question → hypothesis → design → trial → replication → revision → communication`) featuring real Popperian falsification and four epistemic levels (`heard_of → claims_to_know → performed_once → reproducible_mastery`); (3) an **unbounded open invention generator** ([`core/open_invention_generator.py`](../../../core/open_invention_generator.py) + [`ScienceAutonomyDriver`](../../../core/science_autonomy.py)) that senses real world needs, synthesizes composable alloys/machines, iterates versions (`v1 → v2 → v3`), registers tradable commodities in `CityResourceMarket`, and supports obsolescence, loss, and rediscovery; and (4) a **4-gate safe DSL Sandbox with zero `eval`/`exec`** ([`WorldRuleExtensionEngine`](../../../core/world_rules_dsl.py)) that validates physical-rule extensions on an isolated copy (`copy.deepcopy`), requires prior empirical justification, enforces **cumulative energy conservation** ($\eta_{\text{base}} \cdot \prod_i m_i \le 1.0$), and runs regression checks against all previously validated technologies.

In our controlled **4-regime scientific comparison**, the `expressive_only` regime produces `12` textual ideas yet **`0` valid technologies and `0` market products**, whereas `scientific_autonomous` executes `8` investigations, `16` hypotheses (**`10` falsified = `62.5%`**), `22` deterministic trials, **`8` technologies with `100%` functional validity**, `6` emergent materials, `8` market products, and `2` DSL rule extensions (`model_version = 1.2.0`). In the DSL Sandbox audit, a bounded improvement (`0.88 × 1.08 = 0.950`) activates cleanly (`1.0.0 → 1.1.0`), whereas a stacked second patch (`0.88 × 1.166 = 1.026 > 1.0`) is blocked with zero mutation to the live world. Finally, over **300 years** (`CS-01 → CS-05`), Aethelgard accumulates **`85` technologies**, **`74` emergent materials**, and **`78` market products**, exhibiting **`94%` technological divergence and `100%` material divergence at 100 years (`96.6%` technological divergence at 300 years)** across Twin Worlds initialized with different random seeds (`seed=2026` vs. `twin_seed=7777`), alongside verified loss and rediscovery in `CS-04`.

**Keywords:** *Autonomous Multi-Agent Science, Composable Invention, Popperian Falsification, 3-Layer Deterministic Physics, Adjacent Possible, Open-Ended Technological Evolution, DSL Sandbox, Cumulative Energy Conservation, Twin Worlds.*

---

## 1. Scientific Motivation: Against "Scientific Theater" and Closed Tech Trees

Studying scientific and technological evolution in artificial societies brings together three theoretical traditions that rarely converge within a single executable architecture:
1. **Philosophy of science and falsificationism:** Popper [1], Kuhn [2], and Lakatos [3] established that scientific progress does not consist in accumulating plausible statements, but in formulating **competing falsifiable hypotheses**, testing them against an observer-independent empirical reality, refuting erroneous theories, and revising frameworks when reproducible anomalies arise.
2. **Combinatorial theory of invention and *Open-Endedness*:** Arthur [4], Basalla [5], Kauffman (*Adjacent Possible*) [6], and Mokyr [7] show that technologies do not emerge from closed checklists, but through **recursive composition** of existing materials, energy sources, and mechanisms —where materials and tools invented by one generation become the building blocks of the next.
3. **Autonomous agent systems with external grounding:** recent work including *Voyager* [8], *The AI Scientist* [9], *Concordia* [10], and open-endedness studies in artificial environments [11, 12] shows that LLMs excel as generators of hypotheses and candidate designs, yet make **poor physical judges**: without a deterministic substrate evaluating thermal limits, port compatibility, and energy conservation, models hallucinate impossible inventions.

**NPC Cognitive Lab v2.0** resolves this dichotomy via the same decoupling rule guiding its Cognitive Cortex: **the agent (heuristic or LLM) imagines, hypothesizes, and proposes designs; only the deterministic physical model (`PhysicalWorldModel`) decides whether a material sinters or burns, whether a machine runs or breaks, and whether a proposed physical rule obeys thermodynamics.**

---

## 2. 3-Layer Physical Separation and Open Composable Laws (`core/science_invention_engine.py`)

**Figure 1** depicts the complete architecture linking the three epistemological layers, the typed-port mechanism graph validator, and the four-gate DSL Sandbox.

![Architecture of 3-Layer Autonomous Science, Composable Invention, and DSL Sandbox](images/v2_03_fig01_arquitectura_ciencia_3capas_y_dsl.svg)

*Figure 1. Full architecture of the scientific subsystem in NPC Cognitive Lab v2.0: Layer 1 (`PhysicalWorldModel`), Layer 2 (8-phase cycle and individual epistemic levels), Layer 3 (`OpenInventionGenerator`, market, and archive), deterministic `validate_machine_graph()` validator, and 4-gate DSL Sandbox (`core/world_rules_dsl.py`).*

### 2.1. Layer 1: Deterministic Physical Reality (`PhysicalWorldModel`)

Rather than a nominal catalog of items, [`PhysicalWorldModel`](../../../core/science_invention_engine.py#L174-L408) models three families of quantitative primitives:
- **`15` base materials ([`MaterialSpec`](../../../core/science_invention_engine.py#L44-L60)):** each material carries `9` verifiable continuous magnitudes —Mohs-like hardness (`0–10`), brittleness (`0–1`), density (`g/cm³`), elasticity (`0–1`), maximum thermal resistance (`°C`), conductivity (`0–1`), corrosion resistance (`0–1`), processing cost, and baseline defect rate (`defect_rate`)— spanning from `arcilla` (`780 °C`), `madera_roble` (`240 °C`), `cobre` (`1,050 °C`), and `hierro` (`1,380 °C`) to `acero_inoxidable` (`1,450 °C`), `silicio_puro` (`1,410 °C`), and `grafito` (`2,200 °C`).
- **`5` energy sources ([`EnergySourceSpec`](../../../core/science_invention_engine.py#L64-L74)):** `lena_fuego` ($\eta = 0.42$, $T_{\max} = 820\text{ °C}$), `carbon_horno` ($\eta = 0.58$, $1{,}320\text{ °C}$), `fuerza_humana` ($\eta = 0.65$), `corriente_fluvial` ($\eta = 0.72$), and `red_electrica` ($\eta = 0.88$, $1{,}800\text{ °C}$), all bounded by the strict invariant $\eta \le 1.0$.
- **`9` composable mechanisms ([`MechanismSpec`](../../../core/science_invention_engine.py#L78-L88)):** every mechanism explicitly declares its **typed input and output ports** (`input_ports → output_ports`), efficiency, maximum load, thermal ceiling, and wear rate: `horno_barro`, `revestimiento_termico`, `fuelle_aire`, `rueda_hidraulica` (`[hydraulic] → [mechanical]`), `eje_engranaje`, `prensa_palanca` (`[mechanical, material] → [shaped_material]`), `recipiente_destilacion`, `turbina_generador` (`[mechanical] → [electrical]`), and `horno_induccion`.

### 2.2. Open Recursive Blend Physics (`evaluate_material_blend()`)

So that NPCs can discover materials **never hand-authored** —and recombine them in subsequent generations (recursive composition, Block 5)—, [`evaluate_material_blend()`](../../../core/science_invention_engine.py#L238-L408) starts from the weighted average over normalized proportions $f_i$ and evaluates **two tiers of deterministic physical laws** (with reproducible perturbation bounded to $\pm 2\%$ via `zlib.crc32`):

1. **Three classic historical synergies:**
   - *Refractory sintering* (`arcilla` + `arena_silice`, flux-boosted by `cal` at $T \ge 700\text{ °C}$): increases $T_{\max}$ by up to $+320\text{ °C} \cdot \text{flux}$ and lowers brittleness/defects.
   - *Bronze alloying* (`cobre` $75\text{–}94\%$ + `estano` $6\text{–}25\%$ at $T \ge 850\text{ °C}$): hardness $+2.4$, corrosion resistance $+0.12$.
   - *Ferrous carburization* (`hierro` + `carbon_vegetal` at $T \ge 1{,}050\text{ °C}$): hardness $+2.2$, elasticity $+0.15$, $T_{\max} + 90\text{ °C}$.
2. **Four universal property-based physical laws (Block 5 — no closed recipe list):**
   - **Law A (Refractory matrix sintering):** any $\ge 2$ materials with $\text{conductivity} \le 0.35$ and $T_{\max} \ge 750\text{ °C}$ (at least one $\ge 1{,}100\text{ °C}$) fired at $T \ge 800\text{ °C}$.
   - **Law B (Solid-solution metallic alloying):** any $\ge 2$ dense conductors ($\text{cond.} \ge 0.50$, $\rho \ge 6.5$) smelted at $T \ge 850\text{ °C}$, with gain proportional to hardness contrast $\Delta H$.
   - **Law C (Interstitial carbon/graphite reinforcement):** high-temperature low-density carbon/graphite ($T_{\max} \ge 1{,}200\text{ °C}$) integrated into a rigid matrix at $T \ge 980\text{ °C}$.
   - **Law D (Low-temperature composite lamination):** an elastic material ($\text{elasticity} \ge 0.55$) bonded to a rigid matrix ($H \ge 4.0$) at $T \le 220\text{ °C}$ —the law responsible for real emergent composites discovered in Aethelgard such as *Wood–Iron Composite* (*Compuesto de Madera-Hierro*) and *Water–Iron–Copper Composite Laminate (Gen 3)* (*Laminado Compuesto de Agua-Hierro-Cobre (Gen 3)*).
3. **Verifiable thermal failure:** if an organic component ($T_{\max} < 300\text{ °C}$) at fraction $f_i \ge 0.25$ is subjected to $T > 350\text{ °C}$, the blend combusts (`valid = False`, hardness $\times 0.35$, defects $+0.55$), automatically falsifying flawed researcher hypotheses.

---

## 3. The 8-Phase Scientific Cycle, Composable Invention, and Economic Adoption

The flowchart below traces the complete pipeline from an agent-observed need or anomaly (`WorldNeedSensor`) through physical validation, deployment to `CityResourceMarket`, and eventual obsolescence or rediscovery:

```mermaid
flowchart TD
    NEED["WorldNeedSensor: market shortage / workshop failure / climate / curiosity"] --> OBS["1. Observation & 2. Question (start_investigation)"]
    OBS --> HYP["3. Competing Hypotheses >= 2 (propose_hypothesis)"]
    HYP --> DES["4. Design & 5. Deterministic Trial (run_material_experiment)"]
    DES --> FALS{"Does prediction match PhysicalWorldModel?"}
    FALS -->|"No -> FALSIFIED"| REV["status='falsified' -> 7. Revision / Log WorldAnomaly"]
    FALS -->|"Yes -> SUPPORTED"| MAT["register_discovered_material() -> New emergent MaterialSpec"]
    MAT --> INV["OpenMachineGraphSynthesizer -> propose_and_validate_invention()"]
    INV --> GRAPH{"validate_machine_graph(): ports, T_max, eff <= 1.0"}
    GRAPH -->|"Rejected"| REV
    GRAPH -->|"Validated"| DEP["_deploy_technology_to_npc_and_market()"]
    DEP --> MKT["New product in CityResourceMarket + ExecutableSkill + InheritedDocument"]
    MKT --> REP["6. Replication & 8. Communication (adopters, v1 -> v2 -> v3)"]
```

### 3.1. Cognitive Routing of Scientific Tasks and Four Epistemic Levels

In [`core/science_autonomy.py#L36-L44`](../../../core/science_autonomy.py#L36-L44), `SCIENTIFIC_TASK_ROUTING` explicitly coordinates which tasks route to the fast model, which escalate to the primary model, and which remain strictly deterministic:
- **Fast model (`fast` / 2B):** `classify_observation` (`science_classify`), `propose_design_variation` (`science_variation`).
- **Primary model (`primary` / 4B+):** `generate_competing_hypotheses` (`science_hypothesis`), `interpret_contradiction` (`science_contradiction`), `design_open_invention` (`science_invention_design`).
- **Deterministic engine (0 LLM):** `validate_physics_and_limits` (`deterministic_engine`).

Simultaneously, each NPC maintains a **graduated epistemic state** per concept or technology (`EPISTEMIC_LEVELS`: `heard_of` → `claims_to_know` → `performed_once` → `reproducible_mastery`), preventing mere hearsay about a hydraulic press from magically turning a listener into a master builder.

### 3.2. Complete Technology Lifecycle (Maturity, Obsolescence, Loss, and Rediscovery)

Every validated invention is captured in a [`TechnologyRecord`](../../../core/science_invention_engine.py#L143-L171) progressing through verifiable states coupled to the market and generational continuity:

```mermaid
stateDiagram-v2
    [*] --> concept: Initial proposal
    concept --> prototype: First workshop trial
    prototype --> validated: validate_machine_graph() PASS
    validated --> reproducible: 1st independent replication (replicate_and_adopt)
    reproducible --> industrializable: Multiple adopters + archived blueprint
    industrializable --> diffused: Community adoption + CityResourceMarket commodity
    diffused --> obsolete: Superseded by superior v2/v3 (mark_technology_obsolete)
    validated --> lost: Fire / death without successor or archive (mark_technology_lost)
    diffused --> lost: Institutional collapse or archival loss
    lost --> rediscovered: New researcher reconstructs design (rediscover_technology -> evt rediscovery)
    rediscovered --> validated: Reincorporated into physical and economic catalog
```

When [`_deploy_technology_to_npc_and_market()`](../../../core/science_invention_engine.py#L1196-L1251) fires, the invention produces **three simultaneous, tangible impacts** in the simulated world:
1. Registers a real new `MarketCommodity(category="tecnologia_emergente")` in [`CityResourceMarket`](../../../core/resource_market.py), priced from its manufacturing cost and live supply/demand.
2. Enrolls an executable skill (`ExecutableSkill`) in the inventor's `SkillLibrary` (and strictly only for agents who replicate it or actively study its blueprints).
3. Emits a causal `invention` event (`certainty = 0.97`, `sources = ["scientific_trial", "workshop_log"]`) in `WorldHistoryEngine` and creates a physical `InheritedDocument` suitable for institutional safekeeping across future generations.

---

## 4. The 4-Gate DSL Sandbox: Extending World Rules Without Breaking Physics (`core/world_rules_dsl.py`)

One of the most delicate challenges in an open-ended simulator (particularly when LLMs or experimental agents operate across centuries) is letting **world physics evolve in response to reproducible anomalies** without ever opening a code-injection surface (`CWE-94` / `CWE-95` [13]) or permitting perpetual-motion machines.

[`WorldRuleExtensionEngine`](../../../core/world_rules_dsl.py#L82-L330) implements a **strictly typed declarative DSL (zero `eval`, zero `exec`, zero dynamic code)** restricted to **three domains** and **bounded parameter ranges**:
- `material_blend`: `add_thermal_resistance_c ∈ [-400, 900]`, `add_hardness ∈ [-3, 4]`, `add_defect_rate ∈ [-0.25, 0.40]`.
- `energy_conversion` and `process_efficiency`: `efficiency_multiplier ∈ [0.20, 1.35]`, `wear_multiplier ∈ [0.30, 2.50]`.

Every [`WorldRuleExtension`](../../../core/world_rules_dsl.py#L61-L79) proposal must atomically pass **four sequential gates** inside an isolated clone (`sandbox_physics = copy.deepcopy(science_engine.physics)`):

```mermaid
sequenceDiagram
    participant NPC as "Researcher (Anomaly)"
    participant DSL as "WorldRuleExtensionEngine"
    participant SBX as "Sandbox copy.deepcopy(PhysicalWorldModel)"
    participant LIVE as "Live PhysicalWorldModel + WorldHistory"

    NPC->>DSL: propose_rule_extension(domain, condition, effect, anomalies, hyps, trials)
    DSL->>DSL: Gate 1 (scientific_justification_gate): >=1 anomaly + >=2 hypotheses + >=1 trial
    DSL->>DSL: Gate 2 (dsl_whitelist_and_bounds): allowed domain, valid keys, finite values (no bool/NaN/Inf)
    DSL->>SBX: Clone PhysicalWorldModel + apply candidate_mod in isolation
    SBX->>SBX: Gate 3 (Physical Invariants): check CUMULATIVE conservation src.eff * Π(mult_i) <= 1.0
    SBX->>SBX: Gate 4 (prior_technologies_regression_gate): re-validate ALL prior technologies
    alt Passes all 4 gates
        DSL->>LIVE: Activate modifier + version bump (1.0.0 -> 1.1.0) + rule_extension event
        DSL-->>NPC: success=True, model_version="1.1.0"
    else Fails any gate (e.g., 0.88 * 1.166 = 1.026 > 1.0)
        DSL->>DSL: status="rejected" (live world 100% untouched)
        DSL-->>NPC: success=False, errors=["Cumulative energy conservation violation..."]
    end
```

Notice the forensic importance of **cumulative conservation** introduced during Block 18 hardening (`M2`, [`core/world_rules_dsl.py#L251-L265`](../../../core/world_rules_dsl.py#L251-L265)): checking a rule in isolation (`0.88 × 1.08 = 0.950 ≤ 1.0`) is insufficient if an actor proposes a second identical rule that stacks multiplicatively on top of the first ($\eta_{\text{eff}} = 0.88 \times 1.08 \times 1.08 = 1.026 > 1.0$). Gate 3 accumulates the product across **all** active modifiers for each energy source and rejects illegal stacking before the live model is ever touched.

---

## 5. Verified Empirical Results

### 5.1. Controlled 4-Regime Scientific Experiment (`science_4_regimes`)

**Figure 2** (Panel A) and the table below report the exact outcomes of the 5-day comparative experiment captured in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`cross_cutting_v2_modules.science_4_regimes`, `passed = True`):

![Comparison of 4 Scientific Regimes, 300-Year Accumulation, and Twin Worlds Divergence](images/v2_03_fig02_comparativa_4_regimenes_y_curva_300a.svg)

*Figure 2. Panel A: empirical comparison across the 4 scientific regimes (`control`, `expressive_only`, `scientific_autonomous`, `mixed_society`) demonstrating that unvalidated rhetorical ideas produce `0` technologies. Panel B: accumulation of technologies, emergent materials, and market products from 90 days to 300 years, plus verified divergence across Twin Worlds (`seed=2026` vs. `twin_seed=7777`).*

| Experimental Regime (`5 days`) | Rhetorical Ideas | Investigations | Hypotheses (`Falsified`) | Trials | Validated Techs (`Validity`) | Emergent Materials | Market Products | Adopters | DSL Rules (`Version`) | Calibration |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`control`** *(no science)* | `0` | `0` | `0` (`0`) | `0` | `0` (`0%`) | `0` | `0` | `0` | `0` (`v1.0.0`) | `1.00` |
| **`expressive_only`** *(text only)* | **`12`** | `0` | `0` (`0`) | `0` | **`0`** (`0%`) | **`0`** | **`0`** | `0` | `0` (`v1.0.0`) | `1.00` |
| **`scientific_autonomous`** | `0` | **`8`** | **`16` (`10` = `62.5%`)** | **`22`** | **`8` (`100%`)** | **`6`** | **`8`** | **`20`** | **`2` (`v1.2.0`)** | **`1.00`** |
| **`mixed_society`** | `0` | **`10`** | **`20` (`11` = `55.0%`)** | **`20`** | **`10` (`100%`)** | **`9`** | **`10`** | **`20`** | **`2` (`v1.2.0`)** | **`1.00`** |

This contrast provides compelling empirical evidence:
- **`expressive_only` unmasks scientific theater:** it generates `12` plausible-sounding invention claims, yet without physical trials and mechanism-graph validation, its functional contribution to the world (`CityResourceMarket`, `SkillLibrary`, `PhysicalWorldModel`) is strictly **`0`**.
- **Genuine falsification (`55.0%–62.5%`):** more than half of all hypotheses proposed under `scientific_autonomous` (`10/16`) and `mixed_society` (`11/20`) are **refuted by deterministic physics**, confirming that the engine never hands out guaranteed discoveries.

### 5.2. DSL Sandbox Audit and Real Invention Lifecycle (`CS-03` and `CS-04`)

**Figure 3** presents both the exact thermodynamic audit of the DSL Sandbox (`dsl_sandbox_audit`) and the emergent technology dossiers from `CS-03` (Year `1225`) alongside the verified loss-and-rediscovery cycle in `CS-04` (Year `1325`):

![Thermodynamic Audit of the DSL Sandbox and Real Technology Lifecycle](images/v2_03_fig03_auditoria_sandbox_dsl_y_ciclo_vida_tech.svg)

*Figure 3. Panel A: live verification of Gate 3 cumulative energy conservation in `core/world_rules_dsl.py` (`red_electrica` `0.88 × 1.08 = 0.950` accepted → `v1.1.0`; stacked `0.88 × 1.166 = 1.026 > 1.0` rejected with zero mutation). Panel B: six real emergent technologies from `CS-03` (with inventors, versions, and adopters) and the invention → loss → rediscovery cycle of the `Oakhaven Hydraulic Press` (`Prensa Hidráulica de Oakhaven`) in `CS-04`.*

### 5.3. 300-Year Accumulation, Twin Worlds Divergence, and Presence in Live LLM Dialogue

The most revealing payoff of open composable design appears when confronting **two Twin Worlds** (`CS-05`) sharing the **exact same geography (20 biomes, 162 locations), initial physical laws, and 205 starting NPCs**, differing only in their random seed (`seed=2026` versus `twin_seed=7777`):

![Conceptual illustration of Technological Divergence in Twin Worlds — Two emergent technical branches rising from the same valley](../images/v2_03_mundos_gemelos_divergencia.jpg)

*Figure 4. Conceptual illustration of emergent technological divergence in Twin Worlds (`CS-05`): starting from identical initial physical laws, small early differences in local needs, trials, and discovered materials branch into radically different technological trajectories (e.g., hydraulic vs. metallurgical-thermal dominance), reaching `94%` technological divergence and `100%` material divergence at 100 years.*

| Horizon / Comparison (`Aethelgard`) | Total Technologies | Emergent Materials | Products in `CityResourceMarket` | Obsolescences | Losses / Rediscoveries | Multi-Society Hybrids |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`CS-01` (`90 days`, Year `1200`)** | `2` | `1` | `2` | `0` | `0` / `0` | `0` |
| **`CS-03` (`25 years`, Year `1225`)** | `6` | `5` | `6` | `0` | `0` / `0` | `1` |
| **`CS-04` (`125 years`, Year `1325`)** | `38` | `31` | `37` | **`7`** | **`1` / `1`** | `1` |
| **`CS-05` World A (`300 years`, `seed=2026`)** | **`85`** (`71` unique names) | **`74`** | **`78`** | `2` | `0` / `0` | `1` |
| **`CS-05` World B (`300 years`, `twin_seed=7777`)** | **`81` unique names** | — | — | — | — | — |
| **Divergence A vs. B (`300y` / `100y`)** | **`66` excl. A · `76` excl. B · `5` shared** | **`100%` divergence (100y)** | **`94%` tech divergence (100y)** | — | — | — |

Crucially for cognitive immersion, **these emergent technologies and materials do not sit isolated in internal tables** — they permeate actual inhabitant conversation and memory throughout our live dual-LLM evaluation (`command-a` + `command-r7b`):
- **Year `1200` (`CS-01`, live emergent `NPC↔NPC` dialogue):** `Valia` spontaneously remarks to `Bruno`: *"I know, Bruno. I've been practicing with the T-5796, but the storm has played tricks on us."*
- **Year `1225` (`CS-03`, `Aarón`, 1st generation):** *"...in my trade, we now place greater value on the new alloys..."*
- **Year `1325` (`CS-04`, 125-year `llm_verified` chronicle):** *"In the year 1323, Xavi 52 discovered and validated a new material, the 'Water–Iron–Copper Composite Laminate (Gen 3)'..."*
- **Year `1500` (`CS-05`, `Gael 276`, 3 centuries later):** *"Inventions are like bread: each generation adds its own touch, yet the essence remains the same. Monuments, on the other hand, are like marine stoneware..."*

---

## 6. Known Limitations and Connection to Series v2

1. **Zero-order physical abstraction (scalar properties):** `PhysicalWorldModel` evaluates algebraic material equations and typed-port networks at $< 0.2\text{ ms}$ computational cost (allowing thousands of trials across three centuries on CPU), rather than performing finite-element analysis (FEA) or computational fluid dynamics; its scientific target is **causal plausibility, falsifiability, and open composition**, not industrial CAD.
2. **Base catalog of 9 primitive mechanisms:** although recursive combinations of emergent materials + 9 mechanisms yield `> 80` divergent technologies over 3 centuries, expanding the primitive catalog (e.g., optical lenses, steam valves, or logic gates) would further widen the combinatorial space without changing a single line of the validator.
3. **Bridge to `V2-04`, `V2-05`, and `V2-06`:**
   - In **[V2-04](04_simulacion_multiescala_transiciones_y_multi_sociedad.md)** we examine how these scientific dynamics run across secular timescales (`MultiscaleSimulationEngine`), trigger autonomous societal deliberation over era transitions (`EraTransitionEvaluator`), and hybridize technologies between unevenly developed neighboring societies (`MultiSocietyEngine`).
   - In **[V2-05](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** we analyze how the World Historian reconstructs complete technological histories (`generate_technological_history`), verifying every scientific `[evt_...]` citation.

---

## 7. Bibliographic References, Source Code, and Datasets

### 7.1. Scientific and Technical Literature

1. **Popper, K. R. (1959).** *The Logic of Scientific Discovery.* Hutchinson / Routledge.
2. **Kuhn, T. S. (1962 / 2012).** *The Structure of Scientific Revolutions* (4th ed.). University of Chicago Press.
3. **Lakatos, I. (1978).** *The Methodology of Scientific Research Programmes.* Cambridge University Press. https://doi.org/10.1017/CBO9780511621123
4. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves.* Free Press / Simon & Schuster.
5. **Basalla, G. (1988).** *The Evolution of Technology.* Cambridge University Press. https://doi.org/10.1017/CBO9781107049864
6. **Kauffman, S. A. (2000).** *Investigations* (*Adjacent Possible* theory). Oxford University Press.
7. **Mokyr, J. (2002).** *The Gifts of Athena: Historical Origins of the Knowledge Economy.* Princeton University Press. https://doi.org/10.2307/j.ctt7sv30
8. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
9. **Lu, C., Lu, C., Lange, R. T., Foerster, J., Clune, J., & Ha, D. (2024).** *The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery.* arXiv:2408.06292. https://arxiv.org/abs/2408.06292
10. **Vezhnevets, A. S., et al. (Google DeepMind, 2023).** *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia.* arXiv:2312.03664. https://arxiv.org/abs/2312.03664
11. **Stanley, K. O., Lehman, J., & Soros, L. (2017).** *Open-Endedness: The Last Grand Challenge You've Never Heard Of.* O'Reilly Media. https://www.oreilly.com/radar/open-endedness-the-last-grand-challenge-youve-never-heard-of/
12. **Hughes, E., Dennis, M., Parker-Holder, J., Behbahani, F., Mavalankar, A., Shi, Y., Schaul, T., & Rocktäschel, T. (Google DeepMind, 2024).** *Open-Endedness is Essential for Artificial Superhuman Intelligence.* ICML 2024 / arXiv:2406.04268. https://arxiv.org/abs/2406.04268
13. **MITRE Corporation (2024–2026).** *CWE-94 / CWE-95: Improper Control of Generation of Code ('Code Injection' / 'Eval Injection').* https://cwe.mitre.org/data/definitions/95.html
14. **Henrich, J. (2004).** *Demography and Cultural Evolution: How Adaptive Cultural Processes Can Produce Maladaptive Losses — The Tasmanian Case.* American Antiquity, 69(2), 197–214. https://doi.org/10.2307/4128416
15. **Schmidhuber, J. (2010).** *Formal Theory of Creativity, Fun, and Intrinsic Motivation (1990–2010).* IEEE Transactions on Autonomous Mental Development, 2(3), 230–247. https://doi.org/10.1109/TAMD.2010.2056368
16. **Fowler, M. (2010).** *Domain-Specific Languages.* Addison-Wesley Professional.
17. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
18. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691

### 7.2. Direct Traceability to Source Code, Tests, and Laboratory Datasets

- **3-Layer Science and Deterministic Physics Engine:** [`core/science_invention_engine.py`](../../../core/science_invention_engine.py) (`MaterialSpec`, `EnergySourceSpec`, `MechanismSpec`, `ExperimentTrial`, `HypothesisRecord`, `ScientificInvestigation`, `TechnologyRecord`, `PhysicalWorldModel`, `evaluate_material_blend`, `validate_machine_graph`, `ScienceAndInventionEngine`, `mark_technology_obsolete`, `mark_technology_lost`, `rediscover_technology`, `_deploy_technology_to_npc_and_market`).
- **Unbounded Open Synthesis and Autonomous Driver:** [`core/open_invention_generator.py`](../../../core/open_invention_generator.py) (`WorldNeedSensor`, `OpenMaterialSynthesizer`, `OpenMachineGraphSynthesizer`, `OpenProcessInnovator`) and [`core/science_autonomy.py`](../../../core/science_autonomy.py) (`ScienceAutonomyDriver`, `SCIENTIFIC_TASK_ROUTING`).
- **4-Gate DSL Sandbox and Cumulative Conservation:** [`core/world_rules_dsl.py`](../../../core/world_rules_dsl.py) (`ALLOWED_RULE_DOMAINS`, `ALLOWED_EFFECT_KEYS`, `WorldAnomaly`, `WorldRuleExtension`, `WorldRuleExtensionEngine.sandbox_validate_and_activate`).
- **Economic Integration, Skills, and REST Routes:** [`core/resource_market.py`](../../../core/resource_market.py), [`memory/skill_library.py`](../../../memory/skill_library.py), [`core/api_routes.py`](../../../core/api_routes.py) (`GET /api/v2/science`, `/api/v2/rules`, `POST /api/v2/science/investigate`, `/api/v2/science/invent`, `/api/v2/science/process`, `/api/v2/rules/propose`).
- **Experimental Suites and Official Empirical Dataset:** [`experiments/v2_experiments.py`](../../../experiments/v2_experiments.py) (`V2ComparativeExperimentSuite.run_four_regime_science_comparison`), [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py), and [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Automated Test Suites:** [`tests/test_bloque3_science_invention.py`](../../../tests/test_bloque3_science_invention.py), [`tests/test_bloque4_multiscale_rules.py`](../../../tests/test_bloque4_multiscale_rules.py), [`tests/test_bloque5_open_autonomy.py`](../../../tests/test_bloque5_open_autonomy.py), [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py).
- **Related Articles:** [Article V2-01 — Universal Multi-Era Engine](01_motor_multiepoca_y_topologia_declarativa.md) · [Article V2-02 — Causal History and Generational Continuity](02_historia_causal_percepciones_y_continuidad_generacional.md).

---

[⬅️ V2-02: Causal History and 7-Layer Continuity](02_historia_causal_percepciones_y_continuidad_generacional.md) · [🏠 Series V2 Index](README.md) · [▶️ V2-04: Multiscale and Multi-Society](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [⏳ Longitudinal Studies](estudios_longitudinales/README.md) · [📚 Main README](../../../README.en.md)
