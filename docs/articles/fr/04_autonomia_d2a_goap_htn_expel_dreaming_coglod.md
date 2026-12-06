# Article 04 — Autonomie Guidée par les Désirs (`D2A`), Planification `Utility GOAP` + `HTN`, Apprentissage Expérientiel (`ExpeL`/`Reflexion`), Consolidation Nocturne (`Dreaming`) et Scalabilité `CogLOD` à 205 PNJ

> ⬅️ [Retour au README principal](../../../README.fr.md) · 📚 [Index de la Série](README.md) · ◀️ [Article 03 : FastDecisionGate, Système 1/2 et Routeur Dual LLM](03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · ▶️ [Article 05 : Société Émergente, Gouvernance, Parenté 3G, Secrets ToM et Justice](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md)  
> 🌐 **Langue / Language:** [🇪🇸 Español](../04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · [🇬🇧 English](../en/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../de/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md)
>
> **Série :** NPC Cognitive Lab — Documentation Scientifique Intégrale (Article 04 sur 06)  
> **Modules audités :** [`core/homeostasis.py`](../../../core/homeostasis.py), [`core/autonomy_engine.py`](../../../core/autonomy_engine.py), [`core/psyche.py`](../../../core/psyche.py), [`core/emotions.py`](../../../core/emotions.py), [`core/planner.py`](../../../core/planner.py), [`core/experiential_learning.py`](../../../core/experiential_learning.py), [`core/narrative_attractors.py`](../../../core/narrative_attractors.py), [`core/world_books.py`](../../../core/world_books.py), [`memory/knowledge_ingestion.py`](../../../memory/knowledge_ingestion.py), [`memory/skill_library.py`](../../../memory/skill_library.py), [`core/emergent_economy.py`](../../../core/emergent_economy.py), [`memory/dreaming.py`](../../../memory/dreaming.py), [`core/cog_lod.py`](../../../core/cog_lod.py), [`core/autonomous_simulation.py`](../../../core/autonomous_simulation.py)  
> **Preuves empiriques reproductibles :** Benchmarks `#5–#14` + `HTN_Curriculum_Adaptation` : **`11/11` PASS (`100 %`)** · Simulation circadienne `72 h` (`288` ticks) · Boucle étude→marché→maîtrise `12` jours · Consolidation *Dreaming* `30` jours (`2 880` ticks) · Profilage `CogLOD` + Mémoïsation (`205` PNJ, `480` ticks, **`19,54×`**) · Suite `pytest` : **`67/67` PASS**

![Couverture éditoriale : Astrolabe d'Autonomie Guidée par les Désirs D2A, anneaux topographiques CogLOD Tiers 1–3 et ondes synaptiques de consolidation nocturne Dreaming](../images/art04_portada_autonomia_d2a_coglod.png)

---

## Résumé (*Abstract*)

Une mémoire persistente fiable (**Article 02**) et une porte conversationnelle sous-milliseconde (**Article 03**) résolvent la manière dont un personnage non-joueur (PNJ) se souvient et répond au joueur, mais elles ne répondent pas à la question fondamentale des mondes vivants : **que font les `205` habitants d'une région lorsque le joueur ne leur parle pas ?** Les solutions classiques de l'industrie recourent à des emplois du temps statiques (*if-else* selon l'heure de la journée) qui brisent la suspension d'incrédulité dès qu'une tempête survient ou que le marché évolue ; à l'inverse, les architectures génératives pures fondées sur des Grands Modèles de Langage (LLM) qui sollicitent le modèle pour décider de chaque action périodique s'effondrent sur le plan computationnel dès que l'on dépasse une vingtaine d'agents.

Ce quatrième article présente, formalise mathématiquement et évalue empiriquement la **Boucle Fermée d'Autonomie Intrinsèque** de **NPC Cognitive Lab (Aethelgard v40)**, qui unifie six sous-systèmes au sein d'un cycle couplé sans invoquer le LLM à chaque tick de simulation : (1) un moteur d'**Homéostasie Artificielle à 9 pulsions** inspiré de *Desire-Driven Autonomy (D2A)* et de *Humanoid Agents* (`HomeostaticDrive`), accompagné d'une **psyché profonde non clonée** (`PsycheProfile`, 7 archétypes phobiques différenciés par métier/biome), d'un espace affectif tridimensionnel **PAD** (*Pleasure–Arousal–Dominance*) et de **Champs de Potentiel Narratif** (`NarrativeFieldManager`) ; (2) un planificateur d'utilité compétitive **`UtilityGOAPPlanner`** évaluant **9 objectifs simultanés** avec amortissement climatique/fatigue, aversion phobique continue (`−0,45 · intensité`) et modulation par règles expérientielles ; (3) un **Planificateur Hiérarchique de Tâches (`HTN`) et Auto-Curriculum de type *Voyager*** (`AutoCurriculum`) doté d'une injection réflexive de sous-tâches correctives (`corr_*`) et d'un *cooldown* anti-boucle de `480` ticks (`5` jours) ; (4) un moteur d'**apprentissage expérientiel non paramétrique (`ExpeL` + `Reflexion`)** qui distille des règles actionnables dans le magasin bi-temporel, déclenche une faim épistémique en cas d'échec et élève sélectivement la maîtrise à des jalons espacés `(2, 5, 10, 20)` ; (5) une **boucle fermée épistémique–économique** dans laquelle l'agent décide d'étudier de façon autonome un traité physique (`WORLD_TREATISES`), l'assimile dans **4 couches de mémoire**, enregistre un nouveau bien artisanal dans `CityResourceMarket` et produit des lots selon la demande réelle ; et (6) le moteur de **consolidation synaptique au repos (`SleepTimeDreamingEngine`)** conjointement avec la stratification **`CognitiveLODManager` (Tiers 1–3)** et un cache de **mémoïsation sans perte** (`_unhydrated_decision_cache`).

Notre évaluation empirique exhaustive en direct sur Aethelgard v40 démontre que : (a) l'ensemble des **11 benchmarks** d'autonomie, de sommeil et de scalabilité obtiennent **`11/11` PASS (`100 %`)**, incluant `5/5` (`100 %`) de récupération HTN face aux obstacles ; (b) lors d'une simulation continue de `72` heures (`288` ticks), `Valia` (diurne) active organiquement **les 9 objectifs compétitifs** tandis que `Belisario` (patrouille nocturne) opère en phase circadienne inversée (`8/9` objectifs) et tous deux priorisent `SEEK_SHELTER` sous tempête ; (c) la pénalité phobique induit des **inversions causales vérifiables d'objectif et de destination** (`Garret` chute de `0,819` à `0,468` dans la mine et dévie vers son loisir ; `Bruno` chute de `0,822` à `0,498` au volcan et fuit vers le sanctuaire botanique) ; (d) dans la boucle étude→marché sur `12` jours, `Tressa` fait progresser sa maîtrise pratiquée de `0,300 → 1,000` et son capital de `25,0 → 194,32 MP` (`7,77×`), tandis qu'une compétence témoin sans demande demeure **figée à `0,415`** pendant `11` nuits consécutives, prouvant l'efficacité de la garde anti-inflation ; (e) sur `30` jours (`2 880` ticks, `27` cycles de sommeil), `SleepTimeDreamingEngine` élimine **`1 082` souvenirs de bruit** (`868` dédupliqués + `214` élagués), maintient l'archive inactive strictement bornée au plafond **`120`** et conserve le repère biographique du Jour 1 dans le **Top-3 RRF sur `7/7` points de contrôle (`100 %`)** avec `14,98 MB` d'empreinte RAM mesurée par `tracemalloc` ; et (f) `CogLOD` combiné à la mémoïsation sans perte (**`78,43 %`** de taux de succès sur `58 216` appels non hydratés) abaisse le coût par tick pour les `205` PNJ de **`146,64 ms/tick`** (simulation plate Tier 1) à **`7,51 ms/tick`**, réalisant une accélération réelle de **`19,54×`** sur processeur grand public.

**Mots-clés :** *Desire-Driven Autonomy (D2A), Utility GOAP, Planification Hiérarchique HTN, Auto-Curriculum Voyager, ExpeL, Reflexion, Sleep-Time Compute (Dreaming), Courbe d'Ebbinghaus, Modèle PAD, Phobies Causales, Cognitive Level of Detail (CogLOD), Mémoïsation Sans Perte.*

---

## 1. Introduction : Au-Delà des Horaires Fixes et des Agents Passifs

Les recherches récentes sur les agents génératifs ont montré que les LLM peuvent produire des interactions sociales riches au sein de petits périmètres expérimentaux : *Generative Agents* a simulé `25` habitants dans Smallville [3], *Humanoid Agents* a intégré des besoins physiologiques de base et une proximité relationnelle [2], *Concordia* a proposé de médiatiser les actions par un *Game Master* physico-social [8], *D2A (Desire-Driven Autonomy)* a formulé une planification guidée par les désirs fondée sur la théorie des besoins humains [1], et des travaux à plus grande échelle tels que *Project Sid* [9] et *AgentSociety* [10] ont exploré des centaines d'agents en direction de dynamiques économiques et civiques.

Cependant, la cartographie systématique de Mian et al. (2026) portant sur `377` publications de PNJ basés sur des LLM [13], conjointement avec le *survey* de Gallotta et al. [14] et les travaux temps réel sur matériel local de *GARP* [11] et de *Lyfe Agents* [12], mettent en évidence une **fracture structurelle** séparant les démonstrations académiques des mondes persistants de production :

1. **Paralysie du script rigide (*Static Scheduling*) :** dans les jeux vidéo traditionnels, les PNJ exécutent des tables horaires figées (`08:00 → atelier`, `13:00 → taverne`, `22:00 → lit`). Si un blizzard bloque le col de montagne, si la farine vient à manquer au marché ou si l'artisan apprend une nouvelle recette à l'Académie, l'emploi du temps statique demeure aveugle. Les personnages ressemblent à des automates en boucle et ne manifestent jamais d'agentivité authentique.
2. **Infaisabilité computationnelle du *LLM-per-tick* :** à l'extrême opposé, invoquer un LLM local à chaque tick de simulation pour décider où marcher ou quelle tâche entreprendre est mathématiquement impraticable pour une région de `205` habitants. Même avec un modèle rapide de `1,7B` à `~2,5 s` par décision (mesuré empiriquement dans l'Article 03), évaluer un unique tick pour `205` agents exigerait **`512` secondes (~`8,5` minutes en temps réel pour 15 minutes simulées)**, et une journée complète de `96` ticks consommerait **`13,6` heures** de calcul continu sans la moindre conversation avec le joueur.
3. **Absence d'apprentissage continu et de consolidation :** les agents qui ne consolident ni n'élaguent leur mémoire subissent une dégradation en $O(N^2)$ au fil des semaines simulées [16, 18, 25], et ceux dépourvus de boucles non paramétriques de type *ExpeL* [5] ou *Reflexion* [6] répètent nuit après nuit les mêmes erreurs (comme s'aventurer dans des tempêtes ou tomber à court d'intrants) parce que les poids du réseau neuronal demeurent figés.

Aethelgard v40 résout cette triade en s'appuyant sur l'architecture cognitive duale Système 1 / Système 2 de Kahneman [33], la taxonomie cognitive de *CoALA* [7], la séparation opérationnelle de *Hindsight Models* [23] et le principe de découplage de *SuperLocalMemory 4.0* [15], *MemoryLayer* [34] et *MemoryLake* [24] : **la prise de décision autonome, la planification hiérarchique, l'homéostasie, l'évitement phobique, l'élagage synaptique et l'économie d'arrière-plan s'exécutent comme un moteur symbolique-mathématique déterministe et auditable en quelques millisecondes, en réservant le Routeur Dual LLM uniquement à l'enrichissement linguistique sélectif en Tier 1 (`Dreaming`, `ExpeL`, dialogue émergent et conversation avec le joueur)**.

La **Figure 1** présente l'architecture intégrée des six phases composant cette boucle fermée d'autonomie intrinsèque.

![Boucle Fermée d'Autonomie Intrinsèque D2A, Utility GOAP, HTN, ExpeL, Dreaming et CogLOD](images/art04_fig01_arquitectura_autonomia_d2a_goap_htn.svg)

*Figure 1. Architecture en six phases de la boucle fermée d'autonomie dans Aethelgard v40. Chaque tick de simulation (`15` min simulées, `96` ticks/jour) traverse l'homéostasie D2A et la psyché, l'évaluateur `UtilityGOAPPlanner` à 9 objectifs, l'exécution physique/HTN avec routage climatique BFS, l'apprentissage non paramétrique `ExpeL`/`Reflexion` et, lorsque survient le repos circadien, la consolidation synaptique `SleepTimeDreamingEngine`, le tout encapsulé dans la stratification `CognitiveLODManager` (Tiers 1–3).*

Le flux de contrôle complet au sein de [`AutonomousSimulationEngine.step()`](../../../core/autonomous_simulation.py#L242-L301) est formalisé dans le **Diagramme 1** :

```mermaid
flowchart TD
    T["Avance de l'Horloge Circadienne<br/>chronos.advance_time(1) · 15 min/tick"] --> LOD["Recalcul Topologique CogLOD<br/>_refresh_cog_lod_tiers() · Tiers 1 / 2 / 3"]
    LOD --> G3{"Tier == 3 et<br/>tick % 4 != 0 ?"}
    G3 -- "Oui (économie 75 %)" --> BG["Arrière-plan O(1)<br/>simulate_background_tick()"]
    G3 -- "Non (évaluer)" --> HYD{"Agent hydraté<br/>dans active_agents ?"}
    HYD -- "Non (201 PNJ fond)" --> MEMO{"Hit dans<br/>_unhydrated_decision_cache ?"}
    MEMO -- "Oui (78,43 %)" --> MOVE["Évaluer Déplacement et<br/>Passage Climatique BFS"]
    MEMO -- "Non (21,57 %)" --> GOAP["UtilityGOAPPlanner.choose_action()<br/>9 Objectifs + Phobies + ExpeL"]
    HYD -- "Oui (Focus / Hydraté)" --> HTNCHK["AutoCurriculum HTN<br/>Génération si cooldown >= 480t"]
    HTNCHK --> GOAP
    GOAP --> MOVE
    MOVE --> BLOCK{"Passage inter-biome<br/>coupé par tempête ?"}
    BLOCK -- "Oui" --> REF["Déviation vers Refuge du Biome<br/>+ Reflexion(viaje, échec)"]
    BLOCK -- "Non" --> EXEC["_execute_goal_consequences()<br/>STUDY / WORK / HTN / HOBBY / ASPIRATION"]
    EXEC --> EXPEL["ExperientialLearningEngine<br/>Reflexion (échec) · ExpeL (jalons 2,5,10,20)"]
    REF --> EXPEL
    EXPEL --> HOME["Homéostasie et Repos<br/>_process_homeostasis_and_rest()"]
    BG --> HOME
    HOME --> SLEEP{"Fenêtre de sommeil<br/>et nouveau jour ?"}
    SLEEP -- "Oui" --> DREAM["SleepTimeDreamingEngine<br/>Élagage Ebbinghaus + Synthèse + Répétition + PAD"]
    SLEEP -- "Non" --> NEXT["Tick Suivant"]
    DREAM --> NEXT
```

*Diagramme 1. Flux d'exécution réel d'un tick dans [`core/autonomous_simulation.py`](../../../core/autonomous_simulation.py#L242-L875), articulant le filtrage CogLOD Tier 3, le cache de mémoïsation sans perte, le planificateur à 9 objectifs, le routage climatique BFS, l'exécution causale, le renforcement verbal `ExpeL`/`Reflexion` et le cycle nocturne `Dreaming`.*

---

## 2. Homéostasie Artificielle à 9 Pulsions (`D2A`) et Dynamique Circadienne Diurne/Nocturne

### 2.1. Fondement Théorique et Équations d'Évolution Temporelle

Conformément à la Théorie de l'Autodétermination de Ryan et Deci [32], à l'architecture *Desire-Driven Autonomy (D2A)* [1] et au modèle de besoins fondamentaux de *Humanoid Agents* [2], le comportement quotidien d'un personnage ne doit pas découler d'une horloge externe, mais de la **tension homéostatique interne** entre carences physiologiques et désirs psychologiques d'ordre supérieur.

Dans [`core/homeostasis.py`](../../../core/homeostasis.py#L11-L87), chaque agent hydraté entretient un vecteur d'état continu à **9 dimensions bornées dans `[0, 1]`**, gouverné par les constantes de [`config.py`](../../../config.py#L17-L26) (`ENERGY_DECAY = 0,005`, `SOCIAL_DECAY = 0,004`, `CURIOSITY_GAIN = 0,008`, `AUTONOMY_GAIN = 0,006`) :

$$\mathbf{h}(t) = \bigl[\, E(t),\, S_{\text{soc}}(t),\, C(t),\, A_{\text{aut}}(t),\, \Sigma(t),\, N_{\text{sust}}(t),\, R_{\text{rec}}(t),\, U_{\text{act}}(t),\, H_{\text{ep}}(t) \,\bigr]^\top \in [0, 1]^9$$

Lors de l'avancement de $\Delta t$ ticks via `HomeostaticDrive.tick(elapsed_ticks)` ([`homeostasis.py`](../../../core/homeostasis.py#L28-L43)), les pulsions se répartissent en **deux familles opposées** : trois **réserves qui s'épuisent** (énergie, satiété sociale et subsistance physique), une **tension transitoire qui décroît** (charge de surprise face aux anomalies) et cinq **désirs croissants qui s'accumulent** au cours de la routine (curiosité, impulsion d'autonomie, besoin récréatif de loisirs, accomplissement de soi et faim épistémique) :

$$
\begin{aligned}
E(t + \Delta t) &= \max\bigl(0,\; E(t) - 0{,}005\,\Delta t\bigr) \\
S_{\text{soc}}(t + \Delta t) &= \max\bigl(0,\; S_{\text{soc}}(t) - 0{,}004\,\Delta t\bigr) \\
N_{\text{sust}}(t + \Delta t) &= \max\bigl(0,\; N_{\text{sust}}(t) - 0{,}018\,\Delta t\bigr) \\
\Sigma(t + \Delta t) &= \max\bigl(0,\; \Sigma(t) - 0{,}050\,\Delta t\bigr) \\
C(t + \Delta t) &= \min\bigl(1,\; C(t) + 0{,}008\,\Delta t\bigr) \\
A_{\text{aut}}(t + \Delta t) &= \min\bigl(1,\; A_{\text{aut}}(t) + 0{,}006\,\Delta t\bigr) \\
R_{\text{rec}}(t + \Delta t) &= \min\bigl(1,\; R_{\text{rec}}(t) + 0{,}025\,\Delta t\bigr) \\
U_{\text{act}}(t + \Delta t) &= \min\bigl(1,\; U_{\text{act}}(t) + 0{,}018\,\Delta t\bigr) \\
H_{\text{ep}}(t + \Delta t) &= \min\bigl(1,\; H_{\text{ep}}(t) + 0{,}015\,\Delta t\bigr)
\end{aligned}
$$

Le **Tableau 1** résume la sémantique opérationnelle, les valeurs initiales, les taux par tick (`15` min), le temps caractéristique jusqu'à saturation/épuisement et l'opérateur de satisfaction de chacune des 9 pulsions.

| # | Pulsion (`HomeostaticDrive`) | Initial | Taux / tick | Signe | Temps vers extrême (sans action) | Opérateur de satisfaction / perturbation | Objectif GOAP principal couplé |
|---:|---|---:|---:|:---:|---:|---|---|
| 1 | `energy` ($E$) | `0,80` | `−0,005` | Réserve ↓ | `160` ticks (`40 h`) | `Dreaming` restaure $E \leftarrow 1{,}0$ ; repas `+0,20` | `REST_AT_HOME` / `WORK_CRAFT` |
| 2 | `social_need` ($S_{\text{soc}}$) | `0,50` | `−0,004` | Réserve ↓ | `125` ticks (`31,2 h`) | `satisfy_social(+0,15..0,40)` en discussion / auberge | `SOCIALIZE_LEISURE` |
| 3 | `sustenance` ($N_{\text{sust}}$) | `0,80` | `−0,018` | Réserve ↓ | `44` ticks (`11,1 h`) | `satisfy_sustenance(+0,45)` en taverne/place | `SOCIALIZE_LEISURE` |
| 4 | `surprise_charge` ($\Sigma$) | `0,00` | `−0,050` | Choc ↓ | `20` ticks (`5 h` calme) | `inject_surprise(s)` : $+\,0{,}40\,s$ si $s>0{,}3$ ; sommeil $\rightarrow 0$ | Interruption Système 2 |
| 5 | `curiosity` ($C$) | `0,60` | `+0,008` | Désir ↑ | `50` ticks (`12,5 h`) | `satisfy_curiosity(−0,15..0,30)` ; sommeil `−0,20` | `INVESTIGATE_ATTRACTOR`, `STUDY`, `HTN` |
| 6 | `autonomy_drive` ($A_{\text{aut}}$) | `0,70` | `+0,006` | Désir ↑ | `50` ticks (`12,5 h`) | `reset_autonomy_pressure()` $\rightarrow 0{,}30$ après éveil | `PURSUE_ASPIRATION`, `INVESTIGATE_ATTRACTOR` |
| 7 | `recreation_need` ($R_{\text{rec}}$) | `0,40` | `+0,025` | Désir ↑ | `24` ticks (`6,0 h`) | `satisfy_recreation(−0,58)` après pratique du loisir | `PURSUE_HOBBY` |
| 8 | `self_actualization` ($U_{\text{act}}$) | `0,45` | `+0,018` | Désir ↑ | `31` ticks (`7,6 h`) | `satisfy_actualization(−0,40..0,55)` en HTN/aspiration | `PURSUE_ASPIRATION`, `EXECUTE_HTN_STEP` |
| 9 | `epistemic_hunger` ($H_{\text{ep}}$) | `0,35` | `+0,015` | Désir ↑ | `43` ticks (`10,8 h`) | `satisfy_epistemic(−0,65)` à la lecture d'un traité (`−0,4·Δ` à $C$) | `STUDY_SELF_DIRECTED` |

Un détail causal décisif se trouve dans [`inject_surprise(anomaly_score)`](../../../core/homeostasis.py#L63-L70) : lorsque le personnage subit un contretemps réel (une tempête bloque sa route, un intrant vient à manquer ou une tâche échoue), si `anomaly_score > 0,30`, le système n'élève pas seulement la tension ($\Delta \Sigma = +0{,}40\,s$), mais **transfère de l'énergie motivationnelle vers l'exploration et l'apprentissage** ($\Delta C = +0{,}25\,s$, $\Delta A_{\text{aut}} = +0{,}20\,s$, $\Delta H_{\text{ep}} = +0{,}22\,s$). Plus encore, dans `ExperientialLearningEngine.record_experience()` ([`experiential_learning.py`](../../../core/experiential_learning.py#L128-L131)), un échec professionnel injecte directement $s = 0{,}55$ ainsi qu'une impulsion additionnelle $\Delta H_{\text{ep}} = +0{,}28$, poussant organiquement le PNJ vers la bibliothèque (`STUDY_SELF_DIRECTED`) à la suite d'un revers.

### 2.2. Régime Circadien Différencié et Preuves en Direct sur 72 Heures (`288` Ticks)

Aethelgard héberge **`180` PNJ en poste diurne** et **`25` PNJ en poste nocturne** (`shift_type == "nocturnal"`, incluant veilleurs, patrouilles, gardiens de phare, astronomes et guetteurs de mine). Dans [`UtilityGOAPPlanner.choose_action()`](../../../core/autonomy_engine.py#L217-L227), les deux régimes définissent des fenêtres circadiennes orthogonales qui modulent en douceur les utilités sans annuler les situations d'urgence :

* **Poste diurne (`diurnal`) :** repos `22:00–06:00`, journée de travail `07:00–13:00` et `15:00–18:00`, fenêtre sociale/déjeuner `13:00–15:00` et `19:00–22:00`, fenêtre de loisir `17:00–20:00`.
* **Poste nocturne (`nocturnal`) :** repos diurne `06:00–14:00`, journée nocturne `17:00–06:00`, fenêtre sociale `14:00–17:00`, fenêtre de loisir `15:00–18:00`.

Pour valider cette dynamique en conditions réelles, nous avons exécuté une simulation continue de **`72` heures (`288` ticks, `seed=42`)** avec deux habitants réels de la Vallée d'Oakhaven hydratés simultanément : **`Valia`** (*Aubergiste et Maîtresse Tavernière*, poste diurne, loisir *« Jouer du luth près de l'âtre en fin de journée »*) et **`Belisario`** (*Sergent de Patrouille Nocturne*, poste nocturne, loisir *« Sculpture de pièces d'échecs en os »*), en injectant une fenêtre de tempête sévère (`tormenta`) au Jour 2 entre `10:00` et `14:00` (ticks `136–151`). La **Figure 2** retrace les trajectoires complètes tick par tick.

![Courbes circadiennes réelles sur 72 heures pour Valia diurne et Belisario nocturne](images/art04_fig02_curvas_circadianas_72h_diurno_vs_nocturno.svg)

*Figure 2. Évolution réelle tick par tick (`288` ticks = `72` heures) de quatre pulsions D2A (`energy`, `recreation_need`, `epistemic_hunger`, `self_actualization`) accompagnée du ruban de l'objectif GOAP gagnant pour `Valia` (Panneau A, diurne) et `Belisario` (Panneau B, nocturne). Le Panneau C détaille la répartition exacte des objectifs sur les 72 heures.*

Les constats empiriques de la **Figure 2** confirment trois propriétés clés de l'émergence D2A :
1. **Activation spontanée du répertoire complet (`9/9` objectifs chez `Valia`, `8/9` chez `Belisario`) :** sans aucun script externe, `Valia` parcourt avec fluidité les **9 objectifs** du système (`WORK_CRAFT` `84` ticks, `INVESTIGATE_ATTRACTOR` `83`, `REST_AT_HOME` `55`, `PURSUE_HOBBY` `19`, `SEEK_SHELTER` `17`, `PURSUE_ASPIRATION` `14`, `SOCIALIZE_LEISURE` `8`, `EXECUTE_HTN_STEP` `5` et `STUDY_SELF_DIRECTED` `3`). Chaque fois que la courbe rose (`recreation_need`) ou la courbe violette (`self_actualization`) atteint un pic vespéral, elle déclenche `PURSUE_HOBBY` ou `PURSUE_ASPIRATION` et exhibe le motif classique en **dents de scie homéostatique** en se déchargeant après l'exécution.
2. **Inversion circadienne exacte sans code dupliqué :** `Belisario` patrouille toute la nuit (`WORK_CRAFT` `150` ticks), dort de `06:00` à `14:00` (`REST_AT_HOME` `81` ticks — bandes indigo déphasées de 8 heures par rapport à `Valia`), socialise et sculpte des pièces d'échecs au réveil (`14:00–18:00`, `SOCIALIZE_LEISURE` `15`, `PURSUE_HOBBY` `11`, `PURSUE_ASPIRATION` `7`, `EXECUTE_HTN_STEP` `5`, `STUDY_SELF_DIRECTED` `2`). Dépourvu d'affinité avec les trois attracteurs statiques actifs dans la vallée durant cette fenêtre, il ne gaspille aucun tick dans `INVESTIGATE_ATTRACTOR` (`0` tick contre `83` chez `Valia`, dont les valeurs de communauté et d'auberge entrent directement en résonance avec l'Assemblée d'*El Roble* et la Foire de la Grand-Place).
3. **Interruption causale synchronisée sous climat sévère :** pendant la tempête du Jour 2 (ticks `136–151`), `Valia` (qui travaillait) comme `Belisario` (qui se reposait/se préparait) basculent immédiatement sur `SEEK_SHELTER` (`17` ticks exacts chacun, incluant le tick de sortie/transition), démontrant la prééminence de la survie physique sur les routines ordinaires.

---

## 3. Psyché Profonde, Modèle Affectif `PAD` et Attracteurs Narratifs

### 3.1. Singularité Psychologique Non Clonée et les 7 Archétypes Phobiques

Une critique récurrente adressée aux simulations multi-agents basées sur les LLM (*Generative Agents* [3], *1,000 People* [26]) concerne l'homogénéisation comportementale : lorsqu'un modèle psychique générique est attribué à des dizaines de personnages, tous réagissent avec les mêmes préférences et les mêmes peurs. Dans Aethelgard v40, [`core/psyche.py`](../../../core/psyche.py#L9-L51) modélise chaque esprit via `PsycheProfile` (`dreams_and_hopes`, `existential_longing`, `rational_fears`, `irrational_phobias: List[PhobiaTrigger]`, `passions`, `aversiones`), et [`core/services/agent_brain_service.py`](../../../core/services/agent_brain_service.py#L51-L160) hydrate chacun des `205` habitants en préservant son **aspiration existentielle unique issue du catalogue** (p. ex. `Bruno` : *« Transmettre son levain-mère centenaire à son fils avant que la précipitation commerciale ne détruise le métier »* ; `Valia` : faire d'*El Roble* un refuge sûr) et en assignant **7 archétypes phobiques différenciés par métier et par biome** (**Tableau 2**) :

| # | Archétype Phobique (`PhobiaTrigger`) | Métiers / Biomes | Déclencheurs lexicaux (`keywords`) | Intensité $I$ | Pénalité GOAP ($-0{,}45\,I$) | Exemple du catalogue |
|---:|---|---|---|---:|---:|---|
| 1 | Claustrophobie liée aux éboulements souterrains | Mineurs, tailleurs de pierre, `cantera`, `subterraneo` | `derrumbe`, `encierro`, `oscuridad`, `claustrofobia` | `0,78` | **`−0,351`** | `Garret` (Tailleur de pierre) |
| 2 | Aversion aux naufrages et coups de vent dans le brouillard | Pêcheurs, marins, `costa`, `lago`, `isla`, `delta`, `fiordos` | `naufragio`, `ahogamiento`, `niebla`, `tormenta` | `0,74` | **`−0,333`** | `Sira` (Pêcheuse) |
| 3 | Panique des incendies dans le fournil/atelier | Aubergistes, cuisiniers, boulangers, menuisiers | `incendio`, `fuego`, `llamas`, `ceniza` | `0,72` | **`−0,324`** | `Bruno`, `Valia` |
| 4 | Anxiété aiguë face aux émeutes et pillages | Estimateurs, douaniers, banquiers, marchands | `saqueo`, `motín`, `incendio`, `ruina` | `0,70` | **`−0,315`** | `Samira` (Marchande) |
| 5 | Terreur des pestes et contaminations de remèdes | Apothicaires, guérisseurs, alchimistes, `pantano`, `selva` | `plaga`, `veneno`, `contagio`, `podredumbre` | `0,68` | **`−0,306`** | `Elena` (Apothicaire) |
| 6 | Vertige devant les précipices et tempêtes d'altitude | Montagnards, chasseurs, astronomes, `montana`, `canon`, `tundra` | `abismo`, `alturas`, `caida`, `tormenta` | `0,66` | **`−0,297`** | `Bjorn` (Chasseur) |
| 7 | Sursaut face aux orages violents et au feu | Reste des habitants et métiers agricoles | `tormenta`, `incendio`, `derrumbe` | `0,62` | **`−0,279`** | `Ronald` (Agriculteur) |

Chaque phobie opère sur **deux plans orthogonaux** : sur le plan réactif-somatique (`System1Reactive`, Article 03), un stimulus verbal ou environnemental contenant ses mots-clés déclenche un sursaut immédiat et des unités FACS ; sur le plan spatial-stratégique (`UtilityGOAPPlanner`), elle pénalise continûment toute destination dont l'environnement évoque ces déclencheurs (Section 4.2).

### 3.2. Espace Affectif Tridimensionnel `PAD` et Inertie Émotionnelle

Fondé sur le modèle classique de psychologie environnementale de Mehrabian et Russell [30], [`core/emotions.py`](../../../core/emotions.py#L10-L92) représente l'état affectif au moyen de `PADCoordinates` dans $[-1, 1] \times [0, 1] \times [-1, 1]$ : **Plaisir** ($P$, valence hédonique), **Éveil / Arousal** ($A$, activation physiologique) et **Dominance** ($D$, sentiment d'agentivité et de contrôle). Chaque `EmotionalState` distingue le tempérament basal $\mathbf{p}_{\text{base}}$ de l'état instantané $\mathbf{p}(t)$, soumis à :
* **Perturbations causales bornées :** $\mathbf{p}(t^+) = \text{clamp}\bigl(\mathbf{p}(t) + \Delta \mathbf{p}\bigr)$ lors de chaque perception, repas, échec professionnel, loisir ou transaction.
* **Inertie affective vers la ligne de base :** `decay_towards_baseline(rate=0,15)` applique une relaxation exponentielle $\mathbf{p} \leftarrow \mathbf{p} + 0{,}15\,(\mathbf{p}_{\text{base}} - \mathbf{p})$, tandis que chaque tick ordinaire dissipe l'activation de $\Delta A = -0{,}02\,\Delta t$ ([`core/agent.py`](../../../core/agent.py#L406)).
* **Plasticité permanente de l'agentivité :** après un éveil d'autonomie (Système 2), `elevate_dominance_permanently(boost=0,50)` déplace à la fois $D_{\text{base}}$ (plafonné à `0,80`) et $D(t)$, reconfigurant durablement le profil comportemental du PNJ.
* **Classification en 9 états affectifs discrets (`_derive_label()`) :** partitionne l'espace $(A, P, D)$ selon trois bandes d'activation ($A > 0{,}7$, $0{,}4 < A \le 0{,}7$, $A \le 0{,}4$) et les signes de $P$ et $D$ (de *« Panique / Alarme extrême »* ou *« Colère / Agressivité défensive »* jusqu'à *« Sérénité / Fierté artisanale »*).

### 3.3. Champs de Potentiel Narratif (`NarrativeFieldManager`)

Afin de permettre aux événements macroscopiques du monde (une foire, une porte runique découverte dans la carrière, une loi controversée ou un festival saisonnier) d'attirer organiquement les PNJ sans leur ordonner par script de s'y rendre, [`core/narrative_attractors.py`](../../../core/narrative_attractors.py#L10-L166) implémente des **Champs de Potentiel Narratif** (`3` attracteurs statiques initiaux + jusqu'à `10` attracteurs dynamiques dotés d'une échéance `expires_at_tick`). Pour chaque attracteur actif $\alpha$ d'intensité $I_\alpha \in [0{,}2, 1{,}0]$ et d'étiquettes thématiques $T_\alpha$, la résonance subjective sur l'agent $i$ (dont le profil lexical $B_i$ concatène passions, rêves, valeurs fondamentales, rôle et nom) est définie dans [`evaluate_resonance()`](../../../core/narrative_attractors.py#L133-L166) par :

$$\text{rel}(i, \alpha) = \frac{\bigl|\{\tau \in T_\alpha : \tau \in B_i\}\bigr|}{\max\bigl(1,\, |T_\alpha|\bigr)}, \qquad \text{Res}(i, \alpha) = 0{,}55\,\text{rel}(i, \alpha) + 0{,}30\,I_\alpha + 0{,}15\,C_i$$

Seuls les attracteurs franchissant le seuil $\text{Res}(i, \alpha) > 0{,}20$ entrent dans la compétition des utilités de `INVESTIGATE_ATTRACTOR`, garantissant qu'un événement économique attire marchands et aubergistes tandis qu'une découverte souterraine attire tailleurs de pierre, gardes et érudits.

---

## 4. Planificateur d'Utilité Compétitive (`UtilityGOAPPlanner`) : Formulation Mathématique des 9 Objectifs et Aversion Phobique Causale

### 4.1. Formulation Exacte des 9 Fonctions d'Utilité

Inspiré des fondements classiques de GOAP d'Orkin [27] et des mathématiques comportementales de l'Utility AI de Mark [28], [`UtilityGOAPPlanner.choose_action()`](../../../core/autonomy_engine.py#L155-L373) remplace les arbres de décision binaires par la maximisation simultanée sur un ensemble $\mathcal{G} = \{g_1, \dots, g_9\}$ de neuf objectifs compétitifs :

$$g^*(i, t) = \arg\max_{g \in \mathcal{G}} \tilde{U}_g(i, t)$$

Notons $w_{\text{rest}}, w_{\text{work}}, w_{\text{soc}}, w_{\text{hob}} \in \{0, 1\}$ les indicateurs de fenêtre circadienne (diurne ou nocturne), $w_{\text{sev}} = \mathbb{I}[\text{climat} \in \{\text{tormenta}, \text{nieve}, \text{viento\_fuerte}\}]$ l'indicateur de climat sévère, $u_{\text{aut}} \in \{0, 1\}$ l'état `autonomy_unlocked`, $m_i$ les Pièces d'Argent (`MP`, `silver_coins`) et $e_{\text{storm}} \in \{0, 1\}$ la présence dans le magasin bi-temporel d'une leçon `leccion_experiencial*` liée aux tempêtes ou aux refuges. Les **neuf utilités brutes** $U_g(i, t)$ implémentées exactement dans [`core/autonomy_engine.py`](../../../core/autonomy_engine.py#L233-L346) sont :

1. **Repos au foyer (`REST_AT_HOME`, L234–238) :**
   $$U_{\text{rest}} = \min\Bigl(1{,}25,\; 0{,}78\,(1 - E) + (0{,}45\,w_{\text{rest}} + 0{,}04\,(1 - w_{\text{rest}})) + 0{,}10\,\mathbb{I}[A < 0{,}25]\Bigr)$$

2. **Métier et production artisanale (`WORK_CRAFT`, L241–247) :**
   $$P_{\text{econ}}(m_i) = \begin{cases} 0{,}35 & m_i < 15 \\ 0{,}15 & 15 \le m_i < 35 \\ 0{,}05 & m_i \ge 35 \end{cases}, \qquad U_{\text{work}} = \Bigl[(0{,}56\,w_{\text{work}} + 0{,}10\,(1 - w_{\text{work}})) + P_{\text{econ}}(m_i) + 0{,}14\,E\Bigr] \cdot \gamma_{\text{work}}$$
   où l'amortissement nocturne par épuisement vaut $\gamma_{\text{work}} = 0{,}35$ si $w_{\text{rest}} = 1 \land E < 0{,}45$ (et `1,0` sinon).

3. **Socialisation et subsistance (`SOCIALIZE_LEISURE`, L250–257) :**
   $$U_{\text{soc}} = \Bigl[0{,}50\,(1 - S_{\text{soc}}) + 0{,}45\,\max(0,\, 0{,}70 - N_{\text{sust}}) + (0{,}36\,w_{\text{soc}} + 0{,}06\,(1 - w_{\text{soc}}))\Bigr] \cdot (0{,}25\,w_{\text{rest}} + (1 - w_{\text{rest}}))$$

4. **Mise à l'abri causale sous tempête (`SEEK_SHELTER`, L260–266) :**
   $$U_{\text{shel}} = \begin{cases} 0{,}78 & \text{si } w_{\text{sev}} = 1 \land w_{\text{rest}} = 1 \\ 0{,}92 + 0{,}14\,e_{\text{storm}} & \text{si } w_{\text{sev}} = 1 \land w_{\text{rest}} = 0 \\ 0{,}02 & \text{si } w_{\text{sev}} = 0 \end{cases}$$
   Notons le **couplage direct avec `ExpeL`/`Reflexion`** : un agent sans expérience préalable obtient `0,920` sous tempête diurne, mais après avoir subi un contretemps climatique et distillé sa règle expérientielle, son utilité grimpe à **`1,060`** (`+0,140`), l'emportant même sur des pics extrêmes d'étude (`1,013`) ou de plans HTN (`0,988`).

5. **Investigation d'attracteur narratif (`INVESTIGATE_ATTRACTOR`, L269–286) :**
   S'il existe un attracteur résonant principal $\alpha^*$ associé à un lieu valide,
   $$U_{\text{attr}} = \bigl(0{,}52\,\text{Res}(i, \alpha^*) + 0{,}28\,C + 0{,}14\,A_{\text{aut}} + 0{,}28\,u_{\text{aut}}\bigr) \cdot \gamma_{\text{attr}}$$
   avec $\gamma_{\text{attr}} = 0{,}40$ si $w_{\text{rest}} = 1 \land E < 0{,}35$ (et $U_{\text{attr}} = 0{,}04$ en l'absence d'attracteur résonant).

6. **Exécution d'une étape du plan hiérarchique (`EXECUTE_HTN_STEP`, L289–303) :**
   Si le plan actif présente `status == "active"` et une action atomique assortie d'une destination valide,
   $$U_{\text{htn}} = \bigl((0{,}78\,u_{\text{aut}} + 0{,}56\,(1 - u_{\text{aut}})) + 0{,}14\,C + 0{,}12\,U_{\text{act}}\bigr) \cdot \gamma_{\text{htn}}$$
   où $\gamma_{\text{htn}} = 0{,}35$ si $w_{\text{rest}} = 1 \lor E < 0{,}28 \lor w_{\text{sev}} = 1$.

7. **Pratique d'un loisir personnel (`PURSUE_HOBBY`, L306–314) :**
   $$U_{\text{hob}} = \bigl(0{,}72\,R_{\text{rec}} + (0{,}24\,w_{\text{hob}} + 0{,}04\,(1 - w_{\text{hob}})) + 0{,}15\,\mathbb{I}[P < 0{,}10]\bigr) \cdot \gamma_{\text{hob}}$$
   avec $\gamma_{\text{hob}} = 0{,}25$ si $w_{\text{rest}} = 1 \lor w_{\text{sev}} = 1 \lor E < 0{,}25$. Le terme $+0{,}15\,\mathbb{I}[P < 0{,}10]$ implémente une **autorégulation hédonique** : un PNJ abattu recherche activement son loisir (jouer du luth, botanique, pêche, sculpture) afin de recouvrer son moral.

8. **Poursuite d'aspirations vitales (`PURSUE_ASPIRATION`, L317–325) :**
   $$U_{\text{asp}} = \bigl(0{,}68\,U_{\text{act}} + 0{,}18\,A_{\text{aut}} + 0{,}18\,u_{\text{aut}}\bigr) \cdot \gamma_{\text{asp}}$$
   avec $\gamma_{\text{asp}} = 0{,}28$ si $w_{\text{rest}} = 1 \lor E < 0{,}30 \lor w_{\text{sev}} = 1$.

9. **Étude autodirigée de traités (`STUDY_SELF_DIRECTED`, L328–346) :**
   Si `select_book_for_npc()` identifie un traité non lu présentant une affinité thématique stricte (`score > 0`),
   $$U_{\text{study}} = \bigl(0{,}72\,H_{\text{ep}} + 0{,}24\,C + 0{,}12\,u_{\text{aut}}\bigr) \cdot \gamma_{\text{study}}$$
   avec $\gamma_{\text{study}} = 0{,}25$ si $w_{\text{rest}} = 1 \lor E < 0{,}30 \lor w_{\text{sev}} = 1$ (et `0,000` s'il n'existe aucun traité pertinent non lu).

En outre, la résolution des destinations thématiques pour les loisirs (`HOBBY_SPOT_KEYWORDS`, 6 familles sémantiques) et les aspirations (`resolve_aspiration_location()`, 3 axes : liberté/exploration, savoir/mystère et communauté/justice) est accélérée par des caches de classe bornés (`_hobby_loc_cache`, `_aspiration_loc_cache`, `_MAX_LOC_CACHE = 4096`) qui évitent les recherches répétitives de chaînes à chaque tick.

### 4.2. Pénalité Phobique Continue et Inversion Causale des Objectifs

Avant d'exécuter $\arg\max$, [`compute_phobia_penalty()`](../../../core/autonomy_engine.py#L118-L153) étend sémantiquement chaque destination candidate selon quatre familles environnementales (p. ex. `volcan/forja/horno` $\mapsto$ `fuego incendio calor lava` ; `mina/socavon/caverna` $\mapsto$ `derrumbe oscuridad encierro claustrofobia` ; `montana/mirador/atalaya` $\mapsto$ `alturas abismo caida tormenta` ; `lago/pantano/isla/puerto` $\mapsto$ `agua ahogamiento niebla naufragio`) et soustrait la plus forte pénalité phobique activée de tout objectif non essentiel ($g \notin \{\text{REST\_AT\_HOME}, \text{SEEK\_SHELTER}\}$) :

$$\tilde{U}_g(i, t) = \max\Bigl(0{,}01,\; U_g(i, t) - \max_{\phi \in \Phi_i,\, \text{match}(\phi, \text{loc}_g, \text{climat})} 0{,}45\,I_\phi\Bigr)$$

La **Figure 3** rassemble l'évaluation exacte en direct de la carte thermique `7 scénarios × 9 objectifs` sur `Valia`, le classement quantitatif des `7` archétypes phobiques et notre expérience causale d'inversion d'objectif et de destination.

![Matrice d'utilités GOAP 9 objectifs par 7 scénarios et expérience causale d'aversion phobique](images/art04_fig03_matriz_utilidad_9_metas_y_fobias.svg)

*Figure 3. Panneau A : matrice exacte des utilités `UtilityGOAPPlanner` des 9 objectifs compétitifs sous 7 états canoniques de `Valia` (mettant en relief le saut `0,920 → 1,060` dû au renforcement `ExpeL` sous tempête). Panneau B : pénalité causale `−0,45 · I` des 7 archétypes phobiques du catalogue. Panneau C : expérience ceteris paribus avec et sans phobie sur `Garret`, `Bruno` et `Sira`.*

Les trois cas expérimentaux du Panneau C de la **Figure 3** illustrent la supériorité d'une modélisation de la peur comme **terme continu dans l'espace des utilités** par rapport à une interdiction booléenne rigide :
* **`Garret` (Tailleur de pierre, claustrophobie $I = 0{,}78$, pénalité `−0,351`) :** à `17:00 h` avec un besoin récréatif modéré (`0,68`), sans phobie il se rendrait à `mina_socavon_norte` (`WORK_CRAFT = 0,819`) ; dès l'activation de sa phobie réelle, l'utilité de la mine s'effondre à **`0,468`** et le planificateur **inverse causalement objectif et destination**, le redirigeant vers `taller_carpinteria_valle` (`PURSUE_HOBBY`).
* **`Bruno` (Maître Boulanger, panique des incendies $I = 0{,}72$, pénalité `−0,324`) :** si son travail était situé dans `gran_fundicion_volcan`, son utilité professionnelle chuterait de `0,822 → 0,498`, provoquant une déviation causale immédiate vers `santuario_arbol_antiguo` (`PURSUE_HOBBY`, son loisir de botanique sauvage).
* **`Sira` (Pêcheuse, aversion aux naufrages/brouillard $I = 0{,}74$, pénalité `−0,333`) :** à `lago_muelle` sous `niebla` à `10:00 h` (en pleine journée de travail, hors fenêtre récréative), son utilité chute sévèrement (`0,819 → 0,486`), mais faute d'alternatives suffisamment compétitives durant la matinée, elle **persiste sous tension dans son moyen de subsistance** — un réalisme psychologique impossible à obtenir avec des règles rigides de type `if phobia: forbid()`.

---

## 5. Planification Hiérarchique de Tâches (`HTN`), Auto-Curriculum de Type *Voyager* et Récupération Réflexive face aux Échecs

Alors que `UtilityGOAPPlanner` résout la décision tactique tick par tick, les projets de vie multi-étapes (comme consolider un réseau guildien, enquêter sur des rumeurs ou préserver un métier traditionnel) exigent une continuité structurée à travers plusieurs lieux. Fondé sur la théorie formelle des réseaux hiérarchiques de tâches *SHOP2* de Nau et al. [29] et sur la boucle d'auto-curriculum ouvert de *Voyager* [4], [`core/planner.py`](../../../core/planner.py#L11-L229) implémente une hiérarchie à trois niveaux : `HierarchicalPlan` $\rightarrow$ `Milestone` $\rightarrow$ `AtomicAction` (`physical_use`, `talk`, `move`, `observe`, `acquire`, `prepare`).

### 5.1. Génération Organique, Cooldown Anti-Boucle et Cycle de Vie

Dans [`AutonomousSimulationEngine._determine_target_location()`](../../../core/autonomous_simulation.py#L198-L217), un agent hydraté génère automatiquement un plan exécutable lorsqu'il n'en possède aucun d'actif et remplit l'une ou l'autre de deux conditions : avoir éveillé son autonomie (`autonomy_unlocked == True`) ou atteindre un niveau élevé d'accomplissement de soi ($U_{\text{act}} \ge 0{,}68$). `AutoCurriculum.generate_plan_from_existential_dream()` instancie trois archétypes de plan adaptés au rôle et à l'aspiration réelle du personnage (*Dessein Autonome*, *Patrimoine Artisanal* et *But Vital*), toujours ancrés dans des salles existantes de la carte (`workplace_id`, `leisure_spot_id`, `plaza_valle`, `academia_gramatica`).

Une leçon d'ingénierie critique découverte au cours de nos simulations multi-semaines a été le **syndrome de la boucle HTN infinie** : sans période réfractaire, un agent achevait son plan en 24 heures et engendrait aussitôt le même plan le lendemain, gonflant artificiellement ses souvenirs et ses statistiques. Aethelgard v40 introduit un **cooldown longitudinal de `480` ticks (`5` jours complets)** contrôlé via `_last_htn_completed_tick` ([`autonomous_simulation.py`](../../../core/autonomous_simulation.py#L203-L206)). Comme le confirme la simulation continue de `30` jours (Section 8), `Valia` mène à terme exactement **`6` plans HTN en `30` jours** ($30 / 5 = 6$), éliminant toute dérive cyclique.

### 5.2. Adaptation Réflexive face aux Échecs (`on_task_failure()`)

Lorsqu'une `AtomicAction` échoue à l'exécution en raison d'un obstacle physique, climatique ou économique, `DualSystemNPC.handle_task_failure()` ([`core/agent.py`](../../../core/agent.py#L359-L370)) délègue le traitement à [`AutoCurriculum.on_task_failure()`](../../../core/planner.py#L188-L229), qui exécute quatre transformations atomiques :
1. Enregistre l'échec dans `failure_history` (fenêtre bornée aux `100` derniers incidents).
2. Enregistre un souvenir épisodique négatif à haute saillance (`importance = 0,88`, `valence = −0,35`, `provenance = "direct_experience"`) dans le cortex de l'agent.
3. Réinitialise `failed_action.failed = False` afin de préserver l'objectif initial au lieu de l'abandonner.
4. **Insère à l'indice `0`** du jalon actif (`cur_ms.actions.insert(0, correction_action)`) une nouvelle action atomique `corr_{id}_{n}` de type `"prepare"` destinée à lever spécifiquement la cause du blocage avant de retenter l'étape échouée.

Le **Diagramme 2** formalise la machine à états complète du cycle HTN et de sa récupération face aux échecs :

```mermaid
stateDiagram-v2
    [*] --> Idle: Aucun plan actif
    Idle --> Active: autonomy_unlocked ou self_actualization >= 0.68\n(et delta_tick >= 480 depuis le dernier plan)
    Active --> ExecutingAction: UtilityGOAP sélectionne EXECUTE_HTN_STEP
    ExecutingAction --> MilestoneCheck: complete_current_action() OK\n(+0.40 actualization, +0.20 P, +0.15 D)
    ExecutingAction --> AdaptingFailure: Obstacle physique / climatique / stock\non_task_failure(act, reason)
    AdaptingFailure --> Active: Enregistre souvenir (imp=0.88)\nInsère corr_* dans cur_ms.actions[0]\nRestaure act.failed = False
    MilestoneCheck --> Active: Il reste des actions ou jalons en attente
    MilestoneCheck --> Completed: Tous les jalons achevés\ncompleted_goals_count += 1
    Completed --> Cooldown480: Enregistre _last_htn_completed_tick = cur_tick
    Cooldown480 --> Idle: Après 480 ticks écoulés (5 jours)
```

*Diagramme 2. Machine à états de `AutoCurriculum` et `HierarchicalPlan` dans [`core/planner.py`](../../../core/planner.py#L46-L229), incluant l'insertion dynamique de sous-tâches correctives et la période de refroidissement longitudinale de 5 jours.*

Dans la trace en direct exécutée sur **`Bruno`** (*Patrimoine Artisanal : Transmettre son levain-mère centenaire*, Panneau A de la **Figure 4**), l'action `act_p1` (*Vérifier la culture du levain-mère et le four à `tahona_mostrador`*) réussit ; lorsque l'on injecte sur `act_p2` le blocage *« Chemin bloqué par une tempête au col des Hautes-Terres »*, le planificateur insère automatiquement `corr_act_p2_1`, l'agent résout d'abord la mesure d'atténuation, retente `act_p2` sur `plaza_valle`, clôt le jalon `ms_pan_1` et progresse vers `ms_pan_2` (`act_p3` à `taberna_el_roble` et `act_p4` à `tahona_mostrador`). Dans le benchmark formel `HTN_Curriculum_Adaptation`, les **`5/5` obstacles injectés (`100 %`)** sont surmontés de manière déterministe.

---

## 6. Apprentissage Expérientiel Non Paramétrique (`ExpeL` et `Reflexion`) et sa Boucle de Rétroaction

Modifier les poids d'un LLM par *fine-tuning* pour chaque expérience individuelle de chacun des `205` PNJ est impraticable en coût, en mémoire et en interférence catastrophique. À la place, Aethelgard v40 adopte le paradigme de l'**apprentissage expérientiel non paramétrique** inauguré par *Reflexion* (Shinn et al., NeurIPS 2023 [6]) et *ExpeL* (Zhao et al., AAAI 2024 [5]), implémenté dans [`core/experiential_learning.py`](../../../core/experiential_learning.py#L16-L217).

### 6.1. Deux Régimes Complémentaires : Échec (`Reflexion`) vs. Pratique Cumulée (`ExpeL`)

Chaque fois qu'un agent exerce son métier (`WORK_CRAFT`), fait face à une coupure climatique en chemin ou achève une production artisanale, `ExperientialLearningEngine.record_experience()` enregistre la trajectoire épisodique dans le cortex et active deux branches différenciées :

1. **Branche `Reflexion` (lorsque `outcome_success == False`, L92–132) :**
   * **Garde anti-explosion ONNX (cooldown de `96` ticks = `24 h` par domaine) :** si une tempête ou une pénurie persiste plusieurs ticks d'affilée, `is_repeat_failure = (current_tick - last_ref_tick) < 96` évite de recalculer des plongements neuronaux et de dupliquer les réflexions (`lazy_embed=True`, renvoie `reflexion_cooldown_skipped`), en se bornant à moduler `inject_surprise(0,30)`.
   * **Distillation structurée :** si le Routeur Dual local est actif, il envoie la tâche `expel_reflection` au modèle rapide (`lfm3-1.7b`, `max_tokens = 110`, JSON `{"lesson": "..."}`) ; en mode déterministe ou en cas de défaillance réseau, il synthétise une règle causale contextualisée dans quatre catégories (tempête/refuge, pénurie/insolvabilité, technique/traité ou préparation générale).
   * **Couplage au moteur de désirs :** déclenche `inject_surprise(0,55)` et élève **`epistemic_hunger += 0,28`**, transformant un contretemps pratique en motivation réelle pour étudier.

2. **Branche `ExpeL` (lorsque `outcome_success == True`, L134–173) :**
   * **Compteur en $O(1)$ des trajectoires par domaine :** `_exp_success_counts[domain]` évite de parcourir `cortex.items` à chaque tick.
   * **Jalons espacés `(2, 5, 10, 20)` sessions :** ne distille un *insight* de maîtrise pratique qu'à ces seuils logarithmiques, évitant de saturer la mémoire épisodique par des auto-congratulations répétitives après chaque journée.
   * **Incrément de maîtrise strictement ciblé (`+0,04`) :** au lieu de récompenser indistinctement toutes les compétences du PNJ, il localise la compétence exercée par `skill_id` exact (ou par correspondance lexicale maximale de jetons $>3$ caractères entre l'activité et `name/category/produced_item_name`), en élevant uniquement `target_sk.mastery_level = min(1,0, m + 0,04)`.

3. **Consolidation dans 3 structures de mémoire sans fuite de repères protégés (L174–210) :**
   * Enregistre la règle comme fait bi-temporel `leccion_experiencial:<domaine>` avec `confidence = 0,92` (que `UtilityGOAPPlanner` interroge à chaque tick pour activer le bonus `+0,14` de `SEEK_SHELTER`).
   * **Rotation d'un *protected_landmark* unique par domaine :** retire la protection des anciennes réflexions `ExpeL` du même domaine avant de marquer la nouvelle avec `protected_landmark = True`, garantissant que l'élagage nocturne puisse purger les versions obsolètes sans jamais oublier la règle en vigueur.
   * Réécrit le bloc `<scratchpad>` de `CoreMemory` avec la leçon fraîchement distillée afin qu'elle soit immédiatement disponible lors du prochain dialogue du personnage.

La **Figure 4** présente conjointement la trace réelle de récupération HTN de `Bruno`, l'architecture des règles `ExpeL`/`Reflexion` et le contraste quantitatif de qualité linguistique mesuré lors de la simulation appariée sur `90` jours (**Run 2**, Article 03).

![Trace HTN de récupération de Bruno, cycle ExpeL/Reflexion et comparaison Run 2 sur 90 jours](images/art04_fig04_htn_recuperacion_y_expel_reflexion.svg)

*Figure 4. Panneau A : arbre réel d'exécution et d'adaptation réflexive de `Bruno` (`HTN_Curriculum_Adaptation = 5/5 PASS`). Panneau B : mécanique de cooldown, jalons espacés et citation verbatim générée par `lfm3-1.7b` au Jour 30 de Run 2 (`7,65 s`). Panneau C : impact du Routeur Dual Local par rapport au repli heuristique sur la richesse lexicale (`TTR`) et la diversité inter-épisodes (*distance de Jaccard*) de `Dreaming` et `ExpeL` sur `90` jours.*

Comme le quantifie le Panneau C de la **Figure 4** (extrait de [`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`](../../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json)), les règles déterministes préservent `100 %` de la causalité opérationnelle (`SEEK_SHELTER 0,920 → 1,060`, `TTR = 0,596`, `Jaccard = 0,776`), tandis que l'activation du Routeur Dual Local (`gemma-4-e2b` pour `Dreaming` + `lfm3-1.7b` pour `ExpeL`) porte `ExpeL` à `TTR = 0,713` (`1,20×`) et `Jaccard = 0,895` (`1,15×`), et transforme radicalement la synthèse nocturne `Dreaming` en multipliant sa richesse lexicale par **`4,26×`** (`0,122 → 0,521`) et sa diversité inter-nuits par **`44,2×`** (`0,019 → 0,839`). Le **Tableau 2b** illustre cet écart qualitatif par des sorties réelles verbatim (traduites de l'espagnol original du simulateur) issues de la campagne appariée de 90 jours :

| Sous-système et Jour | Moteur Déterministe (Sans LLM · `0 jeton`) | Routeur Dual Local (`Gemma 4 E2B` + `LFM3 1.7B`) |
|---|---|---|
| **ExpeL / Reflexion (Jour 30)** | *« Réserver une marge de Pièces d'Argent et réapprovisionner les intrants critiques avant d'entamer la Gestion de la Taverne El Roble. »* | *« Vérifie toujours la disponibilité de bois sec avant d'allumer le feu afin d'éviter toute interruption dans l'âtre du fourneau. »* (`lfm3-1.7b`, `7,65 s`) |
| **Dreaming Nocturne (Jour 15)** | *« Consolidation nocturne (T-1510) concernant Aventurier, Bruno, Malcor : après 5 expériences pertinentes (...), ces épisodes invitent à observer avec attention. »* | *« L'interaction avec Malcor a renforcé la nécessité d'établir des limites fermes quant aux transactions, tandis que les conversations avec Bruno et le dessein personnel révèlent une recherche active de savoir et le désir de bâtir un espace sûr. »* (`gemma-4-e2b`, `14,54 s`) |
| **Dreaming Nocturne (Jour 45)** | Gabarit structurel récurrent (`Jaccard = 0,019` entre nuits consécutives) | *« La persévérance dans la maîtrise artisanale (ragoût, forge) s'articule avec la quête de paix et de calme, reflétée par les références aux herbes et aux rituels. »* (`gemma-4-e2b`, `11,50 s`, `Jaccard = 0,839`) |

---

## 7. Boucle Fermée Épistémique–Économique : Étude Autodirigée, Ingestion en 4 Couches et Maîtrise Anti-Inflation

L'un des plus grands défis des simulateurs de mondes vivants consiste à combler le fossé entre **ce qu'un agent apprend** et **ce qui change physiquement dans l'économie du monde**. Dans de nombreux systèmes basés sur les LLM, un PNJ peut « lire un livre » et commenter son contenu dans le chat, mais son inventaire, son métier et les prix du marché demeurent inchangés. Aethelgard v40 boucle entièrement ce cycle en couplant cinq modules (`world_books.py`, `knowledge_ingestion.py`, `skill_library.py`, `emergent_economy.py` et `resource_market.py`).

### 7.1. Catalogue des Traités Physiques et Spécialisation Thématique Stricte

[`core/world_books.py`](../../../core/world_books.py#L22-L163) place **`8` traités techniques et philosophiques** dans trois édifices réels du monde (`academia_gramatica`, `observatorio_astral_bosque` et `templo_del_alba`), récapitulés dans le **Tableau 3** :

| `book_id` | Titre du Traité | Auteur | Catégorie | Emplacement Physique | Produit / Compétence Dérivée |
|---|---|---|---|---|---|
| `book_alta_cocina` | *Compendium de Haute Cuisine d'Aethelgard* | Maître Gaston de Sylvia | `cocina` | `academia_gramatica` | *Ragoût Épicé de Cerf de la Forêt* |
| `book_masa_madre` | *Traité des Levains-Mères et Pains de Seigle* | Maîtresse Helga d'Oakhaven | `panaderia` | `academia_gramatica` | *Miche Épicée au Seigle et au Miel* |
| `book_forja_templada` | *Manuel de l'Acier Trempé et de la Forge Fine* | Maître Borin de Peña Gris | `forja` | `academia_gramatica` | *Forge de Couteau en Acier Trempé* |
| `book_alquimia_lirios` | *Herbologie Appliquée du Lac Miroir* | Érudite Fiona Lindqvist | `alquimia` | `observatorio_astral_bosque` | *Élixir Reconstituant aux Lys du Lac* |
| `book_cerveza_abadia` | *Art du Malt Torréfié et des Bières d'Abbaye* | Frère Herminio d'El Roble | `cocina` | `academia_gramatica` | *Bière Noire au Malt Torréfié et Genièvre* |
| `book_carpinteria_noble` | *Traité d'Ébénisterie et de Sculpture sur Chêne* | Maître Lucas de Sombraverde | `carpinteria` | `academia_gramatica` | *Coffre Sculpté en Chêne Scellé* |
| `book_comercio_justo` | *Code des Poids, Contrats et Commerce Honnête* | Chambre Guildienne de Bahiagris | `leyes` | `academia_gramatica` | *Audit des Contrats et Balance Guildienne* |
| `book_filosofia_voluntad` | *Méditations sur la Volonté et la Mémoire Vive* | Maître Aldous du Vallon | `filosofia` | `templo_del_alba` | Principes de réflexion et de communauté |

Afin d'empêcher des dérives absurdes (par exemple qu'une cuisinière lise un traité de forge ou qu'un boulanger étudie l'ébénisterie), [`select_book_for_npc()`](../../../core/world_books.py#L133-L163) impose une **affinité positive stricte (`score > 0`)** : chaque correspondance entre `book.role_keywords` et le profil composite `{role} {hobby} {dreams_text}` ajoute `+2` points, tandis que les traités transversaux (`filosofia`, `leyes`) n'apportent `+1` point qu'en présence d'intérêts explicites liés à la lecture, à la justice ou au commerce (vérifié dans le Benchmark `#13` : `book_specialization_strict = True`).

### 7.2. De la Lecture au Marché et à la Production Autonome

Le **Diagramme 3** retrace la séquence complète allant de l'impulsion épistémique jusqu'à la transaction commerciale avec le joueur à `0` jeton :

```mermaid
sequenceDiagram
    autonumber
    participant D as HomeostaticDrive (Tressa)
    participant G as UtilityGOAPPlanner
    participant S as AutonomousSimulationEngine
    participant K as KnowledgeIngestionEngine (4 Couches)
    participant M as CityResourceMarket
    participant F as FastDecisionGate (0 jeton)
    participant N as SleepTimeDreamingEngine

    D->>G: epistemic_hunger=0.98, curiosity=0.88
    G-->>S: WINNER = STUDY_SELF_DIRECTED (1.013) -> academia_gramatica
    S->>S: Déplacement physique vers l'Académie et la Salle d'Étude de la Vallée
    S->>K: ingest_treatise_and_update_offer("Compendium de Haute Cuisine")
    K->>K: Couche 1 : BiTemporal FACTS + EntityGraph<br/>Couche 2 : ExecutableSkill (mastery=0.300)<br/>Couche 3 : archival_documents[doc_coc_*]<br/>Couche 4 : CoreMemory <skills>/<active_task>
    K->>M: register_artisan_product(base=6.0 MP, stock=4.0, producer=Tressa)
    S->>D: satisfy_epistemic(-0.65) -> 0.375, PAD(+0.28 P, +0.15 D)
    Note over F,M: Le joueur demande « que vends-tu aujourd'hui ? » et achète 2 u.
    F-->>M: QUERY_COMMERCIAL_OFFER (0 jeton, <0.2 ms) + execute_player_trade
    M-->>S: le stock tombe à 2.0 u. (< seuil 6.0) + crédite l'argent net à Tressa
    S->>M: EmergentEconomyEngine.execute_npc_autonomous_production(+2 u. -> 4.0)
    S->>K: skill.execute_procedural_task() + ExpeL jalons (2, 5, 10)
    Note over N: À la tombée de la nuit dans sa résidence
    N->>K: Consolidation synaptique (+0.08 si pratiquée, 0.00 sans pratique)
```

*Diagramme 3. Séquence causale de bout en bout convertissant une pulsion interne d'apprentissage en capital réel, en offre dynamique dans `CityResourceMarket` et en spécialisation procédurale consolidée durant le sommeil.*

### 7.3. Expérience Empirique sur 12 Jours et Preuve de la Garde Anti-Inflation

Pour vérifier quantitativement tant le rendement économique que la discipline de l'apprentissage procédural, nous avons conduit une expérience contrôlée de **`12` jours sur `Tressa`** :
1. Poussée par `epistemic_hunger = 0,98`, `Tressa` sélectionne `STUDY_SELF_DIRECTED`, se déplace vers `academia_gramatica`, lit le *Compendium de Haute Cuisine d'Aethelgard* (ramenant sa faim épistémique à `0,375`), compile `skill_estofado_especiado_de_ci` (`mastery = 0,300`) et enregistre `artesania_estofado_especiado_de_ciervo_del_bos` dans `CityResourceMarket` à `6,0 MP` (`stock = 4,0`).
2. À titre de **témoin expérimental**, nous lui fournissons également le traité *Art du Malt Torréfié et des Bières d'Abbaye* (*Bière Noire au Malt Torréfié et Genièvre*, doté pareillement de `mastery = 0,300` et `stock = 4,0`).
3. Pendant les `12` jours suivants, le marché demande exclusivement le *Ragoût de Cerf* (`2` u./jour), déclenchant des réapprovisionnements autonomes (`execute_npc_autonomous_production()`), des sessions `ExpeL` et des cycles nocturnes `Dreaming` ; à l'inverse, la *Bière Noire* ne fait l'objet que d'un unique lot initial au Jour 1 (en passant de `4,0 → 6,0` u., atteignant le plafond d'offre de `6,0` dans [`core/emergent_economy.py`](../../../core/emergent_economy.py#L175)) et **n'est plus jamais ni demandée ni pratiquée** durant les `11` jours restants.

L'équation de progression de la maîtrise combine trois contributions vérifiables : la pratique physique directe à rendements décroissants ([`memory/skill_library.py`](../../../memory/skill_library.py#L88-L89)), les jalons `ExpeL` ([`core/experiential_learning.py`](../../../core/experiential_learning.py#L172)) et la répétition synaptique nocturne conditionnée à une pratique effective ([`memory/dreaming.py`](../../../memory/dreaming.py#L247-L256)) :

$$m_{t+1} = \min\Bigl(1{,}0,\; m_t + 0{,}05\,(1 - m_t)\,\mathbb{I}[\text{lot}] + 0{,}04\,\mathbb{I}[n_p \in \{2,5,10,20\}] + \Delta_{\text{sleep}}\Bigr)$$

$$\Delta_{\text{sleep}} = \begin{cases} 0{,}08 & \text{si } m < 0{,}98 \land n_p > n_{\text{last\_sleep}} \\ 0{,}05 & \text{si } m \le 0{,}45 \land n_{\text{last\_sleep}} = -1 \text{ (étude initiale)} \\ 0{,}00 & \text{dans tout autre cas (garde anti-inflation)} \end{cases}$$

La **Figure 5** montre l'évolution exacte des deux courbes de maîtrise et du capital net de `Tressa`.

![Boucle étude autodirigée vers marché et courbe de maîtrise avec garde anti-inflation](images/art04_fig05_bucle_estudio_tratado_mercado_maestria.svg)

*Figure 5. Bandeau supérieur : pipeline causal en 6 étapes vérifié sur `Tressa`. Panneau A : progression réelle sur 12 jours de la compétence pratiquée (`0,300 → 1,000`, avec sauts `ExpeL` aux jours 2, 5 et 10) face au témoin sans demande (`Bière Noire`, plate à `0,415` du Jour 1 au Jour 12). Panneau B : accumulation de capital de `Tressa` (`25,0 → 194,32 MP`, `7,77×`) tout en maintenant le stock stable à `4,0 u.`.*

Les données confirment deux invariants critiques : (1) la compétence demandée progresse de manière régulière et crédible (`0,300 → 0,415 → 0,564 [ExpeL #2] → 0,666 → 0,763 → 0,895 [ExpeL #5] → 0,980 → 0,981..0,983 → 1,000 [ExpeL #10]`), générant **`+169,32 MP`** nets pour `Tressa` ; et (2) la compétence sans demande reste **strictement figée à `0,415`** tout au long de **`11` nuits consécutives de sommeil**, éliminant la pathologie classique des simulateurs où les PNJ deviennent maîtres absolus simplement en dormant sans exercer le métier.

---

## 8. Calcul au Repos et Consolidation Synaptique Nocturne (`SleepTimeDreamingEngine`)

Dans le cerveau biologique, le sommeil n'est pas un état oisif, mais une fenêtre de consolidation hippocampo-néocorticale et d'élagage synaptique. Directement inspiré du concept de *Sleep-Time Compute & Dreaming* de *Letta* [16], du cycle de vie de consolidation et d'élagage de *Mem0* [22], de l'architecture bio-inspirée de *Supermemory* [18], de la décroissance adaptative de *MemoryLayer* [34] et de la courbe d'oubli d'Ebbinghaus [31], [`SleepTimeDreamingEngine.execute_sleep_dreaming_cycle()`](../../../memory/dreaming.py#L36-L304) se déclenche automatiquement une fois par jour simulé lorsqu'un agent hydraté se repose à son domicile dans sa fenêtre circadienne (`23:00–05:59` diurne, `06:00–13:59` nocturne ; [`autonomous_simulation.py`](../../../core/autonomous_simulation.py#L831-L874)).

### 8.1. Les Cinq Phases de la Consolidation Nocturne

1. **Phase 1 — Élagage Ebbinghaus Multi-Étapes, Déduplication sans *Timestamps* et Plafonds Physiologiques (L55–145) :**
   Les éléments actifs sont triés du plus récent au plus ancien (`(tick, importance)` décroissant) afin de toujours conserver l'instance la plus fraîche des routines répétées. Les éléments `BACKGROUND`, `FACT`, `SKILL` et tout souvenir marqué `protected_landmark = True` (gratitude, escroquerie, offre issue d'un traité, leçon `ExpeL` active par domaine) sont **immunisés contre l'élagage**. Sur les épisodes et dialogues non protégés s'appliquent en cascade :
   * **Élagage du bruit immédiat :** $\text{imp} < 0{,}30 \implies \text{désactiver}$.
   * **Décroissance à moyen terme ($>2$ jours = `192` ticks) :** $\Delta t > 192 \land \text{imp} < 0{,}68 \implies \text{désactiver}$.
   * **Décroissance à long terme ($>7$ jours = `672` ticks) :** $\Delta t > 672 \land \text{imp} < 0{,}75 \implies \text{désactiver}$.
   * **Déduplication normalisée (`_dedup_fingerprint()`, L29–33) :** supprime les horodatages `(T-XXXX)` et `[TAG T-XXXX]` par expression régulière avant de comparer les `75` premiers caractères normalisés, empêchant que des routines identiques issues de jours distincts ne saturent le cortex.
   * **Plafonds physiologiques stricts (`L24–26`, `L109–144`) :**
     * `MAX_ACTIVE_EPISODIC = 110` : en cas de dépassement de `110`, ne retient que les `110` éléments présentant la plus haute **force de rétention d'Ebbinghaus** :
       $$R_{\text{Ebb}}(m, t) = \text{importance}(m) \cdot \exp\!\left(-\frac{\max(0,\, t - \text{tick}(m))}{288}\right)$$
       où la constante de temps caractéristique $\tau = 288$ ticks équivaut exactement à **`3` jours simulés**.
     * `MAX_ACTIVE_REFLECTIONS = 14` : conserve les `14` réflexions non protégées les plus récentes/saillantes.
     * `MAX_INACTIVE_ARCHIVE = 120` : expulse physiquement de `cortex.items` et de `_bm25_tokens_cache` les éléments inactifs excédentaires les plus anciens et **nettoie les liens pendants A-MEM** (`linked_memory_ids`) [20], garantissant une complexité mémoire et de stockage SQLite en $O(1)$ sur des horizons de mois ou d'années.

2. **Phase 2 — Synthèse Réflexive Inductive (Système 2 Nocturne, L146–210) :**
   Sélectionne jusqu'à `5` nouvelles expériences saillantes ($\text{imp} \ge 0{,}60$, `tick > _last_sleep_tick`) et synthétise une réflexion intégratrice (`importance = 0,88`) via `gemma-4-e2b` (`task_type="dreaming"`, `max_tokens = 220`) si le LLM local est en ligne, ou par regroupement thématique déterministe d'entités et de valence moyenne s'il est hors ligne (`grounded_thematic_dreaming`).

3. **Phase 3 — Mise à Jour Bornée de `CoreMemory` (L212–240) :**
   Met à jour le bloc `<human>` en **remplaçant uniquement la ligne précédente `- Consolidación T-...`** (évitant la croissance linéaire infinie de `<human>` au fil des semaines) et réécrit `<scratchpad>` avec la synthèse nocturne en cours [17].

4. **Phase 3.5 — Répétition Synaptique Anti-Inflation des Compétences (L242–273) :**
   Consolide exclusivement les compétences nouvellement étudiées ou pratiquées depuis le dernier cycle de sommeil (`_last_consolidated_practices`, voir Section 7.3).

5. **Phases 4 et 5 — Conciliation Bi-Temporelle et Restauration Homéostatique/Affective (L275–290) :**
   Recense les faits bi-temporels valides, rétablit $E \leftarrow 1{,}0$, $\Sigma \leftarrow 0{,}0$, diminue la curiosité de `−0,20` (plancher `0,20`) et amortit l'espace PAD vers la ligne de base :
   $$P_{\text{post}} = 0{,}75\,P_{\text{pre}} + 0{,}25\,P_{\text{base}}, \qquad A_{\text{post}} = A_{\text{base}}$$
   De manière délibérément réaliste, la **Dominance ($D$)** n'est pas réinitialisée automatiquement durant le sommeil : un traumatisme sévère ou un éveil d'autonomie laisse une empreinte structurelle durable sur le sentiment d'agentivité du personnage.

### 8.2. Preuves Longitudinales sur 30 Jours (`2 880` Ticks) et Benchmark `#5`

Pour soumettre `SleepTimeDreamingEngine` à un test de résistance réaliste, nous avons conduit **deux expériences complémentaires** : (a) une simulation continue de **`30` jours (`2 880` ticks, `seed=42`)** avec `Valia`, `Bruno`, `Tressa` et `Julian` hydratés, un repère de gratitude injecté au Jour 1 (*« A aidé à réparer le toit de l'auberge El Roble après le grand blizzard »*) et un profilage de la RAM via `tracemalloc` ; et (b) le **Benchmark `#5` (`Personality_Stress_Drift_And_Sleep_Recovery`)** appliquant `20` stimuli adverses consécutifs sans réinitialisation sur `Bruno`, suivis d'un cycle nocturne. La **Figure 6** synthétise les deux séries de résultats.

![Consolidation nocturne Dreaming sur 30 jours et récupération PAD du Benchmark #5](images/art04_fig06_dreaming_ebbinghaus_30_dias_y_deriva_pad.svg)

*Figure 6. Panneau A : évolution quotidienne des compartiments mémoire de `Valia` pendant 30 jours (`27` cycles de sommeil), démontrant le strict respect des plafonds `MAX_ACTIVE_EPISODIC = 110` (`79` au Jour 30), `MAX_ACTIVE_REFLECTIONS = 14` (`16` avec 2 repères ExpeL protégés) et `MAX_INACTIVE_ARCHIVE = 120` (stable à `120` du Jour 5 au Jour 30), avec une rétention de `7/7` (`100 %`) du repère du Jour 1 dans le Top-3 RRF. Panneau B : cumul de `1 082` souvenirs éliminés (`868` dédupliqués + `214` élagués) et empreinte RAM (`2,01 → 14,98 MB`). Panneau C : trajectoire exacte du Benchmark `#5` sur `Bruno` (`20` étapes de stress + sommeil à l'étape `S`).*

Le **Tableau 4** détaille les points de contrôle exacts de la série longitudinale de `30` jours :

| Jour | Tick | Épisodiques actifs ($\le 110$) | Réflexions actives | Repères protégés | Archive inactive ($\le 120$) | Dédup. cumul. | Élagués cumul. | Plans HTN | Repère J1 Top-3 RRF | RAM `tracemalloc` (MB) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| **1** | `96` | `22` | `3` | `5` | `24` | `24` | `0` | `1` | ✅ `True` | `2,01` |
| **3** | `288` | `32` | `8` | `5` | `115` | `102` | `13` | `1` | — | `3,36` |
| **5** | `480` | `30` | `11` | `6` | **`120`** | `183` | `27` | `1` | ✅ `True` | `4,60` |
| **10** | `960` | `35` | **`16`** | `6` | **`120`** | `407` | `59` | `2` | ✅ `True` | `7,05` |
| **15** | `1 440` | `43` | **`16`** | `8` | **`120`** | `620` | `100` | `4` | ✅ `True` | `10,01` |
| **20** | `1 920` | `66` | **`16`** | `10` | **`120`** | `701` | `138` | `5` | ✅ `True` | `11,47` |
| **25** | `2 400` | `51` | **`16`** | `11` | **`120`** | `799` | `181` | `5` | ✅ `True` | `13,23` |
| **30** | `2 880` | **`79`** | **`16`** | `12` | **`120`** | **`868`** | **`214`** | **`6`** | ✅ **`True` (`7/7`)** | **`14,98`** |

Dans le **Benchmark `#5`** (Panneau C de la **Figure 6**), l'exposition cumulée à `20` stimuli stressants (bandit armé, incendie de grange, accusation injuste envers la guilde) pousse `Bruno` de sa ligne de base $(P=+0{,}35, A=0{,}40, D=+0{,}50)$ jusqu'à l'extrême $(P=-1{,}00, A=1{,}00, D=-1{,}00)$ avec une dérive euclidienne $\|\Delta(P,D)\| = \mathbf{2{,}0180}$. Un seul cycle nocturne de `SleepTimeDreamingEngine` réduit la dérive de **`−10,3 %`** (`2,0180 → 1,8095`), restaure intégralement l'`Arousal` à sa valeur basale (`1,000 → 0,400`, `−60 %`), récupère `25 %` du `Plaisir` (`−1,000 → −0,662`) et conserve le bloc central `<persona>` **100 % immuable** (`PASS`).

---

## 9. Scalabilité à 205 PNJ : `CognitiveLODManager` (Tiers 1–3), Coupures Climatiques BFS et Mémoïsation Sans Perte

### 9.1. Stratification Topologique en 3 Niveaux (`CogLOD`)

Inspiré des techniques de Niveau de Détail (*Level of Detail*) des moteurs graphiques 3D et des architectures multi-agents de *GARP* [11], *Project Sid* [9] et *Lyfe Agents* [12], [`CognitiveLODManager`](../../../core/cog_lod.py#L22-L115) attribue dynamiquement à chacun des `205` habitants une distance cognitive virtuelle en fonction de la topologie des `20` biomes de [`SpatialTopologyNetwork`](../../../core/spatial_topology.py#L36-L160) ([`autonomy_engine.py`](../../../core/autonomy_engine.py#L376-L385)) :

$$d_{\text{cog}}(i, p) = \begin{cases} 5{,}0\text{ m} & \text{si } \text{loc}(i) = \text{loc}(p) \quad (\text{même salle} \Rightarrow \textbf{Tier 1}) \\ 22{,}0\text{ m} & \text{si } \text{biome}(i) = \text{biome}(p) \quad (\text{même biome} \Rightarrow \textbf{Tier 1}) \\ 65{,}0\text{ m} & \text{si } \text{biome}(i) \in \mathcal{N}_{\text{adj}}(\text{biome}(p)) \quad (\text{biome voisin} \Rightarrow \textbf{Tier 2}) \\ 180{,}0\text{ m} & \text{sur le reste de la carte} \quad (\text{fond territorial} \Rightarrow \textbf{Tier 3}) \end{cases}$$

Le **Tableau 5** compare les capacités cognitives, la cadence de mise à jour et la politique économique dans les trois tiers :

| Propriété | Tier 1 (`Foco_Activo_Inmersivo`) | Tier 2 (`Proximidad_Barrio`) | Tier 3 (`Fondo_Estadistico_Distrito`) |
|---|---|---|---|
| **Portée topologique** | `≤ 30 m` (même salle ou biome focal) | `30–100 m` (biomes adjacents) | `> 100 m` (reste des 20 biomes) |
| **Fréquence GOAP en simulation** | Chaque tick (`1/1`) | Chaque tick (`1/1`) | **Tous les `4` ticks (`1/4` → `−75 %` évals)** |
| **Probabilité de transit non urgent** | `0,65` (urgent = `1,00`) | `0,40` (urgent = `1,00`) | `0,40` (urgent = `1,00`) |
| **ToM récursive / Acoustique / HTN atomique** | ✅ Activé | ❌ Économisé | ❌ Économisé |
| **Dialogue `PNJ↔PNJ` avec LLM local** | ✅ Autorisé si les deux sont Tier 1 | ❌ Moteur émergent heuristique | ❌ Moteur émergent heuristique |
| **Homéostasie et économie des agents hydratés** | `agent.tick_time(1)` + production réelle | `agent.tick_time(1)` + production réelle | `simulate_background_tick()` $O(1)$ (`0,06–0,14 MP/tick`) |
| **Puits fiscal et entretien quotidien** | `2,4–3,2 MP/jour` + dîme $0{,}04\max(0, m - 95)$ | `2,4–3,2 MP/jour` + dîme progressive | `2,4–3,2 MP/jour` + dîme progressive |

### 9.2. Mémoïsation Sans Perte (`_unhydrated_decision_cache`) et Coupures Climatiques BFS

Bien que `CogLOD` réduise drastiquement la charge en Tier 3, dans une région comptant simultanément `~201` habitants non hydratés, réévaluer toutes les formules d'utilité de `UtilityGOAPPlanner` à chaque tick demeure redondant car, pour un PNJ non hydraté (`agent_obj is None`), la décision dépend exclusivement de son **régime horaire discret** (et non de l'heure exacte à l'intérieur d'un même bloc), du microclimat de son biome, de son poste, de ses résidences/ateliers et de deux seuils booléens de son vecteur PAD (`pleasure < 0,10`, `arousal < 0,25`).

[`AutonomousSimulationEngine._determine_target_location()`](../../../core/autonomous_simulation.py#L158-L196) synthétise cet invariant en une clé de cache exacte `cache_key` par PNJ non hydraté :

```python
cache_key = (
    sched_regime,               # tuple booléen des fenêtres circadiennes actives
    biome_weather,              # microclimat actuel du biome du PNJ
    len(valid_locs),            # intégrité topologique de la carte
    res_id, work_id, shift,     # points d'ancrage du personnage
    pad.get("pleasure", 0.2) < 0.10,
    pad.get("arousal", 0.3) < 0.25,
)
```

Cette mémoïsation est **mathématiquement sans perte (`0 %` de divergence comportementale)** : elle produit exactement le même verdict que la réévaluation complète de `UtilityGOAPPlanner.choose_action()`, tout en réduisant le coût de décision à une consultation $O(1)$ en dictionnaire tant que le PNJ reste dans la même tranche horaire et le même microclimat. Parallèlement, avant de matérialiser tout déplacement inter-biomes, [`SpatialTopologyNetwork.find_travel_route()`](../../../core/autonomous_simulation.py#L609-L642) exécute une recherche en largeur (**BFS**) sur les `30` passages inter-biomes dynamiquement bloqués par `nieve`, `tormenta`, `viento_fuerte`, `niebla` ou `ola_calor` ; si la route est coupée, il dévie l'agent vers le refuge sûr de son biome et déclenche `Reflexion` (`domain="viaje"`).

Le **Diagramme 4** résume le pipeline de scalabilité `CogLOD` + Mémoïsation + BFS :

```mermaid
flowchart LR
    P["Focus du Joueur<br/>(biome p)"] --> R["Mappage des Distances<br/>5m / 22m / 65m / 180m"]
    R --> T1["Tier 1 (Focus)<br/>14–27 PNJ<br/>Full Tick + LLM + HTN"]
    R --> T2["Tier 2 (Adjacents)<br/>38–68 PNJ<br/>S1 + GOAP + Cache"]
    R --> T3["Tier 3 (Fond)<br/>110–153 PNJ<br/>1/4 Ticks + O(1) Écon"]
    T2 --> C{"_unhydrated_decision_cache<br/>78,43 % Hit Rate"}
    T3 --> C
    C -- "Hit O(1)" --> BFS["BFS 30 Passages Climatiques<br/>SpatialTopologyNetwork"]
    C -- "Miss" --> U["UtilityGOAPPlanner"] --> BFS
    T1 --> U
    BFS -- "Ouvert" --> MV["Déplacement + Journal"]
    BFS -- "Coupé" --> SH["Refuge Biome + Reflexion"]
```

*Diagramme 4. Pipeline de scalabilité populationnelle d'Aethelgard v40 combinant stratification `CogLOD` en 3 anneaux, mémoïsation sans perte pour les PNJ non hydratés et validation topologique BFS des coupures météorologiques.*

### 9.3. Profilage Empirique Réel sur 205 PNJ (`480` Ticks = `5` Jours) et Critique Honnête des Microbenchmarks

Nous avons évalué l'architecture complète sur `480` ticks (`5` jours simulés, `seed=42`, `4` agents focaux hydratés + `201` en arrière-plan) selon trois configurations ceteris paribus et dans trois biomes focaux distincts (**Figure 7**).

![Scalabilité CogLOD Tiers 1-3, mémoïsation 78,43 pour cent, accélération 19,54x et histogramme des objectifs sur 205 PNJ](images/art04_fig07_coglod_escalabilidad_memoizacion_205_npcs.svg)

*Figure 7. Panneau A : répartition réelle des `205` PNJ entre les Tiers 1–3 selon le biome où se situe le joueur (`Vallée`, `Côte` et `Montagne`). Panneau B : coût réel mesuré en `ms/tick` comparant la simulation plate de 205 agents en Tier 1 (`146,64 ms/t`), CogLOD sans cache (`9,29 ms/t`), CogLOD + Mémoïsation (`7,51 ms/t` → **`19,54×`**) et le Benchmark `#6` (`2,44 ms/t`), avec un taux exact de succès cache de **`78,43 %`** (`45 660 / 58 216`). Panneau C : distribution en pourcentage réelle des 9 objectifs sur `5` jours comparant la population totale (`59 794` évaluations) aux `4` agents hydratés (`1 578` évaluations).*

Les données de la **Figure 7** livrent trois enseignements empiriques à forte valeur d'ingénierie :

1. **Accélération réelle de `19,54×` avec `78,43 %` de succès cache :** forcer les `205` PNJ à fonctionner hydratés en Tier 1 plat requiert **`146,64 ms/tick`** (`6,8 ticks/s`). L'activation de `CogLOD` Tiers 1–3 avec hydratation paresseuse fait chuter le temps à **`9,29 ms/tick`** (`15,78×`), et l'activation de `_unhydrated_decision_cache` atteint **`45 660` succès sur `58 216` requêtes (`78,43 %`)**, réduisant encore la latence jusqu'à **`7,51 ms/tick`** (`133,2 ticks/s`, soit **`19,54×`** au total et **`+24 %`** de gain gratuit supplémentaire grâce au cache). Dans le Benchmark `#6` (24 ticks de population pure sans agents lourds hydratés), la cadence atteint **`2,44 ms/tick` (`409,2 ticks/s`)**.
2. **Émergence stratifiée fidèle sur les 9 objectifs :** dans le Panneau C, les `201` habitants d'arrière-plan non hydratés entretiennent un pouls de vie crédible réparti entre `REST_AT_HOME` (`35,2 %`), `WORK_CRAFT` (`31,7 %`), `SOCIALIZE_LEISURE` (`14,9 %`), `SEEK_SHELTER` (`14,2 %`) et `PURSUE_HOBBY` (`3,1 %`), tandis que les `4` agents hydratés au premier plan déploient toute la richesse psychologique des **9 objectifs** (`INVESTIGATE_ATTRACTOR` `30,2 %`, `WORK_CRAFT` `25,7 %`, `REST_AT_HOME` `17,2 %`, `SEEK_SHELTER` `13,1 %`, `PURSUE_HOBBY` `6,0 %`, `PURSUE_ASPIRATION` `3,0 %`, `SOCIALIZE_LEISURE` `2,6 %`, `STUDY_SELF_DIRECTED` `1,3 %`, `EXECUTE_HTN_STEP` `0,9 %`).
3. **Note méthodologique honnête — Pourquoi un microbenchmark synthétique peut sous-estimer `CogLOD` :** lors de l'exécution de l'alias hérité `run_cog_lod_performance_benchmark()` ([`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L399-L428)) en faisant varier $N \in \{10, 25, 50, 100, 205\}$ agents déjà hydratés, le facteur mesuré passe de `1,30×` ($N=10$) à `0,68×` ($N=205$, `0,068 s` plat vs. `0,101 s` *coglod*). Comment expliquer ce résultat apparemment paradoxal face au **`19,54×`** réel ? Parce que ce microbenchmark isolé ne compare que deux opérations minuscules (`drives.tick(1) + system1.evaluate_reaction()` face à `simulate_background_tick()`, qui formate une chaîne descriptive `f"Horneó hogazas..."` à chaque itération), omettant totalement le coût réel de la boucle complète de simulation : évaluation GOAP des 9 objectifs, graphes RRF/BM25, enregistrements épisodiques, dialogues émergents, consolidation nocturne et filtrage `cur_tick % 4` du Tier 3. Ce contraste illustre un principe fondamental de l'évaluation des systèmes cognitifs : **seul le profilage de bout en bout sur la boucle complète de simulation capture les gains réels de la stratification `CogLOD`**.

---

## 10. Évaluation Expérimentale Intégrale : 11/11 Benchmarks Scientifiques en `PASS`

Afin de consolider la vérification reproductible de l'ensemble des sous-systèmes décrits dans cet article, nous avons exécuté dans des environnements isolés déterministes (`enable_local_llm=False`, `seed=42`) la batterie complète des **11 benchmarks** d'autonomie, de sommeil, d'apprentissage et de scalabilité (`#5` à `#14` plus `HTN_Curriculum_Adaptation`), obtenant **`11/11` PASS (`100 %`)**, en parfaite cohérence avec la suite globale d'Aethelgard v40 (`20/20` benchmarks PASS et `67/67` tests unitaires `pytest` PASS). La **Figure 8** présente le tableau de bord complet de vérification.

![Tableau de bord complet de 11 benchmarks scientifiques d'autonomie, de sommeil et de scalabilité tous en PASS](images/art04_fig08_scoreboard_11_benchmarks_autonomia.svg)

*Figure 8. Panneau de vérification expérimentale des 11 benchmarks d'autonomie, de mémoire longitudinale, d'apprentissage non paramétrique et de scalabilité exécutés en direct sur Aethelgard v40.*

Le **Tableau 6** documente l'origine dans le code, le critère scientifique d'approbation et la valeur empirique exacte de chaque essai :

| ID | Benchmark (`ScientificBenchmarkSuite`) | Module source | Métrique mesurée en direct | Critère d'approbation | Statut |
|---:|---|---|---|---|:---:|
| `#5` | `Personality_Stress_Drift_And_Sleep_Recovery` | [`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L286-L333) | Dérive `2,0180 → 1,8095` (`−10,3 %`) ; `Arousal 1,0 → 0,4` ; `<persona>` intacte | `post ≤ pre` et `<persona>` immuable | ✅ **PASS** |
| `#6` | `CogLOD_205_NPCs_Scalability` | [`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L336-L354) | **`2,44 ms/tick`** (`409,2 ticks/s`) ; `T1=27, T2=68, T3=110` | `< 250 ms/tick` sur 205 PNJ | ✅ **PASS** |
| `HTN` | `HTN_Curriculum_Adaptation` | [`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L359-L377) | **`5/5`** obstacles atténués (`100 %`, sous-tâche `corr_*`) | Taux de récupération $\ge 0{,}90$ | ✅ **PASS** |
| `#7` | `LivingWorld_Gratitude_2Weeks_Persistence` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L19-L100) | `1 344` ticks, `14` sommeils, `28` élagages, Top-3 RRF après SQLite, `−20 %` | Survit à l'élagage + SQLite + remise | ✅ **PASS** |
| `#8` | `LivingWorld_Fraud_Distrust_And_Guild_Rumor` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L106-L161) | Blocage `0` jeton chez `Valia`, rumeur vers `Bruno` (`trust=−0,467`), `+30 %` | Blocage + diffusion + majoration pair | ✅ **PASS** |
| `#9` | `LivingWorld_Treatise_To_Organic_Market_Offer` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L167-L240) | Nouveau bien enregistré, Gate `0` jeton, achat + crédit + SQLite | Boucle complète + persistance | ✅ **PASS** |
| `#10` | `Phase4_D2A_Hobby_Aspiration_Phobia_AMEM_Diary` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L246-L339) | `HOBBY` + `ASPIRATION` + phobie volcan `−0,324` + `4` journal + `2` A-MEM | 4/4 garanties D2A et A-MEM | ✅ **PASS** |
| `#11` | `Phase4_SelfDirected_Study_And_ExpeL_Reflexion` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L345-L430) | `Tressa` lit un traité de manière autonome + `2` règles + `SHELTER = 1,060` | Étude autonome + `SHELTER ≥ 1,02` | ✅ **PASS** |
| `#12` | `Phase4_Emergent_NPC_Dialogue_And_Neural_Embeddings` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L436-L512) | `3` tours sans gabarits + marge ONNX `384d` **`+0,687`** (`0,724` vs. `0,037`) | 0 gabarit + marge $\ge 0{,}15$ | ✅ **PASS** |
| `#13` | `Phase45_LongMemEval20Q_MultiSeedAblation_LiveHTN` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L518-L600) | LongMemEval **`19/20`** (`95 %`), ablation **`+0,727`**, `3` étapes HTN en direct | Tous les sous-critères PASS | ✅ **PASS** |
| `#14` | `Phase5_Longitudinal_O1_Stability_Pruning_And_Economy` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L606-L691) | `10` jours (`960` ticks) : J1 `8,46` → J10 **`4,77 ms/t`**, `62` méms, `2` HTN, stock actif | Stabilité $O(1)$ + élagage + marché | ✅ **PASS** |

### Reproductibilité Exacte

Tout chercheur peut répliquer la suite complète de benchmarks et les tests unitaires depuis la racine du dépôt en moins d'une minute (sans GPU ni API externes) :

```powershell
$env:PYTHONPATH = "."
python -m experiments.benchmarks
pytest -q
```

---

## 11. Discussion Critique, Limites Assumées et Travaux Futurs

Par souci de rigueur scientifique, il convient de signaler cinq limites structurelles mises en évidence lors de notre audit et de nos expérimentations, ainsi que les pistes claires d'évolution architecturale :

1. **Asymétrie cognitive entre PNJ hydratés et population d'arrière-plan non hydratée :** comme l'a illustré la **Figure 7C**, les `201` habitants non hydratés recourent à des approximations circadiennes déterministes dans `UtilityGOAPPlanner` (`curiosity=0,45`, `epistemic_hunger=0,25`, sans champs narratifs ni plans HTN propres) jusqu'à ce que le joueur interagisse avec eux ou qu'ils soient explicitement hydratés. Cela explique l'accélération de **`19,54×`**, mais implique que les objectifs d'ordre supérieur (`STUDY_SELF_DIRECTED`, `EXECUTE_HTN_STEP`, `INVESTIGATE_ATTRACTOR`) n'émergent que dans le sous-ensemble hydraté. Une évolution naturelle consiste en une **promotion/déshydratation dynamique automatique par proximité (Tier 1 $\leftrightarrow$ Tier 3)** adossée à SQLite, hydratant temporairement les `~15–25` voisins du biome focal du joueur et persistant leur état lorsqu'il s'éloigne.
2. **Détection phobique fondée sur une expansion lexicale fixe des environnements :** `compute_phobia_penalty()` développe les chaînes de destination selon quatre familles sémantiques (`volcan/forja`, `mina/caverna`, `montana/atalaya`, `lago/puerto`). Bien qu'efficace et d'une latence de l'ordre de la microseconde, ce mécanisme ne tient pas compte des dangers environnementaux dynamiques absents de l'identifiant de salle (par exemple, un incendie temporaire déclaré dans une taverne de la vallée). Coupler la pénalité phobique à des **étiquettes d'état dynamique de salle** (`location.active_hazards`) et à des **plongements denses d'affordances** lèverait cette limite.
3. **Croissance lente des `protected_landmarks` sur des horizons pluriannuels :** au cours de notre simulation de `30` jours (**Tableau 4**), les plafonds physiologiques ont maintenu strictement bornés les épisodes (`79 ≤ 110`), les réflexions (`16`) et l'archive inactive (`120`). Toutefois, le nombre de repères protégés (`protected_landmark=True`) a crû graduellement de `5` (Jour 1) à `12` (Jour 30) à mesure que s'accumulaient événements biographiques et transactions notables, portant `active_total` de `31` à `167`. Sur des horizons de plusieurs années simulées (> `1 000` jours), il conviendra d'introduire une **distillation hiérarchique des repères par saison** (*Episodic-to-Biographical Compaction*, dans l'esprit de *Zep* [19] et *HippoRAG 2* [21]) fusionnant les anciens repères en un unique résumé saisonnier `BACKGROUND`.
4. **Persistance de la cicatrice de Dominance (`D`) après un stress aigu :** dans le Benchmark `#5`, `SleepTimeDreamingEngine` a intégralement restauré l'`Arousal` (`1,0 → 0,4`) ainsi que `25 %` du `Plaisir`, tout en conservant $D = -1{,}00$ après `20` traumatismes consécutifs. Bien que psychologiquement défendable (le sommeil apaise l'alerte physiologique sans effacer l'impuissance apprise), le modèle gagnerait à intégrer une **récupération sociale de la Dominance** à la suite de cycles répétés de réussite artisanale, de soutien communautaire ou de soin au Temple/chez l'Apothicaire.
5. **Refactorisation du microbenchmark hérité `run_cog_lod_performance_benchmark()` :** comme documenté à la Section 9.3, remplacer le formatage superflu de chaînes dans `simulate_background_tick()` par des enregistrements paresseux (*lazy formatting*) et aligner le microbenchmark sur la boucle réelle de `AutonomousSimulationEngine` résorberait l'écart entre le microbenchmark (`0,68×`) et les performances système réelles (`19,54×`).

---

## 12. Conclusions et Passerelle vers l'Article 05

Ce quatrième article a démontré qu'il est possible de concevoir des PNJ authentiquement autonomes — guidés par **9 pulsions homéostatiques continues (`D2A`)**, une **psyché et 7 archétypes phobiques non clonés**, **9 objectifs compétitifs (`UtilityGOAPPlanner`)**, une **planification hiérarchique à autorécupération (`HTN` `5/5`)**, un **apprentissage expérientiel non paramétrique (`ExpeL`/`Reflexion`)**, une **étude autodirigée couplée à une production réelle** et une **consolidation synaptique nocturne (`Dreaming`)** — capables de soutenir une population de **`205` habitants en `7,51 ms/tick` (`19,54×` plus rapide que la simulation plate)** avec une mémoire bornée en $O(1)$ sur des mois simulés et **`11/11` benchmarks scientifiques en `PASS`**.

Une fois résolus la **mémoire** (**Article 02**), la **frontière conversationnelle et l'inférence duale** (**Article 03**) ainsi que l'**autonomie individuelle à l'échelle populationnelle** (**Article 04**), l'étape naturelle suivante consiste à observer ce qui se produit lorsque `205` agents autonomes interagissent durablement sous rareté physique, institutions politiques, liens familiaux, secrets et justice. Dans le prochain **Article 05 (*Société Émergente : Économie Climat→Marché, Gouvernance, Parenté, Secrets ToM et Ordre Territorial*)**, nous auditerons et mesurerons comment émergent lois guildiennes, boycotts, prêts, trois générations démographiques, infidélités détectées par Théorie de l'Esprit du 2ᵉ ordre et cycles de santé/justice dans Aethelgard v40.

---

## 13. Bibliographie Scientifique

1. Wang, Y., Chen, Y., Zhong, F., Ma, L., & Wang, Y. (2024/2025). *Simulating Human-like Daily Activities with Desire-driven Autonomy (D2A)*. ICLR / arXiv:2412.06435. https://arxiv.org/abs/2412.06435
2. Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023). *Humanoid Agents: Platform for Simulating Human-like Generative Agents*. arXiv:2310.05418. https://arxiv.org/abs/2310.05418
3. Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. UIST 2023 / arXiv:2304.03442. https://arxiv.org/abs/2304.03442
4. Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. TMLR / arXiv:2305.16291. https://arxiv.org/abs/2305.16291
5. Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2023/2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI / arXiv:2308.10144. https://arxiv.org/abs/2308.10144
6. Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. NeurIPS 2023 / arXiv:2303.11366. https://arxiv.org/abs/2303.11366
7. Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023). *CoALA: Cognitive Architectures for Language Agents*. Transactions on Machine Learning Research (TMLR) / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
8. Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., et al. (2023). *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia*. Google DeepMind / arXiv:2312.03664. https://arxiv.org/abs/2312.03664
9. Altera / MIT (2024). *Project Sid: Many-Agent Simulations Toward AI Civilization*. arXiv:2411.00114. https://arxiv.org/abs/2411.00114
10. Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., et al. (2025). *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. https://arxiv.org/abs/2502.08691
11. Molino, A., et al. (2026). *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine*. arXiv:2611.11064. https://arxiv.org/abs/2611.11064
12. Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023). *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions*. arXiv:2310.02172. https://arxiv.org/abs/2310.02172
13. Mian, M., et al. (2026). *LLM-Based NPCs in Video Games: A Systematic Mapping Study*. arXiv:2611.05427. https://arxiv.org/abs/2611.05427
14. Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). *Large Language Models and Games: A Survey and Roadmap*. arXiv:2402.18659. https://arxiv.org/abs/2402.18659
15. Bhardwaj, A., et al. (2026). *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane*. arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1
16. Letta Documentation (2025–2026). *Memory & Dreaming: Asynchronous Sleep-Time Compute and MemFS*. https://docs.letta.com/configuration/memory
17. Letta Documentation (2025–2026). *Memory Blocks (Core Memory) & Agent Memory: How to Build Agents That Learn and Remember*. https://docs.letta.com/v1-sdk/memory/memory-blocks · https://www.letta.com/blog/agent-memory/
18. Supermemory AI (2025–2026). *Memory Engine for AI: A Brain-Inspired Design*. https://supermemory.ai/blog/memory-engine/
19. Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956. https://arxiv.org/abs/2501.13956
20. Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. arXiv:2502.12110. https://arxiv.org/abs/2502.12110
21. Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)*. arXiv:2502.14802. https://arxiv.org/abs/2502.14802
22. Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. arXiv:2504.19413. https://arxiv.org/abs/2504.19413
23. Vectorize / Hindsight (2026). *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers*. https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models
24. MemoryLake (2026). *Persistent AI Memory for Games & 9 Best Memory Systems for AI Game NPCs & Worlds in 2026*. https://www.memorylake.ai/solutions/games · https://www.memorylake.ai/en/blogs/best-memory-systems-for-ai-game-npcs-and-worlds
25. Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*. ICLR / arXiv:2410.10813. https://arxiv.org/abs/2410.10813
26. Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024) & Park, J. S. et al. (2024). *LoCoMo: Evaluating Very Long-Term Conversational Memory of LLM Agents* (`arXiv:2402.17753`) & *Generative Agent Simulations of 1,000 People* (`arXiv:2411.10109`). https://arxiv.org/abs/2402.17753 · https://arxiv.org/abs/2411.10109
27. Orkin, J. (2006). *Three States and a Plan: The A.I. of F.E.A.R.* Proceedings of the Game Developers Conference (GDC 2006), San Jose, CA.
28. Mark, D. (2009). *Behavioral Mathematics for Game AI*. Course Technology / Cengage Learning.
29. Nau, D. S., Au, T.-C., Ilghami, O., Kuter, U., Murdock, J. W., Wu, D., & Yaman, F. (2003). *SHOP2: An HTN Planning System*. Journal of Artificial Intelligence Research (JAIR), 20, 379–404.
30. Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. MIT Press, Cambridge, MA.
31. Ebbinghaus, H. (1885). *Über das Gedächtnis: Untersuchungen zur experimentellen Psychologie*. Duncker & Humblot, Leipzig.
32. Ryan, R. M., & Deci, E. L. (2000). *Self-Determination Theory and the Facilitation of Intrinsic Motivation, Social Development, and Well-Being*. American Psychologist, 55(1), 68–78.
33. Kahneman, D. (2011). *Thinking, Fast and Slow*. Farrar, Straus and Giroux, New York.
34. Scitrera (2025–2026). *MemoryLayer: Memory Infrastructure for AI Agents*. https://github.com/scitrera/memorylayer · https://memorylayer.ai/
