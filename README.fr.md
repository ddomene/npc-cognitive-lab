<div align="center">

# 🧠 NPC Cognitive Lab — Moteur Multi-Époques v2.0 (Aethelgard & Au-delà)

**Laboratoire Scientifique de Civilisations Autonomes, d'Invention Ouverte et d'Histoire Générationnelle à Mémoire Découplée**

🌐 **Langue :** [🇪🇸 Español](README.md) · [🇬🇧 English](README.en.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](README.de.md)

[![Visites](https://visitor-badge.laobi.icu/badge?page_id=npc-cognitive-lab-aethelgard-v40&left_text=Visites)](https://visitor-badge.laobi.icu)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)
[![Tests](https://img.shields.io/badge/Pytest-182%2F182%20PASS-22c55e)](tests/)
[![Benchmarks](https://img.shields.io/badge/Benchmarks%20v1-20%2F20%20PASS-0ea5e9)](experiments/benchmarks/)
[![Expériences v2](https://img.shields.io/badge/Exp%C3%A9riences%20v2-2%2F2%20PASS-f59e0b)](experiments/v2_experiments.py)
[![Historien](https://img.shields.io/badge/Historien%20%C2%A716-Grounding%20100%25%20%C2%B7%208%2F8%20M%C3%A9triques-3b82f6)](core/world_historian.py)
[![Articles](https://img.shields.io/badge/Articles%20Scientifiques-12%20Articles%20(ES%2FEN%2FFR%2FDE)-22c55e)](docs/articles/fr/README.md)
[![LLM](https://img.shields.io/badge/LLM%20Local-Routeur%20Dual%20(Gemma%204%20%2B%20LFM3)-a855f7)](core/llm_client.py)

</div>

---

## 🚀 Nouveautés du Moteur v2.0 (Blocs 0–18 · Multi-Époques & Histoire Émergente 100 %)

* **Moteur Multi-Époques & 7 Mondes Déclaratifs (`eras/`, `worlds/`, `core/era_engine.py`, `core/world_loader.py`) :** 4 époques JSON (`antiquity_100ce`, `aethelgard_medieval`, `contemporary_2026`, `future_2500`) et 7 mondes/sociétés dynamiques (`1..N` biomes, `0..E` passages, `1..M` lieux, `0..K` parcelles), calendrier configurable, graine `world_seed` reproductible et modes `closed_era` / `continuous_evolution`.
* **L'Historien du Monde — Chroniques Forensiques Fondées sur les Faits (`core/world_historian.py`, `core/historian_exporter.py`, `web/historian_studio.js`) :** observateur en lecture seule sur les faits actifs et archivés couvrant **6 niveaux** (global, biographie vivants/défunts `✝`, histoire familiale avec **arbre généalogique SVG**, local, institutionnel, technologique), **6 styles éditoriaux**, séparation causalité vs témoins, contraste *Fait Objectif vs Perceptions/Rumeurs*, **vérificateur anti-hallucination** (`grounding_score = 1.0`) + Fact-Checking Gate LLM optionnel, **export HTML5/Markdown/JSON** des chroniques et dossiers individuels, et **8 dimensions de métriques PFC** (`/api/v2/pfc_metrics`).
* **Science Ouverte, Continuité en 7 Couches & Multi-Échelle Invariante (`core/science_invention_engine.py`, `core/generational_continuity.py`, `core/multiscale_engine.py`) :** invention sans arbre figé (`v1 → v2 → v3`, obsolescence, perte et redécouverte), héritage par régime sans clonage de compétences, monuments physiques, récits familiaux conflictuels (cités en dialogue direct), genèse culturelle, cycle organique des institutions, 7 échelles (`tick` à `century`) à accumulateur annuel invariant, vote autonome d'époque et **Multi-Sociétés** avec hybridation.

### ⚡ Démo en 60 Secondes (Studio de l'Historien §16)
```bash
python server.py --port 8000 --seed 2026
```
1. Ouvrez **http://localhost:8000** et sélectionnez l'onglet **`📜 Historiador del Mundo (§16)`**.
2. Cliquez sur **`⚡ Demo 1`** (chaîne causale *Crise → Loi → Rumeur*, citations `[evt_...]` cliquables et export dossier HTML/MD) ou **`🏛️ Demo 2`** (**5 générations / 125 ans**, arbre généalogique SVG, `0` contradictions) et **`⚖️ Mundos Gemelos`**.
3. Ou en ligne de commande : `python main.py --no-llm --seed 2026 --cmd "/demo five_generations"`.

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
* **Vérification automatisée :** **182/182 tests `pytest` validés** (`35` modules), **20/20 benchmarks v1 PASS**, **2/2 expériences v2 PASS** (`8/8` métriques PFC, `grounding_score = 1.0`, `3,5 ms/an`) et wheel vérifié hors dépôt.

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

## 🚀 Série d'Articles Scientifiques v2 — Moteur Multi-Époques, Science Autonome et Histoire Émergente

Nouvelle série scientifique dédiée aux **évolutions architecturales de la v2.0 (Blocs 0–18)**, accompagnée d'une **étude longitudinale comparée sur Aethelgard** de `90 jours` (référence directe de la v1) jusqu'à `300 ans` (**intégralement localisée en 4 langues : [🇪🇸 Español](docs/articles_v2/README.md) · [🇬🇧 English](docs/articles_v2/en/README.md) · 🇫🇷 Français · [🇩🇪 Deutsch](docs/articles_v2/de/README.md)**, avec 43 SVG traduits par langue — [voir l'index français de la Série v2](docs/articles_v2/fr/README.md)) :

| # | Article v2 | Nouveautés et Portée Technique (Blocs 0–18) | Statut |
|---:|---|---|---|
| **V2-01** | [**Du Monde Médiéval au Moteur Universel Multi-Époques et Topologie 100 % Déclarative**](docs/articles_v2/fr/01_motor_multiepoca_y_topologia_declarativa.md) | `EraPackage`, `Scenario`, paquets JSON (`worlds/`) sans comptages fixes (`1..N` biomes), 4 époques (`100 ap. J.-C.`, `1200`, `2026`, `2500`) + 3 sociétés voisines, migration continue `switch_era()` et coexistence régionale graduelle. | ✅ Publié |
| **V2-02** | [**Histoire Causale, Perceptions Divergentes et Continuité Générationnelle en 7 Couches**](docs/articles_v2/fr/02_historia_causal_percepciones_y_continuidad_generacional.md) | `WorldHistoryEngine` (graphe causal, archivage non destructif, certitude graduée et sources hétérogènes), Fait Objectif vs. Rumeur/Propagande à impact réel, héritage sans clonage de `SkillLibrary`, monuments avec oubli d'auteur et récits familiaux conflictuels. | ✅ Publié |
| **V2-03** | [**Science Autonome, Invention Composable et Sandbox DSL de Règles du Monde**](docs/articles_v2/fr/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) | Physique déterministe à 3 couches, cycle scientifique en 8 phases (falsification et essais), `OpenInventionGenerator`, adoption dans `CityResourceMarket`, obsolescence/redécouverte et `world_rules_dsl.py` (4 portes en sandbox et conservation cumulée). | ✅ Publié |
| **V2-04** | [**Simulation Multi-Échelles, Transitions Non Déterministes et Écosystème Multi-Sociétés**](docs/articles_v2/fr/04_simulacion_multiescala_transiciones_y_multi_sociedad.md) | Échelles `tick → day → week → month → year → decade → century` avec invariance annuelle (`53×week == 1×year`), délibération sociale autonome d'époque, décalage asynchrone inter-sociétés, commerce/redevances/embargos, hybridation technologique et diaspora. | ✅ Publié |
| **V2-05** | [**L'Historien du Monde (§16) : Chroniques Forensiques, Anti-Hallucination et Studio Interactif**](docs/articles_v2/fr/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) | Observateur strict en lecture seule (6 niveaux, 6 styles), causalité vs. simple présence (`witnesses`), dossiers exportables (`.html`/`.md`/`.json`), Fact-Checking Gate (`grounding = 100 %`), rédaction LLM *lock-free* et Studio Web + CLI. | ✅ Publié |
| **V2-06** | [**Évaluation PFC §18, Ingénierie de Production et Audit Forensique de Sécurité**](docs/articles_v2/fr/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) | Comparaison de 4 régimes scientifiques, 8 dimensions PFC §18.1, SSE, packaging wheel + CI et post-mortem du durcissement (Blocs 7, 9 et 18 : SVG XSS + CSP, PK composite SQLite, SSRF/CRLF, DOM XSS `data-*`, `182/182` tests). | ✅ Publié |

> ⏳ **Sous-série d'Études de Cas Longitudinales sur Aethelgard (`6/6`) · [Comparaison v2 vs. v1 sur Différentes Durées](docs/articles_v2/fr/estudios_longitudinales/README.md) :** [**CS-00** Protocole Base (`T=0`) ✅](docs/articles_v2/fr/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [**CS-01** `90 Jours` (V2 vs. V1) ✅](docs/articles_v2/fr/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [**CS-02** `1 An` (invariance `week`/`month`/`year`) ✅](docs/articles_v2/fr/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [**CS-03** `25 Ans` (1 génération, héritage 7 couches) ✅](docs/articles_v2/fr/estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) · [**CS-04** `125 Ans` (5 générations, monuments et redécouverte) ✅](docs/articles_v2/fr/estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [**CS-05** `300 Ans` (3 siècles, mondes jumeaux `96,6 %`, archive froide et multi-sociétés) ✅](docs/articles_v2/fr/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) — Statut : **`✅ Complet dans les 4 langues : 🇪🇸, 🇬🇧, 🇫🇷 et 🇩🇪 (12/12 Série V2 · 172 SVG localisés)`**.

---

## 📁 Structure Modulaire du Projet

```text
NPC/
├── server.py                     # Serveur HTTP/REST (dispatch O(1) + verrouillage fin + sécurité chemins)
├── main.py                       # Console CLI interactive (dispatch O(1) via core/cli_commands.py)
├── inspect_brain.py              # Inspecteur CLI rapide de l'état cognitif par PNJ
├── requirements.txt              # Dépendances reproductibles (Python 3.10+)
├── docs/
│   ├── articles/                 # Série v1 : 12 articles scientifiques en 4 langues (ES/EN/FR/DE) + 264 SVG/12 PNG
│   └── articles_v2/              # Série v2 : 6 articles clés + 6 études longitudinales sur Aethelgard (90j→300a)
├── eras/                         # 4 paquets JSON d'époque (100 ap. J.-C., 1200, 2026, 2500)
├── worlds/                       # 7 mondes et sociétés déclaratifs (biomes, passages, lieux, parcelles, PNJ)
├── core/
│   ├── world_server.py           # Façade WorldServer (<600 lignes ; délègue vers core/services/)
│   ├── api_routes.py             # Tables REST explicites (36 GET + 36 POST v1 + 14 GET + 10 POST v2)
│   ├── cli_commands.py           # Table des commandes CLI (/chronicle, /event, /demo, /pfc_metrics, /worlds...)
│   ├── world_history.py          # Histoire causale non destructive, certitude graduée et perceptions
│   ├── world_historian.py        # Historien en lecture seule (6 niveaux, 6 styles, anti-hallucination, 8 métriques)
│   ├── historian_exporter.py     # Exportateur HTML5/Markdown/JSON de chroniques et dossiers forensiques
│   ├── generational_continuity.py # Continuité en 7 couches, monuments, récits conflictuels et institutions
│   ├── multiscale_engine.py      # 7 échelles (tick..century) à accumulateur annuel invariant
│   ├── science_invention_engine.py # Science ouverte, physique déterministe et invention composable
│   ├── multi_society_engine.py   # Sociétés divergentes, hybridation, conflits et commerce
│   ├── services/                 # chat_service, agent_brain_service, economy_politics_service, era_world_service
│   └── ...                       # GOAP, CogLOD, Routeur Dual LLM, Decision Gate, gouvernance, parenté, justice
├── memory/                       # Cortex 6-modal, Bi-Temporel, Core Memory, RRF/ONNX, Dreaming, SQLite WAL
├── experiments/
│   ├── benchmarks/               # Paquet modulaire regroupant les 20 benchmarks scientifiques v1
│   ├── v2_experiments.py         # Suite comparative v2 (4 régimes scientifiques + 4 époques + 5 générations)
│   ├── v2_aethelgard_longitudinal.py  # Étude longitudinale reproductible v2 (`T=0` → `300` ans + Mondes Jumeaux + LLM dual)
│   ├── ablation_and_external_eval.py  # LongMemEval/LoCoMo (20Q) + ablation multi-graines
│   └── comparative_llm_eval.py   # Évaluateur comparatif multi-horizons (jusqu'à 91+ jours)
├── web/                          # Frontend modulaire (zéro script/style inline)
│   ├── index.html                # Balisage HTML pur (<2000 lignes)
│   ├── styles.css                # Feuille de styles
│   ├── offline_data.js           # État global et catalogue hors ligne
│   ├── avatars_svg.js            # Avatars SVG et vignettes procédurales
│   ├── app.js                    # Simulation, carte, chat, recensement, console LLM et observatoire
│   ├── brain_modal.js            # Brain Inspector, graphes Canvas et Cognitive Seeding
│   ├── lab_ui.js                 # Laboratoire Scientifique Multi-Époques (Phases 2–8 & Routeur Dual)
│   ├── v2_panel.js               # Panneau Moteur v2 (époques, worlds/, multi-échelle, science, SSE)
│   ├── historian_studio.js       # Studio de l'Historien §16 (arbre SVG, graphe causal, démos, export)
│   └── cartography_engine.js     # Moteur d'Atlas Cartographique 2D dynamique
└── tests/                        # 182 tests unitaires, d'intégration, PFC, sécurité et performance (35 modules)
```

---

## 🚀 Installation et Démarrage Rapide

### 1. Installer les dépendances
```bash
pip install -r requirements.txt
```
*(Nécessite Python 3.10+. `fastembed` est optionnel : s'il n'est pas installé, la recherche sémantique bascule automatiquement sur la projection dense NumPy 256d + BM25.)*

### 2. Lancer le Serveur Web et le Studio de l'Historien
```bash
python server.py --port 8000
python server.py --scenario estacion_helios_2500 --seed 2500 --mode closed_era
```
Ouvrir dans le navigateur : **http://localhost:8000**

> **Intégration optionnelle avec LM Studio :** démarrez le serveur local sur `http://localhost:1234/v1` et chargez un ou deux modèles (ex. `google/gemma-4-e2b` et `lfm3-1.7b`). Si les deux restent chargés ensemble, désactivez *Auto-Evict* / le chargement exclusif à la demande dans LM Studio pour profiter du routage dual sans rechargement disque.

### 3. Console CLI Interactive et Inspecteur Cérébral
```bash
# Console interactive multi-époques (--no-llm pour un mode 100 % déterministe)
python main.py --no-llm --era antiquity_100ce --seed 101

# Lancer la démo 5 générations de l'Historien en terminal
python main.py --no-llm --cmd "/demo five_generations"

# Inspecter l'état cognitif complet d'un PNJ depuis le terminal
python inspect_brain.py Valia
```

### 4. Exécuter les Tests, Expériences v2 et Benchmarks Scientifiques
```bash
# Exécuter l'ensemble des 182 tests (Phases 1–8, v2 multi-époques, Historien §16, sécurité)
python -m pytest

# Suite comparative v2 (4 régimes scientifiques + 4 époques + 8 métriques PFC)
python -m experiments.v2_experiments

# Lancer directement les 20 benchmarks scientifiques v1
python -m experiments.benchmarks
```
