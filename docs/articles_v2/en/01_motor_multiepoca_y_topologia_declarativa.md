# Article V2-01 — From a Medieval World to a Universal Multi-Era Engine and 100% Declarative Topology

> ⬅️ [Back to main README](../../../README.en.md) · 📚 [Scientific Series v2 Index](README.md) · ▶️ [Article V2-02: Causal History and 7-Layer Continuity](02_historia_causal_percepciones_y_continuidad_generacional.md) · ⏳ [Longitudinal Case Studies (Aethelgard 90d → 300y)](estudios_longitudinales/README.md)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../01_motor_multiepoca_y_topologia_declarativa.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/01_motor_multiepoca_y_topologia_declarativa.md) · [🇩🇪 Deutsch](../de/01_motor_multiepoca_y_topologia_declarativa.md)
>
> **Series:** NPC Cognitive Lab v2.0 — Comprehensive Scientific Documentation (Article **V2-01** of 06)  
> **Audited architecture version:** Engine `ENGINE_VERSION = 2.0.0` · `SCHEMA_VERSION = 2` (Blocks `0–18`)  
> **Verification status:** `182/182` `pytest` tests passing · `all_invariants_ok = true` · Reproducible empirical dataset in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`, `twin_seed=7777`)

![Editorial cover of NPC Cognitive Lab v2.0 — Four historical civilizations operating on a single universal topological and cognitive substrate](../images/v2_01_portada_motor_multiepoca.jpg)

---

## Abstract

The first generation of **NPC Cognitive Lab** (*Aethelgard v40*, documented in [Series v1](../../articles/en/README.md)) demonstrated that decoupling 6-modal persistent memory, deterministic operational control (*Fast Decision Gate*), and socioeconomic dynamics from LLM inference allows simulating `205` autonomous agents over `91` days with `98.9%` token savings and `100%` factual accuracy. However, when extending the laboratory to secular timescales (decades and centuries) or comparing societies across distinct historical eras, an ontological limitation common to most generative-agent simulators emerged: **implicit coupling between the cognitive engine and a single fixed setting** (20 static medieval biomes, Silver Coins currency, hardcoded guild factions, and monolithic catalogs).

This first article of **Series v2** presents the foundational re-engineering that transforms the simulator into a **Universal Multi-Era Engine with 100% Declarative Topology** (`ENGINE_VERSION = 2.0.0`, `SCHEMA_VERSION = 2`). The architecture introduces a strict ontological separation across three independent planes: (1) a **Universal Engine** (`core/` and `memory/`) completely agnostic to historical era and geography; (2) declarative **Era Packages** ([`EraPackage`](../../../core/era_engine.py), `eras/*.json`) parameterizing currency, calendar, factions, inheritance regimes (`equal_split`, `primogeniture`, `communal_trust`), communication profiles (`0.85×` to `4.0×`, fidelity `78%–96%`), mobility profiles (`1.0×` to `6.0×`, weather resilience `10%–90%`), economic goods, and transition rules; and (3) **Declarative Territorial Packages** ([`worlds/<world_id>/`](../../../worlds/), loaded by [`core/world_loader.py`](../../../core/world_loader.py)) supporting **completely arbitrary cardinality** (`1..N` biomes, `0..E` passes, `1..M` locations, and `0..K` buildable plots), automatic bidirectional `neighbors ↔ passes` normalization, strict referential validation, and anti-*path traversal* confinement (`CWE-22`).

We empirically validate the engine across **4 canonical eras** (*Classical Antiquity 100 CE*, *Aethelgard 1200*, *Contemporary Era 2026*, *Helios Station 2500*) and **7 dynamically discovered territorial packages** (`39` biomes, `47` passes, `209` locations, `114` plots, and `257` NPCs in total, with topologies ranging from `2` to `20` biomes and from `5` to `162` locations without changing a single line of code). Furthermore, we demonstrate in live execution **continuous migration without identity loss** (`switch_era()` from `aethelgard_medieval` to `contemporary_2026`), **gradual regional coexistence** (`advance_era_coexistence()`: `2/20` adopted regions = `10%` versus `18/20` traditional regions after `5` years), **auditable rollback** (`rollback_last_migration()` preserving all `205/205` NPCs and an intact history), **hot topological expansion** (`add_biome`, `add_location`, `add_plot`), and **cross-era SQLite synchronization** (`H5`).

**Keywords:** *Multi-Era Engine, Civilization Simulation, Data-Driven Architecture, Declarative Spatial Topology, EraPackage, Continuous State Migration, Regional Coexistence, Agent-Based Modeling (ABM), Generative NPCs.*

---

## 1. Scientific Motivation: Why a Fixed World Blocks Emergent History

Much of contemporary research on LLM-based generative agents —from *Generative Agents / Smallville* [1] to *Project Sid* [2], *AgentSociety* [3], *Concordia* [4], and local testbeds such as *GARP* [5]— shares a recurring pattern documented in the systematic mapping study by Mian et al. (2026) covering `377` publications [6]: scenarios are built as **closed short-horizon dioramas** (hours, days, or a few weeks) in which the environment, institutions, resources, and map are fixed constants coupled to source code.

In our own **Series v1 (Aethelgard v40)**, that choice was pragmatic so we could first solve core memory and control challenges (6-modal cortex, bi-temporality, 5-channel RRF, and *Fast Decision Gating*). Yet once the scientific objective shifts to studying **emergent history across generations and centuries** —as pursued in classic historical agent-based modeling (*Sugarscape* [7], *Artificial Anasazi* [8], *Seshat* [9]) and formalized by the *ODD* protocol [10]—, a rigid world induces five structural pathologies:

1. **Ontological engine contamination (*Hardcoded Lore Leakage*):** if economy, governance, weather, or dialogue modules assume literal strings (`"valle"`, `"harina"`, `"Monedas de Plata"`, `"Taberna El Roble"`, `"gremio_artesanos"`), it becomes impossible to determine whether an emergent phenomenon (e.g., a price crisis followed by factional polarization) stems from universal cognitive dynamics or ad-hoc medieval rules.
2. **Territorial cardinality rigidity:** hardcoding constants such as *"20 biomes, 162 locations, 100 plots"* prevents the same engine from instantiating a compact port polis (`4` biomes, `12` locations), an isolated island enclave (`2` biomes, `5` locations), or an orbital station (`3` biomes, `6` locations), and prevents expanding a living world as its inhabitants colonize new territory.
3. **Impossibility of continuous cross-era evolution:** in a tightly coupled engine, switching eras forces a cold reset from scratch, destroying genealogies, bi-temporal memories, inherited reputations, and causal traces.
4. **Artificial instantaneous transitions:** in real history, technological and institutional shifts never occur instantaneously and uniformly across an entire territory; they diffuse spatially from urban hubs toward rural peripheries, producing **asymmetric coexistence** [11, 12].
5. **Persistence and schema-migration fragility:** when multiple eras and dynamically expanded topologies coexist, a SQLite store coupled to a single static catalog drops newly created biomes, desynchronizes market currency, or corrupts the calendar when reloading saves across eras.

### Design Principle of NPC Cognitive Lab v2.0

The v2 architecture addresses all five pathologies through a principle inspired by *Data-Driven Design* patterns in game engine engineering [13] and the formal separation of mechanism and content in *CoALA* [14] and *Concordia* [4]:

> **The cognitive and social engine must not know what century or planet it operates in.** Every era-dependent entity (currency, calendar, factions, inheritance, information channels, transport, staple goods, lexicon) is declared in an **`EraPackage`** (`eras/*.json`); every geography-dependent entity (biomes, passes, locations, plots, initial population) is declared in a **territorial package** (`worlds/<world_id>/`). The engine executes universal rules over both artifacts.

---

## 2. The Ontological Triangle of v2.0: Universal Engine, `EraPackage`, and `Scenario`

**Figure 1** summarizes the strict three-plane separation introduced in Block 1 and consolidated through Block 18. No core module (`WorldServer`, `GovernanceEngine`, `CityResourceMarket`, `ChronosWeatherEngine`, `KinshipEngine`, `WorldHistoryEngine`, `ScienceAndInventionEngine`, `WorldHistorian`) depends on fixed medieval constants anymore.

![Ontological Triangle of NPC Cognitive Lab v2.0 — Universal Engine, Eras, and Declarative Worlds](images/v2_01_fig01_arquitectura_universal_v2.svg)

*Figure 1. Overall architecture of the Universal Multi-Era Engine (`ENGINE_VERSION = 2.0.0`, `SCHEMA_VERSION = 2`): (1) Era Packages (`EraPackage` in `eras/*.json`), (2) 100% declarative Territorial Packages (`worlds/<id>/` with arbitrary cardinality and validation/security pipeline), (3) era-agnostic `WorldServer` facade (`569` lines), and operational layer for continuous migration, SQLite v2 persistence, and API/CLI/Web surfaces.*

### 2.1. Formal Data Model (`core/era_engine.py` and `core/spatial_topology.py`)

The Entity-Relationship diagram below mirrors the exact `dataclasses` defined in [`core/era_engine.py`](../../../core/era_engine.py#L35-L252), [`core/spatial_topology.py`](../../../core/spatial_topology.py#L20-L117), and [`core/world_catalog.py`](../../../core/world_catalog.py):

```mermaid
erDiagram
    EraPackage ||--|| CurrencySpec : "defines currency"
    EraPackage ||--|| CalendarSpec : "defines calendar"
    EraPackage ||--o{ Scenario : "parameterized by"
    EraPackage ||--o{ MigrationRecord : "transitions via"
    Scenario ||--|{ BiomeNode : "contains 1..N"
    BiomeNode ||--o{ SpatialPass : "connects 0..E"
    BiomeNode ||--|{ LocationSpace : "hosts 1..M"
    BiomeNode ||--o{ BuildablePlot : "offers 0..K"

    EraPackage {
        string era_id PK
        string version
        string name
        dict factions
        list institutions
        list professions
        dict starting_technologies
        dict communication_mobility
        dict social_norms
        dict lexicon
        dict economy_config
        dict compatible_transitions
    }
    CurrencySpec {
        string name
        string symbol
        string unit_label
        float exchange_scale_vs_silver
    }
    CalendarSpec {
        int ticks_per_day
        int days_per_year
        int start_year
        string year_suffix
        string era_label
    }
    Scenario {
        string scenario_id PK
        string era_id FK
        string mode
        int start_year
        int seed
        string demography_mode
        string society_id
        string hub_biome_id
    }
    BiomeNode {
        string id PK
        string name
        dict coords_2d
        string refuge_location_id
        string terrain_type
        float temperature_offset
        dict climate_weights
        list neighbors
    }
    SpatialPass {
        string id PK
        string from_biome FK
        string to_biome FK
        string pass_type
        float distance_km
        list blocked_by
    }
    LocationSpace {
        string id PK
        string name
        string region FK
        string space_type
        string owner_npc
        int capacity
    }
    BuildablePlot {
        string id PK
        string name
        string region FK
        int area_m2
        int required_wood
        int required_stone
        bool is_constructed
    }
    MigrationRecord {
        string migration_id PK
        string from_era_id
        string to_era_id
        int applied_tick
        string compatibility_mode
        bool reversible
    }
```

### 2.2. Deterministic Resolution of Factions, Lexicon, and Economic Context

Instead of scattered `if/elif` branches throughout the codebase, [`EraPackage`](../../../core/era_engine.py#L92-L187) encapsulates four universal mechanisms consumed polymorphically by every subsystem:

1. **Deterministic faction assignment ([`assign_faction_for_role()`](../../../core/era_engine.py#L125-L148)):** evaluates in cascade (a) occupational keyword matches (`role_keywords`), (b) preferred biomes with an exclusion list (`biome_defaults` / `biome_exclude_role_keywords`, e.g., avoiding classifying coastal bakers as customs officers), and (c) the faction flagged as `is_default`. Thus, the exact same algorithm assigns a `100 CE` potter to `colegio_artesanos`, a `1200` baker to `gremio_artesanos`, a `2026` engineer to `sindicato_tecnico`, and a `2500` biotechnologist to `cuerpo_ingenieria_orbital`.
2. **Communication profile projection ([`get_communication_profile()`](../../../core/era_engine.py#L156-L171)):** automatically derives from `communication_mobility.channels` whether the era supports instantaneous inter-regional broadcast (`cross_region_enabled`), how many topological hops each news pulse traverses (`max_hops_per_pulse ∈ {1, 2, 4}`), and transmission fidelity against rumor distortion (`fidelity ∈ {0.78, 0.88, 0.96}`).
3. **Mobility profile projection ([`get_travel_profile()`](../../../core/era_engine.py#L173-L186)):** computes travel speed multiplier (`speed_multiplier`), cost factor (`cost_factor`), and **weather resilience** (`weather_resilience ∈ [0.10, 0.90]`), which physically attenuates route-blockage probabilities inside `get_spatial_map()` according to the era's infrastructure.
4. **Lexicon and currency injection ([`era_terms()`](../../../core/era_engine.py#L853-L874)):** exposes `world_name`, `settlement_name`, `currency_symbol`, `currency_name`, `assembly_label`, `social_hub_label`, and `guild_label` to the simulation, economy, kinship, and service engines, complemented by the era context (`era_id`/`era_name`/`currency_name`) injected into prompts in [`core/llm_client.py`](../../../core/llm_client.py#L915-L919), `CityResourceMarket`, and Historian reports.

---

## 3. The 4 Canonical Eras and Their Real Operational Profiles

The [`EraRegistry`](../../../core/era_engine.py#L730-L850) dynamically discovers any JSON file placed inside [`eras/`](../../../eras/) —taking precedence over built-in constructors, which allows introducing new eras such as the Industrial Revolution or a Martian colony without modifying Python code. The four canonical eras verified in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`CS-00_baseline.universal_eras_inventory`) span a civilizational arc of **2,400 years**:

| Operational Dimension | Classical Antiquity (`antiquity_100ce`) | High Middle Ages (`aethelgard_medieval`) | Contemporary Era (`contemporary_2026`) | Orbital Era (`future_2500`) |
| :--- | :---: | :---: | :---: | :---: |
| **Default scenario** | `ostia_nova_100ce` | `aethelgard_oakhaven_1200` | `metropolis_nova_2026` | `estacion_helios_2500` |
| **Start year / Suffix** | `100 CE` (`d. C.`) | `1200 CE` (`d. C.`) | `2026` *(no suffix)* | `2500 OE` (`E.O.`, Orbital Era) |
| **Currency (`CurrencySpec`)** | Denarii (`DN`) | Silver Coins (`MP`) | Euros (`EUR`) | Solar Credits (`CS`) |
| **Governance (`social_norms`)** | `senado_y_asamblea_civica` | `asamblea_comunal_gremial` | `consejo_municipal_abierto` | `asamblea_participativa_digital` |
| **Inheritance regime** | `equal_split` | `primogeniture` | `equal_split` | `communal_trust` |
| **Mandatory apprenticeship** | Yes (`apprenticeship_required`) | Yes (`apprenticeship_required`) | No | No |
| **Factions (4 per era)** | `colegio_artesanos`, `mercaderes_maritimos`, `senado_patricio`, `escuela_filosofica` | `gremio_artesanos`, `camara_mercantil`, `guardia_comarcal`, `circulo_erudito` | `sindicato_tecnico`, `camara_empresarial`, `ayuntamiento_civico`, `consorcio_academico` | `cuerpo_ingenieria_orbital`, `consorcio_suministros_solares`, `asamblea_estacion_helios`, `instituto_ciencia_abierta` |
| **Communication channels** | `oral`, `heraldo_foro`, `rollo_papiro`, `correo_maritimo` | `oral`, `mensajero_a_pie`, `correo_a_caballo`, `pergamino_manuscrito` | `oral`, `red_digital`, `prensa_local`, `publicacion_cientifica_abierta` | `oral`, `red_cuantica_estacion`, `repositorio_abierto_orbital` |
| **Diffusion / Hops / Fidelity** | `0.85×` · `1` hop · `78%` | `1.00×` · `1` hop · `78%` | `2.40×` · `4` hops · `96%` | `4.00×` · `4` hops · `96%` |
| **Inter-regional diffusion** | No (local adjacency only) | No (local adjacency only) | **Yes (`cross_region=True`)** | **Yes (`cross_region=True`)** |
| **Transport modes** | `a_pie`, `carro_bueyes`, `trirreme_mercante` | `a_pie`, `carreta`, `caballo`, `goleta_costera` | `metro_urbano`, `vehiculo_electrico`, `ferrocarril`, `buque_portacontenedores` | `capsula_maglev`, `lanzadera_orbital` |
| **Speed / Cost / Weather resil.** | `1.0×` · `1.20` · **`10%`** | `1.2×` · `1.00` · **`25%`** | `3.0×` · `0.55` · **`75%`** | `6.0×` · `0.35` · **`90%`** |
| **JSON manifest on disk** | [`antiquity_100ce.json`](../../../eras/antiquity_100ce.json) (`7,850 B`) | [`aethelgard_medieval.json`](../../../eras/aethelgard_medieval.json) (`7,991 B`) | [`contemporary_2026.json`](../../../eras/contemporary_2026.json) (`7,939 B`) | [`future_2500.json`](../../../eras/future_2500.json) (`7,077 B`) |

**Figure 2** visualizes the real `CS-00` baseline profiles across the four canonical eras (Panel A) alongside the cardinality distribution of the seven declarative worlds loaded from [`worlds/`](../../../worlds/) (Panel B).

![Operational Profiles of 4 Eras and Real Cardinality of the 7 Declarative Worlds](images/v2_01_fig02_comparativa_4_epocas_7_mundos.svg)

*Figure 2. Panel A: empirical comparison of travel speed (`1.0×–6.0×`), social diffusion (`0.85×–4.0×`), weather resilience (`10%–90%`), and transmission fidelity (`78%–96%`) across the four canonical eras. Panel B: actual counts (biomes, passes, locations, plots, NPCs) dynamically discovered across the 7 JSON packages in `worlds/` (`seed=2026`).*

### Direct Impact on Emergent Dynamics

Notice that these parameters are **not merely cosmetic** — they measurably alter the simulator's operational equations:
- In `antiquity_100ce` and `aethelgard_medieval`, the absence of inter-regional broadcast media (`max_hops_per_pulse = 1`, `fidelity = 0.78`) fosters local rumor fragmentation, divergent perceptions, and logistical bottlenecks whenever a storm severs a pass (`weather_resilience = 0.10–0.25`), exactly as observed in the `CS-01` causal dossier.
- In `contemporary_2026` and `future_2500`, digital and quantum networks (`max_hops_per_pulse = 4`, `fidelity = 0.96`, `cross_region_enabled = True`) accelerate scientific and institutional diffusion by up to `4×`, while high weather resilience (`75%–90%`) and the `communal_trust` inheritance regime of *Helios Station* fundamentally reshape intergenerational wealth accumulation.

---

## 4. 100% Declarative Spatial Topology and Arbitrary Cardinality (`1..N`, `1..M`, `0..K`)

Up to Block 9, although eras were already decoupled, Aethelgard still retained partially coupled spatial constants (`20` biomes inside `SpatialTopologyNetwork.BIOMES` and fixed location/plot lists). In **Block 10**, full decoupling was achieved via two core modules: [`core/world_loader.py`](../../../core/world_loader.py) and the refactoring of [`core/spatial_topology.py`](../../../core/spatial_topology.py) into per-world instances (`ws.topology`).

### 4.1. Anatomy of a Territorial Package (`worlds/<world_id>/`)

Each world or neighboring society is defined by a self-contained directory under [`worlds/`](../../../worlds/) (or a single consolidated file `worlds/<world_id>.json`):

```text
worlds/<world_id>/
├── manifest.json     # scenario_id, era_id, society_id, mode, start_year, hub_biome_id, initial_events
├── biomes.json       # { "biomes": [1..N BiomeNode], "passes": [0..E SpatialPass] }
├── locations.json    # [1..M LocationSpace] with region, space_type, owner_npc, capacity
├── plots.json        # [0..K BuildablePlot] with region, area_m2, required_wood/stone, cost_silver
└── npcs.json         # Initial population (or relative `npcs_file` reference to shared catalog)
```

As a minimal reproducible example, [`worlds/estacion_helios_2500/manifest.json`](../../../worlds/estacion_helios_2500/manifest.json) requires just `20` lines of JSON to bootstrap a complete orbital civilization with `3` biomes, `3` passes, `6` locations, `1` plot, and `8` NPCs:

```json
{
  "scenario_id": "estacion_helios_2500",
  "era_id": "future_2500",
  "society_id": null,
  "name": "Estación Helios (Año 2500)",
  "mode": "independent",
  "start_year": 2500,
  "seed": 42,
  "demography_mode": "lab",
  "hub_biome_id": "anillo_biodomo",
  "use_default_aethelgard_catalog": false,
  "initial_events": [
    {
      "event_type": "founding",
      "summary": "Inicio del ciclo orbital 2500 en la Estación Helios.",
      "region": "anillo_biodomo"
    }
  ]
}
```

### 4.2. Discovery Pipeline, Security Confinement, and Referential Validation

Loading arbitrary territorial packages from disk introduces two classic engineering risks: **referential inconsistency** (locations, plots, or NPCs pointing to nonexistent biomes, or asymmetric adjacencies) and ***path traversal* vulnerabilities (`CWE-22`)** [15] if a malicious HTTP or CLI parameter requests `world_id = "../../etc/passwd"`. [`core/world_loader.py`](../../../core/world_loader.py#L41-L253) enforces a deterministic five-stage pipeline:

```mermaid
flowchart TD
    A["world_id request (API / CLI / EraRegistry)"] --> B["_validate_safe_world_id()"]
    B -->|"Contains '/', '\\', '..', ':', NUL, or escapes realpath(WORLDS_DIR)"| ERR1["Blocked ValueError (Anti-Path-Traversal H3)"]
    B -->|"Valid confined path"| C["_read_json_cached() keyed by path::mtime"]
    C --> D["_normalize_biomes_and_passes()"]
    D -->|"Bidirectionally syncs neighbors <-> passes and derives missing edges"| E["validate_world_package()"]
    E -->|"0 biomes, 0 locations, duplicate IDs, or broken FK in pass/location/plot/npc"| ERR2["ValueError with exhaustive error list"]
    E -->|"100% valid integrity"| F["Fresh immutable copy -> Scenario + SpatialTopologyNetwork(ws.topology)"]
```

Four design properties stand out in this pipeline:
1. **Clean-copy cache isolation ([`_read_json_cached()`](../../../core/world_loader.py#L25-L33)):** the raw JSON string is cached under key `path::mtime` and each call returns a freshly deserialized tree via `json.loads()`, preventing cross-mutation between Twin Worlds (`seed=2026` vs. `seed=7777`) while automatically detecting on-disk edits.
2. **Strict confinement via `os.path.realpath` and `os.path.commonpath` ([`_validate_safe_world_id()`](../../../core/world_loader.py#L167-L184)):** hardened in Block 18 (`H3`), blocking escapes via slashes, Windows drive letters, null bytes, or symlinks outside `WORLDS_DIR`.
3. **Bidirectional `neighbors ↔ passes` normalization ([`_normalize_biomes_and_passes()`](../../../core/world_loader.py#L125-L164)):** if an author only declares `neighbors` in `biomes.json`, the loader automatically derives symmetric `SpatialPass` edges; if explicit passes with climatic rules (`blocked_by`) are declared, it completes the `neighbors` adjacency lists at both endpoints.
4. **Zero fixed counts in [`validate_world_package()`](../../../core/world_loader.py#L55-L122):** it enforces only `len(biomes) >= 1`, `len(locations) >= 1`, identifier uniqueness, and foreign-key referential integrity (`pass.from/to_biome ∈ biome_ids`, `location.region ∈ biome_ids`, `plot.region ∈ biome_ids`, `npc.residence_id/workplace_id ∈ loc_ids`). A world with `1` biome and `0` plots is just as valid as Aethelgard with `20` biomes and `100` plots.

### 4.3. Empirical Catalog of the 7 Verified Territorial Packages (`CS-00`)

Upon running the longitudinal baseline (`CS-00`, `4,269.35 ms` comprehensive audit including instantiation of all eras), [`EraRegistry.list_worlds_summary()`](../../../core/era_engine.py#L790-L792) dynamically discovers and validates all **7 declarative packages** active in the repository:

| `world_id` | Era (`era_id`) | Mode | Hub (`hub_biome_id`) | Biomes | Passes | Locations | Plots | NPCs | Territorial Profile |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`aethelgard_oakhaven_1200`** | `aethelgard_medieval` | `continuous` | `valle` | **`20`** | **`30`** | **`162`** | **`100`** | **`205`** | Full reference scenario (92 families, 205 unique roles, 11 initial marriages) |
| **`ostia_nova_100ce`** | `antiquity_100ce` | `continuous` | `foro_ciudad` | `4` | `4` | `12` | `3` | `12` | Mediterranean port polis (ceramics, bronze, senate, and papyrus library) |
| **`metropolis_nova_2026`** | `contemporary_2026` | `independent` | `distrito_central` | `4` | `4` | `10` | `2` | `10` | Contemporary city with zero medieval dependencies (electric metro, labs, park) |
| **`estacion_helios_2500`** | `future_2500` | `independent` | `anillo_biodomo` | `3` | `3` | `6` | `1` | `8` | Orbital station with biodomes, fusion laboratories, and quantum networks |
| **`soc_forja_alta`** | `aethelgard_medieval` | `continuous` | `ciudadela_forja` | `3` | `2` | `7` | `3` | `8` | Mountainous neighboring society: metallurgy, blast furnaces, and deep mining |
| **`soc_valle_fluvial`** | `aethelgard_medieval` | `continuous` | `ribera_canales` | `3` | `3` | `7` | `3` | `8` | Agrarian neighboring society: irrigation canals, watermills, and agronomy |
| **`soc_isla_bruma`** | `aethelgard_medieval` | `continuous` | `rada_bruma` | `2` | `1` | `5` | `2` | `6` | Isolated island neighboring society: navigation, astronomy, and marine preservation |
| **Total ecosystem (`7` worlds)** | **4 eras** | — | — | **`39`** | **`47`** | **`209`** | **`114`** | **`257`** | **Verified range: `2–20` biomes · `1–30` passes · `5–162` locations · `1–100` plots** |

In the protagonist scenario **`aethelgard_oakhaven_1200`**, the distribution of its `162` locations across `20` biomes reflects the organic heterogeneity of the central valley and its peripheries (`valle`: `14`, `lago`: `13`, `isla`: `12`, `cantera`: `11`, `granja`: `11`, `costa`: `11`, `volcan`: `11`, `bosque`: `10`, `montana`: `10`, `pantano`: `10`, `desierto`: `10`, `subterraneo`: `10`, `fiordos`: `4`, `tundra`: `4`, `monolitos`: `4`, `estepa`: `4`, `canon`: `4`, `ceniza`: `3`, `delta`: `3`, `selva`: `3`).

### 4.4. Dual Backward Compatibility, Hot Expansion, and Cross-Era SQLite Persistence

To avoid breaking any of the 36 GET / 36 POST routes inherited from Series v1 or their regression suites, [`SpatialTopologyNetwork`](../../../core/spatial_topology.py#L147-L185) uses the [`_ClassOrInstanceMethod`](../../../core/spatial_topology.py#L147-L155) descriptor:
- When invoked on a concrete instance (`ws.topology.find_travel_route(...)`), BFS routing operates strictly over that world's or society's dynamic graph.
- When legacy v1 code calls `SpatialTopologyNetwork.find_travel_route(...)` on the class, it transparently resolves the default catalog loaded from `worlds/aethelgard_oakhaven_1200/biomes.json`.

Moreover, topology is **not frozen after startup**. A live running world can grow dynamically via [`add_biome_to_world()`](../../../core/services/era_world_service.py#L359-L364), [`add_location_to_world()`](../../../core/services/era_world_service.py#L367-L383), and [`add_plot_to_world()`](../../../core/services/era_world_service.py#L386-L403), automatically synchronizing the microclimate engine (`ws.chronos.sync_biome(node.id)`). Thanks to **Block 18 Hardening H5** in [`memory/persistence.py`](../../../memory/persistence.py) (verified by `test_h5_cross_era_sqlite_syncs_market_calendar_and_expanded_topology` in [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py#L289-L350)), saving a `future_2500` world containing a hot-expanded biome (`orbita_baja`) and reloading it onto a server initialized in `aethelgard_medieval` fully reconstructs:
- The era (`future_2500`), calendar (`ticks_per_day`, `days_per_year`), and market currency (`CS`).
- Hot-expanded biomes and passes (`ws.topology`) alongside dynamically created locations and plots.
- Full integrity of active and archived events (confirmed in `CS-01` Day 75 at `1,676.0 KB` with `invariant_ok = true`, and in `CS-05` Year `1500` with `3,100` total events and `1,900` archived events intact across a SQLite round-trip).

---

## 5. Continuous Cross-Era Migration, Regional Coexistence, and Auditable Rollback

One of the most demanding requirements of the multi-era specification (PFC §§6.3 and 8.1–8.2) is enabling **a single civilization to evolve from one era to another without losing identity, family bonds, memory, or history**, avoiding both destructive cold resets and unrealistic instantaneous map-wide switches.

![Illustration of Gradual Regional Coexistence — Modernized core connected to traditional peripheral regions](../images/v2_01_coexistencia_regional.jpg)

*Figure 3. Conceptual illustration of Gradual Regional Coexistence implemented in `switch_era()` and `advance_era_coexistence()`: the central hub (`hub_biome_id`) adopts the new era first while peripheral regions preserve traditional architecture, institutions, and practices until progressively reached by the spatial diffusion wave.*

### 5.1. Coordinated Transition, Diffusion, and Rollback Algorithm (`core/services/era_world_service.py`)

The sequence diagram below traces the exact coordination under `ws.state_lock` across the six engine subsystems during the full migration (`switch_era`), regional diffusion (`advance_era_coexistence`), and auditable rollback (`rollback_last_migration`) cycle:

```mermaid
sequenceDiagram
    participant Caller as "API / CLI / Evaluator"
    participant Svc as "era_world_service"
    participant Reg as "EraRegistry"
    participant Gov as "GovernanceEngine"
    participant Env as "Chronos + Market + Narrative"
    participant Hist as "WorldHistoryEngine"

    Caller->>Svc: switch_era(ws, "contemporary_2026", force=True)
    Svc->>Reg: get_era("contemporary_2026") + evaluate_compatibility()
    Reg-->>Svc: faction_map (4 -> 4) + mode="transition_rule"
    Svc->>Gov: remap_factions_for_era(target_era, faction_map, npcs, locs)
    Gov-->>Svc: remapped = 205 NPCs (0 orphans)
    Svc->>Env: configure_calendar() + set_era_context(EUR) + refresh_for_world()
    Svc->>Svc: Create MigrationRecord(reversible=True) + init era_coexistence (hub="valle")
    Svc->>Hist: record_event("era_transition", metadata=coexistence)
    Svc-->>Caller: success=True, integration_progress=0.05 (1/20)

    Caller->>Svc: advance_era_coexistence(ws, years=5)
    Svc->>Svc: Promote traditional regions -> adopted_regions ("cantera")
    Svc->>Hist: record_event("cultural_shift", integration_progress=0.10)
    Svc-->>Caller: adopted=["valle","cantera"], traditional=18 regions

    Caller->>Svc: rollback_last_migration(ws)
    Svc->>Reg: get_era(last.from_era_id = "aethelgard_medieval")
    Svc->>Gov: remap_factions_for_era(aethelgard_medieval)
    Svc->>Env: Restore calendar + MP + pop(MigrationRecord)
    Svc->>Hist: record_event("era_transition", "Auditable rollback")
    Svc-->>Caller: success=True, restored_era="aethelgard_medieval", npcs=205
```

### 5.2. Live Empirical Validation on All 205 NPCs of Aethelgard

In the cross-cutting block `cross_cutting_v2_modules.era_migration_and_rollback` of [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json), we executed the complete protocol on Aethelgard (`seed=2026`). **Figure 4** details the step-by-step verified state alongside the real map of its `20` biomes and `162` locations at instant `T2`:

![Real Empirical Trace of switch_era Migration, Regional Coexistence, and Rollback](images/v2_01_fig03_migracion_coexistencia_rollback.svg)

*Figure 4. Verified empirical results of `switch_era("contemporary_2026")` → `advance_era_coexistence(years=5)` → `rollback_last_migration()` over all `205` inhabitants and `20` biomes of Aethelgard (`data/v2_aethelgard_longitudinal_report.json`).*

The verified outcomes from this run establish five formal guarantees:
1. **Guard against incompatible jumps:** [`EraRegistry.evaluate_compatibility()`](../../../core/era_engine.py#L833-L850) checks whether an explicit rule exists in `source_era.compatible_transitions`. Attempting an undeclared transition with `force=False` causes `switch_era()` to block cleanly with `mode = "manual_configuration_required"`, preventing silent state corruption.
2. **Deterministic faction remapping with zero orphaned agents:** the declared transition `aethelgard_medieval → contemporary_2026` applies the `faction_map` dictionary (`gremio_artesanos → sindicato_tecnico`, `camara_mercantil → camara_empresarial`, `guardia_comarcal → ayuntamiento_civico`, `circulo_erudito → consorcio_academico`), simultaneously updating `GovernanceEngine` and the `ag.sheet.institutions.factions` sheets of all hydrated agents.
3. **Genuine regional coexistence (core → periphery diffusion):** at the moment of migration (`T1`), only the central hub (`hub_biome_id = "valle"`, `14` locations) adopts the new era (`integration_progress = 0.05`). After simulating `5` years of diffusion (`T2`), the neighboring biome `cantera` (`11` locations) joins the modern regime (`integration_progress = 0.10`, `25/162` locations), while the remaining `18` peripheral regions (`137/162` locations) keep medieval practices alive, emitting a verifiable `cultural_shift` event in `WorldHistoryEngine`. This dynamic quantitatively models the classical heterogeneous spatial diffusion of Hägerstrand [11] and Rogers [12].
4. **Complete identity preservation (`205/205` NPCs):** neither the forward transition nor `rollback_last_migration()` erases a single inhabitant, episodic memory, family tie, or bi-temporal record.
5. **Forensic auditability of rollback:** rollback restores `aethelgard_medieval`, the `MP` currency, calendar, and market, yet **never erases history**: it appends a new `era_transition` event explicitly documenting the rollback of migration `mig_*`, preserving the historical record as an *append-only* ledger auditable by the World Historian.

---

## 6. Operational Surfaces (REST API, CLI, Web) and Reproducibility

The multi-era declarative architecture is exposed uniformly across all three interfaces of the project while maintaining **strict backward parity** with Series v1 (`36 GET + 36 POST` in v1 plus `14 GET + 10 POST` in v2 defined in [`core/api_routes.py`](../../../core/api_routes.py)):

| Interface | Entry Point / Command | Operational Function |
| :--- | :--- | :--- |
| **REST API (Read)** | `GET /api/v2/era` | Auditable state of `EraPackage`, `Scenario`, communication/mobility profiles, coexistence, and `MigrationRecord` stack |
| **REST API (Read)** | `GET /api/v2/worlds` | Dynamically discovered catalog under `worlds/` with real counts (`biomes`, `passes`, `locations`, `plots`, `NPCs`) |
| **REST API (Write)** | `POST /api/v2/era/switch` | Executes continuous migration (`target_era_id`, `force`, `reason`) or rollback (`rollback: true`) under `state_lock` |
| **REST API (Write)** | `POST /api/v2/world/reset` | Resets the server in-place to any `era_id` / `scenario_id` / `demography_mode` / `world_seed` while preserving `llm_client` |
| **CLI / Startup** | `python server.py --era <id> --world <id> --seed <N> --mode <mode>` | Starts the web server directly in any of the 4 eras or 7 worlds with a fixed seed |
| **Interactive CLI** | `/era`, `/era switch <id>`, `/world`, `/world reset <id>` | Terminal inspection, era switching, and world loading ([`main.py`](../../../main.py), `175` lines) |
| **Web Studio** | [`web/cartography_engine.js`](../../../web/cartography_engine.js) + [`web/index.html`](../../../web/index.html) | Dynamic SVG vector map automatically adapting to any `1..N` biome and `0..E` pass topology |

### Exact Reproducibility Protocol

Any researcher can reproduce end-to-end every metric, table, and trace in this article with no specialized hardware or cloud dependencies:

```bash
# 1. Validate all 182 regression tests (35 modules; the 2 ONNX modules run isolated on Windows)
python -m pytest tests --ignore=tests/test_phase2_research.py --ignore=tests/test_phase8_health_justice_and_eval.py -q
python -m pytest tests/test_phase2_research.py -q
python -m pytest tests/test_phase8_health_justice_and_eval.py -q

# 2. Reproduce the official longitudinal dataset (deterministic mode: ~28 s)
python -u -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777

# 3. Optional: reproduce with live paired evaluation against an OpenAI-compatible endpoint (FreeLLMAPI / LM Studio)
# (Windows PowerShell)
$env:NPC_LLM_API_KEY="<your_local_token>"
python -u -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777 --use-live-llm --llm-endpoint http://127.0.0.1:31415/v1 --llm-primary-model command-a --llm-fast-model command-r7b
```

---

## 7. Discussion, Known Limitations, and Connection to Series v2

Transitioning from a fixed medieval world to a universal declarative engine raises empirical considerations and limitations worth stating transparently:

1. **Population-density parity across scenarios:** whereas `aethelgard_oakhaven_1200` ships with `205` intricately biographed NPCs and `162` locations, the three alternative scenarios (`ostia_nova_100ce`, `metropolis_nova_2026`, `estacion_helios_2500`) and three neighboring societies are distributed as *compact starter packages* (`6–12` NPCs) intended for agile mechanism testing and demographic growth; any long-term demographic study on them can scale initial population purely by editing their `npcs.json` files without touching the engine.
2. **List-ordered regional coexistence:** in the current version, [`advance_era_coexistence()`](../../../core/services/era_world_service.py#L147-L187) promotes traditional regions in deterministic territorial-catalog order; a natural future extension is weighting the diffusion wave directly by BFS geodesic distance in `ws.topology` and bilateral trade volume between biomes.
3. **Bridge to subsequent articles in Series v2:**
   - **[V2-02](02_historia_causal_percepciones_y_continuidad_generacional.md)** dissects how the `WorldHistoryEngine` causal graph, divergent social perceptions (propaganda/rumors), and 7-layer generational continuity (regime-based inheritance without cloning `SkillLibrary`, monuments with authorship forgetting, and institutional evolution) operate atop this universal engine.
   - **[V2-03](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md)** covers 3-layer autonomous science, composable invention, and the physical-rules DSL sandbox.
   - **[V2-04](04_simulacion_multiescala_transiciones_y_multi_sociedad.md)** examines multiscale simulation (`tick → century`), temporal cadence invariance (`53×week == 1×year`), and the multi-society ecosystem across `soc_forja_alta`, `soc_valle_fluvial`, and `soc_isla_bruma`.
   - **[V2-05](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** and **[V2-06](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md)** document respectively the **World Historian (§16)** (`14/14` live `llm_verified` chronicles accepted with `grounding = 1.00`) and forensic security hardening alongside PFC §18 evaluation.
   - In parallel, the **[Aethelgard Longitudinal Sub-Series (`CS-00`–`CS-05`)](estudios_longitudinales/README.md)** applies this engine from `T=0` and `90 days` (direct comparison with Series v1) up to `300 years` and Twin Worlds.

---

## 8. Bibliographic References, Source Code, and Datasets

### 8.1. Scientific and Technical Literature

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* UIST 2023 / arXiv:2304.03442. https://arxiv.org/abs/2304.03442
2. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
3. **Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691
4. **Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., Cunningham, W. A., Osindero, S., Karmon, D., & Leibo, J. Z. (Google DeepMind, 2023).** *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia.* arXiv:2312.03664. https://arxiv.org/abs/2312.03664
5. **Molino et al. (2026).** *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine.* arXiv:2611.11064. https://arxiv.org/abs/2611.11064
6. **Mian et al. (2026).** *LLM-Based NPCs in Video Games: A Systematic Mapping Study.* arXiv:2611.05427. https://arxiv.org/abs/2611.05427
7. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up.* Brookings Institution Press / MIT Press. https://mitpress.mit.edu/9780262550253/growing-artificial-societies/
8. **Dean, J. S., Gumerman, G. J., Epstein, J. M., Axtell, R. L., Swedlund, A. C., Parker, M. T., & McCarroll, S. (2000).** *Understanding Anasazi Culture Change Through Agent-Based Modeling.* In T. A. Kohler & G. J. Gumerman (Eds.), *Dynamics in Human and Primate Societies* (pp. 179–205). Oxford University Press / Santa Fe Institute. https://www.pnas.org/doi/10.1073/pnas.092080799
9. **Turchin, P., Currie, T. E., Whitehouse, H., François, P., Feeney, K., Mullins, D., Hoyer, D., Collins, C., Grohmann, S., Savage, P., Mendel-Gleason, G., Turner, E., Dupeyron, A., Cioni, E., McMahon, J., & Spencer, C. (2018).** *Quantitative Historical Analysis Uncovers a Single Dimension of Complexity That Structures Global Variation in Human Social Organization (Seshat Global History Databank).* PNAS, 115(2), E144–E151. https://doi.org/10.1073/pnas.1708800115
10. **Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., Edmonds, B., Ge, J., Giske, J., Groeneveld, J., Johnston, A. S. A., Milles, A., Nabe-Nielsen, J., Polhill, J. G., Radchuk, V., Rohwäder, M.-S., Stillman, R. A., Thiele, J. C., & Ayllón, D. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models: A Second Update to Improve Clarity, Replication, and Structural Realism.* Journal of Artificial Societies and Social Simulation (JASSS), 23(2), 7. https://doi.org/10.18564/jasss.4259
11. **Hägerstrand, T. (1967).** *Innovation Diffusion as a Spatial Process.* (Trans. A. Pred). University of Chicago Press.
12. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5th ed.). Free Press / Simon & Schuster.
13. **Nystrom, R. (2014).** *Game Programming Patterns* (Chapters *Type Object*, *Component*, and *Bytecode / Data-Driven Architecture*). Genever Benning. https://gameprogrammingpatterns.com/
14. **Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023).** *CoALA: Cognitive Architectures for Language Agents.* Transactions on Machine Learning Research (TMLR) / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
15. **MITRE Corporation (2024–2026).** *CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal').* Common Weakness Enumeration. https://cwe.mitre.org/data/definitions/22.html
16. **Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024).** *Generative Agent Simulations of 1,000 People.* arXiv:2411.10109. https://arxiv.org/abs/2411.10109
17. **Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024).** *Large Language Models and Games: A Survey and Roadmap.* IEEE Transactions on Games / arXiv:2402.18659. https://arxiv.org/abs/2402.18659
18. **Newman, M. E. J. (2018).** *Networks* (2nd ed.). Oxford University Press. https://doi.org/10.1093/oso/9780198805090.001.0001
19. **Hipp, D. R. / SQLite Consortium.** *Write-Ahead Logging (WAL) & Atomic Commit in SQLite.* https://www.sqlite.org/wal.html

### 8.2. Direct Traceability to Source Code, Manifests, and Laboratory Datasets

- **Multi-Era Engine and Era Registry:** [`core/era_engine.py`](../../../core/era_engine.py) (`CurrencySpec`, `CalendarSpec`, `BiomeSpec`, `EraPackage`, `Scenario`, `MigrationRecord`, `EraRegistry`, `era_terms`, `build_locations_and_plots_from_scenario`).
- **Declarative World Loader and Validator:** [`core/world_loader.py`](../../../core/world_loader.py) (`discover_world_ids`, `_validate_safe_world_id`, `_normalize_biomes_and_passes`, `validate_world_package`, `load_world_package`, `list_worlds_summary`).
- **Dynamic Spatial Graph (`1..N` biomes, `0..E` passes):** [`core/spatial_topology.py`](../../../core/spatial_topology.py) (`BiomeNode`, `SpatialPass`, `_ClassOrInstanceMethod`, `SpatialTopologyNetwork`).
- **Migration, Coexistence, Rollback, and Hot-Expansion Service:** [`core/services/era_world_service.py`](../../../core/services/era_world_service.py) (`get_era_status`, `switch_era`, `advance_era_coexistence`, `rollback_last_migration`, `add_biome_to_world`, `add_location_to_world`, `add_plot_to_world`, `reset_world_to_era`).
- **Server Facade, API Routes, and Cross-Era Persistence:** [`core/world_server.py`](../../../core/world_server.py) (`569` L), [`core/api_routes.py`](../../../core/api_routes.py), [`memory/persistence.py`](../../../memory/persistence.py) (`SQLiteStateStore`), [`web/cartography_engine.js`](../../../web/cartography_engine.js).
- **Manifests of the 4 Canonical Eras:** [`eras/antiquity_100ce.json`](../../../eras/antiquity_100ce.json), [`eras/aethelgard_medieval.json`](../../../eras/aethelgard_medieval.json), [`eras/contemporary_2026.json`](../../../eras/contemporary_2026.json), [`eras/future_2500.json`](../../../eras/future_2500.json).
- **Territorial Packages of the 7 Declarative Worlds:** [`worlds/aethelgard_oakhaven_1200/`](../../../worlds/aethelgard_oakhaven_1200/manifest.json), [`worlds/ostia_nova_100ce/`](../../../worlds/ostia_nova_100ce/manifest.json), [`worlds/metropolis_nova_2026/`](../../../worlds/metropolis_nova_2026/manifest.json), [`worlds/estacion_helios_2500/`](../../../worlds/estacion_helios_2500/manifest.json), [`worlds/soc_forja_alta/`](../../../worlds/soc_forja_alta/manifest.json), [`worlds/soc_valle_fluvial/`](../../../worlds/soc_valle_fluvial/manifest.json), [`worlds/soc_isla_bruma/`](../../../worlds/soc_isla_bruma/manifest.json).
- **Experimental Script and Official Empirical Dataset:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Automated Verification Test Suites:** [`tests/test_bloque10_dynamic_worlds.py`](../../../tests/test_bloque10_dynamic_worlds.py), [`tests/test_v2_api_cli.py`](../../../tests/test_v2_api_cli.py), [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py).
- **Prior Series v1 Context:** [Article 01 — Decoupled Cognitive Architecture (Aethelgard v40)](../../articles/en/01_introduccion_arquitectura_cognitiva_desacoplada.md) · [NPC Memory Bibliographic Compendium (`fuentes_memoria_npc.txt`)](../../../fuentes_memoria_npc.txt).

---

[🏠 Series V2 Index](README.md) · [▶️ V2-02: Causal History and 7-Layer Continuity](02_historia_causal_percepciones_y_continuidad_generacional.md) · [⏳ Longitudinal Studies (90d → 300y)](estudios_longitudinales/README.md) · [📚 Main README](../../../README.en.md)
