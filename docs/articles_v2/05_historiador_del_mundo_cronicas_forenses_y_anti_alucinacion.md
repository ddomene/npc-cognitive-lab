# V2-05 · El Historiador del Mundo (§16): Crónicas Forenses, Fact-Checking Gate Anti-Alucinación y Estudio Interactivo

> **Serie Científica NPC Cognitive Lab V2 — Parte I (Arquitectura y Fundamentos)**  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](en/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🇫🇷 Français](fr/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🇩🇪 Deutsch](de/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)  
> **Documento:** `V2-05` · **Estado:** ✅ Publicado · **Motor evaluado:** `NPC Cognitive Lab v2` (rama `v2`, `182/182` tests en verde)  
> **Dataset empírico:** [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) (`14/14` crónicas LLM en vivo verificadas con `command-a` · `grounding_score = 1.0000` · `0` alucinaciones no bloqueadas)

[⬅️ V2-04: Simulación Multiescala, Transiciones y Multi-Sociedad](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🏠 Índice Serie V2](README.md) · [▶️ V2-06: Evaluación PFC §18, Ingeniería y Seguridad](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [📚 README Principal](../../README.md)

---

![Portada V2-05: El Historiador del Mundo y la Puerta Matemática Anti-Alucinación](images/v2_05_portada_historiador_forense.jpg)
*Ilustración editorial V2-05: Observatorio historiográfico en modo de solo lectura. A la izquierda, tablillas, anales y registros objetivos del simulador proyectan un grafo causal dirigido de acontecimientos verificables; en el centro, la puerta matemática de verificación (`Fact-Checking Gate`) bloquea y desvía hilos de alucinación y anacronismos mientras deja pasar únicamente haces trazables hacia crónicas multiformato.*

---

## Resumen Ejecutivo

En simulaciones multiagente con memoria histórica prolongada, el salto entre *almacenar eventos* y *explicar la historia de una sociedad con rigor científico* suele colapsar por el mismo defecto estructural: delegar la narración a un Modelo de Lenguaje Grande (LLM) sin verificación formal. Sin una barrera determinista, los narradores generativos introducen anacronismos, confunden presencia física con autoría causal, contaminan los hechos objetivos con rumores de facciones y bloquean el bucle de simulación durante segundos de inferencia de red.

Este artículo presenta la arquitectura, los invariantes matemáticos y la validación empírica en vivo del **Historiador del Mundo (`WorldHistorian`, PFC §16)** implementado en [`core/world_historian.py`](../../core/world_historian.py) (`1.205` líneas), junto con su exportador editorial ([`core/historian_exporter.py`](../../core/historian_exporter.py)), su pipeline HTTP *lock-free* en dos fases ([`core/api_routes.py`](../../core/api_routes.py)) y su Estudio Forense Interactivo ([`web/historian_studio.js`](../../web/historian_studio.js)).

Los resultados empíricos del benchmark longitudinal de Aethelgard (`90 días` → `300 años`, con inferencia dual en vivo sobre `command-a` vía FreeLLMAPI) demuestran cuatro garantías centrales:

1. **Tasa de aceptación verificada del `100 %` (`14/14` crónicas en vivo):** las `14` crónicas redactadas por `command-a` a lo largo de `4` horizontes temporales (`CS-01`, `CS-03`, `CS-04`, `CS-05`) superaron el *Fact-Checking Gate* con **`grounding_score = 1.0000`**, **`166` citas trazables `[evt_...]`** (`media = 11,86` citas/crónica) y **`0` alucinaciones no bloqueadas**.
2. **Salto masivo de riqueza léxica sin sacrificar trazabilidad:** el *Type-Token Ratio* (TTR) medio pasa de `0,2224` (plantilla determinista) a `0,5815` (`+161,5 %`). En los `6` estilos editoriales de `CS-01` el TTR sube un `+88,0 %` (`0,3068 → 0,5768`); al escalar a `300` años (`CS-05`), donde los anales deterministas decaen a TTR `0,0374` (`97,6 KB`), la síntesis verificada mantiene TTR **`0,6223`** (**`16,64×`** más rica y **`98,5 %`** más compacta).
3. **Bloqueo adversarial determinista y continuidad en archivo frío:** la inyección controlada de un identificador inexistente (`evt_999999_9999`) y un año anacrónico (`2999`) es interceptada al `100 %`, descartando el borrador y devolviendo la crónica determinista con `engine_mode = "llm_fallback_deterministic"`. A `300` años (`CS-05`), `reconstruct_event_dossier("evt_035040_0001")` reconstruye expedientes íntegros sobre **`1.900` eventos archivados en frío** junto a `1.200` activos (`3.100` totales, `1.649` aristas causales, **`0` aristas rotas**).
4. **Concurrencia sin bloqueos y endurecimiento de seguridad:** la redacción LLM (`3,31–12,89 s` por crónica) se ejecuta completamente fuera de `ws.state_lock` (`polish_chronicle_unlocked`, Bloque 18 H4), mientras que el Estudio Web y el exportador HTML5 (`3.753` bytes para `evt_001440_0003`) blindan toda salida frente a DOM-XSS (`CWE-79`).

---

## 1. El Problema Epistémico de la Historiografía Sintética

La historiografía académica moderna —desde el método crítico-documental de Leopold von Ranke (1824) hasta la crítica de fuentes y causalidad de Marc Bloch (1949) y Edward H. Carr (1961)— descansa sobre una distinción irrenunciable: **una afirmación histórica solo es legítima si apunta a una fuente verificable, distingue entre hecho y testimonio interesado, y separa la mera coincidencia espacial de la causalidad efectiva**.

Cuando se intenta construir un "cronista automático" dentro de un entorno multiagente basado en LLMs (como los mundos generativos inaugurados por Park et al., 2023), emergen cinco patologías bien documentadas en la literatura de alucinación y atribución (Ji et al., 2023; Gao et al., 2023):

| Patología en narradores LLM ingenuos | Síntoma típico en simulación | Garantía arquitectónica en `NPC Cognitive Lab v2` |
|---|---|---|
| **1. Contaminación de estado (*lore drift*)** | El narrador altera recuerdos de NPCs o crea entidades inexistentes al redactar un resumen | `WorldHistorian` es estrictamente **observador de solo lectura** (`read_only_observer = True`); nunca escribe en `WorldHistoryEngine`, `GenerationalContinuityEngine` ni `npcs` |
| **2. Alucinación de citas y fechas** | El LLM inventa batallas, años futuros (`2999`) o enlaces causales plausibles pero falsos | **Fact-Checking Gate matemático** (`audit_chronicle_grounding`): exige regex `[evt_...] ∈ Historial`, años ∈ años registrados y `≥1` cita; si falla, descarta y retorna base determinista |
| **3. Confusión entre presencia y causalidad** | Un NPC que solo estuvo presente como testigo aparece como culpable o promotor del suceso | Separación formal §16.3 (`_classify_participant_roles`): divide `actors`, `affected`, `witnesses` y emite `causal_caution_note` |
| **4. Fusión de verdad y propaganda** | Un rumor malicioso de una facción sobrescribe lo que ocurrió realmente en el simulador | Cuarentena estructural §10.4: `truth_vs_perceptions` separa el `objective_fact` de las `divergent_versions` (`rumor`, `propaganda`, `legend`) |
| **5. Congelamiento del servidor bajo inferencia** | Llamar a un LLM (`5–13 s`) mientras se retiene el *lock* global paraliza los *ticks* del mundo | **Pipeline *lock-free* en 2 fases (Bloque 18 H4):** Fase 1 compila snapshot bajo `state_lock` (`<5 ms`); Fase 2 invoca LLM y Gate en `polish_chronicle_unlocked()` sin retener *locks* |

---

## 2. Arquitectura de Solo Lectura: `WorldHistorian` (§16.1–§16.5)

El módulo [`core/world_historian.py`](../../core/world_historian.py) (`1.205` líneas) encapsula la clase `WorldHistorian`, instanciada dentro de `WorldServer` como un servicio puro de inspección. Ninguno de sus métodos muta el calendario, los eventos, las relaciones de parentesco ni la economía.

![Fig. 1: Arquitectura de Solo Lectura del Historiador del Mundo y Fact-Checking Gate H4](images/v2_05_fig01_arquitectura_historiador_y_gate.svg)
*Figura 1: Arquitectura completa de `WorldHistorian` (§16), separación entre Fase 1 bajo `state_lock` (`<5 ms`) y Fase 2 `polish_chronicle_unlocked()` sin retener bloqueos durante la E/S hacia `command-a`, más verificación matemática anti-alucinación y consumo en Estudio Web, CLI y exportación multiformato.*

### 2.1 Matriz de 6 Niveles de Observación × 6 Estilos Editoriales

Para responder tanto a preguntas micro-biográficas ("¿cómo cambió de oficio Aarón?") como a macro-síntesis tricentenarias ("¿cómo evolucionó el Valle de Oakhaven entre 1200 y 1500?"), el Historiador separa ortogonalmente **qué recorte del grafo histórico consulta** (`6` niveles) de **qué registro retórico y estructura adopta** (`6` estilos definidos en `HISTORIAN_STYLES`, [`core/world_historian.py`](../../core/world_historian.py#L36-L43)):

```mermaid
flowchart TD
    subgraph Sources["Registros Inmutables (Solo Lectura)"]
        WH["WorldHistoryEngine<br/>(events RAM + archived_events)"]
        CE["GenerationalContinuityEngine<br/>(documentos, monumentos, prácticas)"]
        KS["KinshipEngine & Demografía<br/>(linajes, árboles, fallecidos)"]
        SC["ScienceAndInventionEngine & MultiSociety<br/>(materiales, techs v1-v3, difusión)"]
    end

    subgraph Levels["6 Niveles de Observación (§16.2)"]
        L1["1. biography<br/>(NPC vivo o fallecido)"]
        L2["2. family_history<br/>(dinastía y generaciones)"]
        L3["3. local_history<br/>(región / bioma / sala)"]
        L4["4. institutional_history<br/>(gremios, escuelas, leyes)"]
        L5["5. technological_history<br/>(descubrimientos y difusión)"]
        L6["6. global_chronicle<br/>(panorama del mundo)"]
    end

    subgraph Styles["6 Estilos Editoriales (HISTORIAN_STYLES)"]
        S1["cronica<br/>(capítulos Union-Find)"]
        S2["biografia<br/>(arco vital y roles §16.3)"]
        S3["informe<br/>(expediente técnico forense)"]
        S4["genealogia<br/>(árbol y transmisión)"]
        S5["historia_regional<br/>(territorio y monumentos)"]
        S6["resumen_politico<br/>(crisis, leyes y facciones)"]
    end

    subgraph Delivery["Consumo y Exportación Segura"]
        EXP["historian_exporter.py<br/>.html (_esc) · .md · .json"]
        WEB["Estudio Web<br/>historian_studio.js"]
        CLI["CLI Interactiva<br/>/chronicle · /event · /demo"]
    end

    Sources --> Levels
    Levels --> Styles
    Styles --> Delivery
```

| Nivel (`method`) | Entidad objetivo | Fuentes cruzadas | Detalle clave de verificación |
|---|---|---|---|
| **Biografía** (`generate_biography`) | NPC vivo o fallecido ✝ | `WorldHistory` + `Kinship` + `npcs` | Calcula `participation_breakdown` (`protagonist_count`, `affected_count`, `witness_only_count`) para impedir falsas atribuciones causales |
| **Historia familiar** (`generate_family_history`) | Linaje / Dinastía | `KinshipEngine` + `GenerationalContinuityEngine` | Calcula profundidad generacional `_gen_depth`, miembros vivos/fallecidos y disputas de memoria oral (`family_narratives`) |
| **Historia local** (`generate_local_history`) | Región, bioma o sala | `WorldHistoryEngine` + `monuments` + `regional_reputations` | Reconstruye crisis climáticas, obras y reputación territorial acumulada |
| **Historia institucional** (`generate_institutional_history`) | Gremio, escuela, asamblea | `GenerationalContinuityEngine.institutions` + `documents` | Sigue fundación, producción documental, reformas y disoluciones |
| **Historia tecnológica** (`generate_technological_history`) | Tecnología específica o global | `ScienceAndInventionEngine` + `WorldHistoryEngine` | Traza observación → hipótesis → validación → iteraciones `v1→v3`, pérdida y redescubrimiento |
| **Crónica global** (`generate_global_chronicle`) | Mundo completo (rango de *ticks*) | `events ∪ archived_events` | Soporta hasta `500` eventos fuente por crónica determinista con capítulos causales automáticos |

### 2.2 Capítulos Causales Automáticos mediante *Union-Find* (`_build_causal_chapters`)

Una crónica que simplemente concatena eventos ordenados por marca de tiempo (*annales*) resulta ilegible cuando se acumulan cientos de sucesos concurrentes. En [`core/world_historian.py`](../../core/world_historian.py#L474-L544), `_build_causal_chapters()` aplica una estructura de conjuntos disjuntos (*Disjoint-Set / Union-Find* con compresión de caminos; Tarjan, 1975) sobre las aristas `causes` y `consequences` de los eventos seleccionados:

1. Cada acontecimiento inicia en su propio conjunto (`parent_map[e.event_id] = e.event_id`).
2. Para cada arista causal interna $(u \to v)$, `_union(u, v)` fusiona ambos nodos en el mismo componente conexo causal.
3. Cada componente conexo con $|C| \ge 2$ se ordena cronológicamente por `(tick, event_id)` y se convierte en un **capítulo narrativo verificable** con título automático (`"Cadena causal (tipo_origen → tipo_destino)"`), arco temporal (`"Años y0–y1"`) y conectores causales estrictamente derivados de la topología del grafo:
   - Raíz de cadena: *"El ciclo se abre en el año..."*
   - Nodo con múltiples causas ($|\text{causes}| > 1$): *"Por confluencia de $k$ factores previos, en el año..."*
   - Efecto directo ($|\text{causes}| = 1$): *"Como consecuencia documentada, en el año..."*
4. Todo evento cuya certeza registrada sea inferior a `0,80` recibe automáticamente su etiqueta epistémica graduada mediante `_classify_certainty()` ([`core/world_historian.py#L59-L64`](../../core/world_historian.py#L59-L64)): **`hecho_confirmado`** ($\ge 0{,}80$), **`testimonio`** ($0{,}50\text{–}0{,}79$) y **`rumor_o_indicio`** ($< 0{,}50$).

En el experimento longitudinal de `125` años (`CS-04_125_years`), este algoritmo extrajo automáticamente **`48` capítulos causales conexos** sobre `500` eventos fuente con **`501` citas `[evt_...]` válidas** y **`grounding_score = 1.0000`**.

### 2.3 Separación Formal de Roles (§16.3): Causalidad frente a Mera Presencia

Uno de los errores más frecuentes en la narrativa histórica automática es la falacia *cum hoc ergo propter hoc*: si un agente estuvo presente en una sala durante un fallecimiento o una revuelta, un LLM tiende a redactar que "participó en" o "provocó" el hecho. `WorldHistorian._classify_participant_roles()` ([`core/world_historian.py`](../../core/world_historian.py#L67-L93)) particiona los participantes de cada `HistoricalEvent` en cuatro conjuntos disjuntos a partir de `participant_roles` y `evidence["witnesses"]`:

- **`actors`**: roles activos (`actor`, `proposer`, `buyer`, `seller`, `patron_builder`, `guardian`, `spouse`, `learner`, `inventor`, `creditor`, `founder`).
- **`affected`**: sujetos receptores (`affected`, `victim`, `patient`, `ward`, `debtor`).
- **`witnesses`**: observadores presenciales (`witness` o presentes en `evidence["witnesses"]`).
- **`other`**: participantes con rol genérico (`participant`, votantes en asamblea).

Cuando `witnesses` no está vacío, el expediente genera explícitamente la cláusula `causal_caution_note`: *"No se atribuye causalidad directa a los testigos presenciales"*, y esa misma regla se inyecta como restricción número 3 del prompt de `_try_llm_verified_polish()` ([`core/world_historian.py`](../../core/world_historian.py#L173)).

---

## 3. El Fact-Checking Gate Matemático y el Pipeline Lock-Free H4

### 3.1 Formulación Matemática de `audit_chronicle_grounding()`

El corazón de la credibilidad científica del Historiador reside en [`audit_chronicle_grounding()`](../../core/world_historian.py#L95-L149). No depende de otro LLM "juez" (propenso a sesgos correlacionados o auto-confirmación), sino de dos extractores regulares deterministas auditados contra la unión completa de eventos activos y archivados ($\mathcal{E} = E_{\text{RAM}} \cup E_{\text{archived}}$):

- **Extractor de citas de eventos:**
  ```python
  _EVENT_ID_RE = re.compile(r"\bevt_\d+_\d+\b")
  ```
- **Extractor de menciones explícitas de años calendario:**
  ```python
  _YEAR_RE = re.compile(
      r"\b(?:año|años)\s+(-?\d{1,5})\b|\b(?:en|hacia|desde|hasta|durante)\s+(?:el\s+)?(\d{3,4})\b",
      re.IGNORECASE,
  )
  ```

Sea $C$ el conjunto de identificadores `[evt_...]` extraídos del texto narrativo, $V_{\text{id}} = \{e.\text{event\_id} \mid e \in \mathcal{E}\}$ el universo de identificadores existentes, $Y$ el conjunto de años extraídos y $V_{\text{year}} = \{e.\text{calendar\_year} \mid e \in \mathcal{E}\} \cup \{y_{\text{actual}}\}$ el conjunto de años válidos. Definimos:

$$
I_{\text{bad}} = C \setminus V_{\text{id}}, \qquad
Y_{\text{bad}} = Y \setminus V_{\text{year}}, \qquad
C_{\text{ok}} = |C \cap V_{\text{id}}|
$$

La puntuación de fundamentación (*grounding score*) se calcula como:

$$
\text{grounding\_score} =
\begin{cases}
1.0 & \text{si } |C| = 0 \text{ y } |Y_{\text{bad}}| = 0, \\
\dfrac{C_{\text{ok}}}{\max\!\left(1,\; |C| + |Y_{\text{bad}}|\right)} & \text{en caso contrario.}
\end{cases}
$$

El texto solo supera la auditoría (`passed = True`) si y solo si $I_{\text{bad}} = \emptyset$ y $Y_{\text{bad}} = \emptyset$. Además, cuando el texto procede de un LLM (`_try_llm_verified_polish`, [`core/world_historian.py`](../../core/world_historian.py#L190-L198)), el Gate exige una condición reforzada anti-evasión:

$$
\text{accept\_llm}(d) \iff \text{passed}(d) \;\land\; |C(d)| \ge 1
$$

Esto bloquea tanto las **alucinaciones activas** (inventar un ID o un año) como la **evasión silenciosa** (redactar prosa genérica que omita por completo las citas verificables). Si el predicado falla, el borrador se descarta íntegramente, se incrementa `hallucinations_blocked`, se registran las razones exactas en `blocked_reasons` y se entrega la crónica determinista previamente verificada (`engine_mode = "llm_fallback_deterministic"`).

```mermaid
flowchart TD
    A["Crónica determinista base<br/>(grounding = 1.00)"] --> B{"¿use_llm=true y<br/>LLM habilitado?"}
    B -- "No" --> Z1["Salida: engine_mode = 'deterministic'<br/>passed = true · score = 1.00"]
    B -- "Sí (Fase 2 sin state_lock)" --> C["Paquete cerrado events[-25:]<br/>temp=0.2 · max_tokens=550"]
    C --> D["Inferencia LLM (command-a)<br/>borrador d"]
    D --> E{"¿len(d) >= 25<br/>sin error red?"}
    E -- "No" --> Z1
    E -- "Sí" --> F["audit_chronicle_grounding(d)<br/>Regex _EVENT_ID_RE + _YEAR_RE"]
    F --> G{"I_bad == ∅ AND<br/>Y_bad == ∅ AND<br/>|C(d)| >= 1 ?"}
    G -- "SÍ (14/14 en vivo)" --> Z2["ACEPTADA<br/>engine_mode = 'llm_verified'<br/>grounding_score = 1.00"]
    G -- "NO (alucinación / omisión)" --> H["DESCARTE TOTAL DEL BORRADOR<br/>hallucinations_blocked += k<br/>blocked_reasons = notes"]
    H --> Z3["FALLBACK VERIFICADO<br/>engine_mode = 'llm_fallback_deterministic'<br/>Devuelve texto base (score = 1.00)"]
```

### 3.2 Concurrencia Lock-Free en Dos Fases (Bloque 18 H4)

Durante la auditoría forense de concurrencia del Bloque 18 se detectó un cuello de botella crítico en la ruta HTTP `GET /api/v2/chronicle`: si la solicitud incluye `?use_llm=true`, la llamada al proveedor de inferencia puede tardar entre `3,3` y `12,9` segundos. Ejecutar esa llamada dentro de `GET_LOCKED_ROUTES` retenía `ws.state_lock` durante toda la espera de red, paralizando los *ticks* de simulación y el resto de peticiones HTTP del dashboard.

La solución implementada en [`core/api_routes.py`](../../core/api_routes.py#L565-L626) (registrada en `GET_UNLOCKED_ROUTES`) divide la atención en **dos fases limpias**:

```mermaid
sequenceDiagram
    autonumber
    participant UI as "Estudio Web / Cliente HTTP"
    participant API as "GET /api/v2/chronicle (UNLOCKED)"
    participant Lock as "ws.state_lock"
    participant Hist as "WorldHistorian"
    participant LLM as "FreeLLMAPI (command-a)"

    UI->>API: GET /api/v2/chronicle?level=global&style=cronica&use_llm=true
    rect rgb(14, 30, 52)
        Note over API,Hist: FASE 1 — Lock fino (< 5 ms)
        API->>Lock: acquire()
        API->>Hist: generate_global_chronicle(..., use_llm=False)
        Hist-->>API: chron_base (determinista, grounding=1.00)
        API->>Hist: Extrae events_snap inmutable desde world_history
        API->>Lock: release()
    end
    Note right of Lock: Simulador y WebSockets siguen<br/>avanzando sin bloqueos
    rect rgb(28, 20, 48)
        Note over API,LLM: FASE 2 — Sin state_lock (3.3–12.9 s I/O)
        API->>Hist: polish_chronicle_unlocked(chron_base, events_snap)
        Hist->>LLM: POST /v1/chat/completions (events[-25:], temp=0.2)
        LLM-->>Hist: borrador narrativo con citas [evt_...]
        Hist->>Hist: audit_chronicle_grounding(borrador, events_snap)
        Hist-->>API: chron_final (llm_verified o fallback determinista)
    end
    API-->>UI: 200 OK JSON (+ export HTML/MD/JSON opcional)
```

### 3.3 Prueba Adversarial Controlada del Fact-Checking Gate

El protocolo experimental (`experiments/v2_aethelgard_longitudinal.py`) somete explícitamente al Gate a dos borradores contrastados bajo `cross_cutting_v2_modules.historian_fact_checking_gate` en [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json):

| Caso de prueba adversarial | Entrada evaluada por `audit_chronicle_grounding` | `invalid_citations` | `unsupported_years` | Resultado del Gate |
|---|---|---:|---:|---|
| **Caso 1 · Borrador limpio** | Prosa con citas `[evt_...]` válidas y años existentes en `WorldHistory` | `[]` | `[]` | ✅ `clean_passed = true` · `clean_score = 1.0` |
| **Caso 2 · Alucinación inyectada** | *"En 2999 un cometa destruyó la forja [...] y [evt_999999_9999]"* | `["evt_999999_9999"]` | `[2999]` | 🛡️ `hallucination_blocked = true` → descarte + fallback determinista (`1.00`) |

---

## 4. Evaluación Empírica en Vivo (FreeLLMAPI · `command-a`): 6 Estilos y 3 Siglos

Para demostrar que el Fact-Checking Gate no es un filtro tan restrictivo que rechace sistemáticamente a los LLMs reales —ni tan laxo que deje pasar citas falsas—, se ejecutaron **`14` sondas historiográficas en vivo** con el modelo primario `command-a` (`http://127.0.0.1:31415/v1`, `temperature = 0.2`, `max_tokens = 550`) distribuidas en cuatro horizontes temporales de Aethelgard: `CS-01` (`90 días`, año `1200`), `CS-03` (`25 años`, año `1225`), `CS-04` (`125 años`, año `1325`) y `CS-05` (`300 años`, año `1500`).

![Fig. 2: Evaluación Empírica en Vivo (command-a) en 6 Estilos y 3 Siglos](images/v2_05_fig02_evaluacion_vivo_6_estilos_y_3_siglos.svg)
*Figura 2: Resultados empíricos en vivo de `command-a` sobre las 14 crónicas del reporte oficial. Panel A: salto de riqueza léxica (TTR) entre plantilla determinista y prosa verificada en los 6 estilos editoriales de `CS-01` (`+88,0 %` medio). Panel B: estabilidad longitudinal del TTR verificado (`~0,58`) frente al decaimiento de los anales deterministas al escalar de `90 días` a `300 años` (`16,64×` en `CS-05`, compresión editorial del `98,5 %`), junto al desglose de las 8 sondas longitudinales.*

### 4.1 Tabla Empírica Completa de las 14 Crónicas Verificadas en Vivo

Todos los valores siguientes provienen directamente de [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) sin interpolación ni datos sintéticos:

| # | Horizonte | Sonda (`label`) | Nivel | Estilo | Sujeto | TTR Base | TTR LLM | Ganancia TTR | Longitud (chars) | Citas `[evt]` | Latencia (ms) | Modo & Gate |
|---:|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `CS-01` (90d) | `CS01_cronica` | `global` | `cronica` | `global` | `0,2674` | `0,5741` | **`+114,7 %`** | `5.765 → 1.525` | `17` | `7.476,20` | ✅ `llm_verified` (`1.00`) |
| 2 | `CS-01` (90d) | `CS01_biografia` | `biography` | `biografia` | `Bruno` | `0,3825` | `0,6050` | **`+58,2 %`** | `3.757 → 1.448` | `9` | `7.425,80` | ✅ `llm_verified` (`1.00`) |
| 3 | `CS-01` (90d) | `CS01_informe` | `global` | `informe` | `global` | `0,2849` | `0,5656` | **`+98,5 %`** | `6.174 → 1.704` | `13` | `10.545,65` | ✅ `llm_verified` (`1.00`) |
| 4 | `CS-01` (90d) | `CS01_genealogia` | `family` | `genealogia` | `Familia Miller` | `0,3592` | `0,5579` | **`+55,3 %`** | `3.762 → 1.671` | `9` | `7.133,49` | ✅ `llm_verified` (`1.00`) |
| 5 | `CS-01` (90d) | `CS01_historia_regional` | `local` | `historia_regional` | `valle` | `0,2694` | `0,5720` | **`+112,3 %`** | `4.346 → 1.666` | `15` | `12.890,26` | ✅ `llm_verified` (`1.00`) |
| 6 | `CS-01` (90d) | `CS01_resumen_politico` | `global` | `resumen_politico` | `global` | `0,2773` | `0,5865` | **`+111,5 %`** | `5.990 → 1.501` | `18` | `7.396,38` | ✅ `llm_verified` (`1.00`) |
| 7 | `CS-03` (25a) | `CS03_bio_deceased` | `biography` | `biografia` | `Bruno ✝` | `0,2809` | `0,5615` | **`+99,9 %`** | `4.041 → 1.274` | `6` | `5.180,37` | ✅ `llm_verified` (`1.00`) |
| 8 | `CS-03` (25a) | `CS03_bio_descendant` | `biography` | `biografia` | `Aarón` (G2) | `0,5891` | `0,6569` | **`+11,5 %`** | `1.101 → 702` | `4` | `3.307,28` | ✅ `llm_verified` (`1.00`) |
| 9 | `CS-03` (25a) | `CS03_chronicle_25y` | `global` | `cronica` | `global` | `0,1564` | `0,6114` | **`+290,9 %`** | `32.645 → 1.606` | `18` | `7.275,43` | ✅ `llm_verified` (`1.00`) |
| 10 | `CS-04` (125a) | `CS04_dynasty` | `family` | `genealogia` | `Familia Thorne` | `0,0915` | `0,4688` | **`+412,3 %`** | `32.874 → 1.361` | `14` | `7.430,96` | ✅ `llm_verified` (`1.00`) |
| 11 | `CS-04` (125a) | `CS04_chronicle_125y` | `global` | `cronica` | `global` | `0,0406` | `0,5254` | **`12,94×`** | `91.746 → 1.332` | `11` | `7.548,18` | ✅ `llm_verified` (`1.00`) |
| 12 | `CS-05` (300a) | `CS05_chronicle_300y` | `global` | `cronica` | `global` | `0,0374` | `0,6223` | **`16,64×`** | `97.645 → 1.430` | `11` | `7.948,06` | ✅ `llm_verified` (`1.00`) |
| 13 | `CS-05` (300a) | `CS05_political_300y` | `global` | `resumen_politico` | `global` | `0,0384` | `0,5928` | **`15,44×`** | `97.872 → 1.355` | `12` | `7.528,43` | ✅ `llm_verified` (`1.00`) |
| 14 | `CS-05` (300a) | `CS05_forensic_300y` | `global` | `informe` | `global` | `0,0390` | `0,6408` | **`16,43×`** | `98.074 → 1.314` | `9` | `7.885,26` | ✅ `llm_verified` (`1.00`) |
| **Σ / μ** | **4 horizontes** | **`14/14` sondas** | **4 niveles** | **6 estilos** | **Aethelgard** | **`0,2224`** | **`0,5815`** | **`+161,5 %`** | **Compresión hasta `98,7 %`** | **`166` (`μ=11,86`)** | **`μ=7.640,84`** | **`14/14` PASS (`100 %`)** |

El hallazgo cuantitativo más relevante es el **fenómeno de divergencia de escala editorial**: mientras la riqueza léxica de las plantillas deterministas colapsa logarítmicamente al acumular siglos de anales (`0,2674 → 0,1564 → 0,0406 → 0,0374`) por repetición de fórmulas estructurales sobre `98 KB` de texto, la síntesis verificada a través del Gate mantiene una riqueza léxica estable en la banda **`0,469–0,657`** (`0,525–0,657` en crónicas globales y biografías; `0,469` en la genealogía Thorne), logrando hasta **`16,64×`** mayor diversidad léxica a `300` años con **`0` citas rotas** y latencia mediana de `7,45 s` (ejecutada fuera del *lock*).

### 4.2 Extractos Verbatim Verificados a través de Tres Siglos (`1200–1500 d. C.`)

Los cuatro fragmentos siguientes son salidas literales sin editar generadas en vivo por `command-a` y aprobadas con `grounding_score = 1.00` durante la ejecución del benchmark oficial:

> **1. Crónica Global (`CS-01` · Año `1200`, `17` citas verificadas, TTR `0,5741`):**  
> *«En el año 1200 d. C., el Valle de Oakhaven en Aethelgard enfrentó una serie de crisis económicas debido a cortes climáticos en las rutas de suministro. La escasez de madera de roble `[evt_001440_0001]` y trigo `[evt_001440_0002]` llevó a la aprobación del "Subsidio Comunal de Harina y Grano" propuesto por Bruno `[evt_001440_0003]`, quien más tarde fue honrado con la erección de la "Piedra del Granero de Oakhaven" `[evt_004320_0006]`. Sin embargo, rumores no confirmados sugirieron que Bruno retuvo sacos de harina para encarecer el pan `[evt_001442_0004]`, lo que contrastó con la memoria familiar del Linaje Miller, que atribuyó el sostenimiento de Oakhaven a los horneros `[evt_004321_0007]».*

> **2. Biografía de Descendiente G2 — Cumplimiento de Neutralidad Causal §16.3 (`CS-03` · Año `1225`, `Aarón`, `4` citas):**  
> *«Aarón, nacido en el año 1201 `[evt_035040_0003]`, fue descendiente de Clotilde y Kaelen, miembros del Gremio Costurero. Durante su juventud, se dedicó a la herrería, específicamente como Herrero Forjador de Herramientas. Sin embargo, en el año 1219, Aarón cambió su vocación a Tasador y Gerente de Aduanas `[evt_665760_0112]`, un cambio influenciado por la demanda laboral generacional. Durante su vida, presenció la muerte de Serafín en 1211 `[evt_385440_0050]` y de Casiano en 1217 `[evt_595680_0095]`, ambos por vejez y sin herederos principales. Estos eventos no tuvieron un impacto directo en la trayectoria de Aarón, quien continuó su carrera en la gestión de aduanas hasta su último registro conocido».*

Obsérvese cómo la regla de roles §16.3 se traduce fielmente a la prosa: `command-a` relata los fallecimientos presenciados por Aarón **sin imputarle ninguna causalidad sobre ellos**.

> **3. Crónica Científica a `125` años (`CS-04` · Año `1325`, `11` citas, TTR `0,5254`):**  
> *«En el año 1323, Xavi 52 descubrió y validó un nuevo material, el 'Laminado Compuesto de Agua-Hierro-Cobre (Gen 3) #31', con una resistencia térmica de 800.5 °C y una rotura de 0.02 `[evt_4309920_1129]`. Ese mismo año, Xavi 52 también validó funcionalmente la tecnología 'Horno de Inducción Eléctrica de Cerámica Ultrarrefractaria de Hierro-Cobre-Grafito (Gen 4) v3', con una eficiencia de 0.72 y un tope térmico de 1650 °C `[evt_4309920_1130]`. Blas 26 replicó y adoptó esta tecnología a través de mentorship `[evt_4309920_1131]».*

> **4. Crónica de Tres Siglos (`CS-05` · Año `1500`, Generación 12 → 13, `11` citas, TTR `0,6223`):**  
> *«En el año 1500, el Valle de Oakhaven presenció una serie de eventos significativos que marcaron el paso de la generación 12 a la 13. Entre los hechos más notables, se registraron los fallecimientos por vejez de Joel 279 y Lope 281, cuyos legados fueron heredados por Amara 323 y Zeno 354, respectivamente, sin pérdida de conocimientos `[evt_10512000_3076, evt_10512000_3077]`. Las alianzas matrimoniales fortalecieron los lazos entre familias: Brais 331 (Familia Thorne) y Amara 353 (Carboneros de Marisma) `[evt_10512000_3078]`, así como Marc 372 (Tramperos de la Taiga) y Zoe 352 (Ermitaños de Santa Bruma) `[evt_10512000_3079]` unieron sus linajes...»*

---

## 5. Expediente Forense, Archivo Frío y Estudio Interactivo

![Diorama conceptual: Observatorio Forense de Tres Alas del Historiador del Mundo](images/v2_05_estudio_forense_y_gate.jpg)
*Ilustración conceptual V2-05: Representación arquitectónica de las tres alas del Estudio del Historiador. Izquierda: cámara de archivos inmutables con registros fechados conectados por filamentos causales; centro: mesa óptica forense de doble lente que separa la cadena causal verificable de las versiones subjetivas y rumores (aislados en una esfera de cuarentena); derecha: galería editorial con los seis volúmenes estilísticos, árbol genealógico interactivo y dossiers exportables.*

### 5.1 Anatomía del Expediente Forense Real (`evt_001440_0003`, PFC §18.2)

La "Prueba de Acontecimiento" definida en PFC §18.2 exige poder seleccionar cualquier hecho histórico y reconstruir de un solo vistazo: (a) sus causas directas e indirectas, (b) el hecho objetivo con sus precondiciones exactas, (c) la separación de roles (§16.3), (d) sus consecuencias inmediatas y diferidas, y (e) el contraste frente a percepciones distorsionadas o propaganda social sin corromper la verdad del simulador.

En el escenario `CS-01`, `reconstruct_event_dossier("evt_001440_0003")` ([`core/world_historian.py`](../../core/world_historian.py#L549-L592)) produjo el expediente forense completo representado en la Figura 3:

![Fig. 3: Prueba Adversarial del Gate y Expediente Forense evt_001440_0003](images/v2_05_fig03_gate_antialucinacion_y_expediente_forense.svg)
*Figura 3: Panel A: resultado empírico de la prueba controlada del Fact-Checking Gate (borrador limpio vs. alucinación inyectada con `evt_999999_9999` y año `2999`) y verificación de consulta transparente sobre el archivo frío de `1.900` eventos en `CS-05`. Panel B: disección completa del expediente real `evt_001440_0003` (`CS-01`), con sus dos crisis antecedentes, seis votantes, cuarentena de propaganda y consecuencia posterior `evt_001442_0004`.*

- **Antecedentes causales (`depth = 1`):** `evt_001440_0001` (corte climático de `madera_roble` en `bosque`) y `evt_001440_0002` (corte simultáneo en `bosque` y `granja` de `trigo`, `harina` y `madera_roble`).
- **Hecho objetivo (`certainty = 0.98`, `hecho_confirmado`, `duration_ticks = 4`):** *Votación legislativa 'Subsidio Comunal de Harina y Grano' (propuesta por Bruno): APROBADA (6 Sí / 0 No / 1 Abst.). Activado 7 días (`-20.0 MP`, `+8 uds`), con tesorería inicial `100.0 MP` y fuentes `["assembly_record", "institutional_archive"]`.*
- **Desglose de roles (§16.3):** `actors = ["Bruno"]`, `other = ["Valia", "Tressa", "Nessa", "Marta", "Julian", "Hal"]`, `affected = []`, `witnesses = []`.
- **Propaganda cuarentenada (`has_social_distortion = True`):** observador `Facción Mercantil Especuladora`, tipo `propaganda` (`T-1442`): *«Rumorean que Bruno retuvo sacos de harina durante la tormenta en granja para encarecer el pan.»*
- **Consecuencia enlazada (`depth = 1`):** `evt_001442_0004` (`rumor_indication`), registrado como hecho de circulación social sin sobrescribir el voto legislativo.
- **Exportación autocontenida:** `export_event_dossier_html()` genera un dossier HTML5 imprimible de **`3.753` bytes** con sello de certeza y cuadrícula visual *Hecho Objetivo vs. Propaganda*.

### 5.2 Continuidad Forense sobre el Archivo Frío tras 3 Siglos (`CS-05`)

Cuando la simulación supera el presupuesto de eventos activos en RAM (`1.200` eventos en `WorldHistory`), el motor archiva los sucesos antiguos en `archived_events` conservando resúmenes e índices causales. Un fallo clásico en motores históricos es perder la resolubilidad de citas antiguas cuando los eventos salen de la memoria caliente.

En `CS-05` (Año `1500`, `300` años de simulación), el sistema gestiona **`1.200` eventos activos + `1.900` archivados (`3.100` totales)** y **`1.649` aristas causales con `0` enlaces rotos**. La consulta directa `reconstruct_event_dossier("evt_035040_0001")` —un suceso ocurrido tres siglos atrás— devuelve `success = True`, `archived = True` y `archived_historian_access_ok = True`, demostrando trazabilidad íntegra a través de la frontera memoria caliente / archivo frío.

### 5.3 Estudio Forense Interactivo, Exportación Anti-XSS y Panel de 8 Métricas PFC §18.1

El Historiador se expone simultáneamente en tres interfaces coherentes:

1. **Estudio Web Interactivo ([`web/historian_studio.js`](../../web/historian_studio.js), `557` líneas):**
   - Selectores sincronizados de los `6` niveles, `6` estilos, catálogo dinámico de sujetos (`get_subject_catalog`) y conmutador de redacción LLM verificada (`use_llm`).
   - **Grafo causal SVG clicable (`_hsRenderCausalGraphSvg`)** con código de color por dominio (crisis en rojo `#ef4444`, leyes/transiciones en ámbar `#f59e0b`, ciencia en esmeralda `#10b981`, linaje en violeta `#a855f7`) y marcador visual `👁` cuando existen percepciones divergentes.
   - **Árbol genealógico SVG interactivo (`_hsRenderFamilyTreeSvg`)** ordenado por generaciones (`G1..Gn`) que permite abrir con un clic la biografía verificada de cualquier antepasado vivo o fallecido ✝.
   - **Endurecimiento anti-DOM-XSS (`CWE-79`):** todas las citas clicables `[evt_...]`, nodos SVG y botones de biografía usan `_hsEsc()` y atributos DOM seguros (`data-eid` / `data-npc` leídos con `this.getAttribute(...)`) en lugar de interpolar cadenas dentro de literales JavaScript `onclick`.
   - **Demos reproducibles de 1 clic (`POST /api/v2/historian/demo`):** `crisis_chain` (tormenta → escasez → ley de emergencia → propaganda especuladora) y `five_generations` (`125` años comprimidos + crónica + expediente destacado), además del comparador visual de Mundos Gemelos (`hsCompareTwinWorlds`).
2. **Exportador Editorial Multi-Formato ([`core/historian_exporter.py`](../../core/historian_exporter.py), `363` líneas):**
   - Exporta tanto crónicas completas como expedientes forenses individuales en **`.html`** (HTML5 autocontenido imprimible con escape universal `html.escape()` en todos los campos), **`.md`** (tablas Markdown auditables) y **`.json`** (carga íntegra reproducible).
3. **Interfaz CLI ([`core/cli_commands.py`](../../core/cli_commands.py#L1074-L1235)):**
   - Comandos `/chronicle [nivel] [sujeto] [--style ...] [--llm] [--export ruta.html|md|json]`, `/event [event_id] [--export ...]`, `/demo <crisis_chain|five_generations> [seed]` y `/pfc_metrics`.

#### Evolución del Tablero Formal PFC §18.1 (`compute_pfc_history_metrics()`) en Aethelgard

El propio Historiador calcula en vivo los `8` criterios formales de evaluación de calidad histórica del documento PFC §18.1 ([`core/world_historian.py`](../../core/world_historian.py#L1048-L1205)). La tabla recoge los valores reales a lo largo de los cinco horizontes simulados:

| Horizonte | Año | Eventos (RAM + Arch.) | Aristas causales (rotas) | Contradicciones biográficas | Legados procesados | Citas crónica global | Grounding Historiador | Velocidad compresión |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`CS-01` (90 días)** | `1200` | `20` (`20 + 0`) | `6` (`0` rotas) | **`0`** (`score 1.0`) | `0` | `20` | **`100 %` (`1.00`)** | `38,54 ms/año` |
| **`CS-02` (1 año)** | `1201` | `11` (`11 + 0`) | `0` (`0` rotas) | **`0`** (`score 1.0`) | `0` | `11` | **`100 %` (`1.00`)** | `18,31 ms/año` |
| **`CS-03` (25 años)** | `1225` | `173` (`173 + 0`) | `60` (`0` rotas) | **`0`** (`score 1.0`) | `47` | `173` | **`100 %` (`1.00`)** | `32,63 ms/año` |
| **`CS-04` (125 años)** | `1325` | `1.153` (`1.153 + 0`) | `582` (`0` rotas) | **`0`** (`score 1.0`) | `313` | `501` (`48` cap.) | **`100 %` (`1.00`)** | `9,94 ms/año` |
| **`CS-05` (300 años)** | `1500` | **`3.100`** (`1.200 + 1.900`) | **`1.649`** (`0` rotas) | **`0`** (`score 1.0`) | `795` | `501` | **`100 %` (`1.00`)** | `52,05 ms/año` |

---

## 6. Limitaciones Honestas y Frontera Abierta

El rigor científico exige documentar no solo lo que el sistema demuestra, sino también la frontera exacta de sus garantías actuales —observada directamente sobre los datos en vivo de este experimento:

1. **Grounding estructural vs. implicación semántica fina (*claim-level NLI*):** `audit_chronicle_grounding()` garantiza matemáticamente `0` identificadores apócrifos, `0` años anacrónicos y presencia obligatoria de citas trazables. No obstante, en la sonda `CS01_biografia` (`Bruno`), `command-a` parafraseó el resultado real `6 Sí / 0 No / 1 Abst.` de `[evt_001440_0003]` como *"aprobada unánimemente"* (estrictamente cierto en cuanto a votos emitidos sin oposición, pero impreciso respecto a la abstención). Eliminar esta clase residual de matices retóricos requiere una segunda etapa de verificación de implicación textual a nivel de proposición atómica (como *FActScore* de Min et al., 2023 o clasificadores NLI locales ligeros).
2. **Ventana de hechos en el empaquetado de prompt (`events[-25:]`):** para mantener una latencia acotada y evitar saturar ventanas de contexto en modelos locales, `_try_llm_verified_polish()` ([`core/world_historian.py`](../../core/world_historian.py#L165)) inyecta los `25` eventos más recientes de la consulta (`max_tokens = 550`). En horizontes de `125–300` años (`1.153–3.100` eventos), la versión determinista cubre hasta `500` eventos fuente en capítulos causales, mientras que la versión LLM sintetiza el tramo reciente de la ventana. Una arquitectura jerárquica *map-reduce* por capítulos causales (`_build_causal_chapters`) permitiría comprimir tres siglos completos con cobertura temporal uniforme en V3.
3. **Dependencia de latencia externa en el proveedor LLM (`3,3–12,9 s`):** aunque la Fase 2 *lock-free* (Bloque 18 H4) garantiza que la simulación nunca se congele durante la redacción, el usuario final sí percibe el tiempo de generación cuando activa `use_llm=true`. El modo determinista instantáneo (`<5 ms`) permanece siempre disponible como línea base auditable y respaldo automático ante caídas o límites de cuota (*rate limits*).

---

## 7. Trazabilidad de Código Fuente, Endpoints, CLI y Suite de Pruebas

Cada afirmación, ecuación y cifra de este artículo enlaza directamente con su implementación y validación automatizada en el repositorio:

| Componente | Archivo en el repositorio | Líneas / Alcance verificado |
|---|---|---|
| **Motor del Historiador (§16)** | [`core/world_historian.py`](../../core/world_historian.py) | `1.205` líneas · `HISTORIAN_STYLES`, `_classify_participant_roles`, `audit_chronicle_grounding`, `_try_llm_verified_polish`, `polish_chronicle_unlocked`, `_build_causal_chapters`, `reconstruct_event_dossier`, `compute_pfc_history_metrics` |
| **Exportador Editorial y Forense** | [`core/historian_exporter.py`](../../core/historian_exporter.py) | `363` líneas · `export_chronicle_{markdown,html}`, `export_event_dossier_{markdown,html}`, escape anti-XSS `_esc` |
| **Rutas HTTP Lock-Free H4 y Demos** | [`core/api_routes.py`](../../core/api_routes.py#L565-L656) | `GET /api/v2/chronicle` (2 fases H4), `/api/v2/historian/catalog`, `/api/v2/historian/event`, `/api/v2/pfc_metrics`, [`POST /api/v2/historian/demo`](../../core/api_routes.py#L1589-L1690) |
| **Estudio Forense Interactivo Web** | [`web/historian_studio.js`](../../web/historian_studio.js) | `557` líneas · Grafo SVG clicable, árbol genealógico SVG, `data-eid`/`data-npc` anti-DOM-XSS, 8 KPIs PFC §18.1, exportación 1 clic |
| **Comandos CLI del Historiador** | [`core/cli_commands.py`](../../core/cli_commands.py#L1074-L1235) | `/chronicle`, `/event`, `/demo`, `/pfc_metrics` |
| **Benchmark Longitudinal + Sondas LLM** | [`experiments/v2_aethelgard_longitudinal.py`](../../experiments/v2_aethelgard_longitudinal.py) | Ejecución reproducible de `90d → 300y` + `14` sondas `command-a` + prueba adversarial del Gate |
| **Dataset Empírico Oficial** | [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) | `~193 KB` (`187.896` bytes LF / `193.190` bytes CRLF) · `all_invariants_ok = true` · `14/14` `llm_verified` · `0` fugas de credenciales |
| **Tests Forenses y de Bloqueo del Gate** | [`tests/test_bloque14_historian_forensics.py`](../../tests/test_bloque14_historian_forensics.py) | Roles §16.3, capítulos causales, Gate anti-alucinación, exportación `.html`/`.md`/`.json` |
| **Tests Estudio Demo y Cierre PFC** | [`tests/test_bloque15_historian_demo_studio.py`](../../tests/test_bloque15_historian_demo_studio.py) · [`tests/test_bloque16_pfc_100_closure.py`](../../tests/test_bloque16_pfc_100_closure.py) | Demos `crisis_chain`/`five_generations`, expediente en archivo frío, 8 métricas PFC §18.1 |
| **Tests Seguridad y Lock-Free H4** | [`tests/test_bloque18_security_and_bugfixes.py`](../../tests/test_bloque18_security_and_bugfixes.py) | Verificación de `polish_chronicle_unlocked`, endurecimiento XSS y regresión (`182/182` PASS) |

---

## 8. Referencias Científicas y Técnicas

1. **Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., & Fung, P. (2023).** *Survey of Hallucination in Natural Language Generation*. ACM Computing Surveys, 55(12), Article 248, 1–38. [https://doi.org/10.1145/3571730](https://doi.org/10.1145/3571730)
2. **Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020).** *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. Advances in Neural Information Processing Systems (NeurIPS 2020), 33, 9459–9474. [https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)
3. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. Proceedings of EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
4. **Min, S., Krishna, K., Lyu, X., Lewis, M., Yih, W., Koh, P. W., Iyyer, M., Zettlemoyer, L., & Hajishirzi, H. (2023).** *FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation*. Proceedings of EMNLP 2023, 12076–12100. [https://doi.org/10.18653/v1/2023.emnlp-main.741](https://doi.org/10.18653/v1/2023.emnlp-main.741)
5. **Manakul, P., Liusie, A., & Gales, M. J. F. (2023).** *SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models*. Proceedings of EMNLP 2023, 9004–9017. [https://doi.org/10.18653/v1/2023.emnlp-main.557](https://doi.org/10.18653/v1/2023.emnlp-main.557)
6. **Asai, A., Wu, Z., Wang, Y., Sil, A., & Hajishirzi, H. (2024).** *Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection*. International Conference on Learning Representations (ICLR 2024). [https://arxiv.org/abs/2310.11511](https://arxiv.org/abs/2310.11511)
7. **Rashkin, H., Nikolaev, V., Lamm, M., Aroyo, L., Collins, M., Das, D., Petrov, S., Tomar, G. S., Turc, I., & Reitter, D. (2023).** *Measuring Attribution in Natural Language Generation Models (AIS)*. Computational Linguistics, 49(4), 777–840. [https://doi.org/10.1162/coli_a_00486](https://doi.org/10.1162/coli_a_00486)
8. **Thorne, J., Vlachos, A., Christodoulopoulos, C., & Mittal, A. (2018).** *FEVER: a Large-scale Dataset for Fact Extraction and VERification*. Proceedings of NAACL-HLT 2018, 809–819. [https://doi.org/10.18653/v1/N18-1074](https://doi.org/10.18653/v1/N18-1074)
9. **Tang, L., Laban, P., & Durrett, G. (2024).** *MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents*. Proceedings of EMNLP 2024. [https://arxiv.org/abs/2404.10774](https://arxiv.org/abs/2404.10774)
10. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
11. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien* (*The Historian's Craft*). Librairie Armand Colin, París.
12. **Carr, E. H. (1961).** *What Is History?*. Macmillan / University of Cambridge (Trevelyan Lectures).
13. **von Ranke, L. (1824).** *Geschichten der romanischen und germanischen Völker von 1494 bis 1514* (Crítica documental y fuentes primarias). G. Reimer, Leipzig/Berlín.
14. **Halbwachs, M. (1950).** *La Mémoire collective*. Presses Universitaires de France, París.
15. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
16. **Tarjan, R. E. (1975).** *Efficiency of a Good But Not Linear Set Union Algorithm*. Journal of the ACM, 22(2), 215–225. [https://doi.org/10.1145/321879.321884](https://doi.org/10.1145/321879.321884)
17. **Templin, M. C. (1957).** *Certain Language Skills in Children: Their Development and Interrelationships* (Fundamentos de *Type-Token Ratio*, TTR). University of Minnesota Press.
18. **OWASP Foundation (2024).** *Cross Site Scripting Prevention Cheat Sheet & DOM-based XSS Prevention (CWE-79)*. [https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
19. **MITRE Corporation (2024).** *CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')*. [https://cwe.mitre.org/data/definitions/79.html](https://cwe.mitre.org/data/definitions/79.html)
20. **W3C (2013).** *PROV-DM: The PROV Data Model — W3C Recommendation* (Trazabilidad forense de entidades, actividades y agentes). [https://www.w3.org/TR/prov-dm/](https://www.w3.org/TR/prov-dm/)

---

[⬅️ V2-04: Simulación Multiescala, Transiciones y Multi-Sociedad](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🏠 Índice Serie V2](README.md) · [▶️ V2-06: Evaluación PFC §18, Ingeniería y Seguridad](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [📚 README Principal](../../README.md)
