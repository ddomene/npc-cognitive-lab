# CS-05 · Horizonte 300 Años (3 Siglos) y Mundos Gemelos — Divergencia Contrafactual, Archivo Frío, Multi-Sociedad y Escala

> **Subserie de Casos de Estudio Longitudinales sobre Aethelgard v2 (`CS-05` de `05` · Cierre de la Serie V2 en Español `12/12`)**  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](../en/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · [🇫🇷 Français](../fr/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · [🇩🇪 Deutsch](../de/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md)  
> **Horizonte:** `300 Años` (`3 Siglos` · `12` generaciones · `10.512.000` ticks · `Año 1200 → 1500 d. C.`) · **Estado:** ✅ Publicado · **Semillas:** `seed = 2026` vs. `twin_seed = 7777`  
> **Dataset oficial:** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`CS-05_300_years_and_twins`, Mundo A `13,91 MB` RAM pico, `3.100` eventos [`1.200` RAM + `1.900` archivo], Mundo B `12,18 ms/año` reales sin perfilador, **`96,6 %` divergencia tecnológica**, `4/4` sondas `command-a`, `0` contradicciones)

[⬅️ CS-04: Horizonte 125 Años (5 Generaciones)](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [🏠 Índice Estudios Longitudinales](README.md) · [📚 Índice Serie V2](../README.md) · [🏠 README Principal](../../../README.md)

---

![Portada CS-05: 300 Años (3 Siglos) y Mundos Gemelos — Divergencia Contrafactual, Archivo Frío y Multi-Sociedad](images/cs_05_portada_300_anos_y_mundos_gemelos.svg)
*Portada CS-05: A la izquierda, bifurcación contrafactual de dos civilizaciones idénticas en `T = 0` (`1200 d. C.`) que tras `300` años (`10,51M` ticks) convergen en su capacidad de carga logística (`260` habitantes) mientras divergen en el `96,6 %` de su árbol tecnológico (`66` exclusivas A · `5` comunes · `76` exclusivas B); a la derecha, arquitectura de memoria acotada (`13,91 MB` RAM, `1.200` eventos activos + `1.900` en archivo frío indexado y `7,16 MB` en SQLite WAL) y brecha viva de `1.300` años entre sociedades (`future_2500` vs. `aethelgard_medieval`).*

---

## Resumen Ejecutivo

El caso de estudio **`CS-05`** somete a **Aethelgard v2** a la prueba de estrés longitudinal más exigente de toda la serie: **tres siglos completos (`300` años, `12` generaciones humanas, `10.512.000` ticks simulados, `1200 → 1500 d. C.`)**, duplicados en un experimento controlado de **Mundos Gemelos contrafactuales** (*Mundo A* con `seed = 2026` frente a *Mundo B* con `twin_seed = 7777`) que parten del mismo catálogo topológico, demográfico y económico exacto en `T = 0`. Más allá de verificar que la civilización no colapsa ni degrada su complejidad computacional en la *longue durée* (Braudel, 1958), `CS-05` audita simultáneamente cinco fronteras arquitectónicas críticas:

1. **Divergencia contrafactual del `96,6 %` bajo convergencia logística (`260` habitantes):** partiendo de exactamente `205` habitantes y `0` tecnologías en `1200`, ambos mundos atraviesan depresiones demográficas seculares distintas en `1250` (`93` en Mundo A vs. `119` en Mundo B) y acaban alcanzando simétricamente la capacidad de carga logística de la sociedad (`max_population = 260`, `population_delta = 0`). Sin embargo, al "rebobinar la cinta de la historia" (Gould, 1989), sus trayectorias tecno-culturales divergen casi por completo: en el Año `1500`, Mundo A acumula `71` nombres tecnológicos únicos (`85` instancias totales) y Mundo B `81` (`92` totales), compartiendo únicamente **`5` tecnologías** (`66` exclusivas A, `76` exclusivas B $\rightarrow$ **divergencia Jaccard del `96,6 %`**; `94 %` tecnológica y `100 %` de materiales a `100` años). Incluso la supervivencia cultural diverge: `0` prácticas extintas y `99` reinterpretaciones en Mundo A frente a **`4` prácticas extintas** y `70` reinterpretaciones en Mundo B.
2. **Memoria acotada (`13,91 MB` RAM pico), archivo frío no destructivo (`1.900` eventos) y persistencia SQLite WAL (`7,16 MB`):** al limitar la ventana activa en RAM a `max_history_events = 1.200`, el motor rota de forma transparente `1.900` eventos antiguos en Mundo A (`2.004` en Mundo B) hacia `archived_events` y `archived_digests` sin romper una sola arista causal (**`1.649` aristas en Mundo A y `1.634` en Mundo B, ambas con `0` aristas rotas**). El Historiador reconstruye con éxito expedientes tricentenarios archivados (`reconstruct_event_dossier("evt_035040_0001")` devuelve `archived = true`) y la base de datos SQLite completa de `300` años ocupa apenas **`7.328,0 KB` (`7,16 MB`)**, serializando en **`555,13 ms`** y recargando íntegros los `3.100` eventos, `1.900` archivados y `260` habitantes en **`226,65 ms`**.
3. **Rendimiento real sin perfilador de `12,18 ms/año` (`3,65 s` por 3 siglos):** la instrumentación asimétrica entre Mundo A (perfilado con `tracemalloc`: `52,05 ms/año`, `15,61 s` compresión) y Mundo B (sin `tracemalloc`: **`12,18 ms/año`**, **`3,65 s` compresión**, `4,58 s` pared total) cuantifica con exactitud el coste del trazador de memoria de Python (`~4,27×`) y confirma que el motor ejecuta **una generación de `25` años en `304,5 ms`** y **tres siglos en menos de `4` segundos** en CPU convencional.
4. **Brecha civilizatoria viva de `1.300` años y hallazgo honesto sobre `era_deliberations`:** el subsistema multi-sociedad (`multi_society_overview`) evidencia coevolución asíncrona real: `soc_forja_alta` y `soc_valle_fluvial` cooperan (`diplomacy = +0,65`, `trade_volume = 897,5`), hibridan la tecnología `hybrid_irrigacion_e_hid__metalurgia_y_maq` y progresan hasta **`future_2500`**, mientras `soc_isla_bruma` (`openness = 0,22`, `knowledge_barrier = 0,72–0,88`) rechaza las `3` tecnologías externas y permanece en **`aethelgard_medieval`**. Con igual rigor científico, documentamos por qué la propia Aethelgard mantuvo `era_deliberations = []` en la corrida `v2.1.0` pese a superar `85` tecnologías: una discrepancia real de configuración (`"mode": "continuous"` en [`manifest.json`](../../../worlds/aethelgard_oakhaven_1200/manifest.json#L7) frente al literal `"continuous_evolution"` que entonces exigía [`multiscale_engine.py`](../../../core/multiscale_engine.py#L703-L704)), ya remediada y sellada con el test de regresión #182 (`182/182` PASS).
5. **Síntesis tricentenaria `command-a` con compresión léxica de hasta `16,64×` y cierre consolidado `CS-00 → CS-05`:** en el Año `1500`, las `4` sondas en vivo con `command-a` aprueban al `100 %` el *fact-checking gate* (`grounding = 1.00`, `0` alucinaciones), destacando el diálogo de `Gael 276` (*Maestro Panadero*, `TTR = 0,8431`) y la crónica global (`97.645 → 1.430` caracteres, **`-98,5 %`**, riqueza léxica **`0,0374 → 0,6223` = `16,64×`**). Al cerrar la suite completa (`184,68 s`, `all_invariants_ok = true`), las **`14/14` crónicas LLM en vivo (`100 %`)** y los `6` horizontes (`0 d → 300 a`) demuestran cero contradicciones biográficas, cero aristas causales rotas y cero clonaciones automáticas de habilidades en **`1.155` legados generacionales acumulados**.

---

## 1. Sostenibilidad Tricentenaria y Mundos Gemelos Contrafactuales (`1200 → 1500 d. C.`)

![Fig. 1: Mundos Gemelos Contrafactuales — Demografía, Divergencia Tecnológica del 96,6 % y Coste Real vs. tracemalloc](images/cs_05_fig01_mundos_gemelos_demografia_y_divergencia_300a.svg)
*Figura 1: Panel A: trayectoria demográfica a `300` años en Mundo A (`seed = 2026`, valle secular de `93` en `1250`, saturación logística en `260` desde `1400`) frente a Mundo B (`twin_seed = 7777`, valle de `119` en `1250`, convergencia progresiva `184 → 240 → 254 → 260`). Panel B: diagrama de divergencia tecnológica en el Año `1500` (`66` exclusivas A, `5` compartidas, `76` exclusivas B $\rightarrow$ `96,6 %` de divergencia Jaccard) junto a la comparación directa de coste temporal bajo `tracemalloc` (`52,05 ms/año`) frente a ejecución real (`12,18 ms/año`).*

### 1.1 Serie Comparada de 50 en 50 Años: Mundo A (`seed = 2026`) vs. Mundo B (`twin_seed = 7777`)

Ambos mundos fueron inicializados con `_make_aethelgard_world(..., max_history_events=1200)` y avanzados en `6` bloques de `50` años (`steps=5, scale="decade"`), capturando `7` instantáneas seculares desde `Y0_1200` hasta `Y300_1500`:

| Hito (`Año`) | Tick | Pob. A / B | Nacidos A / B | Legados A / B | Eventos tot. A / B (`Archivo`) | Aristas A / B (`Rotas`) | Techs A / B (`Obs.`) | Monum. (`Olv.`) A / B | Reinterp. A / B | `ms/año` A* / B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`Y0_1200`** | `0` | `205` / `205` | `0` / `0` | `0` / `0` | `0` (`0`) / `0` (`0`) | `0` / `0` (`0`) | `0` / `0` (`0`/`0`) | `0` (`0`) / `0` (`0`) | `0` / `0` | `0,00` / `0,00` |
| **`Y50_1250`** | `1.752.000` | **`93`** / `119` | `71` / `97` | `183` / `183` | `412` (`0`) / `457` (`0`) | `144` / `151` (`0`) | `13` / `14` (`0`/`0`) | `2` (`0`) / `2` (`0`) | `7` / `7` | `44,32` / `10,78` |
| **`Y100_1300`** | `3.504.000` | `128` / `158` | `164` / `207` | `241` / `254` | `739` (`0`) / `864` (`0`) | `359` / `409` (`0`) | `28` / `30` (`0`/`2`) | `4` (`2`) / `4` (`2`) | `18` / `15` | `38,09` / `10,83` |
| **`Y150_1350`** | `5.256.000` | `207` / `184` | `317` / `336` | `315` / `357` | `1.192` (`0`) / `1.324` (`124`) | `654` / `686` (`0`) | `42` / `44` (`1`/`2`) | `6` (`4`) / `6` (`4`) | `33` / `26` | `41,24` / `11,21` |
| **`Y200_1400`** | `7.008.000` | **`260`** / `240` | `502` / `514` | `447` / `479` | `1.804` (`604`) / `1.879` (`679`) | `986` / `1.008` (`0`) | `57` / `59` (`1`/`2`) | `8` (`6`) / `8` (`6`) | `52` / `39` | `45,47` / `11,05` |
| **`Y250_1450`** | `8.760.000` | `260` / `254` | `681` / `678` | `626` / `629` | `2.448` (`1.248`) / `2.512` (`1.312`) | `1.286` / `1.337` (`0`) | `70` / `76` (`2`/`4`) | `10` (`8`) / `10` (`8`) | `75` / `54` | `49,89` / `11,40` |
| **`Y300_1500`** | **`10.512.000`** | **`260` / `260`** | **`850` / `867`** | **`795` / `812`** | **`3.100` (`1.900`) / `3.204` (`2.004`)** | **`1.649` / `1.634` (`0`)** | **`85` / `92` (`2`/`4`)** | **`12` (`10`) / `12` (`10`)** | **`99` / `70`** | **`52,05` / `12,18`** |

*\*Nota metodológica:* Mundo A se ejecutó bajo `tracemalloc.start()` para medir el pico exacto de memoria Python (`13,91 MB`, pared total `17.567,57 ms`), mientras que Mundo B se ejecutó sin `tracemalloc` (`4.576,86 ms` pared total, **`3.652,92 ms` de compresión pura = `12,18 ms/año`**). Esta diferencia aísla una sobrecarga pura de `~4,27×` atribuible exclusivamente a `tracemalloc`, demostrando que el escalado temporal sin perfilador permanece prácticamente plano entre el año `50` (`10,78 ms/año`) y el año `300` (`12,18 ms/año`, apenas `+13 %` tras multiplicar `6×` la profundidad temporal).

### 1.2 Dependencia de la Trayectoria (*Path Dependence*) frente a Capacidad de Carga Logística

```mermaid
flowchart LR
    T0["T = 0 (Año 1200)<br/>205 NPCs · 20 Biomas<br/>0 Techs · 0 Eventos"]
    T0 -->|"seed = 2026"| A50["Mundo A · Año 1250<br/>Valle secular: 93 NPCs<br/>13 techs · 7 reinterp."]
    T0 -->|"twin_seed = 7777"| B50["Mundo B · Año 1250<br/>Valle moderado: 119 NPCs<br/>14 techs · 7 reinterp."]
    A50 -->|"Expansión acelerada<br/>+431 nacimientos"| A200["Mundo A · Año 1400<br/>Alcanza tope K = 260<br/>57 techs · 604 archivados"]
    B50 -->|"Expansión gradual<br/>3 prácticas extintas"| B200["Mundo B · Año 1400<br/>240 NPCs (< K)<br/>59 techs · 679 archivados"]
    A200 --> A300["Mundo A · Año 1500<br/>260 NPCs · 85 techs (71 únicas)<br/>12 prácticas activas (0 extintas)<br/>99 reinterpretaciones"]
    B200 --> B300["Mundo B · Año 1500<br/>260 NPCs · 92 techs (81 únicas)<br/>8 prácticas activas (4 extintas)<br/>70 reinterpretaciones"]
    A300 --> CMP["Contraste Contrafactual (300 Años)<br/>Δ Población = 0 (Convergencia logística K = 260)<br/>Jaccard Tech = 1 - 5/147 = 96,6 % Divergencia<br/>(66 exclusivas A · 5 comunes · 76 exclusivas B)"]
    B300 --> CMP
```

El experimento de Mundos Gemelos verifica una dualidad fundamental en ciencia de sistemas complejos y evolución cultural (Gould, 1989; Page, 2006; Arthur, 2009):

- **Atractores macroestructurales convergentes:** las variables ligadas a restricciones físicas o demográficas acotadas convergen independientemente de la semilla. Ambos mundos sufren el mismo *eco de cohorte* exacto de `183` fallecimientos acumulados al año `50` (`1250`), ambos convergen en la capacidad de carga logística `K = 260` definida en [`core/kinship_engine.py`](../../../core/kinship_engine.py#L45) (`max_population: int = 260`), ambos erigen `12` monumentos con exactamente **`10` autores olvidados (`83,3 %`)** y ambos mantienen `4` instituciones activas y `12` disputas narrativas familiares.
- **Bifurcación micro-histórica y tecnológica irreversible (`96,6 %`):** en el espacio combinatorio abierto de problemas, hipótesis, materiales y protocolos experimentales, la más mínima perturbación estocástica inicial desencadena una cascada de *path dependence* (David, 1985; Arthur, 2009). La distancia de Jaccard sobre el conjunto de nombres tecnológicos únicos en el Año `1500` alcanza:

$$D_{\text{Jaccard}}(A, B) = 1 - \frac{|T_A \cap T_B|}{|T_A \cup T_B|} = 1 - \frac{5}{66 + 5 + 76} = 1 - \frac{5}{147} = 0{,}9660 \quad (96{,}6\,\%)$$

Este hallazgo queda corroborado de forma independiente por la utilidad `compare_civilization_seeds` ([`core/services/era_world_service.py`](../../../core/services/era_world_service.py)), que al comparar `seed = 2026` vs. `seed = 7777` durante `10` décadas (`100` años) en `aethelgard_medieval` reporta exactamente: *"divergencia tecnológica 94 % (`25` únicas A / `26` únicas B / `3` comunes), divergencia de materiales `100 %`"*.

- **Deriva cultural divergente:** mientras Mundo A conserva **`12` prácticas culturales activas (`0` extintas)** mediante una intensa adaptación semántica (**`99` reinterpretaciones**), Mundo B sufre la **extinción completa de `4` prácticas culturales** (`8` activas, `70` reinterpretaciones) y el doble de tecnologías desplazadas por obsolescencia (`4` frente a `2`), además de mayor rotación vocacional (`301` variaciones y `716` hitos biográficos frente a `278` y `679` en Mundo A).

---

## 2. Archivo Frío No Destructivo, Memoria Acotada (`13,91 MB`) y Persistencia SQLite WAL

![Fig. 2: Archivo Frío No Destructivo, Persistencia SQLite a 300 Años y Brecha Multi-Sociedad de 1.300 Años](images/cs_05_fig02_archivo_frio_ram_sqlite_y_desfase_multisociedad.svg)
*Figura 2: Panel A: separación estricta entre la ventana activa en RAM (acotada a `1.200` eventos desde el año `1350`) y el archivo frío indexado (`1.900` eventos en Mundo A, `3.100` totales, `0` aristas rotas), con pico de `13,91 MB` RAM y persistencia SQLite WAL de `7.328,0 KB` (`555,13 ms` guardado / `226,65 ms` carga). Panel B: perfil comparado de las `3` sociedades autónomas (`soc_forja_alta`, `soc_valle_fluvial` en `future_2500` vs. `soc_isla_bruma` aislada en `aethelgard_medieval`).*

### 2.1 Arquitectura del Archivo Frío sin Ruptura del Grafo Causal

En una simulación multi-siglo, retener indefinidamente todos los objetos históricos en listas activas terminaría degradando el rendimiento en consultas $O(N)$ y aumentando el consumo de RAM. En Aethelgard v2, [`WorldHistoryEngine._archive_oldest_event()`](../../../core/world_history.py#L223-L245) implementa una política de **rotación no destructiva**: cuando `len(self.events)` supera `max_events` (`1.200` en `CS-05`), el evento más antiguo no se elimina, sino que se transfiere íntegramente a `self.archived_events` y se indexa un resumen compacto en `self.archived_digests`, preservando intactos los enlaces bidireccionales `causes` / `consequences`:

```mermaid
flowchart TD
    EV["Nuevo HistoricalEvent<br/>(tick t, causes=[...])"] --> ACT["Ventana Activa en RAM<br/>world_history.events<br/>(cap max_events = 1.200)"]
    ACT -->|"len > 1.200<br/>(desde ~Año 1351)"| ROT["_archive_oldest_event()<br/>core/world_history.py#L223"]
    ROT --> COLD["Archivo Frío Indexado<br/>archived_events: 1.900 (A) / 2.004 (B)<br/>archived_digests: 1.900 entradas"]
    ACT --> LOOK["get_event() / trace_causal_chain()<br/>Resolución transparente RAM ∪ Archivo<br/>1.649 aristas · 0 rotas"]
    COLD --> LOOK
    LOOK --> HIST["WorldHistorian.reconstruct_event_dossier()<br/>Sonda 'evt_035040_0001'<br/>success = true · archived = true"]
    ACT --> SQL["SQLiteStateStore (WAL)<br/>7.328,0 KB (7,16 MB)<br/>save: 555,13 ms · load: 226,65 ms"]
    COLD --> SQL
    SQL --> INV["Invariante 300 Años<br/>3.100 eventos · 1.900 archivados<br/>260 NPCs · moneda 'MP' · OK"]
```

### 2.2 Verificación Empírica de Integridad, Archivo Frío y SQLite WAL (`sqlite_300y_probe`)

| Dimensión auditada (`CS-05` · Mundo A, Año `1500`) | Valor medido | Umbral / Invariante | Estado |
|---|---:|---|---|
| **Pico de memoria Python (`tracemalloc`)** | **`13,91 MB`** | $< 128$ MB en `300` años | ✅ PASS |
| **Eventos activos en RAM / Archivados / Totales** | `1.200` / **`1.900`** / **`3.100`** | Ventana acotada $\le 1.200$, pérdida `0` | ✅ PASS |
| **Digests indexados en archivo frío** | **`1.900`** | Igual a `archived_events_count` | ✅ PASS |
| **Auditoría forense sobre evento archivado** | `evt_035040_0001` | `reconstruct_event_dossier()` $\rightarrow$ `archived = true` | ✅ PASS |
| **Aristas causales verificadas / Rotas** | **`1.649`** / **`0`** | `broken_causal_edges == 0` (`ratio = 0,4208`) | ✅ PASS |
| **Bandas de certeza epistémica (ventana activa)** | `1.134` confirm. / `62` testim. / `4` rumor | `15` tipos · `15` fuentes · `47` perc. divergentes | ✅ PASS |
| **Contradicciones biográficas (`795` legados)** | **`0`** | `coherence_score = 1,00` · `zero_auto_cloned_skills = true` | ✅ PASS |
| **Tamaño de base SQLite WAL (`300` años)** | **`7.328,0 KB` (`7,16 MB`)** | Compacidad de disco ($< 25$ KB/año) | ✅ PASS |
| **Latencia de serialización (`save_ms`)** | **`555,13 ms`** | Escritura atómica completa bajo WAL | ✅ PASS |
| **Latencia de restauración (`load_ms`)** | **`226,65 ms`** | Preserva `3.100` eventos, `1.900` arch., `260` NPCs, `"MP"` | ✅ PASS |

Un detalle notable de escala de disco: almacenar el estado completo de una civilización tras tres siglos —`260` NPCs vivos, `795` registros de fallecidos/legados, `3.100` eventos históricos completos con sus percepciones divergentes, `85` tecnologías, `74` materiales, `78` documentos, `12` monumentos, `4` instituciones, `20` biomas y `3` sociedades externas— requiere apenas **`7,16 MB`** en SQLite (`24,4 KB` por año simulado) y se recarga en **`0,23` segundos**, confirmando la viabilidad práctica de *savegames* multiseculares en producción (Hipp, 2020).

### 2.3 Ley de Olvido Monumental a Escala Tricentenaria (`83,3 %`)

Confirmando el umbral de `~50` años descubierto en [`CS-04`](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md), en tres siglos se erigen exactamente **`12` monumentos** (`2` por intervalo de `50` años) en ambos mundos. Al finalizar el Año `1500`, **`10` de los `12` monumentos (`83,3 %`) tienen su autoría olvidada** en la memoria comunicativa viva (`forgotten_monument_authors = 10`): únicamente los `2` monumentos construidos durante el último medio siglo (`1450–1500`) conservan memoria viva de su creador, mientras los `10` anteriores (`1200–1450`) sobreviven exclusivamente como *lieux de mémoire* anónimos (Nora, 1989; Assmann, 2008) hasta que el Historiador consulta el archivo frío.

---

## 3. Ecosistema Multi-Sociedad (`1.300` Años de Desfase) y Diagnóstico de `era_deliberations`

### 3.1 Brecha Civilizatoria Viva entre Sociedades (`multi_society_overview`)

En paralelo a la evolución interna de Aethelgard, [`MultiSocietyEngine`](../../../core/multi_society_engine.py#L204) simula un archipiélago geopolítico de `3` sociedades diferenciadas por dotación de recursos, apertura comercial (`openness`) y barrera epistémica (`knowledge_barrier`), validando la tesis geográfica e institucional de desarrollo desigual (Diamond, 1997; Acemoglu & Robinson, 2012):

| Sociedad | Arquetipo / Dotación clave | Apertura | Pob. | Riqueza | Innov. | Época final | Tecnologías conocidas (`Híbridas`) | Rechazadas |
|---|---|---:|---:|---:|---:|---|---|---|
| **`soc_forja_alta`** (*Confederación Minera de Cumbres Altas*) | `mineral_montana` (`min 0,92`, `fuel 0,85`) | `0,72` | `416` | `16.978` | `40,0` | **`future_2500`** | `forja_alta_presion`, `canales_hidraulicos`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** | `0` |
| **`soc_valle_fluvial`** (*Liga Agraria del Valle Fluvial*) | `fluvial_agraria` (`water 0,95`, `land 0,94`) | `0,78` | **`1.378`** | **`17.382`** | `34,0` | **`future_2500`** | `canales_hidraulicos`, `forja_alta_presion`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** | `0` |
| **`soc_isla_bruma`** (*Enclave Insular de la Bruma*) | `aislada_costera` (`water 0,70`, `fuel 0,30`) | **`0,22`** | `306` | `8.048` | `12,0` | **`aethelgard_medieval`** | `navegacion_estelar_local` | **`3`** *(todas las externas)* |

```mermaid
graph LR
    FA["soc_forja_alta<br/>Confederación Minera<br/>future_2500 · Innov 40,0<br/>Pob 416 · Riqueza 16.978"]
    VF["soc_valle_fluvial<br/>Liga Agraria del Valle<br/>future_2500 · Innov 34,0<br/>Pob 1.378 · Riqueza 17.382"]
    IB["soc_isla_bruma<br/>Enclave Insular (Aislado)<br/>aethelgard_medieval · Innov 12,0<br/>Pob 306 · Riqueza 8.048"]

    FA <-->|"diplomacy +0,65 · trade 897,5<br/>barrier 0,20 · route OPEN<br/>⇄ forja_alta_presion + canales_hidraulicos<br/>★ Híbrida: hybrid_irrigacion_e_hid__metalurgia_y_maq"| VF
    VF -.->|"diplomacy +0,15 · trade 495,5<br/>barrier 0,72 · route OPEN<br/>✖ 3 rechazos (inter_society_tech_resistance)"| IB
    FA x-- "diplomacy -0,10 · trade 2,0<br/>barrier 0,88 · route CLOSED" --x IB
```

La cronología verificada de los **`10` eventos inter-sociedad** (`recent_exchanges`) muestra el mecanismo causal exacto de la brecha de **`1.300` años** (`future_2500` frente a `aethelgard_medieval`, `has_asynchronous_era_lag = true`):

1. **Tick `175.200` (Año `1205`) — Intercambio, hibridación y resistencia:** gracias a su baja barrera epistémica (`0,20`) y diplomacia positiva (`+0,65`), `soc_forja_alta` y `soc_valle_fluvial` intercambian `forja_alta_presion` y `canales_hidraulicos` (`inter_society_tech_exchange`) y sintetizan de forma emergente la tecnología combinada **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** (`inter_society_hybridization`, fusionando `metalurgia_y_maquinaria` + `irrigacion_e_hidraulica`). En ese mismo ciclo, `soc_valle_fluvial` intenta difundir las `3` tecnologías a `soc_isla_bruma`, pero la alta barrera epistémica (`0,72`) y baja apertura (`0,22`) disparan tres eventos `inter_society_tech_resistance`, bloqueando toda adopción externa.
2. **Tick `350.400` (Año `1210`) — Primer salto de época:** tanto `soc_forja_alta` como `soc_valle_fluvial` alcanzan el umbral de innovación y ascienden a `contemporary_2026` (`society_era_advance`), mientras `soc_isla_bruma` queda rezagada.
3. **Tick `700.800` (Año `1220`) — Segundo salto de época y brecha estable:** las dos sociedades cooperantes avanzan a `future_2500` (`society_era_advance`), consolidando un desfase asíncrono vivo de **`1.300` años tecnológicos** con `soc_isla_bruma` (que conserva su tradición autosuficiente `navegacion_estelar_local` sin colapsar: `collapsed_societies = []`).

### 3.2 Hallazgo Forense Honesto: por qué `era_deliberations = []` en Aethelgard

Una auditoría científica rigurosa no oculta anomalías inesperadas; las diagnostica hasta la línea exacta de código. Pese a que `run_cs05_300_years_and_twins()` invocó `advance_compressed(..., auto_deliberate_era=True)` y a que Aethelgard superó holgadamente las `85` tecnologías (`78` productos emergentes en el mercado), el campo `primary_world.era_deliberations` quedó vacío (`[]`) y tanto Mundo A como Mundo B cerraron en `era_id = "aethelgard_medieval"`.

La inspección directa del código fuente identifica la causa exacta —una **discrepancia literal de cadena** entre el manifiesto del escenario y la guarda del motor multiescala:

- En [`worlds/aethelgard_oakhaven_1200/manifest.json`](../../../worlds/aethelgard_oakhaven_1200/manifest.json#L7):
  ```json
  "mode": "continuous",
  ```
- En [`core/multiscale_engine.py`](../../../core/multiscale_engine.py#L703-L704) *(versión ejecutada durante el dataset oficial `v2.1.0`)*:
  ```python
  if auto_deliberate_era and getattr(world_server.scenario, "mode", "continuous_evolution") == "continuous_evolution":
  ```

Al comparar `"continuous" == "continuous_evolution"`, la guarda evaluaba a `False` y omitía la llamada a `EraTransitionEvaluator.deliberate_era_transition_autonomously()` (además de no exponer el acta en el diccionario de retorno de `advance_compressed()`). Este hallazgo tiene dos lecturas complementarias:

1. **Validez intacta del protocolo longitudinal `CS-00 → CS-05` (`v2.1.0`):** mantener Aethelgard en `aethelgard_medieval` garantizó la comparabilidad estricta del experimento de Mundos Gemelos bajo una misma moneda (`"MP"`) y un mismo marco normativo durante los `3` siglos, mientras la capacidad de migración de época, coexistencia regional y *rollback* atómico quedó validada independientemente en el bloque transversal `cross_cutting_v2_modules.era_migration_and_rollback` (migración `aethelgard_medieval → contemporary_2026`, coexistencia activa entre `2` regiones adoptantes —`valle`, `cantera`— y `18` regiones tradicionales con `integration_progress = 0,1`, seguida de *rollback* exacto preservando los `205` habitantes).
2. **Remediación aplicada en el repositorio (post-dataset `v2.1.0`):** a raíz de esta auditoría, [`core/multiscale_engine.py`](../../../core/multiscale_engine.py#L703-L704) fue normalizado a `scen_mode in ("continuous", "continuous_evolution")`, exponiendo además `era_deliberation` y `era_deliberations` en el retorno de `advance_compressed()` ([`#L912-L913`](../../../core/multiscale_engine.py#L912-L913)) y armonizando los `4` modos (`closed_era`, `independent`, `continuous`, `continuous_evolution`) en [`core/era_engine.py`](../../../core/era_engine.py#L196), [`core/services/era_world_service.py`](../../../core/services/era_world_service.py#L446) y [`main.py`](../../../main.py#L46). El fix está sellado por la prueba de regresión #182 (`test_continuous_mode_triggers_autonomous_era_deliberation_and_returns_audit` en [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py), **`182/182` `pytest` PASS**), verificando que con `auto_deliberate_era=True` Aethelgard delibera y transita orgánicamente (`1203 → contemporary_2026` por `12/0/0`; `1227 → future_2500` por `10/2/0`), mientras `closed_era` e `independent` la bloquean estrictamente. El dataset `v2_aethelgard_longitudinal_report.json` (`v2.1.0`) se conserva inalterado como evidencia reproducible de la corrida original.

---

## 4. Síntesis Tricentenaria con `command-a` y Consolidado Completo de la Serie (`CS-00 → CS-05`)

![Fig. 3: Síntesis Tricentenaria con command-a en Vivo y Consolidado Empírico de Toda la Subserie CS-00 → CS-05](images/cs_05_fig03_sintesis_tricentenaria_llm_y_consolidado_cs00_cs05.svg)
*Figura 3: Panel A: rendimiento de las `4` sondas `command-a` en el Año `1500` (`Gael 276` con `TTR = 0,8431`, y `3` géneros del Historiador comprimiendo `~98 KB` de plantilla en `~1,37 KB` con ganancias de riqueza léxica de `15,44×` a `16,64×` y `grounding = 1,00`). Panel B: síntesis consolidada de los `6` horizontes longitudinales (`CS-00` a `CS-05`) mostrando la progresión de eventos (`0 → 3.100`), tecnologías (`0 → 85`) y la estabilidad del `grounding_score = 1,00` con `0` contradicciones y `0` aristas rotas en toda la serie.*

### 4.1 Las `4` Sondas en Vivo con `command-a` en el Año `1500` (`25.844,35 ms`, `100 %` Gate PASS)

Al concluir el tercer siglo (`tick 10.512.000`), se conectó el router dual en vivo (`command-a` primario / `command-r7b` rápido) para evaluar la calidad expresiva y forense sobre una sociedad con `3.100` eventos y `12` generaciones de historia acumulada:

| Sonda `CS-05` (`Año 1500`) | Estilo / Agente | Latencia | Compresión (`Plantilla → LLM`) | `TTR` (`Plantilla → LLM`) | Citas `[evt_...]` | `Grounding` / Gate |
|---|---|---:|---:|---:|---:|---|
| **Diálogo tricentenario** | `Gael 276` (*Maestro Panadero*) | **`2.364,98 ms`** | `N/A` (diálogo en vivo) | **`0,8431`** *(récord en `CS-05`)* | `N/A` | ✅ `lm_bionic (command-a)` |
| **`CS05_chronicle_300y`** | `cronica` (global) | `7.948,06 ms` | `97.645 → 1.430` (**`-98,5 %`**) | `0,0374 → 0,6223` (**`16,64×`**) | **`11`** | ✅ **`1,0000`** (`0` bloq.) |
| **`CS05_political_300y`** | `resumen_politico` (global) | `7.528,43 ms` | `97.872 → 1.355` (**`-98,6 %`**) | `0,0384 → 0,5928` (**`15,44×`**) | **`12`** | ✅ **`1,0000`** (`0` bloq.) |
| **`CS05_forensic_300y`** | `informe` (global) | `7.885,26 ms` | `98.074 → 1.314` (**`-98,7 %`**) | `0,0390 → 0,6408` (**`16,43×`**) | **`9`** | ✅ **`1,0000`** (`0` bloq.) |

**Extracto literal del diálogo tricentenario (`Gael 276`, *Maestro Panadero*, Año `1500`, `TTR = 0,8431`):**
> *(Gael 276, con las manos enharinadas, se apoya en el mostrador de madera de su taller)*  
> *«Los inventos son como el pan: cada generación añade su toque, pero la esencia sigue siendo la misma. Los monumentos, en cambio, son como el gres marino: resistentes al tiempo, pero si no los cuidamos, se erosionan. Me pregunto cuántos de los viejos hitos aún guardan historias que merecen ser recordadas.»*

**Extracto literal de la crónica global tricentenaria (`CS05_chronicle_300y`, `11` citas verificadas, `16,64×` TTR):**
> *«En el año 1500, el Valle de Oakhaven presenció una serie de eventos significativos que marcaron el paso de la generación 12 a la 13. Entre los hechos más notables, se registraron los fallecimientos por vejez de Joel 279 y Lope 281, cuyos legados fueron heredados por Amara 323 y Zeno 354, respectivamente, sin pérdida de conocimientos `[evt_10512000_3076, evt_10512000_3077]`. Las alianzas matrimoniales fortalecieron los lazos entre familias: Brais 331 (Familia Thorne) y Amara 353 (Carboneros de Marisma) `[evt_10512000_3078]`, así como Marc 372 (Tramperos de la Taiga) y Zoe 352 (Ermitaños de Santa Bruma) `[evt_10512000_3079]` unieron sus linaje[s]...»*

**Extracto literal del informe forense (`CS05_forensic_300y`, `9` citas verificadas, `16,43×` TTR):**
> *«- Fallece Joel 279 por vejez `[evt_10512000_3076]`. Heredera principal: Amara 323 (25.0 en bienes, 0 documentos).  
> - Fallece Lope 281 por vejez `[evt_10512000_3077]`. Heredero principal: Zeno 354 (25.0 en bienes, 0 documentos).  
> [...]  
> - Alianza entre Brais 331 (Familia Thorne) y Amara 353 (Carboneros de Marisma) `[evt_10512000_3078]`.  
> [...]  
> - Nace Brisa 391, descendiente de Diana 326 y Quim 346 (Carboneros de Marisma) `[evt_10512000_3080]`.»*

Dos detalles confirman el valor del Historiador en el horizonte tricentenario: primero, la **supervivencia trazable de la `Familia Thorne` hasta la generación 13** (`Brais 331`, descendiente directo de los fundadores analizados en [`CS-04`](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)); segundo, la **compresión narrativa extrema (`-98,5 %` a `-98,7 %`)** que destila `~98.000` caracteres de volcado determinista en resúmenes ejecutivos densos (`TTR` entre `0,5928` y `0,6408`, el salto relativo más alto de toda la serie con **`16,64×`**) manteniendo un `100 %` de citas reales verificadas (Gao et al., 2023).

### 4.2 Tabla Maestra Consolidada de la Subserie Longitudinal (`CS-00` → `CS-05`)

La ejecución integral de [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) completó los `6` horizontes, el experimento de Mundos Gemelos y los `4` módulos transversales en **`184.676,67 ms` (`3 min 04,7 s`)** con **`all_invariants_ok = true`**:

| Caso | Horizonte | Ticks (`Año fin`) | Pob. fin | Legados (`Zero-clone`) | Eventos (`Archivo`) | Aristas (`Rotas`) | Techs / Mats | Monum. (`Olv.`) | Disputas / Fuentes | Compresión (`ms/año`) | `Grounding` / Contrad. |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **[`CS-00`](00_protocolo_experimental_y_anatomia_base_t0.md)** | `T = 0` (Base) | `0` (`1200`) | `205` | `0` (`✅`) | `0` (`0`) | `0` (`0`) | `0` / `0` | `0` (`0`) | `0` / `0` | `N/A` | `1,00` / `0` |
| **[`CS-01`](01_horizonte_90_dias_comparativa_v2_vs_v1.md)** | `90 días` | `8.832` (`1200`) | `205` | `0` (`✅`) | `20` (`0`) | `6` (`0`) | `2` / `1` | `1` (`0`) | `1` / `11` | `38,54` | **`1,00` / `0`** |
| **[`CS-02`](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md)** | `1 año` | `35.040` (`1201`) | `206` | `0` (`✅`) | `11` (`0`) | `0` (`0`) | `0` / `0` | `0` (`0`) | `0` / `7` | `18,31` | **`1,00` / `0`** |
| **[`CS-03`](03_horizonte_25_anos_primera_generacion_y_herencia.md)** | `25 años` | `876.000` (`1225`) | `193` | `47` (`✅`) | `173` (`0`) | `60` (`0`) | `6` / `5` | `1` (`0`) | `1` / `18` | `32,63` | **`1,00` / `0`** |
| **[`CS-04`](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)** | `125 años` | `4.380.000` (`1325`) | `218` | `313` (`✅`) | `1.153` (`0`) | `582` (`0`) | `38` / `31` | `6` (`4`) | `5` / `18` | **`9,94`** | **`1,00` / `0`** |
| **`CS-05` (A)** | **`300 años`** | **`10.512.000` (`1500`)** | **`260`** | **`795` (`✅`)** | **`3.100` (`1.900`)** | **`1.649` (`0`)** | **`85` / `74`** | **`12` (`10`)** | **`12` / `15`** | `52,05`* | **`1,00` / `0`** |
| **`CS-05` (B)** | **`300 años` (Twin)** | **`10.512.000` (`1500`)** | **`260`** | **`812` (`✅`)** | **`3.204` (`2.004`)** | **`1.634` (`0`)** | **`92` / `72`** | **`12` (`10`)** | **`12` / `15`** | **`12,18`** | **`1,00` / `0`** |

*\*`52,05 ms/año` en Mundo A incluye la sobrecarga `~4,27×` de `tracemalloc` (`13,91 MB` pico); sin perfilador, Mundo B marca **`12,18 ms/año`**.*

### 4.3 Síntesis de Evaluación LLM Global y Módulos Transversales (`cross_cutting_v2_modules`)

1. **Telemetría global del router LLM (`live_llm_evaluation`):** de `26` llamadas en vivo al endpoint `http://127.0.0.1:31415/v1` (`command-a` primario, `command-r7b` rápido), **`24` respondieron con éxito (`92,31 %`)** y `2` activaron *fallback* resiliente sin interrumpir la simulación (`21` enrutadas a primario, `3` a rápido; latencia media `6.700,65 ms`, `p50 = 7.425,80 ms`, `p95 = 12.890,26 ms`, rendimiento medio **`73,6 tok/s`**). En diálogos NPC, el TTR medio saltó de `0,5484` (heurístico) a **`0,7730` (`+41,0 %`)** con `60 %` de acotaciones FACS. En el Historiador, **`14/14` crónicas LLM en vivo (`100 %`)** aprobaron el *fact-checking gate* con `grounding_min = 1,00` y `0` alucinaciones aceptadas.
2. **Experimento de `4` regímenes científicos (`science_4_regimes`, `passed = true`):** `control` (`0` techs, `0` productos) y `expressive_only` (`12` ideas expresivas, `0` techs, `0` productos) confirman que hablar de ciencia no altera el mundo; por el contrario, `scientific_autonomous` produce **`8` tecnologías (`6` materiales, `16` hipótesis, `10` falsadas, `22` ensayos, `8` productos de mercado, `2` reglas DSL activas, versión `1.2.0`)** y `mixed_society` eleva el rendimiento a **`10` tecnologías (`9` materiales, `10` productos, `7` problemas resueltos)** con validez funcional **`1,00`**.
3. **Auditoría del sandbox DSL (`dsl_sandbox_audit`):** una primera regla válida sobre `red_electrica` (`base_efficiency = 0,88 × 1,08 = 0,9504`) se activa subiendo el modelo a `1.1.0`; al intentar apilar una segunda regla multiplicativa, el verificador físico rechaza la violación acumulada con el diagnóstico literal: *"Violación de conservación de energía acumulada: `'red_electrica'` (`0.88`) * `1.166` = `1.026 > 1.0`."*
4. **Gate anti-alucinación del Historiador (`historian_fact_checking_gate`):** acepta texto limpio con `clean_score = 1,00` y bloquea deterministamente el borrador adversario que inyecta un ID inventado (`evt_999999_9999`) y un año fuera de evidencia (`2999`).

---

## 5. Trazabilidad Directa al Código Fuente y Dataset

- **Implementación de `CS-05` y módulos transversales:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py#L958-L1104) (`run_cs05_300_years_and_twins`).
- **Dataset empírico oficial completo:** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`CS-05_300_years_and_twins`, `horizons_summary`, `live_llm_evaluation`, `cross_cutting_v2_modules`).
- **Archivo frío no destructivo y grafo causal:** [`core/world_history.py`](../../../core/world_history.py#L60-L61) (`archived_events`, `archived_digests`) y [`core/world_history.py`](../../../core/world_history.py#L223-L245) (`_archive_oldest_event`).
- **Capacidad de carga logística (`K = 260`):** [`core/kinship_engine.py`](../../../core/kinship_engine.py#L45) (`max_population`) y [`core/multiscale_engine.py`](../../../core/multiscale_engine.py#L1140).
- **Motor multi-sociedad y desfase asíncrono:** [`core/multi_society_engine.py`](../../../core/multi_society_engine.py#L204-L470) (`step_inter_society_cycle`) y [`core/multi_society_engine.py`](../../../core/multi_society_engine.py#L667-L677) (`get_overview`).
- **Comparativa de semillas y migración de época:** [`core/services/era_world_service.py`](../../../core/services/era_world_service.py) (`compare_civilization_seeds`, `switch_era`, `advance_era_coexistence`, `rollback_last_migration`).
- **Guarda de deliberación de época y manifiesto (remediada):** [`core/multiscale_engine.py`](../../../core/multiscale_engine.py#L703-L704) + retorno [`#L912-L913`](../../../core/multiscale_engine.py#L912-L913) frente a [`worlds/aethelgard_oakhaven_1200/manifest.json`](../../../worlds/aethelgard_oakhaven_1200/manifest.json#L7), con regresión en [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py).
- **Auditoría forense del Historiador y persistencia SQLite:** [`core/world_historian.py`](../../../core/world_historian.py#L549) (`reconstruct_event_dossier`) y [`memory/persistence.py`](../../../memory/persistence.py#L78) (`SQLiteStateStore`).

---

## 6. Referencias Científicas

1. **Braudel, F. (1958).** *Histoire et Sciences sociales: La longue durée*. Annales. Économies, Sociétés, Civilisations, 13(4), 725–753. [https://doi.org/10.3406/ahess.1958.2781](https://doi.org/10.3406/ahess.1958.2781)
2. **Gould, S. J. (1989).** *Wonderful Life: The Burgess Shale and the Nature of History* ("Replaying the tape of life" y contingencia contrafactual). W. W. Norton & Company.
3. **Diamond, J. (1997).** *Guns, Germs, and Steel: The Fates of Human Societies* (Geografía, difusión tecnológica y desarrollo desigual multi-sociedad). W. W. Norton & Company.
4. **Acemoglu, D., & Robinson, J. A. (2012).** *Why Nations Fail: The Origins of Power, Prosperity, and Poverty* (Instituciones abiertas vs. cerradas y divergencia secular). Crown Business.
5. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves* (Evolución combinatoria e hibridación tecnológica). Free Press.
6. **Page, S. E. (2006).** *Path Dependence*. Quarterly Journal of Political Science, 1(1), 87–115. [https://doi.org/10.1561/100.00000006](https://doi.org/10.1561/100.00000006)
7. **David, P. A. (1985).** *Clio and the Economics of QWERTY*. American Economic Review, 75(2), 332–337.
8. **Verhulst, P.-F. (1838).** *Notice sur la loi que la population suit dans son accroissement* (Dinámica poblacional logística y capacidad de carga $K$). Correspondance Mathématique et Physique, 10, 113–121.
9. **Turchin, P., & Nefedov, S. A. (2009).** *Secular Cycles* (Oscilaciones demográficas multiseculares). Princeton University Press.
10. **Henrich, J. (2015).** *The Secret of Our Success: How Culture Is Driving Human Evolution, Domesticating Our Species, and Making Us Smarter* (Evolución cultural acumulativa y tamaño poblacional conectado). Princeton University Press.
11. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5th ed.) (Barreras de adopción y resistencia cultural a innovaciones externas). Free Press.
12. **Assmann, J. (2008).** *Communicative and Cultural Memory*. En A. Erll & A. Nünning (Eds.), *Cultural Memory Studies* (pp. 109–118). De Gruyter. [https://doi.org/10.1515/9783110207262.2.109](https://doi.org/10.1515/9783110207262.2.109)
13. **Nora, P. (1989).** *Between Memory and History: Les Lieux de Mémoire*. Representations, 26, 7–24. [https://doi.org/10.2307/2928520](https://doi.org/10.2307/2928520)
14. **Jaccard, P. (1912).** *The Distribution of the Flora in the Alpine Zone* (Índice y distancia de Jaccard para disimilitud de conjuntos). New Phytologist, 11(2), 37–50. [https://doi.org/10.1111/j.1469-8137.1912.tb05611.x](https://doi.org/10.1111/j.1469-8137.1912.tb05611.x)
15. **Hipp, R. D. (2020).** *SQLite Write-Ahead Logging (WAL) Architecture and Transactional Durability*. SQLite Technical Documentation. [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
16. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
17. **Templin, M. C. (1957).** *Certain Language Skills in Children* (*Type-Token Ratio*, TTR). University of Minnesota Press.
18. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press.

---

[⬅️ CS-04: Horizonte 125 Años (5 Generaciones)](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [🏠 Índice Estudios Longitudinales](README.md) · [📚 Índice Serie V2](../README.md) · [🏠 README Principal](../../../README.md)
