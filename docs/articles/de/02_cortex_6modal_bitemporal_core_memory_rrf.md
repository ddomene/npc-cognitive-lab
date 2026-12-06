# Artikel 02 — 6-Modaler Gedächtnis-Kortex, Bitemporaler Speicher, Selbsteditierendes Core Memory und Hybride 5-Kanal-RRF-Suche

> ⬅️ [Zurück zur Haupt-README](../../../README.de.md) · 📚 [Serienverzeichnis](README.md) · ◀️ [Artikel 01: Einleitung](01_introduccion_arquitectura_cognitiva_desacoplada.md) · ▶️ [Artikel 03: FastDecisionGate & Dual-LLM-Router](03_fast_decision_gating_sistema12_enrutador_dual_llm.md)  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../02_cortex_6modal_bitemporal_core_memory_rrf.md) · [🇬🇧 English](../en/02_cortex_6modal_bitemporal_core_memory_rrf.md) · [🇫🇷 Français](../fr/02_cortex_6modal_bitemporal_core_memory_rrf.md) · 🇩🇪 **Deutsch**
>
> **Reihe:** NPC Cognitive Lab — Umfassende Wissenschaftliche Dokumentation (Artikel 02 von 06)  
> **Auditierte Module:** [`memory/cognitive_cortex.py`](../../../memory/cognitive_cortex.py), [`memory/bi_temporal.py`](../../../memory/bi_temporal.py), [`memory/core_memory.py`](../../../memory/core_memory.py), [`memory/memory_tools.py`](../../../memory/memory_tools.py), [`memory/embeddings.py`](../../../memory/embeddings.py), [`memory/skill_library.py`](../../../memory/skill_library.py), [`memory/knowledge_ingestion.py`](../../../memory/knowledge_ingestion.py), [`memory/dreaming.py`](../../../memory/dreaming.py), [`memory/cognitive_seeding.py`](../../../memory/cognitive_seeding.py), [`memory/persistence.py`](../../../memory/persistence.py)  
> **Empirische Evaluation:** `19/20` (**95,0 %**) in *LongMemEval/LoCoMo 20Q* · `0,9038 ± 0,0235` in der Multi-Seed-Ablationsstudie (5 Seeds) · Benchmarks `#1`, `#2`, `#3` und `#5` **PASS**

![Redaktionelles Titelbild des 6-Modalen Kognitiven Kortex und Bitemporalen Graphen von Aethelgard v40](../images/art02_portada_cortex_6modal.png)

---

## Zusammenfassung (*Abstract*)

Die meisten frühen Gedächtnisimplementierungen für Agenten auf Basis großer Sprachmodelle (Large Language Models, LLMs) beschränken sich auf eine flache Vektordatenbank mit statischer *Retrieval-Augmented Generation* (RAG). Obwohl für passive Dokumentensuche nützlich, versagt dieser Ansatz in persistenten lebendigen Welten systematisch: Er überschreibt oder vermischt veraltete Fakten mit aktuellen Wahrheiten, verwechselt Gerüchte Dritter mit direkten Erlebnissen, besitzt keine assoziativen Verknüpfungen zwischen zeitlich weit auseinanderliegenden Episoden und lässt routinemäßiges Hintergrundrauschen im Gedächtnis grenzenlos anwachsen.

Dieser zweite Artikel seziert im Detail das Gedächtnissubsystem von **NPC Cognitive Lab (Aethelgard v40)** rund um [`VanguardCognitiveCortex`](../../../memory/cognitive_cortex.py). Wir erläutern: (1) seine Dreiebenen-Hierarchie aus **selbsteditierendem Core Memory** im Kontext (*Letta/MemGPT*-Muster mit 5 `<memory_ops>`-Werkzeugen und deterministischem 0-Token-Fallback), einem **vereinheitlichten kognitiven Speicher mit 6 Modalitäten** (`BACKGROUND`, `FACT`, `EVENT`, `DIALOGUE`, `REFLECTION`, `SKILL`) samt Archival-Speicher Tier 2 und transaktionaler **SQLite-WAL**-Persistenz; (2) den **bitemporalen** Speicher [`BiTemporalMemoryStore`](../../../memory/bi_temporal.py) mit nicht-destruktiver Ablösung (*Supersession*), idempotenter epistemischer Verstärkung und exakten `query_as_of(tick)`-Abfragen über halboffene Intervalle; (3) die hybride **5-Kanal-RRF-Suchmaschine** (neuronale **CPU-ONNX-384d**-Embeddings mit dreistufiger resilienter Degradation, spanisches **Okapi BM25** mit `@lru_cache`, Multi-Hop-**Spreading Activation** auf dem Entitätengraphen, exponentieller Ebbinghaus-Zerfall und affektive PAD-Salienz), geschützt durch eine **semantische Schranke** $g(d) \in \{0{,}25, 1{,}00\}$ und verstärkt durch retrospektive assoziative **A-MEM**-Verknüpfungen; sowie (4) den vollständigen Lebenszyklus aus **4-Schichten-Dokumentenaufnahme**, **Cognitive Seeding** und **nächtlicher Konsolidierung (*Dreaming*)** mit streng begrenzten physiologischen Obergrenzen.

Die reproduzierbaren Experimente auf dem aktuellen Codebestand bestätigen eine Gesamtgenauigkeit von **95,0 % (`19/20`)** in unserer adaptierten *LongMemEval/LoCoMo*-Suite, einen zusammengesetzten Score von **`0,9038 ± 0,0235`** in der 5-Seed-Ablationsstudie (gegenüber **`0,1643`** der exakten lexikalischen *Baseline*, Nettogewinn **`+0,7395`**), isolierte Grenzbeiträge von **`+0,4157` beim MRR** durch den neuronalen ONNX-384d-Vektorkanal sowie **`+0,6667` bei der temporalen Genauigkeit** durch die bitemporale Schicht, **MRR `0,9167` vs. `0,4222`** in Benchmark `#2`, **F1 `1,00`** bei epistemischem Widerspruch und *Sally-Anne*-Falschglaubenstest (Benchmark `#3`) sowie gemessene Beschleunigungen von **`4,2×`** durch ONNX-*Lazy-Batch-Embedding* (`126,81 → 30,17 ms/Eintrag`) und **`276,6×`** durch LRU-Caching in der spanischen Tokenisierung. Wir schließen mit einer transparenten Fehleranalyse des einzigen beobachteten Ausfalls in *LongMemEval* und den realen Latenz-Kompromissen auf Consumer-CPUs.

**Schlüsselwörter:** *6-Modaler Kognitiver Kortex, Bitemporales Gedächtnis, Core Memory (Letta/MemGPT), Reciprocal Rank Fusion (RRF), Spanisches Okapi BM25, Spreading Activation, A-MEM, Dreaming, Ablationsstudie, LongMemEval.*

---

## 1. Einleitung: Warum Flaches RAG Kein Agentisches Gedächtnis Ist

Ein häufiges Missverständnis im Agenten-Engineering besteht darin, **persistentes kognitives Gedächtnis** mit einem herkömmlichen RAG-Index (*Retrieval-Augmented Generation*) gleichzusetzen [11, 16]. In einem statischen RAG-System wird Text in *Chunks* zerlegt, jedes Fragment auf einen dichten Vektor projiziert und die $K$ nächsten Nachbarn per Kosinusähnlichkeit abgerufen. Wie die Übersichten von *MemoryLake* [16, 17], *CoALA* [22], *Letta* [6, 8], *Zep/Graphiti* [11, 26], *Mem0* [10, 27] und *SuperLocalMemory 4.0* [4] herausstellen, begegnet ein autonomer Agent, der über Monate eine lebendige Welt bewohnt, fünf Phänomenen, an denen flaches RAG scheitert:

1. **Zeitliche Veränderlichkeit von Fakten:** Ein Sack Weizen kostet in Tick `T-10` genau `9 Münzen`, steigt nach einem Unwetter in `T-120` auf `15 Münzen` und stabilisiert sich in `T-240` bei `12 Münzen`. Ein flacher Vektorindex liefert alle drei Fragmente gleichzeitig als nahezu identische Nachbarn zurück und provoziert Widersprüche im LLM; eine Schlüssel-Wert-Tabelle mit destruktivem Überschreiben bewahrt nur `12 Münzen` und zerstört die Fähigkeit, die Frage *„Wie viel kostete Weizen am Tag des Unwetters?“* zu beantworten [12, 26].
2. **Epistemische Heterogenität und Provenienz:** Ein von einem Fremden gehörtes Gerücht (`social_transmission`, Konfidenz `0,72`) darf nicht dasselbe Gewicht erhalten wie ein direktes Erlebnis (`direct_experience`, Konfidenz `1,00`) oder eine aus einem Traktat kompilierte physische Fertigkeit (`literature`, Modalität `SKILL`) [1, 14, 16].
3. **Assoziative Multi-Session-Verknüpfung (*Multi-Hop Synthesis*):** Übergibt ein Schmied in `T-30` einen Bronzeschlüssel für das Archiv und taucht in `T-150` in ebendiesem Archiv eine alte Truhe auf, scheitern Abfragen wie *„Was verbindet Kaelen mit der Truhe?“*, wenn der Index jede Erinnerung isoliert ohne Entitätengraphen oder retrospektive Verknüpfungen bewertet [23, 24, 25].
4. **Überflutung durch Routinerauschen (*Distractor Flooding*):** Bei 96 Ticks pro Tag sammelt ein Bewohner Tausende trivialer Mikroereignisse an. Ohne selektives Pruning nach Ebbinghaus, normalisierte Deduplizierung und eine semantische Schranke beim Abruf verdrängen frische Distraktoren entscheidende biografische Erinnerungen von vor Wochen [7, 13, 28, 29].
5. **Invarianz des bewussten Arbeitszustands:** Identität, Gesprächspartnermodell und aktive Aufgabe des Agenten müssen in einem festen, begrenzten Token-Budget dauerhaft sichtbar bleiben und vom Agenten selbst im Zuge des Lernens bearbeitbar sein (*Virtual Context Management*) [5, 6, 9].

Das Design von `memory/` in **Aethelgard v40** löst diese fünf Beschränkungen grundlegend über eine regierte, beobachtbare und vollständig lokal ausführbare Gedächtnisarchitektur [4, 20].

---

## 2. 6-Modale Taxonomie und Dreiebenen-Hierarchie (`VanguardCognitiveCortex`)

**Abbildung 1** zeigt die vollständige innere Anatomie von [`VanguardCognitiveCortex`](../../../memory/cognitive_cortex.py), gegliedert in **drei komplementäre Ebenen**: (1) im *Prompt* residentes **Core Memory** (begrenztes bewusstes RAM), (2) ein **vereinheitlichter Speicher mit 6 Modalitäten**, indexiert über RRF + A-MEM, sowie (3) **vier spezialisierte Speicher** (Bitemporal, Entitätengraph, Fertigkeitenbibliothek + Dokumentenarchiv sowie SQLite WAL).

![Innere Anatomie des VanguardCognitiveCortex in 3 Ebenen](images/art02_fig01_anatomia_cortex_6modal.svg)

*Abbildung 1. Anatomie von `VanguardCognitiveCortex` in Aethelgard v40: Ebene 1 (selbsteditierendes XML-Core-Memory mit real gemessener Auslastung bei Valia), Ebene 2 (6-modaler kognitiver Speicher mit Eager-vs.-Lazy-Embedding-Strategie und A-MEM-Links) sowie Ebene 3 (Bitemporaler Speicher, Entitätengraph, SkillLibrary/Archival und SQLite-WAL-Persistenz).*

### 2.1. Atomare Einheit `CognitiveMemoryItem` und 6-Modalitäten-Taxonomie

Jede in `cortex.items` gespeicherte Spur ist eine typisierte Instanz von [`CognitiveMemoryItem`](../../../memory/cognitive_cortex.py#L32-L50) mit 15 expliziten Feldern: `id` (deterministisches Format `mem_<npc3>_<mod3>_<seq4>`), `modality`, `content`, `tick`, `timestamp`, `importance` ($\in [0, 1]$), `emotional_valence` ($\in [-1, +1]$), `confidence` ($\in [0, 1]$), `provenance_type` (`direct_experience`, `social_transmission`, `deduction`, `literature`), `source_agent`, `associated_entities`, `keywords`, `metadata`, `is_active` und `embedding`.

In Anlehnung an die multimodale Taxonomie von *MemoryLake* [15, 16], ergänzt um den kontextexternen Archivspeicher von *Letta* [6] und die Typisierung von *MemoryLayer* [14], unterscheidet der Kortex **sechs aktive Modalitäten** zuzüglich eines **Tier-2-Archivspeichers (`archival_documents`)**:

| Modalität | Kognitive Rolle | Embedding-Strategie (`record_memory`) | Automatische Synchronisation | Aufbewahrungsrichtlinie im *Dreaming* |
|---|---|---|---|---|
| **`BACKGROUND`** | Welt-Lore, verarbeitete Traktate, unverletzliche Normen | *Lazy* (`O(1)` beim Schreiben; Batch bei Abfrage) | Verknüpft mit `archival_documents` | **Immun gegen Pruning** (bleibt lebenslang erhalten) |
| **`FACT`** | Überprüfbare Aussagen mit Subjekt, Prädikat und Objekt | *Eager* ONNX 384d + A-MEM-Link | Automatische Assertion in `BiTemporalMemoryStore` | **Immun gegen Pruning** (versioniert in `bi_temporal`) |
| **`EVENT`** | Chronologische episodische Erlebnisse mit PAD-Valenz | *Eager* bei `importance ≥ 0,65`; *Lazy* bei `< 0,65` | Speist 24h-Tagebuch (`get_daily_diary`) | Gestuftes Ebbinghaus-Pruning + Obergrenze `110` aktive |
| **`DIALOGUE`** | Gesprächsaustausch mit Gesprächspartner und Thema | *Eager* ONNX 384d + A-MEM-Link | Fasst Beziehung im Schlaf in `<human>` zusammen | Ebbinghaus-Pruning außer bei `protected_landmark` |
| **`REFLECTION`** | Induktive *Dreaming*-Einsichten und *ExpeL/Reflexion*-Regeln | *Eager* (oder *Lazy* bei Offline-Synthese) | Schreibt `<scratchpad>` im Schlaf neu | Obergrenze `14` ungeschützte aktive Reflexionen |
| **`SKILL`** | Deklarativer Eintrag erlernter Kompetenzen | *Eager* / 4-Schichten-Aufnahme | Verknüpft mit `ExecutableSkill` in `SkillLibrary` | **Immun gegen Pruning**; realistische synaptische Konsolidierung |
| *`archival_documents`* *(Tier 2)* | Volltext von Büchern/Traktaten außerhalb des *Prompts* | Kein Rohtext-Block-Embedding; per `doc_id` abrufbar | Referenziert aus `BACKGROUND` und `SKILL` | Vollständig persistiert in SQLite-Tabelle `archival_documents` |

> **Zentrale Effizienzentscheidung (*Eager vs. Lazy Embedding*):** In [`record_memory()`](../../../memory/cognitive_cortex.py#L127-L135) stellt die Bedingung `should_embed_eager = (not lazy_embed) and ((mod_up in ("FACT", "REFLECTION", "SKILL", "DIALOGUE")) or (importance >= 0.65))` sicher, dass Hunderte routinemäßiger Ereignisse der 205-NPC-Populationssimulation in `O(1)` erfasst werden, ohne bei jedem Tick ONNX-Inferenz auszulösen. Benötigt eine RRF-Abfrage deren Bewertung, vektorisiert `retrieve_hybrid_detailed()` sie in **einem einzigen `embed_batch()`-Aufruf**, was eine gemessene Beschleunigung um **`4,2×`** pro Eintrag ergibt (Abschnitt 7.3).

### 2.2. Strukturelles Klassendiagramm und Transaktionale SQLite-WAL-Persistenz

Um experimentelle Reproduzierbarkeit über Sitzungen hinweg im Sinne SQL-gestützter, regierter Gedächtnisarchitekturen [30] sicherzustellen, persistiert [`SQLiteStateStore`](../../../memory/persistence.py#L34-L170) sämtliche Kortexstrukturen atomar in `data/aethelgard.db` mit `PRAGMA journal_mode=WAL` und `PRAGMA foreign_keys=ON` (Kaskadenlöschung `ON DELETE CASCADE` plus nicht-destruktive Spaltenmigrationen für `embedding_json` und `tom_models_json`):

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
    VanguardCognitiveCortex o-- HybridEmbeddingEngine : gemeinsames Singleton
    SQLiteStateStore ..> VanguardCognitiveCortex : atomare WAL-Persistenz
```

---

## 3. Selbsteditierendes Core Memory und `<memory_ops>`-Werkzeuge (Letta- / MemGPT-Muster)

Direkt inspiriert vom virtuellen Kontextmanagement in *MemGPT* [9] und den *Memory Blocks* von *Letta* [5, 6, 8] verwaltet [`CoreMemoryManager`](../../../memory/core_memory.py#L42-L156) **vier persistente Blöcke, die im *System-Prompt* stets sichtbar sind**, jeweils gekapselt in strukturiertem XML mit expliziten Auslastungsmetadaten (`<metadata chars_current="..." chars_limit="..."/>`):

| XML-Block | Kognitiver Zweck | Obergrenze (`char_limit`) | Reale Nutzung im Trace (`Valia`) | Auslastung |
|---|---|---:|---:|---:|
| **`<persona>`** | Unverrückbare Identität, Beruf, Charakterzüge und Tonfall | `2.000` Zeichen | `277` Zeichen (`~69,2` Tok) | `13,8 %` |
| **`<human>`** | Dynamisches Modell des Gesprächspartners, Vorlieben und bisheriger Umgang | `1.200` Zeichen | `211` Zeichen (`~52,8` Tok) | `17,6 %` |
| **`<active_task>`** | Mission, Handwerksauftrag oder unmittelbares Ziel des aktuellen Spielzugs | `800` Zeichen | `75` Zeichen (`~18,8` Tok) | `9,4 %` |
| **`<scratchpad>`** | Arbeitsnotizen, offene Versprechen und Synthese des letzten Schlafs | `800` Zeichen | `265` Zeichen (`~66,2` Tok) | `33,1 %` |
| **Gesamt Core Memory** | **Festes bewusstes RAM im Kontext** | **`4.800` Zeichen** | **`828` Zeichen (`~207,0` Tok)** | **`17,3 %`** |

Überschreitet ein `append()`-Aufruf das `char_limit`, führt `CoreMemoryManager` automatisch ein **zeilenweises FIFO-Pruning** (`lines.pop(0)`) aus und garantiert damit, dass das Kerngedächtnis selbst nach Tausenden von Interaktionen niemals *Context Bloat* verursachen kann.

### 3.1. Dualer Selbsteditierungszyklus: `<memory_ops>` (LLM) + Deterministischer Fallback (0 Tokens)

In [`MemoryToolExecutor`](../../../memory/memory_tools.py#L24-L240) implementieren wir eine strikte Positivliste (`ALLOWED_TOOLS`) von **5 atomaren Primitiven**, über die der Agent seinen eigenen kognitiven Zustand sicher mutieren kann:
1. `core_memory_append(label, content)` — fügt eine Notiz unter Einhaltung von `char_limit` an.
2. `core_memory_replace(label, old_content, new_content)` — ersetzt eine exakte Klausel.
3. `core_memory_rewrite(label, new_value)` — kompiliert den Block vollständig neu und kürzt auf die Obergrenze.
4. `assert_bitemporal_fact(subject, predicate, object_value, confidence)` — speichert oder aktualisiert ein Tripel in `BiTemporalMemoryStore`.
5. `update_entity_relation(target_entity, relation_type, sentiment, weight, notes)` — fügt eine typisierte Kante im Entitätengraphen ein oder aktualisiert sie.

```mermaid
sequenceDiagram
    autonumber
    participant User as Gesprächspartner
    participant LLM as Dual-LLM-Router (S2)
    participant Exec as MemoryToolExecutor
    participant CM as CoreMemoryManager
    participant BT as BiTemporalMemoryStore
    participant KG as Entitäten-Wissensgraph

    User->>LLM: Nachricht des Spielzugs ("Ich heiße Rodrigo, ich bin Kartograf...")
    alt Online-Modus (LLM sendet <memory_ops>-Block)
        LLM-->>Exec: Narrative Antwort + <memory_ops>[...]</memory_ops>
        Exec->>Exec: extract_memory_ops_from_text() bereinigt sichtbaren Text und validiert JSON
    else Offline-Modus oder LLM ohne <memory_ops>-Block (0 Tokens)
        User->>Exec: extract_and_apply_from_turn() (5 spanische Regex-Muster)
    end
    Exec->>CM: core_memory_append("human" / "scratchpad")
    Exec->>BT: assert_bitemporal_fact(Name, Beruf, Vorliebe, Preis)
    Exec->>KG: update_entity_relation(PROMISED_TO / ALLIED_WITH)
    Exec-->>User: Bereinigte Antwort (ohne interne Tags) + Telemetrie angewandter Ops
```

In unserem verifizierten Trace mit `Valia` auf die Nachricht *„Ich heiße Rodrigo, ich bin Kartograf aus Bahiagris. Ich bevorzuge Kamillentee ohne Alkohol. Der Weizen kostet 9 Münzen. Ich verspreche, Karten vom Nordpass mitzubringen“* *(übersetzt aus dem spanischen Originaltranskript der Simulation)* löste der deterministische Fallback-Pfad (`0 Tokens`, `< 1 ms`) **9 erfolgreiche atomare Operationen** aus: 3 Einträge in `<human>` (`211/1200` Zeichen), 1 Versprechen in `<scratchpad>` (`90/800` Zeichen), 4 bitemporale Assertions (`fact_vali_0003`..`0006`) und 1 `PROMISED_TO`-Kante zu `Rodrigo`. Als anschließend ein vom LLM generierter `<memory_ops>`-Block mit `update_entity_relation("Rodrigo", "ALLIED_WITH", sentiment=0.65, weight=0.85)` eintraf, bereinigte der Extraktor die für den Nutzer sichtbare Antwort und übernahm die Beziehung nahtlos.

---

## 4. Bitemporaler Speicher (`BiTemporalMemoryStore`) und Epistemische Kohärenz

Inspiriert von *Graphiti / Zep* [12, 26] sowie dem Temporalmodell von *SuperLocalMemory 4.0* [4] entkoppelt [`BiTemporalMemoryStore`](../../../memory/bi_temporal.py#L35-L139) den **Zeitpunkt, zu dem ein Ereignis in der Welt eintritt (`event_tick`)**, vom **Zeitpunkt, zu dem der Agent es erfasst (`asserted_tick`)**, sowie vom **Zeitpunkt seiner Ablösung (`valid_until_tick`)**. **Abbildung 2** veranschaulicht sowohl den real bei `Valia` gemessenen Zeitverlauf als auch die quantitative Wirkung dieser Schicht.

![Bitemporaler Speicher: nicht-destruktive Ablösung und as_of-Abfragen](images/art02_fig02_modelo_bitemporal_as_of.svg)

*Abbildung 2. (A) Reale bitemporale Entwicklung von `Trigo → precio_actual` bei Valia (`fact_vali_0006 → 0009 → 0010`) und des `Paso de los Glaciares` (Benchmark `#1`) mit `as_of(tick)`-Abfrageschnitten. (B) Empirischer Einfluss der bitemporalen Schicht in der 5-Seed-Ablation (`100 %` vs. `33,3 %`), Benchmark `#1`, LongMemEval Kategorie 3 und Benchmark `#3` (ToM).*

### 4.1. Formale Semantik: Nicht-Destruktive Ablösung, Idempotente Verstärkung und Halboffene Intervalle

Bei einer neuen Assertion $(s, p, o_{\text{new}}, t, c)$ in `assert_fact()` prüft der Speicher alle aktuell gültigen Fakten (`is_current == True`) mit demselben normalisierten Paar $(s, p)$:
* **Fall 1 — Zustandsänderung ($o_{\text{prev}} \neq o_{\text{new}}$):** Der alte Fakt wird **nicht gelöscht**. Sein Gültigkeitsfenster wird geschlossen (`is_current = False`, `valid_until_tick = t`, `superseded_by_id = new_id`), und die neue Version wird mit `valid_until_tick = None` und `is_current = True` eingefügt.
* **Fall 2 — Idempotente Bestätigung ($o_{\text{prev}} = o_{\text{new}}$):** Das Tripel wird nicht dupliziert; stattdessen greift **epistemische Verstärkung**: `confidence = min(1.0, confidence + 0.05)` und `event_tick = max(event_tick, t)`.

Auf diesem verknüpften Geschichtsgraphen realisiert jede Abfrage zu einem exakten Zeitpunkt der Vergangenheit [`query_as_of(t_q)`](../../../memory/bi_temporal.py#L107-L122) eine **Semantik halboffener Intervalle**:

$$\mathcal{V}(t_q) = \bigl\{\, f \in \mathcal{F} \;\big|\; f.\text{event\_tick} \le t_q \;\land\; \bigl(f.\text{valid\_until\_tick} = \varnothing \;\lor\; t_q < f.\text{valid\_until\_tick}\bigr) \,\bigr\}$$

Die rechtsseitige Halboffenheit ($t_q < \text{valid\_until\_tick}$) garantiert, dass exakt im Übergangsmoment (z. B. `T-120`, wenn Weizen von `9` auf `15 Münzen` springt) **genau eine gültige Wahrheit** existiert, wodurch mehrdeutige Überlappungen an Zeitgrenzen ausgeschlossen sind.

### 4.2. Epistemische Kopplung mit Theory of Mind (Benchmark `#3`)

Der bitemporale Speicher löst nicht nur historische Fragen (`6/6` Treffer und `3` prüfbare Versionen in `get_evolution_timeline()` in Benchmark `#1`; `4/4` in Kategorie 3 von *LongMemEval*), sondern dient zugleich als **Faktenverifikations-Orakel** für `TheoryOfMind.assess_statement_veracity()`. In Benchmark `#3` ([`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L151-L216)), ausgewertet an 8 frischen Aussagen (4 falsche und 4 konsistente Aussagen zu neu eingespeisten, keiner statischen Heuristik bekannten Fakten), erzielt die Agentin `Elena` **`TP = 4, FP = 0, TN = 4, FN = 0`** (**Precision `1,00`, Recall `1,00`, F1 `1,00`**) und besteht darüber hinaus den **Sally-Anne**-Test für falsche Überzeugungen 2. Ordnung (`Bruno` glaubt, die Truhe befinde sich noch in `tahona_bruno`, wo er sie in `T-10` sah, obwohl sie in `T-20` nach `taberna_el_roble` verlegt wurde).

---

## 5. Hybride 5-Kanal-RRF-Suchmaschine, 3-Stufen-Embedding-Kette und A-MEM

Um die relevantesten Erinnerungen abzurufen, ohne das Token-Budget des LLMs zu sprengen, fusioniert [`retrieve_hybrid_detailed()`](../../../memory/cognitive_cortex.py#L380-L541) **fünf orthogonale Signale** mittels *Reciprocal Rank Fusion* (RRF) [31], moduliert durch eine **semantische Schranke** und verstärkt durch **retrospektive assoziative A-MEM-Ausbreitung** [23]. **Abbildung 3** zeigt die vollständige Pipeline samt dem real bei `Valia` gemessenen Trace.

![Pipeline der Hybriden 5-Kanal-RRF-Suchmaschine und A-MEM](images/art02_fig03_pipeline_rrf_5canales_amem.svg)

*Abbildung 3. Exakte Pipeline von `retrieve_hybrid_detailed()`: fünf parallele Kanäle mit ihren realen Gewichten, semantische Schranke $g(d)$, RRF-Fusion ($k=15$), assoziative A-MEM-Ausbreitung (`+0,14 × Seed`) sowie Tabelle mit dem realen Trace bei Valia zu Tick `T-260`.*

### 5.1. Resiliente 3-Stufen-Embedding-Kette (`memory/embeddings.py`)

Zur konsequenten Umsetzung einer *Local-First*-Philosophie ohne Single Point of Failure wird [`HybridEmbeddingEngine`](../../../memory/embeddings.py#L177-L458) als *Singleton* (`get_shared_embedding_engine()`) von allen 205 Bewohnern geteilt und arbeitet mit **automatischer dreistufiger Degradation**:

1. **Stufe 1 — OpenAI-kompatibler Embedding-Server (`/v1/embeddings`):** verbindet sich über direktes `http.client` mit `127.0.0.1` (z. B. `text-embedding-nomic-embed-text-v1.5`, `timeout = 0,6 s`) samt `30 s`-Abkühlfenster nach negativem Probeaufruf, um im Offline-Modus keinerlei Latenz einzuführen.
2. **Stufe 2 — Neuronaler CPU-Transformer über `fastembed` / ONNX Runtime (Standard):** lädt `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (**384 Dimensionen**, native Unterstützung für Spanisch und mehrsprachige Paraphrasen) aus dem persistenten lokalen Cache `data/models_cache/` (`local_files_only=True` nach dem Download), mit sekundärem Fallback auf `sentence_transformers`.
3. **Stufe 3 — Deterministische dichte NumPy-Projektion (`256d`, null ML-Abhängigkeiten):** falls kein neuronales Modell installiert ist, konstruiert das System einen L2-normalisierten Vektor mittels *Signed Feature Hashing* über `blake2b` (8 Bytes: 4 Bytes Index modulo `256` und Vorzeichenbit `digest[4] & 1`), das vier gewichtete Merkmalsklassen kombiniert:
   * Normalisierte Wörter (`w = 1,5`) und morphologische Wortstämme (*stemmed*, `w = 2,2`).
   * **11 konzeptuelle spanische Synonymgruppen** (`SEMANTIC_SYNONYM_GROUPS`: Essen, Getränk, Geld, Betrug, Wache, Kraut, Brot, Steinbruch, Wetter, Autonomie, Geheimnis), die `__concept_XX__`-Tags injizieren (`w = 2,6` beim Rohwort, `w = 2,2` beim Wortstamm).
   * **Zeichen-N-Gramme der Länge 3 und 4** über von Begrenzern `^...$` umgebene Wortstämme (`w = 0,75`) für morphologische Fehlertoleranz und Tippfehler.

Sämtliche Projektionen werden zudem in einem begrenzten Dictionary gecacht (`MAX_EMBEDDING_CACHE_SIZE = 4096` mit `12,5 %` FIFO-Verdrängung bei Sättigung), wodurch Speicherlecks in Mehrjahressimulationen ausgeschlossen sind.

### 5.2. Gecachtes Spanisches NLP, Okapi BM25 und Spreading Activation

* **Kanal 2 — Spanisches Okapi BM25 (`BM25Scorer`, $k_1 = 1{,}5$, $b = 0{,}75$) [32]:** Die spanische Vorverarbeitung verkettet drei mit `@lru_cache` dekorierte reine Funktionen: `normalize_spanish()` (Unicode-`NFKD`-Zerlegung ohne Diakritika, `maxsize=16384`), `stem_spanish_token()` (38 spanische Flexions- und Derivationssuffixe unter Wahrung eines Mindeststamms von 3 Buchstaben, `maxsize=16384`) und `tokenize_spanish_tuple()` (Filterung von 94 *Stopwords*, `maxsize=8192`). Jede Erinnerung speichert ihre Tokens in `cortex._bm25_tokens_cache[item.id]`, und `score_pretokenized()` berechnet die Dokumentfrequenz ($\mathrm{DF}$) **ausschließlich für die in der Anfrage enthaltenen Terme**, wodurch quadratische Komplexität über mehrmonatige Korpora vermieden wird:

$$\mathrm{BM25}(q, d) = \sum_{t \in q} \ln\!\left(\frac{N - \mathrm{df}(t) + 0{,}5}{\mathrm{df}(t) + 0{,}5} + 1\right) \cdot \frac{\mathrm{tf}(t, d) \cdot (k_1 + 1)}{\mathrm{tf}(t, d) + k_1 \cdot \left(1 - b + b \cdot \frac{|d|}{\mathrm{avgdl}}\right)}$$

* **Kanal 3 — Spreading Activation auf dem Entitätengraphen [18, 33]:** Die in der Anfrage vorkommenden Entitäten fungieren als Seeds mit Initialaktivierung $a_0 = 1{,}0$. Über eine Breitensuche (`spreading_activation`, [`cognitive_cortex.py`](../../../memory/cognitive_cortex.py#L339-L368)) mit bis zu `max_hops = 2` bidirektionalen Sprüngen auf `cortex.relations` (gedeckelt auf `250` Kanten unter Beibehaltung der höchsten Gewichte und Aktualität) breitet sich die Aktivierung gemäß $a(v) = \max\bigl(a(v),\, a(u) \cdot w_{uv} \cdot 0{,}6\bigr)$ aus, solange die Schwelle `0,15` überschritten bleibt. Jede Erinnerung erhält die maximale Aktivierung unter ihren `associated_entities`.

### 5.3. Exakte Formulierung von 5-Kanal-RRF, Semantischer Schranke $g(d)$ und A-MEM

Die Kanäle 4 und 5 liefern zeitlichen und affektiven Kontext:
* **Kanal 4 (Ebbinghaus-Aktualität):** $s_R(d) = \exp\bigl(-0{,}0008 \cdot \max(0, t - t_d)\bigr)$, was exakt einer Halbwertszeit von $t_{1/2} = \frac{\ln 2}{0{,}0008} \approx 866{,}4\text{ Ticks} \approx \mathbf{9{,}02\text{ simulierten Tagen}}$ entspricht.
* **Kanal 5 (Salienz und PAD-Kongruenz):** $s_S(d) = 0{,}45 \cdot \mathrm{imp}(d) + 0{,}35 \cdot \mathrm{conf}(d) + 0{,}20 \cdot \left(1 - \frac{|v_{\text{cur}} - v_d|}{2}\right)$.

Da die fünf Kanäle heterogene Skalen erzeugen (Kosinus in $[0, 1]$, unbeschränktes BM25, Aktivierung in $[0, 1]$), werden die Ordnungsränge $\mathrm{rank}_c(d) \in \{1, \dots, N\}$ per **gewichteter RRF** mit Konstante $k = \min(\mathrm{rrf\_k}, 25) = 15$ und Gewichten $(w_V, w_B, w_G, w_R, w_S) = (2{,}20,\; 1{,}40,\; 1{,}15,\; 0{,}28,\; 0{,}38)$ kombiniert:

$$\mathrm{RRF}_0(d) = \sum_{c \in \{V, B, G\}} \frac{w_c \cdot \mathbb{I}[s_c(d) > \tau_c]}{15 + \mathrm{rank}_c(d)} + 0{,}16 \cdot s_V(d) + \sum_{c \in \{R, S\}} \frac{w_c \cdot g(d)}{15 + \mathrm{rank}_c(d)}$$

mit Schwellenwerten $\tau_V = 0{,}04$, $\tau_B = 0{,}0$, $\tau_G = 0{,}0$ sowie der **semantischen Schranke** $g(d)$:

$$g(d) = \begin{cases} 1{,}00 & \text{falls } s_V(d) \ge 0{,}22 \;\lor\; s_B(d) > 0 \;\lor\; s_G(d) > 0 \\ 0{,}25 & \text{andernfalls (75-\%-Dämpfung aktueller Distraktoren)} \end{cases}$$

**A-MEM-Mechanismus (*Agentic Memory* / Zettelkasten) [23, 24]:**
1. *Beim Schreiben (`_link_memory_amem`):* Wird eine eingebettete Erinnerung gespeichert, berechnet ein vektorisiertes NumPy-Skalarprodukt (`mat @ new_vec`) die Ähnlichkeit zu den letzten 36 bereits eingebetteten aktiven Erinnerungen (ohne kaskadierende ONNX-Inferenzen auszulösen). Gilt $s_{\text{link}} = \cos(\mathbf{e}_{\text{new}}, \mathbf{e}_{\text{old}}) + 0{,}12 \cdot \min(2, |E_{\text{new}} \cap E_{\text{old}}|) \ge 0{,}42$, werden bidirektionale Verknüpfungen in `linked_memory_ids` angelegt (bis zu 2 neue, maximal 6 pro Knoten) und die `amem_context_tags` der älteren Erinnerung retrospektiv angereichert.
2. *Beim Lesen (`retrieve_hybrid_detailed`):* Die **3 am höchsten bewerteten Seeds** mit $\mathrm{RRF}_0(s) > 0{,}04$ propagieren eine assoziative Verstärkung an ihre verknüpften Nachbarn:

$$\mathrm{RRF}(d') \leftarrow \mathrm{RRF}(d') + 0{,}14 \cdot \mathrm{RRF}_0(s) \quad \forall d' \in \text{linked\_memory\_ids}(s)$$

Im realen Trace von **Abbildung 3** auf die Anfrage *„Welche Beziehung hat Kaelen zur Truhe im Dokumentendepot?“* (im spanischen Original: *„qué relación tiene Kaelen con el cofre del depósito de documentos“*) bei `T-260` platziert die Engine exakt auf `#1` (`mem_val_eve_0007`, `T-30`, `RRF = 0,4882`, `cos = 0,614`, `BM25 = 3,05`, `Graph = 1,00`) und `#2` (`mem_val_eve_0008`, `T-150`, `RRF = 0,4649`, `cos = 0,539`, `BM25 = 6,37`, `Graph = 1,00`) jene beiden 120 Ticks auseinanderliegenden und per A-MEM mit `amem_context_tags = [archivo, bronce, kaelen]` verknüpften Episoden — mit mehr als dem **Doppelten des Scores** gegenüber dem ersten bloß tangentialen Kandidaten (`#3`, `RRF = 0,2017`). Abschließend kompiliert [`assemble_context_briefing()`](../../../memory/cognitive_cortex.py#L559-L595) Core Memory + 4 gültige bitemporale Fakten + Top-4-RRF-Erinnerungen zu einem kompakten Briefing (`2.983` Zeichen / `~745,8` Tokens in diesem angereicherten Trace; im Mittel `~564,9` Tokens im 91-Tage-Szenario).

---

## 6. Vollständiger Lebenszyklus: 4-Schichten-Aufnahme, Cognitive Seeding und Synaptischer Schlaf (*Dreaming*)

Ein lebendiger Kortex speichert nicht bloß Ereignisse: Er **verarbeitet literarisches Wissen**, erlaubt **kontrollierte Laborinjektionen** und **organisiert sich jede Nacht neu, während der Agent schläft**. **Abbildung 5** zeigt den realen semantischen Graphen und die nächtliche Konsolidierung, wie sie an `Valia` gemessen wurden.

![Realer Live-Trace bei Valia: Relationaler Graph, A-MEM und Dreaming-Konsolidierung](images/art02_fig05_traza_grafo_amem_dreaming.svg)

*Abbildung 5. (A) Realer Graph aus 8 typisierten Beziehungen bei Valia plus retrospektive assoziative A-MEM-Brücke (`+120` Ticks) zwischen `mem_val_eve_0007` und `mem_val_eve_0008`. (B) Reale Ausführung der 5 Phasen von `SleepTimeDreamingEngine` in `T-288` sowie Ergebnisse aus Benchmark `#5` (affektive Erholung nach 30 Stresszyklen bei vollständigem Erhalt von `<persona>`).*

### 6.1. Dokumentenaufnahme in 4 Schichten (`KnowledgeIngestionEngine`)

Wird einem NPC mittels [`KnowledgeIngestionEngine.ingest_book_or_document()`](../../../memory/knowledge_ingestion.py#L49-L162) ein Buch oder Traktat überreicht, projiziert das System den unstrukturierten Text simultan auf **vier kognitive Schichten** — und vereint dabei die ausführbare prozedurale Bibliothek von *Voyager* [2] und die deterministische lokale Ausführung aus *GARP* [3] mit dem Archivgedächtnis von *Letta* [6] sowie der regierten Fertigkeitsversionierung von *SuperLocalMemory 4.0* [4] (mittels JSON-Extraktion via LLM im Online-Betrieb oder deterministischer Multi-Domänen-Extraktion für Kochen, Bäckerei, Schmiedekunst, Alchemie, Botanik, Zimmerei und Recht im Offline-Betrieb):

```mermaid
flowchart LR
    DOC["Rohtraktat / Buch\n(z. B. Compendio Culinario del Valle)"] --> EXT["Duale Extraktion\n(LLM-JSON oder Multi-Domänen-Regeln)"]
    EXT --> L1["Schicht 1 · Semantisch & Bitemporal\nFACT-Tripel + typisierte Kanten\n(REQUIRES, PROVIDES, PAIRS_WELL_WITH)"]
    EXT --> L2["Schicht 2 · Prozedural (Voyager)\nExecutableSkill in SkillLibrary\n(Werkzeuge, Zutaten, Schritte, Meisterschaft=0,30)"]
    EXT --> L3["Schicht 3 · Archivarisch (Tier 2)\narchival_documents[doc_id] +\ngeschützter BACKGROUND-Eintrag"]
    EXT --> L4["Schicht 4 · Core Memory (Letta)\nAutomatische Aktualisierung von\n<skills> oder <persona> im Kontext"]
```

Ein praktisch bedeutsames Engineering-Detail in `_extract_procedural_skills()` ([`knowledge_ingestion.py`](../../../memory/knowledge_ingestion.py#L375-L380)) ist der **Schutz vor Material-Fehlalarmen**: In Kochrezepten, die einen *„eisernen Kessel“* (`"caldero de hierro"`) oder eine *„eiserne Pfanne“* (`"sartén de hierro"`) erwähnen, trennt der Parser Werkzeuge (`TOOL_LEXICON`) strikt von Zutaten (`MATERIAL_LEXICON`) und verlangt ausdrücklich die Nennung von *„Eisenbarren“* (`"lingote de hierro"`) oder *„Eisenerz“* (`"mena de hierro"`), bevor metallisches Erz als Kochzutat gefordert wird. In unserem realen Trace mit dem *Compendio Culinario del Valle* von Maese Gaston extrahierte Valia `2` ontologische Fakten, `3` semantische Kanten (`RELATES_TO`, `PAIRS_WELL_WITH`, `REQUIRES`) sowie `1` ausführbare Fertigkeit (`Estofado de Ciervo al Enebro` / Hirschragout mit Wacholder, `4` Schritte, Startmeisterschaft `0,30`), archivierte `doc_coc_2262` und aktualisierte ihr Core Memory.

### 6.2. Kontrollierte Kognitive Beschleunigung (`CognitiveSeedingEngine`)

Um im Labor zu untersuchen, wie sich das Verhalten eines NPCs nach Jahrzehnten gelebter Erfahrung wandelt, ohne Tausende Vortage simulieren zu müssen, stellt [`CognitiveSeedingEngine`](../../../memory/cognitive_seeding.py#L42-L1212) **10 reproduzierbare Presets** bereit: **5 allgemeine experimentelle Archetypen** (`traumatized_merchant`, `awakened_existential`, `court_diplomat_secrets`, `master_artisan_polymath`, `veteran_sentinel`) sowie **5 kanonische Raum-Biografieprofile** für [El Salón de las Rosas (`casa_meretrices`)](salon_de_las_rosas/README.md) (`salon_madame_margot`, `salon_rosalia_naipes`, `salon_celina_galanteria`, `salon_viviana_laud`, `salon_mirabel_confidencias`), die koordiniert alle 8 Schichten des Charakters einspeisen (Ereignisse, Dialoge, Reflexionen, bitemporale Fakten, *Voyager*-Fertigkeiten, Core-Memory-Patches, Graphkanten, PAD-Grundverschiebung und `SocialBondsEngine`-Bindungen).

### 6.3. Nächtliche Synaptische Konsolidierung (`SleepTimeDreamingEngine`)

Inspiriert von *Sleep-Time Compute / Dreaming* in *Letta* [7], *Supermemory* [13] und dem *Summarize-and-Forget*-Mechanismus aus *Lyfe Agents* [21] führt [`SleepTimeDreamingEngine.execute_sleep_dreaming_cycle()`](../../../memory/dreaming.py#L36-L304) jede Nacht fünf Phasen aus, um **RAM, SQLite und Abrufqualität über simulierte Jahre hinweg strikt in `O(1)` begrenzt** zu halten:

1. **Phase 1 — Ebbinghaus-Pruning mit 3 Schwellen, Deduplizierung und physiologischen Obergrenzen:**
   * Einträge mit `protected_landmark` sowie die Modalitäten `BACKGROUND`, `FACT` und `SKILL` bleiben geschützt.
   * Sofort deaktiviert werden triviale Ereignisse/Dialoge (`importance < 0,30`), Routinen älter als 2 Tage (`> 192 Ticks`) mit Wichtigkeit `< 0,68` sowie moderate Episoden älter als 7 Tage (`> 672 Ticks`) mit Wichtigkeit `< 0,75`.
   * `_dedup_fingerprint()` entfernt Zeitmarken `(T-XXXX)`, um über Tage hinweg wiederholte Routinen zu deduplizieren, wobei stets die jüngste Instanz erhalten bleibt.
   * Harte Obergrenzen: **`MAX_ACTIVE_EPISODIC = 110`** (unter Beibehaltung der höchsten Stärke $\mathrm{imp} \cdot \exp(-\Delta t / 288)$), **`MAX_ACTIVE_REFLECTIONS = 14`** und **`MAX_INACTIVE_ARCHIVE = 120`** (wobei überschüssige inaktive Einträge samt ihrem Eintrag in `_bm25_tokens_cache` gelöscht und verwaiste Verweise aus `linked_memory_ids` aktiver Knoten bereinigt werden).
2. **Phase 2 — Induktive Reflexionssynthese:** gruppiert bis zu 5 jüngste Erfahrungen mit `importance ≥ 0,60` und erzeugt eine neue `REFLECTION` im Sinne nicht-parametrischen Erfahrungslernens (*ExpeL* [25] und *Reflexion* [34]) — online über das lokale LLM mit `task_type="dreaming"`, offline über eine entitäten- und valenzverankerte (*grounded*) thematische Synthese.
3. **Phase 3 — Hygienische Pflege des Core Memory:** ersetzt ausschließlich die vorherige Zeile `- Consolidación T-...` in `<human>` (was unbegrenzte Akkumulation über Wochen verhindert) und aktualisiert `<scratchpad>` mit der Nachtsynthese (≤ 240 Zeichen).
4. **Phase 3.5 — Realistisches synaptisches Fertigkeitstraining (Anti-Inflation):** im Gegensatz zu naiven Systemen, die Fertigkeiten jede Nacht passiv steigern, werden nur frisch erlernte (`+0,05`, einmalig) oder seit dem letzten Schlaf tatsächlich geübte Fertigkeiten (`+0,08`) konsolidiert, verfolgt über `_last_consolidated_practices`.
5. **Phasen 4 und 5 — Bitemporaler Abgleich sowie homöostatische/PAD-Wiederherstellung:** stellt Energie auf `1,0` wieder her, setzt `surprise_charge` auf `0,0`, senkt Neugier um `0,20` und dämpft den Affekt zurück Richtung Grundlinie (`pleasure = 0,75·aktuell + 0,25·basal`, `arousal = basal`). In **Benchmark `#5`** (`30` Zyklen adversarieller Reize auf `Bruno`) sinkt die Stressdrift von **`2,0180` auf `1,8095` (`−10,3 %`)**, während der Block `<persona>` vollständig unversehrt bleibt (`core_persona_preserved = True`).

---

## 7. Experimentelle Evaluation, Multi-Seed-Ablationsstudie und Fehleranalyse

Sämtliche nachfolgenden Metriken wurden direkt auf dem eingefrorenen Code von Aethelgard v40 mit dem neuronalen CPU-Backend **`fastembed_onnx (paraphrase-multilingual-MiniLM-L12-v2, 384d)`** und ohne externe Cloud-Aufrufe erhoben. **Abbildung 4** bündelt die drei empirischen Achsen: Multi-Seed-Ablation, externe *LongMemEval/LoCoMo*-Evaluation und reales Latenz-Profiling.

![Multi-Seed-Ablationsstudie, LongMemEval/LoCoMo 20Q und CPU-Latenz-Profiling](images/art02_fig04_ablacion_longmemeval_latencias.svg)

*Abbildung 4. (A) Ablationsstudie über 5 Seeds (`42, 101, 2026, 777, 1337`) mit Fehlerbalken $\pm \sigma$. (B) Genauigkeit nach Kategorie in der Evaluation nach LongMemEval/LoCoMo (20Q: `19/20 = 95,0 %`) und Vergleich in Benchmark `#2`. (C) Reales CPU-Latenz-Profiling auf logarithmischer Skala zum Nachweis der Gewinne durch ONNX-Batching (`4,2×`) und spanisches `@lru_cache` (`276,6×`).*

### 7.1. Multi-Seed-Ablationsstudie (*Ceteris Paribus*)

Mittels [`ExternalEvalAndAblationSuite.run_ablation_study()`](../../../experiments/ablation_and_external_eval.py#L248-L411) evaluieren wir **5 Architekturvarianten** auf demselben Korpus aus 7 Zieldokumenten, 14 je Seed randomisierten Distraktoren, 3 bitemporalen Fenstern und 7 paraphrasierten Abfragen mit geringer lexikalischer Überlappung anhand der zusammengesetzten Metrik $\mathrm{Composite} = 0{,}50\cdot\mathrm{MRR} + 0{,}20\cdot\mathrm{Recall@3} + 0{,}30\cdot\mathrm{TemporalAcc}$. Wir berichten sowohl die **3 kanonischen Seeds** der `pytest`-Suite (`42, 101, 2026`) als auch die **Erweiterung auf 5 Seeds** (`42, 101, 2026, 777, 1337`):

| Evaluierte Variante | MRR (5 Seeds) | Recall@3 (5 Seeds) | Temp. Gen. | Composite (5 Seeds) | Composite (3 Seeds `pytest`) | Verlust ggü. Full (5 Seeds) |
|---|---:|---:|---:|---:|---:|---:|
| **`Full_VanguardCortex`** *(vollständig)* | **`0,8305 ± 0,0177`** | **`94,29 %`** | **`100,0 %`** | **`0,9038 ± 0,0235`** | `0,8913 ± 0,0220` | — *(Referenz)* |
| `Ablation_No_Graph_AMEM` *(ohne Graph/A-MEM)* | `0,8281 ± 0,0180` | `91,43 %` | `100,0 %` | `0,8969 ± 0,0239` | `0,8798 ± 0,0021` | `−0,0069` *(−2,86 Pp R@3)* |
| `Ablation_No_BiTemporal` *(flaches Überschreiben)* | `0,8305 ± 0,0177` | `94,29 %` | **`33,33 %`** | **`0,7038 ± 0,0235`** | `0,6913 ± 0,0220` | **`−0,2000`** *(−66,7 Pp Temp)* |
| `Ablation_No_Neural_Vector` *(ohne ONNX-Vektor)* | **`0,4148 ± 0,0226`** | **`45,71 %`** | `100,0 %` | **`0,5988 ± 0,0218`** | `0,5865 ± 0,0091` | **`−0,3050`** *(−0,4157 MRR)* |
| `Baseline_Lexical_Exact` *(Überlappung Tag 0)* | **`0,0714 ± 0,0000`** | **`14,29 %`** | **`33,33 %`** | **`0,1643 ± 0,0000`** | `0,1643 ± 0,0000` | **`−0,7395`** *(Totalkollaps)* |

Die kausale Aussage der Tabelle ist eindeutig:
* Das Abschalten des **neuronalen ONNX-384d-Vektorkanals** halbiert den MRR (`0,8305 → 0,4148`, Verlust **`−0,4157`**) und drückt Recall@3 von `94,29 %` auf `45,71 %` — ein klarer Beleg, dass BM25 und Graph allein bei spanischen Paraphrasen nicht ausreichen.
* Das Abschalten der **bitemporalen Schicht** zerstört historische Abfragen vollständig (`100,0 % → 33,33 %`, da nur die jeweils jüngste Fassung überlebt).
* Das Abschalten von **Entitätengraph und A-MEM** beeinträchtigt gezielt den `Recall@3` (`94,29 % → 91,43 %` über 5 Seeds und `90,48 % → 85,71 %` über 3 Seeds) bei der Multi-Hop-Brückenfrage (*„Welche Beziehung hat das alte Archiv zu Kaelens versiegelter Kiste?“*).

Ergänzend vergleicht **Benchmark `#2`** ([`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L61-L148)) die 5-Kanal-RRF-Suche mit dem klassischen Jaccard-basierten affektiven Abruf (`affective_retrieve` in [`memory/retrieval.py`](../../../memory/retrieval.py)) anhand von 6 paraphrasierten Anfragen: RRF erreicht **MRR `0,9167`** und **Recall@3 `100,0 %` (`6/6`, fünfmal Platz `#1`, einmal Platz `#2`)**, gegenüber **MRR `0,4222`** und **Recall@3 `50,0 %` (`3/6`, zwei außerhalb der Top-5)** in der lexikalischen *Baseline* (`+0,4945` Gewinn beim MRR).

### 7.2. Adaptierte Externe Evaluation *LongMemEval / LoCoMo* (20Q)

In Anlehnung an die fünf Langzeitgedächtnis-Dimensionen aus *LongMemEval* [28], die Multi-Session-Struktur mit Distraktoren aus *LoCoMo* [29] sowie die methodischen Empfehlungen zur Evaluation agentischen Gedächtnisses von *Letta Research* [19] führt [`run_longmemeval_locomo_eval(seed=42)`](../../../experiments/ablation_and_external_eval.py#L52-L242) drei durch 18 Distraktoren und **5 vollständige Schlafzyklen** getrennte Sitzungen aus (`cur_tick = 1150`):

| Evaluierte Kategorie | Bestandene Tests | Genauigkeit | Verifizierter Kognitiver Mechanismus |
|---|---:|---:|---|
| 1. *Single-Session Recall* (Paraphrasen nach 5 Schlafzyklen) | `3 / 4` | `75,0 %` | 5-Kanal-RRF + Überleben von Meilensteinen (`imp ≥ 0,76`) |
| 2. *Multi-Session Synthesis* (A-MEM-Brücken + 2-Hop-Graph) | `4 / 4` | **`100,0 %`** | A-MEM-Links (`Δt ≥ 100` Ticks) + `spreading_activation` |
| 3. *Temporal Knowledge Update* (3 Preise + gesperrte Brücke) | `4 / 4` | **`100,0 %`** | `BiTemporalMemoryStore.query_as_of(50 / 300 / 400 / 900)` |
| 4. *Preference & Social Reputation* (Dankbarkeit und Betrug) | `4 / 4` | **`100,0 %`** | Persistentes `<human>` + Rabatte (`0,80×`) und Handelssperre |
| 5. *Abstention & False-Premise Resistance* (ToM) | `4 / 4` | **`100,0 %`** | Täuschungserkennung (`99 MP`) + Enthaltung bei unbekannten Themen (`cos < 0,45`) |
| **Gesamtergebnis (*LongMemEval/LoCoMo 20Q*)** | **`19 / 20`** | **`95,0 %`** | **PASS** *(Akzeptanzschwelle: ≥ 90 %)* |

### 7.3. Reales Latenz-Profiling auf Consumer-CPU

Um zu verifizieren, dass der Kortex auf gewöhnlicher Consumer-Hardware ohne dedizierte GPU echtzeitfähig bleibt, haben wir jede Primitive in [`memory/embeddings.py`](../../../memory/embeddings.py) direkt an 32 realistischen spanischen Dokumenten gemessen:

| Gemessene Operation (`paraphrase-multilingual-MiniLM-L12-v2`) | Mittlere Latenz pro Eintrag | Relativer Faktor | Architektonische Implikation |
|---|---:|---:|---|
| ONNX 384d einzeln (ohne Cache) | `126,81 ms` | `1,0×` *(Basis)* | Untragbar bei Aufruf für jedes Mikroereignis von 205 NPCs |
| **ONNX 384d Batch `embed_batch(32)`** (`lazy_embed=True`) | **`30,17 ms`** | **`4,2×` schneller** | Amortisiert ONNX-Kosten bedarfsweise erst bei RRF-Abfrage |
| Dichte NumPy-Fallback-Projektion `256d` (`blake2b`) | `1,99 ms` | `63,7×` schneller | Sofortige Antwort in Umgebungen ohne `fastembed` |
| Spanische Tokenisierung + *Stemming* kalt | `0,151 ms` | `839×` schneller | `4,835 ms` für 32 neue Texte |
| **RAM-Embedding-Cache (`_cache`-Treffer)** | **`2,54 µs`** | **`~50.000×` schneller** | Wiederholte Lesevorgänge praktisch kostenlos |
| **Spanische Tokenisierung + *Stemming* `@lru_cache` (warm)** | **`0,55 µs`** | **`276,6×` ggü. kalt** | Beseitigt den BM25-Engpass über mehrmonatige Horizonte |

### 7.4. Kritische Fehleranalyse und Bekannte Grenzen

Ein redlicher wissenschaftlicher Bericht muss seine Fehler ebenso präzise sezieren wie seine Erfolge. Bei der Inspektion des **einzigen Fehlers** (`19/20`) in *LongMemEval 20Q* zeigte sich, dass dieser bei der extremen Paraphrasenanfrage *„Gefahr von Dieben auf dem Weg zur Steingewinnung“* (Original: *„peligro de ladrones en el camino de extracción de piedra“*) auftrat, die nach der Erinnerung `T-18` über *„Wegelagerer auf dem Steinbruchpfad“* (Original: *„salteadores en el sendero de la cantera“*) suchte:
1. **Null lexikalische Überlappung (`BM25 = 0,0` in den gesamten Top-5):** Die Begriffe *„ladrones“* (Diebe) und *„extracción de piedra“* (Steingewinnung) teilen keinerlei morphologischen Wortstamm mit *„salteadores“* (Wegelagerer) oder *„cantera“* (Steinbruch), sodass der Abruf zu 100 % auf dem dichten Encoder `paraphrase-multilingual-MiniLM-L12-v2` (118M Parameter) ruhte.
2. **Knapp außerhalb der `top_k=3`-Grenze:** Die per A-MEM verknüpfte Brückenerinnerung (`T-230`: *„Die Nachtpatrouille verstärkte den Posten am Steinbruch nach Vareks Hinweisen auf Überfälle“*) erschien auf **Rang `#4`** (`RRF = 0,2047`, `cos = 0,3045`), nur hauchdünn verdrängt durch die jüngeren Archiv-/Truhenerinnerungen (`#1–#3`, `cos = 0,375–0,424`).
3. **Offene Verbesserungswege ohne Bruch der lokalen Latenz:** (a) eine optionale *Re-Ranking*-Stufe mit einem leichten mehrsprachigen *Cross-Encoder* ausschließlich über die Top-8-Kandidaten von RRF (~15–25 ms auf CPU); (b) Erweiterung der semantischen Domänengruppen bzw. des Entitäten-Synonymwörterbuchs (`cantera ↔ extracción de piedra`, `salteadores ↔ ladrones`) in `spreading_activation()`; sowie (c) Evaluation INT8-quantisierter ONNX-Modelle (`bge-m3` / `multilingual-e5-small`), um die Batch-Latenz unter `15 ms/Eintrag` zu drücken.

---

## 8. Fazit und Übergang zu Artikel 03

Die Gedächtnisentkopplung in `VanguardCognitiveCortex` belegt, dass autonome Agenten auf regulärer Consumer-Hardware mit **biografischer Kontinuität, temporalem `as_of`-Schlussfolgern, kontrollierter Selbsteditierung im Kontext, ausführbarem Dokumentenlernen und begrenzter Nachtkonsolidierung** ausgestattet werden können — mit **95,0 % in *LongMemEval/LoCoMo*** und einem Zugewinn von **`+0,7395`** im Composite-Score gegenüber dem traditionellen lexikalischen Ansatz.

Ein schneller und präziser Kortex wirft jedoch unmittelbar die nächste architektonische Kernfrage auf: **Wann muss ein NPC tatsächlich das LLM zum Nachdenken oder Sprechen aufrufen, und wann sollte er den Spielzug lokal in unter 1 Millisekunde bei 0 Tokens entscheiden?** Im folgenden **Artikel 03** analysieren wir im Detail [`FastDecisionGate`](../../../core/decision_gating.py), die kausale Grenze zwischen System 1 und System 2 sowie das Design des **Lokalen Dual-LLM-Routers** (`google/gemma-4-e2b` + `lfm3-1.7b`) mit Anti-*Thrashing*-Erkennung und *Lock-Free*-HTTP-E/A.

---

## 9. Literaturverzeichnis

Die Referenzen `[1]` bis `[30]` sowie `[34]` sind im Dokumentenkompendium des Projekts katalogisiert und abgeglichen ([`fuentes_memoria_npc.txt`](../../../fuentes_memoria_npc.txt)); die Referenzen `[31]` bis `[33]` verweisen auf die grundlegenden Algorithmenarbeiten zu RRF, Okapi BM25 und *Spreading Activation*:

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
