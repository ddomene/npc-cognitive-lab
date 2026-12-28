# CS-00 · Protocolo Experimental Longitudinal y Anatomía Base de Aethelgard v2 (`T = 0`)

> **Subserie de Casos de Estudio Longitudinales sobre Aethelgard v2 (`CS-00` de `05`)**  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](../en/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [🇫🇷 Français](../fr/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [🇩🇪 Deutsch](../de/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md)  
> **Horizonte:** `T = 0` (`Año 1200 d. C.`, `tick = 0`) · **Estado:** ✅ Publicado · **Motor:** `NPC Cognitive Lab v2.0.0` (`182/182` tests `pytest` PASS)  
> **Script reproducible:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) · **Dataset oficial:** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`report_version = 2.1.0`, `seed = 2026`, `twin_seed = 7777`, `all_invariants_ok = true`)

[⬅️ V2-06: Evaluación PFC §18 y Seguridad](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🏠 Índice Estudios Longitudinales](README.md) · [▶️ CS-01: Horizonte 90 Días (V2 vs V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [📚 Índice Serie V2](../README.md) · [🌹 Comparar con Serie V1 (90 días)](../../articles/salon_de_las_rosas/README.md) · [🏠 README Principal](../../../README.md)

---

![Portada Cartográfica CS-00: Grafo Topológico Real de Aethelgard T=0 y Escalera Longitudinal de Tres Siglos](images/cs_00_portada_protocolo_aethelgard_t0.svg)
*Portada cartográfica CS-00: Grafo topológico real de los 20 biomas y 30 pasos de Aethelgard en `T = 0` (`aethelgard_oakhaven_1200`, número en cada nodo = NPCs residentes) proyectado sobre los seis hitos del protocolo longitudinal (`CS-00` a `CS-05`, de `0` a `10,51` millones de ticks) y su bifurcación contrafactual hacia el Mundo Gemelo (`twin_seed = 7777`).*

---

## Resumen Ejecutivo

En simulación social basada en agentes (*Agent-Based Modeling*, ABM), presentar resultados sobre un horizonte prolongado sin fijar antes un contrato metodológico transparente —describiendo exactamente el estado inicial, la semilla pseudoaleatoria, la correspondencia con líneas base previas y los invariantes de falsación— dificulta distinguir la emergencia genuina del sesgo de selección (Grimm et al., 2006, 2020; Peng, 2011).

Este documento inaugural (`CS-00`) establece el **protocolo experimental reproducible** y la **anatomía exacta en `T = 0` (`Año 1200 d. C.`)** que comparten los cinco estudios longitudinales posteriores de la Parte II (`CS-01`: `90 días`, `CS-02`: `1 año`, `CS-03`: `25 años`, `CS-04`: `125 años` y `CS-05`: `300 años` + Mundos Gemelos). Las características definitorias del experimento son:

1. **Equivalencia *ceteris paribus* con la Serie V1 en `90` días:** se utiliza exactamente el mismo mundo base que en *Aethelgard v40* —**`20` biomas, `30` pasos, `162` salas, `100` solares construibles, `205` ciudadanos iniciales con `205` oficios únicos (`100 %`), `92` linajes y calendario de `96` ticks/día (`8.640` ticks en `90` días)**— cargado ahora de forma 100 % declarativa desde [`worlds/aethelgard_oakhaven_1200/`](../../../worlds/aethelgard_oakhaven_1200/manifest.json).
2. **Aislamiento limpio entre horizontes y semillas fijadas:** cada caso de estudio (`CS-01`..`CS-05`) se inicializa desde una instancia fresca en `T = 0` con semilla primaria **`seed = 2026`** (y **`twin_seed = 7777`** para el experimento contrafactual de `300` años en `CS-05`), evitando cualquier contaminación residual entre horizontes.
3. **Evaluación híbrida determinista + LLM dual en vivo:** la batería completa se ejecuta en `184.676,67 ms` (`3 min 05 s`) integrando simulación determinista reproducible y **`26` rondas de inferencia real** (`command-a` primario + `command-r7b` rápido vía FreeLLMAPI, `24/26` éxito = `92,31 %`, `73,6 tok/s`, embeddings locales CPU desacoplados y `0` fugas de credenciales).
4. **Contrato de `12` invariantes duros (`all_invariants_ok = true`):** el script solo certifica el reporte si se cumplen simultáneamente `0` aristas causales rotas, `0` contradicciones biográficas, `0` clonación automática de habilidades, `grounding_score = 1.0`, invariancia de ritmo anual, persistencia SQLite íntegra a `300` años y divergencia verificada entre Mundos Gemelos.

---

## 1. Por Qué Aethelgard (`aethelgard_oakhaven_1200`) y Correspondencia V1 vs. V2

Aunque **NPC Cognitive Lab v2** es un motor universal multiépoca capaz de ejecutar Antigüedad (`100 d. C.`), Era Contemporánea (`2026`) y Estación Orbital (`2500`), elegir **Aethelgard (`aethelgard_oakhaven_1200`)** como escenario protagonista de la subserie longitudinal responde a una decisión metodológica precisa: habilitar una **comparativa empírica directa contra la Serie V1** ([Artículos 01–06](../../articles/README.md) y [El Salón de las Rosas, 90 días](../../articles/salon_de_las_rosas/README.md)) en el punto de anclaje común de **`90` días (`8.640` ticks)** y extender después esa misma sociedad a escalas temporales **hasta `1.217×` más largas** (`300` años = `10.512.000` ticks).

### 1.1 Matriz de Correspondencia de Métricas: Serie V1 (`v40`) vs. Serie V2 (`v2.0`)

| Eje de medición | Serie V1 (`Aethelgard v40`, hasta `90–91` días) | Serie V2 (`Aethelgard v2.0`, `90 días → 300 años`) | Punto de contraste directo |
|---|---|---|---|
| **Topología y escala inicial** | `20` biomas hardcodeados, `162` salas, `205` NPCs (`96` ticks/día) | Mismos `20` biomas, `30` pasos, `162` salas, `100` solares y `205` NPCs cargados desde JSON declarativo | `CS-00` (`T=0`) y `CS-01` (`90d`) |
| **Memoria individual y diálogo** | Córtex 6-modal, *Bi-Temporal*, *Core Memory*, *Dreaming*, *ExpeL*, `FastDecisionGate`, TTR y FACS en diálogo | Mismo córtex + citas automáticas de monumentos y relatos familiares en disputa en diálogo vivo (`say`/`whisper` + `command-a`/`command-r7b`) | `CS-01` (`90d`), `CS-03` (`25a`), `CS-04` (`125a`) |
| **Historia y causalidad** | Log de eventos plano por sesión (sin grafo causal ni percepciones separadas) | `WorldHistoryEngine` (DAG causal dirigido, `0` aristas rotas, archivo frío no destructivo, cuarentena Hecho vs. Propaganda) | `CS-01` (`evt_001440_0003`) → `CS-05` (`3.100` ev.) |
| **Demografía y continuidad** | Prueba aislada de `3` años (`Art. 05`) sin herencia multicapa ni evolución cultural | Herencia en `7` capas sin clonar `SkillLibrary`, variación vocacional, monumentos con olvido de autoría, `5`–`13` generaciones | `CS-03` (`25a`), `CS-04` (`125a`), `CS-05` (`300a`) |
| **Ciencia y economía** | Mercado territorial clima→pasos→precios con *commodities* estáticos | Motor científico 8 fases + `OpenInventionGenerator` + adopción de inventos emergentes en `CityResourceMarket` + sandbox DSL | `CS-01` → `CS-05` (`85` techs, `74` materiales) |
| **Narración y verificación** | Resúmenes manuales / pruebas de memoria puntual (`LongMemEval` `19/20`) | `WorldHistorian (§16)`: `6` niveles × `6` estilos, Fact-Checking Gate matemático (`14/14` live `grounding = 1.0`), exportación `.html`/`.md`/`.json` | `CS-01`, `CS-03`, `CS-04`, `CS-05` |
| **Persistencia y rendimiento** | SQLite `WAL` `30` días (`1,64 MB`), `tracemalloc` (`4,02 MB`) | SQLite `WAL` PK compuesta `300` años (`7,16 MB`, `555 ms` save / `227 ms` load), `13,91 MB` pico RAM, `12,18 ms/año` (`52,05 ms/año` con `tracemalloc`) | `CS-01` → `CS-05` |

---

## 2. Anatomía Base Exacta de Aethelgard en `T = 0` (`Año 1200 d. C.`)

Todo número de esta sección proviene directamente de la instantánea `CS-00_baseline` en [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) y de la carga determinista de [`worlds/aethelgard_oakhaven_1200/`](../../../worlds/aethelgard_oakhaven_1200/manifest.json) (tiempo de inicialización y auditoría base: `4.269,35 ms`).

### 2.1 Hidratación Declarativa de `T = 0`

```mermaid
graph TD
    subgraph PKG["Paquete Declarativo worlds/aethelgard_oakhaven_1200/"]
        M["manifest.json<br/>(era=aethelgard_medieval · año 1200 · hub=valle)"]
        B["biomes.json<br/>(20 biomas · 30 pasos climáticos)"]
        L["locations.json<br/>(162 salas transitables)"]
        P["plots.json<br/>(100 solares construibles)"]
    end

    subgraph CORE["WorldServer en T = 0 (tick = 0 · seed = 2026)"]
        TOP["SpatialTopology<br/>(grafo 20 nodos · 30 aristas)"]
        POP["Población Inicial<br/>(205 NPCs · 205 oficios · 92 linajes)"]
        KIN["KinshipSystem<br/>(11 matrimonios · 30 descendientes / 47 vínculos)"]
        CONT["ContinuityEngine<br/>(4 instituciones · 2 prácticas)"]
        SCI["ScienceEngine v1.0.0<br/>(15 materiales · 5 fuentes energía)"]
        MS["MultiSocietyEngine<br/>(3 sociedades vecinas en año 1200)"]
    end

    PKG --> TOP
    PKG --> POP
    POP --> KIN
    M --> CONT
    M --> SCI
    M --> MS
    CORE --> SNAP["Snapshot T0_Y1200<br/>events=0 · contradictions=0 · grounding=1.0"]
```

### 2.2 Estructura Territorial: 12 Biomas Núcleo vs. 8 Biomas de Frontera

La geografía de Aethelgard no es uniforme: se articula deliberadamente en **dos anillos estructurales** que condicionan las rutas comerciales, el impacto de tormentas sobre precios y la dispersión demográfica a lo largo de tres siglos (Figura 1):

![Fig. 1: Anatomía Territorial de Aethelgard en T = 0 (20 Biomas, 162 Salas, 100 Solares y 205 NPCs)](images/cs_00_fig01_anatomia_territorial_20_biomas.svg)
*Figura 1: Distribución exacta de residentes (`205`), salas (`162`) y solares construibles (`100`) en los 20 biomas de Aethelgard en `T = 0`. Los 12 biomas núcleo (azul) concentran el `91,2 %` de la población (`187` NPCs) y el `100 %` de los solares urbanos/productivos; los 8 biomas de frontera (ámbar) actúan como enclaves remotos (`18` NPCs, `8,8 %`) y reservas de recursos.*

| Anillo territorial | Biomas incluidos | Salas (`Σ=162`) | Solares (`Σ=100`) | NPCs en `T=0` (`Σ=205`) | Papel sistémico en la simulación |
|---|---|---:|---:|---:|---|
| **Hub Central (`1`)** | `valle` (*Poblado del Valle — Oakhaven*) | `14` | `9` | **`27`** (`13,2 %`) | Plaza mayor, asamblea legislativa, mercado central y nodo de convergencia de pasos |
| **Anillo Núcleo (`11`)** | `costa` (`20`), `bosque` (`19`), `granja` (`18`), `cantera` (`16`), `volcan` (`16`), `lago` (`15`), `desierto` (`15`), `montana` (`14`), `pantano` (`14`), `isla` (`10`), `subterraneo` (`3`) | `119` | `91` | **`160`** (`78,0 %`) | Abastecimiento primario (`trigo`, `harina`, `madera_roble`, minerales) y expansión inmobiliaria (`8–9` solares c/u) |
| **Anillo Frontera (`8`)** | `fiordos` (`3`), `ceniza` (`3`), `monolitos` (`3`), `tundra` (`3`), `delta` (`2`), `canon` (`2`), `estepa` (`1`), `selva` (`1`) | `29` | `0` | **`18`** (`8,8 %`) | Zonas periféricas de baja densidad (`3–4` salas c/u), rutas largas y difusión retardada de innovaciones y rumores |
| **Total Aethelgard** | **`20` biomas conectados por `30` `SpatialPass`** | **`162`** | **`100`** | **`205`** (`100 %`) | Topología 100 % declarativa sin recuentos fijos |

### 2.3 Demografía, Facciones, Instituciones y Linajes Fundacionales en `T = 0`

![Fig. 2: Estructura Demográfica, Política y Genealógica Inicial de Aethelgard en T = 0](images/cs_00_fig02_demografia_facciones_y_linajes_t0.svg)
*Figura 2: Pirámide de edades inicial (media `38,04` años), distribución política de las cuatro facciones fundacionales, instituciones/prácticas culturales y los 12 linajes más numerosos de los 92 registrados en `T = 0`.*

Los parámetros exactos del censo `T = 0` garantizan diversidad ocupacional y viabilidad demográfica sin requerir intervenciones artificiales en horizontes multicentenarios:

- **Cohorte demográfica inicial (`205` NPCs):** rango de edad `18–68` años (**media `38,04` años**): `18–29` años (`63` · `30,7 %`), `30–44` años (`75` · `36,6 %`), `45–59` años (`57` · `27,8 %`) y `60–68` años (`10` · `4,9 %`); estadios vitales `203` adultos y `2` ancianos; género `120` masculino (`58,5 %`) y `85` femenino (`41,5 %`); ritmos circadianos **`180` diurnos (`87,8 %`) y `25` nocturnos (`12,2 %`)** (incluyendo el ecosistema nocturno del Salón de las Rosas estudiado en la Serie V1).
- **Ocupación y parentesco fundacional:** **`205` oficios únicos (`100 %` especialización inicial)** agrupados en **`92` familias y comunidades** (encabezadas por `Familia Thorne` con `7` miembros, seguida por `Beaumont`, `Sterling`, `Vane`, `Al-Khatib`, `Frostborn` y `Comunidad El Roble` con `6` miembros cada una), **`11` matrimonios activos (`22` casados / `183` solteros)** y **`30` descendientes con filiación (`47` vínculos parentales)** pre-registrados en `KinshipSystem`.
- **Equilibrio político e institucional (`T = 0`):**
  - *Facciones:* `Gremio de Artesanos y Obradores del Valle` (**`148`**, `72,2 %`), `Cámara Mercantil y Aduanas de Bahiagris` (**`27`**, `13,2 %`), `Guardia Comarcal y Patrulla de Pasos` (**`18`**, `8,8 %`) y `Círculo Erudito y Sacerdotal del Alba` (**`12`**, `5,9 %`).
  - *Instituciones fundacionales (`4` activas):* `Gremio de Obradores de Oakhaven` (`guild`), `Academia de Gramática y Tratados` (`school`), `Archivo del Templo del Alba` (`archive`) y `Cámara Mercantil de Bahiagris` (`chamber`).
  - *Prácticas culturales (`2` activas):* `Feria de la Cosecha y el Pan` (`feria_cosecha`) y `Vigilia de los Maestros de Taller` (`vigilia_forja`).
- **Base económica y física (`model_version = "1.0.0"`):** `5` *commodities* esenciales en `CityResourceMarket` (`trigo`, `harina`, `madera_roble`, `herramientas_hierro`, `cebada_malta`; divisa `MP`, *Monedas de Plata*), **`15` materiales físicos base** (`acero_inoxidable`, `agua`, `arcilla`, `arena_silice`, `cal`, `carbon_vegetal`, `cobre`, `estano`, `fibras_lino`, `grafito`, `hierro`, `madera_roble`, `marmol`, `piedra_granito`, `silicio_puro`) y **`5` fuentes de energía** (`fuerza_humana`, `lena_fuego`, `carbon_horno`, `corriente_fluvial`, `red_electrica`), con `0` tecnologías emergentes y `0` eventos registrados al arrancar (`tick = 0`).

---

## 3. Protocolo Experimental Longitudinal, Semillas y Contrato de Invariantes

Todo el estudio longitudinal de la Parte II se ejecuta mediante un único guion determinista y auditable ([`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py), `1.493` líneas) siguiendo las directrices del protocolo ODD (*Overview, Design concepts, Details*; Grimm et al., 2020) y los principios FAIR de reproducibilidad computacional (Wilkinson et al., 2016; Sandve et al., 2013).

![Fig. 3: Protocolo Experimental Longitudinal (CS-00 → CS-05) y 7 Mundos Declarativos](images/cs_00_fig03_protocolo_longitudinal_y_ecosistema_7_mundos.svg)
*Figura 3: Panel A: escalera logarítmica de los 6 hitos experimentales desde `T = 0` hasta `300` años (`10,51` millones de ticks) con bifurcación al Mundo Gemelo (`twin_seed = 7777`). Panel B: inventario comparativo de los 7 paquetes declarativos cargados en `CS-00`, situando a Aethelgard (`205` NPCs) dentro del ecosistema universal multiépoca y multi-sociedad.*

### 3.1 Tubería de Ejecución Aislada y Modo Dual LLM en Vivo

```mermaid
flowchart LR
    CLI["CLI: python -m experiments.v2_aethelgard_longitudinal<br/>--seed 2026 --twin-seed 7777 [--use-live-llm]"] --> C0["CS-00 (T=0)<br/>Anatomía + 4 Épocas<br/>+ 7 Mundos (4,27 s)"]
    C0 --> C1["CS-01 (90d · 8.832t)<br/>Cadena §18.2 + Diálogo<br/>+ 6 Estilos LLM"]
    C1 --> C2["CS-02 (1a · 365d)<br/>Serie M0..M12 +<br/>Invariancia 53w=13m=1y"]
    C2 --> C3["CS-03 (25a · 1G)<br/>Herencia 7 capas +<br/>4 Sondas LLM (3 crón. + 1 diál.)"]
    C3 --> C4["CS-04 (125a · 5G)<br/>Monumentos + Olvido +<br/>3 Sondas LLM (2 crón. + 1 diál.)"]
    C4 --> C5["CS-05 (300a · 3 Siglos)<br/>Archivo 1.900 + SQLite +<br/>4 LLM + Twin seed=7777"]
    C5 --> CC["Bloques Transversales<br/>4 Regímenes + DSL +<br/>switch_era + Gate"]
    CC --> GATE{"Verificador de<br/>12 Invariantes Duros"}
    GATE -- "all_invariants_ok = true" --> OUT["data/v2_aethelgard_longitudinal_report.json<br/>(~193 KB · 0 secretos)"]
```

Cada uno de los horizontes (`CS-01`..`CS-05`) construye un **`WorldServer` completamente nuevo** en `T = 0` con `random.seed(seed)` explícito antes de avanzar el reloj. Cuando se activa `--use-live-llm`, `LiveLLMConfig` (`core/llm_client.py`) conecta el enrutador dual contra el proveedor local OpenAI-compatible (`http://127.0.0.1:31415/v1`):

- **Modelo primario:** `command-a` (diálogos principales, System 2, *Dreaming*, *ExpeL* y las `14` crónicas verificadas del Historiador).
- **Modelo rápido:** `command-r7b` (réplicas secundarias rápidas en `dual_forced`).
- **Control de cuota y limpieza de credenciales:** espaciado cortés `pace_sec = 1.2`, reintentos ante `HTTP 429` (`max_429_retries = 2` honrando `retryAtMs`), embeddings locales CPU (`enable_remote_embeddings = False`) y clave leída únicamente desde la variable de entorno `NPC_LLM_API_KEY` (nunca escrita en código ni en JSON; `_detach_live_llm()` redacta el estado del *router* exponiendo solo `has_api_key`).

### 3.2 Los 12 Invariantes Duros de Certificación (`all_invariants_ok = true`)

Ningún resultado se publica si falla cualquiera de estas doce comprobaciones ejecutadas automáticamente al cierre del benchmark:

| # | Invariante verificado en código | Criterio de aceptación | Estado en reporte `v2.1.0` |
|---:|---|---|---|
| 1 | **Integridad causal global** | `broken_causal_edges == 0` en los `5` horizontes (`CS-01`..`CS-05`) | ✅ `0` rotas en `1.649` aristas (`CS-05`) |
| 2 | **Coherencia biográfica cero contradicciones** | `biographical_contradictions == 0` (ni acciones post-mortem ni hijos mayores que padres) | ✅ `0` en `5/5` horizontes |
| 3 | **No clonación de habilidades en herencia** | `zero_auto_cloned_skills == true` en los `795` legados de `300` años | ✅ `true` en todos los legados |
| 4 | **Fidelidad matemática del Historiador** | `grounding_score == 1.0` en modo determinista y en `14/14` crónicas LLM en vivo | ✅ `1.0000` mínimo |
| 5 | **Bloqueo adversarial del Fact-Checking Gate** | Inyección `evt_999999_9999` + año `2999` bloqueada al `100 %` | ✅ `hallucination_blocked = true` |
| 6 | **Invariancia de pulso temporal (§15.4)** | `53×week == 13×month == 1×year` producen idéntica población e invariantes | ✅ Verificado en `CS-02` |
| 7 | **Acceso transparente al archivo frío** | `reconstruct_event_dossier("evt_035040_0001")` resuelve sobre `1.900` eventos archivados | ✅ `archived_historian_access_ok = true` |
| 8 | **Ida y vuelta SQLite a `300` años** | `save_world` + `load_world` preserva `3.100` eventos, `260` NPCs y divisa `MP` | ✅ `invariant_ok = true` (`7.328 KB`) |
| 9 | **Divergencia no determinista (Mundos Gemelos)** | `seed = 2026` vs. `twin_seed = 7777` producen trayectorias tecnológicas divergentes | ✅ `94 %` divergencia a `100`a (`CS-05`) |
| 10 | **Conservación acumulada de energía (DSL)** | Regla válida aceptada (`v1.1.0`) y apilamiento `1.026 > 1.0` rechazado | ✅ `stacked_violation_rejected = true` |
| 11 | **Migración multiépoca y rollback auditable** | `switch_era` a `contemporary_2026` → coexistencia → `rollback` con `205` NPCs intactos | ✅ `rollback_success = true` |
| 12 | **Superioridad científica de 4 regímenes** | `scientific_autonomous` y `mixed_society` validan tecnologías; `expressive_only` = `0` | ✅ `passed = true` |

---

## 4. Ecosistema Universal de Contexto: 4 Épocas y 7 Mundos en `T = 0`

Para demostrar que el baseline de Aethelgard no depende de código específico de la Edad Media, `CS-00` carga y audita simultáneamente los **`7` paquetes declarativos** presentes en `worlds/` —las **`4` épocas universales** y las **`3` sociedades vecinas** acopladas al `MultiSocietyEngine` de Aethelgard:

| `world_id` (`worlds/`) | `era_id` | Año inicial | Divisa | Biomas / Pasos | Salas / Solares | NPCs | Modo / Rol en la subserie |
|---|---|---:|---|---:|---:|---:|---|
| **`aethelgard_oakhaven_1200`** | `aethelgard_medieval` | `1200` | `MP` | **`20` / `30`** | **`162` / `100`** | **`205`** | `continuous` · **Escenario protagonista (`CS-00`–`CS-05`)** |
| `ostia_nova_100ce` | `antiquity_100ce` | `100` | `DN` | `4` / `4` | `12` / `3` | `12` | `continuous` · Referencia universal Antigüedad Clásica |
| `metropolis_nova_2026` | `contemporary_2026` | `2026` | `EUR` | `4` / `4` | `10` / `2` | `10` | `independent` · Destino de migración `switch_era` + rollback |
| `estacion_helios_2500` | `future_2500` | `2500` | `CS` | `3` / `3` | `6` / `1` | `8` | `independent` · Referencia orbital (`travel_speed = 6.0×`) |
| `soc_forja_alta` | `aethelgard_medieval` | `1200` | `MP` | `3` / `2` | `7` / `3` | `8` | `continuous` · Vecina metalúrgica (*Cumbres Altas*) |
| `soc_valle_fluvial` | `aethelgard_medieval` | `1200` | `MP` | `3` / `3` | `7` / `3` | `8` | `continuous` · Vecina hidráulica (*Liga Agraria*) |
| `soc_isla_bruma` | `aethelgard_medieval` | `1200` | `MP` | `2` / `1` | `5` / `2` | `6` | `continuous` · Vecina aislada (*Enclave Insular*) |

En `T = 0`, las tres sociedades vecinas arrancan **síncronas** en la misma época (`aethelgard_medieval`, `multi_society_asynchronous_lag = false`, `multi_society_hybrid_techs = 0`), conformando un experimento limpio de punto de partida antes de que sus distintas dotaciones de recursos y apertura comercial generen desfases de época, regalías e hibridación tecnológica a partir de `CS-03`–`CS-05`:

```mermaid
graph LR
    AET["Aethelgard — Valle de Oakhaven<br/>(20 biomas · 205 NPCs · Año 1200)"]
    FA["soc_forja_alta<br/>Confederación Minera<br/>(3 biomas · 8 NPCs · Año 1200)"]
    VF["soc_valle_fluvial<br/>Liga Agraria Fluvial<br/>(3 biomas · 8 NPCs · Año 1200)"]
    IB["soc_isla_bruma<br/>Enclave Insular Bruma<br/>(2 biomas · 6 NPCs · Año 1200)"]

    AET <-->|"Comercio · Migración · Difusión"| FA
    AET <-->|"Comercio · Hidráulica · Saberes"| VF
    AET <-.->|"Aislamiento parcial · Rutas marinas"| IB
    FA <-->|"Intercambio minero-agrícola"| VF
```

---

## 5. Amenazas a la Validez, Reproducción Exacta y Trazabilidad

Para mantener la honestidad metodológica de la subserie longitudinal, se documentan tres límites conocidos del protocolo `CS-00`:

1. **Estocasticidad externa en el subconjunto LLM en vivo:** mientras la simulación determinista y el archivo `T0..T300` son reproducibles bit a bit con `--seed 2026 --twin-seed 7777`, las `26` sondas de texto generativo en vivo (`--use-live-llm`, `temperature = 0.2`) dependen del proveedor local `command-a`/`command-r7b` y su latencia de red; por ello el reporte almacena íntegramente los extractos verbatim, citas y métricas TTR exactas junto a la línea base determinista.
2. **Compresión temporal en horizontes multicentenarios:** como exige la arquitectura multiescala (`V2-04`), `CS-01` simula granularidad de `tick`/`day` (`8.640` ticks), mientras `CS-03`–`CS-05` emplean compresión calibrada `year`/`decade`/`century` validada previamente mediante la prueba de invariancia de `CS-02`.
3. **Semilla única principal + una semilla gemela contrafactual:** el análisis contrafactual en `CS-05` contrasta un par de mundos (`seed = 2026` vs. `twin_seed = 7777`) a `300` años y una comparativa dedicada de `100` años (`compare_civilization_seeds`); estudios estadísticos futuros sobre distribuciones de varianza requerirán barridos de `N ≥ 20` semillas.

### Comandos Exactos de Reproducción

```bash
# 1. Reproducción determinista completa (CS-00 a CS-05 + bloques transversales, ~28 s sin LLM)
python -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777

# 2. Reproducción completa con sondas LLM duales en vivo (requiere NPC_LLM_API_KEY en el entorno)
python -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777 \
  --use-live-llm --llm-url http://127.0.0.1:31415/v1 \
  --primary-model command-a --fast-model command-r7b
```

### Trazabilidad Directa en el Repositorio

- **Paquete declarativo base:** [`worlds/aethelgard_oakhaven_1200/manifest.json`](../../../worlds/aethelgard_oakhaven_1200/manifest.json), [`biomes.json`](../../../worlds/aethelgard_oakhaven_1200/biomes.json), [`locations.json`](../../../worlds/aethelgard_oakhaven_1200/locations.json), [`plots.json`](../../../worlds/aethelgard_oakhaven_1200/plots.json).
- **Motor y servicios inicializados en `T = 0`:** [`core/world_server.py`](../../../core/world_server.py), [`core/spatial_topology.py`](../../../core/spatial_topology.py), [`core/era_engine.py`](../../../core/era_engine.py), [`core/generational_continuity.py`](../../../core/generational_continuity.py), [`core/science_invention_engine.py`](../../../core/science_invention_engine.py), [`core/multi_society_engine.py`](../../../core/multi_society_engine.py).
- **Batería experimental y reporte empírico oficial:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).

---

## 6. Referencias Científicas y Metodológicas

1. **Grimm, V., Berger, U., Bastiansen, F., Eliassen, S., Ginot, V., Giske, J., Goss-Custard, J., Grand, T., Heinz, S. K., Huse, G., Huth, A., Jepsen, J. U., Jørgensen, C., Mooij, W. M., Müller, B., Pe'er, G., Piou, C., Railsback, S. F., Robbins, A. M., Robbins, M. M., Rossmanith, E., Rüger, N., Strand, E., Souissi, S., Stillman, R. A., Vabø, R., Visser, U., & DeAngelis, D. L. (2006).** *A standard protocol for describing individual-based and agent-based models (ODD)*. Ecological Modelling, 198(1–2), 115–126. [https://doi.org/10.1016/j.ecolmodel.2006.04.023](https://doi.org/10.1016/j.ecolmodel.2006.04.023)
2. **Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., Edmonds, B., Ge, J., Giske, J., Groeneveld, J., Johnston, A. S. A., Milles, A., Nabe-Nielsen, J., Polhill, J. G., Radchuk, V., Rohwäder, M.-S., Stillman, R. A., Thiele, J. C., & Ayllón, D. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models: A Second Update to Improve Clarity, Replication, and Structural Realism*. Journal of Artificial Societies and Social Simulation (JASSS), 23(2), 7. [https://doi.org/10.18564/jasss.4259](https://doi.org/10.18564/jasss.4259)
3. **Railsback, S. F., & Grimm, V. (2019).** *Agent-Based and Individual-Based Modeling: A Practical Introduction* (2nd ed.). Princeton University Press.
4. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press. [https://doi.org/10.7551/mitpress/3374.001.0001](https://doi.org/10.7551/mitpress/3374.001.0001)
5. **Axelrod, R. (1997).** *Advancing the Art of Simulation in the Social Sciences*. En R. Conte, R. Hegselmann, & P. Terna (Eds.), *Simulating Social Phenomena* (pp. 21–40). Springer. [https://doi.org/10.1007/978-3-662-03366-1_2](https://doi.org/10.1007/978-3-662-03366-1_2)
6. **Sargent, R. G. (2013).** *Verification and Validation of Simulation Models*. Journal of Simulation, 7(1), 12–24. [https://doi.org/10.1057/jos.2012.20](https://doi.org/10.1057/jos.2012.20)
7. **Peng, R. D. (2011).** *Reproducible Research in Computational Science*. Science, 334(6060), 1226–1227. [https://doi.org/10.1126/science.1213847](https://doi.org/10.1126/science.1213847)
8. **Sandve, G. K., Nekrutenko, A., Taylor, J., & Hovig, E. (2013).** *Ten Simple Rules for Reproducible Computational Research*. PLoS Computational Biology, 9(10), e1003285. [https://doi.org/10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285)
9. **Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., Appleton, G., Axton, M., Baak, A., Blomberg, N., Boiten, J.-W., da Silva Santos, L. B., Bourne, P. E., Bouwman, J., Brookes, A. J., Clark, T., Crosas, M., Dillo, I., Dumon, O., Edmunds, S., Evelo, C. T., Finkers, R., ... & Mons, B. (2016).** *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data, 3, 160018. [https://doi.org/10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18)
10. **Wilensky, U., & Rand, W. (2015).** *An Introduction to Agent-Based Modeling: Modeling Natural, Social, and Engineered Complex Systems with NetLogo*. MIT Press.
11. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
12. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. [https://arxiv.org/abs/2502.08691](https://arxiv.org/abs/2502.08691)
13. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization*. arXiv:2411.00114. [https://arxiv.org/abs/2411.00114](https://arxiv.org/abs/2411.00114)
14. **Gilbert, N. (2019).** *Agent-Based Models* (2nd ed.). SAGE Publications. [https://doi.org/10.4135/9781526477095](https://doi.org/10.4135/9781526477095)
15. **Turchin, P. (2018).** *Historical Dynamics: Why States Rise and Fall* (Dinámica cuantitativa multicentenaria de poblaciones e instituciones). Princeton University Press.
16. **Templin, M. C. (1957).** *Certain Language Skills in Children: Their Development and Interrelationships* (*Type-Token Ratio*, TTR). University of Minnesota Press.
17. **Campbell, D. T., & Stanley, J. C. (1963).** *Experimental and Quasi-Experimental Designs for Research* (Validez interna, externa y control de líneas base). Houghton Mifflin.
18. **L'Ecuyer, P. (2012).** *Random Number Generation* (Semillas reproducibles y flujos independientes para experimentos gemelos). En J. E. Gentle, W. K. Härdle, & Y. Mori (Eds.), *Handbook of Computational Statistics* (pp. 35–71). Springer. [https://doi.org/10.1007/978-3-642-21551-3_3](https://doi.org/10.1007/978-3-642-21551-3_3)

---

[⬅️ V2-06: Evaluación PFC §18 y Seguridad](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🏠 Índice Estudios Longitudinales](README.md) · [▶️ CS-01: Horizonte 90 Días (V2 vs V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [📚 Índice Serie V2](../README.md) · [🌹 Comparar con Serie V1 (90 días)](../../articles/salon_de_las_rosas/README.md) · [🏠 README Principal](../../../README.md)
