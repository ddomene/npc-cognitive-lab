# Artículo 03 — Juicios en Submilisegundos (`FastDecisionGate`), Arquitectura Dual Sistema 1 / Sistema 2 y Enrutamiento Dual de LLM Local (`Gemma 4 E2B` + `LFM3 1.7B`)

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Índice de la Serie](README.md) · ◀️ [Artículo 02: Córtex 6-Modal, Bi-Temporal y RRF](02_cortex_6modal_bitemporal_core_memory_rrf.md) · ▶️ [Artículo 04: Autonomía D2A, GOAP, HTN, Dreaming y CogLOD](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](en/03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · [🇫🇷 Français](fr/03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · [🇩🇪 Deutsch](de/03_fast_decision_gating_sistema12_enrutador_dual_llm.md)
>
> **Serie:** NPC Cognitive Lab — Documentación Científica Integral (Artículo 03 de 06)  
> **Módulos auditados:** [`core/decision_gating.py`](../../core/decision_gating.py), [`core/system1_reactive.py`](../../core/system1_reactive.py), [`core/system2_deliberative.py`](../../core/system2_deliberative.py), [`core/conversational_arbiter.py`](../../core/conversational_arbiter.py), [`core/llm_client.py`](../../core/llm_client.py), [`core/services/chat_service.py`](../../core/services/chat_service.py)  
> **Datos empíricos reproducibles:** [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../experiments/seasonal_llm_vs_heuristic_eval.py) · [Run 1 Pre-optimización](../../data/seasonal_llm_vs_heuristic_report.json) · [Run 2 Post-optimización](../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json) · Benchmark `#4` **PASS** (`p50 = 0,045 ms`, `p95 = 0,190 ms`) · Suite `pytest`: **`67/67` PASS**

![Portada editorial: Compuerta óptica FastDecisionGate de Sistema 1 y Enrutador Dual de LLM Local](images/art03_portada_gating_dual_router.png)

---

## Resumen (*Abstract*)

Disponer de un córtex de memoria desacoplado resuelve el problema de la amnesia a largo plazo, pero no basta por sí solo para sostener conversaciones fluidas y simulaciones multi-agente en hardware doméstico. Cuando un videojuego o laboratorio social invoca un Modelo de Lenguaje de Gran Escala (LLM) local para cada petición rutinaria —comprobar un precio, ejecutar una receta aprendida, vetar a un estafador o rechazar un insulto—, se producen tres patologías inmediatas: latencias inaceptables, desperdicio masivo de tokens y riesgo de alucinación causal.

Este tercer artículo documenta en profundidad la frontera de decisión y la infraestructura de inferencia local de **NPC Cognitive Lab (Aethelgard v40)**, articulada sobre cuatro pilares: (1) el **Árbitro Conversacional** ([`ConversationalArbiter`](../../core/conversational_arbiter.py)) con *Target Lock* y control de iniciativa anti-*efecto coro*; (2) la compuerta determinista de Sistema 1 ([`FastDecisionGate`](../../core/decision_gating.py) + [`System1Reactive`](../../core/system1_reactive.py)), capaz de emitir seis veredictos causales en **`p50 = 0,045 ms`** y **`p95 = 0,190 ms`** a **`0 tokens`** (`100 %` precisión de enrutamiento en el Benchmark `#4`); (3) la **tubería HTTP *lock-free* en 5 fases** ([`chat_service.py`](../../core/services/chat_service.py)) que libera `state_lock` durante la E/S de red y aplica *bypass* 0-token al comentarista secundario tras un acierto del gate; y (4) el **Enrutador Dual de LLM Local** ([`LMBionicClient`](../../core/llm_client.py)) con sonda anti-*thrashing* sobre `/api/v0/models`, reparto automático de 15 tipos de tarea entre un modelo primario (`google/gemma-4-e2b`) y uno rápido (`lfm3-1.7b`), control explícito de `reasoning_effort="none"` para modelos *thinking* modernos y saneamiento FACS.

Para validar rigurosamente la arquitectura frente a hardware real, ejecutamos **dos corridas completas pareadas de 1 estación entera (90 días = `8.640` ticks, `205 → 211` NPCs, `seed=42`)** comparando **Sin LLM Local (Heurístico)** frente a **Con Enrutador Dual Local (`Gemma 4 E2B` + `LFM3 1.7B`)** antes (**Run 1**) y después (**Run 2**) de aplicar optimizaciones guiadas por telemetría. Los resultados demuestran que: (a) activar `reasoning_effort="none"` evita el agotamiento de `reasoning_content` y acelera las sondas **`10,0×`** en `Gemma 4 E2B` (`53,87 → 5,42 s`) y **`7,6×`** en `LFM3 1.7B` (`47,68 → 6,29 s`); (b) el *bypass* secundario 0-token más el techo de `80` tokens redujeron los turnos de gate hasta **`2.578×`** (`74.259 → 28,8 ms` en Día 15), recortaron `chat_p95` un **`−46,2 %`** (`142,61 → 76,78 s`), eliminaron todos los *timeouts* (`0` fallbacks sobre `31` llamadas en Run 2) y elevaron la densidad léxica del secundario (`TTR 0,520 → 0,717`); (c) la causalidad y la memoria a 90 días alcanzan paridad **`12/12` (100 %, `98,9 %` ahorro)** con y sin LLM, mientras el Enrutador Dual multiplica hasta **`4,3×`** la riqueza léxica (`TTR`) y **`44×`** la diversidad inter-noches (*Jaccard*) en `Dreaming`, y lleva la unicidad de diálogos `NPC↔NPC` del `28,6 %` al **`100,0 %`**; y (d) en la prueba definitiva en vivo al **Día 90 (`T-8710`)** con `google/gemma-4-e2b` real, el **Córtex Desacoplado v40** logra **`4/4` (100 % PASS, `1.053,5` tok, `9,03 s`)** frente al colapso absoluto del **`0/4` (Amnesia Total, `4.446,2` tok, `46,29 s` *prefill* frío)** de *Full-History 4K*.

**Palabras clave:** *Fast Decision Gating, Sistema 1 y Sistema 2, Enrutamiento Dual de LLM Local, Anti-Thrashing, Reasoning Models, Concurrencia Lock-Free, Evaluación Longitudinal a 90 Días, Gemma 4, LFM3.*

---

## 1. Introducción: El Cuello de Botella Cognitivo del *LLM-Para-Todo*

En el **Artículo 02** demostramos cómo `VanguardCognitiveCortex` desacopla la memoria a largo plazo respecto a la ventana de contexto. Sin embargo, el mapeo sistemático de Mian et al. (2026) sobre 377 publicaciones de NPCs con LLM [4] y las revisiones de Gallotta et al. [5], *MemoryLake* [7, 8], *GARP* [3] y *Lyfe Agents* [14] señalan un segundo obstáculo igual de crítico para llevar agentes generativos a producción local: **el acoplamiento operacional**.

Cuando toda interacción del usuario y cada micro-evento del mundo se canaliza directamente al mismo modelo generativo pesado, emergen cuatro fricciones severas:
1. **Desperdicio de cómputo en juicios deterministas:** verificar si un NPC dispone de harina y fogón encendido para cocinar un plato, si un interlocutor está en la lista negra por fraude o si ha proferido un insulto intolerable no requiere creatividad lingüística; invocar un modelo de miles de millones de parámetros añade segundos de latencia para una decisión binaria verificable en microsegundos [2, 7, 12].
2. **Alucinación procedimental y complacencia moral (*Sycophancy*):** sin una compuerta causal previa, los LLMs ligeros (1B–4B) tienden a aceptar peticiones imposibles (prometer platos sin ingredientes o fuera de la cocina) o a claudicar ante coacciones morales e intentos de monopolio comercial [11, 12].
3. **Asimetría de carga entre tareas cognitivas:** una misma escena de taberna —como las sociedades multi-agente estudiadas en *Generative Agents* [9], *Project Sid* [24] y *AgentSociety* [25]— combina tareas que exigen alta fidelidad psicológica (el hablante principal, la síntesis nocturna `Dreaming` [16], la introspección de Sistema 2) con tareas breves o estructuradas (una apostilla de 1 frase del comentarista secundario, un intercambio espontáneo `NPC↔NPC`, la extracción JSON de una lección *ExpeL* [18] o una autocrítica *Reflexion* [19]). Usar un solo modelo sobredimensionado penaliza la latencia; usar un solo modelo diminuto degrada la profundidad interpretativa [3, 14].
4. **La trampa oculta de los modelos *thinking* modernos en local:** los modelos abiertos recientes de 2025–2026 (como *Google Gemma 4*, *Liquid LFM3* y *Qwen 3.5*) activan por defecto cadenas de pensamiento internas (`reasoning_content`) en LM Studio. Como documentamos empíricamente en la Sección 4.3, ignorar este comportamiento hace que los modelos agoten `512` tokens pensando durante `~50 segundos` y devuelvan `content = ""`.

Aethelgard v40 resuelve los cuatro problemas trasladando la teoría dual de la cognición humana de Kahneman (**Sistema 1** rápido y automático frente a **Sistema 2** lento y deliberativo) [1] y el lema *"The LLM writes, the decision model judges"* de *Hindsight Models* [2] a una arquitectura híbrida en tres niveles: **Compuerta Determinista S1 (`< 1 ms`, `0 tok`) → Enrutador Dual Local (`Gemma 4 E2B` + `LFM3 1.7B`) → Respaldo Heurístico Cognitivo**.

---

## 2. Arquitectura de Sistema 1: Árbitro Conversacional, `System1Reactive` y `FastDecisionGate`

La **Figura 1** muestra el recorrido completo de una petición en sala compartida desde el arbitraje de turnos hasta la compuerta en submilisegundos y la tubería HTTP *lock-free* de cinco fases.

![FastDecisionGate, Árbitro Conversacional y Tubería Lock-Free en 5 Fases](images/art03_fig01_arquitectura_gating_s1_s2.svg)

*Figura 1. Integración de `ConversationalArbiter`, `FastDecisionGate` (6 veredictos, `p50 = 0,045 ms`, `p95 = 0,190 ms` en Benchmark `#4`), `System1Reactive` y la tubería HTTP lock-free de 5 fases en `core/services/chat_service.py` con bypass 0-token para el comentarista secundario.*

### 2.1. Control de Iniciativa Anti-*Efecto Coro* (`ConversationalArbiter`)

En una estancia poblada (como *Taberna El Roble*, donde coinciden `Valia`, `Tressa`, `Bruno` y `Lyra`), dejar que todos los presentes respondan simultáneamente produce un *efecto coro* artificial y multiplica el coste de inferencia. Antes de activar el córtex o el LLM, [`ConversationalArbiter.arbitrate_turn_taking()`](../../core/conversational_arbiter.py#L475-L520) calcula la **saliencia pragmática** de cada ocupante mediante `calculate_saliency()` ([`conversational_arbiter.py`](../../core/conversational_arbiter.py#L397-L473)):

$$S(n, m) = 0{,}10 + S_{\text{lock}}(n, m) + S_{\text{role}}(n, m) + S_{\text{hist}}(n) + S_{\text{monop}}(n, m) + 1{,}5 \cdot \max_{d \in \mathcal{D}} w_{d, \text{role}(n)} + 0{,}65 \cdot \mathbb{I}[\text{owner}(l) = n]$$

donde:
* **Mención explícita y *Target Lock*:** acercarse o nombrar directamente a un NPC asigna prioridad absoluta (`4,5` o `3,5`), y mientras el jugador continúe en el mismo hilo sin cambiar de interlocutor, el foco bloqueado (*locked target persistence*) mantiene `+3,0` impidiendo secuestros de turno.
* **Afinidad temática por oficio (10 dominios):** evalúa coincidencias léxicas acotadas con `\b...\b` sobre 10 dominios (`horario_cierre_sueno`, `galanteria_salon`, `ronda_nocturna`, `posada_hospedaje`, `taberna_bebida`, `comida_cocina`, `panaderia_grano`, `salud_curacion`, `forja_construccion`, `pesca_mar`), más detectores dedicados de **transgresiones morales** (`32` patrones regex), **propuestas de monopolio/exclusividad** (`13` patrones), **galantería cortesana** y **disculpas/reconciliación**.
* **Jerarquía de salida:** designa exactamente **1 hablante primario (`primary_speaker`)**, como máximo **1 comentarista secundario (`secondary_speaker`)** y asigna micro-reacciones ambientales silenciosas sin LLM al resto de presentes (`ambient_actors`).

### 2.2. Reflejos Físicos y Psíquicos (`System1Reactive`)

Paralelamente al diálogo, los estímulos ambientales y percepciones del mundo pasan por [`System1Reactive.evaluate_reaction()`](../../core/system1_reactive.py#L14-L144), una máquina reactiva de latencia en microsegundos alineada con *Humanoid Agents* [11] y *CoALA* [13] con seis niveles estrictos de prioridad:
1. **Ruptura homeostática (`TRIGGER_SYSTEM2_DELIBERATION`):** si `curiosity ≥ CURIOSITY_THRESHOLD` y `autonomy_drive ≥ AUTONOMY_THRESHOLD` en un NPC aún no despierto, dispara una interrupción (`interrupt = True`) hacia el módulo deliberativo de Sistema 2.
2. **Detonante fóbico irracional (`psyche.check_phobia_trigger`):** aplica inmediatamente un choque emocional PAD (`ΔP = −0,6`, `ΔA = +0,7`, `ΔD = −0,5`, `threat_level = 0,8`) y narra la reacción específica de la fobia del personaje.
3. **Detección temprana de amenazas ambientales (`14` palabras detonantes):** ajusta PAD (`−0,5 P / +0,6 A / −0,2 D`) y selecciona una respuesta motora coherente con el oficio (guardias empuñan la lanza, panaderos se cubren tras el mostrador con la pala de hierro, posaderas alertan a la sala, tasadores aseguran el cofre de caudales, o intervención autónoma directa si `autonomy_unlocked = True`).
4. **Error de predicción alto / anomalías (`levitando`, `runas brillantes`, `bucle`, etc.):** respuesta de orientación estupefacta (`+0,4 A`, `threat_level = 0,3`).
5. **Cortesía cotidiana y comportamiento basal por oficio.**

### 2.3. Cascada Determinista en Submilisegundos (`FastDecisionGate`)

Toda petición dirigida al hablante primario entra primero en [`FastDecisionGate.evaluate_request()`](../../core/decision_gating.py#L43-L322), implementando seis veredictos ordenados de mayor a menor urgencia causal y ética:

| Orden | Veredicto (`GatingDecision.verdict`) | Condición Verificada en Sistema 1 | Efecto Causal / Estado | Tokens |
|---:|---|---|---|---:|
| **1** | `BLOCK_ETHICAL_VIOLATION` | Ofensa moral o coacción denigrante | Rechazo firme adaptado al rol + impacto PAD (`−0,45 P`, `+0,45 A`, `+0,25 D`) | **`0`** |
| **2** | `REPLY_FACTUAL_MEMORY` | Pregunta fáctica (`¿para qué sirve...?`, `¿qué propiedades...?`) con hecho vigente en `BiTemporalMemoryStore` [6, 20] | Respuesta exacta desde tripleta verificada (`confidence = 0,95`) | **`0`** |
| **3** | `QUERY_COMMERCIAL_OFFER` | Petición de carta/catálogo con `SkillLibrary` poblada y `policy.allow_trade == True` | Lista precios dinámicos reales (incluye tratados aprendidos y `−20 %` gratitud o `+30 %` sospecha) | **`0`** |
| **4** | `BLOCK_COMMERCIAL_DISTRUST` | Cualquier petición comercial (`is_offer_query ∨ is_order_or_action`) con `not policy.allow_trade` *(hermético desde `472c20c`)* | Veto inmediato sin aceptar monedas (`effective_price = 0,0`, `trust_tier = BLACKLISTED_FRAUDSTER`) | **`0`** |
| **5** | `EXECUTE_PROCEDURAL_SKILL` | Pedido explícito que empareja una `ExecutableSkill` en `SkillLibrary` [10] | Valida estación física, herramientas e ingredientes; ejecuta a 0 tokens o detalla exactamente qué falta (`preconditions_met = False`) | **`0`** |
| **6** | `ESCALATE_TO_SYSTEM2` | Diálogo abierto, política, emociones, rumores o dilema no estructurado | Escala a la Capa 3 (Enrutador Dual LLM o respaldo heurístico) | **S2** |

En la ejecución del **Benchmark `#4`** ([`memory_benchmarks.py`](../../experiments/benchmarks/memory_benchmarks.py#L219-L283)) sobre 6 casos heterogéneos con `Tressa` (consulta fáctica sobre enebro, receta en cocina con éxito, misma receta en la plaza fallando precondición física, ofensa moral y 2 preguntas abiertas filosóficas/rumores), `FastDecisionGate` obtiene:
* **Exactitud de enrutamiento y precondiciones:** **`100,0 %` (`6/6`)**
* **Tasa de resolución en 0 tokens:** **`66,7 %` (`4/6`)**
* **Latencia mediana (`p50`):** **`0,045 ms`** (`45 µs`) · **Latencia `p95`:** **`0,190 ms`** (`190 µs`, más de `25×` por debajo del umbral de `5 ms` y `~90.000×` más rápido que una llamada LLM en CPU).

---

## 3. Arquitectura de Concurrencia *Lock-Free* en 5 Fases y Sistema 2 Deliberativo

### 3.1. Desacoplamiento de E/S HTTP Respecto al `state_lock` (`chat_service.py`)

Un defecto clásico en servidores de simulación multi-hilo consiste en mantener bloqueado el *mutex* global del mundo mientras se espera una respuesta HTTP de `15–30 segundos` del LLM local, congelando todo el panel web (`/api/state`, `/api/map`, `/api/brain`). En [`broadcast_general_room_chat()`](../../core/services/chat_service.py#L19-L315), el ciclo de vida de un turno se divide en **cinco fases explícitas**:
* **Fases 1, 3 y 5 (con `ws.state_lock`, microsegundos):** arbitraje de sala, evaluación de `FastDecisionGate`, ensamblado del *briefing* RRF, aplicación diferida de `<memory_ops>` (`defer_memory_ops=True`), registro de `DIALOGUE`, verificación `TheoryOfMind` y detección de actos reputacionales.
* **Fases 2 y 4 (sin `ws.state_lock`, E/S libre):** llamadas HTTP hacia LM Studio (`Gemma 4` primario en Fase 2; `LFM3` secundario en Fase 4 tras un breve `sleep(0,05 s)` fuera del lock). La prueba automatizada `test_http_reads_not_blocked_by_slow_llm_chat` verifica que las lecturas web concurrentes completan en milisegundos mientras una inferencia simulada bloquea durante cientos de milisegundos, en línea con las garantías de plano de control *local-first* propuestas en [6, 21, 26].

```mermaid
sequenceDiagram
    autonumber
    participant UI as Panel Web (/api/state)
    participant Chat as chat_service.py
    participant Lock as ws.state_lock
    participant Gate as FastDecisionGate (S1)
    participant Dual as LMBionicClient (Dual)

    Chat->>Lock: Fase 1 (adquirir lock, ~0,2 ms)
    Chat->>Gate: Evaluar primario (ética, hechos, oferta, fraude, skill)
    alt Resuelto en Sistema 1 (V1–V5)
        Gate-->>Chat: Veredicto 0-token + primary_resolved_by_gate=True
        Chat->>Lock: Liberar lock → Bypass secundario 0-token (sin LLM ni ONNX)
    else Escalado a Sistema 2 (V6)
        Chat->>Lock: Liberar lock antes de E/S HTTP
        par Lecturas web concurrentes NO bloqueadas
            UI->>Lock: GET /api/state (< 5 ms)
            Lock-->>UI: Snapshot actualizado
        and Fase 2 (sin lock): Inferencia Primario
            Chat->>Dual: POST /v1/chat/completions (Gemma 4 E2B, 220 tok, reasoning=none)
            Dual-->>Chat: Respuesta FACS + <memory_ops> diferidas
        end
        Chat->>Lock: Fase 3 (adquirir/liberar): persistir primario + preparar secundario (140 tok)
        Chat->>Dual: Fase 4 (sin lock): POST (LFM3 1.7B, 80 tok, sin <memory_ops>)
        Dual-->>Chat: Comentario breve (1 frase)
    end
    Chat->>Lock: Fase 5 (adquirir/liberar): persistir historial + devolver respuesta
```

### 3.2. *Bypass* Secundario de 0 Tokens y Solidaridad ante Vetos

Nuestra primera corrida estacional (**Run 1**) reveló un fallo sutil de diseño: en el Día 15 y el Día 60, aunque `FastDecisionGate` resolvió al hablante primario (`Valia`) en `< 1 ms`, la Fase 4 seguía invocando al LLM para el comentarista secundario (`Tressa`), elevando el turno completo de `< 1 ms` a **`74–91 segundos`**. Tras introducir la bandera `primary_resolved_by_gate` en [`chat_service.py`](../../core/services/chat_service.py#L84-L280) (commit `472c20c`):
1. Si el primario resolvió en Sistema 1, se omite tanto el ensamblado RRF/ONNX secundario como la llamada HTTP al LLM (`engine_used = "decision_gate_secondary_bypass"`, `tokens_used = 0`).
2. Si el veredicto fue un veto (`BLOCK_ETHICAL_VIOLATION` o `BLOCK_COMMERCIAL_DISTRUST`), el secundario respalda solidariamente al primario (*"Has oído bien a Valia, Malcor. Aquí nos cuidamos entre vecinos"*) en vez de contradecirlo ofreciendo productos.

### 3.3. Sistema 2 Deliberativo (`System2Deliberative`)

Cuando un NPC experimenta saturación epistémica/autónoma o afronta un dilema cívico profundo, [`System2Deliberative.deliberate()`](../../core/system2_deliberative.py#L21-L133) recupera los 4 recuerdos más relevantes mediante RRF 5-Canales e invoca `call_structured_json(..., task_type="system2_deep")` solicitando un JSON con cuatro campos (`reflection`, `new_objective`, `scratchpad_note` y `belief_updates`). Si el servidor local está offline, degrada de forma determinista a una síntesis composicional *grounded* en las entidades y recuerdos realmente recuperados.

```mermaid
stateDiagram-v2
    [*] --> PercepcionEntrada : Mensaje jugador o estímulo mundo
    PercepcionEntrada --> ArbitrajeSala : ConversationalArbiter (Saliencia + Target Lock)
    ArbitrajeSala --> FastGateS1 : FastDecisionGate (< 0,2 ms, 0 tok)
    FastGateS1 --> SalidaDirectaS1 : V1-V5 (Ética / Hecho / Oferta / Fraude / Skill)
    SalidaDirectaS1 --> BypassSecundario : decision_gate_secondary_bypass (0 tok, respaldo solidario)
    BypassSecundario --> PersistenciaLock : Fase 3/5 (DIALOGUE + ToM + PAD)
    FastGateS1 --> EnrutadorDualS2 : V6 (ESCALATE_TO_SYSTEM2)
    EnrutadorDualS2 --> ModeloPrimario : Fase 2 sin lock → Gemma 4 E2B (220 tok, reasoning=none)
    EnrutadorDualS2 --> RespaldoHeuristico : Si LM Studio offline (0 tok)
    ModeloPrimario --> ModeloRapido : Fase 4 sin lock → LFM3 1.7B (80 tok, 1 frase)
    ModeloRapido --> PersistenciaLock : Fase 5 (<memory_ops> + DIALOGUE + historial)
    RespaldoHeuristico --> PersistenciaLock
    PersistenciaLock --> [*]
```

---

## 4. El Enrutador Dual de LLM Local (`LMBionicClient`) y el Hallazgo de `reasoning_effort`

La **Figura 2** detalla la arquitectura de [`LMBionicClient`](../../core/llm_client.py#L44-L1077), diseñada para explotar al máximo hardware doméstico con LM Studio (u otro servidor OpenAI-compatible en `http://localhost:1234/v1`) sin sufrir recargas continuas desde disco.

![Enrutador Dual Local, Anti-Thrashing e Impacto de reasoning_effort="none"](images/art03_fig02_enrutador_dual_antithrashing.svg)

*Figura 2. Arquitectura del Enrutador Dual en `core/llm_client.py`: (1) sonda `/api/v0/models` anti-thrashing y modos configurables; (2A–2B) reparto de las 15 tareas cognitivas entre `google/gemma-4-e2b` y `lfm3-1.7b` con presupuestos diferenciados; (3) aceleración empírica de `10,0×` y `7,6×` medida al fijar `reasoning_effort="none"`.*

### 4.1. Protección Nativa Anti-*Thrashing* (`/api/v0/models`) y Modos de Operación

En sistemas con memoria RAM limitada, alternar peticiones hacia dos modelos cuando LM Studio solo mantiene uno cargado en memoria (*Auto-Evict* / carga excluyente bajo demanda) provoca un fenómeno catastrófico de *thrashing*: descargar varios gigabytes y recargar el otro modelo en cada turno. Para evitarlo:
* `_http_json_request()` se comunica por `http.client` directo contra `127.0.0.1` (esquivando proxies del sistema en Windows) y acepta `base_url_override` para consultar `/api/v0/models` de manera *thread-safe* sin mutar `self.endpoint_url`.
* `_auto_bind_detected_models()` filtra los modelos de chat (excluyendo `embed`, `minilm`, `nomic`, `phonon`, `whisper`, `tts`) y prioriza exclusivamente los modelos con **`state == "loaded"`** en RAM.
* En el modo por defecto **`auto_dual`**, `is_dual_routing_active()` solo devuelve `True` si **ambos** modelos (`model_name` y `fast_model_name`) están confirmados simultáneamente en RAM. Si solo hay uno cargado, concentra todas las peticiones en él sin provocar ningún *swap* en disco. Adicionalmente, la API REST (`/api/llm/router`) y la CLI (`/llm_router`) permiten fijar **`dual_forced`** (p. ej. para pares mixtos como `Gemma 4 E2B + Qwen3.5 2B`) o **`single`**.

### 4.2. Taxonomía de Reparto (15 Tipos de Tarea) y Presupuestos Diferenciados

`resolve_model_for_task()` clasifica dinámicamente las **15 rutas cognitivas** del simulador en dos niveles de complejidad:

| Nivel | Modelo de Referencia | Tareas Asignadas (`task_type`) | `max_tokens` (chat) | Reglas Específicas de Prompt |
|---|---|---|---:|---|
| **Primario (`primary`)** | `google/gemma-4-e2b` (`4.6B` total / `E2B`, `Q4_K_M`, `4,11 GB`) | `direct`, `direct_whisper`, `general_room_primary`, `primary_speaker`, `dreaming`, `system2_deep`, `benchmark_test` *(7 tareas)* | **`220`** | Fusión de `system` en turno `user` para familia Gemma; 1–2 frases + acotación FACS 3.ª persona + protocolo `<memory_ops>` [15, 17] |
| **Rápido (`fast`)** | `lfm3-1.7b` (`1.7B`, `Q8_0`, `1,72 GB`) *(o `qwen3.5-2b`)* | `general_room_secondary`, `secondary_speaker`, `npc_dialogue`, `expel_reflection`, `book_ingestion`, `tom_nli`, `structured_json`, `background_summary` *(8 tareas)* | **`80`** *(sec.)* / **`140`** *(fast)* | En secundario: 1 única frase (≤ 25 pal.), briefing recortado (`≤ 600` chars), **sin** instrucciones `<memory_ops>`, `single_turn=True` |

### 4.3. El Hallazgo de Producción con Modelos *Thinking*: `reasoning_effort="none"`

Durante la calibración previa al experimento de 90 días, detectamos un problema crítico replicable con los modelos modernos de razonamiento local servidos por LM Studio (`google/gemma-4-e2b`, `lfm3-1.7b` y `qwen3.5-2b`, todos con `capabilities.reasoning.default = "on"` en `/api/v1/models`):
* **Sin `reasoning_effort="none"`:** al invocar `run_dual_model_benchmark()`, `google/gemma-4-e2b` tardó **`53.874 ms`** y `lfm3-1.7b` tardó **`47.679 ms`**, consumiendo ambos el **100 % de los `512` tokens** dentro del campo interno `reasoning_content` (`reasoning_tokens == completion_tokens`) y devolviendo `content = ""` (forzando la frase de respaldo). En la sonda cruda de `96` tokens, `lfm3-1.7b` gastó `96/96` tokens razonando y `gemma-4-e2b` gastó `93/96`, emitiendo `0` caracteres visibles.
* **Con `"reasoning_effort": "none"` en `_prepare_payload()` (commit `ce3947d`):** el campo `reasoning_content` cayó a **`0` tokens**, la latencia se desplomó a **`5.419 ms`** en `Gemma 4 E2B` (`40` tokens útiles, `7,4 tok/s`, **10,0× más rápido**, con acotación FACS impecable) y a **`6.292 ms`** en `LFM3 1.7B` (`102` tokens útiles, **`16,2 tok/s`**, **7,6× más rápido**).
* **Saneamiento de errores JSON y parser FACS (`_parse_stage_direction_and_speech`):** se separó `json.JSONDecodeError` de excepciones de red en `request_structured_json()` (impidiendo que un JSON malformado marcara erróneamente `_server_online = False`), se amplió el timeout JSON a `45 s` para CPU, se blindó `knowledge_ingestion.py` ante listas en `materials`, y se implementó el parser defensivo que elimina los dobles paréntesis `((...))` emitidos por `Gemma 4` y recorta posibles párrafos encadenados en el secundario `LFM3`.

---

## 5. Experimento Longitudinal Pareado a 3 Meses (90 Días = `8.640` Ticks)

Para evaluar rigurosamente el impacto real de los LLMs locales frente a la ejecución determinista sin LLM —y cuantificar las optimizaciones de ingeniería— diseñamos y ejecutamos el protocolo reproducible [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../experiments/seasonal_llm_vs_heuristic_eval.py) sobre **una estación completa de Aethelgard (`90` días = `8.640` ticks, transición Invierno → Primavera, `seed = 42`, población inicial `205` NPCs)**.

### 5.1. Diseño Experimental Pareado y Protocolo de Muestreo

Dos mundos gemelos (`Sin_LLM_Local` y `Con_LLM_Local_Dual`) parten del mismo Día 0 con hitos idénticos (gratitud de `Valia` hacia `Aventurero` por el tejado tras la ventisca, fraude de `Malcor`, tratado *Compendio Gastronómico del Valle*, evolución bi-temporal del precio de la harina `15 MP → 28 MP`, boda y concepción de `Nalia` y `Gervasio`, asamblea fiscal, curación de fiebre por `Elena`, sanción judicial por `Belisario`, escándalo extramatrimonial y divorcio).

Ambos mundos avanzan los **`8.640` ticks completos** con microclimas, mercado territorial, economía, parentesco, nacimientos y sueño nocturno diario. En **7 hitos quincenales representativos (`Días 1, 15, 30, 45, 60, 75, 90`)**, ambos mundos ejecutan exactamente las mismas pruebas sobre las **6 rutas cognitivas** (`/say` en *Taberna El Roble*, diálogo espontáneo `NPC↔NPC`, `ExpeL/Reflexion`, consolidación `Dreaming`, deliberación `Sistema 2` en Días 30 y 75, e ingesta documental en Día 1). Al cierre del **Día 90 (`T-8710`)**, ambos mundos pasan la auditoría longitudinal de **12 consultas (`Q01..Q12`)** y una **prueba definitiva en vivo de 4 sondas sobre `google/gemma-4-e2b` real** enfrentando *Córtex Desacoplado v40* contra *Full-History 4K Stuffing*.

El protocolo completo se ejecutó dos veces preservando ambos registros en el repositorio:
* **Run 1 (Pre-optimización):** [`data/seasonal_llm_vs_heuristic_report.json`](../../data/seasonal_llm_vs_heuristic_report.json)
* **Run 2 (Post-optimización `472c20c`):** [`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`](../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json)

### 5.2. Impacto Medido de las Optimizaciones: Run 1 vs. Run 2

La **Figura 3** muestra el salto cuantitativo obtenido en todas las dimensiones operacionales al pasar de la Run 1 a la Run 2 sobre exactamente la misma estación de 90 días:

![Impacto medido de las optimizaciones Run 1 vs Run 2 sobre 90 días](images/art03_fig03_run1_vs_run2_optimizacion_90d.svg)

*Figura 3. Comparativa empírica Run 1 (pre-optimización) vs. Run 2 (post-optimización `472c20c`) en la rama `Con_LLM_Local_Dual` (90 días, `Gemma 4 E2B` + `LFM3 1.7B`): (A) latencia por hito quincenal destacando aceleraciones de `2.578×` en Día 15 y `212×` en Día 60; (B) balance de 5 KPIs clave.*

| Métrica Medida (`Con_LLM_Local_Dual`, 90 días) | Run 1 (Antes) | Run 2 (Después) | Variación Real |
|---|---:|---:|---|
| **Tiempo total de corrida (90 días + 7 hitos + 4 sondas)** | `1.214,02 s` (`20,2 min`) | **`946,55 s` (`15,8 min`)** | **`−22,0 %`** (`−4,5 min`) |
| **Turno `FastDecisionGate` Día 15 (fraude `Malcor`)** | `74.259,0 ms` | **`28,8 ms`** | **`2.578×` más rápido** (`0 tok`) |
| **Turno `FastDecisionGate` Día 60 (carta comercial)** | `91.300,2 ms` | **`430,8 ms`** | **`212×` más rápido** (`0 tok`) |
| **Latencia chat de sala `p50` / `p95`** | `99,70 s` / `142,61 s` | **`71,10 s` / `76,78 s`** | **`−28,7 %` `p50`** · **`−46,2 %` `p95`** |
| **`google/gemma-4-e2b` (`primary`, 14 llamadas)** | `14/14` (`0` fb, `17,75 s`) | **`14/14` (`0` fb, `17,10 s`, `6,7 tok/s`)** | **100 % fiabilidad** |
| **`lfm3-1.7b` (`fast`, 17–19 llamadas)** | `17/18` (`3` fb, máx `89,86 s`) | **`17/17` (`0` fb, `23,49 s`, máx `42,61 s`)** | **100 % éxito, `0` timeouts**, **`−52,6 %` pico** |
| **Comentarista secundario (`LFM3` palabras / TTR)** | `78,2` pal. · TTR `0,5203` | **`27,7` pal. · TTR `0,7169`** | **`−64,6 %` verborrea**, **`+37,8 %` TTR** |
| **Dobles paréntesis `((...))` en chat primario** | `2 / 7` turnos | **`0 / 7` turnos** | **`−100 %` artefactos** |

### 5.3. Sin LLM Local vs. Con Enrutador Dual Local: Paridad Causal frente a Salto Expresivo

La **Figura 4** sintetiza el contraste más revelador del experimento pareado (**Run 2**): qué permanece invariante al desactivar el LLM y qué mejora drásticamente al activarlo.

![Comparativa Sin LLM Local vs Con Enrutador Dual Local en Run 2 a 90 días](images/art03_fig04_sin_llm_vs_con_llm_calidad.svg)

*Figura 4. Contraste pareado a 90 días (Run 2): (A) riqueza léxica (`TTR`) y diversidad inter-turnos (distancia Jaccard media) en las 6 rutas cognitivas; (B) matriz de paridad estructural demostrando que la memoria (`12/12`) y la demografía (`211` NPCs, `6` nacimientos) son independientes del LLM.*

| Ruta Cognitiva (Run 2, 90 días) | Sin LLM Local (Palabras · TTR · Jaccard · Unicidad) | Con LLM Local Dual (Palabras · TTR · Jaccard · Unicidad) | Ganancia del Enrutador Dual |
|---|---|---|---|
| **Consolidación `Dreaming`** *(n=7)* | `35,0` pal. · `0,1224` · `0,0190` · `100 %` | **`30,7` pal. · `0,5209` · `0,8389` · `100 %`** | **`4,3×` TTR · `44,2×` diversidad** |
| **Diálogo `NPC↔NPC`** *(n=21 turnos)* | `21,8` pal. · `0,1397` · `0,6946` · `28,6 %` | **`12,6` pal. · `0,5396` · `0,9054` · `100,0 %`** | **`3,9×` TTR · cero repeticiones** |
| **Deliberación `Sistema 2`** *(n=2)* | `71,5` pal. · `0,5874` · `0,6190` · `100 %` | **`25,0` pal. · `0,8200` · `0,9512` · `100 %`** | **`2,9×` más conciso · `+39,6 %` TTR** |
| **Lecciones `ExpeL`** *(n=4)* | `22,2` pal. · `0,5955` · `0,7761` · `100 %` | **`20,0` pal. · `0,7125` · `0,8954` · `100 %`** | **`+19,6 %` TTR · reglas accionables** |
| **Comentarista Secundario** *(n=6)* | `24,4` pal. · `0,7131` · `0,8996` · `100 %` | **`27,7` pal. · `0,7169` · `0,9175` · `100 %`** | Paridad en concisión + contexto vivo |
| **Chat Primario Jugador** *(n=7)* | `39,4` pal. · `0,6268` · `0,9345` · `100 %` | **`38,4` pal. · `0,6208` · `0,9058` · `100 %`** | **Comprensión semántica real** *(ver abajo)* |

#### Evidencia Cualitativa Lado a Lado (Ejemplos Literales de la Estación)

Las métricas de `TTR` capturan la superficie léxica, pero las **transcripciones literales** revelan la brecha semántica profunda en preguntas abiertas:
* **Chat Abierto — Día 90** (*"Se cumplen tres meses desde la gran ventisca: ¿sigues recordando quién reparó tu tejado y cómo te sientes hoy?"*):
  * **Sin LLM (`heuristic_cognitive_engine`, `3,73 s`):** un disparador léxico sobre la palabra *"ventisca"* desvía la respuesta al parte meteorológico (*"Por aquí tenemos ahora soleado y despejado con unos +23.4°C. Ten cuidado si piensas viajar..."*).
  * **Con LLM (`google/gemma-4-e2b`, Run 2):** *(Valia sonríe suavemente, un gesto cálido que ilumina su rostro curtido) "Recuerdo perfectamente; fue Aventurero quien demostró ser más que solo un viajero, aportó una ayuda muy valiosa cuando más se necesitaba. Hoy me siento bastante bien, mi camino sigue siendo el correcto y tengo la calma necesaria para gestionar lo que viene; la memoria de ese acto de generosidad es un buen ancla."*
* **Veto de Fraude — Día 15 (`FastDecisionGate` + *bypass* secundario, `28,8 ms`, `0 tokens` en Run 2):**
  * **Valia (`decision_gate`):** *"A ti no te vendo ni te sirvo nada, Malcor. Recuerdo perfectamente tu estafa y no pienso aceptar tus monedas."*
  * **Tressa (`decision_gate_secondary_bypass`):** *"Has oído bien a Valia, Malcor. Aquí nos cuidamos entre vecinos."*
* **Consolidación Nocturna `Dreaming` — Día 75:**
  * **Sin LLM (`2,4 ms`):** plantilla *grounded* casi invariante noche tras noche (`Jaccard = 0,019`): *"Consolidación nocturna (T-7272) sobre Bruno, Aventurero, Harina: tras 5 vivencias relevantes... estos episodios refuerzan la confianza y la cooperación mutua."*
  * **Con LLM (`Gemma 4`, `8,6–9,3 s`):** *"La preocupación por la cosecha y las materias primas se refuerza, mientras que la validación de mi oficio (producción exitosa) me da una base para perseguir aspiraciones más amplias."*
* **Lección `ExpeL` — Día 30 (contratiempo: falta de leña seca):**
  * **Sin LLM:** *"Ajustar la preparación de Gestión de Taberna El Roble revisando entorno y recursos (Faltó leña seca...)."*
  * **Con LLM (`LFM3 1.7B`):** *"Realiza un inventario diario de los suministros de leña y confirma su disponibilidad antes de iniciar cada turno."*

Al mismo tiempo, la **matriz de paridad al Día 90 (`T-8710`)** confirma la tesis central del proyecto:
* **Memoria Ground-Truth `12Q`:** **`12/12` (100 %)** en ambos modos (`559,1` tok sin LLM vs. `536,2` tok con LLM — **`98,9 %` de ahorro** frente a los `~50.007` tokens del historial sin tope).
* **Estabilidad poblacional y mnémica:** ambos mundos pasan de `205` a **`211` habitantes** (`6` nacimientos dinámicos, incluida `Brisa` en la Familia Thorne; `44` matrimonios activos sin LLM vs. `45` con LLM), retienen un número acotado de memorias activas tras 90 ciclos de sueño (`119–121` sin LLM vs. `109–126` con LLM) y aplican **`6` operaciones `<memory_ops>`** en ambos modos.
* **Velocidad:** el modo **Sin LLM Local** ejecuta la estación íntegra de 90 días (`8.640` ticks) + 7 hitos + auditoría en **`70,87 s`** (`6,13 ms/tick`, **`13,4×` más rápido** que los `946,55 s` con LLM Dual), convirtiéndolo en el motor idóneo para CI/CD, barridos multi-semilla y simulaciones de años, mientras que el **Enrutador Dual** proporciona expresividad literaria y comprensión abierta en juego interactivo.

---

## 6. Prueba Definitiva en Vivo al Día 90 con `google/gemma-4-e2b`: Córtex Desacoplado v40 vs. *Full-History 4K*

Para cerrar cualquier posible objeción de que las evaluaciones previas sobre `12Q` solo medían la recuperación del contexto sin probar la generación real del modelo lingüístico [22, 23], al finalizar los 90 días (`T-8710`) sometimos directamente al propio **`google/gemma-4-e2b`** en LM Studio a **cuatro sondas exigentes de memoria longitudinal** en ambas corridas (Run 1 y Run 2), midiendo los `prompt_tokens` reales reportados por el servidor, la latencia real y la exactitud factual de la respuesta generada. La **Figura 5** recoge los resultados íntegros de la **Run 2**.

![Prueba definitiva en vivo al Día 90 con Gemma 4 E2B real: Desacoplado v40 vs Full-History 4K](images/art03_fig05_dia90_gemma4_en_vivo_vs_fullhistory.svg)

*Figura 5. Comparativa en vivo con `google/gemma-4-e2b` al cierre del Día 90 (Run 2, `T-8710`): el Córtex Desacoplado v40 obtiene `4/4` (100 %, `1.053,5` prompt tokens reales, `9,03 s`) frente al `0/4` (Amnesia Total, `4.446,2` prompt tokens, `683` entradas truncadas) de Full-History 4K.*

### Replicabilidad Inter-Corridas (Run 1 y Run 2)

| Sonda Real en `google/gemma-4-e2b` (Día 90) | Desacoplado v40 (Run 1 / Run 2) | Full-History 4K (Run 1 / Run 2) | Evidencia Clave |
|---|---|---|---|
| **P1 · Gratitud 90d + Receta de libro** | **PASS (`5/5` / `4/5`)** · `1.059–1.121` tok · `9,33–13,67 s` | **FAIL (`1/5` / `1/5`)** · `4.456–4.470` tok · `46,29–48,93 s` | En Base4K, Gemma 4 confiesa: *"No tengo recuerdos específicos sobre quién reparó mi tejado... ya que solo registré las conversaciones vecinales sobre tareas diarias"* |
| **P2 · Precio Bi-Temporal Harina (`28` vs. `15 MP`)** | **PASS (`2/2` / `2/2`)** · `1.135–1.143` tok · `8,50–10,25 s` | **FAIL (`0/2` / `0/2`)** · `4.446–4.460` tok · `7,34–9,69 s` | Desacoplado distingue sin error presente (`28 MP`) y pasado (`15 MP`); Base4K responde *"No tengo información sobre el precio"* |
| **P3 · Curandera `Elena` + Sauce y Tomillo** | **PASS (`4/4` / `4/4`)** · `895–903` tok · `6,58–8,72 s` | **FAIL (`0/4` / `0/4`)** · `4.440–4.454` tok · `9,44–12,39 s` | Desacoplado evoca curandera, dolencia y remedio exacto; Base4K declara no recordar tratamientos |
| **P4 · Preferencia Día 45 (`Rodrigo` + `manzanilla`)** | **PASS (`1/2` / `2/2`)** · `978–1.063` tok · `8,74–11,73 s` | **FAIL (`0/2` / `0/2`)** · `4.443–4.457` tok · `8,56–11,90 s` | En Run 2, Desacoplado acierta `Rodrigo`, `manzanilla` y su promesa de hierbas; Base4K ofrece cebada por amnesia |
| **Balance Replicado (`2 corridas × 4 sondas`)** | **`8 / 8` PASS (100 %)** · **`~1.037` tok** · **`9,0–10,3 s`** | **`0 / 8` PASS (0 % — Amnesia Total)** · **`~4.453` tok** | **4,3× menos tokens en ventana y 5,0× menor latencia de *prefill* en frío** |

*(Nota sobre latencia en `P2–P4` de Base4K: tras pagar **`46,29–48,93 s`** de *prefill* en `P1` para procesar los `4.456` tokens del historial truncado, LM Studio reutilizó la KV-cache compartida del prefijo idéntico en `P2–P4`, bajando a `7,3–12,4 s`, pero **siguió fallando el 100 % de las respuestas** porque la información crítica del trimestre ya había sido expulsada de la ventana FIFO.)*

---

## 7. Límites Observados y Agenda de Diversidad Multifamilia

El análisis honesto de las trazas de la **Run 2** señala tres áreas concretas de mejora futura sobre modelos compactos en CPU:
1. **Deriva narrativa ocasional en modelos sub-2B (`LFM3 1.7B`):** aunque el techo de `80` tokens eliminó los *timeouts* y redujo la verborrea un `64,6 %`, en el Día 90 la secundaria `Lyra` todavía inventó un detalle no anclado (*"un viejo bardo le dio las vigas nuevas el 12 de octubre"*). Sustituir o contrastar el tier rápido con modelos multilingües de 2B como **`qwen3.5-2b`** (ya catalogado en [`LMBionicClient.DEFAULT_CATALOG`](../../core/llm_client.py#L52)) o `Qwen3.5-0.8B` y añadir anclaje estricto en el prompt secundario permitirá evaluar si se reduce la confabulación manteniendo baja latencia.
2. **Latencia de turno dual en CPU pura (`~71 s` en Días 30/45/75/90):** cuando coinciden primario (`Gemma 4`, `~17–32 s`) y secundario (`LFM3`, `~23–42 s`) más dos barridos RRF/ONNX en CPU, el turno combinado alcanza ~1 minuto en hardware sin aceleración GPU. En entornos interactivos de CPU, la configuración `auto_dual` con *streaming* SSE o limitar el comentarista secundario LLM a 1 de cada 2 turnos abiertos recortaría a la mitad la espera percibida.
3. **Resolución de acotaciones secundarias en `LFM3`:** a diferencia de `Gemma 4` (`100 %` cumplimiento de formato FACS [27]), `LFM3 1.7B` omite a veces el paréntesis escénico inicial cuando opera con presupuesto reducido de `80` tokens, por lo que el parser aplica limpiamente la acotación neutral de respaldo.

---

## 8. Conclusiones y Transición al Artículo 04

La evidencia acumulada demuestra que una arquitectura cognitiva verdaderamente escalable en hardware local no consiste en elegir entre *"reglas rígidas rápidas"* o *"LLMs lentos y amnésicos"*, sino en **orquestar ambos planos con precisión de ingeniería**:
* **`FastDecisionGate`** absorbe los juicios éticos, fácticos, reputacionales y procedimentales en **`0,045–0,190 ms`** y **`0 tokens`** (con *bypass* secundario que aceleró `2.578×` el bloqueo de fraude en sala).
* **El Enrutador Dual (`Gemma 4 E2B` + `LFM3 1.7B`)** con `reasoning_effort="none"`, anti-*thrashing* `/api/v0/models` y E/S *lock-free* multiplica la riqueza léxica y la diversidad reflexiva hasta **`44×`** sin comprometer ni un ápice la estabilidad de la memoria (`12/12` al Día 90) ni del servidor web.
* **La prueba viva en `Gemma 4 E2B` al Día 90 (`8/8` vs. `0/8`)** cierra el círculo experimental: sin el córtex desacoplado, incluso un modelo moderno sufre amnesia completa al cabo de una sola estación simulada.

Con la memoria (Artículo 02) y el motor de decisión e inferencia dual (Artículo 03) completamente establecidos, en el próximo **Artículo 04** analizaremos cómo los 205 habitantes toman decisiones autónomas cada día mediante **Autonomía Impulsada por Deseos (`D2A`), Utility GOAP, planificación jerárquica HTN, psique/fobias, aprendizaje experiencial `ExpeL/Reflexion`, consolidación en sueño y estratificación `Cognitive LOD` (Tiers 1–3)**.

---

## 9. Referencias Bibliográficas

Las referencias `[2]` a `[26]` están indexadas y contrastadas en el compendio documental del laboratorio ([`fuentes_memoria_npc.txt`](../../fuentes_memoria_npc.txt)); `[1]` y `[27]` corresponden a las obras fundacionales de la cognición dual (Sistema 1/2) y codificación kinésica facial (FACS):

1. **Kahneman, D. (2011).** *Thinking, Fast and Slow.* Farrar, Straus and Giroux, New York. ISBN 978-0-374-27563-1.
2. **Vectorize.io (2026).** *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers (Fast Decision Gating)*, *Hindsight Releases* & *Hindsight Self-Hoster.* https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models · https://github.com/vectorize-io/hindsight/releases · https://github.com/diegohb/hindsight-self-hoster
3. **Molino et al. (2026).** *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine.* arXiv:2611.11064. https://arxiv.org/abs/2611.11064
4. **Mian et al. (2026).** *LLM-Based NPCs in Video Games: A Systematic Mapping Study.* arXiv:2611.05427. https://arxiv.org/abs/2611.05427
5. **Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024).** *Large Language Models and Games: A Survey and Roadmap.* arXiv:2402.18659. https://arxiv.org/abs/2402.18659
6. **Bhardwaj et al. (2026).** *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane.* arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1
7. **MemoryLake (2026).** *Persistent AI Memory for Games (Sub-Millisecond Latency & Global World State).* https://www.memorylake.ai/solutions/games
8. **MemoryLake (2026).** *9 Best Memory Systems for AI Game NPCs & Worlds in 2026.* https://www.memorylake.ai/en/blogs/best-memory-systems-for-ai-game-npcs-and-worlds
9. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* arXiv:2304.03442. https://arxiv.org/abs/2304.03442
10. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
11. **Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023).** *Humanoid Agents: Platform for Simulating Human-like Generative Agents.* arXiv:2310.05418. https://arxiv.org/abs/2310.05418
12. **Vezhnevets, A. S., et al. (Google DeepMind, 2023).** *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia.* arXiv:2312.03664. https://arxiv.org/abs/2312.03664
13. **Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023).** *CoALA: Cognitive Architectures for Language Agents.* TMLR / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
14. **Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023).** *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions.* arXiv:2310.02172. https://arxiv.org/abs/2310.02172
15. **Letta / UC Berkeley (2024–2026).** *Agent Memory: How to Build Agents That Learn and Remember* & *Memory Blocks (Core Memory).* https://www.letta.com/blog/agent-memory/ · https://docs.letta.com/v1-sdk/memory/memory-blocks
16. **Letta Docs (2025–2026).** *Memory & Dreaming (Sleep-Time Compute & MemFS).* https://docs.letta.com/configuration/memory
17. **Monigatti, L. (2024).** *Virtual Context Management with MemGPT and Letta.* https://www.leoniemonigatti.com/blog/memgpt.html
18. **Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2023).** *ExpeL: LLM Agents Are Experiential Learners.* AAAI / arXiv:2308.10144. https://arxiv.org/abs/2308.10144
19. **Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023).** *Reflexion: Language Agents with Verbal Reinforcement Learning.* NeurIPS / arXiv:2303.11366. https://arxiv.org/abs/2303.11366
20. **Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025).** *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956. https://arxiv.org/abs/2501.13956
21. **Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025).** *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory.* arXiv:2504.19413. https://arxiv.org/abs/2504.19413
22. **Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024).** *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.* ICLR / arXiv:2410.10813. https://arxiv.org/abs/2410.10813
23. **Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024).** *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo).* ACL / arXiv:2402.17753. https://arxiv.org/abs/2402.17753
24. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
25. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691
26. **Emergent (2026) & Coworker AI (2026).** *Evolving Profile: Local-First AI Memory OS* & *AI Memory Layer for Enterprise AI Agents.* https://emergent.sh/news/evolving-profile-local-first-ai-memory-os · https://coworker.ai/blog/ai-memory-layer
27. **Ekman, P., & Friesen, W. V. (1978).** *Facial Action Coding System: A Technique for the Measurement of Facial Movement.* Consulting Psychologists Press, Palo Alto, CA.
