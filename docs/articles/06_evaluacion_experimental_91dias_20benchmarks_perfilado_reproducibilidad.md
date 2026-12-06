# Artículo 06 — Evaluación Experimental Integral a 91 Días, Batería de 20 Benchmarks Científicos, Simulaciones Pareadas a 90 Días con LLM Local, Perfilado CPU/RAM/SQLite y Reproducibilidad

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Índice de la Serie](README.md) · ◀️ [Artículo 05: Sociedad Emergente, Gobernanza, Parentesco 3G, Secretos ToM y Justicia](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · 🌹 [Subserie: El Salón de las Rosas](salon_de_las_rosas/README.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](en/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) · [🇫🇷 Français](fr/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) · [🇩🇪 Deutsch](de/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)
>
> **Serie:** NPC Cognitive Lab — Documentación Científica Integral (**Artículo 06 de 06 · Entrega de Cierre y Artículo Estrella**)  
> **Módulos auditados:** [`experiments/benchmarks/__init__.py`](../../experiments/benchmarks/__init__.py), [`experiments/benchmarks/memory_benchmarks.py`](../../experiments/benchmarks/memory_benchmarks.py), [`experiments/benchmarks/autonomy_benchmarks.py`](../../experiments/benchmarks/autonomy_benchmarks.py), [`experiments/benchmarks/society_benchmarks.py`](../../experiments/benchmarks/society_benchmarks.py), [`experiments/comparative_llm_eval.py`](../../experiments/comparative_llm_eval.py), [`experiments/ablation_and_external_eval.py`](../../experiments/ablation_and_external_eval.py), [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../experiments/seasonal_llm_vs_heuristic_eval.py), [`experiments/logger.py`](../../experiments/logger.py), [`core/memory_profiler.py`](../../core/memory_profiler.py), [`memory/persistence.py`](../../memory/persistence.py), [`server.py`](../../server.py), [`core/api_routes.py`](../../core/api_routes.py), [`main.py`](../../main.py), [`inspect_brain.py`](../../inspect_brain.py), [`tests/`](../../tests/)  
> **Evidencia empírica reproducible:** Evaluación longitudinal `91` días (`8.806` ticks): **`12/12` (`100 %`)** vs. **`3/12` (`25 %`)** en `4K`/`8K`, **`98,9 %`** ahorro de tokens (`564,9` vs. `50.359,2`) · Batería de **`20/20` benchmarks PASS (`100 %`)** en `26,54 s` · *LongMemEval/LoCoMo*: **`19/20` (`95,0 %`)** + ablación `5` semillas (**`0,9014 ± 0,0209`** vs. `0,1643` léxico, **`5,49×`**) · Simulaciones pareadas `90` días Run 1 vs. Run 2 (`0` *fallbacks* en `31/31` llamadas LLM, prueba en vivo `Gemma 4 E2B` **`4/4` vs. `0/4`**) · Perfilado limpio **`3,39 ms/tick`** (`0,907 ms/tick` fondo), **`4,02 MB`** heap pico `tracemalloc`, `SQLite WAL` **`1,64 MB`** a `30` días (`100 %` integridad) · **`67/67` tests `pytest` PASS** (`14` módulos), **`72` rutas REST**, **`0` bloques `except: pass`**

![Portada editorial estrella: Cronómetro astrolabio de evaluación longitudinal a 91 días sobre bóveda de memoria SQLite rodeada de 20 prismas de verificación, curvas de eficiencia frente a colapso de contexto y red isométrica CogLOD acoplada a enrutador dual](images/art06_portada_evaluacion_91dias_laboratorio_aethelgard.png)

---

## Resumen (*Abstract*)

A lo largo de los cinco artículos anteriores de esta serie hemos construido, formalizado y verificado subsistema por subsistema la arquitectura cognitiva desacoplada de **NPC Cognitive Lab (Aethelgard v40)**: la visión global en cinco capas (**Artículo 01**), el córtex de memoria 6-modal con índice bi-temporal `as_of`, *Core Memory* auto-editable y recuperación híbrida RRF de 5 canales (**Artículo 02**), el filtrado submilisegundo `FastDecisionGate` y el Enrutador Dual de LLM local (**Artículo 03**), el bucle autónomo intrínseco `D2A + Utility GOAP + HTN + ExpeL + Dreaming + CogLOD` (**Artículo 04**) y los cuatro pilares de la sociedad emergente de Fases 6–8 (**Artículo 05**). Sin embargo, en la investigación en agentes generativos abundan las demostraciones cualitativas breves que rara vez sobreviven a horizontes de meses simulados, a estudios de ablación multi-semilla, a comparativas cabeza a cabeza contra *baselines* de ventana completa ni a auditorías rigurosas de CPU, RAM, disco y concurrencia [4, 19, 20, 43, 44].

Este sexto y último artículo de la primera serie —concebido como el **artículo estrella de validación empírica, perfilado e ingeniería reproducible**— somete la plataforma íntegra de Aethelgard v40 (`205` habitantes, `20` biomas, `30` pasos, `162` localizaciones, `100` solares, `96` módulos Python y `72` rutas REST) a una **pirámide de evaluación en cinco niveles** diseñada bajo principios de falsabilidad experimental y ciencia computacional reproducible [42, 43, 44]:

1. **Evaluación comparativa multi-horizonte a `91` días (`8.806` ticks, `5` horizontes × `12` consultas transversales = `60` evaluaciones):** mientras los *baselines* de volcado secuencial (*Full-History Prompt Stuffing*) con ventanas realistas de `4.096` y `8.192` tokens sufren amnesia catastrófica por truncado FIFO (`685` y `625` entradas perdidas en el Día 91) y colapsan al **`25,0 %` (`3/12`)** —con un historial sin tope que escala linealmente hasta **`50.359,2` tokens/consulta**—, el Córtex Desacoplado v40 sostiene **`12/12` (`100,0 %`, IC 95 % Wilson `[75,8 %; 100 %]` por horizonte y `60/60`, IC 95 % `[94,0 %; 100 %]` agregado)** con un consumo cuasi-constante de **`513,8 → 564,9` tokens/consulta** (**`98,9 %` de ahorro** y compresión **`89,1×`** frente al historial sin tope; **`86,1 %`** de ahorro frente a `4K`) y `p50` de preparación de `3,99–18,10 ms`.
2. **Batería maestra de `20/20` benchmarks científicos no tautológicos (Fases 1–8):** ejecutados en entornos aislados en **`26,54 s`** totales en CPU local (`18/20` completan en `<0,65 s`), cubriendo siete familias funcionales (`100 %` PASS).
3. **Evaluación estándar externa *LongMemEval / LoCoMo* (`20` ítems) y estudio de ablación multi-semilla (`5` semillas: `7, 13, 21, 42, 99`):** Aethelgard v40 logra **`19/20` (`95,0 %`)** global (`4/4` en síntesis multi-sesión, actualización temporal, preferencias/reputación y abstención ante premisas falsas; `3/4` en recuperación de sesión única bajo `18` distractores). La ablación confirma que el córtex completo (**`0,9014 ± 0,0209`**) supera al *baseline* léxico (**`0,1643 ± 0,0000`**) en **`+0,7371` (`5,49×`)**, cuantificando el impacto causal de los embeddings neuronales ONNX 384d (**`+0,4105` MRR**), del almacén bi-temporal (**`+66,7 pp`** en exactitud temporal `as_of`) y del grafo/A-MEM (**`+5,7 pp`** en Recall@3).
4. **Simulaciones pareadas de estación completa (`90` días, `8.640` ticks) con LLM local (`Gemma 4 E2B` + `LFM3 1.7B`) frente a control heurístico:** comparamos sistemáticamente **Run 1** (pre-optimización) y **Run 2** (tras micro-optimizaciones de `reasoning_effort="none"`, *bypass* secundario ante `FastDecisionGate`, presupuesto de `80` tokens y parser FACS). Run 2 reduce el tiempo de reloj total en **`−22,0 %`** (`1.214,02 s → 946,55 s`), elimina el `100 %` de los *fallbacks* de `LFM3 1.7B` (**`3 → 0`** sobre `31/31` llamadas), eleva la velocidad de `Gemma 4 E2B` en **`+55,8 %`** (`4,3 → 6,7 tok/s`), multiplica la diversidad Jaccard en reflexiones nocturnas *Dreaming* de **`0,019 → 0,839` (`44,2×`)** y en la prueba final en vivo Día 90 con `Gemma 4 E2B` real vence **`4/4` (`100 %`, `1.053,5` tok, `9,03 s`) frente a `0/4` (`0 %`, `4.446,2` tok, `19,48 s`)** del *baseline* `4K`.
5. **Perfilado de sistemas (`cProfile`, `tracemalloc`, `MemoryProfiler`, `SQLite WAL`) y auditoría de ingeniería:** sin instrumentación, los `205` NPCs corren a **`0,907 ms/tick`** en fondo puro y **`3,390 ms/tick`** (`295 ticks/s`) en modo producción completo con `4` agentes hidratados, mercado y Fases 1–8 (coste marginal **`~0,26 ms/tick`** por agente hidratado adicional, frente a `9,41×` de *overhead* introducido por el propio profiler). El *heap* Python medido con `tracemalloc` permanece en **`3,72 MB` actuales / `4,02 MB` pico** tras `5` días (`35,99 KB/NPC` de media en `MemoryProfiler`, `0` fugas). La persistencia atómica `SQLite (WAL)` guarda el mundo entero tras **`30` días simulados (`2.880` ticks)** en **`104,93 ms`**, lo recarga en **`164,30 ms`** con **`100 %` de integridad**, ocupa solo **`1.680 KB` (`1,64 MB`)** y exhibe saturación sublineal de `cortex_memories` (`1.001 → 1.220` filas entre Días 7 y 30 gracias a *Dreaming*). La auditoría estática confirma **`96` archivos `.py` base (`29.665` LOC)** con **`0` bloques `except: pass` silenciosos**, reducciones de **`−69,0 %` a `−94,4 %`** en los seis monolitos históricos, **`72` rutas REST** (`13` *lock-free*) y **`67` pruebas `pytest` (`67/67` PASS en `175,32 s`, tras añadir los `3` tests de *Cognitive Seeding* de El Salón de las Rosas)**. Finalmente, documentamos formalmente las amenazas a la validez, el manual exacto de reproducibilidad y la hoja de ruta científica **`v41–v45`**.

**Palabras clave:** *Evaluación Longitudinal a 91 Días, Full-History Prompt Stuffing, Benchmarks Científicos, LongMemEval, LoCoMo, Estudio de Ablación Multi-Semilla, Simulaciones Pareadas 90 Días, Perfilado cProfile, tracemalloc, Persistencia SQLite WAL, Concurrencia Lock-Free, Amenazas a la Validez, Ciencia Computacional Reproducible.*

---

## 1. Introducción: De la Demostración Cualitativa a la Validación Empírica Falsable

El auge reciente de los agentes generativos basados en Modelos de Lenguaje de Gran Escala (LLMs) ha producido demostraciones visualmente fascinantes en entornos simulados —desde las rutinas cotidianas de `25` habitantes en *Generative Agents* [1] y los entornos mediados por *Game Master* de *Concordia* [24] hasta las civilizaciones sintéticas en la nube de *Project Sid* [22] y *AgentSociety* [23]—. Sin embargo, las revisiones sistemáticas más recientes sobre NPCs impulsados por LLMs [3, 4] y sobre memoria de largo plazo en agentes [19, 20, 29] convergen en un diagnóstico crítico: **la evaluación experimental del campo padece cuatro carencias estructurales que impiden distinguir entre ingeniería reproducible y espejismos de laboratorio**:

1. **Miopía temporal (*Short-Horizon Bias*):** la mayoría de las evaluaciones miden interacciones de unos pocos turnos o `1–2` días simulados, donde el historial todavía cabe íntegro dentro de una ventana de contexto de `4K` u `8K` tokens. En ese régimen trivial, el volcado ingenuo de todo el historial (*Full-History Prompt Stuffing*) enmascara su inevitable colapso posterior [19, 29]. Solo cuando la simulación supera la primera semana y avanza hacia los **`30`–`91` días** se revela la fractura entre arquitecturas que crecen como $O(T)$ y arquitecturas desacopladas con recuperación en $O(1)$ de contexto [8, 10, 14].
2. **Ausencia de ablaciones controladas con varianza estadística:** presentar un único número en una única semilla aleatoria impide saber si la mejora proviene de los embeddings neuronales, del índice bi-temporal, del grafo de entidades o simplemente de un ajuste afortunado del *prompt* [44]. Sin estudios de ablación multi-semilla (media $\pm 1\sigma$), la contribución causal de cada capa cognitiva queda indocumentada.
3. **Evaluaciones tautológicas desconectadas del rendimiento real:** muchos trabajos reportan únicamente jueces subjetivos LLM-as-a-Judge sin verificar si el agente recuerda hechos *as_of* contradictorios, respeta precios de mercado tras un reinicio de base de datos o mantiene latencias compatibles con hardware local (`ms/tick`, *heap* RAM en MB, tamaño de disco y concurrencia de peticiones) [5, 6, 43].
4. **Brecha entre la simulación sin LLM y el comportamiento con LLM real en vivo:** los modelos locales cuantizados (`1,7B–4B`) en CPU introducen latencias reales, modos de razonamiento oculto, formatos de acotación heterogéneos y riesgos de *thrashing* en RAM que jamás aparecen en pruebas sintéticas desconectadas. Solo una **simulación pareada de estación completa (`90` días)** contrastando la misma semilla con y sin Enrutador Dual LLM —más una prueba cabeza a cabeza con un modelo real en el Día 90— cierra la brecha entre la teoría y la producción.

Con el objetivo de responder rigurosamente a estas cuatro exigencias, el laboratorio experimental de **Aethelgard v40** articula toda su evidencia en una **Pirámide de Verificación Empírica en 5 Niveles**, representada en la **Figura 1**.

![Pirámide de Verificación Empírica en 5 Niveles y Protocolo Experimental Reproducible de Aethelgard v40](images/art06_fig01_piramide_verificacion_protocolo_experimental.svg)

*Figura 1. (Izquierda) Pirámide de verificación de cinco niveles que integra pruebas unitarias/regresión (`64` pruebas troncales + `3` pruebas del Salón de las Rosas = `67` tests `pytest`), perfilado CPU/RAM/SQLite, la batería de `20/20` benchmarks científicos, el estándar externo *LongMemEval/LoCoMo* (`20Q`) con ablación de `5` semillas, la evaluación comparativa a `91` días (`v40` vs. `4K`/`8K`) y las simulaciones pareadas a `90` días con LLM local. (Derecha) Superficie completa de comandos reproducibles, telemetría REST y métricas de higiene estática.*

El flujo operativo completo que encadena estos cinco niveles desde una instalación limpia hasta los reportes JSON y la auditoría de regresión se formaliza en el **Diagrama 1**:

```mermaid
flowchart TD
    ENV["Entorno Reproducible Local<br/>Python 3.14 + requirements.txt + ONNX 384d (224 MB)"] --> L1["Nivel 1 · Suite Pytest (14 módulos · 67 tests)<br/>python -m pytest"]
    L1 --> L2["Nivel 2 · 20 Benchmarks Científicos (Fases 1–8)<br/>ScientificBenchmarkSuite.run_full_scientific_suite()"]
    L2 --> L3["Nivel 3 · LongMemEval 20Q + Ablación 5 Semillas<br/>ExternalEvalAndAblationSuite (7, 13, 21, 42, 99)"]
    L3 --> L4["Nivel 4 · Comparativa 91 Días (8.806 Ticks)<br/>Decoupled v40 vs Full-History 4K / 8K / Uncapped"]
    L4 --> L5{"¿LM Studio Online<br/>localhost:1234/v1?"}
    L5 -- "Sí (Dual Gemma 4 + LFM3)" --> S90["Nivel 5 · Simulación Pareada 90 Días<br/>Run 1 vs Run 2 + Head-to-Head Vivo Día 90 (4/4 vs 0/4)"]
    L5 -- "No (Modo Offline)" --> H90["Control Determinista 90 Días<br/>Motor Cognitivo Heurístico (0 API Cloud)"]
    L2 --> PROF["Perfilado de Sistemas<br/>cProfile + tracemalloc + MemoryProfiler + SQLite WAL 30d"]
    S90 --> ART["Informes JSON Versionados en data/*.json<br/>+ Telemetría REST (72 rutas) + Figuras SVG"]
    H90 --> ART
    PROF --> ART
```

*Diagrama 1. Pipeline completo (`flowchart TD`) del protocolo experimental reproducible de Aethelgard v40. Cada nivel opera de forma determinista con semillas explícitas y genera artefactos JSON auditables en disco.*

---

## 2. Metodología Experimental, Hipótesis Falsables y Métricas Matemáticas

Siguiendo la metodología de experimentación en ingeniería de software de Wohlin et al. [42] y la lista de verificación de reproducibilidad en aprendizaje automático de Pineau et al. [44], formulamos explícitamente **seis hipótesis falsables ($H_1$–$H_6$)** antes de ejecutar la recolección empírica, especificando para cada una su variable dependiente, su criterio cuantitativo de refutación y el módulo exacto del repositorio que la instrumenta (**Tabla 1**).

| ID | Hipótesis Falsable | Variable Dependiente y Fórmula | Criterio de Refutación | Instrumento en el Repositorio |
| :-: | :--- | :--- | :--- | :--- |
| **$H_1$** | **Inmunidad frente a la amnesia longitudinal a `91` días** | Exactitud sobre `12` consultas transversales en $D \in \{1,7,14,30,91\}$ y ahorro de tokens $S(91)$ | Exactitud v40 $< 95\,\%$ o ahorro vs. sin tope $< 90\,\%$ en Día 91 | [`experiments/comparative_llm_eval.py`](../../experiments/comparative_llm_eval.py#L194-L362) |
| **$H_2$** | **Aporte causal no redundante de cada capa del córtex** | Puntuación compuesta multi-semilla ($5$ semillas) de `Full` frente a variantes ablacionadas (`No_Neural`, `No_BiTemporal`, `No_Graph`, `Lexical`) | Ganancia de `Full` sobre cualquier ablación $\le 0$ o ganancia total sobre léxico $< 0{,}50$ | [`experiments/ablation_and_external_eval.py`](../../experiments/ablation_and_external_eval.py#L248-L411) |
| **$H_3$** | **Supervivencia de todas las invariantes funcionales (Fases 1–8)** | Tasa de aprobación sobre los `20` benchmarks aislados + `67` tests de regresión | Cualquier benchmark `< PASS` o regresión en código rastreado | [`experiments/benchmarks/__init__.py`](../../experiments/benchmarks/__init__.py#L24-L95) |
| **$H_4$** | **Valor añadido real del Enrutador Dual LLM optimizado a `90` días** | Tasa de *fallback*, diversidad Jaccard/TTR y aciertos cabeza a cabeza Día 90 con `Gemma 4 E2B` real | Fallbacks $> 0$ en Run 2, diversidad LLM $\le$ heurístico o empate en sondas vivas Día 90 | [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../experiments/seasonal_llm_vs_heuristic_eval.py#L249-L669) |
| **$H_5$** | **Escalabilidad temporal y espacial en CPU doméstica** | Latencia limpia `ms/tick` (`205` NPCs), pendiente marginal por hidratado y *heap* pico `tracemalloc` | Latencia producción $> 10\text{ ms/tick}$ o crecimiento superlineal sin cota de RAM | `cProfile` + `tracemalloc` + [`core/memory_profiler.py`](../../core/memory_profiler.py#L115-L511) |
| **$H_6$** | **Persistencia transaccional sin pérdida y acotamiento en disco** | Integridad *round-trip* `SQLite WAL` (`1d–30d`), latencia `save/load` y tasa de crecimiento de filas | Integridad $< 100\,\%$, `save_world` $> 500\text{ ms}$ o BD $> 10\text{ MB}$ a `30` días | [`memory/persistence.py`](../../memory/persistence.py#L34-L732) |

*Tabla 1. Matriz de las seis hipótesis falsables ($H_1$–$H_6$) que estructuran la evaluación integral de Aethelgard v40.*

### 2.1 Definiciones Matemáticas Formales de las Métricas

Para garantizar comparabilidad exacta con la literatura de recuperación de información y evaluación de memoria (*LongMemEval* [19], *LoCoMo* [20], *RRF* [30], *BM25* [31]), fijamos las siguientes definiciones analíticas empleadas en todo el código experimental:

1. **Estimador determinista de tokens en español (`estimate_tokens`, [`comparative_llm_eval.py#L32-L36`](../../experiments/comparative_llm_eval.py#L32-L36)):** para las comparaciones reproducibles sin depender del tokenizador remoto de un proveedor concreto, el número de tokens de cualquier cadena $x$ se estima conservadoramente a razón de `3,8` caracteres/token (verificado adicionalmente con `prompt_tokens` reales reportados por `Gemma 4 E2B` en la Sección 6.2):

$$\widehat{\text{Tok}}(x) = \begin{cases} 0 & \text{si } |x| = 0 \\ \max\!\left(1,\; \text{round}\!\left(\dfrac{|x|}{3{,}8}\right)\right) & \text{si } |x| > 0 \end{cases}$$

2. **Factor de compresión contextual $C(T)$ y ahorro porcentual $S(T)$ en el horizonte $T$:** sean $\bar{\tau}_{\text{v40}}(T)$ los tokens medios de contexto enviados por Aethelgard v40 y $\bar{\tau}_{\text{unc}}(T)$ los tokens del historial cronológico sin truncar:

$$C(T) = \frac{\bar{\tau}_{\text{unc}}(T)}{\bar{\tau}_{\text{v40}}(T)}, \qquad S(T) = \left(1 - \frac{\bar{\tau}_{\text{v40}}(T)}{\bar{\tau}_{\text{unc}}(T)}\right) \times 100\,\%$$

3. **Métricas de recuperación y puntuación compuesta de ablación ([`ablation_and_external_eval.py#L248-L411`](../../experiments/ablation_and_external_eval.py#L248-L411)):** dado un conjunto de $Q$ consultas y el rango $r_q \in \{1, 2, \dots\} \cup \{\infty\}$ del primer documento relevante para la consulta $q$:

$$\text{MRR} = \frac{1}{Q}\sum_{q=1}^{Q} \frac{1}{r_q}, \qquad \text{Recall@3} = \frac{1}{Q}\sum_{q=1}^{Q} \mathbb{I}(r_q \le 3)$$

$$\text{Composite} = 0{,}40 \cdot \text{MRR} + 0{,}30 \cdot \text{Recall@3} + 0{,}30 \cdot \text{Acc}_{\text{temporal}}$$

4. **Intervalo de confianza de Wilson ($95\,\%$) para proporciones exactas [39]:** dado que varias pruebas alcanzan $p = 1{,}00$ (`12/12`, `20/20`, `60/60`), el intervalo normal clásico $\hat{p} \pm z\sqrt{\hat{p}(1-\hat{p})/n}$ degenera a anchura cero. Aplicamos el intervalo de **Wilson Score** ($z = 1{,}96$):

$$\text{IC}_{95\,\%}^{\text{Wilson}}(k, n) = \frac{\hat{p} + \dfrac{z^2}{2n} \pm z\sqrt{\dfrac{\hat{p}(1-\hat{p})}{n} + \dfrac{z^2}{4n^2}}}{1 + \dfrac{z^2}{n}}, \qquad \hat{p} = \frac{k}{n}$$

5. **Diversidad léxica y distancia de Jaccard por pares ([`seasonal_llm_vs_heuristic_eval.py#L75-L118`](../../experiments/seasonal_llm_vs_heuristic_eval.py#L75-L118)):** para un conjunto de $M$ salidas textuales $\{t_1, \dots, t_M\}$ con conjuntos de *tokens* normalizados $\{W_1, \dots, W_M\}$:

$$\text{TTR} = \frac{\left|\bigcup_{m=1}^{M} W_m\right|}{\sum_{m=1}^{M} |W_m|}, \qquad \bar{d}_{J} = \frac{2}{M(M-1)} \sum_{1 \le i < j \le M} \left(1 - \frac{|W_i \cap W_j|}{|W_i \cup W_j|}\right)$$

donde $\bar{d}_{J} \to 0$ indica plantillas repetitivas idénticas (colapso de variedad) y $\bar{d}_{J} \to 1$ indica máxima originalidad léxica entre episodios o turnos consecutivos.

---

## 3. Evaluación Comparativa Longitudinal a `91` Días (`8.806` Ticks): Córtex Desacoplado v40 vs. *Full-History Stuffing*

El núcleo científico del proyecto consiste en demostrar empíricamente que **separar la memoria persistente de la ventana de atención del LLM** elimina el fenómeno *Lost in the Middle* [29] y la amnesia por recorte FIFO a lo largo de una estación completa. El protocolo implementado en [`ComparativeArchitectureEvaluator.run_multi_horizon_comparison()`](../../experiments/comparative_llm_eval.py#L194-L362) ejecuta **exactamente la misma historia longitudinal** de Aethelgard desde el Día 1 hasta el Día 91 (`T-8806`) sobre tres sistemas en paralelo:
- **Sistema A (`DecoupledCortex_v40`):** `FastDecisionGate` (`0` tokens cuando procede) + `CoreMemory` fija + Recuperación Híbrida RRF de 5 canales (`top-5`) + `BiTemporalMemoryStore` (`as_of`) + poda sináptica *Dreaming* (curva de Ebbinghaus [34]).
- **Sistema B (`FullHistoryStuffing_4K`):** concatenación cronológica de todos los eventos y turnos con recorte FIFO al superar **`4.096` tokens** ([`FullHistoryStuffingBaseline`](../../experiments/comparative_llm_eval.py#L39-L86)), representativo de hardware local estándar.
- **Sistema C (`FullHistoryStuffing_8K`):** idéntica arquitectura FIFO pero doblando el presupuesto de contexto a **`8.192` tokens**, más el registro exacto del **historial sin tope (`uncapped`)** como referencia teórica de coste $O(T)$.

### 3.1 Evolución Multi-Horizonte (`D1`, `D7`, `D14`, `D30`, `D91`)

Los resultados registrados en [`data/comparative_eval_report.json`](../../data/comparative_eval_report.json) se resumen en la **Tabla 2** y se visualizan integralmente en la **Figura 2**.

| Horizonte (`Tick`) | Memorias Activas v40 | Exactitud v40 (IC 95 % Wilson) | Tokens Medios v40 | Latencia `p50` / `p95` v40 (`ms`) | Exactitud `4K` (Truncadas) | Exactitud `8K` (Truncadas) | Historial Sin Tope (`tok`) | Compresión $C(T)$ | Ahorro vs. Sin Tope $S(T)$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Día 1** (`T-166`) | `59` | **`12/12` (`100 %`)** `[75,8–100]` | **`513,8`** | `12,76` / `2.106,4` | `8/12` (`66,7 %`) · `0` | `8/12` (`66,7 %`) · `0` | `1.180,3` | `2,30×` | **`56,5 %`** |
| **Día 7** (`T-742`) | `100` | **`12/12` (`100 %`)** `[75,8–100]` | **`542,9`** | `3,99` / `2.839,9` | `3/12` (`25,0 %`) · `12` | `8/12` (`66,7 %`) · `0` | `4.448,5` | `8,19×` | **`87,8 %`** |
| **Día 14** (`T-1414`) | `137` | **`12/12` (`100 %`)** `[75,8–100]` | **`556,2`** | `6,21` / `3.043,6` | `3/12` (`25,0 %`) · `68` | `6/12` (`50,0 %`) · `3` | `8.271,6` | `14,87×` | **`93,3 %`** |
| **Día 30** (`T-2950`) | `193` | **`12/12` (`100 %`)** `[75,8–100]` | **`563,5`** | `11,57` / `3.627,8` | `4/12` (`33,3 %`) · `196` | `4/12` (`33,3 %`) · `136` | `17.044,9` | `30,25×` | **`96,7 %`** |
| **Día 91** (`T-8806`) | `338` | **`12/12` (`100 %`)** `[75,8–100]` | **`564,9`** | `18,10` / `2.752,5` | **`3/12` (`25,0 %`) · `685`** | **`3/12` (`25,0 %`) · `625`** | **`50.359,2`** | **`89,15×`** | **`98,9 %`** |
| **Agregado (`5` hor.)** | — | **`60/60` (`100 %`)** `[94,0–100]` | **`548,3`** | `10,53` / `2.874,1` | **`21/60` (`35,0 %`)** `[24,2–47,6]` | **`29/60` (`48,3 %`)** `[36,2–60,7]` | `16.260,9` | — | **`98,9 %` (D91)** |

*Tabla 2. Evolución longitudinal completa de precisión, tokens por consulta, compresión $C(T)$, ahorro $S(T)$ y entradas truncadas por FIFO en [`data/comparative_eval_report.json`](../../data/comparative_eval_report.json). El pico en `p95` (`2,1–3,6 s`) corresponde exclusivamente al primer cálculo de embeddings ONNX en consultas no cacheadas, mientras la mediana `p50` permanece entre `4` y `18 ms`.*

![Evaluación Longitudinal a 91 Días (8.806 Ticks): Exactitud, Escalado de Tokens en Escala Log10 y Amnesia por Truncado FIFO](images/art06_fig02_evaluacion_91dias_precision_tokens_truncado.svg)

*Figura 2. (A) Exactitud sobre `12` consultas ground-truth a lo largo de `91` días: v40 permanece plana en `100 %` (`12/12`), `4K` cae al `25 %` ya en el Día 7 y `8K` replica el colapso del `25 %` en el Día 91. (B) Crecimiento logarítmico de tokens por consulta: el historial sin tope escala linealmente hasta `50.359` tokens (~`553` tok/día adicionales), mientras v40 converge asintóticamente a `564,9` tokens (`+9,9 %` total en `91` días frente a `+4.167 %` del historial bruto). (C) Tarjetas por horizonte detallando entradas perdidas por truncado FIFO (`0 → 685` en `4K`, `0 → 625` en `8K`), ahorro porcentual y memorias activas de `Valia`.*

### 3.2 Anatomía del Fallo: Mapa de Calor `12` Consultas × `5` Horizontes

El análisis agregado oculta *por qué* fallan los modelos basados en ventana deslizante. La **Figura 3** y la **Tabla 3** diseccionan las **`60` celdas (`12` consultas × `5` horizontes)** y revelan **dos mecanismos de fallo completamente distintos e irreductibles**:

1. **Ceguera estructural bi-temporal desde el Día 1 (`Q04`, `Q05`, `Q07`, `Q08` — `0/20` aciertos en `4K` y `8K`):** incluso en el Día 1 con **`0` entradas truncadas**, los *baselines* `4K` y `8K` fallan el `100 %` de las consultas temporales que exigen distinguir un valor vigente de uno histórico (`Q04` precio del trigo *antes* de la crisis vs. `Q05` precio *actual*; `Q07` estado civil `casado` en `T-15` vs. `Q08` `divorciado` en `T-50`). Al mezclar hechos antiguos y nuevos en un mismo flujo plano de texto sin marcas de validez `[event_tick, valid_until_tick]`, el texto lineal carece de semántica determinista `as_of(tick)` [10, 14].
2. **Erosión progresiva por desplazamiento FIFO (`Q02`, `Q03`, `Q06`, `Q09`, `Q11`):** en el Día 1, cuando todo cabe en memoria, `4K` y `8K` aciertan estas cinco consultas (`8/12`). Sin embargo, al acumularse la crónica diaria (~`553` tokens/día), la ventana `4K` expulsa los episodios fundacionales **entre el Día 1 y el Día 7** (`12` entradas truncadas $\rightarrow$ caen simultáneamente `Q02`, `Q03`, `Q06`, `Q09` y `Q11`: precisión `66,7 % → 25,0 %`), y la ventana `8K` simplemente retrasa el mismo desenlace dos semanas (`D14: 6/12`, `D30: 4/12`, `D91: 3/12` con `625` entradas truncadas). En el Día 91 solo sobreviven en `4K`/`8K` los tres hechos anclados al encabezado estático o a eventos recientes (`Q01`, `Q10`, `Q12`).

![Mapa de Calor de Degradación por Consulta (12 Pruebas × 5 Horizontes: Días 1 a 91)](images/art06_fig03_heatmap_12_consultas_5_horizontes.svg)

*Figura 3. Matriz binaria de `12` consultas transversales × `5` horizontes comparando Córtex Desacoplado v40 (`60/60`, indicando además los tokens exactos enviados por consulta) frente a `Full-History 8K` (`29/60`) y `Full-History 4K` (`21/60`). Obsérvese la banda roja vertical permanente en las cuatro consultas bi-temporales (`Q04, Q05, Q07, Q08`) y el frente de onda de borrado FIFO que barre `Q02, Q03, Q06, Q09, Q11`.*

| ID | Categoría Cognitiva | Tokens v40 (Día 91) | Aciertos v40 (`D1–D91`) | Aciertos `8K` (`D1–D91`) | Aciertos `4K` (`D1–D91`) | Causa Raíz del Comportamiento |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- |
| `Q01` | `long_term_episodic` | `761` | `5/5` | `5/5` | `5/5` | Episodio saliente preservado por RRF + Ebbinghaus en v40 y por repetición en cabecera/resumen |
| `Q02` | `zero_token_gate` | `762` | `5/5` | `2/5` | `1/5` | Alerta de estafa desplazada en `4K` desde `D7` y en `8K` desde `D14` |
| `Q03` | `procedural_skill_offer` | **`0`** | `5/5` | `2/5` | `1/5` | Resuelta en **`0` tokens** por `FastDecisionGate` en v40; expulsada por FIFO en `4K`/`8K` |
| `Q04` | `bitemporal_as_of` | `255` | `5/5` | **`0/5`** | **`0/5`** | Exige consulta histórica `as_of(tick)` no ambigua (`BiTemporalMemoryStore`) |
| `Q05` | `bitemporal_current` | `743` | `5/5` | **`0/5`** | **`0/5`** | Exige distinguir hecho vigente (`is_current=True`) frente a valores obsoletos |
| `Q06` | `governance_law` | `802` | `5/5` | `3/5` | `1/5` | Decreto de Asamblea (`ley_vigente`) barrido en `4K` (`D7`) y en `8K` (`D30`) |
| `Q07` | `bitemporal_social_past` | `66` | `5/5` | **`0/5`** | **`0/5`** | Estado civil histórico `as_of(T-15) = casado` imposible en texto plano |
| `Q08` | `bitemporal_social_now` | `600` | `5/5` | **`0/5`** | **`0/5`** | Divorcio bi-temporal vigente en conflicto con registros anteriores de boda |
| `Q09` | `kinship_birth_or_wedding` | `628` | `5/5` | `4/5` | `2/5` | Nacimiento dinámico (`Aarón` / `Brisa`) perdido en `D91` en ambas ventanas FIFO |
| `Q10` | `health_care` | `957` | `5/5` | `5/5` | `5/5` | Registro sanitario reciente retenido en la cola viva de los últimos días |
| `Q11` | `justice_guard` | `656` | `5/5` | `3/5` | `1/5` | Sanción judicial de la Guardia expulsada de `4K` en `D7` y de `8K` en `D30` |
| `Q12` | `core_identity` | `549` | `5/5` | `5/5` | `5/5` | Identidad base protegida en `<persona>` (v40) y cabecera fija (`persona_header`) |

*Tabla 3. Taxonomía completa de las `12` consultas ground-truth de [`ComparativeArchitectureEvaluator._build_eval_queries()`](../../experiments/comparative_llm_eval.py#L92-L192), confirmando la hipótesis $H_1$ con margen aplastante (`60/60` vs. `21/60` y `29/60`, y `98,9 %` de ahorro en el Día 91).*

Obsérvese un resultado matemático decisivo: duplicar la ventana de contexto de `4K` a `8K` **no soluciona la amnesia longitudinal**, únicamente desplaza el punto de colapso unos `14` días a costa de duplicar la latencia de *prefill* cuadrática $O(L^2)$ del transformador. Incluso escalando a ventanas teóricas de `128K`, tras un año simulado (`365` días $\times 553\text{ tok/día} \approx 201.845$ tokens) la memoria bruta desborda cualquier modelo local, mientras que el Córtex Desacoplado v40 se mantiene en torno a **`~565` tokens** independientemente de que haya transcurrido una semana, un trimestre o un año entero.

### 3.3 Leyes de Escalado Analíticas, Horizontes Críticos de Saturación y Significación Estadística

Ajustando la curva empírica del historial sin truncar $\bar{\tau}_{\text{unc}}(T)$ entre el Día 1 (`1.180,3` tok) y el Día 91 (`50.359,2` tok) mediante regresión lineal sobre los cinco horizontes, se obtiene una tasa de acumulación diaria $\beta_{\text{hist}} = 546{,}4\text{ tok/día}$ ($R^2 = 0{,}9999$), mientras que la pendiente del Córtex Desacoplado v40 tiende a cero ($\beta_{\text{v40}} \approx 0{,}45\text{ tok/día}$ amortiguado por *Dreaming*):

$$\bar{\tau}_{\text{unc}}(T) \approx 634 + 546{,}4 \cdot T, \qquad \bar{\tau}_{\text{v40}}(T) \approx 514 + 51 \cdot \left(1 - e^{-T/12}\right)$$

De esta relación se deduce el **horizonte crítico de saturación $T_{\text{crit}}(W)$** en el que una ventana deslizante de tamaño $W$ tokens comienza a expulsar episodios fundacionales por recorte FIFO:

$$T_{\text{crit}}(W) = \frac{W - 634}{546{,}4} \implies \begin{cases} T_{\text{crit}}(4\text{K}) \approx \mathbf{6{,}3\text{ días}} & (\text{observado empíricamente entre D1 y D7}) \\ T_{\text{crit}}(8\text{K}) \approx \mathbf{13{,}8\text{ días}} & (\text{observado empíricamente en D14: } 3\text{ trunc.}) \\ T_{\text{crit}}(32\text{K}) \approx \mathbf{58{,}8\text{ días}} & (\text{colapsa antes de completar } 1\text{ estación}) \\ T_{\text{crit}}(128\text{K}) \approx \mathbf{238{,}7\text{ días}} & (\text{colapsa antes de completar } 1\text{ año}) \end{cases}$$

A su vez, sometiendo la matriz agregada de `60` evaluaciones (`60/60` v40 frente a `21/60` en `4K` y `29/60` en `8K`) a pruebas exactas no paramétricas para muestras emparejadas (**prueba exacta de McNemar** con corrección de continuidad y **prueba exacta de Fisher** bilateral) se confirma una significación estadística extrema:

$$\chi^2_{\text{McNemar}}(\text{v40 vs. 4K}) = \frac{(39 - 0 - 1)^2}{39 + 0} = 37{,}03 \;\;(p < 10^{-9}), \qquad \chi^2_{\text{McNemar}}(\text{v40 vs. 8K}) = \frac{(31 - 0 - 1)^2}{31 + 0} = 29{,}03 \;\;(p < 10^{-7})$$

Más aún, en la ablación multi-semilla (Sección 5.2), el tamaño del efecto estandarizado (**$d$ de Cohen**) entre `Full_VanguardCortex` ($0{,}9014 \pm 0{,}0209$) y las variantes ablacionadas confirma efectos masivos y no atribuibles al azar muestral:

$$d_{\text{Cohen}} = \frac{\mu_A - \mu_B}{\sqrt{\dfrac{\sigma_A^2 + \sigma_B^2}{2}}} \implies \begin{cases} d(\text{Full vs. No\_Neural}) = \mathbf{20{,}12} \\ d(\text{Full vs. No\_BiTemporal}) = \mathbf{9{,}57} \\ d(\text{Full vs. Lexical}) = \mathbf{49{,}88} \end{cases}$$

---

## 4. Batería Maestra de los `20/20` Benchmarks Científicos (Fases 1–8)

Mientras la evaluación de `91` días mide la estabilidad longitudinal del recuerdo, la garantía de que **ninguno de los subsistemas cognitivos, autónomos o institucionales degrada silenciosamente** descansa sobre [`ScientificBenchmarkSuite`](../../experiments/benchmarks/__init__.py#L16-L96). Su arquitectura modular descompone los `20` benchmarks en tres *mixins* especializados heredados por una fachada única, más los evaluadores externos y longitudinales, como ilustra el **Diagrama 2**:

```mermaid
classDiagram
    class ScientificBenchmarkSuite {
        +run_full_scientific_suite(world_server, log_path) Dict
    }
    class MemoryBenchmarksMixin {
        +run_bitemporal_recall_benchmark() Dict
        +run_hybrid_retrieval_benchmark() Dict
        +run_tom_contradiction_and_false_belief_benchmark() Dict
        +run_decision_gate_efficiency_benchmark() Dict
        +run_personality_drift_test(agent, num_cycles) Dict
        +run_cog_lod_scalability_benchmark(ticks) Dict
    }
    class AutonomyBenchmarksMixin {
        +run_gratitude_longitudinal_weeks_benchmark() Dict
        +run_fraud_distrust_and_guild_rumor_benchmark() Dict
        +run_treatise_to_market_offer_benchmark() Dict
        +run_phase4_d2a_hobby_aspiration_diary_benchmark() Dict
        +run_phase4_self_directed_study_and_expel_benchmark() Dict
        +run_phase4_emergent_npc_dialogue_and_neural_embed_benchmark() Dict
        +run_phase45_longmemeval_ablation_and_htn_benchmark() Dict
        +run_phase5_longitudinal_stability_and_economy_benchmark(days) Dict
    }
    class SocietyBenchmarksMixin {
        +run_phase6_climate_market_bilateral_trade_and_loans_benchmark() Dict
        +run_phase6_emergent_assembly_laws_boycott_and_sqlite_benchmark() Dict
        +run_phase7_kinship_marriage_birth_mentorship_and_sqlite_benchmark() Dict
        +run_phase7_extramarital_tom_false_belief_exposure_and_nepotism_benchmark() Dict
        +run_phase8_health_healer_and_justice_guard_loop_benchmark() Dict
        +run_phase8_decoupled_vs_full_history_baseline_benchmark(horizons_days) Dict
    }
    class ExternalEvalAndAblationSuite {
        +run_longmemeval_locomo_eval(seed) Dict
        +run_ablation_study(seeds) Dict
    }
    class ComparativeArchitectureEvaluator {
        +run_multi_horizon_comparison(horizons_days, ...) Dict
        +save_comparative_report(report, out_json) str
    }

    MemoryBenchmarksMixin <|-- ScientificBenchmarkSuite
    AutonomyBenchmarksMixin <|-- ScientificBenchmarkSuite
    SocietyBenchmarksMixin <|-- ScientificBenchmarkSuite
    ScientificBenchmarkSuite ..> ExternalEvalAndAblationSuite : "invoca en #13"
    ScientificBenchmarkSuite ..> ComparativeArchitectureEvaluator : "invoca en #20"
```

*Diagrama 2. Diagrama de clases (`classDiagram`) del paquete modular de evaluación [`experiments/benchmarks/`](../../experiments/benchmarks/__init__.py) y su relación con los evaluadores externos (`ExternalEvalAndAblationSuite`) y longitudinales (`ComparativeArchitectureEvaluator`).*

Todos los benchmarks fueron ejecutados **en vivo y cronometrados individualmente** sobre CPU local (`Python 3.14.3`, embeddings ONNX CPU 384d `paraphrase-multilingual-MiniLM-L12-v2` activos). El resultado completo —**`20/20` PASS (`100,0 %`, IC 95 % Wilson `[83,9 %; 100 %]`) en `26,54 s` totales**— se presenta visualmente en la **Figura 4** y con detalle auditable en la **Tabla 4**.

![Scoreboard Maestro de los 20/20 Benchmarks Científicos (Fases 1–8 · Tiempo Total: 26,54 s)](images/art06_fig04_scoreboard_20_benchmarks_cientificos.svg)

*Figura 4. Scoreboard en vivo de los `20` benchmarks científicos agrupados en siete familias funcionales con barras logarítmicas de tiempo de ejecución. `18` de los `20` benchmarks completan en menos de `0,65 s`; solo los dos ensayos multi-día (`#14` a `10` días = `3,93 s` y `#20` comparativo a `10` días con embeddings completos = `20,18 s`) superan el segundo.*

| # | Benchmark y Ancla de Código | Familia | Tiempo (`ms`) | Métricas Clave Verificadas en Vivo | Veredicto |
| :-: | :--- | :--- | :---: | :--- | :-: |
| `#01` | [`bitemporal_recall`](../../experiments/benchmarks/memory_benchmarks.py#L16) | Memoria & ToM | `6,2` | **`6/6` (`100 %`)** consultas históricas `as_of` · `3` versiones auditables del precio del trigo | **PASS** |
| `#02` | [`hybrid_retrieval_rrf`](../../experiments/benchmarks/memory_benchmarks.py#L61) | Memoria & ToM | `148,5` | ONNX 384d · **MRR `0,9167`** vs. `0,4222` léxico (**`+0,4945`**) · **`Recall@3 = 1,00`** | **PASS** |
| `#03` | [`tom_contradiction_and_false_belief`](../../experiments/benchmarks/memory_benchmarks.py#L151) | Memoria & ToM | `36,8` | `TP=4, FP=0, TN=4, FN=0` · **`F1 = 1,00`** · *Sally–Anne* `Bruno` verificado | **PASS** |
| `#04` | [`decision_gate_efficiency`](../../experiments/benchmarks/memory_benchmarks.py#L219) | Decision Gating | `44,7` | **`6/6` (`100 %`)** enrutado · **`66,7 %`** resuelto en `0` tok · **`p50 = 0,02 ms`**, `p95 = 0,07 ms` | **PASS** |
| `#05` | [`personality_drift_and_sleep`](../../experiments/benchmarks/memory_benchmarks.py#L286) | Autonomía & Sueño | `56,5` | `20` ciclos estrés · deriva `2,018 → 1,810` tras sueño · `<persona>` preservada | **PASS** |
| `#06` | [`cog_lod_205_scalability`](../../experiments/benchmarks/memory_benchmarks.py#L336) | Escalabilidad | `45,0` | `205` NPCs × `24` ticks en `38,2 ms` (**`1,59 ms/t`**, `628,9 t/s`) · Tiers `27 / 68 / 110` | **PASS** |
| `#07` | [`living_world_gratitude_2weeks`](../../experiments/benchmarks/autonomy_benchmarks.py#L19) | Mundo Vivo | `131,4` | `1.344` ticks (`14` sueños, `28` podas ruido) · `trust = 1,00` (`TRUSTED_BENEFACTOR`, `0,80×`) tras SQLite | **PASS** |
| `#08` | [`living_world_fraud_guild_rumor`](../../experiments/benchmarks/autonomy_benchmarks.py#L106) | Economía & Política | `45,3` | Bloqueo víctima `0` tok · Rumor gremial `Bruno`: **`SUSPICIOUS` (`−0,467`)**, `ToM = 0,35`, `+30 %` | **PASS** |
| `#09` | [`living_world_treatise_market_offer`](../../experiments/benchmarks/autonomy_benchmarks.py#L167) | Mundo Vivo | `89,0` | Tratado $\rightarrow$ nuevo bien en mercado $\rightarrow$ anunciado en `0` tok $\rightarrow$ compra + SQLite | **PASS** |
| `#10` | [`phase4_d2a_hobby_aspiration_diary`](../../experiments/benchmarks/autonomy_benchmarks.py#L246) | Autonomía & Sueño | `31,7` | Metas `HOBBY` y `ASPIRATION` activadas · penalización fóbica `0,324` · `4` diarios + `2` enlaces A-MEM | **PASS** |
| `#11` | [`phase4_self_directed_study_and_expel`](../../experiments/benchmarks/autonomy_benchmarks.py#L345) | Autonomía & Sueño | `48,3` | Estudio autónomo de tratado + `2` lecciones *ExpeL* elevan `SEEK_SHELTER` a `1,06` bajo tormenta | **PASS** |
| `#12` | [`phase4_emergent_npc_dialogue_and_neural_embed`](../../experiments/benchmarks/autonomy_benchmarks.py#L436) | Memoria & ToM | `50,8` | Diálogo `3` turnos con `0` *boilerplate* + ONNX 384d similitud paráfrasis **`0,7236`** | **PASS** |
| `#13` | [`phase45_longmemeval_ablation_and_htn`](../../experiments/benchmarks/autonomy_benchmarks.py#L518) | Memoria & ToM | `643,0` | *LongMemEval* **`19/20` (`95 %`)** · Ablación **`0,8913` vs. `0,1643`** (`+0,727`) · HTN completado | **PASS** |
| `#14` | [`phase5_longitudinal_stability_and_economy`](../../experiments/benchmarks/autonomy_benchmarks.py#L606) | Escalabilidad | `3.929,8` | `10` días (`960` ticks) · latencia estable `4,70 → 2,93 ms/t` (`O(1)`) · `54` mems, `2` HTN, stock sano | **PASS** |
| `#15` | [`phase6_climate_market_bilateral_trade_and_loans`](../../experiments/benchmarks/society_benchmarks.py#L19) | Economía & Política | `285,4` | Harina `15,0 → 44,56 → 25,02 MP` tras subsidio · comercio, contrato, impago préstamo y obra | **PASS** |
| `#16` | [`phase6_emergent_assembly_laws_boycott_and_sqlite`](../../experiments/benchmarks/society_benchmarks.py#L148) | Economía & Política | `358,8` | `205` NPCs en `4` facciones · impuesto `8 % → 4 %` (`as_of`) · `GUILD_BOYCOTT` + recarga SQLite | **PASS** |
| `#17` | [`phase7_kinship_marriage_birth_mentorship_and_sqlite`](../../experiments/benchmarks/society_benchmarks.py#L249) | Sociedad & Orden | `218,4` | Genealogía 3G · bloqueo consanguinidad · nacimiento **`Brisa`** (`205→206`) · mentoría + SQLite | **PASS** |
| `#18` | [`phase7_extramarital_tom_false_belief_exposure_and_nepotism`](../../experiments/benchmarks/society_benchmarks.py#L356) | Sociedad & Orden | `135,2` | Falsa creencia $\rightarrow$ testigo $\rightarrow$ divorcio `as_of` · voto **`Hal +0,742`** vs. **`Nalia −0,428`** + herencia | **PASS** |
| `#19` | [`phase8_health_healer_and_justice_guard_loop`](../../experiments/benchmarks/society_benchmarks.py#L463) | Sociedad & Orden | `53,2` | Curación `Elena→Valia` + multa `3,0 MP` a Tesorería + detención `48t` + `antecedente_penal` SQLite | **PASS** |
| `#20` | [`phase8_decoupled_vs_full_history_baseline`](../../experiments/benchmarks/society_benchmarks.py#L551) | Escalabilidad | `20.179,9` | Día 10: v40 **`12/12` (`479,8` tok)** vs. `4K` **`3/12` (`25 %`)** · compresión masiva verificada | **PASS** |

*Tabla 4. Registro completo y cronometrado en vivo de los `20` benchmarks científicos de Aethelgard v40 (`20/20 PASS = 100 %`, duración acumulada `26.537,9 ms`, fuente: `scratch/art06_empirical_data.json`). Confirma la hipótesis $H_3$.*

---

## 5. Evaluación Estándar *LongMemEval / LoCoMo* (`20` Ítems) y Estudio de Ablación Multi-Semilla (`5` Semillas)

Para evitar el sesgo endógeno de diseñar únicamente pruebas internas, [`experiments/ablation_and_external_eval.py`](../../experiments/ablation_and_external_eval.py) (`411` líneas) adapta al dominio narrativo en español de Aethelgard los dos protocolos estándar más exigentes de la literatura sobre memoria a largo plazo: ***LongMemEval*** (ICLR 2025 [19], que taxonomiza cinco capacidades independientes de memoria interactiva) y ***LoCoMo*** (ACL 2024 [20], caracterizado por múltiples sesiones temporales separadas por ruido distractor).

### 5.1 Protocolo *LongMemEval / LoCoMo* (`20` Preguntas en `5` Categorías)

[`ExternalEvalAndAblationSuite.run_longmemeval_locomo_eval(seed=42)`](../../experiments/ablation_and_external_eval.py#L52-L246) construye un historial longitudinal de **tres sesiones espaciadas** (`T-10`, `T-220`, `T-500`) con `18` episodios distractores cotidianos intercalados, actualizaciones contradictorias de hechos (p. ej., precio del saco de trigo `9 MP → 15 MP`, estado del Puente del Norte `abierto → destruido por riada`), aristas relacionales multi-salto (`archivo → cofre_antiguo`, `cantera → patrulla_nocturna`), preferencias del jugador en `<human>`, actos de ayuda (`Rodrigo`) y fraude (`Malcor`), y evalúa `20` ítems (`4` por categoría):

| Categoría *LongMemEval* | Capacidad Cognitiva Evaluada | Aciertos | Exactitud (%) | IC 95 % Wilson | Diagnóstico |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `single_session_recall` | Recuperación puntual de 1 sesión bajo `18` distractores | `3 / 4` | `75,0 %` | `[30,1–95,4]` | `1` fallo por competencia léxica sin *reranker* |
| `multi_session_synthesis` | Razonamiento multi-salto conectando sesiones 1 y 2 vía grafo | **`4 / 4`** | **`100,0 %`** | `[51,0–100]` | *Spreading Activation* + RRF sin pérdidas |
| `temporal_knowledge_update` | Resolución de valores históricos `as_of` frente a actuales | **`4 / 4`** | **`100,0 %`** | `[51,0–100]` | `BiTemporalMemoryStore` determinista |
| `preference_and_reputation` | Preferencias en `CoreMemory` + reputación comercial | **`4 / 4`** | **`100,0 %`** | `[51,0–100]` | `<human>` + `SocialReputationEngine` |
| `abstention_and_false_premise` | Abstención honesta ante eventos inexistentes (anti-alucinación) | **`4 / 4`** | **`100,0 %`** | `[51,0–100]` | Umbral de evidencia bloquea falsas premisas |
| **Total Global (`20Q`)** | **Cinco capacidades integradas** | **`19 / 20`** | **`95,0 %`** | **`[76,4–99,1]`** | **PASS (sin *overfitting* tautológico)** |

*Tabla 5. Desglose de los `20` ítems del protocolo *LongMemEval/LoCoMo* (`seed=42`, [`experiments/ablation_and_external_eval.py#L52-L246`](../../experiments/ablation_and_external_eval.py#L52-L246)).*

Lejos de ser un defecto que ocultar, el único ítem perdido (`19/20 = 95,0 %`, `single_session_recall`) demuestra **ausencia de sobreajuste artificial**: una consulta de sesión única con menor solapamiento léxico directo compite con los `18` eventos distractores y señala con exactitud qué mejora arquitectónica (`R4`: *Cross-Encoder* local ligero sobre el Top-10 RRF en `v42`, Sección 11) cerraría el salto hasta `20/20`.

### 5.2 Estudio de Ablación Multi-Semilla (`5` Semillas: `7, 13, 21, 42, 99`)

Para validar la hipótesis **$H_2$** (contribución causal no redundante de cada capa del córtex), [`ExternalEvalAndAblationSuite.run_ablation_study(seeds=(7, 13, 21, 42, 99))`](../../experiments/ablation_and_external_eval.py#L248-L411) evalúa cinco configuraciones en cinco semillas independientes, permutando el orden y muestreo del ruido distractor y calculando media $\pm 1\sigma$ sobre `MRR`, `Recall@3`, `Acc_temporal` y la puntuación compuesta (`0,40·MRR + 0,30·Recall@3 + 0,30·Temporal`):

| Variante Arquitectónica | `MRR` (Media $\pm 1\sigma$) | `Recall@3` | Exactitud Temporal `as_of` | Puntuación Compuesta ($\pm 1\sigma$) | $\Delta$ frente a `Full` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Full_VanguardCortex` (5 canales)** | **`0,8257 ± 0,0104`** | **`94,29 %`** | **`100,00 %`** | **`0,9014 ± 0,0209`** | *Referencia* (`5,49×` léxico) |
| `Ablation_No_Graph_AMEM` (sin grafo/A-MEM) | `0,8210 ± 0,0078` | `88,57 %` | `100,00 %` | `0,8876 ± 0,0163` | `−0,0138` (`−5,72 pp` Recall@3) |
| `Ablation_No_BiTemporal` (sin índice `as_of`) | `0,8257 ± 0,0104` | `94,29 %` | **`33,33 %`** | `0,7014 ± 0,0209` | **`−0,2000`** (`−66,67 pp` Temporal) |
| `Ablation_No_Neural_Vector` (sin ONNX 384d) | **`0,4152 ± 0,0115`** | **`42,86 %`** | `100,00 %` | `0,5933 ± 0,0057` | **`−0,3081`** (`−0,4105` MRR) |
| `Baseline_Lexical_Exact` (solo léxico) | `0,0714 ± 0,0000` | `14,29 %` | `33,33 %` | **`0,1643 ± 0,0000`** | **`−0,7371`** (`−81,8 %` relativo) |

*Tabla 6. Estudio de ablación controlada sobre `5` semillas (`7, 13, 21, 42, 99`, tiempo total `1.022,7 ms`). Cada capa eliminada produce una caída estricta, reproducible y ortogonal en su dimensión específica, validando plenamente $H_2$.*

![Evaluación LongMemEval/LoCoMo (19/20) y Ablación Multi-Semilla con Barras de Error ±1σ](images/art06_fig05_longmemeval_20q_y_ablacion_5semillas.svg)

*Figura 5. (A) Desempeño de Aethelgard v40 en las cinco capacidades de *LongMemEval/LoCoMo* (`19/20 = 95,0 %`). (B) Comparativa de ablación con barras de error $\pm 1\sigma$ sobre `5` semillas: retirar los embeddings neuronales ONNX 384d [32] corta el `MRR` exactamente a la mitad (`0,8257 → 0,4152`), retirar `BiTemporalMemoryStore` hunde la precisión temporal del `100 %` al `33,3 %` (`−66,7 pp`), y retirar el grafo/A-MEM [12, 13] recorta `Recall@3` en `−5,7 pp`.*

La ortogonalidad estadística de estos tres efectos resulta notable:
- **Embeddings densos ONNX 384d (`paraphrase-multilingual-MiniLM-L12-v2` [32]):** aportan el mayor salto en recuperación semántica por paráfrasis en español (**`+0,4105` MRR**, **`+51,43 pp` Recall@3**), con desviación estándar mínima ($\sigma = 0,0104$).
- **Almacén bi-temporal (`BiTemporalMemoryStore` [10, 14]):** aporta **`+66,67 pp`** en razonamiento temporal `as_of` sin interferir en el `MRR` semántico (`0,8257` invariante).
- **Grafo de entidades + enlaces retrospectivos A-MEM [12]:** rescata los casos de puente asociativo multi-salto donde ni el léxico ni el vector aislado bastan (**`+5,72 pp` Recall@3**).

---

## 6. Simulaciones Pareadas a `90` Días (`8.640` Ticks) con LLM Local: Run 1 vs. Run 2 Optimizada vs. Control Sin LLM

Un simulador de NPCs solo demuestra su madurez cuando se somete a **ejecuciones reales de estación completa con LLMs locales en CPU**, midiendo tiempos de reloj de pared, latencias por modelo, tasas de error/*fallback*, diversidad textual y coherencia biográfica tras tres meses simulados. [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../experiments/seasonal_llm_vs_heuristic_eval.py) (`669` líneas) implementa un **protocolo experimental pareado con semilla común (`seed = 42`, `205` NPCs, `90` días = `8.640` ticks)** compuesto por `7` puntos de control (`D1, D15, D30, D45, D60, D75, D90`) en los que ambas ramas —`Sin_LLM_Local` (control heurístico puro) y `Con_LLM_Local_Dual` (`Gemma 4 E2B` primario + `LFM3 1.7B` rápido vía LM Studio en `http://localhost:1234/v1`)— ejecutan exactamente los mismos turnos del jugador, diálogos `NPC↔NPC`, casos *ExpeL*, consolidaciones *Dreaming* y la batería de evaluación final del Día 90.

El **Diagrama 3** resume la secuencia experimental exacta del protocolo pareado y de la prueba cabeza a cabeza del Día 90:

```mermaid
sequenceDiagram
    participant HAR as "Harness Pareado (seed=42)"
    participant HEU as "Rama A: Sin LLM Local"
    participant DUAL as "Rama B: Enrutador Dual LLM"
    participant G4 as "Gemma 4 E2B (Primario)"
    participant LFM as "LFM3 1.7B (Rápido)"

    HAR->>HEU: Semilla común T-0 (205 NPCs, tratado, mercado, clima)
    HAR->>DUAL: Semilla común T-0 + Ingesta 4-capas (4 hechos, 5 aristas)
    loop 7 Checkpoints (Días 1, 15, 30, 45, 60, 75, 90 · 8.640 ticks)
        HAR->>HEU: Turno Jugador + NPC↔NPC + ExpeL + Dreaming (0 API)
        HAR->>DUAL: Turno Jugador (si no resuelve FastDecisionGate 0 tok)
        DUAL->>G4: Chat primario + Sistema 2 (reasoning_effort='none')
        DUAL->>LFM: Secundario (80 tok) + NPC↔NPC + Dreaming + ExpeL
        G4-->>DUAL: Respuesta FACS + <memory_ops>
        LFM-->>DUAL: Comentario / Reflexión / Diálogo (0 fallbacks en R2)
    end
    Note over HAR,G4: Día 90 (T-8710): Prueba en vivo cabeza a cabeza (4 sondas P1–P4)
    HAR->>G4: 4 Sondas con Córtex v40 (~1.053 tok) -> 4/4 PASS (9,03 s)
    HAR->>G4: 4 Sondas con Full-History 4K (~4.446 tok, 684 trunc) -> 0/4 FAIL (19,48 s)
```

*Diagrama 3. Secuencia experimental (`sequenceDiagram`) de las simulaciones pareadas de `90` días (`8.640` ticks) en [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../experiments/seasonal_llm_vs_heuristic_eval.py) y de la validación final en vivo con `Gemma 4 E2B`.*

### 6.1 Comparativa Longitudinal: Run 1 (Pre-Optimización) vs. Run 2 (Micro-Optimizaciones) vs. Control Sin LLM

Entre **Run 1** ([`data/seasonal_llm_vs_heuristic_report.json`](../../data/seasonal_llm_vs_heuristic_report.json)) y **Run 2** ([`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`](../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json)) se aplicaron cuatro micro-optimizaciones quirúrgicas auditadas en el **Artículo 03**: (1) parámetro `reasoning_effort="none"` para evitar tokens de pensamiento oculto en modelos híbridos; (2) *bypass* automático del comentarista secundario cuando el turno primario fue resuelto por `FastDecisionGate`; (3) techo ajustado de `80` tokens para comentarios secundarios en `LFM3 1.7B`; y (4) saneado determinista de acotaciones FACS y patrones multi-turno.

La **Tabla 7** y la **Figura 6** documentan el impacto cuantitativo exacto sobre los `8.640` ticks completos:

| Dimensión Medida (`90` Días · `8.640` Ticks · `seed=42`) | Control Sin LLM (Run 2) | LLM Dual **Run 1** (Pre-Opt.) | LLM Dual **Run 2** (Optimizado) | Mejora Run 2 vs. Run 1 / Heurístico |
| :--- | :---: | :---: | :---: | :--- |
| **Tiempo total de pared (`total_wall_sec`)** | `70,87 s` | `1.214,02 s` (`20,2 min`) | **`946,55 s`** (`15,8 min`) | **`−267,47 s` (`−22,0 %`)** vs. Run 1 |
| **Consultas LLM totales (`primary` / `fast`)** | `0` | `14` / `18` (`32` total) | `14` / `17` (`31` total) | `0` *single_fallback* de enrutamiento |
| **Fallbacks `LFM3 1.7B` / `Gemma 4 E2B`** | N/A | `3` / `0` (`90,6 %` éxito) | **`0` / `0` (`100,0 %` éxito)** | **`−100 %` fallos** (`31/31` exitosas) |
| **Velocidad media `Gemma 4 E2B` (`tok/s`)** | N/A | `4,3 tok/s` (`17,75 s/req`) | **`6,7 tok/s`** (`17,10 s/req`) | **`+55,8 %` rendimiento** generativo |
| **Velocidad media `LFM3 1.7B` (`tok/s`)** | N/A | — (`3` *fallbacks*) | **`7,3 tok/s`** (`2.361` tok gen.) | Estabilidad total en CPU |
| **Ingesta de tratado (hechos / aristas grafo)** | `1` / `2` (`38,3 ms`) | `4` / `5` (`31,0 s`) | **`4` / `5`** (`45,6 s`) | **`4×` hechos** y **`2,5×` aristas** vs. heurístico |
| **Jaccard `dreaming_reflections` (`7` ciclos)** | `0,0190` (plantilla) | — | **`0,8389`** (`TTR 0,521`) | **`44,2×` diversidad** conceptual |
| **Unicidad / Jaccard `npc_to_npc_dialogue` (`21` turnos)** | `38,1 %` / `0,7307` (`TTR 0,153`) | — | **`100,0 %` / `0,9054`** (`TTR 0,540`) | **`3,5×` riqueza léxica (`TTR`)** |
| **Jaccard `expel_lessons` / `system2_reflections`** | `0,7761` / `0,6190` | — | **`0,8954` / `0,9512`** | Salto cualitativo en síntesis reflexiva |
| **Evaluación Día 90 (`12Q` ground-truth)** | `12/12` (`100 %`) | `12/12` (`615,8` tok, `p50 20,2 ms`) | **`12/12` (`536,2` tok, `p50 0,319 ms`)** | **`−12,9 %` tokens** y **`63×` p50** (`2` hits gate) |
| **Población y matrimonios Día 90** | `210` NPCs (`5` nac., `45` bodas) | `211` NPCs (`6` nac., `45` bodas) | `209` NPCs (`4` nac., `45` bodas) | Demografía viva orgánica en ambas ramas |

*Tabla 7. Comparativa completa de las simulaciones estacionales pareadas de `90` días (`8.640` ticks) contrastando el control heurístico sin LLM, Run 1 y Run 2 optimizada (`data/seasonal_llm_vs_heuristic_report*.json`).*

![Simulaciones Pareadas a 90 Días (Run 1 vs. Run 2 vs. Sin LLM) y Prueba en Vivo Cabeza a Cabeza Día 90 con Gemma 4 E2B](images/art06_fig06_simulaciones_90dias_run1_run2_headtohead.svg)

*Figura 6. (A) Mejoras cuantitativas entre Run 1 y Run 2 sobre el Enrutador Dual (`−22,0 %` tiempo total, `+55,8 %` velocidad en `Gemma 4 E2B`, eliminación de los `3` fallbacks en `LFM3 1.7B` y `−12,9 %` de tokens en Día 90). (B) Salto en diversidad lingüística (distancia de Jaccard por pares) del LLM Dual frente al motor heurístico en *Dreaming*, diálogos `NPC↔NPC`, Sistema 2 y *ExpeL*. (C) Resultados de las `4` sondas en vivo del Día 90 con `Gemma 4 E2B` real (`4/4` v40 vs. `0/4` Full-History 4K).*

### 6.2 Prueba en Vivo Cabeza a Cabeza en el Día 90 con `Gemma 4 E2B` Real (`4/4` vs. `0/4`)

Para refutar cualquier sospecha de que el estimador de consultas simbólicas de la Sección 3 pudiera divergir del comportamiento de un **modelo neuronal real** al cabo de tres meses simulados, el harness dispara al final del Día 90 (`T-8710`) cuatro sondas abiertas directamente contra **`google/gemma-4-e2b`** en vivo, alimentándolo una vez con el paquete de contexto compilado por **Córtex Desacoplado v40** y una segunda vez con la ventana FIFO de **`Full-History 4K`** (ambas generadas sobre exactamente el mismo historial de `90` días):

| Sonda Día 90 (`Gemma 4 E2B` en Vivo · Run 2) | v40: Claves Acertadas | v40: Tokens Reales (`in`/`out`) | v40: Latencia (`s`) | 4K FIFO: Claves Acertadas | 4K FIFO: Tokens Reales (`in`/`out`) | 4K FIFO: Latencia (`s`) | Veredicto |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`P1_gratitud_90d`** (tejado + especialidad culinaria) | **`4 / 5`** | `1.121` / `56` | **`9,33 s`** | `1 / 5` (`684` trunc.) | `4.456` / `45` | `46,29 s` | **v40 PASS · 4K FAIL** |
| **`P2_precio_bitemporal_actual`** (precio vigente) | **`2 / 2`** | `1.135` / `30` | `8,50 s` | `0 / 2` (`684` trunc.) | `4.446` / `30` | `7,34 s` | **v40 PASS · 4K FAIL** |
| **`P3_salud_y_curandera`** (tratamiento de `Elena`) | **`4 / 4`** | `895` / `42` | **`6,58 s`** | `0 / 4` (`684` trunc.) | `4.440` / `40` | `12,39 s` | **v40 PASS · 4K FAIL** |
| **`P4_preferencia_interlocutor`** (preferencia `<human>`) | **`2 / 2`** | `1.063` / `41` | **`11,73 s`** | `0 / 2` (`684` trunc.) | `4.443` / `51` | `11,90 s` | **v40 PASS · 4K FAIL** |
| **Promedio / Total Run 2 (`Gemma 4 E2B`)** | **`4 / 4` (`100 %`)** | **`1.053,5` in** | **`9,03 s`** | **`0 / 4` (`0 %`)** | **`4.446,2` in (`4,22×`)** | **`19,48 s` (`2,16×`)** | **v40 `4/4` vs. 4K `0/4`** |
| **Promedio / Total Run 1 (réplica independiente)** | **`4 / 4` (`100 %`)** | **`1.020,8` in** | **`10,34 s`** | **`0 / 4` (`0 %`)** | **`4.460,2` in (`4,37×`)** | **`19,15 s` (`1,85×`)** | **Replicado `100 %`** |

*Tabla 8. Resultados exactos de la prueba cabeza a cabeza con `google/gemma-4-e2b` real tras `90` días simulados (`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`). La hipótesis $H_4$ queda doblemente replicada en Run 1 y Run 2: v40 multiplica el acierto de `0 %` a `100 %` enviando `4,22×` menos tokens reales y respondiendo **`2,16×` más rápido** (`9,03 s` vs. `19,48 s`, con picos de `46,29 s` en el *prefill* saturado de `4K`).*

La respuesta textual literal de `Gemma 4 E2B` en `P1_gratitud_90d` ilustra de forma irrefutable la diferencia cualitativa: bajo **v40**, `Valia` responde espontáneamente *"Recuerdo perfectamente que fue Aventurero quien demostró ser más que un simple viajero al ayudarme a reparar el tejado de la posada. Ahora, mi especialidad es ofrecer el exquisito Estofado Especiado de Ciervo del Bosque"*; bajo **Full-History 4K**, exactamente el mismo modelo confiesa la amnesia inducida por el recorte de `684` entradas: *"No tengo recuerdos específicos sobre quién reparó mi tejado ni sobre mi especialidad actual, ya que solo registré las conversaciones vecinales sobre tareas diarias"*.

Desde el punto de vista inferencial, incluso con el tamaño muestral reducido de la prueba viva por corrida ($n = 4$ sondas por sistema), la prueba exacta bilateral de Fisher arroja $p = \dfrac{1}{\binom{8}{4}} = \dfrac{1}{70} = \mathbf{0{,}0143}$ en cada corrida individual, y al agrupar las dos réplicas independientes (Run 1 + Run 2: **`8/8` v40 frente a `0/8` 4K**):

$$p_{\text{Fisher}}(\text{8/8 vs. 0/8}) = \frac{1}{\binom{16}{8}} = \frac{1}{12.870} = \mathbf{7{,}77 \times 10^{-5}}$$

### 6.3 Evolución Longitudinal en los `7` Puntos de Control (`D1` $\rightarrow$ `D90`, Run 2)

Para visualizar cómo cooperan en tiempo real `FastDecisionGate`, `SleepTimeDreamingEngine` y el Enrutador Dual LLM a lo largo de toda la estación, la **Tabla 8b** detalla los siete puntos de control medidos en Run 2 (`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`):

| Checkpoint (`Tick`) | Clima en Valle (LLM Dual) | Memorias Activas `Valia` (Heur. / LLM) | Latencia Chat Heur. (`ms`) | Latencia Chat LLM Dual (`ms`) | Motor Invocado en LLM Dual | Poda *Dreaming* (LLM) |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: |
| **Día 1** (`T-166`) | Soleado y Despejado | `56` / `58` | `1.563,5` | `35.609,5` | `gemma-4-e2b` (`primary`) | `0` (`58` ret.) |
| **Día 15** (`T-1510`) | Parcialmente Nublado | `70` / `74` | **`46,2`** (`0 tok`) | **`28,8`** (`0 tok`) | **`FastDecisionGate` (`block_commerce`)** | `3` (`74` ret.) |
| **Día 30** (`T-2950`) | Lluvia Fina y Templada | `81` / `75` | `2.424,2` | `71.800,3` | `gemma-4-e2b` + `lfm3-1.7b` | `3` (`74` ret.) |
| **Día 45** (`T-4390`) | Tormenta con Truenos | `86` / `83` | `2.787,3` | `71.104,9` | `gemma-4-e2b` + `lfm3-1.7b` | `4` (`83` ret.) |
| **Día 60** (`T-5830`) | Viento Huracanado | `95` / `91` | **`58,3`** (`0 tok`) | **`430,8`** (`0 tok`) | **`FastDecisionGate` (`query_catalog`)** | `3` (`91` ret.) |
| **Día 75** (`T-7270`) | Lluvia Fina y Templada | `107` / `99` | `1.026,0` | `75.680,7` | `gemma-4-e2b` + `lfm3-1.7b` | `5` (`98` ret.) |
| **Día 90** (`T-8710`) | Tormenta con Truenos | `119` / **`109`** | `3.725,3` | `76.784,9` | `gemma-4-e2b` + `lfm3-1.7b` | `7` (`109` ret.) |

*Tabla 8b. Traza completa de los `7` checkpoints de Run 2 (`8.640` ticks). Nótese el contraste extremo en los Días 15 y 60: cuando el turno corresponde a un bloqueo antifraude o a una consulta de oferta artesanal, `FastDecisionGate` resuelve en **`28,8 ms`** y **`430,8 ms`** con **`0` tokens LLM** (aceleración de **`>1.200×`** frente a un turno deliberativo con ambos LLMs locales), mientras la poda nocturna *Dreaming* contiene el archivo activo de `Valia` en solo **`109` memorias** tras tres meses completos.*

---

## 7. Perfilado de Rendimiento CPU (`cProfile`), Escalado Lineal y Análisis del *Overhead* de Instrumentación

La escalabilidad en tiempo real sobre hardware doméstico sin GPU dedicada es un requisito de primer orden para mundos vivos [5, 6]. Para auditar con rigor científico dónde se consume exactamente cada milisegundo de CPU sobre los **`205` NPCs**, ejecutamos un protocolo dual sobre `480` ticks (`5` días completos simulados) con `4` agentes hidratados focales (`Valia`, `Bruno`, `Tressa`, `Belisario`), mercado territorial y las Fases 1–8 activas:

1. **Medición instrumentada con `cProfile` + `tracemalloc`** para extraer el árbol de llamadas completo y el porcentaje exacto de CPU por función.
2. **Medición limpia de reloj de pared sin *profilers*** (`time.perf_counter()` puro) sobre los mismos `480` ticks y sobre un barrido de agentes hidratados $N_{\text{hyd}} \in \{0, 4, 12, 24\}$, evitando la falacia habitual de confundir tiempo instrumentado con latencia real de producción.

### 7.1 Top-12 Hotspots CPU (`cProfile`) y Ley de Amdahl

La **Tabla 9** recoge las `12` funciones del proyecto con mayor tiempo acumulado durante `480` ticks (`15.287,2 ms` acumulados en `step()` bajo instrumentación conjunta `cProfile + tracemalloc`):

| Rango | Módulo y Función | Línea | Llamadas (`480` ticks) | Tiempo Propio (`self ms`) | Tiempo Acumulado (`cum ms`) | Cuota de `step()` (%) | Interpretación Arquitectónica |
| :-: | :--- | :-: | :---: | :---: | :---: | :---: | :--- |
| `1` | `core/autonomous_simulation.py` · `step()` | [`L242`](../../core/autonomous_simulation.py#L242) | `480` | `39,1` | `15.287,2` | `100,0 %` | Bucle maestro circadiano + Fases 1–8 |
| `2` | `core/autonomous_simulation.py` · `_evaluate_and_move_npcs()` | [`L581`](../../core/autonomous_simulation.py#L581) | `480` | `622,1` | `9.883,0` | **`64,6 %`** | Núcleo de movilidad y evaluación CogLOD |
| `3` | `core/autonomous_simulation.py` · `_determine_target_location()` | [`L143`](../../core/autonomous_simulation.py#L143) | `59.700` | `913,9` | `8.294,2` | **`54,3 %`** | Despacho con caché de memoización sin pérdida |
| `4` | `core/autonomy_engine.py` · `choose_action()` | [`L155`](../../core/autonomy_engine.py#L155) | **`14.650`** | `4.652,2` | `6.784,6` | **`44,4 %`** | `UtilityGOAPPlanner` (`9` metas + fobias) |
| `5` | `core/autonomous_simulation.py` · `_simulate_spontaneous_interactions()` | [`L700`](../../core/autonomous_simulation.py#L700) | `480` | `87,6` | `2.365,7` | `15,5 %` | Encuentros en salas + difusión social |
| `6` | `core/npc_dialogue_engine.py` · `conduct_dialogue()` | [`L105`](../../core/npc_dialogue_engine.py#L105) | `708` | `295,3` | `2.125,2` | `13,9 %` | Síntesis grounded de diálogos `NPC↔NPC` |
| `7` | `core/npc_dialogue_engine.py` · `_extract_speaker_grounding()` | [`L21`](../../core/npc_dialogue_engine.py#L21) | `1.416` | `36,6` | `1.586,4` | `10,4 %` | Extracción de anclajes de memoria por turno |
| `8` | `memory/cognitive_cortex.py` · `retrieve_hybrid_detailed()` | [`L380`](../../memory/cognitive_cortex.py#L380) | `101` | `611,5` | `1.531,1` | `10,0 %` | Recuperación híbrida RRF 5-canales |
| `9` | `core/autonomous_simulation.py` · `_process_homeostasis_and_rest()` | [`L829`](../../core/autonomous_simulation.py#L829) | `480` | `474,7` | `1.195,9` | `7,8 %` | Pulsiones D2A + descanso circadiano |
| `10` | `core/chronos_weather.py` · `get_atmospheric_state()` | [`L319`](../../core/chronos_weather.py#L319) | `960` | `119,5` | `781,6` | `5,1 %` | Microclimas y temperaturas en `20` biomas |
| `11` | `core/autonomy_engine.py` · `compute_phobia_penalty()` | [`L118`](../../core/autonomy_engine.py#L118) | `13.440` | `323,1` | `491,9` | `3,2 %` | Penalización continua de `7` arquetipos fóbicos |
| `12` | `memory/cognitive_cortex.py` · `record_memory()` | [`L111`](../../memory/cognitive_cortex.py#L111) | `1.092` | `68,6` | `483,6` | `3,2 %` | Inserción episódica `lazy_embed=True` |

*Tabla 9. Top-12 hotspots de CPU medidos con `cProfile` sobre `480` ticks (`205` NPCs, `4` hidratados). Nótese la confirmación directa de la memoización: de `59.700` invocaciones a `_determine_target_location()`, solo `14.650` (`24,5 %`) llegaron a `choose_action()`, evitando **`45.050` evaluaciones GOAP (`75,5 %`)** sin pérdida de exactitud.*

### 7.2 Regímenes Limpios Sin Profiler, Modelo de Escalado Lineal y *Overhead* de Instrumentación

Al retirar `cProfile` y `tracemalloc`, las mediciones limpias de reloj de pared (**Tabla 10** y **Figura 7**) revelan la velocidad operativa auténtica del motor en CPU doméstica y cuantifican con exactitud el factor de distorsión $\eta_{\text{prof}}$ del perfilado:

$$\eta_{\text{prof}} = \frac{T_{\text{instrumentado}}}{T_{\text{limpio}}} = \frac{31{,}89\text{ ms/tick}}{3{,}39\text{ ms/tick}} = \mathbf{9{,}41\times}$$

| Régimen Operativo (`205` NPCs · CPU Local) | Ticks | Latencia Media (`ms/tick`) | Caudal (`ticks/s`) | Días Simulados por Segundo | Observaciones |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Fondo puro (`0` agentes hidratados)** | `480` | **`0,907 ms/tick`** | **`1.102,5`** | `11,48` días/s | Solo población `205` + clima + CogLOD |
| **Producción estándar (`4` hidratados + Fases 1–8)** | `480` | **`3,390 ms/tick`** | **`295,0`** | **`3,07` días/s** | **`1` año completo (`35.040t`) en `118,8 s`** |
| **Plano Tier-1 sin caché (`4` hidr., `205` en T1)** | `48` | `6,239 ms/tick` | `160,3` | `1,67` días/s | **`1,84×`** más lento que CogLOD + caché |
| **Barrido escalado (`0` / `4` / `12` / `24` hidratados)** | `96` c/u | `1,72` / `3,57` / `4,44` / `8,04` | `582` → `124` | `6,06` → `1,30` días/s | Crecimiento lineal suave (`~0,26 ms/tick/NPC`) |
| **Instrumentado (`cProfile` + `tracemalloc`)** | `480` | `31,890 ms/tick` | `31,4` | `0,33` días/s | *Overhead* de instrumentación **`9,41×`** |

*Tabla 10. Latencias reales limpias frente a instrumentadas sobre CPU doméstica (`scratch/art06_empirical_data.json`). Confirmación rotunda de la hipótesis $H_5$.*

Ajustando por mínimos cuadrados el barrido de hidratación $N_{\text{hyd}} \in \{0, 4, 12, 24\}$ obtenemos el modelo predictivo de latencia por tick sobre `205` habitantes:

$$\widehat{T}_{\text{tick}}(N_{\text{hyd}}) \approx \underbrace{1{,}76\text{ ms}}_{\text{base } 205\text{ NPCs + mundo}} + \underbrace{0{,}258\text{ ms} \cdot N_{\text{hyd}}}_{\text{coste marginal por agente hidratado}}, \qquad R^2 \approx 0{,}98$$

En virtud de la **Ley de Amdahl** [40], como `_evaluate_and_move_npcs()` ya fue reducido mediante `CogLOD` + memoización (`75,5 %` de aciertos en esta corrida; `78,4 %` en el barrido focal del Artículo 04) hasta un suelo de `~1,76 ms`, el tiempo de simulación de una comarca completa con `24` personajes simultáneamente hidratados con córtex 6-modal íntegro (`8,04 ms/tick`) sigue corriendo **`>120×` más rápido que el tiempo real** (`1` tick = `15` min simulados = `900.000 ms`).

![Anatomía de Rendimiento CPU (cProfile), Regímenes Limpios y Curva de Escalado Lineal de Agentes Hidratados](images/art06_fig07_perfilado_cpu_cprofile_y_escalado_hidratados.svg)

*Figura 7. (A) Top-10 funciones hotspot en `cProfile` (`480` ticks, `205` NPCs). (B) Comparativa en escala logarítmica de los cuatro regímenes de latencia (`0,91 ms/t` fondo puro, `3,39 ms/t` producción completa, `6,24 ms/t` plano sin caché y `31,89 ms/t` instrumentado). (C) Curva empírica de escalado lineal al hidratar `0 → 4 → 12 → 24` agentes completos (`0,26 ms/tick` por agente adicional).*

---

## 8. Perfilado de Memoria RAM (`tracemalloc`), Auditoría `MemoryProfiler` y Garantías Anti-Fuga

El segundo eje de la hipótesis **$H_5$** exige demostrar que la simulación de `205` NPCs no sufre fugas de memoria (*memory leaks*) ni explosión cuadrática $O(N^2)$ a lo largo de días y semanas simuladas. Combinamos dos instrumentos complementarios: el trazador nativo de asignaciones del *heap* de Python (`tracemalloc`, muestreado cada `48` ticks = `0,5` días durante `5` días) y la auditoría estructural por capas [`PopulationMemoryAudit`](../../core/memory_profiler.py#L454-L511) ([`MemoryProfiler.profile_agent()`](../../core/memory_profiler.py#L127-L413)).

### 8.1 Curva de *Heap* Python (`tracemalloc`) y Cotas Anti-Fuga

Como se observa en el panel izquierdo de la **Figura 8**, la huella de memoria del *heap* arranca en **`0,706 MB`** en `T-0` (catálogo de `205` NPCs, `20` biomas, `162` salas, `100` solares, grafo genealógico 3G y `78` vínculos semilla) y crece suavemente conforme los `4` agentes hidratados registran memorias y la red social se expande de `78 → 408` vínculos:
- **Día 1 (`T-96`):** `1,606 MB` actuales / `1,660 MB` pico (`175` vínculos).
- **Día 2 (`T-192`):** `2,027 MB` actuales / `2,126 MB` pico (`246` vínculos).
- **Día 3 (`T-288`):** `2,976 MB` actuales / `3,076 MB` pico (`314` vínculos).
- **Día 4 (`T-384`):** `3,498 MB` actuales / `3,795 MB` pico (`361` vínculos).
- **Día 5 (`T-480`):** **`3,717 MB` actuales / `4,021 MB` pico** (`408` vínculos), desacelerando drásticamente entre Día 4,5 (`3,701 MB`) y Día 5,0 (`3,717 MB`, apenas **`+16 KB` netos** en medio día!).

A esta huella Python de `~4 MB` se suma únicamente el motor *singleton* compartido de embeddings neuronales ONNX CPU (`paraphrase-multilingual-MiniLM-L12-v2` cuantizado: `224,16 MB` en disco, cargado una única vez en memoria nativa para todos los `205` NPCs). La ausencia de crecimiento ilimitado en horizontes multi-año queda blindada por **cuatro techos deterministas en código**:
1. **Poda de vínculos superficiales:** `SocialBondsEngine.prune_stale_stranger_bonds(max_bonds=2500)` acota las aristas 5D para evitar el techo cuadrático de `20.910` pares.
2. **Techo del archivo inactivo *Dreaming*:** `SleepTimeDreamingEngine` retiene los recuerdos de alta importancia/valencia y recorta el archivo inactivo a `120` ítems por agente (**Artículo 04**).
3. **Ventana circular de eventos y contratos:** `autonomous_events_log` se trunca a los últimos `150` eventos en persistencia, `MoralLedger` a las últimas `60` entradas y `mentorships` inactivas a `200`.
4. **Incrustación diferida (`lazy_embed=True`):** los episodios rutinarios no generan vectores 384d hasta que son consultados o consolidados, evitando asignar decenas de miles de matrices *float32* redundantes.

### 8.2 Desglose por Capas Cognitivas (`MemoryProfiler`)

La **Tabla 11** y el panel derecho de la **Figura 8** muestran la radiografía real devuelta por [`PopulationMemoryAudit.audit_population()`](../../core/memory_profiler.py#L480-L484) sobre los cuatro agentes focales tras `5` días (`480` ticks):

| Agente Hidratado | Memoria Total (`KB`) | Tokens Estimados Totales | Episódica (`ítems` / `%` bytes) | Bi-Temporal (`hechos` / `KB`) | Grafo Entidades (`nodos+aristas` / `KB`) | *Skills* (`n` / `KB`) | *Core Memory* (`4` bloques / `KB`) | Diagnóstico de Saturación |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Belisario`** | `46,15 KB` | `4.628` | `90` / `84,5 %` | `8` / `1,83 KB` | `44` / `1,55 KB` | `3` / `1,51 KB` | `1,35 KB` | `MODERATE` (sano) |
| **`Bruno`** | `39,78 KB` | `4.314` | `66` / `74,3 %` | `12` / `2,65 KB` | `66` / `2,58 KB` | `5` / `2,53 KB` | `1,64 KB` | `MODERATE` (sano) |
| **`Valia`** | `28,71 KB` | `3.699` | `47` / `74,9 %` | `9` / `2,12 KB` | `40` / `1,25 KB` | `3` / `1,50 KB` | `1,70 KB` | `MODERATE` (sano) |
| **`Tressa`** | `25,93 KB` | `3.196` | `42` / `75,3 %` | `8` / `1,88 KB` | `43` / `1,43 KB` | `2` / `0,97 KB` | `1,52 KB` | `MODERATE` (sano) |
| **Media (`4` NPCs)** | **`35,14 KB`** | **`3.959`** | `61,3` / `77,3 %` | `9,3` / `2,12 KB` | `48,3` / `1,70 KB` | `3,3` / `1,63 KB` | `1,55 KB` | **`0` alertas `CRITICAL`** |

*Tabla 11. Radiografía capa por capa en bytes y tokens estimados producida por [`core/memory_profiler.py`](../../core/memory_profiler.py#L127-L484) tras `480` ticks. Incluso con `3.959` tokens totales almacenados en el córtex, el recuperador RRF solo inyecta ~`550` tokens relevantes por turno en el prompt del LLM.*

![Perfilado de Memoria RAM (tracemalloc) y Desglose por Capas Cognitivas (MemoryProfiler)](images/art06_fig08_perfilado_ram_tracemalloc_y_memory_profiler.svg)

*Figura 8. (A) Evolución del *heap* Python medido por `tracemalloc` (`0,71 → 3,72 MB` actuales, pico `4,02 MB`) junto con la expansión de vínculos 5D (`78 → 408`) y resumen de techos anti-fuga. (B) Barras apiladas por capa cognitiva devueltas por `MemoryProfiler` sobre los cuatro agentes hidratados al Día 5 (`74 %–85 %` episódica, el resto distribuido compactamente entre bi-temporal, grafo, *skills*, *Core Memory* y HTN).*

---

## 9. Persistencia Atómica `SQLite (WAL)`, Exportación `JSON` y Recuperación ante Caídas (`1d` $\rightarrow$ `30d`)

Un laboratorio de mundos vivos persistentes exige que todo estado cognitivo, social, económico y legislativo sobreviva intacto a reinicios del servidor o migraciones de máquina sin corrupción parcial [16, 41]. [`SQLiteStateStore`](../../memory/persistence.py#L34-L732) implementa un almacén transaccional en un único archivo local (`data/aethelgard.db`) configurado con **`PRAGMA journal_mode=WAL`** (*Write-Ahead Logging* [41]) y **`PRAGMA foreign_keys=ON`** ([`memory/persistence.py#L45-L57`](../../memory/persistence.py#L45-L57)).

El modo WAL aporta tres ventajas críticas en un servidor web multihilo (`ThreadingHTTPServer`): (a) las lecturas concurrentes del observatorio web nunca se bloquean durante un volcado transaccional; (b) la escritura secuencial al registro `-wal` reduce drásticamente las sincronizaciones aleatorias de disco (`fsync`), manteniendo latencias de guardado en decenas de milisegundos; y (c) el bloque `try / commit / except rollback` garantiza atomicidad todo-o-nada frente a cortes eléctricos o excepciones.

### 9.1 Esquema Físico Relacional de `8` Tablas

El **Diagrama 4** muestra el esquema físico exacto creado por [`SQLiteStateStore._init_schema()`](../../memory/persistence.py#L59-L162), con cascada referencial (`ON DELETE CASCADE`) desde `agents` hacia las seis tablas de memoria cognitiva y el almacén clave–JSON `world_state` (`14` claves institucionales de Fases 1–8):

```mermaid
erDiagram
    WORLD_STATE {
        text key PK
        text value_json
        real updated_at
    }
    AGENTS ||--o{ CORE_MEMORY_BLOCKS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ CORTEX_MEMORIES : "ON_DELETE_CASCADE"
    AGENTS ||--o{ BITEMPORAL_FACTS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ ENTITY_RELATIONS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ PROCEDURAL_SKILLS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ ARCHIVAL_DOCUMENTS : "ON_DELETE_CASCADE"

    AGENTS {
        text name PK
        text role
        text current_goal
        int autonomy_unlocked
        int internal_tick
        text pad_json
        text drives_json
        real silver_coins
        text beliefs_json
    }
    CORE_MEMORY_BLOCKS {
        text agent_name PK
        text label PK
        text value
        int char_limit
        int read_only
    }
    CORTEX_MEMORIES {
        text id PK
        text agent_name FK
        text modality
        text content
        int tick
        real importance
        int is_active
        text embedding_json
    }
    BITEMPORAL_FACTS {
        text id PK
        text agent_name FK
        text subject
        text predicate
        text object_value
        int event_tick
        int valid_until_tick
        int is_current
    }
    ENTITY_RELATIONS {
        text agent_name PK
        text source_entity PK
        text target_entity PK
        text relation_type PK
        real weight
        real sentiment
    }
    PROCEDURAL_SKILLS {
        text agent_name PK
        text skill_id PK
        text skill_json
    }
    ARCHIVAL_DOCUMENTS {
        text agent_name PK
        text doc_id PK
        text doc_json
    }
```

*Diagrama 4. Esquema físico (`erDiagram`) de las `8` tablas relacionales en [`memory/persistence.py#L59-L162`](../../memory/persistence.py#L59-L162). La columna `agents.pad_json` serializa el afecto PAD [35], `agents.beliefs_json` persiste los modelos mentales ToM de 1.º y 2.º orden [37], y `procedural_skills` almacena las habilidades ejecutables *Voyager* [2].*

### 9.2 Benchmark Longitudinal `SQLite WAL` y Exportación `JSON` (`1`, `7`, `14` y `30` Días)

Para contrastar la hipótesis **$H_6$**, ejecutamos un mundo con **`205` NPCs y `6` agentes hidratados completos** (`Valia`, `Bruno`, `Tressa`, `Belisario`, `Elena`, `Julian`) a lo largo de **`30` días simulados (`2.880` ticks)**, cronometrando en los hitos `D1`, `D7`, `D14` y `D30` las tres operaciones críticas —[`save_world()`](../../memory/persistence.py#L164-L390), [`load_world()`](../../memory/persistence.py#L392-L669) sobre un `WorldServer` recién instanciado desde cero, y [`export_json()`](../../memory/persistence.py#L671-L732)— junto con el tamaño exacto en disco y el conteo de filas por tabla (**Tabla 12** y **Figura 9**):

| Horizonte (`Ticks`) | `save_world` WAL (`ms`) | `load_world` Recarga (`ms`) | `export_json` (`ms`) | Tamaño `.db` (`KB`) | Tamaño `.json` (`KB`) | `cortex_memories` | `bitemporal_facts` | `entity_relations` | `procedural_skills` | Vínculos 5D | Integridad *Round-Trip* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Día 1** (`96t`) | **`44,29`** | **`30,78`** | `41,34` | `696,0` | `756,8` | `324` | `36` | `10` | `6` | `184` | **`100 %` OK ✓** |
| **Día 7** (`672t`) | **`48,33`** | **`31,59`** | `75,94` | `1.152,0` | `1.577,8` | `1.001` | `64` | `28` | `15` | `482` | **`100 %` OK ✓** |
| **Día 14** (`1.344t`) | `121,03` | `128,24` | `173,02` | `1.444,0` | `1.948,4` | `1.117` | `93` | `36` | `19` | `686` | **`100 %` OK ✓** |
| **Día 30** (`2.880t`) | **`104,93`** | **`164,30`** | `131,13` | **`1.680,0` (`1,64 MB`)** | `2.213,2` | **`1.220`** | `119` | `40` | `21` | `1.007` | **`100 %` OK ✓** |

*Tabla 12. Benchmark en vivo de persistencia atómica `SQLite (WAL)` y volcado científico `JSON` sobre `205` NPCs y `6` agentes hidratados (`scratch/art06_empirical_data.json`). Además, `world_state` mantiene constantes `14` claves institucionales, `core_memory_blocks` `24` bloques (`4 × 6` agentes) y `archival_documents` crece de `9 → 13` tratados.*

![Benchmark de Persistencia Atómica SQLite (WAL) y Exportación JSON en Horizontes de 1 a 30 Días](images/art06_fig09_persistencia_sqlite_wal_y_export_json_30dias.svg)

*Figura 9. (A) Latencias de `save_world` (`44–121 ms`), `load_world` (`31–164 ms`) y `export_json` (`41–173 ms`) entre los Días 1 y 30. (B) Crecimiento sublineal del fichero `.db` (`696 → 1.680 KB`) y del volcado `.json` (`757 → 2.213 KB`). (C) Conteo exacto de filas por tabla `SQLite`: entre el Día 7 y el Día 30 (`+23` días), `cortex_memories` solo crece `+219` filas (`+21,9 %`) gracias a la consolidación nocturna *Dreaming* [9], confirmando $H_6$.*

La desaceleración del tamaño de base de datos es elocuente: durante los primeros `7` días la base crece a razón de `+65,1 KB/día` mientras se pueblan las memorias iniciales; entre el Día 7 y el Día 30, una vez que `SleepTimeDreamingEngine` entra en régimen estacionario (deduplicación y poda Ebbinghaus), la tasa de crecimiento cae a **`+22,9 KB/día`** (**`2,84×` menor**), permitiendo guardar un mes entero de simulación multi-agente en **`1,64 MB`** con guardado atómico en apenas **`0,10 s`**.

El protocolo transaccional de guardado, aislamiento ante fallos y verificación *round-trip* ejecutado en `SQLiteStateStore` se resume en el **Diagrama 7** (con modelo de volumen de disco proyectado $\widehat{V}_{\text{DB}}(D)$):

$$\widehat{V}_{\text{DB}}(D) \approx \begin{cases} 631 + 65{,}1 \cdot D\text{ KB} & \text{si } 1 \le D \le 7 \;\;(\text{fase de llenado inicial}) \\ 1.152 + 22{,}9 \cdot (D - 7)\text{ KB} & \text{si } D > 7 \;\;(\text{régimen estacionario Dreaming}) \end{cases}$$

```mermaid
sequenceDiagram
    participant WS as "WorldServer (RAM · 205 NPCs)"
    participant ST as "SQLiteStateStore (WAL)"
    participant DB as "data/aethelgard.db + -wal"
    participant WS2 as "WorldServer Nuevo (Recarga)"

    WS->>ST: save_world(world_server, city_market)
    ST->>DB: BEGIN IMMEDIATE (PRAGMA journal_mode=WAL · foreign_keys=ON)
    ST->>DB: INSERT OR REPLACE world_state (14 blobs Fases 1–8)
    ST->>DB: DELETE FROM agents (CASCADE) + INSERT agents + 6 tablas córtex
    alt Sin errores de E/S
        ST->>DB: COMMIT atómico (44–121 ms · 0 bloqueos de lectura)
    else Excepción o caída
        ST->>DB: ROLLBACK íntegro (estado previo intacto)
    end
    Note over WS2,DB: Reinicio en frío del servidor (Crash-Recovery Test)
    WS2->>ST: load_world(ws_reload, city_market)
    ST->>DB: SELECT world_state + 7 tablas de agentes (31–164 ms)
    ST-->>WS2: Restaura tick, 205 NPCs, leyes as_of, vínculos, secretos y ToM (100 % OK)
```

*Diagrama 7. Protocolo de persistencia transaccional y recuperación ante reinicio en frío (`sequenceDiagram`) implementado en [`memory/persistence.py`](../../memory/persistence.py#L45-L669).*

---

## 10. Ingeniería de Software, Concurrencia HTTP *Lock-Free*, Observatorio Web y Suite `pytest` (`67` Tests)

Una arquitectura de investigación solo resulta transferible a producción y auditable por terceros si el código fuente que la materializa está libre de monolitos frágiles, fugas de concurrencia y excepciones silenciadas [43]. En esta sección auditamos de forma automatizada la base de código troncal (`96` archivos `.py`, `29.665` líneas de código Python, `7` activos web modulares) y el conjunto actualizado de **`67` pruebas automatizadas** en `14` módulos.

### 10.1 Concurrencia HTTP *Lock-Free* (`72` Rutas REST) y Observatorio Web Modular

[`server.py`](../../server.py) (`258` líneas) sirve simultáneamente el Observatorio Web estático (`web/`) y despacha en $O(1)$ las **`72` rutas REST** declaradas explícitamente en [`core/api_routes.py`](../../core/api_routes.py) (`713` líneas). Su diseño de concurrencia separa estrictamente las rutas en cuatro tablas de despacho según si requieren exclusión mutua sobre `world_server.state_lock` o si se ejecutan **fuera del cerrojo global (*lock-free*)** para evitar que una generación lenta del LLM local (`10–30 s`) congele las lecturas del Atlas Cartográfico 2D o del *Brain Inspector*:

- **`GET_LOCKED_ROUTES` (`30` rutas, [`core/api_routes.py#L286`](../../core/api_routes.py#L286)):** lecturas instantáneas (`<2 ms`) de estado del mundo, mapa espacial, tránsito climático, cerebros, `MemoryProfiler`, evolución, mercado, reputación, facciones, genealogía, vínculos, salud y justicia.
- **`GET_UNLOCKED_ROUTES` (`6` rutas *lock-free*, [`core/api_routes.py#L75`](../../core/api_routes.py#L75)):** `/api/llm/status`, `/api/llm/models`, `/api/llm/router`, `/api/benchmarks/run`, `/api/benchmarks/ablation` y `/api/benchmarks/compare_baseline`.
- **`POST_LOCKED_ROUTES` (`29` rutas, [`core/api_routes.py#L398`](../../core/api_routes.py#L398)):** mutaciones atómicas de simulación, comercio, asambleas, parentesco, secretos, salud/justicia y persistencia (protegida contra *path traversal* y extensiones arbitrarias por [`_resolve_safe_persistence_path()`](../../server.py#L53-L87), que confina cualquier lectura/escritura HTTP al interior de `data/`).
- **`POST_UNLOCKED_ROUTES` (`7` rutas *lock-free*, [`core/api_routes.py#L383`](../../core/api_routes.py#L383)):** `/api/chat/say`, `/api/chat/whisper`, `/api/llm/config`, `/api/llm/router`, `/api/llm/select`, `/api/llm/benchmark` y `/api/llm/query`.

El **Diagrama 5** ilustra el flujo de peticiones concurrentes entre el Observatorio Web modular (`0` CSS/JS *inline*), `ThreadingHTTPServer`, el cortafuegos de rutas y los motores de simulación y LLM:

```mermaid
flowchart LR
    subgraph WEB ["Observatorio Web Modular (0 CSS/JS inline)"]
        HTML["web/index.html (1.793 L)"]
        CSS["web/styles.css (786 L)"]
        CART["cartography_engine.js (2.405 L)<br/>Atlas 2D · 20 Biomas · 30 Pasos"]
        APP["app.js (1.871 L)<br/>Chat · Salas · Comercio"]
        BRAIN["brain_modal.js (1.293 L)<br/>Grafos Canvas · Core · as_of"]
        LAB["lab_ui.js (1.099 L)<br/>Laboratorio Fases 2–8 · Benchmarks"]
    end

    subgraph HTTP ["server.py (258 L) · ThreadingHTTPServer"]
        DISP["Despacho O(1) · core/api_routes.py<br/>72 Endpoints REST"]
        LOCK["59 Rutas con state_lock<br/>30 GET + 29 POST (<2 ms)"]
        FREE["13 Rutas Lock-Free<br/>6 GET + 7 POST (LLM / Bench)"]
        SAFE["_resolve_safe_persistence_path()<br/>Anti-Path-Traversal -> solo data/"]
    end

    subgraph CORE ["Backend Cognitivo & Persistencia"]
        WS["WorldServer (538 L) + 205 NPCs"]
        LLM["Dual LLM Router<br/>Gemma 4 E2B + LFM3 1.7B"]
        DB["SQLiteStateStore (WAL)<br/>data/aethelgard.db"]
    end

    WEB --> DISP
    DISP --> LOCK
    DISP --> FREE
    LOCK --> WS
    LOCK --> SAFE
    SAFE --> DB
    FREE --> LLM
    LLM -. "lock breve solo al escribir turno" .-> WS
```

*Diagrama 5. Arquitectura de concurrencia (`flowchart LR`) del servidor HTTP/REST (`72` rutas) y el Observatorio Web modular (`7` activos independientes, `0` CSS/JS *inline*). Las `13` rutas *lock-free* desacoplan la E/S de red hacia el LLM local del estado compartido del simulador.*

### 10.2 Suite Automatizada `pytest` (`14` Módulos · `67` Pruebas) y Refactorización Anti-Monolito

La cobertura de regresión abarca `14` archivos especializados en [`tests/`](../../tests/) (**Tabla 13** y **Figura 10A**, cuya medición histórica troncal recogió los `13` módulos base / `64` pruebas antes de incorporarse los `3` tests de *Cognitive Seeding* de El Salón de las Rosas):

| Archivo de Prueba (`tests/`) | Tests | Tiempo (`s`) | Ámbito Verificado |
| :--- | :---: | :---: | :--- |
| [`test_phase1_core.py`](../../tests/test_phase1_core.py) | `8` | `0,83` | Catálogo `205` NPCs, `20` biomas, `30` pasos, `162` salas, higiene legacy* |
| [`test_phase2_research.py`](../../tests/test_phase2_research.py) | `7` | `86,41` | Bi-temporal `as_of`, RRF 5-canales, `ToM`, `FastDecisionGate`, *Dreaming*, `CogLOD` |
| [`test_phase3_living_world.py`](../../tests/test_phase3_living_world.py) | `4` | `22,60` | Gratitud 2 semanas, fraude/rumor gremial, tratado $\rightarrow$ mercado, *seeding* |
| [`test_phase4_real_autonomy.py`](../../tests/test_phase4_real_autonomy.py) | `6` | `19,79` | Homeostasis D2A, fobias, auto-estudio, *ExpeL*, diálogos `NPC↔NPC`, ONNX 384d, *LongMemEval* |
| [`test_phase5_longitudinal.py`](../../tests/test_phase5_longitudinal.py) | `5` | `3,67` | Estabilidad `10` días, HTN anti-bucle, mercado artesanal, sin fugas |
| [`test_phase6_politics_economy.py`](../../tests/test_phase6_politics_economy.py) | `4` | `16,13` | Clima $\rightarrow$ mercado, comercio/préstamos, 4 facciones, asambleas `as_of`, boicot |
| [`test_phase7_social_family.py`](../../tests/test_phase7_social_family.py) | `4` | `0,62` | Genealogía 3G, anti-consanguinidad, nacimientos, mentoría, secretos ToM 2.º orden, nepotismo |
| [`test_phase8_health_justice_and_eval.py`](../../tests/test_phase8_health_justice_and_eval.py) | `3` | `46,24` | Salud (`6` curanderas), justicia (`18` guardias), comparativa v40 vs. `4K` |
| [`test_dual_llm_router.py`](../../tests/test_dual_llm_router.py) | `6` | `1,85` | Anti-*thrashing*, servidor mock OpenAI, *bypass* secundario, `reasoning_effort`, FACS |
| [`test_persistence_and_cli.py`](../../tests/test_persistence_and_cli.py) | `3` | `1,16` | Guardado/recarga `SQLite WAL`, exportación JSON, comandos CLI (`main.py`) |
| [`test_block1_perf_security.py`](../../tests/test_block1_perf_security.py) | `6` | `4,40` | Protección *path traversal*, E/S *lock-free*, caché memoización, límites de colecciones |
| [`test_block2_modularization.py`](../../tests/test_block2_modularization.py) | `4` | `0,80` | Cero CSS/JS *inline*, resolución estática `100 %` de `onclick`, integridad modular web |
| [`test_block3_backend_architecture.py`](../../tests/test_block3_backend_architecture.py) | `4` | `0,06` | `0` `except: pass` silenciosos, tabla `72` rutas REST, servicios desacoplados |
| [`test_salon_de_las_rosas_seeding.py`](../../tests/test_salon_de_las_rosas_seeding.py) | `3` | `2,82` | `5` presets *Cognitive Seeding* del Salón de las Rosas, `PAD`/bi-temporal y `SQLite WAL` |
| **Total Suite `pytest` (actualizada)** | **`67`** | **`175,32 s`** *(en vivo)* | **`67/67` PASS (`100 %`)** *(medición troncal previa de `13` módulos: `64` tests en `211,26 s`)* |

*Tabla 13. Desglose completo de los `14` módulos de prueba en [`tests/`](../../tests/). En la verificación en vivo más reciente sobre el árbol limpio actual aprobaron **`67/67` (`100 %`)** en `175,32 s` (los `13` módulos troncales reflejados en la Figura 10A corresponden a la corrida de perfilado previa de `64` pruebas en `211,26 s`, ampliada posteriormente con los `3` tests del caso de estudio de [El Salón de las Rosas](salon_de_las_rosas/README.md)).*

En paralelo, la **Tabla 14** y la **Figura 10B–C** certifican el desmantelamiento cuantitativo de los seis monolitos originales y las métricas de calidad estática verificadas mediante análisis del Árbol de Sintaxis Abstracta (`ast.parse`) sobre los **`96` archivos Python**:

| Módulo Histórico Refactorizado | LOC Antes | LOC Después (Auditado) | Reducción (%) | Estrategia de Descomposición Aplicada |
| :--- | :---: | :---: | :---: | :--- |
| [`experiments/benchmarks/`](../../experiments/benchmarks/__init__.py) | `1.756` | **`98`** (fachada) | **`−94,4 %`** | Paquete en 3 *mixins* (`memory`, `autonomy`, `society`) |
| [`core/world_catalog.py`](../../core/world_catalog.py) | `5.302` | **`434`** | **`−91,8 %`** | Extracción de datos a `data/world_catalog_npcs.json` |
| [`main.py`](../../main.py) | `942` | **`146`** | **`−84,5 %`** | Despacho `O(1)` en `core/cli_commands.py` |
| [`web/index.html`](../../web/index.html) | `7.323` | **`1.793`** | **`−75,5 %`** | Separación total en `6` JS + `styles.css` (`0` *inline*) |
| [`core/world_server.py`](../../core/world_server.py) | `1.810` | **`538`** | **`−70,3 %`** | Patrón Facade + 3 servicios (`chat`, `brain`, `economy_politics`) |
| [`server.py`](../../server.py) | `833` | **`258`** | **`−69,0 %`** | Tablas explícitas de `72` rutas en `core/api_routes.py` |
| **Auditoría AST Global (`96` archivos `.py`)** | — | **`29.665` LOC** | — | **`0` bloques `except: pass` silenciosos verificados** |

*Tabla 14. Auditoría de ingeniería modular y calidad estática medida directamente sobre el repositorio (`scratch/art06_empirical_data.json`).*

![Cobertura Pytest (64 Tests en 13 Módulos), Reducción de Monolitos y Concurrencia HTTP Lock-Free](images/art06_fig10_suite_pytest_64_y_refactorizacion_modular.svg)

*Figura 10. (A) Tiempos exactos y número de pruebas en los `13` archivos `pytest`. (B) Reducción de líneas de código entre `−69,0 %` y `−94,4 %` en los seis monolitos históricos. (C) Tarjetas de higiene estática y concurrencia: `72` rutas REST (`13` *lock-free*), `0` bloques `except: pass` sobre `96` archivos Python y `0` código CSS/JS *inline*.*

### 10.3 Inventario del Observatorio Web Interactivo y Herramientas CLI de Inspección

La observabilidad científica en tiempo real no depende de *frameworks* externos ni compiladores *frontend* frágiles: se sirve directamente en HTML5/CSS3/ES6 puro desde [`web/`](../../web/) junto con dos interfaces de terminal auditables ([`main.py`](../../main.py) e [`inspect_brain.py`](../../inspect_brain.py)), detalladas en la **Tabla 14b**:

| Activo / Punto de Entrada | Tamaño (`LOC` / `KB`) | Responsabilidad Científica y Operativa |
| :--- | :---: | :--- |
| [`web/index.html`](../../web/index.html) | `1.793 L` (`136,1 KB`) | Esqueleto semántico del Observatorio (`0` CSS/JS *inline*, `100 %` `onclick` verificados en `test_block2`) |
| [`web/styles.css`](../../web/styles.css) | `786 L` (`19,8 KB`) | Sistema visual oscuro de consola científica, modales, pestañas y responsividad |
| [`web/cartography_engine.js`](../../web/cartography_engine.js) | `2.405 L` (`95,7 KB`) | Atlas Fantástico 2D panorámico sobre Canvas: `20` biomas, `30` pasos con bloqueos climáticos en vivo y `205` marcadores |
| [`web/app.js`](../../web/app.js) | `1.871 L` (`100,6 KB`) | Orquestador de salas, chat principal, susurros ToM, mercado territorial, comercio y simulación paso a paso |
| [`web/brain_modal.js`](../../web/brain_modal.js) | `1.293 L` (`60,8 KB`) | *Brain Inspector* interactivo: grafos Canvas epistémico/episódico, editor *Core Memory*, consultas `as_of`, `MemoryProfiler` y *Cognitive Seeding* |
| [`web/lab_ui.js`](../../web/lab_ui.js) | `1.099 L` (`60,0 KB`) | Panel de Laboratorio Fases 2–8: ejecución desde navegador de `20` benchmarks, ablación, asambleas, genealogía, secretos, salud/justicia y `SQLite` |
| [`web/avatars_svg.js`](../../web/avatars_svg.js) + [`web/offline_data.js`](../../web/offline_data.js) | `493 L` (`265,8 KB`) | Generador procedural determinista de retratos SVG por rasgo/oficio y respaldo estático de catálogo para vista previa offline |
| [`main.py`](../../main.py) + [`inspect_brain.py`](../../inspect_brain.py) | `263 L` (`9,2 KB`) | Consola REPL (`CLI_COMMAND_HANDLERS`) y visor forense tabular de córtex sin navegador |

*Tabla 14b. Inventario completo de la capa de observabilidad web y CLI del laboratorio (`0` dependencias npm/bundler, arranque instantáneo en `python server.py 8000`).*

---

## 11. Estado del Arte, Amenazas a la Validez, Manual de Reproducibilidad y Hoja de Ruta (`v41–v45`)

### 11.1 Posicionamiento Multidimensional frente al Estado del Arte

La **Figura 11** sintetiza el posicionamiento estructural de Aethelgard v40 frente a ocho plataformas emblemáticas de dos comunidades que históricamente habían evolucionado por separado: los **sistemas de memoria para agentes** (*Letta/MemGPT* [8, 9], *Zep/Graphiti* [10], *Mem0* [11], *A-MEM* [12], *HippoRAG 2* [13], *SuperLocalMemory 4.0* [14], *Hindsight* [15], *MemoryLake* [16], *MemoryLayer* [17], *Supermemory* [18]) y los **simuladores de mundos vivos y sociedades generativas** (*Generative Agents* [1], *Concordia* [24], *Project Sid* [22], *AgentSociety* [23], *Humanoid Agents* [25], *D2A* [26], *Comme il Faut* / *Talk of the Town* [38], *CoALA* [7]).

![Posicionamiento Multidimensional frente al Estado del Arte en 8 Ejes Arquitectónicos](images/art06_fig11_comparativa_multidimensional_estado_del_arte.svg)

*Figura 11. (A) Polígono radar de 8 ejes comparando Aethelgard v40 frente a *Project Sid/AgentSociety*, *Letta/Zep* y *Generative Agents*. (B) Matriz comparativa detallada de `8` plataformas de referencia en escala, bi-temporalidad, resolución `0`-tokens, autonomía `D2A+HTN`, instituciones sociales y ejecución local en CPU.*

La contribución diferencial de Aethelgard v40 radica en **unificar ambos hemisferios en un único plano de control local-first**: mientras los gestores de memoria pura (*Letta*, *Zep*, *SuperLocalMemory*) sobresalen en recuperación pero carecen de topología climática, economía, gobernanza, parentesco o salud/justicia, y los simuladores masivos en nube (*Project Sid*, *AgentSociety*) exhiben fenómenos sociales pero a costa de presupuestos masivos de tokens cloud y sin consultas bi-temporales `as_of` ni *gating* submilisegundo, Aethelgard v40 integra **ambas mitades sobre CPU doméstica en `3,39 ms/tick` y `4 MB` de heap Python**.

### 11.2 Amenazas a la Validez (*Threats to Validity*)

Siguiendo el marco taxonómico de Wohlin et al. [42], documentamos con rigor y honestidad las **cuatro familias de amenazas a la validez** presentes en esta evaluación (**Tabla 15**):

| Tipo de Validez | Amenaza Específica Identificada | Impacto Potencial | Mitigación Aplicada en v40 y Trabajo Futuro |
| :--- | :--- | :--- | :--- |
| **Validez Interna** | Distorsión temporal introducida por instrumentación (`cProfile` + `tracemalloc` = `9,41×` *overhead*) y variabilidad térmica de CPU en inferencia LLM | Sobreestimar latencias reales o confundir *jitter* del SO con regresiones | Separación estricta de cronometraje limpio vs. instrumentado; réplicas pareadas Run 1 y Run 2 con semilla común (`seed=42`) |
| **Validez de Constructo** | El estimador `len(text)/3.8` y la comprobación de palabras clave en las `4` sondas en vivo son aproximaciones de calidad pragmática | Podrían no capturar matices estilísticos profundos o coherencia dramática larga | Complementado con `prompt_tokens` reales de `Gemma 4 E2B`, diversidad Jaccard/TTR/FACS, y *LongMemEval* `20Q` con abstención; en `v43` se añadirá evaluación humana ciega |
| **Validez Externa** | Experimentos en vivo centrados en idioma español y dos modelos locales (`Gemma 4 E2B` + `LFM3 1.7B`) sobre un catálogo de `205` NPCs | Generalización pendiente a otros idiomas (EN/FR/DE), modelos (`Qwen 2.5/3`, `Llama 3.2`) y poblaciones `>1.000` [21] | Embeddings multilingües ONNX 384d ya soportan 50+ idiomas; en `v43–v45` (`R7`, `R8`, `R9`) se ampliará el *pool* multilingüe y federado |
| **Validez Estadística** | La prueba cabeza a cabeza en vivo tiene $n = 4$ sondas (limitada por tiempo CPU de `46 s` en `4K`) y el *LongMemEval* tiene $n = 20$ ítems | Intervalos de confianza amplios en muestras pequeñas por subcategoría | Uso riguroso de intervalos **Wilson Score 95 %** [39], agregación multi-horizonte (`60/60`, IC `[94,0–100 %]`) y ablación en `5` semillas ($\pm 1\sigma$) |

*Tabla 15. Auditoría formal de amenazas a la validez (interna, de constructo, externa y estadística) según Wohlin et al. [42].*

### 11.3 Manual Exacto de Reproducibilidad (Paso a Paso)

En cumplimiento de los principios de ciencia computacional reproducible [43, 44], cualquier investigador puede replicar **el 100 % de los resultados, tablas y reportes de los Artículos 01–06** en una máquina local sin claves ni APIs externas mediante los siguientes comandos exactos desde la raíz del repositorio:

```bash
# 1. Preparación del entorno reproducible (Python 3.10+ / 3.14 recomendado)
pip install -r requirements.txt

# 2. Nivel 1 — Suite completa de regresión e ingeniería (67 tests en 14 módulos)
python -m pytest -v

# 3. Nivel 2 — Batería maestra de los 20 benchmarks científicos (Fases 1–8, ~26 s)
python -m experiments.benchmarks

# 4. Nivel 3 — Evaluación estándar LongMemEval/LoCoMo (20Q) y Ablación Multi-Semilla
python -m experiments.ablation_and_external_eval

# 5. Nivel 4 — Evaluación comparativa longitudinal a 91 días (genera data/comparative_eval_report.json)
python -m experiments.comparative_llm_eval

# 6. Nivel 5 — Simulación pareada a 90 días (requiere LM Studio en http://localhost:1234/v1 para rama LLM)
python -m experiments.seasonal_llm_vs_heuristic_eval

# 7. Caso de Estudio Micro-Sociológico a 90 días — El Salón de las Rosas (5 residentes sembradas)
python -m experiments.salon_de_las_rosas_90d_eval

# 7. Arranque del Observatorio Web Interactivo (Atlas 2D, Brain Inspector, Laboratorio Fases 2–8)
python server.py 8000
# Abrir http://localhost:8000  |  Modo consola interactiva: python main.py
```

### 11.4 Hoja de Ruta Científica (`v41` $\rightarrow$ `v45`): Diez Líneas Abiertas Priorizadas

Cada una de las limitaciones honestas identificadas a lo largo de los Artículos 01 a 06 se traduce en una línea concreta de ingeniería e investigación priorizada en la matriz **Impacto Científico vs. Coste Computacional** de la **Figura 12** y organizada en el ciclo de evolución continua del **Diagrama 6**:

1. **`R1` (`v41`, impacto alto / coste bajo):** unificar `SocialKnowledgeDiffusionEngine` y `RumorEpidemicEngine` bajo un único grafo epidémico con firma de procedencia (`0,40`), mutación PAD y filtro escéptico.
2. **`R2` (`v41`):** extender la herencia en `KinshipEngine` a titularidad de talleres/locales, inventarios y reversión *bona vacantia* a la Tesorería Comunal cuando no existen herederos.
3. **`R3` (`v41`):** introducir un **Senado Comarcal Bicameral** / quórum ponderado por gremios (mitigando la supermayoría censal del `72,2 %` artesanal, inspirado en instituciones policéntricas de Ostrom [36]).
4. **`R4` (`v42`):** añadir un *Cross-Encoder* local ONNX ligero sobre el Top-10 RRF para cerrar el último fallo de *LongMemEval* (`19/20 → 20/20`) sin exceder `+15 ms`.
5. **`R5` (`v42`):** propagación epidemiológica ligera (`SIR`) extendida a los NPCs en Tiers 2 y 3 de `CogLOD` para simular olas estacionales comarcales completas.
6. **`R6` (`v43`):** ronda opcional de persuasión retórica y enmiendas parlamentarias vía LLM en Tier 1 antes de ejecutar la función de voto auditable.
7. **`R7` (`v43`):** batería de evaluación multilingüe (`ES/EN/FR/DE`) sobre el mismo núcleo ONNX 384d.
8. **`R8` (`v44`):** enrutamiento heterogéneo multi-modelo (`3+` perfiles `Qwen`/`Gemma`/`LFM3`) con decodificación especulativa cuantizada 4-bit.
9. **`R9` (`v45`):** federación distribuida de `5` comarcas interconectadas superando la frontera de **`1.000+` NPCs persistentes** [21] con migraciones y comercio interregional.
10. **`R10` (`v42`):** exportación estándar *OpenTelemetry* / *Prometheus* para monitorización de latencias y memoria en Grafana.

![Hoja de Ruta Científica v41–v45: Matriz de Impacto Científico vs. Complejidad Computacional y Cronograma por Versiones](images/art06_fig12_hoja_de_ruta_cientifica_v41_v45.svg)

*Figura 12. (Izquierda) Matriz de priorización de las `10` iniciativas `R1`–`R10` según impacto científico y complejidad de ingeniería. (Derecha) Agrupación por hitos de lanzamiento desde `v41` hasta la federación multi-comarca `v45`.*

```mermaid
stateDiagram-v2
    [*] --> v40_Base : "Serie 01–06 publicada · 20/20 Bench · 91d (98,9 %)"
    v40_Base --> v41_Institucional : "R1 Difusión unificada + R2 Bienes raíces + R3 Senado"
    v41_Institucional --> v42_Precision : "R4 Cross-Encoder (20/20) + R5 SIR CogLOD + R10 OTel"
    v42_Precision --> v43_Deliberacion : "R6 Debate LLM Tier 1 + R7 Eval ES/EN/FR/DE"
    v43_Deliberacion --> v44_MultiLLM : "R8 Pool heterogéneo 3+ modelos (Qwen/Gemma/LFM3)"
    v44_MultiLLM --> v45_Federacion : "R9 5 Comarcas federadas (1.000+ NPCs)"
    v45_Federacion --> [*] : "Invariante preservada: 0 tok/tick fondo + SQLite as_of"
```

*Diagrama 6. Ciclo evolutivo (`stateDiagram-v2`) de la hoja de ruta científica `v40 → v45`, conservando en cada iteración las tres invariantes fundacionales del laboratorio.*

---

## 12. Síntesis Final de la Serie (Artículos 01–06) y Conclusiones

Con este sexto artículo concluye la primera serie completa de documentación científica de **NPC Cognitive Lab (Aethelgard v40)**. Vistos en conjunto, los seis trabajos —más de **`57.000` palabras técnicas**, **`51` figuras editoriales y vectoriales SVG**, **`23` diagramas Mermaid** y **`205` entradas bibliográficas trazadas**— demuestran una tesis unificada:

> **El camino hacia mundos virtuales genuinamente vivos, persistentes y escalables en hardware local no consiste en agrandar indefinidamente la ventana de contexto del LLM, sino en desacoplar la cognición estructural del modelo generativo.**

Al delegar cada responsabilidad al sustrato computacional adecuado —siguiendo la taxonomía *CoALA* [7], la arquitectura dual Sistema 1 / Sistema 2 de Kahneman [33] y el principio *Hindsight* [15]— el sistema integra seis capas coherentes:
1. **Arquitectura desacoplada y topología comarcal ([Artículo 01](01_introduccion_arquitectura_cognitiva_desacoplada.md)):** `205` NPCs, `20` biomas, `30` pasos, `162` salas y `100` solares persistidos en disco.
2. **Memoria 6-modal bi-temporal ([Artículo 02](02_cortex_6modal_bitemporal_core_memory_rrf.md)):** `BiTemporalMemoryStore` (`as_of`), `CoreMemory` auto-editable y recuperación híbrida RRF de `5` canales (`ONNX 384d` + `BM25` + *Spreading Activation* + `PAD` + `A-MEM`), probada en ablación (`0,9014` vs. `0,1643` léxico) y *LongMemEval* (`19/20`).
3. **Juicio submilisegundo y enrutamiento dual ([Artículo 03](03_fast_decision_gating_sistema12_enrutador_dual_llm.md)):** `FastDecisionGate` en `<0,05 ms` y `0` tokens + Enrutador Dual local (`Gemma 4 E2B` + `LFM3 1.7B`) con `0` *fallbacks* y `+55,8 %` de aceleración en Run 2.
4. **Autonomía intrínseca y escalabilidad ([Artículo 04](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md)):** `9` pulsiones `D2A` [25, 26], `Utility GOAP` + `7` arquetipos fóbicos, `HTN` + *Voyager* [2], *ExpeL/Reflexion* [27, 28], consolidación nocturna *Dreaming* [9, 34] y `CogLOD` + memoización (`3,39 ms/tick` en producción).
5. **Sociedad institucional emergente ([Artículo 05](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md)):** economía clima $\rightarrow$ pasos $\rightarrow$ mercado, gobernanza de `4` facciones [36], reputación de `5` niveles, genealogía 3G anti-consanguinidad [38], red 5D, secretos con Teoría de la Mente de 2.º orden (*Sally–Anne* [37]), salud solidaria y justicia comarcal.
6. **Validación empírica integral y reproducibilidad (este Artículo 06):** **`12/12` (`100 %`) a `91` días** con **`98,9 %` de ahorro de tokens** (`89,1×` compresión), **`20/20` benchmarks PASS**, **`4/4` vs. `0/4`** en vivo con `Gemma 4 E2B` en el Día 90, **`4,02 MB`** de *heap* pico `tracemalloc`, **`1,64 MB`** en `SQLite WAL` a `30` días con `100 %` de integridad, **`72` rutas REST** (`13` *lock-free*) y **`0` bloques `except: pass`**.

Las seis hipótesis falsables ($H_1$–$H_6$) han sido confirmadas cuantitativamente sin recurrir a infraestructura en la nube ni a evaluaciones opacas. Aethelgard v40 queda así consolidado como plataforma abierta, verificable y extensible para la siguiente generación de investigación en agentes autónomos y sociedades sintéticas persistentes.

---

## 13. Referencias Bibliográficas

[1] Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023. arXiv:2304.03442. https://arxiv.org/abs/2304.03442

[2] Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291. https://arxiv.org/abs/2305.16291

[3] Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). *Large Language Models and Games: A Survey and Roadmap*. IEEE Transactions on Games. arXiv:2402.18659. https://arxiv.org/abs/2402.18659

[4] Mian, M., et al. (2026). *LLM-Based NPCs in Video Games: A Systematic Mapping Study*. arXiv:2611.05427. https://arxiv.org/abs/2611.05427

[5] Molino, A., et al. (2026). *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine*. arXiv:2611.11064. https://arxiv.org/abs/2611.11064

[6] Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023). *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions*. arXiv:2310.02172. https://arxiv.org/abs/2310.02172

[7] Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2024). *Cognitive Architectures for Language Agents (CoALA)*. Transactions on Machine Learning Research (TMLR). arXiv:2309.02427. https://arxiv.org/abs/2309.02427

[8] Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems (Letta)*. arXiv:2310.08560. https://arxiv.org/abs/2310.08560

[9] Letta Documentation (2025–2026). *Memory Blocks, Sleep-Time Compute & Dreaming*. https://docs.letta.com/configuration/memory

[10] Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory (Graphiti)*. arXiv:2501.13956. https://arxiv.org/abs/2501.13956

[11] Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. arXiv:2504.19413. https://arxiv.org/abs/2504.19413

[12] Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. arXiv:2502.12110. https://arxiv.org/abs/2502.12110

[13] Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)*. arXiv:2502.14802. https://arxiv.org/abs/2502.14802

[14] Bhardwaj, A., et al. (2026). *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, Bi-Temporal Recall, and Verifiable Transactions*. arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1

[15] Vectorize / Hindsight (2026). *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers*. https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models

[16] MemoryLake (2026). *Persistent AI Memory for Games & Best Memory Systems for AI Game NPCs and Worlds*. https://www.memorylake.ai/solutions/games

[17] Scitrera (2025–2026). *MemoryLayer: Memory Infrastructure for AI Agents*. https://memorylayer.ai/

[18] Supermemory AI (2025–2026). *Memory Engine for AI: A Brain-Inspired Design*. https://supermemory.ai/blog/memory-engine/

[19] Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*. Proceedings of ICLR 2025. arXiv:2410.10813. https://arxiv.org/abs/2410.10813

[20] Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024). *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo)*. Proceedings of ACL 2024. arXiv:2402.17753. https://arxiv.org/abs/2402.17753

[21] Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024). *Generative Agent Simulations of 1,000 People*. arXiv:2411.10109. https://arxiv.org/abs/2411.10109

[22] Altera.AL, Yang, R., et al. (2024). *Project Sid: Many-agent simulations toward AI civilization*. arXiv:2411.00114. https://arxiv.org/abs/2411.00114

[23] Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025). *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. https://arxiv.org/abs/2502.08691

[24] Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., Cunningham, W. A., Osindero, S., Karmon, D., & Leibo, J. Z. (2023). *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space using Concordia*. Google DeepMind. arXiv:2312.03664. https://arxiv.org/abs/2312.03664

[25] Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023). *Humanoid Agents: Platform for Simulating Human-like Generative Agents*. Proceedings of EMNLP 2023. arXiv:2310.05418. https://arxiv.org/abs/2310.05418

[26] Wang, Y., et al. (2024). *D2A: Desire-Driven Autonomy for Generative Agents*. arXiv:2412.17152. https://arxiv.org/abs/2412.17152

[27] Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024). *ExpeL: LLM Agents Are Experiential Learners*. Proceedings of AAAI 2024. arXiv:2308.10144. https://arxiv.org/abs/2308.10144

[28] Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. Advances in NeurIPS 2023. arXiv:2303.11366. https://arxiv.org/abs/2303.11366

[29] Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. Transactions of the Association for Computational Linguistics (TACL), 12, 157–173. arXiv:2307.03172. https://arxiv.org/abs/2307.03172

[30] Cormack, G. V., Clarke, C. L. A., & Buettcher, S. (2009). *Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods*. Proceedings of ACM SIGIR 2009, 758–759.

[31] Robertson, S., & Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. Foundations and Trends in Information Retrieval, 3(4), 333–389.

[32] Reimers, N., & Gurevych, I. (2020). *Making Monolingual Sentence Embeddings Multilingual using Knowledge Distillation*. Proceedings of EMNLP 2020. arXiv:2004.09813. https://arxiv.org/abs/2004.09813

[33] Kahneman, D. (2011). *Thinking, Fast and Slow*. Farrar, Straus and Giroux, New York.

[34] Ebbinghaus, H. (1885). *Über das Gedächtnis: Untersuchungen zur experimentellen Psychologie*. Duncker & Humblot, Leipzig.

[35] Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. MIT Press, Cambridge, MA.

[36] Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press.

[37] Premack, D., & Woodruff, G. (1978) & Wimmer, H., & Perner, J. (1983). *Does the chimpanzee have a theory of mind?* Behavioral and Brain Sciences, 1(4), 515–526 · *Beliefs about beliefs: Representation and constraining function of wrong beliefs in young children's understanding of deception*. Cognition, 13(1), 103–128.

[38] McCoy, J., Treanor, M., Samuel, B., Reed, A. A., Mateas, M., & Wardrip-Fruin, N. (2014) & Ryan, J., Mateas, M., & Wardrip-Fruin, N. (2016). *Social Story Worlds with Comme il Faut* (IEEE TCIAIG, 6(2), 97–112) · *Characters Who Speak Their Minds: Dialogue Generation in Talk of the Town* (AAAI AIIDE 2016).

[39] Wilson, E. B. (1927). *Probable inference, the law of succession, and statistical inference*. Journal of the American Statistical Association, 22(158), 209–212.

[40] Amdahl, G. M. (1967). *Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities*. Proceedings of AFIPS Spring Joint Computer Conference, 483–485.

[41] Hipp, D. R. (2020). *SQLite Write-Ahead Logging (WAL) & Atomic Commit Architecture*. SQLite Engineering Documentation. https://www.sqlite.org/wal.html

[42] Wohlin, C., Runeson, P., Höst, M., Ohlsson, M. C., Regnell, B., & Wesslén, A. (2012). *Experimentation in Software Engineering*. Springer-Verlag, Berlin/Heidelberg.

[43] Peng, R. D. (2011). *Reproducible Research in Computational Science*. Science, 334(6060), 1226–1227.

[44] Pineau, J., Vincent-Lamarre, P., Sinha, K., Larivière, V., Beygelzimer, A., d'Alché-Buc, F., Fox, E., & Larochelle, H. (2021). *Improving Reproducibility in Machine Learning Research (A Report from the NeurIPS 2019 Reproducibility Program)*. Journal of Machine Learning Research (JMLR), 22(164), 1–20.

---

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Índice de la Serie (Completa 6/6)](README.md) · ◀️ [Artículo 05: Sociedad Emergente, Gobernanza, Parentesco 3G, Secretos ToM y Justicia](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · 🌹 [Subserie: El Salón de las Rosas (6/6)](salon_de_las_rosas/README.md)
