# Artículo V2-03 — Ciencia Autónoma, Invención Composable y Sandbox DSL de Reglas del Mundo

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Índice de la Serie Científica v2](README.md) · ◀️ [Artículo V2-02: Historia Causal y Continuidad en 7 Capas](02_historia_causal_percepciones_y_continuidad_generacional.md) · ▶️ [Artículo V2-04: Multiescala y Multi-Sociedad](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · ⏳ [Casos de Estudio Longitudinales (90d → 300a)](estudios_longitudinales/README.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](en/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [🇫🇷 Français](fr/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [🇩🇪 Deutsch](de/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md)
>
> **Serie:** NPC Cognitive Lab v2.0 — Documentación Científica Integral (Artículo **V2-03** de 06)  
> **Módulos auditados:** [`core/science_invention_engine.py`](../../core/science_invention_engine.py) · [`core/open_invention_generator.py`](../../core/open_invention_generator.py) · [`core/science_autonomy.py`](../../core/science_autonomy.py) · [`core/world_rules_dsl.py`](../../core/world_rules_dsl.py) · [`core/resource_market.py`](../../core/resource_market.py)  
> **Estado de verificación:** `182/182` tests `pytest` en verde · `all_invariants_ok = true` · Dataset empírico reproducible en [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`, `twin_seed=7777` + validación LLM en vivo `command-a` / `command-r7b`)

![Portada editorial de V2-03 — Taller científico, composición mecánica por puertos tipados y Sandbox DSL de conservación física](images/v2_03_portada_ciencia_autonoma_dsl.jpg)

---

## Resumen (*Abstract*)

Uno de los espejismos más frecuentes en las simulaciones multi-agente con Modelos de Lenguaje consiste en confundir la **retórica científica** con la **invención funcional**: un agente impulsado por un LLM puede proclamar con elocuencia que ha inventado un *"motor de energía perpetua"* o un *"acero irrompible"* sin realizar un solo experimento ni someter su diseño a leyes físicas verificables. Al extremo opuesto, los videojuegos clásicos recurren a **árboles tecnológicos cerrados y prefijados** (*tech trees*), que impiden toda emergencia genuina y fuerzan a dos civilizaciones paralelas a recorrer exactamente las mismas recetas preescritas.

Este tercer artículo de la **Serie v2** presenta la arquitectura de **Ciencia Autónoma, Invención Composable y Sandbox DSL** implementada en los Bloques `3`, `4`, `5` y `18` de **NPC Cognitive Lab v2.0**. El sistema descansa sobre cuatro pilares: (1) una **separación estricta en tres capas** —Realidad Física Determinista ([`PhysicalWorldModel`](../../core/science_invention_engine.py#L174)), Saber Individual Falsable y Saber Institucional— donde **`15` materiales base**, **`5` fuentes de energía** y **`9` mecanismos con puertos tipados** se combinan recursivamente bajo **3 sinergias clásicas y 4 leyes físicas abiertas basadas en propiedades** (sinterización refractaria, aleación en solución sólida, refuerzo intersticial de carbono y laminación compuesta en frío); (2) un **ciclo científico de 8 fases** (`observation → question → hypothesis → design → trial → replication → revision → communication`) con falsación popperiana real y cuatro niveles epistémicos (`heard_of → claims_to_know → performed_once → reproducible_mastery`); (3) un **generador de invenciones abierto sin techo** ([`core/open_invention_generator.py`](../../core/open_invention_generator.py) + [`ScienceAutonomyDriver`](../../core/science_autonomy.py)) que detecta necesidades reales del mundo, sintetiza aleaciones/máquinas composables, itera versiones (`v1 → v2 → v3`), registra productos comerciables en `CityResourceMarket` y soporta obsolescencia, pérdida y redescubrimiento; y (4) un **Sandbox DSL seguro de 4 puertas sin `eval`/`exec`** ([`WorldRuleExtensionEngine`](../../core/world_rules_dsl.py)) que valida extensiones de reglas físicas en una copia aislada (`copy.deepcopy`), exige justificación empírica previa, verifica **conservación acumulada de energía** ($\eta_{\text{base}} \cdot \prod_i m_i \le 1{,}0$) y ejecuta pruebas de regresión sobre todas las tecnologías previamente validadas.

En nuestra evaluación experimental controlada de **4 regímenes científicos**, el régimen `expressive_only` genera `12` ideas textuales pero **`0` tecnologías válidas y `0` productos en mercado**, mientras `scientific_autonomous` ejecuta `8` investigaciones, `16` hipótesis (**`10` falsadas = `62,5 %`**), `22` ensayos deterministas, **`8` tecnologías con `100 %` validez funcional**, `6` materiales emergentes, `8` productos en mercado y `2` extensiones DSL (`model_version = 1.2.0`). En la auditoría del Sandbox DSL, una mejora acotada (`0,88 × 1,08 = 0,950`) se activa limpiamente (`1.0.0 → 1.1.0`), mientras un segundo parche apilado (`0,88 × 1,166 = 1,026 > 1,0`) es bloqueado con cero mutación al mundo vivo. Finalmente, a lo largo de **300 años** (`CS-01 → CS-05`), Aethelgard acumula **`85` tecnologías**, **`74` materiales emergentes** y **`78` productos en mercado**, exhibiendo una **divergencia tecnológica del `94 %` y de materiales del `100 %` a 100 años (`96,6 %` en tecnologías a 300 años)** entre Mundos Gemelos con distintas semillas (`seed=2026` vs. `twin_seed=7777`) y demostrando pérdida y redescubrimiento real en `CS-04`.

**Palabras clave:** *Ciencia Autónoma Multi-Agente, Invención Composable, Falsación Popperiana, Física Determinista en 3 Capas, Adyacente Posible, Evolución Tecnológica Abierta, Sandbox DSL, Conservación de Energía Acumulada, Mundos Gemelos.*

---

## 1. Motivación Científica: Contra el "Teatro Científico" y los Árboles Tecnológicos Cerrados

Al estudiar la evolución tecnológica y científica en sistemas artificiales convergen tres tradiciones teóricas que rara vez se unen en una misma arquitectura ejecutable:
1. **Filosofía de la ciencia y falsacionismo:** Popper [1], Kuhn [2] y Lakatos [3] establecieron que el progreso científico no consiste en acumular afirmaciones verosímiles, sino en formular **hipótesis falsables competidoras**, contrastarlas contra una realidad empírica independiente del observador, refutar teorías erróneas y revisar el marco cuando surgen anomalías reproducibles.
2. **Teoría combinatoria de la invención y evolución abierta (*Open-Endedness*):** Arthur [4], Basalla [5], Kauffman (*Adjacent Possible*) [6] y Mokyr [7] demuestran que las tecnologías no emergen de listas cerradas, sino por **composición recursiva** de materiales, fuentes energéticas y mecanismos preexistentes —donde los materiales y herramientas creados en una generación se convierten en los bloques constructivos de la siguiente—.
3. **Sistemas de agentes autónomos con validación externa:** trabajos recientes como *Voyager* [8], *The AI Scientist* [9], *Concordia* [10] y los estudios sobre innovación abierta en entornos artificiales [11, 12] muestran que los LLMs son excelentes generadores de hipótesis y diseños candidatos, pero **pésimos jueces físicos**: sin un entorno determinista que evalúe límites térmicos, puertos de conexión y conservación energética, el modelo alucina invenciones imposibles.

**NPC Cognitive Lab v2.0** resuelve esta dicotomía aplicando la misma regla desacoplada que guio el Córtex Cognitivo: **el agente (heurístico o LLM) imagina, formula hipótesis y propone diseños; únicamente el modelo físico determinista (`PhysicalWorldModel`) decide si el material se sinteriza o arde, si la máquina funciona o colapsa, y si una nueva regla física respeta la termodinámica.**

---

## 2. Separación Física en 3 Capas y Leyes Composables Abiertas (`core/science_invention_engine.py`)

La **Figura 1** muestra la arquitectura completa que enlaza las tres capas epistemológicas, el validador de grafos de mecanismos por puertos tipados y el Sandbox DSL de cuatro puertas.

![Arquitectura de Ciencia Autónoma en 3 Capas, Invención Composable y Sandbox DSL](images/v2_03_fig01_arquitectura_ciencia_3capas_y_dsl.svg)

*Figura 1. Esquema integral del subsistema científico de NPC Cognitive Lab v2.0: Capa 1 (`PhysicalWorldModel`), Capa 2 (ciclo de 8 fases y niveles epistémicos individuales), Capa 3 (`OpenInventionGenerator`, mercado y archivo), validador determinista `validate_machine_graph()` y Sandbox DSL de 4 puertas (`core/world_rules_dsl.py`).*

### 2.1. Capa 1: Realidad Física Determinista (`PhysicalWorldModel`)

A diferencia de un inventario nominal de objetos, [`PhysicalWorldModel`](../../core/science_invention_engine.py#L174-L408) modela tres familias de primitivas cuantitativas:
- **`15` materiales base ([`MaterialSpec`](../../core/science_invention_engine.py#L44-L60)):** cada material posee `9` magnitudes continuas verificables —dureza escala tipo Mohs (`0–10`), fragilidad (`0–1`), densidad (`g/cm³`), elasticidad (`0–1`), resistencia térmica máxima (`°C`), conductividad (`0–1`), resistencia a la corrosión (`0–1`), coste de procesamiento y tasa base de defectos (`defect_rate`)— abarcando desde `arcilla` (`780 °C`), `madera_roble` (`240 °C`), `cobre` (`1 050 °C`) e `hierro` (`1 380 °C`) hasta `acero_inoxidable` (`1 450 °C`), `silicio_puro` (`1 410 °C`) y `grafito` (`2 200 °C`).
- **`5` fuentes de energía ([`EnergySourceSpec`](../../core/science_invention_engine.py#L64-L74)):** `lena_fuego` ($\eta = 0{,}42$, $T_{\max} = 820\text{ °C}$), `carbon_horno` ($\eta = 0{,}58$, $1\,320\text{ °C}$), `fuerza_humana` ($\eta = 0{,}65$), `corriente_fluvial` ($\eta = 0{,}72$) y `red_electrica` ($\eta = 0{,}88$, $1\,800\text{ °C}$), todas sometidas al invariante estricto $\eta \le 1{,}0$.
- **`9` mecanismos composables ([`MechanismSpec`](../../core/science_invention_engine.py#L78-L88)):** cada mecanismo declara explícitamente sus **puertos tipados** de entrada y salida (`input_ports → output_ports`), eficiencia, carga máxima, límite térmico y tasa de desgaste: `horno_barro`, `revestimiento_termico`, `fuelle_aire`, `rueda_hidraulica` (`[hydraulic] → [mechanical]`), `eje_engranaje`, `prensa_palanca` (`[mechanical, material] → [shaped_material]`), `recipiente_destilacion`, `turbina_generador` (`[mechanical] → [electrical]`) y `horno_induccion`.

### 2.2. Física Abierta y Recursiva de Mezclas (`evaluate_material_blend()`)

Para que los NPCs puedan descubrir materiales que **nunca fueron escritos a mano** —y volver a combinarlos en generaciones posteriores (composición recursiva, Bloque 5)—, [`evaluate_material_blend()`](../../core/science_invention_engine.py#L238-L408) parte de la media ponderada por proporciones normalizadas $f_i$ y evalúa **dos niveles de leyes físicas deterministas** (con perturbación reproducible acotada al $\pm 2\text{ \%}$ vía `zlib.crc32`):

1. **Tres sinergias históricas clásicas:**
   - *Sinterización refractaria* (`arcilla` + `arena_silice`, potenciada por `cal` a $T \ge 700\text{ °C}$): incrementa $T_{\max}$ hasta $+320\text{ °C} \cdot \text{flux}$ y reduce fragilidad/defectos.
   - *Aleación bronce* (`cobre` $75\text{–}94\text{ \%}$ + `estano` $6\text{–}25\text{ \%}$ a $T \ge 850\text{ °C}$): dureza $+2{,}4$, corrosión $+0{,}12$.
   - *Carburación ferrosa* (`hierro` + `carbon_vegetal` a $T \ge 1\,050\text{ °C}$): dureza $+2{,}2$, elasticidad $+0{,}15$, $T_{\max} +90\text{ °C}$.
2. **Cuatro leyes físicas universales basadas en propiedades (Bloque 5 — sin lista cerrada):**
   - **Ley A (Sinterización de matriz refractaria):** cualesquiera $\ge 2$ materiales con $\text{conductividad} \le 0{,}35$ y $T_{\max} \ge 750\text{ °C}$ (uno $\ge 1\,100\text{ °C}$) cocidos a $T \ge 800\text{ °C}$.
   - **Ley B (Aleación metálica por solución sólida):** cualesquiera $\ge 2$ conductores densos ($\text{cond.} \ge 0{,}50$, $\rho \ge 6{,}5$) fundidos a $T \ge 850\text{ °C}$, con ganancia proporcional a la diferencia de durezas $\Delta H$.
   - **Ley C (Refuerzo intersticial de carbono/grafito):** carbono/grafito de alta $T_{\max} \ge 1\,200\text{ °C}$ y baja densidad integrado en una matriz rígida a $T \ge 980\text{ °C}$.
   - **Ley D (Laminación compuesta a baja temperatura):** un material elástico ($\text{elasticidad} \ge 0{,}55$) combinado con una matriz rígida ($H \ge 4{,}0$) a $T \le 220\text{ °C}$ —ley responsable de compuestos reales descubiertos en Aethelgard como *Compuesto de Madera-Hierro* o *Laminado Compuesto de Agua-Hierro-Cobre (Gen 3)*—.
3. **Fallo térmico verificable:** si un componente orgánico ($T_{\max} < 300\text{ °C}$) con fracción $f_i \ge 0{,}25$ se somete a $T > 350\text{ °C}$, la mezcla arde (`valid = False`, dureza $\times 0{,}35$, defectos $+0{,}55$), falsando automáticamente las hipótesis erróneas del investigador.

---

## 3. El Ciclo Científico de 8 Fases, Invención Composable y Adopción Económica

El diagrama siguiente muestra el recorrido completo desde una necesidad o anomalía observada por un agente (`WorldNeedSensor`) hasta la validación física, el despliegue en `CityResourceMarket` y la eventual obsolescencia o redescubrimiento:

```mermaid
flowchart TD
    NEED["WorldNeedSensor: escasez mercado / fallo taller / clima / curiosidad"] --> OBS["1. Observación y 2. Pregunta (start_investigation)"]
    OBS --> HYP["3. Hipótesis Competidoras >= 2 (propose_hypothesis)"]
    HYP --> DES["4. Diseño y 5. Ensayo Determinista (run_material_experiment)"]
    DES --> FALS{"¿Predicción coincide con PhysicalWorldModel?"}
    FALS -->|"No -> FALSADA"| REV["status='falsified' -> 7. Revisión / Registro de WorldAnomaly"]
    FALS -->|"Sí -> SOPORTADA"| MAT["register_discovered_material() -> Nuevo MaterialSpec emergente"]
    MAT --> INV["OpenMachineGraphSynthesizer -> propose_and_validate_invention()"]
    INV --> GRAPH{"validate_machine_graph(): puertos, T_max, eff <= 1.0"}
    GRAPH -->|"Rechazado"| REV
    GRAPH -->|"Validado"| DEP["_deploy_technology_to_npc_and_market()"]
    DEP --> MKT["Nuevo producto en CityResourceMarket + ExecutableSkill + InheritedDocument"]
    MKT --> REP["6. Replicación y 8. Comunicación (adopters, v1 -> v2 -> v3)"]
```

### 3.1. Enrutamiento Cognitivo de Tareas Científicas y Cuatro Niveles Epistémicos

En [`core/science_autonomy.py#L36-L44`](../../core/science_autonomy.py#L36-L44), el mapa `SCIENTIFIC_TASK_ROUTING` coordina de forma explícita qué tareas escalan al modelo rápido, cuáles al primario y cuáles permanecen estrictamente deterministas:
- **Modelo rápido (`fast` / 2B):** `classify_observation` (`science_classify`), `propose_design_variation` (`science_variation`).
- **Modelo primario (`primary` / 4B+):** `generate_competing_hypotheses` (`science_hypothesis`), `interpret_contradiction` (`science_contradiction`), `design_open_invention` (`science_invention_design`).
- **Motor determinista (0 LLM):** `validate_physics_and_limits` (`deterministic_engine`).

Al mismo tiempo, cada NPC mantiene un **estado epistémico graduado** por concepto o tecnología (`EPISTEMIC_LEVELS`: `heard_of` → `claims_to_know` → `performed_once` → `reproducible_mastery`), evitando que un simple rumor sobre una prensa hidráulica convierta mágicamente al oyente en maestro fabricante.

### 3.2. Ciclo de Vida Completo de una Tecnología (Madurez, Obsolescencia, Pérdida y Redescubrimiento)

Toda invención validada queda documentada en un [`TechnologyRecord`](../../core/science_invention_engine.py#L143-L171) que evoluciona a través de estados verificables y se acopla al mercado y a la continuidad generacional:

```mermaid
stateDiagram-v2
    [*] --> concept: Propuesta inicial
    concept --> prototype: Primer ensayo en taller
    prototype --> validated: validate_machine_graph() PASS
    validated --> reproducible: 1.ª replicación independiente (replicate_and_adopt)
    reproducible --> industrializable: Múltiples adoptantes + documento archivado
    industrializable --> diffused: Adopción comunitaria + producto en CityResourceMarket
    diffused --> obsolete: Superada por versión superior v2/v3 (mark_technology_obsolete)
    validated --> lost: Incendio / muerte sin sucesor ni archivo (mark_technology_lost)
    diffused --> lost: Colapso institucional o pérdida documental
    lost --> rediscovered: Nuevo investigador reconstruye diseño (rediscover_technology -> evt rediscovery)
    rediscovered --> validated: Reincorporada al catálogo físico y económico
```

Cuando [`_deploy_technology_to_npc_and_market()`](../../core/science_invention_engine.py#L1196-L1251) se ejecuta, la invención tiene **tres impactos simultáneos y tangibles** en el mundo simulado:
1. Registra un nuevo producto real `MarketCommodity(category="tecnologia_emergente")` en [`CityResourceMarket`](../../core/resource_market.py), con precio calculado desde su coste de fabricación y oferta/demanda viva.
2. Inscribe una habilidad ejecutable (`ExecutableSkill`) en la `SkillLibrary` del inventor (y solo de quienes la repliquen o estudien activamente sus planos).
3. Emite un evento causal `invention` (`certainty = 0,97`, `sources = ["scientific_trial", "workshop_log"]`) en `WorldHistoryEngine` y crea un documento físico `InheritedDocument` custodiable por una institución para generaciones futuras.

---

## 4. El Sandbox DSL de 4 Puertas: Extender las Reglas del Mundo sin Romper la Física (`core/world_rules_dsl.py`)

Uno de los problemas más delicados de un simulador abierto (especialmente si operan LLMs o agentes experimentales durante siglos) es permitir que **la física del mundo evolucione ante anomalías reproducibles** sin abrir jamás una brecha de inyección de código (`CWE-94` / `CWE-95` [13]) ni permitir máquinas de movimiento perpetuo.

[`WorldRuleExtensionEngine`](../../core/world_rules_dsl.py#L82-L330) implementa un **DSL declarativo estrictamente tipado (cero `eval`, cero `exec`, cero código dinámico)** con únicamente **tres dominios** y **rangos acotados**:
- `material_blend`: `add_thermal_resistance_c ∈ [-400, 900]`, `add_hardness ∈ [-3, 4]`, `add_defect_rate ∈ [-0.25, 0.40]`.
- `energy_conversion` y `process_efficiency`: `efficiency_multiplier ∈ [0.20, 1.35]`, `wear_multiplier ∈ [0.30, 2.50]`.

Toda propuesta [`WorldRuleExtension`](../../core/world_rules_dsl.py#L61-L79) debe superar de forma atómica **cuatro puertas secuenciales** dentro de una copia aislada (`sandbox_physics = copy.deepcopy(science_engine.physics)`):

```mermaid
sequenceDiagram
    participant NPC as "Investigador (Anomalía)"
    participant DSL as "WorldRuleExtensionEngine"
    participant SBX as "Sandbox copy.deepcopy(PhysicalWorldModel)"
    participant LIVE as "PhysicalWorldModel Vivo + WorldHistory"

    NPC->>DSL: propose_rule_extension(domain, condition, effect, anomalies, hyps, trials)
    DSL->>DSL: Puerta 1 (scientific_justification_gate): >=1 anomalía + >=2 hipótesis + >=1 ensayo
    DSL->>DSL: Puerta 2 (dsl_whitelist_and_bounds): dominio permitido, claves válidas, finitos (no bool/NaN/Inf)
    DSL->>SBX: Clonar PhysicalWorldModel + aplicar candidate_mod en aislamiento
    SBX->>SBX: Puerta 3 (Invariantes Físicas): comprobar conservación ACUMULADA src.eff * Π(mult_i) <= 1.0
    SBX->>SBX: Puerta 4 (prior_technologies_regression_gate): re-validar TODAS las techs previas
    alt Pasa las 4 puertas
        DSL->>LIVE: Activar modifier + bump versión (1.0.0 -> 1.1.0) + evento rule_extension
        DSL-->>NPC: success=True, model_version="1.1.0"
    else Falla cualquier puerta (p. ej. 0.88 * 1.166 = 1.026 > 1.0)
        DSL->>DSL: status="rejected" (mundo vivo 100 % intacto)
        DSL-->>NPC: success=False, errors=["Violación de conservación de energía acumulada..."]
    end
```

Obsérvese la importancia forense de la **conservación acumulada** añadida durante el endurecimiento del Bloque 18 (`M2`, [`core/world_rules_dsl.py#L251-L265`](../../core/world_rules_dsl.py#L251-L265)): validar una regla en solitario (`0,88 × 1,08 = 0,950 ≤ 1,0`) no basta si un actor propone una segunda regla idéntica que se apila multiplicativamente sobre la primera ($\eta_{\text{ef}} = 0{,}88 \times 1{,}08 \times 1{,}08 = 1{,}026 > 1{,}0$). La Puerta 3 acumula el producto de **todos** los modificadores activos para cada fuente energética y bloquea el apilado antes de tocar el modelo vivo.

---

## 5. Resultados Empíricos Verificados

### 5.1. Experimento Controlado de 4 Regímenes Científicos (`science_4_regimes`)

La **Figura 2** (Panel A) y la tabla siguiente recogen los resultados exactos del experimento comparativo de 5 días simulados incluido en [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json) (`cross_cutting_v2_modules.science_4_regimes`, `passed = True`):

![Comparativa de 4 Regímenes Científicos, Acumulación a 300 Años y Divergencia en Mundos Gemelos](images/v2_03_fig02_comparativa_4_regimenes_y_curva_300a.svg)

*Figura 2. Panel A: comparación empírica de los 4 regímenes científicos (`control`, `expressive_only`, `scientific_autonomous`, `mixed_society`) demostrando que las ideas retóricas sin validación producen `0` tecnologías. Panel B: acumulación de tecnologías, materiales emergentes y productos de mercado de 90 días a 300 años, más la divergencia verificada entre Mundos Gemelos (`seed=2026` vs. `twin_seed=7777`).*

| Régimen Experimental (`5 días`) | Ideas Retóricas | Investigaciones | Hipótesis (`Falsadas`) | Ensayos | Techs Validadas (`Validez`) | Mat. Emergentes | Prod. en Mercado | Adoptantes | Reglas DSL (`Versión`) | Calibración |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`control`** *(sin ciencia)* | `0` | `0` | `0` (`0`) | `0` | `0` (`0 %`) | `0` | `0` | `0` | `0` (`v1.0.0`) | `1,00` |
| **`expressive_only`** *(solo texto)* | **`12`** | `0` | `0` (`0`) | `0` | **`0`** (`0 %`) | **`0`** | **`0`** | `0` | `0` (`v1.0.0`) | `1,00` |
| **`scientific_autonomous`** | `0` | **`8`** | **`16` (`10` = `62,5 %`)** | **`22`** | **`8` (`100 %`)** | **`6`** | **`8`** | **`20`** | **`2` (`v1.2.0`)** | **`1,00`** |
| **`mixed_society`** | `0` | **`10`** | **`20` (`11` = `55,0 %`)** | **`20`** | **`10` (`100 %`)** | **`9`** | **`10`** | **`20`** | **`2` (`v1.2.0`)** | **`1,00`** |

Este contraste aporta evidencia empírica contundente:
- **`expressive_only` desenmascara el teatro científico:** genera `12` declaraciones plausibles de invención, pero al carecer de ensayos físicos y validación de grafos de mecanismos, su contribución funcional al mundo (`CityResourceMarket`, `SkillLibrary`, `PhysicalWorldModel`) es exactamente **`0`**.
- **Falsación genuina (`55,0 % – 62,5 %`):** más de la mitad de las hipótesis propuestas en `scientific_autonomous` (`10/16`) y `mixed_society` (`11/20`) son **refutadas por la física determinista**, demostrando que el motor no "regala" descubrimientos garantizados.

### 5.2. Auditoría del Sandbox DSL y Ciclo de Vida de Inventos Reales (`CS-03` y `CS-04`)

La **Figura 3** presenta tanto la auditoría termodinámica exacta del Sandbox DSL (`dsl_sandbox_audit`) como las fichas tecnológicas emergentes de `CS-03` (Año `1225`) y el ciclo verificado de pérdida y redescubrimiento en `CS-04` (Año `1325`):

![Auditoría Termodinámica del Sandbox DSL y Ciclo de Vida de Tecnologías Reales](images/v2_03_fig03_auditoria_sandbox_dsl_y_ciclo_vida_tech.svg)

*Figura 3. Panel A: verificación en vivo de la Puerta 3 de conservación acumulada en `core/world_rules_dsl.py` (`red_electrica` `0,88 × 1,08 = 0,950` aceptada → `v1.1.0`; apilado `0,88 × 1,166 = 1,026 > 1,0` rechazado sin mutación). Panel B: seis tecnologías emergentes reales de `CS-03` (con inventores, versiones y adoptantes) y ciclo de invención → pérdida → redescubrimiento de la `Prensa Hidráulica de Oakhaven` en `CS-04`.*

### 5.3. Acumulación a 300 Años, Divergencia en Mundos Gemelos y Presencia en el Diálogo Vivo LLM

El salto más revelador del diseño composable abierto aparece al enfrentar **dos mundos gemelos** (`CS-05`) que parten de la **misma geografía (20 biomas, 162 salas), las mismas leyes físicas iniciales y los mismos 205 NPCs**, variando únicamente la semilla aleatoria (`seed=2026` frente a `twin_seed=7777`):

![Ilustración conceptual de Divergencia Tecnológica en Mundos Gemelos — Dos ramas técnicas emergentes desde un mismo valle](images/v2_03_mundos_gemelos_divergencia.jpg)

*Figura 4. Representación visual de la divergencia tecnológica emergente en Mundos Gemelos (`CS-05`): bajo las mismas leyes físicas iniciales, pequeñas diferencias tempranas en necesidades, ensayos y materiales descubiertos conducen a trayectorias técnicas completamente distintas (p. ej., predominio hidráulico vs. metalúrgico-térmico), alcanzando una divergencia del `94 %` en tecnologías y `100 %` en materiales a 100 años.*

| Horizonte / Comparativa (`Aethelgard`) | Tecnologías Totales | Materiales Emergentes | Productos en `CityResourceMarket` | Obsolescencias | Pérdidas / Redescubrimientos | Híbridas Multi-Sociedad |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`CS-01` (`90 días`, Año `1200`)** | `2` | `1` | `2` | `0` | `0` / `0` | `0` |
| **`CS-03` (`25 años`, Año `1225`)** | `6` | `5` | `6` | `0` | `0` / `0` | `1` |
| **`CS-04` (`125 años`, Año `1325`)** | `38` | `31` | `37` | **`7`** | **`1` / `1`** | `1` |
| **`CS-05` Mundo A (`300 años`, `seed=2026`)** | **`85`** (`71` nombres únicos) | **`74`** | **`78`** | `2` | `0` / `0` | `1` |
| **`CS-05` Mundo B (`300 años`, `twin_seed=7777`)** | **`81` nombres únicos** | — | — | — | — | — |
| **Divergencia A vs. B (`300 años` / `100 años`)** | **`66` excl. A · `76` excl. B · `5` comunes** | **`100 %` divergencia (100a)** | **`94 %` divergencia tech (100a)** | — | — | — |

Y lo más significativo para la inmersión cognitiva es que **estas tecnologías y materiales emergentes no quedan aislados en tablas internas**, sino que permean la conversación y la memoria real de los habitantes en nuestra evaluación en vivo con LLM dual (`command-a` + `command-r7b`):
- **Año `1200` (`CS-01`, diálogo emergente `NPC↔NPC` en vivo):** `Valia` comenta espontáneamente a `Bruno`: *«Lo sé, Bruno. He estado practicando con la T-5796, pero el temporal nos ha jugado malas pasadas.»*
- **Año `1225` (`CS-03`, `Aarón`, 1.ª generación):** *«...en mi oficio, ahora valoramos más las aleaciones nuevas...»*
- **Año `1325` (`CS-04`, crónica `llm_verified` de 125 años):** *«En el año 1323, Xavi 52 descubrió y validó un nuevo material, el 'Laminado Compuesto de Agua-Hierro-Cobre (Gen 3)...'»*
- **Año `1500` (`CS-05`, `Gael 276`, 3 siglos después):** *«Los inventos son como el pan: cada generación añade su toque, pero la esencia sigue siendo la misma. Los monumentos, en cambio, son como el gres marino...»*

---

## 6. Límites Conocidos y Conexión con la Serie v2

1. **Abstracción física de orden cero (propiedades escalares):** `PhysicalWorldModel` evalúa ecuaciones algebraicas de materiales y redes de puertos con coste computacional $< 0{,}2\text{ ms}$ (lo que permite ejecutar miles de ensayos a lo largo de 3 siglos en CPU), pero no realiza simulación por elementos finitos (FEA) ni dinámica de fluidos computacional; su objetivo es la **plausibilidad causal, la falsabilidad y la composición abierta**, no el CAD industrial.
2. **Catálogo base de 9 mecanismos primitivos:** aunque la combinación recursiva de materiales emergentes + 9 mecanismos genera `> 80` tecnologías divergentes en 3 siglos, añadir nuevos mecanismos primitivos (p. ej. lentes ópticas, válvulas de vapor o circuitos lógicos) ampliaría aún más el espacio combinatorio sin modificar el validador.
3. **Puente hacia `V2-04`, `V2-05` y `V2-06`:**
   - En **[V2-04](04_simulacion_multiescala_transiciones_y_multi_sociedad.md)** vemos cómo esta dinámica científica se ejecuta a escala secular (`MultiscaleSimulationEngine`), dispara la deliberación autónoma de transición de época (`EraTransitionEvaluator`) e hibrida tecnologías entre sociedades vecinas con distinto desarrollo (`MultiSocietyEngine`).
   - En **[V2-05](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** analizamos cómo el Historiador reconstruye historias tecnológicas completas (`generate_technological_history`) verificando cada `[evt_...]` científico.

---

## 7. Referencias Bibliográficas, Código Fuente y Datasets

### 7.1. Literatura Científica y Técnica

1. **Popper, K. R. (1959).** *The Logic of Scientific Discovery.* Hutchinson / Routledge.
2. **Kuhn, T. S. (1962 / 2012).** *The Structure of Scientific Revolutions* (4.ª ed.). University of Chicago Press.
3. **Lakatos, I. (1978).** *The Methodology of Scientific Research Programmes.* Cambridge University Press. https://doi.org/10.1017/CBO9780511621123
4. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves.* Free Press / Simon & Schuster.
5. **Basalla, G. (1988).** *The Evolution of Technology.* Cambridge University Press. https://doi.org/10.1017/CBO9781107049864
6. **Kauffman, S. A. (2000).** *Investigations* (Teoría del *Adjacent Possible*). Oxford University Press.
7. **Mokyr, J. (2002).** *The Gifts of Athena: Historical Origins of the Knowledge Economy.* Princeton University Press. https://doi.org/10.2307/j.ctt7sv30
8. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
9. **Lu, C., Lu, C., Lange, R. T., Foerster, J., Clune, J., & Ha, D. (2024).** *The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery.* arXiv:2408.06292. https://arxiv.org/abs/2408.06292
10. **Vezhnevets, A. S., et al. (Google DeepMind, 2023).** *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia.* arXiv:2312.03664. https://arxiv.org/abs/2312.03664
11. **Stanley, K. O., Lehman, J., & Soros, L. (2017).** *Open-Endedness: The Last Grand Challenge You've Never Heard Of.* O'Reilly Media. https://www.oreilly.com/radar/open-endedness-the-last-grand-challenge-youve-never-heard-of/
12. **Hughes, E., Dennis, M., Parker-Holder, J., Behbahani, F., Mavalankar, A., Shi, Y., Schaul, T., & Rocktäschel, T. (Google DeepMind, 2024).** *Open-Endedness is Essential for Artificial Superhuman Intelligence.* ICML 2024 / arXiv:2406.04268. https://arxiv.org/abs/2406.04268
13. **MITRE Corporation (2024–2026).** *CWE-94 / CWE-95: Improper Control of Generation of Code ('Code Injection' / 'Eval Injection').* https://cwe.mitre.org/data/definitions/95.html
14. **Henrich, J. (2004).** *Demography and Cultural Evolution: How Adaptive Cultural Processes Can Produce Maladaptive Losses — The Tasmanian Case.* American Antiquity, 69(2), 197–214. https://doi.org/10.2307/4128416
15. **Schmidhuber, J. (2010).** *Formal Theory of Creativity, Fun, and Intrinsic Motivation (1990–2010).* IEEE Transactions on Autonomous Mental Development, 2(3), 230–247. https://doi.org/10.1109/TAMD.2010.2056368
16. **Fowler, M. (2010).** *Domain-Specific Languages.* Addison-Wesley Professional.
17. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
18. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691

### 7.2. Trazabilidad Directa al Código Fuente, Tests y Datasets del Laboratorio

- **Motor de Ciencia y Física Determinista en 3 Capas:** [`core/science_invention_engine.py`](../../core/science_invention_engine.py) (`MaterialSpec`, `EnergySourceSpec`, `MechanismSpec`, `ExperimentTrial`, `HypothesisRecord`, `ScientificInvestigation`, `TechnologyRecord`, `PhysicalWorldModel`, `evaluate_material_blend`, `validate_machine_graph`, `ScienceAndInventionEngine`, `mark_technology_obsolete`, `mark_technology_lost`, `rediscover_technology`, `_deploy_technology_to_npc_and_market`).
- **Síntesis Abierta sin Techo y Driver Autónomo:** [`core/open_invention_generator.py`](../../core/open_invention_generator.py) (`WorldNeedSensor`, `OpenMaterialSynthesizer`, `OpenMachineGraphSynthesizer`, `OpenProcessInnovator`) y [`core/science_autonomy.py`](../../core/science_autonomy.py) (`ScienceAutonomyDriver`, `SCIENTIFIC_TASK_ROUTING`).
- **Sandbox DSL de 4 Puertas y Conservación Acumulada:** [`core/world_rules_dsl.py`](../../core/world_rules_dsl.py) (`ALLOWED_RULE_DOMAINS`, `ALLOWED_EFFECT_KEYS`, `WorldAnomaly`, `WorldRuleExtension`, `WorldRuleExtensionEngine.sandbox_validate_and_activate`).
- **Integración Económica, Habilidades y Rutas REST:** [`core/resource_market.py`](../../core/resource_market.py), [`memory/skill_library.py`](../../memory/skill_library.py), [`core/api_routes.py`](../../core/api_routes.py) (`GET /api/v2/science`, `/api/v2/rules`, `POST /api/v2/science/investigate`, `/api/v2/science/invent`, `/api/v2/science/process`, `/api/v2/rules/propose`).
- **Baterías Experimentales y Dataset Empírico Oficial:** [`experiments/v2_experiments.py`](../../experiments/v2_experiments.py) (`V2ComparativeExperimentSuite.run_four_regime_science_comparison`), [`experiments/v2_aethelgard_longitudinal.py`](../../experiments/v2_aethelgard_longitudinal.py) y [`data/v2_aethelgard_longitudinal_report.json`](../../data/v2_aethelgard_longitudinal_report.json).
- **Suites de Tests Automatizados:** [`tests/test_bloque3_science_invention.py`](../../tests/test_bloque3_science_invention.py), [`tests/test_bloque4_multiscale_rules.py`](../../tests/test_bloque4_multiscale_rules.py), [`tests/test_bloque5_open_autonomy.py`](../../tests/test_bloque5_open_autonomy.py), [`tests/test_bloque18_security_and_bugfixes.py`](../../tests/test_bloque18_security_and_bugfixes.py).
- **Artículos relacionados:** [Artículo V2-01 — Motor Universal Multiépoca](01_motor_multiepoca_y_topologia_declarativa.md) · [Artículo V2-02 — Historia Causal y Continuidad Generacional](02_historia_causal_percepciones_y_continuidad_generacional.md).

---

[⬅️ V2-02: Historia Causal y Continuidad en 7 Capas](02_historia_causal_percepciones_y_continuidad_generacional.md) · [🏠 Índice Serie V2](README.md) · [▶️ V2-04: Multiescala y Multi-Sociedad](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [⏳ Estudios Longitudinales](estudios_longitudinales/README.md) · [📚 README Principal](../../README.md)
