# Article V2-04 — Simulation Multi-Échelles, Transitions Non Déterministes et Écosystème Multi-Sociétés

> ⬅️ [Retour au README principal](../../../README.fr.md) · 📚 [Index de la Série Scientifique v2](README.md) · ◀️ [Article V2-03 : Science Autonome et Sandbox DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · ▶️ [Article V2-05 : L'Historien du Monde (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · ⏳ [Études de Cas Longitudinales (90j → 300a)](estudios_longitudinales/README.md)  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🇬🇧 English](../en/04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../de/04_simulacion_multiescala_transiciones_y_multi_sociedad.md)
>
> **Série :** NPC Cognitive Lab v2.0 — Documentation Scientifique Intégrale (Article **V2-04** sur 06)  
> **Modules audités :** [`core/multiscale_engine.py`](../../../core/multiscale_engine.py) · [`core/multi_society_engine.py`](../../../core/multi_society_engine.py) · [`core/services/era_world_service.py`](../../../core/services/era_world_service.py) · [`core/resource_market.py`](../../../core/resource_market.py)  
> **Statut de vérification :** `182/182` tests `pytest` au vert · `all_invariants_ok = true` · Jeu de données empirique reproductible dans [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`, `twin_seed=7777`)

![Couverture éditoriale de V2-04 — Horlogerie multi-échelles des ticks aux siècles et archipel de trois civilisations en décalage asynchrone d'époque](../images/v2_04_portada_multiescala_multisociedad.jpg)

---

## Résumé (*Abstract*)

Étudier l'histoire émergente d'une civilisation soulève un paradoxe computationnel classique : en temps réel (`1 tick = 15 minutes`), simuler `300 ans` exigerait **`10 512 000` ticks** — irréalisable sur du matériel grand public si chaque tick exécute des routines détaillées — ; or comprimer le temps de manière naïve introduit généralement deux artefacts graves : (1) une **dépendance au pas d'intégration** (avancer semaine par semaine donne une population ou une natalité différente d'une avancée année par année) et (2) un **déterminisme téléologique** (les civilisations basculent automatiquement d'époque au franchissement d'une date calendaire, en ignorant la résistance sociale ou l'asymétrie entre sociétés voisines).

Ce quatrième article de la **Série v2** présente les trois sous-systèmes conçus dans les Blocs `4`, `8`, `12`, `13` et `16` pour maîtriser la *longue durée* [1] avec rigueur algorithmique : (1) [`MultiscaleSimulationEngine`](../../../core/multiscale_engine.py#L546), qui unifie **7 échelles temporelles continues** (`tick → day → week → month → year → decade → century`) sous un **accumulateur de pulsation annuelle invariant** (`_annual_pulse_counter`) et des journaux auditables [`CompressionIntervalLog`](../../../core/multiscale_engine.py#L37-L71) ; (2) [`EraTransitionEvaluator`](../../../core/multiscale_engine.py#L74-L543), qui audite **6 conditions structurelles modulées par la distance évolutive** (`forced_by_calendar = False`) et tranche la transition par **délibération citoyenne autonome** (`adopt`, `debate` ou `resist`), tout en enregistrant la dissidence minoritaire dans `WorldHistory` ; et (3) [`MultiSocietyEngine`](../../../core/multi_society_engine.py#L62-L691), qui co-simule des sociétés voisines aux dotations distinctes (`soc_forja_alta`, `soc_valle_fluvial`, `soc_isla_bruma`), engendrant spécialisation divergente, échanges et redevances commerciales, embargos, conflits, **hybridation technologique**, **décalage asynchrone d'époques** et **diaspora de spécialistes après effondrement**.

Nous validons empiriquement ces trois garanties dans [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) : (a) dans `CS-02` (1 an, `seed=2026`), les trois branches **`53×week`, `13×month` et `1×year` sont strictement identiques au bit près** (`calendar_year_end = 1201`, `annual_pulse_counter = 1`, `population_end = 206`, `births = 1`, `deaths = 0`, `marriages = 0`) ; (b) dans `CS-05` (`300 ans`, `1200 → 1500`), le moteur traite `850` naissances dynamiques, `795` décès avec héritage en 7 couches et `3 100` événements pour un coût sous-linéaire maîtrisé de **`38,1–52,1 ms/an`** sous profilage `tracemalloc` (**`12,18 ms/an`** réels sans profileur dans le monde jumeau, soit `3,65 s` pour 3 siècles), un pic RAM de **`13,91 MB`** (`tracemalloc`) et une base SQLite de **`7,16 MB`** (`save = 555 ms`, `load = 227 ms`) ; et (c) dans l'écosystème multi-sociétés, `soc_forja_alta` (`openness = 0,72`) et `soc_valle_fluvial` (`openness = 0,78`) échangent leurs techniques, hybrident `hybrid_irrigacion_e_hid__metalurgia_y_maq` et atteignent **`future_2500`** (`wealth = 16 978` et `17 382`), tandis que `soc_isla_bruma` (`openness = 0,22`, barrière `0,72–0,88`) **rejette les 3 innovations par résistance culturelle** et demeure dans **`aethelgard_medieval`**, démontrant un véritable décalage asynchrone de `2` époques (`écart de richesse = 2,16×`, `population = 4,50×`).

**Mots-clés :** *Simulation Multi-Échelles, Invariance de Rythme Temporel, Longue Durée, Transitions Non Déterministes, Délibération Sociale Autonome, Écosystème Multi-Sociétés, Hybridation Technologique, Décalage Asynchrone, Cliodynamique Computationnelle.*

---

## 1. Motivation Scientifique : Maîtriser la *Longue Durée* sans Sacrifier l'Agentivité

L'historien Fernand Braudel [1] distinguait trois rythmes simultanés dans l'histoire humaine : le temps court de l'événement (*temps événementiel* : un dialogue, une tempête, un vote), le temps moyen de la conjoncture (*conjoncture* : récoltes, cycles de prix, parcours professionnels) et la **longue durée** (*longue durée* : renouvellements générationnels, maturation institutionnelle, divergence entre civilisations voisines). En simulation multi-agents et en théorie des systèmes à événements discrets (*DEVS*, Zeigler et al. [2]), coupler ces trois échelles sans incohérence numérique impose de résoudre trois problèmes centraux :

1. **Invariance vis-à-vis de la granularité du pas (PFC §15.4) :** si un chercheur observe une année en avançant `53` fois par pas hebdomadaires (`week`), qu'un autre avance de `13` mois (`month`) et qu'un troisième effectue un unique saut annuel (`year`), le résultat macro-démographique et calendaire doit être cohérent et invariant — sans jamais multiplier par `52×` les taux de natalité ou d'activité scientifique du seul fait d'avoir choisi une échelle fine.
2. **Rejet du déterminisme chronologique (PFC §6.1–6.2) :** comme le documentent Diamond [3], Mokyr [4], Acemoglu & Robinson [5] ainsi que la cliodynamique de Turchin (*Seshat* [6]), le changement de stade technologique ou institutionnel **n'est pas une fonction du millésime**. Une société dotée d'une forte capacité technique mais soumise à une vive résistance corporative peut différer ou rejeter une transition qu'une société voisine plus ouverte adopte des décennies plus tôt.
3. **Interaction asynchrone entre civilisations hétérogènes (PFC §7) :** aucune société n'évolue en vase clos. Le commerce, les barrières culturelles, la migration de spécialistes, les hybridations technologiques et les diasporas consécutives aux crises engendrent des asymétries réelles où des sociétés situées à des époques distinctes coexistent, commercent ou se bloquent mutuellement [3, 7, 8].

---

## 2. Architecture Multi-Échelles, Délibération et Multi-Sociétés

La **Figure 1** résume les trois blocs intégrés dans [`core/multiscale_engine.py`](../../../core/multiscale_engine.py) et [`core/multi_society_engine.py`](../../../core/multi_society_engine.py).

![Architecture Multi-Échelles, Transitions Non Déterministes et Écosystème Multi-Sociétés](images/v2_04_fig01_arquitectura_multiescala_y_multisociedad.svg)

*Figure 1. Intégration des trois couches temporelles et civilisationnelles de NPC Cognitive Lab v2.0 : (1) échelle continue à 7 niveaux munie d'un accumulateur de pulsation annuelle invariant, (2) évaluateur non déterministe à 6 conditions complété par une délibération citoyenne autonome (`adopt`/`debate`/`resist`), et (3) écosystème multi-sociétés doté de spécialisation, d'hybridation, de décalage asynchrone et de diaspora après effondrement.*

---

## 3. Compression Temporelle Continue et Invariance de Rythme (§15.4)

### 3.1. Les 7 Échelles Continues et l'Accumulateur de Pulsation Annuelle

[`TIME_SCALES_TICKS`](../../../core/multiscale_engine.py#L25-L33) définit un continuum exact adossé au calendrier opérationnel de chaque époque (`96` ticks/jour, `365` jours/an en Aethelgard, configurable dynamiquement via `ws.chronos`) :

| Échelle (`scale`) | Ticks par pas | Équivalence temporelle | Usage principal en simulation |
| :--- | :---: | :---: | :--- |
| `tick` | `1` | `15` minutes | Dialogue en salle, déplacement, micro-événements |
| `day` | `96` | `24` heures | Cycles circadiens, marché quotidien, sommeil *Dreaming* |
| `week` | `672` | `7` jours | Évolution des crises climatiques, commerce hebdomadaire |
| `month` | `2 880` | `30` jours | Suivi saisonnier (`CS-02`), essais en atelier |
| `year` | `35 040` | `365` jours | Pulsations démographiques, trajectoires de vie, science autonome |
| `decade` | `350 400` | `10` ans | Renouvellements générationnels (`CS-03`), évolution institutionnelle |
| `century` | `3 504 000` | `100` ans | Histoire séculaire (`CS-04`, `CS-05`), oubli des monuments |

Pour garantir l'**invariance de rythme temporel**, [`MultiscaleSimulationEngine.advance_compressed()`](../../../core/multiscale_engine.py#L564) découple la progression fine de l'horloge (`ws.chronos.tick`) du déclenchement des processus annuels (vieillissement, mortalité avec héritage en 7 couches, mariages non consanguins respectant `CLOSE_BLOOD_CODES`, naissances, pulsations scientifiques comprimées et cycles multi-sociétés) :

```mermaid
flowchart TD
    REQ["advance_compressed(scale, steps, seed)"] --> TICKS["Calculer total_ticks = steps * TIME_SCALES_TICKS[scale]"]
    TICKS --> ACC["Mettre à jour l'accumulateur temporel continu + calendrier Chronos"]
    ACC --> CHK{"Un seuil annuel complet (days_per_year) a-t-il été franchi ?"}
    CHK -->|"Non (ex. week 1..51)"| SUB["Avancée continue horloge/climat uniquement + journaliser l'intervalle"]
    CHK -->|"Oui (à chaque année exacte franchie)"| PULSE["Incrémenter _annual_pulse_counter et initialiser RNG(seed, pulse_idx)"]
    PULSE --> DEMO["Vieillir -> Mortalité (7 couches) -> Mariages -> Naissances"]
    DEMO --> SCI["Pulsation scientifique comprimée + évolution institutionnelle + monuments (50a)"]
    SCI --> MSOC["step_inter_society_cycle() + advance_era_coexistence()"]
    MSOC --> INT{"Interruption pour événement critique ou délibération auto_deliberate_era ?"}
    INT -->|"Oui"| LOG["Clôturer CompressionIntervalLog auditable (ms, naiss., décès, événements)"]
    INT -->|"Non"| LOG
```

Chaque exécution produit un enregistrement [`CompressionIntervalLog`](../../../core/multiscale_engine.py#L37-L71) consignant `start_tick`, `end_tick`, `population_start/end`, `births_count`, `deaths_count`, `legacies_processed`, `lost_skills_count`, `inventions_count`, `elapsed_wall_ms` ainsi que les identifiants des événements générés.

### 3.2. Vérification Empirique de l'Invariance (`CS-02`) et Profilage sur 300 Ans (`CS-05`)

La **Figure 2** présente les deux bancs quantitatifs les plus exigeants du moteur multi-échelles : l'invariance identique au bit près dans `CS-02` (Panneau A) et la stabilité démographique, CPU (`ms/an`) et RAM (`tracemalloc`) sur trois siècles dans `CS-05` (Panneau B).

![Invariance de Rythme Temporel et Profilage d'Échelle sur 300 Ans](images/v2_04_fig02_invarianza_ritmo_y_rendimiento_300a.svg)

*Figure 2. Panneau A : essai contrôlé PFC §15.4 (`CS-02`, `seed=2026`) démontrant des résultats identiques au bit près entre `53×week`, `13×month` et `1×year`, accompagnés de l'empreinte réelle sur 300 ans (`13,91 MB` RAM, `52,05 ms/an`, SQLite `7,16 MB`). Panneau B : dynamique démographique complète d'Aethelgard (`1200 → 1500` : goulot d'étranglement générationnel en `1250`, reprise puis équilibre durable au plafond de `260`) et latence stable par année simulée.*

| Jalon Temporel (`CS-05`, `seed=2026`) | Année | Population Vivante | Naissances Cum. | Décès Cum. | Événements Totaux (Archiv.) | Latence Moyenne (`ms/an`) | Décalage Multi-Sociétés (`lag`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Y0` (Départ)** | `1200` | `205` | `0` | `0` | `0` (`0`) | `—` | `False` (`3/3` médiéval) |
| **`Y50` (Relève cohorte fondatrice)** | `1250` | `93` | `71` | `183` | `412` (`0`) | `44,32` | **`True`** (`2` en `2500`, `1` en `1200`) |
| **`Y100` (Expansion générationnelle)** | `1300` | `128` | `164` | `241` | `739` (`0`) | `38,09` | **`True`** |
| **`Y150` (Reprise complète)** | `1350` | `207` | `317` | `315` | `1 192` (`0`) | `41,24` | **`True`** |
| **`Y200` (Plafond durable)** | `1400` | `260` | `502` | `447` | `1 804` (`604`) | `45,47` | **`True`** |
| **`Y250` (Archive active)** | `1450` | `260` | `681` | `626` | `2 448` (`1 248`) | `49,89` | **`True`** |
| **`Y300` (Tricentenaire)** | `1500` | **`260`** | **`850`** | **`795`** | **`3 100` (`1 900`)** | **`52,05`** | **`True`** · pic RAM **`13,91 MB`** |

Deux observations scientifiques ressortent de cette série :
1. **Courbe démographique non triviale (goulot d'étranglement puis reprise) :** entre `1200` et `1250`, à mesure que s'éteint la cohorte fondatrice initiale de 205 habitants, la population fléchit organiquement jusqu'à `93` vivants avant de remonter à `207` (année `1350`) puis de se stabiliser au plafond configuré de `260` habitants (`850` naissances contre `795` décès en trois siècles), sans extinction ni explosion incontrôlée.
2. **Passation à l'échelle sous-linéaire :** grâce à l'archivage indexé non destructif (`max_events = 1200` dans `CS-05`), le coût par année simulée n'oscille qu'entre `38,09` et `52,05 ms/an` sous `tracemalloc` — soit `15,61 s` de compression pure (`17,57 s` de temps horloge total) pour un pic de **`13,91 MB`** de RAM ; hors surcharge du traceur `tracemalloc`, le monde jumeau (`twin_world`) parcourt les **3 siècles en `3,65 s` de compression pure (`12,18 ms/an`)** — avec une persistance SQLite intégrale de **`7 328 KB`** (`save = 555 ms`, `load = 227 ms`, `invariant_ok = True`).

---

## 4. Transitions d'Époque Non Déterministes et Délibération Citoyenne Autonome (§6)

![Illustration de la Délibération Sociale Autonome d'Époque et du Décalage Inter-Sociétés](../images/v2_04_deliberacion_y_desfase_asincrono.jpg)

*Figure 3. Représentation visuelle de la délibération citoyenne non déterministe sur le changement d'époque et de la frontière d'échange/embargo entre sociétés présentant différents degrés d'ouverture culturelle.*

### 4.1. Les 6 Conditions Structurelles Modulées par la Distance Évolutive

[`EraTransitionEvaluator.evaluate_transition_readiness()`](../../../core/multiscale_engine.py#L187-L347) audite six dimensions objectives du monde vivant selon des exigences dynamiques indexées sur `era_distance = max(0, rank(target) - rank(current))` ([`_requirements_for_transition()`](../../../core/multiscale_engine.py#L88-L184)) :

1. **`technical_capacity` (obligatoire) :** nombre minimal de technologies validées (`1` à `12`), matériaux émergents (`1` à `8`), itérations `v2+` (`0` à `4`), énergie haute température (`≥ 900 °C`, obligatoire pour tout saut `≥ 2` ou vers `future_2500`) et capacité électrique/production avancée (obligatoire pour les sauts de distance `3` ou vers `future_2500` depuis une distance `2`).
2. **`economic_capacity` :** diversité des biens dans `CityResourceMarket` et liquidité moyenne des habitants.
3. **`institutional_capacity` :** nombre minimal d'institutions actives (`2` à `4` : écoles, archives, conseils, guildes).
4. **`demand_pressure` :** nombre de problèmes distincts résolus, motions votées et masse démographique.
5. **`diffusion_reach` :** adoptants cumulés (`3` à `18`) et documents techniques archivés.
6. **`stability_or_pressure` :** volume minimal d'événements historiques traçables (`5` à `60`) et population vivante.

Le booléen `eligible` n'est activé que si `technical_capacity` est **impérativement** satisfaite ainsi qu'au moins `min_met ∈ {4, 5, 6}` des 6 conditions, en déclarant explicitement **`forced_by_calendar = False`**.

### 4.2. Vote Citoyen Autonome et Enregistrement de la Dissidence Minoritaire

Même lorsque `eligible = True`, la transition **n'a rien d'automatique** : [`deliberate_era_transition_autonomously()`](../../../core/multiscale_engine.py#L430-L543) convoque un échantillon représentatif comptant jusqu'à `12` citoyens vivants (en privilégiant les agents hydratés) et calcule la position individuelle `stance` à partir de leur état réel :

$$\text{stance}_i = \underbrace{(+0{,}28 \text{ si eligible sinon } -0{,}25)}_{\text{maturité structurelle}} + \underbrace{0{,}35 \cdot \mathbb{I}[\text{adoptant}]}_{\text{pratique technique}} + \underbrace{0{,}28 \cdot \mathbb{I}[\text{valeurs innov.}]}_{\text{ouverture}} - \underbrace{0{,}26 \cdot \mathbb{I}[\text{prudence/ordre}]}_{\text{conservatisme}} + \underbrace{(+0{,}14 \text{ si } S_i \ge 65;\; -0{,}16 \text{ si } S_i < 20)}_{\text{solvabilité}}$$

Chaque votant exprime `adopt` ($\text{stance} \ge 0{,}22$ et `eligible`), `resist` ($\text{stance} \le -0{,}18$) ou `debate` (zone intermédiaire). La résolution collective suit le diagramme de séquence ci-dessous, tout en inscrivant la **perception divergente de la minorité dissidente** dans `WorldHistoryEngine` ([`lines 522-537`](../../../core/multiscale_engine.py#L522-L537)) :

```mermaid
sequenceDiagram
    participant Sim as "Multiscale / API / CLI"
    participant Eval as "EraTransitionEvaluator"
    participant Pop as "Jusqu'à 12 Votants Vivants + Governance"
    participant WS as "WorldServer (switch_era)"
    participant Hist as "WorldHistoryEngine"

    Sim->>Eval: deliberate_era_transition_autonomously(ws, target_era_id)
    Eval->>Eval: evaluate_transition_readiness() -> 6 conditions (forced_by_calendar=False)
    Eval->>Pop: Évaluer stance_i (valeurs, faction, adoption tech, liquidité)
    Pop-->>Eval: vote_tally { adopt, debate, resist } + justifications individuelles
    alt eligible ET adopt > resist + 0.5 * debate
        Eval->>WS: switch_era(target_era_id) -> amorce la coexistence graduelle
    else resist > adopt ET resist >= debate
        Eval->>Hist: record_event("political_decision", "La société résiste à la transition")
    else Aucune majorité contraignante
        Eval->>Hist: record_event("political_decision", "Les assemblées débattent sans accord")
    end
    Eval->>Hist: record_perception(last_eid, observer="Secteur minoritaire", distortion="interpretation")
    Eval-->>Sim: résultat + vote_tally + votes traçables
```

---

## 5. Écosystème Multi-Sociétés : Divergence, Hybridation, Décalage Asynchrone et Diaspora (`core/multi_society_engine.py`)

Le dernier bloc de l'architecture séculaire co-simule **plusieurs sociétés voisines simultanées** — chacune étant en outre adossée à son propre paquet territorial JSON complet dans [`worlds/soc_forja_alta/`](../../../worlds/soc_forja_alta/manifest.json), [`worlds/soc_valle_fluvial/`](../../../worlds/soc_valle_fluvial/manifest.json) et [`worlds/soc_isla_bruma/`](../../../worlds/soc_isla_bruma/manifest.json).

### 5.1. Équation d'Adoption Sélective vs. Résistance Culturelle

Dans [`step_inter_society_cycle()`](../../../core/multi_society_engine.py#L204-L463), chaque paire de sociétés reliée par une route ouverte évalue le transfert de chaque technologie connue `tid` à l'aide de l'indice d'impulsion d'adoption :

$$\text{adoption\_drive} = \text{openness}_{\text{dst}} \cdot (1 - \text{knowledge\_barrier}) \cdot \bigl(0{,}6 + 0{,}4 \cdot \max(0,\, \text{diplomacy})\bigr)$$

- Si $\text{adoption\_drive} \ge 0{,}35$ : la société destinataire **adopte** la technique (`inter_society_tech_exchange`).
- Si $\text{adoption\_drive} < 0{,}35$ et $\text{openness}_{\text{dst}} < 0{,}30$ : la société destinataire la **rejette explicitement par résistance culturelle** (`rejected_tech_ids`, `inter_society_tech_resistance`).
- **Hybridation technologique ([`lines 369-416`](../../../core/multi_society_engine.py#L369-L416)) :** lorsque deux sociétés ouvertes ($\text{openness} \ge 0{,}55$) entretiennent une diplomatie favorable ($\ge 0{,}25$) et une faible barrière ($\le 0{,}50$) avec des spécialisations complémentaires (`spec_a ≠ spec_b`), elles synthétisent une **nouvelle technologie hybride** (`hybrid_<spec_a>__<spec_b>`), accroissent leur `innovation_index` (`+0,40`), consignent un événement `innovation` (`certainty = 0.92`) et engendrent une **nouvelle pratique culturelle émergente** (*« Rencontre des Savoirs ... »* / `Encuentro de Saberes ...`) dans `GenerationalContinuityEngine`.
- **Avancée asynchrone d'époque ([`lines 419-436`](../../../core/multi_society_engine.py#L419-L436)) :** chaque société progresse indépendamment le long de `ERA_STAGE_ORDER` dès qu'elle réunit simultanément `innovation_index ≥ 1,6`, `wealth ≥ 800`, `openness ≥ 0,55` et `≥ 2` technologies connues.
- **Commerce vivant, redevances, embargos et diaspora après effondrement :** [`execute_inter_society_trade()`](../../../core/multi_society_engine.py#L498-L595) permet d'importer des spécialités voisines directement dans `CityResourceMarket` (*Lingot Trempé des Hautes Cimes* / *Lingote Templado de Cumbres Altas*, *Vanne et Grain d'Élite de la Vallée* / *Compuerta y Grano Selecto del Valle*, *Cartographie et Conserves de la Brume* / *Cartografía y Conservas de la Bruma*), d'exporter des technologies locales moyennant redevances ou de décréter des embargos ; par ailleurs, si une société chute à `wealth ≤ 20` ou `population ≤ 12` (`status = "collapsed"`), ses spécialistes survivants émigrent automatiquement (`migrate_specialist()`) vers une société voisine ouverte en emportant leur technologie.

### 5.2. Résultats Empiriques Réels après 300 Ans (`CS-05`, Année `1500`)

La **Figure 4** et le graphe relationnel ci-dessous restituent l'état exact atteint par les trois sociétés dans [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`CS-05_300_years_and_twins.primary_world.multi_society_overview`) :

![Écosystème Multi-Sociétés Réel après 300 Ans — Décalage Asynchrone et Hybridation](images/v2_04_fig03_ecosistema_multisociedad_y_desfase.svg)

*Figure 4. Panneau A : graphe réel des échanges, de l'hybridation et de la résistance culturelle en l'an `1500` (`CS-05`). Panneau B : écart socio-économique accumulé en 3 siècles entre les sociétés ouvertes (`future_2500`) et l'enclave isolée (`aethelgard_medieval`). Panneau C : matrice des seuils dynamiques par distance évolutive dans `EraTransitionEvaluator`.*

```mermaid
graph LR
    FA["Confédération Forja Alta (soc_forja_alta)<br/>Époque : future_2500 · Pop : 416<br/>Richesse : 16 978 · Innov : 40,0"]
    VF["Ligue Valle Fluvial (soc_valle_fluvial)<br/>Époque : future_2500 · Pop : 1 378<br/>Richesse : 17 382 · Innov : 34,0"]
    IB["Enclave Isla de la Bruma (soc_isla_bruma)<br/>Époque : aethelgard_medieval (LAG -2)<br/>Pop : 306 · Richesse : 8 048 · Innov : 12,0"]

    FA <-->|"Alliance dipl=+0,65 · barrière=0,20<br/>vol=897,5 · drive=0,54<br/>HYBRIDENT hybrid_irrigacion__metalurgia"| VF
    VF -.->|"dipl=+0,15 · barrière=0,72 · vol=495,5<br/>drive=0,04 -> 3 TECHS REJETÉES"| IB
    FA x--x|"Route fermée · dipl=-0,10 · barrière=0,88<br/>vol=2,0 (embargo de facto)"| IB
```

| Société (`society_id`) | Époque Initiale → Finale (`1500`) | Ouverture (`openness`) | Population (`1200 → 1500`) | Richesse (`1200 → 1500`) | `innovation_index` | Technologies Connues (`Rejetées`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`soc_forja_alta`** | `medieval` → **`future_2500`** | `0,72` | `95` → **`416`** | `640` → **`16 978`** | **`40,0`** | `forja_alta_presion`, `canales_hidraulicos`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** (`0` rejet.) |
| **`soc_valle_fluvial`** | `medieval` → **`future_2500`** | `0,78` | `140` → **`1 378`** | `720` → **`17 382`** | **`34,0`** | `canales_hidraulicos`, `forja_alta_presion`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** (`0` rejet.) |
| **`soc_isla_bruma`** | `medieval` → **`aethelgard_medieval`** | **`0,22`** | `55` → **`306`** | `310` → **`8 048`** | `12,0` | `navegacion_estelar_local` (**`3` rejetées :** `canales`, `forja`, `hybride`) |

Ce résultat valide empiriquement une hypothèse cardinale de l'histoire économique comparée [3, 5] : sous exactement les mêmes règles universelles, **l'isolement culturel (`openness = 0,22`) et les barrières épistémiques (`0,72–0,88`) suffisent à engendrer un décalage civilisationnel de deux époques entières**, un écart de richesse de **`2,16×`** (`17 382` contre `8 048`) et un écart démographique de **`4,50×`** (`1 378` contre `306`), tout en préservant l'identité propre et l'autonomie technique locale de l'enclave insulaire (*navigation stellaire*).

---

## 6. Limites Connues et Articulation avec la Série v2

1. **Résolution macro vs. micro dans les sociétés voisines :** tandis que le monde protagoniste (`Aethelgard`) simule ses `205–260` PNJ individuels avec généalogies, cortex 6-modal et héritages en 7 couches, les sociétés voisines au sein de `MultiSocietyEngine` évoluent sur un plan méso-macro hautement efficace (`O(S²)` par pulsation), couplé au marché et à l'histoire du monde principal. Toute société voisine peut néanmoins être promue au rang de monde protagoniste complet en chargeant son paquet `worlds/soc_*/` via `POST /api/v2/world/reset` ou `--world soc_forja_alta`.
2. **Seuil déterministe de progression dans les sociétés voisines :** dans `MultiSocietyEngine`, la transition d'époque des sociétés voisines repose sur un critère compact (`innovation_index ≥ 1,6`, `wealth ≥ 800`, `openness ≥ 0,55`, `≥ 2` technologies) qui a accéléré le passage de `Forja Alta` et `Valle Fluvial` vers `future_2500` dès les `50` premières années comprimées ; calibrer la pente d'`innovation_index` à l'échelle de la décennie permettra d'affiner des progressions plus graduelles (`medieval → 2026 → 2500`) étalées sur plusieurs siècles.
3. **Passerelle vers `V2-05` et `V2-06` :**
   - Dans **[V2-05](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)**, nous disséquons l'**Historien du Monde (§16)**, qui synthétise toute cette trame séculaire (`3 100` événements, `1 900` archivés, `3` sociétés, `8` générations) en chroniques forensiques auditables affichant `100 %` d'ancrage (*grounding*) vérifié en direct (`14/14` avec `command-a`).
   - Dans **[V2-06](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md)**, nous clôturons la série principale par les 8 dimensions PFC §18.1, l'ingénierie de production et le post-mortem de sécurité du Bloc 18.

---

## 7. Références Bibliographiques, Code Source et Jeux de Données

### 7.1. Littérature Scientifique et Technique

1. **Braudel, F. (1958).** *Histoire et Sciences sociales : La longue durée.* Annales. Histoire, Sciences Sociales, 13(4), 725–753. https://doi.org/10.3406/ahess.1958.2781
2. **Zeigler, B. P., Muzy, A., & Kofman, E. (2018).** *Theory of Modeling and Simulation: Discrete Event & Iterative System Computational Foundations* (3ᵉ éd.). Academic Press. https://doi.org/10.1016/C2016-0-03987-6
3. **Diamond, J. (1997).** *Guns, Germs, and Steel: The Fates of Human Societies.* W. W. Norton & Company.
4. **Mokyr, J. (1990).** *The Lever of Riches: Technological Creativity and Economic Progress.* Oxford University Press.
5. **Acemoglu, D., & Robinson, J. A. (2012).** *Why Nations Fail: The Origins of Power, Prosperity, and Poverty.* Crown Business.
6. **Turchin, P., Whitehouse, H., François, P., Slingerland, E., & Collard, M. (2012).** *A Historical Database of Sociocultural Evolution (Cliodynamics / Seshat).* Cliodynamics, 3(2), 271–293. https://doi.org/10.21237/C7clio3215770
7. **Turchin, P., Currie, T. E., Whitehouse, H., et al. (2018).** *Quantitative Historical Analysis Uncovers a Single Dimension of Complexity That Structures Global Variation in Human Social Organization.* PNAS, 115(2), E144–E151. https://doi.org/10.1073/pnas.1708800115
8. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5ᵉ éd.). Free Press.
9. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up.* MIT Press.
10. **Schelling, T. C. (1978).** *Micromotives and Macrobehavior.* W. W. Norton & Company.
11. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves.* Free Press.
12. **Ostrom, E. (1990).** *Governing the Commons: The Evolution of Institutions for Collective Action.* Cambridge University Press. https://doi.org/10.1017/CBO9780511807763
13. **North, D. C. (1990).** *Institutions, Institutional Change and Economic Performance.* Cambridge University Press.
14. **Grimm, V., Railsback, S. F., Vincenot, C. E., et al. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models.* JASSS, 23(2), 7. https://doi.org/10.18564/jasss.4259
15. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
16. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691
17. **Weinan, E. (2011).** *Principles of Multiscale Modeling.* Cambridge University Press. https://doi.org/10.1017/CBO9780511977329
18. **Boyd, R., & Richerson, P. J. (1985).** *Culture and the Evolutionary Process.* University of Chicago Press.

### 7.2. Traçabilité Directe vers le Code Source, les Paquets, les Tests et les Jeux de Données

- **Moteur Multi-Échelles et Évaluateur Non Déterministe :** [`core/multiscale_engine.py`](../../../core/multiscale_engine.py) (`TIME_SCALES_TICKS`, `CompressionIntervalLog`, `EraTransitionEvaluator._requirements_for_transition`, `evaluate_transition_readiness`, `enact_or_defer_transition`, `deliberate_era_transition_autonomously`, `MultiscaleSimulationEngine.advance_compressed`).
- **Moteur Multi-Sociétés :** [`core/multi_society_engine.py`](../../../core/multi_society_engine.py) (`ERA_STAGE_ORDER`, `SocietyProfile`, `InterSocietyRelation`, `MultiSocietyEngine`, `migrate_specialist`, `step_inter_society_cycle`, `execute_inter_society_trade`, `_inject_inter_society_imports`).
- **Paquets Territoriaux des 3 Sociétés Voisines :** [`worlds/soc_forja_alta/manifest.json`](../../../worlds/soc_forja_alta/manifest.json), [`worlds/soc_valle_fluvial/manifest.json`](../../../worlds/soc_valle_fluvial/manifest.json), [`worlds/soc_isla_bruma/manifest.json`](../../../worlds/soc_isla_bruma/manifest.json).
- **Routes API REST et Comparateur de Graines :** [`core/api_routes.py`](../../../core/api_routes.py) (`GET /api/v2/multiscale`, `/api/v2/societies`, `/api/v2/compare_seeds`, `POST /api/v2/multiscale/advance`, `/api/v2/societies/step`, `/api/v2/societies/trade`) et [`core/services/era_world_service.py`](../../../core/services/era_world_service.py) (`compare_civilization_seeds`).
- **Batteries Expérimentales et Jeu de Données Empirique Officiel :** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) (`run_cs02_1_year`, `run_cs05_300_years_and_twins`) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Suites de Tests Automatisés :** [`tests/test_bloque4_multiscale_rules.py`](../../../tests/test_bloque4_multiscale_rules.py), [`tests/test_bloque8_v2_product_leap.py`](../../../tests/test_bloque8_v2_product_leap.py), [`tests/test_bloque13_pfc_complete.py`](../../../tests/test_bloque13_pfc_complete.py), [`tests/test_bloque16_pfc_100_closure.py`](../../../tests/test_bloque16_pfc_100_closure.py).
- **Articles associés :** [Article V2-01 — Moteur Universel Multi-Époques](01_motor_multiepoca_y_topologia_declarativa.md) · [Article V2-02 — Histoire Causale et Continuité](02_historia_causal_percepciones_y_continuidad_generacional.md) · [Article V2-03 — Science Autonome et Sandbox DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [Article V2-05 — L'Historien du Monde (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md).

---

[⬅️ V2-03 : Science Autonome et Sandbox DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [🏠 Index Série V2](README.md) · [▶️ V2-05 : L'Historien du Monde (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [⏳ Études Longitudinales](estudios_longitudinales/README.md) · [📚 README Principal](../../../README.fr.md)
