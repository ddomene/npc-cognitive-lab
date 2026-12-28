# Article V2-01 — Du Monde Médiéval au Moteur Universel Multi-Époques et Topologie 100 % Déclarative

> ⬅️ [Retour au README principal](../../../README.fr.md) · 📚 [Index de la Série Scientifique v2](README.md) · ▶️ [Article V2-02 : Histoire Causale et Continuité en 7 Couches](02_historia_causal_percepciones_y_continuidad_generacional.md) · ⏳ [Études de Cas Longitudinales (Aethelgard 90j → 300a)](estudios_longitudinales/README.md)  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../01_motor_multiepoca_y_topologia_declarativa.md) · [🇬🇧 English](../en/01_motor_multiepoca_y_topologia_declarativa.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../de/01_motor_multiepoca_y_topologia_declarativa.md)
>
> **Série :** NPC Cognitive Lab v2.0 — Documentation Scientifique Intégrale (Article **V2-01** sur 06)  
> **Version d'architecture auditée :** Moteur `ENGINE_VERSION = 2.0.0` · `SCHEMA_VERSION = 2` (Blocs `0–18`)  
> **État de vérification :** `182/182` tests `pytest` au vert · `all_invariants_ok = true` · Jeu de données empirique reproductible dans [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`, `twin_seed=7777`)

![Couverture éditoriale de NPC Cognitive Lab v2.0 — Quatre civilisations historiques opérant sur un même substrat topologique et cognitif universel](../images/v2_01_portada_motor_multiepoca.jpg)

---

## Résumé (*Abstract*)

La première génération de **NPC Cognitive Lab** (*Aethelgard v40*, documentée dans la [Série v1](../../articles/fr/README.md)) a démontré que le découplage de la mémoire persistante 6-modale, du contrôle opérationnel déterministe (*Fast Decision Gate*) et de la dynamique socio-économique vis-à-vis de l'inférence du LLM permet de simuler `205` agents autonomes pendant `91` jours avec une économie de `98,9 %` en jetons et `100 %` de précision factuelle. Toutefois, lorsqu'il s'est agi d'étendre le laboratoire vers des échelles séculaires (décennies et siècles) ou de comparer des sociétés issues d'époques historiques distinctes, une limite ontologique héritée de la plupart des simulateurs d'agents génératifs est apparue : **le couplage implicite entre le moteur cognitif et un unique cadre fixe** (20 biomes médiévaux statiques, devise en Pièces d'Argent, factions guildiennes codées en dur et catalogues monolithiques).

Ce premier article de la **Série v2** présente la réingénierie fondatrice qui transforme le simulateur en un **Moteur Universel Multi-Époques à Topologie 100 % Déclarative** (`ENGINE_VERSION = 2.0.0`, `SCHEMA_VERSION = 2`). L'architecture introduit une séparation ontologique stricte en trois plans indépendants : (1) un **Moteur Universel** (`core/` et `memory/`) entièrement agnostique vis-à-vis de l'époque et de la géographie ; (2) des **Paquets d'Époque** déclaratifs ([`EraPackage`](../../../core/era_engine.py), `eras/*.json`) paramétrant la devise, le calendrier, les factions, les régimes d'héritage (`equal_split`, `primogeniture`, `communal_trust`), les profils de communication (`0,85×` à `4,0×`, fidélité `78 %–96 %`), les profils de mobilité (`1,0×` à `6,0×`, résilience climatique `10 %–90 %`), les biens économiques et les règles de transition ; et (3) des **Paquets Territoriaux Déclaratifs** ([`worlds/<world_id>/`](../../../worlds/), chargés par [`core/world_loader.py`](../../../core/world_loader.py)) à **cardinalité entièrement arbitraire** (`1..N` biomes, `0..E` passages, `1..M` lieux et `0..K` parcelles), dotés d'une normalisation bidirectionnelle automatique `neighbors ↔ passes`, d'une validation référentielle stricte et d'un confinement anti-*path traversal* (`CWE-22`).

Nous validons empiriquement le moteur sur **4 époques canoniques** (*Antiquité 100 ap. J.-C.*, *Aethelgard 1200*, *Contemporaine 2026*, *Station Helios 2500*) et **7 paquets territoriaux** découverts dynamiquement (`39` biomes, `47` passages, `209` lieux, `114` parcelles et `257` PNJ au total, avec des topologies variant de `2` à `20` biomes et de `5` à `162` lieux sans modifier une seule ligne de code). De plus, nous démontrons en exécution réelle la **migration continue sans perte d'identité** (`switch_era()` de `aethelgard_medieval` vers `contemporary_2026`), la **coexistence régionale graduelle** (`advance_era_coexistence()` : `2/20` régions adoptées = `10 %` face à `18/20` traditionnelles après `5` ans), la **réversion auditable** (`rollback_last_migration()` préservant les `205/205` PNJ et l'intégralité de l'histoire), l'**expansion topologique à chaud** (`add_biome`, `add_location`, `add_plot`) et la **synchronisation SQLite multi-époques** (`H5`).

**Mots-clés :** *Moteur Multi-Époques, Simulation de Civilisations, Architecture Data-Driven, Topologie Spatiale Déclarative, EraPackage, Migration Continue d'État, Coexistence Régionale, Systèmes Multi-Agents (ABM), PNJ Génératifs.*

---

## 1. Motivation Scientifique : Pourquoi un Monde Fixe Bloque l'Histoire Émergente

Une grande partie de la recherche contemporaine sur les agents génératifs pilotés par LLM — de *Generative Agents / Smallville* [1] à *Project Sid* [2], *AgentSociety* [3], *Concordia* [4] ou les bancs locaux comme *GARP* [5] — partage un schéma récurrent documenté dans la cartographie systématique de Mian et al. (2026) portant sur `377` publications [6] : les scénarios sont conçus comme des **dioramas fermés à horizon court** (heures, jours ou quelques semaines) où l'environnement, les institutions, les ressources et la carte demeurent des constantes figées couplées au code source.

Dans notre propre **Série v1 (Aethelgard v40)**, ce choix a été pragmatique afin de résoudre d'abord les problèmes critiques de mémoire et de contrôle (cortex 6-modal, bi-temporalité, RRF à 5 canaux et *Fast Decision Gating*). Néanmoins, dès que l'objectif scientifique devient l'étude de l'**histoire émergente à travers les générations et les siècles** — telle que la formulent la modélisation historique à base d'agents classique (*Sugarscape* [7], *Artificial Anasazi* [8], *Seshat* [9]) et le protocole formel de documentation *ODD* [10] —, un monde rigide engendre cinq pathologies structurelles :

1. **Contamination ontologique du moteur (*Hardcoded Lore Leakage*) :** si les modules d'économie, de gouvernance, de climat ou de dialogue supposent des noms littéraux (`"valle"`, `"harina"`, `"Monedas de Plata"`, `"Taberna El Roble"`, `"gremio_artesanos"`), il devient impossible de vérifier si un phénomène émergent (par exemple, une crise des prix suivie d'une polarisation factionnelle) découle de la dynamique cognitive universelle ou de règles médiévales *ad hoc*.
2. **Immobilité de la cardinalité territoriale :** fixer des constantes telles que *« 20 biomes, 162 lieux, 100 parcelles »* empêche d'instancier dans le même moteur une cité portuaire compacte (`4` biomes, `12` lieux), une enclave insulaire isolée (`2` biomes, `5` lieux), une station orbitale (`3` biomes, `6` lieux), ou encore d'étendre un monde vivant lorsque ses habitants colonisent un nouveau territoire.
3. **Impossibilité d'évolution inter-époques continue :** dans un moteur couplé, changer d'époque oblige à redémarrer le simulateur de zéro, détruisant généalogies, mémoires bi-temporelles, réputations héritées et traces causales.
4. **Transitions artificielles instantanées :** dans l'histoire réelle, les transformations technologiques et institutionnelles ne se produisent jamais de façon instantanée et uniforme sur l'ensemble du territoire ; elles se diffusent spatialement depuis les noyaux urbains vers les périphéries rurales en engendrant une **coexistence asymétrique** [11, 12].
5. **Fragilité de la persistance et de la migration de schéma :** lorsque coexistent plusieurs époques et des topologies étendues dynamiquement, un magasin SQLite couplé à un unique catalogue statique perd les nouveaux biomes, désynchronise la devise du marché ou corrompt le calendrier lors du rechargement d'états entre époques.

### Principe de conception de NPC Cognitive Lab v2.0

L'architecture v2 répond à ces cinq pathologies par un principe inspiré des patrons *Data-Driven Design* en ingénierie de moteurs [13] ainsi que de la séparation formelle entre mécanisme et contenu de *CoALA* [14] et *Concordia* [4] :

> **Le moteur cognitif et social ne doit savoir ni en quel siècle ni sur quelle planète il opère.** Toute entité dépendante de l'époque (devise, calendrier, factions, héritage, canaux d'information, transport, biens de base, lexique) est déclarée dans un **`EraPackage`** (`eras/*.json`) ; toute entité dépendante de la géographie (biomes, passages, lieux, parcelles, population initiale) est déclarée dans un **paquet territorial** (`worlds/<world_id>/`). Le moteur exécute des règles universelles sur ces deux artefacts.

---

## 2. Le Triangle Ontologique de v2.0 : Moteur Universel, `EraPackage` et `Scenario`

La **Figure 1** résume la séparation stricte en trois plans mise en œuvre à partir du Bloc 1 et consolidée jusqu'au Bloc 18. Aucun module du noyau (`WorldServer`, `GovernanceEngine`, `CityResourceMarket`, `ChronosWeatherEngine`, `KinshipEngine`, `WorldHistoryEngine`, `ScienceAndInventionEngine`, `WorldHistorian`) ne dépend plus de constantes médiévales figées.

![Triangle Ontologique de NPC Cognitive Lab v2.0 — Moteur Universel, Époques et Mondes Déclaratifs](images/v2_01_fig01_arquitectura_universal_v2.svg)

*Figure 1. Architecture générale du Moteur Universel Multi-Époques (`ENGINE_VERSION = 2.0.0`, `SCHEMA_VERSION = 2`) : (1) Paquets d'Époque (`EraPackage` dans `eras/*.json`), (2) Paquets Territoriaux 100 % déclaratifs (`worlds/<id>/` à cardinalité libre et pipeline de validation/sécurité), (3) Façade `WorldServer` agnostique de l'époque (`569` lignes), et couche opérationnelle de migration continue, persistance SQLite v2 et surfaces API/CLI/Web.*

### 2.1. Modèle de Données Formel (`core/era_engine.py` et `core/spatial_topology.py`)

Le diagramme Entité-Relation suivant reflète les `dataclasses` exactes définies dans [`core/era_engine.py`](../../../core/era_engine.py#L35-L252), [`core/spatial_topology.py`](../../../core/spatial_topology.py#L20-L117) et [`core/world_catalog.py`](../../../core/world_catalog.py) :

```mermaid
erDiagram
    EraPackage ||--|| CurrencySpec : "définit la devise"
    EraPackage ||--|| CalendarSpec : "définit le calendrier"
    EraPackage ||--o{ Scenario : "paramétré par"
    EraPackage ||--o{ MigrationRecord : "effectue une transition via"
    Scenario ||--|{ BiomeNode : "contient 1..N"
    BiomeNode ||--o{ SpatialPass : "relie 0..E"
    BiomeNode ||--|{ LocationSpace : "héberge 1..M"
    BiomeNode ||--o{ BuildablePlot : "offre 0..K"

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

### 2.2. Résolution Déterministe des Factions, du Lexique et du Contexte Économique

Au lieu de branchements `if/elif` dispersés dans le code, [`EraPackage`](../../../core/era_engine.py#L92-L187) encapsule quatre mécanismes universels consommés de façon polymorphe par n'importe quel sous-système :

1. **Affectation déterministe des factions ([`assign_faction_for_role()`](../../../core/era_engine.py#L125-L148)) :** évalue en cascade (a) les correspondances de mots-clés du métier (`role_keywords`), (b) les biomes préférentiels assortis de listes d'exclusion (`biome_defaults` / `biome_exclude_role_keywords`, par exemple pour éviter de classer des boulangers côtiers parmi les douaniers), et (c) la faction marquée `is_default`. Ainsi, le même algorithme affecte un potier de `100 ap. J.-C.` au `colegio_artesanos`, un boulanger de `1200` au `gremio_artesanos`, une ingénieure de `2026` au `sindicato_tecnico` et une biotechnologue de `2500` au `cuerpo_ingenieria_orbital`.
2. **Projection des profils de communication ([`get_communication_profile()`](../../../core/era_engine.py#L156-L171)) :** déduit automatiquement de `communication_mobility.channels` si l'époque dispose d'une diffusion inter-régionale instantanée (`cross_region_enabled`), combien de sauts topologiques parcourt chaque impulsion d'information (`max_hops_per_pulse ∈ {1, 2, 4}`) et quelle est la fidélité de transmission face à la distorsion par rumeur (`fidelity ∈ {0.78, 0.88, 0.96}`).
3. **Projection des profils de mobilité ([`get_travel_profile()`](../../../core/era_engine.py#L173-L186)) :** calcule le multiplicateur de vitesse (`speed_multiplier`), le facteur de coût (`cost_factor`) et la **résilience climatique** (`weather_resilience ∈ [0.10, 0.90]`), qui atténue physiquement la probabilité de coupure des routes dans `get_spatial_map()` selon l'infrastructure de l'époque.
4. **Injection du lexique et de la devise ([`era_terms()`](../../../core/era_engine.py#L853-L874)) :** expose `world_name`, `settlement_name`, `currency_symbol`, `currency_name`, `assembly_label`, `social_hub_label` et `guild_label` aux moteurs de simulation, d'économie, de parenté et aux services, complétés par le contexte d'époque (`era_id`/`era_name`/`currency_name`) injecté dans les *prompts* de [`core/llm_client.py`](../../../core/llm_client.py#L915-L919), de `CityResourceMarket` et des rapports de l'Historien.

---

## 3. Les 4 Époques Canoniques et leurs Profils Opérationnels Réels

Le registre [`EraRegistry`](../../../core/era_engine.py#L730-L850) découvre dynamiquement tout fichier JSON présent dans [`eras/`](../../../eras/) — avec priorité sur les constructeurs internes, ce qui permet d'introduire de nouvelles époques telles que la Révolution Industrielle ou une colonie martienne sans toucher au code Python —. Les quatre époques canoniques vérifiées dans [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`CS-00_baseline.universal_eras_inventory`) couvrent un arc civilisationnel de **2 400 ans** :

| Dimension Opérationnelle | Antiquité Classique (`antiquity_100ce`) | Moyen Âge Central (`aethelgard_medieval`) | Ère Contemporaine (`contemporary_2026`) | Ère Orbitale (`future_2500`) |
| :--- | :---: | :---: | :---: | :---: |
| **Scénario par défaut** | `ostia_nova_100ce` | `aethelgard_oakhaven_1200` | `metropolis_nova_2026` | `estacion_helios_2500` |
| **Année initiale / Suffixe** | `100 ap. J.-C.` | `1200 ap. J.-C.` | `2026` *(sans suffixe)* | `2500 E.O.` *(Ère Orbitale)* |
| **Devise (`CurrencySpec`)** | Deniers (`DN`) | Pièces d'Argent (`MP`) | Euros (`EUR`) | Crédits Solaires (`CS`) |
| **Gouvernance (`social_norms`)** | `senado_y_asamblea_civica` | `asamblea_comunal_gremial` | `consejo_municipal_abierto` | `asamblea_participativa_digital` |
| **Régime d'héritage** | `equal_split` | `primogeniture` | `equal_split` | `communal_trust` |
| **Apprentissage obligatoire** | Oui (`apprenticeship_required`) | Oui (`apprenticeship_required`) | Non | Non |
| **Factions (4 par époque)** | `colegio_artesanos`, `mercaderes_maritimos`, `senado_patricio`, `escuela_filosofica` | `gremio_artesanos`, `camara_mercantil`, `guardia_comarcal`, `circulo_erudito` | `sindicato_tecnico`, `camara_empresarial`, `ayuntamiento_civico`, `consorcio_academico` | `cuerpo_ingenieria_orbital`, `consorcio_suministros_solares`, `asamblea_estacion_helios`, `instituto_ciencia_abierta` |
| **Canaux de communication** | `oral`, `heraldo_foro`, `rollo_papiro`, `correo_maritimo` | `oral`, `mensajero_a_pie`, `correo_a_caballo`, `pergamino_manuscrito` | `oral`, `red_digital`, `prensa_local`, `publicacion_cientifica_abierta` | `oral`, `red_cuantica_estacion`, `repositorio_abierto_orbital` |
| **Diffusion / Sauts / Fidélité** | `0,85×` · `1` saut · `78 %` | `1,00×` · `1` saut · `78 %` | `2,40×` · `4` sauts · `96 %` | `4,00×` · `4` sauts · `96 %` |
| **Diffusion inter-régionale** | Non (locale par adjacence) | Non (locale par adjacence) | **Oui (`cross_region=True`)** | **Oui (`cross_region=True`)** |
| **Modes de transport** | `a_pie`, `carro_bueyes`, `trirreme_mercante` | `a_pie`, `carreta`, `caballo`, `goleta_costera` | `metro_urbano`, `vehiculo_electrico`, `ferrocarril`, `buque_portacontenedores` | `capsula_maglev`, `lanzadera_orbital` |
| **Vitesse / Coût / Résil. climat** | `1,0×` · `1,20` · **`10 %`** | `1,2×` · `1,00` · **`25 %`** | `3,0×` · `0,55` · **`75 %`** | `6,0×` · `0,35` · **`90 %`** |
| **Manifeste JSON sur disque** | [`antiquity_100ce.json`](../../../eras/antiquity_100ce.json) (`7 850 o`) | [`aethelgard_medieval.json`](../../../eras/aethelgard_medieval.json) (`7 991 o`) | [`contemporary_2026.json`](../../../eras/contemporary_2026.json) (`7 939 o`) | [`future_2500.json`](../../../eras/future_2500.json) (`7 077 o`) |

La **Figure 2** visualise conjointement les données réelles de `CS-00` pour les quatre époques (Panneau A) ainsi que la distribution des cardinalités des sept mondes déclaratifs chargés depuis [`worlds/`](../../../worlds/) (Panneau B).

![Profils Opérationnels de 4 Époques et Cardinalité Réelle des 7 Mondes Déclaratifs](images/v2_01_fig02_comparativa_4_epocas_7_mundos.svg)

*Figure 2. Panneau A : comparaison empirique de la vitesse de déplacement (`1,0×–6,0×`), de la diffusion sociale (`0,85×–4,0×`), de la résilience climatique (`10 %–90 %`) et de la fidélité de transmission (`78 %–96 %`) entre les quatre époques canoniques. Panneau B : décomptes réels (biomes, passages, lieux, parcelles, PNJ) découverts dynamiquement dans les 7 paquets JSON de `worlds/` (`seed=2026`).*

### Conséquence directe sur la dynamique émergente

On observera que ces paramètres **ne sont nullement cosmétiques** : ils modifient de manière mesurable les équations opérationnelles du simulateur :
- Dans `antiquity_100ce` et `aethelgard_medieval`, l'absence de médias inter-régionaux (`max_hops_per_pulse = 1`, `fidelity = 0.78`) favorise la fragmentation des rumeurs locales, les perceptions divergentes et les goulets d'étranglement logistiques lorsqu'une tempête coupe un passage (`weather_resilience = 0.10–0.25`), exactement comme nous le vérifierons dans le dossier causal de `CS-01`.
- Dans `contemporary_2026` et `future_2500`, les réseaux numériques et quantiques (`max_hops_per_pulse = 4`, `fidelity = 0.96`, `cross_region_enabled = True`) accélèrent jusqu'à `4×` la diffusion scientifique et institutionnelle, tandis que la résilience climatique (`75 %–90 %`) et le régime d'héritage `communal_trust` de la *Station Helios* transforment l'accumulation patrimoniale intergénérationnelle.

---

## 4. Topologie Spatiale 100 % Déclarative et Cardinalité Arbitraire (`1..N`, `1..M`, `0..K`)

Jusqu'au Bloc 9, bien que les époques fussent déjà découplées, Aethelgard conservait encore des constantes spatiales partiellement couplées (`20` biomes dans `SpatialTopologyNetwork.BIOMES` et des listes fixes de lieux/parcelles). Au **Bloc 10**, le découplage intégral a été réalisé à travers deux modules clés : [`core/world_loader.py`](../../../core/world_loader.py) et la refactorisation de [`core/spatial_topology.py`](../../../core/spatial_topology.py) en instance par monde (`ws.topology`).

### 4.1. Anatomie d'un Paquet Territorial (`worlds/<world_id>/`)

Chaque monde ou société voisine est défini par un répertoire autonome sous [`worlds/`](../../../worlds/) (ou un fichier consolidé unique `worlds/<world_id>.json`) :

```text
worlds/<world_id>/
├── manifest.json     # scenario_id, era_id, society_id, mode, start_year, hub_biome_id, initial_events
├── biomes.json       # { "biomes": [1..N BiomeNode], "passes": [0..E SpatialPass] }
├── locations.json    # [1..M LocationSpace] avec region, space_type, owner_npc, capacity
├── plots.json        # [0..K BuildablePlot] avec region, area_m2, required_wood/stone, cost_silver
└── npcs.json         # Population initiale (ou référence relative `npcs_file` au catalogue partagé)
```

À titre d'exemple minimal reproductible, [`worlds/estacion_helios_2500/manifest.json`](../../../worlds/estacion_helios_2500/manifest.json) ne requiert que `20` lignes de JSON pour démarrer une civilisation orbitale complète de `3` biomes, `3` passages, `6` lieux, `1` parcelle et `8` PNJ :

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

### 4.2. Pipeline de Découverte, Confinement de Sécurité et Validation Référentielle

Le chargement de paquets territoriaux arbitraires depuis le disque introduit deux risques classiques d'ingénierie : l'**incohérence référentielle** (lieux, parcelles ou PNJ pointant vers des biomes inexistants, ou adjacences asymétriques) et les **vulnérabilités de traversée de répertoire (*path traversal*, `CWE-22`)** [15] lorsqu'un paramètre HTTP ou CLI malveillant demande `world_id = "../../etc/passwd"`. [`core/world_loader.py`](../../../core/world_loader.py#L41-L253) implémente un pipeline déterministe en cinq étapes :

```mermaid
flowchart TD
    A["Requête world_id (API / CLI / EraRegistry)"] --> B["_validate_safe_world_id()"]
    B -->|"Contient '/', '\\', '..', ':', NUL ou sort de realpath(WORLDS_DIR)"| ERR1["ValueError bloqué (Anti-Path-Traversal H3)"]
    B -->|"Chemin confiné valide"| C["_read_json_cached() avec clé path::mtime"]
    C --> D["_normalize_biomes_and_passes()"]
    D -->|"Synchronise bidirectionnellement neighbors <-> passes et dérive les routes manquantes"| E["validate_world_package()"]
    E -->|"0 biome, 0 lieu, IDs dupliqués ou clé étrangère rompue dans pass/location/plot/npc"| ERR2["ValueError avec liste exhaustive des erreurs"]
    E -->|"Intégrité 100 % valide"| F["Copie fraîche immuable -> Scenario + SpatialTopologyNetwork(ws.topology)"]
```

Quatre propriétés de conception se distinguent dans ce pipeline :
1. **Isolation du cache par copie propre ([`_read_json_cached()`](../../../core/world_loader.py#L25-L33)) :** la chaîne JSON brute est mise en cache et indexée par `path::mtime`, tandis que chaque appel renvoie un arbre fraîchement désérialisé via `json.loads()`, ce qui évite toute mutation croisée entre mondes jumeaux (`seed=2026` vs. `seed=7777`) et détecte automatiquement les modifications sur disque.
2. **Confinement strict via `os.path.realpath` et `os.path.commonpath` ([`_validate_safe_world_id()`](../../../core/world_loader.py#L167-L184)) :** durci lors du Bloc 18 (`H3`), il bloque toute évasion par barres obliques, lettres de lecteur Windows, octets nuls ou liens symboliques hors de `WORLDS_DIR`.
3. **Normalisation bidirectionnelle `neighbors ↔ passes` ([`_normalize_biomes_and_passes()`](../../../core/world_loader.py#L125-L164)) :** si un auteur déclare uniquement `neighbors` dans `biomes.json`, le chargeur génère automatiquement les passages `SpatialPass` symétriques ; s'il déclare des passages explicites dotés de règles climatiques (`blocked_by`), il complète les listes `neighbors` aux deux extrémités.
4. **Zéro comptage fixe dans [`validate_world_package()`](../../../core/world_loader.py#L55-L122) :** seules sont exigées les conditions `len(biomes) >= 1`, `len(locations) >= 1`, l'unicité des identifiants et l'intégrité référentielle des clés étrangères (`pass.from/to_biome ∈ biome_ids`, `location.region ∈ biome_ids`, `plot.region ∈ biome_ids`, `npc.residence_id/workplace_id ∈ loc_ids`). Un monde composé d'`1` biome et `0` parcelle est tout aussi valide qu'Aethelgard avec `20` biomes et `100` parcelles.

### 4.3. Catalogue Empirique des 7 Paquets Territoriaux Vérifiés (`CS-00`)

Au démarrage de la batterie longitudinale (`CS-00`, `4 269,35 ms` d'audit intégral incluant l'instanciation de l'ensemble des époques), [`EraRegistry.list_worlds_summary()`](../../../core/era_engine.py#L790-L792) découvre et vérifie les **7 paquets déclaratifs** actifs dans le dépôt :

| `world_id` | Époque (`era_id`) | Mode | Hub (`hub_biome_id`) | Biomes | Passages | Lieux | Parcelles | PNJ | Profil Territorial |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`aethelgard_oakhaven_1200`** | `aethelgard_medieval` | `continuous` | `valle` | **`20`** | **`30`** | **`162`** | **`100`** | **`205`** | Scénario complet de référence (92 familles, 205 rôles uniques, 11 mariages initiaux) |
| **`ostia_nova_100ce`** | `antiquity_100ce` | `continuous` | `foro_ciudad` | `4` | `4` | `12` | `3` | `12` | Cité portuaire méditerranéenne (céramique, bronze, sénat et bibliothèque de papyrus) |
| **`metropolis_nova_2026`** | `contemporary_2026` | `independent` | `distrito_central` | `4` | `4` | `10` | `2` | `10` | Métropole contemporaine sans dépendances médiévales (métro électrique, laboratoires, parc) |
| **`estacion_helios_2500`** | `future_2500` | `independent` | `anillo_biodomo` | `3` | `3` | `6` | `1` | `8` | Station orbitale munie de biodômes, laboratoires de fusion et réseaux quantiques |
| **`soc_forja_alta`** | `aethelgard_medieval` | `continuous` | `ciudadela_forja` | `3` | `2` | `7` | `3` | `8` | Société voisine montagnarde : métallurgie, hauts fourneaux et mine profonde |
| **`soc_valle_fluvial`** | `aethelgard_medieval` | `continuous` | `ribera_canales` | `3` | `3` | `7` | `3` | `8` | Société voisine agraire : canaux d'irrigation, moulins hydrauliques et agronomie |
| **`soc_isla_bruma`** | `aethelgard_medieval` | `continuous` | `rada_bruma` | `2` | `1` | `5` | `2` | `6` | Société voisine insulaire isolée : navigation, astronomie et conservation marine |
| **Total écosystème (`7` mondes)** | **4 époques** | — | — | **`39`** | **`47`** | **`209`** | **`114`** | **`257`** | **Plage vérifiée : `2–20` biomes · `1–30` passages · `5–162` lieux · `1–100` parcelles** |

Dans le scénario phare **`aethelgard_oakhaven_1200`**, la répartition des `162` lieux à travers ses `20` biomes reflète l'hétérogénéité organique de la vallée centrale et de ses périphéries (`valle` : `14`, `lago` : `13`, `isla` : `12`, `cantera` : `11`, `granja` : `11`, `costa` : `11`, `volcan` : `11`, `bosque` : `10`, `montana` : `10`, `pantano` : `10`, `desierto` : `10`, `subterraneo` : `10`, `fiordos` : `4`, `tundra` : `4`, `monolitos` : `4`, `estepa` : `4`, `canon` : `4`, `ceniza` : `3`, `delta` : `3`, `selva` : `3`).

### 4.4. Rétrocompatibilité Duale, Expansion à Chaud et Persistance SQLite Multi-Époques

Afin de ne briser aucune des 36 routes GET / 36 routes POST héritées de la Série v1 ni leurs tests de régression, [`SpatialTopologyNetwork`](../../../core/spatial_topology.py#L147-L185) emploie le descripteur [`_ClassOrInstanceMethod`](../../../core/spatial_topology.py#L147-L155) :
- Lorsqu'il est invoqué sur une instance concrète (`ws.topology.find_travel_route(...)`), l'algorithme BFS opère strictement sur le graphe dynamique de ce monde ou de cette société.
- Lorsqu'un code hérité v1 appelle `SpatialTopologyNetwork.find_travel_route(...)` sur la classe, il résout de façon transparente le catalogue par défaut chargé depuis `worlds/aethelgard_oakhaven_1200/biomes.json`.

En outre, la topologie **ne reste pas figée après le démarrage**. Un monde en cours d'exécution peut croître dynamiquement à chaud via [`add_biome_to_world()`](../../../core/services/era_world_service.py#L359-L364), [`add_location_to_world()`](../../../core/services/era_world_service.py#L367-L383) et [`add_plot_to_world()`](../../../core/services/era_world_service.py#L386-L403), ce qui synchronise automatiquement le moteur microclimatique (`ws.chronos.sync_biome(node.id)`). Et grâce au durcissement **H5 du Bloc 18** dans [`memory/persistence.py`](../../../memory/persistence.py) (vérifié par `test_h5_cross_era_sqlite_syncs_market_calendar_and_expanded_topology` dans [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py#L289-L350)), sauvegarder un monde de `future_2500` doté d'un biome fraîchement ajouté (`orbita_baja`) puis le recharger sur un serveur initialisé en `aethelgard_medieval` reconstruit intégralement :
- L'époque (`future_2500`), le calendrier (`ticks_per_day`, `days_per_year`) et la devise du marché (`CS`).
- Les biomes et passages étendus à chaud (`ws.topology`) ainsi que les lieux et parcelles créés dynamiquement.
- L'intégrité complète des événements actifs et archivés (confirmée dans `CS-01` Jour 75 avec `1 676,0 Ko` et `invariant_ok = true`, et dans `CS-05` Année `1500` avec `3 100` événements et `1 900` archives intacts après aller-retour SQLite).

---

## 5. Migration Continue entre Époques, Coexistence Régionale et Réversion Auditable

L'une des exigences les plus délicates de la conception multi-époques (PFC §§6.3 et 8.1–8.2) consiste à permettre qu'**une même civilisation évolue d'une époque à une autre sans perdre son identité, ses liens familiaux, sa mémoire ni son histoire**, tout en évitant à la fois la réinitialisation destructive et le basculement instantané irréaliste sur l'ensemble de la carte.

![Illustration de la Coexistence Régionale Graduelle — Noyau modernisé relié à des régions périphériques traditionnelles](../images/v2_01_coexistencia_regional.jpg)

*Figure 3. Représentation conceptuelle de la Coexistence Régionale Graduelle implémentée dans `switch_era()` et `advance_era_coexistence()` : le nœud central (`hub_biome_id`) adopte en premier la nouvelle époque tandis que les régions périphériques conservent architecture, institutions et pratiques traditionnelles jusqu'à être progressivement atteintes par l'onde de diffusion spatiale.*

### 5.1. Algorithme Coordonné de Transition, Diffusion et Rollback (`core/services/era_world_service.py`)

Le diagramme de séquence ci-dessous détaille la coordination exacte sous `ws.state_lock` entre les six sous-systèmes du moteur au cours du cycle complet de migration (`switch_era`), de diffusion régionale (`advance_era_coexistence`) et de réversion auditable (`rollback_last_migration`) :

```mermaid
sequenceDiagram
    participant Caller as "API / CLI / Évaluateur"
    participant Svc as "era_world_service"
    participant Reg as "EraRegistry"
    participant Gov as "GovernanceEngine"
    participant Env as "Chronos + Marché + Narrative"
    participant Hist as "WorldHistoryEngine"

    Caller->>Svc: switch_era(ws, "contemporary_2026", force=True)
    Svc->>Reg: get_era("contemporary_2026") + evaluate_compatibility()
    Reg-->>Svc: faction_map (4 -> 4) + mode="transition_rule"
    Svc->>Gov: remap_factions_for_era(target_era, faction_map, npcs, locs)
    Gov-->>Svc: remapped = 205 PNJ (0 orphelin)
    Svc->>Env: configure_calendar() + set_era_context(EUR) + refresh_for_world()
    Svc->>Svc: Créer MigrationRecord(reversible=True) + initier era_coexistence (hub="valle")
    Svc->>Hist: record_event("era_transition", metadata=coexistence)
    Svc-->>Caller: success=True, integration_progress=0.05 (1/20)

    Caller->>Svc: advance_era_coexistence(ws, years=5)
    Svc->>Svc: Promouvoir régions traditionnelles -> adopted_regions ("cantera")
    Svc->>Hist: record_event("cultural_shift", integration_progress=0.10)
    Svc-->>Caller: adopted=["valle","cantera"], traditional=18 régions

    Caller->>Svc: rollback_last_migration(ws)
    Svc->>Reg: get_era(last.from_era_id = "aethelgard_medieval")
    Svc->>Gov: remap_factions_for_era(aethelgard_medieval)
    Svc->>Env: Restaurer calendrier + MP + pop(MigrationRecord)
    Svc->>Hist: record_event("era_transition", "Réversion auditable")
    Svc-->>Caller: success=True, restored_era="aethelgard_medieval", npcs=205
```

### 5.2. Validation Empirique Réelle sur les 205 PNJ d'Aethelgard

Dans le bloc transversal `cross_cutting_v2_modules.era_migration_and_rollback` de [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json), nous avons exécuté l'intégralité du protocole sur Aethelgard (`seed=2026`). La **Figure 4** expose l'état vérifié étape par étape ainsi que la carte réelle de ses `20` biomes et `162` lieux à l'instant `T2` :

![Trace Empirique Réelle de Migration switch_era, Coexistence Régionale et Rollback](images/v2_01_fig03_migracion_coexistencia_rollback.svg)

*Figure 4. Résultats empiriques vérifiés de `switch_era("contemporary_2026")` → `advance_era_coexistence(years=5)` → `rollback_last_migration()` sur les `205` habitants et `20` biomes d'Aethelgard (`data/v2_aethelgard_longitudinal_report.json`).*

Les résultats vérifiés lors de cette exécution démontrent cinq garanties formelles :
1. **Protection contre les sauts incompatibles :** [`EraRegistry.evaluate_compatibility()`](../../../core/era_engine.py#L833-L850) vérifie l'existence d'une règle explicite dans `source_era.compatible_transitions`. Si une transition est tentée sans règle déclarée avec `force=False`, `switch_era()` bloque proprement l'opération avec `mode = "manual_configuration_required"`, évitant toute corruption silencieuse.
2. **Remappage déterministe des factions sans agents orphelins :** la transition déclarée `aethelgard_medieval → contemporary_2026` applique le dictionnaire `faction_map` (`gremio_artesanos → sindicato_tecnico`, `camara_mercantil → camara_empresarial`, `guardia_comarcal → ayuntamiento_civico`, `circulo_erudito → consorcio_academico`), mettant à jour simultanément `GovernanceEngine` et les fiches `ag.sheet.institutions.factions` de tous les agents hydratés.
3. **Coexistence régionale authentique (diffusion centre → périphérie) :** au moment exact de la migration (`T1`), seul le nœud central (`hub_biome_id = "valle"`, `14` lieux) adopte la nouvelle époque (`integration_progress = 0.05`). Après `5` années simulées de diffusion (`T2`), le biome voisin `cantera` (`11` lieux) rejoint le régime moderne (`integration_progress = 0.10`, `25/162` lieux), tandis que les `18` régions périphériques restantes (`137/162` lieux) maintiennent vivantes les pratiques médiévales et émettent un événement vérifiable `cultural_shift` dans `WorldHistoryEngine`. Cette dynamique modélise quantitativement la diffusion spatiale hétérogène classique de Hägerstrand [11] et Rogers [12].
4. **Préservation totale de l'identité (`205/205` PNJ) :** ni la transition vers l'avant ni `rollback_last_migration()` n'effacent un seul habitant, souvenir épisodique, lien familial ou enregistrement bi-temporel.
5. **Traçabilité forensique de la réversion :** le *rollback* restaure `aethelgard_medieval`, la devise `MP`, le calendrier et le marché, mais **n'efface jamais l'histoire** : il ajoute un nouvel événement `era_transition` documentant explicitement la réversion de la migration `mig_*`, préservant le registre historique comme un grand livre *append-only* auditable par l'Historien.

---

## 6. Surfaces Opérationnelles (API REST, CLI, Web) et Reproductibilité

L'architecture multi-époques et déclarative est exposée de façon homogène à travers les trois interfaces du projet, tout en préservant une **parité rétroactive stricte** avec la Série v1 (`36 GET + 36 POST` en v1 auxquelles s'ajoutent `14 GET + 10 POST` en v2 définies dans [`core/api_routes.py`](../../../core/api_routes.py)) :

| Interface | Point d'entrée / Commande | Fonction opérationnelle |
| :--- | :--- | :--- |
| **API REST (Lecture)** | `GET /api/v2/era` | État auditable de l'`EraPackage`, du `Scenario`, des profils de communication/mobilité, de la coexistence et de la pile de `MigrationRecord` |
| **API REST (Lecture)** | `GET /api/v2/worlds` | Catalogue découvert dynamiquement dans `worlds/` avec décomptes réels (`biomes`, `passages`, `lieux`, `parcelles`, `PNJ`) |
| **API REST (Mutation)** | `POST /api/v2/era/switch` | Exécute une migration continue (`target_era_id`, `force`, `reason`) ou une réversion (`rollback: true`) sous `state_lock` |
| **API REST (Mutation)** | `POST /api/v2/world/reset` | Réinitialise le serveur *in situ* vers n'importe quel `era_id` / `scenario_id` / `demography_mode` / `world_seed` tout en préservant `llm_client` |
| **CLI / Démarrage** | `python server.py --era <id> --world <id> --seed <N> --mode <mode>` | Démarre le serveur web directement dans l'une des 4 époques ou l'un des 7 mondes avec graine fixe |
| **CLI Interactive** | `/era`, `/era switch <id>`, `/world`, `/world reset <id>` | Inspection, changement d'époque et chargement de mondes depuis le terminal ([`main.py`](../../../main.py), `175` lignes) |
| **Studio Web** | [`web/cartography_engine.js`](../../../web/cartography_engine.js) + [`web/index.html`](../../../web/index.html) | Carte vectorielle SVG dynamique s'adaptant automatiquement à toute topologie de `1..N` biomes et `0..E` passages |

### Protocole de Reproductibilité Exacte

Tout chercheur peut reproduire de bout en bout l'ensemble des métriques, tableaux et traces de cet article sans matériel spécialisé ni dépendance dans le cloud :

```bash
# 1. Valider les 182 tests de régression (35 modules ; les 2 modules ONNX s'exécutent isolément sous Windows)
python -m pytest tests --ignore=tests/test_phase2_research.py --ignore=tests/test_phase8_health_justice_and_eval.py -q
python -m pytest tests/test_phase2_research.py -q
python -m pytest tests/test_phase8_health_justice_and_eval.py -q

# 2. Reproduire le jeu de données longitudinal officiel (mode déterministe : ~28 s)
python -u -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777

# 3. Optionnel : reproduire avec évaluation appariée en direct sur endpoint compatible OpenAI (FreeLLMAPI / LM Studio)
# (Windows PowerShell)
$env:NPC_LLM_API_KEY="<votre_jeton_local>"
python -u -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777 --use-live-llm --llm-endpoint http://127.0.0.1:31415/v1 --llm-primary-model command-a --llm-fast-model command-r7b
```

---

## 7. Discussion, Limites Connues et Articulation avec la Série v2

Le passage d'un monde médiéval fixe à un moteur universel déclaratif ouvre des questions empiriques et comporte des limites qu'il convient d'énoncer avec rigueur :

1. **Parité de densité démographique entre scénarios :** tandis que `aethelgard_oakhaven_1200` dispose de `205` PNJ et `162` lieux finement biographiés, les trois scénarios alternatifs (`ostia_nova_100ce`, `metropolis_nova_2026`, `estacion_helios_2500`) et les trois sociétés voisines sont distribués sous forme de *paquets d'amorçage compacts* (`6–12` PNJ) conçus pour tester rapidement les mécanismes et la croissance démographique ; toute recherche démographique de longue durée sur ces mondes peut faire croître leur population initiale en éditant uniquement leurs `npcs.json` sans toucher au moteur.
2. **Coexistence régionale ordonnée par liste :** dans la version actuelle, [`advance_era_coexistence()`](../../../core/services/era_world_service.py#L147-L187) promeut les régions traditionnelles selon l'ordre déterministe du catalogue territorial ; une extension naturelle consistera à pondérer l'onde de diffusion directement par la distance géodésique BFS dans `ws.topology` et par le volume commercial bilatéral entre biomes.
3. **Passerelle vers les articles suivants de la Série v2 :**
   - **[V2-02](02_historia_causal_percepciones_y_continuidad_generacional.md)** dissèque la manière dont opèrent, au-dessus de ce moteur universel, le graphe causal `WorldHistoryEngine`, les perceptions divergentes (propagande/rumeur) et la continuité générationnelle en 7 couches (héritage par régime sans cloner `SkillLibrary`, monuments avec oubli d'auteur et évolution institutionnelle).
   - **[V2-03](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md)** traite de la science autonome en 3 couches, de l'invention composable et du sandbox DSL de règles physiques.
   - **[V2-04](04_simulacion_multiescala_transiciones_y_multi_sociedad.md)** analyse la simulation multi-échelles (`tick → century`), l'invariance du rythme temporel (`53×week == 1×year`) et l'écosystème multi-sociétés sur `soc_forja_alta`, `soc_valle_fluvial` et `soc_isla_bruma`.
   - **[V2-05](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** et **[V2-06](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md)** documentent respectivement l'**Historien du Monde (§16)** (`14/14` chroniques `llm_verified` acceptées en direct avec `grounding = 1,00`) et le durcissement forensique de sécurité ainsi que l'évaluation PFC §18.
   - En parallèle, la **[Sous-série Longitudinale sur Aethelgard (`CS-00`–`CS-05`)](estudios_longitudinales/README.md)** appliquera ce moteur de `T=0` et `90 jours` (comparaison directe face à la Série v1) jusqu'à `300 ans` et aux Mondes Jumeaux.

---

## 8. Références Bibliographiques, Code Source et Jeux de Données

### 8.1. Littérature Scientifique et Technique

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
12. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5ᵉ éd.). Free Press / Simon & Schuster.
13. **Nystrom, R. (2014).** *Game Programming Patterns* (Chapitres *Type Object*, *Component* et *Bytecode / Data-Driven Architecture*). Genever Benning. https://gameprogrammingpatterns.com/
14. **Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023).** *CoALA: Cognitive Architectures for Language Agents.* Transactions on Machine Learning Research (TMLR) / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
15. **MITRE Corporation (2024–2026).** *CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal').* Common Weakness Enumeration. https://cwe.mitre.org/data/definitions/22.html
16. **Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024).** *Generative Agent Simulations of 1,000 People.* arXiv:2411.10109. https://arxiv.org/abs/2411.10109
17. **Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024).** *Large Language Models and Games: A Survey and Roadmap.* IEEE Transactions on Games / arXiv:2402.18659. https://arxiv.org/abs/2402.18659
18. **Newman, M. E. J. (2018).** *Networks* (2ᵉ éd.). Oxford University Press. https://doi.org/10.1093/oso/9780198805090.001.0001
19. **Hipp, D. R. / SQLite Consortium.** *Write-Ahead Logging (WAL) & Atomic Commit in SQLite.* https://www.sqlite.org/wal.html

### 8.2. Traçabilité Directe vers le Code Source, les Manifestes et les Jeux de Données du Laboratoire

- **Moteur Multi-Époques et Registre des Époques :** [`core/era_engine.py`](../../../core/era_engine.py) (`CurrencySpec`, `CalendarSpec`, `BiomeSpec`, `EraPackage`, `Scenario`, `MigrationRecord`, `EraRegistry`, `era_terms`, `build_locations_and_plots_from_scenario`).
- **Chargeur et Validateur Déclaratif de Mondes :** [`core/world_loader.py`](../../../core/world_loader.py) (`discover_world_ids`, `_validate_safe_world_id`, `_normalize_biomes_and_passes`, `validate_world_package`, `load_world_package`, `list_worlds_summary`).
- **Graphe Spatial Dynamique (`1..N` biomes, `0..E` passages) :** [`core/spatial_topology.py`](../../../core/spatial_topology.py) (`BiomeNode`, `SpatialPass`, `_ClassOrInstanceMethod`, `SpatialTopologyNetwork`).
- **Service de Migration, Coexistence, Rollback et Expansion à Chaud :** [`core/services/era_world_service.py`](../../../core/services/era_world_service.py) (`get_era_status`, `switch_era`, `advance_era_coexistence`, `rollback_last_migration`, `add_biome_to_world`, `add_location_to_world`, `add_plot_to_world`, `reset_world_to_era`).
- **Façade du Serveur, Routes API et Persistance Multi-Époques :** [`core/world_server.py`](../../../core/world_server.py) (`569` L), [`core/api_routes.py`](../../../core/api_routes.py), [`memory/persistence.py`](../../../memory/persistence.py) (`SQLiteStateStore`), [`web/cartography_engine.js`](../../../web/cartography_engine.js).
- **Manifestes des 4 Époques Canoniques :** [`eras/antiquity_100ce.json`](../../../eras/antiquity_100ce.json), [`eras/aethelgard_medieval.json`](../../../eras/aethelgard_medieval.json), [`eras/contemporary_2026.json`](../../../eras/contemporary_2026.json), [`eras/future_2500.json`](../../../eras/future_2500.json).
- **Paquets Territoriaux des 7 Mondes Déclaratifs :** [`worlds/aethelgard_oakhaven_1200/`](../../../worlds/aethelgard_oakhaven_1200/manifest.json), [`worlds/ostia_nova_100ce/`](../../../worlds/ostia_nova_100ce/manifest.json), [`worlds/metropolis_nova_2026/`](../../../worlds/metropolis_nova_2026/manifest.json), [`worlds/estacion_helios_2500/`](../../../worlds/estacion_helios_2500/manifest.json), [`worlds/soc_forja_alta/`](../../../worlds/soc_forja_alta/manifest.json), [`worlds/soc_valle_fluvial/`](../../../worlds/soc_valle_fluvial/manifest.json), [`worlds/soc_isla_bruma/`](../../../worlds/soc_isla_bruma/manifest.json).
- **Script Expérimental et Jeu de Données Empirique Officiel :** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Suites de Tests Automatisés de Vérification :** [`tests/test_bloque10_dynamic_worlds.py`](../../../tests/test_bloque10_dynamic_worlds.py), [`tests/test_v2_api_cli.py`](../../../tests/test_v2_api_cli.py), [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py).
- **Contexte préalable de la Série v1 :** [Article 01 — Architecture Cognitive Découplée (Aethelgard v40)](../../articles/fr/01_introduccion_arquitectura_cognitiva_desacoplada.md) · [Compendium bibliographique de mémoire PNJ (`fuentes_memoria_npc.txt`)](../../../fuentes_memoria_npc.txt).

---

[🏠 Index Série V2](README.md) · [▶️ V2-02 : Histoire Causale et Continuité en 7 Couches](02_historia_causal_percepciones_y_continuidad_generacional.md) · [⏳ Études Longitudinales (90j → 300a)](estudios_longitudinales/README.md) · [📚 README Principal](../../../README.fr.md)
