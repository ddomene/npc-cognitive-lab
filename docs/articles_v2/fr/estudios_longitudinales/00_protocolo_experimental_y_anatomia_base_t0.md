# CS-00 · Protocole Expérimental Longitudinal et Anatomie de Base d'Aethelgard v2 (`T = 0`)

> **Sous-série d'Études de Cas Longitudinales sur Aethelgard v2 (`CS-00` sur `05`)**  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../../estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [🇬🇧 English](../../en/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../../de/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md)  
> **Horizon :** `T = 0` (`An 1200 ap. J.-C.`, `tick = 0`) · **Statut :** ✅ Publié · **Moteur :** `NPC Cognitive Lab v2.0.0` (`182/182` tests `pytest` PASS)  
> **Script reproductible :** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py) · **Jeu de données officiel :** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`report_version = 2.1.0`, `seed = 2026`, `twin_seed = 7777`, `all_invariants_ok = true`)

[⬅️ V2-06 : Évaluation PFC §18 et Sécurité](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🏠 Index Études Longitudinales](README.md) · [▶️ CS-01 : Horizon 90 Jours (V2 vs. V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [📚 Index Série V2](../README.md) · [🌹 Comparer avec Série V1 (90 jours)](../../../articles/fr/salon_de_las_rosas/README.md) · [🏠 README Principal](../../../../README.fr.md)

---

![Couverture Cartographique CS-00 : Graphe Topologique Réel d'Aethelgard T=0 et Échelle Longitudinale sur Trois Siècles](images/cs_00_portada_protocolo_aethelgard_t0.svg)
*Couverture cartographique CS-00 : Graphe topologique réel des 20 biomes et 30 passages d'Aethelgard à `T = 0` (`aethelgard_oakhaven_1200`, nombre dans chaque nœud = PNJ résidents) projeté sur les six jalons du protocole longitudinal (`CS-00` à `CS-05`, de `0` à `10,51` millions de ticks) et sa bifurcation contrefactuelle vers le Monde Jumeau (`twin_seed = 7777`).*

---

## Résumé Exécutif

En simulation sociale basée sur des agents (*Agent-Based Modeling*, ABM), présenter des résultats sur un horizon prolongé sans établir au préalable un contrat méthodologique transparent — décrivant exactement l'état initial, la graine pseudo-aléatoire, la correspondance avec les lignes de base antérieures et les invariants de falsification — rend difficile la distinction entre émergence authentique et biais de sélection (Grimm et al., 2006, 2020 ; Peng, 2011).

Ce document inaugural (`CS-00`) définit le **protocole expérimental reproductible** et l'**anatomie exacte à `T = 0` (`An 1200 ap. J.-C.`)** partagés par les cinq études longitudinales suivantes de la Partie II (`CS-01` : `90 jours`, `CS-02` : `1 an`, `CS-03` : `25 ans`, `CS-04` : `125 ans` et `CS-05` : `300 ans` + Mondes Jumeaux). Les caractéristiques fondatrices de l'expérience sont les suivantes :

1. **Équivalence *ceteris paribus* avec la Série V1 sur `90` jours :** on utilise exactement le même monde de base que dans *Aethelgard v40* — **`20` biomes, `30` passages, `162` salles, `100` parcelles constructibles, `205` citoyens initiaux exerçant `205` métiers uniques (`100 %`), `92` lignées et un calendrier de `96` ticks/jour (`8 640` ticks en `90` jours)** — chargé désormais de façon 100 % déclarative depuis [`worlds/aethelgard_oakhaven_1200/`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json).
2. **Isolement strict entre horizons et graines fixées :** chaque étude de cas (`CS-01`..`CS-05`) s'initialise à partir d'une instance vierge à `T = 0` sous la graine primaire **`seed = 2026`** (et **`twin_seed = 7777`** pour l'expérience contrefactuelle sur `300` ans de `CS-05`), empêchant toute contamination résiduelle entre horizons.
3. **Évaluation hybride déterministe + LLM dual en direct :** la batterie complète s'exécute en `184 676,67 ms` (`3 min 05 s`), combinant simulation déterministe reproductible et **`26` tours d'inférence réelle** (`command-a` primaire + `command-r7b` rapide via FreeLLMAPI, `24/26` succès = `92,31 %`, `73,6 tok/s`, plongements lexicaux locaux CPU découplés et `0` fuite d'identifiants).
4. **Contrat de `12` invariants durs (`all_invariants_ok = true`) :** le script ne certifie le rapport que si les douze contrôles réussissent simultanément : `0` arête causale brisée, `0` contradiction biographique, `0` clonage automatique de compétences, `grounding_score = 1.0`, invariance de rythme annuel, persistance SQLite intègre à `300` ans et divergence vérifiée entre Mondes Jumeaux.

---

## 1. Pourquoi Aethelgard (`aethelgard_oakhaven_1200`) et Correspondance V1 vs. V2

Bien que **NPC Cognitive Lab v2** soit un moteur universel multi-époques capable d'exécuter l'Antiquité (`100 ap. J.-C.`), l'Ère Contemporaine (`2026`) et une Station Orbitale (`2500`), choisir **Aethelgard (`aethelgard_oakhaven_1200`)** comme théâtre principal de la sous-série longitudinale répond à une décision méthodologique précise : rendre possible une **comparaison empirique directe avec la Série V1** ([Articles 01–06](../../../articles/fr/README.md) et [Le Salon des Roses, 90 jours](../../../articles/fr/salon_de_las_rosas/README.md)) au point d'ancrage commun de **`90` jours (`8 640` ticks)**, puis prolonger cette même société vers des échelles temporelles **jusqu'à `1 217×` plus longues** (`300` ans = `10 512 000` ticks).

### 1.1 Matrice de Correspondance des Métriques : Série V1 (`v40`) vs. Série V2 (`v2.0`)

| Axe de mesure | Série V1 (`Aethelgard v40`, jusqu'à `90–91` jours) | Série V2 (`Aethelgard v2.0`, `90 jours → 300 ans`) | Point de contraste direct |
|---|---|---|---|
| **Topologie et échelle initiale** | `20` biomes codés en dur, `162` salles, `205` PNJ (`96` ticks/jour) | Mêmes `20` biomes, `30` passages, `162` salles, `100` parcelles et `205` PNJ chargés depuis JSON déclaratif | `CS-00` (`T=0`) et `CS-01` (`90j`) |
| **Mémoire individuelle et dialogue** | Cortex 6-modal, *Bi-Temporel*, *Core Memory*, *Dreaming*, *ExpeL*, `FastDecisionGate`, TTR et FACS en dialogue | Même cortex + citations automatiques de monuments et de récits familiaux contestés en dialogue direct (`say`/`whisper` + `command-a`/`command-r7b`) | `CS-01` (`90j`), `CS-03` (`25a`), `CS-04` (`125a`) |
| **Histoire et causalité** | Journal d'événements plat par session (sans graphe causal ni perceptions séparées) | `WorldHistoryEngine` (DAG causal orienté, `0` arête brisée, archive froide non destructive, quarantaine Fait vs. Propagande) | `CS-01` (`evt_001440_0003`) → `CS-05` (`3 100` év.) |
| **Démographie et continuité** | Essai isolé sur `3` ans (`Art. 05`) sans héritage multicouche ni évolution culturelle | Héritage en `7` couches sans cloner `SkillLibrary`, variation vocationnelle, monuments avec oubli d'auteur, `5`–`13` générations | `CS-03` (`25a`), `CS-04` (`125a`), `CS-05` (`300a`) |
| **Science et économie** | Marché territorial climat→passages→prix avec denrées statiques | Moteur scientifique en 8 phases + `OpenInventionGenerator` + adoption d'inventions émergentes dans `CityResourceMarket` + sandbox DSL | `CS-01` → `CS-05` (`85` techs, `74` matériaux) |
| **Narration et vérification** | Résumés manuels / tests de mémoire ponctuels (`LongMemEval` `19/20`) | `WorldHistorian (§16)` : `6` niveaux × `6` styles, Fact-Checking Gate mathématique (`14/14` en direct `grounding = 1.0`), export `.html`/`.md`/`.json` | `CS-01`, `CS-03`, `CS-04`, `CS-05` |
| **Persistance et performances** | SQLite `WAL` `30` jours (`1,64 MB`), `tracemalloc` (`4,02 MB`) | SQLite `WAL` PK composite `300` ans (`7,16 MB`, `555 ms` sauvegarde / `227 ms` chargement), `13,91 MB` pic RAM, `12,18 ms/an` (`52,05 ms/an` avec `tracemalloc`) | `CS-01` → `CS-05` |

---

## 2. Anatomie de Base Exacte d'Aethelgard à `T = 0` (`An 1200 ap. J.-C.`)

Chaque valeur de cette section provient directement de l'instantané `CS-00_baseline` dans [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) et du chargement déterministe de [`worlds/aethelgard_oakhaven_1200/`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json) (temps d'initialisation et d'audit de base : `4 269,35 ms`).

### 2.1 Hydratation Déclarative de `T = 0`

```mermaid
graph TD
    subgraph PKG["Paquet Déclaratif worlds/aethelgard_oakhaven_1200/"]
        M["manifest.json<br/>(era=aethelgard_medieval · an 1200 · hub=valle)"]
        B["biomes.json<br/>(20 biomes · 30 passages climatiques)"]
        L["locations.json<br/>(162 salles praticables)"]
        P["plots.json<br/>(100 parcelles constructibles)"]
    end

    subgraph CORE["WorldServer à T = 0 (tick = 0 · seed = 2026)"]
        TOP["SpatialTopology<br/>(graphe 20 nœuds · 30 arêtes)"]
        POP["Population Initiale<br/>(205 PNJ · 205 métiers · 92 lignées)"]
        KIN["KinshipSystem<br/>(11 mariages · 30 descendants / 47 liens)"]
        CONT["ContinuityEngine<br/>(4 institutions · 2 pratiques)"]
        SCI["ScienceEngine v1.0.0<br/>(15 matériaux · 5 sources d'énergie)"]
        MS["MultiSocietyEngine<br/>(3 sociétés voisines en l'an 1200)"]
    end

    PKG --> TOP
    PKG --> POP
    POP --> KIN
    M --> CONT
    M --> SCI
    M --> MS
    CORE --> SNAP["Snapshot T0_Y1200<br/>events=0 · contradictions=0 · grounding=1.0"]
```

### 2.2 Structure Territoriale : 12 Biomes Cœur vs. 8 Biomes Frontaliers

La géographie d'Aethelgard n'est pas uniforme : elle s'articule délibérément en **deux anneaux structurels** qui conditionnent les routes commerciales, l'impact des tempêtes sur les prix et la dispersion démographique sur trois siècles (Figure 1) :

![Fig. 1 : Anatomie Territoriale d'Aethelgard à T = 0 (20 Biomes, 162 Salles, 100 Parcelles et 205 PNJ)](images/cs_00_fig01_anatomia_territorial_20_biomas.svg)
*Figure 1 : Répartition exacte des résidents (`205`), salles (`162`) et parcelles constructibles (`100`) dans les 20 biomes d'Aethelgard à `T = 0`. Les 12 biomes cœur (bleu) concentrent `91,2 %` de la population (`187` PNJ) et `100 %` des parcelles urbaines/productives ; les 8 biomes frontaliers (ambre) jouent le rôle d'enclaves éloignées (`18` PNJ, `8,8 %`) et de réserves de ressources.*

| Anneau territorial | Biomes inclus | Salles (`Σ=162`) | Parcelles (`Σ=100`) | PNJ à `T=0` (`Σ=205`) | Rôle systémique dans la simulation |
|---|---|---:|---:|---:|---|
| **Hub Central (`1`)** | `valle` (*Bourg de la Vallée — Oakhaven*) | `14` | `9` | **`27`** (`13,2 %`) | Grand-place, assemblée législative, marché central et nœud de convergence des passages |
| **Anneau Cœur (`11`)** | `costa` (`20`), `bosque` (`19`), `granja` (`18`), `cantera` (`16`), `volcan` (`16`), `lago` (`15`), `desierto` (`15`), `montana` (`14`), `pantano` (`14`), `isla` (`10`), `subterraneo` (`3`) | `119` | `91` | **`160`** (`78,0 %`) | Approvisionnement primaire (`trigo`, `harina`, `madera_roble`, minerais) et expansion immobilière (`8–9` parcelles chacun) |
| **Anneau Frontalier (`8`)** | `fiordos` (`3`), `ceniza` (`3`), `monolitos` (`3`), `tundra` (`3`), `delta` (`2`), `canon` (`2`), `estepa` (`1`), `selva` (`1`) | `29` | `0` | **`18`** (`8,8 %`) | Zones périphériques à faible densité (`3–4` salles chacun), longues routes et diffusion retardée des innovations et rumeurs |
| **Total Aethelgard** | **`20` biomes reliés par `30` `SpatialPass`** | **`162`** | **`100`** | **`205`** (`100 %`) | Topologie 100 % déclarative sans comptages figés |

### 2.3 Démographie, Factions, Institutions et Lignées Fondatrices à `T = 0`

![Fig. 2 : Structure Démographique, Politique et Généalogique Initiale d'Aethelgard à T = 0](images/cs_00_fig02_demografia_facciones_y_linajes_t0.svg)
*Figure 2 : Pyramide des âges initiale (moyenne `38,04` ans), répartition politique des quatre factions fondatrices, institutions/pratiques culturelles et les 12 lignées les plus nombreuses parmi les 92 recensées à `T = 0`.*

Les paramètres exacts du recensement `T = 0` assurent diversité professionnelle et viabilité démographique sans recourir à des interventions artificielles sur des horizons pluriséculaires :

- **Cohorte démographique initiale (`205` PNJ) :** tranche d'âge `18–68` ans (**moyenne `38,04` ans**) : `18–29` ans (`63` · `30,7 %`), `30–44` ans (`75` · `36,6 %`), `45–59` ans (`57` · `27,8 %`) et `60–68` ans (`10` · `4,9 %`) ; stades de vie `203` adultes et `2` aînés ; genre `120` masculin (`58,5 %`) et `85` féminin (`41,5 %`) ; rythmes circadiens **`180` diurnes (`87,8 %`) et `25` nocturnes (`12,2 %`)** (incluant l'écosystème nocturne du Salon des Roses étudié dans la Série V1).
- **Activité professionnelle et parenté fondatrice :** **`205` métiers uniques (`100 %` de spécialisation initiale)** répartis en **`92` familles et communautés** (menées par la `Famille Thorne` avec `7` membres, suivie de `Beaumont`, `Sterling`, `Vane`, `Al-Khatib`, `Frostborn` et `Communauté El Roble` avec `6` membres chacune), **`11` mariages actifs (`22` mariés / `183` célibataires)** et **`30` descendants avec filiation (`47` liens parentaux)** pré-enregistrés dans `KinshipSystem`.
- **Équilibre politique et institutionnel (`T = 0`) :**
  - *Factions :* *Guilde des Artisans et Ateliers de la Vallée* (**`148`**, `72,2 %`), *Chambre Marchande et Douanes de Bahiagris* (**`27`**, `13,2 %`), *Garde Régionale et Patrouille des Passages* (**`18`**, `8,8 %`) et *Cercle Érudit et Sacerdotal de l'Aube* (**`12`**, `5,9 %`).
  - *Institutions fondatrices (`4` actives) :* *Guilde des Ateliers d'Oakhaven* (`guild`), *Académie de Grammaire et de Traités* (`school`), *Archives du Temple de l'Aube* (`archive`) et *Chambre Marchande de Bahiagris* (`chamber`).
  - *Pratiques culturelles (`2` actives) :* *Foire de la Moisson et du Pain* (`feria_cosecha`) et *Veillée des Maîtres d'Atelier* (`vigilia_forja`).
- **Socle économique et physique (`model_version = "1.0.0"`) :** `5` denrées essentielles dans `CityResourceMarket` (`trigo`, `harina`, `madera_roble`, `herramientas_hierro`, `cebada_malta` ; devise `MP`, *Monnaies d'Argent*), **`15` matériaux physiques de base** (`acero_inoxidable`, `agua`, `arcilla`, `arena_silice`, `cal`, `carbon_vegetal`, `cobre`, `estano`, `fibras_lino`, `grafito`, `hierro`, `madera_roble`, `marmol`, `piedra_granito`, `silicio_puro`) et **`5` sources d'énergie** (`fuerza_humana`, `lena_fuego`, `carbon_horno`, `corriente_fluvial`, `red_electrica`), avec `0` technologie émergente et `0` événement enregistré au démarrage (`tick = 0`).

---

## 3. Protocole Expérimental Longitudinal, Graines et Contrat d'Invariants

L'ensemble de l'étude longitudinale de la Partie II s'exécute via un unique script déterministe et auditable ([`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py), `1 493` lignes) conformément aux lignes directrices du protocole ODD (*Overview, Design concepts, Details* ; Grimm et al., 2020) et aux principes FAIR de reproductibilité computationnelle (Wilkinson et al., 2016 ; Sandve et al., 2013).

![Fig. 3 : Protocole Expérimental Longitudinal (CS-00 → CS-05) et 7 Mondes Déclaratifs](images/cs_00_fig03_protocolo_longitudinal_y_ecosistema_7_mundos.svg)
*Figure 3 : Panneau A : échelle logarithmique des 6 jalons expérimentaux de `T = 0` à `300` ans (`10,51` millions de ticks) avec bifurcation vers le Monde Jumeau (`twin_seed = 7777`). Panneau B : inventaire comparatif des 7 paquets déclaratifs chargés dans `CS-00`, situant Aethelgard (`205` PNJ) au sein de l'écosystème universel multi-époques et multi-sociétés.*

### 3.1 Pipeline d'Exécution Isolée et Mode Dual LLM en Direct

```mermaid
flowchart LR
    CLI["CLI : python -m experiments.v2_aethelgard_longitudinal<br/>--seed 2026 --twin-seed 7777 [--use-live-llm]"] --> C0["CS-00 (T=0)<br/>Anatomie + 4 Époques<br/>+ 7 Mondes (4,27 s)"]
    C0 --> C1["CS-01 (90j · 8 832t)<br/>Chaîne §18.2 + Dialogue<br/>+ 6 Styles LLM"]
    C1 --> C2["CS-02 (1a · 365j)<br/>Série M0..M12 +<br/>Invariance 53w=13m=1y"]
    C2 --> C3["CS-03 (25a · 1G)<br/>Héritage 7 couches +<br/>4 Sondes LLM (3 chron. + 1 dial.)"]
    C3 --> C4["CS-04 (125a · 5G)<br/>Monuments + Oubli +<br/>3 Sondes LLM (2 chron. + 1 dial.)"]
    C4 --> C5["CS-05 (300a · 3 Siècles)<br/>Archive 1 900 + SQLite +<br/>4 LLM + Twin seed=7777"]
    C5 --> CC["Blocs Transversaux<br/>4 Régimes + DSL +<br/>switch_era + Gate"]
    CC --> GATE{"Vérificateur de<br/>12 Invariants Durs"}
    GATE -- "all_invariants_ok = true" --> OUT["data/v2_aethelgard_longitudinal_report.json<br/>(~193 KB · 0 secret)"]
```

Chacun des horizons (`CS-01`..`CS-05`) construit un **`WorldServer` entièrement neuf** à `T = 0` avec un `random.seed(seed)` explicite avant de faire avancer l'horloge. Lorsque `--use-live-llm` est activé, `LiveLLMConfig` (`core/llm_client.py`) connecte le routeur dual au fournisseur local compatible OpenAI (`http://127.0.0.1:31415/v1`) :

- **Modèle primaire :** `command-a` (dialogues principaux, Système 2, *Dreaming*, *ExpeL* et les `14` chroniques vérifiées de l'Historien).
- **Modèle rapide :** `command-r7b` (répliques secondaires rapides en mode `dual_forced`).
- **Contrôle de quota et hygiène des identifiants :** espacement courtois `pace_sec = 1.2`, réessais sur `HTTP 429` (`max_429_retries = 2` en respectant `retryAtMs`), plongements lexicaux locaux CPU (`enable_remote_embeddings = False`) et clé lue uniquement depuis la variable d'environnement `NPC_LLM_API_KEY` (jamais écrite dans le code ni dans le JSON ; `_detach_live_llm()` expurge l'état du routeur en n'exposant que `has_api_key`).

### 3.2 Les 12 Invariants Durs de Certification (`all_invariants_ok = true`)

Aucun résultat n'est publié si l'une quelconque de ces douze vérifications automatiques exécutées en clôture du benchmark échoue :

| # | Invariant vérifié dans le code | Critère d'acceptation | Statut dans le rapport `v2.1.0` |
|---:|---|---|---|
| 1 | **Intégrité causale globale** | `broken_causal_edges == 0` sur les `5` horizons (`CS-01`..`CS-05`) | ✅ `0` brisée sur `1 649` arêtes (`CS-05`) |
| 2 | **Cohérence biographique zéro contradiction** | `biographical_contradictions == 0` (aucune action post-mortem ni enfant plus âgé que ses parents) | ✅ `0` sur `5/5` horizons |
| 3 | **Non-clonage des compétences lors de l'héritage** | `zero_auto_cloned_skills == true` sur les `795` legs de `300` ans | ✅ `true` pour tous les legs |
| 4 | **Fidélité mathématique de l'Historien** | `grounding_score == 1.0` en mode déterministe et sur `14/14` chroniques LLM en direct | ✅ `1.0000` minimum |
| 5 | **Blocage adversarial du Fact-Checking Gate** | Injection `evt_999999_9999` + année `2999` bloquée à `100 %` | ✅ `hallucination_blocked = true` |
| 6 | **Invariance d'impulsion temporelle (§15.4)** | `53×week == 13×month == 1×year` produisent une population et des invariants identiques | ✅ Vérifié dans `CS-02` |
| 7 | **Accès transparent à l'archive froide** | `reconstruct_event_dossier("evt_035040_0001")` résout sur `1 900` événements archivés | ✅ `archived_historian_access_ok = true` |
| 8 | **Aller-retour SQLite à `300` ans** | `save_world` + `load_world` préserve `3 100` événements, `260` PNJ et la devise `MP` | ✅ `invariant_ok = true` (`7 328 KB`) |
| 9 | **Divergence non déterministe (Mondes Jumeaux)** | `seed = 2026` vs. `twin_seed = 7777` produisent des trajectoires technologiques divergentes | ✅ `94 %` de divergence à `100` ans (`CS-05`) |
| 10 | **Conservation cumulée de l'énergie (DSL)** | Règle valide acceptée (`v1.1.0`) et empilement `1,026 > 1,0` rejeté | ✅ `stacked_violation_rejected = true` |
| 11 | **Migration multi-époques et rollback auditable** | `switch_era` vers `contemporary_2026` → coexistence → `rollback` avec `205` PNJ intacts | ✅ `rollback_success = true` |
| 12 | **Supériorité scientifique sur 4 régimes** | `scientific_autonomous` et `mixed_society` valident des technologies ; `expressive_only` = `0` | ✅ `passed = true` |

---

## 4. Écosystème Universel de Contexte : 4 Époques et 7 Mondes à `T = 0`

Pour démontrer que la ligne de base d'Aethelgard ne repose sur aucun code spécifique au Moyen Âge, `CS-00` charge et audite simultanément les **`7` paquets déclaratifs** présents dans `worlds/` — les **`4` époques universelles** et les **`3` sociétés voisines** couplées au `MultiSocietyEngine` d'Aethelgard :

| `world_id` (`worlds/`) | `era_id` | Année initiale | Devise | Biomes / Passages | Salles / Parcelles | PNJ | Mode / Rôle dans la sous-série |
|---|---|---:|---|---:|---:|---:|---|
| **`aethelgard_oakhaven_1200`** | `aethelgard_medieval` | `1200` | `MP` | **`20` / `30`** | **`162` / `100`** | **`205`** | `continuous` · **Scénario protagoniste (`CS-00`–`CS-05`)** |
| `ostia_nova_100ce` | `antiquity_100ce` | `100` | `DN` | `4` / `4` | `12` / `3` | `12` | `continuous` · Référence universelle Antiquité Classique |
| `metropolis_nova_2026` | `contemporary_2026` | `2026` | `EUR` | `4` / `4` | `10` / `2` | `10` | `independent` · Destination de migration `switch_era` + rollback |
| `estacion_helios_2500` | `future_2500` | `2500` | `CS` | `3` / `3` | `6` / `1` | `8` | `independent` · Référence orbitale (`travel_speed = 6.0×`) |
| `soc_forja_alta` | `aethelgard_medieval` | `1200` | `MP` | `3` / `2` | `7` / `3` | `8` | `continuous` · Voisine métallurgique (*Hautes Cimes*) |
| `soc_valle_fluvial` | `aethelgard_medieval` | `1200` | `MP` | `3` / `3` | `7` / `3` | `8` | `continuous` · Voisine hydraulique (*Ligue Agraire*) |
| `soc_isla_bruma` | `aethelgard_medieval` | `1200` | `MP` | `2` / `1` | `5` / `2` | `6` | `continuous` · Voisine isolée (*Enclave Insulaire*) |

À `T = 0`, les trois sociétés voisines démarrent **synchrones** dans la même époque (`aethelgard_medieval`, `multi_society_asynchronous_lag = false`, `multi_society_hybrid_techs = 0`), offrant un point de départ expérimental propre avant que leurs dotations distinctes en ressources et leur ouverture commerciale n'engendrent des décalages d'époque, des redevances et une hybridation technologique à partir de `CS-03`–`CS-05` :

```mermaid
graph LR
    AET["Aethelgard — Vallée d'Oakhaven<br/>(20 biomes · 205 PNJ · An 1200)"]
    FA["soc_forja_alta<br/>Confédération Minière<br/>(3 biomes · 8 PNJ · An 1200)"]
    VF["soc_valle_fluvial<br/>Ligue Agraire Fluviale<br/>(3 biomes · 8 PNJ · An 1200)"]
    IB["soc_isla_bruma<br/>Enclave Insulaire de Bruma<br/>(2 biomes · 6 PNJ · An 1200)"]

    AET <-->|"Commerce · Migration · Diffusion"| FA
    AET <-->|"Commerce · Hydraulique · Savoirs"| VF
    AET <-.->|"Isolement partiel · Routes maritimes"| IB
    FA <-->|"Échange minier-agricole"| VF
```

---

## 5. Menaces à la Validité, Reproduction Exacte et Traçabilité

Afin de préserver l'honnêteté méthodologique de la sous-série longitudinale, trois limites connues du protocole `CS-00` sont documentées explicitement :

1. **Stochasticité externe dans le sous-ensemble LLM en direct :** tandis que la simulation déterministe et l'archive `T0..T300` sont reproductibles au bit près avec `--seed 2026 --twin-seed 7777`, les `26` sondes de texte génératif en direct (`--use-live-llm`, `temperature = 0.2`) dépendent du fournisseur local `command-a`/`command-r7b` et de sa latence réseau ; c'est pourquoi le rapport conserve intégralement les extraits verbatim, citations et métriques TTR exactes aux côtés de la ligne de base déterministe.
2. **Compression temporelle sur les horizons pluriséculaires :** conformément à l'architecture multi-échelles (`V2-04`), `CS-01` simule à la granularité `tick`/`day` (`8 640` ticks), tandis que `CS-03`–`CS-05` emploient la compression calibrée `year`/`decade`/`century` préalablement validée par le test d'invariance de `CS-02`.
3. **Graine principale unique + une graine jumelle contrefactuelle :** l'analyse contrefactuelle de `CS-05` oppose une paire de mondes (`seed = 2026` vs. `twin_seed = 7777`) sur `300` ans ainsi qu'une comparaison dédiée sur `100` ans (`compare_civilization_seeds`) ; de futures études statistiques portant sur les distributions de variance nécessiteront des balayages de `N ≥ 20` graines.

### Commandes Exactes de Reproduction

```bash
# 1. Reproduction déterministe complète (CS-00 à CS-05 + blocs transversaux, ~28 s sans LLM)
python -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777

# 2. Reproduction complète avec sondes LLM duales en direct (nécessite NPC_LLM_API_KEY dans l'environnement)
python -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777 \
  --use-live-llm --llm-url http://127.0.0.1:31415/v1 \
  --primary-model command-a --fast-model command-r7b
```

### Traçabilité Directe dans le Dépôt

- **Paquet déclaratif de base :** [`worlds/aethelgard_oakhaven_1200/manifest.json`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json), [`biomes.json`](../../../../worlds/aethelgard_oakhaven_1200/biomes.json), [`locations.json`](../../../../worlds/aethelgard_oakhaven_1200/locations.json), [`plots.json`](../../../../worlds/aethelgard_oakhaven_1200/plots.json).
- **Moteur et services initialisés à `T = 0` :** [`core/world_server.py`](../../../../core/world_server.py), [`core/spatial_topology.py`](../../../../core/spatial_topology.py), [`core/era_engine.py`](../../../../core/era_engine.py), [`core/generational_continuity.py`](../../../../core/generational_continuity.py), [`core/science_invention_engine.py`](../../../../core/science_invention_engine.py), [`core/multi_society_engine.py`](../../../../core/multi_society_engine.py).
- **Batterie expérimentale et rapport empirique officiel :** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).

---

## 6. Références Scientifiques et Méthodologiques

1. **Grimm, V., Berger, U., Bastiansen, F., Eliassen, S., Ginot, V., Giske, J., Goss-Custard, J., Grand, T., Heinz, S. K., Huse, G., Huth, A., Jepsen, J. U., Jørgensen, C., Mooij, W. M., Müller, B., Pe'er, G., Piou, C., Railsback, S. F., Robbins, A. M., Robbins, M. M., Rossmanith, E., Rüger, N., Strand, E., Souissi, S., Stillman, R. A., Vabø, R., Visser, U., & DeAngelis, D. L. (2006).** *A standard protocol for describing individual-based and agent-based models (ODD)*. Ecological Modelling, 198(1–2), 115–126. [https://doi.org/10.1016/j.ecolmodel.2006.04.023](https://doi.org/10.1016/j.ecolmodel.2006.04.023)
2. **Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., Edmonds, B., Ge, J., Giske, J., Groeneveld, J., Johnston, A. S. A., Milles, A., Nabe-Nielsen, J., Polhill, J. G., Radchuk, V., Rohwäder, M.-S., Stillman, R. A., Thiele, J. C., & Ayllón, D. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models: A Second Update to Improve Clarity, Replication, and Structural Realism*. Journal of Artificial Societies and Social Simulation (JASSS), 23(2), 7. [https://doi.org/10.18564/jasss.4259](https://doi.org/10.18564/jasss.4259)
3. **Railsback, S. F., & Grimm, V. (2019).** *Agent-Based and Individual-Based Modeling: A Practical Introduction* (2nd ed.). Princeton University Press.
4. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press. [https://doi.org/10.7551/mitpress/3374.001.0001](https://doi.org/10.7551/mitpress/3374.001.0001)
5. **Axelrod, R. (1997).** *Advancing the Art of Simulation in the Social Sciences*. Dans R. Conte, R. Hegselmann, & P. Terna (dir.), *Simulating Social Phenomena* (p. 21–40). Springer. [https://doi.org/10.1007/978-3-662-03366-1_2](https://doi.org/10.1007/978-3-662-03366-1_2)
6. **Sargent, R. G. (2013).** *Verification and Validation of Simulation Models*. Journal of Simulation, 7(1), 12–24. [https://doi.org/10.1057/jos.2012.20](https://doi.org/10.1057/jos.2012.20)
7. **Peng, R. D. (2011).** *Reproducible Research in Computational Science*. Science, 334(6060), 1226–1227. [https://doi.org/10.1126/science.1213847](https://doi.org/10.1126/science.1213847)
8. **Sandve, G. K., Nekrutenko, A., Taylor, J., & Hovig, E. (2013).** *Ten Simple Rules for Reproducible Computational Research*. PLoS Computational Biology, 9(10), e1003285. [https://doi.org/10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285)
9. **Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., Appleton, G., Axton, M., Baak, A., Blomberg, N., Boiten, J.-W., da Silva Santos, L. B., Bourne, P. E., Bouwman, J., Brookes, A. J., Clark, T., Crosas, M., Dillo, I., Dumon, O., Edmunds, S., Evelo, C. T., Finkers, R., ... & Mons, B. (2016).** *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data, 3, 160018. [https://doi.org/10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18)
10. **Wilensky, U., & Rand, W. (2015).** *An Introduction to Agent-Based Modeling: Modeling Natural, Social, and Engineered Complex Systems with NetLogo*. MIT Press.
11. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
12. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. [https://arxiv.org/abs/2502.08691](https://arxiv.org/abs/2502.08691)
13. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization*. arXiv:2411.00114. [https://arxiv.org/abs/2411.00114](https://arxiv.org/abs/2411.00114)
14. **Gilbert, N. (2019).** *Agent-Based Models* (2nd ed.). SAGE Publications. [https://doi.org/10.4135/9781526477095](https://doi.org/10.4135/9781526477095)
15. **Turchin, P. (2018).** *Historical Dynamics: Why States Rise and Fall* (Dynamique quantitative pluriséculaire des populations et des institutions). Princeton University Press.
16. **Templin, M. C. (1957).** *Certain Language Skills in Children: Their Development and Interrelationships* (*Type-Token Ratio*, TTR). University of Minnesota Press.
17. **Campbell, D. T., & Stanley, J. C. (1963).** *Experimental and Quasi-Experimental Designs for Research* (Validité interne, externe et contrôle des lignes de base). Houghton Mifflin.
18. **L'Ecuyer, P. (2012).** *Random Number Generation* (Graines reproductibles et flux indépendants pour expériences jumelles). Dans J. E. Gentle, W. K. Härdle, & Y. Mori (dir.), *Handbook of Computational Statistics* (p. 35–71). Springer. [https://doi.org/10.1007/978-3-642-21551-3_3](https://doi.org/10.1007/978-3-642-21551-3_3)

---

[⬅️ V2-06 : Évaluation PFC §18 et Sécurité](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🏠 Index Études Longitudinales](README.md) · [▶️ CS-01 : Horizon 90 Jours (V2 vs. V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [📚 Index Série V2](../README.md) · [🌹 Comparer avec Série V1 (90 jours)](../../../articles/fr/salon_de_las_rosas/README.md) · [🏠 README Principal](../../../../README.fr.md)
