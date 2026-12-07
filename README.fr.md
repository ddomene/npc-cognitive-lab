<div align="center">

# 🧠 NPC Cognitive Lab — Moteur Multi-Époques v2.0 (Aethelgard & Au-delà)

**Laboratoire Scientifique de Civilisations Autonomes, d'Invention Ouverte et d'Histoire Générationnelle à Mémoire Découplée**

🌐 **Langue :** [🇪🇸 Español](README.md) · [🇬🇧 English](README.en.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](README.de.md)

[![Visites](https://visitor-badge.laobi.icu/badge?page_id=npc-cognitive-lab-aethelgard-v40&left_text=Visites)](https://visitor-badge.laobi.icu)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)
[![Tests](https://img.shields.io/badge/Pytest-117%2B%20PASS-22c55e)](tests/)
[![Benchmarks](https://img.shields.io/badge/Benchmarks%20v1-20%2F20%20PASS-0ea5e9)](experiments/benchmarks/)
[![Expériences v2](https://img.shields.io/badge/Exp%C3%A9riences%20v2-2%2F2%20PASS-f59e0b)](experiments/v2_experiments.py)
[![Articles](https://img.shields.io/badge/Articles%20Scientifiques-12%20Articles%20(ES%2FEN%2FFR%2FDE)-22c55e)](docs/articles/fr/README.md)
[![LLM](https://img.shields.io/badge/LLM%20Local-Routeur%20Dual%20(Gemma%204%20%2B%20LFM3)-a855f7)](core/llm_client.py)

</div>

---

## 🚀 Nouveautés du Moteur v2.0 (Blocs 0–8)

* **Moteur Multi-Époques Découplé (`core/era_engine.py`) :** 4 époques JSON (`antiquity_100ce`, `aethelgard_medieval`, `contemporary_2026`, `future_2500`) avec monnaies, calendriers, factions et profils de transport propres.
* **Science & Invention Autonome Ouverte (`core/open_invention_generator.py`, `core/science_autonomy.py`) :** sans arbre technologique figé ; découverte récursive de matériaux, graphes de machines à ports typés, évolution `v1 → v2 → v3`, obsolescence économique et adoption active par les PNJ.
* **Histoire Causale, Continuité en 7 Couches & Multi-Échelle (`core/world_history.py`, `core/multiscale_engine.py`) :** démographie durable sur plusieurs siècles, transitions non déterministes par distance évolutive, DSL physique en bac à sable et **Commerce/Diplomatie Multi-Sociétés**.
* **Observabilité Web v2, Comparateur de Graines & SSE (`/api/v2/*`) :** lignages `v1 → v2 → v3`, comparateur de civilisations (`/api/v2/compare_seeds`), flux temps réel SSE (`/api/v2/stream`), fidélité SQLite inter-époques et durcissement XSS/SSRF/DoS.

---

## 🎯 Présentation Générale

**NPC Cognitive Lab (Aethelgard v40)** est une plateforme expérimentale *local-first* démontrant comment des personnages non-joueurs (PNJ) dotés d'une **mémoire cognitive découplée du LLM** maintiennent une cohérence biographique, sociale, économique et politique sur **plusieurs mois simulés (91+ jours)** en ne consommant que **~565 jetons par requête** (soit **98,9 % d'économie de jetons** par rapport à l'injection de l'historique complet), sans perte de mémoire et sur du matériel grand public.

Le monde vivant d'**Aethelgard** réunit :
* **205 PNJ organiques** avec identité fixe, psyché profonde (rêves, aspirations existentielles, peurs rationnelles, phobies irrationnelles), affect **PAD** (*Pleasure–Arousal–Dominance*), 9 pulsions homéostatiques **D2A** et rythmes circadiens diurnes/nocturnes.
* **20 biomes**, **30 passages inter-biomes** sensibles aux microclimats en temps réel, **162 lieux** (publics, commerciaux et privés avec contrôle d'accès) et **100 parcelles constructibles**.
* **Persistance SQLite complète + export JSON** (`data/aethelgard.db`) reproductible.
* **Interface Web Interactive** dotée d'un Atlas Cartographique 2D panoramique, d'un *Brain Inspector* en temps réel (graphes épistémique/épisodique sur Canvas, éditeur Core Memory, faits bi-temporels, Cognitive Seeding), d'un Observatoire Circadien et du Laboratoire Scientifique Phases 2–8.

---

## 🏗️ Architecture Cognitive et Modules (Phases 1–8)

### 1. Cortex de Mémoire Découplé (`memory/`)
* **6 modalités structurées (`VanguardCognitiveCortex`) :** `EVENT`, `DIALOGUE`, `FACT`, `REFLECTION`, `SKILL`, `ARCHIVAL`.
* **Mémoire Bi-Temporelle (`bi_temporal.py`) :** requêtes exactes à un instant donné (`as_of(tick)`) et invalidation non destructive lorsque l'état du monde évolue.
* **Core Memory auto-éditable (`core_memory.py`, `memory_tools.py`) :** blocs persistants `<persona>`, `<human>`, `<active_task>`, `<scratchpad>` et `<skills>` mis à jour de façon autonome par l'agent via `<memory_ops>`.
* **Recherche Hybride RRF à 5 Canaux (`embeddings.py`) :** *Reciprocal Rank Fusion* combinant :
  1. Similarité vectorielle dense (**ONNX CPU 384d** `paraphrase-multilingual-MiniLM-L12-v2` via `fastembed`, avec repli automatique sur une projection dense NumPy 256d).
  2. **Okapi BM25** avec normalisation et racinisation en cache (`@lru_cache`).
  3. **Spreading Activation** multi-sauts sur le graphe d'entités et de relations.
  4. Décroissance temporelle (*recency*) et congruence affective **PAD**, enrichies de liens associatifs rétrospectifs **A-MEM**.
* **Fast Decision Gate (`core/decision_gating.py`) :** résout les requêtes factuelles, compétences procédurales et limites éthiques en **< 1 ms et 0 jeton**, n'escaladant vers le LLM que pour les échanges ouverts ou délibératifs.
* **Ingestion Documentaire en 4 couches (`knowledge_ingestion.py`) & Consolidation Nocturne (`dreaming.py`) :** la lecture d'un traité extrait des triplets sémantiques, compile des compétences exécutables (`ExecutableSkill` style *Voyager*), archive le texte, enrichit l'offre réelle sur le marché et consolide la maîtrise durant le sommeil.

### 2. Autonomie, Économie, Politique, Parenté et Ordre Civique (`core/`)
* **Autonomie D2A + Utility GOAP + HTN + ExpeL/Reflexion (`autonomy_engine.py`, `planner.py`, `experiential_learning.py`) :** évaluation dynamique de 9 objectifs concurrents, distillation de leçons pratiques après succès/échecs et **Cognitive LOD (Tiers 1–3)** sur l'ensemble des 205 PNJ.
* **Économie Territoriale et Gouvernance Émergente (`governance_engine.py`, `agency_tools.py`, `resource_market.py`) :** 4 factions politiques, coupures climatiques couplées à la pénurie et aux prix du marché, commerce bilatéral PNJ↔PNJ, contrats formels, prêts à échéance, financement autonome de chantiers communaux et assemblées législatives à vote rationnel (impôts, droits de douane, subventions, plafonds de prix et boycotts guildiens).
* **Famille, Démographie, Liens Sociaux et Secrets (`kinship_engine.py`, `social_bonds_engine.py`, `secrets_and_drama_engine.py`) :** généalogie réelle sur 3 générations (parents, enfants, fratries, grands-parents, petits-enfants, oncles/tantes, neveux/nièces, cousins, belle-famille), contrôle anti-consanguinité, mariages/divorces bi-temporels, naissances dynamiques de nouveaux PNJ (modes `lab` et `realistic` avec mortalité/héritage optionnels), mentorat avec clonage réel de *skills*, liaisons extraconjugales pilotées par une **Théorie de l'Esprit du 2ᵉ ordre** (témoins, fuites sélectives, révélation) et festivals saisonniers.
* **Santé et Justice Régionale (`health_justice_engine.py`) :** guérisseuses autonomes diagnostiquant et soignant les affections + gardes enquêtant sur les plaintes, percevant les amendes pour la trésorerie communale et appliquant des détentions temporaires.

### 3. Routeur Dual de LLM Local (`core/llm_client.py`)
* Compatible avec **LM Studio** (ou tout serveur local compatible OpenAI sur `http://localhost:1234/v1`).
* Routage automatique selon le type de tâche :
  * **Modèle Primaire** (ex. `google/gemma-4-e2b`) : dialogue principal, chuchotements ToM et délibération Système 2.
  * **Modèle Rapide** (ex. `lfm3-1.7b`) : intervenants secondaires, dialogues spontanés PNJ↔PNJ, *dreaming*, réflexions ExpeL et extractions JSON structurées (~4× plus rapide sur CPU).
* **Anti-thrashing natif :** interroge `/api/v0/models` pour détecter les modèles réellement chargés en RAM (`state == "loaded"`) et éviter les chargements/déchargements disque répétés. Repli transparent sur le moteur heuristique cognitif hors ligne.

---

## 📊 Résultats Empiriques Vérifiés

### Évaluation Comparative Multi-Horizons à 91 Jours (`data/comparative_eval_report.json`)
Comparaison reproductible sur 12 requêtes transversales (rappel épisodique long terme, alertes 0-jeton, compétences issues de traités, requêtes bi-temporelles `as_of`, lois d'assemblée, parenté, secrets ToM 2ᵉ ordre et santé/justice) :

| Horizon | Cortex Découplé v40 (Réussite) | Jetons/Requête (v40) | Full-History 4K (Réussite) | Full-History 8K (Réussite) | Historique Brut (Jetons) | Économie de Jetons |
|---|---:|---:|---:|---:|---:|---:|
| **Jour 1** (`T-166`) | **12/12 (100 %)** | 513,8 | 8/12 (67 %) | 8/12 (67 %) | 1 180,3 | **56,5 %** |
| **Jour 7** (`T-742`) | **12/12 (100 %)** | 542,9 | 3/12 (25 %) | 8/12 (67 %) | 4 448,5 | **87,8 %** |
| **Jour 14** (`T-1414`) | **12/12 (100 %)** | 556,2 | 3/12 (25 %) | 6/12 (50 %) | 8 271,6 | **93,3 %** |
| **Jour 30** (`T-2950`) | **12/12 (100 %)** | 563,5 | 4/12 (33 %) | 4/12 (33 %) | 17 044,9 | **96,7 %** |
| **Jour 91** (`T-8806`) | **12/12 (100 %)** | **564,9** | 3/12 (25 %) | 3/12 (25 %) | 50 359,2 | **98,9 %** |

### Performances et Qualité d'Ingénierie
* **Simulation 205 PNJ (480 ticks = 5 jours) :** `1,14 ms/tick` en population de base et **`4,7–5,8 ms/tick`** avec agents hydratés + marché territorial + Phases 1–8 actives (~42 Mo RAM).
* **Concurrence HTTP non bloquante :** les E/S réseau vers le LLM local s'exécutent hors du `state_lock` global, gardant les lectures web fluides pendant les générations longues.
* **Vérification automatisée :** **67/67 tests `pytest` validés** (`14` modules) et **20/20 benchmarks scientifiques PASS**.

---

## 📚 Série d'Articles Scientifiques

Documentation scientifique approfondie du projet (**intégralement localisée en 4 langues : [🇪🇸 Español](docs/articles/README.md) · [🇬🇧 English](docs/articles/en/README.md) · 🇫🇷 Français · [🇩🇪 Deutsch](docs/articles/de/README.md)**), accompagnée de figures vectorielles SVG traduites issues des données réelles du simulateur, de diagrammes d'architecture, d'une traçabilité exacte vers le code source et d'une bibliographie complète en fin de chaque article ([voir l'index complet en français](docs/articles/fr/README.md)) :

| # | Article | Portée Principale | Statut |
|---:|---|---|---|
| **01** | [**Introduction : Architecture Cognitive Découplée pour Mondes Vivants à Grande Échelle (Aethelgard v40)**](docs/articles/fr/01_introduccion_arquitectura_cognitiva_desacoplada.md) | Problème de l'amnésie stochastique, vue d'ensemble en 5 couches, topologie 20 biomes / 205 PNJ, résultats empiriques à 91 jours (98,9 % d'économie de jetons), optimisation et ingénierie modulaire + 30 références scientifiques. | ✅ Publié |
| **02** | [**Cortex 6-Modal, Stockage Bi-Temporel, Core Memory et Recherche Hybride RRF à 5 Canaux**](docs/articles/fr/02_cortex_6modal_bitemporal_core_memory_rrf.md) | `VanguardCognitiveCortex`, `as_of(tick)`, `<memory_ops>` (Letta), ONNX 384d + BM25 + Spreading Activation + A-MEM, *Dreaming*, ablation 5-graines (`0,9038`) et LongMemEval (`19/20`) + 34 références. | ✅ Publié |
| **03** | [**Fast Decision Gating (<1 ms), Système 1/Système 2 et Routage Dual de LLM Local**](docs/articles/fr/03_fast_decision_gating_sistema12_enrutador_dual_llm.md) | `FastDecisionGate` (`p50=0,045 ms`, `0 tok`), E/S *lock-free*, `reasoning_effort="none"`, simulation appariée 90 jours (Run 1 vs. Run 2 vs. Sans LLM) et test en direct `Gemma 4` (`4/4` vs. `0/4`) + 27 références. | ✅ Publié |
| **04** | [**Autonomie D2A, Utility GOAP, HTN, ExpeL/Reflexion, Dreaming et Passage à l'Échelle CogLOD**](docs/articles/fr/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) | 9 pulsions D2A (`72h`), 9 objectifs GOAP + 7 archétypes phobiques, HTN (`5/5`), étude→marché→maîtrise anti-inflation (`12j`), *Dreaming* (`30j`) et `CogLOD` + cache (`78,43%`, **`19,54×`**) + 8 SVG, 4 Mermaid et 34 références. | ✅ Publié |
| **05** | [**Société Émergente : Économie Territoriale, Gouvernance, Parenté 3G, Secrets ToM 2ᵉ Ordre et Santé/Justice**](docs/articles/fr/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) | Climat→marché (`7j`, `−29,7%` pic), 4 factions + parlement `6×8`, réputation 5 niveaux + crédit `0%`/`10%`, généalogie 3G + démographie `3` ans, liens 5D (`78→603`), népotisme, mentorat *Voyager* (`65%`), ToM *Sally–Anne*, santé (`6`) et justice (`18`) · `8/8` PASS + 10 SVG, 5 Mermaid et 36 références. | ✅ Publié |
| **06** | [**Évaluation Expérimentale à 91 Jours, 20 Benchmarks Scientifiques, Runs 90 Jours, Profilage et Reproductibilité**](docs/articles/fr/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) | **Article Phare (6/6) :** `91j` (`12/12`, **`98,9%`** économie), `20/20` benchmarks, *LongMemEval* `19/20` + ablation 5 graines, `90j` Run 1 vs. Run 2 (`4/4` vs. `0/4` direct), `cProfile` (`3,39 ms/t`), `tracemalloc` (`4,02 Mo`), `SQLite WAL` `30j` (`1,64 Mo`), `67` tests & feuille de route `v41–v45` + **12 SVG, 7 Mermaid & 44 réfs**. | ✅ Publié |

> 🌹 **Sous-série d'Études de Cas Avancées à 90 Jours (`6/6`) · [Le Salon des Roses (`casa_meretrices`, Cognitive Seeding)](docs/articles/fr/salon_de_las_rosas/README.md) :** [00 Étude Maître de la Salle](docs/articles/fr/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [01 Madame Margot](docs/articles/fr/salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · [02 Rosalía (Corte Real 21)](docs/articles/fr/salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · [03 Celina (Divergence Itinérante)](docs/articles/fr/salon_de_las_rosas/03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) · [04 Viviana (Bouclier Acoustique)](docs/articles/fr/salon_de_las_rosas/04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) · [05 Mirabel (Thé au Jasmin)](docs/articles/fr/salon_de_las_rosas/05_mirabel_danza_confidencias_y_cronica_90dias.md) — `15/15` (`100 %`) rappel sémantique direct sous `Gemma 4 E2B` (`-73,0 %` tokens) vs. `4/15` (`26,7 %`) pour *Full-History 4K* (`6` couvertures PNG + `21` SVG traduits).

---

## 📁 Structure Modulaire du Projet

```text
NPC/
├── server.py                     # Serveur HTTP/REST (dispatch O(1) + verrouillage fin + sécurité chemins)
├── main.py                       # Console CLI interactive (dispatch O(1) via core/cli_commands.py)
├── inspect_brain.py              # Inspecteur CLI rapide de l'état cognitif par PNJ
├── requirements.txt              # Dépendances reproductibles (Python 3.10+)
├── docs/
│   └── articles/                 # 12 articles scientifiques en 4 langues (ES/EN/FR/DE) + 264 SVG/12 PNG
├── core/
│   ├── world_server.py           # Façade WorldServer (délègue vers core/services/)
│   ├── api_routes.py             # Tables explicites de routes REST (36 GET + 36 POST)
│   ├── cli_commands.py           # Table des commandes CLI (CLI_COMMAND_HANDLERS)
│   ├── world_catalog.py          # Chargeur des 20 biomes, 162 lieux, 100 parcelles et 205 PNJ
│   ├── data/
│   │   └── world_catalog_npcs.json  # Catalogue JSON isolé des 205 PNJ organiques
│   ├── services/                 # Services cohésifs extraits de WorldServer
│   │   ├── chat_service.py
│   │   ├── agent_brain_service.py
│   │   └── economy_politics_service.py
│   ├── autonomy_engine.py        # Utility GOAP + D2A + évitement phobique
│   ├── autonomous_simulation.py  # Boucle de simulation CogLOD Tiers 1–3
│   ├── llm_client.py             # Client LLM local + Routeur Dual (Gemma 4 + LFM3)
│   ├── decision_gating.py        # Fast Decision Gate (<1 ms, 0 jeton)
│   ├── governance_engine.py      # Factions, lois, taxes, assemblées et boycotts
│   ├── kinship_engine.py         # Généalogie 3 générations, mariages et naissances
│   ├── social_bonds_engine.py    # Affinité, romance, rivalité et mentorat Voyager
│   ├── secrets_and_drama_engine.py  # Secrets, témoins et ToM du 2ᵉ ordre
│   ├── health_justice_engine.py  # Guérisseuses, épidémies, gardes, amendes et détentions
│   └── ...                       # Psyché, PAD, HTN, économie, persistance SQLite, etc.
├── memory/                       # Cortex 6-modal, Bi-Temporel, Core Memory, RRF/ONNX, Dreaming
├── experiments/
│   ├── benchmarks/               # Paquet modulaire regroupant les 20 benchmarks scientifiques
│   ├── ablation_and_external_eval.py  # LongMemEval/LoCoMo (20Q) + ablation multi-graines
│   └── comparative_llm_eval.py   # Évaluateur comparatif multi-horizons (jusqu'à 91+ jours)
├── web/                          # Frontend modulaire (zéro script/style inline)
│   ├── index.html                # Balisage HTML pur
│   ├── styles.css                # Feuille de styles
│   ├── offline_data.js           # État global et catalogue hors ligne
│   ├── avatars_svg.js            # Avatars SVG et vignettes procédurales
│   ├── app.js                    # Simulation, carte, chat, recensement, console LLM et observatoire
│   ├── brain_modal.js            # Brain Inspector, graphes Canvas et Cognitive Seeding
│   ├── lab_ui.js                 # Laboratoire Scientifique Phases 2–8 et Routeur Dual
│   └── cartography_engine.js     # Moteur d'Atlas Cartographique 2D panoramique
└── tests/                        # 67 tests unitaires, d'intégration, de performance et de sécurité (14 modules)
```

---

## 🚀 Installation et Démarrage Rapide

### 1. Installer les dépendances
```bash
pip install -r requirements.txt
```
*(Nécessite Python 3.10+. `fastembed` est optionnel : s'il n'est pas installé, la recherche sémantique bascule automatiquement sur la projection dense NumPy 256d + BM25.)*

### 2. Lancer le Serveur Web et le Laboratoire Interactif
```bash
python server.py 8000
```
Ouvrir dans le navigateur : **http://localhost:8000**

> **Intégration optionnelle avec LM Studio :** démarrez le serveur local sur `http://localhost:1234/v1` et chargez un ou deux modèles (ex. `google/gemma-4-e2b` et `lfm3-1.7b`). Si les deux restent chargés ensemble, désactivez *Auto-Evict* / le chargement exclusif à la demande dans LM Studio pour profiter du routage dual sans rechargement disque.

### 3. Console CLI Interactive et Inspecteur Cérébral
```bash
# Console interactive complète (--no-llm pour un mode 100 % hors ligne déterministe)
python main.py --no-llm

# Inspecter l'état cognitif complet d'un PNJ depuis le terminal
python inspect_brain.py Valia
```

### 4. Exécuter les Tests et Benchmarks Scientifiques
```bash
# Exécuter l'ensemble des 67 tests (Phases 1–8, sécurité, concurrence, architecture, Cognitive Seeding et benchmarks)
python -m pytest

# Lancer directement les 20 benchmarks scientifiques
python -m experiments.benchmarks
```
