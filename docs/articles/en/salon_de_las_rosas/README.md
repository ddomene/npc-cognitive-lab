# Advanced Sub-Series · El Salón de las Rosas (90 Days with *Cognitive Seeding*)

> ⬅️ [General article index](../README.md) · 🌐 **Language / Idioma:** [🇪🇸 Español](../../salon_de_las_rosas/README.md) · 🇬🇧 **English** · [🇫🇷 Français](../../fr/salon_de_las_rosas/README.md) · [🇩🇪 Deutsch](../../de/salon_de_las_rosas/README.md)

> **Longitudinal empirical case study** centered on a complete chamber of **Aethelgard (`casa_meretrices` — Casa de las Meretrices / El Salón de las Rosas)** and its **5 core residents**, injected on Day 0 with 8-layer *Cognitive Seeding* profiles and observed across a full paired **90-day simulation (`8,640` ticks, `205` NPCs, `seed=42`)** comparing the **Heuristic Control Engine** against the **Local Dual-LLM Router (`google/gemma-4-e2b` primary + `lfm3-1.7b` fast)**.

![Editorial cover of the El Salón de las Rosas sub-series](../../salon_de_las_rosas/images/salon_00_portada_salon_de_las_rosas.png)

## 1. Index of the 6 Sub-Series Articles

| # | File | Protagonist / Scope | Seeded Skill (D0 → D90) | Balance MP (D0 → D90) | Day 90 Gemma 4 Probes (v40 vs. 4K) | Figures |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: |
| **00** | [00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) | **Room Master Study (`casa_meretrices`)** · Ecosystem, paired protocol, Day 45 Assembly, Voyager pollination, and honest audit of 4 real anomalies | 5 seeded → 38 active instances | 257.0 → 2,360.4 MP | **15/15 (100%)** sem. vs. **4/15 (26.7%)** | 1 PNG + 6 SVGs + 3 Mermaid |
| **01** | [01_madame_margot_regente_diplomacia_y_cronica_90dias.md](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) | **Madame Margot** (49, Regent of the Salon) · Diplomacy, inviolable asylum, Day 45 Assembly proponent (`11 YES / 2 NO / 1 ABST`), and Day 75 S2 deliberation | `protocolo_diplomatico_salon` (`0.92 → 0.96`, 9 arts) | 85.0 → 582.09 MP | **3/3** sem. vs. **1/3** | 1 PNG + 3 SVGs + 2 Mermaid |
| **02** | [02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) | **Rosalía** (29, Lady of Cards & Toasts) · Canonical chronicle, 40-card deck, *Corte Real* (21), 150 MP promissory notes, and ethical boundary against Julian | `partida_naipes_alta_mesa` (`0.88 → 1.00`, 9 arts) | 60.0 → 586.85 MP | **3/3** sem. vs. **1/3** | 1 PNG + 3 SVGs + 2 Mermaid |
| **03** | [03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) | **Celina** (26, Lady of Soirées & Gallantry) · Unscripted emergent divergence: roaming emissary (`85.2%` El Roble, `61` BT facts, `Lyra +0.90`) | `tertulia_retorica_galante` (`0.86 → 1.00`, 7 arts) | 42.0 → 25.21 MP | **3/3** sem. vs. **1/3** | 1 PNG + 3 SVGs + 2 Mermaid |
| **04** | [04_viviana_cantora_laud_sincronia_y_cronica_90dias.md](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) | **Viviana** (24, Songstress & Lady of the Lute) · Minor-key acoustic shield, *Ballad of the Crooked Scales* (*Copla de la Balanza Torcida*), Day 75 real diffusion, and 4K Baseline loop collapse | `balada_laud_sincronia_acustica` (`0.87 → 1.00`, 7 arts) | 38.0 → 577.93 MP | **3/3** sem. vs. **0/3** | 1 PNG + 3 SVGs + 2 Mermaid |
| **05** | [05_mirabel_danza_confidencias_y_cronica_90dias.md](05_mirabel_danza_confidencias_y_cronica_90dias.md) | **Mirabel** (22, Lady of Dance & Confidences) · Jasmine and lemon-balm tea, highest active memory (`338/458`), highest balance (`588.36 MP`), and highest cohesion (`309` int.) | `ritual_te_jazmin_confidencias` (`0.84 → 1.00`, 6 arts) | 32.0 → 588.36 MP | **3/3** sem. vs. **2/3** *(1 core + 0 echo)* → **1/3** sem. | 1 PNG + 3 SVGs + 2 Mermaid |

## 2. Direct Reproducibility

Every figure, chart, and transcript in this sub-series originates directly from the source code and the persisted empirical report in the repository (without overwriting prior runs from the core series):

- **Presets permanently integrated into the simulator:** [`memory/cognitive_seeding.py`](../../../../memory/cognitive_seeding.py#L342-L862) and [`apply_salon_de_las_rosas_seeding()`](../../../../memory/cognitive_seeding.py#L1151-L1212).
- **Automated test suite (`pytest`):** [`tests/test_salon_de_las_rosas_seeding.py`](../../../../tests/test_salon_de_las_rosas_seeding.py).
- **90-day paired experimental script:** [`experiments/salon_de_las_rosas_90d_eval.py`](../../../../experiments/salon_de_las_rosas_90d_eval.py).
- **Complete 90-day JSON report (`8,640` ticks × 2 branches + 30 live Gemma 4 inferences):** [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json).

```bash
# 1. Verify the Cognitive Seeding of all 5 residents and its SQLite WAL persistence
python -m pytest tests/test_salon_de_las_rosas_seeding.py -v

# 2. Reproduce the 90-day paired simulation (requires LM Studio on localhost:1234 for the Dual branch)
python -m experiments.salon_de_las_rosas_90d_eval
```

---

*Return to the [general article index](../README.md) · Core series: [01](../01_introduccion_arquitectura_cognitiva_desacoplada.md) · [02](../02_cortex_6modal_bitemporal_core_memory_rrf.md) · [03](../03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · [04](../04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · [05](../05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · [06](../06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md).*
