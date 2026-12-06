# Article 06 — Comprehensive 91-Day Experimental Evaluation, 20-Benchmark Scientific Suite, Paired 90-Day Local-LLM Simulations, CPU/RAM/SQLite Profiling, and Reproducibility

> ⬅️ [Back to main README](../../../README.en.md) · 📚 [Article Series Index](README.md) · ◀️ [Article 05: Emergent Society, Governance, 3G Kinship, ToM Secrets & Justice](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · 🌹 [Sub-Series: El Salón de las Rosas](salon_de_las_rosas/README.md)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) · [🇩🇪 Deutsch](../de/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)
>
> **Series:** NPC Cognitive Lab — Comprehensive Scientific Documentation (**Article 06 of 06 · Closing Installment & Flagship Paper**)  
> **Audited modules:** [`experiments/benchmarks/__init__.py`](../../../experiments/benchmarks/__init__.py), [`experiments/benchmarks/memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py), [`experiments/benchmarks/autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py), [`experiments/benchmarks/society_benchmarks.py`](../../../experiments/benchmarks/society_benchmarks.py), [`experiments/comparative_llm_eval.py`](../../../experiments/comparative_llm_eval.py), [`experiments/ablation_and_external_eval.py`](../../../experiments/ablation_and_external_eval.py), [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py), [`experiments/logger.py`](../../../experiments/logger.py), [`core/memory_profiler.py`](../../../core/memory_profiler.py), [`memory/persistence.py`](../../../memory/persistence.py), [`server.py`](../../../server.py), [`core/api_routes.py`](../../../core/api_routes.py), [`main.py`](../../../main.py), [`inspect_brain.py`](../../../inspect_brain.py), [`tests/`](../../../tests/)  
> **Reproducible empirical evidence:** Longitudinal `91`-day evaluation (`8,806` ticks): **`12/12` (`100%`)** vs. **`3/12` (`25%`)** at `4K`/`8K`, **`98.9%`** token savings (`564.9` vs. `50,359.2`) · **`20/20` scientific benchmark suite PASS (`100%`)** in `26.54 s` · *LongMemEval/LoCoMo*: **`19/20` (`95.0%`)** + `5`-seed ablation (**`0.9014 ± 0.0209`** vs. `0.1643` lexical, **`5.49×`**) · Paired `90`-day simulations Run 1 vs. Run 2 (`0` fallbacks across `31/31` LLM calls, live `Gemma 4 E2B` proof **`4/4` vs. `0/4`**) · Clean profiling **`3.39 ms/tick`** (`0.907 ms/tick` background), **`4.02 MB`** peak `tracemalloc` heap, `SQLite WAL` **`1.64 MB`** at `30` days (`100%` integrity) · **`67/67` `pytest` tests PASS** (`14` modules), **`72` REST routes**, **`0` silent `except: pass` blocks**

![Flagship editorial cover: 91-day longitudinal evaluation astrolabe chronometer over an SQLite memory vault surrounded by 20 verification prisms, efficiency curves versus context collapse, and an isometric CogLOD network coupled to a dual router](../images/art06_portada_evaluacion_91dias_laboratorio_aethelgard.png)

---

## Abstract

Across the five preceding articles of this series, we have designed, formalized, and verified subsystem by subsystem the decoupled cognitive architecture of **NPC Cognitive Lab (Aethelgard v40)**: the five-layer system blueprint (**Article 01**), the 6-modal memory cortex with bi-temporal `as_of` indexing, self-editing *Core Memory*, and 5-channel hybrid RRF retrieval (**Article 02**), the sub-millisecond `FastDecisionGate` boundary and Local Dual-LLM Router (**Article 03**), the intrinsic autonomous loop `D2A + Utility GOAP + HTN + ExpeL + Dreaming + CogLOD` (**Article 04**), and the four pillars of emergent society in Phases 6–8 (**Article 05**). Yet generative-agent research abounds with short qualitative demonstrations that rarely survive multi-month simulated horizons, multi-seed ablation studies, head-to-head comparisons against full-window baselines, or rigorous CPU, RAM, disk, and concurrency audits [4, 19, 20, 43, 44].

This sixth and final article of the first series —conceived as the **flagship paper on empirical validation, systems profiling, and reproducible engineering**— subjects the complete Aethelgard v40 platform (`205` inhabitants, `20` biomes, `30` passes, `162` locations, `100` buildable plots, `96` Python modules, and `72` REST routes) to a **five-level verification pyramid** designed under the principles of experimental falsifiability and reproducible computational science [42, 43, 44]:

1. **Multi-horizon comparative evaluation across `91` days (`8,806` ticks, `5` horizons × `12` cross-cutting queries = `60` evaluations):** while sequential prompt-concatenation baselines (*Full-History Prompt Stuffing*) with realistic `4,096`- and `8,192`-token windows suffer catastrophic FIFO truncation amnesia (`685` and `625` entries dropped by Day 91) and collapse to **`25.0%` (`3/12`)** —with the uncapped history scaling linearly to **`50,359.2` tokens/query**—, the Decoupled Cortex v40 sustains **`12/12` (`100.0%`, 95% Wilson CI `[75.8%; 100%]` per horizon and `60/60`, 95% CI `[94.0%; 100%]` aggregated)** at a nearly flat budget of **`513.8 → 564.9` tokens/query** (**`98.9%` token savings** and **`89.1×`** compression versus uncapped history; **`86.1%`** savings versus `4K`) and a `p50` preparation latency of `3.99–18.10 ms`.
2. **Master suite of `20/20` non-tautological scientific benchmarks (Phases 1–8):** executed in isolated environments in **`26.54 s`** total on a local CPU (`18/20` finish in `<0.65 s`), spanning seven functional families (`100%` PASS).
3. **External standard *LongMemEval / LoCoMo* evaluation (`20` items) and multi-seed ablation study (`5` seeds: `7, 13, 21, 42, 99`):** Aethelgard v40 achieves **`19/20` (`95.0%`)** overall (`4/4` on multi-session synthesis, temporal knowledge updates, preferences/reputation, and abstention on false premises; `3/4` on single-session recall amid `18` distractors). The ablation confirms that the full cortex (**`0.9014 ± 0.0209`**) outperforms the lexical baseline (**`0.1643 ± 0.0000`**) by **`+0.7371` (`5.49×`)**, isolating the causal impact of 384d ONNX neural embeddings (**`+0.4105` MRR**), the bi-temporal store (**`+66.7 pp`** on `as_of` temporal accuracy), and the entity graph / A-MEM links (**`+5.7 pp`** on Recall@3).
4. **Full-season paired simulations (`90` days, `8,640` ticks) with local LLMs (`Gemma 4 E2B` + `LFM3 1.7B`) versus heuristic control:** we systematically compare **Run 1** (pre-optimization) and **Run 2** (after micro-optimizations: `reasoning_effort="none"`, secondary bypass upon `FastDecisionGate` hits, `80`-token budget, and FACS parser). Run 2 cuts total wall-clock time by **`−22.0%`** (`1,214.02 s → 946.55 s`), eliminates `100%` of `LFM3 1.7B` fallbacks (**`3 → 0`** over `31/31` calls), boosts `Gemma 4 E2B` throughput by **`+55.8%`** (`4.3 → 6.7 tok/s`), multiplies Jaccard diversity in overnight *Dreaming* reflections from **`0.019 → 0.839` (`44.2×`)**, and in the live Day 90 head-to-head test with real `Gemma 4 E2B` wins **`4/4` (`100%`, `1,053.5` tok, `9.03 s`) versus `0/4` (`0%`, `4,446.2` tok, `19.48 s`)** against the `4K` baseline.
5. **Systems profiling (`cProfile`, `tracemalloc`, `MemoryProfiler`, `SQLite WAL`) and software engineering audit:** without profiler instrumentation, all `205` NPCs run at **`0.907 ms/tick`** in pure background mode and **`3.390 ms/tick`** (`295 ticks/s`) in full production mode with `4` hydrated agents, territorial market, and Phases 1–8 (marginal cost **`~0.26 ms/tick`** per additional hydrated agent, versus a `9.41×` overhead introduced by profiling itself). Python heap usage measured via `tracemalloc` stays at **`3.72 MB` current / `4.02 MB` peak** after `5` days (`35.99 KB/NPC` mean in `MemoryProfiler`, `0` leaks). Atomic `SQLite (WAL)` persistence saves the entire world after **`30` simulated days (`2,880` ticks)** in **`104.93 ms`**, reloads it in **`164.30 ms`** with **`100%` integrity**, occupies only **`1,680 KB` (`1.64 MB`)**, and exhibits sublinear saturation of `cortex_memories` (`1,001 → 1,220` rows between Days 7 and 30 thanks to *Dreaming*). Static auditing confirms **`96` core `.py` files (`29,665` LOC)** with **`0` silent `except: pass` blocks**, **`−69.0%` to `−94.4%`** reductions across the six historical monoliths, **`72` REST routes** (`13` lock-free), and **`67` `pytest` tests (`67/67` PASS in `175.32 s`, after adding the `3` *Cognitive Seeding* tests for El Salón de las Rosas)**. Finally, we formally document threats to validity, the exact reproducibility manual, and the **`v41–v45`** scientific roadmap.

**Keywords:** *91-Day Longitudinal Evaluation, Full-History Prompt Stuffing, Scientific Benchmarks, LongMemEval, LoCoMo, Multi-Seed Ablation Study, Paired 90-Day Simulations, cProfile Profiling, tracemalloc, SQLite WAL Persistence, Lock-Free Concurrency, Threats to Validity, Reproducible Computational Science.*

---

## 1. Introduction: From Qualitative Demonstration to Falsifiable Empirical Validation

The recent wave of generative agents built on Large Language Models (LLMs) has yielded visually compelling demonstrations in simulated worlds —ranging from the daily routines of `25` inhabitants in *Generative Agents* [1] and *Game Master*-mediated environments in *Concordia* [24] to cloud-based synthetic civilizations in *Project Sid* [22] and *AgentSociety* [23]. However, the most recent systematic reviews on LLM-driven NPCs [3, 4] and long-term agent memory [19, 20, 29] converge on a critical diagnosis: **experimental evaluation in this field suffers from four structural deficiencies that make it hard to separate reproducible engineering from laboratory mirages**:

1. **Short-Horizon Bias:** most evaluations measure interactions spanning only a few turns or `1–2` simulated days, where the full history still fits comfortably inside a `4K` or `8K` token context window. In that trivial regime, naive concatenation of the entire transcript (*Full-History Prompt Stuffing*) hides its inevitable downstream collapse [19, 29]. Only once the simulation passes the first week and advances toward **`30`–`91` days** does the divergence appear between architectures whose prompt grows as $O(T)$ and decoupled architectures retrieving context in $O(1)$ [8, 10, 14].
2. **Absence of controlled ablations with statistical variance:** reporting a single score from a single random seed makes it impossible to determine whether performance stems from neural embeddings, bi-temporal indexing, entity graphs, or merely a lucky prompt tweak [44]. Without multi-seed ablation studies (mean $\pm 1\sigma$), the causal contribution of each cognitive layer remains undocumented.
3. **Tautological evaluations disconnected from real systems performance:** many studies report only subjective LLM-as-a-Judge scores without verifying whether the agent recalls contradictory `as_of` facts, respects market prices across a database restart, or maintains latencies compatible with local hardware (`ms/tick`, RAM heap in MB, disk footprint, and request concurrency) [5, 6, 43].
4. **Gap between LLM-free simulations and live local-LLM behavior:** quantized local models (`1.7B–4B`) running on CPU introduce real latencies, hidden reasoning modes, heterogeneous stage-direction formatting, and RAM thrashing risks that never surface in disconnected synthetic tests. Only a **full-season paired simulation (`90` days)** contrasting the exact same seed with and without the Dual-LLM Router —plus a live head-to-head test with a real model on Day 90— bridges theory and production.

To answer these four demands rigorously, the **Aethelgard v40** experimental laboratory organizes all its evidence into a **5-Level Empirical Verification Pyramid**, depicted in **Figure 1**.

![5-Level Empirical Verification Pyramid and Reproducible Experimental Protocol of Aethelgard v40](images/art06_fig01_piramide_verificacion_protocolo_experimental.svg)

*Figure 1. (Left) Five-level verification pyramid integrating unit/regression tests (`64` core tests + `3` El Salón de las Rosas tests = `67` `pytest` tests), CPU/RAM/SQLite profiling, the `20/20` scientific benchmark suite, the external *LongMemEval/LoCoMo* (`20Q`) standard with `5`-seed ablation, the `91`-day comparative evaluation (`v40` vs. `4K`/`8K`), and the paired `90`-day local-LLM simulations. (Right) Complete surface of reproducible commands, REST telemetry, and static hygiene metrics.*

The end-to-end operational pipeline chaining these five levels from a clean installation through versioned JSON reports and regression auditing is formalized in **Diagram 1**:

```mermaid
flowchart TD
    ENV["Local Reproducible Environment<br/>Python 3.14 + requirements.txt + ONNX 384d (224 MB)"] --> L1["Level 1 · Pytest Suite (14 modules · 67 tests)<br/>python -m pytest"]
    L1 --> L2["Level 2 · 20 Scientific Benchmarks (Phases 1–8)<br/>ScientificBenchmarkSuite.run_full_scientific_suite()"]
    L2 --> L3["Level 3 · LongMemEval 20Q + 5-Seed Ablation<br/>ExternalEvalAndAblationSuite (7, 13, 21, 42, 99)"]
    L3 --> L4["Level 4 · 91-Day Comparison (8,806 Ticks)<br/>Decoupled v40 vs Full-History 4K / 8K / Uncapped"]
    L4 --> L5{"Is LM Studio Online<br/>localhost:1234/v1?"}
    L5 -- "Yes (Dual Gemma 4 + LFM3)" --> S90["Level 5 · Paired 90-Day Simulation<br/>Run 1 vs Run 2 + Live Day 90 Head-to-Head (4/4 vs 0/4)"]
    L5 -- "No (Offline Mode)" --> H90["Deterministic 90-Day Control<br/>Heuristic Cognitive Engine (0 Cloud APIs)"]
    L2 --> PROF["Systems Profiling<br/>cProfile + tracemalloc + MemoryProfiler + SQLite WAL 30d"]
    S90 --> ART["Versioned JSON Reports in data/*.json<br/>+ REST Telemetry (72 routes) + SVG Figures"]
    H90 --> ART
    PROF --> ART
```

*Diagram 1. End-to-end pipeline (`flowchart TD`) of the reproducible experimental protocol of Aethelgard v40. Every level executes deterministically under explicit random seeds and writes auditable JSON artifacts to disk.*

---

## 2. Experimental Methodology, Falsifiable Hypotheses, and Mathematical Metrics

Following the software engineering experimentation methodology of Wohlin et al. [42] and the machine learning reproducibility checklist of Pineau et al. [44], we explicitly formulate **six falsifiable hypotheses ($H_1$–$H_6$)** prior to empirical collection, specifying for each its dependent variable, quantitative refutation criterion, and exact repository instrument (**Table 1**).

| ID | Falsifiable Hypothesis | Dependent Variable & Formula | Refutation Criterion | Repository Instrument |
| :-: | :--- | :--- | :--- | :--- |
| **$H_1$** | **Immunity to longitudinal amnesia over `91` days** | Accuracy across `12` cross-cutting queries at $D \in \{1,7,14,30,91\}$ and token savings $S(91)$ | v40 accuracy $< 95\,\%$ or savings vs. uncapped $< 90\,\%$ on Day 91 | [`experiments/comparative_llm_eval.py`](../../../experiments/comparative_llm_eval.py#L194-L362) |
| **$H_2$** | **Non-redundant causal contribution of every cortex layer** | Multi-seed composite score ($5$ seeds) of `Full` vs. ablated variants (`No_Neural`, `No_BiTemporal`, `No_Graph`, `Lexical`) | Gain of `Full` over any ablation $\le 0$ or total gain over lexical $< 0.50$ | [`experiments/ablation_and_external_eval.py`](../../../experiments/ablation_and_external_eval.py#L248-L411) |
| **$H_3$** | **Survival of all functional invariants (Phases 1–8)** | Pass rate across the `20` isolated benchmarks + `67` regression tests | Any benchmark `< PASS` or regression in tracked code | [`experiments/benchmarks/__init__.py`](../../../experiments/benchmarks/__init__.py#L24-L95) |
| **$H_4$** | **Real added value of the optimized Dual-LLM Router at `90` days** | Fallback rate, Jaccard/TTR diversity, and live Day 90 head-to-head scores with real `Gemma 4 E2B` | Fallbacks $> 0$ in Run 2, LLM diversity $\le$ heuristic, or tie on live Day 90 probes | [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py#L249-L669) |
| **$H_5$** | **Temporal and spatial scalability on consumer CPU** | Clean latency `ms/tick` (`205` NPCs), marginal slope per hydrated NPC, and peak `tracemalloc` heap | Production latency $> 10\text{ ms/tick}$ or unbounded superlinear RAM growth | `cProfile` + `tracemalloc` + [`core/memory_profiler.py`](../../../core/memory_profiler.py#L115-L511) |
| **$H_6$** | **Lossless transactional persistence and bounded disk growth** | `SQLite WAL` round-trip integrity (`1d–30d`), `save/load` latency, and row growth rate | Integrity $< 100\,\%$, `save_world` $> 500\text{ ms}$, or DB $> 10\text{ MB}$ at `30` days | [`memory/persistence.py`](../../../memory/persistence.py#L34-L732) |

*Table 1. Matrix of the six falsifiable hypotheses ($H_1$–$H_6$) structuring the comprehensive evaluation of Aethelgard v40.*

### 2.1 Formal Mathematical Definitions of Metrics

To ensure exact comparability with the information-retrieval and agent-memory evaluation literature (*LongMemEval* [19], *LoCoMo* [20], *RRF* [30], *BM25* [31]), we fix the following analytical definitions used across the experimental codebase:

1. **Deterministic Spanish token estimator (`estimate_tokens`, [`comparative_llm_eval.py#L32-L36`](../../../experiments/comparative_llm_eval.py#L32-L36)):** for reproducible comparisons independent of any specific remote provider's tokenizer, the token count of any string $x$ is conservatively estimated at `3.8` characters/token (additionally verified against real `prompt_tokens` reported by `Gemma 4 E2B` in Section 6.2):

$$\widehat{\text{Tok}}(x) = \begin{cases} 0 & \text{if } |x| = 0 \\ \max\!\left(1,\; \text{round}\!\left(\dfrac{|x|}{3.8}\right)\right) & \text{if } |x| > 0 \end{cases}$$

2. **Context compression factor $C(T)$ and percentage savings $S(T)$ at horizon $T$:** let $\bar{\tau}_{\text{v40}}(T)$ be the mean context tokens dispatched by Aethelgard v40 and $\bar{\tau}_{\text{unc}}(T)$ the tokens of the uncapped chronological history:

$$C(T) = \frac{\bar{\tau}_{\text{unc}}(T)}{\bar{\tau}_{\text{v40}}(T)}, \qquad S(T) = \left(1 - \frac{\bar{\tau}_{\text{v40}}(T)}{\bar{\tau}_{\text{unc}}(T)}\right) \times 100\,\%$$

3. **Retrieval metrics and composite ablation score ([`ablation_and_external_eval.py#L248-L411`](../../../experiments/ablation_and_external_eval.py#L248-L411)):** given a set of $Q$ queries and the rank $r_q \in \{1, 2, \dots\} \cup \{\infty\}$ of the first relevant document for query $q$:

$$\text{MRR} = \frac{1}{Q}\sum_{q=1}^{Q} \frac{1}{r_q}, \qquad \text{Recall@3} = \frac{1}{Q}\sum_{q=1}^{Q} \mathbb{I}(r_q \le 3)$$

$$\text{Composite} = 0.40 \cdot \text{MRR} + 0.30 \cdot \text{Recall@3} + 0.30 \cdot \text{Acc}_{\text{temporal}}$$

4. **Wilson ($95\,\%$) confidence interval for exact proportions [39]:** because several tests reach $p = 1.00$ (`12/12`, `20/20`, `60/60`), the classical normal interval $\hat{p} \pm z\sqrt{\hat{p}(1-\hat{p})/n}$ collapses to zero width. We apply the **Wilson Score** interval ($z = 1.96$):

$$\text{CI}_{95\,\%}^{\text{Wilson}}(k, n) = \frac{\hat{p} + \dfrac{z^2}{2n} \pm z\sqrt{\dfrac{\hat{p}(1-\hat{p})}{n} + \dfrac{z^2}{4n^2}}}{1 + \dfrac{z^2}{n}}, \qquad \hat{p} = \frac{k}{n}$$

5. **Lexical diversity and pairwise Jaccard distance ([`seasonal_llm_vs_heuristic_eval.py#L75-L118`](../../../experiments/seasonal_llm_vs_heuristic_eval.py#L75-L118)):** for a set of $M$ textual outputs $\{t_1, \dots, t_M\}$ with normalized token sets $\{W_1, \dots, W_M\}$:

$$\text{TTR} = \frac{\left|\bigcup_{m=1}^{M} W_m\right|}{\sum_{m=1}^{M} |W_m|}, \qquad \bar{d}_{J} = \frac{2}{M(M-1)} \sum_{1 \le i < j \le M} \left(1 - \frac{|W_i \cap W_j|}{|W_i \cup W_j|}\right)$$

where $\bar{d}_{J} \to 0$ indicates identical repetitive templates (variety collapse) and $\bar{d}_{J} \to 1$ indicates maximum lexical originality across consecutive episodes or turns.

---

## 3. Longitudinal `91`-Day Comparative Evaluation (`8,806` Ticks): Decoupled Cortex v40 vs. *Full-History Stuffing*

The scientific core of the project lies in empirically demonstrating that **separating persistent memory from the LLM's attention window** eliminates both the *Lost in the Middle* phenomenon [29] and FIFO truncation amnesia across a full simulated season. The protocol implemented in [`ComparativeArchitectureEvaluator.run_multi_horizon_comparison()`](../../../experiments/comparative_llm_eval.py#L194-L362) replays **the exact same longitudinal history** of Aethelgard from Day 1 to Day 91 (`T-8806`) across three systems in parallel:
- **System A (`DecoupledCortex_v40`):** `FastDecisionGate` (`0` tokens where applicable) + fixed `CoreMemory` + 5-channel Hybrid RRF Retrieval (`top-5`) + `BiTemporalMemoryStore` (`as_of`) + overnight *Dreaming* synaptic pruning (Ebbinghaus curve [34]).
- **System B (`FullHistoryStuffing_4K`):** chronological concatenation of all events and turns with FIFO eviction above **`4,096` tokens** ([`FullHistoryStuffingBaseline`](../../../experiments/comparative_llm_eval.py#L39-L86)), representative of standard local hardware budgets.
- **System C (`FullHistoryStuffing_8K`):** identical FIFO architecture with double the context budget at **`8,192` tokens**, alongside exact tracking of the **uncapped history (`uncapped`)** as the theoretical $O(T)$ cost reference.

### 3.1 Multi-Horizon Evolution (`D1`, `D7`, `D14`, `D30`, `D91`)

Results recorded in [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json) are summarized in **Table 2** and visualized end to end in **Figure 2**.

| Horizon (`Tick`) | Active Memories v40 | Accuracy v40 (95% Wilson CI) | Mean Tokens v40 | Latency `p50` / `p95` v40 (`ms`) | Accuracy `4K` (Truncated) | Accuracy `8K` (Truncated) | Uncapped History (`tok`) | Compression $C(T)$ | Savings vs. Uncapped $S(T)$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Day 1** (`T-166`) | `59` | **`12/12` (`100%`)** `[75.8–100]` | **`513.8`** | `12.76` / `2,106.4` | `8/12` (`66.7%`) · `0` | `8/12` (`66.7%`) · `0` | `1,180.3` | `2.30×` | **`56.5%`** |
| **Day 7** (`T-742`) | `100` | **`12/12` (`100%`)** `[75.8–100]` | **`542.9`** | `3.99` / `2,839.9` | `3/12` (`25.0%`) · `12` | `8/12` (`66.7%`) · `0` | `4,448.5` | `8.19×` | **`87.8%`** |
| **Day 14** (`T-1414`) | `137` | **`12/12` (`100%`)** `[75.8–100]` | **`556.2`** | `6.21` / `3,043.6` | `3/12` (`25.0%`) · `68` | `6/12` (`50.0%`) · `3` | `8,271.6` | `14.87×` | **`93.3%`** |
| **Day 30** (`T-2950`) | `193` | **`12/12` (`100%`)** `[75.8–100]` | **`563.5`** | `11.57` / `3,627.8` | `4/12` (`33.3%`) · `196` | `4/12` (`33.3%`) · `136` | `17,044.9` | `30.25×` | **`96.7%`** |
| **Day 91** (`T-8806`) | `338` | **`12/12` (`100%`)** `[75.8–100]` | **`564.9`** | `18.10` / `2,752.5` | **`3/12` (`25.0%`) · `685`** | **`3/12` (`25.0%`) · `625`** | **`50,359.2`** | **`89.15×`** | **`98.9%`** |
| **Aggregated (`5` hor.)** | — | **`60/60` (`100%`)** `[94.0–100]` | **`548.3`** | `10.53` / `2,874.1` | **`21/60` (`35.0%`)** `[24.2–47.6]` | **`29/60` (`48.3%`)** `[36.2–60.7]` | `16,260.9` | — | **`98.9%` (D91)** |

*Table 2. Complete longitudinal evolution of accuracy, tokens per query, compression $C(T)$, savings $S(T)$, and FIFO-truncated entries from [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json). The `p95` spike (`2.1–3.6 s`) corresponds exclusively to the first ONNX embedding pass on uncached queries, while the median `p50` remains between `4` and `18 ms`.*

![91-Day Longitudinal Evaluation (8,806 Ticks): Accuracy, Log10 Token Scaling, and FIFO Truncation Amnesia](images/art06_fig02_evaluacion_91dias_precision_tokens_truncado.svg)

*Figure 2. (A) Accuracy over `12` ground-truth queries across `91` days: v40 remains flat at `100%` (`12/12`), `4K` plunges to `25%` as early as Day 7, and `8K` mirrors the `25%` collapse by Day 91. (B) Logarithmic growth in tokens per query: uncapped history scales linearly to `50,359` tokens (~`553` additional tok/day), while v40 converges asymptotically to `564.9` tokens (`+9.9%` total over `91` days versus `+4,167%` for raw history). (C) Per-horizon summary cards detailing entries lost to FIFO truncation (`0 → 685` in `4K`, `0 → 625` in `8K`), percentage savings, and active memories for `Valia`.*

### 3.2 Anatomy of Failure: `12` Queries × `5` Horizons Heatmap

Aggregate accuracy conceals *why* sliding-window models fail. **Figure 3** and **Table 3** dissect all **`60` cells (`12` queries × `5` horizons)** and expose **two completely distinct and irreducible failure mechanisms**:

1. **Structural bi-temporal blindness from Day 1 (`Q04`, `Q05`, `Q07`, `Q08` — `0/20` hits in `4K` and `8K`):** even on Day 1 with **`0` truncated entries**, the `4K` and `8K` baselines fail `100%` of temporal queries that require distinguishing a currently active fact from a historical one (`Q04` wheat price *before* the crisis vs. `Q05` *current* price; `Q07` marital status `casado` at `T-15` vs. `Q08` `divorciado` at `T-50`). Mixing old and updated facts into a single flat text stream without `[event_tick, valid_until_tick]` validity intervals strips linear text of deterministic `as_of(tick)` semantics [10, 14].
2. **Progressive erosion via FIFO displacement (`Q02`, `Q03`, `Q06`, `Q09`, `Q11`):** on Day 1, while everything fits inside memory, `4K` and `8K` answer these five queries correctly (`8/12`). Yet as the daily chronicle accumulates (~`553` tokens/day), the `4K` window evicts foundational episodes **between Day 1 and Day 7** (`12` truncated entries $\rightarrow$ `Q02`, `Q03`, `Q06`, `Q09`, and `Q11` all fail simultaneously: accuracy `66.7% → 25.0%`), and the `8K` window merely delays the same outcome by two weeks (`D14: 6/12`, `D30: 4/12`, `D91: 3/12` with `625` truncated entries). By Day 91, only the three facts anchored to the static header or recent events (`Q01`, `Q10`, `Q12`) survive in `4K`/`8K`.

![Per-Query Degradation Heatmap (12 Tests × 5 Horizons: Days 1 to 91)](images/art06_fig03_heatmap_12_consultas_5_horizontes.svg)

*Figure 3. Binary matrix of `12` cross-cutting queries × `5` horizons comparing Decoupled Cortex v40 (`60/60`, also annotated with exact tokens sent per query) against `Full-History 8K` (`29/60`) and `Full-History 4K` (`21/60`). Note the permanent vertical red band across the four bi-temporal queries (`Q04, Q05, Q07, Q08`) and the FIFO erasure wavefront sweeping away `Q02, Q03, Q06, Q09, Q11`.*

| ID | Cognitive Category | v40 Tokens (Day 91) | v40 Hits (`D1–D91`) | `8K` Hits (`D1–D91`) | `4K` Hits (`D1–D91`) | Root Cause of Observed Behavior |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- |
| `Q01` | `long_term_episodic` | `761` | `5/5` | `5/5` | `5/5` | Salient episode preserved via RRF + Ebbinghaus in v40 and header/summary repetition |
| `Q02` | `zero_token_gate` | `762` | `5/5` | `2/5` | `1/5` | Fraud alert evicted from `4K` by `D7` and from `8K` by `D14` |
| `Q03` | `procedural_skill_offer` | **`0`** | `5/5` | `2/5` | `1/5` | Resolved in **`0` tokens** by `FastDecisionGate` in v40; evicted by FIFO in `4K`/`8K` |
| `Q04` | `bitemporal_as_of` | `255` | `5/5` | **`0/5`** | **`0/5`** | Requires unambiguous historical `as_of(tick)` lookup (`BiTemporalMemoryStore`) |
| `Q05` | `bitemporal_current` | `743` | `5/5` | **`0/5`** | **`0/5`** | Requires isolating current fact (`is_current=True`) from superseded values |
| `Q06` | `governance_law` | `802` | `5/5` | `3/5` | `1/5` | Assembly decree (`ley_vigente`) swept out of `4K` (`D7`) and `8K` (`D30`) |
| `Q07` | `bitemporal_social_past` | `66` | `5/5` | **`0/5`** | **`0/5`** | Historical marital status `as_of(T-15) = casado` impossible in flat text |
| `Q08` | `bitemporal_social_now` | `600` | `5/5` | **`0/5`** | **`0/5`** | Active bi-temporal divorce conflicting with earlier wedding entries |
| `Q09` | `kinship_birth_or_wedding` | `628` | `5/5` | `4/5` | `2/5` | Dynamic birth (`Aarón` / `Brisa`) lost by `D91` in both FIFO windows |
| `Q10` | `health_care` | `957` | `5/5` | `5/5` | `5/5` | Recent healthcare record retained in the live tail of recent days |
| `Q11` | `justice_guard` | `656` | `5/5` | `3/5` | `1/5` | Regional Guard judicial sanction evicted from `4K` at `D7` and `8K` at `D30` |
| `Q12` | `core_identity` | `549` | `5/5` | `5/5` | `5/5` | Base identity protected in `<persona>` (v40) and static header (`persona_header`) |

*Table 3. Complete taxonomy of the `12` ground-truth queries in [`ComparativeArchitectureEvaluator._build_eval_queries()`](../../../experiments/comparative_llm_eval.py#L92-L192), decisively confirming hypothesis $H_1$ (`60/60` vs. `21/60` and `29/60`, with `98.9%` token savings on Day 91).*

Note a decisive mathematical takeaway: doubling the context window from `4K` to `8K` **does not solve longitudinal amnesia**; it merely postpones the collapse point by ~`14` days at the cost of inflating quadratic $O(L^2)$ transformer prefill latency. Even scaling up to theoretical `128K` windows, after one simulated year ($365\text{ days} \times 553\text{ tok/day} \approx 201,845$ tokens) raw logs overflow any local model, whereas Decoupled Cortex v40 remains anchored around **`~565` tokens** regardless of whether a week, a quarter, or an entire year has elapsed.

### 3.3 Analytical Scaling Laws, Critical Saturation Horizons, and Statistical Significance

Fitting the empirical uncapped-history curve $\bar{\tau}_{\text{unc}}(T)$ between Day 1 (`1,180.3` tok) and Day 91 (`50,359.2` tok) via linear regression across the five horizons yields a daily accumulation slope of $\beta_{\text{hist}} = 546.4\text{ tok/day}$ ($R^2 = 0.9999$), whereas the Decoupled Cortex v40 slope approaches zero ($\beta_{\text{v40}} \approx 0.45\text{ tok/day}$, damped by *Dreaming*):

$$\bar{\tau}_{\text{unc}}(T) \approx 634 + 546.4 \cdot T, \qquad \bar{\tau}_{\text{v40}}(T) \approx 514 + 51 \cdot \left(1 - e^{-T/12}\right)$$

From this law we derive the **critical saturation horizon $T_{\text{crit}}(W)$** at which a sliding context window of capacity $W$ tokens begins evicting foundational episodes via FIFO truncation:

$$T_{\text{crit}}(W) = \frac{W - 634}{546.4} \implies \begin{cases} T_{\text{crit}}(4\text{K}) \approx \mathbf{6.3\text{ days}} & (\text{empirically observed between D1 and D7}) \\ T_{\text{crit}}(8\text{K}) \approx \mathbf{13.8\text{ days}} & (\text{empirically observed on D14: } 3\text{ trunc.}) \\ T_{\text{crit}}(32\text{K}) \approx \mathbf{58.8\text{ days}} & (\text{collapses before completing } 1\text{ season}) \\ T_{\text{crit}}(128\text{K}) \approx \mathbf{238.7\text{ days}} & (\text{collapses before completing } 1\text{ year}) \end{cases}$$

In turn, subjecting the aggregated `60`-evaluation matrix (`60/60` v40 versus `21/60` in `4K` and `29/60` in `8K`) to non-parametric exact paired tests (**McNemar's test** with continuity correction and two-sided **Fisher's exact test**) confirms extreme statistical significance:

$$\chi^2_{\text{McNemar}}(\text{v40 vs. 4K}) = \frac{(39 - 0 - 1)^2}{39 + 0} = 37.03 \;\;(p < 10^{-9}), \qquad \chi^2_{\text{McNemar}}(\text{v40 vs. 8K}) = \frac{(31 - 0 - 1)^2}{31 + 0} = 29.03 \;\;(p < 10^{-7})$$

Furthermore, in the multi-seed ablation (Section 5.2), standardized effect sizes (**Cohen's $d$**) between `Full_VanguardCortex` ($0.9014 \pm 0.0209$) and the ablated variants confirm massive effects impossible to attribute to sampling noise:

$$d_{\text{Cohen}} = \frac{\mu_A - \mu_B}{\sqrt{\dfrac{\sigma_A^2 + \sigma_B^2}{2}}} \implies \begin{cases} d(\text{Full vs. No\_Neural}) = \mathbf{20.12} \\ d(\text{Full vs. No\_BiTemporal}) = \mathbf{9.57} \\ d(\text{Full vs. Lexical}) = \mathbf{49.88} \end{cases}$$

---

## 4. Master Suite of `20/20` Scientific Benchmarks (Phases 1–8)

While the `91`-day evaluation measures longitudinal recall stability, the guarantee that **none of the cognitive, autonomous, or institutional subsystems silently degrades** rests on [`ScientificBenchmarkSuite`](../../../experiments/benchmarks/__init__.py#L16-L96). Its modular architecture decomposes all `20` benchmarks across three specialized mixins inherited by a single facade, alongside the external and longitudinal evaluators, as illustrated in **Diagram 2**:

```mermaid
classDiagram
    class ScientificBenchmarkSuite {
        +run_full_scientific_suite(world_server, log_path) Dict
    }
    class MemoryBenchmarksMixin {
        +run_bitemporal_recall_benchmark() Dict
        +run_hybrid_retrieval_benchmark() Dict
        +run_tom_contradiction_and_false_belief_benchmark() Dict
        +run_decision_gate_efficiency_benchmark() Dict
        +run_personality_drift_test(agent, num_cycles) Dict
        +run_cog_lod_scalability_benchmark(ticks) Dict
    }
    class AutonomyBenchmarksMixin {
        +run_gratitude_longitudinal_weeks_benchmark() Dict
        +run_fraud_distrust_and_guild_rumor_benchmark() Dict
        +run_treatise_to_market_offer_benchmark() Dict
        +run_phase4_d2a_hobby_aspiration_diary_benchmark() Dict
        +run_phase4_self_directed_study_and_expel_benchmark() Dict
        +run_phase4_emergent_npc_dialogue_and_neural_embed_benchmark() Dict
        +run_phase45_longmemeval_ablation_and_htn_benchmark() Dict
        +run_phase5_longitudinal_stability_and_economy_benchmark(days) Dict
    }
    class SocietyBenchmarksMixin {
        +run_phase6_climate_market_bilateral_trade_and_loans_benchmark() Dict
        +run_phase6_emergent_assembly_laws_boycott_and_sqlite_benchmark() Dict
        +run_phase7_kinship_marriage_birth_mentorship_and_sqlite_benchmark() Dict
        +run_phase7_extramarital_tom_false_belief_exposure_and_nepotism_benchmark() Dict
        +run_phase8_health_healer_and_justice_guard_loop_benchmark() Dict
        +run_phase8_decoupled_vs_full_history_baseline_benchmark(horizons_days) Dict
    }
    class ExternalEvalAndAblationSuite {
        +run_longmemeval_locomo_eval(seed) Dict
        +run_ablation_study(seeds) Dict
    }
    class ComparativeArchitectureEvaluator {
        +run_multi_horizon_comparison(horizons_days, ...) Dict
        +save_comparative_report(report, out_json) str
    }

    MemoryBenchmarksMixin <|-- ScientificBenchmarkSuite
    AutonomyBenchmarksMixin <|-- ScientificBenchmarkSuite
    SocietyBenchmarksMixin <|-- ScientificBenchmarkSuite
    ScientificBenchmarkSuite ..> ExternalEvalAndAblationSuite : "invokes in #13"
    ScientificBenchmarkSuite ..> ComparativeArchitectureEvaluator : "invokes in #20"
```

*Diagram 2. Class diagram (`classDiagram`) of the modular evaluation package [`experiments/benchmarks/`](../../../experiments/benchmarks/__init__.py) and its relationship with the external (`ExternalEvalAndAblationSuite`) and longitudinal (`ComparativeArchitectureEvaluator`) evaluators.*

All benchmarks were executed **live and individually timed** on a local CPU (`Python 3.14.3`, active 384d ONNX CPU embeddings `paraphrase-multilingual-MiniLM-L12-v2`). The full result —**`20/20` PASS (`100.0%`, 95% Wilson CI `[83.9%; 100%]`) in `26.54 s` total**— is shown visually in **Figure 4** and itemized with auditable code anchors in **Table 4**.

![Master Scoreboard of the 20/20 Scientific Benchmarks (Phases 1–8 · Total Time: 26.54 s)](images/art06_fig04_scoreboard_20_benchmarks_cientificos.svg)

*Figure 4. Live scoreboard of the `20` scientific benchmarks grouped across seven functional families with logarithmic execution-time bars. `18` of the `20` benchmarks complete in under `0.65 s`; only the two multi-day runs (`#14` at `10` days = `3.93 s` and `#20` comparative at `10` days with full embeddings = `20.18 s`) exceed one second.*

| # | Benchmark & Code Anchor | Family | Time (`ms`) | Key Live-Verified Metrics | Verdict |
| :-: | :--- | :--- | :---: | :--- | :-: |
| `#01` | [`bitemporal_recall`](../../../experiments/benchmarks/memory_benchmarks.py#L16) | Memory & ToM | `6.2` | **`6/6` (`100%`)** historical `as_of` queries · `3` auditable versions of the wheat price | **PASS** |
| `#02` | [`hybrid_retrieval_rrf`](../../../experiments/benchmarks/memory_benchmarks.py#L61) | Memory & ToM | `148.5` | ONNX 384d · **MRR `0.9167`** vs. `0.4222` lexical (**`+0.4945`**) · **`Recall@3 = 1.00`** | **PASS** |
| `#03` | [`tom_contradiction_and_false_belief`](../../../experiments/benchmarks/memory_benchmarks.py#L151) | Memory & ToM | `36.8` | `TP=4, FP=0, TN=4, FN=0` · **`F1 = 1.00`** · *Sally–Anne* `Bruno` verified | **PASS** |
| `#04` | [`decision_gate_efficiency`](../../../experiments/benchmarks/memory_benchmarks.py#L219) | Decision Gating | `44.7` | **`6/6` (`100%`)** routing · **`66.7%`** resolved in `0` tok · **`p50 = 0.02 ms`**, `p95 = 0.07 ms` | **PASS** |
| `#05` | [`personality_drift_and_sleep`](../../../experiments/benchmarks/memory_benchmarks.py#L286) | Autonomy & Sleep | `56.5` | `20` stress cycles · drift `2.018 → 1.810` post-sleep · `<persona>` preserved | **PASS** |
| `#06` | [`cog_lod_205_scalability`](../../../experiments/benchmarks/memory_benchmarks.py#L336) | Scalability | `45.0` | `205` NPCs × `24` ticks in `38.2 ms` (**`1.59 ms/t`**, `628.9 t/s`) · Tiers `27 / 68 / 110` | **PASS** |
| `#07` | [`living_world_gratitude_2weeks`](../../../experiments/benchmarks/autonomy_benchmarks.py#L19) | Living World | `131.4` | `1,344` ticks (`14` sleeps, `28` noise prunes) · `trust = 1.00` (`TRUSTED_BENEFACTOR`, `0.80×`) after SQLite | **PASS** |
| `#08` | [`living_world_fraud_guild_rumor`](../../../experiments/benchmarks/autonomy_benchmarks.py#L106) | Economy & Politics | `45.3` | `0`-tok victim block · Guild rumor `Bruno`: **`SUSPICIOUS` (`−0.467`)**, `ToM = 0.35`, `+30%` | **PASS** |
| `#09` | [`living_world_treatise_market_offer`](../../../experiments/benchmarks/autonomy_benchmarks.py#L167) | Living World | `89.0` | Treatise $\rightarrow$ new market good $\rightarrow$ announced in `0` tok $\rightarrow$ purchase + SQLite | **PASS** |
| `#10` | [`phase4_d2a_hobby_aspiration_diary`](../../../experiments/benchmarks/autonomy_benchmarks.py#L246) | Autonomy & Sleep | `31.7` | `HOBBY` and `ASPIRATION` goals activated · phobic penalty `0.324` · `4` diaries + `2` A-MEM links | **PASS** |
| `#11` | [`phase4_self_directed_study_and_expel`](../../../experiments/benchmarks/autonomy_benchmarks.py#L345) | Autonomy & Sleep | `48.3` | Autonomous treatise study + `2` *ExpeL* lessons elevate `SEEK_SHELTER` to `1.06` during storm | **PASS** |
| `#12` | [`phase4_emergent_npc_dialogue_and_neural_embed`](../../../experiments/benchmarks/autonomy_benchmarks.py#L436) | Memory & ToM | `50.8` | `3`-turn dialogue with `0` boilerplate + ONNX 384d paraphrase similarity **`0.7236`** | **PASS** |
| `#13` | [`phase45_longmemeval_ablation_and_htn`](../../../experiments/benchmarks/autonomy_benchmarks.py#L518) | Memory & ToM | `643.0` | *LongMemEval* **`19/20` (`95%`)** · Ablation **`0.8913` vs. `0.1643`** (`+0.727`) · HTN completed | **PASS** |
| `#14` | [`phase5_longitudinal_stability_and_economy`](../../../experiments/benchmarks/autonomy_benchmarks.py#L606) | Scalability | `3,929.8` | `10` days (`960` ticks) · stable latency `4.70 → 2.93 ms/t` (`O(1)`) · `54` mems, `2` HTN, healthy stock | **PASS** |
| `#15` | [`phase6_climate_market_bilateral_trade_and_loans`](../../../experiments/benchmarks/society_benchmarks.py#L19) | Economy & Politics | `285.4` | Flour `15.0 → 44.56 → 25.02 MP` after subsidy · trade, contract, loan default, and public work | **PASS** |
| `#16` | [`phase6_emergent_assembly_laws_boycott_and_sqlite`](../../../experiments/benchmarks/society_benchmarks.py#L148) | Economy & Politics | `358.8` | `205` NPCs across `4` factions · tax `8% → 4%` (`as_of`) · `GUILD_BOYCOTT` + SQLite reload | **PASS** |
| `#17` | [`phase7_kinship_marriage_birth_mentorship_and_sqlite`](../../../experiments/benchmarks/society_benchmarks.py#L249) | Society & Order | `218.4` | 3G genealogy · consanguinity block · birth of **`Brisa`** (`205→206`) · mentorship + SQLite | **PASS** |
| `#18` | [`phase7_extramarital_tom_false_belief_exposure_and_nepotism`](../../../experiments/benchmarks/society_benchmarks.py#L356) | Society & Order | `135.2` | False belief $\rightarrow$ eyewitness $\rightarrow$ `as_of` divorce · vote **`Hal +0.742`** vs. **`Nalia −0.428`** + inheritance | **PASS** |
| `#19` | [`phase8_health_healer_and_justice_guard_loop`](../../../experiments/benchmarks/society_benchmarks.py#L463) | Society & Order | `53.2` | Healing `Elena→Valia` + `3.0 MP` fine to Treasury + `48t` detention + `antecedente_penal` SQLite | **PASS** |
| `#20` | [`phase8_decoupled_vs_full_history_baseline`](../../../experiments/benchmarks/society_benchmarks.py#L551) | Scalability | `20,179.9` | Day 10: v40 **`12/12` (`479.8` tok)** vs. `4K` **`3/12` (`25%`)** · massive compression verified | **PASS** |

*Table 4. Complete live-timed record of the `20` scientific benchmarks of Aethelgard v40 (`20/20 PASS = 100%`, cumulative runtime `26,537.9 ms`, source: `scratch/art06_empirical_data.json`). Confirms hypothesis $H_3$.*

---

## 5. External Standard *LongMemEval / LoCoMo* Evaluation (`20` Items) and Multi-Seed Ablation Study (`5` Seeds)

To avoid the endogenous bias of designing only internal tests, [`experiments/ablation_and_external_eval.py`](../../../experiments/ablation_and_external_eval.py) (`411` lines) adapts to Aethelgard's Spanish narrative domain the two most demanding standard benchmarks in the long-term memory literature: ***LongMemEval*** (ICLR 2025 [19], which taxonomizes five independent interactive memory capabilities) and ***LoCoMo*** (ACL 2024 [20], characterized by multiple temporal sessions separated by distractor noise).

### 5.1 *LongMemEval / LoCoMo* Protocol (`20` Questions across `5` Categories)

[`ExternalEvalAndAblationSuite.run_longmemeval_locomo_eval(seed=42)`](../../../experiments/ablation_and_external_eval.py#L52-L246) builds a longitudinal history spanning **three spaced sessions** (`T-10`, `T-220`, `T-500`) interleaved with `18` everyday distractor episodes, contradictory fact updates (e.g., wheat sack price `9 MP → 15 MP`, North Bridge status `abierto → destruido por riada`), multi-hop relational edges (`archivo → cofre_antiguo`, `cantera → patrulla_nocturna`), player preferences in `<human>`, acts of aid (`Rodrigo`) and fraud (`Malcor`), and evaluates `20` items (`4` per category):

| *LongMemEval* Category | Cognitive Capability Tested | Hits | Accuracy (%) | 95% Wilson CI | Diagnosis |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `single_session_recall` | Point recall from 1 session amid `18` distractors | `3 / 4` | `75.0%` | `[30.1–95.4]` | `1` miss from lexical competition without a reranker |
| `multi_session_synthesis` | Multi-hop reasoning linking sessions 1 & 2 via graph | **`4 / 4`** | **`100.0%`** | `[51.0–100]` | Lossless *Spreading Activation* + RRF |
| `temporal_knowledge_update` | Resolving historical `as_of` values vs. current ones | **`4 / 4`** | **`100.0%`** | `[51.0–100]` | Deterministic `BiTemporalMemoryStore` |
| `preference_and_reputation` | Preferences in `CoreMemory` + commercial reputation | **`4 / 4`** | **`100.0%`** | `[51.0–100]` | `<human>` + `SocialReputationEngine` |
| `abstention_and_false_premise` | Honest abstention on nonexistent events (anti-hallucination) | **`4 / 4`** | **`100.0%`** | `[51.0–100]` | Evidence threshold blocks false premises |
| **Overall Total (`20Q`)** | **Five integrated capabilities** | **`19 / 20`** | **`95.0%`** | **`[76.4–99.1]`** | **PASS (no tautological overfitting)** |

*Table 5. Breakdown of the `20` items in the *LongMemEval/LoCoMo* protocol (`seed=42`, [`experiments/ablation_and_external_eval.py#L52-L246`](../../../experiments/ablation_and_external_eval.py#L52-L246)).*

Far from being a flaw to conceal, the single missed item (`19/20 = 95.0%`, `single_session_recall`) proves **the absence of artificial overfitting**: one single-session query with lower direct lexical overlap competes against the `18` distractor events and pinpoints the exact architectural enhancement (`R4`: lightweight local ONNX *Cross-Encoder* over the RRF Top-10 in `v42`, Section 11) that will close the final gap to `20/20`.

### 5.2 Multi-Seed Ablation Study (`5` Seeds: `7, 13, 21, 42, 99`)

To validate hypothesis **$H_2$** (non-redundant causal contribution of each cortex layer), [`ExternalEvalAndAblationSuite.run_ablation_study(seeds=(7, 13, 21, 42, 99))`](../../../experiments/ablation_and_external_eval.py#L248-L411) evaluates five architectural configurations across five independent seeds, permuting the order and sampling of distractor noise and computing mean $\pm 1\sigma$ across `MRR`, `Recall@3`, `Acc_temporal`, and the composite score (`0.40·MRR + 0.30·Recall@3 + 0.30·Temporal`):

| Architectural Variant | `MRR` (Mean $\pm 1\sigma$) | `Recall@3` | Temporal Accuracy `as_of` | Composite Score ($\pm 1\sigma$) | $\Delta$ vs. `Full` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Full_VanguardCortex` (5 channels)** | **`0.8257 ± 0.0104`** | **`94.29%`** | **`100.00%`** | **`0.9014 ± 0.0209`** | *Reference* (`5.49×` lexical) |
| `Ablation_No_Graph_AMEM` (no graph/A-MEM) | `0.8210 ± 0.0078` | `88.57%` | `100.00%` | `0.8876 ± 0.0163` | `−0.0138` (`−5.72 pp` Recall@3) |
| `Ablation_No_BiTemporal` (no `as_of` index) | `0.8257 ± 0.0104` | `94.29%` | **`33.33%`** | `0.7014 ± 0.0209` | **`−0.2000`** (`−66.67 pp` Temporal) |
| `Ablation_No_Neural_Vector` (no ONNX 384d) | **`0.4152 ± 0.0115`** | **`42.86%`** | `100.00%` | `0.5933 ± 0.0057` | **`−0.3081`** (`−0.4105` MRR) |
| `Baseline_Lexical_Exact` (lexical only) | `0.0714 ± 0.0000` | `14.29%` | `33.33%` | **`0.1643 ± 0.0000`** | **`−0.7371`** (`−81.8%` relative) |

*Table 6. Controlled ablation study across `5` seeds (`7, 13, 21, 42, 99`, total runtime `1,022.7 ms`). Removing any layer triggers a strict, reproducible, orthogonal drop along its specific dimension, fully confirming $H_2$.*

![LongMemEval/LoCoMo Evaluation (19/20) and Multi-Seed Ablation with ±1σ Error Bars](images/art06_fig05_longmemeval_20q_y_ablacion_5semillas.svg)

*Figure 5. (A) Performance of Aethelgard v40 across the five *LongMemEval/LoCoMo* capabilities (`19/20 = 95.0%`). (B) Ablation comparison with $\pm 1\sigma$ error bars over `5` seeds: removing 384d ONNX neural embeddings [32] cuts `MRR` exactly in half (`0.8257 → 0.4152`), removing `BiTemporalMemoryStore` sinks temporal accuracy from `100%` to `33.3%` (`−66.7 pp`), and removing the entity graph / A-MEM [12, 13] trims `Recall@3` by `−5.7 pp`.*

The statistical orthogonality of these three effects is striking:
- **Dense 384d ONNX embeddings (`paraphrase-multilingual-MiniLM-L12-v2` [32]):** deliver the largest gain in Spanish semantic paraphrase retrieval (**`+0.4105` MRR**, **`+51.43 pp` Recall@3**), with minimal standard deviation ($\sigma = 0.0104$).
- **Bi-temporal store (`BiTemporalMemoryStore` [10, 14]):** contributes **`+66.67 pp`** in `as_of` temporal reasoning without disturbing semantic `MRR` (`0.8257` invariant).
- **Entity graph + retrospective A-MEM links [12]:** rescues multi-hop associative bridge queries where neither lexical match nor dense vectors alone suffice (**`+5.72 pp` Recall@3**).

---

## 6. Paired `90`-Day (`8,640`-Tick) Local-LLM Simulations: Run 1 vs. Optimized Run 2 vs. Non-LLM Control

An NPC simulator only proves its maturity when subjected to **real full-season runs using local LLMs on CPU**, measuring wall-clock runtimes, per-model latencies, error/fallback rates, textual diversity, and biographical coherence after three simulated months. [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py) (`669` lines) implements a **common-seed paired experimental protocol (`seed = 42`, `205` NPCs, `90` days = `8,640` ticks)** with `7` checkpoints (`D1, D15, D30, D45, D60, D75, D90`) in which both branches —`Sin_LLM_Local` (pure heuristic control) and `Con_LLM_Local_Dual` (primary `Gemma 4 E2B` + fast `LFM3 1.7B` via LM Studio at `http://localhost:1234/v1`)— execute the exact same player turns, `NPC↔NPC` dialogues, *ExpeL* episodes, *Dreaming* consolidations, and final Day 90 evaluation battery.

**Diagram 3** summarizes the exact experimental sequence of the paired protocol and the Day 90 head-to-head probe:

```mermaid
sequenceDiagram
    participant HAR as "Paired Harness (seed=42)"
    participant HEU as "Branch A: No Local LLM"
    participant DUAL as "Branch B: Dual-LLM Router"
    participant G4 as "Gemma 4 E2B (Primary)"
    participant LFM as "LFM3 1.7B (Fast)"

    HAR->>HEU: Common seed T-0 (205 NPCs, treatise, market, weather)
    HAR->>DUAL: Common seed T-0 + 4-Layer Ingestion (4 facts, 5 edges)
    loop 7 Checkpoints (Days 1, 15, 30, 45, 60, 75, 90 · 8,640 ticks)
        HAR->>HEU: Player Turn + NPC↔NPC + ExpeL + Dreaming (0 APIs)
        HAR->>DUAL: Player Turn (unless resolved by FastDecisionGate 0 tok)
        DUAL->>G4: Primary chat + System 2 (reasoning_effort='none')
        DUAL->>LFM: Secondary (80 tok) + NPC↔NPC + Dreaming + ExpeL
        G4-->>DUAL: FACS response + <memory_ops>
        LFM-->>DUAL: Remark / Reflection / Dialogue (0 fallbacks in R2)
    end
    Note over HAR,G4: Day 90 (T-8710): Live head-to-head test (4 probes P1–P4)
    HAR->>G4: 4 Probes with Cortex v40 (~1,053 tok) -> 4/4 PASS (9.03 s)
    HAR->>G4: 4 Probes with Full-History 4K (~4,446 tok, 684 trunc) -> 0/4 FAIL (19.48 s)
```

*Diagram 3. Experimental sequence (`sequenceDiagram`) of the paired `90`-day (`8,640`-tick) simulations in [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py) and final live validation with `Gemma 4 E2B`.*

### 6.1 Longitudinal Comparison: Run 1 (Pre-Optimization) vs. Run 2 (Micro-Optimizations) vs. Non-LLM Control

Between **Run 1** ([`data/seasonal_llm_vs_heuristic_report.json`](../../../data/seasonal_llm_vs_heuristic_report.json)) and **Run 2** ([`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`](../../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json)), four surgical micro-optimizations audited in **Article 03** were applied: (1) `reasoning_effort="none"` to suppress hidden chain-of-thought tokens in hybrid models; (2) automatic bypass of secondary speaker commentary whenever `FastDecisionGate` resolves the primary turn; (3) tightened `80`-token ceiling for secondary commentary in `LFM3 1.7B`; and (4) deterministic sanitization of FACS stage directions and multi-turn patterns.

**Table 7** and **Figure 6** document the exact quantitative impact across all `8,640` ticks:

| Measured Dimension (`90` Days · `8,640` Ticks · `seed=42`) | Non-LLM Control (Run 2) | Dual LLM **Run 1** (Pre-Opt.) | Dual LLM **Run 2** (Optimized) | Improvement Run 2 vs. Run 1 / Heuristic |
| :--- | :---: | :---: | :---: | :--- |
| **Total wall-clock time (`total_wall_sec`)** | `70.87 s` | `1,214.02 s` (`20.2 min`) | **`946.55 s`** (`15.8 min`) | **`−267.47 s` (`−22.0%`)** vs. Run 1 |
| **Total LLM calls (`primary` / `fast`)** | `0` | `14` / `18` (`32` total) | `14` / `17` (`31` total) | `0` routing `single_fallback` events |
| **Fallbacks `LFM3 1.7B` / `Gemma 4 E2B`** | N/A | `3` / `0` (`90.6%` success) | **`0` / `0` (`100.0%` success)** | **`−100%` failures** (`31/31` succeeded) |
| **Mean speed `Gemma 4 E2B` (`tok/s`)** | N/A | `4.3 tok/s` (`17.75 s/req`) | **`6.7 tok/s`** (`17.10 s/req`) | **`+55.8%`** generative throughput |
| **Mean speed `LFM3 1.7B` (`tok/s`)** | N/A | — (`3` fallbacks) | **`7.3 tok/s`** (`2,361` gen. tok) | Complete stability on CPU |
| **Treatise ingestion (facts / graph edges)** | `1` / `2` (`38.3 ms`) | `4` / `5` (`31.0 s`) | **`4` / `5`** (`45.6 s`) | **`4×` facts** and **`2.5×` edges** vs. heuristic |
| **Jaccard `dreaming_reflections` (`7` cycles)** | `0.0190` (template) | — | **`0.8389`** (`TTR 0.521`) | **`44.2×` conceptual diversity** |
| **Uniqueness / Jaccard `npc_to_npc_dialogue` (`21` turns)** | `38.1%` / `0.7307` (`TTR 0.153`) | — | **`100.0%` / `0.9054`** (`TTR 0.540`) | **`3.5×` lexical richness (`TTR`)** |
| **Jaccard `expel_lessons` / `system2_reflections`** | `0.7761` / `0.6190` | — | **`0.8954` / `0.9512`** | Qualitative leap in reflective synthesis |
| **Day 90 evaluation (`12Q` ground-truth)** | `12/12` (`100%`) | `12/12` (`615.8` tok, `p50 20.2 ms`) | **`12/12` (`536.2` tok, `p50 0.319 ms`)** | **`−12.9%` tokens** & **`63×` p50** (`2` gate hits) |
| **Day 90 population and marriages** | `210` NPCs (`5` births, `45` weddings) | `211` NPCs (`6` births, `45` weddings) | `209` NPCs (`4` births, `45` weddings) | Organic living demography in both branches |

*Table 7. Full comparison of the paired `90`-day (`8,640`-tick) seasonal simulations contrasting the non-LLM heuristic control, Run 1, and optimized Run 2 (`data/seasonal_llm_vs_heuristic_report*.json`).*

![Paired 90-Day Simulations (Run 1 vs. Run 2 vs. Non-LLM) and Live Day 90 Head-to-Head Proof with Gemma 4 E2B](images/art06_fig06_simulaciones_90dias_run1_run2_headtohead.svg)

*Figure 6. (A) Quantitative gains between Run 1 and Run 2 on the Dual Router (`−22.0%` wall-clock time, `+55.8%` `Gemma 4 E2B` speed, elimination of all `3` `LFM3 1.7B` fallbacks, and `−12.9%` Day 90 tokens). (B) Linguistic diversity leap (pairwise Jaccard distance) of Dual LLM over the heuristic engine across *Dreaming*, `NPC↔NPC` dialogue, System 2, and *ExpeL*. (C) Live Day 90 head-to-head results on `4` probes with real `Gemma 4 E2B` (`4/4` v40 vs. `0/4` Full-History 4K).*

### 6.2 Live Day 90 Head-to-Head Proof with Real `Gemma 4 E2B` (`4/4` vs. `0/4`)

To eliminate any suspicion that the symbolic query evaluator in Section 3 might diverge from a **real neural language model** after three simulated months, at the end of Day 90 (`T-8710`) the harness fires four open-ended probes directly against live **`google/gemma-4-e2b`**, feeding it once with the context bundle compiled by **Decoupled Cortex v40** and a second time with the **`Full-History 4K`** FIFO window (both built from the exact same `90`-day chronicle):

| Day 90 Probe (Live `Gemma 4 E2B` · Run 2) | v40: Matched Keys | v40: Real Tokens (`in`/`out`) | v40: Latency (`s`) | 4K FIFO: Matched Keys | 4K FIFO: Real Tokens (`in`/`out`) | 4K FIFO: Latency (`s`) | Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`P1_gratitud_90d`** (roof + culinary specialty) | **`4 / 5`** | `1,121` / `56` | **`9.33 s`** | `1 / 5` (`684` trunc.) | `4,456` / `45` | `46.29 s` | **v40 PASS · 4K FAIL** |
| **`P2_precio_bitemporal_actual`** (current price) | **`2 / 2`** | `1,135` / `30` | `8.50 s` | `0 / 2` (`684` trunc.) | `4,446` / `30` | `7.34 s` | **v40 PASS · 4K FAIL** |
| **`P3_salud_y_curandera`** (`Elena`'s treatment) | **`4 / 4`** | `895` / `42` | **`6.58 s`** | `0 / 4` (`684` trunc.) | `4,440` / `40` | `12.39 s` | **v40 PASS · 4K FAIL** |
| **`P4_preferencia_interlocutor`** (`<human>` preference) | **`2 / 2`** | `1,063` / `41` | **`11.73 s`** | `0 / 2` (`684` trunc.) | `4,443` / `51` | `11.90 s` | **v40 PASS · 4K FAIL** |
| **Mean / Total Run 2 (`Gemma 4 E2B`)** | **`4 / 4` (`100%`)** | **`1,053.5` in** | **`9.03 s`** | **`0 / 4` (`0%`)** | **`4,446.2` in (`4.22×`)** | **`19.48 s` (`2.16×`)** | **v40 `4/4` vs. 4K `0/4`** |
| **Mean / Total Run 1 (independent replicate)** | **`4 / 4` (`100%`)** | **`1,020.8` in** | **`10.34 s`** | **`0 / 4` (`0%`)** | **`4,460.2` in (`4.37×`)** | **`19.15 s` (`1.85×`)** | **Replicated `100%`** |

*Table 8. Exact results of the live head-to-head test with real `google/gemma-4-e2b` after `90` simulated days (`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`). Hypothesis $H_4$ is doubly replicated across Run 1 and Run 2: v40 lifts accuracy from `0%` to `100%` while sending `4.22×` fewer real prompt tokens and replying **`2.16×` faster** (`9.03 s` vs. `19.48 s`, with `46.29 s` spikes during saturated `4K` prefill).*

The verbatim response of `Gemma 4 E2B` on `P1_gratitud_90d` illustrates the qualitative gulf beyond dispute *(translated from the original Spanish simulation transcript)*: under **v40**, `Valia` replies spontaneously, *"I remember clearly that it was Adventurer who proved to be more than a mere traveler by helping me repair the inn's roof. Nowadays, my specialty is serving the exquisite Spiced Forest Venison Stew"*; under **Full-History 4K**, the exact same model confesses the amnesia induced by evicting `684` entries: *"I have no specific memories of who repaired my roof or of my current specialty, since I only recorded neighborhood conversations about everyday chores."*

From an inferential standpoint, even at the small per-run sample size of the live test ($n = 4$ probes per system), a two-sided Fisher's exact test yields $p = \dfrac{1}{\binom{8}{4}} = \dfrac{1}{70} = \mathbf{0.0143}$ in each individual run, and pooling both independent replicates (Run 1 + Run 2: **`8/8` v40 versus `0/8` 4K**):

$$p_{\text{Fisher}}(\text{8/8 vs. 0/8}) = \frac{1}{\binom{16}{8}} = \frac{1}{12,870} = \mathbf{7.77 \times 10^{-5}}$$

### 6.3 Longitudinal Trace Across the `7` Checkpoints (`D1` $\rightarrow$ `D90`, Run 2)

To visualize how `FastDecisionGate`, `SleepTimeDreamingEngine`, and the Dual-LLM Router cooperate in real time over the full season, **Table 8b** details all seven checkpoints measured in Run 2 (`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`):

| Checkpoint (`Tick`) | Valley Weather (Dual LLM) | Active Memories `Valia` (Heur. / LLM) | Heur. Chat Latency (`ms`) | Dual LLM Chat Latency (`ms`) | Engine Invoked in Dual LLM | *Dreaming* Pruning (LLM) |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: |
| **Day 1** (`T-166`) | Sunny and Clear | `56` / `58` | `1,563.5` | `35,609.5` | `gemma-4-e2b` (`primary`) | `0` (`58` ret.) |
| **Day 15** (`T-1510`) | Partly Cloudy | `70` / `74` | **`46.2`** (`0 tok`) | **`28.8`** (`0 tok`) | **`FastDecisionGate` (`block_commerce`)** | `3` (`74` ret.) |
| **Day 30** (`T-2950`) | Light Mild Rain | `81` / `75` | `2,424.2` | `71,800.3` | `gemma-4-e2b` + `lfm3-1.7b` | `3` (`74` ret.) |
| **Day 45** (`T-4390`) | Thunderstorm | `86` / `83` | `2,787.3` | `71,104.9` | `gemma-4-e2b` + `lfm3-1.7b` | `4` (`83` ret.) |
| **Day 60** (`T-5830`) | Gale-Force Wind | `95` / `91` | **`58.3`** (`0 tok`) | **`430.8`** (`0 tok`) | **`FastDecisionGate` (`query_catalog`)** | `3` (`91` ret.) |
| **Day 75** (`T-7270`) | Light Mild Rain | `107` / `99` | `1,026.0` | `75,680.7` | `gemma-4-e2b` + `lfm3-1.7b` | `5` (`98` ret.) |
| **Day 90** (`T-8710`) | Thunderstorm | `119` / **`109`** | `3,725.3` | `76,784.9` | `gemma-4-e2b` + `lfm3-1.7b` | `7` (`109` ret.) |

*Table 8b. Complete trace of the `7` checkpoints in Run 2 (`8,640` ticks). Note the stark contrast on Days 15 and 60: when the turn corresponds to an anti-fraud block or an artisan-offer lookup, `FastDecisionGate` resolves in **`28.8 ms`** and **`430.8 ms`** with **`0` LLM tokens** (a **`>1,200×`** speedup over a deliberative turn invoking both local LLMs), while overnight *Dreaming* pruning caps `Valia`'s active archive at just **`109` memories** after three full months.*

---

## 7. CPU Performance Profiling (`cProfile`), Linear Scaling, and Instrumentation Overhead Analysis

Real-time scalability on consumer hardware without a dedicated GPU is a first-order requirement for living worlds [5, 6]. To audit with scientific rigor exactly where every millisecond of CPU time goes across all **`205` NPCs**, we execute a dual protocol over `480` ticks (`5` full simulated days) with `4` focal hydrated agents (`Valia`, `Bruno`, `Tressa`, `Belisario`), the territorial market, and Phases 1–8 active:

1. **Instrumented measurement with `cProfile` + `tracemalloc`** to extract the full call tree and exact CPU share per function.
2. **Clean wall-clock measurement without profilers** (pure `time.perf_counter()`) over the same `480` ticks and across a hydrated-agent sweep $N_{\text{hyd}} \in \{0, 4, 12, 24\}$, avoiding the common fallacy of mistaking instrumented timing for real production latency.

### 7.1 Top-12 CPU Hotspots (`cProfile`) and Amdahl's Law

**Table 9** lists the `12` project functions with the highest cumulative CPU time over `480` ticks (`15,287.2 ms` cumulative inside `step()` under combined `cProfile + tracemalloc` instrumentation):

| Rank | Module & Function | Line | Calls (`480` ticks) | Self Time (`self ms`) | Cumulative Time (`cum ms`) | Share of `step()` (%) | Architectural Interpretation |
| :-: | :--- | :-: | :---: | :---: | :---: | :---: | :--- |
| `1` | `core/autonomous_simulation.py` · `step()` | [`L242`](../../../core/autonomous_simulation.py#L242) | `480` | `39.1` | `15,287.2` | `100.0%` | Master circadian loop + Phases 1–8 |
| `2` | `core/autonomous_simulation.py` · `_evaluate_and_move_npcs()` | [`L581`](../../../core/autonomous_simulation.py#L581) | `480` | `622.1` | `9,883.0` | **`64.6%`** | Mobility core and CogLOD evaluation |
| `3` | `core/autonomous_simulation.py` · `_determine_target_location()` | [`L143`](../../../core/autonomous_simulation.py#L143) | `59,700` | `913.9` | `8,294.2` | **`54.3%`** | Dispatch with lossless memoization cache |
| `4` | `core/autonomy_engine.py` · `choose_action()` | [`L155`](../../../core/autonomy_engine.py#L155) | **`14,650`** | `4,652.2` | `6,784.6` | **`44.4%`** | `UtilityGOAPPlanner` (`9` goals + phobias) |
| `5` | `core/autonomous_simulation.py` · `_simulate_spontaneous_interactions()` | [`L700`](../../../core/autonomous_simulation.py#L700) | `480` | `87.6` | `2,365.7` | `15.5%` | In-room encounters + social diffusion |
| `6` | `core/npc_dialogue_engine.py` · `conduct_dialogue()` | [`L105`](../../../core/npc_dialogue_engine.py#L105) | `708` | `295.3` | `2,125.2` | `13.9%` | Grounded `NPC↔NPC` dialogue synthesis |
| `7` | `core/npc_dialogue_engine.py` · `_extract_speaker_grounding()` | [`L21`](../../../core/npc_dialogue_engine.py#L21) | `1,416` | `36.6` | `1,586.4` | `10.4%` | Per-turn memory grounding extraction |
| `8` | `memory/cognitive_cortex.py` · `retrieve_hybrid_detailed()` | [`L380`](../../../memory/cognitive_cortex.py#L380) | `101` | `611.5` | `1,531.1` | `10.0%` | 5-channel hybrid RRF retrieval |
| `9` | `core/autonomous_simulation.py` · `_process_homeostasis_and_rest()` | [`L829`](../../../core/autonomous_simulation.py#L829) | `480` | `474.7` | `1,195.9` | `7.8%` | D2A drives + circadian rest |
| `10` | `core/chronos_weather.py` · `get_atmospheric_state()` | [`L319`](../../../core/chronos_weather.py#L319) | `960` | `119.5` | `781.6` | `5.1%` | Microclimates & temperatures in `20` biomes |
| `11` | `core/autonomy_engine.py` · `compute_phobia_penalty()` | [`L118`](../../../core/autonomy_engine.py#L118) | `13,440` | `323.1` | `491.9` | `3.2%` | Continuous penalty across `7` phobic archetypes |
| `12` | `memory/cognitive_cortex.py` · `record_memory()` | [`L111`](../../../memory/cognitive_cortex.py#L111) | `1,092` | `68.6` | `483.6` | `3.2%` | Episodic insertion (`lazy_embed=True`) |

*Table 9. Top-12 CPU hotspots measured via `cProfile` over `480` ticks (`205` NPCs, `4` hydrated). Notice the direct confirmation of memoization: out of `59,700` invocations of `_determine_target_location()`, only `14,650` (`24.5%`) reached `choose_action()`, eliding **`45,050` GOAP evaluations (`75.5%`)** with zero loss of accuracy.*

### 7.2 Clean Unprofiled Regimes, Linear Scaling Model, and Instrumentation Overhead

Once `cProfile` and `tracemalloc` are removed, clean wall-clock timings (**Table 10** and **Figure 7**) expose the genuine operating speed of the engine on consumer CPU and quantify the exact profiling distortion factor $\eta_{\text{prof}}$:

$$\eta_{\text{prof}} = \frac{T_{\text{instrumented}}}{T_{\text{clean}}} = \frac{31.89\text{ ms/tick}}{3.39\text{ ms/tick}} = \mathbf{9.41\times}$$

| Operating Regime (`205` NPCs · Local CPU) | Ticks | Mean Latency (`ms/tick`) | Throughput (`ticks/s`) | Simulated Days per Second | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Pure background (`0` hydrated agents)** | `480` | **`0.907 ms/tick`** | **`1,102.5`** | `11.48` days/s | Population `205` + weather + CogLOD only |
| **Standard production (`4` hydrated + Phases 1–8)** | `480` | **`3.390 ms/tick`** | **`295.0`** | **`3.07` days/s** | **`1` full year (`35,040t`) in `118.8 s`** |
| **Flat Tier-1 without cache (`4` hyd., `205` in T1)** | `48` | `6.239 ms/tick` | `160.3` | `1.67` days/s | **`1.84×`** slower than CogLOD + cache |
| **Scaling sweep (`0` / `4` / `12` / `24` hydrated)** | `96` ea. | `1.72` / `3.57` / `4.44` / `8.04` | `582` → `124` | `6.06` → `1.30` days/s | Mild linear slope (`~0.26 ms/tick/NPC`) |
| **Instrumented (`cProfile` + `tracemalloc`)** | `480` | `31.890 ms/tick` | `31.4` | `0.33` days/s | Instrumentation overhead **`9.41×`** |

*Table 10. Clean real-world versus instrumented latencies on consumer CPU (`scratch/art06_empirical_data.json`). Decisive confirmation of hypothesis $H_5$.*

Fitting the hydration sweep $N_{\text{hyd}} \in \{0, 4, 12, 24\}$ via ordinary least squares yields the predictive per-tick latency model over `205` inhabitants:

$$\widehat{T}_{\text{tick}}(N_{\text{hyd}}) \approx \underbrace{1.76\text{ ms}}_{\text{base } 205\text{ NPCs + world}} + \underbrace{0.258\text{ ms} \cdot N_{\text{hyd}}}_{\text{marginal cost per hydrated agent}}, \qquad R^2 \approx 0.98$$

By **Amdahl's Law** [40], because `_evaluate_and_move_npcs()` has already been compressed via `CogLOD` + memoization (`75.5%` hit rate in this run; `78.4%` in the focal sweep of Article 04) down to a `~1.76 ms` floor, simulating an entire region with `24` simultaneously hydrated characters running full 6-modal cortices (`8.04 ms/tick`) still advances **`>120×` faster than real time** (`1` tick = `15` simulated min = `900,000 ms`).

![CPU Performance Anatomy (cProfile), Clean Regimes, and Linear Hydrated-Agent Scaling Curve](images/art06_fig07_perfilado_cpu_cprofile_y_escalado_hidratados.svg)

*Figure 7. (A) Top-10 CPU hotspot functions in `cProfile` (`480` ticks, `205` NPCs). (B) Log-scale comparison of the four latency regimes (`0.91 ms/t` pure background, `3.39 ms/t` full production, `6.24 ms/t` flat uncached, and `31.89 ms/t` instrumented). (C) Empirical linear scaling curve as `0 → 4 → 12 → 24` full agents are hydrated (`0.26 ms/tick` per additional agent).*

---

## 8. RAM Profiling (`tracemalloc`), `MemoryProfiler` Audit, and Anti-Leak Guarantees

The second axis of hypothesis **$H_5$** requires demonstrating that simulating `205` NPCs suffers neither memory leaks nor quadratic $O(N^2)$ blow-up across simulated days and weeks. We combine two complementary instruments: Python's native heap allocation tracer (`tracemalloc`, sampled every `48` ticks = `0.5` days across `5` days) and the structural per-layer audit [`PopulationMemoryAudit`](../../../core/memory_profiler.py#L454-L511) ([`MemoryProfiler.profile_agent()`](../../../core/memory_profiler.py#L127-L413)).

### 8.1 Python Heap Curve (`tracemalloc`) and Anti-Leak Bounds

As shown in the left panel of **Figure 8**, the Python heap footprint starts at **`0.706 MB`** at `T-0` (catalog of `205` NPCs, `20` biomes, `162` rooms, `100` plots, 3G genealogy graph, and `78` seed bonds) and rises smoothly as the `4` hydrated agents log memories and the social network expands from `78 → 408` bonds:
- **Day 1 (`T-96`):** `1.606 MB` current / `1.660 MB` peak (`175` bonds).
- **Day 2 (`T-192`):** `2.027 MB` current / `2.126 MB` peak (`246` bonds).
- **Day 3 (`T-288`):** `2.976 MB` current / `3.076 MB` peak (`314` bonds).
- **Day 4 (`T-384`):** `3.498 MB` current / `3.795 MB` peak (`361` bonds).
- **Day 5 (`T-480`):** **`3.717 MB` current / `4.021 MB` peak** (`408` bonds), decelerating sharply between Day 4.5 (`3.701 MB`) and Day 5.0 (`3.717 MB`, barely **`+16 KB` net** in half a day!).

On top of this `~4 MB` Python footprint sits only the shared *singleton* CPU ONNX neural embedding engine (quantized `paraphrase-multilingual-MiniLM-L12-v2`: `224.16 MB` on disk, loaded once in native memory for all `205` NPCs). Freedom from unbounded growth over multi-year horizons is enforced by **four deterministic code-level ceilings**:
1. **Superficial bond pruning:** `SocialBondsEngine.prune_stale_stranger_bonds(max_bonds=2500)` caps 5D edges to prevent hitting the quadratic `20,910`-pair ceiling.
2. **Inactive *Dreaming* archive cap:** `SleepTimeDreamingEngine` retains high-importance/high-valence memories and trims the inactive archive to `120` items per agent (**Article 04**).
3. **Ring-buffered event and contract logs:** `autonomous_events_log` truncates to the latest `150` persisted events, `MoralLedger` to the latest `60` entries, and inactive `mentorships` to `200`.
4. **Deferred embedding (`lazy_embed=True`):** routine episodes do not generate 384d vectors until queried or consolidated, avoiding allocation of tens of thousands of redundant *float32* arrays.

### 8.2 Breakdown by Cognitive Layer (`MemoryProfiler`)

**Table 11** and the right panel of **Figure 8** present the live breakdown returned by [`PopulationMemoryAudit.audit_population()`](../../../core/memory_profiler.py#L480-L484) across the four focal agents after `5` days (`480` ticks):

| Hydrated Agent | Total Memory (`KB`) | Estimated Total Tokens | Episodic (`items` / `%` bytes) | Bi-Temporal (`facts` / `KB`) | Entity Graph (`nodes+edges` / `KB`) | *Skills* (`n` / `KB`) | *Core Memory* (`4` blocks / `KB`) | Saturation Diagnosis |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Belisario`** | `46.15 KB` | `4,628` | `90` / `84.5%` | `8` / `1.83 KB` | `44` / `1.55 KB` | `3` / `1.51 KB` | `1.35 KB` | `MODERATE` (healthy) |
| **`Bruno`** | `39.78 KB` | `4,314` | `66` / `74.3%` | `12` / `2.65 KB` | `66` / `2.58 KB` | `5` / `2.53 KB` | `1.64 KB` | `MODERATE` (healthy) |
| **`Valia`** | `28.71 KB` | `3,699` | `47` / `74.9%` | `9` / `2.12 KB` | `40` / `1.25 KB` | `3` / `1.50 KB` | `1.70 KB` | `MODERATE` (healthy) |
| **`Tressa`** | `25.93 KB` | `3,196` | `42` / `75.3%` | `8` / `1.88 KB` | `43` / `1.43 KB` | `2` / `0.97 KB` | `1.52 KB` | `MODERATE` (healthy) |
| **Mean (`4` NPCs)** | **`35.14 KB`** | **`3,959`** | `61.3` / `77.3%` | `9.3` / `2.12 KB` | `48.3` / `1.70 KB` | `3.3` / `1.63 KB` | `1.55 KB` | **`0` `CRITICAL` alerts** |

*Table 11. Layer-by-layer footprint in bytes and estimated tokens produced by [`core/memory_profiler.py`](../../../core/memory_profiler.py#L127-L484) after `480` ticks. Even with `3,959` total tokens stored in the cortex, the RRF retriever injects only ~`550` relevant tokens per turn into the LLM prompt.*

![RAM Profiling (tracemalloc) and Cognitive Layer Breakdown (MemoryProfiler)](images/art06_fig08_perfilado_ram_tracemalloc_y_memory_profiler.svg)

*Figure 8. (A) Evolution of the Python heap measured by `tracemalloc` (`0.71 → 3.72 MB` current, `4.02 MB` peak) alongside 5D social bond expansion (`78 → 408`) and anti-leak ceiling summary. (B) Stacked bars per cognitive layer returned by `MemoryProfiler` for the four hydrated agents on Day 5 (`74%–85%` episodic, the remainder compactly distributed across bi-temporal, graph, skills, *Core Memory*, and HTN).*

---

## 9. Atomic `SQLite (WAL)` Persistence, `JSON` Export, and Crash Recovery (`1d` $\rightarrow$ `30d`)

A persistent living-world laboratory requires that all cognitive, social, economic, and legislative state survive server restarts or machine migrations intact without partial corruption [16, 41]. [`SQLiteStateStore`](../../../memory/persistence.py#L34-L732) implements a transactional store in a single local file (`data/aethelgard.db`) configured with **`PRAGMA journal_mode=WAL`** (*Write-Ahead Logging* [41]) and **`PRAGMA foreign_keys=ON`** ([`memory/persistence.py#L45-L57`](../../../memory/persistence.py#L45-L57)).

WAL mode delivers three decisive advantages inside a multithreaded web server (`ThreadingHTTPServer`): (a) concurrent reads from the Web Observatory never block during a transactional dump; (b) sequential appends to the `-wal` log sharply reduce random disk synchronizations (`fsync`), keeping save latencies in the tens of milliseconds; and (c) the `try / commit / except rollback` boundary guarantees all-or-nothing atomicity against power cuts or runtime exceptions.

### 9.1 Physical Relational Schema of `8` Tables

**Diagram 4** shows the exact physical schema created by [`SQLiteStateStore._init_schema()`](../../../memory/persistence.py#L59-L162), featuring referential cascades (`ON DELETE CASCADE`) from `agents` to the six cognitive-memory tables alongside the key–JSON store `world_state` (`14` institutional keys spanning Phases 1–8):

```mermaid
erDiagram
    WORLD_STATE {
        text key PK
        text value_json
        real updated_at
    }
    AGENTS ||--o{ CORE_MEMORY_BLOCKS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ CORTEX_MEMORIES : "ON_DELETE_CASCADE"
    AGENTS ||--o{ BITEMPORAL_FACTS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ ENTITY_RELATIONS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ PROCEDURAL_SKILLS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ ARCHIVAL_DOCUMENTS : "ON_DELETE_CASCADE"

    AGENTS {
        text name PK
        text role
        text current_goal
        int autonomy_unlocked
        int internal_tick
        text pad_json
        text drives_json
        real silver_coins
        text beliefs_json
    }
    CORE_MEMORY_BLOCKS {
        text agent_name PK
        text label PK
        text value
        int char_limit
        int read_only
    }
    CORTEX_MEMORIES {
        text id PK
        text agent_name FK
        text modality
        text content
        int tick
        real importance
        int is_active
        text embedding_json
    }
    BITEMPORAL_FACTS {
        text id PK
        text agent_name FK
        text subject
        text predicate
        text object_value
        int event_tick
        int valid_until_tick
        int is_current
    }
    ENTITY_RELATIONS {
        text agent_name PK
        text source_entity PK
        text target_entity PK
        text relation_type PK
        real weight
        real sentiment
    }
    PROCEDURAL_SKILLS {
        text agent_name PK
        text skill_id PK
        text skill_json
    }
    ARCHIVAL_DOCUMENTS {
        text agent_name PK
        text doc_id PK
        text doc_json
    }
```

*Diagram 4. Physical schema (`erDiagram`) of the `8` relational tables in [`memory/persistence.py#L59-L162`](../../../memory/persistence.py#L59-L162). The `agents.pad_json` column serializes PAD affect [35], `agents.beliefs_json` persists 1st- and 2nd-order ToM mental models [37], and `procedural_skills` stores executable *Voyager* skills [2].*

### 9.2 Longitudinal `SQLite WAL` and `JSON` Export Benchmark (`1`, `7`, `14`, and `30` Days)

To test hypothesis **$H_6$**, we run a world with **`205` NPCs and `6` fully hydrated agents** (`Valia`, `Bruno`, `Tressa`, `Belisario`, `Elena`, `Julian`) across **`30` simulated days (`2,880` ticks)**, timing at milestones `D1`, `D7`, `D14`, and `D30` all three critical operations —[`save_world()`](../../../memory/persistence.py#L164-L390), [`load_world()`](../../../memory/persistence.py#L392-L669) into a freshly instantiated `WorldServer`, and [`export_json()`](../../../memory/persistence.py#L671-L732)— together with exact on-disk file sizes and per-table row counts (**Table 12** and **Figure 9**):

| Horizon (`Ticks`) | `save_world` WAL (`ms`) | `load_world` Reload (`ms`) | `export_json` (`ms`) | `.db` Size (`KB`) | `.json` Size (`KB`) | `cortex_memories` | `bitemporal_facts` | `entity_relations` | `procedural_skills` | 5D Bonds | Round-Trip Integrity |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Day 1** (`96t`) | **`44.29`** | **`30.78`** | `41.34` | `696.0` | `756.8` | `324` | `36` | `10` | `6` | `184` | **`100%` OK ✓** |
| **Day 7** (`672t`) | **`48.33`** | **`31.59`** | `75.94` | `1,152.0` | `1,577.8` | `1,001` | `64` | `28` | `15` | `482` | **`100%` OK ✓** |
| **Day 14** (`1,344t`) | `121.03` | `128.24` | `173.02` | `1,444.0` | `1,948.4` | `1,117` | `93` | `36` | `19` | `686` | **`100%` OK ✓** |
| **Day 30** (`2,880t`) | **`104.93`** | **`164.30`** | `131.13` | **`1,680.0` (`1.64 MB`)** | `2,213.2` | **`1,220`** | `119` | `40` | `21` | `1,007` | **`100%` OK ✓** |

*Table 12. Live benchmark of atomic `SQLite (WAL)` persistence and scientific `JSON` export over `205` NPCs and `6` hydrated agents (`scratch/art06_empirical_data.json`). In addition, `world_state` stays constant at `14` institutional keys, `core_memory_blocks` at `24` blocks (`4 × 6` agents), and `archival_documents` grows from `9 → 13` treatises.*

![Atomic SQLite (WAL) Persistence and JSON Export Benchmark Across 1- to 30-Day Horizons](images/art06_fig09_persistencia_sqlite_wal_y_export_json_30dias.svg)

*Figure 9. (A) Latencies of `save_world` (`44–121 ms`), `load_world` (`31–164 ms`), and `export_json` (`41–173 ms`) between Days 1 and 30. (B) Sublinear on-disk growth of the `.db` file (`696 → 1,680 KB`) and `.json` dump (`757 → 2,213 KB`). (C) Exact row counts per `SQLite` table: between Day 7 and Day 30 (`+23` days), `cortex_memories` adds only `+219` rows (`+21.9%`) thanks to overnight *Dreaming* consolidation [9], confirming $H_6$.*

The deceleration in database growth is telling: over the first `7` days the database expands at `+65.1 KB/day` as initial memories populate; between Day 7 and Day 30, once `SleepTimeDreamingEngine` enters steady state (deduplication and Ebbinghaus pruning), the growth rate drops to **`+22.9 KB/day`** (**`2.84×` lower**), storing a full month of multi-agent simulation in **`1.64 MB`** with atomic commits in barely **`0.10 s`**.

The transactional save, fault-isolation, and round-trip verification protocol implemented in `SQLiteStateStore` is summarized in **Diagram 7** (alongside the projected disk-volume model $\widehat{V}_{\text{DB}}(D)$):

$$\widehat{V}_{\text{DB}}(D) \approx \begin{cases} 631 + 65.1 \cdot D\text{ KB} & \text{if } 1 \le D \le 7 \;\;(\text{initial warm-up phase}) \\ 1,152 + 22.9 \cdot (D - 7)\text{ KB} & \text{if } D > 7 \;\;(\text{Dreaming steady-state regime}) \end{cases}$$

```mermaid
sequenceDiagram
    participant WS as "WorldServer (RAM · 205 NPCs)"
    participant ST as "SQLiteStateStore (WAL)"
    participant DB as "data/aethelgard.db + -wal"
    participant WS2 as "Fresh WorldServer (Reload)"

    WS->>ST: save_world(world_server, city_market)
    ST->>DB: BEGIN IMMEDIATE (PRAGMA journal_mode=WAL · foreign_keys=ON)
    ST->>DB: INSERT OR REPLACE world_state (14 Phase 1–8 blobs)
    ST->>DB: DELETE FROM agents (CASCADE) + INSERT agents + 6 cortex tables
    alt No I/O errors
        ST->>DB: Atomic COMMIT (44–121 ms · 0 read locks)
    else Exception or crash
        ST->>DB: Full ROLLBACK (prior state intact)
    end
    Note over WS2,DB: Cold server restart (Crash-Recovery Test)
    WS2->>ST: load_world(ws_reload, city_market)
    ST->>DB: SELECT world_state + 7 agent tables (31–164 ms)
    ST-->>WS2: Restores tick, 205 NPCs, as_of laws, bonds, secrets & ToM (100% OK)
```

*Diagram 7. Transactional persistence and cold-restart recovery protocol (`sequenceDiagram`) implemented in [`memory/persistence.py`](../../../memory/persistence.py#L45-L669).*

---

## 10. Software Engineering, Lock-Free HTTP Concurrency, Web Observatory, and `pytest` Suite (`67` Tests)

A research architecture is only transferable to production and auditable by third parties if its underlying codebase is free of fragile monoliths, concurrency bottlenecks, and silenced exceptions [43]. In this section we run an automated audit of the core codebase (`96` `.py` files, `29,665` lines of Python code, `7` modular web assets) and the updated suite of **`67` automated tests** across `14` modules.

### 10.1 Lock-Free HTTP Concurrency (`72` REST Routes) and Modular Web Observatory

[`server.py`](../../../server.py) (`258` lines) simultaneously serves the static Web Observatory (`web/`) and dispatches in $O(1)$ all **`72` REST routes** explicitly registered in [`core/api_routes.py`](../../../core/api_routes.py) (`713` lines). Its concurrency design strictly partitions routes across four dispatch tables depending on whether they require mutual exclusion on `world_server.state_lock` or execute **outside the global lock (*lock-free*)** so that a slow local-LLM generation (`10–30 s`) never freezes reads from the 2D Cartographic Atlas or the *Brain Inspector*:

- **`GET_LOCKED_ROUTES` (`30` routes, [`core/api_routes.py#L286`](../../../core/api_routes.py#L286)):** instantaneous reads (`<2 ms`) of world state, spatial map, climate transit, brains, `MemoryProfiler`, evolution, market, reputation, factions, genealogy, bonds, health, and justice.
- **`GET_UNLOCKED_ROUTES` (`6` lock-free routes, [`core/api_routes.py#L75`](../../../core/api_routes.py#L75)):** `/api/llm/status`, `/api/llm/models`, `/api/llm/router`, `/api/benchmarks/run`, `/api/benchmarks/ablation`, and `/api/benchmarks/compare_baseline`.
- **`POST_LOCKED_ROUTES` (`29` routes, [`core/api_routes.py#L398`](../../../core/api_routes.py#L398)):** atomic mutations for simulation, commerce, assemblies, kinship, secrets, health/justice, and persistence (hardened against path traversal and arbitrary file extensions by [`_resolve_safe_persistence_path()`](../../../server.py#L53-L87), which confines all HTTP reads/writes strictly within `data/`).
- **`POST_UNLOCKED_ROUTES` (`7` lock-free routes, [`core/api_routes.py#L383`](../../../core/api_routes.py#L383)):** `/api/chat/say`, `/api/chat/whisper`, `/api/llm/config`, `/api/llm/router`, `/api/llm/select`, `/api/llm/benchmark`, and `/api/llm/query`.

**Diagram 5** illustrates the concurrent request flow spanning the modular Web Observatory (`0` inline CSS/JS), `ThreadingHTTPServer`, the route firewall, and the simulation and LLM engines:

```mermaid
flowchart LR
    subgraph WEB ["Modular Web Observatory (0 inline CSS/JS)"]
        HTML["web/index.html (1,793 L)"]
        CSS["web/styles.css (786 L)"]
        CART["cartography_engine.js (2,405 L)<br/>2D Atlas · 20 Biomes · 30 Passes"]
        APP["app.js (1,871 L)<br/>Chat · Rooms · Commerce"]
        BRAIN["brain_modal.js (1,293 L)<br/>Canvas Graphs · Core · as_of"]
        LAB["lab_ui.js (1,099 L)<br/>Phases 2–8 Lab · Benchmarks"]
    end

    subgraph HTTP ["server.py (258 L) · ThreadingHTTPServer"]
        DISP["O(1) Dispatch · core/api_routes.py<br/>72 REST Endpoints"]
        LOCK["59 Routes with state_lock<br/>30 GET + 29 POST (<2 ms)"]
        FREE["13 Lock-Free Routes<br/>6 GET + 7 POST (LLM / Bench)"]
        SAFE["_resolve_safe_persistence_path()<br/>Anti-Path-Traversal -> data/ only"]
    end

    subgraph CORE ["Cognitive Backend & Persistence"]
        WS["WorldServer (538 L) + 205 NPCs"]
        LLM["Dual LLM Router<br/>Gemma 4 E2B + LFM3 1.7B"]
        DB["SQLiteStateStore (WAL)<br/>data/aethelgard.db"]
    end

    WEB --> DISP
    DISP --> LOCK
    DISP --> FREE
    LOCK --> WS
    LOCK --> SAFE
    SAFE --> DB
    FREE --> LLM
    LLM -. "brief lock only when committing turn" .-> WS
```

*Diagram 5. Concurrency architecture (`flowchart LR`) of the HTTP/REST server (`72` routes) and the modular Web Observatory (`7` standalone assets, `0` inline CSS/JS). The `13` lock-free routes decouple network I/O toward the local LLM from shared simulator state.*

### 10.2 Automated `pytest` Suite (`14` Modules · `67` Tests) and Anti-Monolith Refactoring

Regression coverage spans `14` specialized files in [`tests/`](../../../tests/) (**Table 13** and **Figure 10A**, whose baseline profiling snapshot covered the `13` core modules / `64` tests prior to adding the `3` *Cognitive Seeding* tests for El Salón de las Rosas):

| Test File (`tests/`) | Tests | Time (`s`) | Verified Scope |
| :--- | :---: | :---: | :--- |
| [`test_phase1_core.py`](../../../tests/test_phase1_core.py) | `8` | `0.83` | `205`-NPC catalog, `20` biomes, `30` passes, `162` rooms, legacy-string hygiene* |
| [`test_phase2_research.py`](../../../tests/test_phase2_research.py) | `7` | `86.41` | Bi-temporal `as_of`, 5-channel RRF, `ToM`, `FastDecisionGate`, *Dreaming*, `CogLOD` |
| [`test_phase3_living_world.py`](../../../tests/test_phase3_living_world.py) | `4` | `22.60` | 2-week gratitude, fraud/guild rumor, treatise $\rightarrow$ market, seeding |
| [`test_phase4_real_autonomy.py`](../../../tests/test_phase4_real_autonomy.py) | `6` | `19.79` | D2A homeostasis, phobias, self-study, *ExpeL*, `NPC↔NPC` dialogue, ONNX 384d, *LongMemEval* |
| [`test_phase5_longitudinal.py`](../../../tests/test_phase5_longitudinal.py) | `5` | `3.67` | `10`-day stability, anti-loop HTN, artisan market, zero leaks |
| [`test_phase6_politics_economy.py`](../../../tests/test_phase6_politics_economy.py) | `4` | `16.13` | Climate $\rightarrow$ market, commerce/loans, 4 factions, `as_of` assemblies, boycott |
| [`test_phase7_social_family.py`](../../../tests/test_phase7_social_family.py) | `4` | `0.62` | 3G genealogy, anti-consanguinity, births, mentorship, 2nd-order ToM secrets, nepotism |
| [`test_phase8_health_justice_and_eval.py`](../../../tests/test_phase8_health_justice_and_eval.py) | `3` | `46.24` | Health (`6` healers), justice (`18` guards), v40 vs. `4K` comparison |
| [`test_dual_llm_router.py`](../../../tests/test_dual_llm_router.py) | `6` | `1.85` | Anti-thrashing, OpenAI mock server, secondary bypass, `reasoning_effort`, FACS |
| [`test_persistence_and_cli.py`](../../../tests/test_persistence_and_cli.py) | `3` | `1.16` | `SQLite WAL` save/reload, JSON export, CLI commands (`main.py`) |
| [`test_block1_perf_security.py`](../../../tests/test_block1_perf_security.py) | `6` | `4.40` | Path-traversal guard, lock-free I/O, memoization cache, collection caps |
| [`test_block2_modularization.py`](../../../tests/test_block2_modularization.py) | `4` | `0.80` | Zero inline CSS/JS, `100%` static `onclick` resolution, modular web integrity |
| [`test_block3_backend_architecture.py`](../../../tests/test_block3_backend_architecture.py) | `4` | `0.06` | `0` silent `except: pass`, `72`-route REST table, decoupled services |
| [`test_salon_de_las_rosas_seeding.py`](../../../tests/test_salon_de_las_rosas_seeding.py) | `3` | `2.82` | `5` El Salón de las Rosas *Cognitive Seeding* presets, `PAD`/bi-temporal, and `SQLite WAL` |
| **Total `pytest` Suite (updated)** | **`67`** | **`175.32 s`** *(live)* | **`67/67` PASS (`100%`)** *(earlier `13`-module core baseline: `64` tests in `211.26 s`)* |

*Table 13. Complete breakdown of the `14` test modules in [`tests/`](../../../tests/). In the latest live verification on the clean repository tree, **`67/67` (`100%`)** passed in `175.32 s` (the `13` core modules charted in Figure 10A reflect the earlier `64`-test profiling run of `211.26 s`, subsequently extended with the `3` tests for the [El Salón de las Rosas](salon_de_las_rosas/README.md) case study).*

In parallel, **Table 14** and **Figure 10B–C** certify the quantitative dismantling of the six historical monoliths and the static-quality metrics verified via Abstract Syntax Tree parsing (`ast.parse`) across all **`96` Python files**:

| Refactored Historical Module | LOC Before | LOC After (Audited) | Reduction (%) | Decomposition Strategy Applied |
| :--- | :---: | :---: | :---: | :--- |
| [`experiments/benchmarks/`](../../../experiments/benchmarks/__init__.py) | `1,756` | **`98`** (facade) | **`−94.4%`** | Package split into 3 mixins (`memory`, `autonomy`, `society`) |
| [`core/world_catalog.py`](../../../core/world_catalog.py) | `5,302` | **`434`** | **`−91.8%`** | Static data extracted into `data/world_catalog_npcs.json` |
| [`main.py`](../../../main.py) | `942` | **`146`** | **`−84.5%`** | `O(1)` dispatch moved to `core/cli_commands.py` |
| [`web/index.html`](../../../web/index.html) | `7,323` | **`1,793`** | **`−75.5%`** | Clean separation into `6` JS files + `styles.css` (`0` inline) |
| [`core/world_server.py`](../../../core/world_server.py) | `1,810` | **`538`** | **`−70.3%`** | Facade pattern + 3 services (`chat`, `brain`, `economy_politics`) |
| [`server.py`](../../../server.py) | `833` | **`258`** | **`−69.0%`** | Explicit `72`-route dispatch tables in `core/api_routes.py` |
| **Global AST Audit (`96` `.py` files)** | — | **`29,665` LOC** | — | **`0` silent `except: pass` blocks verified** |

*Table 14. Modular engineering and static-quality audit measured directly on the repository (`scratch/art06_empirical_data.json`).*

![Pytest Coverage (64 Tests in 13 Modules), Monolith Reduction, and Lock-Free HTTP Concurrency](images/art06_fig10_suite_pytest_64_y_refactorizacion_modular.svg)

*Figure 10. (A) Exact runtimes and test counts across the `13` core `pytest` files. (B) Line-of-code reductions ranging from `−69.0%` to `−94.4%` across the six historical monoliths. (C) Static hygiene and concurrency cards: `72` REST routes (`13` lock-free), `0` `except: pass` blocks across `96` Python files, and `0` inline CSS/JS code.*

### 10.3 Inventory of the Interactive Web Observatory and CLI Inspection Tools

Real-time scientific observability relies on zero external frontend frameworks or fragile build pipelines: it is served directly in pure HTML5/CSS3/ES6 from [`web/`](../../../web/) alongside two auditable terminal interfaces ([`main.py`](../../../main.py) and [`inspect_brain.py`](../../../inspect_brain.py)), inventoried in **Table 14b**:

| Asset / Entry Point | Size (`LOC` / `KB`) | Scientific and Operational Responsibility |
| :--- | :---: | :--- |
| [`web/index.html`](../../../web/index.html) | `1,793 L` (`136.1 KB`) | Semantic skeleton of the Observatory (`0` inline CSS/JS, `100%` `onclick` handlers verified in `test_block2`) |
| [`web/styles.css`](../../../web/styles.css) | `786 L` (`19.8 KB`) | Dark scientific console design system, modals, tabs, and responsive layout |
| [`web/cartography_engine.js`](../../../web/cartography_engine.js) | `2,405 L` (`95.7 KB`) | Panoramic 2D Canvas Fantasy Atlas: `20` biomes, `30` passes with live weather blockages, and `205` markers |
| [`web/app.js`](../../../web/app.js) | `1,871 L` (`100.6 KB`) | Room orchestrator, primary chat, ToM whispers, territorial market, commerce, and step-by-step simulation |
| [`web/brain_modal.js`](../../../web/brain_modal.js) | `1,293 L` (`60.8 KB`) | Interactive *Brain Inspector*: epistemic/episodic Canvas graphs, *Core Memory* editor, `as_of` queries, `MemoryProfiler`, and *Cognitive Seeding* |
| [`web/lab_ui.js`](../../../web/lab_ui.js) | `1,099 L` (`60.0 KB`) | Phases 2–8 Scientific Lab panel: browser execution of all `20` benchmarks, ablation, assemblies, genealogy, secrets, health/justice, and `SQLite` |
| [`web/avatars_svg.js`](../../../web/avatars_svg.js) + [`web/offline_data.js`](../../../web/offline_data.js) | `493 L` (`265.8 KB`) | Deterministic procedural SVG portrait generator by trait/occupation and static catalog fallback for offline preview |
| [`main.py`](../../../main.py) + [`inspect_brain.py`](../../../inspect_brain.py) | `263 L` (`9.2 KB`) | REPL console (`CLI_COMMAND_HANDLERS`) and headless tabular forensic cortex viewer |

*Table 14b. Complete inventory of the laboratory's web and CLI observability layer (`0` npm/bundler dependencies, instant startup via `python server.py 8000`).*

---

## 11. State of the Art, Threats to Validity, Reproducibility Manual, and Roadmap (`v41–v45`)

### 11.1 Multidimensional Positioning Against the State of the Art

**Figure 11** synthesizes the structural positioning of Aethelgard v40 relative to eight landmark platforms spanning two research communities that have historically evolved apart: **agent memory systems** (*Letta/MemGPT* [8, 9], *Zep/Graphiti* [10], *Mem0* [11], *A-MEM* [12], *HippoRAG 2* [13], *SuperLocalMemory 4.0* [14], *Hindsight* [15], *MemoryLake* [16], *MemoryLayer* [17], *Supermemory* [18]) and **living-world and generative-society simulators** (*Generative Agents* [1], *Concordia* [24], *Project Sid* [22], *AgentSociety* [23], *Humanoid Agents* [25], *D2A* [26], *Comme il Faut* / *Talk of the Town* [38], *CoALA* [7]).

![Multidimensional Positioning Against the State of the Art Across 8 Architectural Axes](images/art06_fig11_comparativa_multidimensional_estado_del_arte.svg)

*Figure 11. (A) 8-axis radar polygon comparing Aethelgard v40 against *Project Sid/AgentSociety*, *Letta/Zep*, and *Generative Agents*. (B) Detailed comparison matrix of `8` reference platforms across population scale, bi-temporality, `0`-token resolution, `D2A+HTN` autonomy, social institutions, and local CPU execution.*

Aethelgard v40's distinctive contribution is **unifying both hemispheres on a single local-first control plane**: whereas pure memory managers (*Letta*, *Zep*, *SuperLocalMemory*) excel at retrieval yet lack climatic topology, economy, governance, kinship, or health/justice, and cloud-scale simulators (*Project Sid*, *AgentSociety*) exhibit macroscopic social phenomena only at the cost of massive cloud token budgets without bi-temporal `as_of` queries or sub-millisecond gating, Aethelgard v40 integrates **both halves on a consumer CPU in `3.39 ms/tick` and `4 MB` of Python heap**.

### 11.2 Threats to Validity

Following the taxonomy of Wohlin et al. [42], we rigorously and transparently document the **four families of threats to validity** present in this evaluation (**Table 15**):

| Validity Dimension | Specific Threat Identified | Potential Impact | Mitigation Applied in v40 & Future Work |
| :--- | :--- | :--- | :--- |
| **Internal Validity** | Timing distortion introduced by instrumentation (`cProfile` + `tracemalloc` = `9.41×` overhead) and CPU thermal throttling during LLM inference | Overestimating real latencies or mistaking OS jitter for regressions | Strict separation of clean vs. instrumented timing; paired replicates Run 1 and Run 2 with common seed (`seed=42`) |
| **Construct Validity** | The `len(text)/3.8` estimator and keyword matching on the `4` live probes are pragmatic proxies for quality | May miss deep stylistic nuances or long-arc dramatic coherence | Complemented with real `prompt_tokens` from `Gemma 4 E2B`, Jaccard/TTR/FACS diversity, and *LongMemEval* `20Q` with abstention; blind human evaluation planned for `v43` |
| **External Validity** | Live experiments focus on Spanish and two local models (`Gemma 4 E2B` + `LFM3 1.7B`) over a `205`-NPC catalog | Generalization still pending to other languages (EN/FR/DE), models (`Qwen 2.5/3`, `Llama 3.2`), and populations `>1,000` [21] | Multilingual 384d ONNX embeddings already support 50+ languages; `v43–v45` (`R7`, `R8`, `R9`) will expand to multilingual and federated pools |
| **Statistical Conclusion Validity** | The live head-to-head proof uses $n = 4$ probes per run (constrained by `46 s` CPU prefill in `4K`) and *LongMemEval* uses $n = 20$ items | Wide confidence intervals on small per-subcategory samples | Rigorous **95% Wilson Score** intervals [39], multi-horizon aggregation (`60/60`, CI `[94.0–100%]`), and `5`-seed ablation ($\pm 1\sigma$) |

*Table 15. Formal audit of threats to validity (internal, construct, external, and statistical conclusion) following Wohlin et al. [42].*

### 11.3 Exact Step-by-Step Reproducibility Manual

In adherence to the principles of reproducible computational science [43, 44], any researcher can replicate **100% of the results, tables, and reports across Articles 01–06** on a local machine with zero cloud keys or external APIs using the exact commands below from the repository root:

```bash
# 1. Prepare reproducible environment (Python 3.10+ / 3.14 recommended)
pip install -r requirements.txt

# 2. Level 1 — Full regression and engineering test suite (67 tests across 14 modules)
python -m pytest -v

# 3. Level 2 — Master suite of 20 scientific benchmarks (Phases 1–8, ~26 s)
python -m experiments.benchmarks

# 4. Level 3 — External LongMemEval/LoCoMo (20Q) benchmark & Multi-Seed Ablation
python -m experiments.ablation_and_external_eval

# 5. Level 4 — 91-day longitudinal comparative evaluation (writes data/comparative_eval_report.json)
python -m experiments.comparative_llm_eval

# 6. Level 5 — Paired 90-day simulation (requires LM Studio at http://localhost:1234/v1 for LLM branch)
python -m experiments.seasonal_llm_vs_heuristic_eval

# 7. 90-Day Micro-Sociological Case Study — El Salón de las Rosas (5 seeded residents)
python -m experiments.salon_de_las_rosas_90d_eval

# 8. Launch the Interactive Web Observatory (2D Atlas, Brain Inspector, Phases 2–8 Lab)
python server.py 8000
# Open http://localhost:8000  |  Interactive console mode: python main.py
```

### 11.4 Scientific Roadmap (`v41` $\rightarrow$ `v45`): Ten Prioritized Open Research Lines

Every honest limitation identified across Articles 01 through 06 translates into a concrete engineering and research line prioritized on the **Scientific Impact vs. Computational Cost** matrix in **Figure 12** and structured along the continuous evolution cycle in **Diagram 6**:

1. **`R1` (`v41`, high impact / low cost):** unify `SocialKnowledgeDiffusionEngine` and `RumorEpidemicEngine` under a single epidemic graph with provenance signature (`0.40`), PAD mutation, and skepticism filtering.
2. **`R2` (`v41`):** extend `KinshipEngine` inheritance to ownership of workshops/premises, inventories, and *bona vacantia* reversion to the Communal Treasury when no heirs exist.
3. **`R3` (`v41`):** introduce a **Bicameral Regional Senate** / guild-weighted quorum (mitigating the `72.2%` artisan census supermajority, inspired by Ostrom's polycentric institutions [36]).
4. **`R4` (`v42`):** add a lightweight local ONNX *Cross-Encoder* over the RRF Top-10 to close the final *LongMemEval* miss (`19/20 → 20/20`) without exceeding `+15 ms`.
5. **`R5` (`v42`):** extend lightweight epidemiological spread (`SIR`) to NPCs in `CogLOD` Tiers 2 and 3 to simulate full regional seasonal outbreaks.
6. **`R6` (`v43`):** optional round of rhetorical persuasion and parliamentary amendments via Tier 1 LLM prior to executing the auditable vote function.
7. **`R7` (`v43`):** multilingual evaluation suite (`ES/EN/FR/DE`) running on the same 384d ONNX core.
8. **`R8` (`v44`):** heterogeneous multi-model routing (`3+` profiles: `Qwen`/`Gemma`/`LFM3`) with 4-bit quantized speculative decoding.
9. **`R9` (`v45`):** distributed federation of `5` interconnected regions crossing the **`1,000+` persistent NPCs** frontier [21] with inter-regional migration and trade.
10. **`R10` (`v42`):** standard *OpenTelemetry* / *Prometheus* export for latency and memory monitoring in Grafana.

![Scientific Roadmap v41–v45: Scientific Impact vs. Computational Complexity Matrix and Release Timeline](images/art06_fig12_hoja_de_ruta_cientifica_v41_v45.svg)

*Figure 12. (Left) Prioritization matrix of the `10` initiatives `R1`–`R10` by scientific impact and engineering complexity. (Right) Grouping by release milestones from `v41` through multi-region federation in `v45`.*

```mermaid
stateDiagram-v2
    [*] --> v40_Base : "Series 01–06 published · 20/20 Bench · 91d (98.9%)"
    v40_Base --> v41_Institutional : "R1 Unified diffusion + R2 Real estate + R3 Senate"
    v41_Institutional --> v42_Precision : "R4 Cross-Encoder (20/20) + R5 SIR CogLOD + R10 OTel"
    v42_Precision --> v43_Deliberation : "R6 Tier 1 LLM Debate + R7 Eval ES/EN/FR/DE"
    v43_Deliberation --> v44_MultiLLM : "R8 Heterogeneous 3+ model pool (Qwen/Gemma/LFM3)"
    v44_MultiLLM --> v45_Federation : "R9 5 Federated Regions (1,000+ NPCs)"
    v45_Federation --> [*] : "Invariant preserved: 0 tok/tick background + SQLite as_of"
```

*Diagram 6. Evolutionary lifecycle (`stateDiagram-v2`) of the `v40 → v45` scientific roadmap, preserving the laboratory's three foundational invariants across every release.*

---

## 12. Final Synthesis of the Series (Articles 01–06) and Conclusions

This sixth article concludes the first complete scientific documentation series for **NPC Cognitive Lab (Aethelgard v40)**. Viewed as a whole, the six papers —spanning over **`57,000` technical words**, **`51` editorial and vector SVG figures**, **`23` Mermaid diagrams**, and **`205` traced bibliographic entries**— establish a unified thesis:

> **The path toward genuinely living, persistent, and scalable virtual worlds on local hardware does not lie in endlessly expanding the LLM's context window, but in decoupling structural cognition from the generative model.**

By delegating each responsibility to the appropriate computational substrate —following the *CoALA* taxonomy [7], Kahneman's dual System 1 / System 2 framework [33], and the *Hindsight* principle [15]— the platform integrates six coherent layers:
1. **Decoupled architecture and regional topology ([Article 01](01_introduccion_arquitectura_cognitiva_desacoplada.md)):** `205` NPCs, `20` biomes, `30` passes, `162` rooms, and `100` plots persisted to disk.
2. **Bi-temporal 6-modal memory ([Article 02](02_cortex_6modal_bitemporal_core_memory_rrf.md)):** `BiTemporalMemoryStore` (`as_of`), self-editing `CoreMemory`, and 5-channel hybrid RRF retrieval (`ONNX 384d` + `BM25` + *Spreading Activation* + `PAD` + `A-MEM`), proven in ablation (`0.9014` vs. `0.1643` lexical) and *LongMemEval* (`19/20`).
3. **Sub-millisecond judgment and dual routing ([Article 03](03_fast_decision_gating_sistema12_enrutador_dual_llm.md)):** `FastDecisionGate` in `<0.05 ms` and `0` tokens + Local Dual-LLM Router (`Gemma 4 E2B` + `LFM3 1.7B`) with `0` fallbacks and `+55.8%` speedup in Run 2.
4. **Intrinsic autonomy and scalability ([Article 04](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md)):** `9` `D2A` drives [25, 26], `Utility GOAP` + `7` phobic archetypes, `HTN` + *Voyager* [2], *ExpeL/Reflexion* [27, 28], overnight *Dreaming* consolidation [9, 34], and `CogLOD` + memoization (`3.39 ms/tick` in production).
5. **Emergent institutional society ([Article 05](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md)):** climate $\rightarrow$ passes $\rightarrow$ market economy, `4`-faction governance [36], `5`-tier reputation, anti-consanguineous 3G genealogy [38], 5D social network, secrets governed by 2nd-order Theory of Mind (*Sally–Anne* [37]), solidarity health care, and regional justice.
6. **Comprehensive empirical validation and reproducibility (this Article 06):** **`12/12` (`100%`) at `91` days** with **`98.9%` token savings** (`89.1×` compression), **`20/20` benchmarks PASS**, **`4/4` vs. `0/4`** live with `Gemma 4 E2B` on Day 90, **`4.02 MB`** peak `tracemalloc` heap, **`1.64 MB`** in `SQLite WAL` at `30` days with `100%` integrity, **`72` REST routes** (`13` lock-free), and **`0` `except: pass` blocks**.

All six falsifiable hypotheses ($H_1$–$H_6$) have been quantitatively confirmed without relying on cloud infrastructure or opaque evaluations. Aethelgard v40 thus stands consolidated as an open, verifiable, and extensible testbed for the next generation of research on autonomous agents and persistent synthetic societies.

---

## 13. Bibliographic References

[1] Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023. arXiv:2304.03442. https://arxiv.org/abs/2304.03442

[2] Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291. https://arxiv.org/abs/2305.16291

[3] Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). *Large Language Models and Games: A Survey and Roadmap*. IEEE Transactions on Games. arXiv:2402.18659. https://arxiv.org/abs/2402.18659

[4] Mian, M., et al. (2026). *LLM-Based NPCs in Video Games: A Systematic Mapping Study*. arXiv:2611.05427. https://arxiv.org/abs/2611.05427

[5] Molino, A., et al. (2026). *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine*. arXiv:2611.11064. https://arxiv.org/abs/2611.11064

[6] Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023). *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions*. arXiv:2310.02172. https://arxiv.org/abs/2310.02172

[7] Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2024). *Cognitive Architectures for Language Agents (CoALA)*. Transactions on Machine Learning Research (TMLR). arXiv:2309.02427. https://arxiv.org/abs/2309.02427

[8] Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems (Letta)*. arXiv:2310.08560. https://arxiv.org/abs/2310.08560

[9] Letta Documentation (2025–2026). *Memory Blocks, Sleep-Time Compute & Dreaming*. https://docs.letta.com/configuration/memory

[10] Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory (Graphiti)*. arXiv:2501.13956. https://arxiv.org/abs/2501.13956

[11] Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. arXiv:2504.19413. https://arxiv.org/abs/2504.19413

[12] Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. arXiv:2502.12110. https://arxiv.org/abs/2502.12110

[13] Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)*. arXiv:2502.14802. https://arxiv.org/abs/2502.14802

[14] Bhardwaj, A., et al. (2026). *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, Bi-Temporal Recall, and Verifiable Transactions*. arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1

[15] Vectorize / Hindsight (2026). *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers*. https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models

[16] MemoryLake (2026). *Persistent AI Memory for Games & Best Memory Systems for AI Game NPCs and Worlds*. https://www.memorylake.ai/solutions/games

[17] Scitrera (2025–2026). *MemoryLayer: Memory Infrastructure for AI Agents*. https://memorylayer.ai/

[18] Supermemory AI (2025–2026). *Memory Engine for AI: A Brain-Inspired Design*. https://supermemory.ai/blog/memory-engine/

[19] Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*. Proceedings of ICLR 2025. arXiv:2410.10813. https://arxiv.org/abs/2410.10813

[20] Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024). *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo)*. Proceedings of ACL 2024. arXiv:2402.17753. https://arxiv.org/abs/2402.17753

[21] Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024). *Generative Agent Simulations of 1,000 People*. arXiv:2411.10109. https://arxiv.org/abs/2411.10109

[22] Altera.AL, Yang, R., et al. (2024). *Project Sid: Many-agent simulations toward AI civilization*. arXiv:2411.00114. https://arxiv.org/abs/2411.00114

[23] Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025). *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. https://arxiv.org/abs/2502.08691

[24] Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., Cunningham, W. A., Osindero, S., Karmon, D., & Leibo, J. Z. (2023). *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space using Concordia*. Google DeepMind. arXiv:2312.03664. https://arxiv.org/abs/2312.03664

[25] Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023). *Humanoid Agents: Platform for Simulating Human-like Generative Agents*. Proceedings of EMNLP 2023. arXiv:2310.05418. https://arxiv.org/abs/2310.05418

[26] Wang, Y., et al. (2024). *D2A: Desire-Driven Autonomy for Generative Agents*. arXiv:2412.17152. https://arxiv.org/abs/2412.17152

[27] Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024). *ExpeL: LLM Agents Are Experiential Learners*. Proceedings of AAAI 2024. arXiv:2308.10144. https://arxiv.org/abs/2308.10144

[28] Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. Advances in NeurIPS 2023. arXiv:2303.11366. https://arxiv.org/abs/2303.11366

[29] Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. Transactions of the Association for Computational Linguistics (TACL), 12, 157–173. arXiv:2307.03172. https://arxiv.org/abs/2307.03172

[30] Cormack, G. V., Clarke, C. L. A., & Buettcher, S. (2009). *Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods*. Proceedings of ACM SIGIR 2009, 758–759.

[31] Robertson, S., & Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. Foundations and Trends in Information Retrieval, 3(4), 333–389.

[32] Reimers, N., & Gurevych, I. (2020). *Making Monolingual Sentence Embeddings Multilingual using Knowledge Distillation*. Proceedings of EMNLP 2020. arXiv:2004.09813. https://arxiv.org/abs/2004.09813

[33] Kahneman, D. (2011). *Thinking, Fast and Slow*. Farrar, Straus and Giroux, New York.

[34] Ebbinghaus, H. (1885). *Über das Gedächtnis: Untersuchungen zur experimentellen Psychologie*. Duncker & Humblot, Leipzig.

[35] Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. MIT Press, Cambridge, MA.

[36] Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press.

[37] Premack, D., & Woodruff, G. (1978) & Wimmer, H., & Perner, J. (1983). *Does the chimpanzee have a theory of mind?* Behavioral and Brain Sciences, 1(4), 515–526 · *Beliefs about beliefs: Representation and constraining function of wrong beliefs in young children's understanding of deception*. Cognition, 13(1), 103–128.

[38] McCoy, J., Treanor, M., Samuel, B., Reed, A. A., Mateas, M., & Wardrip-Fruin, N. (2014) & Ryan, J., Mateas, M., & Wardrip-Fruin, N. (2016). *Social Story Worlds with Comme il Faut* (IEEE TCIAIG, 6(2), 97–112) · *Characters Who Speak Their Minds: Dialogue Generation in Talk of the Town* (AAAI AIIDE 2016).

[39] Wilson, E. B. (1927). *Probable inference, the law of succession, and statistical inference*. Journal of the American Statistical Association, 22(158), 209–212.

[40] Amdahl, G. M. (1967). *Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities*. Proceedings of AFIPS Spring Joint Computer Conference, 483–485.

[41] Hipp, D. R. (2020). *SQLite Write-Ahead Logging (WAL) & Atomic Commit Architecture*. SQLite Engineering Documentation. https://www.sqlite.org/wal.html

[42] Wohlin, C., Runeson, P., Höst, M., Ohlsson, M. C., Regnell, B., & Wesslén, A. (2012). *Experimentation in Software Engineering*. Springer-Verlag, Berlin/Heidelberg.

[43] Peng, R. D. (2011). *Reproducible Research in Computational Science*. Science, 334(6060), 1226–1227.

[44] Pineau, J., Vincent-Lamarre, P., Sinha, K., Larivière, V., Beygelzimer, A., d'Alché-Buc, F., Fox, E., & Larochelle, H. (2021). *Improving Reproducibility in Machine Learning Research (A Report from the NeurIPS 2019 Reproducibility Program)*. Journal of Machine Learning Research (JMLR), 22(164), 1–20.

---

> ⬅️ [Back to main README](../../../README.en.md) · 📚 [Article Series Index (Complete 6/6)](README.md) · ◀️ [Article 05: Emergent Society, Governance, 3G Kinship, ToM Secrets & Justice](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · 🌹 [Sub-Series: El Salón de las Rosas (6/6)](salon_de_las_rosas/README.md)
