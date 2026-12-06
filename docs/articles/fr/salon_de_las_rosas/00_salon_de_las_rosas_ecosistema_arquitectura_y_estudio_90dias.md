# Article 00 · Le Salon des Roses (`casa_meretrices`) : Écosystème Nocturne, *Cognitive Seeding* en 8 Couches et Étude Expérimentale Appariée sur 90 Jours

> ⬅️ [Index de la sous-série](README.md) · 📚 [Série Principale](../README.md) · 🌐 **Langue / Language:** [🇪🇸 Español](../../salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [🇬🇧 English](../../en/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../../de/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)

**Auteurs :** Équipe de Recherche *NPC Cognitive Lab (Aethelgard v40)*  
**Sous-série :** Études de Cas Avancées · Le Salon des Roses (`00/05` · Étude Maîtresse de la Salle)  
**Données empiriques :** [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) [10] · **Graine :** `seed=42` · **Horizon :** `90` jours (`8 640` ticks × 2 branches) · **Population :** `205` PNJ  
**Modèles locaux évalués en direct :** `google/gemma-4-e2b` (`Q4_K_M`, primaire) + `lfm3-1.7b` (`Q8_0`, rapide) sur LM Studio (`http://localhost:1234/v1`)

![Couverture éditoriale : Le Salon des Roses — Architecture nocturne et constellation cognitive multi-agents](../../salon_de_las_rosas/images/salon_00_portada_salon_de_las_rosas.png)

> **Résumé exécutif.** Dans la série principale ([Articles 01–06](../README.md)), nous avons démontré qu'un cortex cognitif découplé à 6 modalités permet de soutenir des mondes persistants de 205 agents avec une récupération stable sur des saisons entières. Dans cette étude maîtresse, nous descendons de l'échelle macroscopique de la civilisation vers un **laboratoire micro-sociologique concret** : un unique salon nocturne d'Oakhaven — **Le Salon des Roses (`casa_meretrices`)** — et ses **cinq résidentes permanentes** (`Madame Margot`, `Rosalía`, `Celina`, `Viviana` et `Mirabel`). Grâce à l'injection formelle de profils de ***Cognitive Seeding* en 8 couches** ([`memory/cognitive_seeding.py`](../../../../memory/cognitive_seeding.py#L342-L862)) et à une simulation appariée contrôlée de **90 jours (`8 640` ticks)** face à 9 contreparties hydratées (`Silas`, `Julian`, `Dorian`, `Bruno`, `Garret`, `Valia`, `Sylvia`, `Lyra` et `Elena`), nous documentons cinq phénomènes empiriques remarquables et quatre anomalies architecturales réelles sans fard :
>
> 1. **Précision sémantique en direct de `15/15` (`100,0 %`) contre `4/15` (`26,7 %`)** au Jour 90 sur `google/gemma-4-e2b` face au *Full-History 4K Stuffing* (`1 331,5` contre `4 934,7` tokens de prompt, **`−73,0 %`** ; `11,63 s` contre `23,21 s` de latence moyenne, **`2,0×` plus rapide** ; `0` hallucination contre `3` hallucinations, `2` faux positifs par écho et `3` boucles de contamination de contexte pour Base 4K).
> 2. **Divergence comportementale émergente non scriptée de `Celina` :** tandis que ses quatre sœurs maintenaient le noyau nocturne en accumulant **`577,93–588,36 MP`**, l'interaction entre les attracteurs narratifs (`INVESTIGATE_ATTRACTOR : 5 424` ticks) et les aspirations de Celina l'a spontanément transformée en une **émissaire itinérante** (`85,22 %` à `taberna_el_roble`, `7,88 %` à `embarcadero_puerto`, `2,36 %` à `almacenes_aduaneros`), réduisant son solde à **`25,21 MP`** mais triplant sa capture de faits bi-temporels (**`61`** contre `20–26`) et forgeant des alliances inattendues (`Lyra +0,900 close_friend`, `Julian +0,360 friend`).
> 3. **Polarisation législative auditable lors de l'Assemblée Communale du Jour 45 (`T-4325`) :** la motion de baisse fiscale proposée par `Madame Margot` a été **adoptée par `11 OUI / 2 NON / 1 ABSTENTION`**, alignant unanimement les 5 dames et les artisans face au vote négatif de `Silas` (`−0,32`, `enemy`) et `Julian` (`−0,32`, `rival`) ainsi qu'à l'abstention prudente de `Dorian` (`0,00`).
> 4. **Pollinisation culturelle émergente de compétences Voyager (`1 → 6..9` arts par résidente) :** à partir d'une unique compétence semée par personnage, la diffusion sociale et les mentorats formels ont engendré `38` instances de compétences actives au Salon, incluant une transmission culturelle en **deux sauts** (`Rosalía → Mirabel → Madame Margot` dans *Cour Royale 21*).
> 5. **Audit honnête de 4 goulots d'étranglement réels du simulateur v40 :** sur-déclenchement de `FastDecisionGate` sur `4/16` tours conversationnels, saturation asymptotique de `PAD` vers `(1,00 ; 0,09 ; 1,00)`, absence de trafic externe spontané dans `casa_meretrices` (`0` visiteur non scripté du fait du routage de `HOBBY_SPOT_KEYWORDS` et `SEEK_SHELTER` vers `taberna_el_roble`), et dérive de rôle dans `/say` au Jour 60 après l'apprentissage du luth par diffusion sociale.

---

## Table des Matières

1. [Motivation Scientifique : De la Population Anonyme à l'Identité Profonde Semée](#1-motivation-scientifique--de-la-population-anonyme-à-lidentité-profonde-semée)
2. [Topologie Architecturale du Salon des Roses (`casa_meretrices`)](#2-topologie-architecturale-du-salon-des-roses-casa_meretrices)
3. [Protocole de *Cognitive Seeding* en 8 Couches pour les 5 Résidentes](#3-protocole-de-cognitive-seeding-en-8-couches-pour-les-5-résidentes)
4. [Plan Expérimental Apparié sur 90 Jours (`8 640` Ticks)](#4-plan-expérimental-apparié-sur-90-jours-8-640-ticks)
5. [Dynamique Circadienne Nocturne et Divergence Spatiale Émergente](#5-dynamique-circadienne-nocturne-et-divergence-spatiale-émergente)
6. [Autonomie GOAP + D2A + HTN : Le Quatuor Ancré face à Celina l'Émissaire](#6-autonomie-goap--d2a--htn--le-quatuor-ancré-face-à-celina-lémissaire)
7. [Économie en Pièces d'Argent (MP), Mémoire Épisodique et Faits Bi-Temporels](#7-économie-en-pièces-dargent-mp-mémoire-épisodique-et-faits-bi-temporels)
8. [Gouvernance au Jour 45, Liens Sociaux et Diffusion Culturelle Voyager](#8-gouvernance-au-jour-45-liens-sociaux-et-diffusion-culturelle-voyager)
9. [Moteur Heuristique vs. Routeur Dual LLM Local : Métriques Pragmatiques et Transcriptions](#9-moteur-heuristique-vs-routeur-dual-llm-local--métriques-pragmatiques-et-transcriptions)
10. [Audit Longitudinal au Jour 90 (15 Sondes sur `google/gemma-4-e2b`) : Cortex v40 vs. Base 4K](#10-audit-longitudinal-au-jour-90-15-sondes-sur-googlegemma-4-e2b--cortex-v40-vs-base-4k)
11. [Diagnostic Honnête de 4 Anomalies Architecturales Réelles (Feuille de Route v41)](#11-diagnostic-honnête-de-4-anomalies-architecturales-réelles-feuille-de-route-v41)
12. [Guide de Lecture des 5 Dossiers Individuels et Reproductibilité](#12-guide-de-lecture-des-5-dossiers-individuels-et-reproductibilité)
13. [Références Bibliographiques](#13-références-bibliographiques)

---

## 1. Motivation Scientifique : De la Population Anonyme à l'Identité Profonde Semée

L'une des limites classiques des simulations multi-agents fondées sur de grands modèles de langage — telles que *Smallville* [1] ou *Project Sid* [2] — réside dans ce que l'on appelle l'**homogénéisation par démarrage à froid (*cold-start flattening*)** : lorsque les agents entament une simulation avec seulement deux phrases biographiques dans le *system prompt*, leurs trajectoires longitudinales tendent à converger vers des archétypes génériques d'assistant courtois, incapables de soutenir des tensions politiques préalables, des codes privés partagés, des règles de métier rigoureuses ou des griefs asymétriques envers des factions rivales [3].

Pour soumettre cette hypothèse à une mise à l'épreuve rigoureuse dans **Aethelgard v40**, nous formulons une question expérimentale concrète :

> **Question de recherche ($H_1$) :** *Que se passe-t-il lorsque nous dotons dès le Tick 0 les cinq résidentes d'une même salle nocturne d'un passé dense, cohérent et interconnecté au moyen d'un **Cognitive Seeding en 8 couches** (identité noyau, faits bi-temporels, mémoires épisodiques fondatrices, réflexions de Système 2, compétences procédurales Voyager, graphe d'entités, vecteur affectif PAD calibré et liens `SocialBondsEngine`), et que nous laissons la simulation de 205 agents évoluer de manière autonome pendant une saison complète de 90 jours (`8 640` ticks) ?*

Le point de départ narratif et architectural s'inspire de la chronique originale de **Rosalía** (ancienne joueuse de Bahiagris poursuivie par le banquier `Silas Beaumont` après avoir refusé d'escroquer les artisans `Bruno` et `Garret` à l'aide de billets à ordre falsifiés de `150 MP`), étendue avec une rigueur canonique à toute la confrérie de **`casa_meretrices`** (*Le Salon des Roses*) : `Madame Margot`, `Rosalía`, `Celina`, `Viviana` et `Mirabel`. L'ensemble de l'écosystème utilise strictement la monnaie officielle d'Aethelgard — les **Pièces d'Argent (`MP`)** — et s'intègre de manière permanente dans [`memory/cognitive_seeding.py`](../../../../memory/cognitive_seeding.py#L342-L862) afin que tout chercheur ou utilisateur de l'Observatoire Web puisse l'invoquer ou le répliquer en une seule commande.

---

## 2. Topologie Architecturale du Salon des Roses (`casa_meretrices`)

Dans le catalogue territorial d'Aethelgard (`data/world_catalog_locations.json`, région `valle`), le Salon des Roses constitue un **micro-écosystème biphasique à régime nocturne** (`shift_type = "nocturnal"`), composé de deux nœuds couplés dans le graphe spatial et relié diplomatiquement à quatre foyers de pouvoir économique et culturel d'Oakhaven et de la côte de Bahiagris :

1. **Salle publique nocturne (`casa_meretrices`) :** *Maison des Courtisanes (Salon des Roses)*, espace de type `commercial`, d'une capacité de `14` occupants simultanés, régi par `Madame Margot`. Il abrite les divans de damas, le tapis vert de feutre pour la *Cour Royale (21)*, le coin de causerie rhétorique, l'estrade acoustique du luth à sept cordes et la table cérémonielle du thé au jasmin.
2. **Espace privé de repos diurne (`habitaciones_meretrices`) :** *Appartements Privés des Dames*, espace de type `residential`, où les cinq résidentes exécutent leur fenêtre circadienne de sommeil inversé (`06:00–13:59`, régulée dans [`core/autonomous_simulation.py`](../../../../core/autonomous_simulation.py#L832-L843)) ainsi que la consolidation synaptique *Dreaming*.

```mermaid
flowchart LR
    subgraph SALON["Le Salon des Roses · Régime Nocturne (17:00–05:59)"]
        direction TB
        MM["Madame Margot (49)<br/>Régente · Diplomatie<br/>PAD0=(0.35, 0.45, 0.88)"]
        RO["Rosalía (29)<br/>Cartes · Cour Royale 21<br/>PAD0=(0.25, 0.55, 0.70)"]
        CE["Celina (26)<br/>Causerie · Rhétorique<br/>PAD0=(0.55, 0.50, 0.65)"]
        VI["Viviana (24)<br/>Luth · Bouclier Acoustique<br/>PAD0=(0.60, 0.58, 0.55)"]
        MI["Mirabel (22)<br/>Thé au Jasmin · Confidences<br/>PAD0=(0.52, 0.45, 0.53)"]
        MM --- RO
        MM --- CE
        MM --- VI
        MM --- MI
        RO --- CE
        RO --- VI
        RO --- MI
    end

    subgraph VALLE["Alliés Corporatifs et Érudits (Oakhaven)"]
        BR["Bruno (56 · Boulanger)<br/>Sauvé d'un billet de 150 MP"]
        GA["Garret (41 · Tailleur de pierre)<br/>Peña Gris · Sauvé de 150 MP"]
        VA["Valia (47 · Aubergiste)<br/>Taverne El Roble"]
        SY["Sylvia (38 · Vigneronne)<br/>Liqueur de prune en direct"]
        LY["Lyra (Troubadour)<br/>Duos avec Viviana et Celina"]
        EL["Elena (Apothicaire)<br/>Formule jasmin et mélisse"]
    end

    subgraph BEAUMONT["Bloc Marchand Rival (Bahiagris / Chambre Marchande)"]
        SI["Silas Beaumont (52)<br/>Banquier · Billets 150 MP<br/>enemy (-0.72 / -0.85)"]
        JU["Julian Beaumont (45)<br/>Taxateur Douanes · Tarif 28 MP<br/>rival (-0.55 / -0.65)"]
        DO["Dorian Beaumont (33)<br/>Greffier · Actes biaisés<br/>rival (-0.45)"]
    end

    SALON ==>|"Pacte corporatif et approvisionnement"| VALLE
    BEAUMONT -.->|"Pression tarifaire et persécution"| SALON
    RO -.->|"Preuves de Peña Gris"| BEAUMONT
    CE -.->|"Sondage itinérant (El Roble / Port)"| VALLE
    CE -.->|"Surveillance portuaire"| BEAUMONT
```

### Tableau 1 · Fiche Basale vs. État Semé (Jour 0) des 5 Résidentes

| Résidente | Âge | Rôle canonique | Préréglage officiel (`cognitive_seeding.py`) | PAD catalogue | PAD semé J0 (`P, A, D`) | Solde initial (MP) | Compétence Voyager semée (`maîtrise J0`) | Lien vers le dossier |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Madame Margot** | 49 | Madame et Régente du Salon | [`salon_madame_margot`](../../../../memory/cognitive_seeding.py#L342-L443) | `(0,40 ; 0,35 ; 0,70)` | `(0,35 ; 0,45 ; 0,88)` | `85,0 MP` | `protocolo_diplomatico_salon` (`0,92`) | [Article 01](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) |
| **Rosalía** | 29 | Dame des Cartes et des Toasts | [`salon_rosalia_naipes`](../../../../memory/cognitive_seeding.py#L445-L553) | `(0,45 ; 0,55 ; 0,55)` | `(0,25 ; 0,55 ; 0,70)` | `60,0 MP` | `partida_naipes_alta_mesa` (`0,88`) | [Article 02](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) |
| **Celina** | 26 | Dame de Causerie et de Galanterie | [`salon_celina_galanteria`](../../../../memory/cognitive_seeding.py#L555-L653) | `(0,50 ; 0,45 ; 0,50)` | `(0,55 ; 0,50 ; 0,65)` | `42,0 MP` | `tertulia_retorica_galante` (`0,86`) | [Article 03](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) |
| **Viviana** | 24 | Chanteuse et Dame du Luth | [`salon_viviana_laud`](../../../../memory/cognitive_seeding.py#L655-L753) | `(0,55 ; 0,50 ; 0,45)` | `(0,60 ; 0,58 ; 0,55)` | `38,0 MP` | `balada_laud_sincronia_acustica` (`0,87`) | [Article 04](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) |
| **Mirabel** | 22 | Dame de Danse et de Confidences | [`salon_mirabel_confidencias`](../../../../memory/cognitive_seeding.py#L755-L853) | `(0,50 ; 0,40 ; 0,45)` | `(0,52 ; 0,45 ; 0,53)` | `32,0 MP` | `ritual_te_jazmin_confidencias` (`0,84`) | [Article 05](05_mirabel_danza_confidencias_y_cronica_90dias.md) |

---

## 3. Protocole de *Cognitive Seeding* en 8 Couches pour les 5 Résidentes

Contrairement au *prompt engineering* statique — où toute la biographie réside dans une chaîne volatile susceptible d'être oubliée ou écrasée —, [`CognitiveSeedingEngine.apply_salon_de_las_rosas_seeding()`](../../../../memory/cognitive_seeding.py#L1151-L1212) hydrate les cinq `DualSystemNPC` complets et peuple de manière structurée **huit sous-systèmes persistants** (vérifiés dans SQLite WAL au moyen de [`tests/test_salon_de_las_rosas_seeding.py`](../../../../tests/test_salon_de_las_rosas_seeding.py)) :

```mermaid
flowchart TB
    P["SeedingPreset canonique<br/>(memory/cognitive_seeding.py)"] --> C1["Couche 1 · Core Memory (MemGPT)<br/>persona / human / scratchpad"]
    P --> C2["Couche 2 · Épisodes Fondateurs<br/>3 vécus ancrés à T=-100"]
    P --> C3["Couche 3 · Réflexions Système 2<br/>2 axiomes vitaux à T=-50"]
    P --> C4["Couche 4 · Faits Bi-Temporels<br/>3–4 faits structurés à T=-80"]
    P --> C5["Couche 5 · SkillLibrary (Voyager)<br/>1 compétence exécutable (0.84–0.92)"]
    P --> C6["Couche 6 · Graphe d'Entités<br/>5–9 arêtes ALLIED/HOSTILE/SUSPECTS"]
    P --> C7["Couche 7 · Calibration Affective PAD<br/>Δ(P,A,D) + autonomy_unlocked=True"]
    P --> C8["Couche 8 · SocialBondsEngine<br/>10 liens close_friend (+0.78)<br/>+ 5 rivalités/inimitiés Beaumont"]
    C1 & C2 & C3 & C4 & C5 & C6 & C7 & C8 --> WAL["Persistance SQLite WAL<br/>+ Briefing RRF < 400 tokens"]
```

Concrètement, la couche 8 sème d'emblée un bloc de sororité cohésif (**10 paires `close_friend`** intra-salon avec `affinity = +0,780`, `trust = 1,000`, `respect = 1,000`) conjointement aux cinq tensions documentées contre la Chambre Marchande de Bahiagris :

- `Madame Margot ↔ Silas` : `enemy` (`affinity = −0,720`), `Madame Margot ↔ Julian` : `rival` (`−0,550`).
- `Rosalía ↔ Silas` : `enemy` (`affinity = −0,850`), `Rosalía ↔ Julian` : `rival` (`−0,650`).
- `Celina ↔ Dorian` : `rival` (`affinity = −0,450`).
- **Calibration affective et apprentissage :** le vecteur affectif initial répond à l'espace *Pleasure–Arousal–Dominance* [8] avec `autonomy_unlocked = True`, complété tout au long de la saison par le moteur de leçons expérientielles *ExpeL* [9].

En outre, au Tick 5 des deux branches expérimentales est affirmé un fait bi-temporel commercial commun aux cinq résidentes (`Arancel Portuario Beaumont · tarifa_vigente = "12 MP por barrica"` — *Tarif Portuaire Beaumont : 12 MP par barrique*), qui sera muté au Jour 30 (`T-2885`) en `"28 MP por barrica"` (*28 MP par barrique*), permettant d'auditer la **récupération bi-temporelle `as_of` sans contradiction** au bout de 90 jours [4].

---

## 4. Plan Expérimental Apparié sur 90 Jours (`8 640` Ticks)

L'expérience s'exécute via [`experiments/salon_de_las_rosas_90d_eval.py`](../../../../experiments/salon_de_las_rosas_90d_eval.py#L497) selon un **plan de mondes jumeaux appariés** avec contrôle strict de l'aléatoire (`random.seed(42)`), population identique (`205` PNJ), foyer `CogLOD Tier 1` fixé sur `casa_meretrices` et `14` agents complets hydratés dès le Jour 0 (les 5 résidentes + 9 contreparties de la vallée et de la côte) :

- **Branche A (`Sin_LLM_Local` — Contrôle Heuristique) :** moteur cognitif déterministe (gabarits pragmatiques, *Dreaming* thématique et synthèse inductive sur CPU, sans appels HTTP vers LM Studio). Durée réelle mesurée : **`140,95 s`** (`86,49 s` d'avancement de simulation en arrière-plan ; `10,01 ms/tick`).
- **Branche B (`Con_LLM_Local_Dual` — Routeur Dual LM Studio) :** moteur d'arrière-plan identique (`41,93 s` ; `4,85 ms/tick` sur cette exécution) avec activation explicite du routeur dual (`google/gemma-4-e2b` primaire + `lfm3-1.7b` rapide) lors des **7 jalons bimensuels** (`J1, J15, J30, J45, J60, J75, J90`) et lors de l'**audit final en direct sur 15 sondes** (`30` inférences directes sur Gemma 4). Durée totale mesurée : **`1 095,83 s`** (`18 min 16 s`).

### Tableau 2 · Chronogramme des Jalons Bimensuels Exécutés dans les Deux Branches

| Jour | Tick | Climat Vallée | Scène / Événement Canonique dans `casa_meretrices` | Modules Cognitifs Sollicités |
| :---: | :---: | :--- | :--- | :--- |
| **J1** | `T-101` | Vent d'Ouragan | Réception de gala (`/say` `Aventurero`) + duel de *Cour Royale 21* avec `Rosalía` (`18` points, *Main de l'Étranger*) | `FastDecisionGate`, `/whisper` Primaire, `ExpeL` (Margot), `Dreaming` (Rosalía) |
| **J15** | `T-1445` | Brouillard Épais | Intimidation coercitive de `Julian` envers `Rosalía` (réputation `insult_disrespect`) + réconciliation autour d'un thé au jasmin (`Mirabel`) | Limite éthique + ToM, `FastDecisionGate`, `NPC↔NPC` (Margot–Rosalía), `ExpeL` (Mirabel), `Dreaming` (Margot) |
| **J30** | `T-2885` | Pluie Fine | **Mutation bi-temporelle :** hausse tarifaire `12 → 28 MP/barrique` + causerie `/say` et `/whisper` avec `Celina` | `BiTemporalStore`, `/say` + `/whisper`, `NPC↔NPC` (Rosalía–Celina), **`System 2` (Rosalía)**, `ExpeL` + `Dreaming` (Celina) |
| **J45** | `T-4325` | Part. Nuageux | **Assemblée Communale** convoquée par `Madame Margot` (`LOWER_TAXES`) + vote nominal des `14` agents hydratés | `GovernanceEngine` + biais `SocialBondsEngine`, `/whisper` (Margot, Viviana), `NPC↔NPC` (Margot–Celina), `ExpeL` (Rosalía), `Dreaming` (Viviana) |
| **J60** | `T-5765` | Ensoleillé | Défense de l'honneur du Salon par `Aventurero` + demande de bouclier acoustique en mode mineur (`/say` à `Viviana`) + confidence des `150 MP` (`Rosalía`) | `SocialReputationEngine`, `ConversationalArbiter`, `/whisper` (Rosalía), `NPC↔NPC` (Viviana–Mirabel), `ExpeL` (Viviana), `Dreaming` (Mirabel) |
| **J75** | `T-7205` | Vent d'Ouragan | Confidence d'adieu avec `Mirabel` + **diffusion sociale explicite** dans `casa_meretrices` (`Viviana → Margot`) | `SocialKnowledgeDiffusionEngine`, `/whisper` (Mirabel), `NPC↔NPC` (Viviana–Rosalía), **`System 2` (Margot)**, `ExpeL` (Margot), `Dreaming` (Rosalía) |
| **J90** | `T-8645` | Pluie Fine | Bilan trimestriel `/whisper` avec **chacune des 5 dames** + **Audit de 15 sondes** (déterministe 4K/8K + 30 inférences directes Gemma 4) | `VanguardCognitiveCortex` 5-canaux RRF vs. `FullHistoryStuffingBaseline` 4K/8K |

---

## 5. Dynamique Circadienne Nocturne et Divergence Spatiale Émergente

Une première épreuve de validité écologique consiste à vérifier si le moteur circadien ([`core/autonomous_simulation.py`](../../../../core/autonomous_simulation.py#L832-L843)) parvient à maintenir un **régime nocturne inversé authentique** pendant 90 jours complets sans se désynchroniser, et comment ce rythme interagit avec les facteurs climatiques et les attracteurs narratifs de la vallée.

![Rythme circadien nocturne et distribution spatiale des 5 résidentes](images/salon_00_fig01_circadiano_ocupacion_24h.svg)

Les données d'occupation horaire moyenne dans `casa_meretrices` sur `8 640` ticks révèlent une signature circadienne cristalline :

- **Fenêtre de silence diurne absolu (`08:00–13:59`) :** occupation moyenne de **`0,00` résidente** (`0,26` à `06:00` et `0,01` à `07:00` durant la transition vers `habitaciones_meretrices`). Aucune résidente ne reste indûment de garde en horaire matinal.
- **Transition vespérale (`14:00–16:59`) :** activité partielle (`0,83` à `14:00`, `0,35` à `15:00`, `1,16` à `16:00`) tandis que les dames alternent loisirs, brèves visites à `plaza_valle` ou `academia_gramatica` et préparatifs du salon.
- **Plateau nocturne de service (`17:00–05:59`) :** occupation soutenue entre **`2,02` et `2,69` résidentes**, atteignant son pic maximal à **`18:00` (`2,69`)**, **`20:00` (`2,67`)** et **`19:00` (`2,66`)**.

Pourquoi le plateau nocturne se situe-t-il autour de `2,69` sur `5` résidentes et non près de `4,5` ? La figure de droite répond en toute transparence empirique par deux mécanismes réels du simulateur :

1. **Abri climatique sévère (`SEEK_SHELTER`) :** durant les tempêtes de vent d'ouragan, la neige et les orages de la saison, `Madame Margot`, `Rosalía`, `Viviana` et `Mirabel` ont consacré entre **`44,26 %` et `44,56 %`** du total des ticks à `taberna_el_roble` (le refuge canonique du biome `valle`), répartissant le reste entre `casa_meretrices` (`31,03 %–36,04 %`) et `habitaciones_meretrices` (`19,12 %–19,34 %`).
2. **La grande divergence émergente de `Celina` :** alors que ses quatre sœurs conservaient des profils quasi jumeaux, `Celina` n'a passé que **`1,81 %`** des ticks dans `casa_meretrices` et **`1,25 %`** dans `habitaciones_meretrices`, déplaçant son centre de gravité vital vers **`taberna_el_roble` (`85,22 %`)**, **`embarcadero_puerto` (`7,88 %`)** et **`almacenes_aduaneros` (`2,36 %`)** — précisément les nœuds logistiques du clan Beaumont.

---

## 6. Autonomie GOAP + D2A + HTN : Le Quatuor Ancré face à Celina l'Émissaire

Le planificateur d'utilité `UtilityGOAPPlanner` ([`core/autonomy_engine.py`](../../../../core/autonomy_engine.py#L53)) évalue à chaque tick neuf buts compétitifs alimentés par les pulsions homéostatiques *Desire-Driven Autonomy* (D2A [5]) et la psyché individuelle. La Figure 2 ventile l'intégralité des `8 640` ticks par résidente.

![Allocation autonome de buts GOAP+D2A sur 90 jours](images/salon_00_fig02_goap_y_divergencia_celina.svg)

### Tableau 3 · Ventilation Exacte des Buts GOAP (`8 640` Ticks) et Plans HTN Autonomes Émergents

| Résidente | `SEEK_SHELTER` | `WORK_CRAFT` | `REST_AT_HOME` | `INVESTIGATE_ATTRACTOR` | `PURSUE_ASPIRATION` | `PURSUE_HOBBY` | `SOCIALIZE_LEISURE` | `EXECUTE_HTN_STEP` | `STUDY` | Plan HTN émergent observé *(traduit de l'espagnol)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Madame Margot** | `3 246` (`37,6 %`) | `2 755` (`31,9 %`) | `1 735` (`20,1 %`) | `0` | `363` (`4,2 %`) | `246` (`2,8 %`) | `224` (`2,6 %`) | `71` (`0,8 %`) | `0` | *Faire du Salon un refuge de distinction et de haute conversation* |
| **Rosalía** | `3 264` (`37,8 %`) | `2 740` (`31,7 %`) | `1 716` (`19,9 %`) | `0` | `384` (`4,4 %`) | `244` (`2,8 %`) | `223` (`2,6 %`) | `69` (`0,8 %`) | `0` | *Faire sauter la banque des joueurs étrangers et sécuriser le patrimoine* |
| **Celina** | `2 011` (`23,3 %`) | **`164` (`1,9 %`)** | **`136` (`1,6 %`)** | **`5 424` (`62,8 %`)** | **`718` (`8,3 %`)** | `69` (`0,8 %`) | `48` (`0,6 %`) | `69` (`0,8 %`) | **`1`** | *Inspirer des poèmes et des ballades mémorables tout en préservant sa liberté* |
| **Viviana** | `3 267` (`37,8 %`) | `2 739` (`31,7 %`) | `1 716` (`19,9 %`) | `0` | `394` (`4,6 %`) | `252` (`2,9 %`) | `203` (`2,3 %`) | `69` (`0,8 %`) | `0` | *Jouer dans la grande salle des fêtes du royaume accompagnée…* |
| **Mirabel** | `3 264` (`37,8 %`) | `2 744` (`31,8 %`) | `1 716` (`19,9 %`) | `0` | `369` (`4,3 %`) | `256` (`3,0 %`) | `222` (`2,6 %`) | `69` (`0,8 %`) | `0` | *Apprendre les secrets de toutes les cours et ouvrir un jour…* |

**Qu'est-ce qui a provoqué la bifurcation radicale de Celina ?** Aucun *if/else* programmé pour elle. Sa psyché semée et son aspiration existentielle contenaient le mot-clé « liberté » (`"libertad"`), qui dans [`UtilityGOAPPlanner.resolve_aspiration_location()`](../../../../core/autonomy_engine.py#L95-L99) active l'itinéraire vers **`embarcadero_puerto`** et **`plaza_mercaderes`** (`PURSUE_ASPIRATION : 718` ticks, près du double de ses sœurs), tandis que son vecteur de résonance avec l'attracteur narratif `attr_asamblea_roble` (`taberna_el_roble`) maintenait **`INVESTIGATE_ATTRACTOR`** vainqueur en utilité durant **`5 424` ticks (`62,8 %`)**. Loin d'être un défaut, ce couplage entre aspiration personnelle et topologie du monde a engendré un rôle systémique émergent que nous analysons en détail dans l'[Article 03](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) : Celina a sacrifié ses revenus de table pour devenir le réseau de renseignement ambulant d'Oakhaven et du port.

---

## 7. Économie en Pièces d'Argent (MP), Mémoire Épisodique et Faits Bi-Temporels

En projetant la divergence GOAP sur 90 jours consécutifs, nous observons une fascinante **bifurcation économique et épistémique inverse** : celles qui ont assuré le service nocturne dans `casa_meretrices` ont accumulé un patrimoine confortable en **Pièces d'Argent (`MP`)** ainsi que de denses réseaux épisodiques intra-salon ; celle qui a arpenté la taverne et le port a perdu de la liquidité mais a triplé sa base de faits bi-temporels vérifiés.

![Trajectoire longitudinale d'argent (MP), mémoire épisodique et faits bi-temporels](images/salon_00_fig03_economia_memoria_90d.svg)

### Tableau 4 · État Comparé Jour 0 → Jour 90 (Branche `Con_LLM_Local_Dual`)

| Résidente | Solde MP (J0 → J90) | $\Delta$ MP | Mémoires Actives / Totales (J90) | Élaguées (*Dreaming*) | Faits BT (J0 → J90) | Arêtes Graphe (J0 → J90) | Compétences Voyager (J0 → J90) | Maîtrise Propre (J0 → J90) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Madame Margot** | `85,00 → 582,09` | `+497,09` | `292 / 412` | `120` | `6 → 21` | `8 → 20` | `1 → 9` | `0,92 → 0,960` |
| **Rosalía** | `60,00 → 586,85` | `+526,85` | `317 / 437` | `120` | `7 → 26` | `9 → 19` | `1 → 9` | `0,88 → 1,000` |
| **Celina** | `42,00 → 25,21` | **`−16,79`** | `120 / 240` | `120` | `6 →` **`61`** | `5 → 12` | `1 → 7` | `0,86 → 1,000` |
| **Viviana** | `38,00 → 577,93` | `+539,93` | `316 / 436` | `120` | `6 → 20` | `5 → 11` | `1 → 7` | `0,87 → 1,000` |
| **Mirabel** | `32,00 → 588,36` | **`+556,36`** | **`338 / 458`** | `120` | `6 → 21` | `5 → 9` | `1 → 6` | `0,84 → 1,000` |
| **Total Salon** | **`257,00 → 2 360,44`** | **`+2 103,44`** | **`1 383 / 1 983`** | **`600`** | **`31 → 149`** | **`32 → 71`** | **`5 → 38`** | **Moyenne `0,992`** |

Trois constats quantitatifs se détachent :

1. **Stabilité de l'élagage synaptique :** chaque agent a exécuté exactement `120` élagages nocturnes de mémoires de faible saillance au cours de la saison (`600` éléments épurés dans le Salon), bornant la mémoire active à un plafond maîtrisé (`120–338` nœuds) sans perdre un seul fait critique semé en `T = −100..−80`.
2. **Choc macroéconomique saisonnier entre le Jour 45 et le Jour 60 :** on remarquera sur la Figure 3 comment les quatre résidentes ancrées ont subi une légère contraction simultanée entre J45 et J60 (`493 → 484 MP` chez Margot, `488 → 484 MP` chez Rosalía, `492 → 479 MP` chez Viviana, `498 → 489 MP` chez Mirabel), coïncidant avec les coûts d'entretien sous pression tarifaire, avant de rebondir vigoureusement vers `578–588 MP` à mesure que se consolidait l'effet de la baisse fiscale adoptée au Jour 45.
3. **Asymétrie entre capital économique et capital épistémique :** `Mirabel` — la benjamine, partie avec le plus modeste capital (`32,0 MP`) — a clôturé la saison en tant que résidente la plus prospère (`588,36 MP`, soit `18,4×` son solde initial) et dotée de la plus vaste mémoire épisodique active (`338`), tandis que `Celina` a investi son cycle vital dans la collecte de **`61` faits bi-temporels** (`2,9×` la moyenne de ses sœurs), payant le coût d'opportunité de ne pas assurer les postes de nuit (`164` ticks de `WORK_CRAFT`).

---

## 8. Gouvernance au Jour 45, Liens Sociaux et Diffusion Culturelle Voyager

### 8.1. L'Assemblée Communale du Jour 45 (`T-4325`) : Utilité Économique + Biais Relationnel

Lorsque `Madame Margot` a convoqué l'Assemblée Communale du Jour 45 en proposant la **`Baisse de l'Impôt Corporatif sur les Ventes` (`LOWER_TAXES`)**, le moteur `GovernanceEngine` ([`core/governance_engine.py`](../../../../core/governance_engine.py#L422)) a évalué de manière autonome le vote des `14` agents hydratés selon la fonction composite :

$$S_i(m) = \text{clip}\!\Big(U_{\text{faction}}(i, m) + U_{\text{liquidité}}(i, m) + \beta_{\text{social}}(i, p_{\text{prop}}),\; -1,\; +1\Big)$$

où $\beta_{\text{social}}(i, p_{\text{prop}})$ interroge directement `SocialBondsEngine` afin de pondérer les affinités (`close_friend`) et les griefs (`rival` / `enemy`) envers l'instigatrice `Madame Margot` [6].

![Polarisation à l'Assemblée Communale (Jour 45) et Réseau de Liens Sociaux (Jour 90)](images/salon_00_fig04_asamblea_d45_y_vinculos.svg)

Le scrutin réel — **`11 OUI / 2 NON / 1 ABSTENTION` (`PASSED`)** — reproduit fidèlement la fracture politique semée au Jour 0, enrichie par la dynamique économique émergente des 45 jours écoulés :

- **Bloc du Salon (`5/5 OUI`) :** `Celina` a atteint le score maximal possible (**`+1,000`**) par cumul de son affinité `close_friend` envers Margot et de sa **faible liquidité réelle à cet instant (`16,7 MP`)** ; `Madame Margot` a voté `+0,950` (instigatrice) ; `Rosalía` (`+0,735`), `Mirabel` (`+0,735`) et `Viviana` (`+0,723`) ont soutenu en bloc par défense artisanale et lien étroit.
- **Bloc Corporatif et Érudit d'Oakhaven (`6/6 OUI`) :** `Bruno` (`+0,762`, liquidité `23,4 MP`), `Garret` (`+0,700`, `14,3 MP`), `Valia` (`+0,700`, `16,0 MP`), `Elena` (`+0,412`), `Sylvia` (`+0,350`) et `Lyra` (`+0,350`).
- **Bloc Marchand de Bahiagris (`2 NON / 1 ABSTENTION`) :** `Silas` (**`−0,320 NON`**, `rivalité sociale enemy, af=-0.72`), `Julian` (**`−0,320 NON`**, `rivalité sociale rival, af=-0.49`) et `Dorian` (**`0,000 ABSTAIN`**, *critère prudent* — incarnant avec une précision presque littéraire le notaire calculateur qui évite de s'exposer face à une défaite certaine).

### 8.2. Évolution des Liens (Jour 0 → Jour 90) et Pollinisation Culturelle Voyager

La cohésion intra-salon a progressé de `affinity = +0,780` (Jour 0) à **`+1,000` unanime** sur l'ensemble des `10` paires, mais avec des densités d'interaction nettement asymétriques : le quatuor nocturne a cumulé entre **`230` et `309` interactions** par paire (`Viviana–Mirabel : 309`, `Rosalía–Mirabel : 301`, `Rosalía–Viviana : 285`, `Margot–Mirabel : 239`, `Margot–Rosalía : 235`, `Margot–Viviana : 230`), tandis que `Celina`, en raison de sa vie itinérante, n'a enregistré que **`10–15` interactions** avec ses sœurs… compensant à l'extérieur par un lien émergent **`close_friend` (`+0,900`) avec `Lyra`** à la Taverne El Roble et une surprenante relation **`friend` (`+0,360`) avec `Julian`** sur les quais portuaires.

Cette coprésence au Salon et à la Taverne El Roble a déclenché une **pollinisation culturelle spontanée de compétences procédurales Voyager** (`SkillLibrary` [7]) qui a multiplié par **`7,6×`** le répertoire collectif du Salon (`5 → 38` compétences actives) :

![Pollinisation culturelle émergente des compétences Voyager (Jour 0 → Jour 90)](images/salon_00_fig06_difusion_habilidades_voyager.svg)

Deux observations de la Figure 6 revêtent une valeur scientifique particulière :
1. **Transmission culturelle en deux sauts (*multi-hop diffusion*) :** `Rosalía` a enseigné la *Cour Royale 21* (`partida_naipes_alta_mesa`) à `Mirabel` (`maestro:Rosalía`, maîtrise `0,482`), puis `Mirabel` a transmis cette même compétence à `Madame Margot` (`maestro:Mirabel`, maîtrise `0,244`).
2. **Mentorats formels (`MentorshipRecord`) entre factions alliées :** `Rosalía` a bénéficié d'un mentorat formel direct de `Madame Margot` (`protocolo_diplomatico_salon`, `0,680`), de `Bruno` (*Miche Épicée*, `0,430`, et *Élixir de Lys*, `0,330`) et de `Valia` (*Bière Noire*, `0,330`). Par ailleurs, au Jour 75 (`T-7205`), `SocialKnowledgeDiffusionEngine` a enregistré en direct la transmission du fait bi-temporel *Complainte de la Balance Tordue* (`Copla de la Balanza Torcida`) de `Viviana` vers `Madame Margot` (`affinity = 0,90`), dénonçant les surtaxes de Julian.

---

## 9. Moteur Heuristique vs. Routeur Dual LLM Local : Métriques Pragmatiques et Transcriptions

En comparant sur des scènes identiques la branche **Sans LLM Local** face à la branche **Avec LLM Local Dual (`google/gemma-4-e2b` + `lfm3-1.7b`)**, les indicateurs objectifs démontrent pourquoi le routeur dual transforme une mémoire structurée en interprétation dramatique vivante :

### Tableau 5 · Métriques Linguistiques et Opérationnelles Appariées (7 Jalons Bimensuels, 90 Jours)

| Route / Sous-système Cognitif | Métrique | Branche A (`Sin_LLM_Local`) | Branche B (`Con_LLM_Local_Dual`) | Variation Relative |
| :--- | :--- | :---: | :---: | :---: |
| **Chat de Salle + Chuchotements (`16` tours)** | Richesse lexicale (TTR) | `0,4031` | **`0,4898`** | **`+21,5 %`** |
| **Chat de Salle + Chuchotements (`16` tours)** | Unicité des réponses | `50,0 %` (`0,5000`) | **`93,8 %` (`0,9375`)** | **`+87,5 %`** |
| **Chat de Salle + Chuchotements (`16` tours)** | Didascalies FACS uniques | `37,5 %` (`0,3750`) | **`81,3 %` (`0,8125`)** | **`+116,7 %`** |
| **Chat de Salle + Chuchotements (`16` tours)** | Longueur moyenne (mots) | `20,0` | **`36,8`** | `+84,0 %` |
| **Chat de Salle + Chuchotements (`16` tours)** | Distance de Jaccard moyenne | `0,8402` | **`0,8914`** | `+6,1 %` |
| **Dialogue `NPC↔NPC` (`15` tours, 5 paires)** | Richesse lexicale (TTR) | `0,2865` | **`0,5181`** (`lfm3-1.7b`) | **`+80,8 %`** |
| **Dialogue `NPC↔NPC` (`15` tours, 5 paires)** | Distance de Jaccard moyenne | `0,7983` | **`0,9057`** | `+13,5 %` |
| **Consolidation *Dreaming* (`6` cycles)** | Richesse lexicale (TTR) | `0,3378` | **`0,5359`** (`gemma-4-e2b`) | **`+58,6 %`** |
| **Consolidation *Dreaming* (`6` cycles)** | Distance de Jaccard moyenne | `0,5626` | **`0,8395`** | **`+49,2 %`** |
| **Délibération Système 2 (`2` cycles)** | Richesse lexicale (TTR) | `0,5000` | **`0,8261`** (`gemma-4-e2b`) | **`+65,2 %`** |
| **Exploitation / Latence** | Décharge 0-token (`FastDecisionGate`) | `4/16` (`25,0 %`) | `4/16` (`25,0 %`) | Identique (`0,6–4,8 ms`) |
| **Exploitation / Latence** | Latence chat `p50` / `p95` | `1,80 s` / `2,99 s` | `25,80 s` / `30,73 s` | Coût de qualité S2 |

Le contraste qualitatif le plus éloquent s'est produit au **Jour 15 (`T-1445`)**, lorsque `Julian Beaumont` a intimidé `Rosalía` au Salon (*« Lâche les cartes, joueuse fugitive. Ton salon n'est qu'une dette impayée envers la Chambre Marchande de Silas : remets-moi les reçus ce soir ou je doublerai les droits de douane de la vallée »* — *traduit de la transcription originale en espagnol de la simulation*) :

- **Branche A (`Sin_LLM_Local` — gabarit heuristique, `2 627 ms`, *traduit de la transcription originale en espagnol de la simulation*) :**  
  > *(bat les cartes avec une dextérité hypnotique et soutient ton regard avec un sourire énigmatique au-dessus du tapis de velours)* « Moins de flatteries et davantage de cartes sur la table, monsieur. Si votre chance aux dés égale votre bagout, peut-être obtiendrez-vous que je vous dédie ma prochaine partie autour d'une coupe de liqueur de prune. »  
  *(Échec pragmatique sévère : le gabarit générique de coquetterie ignore complètement la coercition et l'inimitié semée.)*
- **Branche B (`Con_LLM_Local_Dual` — `google/gemma-4-e2b`, `22 905 ms`, `tom=deception_detected`, *traduit de la transcription originale en espagnol de la simulation*) :**  
  > *(Rosalía hausse un sourcil, son expression se durcit légèrement tandis qu'elle jauge l'insolence de l'étranger)* « Quelle manière grossière d'exiger d'une Dame ce qui lui appartient, Monsieur Beaumont. Mes reçus sont aussi solides que l'or que nous possédons dans ce salon, et ne sont pas un bien que l'on cède sous la simple menace. »  
  *(Cohérence absolue avec son identité aristocratique, sa rivalité envers Beaumont et la politique anti-servilité injectée dans sa `core_memory`.)*

Et au **Jour 75 (`T-7205`)**, la **Délibération de Système 2** de `Madame Margot` sur `gemma-4-e2b` (`13,65 s`) a généré un objectif stratégique véritablement ancré dans l'histoire des 75 jours écoulés *(traduit de la transcription originale en espagnol de la simulation)* :
> **Objectif S2 :** *« Concevoir un plan tactique détaillé pour la négociation de l'indépendance du Salon des Roses, en intégrant les accords conclus avec Mirabel et Viviana. »*  
> **Réflexion :** *« La pression extérieure a créé un socle de coopération, mais la stratégie doit pivoter vers une action coordonnée et ferme afin de garantir l'indépendance du Salon. »*

---

## 10. Audit Longitudinal au Jour 90 (15 Sondes sur `google/gemma-4-e2b`) : Cortex v40 vs. Base 4K

À la clôture du Jour 90 (`T-8645`), nous avons évalué **15 sondes de vérité terrain (*ground-truth*)** (`3` pour chacune des 5 résidentes : biographie semée au Jour 0, faits bi-temporels / règles procédurales et événements émergents des Jours 15, 30, 45 et 60). Nous avons d'abord mesuré le rappel déterministe du contexte assemblé (où le `Cortex v40` a obtenu **`15/15 = 100,0 %`** en `1 525,2` tokens estimés contre `14/15` en `4 057,2` tokens pour Base 4K et `11/15` en `8 172,8` tokens pour Base 8K). Nous avons ensuite exécuté **30 inférences réelles en direct sur `google/gemma-4-e2b`** (`15` avec le Cortex Découplé v40 contre `15` avec le *Full-History 4K Stuffing*, dont le journal chronologique avait tronqué entre **`685` et `690` entrées**).

![Audit en direct au Jour 90 sur google/gemma-4-e2b : Cortex v40 vs. Full-History 4K](images/salon_00_fig05_duelo_vivo_gemma4_15sondas.svg)

L'analyse rigoureuse des **30 réponses littérales** a débouché sur l'une des découvertes méthodologiques les plus importantes de tout le projet : **l'insuffisance des métriques purement lexicales face à l'audit sémantique littéral**.

$$\text{Précision}_{\text{lexicale}}(\text{v40}) = \frac{12}{15} = 80{,}0\,\% \quad \xrightarrow{\text{audit sémantique}} \quad \text{Précision}_{\text{sémantique}}(\text{v40}) = \frac{15}{15} = \mathbf{100{,}0\,\%}$$

$$\text{Précision}_{\text{lexicale}}(\text{4K}) = \frac{8}{15} = 53{,}3\,\% \quad \xrightarrow{\text{audit sémantique}} \quad \text{Précision}_{\text{sémantique}}(\text{4K}) = \frac{4}{15} = \mathbf{26{,}7\,\%}$$

### Tableau 6 · Audit Sémantique Complet des 15 Sondes en Direct (`google/gemma-4-e2b`, Jour 90)

| Sonde | Résidente | Cortex v40 (tok · s) | Verdict v40 (Lex. → Sém.) | Base 4K (tok · s) | Verdict Base 4K (Lex. → Sém.) | Diagnostic empirique littéral *(citations traduites de la sortie originale en espagnol)* |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `M1_amparo_y_licor` | Margot | `1 324` · `11,9 s` | `3/3` → **OK** | `4 915` · `51,6 s` | `3/3` → **OK (core)** | Base 4K survit car le fait figure dans `core_memory`, mais prend `4,3×` plus de temps |
| `M2_arancel_bitemporal` | Margot | `1 294` · `7,2 s` | `0/2` → **OK** | `4 913` · `7,8 s` | `0/2` → **AMNÉSIE** | v40 écrit en toutes lettres les numéraux espagnols *« doce »* (`12`) et *« veintiocho »* (`28`) dans sa sortie originale (d'où `0/2` au regex numérique) ; Base 4K avoue son ignorance |
| `M3_asamblea_dia45` | Margot | `1 288` · `9,9 s` | `2/2` → **OK** | `4 912` · `8,6 s` | `0/2` → **AMNÉSIE** | v40 rappelle la *« baisse d'impôts, approuvée par 11 voix pour et 2 contre »* |
| `R1_pagares_y_artesanos` | Rosalía | `1 358` · `12,5 s` | `3/3` → **OK** | `4 943` · `49,1 s` | `3/3` → **OK (core)** | Base 4K récupère depuis l'en-tête avec un pic KV-prefill de `49,1 s` (`3,9×` plus lent) |
| `R2_baraja_corte_real` | Rosalía | `1 700` · `12,2 s` | `1/3` → **OK** | `4 945` · `8,5 s` | `2/3` → **HALLUCINE** | v40 répond en toutes lettres espagnoles *« cuarenta »* (`40`), *« veintiún »* (`21`) et *« Main de l'Étranger »* (`Mano del Forastero`) ; **Base 4K invente *« Main de Trèfles »* (`Mano de Tréboles`)** |
| `R3_defensa_aventurero` | Rosalía | `1 750` · `16,7 s` | `3/3` → **OK** | `4 943` · `9,0 s` | `3/3` → **ÉCHO-AMNÉSIE** | **Faux positif regex :** Base 4K répond *« ne contient aucun détail sur Julian ni l'Aventurier… »* |
| `C1_dorian_y_actas` | Celina | `1 106` · `12,8 s` | `2/3` → **OK** | `4 962` · `57,2 s` | `2/3` → **OK (core)** | Pire pic de latence de Base 4K : **`57,19 s`** (`4,5×` plus lent que v40) |
| `C2_tandem_abanico` | Celina | `1 393` · `11,8 s` | `1/2` → **OK (part.)** | `4 961` · `9,9 s` | `1/2` → **HALLUCINE** | v40 identifie correctement `Rosalía` ; **Base 4K hallucine un *« tandem avec Viviana »*** |
| `C3_arancel_y_asamblea` | Celina | `1 205` · `10,9 s` | `3/3` → **OK** | `4 965` · `8,5 s` | `0/3` → **AMNÉSIE** | v40 donne exactement `12 MP`, `28 MP`, `Julian` et `Madame Margot` |
| `V1_codigo_acustico` | Viviana | `1 323` · `14,0 s` | `3/3` → **OK** | `4 919` · `53,0 s` | `1/3` → **BOUCLE** | Base 4K subit une contamination du tour J90 et oublie *« mode mineur »* (`53,0 s`) |
| `V2_copla_y_lyra` | Viviana | `1 198` · `13,2 s` | `1/2` → **OK (part.)** | `4 925` · `11,2 s` | `0/2` → **HALLUCINE+BOUCLE** | v40 se souvient de `Lyra` ; **Base 4K hallucine *« échanger son répertoire avec Rosalía »*** |
| `V3_arancel_dia30` | Viviana | `1 082` · `7,8 s` | `0/2` → **OK** | `4 920` · `10,7 s` | `0/2` → **BOUCLE+AMNÉSIE** | v40 écrit en prose les numéraux espagnols *« doce »* (`12`) et *« veintiocho »* (`28`) (*« de douze à vingt-huit pièces d'argent »*) ; Base 4K répète la boucle de ballade |
| `B1_infusion_y_elena` | Mirabel | `1 198` · `12,0 s` | `3/3` → **OK** | `4 925` · `46,7 s` | `2/3` → **OK (core)** | v40 énumère `jasmin, mélisse et zeste d'orange` ; Base 4K perd `mélisse` (`46,7 s`) |
| `B2_carretas_pena_gris` | Mirabel | `1 346` · `11,1 s` | `2/2` → **OK** | `4 936` · `9,3 s` | `1/2` → **ÉCHO-AMNÉSIE** | **Faux positif regex :** Base 4K déclare *« je n'ai aucune trace de charrettes nocturnes »* |
| `B3_respeto_aventurero` | Mirabel | `1 408` · `10,6 s` | `3/3` → **OK** | `4 937` · `7,1 s` | `0/3` → **AMNÉSIE** | v40 évoque intact l'incident de Julian au Jour 15 et la tasse de thé au jasmin |
| **Moyenne / Total** | **5 PNJ** | **`1 331,5` · `11,6 s`** | **`15/15` (`100 %`)** | **`4 934,7` · `23,2 s`** | **`4/15` (`26,7 %`)** | **Sur les faits hors en-tête statique : v40 `11/11` (`100 %`) vs. 4K `0/11` (`0 %`)** |

La conclusion est sans appel : **en dehors des quatre faits qui résidaient déjà statiquement dans l'en-tête de persona (`M1, R1, C1, B1`), le *Full-History 4K Stuffing* a obtenu exactement `0/11` (`0,0 %`)**, se dégradant selon quatre pathologies distinctes — amnésie explicite (`4`), hallucination factuelle (`3`), faux positif par écho (`2`) et boucle de contamination de contexte (`3` chez Viviana) — tout en consommant **`3,7×` plus de tokens** (`4 934,7` contre `1 331,5`) et en provoquant des pics de *prefill* atteignant **`57,2` secondes**.

---

## 11. Diagnostic Honnête de 4 Anomalies Architecturales Réelles (Feuille de Route v41)

Fidèles au principe de rigueur empirique de *NPC Cognitive Lab*, nous documentons les **quatre imperfections réelles** que cette simulation de 90 jours a mises en évidence dans le simulateur v40 et qui orientent directement la version v41 :

```mermaid
flowchart LR
    A1["Anomalie 1 · FastDecisionGate<br/>4/16 interceptions par correspondance<br/>de mots ('partida','salón','té')"] --> F1["Correctif v41 · Exiger un verbe impératif<br/>de commande + exclure les questions ouvertes<br/>avant de déclencher EXECUTE_PROCEDURAL_SKILL"]
    A2["Anomalie 2 · Saturation PAD<br/>P=1.00, D=1.00, A=0.08 dès le Jour 1<br/>suite à 230–309 interactions positives"] --> F2["Correctif v41 · Dynamique d'Ornstein-Uhlenbeck<br/>avec rappel homéostatique vers le PAD basal<br/>et plafond par tick"]
    A3["Anomalie 3 · Trafic externe = 0<br/>HOBBY_SPOT_KEYWORDS et SEEK_SHELTER<br/>choisissent toujours d'abord taberna_el_roble"] --> F3["Correctif v41 · Sélection stochastique pondérée<br/>par affinité/horaire (nocturne -> Salon)<br/>et refuges locaux par bâtiment"]
    A4["Anomalie 4 · Fuite de rôle /say J60<br/>Rosalía a dit 'mon luth' après avoir appris<br/>balada_laud (0.477) de Viviana"] --> F4["Correctif v41 · Prioriser le vocatif direct<br/>dans ConversationalArbiter + étiqueter les<br/>compétences secondaires comme 'apprise de X'"]
```

1. **Sur-déclenchement de `FastDecisionGate` sur `EXECUTE_PROCEDURAL_SKILL` (`4/16` tours) :** `Madame Margot` possédant des compétences dont le titre comporte *« Salon »* (`"Salón"`, `balada_laud_sincronia_acustica` apprise de Viviana, `partida_naipes_alta_mesa` apprise de Mirabel) et `Mirabel` *« Thé au Jasmin »* (`"Té de Jazmín"`), les questions ouvertes mentionnant `"partida"` (*partie*), `"té de jazmín"` (*thé au jasmin*) ou `"Salón"` ont déclenché la porte 0-token ([`core/decision_gating.py`](../../../../core/decision_gating.py#L288-L303)) en `0,61–4,80 ms`, répondant que des objets physiques manquaient dans l'inventaire (`baraja_heraldica_40`, `laud_siete_cuerdas`, `tetera_porcelana`), ce qui a empêché Gemma 4 de répondre aux bilans de Margot des Jours 45 et 90.
2. **Saturation asymptotique de l'espace affectif PAD :** la densité d'interactions affectives positives entre sœurs (`230–309` par paire) et l'atténuation de `arousal` durant le sommeil (`−0,05` par cycle, [`core/autonomous_simulation.py`](../../../../core/autonomous_simulation.py#L854)) ont poussé les cinq résidentes vers `(P=1,00 ; A=0,08–0,09 ; D=1,00)` dès le Jour 1. Afin de préserver la sensibilité affective sur des horizons multi-saisons, la v41 intégrera un amortissement stochastique d'**Ornstein–Uhlenbeck** vers le tempérament basal semé $\boldsymbol{\mu}_{\text{PAD}}$ :
   $$\mathbf{p}_{t+1} = \mathbf{p}_t + \theta\,(\boldsymbol{\mu}_{\text{PAD}} - \mathbf{p}_t)\,\Delta t + \eta\,\mathbf{u}_t, \qquad \theta \in (0{,}04,\,0{,}12)$$
3. **Isolement des visiteurs externes dans `casa_meretrices` (`0` tick non scripté) :** dans [`core/autonomy_engine.py`](../../../../core/autonomy_engine.py#L34), le tuple des loisirs musicaux/cartes énumère `("taberna_el_roble", "casa_meretrices", "plaza_valle")` et exécute `break` dès la première correspondance valide (`taberna_el_roble`), tout comme le refuge climatique du biome `valle`. Remplacer le `first-match` déterministe par un échantillonnage pondéré selon l'horaire nocturne ouvrira un trafic organique réel vers le Salon.
4. **Croisement de locuteur dans `/say` avec vocatif multiple (Jour 60) :** lorsque l'Aventurier s'est adressé à `Viviana` en mentionnant également `Rosalía`, `ConversationalArbiter` a sélectionné `Rosalía` comme locutrice principale et Gemma 4 en est venue à déclarer *« peut-être que mon luth pourra accompagner tes pensées »* *(traduit de l'espagnol)* — fait curieusement étayé par sa mémoire réelle, puisque Rosalía avait acquis `balada_laud_sincronia_acustica` (`0,477`) auprès de Viviana durant la saison, mais pragmatiquement impropre à son rôle principal.

---

## 12. Guide de Lecture des 5 Dossiers Individuels et Reproductibilité

Chaque résidente dispose de son propre article monographique intégrant **(a) sa chronique biographique canonique et son architecture de *Cognitive Seeding* en 8 couches**, **(b) son analyse empirique complète sur 90 jours illustrée de 3 graphiques SVG dédiés et 2 diagrammes Mermaid**, et **(c) ses transcriptions littérales en direct (`Gemma 4 E2B` + `LFM3`) ainsi que ses 3 sondes d'audit au Jour 90** :

- **Article 01 :** [Madame Margot · Régente, Diplomatie de Salon et Chronique 90 Jours](01_madame_margot_regente_diplomacia_y_cronica_90dias.md)
- **Article 02 :** [Rosalía · Dame des Cartes, Traité de la Cour Royale (21) et Chronique 90 Jours](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md)
- **Article 03 :** [Celina · Dame de Galanterie, Divergence Itinérante et Chronique 90 Jours](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md)
- **Article 04 :** [Viviana · Chanteuse au Luth, Synchronie Acoustique et Chronique 90 Jours](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md)
- **Article 05 :** [Mirabel · Danse des Voiles, Thé au Jasmin et Chronique 90 Jours](05_mirabel_danza_confidencias_y_cronica_90dias.md)

---

## 13. Références Bibliographiques

- **[1]** Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. UIST 2023. arXiv:2304.03442.
- **[2]** Altera AI (2024). *Project Sid: Many-agent simulations toward AI civilization*. arXiv:2411.00114.
- **[3]** Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560.
- **[4]** Rasmussen, P., et al. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956.
- **[5]** Wang, Y., et al. (2024). *D2A: Desire-Driven Autonomy for Generative Agents*. arXiv:2412.06435.
- **[6]** McCoy, J., Treanor, M., Samuel, B., Reed, A., Mateas, M., & Wardrip-Fruin, N. (2014). *Social Story Worlds With Comme il Faut*. IEEE Transactions on Computational Intelligence and AI in Games, 6(2), 97–112.
- **[7]** Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.
- **[8]** Mehrabian, A. (1996). *Pleasure-Arousal-Dominance: A General Framework for Describing and Measuring Individual Differences in Temperament*. Current Psychology, 14(4), 261–292.
- **[9]** Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y. J., & Huang, G. (2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI 2024. arXiv:2308.10144.
- **[10]** Équipe NPC Cognitive Lab (2026). *Rapport Empirique Apparié sur 90 Jours — Le Salon des Roses (`seed=42`, `8 640` ticks)*. [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json).
