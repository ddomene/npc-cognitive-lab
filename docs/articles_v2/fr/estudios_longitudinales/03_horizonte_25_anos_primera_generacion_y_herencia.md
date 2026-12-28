# CS-03 · Horizon 25 Ans (1 Génération) — Héritage en 7 Couches, Science Organique et Relève Générationnelle

> **Sous-série d'Études de Cas Longitudinales sur Aethelgard v2 (`CS-03` sur `05`)**  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../../estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) · [🇬🇧 English](../../en/estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../../de/estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md)  
> **Horizon :** `25 Ans` (`1 Génération` · `876 000` ticks · `Année 1200 → 1225 ap. J.-C.`) · **Statut :** ✅ Publié · **Graine :** `seed = 2026`  
> **Jeu de données officiel :** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`CS-03_25_years`, `815,67 ms` de compression pure + `4/4` sondes `command-a` en direct · `grounding_score = 1.0000`)

[⬅️ CS-02 : Horizon 1 An et Invariance](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [🏠 Index Études Longitudinales](README.md) · [▶️ CS-04 : Horizon 125 Ans (5 Générations)](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [📚 Index Série V2](../README.md) · [🏠 README Principal](../../../../README.fr.md)

---

![Couverture CS-03 : Relève Générationnelle sur 25 Ans — Cohorte G1 Bruno à Cohorte G2 Aarón](images/cs_03_portada_25_anos_primera_generacion.svg)
*Couverture CS-03 : Relève complète de la première génération d'Aethelgard (`1200 → 1225 ap. J.-C.`). De la cohorte fondatrice (illustrée par `Bruno ✝`, décédé à `73` ans en laissant un legs vérifié) à l'émergence de la génération `G2` (illustrée par `Aarón`, né en `1201`, connaissant une variation vocationnelle en `1219` et atteignant un TTR de `0,9024` en dialogue direct), reliées par `47` legs sans clonage de compétences, `6` technologies diffusées (`v1 → v2`) et `173` événements vérifiables.*

---

## Résumé Exécutif

Un quart de siècle (`25` ans = `876 000` ticks) marque, en démographie historique, le seuil minimal à partir duquel une société artificielle cesse d'être une population statique pour devenir une **civilisation dotée d'une relève générationnelle réelle** (Preston et al., 2001 ; Cavalli-Sforza & Feldman, 1981). Une fois l'invariance temporelle validée dans `CS-02`, l'étude de cas **`CS-03`** exécute `5` intervalles quinquennaux entièrement organiques (`1200 → 1225`, sans aucun événement forcé) en **`815,67 ms` de compression pure (`32,63 ms/an`)**, couronnés par **`4` sondes en direct avec `command-a`** (`19,09 s`, `75,5 tok/s`, `0` *fallbacks*).

Les résultats empiriques de `CS-03_25_years` confirment cinq phénomènes émergents impossibles à observer sur l'horizon de 90 jours de la Série V1 :

1. **Onde démographique de cohorte et `47` legs en 7 couches sans clonage :** la population passe de `205` habitants à un **pic de `221` habitants en l'An `1215`** (portée par `11 → 35` mariages et `+27` naissances) avant de traverser la première vague naturelle de mortalité fondatrice (`11 → 47` décès entre `1215` et `1225`), pour clôturer à **`193` citoyens vivants (`+35` naissances dynamiques)**. L'ensemble des `47` legs respecte **`zero_auto_cloned_skills = true`**, produit `6` documents écrits, `28` jalons biographiques, `4` variations vocationnelles autonomes et **`0` contradiction biographique**.
2. **Essor scientifique organique avec itération `v1 → v2` et `100 %` d'adoption sur le marché :** à la différence de l'An 1 (`CS-02`, `0` technologie), **`6` technologies diffusées** émergent organiquement entre `1203` et `1221` (dont deux déjà raffinées en **`v2`** par une seconde vague d'inventeurs) ainsi que **`5` matériaux émergents**, **`6/6`** devenant des produits actifs sur `CityResourceMarket`.
3. **Éclosion de la densité causale, culturelle et multi-sociétés :** le graphe historique atteint **`173` événements**, **`60` arêtes causales dirigées (`0` rompue, `causal_linked_ratio = 0,4104`)**, **`15` types d'événements (`3,75×` par rapport à `CS-02`)**, **`18` sources hétérogènes**, `12` événements assortis de perceptions divergentes, `4` pratiques culturelles actives (`+2` émergentes et `3` réinterprétations), `1` monument, `1` récit familial contesté et le premier **décalage asynchrone multi-sociétés (`multi_society_era_lag = true`) accompagné de `1` technologie hybride**.
4. **Record de richesse lexicale en dialogue générationnel direct (`TTR = 0,9024`) :** interrogé en direct en l'An `1225`, le descendant `G2` **`Aarón`** (`24` ans, `Gremio Costurero` / *Guilde des Couturiers*) obtient le TTR conversationnel le plus élevé de tout le benchmark V2, reliant spontanément le métier familial hérité de ses parents au nouvel *Alliage Eau-Fer* inventé en `1215` (`tech_525600_0004`).
5. **Traçabilité forensique des vivants et des défunts sous neutralité causale §16.3 :** les `3` chroniques en direct de `command-a` (biographie du fondateur défunt `Bruno ✝`, biographie du descendant `Aarón` et chronique globale sur `25` ans) franchissent à **`100 %`** le *Fact-Checking Gate* (`grounding_score = 1.0000`, `28` citations `[evt_...]`, compression éditoriale de `95,1 %` sur la chronique globale avec un bond de TTR de **`+290,9 %`**) tout en respectant explicitement la distinction entre paternité causale et simple témoin oculaire.

---

## 1. Dynamique Démographique Quinquennale et Relève en 7 Couches (`1200 → 1225`)

![Fig. 1 : Dynamique Démographique Quinquennale et Accumulation Causale dans CS-03 (1200 → 1225)](images/cs_03_fig01_dinamica_demografica_y_legados_y0_y25.svg)
*Figure 1 : Panneau A : courbe démographique présentant un pic organique en `1215` (`221` habitants), suivi de la première vague de mortalité de la cohorte fondatrice (`47` legs) et de la relève par `+35` naissances dynamiques. Panneau B : expansion du graphe causal (`0 → 173` événements, `0 → 60` arêtes, ratio causal `41,0 %`, `0` rompue) et métriques de continuité générationnelle.*

### 1.1 Série Quinquennale Complète (`Y0_1200 → Y25_1225`) issue de `CS-03_25_years.timeline`

| Jalon | Tick | Année | Population | Naiss. / Décès | Mariages | Événements (`Arêtes`) | Ratio causal | Legs / Docs / Var. voc. | Techs / Mats / Mkt | Pratiques (`Réint.`) | Coût (`ms/an`) |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---:|
| **`Y0_1200`** | `0` | `1200` | `205` | `0` / `0` | `11` | `0` (`0`) | `0,000` | `0` / `0` / `0` | `0` / `0` / `0` | `2` (`0`) | `0,00` |
| **`Y5_1205`** | `175 200` | `1205` | `212` | `8` / `1` | `20` | `23` (`5`) | `0,261` | `1` / `1` / `0` | `1` / `1` / `1` | `3` (`0`) | `27,52` |
| **`Y10_1210`** | `350 400` | `1210` | `215` | `14` / `4` | `30` | `47` (`8`) | `0,255` | `4` / `3` / `0` | `3` / `2` / `3` | `3` (`0`) | `30,18` |
| **`Y15_1215`** | `525 600` | `1215` | **`221`** | `27` / `11` | `35` | `77` (`16`) | `0,260` | `11` / `4` / `0` | `4` / `3` / `4` | `3` (`0`) | `32,02` |
| **`Y20_1220`** | `700 800` | `1220` | `213` | `34` / `26` | **`36`** | `123` (`33`) | `0,366` | `26` / `5` / **`1`** | `5` / `4` / `5` | `3` (`0`) | `32,85` |
| **`Y25_1225`** | **`876 000`** | **`1225`** | **`193`** | **`35` / `47`** | **`35`** | **`173` (`60`)** | **`0,410`** | **`47` / `6` / `4`** | **`6` / `5` / `6`** | **`4` (`3`)** | **`32,63`** |

Observons comment l'architecture d'**héritage en 7 couches sans clonage automatique** (`core/generational_continuity.py`) empêche tout transfert magique de savoir-faire procéduraux lors des `47` décès survenus au cours de la période :

```mermaid
flowchart TD
    D["Décès naturel d'un fondateur G1<br/>(47 événements death_legacy · ex. Bruno à 73 ans)"] --> L1["1. Couche Matérielle/Économique<br/>Biens répartis selon inheritance_regime"]
    D --> L2["2. Couche Documentaire<br/>Traités et registres (6 documents archivés)"]
    D --> L3["3. Couche Familiale et Sociale<br/>Lignée, tutelle et réseau de parenté"]
    D --> L4["4. Couche Réputationnelle<br/>Mémoire régionale du patronyme"]
    D --> L5["5. Couche Culturelle/Symbolique<br/>Pratiques et récits familiaux"]
    D --> L6["6. Couche Institutionnelle<br/>Appartenance aux guildes/écoles"]
    D --> L7["7. Couche Scientifique/Technique<br/>CLONAGE de SkillLibrary INTERDIT<br/>(zero_auto_cloned_skills = true ✔)"]
    L7 --> M["Transmission uniquement par<br/>mentorship explicite du vivant ou<br/>étude ultérieure de documents"]
```

Cette contrainte entraîne une conséquence biographique remarquable : ne recevant aucun clone automatique des compétences de leurs parents, les jeunes `G2` répondent à la demande réelle du marché du travail de la vallée par **`4` variations vocationnelles autonomes** entre `1219` et `1225` (à l'instar d'`Aarón`, qui passe de *Forgeron d'Outils* à *Estimateur et Directeur des Douanes*), tandis que la technique véritable ne survit que si elle a été transmise par mentorat (`mentorship`) ou consignée dans l'un des `6` documents conservés.

---

## 2. Essor Scientifique Organique (`v1 → v2`), Marché et Culture

Dans `CS-02`, nous avons vérifié que la première année organique s'achevait sur `0` technologie en raison de l'étalonnage pluriannuel. En élargissant la fenêtre à `25` ans, le moteur de science autonome déploie l'ensemble de son cycle de découverte, d'invention composable, de diffusion par mentorat et de **raffinement itératif de seconde génération (`v1 → v2`)** (Arthur, 2009 ; Rogers, 2003) :

![Fig. 2 : Catalogue des 6 Technologies Émergentes (v1 → v2), Diversité Épistémique et Culture à Y25](images/cs_03_fig02_ciencia_organica_v1_v2_y_evolucion_cultural.svg)
*Figure 2 : Panneau A : les `6` technologies diffusées et adoptées sur `CityResourceMarket` entre `1203` et `1221`, mettant en évidence en bleu les deux itérations améliorées `v2`. Panneau B : strates de certitude épistémique (`94,8 %` confirmés), expansion des pratiques culturelles (`2 → 4`, `3` réinterprétations) et premier décalage multi-sociétés avec technologie hybride.*

### 2.1 Catalogue Complet des 6 Technologies Émergentes de `CS-03`

| `tech_id` | Année approx. | Nom de la technologie émergente | Version | Maturité | Inventeur | Adoptants | Adoption sur le marché |
|---|---:|---|---:|---|---|---:|---|
| `tech_105120_0001` | `1203` | *Presse à Levier et Vis en Composite Bois-Fer* | `v1` | `diffused` | `Elena` | `2` (incl. `Bruno`) | ✅ Produit actif |
| `tech_210240_0002` | `1206` | *Procédé de Tissage Filé Mécanique* | `v1` | `diffused` | `Tariq` | `2` (incl. `Bruno`) | ✅ Produit actif |
| `tech_315360_0003` | `1209` | *Chambre de Four en Argile au Graphite Technique* | `v1` | `diffused` | `Herminio` | `2` | ✅ Produit actif |
| **`tech_525600_0004`** | `1215` | *Chambre de Four en Argile en Alliage Eau-Fer **v2*** | **`v2`** | `diffused` | `Teodosio` | `2` | ✅ Produit actif |
| **`tech_630720_0005`** | `1218` | *Procédé de Tissage Filé Mécanique **v2*** | **`v2`** | `diffused` | `Guillermo` | `2` | ✅ Produit actif |
| `tech_735840_0006` | `1221` | *Roue Hydraulique à Aubes en Graphite Technique* | `v1` | `diffused` | `Einar` | `2` | ✅ Produit actif |

```mermaid
graph LR
    T1["1203 · Elena<br/>Presse Bois-Fer v1"] -->|"mentorship [evt_105120_0011]"| B["Bruno (adoptant)"]
    T2["1206 · Tariq<br/>Tissage Filé Mécanique v1"] -->|"évolution 12 ans"| T5["1218 · Guillermo<br/>Tissage Filé Mécanique v2"]
    T3["1209 · Herminio<br/>Four Argile Graphite v1"] -->|"nouvel alliage Eau-Fer"| T4["1215 · Teodosio<br/>Four Argile Eau-Fer v2"]
    T4 -->|"mémoire vive en 1225"| AA["Aarón (G2) cite Eau-Fer<br/>en dialogue TTR 0,9024"]
    MS["1205 · [evt_175200_0021]<br/>Rencontre Confédération–Ligue"] --> HYB["1 Technologie Hybride +<br/>multi_society_era_lag = true"]
```

En parallèle, la densité épistémique et culturelle du monde connaît un saut qualitatif radical par rapport à l'An 1 :

- **Diversité historique `3,75×` supérieure :** de `4` types d'événements (`CS-02`) à **`15` types distincts** (`biographical_milestone`, `birth`, `cultural_shift`, `death_legacy`, `demographic_shift`, `discovery`, `family_narrative`, `generational_variation`, `innovation`, `invention`, `knowledge_transmission`, `marriage`, `monument`, `rule_extension`, `society_divergence`), étayés par **`18` sources hétérogènes** et `67` événements multi-ticks.
- **Gradation épistémique et perceptions sociales :** sur les `173` événements, `164` (`94,8 %`) relèvent de `hecho_confirmado` (*fait confirmé*), `8` (`4,6 %`) de `testimonio` (*témoignage*) et `1` (`0,6 %`) de `rumor_o_indicio` (*rumeur ou indice*), avec **`12` événements accompagnés de perceptions sociales divergentes** strictement séparées de la vérité du simulateur.
- **Évolution culturelle et voisinage multi-sociétés :** les pratiques culturelles actives passent de `2` à **`4`** (`+2` émergentes et **`3` réinterprétations** générationnelles de sens), **`1` monument** et **`1` récit familial contesté** émergent organiquement, et les échanges avec les sociétés voisines (tels que la *Rencontre des Savoirs Confédération–Ligue* de `1205`, `[evt_175200_0021]`) déclenchent le premier **décalage d'époque inter-civilisationnel (`multi_society_era_lag = true`)** ainsi que **`1` technologie hybride**.

---

## 3. Portraits Forensiques Croisés et Dialogue Générationnel en Direct (`Année 1225`)

À l'issue de l'An `1225`, le protocole `CS-03` connecte le modèle primaire **`command-a`** (`4/4` appels réussis, `0` *fallback*, `1 302` jetons, `75,5 tok/s`) afin de mettre à l'épreuve la cohérence entre la simulation générationnelle et le langage naturel sur quatre fronts simultanés :

![Fig. 3 : Évaluation en Direct en l'An 1225 (command-a) — Biographies G1/G2, Chronique 25 ans et Dialogue d'Aarón](images/cs_03_fig03_biografias_y_dialogo_generacional_command_a.svg)
*Figure 3 : Panneau A : bond de richesse lexicale (TTR) sur les quatre sondes en direct de `1225`, mené par le record conversationnel d'`Aarón` (`0,9024`) et le saut de `+290,9 %` de la chronique globale sur 25 ans (`32,6 Ko → 1,6 Ko`). Panneau B : contraste biographique forensique entre le fondateur défunt `Bruno ✝` et le descendant `G2` `Aarón`.*

```mermaid
sequenceDiagram
    autonumber
    participant C as Chroniqueur (Année 1225)
    participant AA as Aarón (G2 · 24 ans · command-a)
    participant H as WorldHistorian (§16 + Gate)

    C->>AA: whisper : « 25 ans après 1200, qu'as-tu hérité et qu'est-ce qui a changé ? »
    AA-->>C: [FACS · TTR 0,9024 · 3,30 s] Cite Guilde des Couturiers + Alliage Eau-Fer (1215)
    C->>H: generate_biography("Bruno", use_llm=True)
    H-->>C: [llm_verified · 6 citations · TTR +99,9 %] Adoptions 1203/1206 + prudence causale 1205
    C->>H: generate_biography("Aarón", use_llm=True)
    H-->>C: [llm_verified · 4 citations · §16.3 OK] Changement vocationnel 1219 + 2 décès observés
    C->>H: generate_global_chronicle(25a, use_llm=True)
    H-->>C: [llm_verified · 18 citations · -95,1 % car. · TTR +290,9 %] grounding = 1.0000
```

| Sonde en direct (`Année 1225` · `command-a`) | Niveau / Type | TTR Base | TTR LLM | Gain | Longueur | Citations `[evt]` | Latence | Gate |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **`generational_dialogue` (`Aarón`)** | `whisper` G2 | — | **`0,9024`** | **Record V2** | `248` car. | — *(FACS ✔)* | `3 296,86 ms` | ✅ En direct |
| **`CS03_bio_deceased` (`Bruno ✝`)** | `biography` | `0,2809` | **`0,5615`** | **`+99,9 %`** | `4 041 → 1 274` | `6` | `5 180,37 ms` | ✅ `1,00` |
| **`CS03_bio_descendant` (`Aarón`)** | `biography` | `0,5891` | **`0,6569`** | **`+11,5 %`** | `1 101 → 702` | `4` | `3 307,28 ms` | ✅ `1,00` |
| **`CS03_chronicle_25y` (`global`)** | `global` | `0,1564` | **`0,6114`** | **`+290,9 %`** | `32 645 → 1 606` | **`18`** | `7 275,43 ms` | ✅ `1,00` |

### 3.1 Extraits Réels Verbatim de l'An `1225` *(Traduits de la Sortie du Simulateur)*

> **Dialogue Générationnel en Direct avec `Aarón` (`24` ans, *Estimateur et Directeur des Douanes*, TTR `0,9024`) :**  
> *(Aarón s'adosse à sa chaise, croisant calmement les doigts)*  
> *« De ma famille, j'ai hérité la trempe pour coudre des toiles capables de résister à n'importe quelle tempête, et dans mon métier, nous apprécions désormais davantage les nouveaux alliages comme l'Eau-Fer pour renforcer les coutures. Les temps changent, mais le point ferme reste la clé. »*

> **Biographie Vérifiée du Fondateur Défunt `Bruno ✝` (`6` citations, `grounding = 1,00`) :**  
> *« En l'an 1203, Bruno répliqua et adopta la "Presse à Levier et Vis en Composite Bois-Fer" par le biais du mentorship, contribuant ainsi à sa diffusion `[evt_105120_0011]`. Deux ans plus tard, en 1205, vit le jour la "Rencontre des Savoirs Confédération–Ligue", un échange culturel entre la Confédération Minière des Hauts Sommets et la Ligue Agraire de la Vallée Fluviale, bien que sa participation directe ne soit pas précisée `[evt_175200_0021]`. En 1206, Bruno poursuivit son œuvre en adoptant le "Procédé de Tissage Filé Mécanique" par mentorship... »*

> **Biographie Vérifiée du Descendant `Aarón` — Neutralité Causale §16.3 (`4` citations, `grounding = 1,00`) :**  
> *« Aarón, né en l'an 1201 `[evt_035040_0003]`, était le descendant de Clotilde et Kaelen, membres de la Guilde des Couturiers. Durant sa jeunesse, il se consacra à la forge, plus précisément en tant que Forgeron d'Outils. Toutefois, en l'an 1219, Aarón changea de vocation pour devenir Estimateur et Directeur des Douanes `[evt_665760_0112]`, une réorientation influencée par la demande générationnelle de main-d'œuvre. Au cours de sa vie, il fut témoin du décès de Serafín en 1211 `[evt_385440_0050]` et de Casiano en 1217 `[evt_595680_0095]`, tous deux morts de vieillesse et sans héritiers principaux. Ces événements n'eurent aucun impact direct sur la trajectoire d'Aarón... »*

---

## 4. Audit Honnête de Deux Observations Empiriques dans `CS-03`

1. **Champ `Oficio: No registrado` (*Métier : Non enregistré*) dans l'en-tête déterministe post-mortem de `Bruno ✝` :** lors du transfert d'un personnage de `ws.npcs` vers `kinship.deceased_npcs`, l'en-tête déterministe de `generate_biography` a affiché `Oficio: No registrado | Edad: 73 | Familia: Familia Miller` (*Métier : Non enregistré | Âge : 73 | Famille : Famille Miller*), bien que le legs (`has_legacy = true`) et l'ensemble des `7` événements historiques de `Bruno` aient été préservés intacts avec `0` contradiction. Persister explicitement le dernier `role` dans l'enregistrement `deceased_npcs` supprimera cette légère lacune cosmétique.
2. **Rythme de transformation institutionnelle (`evolved_schools_count = 1` en `Y25`) :** au cours de la première génération, la société conserve ses `4` institutions d'origine (`1` école, `0` dissolution) tout en concentrant son évolution sur les pratiques culturelles (`2 → 4`, `3` réinterprétations) et l'adoption technologique (`6` inventions). Les transformations institutionnelles profondes, l'oubli de la paternité monumentale et la redécouverte technique émergent à l'échelle plurigénérationnelle — précisément l'objet de **`CS-04` (`125 ans` / `5` générations)**.

---

## 5. Traçabilité Directe vers le Code Source et le Jeu de Données

- **Implémentation de `CS-03` :** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L739-L825) (`run_cs03_25_years`).
- **Moteurs évalués dans `CS-03` :** [`core/generational_continuity.py`](../../../../core/generational_continuity.py) (héritage en 7 couches sans clonage), [`core/kinship_engine.py`](../../../../core/kinship_engine.py), [`core/science_invention_engine.py`](../../../../core/science_invention_engine.py), [`core/multi_society_engine.py`](../../../../core/multi_society_engine.py), [`core/world_historian.py`](../../../../core/world_historian.py).
- **Jeu de données empirique officiel (`CS-03_25_years`) :** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).
- **Suites de tests de continuité générationnelle et de science organique :** [`tests/test_bloque2_history_continuity.py`](../../../../tests/test_bloque2_history_continuity.py) · [`tests/test_bloque3_science_invention.py`](../../../../tests/test_bloque3_science_invention.py) · [`tests/test_bloque6_sustainable_civilization.py`](../../../../tests/test_bloque6_sustainable_civilization.py).

---

## 6. Références Scientifiques

1. **Cavalli-Sforza, L. L., & Feldman, M. W. (1981).** *Cultural Transmission and Evolution: A Quantitative Approach* (Transmission verticale, oblique et horizontale entre générations). Princeton University Press.
2. **Boyd, R., & Richerson, P. J. (1985).** *Culture and the Evolutionary Process*. University of Chicago Press.
3. **Henrich, J. (2015).** *The Secret of Our Success: How Culture Is Driving Human Evolution, Domesticating Our Species, and Making Us Smarter* (Apprentissage social, mentorat et perte/conservation technique). Princeton University Press.
4. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5e éd.). Free Press.
5. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves* (Invention combinatoire et itération technologique `v1 → v2`). Free Press.
6. **North, D. C. (1990).** *Institutions, Institutional Change and Economic Performance*. Cambridge University Press. [https://doi.org/10.1017/CBO9780511808678](https://doi.org/10.1017/CBO9780511808678)
7. **Preston, S. H., Heuveline, P., & Guillot, M. (2001).** *Demography: Measuring and Modeling Population Processes* (Effets de cohorte, relève générationnelle et mortalité). Blackwell.
8. **Mokyr, J. (2002).** *The Gifts of Athena: Historical Origins of the Knowledge Economy* (Connaissance propositionnelle vs. connaissance prescriptive/documentaire). Princeton University Press.
9. **Mesoudi, A. (2011).** *Cultural Evolution: How Darwinian Theory Can Explain Human Culture and Synthesize the Social Sciences*. University of Chicago Press.
10. **Halbwachs, M. (1950).** *La Mémoire collective*. Presses Universitaires de France.
11. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien*. Librairie Armand Colin.
12. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2e éd.). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
13. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
14. **Park, J. S., et al. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. UIST 2023. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
15. **Templin, M. C. (1957).** *Certain Language Skills in Children* (*Type-Token Ratio*, TTR). University of Minnesota Press.
16. **Turchin, P. (2018).** *Historical Dynamics: Why States Rise and Fall*. Princeton University Press.

---

[⬅️ CS-02 : Horizon 1 An et Invariance](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [🏠 Index Études Longitudinales](README.md) · [▶️ CS-04 : Horizon 125 Ans (5 Générations)](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [📚 Index Série V2](../README.md) · [🏠 README Principal](../../../../README.fr.md)
