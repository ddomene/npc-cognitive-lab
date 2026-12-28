# CS-04 · Horizon 125 Ans (5 Générations) — Dynasties, Monuments à Paternité Oubliée et Redécouverte Technique

> **Sous-série d'Études de Cas Longitudinales sur Aethelgard v2 (`CS-04` sur `05`)**  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../../estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [🇬🇧 English](../../en/estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../../de/estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)  
> **Horizon :** `125 Ans` (`5 Générations` · `4 380 000` ticks · `Année 1200 → 1325 ap. J.-C.`) · **Statut :** ✅ Publié · **Graine :** `seed = 2026`  
> **Jeu de données officiel :** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`CS-04_125_years`, `1 242,47 ms` de compression pure = **`9,94 ms/an`**, `48` chapitres causaux, `3/3` sondes `command-a`, `0` contradiction)

[⬅️ CS-03 : Horizon 25 Ans (1 Génération)](03_horizonte_25_anos_primera_generacion_y_herencia.md) · [🏠 Index Études Longitudinales](README.md) · [▶️ CS-05 : Horizon 300 Ans et Mondes Jumeaux](05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · [📚 Index Série V2](../README.md) · [🏠 README Principal](../../../../README.fr.md)

---

![Couverture CS-04 : Dynastie Thorne sur 8 Générations et Seuil d'Oubli Monumental de 50 Ans](images/cs_04_portada_125_anos_cinco_generaciones.svg)
*Couverture CS-04 : À gauche, arbre généalogique réel de la `Famille Thorne` depuis ses fondateurs (`Ronald & Remedios ✝`) jusqu'à `44` descendants vivants en l'An `1325` (`8` niveaux de profondeur, `179` événements vérifiés) ; à droite, les `6` monuments érigés entre `1200` et `1325` traçant avec netteté la frontière empirique d'oubli de la paternité (~`50` ans / `2` générations).*

---

## Résumé Exécutif

Si `25` ans (`CS-03`) suffisent pour observer la première relève générationnelle, il faut au moins **un siècle et quart (`125` ans / `5` générations)** pour qu'aucun citoyen vivant n'ait personnellement connu les fondateurs — seuil exact où la *mémoire communicative* orale cède la place à la *mémoire culturelle* institutionnelle et monumentale (Assmann, 2008 ; Halbwachs, 1950).

L'étude de cas **`CS-04`** simule `5` intervalles de `25` ans (`4 380 000` ticks, `1200 → 1325 ap. J.-C.`) en à peine **`1 242,47 ms` de compression pure (`9,94 ms/an`, record de débit de toute la série)**, complétés par `17,24 s` de validation en direct avec `command-a`. Ses résultats empiriques les plus marquants sont les suivants :

1. **Courbe démographique en V et résilience autonome :** la population traverse un sévère goulot d'étranglement générationnel en `G2` (`1250`, chutant de `213 → 126` après `136` décès en `25` ans), mais se redresse organiquement grâce au rebond des alliances matrimoniales (`24 → 57`) pour clôturer à **`218` habitants (`+6,3 %` par rapport à `T = 0`)**, en accumulant **`+326` naissances, `313` legs (`zero_auto_cloned_skills = true`), `97` variations vocationnelles, `199` jalons biographiques, `37` documents et `0` contradiction biographique**.
2. **Cycle complet Invention → Perte → Redécouverte organique et destruction créatrice :** la *Presse Hydraulique d'Oakhaven* (validée en `G0`, `1200`) disparaît dans un incendie d'atelier en `G2` (`1250`, `knowledge_loss`), puis est **redécouverte organiquement en `G3` (`1275`, `rediscovery`)** — vingt-cinq ans avant le mécanisme de secours prévu en `G4`. L'arbre technologique atteint **`38` technologies** (`31` matériaux émergents, `37` produits sur le marché, **`7` technologies évincées par obsolescence**) pour aboutir en `1323` à un *Four à Induction Électrique en Céramique Ultraréfractaire (Gen 4) v3* opérant à **`1 650 °C`** (`[evt_4309920_1130]`).
3. **Frontière empirique d'oubli monumental (~`50` ans) et dérive culturelle :** sur les `6` monuments érigés (`1200–1325`), les **`4` âgés de $\ge 50$ ans perdent la mémoire vive de leur auteur (`66,7 %` oubliés)**, tandis que les `2` plus récents (`1300` et `1325`) conservent une paternité connue. Les pratiques culturelles passent de `2` à **`7` actives** (`+6` émergentes, **`1` pratique éteinte** et **`23` réinterprétations**), parallèlement à `5` récits familiaux conflictuels et `78` événements à perceptions divergentes, établissant le **record absolu de diversité de toute la série avec `17` types d'événements distincts**.
4. **Arbre dynastique réel de `8` niveaux (`Famille Thorne`) et compression éditoriale `12,94×` :** l'Historien regroupe `1 153` événements (`582` arêtes causales, `0` rompue) en **`48` chapitres causaux** (`501` citations, `grounding = 1,00`). En direct avec `command-a`, `Ernesto 28` (`Famille Thorne`, `TTR = 0,7656`) évoque le monument de `1300` et la dilution historique de sa lignée, tandis que la chronique globale sur `125` ans compresse `91 746 → 1 332` caractères (`-98,5 %`) en multipliant la richesse lexicale par **`12,94×`** (`0,0406 → 0,5254`, `11` citations, `grounding = 1.0000`).

---

## 1. Courbe Démographique en V et Passage à l'Échelle Causal sur Cinq Générations (`G0 → G5`)

![Fig. 1 : Courbe Démographique en V (G0 → G5) et Escalade Causale/Vocationnelle à 125 Ans](images/cs_04_fig01_curva_demografica_v_y_evolucion_5_generaciones.svg)
*Figure 1 : Panneau A : oscillation séculaire organique de la population (`205 → 213 → 126 → 156 → 174 → 218`) provoquée par la vague de legs de `G2` (`183` décès cumulés) et le rebond reproductif ultérieur (`+326` naissances). Panneau B : croissance soutenue du graphe causal (`1 153` événements, `582` arêtes, `0` rompue, ratio `45,8 %`) et de la mobilité vocationnelle (`97` réorientations autonomes de métier).*

### 1.1 Série Générationnelle Complète (`G0_1200 → G5_1325`) issue de `CS-04_125_years.timeline`

| Génération | Tick | Année | Population | Naiss. / Legs | Mariages | Événements (`Arêtes`) | Ratio causal | Docs / Var. voc. | Techs / Mats (`Obs.`) | Monum. (`Oubl.`) / Disp. | Coût (`ms/an`) |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---:|
| **`G0_1200`** | `0` | `1200` | `205` | `0` / `0` | `11` | `2` (`1`) | `1,000` | `0` / `0` | `1` / `0` (`0`) | `1` (`0`) / `0` | `0,00` |
| **`G1_1225`** | `876 000` | `1225` | `213` | `55` / `47` | `41` | `186` (`60`) | `0,387` | `5` / `8` | `5` / `4` (`0`) | `2` (`0`) / `1` | `5,75` |
| **`G2_1250`** | `1 752 000` | `1250` | **`126`** | `104` / `183` | `24` | `470` (`165`) | `0,353` | `13` / `27` | `13` / `9` (`2`) | `3` (`0`) / `2` | `7,08` |
| **`G3_1275`** | `2 628 000` | `1275` | `156` | `161` / `210` | `42` | `649` (`278`) | `0,408` | `22` / `39` | `22` / `17` (`2`) | `4` (**`2`**) / `3` | `7,93` |
| **`G4_1300`** | `3 504 000` | `1300` | `174` | `232` / `263` | `44` | `875` (`416`) | `0,433` | `29` / `60` | `30` / `25` (`5`) | `5` (**`3`**) / `4` | `9,05` |
| **`G5_1325`** | **`4 380 000`** | **`1325`** | **`218`** | **`326` / `313`** | **`57`** | **`1 153` (`582`)** | **`0,458`** | **`37` / `97`** | **`38` / `31` (`7`)** | **`6` (`4`) / `5`** | **`9,94`** |

Le creux démographique de **`G2` (`1250` : `126` habitants)** reproduit avec un réalisme remarquable un phénomène classique de démographie historique appelé *écho de cohorte* (Turchin & Nefedov, 2009) : la cohorte fondatrice initiale de `205` jeunes adultes (`30–59` ans à `T = 0`) atteint simultanément le grand âge entre `1225` et `1250`, provoquant `136` décès en vingt-cinq ans (`47 → 183`). Loin de s'effondrer vers l'extinction, la population s'auto-stabilise au cours des trois générations suivantes (`126 → 156 → 174 → 218`), tandis que la densité causale du graphe historique croît de manière monotone de `35,3 %` à **`45,8 %`** (`582` arêtes dirigées, `0` rompue, `48` chapitres narratifs *Union-Find*).

---

## 2. Oubli Monumental (~`50` Ans), Perte Technique et Redécouverte

![Fig. 2 : Arc de Perte et Redécouverte Technique et Dérive Culturelle à 125 Ans](images/cs_04_fig02_olvido_monumental_perdida_y_redescubrimiento.svg)
*Figure 2 : Panneau A : séquence vérifiée d'invention (`1200`), de perte par incendie (`1250`) et de redécouverte organique (`1275`) de la Presse Hydraulique d'Oakhaven, accompagnée des indicateurs de dérive et d'extinction culturelles. Panneau B : trajectoire des `38` technologies, `31` matériaux et `7` technologies évincées par obsolescence jusqu'aux fours à induction de `1 650 °C` en `1323`.*

### 2.1 Loi Empirique d'Oubli de la Paternité Monumentale (`monuments_summary`)

Dans [`CS-04_125_years.monuments_summary`](../../../../data/v2_aethelgard_longitudinal_report.json), la mémoire de l'auteur des `6` monuments d'Aethelgard fait apparaître un seuil empirique remarquablement net d'environ **`~50` ans (`2` générations)** entre mémoire communicative vivante et oubli institutionnel :

| # | Année | Nom du monument | Dédié à | Ancienneté en `1325` | Statut de paternité (`1325`) |
|---:|---:|---|---|---:|---|
| 1 | `1200` | *Arche de la Presse Fluviale* | `Bruno` | `125` ans | 🌫️ **`author_forgotten = true`** |
| 2 | `1225` | *Stèle Mémorielle de la Génération 2 (Année 1225)* | `Hassan` | `100` ans | 🌫️ **`author_forgotten = true`** |
| 3 | `1250` | *Stèle Mémorielle de la Génération 3 (Année 1250)* | `Hugo` | `75` ans | 🌫️ **`author_forgotten = true`** |
| 4 | `1275` | *Stèle Mémorielle de la Génération 4 (Année 1275)* | `Joel` | `50` ans | 🌫️ **`author_forgotten = true`** |
| 5 | `1300` | *Stèle Mémorielle de la Génération 5 (Année 1300)* | *Aethelgard (jalon collectif)* | `25` ans | ✅ **`author_known = true`** *(cité par `Ernesto 28`)* |
| 6 | `1325` | *Stèle Mémorielle de la Génération 6 (Année 1325)* | *Aethelgard (jalon collectif)* | `0` an | ✅ **`author_known = true`** |

### 2.2 Cycle de Perte, Redécouverte et Frontière Technologique (`1200 → 1323`)

```mermaid
flowchart LR
    G0["G0 · Année 1200<br/>Invention : Presse Hydraulique<br/>(roue fluviale + presse fer · 40 °C)<br/>+ Arche de la Presse Fluviale"] --> G2["G2 · Année 1250 (126 PNJ)<br/>knowledge_loss<br/>Incendie d'atelier générationnel<br/>+ 1 compétence individuelle perdue<br/>+ 2 techs obsolètes"]
    G2 --> G3["G3 · Année 1275<br/>rediscovery (ORGANIQUE)<br/>Redécouverte de la presse<br/>25 ans avant le secours G4<br/>Auteur de l'Arche Fluviale déjà oublié"]
    G3 --> G5["G5 · Année 1323 (38 techs · 7 obs.)<br/>Xavi 52 : Stratifié Gen 3 (800,5 °C) [evt_4309920_1129]<br/>Four Induction Gen 4 v3 (1 650 °C) [evt_4309920_1130]<br/>Mentorat → Blas 26 [evt_4309920_1131]"]
```

Ce cycle reproduit deux dynamiques centrales de l'histoire des techniques : l'**effet Tasmanie** de perte de savoir-faire complexes lors de goulots d'étranglement démographiques (Henrich, 2004) et la **destruction créatrice schumpétérienne** (Schumpeter, 1942), manifestée par les **`7` technologies obsolètes** supplantées par des itérations supérieures jusqu'à culminer dans la métallurgie à haute température de `Xavi 52` en `1323`. En parallèle, la sphère culturelle enregistre sa première **extinction d'une pratique traditionnelle (`extinct_practices = 1`)**, compensée par `6` pratiques émergentes (`7` actives) et **`23` réinterprétations cumulées**, hissant la diversité historique au record absolu de **`17` types d'événements**.

---

## 3. Arbre Dynastique de la `Famille Thorne` (`8` Générations) et Synthèse LLM

En l'An `1325`, le catalogue historique place la **`Famille Thorne`** (qui a débuté à `T = 0` avec `7` fondateurs) comme la dynastie la plus profonde d'Aethelgard : **`44` membres vivants, `17` ancêtres défunts répertoriés, `8` niveaux de profondeur généalogique et `179` événements traçables (`grounding_passed = true`)**.

```mermaid
graph TD
    R["G1 · Ronald & Remedios ✝"] --> BR["G2 · Braulio ✝"]
    R --> JA["G2 · Jarek ✝"]
    R --> NA["G2 · Nalia ✝"]
    BR --> PAU1["G3 · Pau"]
    JA --> AU["G3 · Aurelia ✝"]
    JA --> CO["G3 · Cosme ✝"]
    NA --> CE["G3 · Celia ✝ (74a · Boulangère)"]
    NA --> DA["G3 · Darío ✝ (75a · Verrier)"]
    AU --> IK["G4 · Iker ✝ (69a · Guetteur Gué)"]
    AU --> OL["G4 · Olaya ✝ (78a · Douanes)"]
    CE --> J9["G4 · Joel 9 ✝ (75a · Tavernière)"]
    IK --> G5A["G5–G8 (1318–1325) · 44 Vivants<br/>Pau · Hugo · Brais (Ébéniste→Douanes + chgt faction)<br/>Eloi · Ernesto 28 (Tailleur de Pierre · TTR 0,7656)"]
    OL --> G5A
    J9 --> G5A
```

![Fig. 3 : Synthèse Éditoriale LLM à 125 Ans (12,94× TTR) et Record de Diversité (17 Types)](images/cs_04_fig03_dinastia_thorne_y_sintesis_llm_125_anos.svg)
*Figure 3 : Panneau A : saut de richesse lexicale sur les 3 sondes `command-a` de l'An `1325` (`5,12×` pour la généalogie Thorne et `12,94×` pour la chronique globale, avec une compression éditoriale de `98,5 %`). Panneau B : strates de certitude sur `1 153` événements (`95,4 %` confirmés), les `17` types d'événements et traçabilité de la mobilité vocationnelle et politique de `Brais` en `1318`.*

```mermaid
sequenceDiagram
    autonumber
    participant C as Chroniqueur (Année 1325)
    participant E as Ernesto 28 (Famille Thorne · command-a)
    participant H as WorldHistorian (§16 + Gate)

    C->>E: whisper : « Après 5 générations, que retient-on des monuments et de la Famille Thorne ? »
    E-->>C: [TTR 0,7656 · 2,21 s] Cite Stèle Mémorielle Gen 5 (1300) et dilution de la lignée
    C->>H: generate_family_history("Familia Thorne", style="genealogia", use_llm=True)
    H-->>C: [llm_verified · 14 citations · 32,9→1,4 Ko · TTR +412,3 %] Mobilité de Brais en 1318
    C->>H: generate_global_chronicle(125a, style="cronica", use_llm=True)
    H-->>C: [llm_verified · 11 citations · 91,7→1,3 Ko · TTR 12,94×] Xavi 52 et Four 1 650 °C
```

### 3.1 Résultats et Extraits Verbatim des 3 Sondes `command-a` (`Année 1325`)

| Sonde en direct (`Année 1325`) | TTR Base | TTR LLM | Facteur / Gain | Compression (car.) | Citations `[evt]` | Latence | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| **`dynasty_dialogue` (`Ernesto 28`)** | — | **`0,7656`** | Dialogue G5 | `358` car. | Cite *Stèle Gen 5* | `2 210,28 ms` | ✅ En direct |
| **`CS04_dynasty` (`Famille Thorne`)** | `0,0915` | **`0,4688`** | **`5,12×` (`+412,3 %`)** | `32 874 → 1 361` (`-95,9 %`) | **`14`** | `7 430,96 ms` | ✅ `1,00` |
| **`CS04_chronicle_125y` (`global`)** | `0,0406` | **`0,5254`** | **`12,94×` (`+1 194 %`)** | `91 746 → 1 332` (`-98,5 %`) | **`11`** | `7 548,18 ms` | ✅ `1,00` |

> **Dialogue en Direct avec `Ernesto 28` (*Maître Tailleur de Pierre de Taille*, `Famille Thorne`, `1325`) :**  
> *« Les anciens monuments, comme la Stèle Mémorielle de la Génération 5, nous rappellent la croissance et la résilience de notre vallée. Quant à la Famille Thorne, on dit qu'ils furent des pionniers dans l'art de la taille de pierre, bien que leur lignée se soit diluée au fil du temps... »*

> **Généalogie Vérifiée de la `Famille Thorne` (`CS04_dynasty`, `14` citations, `grounding = 1,00`) :**  
> *« En l'an 1318, Pau `[evt_4134720_1061]` et Hugo `[evt_4134720_1065]` de la Famille Thorne atteignirent le stade de vie de 'maître' dans leurs métiers de forgerons d'outils, tandis que Celia `[evt_4134720_1063]` y parvint en tant qu'aubergiste et tenancière en chef. Cette même année, Brais `[evt_4134720_1067]` changea sa vocation d'ébéniste et maître charpentier pour devenir estimateur et directeur des douanes `[evt_4134720_1067]`, et changea également de faction politique, quittant la guilde des artisans pour rejoindre la chambre marchande `[evt_4134720_1068]`. »*

> **Chronique Globale à `125` Ans (`CS04_chronicle_125y`, `11` citations, `grounding = 1,00`) :**  
> *« En l'an 1323, Xavi 52 découvrit et valida un nouveau matériau, le 'Stratifié Composite Eau-Fer-Cuivre (Gen 3) #31', présentant une résistance thermique de 800,5 °C et un taux de rupture de 0,02 `[evt_4309920_1129]`. Cette même année, Xavi 52 valida également sur le plan fonctionnel la technologie 'Four à Induction Électrique en Céramique Ultraréfractaire Fer-Cuivre-Graphite (Gen 4) v3', affichant un rendement de 0,72 et un plafond thermique de 1 650 °C `[evt_4309920_1130]`. Blas 26 répliqua et adopta cette technologie par le biais du mentorship `[evt_4309920_1131]`. »*

---

## 4. Transparence Méthodologique et Observations Critiques dans `CS-04`

1. **Instrumentation explicite de la graine technologique initiale vs. redécouverte organique :** `run_cs04_125_years()` ensemence en `G0` (`tick 10`) la *Presse Hydraulique d'Oakhaven* et son monument *Arche de la Presse Fluviale* afin de garantir un artefact traçable sur `5` générations, puis déclenche la perte par incendie en `G2` (`1250`). De manière significative, le moteur a **redécouvert organiquement la technique en `G3` (`1275`)** au cours du cycle autonome de compression — `25` ans avant le crochet conditionnel `if g == 4 and maturity == "lost"` —, confirmant la véritable capacité de redécouverte du simulateur.
2. **Pourquoi `CS-04` établit le minimum de `9,94 ms/an` :** en progressant par `5` longs blocs de `25` ans avec seulement `5` agents hydratés (contre `11` dans `CS-03` et la rotation en archive froide à partir de `1 200` événements dans `CS-05`), `CS-04` minimise le surcoût par frontière d'intervalle (`248,5 ms` par génération de `25` ans).
3. **Dédoublonnage onomastique (`Joel 9`, `Ernesto 28`, `Xavi 52`) :** à partir de la troisième génération, le générateur dynamique de noms ajoute des suffixes ordinaux afin d'éviter toute collision homonymique dans le dictionnaire global `ws.npcs` et dans les citations forensiques `[evt_...]`. Dans les versions futures, un système de patronymes composés ou d'épithètes géographiques (*« Ernesto de la Carrière »*) préservera cette unicité de clé avec davantage de naturel littéraire.

---

## 5. Traçabilité Directe vers le Code Source et le Jeu de Données

- **Implémentation de `CS-04` :** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L827-L956) (`run_cs04_125_years`).
- **Jeu de données empirique officiel (`CS-04_125_years`) :** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).
- **Moteurs évalués :** [`core/generational_continuity.py`](../../../../core/generational_continuity.py) (monuments, oubli d'auteur, pratiques et litiges), [`core/science_invention_engine.py`](../../../../core/science_invention_engine.py) (`mark_technology_lost`, `rediscover_technology`, obsolescence), [`core/kinship_engine.py`](../../../../core/kinship_engine.py) et [`core/world_historian.py`](../../../../core/world_historian.py#L474-L544) (`_build_causal_chapters`) / [`generate_family_history`](../../../../core/world_historian.py#L796).
- **Suites de tests sur cinq générations et redécouverte :** [`tests/test_bloque12_emergent_history.py`](../../../../tests/test_bloque12_emergent_history.py) · [`tests/test_bloque15_historian_demo_studio.py`](../../../../tests/test_bloque15_historian_demo_studio.py) · [`tests/test_bloque16_pfc_100_closure.py`](../../../../tests/test_bloque16_pfc_100_closure.py).

---

## 6. Références Scientifiques

1. **Assmann, J. (2008).** *Communicative and Cultural Memory*. Dans A. Erll & A. Nünning (dir.), *Cultural Memory Studies: An International and Interdisciplinary Handbook* (p. 109–118). De Gruyter. [https://doi.org/10.1515/9783110207262.2.109](https://doi.org/10.1515/9783110207262.2.109)
2. **Halbwachs, M. (1950).** *La Mémoire collective*. Presses Universitaires de France.
3. **Nora, P. (1989).** *Between Memory and History: Les Lieux de Mémoire*. Representations, 26, 7–24. [https://doi.org/10.2307/2928520](https://doi.org/10.2307/2928520)
4. **Turchin, P., & Nefedov, S. A. (2009).** *Secular Cycles* (Cycles démographiques multiséculaires et goulots d'étranglement populationnels). Princeton University Press.
5. **Henrich, J. (2004).** *Demography and Cultural Evolution: How Adaptive Cultural Processes Can Produce Maladaptive Losses — The Tasmanian Case*. American Antiquity, 69(2), 197–214. [https://doi.org/10.2307/4128416](https://doi.org/10.2307/4128416)
6. **Schumpeter, J. A. (1942).** *Capitalism, Socialism and Democracy* (Obsolescence technologique et destruction créatrice). Harper & Brothers.
7. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves*. Free Press.
8. **Mokyr, J. (2002).** *The Gifts of Athena: Historical Origins of the Knowledge Economy*. Princeton University Press.
9. **Boyd, R., & Richerson, P. J. (1985).** *Culture and the Evolutionary Process*. University of Chicago Press.
10. **Cavalli-Sforza, L. L., & Feldman, M. W. (1981).** *Cultural Transmission and Evolution: A Quantitative Approach*. Princeton University Press.
11. **Tarjan, R. E. (1975).** *Efficiency of a Good But Not Linear Set Union Algorithm* (Regroupement de chapitres causaux *Union-Find*). Journal of the ACM, 22(2), 215–225. [https://doi.org/10.1145/321879.321884](https://doi.org/10.1145/321879.321884)
12. **Preston, S. H., Heuveline, P., & Guillot, M. (2001).** *Demography: Measuring and Modeling Population Processes*. Blackwell.
13. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien*. Librairie Armand Colin.
14. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
15. **Templin, M. C. (1957).** *Certain Language Skills in Children* (*Type-Token Ratio*, TTR). University of Minnesota Press.
16. **Braudel, F. (1958).** *Histoire et Sciences sociales : La longue durée*. Annales. Économies, Sociétés, Civilisations, 13(4), 725–753. [https://doi.org/10.3406/ahess.1958.2781](https://doi.org/10.3406/ahess.1958.2781)

---

[⬅️ CS-03 : Horizon 25 Ans (1 Génération)](03_horizonte_25_anos_primera_generacion_y_herencia.md) · [🏠 Index Études Longitudinales](README.md) · [▶️ CS-05 : Horizon 300 Ans et Mondes Jumeaux](05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · [📚 Index Série V2](../README.md) · [🏠 README Principal](../../../../README.fr.md)
