# Article 02 — 6-Modal Memory Cortex, Bi-Temporal Store, Self-Editing Core Memory, and 5-Channel Hybrid RRF Retrieval

> ⬅️ [Back to main README](../../../README.en.md) · 📚 [Series Index](README.md) · ◀️ [Article 01: Introduction](01_introduccion_arquitectura_cognitiva_desacoplada.md) · ▶️ [Article 03: FastDecisionGate & Dual LLM Router](03_fast_decision_gating_sistema12_enrutador_dual_llm.md)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../02_cortex_6modal_bitemporal_core_memory_rrf.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/02_cortex_6modal_bitemporal_core_memory_rrf.md) · [🇩🇪 Deutsch](../de/02_cortex_6modal_bitemporal_core_memory_rrf.md)
>
> **Series:** NPC Cognitive Lab — Comprehensive Scientific Documentation (Article 02 of 06)  
> **Audited modules:** [`memory/cognitive_cortex.py`](../../../memory/cognitive_cortex.py), [`memory/bi_temporal.py`](../../../memory/bi_temporal.py), [`memory/core_memory.py`](../../../memory/core_memory.py), [`memory/memory_tools.py`](../../../memory/memory_tools.py), [`memory/embeddings.py`](../../../memory/embeddings.py), [`memory/skill_library.py`](../../../memory/skill_library.py), [`memory/knowledge_ingestion.py`](../../../memory/knowledge_ingestion.py), [`memory/dreaming.py`](../../../memory/dreaming.py), [`memory/cognitive_seeding.py`](../../../memory/cognitive_seeding.py), [`memory/persistence.py`](../../../memory/persistence.py)  
> **Empirical evaluation:** `19/20` (**95.0%**) on *LongMemEval/LoCoMo 20Q* · `0.9038 ± 0.0235` in the multi-seed ablation study (5 seeds) · Benchmarks `#1`, `#2`, `#3`, and `#5` **PASS**

![Editorial cover of the 6-Modal Cognitive Cortex and Bi-Temporal Graph of Aethelgard v40](../images/art02_portada_cortex_6modal.png)

---

## Abstract

Most early memory implementations for agents powered by Large Language Models (LLMs) boil down to a flat vector database paired with static *Retrieval-Augmented Generation* (RAG). While serviceable for passive document lookup, this paradigm breaks down systematically in persistent living worlds: it overwrites or conflates obsolete facts with current truths, confuses third-party rumors with direct personal experience, lacks associative links across temporally distant episodes, and allows routine noise to accumulate unbounded in memory.

This second article dissects the memory subsystem of **NPC Cognitive Lab (Aethelgard v40)**, centered on [`VanguardCognitiveCortex`](../../../memory/cognitive_cortex.py). We detail: (1) its three-tier hierarchy combining in-context **self-editing Core Memory** (*Letta/MemGPT* pattern with 5 `<memory_ops>` tools and a deterministic 0-token fallback), a **unified 6-modal cognitive store** (`BACKGROUND`, `FACT`, `EVENT`, `DIALOGUE`, `REFLECTION`, `SKILL`) plus Tier 2 archival storage and transactional **SQLite WAL** persistence; (2) the **bi-temporal** store [`BiTemporalMemoryStore`](../../../memory/bi_temporal.py) featuring non-destructive supersession, idempotent epistemic reinforcement, and exact `query_as_of(tick)` point-in-time queries over half-open intervals; (3) the **5-channel hybrid RRF** retrieval engine (**384d CPU ONNX** neural embeddings with 3-tier resilient degradation, Spanish **Okapi BM25** with `@lru_cache`, multi-hop **Spreading Activation** on an entity graph, Ebbinghaus exponential decay, and PAD affective salience), shielded by a **semantic gate** $g(d) \in \{0.25, 1.00\}$ and amplified by retrospective **A-MEM** associative links; and (4) the full lifecycle of **4-layer documentary ingestion**, **Cognitive Seeding**, and **overnight sleep consolidation (*Dreaming*)** under bounded physiological caps.

Reproducible experiments executed against the frozen codebase confirm **95.0% (`19/20`)** overall accuracy on our adapted *LongMemEval/LoCoMo* suite, a composite score of **`0.9038 ± 0.0235`** across the 5-seed ablation study (versus **`0.1643`** for the exact-lexical baseline, a net gain of **`+0.7395`**), isolated marginal contributions of **`+0.4157` in MRR** from the 384d ONNX vector channel and **`+0.6667` in temporal accuracy** from the bi-temporal layer, **MRR `0.9167` vs. `0.4222`** on Benchmark `#2`, **F1 `1.00`** on epistemic contradiction detection and *Sally-Anne* false-belief reasoning (Benchmark `#3`), and measured speedups of **`4.2×`** via ONNX *lazy batch embedding* (`126.81 → 30.17 ms/item`) and **`276.6×`** via LRU caching on Spanish tokenization. We conclude with a transparent error analysis of the single observed miss in *LongMemEval* and real latency trade-offs on consumer CPUs.

**Keywords:** *6-Modal Cognitive Cortex, Bi-Temporal Memory, Core Memory (Letta/MemGPT), Reciprocal Rank Fusion (RRF), Spanish Okapi BM25, Spreading Activation, A-MEM, Dreaming, Ablation Study, LongMemEval.*

---

## 1. Introduction: Why Flat RAG Is Not Agentic Memory

A widespread misconception in agent engineering is equating **persistent cognitive memory** with a conventional RAG (*Retrieval-Augmented Generation*) index [11, 16]. In static RAG, text is chunked, embedded into dense vectors, and queried via top-$K$ cosine nearest neighbors. As emphasized by reviews from *MemoryLake* [16, 17], *CoALA* [22], *Letta* [6, 8], *Zep/Graphiti* [11, 26], *Mem0* [10, 27], and *SuperLocalMemory 4.0* [4], an autonomous agent inhabiting a living world over months encounters five phenomena that break flat RAG:

1. **Temporal mutability of facts:** a sack of wheat costs `9 coins` at tick `T-10`, rises to `15 coins` after a storm at `T-120`, and stabilizes at `12 coins` at `T-240`. A flat vector index returns all three snippets together as near-identical neighbors, inducing LLM contradictions; a destructive key-value table keeps only `12 coins` and destroys the ability to answer *"How much did wheat cost on the day of the storm?"* [12, 26].
2. **Epistemic heterogeneity and provenance:** a rumor overheard from a stranger (`social_transmission`, confidence `0.72`) cannot carry the same evidentiary weight as direct experience (`direct_experience`, confidence `1.00`) or a physical craft skill compiled from a treatise (`literature`, modality `SKILL`) [1, 14, 16].
3. **Multi-session associative leaps (*Multi-Hop Synthesis*):** if at `T-30` a blacksmith hands over a bronze key for the archive and at `T-150` an ancient chest surfaces in that very archive, queries asking *"What connects Kaelen to the chest?"* fail when the index scores each memory in isolation without an entity graph or retrospective links [23, 24, 25].
4. **Routine noise saturation (*Distractor Flooding*):** at 96 ticks per day, an inhabitant accumulates thousands of trivial micro-events. Without Ebbinghaus-style selective pruning, normalized deduplication, and a semantic retrieval gate, recent distractors crowd out landmark biographical memories from weeks earlier [7, 13, 28, 29].
5. **Invariance of conscious working state:** the agent's identity, interlocutor model, and active task must stay continuously visible within a fixed, bounded token budget, editable by the agent itself as it learns (*Virtual Context Management*) [5, 6, 9].

The design of `memory/` in **Aethelgard v40** resolves all five limitations at the architectural root through a governed, inspectable, fully local memory engine [4, 20].

---

## 2. 6-Modal Taxonomy and Three-Plane Hierarchy (`VanguardCognitiveCortex`)

**Figure 1** depicts the complete internal anatomy of [`VanguardCognitiveCortex`](../../../memory/cognitive_cortex.py), organized into **three complementary planes**: (1) **Core Memory** resident inside the prompt (bounded conscious RAM), (2) a **unified 6-modal store** indexed by RRF + A-MEM, and (3) **four specialized backing stores** (Bi-Temporal Store, Entity Graph, Skill Library + Archival Store, and SQLite WAL).

![Internal anatomy of VanguardCognitiveCortex across 3 planes](images/art02_fig01_anatomia_cortex_6modal.svg)

*Figure 1. Anatomy of `VanguardCognitiveCortex` in Aethelgard v40: Plane 1 (self-editing XML Core Memory with actual measured usage in Valia), Plane 2 (6-modal cognitive store with Eager vs. Lazy embedding policy and A-MEM links), and Plane 3 (Bi-Temporal Store, Entity Graph, SkillLibrary/Archival Store, and SQLite WAL persistence).*

### 2.1. Atomic Unit `CognitiveMemoryItem` and 6-Modal Taxonomy

Every trace stored in `cortex.items` is a typed instance of [`CognitiveMemoryItem`](../../../memory/cognitive_cortex.py#L32-L50) with 15 explicit fields: `id` (deterministic format `mem_<npc3>_<mod3>_<seq4>`), `modality`, `content`, `tick`, `timestamp`, `importance` ($\in [0, 1]$), `emotional_valence` ($\in [-1, +1]$), `confidence` ($\in [0, 1]$), `provenance_type` (`direct_experience`, `social_transmission`, `deduction`, `literature`), `source_agent`, `associated_entities`, `keywords`, `metadata`, `is_active`, and `embedding`.

Following the multimodal taxonomy of *MemoryLake* [15, 16] complemented by *Letta*'s out-of-context archival store [6] and *MemoryLayer*'s typing [14], the cortex distinguishes **six active modalities** plus a **Tier 2 archival store (`archival_documents`)**:

| Modality | Cognitive Role | Embedding Policy (`record_memory`) | Automatic Synchronization | Retention Policy in *Dreaming* |
|---|---|---|---|---|
| **`BACKGROUND`** | World lore, assimilated treatises, inviolable norms | *Lazy* (`O(1)` write; batched on query) | Linked to `archival_documents` | **Immune to pruning** (persists for the agent's entire life) |
| **`FACT`** | Verifiable assertions with subject, predicate, and object | *Eager* ONNX 384d + A-MEM link | Auto-asserted into `BiTemporalMemoryStore` | **Immune to pruning** (versioned in `bi_temporal`) |
| **`EVENT`** | Chronological episodic experiences with PAD valence | *Eager* if `importance ≥ 0.65`; *Lazy* if `< 0.65` | Feeds 24h diary (`get_daily_diary`) | Tiered Ebbinghaus pruning + cap of `110` active items |
| **`DIALOGUE`** | Conversational exchanges with interlocutor and topic | *Eager* ONNX 384d + A-MEM link | Summarizes bond in `<human>` during sleep | Ebbinghaus pruning unless `protected_landmark` |
| **`REFLECTION`** | Inductive insights from *Dreaming* and *ExpeL/Reflexion* rules | *Eager* (or *Lazy* in offline synthesis) | Rewrites `<scratchpad>` during sleep | Cap of `14` unprotected active reflections |
| **`SKILL`** | Declarative record of acquired competencies | *Eager* / 4-layer ingestion | Linked to `ExecutableSkill` in `SkillLibrary` | **Immune to pruning**; realistic synaptic consolidation |
| *`archival_documents`* *(Tier 2)* | Full text of books/treatises outside the prompt | Not embedded as raw block; retrievable by `doc_id` | Referenced from `BACKGROUND` and `SKILL` | Persisted intact in SQLite table `archival_documents` |

> **Key efficiency decision (*Eager vs. Lazy Embedding*):** in [`record_memory()`](../../../memory/cognitive_cortex.py#L127-L135), the predicate `should_embed_eager = (not lazy_embed) and ((mod_up in ("FACT", "REFLECTION", "SKILL", "DIALOGUE")) or (importance >= 0.65))` ensures that the hundreds of routine events generated during the 205-NPC population simulation are logged in `O(1)` time without triggering ONNX inference on every tick. Whenever an RRF query needs to score them, `retrieve_hybrid_detailed()` vectorizes them in **a single `embed_batch()` call**, delivering a measured **`4.2×`** per-item speedup (Section 7.3).

### 2.2. Structural Class Diagram and Transactional SQLite WAL Persistence

To guarantee experimental reproducibility across sessions following SQL-backed governed memory patterns [30], [`SQLiteStateStore`](../../../memory/persistence.py#L34-L170) atomically persists all cortex structures into `data/aethelgard.db` with `PRAGMA journal_mode=WAL` and `PRAGMA foreign_keys=ON` (`ON DELETE CASCADE` plus non-destructive column migrations for `embedding_json` and `tom_models_json`):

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
    VanguardCognitiveCortex o-- HybridEmbeddingEngine : shared singleton
    SQLiteStateStore ..> VanguardCognitiveCortex : atomic WAL persistence
```

---

## 3. Self-Editing Core Memory and `<memory_ops>` Tools (Letta / MemGPT Pattern)

Directly inspired by *MemGPT*'s virtual context management [9] and *Letta*'s *Memory Blocks* [5, 6, 8], [`CoreMemoryManager`](../../../memory/core_memory.py#L42-L156) maintains **four persistent blocks always visible in the system prompt**, each wrapped in structured XML carrying explicit occupancy metadata (`<metadata chars_current="..." chars_limit="..."/>`):

| XML Block | Cognitive Purpose | Cap (`char_limit`) | Actual Usage in Trace (`Valia`) | Occupancy |
|---|---|---:|---:|---:|
| **`<persona>`** | Unbreakable identity, trade, traits, and tone | `2,000` chars | `277` chars (`~69.2` tok) | `13.8%` |
| **`<human>`** | Dynamic interlocutor model, preferences, and accumulated rapport | `1,200` chars | `211` chars (`~52.8` tok) | `17.6%` |
| **`<active_task>`** | Current mission, craft order, or immediate turn objective | `800` chars | `75` chars (`~18.8` tok) | `9.4%` |
| **`<scratchpad>`** | Working notes, pending promises, and last sleep synthesis | `800` chars | `265` chars (`~66.2` tok) | `33.1%` |
| **Total Core Memory** | **Fixed conscious RAM in context** | **`4,800` chars** | **`828` chars (`~207.0` tok)** | **`17.3%`** |

Whenever an `append()` exceeds `char_limit`, `CoreMemoryManager` automatically executes **line-level FIFO pruning** (`lines.pop(0)`), guaranteeing that Core Memory can never induce *context bloat* even after thousands of interactions.

### 3.1. Dual Self-Editing Loop: `<memory_ops>` (LLM) + Deterministic Fallback (0 Tokens)

In [`MemoryToolExecutor`](../../../memory/memory_tools.py#L24-L240) we enforce a strict allowlist (`ALLOWED_TOOLS`) of **5 atomic primitives** enabling the agent to mutate its own cognitive state safely:
1. `core_memory_append(label, content)` — appends a note while respecting `char_limit`.
2. `core_memory_replace(label, old_content, new_content)` — replaces an exact clause.
3. `core_memory_rewrite(label, new_value)` — recompiles the entire block, truncating at the cap.
4. `assert_bitemporal_fact(subject, predicate, object_value, confidence)` — asserts or updates a triplet in `BiTemporalMemoryStore`.
5. `update_entity_relation(target_entity, relation_type, sentiment, weight, notes)` — inserts or updates a typed edge in the entity graph.

```mermaid
sequenceDiagram
    autonumber
    participant User as Interlocutor
    participant LLM as Dual LLM Router (S2)
    participant Exec as MemoryToolExecutor
    participant CM as CoreMemoryManager
    participant BT as BiTemporalMemoryStore
    participant KG as Entity Knowledge Graph

    User->>LLM: Turn message ("My name is Rodrigo, I am a cartographer...")
    alt Online Mode (LLM emits <memory_ops> block)
        LLM-->>Exec: Narrative reply + <memory_ops>[...]</memory_ops>
        Exec->>Exec: extract_memory_ops_from_text() strips visible text & validates JSON
    else Offline Mode or LLM without <memory_ops> block (0 tokens)
        User->>Exec: extract_and_apply_from_turn() (5 Spanish regex patterns)
    end
    Exec->>CM: core_memory_append("human" / "scratchpad")
    Exec->>BT: assert_bitemporal_fact(name, trade, preference, price)
    Exec->>KG: update_entity_relation(PROMISED_TO / ALLIED_WITH)
    Exec-->>User: Clean reply (no internal tags) + telemetry of applied ops
```

In our verified trace on `Valia`, upon receiving the message *"My name is Rodrigo, I am a cartographer from Bahiagris. I prefer alcohol-free chamomile infusions. Wheat costs 9 coins. I promise to bring maps of the northern pass"* *(all simulation utterances and query traces below are translated from the original Spanish simulation transcripts)*, the deterministic fallback path (`0 tokens`, `< 1 ms`) executed **9 successful atomic operations**: 3 appends to `<human>` (`211/1200` chars), 1 promise in `<scratchpad>` (`90/800` chars), 4 bi-temporal assertions (`fact_vali_0003`..`0006`), and 1 `PROMISED_TO` edge toward `Rodrigo`. When additionally receiving an LLM-emitted `<memory_ops>` block containing `update_entity_relation("Rodrigo", "ALLIED_WITH", sentiment=0.65, weight=0.85)`, the extractor stripped the internal XML from the user-visible response and applied the relation seamlessly.

---

## 4. Bi-Temporal Store (`BiTemporalMemoryStore`) and Epistemic Coherence

Inspired by *Graphiti / Zep* [12, 26] and the temporal model of *SuperLocalMemory 4.0* [4], [`BiTemporalMemoryStore`](../../../memory/bi_temporal.py#L35-L139) decouples the **moment a fact occurs in the world (`event_tick`)** from the **moment the agent records it (`asserted_tick`)** and the **instant it becomes superseded (`valid_until_tick`)**. **Figure 2** illustrates both the real temporal trace measured on `Valia` and the quantitative impact of this layer.

![Bi-Temporal Store: non-destructive supersession and as_of queries](images/art02_fig02_modelo_bitemporal_as_of.svg)

*Figure 2. (A) Real bi-temporal evolution of `Trigo → precio_actual` (Wheat → current price) in Valia (`fact_vali_0006 → 0009 → 0010`) and of `Paso de los Glaciares` (Glacier Pass, Benchmark `#1`) with `as_of(tick)` query cuts. (B) Empirical impact of the bi-temporal layer in the 5-seed ablation (`100%` vs. `33.3%`), Benchmark `#1`, LongMemEval Category 3, and Benchmark `#3` (ToM).*

### 4.1. Formal Semantics: Non-Destructive Supersession, Idempotent Reinforcement, and Half-Open Intervals

Given a new assertion $(s, p, o_{\text{new}}, t, c)$ in `assert_fact()`, the store inspects all active facts (`is_current == True`) matching the normalized pair $(s, p)$:
* **Case 1 — State transition ($o_{\text{prev}} \neq o_{\text{new}}$):** the old fact is **never deleted**. Its validity window is closed by setting `is_current = False`, `valid_until_tick = t`, and `superseded_by_id = new_id`, and the new version is inserted with `valid_until_tick = None` and `is_current = True`.
* **Case 2 — Idempotent confirmation ($o_{\text{prev}} = o_{\text{new}}$):** duplicate triplets are prevented and **epistemic reinforcement** is applied: `confidence = min(1.0, confidence + 0.05)` and `event_tick = max(event_tick, t)`.

Over this linked historical chain, any exact point-in-time query [`query_as_of(t_q)`](../../../memory/bi_temporal.py#L107-L122) enforces **half-open interval semantics**:

$$\mathcal{V}(t_q) = \bigl\{\, f \in \mathcal{F} \;\big|\; f.\text{event\_tick} \le t_q \;\land\; \bigl(f.\text{valid\_until\_tick} = \varnothing \;\lor\; t_q < f.\text{valid\_until\_tick}\bigr) \,\bigr\}$$

Right-openness ($t_q < \text{valid\_until\_tick}$) guarantees that at the exact tick of transition (for example, `T-120`, when wheat shifts from `9` to `15 coins`), **one and only one active truth** exists, eliminating ambiguous overlaps at temporal boundaries.

### 4.2. Epistemic Coupling with Theory of Mind (Benchmark `#3`)

The bi-temporal store does more than resolve historical queries (`6/6` hits and `3` auditable versions in `get_evolution_timeline()` on Benchmark `#1`; `4/4` in Category 3 of *LongMemEval*): it also serves as a **factual verification oracle** for `TheoryOfMind.assess_statement_veracity()`. In Benchmark `#3` ([`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L151-L216)), evaluated on 8 fresh statements (4 false and 4 consistent regarding newly injected facts unknown to any static heuristic), agent `Elena` achieves **`TP = 4, FP = 0, TN = 4, FN = 0`** (**Precision `1.00`, Recall `1.00`, F1 `1.00`**) and additionally passes the 2nd-order **Sally-Anne** false-belief test (`Bruno` believes the chest is still in `tahona_bruno` as seen at `T-10`, even though it was moved to `taberna_el_roble` at `T-20`).

---

## 5. 5-Channel Hybrid RRF Retrieval Engine, 3-Tier Embedding Chain, and A-MEM

To retrieve the most relevant memories without overflowing the LLM's token budget, [`retrieve_hybrid_detailed()`](../../../memory/cognitive_cortex.py#L380-L541) fuses **five orthogonal signals** through *Reciprocal Rank Fusion* (RRF) [31], modulated by a **semantic gate** and boosted by **retrospective A-MEM associative propagation** [23]. **Figure 3** details the complete pipeline alongside the live trace measured on `Valia`.

![Pipeline of the 5-Channel Hybrid RRF and A-MEM Retrieval Engine](images/art02_fig03_pipeline_rrf_5canales_amem.svg)

*Figure 3. Exact pipeline of `retrieve_hybrid_detailed()`: five parallel channels with their actual weights, semantic gate $g(d)$, RRF fusion ($k=15$), A-MEM associative propagation (`+0.14 × seed`), and table of the live trace measured on Valia at `T-260`.*

### 5.1. Resilient 3-Tier Embedding Chain (`memory/embeddings.py`)

To sustain a strictly *local-first* philosophy with no single point of failure, [`HybridEmbeddingEngine`](../../../memory/embeddings.py#L177-L458) is shared as a *singleton* (`get_shared_embedding_engine()`) across all 205 inhabitants and operates with **automatic 3-tier fallback**:

1. **Tier 1 — OpenAI-compatible embedding server (`/v1/embeddings`):** connects via direct `http.client` to `127.0.0.1` (e.g., `text-embedding-nomic-embed-text-v1.5`, `timeout = 0.6 s`) with a `30 s` cooldown after a negative probe so offline mode incurs zero polling latency.
2. **Tier 2 — CPU neural transformer via `fastembed` / ONNX Runtime (active by default):** loads `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (**384 dimensions**, native Spanish and multilingual paraphrase support) from a persistent local cache in `data/models_cache/` (`local_files_only=True` once downloaded), with secondary fallback to `sentence_transformers`.
3. **Tier 3 — Deterministic NumPy dense projection (`256d`, zero ML dependencies):** when no neural runtime is installed, builds an L2-normalized vector via *signed feature hashing* over `blake2b` (8 bytes: 4 bytes for index modulo `256` and sign bit `digest[4] & 1`), combining four weighted feature families:
   * Normalized words (`w = 1.5`) and stemmed morphological roots (`w = 2.2`).
   * **11 Spanish conceptual synonym groups** (`SEMANTIC_SYNONYM_GROUPS`: food, drink, money, fraud, guard, herb, bread, quarry, weather, autonomy, secret), injecting `__concept_XX__` tags (`w = 2.6` on raw word, `w = 2.2` on stem).
   * **Character 3-grams and 4-grams** over boundary-delimited stems `^...$` (`w = 0.75`) for morphological and typo tolerance.

Furthermore, all projections are cached in a bounded dictionary (`MAX_EMBEDDING_CACHE_SIZE = 4096` with `12.5%` FIFO eviction when full), preventing memory leaks across multi-year runs.

### 5.2. Cached Spanish NLP, Okapi BM25, and Spreading Activation

* **Channel 2 — Spanish Okapi BM25 (`BM25Scorer`, $k_1 = 1.5$, $b = 0.75$) [32]:** the Spanish preprocessing pipeline chains three pure functions decorated with `@lru_cache`: `normalize_spanish()` (Unicode `NFKD` diacritic stripping, `maxsize=16384`), `stem_spanish_token()` (38 Spanish inflectional and derivational suffixes preserving a minimum 3-letter root, `maxsize=16384`), and `tokenize_spanish_tuple()` (filtering 94 stopwords, `maxsize=8192`). Each memory caches its tokens in `cortex._bm25_tokens_cache[item.id]`, and `score_pretokenized()` computes document frequency ($\mathrm{DF}$) **solely for terms present in the query**, avoiding quadratic scaling over multi-month corpora:

$$\mathrm{BM25}(q, d) = \sum_{t \in q} \ln\!\left(\frac{N - \mathrm{df}(t) + 0.5}{\mathrm{df}(t) + 0.5} + 1\right) \cdot \frac{\mathrm{tf}(t, d) \cdot (k_1 + 1)}{\mathrm{tf}(t, d) + k_1 \cdot \left(1 - b + b \cdot \frac{|d|}{\mathrm{avgdl}}\right)}$$

* **Channel 3 — Spreading Activation on the Entity Graph [18, 33]:** entities matched in the query act as seeds with initial activation $a_0 = 1.0$. Through breadth-first traversal (`spreading_activation`, [`cognitive_cortex.py`](../../../memory/cognitive_cortex.py#L339-L368)) up to `max_hops = 2` bidirectional hops over `cortex.relations` (capped at `250` edges retaining highest weight and recency), activation propagates as $a(v) = \max\bigl(a(v),\, a(u) \cdot w_{uv} \cdot 0.6\bigr)$ whenever above the `0.15` threshold. Each memory inherits the maximum activation across its `associated_entities`.

### 5.3. Exact Formulation of 5-Channel RRF, Semantic Gate $g(d)$, and A-MEM

Channels 4 and 5 contribute temporal and affective context:
* **Channel 4 (Ebbinghaus Recency):** $s_R(d) = \exp\bigl(-0.0008 \cdot \max(0, t - t_d)\bigr)$, corresponding to an exact half-life of $t_{1/2} = \frac{\ln 2}{0.0008} \approx 866.4\text{ ticks} \approx \mathbf{9.02\text{ simulated days}}$.
* **Channel 5 (Salience & PAD Congruence):** $s_S(d) = 0.45 \cdot \mathrm{imp}(d) + 0.35 \cdot \mathrm{conf}(d) + 0.20 \cdot \left(1 - \frac{|v_{\text{cur}} - v_d|}{2}\right)$.

Because the five channels operate on incommensurate scales (cosine in $[0, 1]$, unbounded BM25, graph activation in $[0, 1]$), ordinal ranks $\mathrm{rank}_c(d) \in \{1, \dots, N\}$ are fused via **weighted RRF** with constant $k = \min(\mathrm{rrf\_k}, 25) = 15$ and weights $(w_V, w_B, w_G, w_R, w_S) = (2.20,\; 1.40,\; 1.15,\; 0.28,\; 0.38)$:

$$\mathrm{RRF}_0(d) = \sum_{c \in \{V, B, G\}} \frac{w_c \cdot \mathbb{I}[s_c(d) > \tau_c]}{15 + \mathrm{rank}_c(d)} + 0.16 \cdot s_V(d) + \sum_{c \in \{R, S\}} \frac{w_c \cdot g(d)}{15 + \mathrm{rank}_c(d)}$$

with thresholds $\tau_V = 0.04$, $\tau_B = 0.0$, $\tau_G = 0.0$, and **semantic gate** $g(d)$ defined as:

$$g(d) = \begin{cases} 1.00 & \text{if } s_V(d) \ge 0.22 \;\lor\; s_B(d) > 0 \;\lor\; s_G(d) > 0 \\ 0.25 & \text{otherwise (75\% attenuation on recent distractors)} \end{cases}$$

**A-MEM Mechanism (*Agentic Memory* / Zettelkasten) [23, 24]:**
1. *On write (`_link_memory_amem`):* when an embedded memory is recorded, a vectorized NumPy dot product (`mat @ new_vec`) is computed against the 36 most recent active embedded memories (avoiding cascading ONNX calls). If $s_{\text{link}} = \cos(\mathbf{e}_{\text{new}}, \mathbf{e}_{\text{old}}) + 0.12 \cdot \min(2, |E_{\text{new}} \cap E_{\text{old}}|) \ge 0.42$, bidirectional links are inserted into `linked_memory_ids` (up to 2 new links, cap 6 per node) and the older memory's `amem_context_tags` are enriched retrospectively.
2. *On read (`retrieve_hybrid_detailed`):* the **top 3 highest-scoring seeds** with $\mathrm{RRF}_0(s) > 0.04$ propagate an associative boost to their linked neighbors:

$$\mathrm{RRF}(d') \leftarrow \mathrm{RRF}(d') + 0.14 \cdot \mathrm{RRF}_0(s) \quad \forall d' \in \text{linked\_memory\_ids}(s)$$

In the live trace of **Figure 3** for the query *"What is Kaelen's connection to the chest in the document repository?"* at `T-260`, the engine ranks exactly `#1` (`mem_val_eve_0007`, `T-30`, `RRF = 0.4882`, `cos = 0.614`, `BM25 = 3.05`, `Graph = 1.00`) and `#2` (`mem_val_eve_0008`, `T-150`, `RRF = 0.4649`, `cos = 0.539`, `BM25 = 6.37`, `Graph = 1.00`) the two episodes separated by 120 ticks and bridged by A-MEM with `amem_context_tags = [archivo, bronce, kaelen]`, opening **more than a 2× score margin** ahead of the first tangential candidate (`#3`, `RRF = 0.2017`). Finally, [`assemble_context_briefing()`](../../../memory/cognitive_cortex.py#L559-L595) compiles Core Memory + 4 current bi-temporal facts + Top-4 RRF memories into a compact briefing (`2,983` characters / `~745.8` tokens in this enriched trace; `~564.9` tokens on average in the 91-day benchmark).

---

## 6. Complete Lifecycle: 4-Layer Ingestion, Cognitive Seeding, and Synaptic Sleep (*Dreaming*)

A living cortex does not merely log events: it **assimilates literary knowledge**, supports **controlled experimental injections**, and **reorganizes itself nightly while the agent sleeps**. **Figure 5** presents the actual semantic graph and overnight consolidation measured on `Valia`.

![Live trace on Valia: Relational Graph, A-MEM, and Dreaming Consolidation](images/art02_fig05_traza_grafo_amem_dreaming.svg)

*Figure 5. (A) Actual graph of 8 typed relations in Valia plus retrospective A-MEM associative bridge (`+120` ticks) between `mem_val_eve_0007` and `mem_val_eve_0008`. (B) Live execution of the 5 phases of `SleepTimeDreamingEngine` at `T-288` and Benchmark `#5` results (affective recovery across 30 stress cycles while preserving `<persona>`).*

### 6.1. 4-Layer Documentary Ingestion (`KnowledgeIngestionEngine`)

When a book or treatise is given to an NPC via [`KnowledgeIngestionEngine.ingest_book_or_document()`](../../../memory/knowledge_ingestion.py#L49-L162), unstructured prose is projected simultaneously across **four cognitive layers**—synthesizing *Voyager*'s executable procedural library [2] and *GARP*'s deterministic local execution [3] with *Letta*'s archival memory [6] and *SuperLocalMemory 4.0*'s governed skill versioning [4]—using LLM JSON extraction when online or deterministic multi-domain extraction covering cooking, baking, smithing, alchemy, botany, carpentry, and law when offline:

```mermaid
flowchart LR
    DOC["Raw Treatise / Book\n(e.g., Culinary Compendium of the Valley)"] --> EXT["Dual Extraction\n(LLM JSON or Multi-Domain Rules)"]
    EXT --> L1["Layer 1 · Semantic & Bi-Temporal\nFACT Triplets + Typed Edges\n(REQUIRES, PROVIDES, PAIRS_WELL_WITH)"]
    EXT --> L2["Layer 2 · Procedural (Voyager)\nExecutableSkill in SkillLibrary\n(tools, ingredients, steps, mastery=0.30)"]
    EXT --> L3["Layer 3 · Archival (Tier 2)\narchival_documents[doc_id] +\nprotected BACKGROUND entry"]
    EXT --> L4["Layer 4 · Core Memory (Letta)\nAutomatic update of\n<skills> or <persona> in context"]
```

A notable practical engineering detail in `_extract_procedural_skills()` ([`knowledge_ingestion.py`](../../../memory/knowledge_ingestion.py#L375-L380)) is the **anti-false-positive material guard**: in culinary recipes mentioning *"iron cauldron"* (`caldero de hierro`) or *"iron skillet"* (`sartén de hierro`), the parser separates utensils (`TOOL_LEXICON`) from ingredients (`MATERIAL_LEXICON`) and requires an explicit mention of *"iron ingot"* (`lingote de hierro`) or *"iron ore"* (`mena de hierro`) before requiring metallic ore to cook. In our live trace using Master Gaston's *Compendio Culinario del Valle* (*Culinary Compendium of the Valley*), Valia extracted `2` ontological facts, `3` semantic edges (`RELATES_TO`, `PAIRS_WELL_WITH`, `REQUIRES`), `1` executable skill (`Estofado de Ciervo al Enebro` / *Juniper Venison Stew*, `4` steps, initial mastery `0.30`), archived `doc_coc_2262`, and updated her Core Memory.

### 6.2. Controlled Cognitive Acceleration (`CognitiveSeedingEngine`)

To study in the lab how an NPC's behavior evolves under decades of experience without simulating thousands of preceding days, [`CognitiveSeedingEngine`](../../../memory/cognitive_seeding.py#L42-L1212) provides **10 reproducible presets**: **5 general experimental archetypes** (`traumatized_merchant`, `awakened_existential`, `court_diplomat_secrets`, `master_artisan_polymath`, `veteran_sentinel`) and **5 canonical biographical room profiles** for [El Salón de las Rosas (`casa_meretrices`)](salon_de_las_rosas/README.md) (`salon_madame_margot`, `salon_rosalia_naipes`, `salon_celina_galanteria`, `salon_viviana_laud`, `salon_mirabel_confidencias`), which coordinately populate all 8 character layers (events, dialogues, reflections, bi-temporal facts, *Voyager* skills, Core Memory patches, graph edges, baseline PAD shift, and `SocialBondsEngine` ties).

### 6.3. Overnight Synaptic Consolidation (`SleepTimeDreamingEngine`)

Inspired by *Letta*'s *Sleep-Time Compute / Dreaming* [7], *Supermemory* [13], and the *Summarize-and-Forget* mechanism of *Lyfe Agents* [21], [`SleepTimeDreamingEngine.execute_sleep_dreaming_cycle()`](../../../memory/dreaming.py#L36-L304) runs five nightly phases to keep **RAM, SQLite size, and retrieval precision strictly bounded in `O(1)`** over simulated years:

1. **Phase 1 — 3-Threshold Ebbinghaus Pruning, Deduplication, and Physiological Caps:**
   * Items tagged `protected_landmark` and modalities `BACKGROUND`, `FACT`, and `SKILL` are immune.
   * Trivial events/dialogues (`importance < 0.30`), routines older than 2 days (`> 192 ticks`) with importance `< 0.68`, and moderate episodes older than 7 days (`> 672 ticks`) with importance `< 0.75` are deactivated immediately.
   * `_dedup_fingerprint()` strips temporal tags `(T-XXXX)` to deduplicate repeated daily routines, always preserving the freshest instance.
   * Hard caps: **`MAX_ACTIVE_EPISODIC = 110`** (retaining highest strength $\mathrm{imp} \cdot \exp(-\Delta t / 288)$), **`MAX_ACTIVE_REFLECTIONS = 14`**, and **`MAX_INACTIVE_ARCHIVE = 120`** (purging excess inactive records along with their `_bm25_tokens_cache` entries and cleaning dangling pointers in active nodes' `linked_memory_ids`).
2. **Phase 2 — Inductive Reflective Synthesis:** gathers up to 5 recent experiences with `importance ≥ 0.60` and generates a new `REFLECTION` aligned with non-parametric experiential learning (*ExpeL* [25] and *Reflexion* [34]) (via the local LLM with `task_type="dreaming"` when online, or via entity- and mean-valence-grounded thematic synthesis when offline).
3. **Phase 3 — Hygienic Core Memory Maintenance:** replaces only the previous `- Consolidación T-...` line in `<human>` (preventing unbounded accumulation over weeks) and updates `<scratchpad>` with the nightly synthesis (≤ 240 characters).
4. **Phase 3.5 — Realistic Synaptic Skill Rehearsal (Anti-Inflation):** unlike naive systems that passively inflate skills every night, it consolidates only skills newly studied (`+0.05`, once) or practiced since the prior sleep cycle (`+0.08`), tracked via `_last_consolidated_practices`.
5. **Phases 4 and 5 — Bi-Temporal Reconciliation and Homeostatic/PAD Restoration:** restores energy to `1.0`, discharges `surprise_charge` to `0.0`, reduces curiosity by `0.20`, and damps affect toward baseline (`pleasure = 0.75·current + 0.25·baseline`, `arousal = baseline`). In **Benchmark `#5`** (`30` cycles of adversarial stimuli on `Bruno`), stress drift drops from **`2.0180` to `1.8095` (`−10.3%`)** while keeping the `<persona>` block intact (`core_persona_preserved = True`).

---

## 7. Experimental Evaluation, Multi-Seed Ablation Study, and Error Analysis

All metrics reported below were executed directly on the frozen Aethelgard v40 codebase using the CPU neural backend **`fastembed_onnx (paraphrase-multilingual-MiniLM-L12-v2, 384d)`** with zero external cloud calls. **Figure 4** synthesizes the three empirical axes: multi-seed ablation, external *LongMemEval/LoCoMo* evaluation, and real CPU latency profiling.

![Multi-Seed Ablation Study, LongMemEval/LoCoMo 20Q, and CPU Latency Profiling](images/art02_fig04_ablacion_longmemeval_latencias.svg)

*Figure 4. (A) Ablation study across 5 seeds (`42, 101, 2026, 777, 1337`) with $\pm \sigma$ error bars. (B) Per-category accuracy on the LongMemEval/LoCoMo-style evaluation (20Q: `19/20 = 95.0%`) and Benchmark `#2` comparison. (C) Actual CPU latency profiling on a logarithmic scale demonstrating ONNX batching (`4.2×`) and Spanish `@lru_cache` (`276.6×`) speedups.*

### 7.1. Multi-Seed Ablation Study (*Ceteris Paribus*)

Using [`ExternalEvalAndAblationSuite.run_ablation_study()`](../../../experiments/ablation_and_external_eval.py#L248-L411), we evaluated **5 architectural variants** over the same corpus of 7 target documents, 14 per-seed randomized distractors, 3 bi-temporal windows, and 7 low-lexical-overlap paraphrased queries, computing the composite metric $\mathrm{Composite} = 0.50\cdot\mathrm{MRR} + 0.20\cdot\mathrm{Recall@3} + 0.30\cdot\mathrm{TemporalAcc}$. We report both the **3 canonical `pytest` seeds** (`42, 101, 2026`) and the **5-seed extension** (`42, 101, 2026, 777, 1337`):

| Evaluated Variant | MRR (5 seeds) | Recall@3 (5 seeds) | Temporal Acc. | Composite (5 seeds) | Composite (3 seeds `pytest`) | Drop vs. Full (5 seeds) |
|---|---:|---:|---:|---:|---:|---:|
| **`Full_VanguardCortex`** *(complete)* | **`0.8305 ± 0.0177`** | **`94.29%`** | **`100.0%`** | **`0.9038 ± 0.0235`** | `0.8913 ± 0.0220` | — *(reference)* |
| `Ablation_No_Graph_AMEM` *(no graph or A-MEM)* | `0.8281 ± 0.0180` | `91.43%` | `100.0%` | `0.8969 ± 0.0239` | `0.8798 ± 0.0021` | `−0.0069` *(−2.86 pp R@3)* |
| `Ablation_No_BiTemporal` *(flat overwrite)* | `0.8305 ± 0.0177` | `94.29%` | **`33.33%`** | **`0.7038 ± 0.0235`** | `0.6913 ± 0.0220` | **`−0.2000`** *(−66.7 pp Temp)* |
| `Ablation_No_Neural_Vector` *(no ONNX vector)* | **`0.4148 ± 0.0226`** | **`45.71%`** | `100.0%` | **`0.5988 ± 0.0218`** | `0.5865 ± 0.0091` | **`−0.3050`** *(−0.4157 MRR)* |
| `Baseline_Lexical_Exact` *(Day-0 overlap)* | **`0.0714 ± 0.0000`** | **`14.29%`** | **`33.33%`** | **`0.1643 ± 0.0000`** | `0.1643 ± 0.0000` | **`−0.7395`** *(total collapse)* |

The causal reading of the table is unambiguous:
* Disabling the **384d ONNX neural vector channel** halves MRR (`0.8305 → 0.4148`, a **`−0.4157`** drop) and cuts Recall@3 from `94.29%` to `45.71%`, demonstrating that BM25 and graph traversal alone cannot handle Spanish paraphrases.
* Disabling the **bi-temporal layer** collapses historical queries (`100.0% → 33.33%`, retaining only the latest current value).
* Disabling the **entity graph and A-MEM** specifically degrades `Recall@3` (`94.29% → 91.43%` across 5 seeds and `90.48% → 85.71%` across 3 seeds) on the multi-hop bridge query (*"What is the relation between the old archive and Kaelen's sealed box?"*).

Complementarily, **Benchmark `#2`** ([`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L61-L148)) compares 5-Channel RRF against classic Jaccard-based affective retrieval (`affective_retrieve` in [`memory/retrieval.py`](../../../memory/retrieval.py)) on 6 paraphrased queries: RRF achieves **MRR `0.9167`** and **Recall@3 `100.0%` (`6/6`, five ranked `#1` and one `#2`)**, compared to **MRR `0.4222`** and **Recall@3 `50.0%` (`3/6`, two missing from top-5)** for the lexical baseline (a **`+0.4945`** MRR gain).

### 7.2. Adapted *LongMemEval / LoCoMo* External Evaluation (20Q)

Following the five long-term memory dimensions established by *LongMemEval* [28], the multi-session distractor design of *LoCoMo* [29], and the methodological guidance on evaluating agentic memory from *Letta Research* [19], [`run_longmemeval_locomo_eval(seed=42)`](../../../experiments/ablation_and_external_eval.py#L52-L242) executes three sessions separated by 18 distractors and **5 complete sleep cycles** (`cur_tick = 1150`):

| Evaluated Category | Passed Tests | Accuracy | Verified Cognitive Mechanism |
|---|---:|---:|---|
| 1. *Single-Session Recall* (paraphrases after 5 sleep cycles) | `3 / 4` | `75.0%` | 5-Channel RRF + landmark survival (`imp ≥ 0.76`) |
| 2. *Multi-Session Synthesis* (A-MEM bridges + 2-hop graph) | `4 / 4` | **`100.0%`** | A-MEM links (`Δt ≥ 100` ticks) + `spreading_activation` |
| 3. *Temporal Knowledge Update* (3 prices + severed bridge) | `4 / 4` | **`100.0%`** | `BiTemporalMemoryStore.query_as_of(50 / 300 / 400 / 900)` |
| 4. *Preference & Social Reputation* (gratitude & fraud) | `4 / 4` | **`100.0%`** | Persistent `<human>` + discounts (`0.80×`) & trade blacklist |
| 5. *Abstention & False-Premise Resistance* (ToM) | `4 / 4` | **`100.0%`** | Deception detection (`99 MP`, Silver Coins) + abstention on unseen topics (`cos < 0.45`) |
| **Global Total (*LongMemEval/LoCoMo 20Q*)** | **`19 / 20`** | **`95.0%`** | **PASS** *(acceptance threshold: ≥ 90%)* |

### 7.3. Real Latency Profiling on Consumer CPU

To confirm real-time viability on consumer hardware without a dedicated GPU, we benchmarked every primitive in [`memory/embeddings.py`](../../../memory/embeddings.py) directly across 32 realistic Spanish documents:

| Measured Operation (`paraphrase-multilingual-MiniLM-L12-v2`) | Mean Latency per Item | Relative Factor | Architectural Implication |
|---|---:|---:|---|
| Single ONNX 384d call (uncached) | `126.81 ms` | `1.0×` *(baseline)* | Prohibitive if triggered on every micro-event of 205 NPCs |
| **Batched ONNX 384d `embed_batch(32)`** (`lazy_embed=True`) | **`30.17 ms`** | **`4.2×` faster** | Amortizes ONNX cost on demand only during RRF queries |
| NumPy `256d` fallback dense projection (`blake2b`) | `1.99 ms` | `63.7×` faster | Near-instant fallback on environments without `fastembed` |
| Cold Spanish tokenization + stemming | `0.151 ms` | `839×` faster | `4.835 ms` across 32 unseen texts |
| **In-RAM embedding cache (`_cache` hit)** | **`2.54 µs`** | **`~50,000×` faster** | Repeated lookups are effectively free |
| **Warm Spanish tokenization + stemming (`@lru_cache`)** | **`0.55 µs`** | **`276.6×` vs. cold** | Eliminates BM25 bottleneck over multi-month horizons |

### 7.4. Critical Error Analysis and Known Limitations

An honest scientific report must dissect its failures with the same rigor as its successes. Inspecting the **single miss** (`19/20`) on *LongMemEval 20Q*, we find that it occurred on the extreme paraphrase query *"danger of thieves on the stone-extraction road"* (*"peligro de ladrones en el camino de extracción de piedra"*) targeting memory `T-18` about *"highwaymen on the quarry trail"* (*"salteadores en el sendero de la cantera"*):
1. **Zero lexical overlap (`BM25 = 0.0` across the entire top-5):** the Spanish terms *"ladrones"* (thieves) and *"extracción de piedra"* (stone extraction) share no morphological stem with either *"salteadores"* (highwaymen) or *"cantera"* (quarry), placing 100% of retrieval burden on the 118M-parameter dense encoder `paraphrase-multilingual-MiniLM-L12-v2`.
2. **Near-miss right outside `top_k=3`:** the A-MEM-linked bridge memory (`T-230`: *"The night patrol reinforced the outpost near the quarry after Varek's warnings about robberies"*) landed at **rank `#4`** (`RRF = 0.2047`, `cos = 0.3045`), narrowly edged out by more recent archive/chest memories (`#1–#3`, `cos = 0.375–0.424`).
3. **Open improvement avenues preserving local latency:** (a) adding an optional lightweight multilingual *cross-encoder* re-ranking stage restricted to the Top-8 RRF candidates (~15–25 ms on CPU); (b) expanding domain semantic groups or the entity synonym lexicon (`cantera ↔ extracción de piedra`, `salteadores ↔ ladrones`) inside `spreading_activation()`; and (c) evaluating INT8-quantized ONNX models (`bge-m3` / `multilingual-e5-small`) to bring batched latency below `15 ms/item`.

---

## 8. Conclusions and Transition to Article 03

Decoupling memory inside `VanguardCognitiveCortex` proves that autonomous agents can achieve **biographical continuity, point-in-time `as_of` temporal reasoning, controlled in-context self-editing, executable documentary learning, and bounded sleep-time consolidation** on consumer hardware, reaching **95.0% on *LongMemEval/LoCoMo*** and a **`+0.7395`** composite gain over traditional lexical retrieval.

Yet possessing a fast, accurate memory cortex immediately poses the next architectural question: **when does an NPC actually need to invoke the LLM to reason or speak, and when should it resolve the turn locally in under 1 millisecond at 0 tokens?** In the next **Article 03**, we dissect [`FastDecisionGate`](../../../core/decision_gating.py), the causal boundary between System 1 and System 2, and the design of the **Local Dual-LLM Router** (`google/gemma-4-e2b` + `lfm3-1.7b`) with anti-thrashing detection and lock-free HTTP I/O.

---

## 9. Bibliographic References

References `[1]` through `[30]` and `[34]` are cataloged and verified in the project's documentary compendium ([`fuentes_memoria_npc.txt`](../../../fuentes_memoria_npc.txt)); references `[31]` through `[33]` correspond to the foundational algorithmic papers for RRF, Okapi BM25, and *Spreading Activation*:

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
