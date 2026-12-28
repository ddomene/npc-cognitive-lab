# CS-01 · Horizon 90 Jours — Comparaison Directe Aethelgard v2 vs. Aethelgard v1

> **Sous-série d'Études de Cas Longitudinales sur Aethelgard v2 (`CS-01` sur `05`)**  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../../estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🇬🇧 English](../../en/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../../de/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md)  
> **Horizon :** `90 Jours` (`8 832` ticks · `An 1200 ap. J.-C.`) · **Statut :** ✅ Publié · **Graine :** `seed = 2026`  
> **Jeux de données confrontés :** V2 [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) vs. V1 [`data/seasonal_llm_vs_heuristic_report.json`](../../../../data/seasonal_llm_vs_heuristic_report.json) · [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) · [`data/comparative_eval_report.json`](../../../../data/comparative_eval_report.json)

[⬅️ CS-00 : Protocole de Base (`T = 0`)](00_protocolo_experimental_y_anatomia_base_t0.md) · [🏠 Index Études Longitudinales](README.md) · [▶️ CS-02 : Horizon 1 An et Invariance](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [📚 Index Série V2](../README.md) · [🌹 Série V1 (Le Salon des Roses, 90j)](../../../articles/fr/salon_de_las_rosas/README.md) · [🏠 README Principal](../../../../README.fr.md)

---

![Couverture CS-01 : Comparaison Directe sur 90 Jours Aethelgard v1 vs. Aethelgard v2](images/cs_01_portada_90_dias_v2_vs_v1.svg)
*Couverture CS-01 : Contraste structurel et chronologique entre Aethelgard v1 (`v40`, `8 640` ticks) et Aethelgard v2 (`CS-01`, `8 832` ticks) sur exactement les mêmes `20` biomes, `162` salles et `205` citoyens initiaux, détaillant les sept jalons réels `J0 → J90`.*

---

## Résumé Exécutif

L'horizon de **`90` jours** constitue l'unique point d'ancrage expérimental commun entre la **Série Scientifique V1** (*Aethelgard v40*, `8 640` ticks dans l'[Article 06](../../../articles/fr/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) et [Le Salon des Roses](../../../articles/fr/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)) et la **Série Scientifique V2**. En maintenant identiques le territoire (`20` biomes, `162` salles), la population initiale (`205` PNJ) et le calendrier (`96` ticks/jour), `CS-01` quantifie précisément ce qui change lorsqu'une société cognitive intègre les six moteurs v2 : histoire causale orientée, quarantaine des perceptions, continuité culturelle, science autonome, compression multi-échelles et Historien du Monde (§16).

Les données empiriques de `CS-01_90_days` démontrent cinq sauts mesurables sur exactement les mêmes 90 jours :

1. **Accélération de `11,2×` à `15,2×` en temps réel :** la simulation pure de `90` jours en compression hybride (`day` + `192` ticks scientifiques en direct) s'effectue en **`7,13 s`** contre `79,59 s` en V1 sans LLM (`11,2×`), et l'exécution complète incluant **`12` sondes LLM duales en direct** (`command-a` + `command-r7b`) s'achève en **`79,72 s`** contre `1 214,02 s` (`20,2 min`) dans V1 `seasonal` (`15,2×`) et `1 095,83 s` dans *Le Salon des Roses* (`13,7×`).
2. **Émergence de six couches structurelles inexistantes en V1 (`v1_vs_v2_90d_delta`) :** en 90 jours se consolident **`20` événements historiques vérifiables** (`8` types, `11` sources, `19` événements multi-tick), **`6` arêtes causales orientées (`0` brisée)**, **`3` événements à perceptions divergentes mises en quarantaine**, **`1` monument commémoratif** (*Pierre du Grenier d'Oakhaven*), **`1` dispute de mémoire orale** (*Lignée Miller* vs. `official_archive`) et **`2` technologies émergentes** (`1` matériau + `2` produits dans `CityResourceMarket`) contre `0` en V1.
3. **Boucle cognitive complète en direct ancrée dans la mémoire historique (`100 %`) :** les `6` sondes cognitives (`room_say`, `whisper`, `npc_to_npc`, `ExpeL`, `Dreaming`, `System 2`) intègrent spontanément le monument et la dispute de `J45`. Le TTR en dialogue de `Bruno` (`command-a`) passe de `0,5484` (heuristique) à **`0,6583`** en `room_say` (`+20,0 %`) et **`0,6957`** en `whisper` (**`+26,9 %`**), dépassant les `0,5903` de V1 sous `Gemma 4 E2B`.
4. **Audit vérifié à 100 % des `6` styles de l'Historien (§16) :** les `6` chroniques en direct (`cronica`, `biografia`, `informe`, `genealogia`, `historia_regional`, `resumen_politico`) franchissent le Fact-Checking Gate avec **`grounding_score = 1.0000`**, **`0` hallucination non bloquée**, un gain moyen de TTR de **`+88,0 %`** (`0,3068 → 0,5768`) et un dossier forensique HTML5 de `3 753` octets pour `evt_001440_0003`.
5. **Efficacité de persistance SQLite `2,5×` supérieure :** la sonde `sqlite_day75_probe` sérialise `75` jours complets (incluant graphe causal, science et continuité) dans **`1 676,0 KB` (`1,64 MB`)** — le même volume disque qu'occupaient `30` jours en V1 — avec `195,14 ms` de sauvegarde, `125,34 ms` de chargement et `100 %` de préservation (`invariant_ok = true`).

---

## 1. Comparaison Directe *Ceteris Paribus* : Aethelgard v1 vs. Aethelgard v2 à 90 Jours

Le tableau suivant confronte directement les rapports JSON officiels des deux systèmes sur l'horizon commun de `90` jours :

| Dimension / Métrique empirique | V1 `seasonal` (`90j` · `seed=42`) | V1 *Salon des Roses* (`90j` · `seed=42`) | **V2 `CS-01` (`90j` · `seed=2026`)** | Saut / Delta V1 → V2 |
|---|---:|---:|---:|---|
| **Monde de base et population** | `20` biomes, `162` salles, `205` PNJ | `20` biomes, `162` salles, `205` PNJ | `20` biomes, `30` passages, `162` salles, `205` PNJ | **Topologie 100 % JSON** |
| **Ticks simulés** | `8 640` ticks (`tick`-par-`tick`) | `8 640` ticks (`tick`-par-`tick`) | `8 832` ticks (`6×15j` + `192t` science en direct) | **Multi-échelles hybride** |
| **Temps sans LLM (simulation pure)** | `79,59 s` (`6,79 ms/t`) | `140,95 s` (`10,01 ms/t`) | **`7,13 s`** | **`11,2×` – `19,8×` plus rapide** |
| **Temps total avec Dual LLM en direct** | `1 214,02 s` (`20,2 min`) | `1 095,83 s` (`18,3 min`) | **`79,72 s`** (`12` sondes `command-a`/`r7b`) | **`13,7×` – `15,2×` plus rapide** |
| **TTR dialogue joueur (LLM primaire)** | `0,5903` (`Gemma 4 E2B`) | `0,4898` global / `0,6588` Rosalía | **`0,6583`** (`say`) · **`0,6957`** (`whisper`) | **`+11,5 %` à `+17,9 %` vs. V1** |
| **Graphe causal (`WorldHistory`)** | `0` événement / `0` arête | `0` événement / `0` arête | **`20` événements / `6` arêtes (`0` brisée)** | **Nouvelle couche causale v2** |
| **Perceptions divergentes (§10.4)** | `0` | `0` | **`3` événements avec rumeur/propagande** | **Vérité vs. propagande** |
| **Monuments et disputes orales** | `0` / `0` | `0` / `0` | **`1` monument / `1` dispute cités en dialogue** | **Mémoire collective vivante** |
| **Science autonome et marché** | `0` tech / `0` mat. | `0` tech / `0` mat. | **`2` techs / `1` mat. / `2` produits marché** | **Innovation opérationnelle** |
| **Historien §16 et Fact-Checking Gate** | Inexistant | Inexistant | **`6/6` styles · `grounding = 1.0000`** | **Zéro hallucination** |
| **Persistance SQLite `WAL`** | `1,64 MB` (`30j`, Art. 06) | — | **`1 676,0 KB` (`1,64 MB`, `75j`, `195 ms` sauv.)** | **`2,5×` d'horizon / même MB** |

![Fig. 1 : Évolution Bimensuelle J0 → J90 et Saut Quantitatif V1 vs. V2](images/cs_01_fig01_linea_temporal_d0_d90_y_delta_v1_v2.svg)
*Figure 1 : Panneau A : trajectoire bimensuelle exacte de `CS-01` de `J0` à `J90`, mettant en évidence les deux paliers de complexité historique (`J15` chaîne causale crise/loi/propagande et `J60` impulsions scientifiques autonomes). Panneau B : comparaison du temps d'exécution réel et des nouvelles dimensions structurelles face aux rapports V1.*

### 1.1 Série Bimensuelle Complète (`J0 → J90`) de `CS-01_90_days.timeline`

| Jalon | Tick | Événements totaux | Arêtes causales (`brisées`) | Ratio causal | Types distincts | Sources distinctes | Perceptions diverg. | Techs / Mats / Marché | Monuments / Disputes |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| **`J0`** | `0` | `0` | `0` (`0`) | `0,000` | `0` | `0` | `0` | `0` / `0` / `0` | `0` / `0` |
| **`J15`** | `1 440` | `4` | `3` (`0`) | **`1,000`** | `3` | `6` | `1` | `0` / `0` / `0` | `0` / `0` |
| **`J30`** | `2 880` | `5` | `3` (`0`) | `0,800` | `3` | `6` | `1` | `0` / `0` / `0` | `0` / `0` |
| **`J45`** | `4 320` | `7` | `5` (`0`) | `0,857` | `5` | `8` | `1` | `0` / `0` / `0` | **`1`** / **`1`** |
| **`J60`** | `5 952` | **`20`** | **`6`** (`0`) | `0,400` | **`8`** | **`11`** | **`3`** | **`2` / `1` / `2`** | `1` / `1` |
| **`J75`** | `7 392` | `20` | `6` (`0`) | `0,400` | `8` | `11` | `3` | `2` / `1` / `2` | `1` / `1` |
| **`J90`** | `8 832` | **`20`** | **`6`** (`0`) | `0,400` | **`8`** | **`11`** | **`3`** | **`2` / `1` / `2`** | **`1` / `1`** |

---

## 2. Chronologie Causale des 90 Jours : Climat, Politique, Culture et Science

Contrairement à un journal chronologique passif, chaque phase de `CS-01` tisse des arêtes causales auditables au sein de `WorldHistoryEngine`, depuis la crise initiale d'approvisionnement jusqu'à l'innovation technologique précoce à `J60` :

```mermaid
flowchart LR
    subgraph D15["Jalon J15 · T-1440 (Test Causal PFC §18.2)"]
        E1["evt_001440_0001<br/>economic_crisis<br/>Coupure madera_roble (bosque)"]
        E2["evt_001440_0002<br/>economic_crisis<br/>Coupure trigo/harina (granja)"]
        E3["evt_001440_0003<br/>political_law (98 %)<br/>Subvention Bruno : 6 Oui / 0 Non / 1 Abst.<br/>(-20 MP · +8 u.)"]
        E4["evt_001442_0004<br/>rumor_indication<br/>Propagande : Bruno a accaparé la farine<br/>(en quarantaine sans altérer E3)"]
        E1 --> E3
        E2 --> E3
        E3 --> E4
    end

    subgraph D45["Jalon J45 · T-4320 (Mémoire Culturelle)"]
        E6["evt_004320_0006<br/>monument<br/>Pierre du Grenier d'Oakhaven"]
        E7["evt_004321_0007<br/>family_narrative<br/>Dispute Lignée Miller vs. archives"]
        E3 --> E6
        E3 --> E7
    end

    subgraph D60["Jalon J60 · T-5760..5952 (Embargo et Science en Direct)"]
        E9["evt_005761_0009<br/>Embargo commercial Valia → Bruno"]
        SCI["192 ticks scientific_autonomous<br/>Observations chêne + énergie fluviale<br/>→ 1 matériau · 2 techs · 2 produits marché"]
    end

    D15 --> D45
    D45 --> D60
```

- **Jalon `J15` (`T-1440`) — Test d'Événement Causal PFC §18.2 :** une tempête sur `granja` coupe l'approvisionnement et vide le stock de `harina` (`1,0` u.), déclenchant `evt_001440_0001` et `evt_001440_0002`. L'assemblée convoquée par `Bruno` (`7` votants hydratés : `Bruno`, `Valia`, `Tressa`, `Nessa`, `Marta`, `Julian`, `Hal`) adopte la *Subvention Communale de Farine et de Grain* (`evt_001440_0003`, `6 Oui / 0 Non / 1 Abst.`, `-20,0 MP`, `+8` u., certitude `98 %`, durée `4` ticks). Deux ticks plus tard (`T-1442`), la *Faction Marchande Spéculatrice* injecte une propagande diffamatoire (`evt_001442_0004`), maintenue **isolée dans `perceptions`** sans corrompre l'acte législatif. À cet instant, `100 %` des événements (`ratio = 1,000`) appartiennent à une chaîne causale vérifiable et le dossier forensique est exporté en HTML5 autonome de **`3 753` octets**.
- **Jalon `J45` (`T-4320`) — Monumentalisation et Mémoire Orale en Conflit :** la *Pierre du Grenier d'Oakhaven* (`evt_004320_0006`) est érigée en lien avec le décret `evt_001440_0003` et le contre-récit familial de la *Lignée Miller* (`evt_004321_0007`) est consigné : *« Ce sont les fourniers de la boulangerie, et non les marchands de la place, qui ont soutenu Oakhaven sans spéculer. »* Immédiatement, `broadcast_general_room_chat` comme `whisper_direct_npc_chat` adressés à `Bruno` dans `casa_miller` récupèrent et citent explicitement le monument et la dispute (`say_quotes_monument = true`, `say_quotes_dispute = true`, `whisper_quotes_monument = true`, TTR heuristique `0,5484`).
- **Jalon `J60` (`T-5760` → `T-5952`) — Décollage Scientifique en Temps Réel :** après `192` ticks (`2` jours simulés) en régime `scientific_autonomous`, le graphe historique passe de `7` à **`20` événements** (`+185,7 %`), enregistre un embargo commercial officiel de `Valia` contre `Bruno` (`evt_005761_0009`), consigne des observations expérimentales sur la pénurie de bois de chêne (`evt_005761_0010`) et des modules d'énergie fluviale (`evt_005857_0014`), et aboutit à **`1` matériau émergent, `2` technologies validées et `2` nouveaux produits sur `CityResourceMarket`**.

---

## 3. Boucle Cognitive Complète en Direct (`Dual LLM` : `command-a` + `command-r7b`)

Pour vérifier que l'intégration historique v2 améliore la qualité cognitive réelle — et pas uniquement les gabarits déterministes —, `CS-01` exécute un circuit complet de **`6` sondes cognitives en direct** complété par **`6` chroniques de l'Historien** via le Routeur Dual (`command-a` primaire + `command-r7b` rapide sur FreeLLMAPI, `dual_forced`).

![Fig. 2 : Boucle Cognitive Complète en Direct (Dual LLM) et Saut Lexical TTR dans CS-01](images/cs_01_fig02_bucle_cognitivo_vivo_dual_llm_d45_d90.svg)
*Figure 2 : Panneau A : latence et ancrage historique des 6 sondes cognitives en direct (`19,70 s` cumulés). Panneau B : saut de richesse lexicale (TTR) par rapport au mode heuristique et à V1 `Gemma 4`, accompagné de la télémétrie réelle du Routeur Dual (`command-a` `74,2 tok/s` et `command-r7b` `75,8 tok/s` avec `0` repli sur les deux modèles ; `2` replis antérieurs se sont produits lors du démarrage sur `google/gemma-4-e2b`).*

```mermaid
sequenceDiagram
    autonumber
    participant C as Chroniqueur (Joueur)
    participant B as Bruno (command-a · primary)
    participant H as Hal (command-r7b · fast)
    participant V as Valia (multi-tours)
    participant Mem as Cortex V2 (ExpeL · Dreaming · S2)

    C->>B: room_say dans casa_miller (« Raconte-moi histoire, monuments et disputes »)
    B-->>C: [FACS + TTR 0,6583] Cite la Pierre du Grenier et l'insoumission des fourniers
    H-->>C: [command-r7b · 0,5–1,8 s] Renchérit en citant son père Bruno et la Lignée Miller
    C->>B: whisper direct (« Que gardes-tu en mémoire des disputes ? »)
    B-->>C: [TTR 0,6957 · +26,9 %] « Le pain est un pacte... le levain ne ment pas »
    B->>V: npc_to_npc (3 tours · 1,97 s)
    V-->>B: Protection du levain mère et refuge à El Roble
    B->>Mem: ExpeL (0,56 s) → règle anti-spéculation et réserves
    B->>Mem: Dreaming (1,89 s) → synthèse crise + Lignée Miller + Pierre du Grenier
    B->>Mem: System 2 (2,81 s) → nouvel objectif : protocole de distribution équitable
```

### 3.1 Extraits Verbatim Réels des 6 Sondes Cognitives (`CS-01`)

Tous les textes ci-dessous sont les traductions fidèles des sorties littérales enregistrées dans [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) :

| Sonde cognitive | Modèle / Moteur | Latence | TTR | Extrait verbatim réel du simulateur |
|---|---|---:|---:|---|
| **`room_say` (primaire)** | `command-a` (`primary`) | `9 481,04 ms` *(paire)* | **`0,6583`** | *(Bruno s'adosse à sa chaise, observant le voyageur avec une expression mêlant fierté et mélancolie)* « La Pierre du Grenier d'Oakhaven n'est pas un simple monument, c'est un rappel de la résistance de notre métier. En temps de pénurie, lorsque les marchands accaparaient le grain pour spéculer, les fourniers de la boulangerie, parmi lesquels mes ancêtres, ont ouvert leurs réserves pour nourrir le peuple... » |
| **`room_say` (secondaire)** | `command-r7b` (`fast`) | *(inclus)* | — | *(le regard attentif tourné vers le voyageur)* « La Pierre du Grenier d'Oakhaven est un repère qui rappelle Bruno, le père de Hal. La tempête de farine est une légende qui raconte comment les fourniers de la boulangerie, parmi lesquels Hal, ont soutenu Oakhaven sans spéculer... » |
| **`whisper_paired`** | `command-a` (`primary`) | `2 987,50 ms` | **`0,6957`** | « La Pierre du Grenier n'est pas qu'un morceau de roche, c'est le témoignage d'un engagement. Ma lignée a toujours cru que le pain est un pacte avec la terre et la communauté. Quand les marchands ont voulu transformer le grain en or, mes ancêtres ont choisi de nourrir des bouches, non des bourses. Le récit officiel peut tordre les mots, mais le levain ne ment pas : le pain honnête se juge à la mie, pas dans les archives. » |
| **`npc_to_npc` (`3` tours)** | `local_llm_multi_turn` | `1 968,43 ms` | — | **Bruno :** « Avec ce vent, il est crucial de sécuriser le refuge, Valia. Nous devons protéger le levain mère. » / **Valia :** « Je le sais, Bruno. Je me suis entraînée avec la T-5796, mais la tempête nous a joué de mauvais tours. » / **Bruno :** « Ensemble, nous pouvons faire d'El Roble un refuge sûr... » |
| **`ExpeL`** | Rapide (`r7b`) | `562,43 ms` | — | *Règle distillée :* « Stocker suffisamment de provisions d'urgence et communiquer clairement avec les clients et les fournisseurs afin d'éviter la spéculation et la pénurie d'ingrédients en situation de crise. » |
| **`Dreaming`** | `llm_dreaming_synthesis` | `1 891,06 ms` | — | « La crise d'approvisionnement consécutive à la tempête a renforcé l'importance de l'héritage de la Lignée Miller dans la défense de la communauté face à la spéculation, consolidant la Pierre du Grenier comme symbole de résistance et d'honnêteté dans le métier de boulanger. » |
| **`System 2`** | `llm_system2_deliberation` | `2 813,58 ms` | — | *Nouvel objectif :* « Établir un protocole de distribution équitable des ressources en cas de futures crises, en renforçant la Pierre du Grenier comme symbole de transparence et de résistance communautaire. » |

### 3.2 Audit Honnête de Deux Détails Empiriques Observés

Selon le même standard critique instauré dans *Le Salon des Roses* (V1), l'examen forensique des extraits verbatim met au jour deux détails mineurs qui méritent une documentation explicite :

1. **Fuite d'un identifiant de *tick* brut dans le dialogue `npc_to_npc` :** au tour 2, `Valia` déclare *« Je me suis entraînée avec la T-5796 »*, reprenant littéralement un horodatage interne (`T-5796`) issu d'une entrée épisodique d'entraînement comme s'il s'agissait du nom d'un outil. L'assainissement des préfixes `T-\d+` avant l'injection de souvenirs épisodiques dans les invites conversationnelles multi-tours éliminera ce léger artefact diégétique.
2. **Champ `engine_used: null` dans le wrapper d'`ExpeL` :** bien qu'`ExpeL` ait distillé une règle sémantique complète via LLM en `562,43 ms` (confirmé par le texte produit et le compteur du routeur), le dictionnaire retourné par l'extracteur ne renseigne pas la métadonnée `engine_used`, la laissant à `null`. Il s'agit d'une amélioration triviale d'observabilité sans impact fonctionnel.

---

## 4. Audit des 6 Styles de l'Historien (§16) et Persistance SQLite J75

À la clôture du Jour 90, les `20` événements accumulés forment un corpus suffisamment hétérogène — **`8` types distincts**, **`11` sources** et **`2` bandes de certitude** (`18` `hecho_confirmado` = `90 %` et `2` `rumor_o_indicio` = `10 %`) — pour évaluer les `6` styles de l'Historien du Monde tant en mode déterministe qu'avec `command-a` vérifié par le Fact-Checking Gate (Figure 3).

![Fig. 3 : Audit des 6 Styles de l'Historien, Diversité Historique et Persistance SQLite J75](images/cs_01_fig03_seis_estilos_historiador_y_persistencia_d75.svg)
*Figure 3 : Panneau A : comparaison directe entre les 6 gabarits déterministes (`20` citations chacun en audit global) et leurs 6 homologues en direct sous `command-a` (`6/6` Gate PASS, `grounding = 1.00`, saut TTR moyen de `+88,0 %`). Panneau B : répartition des 8 types d'événements, bandes de certitude épistémique (`90 %` confirmé / `10 %` rumeur) et sonde SQLite du Jour 75 (`1 676,0 KB`).*

```mermaid
graph TD
    E["20 Événements à J90<br/>(11 sources · 19 multi-tick)"] --> C1["18 hecho_confirmado (90 %)<br/>crise · loi · monument · science"]
    E --> C2["2 rumor_o_indicio (10 %)<br/>propagande · récit contesté"]
    C1 --> H["WorldHistorian (§16) · 6 Styles"]
    C2 --> H
    H --> ST1["cronica · informe · resumen_politico<br/>(TTR 0,566–0,587 · 13–18 citations)"]
    H --> ST2["biografia (Bruno) · genealogia (Miller)<br/>historia_regional (valle)<br/>(TTR 0,558–0,605 · 9–15 citations)"]
    ST1 --> G["Fact-Checking Gate : 6/6 PASS<br/>grounding = 1.0000 · 0 bloquée"]
    ST2 --> G
```

| Style éditorial (`CS-01` · An `1200`) | Niveau / Sujet | Déterministe (citat. / car. / TTR) | `command-a` Vérifié (citat. / car. / TTR) | Gain TTR | Latence | Gate |
|---|---|---:|---:|---:|---:|---|
| **`cronica`** | `global` | `20` / `5 765` / `0,2674` | `17` / `1 525` / **`0,5741`** | **`+114,7 %`** | `7 476,20 ms` | ✅ `1,00` |
| **`biografia`** | `biography` / `Bruno` | `20*` / `3 757` / `0,3825` | `9` / `1 448` / **`0,6050`** | **`+58,2 %`** | `7 425,80 ms` | ✅ `1,00` |
| **`informe`** | `global` | `20` / `6 174` / `0,2849` | `13` / `1 704` / **`0,5656`** | **`+98,5 %`** | `10 545,65 ms` | ✅ `1,00` |
| **`genealogia`** | `family` / `Famille Miller` | `20*` / `3 762` / `0,3592` | `9` / `1 671` / **`0,5579`** | **`+55,3 %`** | `7 133,49 ms` | ✅ `1,00` |
| **`historia_regional`** | `local` / `valle` | `20*` / `4 346` / `0,2694` | `15` / `1 666` / **`0,5720`** | **`+112,3 %`** | `12 890,26 ms` | ✅ `1,00` |
| **`resumen_politico`** | `global` | `20` / `5 990` / `0,2773` | `18` / `1 501` / **`0,5865`** | **`+111,5 %`** | `7 396,38 ms` | ✅ `1,00` |

*\*Note :* `20*` correspond à l'audit déterministe global des 6 styles (`historian_six_styles_audit`, longueurs `5 945` / `5 992` / `5 962` caractères) ; les colonnes `car.` et `TTR` déterministes reflètent le gabarit spécifique filtré par sujet/région directement confronté à `command-a` (`historian_six_styles_live_llm`).

Enfin, la sonde **`sqlite_day75_probe`** confirme la parité absolue de persistance face à V1 : avec `1 676,0 KB` (`1,64 MB` sur disque), `save_world` s'achève en `195,14 ms` et `load_world` en `125,34 ms`, restaurant intacts les `20/20` événements, les `205` PNJ et la devise `MP` (`invariant_ok = true`).

---

## 5. Traçabilité Directe vers le Code Source et les Jeux de Données

- **Implémentation de l'étude de cas `CS-01` :** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L345-L669) (`run_cs01_90_days`).
- **Jeu de données empirique V2 (`CS-01_90_days`) :** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).
- **Jeux de données empiriques de référence V1 (90–91 jours) :** [`data/seasonal_llm_vs_heuristic_report.json`](../../../../data/seasonal_llm_vs_heuristic_report.json) · [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) · [`data/comparative_eval_report.json`](../../../../data/comparative_eval_report.json).
- **Moteurs audités dans `CS-01` :** [`core/world_history.py`](../../../../core/world_history.py), [`core/generational_continuity.py`](../../../../core/generational_continuity.py), [`core/science_autonomy.py`](../../../../core/science_autonomy.py), [`core/world_historian.py`](../../../../core/world_historian.py), [`core/npc_dialogue_engine.py`](../../../../core/npc_dialogue_engine.py), [`core/llm_client.py`](../../../../core/llm_client.py), [`memory/persistence.py`](../../../../memory/persistence.py).

---

## 6. Références Scientifiques

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
2. **Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023).** *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560. [https://arxiv.org/abs/2310.08560](https://arxiv.org/abs/2310.08560)
3. **Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024).** *ExpeL: LLM Agents Are Experiential Learners*. Proceedings of AAAI 2024, 38(17), 19632–19642. [https://doi.org/10.1609/aaai.v38i17.29936](https://doi.org/10.1609/aaai.v38i17.29936)
4. **Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023).** *Reflexion: Language Agents with Verbal Reinforcement Learning*. Advances in Neural Information Processing Systems (NeurIPS 2023), 36. [https://arxiv.org/abs/2303.11366](https://arxiv.org/abs/2303.11366)
5. **Kahneman, D. (2011).** *Thinking, Fast and Slow* (Architecture duale Système 1 / Système 2). Farrar, Straus and Giroux.
6. **Ekman, P., & Friesen, W. V. (1978).** *Facial Action Coding System (FACS): A Technique for the Measurement of Facial Movement*. Consulting Psychologists Press.
7. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. Proceedings of EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
8. **Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., & Fung, P. (2023).** *Survey of Hallucination in Natural Language Generation*. ACM Computing Surveys, 55(12), Article 248. [https://doi.org/10.1145/3571730](https://doi.org/10.1145/3571730)
9. **Halbwachs, M. (1950).** *La Mémoire collective* (Monuments et disputes de mémoire orale communautaire). Presses Universitaires de France.
10. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
11. **Templin, M. C. (1957).** *Certain Language Skills in Children: Their Development and Interrelationships* (*Type-Token Ratio*, TTR). University of Minnesota Press.
12. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. [https://arxiv.org/abs/2502.08691](https://arxiv.org/abs/2502.08691)
13. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien*. Librairie Armand Colin.
14. **Hipp, D. R. / SQLite Consortium (2024).** *Write-Ahead Logging (`PRAGMA journal_mode=WAL`)*. [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
15. **Tulving, E. (1972).** *Episodic and Semantic Memory*. Dans E. Tulving & W. Donaldson (dir.), *Organization of Memory* (p. 381–403). Academic Press.
16. **Ostrom, E. (1990).** *Governing the Commons: The Evolution of Institutions for Collective Action* (Assemblées et subventions communales face à la pénurie de ressources). Cambridge University Press. [https://doi.org/10.1017/CBO9780511807763](https://doi.org/10.1017/CBO9780511807763)

---

[⬅️ CS-00 : Protocole de Base (`T = 0`)](00_protocolo_experimental_y_anatomia_base_t0.md) · [🏠 Index Études Longitudinales](README.md) · [▶️ CS-02 : Horizon 1 An et Invariance](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [📚 Index Série V2](../README.md) · [🌹 Série V1 (90 jours)](../../../articles/fr/salon_de_las_rosas/README.md) · [🏠 README Principal](../../../../README.fr.md)
