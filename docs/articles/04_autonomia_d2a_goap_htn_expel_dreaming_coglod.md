# Artículo 04 — Autonomía Impulsada por Deseos (`D2A`), Planificación `Utility GOAP` + `HTN`, Aprendizaje Experiencial (`ExpeL`/`Reflexion`), Consolidación Nocturna (`Dreaming`) y Escalabilidad `CogLOD` a 205 NPCs

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Índice de la Serie](README.md) · ◀️ [Artículo 03: FastDecisionGate, Sistema 1/2 y Enrutador Dual LLM](03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · ▶️ [Artículo 05: Sociedad Emergente, Gobernanza, Parentesco 3G, Secretos ToM y Justicia](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](en/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · [🇫🇷 Français](fr/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · [🇩🇪 Deutsch](de/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md)
>
> **Serie:** NPC Cognitive Lab — Documentación Científica Integral (Artículo 04 de 06)  
> **Módulos auditados:** [`core/homeostasis.py`](../../core/homeostasis.py), [`core/autonomy_engine.py`](../../core/autonomy_engine.py), [`core/psyche.py`](../../core/psyche.py), [`core/emotions.py`](../../core/emotions.py), [`core/planner.py`](../../core/planner.py), [`core/experiential_learning.py`](../../core/experiential_learning.py), [`core/narrative_attractors.py`](../../core/narrative_attractors.py), [`core/world_books.py`](../../core/world_books.py), [`memory/knowledge_ingestion.py`](../../memory/knowledge_ingestion.py), [`memory/skill_library.py`](../../memory/skill_library.py), [`core/emergent_economy.py`](../../core/emergent_economy.py), [`memory/dreaming.py`](../../memory/dreaming.py), [`core/cog_lod.py`](../../core/cog_lod.py), [`core/autonomous_simulation.py`](../../core/autonomous_simulation.py)  
> **Evidencia empírica reproducible:** Benchmarks `#5–#14` + `HTN_Curriculum_Adaptation`: **`11/11` PASS (`100 %`)** · Simulación circadiana `72 h` (`288` ticks) · Bucle estudio→mercado→maestría `12` días · Consolidación *Dreaming* `30` días (`2.880` ticks) · Perfilado `CogLOD` + Memoización (`205` NPCs, `480` ticks, **`19,54×`**) · Suite `pytest`: **`67/67` PASS**

![Portada editorial: Astrolabio de Autonomía Impulsada por Deseos D2A, anillos topográficos CogLOD Tiers 1–3 y ondas sinápticas de consolidación nocturna Dreaming](images/art04_portada_autonomia_d2a_coglod.png)

---

## Resumen (*Abstract*)

Una memoria persistente fiable (**Artículo 02**) y una compuerta conversacional en submilisegundos (**Artículo 03**) resuelven cómo un personaje no jugable (NPC) recuerda y responde al jugador, pero no responden a la pregunta fundamental de los mundos vivos: **¿qué hacen los `205` habitantes de una comarca cuando el jugador no les habla?** Las soluciones clásicas de la industria recurren a horarios estáticos (*if-else* por hora del día) que quiebran la suspensión de la incredulidad en cuanto ocurre un temporal o cambia el mercado; por el contrario, las arquitecturas generativas puras basadas en Modelos de Lenguaje de Gran Escala (LLMs) que solicitan al modelo decidir cada acción periódica colapsan computacionalmente al escalar más allá de una veintena de agentes.

Este cuarto artículo presenta, formaliza matemáticamente y evalúa empíricamente el **Bucle Cerrado de Autonomía Intrínseca** de **NPC Cognitive Lab (Aethelgard v40)**, que unifica seis subsistemas en un ciclo acoplado sin invocar el LLM por tick de simulación: (1) un motor de **Homeostasis Artificial de 9 pulsiones** inspirado en *Desire-Driven Autonomy (D2A)* y *Humanoid Agents* (`HomeostaticDrive`), acompañado de **psique profunda no clonada** (`PsycheProfile`, 7 arquetipos fóbicos diferenciados por oficio/bioma), afecto tridimensional **PAD** (*Pleasure–Arousal–Dominance*) y **Campos de Potencial Narrativo** (`NarrativeFieldManager`); (2) un planificador de utilidad competitiva **`UtilityGOAPPlanner`** que evalúa **9 metas simultáneas** con amortiguación climática/fatiga, aversión fóbica continua (`−0,45 · intensidad`) y modulación por reglas experienciales; (3) un **Planificador Jerárquico de Tareas (`HTN`) y Auto-Currículo estilo *Voyager*** (`AutoCurriculum`) con inyección reflexiva de subtareas correctivas (`corr_*`) y *cooldown* anti-bucle de `480` ticks (`5` días); (4) un motor de **aprendizaje experiencial no paramétrico (`ExpeL` + `Reflexion`)** que destila reglas accionables en el almacén bi-temporal, dispara hambre epistémica ante fracasos y eleva selectivamente la maestría en hitos espaciados `(2, 5, 10, 20)`; (5) un **bucle cerrado epistémico–económico** en el que el agente decide estudiar autónomamente un tratado físico (`WORLD_TREATISES`), lo asimila en **4 capas de memoria**, registra un nuevo bien artesanal en `CityResourceMarket` y produce lotes según demanda real; y (6) el motor de **consolidación sináptica en reposo (`SleepTimeDreamingEngine`)** junto con la estratificación **`CognitiveLODManager` (Tiers 1–3)** y una caché de **memoización sin pérdida** (`_unhydrated_decision_cache`).

Nuestra evaluación empírica exhaustiva en vivo sobre Aethelgard v40 demuestra que: (a) todos los **11 benchmarks** de autonomía, sueño y escalabilidad obtienen **`11/11` PASS (`100 %`)**, incluyendo `5/5` (`100 %`) de recuperación HTN ante obstáculos; (b) en una simulación continua de `72` horas (`288` ticks), `Valia` (diurna) activa orgánicamente **las 9 metas competitivas** mientras `Belisario` (patrulla nocturna) opera en fase circadiana invertida (`8/9` metas) y ambos priorizan `SEEK_SHELTER` bajo tormenta; (c) la penalización fóbica induce **inversiones causales verificables de meta y destino** (`Garret` cae de `0,819` a `0,468` en la mina y se desvía a su afición; `Bruno` cae de `0,822` a `0,498` en el volcán y huye al santuario botánico); (d) en el bucle estudio→mercado a `12` días, `Tressa` eleva su maestría practicada de `0,300 → 1,000` y su capital de `25,0 → 194,32 MP` (`7,77×`), mientras una habilidad de control sin demanda permanece **congelada en `0,415`** durante `11` noches consecutivas, probando la eficacia del guardia anti-inflación; (e) a lo largo de `30` días (`2.880` ticks, `27` ciclos de sueño), `SleepTimeDreamingEngine` elimina **`1.082` memorias de ruido** (`868` deduplicadas + `214` podadas), mantiene el archivo inactivo estrictamente acotado en el techo **`120`** y retiene el hito biográfico del Día 1 en **Top-3 RRF en `7/7` puntos de control (`100 %`)** con `14,98 MB` de huella RAM medida por `tracemalloc`; y (f) `CogLOD` combinado con memoización sin pérdida (**`78,43 %`** de aciertos sobre `58.216` llamadas no hidratadas) reduce el coste por tick sobre los `205` NPCs desde **`146,64 ms/tick`** (simulación plana Tier 1) hasta **`7,51 ms/tick`**, logrando una aceleración real de **`19,54×`** en CPU doméstica.

**Palabras clave:** *Desire-Driven Autonomy (D2A), Utility GOAP, Planificación Jerárquica HTN, Auto-Currículo Voyager, ExpeL, Reflexion, Sleep-Time Compute (Dreaming), Curva de Ebbinghaus, Modelo PAD, Fobias Causales, Cognitive Level of Detail (CogLOD), Memoización Sin Pérdida.*

---

## 1. Introducción: Más Allá de los Horarios Fijos y los Agentes Pasivos

La investigación reciente en agentes generativos ha demostrado que los LLMs pueden producir interacciones sociales ricas en pequeños recintos experimentales: *Generative Agents* simuló `25` habitantes en Smallville [3], *Humanoid Agents* incorporó necesidades fisiológicas básicas y cercanía relacional [2], *Concordia* propuso mediar acciones mediante un *Game Master* físico-social [8], *D2A (Desire-Driven Autonomy)* formuló una planificación guiada por deseos basada en la teoría de necesidades humanas [1], y esfuerzos a mayor escala como *Project Sid* [9] y *AgentSociety* [10] exploraron cientos de agentes hacia dinámicas económicas y cívicas.

Sin embargo, el mapeo sistemático de Mian et al. (2026) sobre `377` publicaciones de NPCs con LLM [13], junto con el *survey* de Gallotta et al. [14] y los trabajos en tiempo real sobre hardware local de *GARP* [11] y *Lyfe Agents* [12], identifican una **fractura estructural** que separa los demos académicos de los mundos persistentes de producción:

1. **Parálisis del guion rígido (*Static Scheduling*):** en los videojuegos tradicionales, los NPCs ejecutan tablas horarias fijas (`08:00 → taller`, `13:00 → taberna`, `22:00 → cama`). Si una ventisca bloquea el paso de montaña, si se agota la harina en el mercado o si el artesano aprende una nueva receta en la Academia, el horario estático permanece ciego. Los personajes parecen autómatas en bucle y nunca exhiben agencia genuina.
2. **Inviabilidad computacional del *LLM-per-tick*:** en el extremo opuesto, invocar un LLM local cada tick de simulación para decidir a dónde caminar o qué tarea ejecutar resulta matemáticamente inviable para una comarca de `205` habitantes. Incluso con un modelo rápido de `1,7B` a `~2,5 s` por decisión (medido empíricamente en el Artículo 03), evaluar un solo tick para `205` agentes exigiría **`512` segundos (~`8,5` minutos de reloj de pared por cada 15 minutos simulados)**, y un día completo de `96` ticks consumiría **`13,6` horas** de cómputo continuo sin ninguna conversación con el jugador.
3. **Ausencia de aprendizaje continuo y consolidación:** los agentes que no consolidan ni podan su memoria sufren degradación $O(N^2)$ a lo largo de semanas simuladas [16, 18, 25], y los que carecen de bucles no paramétricos tipo *ExpeL* [5] o *Reflexion* [6] repiten idénticos errores (como adentrarse en temporales o quedarse sin insumos) noche tras noche porque los pesos de la red neuronal permanecen congelados.

Aethelgard v40 resuelve esta tríada siguiendo la arquitectura cognitiva dual Sistema 1 / Sistema 2 de Kahneman [33], la taxonomía cognitiva de *CoALA* [7], la separación operacional de *Hindsight Models* [23] y el principio de desacoplamiento de *SuperLocalMemory 4.0* [15], *MemoryLayer* [34] y *MemoryLake* [24]: **la toma de decisiones autónoma, la planificación jerárquica, la homeostasis, la evitación fóbica, la poda sináptica y la economía de fondo se ejecutan como un motor simbólico-matemático determinista y auditable en milisegundos, reservando el Enrutador Dual LLM únicamente para enriquecimiento lingüístico selectivo en Tier 1 (`Dreaming`, `ExpeL`, diálogo emergente y conversación con el jugador)**.

La **Figura 1** presenta la arquitectura integrada de las seis fases que conforman este bucle cerrado de autonomía intrínseca.

![Bucle Cerrado de Autonomía Intrínseca D2A, Utility GOAP, HTN, ExpeL, Dreaming y CogLOD](images/art04_fig01_arquitectura_autonomia_d2a_goap_htn.svg)

*Figura 1. Arquitectura en seis fases del bucle cerrado de autonomía en Aethelgard v40. Cada tick de simulación (`15` min simulados, `96` ticks/día) atraviesa la homeostasis D2A y la psique, el evaluador `UtilityGOAPPlanner` de 9 metas, la ejecución física/HTN con enrutado climático BFS, el aprendizaje no paramétrico `ExpeL`/`Reflexion` y, al llegar el descanso circadiano, la consolidación sináptica `SleepTimeDreamingEngine`, todo ello envuelto en la estratificación `CognitiveLODManager` (Tiers 1–3).*

El flujo de control completo dentro de [`AutonomousSimulationEngine.step()`](../../core/autonomous_simulation.py#L242-L301) se formaliza en el **Diagrama 1**:

```mermaid
flowchart TD
    T["Avance de Reloj Circadiano<br/>chronos.advance_time(1) · 15 min/tick"] --> LOD["Recálculo Topológico CogLOD<br/>_refresh_cog_lod_tiers() · Tiers 1 / 2 / 3"]
    LOD --> G3{"¿Tier == 3 y<br/>tick % 4 != 0?"}
    G3 -- "Sí (ahorro 75%)" --> BG["Fondo O(1)<br/>simulate_background_tick()"]
    G3 -- "No (evaluar)" --> HYD{"¿Agente hidratado<br/>en active_agents?"}
    HYD -- "No (201 NPCs fondo)" --> MEMO{"¿Hit en<br/>_unhydrated_decision_cache?"}
    MEMO -- "Sí (78,43%)" --> MOVE["Evaluar Desplazamiento y<br/>Paso Climático BFS"]
    MEMO -- "No (21,57%)" --> GOAP["UtilityGOAPPlanner.choose_action()<br/>9 Metas + Fobias + ExpeL"]
    HYD -- "Sí (Foco / Hidratado)" --> HTNCHK["AutoCurriculum HTN<br/>Spawn si cooldown >= 480t"]
    HTNCHK --> GOAP
    GOAP --> MOVE
    MOVE --> BLOCK{"¿Paso inter-bioma<br/>cortado por temporal?"}
    BLOCK -- "Sí" --> REF["Desvío a Refugio del Bioma<br/>+ Reflexion(viaje, fallo)"]
    BLOCK -- "No" --> EXEC["_execute_goal_consequences()<br/>STUDY / WORK / HTN / HOBBY / ASPIRATION"]
    EXEC --> EXPEL["ExperientialLearningEngine<br/>Reflexion (fallo) · ExpeL (hitos 2,5,10,20)"]
    REF --> EXPEL
    EXPEL --> HOME["Homeostasis y Reposo<br/>_process_homeostasis_and_rest()"]
    BG --> HOME
    HOME --> SLEEP{"¿Ventana de sueño<br/>y nuevo día?"}
    SLEEP -- "Sí" --> DREAM["SleepTimeDreamingEngine<br/>Poda Ebbinghaus + Síntesis + Ensayo + PAD"]
    SLEEP -- "No" --> NEXT["Siguiente Tick"]
    DREAM --> NEXT
```

*Diagrama 1. Flujo de ejecución real de un tick en [`core/autonomous_simulation.py`](../../core/autonomous_simulation.py#L242-L875), articulando el filtrado CogLOD Tier 3, la caché de memoización sin pérdida, el planificador de 9 metas, el enrutamiento climático BFS, la ejecución causal, el refuerzo verbal `ExpeL`/`Reflexion` y el ciclo nocturno `Dreaming`.*

---

## 2. Homeostasis Artificial de 9 Pulsiones (`D2A`) y Dinámica Circadiana Diurna/Nocturna

### 2.1. Fundamento Teórico y Ecuaciones de Evolución Temporal

Siguiendo la Teoría de la Autodeterminación de Ryan y Deci [32], la arquitectura *Desire-Driven Autonomy (D2A)* [1] y el modelo de necesidades básicas de *Humanoid Agents* [2], el comportamiento cotidiano de un personaje no debe nacer de un reloj externo, sino de la **tensión homeostática interna** entre carencias fisiológicas y deseos psicológicos de orden superior.

En [`core/homeostasis.py`](../../core/homeostasis.py#L11-L87), cada agente hidratado mantiene un vector de estado continuo de **9 dimensiones acotadas en `[0, 1]`**, gobernado por las constantes de [`config.py`](../../config.py#L17-L26) (`ENERGY_DECAY = 0,005`, `SOCIAL_DECAY = 0,004`, `CURIOSITY_GAIN = 0,008`, `AUTONOMY_GAIN = 0,006`):

$$\mathbf{h}(t) = \bigl[\, E(t),\, S_{\text{soc}}(t),\, C(t),\, A_{\text{aut}}(t),\, \Sigma(t),\, N_{\text{sust}}(t),\, R_{\text{rec}}(t),\, U_{\text{act}}(t),\, H_{\text{ep}}(t) \,\bigr]^\top \in [0, 1]^9$$

Al avanzar $\Delta t$ ticks mediante `HomeostaticDrive.tick(elapsed_ticks)` ([`homeostasis.py`](../../core/homeostasis.py#L28-L43)), las pulsiones se dividen en **dos familias opuestas**: tres **reservas que se agotan** (energía, saciedad social y sustento físico), una **tensión transitoria que decae** (carga de sorpresa ante anomalías) y cinco **deseos crecientes que se acumulan** durante la rutina (curiosidad, impulso de autonomía, necesidad recreativa de aficiones, autorrealización y hambre epistémica):

$$
\begin{aligned}
E(t + \Delta t) &= \max\bigl(0,\; E(t) - 0{,}005\,\Delta t\bigr) \\
S_{\text{soc}}(t + \Delta t) &= \max\bigl(0,\; S_{\text{soc}}(t) - 0{,}004\,\Delta t\bigr) \\
N_{\text{sust}}(t + \Delta t) &= \max\bigl(0,\; N_{\text{sust}}(t) - 0{,}018\,\Delta t\bigr) \\
\Sigma(t + \Delta t) &= \max\bigl(0,\; \Sigma(t) - 0{,}050\,\Delta t\bigr) \\
C(t + \Delta t) &= \min\bigl(1,\; C(t) + 0{,}008\,\Delta t\bigr) \\
A_{\text{aut}}(t + \Delta t) &= \min\bigl(1,\; A_{\text{aut}}(t) + 0{,}006\,\Delta t\bigr) \\
R_{\text{rec}}(t + \Delta t) &= \min\bigl(1,\; R_{\text{rec}}(t) + 0{,}025\,\Delta t\bigr) \\
U_{\text{act}}(t + \Delta t) &= \min\bigl(1,\; U_{\text{act}}(t) + 0{,}018\,\Delta t\bigr) \\
H_{\text{ep}}(t + \Delta t) &= \min\bigl(1,\; H_{\text{ep}}(t) + 0{,}015\,\Delta t\bigr)
\end{aligned}
$$

La **Tabla 1** resume la semántica operativa, los valores iniciales, las tasas por tick (`15` min), el tiempo característico hasta saturación/agotamiento y el operador de satisfacción de cada una de las 9 pulsiones.

| # | Pulsión (`HomeostaticDrive`) | Inicial | Tasa / tick | Signo | Tiempo a extremo (sin acción) | Operador de satisfacción / perturbación | Meta GOAP principal acoplada |
|---:|---|---:|---:|:---:|---:|---|---|
| 1 | `energy` ($E$) | `0,80` | `−0,005` | Reserva ↓ | `160` ticks (`40 h`) | `Dreaming` restaura $E \leftarrow 1{,}0$; comida `+0,20` | `REST_AT_HOME` / `WORK_CRAFT` |
| 2 | `social_need` ($S_{\text{soc}}$) | `0,50` | `−0,004` | Reserva ↓ | `125` ticks (`31,2 h`) | `satisfy_social(+0,15..0,40)` en charla / posada | `SOCIALIZE_LEISURE` |
| 3 | `sustenance` ($N_{\text{sust}}$) | `0,80` | `−0,018` | Reserva ↓ | `44` ticks (`11,1 h`) | `satisfy_sustenance(+0,45)` en taberna/plaza | `SOCIALIZE_LEISURE` |
| 4 | `surprise_charge` ($\Sigma$) | `0,00` | `−0,050` | Shock ↓ | `20` ticks (`5 h` calma) | `inject_surprise(s)`: $+\,0{,}40\,s$ si $s>0{,}3$; sueño $\rightarrow 0$ | Interrupción Sistema 2 |
| 5 | `curiosity` ($C$) | `0,60` | `+0,008` | Deseo ↑ | `50` ticks (`12,5 h`) | `satisfy_curiosity(−0,15..0,30)`; sueño `−0,20` | `INVESTIGATE_ATTRACTOR`, `STUDY`, `HTN` |
| 6 | `autonomy_drive` ($A_{\text{aut}}$) | `0,70` | `+0,006` | Deseo ↑ | `50` ticks (`12,5 h`) | `reset_autonomy_pressure()` $\rightarrow 0{,}30$ tras despertar | `PURSUE_ASPIRATION`, `INVESTIGATE_ATTRACTOR` |
| 7 | `recreation_need` ($R_{\text{rec}}$) | `0,40` | `+0,025` | Deseo ↑ | `24` ticks (`6,0 h`) | `satisfy_recreation(−0,58)` tras practicar hobby | `PURSUE_HOBBY` |
| 8 | `self_actualization` ($U_{\text{act}}$) | `0,45` | `+0,018` | Deseo ↑ | `31` ticks (`7,6 h`) | `satisfy_actualization(−0,40..0,55)` en HTN/aspiración | `PURSUE_ASPIRATION`, `EXECUTE_HTN_STEP` |
| 9 | `epistemic_hunger` ($H_{\text{ep}}$) | `0,35` | `+0,015` | Deseo ↑ | `43` ticks (`10,8 h`) | `satisfy_epistemic(−0,65)` al leer tratado (`−0,4·Δ` a $C$) | `STUDY_SELF_DIRECTED` |

Un detalle causal decisivo se encuentra en [`inject_surprise(anomaly_score)`](../../core/homeostasis.py#L63-L70): cuando el personaje sufre un contratiempo real (un temporal bloquea su ruta, escasea un insumo o falla una tarea), si `anomaly_score > 0,30`, el sistema no solo eleva la tensión ($\Delta \Sigma = +0{,}40\,s$), sino que **transfiere energía motivacional hacia la exploración y el aprendizaje** ($\Delta C = +0{,}25\,s$, $\Delta A_{\text{aut}} = +0{,}20\,s$, $\Delta H_{\text{ep}} = +0{,}22\,s$). Más aún, en `ExperientialLearningEngine.record_experience()` ([`experiential_learning.py`](../../core/experiential_learning.py#L128-L131)), un fallo laboral inyecta directamente $s = 0{,}55$ y un pulso adicional $\Delta H_{\text{ep}} = +0{,}28$, logrando que el fracaso empuje orgánicamente al NPC hacia la biblioteca (`STUDY_SELF_DIRECTED`).

### 2.2. Régimen Circadiano Diferenciado y Evidencia en Vivo a 72 Horas (`288` Ticks)

Aethelgard alberga **`180` NPCs de turno diurno** y **`25` NPCs de turno nocturno** (`shift_type == "nocturnal"`, incluyendo serenos, patrullas, fareros, astrónomos y vigías de mina). En [`UtilityGOAPPlanner.choose_action()`](../../core/autonomy_engine.py#L217-L227), ambos regímenes definen ventanas circadianas ortogonales que modulan suavemente las utilidades sin anular emergencias:

* **Turno diurno (`diurnal`):** reposo `22:00–06:00`, jornada laboral `07:00–13:00` y `15:00–18:00`, ventana social/almuerzo `13:00–15:00` y `19:00–22:00`, ventana de afición `17:00–20:00`.
* **Turno nocturno (`nocturnal`):** reposo diurno `06:00–14:00`, jornada nocturna `17:00–06:00`, ventana social `14:00–17:00`, ventana de afición `15:00–18:00`.

Para validar esta dinámica en condiciones reales, ejecutamos una simulación continua de **`72` horas (`288` ticks, `seed=42`)** con dos habitantes reales del Valle de Oakhaven hidratados simultáneamente: **`Valia`** (*Posadera y Tabernera Mayor*, turno diurno, afición *"Tocar el laúd junto a la lumbre al final del día"*) y **`Belisario`** (*Sargento de Patrulla Nocturna*, turno nocturno, afición *"Talla de piezas de ajedrez en hueso"*), inyectando una ventana de tormenta severa (`tormenta`) en el Día 2 entre las `10:00` y las `14:00` (ticks `136–151`). La **Figura 2** muestra las trayectorias completas tick a tick.

![Curvas circadianas reales en 72 horas para Valia diurna y Belisario nocturno](images/art04_fig02_curvas_circadianas_72h_diurno_vs_nocturno.svg)

*Figura 2. Evolución real tick a tick (`288` ticks = `72` horas) de cuatro pulsiones D2A (`energy`, `recreation_need`, `epistemic_hunger`, `self_actualization`) junto con la cinta de meta GOAP ganadora para `Valia` (Panel A, diurna) y `Belisario` (Panel B, nocturno). El Panel C desglosa el reparto exacto de metas en las 72 horas.*

Los hallazgos empíricos de la **Figura 2** confirman tres propiedades clave de la emergencia D2A:
1. **Activación espontánea del repertorio completo (`9/9` metas en `Valia`, `8/9` en `Belisario`):** sin ningún guion externo, `Valia` transita de forma fluida por las **9 metas** del sistema (`WORK_CRAFT` `84` ticks, `INVESTIGATE_ATTRACTOR` `83`, `REST_AT_HOME` `55`, `PURSUE_HOBBY` `19`, `SEEK_SHELTER` `17`, `PURSUE_ASPIRATION` `14`, `SOCIALIZE_LEISURE` `8`, `EXECUTE_HTN_STEP` `5` y `STUDY_SELF_DIRECTED` `3`). Cada vez que la curva rosa (`recreation_need`) o la curva morada (`self_actualization`) alcanzan un pico vespertino, disparan `PURSUE_HOBBY` o `PURSUE_ASPIRATION` y exhiben el clásico patrón en **diente de sierra homeostático** al descargarse tras la ejecución.
2. **Inversión circadiana exacta sin código duplicado:** `Belisario` patrulla durante toda la noche (`WORK_CRAFT` `150` ticks), duerme de `06:00` a `14:00` (`REST_AT_HOME` `81` ticks — franjas índigo desfasadas 8 horas respecto a `Valia`), socializa y talla piezas de ajedrez al despertar (`14:00–18:00`, `SOCIALIZE_LEISURE` `15`, `PURSUE_HOBBY` `11`, `PURSUE_ASPIRATION` `7`, `EXECUTE_HTN_STEP` `5`, `STUDY_SELF_DIRECTED` `2`). Al carecer de afinidad con los tres atractores estáticos activos del valle en esa ventana, no desperdicia ticks en `INVESTIGATE_ATTRACTOR` (`0` ticks frente a los `83` de `Valia`, cuyos valores de comunidad y posada resuenan directamente con la Asamblea en El Roble y la Feria de la Plaza Mayor).
3. **Interrupción causal sincronizada ante clima severo:** durante la tormenta del Día 2 (ticks `136–151`), tanto `Valia` (que estaba trabajando) como `Belisario` (que descansaba/se preparaba) conmutan de inmediato a `SEEK_SHELTER` (`17` ticks exactos cada uno, incluyendo el tick de salida/transición), demostrando precedencia de supervivencia física sobre las rutinas ordinarias.

---

## 3. Psique Profunda, Modelo Afectivo `PAD` y Atractores Narrativos

### 3.1. Singularidad Psicológica No Clonada y los 7 Arquetipos Fóbicos

Una crítica recurrente a las simulaciones multi-agente con LLM (*Generative Agents* [3], *1,000 People* [26]) es la homogeneización conductual: cuando se asigna una plantilla psíquica genérica a decenas de personajes, todos responden con las mismas preferencias y miedos. En Aethelgard v40, [`core/psyche.py`](../../core/psyche.py#L9-L51) modela cada mente mediante `PsycheProfile` (`dreams_and_hopes`, `existential_longing`, `rational_fears`, `irrational_phobias: List[PhobiaTrigger]`, `passions`, `aversiones`), y [`core/services/agent_brain_service.py`](../../core/services/agent_brain_service.py#L51-L160) hidrata a cada uno de los `205` habitantes preservando su **anhelo existencial único del catálogo** (p. ej. `Bruno`: *"Transmitir su levadura madre centenaria a su hijo antes de que las prisas comerciales destruyan el oficio"*; `Valia`: hacer de *El Roble* un refugio seguro) y asignando **7 arquetipos fóbicos diferenciados por oficio y bioma** (**Tabla 2**):

| # | Arquetipo Fóbico (`PhobiaTrigger`) | Oficios / Biomas | Detonantes léxicos (`keywords`) | Intensidad $I$ | Penalización GOAP ($-0{,}45\,I$) | Ejemplo en catálogo |
|---:|---|---|---|---:|---:|---|
| 1 | Claustrofobia por derrumbes subterráneos | Mineros, canteros, `cantera`, `subterraneo` | `derrumbe`, `encierro`, `oscuridad`, `claustrofobia` | `0,78` | **`−0,351`** | `Garret` (Picapedrero) |
| 2 | Aversión a naufragios y galernas en niebla | Pescadores, marinos, `costa`, `lago`, `isla`, `delta`, `fiordos` | `naufragio`, `ahogamiento`, `niebla`, `tormenta` | `0,74` | **`−0,333`** | `Sira` (Pescadora) |
| 3 | Pánico a incendios en el obrador | Posaderos, cocineros, panaderos, carpinteros | `incendio`, `fuego`, `llamas`, `ceniza` | `0,72` | **`−0,324`** | `Bruno`, `Valia` |
| 4 | Ansiedad aguda ante motines y saqueos | Tasadores, aduaneros, banqueros, mercaderes | `saqueo`, `motín`, `incendio`, `ruina` | `0,70` | **`−0,315`** | `Samira` (Mercader) |
| 5 | Terror a plagas y contaminación de remedios | Boticarios, curanderos, alquimistas, `pantano`, `selva` | `plaga`, `veneno`, `contagio`, `podredumbre` | `0,68` | **`−0,306`** | `Elena` (Boticaria) |
| 6 | Vértigo ante abismos y tormentas de altura | Montañeses, cazadores, astrónomos, `montana`, `canon`, `tundra` | `abismo`, `alturas`, `caida`, `tormenta` | `0,66` | **`−0,297`** | `Bjorn` (Cazador) |
| 7 | Sobresalto ante tormentas violentas y fuego | Resto de habitantes y oficios agrícolas | `tormenta`, `incendio`, `derrumbe` | `0,62` | **`−0,279`** | `Ronald` (Agricultor) |

Cada fobia actúa en **dos niveles ortogonales**: en el plano reactivo-somático (`System1Reactive`, Artículo 03), un estímulo verbal o ambiental que contenga sus palabras clave dispara sobresalto inmediato y FACS; en el plano espacial-estratégico (`UtilityGOAPPlanner`), penaliza de forma continua cualquier destino cuyo entorno evoque dichos detonantes (Sección 4.2).

### 3.2. Espacio Afectivo Tridimensional `PAD` e Inercia Emocional

Basado en el modelo clásico de psicología ambiental de Mehrabian y Russell [30], [`core/emotions.py`](../../core/emotions.py#L10-L92) representa el estado afectivo mediante `PADCoordinates` en $[-1, 1] \times [0, 1] \times [-1, 1]$: **Placer** ($P$, valencia hedónica), **Arousal** ($A$, activación fisiológica) y **Dominancia** ($D$, sensación de agencia y control). Cada `EmotionalState` distingue el temperamento basal $\mathbf{p}_{\text{base}}$ del estado instantáneo $\mathbf{p}(t)$, sujeto a:
* **Perturbaciones causales acotadas:** $\mathbf{p}(t^+) = \text{clamp}\bigl(\mathbf{p}(t) + \Delta \mathbf{p}\bigr)$ ante cada percepción, comida, fallo laboral, afición o transacción.
* **Inercia afectiva hacia la línea base:** `decay_towards_baseline(rate=0,15)` aplica una relajación exponencial $\mathbf{p} \leftarrow \mathbf{p} + 0{,}15\,(\mathbf{p}_{\text{base}} - \mathbf{p})$, mientras cada tick ordinario disipa activación en $\Delta A = -0{,}02\,\Delta t$ ([`core/agent.py`](../../core/agent.py#L406)).
* **Plasticidad permanente de agencia:** tras un despertar de autonomía (Sistema 2), `elevate_dominance_permanently(boost=0,50)` desplaza tanto $D_{\text{base}}$ (con tope `0,80`) como $D(t)$, reconfigurando de forma duradera el perfil conductual del NPC.
* **Clasificación en 9 estados afectivos discretos (`_derive_label()`):** particiona el espacio $(A, P, D)$ por tres bandas de activación ($A > 0{,}7$, $0{,}4 < A \le 0{,}7$, $A \le 0{,}4$) y signos de $P$ y $D$ (desde *"Pánico / Alarma extrema"* o *"Ira / Agresividad defensiva"* hasta *"Serenidad / Orgullo artesanal"*).

### 3.3. Campos de Potencial Narrativo (`NarrativeFieldManager`)

Para permitir que eventos macroscópicos del mundo (una feria, una puerta rúnica descubierta en la cantera, una ley polémica o un festival estacional) atraigan orgánicamente a los NPCs sin ordenarles por guion que acudan, [`core/narrative_attractors.py`](../../core/narrative_attractors.py#L10-L166) implementa **Campos de Potencial Narrativo** (`3` atractores estáticos iniciales + hasta `10` atractores dinámicos con caducidad `expires_at_tick`). Para cada atractor activo $\alpha$ con intensidad $I_\alpha \in [0{,}2, 1{,}0]$ y etiquetas temáticas $T_\alpha$, la resonancia subjetiva sobre el agente $i$ (cuyo perfil léxico $B_i$ concatena pasiones, sueños, valores nucleares, rol y nombre) se define en [`evaluate_resonance()`](../../core/narrative_attractors.py#L133-L166) como:

$$\text{rel}(i, \alpha) = \frac{\bigl|\{\tau \in T_\alpha : \tau \in B_i\}\bigr|}{\max\bigl(1,\, |T_\alpha|\bigr)}, \qquad \text{Res}(i, \alpha) = 0{,}55\,\text{rel}(i, \alpha) + 0{,}30\,I_\alpha + 0{,}15\,C_i$$

Solo los atractores que superan el umbral $\text{Res}(i, \alpha) > 0{,}20$ entran en la competencia de utilidades de `INVESTIGATE_ATTRACTOR`, garantizando que un evento económico atraiga a mercaderes y posaderas mientras un hallazgo subterráneo atrae a canteros, guardias y eruditos.

---

## 4. Planificador de Utilidad Competitiva (`UtilityGOAPPlanner`): Formulación Matemática de las 9 Metas y Aversión Fóbica Causal

### 4.1. Formulación Exacta de las 9 Funciones de Utilidad

Inspirado en los fundamentos clásicos de GOAP de Orkin [27] y la matemática conductual de Utility AI de Mark [28], [`UtilityGOAPPlanner.choose_action()`](../../core/autonomy_engine.py#L155-L373) sustituye los árboles de decisión binarios por la maximización simultánea sobre un conjunto $\mathcal{G} = \{g_1, \dots, g_9\}$ de nueve metas competitivas:

$$g^*(i, t) = \arg\max_{g \in \mathcal{G}} \tilde{U}_g(i, t)$$

Denotemos por $w_{\text{rest}}, w_{\text{work}}, w_{\text{soc}}, w_{\text{hob}} \in \{0, 1\}$ los indicadores de ventana circadiana (diurna o nocturna), por $w_{\text{sev}} = \mathbb{I}[\text{clima} \in \{\text{tormenta}, \text{nieve}, \text{viento\_fuerte}\}]$ el indicador de clima severo, por $u_{\text{aut}} \in \{0, 1\}$ el estado `autonomy_unlocked`, por $m_i$ las Monedas de Plata (`silver_coins`) y por $e_{\text{storm}} \in \{0, 1\}$ la presencia en el almacén bi-temporal de una lección `leccion_experiencial*` relacionada con temporales o refugio. Las **nueve utilidades brutas** $U_g(i, t)$ implementadas exactamente en [`core/autonomy_engine.py`](../../core/autonomy_engine.py#L233-L346) son:

1. **Descanso en el hogar (`REST_AT_HOME`, L234–238):**
   $$U_{\text{rest}} = \min\Bigl(1{,}25,\; 0{,}78\,(1 - E) + (0{,}45\,w_{\text{rest}} + 0{,}04\,(1 - w_{\text{rest}})) + 0{,}10\,\mathbb{I}[A < 0{,}25]\Bigr)$$

2. **Oficio y producción artesanal (`WORK_CRAFT`, L241–247):**
   $$P_{\text{econ}}(m_i) = \begin{cases} 0{,}35 & m_i < 15 \\ 0{,}15 & 15 \le m_i < 35 \\ 0{,}05 & m_i \ge 35 \end{cases}, \qquad U_{\text{work}} = \Bigl[(0{,}56\,w_{\text{work}} + 0{,}10\,(1 - w_{\text{work}})) + P_{\text{econ}}(m_i) + 0{,}14\,E\Bigr] \cdot \gamma_{\text{work}}$$
   donde la amortiguación nocturna por agotamiento es $\gamma_{\text{work}} = 0{,}35$ si $w_{\text{rest}} = 1 \land E < 0{,}45$ (y `1,0` en caso contrario).

3. **Socialización y sustento (`SOCIALIZE_LEISURE`, L250–257):**
   $$U_{\text{soc}} = \Bigl[0{,}50\,(1 - S_{\text{soc}}) + 0{,}45\,\max(0,\, 0{,}70 - N_{\text{sust}}) + (0{,}36\,w_{\text{soc}} + 0{,}06\,(1 - w_{\text{soc}}))\Bigr] \cdot (0{,}25\,w_{\text{rest}} + (1 - w_{\text{rest}}))$$

4. **Refugio causal bajo temporal (`SEEK_SHELTER`, L260–266):**
   $$U_{\text{shel}} = \begin{cases} 0{,}78 & \text{si } w_{\text{sev}} = 1 \land w_{\text{rest}} = 1 \\ 0{,}92 + 0{,}14\,e_{\text{storm}} & \text{si } w_{\text{sev}} = 1 \land w_{\text{rest}} = 0 \\ 0{,}02 & \text{si } w_{\text{sev}} = 0 \end{cases}$$
   Nótese el **acoplamiento directo con `ExpeL`/`Reflexion`**: un agente sin experiencia previa puntúa `0,920` bajo tormenta diurna, pero tras sufrir un contratiempo climático y destilar su regla experiencial, su utilidad asciende a **`1,060`** (`+0,140`), prevaleciendo incluso frente a picos extremos de estudio (`1,013`) o planes HTN (`0,988`).

5. **Investigación de atractor narrativo (`INVESTIGATE_ATTRACTOR`, L269–286):**
   Si existe un atractor resonante principal $\alpha^*$ con sala válida,
   $$U_{\text{attr}} = \bigl(0{,}52\,\text{Res}(i, \alpha^*) + 0{,}28\,C + 0{,}14\,A_{\text{aut}} + 0{,}28\,u_{\text{aut}}\bigr) \cdot \gamma_{\text{attr}}$$
   con $\gamma_{\text{attr}} = 0{,}40$ si $w_{\text{rest}} = 1 \land E < 0{,}35$ (y $U_{\text{attr}} = 0{,}04$ si no hay atractor resonante).

6. **Ejecución de paso del plan jerárquico (`EXECUTE_HTN_STEP`, L289–303):**
   Si el plan activo tiene `status == "active"` y una acción atómica con destino válido,
   $$U_{\text{htn}} = \bigl((0{,}78\,u_{\text{aut}} + 0{,}56\,(1 - u_{\text{aut}})) + 0{,}14\,C + 0{,}12\,U_{\text{act}}\bigr) \cdot \gamma_{\text{htn}}$$
   donde $\gamma_{\text{htn}} = 0{,}35$ si $w_{\text{rest}} = 1 \lor E < 0{,}28 \lor w_{\text{sev}} = 1$.

7. **Práctica de afición personal (`PURSUE_HOBBY`, L306–314):**
   $$U_{\text{hob}} = \bigl(0{,}72\,R_{\text{rec}} + (0{,}24\,w_{\text{hob}} + 0{,}04\,(1 - w_{\text{hob}})) + 0{,}15\,\mathbb{I}[P < 0{,}10]\bigr) \cdot \gamma_{\text{hob}}$$
   con $\gamma_{\text{hob}} = 0{,}25$ si $w_{\text{rest}} = 1 \lor w_{\text{sev}} = 1 \lor E < 0{,}25$. El término $+0{,}15\,\mathbb{I}[P < 0{,}10]$ implementa **autorregulación hedónica**: un NPC abatido busca activamente su afición (tocar el laúd, botánica, pescar, tallar) para recuperar el ánimo.

8. **Persecución de anhelos vitales (`PURSUE_ASPIRATION`, L317–325):**
   $$U_{\text{asp}} = \bigl(0{,}68\,U_{\text{act}} + 0{,}18\,A_{\text{aut}} + 0{,}18\,u_{\text{aut}}\bigr) \cdot \gamma_{\text{asp}}$$
   con $\gamma_{\text{asp}} = 0{,}28$ si $w_{\text{rest}} = 1 \lor E < 0{,}30 \lor w_{\text{sev}} = 1$.

9. **Estudio autodirigido de tratados (`STUDY_SELF_DIRECTED`, L328–346):**
   Si `select_book_for_npc()` encuentra un tratado no leído con afinidad temática estricta (`score > 0`),
   $$U_{\text{study}} = \bigl(0{,}72\,H_{\text{ep}} + 0{,}24\,C + 0{,}12\,u_{\text{aut}}\bigr) \cdot \gamma_{\text{study}}$$
   con $\gamma_{\text{study}} = 0{,}25$ si $w_{\text{rest}} = 1 \lor E < 0{,}30 \lor w_{\text{sev}} = 1$ (y `0,000` si no existen tratados relevantes sin leer).

Además, la resolución de destinos temáticos para aficiones (`HOBBY_SPOT_KEYWORDS`, 6 familias semánticas) y aspiraciones (`resolve_aspiration_location()`, 3 ejes: libertad/exploración, saber/misterio y comunidad/justicia) está acelerada mediante cachés de clase acotadas (`_hobby_loc_cache`, `_aspiration_loc_cache`, `_MAX_LOC_CACHE = 4096`) que evitan búsquedas de cadenas repetitivas en cada tick.

### 4.2. Penalización Fóbica Continua e Inversión Causal de Metas

Antes de ejecutar $\arg\max$, [`compute_phobia_penalty()`](../../core/autonomy_engine.py#L118-L153) expande semánticamente cada destino candidato según cuatro familias ambientales (p. ej. `volcan/forja/horno` $\mapsto$ `fuego incendio calor lava`; `mina/socavon/caverna` $\mapsto$ `derrumbe oscuridad encierro claustrofobia`; `montana/mirador/atalaya` $\mapsto$ `alturas abismo caida tormenta`; `lago/pantano/isla/puerto` $\mapsto$ `agua ahogamiento niebla naufragio`) y sustrae la mayor penalización fóbica activada sobre toda meta no esencial ($g \notin \{\text{REST\_AT\_HOME}, \text{SEEK\_SHELTER}\}$):

$$\tilde{U}_g(i, t) = \max\Bigl(0{,}01,\; U_g(i, t) - \max_{\phi \in \Phi_i,\, \text{match}(\phi, \text{loc}_g, \text{clima})} 0{,}45\,I_\phi\Bigr)$$

La **Figura 3** integra la evaluación exacta en vivo del mapa de calor `7 escenarios × 9 metas` sobre `Valia` junto con el ranking cuantitativo de los `7` arquetipos fóbicos y nuestro experimento causal de inversión de meta y destino.

![Matriz de utilidades GOAP 9 metas por 7 escenarios y experimento causal de aversión fóbica](images/art04_fig03_matriz_utilidad_9_metas_y_fobias.svg)

*Figura 3. Panel A: matriz exacta de utilidades `UtilityGOAPPlanner` de las 9 metas competitivas bajo 7 estados canónicos de `Valia` (destacando el salto `0,920 → 1,060` por refuerzo `ExpeL` bajo tormenta). Panel B: penalización causal `−0,45 · I` de los 7 arquetipos fóbicos del catálogo. Panel C: experimento ceteris paribus con y sin fobia sobre `Garret`, `Bruno` y `Sira`.*

Los tres casos experimentales del Panel C de la **Figura 3** ilustran la superioridad de modelar el miedo como un **término continuo en el espacio de utilidades** frente a una prohibición booleana rígida:
* **`Garret` (Picapedrero, claustrofobia $I = 0{,}78$, penalización `−0,351`):** a las `17:00 h` con recreación moderada (`0,68`), sin fobia acudiría a `mina_socavon_norte` (`WORK_CRAFT = 0,819`); al activar su fobia real, la utilidad de la mina se desploma a **`0,468`** y el planificador **invierte causalmente meta y destino**, desplazándolo a `taller_carpinteria_valle` (`PURSUE_HOBBY`).
* **`Bruno` (Maestro Panadero, pánico a incendios $I = 0{,}72$, penalización `−0,324`):** si su labor se situase en `gran_fundicion_volcan`, su utilidad laboral cae de `0,822 → 0,498`, provocando un desvío causal inmediato hacia `santuario_arbol_antiguo` (`PURSUE_HOBBY`, su afición de botánica silvestre).
* **`Sira` (Pescadora, aversión a naufragios/niebla $I = 0{,}74$, penalización `−0,333`):** en `lago_muelle` bajo `niebla` a las `10:00 h` (plena jornada laboral, fuera de ventana recreativa), su utilidad cae severamente (`0,819 → 0,486`), pero en ausencia de alternativas competitivas suficientes durante la mañana **persiste con tensión en su sustento** —un realismo psicológico imposible con reglas duras de tipo `if phobia: forbid()`.

---

## 5. Planificación Jerárquica de Tareas (`HTN`), Auto-Currículo Estilo *Voyager* y Recuperación Reflexiva ante Fallos

Mientras `UtilityGOAPPlanner` resuelve la decisión táctica tick a tick, los proyectos vitales multi-paso (como consolidar una red gremial, investigar rumores o preservar un oficio tradicional) exigen continuidad estructurada entre varias salas. Basado en la teoría formal de redes jerárquicas de tareas *SHOP2* de Nau et al. [29] y el bucle de auto-currículo abierto de *Voyager* [4], [`core/planner.py`](../../core/planner.py#L11-L229) implementa una jerarquía de tres niveles: `HierarchicalPlan` $\rightarrow$ `Milestone` $\rightarrow$ `AtomicAction` (`physical_use`, `talk`, `move`, `observe`, `acquire`, `prepare`).

### 5.1. Generación Orgánica, Cooldown Anti-Bucle y Ciclo de Vida

En [`AutonomousSimulationEngine._determine_target_location()`](../../core/autonomous_simulation.py#L198-L217), un agente hidratado genera automáticamente un plan ejecutable cuando no posee uno activo y cumple cualquiera de dos condiciones: haber despertado su autonomía (`autonomy_unlocked == True`) o alcanzar un nivel alto de autorrealización ($U_{\text{act}} \ge 0{,}68$). `AutoCurriculum.generate_plan_from_existential_dream()` instancia tres arquetipos de plan adaptados al rol y al anhelo real del personaje (`Propósito Autónomo`, `Patrimonio Artesanal` y `Meta Vital`), anclados siempre a salas existentes del mapa (`workplace_id`, `leisure_spot_id`, `plaza_valle`, `academia_gramatica`).

Una lección de ingeniería crítica descubierta durante nuestras simulaciones multi-semana fue el **síndrome del bucle HTN infinito**: sin período refractario, un agente completaba su plan en 24 horas y generaba inmediatamente el mismo plan al día siguiente, inflando sus memorias y estadísticas artificialmente. Aethelgard v40 introduce un **cooldown longitudinal de `480` ticks (`5` días completos)** controlado mediante `_last_htn_completed_tick` ([`autonomous_simulation.py`](../../core/autonomous_simulation.py#L203-L206)). Como confirmamos en la simulación continua de `30` días (Sección 8), `Valia` completa exactamente **`6` planes HTN en `30` días** ($30 / 5 = 6$), eliminando toda deriva cíclica.

### 5.2. Adaptación Reflexiva ante Fallos (`on_task_failure()`)

Cuando una `AtomicAction` falla en ejecución debido a un obstáculo físico, climático o económico, `DualSystemNPC.handle_task_failure()` ([`core/agent.py`](../../core/agent.py#L359-L370)) delega en [`AutoCurriculum.on_task_failure()`](../../core/planner.py#L188-L229), ejecutando cuatro transformaciones atómicas:
1. Registra el fracaso en `failure_history` (ventana acotada a las últimas `100` incidencias).
2. Graba una memoria episódica negativa de alta saliencia (`importance = 0,88`, `valence = −0,35`, `provenance = "direct_experience"`) en el córtex del agente.
3. Restablece `failed_action.failed = False` para preservar la meta original en lugar de abandonarla.
4. **Inserta en el índice `0`** del hito activo (`cur_ms.actions.insert(0, correction_action)`) una nueva acción atómica `corr_{id}_{n}` de tipo `"prepare"` orientada a resolver específicamente la causa del bloqueo antes de reintentar el paso fallido.

El **Diagrama 2** formaliza la máquina de estados completa del ciclo HTN y su recuperación ante fallos:

```mermaid
stateDiagram-v2
    [*] --> Idle: Sin plan activo
    Idle --> Active: autonomy_unlocked o self_actualization >= 0.68\n(y delta_tick >= 480 desde último plan)
    Active --> ExecutingAction: UtilityGOAP selecciona EXECUTE_HTN_STEP
    ExecutingAction --> MilestoneCheck: complete_current_action() OK\n(+0.40 actualization, +0.20 P, +0.15 D)
    ExecutingAction --> AdaptingFailure: Obstáculo físico / climático / stock\non_task_failure(act, reason)
    AdaptingFailure --> Active: Registra memoria (imp=0.88)\nInserta corr_* en cur_ms.actions[0]\nRestaura act.failed = False
    MilestoneCheck --> Active: Quedan acciones o hitos pendientes
    MilestoneCheck --> Completed: Todos los hitos completados\ncompleted_goals_count += 1
    Completed --> Cooldown480: Registra _last_htn_completed_tick = cur_tick
    Cooldown480 --> Idle: Transcurridos 480 ticks (5 días)
```

*Diagrama 2. Máquina de estados de `AutoCurriculum` y `HierarchicalPlan` en [`core/planner.py`](../../core/planner.py#L46-L229), incluyendo la inserción dinámica de subtareas correctivas y el enfriamiento longitudinal de 5 días.*

En la traza viva ejecutada sobre **`Bruno`** (*Patrimonio Artesanal: Transmitir su levadura madre centenaria*, Panel A de la **Figura 4**), la acción `act_p1` (*Revisar el cultivo de masa madre y horno en `tahona_mostrador`*) se completa con éxito; al inyectar en `act_p2` el bloqueo *"Camino bloqueado por temporal en el paso de Tierras Altas"*, el planificador inyecta automáticamente `corr_act_p2_1`, el agente resuelve primero la mitigación, reintenta `act_p2` en `plaza_valle`, cierra el hito `ms_pan_1` y avanza hacia `ms_pan_2` (`act_p3` en `taberna_el_roble` y `act_p4` en `tahona_mostrador`). En el benchmark formal `HTN_Curriculum_Adaptation`, los **`5/5` obstáculos inyectados (`100 %`)** se recuperan de forma determinista.

---

## 6. Aprendizaje Experiencial No Paramétrico (`ExpeL` y `Reflexion`) y su Bucle de Retroalimentación

Modificar los pesos de un LLM mediante *fine-tuning* para cada experiencia individual de cada uno de los `205` NPCs es impracticable en coste, memoria e interferencia catastrófica. En su lugar, Aethelgard v40 adopta el paradigma de **aprendizaje experiencial no paramétrico** inaugurado por *Reflexion* (Shinn et al., NeurIPS 2023 [6]) y *ExpeL* (Zhao et al., AAAI 2024 [5]), implementado en [`core/experiential_learning.py`](../../core/experiential_learning.py#L16-L217).

### 6.1. Dos Regímenes Complementarios: Fracaso (`Reflexion`) vs. Práctica Acumulada (`ExpeL`)

Cada vez que un agente ejecuta su oficio (`WORK_CRAFT`), afronta un corte climático en ruta o completa una producción artesanal, `ExperientialLearningEngine.record_experience()` graba la trayectoria episódica en el córtex y activa dos ramas diferenciadas:

1. **Rama `Reflexion` (cuando `outcome_success == False`, L92–132):**
   * **Guardián anti-explosión ONNX (cooldown de `96` ticks = `24 h` por dominio):** si un temporal o una escasez persiste varios ticks consecutivos, `is_repeat_failure = (current_tick - last_ref_tick) < 96` evita recalcular embeddings neuronales y duplicar reflexiones (`lazy_embed=True`, devuelve `reflexion_cooldown_skipped`), limitándose a modular `inject_surprise(0,30)`.
   * **Destilación estructurada:** si el Enrutador Dual local está activo, envía la tarea `expel_reflection` al modelo rápido (`lfm3-1.7b`, `max_tokens = 110`, JSON `{"lesson": "..."}`); en modo determinista o ante fallo de red, sintetiza una regla causal contextualizada en cuatro categorías (temporal/refugio, escasez/insolvencia, técnica/tratado o preparación general).
   * **Acoplamiento al motor de deseos:** dispara `inject_surprise(0,55)` y eleva **`epistemic_hunger += 0,28`**, convirtiendo un contratiempo práctico en motivación real para estudiar.

2. **Rama `ExpeL` (cuando `outcome_success == True`, L134–173):**
   * **Contador $O(1)$ de trayectorias por dominio:** `_exp_success_counts[domain]` evita escanear `cortex.items` en cada tick.
   * **Hitos espaciados `(2, 5, 10, 20)` sesiones:** solo destila un *insight* de maestría práctica en dichos umbrales logarítmicos, evitando saturar la memoria episódica con elogios repetitivos tras cada jornada.
   * **Incremento de maestría estrictamente dirigido (`+0,04`):** en lugar de premiar todas las habilidades del NPC indistintamente, localiza la habilidad practicada por `skill_id` exacto (o máxima coincidencia léxica de tokens $>3$ caracteres entre actividad y `name/category/produced_item_name`), elevando únicamente `target_sk.mastery_level = min(1,0, m + 0,04)`.

3. **Consolidación en 3 estructuras de memoria sin fuga de hitos protegidos (L174–210):**
   * Aserta la regla como hecho bi-temporal `leccion_experiencial:<dominio>` con `confidence = 0,92` (que `UtilityGOAPPlanner` consulta en cada tick para activar el bono `+0,14` de `SEEK_SHELTER`).
   * **Rotación de *protected_landmark* único por dominio:** desprotege las reflexiones `ExpeL` antiguas del mismo dominio antes de marcar la nueva con `protected_landmark = True`, garantizando que la poda nocturna pueda retirar versiones obsoletas sin olvidar jamás la regla vigente.
   * Reescribe el bloque `<scratchpad>` de `CoreMemory` con la lección recién destilada para que esté disponible de inmediato en el próximo diálogo del personaje.

La **Figura 4** muestra conjuntamente la traza real de recuperación HTN de `Bruno`, la arquitectura de reglas `ExpeL`/`Reflexion` y el contraste cuantitativo de calidad lingüística medido en la simulación pareada a `90` días (**Run 2**, Artículo 03).

![Traza HTN de recuperación de Bruno, ciclo ExpeL/Reflexion y comparativa Run 2 a 90 días](images/art04_fig04_htn_recuperacion_y_expel_reflexion.svg)

*Figura 4. Panel A: árbol real de ejecución y adaptación reflexiva de `Bruno` (`HTN_Curriculum_Adaptation = 5/5 PASS`). Panel B: mecánica de cooldown, hitos espaciados y cita verbatim generada por `lfm3-1.7b` en el Día 30 de Run 2 (`7,65 s`). Panel C: impacto del Enrutador Dual Local frente al respaldo heurístico en la riqueza léxica (`TTR`) y diversidad inter-episodios (*distancia de Jaccard*) de `Dreaming` y `ExpeL` a lo largo de `90` días.*

Como cuantifica el Panel C de la **Figura 4** (extraído de [`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`](../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json)), las reglas deterministas mantienen el `100 %` de la causalidad operativa (`SEEK_SHELTER 0,920 → 1,060`, `TTR = 0,596`, `Jaccard = 0,776`), mientras activar el Enrutador Dual Local (`gemma-4-e2b` para `Dreaming` + `lfm3-1.7b` para `ExpeL`) eleva `ExpeL` a `TTR = 0,713` (`1,20×`) y `Jaccard = 0,895` (`1,15×`), y transforma radicalmente la síntesis nocturna `Dreaming` multiplicando su riqueza léxica **`4,26×`** (`0,122 → 0,521`) y su diversidad inter-noches **`44,2×`** (`0,019 → 0,839`). La **Tabla 2b** ilustra esta brecha cualitativa con salidas reales verbatim de la corrida pareada a 90 días:

| Subsistema y Día | Motor Determinista (Sin LLM · `0 tok`) | Enrutador Dual Local (`Gemma 4 E2B` + `LFM3 1.7B`) |
|---|---|---|
| **ExpeL / Reflexion (Día 30)** | *"Reservar margen de Monedas de Plata y reponer insumos críticos antes de iniciar Gestión de Taberna El Roble."* | *"Siempre verifica la disponibilidad de leña seca antes de iniciar el fuego para evitar interrupciones en la lumbre del fogón."* (`lfm3-1.7b`, `7,65 s`) |
| **Dreaming Nocturno (Día 15)** | *"Consolidación nocturna (T-1510) sobre Aventurero, Bruno, Malcor: tras 5 vivencias relevantes (...), estos episodios invitan a observar con atención."* | *"La interacción con Malcor reforzó la necesidad de establecer límites firmes respecto a transacciones, mientras que las conversaciones con Bruno y el propósito personal apuntan a una búsqueda activa de conocimiento y un deseo de crear un espacio seguro."* (`gemma-4-e2b`, `14,54 s`) |
| **Dreaming Nocturno (Día 45)** | Plantilla estructural recurrente (`Jaccard = 0,019` entre noches consecutivas) | *"La persistencia en la maestría artesanal (estofado, forja) se vincula con la búsqueda de paz y calma, reflejada en las referencias a hierbas y rituales."* (`gemma-4-e2b`, `11,50 s`, `Jaccard = 0,839`) |

---

## 7. Bucle Cerrado Epistémico–Económico: Estudio Autodirigido, Ingesta en 4 Capas y Maestría Anti-Inflación

Uno de los mayores retos en simuladores de mundos vivos es cerrar la brecha entre **lo que un agente aprende** y **lo que cambia físicamente en la economía del mundo**. En muchos sistemas basados en LLM, un NPC puede «leer un libro» y comentar su contenido en el chat, pero su inventario, su oficio y los precios del mercado permanecen inalterados. Aethelgard v40 cierra completamente este ciclo acoplando cinco módulos (`world_books.py`, `knowledge_ingestion.py`, `skill_library.py`, `emergent_economy.py` y `resource_market.py`).

### 7.1. Catálogo de Tratados Físicos y Especialización Temática Estricta

[`core/world_books.py`](../../core/world_books.py#L22-L163) sitúa **`8` tratados técnicos y filosóficos** en tres edificios reales del mundo (`academia_gramatica`, `observatorio_astral_bosque` y `templo_del_alba`), resumidos en la **Tabla 3**:

| `book_id` | Título del Tratado | Autor | Categoría | Ubicación Física | Producto / Habilidad Derivada |
|---|---|---|---|---|---|
| `book_alta_cocina` | *Compendio de Alta Cocina de Aethelgard* | Maestro Gaston de Sylvia | `cocina` | `academia_gramatica` | *Estofado Especiado de Ciervo del Bosque* |
| `book_masa_madre` | *Tratado de Masas Madres y Panes de Centeno* | Maestra Helga de Oakhaven | `panaderia` | `academia_gramatica` | *Hogaza Especiada de Centeno y Miel* |
| `book_forja_templada` | *Manual del Acero Templado y Forja Fina* | Maestro Borin de Peña Gris | `forja` | `academia_gramatica` | *Forja de Cuchillo de Acero Templado* |
| `book_alquimia_lirios` | *Herbología Aplicada del Lago Espejo* | Erudita Fiona Lindqvist | `alquimia` | `observatorio_astral_bosque` | *Elixir Reconstituyente de Lirios del Lago* |
| `book_cerveza_abadia` | *Arte de la Malta Tostada y Cervezas de Abadía* | Hermano Herminio del Roble | `cocina` | `academia_gramatica` | *Cerveza Negra de Malta Tostada y Enebro* |
| `book_carpinteria_noble` | *Tratado de Ebanistería y Talla en Roble* | Maestro Lucas de Sombraverde | `carpinteria` | `academia_gramatica` | *Arcón Tallado de Roble Sellado* |
| `book_comercio_justo` | *Código de Pesas, Contratos y Comercio Honesto* | Cámara Gremial de Bahiagris | `leyes` | `academia_gramatica` | *Auditoría de Contratos y Balanza Gremial* |
| `book_filosofia_voluntad` | *Meditaciones sobre la Voluntad y la Memoria Viva* | Maestro Aldous del Valle | `filosofia` | `templo_del_alba` | Principios de reflexión y comunidad |

Para impedir derivas absurdas (p. ej. que una cocinera lea un tratado de forja o que un panadero estudie ebanistería), [`select_book_for_npc()`](../../core/world_books.py#L133-L163) exige **afinidad positiva estricta (`score > 0`)**: cada coincidencia entre `book.role_keywords` y el perfil compuesto `{role} {hobby} {dreams_text}` suma `+2` puntos, mientras que los tratados transversales (`filosofia`, `leyes`) solo aportan `+1` punto ante intereses explícitos de lectura, justicia o comercio (verificado en el Benchmark `#13`: `book_specialization_strict = True`).

### 7.2. De la Lectura al Mercado y Producción Autónoma

El **Diagrama 3** traza la secuencia completa desde el impulso epistémico hasta la transacción comercial con el jugador a `0` tokens:

```mermaid
sequenceDiagram
    autonumber
    participant D as HomeostaticDrive (Tressa)
    participant G as UtilityGOAPPlanner
    participant S as AutonomousSimulationEngine
    participant K as KnowledgeIngestionEngine (4 Capas)
    participant M as CityResourceMarket
    participant F as FastDecisionGate (0 tok)
    participant N as SleepTimeDreamingEngine

    D->>G: epistemic_hunger=0.98, curiosity=0.88
    G-->>S: WINNER = STUDY_SELF_DIRECTED (1.013) -> academia_gramatica
    S->>S: Desplazamiento físico hacia Academia y Aula del Valle
    S->>K: ingest_treatise_and_update_offer("Compendio de Alta Cocina")
    K->>K: Capa 1: BiTemporal FACTS + EntityGraph<br/>Capa 2: ExecutableSkill (mastery=0.300)<br/>Capa 3: archival_documents[doc_coc_*]<br/>Capa 4: CoreMemory <skills>/<active_task>
    K->>M: register_artisan_product(base=6.0 MP, stock=4.0, producer=Tressa)
    S->>D: satisfy_epistemic(-0.65) -> 0.375, PAD(+0.28 P, +0.15 D)
    Note over F,M: El jugador pregunta "¿qué vendes hoy?" y compra 2 uds
    F-->>M: QUERY_COMMERCIAL_OFFER (0 tokens, <0.2 ms) + execute_player_trade
    M-->>S: stock cae a 2.0 uds (< umbral 6.0) + acredita plata neta a Tressa
    S->>M: EmergentEconomyEngine.execute_npc_autonomous_production(+2 uds -> 4.0)
    S->>K: skill.execute_procedural_task() + ExpeL hitos (2, 5, 10)
    Note over N: Al caer la noche en su residencia
    N->>K: Consolidación sináptica (+0.08 si practicado, 0.00 si sin práctica)
```

*Diagrama 3. Secuencia causal de extremo a extremo que convierte una pulsión interna de aprendizaje en capital real, oferta dinámica en `CityResourceMarket` y especialización procedimental consolidada durante el sueño.*

### 7.3. Experimento Empírico a 12 Días y Prueba del Guardia Anti-Inflación

Para verificar cuantitativamente tanto el rendimiento económico como la disciplina del aprendizaje procedimental, ejecutamos un experimento controlado de **`12` días sobre `Tressa`**:
1. Impulsada por `epistemic_hunger = 0,98`, `Tressa` selecciona `STUDY_SELF_DIRECTED`, se desplaza a `academia_gramatica`, lee *Compendio de Alta Cocina de Aethelgard* (reduciendo su hambre epistémica a `0,375`), compila `skill_estofado_especiado_de_ci` (`mastery = 0,300`) y registra `artesania_estofado_especiado_de_ciervo_del_bos` en `CityResourceMarket` a `6,0 MP` (`stock = 4,0`).
2. Como **control experimental**, le proporcionamos también el tratado *Arte de la Malta Tostada y Cervezas de Abadía* (*Cerveza Negra de Malta Tostada y Enebro*, igualmente con `mastery = 0,300` y `stock = 4,0`).
3. Durante los `12` días siguientes, el mercado demanda exclusivamente el *Estofado de Ciervo* (`2` uds/día), lo que dispara reposiciones autónomas (`execute_npc_autonomous_production()`), sesiones `ExpeL` y ciclos nocturnos `Dreaming`; por el contrario, la *Cerveza Negra* recibe un único lote inicial el Día 1 (al subir de `4,0 → 6,0` uds, alcanzando el techo de oferta de `6,0` en [`core/emergent_economy.py`](../../core/emergent_economy.py#L175)) y **no vuelve a demandarse ni practicarse jamás** en los `11` días restantes.

La ecuación de progreso de maestría combina tres contribuciones verificables: práctica física directa con rendimientos decrecientes ([`memory/skill_library.py`](../../memory/skill_library.py#L88-L89)), hitos `ExpeL` ([`core/experiential_learning.py`](../../core/experiential_learning.py#L172)) y ensayo sináptico nocturno condicionado a práctica real ([`memory/dreaming.py`](../../memory/dreaming.py#L247-L256)):

$$m_{t+1} = \min\Bigl(1{,}0,\; m_t + 0{,}05\,(1 - m_t)\,\mathbb{I}[\text{lote}] + 0{,}04\,\mathbb{I}[n_p \in \{2,5,10,20\}] + \Delta_{\text{sleep}}\Bigr)$$

$$\Delta_{\text{sleep}} = \begin{cases} 0{,}08 & \text{si } m < 0{,}98 \land n_p > n_{\text{last\_sleep}} \\ 0{,}05 & \text{si } m \le 0{,}45 \land n_{\text{last\_sleep}} = -1 \text{ (estudio inicial)} \\ 0{,}00 & \text{en cualquier otro caso (guardia anti-inflación)} \end{cases}$$

La **Figura 5** muestra la evolución exacta de ambas curvas de maestría y del capital neto de `Tressa`.

![Bucle estudio autodirigido a mercado y curva de maestría con guardia anti-inflación](images/art04_fig05_bucle_estudio_tratado_mercado_maestria.svg)

*Figura 5. Franja superior: tubería causal en 6 pasos verificada sobre `Tressa`. Panel A: progresión real a 12 días de la habilidad practicada (`0,300 → 1,000`, con saltos `ExpeL` en los días 2, 5 y 10) frente al control sin demanda (`Cerveza Negra`, plana en `0,415` desde el Día 1 al Día 12). Panel B: acumulación de capital de `Tressa` (`25,0 → 194,32 MP`, `7,77×`) manteniendo el stock estable en `4,0 uds`.*

Los datos confirman dos invariantes críticas: (1) la habilidad demandada progresa de forma suave y creíble (`0,300 → 0,415 → 0,564 [ExpeL #2] → 0,666 → 0,763 → 0,895 [ExpeL #5] → 0,980 → 0,981..0,983 → 1,000 [ExpeL #10]`), generando **`+169,32 MP`** netos para `Tressa`; y (2) la habilidad sin demanda permanece **estrictamente congelada en `0,415`** a través de **`11` noches consecutivas de sueño**, eliminando la patología clásica de los simuladores donde los NPCs se convierten en maestros absolutos simplemente durmiendo sin ejercer el oficio.

---

## 8. Computación en Reposo y Consolidación Sináptica Nocturna (`SleepTimeDreamingEngine`)

En el cerebro biológico, el sueño no es un estado ocioso, sino una ventana de consolidación hipocampo-neocortical y poda sináptica. Inspirado directamente en el concepto de *Sleep-Time Compute & Dreaming* de *Letta* [16], el ciclo de vida de consolidación y poda de *Mem0* [22], la arquitectura bio-inspirada de *Supermemory* [18], el decaimiento adaptativo de *MemoryLayer* [34] y la curva de olvido de Ebbinghaus [31], [`SleepTimeDreamingEngine.execute_sleep_dreaming_cycle()`](../../memory/dreaming.py#L36-L304) se dispara automáticamente una vez al día simulado cuando un agente hidratado descansa en su hogar dentro de su ventana circadiana (`23:00–05:59` diurno, `06:00–13:59` nocturno; [`autonomous_simulation.py`](../../core/autonomous_simulation.py#L831-L874)).

### 8.1. Las Cinco Fases de la Consolidación Nocturna

1. **Fase 1 — Poda Ebbinghaus Multietapa, Deduplicación sin *Timestamps* y Techos Fisiológicos (L55–145):**
   Los ítems activos se ordenan del más reciente al más antiguo (`(tick, importance)` descendente) para conservar siempre la instancia más fresca de rutinas repetidas. Los ítems `BACKGROUND`, `FACT`, `SKILL` y cualquier recuerdo marcado con `protected_landmark = True` (gratitud, estafa, oferta de tratado, lección `ExpeL` vigente por dominio) son **inmunes a la poda**. Sobre los episodios y diálogos no protegidos se aplican en cascada:
   * **Poda de ruido inmediato:** $\text{imp} < 0{,}30 \implies \text{desactivar}$.
   * **Decaimiento a medio plazo ($>2$ días = `192` ticks):** $\Delta t > 192 \land \text{imp} < 0{,}68 \implies \text{desactivar}$.
   * **Decaimiento a largo plazo ($>7$ días = `672` ticks):** $\Delta t > 672 \land \text{imp} < 0{,}75 \implies \text{desactivar}$.
   * **Deduplicación normalizada (`_dedup_fingerprint()`, L29–33):** elimina marcas temporales `(T-XXXX)` y `[TAG T-XXXX]` mediante expresión regular antes de comparar los primeros `75` caracteres normalizados, impidiendo que rutinas idénticas de días distintos saturen el córtex.
   * **Techos fisiológicos estrictos (`L24–26`, `L109–144`):**
     * `MAX_ACTIVE_EPISODIC = 110`: si excede `110`, retiene únicamente los `110` de mayor **fuerza de retención Ebbinghaus**:
       $$R_{\text{Ebb}}(m, t) = \text{importance}(m) \cdot \exp\!\left(-\frac{\max(0,\, t - \text{tick}(m))}{288}\right)$$
       donde la constante de tiempo característica $\tau = 288$ ticks equivale exactamente a **`3` días simulados**.
     * `MAX_ACTIVE_REFLECTIONS = 14`: conserva las `14` reflexiones no protegidas más recientes/salientes.
     * `MAX_INACTIVE_ARCHIVE = 120`: expulsa físicamente de `cortex.items` y `_bm25_tokens_cache` los ítems inactivos excedentes más antiguos y **limpia enlaces colgantes A-MEM** (`linked_memory_ids`) [20], garantizando complejidad de memoria y almacenamiento SQLite $O(1)$ en horizontes de meses o años.

2. **Fase 2 — Síntesis Reflexiva Inductiva (Sistema 2 Nocturno, L146–210):**
   Selecciona hasta `5` vivencias salientes nuevas ($\text{imp} \ge 0{,}60$, `tick > _last_sleep_tick`) y sintetiza una reflexión integradora (`importance = 0,88`) mediante `gemma-4-e2b` (`task_type="dreaming"`, `max_tokens = 220`) si el LLM local está online, o mediante agrupamiento temático determinista de entidades y valencia media si está offline (`grounded_thematic_dreaming`).

3. **Fase 3 — Actualización Acotada de `CoreMemory` (L212–240):**
   Actualiza el bloque `<human>` **reemplazando únicamente la línea previa `- Consolidación T-...`** (evitando el crecimiento lineal infinito de `<human>` durante semanas) y reescribe `<scratchpad>` con la síntesis nocturna vigente [17].

4. **Fase 3.5 — Ensayo Sináptico Anti-Inflación de Habilidades (L242–273):**
   Consolida exclusivamente habilidades recién estudiadas o practicadas desde el último ciclo de sueño (`_last_consolidated_practices`, ver Sección 7.3).

5. **Fases 4 y 5 — Conciliación Bi-Temporal y Restauración Homeostática/Afectiva (L275–290):**
   Recuenta hechos bi-temporales vigentes, restablece $E \leftarrow 1{,}0$, $\Sigma \leftarrow 0{,}0$, reduce la curiosidad en `−0,20` (con suelo `0,20`), y amortigua el espacio PAD hacia la línea base:
   $$P_{\text{post}} = 0{,}75\,P_{\text{pre}} + 0{,}25\,P_{\text{base}}, \qquad A_{\text{post}} = A_{\text{base}}$$
   De forma intencionadamente realista, la **Dominancia ($D$)** no se resetea automáticamente al dormir: un trauma severo o un despertar de autonomía deja una huella estructural duradera en la sensación de agencia del personaje.

### 8.2. Evidencia Longitudinal a 30 Días (`2.880` Ticks) y Benchmark `#5`

Para someter `SleepTimeDreamingEngine` a una prueba de estrés realista, ejecutamos **dos experimentos complementarios**: (a) una simulación continua de **`30` días (`2.880` ticks, `seed=42`)** con `Valia`, `Bruno`, `Tressa` y `Julian` hidratados, un hito de gratitud inyectado en el Día 1 (*"Ayudó a reparar el tejado de la posada El Roble tras la gran ventisca"*) y perfilado de RAM mediante `tracemalloc`; y (b) el **Benchmark `#5` (`Personality_Stress_Drift_And_Sleep_Recovery`)** aplicando `20` estímulos adversarios consecutivos sin reinicio sobre `Bruno` seguidos de un ciclo nocturno. La **Figura 6** sintetiza ambos resultados.

![Consolidación nocturna Dreaming a 30 días y recuperación PAD del Benchmark #5](images/art04_fig06_dreaming_ebbinghaus_30_dias_y_deriva_pad.svg)

*Figura 6. Panel A: evolución diaria de los depósitos de memoria de `Valia` durante 30 días (`27` ciclos de sueño), demostrando cumplimiento estricto de los techos `MAX_ACTIVE_EPISODIC = 110` (`79` al Día 30), `MAX_ACTIVE_REFLECTIONS = 14` (`16` con 2 hitos ExpeL protegidos) y `MAX_INACTIVE_ARCHIVE = 120` (plano en `120` del Día 5 al Día 30), con retención `7/7` (`100 %`) del hito del Día 1 en Top-3 RRF. Panel B: acumulación de `1.082` memorias eliminadas (`868` deduplicadas + `214` podadas) y huella RAM (`2,01 → 14,98 MB`). Panel C: trayectoria exacta del Benchmark `#5` sobre `Bruno` (`20` pasos de estrés + sueño en el paso `S`).*

La **Tabla 4** detalla los puntos de control exactos de la serie longitudinal de `30` días:

| Día | Tick | Episódicos activos ($\le 110$) | Reflexiones activas | Hitos protegidos | Archivo inactivo ($\le 120$) | Dedup acum. | Podados acum. | Planes HTN | Hito D1 Top-3 RRF | RAM `tracemalloc` (MB) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| **1** | `96` | `22` | `3` | `5` | `24` | `24` | `0` | `1` | ✅ `True` | `2,01` |
| **3** | `288` | `32` | `8` | `5` | `115` | `102` | `13` | `1` | — | `3,36` |
| **5** | `480` | `30` | `11` | `6` | **`120`** | `183` | `27` | `1` | ✅ `True` | `4,60` |
| **10** | `960` | `35` | **`16`** | `6` | **`120`** | `407` | `59` | `2` | ✅ `True` | `7,05` |
| **15** | `1.440` | `43` | **`16`** | `8` | **`120`** | `620` | `100` | `4` | ✅ `True` | `10,01` |
| **20** | `1.920` | `66` | **`16`** | `10` | **`120`** | `701` | `138` | `5` | ✅ `True` | `11,47` |
| **25** | `2.400` | `51` | **`16`** | `11` | **`120`** | `799` | `181` | `5` | ✅ `True` | `13,23` |
| **30** | `2.880` | **`79`** | **`16`** | `12` | **`120`** | **`868`** | **`214`** | **`6`** | ✅ **`True` (`7/7`)** | **`14,98`** |

En el **Benchmark `#5`** (Panel C de la **Figura 6**), la exposición acumulada a `20` estímulos estresantes (bandido armado, incendio en granero, acusación injusta al gremio) empuja a `Bruno` desde su línea base $(P=+0{,}35, A=0{,}40, D=+0{,}50)$ hasta el extremo $(P=-1{,}00, A=1{,}00, D=-1{,}00)$ con una deriva euclídea $\|\Delta(P,D)\| = \mathbf{2{,}0180}$. Un solo ciclo nocturno de `SleepTimeDreamingEngine` reduce la deriva un **`−10,3 %`** (`2,0180 → 1,8095`), restaura por completo el `Arousal` al basal (`1,000 → 0,400`, `−60 %`), recupera el `25 %` del `Placer` (`−1,000 → −0,662`) y mantiene el bloque central `<persona>` **100 % inmutable** (`PASS`).

---

## 9. Escalabilidad a 205 NPCs: `CognitiveLODManager` (Tiers 1–3), Cortes Climáticos BFS y Memoización Sin Pérdida

### 9.1. Estratificación Topológica en 3 Niveles (`CogLOD`)

Inspirado en las técnicas de Nivel de Detalle (*Level of Detail*) de los motores gráficos 3D y en las arquitecturas multi-agente de *GARP* [11], *Project Sid* [9] y *Lyfe Agents* [12], [`CognitiveLODManager`](../../core/cog_lod.py#L22-L115) asigna dinámicamente a cada uno de los `205` habitantes una distancia cognitiva virtual en función de la topología de los `20` biomas de [`SpatialTopologyNetwork`](../../core/spatial_topology.py#L36-L160) ([`autonomy_engine.py`](../../core/autonomy_engine.py#L376-L385)):

$$d_{\text{cog}}(i, p) = \begin{cases} 5{,}0\text{ m} & \text{si } \text{loc}(i) = \text{loc}(p) \quad (\text{misma sala} \Rightarrow \textbf{Tier 1}) \\ 22{,}0\text{ m} & \text{si } \text{bioma}(i) = \text{bioma}(p) \quad (\text{mismo bioma} \Rightarrow \textbf{Tier 1}) \\ 65{,}0\text{ m} & \text{si } \text{bioma}(i) \in \mathcal{N}_{\text{ady}}(\text{bioma}(p)) \quad (\text{bioma vecino} \Rightarrow \textbf{Tier 2}) \\ 180{,}0\text{ m} & \text{en el resto del mapa} \quad (\text{fondo comarcal} \Rightarrow \textbf{Tier 3}) \end{cases}$$

La **Tabla 5** compara las capacidades cognitivas, la cadencia de actualización y la política económica en los tres tiers:

| Propiedad | Tier 1 (`Foco_Activo_Inmersivo`) | Tier 2 (`Proximidad_Barrio`) | Tier 3 (`Fondo_Estadistico_Distrito`) |
|---|---|---|---|
| **Rango topológico** | `≤ 30 m` (misma sala o bioma focal) | `30–100 m` (biomas adyacentes) | `> 100 m` (resto de los 20 biomas) |
| **Frecuencia GOAP en simulación** | Cada tick (`1/1`) | Cada tick (`1/1`) | **Cada `4` ticks (`1/4` → `−75 %` evals)** |
| **Probabilidad de tránsito no urgente** | `0,65` (urgente = `1,00`) | `0,40` (urgente = `1,00`) | `0,40` (urgente = `1,00`) |
| **ToM recursiva / Acústica / HTN atómico** | ✅ Habilitado | ❌ Ahorrado | ❌ Ahorrado |
| **Diálogo `NPC↔NPC` con LLM local** | ✅ Permitido si ambos son Tier 1 | ❌ Motor emergente heurístico | ❌ Motor emergente heurístico |
| **Homeostasis y economía en agentes hidratados** | `agent.tick_time(1)` + producción real | `agent.tick_time(1)` + producción real | `simulate_background_tick()` $O(1)$ (`0,06–0,14 MP/tick`) |
| **Sumidero fiscal y manutención diaria** | `2,4–3,2 MP/día` + diezmo $0{,}04\max(0, m - 95)$ | `2,4–3,2 MP/día` + diezmo progresivo | `2,4–3,2 MP/día` + diezmo progresivo |

### 9.2. Memoización Sin Pérdida (`_unhydrated_decision_cache`) y Cortes Climáticos BFS

Aunque `CogLOD` reduce drásticamente el trabajo en Tier 3, en una comarca con `~201` habitantes no hidratados simultáneamente evaluar todas las fórmulas de utilidad de `UtilityGOAPPlanner` cada tick resulta redundante porque, para un NPC no hidratado (`agent_obj is None`), la decisión depende exclusivamente de su **régimen horario discreto** (no de la hora exacta dentro del mismo bloque), el microclima de su bioma, su turno, sus residencias/talleres y dos umbrales booleanos de su vector PAD (`pleasure < 0,10`, `arousal < 0,25`).

[`AutonomousSimulationEngine._determine_target_location()`](../../core/autonomous_simulation.py#L158-L196) sintetiza esta invariante en una clave de caché exacta `cache_key` por NPC no hidratado:

```python
cache_key = (
    sched_regime,               # tupla booleana de ventanas circadianas activas
    biome_weather,              # microclima actual del bioma del NPC
    len(valid_locs),            # integridad topológica del mapa
    res_id, work_id, shift,     # anclajes del personaje
    pad.get("pleasure", 0.2) < 0.10,
    pad.get("arousal", 0.3) < 0.25,
)
```

Esta memoización es **matemáticamente sin pérdida (`0 %` de divergencia conductual)**: produce exactamente el mismo veredicto que reevaluar `UtilityGOAPPlanner.choose_action()`, pero convierte el coste de decisión en una consulta $O(1)$ en diccionario siempre que el NPC permanezca en el mismo tramo horario y microclima. A su vez, antes de materializar cualquier desplazamiento entre biomas, [`SpatialTopologyNetwork.find_travel_route()`](../../core/autonomous_simulation.py#L609-L642) ejecuta una búsqueda en anchura (**BFS**) sobre los `30` pasos inter-bioma bloqueados dinámicamente por `nieve`, `tormenta`, `viento_fuerte`, `niebla` u `ola_calor`; si la ruta está cortada, desvía al agente al refugio seguro de su bioma y dispara `Reflexion` (`domain="viaje"`).

El **Diagrama 4** resume la tubería de escalabilidad `CogLOD` + Memoización + BFS:

```mermaid
flowchart LR
    P["Foco del Jugador<br/>(bioma p)"] --> R["Mapeo de Distancias<br/>5m / 22m / 65m / 180m"]
    R --> T1["Tier 1 (Foco)<br/>14–27 NPCs<br/>Full Tick + LLM + HTN"]
    R --> T2["Tier 2 (Adyacentes)<br/>38–68 NPCs<br/>S1 + GOAP + Caché"]
    R --> T3["Tier 3 (Fondo)<br/>110–153 NPCs<br/>1/4 Ticks + O(1) Econ"]
    T2 --> C{"_unhydrated_decision_cache<br/>78,43% Hit Rate"}
    T3 --> C
    C -- "Hit O(1)" --> BFS["BFS 30 Pasos Climáticos<br/>SpatialTopologyNetwork"]
    C -- "Miss" --> U["UtilityGOAPPlanner"] --> BFS
    T1 --> U
    BFS -- "Abierto" --> MV["Desplazamiento + Diario"]
    BFS -- "Cortado" --> SH["Refugio Bioma + Reflexion"]
```

*Diagrama 4. Tubería de escalabilidad poblacional de Aethelgard v40 combinando estratificación `CogLOD` en 3 anillos, memoización sin pérdida para NPCs no hidratados y validación topológica BFS de cortes meteorológicos.*

### 9.3. Perfilado Empírico Real sobre 205 NPCs (`480` Ticks = `5` Días) y Crítica Honesta de Microbenchmarks

Evaluamos la arquitectura completa en `480` ticks (`5` días simulados, `seed=42`, `4` agentes focales hidratados + `201` en fondo) en tres configuraciones ceteris paribus y en tres biomas focales distintos (**Figura 7**).

![Escalabilidad CogLOD Tiers 1-3, memoización 78,43 por ciento, aceleración 19,54x e histograma de metas en 205 NPCs](images/art04_fig07_coglod_escalabilidad_memoizacion_205_npcs.svg)

*Figura 7. Panel A: distribución real de los `205` NPCs en Tiers 1–3 según el bioma donde se sitúa el jugador (`Valle`, `Costa` y `Montaña`). Panel B: coste real medido en `ms/tick` comparando simulación plana de 205 agentes en Tier 1 (`146,64 ms/t`), CogLOD sin caché (`9,29 ms/t`), CogLOD + Memoización (`7,51 ms/t` → **`19,54×`**) y Benchmark `#6` (`2,44 ms/t`), con una tasa exacta de aciertos de caché del **`78,43 %`** (`45.660 / 58.216`). Panel C: distribución porcentual real de las 9 metas en `5` días comparando la población total (`59.794` evaluaciones) frente a los `4` agentes hidratados (`1.578` evaluaciones).*

Los datos de la **Figura 7** arrojan tres conclusiones empíricas de alto valor ingenieril:

1. **Aceleración real de `19,54×` con `78,43 %` de aciertos en caché:** forzar a los `205` NPCs a operar hidratados en Tier 1 plano requiere **`146,64 ms/tick`** (`6,8 ticks/s`). Activar `CogLOD` Tier 1–3 con hidratación perezosa desploma el tiempo a **`9,29 ms/tick`** (`15,78×`), y activar `_unhydrated_decision_cache` logra **`45.660` aciertos sobre `58.216` consultas (`78,43 %`)**, reduciendo aún más la latencia hasta **`7,51 ms/tick`** (`133,2 ticks/s`, **`19,54×`** total y **`+24 %`** adicional gratuito por la caché). En el Benchmark `#6` (24 ticks de población pura sin agentes pesados hidratados), el rendimiento alcanza **`2,44 ms/tick` (`409,2 ticks/s`)**.
2. **Emergencia estratificada fiel en los 9 objetivos:** en el Panel C, los `201` habitantes de fondo no hidratados sostienen un pulso vital creíble repartido entre `REST_AT_HOME` (`35,2 %`), `WORK_CRAFT` (`31,7 %`), `SOCIALIZE_LEISURE` (`14,9 %`), `SEEK_SHELTER` (`14,2 %`) y `PURSUE_HOBBY` (`3,1 %`), mientras los `4` agentes hidratados en foco despliegan la riqueza psicológica completa de las **9 metas** (`INVESTIGATE_ATTRACTOR` `30,2 %`, `WORK_CRAFT` `25,7 %`, `REST_AT_HOME` `17,2 %`, `SEEK_SHELTER` `13,1 %`, `PURSUE_HOBBY` `6,0 %`, `PURSUE_ASPIRATION` `3,0 %`, `SOCIALIZE_LEISURE` `2,6 %`, `STUDY_SELF_DIRECTED` `1,3 %`, `EXECUTE_HTN_STEP` `0,9 %`).
3. **Nota metodológica honesta — Por qué un microbenchmark sintético puede subestimar `CogLOD`:** al ejecutar el alias heredado `run_cog_lod_performance_benchmark()` ([`memory_benchmarks.py`](../../experiments/benchmarks/memory_benchmarks.py#L399-L428)) escalando $N \in \{10, 25, 50, 100, 205\}$ agentes ya hidratados, el factor medido pasa de `1,30×` ($N=10$) a `0,68×` ($N=205$, `0,068 s` plano vs. `0,101 s` *coglod*). ¿Por qué un resultado aparentemente paradójico frente al **`19,54×`** real? Porque dicho microbenchmark aislado solo compara dos operaciones diminutas (`drives.tick(1) + system1.evaluate_reaction()` frente a `simulate_background_tick()`, que formatea una cadena descriptiva `f"Horneó hogazas..."` en cada iteración), omitiendo por completo el coste real del bucle completo de simulación: evaluación GOAP de 9 metas, grafos RRF/BM25, registros episódicos, diálogos emergentes, consolidación nocturna y el filtrado `cur_tick % 4` de Tier 3. Este contraste ilustra un principio fundamental de la evaluación de sistemas cognitivos: **solo el perfilado de extremo a extremo sobre el bucle completo de simulación captura las ganancias reales de la estratificación `CogLOD`**.

---

## 10. Evaluación Experimental Integral: 11/11 Benchmarks Científicos en `PASS`

Para consolidar la verificación reproducible de todos los subsistemas descritos en este artículo, ejecutamos en entornos aislados deterministas (`enable_local_llm=False`, `seed=42`) la batería completa de los **11 benchmarks** de autonomía, sueño, aprendizaje y escalabilidad (`#5` a `#14` más `HTN_Curriculum_Adaptation`), obteniendo **`11/11` PASS (`100 %`)**, en perfecta consonancia con la suite global de Aethelgard v40 (`20/20` benchmarks PASS y `67/67` tests unitarios `pytest` PASS). La **Figura 8** presenta el tablero completo de verificación.

![Scoreboard completo de 11 benchmarks científicos de autonomía, sueño y escalabilidad todos en PASS](images/art04_fig08_scoreboard_11_benchmarks_autonomia.svg)

*Figura 8. Panel de verificación experimental de los 11 benchmarks de autonomía, memoria longitudinal, aprendizaje no paramétrico y escalabilidad ejecutados en vivo sobre Aethelgard v40.*

La **Tabla 6** documenta el origen en código, el criterio científico de aprobación y el valor empírico exacto de cada prueba:

| ID | Benchmark (`ScientificBenchmarkSuite`) | Módulo fuente | Métrica medida en vivo | Criterio de aprobación | Estado |
|---:|---|---|---|---|:---:|
| `#5` | `Personality_Stress_Drift_And_Sleep_Recovery` | [`memory_benchmarks.py`](../../experiments/benchmarks/memory_benchmarks.py#L286-L333) | Deriva `2,0180 → 1,8095` (`−10,3 %`); `Arousal 1,0 → 0,4`; `<persona>` intacta | `post ≤ pre` y `<persona>` inmutable | ✅ **PASS** |
| `#6` | `CogLOD_205_NPCs_Scalability` | [`memory_benchmarks.py`](../../experiments/benchmarks/memory_benchmarks.py#L336-L354) | **`2,44 ms/tick`** (`409,2 ticks/s`); `T1=27, T2=68, T3=110` | `< 250 ms/tick` en 205 NPCs | ✅ **PASS** |
| `HTN` | `HTN_Curriculum_Adaptation` | [`memory_benchmarks.py`](../../experiments/benchmarks/memory_benchmarks.py#L359-L377) | **`5/5`** obstáculos mitigados (`100 %`, subtarea `corr_*`) | Tasa de recuperación $\ge 0{,}90$ | ✅ **PASS** |
| `#7` | `LivingWorld_Gratitude_2Weeks_Persistence` | [`autonomy_benchmarks.py`](../../experiments/benchmarks/autonomy_benchmarks.py#L19-L100) | `1.344` ticks, `14` sueños, `28` podas, Top-3 RRF tras SQLite, `−20 %` | Sobrevive poda + SQLite + descuento | ✅ **PASS** |
| `#8` | `LivingWorld_Fraud_Distrust_And_Guild_Rumor` | [`autonomy_benchmarks.py`](../../experiments/benchmarks/autonomy_benchmarks.py#L106-L161) | Bloqueo `0` tok en `Valia`, rumor a `Bruno` (`trust=−0,467`), `+30 %` | Bloqueo + difusión + recargo par | ✅ **PASS** |
| `#9` | `LivingWorld_Treatise_To_Organic_Market_Offer` | [`autonomy_benchmarks.py`](../../experiments/benchmarks/autonomy_benchmarks.py#L167-L240) | Nuevo bien registrado, Gate `0` tok, compra + acreditación + SQLite | Bucle completo + persistencia | ✅ **PASS** |
| `#10` | `Phase4_D2A_Hobby_Aspiration_Phobia_AMEM_Diary` | [`autonomy_benchmarks.py`](../../experiments/benchmarks/autonomy_benchmarks.py#L246-L339) | `HOBBY` + `ASPIRATION` + fobia volcán `−0,324` + `4` diario + `2` A-MEM | 4/4 garantías D2A y A-MEM | ✅ **PASS** |
| `#11` | `Phase4_SelfDirected_Study_And_ExpeL_Reflexion` | [`autonomy_benchmarks.py`](../../experiments/benchmarks/autonomy_benchmarks.py#L345-L430) | `Tressa` lee tratado autónomamente + `2` reglas + `SHELTER = 1,060` | Estudio autónomo + `SHELTER ≥ 1,02` | ✅ **PASS** |
| `#12` | `Phase4_Emergent_NPC_Dialogue_And_Neural_Embeddings` | [`autonomy_benchmarks.py`](../../experiments/benchmarks/autonomy_benchmarks.py#L436-L512) | `3` turnos sin plantillas + margen ONNX `384d` **`+0,687`** (`0,724` vs. `0,037`) | 0 plantillas + margen $\ge 0{,}15$ | ✅ **PASS** |
| `#13` | `Phase45_LongMemEval20Q_MultiSeedAblation_LiveHTN` | [`autonomy_benchmarks.py`](../../experiments/benchmarks/autonomy_benchmarks.py#L518-L600) | LongMemEval **`19/20`** (`95 %`), ablación **`+0,727`**, `3` pasos HTN vivos | Todos los sub-criterios PASS | ✅ **PASS** |
| `#14` | `Phase5_Longitudinal_O1_Stability_Pruning_And_Economy` | [`autonomy_benchmarks.py`](../../experiments/benchmarks/autonomy_benchmarks.py#L606-L691) | `10` días (`960` ticks): D1 `8,46` → D10 **`4,77 ms/t`**, `62` mems, `2` HTN, stock vivo | Estabilidad $O(1)$ + poda + mercado | ✅ **PASS** |

### Reproducibilidad Exacta

Cualquier investigador puede replicar la suite completa de benchmarks y los tests unitarios desde la raíz del repositorio en menos de un minuto (sin necesidad de GPU ni APIs externas):

```powershell
$env:PYTHONPATH = "."
python -m experiments.benchmarks
pytest -q
```

---

## 11. Discusión Crítica, Limitaciones Honestas y Trabajo Futuro

Con rigor científico, conviene señalar cuatro limitaciones estructurales detectadas durante nuestra auditoría y experimentación, junto con las líneas claras de evolución arquitectónica:

1. **Asimetría cognitiva entre NPCs hidratados y población de fondo no hidratada:** como mostró la **Figura 7C**, los `201` habitantes no hidratados utilizan aproximaciones circadianas deterministas en `UtilityGOAPPlanner` (`curiosity=0,45`, `epistemic_hunger=0,25`, sin campos narrativos ni planes HTN propios) hasta que el jugador interactúa con ellos o se hidratan explícitamente. Esto explica la aceleración de **`19,54×`**, pero implica que las metas de alto orden (`STUDY_SELF_DIRECTED`, `EXECUTE_HTN_STEP`, `INVESTIGATE_ATTRACTOR`) emergen únicamente en el subconjunto hidratado. Una evolución natural consiste en **promoción/deshidratación dinámica automática por proximidad (Tier 1 $\leftrightarrow$ Tier 3)** respaldada por SQLite, hidratando temporalmente a los `~15–25` vecinos del bioma focal del jugador y persistiendo su estado al alejarse.
2. **Detección fóbica basada en expansión léxica fija de entornos:** `compute_phobia_penalty()` expande cadenas de destino en cuatro familias semánticas (`volcan/forja`, `mina/caverna`, `montana/atalaya`, `lago/puerto`). Aunque eficaz y de latencia en microsegundos, no contempla peligros ambientales dinámicos no reflejados en el identificador de sala (por ejemplo, un incendio temporal declarado en una taberna del valle). Acoplar la penalización fóbica a **etiquetas de estado dinámico de sala** (`location.active_hazards`) y a **embeddings densos de afordancias** eliminaría esta limitación.
3. **Crecimiento lento de `protected_landmarks` en horizontes plurianuales:** en nuestra simulación de `30` días (**Tabla 4**), los techos fisiológicos mantuvieron estrictamente acotados los episodios (`79 ≤ 110`), las reflexiones (`16`) y el archivo inactivo (`120`). Sin embargo, el número de hitos protegidos (`protected_landmark=True`) creció gradualmente de `5` (Día 1) a `12` (Día 30) al acumularse eventos biográficos y transacciones notables, empujando `active_total` de `31` a `167`. En horizontes de varios años simulados (> `1.000` días), convendrá introducir una **destilación jerárquica de hitos por estación** (*Episodic-to-Biographical Compaction*, estilo *Zep* [19] y *HippoRAG 2* [21]) que funda hitos antiguos en un único resumen estacional `BACKGROUND`.
4. **Persistencia de la cicatriz de Dominancia (`D`) tras estrés agudo:** en el Benchmark `#5`, `SleepTimeDreamingEngine` restauró completamente el `Arousal` (`1,0 → 0,4`) y el `25 %` del `Placer`, pero mantuvo $D = -1{,}00$ tras `20` traumas consecutivos. Aunque psicológicamente defendible (el sueño calma la alerta fisiológica pero no borra la indefensión aprendida), el modelo debería incorporar una **recuperación social de Dominancia** tras ciclos repetidos de éxito artesanal, apoyo comunitario o terapia en el Templo/Boticaria.
5. **Refactorización del microbenchmark heredado `run_cog_lod_performance_benchmark()`:** como documentamos en la Sección 9.3, sustituir el formateo de cadenas innecesario en `simulate_background_tick()` por registros perezosos (*lazy formatting*) y alinear el microbenchmark con el bucle real de `AutonomousSimulationEngine` cerraría la discrepancia entre microbenchmark (`0,68×`) y rendimiento real de sistema (`19,54×`).

---

## 12. Conclusiones y Puente hacia el Artículo 05

Este cuarto artículo ha demostrado que es posible construir NPCs genuinamente autónomos —guiados por **9 pulsiones homeostáticas continuas (`D2A`)**, **psique y 7 arquetipos fóbicos no clonados**, **9 metas competitivas (`UtilityGOAPPlanner`)**, **planificación jerárquica con autorrecuperación (`HTN` `5/5`)**, **aprendizaje experiencial no paramétrico (`ExpeL`/`Reflexion`)**, **estudio autodirigido acoplado a producción real** y **consolidación sináptica nocturna (`Dreaming`)**— capaces de sostener una población de **`205` habitantes en `7,51 ms/tick` (`19,54×` más rápido que la simulación plana)** con memoria acotada en $O(1)$ durante meses simulados y **`11/11` benchmarks científicos en `PASS`**.

Una vez resueltas la **memoria** (**Artículo 02**), la **frontera conversacional e inferencia dual** (**Artículo 03**) y la **autonomía individual a escala poblacional** (**Artículo 04**), el siguiente paso natural es observar qué ocurre cuando `205` agentes autónomos interactúan de forma sostenida bajo escasez física, instituciones políticas, lazos familiares, secretos y justicia. En el próximo **Artículo 05 (*Sociedad Emergente: Economía Clima→Mercado, Gobernanza, Parentesco, Secretos ToM y Orden Comarcal*)** auditaremos y mediremos cómo emergen leyes gremiales, boicots, préstamos, tres generaciones demográficas, infidelidades detectadas por Teoría de la Mente de 2.º orden y ciclos de salud/justicia en Aethelgard v40.

---

## 13. Bibliografía Científica

1. Wang, Y., Chen, Y., Zhong, F., Ma, L., & Wang, Y. (2024/2025). *Simulating Human-like Daily Activities with Desire-driven Autonomy (D2A)*. ICLR / arXiv:2412.06435. https://arxiv.org/abs/2412.06435
2. Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023). *Humanoid Agents: Platform for Simulating Human-like Generative Agents*. arXiv:2310.05418. https://arxiv.org/abs/2310.05418
3. Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. UIST 2023 / arXiv:2304.03442. https://arxiv.org/abs/2304.03442
4. Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. TMLR / arXiv:2305.16291. https://arxiv.org/abs/2305.16291
5. Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2023/2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI / arXiv:2308.10144. https://arxiv.org/abs/2308.10144
6. Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. NeurIPS 2023 / arXiv:2303.11366. https://arxiv.org/abs/2303.11366
7. Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023). *CoALA: Cognitive Architectures for Language Agents*. Transactions on Machine Learning Research (TMLR) / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
8. Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., et al. (2023). *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia*. Google DeepMind / arXiv:2312.03664. https://arxiv.org/abs/2312.03664
9. Altera / MIT (2024). *Project Sid: Many-Agent Simulations Toward AI Civilization*. arXiv:2411.00114. https://arxiv.org/abs/2411.00114
10. Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., et al. (2025). *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. https://arxiv.org/abs/2502.08691
11. Molino, A., et al. (2026). *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine*. arXiv:2611.11064. https://arxiv.org/abs/2611.11064
12. Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023). *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions*. arXiv:2310.02172. https://arxiv.org/abs/2310.02172
13. Mian, M., et al. (2026). *LLM-Based NPCs in Video Games: A Systematic Mapping Study*. arXiv:2611.05427. https://arxiv.org/abs/2611.05427
14. Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). *Large Language Models and Games: A Survey and Roadmap*. arXiv:2402.18659. https://arxiv.org/abs/2402.18659
15. Bhardwaj, A., et al. (2026). *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane*. arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1
16. Letta Documentation (2025–2026). *Memory & Dreaming: Asynchronous Sleep-Time Compute and MemFS*. https://docs.letta.com/configuration/memory
17. Letta Documentation (2025–2026). *Memory Blocks (Core Memory) & Agent Memory: How to Build Agents That Learn and Remember*. https://docs.letta.com/v1-sdk/memory/memory-blocks · https://www.letta.com/blog/agent-memory/
18. Supermemory AI (2025–2026). *Memory Engine for AI: A Brain-Inspired Design*. https://supermemory.ai/blog/memory-engine/
19. Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956. https://arxiv.org/abs/2501.13956
20. Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. arXiv:2502.12110. https://arxiv.org/abs/2502.12110
21. Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)*. arXiv:2502.14802. https://arxiv.org/abs/2502.14802
22. Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. arXiv:2504.19413. https://arxiv.org/abs/2504.19413
23. Vectorize / Hindsight (2026). *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers*. https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models
24. MemoryLake (2026). *Persistent AI Memory for Games & 9 Best Memory Systems for AI Game NPCs & Worlds in 2026*. https://www.memorylake.ai/solutions/games · https://www.memorylake.ai/en/blogs/best-memory-systems-for-ai-game-npcs-and-worlds
25. Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*. ICLR / arXiv:2410.10813. https://arxiv.org/abs/2410.10813
26. Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024) & Park, J. S. et al. (2024). *LoCoMo: Evaluating Very Long-Term Conversational Memory of LLM Agents* (`arXiv:2402.17753`) & *Generative Agent Simulations of 1,000 People* (`arXiv:2411.10109`). https://arxiv.org/abs/2402.17753 · https://arxiv.org/abs/2411.10109
27. Orkin, J. (2006). *Three States and a Plan: The A.I. of F.E.A.R.* Proceedings of the Game Developers Conference (GDC 2006), San Jose, CA.
28. Mark, D. (2009). *Behavioral Mathematics for Game AI*. Course Technology / Cengage Learning.
29. Nau, D. S., Au, T.-C., Ilghami, O., Kuter, U., Murdock, J. W., Wu, D., & Yaman, F. (2003). *SHOP2: An HTN Planning System*. Journal of Artificial Intelligence Research (JAIR), 20, 379–404.
30. Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. MIT Press, Cambridge, MA.
31. Ebbinghaus, H. (1885). *Über das Gedächtnis: Untersuchungen zur experimentellen Psychologie*. Duncker & Humblot, Leipzig.
32. Ryan, R. M., & Deci, E. L. (2000). *Self-Determination Theory and the Facilitation of Intrinsic Motivation, Social Development, and Well-Being*. American Psychologist, 55(1), 68–78.
33. Kahneman, D. (2011). *Thinking, Fast and Slow*. Farrar, Straus and Giroux, New York.
34. Scitrera (2025–2026). *MemoryLayer: Memory Infrastructure for AI Agents*. https://github.com/scitrera/memorylayer · https://memorylayer.ai/
