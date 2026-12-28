# 🚀 Scientific Article Series v2 — Multi-Era Engine, Autonomous Science, and Emergent History

> ⬅️ [Back to main README](../../../README.en.md) · 📚 [View Series v1 (Aethelgard v40, 12/12 published)](../../articles/en/README.md)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../README.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/README.md) · [🇩🇪 Deutsch](../de/README.md) *(Part I 6/6 + CS-00–CS-03)*

This series provides a rigorous, reproducible, and empirically grounded account of the architectural leap achieved in **NPC Cognitive Lab v2.0** (Blocks `0–18`): from the universal multi-era engine and 100% declarative spatial topology to composable autonomous science, century-scale multiscale simulation, the **World Historian (§16)** with mathematical anti-hallucination verification, and comprehensive security and persistence hardening.

Each installment includes SVG vector figures generated from reproducible fixed-seed runs, illustrated/cartographic editorial covers (`.jpg`/`.svg`), Mermaid architecture diagrams, forensic `[evt_...]` dossiers traceable directly to the source code, and primary scientific bibliographies.

---

## Part I · Core v2 Series — Innovations and Architecture (`6/6`)

| # | Article | Technical and Scientific Scope (Blocks 0–18) | Status |
|---:|---|---|---|
| **V2-01** | [**From a Medieval World to a Universal Multi-Era Engine and 100% Declarative Topology**](01_motor_multiepoca_y_topologia_declarativa.md) | `EraPackage`, `Scenario`, JSON packages in `worlds/` with no fixed counts (`1..N` biomes, `1..M` locations, `0..K` plots), 4 canonical eras (`100 CE`, `1200`, `2026`, `2500`) + 3 neighboring societies, continuous `switch_era()` migration, auditable rollback, and gradual regional coexistence. | ✅ Published |
| **V2-02** | [**Causal History, Divergent Perceptions, and 7-Layer Generational Continuity**](02_historia_causal_percepciones_y_continuidad_generacional.md) | `WorldHistoryEngine` (directed causal graph, non-destructive indexed archive, graduated certainties, and heterogeneous sources), strict separation of Objective Fact vs. Rumor/Propaganda with real commercial/political impact, regime-based inheritance without cloning `SkillLibrary`, monuments with authorship forgetting, conflicting family narratives, and institutional/cultural evolution. | ✅ Published |
| **V2-03** | [**Autonomous Science, Composable Invention, and World-Rules DSL Sandbox**](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) | 3-layer deterministic physics (physical reality, individual knowledge, institutional knowledge), 8-phase scientific cycle (hypotheses, falsification, and trials), `OpenInventionGenerator`, economic adoption in `CityResourceMarket`, obsolescence/rediscovery, and `world_rules_dsl.py` (4-gate sandbox without `eval`/`exec` and cumulative energy conservation). | ✅ Published |
| **V2-04** | [**Multiscale Simulation, Non-Deterministic Transitions, and Multi-Society Ecosystem**](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) | `tick → day → week → month → year → decade → century` scales with annual pulse invariance (`53×week == 1×year`), autonomous societal deliberation for era transition (`societal_choice="auto"`), asynchronous inter-civilizational lag, trade/royalties/embargoes, technological hybridization, and collapse-driven diaspora. | ✅ Published |
| **V2-05** | [**The World Historian (§16): Forensic Chronicles, Anti-Hallucination, and Interactive Studio**](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) | Strict read-only observer across 6 levels and 6 editorial styles, distinction between causality and mere presence (`witnesses`), exportable forensic dossiers (`.html`/`.md`/`.json`), mathematical Fact-Checking Gate (`grounding_score = 1.0`), optional *lock-free* LLM prose rendering, and Web Studio + CLI (`/demo`, `/event`, `/chronicle`). | ✅ Published |
| **V2-06** | [**PFC §18 Evaluation, Production Engineering, and Forensic Security Audit**](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) | 4-regime scientific comparison, the 8 PFC §18.1 dimensions, SSE streaming, non-editable wheel packaging + multi-version CI, and technical post-mortem of end-to-end hardening (Blocks 7, 9, and 18: SVG XSS + CSP, SQLite composite PK, SSRF/CRLF, DOM XSS `data-*`, `182/182` tests). | ✅ Published |

---

## Part II · Longitudinal Case-Study Sub-Series on Aethelgard (`6/6` ✅ Complete)

> ⏳ [**Open full index and protocol of the Aethelgard Longitudinal Studies**](estudios_longitudinales/README.md)  
> Protagonist scenario: **Aethelgard (`aethelgard_oakhaven_1200`, 20 biomes, 162 locations, 205 NPCs)** enabling a **direct empirical comparison against Series v1** at 90 days and extending the analysis through **1 year, 25 years, 125 years, and 300 years** under reproducible fixed seeds.

| # | Horizon | Case-Study Article (Aethelgard v2 vs. v1) | Primary Experimental Axis | Status |
|---:|---|---|---|---:|
| **CS-00** | **`T = 0`** | [**Longitudinal Experimental Protocol and Baseline Anatomy of Aethelgard v2**](estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) | Reproducible fixed-seed design, `T=0` baseline, exact V1 vs. V2 metric mapping, and matrix of the 8 PFC §18.1 dimensions. | ✅ Published |
| **CS-01** | **`90 Days`** | [**90-Day Horizon — Direct Comparison: Aethelgard v2 vs. Aethelgard v1**](estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) | Exact Series v1 reference: living memory + §18.2 causal graph (*storm → shortage → assembly/law → propaganda*), early autonomous science, and live historical dialogue. | ✅ Published |
| **CS-02** | **`1 Year`** | [**1-Year Horizon — Full Seasonal Cycle and Multiscale Invariance**](estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) | Full `365 days`: exact contrast `53×week == 13×month == 1×year`, climatic seasonality, early demographic milestones, and `18.31 ms/year` throughput. | ✅ Published |
| **CS-03** | **`25 Years`** | [**25-Year Horizon (1 Generation) — 7-Layer Inheritance, Organic Science, and Turnover**](estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) | First generational cohort: `47` legacies without cloning `SkillLibrary`, `6` technologies (`v1→v2`) in market, G2 live dialogue (`TTR 0.9024`), and `3/3` `command-a` chronicles (`1.00`). | ✅ Published |
| **CS-04** | **`125 Years`** | [**125-Year Horizon (5 Generations) — Dynasties, Monuments, and Rediscovery**](estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) | Full 5-generation turnover (`9.94 ms/year`): Thorne Dynasty (`8` levels), `97` vocational shifts, `4/6` monuments with forgotten authorship, technical rediscovery, and `0` contradictions. | ✅ Published |
| **CS-05** | **`300 Years`** | [**300-Year Horizon (3 Centuries) and Twin Worlds — Counterfactual Divergence, Cold Archive, Multi-Society, and Scale**](estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) | Twin Worlds (`96.6%` tech divergence under `K=260` convergence), cold archive (`1,900`, `13.91 MB` RAM, SQLite `7.16 MB`), `1,300-yr` multi-society gap, `12.18 ms/year` without `tracemalloc`, `16.64×` `command-a` TTR, and `CS-00→CS-05` synthesis. | ✅ Published |
