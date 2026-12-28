# Article V2-03 — Science Autonome, Invention Composable et Sandbox DSL de Règles du Monde

> ⬅️ [Retour au README principal](../../../README.fr.md) · 📚 [Index de la Série Scientifique v2](README.md) · ◀️ [Article V2-02 : Histoire Causale et Continuité en 7 Couches](02_historia_causal_percepciones_y_continuidad_generacional.md) · ▶️ [Article V2-04 : Multi-Échelles et Multi-Sociétés](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · ⏳ [Études de Cas Longitudinales (90j → 300a)](estudios_longitudinales/README.md)  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [🇬🇧 English](../en/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../de/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md)
>
> **Série :** NPC Cognitive Lab v2.0 — Documentation Scientifique Intégrale (Article **V2-03** sur 06)  
> **Modules audités :** [`core/science_invention_engine.py`](../../../core/science_invention_engine.py) · [`core/open_invention_generator.py`](../../../core/open_invention_generator.py) · [`core/science_autonomy.py`](../../../core/science_autonomy.py) · [`core/world_rules_dsl.py`](../../../core/world_rules_dsl.py) · [`core/resource_market.py`](../../../core/resource_market.py)  
> **État de vérification :** `182/182` tests `pytest` au vert · `all_invariants_ok = true` · Jeu de données empirique reproductible dans [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`, `twin_seed=7777` + validation LLM en direct `command-a` / `command-r7b`)

![Couverture éditoriale de V2-03 — Atelier scientifique, composition mécanique par ports typés et Sandbox DSL de conservation physique](../images/v2_03_portada_ciencia_autonoma_dsl.jpg)

---

## Résumé (*Abstract*)

L'un des mirages les plus fréquents dans les simulations multi-agents pilotées par des Modèles de Langage consiste à confondre la **rhétorique scientifique** avec l'**invention fonctionnelle** : un agent animé par un LLM peut proclamer avec éloquence avoir inventé un *« moteur à énergie perpétuelle »* ou un *« acier incassable »* sans mener le moindre essai ni soumettre sa conception à des lois physiques vérifiables. À l'extrême opposé, les jeux vidéo classiques recourent à des **arbres technologiques fermés et préfixés** (*tech trees*), qui interdisent toute émergence authentique et contraignent deux civilisations parallèles à parcourir exactement les mêmes recettes préécrites.

Ce troisième article de la **Série v2** présente l'architecture de **Science Autonome, Invention Composable et Sandbox DSL** mise en œuvre dans les Blocs `3`, `4`, `5` et `18` de **NPC Cognitive Lab v2.0**. Le système repose sur quatre piliers : (1) une **séparation stricte en trois couches** — Réalité Physique Déterministe ([`PhysicalWorldModel`](../../../core/science_invention_engine.py#L174)), Savoir Individuel Falsifiable et Savoir Institutionnel — où **`15` matériaux de base**, **`5` sources d'énergie** et **`9` mécanismes à ports typés** se combinent récursivement selon **3 synergies classiques et 4 lois physiques ouvertes fondées sur les propriétés** (frittage réfractaire, alliage en solution solide, renforcement interstitiel au carbone et laminage composite à froid) ; (2) un **cycle scientifique en 8 phases** (`observation → question → hypothesis → design → trial → replication → revision → communication`) doté d'une falsification poppérienne réelle et de quatre niveaux épistémiques (`heard_of → claims_to_know → performed_once → reproducible_mastery`) ; (3) un **générateur d'inventions ouvert sans plafond** ([`core/open_invention_generator.py`](../../../core/open_invention_generator.py) + [`ScienceAutonomyDriver`](../../../core/science_autonomy.py)) qui détecte les besoins réels du monde, synthétise des alliages/machines composables, itère des versions (`v1 → v2 → v3`), enregistre des produits échangeables dans `CityResourceMarket` et gère l'obsolescence, la perte et la redécouverte ; et (4) un **Sandbox DSL sécurisé à 4 portes sans `eval`/`exec`** ([`WorldRuleExtensionEngine`](../../../core/world_rules_dsl.py)) qui valide les extensions de règles physiques sur une copie isolée (`copy.deepcopy`), exige une justification empirique préalable, vérifie la **conservation cumulée de l'énergie** ($\eta_{\text{base}} \cdot \prod_i m_i \le 1{,}0$) et exécute des tests de régression sur l'ensemble des technologies préalablement validées.

Dans notre évaluation expérimentale contrôlée de **4 régimes scientifiques**, le régime `expressive_only` engendre `12` idées textuelles mais **`0` technologie valide et `0` produit sur le marché**, tandis que `scientific_autonomous` mène `8` investigations, `16` hypothèses (**`10` falsifiées = `62,5 %`**), `22` essais déterministes, **`8` technologies à `100 %` de validité fonctionnelle**, `6` matériaux émergents, `8` produits sur le marché et `2` extensions DSL (`model_version = 1.2.0`). Lors de l'audit du Sandbox DSL, une amélioration bornée (`0,88 × 1,08 = 0,950`) s'active proprement (`1.0.0 → 1.1.0`), tandis qu'un second correctif empilé (`0,88 × 1,166 = 1,026 > 1,0`) est bloqué sans aucune mutation du monde vivant. Enfin, sur **300 ans** (`CS-01 → CS-05`), Aethelgard accumule **`85` technologies**, **`74` matériaux émergents** et **`78` produits sur le marché**, affichant une **divergence technologique de `94 %` et de matériaux de `100 %` à 100 ans (`96,6 %` en technologies à 300 ans)** entre Mondes Jumeaux issus de graines distinctes (`seed=2026` vs. `twin_seed=7777`) et démontrant une perte suivie d'une redécouverte réelle dans `CS-04`.

**Mots-clés :** *Science Autonome Multi-Agents, Invention Composable, Falsification Poppérienne, Physique Déterministe en 3 Couches, Adjacent Possible, Évolution Technologique Ouverte, Sandbox DSL, Conservation Cumulée de l'Énergie, Mondes Jumeaux.*

---

## 1. Motivation Scientifique : Contre le « Théâtre Scientifique » et les Arbres Technologiques Fermés

L'étude de l'évolution technologique et scientifique au sein des systèmes artificiels se situe à la croisée de trois traditions théoriques rarement réunies dans une même architecture exécutable :
1. **Philosophie des sciences et falsificationnisme :** Popper [1], Kuhn [2] et Lakatos [3] ont établi que le progrès scientifique ne consiste pas à accumuler des affirmations vraisemblables, mais à formuler des **hypothèses falsifiables concurrentes**, à les confronter à une réalité empirique indépendante de l'observateur, à réfuter les théories erronées et à réviser le cadre lorsque surviennent des anomalies reproductibles.
2. **Théorie combinatoire de l'invention et évolution ouverte (*Open-Endedness*) :** Arthur [4], Basalla [5], Kauffman (*Adjacent Possible*) [6] et Mokyr [7] montrent que les technologies n'émergent pas de listes fermées, mais par **composition récursive** de matériaux, de sources énergétiques et de mécanismes préexistants — les matériaux et outils créés par une génération devenant les briques élémentaires de la suivante —.
3. **Systèmes d'agents autonomes à validation externe :** des travaux récents tels que *Voyager* [8], *The AI Scientist* [9], *Concordia* [10] et les études sur l'innovation ouverte en environnements artificiels [11, 12] mettent en évidence que les LLM sont d'excellents générateurs d'hypothèses et de conceptions candidates, mais de **piètres juges physiques** : sans environnement déterministe évaluant les limites thermiques, les ports de connexion et la conservation énergétique, le modèle hallucine des inventions impossibles.

**NPC Cognitive Lab v2.0** résout cette dichotomie en appliquant la même règle de découplage que celle qui a guidé le Cortex Cognitif : **l'agent (heuristique ou LLM) imagine, formule des hypothèses et propose des conceptions ; seul le modèle physique déterministe (`PhysicalWorldModel`) décide si le matériau se fritte ou brûle, si la machine fonctionne ou s'effondre, et si une nouvelle règle physique respecte la thermodynamique.**

---

## 2. Séparation Physique en 3 Couches et Lois Composables Ouvertes (`core/science_invention_engine.py`)

La **Figure 1** illustre l'architecture complète reliant les trois couches épistémologiques, le validateur de graphes de mécanismes par ports typés et le Sandbox DSL à quatre portes.

![Architecture de Science Autonome en 3 Couches, Invention Composable et Sandbox DSL](images/v2_03_fig01_arquitectura_ciencia_3capas_y_dsl.svg)

*Figure 1. Schéma intégral du sous-système scientifique de NPC Cognitive Lab v2.0 : Couche 1 (`PhysicalWorldModel`), Couche 2 (cycle en 8 phases et niveaux épistémiques individuels), Couche 3 (`OpenInventionGenerator`, marché et archives), validateur déterministe `validate_machine_graph()` et Sandbox DSL à 4 portes (`core/world_rules_dsl.py`).*

### 2.1. Couche 1 : Réalité Physique Déterministe (`PhysicalWorldModel`)

Contrairement à un inventaire nominal d'objets, [`PhysicalWorldModel`](../../../core/science_invention_engine.py#L174-L408) modélise trois familles de primitives quantitatives :
- **`15` matériaux de base ([`MaterialSpec`](../../../core/science_invention_engine.py#L44-L60)) :** chaque matériau possède `9` grandeurs continues vérifiables — dureté de type Mohs (`0–10`), fragilité (`0–1`), masse volumique (`g/cm³`), élasticité (`0–1`), résistance thermique maximale (`°C`), conductivité (`0–1`), résistance à la corrosion (`0–1`), coût de traitement et taux de défauts de base (`defect_rate`) — couvrant depuis `arcilla` (`780 °C`), `madera_roble` (`240 °C`), `cobre` (`1 050 °C`) et `hierro` (`1 380 °C`) jusqu'à `acero_inoxidable` (`1 450 °C`), `silicio_puro` (`1 410 °C`) et `grafito` (`2 200 °C`).
- **`5` sources d'énergie ([`EnergySourceSpec`](../../../core/science_invention_engine.py#L64-L74)) :** `lena_fuego` ($\eta = 0{,}42$, $T_{\max} = 820\text{ °C}$), `carbon_horno` ($\eta = 0{,}58$, $1\,320\text{ °C}$), `fuerza_humana` ($\eta = 0{,}65$), `corriente_fluvial` ($\eta = 0{,}72$) et `red_electrica` ($\eta = 0{,}88$, $1\,800\text{ °C}$), toutes soumises à l'invariant strict $\eta \le 1{,}0$.
- **`9` mécanismes composables ([`MechanismSpec`](../../../core/science_invention_engine.py#L78-L88)) :** chaque mécanisme déclare explicitement ses **ports typés** d'entrée et de sortie (`input_ports → output_ports`), son rendement, sa charge maximale, sa limite thermique et son taux d'usure : `horno_barro`, `revestimiento_termico`, `fuelle_aire`, `rueda_hidraulica` (`[hydraulic] → [mechanical]`), `eje_engranaje`, `prensa_palanca` (`[mechanical, material] → [shaped_material]`), `recipiente_destilacion`, `turbina_generador` (`[mechanical] → [electrical]`) et `horno_induccion`.

### 2.2. Physique Ouverte et Récursive des Mélanges (`evaluate_material_blend()`)

Afin que les PNJ puissent découvrir des matériaux qui **n'ont jamais été codés à la main** — puis les recombiner au fil des générations ultérieures (composition récursive, Bloc 5) —, [`evaluate_material_blend()`](../../../core/science_invention_engine.py#L238-L408) part de la moyenne pondérée par les proportions normalisées $f_i$ et évalue **deux niveaux de lois physiques déterministes** (assortis d'une perturbation reproductible bornée à $\pm 2\text{ \%}$ via `zlib.crc32`) :

1. **Trois synergies historiques classiques :**
   - *Frittage réfractaire* (`arcilla` + `arena_silice`, potentialisé par `cal` à $T \ge 700\text{ °C}$) : accroît $T_{\max}$ jusqu'à $+320\text{ °C} \cdot \text{flux}$ et réduit la fragilité et les défauts.
   - *Alliage de bronze* (`cobre` $75\text{–}94\text{ \%}$ + `estano` $6\text{–}25\text{ \%}$ à $T \ge 850\text{ °C}$) : dureté $+2{,}4$, corrosion $+0{,}12$.
   - *Carburation ferreuse* (`hierro` + `carbon_vegetal` à $T \ge 1\,050\text{ °C}$) : dureté $+2{,}2$, élasticité $+0{,}15$, $T_{\max} +90\text{ °C}$.
2. **Quatre lois physiques universelles fondées sur les propriétés (Bloc 5 — sans liste fermée) :**
   - **Loi A (Frittage de matrice réfractaire) :** n'importe quels $\ge 2$ matériaux présentant une $\text{conductivité} \le 0{,}35$ et $T_{\max} \ge 750\text{ °C}$ (dont un $\ge 1\,100\text{ °C}$) cuits à $T \ge 800\text{ °C}$.
   - **Loi B (Alliage métallique en solution solide) :** n'importe quels $\ge 2$ conducteurs denses ($\text{cond.} \ge 0{,}50$, $\rho \ge 6{,}5$) fondus à $T \ge 850\text{ °C}$, avec un gain proportionnel à l'écart de dureté $\Delta H$.
   - **Loi C (Renforcement interstitiel au carbone/graphite) :** carbone/graphite à haute $T_{\max} \ge 1\,200\text{ °C}$ et faible densité intégré dans une matrice rigide à $T \ge 980\text{ °C}$.
   - **Loi D (Laminage composite à basse température) :** un matériau élastique ($\text{élasticité} \ge 0{,}55$) combiné à une matrice rigide ($H \ge 4{,}0$) à $T \le 220\text{ °C}$ — loi à l'origine de composites réels découverts dans Aethelgard tels que le *Composite Bois-Fer* ou le *Laminé Composite Eau-Fer-Cuivre (Gen 3)* —.
3. **Défaillance thermique vérifiable :** si un constituant organique ($T_{\max} < 300\text{ °C}$) en fraction $f_i \ge 0{,}25$ est porté à $T > 350\text{ °C}$, le mélange brûle (`valid = False`, dureté $\times 0{,}35$, défauts $+0{,}55$), falsifiant automatiquement les hypothèses erronées du chercheur.

---

## 3. Le Cycle Scientifique en 8 Phases, l'Invention Composable et l'Adoption Économique

Le diagramme ci-dessous retrace le parcours complet depuis un besoin ou une anomalie observée par un agent (`WorldNeedSensor`) jusqu'à la validation physique, au déploiement dans `CityResourceMarket` et à l'obsolescence ou la redécouverte éventuelle :

```mermaid
flowchart TD
    NEED["WorldNeedSensor : pénurie marché / panne atelier / climat / curiosité"] --> OBS["1. Observation et 2. Question (start_investigation)"]
    OBS --> HYP["3. Hypothèses Concurrentes >= 2 (propose_hypothesis)"]
    HYP --> DES["4. Conception et 5. Essai Déterministe (run_material_experiment)"]
    DES --> FALS{"La prédiction coïncide-t-elle avec PhysicalWorldModel ?"}
    FALS -->|"Non -> FALSIFIÉE"| REV["status='falsified' -> 7. Révision / Enregistrement WorldAnomaly"]
    FALS -->|"Oui -> CONFIRMÉE"| MAT["register_discovered_material() -> Nouveau MaterialSpec émergent"]
    MAT --> INV["OpenMachineGraphSynthesizer -> propose_and_validate_invention()"]
    INV --> GRAPH{"validate_machine_graph() : ports, T_max, eff <= 1.0"}
    GRAPH -->|"Rejeté"| REV
    GRAPH -->|"Validé"| DEP["_deploy_technology_to_npc_and_market()"]
    DEP --> MKT["Nouveau produit dans CityResourceMarket + ExecutableSkill + InheritedDocument"]
    MKT --> REP["6. Réplication et 8. Communication (adopters, v1 -> v2 -> v3)"]
```

### 3.1. Routage Cognitif des Tâches Scientifiques et Quatre Niveaux Épistémiques

Dans [`core/science_autonomy.py#L36-L44`](../../../core/science_autonomy.py#L36-L44), la table `SCIENTIFIC_TASK_ROUTING` coordonne explicitement quelles tâches sont confiées au modèle rapide, lesquelles au modèle primaire et lesquelles demeurent strictement déterministes :
- **Modèle rapide (`fast` / 2B) :** `classify_observation` (`science_classify`), `propose_design_variation` (`science_variation`).
- **Modèle primaire (`primary` / 4B+) :** `generate_competing_hypotheses` (`science_hypothesis`), `interpret_contradiction` (`science_contradiction`), `design_open_invention` (`science_invention_design`).
- **Moteur déterministe (0 LLM) :** `validate_physics_and_limits` (`deterministic_engine`).

Parallèlement, chaque PNJ conserve un **état épistémique gradué** par concept ou technologie (`EPISTEMIC_LEVELS` : `heard_of` → `claims_to_know` → `performed_once` → `reproducible_mastery`), évitant qu'une simple rumeur au sujet d'une presse hydraulique ne transforme par magie son auditeur en maître artisan.

### 3.2. Cycle de Vie Complet d'une Technologie (Maturité, Obsolescence, Perte et Redécouverte)

Toute invention validée est consignée dans un [`TechnologyRecord`](../../../core/science_invention_engine.py#L143-L171) qui évolue à travers des états vérifiables et se couple au marché ainsi qu'à la continuité générationnelle :

```mermaid
stateDiagram-v2
    [*] --> concept: Proposition initiale
    concept --> prototype: Premier essai en atelier
    prototype --> validated: validate_machine_graph() PASS
    validated --> reproducible: 1re réplication indépendante (replicate_and_adopt)
    reproducible --> industrializable: Multiples adopteurs + document archivé
    industrializable --> diffused: Adoption communautaire + produit dans CityResourceMarket
    diffused --> obsolete: Dépassée par version supérieure v2/v3 (mark_technology_obsolete)
    validated --> lost: Incendie / décès sans successeur ni archive (mark_technology_lost)
    diffused --> lost: Effondrement institutionnel ou perte documentaire
    lost --> rediscovered: Nouveau chercheur reconstruit le plan (rediscover_technology -> evt rediscovery)
    rediscovered --> validated: Réintégrée au catalogue physique et économique
```

Lors de l'exécution de [`_deploy_technology_to_npc_and_market()`](../../../core/science_invention_engine.py#L1196-L1251), l'invention produit **trois effets simultanés et tangibles** dans le monde simulé :
1. Elle enregistre un nouveau produit réel `MarketCommodity(category="tecnologia_emergente")` dans [`CityResourceMarket`](../../../core/resource_market.py), à un prix dérivé de son coût de fabrication ainsi que de l'offre et de la demande vivantes.
2. Elle inscrit une compétence exécutable (`ExecutableSkill`) dans la `SkillLibrary` de l'inventeur (et uniquement chez ceux qui la répliquent ou en étudient activement les plans).
3. Elle émet un événement causal `invention` (`certainty = 0,97`, `sources = ["scientific_trial", "workshop_log"]`) dans `WorldHistoryEngine` et crée un document physique `InheritedDocument` pouvant être conservé par une institution pour les générations futures.

---

## 4. Le Sandbox DSL à 4 Portes : Étendre les Règles du Monde sans Briser la Physique (`core/world_rules_dsl.py`)

L'un des problèmes les plus délicats d'un simulateur ouvert (en particulier lorsque des LLM ou des agents expérimentaux opèrent sur plusieurs siècles) consiste à permettre à **la physique du monde d'évoluer face à des anomalies reproductibles** sans jamais ouvrir de brèche d'injection de code (`CWE-94` / `CWE-95` [13]) ni autoriser de machines à mouvement perpétuel.

[`WorldRuleExtensionEngine`](../../../core/world_rules_dsl.py#L82-L330) implémente un **DSL déclaratif strictement typé (zéro `eval`, zéro `exec`, zéro code dynamique)** limité à **trois domaines** et à des **bornes strictes** :
- `material_blend` : `add_thermal_resistance_c ∈ [-400, 900]`, `add_hardness ∈ [-3, 4]`, `add_defect_rate ∈ [-0.25, 0.40]`.
- `energy_conversion` et `process_efficiency` : `efficiency_multiplier ∈ [0.20, 1.35]`, `wear_multiplier ∈ [0.30, 2.50]`.

Toute proposition [`WorldRuleExtension`](../../../core/world_rules_dsl.py#L61-L79) doit franchir de manière atomique **quatre portes séquentielles** à l'intérieur d'une copie isolée (`sandbox_physics = copy.deepcopy(science_engine.physics)`) :

```mermaid
sequenceDiagram
    participant NPC as "Chercheur (Anomalie)"
    participant DSL as "WorldRuleExtensionEngine"
    participant SBX as "Sandbox copy.deepcopy(PhysicalWorldModel)"
    participant LIVE as "PhysicalWorldModel Vivant + WorldHistory"

    NPC->>DSL: propose_rule_extension(domain, condition, effect, anomalies, hyps, trials)
    DSL->>DSL: Porte 1 (scientific_justification_gate) : >=1 anomalie + >=2 hypothèses + >=1 essai
    DSL->>DSL: Porte 2 (dsl_whitelist_and_bounds) : domaine autorisé, clés valides, finis (non bool/NaN/Inf)
    DSL->>SBX: Cloner PhysicalWorldModel + appliquer candidate_mod en isolation
    SBX->>SBX: Porte 3 (Invariants Physiques) : vérifier conservation CUMULÉE src.eff * Π(mult_i) <= 1.0
    SBX->>SBX: Porte 4 (prior_technologies_regression_gate) : re-valider TOUTES les techs antérieures
    alt Franchit les 4 portes
        DSL->>LIVE: Activer modifier + incrémenter version (1.0.0 -> 1.1.0) + événement rule_extension
        DSL-->>NPC: success=True, model_version="1.1.0"
    else Échoue à une porte (ex. 0.88 * 1.166 = 1.026 > 1.0)
        DSL->>DSL: status="rejected" (monde vivant 100 % intact)
        DSL-->>NPC: success=False, errors=["Violation de conservation d'énergie cumulée..."]
    end
```

On relèvera l'importance forensique de la **conservation cumulée** ajoutée lors du durcissement du Bloc 18 (`M2`, [`core/world_rules_dsl.py#L251-L265`](../../../core/world_rules_dsl.py#L251-L265)) : valider une règle isolément (`0,88 × 1,08 = 0,950 ≤ 1,0`) ne suffit pas si un acteur propose une seconde règle identique qui s'empile multiplicativement sur la première ($\eta_{\text{eff}} = 0{,}88 \times 1{,}08 \times 1{,}08 = 1{,}026 > 1{,}0$). La Porte 3 accumule le produit de **tous** les modificateurs actifs pour chaque source d'énergie et bloque l'empilement avant de toucher le modèle vivant.

---

## 5. Résultats Empiriques Vérifiés

### 5.1. Expérience Contrôlée de 4 Régimes Scientifiques (`science_4_regimes`)

La **Figure 2** (Panneau A) et le tableau ci-dessous rassemblent les résultats exacts de l'expérience comparative sur 5 jours simulés incluse dans [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`cross_cutting_v2_modules.science_4_regimes`, `passed = True`) :

![Comparaison de 4 Régimes Scientifiques, Accumulation à 300 Ans et Divergence dans les Mondes Jumeaux](images/v2_03_fig02_comparativa_4_regimenes_y_curva_300a.svg)

*Figure 2. Panneau A : comparaison empirique des 4 régimes scientifiques (`control`, `expressive_only`, `scientific_autonomous`, `mixed_society`) démontrant que les idées rhétoriques sans validation produisent `0` technologie. Panneau B : accumulation de technologies, de matériaux émergents et de produits de marché de 90 jours à 300 ans, ainsi que la divergence vérifiée entre Mondes Jumeaux (`seed=2026` vs. `twin_seed=7777`).*

| Régime Expérimental (`5 jours`) | Idées Rhétoriques | Investigations | Hypothèses (`Falsifiées`) | Essais | Techs Validées (`Validité`) | Mat. Émergents | Prod. sur Marché | Adopteurs | Règles DSL (`Version`) | Calibration |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`control`** *(sans science)* | `0` | `0` | `0` (`0`) | `0` | `0` (`0 %`) | `0` | `0` | `0` | `0` (`v1.0.0`) | `1,00` |
| **`expressive_only`** *(texte seul)* | **`12`** | `0` | `0` (`0`) | `0` | **`0`** (`0 %`) | **`0`** | **`0`** | `0` | `0` (`v1.0.0`) | `1,00` |
| **`scientific_autonomous`** | `0` | **`8`** | **`16` (`10` = `62,5 %`)** | **`22`** | **`8` (`100 %`)** | **`6`** | **`8`** | **`20`** | **`2` (`v1.2.0`)** | **`1,00`** |
| **`mixed_society`** | `0` | **`10`** | **`20` (`11` = `55,0 %`)** | **`20`** | **`10` (`100 %`)** | **`9`** | **`10`** | **`20`** | **`2` (`v1.2.0`)** | **`1,00`** |

Ce contraste fournit une preuve empirique décisive :
- **`expressive_only` démasque le théâtre scientifique :** il génère `12` déclarations plausibles d'invention, mais faute d'essais physiques et de validation de graphes de mécanismes, sa contribution fonctionnelle au monde (`CityResourceMarket`, `SkillLibrary`, `PhysicalWorldModel`) est exactement **`0`**.
- **Falsification authentique (`55,0 % – 62,5 %`) :** plus de la moitié des hypothèses proposées dans `scientific_autonomous` (`10/16`) et `mixed_society` (`11/20`) sont **réfutées par la physique déterministe**, démontrant que le moteur n'« offre » pas de découvertes garanties.

### 5.2. Audit du Sandbox DSL et Cycle de Vie d'Inventions Réelles (`CS-03` et `CS-04`)

La **Figure 3** présente à la fois l'audit thermodynamique exact du Sandbox DSL (`dsl_sandbox_audit`), les fiches technologiques émergentes de `CS-03` (Année `1225`) et le cycle vérifié de perte et de redécouverte dans `CS-04` (Année `1325`) :

![Audit Thermodynamique du Sandbox DSL et Cycle de Vie de Technologies Réelles](images/v2_03_fig03_auditoria_sandbox_dsl_y_ciclo_vida_tech.svg)

*Figure 3. Panneau A : vérification en direct de la Porte 3 de conservation cumulée dans `core/world_rules_dsl.py` (`red_electrica` `0,88 × 1,08 = 0,950` acceptée → `v1.1.0` ; empilement `0,88 × 1,166 = 1,026 > 1,0` rejeté sans mutation). Panneau B : six technologies émergentes réelles de `CS-03` (avec inventeurs, versions et adopteurs) et cycle d'invention → perte → redécouverte de la `Presse Hydraulique d'Oakhaven` dans `CS-04`.*

### 5.3. Accumulation sur 300 Ans, Divergence dans les Mondes Jumeaux et Présence dans le Dialogue Vivant LLM

Le résultat le plus révélateur de la conception composable ouverte apparaît lorsque l'on confronte **deux mondes jumeaux** (`CS-05`) partageant la **même géographie (20 biomes, 162 lieux), les mêmes lois physiques initiales et les mêmes 205 PNJ**, seule la graine aléatoire variant (`seed=2026` face à `twin_seed=7777`) :

![Illustration conceptuelle de la Divergence Technologique dans les Mondes Jumeaux — Deux branches techniques émergentes depuis une même vallée](../images/v2_03_mundos_gemelos_divergencia.jpg)

*Figure 4. Représentation visuelle de la divergence technologique émergente dans les Mondes Jumeaux (`CS-05`) : sous les mêmes lois physiques initiales, de légères différences précoces dans les besoins, les essais et les matériaux découverts conduisent à des trajectoires techniques radicalement distinctes (par exemple, prédominance hydraulique vs. métallurgique-thermique), atteignant une divergence de `94 %` en technologies et de `100 %` en matériaux à 100 ans.*

| Horizon / Comparaison (`Aethelgard`) | Technologies Totales | Matériaux Émergents | Produits dans `CityResourceMarket` | Obsolescences | Pertes / Redécouvertes | Hybrides Multi-Sociétés |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`CS-01` (`90 jours`, Année `1200`)** | `2` | `1` | `2` | `0` | `0` / `0` | `0` |
| **`CS-03` (`25 ans`, Année `1225`)** | `6` | `5` | `6` | `0` | `0` / `0` | `1` |
| **`CS-04` (`125 ans`, Année `1325`)** | `38` | `31` | `37` | **`7`** | **`1` / `1`** | `1` |
| **`CS-05` Monde A (`300 ans`, `seed=2026`)** | **`85`** (`71` noms uniques) | **`74`** | **`78`** | `2` | `0` / `0` | `1` |
| **`CS-05` Monde B (`300 ans`, `twin_seed=7777`)** | **`81` noms uniques** | — | — | — | — | — |
| **Divergence A vs. B (`300 ans` / `100 ans`)** | **`66` excl. A · `76` excl. B · `5` communes** | **`100 %` divergence (100a)** | **`94 %` divergence tech (100a)** | — | — | — |

Mais l'aspect le plus significatif pour l'immersion cognitive est que **ces technologies et matériaux émergents ne restent pas confinés dans des tables internes** : ils irriguent la conversation et la mémoire réelle des habitants dans notre évaluation en direct avec LLM dual (`command-a` + `command-r7b`) :
- **Année `1200` (`CS-01`, dialogue émergent `PNJ↔PNJ` en direct) :** `Valia` glisse spontanément à `Bruno` : *« Je le sais, Bruno. Je me suis entraînée avec la T-5796, mais la tempête nous a joué de mauvais tours. »*
- **Année `1225` (`CS-03`, `Aarón`, 1ʳᵉ génération) :** *« ... dans mon métier, nous accordons désormais davantage de valeur aux nouveaux alliages... »*
- **Année `1325` (`CS-04`, chronique `llm_verified` de 125 ans) :** *« En l'an 1323, Xavi 52 a découvert et validé un nouveau matériau, le "Laminé Composite Eau-Fer-Cuivre (Gen 3)..." »*
- **Année `1500` (`CS-05`, `Gael 276`, 3 siècles plus tard) :** *« Les inventions sont comme le pain : chaque génération ajoute sa touche, mais l'essence reste la même. Les monuments, en revanche, sont comme le grès marin... »*

---

## 6. Limites Connues et Articulation avec la Série v2

1. **Abstraction physique d'ordre zéro (propriétés scalaires) :** `PhysicalWorldModel` évalue des équations algébriques de matériaux et des réseaux de ports à un coût de calcul $< 0{,}2\text{ ms}$ (ce qui permet d'exécuter des milliers d'essais sur 3 siècles sur CPU), mais ne réalise ni simulation par éléments finis (FEA) ni dynamique des fluides numérique ; son objectif est la **plausibilité causale, la falsifiabilité et la composition ouverte**, non la CAO industrielle.
2. **Catalogue de base de 9 mécanismes primitifs :** bien que la combinaison récursive de matériaux émergents et de 9 mécanismes génère `> 80` technologies divergentes en 3 siècles, l'ajout de nouveaux mécanismes primitifs (par exemple lentilles optiques, soupapes à vapeur ou circuits logiques) élargirait davantage encore l'espace combinatoire sans modifier le validateur.
3. **Passerelle vers `V2-04`, `V2-05` et `V2-06` :**
   - Dans **[V2-04](04_simulacion_multiescala_transiciones_y_multi_sociedad.md)**, nous montrons comment cette dynamique scientifique s'exécute à l'échelle séculaire (`MultiscaleSimulationEngine`), déclenche la délibération autonome de transition d'époque (`EraTransitionEvaluator`) et hybride des technologies entre sociétés voisines de niveaux de développement distincts (`MultiSocietyEngine`).
   - Dans **[V2-05](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)**, nous analysons la manière dont l'Historien reconstruit des histoires technologiques complètes (`generate_technological_history`) en vérifiant chaque `[evt_...]` scientifique.

---

## 7. Références Bibliographiques, Code Source et Jeux de Données

### 7.1. Littérature Scientifique et Technique

1. **Popper, K. R. (1959).** *The Logic of Scientific Discovery.* Hutchinson / Routledge.
2. **Kuhn, T. S. (1962 / 2012).** *The Structure of Scientific Revolutions* (4ᵉ éd.). University of Chicago Press.
3. **Lakatos, I. (1978).** *The Methodology of Scientific Research Programmes.* Cambridge University Press. https://doi.org/10.1017/CBO9780511621123
4. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves.* Free Press / Simon & Schuster.
5. **Basalla, G. (1988).** *The Evolution of Technology.* Cambridge University Press. https://doi.org/10.1017/CBO9781107049864
6. **Kauffman, S. A. (2000).** *Investigations* (Théorie de l'*Adjacent Possible*). Oxford University Press.
7. **Mokyr, J. (2002).** *The Gifts of Athena: Historical Origins of the Knowledge Economy.* Princeton University Press. https://doi.org/10.2307/j.ctt7sv30
8. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
9. **Lu, C., Lu, C., Lange, R. T., Foerster, J., Clune, J., & Ha, D. (2024).** *The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery.* arXiv:2408.06292. https://arxiv.org/abs/2408.06292
10. **Vezhnevets, A. S., et al. (Google DeepMind, 2023).** *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia.* arXiv:2312.03664. https://arxiv.org/abs/2312.03664
11. **Stanley, K. O., Lehman, J., & Soros, L. (2017).** *Open-Endedness: The Last Grand Challenge You've Never Heard Of.* O'Reilly Media. https://www.oreilly.com/radar/open-endedness-the-last-grand-challenge-youve-never-heard-of/
12. **Hughes, E., Dennis, M., Parker-Holder, J., Behbahani, F., Mavalankar, A., Shi, Y., Schaul, T., & Rocktäschel, T. (Google DeepMind, 2024).** *Open-Endedness is Essential for Artificial Superhuman Intelligence.* ICML 2024 / arXiv:2406.04268. https://arxiv.org/abs/2406.04268
13. **MITRE Corporation (2024–2026).** *CWE-94 / CWE-95: Improper Control of Generation of Code ('Code Injection' / 'Eval Injection').* https://cwe.mitre.org/data/definitions/95.html
14. **Henrich, J. (2004).** *Demography and Cultural Evolution: How Adaptive Cultural Processes Can Produce Maladaptive Losses — The Tasmanian Case.* American Antiquity, 69(2), 197–214. https://doi.org/10.2307/4128416
15. **Schmidhuber, J. (2010).** *Formal Theory of Creativity, Fun, and Intrinsic Motivation (1990–2010).* IEEE Transactions on Autonomous Mental Development, 2(3), 230–247. https://doi.org/10.1109/TAMD.2010.2056368
16. **Fowler, M. (2010).** *Domain-Specific Languages.* Addison-Wesley Professional.
17. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
18. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691

### 7.2. Traçabilité Directe vers le Code Source, les Tests et les Jeux de Données du Laboratoire

- **Moteur de Science et Physique Déterministe en 3 Couches :** [`core/science_invention_engine.py`](../../../core/science_invention_engine.py) (`MaterialSpec`, `EnergySourceSpec`, `MechanismSpec`, `ExperimentTrial`, `HypothesisRecord`, `ScientificInvestigation`, `TechnologyRecord`, `PhysicalWorldModel`, `evaluate_material_blend`, `validate_machine_graph`, `ScienceAndInventionEngine`, `mark_technology_obsolete`, `mark_technology_lost`, `rediscover_technology`, `_deploy_technology_to_npc_and_market`).
- **Synthèse Ouverte sans Plafond et Pilote Autonome :** [`core/open_invention_generator.py`](../../../core/open_invention_generator.py) (`WorldNeedSensor`, `OpenMaterialSynthesizer`, `OpenMachineGraphSynthesizer`, `OpenProcessInnovator`) et [`core/science_autonomy.py`](../../../core/science_autonomy.py) (`ScienceAutonomyDriver`, `SCIENTIFIC_TASK_ROUTING`).
- **Sandbox DSL à 4 Portes et Conservation Cumulée :** [`core/world_rules_dsl.py`](../../../core/world_rules_dsl.py) (`ALLOWED_RULE_DOMAINS`, `ALLOWED_EFFECT_KEYS`, `WorldAnomaly`, `WorldRuleExtension`, `WorldRuleExtensionEngine.sandbox_validate_and_activate`).
- **Intégration Économique, Compétences et Routes REST :** [`core/resource_market.py`](../../../core/resource_market.py), [`memory/skill_library.py`](../../../memory/skill_library.py), [`core/api_routes.py`](../../../core/api_routes.py) (`GET /api/v2/science`, `/api/v2/rules`, `POST /api/v2/science/investigate`, `/api/v2/science/invent`, `/api/v2/science/process`, `/api/v2/rules/propose`).
- **Batteries Expérimentales et Jeu de Données Empirique Officiel :** [`experiments/v2_experiments.py`](../../../experiments/v2_experiments.py) (`V2ComparativeExperimentSuite.run_four_regime_science_comparison`), [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) et [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Suites de Tests Automatisés :** [`tests/test_bloque3_science_invention.py`](../../../tests/test_bloque3_science_invention.py), [`tests/test_bloque4_multiscale_rules.py`](../../../tests/test_bloque4_multiscale_rules.py), [`tests/test_bloque5_open_autonomy.py`](../../../tests/test_bloque5_open_autonomy.py), [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py).
- **Articles associés :** [Article V2-01 — Moteur Universel Multi-Époques](01_motor_multiepoca_y_topologia_declarativa.md) · [Article V2-02 — Histoire Causale et Continuité Générationnelle](02_historia_causal_percepciones_y_continuidad_generacional.md).

---

[⬅️ V2-02 : Histoire Causale et Continuité en 7 Couches](02_historia_causal_percepciones_y_continuidad_generacional.md) · [🏠 Index Série V2](README.md) · [▶️ V2-04 : Multi-Échelles et Multi-Sociétés](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [⏳ Études Longitudinales](estudios_longitudinales/README.md) · [📚 README Principal](../../../README.fr.md)
