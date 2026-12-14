# V2-05 · L'Historien du Monde (§16) : Chroniques Forensiques, Fact-Checking Gate Anti-Hallucination et Studio Interactif

> **Série Scientifique NPC Cognitive Lab V2 — Partie I (Architecture et Fondements)**  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🇬🇧 English](../en/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../de/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)  
> **Document :** `V2-05` · **Statut :** ✅ Publié · **Moteur évalué :** `NPC Cognitive Lab v2` (branche `v2`, `182/182` tests au vert)  
> **Jeu de données empirique :** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`14/14` chroniques LLM en direct vérifiées avec `command-a` · `grounding_score = 1.0000` · `0` hallucination non bloquée)

[⬅️ V2-04 : Simulation Multi-Échelles, Transitions et Multi-Sociétés](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🏠 Index Série V2](README.md) · [▶️ V2-06 : Évaluation PFC §18, Ingénierie et Sécurité](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [📚 README Principal](../../../README.fr.md)

---

![Couverture V2-05 : L'Historien du Monde et la Porte Mathématique Anti-Hallucination](../images/v2_05_portada_historiador_forense.jpg)
*Illustration éditoriale V2-05 : Observatoire historiographique en mode lecture seule. À gauche, tablettes, annales et registres objectifs du simulateur projettent un graphe causal orienté d'événements vérifiables ; au centre, la porte mathématique de vérification (`Fact-Checking Gate`) bloque et dévie les filaments d'hallucination et d'anachronisme, ne laissant passer que des faisceaux traçables vers des chroniques multiformats.*

---

## Résumé Exécutif

Dans les simulations multi-agents dotées d'une mémoire historique prolongée, le passage du simple *stockage d'événements* à l'*explication rigoureuse de l'histoire d'une société* échoue presque toujours pour la même faiblesse structurelle : déléguer la narration à un grand modèle de langage (LLM) sans vérification formelle. Faute de barrière déterministe, les narrateurs génératifs introduisent des anachronismes, confondent présence physique et responsabilité causale, contaminent les faits objectifs par des rumeurs factionnelles et figent la boucle de simulation pendant de longues secondes d'inférence réseau.

Cet article présente l'architecture, les invariants mathématiques et la validation empirique en direct de l'**Historien du Monde (`WorldHistorian`, PFC §16)** implémenté dans [`core/world_historian.py`](../../../core/world_historian.py) (`1 205` lignes), accompagné de son exportateur éditorial ([`core/historian_exporter.py`](../../../core/historian_exporter.py)), de son pipeline HTTP *lock-free* en deux phases ([`core/api_routes.py`](../../../core/api_routes.py)) et de son Studio Forensique Interactif ([`web/historian_studio.js`](../../../web/historian_studio.js)).

Les résultats empiriques du benchmark longitudinal d'Aethelgard (`90 jours` → `300 ans`, avec inférence duale en direct sur `command-a` via FreeLLMAPI) démontrent quatre garanties fondamentales :

1. **Taux d'acceptation vérifié de `100 %` (`14/14` chroniques en direct) :** les `14` chroniques rédigées par `command-a` sur `4` horizons temporels (`CS-01`, `CS-03`, `CS-04`, `CS-05`) ont franchi le *Fact-Checking Gate* avec **`grounding_score = 1.0000`**, **`166` citations traçables `[evt_...]`** (`moyenne = 11,86` citations/chronique) et **`0` hallucination non bloquée**.
2. **Bond massif de richesse lexicale sans sacrifier la traçabilité :** le *Type-Token Ratio* (TTR) moyen passe de `0,2224` (gabarit déterministe) à `0,5815` (`+161,5 %`). Sur les `6` styles éditoriaux de `CS-01`, le TTR progresse de `+88,0 %` (`0,3068 → 0,5768`) ; à l'échelle de `300` ans (`CS-05`), où les annales déterministes s'effondrent à un TTR de `0,0374` (`97,6 KB`), la synthèse vérifiée maintient un TTR de **`0,6223`** (soit **`16,64×`** plus riche et **`98,5 %`** plus compacte).
3. **Blocage adversarial déterministe et continuité sur l'archive froide :** l'injection contrôlée d'un identifiant inexistant (`evt_999999_9999`) et d'une année anachronique (`2999`) est interceptée à `100 %`, écartant intégralement le brouillon et renvoyant la chronique déterministe avec `engine_mode = "llm_fallback_deterministic"`. À `300` ans (`CS-05`), `reconstruct_event_dossier("evt_035040_0001")` reconstruit des dossiers complets couvrant **`1 900` événements archivés à froid** aux côtés des `1 200` actifs (`3 100` au total, `1 649` arêtes causales, **`0` arête brisée**).
4. **Concurrence sans verrouillage et durcissement de sécurité :** la rédaction LLM (`3,31–12,89 s` par chronique) s'exécute intégralement hors de `ws.state_lock` (`polish_chronicle_unlocked`, Bloc 18 H4), tandis que le Studio Web et l'exportateur HTML5 (`3 753` octets pour `evt_001440_0003`) protègent toute sortie contre les vulnérabilités DOM-XSS (`CWE-79`).

---

## 1. Le Problème Épistémique de l'Historiographie Synthétique

L'historiographie académique moderne — depuis la méthode critico-documentaire de Leopold von Ranke (1824) jusqu'à la critique des sources et de la causalité de Marc Bloch (1949) et d'Edward H. Carr (1961) — repose sur une distinction intangible : **une assertion historique n'est légitime que si elle renvoie à une source vérifiable, distingue le fait du témoignage intéressé et sépare la simple coïncidence spatiale de la causalité effective**.

Lorsqu'on tente de concevoir un « chroniqueur automatique » au sein d'un environnement multi-agents piloté par des LLM (dans la lignée des mondes génératifs inaugurés par Park et al., 2023), cinq pathologies bien documentées dans la littérature sur l'hallucination et l'attribution émergent systématiquement (Ji et al., 2023 ; Gao et al., 2023) :

| Pathologie des narrateurs LLM naïfs | Symptôme typique en simulation | Garantie architecturale dans `NPC Cognitive Lab v2` |
|---|---|---|
| **1. Contamination d'état (*lore drift*)** | Le narrateur altère les souvenirs des PNJ ou crée des entités inexistantes en rédigeant un résumé | `WorldHistorian` est strictement un **observateur en lecture seule** (`read_only_observer = True`) ; il n'écrit jamais dans `WorldHistoryEngine`, `GenerationalContinuityEngine` ni `npcs` |
| **2. Hallucination de citations et de dates** | Le LLM invente des batailles, des années futures (`2999`) ou des liens causaux plausibles mais faux | **Fact-Checking Gate mathématique** (`audit_chronicle_grounding`) : impose les regex `[evt_...] ∈ Historique`, années ∈ années enregistrées et `≥ 1` citation ; en cas d'échec, rejette et renvoie la base déterministe |
| **3. Confusion entre présence et causalité** | Un PNJ simplement présent comme témoin apparaît comme coupable ou instigateur de l'événement | Séparation formelle §16.3 (`_classify_participant_roles`) : partitionne `actors`, `affected`, `witnesses` et émet `causal_caution_note` |
| **4. Fusion de la vérité et de la propagande** | Une rumeur malveillante d'une faction écrase ce qui s'est réellement produit dans le simulateur | Quarantaine structurelle §10.4 : `truth_vs_perceptions` sépare `objective_fact` des `divergent_versions` (`rumor`, `propaganda`, `legend`) |
| **5. Gel du serveur sous inférence** | Appeler un LLM (`5–13 s`) tout en détenant le verrou global paralyse les *ticks* du monde | **Pipeline *lock-free* en 2 phases (Bloc 18 H4) :** Phase 1 compile un instantané sous `state_lock` (`< 5 ms`) ; Phase 2 appelle le LLM et le Gate dans `polish_chronicle_unlocked()` sans détenir de verrou |

---

## 2. Architecture en Lecture Seule : `WorldHistorian` (§16.1–§16.5)

Le module [`core/world_historian.py`](../../../core/world_historian.py) (`1 205` lignes) encapsule la classe `WorldHistorian`, instanciée au sein de `WorldServer` en tant que service pur d'inspection. Aucune de ses méthodes ne mute le calendrier, les événements, les liens de parenté ni l'économie.

![Fig. 1 : Architecture en Lecture Seule de l'Historien du Monde et Fact-Checking Gate H4](images/v2_05_fig01_arquitectura_historiador_y_gate.svg)
*Figure 1 : Architecture complète de `WorldHistorian` (§16), séparation entre la Phase 1 sous `state_lock` (`< 5 ms`) et la Phase 2 `polish_chronicle_unlocked()` sans rétention de verrou pendant les E/S vers `command-a`, couplée à la vérification mathématique anti-hallucination et à l'exploitation dans le Studio Web, la CLI et l'export multiformat.*

### 2.1 Matrice de 6 Niveaux d'Observation × 6 Styles Éditoriaux

Afin de répondre aussi bien à des questions micro-biographiques (« comment Aarón a-t-il changé de métier ? ») qu'à des macro-synthèses tricentenaires (« comment la Vallée d'Oakhaven a-t-elle évolué entre 1200 et 1500 ? »), l'Historien dissocie orthogonalement **la coupe du graphe historique consultée** (`6` niveaux) du **registre rhétorique et structurel adopté** (`6` styles définis dans `HISTORIAN_STYLES`, [`core/world_historian.py`](../../../core/world_historian.py#L36-L43)) :

```mermaid
flowchart TD
    subgraph Sources["Registres Immuables (Lecture Seule)"]
        WH["WorldHistoryEngine<br/>(events RAM + archived_events)"]
        CE["GenerationalContinuityEngine<br/>(documents, monuments, pratiques)"]
        KS["KinshipEngine & Démographie<br/>(lignées, arbres, défunts)"]
        SC["ScienceAndInventionEngine & MultiSociety<br/>(matériaux, techs v1-v3, diffusion)"]
    end

    subgraph Levels["6 Niveaux d'Observation (§16.2)"]
        L1["1. biography<br/>(PNJ vivant ou défunt)"]
        L2["2. family_history<br/>(dynastie et générations)"]
        L3["3. local_history<br/>(région / biome / lieu)"]
        L4["4. institutional_history<br/>(guildes, écoles, lois)"]
        L5["5. technological_history<br/>(découvertes et diffusion)"]
        L6["6. global_chronicle<br/>(panorama du monde)"]
    end

    subgraph Styles["6 Styles Éditoriaux (HISTORIAN_STYLES)"]
        S1["cronica<br/>(chapitres Union-Find)"]
        S2["biografia<br/>(arc de vie et rôles §16.3)"]
        S3["informe<br/>(dossier technique forensique)"]
        S4["genealogia<br/>(arbre et transmission)"]
        S5["historia_regional<br/>(territoire et monuments)"]
        S6["resumen_politico<br/>(crises, lois et factions)"]
    end

    subgraph Delivery["Consommation et Export Sécurisé"]
        EXP["historian_exporter.py<br/>.html (_esc) · .md · .json"]
        WEB["Studio Web<br/>historian_studio.js"]
        CLI["CLI Interactive<br/>/chronicle · /event · /demo"]
    end

    Sources --> Levels
    Levels --> Styles
    Styles --> Delivery
```

| Niveau (`method`) | Entité cible | Sources croisées | Détail clé de vérification |
|---|---|---|---|
| **Biographie** (`generate_biography`) | PNJ vivant ou défunt ✝ | `WorldHistory` + `Kinship` + `npcs` | Calcule `participation_breakdown` (`protagonist_count`, `affected_count`, `witness_only_count`) afin d'empêcher les fausses attributions causales |
| **Histoire familiale** (`generate_family_history`) | Lignée / Dynastie | `KinshipEngine` + `GenerationalContinuityEngine` | Calcule la profondeur générationnelle `_gen_depth`, les membres vivants/défunts et les conflits de mémoire orale (`family_narratives`) |
| **Histoire locale** (`generate_local_history`) | Région, biome ou salle | `WorldHistoryEngine` + `monuments` + `regional_reputations` | Reconstitue les crises climatiques, les ouvrages et la réputation territoriale cumulée |
| **Histoire institutionnelle** (`generate_institutional_history`) | Guilde, école, assemblée | `GenerationalContinuityEngine.institutions` + `documents` | Suit la fondation, la production documentaire, les réformes et les dissolutions |
| **Histoire technologique** (`generate_technological_history`) | Technologie spécifique ou globale | `ScienceAndInventionEngine` + `WorldHistoryEngine` | Retrace observation → hypothèse → validation → itérations `v1→v3`, perte et redécouverte |
| **Chronique globale** (`generate_global_chronicle`) | Monde entier (plage de *ticks*) | `events ∪ archived_events` | Prend en charge jusqu'à `500` événements sources par chronique déterministe avec chapitres causaux automatiques |

### 2.2 Chapitres Causaux Automatiques par *Union-Find* (`_build_causal_chapters`)

Une chronique qui se bornerait à concaténer des événements par horodatage (*annales*) deviendrait illisible dès lors que s'accumulent des centaines de faits simultanés. Dans [`core/world_historian.py`](../../../core/world_historian.py#L474-L544), `_build_causal_chapters()` applique une structure d'ensembles disjoints (*Disjoint-Set / Union-Find* avec compression de chemin ; Tarjan, 1975) sur les arêtes `causes` et `consequences` des événements sélectionnés :

1. Chaque événement débute dans son propre ensemble (`parent_map[e.event_id] = e.event_id`).
2. Pour chaque arête causale interne $(u \to v)$, `_union(u, v)` fusionne les deux nœuds au sein de la même composante connexe causale.
3. Chaque composante connexe telle que $|C| \ge 2$ est triée chronologiquement par `(tick, event_id)` et devient un **chapitre narratif vérifiable** doté d'un titre automatique (`"Chaîne causale (type_origine → type_destination)"`), d'un arc temporel (`"Années y0–y1"`) et de connecteurs causaux strictement dérivés de la topologie du graphe :
   - Racine de chaîne : *« Le cycle s'ouvre en l'an... »*
   - Nœud à causes multiples ($|\text{causes}| > 1$) : *« Par confluence de $k$ facteurs antérieurs, en l'an... »*
   - Effet direct ($|\text{causes}| = 1$) : *« En conséquence documentée, en l'an... »*
4. Tout événement dont la certitude enregistrée est inférieure à `0,80` reçoit automatiquement son étiquette épistémique graduée via `_classify_certainty()` ([`core/world_historian.py#L59-L64`](../../../core/world_historian.py#L59-L64)) : **`hecho_confirmado`** ($\ge 0{,}80$), **`testimonio`** ($0{,}50\text{–}0{,}79$) et **`rumor_o_indicio`** ($< 0{,}50$).

Dans l'expérience longitudinale sur `125` ans (`CS-04_125_years`), cet algorithme a extrait automatiquement **`48` chapitres causaux connexes** à partir de `500` événements sources, avec **`501` citations `[evt_...]` valides** et **`grounding_score = 1.0000`**.

### 2.3 Séparation Formelle des Rôles (§16.3) : Causalité face à la Simple Présence

L'une des erreurs les plus fréquentes en narration historique automatisée est le sophisme *cum hoc ergo propter hoc* : si un agent était présent dans une salle lors d'un décès ou d'une émeute, un LLM tend à écrire qu'il y a « pris part » ou qu'il a « provoqué » l'incident. `WorldHistorian._classify_participant_roles()` ([`core/world_historian.py`](../../../core/world_historian.py#L67-L93)) partitionne les participants de chaque `HistoricalEvent` en quatre ensembles disjoints à partir de `participant_roles` et de `evidence["witnesses"]` :

- **`actors`** : rôles actifs (`actor`, `proposer`, `buyer`, `seller`, `patron_builder`, `guardian`, `spouse`, `learner`, `inventor`, `creditor`, `founder`).
- **`affected`** : sujets affectés (`affected`, `victim`, `patient`, `ward`, `debtor`).
- **`witnesses`** : observateurs présents (`witness` ou figurant dans `evidence["witnesses"]`).
- **`other`** : participants à rôle générique (`participant`, votants en assemblée).

Lorsque `witnesses` n'est pas vide, le dossier génère explicitement la clause `causal_caution_note` : *« Aucune causalité directe n'est imputée aux témoins présents »*, et cette même contrainte est injectée comme règle n° 3 dans le prompt de `_try_llm_verified_polish()` ([`core/world_historian.py`](../../../core/world_historian.py#L173)).

---

## 3. Le Fact-Checking Gate Mathématique et le Pipeline Lock-Free H4

### 3.1 Formulation Mathématique d'`audit_chronicle_grounding()`

Le cœur de la crédibilité scientifique de l'Historien réside dans [`audit_chronicle_grounding()`](../../../core/world_historian.py#L95-L149). Il ne s'en remet pas à un autre LLM « juge » (sujet aux biais corrélés ou à l'auto-confirmation), mais à deux extracteurs réguliers déterministes vérifiés contre l'union complète des événements actifs et archivés ($\mathcal{E} = E_{\text{RAM}} \cup E_{\text{archived}}$) :

- **Extracteur de citations d'événements :**
  ```python
  _EVENT_ID_RE = re.compile(r"\bevt_\d+_\d+\b")
  ```
- **Extracteur de mentions explicites d'années calendaires :**
  ```python
  _YEAR_RE = re.compile(
      r"\b(?:año|años)\s+(-?\d{1,5})\b|\b(?:en|hacia|desde|hasta|durante)\s+(?:el\s+)?(\d{3,4})\b",
      re.IGNORECASE,
  )
  ```

Soit $C$ l'ensemble des identifiants `[evt_...]` extraits du texte narratif, $V_{\text{id}} = \{e.\text{event\_id} \mid e \in \mathcal{E}\}$ l'univers des identifiants existants, $Y$ l'ensemble des années extraites et $V_{\text{year}} = \{e.\text{calendar\_year} \mid e \in \mathcal{E}\} \cup \{y_{\text{actuel}}\}$ l'ensemble des années valides. Nous définissons :

$$
I_{\text{bad}} = C \setminus V_{\text{id}}, \qquad
Y_{\text{bad}} = Y \setminus V_{\text{year}}, \qquad
C_{\text{ok}} = |C \cap V_{\text{id}}|
$$

Le score d'ancrage (*grounding score*) est calculé comme suit :

$$
\text{grounding\_score} =
\begin{cases}
1{,}0 & \text{si } |C| = 0 \text{ et } |Y_{\text{bad}}| = 0, \\
\dfrac{C_{\text{ok}}}{\max\!\left(1,\; |C| + |Y_{\text{bad}}|\right)} & \text{dans le cas contraire.}
\end{cases}
$$

Le texte ne réussit l'audit (`passed = True`) si et seulement si $I_{\text{bad}} = \emptyset$ et $Y_{\text{bad}} = \emptyset$. De plus, lorsque le texte provient d'un LLM (`_try_llm_verified_polish`, [`core/world_historian.py`](../../../core/world_historian.py#L190-L198)), le Gate impose une condition renforcée anti-évasion :

$$
\text{accept\_llm}(d) \iff \text{passed}(d) \;\land\; |C(d)| \ge 1
$$

Cela bloque aussi bien les **hallucinations actives** (inventer un identifiant ou une année) que l'**évasion silencieuse** (rédiger une prose générique omettant toute citation vérifiable). Si le prédicat échoue, le brouillon est intégralement rejeté, `hallucinations_blocked` est incrémenté, les motifs précis sont consignés dans `blocked_reasons`, et la chronique déterministe préalablement vérifiée est restituée (`engine_mode = "llm_fallback_deterministic"`).

```mermaid
flowchart TD
    A["Chronique déterministe de base<br/>(grounding = 1,00)"] --> B{"use_llm=true et<br/>LLM activé ?"}
    B -- "Non" --> Z1["Sortie : engine_mode = 'deterministic'<br/>passed = true · score = 1,00"]
    B -- "Oui (Phase 2 sans state_lock)" --> C["Paquet fermé events[-25:]<br/>temp=0.2 · max_tokens=550"]
    C --> D["Inférence LLM (command-a)<br/>brouillon d"]
    D --> E{"len(d) >= 25<br/>sans erreur réseau ?"}
    E -- "Non" --> Z1
    E -- "Oui" --> F["audit_chronicle_grounding(d)<br/>Regex _EVENT_ID_RE + _YEAR_RE"]
    F --> G{"I_bad == ∅ ET<br/>Y_bad == ∅ ET<br/>|C(d)| >= 1 ?"}
    G -- "OUI (14/14 en direct)" --> Z2["ACCEPTÉE<br/>engine_mode = 'llm_verified'<br/>grounding_score = 1,00"]
    G -- "NON (hallucination / omission)" --> H["REJET TOTAL DU BROUILLON<br/>hallucinations_blocked += k<br/>blocked_reasons = notes"]
    H --> Z3["REPLI VÉRIFIÉ<br/>engine_mode = 'llm_fallback_deterministic'<br/>Renvoie le texte de base (score = 1,00)"]
```

### 3.2 Concurrence Lock-Free en Deux Phases (Bloc 18 H4)

Lors de l'audit forensique de concurrence du Bloc 18, un goulot d'étranglement critique a été mis en évidence sur la route HTTP `GET /api/v2/chronicle` : lorsque la requête comporte `?use_llm=true`, l'appel au fournisseur d'inférence peut durer entre `3,3` et `12,9` secondes. Exécuter cet appel dans `GET_LOCKED_ROUTES` retenait `ws.state_lock` pendant toute l'attente réseau, paralysant les *ticks* de simulation ainsi que l'ensemble des autres requêtes HTTP du tableau de bord.

La solution implémentée dans [`core/api_routes.py`](../../../core/api_routes.py#L565-L626) (enregistrée dans `GET_UNLOCKED_ROUTES`) scinde le traitement en **deux phases nettes** :

```mermaid
sequenceDiagram
    autonumber
    participant UI as "Studio Web / Client HTTP"
    participant API as "GET /api/v2/chronicle (UNLOCKED)"
    participant Lock as "ws.state_lock"
    participant Hist as "WorldHistorian"
    participant LLM as "FreeLLMAPI (command-a)"

    UI->>API: GET /api/v2/chronicle?level=global&style=cronica&use_llm=true
    rect rgb(14, 30, 52)
        Note over API,Hist: PHASE 1 — Verrou fin (< 5 ms)
        API->>Lock: acquire()
        API->>Hist: generate_global_chronicle(..., use_llm=False)
        Hist-->>API: chron_base (déterministe, grounding=1,00)
        API->>Hist: Extrait events_snap immuable depuis world_history
        API->>Lock: release()
    end
    Note right of Lock: Simulateur et WebSockets continuent<br/>d'avancer sans blocage
    rect rgb(28, 20, 48)
        Note over API,LLM: PHASE 2 — Sans state_lock (3,3–12,9 s E/S)
        API->>Hist: polish_chronicle_unlocked(chron_base, events_snap)
        Hist->>LLM: POST /v1/chat/completions (events[-25:], temp=0.2)
        LLM-->>Hist: brouillon narratif avec citations [evt_...]
        Hist->>Hist: audit_chronicle_grounding(brouillon, events_snap)
        Hist-->>API: chron_final (llm_verified ou repli déterministe)
    end
    API-->>UI: 200 OK JSON (+ export HTML/MD/JSON optionnel)
```

### 3.3 Test Adversarial Contrôlé du Fact-Checking Gate

Le protocole expérimental (`experiments/v2_aethelgard_longitudinal.py`) soumet explicitement le Gate à deux brouillons contrastés sous `cross_cutting_v2_modules.historian_fact_checking_gate` dans [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) :

| Cas de test adversarial | Entrée évaluée par `audit_chronicle_grounding` | `invalid_citations` | `unsupported_years` | Résultat du Gate |
|---|---|---:|---:|---|
| **Cas 1 · Brouillon propre** | Prose munie de citations `[evt_...]` valides et d'années existantes dans `WorldHistory` | `[]` | `[]` | ✅ `clean_passed = true` · `clean_score = 1.0` |
| **Cas 2 · Hallucination injectée** | *« En 2999, une comète détruisit la forge [...] et [evt_999999_9999] »* | `["evt_999999_9999"]` | `[2999]` | 🛡️ `hallucination_blocked = true` → rejet + repli déterministe (`1,00`) |

---

## 4. Évaluation Empirique en Direct (FreeLLMAPI · `command-a`) : 6 Styles et 3 Siècles

Pour démontrer que le Fact-Checking Gate n'est ni un filtre si restrictif qu'il rejetterait systématiquement les LLM réels, ni si permissif qu'il laisserait passer des citations fausses, **`14` sondes historiographiques en direct** ont été exécutées avec le modèle primaire `command-a` (`http://127.0.0.1:31415/v1`, `temperature = 0.2`, `max_tokens = 550`), réparties sur quatre horizons temporels d'Aethelgard : `CS-01` (`90 jours`, année `1200`), `CS-03` (`25 ans`, année `1225`), `CS-04` (`125 ans`, année `1325`) et `CS-05` (`300 ans`, année `1500`).

![Fig. 2 : Évaluation Empirique en Direct (command-a) sur 6 Styles et 3 Siècles](images/v2_05_fig02_evaluacion_vivo_6_estilos_y_3_siglos.svg)
*Figure 2 : Résultats empiriques en direct de `command-a` sur les 14 chroniques du rapport officiel. Panneau A : bond de richesse lexicale (TTR) entre le gabarit déterministe et la prose vérifiée sur les 6 styles éditoriaux de `CS-01` (`+88,0 %` en moyenne). Panneau B : stabilité longitudinale du TTR vérifié (`~0,58`) face au déclin des annales déterministes lors du passage de `90 jours` à `300 ans` (`16,64×` dans `CS-05`, compression éditoriale de `98,5 %`), accompagné du détail des 8 sondes longitudinales.*

### 4.1 Tableau Empirique Complet des 14 Chroniques Vérifiées en Direct

Toutes les valeurs ci-dessous proviennent directement de [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) sans interpolation ni données synthétiques :

| # | Horizon | Sonde (`label`) | Niveau | Style | Sujet | TTR Base | TTR LLM | Gain TTR | Longueur (car.) | Citations `[evt]` | Latence (ms) | Mode & Gate |
|---:|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `CS-01` (90j) | `CS01_cronica` | `global` | `cronica` | `global` | `0,2674` | `0,5741` | **`+114,7 %`** | `5 765 → 1 525` | `17` | `7 476,20` | ✅ `llm_verified` (`1,00`) |
| 2 | `CS-01` (90j) | `CS01_biografia` | `biography` | `biografia` | `Bruno` | `0,3825` | `0,6050` | **`+58,2 %`** | `3 757 → 1 448` | `9` | `7 425,80` | ✅ `llm_verified` (`1,00`) |
| 3 | `CS-01` (90j) | `CS01_informe` | `global` | `informe` | `global` | `0,2849` | `0,5656` | **`+98,5 %`** | `6 174 → 1 704` | `13` | `10 545,65` | ✅ `llm_verified` (`1,00`) |
| 4 | `CS-01` (90j) | `CS01_genealogia` | `family` | `genealogia` | `Familia Miller` | `0,3592` | `0,5579` | **`+55,3 %`** | `3 762 → 1 671` | `9` | `7 133,49` | ✅ `llm_verified` (`1,00`) |
| 5 | `CS-01` (90j) | `CS01_historia_regional` | `local` | `historia_regional` | `valle` | `0,2694` | `0,5720` | **`+112,3 %`** | `4 346 → 1 666` | `15` | `12 890,26` | ✅ `llm_verified` (`1,00`) |
| 6 | `CS-01` (90j) | `CS01_resumen_politico` | `global` | `resumen_politico` | `global` | `0,2773` | `0,5865` | **`+111,5 %`** | `5 990 → 1 501` | `18` | `7 396,38` | ✅ `llm_verified` (`1,00`) |
| 7 | `CS-03` (25a) | `CS03_bio_deceased` | `biography` | `biografia` | `Bruno ✝` | `0,2809` | `0,5615` | **`+99,9 %`** | `4 041 → 1 274` | `6` | `5 180,37` | ✅ `llm_verified` (`1,00`) |
| 8 | `CS-03` (25a) | `CS03_bio_descendant` | `biography` | `biografia` | `Aarón` (G2) | `0,5891` | `0,6569` | **`+11,5 %`** | `1 101 → 702` | `4` | `3 307,28` | ✅ `llm_verified` (`1,00`) |
| 9 | `CS-03` (25a) | `CS03_chronicle_25y` | `global` | `cronica` | `global` | `0,1564` | `0,6114` | **`+290,9 %`** | `32 645 → 1 606` | `18` | `7 275,43` | ✅ `llm_verified` (`1,00`) |
| 10 | `CS-04` (125a) | `CS04_dynasty` | `family` | `genealogia` | `Familia Thorne` | `0,0915` | `0,4688` | **`+412,3 %`** | `32 874 → 1 361` | `14` | `7 430,96` | ✅ `llm_verified` (`1,00`) |
| 11 | `CS-04` (125a) | `CS04_chronicle_125y` | `global` | `cronica` | `global` | `0,0406` | `0,5254` | **`12,94×`** | `91 746 → 1 332` | `11` | `7 548,18` | ✅ `llm_verified` (`1,00`) |
| 12 | `CS-05` (300a) | `CS05_chronicle_300y` | `global` | `cronica` | `global` | `0,0374` | `0,6223` | **`16,64×`** | `97 645 → 1 430` | `11` | `7 948,06` | ✅ `llm_verified` (`1,00`) |
| 13 | `CS-05` (300a) | `CS05_political_300y` | `global` | `resumen_politico` | `global` | `0,0384` | `0,5928` | **`15,44×`** | `97 872 → 1 355` | `12` | `7 528,43` | ✅ `llm_verified` (`1,00`) |
| 14 | `CS-05` (300a) | `CS05_forensic_300y` | `global` | `informe` | `global` | `0,0390` | `0,6408` | **`16,43×`** | `98 074 → 1 314` | `9` | `7 885,26` | ✅ `llm_verified` (`1,00`) |
| **Σ / μ** | **4 horizons** | **`14/14` sondes** | **4 niveaux** | **6 styles** | **Aethelgard** | **`0,2224`** | **`0,5815`** | **`+161,5 %`** | **Compression jusqu'à `98,7 %`** | **`166` (`μ=11,86`)** | **`μ=7 640,84`** | **`14/14` PASS (`100 %`)** |

Le constat quantitatif le plus marquant est le **phénomène de divergence d'échelle éditoriale** : tandis que la richesse lexicale des gabarits déterministes s'effondre logarithmiquement à mesure que s'accumulent les siècles d'annales (`0,2674 → 0,1564 → 0,0406 → 0,0374`) sous l'effet de la répétition de formules structurelles sur `98 KB` de texte, la synthèse vérifiée par le Gate maintient une richesse lexicale stable dans la bande **`0,469–0,657`** (`0,525–0,657` pour les chroniques globales et biographies ; `0,469` pour la généalogie Thorne), atteignant jusqu'à **`16,64×`** plus de diversité lexicale à `300` ans avec **`0` citation brisée** et une latence médiane de `7,45 s` (exécutée hors verrou).

### 4.2 Extraits Verbatim Vérifiés à travers Trois Siècles (`1200–1500 ap. J.-C.`)

Les quatre extraits suivants sont traduits directement des sorties littérales non retouchées générées en direct en espagnol par `command-a` et approuvées avec `grounding_score = 1.00` lors de l'exécution du benchmark officiel (en préservant à l'identique chaque citation `[evt_...]`, nom d'entité et valeur numérique) :

> **1. Chronique Globale (`CS-01` · Année `1200`, `17` citations vérifiées, TTR `0,5741`) :**  
> *« En l'an 1200 ap. J.-C., la Vallée d'Oakhaven en Aethelgard fit face à une série de crises économiques dues à des coupures climatiques sur les routes d'approvisionnement. La pénurie de bois de chêne `[evt_001440_0001]` et de blé `[evt_001440_0002]` conduisit à l'adoption de la « Subvention Communale de Farine et de Grain » (*Subsidio Comunal de Harina y Grano*) proposée par Bruno `[evt_001440_0003]`, qui fut ultérieurement honoré par l'érection de la « Pierre du Grenier d'Oakhaven » (*Piedra del Granero de Oakhaven*) `[evt_004320_0006]`. Cependant, des rumeurs non confirmées suggérèrent que Bruno avait retenu des sacs de farine pour faire renchérir le pain `[evt_001442_0004]`, ce qui contrastait avec la mémoire familiale de la lignée Familia Miller, qui attribuait le maintien d'Oakhaven aux boulangers `[evt_004321_0007]`. »*

> **2. Biographie d'un Descendant G2 — Respect de la Neutralité Causale §16.3 (`CS-03` · Année `1225`, `Aarón`, `4` citations) :**  
> *« Aarón, né en l'an 1201 `[evt_035040_0003]`, était descendant de Clotilde et Kaelen, membres du Gremio Costurero. Durant sa jeunesse, il se consacra à la forge, plus précisément comme Forgeron Fabricant d'Outils. Toutefois, en l'an 1219, Aarón changea de vocation pour devenir Estimateur et Directeur des Douanes `[evt_665760_0112]`, une réorientation influencée par la demande générationnelle de main-d'œuvre. Au cours de son existence, il fut témoin du décès de Serafín en 1211 `[evt_385440_0050]` et de Casiano en 1217 `[evt_595680_0095]`, tous deux morts de vieillesse et sans héritiers principaux. Ces événements n'eurent aucune incidence directe sur la trajectoire d'Aarón, qui poursuivit sa carrière dans la gestion douanière jusqu'à son dernier enregistrement connu. »*

On observera la fidélité avec laquelle la règle de rôles §16.3 se traduit dans la prose : `command-a` relate les décès dont Aarón fut témoin **sans lui imputer la moindre responsabilité causale**.

> **3. Chronique Scientifique à `125` ans (`CS-04` · Année `1325`, `11` citations, TTR `0,5254`) :**  
> *« En l'an 1323, Xavi 52 découvrit et valida un nouveau matériau, le « Laminé Composite Eau-Fer-Cuivre (Gen 3) #31 » (*Laminado Compuesto de Agua-Hierro-Cobre (Gen 3) #31*), doté d'une résistance thermique de 800,5 °C et d'un taux de rupture de 0,02 `[evt_4309920_1129]`. Cette même année, Xavi 52 valida également sur le plan fonctionnel la technologie « Four à Induction Électrique en Céramique Ultraréfractaire Fer-Cuivre-Graphite (Gen 4) v3 » (*Horno de Inducción Eléctrica de Cerámica Ultrarrefractaria de Hierro-Cobre-Grafito (Gen 4) v3*), offrant une efficacité de 0,72 et un plafond thermique de 1 650 °C `[evt_4309920_1130]`. Blas 26 répliqua et adopta cette technologie par le biais du mentorat (`mentorship`) `[evt_4309920_1131]`. »*

> **4. Chronique de Trois Siècles (`CS-05` · Année `1500`, Génération 12 → 13, `11` citations, TTR `0,6223`) :**  
> *« En l'an 1500, la Vallée d'Oakhaven assista à une série d'événements marquants qui jalonnèrent le passage de la génération 12 à la 13. Parmi les faits les plus notables figurent les décès par vieillesse de Joel 279 et Lope 281, dont les héritages furent respectivement transmis à Amara 323 et Zeno 354, sans perte de connaissances `[evt_10512000_3076, evt_10512000_3077]`. Des alliances matrimoniales renforcèrent les liens entre familles : Brais 331 (Familia Thorne) et Amara 353 (Carboneros de Marisma) `[evt_10512000_3078]`, ainsi que Marc 372 (Tramperos de la Taiga) et Zoe 352 (Ermitaños de Santa Bruma) `[evt_10512000_3079]`, unirent leurs lignées... »*

---

## 5. Dossier Forensique, Archive Froide et Studio Interactif

![Diorama conceptuel : Observatoire Forensique à Trois Ailes de l'Historien du Monde](../images/v2_05_estudio_forense_y_gate.jpg)
*Illustration conceptuelle V2-05 : Représentation architecturale des trois ailes du Studio de l'Historien. À gauche : chambre d'archives immuables renfermant des registres datés reliés par des filaments causaux ; au centre : banc optique forensique à double lentille séparant la chaîne causale vérifiable des versions subjectives et rumeurs (isolées dans une sphère de quarantaine) ; à droite : galerie éditoriale présentant les six volumes stylistiques, l'arbre généalogique interactif et les dossiers exportables.*

### 5.1 Anatomie du Dossier Forensique Réel (`evt_001440_0003`, PFC §18.2)

Le « Test d'Événement » défini en PFC §18.2 exige de pouvoir sélectionner n'importe quel fait historique et d'en reconstruire d'un seul coup d'œil : (a) ses causes directes et indirectes, (b) le fait objectif assorti de ses préconditions exactes, (c) la séparation des rôles (§16.3), (d) ses conséquences immédiates et différées, et (e) la mise en contraste avec les perceptions déformées ou la propagande sociale sans altérer la vérité du simulateur.

Dans le scénario `CS-01`, `reconstruct_event_dossier("evt_001440_0003")` ([`core/world_historian.py`](../../../core/world_historian.py#L549-L592)) a produit le dossier forensique complet représenté sur la Figure 3 :

![Fig. 3 : Test Adversarial du Gate et Dossier Forensique evt_001440_0003](images/v2_05_fig03_gate_antialucinacion_y_expediente_forense.svg)
*Figure 3 : Panneau A : résultat empirique du test contrôlé du Fact-Checking Gate (brouillon propre vs. hallucination injectée avec `evt_999999_9999` et année `2999`) et vérification de l'accès transparent à l'archive froide de `1 900` événements dans `CS-05`. Panneau B : dissection intégrale du dossier réel `evt_001440_0003` (`CS-01`), avec ses deux crises antécédentes, ses six votants, la quarantaine de propagande et sa conséquence ultérieure `evt_001442_0004`.*

- **Antécédents causaux (`depth = 1`) :** `evt_001440_0001` (coupure climatique de `madera_roble` dans `bosque`) et `evt_001440_0002` (coupure simultanée dans `bosque` et `granja` touchant `trigo`, `harina` et `madera_roble`).
- **Fait objectif (`certainty = 0.98`, `hecho_confirmado`, `duration_ticks = 4`) :** *Vote législatif « Subvention Communale de Farine et de Grain » (`Subsidio Comunal de Harina y Grano`, proposé par Bruno) : APPROUVÉ (6 Oui / 0 Non / 1 Abst.). Activé 7 jours (`-20,0 MP`, `+8 unités`), avec une trésorerie initiale de `100,0 MP` et les sources `["assembly_record", "institutional_archive"]`.*
- **Répartition des rôles (§16.3) :** `actors = ["Bruno"]`, `other = ["Valia", "Tressa", "Nessa", "Marta", "Julian", "Hal"]`, `affected = []`, `witnesses = []`.
- **Propagande mise en quarantaine (`has_social_distortion = True`) :** observateur `Facción Mercantil Especuladora`, type `propaganda` (`T-1442`) : *« On raconte que Bruno a retenu des sacs de farine pendant la tempête à granja afin de faire monter le prix du pain. »*
- **Conséquence reliée (`depth = 1`) :** `evt_001442_0004` (`rumor_indication`), consignée comme fait de circulation sociale sans jamais écraser le vote législatif.
- **Export autonome :** `export_event_dossier_html()` produit un dossier HTML5 imprimable de **`3 753` octets** muni d'un sceau de certitude et d'une grille visuelle *Fait Objectif vs. Propagande*.

### 5.2 Continuité Forensique sur l'Archive Froide après 3 Siècles (`CS-05`)

Dès que la simulation dépasse son budget d'événements actifs en RAM (`1 200` événements dans `WorldHistory`), le moteur transfère les événements anciens vers `archived_events` en préservant leurs résumés et leurs index causaux. Une défaillance classique des moteurs historiques consiste à perdre la résolubilité des citations anciennes lorsque les événements sortent de la mémoire chaude.

Dans `CS-05` (Année `1500`, `300` ans de simulation), le système gère **`1 200` événements actifs + `1 900` archivés (`3 100` au total)** et **`1 649` arêtes causales avec `0` lien brisé**. L'interrogation directe `reconstruct_event_dossier("evt_035040_0001")` — un fait survenu trois siècles plus tôt — renvoie `success = True`, `archived = True` et `archived_historian_access_ok = True`, démontrant une traçabilité sans faille de part et d'autre de la frontière mémoire chaude / archive froide.

### 5.3 Studio Forensique Interactif, Export Anti-XSS et Tableau des 8 Métriques PFC §18.1

L'Historien est exposé simultanément à travers trois interfaces cohérentes :

1. **Studio Web Interactif ([`web/historian_studio.js`](../../../web/historian_studio.js), `557` lignes) :**
   - Sélecteurs synchronisés des `6` niveaux, `6` styles, catalogue dynamique de sujets (`get_subject_catalog`) et bascule de rédaction LLM vérifiée (`use_llm`).
   - **Graphe causal SVG cliquable (`_hsRenderCausalGraphSvg`)** à codage couleur par domaine (crises en rouge `#ef4444`, lois/transitions en ambre `#f59e0b`, science en émeraude `#10b981`, lignage en violet `#a855f7`) et marqueur visuel `👁` lorsqu'il existe des perceptions divergentes.
   - **Arbre généalogique SVG interactif (`_hsRenderFamilyTreeSvg`)** ordonné par générations (`G1..Gn`) permettant d'ouvrir en un clic la biographie vérifiée de tout ancêtre vivant ou défunt ✝.
   - **Durcissement anti-DOM-XSS (`CWE-79`) :** l'ensemble des citations cliquables `[evt_...]`, nœuds SVG et boutons de biographie recourent à `_hsEsc()` et à des attributs DOM sécurisés (`data-eid` / `data-npc` lus via `this.getAttribute(...)`) plutôt qu'à l'interpolation de chaînes dans des littéraux JavaScript `onclick`.
   - **Démos reproductibles en 1 clic (`POST /api/v2/historian/demo`) :** `crisis_chain` (tempête → pénurie → loi d'urgence → propagande spéculatrice) et `five_generations` (`125` ans comprimés + chronique + dossier mis en avant), ainsi que le comparateur visuel de Mondes Jumeaux (`hsCompareTwinWorlds`).
2. **Exportateur Éditorial Multi-Formats ([`core/historian_exporter.py`](../../../core/historian_exporter.py), `363` lignes) :**
   - Exporte aussi bien les chroniques complètes que les dossiers forensiques individuels en **`.html`** (HTML5 autonome imprimable avec échappement universel `html.escape()` sur tous les champs), **`.md`** (tableaux Markdown auditables) et **`.json`** (charge utile intégrale reproductible).
3. **Interface CLI ([`core/cli_commands.py`](../../../core/cli_commands.py#L1074-L1235)) :**
   - Commandes `/chronicle [niveau] [sujet] [--style ...] [--llm] [--export chemin.html|md|json]`, `/event [event_id] [--export ...]`, `/demo <crisis_chain|five_generations> [seed]` et `/pfc_metrics`.

#### Évolution du Tableau Formel PFC §18.1 (`compute_pfc_history_metrics()`) en Aethelgard

L'Historien calcule lui-même en direct les `8` critères formels d'évaluation de la qualité historique issus du document PFC §18.1 ([`core/world_historian.py`](../../../core/world_historian.py#L1048-L1205)). Le tableau rassemble les valeurs réelles mesurées sur les cinq horizons simulés :

| Horizon | Année | Événements (RAM + Arch.) | Arêtes causales (brisées) | Contradictions biographiques | Héritages traités | Citations chronique globale | Grounding Historien | Vitesse de compression |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`CS-01` (90 jours)** | `1200` | `20` (`20 + 0`) | `6` (`0` brisée) | **`0`** (`score 1,0`) | `0` | `20` | **`100 %` (`1,00`)** | `38,54 ms/an` |
| **`CS-02` (1 an)** | `1201` | `11` (`11 + 0`) | `0` (`0` brisée) | **`0`** (`score 1,0`) | `0` | `11` | **`100 %` (`1,00`)** | `18,31 ms/an` |
| **`CS-03` (25 ans)** | `1225` | `173` (`173 + 0`) | `60` (`0` brisée) | **`0`** (`score 1,0`) | `47` | `173` | **`100 %` (`1,00`)** | `32,63 ms/an` |
| **`CS-04` (125 ans)** | `1325` | `1 153` (`1 153 + 0`) | `582` (`0` brisée) | **`0`** (`score 1,0`) | `313` | `501` (`48` chap.) | **`100 %` (`1,00`)** | `9,94 ms/an` |
| **`CS-05` (300 ans)** | `1500` | **`3 100`** (`1 200 + 1 900`) | **`1 649`** (`0` brisée) | **`0`** (`score 1,0`) | `795` | `501` | **`100 %` (`1,00`)** | `52,05 ms/an` |

---

## 6. Limites Assumées et Frontière Ouverte

La rigueur scientifique exige de documenter non seulement ce que le système établit, mais aussi la frontière exacte de ses garanties actuelles — directement observée sur les données en direct de cette expérience :

1. **Ancrage structurel vs. implication sémantique fine (*claim-level NLI*) :** `audit_chronicle_grounding()` garantit mathématiquement `0` identifiant apocryphe, `0` année anachronique et la présence obligatoire de citations traçables. Néanmoins, dans la sonde `CS01_biografia` (`Bruno`), `command-a` a paraphrasé le scrutin réel `6 Oui / 0 Non / 1 Abst.` de `[evt_001440_0003]` en *« approuvée à l'unanimité »* (strictement exact quant aux suffrages exprimés sans opposition, mais imprécis vis-à-vis de l'abstention). Éliminer cette classe résiduelle de nuances rhétoriques requiert une seconde étape de vérification d'implication textuelle à l'échelle de la proposition atomique (à l'instar de *FActScore* de Min et al., 2023 ou de classifieurs NLI locaux légers).
2. **Fenêtre de faits dans l'empaquetage du prompt (`events[-25:]`) :** afin de maintenir une latence bornée et d'éviter de saturer la fenêtre contextuelle des modèles locaux, `_try_llm_verified_polish()` ([`core/world_historian.py`](../../../core/world_historian.py#L165)) injecte les `25` événements les plus récents de la requête (`max_tokens = 550`). Sur des horizons de `125–300` ans (`1 153–3 100` événements), la version déterministe couvre jusqu'à `500` événements sources répartis en chapitres causaux, tandis que la version LLM synthétise la tranche récente de la fenêtre. Une architecture hiérarchique *map-reduce* par chapitres causaux (`_build_causal_chapters`) permettrait de comprimer trois siècles entiers avec une couverture temporelle uniforme en V3.
3. **Dépendance à la latence externe du fournisseur LLM (`3,3–12,9 s`) :** bien que la Phase 2 *lock-free* (Bloc 18 H4) garantisse que la simulation ne se fige jamais durant la rédaction, l'utilisateur final perçoit naturellement le temps de génération lorsqu'il active `use_llm=true`. Le mode déterministe instantané (`< 5 ms`) demeure toujours disponible comme ligne de base auditable et solution de repli automatique en cas de panne ou de limitation de quota (*rate limits*).

---

## 7. Traçabilité du Code Source, des Endpoints, de la CLI et de la Suite de Tests

Chaque affirmation, équation et valeur chiffrée de cet article renvoie directement à son implémentation et à sa validation automatisée dans le dépôt :

| Composant | Fichier dans le dépôt | Lignes / Périmètre vérifié |
|---|---|---|
| **Moteur de l'Historien (§16)** | [`core/world_historian.py`](../../../core/world_historian.py) | `1 205` lignes · `HISTORIAN_STYLES`, `_classify_participant_roles`, `audit_chronicle_grounding`, `_try_llm_verified_polish`, `polish_chronicle_unlocked`, `_build_causal_chapters`, `reconstruct_event_dossier`, `compute_pfc_history_metrics` |
| **Exportateur Éditorial et Forensique** | [`core/historian_exporter.py`](../../../core/historian_exporter.py) | `363` lignes · `export_chronicle_{markdown,html}`, `export_event_dossier_{markdown,html}`, échappement anti-XSS `_esc` |
| **Routes HTTP Lock-Free H4 et Démos** | [`core/api_routes.py`](../../../core/api_routes.py#L565-L656) | `GET /api/v2/chronicle` (2 phases H4), `/api/v2/historian/catalog`, `/api/v2/historian/event`, `/api/v2/pfc_metrics`, [`POST /api/v2/historian/demo`](../../../core/api_routes.py#L1589-L1690) |
| **Studio Forensique Interactif Web** | [`web/historian_studio.js`](../../../web/historian_studio.js) | `557` lignes · Graphe SVG cliquable, arbre généalogique SVG, `data-eid`/`data-npc` anti-DOM-XSS, 8 KPI PFC §18.1, export en 1 clic |
| **Commandes CLI de l'Historien** | [`core/cli_commands.py`](../../../core/cli_commands.py#L1074-L1235) | `/chronicle`, `/event`, `/demo`, `/pfc_metrics` |
| **Benchmark Longitudinal + Sondes LLM** | [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) | Exécution reproductible de `90j → 300a` + `14` sondes `command-a` + test adversarial du Gate |
| **Jeu de Données Empirique Officiel** | [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) | `~193 KB` (`187 896` octets LF / `193 190` octets CRLF) · `all_invariants_ok = true` · `14/14` `llm_verified` · `0` fuite d'identifiants |
| **Tests Forensiques et de Blocage du Gate** | [`tests/test_bloque14_historian_forensics.py`](../../../tests/test_bloque14_historian_forensics.py) | Rôles §16.3, chapitres causaux, Gate anti-hallucination, export `.html`/`.md`/`.json` |
| **Tests Studio Démo et Clôture PFC** | [`tests/test_bloque15_historian_demo_studio.py`](../../../tests/test_bloque15_historian_demo_studio.py) · [`tests/test_bloque16_pfc_100_closure.py`](../../../tests/test_bloque16_pfc_100_closure.py) | Démos `crisis_chain`/`five_generations`, dossier en archive froide, 8 métriques PFC §18.1 |
| **Tests Sécurité et Lock-Free H4** | [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py) | Vérification de `polish_chronicle_unlocked`, durcissement XSS et non-régression (`182/182` PASS) |

---

## 8. Références Scientifiques et Techniques

1. **Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., & Fung, P. (2023).** *Survey of Hallucination in Natural Language Generation*. ACM Computing Surveys, 55(12), Article 248, 1–38. [https://doi.org/10.1145/3571730](https://doi.org/10.1145/3571730)
2. **Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020).** *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. Advances in Neural Information Processing Systems (NeurIPS 2020), 33, 9459–9474. [https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)
3. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. Proceedings of EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
4. **Min, S., Krishna, K., Lyu, X., Lewis, M., Yih, W., Koh, P. W., Iyyer, M., Zettlemoyer, L., & Hajishirzi, H. (2023).** *FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation*. Proceedings of EMNLP 2023, 12076–12100. [https://doi.org/10.18653/v1/2023.emnlp-main.741](https://doi.org/10.18653/v1/2023.emnlp-main.741)
5. **Manakul, P., Liusie, A., & Gales, M. J. F. (2023).** *SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models*. Proceedings of EMNLP 2023, 9004–9017. [https://doi.org/10.18653/v1/2023.emnlp-main.557](https://doi.org/10.18653/v1/2023.emnlp-main.557)
6. **Asai, A., Wu, Z., Wang, Y., Sil, A., & Hajishirzi, H. (2024).** *Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection*. International Conference on Learning Representations (ICLR 2024). [https://arxiv.org/abs/2310.11511](https://arxiv.org/abs/2310.11511)
7. **Rashkin, H., Nikolaev, V., Lamm, M., Aroyo, L., Collins, M., Das, D., Petrov, S., Tomar, G. S., Turc, I., & Reitter, D. (2023).** *Measuring Attribution in Natural Language Generation Models (AIS)*. Computational Linguistics, 49(4), 777–840. [https://doi.org/10.1162/coli_a_00486](https://doi.org/10.1162/coli_a_00486)
8. **Thorne, J., Vlachos, A., Christodoulopoulos, C., & Mittal, A. (2018).** *FEVER: a Large-scale Dataset for Fact Extraction and VERification*. Proceedings of NAACL-HLT 2018, 809–819. [https://doi.org/10.18653/v1/N18-1074](https://doi.org/10.18653/v1/N18-1074)
9. **Tang, L., Laban, P., & Durrett, G. (2024).** *MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents*. Proceedings of EMNLP 2024. [https://arxiv.org/abs/2404.10774](https://arxiv.org/abs/2404.10774)
10. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
11. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien*. Librairie Armand Colin, Paris.
12. **Carr, E. H. (1961).** *What Is History?*. Macmillan / University of Cambridge (Trevelyan Lectures).
13. **von Ranke, L. (1824).** *Geschichten der romanischen und germanischen Völker von 1494 bis 1514* (Critique documentaire et sources primaires). G. Reimer, Leipzig/Berlin.
14. **Halbwachs, M. (1950).** *La Mémoire collective*. Presses Universitaires de France, Paris.
15. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2ᵉ éd.). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
16. **Tarjan, R. E. (1975).** *Efficiency of a Good But Not Linear Set Union Algorithm*. Journal of the ACM, 22(2), 215–225. [https://doi.org/10.1145/321879.321884](https://doi.org/10.1145/321879.321884)
17. **Templin, M. C. (1957).** *Certain Language Skills in Children: Their Development and Interrelationships* (Fondements du *Type-Token Ratio*, TTR). University of Minnesota Press.
18. **OWASP Foundation (2024).** *Cross Site Scripting Prevention Cheat Sheet & DOM-based XSS Prevention (CWE-79)*. [https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
19. **MITRE Corporation (2024).** *CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')*. [https://cwe.mitre.org/data/definitions/79.html](https://cwe.mitre.org/data/definitions/79.html)
20. **W3C (2013).** *PROV-DM: The PROV Data Model — W3C Recommendation* (Traçabilité forensique des entités, activités et agents). [https://www.w3.org/TR/prov-dm/](https://www.w3.org/TR/prov-dm/)

---

[⬅️ V2-04 : Simulation Multi-Échelles, Transitions et Multi-Sociétés](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🏠 Index Série V2](README.md) · [▶️ V2-06 : Évaluation PFC §18, Ingénierie et Sécurité](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [📚 README Principal](../../../README.fr.md)
