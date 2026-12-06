# Subserie Avanzada · El Salón de las Rosas (90 Días con *Cognitive Seeding*)

> ⬅️ [Índice general de artículos](../README.md) · 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](../en/salon_de_las_rosas/README.md) · [🇫🇷 Français](../fr/salon_de_las_rosas/README.md) · [🇩🇪 Deutsch](../de/salon_de_las_rosas/README.md)

> **Estudio de caso empírico longitudinal** centrado en una sala completa de **Aethelgard (`casa_meretrices` — Casa de las Meretrices / Salón de las Rosas)** y sus **5 residentes principales**, inyectadas al Día 0 con perfiles de *Cognitive Seeding* de 8 capas y observadas durante una simulación pareada completa de **90 días (`8.640` ticks, `205` NPCs, `seed=42`)** bajo **Motor Heurístico de Control** vs. **Enrutador Dual LLM Local (`google/gemma-4-e2b` primario + `lfm3-1.7b` rápido)**.

![Portada editorial de la subserie El Salón de las Rosas](images/salon_00_portada_salon_de_las_rosas.png)

## 1. Índice de los 6 Artículos de la Subserie

| # | Archivo | Protagonista / Alcance | Habilidad Sembrada (D0 → D90) | Saldo MP (D0 → D90) | Sondas Gemma 4 D90 (v40 vs. 4K) | Figuras |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: |
| **00** | [00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) | **Estudio Maestro de la Sala (`casa_meretrices`)** · Ecosistema, protocolo pareado, Asamblea D45, polinización Voyager y auditoría de 4 anomalías reales | 5 sembradas → 38 instancias activas | 257,0 → 2.360,4 MP | **15/15 (100 %)** sem. vs. **4/15 (26,7 %)** | 1 PNG + 6 SVGs + 3 Mermaid |
| **01** | [01_madame_margot_regente_diplomacia_y_cronica_90dias.md](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) | **Madame Margot** (49, Regente del Salón) · Diplomacia, asilo inviolable, proponente de la Asamblea D45 (`11 SÍ / 2 NO / 1 ABST`) y S2 D75 | `protocolo_diplomatico_salon` (`0,92 → 0,96`, 9 arts.) | 85,0 → 582,09 MP | **3/3** sem. vs. **1/3** | 1 PNG + 3 SVGs + 2 Mermaid |
| **02** | [02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) | **Rosalía** (29, Dama de Naipes y Brindis) · Crónica canónica, Baraja de 40 hojas, Corte Real (21), pagarés de 150 MP y límite ético ante Julian | `partida_naipes_alta_mesa` (`0,88 → 1,00`, 9 arts.) | 60,0 → 586,85 MP | **3/3** sem. vs. **1/3** | 1 PNG + 3 SVGs + 2 Mermaid |
| **03** | [03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) | **Celina** (26, Dama de Tertulia y Galantería) · Divergencia emergente no guionizada: emisaria itinerante (`85,2 %` El Roble, `61` hechos BT, `Lyra +0,90`) | `tertulia_retorica_galante` (`0,86 → 1,00`, 7 arts.) | 42,0 → 25,21 MP | **3/3** sem. vs. **1/3** | 1 PNG + 3 SVGs + 2 Mermaid |
| **04** | [04_viviana_cantora_laud_sincronia_y_cronica_90dias.md](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) | **Viviana** (24, Cantora y Dama del Laúd) · Escudo acústico en modo menor, *Copla de la Balanza Torcida*, difusión real D75 y colapso en bucle de Base 4K | `balada_laud_sincronia_acustica` (`0,87 → 1,00`, 7 arts.) | 38,0 → 577,93 MP | **3/3** sem. vs. **0/3** | 1 PNG + 3 SVGs + 2 Mermaid |
| **05** | [05_mirabel_danza_confidencias_y_cronica_90dias.md](05_mirabel_danza_confidencias_y_cronica_90dias.md) | **Mirabel** (22, Dama de Danza y Confidencias) · Té de jazmín y melisa, mayor memoria activa (`338/458`), mayor saldo (`588,36 MP`) y mayor cohesión (`309` int.) | `ritual_te_jazmin_confidencias` (`0,84 → 1,00`, 6 arts.) | 32,0 → 588,36 MP | **3/3** sem. vs. **2/3** *(1 core + 0 eco)* → **1/3** sem. | 1 PNG + 3 SVGs + 2 Mermaid |

## 2. Reproducibilidad Directa

Todo dato, gráfica y transcripción de esta subserie proviene directamente del código y del reporte empírico persistido en el repositorio (sin sobrescribir las corridas previas de la serie principal):

- **Presets integrados permanentemente en el simulador:** [`memory/cognitive_seeding.py`](../../../memory/cognitive_seeding.py#L342-L862) y [`apply_salon_de_las_rosas_seeding()`](../../../memory/cognitive_seeding.py#L1151-L1212).
- **Suite de pruebas automatizadas (`pytest`):** [`tests/test_salon_de_las_rosas_seeding.py`](../../../tests/test_salon_de_las_rosas_seeding.py).
- **Script experimental pareado de 90 días:** [`experiments/salon_de_las_rosas_90d_eval.py`](../../../experiments/salon_de_las_rosas_90d_eval.py).
- **Reporte JSON completo de 90 días (`8.640` ticks × 2 ramas + 30 inferencias Gemma 4):** [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json).

```bash
# 1. Verificar el Cognitive Seeding de las 5 residentes y su persistencia SQLite WAL
python -m pytest tests/test_salon_de_las_rosas_seeding.py -v

# 2. Reproducir la simulación pareada de 90 días (requiere LM Studio en localhost:1234 para rama Dual)
python -m experiments.salon_de_las_rosas_90d_eval
```

---

*Volver al [índice general de artículos](../README.md) · Serie troncal: [01](../01_introduccion_arquitectura_cognitiva_desacoplada.md) · [02](../02_cortex_6modal_bitemporal_core_memory_rrf.md) · [03](../03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · [04](../04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · [05](../05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · [06](../06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md).*
