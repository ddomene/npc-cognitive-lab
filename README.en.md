<div align="center">

# 🧠 NPC Cognitive Lab — Multi-Era Engine v2.0 (Aethelgard & Beyond)

**Scientific Testbed for Autonomous Civilizations, Open-Ended Invention & Generational History on Decoupled Cognitive Memory**

🌐 **Language:** [🇪🇸 Español](README.md) · 🇬🇧 **English** · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

[![Visitors](https://visitor-badge.laobi.icu/badge?page_id=npc-cognitive-lab-aethelgard-v40&left_text=Visitors)](https://visitor-badge.laobi.icu)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)
[![Tests](https://img.shields.io/badge/Pytest-182%2F182%20PASS-22c55e)](tests/)
[![Benchmarks](https://img.shields.io/badge/v1%20Benchmarks-20%2F20%20PASS-0ea5e9)](experiments/benchmarks/)
[![v2 Experiments](https://img.shields.io/badge/v2%20Experiments-2%2F2%20PASS-f59e0b)](experiments/v2_experiments.py)
[![Historian](https://img.shields.io/badge/World%20Historian%20%C2%A716-Grounding%20100%25%20%C2%B7%208%2F8%20Metrics-3b82f6)](core/world_historian.py)
[![Articles](https://img.shields.io/badge/Scientific%20Articles-12%20Articles%20(ES%2FEN%2FFR%2FDE)-22c55e)](docs/articles/en/README.md)
[![LLM](https://img.shields.io/badge/Local%20LLM-Dual%20Router%20(Gemma%204%20%2B%20LFM3)-a855f7)](core/llm_client.py)

</div>

---

## 🚀 What's New in Engine v2.0 (Blocks 0–18 · Full Multi-Era & Emergent History)

* **Multi-Era Engine & 7 Declarative Worlds (`eras/`, `worlds/`, `core/era_engine.py`, `core/world_loader.py`):** 4 JSON era packages (`antiquity_100ce`, `aethelgard_medieval`, `contemporary_2026`, `future_2500`) and 7 dynamically loaded worlds/societies (`1..N` biomes, `0..E` passes, `1..M` locations, `0..K` plots), configurable calendars, end-to-end `world_seed` reproducibility, Modality A (`closed_era`) and Modality B (`continuous_evolution`).
* **The World Historian — Fact-Grounded Forensic Chronicles (`core/world_historian.py`, `core/historian_exporter.py`, `web/historian_studio.js`):** read-only observer over active and archived events across **6 levels** (global, living & deceased `✝` biographies, family histories with interactive **SVG family tree**, local, institutional, technological), **6 editorial styles**, strict causality vs. witness separation, *Objective Fact vs. Social Perceptions/Rumors* contrast, **mathematical anti-hallucination verifier** (`grounding_score = 1.0`) + optional LLM Fact-Checking Gate, **HTML5/Markdown/JSON export** for chronicles & single-event dossiers, and **8 formal PFC metric dimensions** (`/api/v2/pfc_metrics`).
* **Open Science, 7-Layer Generational Continuity & Rhythm-Invariant Multiscale (`core/science_invention_engine.py`, `core/generational_continuity.py`, `core/multiscale_engine.py`):** open-ended invention (`v1 → v2 → v3`, obsolescence, loss & rediscovery), era inheritance regimes with zero skill cloning (`zero_auto_cloned_skills=True`), physical monuments, conflicting family narratives (referenced in live chat), cultural practice genesis, organic institution lifecycle, 7 scales (`tick`, `day`, `week`, `month`, `year`, `decade`, `century`) with persistent annual accumulator, autonomous era voting (`adopt`/`debate`/`resist`), gradual regional coexistence, and **Multi-Society** hybridization & trade.

### ⚡ 60-Second Live Demo (World Historian Studio §16)
```bash
python server.py --port 8000 --seed 2026
```
1. Open **http://localhost:8000** and switch to **`📜 Historiador del Mundo (§16)`**.
2. Click **`⚡ Demo 1: Crisis → Ley → Rumor`** to run a live causal chain, click any `[evt_...]` citation, and compare *Objective Fact* vs. *Propaganda* (with one-click HTML/MD dossier export).
3. Click **`🏛️ Demo 2: 5 Generaciones (125a)`** to simulate 5 emergent generations (`0` contradictions, `0` broken causal edges), inspect **Family History** (SVG family tree), open deceased ancestors `✝`, or compare twin seeds via **`⚖️ Mundos Gemelos`**.
4. Or run headless in CLI: `python main.py --no-llm --seed 2026 --cmd "/demo five_generations"`.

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
* **Automated verification:** **182/182 `pytest` tests passing** (`35` modules), **20/20 v1 benchmarks PASS**, **2/2 v2 comparative experiments PASS** (`8/8` PFC metrics, `grounding_score = 1.0`, `3.5 ms/year` compressed), and wheel verified outside the repo.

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

## 🚀 Scientific Article Series v2 — Multi-Era Engine, Autonomous Science & Emergent History

New scientific series dedicated to **v2.0 architectural breakthroughs (Blocks 0–18)** paired with a **multi-horizon longitudinal study on Aethelgard** spanning from `90 days` (direct v1 baseline) up to `300 years` (**fully localized in 4 languages: [🇪🇸 Español](docs/articles_v2/README.md) · 🇬🇧 English · [🇫🇷 Français](docs/articles_v2/fr/README.md) · [🇩🇪 Deutsch](docs/articles_v2/de/README.md)**, with 43 localized SVGs per language — [view English Series v2 index](docs/articles_v2/en/README.md)):

| # | v2 Article | Key Innovations & Technical Scope (Blocks 0–18) | Status |
|---:|---|---|---|
| **V2-01** | [**From Medieval World to Universal Multi-Era Engine & 100% Declarative Topology**](docs/articles_v2/en/01_motor_multiepoca_y_topologia_declarativa.md) | `EraPackage`, `Scenario`, JSON world packages (`worlds/`) with non-static counts (`1..N` biomes), 4 eras (`100 CE`, `1200`, `2026`, `2500`) + 3 neighboring societies, continuous `switch_era()` migration & gradual regional coexistence. | ✅ Published |
| **V2-02** | [**Causal History, Divergent Perceptions & 7-Layer Generational Continuity**](docs/articles_v2/en/02_historia_causal_percepciones_y_continuidad_generacional.md) | `WorldHistoryEngine` (causal DAG, non-destructive archive, graduated certainty & diverse sources), Objective Fact vs. Rumor/Propaganda with real impact, non-cloning inheritance (`SkillLibrary`), monuments with author-forgetting & conflicting family narratives. | ✅ Published |
| **V2-03** | [**Autonomous Science, Composable Invention & World-Rule Sandbox DSL**](docs/articles_v2/en/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) | 3-layer deterministic physics, 8-phase scientific cycle (falsification & trials), `OpenInventionGenerator`, `CityResourceMarket` adoption, obsolescence/rediscovery & `world_rules_dsl.py` (4 sandbox gates & cumulative energy conservation). | ✅ Published |
| **V2-04** | [**Multiscale Simulation, Non-Deterministic Era Transitions & Multi-Society Ecosystem**](docs/articles_v2/en/04_simulacion_multiescala_transiciones_y_multi_sociedad.md) | `tick → day → week → month → year → decade → century` with annual-pulse invariance (`53×week == 1×year`), autonomous era deliberation, asynchronous inter-society era lag, trade/royalties/embargoes, tech hybridization & collapse diaspora. | ✅ Published |
| **V2-05** | [**The World Historian (§16): Forensic Chronicles, Anti-Hallucination & Interactive Studio**](docs/articles_v2/en/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) | Strict read-only observer across 6 levels & 6 styles, causality vs. mere presence (`witnesses`), exportable dossiers (`.html`/`.md`/`.json`), mathematical Fact-Checking Gate (`grounding = 100%`), lock-free LLM polish & Web Studio + CLI. | ✅ Published |
| **V2-06** | [**PFC §18 Evaluation, Production Engineering & Forensic Security Audit**](docs/articles_v2/en/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) | 4-regime scientific comparison, all 8 PFC §18.1 dimensions, SSE streaming, wheel packaging + CI, and security hardening post-mortem (Blocks 7, 9 & 18: SVG XSS + CSP, composite SQLite PKs, SSRF/CRLF, `data-*` DOM XSS, `182/182` tests). | ✅ Published |

> ⏳ **Longitudinal Case-Study Sub-Series on Aethelgard (`6/6`) · [v2 vs. v1 Across Increasing Time Horizons](docs/articles_v2/en/estudios_longitudinales/README.md):** [**CS-00** Baseline Protocol (`T=0`) ✅](docs/articles_v2/en/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [**CS-01** `90 Days` (V2 vs. V1) ✅](docs/articles_v2/en/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [**CS-02** `1 Year` (`week`/`month`/`year` invariance) ✅](docs/articles_v2/en/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [**CS-03** `25 Years` (1 generation, 7-layer inheritance) ✅](docs/articles_v2/en/estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) · [**CS-04** `125 Years` (5 generations, monuments & rediscovery) ✅](docs/articles_v2/en/estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [**CS-05** `300 Years` (3 centuries, `96.6%` twin-world divergence, cold archive & multi-society) ✅](docs/articles_v2/en/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) — Status: **`✅ Complete in all 4 languages: 🇪🇸, 🇬🇧, 🇫🇷 & 🇩🇪 (12/12 Series V2 · 172 localized SVGs)`**.

---

## 📁 Modular Project Structure

```text
NPC/
├── server.py                     # HTTP/REST server (O(1) dispatch + fine-grained locking + path safety)
├── main.py                       # Interactive CLI (O(1) dispatch via core/cli_commands.py)
├── inspect_brain.py              # Quick terminal NPC brain inspector
├── requirements.txt              # Reproducible dependencies (Python 3.10+)
├── docs/
│   ├── articles/                 # Series v1: 12 scientific articles in 4 languages (ES/EN/FR/DE) + 264 SVGs/12 PNGs
│   └── articles_v2/              # Series v2: 6 core articles + 6 longitudinal studies on Aethelgard (90d→300y)
├── eras/                         # 4 era JSON packages (100 CE, 1200, 2026, 2500)
├── worlds/                       # 7 declarative worlds & societies (biomes, passes, locations, plots, NPCs)
├── core/
│   ├── world_server.py           # Main WorldServer facade (<600 lines; delegates to core/services/)
│   ├── api_routes.py             # Explicit REST route tables (36 GET + 36 POST v1 + 14 GET + 10 POST v2)
│   ├── cli_commands.py           # CLI dispatch table (/chronicle, /event, /demo, /pfc_metrics, /worlds...)
│   ├── world_history.py          # Non-destructive causal history with graduated certainty & perceptions
│   ├── world_historian.py        # Read-only World Historian (6 levels, 6 styles, anti-hallucination, 8 metrics)
│   ├── historian_exporter.py     # HTML5/Markdown/JSON exporter for chronicles & forensic dossiers
│   ├── generational_continuity.py # 7-layer continuity, monuments, conflicting narratives, culture & institutions
│   ├── multiscale_engine.py      # 7 scales (tick..century) with rhythm-invariant annual accumulator
│   ├── science_invention_engine.py # Open science, deterministic physics & composable invention
│   ├── multi_society_engine.py   # Divergent societies, hybridization, route conflicts & trade
│   ├── services/                 # chat_service, agent_brain_service, economy_politics_service, era_world_service
│   └── ...                       # GOAP, CogLOD, Dual LLM Router, Decision Gate, governance, kinship, health/justice
├── memory/                       # 6-modal Cortex, Bi-Temporal, Core Memory, RRF/ONNX, Dreaming, SQLite WAL
├── experiments/
│   ├── benchmarks/               # Modular package containing all 20 v1 scientific benchmarks
│   ├── v2_experiments.py         # v2 comparative suite (4 science regimes + 4 eras + 5 generations)
│   ├── v2_aethelgard_longitudinal.py  # Reproducible v2 longitudinal study (`T=0` → `300` years + Twin Worlds + Dual LLM)
│   ├── ablation_and_external_eval.py  # LongMemEval/LoCoMo (20Q) + multi-seed ablation
│   └── comparative_llm_eval.py   # Multi-horizon comparative evaluator (up to 91+ days)
├── web/                          # Modular frontend (zero inline scripts/styles)
│   ├── index.html                # Pure HTML markup (<2000 lines)
│   ├── styles.css                # Stylesheet
│   ├── offline_data.js           # Global state & offline fallback catalog
│   ├── avatars_svg.js            # Procedural SVG avatars & location badges
│   ├── app.js                    # Simulation, map, chat, census, LLM console & observatory
│   ├── brain_modal.js            # Brain Inspector, Canvas graphs & Cognitive Seeding
│   ├── lab_ui.js                 # Multi-era Phase 2–8 Scientific Lab & Dual Router UI
│   ├── v2_panel.js               # Engine v2 dashboard (eras, worlds/, multiscale, science, SSE)
│   ├── historian_studio.js       # World Historian Studio §16 (SVG family tree, causal graph, demos, export)
│   └── cartography_engine.js     # Dynamic 2D panoramic Atlas engine
└── tests/                        # 182 unit, integration, PFC, security & performance tests (35 modules)
```

---

## 🚀 Installation & Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```
*(Requires Python 3.10+. `fastembed` is optional: if absent, semantic retrieval gracefully falls back to the 256d NumPy dense projection + BM25.)*

### 2. Launch the Web Server & World Historian Studio
```bash
python server.py --port 8000
python server.py --scenario estacion_helios_2500 --seed 2500 --mode closed_era
```
Open in your browser: **http://localhost:8000**

> **Optional LM Studio integration:** start the local server at `http://localhost:1234/v1` and load one or two models (e.g., `google/gemma-4-e2b` and `lfm3-1.7b`). When keeping both loaded simultaneously, disable *Auto-Evict* / exclusive on-demand loading in LM Studio to enable zero-swap dual routing.

### 3. Interactive CLI & Brain Inspector
```bash
# Multi-era interactive console (--no-llm for 100% deterministic offline mode)
python main.py --no-llm --era antiquity_100ce --seed 101

# Run the 5-generation World Historian demo headlessly from terminal
python main.py --no-llm --cmd "/demo five_generations"

# Inspect an NPC's full cognitive state in the terminal
python inspect_brain.py Valia
```

### 4. Run Tests, v2 Experiments & Scientific Benchmarks
```bash
# Run all 182 tests (Phases 1–8, v2 multi-era, Historian §16, security & architecture)
python -m pytest

# Run the v2 comparative suite (4 science regimes + 4 eras + 8 PFC metrics)
python -m experiments.v2_experiments

# Run all 20 v1 scientific benchmarks directly
python -m experiments.benchmarks
```
