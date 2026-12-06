# Artículo 02 — Córtex de Memoria 6-Modal, Almacén Bi-Temporal, Core Memory Auto-Editable y Recuperación Híbrida RRF 5-Canales

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Índice de la Serie](README.md) · ◀️ [Artículo 01: Introducción](01_introduccion_arquitectura_cognitiva_desacoplada.md) · ▶️ [Artículo 03: FastDecisionGate y Enrutador Dual LLM](03_fast_decision_gating_sistema12_enrutador_dual_llm.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](en/02_cortex_6modal_bitemporal_core_memory_rrf.md) · [🇫🇷 Français](fr/02_cortex_6modal_bitemporal_core_memory_rrf.md) · [🇩🇪 Deutsch](de/02_cortex_6modal_bitemporal_core_memory_rrf.md)
>
> **Serie:** NPC Cognitive Lab — Documentación Científica Integral (Artículo 02 de 06)  
> **Módulos auditados:** [`memory/cognitive_cortex.py`](../../memory/cognitive_cortex.py), [`memory/bi_temporal.py`](../../memory/bi_temporal.py), [`memory/core_memory.py`](../../memory/core_memory.py), [`memory/memory_tools.py`](../../memory/memory_tools.py), [`memory/embeddings.py`](../../memory/embeddings.py), [`memory/skill_library.py`](../../memory/skill_library.py), [`memory/knowledge_ingestion.py`](../../memory/knowledge_ingestion.py), [`memory/dreaming.py`](../../memory/dreaming.py), [`memory/cognitive_seeding.py`](../../memory/cognitive_seeding.py), [`memory/persistence.py`](../../memory/persistence.py)  
> **Evaluación empírica:** `19/20` (**95,0 %**) en *LongMemEval/LoCoMo 20Q* · `0,9038 ± 0,0235` en estudio de ablación multi-semilla (5 semillas) · Benchmarks `#1`, `#2`, `#3` y `#5` **PASS**

![Portada editorial del Córtex Cognitivo 6-Modal y Grafo Bi-Temporal de Aethelgard v40](images/art02_portada_cortex_6modal.png)

---

## Resumen (*Abstract*)

La mayoría de las implementaciones tempranas de memoria para agentes impulsados por Modelos de Lenguaje de Gran Escala (LLMs) se reducen a una base de datos vectorial plana con *Retrieval-Augmented Generation* (RAG) estático. Aunque útil para búsqueda documental pasiva, este enfoque falla sistemáticamente en mundos vivos persistentes: sobrescribe o mezcla hechos obsoletos con verdades actuales, confunde rumores de terceros con vivencias directas, carece de enlaces asociativos entre episodios distantes en el tiempo y deja crecer sin límite el ruido rutinario en memoria.

Este segundo artículo disecciona en profundidad el subsistema de memoria de **NPC Cognitive Lab (Aethelgard v40)**, articulado en torno a [`VanguardCognitiveCortex`](../../memory/cognitive_cortex.py). Detallamos: (1) su jerarquía en tres planos que combina **Core Memory auto-editable** en contexto (patrón *Letta/MemGPT* con 5 herramientas `<memory_ops>` y respaldo determinista de 0 tokens), un **almacén cognitivo unificado de 6 modalidades** (`BACKGROUND`, `FACT`, `EVENT`, `DIALOGUE`, `REFLECTION`, `SKILL`) más memoria archivística Tier 2 y persistencia transaccional **SQLite WAL**; (2) el almacén **bi-temporal** [`BiTemporalMemoryStore`](../../memory/bi_temporal.py) con supersesión no destructiva, refuerzo epistémico idempotente y consultas exactas `query_as_of(tick)` sobre intervalos semi-abiertos; (3) el motor de recuperación híbrida **RRF de 5 canales** (embeddings neuronales **ONNX CPU 384d** con degradación resiliente en 3 niveles, **Okapi BM25** en español con `@lru_cache`, **Spreading Activation** multi-salto en grafo de entidades, decaimiento exponencial Ebbinghaus y saliencia afectiva PAD), protegido por una **compuerta semántica** $g(d) \in \{0{,}25, 1{,}00\}$ y amplificado por enlaces asociativos retrospectivos **A-MEM**; y (4) el ciclo de vida completo de **ingestión documental en 4 capas**, **Cognitive Seeding** y **consolidación nocturna (*Dreaming*)** con techos fisiológicos acotados.

Los experimentos reproducibles ejecutados sobre el código actual confirman una precisión global del **95,0 % (`19/20`)** en nuestra suite adaptada *LongMemEval/LoCoMo*, un puntaje compuesto de **`0,9038 ± 0,0235`** en el estudio de ablación de 5 semillas (frente a **`0,1643`** del *baseline* léxico exacto, ganancia neta **`+0,7395`**), contribuciones marginales aisladas de **`+0,4157` en MRR** por el canal vectorial ONNX 384d y **`+0,6667` en exactitud temporal** por la capa bi-temporal, **MRR `0,9167` vs. `0,4222`** en el Benchmark `#2`, **F1 `1,00`** en contradicción epistémica y falsa creencia *Sally-Anne* (Benchmark `#3`), y aceleraciones medidas de **`4,2×`** mediante *lazy batch embedding* ONNX (`126,81 → 30,17 ms/ítem`) y **`276,6×`** mediante caché LRU en tokenización española. Concluimos con un análisis transparente del único fallo observado en *LongMemEval* y los compromisos reales de latencia en CPU doméstica.

**Palabras clave:** *Córtex Cognitivo 6-Modal, Memoria Bi-Temporal, Core Memory (Letta/MemGPT), Reciprocal Rank Fusion (RRF), Okapi BM25 Español, Spreading Activation, A-MEM, Dreaming, Estudio de Ablación, LongMemEval.*

---

## 1. Introducción: Por Qué el RAG Plano No Es Memoria Agéntica

Una confusión frecuente en ingeniería de agentes consiste en equiparar la **memoria cognitiva persistente** con un índice RAG (*Retrieval-Augmented Generation*) convencional [11, 16]. En un sistema RAG estático se trocea texto en *chunks*, se proyecta cada fragmento a un vector denso y se recuperan los $K$ vecinos más cercanos por similitud coseno. Como subrayan las revisiones de *MemoryLake* [16, 17], *CoALA* [22], *Letta* [6, 8], *Zep/Graphiti* [11, 26], *Mem0* [10, 27] y *SuperLocalMemory 4.0* [4], un agente autónomo que habita un mundo vivo durante meses se enfrenta a cinco fenómenos que rompen el RAG plano:

1. **Mutabilidad temporal de los hechos:** el saco de trigo vale `9 monedas` en el tick `T-10`, sube a `15 monedas` tras una tormenta en `T-120` y se estabiliza en `12 monedas` en `T-240`. Un índice vectorial plano devuelve los tres fragmentos a la vez como vecinos casi idénticos, provocando contradicciones en el LLM; una tabla clave-valor con sobrescritura destructiva preserva solo `12 monedas` y destruye la capacidad de responder *"¿cuánto costaba el trigo el día del temporal?"* [12, 26].
2. **Heterogeneidad epistémica y procedencia:** un rumor escuchado a un desconocido (`social_transmission`, confianza `0,72`) no puede tener el mismo peso que una vivencia directa (`direct_experience`, confianza `1,00`) ni que una habilidad física compilada a partir de un tratado (`literature`, modalidad `SKILL`) [1, 14, 16].
3. **Salto asociativo multi-sesión (*Multi-Hop Synthesis*):** si en `T-30` un herrero entrega una llave de bronce para el archivo y en `T-150` aparece un cofre antiguo en ese mismo archivo, las consultas que preguntan *"qué conecta a Kaelen con el cofre"* fallan cuando el índice evalúa cada recuerdo de forma aislada sin grafo de entidades ni enlaces retrospectivos [23, 24, 25].
4. **Saturación por ruido rutinario (*Distractor Flooding*):** a 96 ticks por día, un habitante acumula miles de micro-eventos triviales. Sin poda selectiva de tipo Ebbinghaus, deduplicación normalizada ni una compuerta semántica en recuperación, los distractores recientes desplazan recuerdos biográficos cruciales de semanas atrás [7, 13, 28, 29].
5. **Invariabilidad del estado consciente:** la identidad, el modelo del interlocutor y la tarea activa del agente deben permanecer siempre visibles en un presupuesto fijo y acotado de tokens, editables por el propio agente conforme aprende (*Virtual Context Management*) [5, 6, 9].

El diseño de `memory/` en **Aethelgard v40** resuelve de raíz estas cinco limitaciones mediante una arquitectura de memoria gobernada, observable y ejecutable íntegramente en local [4, 20].

---

## 2. Taxonomía 6-Modal y Jerarquía de Tres Planos (`VanguardCognitiveCortex`)

La **Figura 1** muestra la anatomía interna completa de [`VanguardCognitiveCortex`](../../memory/cognitive_cortex.py), estructurada en **tres planos complementarios**: (1) **Core Memory** residente en el *prompt* (RAM consciente acotada), (2) un **almacén unificado de 6 modalidades** indexado por RRF + A-MEM, y (3) **cuatro almacenes especializados** (Bi-Temporal, Grafo de Entidades, Biblioteca de Habilidades + Archivo Documental y SQLite WAL).

![Anatomía interna de VanguardCognitiveCortex en 3 planos](images/art02_fig01_anatomia_cortex_6modal.svg)

*Figura 1. Anatomía de `VanguardCognitiveCortex` en Aethelgard v40: Plano 1 (Core Memory XML auto-editable con uso real medido en Valia), Plano 2 (almacén cognitivo 6-modal con política de embedding Eager vs. Lazy y enlaces A-MEM) y Plano 3 (almacenes Bi-Temporal, Grafo de Entidades, SkillLibrary/Archival y persistencia SQLite WAL).*

### 2.1. Unidad Atómica `CognitiveMemoryItem` y Taxonomía de 6 Modalidades

Cada traza almacenada en `cortex.items` es una instancia tipada de [`CognitiveMemoryItem`](../../memory/cognitive_cortex.py#L32-L50) con 15 campos explícitos: `id` (formato determinista `mem_<npc3>_<mod3>_<seq4>`), `modality`, `content`, `tick`, `timestamp`, `importance` ($\in [0, 1]$), `emotional_valence` ($\in [-1, +1]$), `confidence` ($\in [0, 1]$), `provenance_type` (`direct_experience`, `social_transmission`, `deduction`, `literature`), `source_agent`, `associated_entities`, `keywords`, `metadata`, `is_active` y `embedding`.

Siguiendo la taxonomía multimodal de *MemoryLake* [15, 16] complementada con el almacén archivístico fuera de contexto de *Letta* [6] y la tipificación de *MemoryLayer* [14], el córtex distingue **seis modalidades activas** más un **almacén archivístico Tier 2 (`archival_documents`)**:

| Modalidad | Rol Cognitivo | Política de Embedding (`record_memory`) | Sincronización Automática | Política de Retención en *Dreaming* |
|---|---|---|---|---|
| **`BACKGROUND`** | Lore del mundo, tratados asimilados, normas inviolables | *Lazy* (`O(1)` en escritura; lote en consulta) | Enlazado a `archival_documents` | **Inmune a poda** (persiste toda la vida del agente) |
| **`FACT`** | Aserciones verificables con sujeto, predicado y objeto | *Eager* ONNX 384d + enlace A-MEM | Aserción automática en `BiTemporalMemoryStore` | **Inmune a poda** (versionado en `bi_temporal`) |
| **`EVENT`** | Vivencias episódicas cronológicas con valencia PAD | *Eager* si `importance ≥ 0,65`; *Lazy* si `< 0,65` | Alimenta diario 24h (`get_daily_diary`) | Poda Ebbinghaus escalonada + techo `110` activos |
| **`DIALOGUE`** | Intercambios conversacionales con interlocutor y tópico | *Eager* ONNX 384d + enlace A-MEM | Resume vínculo en bloque `<human>` al dormir | Poda Ebbinghaus salvo `protected_landmark` |
| **`REFLECTION`** | Insights inductivos de *Dreaming* y reglas *ExpeL/Reflexion* | *Eager* (o *Lazy* en síntesis offline) | Reescribe `<scratchpad>` al dormir | Techo `14` reflexiones no protegidas activas |
| **`SKILL`** | Registro declarativo de competencias aprendidas | *Eager* / Ingesta 4-capas | Vinculada a `ExecutableSkill` en `SkillLibrary` | **Inmune a poda**; consolidación sináptica realista |
| *`archival_documents`* *(Tier 2)* | Texto íntegro de libros/tratados fuera del *prompt* | No embebido en bloque crudo; consultable por `doc_id` | Referenciado desde `BACKGROUND` y `SKILL` | Persistido íntegramente en tabla SQLite `archival_documents` |

> **Decisión clave de eficiencia (*Eager vs. Lazy Embedding*):** en [`record_memory()`](../../memory/cognitive_cortex.py#L127-L135), la condición `should_embed_eager = (not lazy_embed) and ((mod_up in ("FACT", "REFLECTION", "SKILL", "DIALOGUE")) or (importance >= 0.65))` garantiza que los cientos de eventos rutinarios generados durante la simulación poblacional de 205 NPCs se registren en tiempo `O(1)` sin disparar inferencia ONNX en cada tick. Cuando una consulta RRF necesita puntuarlos, `retrieve_hybrid_detailed()` los vectoriza en **una sola llamada `embed_batch()`**, logrando una aceleración medida de **`4,2×`** por ítem (Sección 7.3).

### 2.2. Diagrama Estructural de Clases y Persistencia Transaccional SQLite WAL

Para garantizar reproducibilidad experimental entre sesiones siguiendo patrones de memoria gobernada respaldada en SQL [30], [`SQLiteStateStore`](../../memory/persistence.py#L34-L170) persiste atómicamente todas las estructuras del córtex sobre `data/aethelgard.db` con `PRAGMA journal_mode=WAL` y `PRAGMA foreign_keys=ON` (borrado en cascada `ON DELETE CASCADE` + migraciones no destructivas de columnas `embedding_json` y `tom_models_json`):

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
    VanguardCognitiveCortex o-- HybridEmbeddingEngine : singleton compartido
    SQLiteStateStore ..> VanguardCognitiveCortex : persistencia WAL atómica
```

---

## 3. Core Memory Auto-Editable y Herramientas `<memory_ops>` (Patrón Letta / MemGPT)

Inspirado directamente en la gestión virtual de contexto de *MemGPT* [9] y en los *Memory Blocks* de *Letta* [5, 6, 8], [`CoreMemoryManager`](../../memory/core_memory.py#L42-L156) mantiene **cuatro bloques persistentes siempre visibles en el *system prompt***, cada uno encapsulado en XML estructurado con metadatos explícitos de ocupación (`<metadata chars_current="..." chars_limit="..."/>`):

| Bloque XML | Propósito Cognitivo | Techo (`char_limit`) | Uso Real en Traza (`Valia`) | Ocupación |
|---|---|---:|---:|---:|
| **`<persona>`** | Identidad, oficio, rasgos y tono inquebrantables | `2.000` chars | `277` chars (`~69,2` tok) | `13,8 %` |
| **`<human>`** | Modelo dinámico del interlocutor, preferencias y trato acumulado | `1.200` chars | `211` chars (`~52,8` tok) | `17,6 %` |
| **`<active_task>`** | Misión, encargo artesanal u objetivo inmediato del turno | `800` chars | `75` chars (`~18,8` tok) | `9,4 %` |
| **`<scratchpad>`** | Notas de trabajo, promesas pendientes y síntesis del último sueño | `800` chars | `265` chars (`~66,2` tok) | `33,1 %` |
| **Total Core Memory** | **RAM consciente fija en contexto** | **`4.800` chars** | **`828` chars (`~207,0` tok)** | **`17,3 %`** |

Cuando una operación `append()` supera `char_limit`, `CoreMemoryManager` ejecuta automáticamente una **poda FIFO por líneas** (`lines.pop(0)`) garantizando que la memoria central nunca pueda provocar *context bloat* ni siquiera tras miles de interacciones.

### 3.1. Ciclo Dual de Auto-Edición: `<memory_ops>` (LLM) + Respaldo Determinista (0 Tokens)

En [`MemoryToolExecutor`](../../memory/memory_tools.py#L24-L240) implementamos una lista blanca estricta (`ALLOWED_TOOLS`) de **5 primitivas atómicas** que permiten al agente mutar su propio estado cognitivo con seguridad:
1. `core_memory_append(label, content)` — añade un apunte respetando `char_limit`.
2. `core_memory_replace(label, old_content, new_content)` — sustituye una cláusula exacta.
3. `core_memory_rewrite(label, new_value)` — recompila por completo el bloque truncando al techo.
4. `assert_bitemporal_fact(subject, predicate, object_value, confidence)` — aserta o actualiza una tripleta en `BiTemporalMemoryStore`.
5. `update_entity_relation(target_entity, relation_type, sentiment, weight, notes)` — inserta o actualiza una arista tipada en el grafo de entidades.

```mermaid
sequenceDiagram
    autonumber
    participant User as Interlocutor
    participant LLM as Enrutador Dual LLM (S2)
    participant Exec as MemoryToolExecutor
    participant CM as CoreMemoryManager
    participant BT as BiTemporalMemoryStore
    participant KG as Entity Knowledge Graph

    User->>LLM: Mensaje del turno ("Me llamo Rodrigo, soy cartógrafo...")
    alt Modo Online (LLM emite bloque <memory_ops>)
        LLM-->>Exec: Respuesta narrativa + <memory_ops>[...]</memory_ops>
        Exec->>Exec: extract_memory_ops_from_text() limpia texto visible y valida JSON
    else Modo Offline o LLM sin bloque <memory_ops> (0 tokens)
        User->>Exec: extract_and_apply_from_turn() (5 patrones regex en español)
    end
    Exec->>CM: core_memory_append("human" / "scratchpad")
    Exec->>BT: assert_bitemporal_fact(nombre, oficio, preferencia, precio)
    Exec->>KG: update_entity_relation(PROMISED_TO / ALLIED_WITH)
    Exec-->>User: Respuesta limpia (sin etiquetas internas) + telemetría de ops aplicadas
```

En nuestra traza verificada sobre `Valia`, ante el mensaje *"Me llamo Rodrigo, soy cartógrafo de Bahiagris. Prefiero infusiones de manzanilla sin alcohol. El trigo cuesta 9 monedas. Prometo traer mapas del paso norte"*, la ruta determinista de respaldo (`0 tokens`, `< 1 ms`) disparó **9 operaciones atómicas exitosas**: 3 anexos a `<human>` (`211/1200` chars), 1 promesa en `<scratchpad>` (`90/800` chars), 4 aserciones bi-temporales (`fact_vali_0003`..`0006`) y 1 arista `PROMISED_TO` hacia `Rodrigo`. Al recibir además un bloque `<memory_ops>` emitido por el LLM con `update_entity_relation("Rodrigo", "ALLIED_WITH", sentiment=0.65, weight=0.85)`, el extractor limpió la respuesta visible del usuario y aplicó la relación sin fricción.

---

## 4. Almacén Bi-Temporal (`BiTemporalMemoryStore`) y Coherencia Epistémica

Inspirado en *Graphiti / Zep* [12, 26] y en el modelo temporal de *SuperLocalMemory 4.0* [4], [`BiTemporalMemoryStore`](../../memory/bi_temporal.py#L35-L139) desacopla el **momento en que ocurre un hecho en el mundo (`event_tick`)** del **momento en que el agente lo registra (`asserted_tick`)** y del **instante en que queda superado (`valid_until_tick`)**. La **Figura 2** ilustra tanto la traza temporal real medida en `Valia` como el impacto cuantitativo de esta capa.

![Almacén Bi-Temporal: supersesión no destructiva y consultas as_of](images/art02_fig02_modelo_bitemporal_as_of.svg)

*Figura 2. (A) Evolución bi-temporal real de `Trigo → precio_actual` en Valia (`fact_vali_0006 → 0009 → 0010`) y del `Paso de los Glaciares` (Benchmark `#1`) con cortes de consulta `as_of(tick)`. (B) Impacto empírico de la capa bi-temporal en la ablación de 5 semillas (`100 %` vs. `33,3 %`), Benchmark `#1`, LongMemEval Categoría 3 y Benchmark `#3` (ToM).*

### 4.1. Semántica Formal: Supersesión No Destructiva, Refuerzo Idempotente e Intervalos Semi-Abiertos

Dada una nueva aserción $(s, p, o_{\text{new}}, t, c)$ en `assert_fact()`, el almacén inspecciona todos los hechos vigentes (`is_current == True`) con el mismo par normalizado $(s, p)$:
* **Caso 1 — Cambio de estado ($o_{\text{prev}} \neq o_{\text{new}}$):** el hecho antiguo **no se elimina**. Se cierra su ventana de validez marcando `is_current = False`, `valid_until_tick = t` y `superseded_by_id = new_id`, y se inserta la nueva versión con `valid_until_tick = None` e `is_current = True`.
* **Caso 2 — Confirmación idempotente ($o_{\text{prev}} = o_{\text{new}}$):** se evita duplicar la tripleta y se aplica **refuerzo epistémico**: `confidence = min(1.0, confidence + 0.05)` y `event_tick = max(event_tick, t)`.

Sobre este grafo histórico enlazado, cualquier consulta en un punto exacto del pasado [`query_as_of(t_q)`](../../memory/bi_temporal.py#L107-L122) implementa una **semántica de intervalo semi-abierto**:

$$\mathcal{V}(t_q) = \bigl\{\, f \in \mathcal{F} \;\big|\; f.\text{event\_tick} \le t_q \;\land\; \bigl(f.\text{valid\_until\_tick} = \varnothing \;\lor\; t_q < f.\text{valid\_until\_tick}\bigr) \,\bigr\}$$

La semi-apertura a la derecha ($t_q < \text{valid\_until\_tick}$) garantiza que en el instante exacto de transición (por ejemplo, `T-120`, cuando el trigo pasa de `9` a `15 monedas`) exista **una y solo una verdad vigente**, eliminando solapamientos ambiguos en fronteras temporales.

### 4.2. Acoplamiento Epistémico con Teoría de la Mente (Benchmark `#3`)

El almacén bi-temporal no solo resuelve preguntas históricas (`6/6` aciertos y `3` versiones auditables en `get_evolution_timeline()` en el Benchmark `#1`; `4/4` en Categoría 3 de *LongMemEval*); también actúa como **oráculo de verificación fáctica** para `TheoryOfMind.assess_statement_veracity()`. En el Benchmark `#3` ([`memory_benchmarks.py`](../../experiments/benchmarks/memory_benchmarks.py#L151-L216)), evaluado sobre 8 afirmaciones frescas (4 falsas y 4 consistentes sobre hechos recién inyectados desconocidos por cualquier heurística estática), el agente `Elena` obtiene **`TP = 4, FP = 0, TN = 4, FN = 0`** (**Precision `1,00`, Recall `1,00`, F1 `1,00`**) y supera además el test de falsa creencia de 2.º orden **Sally-Anne** (`Bruno` cree que el cofre sigue en `tahona_bruno` visto en `T-10`, aunque fue movido a `taberna_el_roble` en `T-20`).

---

## 5. Motor de Recuperación Híbrida RRF 5-Canales, Cadena de Embeddings 3-Niveles y A-MEM

Para recuperar los recuerdos más pertinentes sin saturar el presupuesto de tokens del LLM, [`retrieve_hybrid_detailed()`](../../memory/cognitive_cortex.py#L380-L541) fusiona **cinco señales ortogonales** mediante *Reciprocal Rank Fusion* (RRF) [31], moduladas por una **compuerta semántica** y potenciadas por **propagación asociativa retrospectiva A-MEM** [23]. La **Figura 3** detalla la tubería completa y la traza real obtenida sobre `Valia`.

![Pipeline del Motor de Recuperación Híbrida RRF 5-Canales y A-MEM](images/art02_fig03_pipeline_rrf_5canales_amem.svg)

*Figura 3. Pipeline exacto de `retrieve_hybrid_detailed()`: cinco canales paralelos con sus pesos reales, compuerta semántica $g(d)$, fusión RRF ($k=15$), propagación asociativa A-MEM (`+0,14 × seed`) y tabla con la traza real medida sobre Valia en `T-260`.*

### 5.1. Cadena de Embeddings Resiliente en 3 Niveles (`memory/embeddings.py`)

Para sostener una filosofía estrictamente *local-first* sin puntos únicos de fallo, [`HybridEmbeddingEngine`](../../memory/embeddings.py#L177-L458) se comparte como *singleton* (`get_shared_embedding_engine()`) entre los 205 habitantes y opera con **degradación automática en 3 niveles**:

1. **Nivel 1 — Servidor de embeddings OpenAI-compatible (`/v1/embeddings`):** conecta vía `http.client` directo a `127.0.0.1` (p. ej. `text-embedding-nomic-embed-text-v1.5`, `timeout = 0,6 s`) con ventana de enfriamiento de `30 s` tras sonda negativa para no introducir latencia en modo offline.
2. **Nivel 2 — Transformer neuronal CPU vía `fastembed` / ONNX Runtime (activo por defecto):** carga `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (**384 dimensiones**, soporte nativo para español y paráfrasis multilingües) desde caché local persistente en `data/models_cache/` (`local_files_only=True` una vez descargado), con respaldo secundario a `sentence_transformers`.
3. **Nivel 3 — Proyección densa determinista NumPy (`256d`, cero dependencias ML):** cuando no existe modelo neuronal instalado, construye un vector L2-normalizado mediante *signed feature hashing* sobre `blake2b` (8 bytes: 4 bytes de índice módulo `256` y bit de signo `digest[4] & 1`) combinando cuatro tipos de características ponderadas:
   * Palabras normalizadas (`w = 1,5`) y raíces morfológicas *stemmed* (`w = 2,2`).
   * **11 grupos conceptuales de sinónimos en español** (`SEMANTIC_SYNONYM_GROUPS`: comida, bebida, dinero, estafa, guardia, hierba, pan, cantera, clima, autonomía, secreto), inyectando etiquetas `__concept_XX__` (`w = 2,6` en palabra cruda, `w = 2,2` en raíz).
   * **N-gramas de caracteres de longitud 3 y 4** sobre raíces rodeadas de delimitadores `^...$` (`w = 0,75`) para tolerancia morfológica y erratas.

Además, todas las proyecciones se cachean en un diccionario acotado (`MAX_EMBEDDING_CACHE_SIZE = 4096` con evicción FIFO del `12,5 %` al llenarse), impidiendo fugas de memoria en simulaciones multi-año.

### 5.2. NLP Español Cacheado, Okapi BM25 y Spreading Activation

* **Canal 2 — Okapi BM25 en español (`BM25Scorer`, $k_1 = 1{,}5$, $b = 0{,}75$) [32]:** el preprocesado español encadena tres funciones puras decoradas con `@lru_cache`: `normalize_spanish()` (descomposición Unicode `NFKD` sin diacríticos, `maxsize=16384`), `stem_spanish_token()` (38 sufijos flexivos y derivativos del español preservando raíz mínima de 3 letras, `maxsize=16384`) y `tokenize_spanish_tuple()` (filtrado de 94 *stopwords*, `maxsize=8192`). Cada memoria almacena sus tokens en `cortex._bm25_tokens_cache[item.id]`, y `score_pretokenized()` calcula la frecuencia documental ($\mathrm{DF}$) **únicamente para los términos presentes en la consulta**, evitando complejidad cuadrática en corpus de meses:

$$\mathrm{BM25}(q, d) = \sum_{t \in q} \ln\!\left(\frac{N - \mathrm{df}(t) + 0{,}5}{\mathrm{df}(t) + 0{,}5} + 1\right) \cdot \frac{\mathrm{tf}(t, d) \cdot (k_1 + 1)}{\mathrm{tf}(t, d) + k_1 \cdot \left(1 - b + b \cdot \frac{|d|}{\mathrm{avgdl}}\right)}$$

* **Canal 3 — Spreading Activation en el Grafo de Entidades [18, 33]:** las entidades presentes en la consulta actúan como semillas con activación inicial $a_0 = 1{,}0$. Mediante búsqueda en anchura (`spreading_activation`, [`cognitive_cortex.py`](../../memory/cognitive_cortex.py#L339-L368)) de hasta `max_hops = 2` saltos bidireccionales sobre `cortex.relations` (acotado a `250` aristas reteniendo mayor peso y recencia), la activación se propaga según $a(v) = \max\bigl(a(v),\, a(u) \cdot w_{uv} \cdot 0{,}6\bigr)$ mientras supere el umbral `0,15`. Cada memoria recibe la activación máxima entre sus `associated_entities`.

### 5.3. Formulación Exacta de RRF 5-Canales, Compuerta Semántica $g(d)$ y A-MEM

Los canales 4 y 5 aportan contexto temporal y afectivo:
* **Canal 4 (Recencia Ebbinghaus):** $s_R(d) = \exp\bigl(-0{,}0008 \cdot \max(0, t - t_d)\bigr)$, lo que corresponde a una semivida exacta de $t_{1/2} = \frac{\ln 2}{0{,}0008} \approx 866{,}4\text{ ticks} \approx \mathbf{9{,}02\text{ días simulados}}$.
* **Canal 5 (Saliencia y Congruencia PAD):** $s_S(d) = 0{,}45 \cdot \mathrm{imp}(d) + 0{,}35 \cdot \mathrm{conf}(d) + 0{,}20 \cdot \left(1 - \frac{|v_{\text{cur}} - v_d|}{2}\right)$.

Dado que los cinco canales producen escalas heterogéneas (coseno en $[0, 1]$, BM25 no acotado, activación en $[0, 1]$), los rangos ordinales $\mathrm{rank}_c(d) \in \{1, \dots, N\}$ se combinan mediante **RRF ponderada** con constante $k = \min(\mathrm{rrf\_k}, 25) = 15$ y pesos $(w_V, w_B, w_G, w_R, w_S) = (2{,}20,\; 1{,}40,\; 1{,}15,\; 0{,}28,\; 0{,}38)$:

$$\mathrm{RRF}_0(d) = \sum_{c \in \{V, B, G\}} \frac{w_c \cdot \mathbb{I}[s_c(d) > \tau_c]}{15 + \mathrm{rank}_c(d)} + 0{,}16 \cdot s_V(d) + \sum_{c \in \{R, S\}} \frac{w_c \cdot g(d)}{15 + \mathrm{rank}_c(d)}$$

con umbrales $\tau_V = 0{,}04$, $\tau_B = 0{,}0$, $\tau_G = 0{,}0$, y **compuerta semántica** $g(d)$ definida por:

$$g(d) = \begin{cases} 1{,}00 & \text{si } s_V(d) \ge 0{,}22 \;\lor\; s_B(d) > 0 \;\lor\; s_G(d) > 0 \\ 0{,}25 & \text{en caso contrario (atenuación del 75 \% a distractores recientes)} \end{cases}$$

**Mecanismo A-MEM (*Agentic Memory* / Zettelkasten) [23, 24]:**
1. *En escritura (`_link_memory_amem`):* cuando se registra una memoria embebida, se calcula un producto escalar vectorizado NumPy (`mat @ new_vec`) contra los últimos 36 recuerdos activos ya embebidos (evitando inferencias ONNX en cascada). Si $s_{\text{link}} = \cos(\mathbf{e}_{\text{new}}, \mathbf{e}_{\text{old}}) + 0{,}12 \cdot \min(2, |E_{\text{new}} \cap E_{\text{old}}|) \ge 0{,}42$, se crean enlaces bidireccionales en `linked_memory_ids` (hasta 2 nuevos, techo 6 por nodo) y se enriquecen retrospectivamente las etiquetas `amem_context_tags` del recuerdo antiguo.
2. *En lectura (`retrieve_hybrid_detailed`):* las **3 semillas mejor puntuadas** con $\mathrm{RRF}_0(s) > 0{,}04$ propagan un refuerzo asociativo a sus vecinos enlazados:

$$\mathrm{RRF}(d') \leftarrow \mathrm{RRF}(d') + 0{,}14 \cdot \mathrm{RRF}_0(s) \quad \forall d' \in \text{linked\_memory\_ids}(s)$$

En la traza real de la **Figura 3** ante la consulta *"qué relación tiene Kaelen con el cofre del depósito de documentos"* en `T-260`, el motor posiciona exactamente en `#1` (`mem_val_eve_0007`, `T-30`, `RRF = 0,4882`, `cos = 0,614`, `BM25 = 3,05`, `Grafo = 1,00`) y `#2` (`mem_val_eve_0008`, `T-150`, `RRF = 0,4649`, `cos = 0,539`, `BM25 = 6,37`, `Grafo = 1,00`) los dos episodios separados 120 ticks entre sí y enlazados por A-MEM con `amem_context_tags = [archivo, bronce, kaelen]`, abriendo una brecha de **más del doble de puntuación** frente al primer candidato tangencial (`#3`, `RRF = 0,2017`). Finalmente, [`assemble_context_briefing()`](../../memory/cognitive_cortex.py#L559-L595) compila Core Memory + 4 hechos bi-temporales vigentes + Top-4 recuerdos RRF en un informe compacto (`2.983` caracteres / `~745,8` tokens en esta traza enriquecida; `~564,9` tokens de media en el escenario de 91 días).

---

## 6. Ciclo de Vida Completo: Ingestión 4-Capas, Cognitive Seeding y Sueño Sináptico (*Dreaming*)

Un córtex vivo no solo almacena eventos: **asimila conocimiento literario**, permite **inyecciones experimentales controladas** y **se reorganiza cada noche mientras el agente duerme**. La **Figura 5** muestra el grafo semántico y la consolidación nocturna reales medidos sobre `Valia`.

![Traza real en vivo sobre Valia: Grafo Relacional, A-MEM y Consolidación Dreaming](images/art02_fig05_traza_grafo_amem_dreaming.svg)

*Figura 5. (A) Grafo real de 8 relaciones tipadas de Valia más puente asociativo retrospectivo A-MEM (`+120` ticks) entre `mem_val_eve_0007` y `mem_val_eve_0008`. (B) Ejecución real de las 5 fases de `SleepTimeDreamingEngine` en `T-288` y resultados del Benchmark `#5` (recuperación afectiva tras 30 ciclos de estrés preservando `<persona>`).*

### 6.1. Ingestión Documental en 4 Capas (`KnowledgeIngestionEngine`)

Al entregar un libro o tratado a un NPC mediante [`KnowledgeIngestionEngine.ingest_book_or_document()`](../../memory/knowledge_ingestion.py#L49-L162), el texto sin estructurar se proyecta simultáneamente en **cuatro capas cognitivas** —sintetizando la biblioteca procedimental ejecutable de *Voyager* [2] y la ejecución determinista en hardware local de *GARP* [3] con la memoria archivística de *Letta* [6] y el versionado gobernado de habilidades de *SuperLocalMemory 4.0* [4]— (usando extracción JSON vía LLM si está online o extracción multi-dominio determinista sobre cocina, panadería, forja, alquimia, botánica, carpintería y leyes si está offline):

```mermaid
flowchart LR
    DOC["Tratado / Libro Bruto\n(ej. Compendio Culinario del Valle)"] --> EXT["Extracción Dual\n(LLM JSON o Reglas Multi-Dominio)"]
    EXT --> L1["Capa 1 · Semántica & Bi-Temporal\nTripletas FACT + Aristas tipadas\n(REQUIRES, PROVIDES, PAIRS_WELL_WITH)"]
    EXT --> L2["Capa 2 · Procedimental (Voyager)\nExecutableSkill en SkillLibrary\n(herramientas, insumos, pasos, maestría=0,30)"]
    EXT --> L3["Capa 3 · Archivística (Tier 2)\narchival_documents[doc_id] +\nregistro BACKGROUND protegido"]
    EXT --> L4["Capa 4 · Core Memory (Letta)\nActualización automática de\n<skills> o <persona> en contexto"]
```

Un detalle práctico relevante de ingeniería en `_extract_procedural_skills()` ([`knowledge_ingestion.py`](../../memory/knowledge_ingestion.py#L375-L380)) es la **guardia anti-falsos positivos de materiales**: en recetas culinarias que mencionan *"caldero de hierro"* o *"sartén de hierro"*, el parser distingue utensilios (`TOOL_LEXICON`) de ingredientes (`MATERIAL_LEXICON`) y exige la mención explícita *"lingote de hierro"* o *"mena de hierro"* antes de exigir mineral metálico para cocinar. En nuestra traza real con *Compendio Culinario del Valle* de Maese Gaston, Valia extrajo `2` hechos ontológicos, `3` aristas semánticas (`RELATES_TO`, `PAIRS_WELL_WITH`, `REQUIRES`), `1` habilidad ejecutable (`Estofado de Ciervo al Enebro`, `4` pasos, maestría inicial `0,30`), archivó `doc_coc_2262` y actualizó su Core Memory.

### 6.2. Aceleración Cognitiva Controlada (`CognitiveSeedingEngine`)

Para estudiar en laboratorio cómo muta el comportamiento de un NPC ante décadas de experiencia sin simular miles de días previos, [`CognitiveSeedingEngine`](../../memory/cognitive_seeding.py#L42-L1212) proporciona **10 presets reproducibles**: **5 arquetipos experimentales generales** (`traumatized_merchant`, `awakened_existential`, `court_diplomat_secrets`, `master_artisan_polymath`, `veteran_sentinel`) y **5 perfiles biográficos canónicos de sala** para [El Salón de las Rosas (`casa_meretrices`)](salon_de_las_rosas/README.md) (`salon_madame_margot`, `salon_rosalia_naipes`, `salon_celina_galanteria`, `salon_viviana_laud`, `salon_mirabel_confidencias`), que inyectan coordinadamente las 8 capas del personaje (eventos, diálogos, reflexiones, hechos bi-temporales, habilidades *Voyager*, parches de Core Memory, aristas del grafo, desplazamiento basal PAD y vínculos `SocialBondsEngine`).

### 6.3. Consolidación Sináptica Nocturna (`SleepTimeDreamingEngine`)

Inspirado en *Sleep-Time Compute / Dreaming* de *Letta* [7], *Supermemory* [13] y el mecanismo *Summarize-and-Forget* de *Lyfe Agents* [21], [`SleepTimeDreamingEngine.execute_sleep_dreaming_cycle()`](../../memory/dreaming.py#L36-L304) ejecuta cinco fases cada noche para mantener **RAM, SQLite y calidad de recuperación estrictamente acotadas en `O(1)`** a lo largo de años simulados:

1. **Fase 1 — Poda Ebbinghaus en 3 umbrales, deduplicación y techos fisiológicos:**
   * Los ítems con `protected_landmark` y las modalidades `BACKGROUND`, `FACT` y `SKILL` quedan protegidos.
   * Se desactivan de inmediato los eventos/diálogos triviales (`importance < 0,30`), las rutinas con más de 2 días (`> 192 ticks`) e importancia `< 0,68`, y los episodios moderados con más de 7 días (`> 672 ticks`) e importancia `< 0,75`.
   * `_dedup_fingerprint()` elimina etiquetas temporales `(T-XXXX)` para deduplicar rutinas repetidas entre días, conservando siempre la instancia más fresca.
   * Techos rígidos: **`MAX_ACTIVE_EPISODIC = 110`** (reteniendo mayor fuerza $\mathrm{imp} \cdot \exp(-\Delta t / 288)$), **`MAX_ACTIVE_REFLECTIONS = 14`** y **`MAX_INACTIVE_ARCHIVE = 120`** (purgando el excedente inactivo junto a su entrada en `_bm25_tokens_cache` y limpiando punteros colgantes en `linked_memory_ids` de los nodos activos).
2. **Fase 2 — Síntesis reflexiva inductiva:** agrupa hasta 5 experiencias recientes con `importance ≥ 0,60` y genera una nueva `REFLECTION` alineada con aprendizaje experiencial no paramétrico (*ExpeL* [25] y *Reflexion* [34]) (vía LLM local con `task_type="dreaming"` si está conectado, o mediante síntesis temática anclada en entidades y valencia media *grounded* si está offline).
3. **Fase 3 — Mantenimiento higiénico de Core Memory:** sustituye únicamente la línea previa `- Consolidación T-...` en `<human>` (evitando acumulación infinita tras semanas) y actualiza `<scratchpad>` con la síntesis nocturna (≤ 240 caracteres).
4. **Fase 3.5 — Ensayo sináptico realista de habilidades (anti-inflación):** a diferencia de sistemas ingenuos que suben habilidades cada noche de forma pasiva, solo consolida aquellas habilidades recién estudiadas (`+0,05`, una sola vez) o practicadas desde el último sueño (`+0,08`), registrando `_last_consolidated_practices`.
5. **Fases 4 y 5 — Conciliación bi-temporal y restauración homeostática/PAD:** restaura energía a `1,0`, descarga `surprise_charge` a `0,0`, reduce curiosidad en `0,20` y amortigua el afecto hacia la línea base (`pleasure = 0,75·actual + 0,25·basal`, `arousal = basal`). En el **Benchmark `#5`** (`30` ciclos de estímulos adversarios sobre `Bruno`), la deriva de estrés cae de **`2,0180` a `1,8095` (`−10,3 %`)** manteniendo intacto el bloque `<persona>` (`core_persona_preserved = True`).

---

## 7. Evaluación Experimental, Estudio de Ablación Multi-Semilla y Análisis de Errores

Todas las métricas presentadas a continuación se ejecutaron directamente sobre el código congelado de Aethelgard v40 con el backend neuronal CPU **`fastembed_onnx (paraphrase-multilingual-MiniLM-L12-v2, 384d)`** y sin llamadas externas a la nube. La **Figura 4** sintetiza los tres ejes empíricos: ablación multi-semilla, evaluación externa *LongMemEval/LoCoMo* y perfilado real de latencias.

![Estudio de Ablación Multi-Semilla, LongMemEval/LoCoMo 20Q y Perfilado de Latencias CPU](images/art02_fig04_ablacion_longmemeval_latencias.svg)

*Figura 4. (A) Estudio de ablación sobre 5 semillas (`42, 101, 2026, 777, 1337`) con barras de error $\pm \sigma$. (B) Precisión por categoría en la evaluación estilo LongMemEval/LoCoMo (20Q: `19/20 = 95,0 %`) y comparativa del Benchmark `#2`. (C) Perfilado real de latencias CPU en escala logarítmica demostrando las ganancias del batching ONNX (`4,2×`) y del `@lru_cache` español (`276,6×`).*

### 7.1. Estudio de Ablación Multi-Semilla (*Ceteris Paribus*)

Usando [`ExternalEvalAndAblationSuite.run_ablation_study()`](../../experiments/ablation_and_external_eval.py#L248-L411), evaluamos **5 variantes arquitectónicas** sobre el mismo corpus de 7 documentos objetivo, 14 distractores aleatorizados por semilla, 3 ventanas bi-temporales y 7 consultas parafraseadas con bajo solapamiento léxico, calculando la métrica compuesta $\mathrm{Composite} = 0{,}50\cdot\mathrm{MRR} + 0{,}20\cdot\mathrm{Recall@3} + 0{,}30\cdot\mathrm{TemporalAcc}$. Reportamos tanto las **3 semillas canónicas** de la suite `pytest` (`42, 101, 2026`) como la **extensión a 5 semillas** (`42, 101, 2026, 777, 1337`):

| Variante Evaluada | MRR (5 semillas) | Recall@3 (5 sem.) | Exact. Temporal | Compuesto (5 sem.) | Compuesto (3 sem. `pytest`) | Caída vs. Full (5 sem.) |
|---|---:|---:|---:|---:|---:|---:|
| **`Full_VanguardCortex`** *(completa)* | **`0,8305 ± 0,0177`** | **`94,29 %`** | **`100,0 %`** | **`0,9038 ± 0,0235`** | `0,8913 ± 0,0220` | — *(referencia)* |
| `Ablation_No_Graph_AMEM` *(sin grafo ni A-MEM)* | `0,8281 ± 0,0180` | `91,43 %` | `100,0 %` | `0,8969 ± 0,0239` | `0,8798 ± 0,0021` | `−0,0069` *(−2,86 pp R@3)* |
| `Ablation_No_BiTemporal` *(sobrescritura plana)* | `0,8305 ± 0,0177` | `94,29 %` | **`33,33 %`** | **`0,7038 ± 0,0235`** | `0,6913 ± 0,0220` | **`−0,2000`** *(−66,7 pp Temp)* |
| `Ablation_No_Neural_Vector` *(sin vector ONNX)* | **`0,4148 ± 0,0226`** | **`45,71 %`** | `100,0 %` | **`0,5988 ± 0,0218`** | `0,5865 ± 0,0091` | **`−0,3050`** *(−0,4157 MRR)* |
| `Baseline_Lexical_Exact` *(solapamiento Día 0)* | **`0,0714 ± 0,0000`** | **`14,29 %`** | **`33,33 %`** | **`0,1643 ± 0,0000`** | `0,1643 ± 0,0000` | **`−0,7395`** *(colapso total)* |

La lectura causal de la tabla es inequívoca:
* Apagar el **canal vectorial neuronal ONNX 384d** hunde el MRR a la mitad (`0,8305 → 0,4148`, pérdida de **`−0,4157`**) y el Recall@3 del `94,29 %` al `45,71 %`, demostrando que BM25 y el grafo son insuficientes por sí solos ante paráfrasis en español.
* Apagar la **capa bi-temporal** destruye por completo las consultas históricas (`100,0 % → 33,33 %`, reteniendo únicamente la última versión vigente).
* Apagar el **grafo de entidades y A-MEM** degrada específicamente el `Recall@3` (`94,29 % → 91,43 %` en 5 semillas y `90,48 % → 85,71 %` en 3 semillas) en la consulta puente multi-salto (*"qué relación tiene el archivo antiguo con la caja sellada de Kaelen"*).

De forma complementaria, el **Benchmark `#2`** ([`memory_benchmarks.py`](../../experiments/benchmarks/memory_benchmarks.py#L61-L148)) compara RRF 5-Canales frente a la recuperación afectiva clásica basada en Jaccard (`affective_retrieve` en [`memory/retrieval.py`](../../memory/retrieval.py)) sobre 6 consultas parafraseadas: RRF logra **MRR `0,9167`** y **Recall@3 `100,0 %` (`6/6`, cinco en puesto `#1` y una en `#2`)**, frente a **MRR `0,4222`** y **Recall@3 `50,0 %` (`3/6`, dos ausentes del top-5)** en el *baseline* léxico (`+0,4945` de ganancia en MRR).

### 7.2. Evaluación Externa Adaptada *LongMemEval / LoCoMo* (20Q)

Siguiendo las cinco dimensiones de memoria a largo plazo establecidas en *LongMemEval* [28], la estructura multi-sesión con distractores de *LoCoMo* [29] y las recomendaciones metodológicas sobre evaluación de memoria agéntica de *Letta Research* [19], [`run_longmemeval_locomo_eval(seed=42)`](../../experiments/ablation_and_external_eval.py#L52-L242) ejecuta tres sesiones separadas por 18 distractores y **5 ciclos completos de sueño** (`cur_tick = 1150`):

| Categoría Evaluada | Pruebas Superadas | Exactitud | Mecanismo Cognitivo Verificado |
|---|---:|---:|---|
| 1. *Single-Session Recall* (paráfrasis tras 5 sueños) | `3 / 4` | `75,0 %` | RRF 5-Canales + supervivencia de hitos (`imp ≥ 0,76`) |
| 2. *Multi-Session Synthesis* (puentes A-MEM + grafo 2-hop) | `4 / 4` | **`100,0 %`** | Enlaces A-MEM (`Δt ≥ 100` ticks) + `spreading_activation` |
| 3. *Temporal Knowledge Update* (3 precios + puente cortado) | `4 / 4` | **`100,0 %`** | `BiTemporalMemoryStore.query_as_of(50 / 300 / 400 / 900)` |
| 4. *Preference & Social Reputation* (gratitud y fraude) | `4 / 4` | **`100,0 %`** | `<human>` persistente + descuentos (`0,80×`) y bloqueo comercial |
| 5. *Abstention & False-Premise Resistance* (ToM) | `4 / 4` | **`100,0 %`** | Detección de engaño (`99 MP`) + abstención ante temas inéditos (`cos < 0,45`) |
| **Total Global (*LongMemEval/LoCoMo 20Q*)** | **`19 / 20`** | **`95,0 %`** | **PASS** *(umbral de aceptación: ≥ 90 %)* |

### 7.3. Perfilado Real de Latencias en CPU Doméstica

Para validar que el córtex es viable en tiempo real sobre hardware doméstico sin GPU dedicada, medimos directamente cada primitiva de [`memory/embeddings.py`](../../memory/embeddings.py) sobre 32 documentos realistas en español:

| Operación Medida (`paraphrase-multilingual-MiniLM-L12-v2`) | Latencia Media por Ítem | Factor Relativo | Implicación Arquitectónica |
|---|---:|---:|---|
| ONNX 384d individual (sin caché) | `126,81 ms` | `1,0×` *(base)* | Inviable si se invoca en cada micro-evento de 205 NPCs |
| **ONNX 384d lote `embed_batch(32)`** (`lazy_embed=True`) | **`30,17 ms`** | **`4,2×` más rápido** | Amortiza el coste ONNX bajo demanda solo al consultar RRF |
| Proyección densa fallback NumPy `256d` (`blake2b`) | `1,99 ms` | `63,7×` más rápido | Respuesta instantánea en entornos sin `fastembed` |
| Tokenización + *stemming* español en frío | `0,151 ms` | `839×` más rápido | `4,835 ms` para 32 textos nuevos |
| **Caché de embeddings en RAM (`_cache` hit)** | **`2,54 µs`** | **`~50.000×` más rápido** | Lecturas repetidas virtualmente gratuitas |
| **Tokenización + *stemming* español `@lru_cache` (caliente)** | **`0,55 µs`** | **`276,6×` vs. frío** | Elimina el cuello de botella de BM25 en horizontes de meses |

### 7.4. Análisis Crítico de Errores y Límites Conocidos

Un reporte científico honesto debe diseccionar sus fallos con la misma precisión que sus aciertos. Al inspeccionar el **único fallo** (`19/20`) en *LongMemEval 20Q*, observamos que ocurrió en la consulta de paráfrasis extrema *"peligro de ladrones en el camino de extracción de piedra"* buscando el recuerdo `T-18` sobre *"salteadores en el sendero de la cantera"*:
1. **Cero solapamiento léxico (`BM25 = 0,0` en todo el top-5):** los términos *"ladrones"* y *"extracción de piedra"* no comparten raíz morfológica ni con *"salteadores"* ni con *"cantera"*, por lo que la recuperación recayó al 100 % en el codificador denso `paraphrase-multilingual-MiniLM-L12-v2` (118M parámetros).
2. **Proximidad en el borde de `top_k=3`:** el recuerdo puente enlazado por A-MEM (`T-230`: *"La patrulla nocturna reforzó el puesto junto a la cantera tras los avisos de Varek sobre robos"*) apareció en el **puesto `#4`** (`RRF = 0,2047`, `cos = 0,3045`), apenas desplazado por los recuerdos más recientes del archivo/cofre (`#1–#3`, `cos = 0,375–0,424`).
3. **Vías abiertas de mejora sin romper la latencia local:** (a) añadir una etapa opcional de *re-ranking* con un *cross-encoder* multilingüe ligero únicamente sobre los Top-8 candidatos de RRF (~15–25 ms en CPU); (b) ampliar los grupos semánticos de dominio o el diccionario de sinónimos de entidades (`cantera ↔ extracción de piedra`, `salteadores ↔ ladrones`) en `spreading_activation()`; y (c) evaluar modelos cuantizados INT8 en ONNX (`bge-m3` / `multilingual-e5-small`) para reducir la latencia de lote por debajo de `15 ms/ítem`.

---

## 8. Conclusiones y Transición al Artículo 03

El desacoplamiento de la memoria en `VanguardCognitiveCortex` demuestra que es posible dotar a agentes autónomos de **continuidad biográfica, razonamiento temporal `as_of`, auto-edición controlada en contexto, aprendizaje documental ejecutable y consolidación nocturna acotada** sobre hardware doméstico, alcanzando un **95,0 % en *LongMemEval/LoCoMo*** y una mejora de **`+0,7395`** en el puntaje compuesto frente al enfoque léxico tradicional.

No obstante, disponer de un córtex rápido y preciso plantea de inmediato la siguiente pregunta arquitectónica: **¿cuándo necesita un NPC invocar al LLM para razonar o hablar, y cuándo debe resolver el turno localmente en menos de 1 milisegundo y 0 tokens?** En el próximo **Artículo 03** analizaremos en detalle [`FastDecisionGate`](../../core/decision_gating.py), la frontera causal entre el Sistema 1 y el Sistema 2, y el diseño del **Enrutador Dual de LLM Local** (`google/gemma-4-e2b` + `lfm3-1.7b`) con detección anti-*thrashing* y E/S HTTP *lock-free*.

---

## 9. Referencias Bibliográficas

Las referencias `[1]` a `[30]` y `[34]` están catalogadas y contrastadas en el compendio documental del proyecto ([`fuentes_memoria_npc.txt`](../../fuentes_memoria_npc.txt)); las referencias `[31]` a `[33]` corresponden a los artículos algorítmicos fundacionales de RRF, Okapi BM25 y *Spreading Activation*:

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
