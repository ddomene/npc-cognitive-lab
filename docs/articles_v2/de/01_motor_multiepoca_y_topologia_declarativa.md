# Artikel V2-01 — Von der Mittelalterwelt zur Universellen Multi-Epochen-Engine & 100 % Deklarativen Topologie

> ⬅️ [Zurück zum Haupt-README](../../../README.de.md) · 📚 [Index der Wissenschaftlichen Serie v2](README.md) · ▶️ [Artikel V2-02: Kausale Geschichte & 7-Schichten-Kontinuität (🇪🇸)](../02_historia_causal_percepciones_y_continuidad_generacional.md) · ⏳ [Langzeit-Fallstudien (Aethelgard 90T → 300J, 🇪🇸)](../estudios_longitudinales/README.md)  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../01_motor_multiepoca_y_topologia_declarativa.md) · [🇬🇧 English](../en/01_motor_multiepoca_y_topologia_declarativa.md) · [🇫🇷 Français](../fr/01_motor_multiepoca_y_topologia_declarativa.md) · 🇩🇪 **Deutsch**
>
> **Serie:** NPC Cognitive Lab v2.0 — Umfassende Wissenschaftliche Dokumentation (Artikel **V2-01** von 06)  
> **Auditierte Architekturversion:** Engine `ENGINE_VERSION = 2.0.0` · `SCHEMA_VERSION = 2` (Blöcke `0–18`)  
> **Verifikationsstatus:** `182/182` `pytest`-Tests bestanden · `all_invariants_ok = true` · Reproduzierbarer empirischer Datensatz in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`, `twin_seed=7777`)

![Redaktionelles Titelbild von NPC Cognitive Lab v2.0 — Vier historische Zivilisationen auf demselben universellen topologischen und kognitiven Substrat](../images/v2_01_portada_motor_multiepoca.jpg)

---

## Zusammenfassung (*Abstract*)

Die erste Generation von **NPC Cognitive Lab** (*Aethelgard v40*, dokumentiert in [Serie v1](../../articles/de/README.md)) zeigte, dass die strikte Entkopplung von 6-modalem persistentem Gedächtnis, deterministischer Betriebssteuerung (*Fast Decision Gate*) und sozioökonomischer Dynamik gegenüber der LLM-Inferenz die Simulation von `205` autonomen Agenten über `91` Tage bei **`98,9 %` Token-Ersparnis** und **`100 %` Faktengenauigkeit** ermöglicht. Beim Versuch, das Labor auf säkulare Zeitskalen (Jahrzehnte und Jahrhunderte) auszuweiten oder Gesellschaften verschiedener Epochen zu vergleichen, trat jedoch eine ontologische Grenze zutage, die die meisten generativen Agentensimulatoren teilen: **die implizite Kopplung der kognitiven Engine an ein einziges festes Setting** (20 statische mittelalterliche Biome, Silbermünzen-Währung, fest codierte Gildenfraktionen und monolithische Kataloge).

Dieser erste Artikel der **Serie v2** präsentiert die grundlegende Neukonstruktion, die den Simulator in eine **Universelle Multi-Epochen-Engine mit 100 % Deklarativer Topologie** (`ENGINE_VERSION = 2.0.0`, `SCHEMA_VERSION = 2`) verwandelt. Die Architektur etabliert eine strenge ontologische Trennung in drei unabhängige Ebenen: (1) eine vollständig epochen- und geografieagnostische **Universal-Engine** (`core/` und `memory/`); (2) deklarative **Epochenpakete** ([`EraPackage`](../../../core/era_engine.py), `eras/*.json`), die Währung, Kalender, Fraktionen, Erbrechtsregime (`equal_split`, `primogeniture`, `communal_trust`), Kommunikationsprofile (`0,85×` bis `4,0×`, Übertragungstreue `78 %–96 %`), Mobilitätsprofile (`1,0×` bis `6,0×`, Klimaresilienz `10 %–90 %`), Wirtschaftsgüter und Übergangsregeln parametrisieren; sowie (3) **Deklarative Weltpakete** ([`worlds/<world_id>/`](../../../worlds/), geladen durch [`core/world_loader.py`](../../../core/world_loader.py)) mit **völlig beliebiger Kardinalität** (`1..N` Biome, `0..E` Pässe, `1..M` Orte und `0..K` Parzellen), automatischer bidirektionaler Normalisierung `neighbors ↔ passes`, strikter referentieller Validierung und Anti-*Path-Traversal*-Schutz (`CWE-22`).

Wir validieren die Engine empirisch über **4 kanonische Epochen** (*Antike 100 n. Chr.*, *Aethelgard 1200*, *Gegenwart 2026*, *Station Helios 2500*) und **7 dynamisch entdeckte Weltpakete** (insgesamt `39` Biome, `47` Pässe, `209` Orte, `114` Parzellen und `257` NPCs, mit Topologien zwischen `2` und `20` Biomen sowie `5` und `162` Orten ohne eine einzige Codeänderung). Zudem demonstrieren wir im realen Betrieb die **kontinuierliche Migration ohne Identitätsverlust** (`switch_era()` von `aethelgard_medieval` zu `contemporary_2026`), die **graduelle regionale Koexistenz** (`advance_era_coexistence()`: `2/20` übernommene Regionen = `10 %` gegenüber `18/20` traditionellen nach `5` Jahren), das **prüfbare Rollback** (`rollback_last_migration()` unter vollständigem Erhalt aller `205/205` NPCs und der Historie), die **Live-Topologieerweiterung** (`add_biome`, `add_location`, `add_plot`) sowie die **Multi-Epochen-SQLite-Synchronisation** (`H5`).

**Schlüsselwörter:** *Multi-Epochen-Engine, Zivilisationssimulation, Data-Driven-Architektur, Deklarative Raumtopologie, EraPackage, Kontinuierliche Zustandsmigration, Regionale Koexistenz, Multi-Agenten-Systeme (ABM), Generative NPCs.*

---

## 1. Wissenschaftliche Motivation: Warum eine Starre Welt Emergente Geschichte Blockiert

Ein Großteil der aktuellen Forschung zu LLM-gestützten generativen Agenten — von *Generative Agents / Smallville* [1] über *Project Sid* [2], *AgentSociety* [3] und *Concordia* [4] bis hin zu lokalen Testbeds wie *GARP* [5] — teilt ein Muster, das in der systematischen Kartierung von `377` Publikationen durch Mian et al. (2026) [6] dokumentiert wurde: Szenarien werden als **geschlossene Kurzzeit-Dioramen** (Stunden, Tage oder wenige Wochen) entworfen, in denen Umwelt, Institutionen, Ressourcen und Karte als feste Konstanten im Quellcode verankert sind.

In unserer eigenen **Serie v1 (Aethelgard v40)** war dieser Ansatz pragmatisch, um zunächst die zentralen Gedächtnis- und Steuerungsprobleme (6-modaler Kortex, Bitemporalität, 5-Kanal-RRF und *Fast Decision Gating*) zu lösen. Sobald jedoch **emergente Geschichte über Generationen und Jahrhunderte** zum Forschungsgegenstand wird — im Sinne klassischer historischer ABM-Studien (*Sugarscape* [7], *Artificial Anasazi* [8], *Seshat* [9]) und des formalen *ODD*-Protokolls [10] —, erzeugt eine starre Welt fünf strukturelle Pathologien:

1. **Ontologische Kontamination der Engine (*Hardcoded Lore Leakage*):** Wenn Ökonomie-, Governance-, Klima- oder Dialogmodule literale Begriffe (`"valle"`, `"harina"`, `"Monedas de Plata"`, `"Taberna El Roble"`, `"gremio_artesanos"`) voraussetzen, lässt sich nicht mehr prüfen, ob ein emergentes Phänomen (etwa eine Preiskrise mit nachfolgender Fraktionspolarisierung) aus universeller kognitiver Dynamik oder aus mittelalterlichen Ad-hoc-Regeln resultiert.
2. **Unbeweglichkeit räumlicher Kardinalität:** Fest codierte Zählwerte wie *„20 Biome, 162 Orte, 100 Parzellen“* verhindern es, auf derselben Engine eine kompakte antike Hafenpolis (`4` Biome, `12` Orte), eine isolierte Inselenklave (`2` Biome, `5` Orte) oder eine Orbitalstation (`3` Biome, `6` Orte) zu instanziieren — oder eine lebende Welt dynamisch zu erweitern, wenn Bewohner neues Gebiet erschließen.
3. **Unmöglichkeit kontinuierlicher Epochenentwicklung:** In einer gekoppelten Engine erzwingt ein Epochenwechsel den Neustart von null und zerstört Genealogien, bitemporale Erinnerungen, vererbte Reputationen und Kausalspuren.
4. **Künstliche sofortige Übergänge:** In der realen Geschichte treten technologische und institutionelle Umbrüche niemals sofort und flächendeckend ein; sie breiten sich räumlich von urbanen Kernen in periphere Regionen aus und erzeugen **asymmetrische Koexistenz** [11, 12].
5. **Fragilität von Persistenz und Schemamigration:** Sobald mehrere Epochen und dynamisch gewachsene Topologien koexistieren, verliert ein an einen statischen Katalog gekoppelter SQLite-Speicher neue Biome, entsynchronisiert Marktwährungen oder korrumpiert den Kalender beim epochenübergreifenden Laden.

### Konstruktionsprinzip von NPC Cognitive Lab v2.0

Die v2-Architektur beantwortet diese fünf Pathologien nach den Prinzipien des *Data-Driven Design* aus der Engine-Entwicklung [13] und der formalen Trennung zwischen Mechanismus und Inhalt in *CoALA* [14] und *Concordia* [4]:

> **Die kognitive und soziale Engine darf weder wissen, in welchem Jahrhundert noch auf welchem Planeten sie läuft.** Jede epochenabhängige Entität (Währung, Kalender, Fraktionen, Erbrecht, Informationskanäle, Transport, Grundgüter, Lexikon) wird in einem **`EraPackage`** (`eras/*.json`) deklariert; jede geografieabhängige Entität (Biome, Pässe, Orte, Parzellen, Startpopulation) in einem **Weltpaket** (`worlds/<world_id>/`). Die Engine führt universelle Regeln auf beiden Artefakten aus.

---

## 2. Das Ontologische Dreieck von v2.0: Universal-Engine, `EraPackage` & `Scenario`

**Abbildung 1** fasst die ab Block 1 eingeführte und bis Block 18 konsolidierte Dreiebenen-Trennung zusammen. Kein Kernmodul (`WorldServer`, `GovernanceEngine`, `CityResourceMarket`, `ChronosWeatherEngine`, `KinshipEngine`, `WorldHistoryEngine`, `ScienceAndInventionEngine`, `WorldHistorian`) hängt noch von festen mittelalterlichen Konstanten ab.

![Ontologisches Dreieck von NPC Cognitive Lab v2.0 — Universelle Engine, Epochen & Deklarative Welten](images/v2_01_fig01_arquitectura_universal_v2.svg)

*Abbildung 1. Gesamtarchitektur der Universellen Multi-Epochen-Engine (`ENGINE_VERSION = 2.0.0`, `SCHEMA_VERSION = 2`): (1) Epochenpakete (`EraPackage` in `eras/*.json`), (2) 100 % deklarative Weltpakete (`worlds/<id>/` mit freier Kardinalität und Sicherheits-/Validierungspipeline), (3) epochenagnostische Fassade `WorldServer` (`569` Zeilen) sowie Betriebsschicht für kontinuierliche Migration, SQLite-v2-Persistenz und API/CLI/Web-Schnittstellen.*

### 2.1. Formales Datenmodell (`core/era_engine.py` & `core/spatial_topology.py`)

Das folgende Entity-Relationship-Diagramm bildet die exakten `dataclasses` aus [`core/era_engine.py`](../../../core/era_engine.py#L35-L252), [`core/spatial_topology.py`](../../../core/spatial_topology.py#L20-L117) und [`core/world_catalog.py`](../../../core/world_catalog.py) ab:

```mermaid
erDiagram
    EraPackage ||--|| CurrencySpec : "definiert Währung"
    EraPackage ||--|| CalendarSpec : "definiert Kalender"
    EraPackage ||--o{ Scenario : "parametrisiert durch"
    EraPackage ||--o{ MigrationRecord : "wechselt mit"
    Scenario ||--|{ BiomeNode : "enthält 1..N"
    BiomeNode ||--o{ SpatialPass : "verbindet 0..E"
    BiomeNode ||--|{ LocationSpace : "beherbergt 1..M"
    BiomeNode ||--o{ BuildablePlot : "bietet 0..K"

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

### 2.2. Deterministische Auflösung von Fraktionen, Lexikon und Wirtschaftskontext

Anstelle verstreuter `if/elif`-Ketten kapselt [`EraPackage`](../../../core/era_engine.py#L92-L187) vier universelle Mechanismen, die jedes Subsystem polymorph nutzt:

1. **Deterministische Fraktionszuweisung ([`assign_faction_for_role()`](../../../core/era_engine.py#L125-L148)):** wertet kaskadierend (a) Schlüsselwörter des Berufs (`role_keywords`), (b) bevorzugte Biome mit Ausschlusslisten (`biome_defaults` / `biome_exclude_role_keywords`, etwa damit Küstenbäcker nicht als Zöllner klassifiziert werden) und (c) die Standardfraktion `is_default` aus. Derselbe Algorithmus weist somit einen Töpfer im Jahr `100 n. Chr.` dem `colegio_artesanos`, einen Bäcker im Jahr `1200` dem `gremio_artesanos`, eine Ingenieurin `2026` dem `sindicato_tecnico` und eine Biotechnologin `2500` dem `cuerpo_ingenieria_orbital` zu.
2. **Ableitung von Kommunikationsprofilen ([`get_communication_profile()`](../../../core/era_engine.py#L156-L171)):** ermittelt aus `communication_mobility.channels`, ob die Epoche sofortige interregionale Verbreitung unterstützt (`cross_region_enabled`), wie viele Topologie-Hops ein Nachrichtenpuls überbrückt (`max_hops_per_pulse ∈ {1, 2, 4}`) und welche Übertragungstreue gegen Gerüchteverzerrung gilt (`fidelity ∈ {0.78, 0.88, 0.96}`).
3. **Ableitung von Mobilitätsprofilen ([`get_travel_profile()`](../../../core/era_engine.py#L173-L186)):** berechnet Geschwindigkeitsmultiplikator (`speed_multiplier`), Kostenfaktor (`cost_factor`) und **Klimaresilienz** (`weather_resilience ∈ [0.10, 0.90]`), welche die Sperrwahrscheinlichkeit von Pässen in `get_spatial_map()` entsprechend der Epocheninfrastruktur physisch dämpft.
4. **Injektion von Lexikon und Währung ([`era_terms()`](../../../core/era_engine.py#L853-L874)):** stellt `world_name`, `settlement_name`, `currency_symbol`, `currency_name`, `assembly_label`, `social_hub_label` und `guild_label` für Simulations-, Ökonomie-, Verwandtschafts- und Servicemodule bereit — ergänzt durch den Epochenkontext (`era_id`/`era_name`/`currency_name`) in den Prompts von [`core/llm_client.py`](../../../core/llm_client.py#L915-L919), im `CityResourceMarket` und in den Berichten des Welthistorikers.

---

## 3. Die 4 Kanonischen Epochen und ihre Realen Betriebsprofile

Das Register [`EraRegistry`](../../../core/era_engine.py#L730-L850) entdeckt dynamisch jede JSON-Datei in [`eras/`](../../../eras/) — mit Vorrang vor internen Konstruktoren, sodass sich neue Epochen (z. B. Industrielle Revolution oder Marskolonie) ohne eine einzige Python-Zeile ergänzen lassen. Die vier kanonischen Epochen aus [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`CS-00_baseline.universal_eras_inventory`) umspannen einen Zivilisationsbogen von **2.400 Jahren**:

| Betriebsdimension | Klassische Antike (`antiquity_100ce`) | Hochmittelalter (`aethelgard_medieval`) | Gegenwart (`contemporary_2026`) | Orbitalära (`future_2500`) |
| :--- | :---: | :---: | :---: | :---: |
| **Standardszenario** | `ostia_nova_100ce` | `aethelgard_oakhaven_1200` | `metropolis_nova_2026` | `estacion_helios_2500` |
| **Startjahr / Suffix** | `100 d. C.` *(100 n. Chr.)* | `1200 d. C.` *(1200 n. Chr.)* | `2026` *(ohne Suffix)* | `2500 E.O.` *(Orbitalära)* |
| **Währung (`CurrencySpec`)** | Denare (`DN`) | Silbermünzen (`MP`) | Euro (`EUR`) | Solarkredite (`CS`) |
| **Governance (`social_norms`)** | `senado_y_asamblea_civica` | `asamblea_comunal_gremial` | `consejo_municipal_abierto` | `asamblea_participativa_digital` |
| **Erbrechtsregime** | `equal_split` | `primogeniture` | `equal_split` | `communal_trust` |
| **Pflichtlehre** | Ja (`apprenticeship_required`) | Ja (`apprenticeship_required`) | Nein | Nein |
| **Fraktionen (4 je Epoche)** | `colegio_artesanos`, `mercaderes_maritimos`, `senado_patricio`, `escuela_filosofica` | `gremio_artesanos`, `camara_mercantil`, `guardia_comarcal`, `circulo_erudito` | `sindicato_tecnico`, `camara_empresarial`, `ayuntamiento_civico`, `consorcio_academico` | `cuerpo_ingenieria_orbital`, `consorcio_suministros_solares`, `asamblea_estacion_helios`, `instituto_ciencia_abierta` |
| **Kommunikationskanäle** | `oral`, `heraldo_foro`, `rollo_papiro`, `correo_maritimo` | `oral`, `mensajero_a_pie`, `correo_a_caballo`, `pergamino_manuscrito` | `oral`, `red_digital`, `prensa_local`, `publicacion_cientifica_abierta` | `oral`, `red_cuantica_estacion`, `repositorio_abierto_orbital` |
| **Diffusion / Hops / Treue** | `0,85×` · `1` Hop · `78 %` | `1,00×` · `1` Hop · `78 %` | `2,40×` · `4` Hops · `96 %` | `4,00×` · `4` Hops · `96 %` |
| **Interregionale Diffusion** | Nein (lokal über Nachbarschaft) | Nein (lokal über Nachbarschaft) | **Ja (`cross_region=True`)** | **Ja (`cross_region=True`)** |
| **Verkehrsmittel** | `a_pie`, `carro_bueyes`, `trirreme_mercante` | `a_pie`, `carreta`, `caballo`, `goleta_costera` | `metro_urbano`, `vehiculo_electrico`, `ferrocarril`, `buque_portacontenedores` | `capsula_maglev`, `lanzadera_orbital` |
| **Tempo / Kosten / Klimaresil.** | `1,0×` · `1,20` · **`10 %`** | `1,2×` · `1,00` · **`25 %`** | `3,0×` · `0,55` · **`75 %`** | `6,0×` · `0,35` · **`90 %`** |
| **JSON-Manifest auf Disk** | [`antiquity_100ce.json`](../../../eras/antiquity_100ce.json) (`7.850 B`) | [`aethelgard_medieval.json`](../../../eras/aethelgard_medieval.json) (`7.991 B`) | [`contemporary_2026.json`](../../../eras/contemporary_2026.json) (`7.939 B`) | [`future_2500.json`](../../../eras/future_2500.json) (`7.077 B`) |

**Abbildung 2** visualisiert die realen `CS-00`-Daten für die vier Epochen (Panel A) zusammen mit der Kardinalitätsverteilung aller sieben dynamisch geladenen deklarativen Welten aus [`worlds/`](../../../worlds/) (Panel B).

![Betriebsprofile von 4 Epochen und Realkardinalität der 7 Deklarativen Welten](images/v2_01_fig02_comparativa_4_epocas_7_mundos.svg)

*Abbildung 2. Panel A: Empirischer Vergleich von Reisegeschwindigkeit (`1,0×–6,0×`), sozialer Diffusion (`0,85×–4,0×`), Klimaresilienz (`10 %–90 %`) und Übertragungstreue (`78 %–96 %`) über die vier kanonischen Epochen. Panel B: Reale Zählwerte (Biome, Pässe, Orte, Parzellen, NPCs), dynamisch entdeckt in den 7 JSON-Paketen unter `worlds/` (`seed=2026`).*

### Direkte Wirkung auf die emergente Dynamik

Diese Parameter sind **nicht bloß kosmetisch**, sondern verändern messbar die Betriebsgleichungen des Simulators:
- In `antiquity_100ce` und `aethelgard_medieval` begünstigt das Fehlen interregionaler Medien (`max_hops_per_pulse = 1`, `fidelity = 0,78`) lokale Gerüchtefragmentierung, divergente Wahrnehmungen und logistische Engpässe, sobald ein Sturm einen Pass sperrt (`weather_resilience = 0,10–0,25`) — genau wie im Kausaldossier von `CS-01` empirisch nachgewiesen.
- In `contemporary_2026` und `future_2500` beschleunigen digitale und Quantennetze (`max_hops_per_pulse = 4`, `fidelity = 0,96`, `cross_region_enabled = True`) die wissenschaftliche und institutionelle Diffusion bis um das `4`-Fache, während hohe Klimaresilienz (`75 %–90 %`) und das Erbrechtsregime `communal_trust` auf der *Station Helios* die intergenerationale Vermögensakkumulation grundlegend transformieren.

---

## 4. 100 % Deklarative Raumtopologie und Freie Kardinalität (`1..N`, `1..M`, `0..K`)

Bis Block 9 blieben in Aethelgard trotz entkoppelter Epochen noch teilweise statische Raumkonstanten bestehen (`20` Biome in `SpatialTopologyNetwork.BIOMES` und feste Orts-/Parzellenlisten). In **Block 10** erfolgte die vollständige Loslösung über zwei Schlüsselmodule: [`core/world_loader.py`](../../../core/world_loader.py) und die Umgestaltung von [`core/spatial_topology.py`](../../../core/spatial_topology.py) zur Instanz je Welt (`ws.topology`).

### 4.1. Anatomie eines Weltpakets (`worlds/<world_id>/`)

Jede Welt oder Nachbargesellschaft wird als eigenständiges Verzeichnis unter [`worlds/`](../../../worlds/) (oder als konsolidierte Einzeldatei `worlds/<world_id>.json`) beschrieben:

```text
worlds/<world_id>/
├── manifest.json     # scenario_id, era_id, society_id, mode, start_year, hub_biome_id, initial_events
├── biomes.json       # { "biomes": [1..N BiomeNode], "passes": [0..E SpatialPass] }
├── locations.json    # [1..M LocationSpace] mit region, space_type, owner_npc, capacity
├── plots.json        # [0..K BuildablePlot] mit region, area_m2, required_wood/stone, cost_silver
└── npcs.json         # Startpopulation (oder relative Referenz `npcs_file` auf den gemeinsamen Katalog)
```

Als minimales reproduzierbares Beispiel benötigt [`worlds/estacion_helios_2500/manifest.json`](../../../worlds/estacion_helios_2500/manifest.json) lediglich `20` Zeilen JSON, um eine vollständige Orbitalzivilisation mit `3` Biomen, `3` Pässen, `6` Orten, `1` Parzelle und `8` NPCs zu starten:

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

### 4.2. Entdeckungs-, Sicherheits- und Referenzvalidierungs-Pipeline

Das Laden beliebiger Weltpakete von der Festplatte birgt zwei klassische Engineering-Risiken: **referentielle Inkonsistenz** (Orte, Parzellen oder NPCs verweisen auf nicht existierende Biome bzw. asymmetrische Nachbarschaften) und ***Path-Traversal*-Schwachstellen (`CWE-22`)** [15], falls ein manipulierter HTTP- oder CLI-Parameter `world_id = "../../etc/passwd"` anfordert. [`core/world_loader.py`](../../../core/world_loader.py#L41-L253) realisiert eine deterministische fünfstufige Pipeline:

```mermaid
flowchart TD
    A["Anfrage world_id (API / CLI / EraRegistry)"] --> B["_validate_safe_world_id()"]
    B -->|"Enthält '/', '\\', '..', ':', NUL oder verlässt realpath(WORLDS_DIR)"| ERR1["ValueError blockiert (Anti-Path-Traversal H3)"]
    B -->|"Gültiger eingeschlossener Pfad"| C["_read_json_cached() mit Schlüssel path::mtime"]
    C --> D["_normalize_biomes_and_passes()"]
    D -->|"Synchronisiert bidirektional neighbors <-> passes & ergänzt fehlende Pfade"| E["validate_world_package()"]
    E -->|"0 Biome, 0 Orte, doppelte IDs oder defekter FK in pass/location/plot/npc"| ERR2["ValueError mit vollständiger Fehlerliste"]
    E -->|"100 % gültige Integrität"| F["Frische unveränderliche Kopie -> Scenario + SpatialTopologyNetwork(ws.topology)"]
```

Vier Entwurfseigenschaften kennzeichnen diese Pipeline:
1. **Cache-Isolation durch saubere Deserialisierung ([`_read_json_cached()`](../../../core/world_loader.py#L25-L33)):** Gecacht wird der rohe JSON-String unter dem Schlüssel `path::mtime`, und jeder Aufruf liefert einen frisch geparsten Baum über `json.loads()` — das schließt Kreuzmutationen zwischen Zwillingswelten (`seed=2026` vs. `seed=7777`) aus und erkennt Dateiänderungen automatisch.
2. **Strikte Eingrenzung über `os.path.realpath` und `os.path.commonpath` ([`_validate_safe_world_id()`](../../../core/world_loader.py#L167-L184)):** gehärtet in Block 18 (`H3`), verhindert Ausbrüche via Slashes, Windows-Laufwerke, Nullbytes oder Symlinks außerhalb von `WORLDS_DIR`.
3. **Bidirektionale Normalisierung `neighbors ↔ passes` ([`_normalize_biomes_and_passes()`](../../../core/world_loader.py#L125-L164)):** Deklariert ein Autor in `biomes.json` nur `neighbors`, leitet der Loader automatisch symmetrische `SpatialPass`-Objekte ab; deklariert er explizite Pässe mit Klimaregeln (`blocked_by`), ergänzt er `neighbors` an beiden Endpunkten.
4. **Null feste Zählwerte in [`validate_world_package()`](../../../core/world_loader.py#L55-L122):** Gefordert werden lediglich `len(biomes) >= 1`, `len(locations) >= 1`, eindeutige IDs und Fremdschlüssel-Integrität (`pass.from/to_biome ∈ biome_ids`, `location.region ∈ biome_ids`, `plot.region ∈ biome_ids`, `npc.residence_id/workplace_id ∈ loc_ids`). Eine Welt mit `1` Biom und `0` Parzellen ist genauso gültig wie Aethelgard mit `20` Biomen und `100` Parzellen.

### 4.3. Empirischer Katalog der 7 Verifizierten Weltpakete (`CS-00`)

Beim Start der Langzeit-Suite (`CS-00`, `4.269,35 ms` Gesamtaudit inklusive Instanziierung aller Epochen) entdeckt und prüft [`EraRegistry.list_worlds_summary()`](../../../core/era_engine.py#L790-L792) alle **7 deklarativen Pakete** im Repository:

| `world_id` | Epoche (`era_id`) | Modus | Hub (`hub_biome_id`) | Biome | Pässe | Orte | Parzellen | NPCs | Territorialprofil |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`aethelgard_oakhaven_1200`** | `aethelgard_medieval` | `continuous` | `valle` | **`20`** | **`30`** | **`162`** | **`100`** | **`205`** | Vollständiges Referenzszenario (92 Familien, 205 einzigartige Berufe, 11 Startehen) |
| **`ostia_nova_100ce`** | `antiquity_100ce` | `continuous` | `foro_ciudad` | `4` | `4` | `12` | `3` | `12` | Mediterrane Hafenpolis (Keramik, Bronze, Senat & Papyrusbibliothek) |
| **`metropolis_nova_2026`** | `contemporary_2026` | `independent` | `distrito_central` | `4` | `4` | `10` | `2` | `10` | Moderne Großstadt ohne mittelalterliche Abhängigkeiten (U-Bahn, Labore, Park) |
| **`estacion_helios_2500`** | `future_2500` | `independent` | `anillo_biodomo` | `3` | `3` | `6` | `1` | `8` | Orbitalstation mit Biodomen, Fusionslaboren & Quantennetzen |
| **`soc_forja_alta`** | `aethelgard_medieval` | `continuous` | `ciudadela_forja` | `3` | `2` | `7` | `3` | `8` | Bergbau-Nachbargesellschaft: Metallurgie, Hochöfen & Tiefenbergbau |
| **`soc_valle_fluvial`** | `aethelgard_medieval` | `continuous` | `ribera_canales` | `3` | `3` | `7` | `3` | `8` | Agrar-Nachbargesellschaft: Bewässerungskanäle, Wassermühlen & Agronomie |
| **`soc_isla_bruma`** | `aethelgard_medieval` | `continuous` | `rada_bruma` | `2` | `1` | `5` | `2` | `6` | Isolierte Inselgesellschaft: Navigation, Astronomie & Meereskonservierung |
| **Ökosystem gesamt (`7` Welten)** | **4 Epochen** | — | — | **`39`** | **`47`** | **`209`** | **`114`** | **`257`** | **Verifizierte Spanne: `2–20` Biome · `1–30` Pässe · `5–162` Orte · `1–100` Parzellen** |

Im Hauptszenario **`aethelgard_oakhaven_1200`** spiegelt die Verteilung der `162` Orte über die `20` Biome die organische Heterogenität zwischen Kernregion und Peripherie wider (`valle`: `14`, `lago`: `13`, `isla`: `12`, `cantera`: `11`, `granja`: `11`, `costa`: `11`, `volcan`: `11`, `bosque`: `10`, `montana`: `10`, `pantano`: `10`, `desierto`: `10`, `subterraneo`: `10`, `fiordos`: `4`, `tundra`: `4`, `monolitos`: `4`, `estepa`: `4`, `canon`: `4`, `ceniza`: `3`, `delta`: `3`, `selva`: `3`).

### 4.4. Duale Rückwärtskompatibilität, Live-Expansion und Multi-Epochen-SQLite-Persistenz

Um keine der 36 GET- / 36 POST-Routen aus Serie v1 oder deren Regressionstests zu brechen, nutzt [`SpatialTopologyNetwork`](../../../core/spatial_topology.py#L147-L185) den Deskriptor [`_ClassOrInstanceMethod`](../../../core/spatial_topology.py#L147-L155):
- Bei Aufruf auf einer konkreten Instanz (`ws.topology.find_travel_route(...)`) arbeitet der BFS-Algorithmus strikt auf dem dynamischen Graphen der jeweiligen Welt oder Gesellschaft.
- Bei Legacy-Aufrufen auf der Klasse (`SpatialTopologyNetwork.find_travel_route(...)`) löst der Deskriptor transparent gegen den Standardkatalog aus `worlds/aethelgard_oakhaven_1200/biomes.json` auf.

Zudem ist die Topologie nach dem Start **nicht eingefroren**. Eine laufende Welt kann im Betrieb über [`add_biome_to_world()`](../../../core/services/era_world_service.py#L359-L364), [`add_location_to_world()`](../../../core/services/era_world_service.py#L367-L383) und [`add_plot_to_world()`](../../../core/services/era_world_service.py#L386-L403) erweitert werden, wobei das Mikroklima-Modul automatisch synchronisiert wird (`ws.chronos.sync_biome(node.id)`). Dank der Härtung **H5 aus Block 18** in [`memory/persistence.py`](../../../memory/persistence.py) (abgesichert durch `test_h5_cross_era_sqlite_syncs_market_calendar_and_expanded_topology` in [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py#L289-L350)) rekonstruiert das Speichern einer `future_2500`-Welt mit neu ergänztem Biom (`orbita_baja`) und das Neuladen auf einem in `aethelgard_medieval` gestarteten Server vollständig:
- die Epoche (`future_2500`), den Kalender (`ticks_per_day`, `days_per_year`) und die Marktwährung (`CS`);
- die live ergänzten Biome und Pässe (`ws.topology`) sowie dynamisch erzeugte Orte und Parzellen;
- die vollständige Integrität aktiver und archivierter Ereignisse (bestätigt in `CS-01` Tag 75 mit `1.676,0 KB` und `invariant_ok = true` sowie in `CS-05` Jahr `1500` mit `3.100` Ereignissen und `1.900` archivierten Einträgen nach vollständigem SQLite-Roundtrip).

---

## 5. Kontinuierliche Epochenmigration, Regionale Koexistenz und Prüfbares Rollback

Eine der anspruchsvollsten Anforderungen der Multi-Epochen-Architektur (PFC §§6.3 und 8.1–8.2) besteht darin, dass **dieselbe Zivilisation von einer Epoche in die nächste übergehen kann, ohne Identität, Familienbindungen, Erinnerungen oder Geschichte zu verlieren** — und dabei sowohl den destruktiven Neustart als auch einen unrealistischen schlagartigen Umbruch auf der gesamten Karte vermeidet.

![Illustration der Graduellen Regionalen Koexistenz — Modernisierter Kern verbunden mit traditionellen Randregionen](../images/v2_01_coexistencia_regional.jpg)

*Abbildung 3. Konzeptdarstellung der in `switch_era()` und `advance_era_coexistence()` implementierten Graduellen Regionalen Koexistenz: Der zentrale Knoten (`hub_biome_id`) übernimmt zuerst die neue Epoche, während periphere Regionen traditionelle Architektur, Institutionen und Praktiken bewahren, bis sie schrittweise von der räumlichen Diffusionswelle erreicht werden.*

### 5.1. Koordinierter Algorithmus für Übergang, Diffusion und Rollback (`core/services/era_world_service.py`)

Das folgende Sequenzdiagramm zeigt die exakte Koordination unter `ws.state_lock` über die sechs Subsysteme der Engine während des gesamten Zyklus aus Migration (`switch_era`), regionaler Diffusion (`advance_era_coexistence`) und prüfbarer Rücknahme (`rollback_last_migration`):

```mermaid
sequenceDiagram
    participant Caller as "API / CLI / Evaluator"
    participant Svc as "era_world_service"
    participant Reg as "EraRegistry"
    participant Gov as "GovernanceEngine"
    participant Env as "Chronos + Markt + Narrativ"
    participant Hist as "WorldHistoryEngine"

    Caller->>Svc: switch_era(ws, "contemporary_2026", force=True)
    Svc->>Reg: get_era("contemporary_2026") + evaluate_compatibility()
    Reg-->>Svc: faction_map (4 -> 4) + mode="transition_rule"
    Svc->>Gov: remap_factions_for_era(target_era, faction_map, npcs, locs)
    Gov-->>Svc: remapped = 205 NPCs (0 Waisen)
    Svc->>Env: configure_calendar() + set_era_context(EUR) + refresh_for_world()
    Svc->>Svc: MigrationRecord(reversible=True) erzeugen + era_coexistence (hub="valle")
    Svc->>Hist: record_event("era_transition", metadata=coexistence)
    Svc-->>Caller: success=True, integration_progress=0.05 (1/20)

    Caller->>Svc: advance_era_coexistence(ws, years=5)
    Svc->>Svc: Traditionsregionen -> adopted_regions ("cantera") befördern
    Svc->>Hist: record_event("cultural_shift", integration_progress=0.10)
    Svc-->>Caller: adopted=["valle","cantera"], traditional=18 Regionen

    Caller->>Svc: rollback_last_migration(ws)
    Svc->>Reg: get_era(last.from_era_id = "aethelgard_medieval")
    Svc->>Gov: remap_factions_for_era(aethelgard_medieval)
    Svc->>Env: Kalender + MP wiederherstellen + pop(MigrationRecord)
    Svc->>Hist: record_event("era_transition", "Prüfbares Rollback")
    Svc-->>Caller: success=True, restored_era="aethelgard_medieval", npcs=205
```

### 5.2. Reale Empirische Validierung über die 205 NPCs von Aethelgard

Im Querschnittsmodul `cross_cutting_v2_modules.era_migration_and_rollback` von [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) führen wir das vollständige Protokoll auf Aethelgard (`seed=2026`) aus. **Abbildung 4** zeigt den schrittweise verifizierten Zustand sowie die reale Karte aller `20` Biome und `162` Orte zum Zeitpunkt `T2`:

![Realer Empirischer Trace von switch_era, Regionaler Koexistenz und Rollback](images/v2_01_fig03_migracion_coexistencia_rollback.svg)

*Abbildung 4. Verifizierte empirische Ergebnisse von `switch_era("contemporary_2026")` → `advance_era_coexistence(years=5)` → `rollback_last_migration()` über die `205` Bewohner und `20` Biome von Aethelgard (`data/v2_aethelgard_longitudinal_report.json`).*

Die verifizierten Befunde dieses Laufs belegen fünf formale Garantien:
1. **Schutz gegen inkompatible Sprünge:** [`EraRegistry.evaluate_compatibility()`](../../../core/era_engine.py#L833-L850) prüft, ob in `source_era.compatible_transitions` eine explizite Übergangsregel existiert. Wird ein undeklarierter Sprung mit `force=False` angefordert, blockiert `switch_era()` die Operation sauber mit `mode = "manual_configuration_required"` und verhindert stille Zustandskorruption.
2. **Deterministisches Fraktions-Remapping ohne verwaiste Agenten:** Die deklarierte Regel `aethelgard_medieval → contemporary_2026` wendet `faction_map` an (`gremio_artesanos → sindicato_tecnico`, `camara_mercantil → camara_empresarial`, `guardia_comarcal → ayuntamiento_civico`, `circulo_erudito → consorcio_academico`) und aktualisiert simultan `GovernanceEngine` sowie `ag.sheet.institutions.factions` aller hydrierten Agenten.
3. **Authentische regionale Koexistenz (Diffusion Zentrum → Peripherie):** Im Moment der Migration (`T1`) übernimmt zunächst nur der zentrale Hub (`hub_biome_id = "valle"`, `14` Orte) die neue Epoche (`integration_progress = 0,05`). Nach `5` simulierten Diffusionsjahren (`T2`) tritt das Nachbarbiom `cantera` (`11` Orte) dem modernen Regime bei (`integration_progress = 0,10`, `25/162` Orte), während die übrigen `18` Randregionen (`137/162` Orte) mittelalterliche Praktiken fortführen und ein prüfbares Ereignis `cultural_shift` in `WorldHistoryEngine` erzeugen. Diese Dynamik modelliert quantitativ die klassische heterogene Raumdiffusion nach Hägerstrand [11] und Rogers [12].
4. **Vollständiger Identitätserhalt (`205/205` NPCs):** Weder der Vorwärtsübergang noch `rollback_last_migration()` löschen einen einzigen Bewohner, episodische Erinnerungen, familiäre Bindungen oder bitemporale Fakten.
5. **Forensische Rückverfolgbarkeit des Rollbacks:** Das Rollback stellt `aethelgard_medieval`, die Währung `MP`, den Kalender und den Markt wieder her, **löscht jedoch niemals Geschichte**: Es fügt ein neues `era_transition`-Ereignis hinzu, das die Rücknahme von `mig_*` explizit dokumentiert, sodass das Geschichtsregister ein prüfbares *Append-only*-Journal für den Welthistoriker bleibt.

---

## 6. Betriebsschnittstellen (REST-API, CLI, Web) und Reproduzierbarkeit

Die multi-epochale deklarative Architektur wird konsistent über alle drei Schnittstellen des Projekts bereitgestellt und wahrt dabei **strikte Rückwärtsparität** zu Serie v1 (`36 GET + 36 POST` aus v1 plus `14 GET + 10 POST` aus v2 in [`core/api_routes.py`](../../../core/api_routes.py)):

| Schnittstelle | Einstiegspunkt / Befehl | Betriebsfunktion |
| :--- | :--- | :--- |
| **REST-API (Lesen)** | `GET /api/v2/era` | Prüfbarer Zustand von `EraPackage`, `Scenario`, Kommunikations-/Mobilitätsprofilen, Koexistenz & `MigrationRecord`-Stack |
| **REST-API (Lesen)** | `GET /api/v2/worlds` | Dynamisch entdeckter Katalog unter `worlds/` mit realen Zählwerten (`Biome`, `Pässe`, `Orte`, `Parzellen`, `NPCs`) |
| **REST-API (Mutation)** | `POST /api/v2/era/switch` | Führt kontinuierliche Migration (`target_era_id`, `force`, `reason`) oder Rollback (`rollback: true`) unter `state_lock` aus |
| **REST-API (Mutation)** | `POST /api/v2/world/reset` | Initialisiert den Server im Betrieb auf beliebige `era_id` / `scenario_id` / `demography_mode` / `world_seed` unter Erhalt von `llm_client` |
| **CLI / Start** | `python server.py --era <id> --world <id> --seed <N> --mode <modus>` | Startet den Webserver direkt in einer der 4 Epochen oder 7 Welten mit festem Seed |
| **Interaktive CLI** | `/era`, `/era switch <id>`, `/world`, `/world reset <id>` | Inspektion, Epochenwechsel und Weltladen im Terminal ([`main.py`](../../../main.py), `175` Zeilen) |
| **Web-Studio** | [`web/cartography_engine.js`](../../../web/cartography_engine.js) + [`web/index.html`](../../../web/index.html) | Dynamische SVG-Vektorkarte, die sich automatisch an beliebige Topologien aus `1..N` Biomen und `0..E` Pässen anpasst |

### Exaktes Reproduzierbarkeitsprotokoll

Jeder Forschende kann sämtliche Metriken, Tabellen und Traces dieses Artikels Ende-zu-Ende ohne Spezialhardware oder Cloud-Abhängigkeiten reproduzieren:

```bash
# 1. Alle 182 Regressionstests validieren (35 Module; die 2 ONNX-Module laufen unter Windows isoliert)
python -m pytest tests --ignore=tests/test_phase2_research.py --ignore=tests/test_phase8_health_justice_and_eval.py -q
python -m pytest tests/test_phase2_research.py -q
python -m pytest tests/test_phase8_health_justice_and_eval.py -q

# 2. Offiziellen Langzeitdatensatz reproduzieren (deterministischer Modus: ~28 s)
python -u -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777

# 3. Optional: gepaarte Live-Evaluation über OpenAI-kompatiblen Endpunkt (FreeLLMAPI / LM Studio)
# (Windows PowerShell)
$env:NPC_LLM_API_KEY="<dein_lokaler_token>"
python -u -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777 --use-live-llm --llm-endpoint http://127.0.0.1:31415/v1 --llm-primary-model command-a --llm-fast-model command-r7b
```

---

## 7. Diskussion, Bekannte Grenzen und Brücke zur Serie v2

Der Übergang von einer festen Mittelalterwelt zu einer universellen deklarativen Engine wirft empirische Fragen und klar zu benennende Grenzen auf:

1. **Parität der Bevölkerungsdichte zwischen Szenarien:** Während `aethelgard_oakhaven_1200` über `205` sorgfältig biografierte NPCs und `162` Orte verfügt, werden die drei alternativen Epochenszenarien (`ostia_nova_100ce`, `metropolis_nova_2026`, `estacion_helios_2500`) und die drei Nachbargesellschaften als *kompakte Startpakete* (`6–12` NPCs) für schnelle Mechanismustests und demografisches Wachstum ausgeliefert; jede langfristige Demografiestudie kann deren Startpopulation allein durch Bearbeiten der jeweiligen `npcs.json` skalieren, ohne die Engine anzufassen.
2. **Listenbasierte Reihenfolge der regionalen Koexistenz:** In der aktuellen Fassung befördert [`advance_era_coexistence()`](../../../core/services/era_world_service.py#L147-L187) Traditionsregionen in deterministischer Katalogreihenfolge; eine natürliche Erweiterung besteht darin, die Diffusionswelle direkt nach geodätischer BFS-Distanz in `ws.topology` und bilateralem Handelsvolumen zwischen Biomen zu gewichten.
3. **Brücke zu den Folgeartikeln der Serie v2:**
   - **[V2-02 (🇪🇸)](../02_historia_causal_percepciones_y_continuidad_generacional.md)** seziert, wie auf dieser Universal-Engine der Kausalgraph `WorldHistoryEngine`, divergente Wahrnehmungen (Propaganda/Gerücht) und die 7-Schichten-Generationenkontinuität operieren.
   - **[V2-03 (🇪🇸)](../03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md)** behandelt die 3-Schichten-Wissenschaftsengine, komponierbare Erfindung und die Weltregel-Sandbox-DSL.
   - **[V2-04 (🇪🇸)](../04_simulacion_multiescala_transiciones_y_multi_sociedad.md)** analysiert die Multiskalen-Simulation (`tick → century`), die Zeitrhythmus-Invarianz (`53×week == 1×year`) und das Multi-Gesellschafts-Ökosystem rund um `soc_forja_alta`, `soc_valle_fluvial` und `soc_isla_bruma`.
   - **[V2-05 (🇪🇸)](../05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** und **[V2-06 (🇪🇸)](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md)** dokumentieren den **Welthistoriker (§16)** (`14/14` live akzeptierte `llm_verified`-Chroniken mit `grounding = 1,00`) sowie das forensische Sicherheitshardening und die PFC §18-Evaluation.
   - Parallel dazu wendet die **[Langzeit-Subserie auf Aethelgard (`CS-00`–`CS-05`, 🇪🇸)](../estudios_longitudinales/README.md)** diese Engine von `T=0` und `90 Tagen` (direkter Vergleich zu Serie v1) bis auf `300 Jahre` und Zwillingswelten an.

---

## 8. Wissenschaftliche Referenzen, Quellcode und Datensätze

### 8.1. Wissenschaftliche und Technische Literatur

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
11. **Hägerstrand, T. (1967).** *Innovation Diffusion as a Spatial Process.* (Übers. A. Pred). University of Chicago Press.
12. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5. Aufl.). Free Press / Simon & Schuster.
13. **Nystrom, R. (2014).** *Game Programming Patterns* (Kapitel *Type Object*, *Component* & *Bytecode / Data-Driven Architecture*). Genever Benning. https://gameprogrammingpatterns.com/
14. **Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023).** *CoALA: Cognitive Architectures for Language Agents.* Transactions on Machine Learning Research (TMLR) / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
15. **MITRE Corporation (2024–2026).** *CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal').* Common Weakness Enumeration. https://cwe.mitre.org/data/definitions/22.html
16. **Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024).** *Generative Agent Simulations of 1,000 People.* arXiv:2411.10109. https://arxiv.org/abs/2411.10109
17. **Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024).** *Large Language Models and Games: A Survey and Roadmap.* IEEE Transactions on Games / arXiv:2402.18659. https://arxiv.org/abs/2402.18659
18. **Newman, M. E. J. (2018).** *Networks* (2. Aufl.). Oxford University Press. https://doi.org/10.1093/oso/9780198805090.001.0001
19. **Hipp, D. R. / SQLite Consortium.** *Write-Ahead Logging (WAL) & Atomic Commit in SQLite.* https://www.sqlite.org/wal.html

### 8.2. Direkte Rückverfolgbarkeit zu Quellcode, Manifesten und Datensätzen des Labors

- **Multi-Epochen-Engine & Epochenregister:** [`core/era_engine.py`](../../../core/era_engine.py) (`CurrencySpec`, `CalendarSpec`, `BiomeSpec`, `EraPackage`, `Scenario`, `MigrationRecord`, `EraRegistry`, `era_terms`, `build_locations_and_plots_from_scenario`).
- **Deklarativer Welt-Loader & Validator:** [`core/world_loader.py`](../../../core/world_loader.py) (`discover_world_ids`, `_validate_safe_world_id`, `_normalize_biomes_and_passes`, `validate_world_package`, `load_world_package`, `list_worlds_summary`).
- **Dynamischer Raumgraph (`1..N` Biome, `0..E` Pässe):** [`core/spatial_topology.py`](../../../core/spatial_topology.py) (`BiomeNode`, `SpatialPass`, `_ClassOrInstanceMethod`, `SpatialTopologyNetwork`).
- **Dienst für Migration, Koexistenz, Rollback & Live-Expansion:** [`core/services/era_world_service.py`](../../../core/services/era_world_service.py) (`get_era_status`, `switch_era`, `advance_era_coexistence`, `rollback_last_migration`, `add_biome_to_world`, `add_location_to_world`, `add_plot_to_world`, `reset_world_to_era`).
- **Server-Fassade, API-Routen & Multi-Epochen-Persistenz:** [`core/world_server.py`](../../../core/world_server.py) (`569` Z.), [`core/api_routes.py`](../../../core/api_routes.py), [`memory/persistence.py`](../../../memory/persistence.py) (`SQLiteStateStore`), [`web/cartography_engine.js`](../../../web/cartography_engine.js).
- **Manifeste der 4 Kanonischen Epochen:** [`eras/antiquity_100ce.json`](../../../eras/antiquity_100ce.json), [`eras/aethelgard_medieval.json`](../../../eras/aethelgard_medieval.json), [`eras/contemporary_2026.json`](../../../eras/contemporary_2026.json), [`eras/future_2500.json`](../../../eras/future_2500.json).
- **Weltpakete der 7 Deklarativen Welten:** [`worlds/aethelgard_oakhaven_1200/`](../../../worlds/aethelgard_oakhaven_1200/manifest.json), [`worlds/ostia_nova_100ce/`](../../../worlds/ostia_nova_100ce/manifest.json), [`worlds/metropolis_nova_2026/`](../../../worlds/metropolis_nova_2026/manifest.json), [`worlds/estacion_helios_2500/`](../../../worlds/estacion_helios_2500/manifest.json), [`worlds/soc_forja_alta/`](../../../worlds/soc_forja_alta/manifest.json), [`worlds/soc_valle_fluvial/`](../../../worlds/soc_valle_fluvial/manifest.json), [`worlds/soc_isla_bruma/`](../../../worlds/soc_isla_bruma/manifest.json).
- **Experimentalskript & Offizieller Empirischer Datensatz:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Automatisierte Testsuiten:** [`tests/test_bloque10_dynamic_worlds.py`](../../../tests/test_bloque10_dynamic_worlds.py), [`tests/test_v2_api_cli.py`](../../../tests/test_v2_api_cli.py), [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py).
- **Vorgängerkontext aus Serie v1:** [Artikel 01 — Entkoppelte Kognitive Architektur (Aethelgard v40)](../../articles/de/01_introduccion_arquitectura_cognitiva_desacoplada.md) · [Bibliografisches Kompendium zum NPC-Gedächtnis (`fuentes_memoria_npc.txt`)](../../../fuentes_memoria_npc.txt).

---

[🏠 Index Serie V2](README.md) · [▶️ V2-02: Kausale Geschichte & 7-Schichten-Kontinuität (🇪🇸)](../02_historia_causal_percepciones_y_continuidad_generacional.md) · [⏳ Langzeitstudien (90T → 300J, 🇪🇸)](../estudios_longitudinales/README.md) · [📚 Haupt-README](../../../README.de.md)
