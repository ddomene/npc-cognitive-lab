# Article 04 — Desire-Driven Autonomy (`D2A`), `Utility GOAP` + `HTN` Planning, Experiential Learning (`ExpeL`/`Reflexion`), Nocturnal Consolidation (`Dreaming`), and `CogLOD` Scalability to 205 NPCs

> ⬅️ [Back to main README](../../../README.en.md) · 📚 [Article Series Index](README.md) · ◀️ [Article 03: FastDecisionGate, System 1/2 & Dual-LLM Router](03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · ▶️ [Article 05: Emergent Society, Governance, 3G Kinship, ToM Secrets & Justice](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · [🇩🇪 Deutsch](../de/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md)
>
> **Series:** NPC Cognitive Lab — Comprehensive Scientific Documentation (Article 04 of 06)  
> **Audited modules:** [`core/homeostasis.py`](../../../core/homeostasis.py), [`core/autonomy_engine.py`](../../../core/autonomy_engine.py), [`core/psyche.py`](../../../core/psyche.py), [`core/emotions.py`](../../../core/emotions.py), [`core/planner.py`](../../../core/planner.py), [`core/experiential_learning.py`](../../../core/experiential_learning.py), [`core/narrative_attractors.py`](../../../core/narrative_attractors.py), [`core/world_books.py`](../../../core/world_books.py), [`memory/knowledge_ingestion.py`](../../../memory/knowledge_ingestion.py), [`memory/skill_library.py`](../../../memory/skill_library.py), [`core/emergent_economy.py`](../../../core/emergent_economy.py), [`memory/dreaming.py`](../../../memory/dreaming.py), [`core/cog_lod.py`](../../../core/cog_lod.py), [`core/autonomous_simulation.py`](../../../core/autonomous_simulation.py)  
> **Reproducible empirical evidence:** Benchmarks `#5–#14` + `HTN_Curriculum_Adaptation`: **`11/11` PASS (`100%`)** · `72 h` circadian simulation (`288` ticks) · `12`-day study→market→mastery loop · `30`-day *Dreaming* consolidation (`2,880` ticks) · `CogLOD` + Memoization profiling (`205` NPCs, `480` ticks, **`19.54×`**) · `pytest` suite: **`67/67` PASS**

![Editorial cover: Astrolabe of Desire-Driven Autonomy D2A, topographic CogLOD Tiers 1–3 rings, and synaptic waves of nocturnal Dreaming consolidation](../images/art04_portada_autonomia_d2a_coglod.png)

---

## Abstract

Reliable persistent memory (**Article 02**) and a sub-millisecond conversational gate (**Article 03**) solve how a non-player character (NPC) remembers and responds to the player, yet they leave unanswered the fundamental question of living worlds: **what do the `205` inhabitants of a realm do when the player is not speaking to them?** Classical industry solutions rely on static schedules (*if-else* tables indexed by time of day) that break suspension of disbelief the moment a storm hits or the market shifts; conversely, pure generative architectures powered by Large Language Models (LLMs) that query the model to decide every periodic action collapse computationally as soon as populations scale beyond a couple of dozen agents.

This fourth article introduces, mathematically formalizes, and empirically evaluates the **Closed Loop of Intrinsic Autonomy** in **NPC Cognitive Lab (Aethelgard v40)**, unifying six subsystems into a coupled cycle without invoking the LLM per simulation tick: (1) a **9-drive Artificial Homeostasis** engine inspired by *Desire-Driven Autonomy (D2A)* and *Humanoid Agents* (`HomeostaticDrive`), paired with an **uncloned deep psyche** (`PsycheProfile`, 7 trade/biome-differentiated phobic archetypes), three-dimensional **PAD** (*Pleasure–Arousal–Dominance*) affect, and **Narrative Potential Fields** (`NarrativeFieldManager`); (2) a competitive utility planner **`UtilityGOAPPlanner`** that simultaneously evaluates **9 competing goals** with weather/fatigue damping, continuous phobic aversion (`−0.45 · intensity`), and modulation by experiential rules; (3) a **Hierarchical Task Network (`HTN`) Planner and *Voyager*-style Auto-Curriculum** (`AutoCurriculum`) featuring reflective injection of corrective subtasks (`corr_*`) and an anti-loop cooldown of `480` ticks (`5` days); (4) a **non-parametric experiential learning engine (`ExpeL` + `Reflexion`)** that distills actionable rules into the bi-temporal store, triggers epistemic hunger upon failure, and selectively raises mastery at spaced milestones `(2, 5, 10, 20)`; (5) a **closed epistemic–economic loop** in which an agent autonomously chooses to study a physical treatise (`WORLD_TREATISES`), assimilates it across **4 memory layers**, registers a new artisan good in `CityResourceMarket`, and produces batches in response to live demand; and (6) the **sleep-time synaptic consolidation engine (`SleepTimeDreamingEngine`)** together with **`CognitiveLODManager` (Tiers 1–3)** stratification and a **lossless memoization cache** (`_unhydrated_decision_cache`).

Our exhaustive live empirical evaluation on Aethelgard v40 demonstrates that: (a) all **11 benchmarks** covering autonomy, sleep consolidation, and scalability achieve **`11/11` PASS (`100%`)**, including `5/5` (`100%`) HTN obstacle recovery; (b) over a continuous `72`-hour simulation (`288` ticks), `Valia` (diurnal) organically activates **all 9 competing goals** while `Belisario` (night patrol) operates in inverted circadian phase (`8/9` goals), with both switching immediately to `SEEK_SHELTER` during a storm; (c) the phobic penalty induces **verifiable causal goal and destination inversions** (`Garret` drops from `0.819` to `0.468` at the mine and diverts to his hobby; `Bruno` drops from `0.822` to `0.498` at the volcano and flees to the botanical sanctuary); (d) in the `12`-day study→market loop, `Tressa` elevates her practiced mastery from `0.300 → 1.000` and her capital from `25.0 → 194.32 MP` (`7.77×`, where `MP` denotes Silver Coins / *Monedas de Plata*), while an unrequested control skill stays **frozen at `0.415`** across `11` consecutive nights, proving the anti-inflation guard; (e) across `30` days (`2,880` ticks, `27` sleep cycles), `SleepTimeDreamingEngine` removes **`1,082` noise memories** (`868` deduplicated + `214` pruned), holds the inactive archive strictly bounded at its **`120`** ceiling, and retains the Day 1 biographical landmark in **Top-3 RRF across `7/7` checkpoints (`100%`)** within a `14.98 MB` RAM footprint measured via `tracemalloc`; and (f) `CogLOD` combined with lossless memoization (**`78.43%`** hit rate across `58,216` unhydrated queries) lowers per-tick cost across all `205` NPCs from **`146.64 ms/tick`** (flat Tier 1 simulation) down to **`7.51 ms/tick`**, delivering a real **`19.54×`** speedup on a consumer CPU.

**Keywords:** *Desire-Driven Autonomy (D2A), Utility GOAP, HTN Hierarchical Planning, Voyager Auto-Curriculum, ExpeL, Reflexion, Sleep-Time Compute (Dreaming), Ebbinghaus Forgetting Curve, PAD Model, Causal Phobias, Cognitive Level of Detail (CogLOD), Lossless Memoization.*

---

## 1. Introduction: Beyond Fixed Schedules and Passive Agents

Recent research in generative agents has demonstrated that LLMs can produce rich social interactions inside small experimental arenas: *Generative Agents* simulated `25` inhabitants in Smallville [3], *Humanoid Agents* introduced basic physiological needs and relational closeness [2], *Concordia* proposed mediating actions through a physical–social *Game Master* [8], *D2A (Desire-Driven Autonomy)* formulated desire-driven planning grounded in human needs theory [1], and larger-scale efforts such as *Project Sid* [9] and *AgentSociety* [10] explored hundreds of agents toward economic and civic dynamics.

However, the systematic mapping study by Mian et al. (2026) covering `377` publications on LLM-based NPCs [13], alongside the survey by Gallotta et al. [14] and local-hardware real-time efforts such as *GARP* [11] and *Lyfe Agents* [12], pinpoint a **structural fracture** separating academic demos from production persistent worlds:

1. **Rigid-script paralysis (*Static Scheduling*):** in traditional video games, NPCs follow hardcoded timetables (`08:00 → workshop`, `13:00 → tavern`, `22:00 → bed`). If a blizzard closes the mountain pass, flour runs out in the market, or an artisan learns a new recipe at the Academy, the static schedule remains blind. Characters look like looping automatons and never exhibit genuine agency.
2. **Computational infeasibility of *LLM-per-tick*:** at the opposite extreme, calling a local LLM on every simulation tick to decide where to walk or which task to execute is mathematically infeasible for a realm of `205` inhabitants. Even with a fast `1.7B` model running at `~2.5 s` per decision (measured empirically in Article 03), evaluating a single tick for `205` agents would demand **`512` seconds (~`8.5` wall-clock minutes per 15 simulated minutes)**, and a full `96`-tick day would consume **`13.6` hours** of continuous compute before a single conversation with the player ever occurred.
3. **Absence of continual learning and consolidation:** agents that neither consolidate nor prune their memories suffer $O(N^2)$ degradation over simulated weeks [16, 18, 25], and those lacking non-parametric loops like *ExpeL* [5] or *Reflexion* [6] repeat identical mistakes (such as marching into storms or running out of raw materials) night after night because neural network weights remain frozen.

Aethelgard v40 resolves this triad by following Kahneman's dual-process System 1 / System 2 cognitive architecture [33], the cognitive taxonomy of *CoALA* [7], the operational separation of *Hindsight Models* [23], and the decoupling principle of *SuperLocalMemory 4.0* [15], *MemoryLayer* [34], and *MemoryLake* [24]: **autonomous decision-making, hierarchical planning, homeostasis, phobic avoidance, synaptic pruning, and background economy execute as a deterministic, auditable symbolic–mathematical engine in milliseconds, reserving the Dual-LLM Router exclusively for selective linguistic enrichment in Tier 1 (`Dreaming`, `ExpeL`, emergent dialogue, and player conversation)**.

**Figure 1** presents the integrated architecture of the six phases comprising this closed loop of intrinsic autonomy.

![Closed Loop of Intrinsic Autonomy: D2A, Utility GOAP, HTN, ExpeL, Dreaming, and CogLOD](images/art04_fig01_arquitectura_autonomia_d2a_goap_htn.svg)

*Figure 1. Six-phase architecture of the closed loop of autonomy in Aethelgard v40. Every simulation tick (`15` simulated minutes, `96` ticks/day) traverses D2A homeostasis and psyche, the 9-goal `UtilityGOAPPlanner` evaluator, physical/HTN execution with BFS weather routing, non-parametric `ExpeL`/`Reflexion` learning, and—upon circadian rest—`SleepTimeDreamingEngine` synaptic consolidation, all wrapped inside `CognitiveLODManager` (Tiers 1–3) stratification.*

The complete control flow inside [`AutonomousSimulationEngine.step()`](../../../core/autonomous_simulation.py#L242-L301) is formalized in **Diagram 1**:

```mermaid
flowchart TD
    T["Circadian Clock Advance<br/>chronos.advance_time(1) · 15 min/tick"] --> LOD["Topological CogLOD Recompute<br/>_refresh_cog_lod_tiers() · Tiers 1 / 2 / 3"]
    LOD --> G3{"Tier == 3 and<br/>tick % 4 != 0?"}
    G3 -- "Yes (75% savings)" --> BG["O(1) Background<br/>simulate_background_tick()"]
    G3 -- "No (evaluate)" --> HYD{"Hydrated agent<br/>in active_agents?"}
    HYD -- "No (201 background NPCs)" --> MEMO{"Hit in<br/>_unhydrated_decision_cache?"}
    MEMO -- "Yes (78.43%)" --> MOVE["Evaluate Movement &<br/>BFS Weather Pass"]
    MEMO -- "No (21.57%)" --> GOAP["UtilityGOAPPlanner.choose_action()<br/>9 Goals + Phobias + ExpeL"]
    HYD -- "Yes (Focus / Hydrated)" --> HTNCHK["AutoCurriculum HTN<br/>Spawn if cooldown >= 480t"]
    HTNCHK --> GOAP
    GOAP --> MOVE
    MOVE --> BLOCK{"Inter-biome pass<br/>cut off by storm?"}
    BLOCK -- "Yes" --> REF["Divert to Biome Shelter<br/>+ Reflexion(viaje, failure)"]
    BLOCK -- "No" --> EXEC["_execute_goal_consequences()<br/>STUDY / WORK / HTN / HOBBY / ASPIRATION"]
    EXEC --> EXPEL["ExperientialLearningEngine<br/>Reflexion (failure) · ExpeL (milestones 2,5,10,20)"]
    REF --> EXPEL
    EXPEL --> HOME["Homeostasis & Rest<br/>_process_homeostasis_and_rest()"]
    BG --> HOME
    HOME --> SLEEP{"Sleep window<br/>and new day?"}
    SLEEP -- "Yes" --> DREAM["SleepTimeDreamingEngine<br/>Ebbinghaus Pruning + Synthesis + Rehearsal + PAD"]
    SLEEP -- "No" --> NEXT["Next Tick"]
    DREAM --> NEXT
```

*Diagram 1. Exact per-tick execution flow in [`core/autonomous_simulation.py`](../../../core/autonomous_simulation.py#L242-L875), orchestrating CogLOD Tier 3 filtering, the lossless memoization cache, the 9-goal planner, BFS weather routing, causal execution, `ExpeL`/`Reflexion` verbal reinforcement, and the nocturnal `Dreaming` cycle.*

---

## 2. 9-Drive Artificial Homeostasis (`D2A`) and Diurnal/Nocturnal Circadian Dynamics

### 2.1. Theoretical Foundation and Temporal Evolution Equations

Following Ryan and Deci's Self-Determination Theory [32], the *Desire-Driven Autonomy (D2A)* architecture [1], and the basic-needs model of *Humanoid Agents* [2], a character's everyday behavior should not arise from an external clock, but from **internal homeostatic tension** between physiological deficits and higher-order psychological desires.

In [`core/homeostasis.py`](../../../core/homeostasis.py#L11-L87), each hydrated agent maintains a continuous **9-dimensional state vector bounded in `[0, 1]`**, governed by the constants in [`config.py`](../../../config.py#L17-L26) (`ENERGY_DECAY = 0.005`, `SOCIAL_DECAY = 0.004`, `CURIOSITY_GAIN = 0.008`, `AUTONOMY_GAIN = 0.006`):

$$\mathbf{h}(t) = \bigl[\, E(t),\, S_{\text{soc}}(t),\, C(t),\, A_{\text{aut}}(t),\, \Sigma(t),\, N_{\text{sust}}(t),\, R_{\text{rec}}(t),\, U_{\text{act}}(t),\, H_{\text{ep}}(t) \,\bigr]^\top \in [0, 1]^9$$

When advancing $\Delta t$ ticks via `HomeostaticDrive.tick(elapsed_ticks)` ([`homeostasis.py`](../../../core/homeostasis.py#L28-L43)), the drives split into **two opposing families**: three **depleting reserves** (energy, social satiation, and physical sustenance), one **decaying transient tension** (surprise charge from anomalies), and five **accumulating desires** that build up during routine activity (curiosity, autonomy drive, recreational hobby need, self-actualization, and epistemic hunger):

$$
\begin{aligned}
E(t + \Delta t) &= \max\bigl(0,\; E(t) - 0.005\,\Delta t\bigr) \\
S_{\text{soc}}(t + \Delta t) &= \max\bigl(0,\; S_{\text{soc}}(t) - 0.004\,\Delta t\bigr) \\
N_{\text{sust}}(t + \Delta t) &= \max\bigl(0,\; N_{\text{sust}}(t) - 0.018\,\Delta t\bigr) \\
\Sigma(t + \Delta t) &= \max\bigl(0,\; \Sigma(t) - 0.050\,\Delta t\bigr) \\
C(t + \Delta t) &= \min\bigl(1,\; C(t) + 0.008\,\Delta t\bigr) \\
A_{\text{aut}}(t + \Delta t) &= \min\bigl(1,\; A_{\text{aut}}(t) + 0.006\,\Delta t\bigr) \\
R_{\text{rec}}(t + \Delta t) &= \min\bigl(1,\; R_{\text{rec}}(t) + 0.025\,\Delta t\bigr) \\
U_{\text{act}}(t + \Delta t) &= \min\bigl(1,\; U_{\text{act}}(t) + 0.018\,\Delta t\bigr) \\
H_{\text{ep}}(t + \Delta t) &= \min\bigl(1,\; H_{\text{ep}}(t) + 0.015\,\Delta t\bigr)
\end{aligned}
$$

**Table 1** summarizes the operational semantics, initial values, per-tick (`15`-min) rates, characteristic time to saturation or depletion, and satisfaction operator for each of the 9 drives.

| # | Drive (`HomeostaticDrive`) | Initial | Rate / tick | Sign | Time to extreme (unacted) | Satisfaction / perturbation operator | Primary coupled GOAP goal |
|---:|---|---:|---:|:---:|---:|---|---|
| 1 | `energy` ($E$) | `0.80` | `−0.005` | Reserve ↓ | `160` ticks (`40 h`) | `Dreaming` restores $E \leftarrow 1.0$; meal `+0.20` | `REST_AT_HOME` / `WORK_CRAFT` |
| 2 | `social_need` ($S_{\text{soc}}$) | `0.50` | `−0.004` | Reserve ↓ | `125` ticks (`31.2 h`) | `satisfy_social(+0.15..0.40)` in chat / inn | `SOCIALIZE_LEISURE` |
| 3 | `sustenance` ($N_{\text{sust}}$) | `0.80` | `−0.018` | Reserve ↓ | `44` ticks (`11.1 h`) | `satisfy_sustenance(+0.45)` at tavern/square | `SOCIALIZE_LEISURE` |
| 4 | `surprise_charge` ($\Sigma$) | `0.00` | `−0.050` | Shock ↓ | `20` ticks (`5 h` calm) | `inject_surprise(s)`: $+\,0.40\,s$ if $s>0.3$; sleep $\rightarrow 0$ | System 2 interruption |
| 5 | `curiosity` ($C$) | `0.60` | `+0.008` | Desire ↑ | `50` ticks (`12.5 h`) | `satisfy_curiosity(−0.15..0.30)`; sleep `−0.20` | `INVESTIGATE_ATTRACTOR`, `STUDY`, `HTN` |
| 6 | `autonomy_drive` ($A_{\text{aut}}$) | `0.70` | `+0.006` | Desire ↑ | `50` ticks (`12.5 h`) | `reset_autonomy_pressure()` $\rightarrow 0.30$ upon awakening | `PURSUE_ASPIRATION`, `INVESTIGATE_ATTRACTOR` |
| 7 | `recreation_need` ($R_{\text{rec}}$) | `0.40` | `+0.025` | Desire ↑ | `24` ticks (`6.0 h`) | `satisfy_recreation(−0.58)` after practicing hobby | `PURSUE_HOBBY` |
| 8 | `self_actualization` ($U_{\text{act}}$) | `0.45` | `+0.018` | Desire ↑ | `31` ticks (`7.6 h`) | `satisfy_actualization(−0.40..0.55)` in HTN/aspiration | `PURSUE_ASPIRATION`, `EXECUTE_HTN_STEP` |
| 9 | `epistemic_hunger` ($H_{\text{ep}}$) | `0.35` | `+0.015` | Desire ↑ | `43` ticks (`10.8 h`) | `satisfy_epistemic(−0.65)` on reading treatise (`−0.4·Δ` to $C$) | `STUDY_SELF_DIRECTED` |

A decisive causal detail resides in [`inject_surprise(anomaly_score)`](../../../core/homeostasis.py#L63-L70): whenever a character encounters a real setback (a storm blocks their route, an ingredient runs out, or a task fails), if `anomaly_score > 0.30`, the system does not merely raise tension ($\Delta \Sigma = +0.40\,s$), but **channels motivational energy into exploration and learning** ($\Delta C = +0.25\,s$, $\Delta A_{\text{aut}} = +0.20\,s$, $\Delta H_{\text{ep}} = +0.22\,s$). Furthermore, inside `ExperientialLearningEngine.record_experience()` ([`experiential_learning.py`](../../../core/experiential_learning.py#L128-L131)), a work failure directly injects $s = 0.55$ plus an extra pulse $\Delta H_{\text{ep}} = +0.28$, ensuring that failure organically drives the NPC toward the library (`STUDY_SELF_DIRECTED`).

### 2.2. Differentiated Circadian Regimes and Live 72-Hour Evidence (`288` Ticks)

Aethelgard hosts **`180` diurnal-shift NPCs** and **`25` nocturnal-shift NPCs** (`shift_type == "nocturnal"`, encompassing watchmen, night patrols, lighthouse keepers, astronomers, and mine sentries). In [`UtilityGOAPPlanner.choose_action()`](../../../core/autonomy_engine.py#L217-L227), both regimes define orthogonal circadian windows that smoothly modulate utilities without overriding emergencies:

* **Diurnal shift (`diurnal`):** rest `22:00–06:00`, work shifts `07:00–13:00` and `15:00–18:00`, social/lunch window `13:00–15:00` and `19:00–22:00`, hobby window `17:00–20:00`.
* **Nocturnal shift (`nocturnal`):** daytime rest `06:00–14:00`, night duty `17:00–06:00`, social window `14:00–17:00`, hobby window `15:00–18:00`.

To validate this dynamic under live conditions, we ran a continuous **`72`-hour simulation (`288` ticks, `seed=42`)** with two real Oakhaven Valley inhabitants hydrated simultaneously: **`Valia`** (*Head Innkeeper & Tavernkeep*, diurnal shift, hobby *"Playing the lute by the hearth at the end of the day"*) and **`Belisario`** (*Night Watch Sergeant*, nocturnal shift, hobby *"Carving chess pieces out of bone"*), injecting a severe storm window (`tormenta`) on Day 2 between `10:00` and `14:00` (ticks `136–151`). **Figure 2** shows the full tick-by-tick trajectories.

![Real 72-hour circadian curves for diurnal Valia and nocturnal Belisario](images/art04_fig02_curvas_circadianas_72h_diurno_vs_nocturno.svg)

*Figure 2. Real tick-by-tick evolution (`288` ticks = `72` hours) of four D2A drives (`energy`, `recreation_need`, `epistemic_hunger`, `self_actualization`) alongside the winning GOAP goal ribbon for `Valia` (Panel A, diurnal) and `Belisario` (Panel B, nocturnal). Panel C breaks down the exact goal distribution across the 72 hours.*

The empirical findings in **Figure 2** confirm three key properties of D2A emergence:
1. **Spontaneous activation of the full repertoire (`9/9` goals in `Valia`, `8/9` in `Belisario`):** with no external script, `Valia` transitions fluidly across all **9 goals** in the system (`WORK_CRAFT` `84` ticks, `INVESTIGATE_ATTRACTOR` `83`, `REST_AT_HOME` `55`, `PURSUE_HOBBY` `19`, `SEEK_SHELTER` `17`, `PURSUE_ASPIRATION` `14`, `SOCIALIZE_LEISURE` `8`, `EXECUTE_HTN_STEP` `5`, and `STUDY_SELF_DIRECTED` `3`). Whenever the pink curve (`recreation_need`) or the purple curve (`self_actualization`) reaches an evening peak, it triggers `PURSUE_HOBBY` or `PURSUE_ASPIRATION` and exhibits the classic **homeostatic sawtooth** discharge upon execution.
2. **Exact circadian inversion with zero duplicate code:** `Belisario` patrols throughout the night (`WORK_CRAFT` `150` ticks), sleeps from `06:00` to `14:00` (`REST_AT_HOME` `81` ticks — indigo bands phase-shifted by 8 hours relative to `Valia`), and socializes and carves chess pieces upon waking (`14:00–18:00`, `SOCIALIZE_LEISURE` `15`, `PURSUE_HOBBY` `11`, `PURSUE_ASPIRATION` `7`, `EXECUTE_HTN_STEP` `5`, `STUDY_SELF_DIRECTED` `2`). Because he lacks thematic affinity with the three static valley attractors active in that window, he wastes zero ticks on `INVESTIGATE_ATTRACTOR` (`0` ticks vs. `83` for `Valia`, whose community and innkeeping values resonate directly with the Assembly at *El Roble* and the Main Square Fair).
3. **Synchronized causal interruption under severe weather:** during the Day 2 storm (ticks `136–151`), both `Valia` (who was working) and `Belisario` (who was resting/preparing) switch immediately to `SEEK_SHELTER` (exactly `17` ticks each, including the exit/transition tick), demonstrating precedence of physical survival over ordinary routines.

---

## 3. Deep Psyche, `PAD` Affective Model, and Narrative Attractors

### 3.1. Uncloned Psychological Singularity and the 7 Phobic Archetypes

A recurring critique of LLM multi-agent simulations (*Generative Agents* [3], *1,000 People* [26]) is behavioral homogenization: when a generic psychological template is assigned to dozens of characters, all of them respond with identical preferences and fears. In Aethelgard v40, [`core/psyche.py`](../../../core/psyche.py#L9-L51) models each mind via `PsycheProfile` (`dreams_and_hopes`, `existential_longing`, `rational_fears`, `irrational_phobias: List[PhobiaTrigger]`, `passions`, `aversiones`), and [`core/services/agent_brain_service.py`](../../../core/services/agent_brain_service.py#L51-L160) hydrates each of the `205` inhabitants while preserving their **unique catalog existential longing** (e.g., `Bruno`: *"Pass down his century-old sourdough starter to his son before commercial haste destroys the craft"*; `Valia`: turning *El Roble* into a safe haven) and assigning **7 phobic archetypes differentiated by trade and biome** (**Table 2**):

| # | Phobic Archetype (`PhobiaTrigger`) | Trades / Biomes | Lexical triggers (`keywords`) | Intensity $I$ | GOAP Penalty ($-0.45\,I$) | Catalog example |
|---:|---|---|---|---:|---:|---|
| 1 | Claustrophobia from underground cave-ins | Miners, stonemasons, `cantera`, `subterraneo` | `derrumbe`, `encierro`, `oscuridad`, `claustrofobia` | `0.78` | **`−0.351`** | `Garret` (Stonemason) |
| 2 | Aversion to shipwrecks and gales in fog | Fishers, sailors, `costa`, `lago`, `isla`, `delta`, `fiordos` | `naufragio`, `ahogamiento`, `niebla`, `tormenta` | `0.74` | **`−0.333`** | `Sira` (Fisherwoman) |
| 3 | Panic over workshop fires | Innkeepers, cooks, bakers, carpenters | `incendio`, `fuego`, `llamas`, `ceniza` | `0.72` | **`−0.324`** | `Bruno`, `Valia` |
| 4 | Acute anxiety over riots and looting | Appraisers, customs officers, bankers, merchants | `saqueo`, `motín`, `incendio`, `ruina` | `0.70` | **`−0.315`** | `Samira` (Merchant) |
| 5 | Terror of plagues and remedy contamination | Apothecaries, healers, alchemists, `pantano`, `selva` | `plaga`, `veneno`, `contagio`, `podredumbre` | `0.68` | **`−0.306`** | `Elena` (Apothecary) |
| 6 | Vertigo before chasms and high-altitude storms | Highlanders, hunters, astronomers, `montana`, `canon`, `tundra` | `abismo`, `alturas`, `caida`, `tormenta` | `0.66` | **`−0.297`** | `Bjorn` (Hunter) |
| 7 | Startle reflex to violent storms and fire | Remaining inhabitants and agricultural trades | `tormenta`, `incendio`, `derrumbe` | `0.62` | **`−0.279`** | `Ronald` (Farmer) |

Each phobia operates across **two orthogonal levels**: on the reactive–somatic plane (`System1Reactive`, Article 03), any verbal or environmental stimulus containing its keywords triggers an immediate startle response and FACS cues; on the spatial–strategic plane (`UtilityGOAPPlanner`), it continuously penalizes any destination whose environment evokes those triggers (Section 4.2).

### 3.2. Three-Dimensional `PAD` Affective Space and Emotional Inertia

Grounded in Mehrabian and Russell's classic environmental psychology model [30], [`core/emotions.py`](../../../core/emotions.py#L10-L92) represents affective state via `PADCoordinates` in $[-1, 1] \times [0, 1] \times [-1, 1]$: **Pleasure** ($P$, hedonic valence), **Arousal** ($A$, physiological activation), and **Dominance** ($D$, sense of agency and control). Each `EmotionalState` distinguishes the baseline temperament $\mathbf{p}_{\text{base}}$ from the instantaneous state $\mathbf{p}(t)$, subject to:
* **Bounded causal perturbations:** $\mathbf{p}(t^+) = \text{clamp}\bigl(\mathbf{p}(t) + \Delta \mathbf{p}\bigr)$ upon every perception, meal, work failure, hobby session, or transaction.
* **Affective inertia toward baseline:** `decay_towards_baseline(rate=0.15)` applies exponential relaxation $\mathbf{p} \leftarrow \mathbf{p} + 0.15\,(\mathbf{p}_{\text{base}} - \mathbf{p})$, while every ordinary tick dissipates arousal by $\Delta A = -0.02\,\Delta t$ ([`core/agent.py`](../../../core/agent.py#L406)).
* **Permanent agency plasticity:** following an autonomy awakening (System 2), `elevate_dominance_permanently(boost=0.50)` shifts both $D_{\text{base}}$ (capped at `0.80`) and $D(t)$, durably reconfiguring the NPC's behavioral profile.
* **Classification into 9 discrete affective states (`_derive_label()`):** partitions $(A, P, D)$ space across three arousal bands ($A > 0.7$, $0.4 < A \le 0.7$, $A \le 0.4$) and the signs of $P$ and $D$ (ranging from *"Panic / Extreme alarm"* or *"Anger / Defensive aggression"* to *"Serenity / Artisan pride"*).

### 3.3. Narrative Potential Fields (`NarrativeFieldManager`)

To allow macroscopic world events (a fair, a runic gate unearthed in the quarry, a controversial bill, or a seasonal festival) to attract NPCs organically without scripting them to attend, [`core/narrative_attractors.py`](../../../core/narrative_attractors.py#L10-L166) implements **Narrative Potential Fields** (`3` initial static attractors + up to `10` dynamic attractors with expiration `expires_at_tick`). For each active attractor $\alpha$ with intensity $I_\alpha \in [0.2, 1.0]$ and thematic tags $T_\alpha$, subjective resonance on agent $i$ (whose lexical profile $B_i$ concatenates passions, dreams, core values, role, and name) is defined in [`evaluate_resonance()`](../../../core/narrative_attractors.py#L133-L166) as:

$$\text{rel}(i, \alpha) = \frac{\bigl|\{\tau \in T_\alpha : \tau \in B_i\}\bigr|}{\max\bigl(1,\, |T_\alpha|\bigr)}, \qquad \text{Res}(i, \alpha) = 0.55\,\text{rel}(i, \alpha) + 0.30\,I_\alpha + 0.15\,C_i$$

Only attractors exceeding the threshold $\text{Res}(i, \alpha) > 0.20$ enter the `INVESTIGATE_ATTRACTOR` utility competition, guaranteeing that an economic event draws merchants and innkeepers while an underground discovery attracts stonemasons, guards, and scholars.

---

## 4. Competitive Utility Planner (`UtilityGOAPPlanner`): Mathematical Formulation of the 9 Goals and Causal Phobic Aversion

### 4.1. Exact Formulation of the 9 Utility Functions

Inspired by Orkin's classical GOAP foundations [27] and Mark's Utility AI behavioral mathematics [28], [`UtilityGOAPPlanner.choose_action()`](../../../core/autonomy_engine.py#L155-L373) replaces binary decision trees with simultaneous maximization over a set $\mathcal{G} = \{g_1, \dots, g_9\}$ of nine competing goals:

$$g^*(i, t) = \arg\max_{g \in \mathcal{G}} \tilde{U}_g(i, t)$$

Let $w_{\text{rest}}, w_{\text{work}}, w_{\text{soc}}, w_{\text{hob}} \in \{0, 1\}$ denote the circadian window indicators (diurnal or nocturnal), $w_{\text{sev}} = \mathbb{I}[\text{clima} \in \{\text{tormenta}, \text{nieve}, \text{viento\_fuerte}\}]$ the severe-weather indicator, $u_{\text{aut}} \in \{0, 1\}$ the `autonomy_unlocked` state, $m_i$ the agent's Silver Coins (`silver_coins`), and $e_{\text{storm}} \in \{0, 1\}$ the presence in the bi-temporal store of a `leccion_experiencial*` lesson relating to storms or shelter. The **nine raw utilities** $U_g(i, t)$ implemented verbatim in [`core/autonomy_engine.py`](../../../core/autonomy_engine.py#L233-L346) are:

1. **Rest at home (`REST_AT_HOME`, L234–238):**
   $$U_{\text{rest}} = \min\Bigl(1.25,\; 0.78\,(1 - E) + (0.45\,w_{\text{rest}} + 0.04\,(1 - w_{\text{rest}})) + 0.10\,\mathbb{I}[A < 0.25]\Bigr)$$

2. **Trade and artisan production (`WORK_CRAFT`, L241–247):**
   $$P_{\text{econ}}(m_i) = \begin{cases} 0.35 & m_i < 15 \\ 0.15 & 15 \le m_i < 35 \\ 0.05 & m_i \ge 35 \end{cases}, \qquad U_{\text{work}} = \Bigl[(0.56\,w_{\text{work}} + 0.10\,(1 - w_{\text{work}})) + P_{\text{econ}}(m_i) + 0.14\,E\Bigr] \cdot \gamma_{\text{work}}$$
   where nocturnal exhaustion damping is $\gamma_{\text{work}} = 0.35$ if $w_{\text{rest}} = 1 \land E < 0.45$ (and `1.0` otherwise).

3. **Socialization and sustenance (`SOCIALIZE_LEISURE`, L250–257):**
   $$U_{\text{soc}} = \Bigl[0.50\,(1 - S_{\text{soc}}) + 0.45\,\max(0,\, 0.70 - N_{\text{sust}}) + (0.36\,w_{\text{soc}} + 0.06\,(1 - w_{\text{soc}}))\Bigr] \cdot (0.25\,w_{\text{rest}} + (1 - w_{\text{rest}}))$$

4. **Causal sheltering under storms (`SEEK_SHELTER`, L260–266):**
   $$U_{\text{shel}} = \begin{cases} 0.78 & \text{if } w_{\text{sev}} = 1 \land w_{\text{rest}} = 1 \\ 0.92 + 0.14\,e_{\text{storm}} & \text{if } w_{\text{sev}} = 1 \land w_{\text{rest}} = 0 \\ 0.02 & \text{if } w_{\text{sev}} = 0 \end{cases}$$
   Notice the **direct coupling with `ExpeL`/`Reflexion`**: an agent with no prior storm experience scores `0.920` during a daytime storm, but after suffering a weather setback and distilling its experiential rule, its utility rises to **`1.060`** (`+0.140`), prevailing even over extreme peaks of study (`1.013`) or HTN plans (`0.988`).

5. **Narrative attractor investigation (`INVESTIGATE_ATTRACTOR`, L269–286):**
   If a primary resonant attractor $\alpha^*$ with a valid room exists,
   $$U_{\text{attr}} = \bigl(0.52\,\text{Res}(i, \alpha^*) + 0.28\,C + 0.14\,A_{\text{aut}} + 0.28\,u_{\text{aut}}\bigr) \cdot \gamma_{\text{attr}}$$
   with $\gamma_{\text{attr}} = 0.40$ if $w_{\text{rest}} = 1 \land E < 0.35$ (and $U_{\text{attr}} = 0.04$ if no resonant attractor is present).

6. **Hierarchical plan step execution (`EXECUTE_HTN_STEP`, L289–303):**
   If the active plan has `status == "active"` and an atomic action with a valid destination,
   $$U_{\text{htn}} = \bigl((0.78\,u_{\text{aut}} + 0.56\,(1 - u_{\text{aut}})) + 0.14\,C + 0.12\,U_{\text{act}}\bigr) \cdot \gamma_{\text{htn}}$$
   where $\gamma_{\text{htn}} = 0.35$ if $w_{\text{rest}} = 1 \lor E < 0.28 \lor w_{\text{sev}} = 1$.

7. **Personal hobby practice (`PURSUE_HOBBY`, L306–314):**
   $$U_{\text{hob}} = \bigl(0.72\,R_{\text{rec}} + (0.24\,w_{\text{hob}} + 0.04\,(1 - w_{\text{hob}})) + 0.15\,\mathbb{I}[P < 0.10]\bigr) \cdot \gamma_{\text{hob}}$$
   with $\gamma_{\text{hob}} = 0.25$ if $w_{\text{rest}} = 1 \lor w_{\text{sev}} = 1 \lor E < 0.25$. The term $+0.15\,\mathbb{I}[P < 0.10]$ implements **hedonic self-regulation**: a downcast NPC actively seeks out their hobby (playing the lute, botany, fishing, woodcarving) to lift their mood.

8. **Pursuit of life aspirations (`PURSUE_ASPIRATION`, L317–325):**
   $$U_{\text{asp}} = \bigl(0.68\,U_{\text{act}} + 0.18\,A_{\text{aut}} + 0.18\,u_{\text{aut}}\bigr) \cdot \gamma_{\text{asp}}$$
   with $\gamma_{\text{asp}} = 0.28$ if $w_{\text{rest}} = 1 \lor E < 0.30 \lor w_{\text{sev}} = 1$.

9. **Self-directed treatise study (`STUDY_SELF_DIRECTED`, L328–346):**
   If `select_book_for_npc()` finds an unread treatise with strict thematic affinity (`score > 0`),
   $$U_{\text{study}} = \bigl(0.72\,H_{\text{ep}} + 0.24\,C + 0.12\,u_{\text{aut}}\bigr) \cdot \gamma_{\text{study}}$$
   with $\gamma_{\text{study}} = 0.25$ if $w_{\text{rest}} = 1 \lor E < 0.30 \lor w_{\text{sev}} = 1$ (and `0.000` if no relevant unread treatises remain).

Additionally, thematic destination resolution for hobbies (`HOBBY_SPOT_KEYWORDS`, 6 semantic families) and aspirations (`resolve_aspiration_location()`, 3 axes: freedom/exploration, knowledge/mystery, and community/justice) is accelerated via bounded class-level caches (`_hobby_loc_cache`, `_aspiration_loc_cache`, `_MAX_LOC_CACHE = 4096`) that eliminate repetitive string scans on every tick.

### 4.2. Continuous Phobic Penalty and Causal Goal Inversion

Before executing $\arg\max$, [`compute_phobia_penalty()`](../../../core/autonomy_engine.py#L118-L153) semantically expands each candidate destination across four environmental families (e.g., `volcan/forja/horno` $\mapsto$ `fuego incendio calor lava`; `mina/socavon/caverna` $\mapsto$ `derrumbe oscuridad encierro claustrofobia`; `montana/mirador/atalaya` $\mapsto$ `alturas abismo caida tormenta`; `lago/pantano/isla/puerto` $\mapsto$ `agua ahogamiento niebla naufragio`) and subtracts the maximum triggered phobic penalty from every non-essential goal ($g \notin \{\text{REST\_AT\_HOME}, \text{SEEK\_SHELTER}\}$):

$$\tilde{U}_g(i, t) = \max\Bigl(0.01,\; U_g(i, t) - \max_{\phi \in \Phi_i,\, \text{match}(\phi, \text{loc}_g, \text{clima})} 0.45\,I_\phi\Bigr)$$

**Figure 3** integrates the exact live evaluation of the `7 scenarios × 9 goals` heatmap on `Valia` together with the quantitative ranking of the `7` phobic archetypes and our causal experiment on goal and destination inversion.

![GOAP 9-goal by 7-scenario utility matrix and causal phobic aversion experiment](images/art04_fig03_matriz_utilidad_9_metas_y_fobias.svg)

*Figure 3. Panel A: exact `UtilityGOAPPlanner` utility matrix of the 9 competing goals across 7 canonical states of `Valia` (highlighting the `0.920 → 1.060` jump via `ExpeL` reinforcement under storm conditions). Panel B: causal `−0.45 · I` penalty across the 7 catalog phobic archetypes. Panel C: ceteris paribus experiment with and without phobia on `Garret`, `Bruno`, and `Sira`.*

The three experimental cases in Panel C of **Figure 3** illustrate the superiority of modeling fear as a **continuous term in utility space** rather than a rigid boolean prohibition:
* **`Garret` (Stonemason, claustrophobia $I = 0.78$, penalty `−0.351`):** at `17:00 h` with moderate recreation need (`0.68`), without his phobia he would head to `mina_socavon_norte` (`WORK_CRAFT = 0.819`); once his real phobia is active, the mine's utility plummets to **`0.468`** and the planner **causally inverts both goal and destination**, diverting him to `taller_carpinteria_valle` (`PURSUE_HOBBY`).
* **`Bruno` (Master Baker, fire panic $I = 0.72$, penalty `−0.324`):** if his trade were relocated to `gran_fundicion_volcan`, his work utility drops from `0.822 → 0.498`, triggering an immediate causal diversion to `santuario_arbol_antiguo` (`PURSUE_HOBBY`, his wild-botany hobby).
* **`Sira` (Fisherwoman, shipwreck/fog aversion $I = 0.74$, penalty `−0.333`):** at `lago_muelle` under `niebla` (fog) at `10:00 h` (mid-workday, outside her recreational window), her utility drops sharply (`0.819 → 0.486`), yet in the absence of sufficiently compelling morning alternatives she **persists with visible tension to earn her livelihood**—a degree of psychological realism impossible under hard rules of the form `if phobia: forbid()`.

---

## 5. Hierarchical Task Planning (`HTN`), *Voyager*-Style Auto-Curriculum, and Reflective Failure Recovery

While `UtilityGOAPPlanner` solves tactical tick-by-tick choice, multi-step life projects (such as consolidating a guild network, investigating rumors, or preserving a traditional craft) require structured continuity across multiple rooms. Grounded in Nau et al.'s formal *SHOP2* hierarchical task network theory [29] and *Voyager*'s open-ended auto-curriculum loop [4], [`core/planner.py`](../../../core/planner.py#L11-L229) implements a three-level hierarchy: `HierarchicalPlan` $\rightarrow$ `Milestone` $\rightarrow$ `AtomicAction` (`physical_use`, `talk`, `move`, `observe`, `acquire`, `prepare`).

### 5.1. Organic Generation, Anti-Loop Cooldown, and Lifecycle

In [`AutonomousSimulationEngine._determine_target_location()`](../../../core/autonomous_simulation.py#L198-L217), a hydrated agent automatically spawns an executable plan whenever it lacks an active one and satisfies either of two conditions: having awakened its autonomy (`autonomy_unlocked == True`) or reaching a high self-actualization threshold ($U_{\text{act}} \ge 0.68$). `AutoCurriculum.generate_plan_from_existential_dream()` instantiates three plan archetypes tailored to the character's role and real existential longing (*Autonomous Purpose* / `Propósito Autónomo`, *Artisan Heritage* / `Patrimonio Artesanal`, and *Life Goal* / `Meta Vital`), always anchored to valid map rooms (`workplace_id`, `leisure_spot_id`, `plaza_valle`, `academia_gramatica`).

A critical engineering lesson uncovered during our multi-week simulations was the **infinite HTN loop syndrome**: without a refractory period, an agent would finish its plan in 24 hours and immediately regenerate the exact same plan the very next day, artificially inflating memories and statistics. Aethelgard v40 introduces a **longitudinal cooldown of `480` ticks (`5` full days)** tracked via `_last_htn_completed_tick` ([`autonomous_simulation.py`](../../../core/autonomous_simulation.py#L203-L206)). As confirmed in the continuous `30`-day simulation (Section 8), `Valia` completes exactly **`6` HTN plans in `30` days** ($30 / 5 = 6$), eliminating all cyclic drift.

### 5.2. Reflective Adaptation Upon Failure (`on_task_failure()`)

When an `AtomicAction` fails during execution due to a physical, weather, or economic obstacle, `DualSystemNPC.handle_task_failure()` ([`core/agent.py`](../../../core/agent.py#L359-L370)) delegates to [`AutoCurriculum.on_task_failure()`](../../../core/planner.py#L188-L229), performing four atomic transformations:
1. Logs the failure in `failure_history` (sliding window bounded to the last `100` incidents).
2. Records a high-salience negative episodic memory (`importance = 0.88`, `valence = −0.35`, `provenance = "direct_experience"`) inside the agent's cortex.
3. Resets `failed_action.failed = False` to preserve the original goal rather than abandoning it.
4. **Inserts at index `0`** of the active milestone (`cur_ms.actions.insert(0, correction_action)`) a new atomic action `corr_{id}_{n}` of type `"prepare"` specifically aimed at resolving the root cause of the blockage before retrying the failed step.

**Diagram 2** formalizes the complete state machine of the HTN lifecycle and its failure recovery:

```mermaid
stateDiagram-v2
    [*] --> Idle: No active plan
    Idle --> Active: autonomy_unlocked or self_actualization >= 0.68\n(and delta_tick >= 480 since last plan)
    Active --> ExecutingAction: UtilityGOAP selects EXECUTE_HTN_STEP
    ExecutingAction --> MilestoneCheck: complete_current_action() OK\n(+0.40 actualization, +0.20 P, +0.15 D)
    ExecutingAction --> AdaptingFailure: Physical / weather / stock obstacle\non_task_failure(act, reason)
    AdaptingFailure --> Active: Records memory (imp=0.88)\nInserts corr_* at cur_ms.actions[0]\nResets act.failed = False
    MilestoneCheck --> Active: Actions or milestones remaining
    MilestoneCheck --> Completed: All milestones completed\ncompleted_goals_count += 1
    Completed --> Cooldown480: Records _last_htn_completed_tick = cur_tick
    Cooldown480 --> Idle: 480 ticks (5 days) elapsed
```

*Diagram 2. State machine of `AutoCurriculum` and `HierarchicalPlan` in [`core/planner.py`](../../../core/planner.py#L46-L229), including dynamic corrective subtask injection and the 5-day longitudinal cooldown.*

In the live trace executed on **`Bruno`** (*Artisan Heritage: Pass down his century-old sourdough starter*, Panel A of **Figure 4**), action `act_p1` (*Check sourdough starter & oven in `tahona_mostrador`*) succeeds; upon injecting the obstacle *"Road blocked by storm on the Highlands pass"* into `act_p2`, the planner automatically injects `corr_act_p2_1`, the agent resolves the mitigation step first, retries `act_p2` at `plaza_valle`, closes milestone `ms_pan_1`, and advances to `ms_pan_2` (`act_p3` at `taberna_el_roble` and `act_p4` at `tahona_mostrador`). In the formal `HTN_Curriculum_Adaptation` benchmark, all **`5/5` injected obstacles (`100%`)** recover deterministically.

---

## 6. Non-Parametric Experiential Learning (`ExpeL` and `Reflexion`) and Its Feedback Loop

Updating an LLM's weights via *fine-tuning* for every individual experience of each of the `205` NPCs is impractical in cost, memory, and catastrophic interference. Instead, Aethelgard v40 adopts the **non-parametric experiential learning** paradigm pioneered by *Reflexion* (Shinn et al., NeurIPS 2023 [6]) and *ExpeL* (Zhao et al., AAAI 2024 [5]), implemented in [`core/experiential_learning.py`](../../../core/experiential_learning.py#L16-L217).

### 6.1. Two Complementary Regimes: Failure (`Reflexion`) vs. Accumulated Practice (`ExpeL`)

Whenever an agent performs its craft (`WORK_CRAFT`), encounters a weather closure en route, or completes an artisan production batch, `ExperientialLearningEngine.record_experience()` logs the episodic trajectory in the cortex and branches into two differentiated pathways:

1. **`Reflexion` branch (when `outcome_success == False`, L92–132):**
   * **Anti-ONNX-explosion guard (`96`-tick = `24 h` per-domain cooldown):** if a storm or shortage persists across several consecutive ticks, `is_repeat_failure = (current_tick - last_ref_tick) < 96` avoids recomputing neural embeddings and duplicating reflections (`lazy_embed=True`, returning `reflexion_cooldown_skipped`), restricting the update to `inject_surprise(0.30)`.
   * **Structured distillation:** if the local Dual Router is online, it dispatches the `expel_reflection` task to the fast model (`lfm3-1.7b`, `max_tokens = 110`, JSON `{"lesson": "..."}`); in deterministic mode or upon network failure, it synthesizes a contextualized causal rule across four categories (storm/shelter, shortage/insolvency, technique/treatise, or general preparation).
   * **Coupling to the desire engine:** triggers `inject_surprise(0.55)` and boosts **`epistemic_hunger += 0.28`**, transforming a practical setback into genuine motivation to study.

2. **`ExpeL` branch (when `outcome_success == True`, L134–173):**
   * **$O(1)$ per-domain trajectory counter:** `_exp_success_counts[domain]` avoids scanning `cortex.items` on every tick.
   * **Spaced milestones `(2, 5, 10, 20)` sessions:** distills a practical mastery *insight* only at those logarithmic thresholds, preventing repetitive self-praise from flooding episodic memory after every shift.
   * **Strictly targeted mastery increment (`+0.04`):** rather than boosting all of an NPC's skills indiscriminately, it resolves the practiced skill by exact `skill_id` (or maximal lexical overlap of tokens $>3$ characters between the activity and `name/category/produced_item_name`), updating solely `target_sk.mastery_level = min(1.0, m + 0.04)`.

3. **Consolidation across 3 memory structures with zero protected-landmark leaks (L174–210):**
   * Asserts the rule as a bi-temporal fact `leccion_experiencial:<domain>` with `confidence = 0.92` (queried by `UtilityGOAPPlanner` on every tick to activate the `+0.14` `SEEK_SHELTER` bonus).
   * **Single `protected_landmark` rotation per domain:** unprotects older `ExpeL` reflections from the same domain before marking the new one with `protected_landmark = True`, ensuring nocturnal pruning can retire obsolete versions without ever forgetting the active rule.
   * Rewrites the `<scratchpad>` block in `CoreMemory` with the newly distilled lesson so it is immediately available in the character's next dialogue.

**Figure 4** jointly displays `Bruno`'s real HTN recovery trace, the `ExpeL`/`Reflexion` rule architecture, and the quantitative linguistic quality contrast measured in the paired `90`-day simulation (**Run 2**, Article 03).

![Bruno HTN recovery trace, ExpeL/Reflexion loop, and 90-day Run 2 comparison](images/art04_fig04_htn_recuperacion_y_expel_reflexion.svg)

*Figure 4. Panel A: real execution and reflective adaptation tree for `Bruno` (`HTN_Curriculum_Adaptation = 5/5 PASS`). Panel B: cooldown mechanics, spaced milestones, and verbatim quote generated by `lfm3-1.7b` on Day 30 of Run 2 (`7.65 s`). Panel C: impact of the Local Dual Router versus heuristic fallback on lexical richness (`TTR`) and inter-episode diversity (*Jaccard distance*) of `Dreaming` and `ExpeL` across `90` days.*

As quantified in Panel C of **Figure 4** (drawn from [`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`](../../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json)), deterministic rules preserve `100%` of operational causality (`SEEK_SHELTER 0.920 → 1.060`, `TTR = 0.596`, `Jaccard = 0.776`), whereas enabling the Local Dual Router (`gemma-4-e2b` for `Dreaming` + `lfm3-1.7b` for `ExpeL`) raises `ExpeL` to `TTR = 0.713` (`1.20×`) and `Jaccard = 0.895` (`1.15×`), and radically transforms nocturnal `Dreaming` synthesis by multiplying its lexical richness **`4.26×`** (`0.122 → 0.521`) and inter-night diversity **`44.2×`** (`0.019 → 0.839`). **Table 2b** illustrates this qualitative leap with real verbatim outputs from the paired 90-day run (translated into English from the Spanish simulation logs):

| Subsystem & Day | Deterministic Engine (No LLM · `0 tok`) | Local Dual Router (`Gemma 4 E2B` + `LFM3 1.7B`) |
|---|---|---|
| **ExpeL / Reflexion (Day 30)** | *"Reserve a margin of Silver Coins and restock critical supplies before starting Management of El Roble Tavern."* | *"Always check for dry firewood before lighting the fire to avoid interruptions in the hearth stove."* (`lfm3-1.7b`, `7.65 s`) |
| **Nocturnal Dreaming (Day 15)** | *"Nocturnal consolidation (T-1510) about Adventurer, Bruno, Malcor: after 5 relevant experiences (...), these episodes invite attentive observation."* | *"The interaction with Malcor reinforced the need to set firm boundaries regarding transactions, while conversations with Bruno and personal purpose point toward an active pursuit of knowledge and a desire to create a safe space."* (`gemma-4-e2b`, `14.54 s`) |
| **Nocturnal Dreaming (Day 45)** | Recurring structural template (`Jaccard = 0.019` across consecutive nights) | *"Persistence in artisan mastery (stew, forging) connects with the search for peace and calm, reflected in references to herbs and rituals."* (`gemma-4-e2b`, `11.50 s`, `Jaccard = 0.839`) |

---

## 7. Closed Epistemic–Economic Loop: Self-Directed Study, 4-Layer Ingestion, and Anti-Inflation Mastery

One of the hardest challenges in living-world simulators is closing the gap between **what an agent learns** and **what physically changes in the world's economy**. In many LLM-based systems, an NPC can "read a book" and discuss its contents in chat, yet its inventory, craft repertoire, and market prices remain untouched. Aethelgard v40 closes this loop completely by coupling five modules (`world_books.py`, `knowledge_ingestion.py`, `skill_library.py`, `emergent_economy.py`, and `resource_market.py`).

### 7.1. Catalog of Physical Treatises and Strict Thematic Specialization

[`core/world_books.py`](../../../core/world_books.py#L22-L163) places **`8` technical and philosophical treatises** inside three real buildings in the world (`academia_gramatica`, `observatorio_astral_bosque`, and `templo_del_alba`), summarized in **Table 3**:

| `book_id` | Treatise Title | Author | Category | Physical Location | Derived Product / Skill |
|---|---|---|---|---|---|
| `book_alta_cocina` | *Compendium of Haute Cuisine of Aethelgard* | Master Gaston of Sylvia | `cocina` | `academia_gramatica` | *Spiced Forest Venison Stew* |
| `book_masa_madre` | *Treatise on Sourdough Starters and Rye Loaves* | Master Helga of Oakhaven | `panaderia` | `academia_gramatica` | *Spiced Rye and Honey Loaf* |
| `book_forja_templada` | *Manual of Tempered Steel and Fine Forging* | Master Borin of Peña Gris | `forja` | `academia_gramatica` | *Tempered Steel Knife Forging* |
| `book_alquimia_lirios` | *Applied Herbology of Mirror Lake* | Scholar Fiona Lindqvist | `alquimia` | `observatorio_astral_bosque` | *Mirror Lake Lily Restorative Elixir* |
| `book_cerveza_abadia` | *The Art of Roasted Malt and Abbey Ales* | Brother Herminio of El Roble | `cocina` | `academia_gramatica` | *Roasted Malt and Juniper Dark Ale* |
| `book_carpinteria_noble` | *Treatise on Cabinetmaking and Oak Carving* | Master Lucas of Sombraverde | `carpinteria` | `academia_gramatica` | *Sealed Carved Oak Chest* |
| `book_comercio_justo` | *Code of Weights, Contracts, and Honest Trade* | Guild Chamber of Bahiagris | `leyes` | `academia_gramatica` | *Contract Audit and Guild Scales* |
| `book_filosofia_voluntad` | *Meditations on Will and Living Memory* | Master Aldous of the Valley | `filosofia` | `templo_del_alba` | Principles of reflection and community |

To prevent absurd drifts (e.g., a cook studying a forging manual or a baker studying cabinetmaking), [`select_book_for_npc()`](../../../core/world_books.py#L133-L163) enforces **strict positive affinity (`score > 0`)**: every match between `book.role_keywords` and the composite profile `{role} {hobby} {dreams_text}` adds `+2` points, whereas cross-cutting treatises (`filosofia`, `leyes`) contribute only `+1` point when explicit interests in reading, justice, or trade are present (verified in Benchmark `#13`: `book_specialization_strict = True`).

### 7.2. From Reading to Market and Autonomous Production

**Diagram 3** traces the complete sequence from the internal epistemic drive to a zero-token commercial transaction with the player:

```mermaid
sequenceDiagram
    autonumber
    participant D as HomeostaticDrive (Tressa)
    participant G as UtilityGOAPPlanner
    participant S as AutonomousSimulationEngine
    participant K as KnowledgeIngestionEngine (4 Layers)
    participant M as CityResourceMarket
    participant F as FastDecisionGate (0 tok)
    participant N as SleepTimeDreamingEngine

    D->>G: epistemic_hunger=0.98, curiosity=0.88
    G-->>S: WINNER = STUDY_SELF_DIRECTED (1.013) -> academia_gramatica
    S->>S: Physical travel to the Valley Academy & Classroom
    S->>K: ingest_treatise_and_update_offer("Compendium of Haute Cuisine")
    K->>K: Layer 1: BiTemporal FACTS + EntityGraph<br/>Layer 2: ExecutableSkill (mastery=0.300)<br/>Layer 3: archival_documents[doc_coc_*]<br/>Layer 4: CoreMemory <skills>/<active_task>
    K->>M: register_artisan_product(base=6.0 MP, stock=4.0, producer=Tressa)
    S->>D: satisfy_epistemic(-0.65) -> 0.375, PAD(+0.28 P, +0.15 D)
    Note over F,M: The player asks "what are you selling today?" and buys 2 units
    F-->>M: QUERY_COMMERCIAL_OFFER (0 tokens, <0.2 ms) + execute_player_trade
    M-->>S: stock drops to 2.0 units (< threshold 6.0) + credits net silver to Tressa
    S->>M: EmergentEconomyEngine.execute_npc_autonomous_production(+2 units -> 4.0)
    S->>K: skill.execute_procedural_task() + ExpeL milestones (2, 5, 10)
    Note over N: At nightfall in her residence
    N->>K: Synaptic consolidation (+0.08 if practiced, 0.00 if unpracticed)
```

*Diagram 3. End-to-end causal sequence turning an internal learning drive into real capital, dynamic supply in `CityResourceMarket`, and procedural specialization consolidated during sleep.*

### 7.3. 12-Day Empirical Experiment and Proof of the Anti-Inflation Guard

To quantitatively verify both economic yield and procedural learning discipline, we conducted a controlled **`12`-day experiment on `Tressa`**:
1. Driven by `epistemic_hunger = 0.98`, `Tressa` selects `STUDY_SELF_DIRECTED`, travels to `academia_gramatica`, reads *Compendium of Haute Cuisine of Aethelgard* (reducing her epistemic hunger to `0.375`), compiles `skill_estofado_especiado_de_ci` (`mastery = 0.300`), and registers `artesania_estofado_especiado_de_ciervo_del_bos` in `CityResourceMarket` at `6.0 MP` (`stock = 4.0`).
2. As an **experimental control**, we also provide her with the treatise *The Art of Roasted Malt and Abbey Ales* (*Roasted Malt and Juniper Dark Ale*, likewise starting at `mastery = 0.300` and `stock = 4.0`).
3. Over the following `12` days, the market demands exclusively *Venison Stew* (`2` units/day), triggering autonomous restocking (`execute_npc_autonomous_production()`), `ExpeL` sessions, and nocturnal `Dreaming` cycles; in contrast, *Dark Ale* receives only a single initial batch on Day 1 (rising from `4.0 → 6.0` units, hitting the supply ceiling of `6.0` in [`core/emergent_economy.py`](../../../core/emergent_economy.py#L175)) and is **never demanded or practiced again** across the remaining `11` days.

The mastery progression equation combines three verifiable contributions: direct physical practice with diminishing returns ([`memory/skill_library.py`](../../../memory/skill_library.py#L88-L89)), `ExpeL` milestones ([`core/experiential_learning.py`](../../../core/experiential_learning.py#L172)), and nocturnal synaptic rehearsal conditioned on actual practice ([`memory/dreaming.py`](../../../memory/dreaming.py#L247-L256)):

$$m_{t+1} = \min\Bigl(1.0,\; m_t + 0.05\,(1 - m_t)\,\mathbb{I}[\text{batch}] + 0.04\,\mathbb{I}[n_p \in \{2,5,10,20\}] + \Delta_{\text{sleep}}\Bigr)$$

$$\Delta_{\text{sleep}} = \begin{cases} 0.08 & \text{if } m < 0.98 \land n_p > n_{\text{last\_sleep}} \\ 0.05 & \text{if } m \le 0.45 \land n_{\text{last\_sleep}} = -1 \text{ (initial study)} \\ 0.00 & \text{otherwise (anti-inflation guard)} \end{cases}$$

**Figure 5** shows the exact evolution of both mastery curves and `Tressa`'s net capital.

![Closed loop from self-directed treatise study to live market and mastery curve with anti-inflation guard](images/art04_fig05_bucle_estudio_tratado_mercado_maestria.svg)

*Figure 5. Top strip: 6-step causal pipeline verified on `Tressa`. Panel A: real 12-day progression of the practiced skill (`0.300 → 1.000`, with `ExpeL` jumps on Days 2, 5, and 10) versus the unrequested control (*Dark Ale*, flat at `0.415` from Day 1 through Day 12). Panel B: `Tressa`'s capital accumulation (`25.0 → 194.32 MP`, `7.77×`) while keeping stock steady at `4.0` units.*

The data confirm two critical invariants: (1) the demanded skill progresses smoothly and believably (`0.300 → 0.415 → 0.564 [ExpeL #2] → 0.666 → 0.763 → 0.895 [ExpeL #5] → 0.980 → 0.981..0.983 → 1.000 [ExpeL #10]`), generating **`+169.32 MP`** net for `Tressa`; and (2) the unrequested skill remains **strictly frozen at `0.415`** across **`11` consecutive nights of sleep**, eliminating the classic simulator pathology in which NPCs become grandmasters simply by sleeping without ever practicing their craft.

---

## 8. Sleep-Time Compute and Nocturnal Synaptic Consolidation (`SleepTimeDreamingEngine`)

In the biological brain, sleep is not an idle state but a window for hippocampo–neocortical consolidation and synaptic pruning. Directly inspired by *Letta*'s *Sleep-Time Compute & Dreaming* paradigm [16], *Mem0*'s consolidation and pruning lifecycle [22], *Supermemory*'s brain-inspired architecture [18], *MemoryLayer*'s adaptive decay [34], and the Ebbinghaus forgetting curve [31], [`SleepTimeDreamingEngine.execute_sleep_dreaming_cycle()`](../../../memory/dreaming.py#L36-L304) triggers automatically once per simulated day when a hydrated agent rests at home within its circadian sleep window (`23:00–05:59` diurnal, `06:00–13:59` nocturnal; [`autonomous_simulation.py`](../../../core/autonomous_simulation.py#L831-L874)).

### 8.1. The Five Phases of Nocturnal Consolidation

1. **Phase 1 — Multi-Stage Ebbinghaus Pruning, Timestamp-Free Deduplication, and Physiological Caps (L55–145):**
   Active items are sorted from newest to oldest (`(tick, importance)` descending) so that the freshest instance of recurring routines is always preserved. `BACKGROUND`, `FACT`, `SKILL` items, and any memory flagged `protected_landmark = True` (gratitude, fraud, treatise offer, active per-domain `ExpeL` lesson) are **immune to pruning**. Unprotected episodes and dialogues pass through a cascading filter:
   * **Immediate noise pruning:** $\text{imp} < 0.30 \implies \text{deactivate}$.
   * **Medium-term decay ($>2$ days = `192` ticks):** $\Delta t > 192 \land \text{imp} < 0.68 \implies \text{deactivate}$.
   * **Long-term decay ($>7$ days = `672` ticks):** $\Delta t > 672 \land \text{imp} < 0.75 \implies \text{deactivate}$.
   * **Normalized deduplication (`_dedup_fingerprint()`, L29–33):** strips timestamps `(T-XXXX)` and `[TAG T-XXXX]` via regular expression before comparing the first `75` normalized characters, preventing identical routines from different days from saturating the cortex.
   * **Strict physiological caps (`L24–26`, `L109–144`):**
     * `MAX_ACTIVE_EPISODIC = 110`: if exceeded, retains only the `110` items with highest **Ebbinghaus retention strength**:
       $$R_{\text{Ebb}}(m, t) = \text{importance}(m) \cdot \exp\!\left(-\frac{\max(0,\, t - \text{tick}(m))}{288}\right)$$
       where the characteristic time constant $\tau = 288$ ticks equals exactly **`3` simulated days**.
     * `MAX_ACTIVE_REFLECTIONS = 14`: preserves the `14` most recent/salient unprotected reflections.
     * `MAX_INACTIVE_ARCHIVE = 120`: physically evicts excess oldest inactive items from `cortex.items` and `_bm25_tokens_cache` and **cleans dangling A-MEM links** (`linked_memory_ids`) [20], guaranteeing $O(1)$ memory and SQLite storage complexity over horizons of months or years.

2. **Phase 2 — Inductive Reflective Synthesis (Nocturnal System 2, L146–210):**
   Selects up to `5` newly salient experiences ($\text{imp} \ge 0.60$, `tick > _last_sleep_tick`) and synthesizes an integrative reflection (`importance = 0.88`) using `gemma-4-e2b` (`task_type="dreaming"`, `max_tokens = 220`) when the local LLM is online, or via deterministic thematic grouping of entities and average valence when offline (`grounded_thematic_dreaming`).

3. **Phase 3 — Bounded `CoreMemory` Update (L212–240):**
   Updates the `<human>` block by **replacing solely the previous `- Consolidación T-...` line** (preventing unbounded linear growth of `<human>` over weeks) and rewrites `<scratchpad>` with the current nocturnal synthesis [17].

4. **Phase 3.5 — Anti-Inflation Synaptic Skill Rehearsal (L242–273):**
   Consolidates strictly those skills newly studied or practiced since the previous sleep cycle (`_last_consolidated_practices`, see Section 7.3).

5. **Phases 4 & 5 — Bi-Temporal Reconciliation and Homeostatic/Affective Restoration (L275–290):**
   Recounts valid bi-temporal facts, resets $E \leftarrow 1.0$, $\Sigma \leftarrow 0.0$, reduces curiosity by `−0.20` (with floor `0.20`), and damps PAD space back toward baseline:
   $$P_{\text{post}} = 0.75\,P_{\text{pre}} + 0.25\,P_{\text{base}}, \qquad A_{\text{post}} = A_{\text{base}}$$
   By deliberate realistic design, **Dominance ($D$)** does not auto-reset during sleep: severe trauma or an autonomy awakening leaves a lasting structural imprint on the character's sense of agency.

### 8.2. 30-Day Longitudinal Evidence (`2,880` Ticks) and Benchmark `#5`

To stress-test `SleepTimeDreamingEngine` under realistic conditions, we ran **two complementary experiments**: (a) a continuous **`30`-day simulation (`2,880` ticks, `seed=42`)** with `Valia`, `Bruno`, `Tressa`, and `Julian` hydrated, a Day 1 gratitude landmark injected (*"Helped repair the roof of El Roble Inn after the great blizzard"*), and RAM profiled via `tracemalloc`; and (b) **Benchmark `#5` (`Personality_Stress_Drift_And_Sleep_Recovery`)**, applying `20` consecutive adversarial stimuli without reset on `Bruno` followed by a single nocturnal cycle. **Figure 6** synthesizes both results.

![30-day Dreaming nocturnal consolidation and Benchmark #5 PAD recovery](images/art04_fig06_dreaming_ebbinghaus_30_dias_y_deriva_pad.svg)

*Figure 6. Panel A: daily evolution of `Valia`'s memory stores over 30 days (`27` sleep cycles), demonstrating strict adherence to the physiological caps `MAX_ACTIVE_EPISODIC = 110` (`79` on Day 30), `MAX_ACTIVE_REFLECTIONS = 14` (`16` including 2 protected ExpeL landmarks), and `MAX_INACTIVE_ARCHIVE = 120` (flat at `120` from Day 5 through Day 30), with `7/7` (`100%`) Top-3 RRF retention of the Day 1 landmark. Panel B: cumulative removal of `1,082` memories (`868` deduplicated + `214` pruned) and RAM footprint (`2.01 → 14.98 MB`). Panel C: exact Benchmark `#5` trajectory on `Bruno` (`20` stress steps + sleep at step `S`).*

**Table 4** details the exact checkpoints of the `30`-day longitudinal series:

| Day | Tick | Active episodics ($\le 110$) | Active reflections | Protected landmarks | Inactive archive ($\le 120$) | Cumul. deduped | Cumul. pruned | HTN plans | Day 1 landmark Top-3 RRF | `tracemalloc` RAM (MB) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| **1** | `96` | `22` | `3` | `5` | `24` | `24` | `0` | `1` | ✅ `True` | `2.01` |
| **3** | `288` | `32` | `8` | `5` | `115` | `102` | `13` | `1` | — | `3.36` |
| **5** | `480` | `30` | `11` | `6` | **`120`** | `183` | `27` | `1` | ✅ `True` | `4.60` |
| **10** | `960` | `35` | **`16`** | `6` | **`120`** | `407` | `59` | `2` | ✅ `True` | `7.05` |
| **15** | `1,440` | `43` | **`16`** | `8` | **`120`** | `620` | `100` | `4` | ✅ `True` | `10.01` |
| **20** | `1,920` | `66` | **`16`** | `10` | **`120`** | `701` | `138` | `5` | ✅ `True` | `11.47` |
| **25** | `2,400` | `51` | **`16`** | `11` | **`120`** | `799` | `181` | `5` | ✅ `True` | `13.23` |
| **30** | `2,880` | **`79`** | **`16`** | `12` | **`120`** | **`868`** | **`214`** | **`6`** | ✅ **`True` (`7/7`)** | **`14.98`** |

In **Benchmark `#5`** (Panel C of **Figure 6**), cumulative exposure to `20` stressful stimuli (armed bandit, barn fire, unjust guild accusation) pushes `Bruno` from his baseline $(P=+0.35, A=0.40, D=+0.50)$ to the extreme $(P=-1.00, A=1.00, D=-1.00)$ with a Euclidean drift $\|\Delta(P,D)\| = \mathbf{2.0180}$. A single nocturnal cycle of `SleepTimeDreamingEngine` cuts the drift by **`−10.3%`** (`2.0180 → 1.8095`), fully restores `Arousal` to baseline (`1.000 → 0.400`, `−60%`), recovers `25%` of `Pleasure` (`−1.000 → −0.662`), and keeps the core `<persona>` block **100% immutable** (`PASS`).

---

## 9. Scalability to 205 NPCs: `CognitiveLODManager` (Tiers 1–3), BFS Weather Closures, and Lossless Memoization

### 9.1. Three-Level Topological Stratification (`CogLOD`)

Inspired by Level of Detail techniques in 3D graphics engines and multi-agent architectures such as *GARP* [11], *Project Sid* [9], and *Lyfe Agents* [12], [`CognitiveLODManager`](../../../core/cog_lod.py#L22-L115) dynamically assigns each of the `205` inhabitants a virtual cognitive distance based on the topology of the `20` biomes in [`SpatialTopologyNetwork`](../../../core/spatial_topology.py#L36-L160) ([`autonomy_engine.py`](../../../core/autonomy_engine.py#L376-L385)):

$$d_{\text{cog}}(i, p) = \begin{cases} 5.0\text{ m} & \text{if } \text{loc}(i) = \text{loc}(p) \quad (\text{same room} \Rightarrow \textbf{Tier 1}) \\ 22.0\text{ m} & \text{if } \text{biome}(i) = \text{biome}(p) \quad (\text{same biome} \Rightarrow \textbf{Tier 1}) \\ 65.0\text{ m} & \text{if } \text{biome}(i) \in \mathcal{N}_{\text{adj}}(\text{biome}(p)) \quad (\text{adjacent biome} \Rightarrow \textbf{Tier 2}) \\ 180.0\text{ m} & \text{rest of the map} \quad (\text{realm background} \Rightarrow \textbf{Tier 3}) \end{cases}$$

**Table 5** compares cognitive capabilities, update cadence, and economic policy across the three tiers:

| Property | Tier 1 (`Foco_Activo_Inmersivo`) | Tier 2 (`Proximidad_Barrio`) | Tier 3 (`Fondo_Estadistico_Distrito`) |
|---|---|---|---|
| **Topological range** | `≤ 30 m` (same room or focal biome) | `30–100 m` (adjacent biomes) | `> 100 m` (remaining 20 biomes) |
| **GOAP frequency in simulation** | Every tick (`1/1`) | Every tick (`1/1`) | **Every `4` ticks (`1/4` → `−75%` evals)** |
| **Non-urgent travel probability** | `0.65` (urgent = `1.00`) | `0.40` (urgent = `1.00`) | `0.40` (urgent = `1.00`) |
| **Recursive ToM / Acoustics / Atomic HTN** | ✅ Enabled | ❌ Saved | ❌ Saved |
| **`NPC↔NPC` dialogue with local LLM** | ✅ Permitted if both are Tier 1 | ❌ Emergent heuristic engine | ❌ Emergent heuristic engine |
| **Homeostasis & economy (hydrated agents)** | `agent.tick_time(1)` + real production | `agent.tick_time(1)` + real production | `simulate_background_tick()` $O(1)$ (`0.06–0.14 MP/tick`) |
| **Fiscal sink & daily upkeep** | `2.4–3.2 MP/day` + tithe $0.04\max(0, m - 95)$ | `2.4–3.2 MP/day` + progressive tithe | `2.4–3.2 MP/day` + progressive tithe |

### 9.2. Lossless Memoization (`_unhydrated_decision_cache`) and BFS Weather Closures

Although `CogLOD` drastically reduces Tier 3 workload, in a realm with `~201` simultaneously unhydrated inhabitants re-evaluating every utility formula in `UtilityGOAPPlanner` on every tick is still redundant: for an unhydrated NPC (`agent_obj is None`), the decision depends strictly on its **discrete schedule regime** (not the exact hour within the same block), its biome microclimate, its shift, its residence/workplace anchors, and two boolean thresholds on its PAD vector (`pleasure < 0.10`, `arousal < 0.25`).

[`AutonomousSimulationEngine._determine_target_location()`](../../../core/autonomous_simulation.py#L158-L196) captures this invariant in an exact per-NPC `cache_key` for unhydrated agents:

```python
cache_key = (
    sched_regime,               # boolean tuple of active circadian windows
    biome_weather,              # current microclimate of the NPC's biome
    len(valid_locs),            # topological integrity of the map
    res_id, work_id, shift,     # character anchors
    pad.get("pleasure", 0.2) < 0.10,
    pad.get("arousal", 0.3) < 0.25,
)
```

This memoization is **mathematically lossless (`0%` behavioral divergence)**: it yields the exact same verdict as re-evaluating `UtilityGOAPPlanner.choose_action()`, while turning decision cost into an $O(1)$ dictionary lookup for as long as the NPC stays within the same schedule block and microclimate. In turn, before materializing any inter-biome displacement, [`SpatialTopologyNetwork.find_travel_route()`](../../../core/autonomous_simulation.py#L609-L642) runs a breadth-first search (**BFS**) over the `30` inter-biome passes dynamically blocked by `nieve` (snow), `tormenta` (storm), `viento_fuerte` (gale), `niebla` (fog), or `ola_calor` (heatwave); if the route is severed, it diverts the agent to its biome's safe shelter and triggers `Reflexion` (`domain="viaje"`).

**Diagram 4** summarizes the `CogLOD` + Memoization + BFS scalability pipeline:

```mermaid
flowchart LR
    P["Player Focus<br/>(biome p)"] --> R["Distance Mapping<br/>5m / 22m / 65m / 180m"]
    R --> T1["Tier 1 (Focus)<br/>14–27 NPCs<br/>Full Tick + LLM + HTN"]
    R --> T2["Tier 2 (Adjacent)<br/>38–68 NPCs<br/>S1 + GOAP + Cache"]
    R --> T3["Tier 3 (Background)<br/>110–153 NPCs<br/>1/4 Ticks + O(1) Econ"]
    T2 --> C{"_unhydrated_decision_cache<br/>78.43% Hit Rate"}
    T3 --> C
    C -- "Hit O(1)" --> BFS["BFS 30 Weather Passes<br/>SpatialTopologyNetwork"]
    C -- "Miss" --> U["UtilityGOAPPlanner"] --> BFS
    T1 --> U
    BFS -- "Open" --> MV["Travel + Diary"]
    BFS -- "Cut off" --> SH["Biome Shelter + Reflexion"]
```

*Diagram 4. Population scalability pipeline of Aethelgard v40 combining 3-ring `CogLOD` stratification, lossless memoization for unhydrated NPCs, and BFS topological validation of weather pass closures.*

### 9.3. Live Empirical Profiling on 205 NPCs (`480` Ticks = `5` Days) and Honest Critique of Microbenchmarks

We evaluated the full architecture over `480` ticks (`5` simulated days, `seed=42`, `4` hydrated focal agents + `201` background inhabitants) across three ceteris paribus configurations and three distinct focal biomes (**Figure 7**).

![CogLOD Tiers 1-3 scalability, 78.43 percent memoization, 19.54x speedup, and goal histogram across 205 NPCs](images/art04_fig07_coglod_escalabilidad_memoizacion_205_npcs.svg)

*Figure 7. Panel A: real distribution of the `205` NPCs across Tiers 1–3 depending on the player's focal biome (`Valley`, `Coast`, and `Mountain`). Panel B: real measured cost in `ms/tick` comparing flat Tier 1 simulation of all 205 agents (`146.64 ms/t`), CogLOD without cache (`9.29 ms/t`), CogLOD + Memoization (`7.51 ms/t` → **`19.54×`**), and Benchmark `#6` (`2.44 ms/t`), with an exact cache hit rate of **`78.43%`** (`45,660 / 58,216`). Panel C: real percentage distribution of the 9 goals over `5` days comparing the full population (`59,794` evaluations) against the `4` hydrated agents (`1,578` evaluations).*

The measurements in **Figure 7** yield three high-value engineering conclusions:

1. **Real `19.54×` speedup with `78.43%` cache hit rate:** forcing all `205` NPCs to run hydrated in flat Tier 1 requires **`146.64 ms/tick`** (`6.8 ticks/s`). Enabling `CogLOD` Tiers 1–3 with lazy hydration drops runtime to **`9.29 ms/tick`** (`15.78×`), and enabling `_unhydrated_decision_cache` achieves **`45,660` hits out of `58,216` lookups (`78.43%`)**, further reducing latency to **`7.51 ms/tick`** (`133.2 ticks/s`, **`19.54×`** overall and a free **`+24%`** additional gain from the cache). In Benchmark `#6` (24 ticks of pure population without heavy hydrated agents), throughput reaches **`2.44 ms/tick` (`409.2 ticks/s`)**.
2. **Faithful stratified emergence across all 9 objectives:** in Panel C, the `201` unhydrated background inhabitants sustain a believable daily rhythm distributed across `REST_AT_HOME` (`35.2%`), `WORK_CRAFT` (`31.7%`), `SOCIALIZE_LEISURE` (`14.9%`), `SEEK_SHELTER` (`14.2%`), and `PURSUE_HOBBY` (`3.1%`), while the `4` hydrated focal agents display the full psychological richness of all **9 goals** (`INVESTIGATE_ATTRACTOR` `30.2%`, `WORK_CRAFT` `25.7%`, `REST_AT_HOME` `17.2%`, `SEEK_SHELTER` `13.1%`, `PURSUE_HOBBY` `6.0%`, `PURSUE_ASPIRATION` `3.0%`, `SOCIALIZE_LEISURE` `2.6%`, `STUDY_SELF_DIRECTED` `1.3%`, `EXECUTE_HTN_STEP` `0.9%`).
3. **Honest methodological note — Why a synthetic microbenchmark can underestimate `CogLOD`:** when executing the legacy alias `run_cog_lod_performance_benchmark()` ([`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L399-L428)) while scaling $N \in \{10, 25, 50, 100, 205\}$ already-hydrated agents, the measured ratio drops from `1.30×` ($N=10$) to `0.68×` ($N=205$, `0.068 s` flat vs. `0.101 s` *coglod*). Why this seemingly paradoxical result compared to the real **`19.54×`** speedup? Because that isolated microbenchmark compares only two tiny operations (`drives.tick(1) + system1.evaluate_reaction()` versus `simulate_background_tick()`, which formats a descriptive string `f"Horneó hogazas..."` on every iteration), omitting the actual cost of the full simulation loop: 9-goal GOAP evaluation, RRF/BM25 graphs, episodic logging, emergent dialogues, nocturnal consolidation, and Tier 3 `cur_tick % 4` filtering. This contrast illustrates a fundamental principle of cognitive-systems benchmarking: **only end-to-end profiling across the full simulation loop captures the true gains of `CogLOD` stratification**.

---

## 10. Comprehensive Experimental Evaluation: 11/11 Scientific Benchmarks Passing (`PASS`)

To consolidate reproducible verification of every subsystem described in this article, we executed the entire battery of **11 benchmarks** covering autonomy, sleep consolidation, learning, and scalability (`#5` through `#14` plus `HTN_Curriculum_Adaptation`) in deterministic isolated environments (`enable_local_llm=False`, `seed=42`), achieving **`11/11` PASS (`100%`)**, in full agreement with the global Aethelgard v40 verification suite (`20/20` benchmarks PASS and `67/67` `pytest` unit tests PASS). **Figure 8** presents the complete verification scoreboard.

![Complete scoreboard of 11 scientific benchmarks for autonomy, sleep, and scalability all passing](images/art04_fig08_scoreboard_11_benchmarks_autonomia.svg)

*Figure 8. Experimental verification panel of the 11 autonomy, longitudinal memory, non-parametric learning, and scalability benchmarks executed live on Aethelgard v40.*

**Table 6** documents the source code location, scientific passing criterion, and exact live empirical metric for every test:

| ID | Benchmark (`ScientificBenchmarkSuite`) | Source module | Live measured metric | Passing criterion | Status |
|---:|---|---|---|---|:---:|
| `#5` | `Personality_Stress_Drift_And_Sleep_Recovery` | [`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L286-L333) | Drift `2.0180 → 1.8095` (`−10.3%`); `Arousal 1.0 → 0.4`; `<persona>` intact | `post ≤ pre` and immutable `<persona>` | ✅ **PASS** |
| `#6` | `CogLOD_205_NPCs_Scalability` | [`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L336-L354) | **`2.44 ms/tick`** (`409.2 ticks/s`); `T1=27, T2=68, T3=110` | `< 250 ms/tick` across 205 NPCs | ✅ **PASS** |
| `HTN` | `HTN_Curriculum_Adaptation` | [`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L359-L377) | **`5/5`** obstacles mitigated (`100%`, `corr_*` subtask) | Recovery rate $\ge 0.90$ | ✅ **PASS** |
| `#7` | `LivingWorld_Gratitude_2Weeks_Persistence` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L19-L100) | `1,344` ticks, `14` sleeps, `28` prunes, Top-3 RRF post-SQLite, `−20%` | Survives pruning + SQLite + discount | ✅ **PASS** |
| `#8` | `LivingWorld_Fraud_Distrust_And_Guild_Rumor` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L106-L161) | `0`-tok block on `Valia`, rumor to `Bruno` (`trust=−0.467`), `+30%` | Block + spread + peer surcharge | ✅ **PASS** |
| `#9` | `LivingWorld_Treatise_To_Organic_Market_Offer` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L167-L240) | New good registered, `0`-tok Gate, purchase + payout + SQLite | Complete loop + persistence | ✅ **PASS** |
| `#10` | `Phase4_D2A_Hobby_Aspiration_Phobia_AMEM_Diary` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L246-L339) | `HOBBY` + `ASPIRATION` + volcano phobia `−0.324` + `4` diary + `2` A-MEM | 4/4 D2A & A-MEM guarantees | ✅ **PASS** |
| `#11` | `Phase4_SelfDirected_Study_And_ExpeL_Reflexion` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L345-L430) | `Tressa` reads treatise autonomously + `2` rules + `SHELTER = 1.060` | Autonomous study + `SHELTER ≥ 1.02` | ✅ **PASS** |
| `#12` | `Phase4_Emergent_NPC_Dialogue_And_Neural_Embeddings` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L436-L512) | `3` template-free turns + `384d` ONNX margin **`+0.687`** (`0.724` vs. `0.037`) | 0 templates + margin $\ge 0.15$ | ✅ **PASS** |
| `#13` | `Phase45_LongMemEval20Q_MultiSeedAblation_LiveHTN` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L518-L600) | LongMemEval **`19/20`** (`95%`), ablation **`+0.727`**, `3` live HTN steps | All sub-criteria PASS | ✅ **PASS** |
| `#14` | `Phase5_Longitudinal_O1_Stability_Pruning_And_Economy` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L606-L691) | `10` days (`960` ticks): D1 `8.46` → D10 **`4.77 ms/t`**, `62` mems, `2` HTN, live stock | $O(1)$ stability + pruning + market | ✅ **PASS** |

### Exact Reproducibility

Any researcher can replicate the full benchmark suite and unit tests from the repository root in under one minute (requiring neither a GPU nor external APIs):

```powershell
$env:PYTHONPATH = "."
python -m experiments.benchmarks
pytest -q
```

---

## 11. Critical Discussion, Honest Limitations, and Future Work

With scientific rigor, we highlight five structural and methodological limitations identified during our audit and experimentation, together with clear lines of architectural evolution:

1. **Cognitive asymmetry between hydrated NPCs and the unhydrated background population:** as shown in **Figure 7C**, the `201` unhydrated inhabitants rely on deterministic circadian approximations inside `UtilityGOAPPlanner` (`curiosity=0.45`, `epistemic_hunger=0.25`, with no narrative fields or personal HTN plans) until the player interacts with them or they are explicitly hydrated. This explains the **`19.54×`** speedup, yet implies that higher-order goals (`STUDY_SELF_DIRECTED`, `EXECUTE_HTN_STEP`, `INVESTIGATE_ATTRACTOR`) emerge solely within the hydrated subset. A natural evolution is **automatic proximity-driven dynamic promotion/dehydration (Tier 1 $\leftrightarrow$ Tier 3)** backed by SQLite, temporarily hydrating the `~15–25` neighbors in the player's focal biome and persisting their state upon departure.
2. **Phobic detection grounded in fixed lexical expansion of environments:** `compute_phobia_penalty()` expands destination strings into four semantic families (`volcan/forja`, `mina/caverna`, `montana/atalaya`, `lago/puerto`). Although effective and sub-millisecond, it does not capture transient environmental hazards absent from the room identifier (for instance, a temporary fire breaking out inside a valley tavern). Coupling phobic penalties to **dynamic room hazard tags** (`location.active_hazards`) and **dense affordance embeddings** will eliminate this limitation.
3. **Slow growth of `protected_landmarks` over multi-year horizons:** in our `30`-day simulation (**Table 4**), physiological caps strictly bounded active episodes (`79 ≤ 110`), reflections (`16`), and the inactive archive (`120`). However, the number of protected landmarks (`protected_landmark=True`) grew gradually from `5` (Day 1) to `12` (Day 30) as notable biographical events and transactions accumulated, pushing `active_total` from `31` to `167`. Over multi-year simulated spans (> `1,000` days), introducing **seasonal hierarchical landmark distillation** (*Episodic-to-Biographical Compaction*, in the spirit of *Zep* [19] and *HippoRAG 2* [21]) will merge aging landmarks into a single seasonal `BACKGROUND` summary.
4. **Persistence of the Dominance (`D`) scar after acute stress:** in Benchmark `#5`, `SleepTimeDreamingEngine` fully restored `Arousal` (`1.0 → 0.4`) and `25%` of `Pleasure`, but left $D = -1.00$ after `20` consecutive traumas. While psychologically defensible (sleep calms physiological arousal without erasing learned helplessness), the model should incorporate **social Dominance recovery** following repeated cycles of artisan success, community support, or healing at the Temple/Apothecary.
5. **Refactoring the legacy `run_cog_lod_performance_benchmark()` microbenchmark:** as documented in Section 9.3, replacing unnecessary string formatting inside `simulate_background_tick()` with *lazy formatting* and aligning the microbenchmark with the real `AutonomousSimulationEngine` loop would close the discrepancy between the isolated microbenchmark (`0.68×`) and true system-level performance (`19.54×`).

---

## 12. Conclusions and Bridge to Article 05

This fourth article has demonstrated that it is possible to build genuinely autonomous NPCs—governed by **9 continuous homeostatic drives (`D2A`)**, **uncloned psyches and 7 phobic archetypes**, **9 competing goals (`UtilityGOAPPlanner`)**, **self-healing hierarchical planning (`HTN` `5/5`)**, **non-parametric experiential learning (`ExpeL`/`Reflexion`)**, **self-directed study coupled to live artisan production**, and **nocturnal synaptic consolidation (`Dreaming`)**—capable of sustaining a population of **`205` inhabitants in `7.51 ms/tick` (`19.54×` faster than flat simulation)** with $O(1)$-bounded memory over simulated months and **`11/11` scientific benchmarks passing (`PASS`)**.

Having resolved **memory** (**Article 02**), the **conversational boundary and dual inference** (**Article 03**), and **individual autonomy at population scale** (**Article 04**), the natural next step is to examine what happens when `205` autonomous agents interact continuously under physical scarcity, political institutions, family ties, secrets, and justice. In the upcoming **Article 05 (*Emergent Society: Weather→Market Economy, Governance, 3-Generation Kinship, 2nd-Order ToM Secrets, Healthcare, and Justice*)**, we audit and measure how guild laws, boycotts, credit loans, three demographic generations, infidelities detected via 2nd-order Theory of Mind, and healthcare/justice cycles emerge across Aethelgard v40.

---

## 13. Scientific Bibliography

1. Wang, Y., Chen, Y., Zhong, F., Ma, L., & Wang, Y. (2024/2025). *Simulating Human-like Daily Activities with Desire-driven Autonomy (D2A)*. ICLR / arXiv:2412.06435. https://arxiv.org/abs/2412.06435
2. Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023). *Humanoid Agents: Platform for Simulating Human-like Generative Agents*. arXiv:2310.05418. https://arxiv.org/abs/2310.05418
3. Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. UIST 2023 / arXiv:2304.03442. https://arxiv.org/abs/2304.03442
4. Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. TMLR / arXiv:2305.16291. https://arxiv.org/abs/2305.16291
5. Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2023/2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI / arXiv:2308.10144. https://arxiv.org/abs/2308.10144
6. Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. NeurIPS 2023 / arXiv:2303.11366. https://arxiv.org/abs/2303.11366
7. Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023). *CoALA: Cognitive Architectures for Language Agents*. Transactions on Machine Learning Research (TMLR) / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
8. Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., et al. (2023). *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia*. Google DeepMind / arXiv:2312.03664. https://arxiv.org/abs/2312.03664
9. Altera / MIT (2024). *Project Sid: Many-Agent Simulations Toward AI Civilization*. arXiv:2411.00114. https://arxiv.org/abs/2411.00114
10. Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., et al. (2025). *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. https://arxiv.org/abs/2502.08691
11. Molino, A., et al. (2026). *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine*. arXiv:2611.11064. https://arxiv.org/abs/2611.11064
12. Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023). *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions*. arXiv:2310.02172. https://arxiv.org/abs/2310.02172
13. Mian, M., et al. (2026). *LLM-Based NPCs in Video Games: A Systematic Mapping Study*. arXiv:2611.05427. https://arxiv.org/abs/2611.05427
14. Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). *Large Language Models and Games: A Survey and Roadmap*. arXiv:2402.18659. https://arxiv.org/abs/2402.18659
15. Bhardwaj, A., et al. (2026). *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane*. arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1
16. Letta Documentation (2025–2026). *Memory & Dreaming: Asynchronous Sleep-Time Compute and MemFS*. https://docs.letta.com/configuration/memory
17. Letta Documentation (2025–2026). *Memory Blocks (Core Memory) & Agent Memory: How to Build Agents That Learn and Remember*. https://docs.letta.com/v1-sdk/memory/memory-blocks · https://www.letta.com/blog/agent-memory/
18. Supermemory AI (2025–2026). *Memory Engine for AI: A Brain-Inspired Design*. https://supermemory.ai/blog/memory-engine/
19. Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956. https://arxiv.org/abs/2501.13956
20. Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. arXiv:2502.12110. https://arxiv.org/abs/2502.12110
21. Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)*. arXiv:2502.14802. https://arxiv.org/abs/2502.14802
22. Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. arXiv:2504.19413. https://arxiv.org/abs/2504.19413
23. Vectorize / Hindsight (2026). *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers*. https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models
24. MemoryLake (2026). *Persistent AI Memory for Games & 9 Best Memory Systems for AI Game NPCs & Worlds in 2026*. https://www.memorylake.ai/solutions/games · https://www.memorylake.ai/en/blogs/best-memory-systems-for-ai-game-npcs-and-worlds
25. Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*. ICLR / arXiv:2410.10813. https://arxiv.org/abs/2410.10813
26. Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024) & Park, J. S. et al. (2024). *LoCoMo: Evaluating Very Long-Term Conversational Memory of LLM Agents* (`arXiv:2402.17753`) & *Generative Agent Simulations of 1,000 People* (`arXiv:2411.10109`). https://arxiv.org/abs/2402.17753 · https://arxiv.org/abs/2411.10109
27. Orkin, J. (2006). *Three States and a Plan: The A.I. of F.E.A.R.* Proceedings of the Game Developers Conference (GDC 2006), San Jose, CA.
28. Mark, D. (2009). *Behavioral Mathematics for Game AI*. Course Technology / Cengage Learning.
29. Nau, D. S., Au, T.-C., Ilghami, O., Kuter, U., Murdock, J. W., Wu, D., & Yaman, F. (2003). *SHOP2: An HTN Planning System*. Journal of Artificial Intelligence Research (JAIR), 20, 379–404.
30. Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. MIT Press, Cambridge, MA.
31. Ebbinghaus, H. (1885). *Über das Gedächtnis: Untersuchungen zur experimentellen Psychologie*. Duncker & Humblot, Leipzig.
32. Ryan, R. M., & Deci, E. L. (2000). *Self-Determination Theory and the Facilitation of Intrinsic Motivation, Social Development, and Well-Being*. American Psychologist, 55(1), 68–78.
33. Kahneman, D. (2011). *Thinking, Fast and Slow*. Farrar, Straus and Giroux, New York.
34. Scitrera (2025–2026). *MemoryLayer: Memory Infrastructure for AI Agents*. https://github.com/scitrera/memorylayer · https://memorylayer.ai/
