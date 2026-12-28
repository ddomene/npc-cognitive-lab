# CS-02 · 1-Year Horizon — Full Seasonal Cycle and Multiscale Invariance

> **Longitudinal Case Studies Sub-Series on Aethelgard v2 (`CS-02` of `05`)**  
> **Horizon:** `1 Solar Year` (`365 days` · `35,040` ticks · `Year 1200 → 1201 CE`) · **Status:** ✅ Published · **Seed:** `seed = 2026`  
> **Official dataset:** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`CS-02_1_year`, `rhythm_invariance_test.invariance_ok = true`, `160.85 ms` total)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../../estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · 🇬🇧 **English** · [🇫🇷 Français](../../fr/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [🇩🇪 Deutsch](../../de/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md)

[⬅️ CS-01: 90-Day Horizon (V2 vs. V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🏠 Longitudinal Studies Index](README.md) · [▶️ CS-03: 25-Year Horizon (1 Generation)](03_horizonte_25_anos_primera_generacion_y_herencia.md) · [📚 Series V2 Index](../README.md) · [🏠 Main README](../../../../README.en.md)

---

![Cover CS-02: M1-M12 Seasonal Astrolabe and Temporal Rhythm Invariance 53xweek == 13xmonth == 1xyear](images/cs_02_portada_horizonte_1_ano_invariancia.svg)
*Cover CS-02: Seasonal astrolabe of Aethelgard's first solar year across 12 months (left, illustrating monthly climatic crisis pulses, the `M7–M9` summer calm, and the year-end annual pulse at `M12`) and exact convergence of the three invariance clocks `53×week`, `13×month`, and `1×year` onto a bit-identical demographic state in Year `1201` (right).*

---

## Executive Summary

While `CS-01` (`90 days`) validated V2's equivalence and direct superiority over V1 at micro-daily resolution, leaping without a safety net from `90` days to `25`, `125`, or `300` years would invite a fatal methodological hazard in multiscale modeling: **temporal discretization drift**. If advancing a world week by week yields a different demography than advancing it month by month or year by year, any multi-century historical conclusion becomes an artifact of step size rather than an emergent property of the society (Zeigler et al., 2018; Weinan, 2011).

Case study **`CS-02` (`1 Year` = `365 days` = `35,040` ticks)** closes this gap through two complementary, completely organic experiments (zero forced interventions or scripted crises) executed in **`160.85 ms`** total (`seed = 2026`):

1. **Full monthly seasonal cycle (`M0 → M12`):** `12` `month` steps (`30` days each) plus `5` `day` steps complete the exact `365` solar days (`Year 1200 → 1201`) in **`18.27 ms` of pure compression (`18.31 ms/year`, `0` agents hydrated in RAM)**, projecting barely `457.75 ms` for an entire `25`-year generation. The year exhibits crisp organic climatic seasonality (`8` route shocks across winter/spring/autumn versus **`0` crises during the `M7–M9` summer calm**) and culminates at `M12` (`T-35040`) with the first organic marriage (`11 → 12`) and first birth (`205 → 206`).
2. **Controlled temporal rhythm invariance test (PFC §15.4):** three fresh identical worlds advanced via **`53×week`** (`35,616` ticks, `32.30 ms`), **`13×month`** (`37,440` ticks, `34.28 ms`), and **`1×year`** (`35,040` ticks, `34.34 ms`) converge onto a **bit-identical** outcome (`calendar_year_end = 1201`, `annual_pulse_counter = 1`, `population_end = 206`, `births = 1`, `deaths = 0`, `marriages = 0`, relative latency spread `6.32%` (`< 6.4%`)), verifying `invariance_ok = true`.
3. **Structural honesty without scripting:** the `11` events recorded across `M0..M12` (`4` types, `7` heterogeneous sources, `100%` `hecho_confirmado`) deliberately contain no artificial causal edges (`causal_edges = 0`), no forced monuments (`0`), and no premature technological leaps (`0`), maintaining `0` biographical contradictions and `grounding_score = 1.0000` (`11/11` verified citations).

---

## 1. The Temporal Discretization Problem and the Persistent Accumulator (§15.4)

In multi-timescale discrete-event simulators (*Discrete Event System Specification*, DEVS; Zeigler et al., 2018), the most common failure when combining fine steps (`week`, `month`) with annual macro-biological processes (aging, natality, mortality, generational transmission) takes two opposite forms:

- **Truncation error (undersampling):** if the engine computes `full_years = total_ticks // ticks_per_year` in a *stateless* manner per call, advancing `53` times by `1 week` or `12` times by `1 month` (`360` days) evaluates `0` full years on every invocation: the calendar advances without agents ever aging or firing a biological pulse, while also losing `5` days per year (`15` years of drift every `3` centuries).
- **Oversampling error:** if, to prevent truncation, the biological pulse executes on every sub-annual step without scaling or accumulation, annual mortality and fertility spike `12×` or `52×`, causing instant extinction or exponential blowup.

The architecture of [`MultiscaleSimulationEngine.advance_compressed()`](../../../../core/multiscale_engine.py#L602-L621) eliminates both pathologies via the persistent integer accumulator **`_pending_annual_ticks`** (also serialized in SQLite to preserve continuity across save/load cycles). Let $T_{\text{year}} = \text{days\_per\_year} \times \text{ticks\_per\_day}$ (in Aethelgard, $365 \times 96 = 35,040$ ticks) and let $\Delta_{\text{scale}}$ denote the dynamic duration of the requested step:

$$
T_{\text{eff}} = P_{\text{prev}} + \text{steps} \cdot \Delta_{\text{scale}}, \qquad
Y_{\text{full}} = \left\lfloor \frac{T_{\text{eff}}}{T_{\text{year}}} \right\rfloor, \qquad
P_{\text{new}} = T_{\text{eff}} \bmod T_{\text{year}}
$$

```mermaid
flowchart TD
    IN["advance_compressed(steps, scale, seed)<br/>total_ticks = steps × dynamic_scales[scale]"] --> ACC["T_eff = _pending_annual_ticks + total_ticks<br/>full_years = T_eff // ticks_per_year<br/>new_pending = T_eff % ticks_per_year"]
    ACC --> CHK{"full_years >= 1 ?"}
    CHK -- "No (sub-annual step M1..M11)" --> SUB["Advance chronos.tick += total_ticks<br/>Evaluate climate/routes/market for period<br/>Store _pending_annual_ticks = new_pending"]
    CHK -- "Yes (crosses 35,040t solar boundary)" --> LOOP["Loop y_idx = 0 .. full_years - 1:<br/>_annual_pulse_counter += 1<br/>_run_annual_macro_pulse(rng, pulse_year_idx)"]
    LOOP --> REM["Advance remaining rem_ticks (new_pending)<br/>Persist _pending_annual_ticks = new_pending<br/>Record CompressionIntervalLog"]
```

This design completely decouples the **researcher's observation cadence** (`week`, `month`, `year`) from the **physical frequency of biological pulses** (exactly `1` pulse per `35,040` accumulated ticks), preserving exact integer modular arithmetic free of floating-point drift.

---

## 2. Anatomy of the Full Seasonal Cycle (`M0 → M12`, Year `1200 → 1201`)

To observe how Aethelgard evolves across an unbroken solar year without forcing any legislative crisis or manual scientific pulse, `run_cs02_1_year()` ([`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L670-L736)) advances `12` `month` steps (`12 × 2,880 = 34,560` ticks = `360` days) followed by `5` `day` steps (`480` ticks = `5` days), totaling exactly **`35,040` ticks (`365` days)**.

![Fig. 1: Monthly Seasonal Cycle M0 → M12 and Stabilization of Compression Cost](images/cs_02_fig01_ciclo_mensual_m0_m12_y_estacionalidad.svg)
*Figure 1: Panel A: cumulative event trajectory (`0 → 11`) and monthly deltas (`Δ`), highlighting the winter/spring/autumn climatic episodes, the complete summer calm across `M7–M9` (`0` crises), and the demographic jump upon crossing `35,040` ticks at `M12`. Panel B: convergence of computational cost `avg_ms_per_year`, stabilizing at `18.31 ms/year`.*

### 2.1 Complete Monthly Series (`M0 → M12`) of `CS-02_1_year.timeline`

| Month | Tick | Year | Population | Births / Deaths | Marriages | Cumul. Events (`Δ`) | Types / Sources | Avg Cost (`ms/year`) | Seasonal Phase / Observed Milestone |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`M0`** | `0` | `1200` | `205` | `0` / `0` | `11` | `0` (`—`) | `0` / `0` | `0.00` | Baseline `T = 0` (`CS-00`) |
| **`M1`** | `2,880` | `1200` | `205` | `0` / `0` | `11` | `1` (`+1`) | `1` / `2` | `16.22` | Winter · First climatic route outage |
| **`M2`** | `5,760` | `1200` | `205` | `0` / `0` | `11` | `2` (`+1`) | `1` / `2` | `16.71` | Winter · Second climatic market disruption |
| **`M3`** | `8,640` | `1200` | `205` | `0` / `0` | `11` | `2` (`0`) | `1` / `2` | `23.17` | Winter→spring transition (transient ms/yr peak) |
| **`M4`** | `11,520` | `1200` | `205` | `0` / `0` | `11` | `3` (`+1`) | `1` / `2` | `22.93` | Spring · Third logistical shortage episode |
| **`M5`** | `14,400` | `1200` | `205` | `0` / `0` | `11` | `4` (`+1`) | `1` / `2` | `21.51` | Spring · Fourth climatic episode |
| **`M6`** | `17,280` | `1200` | `205` | `0` / `0` | `11` | `5` (`+1`) | `1` / `2` | `20.41` | Late spring · Fifth climatic episode |
| **`M7`** | `20,160` | `1200` | `205` | `0` / `0` | `11` | `5` (`0`) | `1` / `2` | `19.29` | **Summer · Summer calm (`0` supply outages)** |
| **`M8`** | `23,040` | `1200` | `205` | `0` / `0` | `11` | `5` (`0`) | `1` / `2` | `18.35` | **Summer · Summer calm (`0` supply outages)** |
| **`M9`** | `25,920` | `1200` | `205` | `0` / `0` | `11` | `5` (`0`) | `1` / `2` | `17.68` | **Summer · Summer calm (`0` supply outages)** |
| **`M10`** | `28,800` | `1200` | `205` | `0` / `0` | `11` | `6` (`+1`) | `1` / `2` | `17.23` | Autumn · Resumption of route storms |
| **`M11`** | `31,680` | `1200` | `205` | `0` / `0` | `11` | `7` (`+1`) | `1` / `2` | `16.94` | Late autumn · Seventh climatic outage |
| **`M12`** | **`35,040`** | **`1201`** | **`206`** | **`+1` / `0`** | **`12`** | **`11` (`+4`)** | **`4` / `7`** | **`18.31`** | **Solar closure (`+5d`): wedding + birth + annual census** |

Three core properties stand out in this monthly series:

1. **Authentic seasonal modulation:** throughout the first eleven months (`M1–M11`), every recorded event originates from the source pair `["market_ledger", "climate_observation"]` (route disruptions toward `bosque`, `cantera`, or `costa`), clustering in wet/winter seasons (`M1–M2`, `M4–M6`, `M10–M12`) with a full quarter of summer stability (`M7–M9`).
2. **Atomic New-Year transition (`T = 35,040`):** when the final `5` solar days are added in `M12`, `_pending_annual_ticks` crosses `35,040` exactly once, triggering the annual demographic pulse: the marriage alliance between **Leoncio (`Familia Sterling`)** and **Tressa (`Comunidad El Roble`)** (certainty `97%`, sources `civil_registry` + `witness_testimony`), the birth of **Aarón** into **`Familia Lindqvist`** (child of `Mira` and `Torcuato`, certainty `98%`, sources `civil_registry` + `family_memory`), and the `demographic_shift` record (certainty `95%`, sources `demographic_census` + `simulator_state`), expanding distinct event types from `1 → 4` and heterogeneous sources from `2 → 7`.
3. **Compute budget in compressed mode (`hydrated_agents_count = 0`):** operating over lightweight demographic and economic records without hydrating full cognitive cortices for `205` NPCs (`_in_compressed_mode = True`), the entire year consumes just **`18.27 ms`** of compression (`18.31 ms/year`), compared to the `79.59 s` required by V1 for barely a quarter year (`90` days) — an effective speedup exceeding **`17,000×`** in compressed macro mode.

---

## 3. Controlled Temporal Rhythm Invariance Test (PFC §15.4)

`CS-02`'s most demanding methodological contribution is `rhythm_invariance_test`: proving experimentally that a civilization's demographic trajectory **does not depend on whether the researcher advances the clock at weekly, monthly, or annual granularity**.

![Fig. 2: Controlled Temporal Rhythm Invariance Test (53xweek vs 13xmonth vs 1xyear)](images/cs_02_fig02_prueba_invariancia_ritmo_temporal.svg)
*Figure 2: Panel A: virtually identical runtimes (`32.30–34.34 ms`, relative spread `6.32%` / `< 6.4%`) across all three test branches, alongside the two classic discretization failures eliminated by `_pending_annual_ticks`. Panel B: bit-identical convergence matrix across all seven state variables.*

```mermaid
sequenceDiagram
    autonumber
    participant A as Branch A · 53×week (seed=2026)
    participant B as Branch B · 13×month (seed=2026)
    participant C as Branch C · 1×year (seed=2026)
    participant Acc as Accumulator _pending_annual_ticks

    A->>Acc: 53 × 672 = 35,616 ticks → full_years = 1, remainder = 576t
    B->>Acc: 13 × 2,880 = 37,440 ticks → full_years = 1, remainder = 2,400t
    C->>Acc: 1 × 35,040 = 35,040 ticks → full_years = 1, remainder = 0t
    Note over A,C: All 3 branches invoke _run_annual_macro_pulse(pulse_year_idx=1, rng=Random(2026))
    Acc-->>A: Year 1201 · pop=206 · +1 birth · 0 deaths · 32.30 ms
    Acc-->>B: Year 1201 · pop=206 · +1 birth · 0 deaths · 34.28 ms
    Acc-->>C: Year 1201 · pop=206 · +1 birth · 0 deaths · 34.34 ms
```

| Audited Variable (`seed = 2026`) | Branch A (`53×week`) | Branch B (`13×month`) | Branch C (`1×year`) | Convergence |
|---|---:|---:|---:|---|
| **Total ticks advanced** | `35,616` (`+576t` rem.) | `37,440` (`+2,400t` rem.) | `35,040` (`0t` rem.) | Remainder preserved in accumulator |
| **Final calendar year (`calendar_year_end`)** | **`1201`** | **`1201`** | **`1201`** | ✅ **Identical (`100%`)** |
| **Annual pulses executed (`annual_pulse_counter`)** | **`1`** | **`1`** | **`1`** | ✅ **Identical (`100%`)** |
| **Final population (`population_end`)** | **`206`** | **`206`** | **`206`** | ✅ **Identical (`100%`)** |
| **Births (`births_count`)** | **`1`** | **`1`** | **`1`** | ✅ **Identical (`100%`)** |
| **Deaths (`deaths_count`)** | **`0`** | **`0`** | **`0`** | ✅ **Identical (`100%`)** |
| **Marriages in pulse (`marriages_count`)** | **`0`** | **`0`** | **`0`** | ✅ **Identical (`100%`)** |
| **Emergent technologies (`technologies_count`)** | **`0`** | **`0`** | **`0`** | ✅ **Identical (`100%`)** |
| **Wall-clock runtime (`elapsed_ms`)** | **`32.30 ms`** | **`34.28 ms`** | **`34.34 ms`** | ✅ **$\Delta = 6.32\,\%$ ($O(1)$/year)** |

**Fine-determinism note on marriages (`1` in `M12` vs. `0` in the invariance test):** this comparison surfaces an instructive detail of seed traceability. In the monthly `M0..M12` series, the closing `5×day` step received `seed = 2026 + 365 = 2391` (producing the `Leoncio–Tressa` wedding), whereas all three branches of `rhythm_invariance_test` received the exact same `seed = 2026` — and all three reproduced the identical bit-for-bit outcome (`0` weddings, `1` birth, `206` NPCs). This confirms that variability depends solely on the explicit seed and never on the temporal step size.

---

## 4. PFC §18.1 Profile at Year 1 and Honest Reading of Organic Zeros

![Fig. 3: PFC §18.1 Profile at Year 1 and Honest Contrast CS-01 vs. CS-02 vs. CS-03](images/cs_02_fig03_perfil_pfc_1_ano_y_puente_multiescala.svg)
*Figure 3: Panel A: distribution of the 4 organic event types, `100%` confirmed certainty (`11/11`), and verified `M12` milestones. Panel B: honest contrast across the targeted test design of `CS-01`, the purely organic year of `CS-02`, and the generational liftoff of `CS-03` (`25` years).*

```mermaid
graph LR
    CS1["CS-01 (90 days)<br/>Targeted §18.2 tests<br/>20 ev · 6 edges · 2 techs"] --> CS2["CS-02 (1 organic year)<br/>Zero forced interventions<br/>11 root ev · 0 spurious edges · 100% invariance"]
    CS2 --> CS3["CS-03 (25 years · 1 Gen)<br/>Validated organic liftoff<br/>173 ev · 60 edges · 47 legacies · 6 techs"]
```

A crucial element of scientific honesty in `CS-02` is explaining **four real observations** from the report rather than glossing over them:

1. **Why `causal_edges = 0` in `CS-02`:** absent a forced parliamentary session like that of `CS-01` (`D15`), storm-induced supply shocks, a wedding between two families, and a birth in another lineage are independent occurrences. Recording `0` causal edges proves that **`WorldHistory` never fabricates spurious causal links from mere temporal proximity**.
2. **Why `technologies_count = 0` at the end of Year `1`:** in organic annual compression (`_run_annual_macro_pulse`), autonomous science accumulates observations and trials over multi-year cycles to avoid unrealistic first-year invention inflation. As we will see in `CS-03`, the first emergent materials and technologies crystallize organically starting in years `2–3` (`6` technologies and `5` materials over `25` years).
3. **Why `monuments_count = 0` and `legacies_processed = 0`:** with a young-adult initial cohort (mean `38.04` years and only `10` citizens $\ge 60$ years old at `T = 0`), the first year elapses with `0` deaths and no generational commemorative milestones yet.
4. **Residual coupling to the global RNG in `chronos.biome_weathers`:** an isolated reproduction audit revealed that while `MultiscaleSimulationEngine`'s demographic pulse uses its own isolated `random.Random(eff_seed)` instance (always 100% bit-identical), climatic draws in `chronos.biome_weathers` still read from Python's global `random` generator. Encapsulating a dedicated `random.Random` instance inside `ChronosWeather` is a clean determinism improvement identified directly through this longitudinal study.

---

## 5. Direct Traceability to Source Code and Tests

- **`CS-02` experimental script:** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L670-L736) (`run_cs02_1_year`).
- **Multiscale engine and persistent accumulator:** [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L560-L705) (`_pending_annual_ticks`, `_annual_pulse_counter`, `advance_compressed`, `_run_annual_macro_pulse`).
- **Official empirical dataset (`CS-02_1_year`):** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).
- **Automated multiscale and temporal-invariance tests:** [`tests/test_bloque4_multiscale_rules.py`](../../../../tests/test_bloque4_multiscale_rules.py) · [`tests/test_bloque16_pfc_100_closure.py`](../../../../tests/test_bloque16_pfc_100_closure.py).

---

## 6. Scientific References

1. **Zeigler, B. P., Muzy, A., & Kofman, E. (2018).** *Theory of Modeling and Simulation: Discrete Event & Iterative System Computational Foundations* (3rd ed., formal DEVS framework). Academic Press. [https://doi.org/10.1016/C2016-0-03987-6](https://doi.org/10.1016/C2016-0-03987-6)
2. **Weinan, E. (2011).** *Principles of Multiscale Modeling*. Cambridge University Press. [https://doi.org/10.1017/CBO9780511977329](https://doi.org/10.1017/CBO9780511977329)
3. **Fujimoto, R. M. (2000).** *Parallel and Distribution Simulation Systems* (Temporal consistency and discrete-clock synchronization). Wiley-Interscience.
4. **Banks, J., Carson, J. S., Nelson, B. L., & Nicol, D. M. (2010).** *Discrete-Event System Simulation* (5th ed.). Pearson.
5. **Hairer, E., Lubich, C., & Wanner, G. (2006).** *Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations* (Invariant preservation under step-size variation). Springer. [https://doi.org/10.1007/3-540-30666-8](https://doi.org/10.1007/3-540-30666-8)
6. **Grimm, V., et al. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models: A Second Update*. JASSS, 23(2), 7. [https://doi.org/10.18564/jasss.4259](https://doi.org/10.18564/jasss.4259)
7. **Sargent, R. G. (2013).** *Verification and Validation of Simulation Models*. Journal of Simulation, 7(1), 12–24. [https://doi.org/10.1057/jos.2012.20](https://doi.org/10.1057/jos.2012.20)
8. **L'Ecuyer, P. (2012).** *Random Number Generation* (PRNG stream isolation for cross-branch reproducibility). Springer Handbook of Computational Statistics, 35–71. [https://doi.org/10.1007/978-3-642-21551-3_3](https://doi.org/10.1007/978-3-642-21551-3_3)
9. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up*. MIT Press. [https://doi.org/10.7551/mitpress/3374.001.0001](https://doi.org/10.7551/mitpress/3374.001.0001)
10. **Railsback, S. F., & Grimm, V. (2019).** *Agent-Based and Individual-Based Modeling: A Practical Introduction* (2nd ed.). Princeton University Press.
11. **Turchin, P. (2018).** *Historical Dynamics: Why States Rise and Fall*. Princeton University Press.
12. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (Distinction between statistical co-occurrence and causal edges). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
13. **Law, A. M. (2015).** *Simulation Modeling and Analysis* (5th ed.). McGraw-Hill Education.
14. **Preston, S. H., Heuveline, P., & Guillot, M. (2001).** *Demography: Measuring and Modeling Population Processes* (Annual birth, nuptiality, and exposure rates). Blackwell.
15. **Wilensky, U., & Rand, W. (2015).** *An Introduction to Agent-Based Modeling*. MIT Press.
16. **Peng, R. D. (2011).** *Reproducible Research in Computational Science*. Science, 334(6060), 1226–1227. [https://doi.org/10.1126/science.1213847](https://doi.org/10.1126/science.1213847)

---

[⬅️ CS-01: 90-Day Horizon (V2 vs. V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🏠 Longitudinal Studies Index](README.md) · [▶️ CS-03: 25-Year Horizon (1 Generation)](03_horizonte_25_anos_primera_generacion_y_herencia.md) · [📚 Series V2 Index](../README.md) · [🏠 Main README](../../../../README.en.md)
