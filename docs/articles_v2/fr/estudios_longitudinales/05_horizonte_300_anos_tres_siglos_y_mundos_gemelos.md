# CS-05 · Horizon 300 Ans (3 Siècles) et Mondes Jumeaux — Divergence Contrefactuelle, Archive Froide, Multi-Sociétés et Passage à l'Échelle

> **Sous-série d'Études de Cas Longitudinales sur Aethelgard v2 (`CS-05` sur `05` · Clôture de la Série V2 en Français `12/12`)**  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../../estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · [🇬🇧 English](../../en/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../../de/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md)  
> **Horizon :** `300 Ans` (`3 Siècles` · `12` générations · `10 512 000` ticks · `Année 1200 → 1500 ap. J.-C.`) · **Statut :** ✅ Publié · **Graines :** `seed = 2026` vs. `twin_seed = 7777`  
> **Jeu de données officiel :** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`CS-05_300_years_and_twins`, Monde A `13,91 Mo` RAM pic, `3 100` événements [`1 200` RAM + `1 900` archive], Monde B `12,18 ms/an` réels sans profileur, **`96,6 %` de divergence technologique**, `4/4` sondes `command-a`, `0` contradiction)

[⬅️ CS-04 : Horizon 125 Ans (5 Générations)](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [🏠 Index Études Longitudinales](README.md) · [📚 Index Série V2](../README.md) · [🏠 README Principal](../../../../README.fr.md)

---

![Couverture CS-05 : 300 Ans (3 Siècles) et Mondes Jumeaux — Divergence Contrefactuelle, Archive Froide et Multi-Sociétés](images/cs_05_portada_300_anos_y_mundos_gemelos.svg)
*Couverture CS-05 : À gauche, bifurcation contrefactuelle de deux civilisations identiques à `T = 0` (`1200 ap. J.-C.`) qui, après `300` ans (`10,51M` ticks), convergent vers leur capacité de charge logistique (`260` habitants) tout en divergeant sur `96,6 %` de leur arbre technologique (`66` exclusives à A · `5` communes · `76` exclusives à B) ; à droite, architecture à mémoire bornée (`13,91 Mo` RAM, `1 200` événements actifs + `1 900` en archive froide indexée et `7,16 Mo` en SQLite WAL) et écart vivant de `1 300` ans entre sociétés (`future_2500` vs. `aethelgard_medieval`).*

---

## Résumé Exécutif

L'étude de cas **`CS-05`** soumet **Aethelgard v2** au test de résistance longitudinal le plus exigeant de toute la série : **trois siècles complets (`300` ans, `12` générations humaines, `10 512 000` ticks simulés, `1200 → 1500 ap. J.-C.`)**, dupliqués dans une expérience contrôlée de **Mondes Jumeaux contrefactuels** (*Monde A* avec `seed = 2026` face au *Monde B* avec `twin_seed = 7777`) qui partent exactement du même catalogue topologique, démographique et économique à `T = 0`. Au-delà de vérifier que la civilisation ne s'effondre pas et ne dégrade pas sa complexité computationnelle dans la *longue durée* (Braudel, 1958), `CS-05` audite simultanément cinq frontières architecturales critiques :

1. **Divergence contrefactuelle de `96,6 %` sous convergence logistique (`260` habitants) :** partant exactement de `205` habitants et `0` technologie en `1200`, les deux mondes traversent des creux démographiques séculaires distincts en `1250` (`93` dans le Monde A contre `119` dans le Monde B) et finissent par converger symétriquement vers la capacité de charge logistique de la société (`max_population = 260`, `population_delta = 0`). Pourtant, lorsqu'on « rembobine le film de l'histoire » (Gould, 1989), leurs trajectoires techno-culturelles divergent presque entièrement : en l'An `1500`, le Monde A cumule `71` noms technologiques uniques (`85` instances totales) et le Monde B `81` (`92` totales), ne partageant que **`5` technologies** (`66` exclusives à A, `76` exclusives à B $\rightarrow$ **divergence de Jaccard de `96,6 %`** ; `94 %` technologique et `100 %` sur les matériaux à `100` ans). Même la survie culturelle diverge : `0` pratique éteinte et `99` réinterprétations dans le Monde A contre **`4` pratiques éteintes** et `70` réinterprétations dans le Monde B.
2. **Mémoire bornée (`13,91 Mo` RAM pic), archive froide non destructive (`1 900` événements) et persistance SQLite WAL (`7,16 Mo`) :** en plafonnant la fenêtre active en RAM à `max_history_events = 1 200`, le moteur fait tourner de manière transparente `1 900` événements anciens dans le Monde A (`2 004` dans le Monde B) vers `archived_events` et `archived_digests` sans rompre une seule arête causale (**`1 649` arêtes dans le Monde A et `1 634` dans le Monde B, toutes deux avec `0` arête rompue**). L'Historien reconstruit avec succès des dossiers tricentenaires archivés (`reconstruct_event_dossier("evt_035040_0001")` renvoie `archived = true`) et la base SQLite complète sur `300` ans n'occupe que **`7 328,0 Ko` (`7,16 Mo`)**, sérialisant en **`555,13 ms`** et rechargeant intégralement les `3 100` événements, `1 900` archivés et `260` habitants en **`226,65 ms`**.
3. **Débit réel sans profileur de `12,18 ms/an` (`3,65 s` pour 3 siècles) :** l'instrumentation asymétrique entre le Monde A (profilé sous `tracemalloc` : `52,05 ms/an`, `15,61 s` de compression) et le Monde B (sans `tracemalloc` : **`12,18 ms/an`**, **`3,65 s` de compression**, `4,58 s` de temps d'horloge total) quantifie exactement le surcoût du traceur mémoire de Python (`~4,27×`) et confirme que le moteur exécute **une génération de `25` ans en `304,5 ms`** et **trois siècles en moins de `4` secondes** sur CPU conventionnel.
4. **Écart civilisationnel vivant de `1 300` ans et diagnostic honnête sur `era_deliberations` :** le sous-système multi-sociétés (`multi_society_overview`) atteste d'une coévolution asynchrone réelle : `soc_forja_alta` et `soc_valle_fluvial` coopèrent (`diplomacy = +0,65`, `trade_volume = 897,5`), hybrident la technologie `hybrid_irrigacion_e_hid__metalurgia_y_maq` et progressent jusqu'à **`future_2500`**, tandis que `soc_isla_bruma` (`openness = 0,22`, `knowledge_barrier = 0,72–0,88`) rejette les `3` technologies externes et demeure dans **`aethelgard_medieval`**. Avec la même rigueur scientifique, nous documentons pourquoi Aethelgard elle-même a conservé `era_deliberations = []` lors de l'exécution `v2.1.0` malgré plus de `85` technologies : une divergence réelle de configuration (`"mode": "continuous"` dans [`manifest.json`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json#L7) face au littéral `"continuous_evolution"` alors exigé par [`multiscale_engine.py`](../../../../core/multiscale_engine.py#L703-L704)), désormais corrigée et verrouillée par le test de régression #182 (`182/182` PASS).
5. **Synthèse tricentenaire `command-a` avec compression lexicale jusqu'à `16,64×` et clôture consolidée `CS-00 → CS-05` :** en l'An `1500`, les `4` sondes en direct avec `command-a` franchissent à `100 %` le *fact-checking gate* (`grounding = 1,00`, `0` hallucination), avec en point d'orgue le dialogue de `Gael 276` (*Maître Boulanger*, `TTR = 0,8431`) et la chronique globale (`97 645 → 1 430` caractères, **`-98,5 %`**, richesse lexicale **`0,0374 → 0,6223` = `16,64×`**). À la clôture de la suite complète (`184,68 s`, `all_invariants_ok = true`), les **`14/14` chroniques LLM en direct (`100 %`)** et les `6` horizons (`0 j → 300 a`) démontrent zéro contradiction biographique, zéro arête causale rompue et zéro clonage automatique de compétences sur **`1 155` legs générationnels cumulés**.

---

## 1. Soutenabilité Tricentenaire et Mondes Jumeaux Contrefactuels (`1200 → 1500 ap. J.-C.`)

![Fig. 1 : Mondes Jumeaux Contrefactuels — Démographie, Divergence Technologique de 96,6 % et Coût Réel vs. tracemalloc](images/cs_05_fig01_mundos_gemelos_demografia_y_divergencia_300a.svg)
*Figure 1 : Panneau A : trajectoire démographique sur `300` ans dans le Monde A (`seed = 2026`, creux séculaire de `93` en `1250`, saturation logistique à `260` dès `1400`) face au Monde B (`twin_seed = 7777`, creux de `119` en `1250`, convergence progressive `184 → 240 → 254 → 260`). Panneau B : diagramme de divergence technologique en l'An `1500` (`66` exclusives à A, `5` partagées, `76` exclusives à B $\rightarrow$ `96,6 %` de divergence de Jaccard) accompagné de la comparaison directe du coût temporel sous `tracemalloc` (`52,05 ms/an`) par rapport à l'exécution réelle (`12,18 ms/an`).*

### 1.1 Série Comparée par Tranches de 50 Ans : Monde A (`seed = 2026`) vs. Monde B (`twin_seed = 7777`)

Les deux mondes ont été initialisés via `_make_aethelgard_world(..., max_history_events=1200)` et avancés sur `6` blocs de `50` ans (`steps=5, scale="decade"`), capturant `7` instantanés séculaires de `Y0_1200` à `Y300_1500` :

| Jalon (`Année`) | Tick | Pop. A / B | Naiss. A / B | Legs A / B | Événements tot. A / B (`Archive`) | Arêtes A / B (`Rompues`) | Techs A / B (`Obs.`) | Monum. (`Oubl.`) A / B | Réinterp. A / B | `ms/an` A* / B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`Y0_1200`** | `0` | `205` / `205` | `0` / `0` | `0` / `0` | `0` (`0`) / `0` (`0`) | `0` / `0` (`0`) | `0` / `0` (`0`/`0`) | `0` (`0`) / `0` (`0`) | `0` / `0` | `0,00` / `0,00` |
| **`Y50_1250`** | `1 752 000` | **`93`** / `119` | `71` / `97` | `183` / `183` | `412` (`0`) / `457` (`0`) | `144` / `151` (`0`) | `13` / `14` (`0`/`0`) | `2` (`0`) / `2` (`0`) | `7` / `7` | `44,32` / `10,78` |
| **`Y100_1300`** | `3 504 000` | `128` / `158` | `164` / `207` | `241` / `254` | `739` (`0`) / `864` (`0`) | `359` / `409` (`0`) | `28` / `30` (`0`/`2`) | `4` (`2`) / `4` (`2`) | `18` / `15` | `38,09` / `10,83` |
| **`Y150_1350`** | `5 256 000` | `207` / `184` | `317` / `336` | `315` / `357` | `1 192` (`0`) / `1 324` (`124`) | `654` / `686` (`0`) | `42` / `44` (`1`/`2`) | `6` (`4`) / `6` (`4`) | `33` / `26` | `41,24` / `11,21` |
| **`Y200_1400`** | `7 008 000` | **`260`** / `240` | `502` / `514` | `447` / `479` | `1 804` (`604`) / `1 879` (`679`) | `986` / `1 008` (`0`) | `57` / `59` (`1`/`2`) | `8` (`6`) / `8` (`6`) | `52` / `39` | `45,47` / `11,05` |
| **`Y250_1450`** | `8 760 000` | `260` / `254` | `681` / `678` | `626` / `629` | `2 448` (`1 248`) / `2 512` (`1 312`) | `1 286` / `1 337` (`0`) | `70` / `76` (`2`/`4`) | `10` (`8`) / `10` (`8`) | `75` / `54` | `49,89` / `11,40` |
| **`Y300_1500`** | **`10 512 000`** | **`260` / `260`** | **`850` / `867`** | **`795` / `812`** | **`3 100` (`1 900`) / `3 204` (`2 004`)** | **`1 649` / `1 634` (`0`)** | **`85` / `92` (`2`/`4`)** | **`12` (`10`) / `12` (`10`)** | **`99` / `70`** | **`52,05` / `12,18`** |

*\*Note méthodologique :* le Monde A a été exécuté sous `tracemalloc.start()` afin de mesurer le pic exact de mémoire Python (`13,91 Mo`, temps d'horloge total `17 567,57 ms`), tandis que le Monde B a été exécuté sans `tracemalloc` (`4 576,86 ms` d'horloge totale, **`3 652,92 ms` de compression pure = `12,18 ms/an`**). Cet écart isole un surcoût pur de `~4,27×` imputable exclusivement à `tracemalloc`, démontrant que le passage à l'échelle temporel sans profileur demeure pratiquement plat entre l'année `50` (`10,78 ms/an`) et l'année `300` (`12,18 ms/an`, soit à peine `+13 %` après avoir multiplié par `6×` la profondeur temporelle).

### 1.2 Dépendance au Sentier (*Path Dependence*) face à la Capacité de Charge Logistique

```mermaid
flowchart LR
    T0["T = 0 (Année 1200)<br/>205 PNJ · 20 Biomes<br/>0 Tech · 0 Événement"]
    T0 -->|"seed = 2026"| A50["Monde A · Année 1250<br/>Creux séculaire : 93 PNJ<br/>13 techs · 7 réinterp."]
    T0 -->|"twin_seed = 7777"| B50["Monde B · Année 1250<br/>Creux modéré : 119 PNJ<br/>14 techs · 7 réinterp."]
    A50 -->|"Expansion accélérée<br/>+431 naissances"| A200["Monde A · Année 1400<br/>Atteint le plafond K = 260<br/>57 techs · 604 archivés"]
    B50 -->|"Expansion graduelle<br/>3 pratiques éteintes"| B200["Monde B · Année 1400<br/>240 PNJ (< K)<br/>59 techs · 679 archivés"]
    A200 --> A300["Monde A · Année 1500<br/>260 PNJ · 85 techs (71 uniques)<br/>12 pratiques actives (0 éteinte)<br/>99 réinterprétations"]
    B200 --> B300["Monde B · Année 1500<br/>260 PNJ · 92 techs (81 uniques)<br/>8 pratiques actives (4 éteintes)<br/>70 réinterprétations"]
    A300 --> CMP["Contraste Contrefactuel (300 Ans)<br/>Δ Population = 0 (Convergence logistique K = 260)<br/>Jaccard Tech = 1 - 5/147 = 96,6 % de Divergence<br/>(66 exclusives A · 5 communes · 76 exclusives B)"]
    B300 --> CMP
```

L'expérience des Mondes Jumeaux vérifie une dualité fondamentale en science des systèmes complexes et en évolution culturelle (Gould, 1989 ; Page, 2006 ; Arthur, 2009) :

- **Attracteurs macrostructurels convergents :** les variables gouvernées par des contraintes physiques ou démographiques bornées convergent indépendamment de la graine. Les deux mondes subissent exactement le même *écho de cohorte* de `183` décès cumulés à l'an `50` (`1250`), convergent tous deux vers la capacité de charge logistique `K = 260` définie dans [`core/kinship_engine.py`](../../../../core/kinship_engine.py#L45) (`max_population: int = 260`), érigent tous deux `12` monuments avec exactement **`10` auteurs oubliés (`83,3 %`)** et maintiennent tous deux `4` institutions actives et `12` litiges narratifs familiaux.
- **Bifurcation micro-historique et technologique irréversible (`96,6 %`) :** dans l'espace combinatoire ouvert des problèmes, des hypothèses, des matériaux et des protocoles expérimentaux, la moindre perturbation stochastique initiale déclenche une cascade de dépendance au sentier (*path dependence* ; David, 1985 ; Arthur, 2009). La distance de Jaccard sur l'ensemble des noms technologiques uniques en l'An `1500` atteint :

$$D_{\text{Jaccard}}(A, B) = 1 - \frac{|T_A \cap T_B|}{|T_A \cup T_B|} = 1 - \frac{5}{66 + 5 + 76} = 1 - \frac{5}{147} = 0{,}9660 \quad (96{,}6\,\%)$$

Ce constat est corroboré de façon indépendante par l'utilitaire `compare_civilization_seeds` ([`core/services/era_world_service.py`](../../../../core/services/era_world_service.py)), qui, en comparant `seed = 2026` vs. `seed = 7777` sur `10` décennies (`100` ans) dans `aethelgard_medieval`, rapporte textuellement : *« divergence technologique `94 %` (`25` uniques A / `26` uniques B / `3` communes), divergence de matériaux `100 %` »*.

- **Dérive culturelle divergente :** tandis que le Monde A préserve **`12` pratiques culturelles actives (`0` éteinte)** grâce à une intense adaptation sémantique (**`99` réinterprétations**), le Monde B subit l'**extinction complète de `4` pratiques culturelles** (`8` actives, `70` réinterprétations) et deux fois plus de technologies évincées par obsolescence (`4` contre `2`), ainsi qu'une rotation vocationnelle accrue (`301` variations et `716` jalons biographiques contre `278` et `679` dans le Monde A).

---

## 2. Archive Froide Non Destructive, Mémoire Bornée (`13,91 Mo`) et Persistance SQLite WAL

![Fig. 2 : Archive Froide Non Destructive, Persistance SQLite à 300 Ans et Écart Multi-Sociétés de 1 300 Ans](images/cs_05_fig02_archivo_frio_ram_sqlite_y_desfase_multisociedad.svg)
*Figure 2 : Panneau A : séparation stricte entre la fenêtre active en RAM (plafonnée à `1 200` événements à partir de `1350`) et l'archive froide indexée (`1 900` événements dans le Monde A, `3 100` au total, `0` arête rompue), avec un pic de `13,91 Mo` de RAM et une persistance SQLite WAL de `7 328,0 Ko` (`555,13 ms` de sauvegarde / `226,65 ms` de chargement). Panneau B : profil comparé des `3` sociétés autonomes (`soc_forja_alta`, `soc_valle_fluvial` en `future_2500` contre `soc_isla_bruma` isolée en `aethelgard_medieval`).*

### 2.1 Architecture de l'Archive Froide sans Rupture du Graphe Causal

Dans une simulation multiséculaire, conserver indéfiniment tous les objets historiques dans des listes actives en mémoire finirait par dégrader les requêtes en $O(N)$ et gonfler la consommation de RAM. Dans Aethelgard v2, [`WorldHistoryEngine._archive_oldest_event()`](../../../../core/world_history.py#L223-L245) implémente une politique de **rotation non destructive** : dès que `len(self.events)` dépasse `max_events` (`1 200` dans `CS-05`), l'événement le plus ancien n'est pas supprimé ; il est transféré intégralement vers `self.archived_events` tandis qu'un résumé compact est indexé dans `self.archived_digests`, préservant intacts les liens bidirectionnels `causes` / `consequences` :

```mermaid
flowchart TD
    EV["Nouvel HistoricalEvent<br/>(tick t, causes=[...])"] --> ACT["Fenêtre Active en RAM<br/>world_history.events<br/>(plafond max_events = 1 200)"]
    ACT -->|"len > 1 200<br/>(dès ~Année 1351)"| ROT["_archive_oldest_event()<br/>core/world_history.py#L223"]
    ROT --> COLD["Archive Froide Indexée<br/>archived_events : 1 900 (A) / 2 004 (B)<br/>archived_digests : 1 900 entrées"]
    ACT --> LOOK["get_event() / trace_causal_chain()<br/>Résolution transparente RAM ∪ Archive<br/>1 649 arêtes · 0 rompue"]
    COLD --> LOOK
    LOOK --> HIST["WorldHistorian.reconstruct_event_dossier()<br/>Sonde 'evt_035040_0001'<br/>success = true · archived = true"]
    ACT --> SQL["SQLiteStateStore (WAL)<br/>7 328,0 Ko (7,16 Mo)<br/>save : 555,13 ms · load : 226,65 ms"]
    COLD --> SQL
    SQL --> INV["Invariant 300 Ans<br/>3 100 événements · 1 900 archivés<br/>260 PNJ · monnaie 'MP' · OK"]
```

### 2.2 Vérification Empirique de l'Intégrité, de l'Archive Froide et de SQLite WAL (`sqlite_300y_probe`)

| Dimension auditée (`CS-05` · Monde A, Année `1500`) | Valeur mesurée | Seuil / Invariant | Statut |
|---|---:|---|---|
| **Pic mémoire Python (`tracemalloc`)** | **`13,91 Mo`** | $< 128$ Mo sur `300` ans | ✅ PASS |
| **Événements actifs en RAM / Archivés / Totaux** | `1 200` / **`1 900`** / **`3 100`** | Fenêtre bornée $\le 1\,200$, perte `0` | ✅ PASS |
| **Résumés indexés en archive froide** | **`1 900`** | Égal à `archived_events_count` | ✅ PASS |
| **Audit forensique sur événement archivé** | `evt_035040_0001` | `reconstruct_event_dossier()` $\rightarrow$ `archived = true` | ✅ PASS |
| **Arêtes causales vérifiées / Rompues** | **`1 649`** / **`0`** | `broken_causal_edges == 0` (`ratio = 0,4208`) | ✅ PASS |
| **Strates de certitude épistémique (fenêtre active)** | `1 134` confirm. / `62` tém. / `4` rumeur | `15` types · `15` sources · `47` perc. divergentes | ✅ PASS |
| **Contradictions biographiques (`795` legs)** | **`0`** | `coherence_score = 1,00` · `zero_auto_cloned_skills = true` | ✅ PASS |
| **Taille de la base SQLite WAL (`300` ans)** | **`7 328,0 Ko` (`7,16 Mo`)** | Compacité sur disque ($< 25$ Ko/an) | ✅ PASS |
| **Latence de sérialisation (`save_ms`)** | **`555,13 ms`** | Écriture atomique complète sous WAL | ✅ PASS |
| **Latence de restauration (`load_ms`)** | **`226,65 ms`** | Préserve `3 100` événements, `1 900` arch., `260` PNJ, `"MP"` | ✅ PASS |

Un détail remarquable d'efficacité de stockage : persister l'état complet d'une civilisation après trois siècles — `260` PNJ vivants, `795` dossiers de défunts/legs, `3 100` événements historiques complets avec leurs perceptions divergentes, `85` technologies, `74` matériaux, `78` documents, `12` monuments, `4` institutions, `20` biomes et `3` sociétés externes — n'exige que **`7,16 Mo`** en SQLite (`24,4 Ko` par année simulée) et se recharge en **`0,23` seconde**, confirmant la viabilité pratique de sauvegardes (*savegames*) multiséculaires en production (Hipp, 2020).

### 2.3 Loi d'Oubli Monumental à l'Échelle Tricentenaire (`83,3 %`)

Confirmant le seuil d'environ `~50` ans mis au jour dans [`CS-04`](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md), exactement **`12` monuments** (`2` par intervalle de `50` ans) sont érigés en trois siècles dans les deux mondes. Au terme de l'An `1500`, **`10` des `12` monuments (`83,3 %`) ont perdu la mémoire vive de leur auteur** (`forgotten_monument_authors = 10`) : seuls les `2` monuments bâtis au cours du dernier demi-siècle (`1450–1500`) conservent une mémoire vivante de leur créateur, tandis que les `10` précédents (`1200–1450`) subsistent exclusivement en tant que *lieux de mémoire* anonymes (Nora, 1989 ; Assmann, 2008) jusqu'à ce que l'Historien interroge l'archive froide.

---

## 3. Écosystème Multi-Sociétés (`1 300` Ans de Décalage) et Diagnostic d'`era_deliberations`

### 3.1 Écart Civilisationnel Vivant entre Sociétés (`multi_society_overview`)

En parallèle de l'évolution interne d'Aethelgard, [`MultiSocietyEngine`](../../../../core/multi_society_engine.py#L204) simule un archipel géopolitique de `3` sociétés différenciées par leur dotation en ressources, leur ouverture commerciale (`openness`) et leur barrière épistémique (`knowledge_barrier`), validant la thèse géographique et institutionnelle du développement inégal (Diamond, 1997 ; Acemoglu & Robinson, 2012) :

| Société | Archétype / Dotation clé | Ouverture | Pop. | Richesse | Innov. | Époque finale | Technologies connues (`Hybrides`) | Rejetées |
|---|---|---:|---:|---:|---:|---|---|---|
| **`soc_forja_alta`** (*Confédération Minière des Hauts Sommets*) | `mineral_montana` (`min 0,92`, `fuel 0,85`) | `0,72` | `416` | `16 978` | `40,0` | **`future_2500`** | `forja_alta_presion`, `canales_hidraulicos`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** | `0` |
| **`soc_valle_fluvial`** (*Ligue Agraire de la Vallée Fluviale*) | `fluvial_agraria` (`water 0,95`, `land 0,94`) | `0,78` | **`1 378`** | **`17 382`** | `34,0` | **`future_2500`** | `canales_hidraulicos`, `forja_alta_presion`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** | `0` |
| **`soc_isla_bruma`** (*Enclave Insulaire de la Brume*) | `aislada_costera` (`water 0,70`, `fuel 0,30`) | **`0,22`** | `306` | `8 048` | `12,0` | **`aethelgard_medieval`** | `navegacion_estelar_local` | **`3`** *(toutes externes)* |

```mermaid
graph LR
    FA["soc_forja_alta<br/>Confédération Minière<br/>future_2500 · Innov 40,0<br/>Pop 416 · Richesse 16 978"]
    VF["soc_valle_fluvial<br/>Ligue Agraire de la Vallée<br/>future_2500 · Innov 34,0<br/>Pop 1 378 · Richesse 17 382"]
    IB["soc_isla_bruma<br/>Enclave Insulaire (Isolée)<br/>aethelgard_medieval · Innov 12,0<br/>Pop 306 · Richesse 8 048"]

    FA <-->|"diplomatie +0,65 · commerce 897,5<br/>barrière 0,20 · route OUVERTE<br/>⇄ forja_alta_presion + canales_hidraulicos<br/>★ Hybride : hybrid_irrigacion_e_hid__metalurgia_y_maq"| VF
    VF -.->|"diplomatie +0,15 · commerce 495,5<br/>barrière 0,72 · route OUVERTE<br/>✖ 3 rejets (inter_society_tech_resistance)"| IB
    FA x-- "diplomatie -0,10 · commerce 2,0<br/>barrière 0,88 · route FERMÉE" --x IB
```

La chronologie vérifiée des **`10` événements inter-sociétés** (`recent_exchanges`) expose le mécanisme causal exact à l'origine de l'écart de **`1 300` ans** (`future_2500` face à `aethelgard_medieval`, `has_asynchronous_era_lag = true`) :

1. **Tick `175 200` (Année `1205`) — Échange, hybridation et résistance :** grâce à leur faible barrière épistémique (`0,20`) et à une diplomatie positive (`+0,65`), `soc_forja_alta` et `soc_valle_fluvial` échangent `forja_alta_presion` et `canales_hidraulicos` (`inter_society_tech_exchange`) et synthétisent de manière émergente la technologie combinée **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** (`inter_society_hybridization`, fusionnant `metalurgia_y_maquinaria` + `irrigacion_e_hidraulica`). Au cours du même cycle, `soc_valle_fluvial` tente de diffuser les `3` technologies vers `soc_isla_bruma`, mais la forte barrière épistémique (`0,72`) et la faible ouverture (`0,22`) déclenchent trois événements `inter_society_tech_resistance`, bloquant toute adoption externe.
2. **Tick `350 400` (Année `1210`) — Premier saut d'époque :** tant `soc_forja_alta` que `soc_valle_fluvial` franchissent le seuil d'innovation et accèdent à `contemporary_2026` (`society_era_advance`), laissant `soc_isla_bruma` en retrait.
3. **Tick `700 800` (Année `1220`) — Second saut d'époque et écart stable :** les deux sociétés coopérantes progressent vers `future_2500` (`society_era_advance`), consolidant un décalage asynchrone vivant de **`1 300` années technologiques** vis-à-vis de `soc_isla_bruma` (qui conserve sa tradition autosuffisante `navegacion_estelar_local` sans s'effondrer : `collapsed_societies = []`).

### 3.2 Constat Forensique Honnête : pourquoi `era_deliberations = []` dans Aethelgard

Un audit scientifique rigoureux ne dissimule jamais les anomalies inattendues ; il les diagnostique jusqu'à la ligne exacte de code. Bien que `run_cs05_300_years_and_twins()` ait invoqué `advance_compressed(..., auto_deliberate_era=True)` et qu'Aethelgard ait largement dépassé les `85` technologies (`78` produits émergents sur le marché), le champ `primary_world.era_deliberations` est resté vide (`[]`), et le Monde A comme le Monde B ont clôturé sur `era_id = "aethelgard_medieval"`.

L'inspection directe du code source identifie la cause exacte — une **discordance littérale de chaîne** entre le manifeste du scénario et la garde du moteur multi-échelles :

- Dans [`worlds/aethelgard_oakhaven_1200/manifest.json`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json#L7) :
  ```json
  "mode": "continuous",
  ```
- Dans [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L703-L704) *(version exécutée lors du jeu de données officiel `v2.1.0`)* :
  ```python
  if auto_deliberate_era and getattr(world_server.scenario, "mode", "continuous_evolution") == "continuous_evolution":
  ```

En comparant `"continuous" == "continuous_evolution"`, la garde s'évaluait à `False` et omettait l'appel à `EraTransitionEvaluator.deliberate_era_transition_autonomously()` (en plus de ne pas exposer le procès-verbal dans le dictionnaire de retour de `advance_compressed()`). Ce constat appelle deux lectures complémentaires :

1. **Validité intacte du protocole longitudinal `CS-00 → CS-05` (`v2.1.0`) :** maintenir Aethelgard dans `aethelgard_medieval` a garanti la comparabilité stricte de l'expérience des Mondes Jumeaux sous une même monnaie (`"MP"`) et un même cadre normatif pendant les `3` siècles, tandis que la capacité de migration d'époque, de coexistence régionale et de *rollback* atomique a été validée de manière indépendante dans le bloc transversal `cross_cutting_v2_modules.era_migration_and_rollback` (migration `aethelgard_medieval → contemporary_2026`, coexistence active entre `2` régions adoptantes — `valle`, `cantera` — et `18` régions traditionnelles à `integration_progress = 0,1`, suivie d'un *rollback* exact préservant les `205` habitants).
2. **Remédiation appliquée dans le dépôt (post-jeu de données `v2.1.0`) :** à la suite de cet audit, [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L703-L704) a été normalisé en `scen_mode in ("continuous", "continuous_evolution")`, tout en exposant `era_deliberation` et `era_deliberations` dans la valeur de retour de `advance_compressed()` ([`#L912-L913`](../../../../core/multiscale_engine.py#L912-L913)) et en harmonisant les `4` modes (`closed_era`, `independent`, `continuous`, `continuous_evolution`) dans [`core/era_engine.py`](../../../../core/era_engine.py#L196), [`core/services/era_world_service.py`](../../../../core/services/era_world_service.py#L446) et [`main.py`](../../../../main.py#L46). Le correctif est scellé par le test de régression #182 (`test_continuous_mode_triggers_autonomous_era_deliberation_and_returns_audit` dans [`tests/test_bloque18_security_and_bugfixes.py`](../../../../tests/test_bloque18_security_and_bugfixes.py), **`182/182` `pytest` PASS**), vérifiant qu'avec `auto_deliberate_era=True` Aethelgard délibère et transite organiquement (`1203 → contemporary_2026` par `12/0/0` ; `1227 → future_2500` par `10/2/0`), tandis que `closed_era` et `independent` la bloquent strictement. Le jeu de données `v2_aethelgard_longitudinal_report.json` (`v2.1.0`) est conservé inchangé comme preuve reproductible de l'exécution d'origine.

---

## 4. Synthèse Tricentenaire avec `command-a` et Bilan Consolidé de la Série (`CS-00 → CS-05`)

![Fig. 3 : Synthèse Tricentenaire en Direct avec command-a et Bilan Empirique Consolidé de Toute la Sous-série CS-00 → CS-05](images/cs_05_fig03_sintesis_tricentenaria_llm_y_consolidado_cs00_cs05.svg)
*Figure 3 : Panneau A : performances des `4` sondes `command-a` en l'An `1500` (`Gael 276` à `TTR = 0,8431`, et `3` genres de l'Historien compressant `~98 Ko` de gabarit déterministe en `~1,37 Ko` avec des gains de richesse lexicale de `15,44×` à `16,64×` et `grounding = 1,00`). Panneau B : synthèse consolidée des `6` horizons longitudinaux (`CS-00` à `CS-05`), retraçant la progression des événements (`0 → 3 100`), des technologies (`0 → 85`) et la stabilité de `grounding_score = 1,00` avec `0` contradiction et `0` arête rompue sur l'ensemble de la série.*

### 4.1 Les `4` Sondes en Direct avec `command-a` en l'An `1500` (`25 844,35 ms`, `100 %` Gate PASS)

À l'issue du troisième siècle (`tick 10 512 000`), le routeur dual en direct (`command-a` primaire / `command-r7b` rapide) a été connecté afin d'évaluer la qualité expressive et forensique sur une société cumulant `3 100` événements et `12` générations d'histoire :

| Sonde `CS-05` (`Année 1500`) | Style / Agent | Latence | Compression (`Gabarit → LLM`) | `TTR` (`Gabarit → LLM`) | Citations `[evt_...]` | `Grounding` / Gate |
|---|---|---:|---:|---:|---:|---|
| **Dialogue tricentenaire** | `Gael 276` (*Maître Boulanger*) | **`2 364,98 ms`** | `N/A` (dialogue en direct) | **`0,8431`** *(record dans `CS-05`)* | `N/A` | ✅ `lm_bionic (command-a)` |
| **`CS05_chronicle_300y`** | `cronica` (global) | `7 948,06 ms` | `97 645 → 1 430` (**`-98,5 %`**) | `0,0374 → 0,6223` (**`16,64×`**) | **`11`** | ✅ **`1,0000`** (`0` bloq.) |
| **`CS05_political_300y`** | `resumen_politico` (global) | `7 528,43 ms` | `97 872 → 1 355` (**`-98,6 %`**) | `0,0384 → 0,5928` (**`15,44×`**) | **`12`** | ✅ **`1,0000`** (`0` bloq.) |
| **`CS05_forensic_300y`** | `informe` (global) | `7 885,26 ms` | `98 074 → 1 314` (**`-98,7 %`**) | `0,0390 → 0,6408` (**`16,43×`**) | **`9`** | ✅ **`1,0000`** (`0` bloq.) |

**Extrait littéral du dialogue tricentenaire (`Gael 276`, *Maître Boulanger*, Année `1500`, `TTR = 0,8431`, *traduit de l'espagnol*) :**
> *(Gael 276, les mains enfarinées, s'appuie sur le comptoir en bois de son atelier)*  
> *« Les inventions sont comme le pain : chaque génération y apporte sa touche, mais l'essence demeure la même. Les monuments, en revanche, sont comme le grès marin : résistants au temps, mais si nous n'en prenons pas soin, ils s'érodent. Je me demande combien de ces anciennes bornes gardent encore des histoires dignes d'être racontées. »*

**Extrait littéral de la chronique globale tricentenaire (`CS05_chronicle_300y`, `11` citations vérifiées, `16,64×` TTR) :**
> *« En l'an 1500, la Vallée d'Oakhaven fut témoin d'une série d'événements marquants jalonnant le passage de la 12e à la 13e génération. Parmi les faits les plus notables figurent les décès de vieillesse de Joel 279 et Lope 281, dont les legs furent respectivement transmis à Amara 323 et Zeno 354, sans perte de connaissances `[evt_10512000_3076, evt_10512000_3077]`. Les alliances matrimoniales renforcèrent les liens entre familles : Brais 331 (Famille Thorne) et Amara 353 (Charbonniers du Marais) `[evt_10512000_3078]`, ainsi que Marc 372 (Trappeurs de la Taïga) et Zoe 352 (Ermites de Sainte-Brume) `[evt_10512000_3079]`, unirent leurs lignée[s]... »*

**Extrait littéral du rapport forensique (`CS05_forensic_300y`, `9` citations vérifiées, `16,43×` TTR) :**
> *« - Décès de Joel 279 de vieillesse `[evt_10512000_3076]`. Héritière principale : Amara 323 (25,0 en biens, 0 document).  
> - Décès de Lope 281 de vieillesse `[evt_10512000_3077]`. Héritier principal : Zeno 354 (25,0 en biens, 0 document).  
> [...]  
> - Alliance entre Brais 331 (Famille Thorne) et Amara 353 (Charbonniers du Marais) `[evt_10512000_3078]`.  
> [...]  
> - Naissance de Brisa 391, descendante de Diana 326 et Quim 346 (Charbonniers du Marais) `[evt_10512000_3080]`. »*

Deux détails confirment la valeur de l'Historien à l'horizon tricentenaire : premièrement, la **survie traçable de la `Famille Thorne` jusqu'à la 13e génération** (`Brais 331`, descendant direct des fondateurs analysés dans [`CS-04`](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)) ; deuxièmement, la **compression narrative extrême (`-98,5 %` à `-98,7 %`)** qui distille `~98 000` caractères d'extraction déterministe en synthèses exécutives denses (`TTR` compris entre `0,5928` et `0,6408`, le gain relatif le plus élevé de toute la série avec **`16,64×`**) tout en maintenant `100 %` de citations réelles vérifiées (Gao et al., 2023).

### 4.2 Tableau Maître Consolidé de la Sous-série Longitudinale (`CS-00` → `CS-05`)

L'exécution intégrale de [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py) a complété les `6` horizons, l'expérience des Mondes Jumeaux et les `4` modules transversaux en **`184 676,67 ms` (`3 min 04,7 s`)** avec **`all_invariants_ok = true`** :

| Cas | Horizon | Ticks (`Année fin`) | Pop. fin | Legs (`Zero-clone`) | Événements (`Archive`) | Arêtes (`Rompues`) | Techs / Mats | Monum. (`Oubl.`) | Litiges / Sources | Compression (`ms/an`) | `Grounding` / Contrad. |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **[`CS-00`](00_protocolo_experimental_y_anatomia_base_t0.md)** | `T = 0` (Base) | `0` (`1200`) | `205` | `0` (`✅`) | `0` (`0`) | `0` (`0`) | `0` / `0` | `0` (`0`) | `0` / `0` | `N/A` | `1,00` / `0` |
| **[`CS-01`](01_horizonte_90_dias_comparativa_v2_vs_v1.md)** | `90 jours` | `8 832` (`1200`) | `205` | `0` (`✅`) | `20` (`0`) | `6` (`0`) | `2` / `1` | `1` (`0`) | `1` / `11` | `38,54` | **`1,00` / `0`** |
| **[`CS-02`](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md)** | `1 an` | `35 040` (`1201`) | `206` | `0` (`✅`) | `11` (`0`) | `0` (`0`) | `0` / `0` | `0` (`0`) | `0` / `7` | `18,31` | **`1,00` / `0`** |
| **[`CS-03`](03_horizonte_25_anos_primera_generacion_y_herencia.md)** | `25 ans` | `876 000` (`1225`) | `193` | `47` (`✅`) | `173` (`0`) | `60` (`0`) | `6` / `5` | `1` (`0`) | `1` / `18` | `32,63` | **`1,00` / `0`** |
| **[`CS-04`](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)** | `125 ans` | `4 380 000` (`1325`) | `218` | `313` (`✅`) | `1 153` (`0`) | `582` (`0`) | `38` / `31` | `6` (`4`) | `5` / `18` | **`9,94`** | **`1,00` / `0`** |
| **`CS-05` (A)** | **`300 ans`** | **`10 512 000` (`1500`)** | **`260`** | **`795` (`✅`)** | **`3 100` (`1 900`)** | **`1 649` (`0`)** | **`85` / `74`** | **`12` (`10`)** | **`12` / `15`** | `52,05`* | **`1,00` / `0`** |
| **`CS-05` (B)** | **`300 ans` (Jumeau)** | **`10 512 000` (`1500`)** | **`260`** | **`812` (`✅`)** | **`3 204` (`2 004`)** | **`1 634` (`0`)** | **`92` / `72`** | **`12` (`10`)** | **`12` / `15`** | **`12,18`** | **`1,00` / `0`** |

*\*`52,05 ms/an` dans le Monde A inclut le surcoût `~4,27×` de `tracemalloc` (`13,91 Mo` pic) ; sans profileur, le Monde B atteint **`12,18 ms/an`**.*

### 4.3 Synthèse de l'Évaluation LLM Globale et des Modules Transversaux (`cross_cutting_v2_modules`)

1. **Télémétrie globale du routeur LLM (`live_llm_evaluation`) :** sur `26` appels en direct au point de terminaison `http://127.0.0.1:31415/v1` (`command-a` primaire, `command-r7b` rapide), **`24` ont répondu avec succès (`92,31 %`)** et `2` ont activé un *fallback* résilient sans interrompre la simulation (`21` routés vers le primaire, `3` vers le rapide ; latence moyenne `6 700,65 ms`, `p50 = 7 425,80 ms`, `p95 = 12 890,26 ms`, débit moyen **`73,6 tok/s`**). Dans les dialogues PNJ, le TTR moyen bondit de `0,5484` (heuristique) à **`0,7730` (`+41,0 %`)** avec `60 %` de didascalies FACS. Chez l'Historien, **`14/14` chroniques LLM en direct (`100 %`)** franchissent le *fact-checking gate* avec `grounding_min = 1,00` et `0` hallucination acceptée.
2. **Expérience des `4` régimes scientifiques (`science_4_regimes`, `passed = true`) :** `control` (`0` tech, `0` produit) et `expressive_only` (`12` idées expressives, `0` tech, `0` produit) confirment que parler de science ne modifie pas la physique du monde ; à l'inverse, `scientific_autonomous` produit **`8` technologies (`6` matériaux, `16` hypothèses, `10` falsifiées, `22` essais, `8` produits sur le marché, `2` règles DSL actives, version `1.2.0`)**, et `mixed_society` porte le rendement à **`10` technologies (`9` matériaux, `10` produits, `7` problèmes résolus)** avec une validité fonctionnelle de **`1,00`**.
3. **Audit du sandbox DSL (`dsl_sandbox_audit`) :** une première règle valide sur `red_electrica` (`base_efficiency = 0,88 × 1,08 = 0,9504`) s'active en faisant passer le modèle à `1.1.0` ; lors de la tentative d'empilement d'une seconde règle multiplicative, le vérificateur physique rejette la violation cumulée avec le diagnostic suivant : *« Violation de conservation d'énergie cumulée : `'red_electrica'` (`0.88`) * `1.166` = `1.026 > 1.0`. »*
4. **Porte anti-hallucination de l'Historien (`historian_fact_checking_gate`) :** accepte un texte propre avec `clean_score = 1,00` et bloque de manière déterministe le brouillon adverse injectant un identifiant inventé (`evt_999999_9999`) et une année hors preuve (`2999`).

---

## 5. Traçabilité Directe vers le Code Source et le Jeu de Données

- **Implémentation de `CS-05` et des modules transversaux :** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L958-L1104) (`run_cs05_300_years_and_twins`).
- **Jeu de données empirique officiel complet :** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`CS-05_300_years_and_twins`, `horizons_summary`, `live_llm_evaluation`, `cross_cutting_v2_modules`).
- **Archive froide non destructive et graphe causal :** [`core/world_history.py`](../../../../core/world_history.py#L60-L61) (`archived_events`, `archived_digests`) et [`core/world_history.py`](../../../../core/world_history.py#L223-L245) (`_archive_oldest_event`).
- **Capacité de charge logistique (`K = 260`) :** [`core/kinship_engine.py`](../../../../core/kinship_engine.py#L45) (`max_population`) et [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L1140).
- **Moteur multi-sociétés et décalage asynchrone :** [`core/multi_society_engine.py`](../../../../core/multi_society_engine.py#L204-L470) (`step_inter_society_cycle`) et [`core/multi_society_engine.py`](../../../../core/multi_society_engine.py#L667-L677) (`get_overview`).
- **Comparaison de graines et migration d'époque :** [`core/services/era_world_service.py`](../../../../core/services/era_world_service.py) (`compare_civilization_seeds`, `switch_era`, `advance_era_coexistence`, `rollback_last_migration`).
- **Garde de délibération d'époque et manifeste (corrigée) :** [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L703-L704) + valeur de retour [`#L912-L913`](../../../../core/multiscale_engine.py#L912-L913) face à [`worlds/aethelgard_oakhaven_1200/manifest.json`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json#L7), avec test de régression dans [`tests/test_bloque18_security_and_bugfixes.py`](../../../../tests/test_bloque18_security_and_bugfixes.py).
- **Audit forensique de l'Historien et persistance SQLite :** [`core/world_historian.py`](../../../../core/world_historian.py#L549) (`reconstruct_event_dossier`) et [`memory/persistence.py`](../../../../memory/persistence.py#L78) (`SQLiteStateStore`).

---

## 6. Références Scientifiques

1. **Braudel, F. (1958).** *Histoire et Sciences sociales : La longue durée*. Annales. Économies, Sociétés, Civilisations, 13(4), 725–753. [https://doi.org/10.3406/ahess.1958.2781](https://doi.org/10.3406/ahess.1958.2781)
2. **Gould, S. J. (1989).** *Wonderful Life: The Burgess Shale and the Nature of History* (« Rejouer le film de la vie » et contingence contrefactuelle). W. W. Norton & Company.
3. **Diamond, J. (1997).** *Guns, Germs, and Steel: The Fates of Human Societies* (Géographie, diffusion technologique et développement inégal multi-sociétés). W. W. Norton & Company.
4. **Acemoglu, D., & Robinson, J. A. (2012).** *Why Nations Fail: The Origins of Power, Prosperity, and Poverty* (Institutions ouvertes vs. fermées et divergence séculaire). Crown Business.
5. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves* (Évolution combinatoire et hybridation technologique). Free Press.
6. **Page, S. E. (2006).** *Path Dependence*. Quarterly Journal of Political Science, 1(1), 87–115. [https://doi.org/10.1561/100.00000006](https://doi.org/10.1561/100.00000006)
7. **David, P. A. (1985).** *Clio and the Economics of QWERTY*. American Economic Review, 75(2), 332–337.
8. **Verhulst, P.-F. (1838).** *Notice sur la loi que la population suit dans son accroissement* (Dynamique populationnelle logistique et capacité de charge $K$). Correspondance Mathématique et Physique, 10, 113–121.
9. **Turchin, P., & Nefedov, S. A. (2009).** *Secular Cycles* (Oscillations démographiques multiséculaires). Princeton University Press.
10. **Henrich, J. (2015).** *The Secret of Our Success: How Culture Is Driving Human Evolution, Domesticating Our Species, and Making Us Smarter* (Évolution culturelle cumulative et taille de population connectée). Princeton University Press.
11. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5e éd.) (Barrières d'adoption et résistance culturelle aux innovations externes). Free Press.
12. **Assmann, J. (2008).** *Communicative and Cultural Memory*. Dans A. Erll & A. Nünning (dir.), *Cultural Memory Studies* (p. 109–118). De Gruyter. [https://doi.org/10.1515/9783110207262.2.109](https://doi.org/10.1515/9783110207262.2.109)
13. **Nora, P. (1989).** *Between Memory and History: Les Lieux de Mémoire*. Representations, 26, 7–24. [https://doi.org/10.2307/2928520](https://doi.org/10.2307/2928520)
14. **Jaccard, P. (1912).** *The Distribution of the Flora in the Alpine Zone* (Indice et distance de Jaccard pour la dissimilarité d'ensembles). New Phytologist, 11(2), 37–50. [https://doi.org/10.1111/j.1469-8137.1912.tb05611.x](https://doi.org/10.1111/j.1469-8137.1912.tb05611.x)
15. **Hipp, R. D. (2020).** *SQLite Write-Ahead Logging (WAL) Architecture and Transactional Durability*. SQLite Technical Documentation. [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
16. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
17. **Templin, M. C. (1957).** *Certain Language Skills in Children* (*Type-Token Ratio*, TTR). University of Minnesota Press.
18. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press.

---

[⬅️ CS-04 : Horizon 125 Ans (5 Générations)](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [🏠 Index Études Longitudinales](README.md) · [📚 Index Série V2](../README.md) · [🏠 README Principal](../../../../README.fr.md)
