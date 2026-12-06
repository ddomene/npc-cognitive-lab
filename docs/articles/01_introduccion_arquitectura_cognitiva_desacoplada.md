# Artículo 01 — Arquitectura Cognitiva Desacoplada para Mundos Vivos a Gran Escala: Fundamentos, Diseño y Banco de Pruebas Experimental Aethelgard v40

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Índice de la Serie de Artículos](README.md) · ▶️ [Artículo 02: Córtex 6-Modal, Bi-Temporal y RRF](02_cortex_6modal_bitemporal_core_memory_rrf.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](en/01_introduccion_arquitectura_cognitiva_desacoplada.md) · [🇫🇷 Français](fr/01_introduccion_arquitectura_cognitiva_desacoplada.md) · [🇩🇪 Deutsch](de/01_introduccion_arquitectura_cognitiva_desacoplada.md)
>
> **Serie:** NPC Cognitive Lab — Documentación Científica Integral (Artículo 01 de 06)  
> **Versión de arquitectura auditada:** Aethelgard v40 (Fases 1–8 + Enrutador Dual LLM + Bloques de Optimización y Modularización 1–3)  
> **Estado de verificación:** `67/67` tests `pytest` en verde · `20/20` benchmarks científicos PASS · Datos empíricos reproducibles en [`data/comparative_eval_report.json`](../../data/comparative_eval_report.json)

![Portada editorial de Aethelgard — Mundo vivo acoplado a grafos de memoria cognitiva desacoplada](images/fig00_portada_aethelgard.png)

---

## Resumen (*Abstract*)

La integración directa de Modelos de Lenguaje de Gran Escala (LLMs) en personajes no jugadores (NPCs) de videojuegos y simulaciones sociales multi-agente choca contra un límite estructural bien documentado: la **amnesia estocástica** y el **crecimiento incontrolado de la ventana de contexto** (*context bloat*). Cuando el estado biográfico, relacional y fáctico de un agente depende exclusivamente de concatenar historiales conversacionales en el *prompt*, el coste en tokens crece linealmente con el tiempo simulado, la precisión de recuperación se degrada drásticamente al saturarse la ventana de atención y la latencia impide escalar poblaciones de cientos de habitantes en hardware doméstico.

Este primer artículo introduce la arquitectura global de **NPC Cognitive Lab (Aethelgard v40)**, un simulador *local-first* que **desacopla completamente la memoria persistente, el control operacional determinista y la dinámica socio-económica respecto a la inferencia del LLM**. El sistema combina: (1) un córtex cognitivo unificado de **6 modalidades** con almacén **bi-temporal** (`as_of(tick)`), memoria central auto-editable (*Core Memory*) y recuperación híbrida **RRF de 5 canales** (embeddings neuronales ONNX 384d + Okapi BM25 + *Spreading Activation* + decaimiento temporal + congruencia afectiva PAD + enlaces asociativos A-MEM); (2) una compuerta de decisión en submilisegundos (**Fast Decision Gate**, `< 1 ms`, `0 tokens`) que separa los juicios causales rutinarios del razonamiento deliberativo; (3) un **Enrutador Dual de LLM Local** (`google/gemma-4-e2b` + `lfm3-1.7b`) con detección anti-*thrashing* y E/S HTTP no bloqueante; y (4) una sociedad viva de **205 NPCs**, **20 biomas**, **30 pasos inter-bioma**, **162 salas** y **100 solares edificables** gobernada por autonomía impulsada por deseos (**D2A + Utility GOAP + HTN + ExpeL/Reflexion**), estratificación **Cognitive LOD (Tiers 1–3)**, gobernanza emergente, economía territorial, genealogía de 3 generaciones, secretos con **Teoría de la Mente de 2.º orden**, salud y justicia comarcal.

En nuestra evaluación comparativa reproducible de **1 a 91 días simulados**, la arquitectura desacoplada mantiene una exactitud constante del **100 % (`12/12`)** con un coste casi constante de **`564,9` tokens por consulta** en el Día 91, frente al colapso de *Full-History Prompt Stuffing* al **25 % (`3/12`)** tanto en ventana 4K como 8K (cuando el historial sin poda alcanza **`50.359,2` tokens**, logrando un **98,9 % de ahorro de tokens**). En ejecución poblacional sobre CPU doméstica, el motor procesa los 205 NPCs en **`1,14 ms/tick`** (población base) y **`4,7–5,8 ms/tick`** con agentes hidratados, mercado y Fases 1–8 activas, manteniendo una huella acotada de **~42 MB de RAM**.

**Palabras clave:** *Arquitectura Cognitiva Desacoplada, NPCs Autónomos, Memoria Bi-Temporal, Reciprocal Rank Fusion (RRF), Fast Decision Gating, Sistemas Multi-Agente, Teoría de la Mente, Simulación Local-First.*

---

## 1. Introducción y Motivación: El Problema de la Amnesia Estocástica

Durante las dos últimas décadas, los NPCs en mundos abiertos se han apoyado en máquinas de estados finitos (FSM), árboles de comportamiento (*Behavior Trees*) y guiones ramificados. Aunque deterministas y rápidos, estos enfoques producen agentes ontológicamente estáticos: incapaces de aprender un oficio nuevo tras leer un tratado, recordar una deuda o una estafa ocurrida tres semanas antes, transmitir un rumor con sesgo afectivo a su gremio o votar racionalmente una ley en función de su facción y su parentesco.

La aparición de los LLMs abrió la puerta a los **agentes generativos** —inaugurados por el estudio seminal de Park et al. sobre 25 simulacros humanos en *Smallville* [1] y ampliados hacia habilidades ejecutables en *Voyager* [2], sociedades masivas en *Project Sid* [4], *Generative Agent Simulations of 1,000 People* [28] y *AgentSociety* [18], o entornos físicos validados en *Concordia* [17]—. Sin embargo, los estudios panorámicos y mapeos sistemáticos recientes sobre LLMs en videojuegos [3], destacando la revisión de Mian et al. (2026) sobre **377 publicaciones de NPCs con LLM** [5], revelan una brecha crítica entre los prototipos de laboratorio y la ingeniería de mundos persistentes: únicamente el **31 %** implementa alguna forma de memoria a largo plazo y solo el **38 %** incorpora ciclos de reflexión, persistiendo tres obstáculos estructurales cuando se delega el estado del personaje a la ventana de contexto del modelo lingüístico:

1. **Explosión lineal de tokens y colapso de ventana (*Context Bloat*):** un agente activo en un mundo vivo genera decenas de eventos diarios (desplazamientos, oficios, compraventas, conversaciones, cambios de precios, leyes, nacimientos). Al cabo de un trimestre simulado (91 días), su historial bruto supera fácilmente los **50.000 tokens**. Como demuestran los benchmarks *LongMemEval* [26] y *LoCoMo* [27], incluso los LLMs de contexto largo sufren caídas severas (~30 % o superiores) en razonamiento temporal, actualización de hechos obsoletos y recuperación entre distractores cuando carecen de memoria estructurada.
2. **Desacoplamiento causal y alucinación procedimental:** un LLM sin compuerta determinista tiende a prometer o "inventar" la ejecución de una receta, un pago o una venta sin verificar si el NPC posee físicamente los ingredientes, las herramientas, la estación de trabajo o si pesa sobre el jugador un embargo gremial o un antecedente de fraude [13, 14].
3. **Incompatibilidad con presupuestos de latencia y hardware local:** invocar un modelo pesado para cada micro-decisión de 200+ habitantes hace inviable la simulación en tiempo real sobre ordenadores domésticos [6, 20].

### Tesis arquitectónica de NPC Cognitive Lab (Aethelgard v40)

Nuestro proyecto parte de una premisa clara alineada con taxonomías cognitivas formales como *CoALA* [19] y sistemas operativos de memoria *local-first* e inspirados en neurociencia como *Letta/MemGPT* [8, 9], *Zep/Graphiti* [11, 25], *Mem0* [10, 24], *MemoryLake* [14], *SuperLocalMemory 4.0* [7] y *Supermemory* [29]:

> **El LLM no es la memoria ni el motor físico del agente; es únicamente su órgano lingüístico y deliberativo de Sistema 2.** La identidad, los hechos con vigencia temporal, las habilidades ejecutables, las relaciones, las pulsiones, el afecto y las normas morales deben residir en un **córtex estructurado persistente**, auditable y consultable en milisegundos fuera del modelo lingüístico.

---

## 2. Visión Arquitectónica Global de Aethelgard v40

La **Figura 1** presenta el diagrama integral de las **cinco capas desacopladas** que componen Aethelgard v40, mostrando el flujo exacto desde los estímulos del mundo hasta la persistencia en SQLite y la retroalimentación hacia los subsistemas de sociedad viva.

![Arquitectura Cognitiva Desacoplada de Aethelgard v40](images/fig01_arquitectura_cognitiva_desacoplada.svg)

*Figura 1. Esquema de las cinco capas desacopladas de NPC Cognitive Lab (Aethelgard v40): (1) Mundo y Percepción con CogLOD, (2) Fast Decision Gate en submilisegundos (Sistema 1), (3) Enrutador Dual LLM Local lock-free (Sistema 2), (4) VanguardCognitiveCortex 6-modal con RRF 5-canales y Dreaming, y (5) Motores de Sociedad Viva (Fases 3–8).*

### 2.1. Capa 1: Mundo Encarnado, Psique y Percepción (`core/`)

Cada uno de los **205 habitantes** (cargados en copias aisladas desde [`core/data/world_catalog_npcs.json`](../../core/data/world_catalog_npcs.json) a través de [`core/world_catalog.py`](../../core/world_catalog.py)) no es un perfil plano, sino una entidad dotada de:
* **Identidad fija y hoja de personaje (`core/character_sheet.py`):** nombre, edad, género, estilo cognitivo, valores nucleares, oficio, residencia, lugar de trabajo, turno (`diurnal`/`nocturnal`), inventario tangible en Monedas de Plata (`core/spatial_affordances.py`) e historial biográfico acotado.
* **Psique profunda (`core/psyche.py`):** sueños y esperanzas (`dreams_and_hopes`), anhelo existencial único del catálogo (`existential_longing`), miedos racionales, pasiones, aversiones y **fobias irracionales diferenciadas por oficio y bioma** (por ejemplo, claustrofobia por derrumbes en mineros de Peña Gris, pánico a incendios en panaderos/posaderos, vértigo en vigías alpinos), que penalizan causalmente los destinos en el planificador de utilidad.
* **Estado afectivo continuo PAD y kinésica FACS (`core/emotions.py`, `core/kinesics.py`):** coordenadas tridimensionales *Pleasure–Arousal–Dominance* que modulan tanto el tono del diálogo como la recuperación emocional congruente y la expresión somática/proxémica.
* **Reloj circadiano y microclimas topológicos (`core/chronos_weather.py`, `core/spatial_topology.py`):** reloj de 96 ticks/día (15 minutos simulados por tick), estaciones dinámicas y microclimas independientes por bioma capaces de cortar físicamente rutas inter-bioma.
* **Teoría de la Mente recursiva (`core/theory_of_mind.py`):** modelos mentales sobre terceros (`suspicion_level`, intención inferida, creencias de 2.º orden y detección dinámica de contradicciones frente al almacén bi-temporal).

### 2.2. Capa 2: Fast Decision Gate — Sistema 1 en Submilisegundos (`core/decision_gating.py`)

Inspirado en el principio *"The LLM writes, the decision model judges"* de *Hindsight Models* [13] y en la ejecución local de *GARP* [6], toda interacción del jugador atraviesa primero [`FastDecisionGate.evaluate_request()`](../../core/decision_gating.py) antes de tocar el LLM:
* **Freno axiológico y de dignidad (`BLOCK_ETHICAL_VIOLATION`):** rechaza en `0 ms` y `0 tokens` proposiciones denigrantes, coacciones o violaciones morales con respuestas coherentes al rol del NPC.
* **Ejecución causal de habilidades procedimentales (`EXECUTE_PROCEDURAL_SKILL`):** si el jugador pide un producto o receta aprendida en `SkillLibrary`, la compuerta comprueba precondiciones físicas (ubicación de taller/cocina, herramientas, ingredientes) y ejecuta o informa exactamente qué falta, evitando alucinaciones.
* **Resolución fáctica directa (`ANSWER_FROM_BITEMPORAL`):** ante preguntas verificables presentes en el almacén bi-temporal (precios, secretos sembrados, alertas de estafa), responde al instante desde memoria estructurada sin consumir tokens.
* **Escalamiento selectivo (`ESCALATE_TO_SYSTEM2`):** solo las conversaciones abiertas, creativas, emocionales o existenciales escalan a la Capa 3.

### 2.3. Capa 3: Enrutador Dual de LLM Local y Concurrencia *Lock-Free* (`core/llm_client.py`)

Para equilibrar calidad discursiva y velocidad en hardware local sin GPU de centro de datos, [`LMBionicClient`](../../core/llm_client.py) implementa un **Enrutador Dual** sobre LM Studio (o cualquier endpoint OpenAI-compatible en `http://localhost:1234/v1`) usando conexiones `http.client` directas a `127.0.0.1` (evitando bloqueos por proxies de sistema en Windows):

| Nivel de Ruta | Modelo de Referencia | Tareas Asignadas | Presupuesto `max_tokens` | Comportamiento Observado |
|---|---|---|---:|---|
| **Primario (`primary`)** | `google/gemma-4-e2b` | Hablante principal de sala, susurros ToM directos, deliberación Sistema 2 | `512` *(cubre tokens internos de razonamiento)* | Alta riqueza psicológica y acotaciones escénicas en 3.ª persona |
| **Rápido (`fast`)** | `lfm3-1.7b` | Comentarista secundario, diálogos espontáneos NPC↔NPC, *Dreaming*, ExpeL, extracción JSON | `200` | **~4× más rápido en CPU** (`~6,2 tok/s` medidos en vivo) |

Para impedir el *thrashing* (descarga y recarga continua de modelos desde disco si LM Studio tiene *Auto-Evict* activo), `check_server_status()` consulta el endpoint nativo `/api/v0/models` mediante `base_url_override` (sin mutar `self.endpoint_url`, garantizando *thread-safety*) y solo activa el modo dual cuando **ambos** modelos reportan `state == "loaded"` en RAM. Además, en [`core/services/chat_service.py`](../../core/services/chat_service.py) y [`server.py`](../../server.py), la inferencia HTTP se ejecuta **fuera de `state_lock`**, por lo que las lecturas concurrentes del panel web responden en milisegundos incluso durante generaciones largas en CPU.

### 2.4. Capa 4: Córtex Cognitivo Unificado 6-Modal y Recuperación RRF 5-Canales (`memory/`)

El núcleo mnémico [`VanguardCognitiveCortex`](../../memory/cognitive_cortex.py) organiza la experiencia del NPC en **seis modalidades persistentes** (Tabla 1), sintetizando patrones de *MemoryLake* [14], *MemoryLayer* [12], *Letta* [8, 9], *Zep/Graphiti* [11, 25], *Voyager* [2] y *A-MEM* [30].

| Modalidad | Módulo / Estructura | Función Cognitiva | Presupuesto en Prompt |
|---|---|---|---|
| **1. Core Memory** | [`memory/core_memory.py`](../../memory/core_memory.py) (`CoreMemoryManager`) | Bloques XML fijos auto-editables (`<persona>`, `<human>`, `<active_task>`, `<scratchpad>`, `<skills>`) | Fijo y acotado (~80–160 tok) |
| **2. Bi-Temporal (`FACT`)** | [`memory/bi_temporal.py`](../../memory/bi_temporal.py) (`BiTemporalMemoryStore`) | Tripletas `(sujeto, predicado, valor)` con `event_tick`, `asserted_tick`, `valid_until_tick` y `as_of(tick)` | `0` en reposo; inyección puntual |
| **3. Episódica (`EVENT`/`DIALOGUE`)** | [`memory/cognitive_cortex.py`](../../memory/cognitive_cortex.py) | Vivencias con valencia PAD, procedencia (`direct_experience`, `social_transmission`, `literature`) y enlaces **A-MEM** | Recuperación selectiva Top-K |
| **4. Semántica / Relacional** | Grafo de entidades + `spreading_activation()` | Aristas tipadas (`FAMILY_OF`, `SPOUSE_OF`, `MENTOR_OF`, `SUSPECTS`, `TRUSTS`, `REQUIRES`, `PAIRS_WELL_WITH`) | Canal 3 de RRF (2 saltos) |
| **5. Procedimental (`SKILL`)** | [`memory/skill_library.py`](../../memory/skill_library.py) (`ExecutableSkill`) | Recetas y protocolos ejecutables con herramientas, materiales, estación y nivel de maestría evolutivo | `0` en reposo; ejecutable en S1 |
| **6. Archivística y Reflexiva (`ARCHIVAL`/`REFLECTION`)** | [`memory/knowledge_ingestion.py`](../../memory/knowledge_ingestion.py), [`memory/dreaming.py`](../../memory/dreaming.py) | Tratados completos indexados fuera del prompt + lecciones inductivas ExpeL/Reflexion y consolidación nocturna | Bajo demanda / resumen |

#### Formulación Matemática de la Recuperación Híbrida RRF 5-Canales

Ante una consulta $q$ en el instante $t$ con valencia afectiva actual $v_{\text{cur}}$, `retrieve_hybrid_detailed()` puntúa los recuerdos activos $d \in \mathcal{M}$ combinando cinco canales heterogéneos mediante **Reciprocal Rank Fusion (RRF)** ponderada:

$$\mathrm{RRF}(d) = \sum_{c \in \{V, B, G\}} \frac{w_c \cdot \mathbb{I}[s_c(d) > \tau_c]}{k + \mathrm{rank}_c(d)} + \alpha \cdot s_V(d) + \sum_{c \in \{R, S\}} \frac{w_c \cdot g(d)}{k + \mathrm{rank}_c(d)}$$

donde:
* $s_V(d) = \max(0, \cos(\mathbf{e}_q, \mathbf{e}_d))$ es la similitud coseno con vectores densos **ONNX CPU 384d** (`paraphrase-multilingual-MiniLM-L12-v2` vía `fastembed`, con *lazy batch embedding* para evitar bloqueos en ticks y respaldo automático a proyección densa NumPy 256d), con $w_V = 2{,}2$, $\tau_V = 0{,}04$ y $\alpha = 0{,}16$.
* $s_B(d)$ es la puntuación **Okapi BM25** ($k_1 = 1{,}5$, $b = 0{,}75$) sobre tokens pre-tokenizados y cacheados con normalización y *stemming* en español (`@lru_cache`), con $w_B = 1{,}4$.
* $s_G(d)$ es la activación máxima obtenida por **Spreading Activation** (hasta 2 saltos, decaimiento $0{,}6$) en el grafo de entidades, con $w_G = 1{,}15$.
* $s_R(d) = \exp(-\lambda \cdot (t - t_d))$ mide la recencia y $s_S(d) = 0{,}45 \cdot \mathrm{imp}(d) + 0{,}35 \cdot \mathrm{conf}(d) + 0{,}20 \cdot (1 - \frac{|v_{\text{cur}} - v_d|}{2})$ mide la saliencia y congruencia PAD ($w_R = 0{,}28$, $w_S = 0{,}38$).
* **Compuerta semántica $g(d)$:** vale $1{,}0$ si existe señal en vector ($\ge 0{,}22$), BM25 ($> 0$) o grafo ($> 0$), y se atenúa a $0{,}25$ en caso contrario. Esta compuerta evita que distractores recientes irrelevantes desplacen hitos clave de meses atrás.
* Finalmente, las 3 semillas mejor puntuadas propagan un refuerzo asociativo a través de los enlaces retrospectivos **A-MEM** (`linked_memory_ids`) inspirados en el método Zettelkasten [30] y *HippoRAG 2* [23].

#### Flujo Completo de un Turno Interactivo

```mermaid
sequenceDiagram
    autonumber
    actor Jugador
    participant API as server.py / ChatService
    participant Gate as FastDecisionGate (S1)
    participant Cortex as VanguardCognitiveCortex
    participant Router as Dual LLM Router (S2)
    participant World as Sociedad Viva (ToM/Rep/Eco)

    Jugador->>API: /say o /whisper (mensaje)
    API->>Cortex: Fase 1 (con state_lock): hidratar NPC + briefing RRF
    API->>Gate: Evaluar ética, precondiciones Skill y hechos Bi-Temporales
    alt Resoluble en Sistema 1 (< 1 ms, 0 tokens)
        Gate-->>API: Respuesta causal directa (0 tokens)
    else Interacción abierta / deliberativa
        API->>Router: Fase 2 (SIN state_lock): Gemma 4 (primario) o LFM3 (secundario)
        Router-->>API: Respuesta + posibles <memory_ops> (Letta)
    end
    API->>Cortex: Fase 3 (con state_lock): aplicar <memory_ops> + registrar DIALOGUE + A-MEM
    API->>World: Verificar veracidad ToM + actualizar PAD + detectar acto reputacional
    API-->>Jugador: Respuesta con acotación escénica y telemetría cognitiva
```

### 2.5. Capa 5: Autonomía Real y Sociedad Viva (Fases 3–8)

Sobre el córtex cognitivo se articulan seis motores interdependientes que convierten Aethelgard en un laboratorio de dinámica social emergente:
1. **Autonomía D2A + Utility GOAP + HTN + ExpeL (`autonomy_engine.py`, `planner.py`, `experiential_learning.py`):** inspirado en *D2A* [15], *Humanoid Agents* [16], *ExpeL* [21] y *Reflexion* [22], cada NPC evalúa 9 metas competitivas (`REST_AT_HOME`, `WORK_CRAFT`, `SOCIALIZE_LEISURE`, `SEEK_SHELTER`, `INVESTIGATE_ATTRACTOR`, `EXECUTE_HTN_STEP`, `PURSUE_HOBBY`, `PURSUE_ASPIRATION`, `STUDY_SELF_DIRECTED`), destila reglas experienciales reutilizables sin reentrenar pesos y consolida su maestría durante el sueño nocturno (`memory/dreaming.py`).
2. **Reputación y Comercio en Bucle Cerrado (`reputation_commerce.py`, `social_diffusion.py`):** las buenas acciones generan descuentos de gratitud (`-20%`) persistentes durante semanas; las estafas generan recargos (`+30%`), bloqueo comercial y difusión gremial de alertas entre NPCs que coinciden en salas.
3. **Economía Territorial y Gobernanza Emergente (`governance_engine.py`, `agency_tools.py`, `resource_market.py`):** los cortes climáticos de pasos reducen la reposición de materias primas de esos biomas y elevan precios; los NPCs comercian bilateralmente, firman contratos, piden préstamos, financian obras comunales y convocan asambleas legislativas donde votan según su facción, utilidad económica, afinidad familiar y recuerdos bi-temporales.
4. **Parentesco de 3 Generaciones, Demografía y Mentoría (`kinship_engine.py`, `social_bonds_engine.py`):** red genealógica real (padres, hijos, hermanos, abuelos, nietos, tíos, sobrinos, primos, políticos), bloqueo estricto de consanguinidad, matrimonios y divorcios bi-temporales, gestación y nacimientos dinámicos de nuevos NPCs (modos `lab` y `realistic` con mortalidad/herencia opcional) y mentoría con clonación real de `ExecutableSkill`.
5. **Secretos y Drama con ToM de 2.º Orden (`secrets_and_drama_engine.py`):** relaciones extramatrimoniales modeladas mediante creencias asimétricas (quién sabe qué, testigos presenciales en salas, filtración selectiva por rumor y exposición formal con impacto en matrimonios, vínculos y emociones PAD).
6. **Salud y Orden Comarcal (`health_justice_engine.py`):** 6 curanderas autónomas que diagnostican y tratan brotes de dolencias y 18 guardias que investigan denuncias, aplican multas ingresadas en la tesorería comunal y ejecutan detenciones temporales.

---

## 3. El Banco de Pruebas Experimental: Topología, Activos y Escala Poblacional

### 3.1. Topología Espacial de 20 Biomas y 30 Pasos Inter-Bioma

La **Figura 2** se genera directamente a partir de las coordenadas y aristas reales de [`SpatialTopologyNetwork`](../../core/spatial_topology.py) y de la distribución inicial de [`WorldServer`](../../core/world_server.py). Los 30 pasos se clasifican en 6 regímenes físicos (`road`, `forest_trail`, `high_mountain_pass`, `maritime_channel`, `mine_shaft`, `wetland_ford`), cada uno con condiciones meteorológicas específicas de bloqueo que obligan a los NPCs a buscar refugio, aprender lecciones *ExpeL* de prudencia y disparan choques de oferta en `CityResourceMarket`.

![Topología real de 20 biomas y 30 pasos inter-bioma de Aethelgard](images/fig02_topologia_20_biomas_aethelgard.svg)

*Figura 2. Grafo topológico real de Aethelgard (`SpatialTopologyNetwork`): 20 biomas, 30 pasos inter-bioma diferenciados por régimen físico, 162 salas y número inicial de habitantes por bioma.*

### 3.2. Representación Visual Procedimental del Entorno

El laboratorio web y la API REST (`/api/avatar`, `/api/location/image`) generan deterministamente activos vectoriales SVG a partir de la ontología de cada personaje y estancia mediante [`core/visual_assets.py`](../../core/visual_assets.py) (y su réplica cliente en [`web/avatars_svg.js`](../../web/avatars_svg.js)). La **Figura 3** muestra una selección real de 6 protagonistas clave (posadera, panadero, cocinera, tasador aduanero, herbolaria y centinela) junto a 6 estancias emblemáticas del valle, la cantera, la costa y la alta montaña.

![Activos visuales procedimentales reales de Aethelgard](images/fig05_activos_visuales_aethelgard.svg)

*Figura 3. Retratos SVG y viñetas de salas generados directamente por `core/visual_assets.py` a partir de atributos reales del catálogo (`core/data/world_catalog_npcs.json` y `core/world_catalog.py`).*

### 3.3. Estratificación CogLOD, Facciones y Rendimiento Real del Motor

Para simular 205 habitantes en tiempo real sin degradar la CPU, el motor emplea **Cognitive Level of Detail (`core/cog_lod.py`)**, asignando dinámicamente cada NPC a uno de tres niveles según su distancia topológica al foco del jugador (Figura 4A):
* **Tier 1 (Foco activo, 27 NPCs — 13,2 %):** simulación completa en cada tick, diálogo emergente y prioridad de inferencia LLM.
* **Tier 2 (Biomas adyacentes, 68 NPCs — 33,2 %):** evaluación GOAP con memoización sin pérdida por régimen circadiano y homeostasis acoplada.
* **Tier 3 (Fondo estadístico, 110 NPCs — 53,7 %):** actualización de desplazamientos cada 4 ticks y progresión de fondo `O(1)`.

Mediante perfilado empírico con `cProfile` y `tracemalloc` sobre **480 ticks (5 días simulados)**, identificamos y eliminamos tres cuellos de botella críticos (Bloque 1, commit `ed3671b`): (a) memoización sin pérdida de `UtilityGOAPPlanner.choose_action()` para NPCs no hidratados y salto del bucle fóbico cuando no existen fobias (~69 % de la CPU inicial); (b) caché `@lru_cache(maxsize=16384)` en `normalize_spanish()` y `stem_spanish_token()`, más precomputado de biomas adyacentes en `_refresh_cog_lod_tiers()`; y (c) uso estricto de `lazy_embed=True` en eventos rutinarios de tick para desplazar la inferencia ONNX a lotes vectorizados bajo demanda. El resultado medido se recoge en la **Figura 4B**: una aceleración de **4,8×** en población base (`5,49 → 1,14 ms/tick`) y de **2,5×–3,0×** en simulación completa con 8 agentes hidratados y mercado (`14,28 → 4,73–5,80 ms/tick`), con un consumo de **~42 MB de RAM**.

![Estratificación CogLOD, facciones políticas y ganancia real de rendimiento por tick](images/fig04_ecosistema_poblacional_coglod_facciones.svg)

*Figura 4. (A) Distribución real de los 205 habitantes de Aethelgard por nivel CogLOD y por las 4 facciones políticas (`GovernanceEngine`). (B) Latencia media por tick medida antes y después de las optimizaciones del Bloque 1 sobre 480 ticks (5 días completos).*

---

## 4. Síntesis de Evidencia Empírica: Evaluación a 91 Días y 20 Benchmarks

### 4.1. Córtex Desacoplado v40 frente a *Full-History Prompt Stuffing* (1 a 91 Días)

Para validar cuantitativamente la hipótesis central del proyecto sin recurrir a pruebas tautológicas, [`ComparativeArchitectureEvaluator`](../../experiments/comparative_llm_eval.py) ejecuta un escenario longitudinal de **91 días simulados (8.806 ticks)** acumulando ruido realista (jornadas, desplazamientos, comercios, asambleas, nacimientos dinámicos, secretos y sucesos de salud/justicia) y evalúa **12 consultas transversales** en cinco horizontes (Días 1, 7, 14, 30 y 91). Los resultados exactos guardados en [`data/comparative_eval_report.json`](../../data/comparative_eval_report.json) se visualizan en la **Figura 5**.

![Evaluación comparativa longitudinal de 1 a 91 días — Exactitud y coste en tokens](images/fig03_comparativa_91_dias_tokens_precision.svg)

*Figura 5. Comparativa empírica de 1 a 91 días (`data/comparative_eval_report.json`): (A) exactitud sostenida del 100 % (12/12) en Córtex Desacoplado v40 frente al colapso al 25 % (3/12) en Full-History 4K y 8K; (B) presupuesto casi constante (~565 tokens) frente a la explosión lineal del historial completo (50.359 tokens en el Día 91, ahorro del 98,9 %).*

Dos resultados merecen especial énfasis científico:
1. **Inmunidad al horizonte temporal:** entre el Día 1 y el Día 91 (un incremento de **42,7×** en el tamaño del historial bruto), el coste medio por consulta de v40 apenas varía un **+9,9 %** (`513,8 → 564,9` tokens), manteniendo `12/12` aciertos en los cinco horizontes.
2. **Fallo dual del *prompt stuffing*:** ya en el Día 1, *Full-History* solo acierta `8/12` (67 %) porque carece de semántica bi-temporal `as_of(tick)` y de aislamiento de creencias de ToM de 2.º orden; a partir del Día 7 la ventana de 4K comienza a truncar hitos críticos (cayendo a `3/12`, 25 %), y en el Día 91 incluso una ventana de 8K sufre el mismo colapso (`3/12`, 25 %).

### 4.2. Batería de 20 Benchmarks Científicos Reproducibles

Todo cambio en el código se audita mediante el paquete [`experiments/benchmarks/`](../../experiments/benchmarks/) (`python -m experiments.benchmarks`), estructurado en tres módulos temáticos que validan **20 propiedades científicas no tautológicas**:

| Módulo | Benchmarks Incluidos (#1 al #20) | Dimensión Auditada | Resultado |
|---|---|---|---|
| [`memory_benchmarks.py`](../../experiments/benchmarks/memory_benchmarks.py) | `#1` Bi-Temporal `as_of`, `#2` RRF 5-Canales vs. Léxico, `#3` ToM Contradicción + Sally-Anne 2.º orden, `#4` Fast Decision Gate (latencia y ahorro), `#5` Deriva de personalidad y sueño, `#6` Escalabilidad CogLOD 205 NPCs | Retención, precisión MRR/Recall@K, F1 ToM, latencia S1 y throughput | **6/6 PASS** |
| [`autonomy_benchmarks.py`](../../experiments/benchmarks/autonomy_benchmarks.py) | `#7` Gratitud longitudinal (semanas), `#8` Fraude y rumor gremial, `#9` Tratado→Mercado, `#10` D2A/Afición/Aspiración/Diario, `#11` Estudio autónomo + ExpeL, `#12` Diálogo emergente + ONNX 384d, `#13` LongMemEval/LoCoMo 20Q + Ablación multi-semilla + HTN, `#14` Estabilidad longitudinal Fase 5 | Aprendizaje continuo, bucle cerrado documental, ablación de canales y estabilidad multi-semana | **8/8 PASS** |
| [`society_benchmarks.py`](../../experiments/benchmarks/society_benchmarks.py) | `#15` Clima→Mercado + Comercio bilateral + Préstamos, `#16` Asambleas, leyes, boicot y SQLite, `#17` Genealogía, bodas, nacimientos, mentoría y SQLite, `#18` Infidelidad, ToM 2.º orden, exposición y sesgo familiar, `#19` Curanderas, guardias, multas y detenciones, `#20` Comparativa Desacoplado vs. Full-History | Emergencia económica, política, demográfica, social, judicial y validez externa comparativa | **6/6 PASS** |

---

## 5. Ingeniería de Software, Modularidad y Reproducibilidad

Una arquitectura cognitiva brillante pierde valor científico si el código que la sostiene es monolítico, frágil o imposible de auditar. Por ello, antes de congelar el escenario experimental se ejecutaron tres bloques sistemáticos de auditoría y refactorización (`ed3671b`, `3d257f1`, `f144793`), representados en el diagrama de módulos siguiente:

```mermaid
flowchart LR
    subgraph Entrypoints["Puntos de Entrada (Despacho O(1))"]
        SRV["server.py (234 L)"] --> ROUTES["core/api_routes.py (36 GET + 36 POST)"]
        CLI["main.py (139 L)"] --> CMDS["core/cli_commands.py (CLI_COMMAND_HANDLERS)"]
        INSP["inspect_brain.py"]
    end

    subgraph Facade["Núcleo Modular (Facade + Servicios)"]
        WS["core/world_server.py (538 L)"]
        WS --> S1["services/chat_service.py"]
        WS --> S2["services/agent_brain_service.py"]
        WS --> S3["services/economy_politics_service.py"]
        WS --> CAT["world_catalog.py + data/world_catalog_npcs.json"]
        WS --> SIM["autonomous_simulation.py + autonomy_engine.py"]
        WS --> SOC["governance + kinship + bonds + secrets + health_justice"]
    end

    subgraph MemoryBench["Memoria & Evaluación"]
        MEM["memory/ (Cortex 6-Modal, RRF/ONNX, Dreaming)"]
        BENCH["experiments/benchmarks/ (20 Benchmarks)"]
        TESTS["tests/ (67 Tests Pytest)"]
    end

    subgraph WebUI["Frontend Modular (0 inline CSS/JS)"]
        HTML["web/index.html (1.793 L)"]
        HTML --> CSS["styles.css"]
        HTML --> JS["offline_data + avatars_svg + app + brain_modal + lab_ui + cartography_engine"]
    end

    ROUTES --> WS
    CMDS --> WS
    WS --> MEM
    BENCH --> WS
    SRV --> HTML
```

Los hitos clave de calidad de ingeniería verificados en el repositorio son:
* **Eliminación de monolitos:** `core/world_catalog.py` pasó de 5.302 a **434 líneas** (−91,8 %); `web/index.html` de 7.323 a **1.793 líneas** (−75,5 %, con 0 CSS/JS inline y resolución estática verificada del 100 % de los handlers `onclick`); `core/world_server.py` de 1.810 a **538 líneas** (−70,3 %); `server.py` de 833 a **234 líneas** (−71,9 %); `main.py` de 942 a **139 líneas** (−85,2 %); y `experiments/benchmarks.py` (1.756 L) se reorganizó en paquete modular.
* **Seguridad, concurrencia e higiene:** protección estricta contra *path traversal* y extensiones arbitrarias en `/api/persistence/*`, E/S HTTP hacia el LLM desacoplada del `state_lock` global, **0 bloques `except ...: pass` silenciosos** en los 95 archivos `.py`, y techos/poda conservando registros activos en todas las colecciones históricas para horizontes multi-año.
* **Reproducibilidad inmediata:** `pip install -r requirements.txt` seguido de `python -m pytest` reproduce los **67 tests** (en 14 módulos, incluyendo los **20 benchmarks** y la suite de *Cognitive Seeding*) sin requerir servicios cloud ni claves externas.

---

## 6. Hoja de Ruta de la Serie de Artículos Científicos

Este Artículo 01 establece el marco general. Los cinco artículos siguientes diseccionarán cada subsistema a nivel de algoritmo, estructura de datos, trazas reales y evaluación estadística:
* **[Artículo 02](02_cortex_6modal_bitemporal_core_memory_rrf.md):** Córtex 6-Modal, Memoria Bi-Temporal, Core Memory (Letta), RRF 5-Canales (ONNX 384d + BM25 + Spreading Activation + A-MEM) y estudio de ablación multi-semilla. *(Publicado)*
* **[Artículo 03](03_fast_decision_gating_sistema12_enrutador_dual_llm.md):** *Fast Decision Gating* en submilisegundos, arquitectura dual Sistema 1 / Sistema 2 y Enrutador Dual LLM (`Gemma 4 E2B` + `LFM3 1.7B`). *(Publicado)*
* **[Artículo 04](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md):** Autonomía D2A + Utility GOAP + HTN + ExpeL/Reflexion, consolidación en reposo (*Dreaming*), ingesta documental en 4 capas y Cognitive LOD (`19,54×`). *(Publicado)*
* **[Artículo 05](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md):** Sociedad emergente: economía clima→mercado, gobernanza de 4 facciones, genealogía de 3 generaciones, demografía viva, vínculos 5D, secretos ToM de 2.º orden, salud comunitaria y justicia comarcal (`8/8` benchmarks PASS). *(Publicado)*
* **[Artículo 06](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md):** Evaluación comparativa a `91` días (`98,9 %` ahorro), batería completa de `20/20` benchmarks científicos, simulaciones pareadas a `90` días con LLM local, perfilado CPU/RAM/SQLite (`cProfile`/`tracemalloc`/`WAL`), ingeniería `67` tests y protocolo de reproducibilidad. *(Publicado — Serie 6/6 Completa)*
* **[Subserie de Casos de Estudio · El Salón de las Rosas (`6/6`)](salon_de_las_rosas/README.md):** Estudio empírico longitudinal a `90` días (`8.640` ticks) sobre una sala nocturna completa (`casa_meretrices`) y sus `5` residentes con *Cognitive Seeding* de 8 capas (`15/15` recall semántico en vivo en `Gemma 4 E2B`). *(Publicado)*

---

## 7. Referencias Bibliográficas

Todas las referencias siguientes han sido contrastadas e indexadas en el compendio documental del laboratorio ([`fuentes_memoria_npc.txt`](../../fuentes_memoria_npc.txt)):

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* arXiv:2304.03442. https://arxiv.org/abs/2304.03442
2. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
3. **Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024).** *Large Language Models and Games: A Survey and Roadmap.* arXiv:2402.18659. https://arxiv.org/abs/2402.18659
4. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
5. **Mian et al. (2026).** *LLM-Based NPCs in Video Games: A Systematic Mapping Study.* arXiv:2611.05427. https://arxiv.org/abs/2611.05427
6. **Molino et al. (2026).** *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine.* arXiv:2611.11064. https://arxiv.org/abs/2611.11064
7. **Bhardwaj et al. (2026).** *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane.* arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1
8. **Letta / UC Berkeley (2024–2026).** *Agent Memory: How to Build Agents That Learn and Remember* & *Memory Blocks (Core Memory) / Dreaming Documentation.* https://www.letta.com/blog/agent-memory/ · https://docs.letta.com/v1-sdk/memory/memory-blocks · https://docs.letta.com/configuration/memory
9. **Monigatti, L. (2024).** *Virtual Context Management with MemGPT and Letta.* https://www.leoniemonigatti.com/blog/memgpt.html
10. **Mem0 AI (2025).** *mem0: The Memory Layer for AI Agents.* GitHub Repository. https://github.com/mem0ai/mem0
11. **Zep AI (2024–2025).** *Introducing Zep & Graphiti Temporal Knowledge Graph Strategy.* https://www.getzep.com/blog/introducing-zep-memory-ai/ · https://www.getzep.com/blog/announcing-a-new-direction-for-zeps-open-source-strategy/
12. **Scitrera / MemoryLayer (2025–2026).** *MemoryLayer: Memory Infrastructure for AI Agents.* https://github.com/scitrera/memorylayer · https://memorylayer.ai/
13. **Vectorize.io (2026).** *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers (Fast Decision Gating).* https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models
14. **MemoryLake (2026).** *Persistent AI Memory for Games & 9 Best Memory Systems for AI Game NPCs & Worlds in 2026.* https://www.memorylake.ai/solutions/games · https://www.memorylake.ai/en/blogs/best-memory-systems-for-ai-game-npcs-and-worlds
15. **Wang, Y., Chen, Y., Zhong, F., Ma, L., & Wang, Y. (2024).** *Simulating Human-like Daily Activities with Desire-driven Autonomy (D2A).* ICLR / arXiv:2412.06435. https://arxiv.org/abs/2412.06435
16. **Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023).** *Humanoid Agents: Platform for Simulating Human-like Generative Agents.* arXiv:2310.05418. https://arxiv.org/abs/2310.05418
17. **Vezhnevets, A. S., et al. (Google DeepMind, 2023).** *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia.* arXiv:2312.03664. https://arxiv.org/abs/2312.03664
18. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691
19. **Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023).** *CoALA: Cognitive Architectures for Language Agents.* TMLR / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
20. **Kaiya, Z., et al. (2023).** *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions.* arXiv:2310.02172. https://arxiv.org/abs/2310.02172
21. **Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2023).** *ExpeL: LLM Agents Are Experiential Learners.* AAAI / arXiv:2308.10144. https://arxiv.org/abs/2308.10144
22. **Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023).** *Reflexion: Language Agents with Verbal Reinforcement Learning.* NeurIPS / arXiv:2303.11366. https://arxiv.org/abs/2303.11366
23. **Jiménez Gutiérrez, B., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025).** *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2).* arXiv:2502.14802. https://arxiv.org/abs/2502.14802
24. **Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025).** *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory.* arXiv:2504.19413. https://arxiv.org/abs/2504.19413
25. **Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025).** *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956. https://arxiv.org/abs/2501.13956
26. **Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024).** *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.* ICLR / arXiv:2410.10813. https://arxiv.org/abs/2410.10813
27. **Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024).** *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo).* ACL / arXiv:2402.17753. https://arxiv.org/abs/2402.17753
28. **Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024).** *Generative Agent Simulations of 1,000 People.* arXiv:2411.10109. https://arxiv.org/abs/2411.10109
29. **Supermemory AI (2025–2026).** *Memory Engine for AI: A Brain-Inspired Design.* https://supermemory.ai/blog/memory-engine/ · https://github.com/supermemoryai/supermemory
30. **Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025).** *A-MEM: Agentic Memory for LLM Agents.* arXiv:2502.12110. https://arxiv.org/abs/2502.12110
