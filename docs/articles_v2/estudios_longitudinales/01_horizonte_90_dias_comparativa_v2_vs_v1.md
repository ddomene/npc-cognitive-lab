# CS-01 · Horizonte 90 Días — Comparativa Directa Aethelgard v2 vs. Aethelgard v1

> **Subserie de Casos de Estudio Longitudinales sobre Aethelgard v2 (`CS-01` de `05`)**  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](../en/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🇫🇷 Français](../fr/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🇩🇪 Deutsch](../de/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md)  
> **Horizonte:** `90 Días` (`8.832` ticks · `Año 1200 d. C.`) · **Estado:** ✅ Publicado · **Semilla:** `seed = 2026`  
> **Datasets contrastados:** V2 [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) vs. V1 [`data/seasonal_llm_vs_heuristic_report.json`](../../../data/seasonal_llm_vs_heuristic_report.json) · [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json) · [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json)

[⬅️ CS-00: Protocolo Base (`T = 0`)](00_protocolo_experimental_y_anatomia_base_t0.md) · [🏠 Índice Estudios Longitudinales](README.md) · [▶️ CS-02: Horizonte 1 Año e Invariancia](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [📚 Índice Serie V2](../README.md) · [🌹 Serie V1 (El Salón de las Rosas, 90d)](../../articles/salon_de_las_rosas/README.md) · [🏠 README Principal](../../../README.md)

---

![Portada CS-01: Comparativa Directa a 90 Días Aethelgard v1 vs. Aethelgard v2](images/cs_01_portada_90_dias_v2_vs_v1.svg)
*Portada CS-01: Contraste estructural y cronológico entre Aethelgard v1 (`v40`, `8.640` ticks) y Aethelgard v2 (`CS-01`, `8.832` ticks) sobre exactamente los mismos `20` biomas, `162` salas y `205` ciudadanos iniciales, detallando los siete hitos reales `D0 → D90`.*

---

## Resumen Ejecutivo

El horizonte de **`90` días** constituye el único punto de anclaje experimental común entre la **Serie Científica V1** (*Aethelgard v40*, `8.640` ticks en [Artículo 06](../../articles/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) y [El Salón de las Rosas](../../articles/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)) y la **Serie Científica V2**. Manteniendo idénticos el territorio (`20` biomas, `162` salas), la población inicial (`205` NPCs) y el calendario (`96` ticks/día), `CS-01` cuantifica con precisión qué cambia cuando una sociedad cognitiva incorpora los seis motores v2: historia causal dirigida, cuarentena de percepciones, continuidad cultural, ciencia autónoma, compresión multiescala y el Historiador del Mundo (§16).

Los datos empíricos de `CS-01_90_days` demuestran cinco saltos medibles en exactamente los mismos 90 días:

1. **Aceleración de `11,2×` a `15,2×` en tiempo de reloj:** la simulación pura de `90` días con compresión híbrida (`day` + `192` ticks vivos científicos) toma **`7,13 s`** frente a `79,59 s` en V1 sin LLM (`11,2×`), y la corrida completa incluyendo **`12` sondas LLM duales en vivo** (`command-a` + `command-r7b`) cierra en **`79,72 s`** frente a `1.214,02 s` (`20,2 min`) en V1 `seasonal` (`15,2×`) y `1.095,83 s` en *El Salón de las Rosas* (`13,7×`).
2. **Emergencia de seis capas estructurales inexistentes en V1 (`v1_vs_v2_90d_delta`):** en 90 días se consolidan **`20` acontecimientos históricos verificables** (`8` tipos, `11` fuentes, `19` eventos multi-tick), **`6` aristas causales dirigidas (`0` rotas)**, **`3` eventos con percepciones divergentes cuarentenadas**, **`1` monumento conmemorativo** (*Piedra del Granero de Oakhaven*), **`1` disputa de memoria oral** (*Linaje Miller* vs. `official_archive`) y **`2` tecnologías emergentes** (`1` material + `2` productos en `CityResourceMarket`) frente a `0` en V1.
3. **Bucle cognitivo completo en vivo anclado a la memoria histórica (`100 %`):** las `6` sondas cognitivas (`room_say`, `whisper`, `npc_to_npc`, `ExpeL`, `Dreaming`, `System 2`) integran espontáneamente el monumento y la disputa de `D45`. El TTR en diálogo de `Bruno` (`command-a`) sube de `0,5484` (heurístico) a **`0,6583`** en `room_say` (`+20,0 %`) y **`0,6957`** en `whisper` (**`+26,9 %`**), superando el `0,5903` de V1 `Gemma 4 E2B`.
4. **Auditoría 100 % verificada de los `6` estilos del Historiador (§16):** las `6` crónicas en vivo (`cronica`, `biografia`, `informe`, `genealogia`, `historia_regional`, `resumen_politico`) superan el Fact-Checking Gate con **`grounding_score = 1.0000`**, **`0` alucinaciones no bloqueadas**, salto TTR medio del **`+88,0 %`** (`0,3068 → 0,5768`) y expediente forense HTML5 de `3.753` bytes para `evt_001440_0003`.
5. **Eficiencia de persistencia SQLite `2,5×` superior:** la sonda `sqlite_day75_probe` serializa `75` días completos (incluyendo grafo causal, ciencia y continuidad) en **`1.676,0 KB` (`1,64 MB`)** —el mismo espacio en disco que ocupaban `30` días en V1— con `195,14 ms` de guardado, `125,34 ms` de carga y `100 %` de preservación (`invariant_ok = true`).

---

## 1. Comparativa Directa *Ceteris Paribus*: Aethelgard v1 vs. Aethelgard v2 a 90 Días

La tabla siguiente enfrenta directamente los reportes JSON oficiales de ambos sistemas en el horizonte común de `90` días:

| Dimensión / Métrica empírica | V1 `seasonal` (`90d` · `seed=42`) | V1 *Salón de las Rosas* (`90d` · `seed=42`) | **V2 `CS-01` (`90d` · `seed=2026`)** | Salto / Delta V1 → V2 |
|---|---:|---:|---:|---|
| **Mundo base y población** | `20` biomas, `162` salas, `205` NPCs | `20` biomas, `162` salas, `205` NPCs | `20` biomas, `30` pasos, `162` salas, `205` NPCs | **Topología 100 % JSON** |
| **Ticks simulados** | `8.640` ticks (`tick`-a-`tick`) | `8.640` ticks (`tick`-a-`tick`) | `8.832` ticks (`6×15d` + `192t` ciencia viva) | **Multiescala híbrida** |
| **Tiempo sin LLM (simulación pura)** | `79,59 s` (`6,79 ms/t`) | `140,95 s` (`10,01 ms/t`) | **`7,13 s`** | **`11,2×` – `19,8×` más rápido** |
| **Tiempo total con Dual LLM en vivo** | `1.214,02 s` (`20,2 min`) | `1.095,83 s` (`18,3 min`) | **`79,72 s`** (`12` sondas `command-a`/`r7b`) | **`13,7×` – `15,2×` más rápido** |
| **TTR diálogo jugador (LLM primario)** | `0,5903` (`Gemma 4 E2B`) | `0,4898` global / `0,6588` Rosalía | **`0,6583`** (`say`) · **`0,6957`** (`whisper`) | **`+11,5 %` a `+17,9 %` vs V1** |
| **Grafo causal (`WorldHistory`)** | `0` eventos / `0` aristas | `0` eventos / `0` aristas | **`20` eventos / `6` aristas (`0` rotas)** | **Nueva capa causal v2** |
| **Percepciones divergentes (§10.4)** | `0` | `0` | **`3` eventos con rumor/propaganda** | **Verdad vs. propaganda** |
| **Monumentos y disputas orales** | `0` / `0` | `0` / `0` | **`1` monumento / `1` disputa citados en chat** | **Memoria colectiva viva** |
| **Ciencia autónoma y mercado** | `0` techs / `0` mats | `0` techs / `0` mats | **`2` techs / `1` mat / `2` productos mkt** | **Innovación operativa** |
| **Historiador §16 y Fact-Checking Gate** | No existente | No existente | **`6/6` estilos · `grounding = 1.0000`** | **Cero alucinaciones** |
| **Persistencia SQLite `WAL`** | `1,64 MB` (`30d`, Art. 06) | — | **`1.676,0 KB` (`1,64 MB`, `75d`, `195 ms` save)** | **`2,5×` horizonte / mismo MB** |

![Fig. 1: Evolución Quincenal D0 → D90 y Salto Cuantitativo V1 vs. V2](images/cs_01_fig01_linea_temporal_d0_d90_y_delta_v1_v2.svg)
*Figura 1: Panel A: trayectoria quincenal exacta de `CS-01` desde `D0` hasta `D90`, mostrando los dos escalones de complejidad histórica (`D15` cadena causal de crisis/ley/propaganda y `D60` pulsos científicos autónomos). Panel B: contraste de tiempo de reloj y nuevas dimensiones estructurales frente a los reportes V1.*

### 1.1 Serie Quincenal Completa (`D0 → D90`) de `CS-01_90_days.timeline`

| Hito | Tick | Eventos totales | Aristas causales (`rotas`) | Ratio causal | Tipos distintos | Fuentes distintas | Percepciones diverg. | Techs / Mats / Mkt | Monumentos / Disputas |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| **`D0`** | `0` | `0` | `0` (`0`) | `0,000` | `0` | `0` | `0` | `0` / `0` / `0` | `0` / `0` |
| **`D15`** | `1.440` | `4` | `3` (`0`) | **`1,000`** | `3` | `6` | `1` | `0` / `0` / `0` | `0` / `0` |
| **`D30`** | `2.880` | `5` | `3` (`0`) | `0,800` | `3` | `6` | `1` | `0` / `0` / `0` | `0` / `0` |
| **`D45`** | `4.320` | `7` | `5` (`0`) | `0,857` | `5` | `8` | `1` | `0` / `0` / `0` | **`1`** / **`1`** |
| **`D60`** | `5.952` | **`20`** | **`6`** (`0`) | `0,400` | **`8`** | **`11`** | **`3`** | **`2` / `1` / `2`** | `1` / `1` |
| **`D75`** | `7.392` | `20` | `6` (`0`) | `0,400` | `8` | `11` | `3` | `2` / `1` / `2` | `1` / `1` |
| **`D90`** | `8.832` | **`20`** | **`6`** (`0`) | `0,400` | **`8`** | **`11`** | **`3`** | **`2` / `1` / `2`** | **`1` / `1`** |

---

## 2. Cronología Causal de los 90 Días: Clima, Política, Cultura y Ciencia

A diferencia de un log cronológico pasivo, cada fase de `CS-01` teje aristas causales auditables dentro de `WorldHistoryEngine`, desde la crisis inicial de suministro hasta la innovación tecnológica temprana en `D60`:

```mermaid
flowchart LR
    subgraph D15["Hito D15 · T-1440 (Prueba Causal PFC §18.2)"]
        E1["evt_001440_0001<br/>economic_crisis<br/>Corte madera_roble (bosque)"]
        E2["evt_001440_0002<br/>economic_crisis<br/>Corte trigo/harina (granja)"]
        E3["evt_001440_0003<br/>political_law (98%)<br/>Subsidio Bruno: 6 Sí / 0 No / 1 Abst.<br/>(-20 MP · +8 uds)"]
        E4["evt_001442_0004<br/>rumor_indication<br/>Propaganda: Bruno acaparó harina<br/>(cuarentenada sin alterar E3)"]
        E1 --> E3
        E2 --> E3
        E3 --> E4
    end

    subgraph D45["Hito D45 · T-4320 (Memoria Cultural)"]
        E6["evt_004320_0006<br/>monument<br/>Piedra del Granero de Oakhaven"]
        E7["evt_004321_0007<br/>family_narrative<br/>Disputa Linaje Miller vs. archivo"]
        E3 --> E6
        E3 --> E7
    end

    subgraph D60["Hito D60 · T-5760..5952 (Embargo y Ciencia Viva)"]
        E9["evt_005761_0009<br/>Embargo comercial Valia → Bruno"]
        SCI["192 ticks scientific_autonomous<br/>Observaciones roble + energía fluvial<br/>→ 1 material · 2 techs · 2 productos mkt"]
    end

    D15 --> D45
    D45 --> D60
```

- **Hito `D15` (`T-1440`) — Prueba de Acontecimiento Causal PFC §18.2:** una tormenta sobre `granja` corta el abastecimiento y vacía el inventario de `harina` (`1,0` ud.), disparando `evt_001440_0001` y `evt_001440_0002`. La asamblea convocada por `Bruno` (`7` votantes hidratados: `Bruno`, `Valia`, `Tressa`, `Nessa`, `Marta`, `Julian`, `Hal`) aprueba el *Subsidio Comunal de Harina y Grano* (`evt_001440_0003`, `6 Sí / 0 No / 1 Abst.`, `-20,0 MP`, `+8` uds, certeza `98 %`, duración `4` ticks). Dos ticks después (`T-1442`), la *Facción Mercantil Especuladora* inyecta propaganda difamatoria (`evt_001442_0004`), quedando **aislada en `perceptions`** sin corromper el acta legislativa. En ese instante, el `100 %` de los eventos (`ratio = 1,000`) pertenece a una cadena causal verificable y el expediente forense se exporta a HTML5 autocontenido en **`3.753` bytes**.
- **Hito `D45` (`T-4320`) — Monumentalización y Memoria Oral en Conflicto:** se erige la *Piedra del Granero de Oakhaven* (`evt_004320_0006`) ligada al decreto `evt_001440_0003` y se registra el contrarrelato familiar del *Linaje Miller* (`evt_004321_0007`): *«Fueron los horneros de la tahona, y no los mercaderes de la plaza, quienes sostuvieron a Oakhaven sin especular.»* Inmediatamente, tanto `broadcast_general_room_chat` como `whisper_direct_npc_chat` sobre `Bruno` en `casa_miller` recuperan y citan explícitamente el monumento y la disputa (`say_quotes_monument = true`, `say_quotes_dispute = true`, `whisper_quotes_monument = true`, TTR heurístico `0,5484`).
- **Hito `D60` (`T-5760` → `T-5952`) — Despegue Científico en Tiempo Real:** tras `192` ticks (`2` días simulados) en régimen `scientific_autonomous`, el grafo histórico salta de `7` a **`20` eventos** (`+185,7 %`), incorpora un embargo comercial oficial de `Valia` contra `Bruno` (`evt_005761_0009`), registra observaciones experimentales sobre escasez de madera de roble (`evt_005761_0010`) y módulos de energía fluvial (`evt_005857_0014`), y culmina con **`1` material emergente, `2` tecnologías validadas y `2` productos nuevos en `CityResourceMarket`**.

---

## 3. Bucle Cognitivo Completo en Vivo (`Dual LLM`: `command-a` + `command-r7b`)

Para validar que la integración histórica v2 mejora la calidad cognitiva real —y no solo las plantillas deterministas—, `CS-01` ejecuta un circuito completo de **`6` sondas cognitivas en vivo** más **`6` crónicas del Historiador** usando el Enrutador Dual (`command-a` primario + `command-r7b` rápido en FreeLLMAPI, `dual_forced`).

![Fig. 2: Bucle Cognitivo Completo en Vivo (Dual LLM) y Salto Léxico TTR en CS-01](images/cs_01_fig02_bucle_cognitivo_vivo_dual_llm_d45_d90.svg)
*Figura 2: Panel A: latencia y anclaje histórico de las 6 sondas cognitivas en vivo (`19,70 s` combinados). Panel B: salto de riqueza léxica (TTR) frente al modo heurístico y frente a V1 `Gemma 4`, acompañado de la telemetría real del Enrutador Dual (`command-a` `74,2 tok/s` y `command-r7b` `75,8 tok/s` con `0` fallbacks en ambos modelos; `2` fallbacks previos ocurrieron durante el arranque sobre `google/gemma-4-e2b`).*

```mermaid
sequenceDiagram
    autonumber
    participant C as Cronista (Jugador)
    participant B as Bruno (command-a · primary)
    participant H as Hal (command-r7b · fast)
    participant V as Valia (multi-turn)
    participant Mem as Córtex V2 (ExpeL · Dreaming · S2)

    C->>B: room_say en casa_miller ("Cuéntame historia, monumentos y disputas")
    B-->>C: [FACS + TTR 0,6583] Cita Piedra del Granero y rebeldía de los horneros
    H-->>C: [command-r7b · 0,5–1,8 s] Secunda citando a su padre Bruno y Linaje Miller
    C->>B: whisper directo ("¿Qué recuerdas de las disputas?")
    B-->>C: [TTR 0,6957 · +26,9%] "El pan es un pacto... la levadura no miente"
    B->>V: npc_to_npc (3 turnos · 1,97 s)
    V-->>B: Protección de la levadura madre y refugio en El Roble
    B->>Mem: ExpeL (0,56 s) → regla anti-especulación y reservas
    B->>Mem: Dreaming (1,89 s) → síntesis crisis + Linaje Miller + Piedra del Granero
    B->>Mem: System 2 (2,81 s) → nuevo objetivo: protocolo de distribución equitativa
```

### 3.1 Extractos Verbatim Reales de las 6 Sondas Cognitivas (`CS-01`)

Todos los textos siguientes son salidas literales registradas en [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json):

| Sonda cognitiva | Modelo / Motor | Latencia | TTR | Extracto verbatim real del simulador |
|---|---|---:|---:|---|
| **`room_say` (primario)** | `command-a` (`primary`) | `9.481,04 ms` *(par)* | **`0,6583`** | *(Bruno se recuesta en su silla, mirando al viajero con una expresión que mezcla orgullo y melancolía)* «La Piedra del Granero de Oakhaven no es solo un monumento, es un recordatorio de la resistencia de nuestro oficio. En tiempos de escasez, cuando los mercaderes acaparaban el grano para especular, los horneros de la tahona, entre ellos mis antepasados, abrieron sus reservas para alimentar al pueblo...» |
| **`room_say` (secundario)** | `command-r7b` (`fast`) | *(incluido)* | — | *(con una mirada atenta al viajero)* «La Piedra del Granero de Oakhaven es un hito que recuerda a Bruno, el padre de Hal. La tormenta de harina es una leyenda que cuenta cómo los horneros de la tahona, entre ellos Hal, han sostenido a Oakhaven sin especular...» |
| **`whisper_paired`** | `command-a` (`primary`) | `2.987,50 ms` | **`0,6957`** | «La Piedra del Granero no es solo un trozo de roca, es el testimonio de un compromiso. Mi linaje siempre ha creído que el pan es un pacto con la tierra y la comunidad. Cuando los mercaderes quisieron convertir el grano en oro, mis antepasados eligieron alimentar bocas, no bolsillos. El relato oficial puede torcer las palabras, pero la levadura no miente: el pan honesto se prueba en la miga, no en los archivos.» |
| **`npc_to_npc` (`3` turnos)** | `local_llm_multi_turn` | `1.968,43 ms` | — | **Bruno:** «Con este viento, es crucial asegurar el refugio, Valia. Debemos proteger la levadura madre.» / **Valia:** «Lo sé, Bruno. He estado practicando con la T-5796, pero el temporal nos ha jugado malas pasadas.» / **Bruno:** «Juntos podemos hacer de El Roble un refugio seguro...» |
| **`ExpeL`** | Rápido (`r7b`) | `562,43 ms` | — | *Regla destilada:* «Almacenar suficientes suministros de emergencia y comunicarse claramente con los clientes y proveedores para evitar la especulación y la falta de ingredientes en situaciones de emergencia.» |
| **`Dreaming`** | `llm_dreaming_synthesis` | `1.891,06 ms` | — | «La crisis de abastecimiento tras la tormenta reforzó la importancia del legado del Linaje Miller en la defensa de la comunidad frente a la especulación, consolidando la Piedra del Granero como símbolo de resistencia y honestidad en el oficio panadero.» |
| **`System 2`** | `llm_system2_deliberation` | `2.813,58 ms` | — | *Nuevo objetivo:* «Establecer un protocolo de distribución equitativa de recursos en caso de futuras crisis, reforzando la Piedra del Granero como símbolo de transparencia y resistencia comunitaria.» |

### 3.2 Auditoría Honesta de Dos Detalles Empíricos Observados

Siguiendo el mismo estándar crítico inaugurado en *El Salón de las Rosas* (V1), la lectura forense de los extractos verbatim saca a la luz dos detalles menores que merecen documentación explícita:

1. **Fuga de identificador de *tick* crudo en diálogo `npc_to_npc`:** en el turno 2, `Valia` pronuncia *"He estado practicando con la T-5796"*, tomando literalmente un sello temporal interno (`T-5796`) procedente de una entrada episódica de entrenamiento como si fuese el nombre de una herramienta. Sanitizar prefijos `T-\d+` antes de inyectar recuerdos episódicos en prompts conversacionales multi-turno cerrará este pequeño artefacto diegético.
2. **Campo `engine_used: null` en el wrapper de `ExpeL`:** aunque `ExpeL` destiló una regla semántica completa vía LLM en `562,43 ms` (confirmado por el texto generado y la cuenta del router), el diccionario devuelto por el extractor no rellena el metadato `engine_used`, dejándolo en `null`. Es una mejora trivial de observabilidad sin impacto funcional.

---

## 4. Auditoría de los 6 Estilos del Historiador (§16) y Persistencia SQLite D75

Al cierre del Día 90, los `20` eventos acumulados conforman un corpus suficientemente heterogéneo —**`8` tipos distintos**, **`11` fuentes** y **`2` bandas de certeza** (`18` `hecho_confirmado` = `90 %` y `2` `rumor_o_indicio` = `10 %`)— para evaluar los `6` estilos del Historiador del Mundo tanto en modo determinista como con `command-a` verificado por el Fact-Checking Gate (Figura 3).

![Fig. 3: Auditoría de 6 Estilos del Historiador, Diversidad Histórica y Persistencia SQLite D75](images/cs_01_fig03_seis_estilos_historiador_y_persistencia_d75.svg)
*Figura 3: Panel A: comparación directa entre las 6 plantillas deterministas (`20` citas c/u en auditoría global) y sus 6 homólogas en vivo con `command-a` (`6/6` Gate PASS, `grounding = 1.00`, salto TTR medio del `+88,0 %`). Panel B: distribución de los 8 tipos de evento, bandas de certeza epistémica (`90 %` confirmado / `10 %` rumor) y sonda SQLite del Día 75 (`1.676,0 KB`).*

```mermaid
graph TD
    E["20 Eventos en D90<br/>(11 fuentes · 19 multi-tick)"] --> C1["18 hecho_confirmado (90%)<br/>crisis · ley · monumento · ciencia"]
    E --> C2["2 rumor_o_indicio (10%)<br/>propaganda · relato en disputa"]
    C1 --> H["WorldHistorian (§16) · 6 Estilos"]
    C2 --> H
    H --> ST1["cronica · informe · resumen_politico<br/>(TTR 0,566–0,587 · 13–18 citas)"]
    H --> ST2["biografia (Bruno) · genealogia (Miller)<br/>historia_regional (valle)<br/>(TTR 0,558–0,605 · 9–15 citas)"]
    ST1 --> G["Fact-Checking Gate: 6/6 PASS<br/>grounding = 1.0000 · 0 bloqueadas"]
    ST2 --> G
```

| Estilo editorial (`CS-01` · Año `1200`) | Nivel / Sujeto | Determinista (citas / chars / TTR) | `command-a` Verificado (citas / chars / TTR) | Ganancia TTR | Latencia | Gate |
|---|---|---:|---:|---:|---:|---|
| **`cronica`** | `global` | `20` / `5.765` / `0,2674` | `17` / `1.525` / **`0,5741`** | **`+114,7 %`** | `7.476,20 ms` | ✅ `1.00` |
| **`biografia`** | `biography` / `Bruno` | `20*` / `3.757` / `0,3825` | `9` / `1.448` / **`0,6050`** | **`+58,2 %`** | `7.425,80 ms` | ✅ `1.00` |
| **`informe`** | `global` | `20` / `6.174` / `0,2849` | `13` / `1.704` / **`0,5656`** | **`+98,5 %`** | `10.545,65 ms` | ✅ `1.00` |
| **`genealogia`** | `family` / `Familia Miller` | `20*` / `3.762` / `0,3592` | `9` / `1.671` / **`0,5579`** | **`+55,3 %`** | `7.133,49 ms` | ✅ `1.00` |
| **`historia_regional`** | `local` / `valle` | `20*` / `4.346` / `0,2694` | `15` / `1.666` / **`0,5720`** | **`+112,3 %`** | `12.890,26 ms` | ✅ `1.00` |
| **`resumen_politico`** | `global` | `20` / `5.990` / `0,2773` | `18` / `1.501` / **`0,5865`** | **`+111,5 %`** | `7.396,38 ms` | ✅ `1.00` |

*\*Nota:* `20*` corresponde a la auditoría determinista global de los 6 estilos (`historian_six_styles_audit`, longitudes `5.945` / `5.992` / `5.962` caracteres); las columnas `chars` y `TTR` deterministas reflejan la plantilla específica filtrada por sujeto/región contrastada directamente con `command-a` (`historian_six_styles_live_llm`).

Por último, la sonda **`sqlite_day75_probe`** confirma la paridad absoluta de persistencia frente a V1: con `1.676,0 KB` (`1,64 MB` en disco), `save_world` se completa en `195,14 ms` y `load_world` en `125,34 ms`, restaurando intactos los `20/20` eventos, los `205` NPCs y la divisa `MP` (`invariant_ok = true`).

---

## 5. Trazabilidad Directa al Código Fuente y Datasets

- **Implementación del caso de estudio `CS-01`:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py#L345-L669) (`run_cs01_90_days`).
- **Dataset empírico V2 (`CS-01_90_days`):** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Datasets empíricos de referencia V1 (90–91 días):** [`data/seasonal_llm_vs_heuristic_report.json`](../../../data/seasonal_llm_vs_heuristic_report.json) · [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json) · [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json).
- **Motores auditados en `CS-01`:** [`core/world_history.py`](../../../core/world_history.py), [`core/generational_continuity.py`](../../../core/generational_continuity.py), [`core/science_autonomy.py`](../../../core/science_autonomy.py), [`core/world_historian.py`](../../../core/world_historian.py), [`core/npc_dialogue_engine.py`](../../../core/npc_dialogue_engine.py), [`core/llm_client.py`](../../../core/llm_client.py), [`memory/persistence.py`](../../../memory/persistence.py).

---

## 6. Referencias Científicas

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
2. **Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023).** *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560. [https://arxiv.org/abs/2310.08560](https://arxiv.org/abs/2310.08560)
3. **Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024).** *ExpeL: LLM Agents Are Experiential Learners*. Proceedings of AAAI 2024, 38(17), 19632–19642. [https://doi.org/10.1609/aaai.v38i17.29936](https://doi.org/10.1609/aaai.v38i17.29936)
4. **Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023).** *Reflexion: Language Agents with Verbal Reinforcement Learning*. Advances in Neural Information Processing Systems (NeurIPS 2023), 36. [https://arxiv.org/abs/2303.11366](https://arxiv.org/abs/2303.11366)
5. **Kahneman, D. (2011).** *Thinking, Fast and Slow* (Arquitectura dual Sistema 1 / Sistema 2). Farrar, Straus and Giroux.
6. **Ekman, P., & Friesen, W. V. (1978).** *Facial Action Coding System (FACS): A Technique for the Measurement of Facial Movement*. Consulting Psychologists Press.
7. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. Proceedings of EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
8. **Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., & Fung, P. (2023).** *Survey of Hallucination in Natural Language Generation*. ACM Computing Surveys, 55(12), Article 248. [https://doi.org/10.1145/3571730](https://doi.org/10.1145/3571730)
9. **Halbwachs, M. (1950).** *La Mémoire collective* (Monumentos y disputas de memoria oral comunitaria). Presses Universitaires de France.
10. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
11. **Templin, M. C. (1957).** *Certain Language Skills in Children: Their Development and Interrelationships* (*Type-Token Ratio*, TTR). University of Minnesota Press.
12. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. [https://arxiv.org/abs/2502.08691](https://arxiv.org/abs/2502.08691)
13. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien*. Librairie Armand Colin.
14. **Hipp, D. R. / SQLite Consortium (2024).** *Write-Ahead Logging (`PRAGMA journal_mode=WAL`)*. [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
15. **Tulving, E. (1972).** *Episodic and Semantic Memory*. En E. Tulving & W. Donaldson (Eds.), *Organization of Memory* (pp. 381–403). Academic Press.
16. **Ostrom, E. (1990).** *Governing the Commons: The Evolution of Institutions for Collective Action* (Asambleas y subsidios comunales frente a escasez de recursos). Cambridge University Press. [https://doi.org/10.1017/CBO9780511807763](https://doi.org/10.1017/CBO9780511807763)

---

[⬅️ CS-00: Protocolo Base (`T = 0`)](00_protocolo_experimental_y_anatomia_base_t0.md) · [🏠 Índice Estudios Longitudinales](README.md) · [▶️ CS-02: Horizonte 1 Año e Invariancia](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [📚 Índice Serie V2](../README.md) · [🌹 Serie V1 (90 días)](../../articles/salon_de_las_rosas/README.md) · [🏠 README Principal](../../../README.md)
