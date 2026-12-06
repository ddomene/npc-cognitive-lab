# Article 01 — Architecture Cognitive Découplée pour Mondes Vivants à Grande Échelle : Fondements, Conception et Banc d'Essai Expérimental Aethelgard v40

> ⬅️ [Retour au README principal](../../../README.fr.md) · 📚 [Index de la Série d'Articles](README.md) · ▶️ [Article 02 : Cortex 6-Modal, Bi-Temporel et RRF](02_cortex_6modal_bitemporal_core_memory_rrf.md)  
> 🌐 **Langue / Language:** [🇪🇸 Español](../01_introduccion_arquitectura_cognitiva_desacoplada.md) · [🇬🇧 English](../en/01_introduccion_arquitectura_cognitiva_desacoplada.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../de/01_introduccion_arquitectura_cognitiva_desacoplada.md)
>
> **Série :** NPC Cognitive Lab — Documentation Scientifique Intégrale (Article 01 sur 06)  
> **Version d'architecture auditée :** Aethelgard v40 (Phases 1–8 + Routeur Dual LLM + Blocs d'Optimisation et de Modularisation 1–3)  
> **État de vérification :** `67/67` tests `pytest` au vert · `20/20` benchmarks scientifiques PASS · Données empiriques reproductibles dans [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json)

![Couverture éditoriale d'Aethelgard — Monde vivant couplé à des graphes de mémoire cognitive découplée](../images/fig00_portada_aethelgard.png)

---

## Résumé (*Abstract*)

L'intégration directe de Grands Modèles de Langage (LLM) au sein de personnages non-joueurs (PNJ) de jeux vidéo et de simulations sociales multi-agents se heurte à une limite structurelle bien documentée : l'**amnésie stochastique** et l'**enflure incontrôlée de la fenêtre de contexte** (*context bloat*). Lorsque l'état biographique, relationnel et factuel d'un agent repose exclusivement sur la concaténation d'historiques conversationnels dans le *prompt*, le coût en jetons croît linéairement avec le temps simulé, la précision de récupération se dégrade brutalement à mesure que la fenêtre d'attention se sature, et la latence empêche de faire passer à l'échelle des populations de plusieurs centaines d'habitants sur du matériel grand public.

Ce premier article présente l'architecture globale de **NPC Cognitive Lab (Aethelgard v40)**, un simulateur *local-first* qui **découple entièrement la mémoire persistante, le contrôle opérationnel déterministe et la dynamique socio-économique vis-à-vis de l'inférence du LLM**. Le système réunit : (1) un cortex cognitif unifié à **6 modalités** doté d'un stockage **bi-temporel** (`as_of(tick)`), d'une mémoire centrale auto-éditable (*Core Memory*) et d'une recherche hybride **RRF à 5 canaux** (plongements neuronaux ONNX 384d + Okapi BM25 + *Spreading Activation* + décroissance temporelle + congruence affective PAD + liens associatifs A-MEM) ; (2) une porte de décision sous-milliseconde (**Fast Decision Gate**, `< 1 ms`, `0 jeton`) qui sépare les jugements causaux routiniers du raisonnement délibératif ; (3) un **Routeur Dual de LLM Local** (`google/gemma-4-e2b` + `lfm3-1.7b`) équipé d'une détection anti-*thrashing* et d'E/S HTTP non bloquantes ; et (4) une société vivante de **205 PNJ**, **20 biomes**, **30 passages inter-biomes**, **162 lieux** et **100 parcelles constructibles** régie par une autonomie guidée par les désirs (**D2A + Utility GOAP + HTN + ExpeL/Reflexion**), une stratification **Cognitive LOD (Tiers 1–3)**, une gouvernance émergente, une économie territoriale, une généalogie sur 3 générations, des secrets à **Théorie de l'Esprit du 2ᵉ ordre**, ainsi que des systèmes de santé et de justice régionale.

Dans notre évaluation comparative reproductible s'étendant du **Jour 1 au Jour 91 simulé**, l'architecture découplée maintient une exactitude constante de **100 % (`12/12`)** pour un coût quasiment stable de **`564,9` jetons par requête** au Jour 91, face à l'effondrement du *Full-History Prompt Stuffing* à **25 % (`3/12`)** aussi bien en fenêtre 4K qu'en fenêtre 8K (tandis que l'historique non élagué atteint **`50 359,2` jetons**, soit une **économie de jetons de 98,9 %**). En exécution populationnelle sur processeur grand public, le moteur traite les 205 PNJ en **`1,14 ms/tick`** (population de base) et **`4,7–5,8 ms/tick`** avec agents hydratés, marché et Phases 1–8 actives, tout en conservant une empreinte bornée d'environ **~42 Mo de RAM**.

**Mots-clés :** *Architecture Cognitive Découplée, PNJ Autonomes, Mémoire Bi-Temporelle, Reciprocal Rank Fusion (RRF), Fast Decision Gating, Systèmes Multi-Agents, Théorie de l'Esprit, Simulation Local-First.*

---

## 1. Introduction et Motivation : Le Problème de l'Amnésie Stochastique

Au cours des deux dernières décennies, les PNJ des mondes ouverts se sont appuyés sur des machines à états finis (FSM), des arbres de comportement (*Behavior Trees*) et des scripts à embranchements. Bien que déterministes et rapides, ces approches produisent des agents ontologiquement statiques : incapables d'apprendre un nouveau métier après avoir lu un traité, de se souvenir d'une dette ou d'une escroquerie survenue trois semaines plus tôt, de propager une rumeur teintée de biais affectif au sein de leur guilde ou de voter rationnellement une loi en fonction de leur faction et de leur parenté.

L'essor des LLM a ouvert la voie aux **agents génératifs** — inaugurés par l'étude séminale de Park et al. sur 25 simulacres humains dans *Smallville* [1], puis étendus vers des compétences exécutables dans *Voyager* [2], des sociétés massives dans *Project Sid* [4], *Generative Agent Simulations of 1,000 People* [28] et *AgentSociety* [18], ou des environnements physiques validés dans *Concordia* [17]. Toutefois, les études panoramiques et cartographies systématiques récentes consacrées aux LLM dans les jeux vidéo [3], au premier rang desquelles la revue de Mian et al. (2026) portant sur **377 publications de PNJ basés sur des LLM** [5], révèlent un fossé critique entre les prototypes de laboratoire et l'ingénierie des mondes persistants : seuls **31 %** implémentent une forme quelconque de mémoire à long terme et seuls **38 %** intègrent des cycles de réflexion, laissant subsister trois obstacles structurels dès lors que l'état du personnage est délégué à la fenêtre de contexte du modèle linguistique :

1. **Explosion linéaire des jetons et effondrement de fenêtre (*Context Bloat*) :** un agent actif dans un monde vivant génère des dizaines d'événements quotidiens (déplacements, artisanat, échanges commerciaux, conversations, fluctuations de prix, lois, naissances). Au bout d'un trimestre simulé (91 jours), son historique brut dépasse aisément les **50 000 jetons**. Comme le démontrent les benchmarks *LongMemEval* [26] et *LoCoMo* [27], même les LLM à longue fenêtre de contexte subissent des chutes sévères (~30 % ou plus) en raisonnement temporel, mise à jour de faits obsolètes et récupération parmi des distracteurs lorsqu'ils sont dépourvus de mémoire structurée.
2. **Découplage causal et hallucination procédurale :** un LLM sans porte déterministe tend à promettre ou à « inventer » l'exécution d'une recette, d'un paiement ou d'une vente sans vérifier si le PNJ possède physiquement les ingrédients, les outils ou le poste de travail requis, ni si le joueur fait l'objet d'un embargo guildien ou d'un antécédent de fraude [13, 14].
3. **Incompatibilité avec les budgets de latence et le matériel local :** invoquer un modèle lourd pour chaque micro-décision de plus de 200 habitants rend la simulation temps réel impraticable sur des ordinateurs grand public [6, 20].

### Thèse architecturale de NPC Cognitive Lab (Aethelgard v40)

Notre projet repose sur une prémisse claire, alignée sur les taxonomies cognitives formelles telles que *CoALA* [19] et sur les systèmes d'exploitation de mémoire *local-first* d'inspiration neuroscientifique comme *Letta/MemGPT* [8, 9], *Zep/Graphiti* [11, 25], *Mem0* [10, 24], *MemoryLake* [14], *SuperLocalMemory 4.0* [7] et *Supermemory* [29] :

> **Le LLM n'est ni la mémoire ni le moteur physique de l'agent ; il en constitue uniquement l'organe linguistique et délibératif de Système 2.** L'identité, les faits assortis de leur validité temporelle, les compétences exécutables, les relations, les pulsions, l'affect et les normes morales doivent résider dans un **cortex structuré persistant**, auditable et interrogeable en quelques millisecondes en dehors du modèle linguistique.

---

## 2. Vision Architecturale Globale d'Aethelgard v40

La **Figure 1** présente le schéma intégral des **cinq couches découplées** qui composent Aethelgard v40, illustrant le flux exact depuis les stimuli du monde jusqu'à la persistance dans SQLite et la rétroaction vers les sous-systèmes de société vivante.

![Architecture Cognitive Découplée d'Aethelgard v40](images/fig01_arquitectura_cognitiva_desacoplada.svg)

*Figure 1. Schéma des cinq couches découplées de NPC Cognitive Lab (Aethelgard v40) : (1) Monde et Perception avec CogLOD, (2) Fast Decision Gate sous-milliseconde (Système 1), (3) Routeur Dual LLM Local lock-free (Système 2), (4) VanguardCognitiveCortex 6-modal avec RRF à 5 canaux et Dreaming, et (5) Moteurs de Société Vivante (Phases 3–8).*

### 2.1. Couche 1 : Monde Incarné, Psyché et Perception (`core/`)

Chacun des **205 habitants** (chargés en copies isolées depuis [`core/data/world_catalog_npcs.json`](../../../core/data/world_catalog_npcs.json) via [`core/world_catalog.py`](../../../core/world_catalog.py)) ne constitue pas un profil plat, mais une entité dotée de :
* **Identité fixe et fiche de personnage (`core/character_sheet.py`) :** nom, âge, genre, style cognitif, valeurs fondamentales, métier, résidence, lieu de travail, rythme (`diurnal`/`nocturnal`), inventaire tangible en Pièces d'Argent (`core/spatial_affordances.py`) et historique biographique borné.
* **Psyché profonde (`core/psyche.py`) :** rêves et espoirs (`dreams_and_hopes`), aspiration existentielle unique issue du catalogue (`existential_longing`), peurs rationnelles, passions, aversions et **phobies irrationnelles différenciées par métier et par biome** (par exemple, claustrophobie liée aux éboulements chez les mineurs de *Peña Gris*, panique du feu chez les boulangers et aubergistes, vertige chez les guetteurs alpins), qui pénalisent causalement les destinations dans le planificateur d'utilité.
* **État affectif continu PAD et kinésique FACS (`core/emotions.py`, `core/kinesics.py`) :** coordonnées tridimensionnelles *Pleasure–Arousal–Dominance* modulant à la fois le ton du dialogue, la récupération émotionnelle congruente et l'expression somatique/proxémique.
* **Horloge circadienne et microclimats topologiques (`core/chronos_weather.py`, `core/spatial_topology.py`) :** horloge de 96 ticks/jour (15 minutes simulées par tick), saisons dynamiques et microclimats indépendants par biome capables de couper physiquement les routes inter-biomes.
* **Théorie de l'Esprit récursive (`core/theory_of_mind.py`) :** modèles mentaux portant sur des tiers (`suspicion_level`, intention inférée, croyances du 2ᵉ ordre et détection dynamique de contradictions par rapport au stockage bi-temporel).

### 2.2. Couche 2 : Fast Decision Gate — Système 1 en Sous-Milliseconde (`core/decision_gating.py`)

Inspirée par le principe *« The LLM writes, the decision model judges »* de *Hindsight Models* [13] et par l'exécution locale de *GARP* [6], toute interaction du joueur traverse d'abord [`FastDecisionGate.evaluate_request()`](../../../core/decision_gating.py) avant d'atteindre le LLM :
* **Frein axiologique et de dignité (`BLOCK_ETHICAL_VIOLATION`) :** rejette en `0 ms` et `0 jeton` les propositions dégradantes, coercitions ou transgressions morales au moyen de réponses cohérentes avec le rôle du PNJ.
* **Exécution causale de compétences procédurales (`EXECUTE_PROCEDURAL_SKILL`) :** si le joueur commande un produit ou une recette apprise dans `SkillLibrary`, la porte vérifie les préconditions physiques (présence dans l'atelier ou la cuisine, outils, ingrédients) puis exécute l'action ou indique précisément ce qui manque, évitant toute hallucination.
* **Résolution factuelle directe (`ANSWER_FROM_BITEMPORAL`) :** face aux questions vérifiables présentes dans le stockage bi-temporel (prix, secrets implantés, alertes d'escroquerie), répond instantanément depuis la mémoire structurée sans consommer de jetons.
* **Escalade sélective (`ESCALATE_TO_SYSTEM2`) :** seules les conversations ouvertes, créatives, émotionnelles ou existentielles sont escaladées vers la Couche 3.

### 2.3. Couche 3 : Routeur Dual de LLM Local et Concurrence *Lock-Free* (`core/llm_client.py`)

Afin d'équilibrer qualité discursive et vitesse sur matériel local sans GPU de centre de données, [`LMBionicClient`](../../../core/llm_client.py) implémente un **Routeur Dual** au-dessus de LM Studio (ou de tout point de terminaison compatible OpenAI sur `http://localhost:1234/v1`) via des connexions `http.client` directes vers `127.0.0.1` (évitant les blocages induits par les proxys système sous Windows) :

| Niveau de Routage | Modèle de Référence | Tâches Assignées | Budget `max_tokens` | Comportement Observé |
|---|---|---|---:|---|
| **Primaire (`primary`)** | `google/gemma-4-e2b` | Interlocuteur principal de la salle, chuchotements ToM directs, délibération Système 2 | `512` *(couvre les jetons internes de raisonnement)* | Haute richesse psychologique et didascalies scéniques à la 3ᵉ personne |
| **Rapide (`fast`)** | `lfm3-1.7b` | Commentateur secondaire, dialogues spontanés PNJ↔PNJ, *Dreaming*, ExpeL, extraction JSON | `200` | **~4× plus rapide sur CPU** (`~6,2 tok/s` mesurés en direct) |

Pour empêcher le *thrashing* (déchargement et rechargement continu de modèles depuis le disque lorsque la fonction *Auto-Evict* de LM Studio est active), `check_server_status()` interroge le point de terminaison natif `/api/v0/models` via `base_url_override` (sans muter `self.endpoint_url`, garantissant la *thread-safety*) et n'active le mode dual que lorsque **les deux** modèles renvoient `state == "loaded"` en RAM. En outre, dans [`core/services/chat_service.py`](../../../core/services/chat_service.py) et [`server.py`](../../../server.py), l'inférence HTTP s'exécute **en dehors de `state_lock`**, de sorte que les lectures concurrentes du tableau de bord web répondent en quelques millisecondes même durant des générations longues sur CPU.

### 2.4. Couche 4 : Cortex Cognitif Unifié 6-Modal et Recherche Hybride RRF à 5 Canaux (`memory/`)

Le noyau mnésique [`VanguardCognitiveCortex`](../../../memory/cognitive_cortex.py) organise l'expérience du PNJ en **six modalités persistantes** (Tableau 1), synthétisant les patrons de *MemoryLake* [14], *MemoryLayer* [12], *Letta* [8, 9], *Zep/Graphiti* [11, 25], *Voyager* [2] et *A-MEM* [30].

| Modalité | Module / Structure | Fonction Cognitive | Budget dans le Prompt |
|---|---|---|---|
| **1. Core Memory** | [`memory/core_memory.py`](../../../memory/core_memory.py) (`CoreMemoryManager`) | Blocs XML fixes auto-éditables (`<persona>`, `<human>`, `<active_task>`, `<scratchpad>`, `<skills>`) | Fixe et borné (~80–160 tok) |
| **2. Bi-Temporelle (`FACT`)** | [`memory/bi_temporal.py`](../../../memory/bi_temporal.py) (`BiTemporalMemoryStore`) | Triplets `(sujet, prédicat, valeur)` avec `event_tick`, `asserted_tick`, `valid_until_tick` et `as_of(tick)` | `0` au repos ; injection ponctuelle |
| **3. Épisodique (`EVENT`/`DIALOGUE`)** | [`memory/cognitive_cortex.py`](../../../memory/cognitive_cortex.py) | Expériences assorties d'une valence PAD, d'une provenance (`direct_experience`, `social_transmission`, `literature`) et de liens **A-MEM** | Récupération sélective Top-K |
| **4. Sémantique / Relationnelle** | Graphe d'entités + `spreading_activation()` | Arêtes typées (`FAMILY_OF`, `SPOUSE_OF`, `MENTOR_OF`, `SUSPECTS`, `TRUSTS`, `REQUIRES`, `PAIRS_WELL_WITH`) | Canal 3 de RRF (2 sauts) |
| **5. Procédurale (`SKILL`)** | [`memory/skill_library.py`](../../../memory/skill_library.py) (`ExecutableSkill`) | Recettes et protocoles exécutables avec outils, matériaux, poste de travail et niveau de maîtrise évolutif | `0` au repos ; exécutable en S1 |
| **6. Archivistique et Réflexive (`ARCHIVAL`/`REFLECTION`)** | [`memory/knowledge_ingestion.py`](../../../memory/knowledge_ingestion.py), [`memory/dreaming.py`](../../../memory/dreaming.py) | Traités complets indexés hors prompt + leçons inductives ExpeL/Reflexion et consolidation nocturne | À la demande / synthèse |

#### Formulation Mathématique de la Recherche Hybride RRF à 5 Canaux

Face à une requête $q$ à l'instant $t$ avec une valence affective courante $v_{\text{cur}}$, `retrieve_hybrid_detailed()` évalue les souvenirs actifs $d \in \mathcal{M}$ en combinant cinq canaux hétérogènes par **Reciprocal Rank Fusion (RRF)** pondérée :

$$\mathrm{RRF}(d) = \sum_{c \in \{V, B, G\}} \frac{w_c \cdot \mathbb{I}[s_c(d) > \tau_c]}{k + \mathrm{rank}_c(d)} + \alpha \cdot s_V(d) + \sum_{c \in \{R, S\}} \frac{w_c \cdot g(d)}{k + \mathrm{rank}_c(d)}$$

où :
* $s_V(d) = \max(0, \cos(\mathbf{e}_q, \mathbf{e}_d))$ est la similarité cosinus sur vecteurs denses **ONNX CPU 384d** (`paraphrase-multilingual-MiniLM-L12-v2` via `fastembed`, avec *lazy batch embedding* pour éviter les blocages durant les ticks et repli automatique sur une projection dense NumPy 256d), avec $w_V = 2{,}2$, $\tau_V = 0{,}04$ et $\alpha = 0{,}16$.
* $s_B(d)$ est le score **Okapi BM25** ($k_1 = 1{,}5$, $b = 0{,}75$) calculé sur des jetons pré-tokenisés et mis en cache avec normalisation et racinisation (*stemming*) en espagnol (`@lru_cache`), avec $w_B = 1{,}4$.
* $s_G(d)$ est l'activation maximale obtenue par **Spreading Activation** (jusqu'à 2 sauts, facteur d'atténuation $0{,}6$) sur le graphe d'entités, avec $w_G = 1{,}15$.
* $s_R(d) = \exp(-\lambda \cdot (t - t_d))$ mesure la récence et $s_S(d) = 0{,}45 \cdot \mathrm{imp}(d) + 0{,}35 \cdot \mathrm{conf}(d) + 0{,}20 \cdot (1 - \frac{|v_{\text{cur}} - v_d|}{2})$ mesure la saillance et la congruence PAD ($w_R = 0{,}28$, $w_S = 0{,}38$).
* **Porte sémantique $g(d)$ :** vaut $1{,}0$ s'il existe un signal vectoriel ($\ge 0{,}22$), BM25 ($> 0$) ou de graphe ($> 0$), et s'atténue à $0{,}25$ dans le cas contraire. Cette porte empêche des distracteurs récents sans pertinence d'évincer des événements marquants datant de plusieurs mois.
* Enfin, les 3 amorces les mieux classées propagent un renforcement associatif via les liens rétrospectifs **A-MEM** (`linked_memory_ids`) inspirés de la méthode Zettelkasten [30] et de *HippoRAG 2* [23].

#### Flux Complet d'un Tour Interactif

```mermaid
sequenceDiagram
    autonumber
    actor Joueur
    participant API as server.py / ChatService
    participant Gate as FastDecisionGate (S1)
    participant Cortex as VanguardCognitiveCortex
    participant Router as Dual LLM Router (S2)
    participant World as Société Vivante (ToM/Rép/Éco)

    Joueur->>API: /say ou /whisper (message)
    API->>Cortex: Phase 1 (sous state_lock) : hydrater PNJ + briefing RRF
    API->>Gate: Évaluer éthique, préconditions Skill et faits Bi-Temporels
    alt Résoluble en Système 1 (< 1 ms, 0 jeton)
        Gate-->>API: Réponse causale directe (0 jeton)
    else Interaction ouverte / délibérative
        API->>Router: Phase 2 (HORS state_lock) : Gemma 4 (primaire) ou LFM3 (secondaire)
        Router-->>API: Réponse + éventuels <memory_ops> (Letta)
    end
    API->>Cortex: Phase 3 (sous state_lock) : appliquer <memory_ops> + enregistrer DIALOGUE + A-MEM
    API->>World: Vérifier véracité ToM + mettre à jour PAD + détecter acte réputationnel
    API-->>Joueur: Réponse avec didascalie scénique et télémétrie cognitive
```

### 2.5. Couche 5 : Autonomie Réelle et Société Vivante (Phases 3–8)

Au-dessus du cortex cognitif s'articulent six moteurs interdépendants qui transforment Aethelgard en un laboratoire de dynamique sociale émergente :
1. **Autonomie D2A + Utility GOAP + HTN + ExpeL (`autonomy_engine.py`, `planner.py`, `experiential_learning.py`) :** inspiré de *D2A* [15], *Humanoid Agents* [16], *ExpeL* [21] et *Reflexion* [22], chaque PNJ évalue 9 objectifs concurrents (`REST_AT_HOME`, `WORK_CRAFT`, `SOCIALIZE_LEISURE`, `SEEK_SHELTER`, `INVESTIGATE_ATTRACTOR`, `EXECUTE_HTN_STEP`, `PURSUE_HOBBY`, `PURSUE_ASPIRATION`, `STUDY_SELF_DIRECTED`), distille des règles expérientielles réutilisables sans réentraîner de poids et consolide sa maîtrise durant le sommeil nocturne (`memory/dreaming.py`).
2. **Réputation et Commerce en Boucle Fermée (`reputation_commerce.py`, `social_diffusion.py`) :** les bonnes actions engendrent des remises de gratitude (`-20%`) persistantes pendant des semaines ; les escroqueries entraînent des majorations (`+30%`), un blocage commercial et la diffusion guildienne d'alertes entre PNJ qui se croisent dans les salles.
3. **Économie Territoriale et Gouvernance Émergente (`governance_engine.py`, `agency_tools.py`, `resource_market.py`) :** les coupures climatiques de passages réduisent le réapprovisionnement en matières premières issues de ces biomes et font grimper les prix ; les PNJ commercent bilatéralement, signent des contrats, sollicitent des prêts, financent des chantiers communaux et convoquent des assemblées législatives où ils votent selon leur faction, leur utilité économique, leur affinité familiale et leurs souvenirs bi-temporels.
4. **Parenté sur 3 Générations, Démographie et Mentorat (`kinship_engine.py`, `social_bonds_engine.py`) :** réseau généalogique réel (parents, enfants, fratries, grands-parents, petits-enfants, oncles/tantes, neveux/nièces, cousins, belle-famille), blocage strict de la consanguinité, mariages et divorces bi-temporels, gestation et naissances dynamiques de nouveaux PNJ (modes `lab` et `realistic` avec mortalité/héritage optionnels) et mentorat avec clonage réel d'`ExecutableSkill`.
5. **Secrets et Drame à ToM du 2ᵉ Ordre (`secrets_and_drama_engine.py`) :** liaisons extraconjugales modélisées par des croyances asymétriques (qui sait quoi, témoins oculaires dans les salles, fuite sélective par rumeur et révélation formelle avec impact sur les mariages, les liens sociaux et les émotions PAD).
6. **Santé et Ordre Régional (`health_justice_engine.py`) :** 6 guérisseuses autonomes qui diagnostiquent et traitent les flambées d'affections et 18 gardes qui enquêtent sur les plaintes, appliquent des amendes versées à la trésorerie communale et exécutent des détentions temporaires.

---

## 3. Le Banc d'Essai Expérimental : Topologie, Actifs et Échelle Populationnelle

### 3.1. Topologie Spatiale de 20 Biomes et 30 Passages Inter-Biomes

La **Figure 2** est générée directement à partir des coordonnées et des arêtes réelles de [`SpatialTopologyNetwork`](../../../core/spatial_topology.py) ainsi que de la distribution initiale de [`WorldServer`](../../../core/world_server.py). Les 30 passages sont classés en 6 régimes physiques (`road`, `forest_trail`, `high_mountain_pass`, `maritime_channel`, `mine_shaft`, `wetland_ford`), chacun soumis à des conditions météorologiques spécifiques de blocage qui contraignent les PNJ à chercher refuge, à tirer des leçons *ExpeL* de prudence et qui déclenchent des chocs d'offre sur `CityResourceMarket`.

![Topologie réelle de 20 biomes et 30 passages inter-biomes d'Aethelgard](images/fig02_topologia_20_biomas_aethelgard.svg)

*Figure 2. Graphe topologique réel d'Aethelgard (`SpatialTopologyNetwork`) : 20 biomes, 30 passages inter-biomes différenciés par régime physique, 162 lieux et effectif initial d'habitants par biome.*

### 3.2. Représentation Visuelle Procédurale de l'Environnement

Le laboratoire web et l'API REST (`/api/avatar`, `/api/location/image`) génèrent de manière déterministe des actifs vectoriels SVG à partir de l'ontologie de chaque personnage et de chaque lieu via [`core/visual_assets.py`](../../../core/visual_assets.py) (et sa réplique côté client dans [`web/avatars_svg.js`](../../../web/avatars_svg.js)). La **Figure 3** présente une sélection réelle de 6 protagonistes clés (aubergiste, boulanger, cuisinière, estimateur douanier, herboriste et sentinelle) aux côtés de 6 lieux emblématiques de la vallée, de la carrière, de la côte et de la haute montagne.

![Actifs visuels procéduraux réels d'Aethelgard](images/fig05_activos_visuales_aethelgard.svg)

*Figure 3. Portraits SVG et vignettes de lieux générés directement par `core/visual_assets.py` à partir des attributs réels du catalogue (`core/data/world_catalog_npcs.json` et `core/world_catalog.py`).*

### 3.3. Stratification CogLOD, Factions et Performances Réelles du Moteur

Pour simuler 205 habitants en temps réel sans saturer le processeur, le moteur emploie un **Cognitive Level of Detail (`core/cog_lod.py`)**, affectant dynamiquement chaque PNJ à l'un de trois niveaux en fonction de sa distance topologique par rapport au foyer d'attention du joueur (Figure 4A) :
* **Tier 1 (Foyer actif, 27 PNJ — 13,2 %) :** simulation complète à chaque tick, dialogue émergent et priorité d'inférence LLM.
* **Tier 2 (Biomes adjacents, 68 PNJ — 33,2 %) :** évaluation GOAP avec mémoïsation sans perte par régime circadien et homéostasie couplée.
* **Tier 3 (Arrière-plan statistique, 110 PNJ — 53,7 %) :** mise à jour des déplacements tous les 4 ticks et progression d'arrière-plan en `O(1)`.

Par un profilage empirique réalisé avec `cProfile` et `tracemalloc` sur **480 ticks (5 jours simulés)**, nous avons identifié et éliminé trois goulots d'étranglement critiques (Bloc 1, commit `ed3671b`) : (a) mémoïsation sans perte de `UtilityGOAPPlanner.choose_action()` pour les PNJ non hydratés et contournement de la boucle phobique en l'absence de phobies (~69 % du temps CPU initial) ; (b) cache `@lru_cache(maxsize=16384)` sur `normalize_spanish()` et `stem_spanish_token()`, complété par le précalcul des biomes adjacents dans `_refresh_cog_lod_tiers()` ; et (c) utilisation stricte de `lazy_embed=True` lors des événements routiniers de tick afin de déporter l'inférence ONNX vers des lots vectorisés à la demande. Le résultat mesuré est rapporté en **Figure 4B** : une accélération de **4,8×** sur la population de base (`5,49 → 1,14 ms/tick`) et de **2,5×–3,0×** en simulation complète avec 8 agents hydratés et marché actif (`14,28 → 4,73–5,80 ms/tick`), pour une consommation mémoire d'environ **~42 Mo de RAM**.

![Stratification CogLOD, factions politiques et gain réel de performance par tick](images/fig04_ecosistema_poblacional_coglod_facciones.svg)

*Figure 4. (A) Répartition réelle des 205 habitants d'Aethelgard par niveau CogLOD et au sein des 4 factions politiques (`GovernanceEngine`). (B) Latence moyenne par tick mesurée avant et après les optimisations du Bloc 1 sur 480 ticks (5 jours complets).*

---

## 4. Synthèse des Preuves Empiriques : Évaluation à 91 Jours et 20 Benchmarks

### 4.1. Cortex Découplé v40 face au *Full-History Prompt Stuffing* (Jours 1 à 91)

Pour valider quantitativement l'hypothèse centrale du projet sans recourir à des tests tautologiques, [`ComparativeArchitectureEvaluator`](../../../experiments/comparative_llm_eval.py) exécute un scénario longitudinal de **91 jours simulés (8 806 ticks)** accumulant un bruit réaliste (journées de travail, déplacements, échanges commerciaux, assemblées, naissances dynamiques, secrets et incidents de santé/justice) et évalue **12 requêtes transversales** à cinq horizons (Jours 1, 7, 14, 30 et 91). Les résultats exacts enregistrés dans [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json) sont visualisés en **Figure 5**.

![Évaluation comparative longitudinale de 1 à 91 jours — Exactitude et coût en jetons](images/fig03_comparativa_91_dias_tokens_precision.svg)

*Figure 5. Comparatif empirique de 1 à 91 jours (`data/comparative_eval_report.json`) : (A) exactitude soutenue de 100 % (12/12) pour le Cortex Découplé v40 contre un effondrement à 25 % (3/12) en Full-History 4K et 8K ; (B) budget quasi constant (~565 jetons) face à l'explosion linéaire de l'historique complet (50 359 jetons au Jour 91, soit 98,9 % d'économie).*

Deux résultats méritent un accent scientifique particulier :
1. **Immunité à l'horizon temporel :** entre le Jour 1 et le Jour 91 (soit une multiplication par **42,7×** de la taille de l'historique brut), le coût moyen par requête de v40 varie à peine de **+9,9 %** (`513,8 → 564,9` jetons), tout en maintenant `12/12` réponses exactes aux cinq horizons.
2. **Double défaillance du *prompt stuffing* :** dès le Jour 1, *Full-History* n'atteint que `8/12` (67 %) faute de sémantique bi-temporelle `as_of(tick)` et d'isolation des croyances en ToM du 2ᵉ ordre ; dès le Jour 7, la fenêtre 4K commence à tronquer des jalons critiques (chutant à `3/12`, 25 %), et au Jour 91 même une fenêtre 8K subit le même effondrement (`3/12`, 25 %).

### 4.2. Batterie de 20 Benchmarks Scientifiques Reproductibles

Chaque modification du code est auditée par le paquet [`experiments/benchmarks/`](../../../experiments/benchmarks/) (`python -m experiments.benchmarks`), structuré en trois modules thématiques validant **20 propriétés scientifiques non tautologiques** :

| Module | Benchmarks Inclus (#1 à #20) | Dimension Auditée | Résultat |
|---|---|---|---|
| [`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py) | `#1` Bi-Temporel `as_of`, `#2` RRF 5-Canaux vs. Lexical, `#3` ToM Contradiction + Sally-Anne 2ᵉ ordre, `#4` Fast Decision Gate (latence et économie), `#5` Dérive de personnalité et sommeil, `#6` Passage à l'échelle CogLOD 205 PNJ | Rétention, précision MRR/Recall@K, F1 ToM, latence S1 et débit | **6/6 PASS** |
| [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py) | `#7` Gratitude longitudinale (semaines), `#8` Fraude et rumeur guildienne, `#9` Traité→Marché, `#10` D2A/Loisir/Aspiration/Journal, `#11` Étude autonome + ExpeL, `#12` Dialogue émergent + ONNX 384d, `#13` LongMemEval/LoCoMo 20Q + Ablation multi-graines + HTN, `#14` Stabilité longitudinale Phase 5 | Apprentissage continu, boucle documentaire fermée, ablation de canaux et stabilité multi-semaines | **8/8 PASS** |
| [`society_benchmarks.py`](../../../experiments/benchmarks/society_benchmarks.py) | `#15` Climat→Marché + Commerce bilatéral + Prêts, `#16` Assemblées, lois, boycott et SQLite, `#17` Généalogie, mariages, naissances, mentorat et SQLite, `#18` Infidélité, ToM 2ᵉ ordre, révélation et biais familial, `#19` Guérisseuses, gardes, amendes et détentions, `#20` Comparatif Découplé vs. Full-History | Émergence économique, politique, démographique, sociale, judiciaire et validité externe comparative | **6/6 PASS** |

---

## 5. Ingénierie Logicielle, Modularité et Reproductibilité

Une architecture cognitive brillante perd sa valeur scientifique si le code qui la porte est monolithique, fragile ou impossible à auditer. C'est pourquoi, avant de geler le scénario expérimental, trois blocs systématiques d'audit et de refactorisation (`ed3671b`, `3d257f1`, `f144793`) ont été menés, synthétisés dans le diagramme de modules ci-dessous :

```mermaid
flowchart LR
    subgraph Entrypoints["Points d'Entrée (Dispatch O(1))"]
        SRV["server.py (234 L)"] --> ROUTES["core/api_routes.py (36 GET + 36 POST)"]
        CLI["main.py (139 L)"] --> CMDS["core/cli_commands.py (CLI_COMMAND_HANDLERS)"]
        INSP["inspect_brain.py"]
    end

    subgraph Facade["Noyau Modulaire (Façade + Services)"]
        WS["core/world_server.py (538 L)"]
        WS --> S1["services/chat_service.py"]
        WS --> S2["services/agent_brain_service.py"]
        WS --> S3["services/economy_politics_service.py"]
        WS --> CAT["world_catalog.py + data/world_catalog_npcs.json"]
        WS --> SIM["autonomous_simulation.py + autonomy_engine.py"]
        WS --> SOC["governance + kinship + bonds + secrets + health_justice"]
    end

    subgraph MemoryBench["Mémoire & Évaluation"]
        MEM["memory/ (Cortex 6-Modal, RRF/ONNX, Dreaming)"]
        BENCH["experiments/benchmarks/ (20 Benchmarks)"]
        TESTS["tests/ (67 Tests Pytest)"]
    end

    subgraph WebUI["Frontend Modulaire (0 CSS/JS inline)"]
        HTML["web/index.html (1 793 L)"]
        HTML --> CSS["styles.css"]
        HTML --> JS["offline_data + avatars_svg + app + brain_modal + lab_ui + cartography_engine"]
    end

    ROUTES --> WS
    CMDS --> WS
    WS --> MEM
    BENCH --> WS
    SRV --> HTML
```

Les jalons clés de qualité logicielle vérifiés dans le dépôt sont les suivants :
* **Élimination des monolithes :** `core/world_catalog.py` est passé de 5 302 à **434 lignes** (−91,8 %) ; `web/index.html` de 7 323 à **1 793 lignes** (−75,5 %, avec 0 CSS/JS inline et résolution statique vérifiée de 100 % des gestionnaires `onclick`) ; `core/world_server.py` de 1 810 à **538 lignes** (−70,3 %) ; `server.py` de 833 à **234 lignes** (−71,9 %) ; `main.py` de 942 à **139 lignes** (−85,2 %) ; et `experiments/benchmarks.py` (1 756 L) a été réorganisé en paquet modulaire.
* **Sécurité, concurrence et hygiène :** protection stricte contre le *path traversal* et les extensions arbitraires sur `/api/persistence/*`, E/S HTTP vers le LLM découplées du `state_lock` global, **0 bloc `except ...: pass` silencieux** sur l'ensemble des 95 fichiers `.py`, ainsi que des plafonds et un élagage préservant les enregistrements actifs dans toutes les collections historiques sur des horizons pluriannuels.
* **Reproductibilité immédiate :** `pip install -r requirements.txt` suivi de `python -m pytest` reproduit les **67 tests** (répartis en 14 modules, incluant les **20 benchmarks** et la suite de *Cognitive Seeding*) sans nécessiter de services cloud ni de clés externes.

---

## 6. Feuille de Route de la Série d'Articles Scientifiques

Cet Article 01 pose le cadre général. Les cinq articles suivants dissèquent chaque sous-système au niveau des algorithmes, des structures de données, des traces réelles et de l'évaluation statistique :
* **[Article 02](02_cortex_6modal_bitemporal_core_memory_rrf.md) :** Cortex 6-Modal, Mémoire Bi-Temporelle, Core Memory (Letta), RRF à 5 Canaux (ONNX 384d + BM25 + Spreading Activation + A-MEM) et étude d'ablation multi-graines. *(Publié)*
* **[Article 03](03_fast_decision_gating_sistema12_enrutador_dual_llm.md) :** *Fast Decision Gating* sous-milliseconde, architecture duale Système 1 / Système 2 et Routeur Dual LLM (`Gemma 4 E2B` + `LFM3 1.7B`). *(Publié)*
* **[Article 04](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) :** Autonomie D2A + Utility GOAP + HTN + ExpeL/Reflexion, consolidation nocturne (*Dreaming*), ingestion documentaire en 4 couches et Cognitive LOD (`19,54×`). *(Publié)*
* **[Article 05](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) :** Société émergente : économie climat→marché, gouvernance à 4 factions, généalogie sur 3 générations, démographie vivante, liens sociaux 5D, secrets ToM du 2ᵉ ordre, santé communautaire et justice régionale (`8/8` benchmarks PASS). *(Publié)*
* **[Article 06](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) :** Évaluation comparative à `91` jours (`98,9 %` d'économie), batterie complète de `20/20` benchmarks scientifiques, simulations appariées à `90` jours avec LLM local, profilage CPU/RAM/SQLite (`cProfile`/`tracemalloc`/`WAL`), ingénierie `67` tests et protocole de reproductibilité. *(Publié — Série 6/6 Complète)*
* **[Sous-série d'Études de Cas · Le Salon des Roses (`6/6`)](salon_de_las_rosas/README.md) :** Étude empirique longitudinale à `90` jours (`8 640` ticks) consacrée à une salle nocturne complète (`casa_meretrices`) et à ses `5` résidentes dotées d'un *Cognitive Seeding* en 8 couches (`15/15` rappel sémantique en direct sur `Gemma 4 E2B`). *(Publié)*

---

## 7. Références Bibliographiques

Toutes les références ci-dessous ont été vérifiées et indexées dans le compendium documentaire du laboratoire ([`fuentes_memoria_npc.txt`](../../../fuentes_memoria_npc.txt)) :

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* arXiv:2304.03442. https://arxiv.org/abs/2304.03442
2. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
3. **Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024).** *Large Language Models and Games: A Survey and Roadmap.* arXiv:2402.18659. https://arxiv.org/abs/2402.18659
4. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
5. **Mian et al. (2026).** *LLM-Based NPCs in Video Games: A Systematic Mapping Study.* arXiv:2611.05427. https://arxiv.org/abs/2611.05427
6. **Molino et al. (2026).** *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine.* arXiv:2611.11064. https://arxiv.org/abs/2611.11064
7. **Bhardwaj et al. (2026).** *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane.* arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1
8. **Letta / UC Berkeley (2024–2026).** *Agent Memory: How to Build Agents That Learn and Remember* & *Memory Blocks (Core Memory) / Dreaming Documentation.* https://www.letta.com/blog/agent-memory/ · https://docs.letta.com/v1-sdk/memory/memory-blocks · https://docs.letta.com/configuration/memory
9. **Monigatti, L. (2024).** *Virtual Context Management with MemGPT and Letta.* https://www.leoniemonigatti.com/blog/memgpt.html
10. **Mem0 AI (2025).** *mem0: The Memory Layer for AI Agents.* GitHub Repository. https://github.com/mem0ai/mem0
11. **Zep AI (2024–2025).** *Introducing Zep & Graphiti Temporal Knowledge Graph Strategy.* https://www.getzep.com/blog/introducing-zep-memory-ai/ · https://www.getzep.com/blog/announcing-a-new-direction-for-zeps-open-source-strategy/
12. **Scitrera / MemoryLayer (2025–2026).** *MemoryLayer: Memory Infrastructure for AI Agents.* https://github.com/scitrera/memorylayer · https://memorylayer.ai/
13. **Vectorize.io (2026).** *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers (Fast Decision Gating).* https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models
14. **MemoryLake (2026).** *Persistent AI Memory for Games & 9 Best Memory Systems for AI Game NPCs & Worlds in 2026.* https://www.memorylake.ai/solutions/games · https://www.memorylake.ai/en/blogs/best-memory-systems-for-ai-game-npcs-and-worlds
15. **Wang, Y., Chen, Y., Zhong, F., Ma, L., & Wang, Y. (2024).** *Simulating Human-like Daily Activities with Desire-driven Autonomy (D2A).* ICLR / arXiv:2412.06435. https://arxiv.org/abs/2412.06435
16. **Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023).** *Humanoid Agents: Platform for Simulating Human-like Generative Agents.* arXiv:2310.05418. https://arxiv.org/abs/2310.05418
17. **Vezhnevets, A. S., et al. (Google DeepMind, 2023).** *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia.* arXiv:2312.03664. https://arxiv.org/abs/2312.03664
18. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691
19. **Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023).** *CoALA: Cognitive Architectures for Language Agents.* TMLR / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
20. **Kaiya, Z., et al. (2023).** *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions.* arXiv:2310.02172. https://arxiv.org/abs/2310.02172
21. **Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2023).** *ExpeL: LLM Agents Are Experiential Learners.* AAAI / arXiv:2308.10144. https://arxiv.org/abs/2308.10144
22. **Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023).** *Reflexion: Language Agents with Verbal Reinforcement Learning.* NeurIPS / arXiv:2303.11366. https://arxiv.org/abs/2303.11366
23. **Jiménez Gutiérrez, B., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025).** *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2).* arXiv:2502.14802. https://arxiv.org/abs/2502.14802
24. **Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025).** *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory.* arXiv:2504.19413. https://arxiv.org/abs/2504.19413
25. **Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025).** *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956. https://arxiv.org/abs/2501.13956
26. **Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024).** *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.* ICLR / arXiv:2410.10813. https://arxiv.org/abs/2410.10813
27. **Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024).** *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo).* ACL / arXiv:2402.17753. https://arxiv.org/abs/2402.17753
28. **Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024).** *Generative Agent Simulations of 1,000 People.* arXiv:2411.10109. https://arxiv.org/abs/2411.10109
29. **Supermemory AI (2025–2026).** *Memory Engine for AI: A Brain-Inspired Design.* https://supermemory.ai/blog/memory-engine/ · https://github.com/supermemoryai/supermemory
30. **Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025).** *A-MEM: Agentic Memory for LLM Agents.* arXiv:2502.12110. https://arxiv.org/abs/2502.12110
