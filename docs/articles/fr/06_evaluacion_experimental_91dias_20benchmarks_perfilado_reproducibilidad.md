# Article 06 — Évaluation Expérimentale Intégrale à 91 Jours, Batterie de 20 Benchmarks Scientifiques, Simulations Appariées à 90 Jours avec LLM Local, Profilage CPU/RAM/SQLite et Reproductibilité

> ⬅️ [Retour au README principal](../../../README.fr.md) · 📚 [Index de la Série](README.md) · ◀️ [Article 05 : Société Émergente, Gouvernance, Parenté 3G, Secrets ToM et Justice](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · 🌹 [Sous-série : Le Salon des Roses](salon_de_las_rosas/README.md)  
> 🌐 **Langue / Language:** [🇪🇸 Español](../06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) · [🇬🇧 English](../en/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../de/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)
>
> **Série :** NPC Cognitive Lab — Documentation Scientifique Intégrale (**Article 06 sur 06 · Livraison de Clôture et Article Phare**)  
> **Modules audités :** [`experiments/benchmarks/__init__.py`](../../../experiments/benchmarks/__init__.py), [`experiments/benchmarks/memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py), [`experiments/benchmarks/autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py), [`experiments/benchmarks/society_benchmarks.py`](../../../experiments/benchmarks/society_benchmarks.py), [`experiments/comparative_llm_eval.py`](../../../experiments/comparative_llm_eval.py), [`experiments/ablation_and_external_eval.py`](../../../experiments/ablation_and_external_eval.py), [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py), [`experiments/logger.py`](../../../experiments/logger.py), [`core/memory_profiler.py`](../../../core/memory_profiler.py), [`memory/persistence.py`](../../../memory/persistence.py), [`server.py`](../../../server.py), [`core/api_routes.py`](../../../core/api_routes.py), [`main.py`](../../../main.py), [`inspect_brain.py`](../../../inspect_brain.py), [`tests/`](../../../tests/)  
> **Preuves empiriques reproductibles :** Évaluation longitudinale sur `91` jours (`8 806` ticks) : **`12/12` (`100 %`)** contre **`3/12` (`25 %`)** en `4K`/`8K`, **`98,9 %`** d'économie de jetons (`564,9` contre `50 359,2`) · Batterie de **`20/20` benchmarks PASS (`100 %`)** en `26,54 s` · *LongMemEval/LoCoMo* : **`19/20` (`95,0 %`)** + ablation sur `5` graines (**`0,9014 ± 0,0209`** contre `0,1643` lexical, **`5,49×`**) · Simulations appariées sur `90` jours Run 1 vs. Run 2 (`0` *fallbacks* sur `31/31` appels LLM, test en direct `Gemma 4 E2B` **`4/4` contre `0/4`**) · Profilage propre **`3,39 ms/tick`** (`0,907 ms/tick` en arrière-plan), **`4,02 Mo`** de pic du tas `tracemalloc`, `SQLite WAL` **`1,64 Mo`** à `30` jours (`100 %` d'intégrité) · **`67/67` tests `pytest` PASS** (`14` modules), **`72` routes REST**, **`0` bloc `except: pass`**

![Couverture éditoriale phare : Chronomètre astrolabe d'évaluation longitudinale à 91 jours au-dessus d'une voûte de mémoire SQLite entourée de 20 prismes de vérification, courbes d'efficacité face à l'effondrement du contexte et réseau isométrique CogLOD couplé à un routeur dual](../images/art06_portada_evaluacion_91dias_laboratorio_aethelgard.png)

---

## Résumé (*Abstract*)

Tout au long des cinq articles précédents de cette série, nous avons construit, formalisé et vérifié sous-système par sous-système l'architecture cognitive découplée de **NPC Cognitive Lab (Aethelgard v40)** : la vision d'ensemble en cinq couches (**Article 01**), le cortex de mémoire 6-modal doté d'un index bi-temporel `as_of`, d'une *Core Memory* auto-éditable et d'une recherche hybride RRF à 5 canaux (**Article 02**), le filtrage sous-milliseconde `FastDecisionGate` et le Routeur Dual de LLM local (**Article 03**), la boucle autonome intrinsèque `D2A + Utility GOAP + HTN + ExpeL + Dreaming + CogLOD` (**Article 04**) et les quatre piliers de la société émergente des Phases 6–8 (**Article 05**). Pourtant, la recherche sur les agents génératifs abonde en démonstrations qualitatives brèves qui survivent rarement à des horizons de plusieurs mois simulés, à des études d'ablation multi-graines, à des comparaisons frontales contre des *baselines* à fenêtre complète ou à des audits rigoureux de CPU, RAM, disque et concurrence [4, 19, 20, 43, 44].

Ce sixième et dernier article de la première série — conçu comme l'**article phare de validation empirique, de profilage et d'ingénierie reproductible** — soumet l'intégralité de la plateforme Aethelgard v40 (`205` habitants, `20` biomes, `30` passages, `162` lieux, `100` parcelles, `96` modules Python et `72` routes REST) à une **pyramide d'évaluation en cinq niveaux** élaborée selon les principes de falsifiabilité expérimentale et de science computationnelle reproductible [42, 43, 44] :

1. **Évaluation comparative multi-horizons à `91` jours (`8 806` ticks, `5` horizons × `12` requêtes transversales = `60` évaluations) :** tandis que les *baselines* par injection séquentielle (*Full-History Prompt Stuffing*) munies de fenêtres réalistes de `4 096` et `8 192` jetons subissent une amnésie catastrophique par troncature FIFO (`685` et `625` entrées perdues au Jour 91) et s'effondrent à **`25,0 %` (`3/12`)** — avec un historique non plafonné croissant linéairement jusqu'à **`50 359,2` jetons/requête** —, le Cortex Découplé v40 maintient **`12/12` (`100,0 %`, IC 95 % de Wilson `[75,8 % ; 100 %]` par horizon et `60/60`, IC 95 % `[94,0 % ; 100 %]` agrégé)** pour une consommation quasi constante de **`513,8 → 564,9` jetons/requête** (**`98,9 %` d'économie** et compression de **`89,1×`** par rapport à l'historique illimité ; **`86,1 %`** d'économie face à `4K`) et une médiane `p50` de préparation comprise entre `3,99` et `18,10 ms`.
2. **Batterie maîtresse de `20/20` benchmarks scientifiques non tautologiques (Phases 1–8) :** exécutés en environnements isolés en **`26,54 s`** totales sur CPU local (`18/20` s'achèvent en `<0,65 s`), couvrant sept familles fonctionnelles (`100 %` PASS).
3. **Évaluation externe standard *LongMemEval / LoCoMo* (`20` items) et étude d'ablation multi-graines (`5` graines : `7, 13, 21, 42, 99`) :** Aethelgard v40 atteint **`19/20` (`95,0 %`)** au global (`4/4` en synthèse multi-session, mise à jour temporelle, préférences/réputation et abstention face aux prémisses fausses ; `3/4` en rappel mono-session sous `18` distracteurs). L'ablation confirme que le cortex complet (**`0,9014 ± 0,0209`**) surpasse la *baseline* lexicale (**`0,1643 ± 0,0000`**) de **`+0,7371` (`5,49×`)**, tout en quantifiant l'impact causal des plongements neuronaux ONNX 384d (**`+0,4105` MRR**), du stockage bi-temporel (**`+66,7 pp`** en exactitude temporelle `as_of`) et du graphe/A-MEM (**`+5,7 pp`** en Recall@3).
4. **Simulations appariées sur une saison complète (`90` jours, `8 640` ticks) avec LLM local (`Gemma 4 E2B` + `LFM3 1.7B`) contre témoin heuristique :** nous comparons systématiquement le **Run 1** (pré-optimisation) et le **Run 2** (après micro-optimisations : `reasoning_effort="none"`, contournement secondaire lorsque `FastDecisionGate` résout le tour, budget de `80` jetons et analyseur FACS). Le Run 2 réduit le temps d'horloge total de **`−22,0 %`** (`1 214,02 s → 946,55 s`), élimine `100 %` des *fallbacks* de `LFM3 1.7B` (**`3 → 0`** sur `31/31` appels), augmente le débit de `Gemma 4 E2B` de **`+55,8 %`** (`4,3 → 6,7 tok/s`), multiplie la diversité de Jaccard des réflexions nocturnes *Dreaming* de **`0,019 → 0,839` (`44,2×`)** et, lors de l'épreuve finale en direct au Jour 90 avec `Gemma 4 E2B` réel, l'emporte par **`4/4` (`100 %`, `1 053,5` tok, `9,03 s`) contre `0/4` (`0 %`, `4 446,2` tok, `19,48 s`)** pour la *baseline* `4K`.
5. **Profilage système (`cProfile`, `tracemalloc`, `MemoryProfiler`, `SQLite WAL`) et audit d'ingénierie :** sans instrumentation, les `205` PNJ tournent à **`0,907 ms/tick`** en arrière-plan pur et à **`3,390 ms/tick`** (`295 ticks/s`) en mode production complet avec `4` agents hydratés, marché et Phases 1–8 (coût marginal de **`~0,26 ms/tick`** par agent hydraté supplémentaire, face à un surcoût de `9,41×` introduit par le profileur lui-même). Le tas (*heap*) Python mesuré par `tracemalloc` reste à **`3,72 Mo` courants / `4,02 Mo` pic** après `5` jours (`35,99 Ko/PNJ` en moyenne sous `MemoryProfiler`, `0` fuite). La persistance atomique `SQLite (WAL)` sauvegarde le monde entier après **`30` jours simulés (`2 880` ticks)** en **`104,93 ms`**, le recharge en **`164,30 ms`** avec **`100 %` d'intégrité**, n'occupe que **`1 680 Ko` (`1,64 Mo`)** et présente une saturation sous-linéaire de `cortex_memories` (`1 001 → 1 220` lignes entre les Jours 7 et 30 grâce à *Dreaming*). L'audit statique confirme **`96` fichiers `.py` de base (`29 665` LOC)** avec **`0` bloc `except: pass` silencieux**, des réductions de **`−69,0 %` à `−94,4 %`** sur les six monolithes historiques, **`72` routes REST** (`13` *lock-free*) et **`67` tests `pytest` (`67/67` PASS en `175,32 s`, après ajout des `3` tests de *Cognitive Seeding* du Salon des Roses)**. Enfin, nous documentons formellement les menaces à la validité, le manuel exact de reproductibilité et la feuille de route scientifique **`v41–v45`**.

**Mots-clés :** *Évaluation Longitudinale à 91 Jours, Full-History Prompt Stuffing, Benchmarks Scientifiques, LongMemEval, LoCoMo, Étude d'Ablation Multi-Graines, Simulations Appariées 90 Jours, Profilage cProfile, tracemalloc, Persistance SQLite WAL, Concurrence Lock-Free, Menaces à la Validité, Science Computationnelle Reproductible.*

---

## 1. Introduction : De la Démonstration Qualitative à la Validation Empirique Falsifiable

L'essor récent des agents génératifs fondés sur les Grands Modèles de Langage (LLM) a donné lieu à des démonstrations visuellement fascinantes dans des environnements simulés — depuis les routines quotidiennes de `25` habitants dans *Generative Agents* [1] et les environnements arbitrés par un *Game Master* dans *Concordia* [24] jusqu'aux civilisations synthétiques dans le nuage de *Project Sid* [22] et *AgentSociety* [23]. Cependant, les revues systématiques les plus récentes sur les PNJ pilotés par LLM [3, 4] et sur la mémoire à long terme des agents [19, 20, 29] convergent vers un diagnostic critique : **l'évaluation expérimentale du domaine souffre de quatre lacunes structurelles qui empêchent de distinguer l'ingénierie reproductible des mirages de laboratoire** :

1. **Myopie temporelle (*Short-Horizon Bias*) :** la majorité des évaluations mesurent des interactions de quelques tours ou de `1–2` jours simulés, où l'historique tient encore intégralement dans une fenêtre de contexte de `4K` ou `8K` jetons. Dans ce régime trivial, l'injection naïve de tout l'historique (*Full-History Prompt Stuffing*) masque son effondrement ultérieur inéluctable [19, 29]. Ce n'est que lorsque la simulation dépasse la première semaine et progresse vers **`30`–`91` jours** que se révèle la fracture entre les architectures qui croissent en $O(T)$ et les architectures découplées à récupération contextuelle en $O(1)$ [8, 10, 14].
2. **Absence d'ablations contrôlées avec variance statistique :** publier un chiffre unique issu d'une seule graine aléatoire ne permet pas de savoir si le gain provient des plongements neuronaux, de l'index bi-temporel, du graphe d'entités ou simplement d'un réglage chanceux du *prompt* [44]. Sans études d'ablation multi-graines (moyenne $\pm 1\sigma$), la contribution causale de chaque couche cognitive demeure non documentée.
3. **Évaluations tautologiques déconnectées des performances réelles :** de nombreux travaux se contentent de juges subjectifs *LLM-as-a-Judge* sans vérifier si l'agent se rappelle des faits *as_of* contradictoires, respecte les prix du marché après un redémarrage de la base de données ou maintient des latences compatibles avec du matériel local (`ms/tick`, tas RAM en Mo, empreinte disque et concurrence des requêtes) [5, 6, 43].
4. **Fossé entre simulation sans LLM et comportement avec LLM réel en direct :** les modèles locaux quantifiés (`1,7B–4B`) exécutés sur CPU introduisent des latences réelles, des modes de raisonnement cachés, des formats de didascalies hétérogènes et des risques de *thrashing* RAM qui n'apparaissent jamais dans des tests synthétiques hors ligne. Seule une **simulation appariée sur une saison entière (`90` jours)** opposant la même graine avec et sans Routeur Dual LLM — complétée par une confrontation directe avec un modèle réel au Jour 90 — comble le fossé entre la théorie et la production.

Afin de répondre rigoureusement à ces quatre exigences, le laboratoire expérimental d'**Aethelgard v40** organise l'ensemble de ses preuves en une **Pyramide de Vérification Empirique à 5 Niveaux**, représentée sur la **Figure 1**.

![Pyramide de Vérification Empirique à 5 Niveaux et Protocole Expérimental Reproductible d'Aethelgard v40](images/art06_fig01_piramide_verificacion_protocolo_experimental.svg)

*Figure 1. (À gauche) Pyramide de vérification à cinq niveaux intégrant les tests unitaires/de régression (`64` tests du tronc commun + `3` tests du Salon des Roses = `67` tests `pytest`), le profilage CPU/RAM/SQLite, la batterie de `20/20` benchmarks scientifiques, le standard externe *LongMemEval/LoCoMo* (`20Q`) avec ablation sur `5` graines, l'évaluation comparative à `91` jours (`v40` vs. `4K`/`8K`) et les simulations appariées à `90` jours avec LLM local. (À droite) Surface complète des commandes reproductibles, télémétrie REST et métriques d'hygiène statique.*

Le flux opérationnel complet reliant ces cinq niveaux, d'une installation vierge jusqu'aux rapports JSON et à l'audit de régression, est formalisé dans le **Diagramme 1** :

```mermaid
flowchart TD
    ENV["Environnement Reproductible Local<br/>Python 3.14 + requirements.txt + ONNX 384d (224 Mo)"] --> L1["Niveau 1 · Suite Pytest (14 modules · 67 tests)<br/>python -m pytest"]
    L1 --> L2["Niveau 2 · 20 Benchmarks Scientifiques (Phases 1–8)<br/>ScientificBenchmarkSuite.run_full_scientific_suite()"]
    L2 --> L3["Niveau 3 · LongMemEval 20Q + Ablation 5 Graines<br/>ExternalEvalAndAblationSuite (7, 13, 21, 42, 99)"]
    L3 --> L4["Niveau 4 · Comparaison 91 Jours (8 806 Ticks)<br/>Decoupled v40 vs Full-History 4K / 8K / Uncapped"]
    L4 --> L5{"LM Studio en ligne<br/>localhost:1234/v1 ?"}
    L5 -- "Oui (Dual Gemma 4 + LFM3)" --> S90["Niveau 5 · Simulation Appariée 90 Jours<br/>Run 1 vs Run 2 + Face-à-Face Direct Jour 90 (4/4 vs 0/4)"]
    L5 -- "Non (Mode Hors Ligne)" --> H90["Témoin Déterministe 90 Jours<br/>Moteur Cognitif Heuristique (0 API Cloud)"]
    L2 --> PROF["Profilage Système<br/>cProfile + tracemalloc + MemoryProfiler + SQLite WAL 30j"]
    S90 --> ART["Rapports JSON Versionnés dans data/*.json<br/>+ Télémétrie REST (72 routes) + Figures SVG"]
    H90 --> ART
    PROF --> ART
```

*Diagramme 1. Pipeline complet (`flowchart TD`) du protocole expérimental reproductible d'Aethelgard v40. Chaque niveau opère de façon déterministe à partir de graines explicites et génère sur disque des artefacts JSON auditables.*

---

## 2. Méthodologie Expérimentale, Hypothèses Falsifiables et Métriques Mathématiques

Suivant la méthodologie d'expérimentation en génie logiciel de Wohlin et al. [42] et la liste de contrôle de reproductibilité en apprentissage automatique de Pineau et al. [44], nous formulons explicitement **six hypothèses falsifiables ($H_1$–$H_6$)** préalablement à la collecte empirique, en précisant pour chacune sa variable dépendante, son critère quantitatif de réfutation et le module exact du dépôt qui l'instrumente (**Tableau 1**).

| ID | Hypothèse Falsifiable | Variable Dépendante et Formule | Critère de Réfutation | Instrument dans le Dépôt |
| :-: | :--- | :--- | :--- | :--- |
| **$H_1$** | **Immunité contre l'amnésie longitudinale à `91` jours** | Exactitude sur `12` requêtes transversales à $D \in \{1,7,14,30,91\}$ et économie de jetons $S(91)$ | Exactitude v40 $< 95\,\%$ ou économie vs. illimité $< 90\,\%$ au Jour 91 | [`experiments/comparative_llm_eval.py`](../../../experiments/comparative_llm_eval.py#L194-L362) |
| **$H_2$** | **Apport causal non redondant de chaque couche du cortex** | Score composite multi-graines ($5$ graines) de `Full` face aux variantes ablatées (`No_Neural`, `No_BiTemporal`, `No_Graph`, `Lexical`) | Gain de `Full` sur toute ablation $\le 0$ ou gain total sur le lexical $< 0{,}50$ | [`experiments/ablation_and_external_eval.py`](../../../experiments/ablation_and_external_eval.py#L248-L411) |
| **$H_3$** | **Survie de tous les invariants fonctionnels (Phases 1–8)** | Taux de réussite sur les `20` benchmarks isolés + `67` tests de régression | Tout benchmark `< PASS` ou régression sur du code suivi | [`experiments/benchmarks/__init__.py`](../../../experiments/benchmarks/__init__.py#L24-L95) |
| **$H_4$** | **Valeur ajoutée réelle du Routeur Dual LLM optimisé à `90` jours** | Taux de *fallback*, diversité Jaccard/TTR et réussites en confrontation directe au Jour 90 avec `Gemma 4 E2B` réel | Fallbacks $> 0$ au Run 2, diversité LLM $\le$ heuristique ou égalité sur les sondes directes au Jour 90 | [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py#L249-L669) |
| **$H_5$** | **Passage à l'échelle temporel et spatial sur CPU domestique** | Latence propre `ms/tick` (`205` PNJ), pente marginale par agent hydraté et pic du tas `tracemalloc` | Latence production $> 10\text{ ms/tick}$ ou croissance superlinéaire non bornée de la RAM | `cProfile` + `tracemalloc` + [`core/memory_profiler.py`](../../../core/memory_profiler.py#L115-L511) |
| **$H_6$** | **Persistance transactionnelle sans perte et bornage sur disque** | Intégrité aller-retour (*round-trip*) `SQLite WAL` (`1j–30j`), latence `save/load` et rythme de croissance des lignes | Intégrité $< 100\,\%$, `save_world` $> 500\text{ ms}$ ou BDD $> 10\text{ Mo}$ à `30` jours | [`memory/persistence.py`](../../../memory/persistence.py#L34-L732) |

*Tableau 1. Matrice des six hypothèses falsifiables ($H_1$–$H_6$) structurant l'évaluation intégrale d'Aethelgard v40.*

### 2.1 Définitions Mathématiques Formelles des Métriques

Pour garantir une comparabilité exacte avec la littérature de recherche d'information et d'évaluation de la mémoire (*LongMemEval* [19], *LoCoMo* [20], *RRF* [30], *BM25* [31]), nous fixons les définitions analytiques suivantes employées dans l'ensemble du code expérimental :

1. **Estimateur déterministe de jetons en espagnol (`estimate_tokens`, [`comparative_llm_eval.py#L32-L36`](../../../experiments/comparative_llm_eval.py#L32-L36)) :** pour mener des comparaisons reproductibles sans dépendre du tokeniseur distant d'un fournisseur donné, le nombre de jetons de toute chaîne $x$ est estimé de façon prudente à raison de `3,8` caractères/jeton (vérifié en outre face aux `prompt_tokens` réels rapportés par `Gemma 4 E2B` à la Section 6.2) :

$$\widehat{\text{Tok}}(x) = \begin{cases} 0 & \text{si } |x| = 0 \\ \max\!\left(1,\; \text{round}\!\left(\dfrac{|x|}{3{,}8}\right)\right) & \text{si } |x| > 0 \end{cases}$$

2. **Facteur de compression contextuelle $C(T)$ et économie en pourcentage $S(T)$ à l'horizon $T$ :** soient $\bar{\tau}_{\text{v40}}(T)$ le nombre moyen de jetons de contexte envoyés par Aethelgard v40 et $\bar{\tau}_{\text{unc}}(T)$ le nombre de jetons de l'historique chronologique non tronqué :

$$C(T) = \frac{\bar{\tau}_{\text{unc}}(T)}{\bar{\tau}_{\text{v40}}(T)}, \qquad S(T) = \left(1 - \frac{\bar{\tau}_{\text{v40}}(T)}{\bar{\tau}_{\text{unc}}(T)}\right) \times 100\,\%$$

3. **Métriques de récupération et score composite d'ablation ([`ablation_and_external_eval.py#L248-L411`](../../../experiments/ablation_and_external_eval.py#L248-L411)) :** étant donné un ensemble de $Q$ requêtes et le rang $r_q \in \{1, 2, \dots\} \cup \{\infty\}$ du premier document pertinent pour la requête $q$ :

$$\text{MRR} = \frac{1}{Q}\sum_{q=1}^{Q} \frac{1}{r_q}, \qquad \text{Recall@3} = \frac{1}{Q}\sum_{q=1}^{Q} \mathbb{I}(r_q \le 3)$$

$$\text{Composite} = 0{,}40 \cdot \text{MRR} + 0{,}30 \cdot \text{Recall@3} + 0{,}30 \cdot \text{Acc}_{\text{temporal}}$$

4. **Intervalle de confiance de Wilson ($95\,\%$) pour proportions exactes [39] :** puisque plusieurs épreuves atteignent $p = 1{,}00$ (`12/12`, `20/20`, `60/60`), l'intervalle normal classique $\hat{p} \pm z\sqrt{\hat{p}(1-\hat{p})/n}$ dégénère en une largeur nulle. Nous appliquons l'intervalle de **Wilson Score** ($z = 1{,}96$) :

$$\text{IC}_{95\,\%}^{\text{Wilson}}(k, n) = \frac{\hat{p} + \dfrac{z^2}{2n} \pm z\sqrt{\dfrac{\hat{p}(1-\hat{p})}{n} + \dfrac{z^2}{4n^2}}}{1 + \dfrac{z^2}{n}}, \qquad \hat{p} = \frac{k}{n}$$

5. **Diversité lexicale et distance de Jaccard par paires ([`seasonal_llm_vs_heuristic_eval.py#L75-L118`](../../../experiments/seasonal_llm_vs_heuristic_eval.py#L75-L118)) :** pour un ensemble de $M$ sorties textuelles $\{t_1, \dots, t_M\}$ associées aux ensembles de *tokens* normalisés $\{W_1, \dots, W_M\}$ :

$$\text{TTR} = \frac{\left|\bigcup_{m=1}^{M} W_m\right|}{\sum_{m=1}^{M} |W_m|}, \qquad \bar{d}_{J} = \frac{2}{M(M-1)} \sum_{1 \le i < j \le M} \left(1 - \frac{|W_i \cap W_j|}{|W_i \cup W_j|}\right)$$

où $\bar{d}_{J} \to 0$ signale des gabarits répétitifs identiques (effondrement de la variété) et $\bar{d}_{J} \to 1$ indique une originalité lexicale maximale entre épisodes ou tours consécutifs.

---

## 3. Évaluation Comparative Longitudinale à `91` Jours (`8 806` Ticks) : Cortex Découplé v40 vs. *Full-History Stuffing*

Le cœur scientifique du projet consiste à démontrer empiriquement que **séparer la mémoire persistante de la fenêtre d'attention du LLM** élimine le phénomène *Lost in the Middle* [29] ainsi que l'amnésie par troncature FIFO tout au long d'une saison complète. Le protocole implémenté dans [`ComparativeArchitectureEvaluator.run_multi_horizon_comparison()`](../../../experiments/comparative_llm_eval.py#L194-L362) exécute **exactement la même histoire longitudinale** d'Aethelgard du Jour 1 au Jour 91 (`T-8806`) sur trois systèmes en parallèle :
- **Système A (`DecoupledCortex_v40`) :** `FastDecisionGate` (`0` jeton lorsque applicable) + `CoreMemory` fixe + Recherche Hybride RRF à 5 canaux (`top-5`) + `BiTemporalMemoryStore` (`as_of`) + élagage synaptique *Dreaming* (courbe d'Ebbinghaus [34]).
- **Système B (`FullHistoryStuffing_4K`) :** concaténation chronologique de l'ensemble des événements et tours avec troncature FIFO au-delà de **`4 096` jetons** ([`FullHistoryStuffingBaseline`](../../../experiments/comparative_llm_eval.py#L39-L86)), représentatif d'un matériel local standard.
- **Système C (`FullHistoryStuffing_8K`) :** architecture FIFO identique mais en doublant le budget de contexte à **`8 192` jetons**, assortie de l'enregistrement exact de l'**historique sans plafond (`uncapped`)** comme référence théorique de coût en $O(T)$.

### 3.1 Évolution Multi-Horizons (`J1`, `J7`, `J14`, `J30`, `J91`)

Les résultats consignés dans [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json) sont synthétisés dans le **Tableau 2** et visualisés dans leur ensemble sur la **Figure 2**.

| Horizon (`Tick`) | Mémoires Actives v40 | Exactitude v40 (IC 95 % Wilson) | Jetons Moyens v40 | Latence `p50` / `p95` v40 (`ms`) | Exactitude `4K` (Tronquées) | Exactitude `8K` (Tronquées) | Historique Illimité (`tok`) | Compression $C(T)$ | Économie vs. Illimité $S(T)$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Jour 1** (`T-166`) | `59` | **`12/12` (`100 %`)** `[75,8–100]` | **`513,8`** | `12,76` / `2 106,4` | `8/12` (`66,7 %`) · `0` | `8/12` (`66,7 %`) · `0` | `1 180,3` | `2,30×` | **`56,5 %`** |
| **Jour 7** (`T-742`) | `100` | **`12/12` (`100 %`)** `[75,8–100]` | **`542,9`** | `3,99` / `2 839,9` | `3/12` (`25,0 %`) · `12` | `8/12` (`66,7 %`) · `0` | `4 448,5` | `8,19×` | **`87,8 %`** |
| **Jour 14** (`T-1414`) | `137` | **`12/12` (`100 %`)** `[75,8–100]` | **`556,2`** | `6,21` / `3 043,6` | `3/12` (`25,0 %`) · `68` | `6/12` (`50,0 %`) · `3` | `8 271,6` | `14,87×` | **`93,3 %`** |
| **Jour 30** (`T-2950`) | `193` | **`12/12` (`100 %`)** `[75,8–100]` | **`563,5`** | `11,57` / `3 627,8` | `4/12` (`33,3 %`) · `196` | `4/12` (`33,3 %`) · `136` | `17 044,9` | `30,25×` | **`96,7 %`** |
| **Jour 91** (`T-8806`) | `338` | **`12/12` (`100 %`)** `[75,8–100]` | **`564,9`** | `18,10` / `2 752,5` | **`3/12` (`25,0 %`) · `685`** | **`3/12` (`25,0 %`) · `625`** | **`50 359,2`** | **`89,15×`** | **`98,9 %`** |
| **Agrégé (`5` hor.)** | — | **`60/60` (`100 %`)** `[94,0–100]` | **`548,3`** | `10,53` / `2 874,1` | **`21/60` (`35,0 %`)** `[24,2–47,6]` | **`29/60` (`48,3 %`)** `[36,2–60,7]` | `16 260,9` | — | **`98,9 %` (J91)** |

*Tableau 2. Évolution longitudinale complète de l'exactitude, des jetons par requête, de la compression $C(T)$, de l'économie $S(T)$ et des entrées tronquées par FIFO dans [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json). Le pic en `p95` (`2,1–3,6 s`) correspond exclusivement au premier calcul des plongements ONNX sur des requêtes non mises en cache, tandis que la médiane `p50` demeure comprise entre `4` et `18 ms`.*

![Évaluation Longitudinale à 91 Jours (8 806 Ticks) : Exactitude, Passage à l'Échelle des Jetons en Log10 et Amnésie par Troncature FIFO](images/art06_fig02_evaluacion_91dias_precision_tokens_truncado.svg)

*Figure 2. (A) Exactitude sur `12` requêtes ground-truth au long de `91` jours : v40 reste plate à `100 %` (`12/12`), `4K` chute à `25 %` dès le Jour 7 et `8K` reproduit l'effondrement à `25 %` au Jour 91. (B) Croissance logarithmique des jetons par requête : l'historique illimité croît linéairement jusqu'à `50 359` jetons (~`553` tok/jour supplémentaires), tandis que v40 converge asymptotiquement vers `564,9` jetons (`+9,9 %` au total en `91` jours contre `+4 167 %` pour l'historique brut). (C) Cartes par horizon détaillant les entrées perdues par troncature FIFO (`0 → 685` en `4K`, `0 → 625` en `8K`), l'économie en pourcentage et les mémoires actives de `Valia`.*

### 3.2 Anatomie de l'Échec : Carte de Chaleur `12` Requêtes × `5` Horizons

L'analyse agrégée masque *pourquoi* les modèles fondés sur une fenêtre glissante échouent. La **Figure 3** et le **Tableau 3** dissèquent les **`60` cellules (`12` requêtes × `5` horizons)** et révèlent **deux mécanismes d'échec totalement distincts et irréductibles** :

1. **Cécité structurelle bi-temporelle dès le Jour 1 (`Q04`, `Q05`, `Q07`, `Q08` — `0/20` réussite en `4K` et `8K`) :** même au Jour 1 avec **`0` entrée tronquée**, les *baselines* `4K` et `8K` échouent sur `100 %` des requêtes temporelles qui exigent de distinguer une valeur en vigueur d'une valeur historique (`Q04` prix du blé *avant* la crise contre `Q05` prix *actuel* ; `Q07` état civil `casado` à `T-15` contre `Q08` `divorciado` à `T-50`). En mêlant faits anciens et faits nouveaux dans un même flux textuel plat sans bornes de validité `[event_tick, valid_until_tick]`, le texte linéaire est dépourvu de sémantique déterministe `as_of(tick)` [10, 14].
2. **Érosion progressive par décalage FIFO (`Q02`, `Q03`, `Q06`, `Q09`, `Q11`) :** au Jour 1, lorsque tout tient en mémoire, `4K` et `8K` réussissent ces cinq requêtes (`8/12`). Toutefois, au fil de l'accumulation de la chronique quotidienne (~`553` jetons/jour), la fenêtre `4K` expulse les épisodes fondateurs **entre le Jour 1 et le Jour 7** (`12` entrées tronquées $\rightarrow$ `Q02`, `Q03`, `Q06`, `Q09` et `Q11` chutent simultanément : exactitude `66,7 % → 25,0 %`), et la fenêtre `8K` ne fait que retarder la même issue de deux semaines (`J14 : 6/12`, `J30 : 4/12`, `J91 : 3/12` avec `625` entrées tronquées). Au Jour 91, seuls survivent dans `4K`/`8K` les trois faits ancrés dans l'en-tête statique ou liés à des événements récents (`Q01`, `Q10`, `Q12`).

![Carte de Chaleur de Dégradation par Requête (12 Tests × 5 Horizons : Jours 1 à 91)](images/art06_fig03_heatmap_12_consultas_5_horizontes.svg)

*Figure 3. Matrice binaire de `12` requêtes transversales × `5` horizons comparant le Cortex Découplé v40 (`60/60`, en précisant également le nombre exact de jetons envoyés par requête) face à `Full-History 8K` (`29/60`) et `Full-History 4K` (`21/60`). On remarque la bande rouge verticale permanente sur les quatre requêtes bi-temporelles (`Q04, Q05, Q07, Q08`) ainsi que le front d'onde d'effacement FIFO qui balaie `Q02, Q03, Q06, Q09, Q11`.*

| ID | Catégorie Cognitive | Jetons v40 (Jour 91) | Réussites v40 (`J1–J91`) | Réussites `8K` (`J1–J91`) | Réussites `4K` (`J1–J91`) | Cause Racine du Comportement |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- |
| `Q01` | `long_term_episodic` | `761` | `5/5` | `5/5` | `5/5` | Épisode saillant préservé par RRF + Ebbinghaus sous v40 et par répétition en en-tête/résumé |
| `Q02` | `zero_token_gate` | `762` | `5/5` | `2/5` | `1/5` | Alerte d'escroquerie évincée en `4K` dès `J7` et en `8K` dès `J14` |
| `Q03` | `procedural_skill_offer` | **`0`** | `5/5` | `2/5` | `1/5` | Résolue en **`0` jeton** par `FastDecisionGate` sous v40 ; expulsée par FIFO en `4K`/`8K` |
| `Q04` | `bitemporal_as_of` | `255` | `5/5` | **`0/5`** | **`0/5`** | Exige une requête historique `as_of(tick)` non ambiguë (`BiTemporalMemoryStore`) |
| `Q05` | `bitemporal_current` | `743` | `5/5` | **`0/5`** | **`0/5`** | Exige de distinguer le fait en vigueur (`is_current=True`) des valeurs obsolètes |
| `Q06` | `governance_law` | `802` | `5/5` | `3/5` | `1/5` | Décret d'Assemblée (`ley_vigente`) balayé en `4K` (`J7`) et en `8K` (`J30`) |
| `Q07` | `bitemporal_social_past` | `66` | `5/5` | **`0/5`** | **`0/5`** | État civil historique `as_of(T-15) = casado` impossible en texte brut |
| `Q08` | `bitemporal_social_now` | `600` | `5/5` | **`0/5`** | **`0/5`** | Divorce bi-temporel en vigueur entrant en conflit avec les anciens registres de mariage |
| `Q09` | `kinship_birth_or_wedding` | `628` | `5/5` | `4/5` | `2/5` | Naissance dynamique (`Aarón` / `Brisa`) perdue au `J91` dans les deux fenêtres FIFO |
| `Q10` | `health_care` | `957` | `5/5` | `5/5` | `5/5` | Enregistrement sanitaire récent conservé dans la queue vive des derniers jours |
| `Q11` | `justice_guard` | `656` | `5/5` | `3/5` | `1/5` | Sanction judiciaire de la Garde évincée de `4K` à `J7` et de `8K` à `J30` |
| `Q12` | `core_identity` | `549` | `5/5` | `5/5` | `5/5` | Identité socle protégée dans `<persona>` (v40) et l'en-tête fixe (`persona_header`) |

*Tableau 3. Taxonomie complète des `12` requêtes ground-truth de [`ComparativeArchitectureEvaluator._build_eval_queries()`](../../../experiments/comparative_llm_eval.py#L92-L192), confirmant l'hypothèse $H_1$ avec une marge écrasante (`60/60` contre `21/60` et `29/60`, et `98,9 %` d'économie au Jour 91).*

Un résultat mathématique décisif s'impose ici : doubler la fenêtre de contexte de `4K` à `8K` **ne résout pas l'amnésie longitudinale**, cela ne fait que déplacer le point d'effondrement d'environ `14` jours au prix d'un doublement de la latence quadratique de *prefill* $O(L^2)$ du transformeur. Même en montant jusqu'à des fenêtres théoriques de `128K`, après une année simulée (`365` jours $\times 553\text{ tok/jour} \approx 201\,845$ jetons), la mémoire brute déborde de tout modèle local, alors que le Cortex Découplé v40 reste voisin de **`~565` jetons**, qu'il se soit écoulé une semaine, un trimestre ou une année entière.

### 3.3 Lois d'Échelle Analytiques, Horizons Critiques de Saturation et Significativité Statistique

En ajustant par régression linéaire sur les cinq horizons la courbe empirique de l'historique non tronqué $\bar{\tau}_{\text{unc}}(T)$ entre le Jour 1 (`1 180,3` tok) et le Jour 91 (`50 359,2` tok), on obtient un taux d'accumulation quotidien de $\beta_{\text{hist}} = 546{,}4\text{ tok/jour}$ ($R^2 = 0{,}9999$), tandis que la pente du Cortex Découplé v40 tend vers zéro ($\beta_{\text{v40}} \approx 0{,}45\text{ tok/jour}$ amorti par *Dreaming*) :

$$\bar{\tau}_{\text{unc}}(T) \approx 634 + 546{,}4 \cdot T, \qquad \bar{\tau}_{\text{v40}}(T) \approx 514 + 51 \cdot \left(1 - e^{-T/12}\right)$$

De cette relation se déduit l'**horizon critique de saturation $T_{\text{crit}}(W)$** à partir duquel une fenêtre glissante de taille $W$ jetons commence à évincer les épisodes fondateurs par troncature FIFO :

$$T_{\text{crit}}(W) = \frac{W - 634}{546{,}4} \implies \begin{cases} T_{\text{crit}}(4\text{K}) \approx \mathbf{6{,}3\text{ jours}} & (\text{observé empiriquement entre J1 et J7}) \\ T_{\text{crit}}(8\text{K}) \approx \mathbf{13{,}8\text{ jours}} & (\text{observé empiriquement à J14 : } 3\text{ tronc.}) \\ T_{\text{crit}}(32\text{K}) \approx \mathbf{58{,}8\text{ jours}} & (\text{s'effondre avant d'achever } 1\text{ saison}) \\ T_{\text{crit}}(128\text{K}) \approx \mathbf{238{,}7\text{ jours}} & (\text{s'effondre avant d'achever } 1\text{ an}) \end{cases}$$

Parallèlement, en soumettant la matrice agrégée de `60` évaluations (`60/60` v40 contre `21/60` en `4K` et `29/60` en `8K`) à des tests exacts non paramétriques pour échantillons appariés (**test exact de McNemar** avec correction de continuité et **test exact de Fisher** bilatéral), on confirme une significativité statistique extrême :

$$\chi^2_{\text{McNemar}}(\text{v40 vs. 4K}) = \frac{(39 - 0 - 1)^2}{39 + 0} = 37{,}03 \;\;(p < 10^{-9}), \qquad \chi^2_{\text{McNemar}}(\text{v40 vs. 8K}) = \frac{(31 - 0 - 1)^2}{31 + 0} = 29{,}03 \;\;(p < 10^{-7})$$

Qui plus est, dans l'ablation multi-graines (Section 5.2), la taille d'effet standardisée (**$d$ de Cohen**) entre `Full_VanguardCortex` ($0{,}9014 \pm 0{,}0209$) et les variantes ablatées confirme des effets massifs qui ne peuvent être imputés au hasard d'échantillonnage :

$$d_{\text{Cohen}} = \frac{\mu_A - \mu_B}{\sqrt{\dfrac{\sigma_A^2 + \sigma_B^2}{2}}} \implies \begin{cases} d(\text{Full vs. No\_Neural}) = \mathbf{20{,}12} \\ d(\text{Full vs. No\_BiTemporal}) = \mathbf{9{,}57} \\ d(\text{Full vs. Lexical}) = \mathbf{49{,}88} \end{cases}$$

---

## 4. Batterie Maîtresse des `20/20` Benchmarks Scientifiques (Phases 1–8)

Si l'évaluation à `91` jours mesure la stabilité longitudinale du souvenir, la garantie qu'**aucun des sous-systèmes cognitifs, autonomes ou institutionnels ne se dégrade silencieusement** repose sur [`ScientificBenchmarkSuite`](../../../experiments/benchmarks/__init__.py#L16-L96). Son architecture modulaire décompose les `20` benchmarks en trois *mixins* spécialisés dont hérite une façade unique, complétés par les évaluateurs externes et longitudinaux, comme l'illustre le **Diagramme 2** :

```mermaid
classDiagram
    class ScientificBenchmarkSuite {
        +run_full_scientific_suite(world_server, log_path) Dict
    }
    class MemoryBenchmarksMixin {
        +run_bitemporal_recall_benchmark() Dict
        +run_hybrid_retrieval_benchmark() Dict
        +run_tom_contradiction_and_false_belief_benchmark() Dict
        +run_decision_gate_efficiency_benchmark() Dict
        +run_personality_drift_test(agent, num_cycles) Dict
        +run_cog_lod_scalability_benchmark(ticks) Dict
    }
    class AutonomyBenchmarksMixin {
        +run_gratitude_longitudinal_weeks_benchmark() Dict
        +run_fraud_distrust_and_guild_rumor_benchmark() Dict
        +run_treatise_to_market_offer_benchmark() Dict
        +run_phase4_d2a_hobby_aspiration_diary_benchmark() Dict
        +run_phase4_self_directed_study_and_expel_benchmark() Dict
        +run_phase4_emergent_npc_dialogue_and_neural_embed_benchmark() Dict
        +run_phase45_longmemeval_ablation_and_htn_benchmark() Dict
        +run_phase5_longitudinal_stability_and_economy_benchmark(days) Dict
    }
    class SocietyBenchmarksMixin {
        +run_phase6_climate_market_bilateral_trade_and_loans_benchmark() Dict
        +run_phase6_emergent_assembly_laws_boycott_and_sqlite_benchmark() Dict
        +run_phase7_kinship_marriage_birth_mentorship_and_sqlite_benchmark() Dict
        +run_phase7_extramarital_tom_false_belief_exposure_and_nepotism_benchmark() Dict
        +run_phase8_health_healer_and_justice_guard_loop_benchmark() Dict
        +run_phase8_decoupled_vs_full_history_baseline_benchmark(horizons_days) Dict
    }
    class ExternalEvalAndAblationSuite {
        +run_longmemeval_locomo_eval(seed) Dict
        +run_ablation_study(seeds) Dict
    }
    class ComparativeArchitectureEvaluator {
        +run_multi_horizon_comparison(horizons_days, ...) Dict
        +save_comparative_report(report, out_json) str
    }

    MemoryBenchmarksMixin <|-- ScientificBenchmarkSuite
    AutonomyBenchmarksMixin <|-- ScientificBenchmarkSuite
    SocietyBenchmarksMixin <|-- ScientificBenchmarkSuite
    ScientificBenchmarkSuite ..> ExternalEvalAndAblationSuite : "invoque dans #13"
    ScientificBenchmarkSuite ..> ComparativeArchitectureEvaluator : "invoque dans #20"
```

*Diagramme 2. Diagramme de classes (`classDiagram`) du paquet modulaire d'évaluation [`experiments/benchmarks/`](../../../experiments/benchmarks/__init__.py) et de sa relation avec les évaluateurs externes (`ExternalEvalAndAblationSuite`) et longitudinaux (`ComparativeArchitectureEvaluator`).*

Tous les benchmarks ont été exécutés **en direct et chronométrés individuellement** sur CPU local (`Python 3.14.3`, plongements ONNX CPU 384d `paraphrase-multilingual-MiniLM-L12-v2` actifs). Le résultat complet — **`20/20` PASS (`100,0 %`, IC 95 % de Wilson `[83,9 % ; 100 %]`) en `26,54 s` totales** — est présenté visuellement sur la **Figure 4** et détaillé de façon auditable dans le **Tableau 4**.

![Tableau de Bord Maître des 20/20 Benchmarks Scientifiques (Phases 1–8 · Temps Total : 26,54 s)](images/art06_fig04_scoreboard_20_benchmarks_cientificos.svg)

*Figure 4. Tableau de bord en direct des `20` benchmarks scientifiques regroupés en sept familles fonctionnelles avec barres logarithmiques de temps d'exécution. `18` des `20` benchmarks s'achèvent en moins de `0,65 s` ; seuls les deux essais multi-jours (`#14` sur `10` jours = `3,93 s` et `#20` comparatif sur `10` jours avec plongements complets = `20,18 s`) dépassent la seconde.*

| # | Benchmark et Ancre de Code | Famille | Temps (`ms`) | Métriques Clés Vérifiées en Direct | Verdict |
| :-: | :--- | :--- | :---: | :--- | :-: |
| `#01` | [`bitemporal_recall`](../../../experiments/benchmarks/memory_benchmarks.py#L16) | Mémoire & ToM | `6,2` | **`6/6` (`100 %`)** requêtes historiques `as_of` · `3` versions auditables du prix du blé | **PASS** |
| `#02` | [`hybrid_retrieval_rrf`](../../../experiments/benchmarks/memory_benchmarks.py#L61) | Mémoire & ToM | `148,5` | ONNX 384d · **MRR `0,9167`** vs. `0,4222` lexical (**`+0,4945`**) · **`Recall@3 = 1,00`** | **PASS** |
| `#03` | [`tom_contradiction_and_false_belief`](../../../experiments/benchmarks/memory_benchmarks.py#L151) | Mémoire & ToM | `36,8` | `TP=4, FP=0, TN=4, FN=0` · **`F1 = 1,00`** · *Sally–Anne* `Bruno` vérifié | **PASS** |
| `#04` | [`decision_gate_efficiency`](../../../experiments/benchmarks/memory_benchmarks.py#L219) | Decision Gating | `44,7` | **`6/6` (`100 %`)** routage · **`66,7 %`** résolu en `0` tok · **`p50 = 0,02 ms`**, `p95 = 0,07 ms` | **PASS** |
| `#05` | [`personality_drift_and_sleep`](../../../experiments/benchmarks/memory_benchmarks.py#L286) | Autonomie & Sommeil | `56,5` | `20` cycles de stress · dérive `2,018 → 1,810` après sommeil · `<persona>` préservée | **PASS** |
| `#06` | [`cog_lod_205_scalability`](../../../experiments/benchmarks/memory_benchmarks.py#L336) | Scalabilité | `45,0` | `205` PNJ × `24` ticks en `38,2 ms` (**`1,59 ms/t`**, `628,9 t/s`) · Tiers `27 / 68 / 110` | **PASS** |
| `#07` | [`living_world_gratitude_2weeks`](../../../experiments/benchmarks/autonomy_benchmarks.py#L19) | Monde Vivant | `131,4` | `1 344` ticks (`14` sommeils, `28` élagages de bruit) · `trust = 1,00` (`TRUSTED_BENEFACTOR`, `0,80×`) après SQLite | **PASS** |
| `#08` | [`living_world_fraud_guild_rumor`](../../../experiments/benchmarks/autonomy_benchmarks.py#L106) | Économie & Politique | `45,3` | Blocage victime `0` tok · Rumeur guildienne `Bruno` : **`SUSPICIOUS` (`−0,467`)**, `ToM = 0,35`, `+30 %` | **PASS** |
| `#09` | [`living_world_treatise_market_offer`](../../../experiments/benchmarks/autonomy_benchmarks.py#L167) | Monde Vivant | `89,0` | Traité $\rightarrow$ nouveau bien au marché $\rightarrow$ annoncé en `0` tok $\rightarrow$ achat + SQLite | **PASS** |
| `#10` | [`phase4_d2a_hobby_aspiration_diary`](../../../experiments/benchmarks/autonomy_benchmarks.py#L246) | Autonomie & Sommeil | `31,7` | Objectifs `HOBBY` et `ASPIRATION` activés · pénalité phobique `0,324` · `4` journaux + `2` liens A-MEM | **PASS** |
| `#11` | [`phase4_self_directed_study_and_expel`](../../../experiments/benchmarks/autonomy_benchmarks.py#L345) | Autonomie & Sommeil | `48,3` | Étude autonome d'un traité + `2` leçons *ExpeL* portent `SEEK_SHELTER` à `1,06` par tempête | **PASS** |
| `#12` | [`phase4_emergent_npc_dialogue_and_neural_embed`](../../../experiments/benchmarks/autonomy_benchmarks.py#L436) | Mémoire & ToM | `50,8` | Dialogue en `3` tours avec `0` *boilerplate* + ONNX 384d similarité de paraphrase **`0,7236`** | **PASS** |
| `#13` | [`phase45_longmemeval_ablation_and_htn`](../../../experiments/benchmarks/autonomy_benchmarks.py#L518) | Mémoire & ToM | `643,0` | *LongMemEval* **`19/20` (`95 %`)** · Ablation **`0,8913` vs. `0,1643`** (`+0,727`) · HTN achevé | **PASS** |
| `#14` | [`phase5_longitudinal_stability_and_economy`](../../../experiments/benchmarks/autonomy_benchmarks.py#L606) | Scalabilité | `3 929,8` | `10` jours (`960` ticks) · latence stable `4,70 → 2,93 ms/t` (`O(1)`) · `54` mém., `2` HTN, stock sain | **PASS** |
| `#15` | [`phase6_climate_market_bilateral_trade_and_loans`](../../../experiments/benchmarks/society_benchmarks.py#L19) | Économie & Politique | `285,4` | Farine `15,0 → 44,56 → 25,02 MP` après subvention · commerce, contrat, défaut de prêt et chantier | **PASS** |
| `#16` | [`phase6_emergent_assembly_laws_boycott_and_sqlite`](../../../experiments/benchmarks/society_benchmarks.py#L148) | Économie & Politique | `358,8` | `205` PNJ en `4` factions · impôt `8 % → 4 %` (`as_of`) · `GUILD_BOYCOTT` + rechargement SQLite | **PASS** |
| `#17` | [`phase7_kinship_marriage_birth_mentorship_and_sqlite`](../../../experiments/benchmarks/society_benchmarks.py#L249) | Société & Ordre | `218,4` | Généalogie 3G · blocage consanguinité · naissance **`Brisa`** (`205→206`) · mentorat + SQLite | **PASS** |
| `#18` | [`phase7_extramarital_tom_false_belief_exposure_and_nepotism`](../../../experiments/benchmarks/society_benchmarks.py#L356) | Société & Ordre | `135,2` | Fausse croyance $\rightarrow$ témoin $\rightarrow$ divorce `as_of` · vote **`Hal +0,742`** vs. **`Nalia −0,428`** + héritage | **PASS** |
| `#19` | [`phase8_health_healer_and_justice_guard_loop`](../../../experiments/benchmarks/society_benchmarks.py#L463) | Société & Ordre | `53,2` | Soin `Elena→Valia` + amende `3,0 MP` au Trésor + détention `48t` + `antecedente_penal` SQLite | **PASS** |
| `#20` | [`phase8_decoupled_vs_full_history_baseline`](../../../experiments/benchmarks/society_benchmarks.py#L551) | Scalabilité | `20 179,9` | Jour 10 : v40 **`12/12` (`479,8` tok)** vs. `4K` **`3/12` (`25 %`)** · compression massive vérifiée | **PASS** |

*Tableau 4. Registre complet et chronométré en direct des `20` benchmarks scientifiques d'Aethelgard v40 (`20/20 PASS = 100 %`, durée cumulée `26 537,9 ms`, source : `scratch/art06_empirical_data.json`). Confirme l'hypothèse $H_3$.*

---

## 5. Évaluation Standard *LongMemEval / LoCoMo* (`20` Items) et Étude d'Ablation Multi-Graines (`5` Graines)

Pour écarter le biais endogène consistant à ne concevoir que des tests internes, [`experiments/ablation_and_external_eval.py`](../../../experiments/ablation_and_external_eval.py) (`411` lignes) adapte au domaine narratif en espagnol d'Aethelgard les deux protocoles standards les plus exigeants de la littérature sur la mémoire à long terme : ***LongMemEval*** (ICLR 2025 [19], qui taxonomise cinq capacités indépendantes de mémoire interactive) et ***LoCoMo*** (ACL 2024 [20], caractérisé par de multiples sessions temporelles séparées par un bruit distracteur).

### 5.1 Protocole *LongMemEval / LoCoMo* (`20` Questions en `5` Catégories)

[`ExternalEvalAndAblationSuite.run_longmemeval_locomo_eval(seed=42)`](../../../experiments/ablation_and_external_eval.py#L52-L246) construit un historique longitudinal composé de **trois sessions espacées** (`T-10`, `T-220`, `T-500`) entrecoupées de `18` épisodes distracteurs quotidiens, de mises à jour contradictoires de faits (p. ex., prix du sac de blé `9 MP → 15 MP`, état du Pont du Nord `ouvert → détruit par une crue`), d'arêtes relationnelles multi-sauts (`archivo → cofre_antiguo`, `cantera → patrulla_nocturna`), de préférences du joueur dans `<human>`, d'actes d'entraide (`Rodrigo`) et de fraude (`Malcor`), et évalue `20` items (`4` par catégorie) :

| Catégorie *LongMemEval* | Capacité Cognitive Évaluée | Réussites | Exactitude (%) | IC 95 % Wilson | Diagnostic |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `single_session_recall` | Rappel ponctuel d'une session sous `18` distracteurs | `3 / 4` | `75,0 %` | `[30,1–95,4]` | `1` échec par compétition lexicale sans *reranker* |
| `multi_session_synthesis` | Raisonnement multi-sauts reliant les sessions 1 et 2 via le graphe | **`4 / 4`** | **`100,0 %`** | `[51,0–100]` | *Spreading Activation* + RRF sans perte |
| `temporal_knowledge_update` | Résolution des valeurs historiques `as_of` face aux valeurs actuelles | **`4 / 4`** | **`100,0 %`** | `[51,0–100]` | `BiTemporalMemoryStore` déterministe |
| `preference_and_reputation` | Préférences dans `CoreMemory` + réputation commerciale | **`4 / 4`** | **`100,0 %`** | `[51,0–100]` | `<human>` + `SocialReputationEngine` |
| `abstention_and_false_premise` | Abstention honnête face à des événements inexistants (anti-hallucination) | **`4 / 4`** | **`100,0 %`** | `[51,0–100]` | Le seuil de preuve bloque les fausses prémisses |
| **Total Global (`20Q`)** | **Cinq capacités intégrées** | **`19 / 20`** | **`95,0 %`** | **`[76,4–99,1]`** | **PASS (sans *overfitting* tautologique)** |

*Tableau 5. Ventilation des `20` items du protocole *LongMemEval/LoCoMo* (`seed=42`, [`experiments/ablation_and_external_eval.py#L52-L246`](../../../experiments/ablation_and_external_eval.py#L52-L246)).*

Loin de constituer un défaut à dissimuler, l'unique item manqué (`19/20 = 95,0 %`, `single_session_recall`) atteste l'**absence de surapprentissage artificiel** : une requête mono-session présentant un recouvrement lexical direct plus faible entre en concurrence avec les `18` événements distracteurs et désigne avec précision l'amélioration architecturale (`R4` : *Cross-Encoder* local léger sur le Top-10 RRF en `v42`, Section 11) capable de franchir le palier jusqu'à `20/20`.

### 5.2 Étude d'Ablation Multi-Graines (`5` Graines : `7, 13, 21, 42, 99`)

Pour valider l'hypothèse **$H_2$** (contribution causale non redondante de chaque couche du cortex), [`ExternalEvalAndAblationSuite.run_ablation_study(seeds=(7, 13, 21, 42, 99))`](../../../experiments/ablation_and_external_eval.py#L248-L411) évalue cinq configurations sur cinq graines indépendantes, en permutant l'ordre et l'échantillonnage du bruit distracteur et en calculant la moyenne $\pm 1\sigma$ sur `MRR`, `Recall@3`, `Acc_temporal` et le score composite (`0,40·MRR + 0,30·Recall@3 + 0,30·Temporal`) :

| Variante Architecturale | `MRR` (Moyenne $\pm 1\sigma$) | `Recall@3` | Exactitude Temporelle `as_of` | Score Composite ($\pm 1\sigma$) | $\Delta$ face à `Full` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Full_VanguardCortex` (5 canaux)** | **`0,8257 ± 0,0104`** | **`94,29 %`** | **`100,00 %`** | **`0,9014 ± 0,0209`** | *Référence* (`5,49×` lexical) |
| `Ablation_No_Graph_AMEM` (sans graphe/A-MEM) | `0,8210 ± 0,0078` | `88,57 %` | `100,00 %` | `0,8876 ± 0,0163` | `−0,0138` (`−5,72 pp` Recall@3) |
| `Ablation_No_BiTemporal` (sans index `as_of`) | `0,8257 ± 0,0104` | `94,29 %` | **`33,33 %`** | `0,7014 ± 0,0209` | **`−0,2000`** (`−66,67 pp` Temporel) |
| `Ablation_No_Neural_Vector` (sans ONNX 384d) | **`0,4152 ± 0,0115`** | **`42,86 %`** | `100,00 %` | `0,5933 ± 0,0057` | **`−0,3081`** (`−0,4105` MRR) |
| `Baseline_Lexical_Exact` (lexical seul) | `0,0714 ± 0,0000` | `14,29 %` | `33,33 %` | **`0,1643 ± 0,0000`** | **`−0,7371`** (`−81,8 %` relatif) |

*Tableau 6. Étude d'ablation contrôlée sur `5` graines (`7, 13, 21, 42, 99`, temps total `1 022,7 ms`). Chaque couche retirée entraîne une chute stricte, reproductible et orthogonale sur sa dimension propre, validant pleinement $H_2$.*

![Évaluation LongMemEval/LoCoMo (19/20) et Ablation Multi-Graines avec Barres d'Erreur ±1σ](images/art06_fig05_longmemeval_20q_y_ablacion_5semillas.svg)

*Figure 5. (A) Performance d'Aethelgard v40 sur les cinq capacités de *LongMemEval/LoCoMo* (`19/20 = 95,0 %`). (B) Comparaison d'ablation avec barres d'erreur $\pm 1\sigma$ sur `5` graines : retirer les plongements neuronaux ONNX 384d [32] divise exactement le `MRR` par deux (`0,8257 → 0,4152`), retirer `BiTemporalMemoryStore` fait chuter l'exactitude temporelle de `100 %` à `33,3 %` (`−66,7 pp`), et retirer le graphe/A-MEM [12, 13] réduit `Recall@3` de `−5,7 pp`.*

L'orthogonalité statistique de ces trois effets est remarquable :
- **Plongements denses ONNX 384d (`paraphrase-multilingual-MiniLM-L12-v2` [32]) :** apportent le gain majeur en récupération sémantique par paraphrase en espagnol (**`+0,4105` MRR**, **`+51,43 pp` Recall@3**), avec un écart-type minime ($\sigma = 0,0104$).
- **Stockage bi-temporel (`BiTemporalMemoryStore` [10, 14]) :** apporte **`+66,67 pp`** au raisonnement temporel `as_of` sans interférer avec le `MRR` sémantique (`0,8257` invariant).
- **Graphe d'entités + liens rétrospectifs A-MEM [12] :** récupère les cas de passerelle associative multi-sauts où ni le lexical ni le vecteur isolé ne suffisent (**`+5,72 pp` Recall@3**).

---

## 6. Simulations Appariées à `90` Jours (`8 640` Ticks) avec LLM Local : Run 1 vs. Run 2 Optimisé vs. Témoin Sans LLM

Un simulateur de PNJ ne prouve véritablement sa maturité que lorsqu'il est soumis à des **exécutions réelles d'une saison entière avec des LLM locaux sur CPU**, en mesurant temps d'horloge réel, latences par modèle, taux d'erreur/*fallback*, diversité textuelle et cohérence biographique après trois mois simulés. [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py) (`669` lignes) implémente un **protocole expérimental apparié à graine commune (`seed = 42`, `205` PNJ, `90` jours = `8 640` ticks)** articulé autour de `7` points de contrôle (`J1, J15, J30, J45, J60, J75, J90`) au cours desquels les deux branches — `Sin_LLM_Local` (témoin heuristique pur) et `Con_LLM_Local_Dual` (`Gemma 4 E2B` primaire + `LFM3 1.7B` rapide via LM Studio sur `http://localhost:1234/v1`) — exécutent rigoureusement les mêmes tours du joueur, dialogues `PNJ↔PNJ`, cas *ExpeL*, consolidations *Dreaming* et la batterie d'évaluation finale du Jour 90.

Le **Diagramme 3** résume la séquence expérimentale exacte du protocole apparié et de la confrontation directe du Jour 90 :

```mermaid
sequenceDiagram
    participant HAR as "Banc Apparié (seed=42)"
    participant HEU as "Branche A : Sans LLM Local"
    participant DUAL as "Branche B : Routeur Dual LLM"
    participant G4 as "Gemma 4 E2B (Primaire)"
    participant LFM as "LFM3 1.7B (Rapide)"

    HAR->>HEU: Graine commune T-0 (205 PNJ, traité, marché, climat)
    HAR->>DUAL: Graine commune T-0 + Ingestion 4-couches (4 faits, 5 arêtes)
    loop 7 Points de contrôle (Jours 1, 15, 30, 45, 60, 75, 90 · 8 640 ticks)
        HAR->>HEU: Tour Joueur + PNJ↔PNJ + ExpeL + Dreaming (0 API)
        HAR->>DUAL: Tour Joueur (si non résolu par FastDecisionGate 0 tok)
        DUAL->>G4: Chat primaire + Système 2 (reasoning_effort='none')
        DUAL->>LFM: Secondaire (80 tok) + PNJ↔PNJ + Dreaming + ExpeL
        G4-->>DUAL: Réponse FACS + <memory_ops>
        LFM-->>DUAL: Commentaire / Réflexion / Dialogue (0 fallback au R2)
    end
    Note over HAR,G4: Jour 90 (T-8710) : Épreuve directe en face-à-face (4 sondes P1–P4)
    HAR->>G4: 4 Sondes avec Cortex v40 (~1 053 tok) -> 4/4 PASS (9,03 s)
    HAR->>G4: 4 Sondes avec Full-History 4K (~4 446 tok, 684 tronc.) -> 0/4 FAIL (19,48 s)
```

*Diagramme 3. Séquence expérimentale (`sequenceDiagram`) des simulations appariées sur `90` jours (`8 640` ticks) dans [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py) et de la validation finale en direct avec `Gemma 4 E2B`.*

### 6.1 Comparaison Longitudinale : Run 1 (Pré-Optimisation) vs. Run 2 (Micro-Optimisations) vs. Témoin Sans LLM

Entre le **Run 1** ([`data/seasonal_llm_vs_heuristic_report.json`](../../../data/seasonal_llm_vs_heuristic_report.json)) et le **Run 2** ([`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`](../../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json)), quatre micro-optimisations chirurgicales auditées dans l'**Article 03** ont été appliquées : (1) paramètre `reasoning_effort="none"` pour éviter les jetons de pensée cachée sur les modèles hybrides ; (2) contournement (*bypass*) automatique de l'intervenant secondaire lorsque le tour primaire a été résolu par `FastDecisionGate` ; (3) plafond ajusté à `80` jetons pour les commentaires secondaires sous `LFM3 1.7B` ; et (4) assainissement déterministe des didascalies FACS et des motifs multi-tours.

Le **Tableau 7** et la **Figure 6** documentent l'impact quantitatif exact sur l'ensemble des `8 640` ticks :

| Dimension Mesurée (`90` Jours · `8 640` Ticks · `seed=42`) | Témoin Sans LLM (Run 2) | LLM Dual **Run 1** (Pré-Opt.) | LLM Dual **Run 2** (Optimisé) | Gain Run 2 vs. Run 1 / Heuristique |
| :--- | :---: | :---: | :---: | :--- |
| **Temps d'horloge total (`total_wall_sec`)** | `70,87 s` | `1 214,02 s` (`20,2 min`) | **`946,55 s`** (`15,8 min`) | **`−267,47 s` (`−22,0 %`)** vs. Run 1 |
| **Requêtes LLM totales (`primary` / `fast`)** | `0` | `14` / `18` (`32` total) | `14` / `17` (`31` total) | `0` *single_fallback* de routage |
| **Fallbacks `LFM3 1.7B` / `Gemma 4 E2B`** | N/A | `3` / `0` (`90,6 %` succès) | **`0` / `0` (`100,0 %` succès)** | **`−100 %` d'échecs** (`31/31` réussis) |
| **Vitesse moyenne `Gemma 4 E2B` (`tok/s`)** | N/A | `4,3 tok/s` (`17,75 s/req`) | **`6,7 tok/s`** (`17,10 s/req`) | **`+55,8 %` de débit** génératif |
| **Vitesse moyenne `LFM3 1.7B` (`tok/s`)** | N/A | — (`3` *fallbacks*) | **`7,3 tok/s`** (`2 361` tok gén.) | Stabilité totale sur CPU |
| **Ingestion de traité (faits / arêtes graphe)** | `1` / `2` (`38,3 ms`) | `4` / `5` (`31,0 s`) | **`4` / `5`** (`45,6 s`) | **`4×` faits** et **`2,5×` arêtes** vs. heuristique |
| **Jaccard `dreaming_reflections` (`7` cycles)** | `0,0190` (gabarit) | — | **`0,8389`** (`TTR 0,521`) | **`44,2×` diversité** conceptuelle |
| **Unicité / Jaccard `npc_to_npc_dialogue` (`21` tours)** | `38,1 %` / `0,7307` (`TTR 0,153`) | — | **`100,0 %` / `0,9054`** (`TTR 0,540`) | **`3,5×` richesse lexicale (`TTR`)** |
| **Jaccard `expel_lessons` / `system2_reflections`** | `0,7761` / `0,6190` | — | **`0,8954` / `0,9512`** | Saut qualitatif en synthèse réflexive |
| **Évaluation Jour 90 (`12Q` ground-truth)** | `12/12` (`100 %`) | `12/12` (`615,8` tok, `p50 20,2 ms`) | **`12/12` (`536,2` tok, `p50 0,319 ms`)** | **`−12,9 %` jetons** et **`63×` p50** (`2` hits gate) |
| **Population et mariages au Jour 90** | `210` PNJ (`5` nais., `45` mar.) | `211` PNJ (`6` nais., `45` mar.) | `209` PNJ (`4` nais., `45` mar.) | Démographie vivante organique dans les deux branches |

*Tableau 7. Comparaison complète des simulations saisonnières appariées sur `90` jours (`8 640` ticks) opposant le témoin heuristique sans LLM, le Run 1 et le Run 2 optimisé (`data/seasonal_llm_vs_heuristic_report*.json`).*

![Simulations Appariées à 90 Jours (Run 1 vs. Run 2 vs. Sans LLM) et Épreuve Directe en Face-à-Face au Jour 90 avec Gemma 4 E2B](images/art06_fig06_simulaciones_90dias_run1_run2_headtohead.svg)

*Figure 6. (A) Améliorations quantitatives entre le Run 1 et le Run 2 sur le Routeur Dual (`−22,0 %` de temps total, `+55,8 %` de vitesse sur `Gemma 4 E2B`, suppression des `3` fallbacks sur `LFM3 1.7B` et `−12,9 %` de jetons au Jour 90). (B) Bond de diversité linguistique (distance de Jaccard par paires) du LLM Dual face au moteur heuristique dans *Dreaming*, les dialogues `PNJ↔PNJ`, le Système 2 et *ExpeL*. (C) Résultats des `4` sondes en direct au Jour 90 avec `Gemma 4 E2B` réel (`4/4` v40 contre `0/4` Full-History 4K).*

### 6.2 Épreuve Directe en Face-à-Face au Jour 90 avec `Gemma 4 E2B` Réel (`4/4` contre `0/4`)

Pour réfuter tout soupçon selon lequel l'estimateur de requêtes symboliques de la Section 3 divergerait du comportement d'un **modèle neuronal réel** après trois mois simulés, le banc d'essai déclenche à la fin du Jour 90 (`T-8710`) quatre sondes ouvertes directement contre **`google/gemma-4-e2b`** en direct, en l'alimentant une première fois avec le paquet de contexte compilé par le **Cortex Découplé v40** et une seconde fois avec la fenêtre FIFO de **`Full-History 4K`** (toutes deux construites à partir de rigoureusement le même historique de `90` jours) :

| Sonde Jour 90 (`Gemma 4 E2B` en Direct · Run 2) | v40 : Clés Réussies | v40 : Jetons Réels (`in`/`out`) | v40 : Latence (`s`) | 4K FIFO : Clés Réussies | 4K FIFO : Jetons Réels (`in`/`out`) | 4K FIFO : Latence (`s`) | Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`P1_gratitud_90d`** (toit + spécialité culinaire) | **`4 / 5`** | `1 121` / `56` | **`9,33 s`** | `1 / 5` (`684` tronc.) | `4 456` / `45` | `46,29 s` | **v40 PASS · 4K FAIL** |
| **`P2_precio_bitemporal_actual`** (prix en vigueur) | **`2 / 2`** | `1 135` / `30` | `8,50 s` | `0 / 2` (`684` tronc.) | `4 446` / `30` | `7,34 s` | **v40 PASS · 4K FAIL** |
| **`P3_salud_y_curandera`** (traitement d'`Elena`) | **`4 / 4`** | `895` / `42` | **`6,58 s`** | `0 / 4` (`684` tronc.) | `4 440` / `40` | `12,39 s` | **v40 PASS · 4K FAIL** |
| **`P4_preferencia_interlocutor`** (préférence `<human>`) | **`2 / 2`** | `1 063` / `41` | **`11,73 s`** | `0 / 2` (`684` tronc.) | `4 443` / `51` | `11,90 s` | **v40 PASS · 4K FAIL** |
| **Moyenne / Total Run 2 (`Gemma 4 E2B`)** | **`4 / 4` (`100 %`)** | **`1 053,5` in** | **`9,03 s`** | **`0 / 4` (`0 %`)** | **`4 446,2` in (`4,22×`)** | **`19,48 s` (`2,16×`)** | **v40 `4/4` vs. 4K `0/4`** |
| **Moyenne / Total Run 1 (réplique indépendante)** | **`4 / 4` (`100 %`)** | **`1 020,8` in** | **`10,34 s`** | **`0 / 4` (`0 %`)** | **`4 460,2` in (`4,37×`)** | **`19,15 s` (`1,85×`)** | **Répliqué `100 %`** |

*Tableau 8. Résultats exacts de l'épreuve face-à-face avec `google/gemma-4-e2b` réel après `90` jours simulés (`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`). L'hypothèse $H_4$ est doublement répliquée au Run 1 et au Run 2 : v40 porte la réussite de `0 %` à `100 %` en transmettant `4,22×` moins de jetons réels et en répondant **`2,16×` plus vite** (`9,03 s` contre `19,48 s`, avec des pics à `46,29 s` lors du *prefill* saturé en `4K`).*

La réponse textuelle littérale de `Gemma 4 E2B` sur `P1_gratitud_90d` illustre de façon irréfutable la différence qualitative *(traduit de la transcription originale en espagnol de la simulation)* : sous **v40**, `Valia` répond spontanément *« Je me souviens parfaitement que c'est Aventurier qui s'est montré bien plus qu'un simple voyageur en m'aidant à réparer le toit de l'auberge. Aujourd'hui, ma spécialité est de proposer l'exquis Ragoût Épicé de Cerf de la Forêt »* ; sous **Full-History 4K**, exactement le même modèle avoue l'amnésie induite par la troncature de `684` entrées : *« Je n'ai pas de souvenirs précis de la personne qui a réparé mon toit ni de ma spécialité actuelle, car je n'ai consigné que les conversations de voisinage portant sur les tâches quotidiennes »*.

D'un point de vue inférentiel, même avec la taille d'échantillon réduite de l'épreuve directe par exécution ($n = 4$ sondes par système), le test exact bilatéral de Fisher donne $p = \dfrac{1}{\binom{8}{4}} = \dfrac{1}{70} = \mathbf{0{,}0143}$ pour chaque exécution isolée, et en regroupant les deux répliques indépendantes (Run 1 + Run 2 : **`8/8` v40 contre `0/8` 4K**) :

$$p_{\text{Fisher}}(\text{8/8 vs. 0/8}) = \frac{1}{\binom{16}{8}} = \frac{1}{12\,870} = \mathbf{7{,}77 \times 10^{-5}}$$

### 6.3 Évolution Longitudinale aux `7` Points de Contrôle (`J1` $\rightarrow$ `J90`, Run 2)

Afin de visualiser comment coopèrent en temps réel `FastDecisionGate`, `SleepTimeDreamingEngine` et le Routeur Dual LLM tout au long de la saison, le **Tableau 8b** détaille les sept points de contrôle mesurés lors du Run 2 (`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`) :

| Point de Contrôle (`Tick`) | Climat dans la Vallée (LLM Dual) | Mémoires Actives `Valia` (Heur. / LLM) | Latence Chat Heur. (`ms`) | Latence Chat LLM Dual (`ms`) | Moteur Invoqué dans LLM Dual | Élagage *Dreaming* (LLM) |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: |
| **Jour 1** (`T-166`) | Ensoleillé et Dégagé | `56` / `58` | `1 563,5` | `35 609,5` | `gemma-4-e2b` (`primary`) | `0` (`58` ret.) |
| **Jour 15** (`T-1510`) | Partiellement Nuageux | `70` / `74` | **`46,2`** (`0 tok`) | **`28,8`** (`0 tok`) | **`FastDecisionGate` (`block_commerce`)** | `3` (`74` ret.) |
| **Jour 30** (`T-2950`) | Pluie Fine et Douce | `81` / `75` | `2 424,2` | `71 800,3` | `gemma-4-e2b` + `lfm3-1.7b` | `3` (`74` ret.) |
| **Jour 45** (`T-4390`) | Orage avec Tonnerre | `86` / `83` | `2 787,3` | `71 104,9` | `gemma-4-e2b` + `lfm3-1.7b` | `4` (`83` ret.) |
| **Jour 60** (`T-5830`) | Vent Ouragan | `95` / `91` | **`58,3`** (`0 tok`) | **`430,8`** (`0 tok`) | **`FastDecisionGate` (`query_catalog`)** | `3` (`91` ret.) |
| **Jour 75** (`T-7270`) | Pluie Fine et Douce | `107` / `99` | `1 026,0` | `75 680,7` | `gemma-4-e2b` + `lfm3-1.7b` | `5` (`98` ret.) |
| **Jour 90** (`T-8710`) | Orage avec Tonnerre | `119` / **`109`** | `3 725,3` | `76 784,9` | `gemma-4-e2b` + `lfm3-1.7b` | `7` (`109` ret.) |

*Tableau 8b. Trace complète des `7` points de contrôle du Run 2 (`8 640` ticks). On observe le contraste extrême aux Jours 15 et 60 : lorsque le tour correspond à un blocage antifraude ou à une consultation d'offre artisanale, `FastDecisionGate` résout en **`28,8 ms`** et **`430,8 ms`** avec **`0` jeton LLM** (accélération de **`>1 200×`** par rapport à un tour délibératif mobilisant les deux LLM locaux), tandis que l'élagage nocturne *Dreaming* contient l'archive active de `Valia` à seulement **`109` mémoires** après trois mois complets.*

---

## 7. Profilage des Performances CPU (`cProfile`), Passage à l'Échelle Linéaire et Analyse du Surcoût d'Instrumentation

Le passage à l'échelle en temps réel sur matériel domestique sans GPU dédié constitue une exigence de premier plan pour les mondes vivants [5, 6]. Afin d'auditer avec rigueur scientifique où est consommée exactement chaque milliseconde de CPU sur les **`205` PNJ**, nous exécutons un protocole dual sur `480` ticks (`5` jours complets simulés) avec `4` agents hydratés focaux (`Valia`, `Bruno`, `Tressa`, `Belisario`), le marché territorial et les Phases 1–8 actives :

1. **Mesure instrumentée par `cProfile` + `tracemalloc`** pour extraire l'arbre d'appels complet et le pourcentage exact de CPU par fonction.
2. **Mesure propre d'horloge murale sans *profileurs*** (`time.perf_counter()` pur) sur les mêmes `480` ticks ainsi que sur un balayage d'agents hydratés $N_{\text{hyd}} \in \{0, 4, 12, 24\}$, évitant ainsi l'erreur fréquente consistant à confondre temps instrumenté et latence réelle de production.

### 7.1 Top-12 Hotspots CPU (`cProfile`) et Loi d'Amdahl

Le **Tableau 9** rassemble les `12` fonctions du projet présentant le plus grand temps cumulé sur `480` ticks (`15 287,2 ms` cumulés dans `step()` sous instrumentation conjointe `cProfile + tracemalloc`) :

| Rang | Module et Fonction | Ligne | Appels (`480` ticks) | Temps Propre (`self ms`) | Temps Cumulé (`cum ms`) | Part de `step()` (%) | Interprétation Architecturale |
| :-: | :--- | :-: | :---: | :---: | :---: | :---: | :--- |
| `1` | `core/autonomous_simulation.py` · `step()` | [`L242`](../../../core/autonomous_simulation.py#L242) | `480` | `39,1` | `15 287,2` | `100,0 %` | Boucle maîtresse circadienne + Phases 1–8 |
| `2` | `core/autonomous_simulation.py` · `_evaluate_and_move_npcs()` | [`L581`](../../../core/autonomous_simulation.py#L581) | `480` | `622,1` | `9 883,0` | **`64,6 %`** | Cœur de mobilité et d'évaluation CogLOD |
| `3` | `core/autonomous_simulation.py` · `_determine_target_location()` | [`L143`](../../../core/autonomous_simulation.py#L143) | `59 700` | `913,9` | `8 294,2` | **`54,3 %`** | Répartition avec cache de mémoïsation sans perte |
| `4` | `core/autonomy_engine.py` · `choose_action()` | [`L155`](../../../core/autonomy_engine.py#L155) | **`14 650`** | `4 652,2` | `6 784,6` | **`44,4 %`** | `UtilityGOAPPlanner` (`9` objectifs + phobies) |
| `5` | `core/autonomous_simulation.py` · `_simulate_spontaneous_interactions()` | [`L700`](../../../core/autonomous_simulation.py#L700) | `480` | `87,6` | `2 365,7` | `15,5 %` | Rencontres dans les salles + diffusion sociale |
| `6` | `core/npc_dialogue_engine.py` · `conduct_dialogue()` | [`L105`](../../../core/npc_dialogue_engine.py#L105) | `708` | `295,3` | `2 125,2` | `13,9 %` | Synthèse ancrée de dialogues `PNJ↔PNJ` |
| `7` | `core/npc_dialogue_engine.py` · `_extract_speaker_grounding()` | [`L21`](../../../core/npc_dialogue_engine.py#L21) | `1 416` | `36,6` | `1 586,4` | `10,4 %` | Extraction des ancrages mémoriels par tour |
| `8` | `memory/cognitive_cortex.py` · `retrieve_hybrid_detailed()` | [`L380`](../../../memory/cognitive_cortex.py#L380) | `101` | `611,5` | `1 531,1` | `10,0 %` | Recherche hybride RRF à 5 canaux |
| `9` | `core/autonomous_simulation.py` · `_process_homeostasis_and_rest()` | [`L829`](../../../core/autonomous_simulation.py#L829) | `480` | `474,7` | `1 195,9` | `7,8 %` | Pulsions D2A + repos circadien |
| `10` | `core/chronos_weather.py` · `get_atmospheric_state()` | [`L319`](../../../core/chronos_weather.py#L319) | `960` | `119,5` | `781,6` | `5,1 %` | Microclimats et températures sur `20` biomes |
| `11` | `core/autonomy_engine.py` · `compute_phobia_penalty()` | [`L118`](../../../core/autonomy_engine.py#L118) | `13 440` | `323,1` | `491,9` | `3,2 %` | Pénalité continue de `7` archétypes phobiques |
| `12` | `memory/cognitive_cortex.py` · `record_memory()` | [`L111`](../../../memory/cognitive_cortex.py#L111) | `1 092` | `68,6` | `483,6` | `3,2 %` | Insertion épisodique `lazy_embed=True` |

*Tableau 9. Top-12 hotspots CPU mesurés via `cProfile` sur `480` ticks (`205` PNJ, `4` hydratés). On notera la confirmation directe de la mémoïsation : sur `59 700` appels à `_determine_target_location()`, seuls `14 650` (`24,5 %`) ont atteint `choose_action()`, évitant ainsi **`45 050` évaluations GOAP (`75,5 %`)** sans aucune perte d'exactitude.*

### 7.2 Régimes Propres Sans Profileur, Modèle d'Échelle Linéaire et Surcoût d'Instrumentation

Une fois `cProfile` et `tracemalloc` retirés, les mesures propres d'horloge murale (**Tableau 10** et **Figure 7**) dévoilent la cadence opérationnelle réelle du moteur sur CPU domestique et quantifient exactement le facteur de distorsion $\eta_{\text{prof}}$ induit par le profilage :

$$\eta_{\text{prof}} = \frac{T_{\text{instrumenté}}}{T_{\text{propre}}} = \frac{31{,}89\text{ ms/tick}}{3{,}39\text{ ms/tick}} = \mathbf{9{,}41\times}$$

| Régime Opérationnel (`205` PNJ · CPU Local) | Ticks | Latence Moyenne (`ms/tick`) | Débit (`ticks/s`) | Jours Simulés par Seconde | Observations |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Arrière-plan pur (`0` agent hydraté)** | `480` | **`0,907 ms/tick`** | **`1 102,5`** | `11,48` jours/s | Population `205` + climat + CogLOD seuls |
| **Production standard (`4` hydratés + Phases 1–8)** | `480` | **`3,390 ms/tick`** | **`295,0`** | **`3,07` jours/s** | **`1` année complète (`35 040t`) en `118,8 s`** |
| **Plat Tier-1 sans cache (`4` hydr., `205` en T1)** | `48` | `6,239 ms/tick` | `160,3` | `1,67` jours/s | **`1,84×`** plus lent que CogLOD + cache |
| **Balayage d'échelle (`0` / `4` / `12` / `24` hydratés)** | `96` ch. | `1,72` / `3,57` / `4,44` / `8,04` | `582` → `124` | `6,06` → `1,30` jours/s | Croissance linéaire douce (`~0,26 ms/tick/PNJ`) |
| **Instrumenté (`cProfile` + `tracemalloc`)** | `480` | `31,890 ms/tick` | `31,4` | `0,33` jours/s | Surcoût d'instrumentation **`9,41×`** |

*Tableau 10. Latences réelles propres comparées aux latences instrumentées sur CPU domestique (`scratch/art06_empirical_data.json`). Confirmation nette de l'hypothèse $H_5$.*

En ajustant par moindres carrés le balayage d'hydratation $N_{\text{hyd}} \in \{0, 4, 12, 24\}$, nous obtenons le modèle prédictif de latence par tick sur `205` habitants :

$$\widehat{T}_{\text{tick}}(N_{\text{hyd}}) \approx \underbrace{1{,}76\text{ ms}}_{\text{base } 205\text{ PNJ + monde}} + \underbrace{0{,}258\text{ ms} \cdot N_{\text{hyd}}}_{\text{coût marginal par agent hydraté}}, \qquad R^2 \approx 0{,}98$$

En vertu de la **Loi d'Amdahl** [40], comme `_evaluate_and_move_npcs()` a déjà été ramené par `CogLOD` + mémoïsation (`75,5 %` de succès cache sur cette exécution ; `78,4 %` lors du balayage focal de l'Article 04) à un plancher de `~1,76 ms`, la simulation d'une région entière comptant `24` personnages simultanément hydratés dotés de leur cortex 6-modal intégral (`8,04 ms/tick`) continue de tourner **`>120×` plus vite que le temps réel** (`1` tick = `15` min simulées = `900 000 ms`).

![Anatomie des Performances CPU (cProfile), Régimes Propres et Courbe d'Échelle Linéaire des Agents Hydratés](images/art06_fig07_perfilado_cpu_cprofile_y_escalado_hidratados.svg)

*Figure 7. (A) Top-10 des fonctions hotspots sous `cProfile` (`480` ticks, `205` PNJ). (B) Comparaison en échelle logarithmique des quatre régimes de latence (`0,91 ms/t` en arrière-plan pur, `3,39 ms/t` en production complète, `6,24 ms/t` en mode plat sans cache et `31,89 ms/t` instrumenté). (C) Courbe empirique de passage à l'échelle linéaire lors de l'hydratation de `0 → 4 → 12 → 24` agents complets (`0,26 ms/tick` par agent supplémentaire).*

---

## 8. Profilage de la Mémoire RAM (`tracemalloc`), Audit `MemoryProfiler` et Garanties Anti-Fuite

Le second axe de l'hypothèse **$H_5$** impose de démontrer que la simulation de `205` PNJ ne souffre ni de fuites mémoire (*memory leaks*) ni d'explosion quadratique $O(N^2)$ au fil des jours et des semaines simulés. Nous combinons deux instruments complémentaires : le traceur natif d'allocations du tas Python (`tracemalloc`, échantillonné tous les `48` ticks = `0,5` jour pendant `5` jours) et l'audit structurel par couches [`PopulationMemoryAudit`](../../../core/memory_profiler.py#L454-L511) ([`MemoryProfiler.profile_agent()`](../../../core/memory_profiler.py#L127-L413)).

### 8.1 Courbe du Tas Python (`tracemalloc`) et Bornes Anti-Fuite

Comme l'illustre le panneau gauche de la **Figure 8**, l'empreinte du tas démarre à **`0,706 Mo`** à `T-0` (catalogue de `205` PNJ, `20` biomes, `162` lieux, `100` parcelles, graphe généalogique 3G et `78` liens initiaux) et croît modérément à mesure que les `4` agents hydratés consignent des souvenirs et que le réseau social s'étend de `78 → 408` liens :
- **Jour 1 (`T-96`) :** `1,606 Mo` courants / `1,660 Mo` pic (`175` liens).
- **Jour 2 (`T-192`) :** `2,027 Mo` courants / `2,126 Mo` pic (`246` liens).
- **Jour 3 (`T-288`) :** `2,976 Mo` courants / `3,076 Mo` pic (`314` liens).
- **Jour 4 (`T-384`) :** `3,498 Mo` courants / `3,795 Mo` pic (`361` liens).
- **Jour 5 (`T-480`) :** **`3,717 Mo` courants / `4,021 Mo` pic** (`408` liens), avec une décélération marquée entre le Jour 4,5 (`3,701 Mo`) et le Jour 5,0 (`3,717 Mo`, soit à peine **`+16 Ko` nets** en une demi-journée).

À cette empreinte Python d'environ `~4 Mo` s'ajoute uniquement le moteur *singleton* partagé de plongements neuronaux ONNX CPU (`paraphrase-multilingual-MiniLM-L12-v2` quantifié : `224,16 Mo` sur disque, chargé une seule fois en mémoire native pour l'ensemble des `205` PNJ). L'absence de croissance illimitée sur des horizons pluriannuels est verrouillée par **quatre plafonds déterministes dans le code** :
1. **Élagage des liens superficiels :** `SocialBondsEngine.prune_stale_stranger_bonds(max_bonds=2500)` borne les arêtes 5D afin d'éviter le plafond quadratique de `20 910` paires.
2. **Plafond de l'archive inactive *Dreaming* :** `SleepTimeDreamingEngine` conserve les souvenirs de forte importance/valence et coupe l'archive inactive à `120` items par agent (**Article 04**).
3. **Fenêtre circulaire des événements et contrats :** `autonomous_events_log` est tronqué aux `150` derniers événements lors de la persistance, `MoralLedger` aux `60` dernières entrées et les `mentorships` inactifs à `200`.
4. **Plongement différé (`lazy_embed=True`) :** les épisodes routiniers ne calculent pas de vecteurs 384d tant qu'ils ne sont pas interrogés ou consolidés, évitant d'allouer des dizaines de milliers de tableaux *float32* redondants.

### 8.2 Ventilation par Couches Cognitives (`MemoryProfiler`)

Le **Tableau 11** et le panneau droit de la **Figure 8** présentent la radiographie réelle renvoyée par [`PopulationMemoryAudit.audit_population()`](../../../core/memory_profiler.py#L480-L484) sur les quatre agents focaux après `5` jours (`480` ticks) :

| Agent Hydraté | Mémoire Totale (`Ko`) | Jetons Estimés Totaux | Épisodique (`items` / `%` octets) | Bi-Temporelle (`faits` / `Ko`) | Graphe Entités (`nœuds+arêtes` / `Ko`) | *Skills* (`n` / `Ko`) | *Core Memory* (`4` blocs / `Ko`) | Diagnostic de Saturation |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Belisario`** | `46,15 Ko` | `4 628` | `90` / `84,5 %` | `8` / `1,83 Ko` | `44` / `1,55 Ko` | `3` / `1,51 Ko` | `1,35 Ko` | `MODERATE` (sain) |
| **`Bruno`** | `39,78 Ko` | `4 314` | `66` / `74,3 %` | `12` / `2,65 Ko` | `66` / `2,58 Ko` | `5` / `2,53 Ko` | `1,64 Ko` | `MODERATE` (sain) |
| **`Valia`** | `28,71 Ko` | `3 699` | `47` / `74,9 %` | `9` / `2,12 Ko` | `40` / `1,25 Ko` | `3` / `1,50 Ko` | `1,70 Ko` | `MODERATE` (sain) |
| **`Tressa`** | `25,93 Ko` | `3 196` | `42` / `75,3 %` | `8` / `1,88 Ko` | `43` / `1,43 Ko` | `2` / `0,97 Ko` | `1,52 Ko` | `MODERATE` (sain) |
| **Moyenne (`4` PNJ)** | **`35,14 Ko`** | **`3 959`** | `61,3` / `77,3 %` | `9,3` / `2,12 Ko` | `48,3` / `1,70 Ko` | `3,3` / `1,63 Ko` | `1,55 Ko` | **`0` alerte `CRITICAL`** |

*Tableau 11. Radiographie couche par couche en octets et en jetons estimés produite par [`core/memory_profiler.py`](../../../core/memory_profiler.py#L127-L484) après `480` ticks. Même avec `3 959` jetons totaux stockés dans le cortex, le récupérateur RRF n'injecte que ~`550` jetons pertinents par tour dans le prompt du LLM.*

![Profilage de la Mémoire RAM (tracemalloc) et Ventilation par Couches Cognitives (MemoryProfiler)](images/art06_fig08_perfilado_ram_tracemalloc_y_memory_profiler.svg)

*Figure 8. (A) Évolution du tas Python mesuré par `tracemalloc` (`0,71 → 3,72 Mo` courants, pic `4,02 Mo`) conjointement à l'expansion des liens 5D (`78 → 408`) et à la synthèse des plafonds anti-fuite. (B) Barres empilées par couche cognitive renvoyées par `MemoryProfiler` sur les quatre agents hydratés au Jour 5 (`74 %–85 %` épisodique, le reste réparti de manière compacte entre bi-temporel, graphe, *skills*, *Core Memory* et HTN).*

---

## 9. Persistance Atomique `SQLite (WAL)`, Exportation `JSON` et Reprise sur Panne (`1j` $\rightarrow$ `30j`)

Un laboratoire de mondes vivants persistants exige que l'intégralité de l'état cognitif, social, économique et législatif survive intact aux redémarrages du serveur ou aux migrations de machine sans corruption partielle [16, 41]. [`SQLiteStateStore`](../../../memory/persistence.py#L34-L732) implémente un stockage transactionnel dans un fichier local unique (`data/aethelgard.db`) configuré avec **`PRAGMA journal_mode=WAL`** (*Write-Ahead Logging* [41]) et **`PRAGMA foreign_keys=ON`** ([`memory/persistence.py#L45-L57`](../../../memory/persistence.py#L45-L57)).

Le mode WAL procure trois avantages décisifs dans un serveur web multithread (`ThreadingHTTPServer`) : (a) les lectures concurrentes de l'observatoire web ne sont jamais bloquées durant une écriture transactionnelle ; (b) l'écriture séquentielle dans le journal `-wal` réduit fortement les synchronisations disque aléatoires (`fsync`), maintenant les latences de sauvegarde à quelques dizaines de millisecondes ; et (c) le bloc `try / commit / except rollback` garantit l'atomicité tout-ou-rien face aux coupures électriques ou aux exceptions.

### 9.1 Schéma Physique Relationnel de `8` Tables

Le **Diagramme 4** présente le schéma physique exact créé par [`SQLiteStateStore._init_schema()`](../../../memory/persistence.py#L59-L162), avec cascade référentielle (`ON DELETE CASCADE`) de `agents` vers les six tables de mémoire cognitive et le magasin clé–JSON `world_state` (`14` clés institutionnelles des Phases 1–8) :

```mermaid
erDiagram
    WORLD_STATE {
        text key PK
        text value_json
        real updated_at
    }
    AGENTS ||--o{ CORE_MEMORY_BLOCKS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ CORTEX_MEMORIES : "ON_DELETE_CASCADE"
    AGENTS ||--o{ BITEMPORAL_FACTS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ ENTITY_RELATIONS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ PROCEDURAL_SKILLS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ ARCHIVAL_DOCUMENTS : "ON_DELETE_CASCADE"

    AGENTS {
        text name PK
        text role
        text current_goal
        int autonomy_unlocked
        int internal_tick
        text pad_json
        text drives_json
        real silver_coins
        text beliefs_json
    }
    CORE_MEMORY_BLOCKS {
        text agent_name PK
        text label PK
        text value
        int char_limit
        int read_only
    }
    CORTEX_MEMORIES {
        text id PK
        text agent_name FK
        text modality
        text content
        int tick
        real importance
        int is_active
        text embedding_json
    }
    BITEMPORAL_FACTS {
        text id PK
        text agent_name FK
        text subject
        text predicate
        text object_value
        int event_tick
        int valid_until_tick
        int is_current
    }
    ENTITY_RELATIONS {
        text agent_name PK
        text source_entity PK
        text target_entity PK
        text relation_type PK
        real weight
        real sentiment
    }
    PROCEDURAL_SKILLS {
        text agent_name PK
        text skill_id PK
        text skill_json
    }
    ARCHIVAL_DOCUMENTS {
        text agent_name PK
        text doc_id PK
        text doc_json
    }
```

*Diagramme 4. Schéma physique (`erDiagram`) des `8` tables relationnelles dans [`memory/persistence.py#L59-L162`](../../../memory/persistence.py#L59-L162). La colonne `agents.pad_json` sérialise l'affect PAD [35], `agents.beliefs_json` persiste les modèles mentaux ToM du 1ᵉʳ et du 2ᵉ ordre [37], et `procedural_skills` stocke les compétences exécutables *Voyager* [2].*

### 9.2 Benchmark Longitudinal `SQLite WAL` et Exportation `JSON` (`1`, `7`, `14` et `30` Jours)

Pour tester l'hypothèse **$H_6$**, nous exécutons un monde comprenant **`205` PNJ et `6` agents hydratés complets** (`Valia`, `Bruno`, `Tressa`, `Belisario`, `Elena`, `Julian`) sur **`30` jours simulés (`2 880` ticks)**, en chronométrant aux jalons `J1`, `J7`, `J14` et `J30` les trois opérations critiques — [`save_world()`](../../../memory/persistence.py#L164-L390), [`load_world()`](../../../memory/persistence.py#L392-L669) dans un `WorldServer` fraîchement instancié à vide, et [`export_json()`](../../../memory/persistence.py#L671-L732) — ainsi que la taille exacte sur disque et le nombre de lignes par table (**Tableau 12** et **Figure 9**) :

| Horizon (`Ticks`) | `save_world` WAL (`ms`) | `load_world` Rechargement (`ms`) | `export_json` (`ms`) | Taille `.db` (`Ko`) | Taille `.json` (`Ko`) | `cortex_memories` | `bitemporal_facts` | `entity_relations` | `procedural_skills` | Liens 5D | Intégrité *Round-Trip* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Jour 1** (`96t`) | **`44,29`** | **`30,78`** | `41,34` | `696,0` | `756,8` | `324` | `36` | `10` | `6` | `184` | **`100 %` OK ✓** |
| **Jour 7** (`672t`) | **`48,33`** | **`31,59`** | `75,94` | `1 152,0` | `1 577,8` | `1 001` | `64` | `28` | `15` | `482` | **`100 %` OK ✓** |
| **Jour 14** (`1 344t`) | `121,03` | `128,24` | `173,02` | `1 444,0` | `1 948,4` | `1 117` | `93` | `36` | `19` | `686` | **`100 %` OK ✓** |
| **Jour 30** (`2 880t`) | **`104,93`** | **`164,30`** | `131,13` | **`1 680,0` (`1,64 Mo`)** | `2 213,2` | **`1 220`** | `119` | `40` | `21` | `1 007` | **`100 %` OK ✓** |

*Tableau 12. Benchmark en direct de persistance atomique `SQLite (WAL)` et d'export scientifique `JSON` sur `205` PNJ et `6` agents hydratés (`scratch/art06_empirical_data.json`). En outre, `world_state` maintient `14` clés institutionnelles constantes, `core_memory_blocks` `24` blocs (`4 × 6` agents) et `archival_documents` croît de `9 → 13` traités.*

![Benchmark de Persistance Atomique SQLite (WAL) et d'Exportation JSON sur des Horizons de 1 à 30 Jours](images/art06_fig09_persistencia_sqlite_wal_y_export_json_30dias.svg)

*Figure 9. (A) Latences de `save_world` (`44–121 ms`), `load_world` (`31–164 ms`) et `export_json` (`41–173 ms`) entre les Jours 1 et 30. (B) Croissance sous-linéaire du fichier `.db` (`696 → 1 680 Ko`) et du vidage `.json` (`757 → 2 213 Ko`). (C) Décompte exact des lignes par table `SQLite` : entre le Jour 7 et le Jour 30 (`+23` jours), `cortex_memories` n'augmente que de `+219` lignes (`+21,9 %`) grâce à la consolidation nocturne *Dreaming* [9], confirmant $H_6$.*

La décélération de la taille de la base de données est éloquente : au cours des `7` premiers jours, la base croît au rythme de `+65,1 Ko/jour` pendant le peuplement des mémoires initiales ; entre le Jour 7 et le Jour 30, une fois que `SleepTimeDreamingEngine` entre en régime stationnaire (déduplication et élagage d'Ebbinghaus), le rythme de croissance tombe à **`+22,9 Ko/jour`** (**`2,84×` plus faible**), permettant de sauvegarder un mois entier de simulation multi-agents dans **`1,64 Mo`** grâce à une sauvegarde atomique en à peine **`0,10 s`**.

Le protocole transactionnel de sauvegarde, d'isolation face aux pannes et de vérification *round-trip* exécuté dans `SQLiteStateStore` est synthétisé dans le **Diagramme 7** (avec le modèle de volume disque projeté $\widehat{V}_{\text{DB}}(D)$) :

$$\widehat{V}_{\text{DB}}(D) \approx \begin{cases} 631 + 65{,}1 \cdot D\text{ Ko} & \text{si } 1 \le D \le 7 \;\;(\text{phase de remplissage initial}) \\ 1\,152 + 22{,}9 \cdot (D - 7)\text{ Ko} & \text{si } D > 7 \;\;(\text{régime stationnaire Dreaming}) \end{cases}$$

```mermaid
sequenceDiagram
    participant WS as "WorldServer (RAM · 205 PNJ)"
    participant ST as "SQLiteStateStore (WAL)"
    participant DB as "data/aethelgard.db + -wal"
    participant WS2 as "Nouveau WorldServer (Rechargement)"

    WS->>ST: save_world(world_server, city_market)
    ST->>DB: BEGIN IMMEDIATE (PRAGMA journal_mode=WAL · foreign_keys=ON)
    ST->>DB: INSERT OR REPLACE world_state (14 blobs Phases 1–8)
    ST->>DB: DELETE FROM agents (CASCADE) + INSERT agents + 6 tables cortex
    alt Sans erreur d'E/S
        ST->>DB: COMMIT atomique (44–121 ms · 0 blocage de lecture)
    else Exception ou panne
        ST->>DB: ROLLBACK intégral (état antérieur intact)
    end
    Note over WS2,DB: Redémarrage à froid du serveur (Crash-Recovery Test)
    WS2->>ST: load_world(ws_reload, city_market)
    ST->>DB: SELECT world_state + 7 tables d'agents (31–164 ms)
    ST-->>WS2: Restaure tick, 205 PNJ, lois as_of, liens, secrets et ToM (100 % OK)
```

*Diagramme 7. Protocole de persistance transactionnelle et de reprise après redémarrage à froid (`sequenceDiagram`) implémenté dans [`memory/persistence.py`](../../../memory/persistence.py#L45-L669).*

---

## 10. Génie Logiciel, Concurrence HTTP *Lock-Free*, Observatoire Web et Suite `pytest` (`67` Tests)

Une architecture de recherche n'est transférable en production et auditable par des tiers que si le code source qui la matérialise est exempt de monolithes fragiles, de fuites de concurrence et d'exceptions passées sous silence [43]. Dans cette section, nous auditons de manière automatisée la base de code principale (`96` fichiers `.py`, `29 665` lignes de code Python, `7` actifs web modulaires) ainsi que l'ensemble actualisé de **`67` tests automatisés** répartis en `14` modules.

### 10.1 Concurrence HTTP *Lock-Free* (`72` Routes REST) et Observatoire Web Modulaire

[`server.py`](../../../server.py) (`258` lignes) sert simultanément l'Observatoire Web statique (`web/`) et répartit en $O(1)$ les **`72` routes REST** explicitement déclarées dans [`core/api_routes.py`](../../../core/api_routes.py) (`713` lignes). Sa conception concurrentielle sépare rigoureusement les routes en quatre tables de répartition selon qu'elles nécessitent une exclusion mutuelle sur `world_server.state_lock` ou qu'elles s'exécutent **hors du verrou global (*lock-free*)** afin d'empêcher qu'une génération lente du LLM local (`10–30 s`) ne gèle les lectures de l'Atlas Cartographique 2D ou du *Brain Inspector* :

- **`GET_LOCKED_ROUTES` (`30` routes, [`core/api_routes.py#L286`](../../../core/api_routes.py#L286)) :** lectures instantanées (`<2 ms`) de l'état du monde, de la carte spatiale, du transit climatique, des cerveaux, de `MemoryProfiler`, de l'évolution, du marché, de la réputation, des factions, de la généalogie, des liens, de la santé et de la justice.
- **`GET_UNLOCKED_ROUTES` (`6` routes *lock-free*, [`core/api_routes.py#L75`](../../../core/api_routes.py#L75)) :** `/api/llm/status`, `/api/llm/models`, `/api/llm/router`, `/api/benchmarks/run`, `/api/benchmarks/ablation` et `/api/benchmarks/compare_baseline`.
- **`POST_LOCKED_ROUTES` (`29` routes, [`core/api_routes.py#L398`](../../../core/api_routes.py#L398)) :** mutations atomiques de simulation, commerce, assemblées, parenté, secrets, santé/justice et persistance (protégée contre la traversée de répertoires *path traversal* et les extensions arbitraires par [`_resolve_safe_persistence_path()`](../../../server.py#L53-L87), qui confine toute lecture/écriture HTTP à l'intérieur de `data/`).
- **`POST_UNLOCKED_ROUTES` (`7` routes *lock-free*, [`core/api_routes.py#L383`](../../../core/api_routes.py#L383)) :** `/api/chat/say`, `/api/chat/whisper`, `/api/llm/config`, `/api/llm/router`, `/api/llm/select`, `/api/llm/benchmark` et `/api/llm/query`.

Le **Diagramme 5** illustre le flux de requêtes concurrentes entre l'Observatoire Web modulaire (`0` CSS/JS *inline*), `ThreadingHTTPServer`, le pare-feu de routes et les moteurs de simulation et de LLM :

```mermaid
flowchart LR
    subgraph WEB ["Observatoire Web Modulaire (0 CSS/JS inline)"]
        HTML["web/index.html (1 793 L)"]
        CSS["web/styles.css (786 L)"]
        CART["cartography_engine.js (2 405 L)<br/>Atlas 2D · 20 Biomes · 30 Passages"]
        APP["app.js (1 871 L)<br/>Chat · Salles · Commerce"]
        BRAIN["brain_modal.js (1 293 L)<br/>Graphes Canvas · Core · as_of"]
        LAB["lab_ui.js (1 099 L)<br/>Laboratoire Phases 2–8 · Benchmarks"]
    end

    subgraph HTTP ["server.py (258 L) · ThreadingHTTPServer"]
        DISP["Dispatch O(1) · core/api_routes.py<br/>72 Endpoints REST"]
        LOCK["59 Routes avec state_lock<br/>30 GET + 29 POST (<2 ms)"]
        FREE["13 Routes Lock-Free<br/>6 GET + 7 POST (LLM / Bench)"]
        SAFE["_resolve_safe_persistence_path()<br/>Anti-Path-Traversal -> data/ uniquement"]
    end

    subgraph CORE ["Backend Cognitif & Persistance"]
        WS["WorldServer (538 L) + 205 PNJ"]
        LLM["Dual LLM Router<br/>Gemma 4 E2B + LFM3 1.7B"]
        DB["SQLiteStateStore (WAL)<br/>data/aethelgard.db"]
    end

    WEB --> DISP
    DISP --> LOCK
    DISP --> FREE
    LOCK --> WS
    LOCK --> SAFE
    SAFE --> DB
    FREE --> LLM
    LLM -. "verrou bref uniquement à l'écriture du tour" .-> WS
```

*Diagramme 5. Architecture de concurrence (`flowchart LR`) du serveur HTTP/REST (`72` routes) et de l'Observatoire Web modulaire (`7` actifs indépendants, `0` CSS/JS *inline*). Les `13` routes *lock-free* découplent les E/S réseau vers le LLM local de l'état partagé du simulateur.*

### 10.2 Suite Automatisée `pytest` (`14` Modules · `67` Tests) et Refactorisation Anti-Monolithe

La couverture de régression couvre `14` fichiers spécialisés dans [`tests/`](../../../tests/) (**Tableau 13** et **Figure 10A**, dont la mesure historique de base portait sur les `13` modules du tronc commun / `64` tests avant l'ajout des `3` tests de *Cognitive Seeding* du Salon des Roses) :

| Fichier de Test (`tests/`) | Tests | Temps (`s`) | Périmètre Vérifié |
| :--- | :---: | :---: | :--- |
| [`test_phase1_core.py`](../../../tests/test_phase1_core.py) | `8` | `0,83` | Catalogue `205` PNJ, `20` biomes, `30` passages, `162` lieux, hygiène legacy* |
| [`test_phase2_research.py`](../../../tests/test_phase2_research.py) | `7` | `86,41` | Bi-temporel `as_of`, RRF 5-canaux, `ToM`, `FastDecisionGate`, *Dreaming*, `CogLOD` |
| [`test_phase3_living_world.py`](../../../tests/test_phase3_living_world.py) | `4` | `22,60` | Gratitude 2 semaines, fraude/rumeur guildienne, traité $\rightarrow$ marché, *seeding* |
| [`test_phase4_real_autonomy.py`](../../../tests/test_phase4_real_autonomy.py) | `6` | `19,79` | Homéostasie D2A, phobies, auto-étude, *ExpeL*, dialogues `PNJ↔PNJ`, ONNX 384d, *LongMemEval* |
| [`test_phase5_longitudinal.py`](../../../tests/test_phase5_longitudinal.py) | `5` | `3,67` | Stabilité `10` jours, HTN anti-boucle, marché artisanal, zéro fuite |
| [`test_phase6_politics_economy.py`](../../../tests/test_phase6_politics_economy.py) | `4` | `16,13` | Climat $\rightarrow$ marché, commerce/prêts, 4 factions, assemblées `as_of`, boycott |
| [`test_phase7_social_family.py`](../../../tests/test_phase7_social_family.py) | `4` | `0,62` | Généalogie 3G, anti-consanguinité, naissances, mentorat, secrets ToM 2ᵉ ordre, népotisme |
| [`test_phase8_health_justice_and_eval.py`](../../../tests/test_phase8_health_justice_and_eval.py) | `3` | `46,24` | Santé (`6` guérisseuses), justice (`18` gardes), comparaison v40 vs. `4K` |
| [`test_dual_llm_router.py`](../../../tests/test_dual_llm_router.py) | `6` | `1,85` | Anti-*thrashing*, serveur mock OpenAI, *bypass* secondaire, `reasoning_effort`, FACS |
| [`test_persistence_and_cli.py`](../../../tests/test_persistence_and_cli.py) | `3` | `1,16` | Sauvegarde/rechargement `SQLite WAL`, export JSON, commandes CLI (`main.py`) |
| [`test_block1_perf_security.py`](../../../tests/test_block1_perf_security.py) | `6` | `4,40` | Protection *path traversal*, E/S *lock-free*, cache mémoïsation, bornes de collections |
| [`test_block2_modularization.py`](../../../tests/test_block2_modularization.py) | `4` | `0,80` | Zéro CSS/JS *inline*, résolution statique à `100 %` des `onclick`, intégrité modulaire web |
| [`test_block3_backend_architecture.py`](../../../tests/test_block3_backend_architecture.py) | `4` | `0,06` | `0` `except: pass` silencieux, table de `72` routes REST, services découplés |
| [`test_salon_de_las_rosas_seeding.py`](../../../tests/test_salon_de_las_rosas_seeding.py) | `3` | `2,82` | `5` présets *Cognitive Seeding* du Salon des Roses, `PAD`/bi-temporel et `SQLite WAL` |
| **Total Suite `pytest` (actualisée)** | **`67`** | **`175,32 s`** *(en direct)* | **`67/67` PASS (`100 %`)** *(mesure antérieure de base sur `13` modules : `64` tests en `211,26 s`)* |

*Tableau 13. Ventilation complète des `14` modules de test dans [`tests/`](../../../tests/). Lors de la vérification en direct la plus récente sur l'arborescence propre actuelle, **`67/67` (`100 %`)** ont réussi en `175,32 s` (les `13` modules du tronc commun illustrés sur la Figure 10A correspondent à l'exécution de profilage précédente de `64` tests en `211,26 s`, enrichie ultérieurement des `3` tests de l'étude de cas [Le Salon des Roses](salon_de_las_rosas/README.md)).*

En parallèle, le **Tableau 14** et la **Figure 10B–C** certifient le démantèlement quantitatif des six monolithes initiaux et les métriques de qualité statique vérifiées par analyse de l'Arbre de Syntaxe Abstraite (`ast.parse`) sur l'ensemble des **`96` fichiers Python** :

| Module Historique Refactorisé | LOC Avant | LOC Après (Audité) | Réduction (%) | Stratégie de Décomposition Appliquée |
| :--- | :---: | :---: | :---: | :--- |
| [`experiments/benchmarks/`](../../../experiments/benchmarks/__init__.py) | `1 756` | **`98`** (façade) | **`−94,4 %`** | Paquet en 3 *mixins* (`memory`, `autonomy`, `society`) |
| [`core/world_catalog.py`](../../../core/world_catalog.py) | `5 302` | **`434`** | **`−91,8 %`** | Extraction des données vers `data/world_catalog_npcs.json` |
| [`main.py`](../../../main.py) | `942` | **`146`** | **`−84,5 %`** | Dispatch `O(1)` dans `core/cli_commands.py` |
| [`web/index.html`](../../../web/index.html) | `7 323` | **`1 793`** | **`−75,5 %`** | Séparation totale en `6` JS + `styles.css` (`0` *inline*) |
| [`core/world_server.py`](../../../core/world_server.py) | `1 810` | **`538`** | **`−70,3 %`** | Patron Façade + 3 services (`chat`, `brain`, `economy_politics`) |
| [`server.py`](../../../server.py) | `833` | **`258`** | **`−69,0 %`** | Tables explicites de `72` routes dans `core/api_routes.py` |
| **Audit AST Global (`96` fichiers `.py`)** | — | **`29 665` LOC** | — | **`0` bloc `except: pass` silencieux vérifié** |

*Tableau 14. Audit d'ingénierie modulaire et de qualité statique mesuré directement sur le dépôt (`scratch/art06_empirical_data.json`).*

![Couverture Pytest (64 Tests en 13 Modules), Réduction des Monolithes et Concurrence HTTP Lock-Free](images/art06_fig10_suite_pytest_64_y_refactorizacion_modular.svg)

*Figure 10. (A) Durées exactes et nombre de tests dans les `13` fichiers `pytest`. (B) Réduction des lignes de code comprise entre `−69,0 %` et `−94,4 %` sur les six monolithes historiques. (C) Cartes d'hygiène statique et de concurrence : `72` routes REST (`13` *lock-free*), `0` bloc `except: pass` sur `96` fichiers Python et `0` code CSS/JS *inline*.*

### 10.3 Inventaire de l'Observatoire Web Interactif et Outils CLI d'Inspection

L'observabilité scientifique en temps réel ne dépend d'aucun *framework* externe ni d'aucun compilateur *frontend* fragile : elle est servie directement en HTML5/CSS3/ES6 pur depuis [`web/`](../../../web/) aux côtés de deux interfaces de terminal auditables ([`main.py`](../../../main.py) et [`inspect_brain.py`](../../../inspect_brain.py)), détaillées dans le **Tableau 14b** :

| Actif / Point d'Entrée | Taille (`LOC` / `Ko`) | Responsabilité Scientifique et Opérationnelle |
| :--- | :---: | :--- |
| [`web/index.html`](../../../web/index.html) | `1 793 L` (`136,1 Ko`) | Squelette sémantique de l'Observatoire (`0` CSS/JS *inline*, `100 %` des `onclick` vérifiés dans `test_block2`) |
| [`web/styles.css`](../../../web/styles.css) | `786 L` (`19,8 Ko`) | Système visuel sombre de console scientifique, modales, onglets et adaptativité |
| [`web/cartography_engine.js`](../../../web/cartography_engine.js) | `2 405 L` (`95,7 Ko`) | Atlas Fantastique 2D panoramique sur Canvas : `20` biomes, `30` passages avec coupures climatiques en direct et `205` marqueurs |
| [`web/app.js`](../../../web/app.js) | `1 871 L` (`100,6 Ko`) | Orchestrateur des salles, chat principal, chuchotements ToM, marché territorial, commerce et simulation pas à pas |
| [`web/brain_modal.js`](../../../web/brain_modal.js) | `1 293 L` (`60,8 Ko`) | *Brain Inspector* interactif : graphes Canvas épistémique/épisodique, éditeur *Core Memory*, requêtes `as_of`, `MemoryProfiler` et *Cognitive Seeding* |
| [`web/lab_ui.js`](../../../web/lab_ui.js) | `1 099 L` (`60,0 Ko`) | Panneau de Laboratoire Phases 2–8 : exécution depuis le navigateur des `20` benchmarks, ablation, assemblées, généalogie, secrets, santé/justice et `SQLite` |
| [`web/avatars_svg.js`](../../../web/avatars_svg.js) + [`web/offline_data.js`](../../../web/offline_data.js) | `493 L` (`265,8 Ko`) | Générateur procédural déterministe de portraits SVG par trait/métier et jeu statique de secours du catalogue pour aperçu hors ligne |
| [`main.py`](../../../main.py) + [`inspect_brain.py`](../../../inspect_brain.py) | `263 L` (`9,2 Ko`) | Console REPL (`CLI_COMMAND_HANDLERS`) et visionneuse forensique tabulaire de cortex sans navigateur |

*Tableau 14b. Inventaire complet de la couche d'observabilité web et CLI du laboratoire (`0` dépendance npm/bundler, démarrage instantané via `python server.py 8000`).*

---

## 11. État de l'Art, Menaces à la Validité, Manuel de Reproductibilité et Feuille de Route (`v41–v45`)

### 11.1 Positionnement Multidimensionnel face à l'État de l'Art

La **Figure 11** synthétise le positionnement structurel d'Aethelgard v40 par rapport à huit plateformes emblématiques issues de deux communautés qui avaient historiquement évolué séparément : les **systèmes de mémoire pour agents** (*Letta/MemGPT* [8, 9], *Zep/Graphiti* [10], *Mem0* [11], *A-MEM* [12], *HippoRAG 2* [13], *SuperLocalMemory 4.0* [14], *Hindsight* [15], *MemoryLake* [16], *MemoryLayer* [17], *Supermemory* [18]) et les **simulateurs de mondes vivants et sociétés génératives** (*Generative Agents* [1], *Concordia* [24], *Project Sid* [22], *AgentSociety* [23], *Humanoid Agents* [25], *D2A* [26], *Comme il Faut* / *Talk of the Town* [38], *CoALA* [7]).

![Positionnement Multidimensionnel face à l'État de l'Art sur 8 Axes Architecturaux](images/art06_fig11_comparativa_multidimensional_estado_del_arte.svg)

*Figure 11. (A) Polygone radar à 8 axes comparant Aethelgard v40 à *Project Sid/AgentSociety*, *Letta/Zep* et *Generative Agents*. (B) Matrice comparative détaillée de `8` plateformes de référence selon l'échelle, la bi-temporalité, la résolution à `0` jeton, l'autonomie `D2A+HTN`, les institutions sociales et l'exécution locale sur CPU.*

La contribution différentielle d'Aethelgard v40 consiste à **unifier ces deux hémisphères dans un même plan de contrôle *local-first*** : alors que les gestionnaires de mémoire pure (*Letta*, *Zep*, *SuperLocalMemory*) excellent en récupération mais sont dépourvus de topologie climatique, d'économie, de gouvernance, de parenté ou de santé/justice, et que les simulateurs massifs dans le nuage (*Project Sid*, *AgentSociety*) manifestent des phénomènes sociaux au prix de budgets colossaux de jetons cloud sans requêtes bi-temporelles `as_of` ni *gating* sous-milliseconde, Aethelgard v40 réunit **les deux moitiés sur CPU domestique en `3,39 ms/tick` et `4 Mo` de tas Python**.

### 11.2 Menaces à la Validité (*Threats to Validity*)

Conformément au cadre taxonomique de Wohlin et al. [42], nous documentons avec rigueur et transparence les **quatre familles de menaces à la validité** présentes dans cette évaluation (**Tableau 15**) :

| Type de Validité | Menace Spécifique Identifiée | Impact Potentiel | Atténuation Appliquée en v40 et Travaux Futurs |
| :--- | :--- | :--- | :--- |
| **Validité Interne** | Distorsion temporelle introduite par l'instrumentation (`cProfile` + `tracemalloc` = surcoût `9,41×`) et variabilité thermique CPU lors de l'inférence LLM | Surestimer les latences réelles ou confondre le *jitter* du SE avec des régressions | Séparation stricte entre chronométrage propre et instrumenté ; répliques appariées Run 1 et Run 2 sur graine commune (`seed=42`) |
| **Validité de Construit** | L'estimateur `len(text)/3.8` et la vérification par mots-clés sur les `4` sondes en direct constituent des approximations de la qualité pragmatique | Risque de ne pas capter des nuances stylistiques fines ou une cohérence dramatique de longue haleine | Complété par les `prompt_tokens` réels de `Gemma 4 E2B`, la diversité Jaccard/TTR/FACS et *LongMemEval* `20Q` avec abstention ; une évaluation humaine en aveugle sera ajoutée en `v43` |
| **Validité Externe** | Expériences en direct centrées sur la langue espagnole et deux modèles locaux (`Gemma 4 E2B` + `LFM3 1.7B`) sur un catalogue de `205` PNJ | Généralisation encore à établir pour d'autres langues (EN/FR/DE), modèles (`Qwen 2.5/3`, `Llama 3.2`) et populations `>1 000` [21] | Les plongements multilingues ONNX 384d supportent déjà 50+ langues ; `v43–v45` (`R7`, `R8`, `R9`) étendront le banc multilingue et fédéré |
| **Validité Statistique** | La confrontation directe en ligne compte $n = 4$ sondes (limitée par le temps CPU de `46 s` en `4K`) et *LongMemEval* compte $n = 20$ items | Intervalles de confiance larges sur les petits échantillons par sous-catégorie | Emploi rigoureux des intervalles **Wilson Score 95 %** [39], agrégation multi-horizons (`60/60`, IC `[94,0–100 %]`) et ablation sur `5` graines ($\pm 1\sigma$) |

*Tableau 15. Audit formel des menaces à la validité (interne, de construit, externe et statistique) selon Wohlin et al. [42].*

### 11.3 Manuel Exact de Reproductibilité (Pas à Pas)

Dans le respect des principes de science computationnelle reproductible [43, 44], tout chercheur peut répliquer **100 % des résultats, tableaux et rapports des Articles 01–06** sur une machine locale sans clés ni API externes au moyen des commandes exactes suivantes depuis la racine du dépôt :

```bash
# 1. Préparation de l'environnement reproductible (Python 3.10+ / 3.14 recommandé)
pip install -r requirements.txt

# 2. Niveau 1 — Suite complète de régression et d'ingénierie (67 tests en 14 modules)
python -m pytest -v

# 3. Niveau 2 — Batterie maîtresse des 20 benchmarks scientifiques (Phases 1–8, ~26 s)
python -m experiments.benchmarks

# 4. Niveau 3 — Évaluation standard LongMemEval/LoCoMo (20Q) et Ablation Multi-Graines
python -m experiments.ablation_and_external_eval

# 5. Niveau 4 — Évaluation comparative longitudinale à 91 jours (génère data/comparative_eval_report.json)
python -m experiments.comparative_llm_eval

# 6. Niveau 5 — Simulation appariée à 90 jours (requiert LM Studio sur http://localhost:1234/v1 pour la branche LLM)
python -m experiments.seasonal_llm_vs_heuristic_eval

# 7. Étude de Cas Micro-Sociologique à 90 jours — Le Salon des Roses (5 résidentes ensemencées)
python -m experiments.salon_de_las_rosas_90d_eval

# 8. Lancement de l'Observatoire Web Interactif (Atlas 2D, Brain Inspector, Laboratoire Phases 2–8)
python server.py 8000
# Ouvrir http://localhost:8000  |  Mode console interactive : python main.py
```

### 11.4 Feuille de Route Scientifique (`v41` $\rightarrow$ `v45`) : Dix Axes Ouverts Priorisés

Chacune des limites honnêtement identifiées au fil des Articles 01 à 06 se traduit par un axe concret d'ingénierie et de recherche hiérarchisé dans la matrice **Impact Scientifique vs. Coût Computationnel** de la **Figure 12** et organisé selon le cycle d'évolution continue du **Diagramme 6** :

1. **`R1` (`v41`, fort impact / faible coût) :** unifier `SocialKnowledgeDiffusionEngine` et `RumorEpidemicEngine` au sein d'un graphe épidémique unique doté d'une signature de provenance (`0,40`), d'une mutation PAD et d'un filtre sceptique.
2. **`R2` (`v41`) :** étendre l'héritage dans `KinshipEngine` à la propriété des ateliers/locaux, aux inventaires ainsi qu'à la dévolution *bona vacantia* au Trésor Communal en l'absence d'héritiers.
3. **`R3` (`v41`) :** instaurer un **Sénat Comtal Bicaméral** / quorum pondéré par guildes (afin de tempérer la supermajorité censitaire de `72,2 %` des artisans, dans l'esprit des institutions polycentriques d'Ostrom [36]).
4. **`R4` (`v42`) :** ajouter un *Cross-Encoder* local ONNX léger sur le Top-10 RRF afin de combler le dernier échec de *LongMemEval* (`19/20 → 20/20`) sans dépasser `+15 ms`.
5. **`R5` (`v42`) :** étendre une propagation épidémiologique légère (`SIR`) aux PNJ des Tiers 2 et 3 de `CogLOD` afin de simuler des vagues saisonnières régionales complètes.
6. **`R6` (`v43`) :** ajouter un tour optionnel de persuasion rhétorique et d'amendements parlementaires via LLM en Tier 1 avant l'exécution de la fonction de vote auditable.
7. **`R7` (`v43`) :** déployer une batterie d'évaluation multilingue (`ES/EN/FR/DE`) sur le même noyau ONNX 384d.
8. **`R8` (`v44`) :** mettre en œuvre un routage hétérogène multi-modèles (`3+` profils `Qwen`/`Gemma`/`LFM3`) avec décodage spéculatif quantifié 4-bit.
9. **`R9` (`v45`) :** fédération distribuée de `5` régions interconnectées franchissant le cap des **`1 000+` PNJ persistants** [21] avec migrations et commerce interrégional.
10. **`R10` (`v42`) :** exportation standard *OpenTelemetry* / *Prometheus* pour la supervision des latences et de la mémoire dans Grafana.

![Feuille de Route Scientifique v41–v45 : Matrice Impact Scientifique vs. Complexité Computationnelle et Calendrier par Versions](images/art06_fig12_hoja_de_ruta_cientifica_v41_v45.svg)

*Figure 12. (À gauche) Matrice de priorisation des `10` initiatives `R1`–`R10` selon l'impact scientifique et la complexité d'ingénierie. (À droite) Regroupement par jalons de publication de `v41` jusqu'à la fédération multi-régionale `v45`.*

```mermaid
stateDiagram-v2
    [*] --> v40_Base : "Série 01–06 publiée · 20/20 Bench · 91j (98,9 %)"
    v40_Base --> v41_Institucional : "R1 Diffusion unifiée + R2 Biens immobiliers + R3 Sénat"
    v41_Institucional --> v42_Precision : "R4 Cross-Encoder (20/20) + R5 SIR CogLOD + R10 OTel"
    v42_Precision --> v43_Deliberacion : "R6 Débat LLM Tier 1 + R7 Éval ES/EN/FR/DE"
    v43_Deliberacion --> v44_MultiLLM : "R8 Pool hétérogène 3+ modèles (Qwen/Gemma/LFM3)"
    v44_MultiLLM --> v45_Federacion : "R9 5 Régions fédérées (1 000+ PNJ)"
    v45_Federacion --> [*] : "Invariant préservé : 0 tok/tick arrière-plan + SQLite as_of"
```

*Diagramme 6. Cycle évolutif (`stateDiagram-v2`) de la feuille de route scientifique `v40 → v45`, préservant à chaque itération les trois invariants fondateurs du laboratoire.*

---

## 12. Synthèse Finale de la Série (Articles 01–06) et Conclusions

Ce sixième article clôt la première série complète de documentation scientifique de **NPC Cognitive Lab (Aethelgard v40)**. Pris dans leur ensemble, les six travaux — plus de **`57 000` mots techniques**, **`51` figures éditoriales et vectorielles SVG**, **`23` diagrammes Mermaid** et **`205` entrées bibliographiques tracées** — démontrent une thèse unifiée :

> **La voie vers des mondes virtuels véritablement vivants, persistants et extensibles sur matériel local ne consiste pas à agrandir indéfiniment la fenêtre de contexte du LLM, mais à découpler la cognition structurelle du modèle génératif.**

En confiant chaque responsabilité au substrat computationnel adapté — selon la taxonomie *CoALA* [7], l'architecture duale Système 1 / Système 2 de Kahneman [33] et le principe *Hindsight* [15] — le système intègre six couches cohérentes :
1. **Architecture découplée et topologie régionale ([Article 01](01_introduccion_arquitectura_cognitiva_desacoplada.md)) :** `205` PNJ, `20` biomes, `30` passages, `162` lieux et `100` parcelles persistés sur disque.
2. **Mémoire 6-modale bi-temporelle ([Article 02](02_cortex_6modal_bitemporal_core_memory_rrf.md)) :** `BiTemporalMemoryStore` (`as_of`), `CoreMemory` auto-éditable et recherche hybride RRF à `5` canaux (`ONNX 384d` + `BM25` + *Spreading Activation* + `PAD` + `A-MEM`), démontrée par ablation (`0,9014` contre `0,1643` lexical) et *LongMemEval* (`19/20`).
3. **Jugement sous-milliseconde et routage dual ([Article 03](03_fast_decision_gating_sistema12_enrutador_dual_llm.md)) :** `FastDecisionGate` en `<0,05 ms` et `0` jeton + Routeur Dual local (`Gemma 4 E2B` + `LFM3 1.7B`) affichant `0` *fallback* et `+55,8 %` d'accélération au Run 2.
4. **Autonomie intrinsèque et passage à l'échelle ([Article 04](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md)) :** `9` pulsions `D2A` [25, 26], `Utility GOAP` + `7` archétypes phobiques, `HTN` + *Voyager* [2], *ExpeL/Reflexion* [27, 28], consolidation nocturne *Dreaming* [9, 34] et `CogLOD` + mémoïsation (`3,39 ms/tick` en production).
5. **Société institutionnelle émergente ([Article 05](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md)) :** économie climat $\rightarrow$ passages $\rightarrow$ marché, gouvernance à `4` factions [36], réputation sur `5` niveaux, généalogie 3G anti-consanguinité [38], réseau 5D, secrets à Théorie de l'Esprit du 2ᵉ ordre (*Sally–Anne* [37]), santé solidaire et justice comtale.
6. **Validation empirique intégrale et reproductibilité (présent Article 06) :** **`12/12` (`100 %`) à `91` jours** avec **`98,9 %` d'économie de jetons** (compression `89,1×`), **`20/20` benchmarks PASS**, **`4/4` contre `0/4`** en direct avec `Gemma 4 E2B` au Jour 90, **`4,02 Mo`** de pic du tas `tracemalloc`, **`1,64 Mo`** en `SQLite WAL` à `30` jours avec `100 %` d'intégrité, **`72` routes REST** (`13` *lock-free*) et **`0` bloc `except: pass`**.

Les six hypothèses falsables ($H_1$–$H_6$) ont été confirmées quantitativement sans recourir à une infrastructure cloud ni à des évaluations opaques. Aethelgard v40 s'établit ainsi comme une plateforme ouverte, vérifiable et extensible pour la prochaine génération de recherches sur les agents autonomes et les sociétés synthétiques persistantes.

---

## 13. Références Bibliographiques

[1] Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023. arXiv:2304.03442. https://arxiv.org/abs/2304.03442

[2] Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291. https://arxiv.org/abs/2305.16291

[3] Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). *Large Language Models and Games: A Survey and Roadmap*. IEEE Transactions on Games. arXiv:2402.18659. https://arxiv.org/abs/2402.18659

[4] Mian, M., et al. (2026). *LLM-Based NPCs in Video Games: A Systematic Mapping Study*. arXiv:2611.05427. https://arxiv.org/abs/2611.05427

[5] Molino, A., et al. (2026). *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine*. arXiv:2611.11064. https://arxiv.org/abs/2611.11064

[6] Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023). *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions*. arXiv:2310.02172. https://arxiv.org/abs/2310.02172

[7] Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2024). *Cognitive Architectures for Language Agents (CoALA)*. Transactions on Machine Learning Research (TMLR). arXiv:2309.02427. https://arxiv.org/abs/2309.02427

[8] Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems (Letta)*. arXiv:2310.08560. https://arxiv.org/abs/2310.08560

[9] Letta Documentation (2025–2026). *Memory Blocks, Sleep-Time Compute & Dreaming*. https://docs.letta.com/configuration/memory

[10] Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory (Graphiti)*. arXiv:2501.13956. https://arxiv.org/abs/2501.13956

[11] Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. arXiv:2504.19413. https://arxiv.org/abs/2504.19413

[12] Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. arXiv:2502.12110. https://arxiv.org/abs/2502.12110

[13] Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)*. arXiv:2502.14802. https://arxiv.org/abs/2502.14802

[14] Bhardwaj, A., et al. (2026). *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, Bi-Temporal Recall, and Verifiable Transactions*. arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1

[15] Vectorize / Hindsight (2026). *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers*. https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models

[16] MemoryLake (2026). *Persistent AI Memory for Games & Best Memory Systems for AI Game NPCs and Worlds*. https://www.memorylake.ai/solutions/games

[17] Scitrera (2025–2026). *MemoryLayer: Memory Infrastructure for AI Agents*. https://memorylayer.ai/

[18] Supermemory AI (2025–2026). *Memory Engine for AI: A Brain-Inspired Design*. https://supermemory.ai/blog/memory-engine/

[19] Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*. Proceedings of ICLR 2025. arXiv:2410.10813. https://arxiv.org/abs/2410.10813

[20] Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024). *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo)*. Proceedings of ACL 2024. arXiv:2402.17753. https://arxiv.org/abs/2402.17753

[21] Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024). *Generative Agent Simulations of 1,000 People*. arXiv:2411.10109. https://arxiv.org/abs/2411.10109

[22] Altera.AL, Yang, R., et al. (2024). *Project Sid: Many-agent simulations toward AI civilization*. arXiv:2411.00114. https://arxiv.org/abs/2411.00114

[23] Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025). *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. https://arxiv.org/abs/2502.08691

[24] Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., Cunningham, W. A., Osindero, S., Karmon, D., & Leibo, J. Z. (2023). *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space using Concordia*. Google DeepMind. arXiv:2312.03664. https://arxiv.org/abs/2312.03664

[25] Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023). *Humanoid Agents: Platform for Simulating Human-like Generative Agents*. Proceedings of EMNLP 2023. arXiv:2310.05418. https://arxiv.org/abs/2310.05418

[26] Wang, Y., et al. (2024). *D2A: Desire-Driven Autonomy for Generative Agents*. arXiv:2412.17152. https://arxiv.org/abs/2412.17152

[27] Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024). *ExpeL: LLM Agents Are Experiential Learners*. Proceedings of AAAI 2024. arXiv:2308.10144. https://arxiv.org/abs/2308.10144

[28] Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. Advances in NeurIPS 2023. arXiv:2303.11366. https://arxiv.org/abs/2303.11366

[29] Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. Transactions of the Association for Computational Linguistics (TACL), 12, 157–173. arXiv:2307.03172. https://arxiv.org/abs/2307.03172

[30] Cormack, G. V., Clarke, C. L. A., & Buettcher, S. (2009). *Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods*. Proceedings of ACM SIGIR 2009, 758–759.

[31] Robertson, S., & Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. Foundations and Trends in Information Retrieval, 3(4), 333–389.

[32] Reimers, N., & Gurevych, I. (2020). *Making Monolingual Sentence Embeddings Multilingual using Knowledge Distillation*. Proceedings of EMNLP 2020. arXiv:2004.09813. https://arxiv.org/abs/2004.09813

[33] Kahneman, D. (2011). *Thinking, Fast and Slow*. Farrar, Straus and Giroux, New York.

[34] Ebbinghaus, H. (1885). *Über das Gedächtnis: Untersuchungen zur experimentellen Psychologie*. Duncker & Humblot, Leipzig.

[35] Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. MIT Press, Cambridge, MA.

[36] Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press.

[37] Premack, D., & Woodruff, G. (1978) & Wimmer, H., & Perner, J. (1983). *Does the chimpanzee have a theory of mind?* Behavioral and Brain Sciences, 1(4), 515–526 · *Beliefs about beliefs: Representation and constraining function of wrong beliefs in young children's understanding of deception*. Cognition, 13(1), 103–128.

[38] McCoy, J., Treanor, M., Samuel, B., Reed, A. A., Mateas, M., & Wardrip-Fruin, N. (2014) & Ryan, J., Mateas, M., & Wardrip-Fruin, N. (2016). *Social Story Worlds with Comme il Faut* (IEEE TCIAIG, 6(2), 97–112) · *Characters Who Speak Their Minds: Dialogue Generation in Talk of the Town* (AAAI AIIDE 2016).

[39] Wilson, E. B. (1927). *Probable inference, the law of succession, and statistical inference*. Journal of the American Statistical Association, 22(158), 209–212.

[40] Amdahl, G. M. (1967). *Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities*. Proceedings of AFIPS Spring Joint Computer Conference, 483–485.

[41] Hipp, D. R. (2020). *SQLite Write-Ahead Logging (WAL) & Atomic Commit Architecture*. SQLite Engineering Documentation. https://www.sqlite.org/wal.html

[42] Wohlin, C., Runeson, P., Höst, M., Ohlsson, M. C., Regnell, B., & Wesslén, A. (2012). *Experimentation in Software Engineering*. Springer-Verlag, Berlin/Heidelberg.

[43] Peng, R. D. (2011). *Reproducible Research in Computational Science*. Science, 334(6060), 1226–1227.

[44] Pineau, J., Vincent-Lamarre, P., Sinha, K., Larivière, V., Beygelzimer, A., d'Alché-Buc, F., Fox, E., & Larochelle, H. (2021). *Improving Reproducibility in Machine Learning Research (A Report from the NeurIPS 2019 Reproducibility Program)*. Journal of Machine Learning Research (JMLR), 22(164), 1–20.

---

> ⬅️ [Retour au README principal](../../../README.fr.md) · 📚 [Index de la Série (Complète 6/6)](README.md) · ◀️ [Article 05 : Société Émergente, Gouvernance, Parenté 3G, Secrets ToM et Justice](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · 🌹 [Sous-série : Le Salon des Roses (6/6)](salon_de_las_rosas/README.md)
