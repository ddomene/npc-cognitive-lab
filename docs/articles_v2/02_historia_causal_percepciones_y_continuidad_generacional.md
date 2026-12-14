# Artículo V2-02 — Historia Causal, Percepciones Divergentes y Continuidad Generacional en 7 Capas

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Índice de la Serie Científica v2](README.md) · ◀️ [Artículo V2-01: Motor Universal Multiépoca](01_motor_multiepoca_y_topologia_declarativa.md) · ▶️ [Artículo V2-03: Ciencia Autónoma y Sandbox DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · ⏳ [Casos de Estudio Longitudinales (90d → 300a)](estudios_longitudinales/README.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](en/02_historia_causal_percepciones_y_continuidad_generacional.md) · [🇫🇷 Français](fr/02_historia_causal_percepciones_y_continuidad_generacional.md) · [🇩🇪 Deutsch](de/02_historia_causal_percepciones_y_continuidad_generacional.md)
>
> **Serie:** NPC Cognitive Lab v2.0 — Documentación Científica Integral (Artículo **V2-02** de 06)  
> **Módulos auditados:** [`core/world_history.py`](../../core/world_history.py) · [`core/generational_continuity.py`](../../core/generational_continuity.py) · [`core/kinship_engine.py`](../../core/kinship_engine.py) · [`core/conversational_arbiter.py`](../../core/conversational_arbiter.py) · [`core/multiscale_engine.py`](../../core/multiscale_engine.py)  
> **Estado de verificación:** `182/182` tests `pytest` en verde · `all_invariants_ok = true` · Dataset empírico reproducible en [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026` + evaluación LLM en vivo `command-a` / `command-r7b`)

![Portada editorial de V2-02 — Grafo de historia causal, bifurcación de rumores/propaganda y continuidad generacional en siete capas](images/v2_02_portada_historia_causal_y_generaciones.jpg)

---

## Resumen (*Abstract*)

Simular sociedades que perduren durante décadas o siglos exige resolver dos problemas científicos que rara vez se abordan de forma conjunta en agentes generativos: (1) **cómo estructurar la historia emergente como un grafo causal verificable que distinga los hechos objetivos de las percepciones sociales sesgadas** (rumores, propaganda, leyendas) sin colapsar en memoria ni romper enlaces cuando se archivan eventos antiguos; y (2) **qué sobrevive, qué se transforma y qué se pierde cuando fallece un individuo y emerge una nueva generación**.

Este segundo artículo de la **Serie v2** disecciona los dos motores construidos en los Bloques `2`, `12` y `13–18` para resolver ambos retos: [`WorldHistoryEngine`](../../core/world_history.py) y [`GenerationalContinuityEngine`](../../core/generational_continuity.py). El primero registra cada suceso como un nodo [`HistoricalEvent`](../../core/world_history.py#L19-L48) tipado con **36 perfiles epistémicos** en tres bandas de certeza (`hecho_confirmado ≥ 0,80`, `testimonio 0,50–0,79` y `rumor_o_indicio < 0,50`), auto-resolución de bioma, apellidos y testigos presenciales (`actor` vs. `affected` vs. `witness`), enlaces bidireccionales `causes ↔ consequences`, separación estricta **Hecho Objetivo vs. Percepción Social** (`propagate_social_perception()` con impacto real en reputación regional y memoria bi-temporal) y **archivo indexado no destructivo** (`archived_events` + `archived_digests`). El segundo aplica al fallecimiento de cada NPC una **continuidad en 7 capas** (familiar, social, económica según régimen de época `primogeniture` / `equal_split` / `communal_trust`, institucional, cultural, científico-tecnológica e histórica) bajo la regla invariante **HEREDAR ≠ APRENDER** (`skills_auto_cloned_to_heir = False`): los herederos reciben patrimonio, deudas, reputación y cuadernos físicos, pero solo reconstruyen habilidades prácticas mediante estudio activo (`study_inherited_document()`, maestría inicial `24 %`), habilitando pérdida real de saber, variación vocacional autónoma, evolución institucional (`guild → school`), reinterpretación cultural, monumentos con olvido de autoría tras `50` años y relatos familiares en conflicto inyectados en el diálogo vivo.

En la batería empírica oficial de **90 días a 300 años** sobre Aethelgard (`seed=2026`), el grafo crece de `20` eventos (`6` aristas) a **`3 100` eventos (`1 200` activos + `1 900` archivados indexados) y `1 649` aristas causales** manteniendo **`0` aristas rotas**, **`0` contradicciones biográficas** y **`0` clones automáticos de habilidades** a lo largo de **`795` legados procesados**, **`278` variaciones vocacionales**, **`78` documentos físicos**, **`99` reinterpretaciones culturales**, **`12` monumentos (`10` con autoría olvidada, `83,3 %`)** y **`12` relatos familiares en conflicto**. En el diálogo vivo pareado con LLM dual (`command-a` + `command-r7b`), los NPCs integran orgánicamente monumentos, disputas de linaje y tecnologías heredadas a lo largo de tres siglos (`1200 → 1500`), elevando la riqueza léxica (*Type-Token Ratio*) de `0,5484` a **`0,7730` (`+41,0 %`)** y produciendo biografías y genealogías `llm_verified` (como la **Familia Thorne**: `44` vivos, `17` fallecidos, `8` generaciones, `179` eventos) con `grounding_score = 1,00`.

**Palabras clave:** *Historia Causal Emergente, Grafos Acíclicos Dirigidos (DAG), Epistemología Social, Propaganda y Rumores, Continuidad Generacional en 7 Capas, Memoria Colectiva, Monumentos y Olvido Histórico, Herencia Económica, Instituciones como Memoria Externa.*

---

## 1. Motivación Científica: Más Allá del *Log* Plano y del Clon Generacional

Cuando una simulación multi-agente se ejecuta durante unos pocos días simulados —como en *Smallville* [1] o en la Serie v1 de Aethelgard—, un registro cronológico de eventos y una memoria episódica individual bastan para mantener coherencia. Sin embargo, al cruzar la frontera de las generaciones (25, 125 o 300 años), emergen cuatro fallos clásicos documentados en la literatura de simulación social, memoria colectiva e historia computacional [2, 3, 4, 5]:

1. **Registros planos sin estructura causal:** almacenar cadenas de texto como *"Día 15: se aprobó un subsidio"* impide reconstruir *por qué* se votó (una tormenta en la granja que cortó las rutas de harina), *quién* fue protagonista frente a mero testigo presencial, y *qué* efectos diferidos desencadenó (propaganda de una facción mercantil y pérdida de confianza regional). Como formaliza Pearl [6], la causalidad requiere aristas dirigidas explícitas y precondiciones verificables, no simple precedencia temporal.
2. **Colapso entre Verdad del Mundo y Creencia Social:** si un rumor o campaña de propaganda sobreescribe el registro histórico o carece de consecuencias operativas, se pierde la tensión más fértil de la historia humana: la coexistencia entre lo que **realmente ocurrió** y las **versiones distorsionadas** que circulan en una comunidad e influyen en sus decisiones comerciales y políticas [7, 8].
3. **El error del "clon biológico" en la herencia generacional:** muchos simuladores de larga duración simplifican el relevo generacional copiando los atributos, habilidades y creencias del progenitor al hijo. En la evolución cultural humana estudiada por Boyd & Richerson [9] y Henrich [10], **la herencia material y social no equivale al aprendizaje procedimental**: un hijo puede heredar una tahona, un saldo y un cuaderno de recetas, pero si no practica ni estudia activamente, esa técnica se degrada o se extingue; y si decide cambiar de oficio, cuestionar una tradición o vender el taller, genera variación histórica genuina.
4. **Inmortalidad artificial o borrado destructivo del pasado:** o bien los simuladores borran los eventos antiguos de la RAM (rompiendo el árbol causal histórico), o bien cada monumento y tradición permanece inmutable y perfectamente atribuido durante siglos, contradiciendo las dinámicas reales de memoria comunicativa vs. memoria cultural estudiadas por Halbwachs [3], Assmann [4] y Nora [5].

---

## 2. Arquitectura Integrada: `WorldHistoryEngine` + `GenerationalContinuityEngine`

La **Figura 1** presenta el diseño completo de ambos motores y sus contratos exactos de interacción. Obsérvese la dirección del flujo de verdad: **el mundo produce hechos estructurados en `WorldHistoryEngine` y transformaciones reales en `GenerationalContinuityEngine` ANTES de que ningún historiador o LLM los narre**.

![Arquitectura de Historia Causal, Percepciones Divergentes y Continuidad Generacional en 7 Capas](images/v2_02_fig01_arquitectura_historia_y_7_capas.svg)

*Figura 1. Esquema técnico de [`WorldHistoryEngine`](../../core/world_history.py) (arriba: registro tipado en 36 perfiles epistémicos, separación Hecho Objetivo vs. Percepción Social, grafo causal bidireccional y archivo indexado no destructivo) acoplado a [`GenerationalContinuityEngine`](../../core/generational_continuity.py) (abajo: invariante HEREDAR ≠ APRENDER y las 7 capas de continuidad generacional).*

---

## 3. El Grafo Causal de Acontecimientos y la Epistemología de la Evidencia (`core/world_history.py`)

### 3.1. Anatomía de `HistoricalEvent` y los 36 Perfiles Epistémicos

Cada acontecimiento relevante producido por cualquier subsistema (economía, clima, asamblea, parentesco, ciencia, instituciones, cultura, diplomacia) se materializa como un [`HistoricalEvent`](../../core/world_history.py#L19-L48) con identificador monotónico `evt_<tick:06d>_<seq:04d>`. Antes de insertarlo, [`_enrich_context()`](../../core/world_history.py#L70-L105) enriquece automáticamente el registro usando el estado real del `WorldServer`:
- **Resolución de bioma:** si el invocador pasó `region="global"`, resuelve el bioma real desde `ws.locations[location_id].region`.
- **Resolución genealógica de familias:** vincula automáticamente `family_name` de cada participante vivo o dinámico (`ws.kinship.dynamic_npcs`).
- **Separación estricta entre actores y testigos presenciales (PFC §16.3):** captura hasta `4` ocupantes presentes en la sala que **no** participaron en la acción, anotándolos en `evidence["witnesses"]` y `participant_roles[occ] = "witness"` para que el Historiador pueda mencionar quién presenció un hecho **sin atribuirle jamás responsabilidad causal**.

A diferencia de un *log* binario donde todo hecho tiene la misma fiabilidad, [`_DEFAULT_EVENT_PROFILES`](../../core/world_history.py#L110-L147) asigna a **`36` tipos de eventos** una terna epistémica `(sources, certainty, duration_ticks)` que clasifica toda la historia en **tres bandas de certeza** (`hecho_confirmado`, `testimonio`, `rumor_o_indicio`):

| Banda Epistémica | Rango de `certainty` | Ejemplos de `event_type` en `_DEFAULT_EVENT_PROFILES` | Fuentes Primarias Heterogéneas | Duración Típica |
| :--- | :---: | :--- | :--- | :---: |
| **`hecho_confirmado`** | **`0,80 – 1,00`** | `founding` (`0,99`), `monument` (`0,99`), `political_law` (`0,98`), `death_legacy` (`0,98`), `birth` (`0,98`), `invention` (`0,97`), `rule_extension` (`0,98`), `economic_crisis` (`0,94`), `conflict` (`0,85`) | `assembly_record`, `institutional_archive`, `civil_registry`, `market_ledger`, `scientific_trial`, `civic_inscription`, `sandbox_audit` | `1 – 96` ticks |
| **`testimonio`** | **`0,50 – 0,79`** | `society_divergence` (`0,74`), `knowledge_loss` (`0,72`), `cultural_shift` (`0,70`), `crime` (`0,68`), `scandal` (`0,64`) | `witness_testimony`, `oral_tradition`, `community_report`, `trade_caravan_report` | `1 – 96` ticks |
| **`rumor_o_indicio`** | **`< 0,50`** | `family_narrative` (`0,45`), `rumor_indication` (`0,42` propaganda/rumor; `0,38` leyenda) | `oral_tradition`, `family_memory`, `unverified_rumor` | `1 – 12` ticks |

### 3.2. Grafo Causal Bidireccional y Archivo Indexado No Destructivo

Al registrar un evento con `causes=[...]`, [`record_event()`](../../core/world_history.py#L211-L215) actualiza automáticamente la lista inversa `consequences` de cada evento causa —**incluso si dicha causa ya fue movida al archivo histórico**— mediante `self.get_event(cid)`.

Cuando `len(self.event_order)` supera `self.max_events`, el motor nunca destruye el registro: [`_archive_oldest_event()`](../../core/world_history.py#L223-L244) extrae el evento más antiguo de la ventana activa `self.events`, lo preserva íntegramente en `self.archived_events[oldest_id]` y añade un resumen indexado en `self.archived_digests`. Tanto [`trace_causal_ancestry()`](../../core/world_history.py#L399-L428) como [`trace_causal_descendants()`](../../core/world_history.py#L430-L459) ejecutan una búsqueda BFS bidireccional (hasta profundidad `8`) transparente sobre `events ∪ archived_events`:

```mermaid
flowchart TD
    IN["Nuevo suceso (clima / economía / ley / legado / invento)"] --> ENR["_enrich_context() + _DEFAULT_EVENT_PROFILES"]
    ENR --> REC["record_event(): crea evt_TTTTTT_NNNN en self.events"]
    REC --> LINK["Enlace bidireccional causes <-> consequences (vía get_event())"]
    LINK --> CHK{"len(event_order) > max_events ?"}
    CHK -->|"No"| ACT["Permanece en ventana activa self.events"]
    CHK -->|"Sí"| ARCH["_archive_oldest_event()"]
    ARCH --> STORE["Mueve nodo intacto a archived_events + resumen en archived_digests"]
    STORE --> QUERY["trace_causal_ancestry() / descendants() / query_events(include_archived=True)"]
    ACT --> QUERY
    QUERY --> ZERO["Invariante verificado a 300 años: 1 900 archivados · 0 aristas rotas"]
```

### 3.3. Separación Estricta: Hecho Objetivo vs. Percepción Social con Efecto Real

Una contribución clave del Bloque 2 y Bloque 13 es [`propagate_social_perception()`](../../core/world_history.py#L305-L394). Cuando una facción, familia o testigo interpreta sesgadamente un hecho (`distortion_type ∈ {"accurate", "interpretation", "rumor", "propaganda", "legend"}`), el motor realiza **cuatro acciones acopladas sin corromper jamás la verdad objetiva**:

```mermaid
sequenceDiagram
    participant Faction as "Observador (Facción / Familia)"
    participant Hist as "WorldHistoryEngine"
    participant Cont as "GenerationalContinuity"
    participant Cortex as "BiTemporalMemoryStore (Agentes)"
    participant Historian as "WorldHistorian (Solo lectura)"

    Faction->>Hist: propagate_social_perception(event_id, belief, "propaganda", target="Bruno", trust_delta=-0.35)
    Hist->>Hist: record_perception() -> ev.perceptions[observer] (action_summary OBJETIVO INTACTO)
    Hist->>Cont: update_regional_reputation(region="granja", entity="Bruno", delta=-0.35)
    Cont-->>Cont: commercial_bias actualizado en [-0.35, +0.35]
    Hist->>Cortex: assert_fact(Bruno, "alerta_estafa", belief, source="social_transmission", confidence=0.45)
    Hist->>Hist: record_event("rumor_indication", causes=[event_id], certainty=0.42)
    Historian->>Hist: reconstruct_event_dossier(event_id)
    Hist-->>Historian: truth_vs_perceptions { objective_fact, divergent_versions, has_social_distortion=True }
```

De este modo, la propaganda **tiene dientes reales** dentro de la simulación (penaliza la reputación regional de `Bruno` en `granja` con `trust_delta = -0.35`, inyecta una `alerta_estafa` de confianza `0,45` en la memoria bi-temporal de hasta `4` agentes hidratados que afecta precios y contratos, y genera un nodo causal hijo `rumor_indication` de certeza `0,42`), mientras el hecho objetivo (`evt_001440_0003`: *aprobación por 6 votos contra 0 del subsidio de emergencia*) permanece inmutable para auditoría forense.

---

## 4. Continuidad Generacional en 7 Capas: Qué se Hereda, Qué se Aprende y Qué se Pierde

Al fallecer un habitante, [`GenerationalContinuityEngine.process_npc_death_legacy()`](../../core/generational_continuity.py#L506-L835) construye un registro auditable en **siete capas diferenciadas** que articula la transmisión entre generaciones sin recurrir jamás a la clonación artificial del agente fallecido.

### 4.1. Invariante Central (§12.3): HEREDAR ≠ APRENDER

| Dimensión del Personaje | ¿Se hereda automáticamente al morir? | Mecanismo Exacto en `core/generational_continuity.py` | Consecuencia Histórica |
| :--- | :---: | :--- | :--- |
| **Patrimonio monetario** | **Sí** *(según régimen de época)* | `primogeniture` (`100 %` heredero principal) · `equal_split` (reparto equitativo entre todos los herederos vivos) · `communal_trust` (`50 %` a Tesorería Comunal + `50 %` repartido) | Permite comparar concentración de riqueza medieval vs. igualitarismo clásico vs. fondo común orbital |
| **Préstamos, contratos y propiedades** | **Sí** | Traspaso de titularidad en `agency_toolbox.loans` (`deudor`/`acreedor -> primary_heir`), talleres y solares (`LocationSpace.owner_npc`, `BuildablePlot.builder_id`); impago si no hay herederos | Las deudas y bienes raíces persisten entre generaciones; un descendiente puede venderlos voluntariamente (`transfer_or_sell_property()`) |
| **Reputación familiar y red social** | **Sí** | `inherited_reputations[family_name]` + `regional_reputations[region]` (`get_effective_reputation()`, sesgo `[-0,35, +0,35]`) + memoria protegida (`protected_landmark = True`) en hasta `7` allegados | Un linaje arrastra prestigio o estigma comercial y afectivo en la memoria viva de la comunidad |
| **Cuadernos, planos y documentos físicos** | **Sí** *(posesión material)* | `InheritedDocument` cambia `owner_npc` al heredero o queda bajo custodia de `InstitutionalRecord.stored_doc_ids` | Tener un cuaderno en la estantería **no** otorga la receta automáticamente |
| **Habilidades ejecutables (`SkillLibrary`)** | **NO (`skills_auto_cloned_to_heir = False`)** | El heredero o miembro institucional debe invocar [`study_inherited_document()`](../../core/generational_continuity.py#L837-L892), que reconstruye la `ExecutableSkill` con **`mastery_level = 0,24`** (`24 %`) y `times_practiced = 0` | **Pérdida real de conocimiento** (`lost_individual_skills`): si nadie aprendió la técnica en vida ni quedó documentada en un archivo activo, se pierde al morir el maestro |
| **Vocación, facción y tradiciones** | **NO** *(autonomía generacional)* | [`change_generational_vocation()`](../../core/generational_continuity.py#L894-L918), [`change_political_faction()`](../../core/generational_continuity.py#L1017-L1052), [`abandon_cultural_tradition()`](../../core/generational_continuity.py#L983-L1015) y evolución vital `evolve_npc_life_goals()` (`aprendiz → especialista → maestro → patrocinador_referente`) | Los hijos pueden continuar, adaptar o rechazar el oficio, el partido y las costumbres de sus padres |

### 4.2. Instituciones como Memoria Externa, Cultura Viva y Monumentos con Olvido

La **Figura 2** ilustra el ciclo histórico de larga duración que conecta las Capas 4, 5, 6 y 7 a lo largo de varias generaciones en una misma plaza:

![Evolución generacional de monumentos, archivo institucional y olvido de autoría a lo largo de siglos](images/v2_02_monumento_olvido_y_legado.jpg)

*Figura 2. Representación visual del tránsito entre memoria comunicativa y memoria cultural en `GenerationalContinuityEngine`: un monumento recién erigido junto a talleres gremiales (izquierda) acompaña primero la maduración de una escuela-archivo que custodia cuadernos y planos (centro) y permanece en pie siglos después cubierto de musgo (derecha), cuando su autor original ya ha sido olvidado (`author_known = False`) mientras la vida artesanal y técnica prosigue.*

El siguiente diagrama de estados formaliza las transiciones verificables de estos cuatro vehículos de continuidad supra-individual:

```mermaid
stateDiagram-v2
    state "Institución (InstitutionalRecord)" as INST {
        [*] --> GremioOTaller: founded_tick (guild / workshop)
        GremioOTaller --> EscuelaAcademia: >=3 miembros, >=2 docs, >=10 años (evolve_institutions_cycle)
        GremioOTaller --> Disuelta: 0 miembros vivos tras >=15 años
        EscuelaAcademia --> Disuelta: disolución orgánica o crisis
        Disuelta --> ArchivoPerdido: docs sin sucesor ni dueño -> lost_knowledge_records
    }

    state "Monumento (MonumentRecord)" as MON {
        [*] --> AutorRecordado: erect_monument() · author_known=True (certeza 0.99)
        AutorRecordado --> AutorOlvidado: edad >= 50 años (multiscale_engine.py L1253) -> author_known=False
        AutorOlvidado --> DialogoVivo: conversational_arbiter.py L1335 ("pocos recuerdan quién lo levantó")
    }

    state "Práctica Cultural (CulturalPractice)" as CULT {
        [*] --> PracticaActiva: fundacional o birth_emergent_cultural_practice()
        PracticaActiva --> PracticaActiva: reinterpret_practice() cada generación (cultural_shift)
        PracticaActiva --> Extinguida: abandon_cultural_tradition() sin practicantes vivos
    }
```

Los cuatro mecanismos verificados directamente en código son:
1. **Evolución y extinción institucional ([`evolve_institutions_cycle()`](../../core/generational_continuity.py#L452-L504) y [`dissolve_institution()`](../../core/generational_continuity.py#L341-L400)):** un gremio o taller maduro (`≥ 10` años) que acumula `≥ 3` miembros vivos y `≥ 2` documentos custodiados asciende orgánicamente a `kind = "school"` (*Escuela y Gremio*). Inversamente, si una institución fundada durante la simulación pierde todos sus miembros vivos tras `≥ 15` años, se disuelve y **los documentos sin institución sucesora ni propietario privado se pierden definitivamente** (`institutional_archive_loss`).
2. **Cultura viva en transformación ([`birth_emergent_cultural_practice()`](../../core/generational_continuity.py#L1145-L1180) y [`reinterpret_practice()`](../../core/generational_continuity.py#L419-L450)):** las prácticas no son etiquetas estáticas; nacen de inventos o crisis superadas, se reinterpretan causalmente de generación en generación (`previous_meaning → new_meaning`) y pueden extinguirse si los jóvenes las abandonan (`is_extinct = True`).
3. **Monumentos físicos y olvido de autoría ([`erect_monument()`](../../core/generational_continuity.py#L1054-L1092) y [`core/multiscale_engine.py#L1250-L1253`](../../core/multiscale_engine.py#L1250-L1253)):** un monumento se registra con certeza `0,99` (`civic_inscription`), pero tras cruzar el umbral de **`50` años** (`tpy_gen * 50`, dos generaciones), el motor conmuta `m_rec.author_known = False`. A partir de ese instante, el módulo de diálogo vivo ([`core/conversational_arbiter.py#L1335`](../../core/conversational_arbiter.py#L1335)) inyecta automáticamente la cláusula *"*(aunque ya pocos recuerdan quién lo levantó)*"* cuando un ciudadano habla del hito.
4. **Relatos familiares en conflicto ([`record_conflicting_family_narrative()`](../../core/generational_continuity.py#L1094-L1143)):** cualquier linaje puede conservar una memoria oral enfrentada al archivo oficial o a otra familia (`stance ∈ {"heroic_memory", "grievance", "disputed_credit", "counter_official"}`), registrándose simultáneamente como `FamilyNarrativeRecord`, como percepción divergente sobre el evento origen y como evento `family_narrative` de certeza `0,45`.

---

## 5. Validación Empírica Multiescala: De 90 Días a 300 Años en Aethelgard

Para evaluar si esta arquitectura escala sin degradarse ni romper invariantes, ejecutamos la batería oficial [`experiments/v2_aethelgard_longitudinal.py`](../../experiments/v2_aethelgard_longitudinal.py) (`seed=2026`) cubriendo cuatro hitos clave (`CS-01` 90 días, `CS-03` 25 años, `CS-04` 125 años y `CS-05` 300 años con límite de ventana activa `max_events = 1200` para forzar el archivado real). La **Figura 3** sintetiza la curva empírica completa.

![Escalado Empírico Real de 90 Días a 300 Años — Grafo Causal, Archivo y 7 Capas](images/v2_02_fig02_escalado_grafo_causal_y_archivo.svg)

*Figura 3. Datos empíricos 100 % reales de [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`). Panel A: escalado de eventos activos vs. archivados (`1 200 + 1 900 = 3 100` en `CS-05`) y aristas causales (`6 → 1 649`) con `0` aristas rotas. Panel B: acumulación cuantitativa de las 7 capas generacionales y `0` contradicciones biográficas en los 4 horizontes.*

### 5.1. Tabla Comparativa Verificada (90 Días → 300 Años)

| Métrica Verificada (`seed=2026`) | `CS-01` (`90 días`) | `CS-03` (`25 años`, 1 gen.) | `CS-04` (`125 años`, 5 gen.) | `CS-05` (`300 años`, 3 siglos) |
| :--- | :---: | :---: | :---: | :---: |
| **Año calendario final** | `1200` | `1225` | `1325` | `1500` |
| **Población viva / Fallecidos acumulados (`✝`)** | `205` / `0` | `193` / `47` | `218` / `313` | `260` / `795` |
| **Eventos totales (Activos + Archivados)** | `20` (`20 + 0`) | `173` (`173 + 0`) | `1 153` (`1 153 + 0`) | **`3 100` (`1 200 + 1 900`)** |
| **Aristas causales (Ratio enlazado / Rotas)** | `6` (`40,0 %` / **`0`**) | `60` (`41,0 %` / **`0`**) | `582` (`45,8 %` / **`0`**) | **`1 649`** (`42,1 %` / **`0`**) |
| **Bandas epistémicas (Conf. / Testim. / Rumor)** | `18 / 0 / 2` | `164 / 8 / 1` | `1 100 / 48 / 5` | `1 134 / 62 / 4` *(en ventana activa)* |
| **Legados procesados en 7 capas** | `0` | `47` | `313` | **`795`** |
| **Habilidades auto-clonadas (`zero_auto_cloned_skills`)** | **`0` (`True`)** | **`0` (`True`)** | **`0` (`True`)** | **`0` (`True`)** |
| **Variaciones vocacionales autónomas** | `0` | `4` | `97` | **`278`** |
| **Documentos físicos heredados / custodiados** | `0` | `6` | `37` | **`78`** |
| **Prácticas culturales activas / Reinterpretaciones** | `2` / `0` | `4` / `3` | `7` / `23` | **`12` / `99`** |
| **Monumentos erigidos / Con autoría olvidada** | `1` / `0` (`0 %`) | `1` / `0` (`0 %`) | `6` / **`4` (`66,7 %`)** | **`12` / `10` (`83,3 %`)** |
| **Relatos familiares en conflicto** | `1` | `1` | `5` | **`12`** |
| **Contradicciones biográficas** | **`0`** | **`0`** | **`0`** | **`0`** |
| **Acceso del Historiador a evento archivado** | N/A | N/A | N/A | **`True`** (`archived=True`) |

Tres resultados merecen análisis particular:
1. **Estabilidad estructural del grafo causal (`40,0 % – 45,8 %` enlazados, `0` roturas):** incluso cuando `CS-05` archiva `1 900` eventos (el `61,3 %` de la historia tricentenaria), el ratio de trazabilidad causal se mantiene constante y **ninguna de las `1 649` aristas se rompe**, validando el diseño del archivo indexado no destructivo.
2. **Diversificación generacional genuina:** el `35,0 %` de los relevos acumulados a `300` años (`278` variaciones vocacionales sobre `795` legados) corresponde a cambios voluntarios de oficio, lo que evita que la sociedad se congele en castas clonadas del año `1200`.
3. **Curva realista de olvido de monumentos:** en `CS-04` (`125` años), los cuatro monumentos más antiguos (`Arco de la Prensa Fluvial` de `1200` y los hitos de `1225`, `1250` y `1275`) pierden el recuerdo de su autor (`author_known = False`), mientras que los dos recientes (`1300` y `1325`) aún lo conservan (`author_known = True`). A los `300` años (`CS-05`), `10` de los `12` monumentos (`83,3 %`) han cruzado al dominio de la memoria anónima.

---

## 6. Casos Forenses Literales y Validación en Vivo con LLM Dual (`command-a` + `command-r7b`)

Más allá de las cifras agregadas, la **Figura 4** y los extractos literales siguientes demuestran cómo los mecanismos de causalidad, propaganda, dinastías y monumentos se traducen en **trazas históricas y diálogos vivos reales** (tanto en modo determinista como sobre el Enrutador Dual LLM en vivo conectado a FreeLLMAPI).

![Casos Forenses Reales — Dossier §18.2, Dinastía Thorne y Cronología de Olvido de Monumentos](images/v2_02_fig03_dossier_y_dinastia.svg)

*Figura 4. Panel A: reconstrucción exacta del Dossier Causal PFC §18.2 en `CS-01` (`[evt_001440_0001]` + `[evt_001440_0002]` → `[evt_001440_0003]` → `[evt_001442_0004]`), monumento y muestra literal en vivo de `Bruno` (`command-a`). Panel B: árbol real de la `Familia Thorne` (`8` generaciones) y cronología exacta de los `6` monumentos de `CS-04` mostrando el umbral de olvido de `50` años.*

### 6.1. Dossier Causal PFC §18.2 y Diálogo Vivo sobre Monumentos y Disputas (`CS-01`, Año `1200`)

El dossier reconstruido para `[evt_001440_0003]` documenta la cadena completa:
- **Causas directas (`depth = 1`):** `[evt_001440_0001]` (*corte climático en `bosque`: escasez de `madera_roble`*) y `[evt_001440_0002]` (*tormenta en `granja` y `bosque`: escasez de `trigo`, `harina` y `madera_roble`*, certeza `0,94`).
- **Hecho objetivo central (`certainty = 0,98`, `hecho_confirmado`):** `[evt_001440_0003]` — *«Votación legislativa 'Subsidio Comunal de Harina y Grano' (propuesta por Bruno): APROBADA (6 Sí / 0 No / 1 Abst.). Subsidio Comunal de Harina y Grano activado 7 días (-20.0 MP de tesorería, +8 uds de suministro).»*
- **Bifurcación perceptiva (`certainty = 0,42`, `rumor_o_indicio`):** `[evt_001442_0004]` — propaganda de `Facción Mercantil Especuladora` (*«Rumorean que Bruno retuvo sacos de harina durante la tormenta en granja para encarecer el pan»*, `trust_delta = -0,35`).
- **Comparativa en vivo de diálogo histórico (Día 45–90, tras erigir la *Piedra del Granero de Oakhaven* y registrar el relato del *Linaje Miller*):**
  - **Motor Heurístico Determinista (`TTR = 0,5484`):** cita literalmente el monumento (`say_quotes_monument = True`, `whisper_quotes_monument = True`) y la disputa (`say_quotes_dispute = True`): *«En la memoria oral de Linaje Miller aún persiste la disputa frente a official_archive: "Fueron los horneros de la tahona, y no los mercaderes de la plaza, quienes sostuvieron a Oakhaven sin especular."»*
  - **LLM Dual en vivo (`command-a` primario + `command-r7b` secundario, `TTR medio = 0,7730`, `+41,0 %` riqueza léxica):**
    - **Bruno (`command-a | primary`):** *(Bruno se recuesta en su silla, mirando al viajero con una expresión que mezcla orgullo y melancolía)* *«La Piedra del Granero de Oakhaven no es solo un monumento, es un recordatorio de la resistencia de nuestro oficio. En tiempos de escasez, cuando los mercaderes acaparaban el grano para especular, los horneros de la tahona, entre ellos mis antepasados...»*
    - **Hal (`command-r7b | fast`, comentarista secundario en la misma sala):** *«La Piedra del Granero de Oakhaven es un hito que recuerda a Bruno, el padre de Hal. La tormenta de harina es una leyenda que cuenta cómo los horneros de la tahona, entre ellos Hal, han sostenido a Oakhaven...»*
    - **Consolidación nocturna *Dreaming* (`llm_dreaming_synthesis`):** *«La crisis de abastecimiento tras la tormenta reforzó la importancia del legado del Linaje Miller en la defensa de la comunidad frente a la especulación, consolidando la Piedra del Granero...»*

### 6.2. Biografía de Ancestro Fallecido vs. Descendiente con Variación Vocacional (`CS-03`, Año `1225`)

Tras `25` años (`47` fallecimientos procesados), el contraste entre dos biografías verificadas (`grounding = 1,00`) demuestra la continuidad sin clonación:
- **Ancestro fallecido (`Bruno`, `Familia Miller`):** fallece por vejez a los `73` años (`has_legacy = True`, `7` eventos, protagonista en `6`, mero testigo en `0`), dejando tres descendientes vivos (`Gervasio`, `Hal`, `Lia`).
- **Descendiente nacido en la simulación (`Aarón`, `24` años, `llm_verified`, `4` citas `[evt_...]`):**
  > *«Aarón, nacido en el año 1201 `[evt_035040_0003]`, fue descendiente de Clotilde y Kaelen, miembros del Gremio Costurero...»*  
  A pesar de nacer en el `Gremio Costurero`, su oficio adulto verificado es **`Tasador y Gerente de Aduanas`** (estadio `especialista`), confirmando la variación vocacional autónoma. Y al ser entrevistado en vivo en el año `1225` (`command-a`), integra su memoria familiar con los nuevos materiales de su generación: *«De mi familia heredé el temple para coser lonas que resistan cualquier temporal, y en mi oficio, ahora valoramos más las aleaciones nuevas...»*

### 6.3. Dinastía de 8 Generaciones (`CS-04`, Año `1325`) y Memoria Tricentenaria (`CS-05`, Año `1500`)

- **Dinastía destacada en `CS-04` — `Familia Thorne`:** `44` miembros vivos, `17` fallecidos (`✝`), **`8` generaciones documentadas** desde los fundadores `Ronald` y `Remedios` (Gen 1) pasando por `Jarek`, `Nalia` y `Braulio` (Gen 2) hasta los descendientes de `1325`, con `179` eventos verificables y una genealogía `llm_verified` que enlaza `14` citas `[evt_...]` exactas (como `Pau [evt_4134720_1061]` y `Hugo [evt_4134720_1065]` alcanzando su nuevo estadio vital en `1318`).
- **Diálogo vivo 300 años después (`CS-05`, Año `1500`, `Gael 276` vía `command-a`):**
  > *(Gael 276, con las manos enharinadas, se apoya...)* *«Los inventos son como el pan: cada generación añade su toque, pero la esencia sigue siendo la misma. Los monumentos, en cambio, son como el gres marino...»*  
  Tres siglos después del panadero fundacional `Bruno`, un nuevo hornero mantiene viva la voz artesanal de su oficio mientras alude a materiales emergentes y monumentos antiguos cuya autoría original ya pertenece al olvido histórico (`10/12` monumentos olvidados).

---

## 7. Límites Conocidos y Conexión con los Artículos Siguientes

1. **Tope de resúmenes de archivo (`archived_digests`):** mientras `self.archived_events` conserva el 100 % de los eventos archivados íntegros en memoria y SQLite (permitiendo `0` aristas rotas incluso tras `1 900` archivados), el índice rápido `self.archived_digests` mantiene una ventana deslizante de los `2 000` digests más recientes (`core/world_history.py#L243-L244`) para contener el peso JSON de las respuestas ligeras de API; en simulaciones milenarias (`> 5 000` años) convendrá paginar `archived_events` directamente bajo consulta SQLite indexada.
2. **Umbral fijo de olvido de autoría (`50` años):** actualmente el paso de `author_known = True` a `False` utiliza un umbral determinista de dos generaciones (`50` años) uniforme; una extensión natural consistirá en modular ese umbral según la presencia de archivos institucionales activos (imprenta o biblioteca preservando la atribución más tiempo que la tradición exclusivamente oral).
3. **Puente hacia V2-03, V2-05 y los Casos Longitudinales:**
   - En **[V2-03](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md)** vemos cómo la Capa 6 (*documentos heredados y pérdida de saber*) se enlaza directamente con la ciencia autónoma, los inventos composables, el redescubrimiento técnico y el sandbox DSL.
   - En **[V2-05](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** diseccionamos cómo el **Historiador del Mundo (§16)** consume este grafo causal en estricto modo solo lectura y aplica su *Fact-Checking Gate* matemático (`14/14` crónicas `llm_verified` aprobadas con `grounding = 1,00`).
   - En **[CS-03](estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md)** y **[CS-04](estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)** analizamos en detalle las series quinquenales y generacionales completas sobre Aethelgard.

---

## 8. Referencias Bibliográficas, Código Fuente y Datasets

### 8.1. Literatura Científica y Técnica

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* UIST 2023 / arXiv:2304.03442. https://arxiv.org/abs/2304.03442
2. **Turchin, P., Currie, T. E., Whitehouse, H., François, P., Feeney, K., Mullins, D., Hoyer, D., et al. (2018).** *Quantitative Historical Analysis Uncovers a Single Dimension of Complexity That Structures Global Variation in Human Social Organization (Seshat Global History Databank).* PNAS, 115(2), E144–E151. https://doi.org/10.1073/pnas.1708800115
3. **Halbwachs, M. (1950 / 1992).** *On Collective Memory* (Ed. y trad. L. A. Coser). University of Chicago Press.
4. **Assmann, J. (2008).** *Communicative and Cultural Memory.* In A. Erll & A. Nünning (Eds.), *Cultural Memory Studies: An International and Interdisciplinary Handbook* (pp. 109–118). De Gruyter. https://doi.org/10.1515/9783110207262.2.109
5. **Nora, P. (1989).** *Between Memory and History: Les Lieux de Mémoire.* Representations, 26, 7–24. https://doi.org/10.2307/2928520
6. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2.ª ed.). Cambridge University Press. https://doi.org/10.1017/CBO9780511803161
7. **Vosoughi, S., Roy, D., & Aral, S. (2018).** *The Spread of True and False News Online.* Science, 359(6380), 1146–1151. https://doi.org/10.1126/science.aap9559
8. **Bikhchandani, S., Hirshleifer, D., & Welch, I. (1992).** *A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades.* Journal of Political Economy, 100(5), 992–1026. https://doi.org/10.1086/261849
9. **Boyd, R., & Richerson, P. J. (1985).** *Culture and the Evolutionary Process.* University of Chicago Press.
10. **Henrich, J. (2004).** *Demography and Cultural Evolution: How Adaptive Cultural Processes Can Produce Maladaptive Losses — The Tasmanian Case.* American Antiquity, 69(2), 197–214. https://doi.org/10.2307/4128416
11. **North, D. C. (1990).** *Institutions, Institutional Change and Economic Performance.* Cambridge University Press. https://doi.org/10.1017/CBO9780511808678
12. **Ostrom, E. (2005).** *Understanding Institutional Diversity.* Princeton University Press. https://doi.org/10.2307/j.ctt7s7wm
13. **Piketty, T. (2014).** *Capital in the Twenty-First Century.* Harvard University Press. *(Referencia comparativa sobre regímenes de herencia `primogeniture` vs. `equal_split` y distribución patrimonial intergeneracional.)*
14. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
15. **Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025).** *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956. https://arxiv.org/abs/2501.13956
16. **Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025).** *A-MEM: Agentic Memory for LLM Agents.* arXiv:2502.12110. https://arxiv.org/abs/2502.12110
17. **Sunstein, C. R. (2014).** *On Rumors: How Falsehoods Spread, Why We Believe Them, and What Can Be Done.* Princeton University Press.
18. **Grimm, V., Railsback, S. F., Vincenot, C. E., et al. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models.* JASSS, 23(2), 7. https://doi.org/10.18564/jasss.4259
19. **Mian et al. (2026).** *LLM-Based NPCs in Video Games: A Systematic Mapping Study.* arXiv:2611.05427. https://arxiv.org/abs/2611.05427

### 8.2. Trazabilidad Directa al Código Fuente, Tests y Datasets del Laboratorio

- **Motor de Historia Causal y Percepciones:** [`core/world_history.py`](../../core/world_history.py) (`HistoricalEvent`, `WorldHistoryEngine`, `_enrich_context`, `_DEFAULT_EVENT_PROFILES`, `record_event`, `_archive_oldest_event`, `link_causal_chain`, `record_perception`, `propagate_social_perception`, `trace_causal_ancestry`, `trace_causal_descendants`, `query_events`).
- **Motor de Continuidad Generacional en 7 Capas:** [`core/generational_continuity.py`](../../core/generational_continuity.py) (`InheritedDocument`, `InstitutionalRecord`, `CulturalPractice`, `MonumentRecord`, `FamilyNarrativeRecord`, `GenerationalContinuityEngine`, `process_npc_death_legacy`, `study_inherited_document`, `evolve_institutions_cycle`, `dissolve_institution`, `reinterpret_practice`, `birth_emergent_cultural_practice`, `erect_monument`, `record_conflicting_family_narrative`, `change_generational_vocation`, `transfer_or_sell_property`, `abandon_cultural_tradition`, `change_political_faction`).
- **Envejecimiento de Monumentos y Diálogo Histórico Vivo:** [`core/multiscale_engine.py#L1239-L1269`](../../core/multiscale_engine.py#L1239-L1269) (`author_known = False` a `≥ 50` años en `L1253`), [`core/conversational_arbiter.py#L1325-L1350`](../../core/conversational_arbiter.py#L1325-L1350) (inyección de monumentos y relatos en disputa en `/say` y `/whisper`), [`core/kinship_engine.py`](../../core/kinship_engine.py) y [`memory/bi_temporal.py`](../../memory/bi_temporal.py).
- **Endpoints API REST de Historia y Continuidad:** [`core/api_routes.py`](../../core/api_routes.py) (`GET /api/v2/history`, `GET /api/v2/continuity`, `GET /api/v2/historian/event`, `GET /api/v2/chronicle`).
- **Batería Experimental y Dataset Empírico Verificado:** [`experiments/v2_aethelgard_longitudinal.py`](../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json).
- **Suites de Tests Automatizados:** [`tests/test_bloque2_history_continuity.py`](../../tests/test_bloque2_history_continuity.py), [`tests/test_bloque12_emergent_history.py`](../../tests/test_bloque12_emergent_history.py), [`tests/test_bloque13_pfc_complete.py`](../../tests/test_bloque13_pfc_complete.py), [`tests/test_bloque16_pfc_100_closure.py`](../../tests/test_bloque16_pfc_100_closure.py), [`tests/test_bloque17_product_polish.py`](../../tests/test_bloque17_product_polish.py).
- **Artículos relacionados:** [Artículo V2-01 — Motor Universal Multiépoca y Topología 100 % Declarativa](01_motor_multiepoca_y_topologia_declarativa.md) · [Artículo 05 (Serie v1) — Sociedad Emergente, Parentesco y Secretos ToM](../articles/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md).

---

[⬅️ V2-01: Motor Universal Multiépoca](01_motor_multiepoca_y_topologia_declarativa.md) · [🏠 Índice Serie V2](README.md) · [▶️ V2-03: Ciencia Autónoma y Sandbox DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [⏳ Estudios Longitudinales](estudios_longitudinales/README.md) · [📚 README Principal](../../README.md)
