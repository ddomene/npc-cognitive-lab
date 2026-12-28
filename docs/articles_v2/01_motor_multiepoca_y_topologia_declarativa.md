# Artículo V2-01 — Del Mundo Medieval al Motor Universal Multiépoca y Topología 100 % Declarativa

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Índice de la Serie Científica v2](README.md) · ▶️ [Artículo V2-02: Historia Causal y Continuidad en 7 Capas](02_historia_causal_percepciones_y_continuidad_generacional.md) · ⏳ [Casos de Estudio Longitudinales (Aethelgard 90d → 300a)](estudios_longitudinales/README.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](en/01_motor_multiepoca_y_topologia_declarativa.md) · [🇫🇷 Français](fr/01_motor_multiepoca_y_topologia_declarativa.md) · [🇩🇪 Deutsch](de/01_motor_multiepoca_y_topologia_declarativa.md)
>
> **Serie:** NPC Cognitive Lab v2.0 — Documentación Científica Integral (Artículo **V2-01** de 06)  
> **Versión de arquitectura auditada:** Motor `ENGINE_VERSION = 2.0.0` · `SCHEMA_VERSION = 2` (Bloques `0–18`)  
> **Estado de verificación:** `182/182` tests `pytest` en verde · `all_invariants_ok = true` · Dataset empírico reproducible en [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`, `twin_seed=7777`)

![Portada editorial de NPC Cognitive Lab v2.0 — Cuatro civilizaciones históricas operando sobre un mismo sustrato topológico y cognitivo universal](images/v2_01_portada_motor_multiepoca.jpg)

---

## Resumen (*Abstract*)

La primera generación de **NPC Cognitive Lab** (*Aethelgard v40*, documentada en la [Serie v1](../articles/README.md)) demostró que desacoplar la memoria persistente 6-modal, el control operacional determinista (*Fast Decision Gate*) y la dinámica socio-económica respecto a la inferencia del LLM permite simular `205` agentes autónomos durante `91` días con un ahorro del `98,9 %` en tokens y un `100 %` de precisión fáctica. Sin embargo, al intentar extender el laboratorio hacia escalas seculares (décadas y siglos) o comparar sociedades de distintas épocas históricas, emergió una limitación ontológica heredada de la mayoría de los simuladores de agentes generativos: **el acoplamiento implícito entre el motor cognitivo y una única ambientación fija** (20 biomas medievales estáticos, moneda en Monedas de Plata, facciones gremiales hardcodeadas y catálogos monolíticos).

Este primer artículo de la **Serie v2** presenta la reingeniería fundacional que convierte el simulador en un **Motor Universal Multiépoca con Topología 100 % Declarativa** (`ENGINE_VERSION = 2.0.0`, `SCHEMA_VERSION = 2`). La arquitectura introduce una separación ontológica estricta en tres planos independientes: (1) un **Motor Universal** (`core/` y `memory/`) completamente agnóstico de época y geografía; (2) **Paquetes de Época** declarativos ([`EraPackage`](../../core/era_engine.py), `eras/*.json`) que parametrizan moneda, calendario, facciones, regímenes de herencia (`equal_split`, `primogeniture`, `communal_trust`), perfiles de comunicación (`0,85×` a `4,0×`, fidelidad `78 %–96 %`), perfiles de movilidad (`1,0×` a `6,0×`, resistencia climática `10 %–90 %`), bienes económicos y reglas de transición; y (3) **Paquetes Territoriales Declarativos** ([`worlds/<world_id>/`](../../worlds/), cargados por [`core/world_loader.py`](../../core/world_loader.py)) con **cardinalidad completamente arbitraria** (`1..N` biomas, `0..E` pasos, `1..M` salas y `0..K` solares), normalización bidireccional automática `neighbors ↔ passes`, validación referencial estricta y confinamiento anti-*path traversal* (`CWE-22`).

Validamos empíricamente el motor sobre **4 épocas canónicas** (*Antigüedad 100 d. C.*, *Aethelgard 1200*, *Contemporánea 2026*, *Estación Helios 2500*) y **7 paquetes territoriales** descubiertos dinámicamente (`39` biomas, `47` pasos, `209` salas, `114` solares y `257` NPCs en total, con topologías que oscilan entre `2` y `20` biomas y entre `5` y `162` salas sin cambiar una sola línea de código). Asimismo, demostramos en ejecución real la **migración continua sin pérdida de identidad** (`switch_era()` de `aethelgard_medieval` a `contemporary_2026`), la **coexistencia regional gradual** (`advance_era_coexistence()`: `2/20` regiones adoptadas = `10 %` frente a `18/20` tradicionales tras `5` años), la **reversión auditable** (`rollback_last_migration()` conservando los `205/205` NPCs y la historia intacta), la **expansión topológica en caliente** (`add_biome`, `add_location`, `add_plot`) y la **sincronización SQLite multiépoca** (`H5`).

**Palabras clave:** *Motor Multiépoca, Simulación de Civilizaciones, Arquitectura Data-Driven, Topología Espacial Declarativa, EraPackage, Migración Continua de Estado, Coexistencia Regional, Sistemas Multi-Agente (ABM), NPCs Generativos.*

---

## 1. Motivación Científica: Por Qué un Mundo Fijo Bloquea la Historia Emergente

Gran parte de la investigación contemporánea sobre agentes generativos con LLM —desde *Generative Agents / Smallville* [1] hasta *Project Sid* [2], *AgentSociety* [3], *Concordia* [4] o los bancos locales como *GARP* [5]— comparte un patrón común documentado en el mapeo sistemático de Mian et al. (2026) sobre `377` publicaciones [6]: los escenarios se diseñan como **dioramas cerrados de horizonte corto** (horas, días o pocas semanas) donde el entorno, las instituciones, los recursos y el mapa son constantes fijas acopladas al código fuente.

En nuestra propia **Serie v1 (Aethelgard v40)**, esa decisión fue pragmática para resolver primero los problemas críticos de memoria y control (córtex 6-modal, bi-temporalidad, RRF 5-canales y *Fast Decision Gating*). No obstante, cuando el objetivo científico pasa a ser el estudio de **historia emergente a través de generaciones y siglos** —tal y como plantean la modelización basada en agentes histórica clásica (*Sugarscape* [7], *Artificial Anasazi* [8], *Seshat* [9]) y el protocolo de documentación formal *ODD* [10]—, un mundo rígido genera cinco patologías estructurales:

1. **Contaminación ontológica del motor (*Hardcoded Lore Leakage*):** si los módulos de economía, gobernanza, clima o diálogo asumen nombres literales (`"valle"`, `"harina"`, `"Monedas de Plata"`, `"Taberna El Roble"`, `"gremio_artesanos"`), resulta imposible comprobar si un fenómeno emergente (por ejemplo, una crisis de precios seguida de polarización faccional) se debe a la dinámica cognitiva universal o a reglas ad-hoc del medievo.
2. **Inmovilidad de cardinalidad territorial:** fijar constantes como *"20 biomas, 162 salas, 100 solares"* impide instanciar en el mismo motor una polis portuaria compacta (`4` biomas, `12` salas), un enclave insular aislado (`2` biomas, `5` salas), una estación orbital (`3` biomas, `6` salas) o expandir un mundo vivo cuando sus habitantes colonizan un nuevo territorio.
3. **Imposibilidad de evolución inter-época continua:** en un motor acoplado, cambiar de época obliga a reiniciar el simulador desde cero, destruyendo genealogías, memorias bi-temporales, reputaciones heredadas y trazas causales.
4. **Transiciones artificiales instantáneas:** en la historia real, los cambios tecnológicos e institucionales nunca ocurren de forma instantánea y uniforme en todo el territorio; se difunden espacialmente desde núcleos urbanos hacia periferias rurales generando **coexistencia asimétrica** [11, 12].
5. **Fragilidad de persistencia y migración de esquema:** cuando coexisten múltiples épocas y topologías expandidas dinámicamente, un almacén SQLite acoplado a un único catálogo estático pierde biomas nuevos, desincroniza la divisa del mercado o corrompe el calendario al recargar partidas entre épocas.

### Principio de diseño de NPC Cognitive Lab v2.0

La arquitectura v2 responde a estas cinco patologías mediante un principio inspirado en los patrones *Data-Driven Design* de ingeniería de motores [13] y en la separación formal entre mecanismo y contenido de *CoALA* [14] y *Concordia* [4]:

> **El motor cognitivo y social no debe saber en qué siglo ni en qué planeta opera.** Toda entidad dependiente de época (moneda, calendario, facciones, herencia, canales de información, transporte, bienes básicos, léxico) se declara en un **`EraPackage`** (`eras/*.json`); toda entidad dependiente de geografía (biomas, pasos, salas, solares, población inicial) se declara en un **paquete territorial** (`worlds/<world_id>/`). El motor ejecuta reglas universales sobre ambos artefactos.

---

## 2. El Triángulo Ontológico de v2.0: Motor Universal, `EraPackage` y `Scenario`

La **Figura 1** resume la separación estricta en tres planos implementada a partir del Bloque 1 y consolidada hasta el Bloque 18. Ningún módulo del núcleo (`WorldServer`, `GovernanceEngine`, `CityResourceMarket`, `ChronosWeatherEngine`, `KinshipEngine`, `WorldHistoryEngine`, `ScienceAndInventionEngine`, `WorldHistorian`) depende ya de constantes medievales fijas.

![Triángulo Ontológico de NPC Cognitive Lab v2.0 — Motor Universal, Épocas y Mundos Declarativos](images/v2_01_fig01_arquitectura_universal_v2.svg)

*Figura 1. Arquitectura general del Motor Universal Multiépoca (`ENGINE_VERSION = 2.0.0`, `SCHEMA_VERSION = 2`): (1) Paquetes de Época (`EraPackage` en `eras/*.json`), (2) Paquetes Territoriales 100 % declarativos (`worlds/<id>/` con cardinalidad libre y pipeline de validación/seguridad), (3) Facade `WorldServer` agnóstico de época (`569` líneas), y capa operativa de migración continua, persistencia SQLite v2 y superficies API/CLI/Web.*

### 2.1. Modelo de Datos Formal (`core/era_engine.py` y `core/spatial_topology.py`)

El siguiente diagrama Entidad-Relación refleja las `dataclasses` exactas definidas en [`core/era_engine.py`](../../core/era_engine.py#L35-L252), [`core/spatial_topology.py`](../../core/spatial_topology.py#L20-L117) y [`core/world_catalog.py`](../../core/world_catalog.py):

```mermaid
erDiagram
    EraPackage ||--|| CurrencySpec : "define divisa"
    EraPackage ||--|| CalendarSpec : "define calendario"
    EraPackage ||--o{ Scenario : "parametrizado por"
    EraPackage ||--o{ MigrationRecord : "transiciona con"
    Scenario ||--|{ BiomeNode : "contiene 1..N"
    BiomeNode ||--o{ SpatialPass : "conecta 0..E"
    BiomeNode ||--|{ LocationSpace : "aloja 1..M"
    BiomeNode ||--o{ BuildablePlot : "ofrece 0..K"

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

### 2.2. Resolución Determinista de Facciones, Léxico y Contexto Económico

En lugar de sentencias `if/elif` dispersas por el código, [`EraPackage`](../../core/era_engine.py#L92-L187) encapsula cuatro mecanismos universales que cualquier subsistema consume de forma polimórfica:

1. **Asignación determinista de facciones ([`assign_faction_for_role()`](../../core/era_engine.py#L125-L148)):** evalúa en cascada (a) coincidencias de palabras clave del oficio (`role_keywords`), (b) biomas preferentes con lista de exclusiones (`biome_defaults` / `biome_exclude_role_keywords`, p. ej. evitando clasificar panaderos costeros como aduaneros), y (c) facción marcada como `is_default`. Así, el mismo algoritmo asigna un alfarero de `100 d. C.` al `colegio_artesanos`, un panadero de `1200` al `gremio_artesanos`, una ingeniera de `2026` al `sindicato_tecnico` y una biotecnóloga de `2500` al `cuerpo_ingenieria_orbital`.
2. **Proyección de perfiles de comunicación ([`get_communication_profile()`](../../core/era_engine.py#L156-L171)):** deriva automáticamente desde `communication_mobility.channels` si la época posee difusión inter-regional instantánea (`cross_region_enabled`), cuántos saltos topológicos recorre cada pulso de noticias (`max_hops_per_pulse ∈ {1, 2, 4}`) y cuál es la fidelidad de transmisión frente a distorsión por rumor (`fidelity ∈ {0.78, 0.88, 0.96}`).
3. **Proyección de perfiles de movilidad ([`get_travel_profile()`](../../core/era_engine.py#L173-L186)):** computa multiplicador de velocidad (`speed_multiplier`), factor de coste (`cost_factor`) y **resistencia climática** (`weather_resilience ∈ [0.10, 0.90]`), que atenúa físicamente la probabilidad de bloqueo de rutas en `get_spatial_map()` según la infraestructura de la época.
4. **Inyección de léxico y divisa ([`era_terms()`](../../core/era_engine.py#L853-L874)):** expone `world_name`, `settlement_name`, `currency_symbol`, `currency_name`, `assembly_label`, `social_hub_label` y `guild_label` para los motores de simulación, economía, parentesco y servicios, complementado por el contexto de época (`era_id`/`era_name`/`currency_name`) inyectado en los prompts de [`core/llm_client.py`](../../core/llm_client.py#L915-L919), `CityResourceMarket` y los reportes del Historiador.

---

## 3. Las 4 Épocas Canónicas y sus Perfiles Operativos Reales

El registro [`EraRegistry`](../../core/era_engine.py#L730-L850) descubre dinámicamente cualquier archivo JSON presente en [`eras/`](../../eras/) —con prioridad sobre los constructores internos, lo que permite introducir épocas nuevas como la Revolución Industrial o una colonia marciana sin tocar Python—. Las cuatro épocas canónicas verificadas en [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) (`CS-00_baseline.universal_eras_inventory`) cubren un arco civilizatorio de **2 400 años**:

| Dimensión Operativa | Antigüedad Clásica (`antiquity_100ce`) | Plena Edad Media (`aethelgard_medieval`) | Era Contemporánea (`contemporary_2026`) | Era Orbital (`future_2500`) |
| :--- | :---: | :---: | :---: | :---: |
| **Escenario por defecto** | `ostia_nova_100ce` | `aethelgard_oakhaven_1200` | `metropolis_nova_2026` | `estacion_helios_2500` |
| **Año inicial / Sufijo** | `100 d. C.` | `1200 d. C.` | `2026` *(sin sufijo)* | `2500 E.O.` *(Era Orbital)* |
| **Divisa (`CurrencySpec`)** | Denarios (`DN`) | Monedas de Plata (`MP`) | Euros (`EUR`) | Créditos Solares (`CS`) |
| **Gobernanza (`social_norms`)** | `senado_y_asamblea_civica` | `asamblea_comunal_gremial` | `consejo_municipal_abierto` | `asamblea_participativa_digital` |
| **Régimen de herencia** | `equal_split` | `primogeniture` | `equal_split` | `communal_trust` |
| **Aprendizaje obligatorio** | Sí (`apprenticeship_required`) | Sí (`apprenticeship_required`) | No | No |
| **Facciones (4 por época)** | `colegio_artesanos`, `mercaderes_maritimos`, `senado_patricio`, `escuela_filosofica` | `gremio_artesanos`, `camara_mercantil`, `guardia_comarcal`, `circulo_erudito` | `sindicato_tecnico`, `camara_empresarial`, `ayuntamiento_civico`, `consorcio_academico` | `cuerpo_ingenieria_orbital`, `consorcio_suministros_solares`, `asamblea_estacion_helios`, `instituto_ciencia_abierta` |
| **Canales de comunicación** | `oral`, `heraldo_foro`, `rollo_papiro`, `correo_maritimo` | `oral`, `mensajero_a_pie`, `correo_a_caballo`, `pergamino_manuscrito` | `oral`, `red_digital`, `prensa_local`, `publicacion_cientifica_abierta` | `oral`, `red_cuantica_estacion`, `repositorio_abierto_orbital` |
| **Difusión / Saltos / Fidelidad** | `0,85×` · `1` salto · `78 %` | `1,00×` · `1` salto · `78 %` | `2,40×` · `4` saltos · `96 %` | `4,00×` · `4` saltos · `96 %` |
| **Difusión inter-regional** | No (local por adyacencia) | No (local por adyacencia) | **Sí (`cross_region=True`)** | **Sí (`cross_region=True`)** |
| **Modos de transporte** | `a_pie`, `carro_bueyes`, `trirreme_mercante` | `a_pie`, `carreta`, `caballo`, `goleta_costera` | `metro_urbano`, `vehiculo_electrico`, `ferrocarril`, `buque_portacontenedores` | `capsula_maglev`, `lanzadera_orbital` |
| **Velocidad / Coste / Resil. clima** | `1,0×` · `1,20` · **`10 %`** | `1,2×` · `1,00` · **`25 %`** | `3,0×` · `0,55` · **`75 %`** | `6,0×` · `0,35` · **`90 %`** |
| **Manifiesto JSON en disco** | [`antiquity_100ce.json`](../../eras/antiquity_100ce.json) (`7 850 B`) | [`aethelgard_medieval.json`](../../eras/aethelgard_medieval.json) (`7 991 B`) | [`contemporary_2026.json`](../../eras/contemporary_2026.json) (`7 939 B`) | [`future_2500.json`](../../eras/future_2500.json) (`7 077 B`) |

La **Figura 2** visualiza de forma conjunta los datos reales de `CS-00` para las cuatro épocas (Panel A) junto con la distribución de cardinalidades de los siete mundos declarativos cargados desde [`worlds/`](../../worlds/) (Panel B).

![Perfiles Operativos de 4 Épocas y Cardinalidad Real de los 7 Mundos Declarativos](images/v2_01_fig02_comparativa_4_epocas_7_mundos.svg)

*Figura 2. Panel A: comparación empírica de velocidad de viaje (`1,0×–6,0×`), difusión social (`0,85×–4,0×`), resistencia climática (`10 %–90 %`) y fidelidad de transmisión (`78 %–96 %`) entre las cuatro épocas canónicas. Panel B: conteos reales (biomas, pasos, salas, solares, NPCs) descubiertos dinámicamente en los 7 paquetes JSON de `worlds/` (`seed=2026`).*

### Consecuencia directa en la dinámica emergente

Obsérvese cómo estos parámetros **no son meramente cosméticos**, sino que alteran de forma mensurable las ecuaciones operativas del simulador:
- En `antiquity_100ce` y `aethelgard_medieval`, la ausencia de medios inter-regionales (`max_hops_per_pulse = 1`, `fidelity = 0.78`) favorece la fragmentación de rumores locales, las percepciones divergentes y los cuellos de botella logísticos cuando una tormenta corta un paso (`weather_resilience = 0.10–0.25`), exactamente como comprobaremos en el dossier causal de `CS-01`.
- En `contemporary_2026` y `future_2500`, las redes digitales y cuánticas (`max_hops_per_pulse = 4`, `fidelity = 0.96`, `cross_region_enabled = True`) aceleran hasta `4×` la difusión científica e institucional, mientras que la resiliencia climática (`75 %–90 %`) y el régimen de herencia `communal_trust` de `Estación Helios` transforman la acumulación patrimonial intergeneracional.

---

## 4. Topología Espacial 100 % Declarativa y Cardinalidad Arbitraria (`1..N`, `1..M`, `0..K`)

Hasta el Bloque 9, aunque las épocas ya estaban desacopladas, Aethelgard todavía mantenía constantes espaciales parcialmente acopladas (`20` biomas en `SpatialTopologyNetwork.BIOMES` y listas fijas de salas/solares). En el **Bloque 10** se acometió la desvinculación total mediante dos módulos clave: [`core/world_loader.py`](../../core/world_loader.py) y la refactorización de [`core/spatial_topology.py`](../../core/spatial_topology.py) en instancia por mundo (`ws.topology`).

### 4.1. Anatomía de un Paquete Territorial (`worlds/<world_id>/`)

Cada mundo o sociedad vecina se define mediante un directorio autónomo bajo [`worlds/`](../../worlds/) (o un único fichero consolidado `worlds/<world_id>.json`):

```text
worlds/<world_id>/
├── manifest.json     # scenario_id, era_id, society_id, mode, start_year, hub_biome_id, initial_events
├── biomes.json       # { "biomes": [1..N BiomeNode], "passes": [0..E SpatialPass] }
├── locations.json    # [1..M LocationSpace] con region, space_type, owner_npc, capacity
├── plots.json        # [0..K BuildablePlot] con region, area_m2, required_wood/stone, cost_silver
└── npcs.json         # Población inicial (o referencia relativa `npcs_file` al catálogo compartido)
```

Como ejemplo mínimo reproducible, [`worlds/estacion_helios_2500/manifest.json`](../../worlds/estacion_helios_2500/manifest.json) requiere apenas `20` líneas de JSON para arrancar una civilización orbital completa con `3` biomas, `3` pasos, `6` salas, `1` solar y `8` NPCs:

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

### 4.2. Pipeline de Descubrimiento, Confinamiento de Seguridad y Validación Referencial

Cargar paquetes territoriales arbitrarios desde disco introduce dos riesgos clásicos de ingeniería: **inconsistencia referencial** (salas, solares o NPCs apuntando a biomas inexistentes, o adyacencias asimétricas) y **vulnerabilidades de *path traversal* (`CWE-22`)** [15] si un parámetro HTTP o CLI malicioso solicita `world_id = "../../etc/passwd"`. [`core/world_loader.py`](../../core/world_loader.py#L41-L253) implementa una tubería determinista de cinco fases:

```mermaid
flowchart TD
    A["Solicitud world_id (API / CLI / EraRegistry)"] --> B["_validate_safe_world_id()"]
    B -->|"Contiene '/', '\\', '..', ':', NUL o sale de realpath(WORLDS_DIR)"| ERR1["ValueError bloqueado (Anti-Path-Traversal H3)"]
    B -->|"Ruta confinada válida"| C["_read_json_cached() con clave path::mtime"]
    C --> D["_normalize_biomes_and_passes()"]
    D -->|"Sincroniza bidireccionalmente neighbors <-> passes y deriva rutas faltantes"| E["validate_world_package()"]
    E -->|"0 biomas, 0 salas, IDs duplicados o FK rota en pass/location/plot/npc"| ERR2["ValueError con lista exhaustiva de errores"]
    E -->|"Integridad 100 % válida"| F["Copia fresca inmutable -> Scenario + SpatialTopologyNetwork(ws.topology)"]
```

Cuatro propiedades de diseño destacan en esta tubería:
1. **Aislamiento de caché por copia limpia ([`_read_json_cached()`](../../core/world_loader.py#L25-L33)):** se cachea la cadena JSON cruda indexada por `path::mtime` y cada llamada devuelve un árbol recién deserializado vía `json.loads()`, evitando mutaciones cruzadas entre mundos gemelos (`seed=2026` vs. `seed=7777`) y detectando ediciones en disco automáticamente.
2. **Confinamiento estricto por `os.path.realpath` y `os.path.commonpath` ([`_validate_safe_world_id()`](../../core/world_loader.py#L167-L184)):** endurecido en el Bloque 18 (`H3`), impide escapes por barras, unidades de Windows, bytes nulos o enlaces simbólicos fuera de `WORLDS_DIR`.
3. **Normalización bidireccional `neighbors ↔ passes` ([`_normalize_biomes_and_passes()`](../../core/world_loader.py#L125-L164)):** si un autor solo declara `neighbors` en `biomes.json`, el cargador deriva automáticamente los pasos `SpatialPass` simétricos; si declara pasos explícitos con reglas climáticas (`blocked_by`), completa las listas `neighbors` en ambos extremos.
4. **Cero recuentos fijos en [`validate_world_package()`](../../core/world_loader.py#L55-L122):** únicamente exige `len(biomes) >= 1`, `len(locations) >= 1`, unicidad de identificadores e integridad referencial de claves foráneas (`pass.from/to_biome ∈ biome_ids`, `location.region ∈ biome_ids`, `plot.region ∈ biome_ids`, `npc.residence_id/workplace_id ∈ loc_ids`). Un mundo con `1` bioma y `0` solares es tan válido como Aethelgard con `20` biomas y `100` solares.

### 4.3. Catálogo Empírico de los 7 Paquetes Territoriales Verificados (`CS-00`)

Al arrancar la batería longitudinal (`CS-00`, `4 269,35 ms` de auditoría integral incluyendo la instanciación de todas las épocas), [`EraRegistry.list_worlds_summary()`](../../core/era_engine.py#L790-L792) descubre y verifica los **7 paquetes declarativos** activos en el repositorio:

| `world_id` | Época (`era_id`) | Modo | Hub (`hub_biome_id`) | Biomas | Pasos | Salas | Solares | NPCs | Perfil Territorial |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`aethelgard_oakhaven_1200`** | `aethelgard_medieval` | `continuous` | `valle` | **`20`** | **`30`** | **`162`** | **`100`** | **`205`** | Escenario completo de referencia (92 familias, 205 roles únicos, 11 matrimonios iniciales) |
| **`ostia_nova_100ce`** | `antiquity_100ce` | `continuous` | `foro_ciudad` | `4` | `4` | `12` | `3` | `12` | Polis portuaria mediterránea (cerámica, bronce, senado y biblioteca de papiros) |
| **`metropolis_nova_2026`** | `contemporary_2026` | `independent` | `distrito_central` | `4` | `4` | `10` | `2` | `10` | Urbe contemporánea sin dependencias medievales (metro eléctrico, laboratorios, parque) |
| **`estacion_helios_2500`** | `future_2500` | `independent` | `anillo_biodomo` | `3` | `3` | `6` | `1` | `8` | Estación orbital con biodomos, laboratorios de fusión y redes cuánticas |
| **`soc_forja_alta`** | `aethelgard_medieval` | `continuous` | `ciudadela_forja` | `3` | `2` | `7` | `3` | `8` | Sociedad vecina montañosa: metalurgia, altos hornos y minería profunda |
| **`soc_valle_fluvial`** | `aethelgard_medieval` | `continuous` | `ribera_canales` | `3` | `3` | `7` | `3` | `8` | Sociedad vecina agraria: canales de riego, molinos hidráulicos y agronomía |
| **`soc_isla_bruma`** | `aethelgard_medieval` | `continuous` | `rada_bruma` | `2` | `1` | `5` | `2` | `6` | Sociedad vecina insular aislada: navegación, astronomía y conservación marina |
| **Total ecosistema (`7` mundos)** | **4 épocas** | — | — | **`39`** | **`47`** | **`209`** | **`114`** | **`257`** | **Rango verificado: `2–20` biomas · `1–30` pasos · `5–162` salas · `1–100` solares** |

En el escenario protagonista **`aethelgard_oakhaven_1200`**, la distribución de las `162` salas a lo largo de sus `20` biomas refleja la heterogeneidad orgánica del valle central y sus periferias (`valle`: `14`, `lago`: `13`, `isla`: `12`, `cantera`: `11`, `granja`: `11`, `costa`: `11`, `volcan`: `11`, `bosque`: `10`, `montana`: `10`, `pantano`: `10`, `desierto`: `10`, `subterraneo`: `10`, `fiordos`: `4`, `tundra`: `4`, `monolitos`: `4`, `estepa`: `4`, `canon`: `4`, `ceniza`: `3`, `delta`: `3`, `selva`: `3`).

### 4.4. Retrocompatibilidad Dual, Expansión en Caliente y Persistencia SQLite Multiépoca

Para no romper ninguna de las 36 rutas GET / 36 rutas POST heredadas de la Serie v1 ni sus pruebas de regresión, [`SpatialTopologyNetwork`](../../core/spatial_topology.py#L147-L185) emplea el descriptor [`_ClassOrInstanceMethod`](../../core/spatial_topology.py#L147-L155):
- Cuando se invoca sobre una instancia concreta (`ws.topology.find_travel_route(...)`), el algoritmo BFS opera estrictamente sobre el grafo dinámico de ese mundo o sociedad.
- Cuando un código legado v1 invoca `SpatialTopologyNetwork.find_travel_route(...)` sobre la clase, resuelve de forma transparente el catálogo por defecto cargado desde `worlds/aethelgard_oakhaven_1200/biomes.json`.

Además, la topología **no queda congelada tras el arranque**. Un mundo en ejecución puede crecer dinámicamente en caliente mediante [`add_biome_to_world()`](../../core/services/era_world_service.py#L359-L364), [`add_location_to_world()`](../../core/services/era_world_service.py#L367-L383) y [`add_plot_to_world()`](../../core/services/era_world_service.py#L386-L403), sincronizando automáticamente el motor microclimático (`ws.chronos.sync_biome(node.id)`). Y gracias al endurecimiento **H5 del Bloque 18** en [`memory/persistence.py`](../../memory/persistence.py) (verificado por `test_h5_cross_era_sqlite_syncs_market_calendar_and_expanded_topology` en [`tests/test_bloque18_security_and_bugfixes.py`](../../tests/test_bloque18_security_and_bugfixes.py#L289-L350)), guardar un mundo de `future_2500` con un bioma recién expandido (`orbita_baja`) y recargarlo sobre un servidor iniciado en `aethelgard_medieval` reconstruye íntegramente:
- La época (`future_2500`), el calendario (`ticks_per_day`, `days_per_year`) y la divisa del mercado (`CS`).
- Los biomas y pasos expandidos en caliente (`ws.topology`) y las salas/solares creados dinámicamente.
- La integridad completa de eventos activos y archivados (confirmada en `CS-01` Día 75 con `1 676,0 KB` e `invariant_ok = true`, y en `CS-05` Año `1500` con `3 100` eventos y `1 900` archivados íntegros tras ida y vuelta SQLite).

---

## 5. Migración Continua entre Épocas, Coexistencia Regional y Reversión Auditable

Una de las exigencias más complejas del diseño multiépoca (PFC §§6.3 y 8.1–8.2) es permitir que **una misma civilización evolucione de una época a otra sin perder identidad, vínculos familiares, memoria ni historia**, evitando tanto el reinicio destructivo como el cambio instantáneo irreal en todo el mapa.

![Ilustración de Coexistencia Regional Gradual — Núcleo modernizado conectado a regiones periféricas tradicionales](images/v2_01_coexistencia_regional.jpg)

*Figura 3. Representación conceptual de la Coexistencia Regional Gradual implementada en `switch_era()` y `advance_era_coexistence()`: el nodo central (`hub_biome_id`) adopta primero la nueva época mientras las regiones periféricas conservan arquitectura, instituciones y prácticas tradicionales hasta ser alcanzadas progresivamente por la onda de difusión espacial.*

### 5.1. Algoritmo Coordinado de Transición, Difusión y Rollback (`core/services/era_world_service.py`)

El diagrama de secuencia siguiente muestra la coordinación exacta bajo `ws.state_lock` entre los seis subsistemas del motor durante el ciclo completo de migración (`switch_era`), difusión regional (`advance_era_coexistence`) y reversión auditable (`rollback_last_migration`):

```mermaid
sequenceDiagram
    participant Caller as "API / CLI / Evaluador"
    participant Svc as "era_world_service"
    participant Reg as "EraRegistry"
    participant Gov as "GovernanceEngine"
    participant Env as "Chronos + Market + Narrativa"
    participant Hist as "WorldHistoryEngine"

    Caller->>Svc: switch_era(ws, "contemporary_2026", force=True)
    Svc->>Reg: get_era("contemporary_2026") + evaluate_compatibility()
    Reg-->>Svc: faction_map (4 -> 4) + mode="transition_rule"
    Svc->>Gov: remap_factions_for_era(target_era, faction_map, npcs, locs)
    Gov-->>Svc: remapped = 205 NPCs (0 huérfanos)
    Svc->>Env: configure_calendar() + set_era_context(EUR) + refresh_for_world()
    Svc->>Svc: Crear MigrationRecord(reversible=True) + iniciar era_coexistence (hub="valle")
    Svc->>Hist: record_event("era_transition", metadata=coexistence)
    Svc-->>Caller: success=True, integration_progress=0.05 (1/20)

    Caller->>Svc: advance_era_coexistence(ws, years=5)
    Svc->>Svc: Promover regiones tradicionales -> adopted_regions ("cantera")
    Svc->>Hist: record_event("cultural_shift", integration_progress=0.10)
    Svc-->>Caller: adopted=["valle","cantera"], traditional=18 regiones

    Caller->>Svc: rollback_last_migration(ws)
    Svc->>Reg: get_era(last.from_era_id = "aethelgard_medieval")
    Svc->>Gov: remap_factions_for_era(aethelgard_medieval)
    Svc->>Env: Restaurar calendario + MP + pop(MigrationRecord)
    Svc->>Hist: record_event("era_transition", "Reversión auditable")
    Svc-->>Caller: success=True, restored_era="aethelgard_medieval", npcs=205
```

### 5.2. Validación Empírica Real sobre los 205 NPCs de Aethelgard

En el bloque transversal `cross_cutting_v2_modules.era_migration_and_rollback` de [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json), ejecutamos el protocolo íntegro sobre Aethelgard (`seed=2026`). La **Figura 4** detalla el estado verificado paso a paso y el mapa real de sus `20` biomas y `162` salas en el instante `T2`:

![Traza Empírica Real de Migración switch_era, Coexistencia Regional y Rollback](images/v2_01_fig03_migracion_coexistencia_rollback.svg)

*Figura 4. Resultados empíricos verificados de `switch_era("contemporary_2026")` → `advance_era_coexistence(years=5)` → `rollback_last_migration()` sobre los `205` habitantes y `20` biomas de Aethelgard (`data/v2_aethelgard_longitudinal_report.json`).*

Los hallazgos verificados en esta corrida demuestran cinco garantías formales:
1. **Protección contra saltos incompatibles:** [`EraRegistry.evaluate_compatibility()`](../../core/era_engine.py#L833-L850) verifica si existe una regla explícita en `source_era.compatible_transitions`. Si se intenta una transición sin regla declarada y `force=False`, `switch_era()` bloquea la operación limpiamente con `mode = "manual_configuration_required"`, evitando corrupción silenciosa.
2. **Remapeo determinista de facciones sin agentes huérfanos:** la transición declarada `aethelgard_medieval → contemporary_2026` aplica el diccionario `faction_map` (`gremio_artesanos → sindicato_tecnico`, `camara_mercantil → camara_empresarial`, `guardia_comarcal → ayuntamiento_civico`, `circulo_erudito → consorcio_academico`), actualizando simultáneamente `GovernanceEngine` y las hojas `ag.sheet.institutions.factions` de todos los agentes hidratados.
3. **Coexistencia regional auténtica (difusión centro → periferia):** al instante de migrar (`T1`), únicamente el nodo central (`hub_biome_id = "valle"`, `14` salas) adopta la nueva época (`integration_progress = 0.05`). Tras simular `5` años de difusión (`T2`), el bioma vecino `cantera` (`11` salas) se suma al régimen moderno (`integration_progress = 0.10`, `25/162` salas), mientras las `18` regiones periféricas restantes (`137/162` salas) mantienen vivas las prácticas medievales, emitiendo un evento verificable `cultural_shift` en `WorldHistoryEngine`. Esta dinámica modela cuantitativamente la difusión espacial heterogénea clásica de Hägerstrand [11] y Rogers [12].
4. **Preservación total de identidad (`205/205` NPCs):** ni la transición hacia adelante ni el `rollback_last_migration()` borran un solo habitante, memoria episódica, vínculo familiar ni registro bi-temporal.
5. **Trazabilidad forense de la reversión:** el rollback restaura `aethelgard_medieval`, la divisa `MP`, el calendario y el mercado, pero **nunca borra la historia**: añade un nuevo evento `era_transition` documentando explícitamente la reversión de la migración `mig_*`, manteniendo el registro histórico como un libro mayor *append-only* auditable por el Historiador.

---

## 6. Superficies Operativas (API REST, CLI, Web) y Reproducibilidad

La arquitectura multiépoca y declarativa está expuesta de forma homogénea en las tres interfaces del proyecto, conservando la **paridad retroactiva estricta** con la Serie v1 (`36 GET + 36 POST` en v1 más `14 GET + 10 POST` en v2 definidos en [`core/api_routes.py`](../../core/api_routes.py)):

| Interfaz | Punto de entrada / Comando | Función operativa |
| :--- | :--- | :--- |
| **API REST (Lectura)** | `GET /api/v2/era` | Estado auditable del `EraPackage`, `Scenario`, perfiles de comunicación/movilidad, coexistencia y pila de `MigrationRecord` |
| **API REST (Lectura)** | `GET /api/v2/worlds` | Catálogo descubierto dinámicamente en `worlds/` con recuentos reales (`biomas`, `pasos`, `salas`, `solares`, `NPCs`) |
| **API REST (Mutación)** | `POST /api/v2/era/switch` | Ejecuta migración continua (`target_era_id`, `force`, `reason`) o reversión (`rollback: true`) bajo `state_lock` |
| **API REST (Mutación)** | `POST /api/v2/world/reset` | Reinicializa el servidor in-situ a cualquier `era_id` / `scenario_id` / `demography_mode` / `world_seed` preservando `llm_client` |
| **CLI / Arranque** | `python server.py --era <id> --world <id> --seed <N> --mode <modo>` | Arranca el servidor web directamente en cualquiera de las 4 épocas o 7 mundos con semilla fija |
| **CLI Interactiva** | `/era`, `/era switch <id>`, `/world`, `/world reset <id>` | Inspección, cambio de época y carga de mundos desde terminal ([`main.py`](../../main.py), `175` líneas) |
| **Estudio Web** | [`web/cartography_engine.js`](../../web/cartography_engine.js) + [`web/index.html`](../../web/index.html) | Mapa vectorial SVG dinámico que se adapta automáticamente a cualquier topología de `1..N` biomas y `0..E` pasos |

### Protocolo de Reproducibilidad Exacta

Cualquier investigador puede reproducir de extremo a extremo todas las métricas, tablas y trazas de este artículo sin hardware especializado ni dependencias en la nube:

```bash
# 1. Validar los 182 tests de regresión (35 módulos; los 2 módulos ONNX se ejecutan aislados en Windows)
python -m pytest tests --ignore=tests/test_phase2_research.py --ignore=tests/test_phase8_health_justice_and_eval.py -q
python -m pytest tests/test_phase2_research.py -q
python -m pytest tests/test_phase8_health_justice_and_eval.py -q

# 2. Reproducir el dataset oficial longitudinal (modo determinista: ~28 s)
python -u -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777

# 3. Opcional: reproducir con evaluación pareada en vivo sobre endpoint OpenAI-compatible (FreeLLMAPI / LM Studio)
# (Windows PowerShell)
$env:NPC_LLM_API_KEY="<tu_token_local>"
python -u -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777 --use-live-llm --llm-endpoint http://127.0.0.1:31415/v1 --llm-primary-model command-a --llm-fast-model command-r7b
```

---

## 7. Discusión, Límites Conocidos y Conexión con la Serie v2

El paso de un mundo medieval fijo a un motor universal declarativo abre preguntas empíricas y límites que conviene declarar con rigor:

1. **Paridad de densidad poblacional entre escenarios:** mientras `aethelgard_oakhaven_1200` cuenta con `205` NPCs y `162` salas cuidadosamente biografiadas, los tres escenarios alternativos (`ostia_nova_100ce`, `metropolis_nova_2026`, `estacion_helios_2500`) y las tres sociedades vecinas se distribuyen como *paquetes de arranque compacto* (`6–12` NPCs) pensados para pruebas ágiles de mecanismo y crecimiento demográfico; cualquier investigación demográfica de larga duración sobre ellas puede escalar su población inicial editando únicamente sus `npcs.json` sin tocar el motor.
2. **Coexistencia regional ordenada por lista:** en la versión actual, [`advance_era_coexistence()`](../../core/services/era_world_service.py#L147-L187) promueve regiones tradicionales en orden determinista del catálogo territorial; una extensión natural futura consistirá en ponderar la onda de difusión directamente por distancia geodésica BFS en `ws.topology` y volumen comercial bilateral entre biomas.
3. **Puente hacia los artículos siguientes de la Serie v2:**
   - **[V2-02](02_historia_causal_percepciones_y_continuidad_generacional.md)** disecciona cómo sobre este motor universal operan el grafo causal `WorldHistoryEngine`, las percepciones divergentes (propaganda/rumor) y la continuidad generacional en 7 capas (herencia por régimen sin clonar `SkillLibrary`, monumentos con olvido de autoría y evolución institucional).
   - **[V2-03](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md)** aborda la ciencia autónoma en 3 capas, la invención composable y el sandbox DSL de reglas físicas.
   - **[V2-04](04_simulacion_multiescala_transiciones_y_multi_sociedad.md)** analiza la simulación multiescala (`tick → century`), la invariancia de ritmo temporal (`53×week == 1×year`) y el ecosistema multi-sociedad sobre `soc_forja_alta`, `soc_valle_fluvial` y `soc_isla_bruma`.
   - **[V2-05](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** y **[V2-06](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md)** documentan respectivamente el **Historiador del Mundo (§16)** (`14/14` crónicas `llm_verified` aceptadas en vivo con `grounding = 1,00`) y el endurecimiento forense de seguridad y evaluación PFC §18.
   - En paralelo, la **[Subserie Longitudinal sobre Aethelgard (`CS-00`–`CS-05`)](estudios_longitudinales/README.md)** aplicará este motor desde `T=0` y `90 días` (comparativa directa contra la Serie v1) hasta `300 años` y Mundos Gemelos.

---

## 8. Referencias Bibliográficas, Código Fuente y Datasets

### 8.1. Literatura Científica y Técnica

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
11. **Hägerstrand, T. (1967).** *Innovation Diffusion as a Spatial Process.* (Trad. A. Pred). University of Chicago Press.
12. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5.ª ed.). Free Press / Simon & Schuster.
13. **Nystrom, R. (2014).** *Game Programming Patterns* (Capítulos *Type Object*, *Component* y *Bytecode / Data-Driven Architecture*). Genever Benning. https://gameprogrammingpatterns.com/
14. **Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023).** *CoALA: Cognitive Architectures for Language Agents.* Transactions on Machine Learning Research (TMLR) / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
15. **MITRE Corporation (2024–2026).** *CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal').* Common Weakness Enumeration. https://cwe.mitre.org/data/definitions/22.html
16. **Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024).** *Generative Agent Simulations of 1,000 People.* arXiv:2411.10109. https://arxiv.org/abs/2411.10109
17. **Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024).** *Large Language Models and Games: A Survey and Roadmap.* IEEE Transactions on Games / arXiv:2402.18659. https://arxiv.org/abs/2402.18659
18. **Newman, M. E. J. (2018).** *Networks* (2.ª ed.). Oxford University Press. https://doi.org/10.1093/oso/9780198805090.001.0001
19. **Hipp, D. R. / SQLite Consortium.** *Write-Ahead Logging (WAL) & Atomic Commit in SQLite.* https://www.sqlite.org/wal.html

### 8.2. Trazabilidad Directa al Código Fuente, Manifiestos y Datasets del Laboratorio

- **Motor Multiépoca y Registro de Épocas:** [`core/era_engine.py`](../../core/era_engine.py) (`CurrencySpec`, `CalendarSpec`, `BiomeSpec`, `EraPackage`, `Scenario`, `MigrationRecord`, `EraRegistry`, `era_terms`, `build_locations_and_plots_from_scenario`).
- **Cargador y Validador Declarativo de Mundos:** [`core/world_loader.py`](../../core/world_loader.py) (`discover_world_ids`, `_validate_safe_world_id`, `_normalize_biomes_and_passes`, `validate_world_package`, `load_world_package`, `list_worlds_summary`).
- **Grafo Espacial Dinámico (`1..N` biomas, `0..E` pasos):** [`core/spatial_topology.py`](../../core/spatial_topology.py) (`BiomeNode`, `SpatialPass`, `_ClassOrInstanceMethod`, `SpatialTopologyNetwork`).
- **Servicio de Migración, Coexistencia, Rollback y Expansión en Caliente:** [`core/services/era_world_service.py`](../../core/services/era_world_service.py) (`get_era_status`, `switch_era`, `advance_era_coexistence`, `rollback_last_migration`, `add_biome_to_world`, `add_location_to_world`, `add_plot_to_world`, `reset_world_to_era`).
- **Facade del Servidor, Rutas API y Persistencia Multiépoca:** [`core/world_server.py`](../../core/world_server.py) (`569` L), [`core/api_routes.py`](../../core/api_routes.py), [`memory/persistence.py`](../../memory/persistence.py) (`SQLiteStateStore`), [`web/cartography_engine.js`](../../web/cartography_engine.js).
- **Manifiestos de las 4 Épocas Canónicas:** [`eras/antiquity_100ce.json`](../../eras/antiquity_100ce.json), [`eras/aethelgard_medieval.json`](../../eras/aethelgard_medieval.json), [`eras/contemporary_2026.json`](../../eras/contemporary_2026.json), [`eras/future_2500.json`](../../eras/future_2500.json).
- **Paquetes Territoriales de los 7 Mundos Declarativos:** [`worlds/aethelgard_oakhaven_1200/`](../../worlds/aethelgard_oakhaven_1200/manifest.json), [`worlds/ostia_nova_100ce/`](../../worlds/ostia_nova_100ce/manifest.json), [`worlds/metropolis_nova_2026/`](../../worlds/metropolis_nova_2026/manifest.json), [`worlds/estacion_helios_2500/`](../../worlds/estacion_helios_2500/manifest.json), [`worlds/soc_forja_alta/`](../../worlds/soc_forja_alta/manifest.json), [`worlds/soc_valle_fluvial/`](../../worlds/soc_valle_fluvial/manifest.json), [`worlds/soc_isla_bruma/`](../../worlds/soc_isla_bruma/manifest.json).
- **Script Experimental y Dataset Empírico Oficial:** [`experiments/v2_aethelgard_longitudinal.py`](../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json).
- **Suites de Tests Automatizados de Verificación:** [`tests/test_bloque10_dynamic_worlds.py`](../../tests/test_bloque10_dynamic_worlds.py), [`tests/test_v2_api_cli.py`](../../tests/test_v2_api_cli.py), [`tests/test_bloque18_security_and_bugfixes.py`](../../tests/test_bloque18_security_and_bugfixes.py).
- **Contexto previo de la Serie v1:** [Artículo 01 — Arquitectura Cognitiva Desacoplada (Aethelgard v40)](../articles/01_introduccion_arquitectura_cognitiva_desacoplada.md) · [Compendio bibliográfico de memoria NPC (`fuentes_memoria_npc.txt`)](../../fuentes_memoria_npc.txt).

---

[🏠 Índice Serie V2](README.md) · [▶️ V2-02: Historia Causal y Continuidad en 7 Capas](02_historia_causal_percepciones_y_continuidad_generacional.md) · [⏳ Estudios Longitudinales (90d → 300a)](estudios_longitudinales/README.md) · [📚 README Principal](../../README.md)
