<div align="center">

# 🧠 NPC Cognitive Lab — Multi-Era Engine v2.0 (Aethelgard & Beyond)

**Scientific Testbed for Autonomous Civilizations, Open-Ended Invention & Generational History on Decoupled Cognitive Memory**

🌐 **Language:** [🇪🇸 Español](README.md) · 🇬🇧 **English** · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

[![Visitors](https://visitor-badge.laobi.icu/badge?page_id=npc-cognitive-lab-aethelgard-v40&left_text=Visitors)](https://visitor-badge.laobi.icu)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)
[![Tests](https://img.shields.io/badge/Pytest-117%2B%20PASS-22c55e)](tests/)
[![Benchmarks](https://img.shields.io/badge/v1%20Benchmarks-20%2F20%20PASS-0ea5e9)](experiments/benchmarks/)
[![v2 Experiments](https://img.shields.io/badge/v2%20Experiments-2%2F2%20PASS-f59e0b)](experiments/v2_experiments.py)
[![Articles](https://img.shields.io/badge/Scientific%20Articles-12%20Articles%20(ES%2FEN%2FFR%2FDE)-22c55e)](docs/articles/en/README.md)
[![LLM](https://img.shields.io/badge/Local%20LLM-Dual%20Router%20(Gemma%204%20%2B%20LFM3)-a855f7)](core/llm_client.py)

</div>

---

## 🚀 What's New in Engine v2.0 (Blocks 0–8)

* **Decoupled Multi-Era Engine (`core/era_engine.py`):** 4 JSON-driven eras (`antiquity_100ce`, `aethelgard_medieval`, `contemporary_2026`, `future_2500`) with era-native currencies, calendars, factions, travel profiles, and media diffusion.
* **Open-Ended Autonomous Science & Invention (`core/open_invention_generator.py`, `core/science_autonomy.py`):** no hardcoded tech tree; NPCs sense real world needs, synthesize recursive materials, compose typed-port machines, iterate `v1 → v2 → v3` with competitive obsolescence, register emergent goods in `CityResourceMarket`, and adopt them for measurable gameplay benefits.
* **Causal History, 7-Layer Continuity & Multiscale Compression (`core/world_history.py`, `core/generational_continuity.py`, `core/multiscale_engine.py`):** sustainable multi-century demography, generational legacies, distance-scaled non-deterministic era transitions, sandboxed DSL physics rules, and live **Multi-Society Trade & Diplomacy**.
* **v2 Observability Dashboard, Seed Comparator & Live SSE (`/api/v2/*`):** tech lineage `v1 → v2 → v3`, emergent materials gallery, causal history graph, twin-seed divergence lab (`/api/v2/compare_seeds`), real-time SSE stream (`/api/v2/stream`), cross-era SQLite fidelity, and XSS/SSRF/DoS hardening.

---

## 🎯 Overview

**NPC Cognitive Lab (Aethelgard v40)** is a *local-first* experimental platform demonstrating how non-player characters (NPCs) built on **LLM-decoupled cognitive memory** maintain biographical, social, economic, and political coherence across **simulated months (91+ days)** while using only **~565 tokens per query** (**98.9% token reduction** compared to full-history prompt stuffing), with zero memory collapse and running smoothly on consumer hardware.

The living world of **Aethelgard** brings together:
* **205 organic NPCs** with fixed identity, deep psyche (dreams, existential longings, rational fears, irrational phobias), **PAD** affect (*Pleasure–Arousal–Dominance*), 9 **D2A** homeostatic drives, and diurnal/nocturnal circadian schedules.
* **20 biomes**, **30 inter-biome passes** reactive to real-time microclimates, **162 locations** (public, commercial, and private with access control), and **100 buildable communal plots**.
* **Full SQLite persistence + JSON export** (`data/aethelgard.db`) for deterministic save/restore workflows.
* **Interactive Web Interface** featuring a panoramic 2D Fantasy Atlas, real-time Brain Inspector (epistemic/episodic Canvas graphs, Core Memory editor, bi-temporal facts, Cognitive Seeding), Circadian Observatory, and Phase 2–8 Scientific Lab.

---

## 🏗️ Cognitive Architecture & Modules (Phases 1–8)

### 1. Decoupled Memory Cortex (`memory/`)
* **6 structured modalities (`VanguardCognitiveCortex`):** `EVENT`, `DIALOGUE`, `FACT`, `REFLECTION`, `SKILL`, `ARCHIVAL`.
* **Bi-Temporal Memory (`bi_temporal.py`):** exact point-in-time queries (`as_of(tick)`) and non-destructive fact invalidation as world state evolves.
* **Self-Editing Core Memory (`core_memory.py`, `memory_tools.py`):** persistent `<persona>`, `<human>`, `<active_task>`, `<scratchpad>`, and `<skills>` blocks updated autonomously by the agent via `<memory_ops>`.
* **5-Channel Hybrid RRF Retrieval (`embeddings.py`):** *Reciprocal Rank Fusion* combining:
  1. Dense vector cosine similarity (**CPU ONNX 384d** `paraphrase-multilingual-MiniLM-L12-v2` via `fastembed`, with automatic fallback to a 256d NumPy dense projection).
  2. **Okapi BM25** with cached Spanish normalization and stemming (`@lru_cache`).
  3. Multi-hop **Spreading Activation** over the entity-relation graph.
  4. Temporal decay (*recency*) and **PAD** affective congruence, reinforced by retrospective **A-MEM** associative links.
* **Fast Decision Gate (`core/decision_gating.py`):** resolves factual lookups, procedural skills, and ethical boundaries in **< 1 ms and 0 tokens**, escalating to the LLM only for open-ended or deliberative exchanges.
* **4-Layer Book Ingestion (`knowledge_ingestion.py`) & Sleep Consolidation (`dreaming.py`):** reading a treatise extracts semantic triplets, compiles executable *Voyager*-style skills (`ExecutableSkill`), archives the text, registers real artisan goods on the market, and consolidates mastery overnight.

### 2. Autonomy, Economy, Politics, Kinship & Civic Order (`core/`)
* **D2A + Utility GOAP + HTN + ExpeL/Reflexion (`autonomy_engine.py`, `planner.py`, `experiential_learning.py`):** dynamic scoring across 9 competing goals, experiential lesson distillation after successes/setbacks, and **Cognitive LOD (Tiers 1–3)** scaling across all 205 NPCs.
* **Territorial Economy & Emergent Governance (`governance_engine.py`, `agency_tools.py`, `resource_market.py`):** 4 political factions, climate-induced route blockages coupled to market scarcity/prices, bilateral NPC↔NPC trade, formal contracts, timed loans, autonomous communal construction, and rational assembly voting (taxes, tariffs, subsidies, price caps, and guild boycotts).
* **Family, Demography, Social Bonds & Secrets (`kinship_engine.py`, `social_bonds_engine.py`, `secrets_and_drama_engine.py`):** real 3-generation genealogy (parents, children, siblings, grandparents, grandchildren, aunts/uncles, nieces/nephews, cousins, in-laws), anti-consanguinity checks, bi-temporal marriages/divorces, dynamic births of new NPCs (`lab` and `realistic` demography modes with optional mortality/inheritance), skill mentorship, extramarital affairs governed by **2nd-order Theory of Mind** (witnesses, selective gossip leaks, exposure), and seasonal festivals.
* **Health & Regional Justice (`health_justice_engine.py`):** autonomous healers diagnosing and treating ailments plus regional guards investigating crime reports, levying treasury fines, and enforcing temporary detentions.

### 3. Local Dual-Model LLM Router (`core/llm_client.py`)
* Compatible with **LM Studio** (or any OpenAI-compatible local endpoint at `http://localhost:1234/v1`).
* Automatic task-aware routing:
  * **Primary Model** (e.g., `google/gemma-4-e2b`): primary room dialogue, ToM whispers, and System 2 deliberation.
  * **Fast Model** (e.g., `lfm3-1.7b`): secondary speakers, spontaneous NPC↔NPC dialogues, dreaming, ExpeL reflections, and structured JSON extraction (~4× faster on CPU).
* **Native anti-thrashing:** queries `/api/v0/models` to verify which models are actively `loaded` in RAM before routing, preventing disk swap loops. Falls back seamlessly to the cognitive heuristic engine when offline.

---

## 📊 Verified Empirical Results

### 91-Day Multi-Horizon Comparative Evaluation (`data/comparative_eval_report.json`)
Reproducible benchmark across 12 cross-cutting queries (long-term episodic recall, 0-token alerts, treatise-derived skills, `as_of` bi-temporal queries, assembly laws, kinship, 2nd-order ToM secrets, and health/justice):

| Horizon | Decoupled Cortex v40 (Pass) | Avg Tokens/Query (v40) | Full-History 4K (Pass) | Full-History 8K (Pass) | Uncapped History (Tokens) | Token Savings |
|---|---:|---:|---:|---:|---:|---:|
| **Day 1** (`T-166`) | **12/12 (100%)** | 513.8 | 8/12 (67%) | 8/12 (67%) | 1,180.3 | **56.5%** |
| **Day 7** (`T-742`) | **12/12 (100%)** | 542.9 | 3/12 (25%) | 8/12 (67%) | 4,448.5 | **87.8%** |
| **Day 14** (`T-1414`) | **12/12 (100%)** | 556.2 | 3/12 (25%) | 6/12 (50%) | 8,271.6 | **93.3%** |
| **Day 30** (`T-2950`) | **12/12 (100%)** | 563.5 | 4/12 (33%) | 4/12 (33%) | 17,044.9 | **96.7%** |
| **Day 91** (`T-8806`) | **12/12 (100%)** | **564.9** | 3/12 (25%) | 3/12 (25%) | 50,359.2 | **98.9%** |

### Performance & Engineering Quality
* **205-NPC Simulation (480 ticks = 5 days):** `1.14 ms/tick` baseline population and **`4.7–5.8 ms/tick`** with hydrated agents + territorial market + Phases 1–8 active (~42 MB RAM).
* **Non-blocking HTTP concurrency:** local LLM network I/O runs outside the global `state_lock`, keeping concurrent web UI reads responsive during long generations.
* **Automated verification:** **67/67 `pytest` tests passing** (`14` modules) and **20/20 scientific benchmarks PASS**.

---

## 📚 Scientific Article Series

In-depth scientific documentation of the project (**fully localized in 4 languages: [🇪🇸 Español](docs/articles/README.md) · 🇬🇧 English · [🇫🇷 Français](docs/articles/fr/README.md) · [🇩🇪 Deutsch](docs/articles/de/README.md)**), complete with localized SVG vector figures generated directly from simulator telemetry, architecture diagrams, exact source-code traceability, and full primary-source bibliographies ([view full English series index](docs/articles/en/README.md)):

| # | Article | Primary Scope | Status |
|---:|---|---|---|
| **01** | [**Introduction: Decoupled Cognitive Architecture for Large-Scale Living Worlds (Aethelgard v40)**](docs/articles/en/01_introduccion_arquitectura_cognitiva_desacoplada.md) | Stochastic amnesia problem, 5-layer system blueprint, 20-biome / 205-NPC topology, 91-day empirical results (98.9% token savings), performance optimization & modular engineering + 30 scientific references. | ✅ Published |
| **02** | [**6-Modal Memory Cortex, Bi-Temporal Store, Core Memory & 5-Channel Hybrid RRF Retrieval**](docs/articles/en/02_cortex_6modal_bitemporal_core_memory_rrf.md) | `VanguardCognitiveCortex`, `as_of(tick)`, `<memory_ops>` (Letta), ONNX 384d + BM25 + Spreading Activation + A-MEM, *Dreaming*, 5-seed ablation (`0.9038`) & LongMemEval (`19/20`) + 34 references. | ✅ Published |
| **03** | [**Sub-Millisecond Fast Decision Gating, System 1/System 2 & Local Dual-LLM Routing**](docs/articles/en/03_fast_decision_gating_sistema12_enrutador_dual_llm.md) | `FastDecisionGate` (`p50=0.045 ms`, `0 tok`), lock-free HTTP I/O, `reasoning_effort="none"`, 90-day paired simulation (Run 1 vs. Run 2 vs. Heuristic) & live `Gemma 4` proof (`4/4` vs. `0/4`) + 27 references. | ✅ Published |
| **04** | [**D2A Desire-Driven Autonomy, Utility GOAP, HTN, ExpeL/Reflexion, Dreaming & CogLOD Scaling**](docs/articles/en/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) | 9 D2A drives (`72h`), 9 GOAP goals + 7 phobic archetypes, HTN (`5/5`), study→market→anti-inflation mastery (`12d`), *Dreaming* (`30d`) & `CogLOD` + memoization (`78.43%`, **`19.54×`**) + 8 SVGs, 4 Mermaid & 34 references. | ✅ Published |
| **05** | [**Emergent Society: Territorial Economy, Governance, 3G Kinship, 2nd-Order ToM Secrets & Health/Justice**](docs/articles/en/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) | Climate→market (`7d`, `−29.7%` peak), 4 factions + `6×8` parliament, 5-tier reputation + `0%`/`10%` loans, 3G genealogy + `3yr` demography, 5D bonds (`78→603`), nepotism, *Voyager* mentorship (`65%`), *Sally–Anne* ToM, healers (`6`) & guards (`18`) · `8/8` PASS + 10 SVGs, 5 Mermaid & 36 references. | ✅ Published |
| **06** | [**91-Day Experimental Evaluation, 20 Scientific Benchmarks, 90-Day Paired Runs, Profiling & Reproducibility**](docs/articles/en/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) | **Flagship Article (6/6):** `91d` (`12/12`, **`98.9%`** savings), `20/20` benchmarks, *LongMemEval* `19/20` + 5-seed ablation, `90d` Run 1 vs. Run 2 (`4/4` vs. `0/4` live), `cProfile` (`3.39 ms/t`), `tracemalloc` (`4.02 MB`), `SQLite WAL` `30d` (`1.64 MB`), `67` tests & `v41–v45` roadmap + **12 SVGs, 7 Mermaid & 44 refs**. | ✅ Published |

> 🌹 **Advanced 90-Day Cognitive Seeding Case-Study Sub-Series (`6/6`) · [El Salón de las Rosas (`casa_meretrices`)](docs/articles/en/salon_de_las_rosas/README.md):** [00 Room Master Study](docs/articles/en/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [01 Madame Margot](docs/articles/en/salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · [02 Rosalía (Corte Real 21)](docs/articles/en/salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · [03 Celina (Emergent Roaming)](docs/articles/en/salon_de_las_rosas/03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) · [04 Viviana (Acoustic Lute Shield)](docs/articles/en/salon_de_las_rosas/04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) · [05 Mirabel (Jasmine Tea & Confidences)](docs/articles/en/salon_de_las_rosas/05_mirabel_danza_confidencias_y_cronica_90dias.md) — `15/15` (`100%`) live semantic recall in `Gemma 4 E2B` (`-73.0%` prompt tokens) vs. `4/15` (`26.7%`) for *Full-History 4K* (`6` editorial PNG covers + `21` localized SVGs).

---

## 📁 Modular Project Structure

```text
NPC/
├── server.py                     # HTTP/REST server (O(1) dispatch + fine-grained locking + path safety)
├── main.py                       # Interactive CLI (O(1) dispatch via core/cli_commands.py)
├── inspect_brain.py              # Quick terminal NPC brain inspector
├── requirements.txt              # Reproducible dependencies (Python 3.10+)
├── docs/
│   └── articles/                 # 12 scientific articles in 4 languages (ES/EN/FR/DE) + 264 SVGs/12 PNGs
├── core/
│   ├── world_server.py           # Main WorldServer facade (delegates to core/services/)
│   ├── api_routes.py             # Explicit REST route tables (36 GET + 36 POST)
│   ├── cli_commands.py           # CLI command dispatch table (CLI_COMMAND_HANDLERS)
│   ├── world_catalog.py          # Loader for 20 biomes, 162 locations, 100 plots & 205 NPCs
│   ├── data/
│   │   └── world_catalog_npcs.json  # Isolated JSON catalog of all 205 organic NPCs
│   ├── services/                 # Cohesive services extracted from WorldServer
│   │   ├── chat_service.py
│   │   ├── agent_brain_service.py
│   │   └── economy_politics_service.py
│   ├── autonomy_engine.py        # Utility GOAP + D2A + phobic avoidance
│   ├── autonomous_simulation.py  # CogLOD Tier 1–3 population simulation loop
│   ├── llm_client.py             # Local LLM client + Dual Router (Gemma 4 + LFM3)
│   ├── decision_gating.py        # Fast Decision Gate (<1 ms, 0 tokens)
│   ├── governance_engine.py      # Factions, laws, taxes, assemblies & boycotts
│   ├── kinship_engine.py         # 3-generation genealogy, marriages & dynamic births
│   ├── social_bonds_engine.py    # Affection, romance, rivalry & Voyager mentorship
│   ├── secrets_and_drama_engine.py  # Secrets, witnesses & 2nd-order ToM
│   ├── health_justice_engine.py  # Healers, outbreaks, guards, fines & detentions
│   └── ...                       # Psyche, PAD, HTN, economy, SQLite persistence, etc.
├── memory/                       # 6-modal Cortex, Bi-Temporal, Core Memory, RRF/ONNX, Dreaming
├── experiments/
│   ├── benchmarks/               # Modular package containing all 20 scientific benchmarks
│   ├── ablation_and_external_eval.py  # LongMemEval/LoCoMo (20Q) + multi-seed ablation
│   └── comparative_llm_eval.py   # Multi-horizon comparative evaluator (up to 91+ days)
├── web/                          # Modular frontend (zero inline scripts/styles)
│   ├── index.html                # Pure HTML markup
│   ├── styles.css                # Stylesheet
│   ├── offline_data.js           # Global state & offline fallback catalog
│   ├── avatars_svg.js            # Procedural SVG avatars & location badges
│   ├── app.js                    # Simulation, map, chat, census, LLM console & observatory
│   ├── brain_modal.js            # Brain Inspector, Canvas graphs & Cognitive Seeding
│   ├── lab_ui.js                 # Phase 2–8 Scientific Lab & Dual Router UI
│   └── cartography_engine.js     # Panoramic 2D Fantasy Atlas engine
└── tests/                        # 67 unit, integration, performance & security tests (14 modules)
```

---

## 🚀 Installation & Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```
*(Requires Python 3.10+. `fastembed` is optional: if absent, semantic retrieval gracefully falls back to the 256d NumPy dense projection + BM25.)*

### 2. Launch the Web Server & Interactive Lab
```bash
python server.py 8000
```
Open in your browser: **http://localhost:8000**

> **Optional LM Studio integration:** start the local server at `http://localhost:1234/v1` and load one or two models (e.g., `google/gemma-4-e2b` and `lfm3-1.7b`). When keeping both loaded simultaneously, disable *Auto-Evict* / exclusive on-demand loading in LM Studio to enable zero-swap dual routing.

### 3. Interactive CLI & Brain Inspector
```bash
# Full interactive console (use --no-llm for 100% deterministic offline mode)
python main.py --no-llm

# Inspect an NPC's full cognitive state in the terminal
python inspect_brain.py Valia
```

### 4. Run Tests & Scientific Benchmarks
```bash
# Run all 67 tests (Phases 1–8, security, concurrency, architecture, Cognitive Seeding & benchmarks)
python -m pytest

# Run all 20 scientific benchmarks directly
python -m experiments.benchmarks
```
