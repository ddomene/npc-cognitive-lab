# Article 01 — Decoupled Cognitive Architecture for Large-Scale Living Worlds: Foundations, Design, and the Aethelgard v40 Experimental Testbed

> ⬅️ [Back to main README](../../../README.en.md) · 📚 [Article Series Index](README.md) · ▶️ [Article 02: 6-Modal Cortex, Bi-Temporal Store & RRF](02_cortex_6modal_bitemporal_core_memory_rrf.md)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../01_introduccion_arquitectura_cognitiva_desacoplada.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/01_introduccion_arquitectura_cognitiva_desacoplada.md) · [🇩🇪 Deutsch](../de/01_introduccion_arquitectura_cognitiva_desacoplada.md)
>
> **Series:** NPC Cognitive Lab — Comprehensive Scientific Documentation (Article 01 of 06)  
> **Audited architecture version:** Aethelgard v40 (Phases 1–8 + Dual LLM Router + Optimization and Modularization Blocks 1–3)  
> **Verification status:** `67/67` `pytest` tests passing · `20/20` scientific benchmarks PASS · Reproducible empirical data in [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json)

![Editorial cover of Aethelgard — Living world coupled to decoupled cognitive memory graphs](../images/fig00_portada_aethelgard.png)

---

## Abstract

The direct integration of Large Language Models (LLMs) into video game non-player characters (NPCs) and multi-agent social simulations runs into a well-documented structural ceiling: **stochastic amnesia** and **uncontrolled context window growth** (*context bloat*). When an agent's biographical, relational, and factual state depends exclusively on concatenating conversational logs into the prompt, token cost scales linearly with simulated time, retrieval precision collapses as the attention window saturates, and inference latency makes it impossible to scale populations of hundreds of inhabitants on consumer hardware.

This first article introduces the overall architecture of **NPC Cognitive Lab (Aethelgard v40)**, a *local-first* simulator that **completely decouples persistent memory, deterministic operational control, and socio-economic dynamics from LLM inference**. The system combines: (1) a unified **6-modal** cognitive cortex featuring a **bi-temporal** store (`as_of(tick)`), self-editing *Core Memory*, and **5-channel hybrid RRF** retrieval (384d CPU ONNX neural embeddings + Okapi BM25 + *Spreading Activation* + temporal decay + PAD affective congruence + A-MEM associative links); (2) a sub-millisecond decision boundary (**Fast Decision Gate**, `< 1 ms`, `0 tokens`) separating routine causal judgments from deliberative reasoning; (3) a **Local Dual-LLM Router** (`google/gemma-4-e2b` + `lfm3-1.7b`) with anti-thrashing detection and non-blocking HTTP I/O; and (4) a living society of **205 NPCs**, **20 biomes**, **30 inter-biome passes**, **162 locations**, and **100 buildable plots** driven by desire-driven autonomy (**D2A + Utility GOAP + HTN + ExpeL/Reflexion**), **Cognitive LOD (Tiers 1–3)** stratification, emergent governance, territorial economy, 3-generation genealogy, secrets governed by **2nd-order Theory of Mind**, healthcare, and regional justice.

In our reproducible comparative evaluation spanning **1 to 91 simulated days**, the decoupled architecture maintains a constant **100% (`12/12`)** accuracy at a nearly flat cost of **`564.9` tokens per query** on Day 91, whereas *Full-History Prompt Stuffing* collapses to **25% (`3/12`)** under both 4K and 8K context windows (while the uncapped log grows to **`50,359.2` tokens**, yielding a **98.9% token reduction**). During population-scale execution on a consumer CPU, the engine advances all 205 NPCs in **`1.14 ms/tick`** (baseline population) and **`4.7–5.8 ms/tick`** with hydrated agents, territorial market, and Phases 1–8 active, within a bounded footprint of **~42 MB of RAM**.

**Keywords:** *Decoupled Cognitive Architecture, Autonomous NPCs, Bi-Temporal Memory, Reciprocal Rank Fusion (RRF), Fast Decision Gating, Multi-Agent Systems, Theory of Mind, Local-First Simulation.*

---

## 1. Introduction and Motivation: The Problem of Stochastic Amnesia

Over the past two decades, open-world NPCs have relied on finite state machines (FSMs), behavior trees, and branching scripts. While deterministic and fast, these approaches yield ontologically static agents—incapable of learning a new craft after reading a treatise, remembering a debt or a fraud committed three weeks earlier, spreading a rumor with affective bias across their guild, or voting rationally on a bill according to their faction and kinship ties.

The advent of LLMs opened the door to **generative agents**—pioneered by Park et al.'s seminal study of 25 human simulacra in *Smallville* [1] and extended toward executable skills in *Voyager* [2], massive societies in *Project Sid* [4], *Generative Agent Simulations of 1,000 People* [28], and *AgentSociety* [18], as well as physically grounded environments in *Concordia* [17]. Nevertheless, recent surveys and systematic mapping studies on LLMs in video games [3]—notably Mian et al.'s (2026) review of **377 publications on LLM-based NPCs** [5]—expose a critical gap between laboratory prototypes and persistent-world engineering: only **31%** implement any form of long-term memory and just **38%** incorporate reflection cycles, leaving three structural obstacles unresolved whenever character state is delegated to the language model's context window:

1. **Linear token explosion and window collapse (*Context Bloat*):** an active agent in a living world generates dozens of daily events (travel, craft shifts, trades, conversations, price fluctuations, legislation, births). Over a simulated quarter (91 days), its raw log easily exceeds **50,000 tokens**. As shown by the *LongMemEval* [26] and *LoCoMo* [27] benchmarks, even long-context LLMs suffer severe drops (~30% or higher) in temporal reasoning, updating obsolete facts, and retrieving target events amid distractors when they lack structured memory.
2. **Causal decoupling and procedural hallucination:** an LLM without a deterministic gate tends to promise or "fabricate" the execution of a recipe, payment, or sale without verifying whether the NPC physically possesses the ingredients, tools, or workstation, or whether the player is under a guild embargo or flagged for prior fraud [13, 14].
3. **Incompatibility with real-time latency budgets and local hardware:** invoking a heavy model for every micro-decision across 200+ inhabitants renders real-time simulation infeasible on consumer machines [6, 20].

### Architectural Thesis of NPC Cognitive Lab (Aethelgard v40)

Our project starts from a clear premise aligned with formal cognitive taxonomies such as *CoALA* [19] and *local-first*, neuroscience-inspired memory operating systems such as *Letta/MemGPT* [8, 9], *Zep/Graphiti* [11, 25], *Mem0* [10, 24], *MemoryLake* [14], *SuperLocalMemory 4.0* [7], and *Supermemory* [29]:

> **The LLM is neither the agent's memory nor its physical engine; it is strictly its linguistic and System 2 deliberative organ.** Identity, time-bounded facts, executable skills, relationships, drives, affect, and moral norms must reside in a **persistent structured cortex**, auditable and queryable in milliseconds outside the language model.

---

## 2. Global Architectural Overview of Aethelgard v40

**Figure 1** presents the complete blueprint of the **five decoupled layers** comprising Aethelgard v40, tracing the exact data flow from world stimuli down to SQLite persistence and feedback into the living-society subsystems.

![Decoupled Cognitive Architecture of Aethelgard v40](images/fig01_arquitectura_cognitiva_desacoplada.svg)

*Figure 1. Architecture of the five decoupled layers of NPC Cognitive Lab (Aethelgard v40): (1) World & Perception with CogLOD, (2) Sub-millisecond Fast Decision Gate (System 1), (3) Lock-free Local Dual-LLM Router (System 2), (4) 6-modal VanguardCognitiveCortex with 5-channel RRF and Dreaming, and (5) Living Society Engines (Phases 3–8).*

### 2.1. Layer 1: Embodied World, Psyche, and Perception (`core/`)

Each of the **205 inhabitants** (loaded as isolated copies from [`core/data/world_catalog_npcs.json`](../../../core/data/world_catalog_npcs.json) via [`core/world_catalog.py`](../../../core/world_catalog.py)) is not a flat profile, but an entity equipped with:
* **Fixed identity and character sheet (`core/character_sheet.py`):** name, age, gender, cognitive style, core values, trade, residence, workplace, shift (`diurnal`/`nocturnal`), tangible inventory denominated in Silver Coins (`core/spatial_affordances.py`), and bounded biographical history.
* **Deep psyche (`core/psyche.py`):** dreams and hopes (`dreams_and_hopes`), a unique catalog-defined existential longing (`existential_longing`), rational fears, passions, aversions, and **trade- and biome-differentiated irrational phobias** (e.g., collapse-induced claustrophobia in Peña Gris miners, fire panic in bakers/innkeepers, vertigo in alpine sentinels), which causally penalize matching destinations inside the utility planner.
* **Continuous PAD affect and FACS kinesics (`core/emotions.py`, `core/kinesics.py`):** three-dimensional *Pleasure–Arousal–Dominance* coordinates modulating dialogue tone, mood-congruent memory retrieval, and somatic/proxemic stage directions.
* **Circadian clock and topological microclimates (`core/chronos_weather.py`, `core/spatial_topology.py`):** a 96-tick/day clock (15 simulated minutes per tick), dynamic seasons, and independent per-biome microclimates capable of physically severing inter-biome passes.
* **Recursive Theory of Mind (`core/theory_of_mind.py`):** mental models of other agents (`suspicion_level`, inferred intent, 2nd-order beliefs, and dynamic contradiction detection against the bi-temporal store).

### 2.2. Layer 2: Fast Decision Gate — Sub-Millisecond System 1 (`core/decision_gating.py`)

Inspired by the *"The LLM writes, the decision model judges"* principle of *Hindsight Models* [13] and the local execution ethos of *GARP* [6], every player interaction first passes through [`FastDecisionGate.evaluate_request()`](../../../core/decision_gating.py) before touching the LLM:
* **Axiological and dignity boundary (`BLOCK_ETHICAL_VIOLATION`):** rejects demeaning propositions, coercion, or moral violations in `0 ms` and `0 tokens` with role-consistent refusals.
* **Causal execution of procedural skills (`EXECUTE_PROCEDURAL_SKILL`):** when the player requests a product or recipe learned in `SkillLibrary`, the gate verifies physical preconditions (workshop/kitchen location, tools, ingredients) and either executes the skill or reports precisely what is missing, preventing hallucinations.
* **Direct factual resolution (`ANSWER_FROM_BITEMPORAL`):** for verifiable queries present in the bi-temporal store (prices, seeded secrets, fraud alerts), answers immediately from structured memory at zero token cost.
* **Selective escalation (`ESCALATE_TO_SYSTEM2`):** only open-ended, creative, emotional, or existential conversations escalate to Layer 3.

### 2.3. Layer 3: Local Dual-LLM Router and Lock-Free Concurrency (`core/llm_client.py`)

To balance discursive quality against throughput on local consumer hardware without datacenter GPUs, [`LMBionicClient`](../../../core/llm_client.py) implements a **Dual Router** over LM Studio (or any OpenAI-compatible endpoint at `http://localhost:1234/v1`) using direct `http.client` sockets to `127.0.0.1` (bypassing Windows system proxy stalls):

| Routing Tier | Reference Model | Assigned Tasks | `max_tokens` Budget | Observed Behavior |
|---|---|---|---:|---|
| **Primary (`primary`)** | `google/gemma-4-e2b` | Primary room speaker, direct ToM whispers, System 2 deliberation | `512` *(covers internal reasoning tokens)* | High psychological richness and 3rd-person stage directions |
| **Fast (`fast`)** | `lfm3-1.7b` | Secondary commentator, spontaneous NPC↔NPC dialogues, *Dreaming*, ExpeL, JSON extraction | `200` | **~4× faster on CPU** (`~6.2 tok/s` measured live) |

To prevent *thrashing* (continuous model eviction and disk reloading when LM Studio's *Auto-Evict* is enabled), `check_server_status()` queries the native `/api/v0/models` endpoint via `base_url_override` (without mutating `self.endpoint_url`, ensuring *thread-safety*) and activates dual mode only when **both** models report `state == "loaded"` in RAM. Furthermore, in [`core/services/chat_service.py`](../../../core/services/chat_service.py) and [`server.py`](../../../server.py), HTTP inference executes **outside `state_lock`**, keeping concurrent web dashboard reads responsive within milliseconds even during long CPU generations.

### 2.4. Layer 4: Unified 6-Modal Cognitive Cortex and 5-Channel RRF Retrieval (`memory/`)

The mnemonic core [`VanguardCognitiveCortex`](../../../memory/cognitive_cortex.py) organizes an NPC's experience into **six persistent modalities** (Table 1), synthesizing architectural patterns from *MemoryLake* [14], *MemoryLayer* [12], *Letta* [8, 9], *Zep/Graphiti* [11, 25], *Voyager* [2], and *A-MEM* [30].

| Modality | Module / Structure | Cognitive Function | Prompt Budget |
|---|---|---|---|
| **1. Core Memory** | [`memory/core_memory.py`](../../../memory/core_memory.py) (`CoreMemoryManager`) | Fixed self-editing XML blocks (`<persona>`, `<human>`, `<active_task>`, `<scratchpad>`, `<skills>`) | Fixed and bounded (~80–160 tok) |
| **2. Bi-Temporal (`FACT`)** | [`memory/bi_temporal.py`](../../../memory/bi_temporal.py) (`BiTemporalMemoryStore`) | Triplets `(subject, predicate, value)` with `event_tick`, `asserted_tick`, `valid_until_tick`, and `as_of(tick)` | `0` at rest; point-in-time injection |
| **3. Episodic (`EVENT`/`DIALOGUE`)** | [`memory/cognitive_cortex.py`](../../../memory/cognitive_cortex.py) | Experiences with PAD valence, provenance (`direct_experience`, `social_transmission`, `literature`), and **A-MEM** links | Selective Top-K retrieval |
| **4. Semantic / Relational** | Entity graph + `spreading_activation()` | Typed edges (`FAMILY_OF`, `SPOUSE_OF`, `MENTOR_OF`, `SUSPECTS`, `TRUSTS`, `REQUIRES`, `PAIRS_WELL_WITH`) | RRF Channel 3 (2 hops) |
| **5. Procedural (`SKILL`)** | [`memory/skill_library.py`](../../../memory/skill_library.py) (`ExecutableSkill`) | Executable recipes and protocols with tools, materials, workstation, and evolving mastery level | `0` at rest; executable in S1 |
| **6. Archival & Reflective (`ARCHIVAL`/`REFLECTION`)** | [`memory/knowledge_ingestion.py`](../../../memory/knowledge_ingestion.py), [`memory/dreaming.py`](../../../memory/dreaming.py) | Full treatises indexed outside the prompt + inductive ExpeL/Reflexion lessons and overnight consolidation | On demand / summary |

#### Mathematical Formulation of 5-Channel Hybrid RRF Retrieval

Given a query $q$ at tick $t$ with current affective valence $v_{\text{cur}}$, `retrieve_hybrid_detailed()` scores active memories $d \in \mathcal{M}$ by combining five heterogeneous channels through weighted **Reciprocal Rank Fusion (RRF)**:

$$\mathrm{RRF}(d) = \sum_{c \in \{V, B, G\}} \frac{w_c \cdot \mathbb{I}[s_c(d) > \tau_c]}{k + \mathrm{rank}_c(d)} + \alpha \cdot s_V(d) + \sum_{c \in \{R, S\}} \frac{w_c \cdot g(d)}{k + \mathrm{rank}_c(d)}$$

where:
* $s_V(d) = \max(0, \cos(\mathbf{e}_q, \mathbf{e}_d))$ is the cosine similarity over **384d CPU ONNX** dense vectors (`paraphrase-multilingual-MiniLM-L12-v2` via `fastembed`, using *lazy batch embedding* to avoid tick stalls and automatic fallback to a 256d NumPy dense projection), with $w_V = 2.2$, $\tau_V = 0.04$, and $\alpha = 0.16$.
* $s_B(d)$ is the **Okapi BM25** score ($k_1 = 1.5$, $b = 0.75$) over pre-tokenized, cached tokens with Spanish normalization and stemming (`@lru_cache`), with $w_B = 1.4$.
* $s_G(d)$ is the peak activation reached via **Spreading Activation** (up to 2 hops, decay $0.6$) across the entity graph, with $w_G = 1.15$.
* $s_R(d) = \exp(-\lambda \cdot (t - t_d))$ measures recency and $s_S(d) = 0.45 \cdot \mathrm{imp}(d) + 0.35 \cdot \mathrm{conf}(d) + 0.20 \cdot (1 - \frac{|v_{\text{cur}} - v_d|}{2})$ measures salience and PAD affective congruence ($w_R = 0.28$, $w_S = 0.38$).
* **Semantic gate $g(d)$:** equals $1.0$ if there is signal in vector ($\ge 0.22$), BM25 ($> 0$), or graph ($> 0$), and attenuates to $0.25$ otherwise. This gate prevents irrelevant recent distractors from displacing landmark memories from months earlier.
* Finally, the top 3 highest-scoring seeds propagate an associative boost along retrospective **A-MEM** links (`linked_memory_ids`) inspired by the Zettelkasten method [30] and *HippoRAG 2* [23].

#### Full Interactive Turn Flow

```mermaid
sequenceDiagram
    autonumber
    actor Player
    participant API as server.py / ChatService
    participant Gate as FastDecisionGate (S1)
    participant Cortex as VanguardCognitiveCortex
    participant Router as Dual LLM Router (S2)
    participant World as Living Society (ToM/Rep/Eco)

    Player->>API: /say or /whisper (message)
    API->>Cortex: Phase 1 (with state_lock): hydrate NPC + RRF briefing
    API->>Gate: Evaluate ethics, Skill preconditions & Bi-Temporal facts
    alt Resolvable in System 1 (< 1 ms, 0 tokens)
        Gate-->>API: Direct causal response (0 tokens)
    else Open-ended / deliberative interaction
        API->>Router: Phase 2 (WITHOUT state_lock): Gemma 4 (primary) or LFM3 (secondary)
        Router-->>API: Response + optional <memory_ops> (Letta)
    end
    API->>Cortex: Phase 3 (with state_lock): apply <memory_ops> + log DIALOGUE + A-MEM
    API->>World: Verify ToM veracity + update PAD + detect reputational act
    API-->>Player: Response with stage direction and cognitive telemetry
```

### 2.5. Layer 5: True Autonomy and Living Society (Phases 3–8)

Six interdependent engines sit atop the cognitive cortex, turning Aethelgard into a laboratory for emergent social dynamics:
1. **D2A + Utility GOAP + HTN + ExpeL Autonomy (`autonomy_engine.py`, `planner.py`, `experiential_learning.py`):** inspired by *D2A* [15], *Humanoid Agents* [16], *ExpeL* [21], and *Reflexion* [22], each NPC scores 9 competing goals (`REST_AT_HOME`, `WORK_CRAFT`, `SOCIALIZE_LEISURE`, `SEEK_SHELTER`, `INVESTIGATE_ATTRACTOR`, `EXECUTE_HTN_STEP`, `PURSUE_HOBBY`, `PURSUE_ASPIRATION`, `STUDY_SELF_DIRECTED`), distills reusable experiential rules without weight updates, and consolidates mastery during overnight sleep (`memory/dreaming.py`).
2. **Closed-Loop Reputation and Commerce (`reputation_commerce.py`, `social_diffusion.py`):** good deeds yield gratitude discounts (`-20%`) persisting for weeks; fraud triggers surcharges (`+30%`), trade blacklisting, and guild-wide diffusion of warnings among co-located NPCs.
3. **Territorial Economy and Emergent Governance (`governance_engine.py`, `agency_tools.py`, `resource_market.py`):** weather-induced pass closures choke raw-material restocking from affected biomes and drive up prices; NPCs trade bilaterally, sign contracts, take out loans, finance communal construction, and convene legislative assemblies where they vote according to faction, economic utility, kinship affinity, and bi-temporal memories.
4. **3-Generation Kinship, Demography, and Mentorship (`kinship_engine.py`, `social_bonds_engine.py`):** real genealogical network (parents, children, siblings, grandparents, grandchildren, aunts/uncles, nieces/nephews, cousins, in-laws), strict anti-consanguinity checks, bi-temporal marriages and divorces, gestation and dynamic births of new NPCs (`lab` and `realistic` modes with optional mortality/inheritance), and mentorship via true cloning of `ExecutableSkill`.
5. **Secrets and Drama with 2nd-Order ToM (`secrets_and_drama_engine.py`):** extramarital affairs modeled through asymmetric beliefs (who knows what, eyewitnesses in shared rooms, selective gossip leaks, and formal exposure impacting marriages, bonds, and PAD affect).
6. **Healthcare and Regional Justice (`health_justice_engine.py`):** 6 autonomous healers diagnosing and treating ailment outbreaks and 18 guards investigating complaints, levying fines paid into the communal treasury, and enforcing temporary detentions.

---

## 3. The Experimental Testbed: Topology, Assets, and Population Scale

### 3.1. Spatial Topology of 20 Biomes and 30 Inter-Biome Passes

**Figure 2** is generated directly from the actual coordinates and edges of [`SpatialTopologyNetwork`](../../../core/spatial_topology.py) and the initial population distribution of [`WorldServer`](../../../core/world_server.py). The 30 passes are classified into 6 physical regimes (`road`, `forest_trail`, `high_mountain_pass`, `maritime_channel`, `mine_shaft`, `wetland_ford`), each governed by specific weather-closure thresholds that force NPCs to seek shelter, learn *ExpeL* prudence lessons, and trigger supply shocks in `CityResourceMarket`.

![Actual topology of 20 biomes and 30 inter-biome passes in Aethelgard](images/fig02_topologia_20_biomas_aethelgard.svg)

*Figure 2. Real topological graph of Aethelgard (`SpatialTopologyNetwork`): 20 biomes, 30 inter-biome passes differentiated by physical regime, 162 locations, and initial inhabitant count per biome.*

### 3.2. Procedural Visual Representation of the Environment

The web laboratory and REST API (`/api/avatar`, `/api/location/image`) deterministically synthesize SVG vector assets from each character's and room's ontology via [`core/visual_assets.py`](../../../core/visual_assets.py) (mirrored client-side in [`web/avatars_svg.js`](../../../web/avatars_svg.js)). **Figure 3** showcases a real selection of 6 key protagonists (innkeeper, baker, cook, customs appraiser, herbalist, and sentinel) alongside 6 iconic locations spanning the valley, quarry, coast, and alpine peaks.

![Real procedural visual assets of Aethelgard](images/fig05_activos_visuales_aethelgard.svg)

*Figure 3. SVG portraits and room vignettes generated directly by `core/visual_assets.py` from live catalog attributes (`core/data/world_catalog_npcs.json` and `core/world_catalog.py`).*

### 3.3. CogLOD Stratification, Factions, and Measured Engine Throughput

To simulate 205 inhabitants in real time without saturating the CPU, the engine uses **Cognitive Level of Detail (`core/cog_lod.py`)**, dynamically assigning each NPC to one of three tiers based on topological distance from the player's focus (Figure 4A):
* **Tier 1 (Active focus, 27 NPCs — 13.2%):** full per-tick simulation, emergent dialogue, and LLM inference priority.
* **Tier 2 (Adjacent biomes, 68 NPCs — 33.2%):** GOAP evaluation with lossless circadian-regime memoization and coupled homeostasis.
* **Tier 3 (Statistical background, 110 NPCs — 53.7%):** movement updates every 4 ticks and `O(1)` background progression.

Through empirical profiling with `cProfile` and `tracemalloc` across **480 ticks (5 simulated days)**, we identified and eliminated three critical bottlenecks (Block 1, commit `ed3671b`): (a) lossless memoization of `UtilityGOAPPlanner.choose_action()` for non-hydrated NPCs and bypassing the phobic check loop when no phobias are defined (~69% of initial CPU); (b) `@lru_cache(maxsize=16384)` on `normalize_spanish()` and `stem_spanish_token()`, plus precomputation of adjacent biomes inside `_refresh_cog_lod_tiers()`; and (c) strict enforcement of `lazy_embed=True` on routine tick events to defer ONNX inference to vectorized on-demand batches. The measured outcome appears in **Figure 4B**: a **4.8×** speedup on the baseline population (`5.49 → 1.14 ms/tick`) and **2.5×–3.0×** in full simulation with 8 hydrated agents and active market (`14.28 → 4.73–5.80 ms/tick`), within a **~42 MB RAM** footprint.

![CogLOD stratification, political factions, and measured per-tick performance gain](images/fig04_ecosistema_poblacional_coglod_facciones.svg)

*Figure 4. (A) Actual distribution of Aethelgard's 205 inhabitants across CogLOD tiers and the 4 political factions (`GovernanceEngine`). (B) Mean per-tick latency measured before and after Block 1 optimizations over 480 ticks (5 full days).*

---

## 4. Synthesis of Empirical Evidence: 91-Day Evaluation and 20 Benchmarks

### 4.1. Decoupled Cortex v40 vs. *Full-History Prompt Stuffing* (1 to 91 Days)

To validate the project's central hypothesis quantitatively without tautological tests, [`ComparativeArchitectureEvaluator`](../../../experiments/comparative_llm_eval.py) runs a longitudinal scenario spanning **91 simulated days (8,806 ticks)** accumulating realistic background noise (work shifts, travel, trades, assemblies, dynamic births, secrets, and health/justice incidents) and evaluates **12 cross-cutting queries** across five horizons (Days 1, 7, 14, 30, and 91). Exact results saved in [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json) are plotted in **Figure 5**.

![Longitudinal comparative evaluation from Day 1 to Day 91 — Accuracy and token cost](images/fig03_comparativa_91_dias_tokens_precision.svg)

*Figure 5. Empirical comparison from Day 1 to Day 91 (`data/comparative_eval_report.json`): (A) sustained 100% accuracy (12/12) for Decoupled Cortex v40 versus collapse to 25% (3/12) for Full-History 4K and 8K; (B) nearly constant token budget (~565 tokens) versus linear explosion of uncapped full history (50,359 tokens on Day 91, 98.9% savings).*

Two findings warrant particular scientific emphasis:
1. **Immunity to temporal horizon:** between Day 1 and Day 91 (a **42.7×** expansion in raw history length), v40's mean cost per query rises by only **+9.9%** (`513.8 → 564.9` tokens), sustaining `12/12` accuracy across all five horizons.
2. **Dual failure of *prompt stuffing*:** even on Day 1, *Full-History* achieves only `8/12` (67%) because it lacks bi-temporal `as_of(tick)` semantics and 2nd-order ToM belief isolation; by Day 7, the 4K window begins truncating critical landmarks (dropping to `3/12`, 25%), and by Day 91 even an 8K window suffers the exact same collapse (`3/12`, 25%).

### 4.2. Suite of 20 Reproducible Scientific Benchmarks

Every codebase change is audited via the [`experiments/benchmarks/`](../../../experiments/benchmarks/) package (`python -m experiments.benchmarks`), organized into three thematic modules validating **20 non-tautological scientific properties**:

| Module | Included Benchmarks (#1 through #20) | Audited Dimension | Result |
|---|---|---|---|
| [`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py) | `#1` Bi-Temporal `as_of`, `#2` 5-Channel RRF vs. Lexical, `#3` ToM Contradiction + 2nd-order Sally-Anne, `#4` Fast Decision Gate (latency & savings), `#5` Personality drift & sleep, `#6` CogLOD 205-NPC scalability | Retention, MRR/Recall@K precision, ToM F1, S1 latency, and throughput | **6/6 PASS** |
| [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py) | `#7` Longitudinal gratitude (weeks), `#8` Fraud & guild rumor, `#9` Treatise→Market, `#10` D2A/Hobby/Aspiration/Diary, `#11` Autonomous study + ExpeL, `#12` Emergent dialogue + ONNX 384d, `#13` LongMemEval/LoCoMo 20Q + Multi-seed ablation + HTN, `#14` Phase 5 longitudinal stability | Continual learning, documentary closed loop, channel ablation, and multi-week stability | **8/8 PASS** |
| [`society_benchmarks.py`](../../../experiments/benchmarks/society_benchmarks.py) | `#15` Climate→Market + Bilateral trade + Loans, `#16` Assemblies, laws, boycott & SQLite, `#17` Genealogy, weddings, births, mentorship & SQLite, `#18` Infidelity, 2nd-order ToM, exposure & family bias, `#19` Healers, guards, fines & detentions, `#20` Decoupled vs. Full-History comparison | Economic, political, demographic, social, judicial emergence, and external comparative validity | **6/6 PASS** |

---

## 5. Software Engineering, Modularity, and Reproducibility

A compelling cognitive architecture loses scientific value if its underlying implementation is monolithic, brittle, or impossible to audit. Accordingly, before freezing the experimental testbed we executed three systematic audit and refactoring blocks (`ed3671b`, `3d257f1`, `f144793`), summarized in the module diagram below:

```mermaid
flowchart LR
    subgraph Entrypoints["Entrypoints (O(1) Dispatch)"]
        SRV["server.py (234 L)"] --> ROUTES["core/api_routes.py (36 GET + 36 POST)"]
        CLI["main.py (139 L)"] --> CMDS["core/cli_commands.py (CLI_COMMAND_HANDLERS)"]
        INSP["inspect_brain.py"]
    end

    subgraph Facade["Modular Core (Facade + Services)"]
        WS["core/world_server.py (538 L)"]
        WS --> S1["services/chat_service.py"]
        WS --> S2["services/agent_brain_service.py"]
        WS --> S3["services/economy_politics_service.py"]
        WS --> CAT["world_catalog.py + data/world_catalog_npcs.json"]
        WS --> SIM["autonomous_simulation.py + autonomy_engine.py"]
        WS --> SOC["governance + kinship + bonds + secrets + health_justice"]
    end

    subgraph MemoryBench["Memory & Evaluation"]
        MEM["memory/ (6-Modal Cortex, RRF/ONNX, Dreaming)"]
        BENCH["experiments/benchmarks/ (20 Benchmarks)"]
        TESTS["tests/ (67 Pytest Tests)"]
    end

    subgraph WebUI["Modular Frontend (0 inline CSS/JS)"]
        HTML["web/index.html (1,793 L)"]
        HTML --> CSS["styles.css"]
        HTML --> JS["offline_data + avatars_svg + app + brain_modal + lab_ui + cartography_engine"]
    end

    ROUTES --> WS
    CMDS --> WS
    WS --> MEM
    BENCH --> WS
    SRV --> HTML
```

Key engineering quality milestones verified in the repository include:
* **Elimination of monoliths:** `core/world_catalog.py` shrank from 5,302 to **434 lines** (−91.8%); `web/index.html` from 7,323 to **1,793 lines** (−75.5%, with 0 inline CSS/JS and statically verified resolution of 100% of `onclick` handlers); `core/world_server.py` from 1,810 to **538 lines** (−70.3%); `server.py` from 833 to **234 lines** (−71.9%); `main.py` from 942 to **139 lines** (−85.2%); and `experiments/benchmarks.py` (1,756 L) was reorganized into a modular package.
* **Security, concurrency, and hygiene:** strict protection against *path traversal* and arbitrary file extensions on `/api/persistence/*`, LLM HTTP I/O decoupled from the global `state_lock`, **0 silent `except ...: pass` blocks** across all 95 `.py` files, and active-record-preserving caps/pruning across all historical collections for multi-year horizons.
* **Immediate reproducibility:** `pip install -r requirements.txt` followed by `python -m pytest` reproduces all **67 tests** (across 14 modules, including all **20 benchmarks** and the *Cognitive Seeding* suite) without requiring cloud services or external API keys.

---

## 6. Roadmap of the Scientific Article Series

This Article 01 establishes the overall framework. The five subsequent articles dissect each subsystem at the level of algorithms, data structures, live execution traces, and statistical evaluation:
* **[Article 02](02_cortex_6modal_bitemporal_core_memory_rrf.md):** 6-Modal Cortex, Bi-Temporal Memory, Core Memory (Letta), 5-Channel RRF (ONNX 384d + BM25 + Spreading Activation + A-MEM), and multi-seed ablation study. *(Published)*
* **[Article 03](03_fast_decision_gating_sistema12_enrutador_dual_llm.md):** Sub-millisecond *Fast Decision Gating*, System 1 / System 2 dual architecture, and Local Dual-LLM Router (`Gemma 4 E2B` + `LFM3 1.7B`). *(Published)*
* **[Article 04](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md):** D2A + Utility GOAP + HTN + ExpeL/Reflexion autonomy, sleep-time consolidation (*Dreaming*), 4-layer documentary ingestion, and Cognitive LOD (`19.54×`). *(Published)*
* **[Article 05](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md):** Emergent society: climate→market economy, 4-faction governance, 3-generation genealogy, living demography, 5D bonds, 2nd-order ToM secrets, community healthcare, and regional justice (`8/8` benchmarks PASS). *(Published)*
* **[Article 06](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md):** 91-day comparative evaluation (`98.9%` savings), full suite of `20/20` scientific benchmarks, paired `90`-day simulations with local LLMs, CPU/RAM/SQLite profiling (`cProfile`/`tracemalloc`/`WAL`), `67`-test engineering audit, and reproducibility protocol. *(Published — Complete 6/6 Series)*
* **[Case-Study Sub-Series · El Salón de las Rosas (`6/6`)](salon_de_las_rosas/README.md):** Longitudinal `90`-day (`8,640`-tick) empirical study of a full nocturnal room (`casa_meretrices`) and its `5` residents under 8-layer *Cognitive Seeding* (`15/15` live semantic recall on `Gemma 4 E2B`). *(Published)*

---

## 7. Bibliographic References

All references below have been cross-checked and indexed in the laboratory's documentary compendium ([`fuentes_memoria_npc.txt`](../../../fuentes_memoria_npc.txt)):

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* arXiv:2304.03442. https://arxiv.org/abs/2304.03442
2. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
3. **Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024).** *Large Language Models and Games: A Survey and Roadmap.* arXiv:2402.18659. https://arxiv.org/abs/2402.18659
4. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
5. **Mian et al. (2026).** *LLM-Based NPCs in Video Games: A Systematic Mapping Study.* arXiv:2611.05427. https://arxiv.org/abs/2611.05427
6. **Molino et al. (2026).** *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine.* arXiv:2611.11064. https://arxiv.org/abs/2611.11064
7. **Bhardwaj et al. (2026).** *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane.* arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1
8. **Letta / UC Berkeley (2024–2026).** *Agent Memory: How to Build Agents That Learn and Remember* & *Memory Blocks (Core Memory) / Dreaming Documentation.* https://www.letta.com/blog/agent-memory/ · https://docs.letta.com/v1-sdk/memory/memory-blocks · https://docs.letta.com/configuration/memory
9. **Monigatti, L. (2024).** *Virtual Context Management with MemGPT and Letta.* https://www.leoniemonigatti.com/blog/memgpt.html
10. **Mem0 AI (2025).** *mem0: The Memory Layer for AI Agents.* GitHub Repository. https://github.com/mem0ai/mem0
11. **Zep AI (2024–2025).** *Introducing Zep & Graphiti Temporal Knowledge Graph Strategy.* https://www.getzep.com/blog/introducing-zep-memory-ai/ · https://www.getzep.com/blog/announcing-a-new-direction-for-zeps-open-source-strategy/
12. **Scitrera / MemoryLayer (2025–2026).** *MemoryLayer: Memory Infrastructure for AI Agents.* https://github.com/scitrera/memorylayer · https://memorylayer.ai/
13. **Vectorize.io (2026).** *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers (Fast Decision Gating).* https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models
14. **MemoryLake (2026).** *Persistent AI Memory for Games & 9 Best Memory Systems for AI Game NPCs & Worlds in 2026.* https://www.memorylake.ai/solutions/games · https://www.memorylake.ai/en/blogs/best-memory-systems-for-ai-game-npcs-and-worlds
15. **Wang, Y., Chen, Y., Zhong, F., Ma, L., & Wang, Y. (2024).** *Simulating Human-like Daily Activities with Desire-driven Autonomy (D2A).* ICLR / arXiv:2412.06435. https://arxiv.org/abs/2412.06435
16. **Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023).** *Humanoid Agents: Platform for Simulating Human-like Generative Agents.* arXiv:2310.05418. https://arxiv.org/abs/2310.05418
17. **Vezhnevets, A. S., et al. (Google DeepMind, 2023).** *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia.* arXiv:2312.03664. https://arxiv.org/abs/2312.03664
18. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691
19. **Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023).** *CoALA: Cognitive Architectures for Language Agents.* TMLR / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
20. **Kaiya, Z., et al. (2023).** *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions.* arXiv:2310.02172. https://arxiv.org/abs/2310.02172
21. **Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2023).** *ExpeL: LLM Agents Are Experiential Learners.* AAAI / arXiv:2308.10144. https://arxiv.org/abs/2308.10144
22. **Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023).** *Reflexion: Language Agents with Verbal Reinforcement Learning.* NeurIPS / arXiv:2303.11366. https://arxiv.org/abs/2303.11366
23. **Jiménez Gutiérrez, B., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025).** *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2).* arXiv:2502.14802. https://arxiv.org/abs/2502.14802
24. **Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025).** *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory.* arXiv:2504.19413. https://arxiv.org/abs/2504.19413
25. **Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025).** *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956. https://arxiv.org/abs/2501.13956
26. **Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024).** *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.* ICLR / arXiv:2410.10813. https://arxiv.org/abs/2410.10813
27. **Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024).** *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo).* ACL / arXiv:2402.17753. https://arxiv.org/abs/2402.17753
28. **Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024).** *Generative Agent Simulations of 1,000 People.* arXiv:2411.10109. https://arxiv.org/abs/2411.10109
29. **Supermemory AI (2025–2026).** *Memory Engine for AI: A Brain-Inspired Design.* https://supermemory.ai/blog/memory-engine/ · https://github.com/supermemoryai/supermemory
30. **Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025).** *A-MEM: Agentic Memory for LLM Agents.* arXiv:2502.12110. https://arxiv.org/abs/2502.12110
