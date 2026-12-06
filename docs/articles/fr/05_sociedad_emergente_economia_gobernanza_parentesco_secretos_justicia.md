# Article 05 — Société Émergente, Économie Territoriale, Gouvernance Factionnelle, Parenté 3G, Secrets avec Théorie de l'Esprit du 2ᵉ Ordre, Santé Communautaire et Justice Comtale

> ⬅️ [Retour au README principal](../../../README.fr.md) · 📚 [Index de la Série](README.md) · ◀️ [Article 04 : Autonomie D2A, Utility GOAP + HTN, ExpeL, Dreaming et CogLOD](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · ▶️ [Article 06 : Évaluation à 91 Jours, 20 Benchmarks, Profilage et Reproductibilité](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)  
> 🌐 **Langue / Language:** [🇪🇸 Español](../05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · [🇬🇧 English](../en/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../de/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md)
>
> **Série :** NPC Cognitive Lab — Documentation Scientifique Intégrale (Article 05 sur 06)  
> **Modules audités :** [`core/resource_market.py`](../../../core/resource_market.py), [`core/spatial_topology.py`](../../../core/spatial_topology.py), [`core/services/economy_politics_service.py`](../../../core/services/economy_politics_service.py), [`core/governance_engine.py`](../../../core/governance_engine.py), [`core/agency_tools.py`](../../../core/agency_tools.py), [`core/social_institutions.py`](../../../core/social_institutions.py), [`core/reputation_commerce.py`](../../../core/reputation_commerce.py), [`memory/social_diffusion.py`](../../../memory/social_diffusion.py), [`core/kinship_engine.py`](../../../core/kinship_engine.py), [`core/social_bonds_engine.py`](../../../core/social_bonds_engine.py), [`core/secrets_and_drama_engine.py`](../../../core/secrets_and_drama_engine.py), [`core/theory_of_mind.py`](../../../core/theory_of_mind.py), [`core/epidemic_rumors.py`](../../../core/epidemic_rumors.py), [`core/health_justice_engine.py`](../../../core/health_justice_engine.py), [`core/world_server.py`](../../../core/world_server.py), [`memory/persistence.py`](../../../memory/persistence.py), [`experiments/benchmarks/society_benchmarks.py`](../../../experiments/benchmarks/society_benchmarks.py)  
> **Preuves empiriques reproductibles :** Benchmarks de Société et ToM (`#3`, `#8`, `#15`–`#20`) : **`8/8` PASS (`100 %`)** · Simulation climatique–marchande contrôlée sur `7` jours (`672` ticks, `3` branches) · Parlement équilibré `6` motions × `8` votants sur un recensement de `205` PNJ répartis en `4` factions · Démographie vivante sur `3` ans (`1 095` jours) · Réseau de liens sur `10` jours (`78 → 603` arêtes) · Cascade de secrets ToM du 2ᵉ ordre + épidémie de rumeurs · Boucle sanitaire (`6` guérisseuses) et judiciaire (`18` gardes) · Suite `pytest` : **`67/67` PASS**

![Couverture éditoriale : Société Émergente d'Aethelgard — économie territoriale et caravanes, assemblée législative à quatre factions, généalogie sur trois générations, réseau de secrets avec Théorie de l'Esprit, apothicaires et justice comtale](../images/art05_portada_sociedad_emergente_aethelgard.png)

---

## Résumé (*Abstract*)

Une cognition individuelle robuste — une mémoire 6-modale bi-temporelle (**Article 02**), un routeur dual sous-milliseconde (**Article 03**) et une boucle autonome `D2A + Utility GOAP + HTN + ExpeL + Dreaming + CogLOD` (**Article 04**) — constitue une condition nécessaire mais insuffisante pour qu'une population de `205` personnages non-joueurs (PNJ) se comporte comme une **société véritablement émergente**. Lorsque l'économie est modélisée par des prix aléatoires déconnectés de la géographie, que la politique se réduit à des menus cosmétiques sans trésor réel, que les familles ne sont que de simples chaînes de caractères sans graphe généalogique et que les secrets fuitent par omniscience globale, la simulation s'effondre en une collection d'individus isolés partageant une carte mais dépourvus d'institutions.

Ce cinquième article présente, formalise mathématiquement et valide empiriquement l'architecture complète de **Société Émergente (Phases 6–8)** de **NPC Cognitive Lab (Aethelgard v40)**, déployée directement au-dessus de `VanguardCognitiveCortex`, `BiTemporalStore`, `TheoryOfMindEngine`, `MoralLedger`, `NarrativeFieldManager` et de la persistance transactionnelle `SQLite`. L'architecture couple quatre piliers institutionnels exécutés sur CPU grand public sans dépendre d'appels *LLM-per-tick* :

1. **Économie Territoriale et Agentivité Bilatérale (Phase 6A) :** couplage causal entre le climat par biome, les `30` passages topographiques de `SpatialTopologyNetwork` (les tempêtes réduisent les caravanes à `15 %`), les prix élastiques par pénurie de `CityResourceMarket`, les outils bilatéraux `NPCAgencyToolbox` (commerce `PNJ↔PNJ` avec prélèvement fiscal, contrats à échéance, prêts familiaux à `0 %` contre `+10 %` commerciaux et mécénat d'ouvrages sur `100` parcelles constructibles) et l'arbitre commercial à `5` niveaux `SocialReputationEngine` combiné à la diffusion guildienne multi-sauts (`SocialKnowledgeDiffusionEngine`).
2. **Gouvernance Factionnelle et Législation Bi-Temporelle (Phase 6B) :** répartition automatique des `205` PNJ en `4` factions réelles (`gremio_artesanos`, `camara_mercantil`, `guardia_comarcal`, `circulo_erudito`), `6` motions contextuelles soumises à l'assemblée selon une fonction d'utilité électorale auditable (faction, liquidité, trésor, valeurs fondamentales, suspicion `ToM` et biais social/familial), prélèvement effectif sur le Trésor Communal, embargos guildiens contraignants (`GUILD_BOYCOTT`) et historique législatif bi-temporel interrogeable via `query_policy_as_of(key, tick)`.
3. **Parenté 3G, Démographie Vivante, Liens 5D et Secrets avec Théorie de l'Esprit du 2ᵉ Ordre (Phase 7) :** graphe généalogique inférentiel sur trois générations (`KinshipEngine`, `12` types de relation), pare-feu rigide anti-consanguinité (`CLOSE_BLOOD_CODES`, `8` codes bloqués), mariages et divorces bi-temporels, conception, naissances dynamiques (`205 → 206+`), croissance par stades (`infante → niño → aprendiz → adulto`), mortalité optionnelle `>80` ans avec partage successoral en argent, réseau affectif 5D (`SocialBondsEngine`, `8` stades et élagage `O(N²)` plafonné à `2 500` liens), mentorat *Voyager* clonant des compétences exécutables à **`65 %`** de maîtrise (contre **`45 %`** en diffusion informelle), biais politique népotiste (`+0,280` à `−0,550`), ainsi que le moteur de secrets asymétriques `SecretsAndDramaEngine` couplé aux fausses croyances *Sally–Anne* du 2ᵉ ordre (`TheoryOfMindEngine`) et à la propagation épidémique émotionnelle avec filtre sceptique (`RumorEpidemicEngine`).
4. **Santé Communautaire et Justice Comtale (Phase 8) :** `6` guérisseuses/apothicaires prenant en charge `3` affections à drainage énergétique périodique (tarif équitable avec impôt pour les solvables et soin solidaire à `0,0 MP` pour les proches ou les insolvables, plus attracteur sanitaire automatique à partir de `≥3` malades) et `18` gardes comtaux traitant `3` typologies délictuelles en versant les amendes au Trésor, en appliquant une détention temporaire en cas d'insolvabilité et en inscrivant des antécédents pénaux bi-temporels.

Les expériences reproductibles exécutées en direct sur Aethelgard v40 confirment que : (a) les **`8/8` benchmarks** de société émergente, de `ToM` et de passage à l'échelle longitudinal réussissent à **`100 %`** (`F1 = 1,00` sur les contradictions et la fausse croyance *Sally–Anne*, `12/12` en mémoire à `14` jours avec **`94,2 %`** d'économie de jetons par rapport à l'historique complet) ; (b) dans une simulation climatique–marchande contrôlée de `7` jours (`672` ticks), le blocage de `granja` et `bosque` provoque une rupture totale du stock de farine (`0,00 u.`) et un pic inflationniste de **`52,49 MP` (`3,50×`)**, tandis que l'intervention législative de l'Assemblée (`EMERGENCY_SUBSIDY` + `SOLIDARITY_PRICE_CAP` `2,0×`) amortit le stock minimal à **`12,15 u.`**, réduit le pic de **`−29,7 %`** (`36,89 MP`), plafonne le bois à **`20,00 MP`** (contre `23,67 MP`) et consomme exactement **`60,0 MP`** réelles du Trésor (`120,0 → 60,0 MP`) ; (c) la diffusion guildienne de fraude sur `3` sauts (`Valia → Bruno → Tressa → Kaelen`) reproduit invariablement `trust = −0,467`, `ToM = 0,350` et une majoration `1,30×` + inspection des pièces grâce au facteur de provenance `0,40` ; (d) le réseau social croît organiquement de **`78 → 603` liens** en `10` jours et la révélation d'une infidélité secrète fait bondir la suspicion `ToM` de `Nalia` de `0,10 → 0,95`, effondre l'affinité `+0,35 → −0,75` (`enemy`), enregistre le divorce bi-temporel (`as_of(15) = marié` vs `as_of(50) = divorcé`) et engendre un écart de vote de **`Δ = 1,170`** entre le frère du promoteur (`Hal : +0,742 YES`) et son ex-épouse trahie (`Nalia : −0,428 NO`) ; et (e) le traitement curatif à `T-42` inverse le drainage énergétique (`0,53 → 0,88` face à l'effondrement non traité jusqu'au plancher `0,08`) tandis que la patrouille de `Belisario` encaisse **`+37,0 MP`** nets au Trésor (`120,0 → 157,0 MP`) et place l'infracteur insolvable en détention pendant `48` ticks.

**Mots-clés :** *Société Émergente, Économie Fondée sur les Agents, Gouvernance Institutionnelle (Ostrom), Législation Bi-Temporelle, Réputation Commerciale, Diffusion Guildienne, Parenté sur Trois Générations, Anti-Consanguinité, Démographie Vivante, Liens Sociaux 5D, Népotisme Électoral, Théorie de l'Esprit du 2ᵉ Ordre (Sally–Anne), Épidémie de Rumeurs, Santé Communautaire, Justice Comtale.*

---

## 1. Introduction : De l'Agent Autonome à la Société Institutionnelle Émergente

Les sciences sociales computationnelles démontrent depuis trois décennies que des phénomènes macroscopiques complexes — ségrégation spatiale [9], effondrement ou durabilité des biens communs [1], évolution de la coopération réciproque [7], émergence des prix et des inégalités [6] — peuvent surgir de règles locales simples entre agents hétérogènes. Avec l'essor des Grands Modèles de Langage (LLM), le domaine a franchi un saut qualitatif vers des simulations linguistiques et cognitives de sociétés synthétiques : *Generative Agents* a montré une coordination sociale émergente parmi `25` habitants à Smallville [4] ; *Concordia* a formalisé la médiation physique et sociale via un *Game Master* [5] ; *Project Sid* a fait passer la simulation à l'échelle de centaines d'agents dotés de rôles, de commerce, de règles et d'une culture partagée [2] ; et *AgentSociety* a modélisé des dynamiques sociales à grande échelle avec des institutions et des enquêtes socio-économiques [3], complété par les études de simulation de `1 000` personnes réelles [32] et les revues systématiques sur les PNJ pilotés par LLM de Mian et al. (2026) [34] et Gallotta et al. (2024) [35].

Cependant, lorsque l'on transpose ces avancées depuis de brèves expériences de laboratoire vers un simulateur persistant et local de `205` habitants pourvus d'une mémoire longitudinale et d'une conversation en temps réel [19, 20, 31, 33], **cinq pathologies récurrentes** apparaissent et sapent la vraisemblance institutionnelle :

1. **Économie décorative découplée du territoire :** de nombreux simulateurs génèrent des fluctuations de prix par bruit gaussien ou par promesses verbales dans le *prompt* sans relier climat, routes physiques bloquées, inventaires épuisables, liquidité réelle en pièces d'argent (`MP`) ni prélèvement fiscal. Un marchand proclame une « terrible pénurie » tandis que sa boutique infinie débite la marchandise à prix fixe.
2. **Politique théâtrale sans force bi-temporelle :** les scrutins purement textuels sur LLM diluent habituellement la reddition de comptes : un décret est évoqué dans un dialogue mais ne modifie pas le taux d'imposition effectif, ne déduit aucun fonds d'un trésor communal, n'interdit pas commercialement l'activité d'un escroc sanctionné et ne peut être audité rétrospectivement (« quelle loi était en vigueur au jour 15 avant la réforme ? »).
3. **Amnésie généalogique et relations plates :** les générateurs classiques de mondes narratifs tels que *Comme il Faut (CiF)* [12] et *Talk of the Town* [13] ont prouvé qu'un drame social crédible exige des réseaux explicites de parenté, des normes, une mémoire asymétrique et des transitions démographiques. Dans les architectures LLM plates, les relations sont compressées en un unique score d'amitié ou en texte libre : il n'existe aucune inférence transitive des cousins/grands-parents/beaux-frères, aucune barrière structurelle contre les unions consanguines, et les clans n'évoluent ni par naissances, ni par apprentissage, ni par successions.
4. **Omniscience sociale et absence de Théorie de l'Esprit du 2ᵉ ordre :** si un secret (par exemple une infidélité ou une fraude) est inscrit sur un tableau global consulté par tous les agents, l'asymétrie épistémique qui fonde la vie sociale humaine disparaît [10, 11]. Un conjoint trahi doit entretenir une **fausse croyance vérifiable** (*Sally–Anne*) jusqu'à ce qu'un témoin oculaire ou une chaîne de commérages laisse filtrer le fait, déclenchant une mutation affective, morale, conjugale et politique mesurable.
5. **Immunité physiologique et impunité civique :** dans des sociétés dépourvues de maladies opérantes et de forces de l'ordre dotées d'une capacité de sanction, la vulnérabilité économique et la rivalité n'engendrent jamais de conséquences structurelles — ni solidarité communautaire envers les démunis, ni recouvrement d'amendes, ni antécédents pénaux persistants dans la mémoire historique.

**NPC Cognitive Lab (Aethelgard v40)** résout ces cinq pathologies en appliquant le même principe directeur de **découplage cognitif** établi dans les Articles 01–04 [18, 25, 26, 36] : **les lois physiques, économiques, fiscales, généalogiques, affectives, épistémiques, sanitaires et judiciaires s'exécutent comme des moteurs causaux déterministes, auditables et sérialisables dans `SQLite`, tandis que toute conséquence institutionnelle est automatiquement injectée dans le `VanguardCognitiveCortex` 6-modal de chaque PNJ concerné (faits bi-temporels `as_of`, graphe d'entités, `TheoryOfMindEngine`, `MoralLedger` et `NarrativeFieldManager`)**. Ainsi, le LLM n'hallucine jamais la réalité sociale : **il raconte, argumente et raisonne sur un état institutionnel rigoureusement cohérent**.

La **Figure 1** synthétise la macro-architecture des Phases 6–8 et son couplage bidirectionnel sur le substrat cognitif partagé.

![Macro-Architecture de Société Émergente (Phases 6–8) : Quatre Piliers Institutionnels Couplés](images/art05_fig01_arquitectura_sociedad_emergente_fases678.svg)

*Figure 1. Macro-architecture des quatre piliers institutionnels d'Aethelgard v40 (Phases 6A, 6B, 7 et 8) interconnectés à travers le substrat cognitif partagé (`VanguardCognitiveCortex`, `BiTemporalStore`, `TheoryOfMindEngine`, `MoralLedger`, `NarrativeFieldManager`) et persistés transactionnellement dans `data/aethelgard.db`.*

Afin d'offrir une vue unifiée du modèle de données sous-jacent à l'ensemble de la société — avant de disséquer chaque moteur —, le **Diagramme 1** présente le schéma Entité–Association reliant individus, parenté, liens 5D, mentorats, secrets, motions législatives, crédits et incidents pénaux :

```mermaid
erDiagram
    NPC ||--o{ KINSHIP_EDGE : "PARENT_OF"
    NPC ||--o{ MARRIAGE_RECORD : "contracte_ou_divorce"
    NPC ||--o{ PREGNANCY_RECORD : "porte_descendance"
    NPC ||--o{ SOCIAL_BOND : "maintient_lien_5D"
    NPC ||--o{ MENTORSHIP_RECORD : "mentor_ou_apprenti"
    NPC ||--o{ SECRET_RECORD : "acteur_cible_ou_initie"
    NPC ||--o{ POLITICAL_MOTION : "propose_ou_vote"
    NPC ||--o{ LOAN_RECORD : "emprunteur_ou_preteur"
    NPC ||--o{ AILMENT_RECORD : "souffre_ou_soigne"
    NPC ||--o{ CRIME_INCIDENT : "infracteur_victime_ou_garde"

    NPC {
        string name PK
        string role
        string faction_id
        string family_name
        int age
        string life_stage
        float silver_coins
    }
    KINSHIP_EDGE {
        string parent_name FK
        string child_name FK
        string relation_code
    }
    MARRIAGE_RECORD {
        string marriage_id PK
        string spouse_a FK
        string spouse_b FK
        int married_tick
        int divorced_tick
        string status
    }
    PREGNANCY_RECORD {
        string pregnancy_id PK
        string mother FK
        string father FK
        int conceived_tick
        int due_tick
        bool delivered
    }
    SOCIAL_BOND {
        string pair_key PK
        float affinity
        float trust
        float romantic
        float respect
        float familiarity
        string stage
    }
    MENTORSHIP_RECORD {
        string mentorship_id PK
        string mentor FK
        string apprentice FK
        int skills_transferred
        int lessons_transferred
    }
    SECRET_RECORD {
        string secret_id PK
        string secret_type
        string status
        string knowers_set
        int created_tick
    }
    POLITICAL_MOTION {
        string motion_id PK
        string motion_type
        string proposer_name FK
        string status
        int votes_yes
        int votes_no
    }
    LOAN_RECORD {
        string loan_id PK
        string borrower FK
        string lender FK
        float principal
        float repayment_due
        string status
    }
    AILMENT_RECORD {
        string ailment_id PK
        string patient FK
        string ailment_type
        bool active
        string cured_by
    }
    CRIME_INCIDENT {
        string incident_id PK
        string offender FK
        string crime_type
        float fine_collected
        int detained_until_tick
    }
```

*Diagramme 1. Modèle Entité–Association (`erDiagram`) des structures institutionnelles et sociales d'Aethelgard v40. Chaque entité se sérialise de façon déterministe via `to_dict()` / `load_dict()` dans l'instantané `SQLite` du monde et projette des faits auditables dans le cortex des PNJ impliqués.*

---

## 2. Économie Territoriale en Boucle Fermée : Climat $\rightarrow$ Passages Topographiques $\rightarrow$ Marché $\rightarrow$ Assemblée (Phase 6A)

L'économie d'Aethelgard n'est pas un générateur de nombres aléatoires, mais un **système de flux physico-spatial à rétroaction politique** implémenté entre [`core/spatial_topology.py`](../../../core/spatial_topology.py), [`core/resource_market.py`](../../../core/resource_market.py) et [`core/services/economy_politics_service.py`](../../../core/services/economy_politics_service.py).

### 2.1 Topologie des Routes, Matières Premières et Élasticité de Pénurie

La carte comtale s'organise autour de `20` biomes interconnectés par `30` passages praticables (`SpatialPass`, [`core/spatial_topology.py#L26-L36`](../../../core/spatial_topology.py#L26-L36)). Chaque passage spécifie des seuils de météo défavorable qui interrompent le transit commercial (`check_pass_transit()`, [`core/spatial_topology.py#L387`](../../../core/spatial_topology.py#L387)). Lorsque [`get_climate_disrupted_biomes()`](../../../core/services/economy_politics_service.py#L261-L297) détecte des tempêtes, blizzards ou brouillards extrêmes sur les cols menant à Oakhaven (`valle`), il marque le biome d'origine comme logistiquement coupé.

Le marché central [`CityResourceMarket`](../../../core/resource_market.py#L38-L50) gère `5` matières premières fondamentales reliées à leur biome producteur — auxquelles s'ajoute tout bien artisanal nouveau créé dynamiquement par des PNJ après l'étude de traités (**Article 04**, Section 5) :

| ID Matière Première | Nom Commercial | Biome d'Origine | Prix de Base (`MP`) | Stock Initial (`u.`) | Consommation Journalière (`u./jour`) | Tampon Cible (`1,6×`) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| `trigo` | Sacs de Blé des Hautes Terres | `granja` | `8,00` | `50,0` | `12,0` | `19,2` |
| `harina` | Farine Blanche de Force | `granja` | `15,00` | `30,0` | `10,0` | `16,0` |
| `madera_roble` | Bois Sec de Chêne de Sombraverde | `bosque` | `10,00` | `40,0` | `8,0` | `12,8` |
| `herramientas_hierro` | Outils de Forge et de Coupe | `cantera` | `45,00` | `15,0` | `2,0` | `3,2` |
| `cebada_malta` | Orge Maltée et Houblon de la Vallée | `costa` | `12,00` | `25,0` | `6,0` | `9,6` |

*Tableau 1. Catalogue de base des matières premières dans [`CityResourceMarket.__init__()`](../../../core/resource_market.py#L40-L47), avec couplage direct au biome producteur (`origin_biome`) et demande structurelle quotidienne.*

À chaque pas de temps $\Delta t$ ticks (avec $96$ ticks par jour simulé, $f_d = \Delta t / 96$), [`simulate_consumption_and_replenishment()`](../../../core/resource_market.py#L103-L155) actualise les stocks et les prix selon quatre couplages exacts :

1. **Consommation et offre élastique des caravanes :** soit $S_c(t)$ le stock courant de la matière première $c$, $D_c$ sa consommation quotidienne, $P_c^{(0)}$ son prix de base et $P_c(t)$ son prix en vigueur. La consommation du pas vaut $C_c = D_c \cdot f_d$. Le réapprovisionnement brut $R_c^{(0)}$ dépend du passage éventuel du stock sous le tampon cible $B_c = 1{,}6 \cdot D_c$ :

$$R_c^{(0)} = \begin{cases} D_c \cdot \left(1{,}05 + \min\!\left(1{,}20,\; \max\!\left(0,\; \left(\dfrac{P_c(t)}{\max(0{,}5, P_c^{(0)})} - 1\right)\cdot 0{,}65\right)\right)\right) \cdot f_d & \text{si } S_c(t) < 1{,}6\,D_c \\[10pt] 0{,}82\,D_c \cdot f_d & \text{si } S_c(t) \ge 1{,}6\,D_c \end{cases}$$

2. **Couplage climatique, droits de douane et subvention d'urgence :** soit $\mathcal{B}_{\text{cut}}$ l'ensemble des biomes dont la route est interrompue, $\tau_{\text{tar}}$ le droit de douane sur les caravanes en vigueur et $\mathbb{I}_{\text{sub}} \in \{0, 1\}$ l'activation du décret `EMERGENCY_SUBSIDY` (applicable à `harina` et `trigo`). Le facteur douanier s'écrit $\phi_{\text{tar}} = \max(0{,}65,\; 1 - \max(0,\; \tau_{\text{tar}} - 0{,}05)\cdot 1{,}4)$. Le réapprovisionnement effectif $R_c$ vaut alors :

$$R_c = R_c^{(0)} \cdot \begin{cases} 0{,}15 & \text{si } \text{origin}(c) \in \mathcal{B}_{\text{cut}} \\ \phi_{\text{tar}} & \text{sinon} \end{cases} \;+\; 0{,}45\,D_c\,f_d \cdot \mathbb{I}_{\text{sub}} \cdot \mathbb{I}_{c \in \{\text{harina}, \text{trigo}\}}$$

3. **Mise à jour du stock et élasticité des prix par pénurie :** après la mise à jour $S_c(t+\Delta t) = \max(0,\; S_c(t) - C_c + R_c)$, [`MarketCommodity.update_price_from_scarcity()`](../../../core/resource_market.py#L27-L36) calcule le ratio de couverture sur `3` jours de consommation :

$$\rho_c = \frac{\max(0{,}01,\; S_c)}{\max(1{,}0,\; 3\,D_c)}, \qquad m(\rho_c) = \begin{cases} 1 + 2{,}5\,(1 - \rho_c) & \text{si } \rho_c < 1 \\[6pt] \max\!\big(0{,}50,\; 1 - 0{,}15\,(\rho_c - 1)\big) & \text{si } \rho_c \ge 1 \end{cases}$$

$$P_c^{\text{raw}} = \text{clip}\!\left(P_c^{(0)} \cdot m(\rho_c),\; P_c^{\min},\; P_c^{\max}\right), \qquad P_c = \begin{cases} \max(P_c^{\min},\; 0{,}80\,P_c^{\text{raw}}) & \text{si } \mathbb{I}_{\text{sub}}=1 \land c \in \{\text{harina}, \text{trigo}\} \\ P_c^{\text{raw}} & \text{sinon} \end{cases}$$

Lorsque l'Assemblée approuve `SOLIDARITY_PRICE_CAP` avec le multiplicateur $\kappa_{\text{cap}} = 2{,}0$, le plafond $P_c^{\max}$ de toutes les matières premières de base est recalculé dynamiquement à $\max(2\,P_c^{\min},\; \kappa_{\text{cap}}\,P_c^{(0)})$ ([`core/resource_market.py#L123-L124`](../../../core/resource_market.py#L123-L124)), ce qui empêche les spirales spéculatives sans geler totalement le signal-prix. En revanche, les produits artisanaux créés par des PNJ (`comm.producer_npc is not None`) ne sont jamais réapprovisionnés par des caravanes externes (`replenished = 0.0`, consommation mise à l'échelle `×0,45`) : leur offre dépend exclusivement de la production physique autonome de l'artisan (**Article 04**).

4. **Rétroaction narrative automatique :** au sein de [`step_market_with_climate_and_politics()`](../../../core/services/economy_politics_service.py#L298-L324), dès que des coupures climatiques d'approvisionnement sont détectées (`last_supply_disruptions`), le moteur engendre automatiquement un attracteur dynamique `attr_escasez_climatica` dans `NarrativeFieldManager` (poids `1,8`, demi-vie `48` ticks) qui sensibilise toute la population à la crise et rend possible la convocation contextuelle de l'Assemblée.

Le **Diagramme 2** illustre la boucle causale fermée complète entre climat, topologie, marché, champ narratif et législation :

```mermaid
flowchart TD
    CLIM["Climat par Biome<br/>Tempête sur granja / bosque"] --> TOPO["SpatialTopologyNetwork<br/>30 cols · check_pass_transit()"]
    TOPO --> CUT{"Route vers Oakhaven<br/>bloquée ?"}
    CUT -- "Non" --> NORM["Réapprovisionnement élastique normal<br/>multiplié par le facteur douanier"]
    CUT -- "Oui" --> DROP["Caravanes réduites à 15 %<br/>last_supply_disruptions actif"]
    DROP --> MKT["CityResourceMarket<br/>Chute du stock · Pénurie prix jusqu'à 3,5×"]
    NORM --> MKT
    MKT --> ATTR["NarrativeFieldManager<br/>Création attr_escasez_climatica (poids 1,8)"]
    ATTR --> PROP["GovernanceEngine<br/>propose_contextual_motion()"]
    PROP --> VOTE["Assemblée de 4 Factions<br/>Vote rationnel + ToM + Biais Social"]
    VOTE --> ENACT{"Motions adoptées ?<br/>(yes > no)"}
    ENACT -- "EMERGENCY_SUBSIDY" --> SUB["Trésor −20 MP/usage<br/>+45 % stock extra · −20 % prix farine/blé"]
    ENACT -- "SOLIDARITY_PRICE_CAP" --> CAP["Plafond P_max = 2,0 × P_base<br/>Freine la spéculation bois/blé"]
    ENACT -- "Rejetée" --> FREE["Marché sans intervention<br/>Risque de rupture totale"]
    SUB --> LAW["BiTemporalStore + SQLite<br/>ley_vigente · query_policy_as_of()"]
    CAP --> LAW
    LAW --> MKT
```

*Diagramme 2. Boucle causale fermée (`flowchart TD`) couplant climat régional, topologie des cols, formation endogène des prix, émergence d'attracteurs narratifs, délibération parlementaire et exécution fiscale sur le marché.*

### 2.2 Expérience Contrôlée sur 7 Jours (`672` Ticks) : Trois Branches Parallèles

Afin d'isoler quantitativement l'effet du climat et celui de la réponse législative sans variables confondantes, nous avons exécuté trois branches jumelles sur `7` jours (`672` ticks, échantillonnés tous les `12` ticks) à partir de conditions initiales rigoureusement identiques (`harina = 15,00 MP`, `stock = 30,0 u.`, `madera_roble = 10,00 MP`, `Trésor = 120,0 MP`) :

- **Branche 1 — Climat Normal (Contrôle) :** toutes les routes restent dégagées pendant les `7` jours.
- **Branche 2 — Tempête sans Intervention :** une violente tempête bloque `granja` et `bosque` durant les Jours 2 à 5 (`T-96` à `T-480`), sans aucune intervention de l'Assemblée.
- **Branche 3 — Tempête + Intervention de l'Assemblée :** tempête identique (`T-96` à `T-480`), mais l'Assemblée délibère et adopte `EMERGENCY_SUBSIDY` à `T-288` (`5 YES / 0 NO`) ainsi que `SOLIDARITY_PRICE_CAP` (`2,0×`) à `T-360` (`5 YES / 0 NO`), en renouvelant la subvention selon sa durée de validité.

La **Figure 2** et le **Tableau 2** présentent l'évolution empirique complète capturée directement sur `CityResourceMarket` + `GovernanceEngine`.

![Couplage Climat → Cols → Marché → Assemblée Législative sur 7 Jours (672 Ticks)](images/art05_fig02_economia_clima_mercado_subsidio_7dias.svg)

*Figure 2. Simulation contrôlée sur `7` jours (`672` ticks) en trois branches : (A) prix de la farine blanche (`MP`) sous temps clair, tempête sans intervention et tempête avec subvention + plafond solidaire ; (B) effondrement du stock physique de farine jusqu'à `0,00 u.` contre un tampon amorti de `12,15 u.` ; (C) maintien du prix du bois au plafond légal de `20,00 MP` (`2,0×`) contre `23,67 MP` sans plafond, couplé au décaissement réel sur le Trésor (`120,0 → 60,0 MP`).*

| Indicateur Économique (`7` jours · `672` ticks) | Branche 1 : Climat Normal | Branche 2 : Tempête sans Loi | Branche 3 : Tempête + Assemblée | Effet Net de l'Assemblée (B3 vs B2) |
| :--- | :---: | :---: | :---: | :---: |
| **Pic de prix `harina` (`MP`)** | `30,96` | **`52,49`** (`3,50×`) | **`36,89`** (`2,46×`) | **`−15,60 MP` (`−29,7 %`)** |
| **Prix final `harina` au Jour 7 (`MP`)** | `30,96` | `32,43` | **`21,74`** | **`−10,69 MP` (`−33,0 %`)** |
| **Stock minimal de `harina` (`u.`)** | `17,23` | **`0,00`** (*rupture* totale) | **`12,15`** | **`+12,15 u.`** (évite la disette) |
| **Stock final de `harina` au Jour 7 (`u.`)** | `17,23` | `16,05` | **`20,26`** | **`+4,21 u.` (`+26,2 %`)** |
| **Pic de prix `trigo` (`MP`)** | `8,60` | **`23,32`** (`2,92×`) | **`12,47`** (`1,56×`) | **`−10,85 MP` (`−46,5 %`)** |
| **Pic de prix `madera_roble` (`MP`)** | `10,00` | **`23,67`** (`2,37×`) | **`20,00`** (`2,00×` plafond) | **`−3,67 MP` (`−15,5 %`)** |
| **Trésor Communal final (`MP`, base `120,0`)** | `120,0` | `120,0` | **`60,0`** | **`−60,0 MP` coût fiscal réel** |

*Tableau 2. Comparatif quantitatif des trois branches de l'expérience climatique–marchande de `7` jours (`scratch/art05_empirical_data.json`). On relèvera le compromis fiscal réaliste (*trade-off*) : l'Assemblée évite la rupture d'approvisionnement en farine et ampute de près de `30 %` l'inflation de pointe, mais sacrifie la moitié de la réserve du Trésor Communal (`60,0 MP`), créant une pression budgétaire pour les futures motions fiscales.*

---

## 3. Gouvernance Émergente, 4 Factions, Vote Rationnel et Historique Législatif Bi-Temporel (Phase 6B)

Inspiré des principes de gouvernance polycentrique d'Elinor Ostrom [1] et des modèles économiques de décision électorale rationnelle d'Anthony Downs [8], [`core/governance_engine.py`](../../../core/governance_engine.py) transforme la politique en un processus institutionnel auditable, sans texte opaque ni résultats préprogrammés.

### 3.1 Recensement Réel des 4 Factions sur les `205` PNJ

Au démarrage du monde, [`GovernanceEngine.register_population_factions()`](../../../core/governance_engine.py#L124-L133) classe de manière déterministe chacun des `205` habitants via [`assign_faction_for_npc(role, biome_id)`](../../../core/governance_engine.py#L51-L63) dans l'une des quatre factions définies dans [`FACTIONS_CATALOG`](../../../core/governance_engine.py#L19-L48) :

| Faction (`faction_id`) | Nom Institutionnel | Population (`N=205`) | Part (%) | Plafond Fiscal Préféré | Priorités Programmatiques |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `gremio_artesanos` | Guilde des Artisans et Ateliers de la Vallée | **`148`** | **`72,2 %`** | `10 %` | `precios_justos`, `impuestos_bajos`, `subsidio_escasez`, `obras_comunales` |
| `camara_mercantil` | Chambre Marchande et Douanes de Bahiagris | **`27`** | **`13,2 %`** | `16 %` | `libre_precio`, `tesoreria_solida`, `aranceles`, `contratos` |
| `guardia_comarcal` | Garde Comtale et Patrouille des Cols | **`18`** | **`8,8 %`** | `15 %` | `orden`, `tesoreria_solida`, `boicot_estafadores`, `obras_comunales` |
| `circulo_erudito` | Cercle Érudit et Sacerdotal de l'Aube | **`12`** | **`5,9 %`** | `12 %` | `solidaridad`, `subsidio_escasez`, `obras_comunales`, `cultura` |

*Tableau 3. Répartition réelle des quatre factions sur le recensement intégral des `205` habitants d'Aethelgard ([`core/governance_engine.py#L19-L63`](../../../core/governance_engine.py#L19-L63)).*

### 3.2 Taxonomie des 6 Motions Contextuelles et Fonction d'Utilité Électorale

Par l'intermédiaire de [`propose_contextual_motion()`](../../../core/governance_engine.py#L203-L298), tout agent peut déposer des motions qui émanent de l'état vivant du monde (ou par sélection contextuelle automatique face à une crise de marché, un trésor bas, une fraude inscrite dans le cortex bi-temporel ou des parcelles constructibles libres) :

1. `LOWER_TAXES` : abaisse l'impôt commercial de `−4 %` (plancher `4 %`).
2. `RAISE_TAXES` : relève l'impôt commercial de `+4 %` (plafond `18 %`) afin d'assainir le Trésor.
3. `EMERGENCY_SUBSIDY` : décaisse `20,0 MP` du Trésor (si les fonds suffisent) pour activer une subvention farine/blé durant `192` ticks (`2` jours).
4. `SOLIDARITY_PRICE_CAP` : fixe un plafond de prix `2,0×` sur les matières premières durant `192` ticks (`2` jours).
5. `COMMUNAL_BUILD_GRANT` : alloue `35,0 MP` du Trésor à une parcelle constructible disponible (en apportant l'équivalent en matériaux dans `WorldServer`).
6. `GUILD_BOYCOTT` : décrète un **embargo commercial officiel** contre une entité frauduleuse (`boycotted_entities`) qui bloque les transactions dans tout Aethelgard, y compris auprès de marchands n'ayant jamais été escroqués directement.

Pour chaque votant $i$ et chaque motion $m$ soumise par le promoteur $p$, [`evaluate_voter_decision()`](../../../core/governance_engine.py#L300-L420) calcule une **utilité électorale scalaire bornée** $V(i, m) \in [-1{,}0,\; +1{,}0]$ assortie d'une justification traçable en langage naturel (`rationale`) :

$$V(i, m) = \text{clip}\!\Big( U_{\text{fac}}(i, m) + U_{\text{prop}}(i, p) + U_{\text{ToM}}(i, p) + U_{\text{rel}}(i, p) + \Delta_{\text{soc}}(i, p),\; -1{,}0,\; +1{,}0 \Big)$$

où :
- $U_{\text{fac}}(i, m)$ agrège l'alignement factionnel, la liquidité personnelle en argent (`silver_coins`), la santé du Trésor Communal (`treasury_silver`), les valeurs fondamentales (`core_values`) et les faits bi-temporels de fraude connus de $i$ ([`core/governance_engine.py#L317-L380`](../../../core/governance_engine.py#L317-L380)).
- $U_{\text{prop}}(i, p) = +0{,}60 \cdot \mathbb{I}_{i = p}$ reflète l'impulsion du promoteur en faveur de sa propre initiative.
- $U_{\text{ToM}}(i, p) = -0{,}45 \cdot s_{i \to p}^{\text{ToM}} \cdot \mathbb{I}_{s_{i \to p}^{\text{ToM}} \ge 0{,}35}$ pénalise les propositions émanant d'agents frappés de suspicion épistémique.
- $U_{\text{rel}}(i, p) = +0{,}25 \cdot \text{sentiment}(i \to p)$ intègre la valence relationnelle stockée dans `VanguardCognitiveCortex`.
- $\Delta_{\text{soc}}(i, p) \in [-0{,}55,\; +0{,}45]$ introduit le **biais social et de parenté de Phase 7** calculé par [`SocialBondsEngine.get_political_social_bias()`](../../../core/social_bonds_engine.py#L303-L333) (analysé en Section 6.2).

Le verdict individuel obéit à une règle à trois bandes dotée d'un seuil symétrique d'indifférence $\theta = 0{,}15$ :

$$\text{Vote}(i, m) = \begin{cases} \texttt{YES} & \text{si } V(i, m) \ge +0{,}15 \\ \texttt{NO} & \text{si } V(i, m) \le -0{,}15 \\ \texttt{ABSTAIN} & \text{si } |V(i, m)| < 0{,}15 \end{cases}$$

La motion n'est promulguée dans [`conduct_assembly_vote()`](../../../core/governance_engine.py#L422-L496) qu'à la **majorité stricte** ($\text{YES} > \text{NO}$) : **une égalité entraîne le rejet**. Lorsqu'elle est adoptée, [`_enact_motion()`](../../../core/governance_engine.py#L498-L571) exécute la modification fiscale/économique réelle, inscrit un enregistrement dans `policy_history` interrogeable temporellement via [`query_policy_as_of(key, tick)`](../../../core/governance_engine.py#L189-L201), insère un fait bi-temporel `ley_vigente` dans le cortex de tous les agents hydratés et émet un attracteur dynamique `attr_ley_*` dans le champ narratif.

### 3.3 Parlement Équilibré Empirique (`6` Motions × `8` Votants)

Pour examiner la confrontation idéologique entre les quatre factions sans que la majorité démographique artisanale n'occulte l'équilibre délibératif, nous avons évalué les `6` motions au sein d'un parlement paritaire de `8` citoyens (`2` représentants par faction : `Valia` et `Bruno` pour les Artisans ; `Julian` et `Samira` pour la Chambre Marchande ; `Belisario` et `Roderick` pour la Garde Comtale ; `Elena` et `Marta` pour le Cercle Érudit). La **Figure 3** expose le recensement complet des `205` PNJ ainsi que la carte thermique des `48` votes individuels et de leurs scores exacts.

![Recensement des 4 Factions sur 205 PNJ et Matrice de Vote du Parlement (6 Motions × 8 Votants)](images/art05_fig03_facciones_205_y_matriz_votacion_asamblea.svg)

*Figure 3. (À gauche) Répartition réelle des `205` habitants d'Aethelgard dans les quatre factions institutionnelles et leurs priorités programmatiques. (À droite) Matrice complète des `6` motions × `8` parlementaires avec utilité exacte $V(i, m)$, verdict (`YES`/`NO`/`ABST`), impact sur le Trésor et issue finale.*

Trois enseignements majeurs se dégagent de cette matrice de `48` suffrages :

1. **Blocage législatif réel sur égalité fiscale (`LOWER_TAXES`) :** avec un Trésor modéré (`70,0 MP < 90,0 MP`), la coalition Artisans + Érudits vote `YES` (`Valia +1,00`, `Bruno +0,70`, `Elena +0,35`, `Marta +0,35`), mais la Chambre Marchande et la Garde Comtale opposent un blocage unanime (`−0,45` pour les quatre) par crainte de déstabiliser les finances comtales. Le score de **`4 YES / 4 NO` rejette la baisse d'impôts**, attestant d'une tension politique authentique.
2. **Alignement pragmatique en temps de crise (`RAISE_TAXES`, `EMERGENCY_SUBSIDY`, `SOLIDARITY_PRICE_CAP`) :** lorsque le Trésor descend à `55,0 MP`, le Cercle Érudit rejoint la Chambre Marchande et la Garde (`+0,30`), faisant adopter la hausse fiscale (`6Y/2N`) contre l'opposition artisanale (`−0,15`). Sur `SOLIDARITY_PRICE_CAP`, la Chambre Marchande défend seule la liberté des prix (`Julian −0,45`, `Samira −0,45`), mais s'incline `6Y/2N`. Sur `EMERGENCY_SUBSIDY`, `Julian` s'abstient (`0,00`) tandis que les `7` autres votent `YES`, décaissant exactement `20,0 MP` (`110,0 → 90,0 MP`).
3. **Embargo sur preuves et principes (`GUILD_BOYCOTT` contre `Malcor`) :** seuls `Valia` (victime disposant d'un fait bi-temporel de fraude, `+0,70`) et `Belisario` (promoteur issu de la Garde, `+1,00`), rejoints par `Bruno` et `Samira` (en vertu de valeurs d'honnêteté/commerce équitable, `+0,35`), franchissent le seuil, adoptant le boycott par **`4 YES / 0 NO / 4 ABSTAIN`** — ce qui bloque immédiatement `Malcor` vis-à-vis d'un tiers non lésé (`Kaelen`, vérifié au Benchmark `#16`).

---

## 4. Agentivité Économique Bilatérale, Réputation Commerciale à 5 Niveaux, Diffusion Guildienne et Crédit (Phase 6A)

Tandis que `CityResourceMarket` et `GovernanceEngine` régulent la macroéconomie comtale, les échanges interindividuels reposent sur quatre modules couplés : [`core/agency_tools.py`](../../../core/agency_tools.py), [`core/social_institutions.py`](../../../core/social_institutions.py), [`core/reputation_commerce.py`](../../../core/reputation_commerce.py) et [`memory/social_diffusion.py`](../../../memory/social_diffusion.py).

### 4.1 `SocialReputationEngine` : Politique Commerciale en $<0{,}05\text{ ms}$ et Règle de Provenance `0,40`

Avant de conclure toute transaction (joueur↔PNJ aussi bien que PNJ↔PNJ), [`SocialReputationEngine.evaluate_commercial_policy()`](../../../core/reputation_commerce.py#L58-L169) fusionne en moins de `0,05 ms` et **`0` jeton LLM** trois couches du cortex du vendeur relatives à l'interlocuteur $j$ :

1. **Graphe de relations (`cortex.relations`) :** pondère les relations positives (`GRATEFUL_TO +0,65`, `FAMILY_OF +0,55`, `INDEBTED_TO +0,45`, `ALLIED_WITH +0,40`, `TRUSTS +0,35`, `APPRENTICE_OF +0,35`) et négatives (`SCAMMED_BY −0,80`, `DECEIVED_BY −0,75`, `HOSTILE_TO −0,70`, `SUSPECTS −0,50`) multipliées par $\max(0{,}35, |w_r|)$.
2. **Faits bi-temporels en vigueur (`bi_temporal.query_current_facts()`) :** détecte `alerta_estafa` (`−0,45`) ou `estatus_confianza`/`reputacion_comercial` positive (`+0,42`), pondérés par un **facteur épistémique de provenance** $\alpha_{\text{src}}$ :

$$\alpha_{\text{src}} = \begin{cases} 1{,}00 & \text{si expérience directe } (\texttt{direct\_observation}) \\ 0{,}40 & \text{si transmission sociale ou rumeur } (\texttt{social\_transmission}) \end{cases}$$

3. **Théorie de l'Esprit (`sheet.tom`) :** si le niveau de suspicion $s_{\text{ToM}} > 0{,}15$ ou si des tromperies enregistrées $n_{\text{dec}} > 0$ existent, le moteur retranche $\Delta_{\text{ToM}} = -\big(0{,}45\cdot\max(0, s_{\text{ToM}} - 0{,}10) + \min(0{,}25,\; 0{,}12\,n_{\text{dec}})\big)$.

Le score borné $T(i, j) \in [-1{,}0,\; +1{,}0]$ détermine de façon déterministe le palier commercial (`CommercialPolicy`) :

| Palier Commercial (`tier`) | Seuil $T(i, j)$ | Multiplicateur de Prix | Commerce Autorisé ? | Inspection des Pièces ? | Preuve Empirique Mesurée dans Aethelgard |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `TRUSTED_BENEFACTOR` | $T \ge +0{,}40$ | **`0,80×`** (`−20 %`) | Oui | Non | `Valia → Bienfaiteur` : $T = +1{,}000$ (`GRATEFUL_TO +0,60` + `2× gratitude +0,42`) |
| `FRIENDLY` | $+0{,}15 \le T < +0{,}40$ | **`0,90×`** (`−10 %`) | Oui | Non | `Valia → Ami` : $T = +0{,}158$ (`TRUSTS +0,16`) |
| `NEUTRAL` | $-0{,}20 < T < +0{,}15$ | **`1,00×`** (standard) | Oui | Non | `Valia → Inconnu` : $T = 0{,}000$ (aucun précédent) |
| `SUSPICIOUS` | $-0{,}55 < T \le -0{,}20$ | **`1,30×`** (`+30 %`) | Oui (prudence) | **Oui** | `Bruno/Tressa/Kaelen → Escroc` (rumeur 1–3 sauts) : **$T = -0{,}467$**, `ToM = 0,350` |
| `BLACKLISTED_FRAUDSTER` | $T \le -0{,}55$ | **`0,00×`** (veto total) | **Non (0 tok)** | **Oui** | `Valia → Escroc` (victime directe) : **$T = -1{,}000$**, `ToM = 0,750` |

*Tableau 4. Table de vérité et mesures empiriques des cinq paliers de [`SocialReputationEngine`](../../../core/reputation_commerce.py#L42-L169).*

On observera la **propriété épistémique déterminante** qui sépare l'expérience directe de la rumeur guildienne : lorsqu'un escroc paie `Valia` en fausse monnaie, celle-ci le place immédiatement en `BLACKLISTED_FRAUDSTER` ($T = -1{,}000$, `allow_trade = False`, blocage en `0` jeton LLM). En partageant l'espace de la taverne avec `Bruno`, [`SocialKnowledgeDiffusionEngine.diffuse_knowledge_in_location()`](../../../memory/social_diffusion.py#L36-L273) propage l'alerte avec `source_type="social_transmission"`. Grâce au facteur $\alpha_{\text{src}} = 0{,}40$, `Bruno` — puis `Tressa` au 2ᵉ saut et `Kaelen` au 3ᵉ saut — n'inflige pas de veto absolu sans preuve directe, mais converge exactement vers **`SUSPICIOUS`** ($T = -0{,}467 = -0{,}17_{\text{graphe}} - 0{,}18_{\text{rumeur}} - 0{,}11_{\text{ToM}}$), exige un contrôle physique des pièces et applique une majoration dissuasive de **`+30 %`** (`1,30×`). Ce n'est que si l'Assemblée ratifie un `GUILD_BOYCOTT` officiel (Section 3.3) que le veto s'élève au rang d'interdiction comtale absolue.

### 4.2 Outils Bilatéraux (`NPCAgencyToolbox`), `MoralLedger` et Prêts `0 %` vs `+10 %`

[`NPCAgencyToolbox`](../../../core/agency_tools.py#L41-L440) expose un catalogue typé (`TOOL_SCHEMAS`, [`core/agency_tools.py#L32-L39`](../../../core/agency_tools.py#L32-L39)) de `5` actions économiques auditables que tout PNJ hydraté peut exécuter avec des effets réels sur l'argent, les inventaires, les impôts, les relations et la mémoire morale :

1. **Commerce bilatéral (`trade_with_npc`, [`L51-L125`](../../../core/agency_tools.py#L51-L125)) :** vérifie l'absence d'embargo `is_boycotted()` et la politique `allow_trade` du vendeur, applique le multiplicateur réputationnel au prix du marché, débite l'argent de l'acheteur, verse l'impôt en vigueur via `GovernanceEngine.collect_tax()` et crée des arêtes réciproques `TRADES_WITH` dans les deux cortex.
2. **Contrats bilatéraux formels (`propose_contract` / `settle_due_contracts`, [`L126-L222`](../../../core/agency_tools.py#L126-L222)) :** enregistre un `SocialContract` ([`core/social_institutions.py#L11-L25`](../../../core/social_institutions.py#L11-L25)) muni d'une échéance. Lorsqu'il est honoré (`Valia ↔ Bruno`, `12,0 MP`, impôt perçu `0,96 MP` à `8 %`), il inscrit une faveur dans [`MoralLedger`](../../../core/social_institutions.py#L35-L81) (`+0,35`) ; en cas de défaut (`Tressa ↔ Bruno`), il enregistre un grief (`−0,40`) et accroît la suspicion `ToM` (`+0,22`).
3. **Système de crédit différencié par parenté (`request_loan` / `settle_due_loans`, [`L224-L325`](../../../core/agency_tools.py#L224-L325)) :** lorsqu'un emprunteur sollicite un prêt $L$, le moteur consulte le graphe de `KinshipEngine` afin de distinguer le **crédit solidaire familial** du **crédit commercial standard** :

$$\text{Remboursement}(b, l, L) = \begin{cases} L \cdot 1{,}00 \;\;(\mathbf{0\,\%\text{ d'intérêt}}) & \text{si } b \text{ et } l \text{ sont parents directs ou alliés} \\ L \cdot 1{,}10 \;\;(\mathbf{+10\,\%\text{ d'intérêt}}) & \text{si prêt commercial entre non-parents} \end{cases}$$

Dans notre épreuve empirique appariée portant sur `20,0 MP` à échéance de `20` ticks :
- **Prêt familial (`Bruno → Hal`, père→fils) :** a exigé exactement **`20,0 MP`** (`0 %`), a été remboursé à échéance et a porté le solde du `MoralLedger` de `Bruno` envers `Hal` à **`+0,35`**.
- **Prêt commercial (`Valia → Tressa`, non-parents) :** a exigé **`22,0 MP`** (`+10 %`), a fait défaut pour insolvabilité et a fait chuter le `MoralLedger` de `Valia` envers `Tressa` à **`−0,55`**, faisant grimper sa suspicion `ToM` jusqu'à **`0,40`**.
4. **Mécénat autonome d'ouvrages communaux (`contribute_to_communal_build`, [`L327-L378`](../../../core/agency_tools.py#L327-L378)) :** permet à un PNJ solvable d'investir de l'argent dans l'une des `100` parcelles constructibles du comté (`+12` bois et `+10` pierre par contribution ou achèvement d'ouvrage), générant des faits bi-temporels de mécénat et une gratitude communautaire.

La **Figure 4** visualise conjointement les cinq paliers de réputation, la chaîne de diffusion guildienne en `3` sauts et le contraste mesuré entre prêts familiaux, commerciaux et contrats.

![Réputation Commerciale à 5 Niveaux, Diffusion Guildienne en 3 Sauts et Système de Crédit/Contrats](images/art05_fig04_reputacion_5niveles_difusion_y_credito.svg)

*Figure 4. (À gauche) Paliers de `SocialReputationEngine`, multiplicateurs de prix (`0,80×` à `0,00×`) et convergence invariante de la diffusion guildienne en `3` sauts (`Valia → Bruno → Tressa → Kaelen` : $T = -0{,}467$, `ToM = 0,350`, `1,30×`). (À droite) Comparatif empirique entre prêt familial à `0 %` remboursé (`+0,35` dans `MoralLedger`), prêt commercial à `+10 %` en défaut (`−0,55` et `ToM = 0,40`) et règlement de contrats bilatéraux.*

---

## 5. Graphe Généalogique sur 3 Générations, Pare-Feu Anti-Consanguinité et Démographie Vivante (Phase 7A)

Contrairement aux systèmes qui stockent le nom de famille comme une simple chaîne descriptive, [`core/kinship_engine.py`](../../../core/kinship_engine.py) (`961` lignes) bâtit un **graphe généalogique orienté et inférentiel sur trois générations** capable de déduire automatiquement `12` catégories de parenté, d'interdire les unions consanguines, de célébrer mariages et divorces bi-temporels, de faire naître de nouveaux PNJ dotés d'une identité propre et de traiter le vieillissement, la mortalité optionnelle et les successions.

### 5.1 Inférence Généalogique 3G et Recensement Initial (`T = 0`)

À partir des arêtes primaires `PARENT_OF` (`parents_of[child]`, `children_of[parent]`) ainsi que des liens conjugaux actifs (`spouses`) et historiques (`ex_spouses`), [`KinshipEngine.get_relationship(a, b)`](../../../core/kinship_engine.py#L315-L358) infère dynamiquement les relations de 1ᵉʳ, 2ᵉ et 3ᵉ degré sans matérialiser de matrices denses :

- **1ᵉʳ degré :** `parent` / `child` (biologique), `spouse` / `ex_spouse` (conjugal).
- **2ᵉ degré :** `sibling` (au moins un parent en commun), `grandparent` / `grandchild` (composition de deux arêtes `PARENT_OF`).
- **3ᵉ degré :** `uncle_aunt` / `nephew_niece` (frère/sœur d'un parent ou enfant d'un frère/d'une sœur), `cousin` (enfant d'un oncle/d'une tante), `in_law` (parents ou fratrie du conjoint actuel, ou conjoint d'un frère/d'une sœur).

L'analyse réelle du recensement initial des `205` PNJ à `T = 0` ([`KinshipEngine.initialize_from_catalog()`](../../../core/kinship_engine.py#L135-L240)) révèle la structure démographique de base résumée au **Tableau 5** :

| Métrique du Recensement Généalogique (`T = 0`) | Valeur Empirique Mesurée | Détail Structurel |
| :--- | :---: | :--- |
| **Population totale de base** | **`205` PNJ** | `203` au stade `adulto`, `2` au stade `anciano` (`>65` ans) |
| **Étendue et moyenne d'âge** | **`18–68` ans** (moyenne **`38,0`**) | Cohérence générationnelle entre parents, enfants et petits-enfants |
| **Groupes / unités familiales** | **`92` groupes** (`14` clans consanguins) | Inclut foyers nucléaires, guildiens et clans sur 3 générations |
| **Mariages actifs initiaux** | **`11` couples** | `22` conjoints liés par un historique `MarriageRecord` |
| **Arêtes primaires `PARENT_OF`** | **`47` liens** | Ossature de l'arbre ascendant/descendant |
| **Paires de germains (`sibling`)** | **`20` paires** | Inférées dynamiquement par parent commun |
| **Paires grand-parent–petit-enfant (`grandparent`)** | **`5` paires** | Inférence de 2ᵉ génération (ex. `Famille Thorne`) |
| **Paires oncle/tante–neveu/nièce (`uncle_aunt`)** | **`5` paires** | Inférence collatérale de 3ᵉ degré |

*Tableau 5. Radiographie complète du graphe généalogique initial à `T = 0` (`scratch/art05_empirical_data.json`).*

### 5.2 Pare-Feu Anti-Consanguinité (`CLOSE_BLOOD_CODES`) et Arbre de la Famille Thorne

Pour garantir l'intégrité éthique et biologique de toute relation amoureuse ou matrimoniale émergente, [`CLOSE_BLOOD_CODES`](../../../core/kinship_engine.py#L35-L38) définit un ensemble fermé de **`8` codes de parenté consanguine interdite** :

$$\mathcal{C}_{\text{block}} = \{\texttt{self},\; \texttt{parent},\; \texttt{child},\; \texttt{sibling},\; \texttt{grandparent},\; \texttt{grandchild},\; \texttt{uncle\_aunt},\; \texttt{nephew\_niece}\}$$

Ce pare-feu agit à **trois niveaux simultanés** de l'architecture :
1. Dans [`SocialBondsEngine.record_social_interaction()`](../../../core/social_bonds_engine.py#L135-L136), toute interaction entre deux PNJ vérifiant `are_closely_related(a, b) == True` force de manière déterministe `bd.romantic = 0.0` et interdit la transition vers les stades `courting` ou `partner`.
2. Dans [`KinshipEngine.marry()`](../../../core/kinship_engine.py#L433-L496), toute demande de mariage vérifie d'abord l'unicité matrimoniale puis `are_closely_related(a, b)`, en rejetant avec un diagnostic explicite toute tentative relevant de $\mathcal{C}_{\text{block}}$.
3. Dans [`KinshipEngine.conceive_child()`](../../../core/kinship_engine.py#L549-L590), la conception n'est autorisée que pour les couples non consanguins (et dans le respect du plafond démographique `max_population = 260`).

La **Figure 5** reconstitue l'arbre réel sur trois générations de la **Famille Thorne** — incluant le mariage exogame autorisé entre `Nalia` et `Gervasio`, la naissance dynamique de leur fille `Brisa` (qui est instantanément inférée comme **petite-fille** de `Ronald`/`Remedios`, **nièce** de `Jarek`/`Braulio` et **cousine** d'`Aurelia`/`Cosme`) ainsi que les résultats des `5` tests du pare-feu anti-consanguinité.

![Arbre Généalogique sur 3 Générations (Famille Thorne), Naissance Dynamique de Brisa et Matrice Anti-Consanguinité](images/art05_fig05_genealogia_3generaciones_y_consanguinidad.svg)

*Figure 5. (À gauche) Graphe généalogique vérifié de la Famille Thorne sur trois générations (`G1` grands-parents `Ronald`+`Remedios` $\rightarrow$ `G2` enfants `Jarek`, `Nalia`, `Braulio` $\rightarrow$ `G3` petits-enfants `Aurelia`, `Cosme` et la fille née dynamiquement `Brisa` après l'union `Nalia`+`Gervasio`, avec inférence automatique de cousine/nièce/petite-fille). (À droite) Verdict du pare-feu `CLOSE_BLOOD_CODES` sur `5` paires de contrôle.*

### 5.3 Démographie Vivante Duale (`lab` vs `realistic`), Stades de Vie et Succession en Argent

[`DemographyConfig`](../../../core/kinship_engine.py#L41-L56) propose deux échelles temporelles sélectionnables selon l'objectif expérimental :

| Paramètre Démographique | Mode `lab` (Observation Scientifique Accélérée) | Mode `realistic` (Campagne Historique) |
| :--- | :---: | :---: |
| **Durée de gestation (`gestation_ticks`)** | `30` jours (`2 880` ticks) | `270` jours (`25 920` ticks) |
| **Durée par stade (`stage_ticks`)** | `91` jours / `1` saison (`8 736` ticks) | `6` ans (`210 240` ticks) |
| **Transition `infante → niño → aprendiz → adulto`** | Jours `0 → 91 → 182 → 273` (`3` saisons) | Âges `0 → 7 → 14 → 18` ans |
| **Plafond démographique sûr (`max_population`)** | `260` habitants | `260` habitants |
| **Mortalité naturelle (`mortality_enabled`)** | Optionnelle (`False` par défaut ; activable `>80` ans) | Optionnelle (`False` par défaut ; activable `>80` ans) |

*Tableau 6. Paramétrage dual de [`DemographyConfig`](../../../core/kinship_engine.py#L41-L56) dans `KinshipEngine`.*

Lorsque `deliver_due_births()` ([`core/kinship_engine.py#L603-L734`](../../../core/kinship_engine.py#L603-L734)) mène une gestation à terme, elle instancie un **nouvel enregistrement complet de PNJ** doté d'un prénom unique non dupliqué (`BABY_NAMES_FEMALE` / `BABY_NAMES_MALE`), d'un nom de famille, d'une résidence familiale, d'un potentiel de métier hérité de l'atelier parental (`inherited_role_potential`), d'arêtes `PARENT_OF` bidirectionnelles, d'une synchronisation immédiate avec les cortex des parents et grands-parents, et d'un rituel communautaire (`attr_nacimiento_*`). Au fil de [`tick_demography()`](../../../core/kinship_engine.py#L736-L795), les nouveau-nés parcourent les quatre stades vitaux (`infante` $\rightarrow$ `niño` $\rightarrow$ `aprendiz` affecté à l'atelier familial $\rightarrow$ `adulto` à part entière muni d'un métier).

Lorsque la mortalité naturelle optionnelle est activée (`mortality_enabled = True`), à chaque changement d'année dans `chronos.year`, tout habitant dont $\text{âge} \ge 80$ est soumis à une probabilité annuelle croissante de décès naturel ([`core/kinship_engine.py#L788-L794`](../../../core/kinship_engine.py#L788-L794)) :

$$p_{\text{death}}(\text{âge}) = \min\!\Big(0{,}65,\;\; 0{,}12 + 0{,}06 \cdot (\text{âge} - 80)\Big), \qquad \forall\,\text{âge} \ge 80$$

En cas de décès, [`_process_natural_passing()`](../../../core/kinship_engine.py#L797-L863) retire le PNJ du recensement actif et de son lieu, marque le conjoint survivant comme `viudo`, inscrit un souvenir de deuil chez les proches, émet un attracteur de funérailles et **partage équitablement la masse successorale en pièces d'argent (`estate_silver`)** entre les héritiers directs (conjoint + enfants), comme le confirment la succession de `Ronald` (`120,0 MP` réparties entre `Remedios` et ses enfants au Benchmark `#18`) ainsi que la simulation démographique sur `3` ans (`1 095` jours) illustrée à la **Figure 6**.

![Démographie Vivante sur 3 Ans (Mode Lab) : Naissances, Transitions de Stades de Vie et Mortalité avec Héritage](images/art05_fig06_demografia_viva_3anios_etapas_herencia.svg)

*Figure 6. Simulation démographique longitudinale sur `3` ans (`1 095` jours en mode `lab`, `mortality_enabled = True`) : (À gauche) évolution de la population totale (`205 → 210 → 209`) avec `5` naissances dynamiques (`Brisa`, `Celia`, `Aarón`, `Brais`, `Ciro`), `15` transitions de stade (`infante → niño → aprendiz → adulto`) et `1` décès naturel de vieillesse (`Yvaine`, `81` ans à `T-70560`, succession `96,0 MP`). (À droite) Détail de la courbe de risque de mortalité $p_{\text{death}}(\text{âge})$ et du partage successoral vérifié (`Ronald : 120,0 MP`).*

---

## 6. Réseau de Liens Sociaux 5D, Népotisme Électoral et Mentorat *Voyager* (Phase 7A)

La parenté définit les liens structurels de sang et d'alliance, mais le tissu affectif quotidien — amitiés, cours amoureuses, rivalités marchandes, inimitiés mortelles et transmissions artisanales maître–apprenti — réside dans [`core/social_bonds_engine.py`](../../../core/social_bonds_engine.py) (`364` lignes). En accord avec les travaux de Granovetter sur la force des liens faibles [21], la limite cognitive sociale de Dunbar [22] et la proximité relationnelle de *Humanoid Agents* [17], le moteur représente chaque relation dyadique par un **vecteur continu pentadimensionnel (`SocialBond`)** borné en RAM afin d'éviter l'explosion combinatoire $O(N^2)$ de `20 910` paires possibles sur `205` agents.

### 6.1 Vecteur 5D, Automate à 8 Stades et Élagage des Liens Superficiels (`max_bonds = 2 500`)

Chaque arête non orientée identifiée par `pair_key(a, b)` ([`L53-L55`](../../../core/social_bonds_engine.py#L53-L55)) maintient cinq dimensions continues :

$$\mathbf{b}_{a,b} = \Big(\text{affinity} \in [-1, 1],\; \text{trust} \in [0, 1],\; \text{romantic} \in [0, 1],\; \text{respect} \in [0, 1],\; \text{familiarity} \in [0, 1]\Big)$$

Après chaque interaction sociale enregistrée par [`record_social_interaction()`](../../../core/social_bonds_engine.py#L119-L146), la familiarité augmente de `+0,06` (plafond `1,00`), la composante romantique est forcée à `0,0` si `are_closely_related(a, b)` est vrai, et [`_compute_stage()`](../../../core/social_bonds_engine.py#L99-L117) classe de façon déterministe le lien dans l'un des **`8` stades discrets** ordonnés par priorité :

1. **Conjoint actif (`is_spouse`) :** `partner` si $\text{affinity} > -0{,}25$ ; sinon rétrogradation vers `rival`.
2. **Hostilité sévère :** `enemy` si $\text{affinity} \le -0{,}60$ ; `rival` si $-0{,}60 < \text{affinity} \le -0{,}25$.
3. **Axe romantique (uniquement si `not close_blood`) :** `partner` si $\text{romantic} \ge 0{,}72 \land \text{affinity} \ge 0{,}50$ ; `courting` si $\text{romantic} \ge 0{,}42 \land \text{affinity} \ge 0{,}30$.
4. **Axe amical et de connaissance :** `close_friend` si $\text{affinity} \ge 0{,}68 \land \text{trust} \ge 0{,}60$ ; `friend` si $\text{affinity} \ge 0{,}32$ ; `acquaintance` si $\text{familiarity} \ge 0{,}15$ ; et `stranger` dans tous les autres cas.

Lorsque le nombre total de liens dépasse `2 500` (~`24` liens actifs en moyenne par habitant, maintenant une topologie de liens forts et de ponts faibles utiles bien en deçà du seuil de Dunbar [22]), [`prune_stale_stranger_bonds()`](../../../core/social_bonds_engine.py#L148-L165) purge exclusivement les paires au stade `stranger`/`acquaintance` présentant $|\text{affinity}| < 0{,}20$, $\text{romantic} = 0{,}0$, $\le 2$ interactions et une inactivité $\ge 288$ ticks (`3` jours), ramenant la table à `85 %` du plafond (`2 125`) sans jamais effacer d'amitiés, de cours, de famille ni de rivalités.

Le **Diagramme 3** formalise l'automate fini complet d'un lien 5D :

```mermaid
stateDiagram-v2
    [*] --> stranger : "Première rencontre (familiarity < 0,15)"
    stranger --> acquaintance : "familiarity >= 0,15"
    stranger --> [*] : "Élagage O(N^2) si inactif >= 288t et |af| < 0,20"
    acquaintance --> [*] : "Élagage O(N^2) si inactif >= 288t et <= 2 inter."
    acquaintance --> friend : "affinity >= 0,32"
    friend --> close_friend : "affinity >= 0,68 et trust >= 0,60"
    friend --> courting : "not close_blood · rom >= 0,42 et af >= 0,30"
    close_friend --> courting : "not close_blood · rom >= 0,42 et af >= 0,30"
    courting --> partner : "rom >= 0,72 et af >= 0,50 (ou Mariage)"
    acquaintance --> rival : "affinity <= -0,25"
    friend --> rival : "affinity <= -0,25"
    partner --> rival : "crise conjugale (affinity <= -0,25)"
    rival --> enemy : "affinity <= -0,60 (trahison / révélation)"
    partner --> enemy : "infidélité exposée + divorce (af = -0,75)"
```

*Diagramme 3. Automate d'états finis (`stateDiagram-v2`) des `8` stades de `SocialBond` dans [`core/social_bonds_engine.py#L99-L165`](../../../core/social_bonds_engine.py#L99-L165), incluant la protection anti-consanguinité et l'élagage des liens superficiels obsolètes.*

Dans notre exécution empirique portant sur l'ensemble de la population de `205` PNJ pendant **`10` jours simulés (`960` ticks)**, le réseau affectif est passé de **`78` liens germes** initiaux (`11` `partner`, `47` `close_friend`, `20` `friend` issus des familles à `T = 0`) à **`603` liens actifs** (`×7,73` de croissance organique) : `310` `stranger`, `154` `acquaintance` (ponts faibles de Granovetter [21]), `41` `friend`, `70` `close_friend`, `4` couples émergents en `courting` (par exemple `Nemesio de Recolectores ↔ Saturnina` avec `affinity = 0,60, trust = 0,75, romantic = 0,56`) et `24` `partner`.

### 6.2 Népotisme Électoral et Rivalité Politique (`get_political_social_bias`)

Dans les sociétés réelles, la politique n'est jamais purement idéologique : les liens familiaux, les amitiés profondes, les divorces traumatisants et les rivalités infléchissent le vote sur des initiatives pourtant identiques. [`SocialBondsEngine.get_political_social_bias()`](../../../core/social_bonds_engine.py#L303-L333) injecte dans `GovernanceEngine` (Section 3.2) un biais additif et auditable $\Delta_{\text{soc}}(v, p) \in [-0{,}55,\; +0{,}45]$ :

$$\Delta_{\text{soc}}(v, p) = \text{clip}\!\Big(\delta_{\text{kin}}(v, p) + \delta_{\text{bond}}(v, p),\;\; -0{,}55,\;\; +0{,}45\Big)$$

composé de deux termes orthogonaux :

$$\delta_{\text{kin}}(v, p) = \begin{cases} +0{,}28 & \text{si } \text{rel}(v,p) \in \{\texttt{spouse}, \texttt{parent}, \texttt{child}, \texttt{sibling}\} \\ +0{,}14 & \text{si } \text{rel}(v,p) \in \{\texttt{grandparent}, \texttt{grandchild}, \texttt{uncle\_aunt}, \texttt{nephew\_niece}, \texttt{cousin}, \texttt{in\_law}\} \\ -0{,}35 & \text{si } \text{rel}(v,p) = \texttt{ex\_spouse} \\ 0{,}00 & \text{sinon} \end{cases}$$

$$\delta_{\text{bond}}(v, p) = \begin{cases} -0{,}32 & \text{si } \text{stage}(v,p) \in \{\texttt{enemy}, \texttt{rival}\} \lor \text{affinity}(v,p) \le -0{,}30 \\ +0{,}16 & \text{si } \text{stage}(v,p) \in \{\texttt{close\_friend}, \texttt{partner}\} \land \delta_{\text{kin}} \neq +0{,}28 \\ 0{,}00 & \text{sinon} \end{cases}$$

Le balayage complet mesuré sur `9` configurations relationnelles face à un même promoteur (`Gervasio`) couvre exactement tout l'intervalle **`+0,280` (frère/conjoint/parent)** $\rightarrow$ **`+0,160` (amie intime)** $\rightarrow$ **`+0,140` (beau-frère/allié)** $\rightarrow$ **`0,000` (aucun lien)** $\rightarrow$ **`−0,190` (ex-conjoint sans haine, `−0,35 + 0,16`)** $\rightarrow$ **`−0,320` (rival commercial)** $\rightarrow$ **`−0,550` (ex-épouse ennemie après infidélité, écrêté depuis `−0,35 − 0,32 = −0,67`)**.

### 6.3 Mentorat Formel *Voyager* (`65 %`) face à la Diffusion Informelle (`45 %`)

Pour jeter un pont entre l'autonomie individuelle de l'**Article 04** — bibliothèques exécutables de type *Voyager* [14] et règles verbales *ExpeL*/*Reflexion* [15, 16] — et la transmission culturelle intergénérationnelle, [`establish_mentorship()`](../../../core/social_bonds_engine.py#L188-L227) et [`transfer_mentorship_knowledge()`](../../../core/social_bonds_engine.py#L229-L298) permettent à un maître de transmettre des compétences réelles à un apprenti :

1. **Clonage d'`ExecutableSkill` (*Voyager*) :** sélectionne une compétence que l'apprenti ne possède pas encore, en réalise une copie profonde (`copy.deepcopy`), fixe `source_origin = "Mentoría de <Mentor>"` et attribue une rétention initiale de maîtrise de **`65 %`** :

$$M_{\text{apprenti}}^{\text{mentorat}} = \max\!\big(0{,}25,\;\; 0{,}65 \cdot M_{\text{mentor}}\big) \quad \text{vs.} \quad M_{\text{auditeur}}^{\text{diffusion informelle}} = \max\!\big(0{,}20,\;\; 0{,}45 \cdot M_{\text{mentor}}\big)$$

2. **Transmission de leçons *ExpeL* :** recherche des réflexions actives marquées par `metadata["expel_lesson"] = True` et les injecte dans la mémoire réflexive de l'apprenti sous l'étiquette `[Aprendido de mi mentor ...]` (« Appris de mon mentor... »), accélérant sa courbe d'adaptation sans qu'il ait à subir la même erreur physique.
3. **Graphe de relations :** crée les arêtes réciproques `MENTOR_OF` et `APPRENTICE_OF` (`weight = 0,88`, `sentiment = +0,55`), renforçant l'affinité (`+0,22`), la confiance (`+0,25`) et le respect (`+0,35`).

Dans notre contraste apparié sur la compétence artisanale **`Hogaza Especiada de Centeno y Miel.`** (*Miche Épicée au Seigle et au Miel*) maîtrisée par le maître boulanger `Bruno` ($M = 0{,}80$) :
- Son apprenti formel **`Hal`** hérite immédiatement de **`M = 0,52`** (`65 %`, provenance `"Mentoría de Bruno"`).
- L'auditrice occasionnelle de la taverne **`Tressa`** (via [`SocialKnowledgeDiffusionEngine`](../../../memory/social_diffusion.py#L36-L273)) acquiert la même technique avec **`M = 0,36`** (`45 %`, provenance `"maestro:Bruno"`), validant un avantage structurel de **`+44,4 %` relatif** (`+0,16` point de maîtrise) en faveur de l'institution guildienne du mentorat.

La **Figure 7** présente les trois preuves empiriques de `SocialBondsEngine` : l'expansion du réseau en `10` jours, le gradient divergent du népotisme électoral et l'avantage du mentorat *Voyager*.

![Réseau de Liens 5D (78 → 603 en 10 jours), Gradient de Népotisme Électoral et Mentorat Voyager (65 % vs 45 %)](images/art05_fig07_vinculos_nepotismo_y_mentoria_voyager.svg)

*Figure 7. (A) Expansion organique des liens sociaux 5D depuis `78` liens germes (`T = 0`) jusqu'à `603` liens au Jour 10 (`960` ticks) sur les `205` habitants. (B) Gradient divergent du biais politique $\Delta_{\text{soc}}$ (`+0,280` jusqu'à `−0,550`) face à un même promoteur. (C) Transfert réel de la compétence Voyager de `Bruno` (`0,80`) vers son apprenti `Hal` (`0,52`, `65 %`) face à la diffusion informelle vers `Tressa` (`0,36`, `45 %`).*

---

## 7. Secrets avec Théorie de l'Esprit du 2ᵉ Ordre (*Sally–Anne*), Scandale et Épidémie de Rumeurs (Phase 7B)

La différence fondamentale entre un journal global d'événements et une société psychologiquement crédible réside dans l'**asymétrie épistémique** : *qui sait quoi, et ce que chaque agent croit qu'un autre agent sait* [10, 11]. Aethelgard v40 concrétise cette capacité en couplant trois moteurs spécialisés : [`core/theory_of_mind.py`](../../../core/theory_of_mind.py) (`257` lignes), [`core/secrets_and_drama_engine.py`](../../../core/secrets_and_drama_engine.py) (`372` lignes) et [`core/epidemic_rumors.py`](../../../core/epidemic_rumors.py) (`112` lignes).

### 7.1 `TheoryOfMindEngine` et la Cascade en 5 Phases d'un Secret Extraconjugal

[`TheoryOfMindEngine`](../../../core/theory_of_mind.py#L41-L257) maintient au sein de chaque agent un dictionnaire de modèles mentaux d'autrui (`MentalModelOfOther`, [`L29-L40`](../../../core/theory_of_mind.py#L29-L40)) qui stocke : (a) l'intention perçue ; (b) le niveau continu de suspicion `suspicion_level` $\in [0, 1]$ ; (c) la liste des tromperies détectées ; et (d) la carte des croyances attribuées du 2ᵉ ordre `attributed_beliefs[fact_key] = (believed_value, observed_tick)`.

Lorsque [`evaluate_false_belief(target, fact_key, actual_current_value)`](../../../core/theory_of_mind.py#L71-L104) confronte la dernière croyance observée par `target` à l'état actuel du monde, il reproduit le paradigme classique de fausse croyance **Sally–Anne** [11] : par exemple, au Benchmark `#3`, `Valia` sait que `Bruno` croit que le coffre guildien se trouve encore dans `tahona_bruno` (vu à `T-10`) alors que sa localisation réelle est désormais `taberna_el_roble`, ce qui lui permet de prédire explicitement son comportement erroné (`Precision = 1,00`, `Recall = 1,00`, `F1 = 1,00` sur les contradictions dynamiques et fausses croyances).

[`SecretsAndDramaEngine`](../../../core/secrets_and_drama_engine.py#L46-L372) transpose directement ce mécanisme au drame social émergent au moyen de quatre opérations causales :

1. **Début clandestin et installation d'une fausse croyance ([`start_extramarital_affair()`](../../../core/secrets_and_drama_engine.py#L55-L138)) :** lorsque `Gervasio` (marié à `Nalia` à `T-10`) entame une liaison secrète avec `Valia` à `T-25`, le secret naît avec `status = "hidden"` et `knowers = {Gervasio, Valia}`. Point crucial : **absolument rien n'est écrit dans le cortex de `Nalia`**. À la place, le `TheoryOfMindEngine` de `Gervasio` enregistre la croyance attribuée du 2ᵉ ordre `record_other_belief("Nalia", "fidelidad_gervasio", "fiel", tick=25)` : `Gervasio` **sait que `Nalia` entretient une fausse croyance** (`evaluate_false_belief(...)["has_false_belief"] == True`), tandis que `Nalia` conserve intactes son affinité (`+0,35`), son plaisir PAD (`+0,75`) et sa faible suspicion (`0,10`).
2. **Témoin oculaire par colocalisation ([`check_secret_witnessing()`](../../../core/secrets_and_drama_engine.py#L140-L186)) :** à `T-40`, `Bruno` se retrouve physiquement à la taverne en même temps que `Gervasio` et `Valia` lors d'un rendez-vous clandestin. En les surprenant, `Bruno` entre dans `knowers` (`2 → 3`), le secret passe à `status = "rumored"` et un épisode privé est injecté dans le cortex de `Bruno` — mais `Nalia` l'ignore toujours.
3. **Fuite sélective par commérage ([`attempt_gossip_leak()`](../../../core/secrets_and_drama_engine.py#L188-L233)) :** à `T-45`, `Bruno` confie le secret à `Tressa` (`knowers : 3 → 4`), propageant le fait avec `provenance = "social_transmission"` tout en respectant les filtres de confiance et de loyauté envers les personnes concernées.
4. **Révélation à l'épouse trahie, effondrement affectif-moral et divorce bi-temporel ([`expose_affair()`](../../../core/secrets_and_drama_engine.py#L235-L346)) :** à `T-50`, `Tressa` révèle la tromperie à `Nalia` (`knowers : 4 → 5`, `status = "exposed"`). En un seul pas causal auditable se déclenche une cascade sur **six couches simultanées** :
   - **`TheoryOfMindEngine` :** `nalia_tom_suspicion` bondit de **`0,10 → 0,95`** (`+0,85`).
   - **`SocialBondsEngine` :** l'affinité `Nalia ↔ Gervasio` s'effondre de **`+0,35` (`partner`) $\rightarrow$ `−0,75` (`enemy`)** (`Δ = −1,10`).
   - **Affect PAD [24] :** le plaisir de `Nalia` chute de **`+0,75 → −0,30`** et son activation (*arousal*) atteint le plafond **`0,55 → 1,00`**.
   - **`MoralLedger` :** un grief majeur est inscrit, passant de **`0,00 → −0,95`**.
   - **`KinshipEngine` + `BiTemporalStore` :** exécute automatiquement `divorce("Nalia", "Gervasio", "infidelidad expuesta", tick=50)`, préservant intégralement l'historique bi-temporel (**`as_of(15) = ["casado con Gervasio"]`** contre **`as_of(50) = ["divorciado de Gervasio"]`**).
   - **Répercussion politique dans `GovernanceEngine` :** lorsque `Gervasio` soumet la motion `LOWER_TAXES`, son frère `Hal` vote **`YES (+0,742)`** (*« défend les marges artisanales ; loyauté familiale (frère) »*), tandis que son ex-épouse `Nalia` — bien qu'appartenant exactement à la **même faction** (`gremio_artesanos`) — vote **`NO (−0,428)`** (*« défend les marges artisanales ; défiance ToM envers Gervasio ; rupture conjugale antérieure ; rivalité sociale (`enemy`, `af=-0.75`) »*), engendrant une divergence électorale de **`Δ = 1,170`** purement imputable au drame émergent.

Le **Diagramme 4** retrace la séquence chronologique intégrale de ces événements entre les sept acteurs et moteurs impliqués :

```mermaid
sequenceDiagram
    participant Ger as "Gervasio (Époux)"
    participant Val as "Valia (Amante)"
    participant Nal as "Nalia (Épouse)"
    participant Bru as "Bruno (Témoin)"
    participant Tre as "Tressa (Confidente)"
    participant Kin as "Kinship + BiTemporal"
    participant Gov as "GovernanceEngine"

    Note over Ger,Nal: T-10 : Mariage Nalia + Gervasio (partner · af +0,35 · susp 0,10)
    Ger->>Kin: marry(Nalia, Gervasio, T-10)
    Kin-->>Nal: BiTemporal : estado_civil = "casado con Gervasio"

    Note over Ger,Val: T-25 : Début de liaison secrète (status = hidden · knowers = 2)
    Ger->>Val: start_extramarital_affair()
    Ger->>Ger: ToM record_other_belief(Nalia, fidelidad, "fiel")
    Note right of Nal: Nalia entretient une FAUSSE CROYANCE<br/>(susp=0,10 · af=+0,35 · P=+0,75)

    Note over Bru: T-40 : Colocalisation à la Taverne
    Bru->>Bru: check_secret_witnessing() -> status = rumored (knowers = 3)
    Bru->>Tre: T-45 : attempt_gossip_leak() -> knowers = 4
    Tre->>Nal: T-50 : expose_affair() -> status = exposed (knowers = 5)
    Nal->>Nal: ToM susp 0,10->0,95 · Af +0,35->-0,75 (enemy)<br/>PAD P +0,75->-0,30, A->1,00 · MoralLedger -0,95
    Nal->>Kin: divorce(Nalia, Gervasio, "infidelidad expuesta", T-50)
    Kin-->>Nal: as_of(15)="casado" | as_of(50)="divorciado"

    Note over Ger,Gov: T-60 : Gervasio propose LOWER_TAXES à l'Assemblée
    Ger->>Gov: propose_contextual_motion(LOWER_TAXES)
    Gov-->>Ger: Frère Hal : +0,742 YES (loyauté familiale)
    Gov-->>Nal: Ex-épouse Nalia : -0,428 NO (ToM + divorce + enemy · Delta=1,170)
```

*Diagramme 4. Diagramme de séquence (`sequenceDiagram`) de la cascade complète des secrets avec Théorie de l'Esprit du 2ᵉ ordre, colocalisation de témoins, fuite par commérage, divorce bi-temporel et répercussion à l'Assemblée.*

### 7.2 `RumorEpidemicEngine` : Mutation par Panique PAD et Inoculation Sceptique

En complément de la diffusion structurée de faits de `SocialKnowledgeDiffusionEngine`, [`core/epidemic_rumors.py`](../../../core/epidemic_rumors.py#L23-L112) modélise la dynamique épidémiologique des rumeurs informelles à la manière des processus de contagion SIR [23], enrichie d'une déformation affective dépendante de l'état **PAD** de l'émetteur [24] et d'une résistance cognitive du récepteur :

1. **Mutation émotionnelle par panique ([`transmit_rumor()`](../../../core/epidemic_rumors.py#L44-L112)) :** si l'émetteur se trouve en état de panique ($\text{arousal} > 0{,}65 \land \text{pleasure} < -0{,}20$), la rumeur mute lors de sa transmission en ajoutant la clause catastrophiste *« Nous pourrions tout perdre avant midi ! »* (`"¡Podríamos perderlo todo antes del mediodía!"`) et en amplifiant son biais de danger selon `danger_bias = min(1.0, danger_bias + 0.25)`.
2. **Inoculation sceptique par défiance (`trust < 0,30`) :** si la confiance affective que le récepteur accorde à l'émetteur est inférieure à `0,30`, le récepteur **rejette la rumeur** (`accepted = False`, `skepticism_applied = True`), brisant la chaîne de contagion sans contaminer son cortex.

Dans notre trace contrôlée portant sur la rumeur initiale *« On a entendu d'étranges éboulements dans la galerie nord de Peña Gris. »* (`danger_bias = 0,20`) :
- **Saut 1 (`Valia` en panique [$P = -0{,}45, A = 1{,}00$] $\rightarrow$ `Bruno`) :** la rumeur mute en ajoutant l'alarme catastrophiste, `danger_bias` saute de **`0,20 → 0,45`**, et `Bruno` l'accepte (`hops = 1`, `accepted = True`).
- **Saut 2 (`Bruno` $\rightarrow$ `Marta` sceptique avec `trust = 0,25 < 0,30`) :** `Marta` active le filtre sceptique (`accepted = False`, `skepticism_applied = True`), stoppant la flambée informationnelle.

La **Figure 8** associe l'évolution quantitative en cinq jalons des quatre variables internes de `Nalia` au schéma de flux de l'épidémie de rumeurs et de son inoculation.

![Cascade de Secrets avec Théorie de l'Esprit du 2ᵉ Ordre (Nalia–Gervasio–Valia) et Épidémie de Rumeurs avec Filtre Sceptique](images/art05_fig08_secretos_tom_2orden_y_epidemia_rumores.svg)

*Figure 8. (En haut) Évolution simultanée de la suspicion `ToM` (`0,10 → 0,95`), de l'affinité (`+0,35 → −0,75`), du plaisir PAD (`+0,75 → −0,30`) et du `MoralLedger` (`0,00 → −0,95`) de `Nalia` au fil des `5` jalons de la cascade secrète (`T-10` à `T-50`), la fausse croyance demeurant intacte durant `T-25..T-45`. (En bas) Flux empirique de `RumorEpidemicEngine` : amplification par panique PAD de `Valia` (`danger_bias 0,20 → 0,45`) et coupure par scepticisme chez `Marta` (`trust = 0,25 < 0,30`).*

---

## 8. Santé Communautaire et Justice Comtale (Phase 8A)

La Phase 8 complète l'architecture institutionnelle en refermant deux dimensions matérielles sans lesquelles une communauté manque de filet de protection et d'État de droit : les **soins de santé solidaires** et l'**application proportionnée de la justice**, tous deux implémentés dans [`core/health_justice_engine.py`](../../../core/health_justice_engine.py) (`557` lignes).

### 8.1 Réseau Sanitaire : `6` Guérisseuses/Apothicaires, `3` Affections, Drainage Énergétique et Solidarité `0,0 MP`

Le moteur identifie automatiquement via [`is_healer()`](../../../core/health_justice_engine.py#L116-L119) les **`6` guérisseuses et apothicaires** du recensement de `205` habitants (`Elena`, `Maeve`, `Beltrán`, `Yvaine`, `Silvano`, `Clemencia`) et gère `3` pathologies définies dans [`AILMENT_SPECS`](../../../core/health_justice_engine.py#L22-L50) :

| Affection (`ailment_type`) | Nom Clinique | Sévérité | Durée Naturelle | Drainage tous les `8` Ticks | Remède | Tarif de Base | Contagieuse ? |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: | :---: |
| `fiebre_estacional` | Fièvre Saisonnière de la Vallée | `0,60` | `192` ticks (`2,0` jours) | `−0,030` énergie | Infusion de Saule et de Thym | `6,0 MP` | **Oui** |
| `agotamiento_temporal` | Épuisement dû à la Tempête | `0,45` | `120` ticks (`1,25` jour) | `−0,025` énergie | Bouillon Reconstituant de Racines | `5,0 MP` | Non |
| `catarro_humedo` | Rhume des Brumes | `0,35` | `144` ticks (`1,5` jour) | `−0,015` énergie | Onguent Balsamique de Genévrier | `4,0 MP` | **Oui** |

*Tableau 7. Paramètres physiologiques, économiques et épidémiologiques des trois affections dans [`core/health_justice_engine.py#L22-L50`](../../../core/health_justice_engine.py#L22-L50).*

Lorsqu'il contracte une affection via [`infect_npc()`](../../../core/health_justice_engine.py#L143-L195), le patient subit une baisse initiale immédiate d'énergie (`−0,20`, p. ex. `0,85 → 0,65`), un fait bi-temporel `estado_salud = "enfermo: ..."` et, tant qu'il demeure sans traitement, [`tick_health_and_justice()`](../../../core/health_justice_engine.py#L407-L514) draine son énergie tous les `8` ticks (`cur_tick % 8 == 0`) jusqu'à un plancher physiologique de sécurité (`0,08`) qui évite des décès arbitraires par simple fièvre. Si le nombre de malades simultanés atteint **`≥ 3`**, le moteur déclenche automatiquement un **attracteur sanitaire communautaire `attr_brote_salud`** dans `NarrativeFieldManager` (vérifié empiriquement : `outbreak_attractor_spawned = True`), alertant la collectivité.

Lorsqu'une apothicaire exécute [`treat_patient()`](../../../core/health_justice_engine.py#L197-L277), elle applique une **règle de justice sociale économique** :

$$\text{Tarif}(h, p, a) = \begin{cases} 0{,}0\text{ MP} \;\;(\text{soin solidaire}) & \text{si } \text{famille}(h, p) \lor \text{silver}(p) < c_a + 1{,}0 \\ c_a \text{ MP} \;+\; \tau_{\text{tax}}\,c_a \text{ (au Trésor)} & \text{si patient solvable} \end{cases}$$

Le traitement guérit l'affection instantanément, restitue `+0,35` d'énergie (plafond `1,00`), met à jour le fait bi-temporel vers `estado_salud = "sano"`, inscrit une faveur dans le `MoralLedger` du patient (`+0,45` s'il a payé ou `+0,65` s'il a bénéficié de soins gratuits solidaires) et renforce le lien 5D dans `SocialBondsEngine`. Dans notre validation appariée sur `fiebre_estacional` contractée à `T-10` (`energy = 0,65`) :
- **`Valia` (solvable, soignée par `Elena` à `T-42`) :** après avoir décliné de `0,65 → 0,53`, elle rebondit instantanément à **`0,88`**, acquitte **`6,0 MP`** + **`0,48 MP`** d'impôt (`8 %`) au Trésor et revient à `estado_salud = "sano"`.
- **`Bruno` (témoin non traité) :** poursuit son drainage de `−0,03` tous les `8` ticks jusqu'au plancher d'épuisement **`0,08`** à `T-160`, restant diminué jusqu'à la rémission naturelle à **`T-202`** (`192` ticks après la contagion).
- **`Tressa` (insolvable avec `4,0 MP`, `catarro_humedo`) :** reçoit l'*Onguent Balsamique de Genévrier* de la part d'`Elena` à **`0,0 MP` (`tax = 0,0 MP`)** par solidarité communautaire.

### 8.2 Justice Comtale : `18` Gardes, `3` Délits, Recettes du Trésor et Détention pour Insolvabilité

Via [`is_guard()`](../../../core/health_justice_engine.py#L121-L125), le système reconnaît les **`18` gardes et patrouilleurs comtaux** du recensement (`Belisario`, `Roderick`, `Selene`, `Bjorn`, `Amadeo`, `Fulgencio`, `Alba`, `Faustino`, `Marina`, `Baudilio`, entre autres) chargés d'enquêter et de sanctionner les `3` typologies délictuelles de [`CRIME_SPECS`](../../../core/health_justice_engine.py#L52-L73) :

| Typologie Délictuelle (`crime_type`) | Qualification Légale | Amende Nominale (`MP`) | Détention si Insolvable | Sévérité | Cas Empirique Évalué (`Belisario`) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `fraude_comercial` | Fraude Commerciale et Fausse Monnaie | `22,0` | `96` ticks (`1,0` jour) | `0,80` | `Julian` (`80→58 MP`) : paie **`22,0 MP`**, `0` tick de détention |
| `altercado_rivalidad` | Altercation Publique pour Rivalité | `12,0` | `48` ticks (`0,5` jour) | `0,55` | `Garret` (`40→28 MP`) : paie **`12,0 MP`**, `0` tick de détention |
| `hurto_desesperado` | Larcin Mineur par Nécessité | `10,0` | `48` ticks (`0,5` jour) | `0,45` | `Hal` (`5→2 MP`, insolvable) : paie **`3,0 MP`** + **`48` ticks** de détention |

*Tableau 8. Code de sanctions comtal dans [`core/health_justice_engine.py#L52-L73`](../../../core/health_justice_engine.py#L52-L73) et traces empiriques des trois procédures conduites par le sergent `Belisario`.*

La logique de [`investigate_and_enforce()`](../../../core/health_justice_engine.py#L316-L405) préserve un minimum vital de `2,0 MP` à l'infracteur insolvable et garantit une stricte proportionnalité :

$$\text{AmendePerçue}(o, k) = \min\!\Big(F_k,\;\; \max\!\big(0,\; \text{silver}(o) - 2{,}0\big)\Big)$$

Si $\text{AmendePerçue}(o, k) < F_k$, une détention préventive temporaire de $D_k$ ticks s'applique (`detained_until[o] = tick + D_k`, vérifiable via [`is_detained()`](../../../core/health_justice_engine.py#L137-L141) pour restreindre la mobilité). L'intégralité des sommes recouvrées est versée au **Trésor Communal** (`governance.treasury_silver += fine_collected`, passant de **`120,0 → 142,0 → 154,0 → 157,0 MP`**, soit une recette nette de **`+37,0 MP`** sur les trois affaires), porte la suspicion `ToM` du garde envers l'infracteur à **`0,55`** et inscrit un fait bi-temporel permanent **`antecedente_penal`** qui survit au redémarrage dans `SQLite`.

Le **Diagramme 5** et la **Figure 9** synthétisent cette double boucle institutionnelle sanitaire et judiciaire ainsi que ses courbes mesurées.

```mermaid
flowchart LR
    subgraph SALUD ["Pilier Sanitaire (6 Guérisseuses / Apothicaires)"]
        INF["Contagion / Tempête<br/>infect_npc() · −0,20 énergie"] --> DRN["Drainage tous les 8 ticks<br/>jusqu'au plancher 0,08"]
        DRN --> BROTE{"Malades >= 3 ?"}
        BROTE -- "Oui" --> ATT["Création attr_brote_salud<br/>dans NarrativeField"]
        DRN --> TRT["treat_patient()"]
        TRT --> SOL{"Solvable et<br/>non parent ?"}
        SOL -- "Oui" --> FEE["Facture 4–6 MP + impôt<br/>vers le Trésor Communal"]
        SOL -- "Non" --> FREE["Soin solidaire 0,0 MP<br/>MoralLedger +0,65"]
        FEE --> CURE["Énergie +0,35 · estado_salud='sano'<br/>BiTemporal + SQLite"]
        FREE --> CURE
    end

    subgraph JUSTICIA ["Pilier Judiciaire (18 Gardes Comtaux)"]
        REP["Plainte / Détection<br/>report_crime()"] --> ENF["investigate_and_enforce()"]
        ENF --> PAY{"silver - 2 MP >= amende ?"}
        PAY -- "Oui (solvable)" --> FINE["Recouvrement intégral 10–22 MP<br/>au Trésor · 0t détention"]
        PAY -- "Non (insolvable)" --> DET["Recouvrement partiel (min. vital 2 MP)<br/>+ Détention 48–96 ticks"]
        FINE --> REC["ToM susp = 0,55<br/>antecedente_penal bi-temporel"]
        DET --> REC
    end
```

*Diagramme 5. Flux dual (`flowchart LR`) des sous-systèmes de Santé Communautaire et de Justice Comtale dans [`core/health_justice_engine.py`](../../../core/health_justice_engine.py), alimentant tous deux le Trésor Communal de `GovernanceEngine` et le magasin bi-temporel.*

![Santé Communautaire (Courbe de Drainage Énergétique vs Guérison) et Justice Comtale (Amendes au Trésor et Détention)](images/art05_fig09_salud_boticarias_y_justicia_guardia.svg)

*Figure 9. (À gauche) Comparaison longitudinale de l'énergie face à `fiebre_estacional` entre `Valia` (soignée par `Elena` à `T-42`, rebond `0,53 → 0,88`) et `Bruno` (non traité, drainage jusqu'à `0,08` et rémission naturelle à `T-202`), complétée par le soin solidaire à `0,0 MP` de `Tressa` et l'alerte épidémique. (À droite) Recettes cumulées au Trésor (`120,0 → 157,0 MP`, `+37,0 MP`) et régime de détention pour les trois délits traités par `Belisario`.*

### 8.3 Persistance Transactionnelle `SQLite` (`WAL`) et Cohérence Institutionnelle après Redémarrage

Une société émergente dont les décrets, nouveau-nés, divorces, mentorats, dettes morales ou antécédents pénaux disparaîtraient au redémarrage du processus perdrait toute valeur expérimentale. C'est pourquoi [`SQLiteStateStore`](../../../memory/persistence.py#L34-L270) (appelé depuis [`WorldServer.save_state()` / `load_state()`](../../../core/world_server.py#L521-L531)) fonctionne en mode **`PRAGMA journal_mode=WAL`** avec intégrité référentielle (`PRAGMA foreign_keys=ON`, [`memory/persistence.py#L45-L57`](../../../memory/persistence.py#L45-L57)) et sauvegarde **en une seule transaction atomique** l'ensemble des moteurs sociétaux ainsi que le cortex 6-modal de chaque agent hydraté :

- **Clés de `world_state` (`memory/persistence.py#L209-L235`) :** `governance_state` (factions, impôts, Trésor, `policy_history` bi-temporel et `boycotted_entities`), `agency_toolbox_state` (prêts actifs et soldés), `kinship_state` (arbre `PARENT_OF`, `MarriageRecord`, `PregnancyRecord`, `dynamic_npcs` et défunts), `social_bonds_state` (liens 5D et mentorats), `secrets_drama_state` (secrets, `knowers` et liaisons), `health_justice_state` (affections, `detained_until` et incidents pénaux), `agent_institutions` (contrats et `MoralLedger`) et `city_market`.
- **Tables relationnelles d'agent (`memory/persistence.py#L69-L160`, `L256-L267`) :** `agents` (incluant les modèles mentaux `ToM` du 1ᵉʳ et du 2ᵉ ordre `attributed_world_beliefs` et `second_order_beliefs`), `core_memory_blocks`, `cortex_memories`, `bitemporal_facts`, `entity_relations`, `procedural_skills` et `archival_documents`.

La survie exacte de cet état après arrêt complet et réinstanciation de `WorldServer` depuis le disque est vérifiée de façon obligatoire dans les Benchmarks **`#16`**, **`#17`** et **`#19`** (Section 9).

---

## 9. Vérification Empirique Intégrale : Tableau de Bord des `8/8` Benchmarks de Société Émergente et ToM

L'ensemble des mécanismes décrits aux Sections 2–8 ne relève pas de spécifications théoriques : ils sont verrouillés par **`8` benchmarks reproductibles automatisés** dans [`experiments/benchmarks/society_benchmarks.py`](../../../experiments/benchmarks/society_benchmarks.py) (en plus de `#3` et `#8` de la batterie cognitivo-sociale) et par la suite complète de **`67/67` tests `pytest`**. Le **Tableau 9** et la **Figure 10** regroupent le verdict mesuré en direct sur Aethelgard v40.

| # | Identifiant du Benchmark | Sous-Systèmes Audités | Métriques Clés Vérifiées en Direct | Verdict |
| :-: | :--- | :--- | :--- | :-: |
| `#3` | `ToM_Dynamic_Contradiction_And_FalseBelief` | `TheoryOfMindEngine` (1ᵉʳ et 2ᵉ ordre) | `TP=4, FP=0, TN=4, FN=0` · **`Precision = 1,00`**, **`Recall = 1,00`**, **`F1 = 1,00`** · *Sally–Anne* `Bruno` (`tahona_bruno` vs `taberna_el_roble`) | **PASS** |
| `#8` | `LivingWorld_Fraud_Distrust_And_Guild_Rumor` | `SocialReputationEngine` + `SocialKnowledgeDiffusionEngine` | Victime `Valia` bloque en **`0` tok** · Rumeur parvenant à `Bruno` : **`SUSPICIOUS` (`−0,467`)**, `ToM = 0,35`, majoration **`+30 %`** | **PASS** |
| `#15` | `Phase6A_Climate_Market_Bilateral_Trade_Contracts_Loans_Build` | `CityResourceMarket` + `NPCAgencyToolbox` + `MoralLedger` | Farine **`15,0 → 44,56 → 25,02 MP`** après subvention · `attr_escasez_climatica` · commerce taxé + `TRADES_WITH` · contrat honoré · défaut de prêt dans `MoralLedger` · ouvrage financé | **PASS** |
| `#16` | `Phase6B_Emergent_Assembly_BiTemporal_Laws_Boycott_SQLite` | `GovernanceEngine` + `BiTemporalStore` + `SQLite` | `205` PNJ en `4` factions · impôt `8 % → 4 %` (`as_of` vérifié) · `ley_vigente` + attracteur · `GUILD_BOYCOTT` bloque `Kaelen` (non escroqué) · rechargement `SQLite` intègre | **PASS** |
| `#17` | `Phase7A_Kinship_Marriage_Birth_Growth_Mentorship_SQLite` | `KinshipEngine` + `SocialBondsEngine` + `SkillLibrary` + `SQLite` | `12` relations dans la Famille Thorne · blocage consanguinité `Jarek+Nalia` · mariage `Nalia+Gervasio` · naissance dynamique **`Brisa`** (`205→206`, `cousin` d'`Aurelia`, `grandchild` de `Ronald`) · croissance jusqu'à `aprendiz` · mentorat `Bruno→Hal` · `SQLite` | **PASS** |
| `#18` | `Phase7B_Extramarital_ToM_FalseBelief_Divorce_Nepotism_Inheritance` | `SecretsAndDramaEngine` + `ToM` + `GovernanceEngine` + `KinshipEngine` | Fausse croyance avant révélation · témoin `Bruno` · commérage + divorce `as_of` · biais politique **`Hal +0,742 YES`** vs **`Nalia −0,428 NO`** · héritage **`Ronald 120 MP`** | **PASS** |
| `#19` | `Phase8A_Health_Healer_And_Justice_Guard_SQLite` | `HealthAndJusticeEngine` + `GovernanceEngine` + `SQLite` | `Valia` malade $\rightarrow$ `Elena` soigne (`sano`, `MoralLedger > 0`) · `Hal` (`5 MP`) `hurto_desesperado` $\rightarrow$ `Belisario` recouvre **`3,0 MP`** au Trésor + **`48t`** détention + `antecedente_penal` bi-temporel + `SQLite` | **PASS** |
| `#20` | `Phase8B_DecoupledCortex_v40_vs_FullHistory_Baseline` | Cortex Découplé v40 vs Historique Complet `4K` (`14` jours) | **v40 : `12/12` (`100 %`)** à **`478,8` tok/requête** (`p95 = 1 800 ms`) vs **Baseline `4K` : `3/12` (`25 %`, `67` entrées tronquées)** · Baseline illimitée : **`8 238,1` tok** $\rightarrow$ **`94,2 %` d'économie de jetons** | **PASS** |

*Tableau 9. Synthèse complète des `8` benchmarks de société émergente, de Théorie de l'Esprit et de passage à l'échelle longitudinal (`8/8 PASS = 100 %`, données exactes dans `scratch/art05_empirical_data.json`).*

![Tableau de Bord Intégral des 8/8 Benchmarks de Société Émergente et Comparatif Longitudinal v40 vs Full-History 4K](images/art05_fig10_scoreboard_8_benchmarks_sociedad_emergente.svg)

*Figure 10. (À gauche) Panneau de vérification des `8` benchmarks institutionnels et de Théorie de l'Esprit (`8/8 PASS`). (À droite) Preuve longitudinale du Benchmark `#20` à `14` jours : précision de récupération sur les événements sociaux/légaux/familiaux (`100 %` pour Aethelgard v40 contre `25 %` pour une fenêtre glissante `4K`) et économie de **`94,2 %`** de jetons par rapport à l'historique complet non tronqué (`478,8` contre `8 238,1` jetons).*

Le résultat du **Benchmark `#20`** ([`experiments/benchmarks/society_benchmarks.py#L551-L580`](../../../experiments/benchmarks/society_benchmarks.py#L551-L580)) est particulièrement éloquent : dans une société active où s'enchaînent ventes, rumeurs, lois, mariages, naissances, divorces, guérisons et amendes sur `14` jours simulés, une architecture qui se borne à concaténer l'historique dans une fenêtre contextuelle de `4 096` jetons tronque **`67` entrées historiques** et s'effondre à **`25 %` de précision (`3/12`)** ; conserver l'historique complet sans coupure exige **`8 238,1` jetons** par tour (croissance linéaire illimitée). À l'inverse, le cortex découplé d'Aethelgard v40 maintient **`12/12` (`100 %`)** avec seulement **`478,8` jetons en moyenne** (**`94,2 %`** de contexte en moins), confirmant à l'échelle sociétale ce que *Zep/Graphiti* [25], *Letta/MemGPT* [27], *Mem0* [28], *A-MEM* [29], *HippoRAG 2* [30] et *LongMemEval* [31] ont mis en évidence pour la mémoire conversationnelle.

---

## 10. Comparaison avec l'État de l'Art et Limites Honnêtes

### 10.1 Positionnement face aux Simulateurs Sociaux de Référence

Le **Tableau 10** situe l'architecture sociale d'Aethelgard v40 par rapport à sept jalons majeurs de la littérature en vie artificielle, drame social interactif et sociétés d'agents pilotés par LLM :

| Dimension Architecturale | *Sugarscape* [6] | *Comme il Faut* [12] / *Talk of the Town* [13] | *Generative Agents* [4] | *Concordia* [5] | *Project Sid* [2] / *AgentSociety* [3] | **Aethelgard v40 (Ce Travail)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Échelle démographique simulée** | Centaines (règles) | Dizaines–centaines (symb.) | `25` agents | Dizaines (GM) | `100–10 000` (cloud) | **`205` base (`260` max, CPU local)** |
| **Climat $\rightarrow$ Topologie $\rightarrow$ Marché élastique** | Spatial simple | Non | Non | Médié GM | Partiel / macro | **Oui (`30` cols, caravanes `15 %`, 5+ biens)** |
| **Gouvernance + Trésor + Lois `as_of`** | Non | Non | Élection informelle | Règles GM | Impôts/lois LLM | **Oui (`4` factions, `6` motions, `as_of` SQLite)** |
| **Réputation 5 niveaux + Diffusion + Crédit** | Non | Réseaux de croyance | Diffusion texte | Médié GM | Émergent texte | **Oui (`<0,05 ms`, facteur `0,40`, `0 %` vs `10 %`)** |
| **Généalogie 3G + Anti-consanguinité + Héritage** | Reproduction basique | **Oui** (très fort) | Non | Non | Non / démo macro | **Oui (`12` rel., `8` codes bloqués, `lab/realistic`)** |
| **Secrets avec ToM 2ᵉ ordre (*Sally–Anne*)** | Non | Croyances du 1ᵉʳ ordre | Non explicite | Non explicite | Non explicite | **Oui (`SecretsAndDrama` + `ToM` + divorce + vote)** |
| **Santé solidaire + Justice à recettes** | Métabolisme | Non | Non | Médié GM | Policier/macro | **Oui (`6` guérisseuses `0 MP` solid., `18` gardes)** |
| **Coût LLM par tick de simulation sociale** | `0` | `0` | Élevé (*LLM/step*) | Élevé (*GM/step*) | Très élevé (API cloud) | **`0` tok/tick** (LLM réservé au récit/dialogue) |

*Tableau 10. Comparaison structurelle entre Aethelgard v40 et sept architectures de référence en sciences sociales computationnelles et simulation de PNJ pilotés par LLM.*

### 10.2 Limites Honnêtes et Dette Technique Identifiée

Une évaluation scientifique rigoureuse impose de documenter explicitement les limites actuelles relevées lors de notre audit du code source des Phases 6–8 :

1. **Supermajorité structurelle de `gremio_artesanos` (`72,2 %`) lors des scrutins censitaires pléniers :** sur le recensement complet des `205` PNJ, `148` appartiennent à la guilde artisanale face à `27` membres de la Chambre Marchande, `18` de la Garde et `12` du Cercle Érudit. Si une assemblée convoquait `100 %` du comté au lieu d'un **quorum représentatif focal ou parlementaire**, les artisans domineraient systématiquement les votes fiscaux tels que `LOWER_TAXES` ou `SOLIDARITY_PRICE_CAP`. Une évolution naturelle consiste à instaurer une représentation pondérée par districts/guildes ou un Sénat Comtal bicaméral.
2. **Succession limitée à la liquidité en pièces d'argent (`estate_silver`) :** [`_process_natural_passing()`](../../../core/kinship_engine.py#L797-L863) partage équitablement le solde d'argent entre conjoint et enfants, mais ne transfère pas encore la propriété juridique des locaux commerciaux, des ateliers ni des stocks physiques, et ne gère pas de testaments inégaux entre héritiers. De plus, lorsqu'un habitant sans héritier décède (tel qu'`Yvaine`, `96,0 MP` et `heirs = []` dans la simulation démographique sur `3` ans), ce pécule ne revient pas encore automatiquement au Trésor Communal en tant que succession vacante (*bona vacantia*).
3. **Deux moteurs de diffusion partiellement parallèles :** coexistent actuellement [`SocialKnowledgeDiffusionEngine`](../../../memory/social_diffusion.py) (qui propage faits bi-temporels, compétences et alertes commerciales avec facteur de provenance `0,40`) et [`RumorEpidemicEngine`](../../../core/epidemic_rumors.py) (qui modélise l'amplification émotionnelle PAD et le rejet sceptique des rumeurs libres). Les unifier au sein d'un graphe épidémique unique muni d'une signature de provenance et d'une atténuation par saut enrichirait encore davantage la dynamique collective.
4. **Cadence de la pulsation autonome de santé et de justice sur les agents hydratés :** [`tick_health_and_justice()`](../../../core/health_justice_engine.py#L407-L514) effectue des inspections périodiques tous les `48` ticks sur le sous-ensemble des agents hydratés (`active_agents`) et leurs localisations ; étendre une propagation épidémiologique légère (`SIR`) aux PNJ des Tiers 2 et 3 de `CogLOD` permettra de simuler des vagues saisonnières comtales complètes tout en respectant le budget de `7,51 ms/tick`.
5. **Validation purement symbolique des décisions politiques face au débat linguistique multi-agents :** le scrutin dans `GovernanceEngine` est `100 %` auditable, rapide et exempt d'hallucinations, mais n'inclut pas encore de phase préalable de persuasion rhétorique via LLM en Tier 1 où les chefs de faction négocieraient des amendements avant de voter.

---

## 11. Conclusions et Feuille de Route vers l'Article 06

Ce cinquième article a démontré qu'il est possible de bâtir une **société émergente multicouche, persistante et auditable sur `205` habitants sur matériel local** sans sacrifier ni la rigueur institutionnelle ni la vitesse d'exécution. En couplant causalement :
- **Climat, `30` passages topographiques et `CityResourceMarket`** (avec ruptures de stock réelles, élasticité jusqu'à `3,50×` et atténuation quantifiée de `−29,7 %` du pic inflationniste par subvention et plafond `2,0×`),
- **Gouvernance à `4` factions et `6` motions** dotée d'un Trésor effectif, d'embargos guildiens contraignants et d'un historique bi-temporel `as_of`,
- **Réputation à `5` niveaux en `<0,05 ms`**, diffusion guildienne à atténuation épistémique `0,40` et crédit différencié selon la parenté (`0 %` vs `+10 %`),
- **Généalogie inférentielle 3G**, pare-feu anti-consanguinité à `8` codes, démographie vivante (`lab`/`realistic`), réseau affectif 5D (`78 → 603` liens en `10` jours), népotisme électoral et mentorat *Voyager* (`65 %` vs `45 %`),
- **Secrets avec Théorie de l'Esprit du 2ᵉ ordre (*Sally–Anne*)**, divorce bi-temporel, épidémie émotionnelle de rumeurs avec inoculation sceptique,
- **Santé communautaire solidaire (`6` apothicaires)** et **Justice comtale à recettes (`18` gardes)**,

Aethelgard v40 atteint **`8/8` (`100 %`) sur tous les benchmarks sociétaux et de ToM**, **`67/67` sur la suite `pytest`** et **`100 %` de précision longitudinale à `14` jours avec `94,2 %` d'économie de jetons** par rapport à l'historique complet. L'intégralité de l'état social survit sans perte aux redémarrages dans `SQLite` et nourrit directement la mémoire que chaque PNJ convoque lorsqu'il s'adresse au joueur.

Dans l'**[Article 06 (Clôture de la Série)](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)** — *Évaluation Expérimentale Intégrale à 91 Jours, Batterie de 20 Benchmarks Scientifiques, Simulations Appariées sur 90 Jours avec LLM Local (`Gemma 4 E2B` + `LFM3 1.7B`), Profilage CPU/RAM/SQLite et Reproductibilité* — nous réunissons la batterie complète des **`20` benchmarks**, les résultats appariés LLM face à l'heuristique sur `90` jours simulés (`8 640` ticks), l'analyse de l'observatoire web ainsi que la cartographie ouverte des pistes de recherche futures, complétées par l'étude de cas micro-sociologique d'[El Salón de las Rosas (`6/6`)](salon_de_las_rosas/README.md).

---

## 12. Références Bibliographiques

[1] Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press.

[2] Altera.AL, Yang, R., et al. (2024). *Project Sid: Many-agent simulations toward AI civilization*. arXiv:2411.00114.

[3] Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025). *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691.

[4] Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023. arXiv:2304.03442.

[5] Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., Cunningham, W. A., Osindero, S., Karmon, D., & Leibo, J. Z. (2023). *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space using Concordia*. Google DeepMind. arXiv:2312.03664.

[6] Epstein, J. M., & Axtell, R. (1996). *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press.

[7] Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.

[8] Downs, A. (1957). *An Economic Theory of Democracy*. Harper & Row.

[9] Schelling, T. C. (1978). *Micromotives and Macrobehavior*. W. W. Norton & Company.

[10] Premack, D., & Woodruff, G. (1978). *Does the chimpanzee have a theory of mind?* Behavioral and Brain Sciences, 1(4), 515–526.

[11] Wimmer, H., & Perner, J. (1983). *Beliefs about beliefs: Representation and constraining function of wrong beliefs in young children's understanding of deception*. Cognition, 13(1), 103–128.

[12] McCoy, J., Treanor, M., Samuel, B., Reed, A. A., Mateas, M., & Wardrip-Fruin, N. (2014). *Social Story Worlds with Comme il Faut*. IEEE Transactions on Computational Intelligence and AI in Games, 6(2), 97–112.

[13] Ryan, J., Mateas, M., & Wardrip-Fruin, N. (2016). *Characters Who Speak Their Minds: Dialogue Generation in Talk of the Town*. Proceedings of AAAI AIIDE 2016.

[14] Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.

[15] Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024). *ExpeL: LLM Agents Are Experiential Learners*. Proceedings of AAAI 2024. arXiv:2308.10144.

[16] Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. Advances in NeurIPS 2023. arXiv:2303.11366.

[17] Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023). *Humanoid Agents: Platform for Simulating Human-like Generative Agents*. Proceedings of EMNLP 2023. arXiv:2310.05418.

[18] Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2024). *Cognitive Architectures for Language Agents (CoALA)*. Transactions on Machine Learning Research (TMLR). arXiv:2309.02427.

[19] Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023). *Lyfe Agents: Generative agents for low-cost real-time social interactions*. arXiv:2310.02172.

[20] Molino, A., et al. (2026). *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine*. arXiv:2611.11064. https://arxiv.org/abs/2611.11064

[21] Granovetter, M. S. (1973). *The Strength of Weak Ties*. American Journal of Sociology, 78(6), 1360–1380.

[22] Dunbar, R. I. M. (1998). *The social brain hypothesis*. Evolutionary Anthropology, 6(5), 178–190.

[23] Kermack, W. O., & McKendrick, A. G. (1927). *A contribution to the mathematical theory of epidemics*. Proceedings of the Royal Society of London A, 115(772), 700–721.

[24] Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. MIT Press.

[25] Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory (Graphiti)*. arXiv:2501.13956.

[26] Bhardwaj, A., et al. (2026). *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane*. arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1

[27] Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems (Letta)*. arXiv:2310.08560.

[28] Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. arXiv:2504.19413.

[29] Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. arXiv:2502.12110.

[30] Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)*. arXiv:2502.14802.

[31] Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*. Proceedings of ICLR 2025. arXiv:2410.10813.

[32] Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024). *Generative Agent Simulations of 1,000 People*. arXiv:2411.10109.

[33] Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024). *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo)*. Proceedings of ACL 2024. arXiv:2402.17753.

[34] Mian, M., et al. (2026). *LLM-Based NPCs in Video Games: A Systematic Mapping Study*. arXiv:2611.05427. https://arxiv.org/abs/2611.05427

[35] Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). *Large Language Models and Games: A Survey and Roadmap*. IEEE Transactions on Games. arXiv:2402.18659.

[36] Vectorize / Hindsight (2026). *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers*. https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models

---

> ⬅️ [Retour au README principal](../../../README.fr.md) · 📚 [Index de la Série](README.md) · ◀️ [Article 04 : Autonomie D2A, Utility GOAP + HTN, ExpeL, Dreaming et CogLOD](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · ▶️ [Article 06 : Évaluation à 91 Jours, 20 Benchmarks, Profilage et Reproductibilité](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)
