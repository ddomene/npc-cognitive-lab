# V2-06 · Evaluación PFC §18, Ingeniería de Producción y Auditoría Forense de Seguridad

> **Serie Científica NPC Cognitive Lab V2 — Parte I (Arquitectura y Fundamentos · Cierre `6/6`)**  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](en/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🇫🇷 Français](fr/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🇩🇪 Deutsch](de/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md)  
> **Documento:** `V2-06` · **Estado:** ✅ Publicado · **Motor evaluado:** `NPC Cognitive Lab v2.0.0` (rama `v2`, `182/182` tests `pytest` en verde)  
> **Dataset empírico:** [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) (`all_invariants_ok = true`, `seed=2026`, `twin_seed=7777`) · **CI:** [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml)

[⬅️ V2-05: El Historiador del Mundo (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🏠 Índice Serie V2](README.md) · [▶️ CS-00: Protocolo Base (T=0)](estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [⏳ Parte II: Estudios Longitudinales](estudios_longitudinales/README.md) · [📚 README Principal](../../README.md)

---

![Portada V2-06: Evaluación Multirrégimen, Ingeniería de Producción y Defensa en Profundidad](images/v2_06_portada_evaluacion_y_seguridad.jpg)
*Ilustración editorial V2-06: Ciudadela computacional de verificación y defensa en profundidad. Los cuatro domos experimentales representan los cuatro regímenes científicos comparados (`control`, `expressive_only`, `scientific_autonomous` y `mixed_society`), coronados por anillos de auditoría multiparámetro PFC §18.1 y protegidos perimetralmente por escudos contra vectores XSS, SSRF, traversal y agotamiento de recursos.*

---

## Resumen Ejecutivo

La transición de un prototipo académico de agentes autónomos a un laboratorio científico reproducible y desplegable en producción exige resolver dos planos igual de críticos: **demostrar empíricamente que el comportamiento emergente supera a una mera fachada narrativa**, y **someter la infraestructura completa (HTTP, concurrencia, persistencia SQLite, empaquetado y seguridad) a una auditoría forense sin concesiones**.

Este sexto y último artículo de la Parte I de la Serie Científica V2 documenta de forma integral los cuatro pilares que cierran la arquitectura **NPC Cognitive Lab v2.0.0**:

1. **Evaluación experimental controlada de 4 regímenes científicos (PFC §18):** en una corrida controlada de `5` días simulados (`pdf1_four_regime_science_comparison`), el régimen `expressive_only` genera `12` ideas narrativas decorativas pero **`0` tecnologías válidas, `0` materiales y `0` productos en mercado (`0,0 %` validez)**; en contraste, `scientific_autonomous` y `mixed_society` falsan `10–11` hipótesis mediante `20–22` ensayos físicos, validan **`8–10` tecnologías (`100 %` validez funcional)**, alcanzan `20` adoptantes y evolucionan el modelo físico de `v1.0.0` a `v1.2.0`.
2. **Validación longitudinal de las 8 dimensiones PFC §18.1 (`90 días` → `300 años`):** en Aethelgard (`CS-05`, año `1500`), el motor alcanza **`3.100` eventos trazables** (`1.200` RAM + `1.900` archivados), **`1.649` aristas causales con `0` enlaces rotos**, **`0` contradicciones biográficas** en los `5` horizontes, `795` legados con `0` clonación automática de `SkillLibrary`, `100 %` de *grounding* del Historiador (`14/14` crónicas en vivo con `command-a`) y un pico de memoria de **`13,91 MB`**.
3. **Ingeniería de producción verificada en CI:** respeto estricto de los `4` presupuestos de líneas (`world_server.py 569/600`, `server.py 259/260`, `main.py 175/180`, `web/index.html 1.948/2.000`), streaming **Server-Sent Events** acotado (`MAX_CONCURRENT_SSE = 16`, HTTP `429`), persistencia SQLite `WAL` a `300` años en **`7.328 KB`** (`555,13 ms` guardado / `226,65 ms` carga), matriz CI **Python `3.11–3.13`** y verificación automática de **empaquetado *wheel* no editable** en entorno aislado `/tmp`.
4. **Post-mortem forense de seguridad (Bloques 7, 9 y 18):** reproducción empírica y remediación definitiva de **14 vulnerabilidades y bugs latentes en el Bloque 18** (`2` Críticos, `6` Altos, `4` Medios, `2` Bajos) —incluidos Reflected XSS en endpoints SVG + CSP *sandbox*, crash `sqlite3.IntegrityError` por `31` colisiones de prefijo en nombres reales, `19` vectores DOM XSS en `onclick`, bypasses SSRF (`::ffff:169.254.169.254`, octal, CRLF), Path Traversal en `world_loader.py` y fuga de conservación de energía acumulada en el DSL— sellados con **`182/182` tests automatizados en verde**.

---

## 1. Evaluación Experimental PFC §18: Cuatro Regímenes y Ocho Dimensiones

### 1.1 Comparativa Controlada de 4 Regímenes Científicos (`pdf1_four_regime_science_comparison`)

Una crítica habitual a los mundos generativos basados en LLMs (Park et al., 2023) consiste en que los agentes pueden *hablar* con elocuencia sobre inventos o experimentos sin que exista ninguna consecuencia física, económica ni falsación empírica real (*teatro narrativo*). Para refutar esta hipótesis de forma medible, [`experiments/v2_experiments.py`](../../experiments/v2_experiments.py) ejecuta un diseño experimental de cuatro brazos con condiciones iniciales idénticas (`5` días simulados), cuyas métricas oficiales se conservan en [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) (`cross_cutting_v2_modules.science_4_regimes`):

![Fig. 1: Comparativa Empírica de 4 Regímenes Científicos y Matriz de 8 Dimensiones PFC §18.1](images/v2_06_fig01_comparativa_4_regimenes_y_8_dimensiones_pfc.svg)
*Figura 1: Panel A: resultados exactos de `pdf1_four_regime_science_comparison` sobre los 4 regímenes (`control`, `expressive_only`, `scientific_autonomous`, `mixed_society`), mostrando la separación tajante entre generación verbal decorativa (`12` ideas, `0` tecnologías) y falsación física real (`10–11` hipótesis falsadas, `8–10` tecnologías válidas al `100 %`). Panel B: las 8 dimensiones formales PFC §18.1 medidas a 300 años (`CS-05`, año `1500`).*

| Métrica experimental (`5` días simulados) | 1. `control` | 2. `expressive_only` | 3. `scientific_autonomous` | 4. `mixed_society` |
|---|---:|---:|---:|---:|
| **Ideas expresivas (solo texto decorativo)** | `0` | **`12`** | `0` | `0` |
| **Investigaciones formales iniciadas** | `0` | `0` | `8` | **`10`** |
| **Hipótesis formuladas / falsadas (Popper)** | `0 / 0` | `0 / 0` | `16` / **`10`** | `20` / **`11`** |
| **Ensayos físicos ejecutados (`trials_count`)** | `0` | `0` | **`22`** | `20` |
| **Materiales emergentes validados** | `0` | `0` | `6` | **`9`** |
| **Tecnologías emergentes validadas** | `0` | `0` | `8` | **`10`** |
| **Tasa de validez funcional** | `0,0 %` | `0,0 %` | **`100,0 %`** | **`100,0 %`** |
| **Productos emergentes en `CityResourceMarket`** | `0` | `0` | `8` | **`10`** |
| **Adoptantes acumulados (`total_adopters`)** | `0` | `0` | **`20`** | **`20`** |
| **Problemas distintos resueltos (`diversity`)** | `0` | `0` | `5` | **`7`** |
| **Modificadores de reglas DSL activos / versión** | `0` (`v1.0.0`) | `0` (`v1.0.0`) | `2` (**`v1.2.0`**) | `2` (**`v1.2.0`**) |
| **Tiempo de ejecución (`elapsed_ms`)** | `3.058,23 ms` | `1.871,83 ms` | `2.776,65 ms` | `2.307,55 ms` |

Dos conclusiones emergen directamente de los datos:

1. **Separación estadística limpia entre retórica y ciencia operativa:** el brazo `expressive_only` produce `12` declaraciones narrativas pero `0` impacto en materiales, `0` productos comercializables y `0` avance del modelo físico (`v1.0.0`).
2. **Ventaja de la diversidad social (`mixed_society` vs. `scientific_autonomous`):** combinar agentes investigadores autónomos con roles productivos y sociales heterogéneos incrementa en un `+25 %` las tecnologías validadas (`8 → 10`), un `+50 %` los materiales emergentes (`6 → 9`) y un `+40 %` la diversidad de problemas resueltos (`5 → 7`) en menor tiempo de reloj (`2,31 s` vs. `2,78 s`), manteniendo un `100 %` de calibración científica y falsación empírica genuina (`55 %` de hipótesis rechazadas en `mixed_society` y `62,5 %` en `scientific_autonomous`, reflejando el rigor popperiano del simulador físico; Popper, 1959).

### 1.2 Consolidado Longitudinal de las 8 Dimensiones PFC §18.1 (`90 días` → `300 años`)

Más allá del experimento científico de corto plazo, `WorldHistorian.compute_pfc_history_metrics()` audita las **8 dimensiones formales de calidad histórica** (PFC §18.1) a lo largo de los cinco horizontes de Aethelgard (`horizons_summary` en el dataset oficial):

| Dimensión PFC §18.1 | `CS-01` (90d · 1200) | `CS-02` (1a · 1201) | `CS-03` (25a · 1225) | `CS-04` (125a · 1325) | `CS-05` (300a · 1500) | Invariante |
|---|---:|---:|---:|---:|---:|---|
| **1. Trazabilidad causal** (ev. / aristas / rotas) | `20` / `6` / `0` | `11` / `0` / `0` | `173` / `60` / `0` | `1.153` / `582` / `0` | **`3.100`** (`1.900` arch.) / `1.649` / `0` | ✅ `0` rotas |
| **2. Coherencia biográfica** (contradicciones) | `0` | `0` | `0` | `0` | `0` | ✅ `0/5` |
| **3. Continuidad generacional** (legados / 0 clon) | `0` / ✔ | `0` / ✔ | `47` / ✔ | `313` / ✔ | **`795`** / ✔ | ✅ `0` clonación |
| **4. Cultura e instituciones** (monum. / relatos) | `1` / `1` | `0` / `0` | `1` / `1` | `6` / `5` | **`12`** / **`12`** | ✅ Divergencia viva |
| **5. Pérdida y redescubrimiento** (aut. olv. / redesc.) | `0` / `0` | `0` / `0` | `0` / `0` | `4` / **`1`** | **`10`** / `0` | ✅ Olvido realista |
| **6. Diversidad histórica** (tipos / fuentes) | `8` / `11` | `4` / `7` | `15` / `18` | **`17`** / **`18`** | `15` / `15` | ✅ Multifonte |
| **7. Fidelidad del Historiador** (grounding) | `1,00` (`6/6` live) | `1,00` | `1,00` (`3/3` live) | `1,00` (`2/2` live) | `1,00` (`3/3` live) | ✅ `14/14` PASS |
| **8. Rendimiento y escala** (wall time / pico RAM) | `79,72 s` | `0,16 s` | `19,99 s` | `18,96 s` | `17,57 s` / **`13,91 MB`** | ✅ `< 14 MB` RAM |

*(Nota: los tiempos totales de `CS-01`, `CS-03`, `CS-04` y `CS-05` incluyen las rondas en vivo contra FreeLLMAPI —en `CS-01` son `6` crónicas + diálogos duales, con `9,48 ms` de compresión pura—; la simulación pura de compresión de `300` años en `CS-05` requirió `15,61 s` bajo `tracemalloc` —`52,05 ms/año`— y `3,65 s` sin perfilador en el mundo gemelo —`12,18 ms/año`— con población sostenida en `260` NPCs activos.)*

---

## 2. Ingeniería de Producción: Presupuestos, SSE, SQLite 300 Años y CI Multi-Versión

La robustez de un simulador de larga duración depende tanto de sus algoritmos cognitivos como de su arquitectura operativa. La Figura 2 resume los cuatro subsistemas de ingeniería de producción consolidados en la versión `2.0.0`.

![Fig. 2: Ingeniería de Producción — Presupuestos, SSE, SQLite 300 Años y CI Wheel](images/v2_06_fig02_arquitectura_produccion_sse_sqlite_ci.svg)
*Figura 2: Cuatro pilares operativos verificados de `NPC Cognitive Lab v2.0.0`: (1) presupuestos estrictos de líneas en 4 archivos críticos, (2) streaming SSE acotado y concurrencia lock-free, (3) benchmark SQLite WAL de 300 años con `0` pérdida de estado, y (4) pipeline CI multi-versión Python `3.11–3.13` con verificación de wheel no editable.*

### 2.1 Disciplina de Modularidad y Presupuestos Estrictos de Líneas

Para evitar la regresión a archivos monolíticos inmanejables, el repositorio impone techos estrictos de líneas verificados en pruebas automatizadas ([`tests/test_bloque17_product_polish.py`](../../tests/test_bloque17_product_polish.py), `test_p6_http_security_headers_and_budgets`):

| Archivo orquestador | Líneas actuales | Techo permitido | Margen | Patrón de delegación aplicado |
|---|---:|---:|---:|---|
| [`core/world_server.py`](../../core/world_server.py) | **`569`** | `600` | `31` líneas (`94,8 %`) | Servicios extraídos a `core/services/era_world_service.py`, `world_historian.py`, `multiscale_engine.py`, `multi_society_engine.py` |
| [`server.py`](../../server.py) | **`259`** | `260` | `1` línea (`99,6 %`) | Tablas de rutas declarativas (`GET_*_ROUTES`, `POST_*_ROUTES`) y SSE externalizados en [`core/api_routes.py`](../../core/api_routes.py) (`1.703` líneas) |
| [`main.py`](../../main.py) | **`175`** | `180` | `5` líneas (`97,2 %`) | Comandos CLI (`/chronicle`, `/event`, `/demo`, `/timeskip`, `/science`, etc.) delegados en [`core/cli_commands.py`](../../core/cli_commands.py) |
| [`web/index.html`](../../web/index.html) | **`1.948`** | `2.000` | `52` líneas (`97,4 %`) | Lógica modular separada en `web/app.js`, `web/historian_studio.js`, `web/cartography_engine.js`, `web/v2_panel.js`, `web/brain_modal.js`, `web/lab_ui.js` |

### 2.2 Streaming Server-Sent Events (`GET /api/v2/stream`) y Control de Concurrencia

El panel de observabilidad en tiempo real consume el flujo push **`GET /api/v2/stream`** (`Content-Type: text/event-stream; charset=utf-8`), implementado en [`core/api_routes.py`](../../core/api_routes.py#L765-L806) siguiendo la especificación WHATWG Server-Sent Events pero con salvaguardas de producción explícitas:

- **Prevención de agotamiento de hilos (DoS):** un `threading.BoundedSemaphore(MAX_CONCURRENT_SSE)` con cupo **`16`** (`MAX_CONCURRENT_SSE = 16`, línea 33) rechaza con **HTTP `429 Too Many Requests`** cualquier conexión excedente sin bloquear el servidor, y garantiza la liberación del *slot* en bloque `finally` ante `BrokenPipeError`, `ConnectionResetError` o cierre controlado por `max_events`.
- **Aislamiento de lectura por pulso:** cada evento `v2_state` adquiere `state_lock` únicamente durante la construcción del snapshot JSON (`build_v2_stream_event`, `<1 ms`), liberándolo inmediatamente antes de escribir al socket y dormir `interval_ms` (`50–30.000 ms`).
- **CORS configurable y cierre determinista:** honra `NPC_CORS_ORIGIN` (eliminando el `*` fijo que evadía políticas de despliegue) y establece `Connection: close` con `handler.close_connection = True` cuando `max_events > 0` para tests y sondas programáticas.
- **Límite de carga útil y cliente LLM *thread-safe*:** toda petición `POST` pasa por `parse_json_request_body()` con tope **`MAX_HTTP_BODY_BYTES = 2 MB`** (HTTP `413` si se excede), mientras [`core/llm_client.py`](../../core/llm_client.py#L108) protege su configuración, telemetría y *router* dual (`command-a` primario + `command-r7b` rápido) con un `threading.RLock()` interno, redacción de secreto (`"has_api_key": bool(self.api_key)`), *stripping* de cadenas `<think>...</think>`, pausado cortés y backoff ante `HTTP 429` respetando `retryAtMs` (acotado a `65 s`). En la corrida longitudinal completa, este cliente logró **`24/26` (`92,31 %`) llamadas exitosas a `73,6 tok/s`** con `0` credenciales expuestas.

### 2.3 Persistencia SQLite `WAL` a 300 Años (`CS-05` Round-Trip)

El subsistema [`memory/persistence.py`](../../memory/persistence.py) opera en modo `PRAGMA journal_mode=WAL` con `PRAGMA foreign_keys=ON` y claves primarias compuestas `(agent_name, id)` en `cortex_memories` y `bitemporal_facts`. La prueba de ida y vuelta sobre el mundo tricentenario `CS-05` (`sqlite_300y_probe`) arrojó:

| Métrica de persistencia (`CS-05`, Año `1500`) | Valor medido | Garantía verificada |
|---|---:|---|
| **Tamaño en disco de la base SQLite** | **`7.328,0 KB`** (`7,16 MB`) | Almacenamiento compacto para 3 siglos completos |
| **Latencia de guardado (`save_world`)** | **`555,13 ms`** | Escritura transaccional íntegra sin corrupción |
| **Latencia de carga (`load_world`)** | **`226,65 ms`** | Restauración sub-cuarto de segundo |
| **Eventos preservados (activos + archivados)** | **`3.100`** (`1.200 + 1.900`) | `100 %` del grafo causal y archivo frío intactos |
| **Población y economía restauradas** | **`260` NPCs · divisa `MP`** | Sincronización completa de `city_market`, calendario y topología (`invariant_ok = true`) |

### 2.4 Empaquetado *Wheel* No Editable (`pyproject.toml`) y CI Multi-Versión

El archivo [`pyproject.toml`](../../pyproject.toml) declara `npc-cognitive-lab` (`v2.0.0`, `requires-python >= 3.10`, dependencia mínima de núcleo `numpy>=1.26.0`, extras opcionales `embeddings` y `dev`) y expone dos *entrypoints* instalables (`npc-lab-server = "server:run_server"` y `npc-lab-cli = "main:main"`), empaquetando explícitamente `core/data/*.json`, `web/*` y `worlds/*/*.json` mediante `setuptools.build_meta` (PEP 517/518/621).

El flujo de integración continua en [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) ejecuta cuatro fases encadenadas sobre **Python `3.11`, `3.12` y `3.13`** (y verificado localmente en **Python `3.14.3`**):

```mermaid
flowchart LR
    S1["1. Matriz Python<br/>ubuntu-latest<br/>3.11 · 3.12 · 3.13<br/>pip install -e .[dev]"] --> S2["2. Regresión CI<br/>25 suites pytest<br/>Bloques 0–18 + API/CLI<br/>+ Router Dual"]
    S2 --> S3["3. Experimentos v2<br/>python -m<br/>experiments.v2_experiments<br/>4 Regímenes + Twins + DSL"]
    S3 --> S4["4. Wheel No Editable<br/>venv /tmp/wheel_verify_venv<br/>pip install . (fuera del repo)<br/>web/ + ≥7 worlds + 8/8 PFC + 1.0"]
```

La Fase 4 resulta crucial en ingeniería de despliegue: crea un entorno virtual virgen en `/tmp/wheel_verify_venv`, ejecuta `pip install .` (instalación **no editable** en `site-packages`), cambia el directorio de trabajo a `/tmp` para romper cualquier dependencia accidental del repositorio local y verifica que `server`, `main`, `web/index.html`, `web/historian_studio.js`, al menos `7` paquetes de `worlds/`, las `8/8` dimensiones de `compute_pfc_history_metrics()` y `grounding_score == 1.0` funcionan de forma completamente autónoma.

---

## 3. Post-Mortem Forense de Seguridad: Defensa en Profundidad (Bloques 7, 9 y 18)

Ningún software complejo alcanza madurez de producción sin auditorías adversarias sistemáticas. Entre el Bloque 7 y el Bloque 18 el proyecto ejecutó tres ciclos completos de auditoría forense combinando análisis AST, revisión línea por línea, fuzzing HTTP de tipos y valores nulos, pruebas de inyección en vivo y pruebas de migración SQLite entre épocas.

![Arquitectura de Defensa en Profundidad en 6 Anillos de NPC Cognitive Lab v2.0](images/v2_06_defensa_en_profundidad_y_ci.svg)
*Esquema arquitectónico V2-06: Modelo de defensa en profundidad en 6 anillos concéntricos (Saltzer & Schroeder, 1975), desde el borde HTTP/CSP/DOM hasta la integridad transaccional de claves compuestas en SQLite y la verificación CI no editable.*

### 3.1 Evolución del Hardening en Bloques 7 y 9 (Cimientos)

Antes de la auditoría integral del Bloque 18, dos oleadas de endurecimiento sentaron la base defensiva:

- **Bloque 7 ([`tests/test_bloque7_hardening_and_parity.py`](../../tests/test_bloque7_hardening_and_parity.py)):** confinamiento estricto de rutas de `/api/persistence/*` dentro de `data/` mediante `os.path.realpath` + `os.path.commonpath` ([`server.py`](../../server.py#L53-L88)), primera barrera anti-SSRF en configuración de endpoint LLM, tope anti-DoS `MAX_HTTP_BODY_BYTES = 2 MB`, compactación LRU acotada de cachés cognitivas, persistencia de inventario y bonos Fase C en SQLite, y eliminación de fugas de léxico medieval en épocas modernas/futuras.
- **Bloque 9 ([`tests/test_bloque9_prerelease_v2.py`](../../tests/test_bloque9_prerelease_v2.py)):** fuzzing HTTP exhaustivo con payloads `null`, listas inesperadas y tipos erróneos sobre todas las rutas v1/v2 logrando **`0` errores HTTP `500`**, recuperación tolerante de JSON estructurado cuando un LLM añade prosa posterior (*trailing prose*), empaquetado inicial en `pyproject.toml`, sincronización de `/api/v2/world/reset` y saneamiento XSS inicial en el frontend.

### 3.2 Post-Mortem Técnico del Bloque 18: 14 Hallazgos Reproducidos y Remediados

Tras completar todas las funcionalidades del PFC (Bloques 10–17), una auditoría adversaria profunda reveló **14 hallazgos reales (`2` Críticos, `6` Altos, `4` Medios y `2` Bajos)** reproducidos en vivo y remediados íntegramente en el Bloque 18 con su suite dedicada [`tests/test_bloque18_security_and_bugfixes.py`](../../tests/test_bloque18_security_and_bugfixes.py) (`546` líneas, `10` pruebas forenses —incluyendo la regresión del modo `continuous` en deliberación autónoma de época descubierta en `CS-05`).

![Fig. 3: Post-Mortem Forense del Hardening de Seguridad (Bloques 7, 9 y 18)](images/v2_06_fig03_postmortem_hardening_bloques_7_9_18.svg)
*Figura 3: Taxonomía de severidad de los 14 hallazgos del Bloque 18 (`14/14` remediados) y matriz forense de los vectores reproducidos frente a sus mitigaciones permanentes en código y tests.*

#### Embudo de Inspección HTTP y Concurrencia Endurecido

```mermaid
flowchart TD
    REQ["Petición HTTP entrante<br/>(GET / POST)"] --> B1{"¿POST: tamaño <= 2 MB<br/>y JSON válido?"}
    B1 -- "No" --> E413["HTTP 400 / 413<br/>Rechazo inmediato"]
    B1 -- "Sí / GET" --> B2{"¿Endpoint SVG<br/>(/avatar, /location/image)?"}
    B2 -- "Sí" --> SVG["C1: _safe_svg_token(hash)<br/>+ CSP default-src 'none'; sandbox<br/>+ X-Content-Type-Options: nosniff"]
    B2 -- "No" --> B3{"¿URL LLM o ruta disco<br/>(/llm/config, /persistence, loader)?"}
    B3 -- "Sí" --> SSRF["H2/H3: rechazo CRLF/octal/0.0.0.0<br/>unwrap IPv4-mapped IPv6 + DNS check<br/>commonpath(realpath) en worlds/ y data/"]
    B3 -- "No" --> B4{"¿Streaming SSE<br/>(/api/v2/stream)?"}
    B4 -- "Sí" --> SSE["H6: BoundedSemaphore(16)<br/>HTTP 429 si lleno + NPC_CORS_ORIGIN"]
    B4 -- "No" --> B5{"¿Ruta I/O LLM<br/>(chat, /chronicle?use_llm)?"}
    B5 -- "Sí" --> UNL["H4/M1: Fase 1 snapshot bajo lock<br/>Fase 2 sin state_lock + LMBionicClient RLock"]
    B5 -- "No" --> LCK["Ruta LOCKED con state_lock<br/>+ validadores _parse_int/_parse_float"]
```

#### Caso Crítico `C1` — Reflected XSS en Endpoints SVG (`CWE-79`)
- **Vector reproducido:** `GET /api/avatar?npc="><script>alert(1)</script><g x="` y `GET /api/location/image?id=...` devolvían HTTP `200` con `Content-Type: image/svg+xml` interpolando directamente el parámetro sin escapar dentro de atributos `id="grad_{name}_{seed}"` sin cabecera CSP.
- **Remediación definitiva:** [`core/visual_assets.py`](../../core/visual_assets.py#L30-L31) sustituye toda interpolación de entrada de usuario en identificadores SVG por `_safe_svg_token("grad"|"clip"|"bg"|"c", seed)` (hash estrictamente alfanumérico), y [`server.py`](../../server.py#L134-L141) añade en `_send_svg_response()` la política estricta `Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; sandbox`, junto con `X-Content-Type-Options: nosniff` y `X-Frame-Options: SAMEORIGIN` en todas las respuestas (W3C CSP Level 3).

#### Caso Crítico `C2` — Crash `sqlite3.IntegrityError` por Colisiones de Prefijo en Nombres Reales
- **Causa raíz descubierta:** `VanguardCognitiveCortex` generaba IDs truncando el nombre del agente a `[:3]` (`mem_mir_bac_0001`) y `BiTemporalMemoryStore` a `[:4]` (`fact_dra._0001`), mientras las tablas SQLite `cortex_memories` y `bitemporal_facts` usaban `id TEXT PRIMARY KEY` global. Una auditoría sobre el catálogo real descubrió **`31` grupos de colisión real en Aethelgard** (`Mira`/`Mirabel`, `Silas`/`Silverio`/`Silvano`, `Dorian`/`Dorotea`, `Callum`/`Calixto`, `Tariq`/`Tarik`, etc.) y `1` en `contemporary_2026` (`Dra. Elena Rivas`/`Dra. Nadia Benítez`). Además, restaurar `_item_counter` usando `COUNT(*)` provocaba colisiones silenciosas tras podas previas.
- **Remediación no destructiva:** migración automática de esquema en [`memory/persistence.py`](../../memory/persistence.py#L156-L255) a **`PRIMARY KEY (agent_name, id)`** preservando intactas bases de datos previas, hash determinista de `6` caracteres del nombre completo en nuevos IDs y recuperación del máximo sufijo entero real al cargar:

```mermaid
sequenceDiagram
    autonumber
    participant DB as "SQLite legacy (id TEXT PRIMARY KEY)"
    participant Mig as "persistence.py (_init_db)"
    participant Cortex as "CognitiveCortex / BiTemporal"

    Mig->>DB: PRAGMA table_info(cortex_memories) + bitemporal_facts
    alt Esquema antiguo (PK simple en id)
        Mig->>DB: CREATE TABLE *_v2 (..., PRIMARY KEY (agent_name, id))
        Mig->>DB: INSERT OR IGNORE INTO *_v2 SELECT * FROM *
        Mig->>DB: DROP TABLE * + ALTER TABLE *_v2 RENAME TO *
    end
    Cortex->>Cortex: IDs con hash estable 6 chars del nombre completo
    Cortex->>DB: save_world(Mira + Mirabel + 31 grupos colisión) → 0 IntegrityError
    Mig->>Cortex: load_world() → restaura _item_counter = max(sufijo_entero_real)
```

#### Resumen Completo de Hallazgos Altos (`H1–H6`), Medios (`M1–M4`) y Bajos (`L1–L2`)

| ID | CWE / Clase | Vulnerabilidad / Bug reproducido antes del Bloque 18 | Remediación verificada en código y tests |
|---|---|---|---|
| **`H1`** | `CWE-79` DOM XSS | `19` manejadores `onclick="fn('${esc(val)}')"` en `web/*.js` rompían con apóstrofos (`O'Brien`) y permitían ejecución JS (`');alert(1)//`); `brain_modal.js` inyectaba `innerHTML` sin escapar; `historian_studio.js` truncaba después de escapar | Migración integral a atributos HTML seguros `data-*` (`this.dataset.*` / `this.getAttribute('data-eid')`), escape completo con `_bmEsc()` y truncado previo al escape |
| **`H2`** | `CWE-918` / `CWE-113` | `_validate_llm_endpoint_url()` aceptaba CRLF (`\r\n`), `0.0.0.0`, `[::]`, fragmentos `#`, IPv4 mapeada en IPv6 (`[::ffff:169.254.169.254]`), punto final FQDN (`metadata.google.internal.`), IP decimal (`2852039166`) y octal (`0177.0.0.1`) | Endurecimiento completo en [`core/api_routes.py`](../../core/api_routes.py#L102-L179): rechazo de controles/credenciales/fragmentos, bloqueo de notaciones numéricas no canónicas, unwrap de `ip.ipv4_mapped`, bloqueo de metadatos cloud y chequeo DNS en modo remoto |
| **`H3`** | `CWE-22` Path Traversal | `load_world_package('../eras/future_2500')` leía ficheros JSON arbitrarios fuera de `worlds/` | Rechazo explícito de `/`, `\`, `..`, NUL y rutas absolutas + verificación `os.path.commonpath([realpath(cand), realpath(worlds_dir)])` en [`core/world_loader.py`](../../core/world_loader.py#L179) |
| **`H4`** | Concurrencia / Bug | `WorldHistorian` invocaba `llm.generate_response()` (inexistente en `LMBionicClient`) y `/api/v2/chronicle` retenía `state_lock` durante toda la inferencia HTTP | Implementado [`LMBionicClient.generate_response()`](../../core/llm_client.py#L504) + desacople en 2 fases `polish_chronicle_unlocked()` en [`core/api_routes.py`](../../core/api_routes.py#L565-L626) |
| **`H5`** | Integridad de estado | Cargar SQLite de `future_2500` (`48×200`, `CS`, bioma expandido) sobre servidor medieval dejaba `MP`, `harina`/`trigo`, calendario `96×365` y perdía biomas dinámicos | Sincronización total de `city_market`, `ticks_per_day`, `days_per_year` y `topology.to_dict()` al persistir y restaurar en [`memory/persistence.py`](../../memory/persistence.py) |
| **`H6`** | `CWE-400` DoS / CORS | `stream_v2_sse` enviaba `Access-Control-Allow-Origin: *` ignorando `NPC_CORS_ORIGIN` y permitía infinitas conexiones SSE simultáneas | Uso de `NPC_CORS_ORIGIN` + `BoundedSemaphore(16)` respondiendo HTTP `429` y liberación garantizada en `finally` ([`core/api_routes.py`](../../core/api_routes.py#L765-L806)) |
| **`M1`** | `CWE-362` Race Cond. | `_post_chat_say`/`_whisper` (`UNLOCKED`) leían `ws.locations`/`ws.npcs` sin lock; `LMBionicClient` mutaba métricas sin sincronización | Resolución de *defaults* bajo `ws.state_lock` y `threading.RLock()` interno en [`core/llm_client.py`](../../core/llm_client.py#L108) |
| **`M2`** | Validación / Física DSL | Payloads malformados provocaban HTTP `500` en `/api/v2/rules/propose`; dos reglas `1.08×` apiladas sobre eficiencia `0.88` producían `1.026 > 1.0`; `multiscale/advance` aceptaba `bool` | Validación defensiva de tipos/finitud y chequeo de producto acumulado en [`core/world_rules_dsl.py`](../../core/world_rules_dsl.py#L262) (`1.026 > 1.0` rechazado en `dsl_sandbox_audit`); migración a `_parse_int()` |
| **`M3`** | Lógica multiépoca / Gate | `configure_demography` imponía piso medieval `210`; `_YEAR_RE` omitía `"en 2999"`; `generate_biography("   ")` lanzaba `IndexError` | Piso dinámico `max(10, len(self.npcs))`, `_YEAR_RE` ampliado (bloqueando `2999` en la prueba adversarial) y guarda contra cadenas vacías |
| **`M4`** | DoS local CLI | `/timeskip 99999 century` colgaba el proceso simulando casi `10` millones de años; `"--5"` rompía el parseo | Límites superiores homogéneos con REST API (`years <= 200`, `decades <= 20`) y parseo seguro en [`core/cli_commands.py`](../../core/cli_commands.py) |
| **`L1–L2`** | Calidad / UI | `2` ramas duplicadas inalcanzables en tocados SVG (`visual_assets.py`) y `11` IDs DOM huérfanos en `web/*.js` | Tocados restaurados y referencias DOM sincronizadas con `web/index.html` (`hud-tick-counter`) |

---

## 4. Suite de Regresión (`182/182` PASS) y Puente a la Parte II

El conjunto completo de verificación automatizada comprende **`35` archivos de pruebas en `tests/`**, con **`182` casos `pytest` en verde**:

- **`172` tests en bloque principal** (Bloques `0–18`, arquitectura backend, modularización, API/CLI v2, router dual LLM, seguridad y regresión).
- **`7` tests ONNX / embeddings semánticos** ejecutados en proceso dedicado ([`tests/test_phase2_research.py`](../../tests/test_phase2_research.py)).
- **`3` tests ONNX de salud, justicia y evaluación** ejecutados en proceso dedicado ([`tests/test_phase8_health_justice_and_eval.py`](../../tests/test_phase8_health_justice_and_eval.py)).

Con este artículo queda cerrada y auditada la **Parte I — Arquitectura y Fundamentos de NPC Cognitive Lab v2 (`6/6`)**. A partir de aquí, la **Parte II — Subserie de Casos de Estudio Longitudinales sobre Aethelgard ([`CS-00` a `CS-05`](estudios_longitudinales/README.md))** somete exactamente este motor verificado a seis entregas experimentales dedicadas (`T = 0`, `90 días` vs. Serie V1, `1 año`, `25 años`, `125 años` y `300 años` + Mundos Gemelos), analizando en profundidad la dinámica demográfica, económica, científica y narrativa emergente sobre datos empíricos completos.

---

## 5. Trazabilidad Directa al Código Fuente, CI y Suites de Pruebas

| Área | Archivos auditados en el repositorio |
|---|---|
| **Evaluación 4 Regímenes y Benchmark Longitudinal** | [`experiments/v2_experiments.py`](../../experiments/v2_experiments.py) · [`experiments/v2_aethelgard_longitudinal.py`](../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) |
| **Métricas Formales PFC §18.1** | [`core/world_historian.py`](../../core/world_historian.py#L1048-L1205) (`compute_pfc_history_metrics`) |
| **Servidor HTTP, CSP SVG y Confinamiento `data/`** | [`server.py`](../../server.py) (`259/260` líneas) · [`core/visual_assets.py`](../../core/visual_assets.py#L30-L31) |
| **SSE Acotado, SSRF/CRLF y Rutas Lock-Free** | [`core/api_routes.py`](../../core/api_routes.py#L32-L179) · [`core/api_routes.py`](../../core/api_routes.py#L765-L806) · [`core/world_loader.py`](../../core/world_loader.py#L179) |
| **Persistencia SQLite WAL y PK Compuesta** | [`memory/persistence.py`](../../memory/persistence.py#L93-L266) · [`memory/cognitive_cortex.py`](../../memory/cognitive_cortex.py) · [`memory/bi_temporal.py`](../../memory/bi_temporal.py) |
| **Cliente LLM Dual, `RLock` y Redacción Bearer** | [`core/llm_client.py`](../../core/llm_client.py#L90-L325) · [`core/llm_client.py`](../../core/llm_client.py#L504-L570) |
| **Conservación Acumulada DSL** | [`core/world_rules_dsl.py`](../../core/world_rules_dsl.py#L205-L275) |
| **Empaquetado Wheel y CI Multi-Versión** | [`pyproject.toml`](../../pyproject.toml) · [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) |
| **Suites de Hardening y Cierre (`B7`, `B9`, `B17`, `B18`)** | [`tests/test_bloque7_hardening_and_parity.py`](../../tests/test_bloque7_hardening_and_parity.py) · [`tests/test_bloque9_prerelease_v2.py`](../../tests/test_bloque9_prerelease_v2.py) · [`tests/test_bloque17_product_polish.py`](../../tests/test_bloque17_product_polish.py) · [`tests/test_bloque18_security_and_bugfixes.py`](../../tests/test_bloque18_security_and_bugfixes.py) |

---

## 6. Referencias Científicas, Estándares de Seguridad e Ingeniería

1. **Popper, K. R. (1959).** *The Logic of Scientific Discovery* (Falsacionismo empírico como criterio de demarcación científica). Hutchinson, Londres.
2. **Saltzer, J. H., & Schroeder, M. D. (1975).** *The Protection of Information in Computer Systems* (Principios de privilegio mínimo, mediación completa y defensa en profundidad). Proceedings of the IEEE, 63(9), 1278–1308. [https://doi.org/10.1109/PROC.1975.9939](https://doi.org/10.1109/PROC.1975.9939)
3. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
4. **Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. [https://arxiv.org/abs/2502.08691](https://arxiv.org/abs/2502.08691)
5. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization*. arXiv:2411.00114. [https://arxiv.org/abs/2411.00114](https://arxiv.org/abs/2411.00114)
6. **OWASP Foundation (2024).** *OWASP Application Security Verification Standard (ASVS) v4.0.3*. [https://owasp.org/www-project-application-security-verification-standard/](https://owasp.org/www-project-application-security-verification-standard/)
7. **OWASP Foundation (2024).** *Server-Side Request Forgery (SSRF) Prevention Cheat Sheet*. [https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
8. **OWASP Foundation (2024).** *DOM based XSS Prevention Cheat Sheet & Content Security Policy Cheat Sheet*. [https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
9. **W3C (2024).** *Content Security Policy Level 3 — W3C Working Draft* (Aislamiento `default-src 'none'; sandbox` para documentos SVG). [https://www.w3.org/TR/CSP3/](https://www.w3.org/TR/CSP3/)
10. **MITRE Corporation (2024).** *CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')*. [https://cwe.mitre.org/data/definitions/79.html](https://cwe.mitre.org/data/definitions/79.html)
11. **MITRE Corporation (2024).** *CWE-918: Server-Side Request Forgery (SSRF)* & *CWE-113: HTTP Response/Request Splitting (CRLF Injection)*. [https://cwe.mitre.org/data/definitions/918.html](https://cwe.mitre.org/data/definitions/918.html)
12. **MITRE Corporation (2024).** *CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')*. [https://cwe.mitre.org/data/definitions/22.html](https://cwe.mitre.org/data/definitions/22.html)
13. **MITRE Corporation (2024).** *CWE-400: Uncontrolled Resource Consumption* & *CWE-362: Concurrent Execution using Shared Resource with Improper Synchronization ('Race Condition')*. [https://cwe.mitre.org/data/definitions/400.html](https://cwe.mitre.org/data/definitions/400.html)
14. **WHATWG (2024).** *HTML Living Standard — §9.2 Server-Sent Events (`text/event-stream`)*. [https://html.spec.whatwg.org/multipage/server-sent-events.html](https://html.spec.whatwg.org/multipage/server-sent-events.html)
15. **Hipp, D. R. / SQLite Consortium (2024).** *Write-Ahead Logging (`PRAGMA journal_mode=WAL`) & Foreign Key Support (`PRAGMA foreign_keys=ON`)*. [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
16. **Python Packaging Authority (PyPA) (2020–2024).** *PEP 517 (Build-System Independent Builds), PEP 518 (`pyproject.toml`) & PEP 621 (Storing Project Metadata in `pyproject.toml`)*. [https://peps.python.org/pep-0621/](https://peps.python.org/pep-0621/)
17. **Fowler, M. (2006 / 2024).** *Continuous Integration* (Verificación automatizada multi-versión y empaquetado reproducible). [https://martinfowler.com/articles/continuousIntegration.html](https://martinfowler.com/articles/continuousIntegration.html)
18. **Zeller, A., Gopinath, R., Böhme, M., Fraser, G., & Holler, C. (2023).** *The Fuzzing Book: Tools and Techniques for Generating Software Tests*. CISPA Helmholtz Center for Information Security. [https://www.fuzzingbook.org/](https://www.fuzzingbook.org/)
19. **IETF (2022).** *RFC 9110: HTTP Semantics* (Cabeceras de seguridad, códigos `413`/`429` y validación estricta de sintaxis). [https://www.rfc-editor.org/rfc/rfc9110](https://www.rfc-editor.org/rfc/rfc9110)
20. **NIST (2022).** *Secure Software Development Framework (SSDF) Version 1.1 (NIST SP 800-218)*. National Institute of Standards and Technology. [https://doi.org/10.6028/NIST.SP.800-218](https://doi.org/10.6028/NIST.SP.800-218)

---

[⬅️ V2-05: El Historiador del Mundo (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🏠 Índice Serie V2](README.md) · [▶️ CS-00: Protocolo Base (T=0)](estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [⏳ Parte II: Estudios Longitudinales](estudios_longitudinales/README.md) · [📚 README Principal](../../README.md)
