# V2-06 · Évaluation PFC §18, Ingénierie de Production et Audit Forensique de Sécurité

> **Série Scientifique NPC Cognitive Lab V2 — Partie I (Architecture et Fondements · Clôture `6/6`)**  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🇬🇧 English](../en/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../de/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md)  
> **Document :** `V2-06` · **Statut :** ✅ Publié · **Moteur évalué :** `NPC Cognitive Lab v2.0.0` (branche `v2`, `182/182` tests `pytest` au vert)  
> **Jeu de données empirique :** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`all_invariants_ok = true`, `seed=2026`, `twin_seed=7777`) · **CI :** [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml)

[⬅️ V2-05 : L'Historien du Monde (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🏠 Index Série V2](README.md) · [▶️ CS-00 : Protocole de Base (T=0)](estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [⏳ Partie II : Études Longitudinales](estudios_longitudinales/README.md) · [📚 README Principal](../../../README.fr.md)

---

![Couverture V2-06 : Évaluation Multi-Régimes, Ingénierie de Production et Défense en Profondeur](../images/v2_06_portada_evaluacion_y_seguridad.jpg)
*Illustration éditoriale V2-06 : Citadelle computationnelle de vérification et de défense en profondeur. Les quatre dômes expérimentaux représentent les quatre régimes scientifiques comparés (`control`, `expressive_only`, `scientific_autonomous` et `mixed_society`), couronnés d'anneaux d'audit multiparamétrique PFC §18.1 et protégés sur leur périmètre par des boucliers contre les vecteurs XSS, SSRF, traversée de chemins et épuisement de ressources.*

---

## Résumé Exécutif

Le passage d'un prototype académique d'agents autonomes à un laboratoire scientifique reproductible et déployable en production impose de maîtriser deux plans tout aussi décisifs : **démontrer empiriquement que le comportement émergent dépasse la simple façade narrative**, et **soumettre l'infrastructure entière (HTTP, concurrence, persistance SQLite, empaquetage et sécurité) à un audit forensique sans concession**.

Ce sixième et dernier article de la Partie I de la Série Scientifique V2 documente de manière intégrale les quatre piliers qui clôturent l'architecture **NPC Cognitive Lab v2.0.0** :

1. **Évaluation expérimentale contrôlée de 4 régimes scientifiques (PFC §18) :** lors d'une exécution contrôlée de `5` jours simulés (`pdf1_four_regime_science_comparison`), le régime `expressive_only` génère `12` idées narratives décoratives mais **`0` technologie valide, `0` matériau et `0` produit sur le marché (`0,0 %` de validité)** ; à l'inverse, `scientific_autonomous` et `mixed_society` falsifient `10–11` hypothèses à travers `20–22` essais physiques, valident **`8–10` technologies (`100 %` de validité fonctionnelle)**, atteignent `20` adoptants et font évoluer le modèle physique de `v1.0.0` à `v1.2.0`.
2. **Validation longitudinale des 8 dimensions PFC §18.1 (`90 jours` → `300 ans`) :** en Aethelgard (`CS-05`, année `1500`), le moteur atteint **`3 100` événements traçables** (`1 200` RAM + `1 900` archivés), **`1 649` arêtes causales avec `0` lien brisé**, **`0` contradiction biographique** sur l'ensemble des `5` horizons, `795` héritages avec `0` clonage automatique de `SkillLibrary`, `100 %` de *grounding* de l'Historien (`14/14` chroniques en direct avec `command-a`) et un pic mémoire de **`13,91 MB`**.
3. **Ingénierie de production vérifiée en CI :** respect strict des `4` budgets de lignes (`world_server.py 569/600`, `server.py 259/260`, `main.py 175/180`, `web/index.html 1 948/2 000`), streaming **Server-Sent Events** borné (`MAX_CONCURRENT_SSE = 16`, HTTP `429`), persistance SQLite `WAL` sur `300` ans en **`7 328 KB`** (`555,13 ms` en sauvegarde / `226,65 ms` en chargement), matrice CI **Python `3.11–3.13`** et vérification automatisée de l'**empaquetage *wheel* non éditable** en environnement isolé `/tmp`.
4. **Post-mortem forensique de sécurité (Blocs 7, 9 et 18) :** reproduction empirique et remédiation définitive de **14 vulnérabilités et bogues latents dans le Bloc 18** (`2` Critiques, `6` Élevés, `4` Moyens, `2` Faibles) — dont Reflected XSS sur les endpoints SVG + CSP *sandbox*, plantage `sqlite3.IntegrityError` dû à `31` collisions de préfixe sur des noms réels, `19` vecteurs DOM XSS dans `onclick`, contournements SSRF (`::ffff:169.254.169.254`, octal, CRLF), Path Traversal dans `world_loader.py` et dérive de conservation d'énergie cumulée dans le DSL — scellés par **`182/182` tests automatisés au vert**.

---

## 1. Évaluation Expérimentale PFC §18 : Quatre Régimes et Huit Dimensions

### 1.1 Comparaison Contrôlée de 4 Régimes Scientifiques (`pdf1_four_regime_science_comparison`)

Une critique classique adressée aux mondes génératifs pilotés par des LLM (Park et al., 2023) tient au fait que les agents peuvent *discourir* avec éloquence sur des inventions ou des expériences sans aucune conséquence physique, économique ni falsification empirique réelle (*théâtre narratif*). Pour réfuter cette hypothèse de manière mesurable, [`experiments/v2_experiments.py`](../../../experiments/v2_experiments.py) exécute un protocole expérimental à quatre bras à conditions initiales identiques (`5` jours simulés), dont les métriques officielles sont archivées dans [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`cross_cutting_v2_modules.science_4_regimes`) :

![Fig. 1 : Comparaison Empirique de 4 Régimes Scientifiques et Matrice des 8 Dimensions PFC §18.1](images/v2_06_fig01_comparativa_4_regimenes_y_8_dimensiones_pfc.svg)
*Figure 1 : Panneau A : résultats exacts de `pdf1_four_regime_science_comparison` sur les 4 régimes (`control`, `expressive_only`, `scientific_autonomous`, `mixed_society`), illustrant la séparation nette entre génération verbale décorative (`12` idées, `0` technologie) et falsification physique réelle (`10–11` hypothèses falsifiées, `8–10` technologies valides à `100 %`). Panneau B : les 8 dimensions formelles PFC §18.1 mesurées à 300 ans (`CS-05`, année `1500`).*

| Métrique expérimentale (`5` jours simulés) | 1. `control` | 2. `expressive_only` | 3. `scientific_autonomous` | 4. `mixed_society` |
|---|---:|---:|---:|---:|
| **Idées expressives (texte décoratif seul)** | `0` | **`12`** | `0` | `0` |
| **Investigations formelles engagées** | `0` | `0` | `8` | **`10`** |
| **Hypothèses formulées / falsifiées (Popper)** | `0 / 0` | `0 / 0` | `16` / **`10`** | `20` / **`11`** |
| **Essais physiques exécutés (`trials_count`)** | `0` | `0` | **`22`** | `20` |
| **Matériaux émergents validés** | `0` | `0` | `6` | **`9`** |
| **Technologies émergentes validées** | `0` | `0` | `8` | **`10`** |
| **Taux de validité fonctionnelle** | `0,0 %` | `0,0 %` | **`100,0 %`** | **`100,0 %`** |
| **Produits émergents sur `CityResourceMarket`** | `0` | `0` | `8` | **`10`** |
| **Adoptants cumulés (`total_adopters`)** | `0` | `0` | **`20`** | **`20`** |
| **Problèmes distincts résolus (`diversity`)** | `0` | `0` | `5` | **`7`** |
| **Modificateurs de règles DSL actifs / version** | `0` (`v1.0.0`) | `0` (`v1.0.0`) | `2` (**`v1.2.0`**) | `2` (**`v1.2.0`**) |
| **Temps d'exécution (`elapsed_ms`)** | `3 058,23 ms` | `1 871,83 ms` | `2 776,65 ms` | `2 307,55 ms` |

Deux conclusions découlent directement des mesures :

1. **Séparation statistique nette entre rhétorique et science opératoire :** le bras `expressive_only` produit `12` déclarations narratives mais `0` impact sur les matériaux, `0` produit commercialisable et `0` évolution du modèle physique (`v1.0.0`).
2. **Avantage de la diversité sociale (`mixed_society` vs. `scientific_autonomous`) :** associer des agents chercheurs autonomes à des rôles productifs et sociaux hétérogènes augmente de `+25 %` les technologies validées (`8 → 10`), de `+50 %` les matériaux émergents (`6 → 9`) et de `+40 %` la diversité des problèmes résolus (`5 → 7`) en un temps horloge inférieur (`2,31 s` contre `2,78 s`), tout en maintenant `100 %` de calibration scientifique et une falsification empirique authentique (`55 %` d'hypothèses réfutées dans `mixed_society` et `62,5 %` dans `scientific_autonomous`, traduisant la rigueur poppérienne du simulateur physique ; Popper, 1959).

### 1.2 Synthèse Longitudinale des 8 Dimensions PFC §18.1 (`90 jours` → `300 ans`)

Au-delà de l'expérience scientifique de court terme, `WorldHistorian.compute_pfc_history_metrics()` audite les **8 dimensions formelles de qualité historique** (PFC §18.1) sur les cinq horizons d'Aethelgard (`horizons_summary` dans le jeu de données officiel) :

| Dimension PFC §18.1 | `CS-01` (90j · 1200) | `CS-02` (1a · 1201) | `CS-03` (25a · 1225) | `CS-04` (125a · 1325) | `CS-05` (300a · 1500) | Invariant |
|---|---:|---:|---:|---:|---:|---|
| **1. Traçabilité causale** (év. / arêtes / brisées) | `20` / `6` / `0` | `11` / `0` / `0` | `173` / `60` / `0` | `1 153` / `582` / `0` | **`3 100`** (`1 900` arch.) / `1 649` / `0` | ✅ `0` brisée |
| **2. Cohérence biographique** (contradictions) | `0` | `0` | `0` | `0` | `0` | ✅ `0/5` |
| **3. Continuité générationnelle** (hérit. / 0 clon.) | `0` / ✔ | `0` / ✔ | `47` / ✔ | `313` / ✔ | **`795`** / ✔ | ✅ `0` clonage |
| **4. Culture et institutions** (monum. / récits) | `1` / `1` | `0` / `0` | `1` / `1` | `6` / `5` | **`12`** / **`12`** | ✅ Divergence vive |
| **5. Perte et redécouverte** (aut. oubl. / redéc.) | `0` / `0` | `0` / `0` | `0` / `0` | `4` / **`1`** | **`10`** / `0` | ✅ Oubli réaliste |
| **6. Diversité historique** (types / sources) | `8` / `11` | `4` / `7` | `15` / `18` | **`17`** / **`18`** | `15` / `15` | ✅ Multisource |
| **7. Fidélité de l'Historien** (grounding) | `1,00` (`6/6` direct) | `1,00` | `1,00` (`3/3` direct) | `1,00` (`2/2` direct) | `1,00` (`3/3` direct) | ✅ `14/14` PASS |
| **8. Performance et échelle** (temps / pic RAM) | `79,72 s` | `0,16 s` | `19,99 s` | `18,96 s` | `17,57 s` / **`13,91 MB`** | ✅ `< 14 MB` RAM |

*(Note : les durées totales de `CS-01`, `CS-03`, `CS-04` et `CS-05` englobent les rondes en direct vers FreeLLMAPI — dans `CS-01`, il s'agit de `6` chroniques + dialogues duaux, pour `9,48 ms` de compression pure — ; la simulation pure de compression sur `300` ans dans `CS-05` a exigé `15,61 s` sous `tracemalloc` — `52,05 ms/an` — et `3,65 s` hors profileur dans le monde jumeau — `12,18 ms/an` — avec une population maintenue à `260` PNJ actifs.)*

---

## 2. Ingénierie de Production : Budgets, SSE, SQLite 300 Ans et CI Multi-Versions

La robustesse d'un simulateur au long cours dépend tout autant de ses algorithmes cognitifs que de son architecture opérationnelle. La Figure 2 synthétise les quatre sous-systèmes d'ingénierie de production consolidés dans la version `2.0.0`.

![Fig. 2 : Ingénierie de Production — Budgets, SSE, SQLite 300 Ans et CI Wheel](images/v2_06_fig02_arquitectura_produccion_sse_sqlite_ci.svg)
*Figure 2 : Quatre piliers opérationnels vérifiés de `NPC Cognitive Lab v2.0.0` : (1) budgets stricts de lignes sur 4 fichiers critiques, (2) streaming SSE borné et concurrence lock-free, (3) benchmark SQLite WAL sur 300 ans avec `0` perte d'état, et (4) pipeline CI multi-versions Python `3.11–3.13` avec vérification de wheel non éditable.*

### 2.1 Discipline de Modularité et Budgets Stricts de Lignes

Afin de prévenir toute régression vers des fichiers monolithiques ingérables, le dépôt impose des plafonds stricts de lignes vérifiés par tests automatisés ([`tests/test_bloque17_product_polish.py`](../../../tests/test_bloque17_product_polish.py), `test_p6_http_security_headers_and_budgets`) :

| Fichier orchestrateur | Lignes actuelles | Plafond autorisé | Marge | Patron de délégation appliqué |
|---|---:|---:|---:|---|
| [`core/world_server.py`](../../../core/world_server.py) | **`569`** | `600` | `31` lignes (`94,8 %`) | Services extraits vers `core/services/era_world_service.py`, `world_historian.py`, `multiscale_engine.py`, `multi_society_engine.py` |
| [`server.py`](../../../server.py) | **`259`** | `260` | `1` ligne (`99,6 %`) | Tables de routes déclaratives (`GET_*_ROUTES`, `POST_*_ROUTES`) et SSE externalisés dans [`core/api_routes.py`](../../../core/api_routes.py) (`1 703` lignes) |
| [`main.py`](../../../main.py) | **`175`** | `180` | `5` lignes (`97,2 %`) | Commandes CLI (`/chronicle`, `/event`, `/demo`, `/timeskip`, `/science`, etc.) déléguées dans [`core/cli_commands.py`](../../../core/cli_commands.py) |
| [`web/index.html`](../../../web/index.html) | **`1 948`** | `2 000` | `52` lignes (`97,4 %`) | Logique modulaire séparée dans `web/app.js`, `web/historian_studio.js`, `web/cartography_engine.js`, `web/v2_panel.js`, `web/brain_modal.js`, `web/lab_ui.js` |

### 2.2 Streaming Server-Sent Events (`GET /api/v2/stream`) et Maîtrise de la Concurrence

Le panneau d'observabilité en temps réel consomme le flux push **`GET /api/v2/stream`** (`Content-Type: text/event-stream; charset=utf-8`), implémenté dans [`core/api_routes.py`](../../../core/api_routes.py#L765-L806) conformément à la spécification WHATWG Server-Sent Events, assorti de garde-fous explicites de production :

- **Prévention de l'épuisement de threads (DoS) :** un `threading.BoundedSemaphore(MAX_CONCURRENT_SSE)` au quota de **`16`** (`MAX_CONCURRENT_SSE = 16`, ligne 33) rejette par **HTTP `429 Too Many Requests`** toute connexion excédentaire sans bloquer le serveur, et garantit la libération du *slot* dans un bloc `finally` en cas de `BrokenPipeError`, `ConnectionResetError` ou fermeture contrôlée par `max_events`.
- **Isolation de lecture par impulsion :** chaque événement `v2_state` n'acquiert `state_lock` que pendant la construction de l'instantané JSON (`build_v2_stream_event`, `< 1 ms`), le relâchant aussitôt avant l'écriture sur le socket et la pause `interval_ms` (`50–30 000 ms`).
- **CORS configurable et fermeture déterministe :** respecte `NPC_CORS_ORIGIN` (supprimant le `*` figé qui contournait les politiques de déploiement) et définit `Connection: close` avec `handler.close_connection = True` lorsque `max_events > 0` pour les tests et sondes programmatiques.
- **Plafond de charge utile et client LLM *thread-safe* :** toute requête `POST` transite par `parse_json_request_body()` avec un plafond **`MAX_HTTP_BODY_BYTES = 2 MB`** (HTTP `413` en cas de dépassement), tandis que [`core/llm_client.py`](../../../core/llm_client.py#L108) protège sa configuration, sa télémétrie et son *routeur* dual (`command-a` primaire + `command-r7b` rapide) par un `threading.RLock()` interne, le masquage des secrets (`"has_api_key": bool(self.api_key)`), la suppression des balises `<think>...</think>`, un cadencement courtois et un *backoff* sur `HTTP 429` respectant `retryAtMs` (borné à `65 s`). Sur l'exécution longitudinale complète, ce client a atteint **`24/26` (`92,31 %`) appels réussis à `73,6 tok/s`** avec `0` identifiant exposé.

### 2.3 Persistance SQLite `WAL` sur 300 Ans (`CS-05` Aller-Retour)

Le sous-système [`memory/persistence.py`](../../../memory/persistence.py) opère en mode `PRAGMA journal_mode=WAL` avec `PRAGMA foreign_keys=ON` et des clés primaires composites `(agent_name, id)` sur `cortex_memories` et `bitemporal_facts`. Le test aller-retour sur le monde tricentenaire `CS-05` (`sqlite_300y_probe`) a relevé :

| Métrique de persistance (`CS-05`, Année `1500`) | Valeur mesurée | Garantie vérifiée |
|---|---:|---|
| **Taille sur disque de la base SQLite** | **`7 328,0 KB`** (`7,16 MB`) | Stockage compact pour 3 siècles complets |
| **Latence de sauvegarde (`save_world`)** | **`555,13 ms`** | Écriture transactionnelle intègre sans corruption |
| **Latence de chargement (`load_world`)** | **`226,65 ms`** | Restauration en moins d'un quart de seconde |
| **Événements préservés (actifs + archivés)** | **`3 100`** (`1 200 + 1 900`) | `100 %` du graphe causal et de l'archive froide intacts |
| **Population et économie restaurées** | **`260` PNJ · devise `MP`** | Synchronisation complète de `city_market`, du calendrier et de la topologie (`invariant_ok = true`) |

### 2.4 Empaquetage *Wheel* Non Éditable (`pyproject.toml`) et CI Multi-Versions

Le fichier [`pyproject.toml`](../../../pyproject.toml) déclare `npc-cognitive-lab` (`v2.0.0`, `requires-python >= 3.10`, dépendance cœur minimale `numpy>=1.26.0`, extras optionnels `embeddings` et `dev`) et expose deux points d'entrée installables (`npc-lab-server = "server:run_server"` et `npc-lab-cli = "main:main"`), empaquetant explicitement `core/data/*.json`, `web/*` et `worlds/*/*.json` via `setuptools.build_meta` (PEP 517/518/621).

Le flux d'intégration continue dans [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml) enchaîne quatre phases sur **Python `3.11`, `3.12` et `3.13`** (et vérifié localement sur **Python `3.14.3`**) :

```mermaid
flowchart LR
    S1["1. Matrice Python<br/>ubuntu-latest<br/>3.11 · 3.12 · 3.13<br/>pip install -e .[dev]"] --> S2["2. Régression CI<br/>25 suites pytest<br/>Blocs 0–18 + API/CLI<br/>+ Routeur Dual"]
    S2 --> S3["3. Expériences v2<br/>python -m<br/>experiments.v2_experiments<br/>4 Régimes + Jumeaux + DSL"]
    S3 --> S4["4. Wheel Non Éditable<br/>venv /tmp/wheel_verify_venv<br/>pip install . (hors dépôt)<br/>web/ + ≥7 worlds + 8/8 PFC + 1,0"]
```

La Phase 4 joue un rôle déterminant en ingénierie de déploiement : elle crée un environnement virtuel vierge dans `/tmp/wheel_verify_venv`, lance `pip install .` (installation **non éditable** dans `site-packages`), bascule le répertoire courant vers `/tmp` pour rompre toute dépendance accidentelle au dépôt local et vérifie que `server`, `main`, `web/index.html`, `web/historian_studio.js`, au moins `7` paquets de `worlds/`, les `8/8` dimensions de `compute_pfc_history_metrics()` et `grounding_score == 1.0` fonctionnent de façon pleinement autonome.

---

## 3. Post-Mortem Forensique de Sécurité : Défense en Profondeur (Blocs 7, 9 et 18)

Aucun logiciel complexe n'atteint la maturité de production sans audits adversariaux systématiques. Entre le Bloc 7 et le Bloc 18, le projet a mené trois cycles complets d'audit forensique combinant analyse AST, revue ligne par ligne, fuzzing HTTP de types et de valeurs nulles, tests d'injection en direct et tests de migration SQLite inter-époques.

![Architecture de Défense en Profondeur en 6 Anneaux de NPC Cognitive Lab v2.0](images/v2_06_defensa_en_profundidad_y_ci.svg)
*Schéma architectural V2-06 : Modèle de défense en profondeur en 6 anneaux concentriques (Saltzer & Schroeder, 1975), depuis la périphérie HTTP/CSP/DOM jusqu'à l'intégrité transactionnelle des clés composites dans SQLite et la vérification CI non éditable.*

### 3.1 Évolution du Durcissement dans les Blocs 7 et 9 (Fondations)

Avant l'audit intégral du Bloc 18, deux vagues de durcissement ont établi l'assise défensive :

- **Bloc 7 ([`tests/test_bloque7_hardening_and_parity.py`](../../../tests/test_bloque7_hardening_and_parity.py)) :** confinement strict des chemins de `/api/persistence/*` à l'intérieur de `data/` par `os.path.realpath` + `os.path.commonpath` ([`server.py`](../../../server.py#L53-L88)), première barrière anti-SSRF sur la configuration de l'endpoint LLM, plafond anti-DoS `MAX_HTTP_BODY_BYTES = 2 MB`, compactage LRU borné des caches cognitifs, persistance de l'inventaire et des bonus Phase C en SQLite, et élimination des fuites lexicales médiévales dans les époques moderne et future.
- **Bloc 9 ([`tests/test_bloque9_prerelease_v2.py`](../../../tests/test_bloque9_prerelease_v2.py)) :** fuzzing HTTP exhaustif avec charges utiles `null`, listes inattendues et types erronés sur l'ensemble des routes v1/v2 aboutissant à **`0` erreur HTTP `500`**, récupération tolérante de JSON structuré lorsqu'un LLM ajoute de la prose en fin de réponse (*trailing prose*), empaquetage initial dans `pyproject.toml`, synchronisation de `/api/v2/world/reset` et assainissement XSS initial côté frontend.

### 3.2 Post-Mortem Technique du Bloc 18 : 14 Constats Reproduits et Remédiés

Une fois l'ensemble des fonctionnalités du PFC achevées (Blocs 10–17), un audit adversarial approfondi a mis au jour **14 constats réels (`2` Critiques, `6` Élevés, `4` Moyens et `2` Faibles)** reproduits en conditions réelles et intégralement corrigés dans le Bloc 18 avec sa suite dédiée [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py) (`546` lignes, `10` tests forensiques — incluant la régression du mode `continuous` lors de la délibération autonome d'époque découverte dans `CS-05`).

![Fig. 3 : Post-Mortem Forensique du Durcissement de Sécurité (Blocs 7, 9 et 18)](images/v2_06_fig03_postmortem_hardening_bloques_7_9_18.svg)
*Figure 3 : Taxonomie de sévérité des 14 constats du Bloc 18 (`14/14` remédiés) et matrice forensique opposant les vecteurs reproduits à leurs mesures d'atténuation permanentes dans le code et les tests.*

#### Entonnoir d'Inspection HTTP et de Concurrence Durci

```mermaid
flowchart TD
    REQ["Requête HTTP entrante<br/>(GET / POST)"] --> B1{"POST : taille <= 2 MB<br/>et JSON valide ?"}
    B1 -- "Non" --> E413["HTTP 400 / 413<br/>Rejet immédiat"]
    B1 -- "Oui / GET" --> B2{"Endpoint SVG<br/>(/avatar, /location/image) ?"}
    B2 -- "Oui" --> SVG["C1 : _safe_svg_token(hash)<br/>+ CSP default-src 'none'; sandbox<br/>+ X-Content-Type-Options: nosniff"]
    B2 -- "Non" --> B3{"URL LLM ou chemin disque<br/>(/llm/config, /persistence, loader) ?"}
    B3 -- "Oui" --> SSRF["H2/H3 : rejet CRLF/octal/0.0.0.0<br/>unwrap IPv4-mapped IPv6 + check DNS<br/>commonpath(realpath) dans worlds/ et data/"]
    B3 -- "Non" --> B4{"Streaming SSE<br/>(/api/v2/stream) ?"}
    B4 -- "Oui" --> SSE["H6 : BoundedSemaphore(16)<br/>HTTP 429 si saturé + NPC_CORS_ORIGIN"]
    B4 -- "Non" --> B5{"Route E/S LLM<br/>(chat, /chronicle?use_llm) ?"}
    B5 -- "Oui" --> UNL["H4/M1 : Phase 1 instantané sous lock<br/>Phase 2 sans state_lock + LMBionicClient RLock"]
    B5 -- "Non" --> LCK["Route LOCKED sous state_lock<br/>+ validateurs _parse_int/_parse_float"]
```

#### Cas Critique `C1` — Reflected XSS sur les Endpoints SVG (`CWE-79`)
- **Vecteur reproduit :** `GET /api/avatar?npc="><script>alert(1)</script><g x="` et `GET /api/location/image?id=...` renvoyaient HTTP `200` avec `Content-Type: image/svg+xml` en interpolant directement le paramètre non échappé dans des attributs `id="grad_{name}_{seed}"` sans en-tête CSP.
- **Remédiation définitive :** [`core/visual_assets.py`](../../../core/visual_assets.py#L30-L31) remplace toute interpolation d'entrée utilisateur dans les identifiants SVG par `_safe_svg_token("grad"|"clip"|"bg"|"c", seed)` (empreinte strictement alphanumérique), et [`server.py`](../../../server.py#L134-L141) ajoute dans `_send_svg_response()` la politique stricte `Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; sandbox`, accompagnée de `X-Content-Type-Options: nosniff` et `X-Frame-Options: SAMEORIGIN` sur toutes les réponses (W3C CSP Level 3).

#### Cas Critique `C2` — Plantage `sqlite3.IntegrityError` par Collisions de Préfixe sur des Noms Réels
- **Cause racine identifiée :** `VanguardCognitiveCortex` générait les identifiants en tronquant le nom de l'agent à `[:3]` (`mem_mir_bac_0001`) et `BiTemporalMemoryStore` à `[:4]` (`fact_dra._0001`), tandis que les tables SQLite `cortex_memories` et `bitemporal_facts` utilisaient une clé globale `id TEXT PRIMARY KEY`. Un audit du catalogue réel a révélé **`31` groupes de collision réelle en Aethelgard** (`Mira`/`Mirabel`, `Silas`/`Silverio`/`Silvano`, `Dorian`/`Dorotea`, `Callum`/`Calixto`, `Tariq`/`Tarik`, etc.) et `1` dans `contemporary_2026` (`Dra. Elena Rivas`/`Dra. Nadia Benítez`). De surcroît, restaurer `_item_counter` au moyen de `COUNT(*)` provoquait des collisions silencieuses après un élagage préalable.
- **Remédiation non destructive :** migration automatique de schéma dans [`memory/persistence.py`](../../../memory/persistence.py#L156-L255) vers **`PRIMARY KEY (agent_name, id)`** préservant intégralement les bases existantes, empreinte déterministe sur `6` caractères du nom complet pour les nouveaux identifiants et récupération du véritable suffixe entier maximal au chargement :

```mermaid
sequenceDiagram
    autonumber
    participant DB as "SQLite legacy (id TEXT PRIMARY KEY)"
    participant Mig as "persistence.py (_init_db)"
    participant Cortex as "CognitiveCortex / BiTemporal"

    Mig->>DB: PRAGMA table_info(cortex_memories) + bitemporal_facts
    alt Ancien schéma (PK simple sur id)
        Mig->>DB: CREATE TABLE *_v2 (..., PRIMARY KEY (agent_name, id))
        Mig->>DB: INSERT OR IGNORE INTO *_v2 SELECT * FROM *
        Mig->>DB: DROP TABLE * + ALTER TABLE *_v2 RENAME TO *
    end
    Cortex->>Cortex: IDs avec hash stable de 6 car. du nom complet
    Cortex->>DB: save_world(Mira + Mirabel + 31 groupes de collision) -> 0 IntegrityError
    Mig->>Cortex: load_world() -> restaure _item_counter = max(suffixe_entier_réel)
```

#### Récapitulatif Complet des Constats Élevés (`H1–H6`), Moyens (`M1–M4`) et Faibles (`L1–L2`)

| ID | CWE / Classe | Vulnérabilité / Bogue reproduit avant le Bloc 18 | Remédiation vérifiée dans le code et les tests |
|---|---|---|---|
| **`H1`** | `CWE-79` DOM XSS | `19` gestionnaires `onclick="fn('${esc(val)}')"` dans `web/*.js` cassaient sur les apostrophes (`O'Brien`) et autorisaient une exécution JS (`');alert(1)//`) ; `brain_modal.js` injectait `innerHTML` sans échappement ; `historian_studio.js` tronquait après échappement | Migration intégrale vers des attributs HTML sûrs `data-*` (`this.dataset.*` / `this.getAttribute('data-eid')`), échappement complet par `_bmEsc()` et troncature préalable à l'échappement |
| **`H2`** | `CWE-918` / `CWE-113` | `_validate_llm_endpoint_url()` acceptait CRLF (`\r\n`), `0.0.0.0`, `[::]`, les fragments `#`, l'IPv4 mappée en IPv6 (`[::ffff:169.254.169.254]`), le point final FQDN (`metadata.google.internal.`), l'IP décimale (`2852039166`) et octale (`0177.0.0.1`) | Durcissement complet dans [`core/api_routes.py`](../../../core/api_routes.py#L102-L179) : rejet des caractères de contrôle/identifiants/fragments, blocage des notations numériques non canoniques, déballage `ip.ipv4_mapped`, blocage des métadonnées cloud et contrôle DNS en mode distant |
| **`H3`** | `CWE-22` Path Traversal | `load_world_package('../eras/future_2500')` lisait des fichiers JSON arbitraires hors de `worlds/` | Rejet explicite de `/`, `\`, `..`, NUL et des chemins absolus + contrôle `os.path.commonpath([realpath(cand), realpath(worlds_dir)])` dans [`core/world_loader.py`](../../../core/world_loader.py#L179) |
| **`H4`** | Concurrence / Bogue | `WorldHistorian` invoquait `llm.generate_response()` (inexistante sur `LMBionicClient`) et `/api/v2/chronicle` retenait `state_lock` durant toute l'inférence HTTP | Implémentation de [`LMBionicClient.generate_response()`](../../../core/llm_client.py#L504) + découplage en 2 phases `polish_chronicle_unlocked()` dans [`core/api_routes.py`](../../../core/api_routes.py#L565-L626) |
| **`H5`** | Intégrité d'état | Charger un SQLite de `future_2500` (`48×200`, `CS`, biome étendu) sur un serveur médiéval laissait `MP`, `harina`/`trigo`, le calendrier `96×365` et perdait les biomes dynamiques | Synchronisation complète de `city_market`, `ticks_per_day`, `days_per_year` et `topology.to_dict()` lors de la sauvegarde et de la restauration dans [`memory/persistence.py`](../../../memory/persistence.py) |
| **`H6`** | `CWE-400` DoS / CORS | `stream_v2_sse` envoyait `Access-Control-Allow-Origin: *` en ignorant `NPC_CORS_ORIGIN` et autorisait un nombre illimité de connexions SSE simultanées | Application de `NPC_CORS_ORIGIN` + `BoundedSemaphore(16)` répondant HTTP `429` avec libération garantie dans `finally` ([`core/api_routes.py`](../../../core/api_routes.py#L765-L806)) |
| **`M1`** | `CWE-362` Race Cond. | `_post_chat_say`/`_whisper` (`UNLOCKED`) lisaient `ws.locations`/`ws.npcs` sans verrou ; `LMBionicClient` mutait les métriques sans synchronisation | Résolution des valeurs par défaut sous `ws.state_lock` et `threading.RLock()` interne dans [`core/llm_client.py`](../../../core/llm_client.py#L108) |
| **`M2`** | Validation / Physique DSL | Des charges malformées provoquaient HTTP `500` sur `/api/v2/rules/propose` ; deux règles `1,08×` empilées sur une efficacité de `0,88` produisaient `1.026 > 1.0` ; `multiscale/advance` acceptait `bool` | Validation défensive des types/finitude et vérification du produit cumulé dans [`core/world_rules_dsl.py`](../../../core/world_rules_dsl.py#L262) (`1.026 > 1.0` rejeté dans `dsl_sandbox_audit`) ; migration vers `_parse_int()` |
| **`M3`** | Logique multi-époques / Gate | `configure_demography` imposait un plancher médiéval de `210` ; `_YEAR_RE` manquait `"en 2999"` ; `generate_biography("   ")` levait `IndexError` | Plancher dynamique `max(10, len(self.npcs))`, `_YEAR_RE` étendu (bloquant `2999` lors du test adversarial) et garde contre les chaînes vides |
| **`M4`** | DoS local CLI | `/timeskip 99999 century` bloquait le processus en simulant près de `10` millions d'années ; `"--5"` cassait l'analyse syntaxique | Bornes supérieures alignées sur l'API REST (`years <= 200`, `decades <= 20`) et analyse sûre dans [`core/cli_commands.py`](../../../core/cli_commands.py) |
| **`L1–L2`** | Qualité / UI | `2` branches dupliquées inaccessibles dans les coiffes SVG (`visual_assets.py`) et `11` identifiants DOM orphelins dans `web/*.js` | Coiffes restaurées et références DOM synchronisées avec `web/index.html` (`hud-tick-counter`) |

---

## 4. Suite de Non-Régression (`182/182` PASS) et Passerelle vers la Partie II

L'ensemble de la vérification automatisée couvre **`35` fichiers de tests dans `tests/`**, totalisant **`182` cas `pytest` au vert** :

- **`172` tests dans le bloc principal** (Blocs `0–18`, architecture backend, modularisation, API/CLI v2, routeur dual LLM, sécurité et non-régression).
- **`7` tests ONNX / plongements sémantiques** exécutés dans un processus dédié ([`tests/test_phase2_research.py`](../../../tests/test_phase2_research.py)).
- **`3` tests ONNX de santé, justice et évaluation** exécutés dans un processus dédié ([`tests/test_phase8_health_justice_and_eval.py`](../../../tests/test_phase8_health_justice_and_eval.py)).

Cet article clôt et audite intégralement la **Partie I — Architecture et Fondements de NPC Cognitive Lab v2 (`6/6`)**. À partir d'ici, la **Partie II — Sous-Série d'Études de Cas Longitudinales sur Aethelgard ([`CS-00` à `CS-05`](estudios_longitudinales/README.md))** soumet précisément ce moteur vérifié à six volets expérimentaux dédiés (`T = 0`, `90 jours` vs. Série V1, `1 an`, `25 ans`, `125 ans` et `300 ans` + Mondes Jumeaux), analysant en profondeur la dynamique démographique, économique, scientifique et narrative émergente sur des données empiriques complètes.

---

## 5. Traçabilité Directe vers le Code Source, la CI et les Suites de Tests

| Domaine | Fichiers audités dans le dépôt |
|---|---|
| **Évaluation 4 Régimes et Benchmark Longitudinal** | [`experiments/v2_experiments.py`](../../../experiments/v2_experiments.py) · [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) |
| **Métriques Formelles PFC §18.1** | [`core/world_historian.py`](../../../core/world_historian.py#L1048-L1205) (`compute_pfc_history_metrics`) |
| **Serveur HTTP, CSP SVG et Confinement `data/`** | [`server.py`](../../../server.py) (`259/260` lignes) · [`core/visual_assets.py`](../../../core/visual_assets.py#L30-L31) |
| **SSE Borné, SSRF/CRLF et Routes Lock-Free** | [`core/api_routes.py`](../../../core/api_routes.py#L32-L179) · [`core/api_routes.py`](../../../core/api_routes.py#L765-L806) · [`core/world_loader.py`](../../../core/world_loader.py#L179) |
| **Persistance SQLite WAL et PK Composite** | [`memory/persistence.py`](../../../memory/persistence.py#L93-L266) · [`memory/cognitive_cortex.py`](../../../memory/cognitive_cortex.py) · [`memory/bi_temporal.py`](../../../memory/bi_temporal.py) |
| **Client LLM Dual, `RLock` et Masquage Bearer** | [`core/llm_client.py`](../../../core/llm_client.py#L90-L325) · [`core/llm_client.py`](../../../core/llm_client.py#L504-L570) |
| **Conservation Cumulée DSL** | [`core/world_rules_dsl.py`](../../../core/world_rules_dsl.py#L205-L275) |
| **Empaquetage Wheel et CI Multi-Versions** | [`pyproject.toml`](../../../pyproject.toml) · [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml) |
| **Suites de Durcissement et Clôture (`B7`, `B9`, `B17`, `B18`)** | [`tests/test_bloque7_hardening_and_parity.py`](../../../tests/test_bloque7_hardening_and_parity.py) · [`tests/test_bloque9_prerelease_v2.py`](../../../tests/test_bloque9_prerelease_v2.py) · [`tests/test_bloque17_product_polish.py`](../../../tests/test_bloque17_product_polish.py) · [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py) |

---

## 6. Références Scientifiques, Normes de Sécurité et Ingénierie

1. **Popper, K. R. (1959).** *The Logic of Scientific Discovery* (Falsificationnisme empirique comme critère de démarcation scientifique). Hutchinson, Londres.
2. **Saltzer, J. H., & Schroeder, M. D. (1975).** *The Protection of Information in Computer Systems* (Principes de moindre privilège, médiation complète et défense en profondeur). Proceedings of the IEEE, 63(9), 1278–1308. [https://doi.org/10.1109/PROC.1975.9939](https://doi.org/10.1109/PROC.1975.9939)
3. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
4. **Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. [https://arxiv.org/abs/2502.08691](https://arxiv.org/abs/2502.08691)
5. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization*. arXiv:2411.00114. [https://arxiv.org/abs/2411.00114](https://arxiv.org/abs/2411.00114)
6. **OWASP Foundation (2024).** *OWASP Application Security Verification Standard (ASVS) v4.0.3*. [https://owasp.org/www-project-application-security-verification-standard/](https://owasp.org/www-project-application-security-verification-standard/)
7. **OWASP Foundation (2024).** *Server-Side Request Forgery (SSRF) Prevention Cheat Sheet*. [https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
8. **OWASP Foundation (2024).** *DOM based XSS Prevention Cheat Sheet & Content Security Policy Cheat Sheet*. [https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
9. **W3C (2024).** *Content Security Policy Level 3 — W3C Working Draft* (Isolement `default-src 'none'; sandbox` pour documents SVG). [https://www.w3.org/TR/CSP3/](https://www.w3.org/TR/CSP3/)
10. **MITRE Corporation (2024).** *CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')*. [https://cwe.mitre.org/data/definitions/79.html](https://cwe.mitre.org/data/definitions/79.html)
11. **MITRE Corporation (2024).** *CWE-918: Server-Side Request Forgery (SSRF)* & *CWE-113: HTTP Response/Request Splitting (CRLF Injection)*. [https://cwe.mitre.org/data/definitions/918.html](https://cwe.mitre.org/data/definitions/918.html)
12. **MITRE Corporation (2024).** *CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')*. [https://cwe.mitre.org/data/definitions/22.html](https://cwe.mitre.org/data/definitions/22.html)
13. **MITRE Corporation (2024).** *CWE-400: Uncontrolled Resource Consumption* & *CWE-362: Concurrent Execution using Shared Resource with Improper Synchronization ('Race Condition')*. [https://cwe.mitre.org/data/definitions/400.html](https://cwe.mitre.org/data/definitions/400.html)
14. **WHATWG (2024).** *HTML Living Standard — §9.2 Server-Sent Events (`text/event-stream`)*. [https://html.spec.whatwg.org/multipage/server-sent-events.html](https://html.spec.whatwg.org/multipage/server-sent-events.html)
15. **Hipp, D. R. / SQLite Consortium (2024).** *Write-Ahead Logging (`PRAGMA journal_mode=WAL`) & Foreign Key Support (`PRAGMA foreign_keys=ON`)*. [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
16. **Python Packaging Authority (PyPA) (2020–2024).** *PEP 517 (Build-System Independent Builds), PEP 518 (`pyproject.toml`) & PEP 621 (Storing Project Metadata in `pyproject.toml`)*. [https://peps.python.org/pep-0621/](https://peps.python.org/pep-0621/)
17. **Fowler, M. (2006 / 2024).** *Continuous Integration* (Vérification automatisée multi-versions et empaquetage reproductible). [https://martinfowler.com/articles/continuousIntegration.html](https://martinfowler.com/articles/continuousIntegration.html)
18. **Zeller, A., Gopinath, R., Böhme, M., Fraser, G., & Holler, C. (2023).** *The Fuzzing Book: Tools and Techniques for Generating Software Tests*. CISPA Helmholtz Center for Information Security. [https://www.fuzzingbook.org/](https://www.fuzzingbook.org/)
19. **IETF (2022).** *RFC 9110: HTTP Semantics* (En-têtes de sécurité, codes `413`/`429` et validation syntaxique stricte). [https://www.rfc-editor.org/rfc/rfc9110](https://www.rfc-editor.org/rfc/rfc9110)
20. **NIST (2022).** *Secure Software Development Framework (SSDF) Version 1.1 (NIST SP 800-218)*. National Institute of Standards and Technology. [https://doi.org/10.6028/NIST.SP.800-218](https://doi.org/10.6028/NIST.SP.800-218)

---

[⬅️ V2-05 : L'Historien du Monde (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🏠 Index Série V2](README.md) · [▶️ CS-00 : Protocole de Base (T=0)](estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [⏳ Partie II : Études Longitudinales](estudios_longitudinales/README.md) · [📚 README Principal](../../../README.fr.md)
