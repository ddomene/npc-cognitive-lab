# CS-02 · Horizon 1 An — Cycle Saisonnier Complet et Invariance Multi-Échelles

> **Sous-série d'Études de Cas Longitudinales sur Aethelgard v2 (`CS-02` sur `05`)**  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../../estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [🇬🇧 English](../../en/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../../de/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md)  
> **Horizon :** `1 Année Solaire` (`365 jours` · `35 040` ticks · `An 1200 → 1201 ap. J.-C.`) · **Statut :** ✅ Publié · **Graine :** `seed = 2026`  
> **Jeu de données officiel :** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`CS-02_1_year`, `rhythm_invariance_test.invariance_ok = true`, `160,85 ms` au total)

[⬅️ CS-01 : Horizon 90 Jours (V2 vs. V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🏠 Index Études Longitudinales](README.md) · [▶️ CS-03 : Horizon 25 Ans (1 Génération)](03_horizonte_25_anos_primera_generacion_y_herencia.md) · [📚 Index Série V2](../README.md) · [🏠 README Principal](../../../../README.fr.md)

---

![Couverture CS-02 : Astrolabe Saisonnier M1-M12 et Invariance de Rythme Temporel 53xweek == 13xmonth == 1xyear](images/cs_02_portada_horizonte_1_ano_invariancia.svg)
*Couverture CS-02 : Astrolabe saisonnier des 12 mois de la première année solaire d'Aethelgard (à gauche, montrant les impulsions mensuelles de crises climatiques, l'accalmie estivale `M7–M9` et l'impulsion annuelle de clôture en `M12`) et convergence exacte des trois horloges d'invariance `53×week`, `13×month` et `1×year` vers un état démographique identique au bit près en l'An `1201` (à droite).*

---

## Résumé Exécutif

Alors que `CS-01` (`90 jours`) a validé l'équivalence et la supériorité directe de V2 sur V1 à résolution micro-journalière, passer sans filet de sécurité de `90` jours à `25`, `125` ou `300` ans exposerait à un risque méthodologique fatal en modélisation multi-échelles : **la dérive par discrétisation temporelle**. Si faire avancer un monde semaine par semaine produit une démographie différente que de le faire avancer mois par mois ou année par année, toute conclusion historique pluriséculaire devient un artefact du pas de temps et non une propriété émergente de la société (Zeigler et al., 2018 ; Weinan, 2011).

L'étude de cas **`CS-02` (`1 An` = `365 jours` = `35 040` ticks)** verrouille ce maillon grâce à deux expériences complémentaires entièrement organiques (sans interventions ni crises forcées) exécutées en **`160,85 ms`** au total (`seed = 2026`) :

1. **Cycle saisonnier mensuel complet (`M0 → M12`) :** `12` pas `month` (`30` jours chacun) plus `5` pas `day` complètent les `365` jours solaires exacts (`An 1200 → 1201`) en **`18,27 ms` de compression pure (`18,31 ms/an`, `0` agent hydraté en RAM)**, projetant à peine `457,75 ms` pour une génération complète de `25` ans. L'année présente une saisonnalité climatique organique nette (`8` chocs de routes en hiver/printemps/automne contre **`0` crise durant l'accalmie estivale `M7–M9`**) et culmine en `M12` (`T-35040`) avec le premier mariage organique (`11 → 12`) et la première naissance (`205 → 206`).
2. **Test contrôlé d'invariance de rythme temporel (PFC §15.4) :** trois mondes vierges identiques avancés par **`53×week`** (`35 616` ticks, `32,30 ms`), **`13×month`** (`37 440` ticks, `34,28 ms`) et **`1×year`** (`35 040` ticks, `34,34 ms`) convergent vers un résultat **identique au bit près** (`calendar_year_end = 1201`, `annual_pulse_counter = 1`, `population_end = 206`, `births = 1`, `deaths = 0`, `marriages = 0`, dispersion relative de latence `6,32 %` (`< 6,4 %`)), vérifiant `invariance_ok = true`.
3. **Honnêteté structurelle sans scénarisation :** les `11` événements consignés sur `M0..M12` (`4` types, `7` sources hétérogènes, `100 %` `hecho_confirmado`) sont délibérément dépourvus d'arêtes causales artificielles (`causal_edges = 0`), de monuments forcés (`0`) ou de sauts technologiques prématurés (`0`), tout en maintenant `0` contradiction biographique et `grounding_score = 1.0000` (`11/11` citations vérifiées).

---

## 1. Le Problème de la Discrétisation Temporelle et l'Accumulateur Persistant (§15.4)

Dans les simulateurs à événements discrets multi-échelles (*Discrete Event System Specification*, DEVS ; Zeigler et al., 2018), le défaut le plus fréquent lorsqu'on combine des pas fins (`week`, `month`) avec des processus macro-biologiques annuels (vieillissement, natalité, mortalité, transmission générationnelle) revêt deux formes opposées :

- **Erreur par troncature (sous-échantillonnage) :** si le moteur calcule `full_years = total_ticks // ticks_per_year` de façon *sans mémoire* à chaque appel, avancer `53` fois de `1 week` ou `12` fois de `1 month` (`360` jours) évalue `0` année complète à chaque invocation : le calendrier progresse sans jamais faire vieillir les agents ni déclencher d'impulsion biologique, tout en accumulant `5` jours perdus par an (`15` ans de dérive tous les `3` siècles).
- **Erreur par sur-échantillonnage :** si, pour éviter la troncature, l'impulsion biologique s'exécute à chaque pas sous-annuel sans mise à l'échelle ni accumulation, la mortalité et la fertilité annuelles sont multipliées par `12×` ou `52×`, provoquant une extinction instantanée ou une explosion exponentielle.

L'architecture de [`MultiscaleSimulationEngine.advance_compressed()`](../../../../core/multiscale_engine.py#L602-L621) élimine ces deux pathologies grâce à l'accumulateur entier persistant **`_pending_annual_ticks`** (également sérialisé dans SQLite afin de préserver la continuité entre sauvegardes). Soit $T_{\text{year}} = \text{days\_per\_year} \times \text{ticks\_per\_day}$ (dans Aethelgard, $365 \times 96 = 35\,040$ ticks) et $\Delta_{\text{scale}}$ la durée dynamique du pas demandé :

$$
T_{\text{eff}} = P_{\text{prev}} + \text{steps} \cdot \Delta_{\text{scale}}, \qquad
Y_{\text{full}} = \left\lfloor \frac{T_{\text{eff}}}{T_{\text{year}}} \right\rfloor, \qquad
P_{\text{new}} = T_{\text{eff}} \bmod T_{\text{year}}
$$

```mermaid
flowchart TD
    IN["advance_compressed(steps, scale, seed)<br/>total_ticks = steps × dynamic_scales[scale]"] --> ACC["T_eff = _pending_annual_ticks + total_ticks<br/>full_years = T_eff // ticks_per_year<br/>new_pending = T_eff % ticks_per_year"]
    ACC --> CHK{"full_years >= 1 ?"}
    CHK -- "Non (avancée sous-annuelle M1..M11)" --> SUB["Avance chronos.tick += total_ticks<br/>Évalue climat/routes/marché de la période<br/>Enregistre _pending_annual_ticks = new_pending"]
    CHK -- "Oui (franchit la frontière solaire 35 040t)" --> LOOP["Boucle y_idx = 0 .. full_years - 1 :<br/>_annual_pulse_counter += 1<br/>_run_annual_macro_pulse(rng, pulse_year_idx)"]
    LOOP --> REM["Avance les rem_ticks restants (new_pending)<br/>Persiste _pending_annual_ticks = new_pending<br/>Enregistre CompressionIntervalLog"]
```

Cette conception découple intégralement la **cadence d'observation du chercheur** (`week`, `month`, `year`) de la **fréquence physique des impulsions biologiques** (`1` impulsion exacte tous les `35 040` ticks cumulés), préservant une arithmétique modulaire entière exempte d'erreurs de virgule flottante.

---

## 2. Anatomie du Cycle Saisonnier Complet (`M0 → M12`, An `1200 → 1201`)

Pour observer l'évolution d'Aethelgard durant une année solaire complète sans forcer aucune crise législative ni impulsion scientifique manuelle, `run_cs02_1_year()` ([`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L670-L736)) exécute `12` pas `month` (`12 × 2 880 = 34 560` ticks = `360` jours) suivis de `5` pas `day` (`480` ticks = `5` jours), totalisant exactement **`35 040` ticks (`365` jours)**.

![Fig. 1 : Cycle Saisonnier Mensuel M0 → M12 et Stabilisation du Coût de Compression](images/cs_02_fig01_ciclo_mensual_m0_m12_y_estacionalidad.svg)
*Figure 1 : Panneau A : trajectoire cumulée des événements (`0 → 11`) et impulsions mensuelles (`Δ`), mettant en évidence les épisodes climatiques d'hiver/printemps/automne, l'accalmie estivale complète en `M7–M9` (`0` crise) et le saut démographique au franchissement de `35 040` ticks en `M12`. Panneau B : convergence du coût de calcul `avg_ms_per_year` jusqu'à sa stabilisation à `18,31 ms/an`.*

### 2.1 Série Mensuelle Complète (`M0 → M12`) de `CS-02_1_year.timeline`

| Mois | Tick | Année | Population | Naiss. / Décès | Mariages | Événements cum. (`Δ`) | Types / Sources | Coût moyen (`ms/an`) | Phase saisonnière / Jalon observé |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`M0`** | `0` | `1200` | `205` | `0` / `0` | `11` | `0` (`—`) | `0` / `0` | `0,00` | Ligne de base `T = 0` (`CS-00`) |
| **`M1`** | `2 880` | `1200` | `205` | `0` / `0` | `11` | `1` (`+1`) | `1` / `2` | `16,22` | Hiver · Première coupure climatique sur les routes |
| **`M2`** | `5 760` | `1200` | `205` | `0` / `0` | `11` | `2` (`+1`) | `1` / `2` | `16,71` | Hiver · Deuxième coupure climatique sur le marché |
| **`M3`** | `8 640` | `1200` | `205` | `0` / `0` | `11` | `2` (`0`) | `1` / `2` | `23,17` | Transition hiver→printemps (pic transitoire ms/an) |
| **`M4`** | `11 520` | `1200` | `205` | `0` / `0` | `11` | `3` (`+1`) | `1` / `2` | `22,93` | Printemps · Troisième épisode de pénurie logistique |
| **`M5`** | `14 400` | `1200` | `205` | `0` / `0` | `11` | `4` (`+1`) | `1` / `2` | `21,51` | Printemps · Quatrième épisode climatique |
| **`M6`** | `17 280` | `1200` | `205` | `0` / `0` | `11` | `5` (`+1`) | `1` / `2` | `20,41` | Fin de printemps · Cinquième épisode climatique |
| **`M7`** | `20 160` | `1200` | `205` | `0` / `0` | `11` | `5` (`0`) | `1` / `2` | `19,29` | **Été · Accalmie estivale (`0` coupure d'approvisionnement)** |
| **`M8`** | `23 040` | `1200` | `205` | `0` / `0` | `11` | `5` (`0`) | `1` / `2` | `18,35` | **Été · Accalmie estivale (`0` coupure d'approvisionnement)** |
| **`M9`** | `25 920` | `1200` | `205` | `0` / `0` | `11` | `5` (`0`) | `1` / `2` | `17,68` | **Été · Accalmie estivale (`0` coupure d'approvisionnement)** |
| **`M10`** | `28 800` | `1200` | `205` | `0` / `0` | `11` | `6` (`+1`) | `1` / `2` | `17,23` | Automne · Reprise des tempêtes sur les routes |
| **`M11`** | `31 680` | `1200` | `205` | `0` / `0` | `11` | `7` (`+1`) | `1` / `2` | `16,94` | Automne tardif · Septième coupure climatique |
| **`M12`** | **`35 040`** | **`1201`** | **`206`** | **`+1` / `0`** | **`12`** | **`11` (`+4`)** | **`4` / `7`** | **`18,31`** | **Clôture solaire (`+5j`) : mariage + naissance + recensement annuel** |

Trois propriétés majeures ressortent de cette série mensuelle :

1. **Modulation saisonnière authentique :** durant les onze premiers mois (`M1–M11`), les seuls événements enregistrés émanent des paires de sources `["market_ledger", "climate_observation"]` (coupures de routes vers `bosque`, `cantera` ou `costa`), concentrées dans les saisons humides/hivernales (`M1–M2`, `M4–M6`, `M10–M12`) avec un trimestre complet de stabilité estivale (`M7–M9`).
2. **Transition atomique du Nouvel An (`T = 35 040`) :** lors de l'ajout des `5` derniers jours solaires en `M12`, `_pending_annual_ticks` franchit `35 040` exactement une fois, déclenchant l'impulsion démographique annuelle : l'alliance matrimoniale entre **Leoncio (`Famille Sterling`)** et **Tressa (`Communauté El Roble`)** (certitude `97 %`, sources `civil_registry` + `witness_testimony`), la naissance d'**Aarón** au sein de la **`Famille Lindqvist`** (descendant de `Mira` et `Torcuato`, certitude `98 %`, sources `civil_registry` + `family_memory`), et l'enregistrement `demographic_shift` (certitude `95 %`, sources `demographic_census` + `simulator_state`), faisant passer les types d'événements de `1 → 4` et les sources hétérogènes de `2 → 7`.
3. **Budget de calcul en mode compressé (`hydrated_agents_count = 0`) :** en opérant sur des registres démographiques et économiques légers sans hydrater les cortex complets de `205` PNJ (`_in_compressed_mode = True`), l'année entière ne consomme que **`18,27 ms`** de compression (`18,31 ms/an`), contre les `79,59 s` requises par V1 pour un seul trimestre (`90` jours) — soit une accélération effective supérieure à **`17 000×`** en mode macro compressé.

---

## 3. Test Contrôlé d'Invariance de Rythme Temporel (PFC §15.4)

La contribution méthodologique la plus exigeante de `CS-02` est `rhythm_invariance_test` : démontrer expérimentalement que le destin démographique d'une civilisation **ne dépend pas du choix du chercheur d'avancer à granularité hebdomadaire, mensuelle ou annuelle**.

![Fig. 2 : Test Contrôlé d'Invariance de Rythme Temporel (53xweek vs 13xmonth vs 1xyear)](images/cs_02_fig02_prueba_invariancia_ritmo_temporal.svg)
*Figure 2 : Panneau A : temps d'exécution pratiquement identiques (`32,30–34,34 ms`, dispersion relative `6,32 %` / `< 6,4 %`) sur les trois branches de test, accompagnés de l'explication des deux erreurs classiques éliminées par `_pending_annual_ticks`. Panneau B : matrice de convergence identique au bit près sur les sept variables d'état.*

```mermaid
sequenceDiagram
    autonumber
    participant A as Branche A · 53×week (seed=2026)
    participant B as Branche B · 13×month (seed=2026)
    participant C as Branche C · 1×year (seed=2026)
    participant Acc as Accumulateur _pending_annual_ticks

    A->>Acc: 53 × 672 = 35 616 ticks → full_years = 1, reste = 576t
    B->>Acc: 13 × 2 880 = 37 440 ticks → full_years = 1, reste = 2 400t
    C->>Acc: 1 × 35 040 = 35 040 ticks → full_years = 1, reste = 0t
    Note over A,C: Les 3 branches invoquent _run_annual_macro_pulse(pulse_year_idx=1, rng=Random(2026))
    Acc-->>A: An 1201 · pop=206 · +1 naiss. · 0 décès · 32,30 ms
    Acc-->>B: An 1201 · pop=206 · +1 naiss. · 0 décès · 34,28 ms
    Acc-->>C: An 1201 · pop=206 · +1 naiss. · 0 décès · 34,34 ms
```

| Variable auditée (`seed = 2026`) | Branche A (`53×week`) | Branche B (`13×month`) | Branche C (`1×year`) | Convergence |
|---|---:|---:|---:|---|
| **Ticks totaux avancés** | `35 616` (`+576t` reste) | `37 440` (`+2 400t` reste) | `35 040` (`0t` reste) | Reste préservé dans l'accumulateur |
| **Année calendaire finale (`calendar_year_end`)** | **`1201`** | **`1201`** | **`1201`** | ✅ **Identique (`100 %`)** |
| **Impulsions annuelles exécutées (`annual_pulse_counter`)** | **`1`** | **`1`** | **`1`** | ✅ **Identique (`100 %`)** |
| **Population finale (`population_end`)** | **`206`** | **`206`** | **`206`** | ✅ **Identique (`100 %`)** |
| **Naissances (`births_count`)** | **`1`** | **`1`** | **`1`** | ✅ **Identique (`100 %`)** |
| **Décès (`deaths_count`)** | **`0`** | **`0`** | **`0`** | ✅ **Identique (`100 %`)** |
| **Mariages lors de l'impulsion (`marriages_count`)** | **`0`** | **`0`** | **`0`** | ✅ **Identique (`100 %`)** |
| **Technologies émergentes (`technologies_count`)** | **`0`** | **`0`** | **`0`** | ✅ **Identique (`100 %`)** |
| **Temps réel (`elapsed_ms`)** | **`32,30 ms`** | **`34,28 ms`** | **`34,34 ms`** | ✅ **$\Delta = 6{,}32\,\%$ ($O(1)$/an)** |

**Note de déterminisme fin sur les mariages (`1` en `M12` vs. `0` dans le test d'invariance) :** la comparaison révèle un détail élégant de traçabilité des graines. Dans la série mensuelle `M0..M12`, le pas de clôture `5×day` a reçu `seed = 2026 + 365 = 2391` (générant le mariage `Leoncio–Tressa`), alors que les trois branches de `rhythm_invariance_test` ont reçu exactement la même graine `seed = 2026` — et toutes trois ont reproduit au bit près le même résultat (`0` mariage, `1` naissance, `206` PNJ). Cela démontre que la variabilité dépend exclusivement de la graine explicite et jamais de la taille du pas temporel.

---

## 4. Profil PFC §18.1 à l'An 1 et Lecture Honnête des Zéros Organiques

![Fig. 3 : Profil PFC §18.1 en An 1 et Contraste Honnête CS-01 vs. CS-02 vs. CS-03](images/cs_02_fig03_perfil_pfc_1_ano_y_puente_multiescala.svg)
*Figure 3 : Panneau A : répartition des 4 types d'événements organiques, `100 %` de certitude confirmée (`11/11`) et jalons vérifiés en `M12`. Panneau B : contraste honnête entre le dispositif à sondes dirigées de `CS-01`, l'année purement organique de `CS-02` et l'essor générationnel de `CS-03` (`25` ans).*

```mermaid
graph LR
    CS1["CS-01 (90 jours)<br/>Tests dirigés §18.2<br/>20 év. · 6 arêtes · 2 techs"] --> CS2["CS-02 (1 an organique)<br/>Zéro intervention forcée<br/>11 év. racines · 0 arête fausse · 100 % invariance"]
    CS2 --> CS3["CS-03 (25 ans · 1 Gén.)<br/>Essor organique validé<br/>173 év. · 60 arêtes · 47 legs · 6 techs"]
```

Un point essentiel d'honnêteté scientifique dans `CS-02` consiste à expliquer **quatre observations réelles** du rapport au lieu de les dissimuler :

1. **Pourquoi `causal_edges = 0` dans `CS-02` :** en l'absence d'une session parlementaire forcée comme celle de `CS-01` (`J15`), des crises d'approvisionnement dues aux tempêtes, un mariage entre deux familles et une naissance dans une autre lignée constituent des événements indépendants. Le fait que le moteur enregistre `0` arête causale démontre que **`WorldHistory` n'invente jamais de fausses connexions causales par simple proximité temporelle**.
2. **Pourquoi `technologies_count = 0` à la fin de l'An `1` :** en mode de compression annuelle organique (`_run_annual_macro_pulse`), la science autonome accumule observations et essais sur des cycles pluriannuels afin d'éviter une inflation irréaliste d'inventions dès la première année. Comme nous le verrons dans `CS-03`, les premiers matériaux et technologies émergents cristallisent organiquement à partir des années `2–3` (`6` technologies et `5` matériaux sur `25` ans).
3. **Pourquoi `monuments_count = 0` et `legacies_processed = 0` :** avec une cohorte initiale jeune-adulte (moyenne `38,04` ans et seulement `10` citoyens $\ge 60$ ans à `T = 0`), la première année s'écoule avec `0` décès et sans encore de jalons générationnels commémoratifs.
4. **Couplage résiduel au PRNG global dans `chronos.biome_weathers` :** un audit de reproduction isolée a révélé que, si l'impulsion démographique de `MultiscaleSimulationEngine` utilise sa propre instance isolée `random.Random(eff_seed)` (toujours identique au bit près), les tirages climatiques de `chronos.biome_weathers` lisent encore le générateur global `random` de Python. Encapsuler un `random.Random` dédié au sein de `ChronosWeather` représente une amélioration de déterminisme pur identifiée grâce à cette étude longitudinale.

---

## 5. Traçabilité Directe vers le Code Source et les Tests

- **Script expérimental `CS-02` :** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L670-L736) (`run_cs02_1_year`).
- **Moteur multi-échelles et accumulateur persistant :** [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L560-L705) (`_pending_annual_ticks`, `_annual_pulse_counter`, `advance_compressed`, `_run_annual_macro_pulse`).
- **Jeu de données empirique officiel (`CS-02_1_year`) :** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).
- **Tests automatisés multi-échelles et d'invariance temporelle :** [`tests/test_bloque4_multiscale_rules.py`](../../../../tests/test_bloque4_multiscale_rules.py) · [`tests/test_bloque16_pfc_100_closure.py`](../../../../tests/test_bloque16_pfc_100_closure.py).

---

## 6. Références Scientifiques

1. **Zeigler, B. P., Muzy, A., & Kofman, E. (2018).** *Theory of Modeling and Simulation: Discrete Event & Iterative System Computational Foundations* (3rd ed., cadre formel DEVS). Academic Press. [https://doi.org/10.1016/C2016-0-03987-6](https://doi.org/10.1016/C2016-0-03987-6)
2. **Weinan, E. (2011).** *Principles of Multiscale Modeling*. Cambridge University Press. [https://doi.org/10.1017/CBO9780511977329](https://doi.org/10.1017/CBO9780511977329)
3. **Fujimoto, R. M. (2000).** *Parallel and Distribution Simulation Systems* (Cohérence temporelle et synchronisation des horloges discrètes). Wiley-Interscience.
4. **Banks, J., Carson, J. S., Nelson, B. L., & Nicol, D. M. (2010).** *Discrete-Event System Simulation* (5th ed.). Pearson.
5. **Hairer, E., Lubich, C., & Wanner, G. (2006).** *Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations* (Conservation des invariants face à la variation du pas de temps). Springer. [https://doi.org/10.1007/3-540-30666-8](https://doi.org/10.1007/3-540-30666-8)
6. **Grimm, V., et al. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models: A Second Update*. JASSS, 23(2), 7. [https://doi.org/10.18564/jasss.4259](https://doi.org/10.18564/jasss.4259)
7. **Sargent, R. G. (2013).** *Verification and Validation of Simulation Models*. Journal of Simulation, 7(1), 12–24. [https://doi.org/10.1057/jos.2012.20](https://doi.org/10.1057/jos.2012.20)
8. **L'Ecuyer, P. (2012).** *Random Number Generation* (Isolement des flux PRNG pour la reproductibilité entre branches). Springer Handbook of Computational Statistics, 35–71. [https://doi.org/10.1007/978-3-642-21551-3_3](https://doi.org/10.1007/978-3-642-21551-3_3)
9. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up*. MIT Press. [https://doi.org/10.7551/mitpress/3374.001.0001](https://doi.org/10.7551/mitpress/3374.001.0001)
10. **Railsback, S. F., & Grimm, V. (2019).** *Agent-Based and Individual-Based Modeling: A Practical Introduction* (2nd ed.). Princeton University Press.
11. **Turchin, P. (2018).** *Historical Dynamics: Why States Rise and Fall*. Princeton University Press.
12. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (Distinction entre concomitance statistique et arête causale). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
13. **Law, A. M. (2015).** *Simulation Modeling and Analysis* (5th ed.). McGraw-Hill Education.
14. **Preston, S. H., Heuveline, P., & Guillot, M. (2001).** *Demography: Measuring and Modeling Population Processes* (Taux annuels de natalité, nuptialité et exposition). Blackwell.
15. **Wilensky, U., & Rand, W. (2015).** *An Introduction to Agent-Based Modeling*. MIT Press.
16. **Peng, R. D. (2011).** *Reproducible Research in Computational Science*. Science, 334(6060), 1226–1227. [https://doi.org/10.1126/science.1213847](https://doi.org/10.1126/science.1213847)

---

[⬅️ CS-01 : Horizon 90 Jours (V2 vs. V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🏠 Index Études Longitudinales](README.md) · [▶️ CS-03 : Horizon 25 Ans (1 Génération)](03_horizonte_25_anos_primera_generacion_y_herencia.md) · [📚 Index Série V2](../README.md) · [🏠 README Principal](../../../../README.fr.md)
