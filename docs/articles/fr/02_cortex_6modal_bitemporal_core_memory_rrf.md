# Article 02 — Cortex de Mémoire 6-Modal, Stockage Bi-Temporel, Core Memory Auto-Éditable et Recherche Hybride RRF à 5 Canaux

> ⬅️ [Retour au README principal](../../../README.fr.md) · 📚 [Index de la Série](README.md) · ◀️ [Article 01 : Introduction](01_introduccion_arquitectura_cognitiva_desacoplada.md) · ▶️ [Article 03 : FastDecisionGate et Routeur Dual LLM](03_fast_decision_gating_sistema12_enrutador_dual_llm.md)  
> 🌐 **Langue / Language:** [🇪🇸 Español](../02_cortex_6modal_bitemporal_core_memory_rrf.md) · [🇬🇧 English](../en/02_cortex_6modal_bitemporal_core_memory_rrf.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../de/02_cortex_6modal_bitemporal_core_memory_rrf.md)
>
> **Série :** NPC Cognitive Lab — Documentation Scientifique Intégrale (Article 02 sur 06)  
> **Modules audités :** [`memory/cognitive_cortex.py`](../../../memory/cognitive_cortex.py), [`memory/bi_temporal.py`](../../../memory/bi_temporal.py), [`memory/core_memory.py`](../../../memory/core_memory.py), [`memory/memory_tools.py`](../../../memory/memory_tools.py), [`memory/embeddings.py`](../../../memory/embeddings.py), [`memory/skill_library.py`](../../../memory/skill_library.py), [`memory/knowledge_ingestion.py`](../../../memory/knowledge_ingestion.py), [`memory/dreaming.py`](../../../memory/dreaming.py), [`memory/cognitive_seeding.py`](../../../memory/cognitive_seeding.py), [`memory/persistence.py`](../../../memory/persistence.py)  
> **Évaluation empirique :** `19/20` (**95,0 %**) sur *LongMemEval/LoCoMo 20Q* · `0,9038 ± 0,0235` dans l'étude d'ablation multi-graines (5 graines) · Benchmarks `#1`, `#2`, `#3` et `#5` **PASS**

![Couverture éditoriale du Cortex Cognitif 6-Modal et du Graphe Bi-Temporel d'Aethelgard v40](../images/art02_portada_cortex_6modal.png)

---

## Résumé (*Abstract*)

La plupart des implémentations initiales de mémoire pour agents pilotés par des Grands Modèles de Langage (LLM) se résument à une base de données vectorielle plate couplée à une *Retrieval-Augmented Generation* (RAG) statique. Bien qu'utile pour la recherche documentaire passive, cette approche échoue systématiquement dans les mondes vivants persistants : elle écrase ou confond faits obsolètes et vérités courantes, mélange rumeurs rapportées par des tiers et vécus directs, ne dispose pas de liens associatifs entre épisodes éloignés dans le temps et laisse croître sans limite le bruit routinier en mémoire.

Ce deuxième article dissèque en profondeur le sous-système de mémoire de **NPC Cognitive Lab (Aethelgard v40)**, articulé autour de [`VanguardCognitiveCortex`](../../../memory/cognitive_cortex.py). Nous détaillons : (1) sa hiérarchie en trois plans qui combine une **Core Memory auto-éditable** en contexte (patron *Letta/MemGPT* avec 5 outils `<memory_ops>` et repli déterministe à 0 jeton), un **stockage cognitif unifié à 6 modalités** (`BACKGROUND`, `FACT`, `EVENT`, `DIALOGUE`, `REFLECTION`, `SKILL`) augmenté d'une mémoire archivistique Tier 2 et d'une persistance transactionnelle **SQLite WAL** ; (2) le stockage **bi-temporel** [`BiTemporalMemoryStore`](../../../memory/bi_temporal.py) à remplacement non destructif, renforcement épistémique idempotent et requêtes exactes `query_as_of(tick)` sur intervalles semi-ouverts ; (3) le moteur de recherche hybride **RRF à 5 canaux** (plongements neuronaux **ONNX CPU 384d** à dégradation résiliente sur 3 niveaux, **Okapi BM25** en espagnol avec `@lru_cache`, **Spreading Activation** multi-sauts sur graphe d'entités, décroissance exponentielle d'Ebbinghaus et saillance affective PAD), protégé par une **porte sémantique** $g(d) \in \{0{,}25, 1{,}00\}$ et amplifié par des liens associatifs rétrospectifs **A-MEM** ; et (4) le cycle de vie complet d'**ingestion documentaire en 4 couches**, de **Cognitive Seeding** et de **consolidation nocturne (*Dreaming*)** sous plafonds physiologiques bornés.

Les expériences reproductibles exécutées sur le code actuel confirment une précision globale de **95,0 % (`19/20`)** sur notre suite adaptée *LongMemEval/LoCoMo*, un score composite de **`0,9038 ± 0,0235`** dans l'étude d'ablation sur 5 graines (contre **`0,1643`** pour la *baseline* lexicale exacte, soit un gain net de **`+0,7395`**), des contributions marginales isolées de **`+0,4157` en MRR** pour le canal vectoriel ONNX 384d et de **`+0,6667` en exactitude temporelle** pour la couche bi-temporelle, un **MRR de `0,9167` contre `0,4222`** dans le Benchmark `#2`, un score **F1 de `1,00`** en contradiction épistémique et fausse croyance *Sally-Anne* (Benchmark `#3`), ainsi que des accélérations mesurées de **`4,2×`** par *lazy batch embedding* ONNX (`126,81 → 30,17 ms/élément`) et de **`276,6×`** grâce au cache LRU en tokenisation espagnole. Nous concluons par une analyse transparente du seul échec observé dans *LongMemEval* et des compromis réels de latence sur processeur grand public.

**Mots-clés :** *Cortex Cognitif 6-Modal, Mémoire Bi-Temporelle, Core Memory (Letta/MemGPT), Reciprocal Rank Fusion (RRF), Okapi BM25 Espagnol, Spreading Activation, A-MEM, Dreaming, Étude d'Ablation, LongMemEval.*

---

## 1. Introduction : Pourquoi le RAG Plat N'est Pas une Mémoire Agentique

Une confusion fréquente en ingénierie des agents consiste à assimiler la **mémoire cognitive persistante** à un index RAG (*Retrieval-Augmented Generation*) conventionnel [11, 16]. Dans un système RAG statique, le texte est découpé en *chunks*, chaque fragment est projeté dans un espace vectoriel dense et les $K$ plus proches voisins sont extraits par similarité cosinus. Comme le soulignent les revues de *MemoryLake* [16, 17], *CoALA* [22], *Letta* [6, 8], *Zep/Graphiti* [11, 26], *Mem0* [10, 27] et *SuperLocalMemory 4.0* [4], un agent autonome habitant un monde vivant pendant plusieurs mois est confronté à cinq phénomènes qui mettent en échec le RAG plat :

1. **Mutabilité temporelle des faits :** le sac de blé coûte `9 pièces` au tick `T-10`, grimpe à `15 pièces` après une tempête en `T-120` puis se stabilise à `12 pièces` en `T-240`. Un index vectoriel plat renvoie simultanément les trois fragments comme voisins quasi identiques, provoquant des contradictions dans le LLM ; une table clé-valeur à écrasement destructif ne conserve que `12 pièces` et détruit la capacité de répondre à la question *« combien coûtait le blé le jour de la tempête ? »* [12, 26].
2. **Hétérogénéité épistémique et provenance :** une rumeur entendue d'un inconnu (`social_transmission`, confiance `0,72`) ne saurait peser autant qu'un vécu direct (`direct_experience`, confiance `1,00`) ni qu'une compétence physique compilée à partir d'un traité (`literature`, modalité `SKILL`) [1, 14, 16].
3. **Saut associatif multi-sessions (*Multi-Hop Synthesis*) :** si en `T-30` un forgeron remet une clé en bronze destinée aux archives et qu'en `T-150` un coffre ancien apparaît dans ces mêmes archives, les requêtes demandant *« ce qui relie Kaelen au coffre »* échouent lorsque l'index évalue chaque souvenir isolément sans graphe d'entités ni liens rétrospectifs [23, 24, 25].
4. **Saturation par bruit routinier (*Distractor Flooding*) :** à raison de 96 ticks par jour, un habitant accumule des milliers de micro-événements anodins. Sans élagage sélectif de type Ebbinghaus, sans déduplication normalisée et sans porte sémantique à la récupération, les distracteurs récents évincent des souvenirs biographiques cruciaux vieux de plusieurs semaines [7, 13, 28, 29].
5. **Invariance de l'état conscient :** l'identité, le modèle de l'interlocuteur et la tâche active de l'agent doivent demeurer visibles en permanence dans un budget de jetons fixe et borné, éditable par l'agent lui-même au fil de ses apprentissages (*Virtual Context Management*) [5, 6, 9].

La conception de `memory/` dans **Aethelgard v40** résout à la racine ces cinq limitations au moyen d'une architecture de mémoire gouvernée, observable et exécutable intégralement en local [4, 20].

---

## 2. Taxonomie 6-Modale et Hiérarchie en Trois Plans (`VanguardCognitiveCortex`)

La **Figure 1** présente l'anatomie interne complète de [`VanguardCognitiveCortex`](../../../memory/cognitive_cortex.py), structurée en **trois plans complémentaires** : (1) la **Core Memory** résidant dans le *prompt* (RAM consciente bornée), (2) un **stockage unifié à 6 modalités** indexé par RRF + A-MEM, et (3) **quatre magasins spécialisés** (Bi-Temporel, Graphe d'Entités, Bibliothèque de Compétences + Archives Documentaires et SQLite WAL).

![Anatomie interne de VanguardCognitiveCortex en 3 plans](images/art02_fig01_anatomia_cortex_6modal.svg)

*Figure 1. Anatomie de `VanguardCognitiveCortex` dans Aethelgard v40 : Plan 1 (Core Memory XML auto-éditable avec utilisation réelle mesurée chez Valia), Plan 2 (stockage cognitif 6-modal avec politique de plongement Eager vs. Lazy et liens A-MEM) et Plan 3 (magasins Bi-Temporel, Graphe d'Entités, SkillLibrary/Archival et persistance SQLite WAL).*

### 2.1. Unité Atomique `CognitiveMemoryItem` et Taxonomie à 6 Modalités

Chaque trace enregistrée dans `cortex.items` est une instance typée de [`CognitiveMemoryItem`](../../../memory/cognitive_cortex.py#L32-L50) comportant 15 champs explicites : `id` (format déterministe `mem_<npc3>_<mod3>_<seq4>`), `modality`, `content`, `tick`, `timestamp`, `importance` ($\in [0, 1]$), `emotional_valence` ($\in [-1, +1]$), `confidence` ($\in [0, 1]$), `provenance_type` (`direct_experience`, `social_transmission`, `deduction`, `literature`), `source_agent`, `associated_entities`, `keywords`, `metadata`, `is_active` et `embedding`.

Suivant la taxonomie multimodale de *MemoryLake* [15, 16] complétée par le magasin archivistique hors contexte de *Letta* [6] et le typage de *MemoryLayer* [14], le cortex distingue **six modalités actives** plus un **magasin archivistique Tier 2 (`archival_documents`)** :

| Modalité | Rôle Cognitif | Politique de Plongement (`record_memory`) | Synchronisation Automatique | Politique de Rétention dans *Dreaming* |
|---|---|---|---|---|
| **`BACKGROUND`** | Lore du monde, traités assimilés, normes inviolables | *Lazy* (`O(1)` en écriture ; lot à la requête) | Lié à `archival_documents` | **Immunisé contre l'élagage** (persiste toute la vie de l'agent) |
| **`FACT`** | Assertions vérifiables à sujet, prédicat et objet | *Eager* ONNX 384d + lien A-MEM | Assertion automatique dans `BiTemporalMemoryStore` | **Immunisé contre l'élagage** (versionné dans `bi_temporal`) |
| **`EVENT`** | Vécus épisodiques chronologiques à valence PAD | *Eager* si `importance ≥ 0,65` ; *Lazy* si `< 0,65` | Alimente le journal 24h (`get_daily_diary`) | Élagage Ebbinghaus échelonné + plafond `110` actifs |
| **`DIALOGUE`** | Échanges conversationnels avec interlocuteur et sujet | *Eager* ONNX 384d + lien A-MEM | Résume le lien dans `<human>` au sommeil | Élagage Ebbinghaus sauf `protected_landmark` |
| **`REFLECTION`** | Enseignements inductifs de *Dreaming* et règles *ExpeL/Reflexion* | *Eager* (ou *Lazy* en synthèse hors ligne) | Réécrit `<scratchpad>` au sommeil | Plafond `14` réflexions non protégées actives |
| **`SKILL`** | Registre déclaratif de compétences apprises | *Eager* / Ingestion 4-couches | Liée à `ExecutableSkill` dans `SkillLibrary` | **Immunisé contre l'élagage** ; consolidation synaptique réaliste |
| *`archival_documents`* *(Tier 2)* | Texte intégral des livres/traités hors *prompt* | Non plongé en bloc brut ; consultable par `doc_id` | Référencé depuis `BACKGROUND` et `SKILL` | Persisté intégralement dans la table SQLite `archival_documents` |

> **Décision clé d'efficacité (*Eager vs. Lazy Embedding*) :** dans [`record_memory()`](../../../memory/cognitive_cortex.py#L127-L135), la condition `should_embed_eager = (not lazy_embed) and ((mod_up in ("FACT", "REFLECTION", "SKILL", "DIALOGUE")) or (importance >= 0.65))` garantit que les centaines d'événements routiniers générés pendant la simulation populationnelle de 205 PNJ soient enregistrés en temps `O(1)` sans déclencher d'inférence ONNX à chaque tick. Lorsqu'une requête RRF doit les évaluer, `retrieve_hybrid_detailed()` les vectorise en **un seul appel `embed_batch()`**, obtenant une accélération mesurée de **`4,2×`** par élément (Section 7.3).

### 2.2. Diagramme Structurel de Classes et Persistance Transactionnelle SQLite WAL

Pour garantir la reproductibilité expérimentale d'une session à l'autre selon les patrons de mémoire gouvernée adossée à SQL [30], [`SQLiteStateStore`](../../../memory/persistence.py#L34-L170) persiste atomiquement toutes les structures du cortex dans `data/aethelgard.db` avec `PRAGMA journal_mode=WAL` et `PRAGMA foreign_keys=ON` (suppression en cascade `ON DELETE CASCADE` + migrations non destructives des colonnes `embedding_json` et `tom_models_json`) :

```mermaid
classDiagram
    class CognitiveMemoryGraph {
        +str agent_id
        +List~MemoryNode~ memories
        +VanguardCognitiveCortex cortex
        +add_memory()
        +retrieve_hybrid()
    }
    class VanguardCognitiveCortex {
        +Dict~str,CognitiveMemoryItem~ items
        +Set~str~ entities
        +List~EntityRelation~ relations
        +Dict archival_documents
        +float decay_lambda = 0.0008
        +int rrf_k = 15
        +record_memory()
        +_link_memory_amem()
        +spreading_activation()
        +retrieve_hybrid_detailed()
        +assemble_context_briefing()
    }
    class CoreMemoryManager {
        +Dict~str,CoreMemoryBlock~ blocks
        +append(label, content)
        +replace(label, old, new)
        +rewrite(label, new_value)
        +compile_for_prompt()
    }
    class BiTemporalMemoryStore {
        +Dict~str,TemporalFact~ facts
        +assert_fact()
        +query_current_facts()
        +query_as_of(as_of_tick)
        +get_evolution_timeline()
    }
    class HybridEmbeddingEngine {
        +str active_backend
        +int dim
        +embed(text)
        +embed_batch(texts)
        +cosine_similarity(a, b)
    }
    class SkillLibrary {
        +Dict~str,ExecutableSkill~ skills
        +register_skill()
        +find_skill_by_intent()
    }
    class SQLiteStateStore {
        +world_state
        +agents
        +core_memory_blocks
        +cortex_memories
        +bitemporal_facts
        +entity_relations
        +procedural_skills
        +archival_documents
    }

    CognitiveMemoryGraph *-- VanguardCognitiveCortex
    VanguardCognitiveCortex *-- CoreMemoryManager
    VanguardCognitiveCortex *-- BiTemporalMemoryStore
    VanguardCognitiveCortex *-- SkillLibrary
    VanguardCognitiveCortex o-- HybridEmbeddingEngine : singleton partagé
    SQLiteStateStore ..> VanguardCognitiveCortex : persistance WAL atomique
```

---

## 3. Core Memory Auto-Éditable et Outils `<memory_ops>` (Patron Letta / MemGPT)

Directement inspiré par la gestion virtuelle du contexte de *MemGPT* [9] et par les *Memory Blocks* de *Letta* [5, 6, 8], [`CoreMemoryManager`](../../../memory/core_memory.py#L42-L156) maintient **quatre blocs persistants visibles en permanence dans le *system prompt***, chacun encapsulé en XML structuré avec des métadonnées explicites d'occupation (`<metadata chars_current="..." chars_limit="..."/>`) :

| Bloc XML | Finalité Cognitive | Plafond (`char_limit`) | Utilisation Réelle en Trace (`Valia`) | Occupation |
|---|---|---:|---:|---:|
| **`<persona>`** | Identité, métier, traits et ton inébranlables | `2 000` car. | `277` car. (`~69,2` tok) | `13,8 %` |
| **`<human>`** | Modèle dynamique de l'interlocuteur, préférences et historique d'interactions | `1 200` car. | `211` car. (`~52,8` tok) | `17,6 %` |
| **`<active_task>`** | Mission, commande artisanale ou objectif immédiat du tour | `800` car. | `75` car. (`~18,8` tok) | `9,4 %` |
| **`<scratchpad>`** | Notes de travail, promesses en cours et synthèse du dernier sommeil | `800` car. | `265` car. (`~66,2` tok) | `33,1 %` |
| **Total Core Memory** | **RAM consciente fixe en contexte** | **`4 800` car.** | **`828` car. (`~207,0` tok)** | **`17,3 %`** |

Lorsqu'une opération `append()` dépasse `char_limit`, `CoreMemoryManager` exécute automatiquement un **élagage FIFO par ligne** (`lines.pop(0)`), garantissant que la mémoire centrale ne puisse jamais provoquer de *context bloat*, même après des milliers d'interactions.

### 3.1. Cycle Dual d'Auto-Édition : `<memory_ops>` (LLM) + Repli Déterministe (0 Jeton)

Dans [`MemoryToolExecutor`](../../../memory/memory_tools.py#L24-L240), nous implémentons une liste blanche stricte (`ALLOWED_TOOLS`) de **5 primitives atomiques** permettant à l'agent de faire évoluer son propre état cognitif en toute sécurité :
1. `core_memory_append(label, content)` — ajoute une note en respectant `char_limit`.
2. `core_memory_replace(label, old_content, new_content)` — remplace une clause exacte.
3. `core_memory_rewrite(label, new_value)` — recompile intégralement le bloc en tronquant au plafond.
4. `assert_bitemporal_fact(subject, predicate, object_value, confidence)` — asserte ou met à jour un triplet dans `BiTemporalMemoryStore`.
5. `update_entity_relation(target_entity, relation_type, sentiment, weight, notes)` — insère ou met à jour une arête typée dans le graphe d'entités.

```mermaid
sequenceDiagram
    autonumber
    participant User as Interlocuteur
    participant LLM as Routeur Dual LLM (S2)
    participant Exec as MemoryToolExecutor
    participant CM as CoreMemoryManager
    participant BT as BiTemporalMemoryStore
    participant KG as Entity Knowledge Graph

    User->>LLM: Message du tour ("Je m'appelle Rodrigo, je suis cartographe...")
    alt Mode En Ligne (le LLM émet un bloc <memory_ops>)
        LLM-->>Exec: Réponse narrative + <memory_ops>[...]</memory_ops>
        Exec->>Exec: extract_memory_ops_from_text() nettoie le texte visible et valide le JSON
    else Mode Hors Ligne ou LLM sans bloc <memory_ops> (0 jeton)
        User->>Exec: extract_and_apply_from_turn() (5 motifs regex en espagnol)
    end
    Exec->>CM: core_memory_append("human" / "scratchpad")
    Exec->>BT: assert_bitemporal_fact(nom, métier, préférence, prix)
    Exec->>KG: update_entity_relation(PROMISED_TO / ALLIED_WITH)
    Exec-->>User: Réponse propre (sans balises internes) + télémétrie des ops appliquées
```

Dans notre trace vérifiée sur `Valia`, face au message *« Je m'appelle Rodrigo, je suis cartographe de Bahiagris. Je préfère les infusions de camomille sans alcool. Le blé coûte 9 pièces. Je promets d'apporter des cartes du col nord »* *(traduit de la transcription originale en espagnol de la simulation)*, la voie déterministe de repli (`0 jeton`, `< 1 ms`) a déclenché **9 opérations atomiques réussies** : 3 ajouts dans `<human>` (`211/1200` car.), 1 promesse dans `<scratchpad>` (`90/800` car.), 4 assertions bi-temporelles (`fact_vali_0003`..`0006`) et 1 arête `PROMISED_TO` vers `Rodrigo`. Lorsqu'un bloc `<memory_ops>` émis par le LLM contenant `update_entity_relation("Rodrigo", "ALLIED_WITH", sentiment=0.65, weight=0.85)` a en outre été reçu, l'extracteur a nettoyé la réponse visible par l'utilisateur et appliqué la relation sans friction.

---

## 4. Stockage Bi-Temporel (`BiTemporalMemoryStore`) et Cohérence Épistémique

Inspiré de *Graphiti / Zep* [12, 26] et du modèle temporel de *SuperLocalMemory 4.0* [4], [`BiTemporalMemoryStore`](../../../memory/bi_temporal.py#L35-L139) découple le **moment où un fait survient dans le monde (`event_tick`)** du **moment où l'agent l'enregistre (`asserted_tick`)** et de l'**instant où il est remplacé (`valid_until_tick`)**. La **Figure 2** illustre à la fois la trace temporelle réelle mesurée chez `Valia` et l'impact quantitatif de cette couche.

![Stockage Bi-Temporel : remplacement non destructif et requêtes as_of](images/art02_fig02_modelo_bitemporal_as_of.svg)

*Figure 2. (A) Évolution bi-temporelle réelle de `Trigo → precio_actual` chez Valia (`fact_vali_0006 → 0009 → 0010`) et du `Paso de los Glaciares` (Benchmark `#1`) avec coupes de requête `as_of(tick)`. (B) Impact empirique de la couche bi-temporelle dans l'ablation sur 5 graines (`100 %` vs. `33,3 %`), le Benchmark `#1`, LongMemEval Catégorie 3 et le Benchmark `#3` (ToM).*

### 4.1. Sémantique Formelle : Remplacement Non Destructif, Renforcement Idempotent et Intervalles Semi-Ouverts

Étant donné une nouvelle assertion $(s, p, o_{\text{new}}, t, c)$ dans `assert_fact()`, le magasin inspecte tous les faits en vigueur (`is_current == True`) partageant la même paire normalisée $(s, p)$ :
* **Cas 1 — Changement d'état ($o_{\text{prev}} \neq o_{\text{new}}$) :** l'ancien fait **n'est pas supprimé**. Sa fenêtre de validité est refermée en positionnant `is_current = False`, `valid_until_tick = t` et `superseded_by_id = new_id`, puis la nouvelle version est insérée avec `valid_until_tick = None` et `is_current = True`.
* **Cas 2 — Confirmation idempotente ($o_{\text{prev}} = o_{\text{new}}$) :** la duplication du triplet est évitée et un **renforcement épistémique** est appliqué : `confidence = min(1.0, confidence + 0.05)` et `event_tick = max(event_tick, t)`.

Sur ce graphe historique chaîné, toute requête à un instant précis du passé [`query_as_of(t_q)`](../../../memory/bi_temporal.py#L107-L122) implémente une **sémantique d'intervalle semi-ouvert** :

$$\mathcal{V}(t_q) = \bigl\{\, f \in \mathcal{F} \;\big|\; f.\text{event\_tick} \le t_q \;\land\; \bigl(f.\text{valid\_until\_tick} = \varnothing \;\lor\; t_q < f.\text{valid\_until\_tick}\bigr) \,\bigr\}$$

La semi-ouverture à droite ($t_q < \text{valid\_until\_tick}$) garantit qu'à l'instant exact de transition (par exemple `T-120`, lorsque le blé passe de `9` à `15 pièces`), il existe **une et une seule vérité en vigueur**, éliminant tout chevauchement ambigu aux frontières temporelles.

### 4.2. Couplage Épistémique avec la Théorie de l'Esprit (Benchmark `#3`)

Le stockage bi-temporel ne résout pas seulement des questions historiques (`6/6` réussites et `3` versions auditables dans `get_evolution_timeline()` au Benchmark `#1` ; `4/4` en Catégorie 3 de *LongMemEval*) ; il fait également office d'**oracle de vérification factuelle** pour `TheoryOfMind.assess_statement_veracity()`. Dans le Benchmark `#3` ([`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L151-L216)), évalué sur 8 affirmations inédites (4 fausses et 4 cohérentes portant sur des faits fraîchement injectés et inconnus de toute heuristique statique), l'agent `Elena` obtient **`TP = 4, FP = 0, TN = 4, FN = 0`** (**Precision `1,00`, Recall `1,00`, F1 `1,00`**) et réussit en outre le test de fausse croyance du 2ᵉ ordre **Sally-Anne** (`Bruno` croit que le coffre se trouve toujours à `tahona_bruno`, lieu observé en `T-10`, alors qu'il a été déplacé vers `taberna_el_roble` en `T-20`).

---

## 5. Moteur de Recherche Hybride RRF à 5 Canaux, Chaîne de Plongements à 3 Niveaux et A-MEM

Afin de récupérer les souvenirs les plus pertinents sans saturer le budget de jetons du LLM, [`retrieve_hybrid_detailed()`](../../../memory/cognitive_cortex.py#L380-L541) fusionne **cinq signaux orthogonaux** par *Reciprocal Rank Fusion* (RRF) [31], modulés par une **porte sémantique** et amplifiés par une **propagation associative rétrospective A-MEM** [23]. La **Figure 3** détaille le pipeline complet ainsi que la trace réelle obtenue chez `Valia`.

![Pipeline du Moteur de Recherche Hybride RRF à 5 Canaux et A-MEM](images/art02_fig03_pipeline_rrf_5canales_amem.svg)

*Figure 3. Pipeline exact de `retrieve_hybrid_detailed()` : cinq canaux parallèles avec leurs poids réels, porte sémantique $g(d)$, fusion RRF ($k=15$), propagation associative A-MEM (`+0,14 × seed`) et tableau présentant la trace réelle mesurée chez Valia en `T-260`.*

### 5.1. Chaîne de Plongements Résiliente en 3 Niveaux (`memory/embeddings.py`)

Pour maintenir une philosophie strictement *local-first* sans point unique de défaillance, [`HybridEmbeddingEngine`](../../../memory/embeddings.py#L177-L458) est partagé en *singleton* (`get_shared_embedding_engine()`) entre les 205 habitants et fonctionne avec une **dégradation automatique sur 3 niveaux** :

1. **Niveau 1 — Serveur de plongements compatible OpenAI (`/v1/embeddings`) :** se connecte par `http.client` direct sur `127.0.0.1` (par ex. `text-embedding-nomic-embed-text-v1.5`, `timeout = 0,6 s`) avec une fenêtre de refroidissement de `30 s` après sonde négative afin de n'introduire aucune latence en mode hors ligne.
2. **Niveau 2 — Transformer neuronal CPU via `fastembed` / ONNX Runtime (actif par défaut) :** charge `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (**384 dimensions**, prise en charge native de l'espagnol et des paraphrases multilingues) depuis un cache local persistant dans `data/models_cache/` (`local_files_only=True` une fois téléchargé), avec repli secondaire sur `sentence_transformers`.
3. **Niveau 3 — Projection dense déterministe NumPy (`256d`, zéro dépendance ML) :** lorsqu'aucun modèle neuronal n'est installé, construit un vecteur normalisé L2 par *signed feature hashing* sur `blake2b` (8 octets : 4 octets d'indice modulo `256` et bit de signe `digest[4] & 1`) en combinant quatre types de caractéristiques pondérées :
   * Mots normalisés (`w = 1,5`) et racines morphologiques *stemmed* (`w = 2,2`).
   * **11 groupes conceptuels de synonymes en espagnol** (`SEMANTIC_SYNONYM_GROUPS` : nourriture, boisson, argent, escroquerie, garde, herbe, pain, carrière, climat, autonomie, secret), injectant des étiquettes `__concept_XX__` (`w = 2,6` sur mot brut, `w = 2,2` sur racine).
   * **N-grammes de caractères de longueur 3 et 4** sur les racines encadrées par des délimiteurs `^...$` (`w = 0,75`) pour assurer la tolérance morphologique et aux coquilles.

De plus, toutes les projections sont mises en cache dans un dictionnaire borné (`MAX_EMBEDDING_CACHE_SIZE = 4096` avec éviction FIFO de `12,5 %` lorsqu'il est plein), empêchant toute fuite mémoire au cours des simulations pluriannuelles.

### 5.2. TAL Espagnol Mis en Cache, Okapi BM25 et Spreading Activation

* **Canal 2 — Okapi BM25 en espagnol (`BM25Scorer`, $k_1 = 1{,}5$, $b = 0{,}75$) [32] :** le prétraitement espagnol enchaîne trois fonctions pures décorées par `@lru_cache` : `normalize_spanish()` (décomposition Unicode `NFKD` sans diacritiques, `maxsize=16384`), `stem_spanish_token()` (38 suffixes flexionnels et dérivationnels de l'espagnol préservant une racine minimale de 3 lettres, `maxsize=16384`) et `tokenize_spanish_tuple()` (filtrage de 94 mots vides/*stopwords*, `maxsize=8192`). Chaque souvenir conserve ses jetons dans `cortex._bm25_tokens_cache[item.id]`, et `score_pretokenized()` calcule la fréquence documentaire ($\mathrm{DF}$) **uniquement pour les termes présents dans la requête**, évitant toute complexité quadratique sur des corpus s'étendant sur plusieurs mois :

$$\mathrm{BM25}(q, d) = \sum_{t \in q} \ln\!\left(\frac{N - \mathrm{df}(t) + 0{,}5}{\mathrm{df}(t) + 0{,}5} + 1\right) \cdot \frac{\mathrm{tf}(t, d) \cdot (k_1 + 1)}{\mathrm{tf}(t, d) + k_1 \cdot \left(1 - b + b \cdot \frac{|d|}{\mathrm{avgdl}}\right)}$$

* **Canal 3 — Spreading Activation sur le Graphe d'Entités [18, 33] :** les entités présentes dans la requête servent d'amorces avec une activation initiale $a_0 = 1{,}0$. Par parcours en largeur (`spreading_activation`, [`cognitive_cortex.py`](../../../memory/cognitive_cortex.py#L339-L368)) jusqu'à `max_hops = 2` sauts bidirectionnels sur `cortex.relations` (plafonné à `250` arêtes en retenant le poids et la récence les plus élevés), l'activation se propage selon $a(v) = \max\bigl(a(v),\, a(u) \cdot w_{uv} \cdot 0{,}6\bigr)$ tant qu'elle dépasse le seuil `0,15`. Chaque souvenir reçoit l'activation maximale parmi ses `associated_entities`.

### 5.3. Formulation Exacte de RRF à 5 Canaux, Porte Sémantique $g(d)$ et A-MEM

Les canaux 4 et 5 apportent le contexte temporel et affectif :
* **Canal 4 (Récence d'Ebbinghaus) :** $s_R(d) = \exp\bigl(-0{,}0008 \cdot \max(0, t - t_d)\bigr)$, ce qui correspond à une demi-vie exacte de $t_{1/2} = \frac{\ln 2}{0{,}0008} \approx 866{,}4\text{ ticks} \approx \mathbf{9{,}02\text{ jours simulés}}$.
* **Canal 5 (Saillance et Congruence PAD) :** $s_S(d) = 0{,}45 \cdot \mathrm{imp}(d) + 0{,}35 \cdot \mathrm{conf}(d) + 0{,}20 \cdot \left(1 - \frac{|v_{\text{cur}} - v_d|}{2}\right)$.

Comme les cinq canaux produisent des échelles hétérogènes (cosinus dans $[0, 1]$, BM25 non borné, activation dans $[0, 1]$), les rangs ordinaux $\mathrm{rank}_c(d) \in \{1, \dots, N\}$ sont combinés par **RRF pondérée** avec une constante $k = \min(\mathrm{rrf\_k}, 25) = 15$ et les poids $(w_V, w_B, w_G, w_R, w_S) = (2{,}20,\; 1{,}40,\; 1{,}15,\; 0{,}28,\; 0{,}38)$ :

$$\mathrm{RRF}_0(d) = \sum_{c \in \{V, B, G\}} \frac{w_c \cdot \mathbb{I}[s_c(d) > \tau_c]}{15 + \mathrm{rank}_c(d)} + 0{,}16 \cdot s_V(d) + \sum_{c \in \{R, S\}} \frac{w_c \cdot g(d)}{15 + \mathrm{rank}_c(d)}$$

avec les seuils $\tau_V = 0{,}04$, $\tau_B = 0{,}0$, $\tau_G = 0{,}0$, et une **porte sémantique** $g(d)$ définie par :

$$g(d) = \begin{cases} 1{,}00 & \text{si } s_V(d) \ge 0{,}22 \;\lor\; s_B(d) > 0 \;\lor\; s_G(d) > 0 \\ 0{,}25 & \text{sinon (atténuation de 75 \% pour les distracteurs récents)} \end{cases}$$

**Mécanisme A-MEM (*Agentic Memory* / Zettelkasten) [23, 24] :**
1. *En écriture (`_link_memory_amem`) :* lorsqu'un souvenir plongé est enregistré, un produit scalaire vectorisé NumPy (`mat @ new_vec`) est calculé contre les 36 derniers souvenirs actifs déjà plongés (évitant des inférences ONNX en cascade). Si $s_{\text{link}} = \cos(\mathbf{e}_{\text{new}}, \mathbf{e}_{\text{old}}) + 0{,}12 \cdot \min(2, |E_{\text{new}} \cap E_{\text{old}}|) \ge 0{,}42$, des liens bidirectionnels sont créés dans `linked_memory_ids` (jusqu'à 2 nouveaux, plafond de 6 par nœud) et les étiquettes `amem_context_tags` de l'ancien souvenir sont enrichies rétrospectivement.
2. *En lecture (`retrieve_hybrid_detailed`) :* les **3 amorces les mieux classées** vérifiant $\mathrm{RRF}_0(s) > 0{,}04$ propagent un renforcement associatif vers leurs voisins liés :

$$\mathrm{RRF}(d') \leftarrow \mathrm{RRF}(d') + 0{,}14 \cdot \mathrm{RRF}_0(s) \quad \forall d' \in \text{linked\_memory\_ids}(s)$$

Dans la trace réelle de la **Figure 3** face à la requête *« quel lien y a-t-il entre Kaelen et le coffre du dépôt de documents »* en `T-260`, le moteur classe exactement en `#1` (`mem_val_eve_0007`, `T-30`, `RRF = 0,4882`, `cos = 0,614`, `BM25 = 3,05`, `Graphe = 1,00`) et en `#2` (`mem_val_eve_0008`, `T-150`, `RRF = 0,4649`, `cos = 0,539`, `BM25 = 6,37`, `Graphe = 1,00`) les deux épisodes séparés de 120 ticks et reliés par A-MEM via `amem_context_tags = [archivo, bronce, kaelen]`, creusant un écart de **plus du double du score** par rapport au premier candidat tangentiel (`#3`, `RRF = 0,2017`). Enfin, [`assemble_context_briefing()`](../../../memory/cognitive_cortex.py#L559-L595) compile la Core Memory + 4 faits bi-temporels en vigueur + le Top-4 des souvenirs RRF en un briefing compact (`2 983` caractères / `~745,8` jetons dans cette trace enrichie ; `~564,9` jetons en moyenne sur le scénario de 91 jours).

---

## 6. Cycle de Vie Complet : Ingestion en 4 Couches, Cognitive Seeding et Sommeil Synaptique (*Dreaming*)

Un cortex vivant ne se contente pas de stocker des événements : il **assimile des connaissances littéraires**, autorise des **injections expérimentales contrôlées** et **se réorganise chaque nuit pendant le sommeil de l'agent**. La **Figure 5** montre le graphe sémantique et la consolidation nocturne réels mesurés chez `Valia`.

![Trace réelle en direct sur Valia : Graphe Relationnel, A-MEM et Consolidation Dreaming](images/art02_fig05_traza_grafo_amem_dreaming.svg)

*Figure 5. (A) Graphe réel de 8 relations typées de Valia augmenté du pont associatif rétrospectif A-MEM (`+120` ticks) entre `mem_val_eve_0007` et `mem_val_eve_0008`. (B) Exécution réelle des 5 phases de `SleepTimeDreamingEngine` en `T-288` et résultats du Benchmark `#5` (récupération affective après 30 cycles de stress tout en préservant `<persona>`).*

### 6.1. Ingestion Documentaire en 4 Couches (`KnowledgeIngestionEngine`)

Lorsqu'un livre ou un traité est remis à un PNJ via [`KnowledgeIngestionEngine.ingest_book_or_document()`](../../../memory/knowledge_ingestion.py#L49-L162), le texte non structuré est projeté simultanément sur **quatre couches cognitives** — synthétisant la bibliothèque procédurale exécutable de *Voyager* [2] et l'exécution déterministe sur matériel local de *GARP* [3] avec la mémoire archivistique de *Letta* [6] et le versionnage gouverné des compétences de *SuperLocalMemory 4.0* [4] — (au moyen d'une extraction JSON via LLM si le serveur est en ligne, ou d'une extraction multi-domaines déterministe couvrant la cuisine, la boulangerie, la forge, l'alchimie, la botanique, la menuiserie et le droit hors ligne) :

```mermaid
flowchart LR
    DOC["Traité / Livre Brut\n(ex. Compendium Culinaire de la Vallée)"] --> EXT["Extraction Duale\n(JSON LLM ou Règles Multi-Domaines)"]
    EXT --> L1["Couche 1 · Sémantique & Bi-Temporelle\nTriplets FACT + Arêtes typées\n(REQUIRES, PROVIDES, PAIRS_WELL_WITH)"]
    EXT --> L2["Couche 2 · Procédurale (Voyager)\nExecutableSkill dans SkillLibrary\n(outils, intrants, étapes, maîtrise=0,30)"]
    EXT --> L3["Couche 3 · Archivistique (Tier 2)\narchival_documents[doc_id] +\nenregistrement BACKGROUND protégé"]
    EXT --> L4["Couche 4 · Core Memory (Letta)\nMise à jour automatique de\n<skills> ou <persona> en contexte"]
```

Un détail pratique d'ingénierie notable dans `_extract_procedural_skills()` ([`knowledge_ingestion.py`](../../../memory/knowledge_ingestion.py#L375-L380)) est la **garde anti-faux positifs sur les matériaux** : dans les recettes culinaires qui mentionnent *« chaudron de fer »* (*caldero de hierro*) ou *« poêle en fer »* (*sartén de hierro*), l'analyseur distingue les ustensiles (`TOOL_LEXICON`) des ingrédients (`MATERIAL_LEXICON`) et exige la mention explicite *« lingot de fer »* (*lingote de hierro*) ou *« minerai de fer »* (*mena de hierro*) avant de requérir du minerai métallique pour cuisiner. Dans notre trace réelle avec le *Compendium Culinaire de la Vallée* (*Compendio Culinario del Valle*) de Maître Gaston, Valia a extrait `2` faits ontologiques, `3` arêtes sémantiques (`RELATES_TO`, `PAIRS_WELL_WITH`, `REQUIRES`), `1` compétence exécutable (`Estofado de Ciervo al Enebro` — Ragoût de Cerf au Genièvre, `4` étapes, maîtrise initiale `0,30`), archivé `doc_coc_2262` et mis à jour sa Core Memory.

### 6.2. Accélération Cognitive Contrôlée (`CognitiveSeedingEngine`)

Afin d'étudier en laboratoire comment le comportement d'un PNJ évolue face à des décennies d'expérience sans simuler des milliers de journées préalables, [`CognitiveSeedingEngine`](../../../memory/cognitive_seeding.py#L42-L1212) fournit **10 préréglages reproductibles** : **5 archétypes expérimentaux généraux** (`traumatized_merchant`, `awakened_existential`, `court_diplomat_secrets`, `master_artisan_polymath`, `veteran_sentinel`) et **5 profils biographiques canoniques de salle** destinés au [Salon des Roses (`casa_meretrices`)](salon_de_las_rosas/README.md) (`salon_madame_margot`, `salon_rosalia_naipes`, `salon_celina_galanteria`, `salon_viviana_laud`, `salon_mirabel_confidencias`), qui injectent de manière coordonnée les 8 couches du personnage (événements, dialogues, réflexions, faits bi-temporels, compétences *Voyager*, correctifs de Core Memory, arêtes du graphe, déplacement basal PAD et liens `SocialBondsEngine`).

### 6.3. Consolidation Synaptique Nocturne (`SleepTimeDreamingEngine`)

Inspiré par *Sleep-Time Compute / Dreaming* de *Letta* [7], par *Supermemory* [13] et par le mécanisme *Summarize-and-Forget* de *Lyfe Agents* [21], [`SleepTimeDreamingEngine.execute_sleep_dreaming_cycle()`](../../../memory/dreaming.py#L36-L304) exécute cinq phases chaque nuit pour maintenir la **RAM, SQLite et la qualité de récupération strictement bornées en `O(1)`** sur des années simulées :

1. **Phase 1 — Élagage d'Ebbinghaus à 3 seuils, déduplication et plafonds physiologiques :**
   * Les éléments marqués `protected_landmark` ainsi que les modalités `BACKGROUND`, `FACT` et `SKILL` sont protégés.
   * Sont immédiatement désactivés les événements/dialogues triviaux (`importance < 0,30`), les routines âgées de plus de 2 jours (`> 192 ticks`) d'importance `< 0,68`, et les épisodes modérés âgés de plus de 7 jours (`> 672 ticks`) d'importance `< 0,75`.
   * `_dedup_fingerprint()` supprime les balises temporelles `(T-XXXX)` afin de dédupliquer les routines répétées d'un jour à l'autre, en conservant toujours l'occurrence la plus récente.
   * Plafonds stricts : **`MAX_ACTIVE_EPISODIC = 110`** (en retenant la plus forte intensité $\mathrm{imp} \cdot \exp(-\Delta t / 288)$), **`MAX_ACTIVE_REFLECTIONS = 14`** et **`MAX_INACTIVE_ARCHIVE = 120`** (en purgeant l'excédent inactif avec son entrée dans `_bm25_tokens_cache` et en nettoyant les pointeurs pendants dans `linked_memory_ids` des nœuds actifs).
2. **Phase 2 — Synthèse réflexive inductive :** regroupe jusqu'à 5 expériences récentes avec `importance ≥ 0,60` et génère une nouvelle `REFLECTION` alignée sur l'apprentissage expérientiel non paramétrique (*ExpeL* [25] et *Reflexion* [34]) (via le LLM local avec `task_type="dreaming"` s'il est connecté, ou par synthèse thématique ancrée sur les entités et la valence moyenne *grounded* hors ligne).
3. **Phase 3 — Maintenance hygiénique de la Core Memory :** remplace uniquement la ligne précédente `- Consolidación T-...` dans `<human>` (évitant une accumulation infinie au fil des semaines) et met à jour `<scratchpad>` avec la synthèse nocturne (≤ 240 caractères).
4. **Phase 3.5 — Répétition synaptique réaliste des compétences (anti-inflation) :** contrairement aux systèmes naïfs qui augmentent passivement les compétences chaque nuit, ne consolide que les compétences fraîchement étudiées (`+0,05`, une seule fois) ou pratiquées depuis le dernier sommeil (`+0,08`), en enregistrant `_last_consolidated_practices`.
5. **Phases 4 et 5 — Réconciliation bi-temporelle et restauration homéostatique/PAD :** restaure l'énergie à `1,0`, décharge `surprise_charge` à `0,0`, réduit la curiosité de `0,20` et amortit l'affect vers la ligne de base (`pleasure = 0,75·actuel + 0,25·basal`, `arousal = basal`). Dans le **Benchmark `#5`** (`30` cycles de stimuli adversariaux sur `Bruno`), la dérive de stress chute de **`2,0180` à `1,8095` (`−10,3 %`)** tout en laissant intact le bloc `<persona>` (`core_persona_preserved = True`).

---

## 7. Évaluation Expérimentale, Étude d'Ablation Multi-Graines et Analyse d'Erreurs

Toutes les métriques présentées ci-dessous ont été exécutées directement sur le code gelé d'Aethelgard v40 avec le backend neuronal CPU **`fastembed_onnx (paraphrase-multilingual-MiniLM-L12-v2, 384d)`** et sans aucun appel cloud externe. La **Figure 4** synthétise les trois axes empiriques : ablation multi-graines, évaluation externe *LongMemEval/LoCoMo* et profilage réel des latences.

![Étude d'Ablation Multi-Graines, LongMemEval/LoCoMo 20Q et Profilage des Latences CPU](images/art02_fig04_ablacion_longmemeval_latencias.svg)

*Figure 4. (A) Étude d'ablation sur 5 graines (`42, 101, 2026, 777, 1337`) avec barres d'erreur $\pm \sigma$. (B) Précision par catégorie sur l'évaluation de type LongMemEval/LoCoMo (20Q : `19/20 = 95,0 %`) et comparatif du Benchmark `#2`. (C) Profilage réel des latences CPU en échelle logarithmique démontrant les gains du batching ONNX (`4,2×`) et du `@lru_cache` espagnol (`276,6×`).*

### 7.1. Étude d'Ablation Multi-Graines (*Ceteris Paribus*)

À l'aide de [`ExternalEvalAndAblationSuite.run_ablation_study()`](../../../experiments/ablation_and_external_eval.py#L248-L411), nous évaluons **5 variantes architecturales** sur le même corpus de 7 documents cibles, 14 distracteurs randomisés par graine, 3 fenêtres bi-temporelles et 7 requêtes paraphrasées à faible recouvrement lexical, en calculant la métrique composite $\mathrm{Composite} = 0{,}50\cdot\mathrm{MRR} + 0{,}20\cdot\mathrm{Recall@3} + 0{,}30\cdot\mathrm{TemporalAcc}$. Nous rapportons à la fois les **3 graines canoniques** de la suite `pytest` (`42, 101, 2026`) et l'**extension à 5 graines** (`42, 101, 2026, 777, 1337`) :

| Variante Évaluée | MRR (5 graines) | Recall@3 (5 gr.) | Exact. Temporelle | Composite (5 gr.) | Composite (3 gr. `pytest`) | Baisse vs. Full (5 gr.) |
|---|---:|---:|---:|---:|---:|---:|
| **`Full_VanguardCortex`** *(complète)* | **`0,8305 ± 0,0177`** | **`94,29 %`** | **`100,0 %`** | **`0,9038 ± 0,0235`** | `0,8913 ± 0,0220` | — *(référence)* |
| `Ablation_No_Graph_AMEM` *(sans graphe ni A-MEM)* | `0,8281 ± 0,0180` | `91,43 %` | `100,0 %` | `0,8969 ± 0,0239` | `0,8798 ± 0,0021` | `−0,0069` *(−2,86 pp R@3)* |
| `Ablation_No_BiTemporal` *(écrasement plat)* | `0,8305 ± 0,0177` | `94,29 %` | **`33,33 %`** | **`0,7038 ± 0,0235`** | `0,6913 ± 0,0220` | **`−0,2000`** *(−66,7 pp Temp)* |
| `Ablation_No_Neural_Vector` *(sans vecteur ONNX)* | **`0,4148 ± 0,0226`** | **`45,71 %`** | `100,0 %` | **`0,5988 ± 0,0218`** | `0,5865 ± 0,0091` | **`−0,3050`** *(−0,4157 MRR)* |
| `Baseline_Lexical_Exact` *(recouvrement Jour 0)* | **`0,0714 ± 0,0000`** | **`14,29 %`** | **`33,33 %`** | **`0,1643 ± 0,0000`** | `0,1643 ± 0,0000` | **`−0,7395`** *(effondrement total)* |

La lecture causale de ce tableau est sans équivoque :
* Désactiver le **canal vectoriel neuronal ONNX 384d** divise le MRR par deux (`0,8305 → 0,4148`, perte de **`−0,4157`**) et fait chuter le Recall@3 de `94,29 %` à `45,71 %`, démontrant que BM25 et le graphe ne suffisent pas seuls face aux paraphrases en espagnol.
* Désactiver la **couche bi-temporelle** détruit totalement les requêtes historiques (`100,0 % → 33,33 %`, ne retenant que la dernière version en vigueur).
* Désactiver le **graphe d'entités et A-MEM** dégrade spécifiquement le `Recall@3` (`94,29 % → 91,43 %` sur 5 graines et `90,48 % → 85,71 %` sur 3 graines) sur la requête pont multi-sauts (*« quel lien y a-t-il entre les archives anciennes et la boîte scellée de Kaelen »*).

De manière complémentaire, le **Benchmark `#2`** ([`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L61-L148)) compare RRF à 5 canaux face à la récupération affective classique fondée sur Jaccard (`affective_retrieve` dans [`memory/retrieval.py`](../../../memory/retrieval.py)) sur 6 requêtes paraphrasées : RRF atteint un **MRR de `0,9167`** et un **Recall@3 de `100,0 %` (`6/6`, cinq au rang `#1` et une au rang `#2`)**, contre un **MRR de `0,4222`** et un **Recall@3 de `50,0 %` (`3/6`, deux absentes du top-5)** pour la *baseline* lexicale (soit **`+0,4945`** de gain en MRR).

### 7.2. Évaluation Externe Adaptée *LongMemEval / LoCoMo* (20Q)

Suivant les cinq dimensions de la mémoire à long terme définies dans *LongMemEval* [28], la structure multi-sessions avec distracteurs de *LoCoMo* [29] et les recommandations méthodologiques sur l'évaluation de la mémoire agentique de *Letta Research* [19], [`run_longmemeval_locomo_eval(seed=42)`](../../../experiments/ablation_and_external_eval.py#L52-L242) exécute trois sessions séparées par 18 distracteurs et **5 cycles complets de sommeil** (`cur_tick = 1150`) :

| Catégorie Évaluée | Tests Réussis | Exactitude | Mécanisme Cognitif Vérifié |
|---|---:|---:|---|
| 1. *Single-Session Recall* (paraphrases après 5 sommeils) | `3 / 4` | `75,0 %` | RRF 5-Canaux + survie des jalons (`imp ≥ 0,76`) |
| 2. *Multi-Session Synthesis* (ponts A-MEM + graphe 2-hop) | `4 / 4` | **`100,0 %`** | Liens A-MEM (`Δt ≥ 100` ticks) + `spreading_activation` |
| 3. *Temporal Knowledge Update* (3 prix + pont coupé) | `4 / 4` | **`100,0 %`** | `BiTemporalMemoryStore.query_as_of(50 / 300 / 400 / 900)` |
| 4. *Preference & Social Reputation* (gratitude et fraude) | `4 / 4` | **`100,0 %`** | `<human>` persistant + remises (`0,80×`) et blocage commercial |
| 5. *Abstention & False-Premise Resistance* (ToM) | `4 / 4` | **`100,0 %`** | Détection de tromperie (`99 MP`) + abstention sur thèmes inédits (`cos < 0,45`) |
| **Total Global (*LongMemEval/LoCoMo 20Q*)** | **`19 / 20`** | **`95,0 %`** | **PASS** *(seuil d'acceptation : ≥ 90 %)* |

### 7.3. Profilage Réel des Latences sur Processeur Grand Public

Afin de valider la viabilité temps réel du cortex sur du matériel grand public sans GPU dédié, nous avons mesuré directement chaque primitive de [`memory/embeddings.py`](../../../memory/embeddings.py) sur 32 documents réalistes en espagnol :

| Opération Mesurée (`paraphrase-multilingual-MiniLM-L12-v2`) | Latence Moyenne par Élément | Facteur Relatif | Implication Architecturale |
|---|---:|---:|---|
| ONNX 384d individuel (sans cache) | `126,81 ms` | `1,0×` *(base)* | Impraticable s'il est invoqué sur chaque micro-événement de 205 PNJ |
| **ONNX 384d par lot `embed_batch(32)`** (`lazy_embed=True`) | **`30,17 ms`** | **`4,2×` plus rapide** | Amortit le coût ONNX à la demande uniquement lors des requêtes RRF |
| Projection dense de repli NumPy `256d` (`blake2b`) | `1,99 ms` | `63,7×` plus rapide | Réponse instantanée dans les environnements dépourvus de `fastembed` |
| Tokenisation + *stemming* espagnol à froid | `0,151 ms` | `839×` plus rapide | `4,835 ms` pour 32 nouveaux textes |
| **Cache de plongements en RAM (hit `_cache`)** | **`2,54 µs`** | **`~50 000×` plus rapide** | Lectures répétées pratiquement gratuites |
| **Tokenisation + *stemming* espagnol `@lru_cache` (à chaud)** | **`0,55 µs`** | **`276,6×` vs. froid** | Élimine le goulot d'étranglement de BM25 sur des horizons de plusieurs mois |

### 7.4. Analyse Critique des Erreurs et Limites Connues

Un compte rendu scientifique honnête se doit de disséquer ses échecs avec la même précision que ses succès. En inspectant l'**unique échec** (`19/20`) sur *LongMemEval 20Q*, nous observons qu'il s'est produit sur la requête de paraphrase extrême *« danger de voleurs sur le chemin d'extraction de pierre »* (*« peligro de ladrones en el camino de extracción de piedra »*) visant le souvenir `T-18` portant sur *« des brigands sur le sentier de la carrière »* (*« salteadores en el sendero de la cantera »*) :
1. **Zéro recouvrement lexical (`BM25 = 0,0` sur tout le top-5) :** les termes *« ladrones »* (voleurs) et *« extracción de piedra »* (extraction de pierre) ne partagent aucune racine morphologique ni avec *« salteadores »* (brigands) ni avec *« cantera »* (carrière), si bien que la récupération a reposé à 100 % sur l'encodeur dense `paraphrase-multilingual-MiniLM-L12-v2` (118M paramètres).
2. **Proximité à la frontière de `top_k=3` :** le souvenir pont lié par A-MEM (`T-230` : *« La patrouille nocturne a renforcé le poste près de la carrière après les avertissements de Varek concernant des vols »*) est apparu au **rang `#4`** (`RRF = 0,2047`, `cos = 0,3045`), tout juste devancé par les souvenirs plus récents liés aux archives et au coffre (`#1–#3`, `cos = 0,375–0,424`).
3. **Pistes d'amélioration ouvertes sans compromettre la latence locale :** (a) ajouter une étape optionnelle de *re-ranking* par *cross-encoder* multilingue léger appliquée uniquement aux Top-8 candidats RRF (~15–25 ms sur CPU) ; (b) étendre les groupes sémantiques de domaine ou le dictionnaire de synonymes d'entités (`cantera ↔ extracción de piedra`, `salteadores ↔ ladrones`) dans `spreading_activation()` ; et (c) évaluer des modèles quantifiés INT8 en ONNX (`bge-m3` / `multilingual-e5-small`) afin de ramener la latence par lot sous les `15 ms/élément`.

---

## 8. Conclusions et Transition vers l'Article 03

Le découplage de la mémoire au sein de `VanguardCognitiveCortex` démontre qu'il est possible de doter des agents autonomes d'une **continuité biographique, d'un raisonnement temporel `as_of`, d'une auto-édition contrôlée en contexte, d'un apprentissage documentaire exécutable et d'une consolidation nocturne bornée** sur du matériel grand public, en atteignant **95,0 % sur *LongMemEval/LoCoMo*** et un gain de **`+0,7395`** au score composite par rapport à l'approche lexicale traditionnelle.

Néanmoins, disposer d'un cortex rapide et précis soulève immédiatement la question architecturale suivante : **quand un PNJ a-t-il réellement besoin d'invoquer le LLM pour raisonner ou parler, et quand doit-il résoudre le tour localement en moins d'une milliseconde et 0 jeton ?** Dans le prochain **Article 03**, nous analyserons en détail [`FastDecisionGate`](../../../core/decision_gating.py), la frontière causale entre le Système 1 et le Système 2, ainsi que la conception du **Routeur Dual de LLM Local** (`google/gemma-4-e2b` + `lfm3-1.7b`) équipé de sa détection anti-*thrashing* et de ses E/S HTTP *lock-free*.

---

## 9. Références Bibliographiques

Les références `[1]` à `[30]` et `[34]` sont cataloguées et vérifiées dans le compendium documentaire du projet ([`fuentes_memoria_npc.txt`](../../../fuentes_memoria_npc.txt)) ; les références `[31]` à `[33]` correspondent aux articles algorithmiques fondateurs de RRF, d'Okapi BM25 et de la *Spreading Activation* :

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* arXiv:2304.03442. https://arxiv.org/abs/2304.03442
2. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
3. **Molino et al. (2026).** *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine.* arXiv:2611.11064. https://arxiv.org/abs/2611.11064
4. **Bhardwaj et al. (2026).** *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane.* arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1
5. **Letta / UC Berkeley (2024–2026).** *Letta Platform & MemGPT Transition (Announcing Letta / MemGPT Is Now Part of Letta).* https://www.letta.com/ · https://www.letta.com/blog/announcing-letta/ · https://www.letta.com/blog/memgpt-and-letta/
6. **Letta (2024–2026).** *Agent Memory: How to Build Agents That Learn and Remember.* https://www.letta.com/blog/agent-memory/
7. **Letta Docs (2025–2026).** *Memory & Dreaming (Sleep-Time Compute & MemFS).* https://docs.letta.com/configuration/memory
8. **Letta Docs (2025–2026).** *Memory Blocks (Core Memory) Specification.* https://docs.letta.com/v1-sdk/memory/memory-blocks
9. **Monigatti, L. (2024).** *Virtual Context Management with MemGPT and Letta.* https://www.leoniemonigatti.com/blog/memgpt.html
10. **Mem0 AI (2025).** *mem0: The Memory Layer for AI Agents (Repository & Open-Source Framework Integrations).* https://github.com/mem0ai/mem0 · https://mem0.ai/library/integrations/memory-layer-for-open-source-agent-frameworks
11. **Zep AI (2024).** *Introducing Zep: Long-Term Memory Storage and Enrichment for AI Apps.* https://www.getzep.com/blog/introducing-zep-memory-ai/
12. **Zep AI (2025).** *Announcing a New Direction for Zep's Open Source Strategy (Graphiti Temporal Knowledge Graph).* https://www.getzep.com/blog/announcing-a-new-direction-for-zeps-open-source-strategy/
13. **Supermemory AI (2025–2026).** *Memory Engine for AI: A Brain-Inspired Design & Supermemory Repository.* https://supermemory.ai/blog/memory-engine/ · https://github.com/supermemoryai/supermemory
14. **Scitrera / MemoryLayer (2025–2026).** *MemoryLayer: Memory Infrastructure for AI Agents (4-Modality Taxonomy & 63 Typed Graph Relations).* https://github.com/scitrera/memorylayer · https://memorylayer.ai/
15. **MemoryLake (2026).** *MemoryLake — The Memory Lake for Every AI (6-Modality Persistent Architecture).* https://www.memorylake.ai/en
16. **MemoryLake (2026).** *What Is AI Memory? A Practical Guide to Persistent Memory for AI Agents.* https://www.memorylake.ai/en/blogs/what-is-ai-memory
17. **MemoryLake (2026).** *Persistent AI Memory for Games & 9 Best Memory Systems for AI Game NPCs & Worlds in 2026.* https://www.memorylake.ai/solutions/games · https://www.memorylake.ai/en/blogs/best-memory-systems-for-ai-game-npcs-and-worlds
18. **MemoryLake (2026).** *11 Best Cognee Alternatives for AI Memory in 2026 (Graph & Beyond) & 15 Best OpenMemory Alternatives (Local-First & Cloud).* https://www.memorylake.ai/en/blogs/best-cognee-alternatives-for-ai-memory · https://www.memorylake.ai/en/blogs/best-openmemory-alternatives
19. **Letta Research (2025).** *Benchmarking AI Agent Memory: Is a Filesystem All You Need?* https://www.letta.com/blog/benchmarking-ai-agent-memory/
20. **Emergent (2026) & Coworker AI (2026).** *Evolving Profile: Local-First AI Memory OS* & *AI Memory Layer for Enterprise AI Agents.* https://emergent.sh/news/evolving-profile-local-first-ai-memory-os · https://coworker.ai/blog/ai-memory-layer
21. **Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023).** *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions.* arXiv:2310.02172. https://arxiv.org/abs/2310.02172
22. **Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023).** *CoALA: Cognitive Architectures for Language Agents.* TMLR / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
23. **Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025).** *A-MEM: Agentic Memory for LLM Agents.* arXiv:2502.12110. https://arxiv.org/abs/2502.12110
24. **Jiménez Gutiérrez, B., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025).** *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2).* arXiv:2502.14802. https://arxiv.org/abs/2502.14802
25. **Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2023).** *ExpeL: LLM Agents Are Experiential Learners.* AAAI / arXiv:2308.10144. https://arxiv.org/abs/2308.10144
26. **Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025).** *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956. https://arxiv.org/abs/2501.13956
27. **Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025).** *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory.* arXiv:2504.19413. https://arxiv.org/abs/2504.19413
28. **Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024).** *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.* ICLR / arXiv:2410.10813. https://arxiv.org/abs/2410.10813
29. **Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024).** *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo).* ACL / arXiv:2402.17753. https://arxiv.org/abs/2402.17753
30. **Supermemory AI (2025).** *Open-Sourcing Our Company Brain (SQL-Backed Governed Memory Architecture).* https://github.com/supermemoryai/company-brain
31. **Cormack, G. V., Clarke, C. L. A., & Buettcher, S. (2009).** *Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods.* Proceedings of the 32nd International ACM SIGIR Conference, pp. 758–759. https://dl.acm.org/doi/10.1145/1571941.1572114
32. **Robertson, S., & Zaragoza, H. (2009).** *The Probabilistic Relevance Framework: BM25 and Beyond.* Foundations and Trends in Information Retrieval, 3(4), 333–389. https://doi.org/10.1561/1500000019
33. **Collins, A. M., & Loftus, E. F. (1975).** *A Spreading-Activation Theory of Semantic Processing.* Psychological Review, 82(6), 407–428. https://doi.org/10.1037/0033-295X.82.6.407
34. **Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023).** *Reflexion: Language Agents with Verbal Reinforcement Learning.* NeurIPS / arXiv:2303.11366. https://arxiv.org/abs/2303.11366
