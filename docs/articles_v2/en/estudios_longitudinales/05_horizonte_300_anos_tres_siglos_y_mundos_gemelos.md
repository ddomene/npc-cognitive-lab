# CS-05 · 300-Year Horizon (3 Centuries) and Twin Worlds — Counterfactual Divergence, Cold Archiving, Multi-Society Coevolution, and Scale

> 🌐 **Language / Idioma:** [🇪🇸 Español](../../estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · 🇬🇧 **English** · [🇫🇷 Français](../../fr/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · [🇩🇪 Deutsch](../../de/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md)  
> **Longitudinal Case Studies Subseries on Aethelgard v2 (`CS-05` of `05` · Closing Article of Series V2 `12/12`)**  
> **Horizon:** `300 Years` (`3 Centuries` · `12` generations · `10,512,000` ticks · `Year 1200 → 1500 CE`) · **Status:** ✅ Published · **Seeds:** `seed = 2026` vs. `twin_seed = 7777`  
> **Official dataset:** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`CS-05_300_years_and_twins`, World A `13.91 MB` peak RAM, `3,100` events [`1,200` RAM + `1,900` archive], World B `12.18 ms/year` real unprofiled, **`96.6%` technological divergence**, `4/4` `command-a` probes, `0` contradictions)

[⬅️ CS-04: 125-Year Horizon (5 Generations)](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [🏠 Longitudinal Studies Index](README.md) · [📚 Series V2 Index](../README.md) · [🏠 Main README](../../../../README.en.md)

---

![Cover CS-05: 300 Years (3 Centuries) and Twin Worlds — Counterfactual Divergence, Cold Archiving, and Multi-Society Coevolution](images/cs_05_portada_300_anos_y_mundos_gemelos.svg)
*Cover CS-05: Left, counterfactual bifurcation of two civilizations identical at `T = 0` (`1200 CE`) that after `300` years (`10.51M` ticks) converge on their logistic carrying capacity (`260` inhabitants) while diverging across `96.6%` of their technological tree (`66` exclusive to A · `5` shared · `76` exclusive to B); right, bounded-memory architecture (`13.91 MB` RAM, `1,200` active events + `1,900` in an indexed cold archive, and `7.16 MB` in SQLite WAL) and a live `1,300`-year inter-society gap (`future_2500` vs. `aethelgard_medieval`).*

---

## Executive Summary

Case study **`CS-05`** subjects **Aethelgard v2** to the most demanding longitudinal stress test of the entire series: **three complete centuries (`300` years, `12` human generations, `10,512,000` simulated ticks, `1200 → 1500 CE`)**, duplicated in a controlled **counterfactual Twin Worlds** experiment (*World A* with `seed = 2026` vs. *World B* with `twin_seed = 7777`) initialized from the exact same topological, demographic, and economic catalog at `T = 0`. Beyond verifying that the civilization neither collapses nor degrades computationally across the *longue durée* (Braudel, 1958), `CS-05` simultaneously audits five critical architectural frontiers:

1. **`96.6%` counterfactual divergence under logistic convergence (`260` inhabitants):** starting from identically `205` inhabitants and `0` technologies in `1200`, both worlds pass through distinct secular demographic troughs in `1250` (`93` in World A vs. `119` in World B) and ultimately converge symmetrically on the society's logistic carrying capacity (`max_population = 260`, `population_delta = 0`). Yet when "replaying the tape of history" (Gould, 1989), their techno-cultural trajectories diverge almost completely: by Year `1500`, World A accumulates `71` unique technology names (`85` total instances) and World B `81` (`92` total), sharing only **`5` technologies** (`66` exclusive to A, `76` exclusive to B $\rightarrow$ **`96.6%` Jaccard divergence**; `94%` technological and `100%` material divergence at `100` years). Even cultural survival diverges: `0` extinct practices and `99` reinterpretations in World A versus **`4` extinct practices** and `70` reinterpretations in World B.
2. **Bounded memory (`13.91 MB` peak RAM), non-destructive cold archiving (`1,900` events), and SQLite WAL persistence (`7.16 MB`):** capping the active RAM window at `max_history_events = 1200` causes the engine to transparently rotate `1,900` older events in World A (`2,004` in World B) into `archived_events` and `archived_digests` without breaking a single causal edge (**`1,649` edges in World A and `1,634` in World B, both with `0` broken edges**). The Historian successfully reconstructs three-century-old archived dossiers (`reconstruct_event_dossier("evt_035040_0001")` returns `archived = true`), and the full `300`-year SQLite database occupies just **`7,328.0 KB` (`7.16 MB`)**, serializing in **`555.13 ms`** and restoring all `3,100` events, `1,900` archived records, and `260` inhabitants intact in **`226.65 ms`**.
3. **Real unprofiled throughput of `12.18 ms/year` (`3.65 s` per 3 centuries):** asymmetric instrumentation between World A (profiled under `tracemalloc`: `52.05 ms/year`, `15.61 s` compression) and World B (without `tracemalloc`: **`12.18 ms/year`**, **`3.65 s` compression**, `4.58 s` total wall-clock) isolates the exact overhead of Python's memory tracer (`~4.27×`) and confirms that the engine simulates **a `25`-year generation in `304.5 ms`** and **three centuries in under `4` seconds** on standard CPU hardware.
4. **Live `1,300`-year civilizational gap and candid finding on `era_deliberations`:** the multi-society subsystem (`multi_society_overview`) demonstrates genuine asynchronous coevolution: `soc_forja_alta` and `soc_valle_fluvial` cooperate (`diplomacy = +0.65`, `trade_volume = 897.5`), hybridize the technology `hybrid_irrigacion_e_hid__metalurgia_y_maq`, and progress to **`future_2500`**, while `soc_isla_bruma` (`openness = 0.22`, `knowledge_barrier = 0.72–0.88`) rejects all `3` external technologies and remains in **`aethelgard_medieval`**. With equal scientific rigor, we document why Aethelgard itself retained `era_deliberations = []` during the `v2.1.0` run despite surpassing `85` technologies: a genuine configuration string mismatch (`"mode": "continuous"` in [`manifest.json`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json#L7) versus the literal `"continuous_evolution"` then required by [`multiscale_engine.py`](../../../../core/multiscale_engine.py#L703-L704)), now remediated and sealed with regression test #182 (`182/182` PASS).
5. **Tricentennial `command-a` synthesis with up to `16.64×` lexical compression and consolidated `CS-00 → CS-05` closure:** in Year `1500`, all `4` live `command-a` probes pass the *fact-checking gate* at `100%` (`grounding = 1.00`, `0` hallucinations), highlighted by the dialogue with `Gael 276` (*Master Baker*, `TTR = 0.8431`) and the global chronicle (`97,645 → 1,430` characters, **`-98.5%`**, lexical richness **`0.0374 → 0.6223` = `16.64×`**). Closing the complete suite (`184.68 s`, `all_invariants_ok = true`), all **`14/14` live LLM chronicles (`100%`)** and all `6` horizons (`0 d → 300 y`) exhibit zero biographical contradictions, zero broken causal edges, and zero auto-cloned skills across **`1,155` accumulated generational legacies**.

---

## 1. Tricentennial Sustainability and Counterfactual Twin Worlds (`1200 → 1500 CE`)

![Fig. 1: Counterfactual Twin Worlds — Demography, 96.6% Technological Divergence, and Real vs. tracemalloc Cost](images/cs_05_fig01_mundos_gemelos_demografia_y_divergencia_300a.svg)
*Figure 1: Panel A: `300`-year demographic trajectory in World A (`seed = 2026`, secular trough of `93` in `1250`, logistic saturation at `260` from `1400` onward) vs. World B (`twin_seed = 7777`, trough of `119` in `1250`, progressive convergence `184 → 240 → 254 → 260`). Panel B: Year `1500` technological divergence diagram (`66` exclusive to A, `5` shared, `76` exclusive to B $\rightarrow$ `96.6%` Jaccard divergence) alongside the direct runtime comparison under `tracemalloc` (`52.05 ms/year`) vs. unprofiled execution (`12.18 ms/year`).*

### 1.1 Comparative 50-Year Series: World A (`seed = 2026`) vs. World B (`twin_seed = 7777`)

Both worlds were initialized via `_make_aethelgard_world(..., max_history_events=1200)` and advanced across `6` blocks of `50` years (`steps=5, scale="decade"`), capturing `7` secular snapshots from `Y0_1200` to `Y300_1500`:

| Milestone (`Year`) | Tick | Pop. A / B | Born A / B | Legacies A / B | Total Events A / B (`Archived`) | Edges A / B (`Broken`) | Techs A / B (`Obs.`) | Monum. (`Forg.`) A / B | Reinterp. A / B | `ms/year` A* / B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`Y0_1200`** | `0` | `205` / `205` | `0` / `0` | `0` / `0` | `0` (`0`) / `0` (`0`) | `0` / `0` (`0`) | `0` / `0` (`0`/`0`) | `0` (`0`) / `0` (`0`) | `0` / `0` | `0.00` / `0.00` |
| **`Y50_1250`** | `1,752,000` | **`93`** / `119` | `71` / `97` | `183` / `183` | `412` (`0`) / `457` (`0`) | `144` / `151` (`0`) | `13` / `14` (`0`/`0`) | `2` (`0`) / `2` (`0`) | `7` / `7` | `44.32` / `10.78` |
| **`Y100_1300`** | `3,504,000` | `128` / `158` | `164` / `207` | `241` / `254` | `739` (`0`) / `864` (`0`) | `359` / `409` (`0`) | `28` / `30` (`0`/`2`) | `4` (`2`) / `4` (`2`) | `18` / `15` | `38.09` / `10.83` |
| **`Y150_1350`** | `5,256,000` | `207` / `184` | `317` / `336` | `315` / `357` | `1,192` (`0`) / `1,324` (`124`) | `654` / `686` (`0`) | `42` / `44` (`1`/`2`) | `6` (`4`) / `6` (`4`) | `33` / `26` | `41.24` / `11.21` |
| **`Y200_1400`** | `7,008,000` | **`260`** / `240` | `502` / `514` | `447` / `479` | `1,804` (`604`) / `1,879` (`679`) | `986` / `1,008` (`0`) | `57` / `59` (`1`/`2`) | `8` (`6`) / `8` (`6`) | `52` / `39` | `45.47` / `11.05` |
| **`Y250_1450`** | `8,760,000` | `260` / `254` | `681` / `678` | `626` / `629` | `2,448` (`1,248`) / `2,512` (`1,312`) | `1,286` / `1,337` (`0`) | `70` / `76` (`2`/`4`) | `10` (`8`) / `10` (`8`) | `75` / `54` | `49.89` / `11.40` |
| **`Y300_1500`** | **`10,512,000`** | **`260` / `260`** | **`850` / `867`** | **`795` / `812`** | **`3,100` (`1,900`) / `3,204` (`2,004`)** | **`1,649` / `1,634` (`0`)** | **`85` / `92` (`2`/`4`)** | **`12` (`10`) / `12` (`10`)** | **`99` / `70`** | **`52.05` / `12.18`** |

*\*Methodological note:* World A was executed under `tracemalloc.start()` to measure exact peak Python memory (`13.91 MB`, total wall-clock `17,567.57 ms`), whereas World B ran without `tracemalloc` (`4,576.86 ms` total wall-clock, **`3,652.92 ms` pure compression = `12.18 ms/year`**). This contrast isolates a pure `~4.27×` overhead attributable solely to `tracemalloc`, demonstrating that unprofiled temporal scaling remains virtually flat between Year `50` (`10.78 ms/year`) and Year `300` (`12.18 ms/year`—barely `+13%` after scaling temporal depth `6×`).

### 1.2 Path Dependence vs. Logistic Carrying Capacity

```mermaid
flowchart LR
    T0["T = 0 (Year 1200)<br/>205 NPCs · 20 Biomes<br/>0 Techs · 0 Events"]
    T0 -->|"seed = 2026"| A50["World A · Year 1250<br/>Secular trough: 93 NPCs<br/>13 techs · 7 reinterp."]
    T0 -->|"twin_seed = 7777"| B50["World B · Year 1250<br/>Moderate trough: 119 NPCs<br/>14 techs · 7 reinterp."]
    A50 -->|"Accelerated expansion<br/>+431 births"| A200["World A · Year 1400<br/>Reaches cap K = 260<br/>57 techs · 604 archived"]
    B50 -->|"Gradual expansion<br/>3 extinct practices"| B200["World B · Year 1400<br/>240 NPCs (< K)<br/>59 techs · 679 archived"]
    A200 --> A300["World A · Year 1500<br/>260 NPCs · 85 techs (71 unique)<br/>12 active practices (0 extinct)<br/>99 reinterpretations"]
    B200 --> B300["World B · Year 1500<br/>260 NPCs · 92 techs (81 unique)<br/>8 active practices (4 extinct)<br/>70 reinterpretations"]
    A300 --> CMP["Counterfactual Contrast (300 Years)<br/>Δ Population = 0 (Logistic convergence K = 260)<br/>Tech Jaccard = 1 - 5/147 = 96.6% Divergence<br/>(66 exclusive A · 5 shared · 76 exclusive B)"]
    B300 --> CMP
```

The Twin Worlds experiment verifies a fundamental duality in complex systems science and cultural evolution (Gould, 1989; Page, 2006; Arthur, 2009):

- **Convergent macro-structural attractors:** variables governed by bounded physical or demographic constraints converge regardless of the seed. Both worlds experience the exact same *cohort echo* of `183` cumulative deaths by Year `50` (`1250`), both converge on the logistic carrying capacity `K = 260` defined in [`core/kinship_engine.py`](../../../../core/kinship_engine.py#L45) (`max_population: int = 260`), both erect `12` monuments with exactly **`10` forgotten authors (`83.3%`)**, and both maintain `4` active institutions and `12` family narrative disputes.
- **Irreversible micro-historical and technological bifurcation (`96.6%`):** within the open combinatorial space of problems, hypotheses, materials, and experimental protocols, the slightest initial stochastic perturbation triggers a cascade of *path dependence* (David, 1985; Arthur, 2009). The Jaccard distance across the sets of unique technology names in Year `1500` reaches:

$$D_{\text{Jaccard}}(A, B) = 1 - \frac{|T_A \cap T_B|}{|T_A \cup T_B|} = 1 - \frac{5}{66 + 5 + 76} = 1 - \frac{5}{147} = 0.9660 \quad (96.6\%)$$

This finding is independently corroborated by the `compare_civilization_seeds` utility ([`core/services/era_world_service.py`](../../../../core/services/era_world_service.py)), which compares `seed = 2026` vs. `seed = 7777` across `10` decades (`100` years) in `aethelgard_medieval` and reports verbatim: *"technological divergence 94% (`25` unique A / `26` unique B / `3` shared), material divergence `100%`"*.

- **Divergent cultural drift:** whereas World A preserves **`12` active cultural practices (`0` extinct)** through intense semantic adaptation (**`99` reinterpretations**), World B undergoes the **complete extinction of `4` cultural practices** (`8` active, `70` reinterpretations) and twice as many technologies displaced by obsolescence (`4` vs. `2`), alongside higher vocational turnover (`301` variations and `716` biographical milestones vs. `278` and `679` in World A).

---

## 2. Non-Destructive Cold Archiving, Bounded Memory (`13.91 MB`), and SQLite WAL Persistence

![Fig. 2: Non-Destructive Cold Archiving, 300-Year SQLite Persistence, and 1,300-Year Multi-Society Gap](images/cs_05_fig02_archivo_frio_ram_sqlite_y_desfase_multisociedad.svg)
*Figure 2: Panel A: strict separation between the active RAM window (capped at `1,200` events from Year `1350` onward) and the indexed cold archive (`1,900` events in World A, `3,100` total, `0` broken edges), with `13.91 MB` peak RAM and `7,328.0 KB` SQLite WAL persistence (`555.13 ms` save / `226.65 ms` load). Panel B: comparative profile of the `3` autonomous societies (`soc_forja_alta`, `soc_valle_fluvial` in `future_2500` vs. isolated `soc_isla_bruma` in `aethelgard_medieval`).*

### 2.1 Cold Archive Architecture Without Breaking the Causal Graph

In a multi-century simulation, retaining all historical objects indefinitely in active in-memory lists would degrade $O(N)$ queries and inflate RAM consumption. In Aethelgard v2, [`WorldHistoryEngine._archive_oldest_event()`](../../../../core/world_history.py#L223-L245) implements a **non-destructive rotation policy**: once `len(self.events)` exceeds `max_events` (`1,200` in `CS-05`), the oldest event is never discarded; instead, it is transferred intact to `self.archived_events` while a compact summary is indexed in `self.archived_digests`, preserving bidirectional `causes` / `consequences` links unbroken:

```mermaid
flowchart TD
    EV["New HistoricalEvent<br/>(tick t, causes=[...])"] --> ACT["Active RAM Window<br/>world_history.events<br/>(cap max_events = 1,200)"]
    ACT -->|"len > 1,200<br/>(from ~Year 1351)"| ROT["_archive_oldest_event()<br/>core/world_history.py#L223"]
    ROT --> COLD["Indexed Cold Archive<br/>archived_events: 1,900 (A) / 2,004 (B)<br/>archived_digests: 1,900 entries"]
    ACT --> LOOK["get_event() / trace_causal_chain()<br/>Transparent RAM ∪ Archive resolution<br/>1,649 edges · 0 broken"]
    COLD --> LOOK
    LOOK --> HIST["WorldHistorian.reconstruct_event_dossier()<br/>Probe 'evt_035040_0001'<br/>success = true · archived = true"]
    ACT --> SQL["SQLiteStateStore (WAL)<br/>7,328.0 KB (7.16 MB)<br/>save: 555.13 ms · load: 226.65 ms"]
    COLD --> SQL
    SQL --> INV["300-Year Invariant<br/>3,100 events · 1,900 archived<br/>260 NPCs · currency 'MP' · OK"]
```

### 2.2 Empirical Verification of Integrity, Cold Archiving, and SQLite WAL (`sqlite_300y_probe`)

| Audited Dimension (`CS-05` · World A, Year `1500`) | Measured Value | Threshold / Invariant | Status |
|---|---:|---|---|
| **Peak Python memory (`tracemalloc`)** | **`13.91 MB`** | $< 128$ MB over `300` years | ✅ PASS |
| **Active RAM / Archived / Total events** | `1,200` / **`1,900`** / **`3,100`** | Bounded window $\le 1,200$, `0` loss | ✅ PASS |
| **Indexed digests in cold archive** | **`1,900`** | Equals `archived_events_count` | ✅ PASS |
| **Forensic audit on archived event** | `evt_035040_0001` | `reconstruct_event_dossier()` $\rightarrow$ `archived = true` | ✅ PASS |
| **Verified causal edges / Broken** | **`1,649`** / **`0`** | `broken_causal_edges == 0` (`ratio = 0.4208`) | ✅ PASS |
| **Epistemic certainty bands (active window)** | `1,134` confirm. / `62` testim. / `4` rumor | `15` types · `15` sources · `47` divergent perc. | ✅ PASS |
| **Biographical contradictions (`795` legacies)** | **`0`** | `coherence_score = 1.00` · `zero_auto_cloned_skills = true` | ✅ PASS |
| **SQLite WAL database size (`300` years)** | **`7,328.0 KB` (`7.16 MB`)** | Disk compactness ($< 25$ KB/year) | ✅ PASS |
| **Serialization latency (`save_ms`)** | **`555.13 ms`** | Full atomic write under WAL | ✅ PASS |
| **Restoration latency (`load_ms`)** | **`226.65 ms`** | Preserves `3,100` events, `1,900` arch., `260` NPCs, `"MP"` | ✅ PASS |

A remarkable detail of storage efficiency: persisting the complete state of a civilization after three centuries—`260` living NPCs, `795` deceased/legacy records, `3,100` full historical events with divergent perceptions, `85` technologies, `74` materials, `78` documents, `12` monuments, `4` institutions, `20` biomes, and `3` external societies—takes merely **`7.16 MB`** in SQLite (`24.4 KB` per simulated year) and reloads in **`0.23` seconds**, confirming the practical viability of multi-century production *savegames* (Hipp, 2020).

### 2.3 Monument Forgetting Law at Tricentennial Scale (`83.3%`)

Confirming the `~50`-year threshold discovered in [`CS-04`](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md), exactly **`12` monuments** (`2` per `50`-year interval) are erected over three centuries in both worlds. At the close of Year `1500`, **`10` of the `12` monuments (`83.3%`) have lost living memory of their creator** (`forgotten_monument_authors = 10`): only the `2` monuments built during the final half-century (`1450–1500`) retain living authorship memory, whereas the `10` earlier ones (`1200–1450`) endure solely as anonymous *lieux de mémoire* (Nora, 1989; Assmann, 2008) until the Historian queries the cold archive.

---

## 3. Multi-Society Ecosystem (`1,300`-Year Lag) and `era_deliberations` Diagnostic

### 3.1 Live Civilizational Gap Between Societies (`multi_society_overview`)

Alongside Aethelgard's internal evolution, [`MultiSocietyEngine`](../../../../core/multi_society_engine.py#L204) simulates a geopolitical archipelago of `3` societies differentiated by resource endowment, trade openness (`openness`), and epistemic barrier (`knowledge_barrier`), validating the geographic and institutional thesis of uneven development (Diamond, 1997; Acemoglu & Robinson, 2012):

| Society | Archetype / Key Endowment | Openness | Pop. | Wealth | Innov. | Final Era | Known Technologies (`Hybrid`) | Rejected |
|---|---|---:|---:|---:|---:|---|---|---|
| **`soc_forja_alta`** (*High Peaks Mining Confederation*) | `mineral_montana` (`min 0.92`, `fuel 0.85`) | `0.72` | `416` | `16,978` | `40.0` | **`future_2500`** | `forja_alta_presion`, `canales_hidraulicos`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** | `0` |
| **`soc_valle_fluvial`** (*River Valley Agrarian League*) | `fluvial_agraria` (`water 0.95`, `land 0.94`) | `0.78` | **`1,378`** | **`17,382`** | `34.0` | **`future_2500`** | `canales_hidraulicos`, `forja_alta_presion`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** | `0` |
| **`soc_isla_bruma`** (*Mist Island Enclave*) | `aislada_costera` (`water 0.70`, `fuel 0.30`) | **`0.22`** | `306` | `8,048` | `12.0` | **`aethelgard_medieval`** | `navegacion_estelar_local` | **`3`** *(all external)* |

```mermaid
graph LR
    FA["soc_forja_alta<br/>Mining Confederation<br/>future_2500 · Innov 40.0<br/>Pop 416 · Wealth 16,978"]
    VF["soc_valle_fluvial<br/>River Valley Agrarian League<br/>future_2500 · Innov 34.0<br/>Pop 1,378 · Wealth 17,382"]
    IB["soc_isla_bruma<br/>Mist Island Enclave (Isolated)<br/>aethelgard_medieval · Innov 12.0<br/>Pop 306 · Wealth 8,048"]

    FA <-->|"diplomacy +0.65 · trade 897.5<br/>barrier 0.20 · route OPEN<br/>⇄ forja_alta_presion + canales_hidraulicos<br/>★ Hybrid: hybrid_irrigacion_e_hid__metalurgia_y_maq"| VF
    VF -.->|"diplomacy +0.15 · trade 495.5<br/>barrier 0.72 · route OPEN<br/>✖ 3 rejections (inter_society_tech_resistance)"| IB
    FA x-- "diplomacy -0.10 · trade 2.0<br/>barrier 0.88 · route CLOSED" --x IB
```

The verified chronology of the **`10` inter-society events** (`recent_exchanges`) exposes the exact causal mechanism behind the **`1,300`-year gap** (`future_2500` vs. `aethelgard_medieval`, `has_asynchronous_era_lag = true`):

1. **Tick `175,200` (Year `1205`) — Exchange, hybridization, and resistance:** enabled by their low epistemic barrier (`0.20`) and positive diplomacy (`+0.65`), `soc_forja_alta` and `soc_valle_fluvial` exchange `forja_alta_presion` and `canales_hidraulicos` (`inter_society_tech_exchange`) and emergently synthesize the combined technology **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** (`inter_society_hybridization`, fusing `metalurgia_y_maquinaria` + `irrigacion_e_hidraulica`). In that same cycle, `soc_valle_fluvial` attempts to diffuse all `3` technologies to `soc_isla_bruma`, but the high epistemic barrier (`0.72`) and low openness (`0.22`) trigger three `inter_society_tech_resistance` events, blocking every external adoption.
2. **Tick `350,400` (Year `1210`) — First era leap:** both `soc_forja_alta` and `soc_valle_fluvial` cross the innovation threshold and advance to `contemporary_2026` (`society_era_advance`), leaving `soc_isla_bruma` behind.
3. **Tick `700,800` (Year `1220`) — Second era leap and stable gap:** the two cooperating societies advance to `future_2500` (`society_era_advance`), consolidating a live asynchronous lag of **`1,300` technological years** relative to `soc_isla_bruma` (which sustains its self-sufficient `navegacion_estelar_local` tradition without collapsing: `collapsed_societies = []`).

### 3.2 Honest Forensic Finding: Why `era_deliberations = []` in Aethelgard

A rigorous scientific audit never conceals unexpected anomalies; it traces them down to the exact line of code. Even though `run_cs05_300_years_and_twins()` invoked `advance_compressed(..., auto_deliberate_era=True)` and Aethelgard comfortably surpassed `85` technologies (`78` emergent market products), `primary_world.era_deliberations` remained empty (`[]`), and both World A and World B closed in `era_id = "aethelgard_medieval"`.

Direct source-code inspection pinpoints the exact root cause—a **string literal mismatch** between the scenario manifest and the multiscale engine's guard condition:

- In [`worlds/aethelgard_oakhaven_1200/manifest.json`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json#L7):
  ```json
  "mode": "continuous",
  ```
- In [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L703-L704) *(version executed during the official `v2.1.0` dataset run)*:
  ```python
  if auto_deliberate_era and getattr(world_server.scenario, "mode", "continuous_evolution") == "continuous_evolution":
  ```

Because `"continuous" == "continuous_evolution"` evaluated to `False`, the guard bypassed `EraTransitionEvaluator.deliberate_era_transition_autonomously()` (and additionally did not expose the deliberation record inside the return dictionary of `advance_compressed()`). This finding admits two complementary interpretations:

1. **Preserved validity of the `CS-00 → CS-05` longitudinal protocol (`v2.1.0`):** keeping Aethelgard in `aethelgard_medieval` ensured strict comparability of the Twin Worlds experiment under a single currency (`"MP"`) and regulatory baseline across all `3` centuries, while era migration, regional coexistence, and atomic *rollback* were independently validated in the cross-cutting block `cross_cutting_v2_modules.era_migration_and_rollback` (`aethelgard_medieval → contemporary_2026` migration, live coexistence between `2` adopting regions—`valle`, `cantera`—and `18` traditional regions at `integration_progress = 0.1`, followed by exact *rollback* preserving all `205` inhabitants).
2. **Remediation applied in the repository (post-`v2.1.0` dataset):** following this audit, [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L703-L704) was normalized to `scen_mode in ("continuous", "continuous_evolution")`, also exposing `era_deliberation` and `era_deliberations` in the return payload of `advance_compressed()` ([`#L912-L913`](../../../../core/multiscale_engine.py#L912-L913)) and harmonizing all `4` modes (`closed_era`, `independent`, `continuous`, `continuous_evolution`) across [`core/era_engine.py`](../../../../core/era_engine.py#L196), [`core/services/era_world_service.py`](../../../../core/services/era_world_service.py#L446), and [`main.py`](../../../../main.py#L46). The fix is sealed by regression test #182 (`test_continuous_mode_triggers_autonomous_era_deliberation_and_returns_audit` in [`tests/test_bloque18_security_and_bugfixes.py`](../../../../tests/test_bloque18_security_and_bugfixes.py), **`182/182` `pytest` PASS**), verifying that with `auto_deliberate_era=True` Aethelgard deliberates and transitions organically (`1203 → contemporary_2026` by `12/0/0`; `1227 → future_2500` by `10/2/0`), whereas `closed_era` and `independent` strictly block it. The dataset `v2_aethelgard_longitudinal_report.json` (`v2.1.0`) is preserved untouched as reproducible evidence of the original run.

---

## 4. Tricentennial Synthesis with `command-a` and Full Series Consolidation (`CS-00 → CS-05`)

![Fig. 3: Live Tricentennial Synthesis with command-a and Empirical Consolidation Across CS-00 → CS-05](images/cs_05_fig03_sintesis_tricentenaria_llm_y_consolidado_cs00_cs05.svg)
*Figure 3: Panel A: performance of the `4` `command-a` probes in Year `1500` (`Gael 276` at `TTR = 0.8431`, and `3` Historian genres compressing `~98 KB` of deterministic template into `~1.37 KB` with lexical richness gains from `15.44×` to `16.64×` and `grounding = 1.00`). Panel B: consolidated synthesis of all `6` longitudinal horizons (`CS-00` through `CS-05`), tracing event growth (`0 → 3,100`), technologies (`0 → 85`), and the invariance of `grounding_score = 1.00` with `0` contradictions and `0` broken edges across the entire series.*

### 4.1 The `4` Live `command-a` Probes in Year `1500` (`25,844.35 ms`, `100%` Gate PASS)

At the close of the third century (`tick 10,512,000`), the live dual LLM router (`command-a` primary / `command-r7b` fast) was attached to evaluate expressive and forensic quality over a society holding `3,100` events and `12` generations of accumulated history:

| `CS-05` Probe (`Year 1500`) | Style / Agent | Latency | Compression (`Template → LLM`) | `TTR` (`Template → LLM`) | `[evt_...]` Citations | `Grounding` / Gate |
|---|---|---:|---:|---:|---:|---|
| **Tricentennial dialogue** | `Gael 276` (*Master Baker*) | **`2,364.98 ms`** | `N/A` (live dialogue) | **`0.8431`** *(record in `CS-05`)* | `N/A` | ✅ `lm_bionic (command-a)` |
| **`CS05_chronicle_300y`** | `cronica` (global) | `7,948.06 ms` | `97,645 → 1,430` (**`-98.5%`**) | `0.0374 → 0.6223` (**`16.64×`**) | **`11`** | ✅ **`1.0000`** (`0` blocked) |
| **`CS05_political_300y`** | `resumen_politico` (global) | `7,528.43 ms` | `97,872 → 1,355` (**`-98.6%`**) | `0.0384 → 0.5928` (**`15.44×`**) | **`12`** | ✅ **`1.0000`** (`0` blocked) |
| **`CS05_forensic_300y`** | `informe` (global) | `7,885.26 ms` | `98,074 → 1,314` (**`-98.7%`**) | `0.0390 → 0.6408` (**`16.43×`**) | **`9`** | ✅ **`1.0000`** (`0` blocked) |

**Verbatim excerpt of the tricentennial dialogue (`Gael 276`, *Master Baker*, Year `1500`, `TTR = 0.8431`, *translated from Spanish*):**
> *(Gael 276, hands dusted with flour, leans against the wooden counter of his workshop)*  
> *"Inventions are like bread: each generation adds its own touch, yet the essence remains the same. Monuments, on the other hand, are like coastal sandstone: resilient against time, yet if we fail to tend them, they erode. I wonder how many of the old milestones still guard stories worth remembering."*

**Verbatim excerpt of the tricentennial global chronicle (`CS05_chronicle_300y`, `11` verified citations, `16.64×` TTR):**
> *"In the year 1500, the Oakhaven Valley witnessed a series of significant events marking the passage from generation 12 to 13. Among the most notable occurrences were the deaths from old age of Joel 279 and Lope 281, whose legacies were inherited by Amara 323 and Zeno 354, respectively, without loss of knowledge `[evt_10512000_3076, evt_10512000_3077]`. Marital alliances strengthened ties among families: Brais 331 (Thorne Family) and Amara 353 (Marsh Charcoal-Burners) `[evt_10512000_3078]`, as well as Marc 372 (Taiga Trappers) and Zoe 352 (Hermits of Saint Mist) `[evt_10512000_3079]`, united their lineage[s]..."*

**Verbatim excerpt of the forensic report (`CS05_forensic_300y`, `9` verified citations, `16.43×` TTR):**
> *"- Joel 279 dies of old age `[evt_10512000_3076]`. Primary heir: Amara 323 (25.0 in assets, 0 documents).  
> - Lope 281 dies of old age `[evt_10512000_3077]`. Primary heir: Zeno 354 (25.0 in assets, 0 documents).  
> [...]  
> - Alliance between Brais 331 (Thorne Family) and Amara 353 (Marsh Charcoal-Burners) `[evt_10512000_3078]`.  
> [...]  
> - Birth of Brisa 391, descendant of Diana 326 and Quim 346 (Marsh Charcoal-Burners) `[evt_10512000_3080]`."*

Two details confirm the Historian's value at the tricentennial horizon: first, the **traceable survival of the `Thorne Family` all the way to generation 13** (`Brais 331`, direct descendant of the founders analyzed in [`CS-04`](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)); second, the **extreme narrative compression (`-98.5%` to `-98.7%`)** distilling `~98,000` characters of deterministic dump into dense executive syntheses (`TTR` between `0.5928` and `0.6408`, the highest relative gain of the entire series at **`16.64×`**) while maintaining `100%` real verified citations (Gao et al., 2023).

### 4.2 Consolidated Master Table of the Longitudinal Subseries (`CS-00` → `CS-05`)

The end-to-end execution of [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py) completed all `6` horizons, the Twin Worlds experiment, and all `4` cross-cutting modules in **`184,676.67 ms` (`3 min 04.7 s`)** with **`all_invariants_ok = true`**:

| Case | Horizon | Ticks (`End Year`) | End Pop. | Legacies (`Zero-clone`) | Events (`Archived`) | Edges (`Broken`) | Techs / Mats | Monum. (`Forg.`) | Disputes / Sources | Compression (`ms/year`) | `Grounding` / Contrad. |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **[`CS-00`](00_protocolo_experimental_y_anatomia_base_t0.md)** | `T = 0` (Base) | `0` (`1200`) | `205` | `0` (`✅`) | `0` (`0`) | `0` (`0`) | `0` / `0` | `0` (`0`) | `0` / `0` | `N/A` | `1.00` / `0` |
| **[`CS-01`](01_horizonte_90_dias_comparativa_v2_vs_v1.md)** | `90 days` | `8,832` (`1200`) | `205` | `0` (`✅`) | `20` (`0`) | `6` (`0`) | `2` / `1` | `1` (`0`) | `1` / `11` | `38.54` | **`1.00` / `0`** |
| **[`CS-02`](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md)** | `1 year` | `35,040` (`1201`) | `206` | `0` (`✅`) | `11` (`0`) | `0` (`0`) | `0` / `0` | `0` (`0`) | `0` / `7` | `18.31` | **`1.00` / `0`** |
| **[`CS-03`](03_horizonte_25_anos_primera_generacion_y_herencia.md)** | `25 years` | `876,000` (`1225`) | `193` | `47` (`✅`) | `173` (`0`) | `60` (`0`) | `6` / `5` | `1` (`0`) | `1` / `18` | `32.63` | **`1.00` / `0`** |
| **[`CS-04`](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)** | `125 years` | `4,380,000` (`1325`) | `218` | `313` (`✅`) | `1,153` (`0`) | `582` (`0`) | `38` / `31` | `6` (`4`) | `5` / `18` | **`9.94`** | **`1.00` / `0`** |
| **`CS-05` (A)** | **`300 years`** | **`10,512,000` (`1500`)** | **`260`** | **`795` (`✅`)** | **`3,100` (`1,900`)** | **`1,649` (`0`)** | **`85` / `74`** | **`12` (`10`)** | **`12` / `15`** | `52.05`* | **`1.00` / `0`** |
| **`CS-05` (B)** | **`300 years` (Twin)** | **`10,512,000` (`1500`)** | **`260`** | **`812` (`✅`)** | **`3,204` (`2,004`)** | **`1,634` (`0`)** | **`92` / `72`** | **`12` (`10`)** | **`12` / `15`** | **`12.18`** | **`1.00` / `0`** |

*\*`52.05 ms/year` in World A includes the `~4.27×` overhead of `tracemalloc` (`13.91 MB` peak); unprofiled, World B clocks **`12.18 ms/year`**.*

### 4.3 Global LLM Evaluation Summary and Cross-Cutting Modules (`cross_cutting_v2_modules`)

1. **Global LLM router telemetry (`live_llm_evaluation`):** across `26` live calls to `http://127.0.0.1:31415/v1` (`command-a` primary, `command-r7b` fast), **`24` succeeded (`92.31%`)** and `2` triggered resilient *fallback* without interrupting simulation (`21` routed to primary, `3` to fast; mean latency `6,700.65 ms`, `p50 = 7,425.80 ms`, `p95 = 12,890.26 ms`, mean throughput **`73.6 tok/s`**). In NPC dialogues, mean TTR jumped from `0.5484` (heuristic) to **`0.7730` (`+41.0%`)** with `60%` FACS stage directions. In the Historian, **`14/14` live LLM chronicles (`100%`)** passed the *fact-checking gate* with `grounding_min = 1.00` and `0` accepted hallucinations.
2. **`4`-regime scientific experiment (`science_4_regimes`, `passed = true`):** `control` (`0` techs, `0` products) and `expressive_only` (`12` expressive ideas, `0` techs, `0` products) confirm that merely talking about science does not alter world physics; by contrast, `scientific_autonomous` produces **`8` technologies (`6` materials, `16` hypotheses, `10` falsified, `22` trials, `8` market products, `2` active DSL rules, version `1.2.0`)**, and `mixed_society` raises output to **`10` technologies (`9` materials, `10` products, `7` solved problems)** with **`1.00`** functional validity.
3. **DSL sandbox audit (`dsl_sandbox_audit`):** an initial valid rule on `red_electrica` (`base_efficiency = 0.88 × 1.08 = 0.9504`) activates, bumping the world model to `1.1.0`; upon attempting to stack a second multiplicative rule, the physical verifier rejects the cumulative violation with the diagnostic: *"Cumulative energy conservation violation: `'red_electrica'` (`0.88`) * `1.166` = `1.026 > 1.0`."*
4. **Historian anti-hallucination gate (`historian_fact_checking_gate`):** accepts clean text with `clean_score = 1.00` and deterministically blocks an adversarial draft injecting a fabricated ID (`evt_999999_9999`) and an out-of-evidence year (`2999`).

---

## 5. Direct Traceability to Source Code and Dataset

- **Implementation of `CS-05` and cross-cutting modules:** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L958-L1104) (`run_cs05_300_years_and_twins`).
- **Complete official empirical dataset:** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`CS-05_300_years_and_twins`, `horizons_summary`, `live_llm_evaluation`, `cross_cutting_v2_modules`).
- **Non-destructive cold archiving and causal graph:** [`core/world_history.py`](../../../../core/world_history.py#L60-L61) (`archived_events`, `archived_digests`) and [`core/world_history.py`](../../../../core/world_history.py#L223-L245) (`_archive_oldest_event`).
- **Logistic carrying capacity (`K = 260`):** [`core/kinship_engine.py`](../../../../core/kinship_engine.py#L45) (`max_population`) and [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L1140).
- **Multi-society engine and asynchronous lag:** [`core/multi_society_engine.py`](../../../../core/multi_society_engine.py#L204-L470) (`step_inter_society_cycle`) and [`core/multi_society_engine.py`](../../../../core/multi_society_engine.py#L667-L677) (`get_overview`).
- **Seed comparison and era migration:** [`core/services/era_world_service.py`](../../../../core/services/era_world_service.py) (`compare_civilization_seeds`, `switch_era`, `advance_era_coexistence`, `rollback_last_migration`).
- **Era deliberation guard and manifest (remediated):** [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L703-L704) + return payload [`#L912-L913`](../../../../core/multiscale_engine.py#L912-L913) vs. [`worlds/aethelgard_oakhaven_1200/manifest.json`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json#L7), with regression test in [`tests/test_bloque18_security_and_bugfixes.py`](../../../../tests/test_bloque18_security_and_bugfixes.py).
- **Historian forensic auditing and SQLite persistence:** [`core/world_historian.py`](../../../../core/world_historian.py#L549) (`reconstruct_event_dossier`) and [`memory/persistence.py`](../../../../memory/persistence.py#L78) (`SQLiteStateStore`).

---

## 6. Scientific References

1. **Braudel, F. (1958).** *Histoire et Sciences sociales: La longue durée*. Annales. Économies, Sociétés, Civilisations, 13(4), 725–753. [https://doi.org/10.3406/ahess.1958.2781](https://doi.org/10.3406/ahess.1958.2781)
2. **Gould, S. J. (1989).** *Wonderful Life: The Burgess Shale and the Nature of History* ("Replaying the tape of life" and counterfactual contingency). W. W. Norton & Company.
3. **Diamond, J. (1997).** *Guns, Germs, and Steel: The Fates of Human Societies* (Geography, technological diffusion, and uneven multi-society development). W. W. Norton & Company.
4. **Acemoglu, D., & Robinson, J. A. (2012).** *Why Nations Fail: The Origins of Power, Prosperity, and Poverty* (Open vs. closed institutions and secular divergence). Crown Business.
5. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves* (Combinatorial evolution and technological hybridization). Free Press.
6. **Page, S. E. (2006).** *Path Dependence*. Quarterly Journal of Political Science, 1(1), 87–115. [https://doi.org/10.1561/100.00000006](https://doi.org/10.1561/100.00000006)
7. **David, P. A. (1985).** *Clio and the Economics of QWERTY*. American Economic Review, 75(2), 332–337.
8. **Verhulst, P.-F. (1838).** *Notice sur la loi que la population suit dans son accroissement* (Logistic population dynamics and carrying capacity $K$). Correspondance Mathématique et Physique, 10, 113–121.
9. **Turchin, P., & Nefedov, S. A. (2009).** *Secular Cycles* (Multi-secular demographic oscillations). Princeton University Press.
10. **Henrich, J. (2015).** *The Secret of Our Success: How Culture Is Driving Human Evolution, Domesticating Our Species, and Making Us Smarter* (Cumulative cultural evolution and connected population size). Princeton University Press.
11. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5th ed.) (Adoption barriers and cultural resistance to external innovations). Free Press.
12. **Assmann, J. (2008).** *Communicative and Cultural Memory*. In A. Erll & A. Nünning (Eds.), *Cultural Memory Studies* (pp. 109–118). De Gruyter. [https://doi.org/10.1515/9783110207262.2.109](https://doi.org/10.1515/9783110207262.2.109)
13. **Nora, P. (1989).** *Between Memory and History: Les Lieux de Mémoire*. Representations, 26, 7–24. [https://doi.org/10.2307/2928520](https://doi.org/10.2307/2928520)
14. **Jaccard, P. (1912).** *The Distribution of the Flora in the Alpine Zone* (Jaccard index and distance for set dissimilarity). New Phytologist, 11(2), 37–50. [https://doi.org/10.1111/j.1469-8137.1912.tb05611.x](https://doi.org/10.1111/j.1469-8137.1912.tb05611.x)
15. **Hipp, R. D. (2020).** *SQLite Write-Ahead Logging (WAL) Architecture and Transactional Durability*. SQLite Technical Documentation. [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
16. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
17. **Templin, M. C. (1957).** *Certain Language Skills in Children* (*Type-Token Ratio*, TTR). University of Minnesota Press.
18. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press.

---

[⬅️ CS-04: 125-Year Horizon (5 Generations)](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [🏠 Longitudinal Studies Index](README.md) · [📚 Series V2 Index](../README.md) · [🏠 Main README](../../../../README.en.md)
