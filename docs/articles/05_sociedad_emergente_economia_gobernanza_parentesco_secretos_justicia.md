# Artículo 05 — Sociedad Emergente, Economía Territorial, Gobernanza Faccional, Parentesco 3G, Secretos con Teoría de la Mente de 2.º Orden, Salud Comunitaria y Justicia Comarcal

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Índice de la Serie](README.md) · ◀️ [Artículo 04: Autonomía D2A, Utility GOAP + HTN, ExpeL, Dreaming y CogLOD](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · ▶️ [Artículo 06: Evaluación 91 Días, 20 Benchmarks, Perfilado y Reproducibilidad](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](en/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · [🇫🇷 Français](fr/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · [🇩🇪 Deutsch](de/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md)
>
> **Serie:** NPC Cognitive Lab — Documentación Científica Integral (Artículo 05 de 06)  
> **Módulos auditados:** [`core/resource_market.py`](../../core/resource_market.py), [`core/spatial_topology.py`](../../core/spatial_topology.py), [`core/services/economy_politics_service.py`](../../core/services/economy_politics_service.py), [`core/governance_engine.py`](../../core/governance_engine.py), [`core/agency_tools.py`](../../core/agency_tools.py), [`core/social_institutions.py`](../../core/social_institutions.py), [`core/reputation_commerce.py`](../../core/reputation_commerce.py), [`memory/social_diffusion.py`](../../memory/social_diffusion.py), [`core/kinship_engine.py`](../../core/kinship_engine.py), [`core/social_bonds_engine.py`](../../core/social_bonds_engine.py), [`core/secrets_and_drama_engine.py`](../../core/secrets_and_drama_engine.py), [`core/theory_of_mind.py`](../../core/theory_of_mind.py), [`core/epidemic_rumors.py`](../../core/epidemic_rumors.py), [`core/health_justice_engine.py`](../../core/health_justice_engine.py), [`core/world_server.py`](../../core/world_server.py), [`memory/persistence.py`](../../memory/persistence.py), [`experiments/benchmarks/society_benchmarks.py`](../../experiments/benchmarks/society_benchmarks.py)  
> **Evidencia empírica reproducible:** Benchmarks de Sociedad y ToM (`#3`, `#8`, `#15`–`#20`): **`8/8` PASS (`100 %`)** · Simulación climática–mercantil controlada de `7` días (`672` ticks, `3` ramas) · Parlamento equilibrado `6` mociones × `8` votantes sobre censo de `205` NPCs en `4` facciones · Demografía viva `3` años (`1.095` días) · Red de vínculos `10` días (`78 → 603` aristas) · Cascada de secretos ToM de 2.º orden + epidemia de rumores · Bucle sanitario (`6` curanderas) y judicial (`18` guardias) · Suite `pytest`: **`67/67` PASS**

![Portada editorial: Sociedad Emergente de Aethelgard — economía territorial y caravanas, asamblea legislativa de cuatro facciones, genealogía de tres generaciones, red de secretos con Teoría de la Mente, boticarias y justicia comarcal](images/art05_portada_sociedad_emergente_aethelgard.png)

---

## Resumen (*Abstract*)

La cognición individual robusta —una memoria 6-modal bi-temporal (**Artículo 02**), un enrutador dual submilisegundo (**Artículo 03**) y un bucle autónomo `D2A + Utility GOAP + HTN + ExpeL + Dreaming + CogLOD` (**Artículo 04**)— constituye una condición necesaria pero insuficiente para que una población de `205` agentes no jugables (NPCs) se comporte como una **sociedad genuinamente emergente**. Cuando la economía se modela como precios aleatorios desconectados de la geografía, la política se reduce a menús cosméticos sin tesorería real, las familias son simples cadenas de texto sin grafo genealógico y los secretos se filtran por omnisciencia global, la simulación se desmorona en una colección de individuos aislados que comparten mapa pero no instituciones.

Este quinto artículo presenta, formaliza matemáticamente y valida empíricamente la arquitectura completa de **Sociedad Emergente (Fases 6–8)** de **NPC Cognitive Lab (Aethelgard v40)**, desplegada directamente sobre `VanguardCognitiveCortex`, `BiTemporalStore`, `TheoryOfMindEngine`, `MoralLedger`, `NarrativeFieldManager` y persistencia transaccional `SQLite`. La arquitectura acopla cuatro pilares institucionales ejecutados en CPU doméstica sin depender de llamadas *LLM-per-tick*:

1. **Economía Territorial y Agencia Bilateral (Fase 6A):** acoplamiento causal entre el clima por bioma, los `30` pasos topográficos de `SpatialTopologyNetwork` (los temporales reducen caravanas al `15 %`), los precios elásticos por escasez de `CityResourceMarket`, las herramientas bilaterales `NPCAgencyToolbox` (comercio `NPC↔NPC` con recaudación fiscal, contratos con vencimiento, préstamos al `0 %` familiar frente a `+10 %` comercial y patrocinio de obras sobre `100` solares edificables) y el árbitro comercial de `5` niveles `SocialReputationEngine` combinado con difusión gremial multisalto (`SocialKnowledgeDiffusionEngine`).
2. **Gobernanza Faccional y Legislación Bi-Temporal (Fase 6B):** distribución automática de los `205` NPCs en `4` facciones reales (`gremio_artesanos`, `camara_mercantil`, `guardia_comarcal`, `circulo_erudito`), `6` mociones contextuales sometidas a asamblea con función de utilidad electoral auditable (facción, liquidez, tesorería, valores nucleares, sospecha `ToM` y sesgo social/familiar), recaudación efectiva sobre la Tesorería Comunal, embargos gremiales vinculantes (`GUILD_BOYCOTT`) e historial legislativo bi-temporal consultable mediante `query_policy_as_of(key, tick)`.
3. **Parentesco 3G, Demografía Viva, Vínculos 5D y Secretos con Teoría de la Mente de 2.º Orden (Fase 7):** grafo genealógico inferencial de tres generaciones (`KinshipEngine`, `12` tipos de relación), cortafuegos rígido anti-consanguinidad (`CLOSE_BLOOD_CODES`, `8` códigos bloqueados), matrimonios y divorcios bi-temporales, concepción, nacimientos dinámicos (`205 → 206+`), crecimiento por etapas (`infante → niño → aprendiz → adulto`), mortalidad opcional `>80` años con reparto hereditario en plata, red afectiva 5D (`SocialBondsEngine`, `8` estadios y poda `O(N²)` en `2.500` vínculos), mentoría *Voyager* que clona habilidades ejecutables al **`65 %`** de maestría (frente a **`45 %`** en difusión informal), sesgo político nepotista (`+0,280` a `−0,550`), y el motor de secretos asimétricos `SecretsAndDramaEngine` acoplado a falsas creencias *Sally–Anne* de 2.º orden (`TheoryOfMindEngine`) y a la propagación epidémica emocional con filtro escéptico (`RumorEpidemicEngine`).
4. **Salud Comunitaria y Justicia Comarcal (Fase 8):** `6` curanderas/boticarias que atienden `3` dolencias con drenaje energético periódico (tarifa justa con impuesto para solventes y cuidado solidario a `0,0 MP` para familiares o insolventes, más atractor sanitario automático a partir de `≥3` enfermos) y `18` guardias comarcales que procesan `3` tipologías delictivas recaudando multas hacia la Tesorería, aplicando detención temporal ante insolvencia e inscribiendo antecedentes penales bi-temporales.

Los experimentos reproducibles en vivo sobre Aethelgard v40 confirman que: (a) los **`8/8` benchmarks** de sociedad emergente, `ToM` y escalabilidad longitudinal aprueban al **`100 %`** (`F1 = 1,00` en contradicciones y falsa creencia *Sally–Anne*, `12/12` en memoria a `14` días con **`94,2 %`** de ahorro en tokens frente al historial completo); (b) en una simulación climática–mercantil controlada de `7` días (`672` ticks), el bloqueo de `granja` y `bosque` provoca una quiebra total de stock de harina (`0,00 uds`) y un pico inflacionario de **`52,49 MP` (`3,50×`)**, mientras que la intervención legislativa de la Asamblea (`EMERGENCY_SUBSIDY` + `SOLIDARITY_PRICE_CAP` `2,0×`) amortigua el stock mínimo a **`12,15 uds`**, recorta el pico en **`−29,7 %`** (`36,89 MP`), topa la madera en **`20,00 MP`** (vs. `23,67 MP`) y consume exactamente **`60,0 MP`** reales de Tesorería (`120,0 → 60,0 MP`); (c) la difusión gremial de fraude en `3` saltos (`Valia → Bruno → Tressa → Kaelen`) reproduce invariablemente `trust = −0,467`, `ToM = 0,350` y recargo `1,30×` + inspección de monedas gracias al factor de procedencia `0,40`; (d) la red social crece orgánicamente de **`78 → 603` vínculos** en `10` días y la exposición de una infidelidad secreta dispara la sospecha `ToM` de `Nalia` de `0,10 → 0,95`, colapsa la afinidad `+0,35 → −0,75` (`enemy`), registra el divorcio bi-temporal (`as_of(15) = casado` vs. `as_of(50) = divorciado`) y genera una brecha de voto de **`Δ = 1,170`** entre el hermano del proponente (`Hal: +0,742 YES`) y su ex-cónyuge traicionada (`Nalia: −0,428 NO`); y (e) el tratamiento curativo a `T-42` revierte el drenaje energético (`0,53 → 0,88` frente al colapso no tratado hasta el piso `0,08`) mientras la patrulla de `Belisario` recauda **`+37,0 MP`** netos en Tesorería (`120,0 → 157,0 MP`) y detiene `48` ticks al infractor insolvente.

**Palabras clave:** *Sociedad Emergente, Economía Basada en Agentes, Gobernanza Institucional (Ostrom), Legislación Bi-Temporal, Reputación Comercial, Difusión Gremial, Parentesco de Tres Generaciones, Anti-Consanguinidad, Demografía Viva, Vínculos Sociales 5D, Nepotismo Electoral, Teoría de la Mente de 2.º Orden (Sally–Anne), Epidemia de Rumores, Salud Comunitaria, Justicia Comarcal.*

---

## 1. Introducción: Del Agente Autónomo a la Sociedad Institucional Emergente

Las ciencias sociales computacionales llevan tres décadas demostrando que fenómenos macroscópicos complejos —segregación espacial [9], colapso o sostenibilidad de bienes comunes [1], evolución de la cooperación recíproca [7], emergencia de precios y desigualdad [6]— pueden brotar de reglas locales simples entre agentes heterogéneos. Con la irrupción de los Modelos de Lenguaje de Gran Escala (LLMs), el campo ha dado un salto cualitativo hacia simulaciones lingüísticas y cognitivas de sociedades sintéticas: *Generative Agents* mostró coordinación social emergente entre `25` habitantes en Smallville [4]; *Concordia* formalizó la mediación física y social mediante un *Game Master* [5]; *Project Sid* escaló la simulación hacia centenares de agentes con roles, comercio, reglas y cultura compartida [2]; y *AgentSociety* modeló dinámicas sociales a gran escala con instituciones y encuestas socioeconómicas [3], complementado por los estudios de simulación de `1.000` personas reales [32] y las revisiones sistemáticas sobre NPCs con LLM de Mian et al. (2026) [34] y Gallotta et al. (2024) [35].

Sin embargo, al trasladar estos avances desde experimentos breves de laboratorio hacia un simulador persistente y local de `205` habitantes con memoria longitudinal y conversación en tiempo real [19, 20, 31, 33], emergen **cinco patologías recurrentes** que destruyen la verosimilitud institucional:

1. **Economía decorativa desacoplada del territorio:** muchos simuladores generan fluctuaciones de precios mediante ruido gaussiano o promesas verbales en el *prompt* sin enlazar clima, rutas físicas bloqueadas, inventarios agotables, liquidez real en monedas de plata (`MP`) ni recaudación fiscal. Un comerciante declara «escasez terrible» mientras su tienda infinita despacha mercancía a precio fijo.
2. **Política teatral sin vinculación bi-temporal:** las votaciones puramente textuales en LLM suelen diluir la rendición de cuentas: un decreto se menciona en un diálogo pero no modifica el tipo impositivo real, no descuenta fondos de una tesorería comunal, no impide comercialmente a un estafador sancionado y no puede auditarse retrospectivamente («¿qué ley regía el día 15 antes de la reforma?»).
3. **Amnesia genealógica y relaciones planas:** los clásicos generadores de mundos narrativos como *Comme il Faut (CiF)* [12] y *Talk of the Town* [13] demostraron que el drama social creíble requiere redes explícitas de parentesco, normas, memoria asimétrica y transiciones demográficas. En arquitecturas LLM planas, las relaciones se comprimen en un único número de amistad o en texto libre: no existe inferencia transitiva de primos/abuelos/cuñados, no hay barreras estructurales contra matrimonios consanguíneos y los clanes no evolucionan con nacimientos, aprendizaje ni herencias.
4. **Omnisciencia social y ausencia de Teoría de la Mente de 2.º orden:** si un secreto (por ejemplo, una infidelidad o un fraude) se escribe en un tablón global que todos los agentes consultan, desaparece la asimetría epistémica que define la vida social humana [10, 11]. Un cónyuge traicionado necesita sostener una **falsa creencia verificable** (*Sally–Anne*) hasta que un testigo presencial o una cadena de chismes filtre el hecho, desencadenando un cambio afectivo, moral, marital y político medible.
5. **Inmunidad fisiológica e impunidad cívica:** en sociedades sin enfermedades operativas ni cuerpos de seguridad con capacidad sancionadora, la vulnerabilidad económica y la rivalidad nunca producen consecuencias estructurales —ni solidaridad comunitaria hacia los pobres, ni recaudación de multas, ni antecedentes penales que perduren en la memoria histórica.

**NPC Cognitive Lab (Aethelgard v40)** resuelve estas cinco patologías aplicando el mismo principio rector de **desacoplamiento cognitivo** consolidado en los Artículos 01–04 [18, 25, 26, 36]: **las leyes físicas, económicas, fiscales, genealógicas, afectivas, epistémicas, sanitarias y judiciales se ejecutan como motores causales deterministas, auditables y serializables en `SQLite`, mientras que toda consecuencia institucional se inyecta automáticamente en el `VanguardCognitiveCortex` 6-modal de cada NPC afectado (hechos bi-temporales `as_of`, grafo de entidades, `TheoryOfMindEngine`, `MoralLedger` y `NarrativeFieldManager`)**. De este modo, el LLM nunca alucina la realidad social: **narra, argumenta y razona sobre un estado institucional rigurosamente consistente**.

La **Figura 1** sintetiza la arquitectura macro de las Fases 6–8 y su acoplamiento bidireccional sobre el sustrato cognitivo compartido.

![Arquitectura Macro de Sociedad Emergente (Fases 6–8): Cuatro Pilares Institucionales Acoplados](images/art05_fig01_arquitectura_sociedad_emergente_fases678.svg)

*Figura 1. Arquitectura macro de los cuatro pilares institucionales de Aethelgard v40 (Fases 6A, 6B, 7 y 8) interconectados a través del sustrato cognitivo compartido (`VanguardCognitiveCortex`, `BiTemporalStore`, `TheoryOfMindEngine`, `MoralLedger`, `NarrativeFieldManager`) y persistidos transaccionalmente en `data/aethelgard.db`.*

Para ofrecer una visión unificada del modelo de datos subyacente a toda la sociedad —antes de diseccionar cada motor—, el **Diagrama 1** presenta el esquema Entidad–Relación que conecta individuos, parentesco, vínculos 5D, mentorías, secretos, mociones legislativas, créditos e incidentes penales:

```mermaid
erDiagram
    NPC ||--o{ KINSHIP_EDGE : "PARENT_OF"
    NPC ||--o{ MARRIAGE_RECORD : "contrae_o_divorcia"
    NPC ||--o{ PREGNANCY_RECORD : "gesta_descendencia"
    NPC ||--o{ SOCIAL_BOND : "mantiene_vinculo_5D"
    NPC ||--o{ MENTORSHIP_RECORD : "mentor_o_aprendiz"
    NPC ||--o{ SECRET_RECORD : "actor_objetivo_o_conocedor"
    NPC ||--o{ POLITICAL_MOTION : "propone_o_vota"
    NPC ||--o{ LOAN_RECORD : "prestatario_o_prestamista"
    NPC ||--o{ AILMENT_RECORD : "padece_o_cura"
    NPC ||--o{ CRIME_INCIDENT : "infractor_victima_o_guardia"

    NPC {
        string name PK
        string role
        string faction_id
        string family_name
        int age
        string life_stage
        float silver_coins
    }
    KINSHIP_EDGE {
        string parent_name FK
        string child_name FK
        string relation_code
    }
    MARRIAGE_RECORD {
        string marriage_id PK
        string spouse_a FK
        string spouse_b FK
        int married_tick
        int divorced_tick
        string status
    }
    PREGNANCY_RECORD {
        string pregnancy_id PK
        string mother FK
        string father FK
        int conceived_tick
        int due_tick
        bool delivered
    }
    SOCIAL_BOND {
        string pair_key PK
        float affinity
        float trust
        float romantic
        float respect
        float familiarity
        string stage
    }
    MENTORSHIP_RECORD {
        string mentorship_id PK
        string mentor FK
        string apprentice FK
        int skills_transferred
        int lessons_transferred
    }
    SECRET_RECORD {
        string secret_id PK
        string secret_type
        string status
        string knowers_set
        int created_tick
    }
    POLITICAL_MOTION {
        string motion_id PK
        string motion_type
        string proposer_name FK
        string status
        int votes_yes
        int votes_no
    }
    LOAN_RECORD {
        string loan_id PK
        string borrower FK
        string lender FK
        float principal
        float repayment_due
        string status
    }
    AILMENT_RECORD {
        string ailment_id PK
        string patient FK
        string ailment_type
        bool active
        string cured_by
    }
    CRIME_INCIDENT {
        string incident_id PK
        string offender FK
        string crime_type
        float fine_collected
        int detained_until_tick
    }
```

*Diagrama 1. Modelo Entidad–Relación (`erDiagram`) de las estructuras institucionales y sociales de Aethelgard v40. Cada entidad se serializa de forma determinista mediante `to_dict()` / `load_dict()` en el volcado `SQLite` del mundo y proyecta hechos auditables sobre el córtex de los NPCs implicados.*

---

## 2. Economía Territorial en Bucle Cerrado: Clima $\rightarrow$ Pasos Topográficos $\rightarrow$ Mercado $\rightarrow$ Asamblea (Fase 6A)

La economía de Aethelgard no es un generador de números aleatorios, sino un **sistema de flujo físico-espacial con retroalimentación política** implementado entre [`core/spatial_topology.py`](../../core/spatial_topology.py), [`core/resource_market.py`](../../core/resource_market.py) y [`core/services/economy_politics_service.py`](../../core/services/economy_politics_service.py).

### 2.1 Topología de Rutas, Materias Primas y Elasticidad de Escasez

El mapa comarcal se organiza sobre `20` biomas interconectados mediante `30` pasos transitables (`SpatialPass`, [`core/spatial_topology.py#L26-L36`](../../core/spatial_topology.py#L26-L36)). Cada paso especifica umbrales de clima adverso que interrumpen el tránsito comercial (`check_pass_transit()`, [`core/spatial_topology.py#L387`](../../core/spatial_topology.py#L387)). Cuando [`get_climate_disrupted_biomes()`](../../core/services/economy_politics_service.py#L261-L297) detecta tormentas, ventiscas o nieblas extremas en los pasos hacia Oakhaven (`valle`), marca el bioma de origen como logísticamente cortado.

El mercado central [`CityResourceMarket`](../../core/resource_market.py#L38-L50) gestiona `5` materias primas troncales enlazadas a su bioma productor —más cualquier bien artesanal nuevo creado dinámicamente por NPCs tras estudiar tratados (**Artículo 04**, Sección 5):

| ID Materia Prima | Nombre Comercial | Bioma de Origen | Precio Base (`MP`) | Stock Inicial (`uds`) | Consumo Diario (`uds/día`) | Buffer Objetivo (`1,6×`) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| `trigo` | Sacos de Trigo de Tierras Altas | `granja` | `8,00` | `50,0` | `12,0` | `19,2` |
| `harina` | Harina Blanca de Fuerza | `granja` | `15,00` | `30,0` | `10,0` | `16,0` |
| `madera_roble` | Leña Seca de Roble de Sombraverde | `bosque` | `10,00` | `40,0` | `8,0` | `12,8` |
| `herramientas_hierro` | Herramientas de Forja y Corte | `cantera` | `45,00` | `15,0` | `2,0` | `3,2` |
| `cebada_malta` | Cebada Malteada y Lúpulo del Valle | `costa` | `12,00` | `25,0` | `6,0` | `9,6` |

*Tabla 1. Catálogo base de materias primas en [`CityResourceMarket.__init__()`](../../core/resource_market.py#L40-L47), con acoplamiento directo al bioma de origen (`origin_biome`) y demanda estructural diaria.*

En cada paso de tiempo $\Delta t$ ticks (con $96$ ticks por día simulado, $f_d = \Delta t / 96$), [`simulate_consumption_and_replenishment()`](../../core/resource_market.py#L103-L155) actualiza inventarios y precios según cuatro acoplamientos exactos:

1. **Consumo y oferta elástica de caravanas:** sea $S_c(t)$ el stock actual de la materia prima $c$, $D_c$ su consumo diario, $P_c^{(0)}$ su precio base y $P_c(t)$ su precio vigente. El consumo del paso es $C_c = D_c \cdot f_d$. La reposición bruta $R_c^{(0)}$ responde a si el stock cae por debajo del colchón objetivo $B_c = 1{,}6 \cdot D_c$:

$$R_c^{(0)} = \begin{cases} D_c \cdot \left(1{,}05 + \min\!\left(1{,}20,\; \max\!\left(0,\; \left(\dfrac{P_c(t)}{\max(0{,}5, P_c^{(0)})} - 1\right)\cdot 0{,}65\right)\right)\right) \cdot f_d & \text{si } S_c(t) < 1{,}6\,D_c \\[10pt] 0{,}82\,D_c \cdot f_d & \text{si } S_c(t) \ge 1{,}6\,D_c \end{cases}$$

2. **Acoplamiento climático, aranceles y subsidio de emergencia:** sea $\mathcal{B}_{\text{cut}}$ el conjunto de biomas con ruta interrumpida, $\tau_{\text{tar}}$ el arancel de caravanas vigente y $\mathbb{I}_{\text{sub}} \in \{0, 1\}$ la activación del decreto `EMERGENCY_SUBSIDY` (aplicable a `harina` y `trigo`). El factor arancelario es $\phi_{\text{tar}} = \max(0{,}65,\; 1 - \max(0,\; \tau_{\text{tar}} - 0{,}05)\cdot 1{,}4)$. La reposición efectiva $R_c$ resulta:

$$R_c = R_c^{(0)} \cdot \begin{cases} 0{,}15 & \text{si } \text{origin}(c) \in \mathcal{B}_{\text{cut}} \\ \phi_{\text{tar}} & \text{en caso contrario} \end{cases} \;+\; 0{,}45\,D_c\,f_d \cdot \mathbb{I}_{\text{sub}} \cdot \mathbb{I}_{c \in \{\text{harina}, \text{trigo}\}}$$

3. **Actualización de stock y elasticidad de precios por escasez:** tras actualizar $S_c(t+\Delta t) = \max(0,\; S_c(t) - C_c + R_c)$, [`MarketCommodity.update_price_from_scarcity()`](../../core/resource_market.py#L27-L36) calcula la razón de cobertura sobre `3` días de consumo:

$$\rho_c = \frac{\max(0{,}01,\; S_c)}{\max(1{,}0,\; 3\,D_c)}, \qquad m(\rho_c) = \begin{cases} 1 + 2{,}5\,(1 - \rho_c) & \text{si } \rho_c < 1 \\[6pt] \max\!\big(0{,}50,\; 1 - 0{,}15\,(\rho_c - 1)\big) & \text{si } \rho_c \ge 1 \end{cases}$$

$$P_c^{\text{raw}} = \text{clip}\!\left(P_c^{(0)} \cdot m(\rho_c),\; P_c^{\min},\; P_c^{\max}\right), \qquad P_c = \begin{cases} \max(P_c^{\min},\; 0{,}80\,P_c^{\text{raw}}) & \text{si } \mathbb{I}_{\text{sub}}=1 \land c \in \{\text{harina}, \text{trigo}\} \\ P_c^{\text{raw}} & \text{en caso contrario} \end{cases}$$

Cuando la Asamblea aprueba `SOLIDARITY_PRICE_CAP` con multiplicador $\kappa_{\text{cap}} = 2{,}0$, el techo $P_c^{\max}$ de todas las materias primas básicas se recalcula dinámicamente a $\max(2\,P_c^{\min},\; \kappa_{\text{cap}}\,P_c^{(0)})$ ([`core/resource_market.py#L123-L124`](../../core/resource_market.py#L123-L124)), impidiendo espirales especulativas sin congelar por completo la señal de precio. Por el contrario, los productos artesanales creados por NPCs (`comm.producer_npc is not None`) nunca se reponen por caravanas externas (`replenished = 0.0`, consumo escalado `×0,45`): su oferta depende exclusivamente de la producción física autónoma del artesano (**Artículo 04**).

4. **Retroalimentación narrativa automática:** dentro de [`step_market_with_climate_and_politics()`](../../core/services/economy_politics_service.py#L298-L324), si se registran cortes climáticos de suministro (`last_supply_disruptions`), el motor genera automáticamente un atractor dinámico `attr_escasez_climatica` en `NarrativeFieldManager` (peso `1,8`, vida media `48` ticks) que sensibiliza a toda la población hacia la crisis y habilita la convocatoria contextual de la Asamblea.

El **Diagrama 2** ilustra el bucle causal cerrado completo entre clima, topología, mercado, campo narrativo y legislación:

```mermaid
flowchart TD
    CLIM["Clima por Bioma<br/>Tormenta en granja / bosque"] --> TOPO["SpatialTopologyNetwork<br/>30 pasos · check_pass_transit()"]
    TOPO --> CUT{"¿Ruta hacia Oakhaven<br/>bloqueada?"}
    CUT -- "No" --> NORM["Reposición elástica normal<br/>multiplicada por factor arancelario"]
    CUT -- "Sí" --> DROP["Caravanas reducidas al 15 %<br/>last_supply_disruptions activo"]
    DROP --> MKT["CityResourceMarket<br/>Stock cae · Escasez eleva precio hasta 3,5×"]
    NORM --> MKT
    MKT --> ATTR["NarrativeFieldManager<br/>Spawn attr_escasez_climatica (peso 1,8)"]
    ATTR --> PROP["GovernanceEngine<br/>propose_contextual_motion()"]
    PROP --> VOTE["Asamblea de 4 Facciones<br/>Voto racional + ToM + Sesgo Social"]
    VOTE --> ENACT{"¿Mociones aprobadas?<br/>(yes > no)"}
    ENACT -- "EMERGENCY_SUBSIDY" --> SUB["Tesorería −20 MP/uso<br/>+45 % stock extra · −20 % precio harina/trigo"]
    ENACT -- "SOLIDARITY_PRICE_CAP" --> CAP["Tope P_max = 2,0 × P_base<br/>Frena especulación en madera/trigo"]
    ENACT -- "Rechazada" --> FREE["Mercado sin intervención<br/>Riesgo de stockout total"]
    SUB --> LAW["BiTemporalStore + SQLite<br/>ley_vigente · query_policy_as_of()"]
    CAP --> LAW
    LAW --> MKT
```

*Diagrama 2. Bucle cerrado causal (`flowchart TD`) que acopla clima regional, topología de pasos, formación endógena de precios, emergencia de atractores narrativos, deliberación parlamentaria y ejecución fiscal sobre el mercado.*

### 2.2 Experimento Controlado a 7 Días (`672` Ticks): Tres Ramas Paralelas

Para aislar cuantitativamente el efecto del clima y de la respuesta legislativa sin variables de confusión, ejecutamos tres ramas gemelas de `7` días (`672` ticks, muestreadas cada `12` ticks) partiendo de idénticas condiciones iniciales (`harina = 15,00 MP`, `stock = 30,0 uds`, `madera_roble = 10,00 MP`, `Tesorería = 120,0 MP`):

- **Rama 1 — Clima Normal (Control):** todas las rutas despejadas durante los `7` días.
- **Rama 2 — Tormenta sin Intervención:** temporal intenso bloquea `granja` y `bosque` durante los Días 2 a 5 (`T-96` a `T-480`), sin intervención de la Asamblea.
- **Rama 3 — Tormenta + Intervención de Asamblea:** idéntico temporal (`T-96` a `T-480`), pero la Asamblea delibera y aprueba `EMERGENCY_SUBSIDY` en `T-288` (`5 YES / 0 NO`) y `SOLIDARITY_PRICE_CAP` (`2,0×`) en `T-360` (`5 YES / 0 NO`), renovando el subsidio según vigencia.

La **Figura 2** y la **Tabla 2** muestran la evolución empírica completa capturada directamente sobre `CityResourceMarket` + `GovernanceEngine`.

![Acoplamiento Clima → Pasos → Mercado → Asamblea Legislativa durante 7 Días (672 Ticks)](images/art05_fig02_economia_clima_mercado_subsidio_7dias.svg)

*Figura 2. Simulación controlada a `7` días (`672` ticks) en tres ramas: (A) precio de la harina blanca (`MP`) bajo clima despejado, tormenta sin intervención y tormenta con subsidio + tope solidario; (B) colapso del inventario físico de harina hasta `0,00 uds` frente al colchón amortiguado de `12,15 uds`; (C) contención del precio de la madera en el techo legal `20,00 MP` (`2,0×`) frente a `23,67 MP` sin tope, acoplado al desembolso real en Tesorería (`120,0 → 60,0 MP`).*

| Indicador Económico (`7` días · `672` ticks) | Rama 1: Clima Normal | Rama 2: Tormenta sin Ley | Rama 3: Tormenta + Asamblea | Efecto Neto de la Asamblea (R3 vs. R2) |
| :--- | :---: | :---: | :---: | :---: |
| **Pico de precio `harina` (`MP`)** | `30,96` | **`52,49`** (`3,50×`) | **`36,89`** (`2,46×`) | **`−15,60 MP` (`−29,7 %`)** |
| **Precio final `harina` en Día 7 (`MP`)** | `30,96` | `32,43` | **`21,74`** | **`−10,69 MP` (`−33,0 %`)** |
| **Stock mínimo de `harina` (`uds`)** | `17,23` | **`0,00`** (*stockout* total) | **`12,15`** | **`+12,15 uds`** (evita hambruna) |
| **Stock final de `harina` en Día 7 (`uds`)** | `17,23` | `16,05` | **`20,26`** | **`+4,21 uds` (`+26,2 %`)** |
| **Pico de precio `trigo` (`MP`)** | `8,60` | **`23,32`** (`2,92×`) | **`12,47`** (`1,56×`) | **`−10,85 MP` (`−46,5 %`)** |
| **Pico de precio `madera_roble` (`MP`)** | `10,00` | **`23,67`** (`2,37×`) | **`20,00`** (`2,00×` tope) | **`−3,67 MP` (`−15,5 %`)** |
| **Tesorería Comunal final (`MP`, base `120,0`)** | `120,0` | `120,0` | **`60,0`** | **`−60,0 MP` coste fiscal real** |

*Tabla 2. Comparativa cuantitativa de las tres ramas del experimento climático–mercantil de `7` días (`scratch/art05_empirical_data.json`). Nótese el compromiso fiscal realista (*trade-off*): la Asamblea evita el desabastecimiento de harina y recorta casi un `30 %` la inflación pico, pero sacrifica la mitad de la reserva de la Tesorería Comunal (`60,0 MP`), creando presión fiscal para futuras mociones de impuestos.*

---

## 3. Gobernanza Emergente, 4 Facciones, Voto Racional e Historial Legislativo Bi-Temporal (Fase 6B)

Inspirado en los principios de gobernanza policéntrica de Elinor Ostrom [1] y en los modelos económicos de decisión electoral racional de Anthony Downs [8], [`core/governance_engine.py`](../../core/governance_engine.py) transforma la política en un proceso institucional auditable sin texto opaco ni resultados preprogramados.

### 3.1 Censo Real de 4 Facciones sobre los `205` NPCs

Al arrancar el mundo, [`GovernanceEngine.register_population_factions()`](../../core/governance_engine.py#L124-L133) clasifica determinísticamente a cada uno de los `205` habitantes mediante [`assign_faction_for_npc(role, biome_id)`](../../core/governance_engine.py#L51-L63) en una de las cuatro facciones definidas en [`FACTIONS_CATALOG`](../../core/governance_engine.py#L19-L48):

| Facción (`faction_id`) | Nombre Institucional | Población (`N=205`) | Cuota (%) | Tope Fiscal Preferido | Prioridades Programáticas |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `gremio_artesanos` | Gremio de Artesanos y Obradores del Valle | **`148`** | **`72,2 %`** | `10 %` | `precios_justos`, `impuestos_bajos`, `subsidio_escasez`, `obras_comunales` |
| `camara_mercantil` | Cámara Mercantil y Aduanas de Bahiagris | **`27`** | **`13,2 %`** | `16 %` | `libre_precio`, `tesoreria_solida`, `aranceles`, `contratos` |
| `guardia_comarcal` | Guardia Comarcal y Patrulla de Pasos | **`18`** | **`8,8 %`** | `15 %` | `orden`, `tesoreria_solida`, `boicot_estafadores`, `obras_comunales` |
| `circulo_erudito` | Círculo Erudito y Sacerdotal del Alba | **`12`** | **`5,9 %`** | `12 %` | `solidaridad`, `subsidio_escasez`, `obras_comunales`, `cultura` |

*Tabla 3. Distribución real de las cuatro facciones sobre el censo íntegro de `205` habitantes de Aethelgard ([`core/governance_engine.py#L19-L63`](../../core/governance_engine.py#L19-L63)).*

### 3.2 Taxonomía de las 6 Mociones Contextuales y Función de Utilidad Electoral

A través de [`propose_contextual_motion()`](../../core/governance_engine.py#L203-L298), cualquier agente puede proponer mociones que brotan del estado vivo del mundo (o bien por selección contextual automática ante crisis de mercado, tesorería baja, fraude detectado en el córtex bi-temporal o solares edificables libres):

1. `LOWER_TAXES`: rebaja el impuesto comercial en `−4 %` (suelo `4 %`).
2. `RAISE_TAXES`: eleva el impuesto comercial en `+4 %` (techo `18 %`) para sanear la Tesorería.
3. `EMERGENCY_SUBSIDY`: desembolsa `20,0 MP` de Tesorería (si hay fondos) para activar subsidio de harina/trigo durante `192` ticks (`2` días).
4. `SOLIDARITY_PRICE_CAP`: fija un techo de precios `2,0×` sobre las materias primas durante `192` ticks (`2` días).
5. `COMMUNAL_BUILD_GRANT`: asigna `35,0 MP` de Tesorería a un solar edificable disponible (aportando materiales equivalentes en `WorldServer`).
6. `GUILD_BOYCOTT`: decreta un **embargo comercial oficial** contra una entidad estafadora (`boycotted_entities`) que bloquea transacciones en toda Aethelgard, incluso ante comerciantes que nunca fueron estafados directamente.

Para cada votante $i$ y moción $m$ presentada por el proponente $p$, [`evaluate_voter_decision()`](../../core/governance_engine.py#L300-L420) calcula una **utilidad electoral escalar acotada** $V(i, m) \in [-1{,}0,\; +1{,}0]$ con trazabilidad completa en lenguaje natural (`rationale`):

$$V(i, m) = \text{clip}\!\Big( U_{\text{fac}}(i, m) + U_{\text{prop}}(i, p) + U_{\text{ToM}}(i, p) + U_{\text{rel}}(i, p) + \Delta_{\text{soc}}(i, p),\; -1{,}0,\; +1{,}0 \Big)$$

donde:
- $U_{\text{fac}}(i, m)$ agrega la alineación de facción, la liquidez personal en plata (`silver_coins`), la salud de la Tesorería Comunal (`treasury_silver`), los valores nucleares (`core_values`) y los hechos bi-temporales de fraude conocidos por $i$ ([`core/governance_engine.py#L317-L380`](../../core/governance_engine.py#L317-L380)).
- $U_{\text{prop}}(i, p) = +0{,}60 \cdot \mathbb{I}_{i = p}$ refleja el impulso del proponente sobre su propia iniciativa.
- $U_{\text{ToM}}(i, p) = -0{,}45 \cdot s_{i \to p}^{\text{ToM}} \cdot \mathbb{I}_{s_{i \to p}^{\text{ToM}} \ge 0{,}35}$ penaliza propuestas provenientes de agentes bajo sospecha epistémica.
- $U_{\text{rel}}(i, p) = +0{,}25 \cdot \text{sentiment}(i \to p)$ incorpora la valencia de la relación en `VanguardCognitiveCortex`.
- $\Delta_{\text{soc}}(i, p) \in [-0{,}55,\; +0{,}45]$ introduce el **sesgo social y de parentesco de Fase 7** calculado por [`SocialBondsEngine.get_political_social_bias()`](../../core/social_bonds_engine.py#L303-L333) (analizado en la Sección 6.2).

El veredicto individual sigue una regla de tres bandas con umbral simétrico de indiferencia $\theta = 0{,}15$:

$$\text{Voto}(i, m) = \begin{cases} \texttt{YES} & \text{si } V(i, m) \ge +0{,}15 \\ \texttt{NO} & \text{si } V(i, m) \le -0{,}15 \\ \texttt{ABSTAIN} & \text{si } |V(i, m)| < 0{,}15 \end{cases}$$

La moción solo se promulga en [`conduct_assembly_vote()`](../../core/governance_engine.py#L422-L496) bajo **mayoría estricta** ($\text{YES} > \text{NO}$): **un empate fracasa**. Cuando se aprueba, [`_enact_motion()`](../../core/governance_engine.py#L498-L571) ejecuta el cambio fiscal/económico real, inscribe un registro en `policy_history` consultable temporalmente mediante [`query_policy_as_of(key, tick)`](../../core/governance_engine.py#L189-L201), inserta un hecho bi-temporal `ley_vigente` en el córtex de todos los agentes hidratados y emite un atractor dinámico `attr_ley_*` en el campo narrativo.

### 3.3 Parlamento Equilibrado Empírico (`6` Mociones × `8` Votantes)

Para inspeccionar el choque ideológico entre las cuatro facciones sin que la mayoría demográfica artesanal oculte el equilibrio deliberativo, evaluamos las `6` mociones sobre un parlamento paritario de `8` ciudadanos (`2` representantes por facción: `Valia` y `Bruno` por Artesanos; `Julian` y `Samira` por Cámara Mercantil; `Belisario` y `Roderick` por Guardia Comarcal; `Elena` y `Marta` por Círculo Erudito). La **Figura 3** presenta el censo completo de `205` NPCs junto con el mapa de calor de los `48` votos individuales y sus puntuaciones exactas.

![Censo de 4 Facciones sobre 205 NPCs y Matriz de Votación del Parlamento (6 Mociones × 8 Votantes)](images/art05_fig03_facciones_205_y_matriz_votacion_asamblea.svg)

*Figura 3. (Izquierda) Distribución real de los `205` habitantes de Aethelgard en las cuatro facciones institucionales y sus prioridades programáticas. (Derecha) Matriz completa de `6` mociones × `8` parlamentarios con utilidad exacta $V(i, m)$, veredicto (`YES`/`NO`/`ABST`), impacto en Tesorería y resultado final.*

Tres resultados clave emergen de esta matriz de `48` votos:

1. **Bloqueo legislativo real ante empate fiscal (`LOWER_TAXES`):** con una Tesorería moderada (`70,0 MP < 90,0 MP`), la coalición Artesanos + Eruditos vota `YES` (`Valia +1,00`, `Bruno +0,70`, `Elena +0,35`, `Marta +0,35`), pero Cámara Mercantil + Guardia Comarcal bloquean unánimemente (`−0,45` los cuatro) por temor a desfinanciar la comarca. El resultado **`4 YES / 4 NO` rechaza la rebaja fiscal**, demostrando tensión política genuina.
2. **Alineación pragmática en crisis (`RAISE_TAXES`, `EMERGENCY_SUBSIDY`, `SOLIDARITY_PRICE_CAP`):** cuando la Tesorería cae a `55,0 MP`, el Círculo Erudito se suma a Mercantil + Guardia (`+0,30`), aprobando el alza impositiva (`6Y/2N`) frente a la oposición artesanal (`−0,15`). En `SOLIDARITY_PRICE_CAP`, la Cámara Mercantil defiende en solitario el libre precio (`Julian −0,45`, `Samira −0,45`), pero pierde `6Y/2N`. En `EMERGENCY_SUBSIDY`, `Julian` se abstiene (`0,00`) mientras los otros `7` votan `YES`, desembolsando exactamente `20,0 MP` (`110,0 → 90,0 MP`).
3. **Embargo por evidencia y principios (`GUILD_BOYCOTT` contra `Malcor`):** solo `Valia` (víctima con hecho bi-temporal de estafa, `+0,70`) y `Belisario` (proponente de la Guardia, `+1,00`), junto a `Bruno` y `Samira` (por valores de honestidad/comercio justo, `+0,35`), superan el umbral, aprobando el boicot **`4 YES / 0 NO / 4 ABSTAIN`** —y bloqueando inmediatamente a `Malcor` ante un tercero no estafado (`Kaelen`, verificado en el Benchmark `#16`).

---

## 4. Agencia Económica Bilateral, Reputación Comercial de 5 Niveles, Difusión Gremial y Crédito (Fase 6A)

Mientras `CityResourceMarket` y `GovernanceEngine` regulan la macroeconomía comarcal, las transacciones entre individuos descansan en cuatro módulos acoplados: [`core/agency_tools.py`](../../core/agency_tools.py), [`core/social_institutions.py`](../../core/social_institutions.py), [`core/reputation_commerce.py`](../../core/reputation_commerce.py) y [`memory/social_diffusion.py`](../../memory/social_diffusion.py).

### 4.1 `SocialReputationEngine`: Política Comercial en $<0{,}05\text{ ms}$ y Regla de Procedencia `0,40`

Antes de cerrar cualquier compraventa (tanto jugador↔NPC como NPC↔NPC), [`SocialReputationEngine.evaluate_commercial_policy()`](../../core/reputation_commerce.py#L58-L169) fusiona en menos de `0,05 ms` y **`0` tokens LLM** tres capas del córtex del vendedor sobre el interlocutor $j$:

1. **Grafo de relaciones (`cortex.relations`):** pondera relaciones positivas (`GRATEFUL_TO +0,65`, `FAMILY_OF +0,55`, `INDEBTED_TO +0,45`, `ALLIED_WITH +0,40`, `TRUSTS +0,35`, `APPRENTICE_OF +0,35`) y negativas (`SCAMMED_BY −0,80`, `DECEIVED_BY −0,75`, `HOSTILE_TO −0,70`, `SUSPECTS −0,50`) multiplicadas por $\max(0{,}35, |w_r|)$.
2. **Hechos bi-temporales vigentes (`bi_temporal.query_current_facts()`):** detecta `alerta_estafa` (`−0,45`) o `estatus_confianza`/`reputacion_comercial` positiva (`+0,42`), atenuados por un **factor epistémico de procedencia** $\alpha_{\text{src}}$:

$$\alpha_{\text{src}} = \begin{cases} 1{,}00 & \text{si experiencia directa } (\texttt{direct\_observation}) \\ 0{,}40 & \text{si transmisión social o rumor } (\texttt{social\_transmission}) \end{cases}$$

3. **Teoría de la Mente (`sheet.tom`):** si el nivel de sospecha $s_{\text{ToM}} > 0{,}15$ o existen engaños registrados $n_{\text{dec}} > 0$, resta $\Delta_{\text{ToM}} = -\big(0{,}45\cdot\max(0, s_{\text{ToM}} - 0{,}10) + \min(0{,}25,\; 0{,}12\,n_{\text{dec}})\big)$.

El puntaje acotado $T(i, j) \in [-1{,}0,\; +1{,}0]$ determina de forma determinista el nivel comercial (`CommercialPolicy`):

| Nivel Comercial (`tier`) | Umbral $T(i, j)$ | Multiplicador de Precio | ¿Permite Comercio? | ¿Inspección de Monedas? | Evidencia Empírica Medida en Aethelgard |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `TRUSTED_BENEFACTOR` | $T \ge +0{,}40$ | **`0,80×`** (`−20 %`) | Sí | No | `Valia → Benefactor`: $T = +1{,}000$ (`GRATEFUL_TO +0,60` + `2× gratitud +0,42`) |
| `FRIENDLY` | $+0{,}15 \le T < +0{,}40$ | **`0,90×`** (`−10 %`) | Sí | No | `Valia → Amigo`: $T = +0{,}158$ (`TRUSTS +0,16`) |
| `NEUTRAL` | $-0{,}20 < T < +0{,}15$ | **`1,00×`** (estándar) | Sí | No | `Valia → Desconocido`: $T = 0{,}000$ (sin precedentes) |
| `SUSPICIOUS` | $-0{,}55 < T \le -0{,}20$ | **`1,30×`** (`+30 %`) | Sí (cautela) | **Sí** | `Bruno/Tressa/Kaelen → Estafador` (rumor 1–3 saltos): **$T = -0{,}467$**, `ToM = 0,350` |
| `BLACKLISTED_FRAUDSTER` | $T \le -0{,}55$ | **`0,00×`** (veto total) | **No (0 tok)** | **Sí** | `Valia → Estafador` (víctima directa): **$T = -1{,}000$**, `ToM = 0,750` |

*Tabla 4. Tabla de verdad y mediciones empíricas de los cinco niveles de [`SocialReputationEngine`](../../core/reputation_commerce.py#L42-L169).*

Obsérvese la **propiedad epistémica clave** que diferencia la experiencia directa del rumor gremial: cuando un estafador paga con monedas falsas a `Valia`, esta lo incluye inmediatamente en `BLACKLISTED_FRAUDSTER` ($T = -1{,}000$, `allow_trade = False`, bloqueo en `0` tokens LLM). Al compartir espacio en la taberna con `Bruno`, [`SocialKnowledgeDiffusionEngine.diffuse_knowledge_in_location()`](../../memory/social_diffusion.py#L36-L273) propaga la alerta con `source_type="social_transmission"`. Gracias al factor $\alpha_{\text{src}} = 0{,}40$, `Bruno` —y tras el 2.º salto `Tressa`, y tras el 3.º salto `Kaelen`— no aplica un veto absoluto sin pruebas directas, sino que converge exactamente a **`SUSPICIOUS`** ($T = -0{,}467 = -0{,}17_{\text{grafo}} - 0{,}18_{\text{rumor}} - 0{,}11_{\text{ToM}}$), exige inspección física de monedas y aplica un recargo disuasorio del **`+30 %`** (`1,30×`). Solo si la Asamblea ratifica un `GUILD_BOYCOTT` oficial (Sección 3.3), el veto se eleva a prohibición comarcal absoluta.

### 4.2 Herramientas Bilaterales (`NPCAgencyToolbox`), `MoralLedger` y Préstamos `0 %` vs. `+10 %`

[`NPCAgencyToolbox`](../../core/agency_tools.py#L41-L440) expone un catálogo tipado (`TOOL_SCHEMAS`, [`core/agency_tools.py#L32-L39`](../../core/agency_tools.py#L32-L39)) de `5` acciones económicas auditables que cualquier NPC hidratado puede ejecutar con efectos reales sobre plata, inventarios, impuestos, relaciones y memoria moral:

1. **Comercio bilateral (`trade_with_npc`, [`L51-L125`](../../core/agency_tools.py#L51-L125)):** verifica ausencia de embargo `is_boycotted()` y política `allow_trade` del vendedor, aplica el multiplicador reputacional sobre el precio de mercado, deduce la plata del comprador, recauda el impuesto vigente hacia `GovernanceEngine.collect_tax()` y crea aristas recíprocas `TRADES_WITH` en ambos córtex.
2. **Contratos bilaterales formales (`propose_contract` / `settle_due_contracts`, [`L126-L222`](../../core/agency_tools.py#L126-L222)):** registra un `SocialContract` ([`core/social_institutions.py#L11-L25`](../../core/social_institutions.py#L11-L25)) con fecha de vencimiento. Al liquidarse con éxito (`Valia ↔ Bruno`, `12,0 MP`, impuesto recaudado `0,96 MP` al `8 %`), registra un favor en [`MoralLedger`](../../core/social_institutions.py#L35-L81) (`+0,35`); ante incumplimiento (`Tressa ↔ Bruno`), anota un agravio (`−0,40`) y eleva la sospecha `ToM` (`+0,22`).
3. **Sistema crediticio diferenciado por parentesco (`request_loan` / `settle_due_loans`, [`L224-L325`](../../core/agency_tools.py#L224-L325)):** cuando un prestatario solicita un préstamo $L$, el motor consulta el grafo de `KinshipEngine` para distinguir el **crédito solidario familiar** del **crédito comercial estándar**:

$$\text{Devolución}(b, l, L) = \begin{cases} L \cdot 1{,}00 \;\;(\mathbf{0\,\%\text{ interés}}) & \text{si } b \text{ y } l \text{ son familiares directos o afines} \\ L \cdot 1{,}10 \;\;(\mathbf{+10\,\%\text{ interés}}) & \text{si préstamo comercial entre no familiares} \end{cases}$$

En nuestra prueba empírica emparejada sobre `20,0 MP` a `20` ticks de vencimiento:
- **Préstamo familiar (`Bruno → Hal`, padre→hijo):** exigió exactamente **`20,0 MP`** (`0 %`), fue reembolsado puntualmente y elevó el saldo de `MoralLedger` de `Bruno` sobre `Hal` a **`+0,35`**.
- **Préstamo comercial (`Valia → Tressa`, no familiares):** exigió **`22,0 MP`** (`+10 %`), incurrió en impago por insolvencia y hundió el `MoralLedger` de `Valia` sobre `Tressa` a **`−0,55`**, disparando su sospecha `ToM` hasta **`0,40`**.
4. **Patrocinio autónomo de obras comunales (`contribute_to_communal_build`, [`L327-L378`](../../core/agency_tools.py#L327-L378)):** permite a un NPC solvente invertir plata en alguno de los `100` solares edificables de la comarca (`+12` madera y `+10` piedra por contribución o finalización de obra), generando hechos bi-temporales de mecenazgo y gratitud comunitaria.

La **Figura 4** visualiza conjuntamente los cinco niveles de reputación, la cadena de difusión gremial de `3` saltos y el contraste medido entre préstamos familiares, comerciales y contratos.

![Reputación Comercial de 5 Niveles, Difusión Gremial en 3 Saltos y Sistema Crediticio/Contractual](images/art05_fig04_reputacion_5niveles_difusion_y_credito.svg)

*Figura 4. (Izquierda) Niveles de `SocialReputationEngine`, multiplicadores de precio (`0,80×` a `0,00×`) y convergencia invariante de la difusión gremial en `3` saltos (`Valia → Bruno → Tressa → Kaelen`: $T = -0{,}467$, `ToM = 0,350`, `1,30×`). (Derecha) Comparativa empírica entre préstamo familiar al `0 %` reembolsado (`+0,35` en `MoralLedger`), préstamo comercial al `+10 %` en mora (`−0,55` y `ToM = 0,40`) y liquidación de contratos bilaterales.*

---

## 5. Grafo Genealógico de 3 Generaciones, Cortafuegos Anti-Consanguinidad y Demografía Viva (Fase 7A)

A diferencia de los sistemas que almacenan el apellido como mera cadena descriptiva, [`core/kinship_engine.py`](../../core/kinship_engine.py) (`961` líneas) construye un **grafo genealógico dirigido e inferencial de tres generaciones** capaz de deducir automáticamente `12` categorías de parentesco, impedir uniones consanguíneas, celebrar matrimonios y divorcios bi-temporales, gestar nuevos NPCs con identidad propia y procesar envejecimiento, mortalidad opcional y herencias.

### 5.1 Inferencia Genealógica 3G y Censo Inicial (`T = 0`)

A partir de las aristas primarias `PARENT_OF` (`parents_of[child]`, `children_of[parent]`) y de los enlaces conyugales activos (`spouses`) e históricos (`ex_spouses`), [`KinshipEngine.get_relationship(a, b)`](../../core/kinship_engine.py#L315-L358) infiere dinámicamente las relaciones de 1.º, 2.º y 3.º grado sin necesidad de materializar matrices densas:

- **1.º grado:** `parent` / `child` (biológico), `spouse` / `ex_spouse` (conyugal).
- **2.º grado:** `sibling` (al menos un progenitor compartido), `grandparent` / `grandchild` (composición de dos aristas `PARENT_OF`).
- **3.º grado:** `uncle_aunt` / `nephew_niece` (hermano de progenitor o hijo de hermano), `cousin` (hijo de tío/tía), `in_law` (padres o hermanos del cónyuge actual, o cónyuge de un hermano).

El escaneo real del censo inicial de `205` NPCs en `T = 0` ([`KinshipEngine.initialize_from_catalog()`](../../core/kinship_engine.py#L135-L240)) arroja la estructura demográfica de base resumida en la **Tabla 5**:

| Métrica del Censo Genealógico (`T = 0`) | Valor Empírico Medido | Detalle Estructural |
| :--- | :---: | :--- |
| **Población total base** | **`205` NPCs** | `203` en etapa `adulto`, `2` en etapa `anciano` (`>65` años) |
| **Rango y media de edad** | **`18–68` años** (media **`38,0`**) | Generación coherente entre padres, hijos y nietos |
| **Grupos / unidades familiares** | **`92` grupos** (`14` clanes consanguíneos) | Incluye hogares nucleares, gremiales y clanes de 3 generaciones |
| **Matrimonios activos iniciales** | **`11` parejas** | `22` cónyuges enlazados con historial `MarriageRecord` |
| **Aristas primarias `PARENT_OF`** | **`47` vínculos** | Fundamento del árbol ascendente/descendente |
| **Pares de hermanos (`sibling`)** | **`20` pares** | Inferidos dinámicamente por progenitor común |
| **Pares abuelo–nieto (`grandparent`)** | **`5` pares** | Inferencia de 2.ª generación (ej. `Familia Thorne`) |
| **Pares tío–sobrino (`uncle_aunt`)** | **`5` pares** | Inferencia colateral de 3.º grado |

*Tabla 5. Radiografía completa del grafo genealógico inicial en `T = 0` (`scratch/art05_empirical_data.json`).*

### 5.2 Cortafuegos Anti-Consanguinidad (`CLOSE_BLOOD_CODES`) y Árbol de la Familia Thorne

Para garantizar la integridad ética y biológica de cualquier enlace romántico o matrimonial emergente, [`CLOSE_BLOOD_CODES`](../../core/kinship_engine.py#L35-L38) define un conjunto cerrado de **`8` códigos de parentesco consanguíneo bloqueado**:

$$\mathcal{C}_{\text{block}} = \{\texttt{self},\; \texttt{parent},\; \texttt{child},\; \texttt{sibling},\; \texttt{grandparent},\; \texttt{grandchild},\; \texttt{uncle\_aunt},\; \texttt{nephew\_niece}\}$$

Este cortafuegos actúa en **tres niveles simultáneos** de la arquitectura:
1. En [`SocialBondsEngine.record_social_interaction()`](../../core/social_bonds_engine.py#L135-L136), cualquier interacción entre dos NPCs con `are_closely_related(a, b) == True` fuerza determinísticamente `bd.romantic = 0.0` e impide la transición a los estadios `courting` o `partner`.
2. En [`KinshipEngine.marry()`](../../core/kinship_engine.py#L433-L496), toda solicitud matrimonial verifica primero unicidad marital y a continuación `are_closely_related(a, b)`, rechazando con diagnóstico explícito cualquier intento dentro de $\mathcal{C}_{\text{block}}$.
3. En [`KinshipEngine.conceive_child()`](../../core/kinship_engine.py#L549-L590), la concepción solo se autoriza para parejas no consanguíneas (y respetando el techo de capacidad poblacional `max_population = 260`).

La **Figura 5** reconstruye el árbol real de tres generaciones de la **Familia Thorne** —incluyendo el matrimonio exogámico autorizado entre `Nalia` y `Gervasio`, el nacimiento dinámico de su hija `Brisa` (que se infiere instantáneamente como **nieta** de `Ronald`/`Remedios`, **sobrina** de `Jarek`/`Braulio` y **prima** de `Aurelia`/`Cosme`) y los resultados de las `5` pruebas del cortafuegos anti-consanguinidad.

![Árbol Genealógico de 3 Generaciones (Familia Thorne), Nacimiento Dinámico de Brisa y Matriz Anti-Consanguinidad](images/art05_fig05_genealogia_3generaciones_y_consanguinidad.svg)

*Figura 5. (Izquierda) Grafo genealógico verificado de la Familia Thorne a lo largo de tres generaciones (`G1` abuelos `Ronald`+`Remedios` $\rightarrow$ `G2` hijos `Jarek`, `Nalia`, `Braulio` $\rightarrow$ `G3` nietos `Aurelia`, `Cosme` y la hija nacida dinámicamente `Brisa` tras el matrimonio `Nalia`+`Gervasio`, con inferencia automática de primo/sobrina/nieta). (Derecha) Veredicto del cortafuegos `CLOSE_BLOOD_CODES` sobre `5` pares de control.*

### 5.3 Demografía Viva Dual (`lab` vs. `realistic`), Etapas Vitales y Herencia en Plata

[`DemographyConfig`](../../core/kinship_engine.py#L41-L56) ofrece dos escalas temporales seleccionables según el objetivo experimental:

| Parámetro Demográfico | Modo `lab` (Observación Científica Acelerada) | Modo `realistic` (Campaña Histórica) |
| :--- | :---: | :---: |
| **Duración de gestación (`gestation_ticks`)** | `30` días (`2.880` ticks) | `270` días (`25.920` ticks) |
| **Duración por etapa (`stage_ticks`)** | `91` días / `1` estación (`8.736` ticks) | `6` años (`210.240` ticks) |
| **Transición `infante → niño → aprendiz → adulto`** | Días `0 → 91 → 182 → 273` (`3` estaciones) | Años `0 → 7 → 14 → 18` |
| **Tope poblacional seguro (`max_population`)** | `260` habitantes | `260` habitantes |
| **Mortalidad natural (`mortality_enabled`)** | Opcional (`False` por defecto; activable `>80` años) | Opcional (`False` por defecto; activable `>80` años) |

*Tabla 6. Parametrización dual de [`DemographyConfig`](../../core/kinship_engine.py#L41-L56) en `KinshipEngine`.*

Cuando `deliver_due_births()` ([`core/kinship_engine.py#L603-L734`](../../core/kinship_engine.py#L603-L734)) completa una gestación, instancia un **nuevo registro completo de NPC** con nombre único no repetido (`BABY_NAMES_FEMALE` / `BABY_NAMES_MALE`), apellido, residencia familiar, potencial de oficio heredado del taller progenitor (`inherited_role_potential`), aristas `PARENT_OF` bidireccionales, sincronización inmediata con los córtex de padres y abuelos, y un ritual comunitario (`attr_nacimiento_*`). Al avanzar [`tick_demography()`](../../core/kinship_engine.py#L736-L795), los recién nacidos recorren las cuatro etapas vitales (`infante` $\rightarrow$ `niño` $\rightarrow$ `aprendiz` asignado al taller familiar $\rightarrow$ `adulto` pleno con oficio).

Si se activa la mortalidad natural opcional (`mortality_enabled = True`), al cambiar cada año en `chronos.year` todo habitante con $\text{edad} \ge 80$ queda sujeto a una probabilidad anual creciente de fallecimiento natural ([`core/kinship_engine.py#L788-L794`](../../core/kinship_engine.py#L788-L794)):

$$p_{\text{death}}(\text{edad}) = \min\!\Big(0{,}65,\;\; 0{,}12 + 0{,}06 \cdot (\text{edad} - 80)\Big), \qquad \forall\,\text{edad} \ge 80$$

Ante un fallecimiento, [`_process_natural_passing()`](../../core/kinship_engine.py#L797-L863) retira al NPC del censo activo y de su localización, marca al cónyuge superviviente como `viudo`, registra memoria de duelo en la familia, emite un atractor de funeral y **reparte equitativamente el caudal en monedas de plata (`estate_silver`)** entre los herederos directos (cónyuge + hijos), como queda verificado en la herencia de `Ronald` (`120,0 MP` distribuidos entre `Remedios` y sus hijos en el Benchmark `#18`) y en la simulación demográfica de `3` años (`1.095` días) representada en la **Figura 6**.

![Demografía Viva a 3 Años (Modo Lab): Nacimientos, Transiciones de Etapas Vitales y Mortalidad con Herencia](images/art05_fig06_demografia_viva_3anios_etapas_herencia.svg)

*Figura 6. Simulación demográfica longitudinal de `3` años (`1.095` días en modo `lab`, `mortality_enabled = True`): (Izquierda) evolución de la población total (`205 → 210 → 209`) con `5` nacimientos dinámicos (`Brisa`, `Celia`, `Aarón`, `Brais`, `Ciro`), `15` transiciones de etapa (`infante → niño → aprendiz → adulto`) y `1` fallecimiento natural por vejez (`Yvaine`, `81` años en `T-70560`, caudal `96,0 MP`). (Derecha) Desglose temporal de la curva de riesgo de mortalidad $p_{\text{death}}(\text{edad})$ y reparto hereditario verificado (`Ronald: 120,0 MP`).*

---

## 6. Red de Vínculos Sociales 5D, Nepotismo Electoral y Mentoría *Voyager* (Fase 7A)

El parentesco define los lazos estructurales de sangre y alianza, pero el tejido afectivo cotidiano —amistades, cortejos, rivalidades mercantiles, enemistades mortales y transmisiones artesanales maestro–aprendiz— reside en [`core/social_bonds_engine.py`](../../core/social_bonds_engine.py) (`364` líneas). En consonancia con los estudios de lazo débil de Granovetter [21], el límite cognitivo social de Dunbar [22] y la cercanía relacional de *Humanoid Agents* [17], el motor representa cada relación diádica mediante un **vector continuo pentadimensional (`SocialBond`)** acotado en RAM para evitar el estallido combinatorio $O(N^2)$ de `20.910` pares posibles sobre `205` agentes.

### 6.1 Vector 5D, Máquina de 8 Estadios y Poda de Lazos Superficiales (`max_bonds = 2.500`)

Cada arista no dirigida identificada por `pair_key(a, b)` ([`L53-L55`](../../core/social_bonds_engine.py#L53-L55)) mantiene cinco dimensiones continuas:

$$\mathbf{b}_{a,b} = \Big(\text{affinity} \in [-1, 1],\; \text{trust} \in [0, 1],\; \text{romantic} \in [0, 1],\; \text{respect} \in [0, 1],\; \text{familiarity} \in [0, 1]\Big)$$

Tras cada interacción social registrada por [`record_social_interaction()`](../../core/social_bonds_engine.py#L119-L146), la familiaridad se incrementa en `+0,06` (con techo `1,00`), el componente romántico queda forzado a `0,0` si `are_closely_related(a, b)` es verdadero, y [`_compute_stage()`](../../core/social_bonds_engine.py#L99-L117) clasifica determinísticamente el vínculo en uno de **`8` estadios discretos** ordenados por precedencia:

1. **Cónyuge activo (`is_spouse`):** `partner` si $\text{affinity} > -0{,}25$; en caso contrario degrada a `rival`.
2. **Hostilidad severa:** `enemy` si $\text{affinity} \le -0{,}60$; `rival` si $-0{,}60 < \text{affinity} \le -0{,}25$.
3. **Eje romántico (solo si `not close_blood`):** `partner` si $\text{romantic} \ge 0{,}72 \land \text{affinity} \ge 0{,}50$; `courting` si $\text{romantic} \ge 0{,}42 \land \text{affinity} \ge 0{,}30$.
4. **Eje amistoso y de conocimiento:** `close_friend` si $\text{affinity} \ge 0{,}68 \land \text{trust} \ge 0{,}60$; `friend` si $\text{affinity} \ge 0{,}32$; `acquaintance` si $\text{familiarity} \ge 0{,}15$; y `stranger` en el resto de los casos.

Cuando el número total de vínculos supera `2.500` (~`24` vínculos activos de media por habitante, manteniendo la topología de lazos fuertes y puentes débiles útiles muy por debajo del umbral de Dunbar [22]), [`prune_stale_stranger_bonds()`](../../core/social_bonds_engine.py#L148-L165) purga exclusivamente los pares en `stranger`/`acquaintance` con $|\text{affinity}| < 0{,}20$, $\text{romantic} = 0{,}0$, $\le 2$ interacciones e inactividad $\ge 288$ ticks (`3` días), recortando la tabla hasta el `85 %` del límite (`2.125`) sin jamás borrar amistades, cortejos, familia ni rivalidades.

El **Diagrama 3** formaliza la máquina de estados completa de un vínculo 5D:

```mermaid
stateDiagram-v2
    [*] --> stranger : "Primer encuentro (familiarity < 0,15)"
    stranger --> acquaintance : "familiarity >= 0,15"
    stranger --> [*] : "Poda O(N^2) si inactivo >= 288t y |af| < 0,20"
    acquaintance --> [*] : "Poda O(N^2) si inactivo >= 288t y <= 2 inter."
    acquaintance --> friend : "affinity >= 0,32"
    friend --> close_friend : "affinity >= 0,68 y trust >= 0,60"
    friend --> courting : "not close_blood · rom >= 0,42 y af >= 0,30"
    close_friend --> courting : "not close_blood · rom >= 0,42 y af >= 0,30"
    courting --> partner : "rom >= 0,72 y af >= 0,50 (o Boda)"
    acquaintance --> rival : "affinity <= -0,25"
    friend --> rival : "affinity <= -0,25"
    partner --> rival : "crisis conyugal (affinity <= -0,25)"
    rival --> enemy : "affinity <= -0,60 (traicion / exposicion)"
    partner --> enemy : "infidelidad expuesta + divorcio (af = -0,75)"
```

*Diagrama 3. Máquina de estados finitos (`stateDiagram-v2`) de los `8` estadios de `SocialBond` en [`core/social_bonds_engine.py#L99-L165`](../../core/social_bonds_engine.py#L99-L165), incluyendo la protección anti-consanguinidad y la poda de lazos superficiales caducos.*

En nuestra ejecución empírica sobre la población completa de `205` NPCs durante **`10` días simulados (`960` ticks)**, la red afectiva evolucionó desde **`78` vínculos semilla** iniciales (`11` `partner`, `47` `close_friend`, `20` `friend` derivados de las familias en `T = 0`) hasta **`603` vínculos activos** (`×7,73` crecimiento orgánico): `310` `stranger`, `154` `acquaintance` (puentes débiles de Granovetter [21]), `41` `friend`, `70` `close_friend`, `4` parejas emergentes en `courting` (por ejemplo, `Nemesio de Recolectores ↔ Saturnina` con `affinity = 0,60, trust = 0,75, romantic = 0,56`) y `24` `partner`.

### 6.2 Nepotismo Electoral y Rivalidad Política (`get_political_social_bias`)

La política en sociedades reales nunca es puramente ideológica: los vínculos familiares, las amistades estrechas, los divorcios traumáticos y las rivalidades deforman el voto sobre iniciativas idénticas. [`SocialBondsEngine.get_political_social_bias()`](../../core/social_bonds_engine.py#L303-L333) inyecta en `GovernanceEngine` (Sección 3.2) un sesgo aditivo y auditable $\Delta_{\text{soc}}(v, p) \in [-0{,}55,\; +0{,}45]$:

$$\Delta_{\text{soc}}(v, p) = \text{clip}\!\Big(\delta_{\text{kin}}(v, p) + \delta_{\text{bond}}(v, p),\;\; -0{,}55,\;\; +0{,}45\Big)$$

con dos sumandos ortogonales:

$$\delta_{\text{kin}}(v, p) = \begin{cases} +0{,}28 & \text{si } \text{rel}(v,p) \in \{\texttt{spouse}, \texttt{parent}, \texttt{child}, \texttt{sibling}\} \\ +0{,}14 & \text{si } \text{rel}(v,p) \in \{\texttt{grandparent}, \texttt{grandchild}, \texttt{uncle\_aunt}, \texttt{nephew\_niece}, \texttt{cousin}, \texttt{in\_law}\} \\ -0{,}35 & \text{si } \text{rel}(v,p) = \texttt{ex\_spouse} \\ 0{,}00 & \text{en otro caso} \end{cases}$$

$$\delta_{\text{bond}}(v, p) = \begin{cases} -0{,}32 & \text{si } \text{stage}(v,p) \in \{\texttt{enemy}, \texttt{rival}\} \lor \text{affinity}(v,p) \le -0{,}30 \\ +0{,}16 & \text{si } \text{stage}(v,p) \in \{\texttt{close\_friend}, \texttt{partner}\} \land \delta_{\text{kin}} \neq +0{,}28 \\ 0{,}00 & \text{en otro caso} \end{cases}$$

El barrido completo medido sobre `9` configuraciones relacionales frente a un mismo proponente (`Gervasio`) recorre exactamente el rango completo **`+0,280` (hermano/cónyuge/padre)** $\rightarrow$ **`+0,160` (amiga íntima)** $\rightarrow$ **`+0,140` (cuñado/político)** $\rightarrow$ **`0,000` (sin vínculo)** $\rightarrow$ **`−0,190` (ex-cónyuge sin odio, `−0,35 + 0,16`)** $\rightarrow$ **`−0,320` (rival comercial)** $\rightarrow$ **`−0,550` (ex-cónyuge enemiga tras infidelidad, acotado desde `−0,35 − 0,32 = −0,67`)**.

### 6.3 Mentoría Formal *Voyager* (`65 %`) frente a Difusión Casual (`45 %`)

Para cerrar el puente entre la autonomía individual del **Artículo 04** —bibliotecas ejecutables tipo *Voyager* [14] y reglas verbales *ExpeL*/*Reflexion* [15, 16]— y la transmisión cultural intergeneracional, [`establish_mentorship()`](../../core/social_bonds_engine.py#L188-L227) y [`transfer_mentorship_knowledge()`](../../core/social_bonds_engine.py#L229-L298) permiten que un maestro transfiera competencias reales a un aprendiz:

1. **Clonación de `ExecutableSkill` (*Voyager*):** selecciona una habilidad no poseída por el aprendiz, realiza una copia profunda (`copy.deepcopy`), establece `source_origin = "Mentoría de <Mentor>"` y asigna una retención inicial de maestría del **`65 %`**:

$$M_{\text{aprendiz}}^{\text{mentoría}} = \max\!\big(0{,}25,\;\; 0{,}65 \cdot M_{\text{mentor}}\big) \quad \text{vs.} \quad M_{\text{oyente}}^{\text{difusión casual}} = \max\!\big(0{,}20,\;\; 0{,}45 \cdot M_{\text{mentor}}\big)$$

2. **Transmisión de lecciones *ExpeL*:** busca reflexiones activas marcadas con `metadata["expel_lesson"] = True` y las inyecta en la memoria reflexiva del aprendiz con etiqueta `[Aprendido de mi mentor ...]`, acelerando su curva de adaptación sin que deba sufrir el mismo error físico.
3. **Grafo de relaciones:** crea aristas recíprocas `MENTOR_OF` y `APPRENTICE_OF` (`weight = 0,88`, `sentiment = +0,55`), reforzando afinidad (`+0,22`), confianza (`+0,25`) y respeto (`+0,35`).

En nuestro contraste emparejado sobre la habilidad artesanal **`Hogaza Especiada de Centeno y Miel.`** dominada por el maestro panadero `Bruno` ($M = 0{,}80$):
- Su aprendiz formal **`Hal`** hereda inmediatamente **`M = 0,52`** (`65 %`, procedencia `"Mentoría de Bruno"`).
- La oyente ocasional en taberna **`Tressa`** (vía [`SocialKnowledgeDiffusionEngine`](../../memory/social_diffusion.py#L36-L273)) adquiere la misma técnica con **`M = 0,36`** (`45 %`, procedencia `"maestro:Bruno"`), validando una ventaja estructural de **`+44,4 %` relativo** (`+0,16` puntos de maestría) a favor de la institución gremial de la mentoría.

La **Figura 7** presenta las tres evidencias empíricas de `SocialBondsEngine`: el crecimiento de la red en `10` días, el gradiente divergente de nepotismo electoral y la ventaja de la mentoría *Voyager*.

![Red de Vínculos 5D (78 → 603 en 10 días), Gradiente de Nepotismo Electoral y Mentoría Voyager (65 % vs. 45 %)](images/art05_fig07_vinculos_nepotismo_y_mentoria_voyager.svg)

*Figura 7. (A) Expansión orgánica de los vínculos sociales 5D desde `78` lazos semilla (`T = 0`) hasta `603` vínculos en el Día 10 (`960` ticks) sobre los `205` habitantes. (B) Gradiente divergente del sesgo político $\Delta_{\text{soc}}$ (`+0,280` hasta `−0,550`) sobre un mismo proponente. (C) Transferencia real de la habilidad Voyager de `Bruno` (`0,80`) hacia su aprendiz `Hal` (`0,52`, `65 %`) frente a la difusión casual hacia `Tressa` (`0,36`, `45 %`).*

---

## 7. Secretos con Teoría de la Mente de 2.º Orden (*Sally–Anne*), Escándalo y Epidemia de Rumores (Fase 7B)

La diferencia fundamental entre un registro global de eventos y una sociedad psicológicamente creíble radica en la **asimetría epistémica**: *quién sabe qué, y qué cree cada agente que sabe otro agente* [10, 11]. Aethelgard v40 materializa esta capacidad acoplando tres motores especializados: [`core/theory_of_mind.py`](../../core/theory_of_mind.py) (`257` líneas), [`core/secrets_and_drama_engine.py`](../../core/secrets_and_drama_engine.py) (`372` líneas) y [`core/epidemic_rumors.py`](../../core/epidemic_rumors.py) (`112` líneas).

### 7.1 `TheoryOfMindEngine` y la Cascada de 5 Fases de un Secreto Extramatrimonial

[`TheoryOfMindEngine`](../../core/theory_of_mind.py#L41-L257) mantiene en cada agente un diccionario de modelos mentales de terceros (`MentalModelOfOther`, [`L29-L40`](../../core/theory_of_mind.py#L29-L40)) que almacena: (a) intención percibida; (b) nivel de sospecha continuo `suspicion_level` $\in [0, 1]$; (c) lista de engaños detectados; y (d) el mapa de creencias atribuidas de 2.º orden `attributed_beliefs[fact_key] = (believed_value, observed_tick)`.

Cuando [`evaluate_false_belief(target, fact_key, actual_current_value)`](../../core/theory_of_mind.py#L71-L104) compara la última creencia que `target` observó frente al estado actual del mundo, reproduce el paradigma clásico de falsa creencia **Sally–Anne** [11]: por ejemplo, en el Benchmark `#3`, `Valia` sabe que `Bruno` cree que el cofre gremial sigue en `tahona_bruno` (visto en `T-10`) aunque la realidad actual sea `taberna_el_roble`, prediciendo explícitamente su conducta errónea (`Precision = 1,00`, `Recall = 1,00`, `F1 = 1,00` sobre contradicciones dinámicas y falsas creencias).

[`SecretsAndDramaEngine`](../../core/secrets_and_drama_engine.py#L46-L372) traslada este mecanismo directamente al drama social emergente mediante cuatro operaciones causales:

1. **Inicio clandestino e instalación de falsa creencia ([`start_extramarital_affair()`](../../core/secrets_and_drama_engine.py#L55-L138)):** cuando `Gervasio` (casado con `Nalia` en `T-10`) inicia un romance secreto con `Valia` en `T-25`, el secreto nace con `status = "hidden"` y `knowers = {Gervasio, Valia}`. Crucialmente, **no se escribe absolutamente nada en el córtex de `Nalia`**. En su lugar, en el `TheoryOfMindEngine` de `Gervasio` se registra la creencia atribuida de 2.º orden `record_other_belief("Nalia", "fidelidad_gervasio", "fiel", tick=25)`: `Gervasio` **sabe que `Nalia` sostiene una falsa creencia** (`evaluate_false_belief(...)["has_false_belief"] == True`), mientras `Nalia` mantiene intacta su afinidad (`+0,35`), su placer PAD (`+0,75`) y su baja sospecha (`0,10`).
2. **Testigo presencial por co-localización ([`check_secret_witnessing()`](../../core/secrets_and_drama_engine.py#L140-L186)):** en `T-40`, `Bruno` coincide físicamente en la taberna con `Gervasio` y `Valia` durante un encuentro clandestino. Al presenciarlo, `Bruno` ingresa en `knowers` (`2 → 3`), el secreto transiciona a `status = "rumored"` y se inyecta un episodio privado en el córtex de `Bruno` —pero `Nalia` sigue sin saberlo.
3. **Filtración selectiva por chisme ([`attempt_gossip_leak()`](../../core/secrets_and_drama_engine.py#L188-L233)):** en `T-45`, `Bruno` confía el secreto a `Tressa` (`knowers: 3 → 4`), propagando el hecho con `provenance = "social_transmission"` y respetando filtros de confianza y lealtad hacia los implicados.
4. **Revelación al cónyuge traicionado, colapso afectivo-moral y divorcio bi-temporal ([`expose_affair()`](../../core/secrets_and_drama_engine.py#L235-L346)):** en `T-50`, `Tressa` revela el engaño a `Nalia` (`knowers: 4 → 5`, `status = "exposed"`). En un único paso causal auditable se desencadena una cascada en **seis capas simultáneas**:
   - **`TheoryOfMindEngine`:** `nalia_tom_suspicion` salta de **`0,10 → 0,95`** (`+0,85`).
   - **`SocialBondsEngine`:** la afinidad `Nalia ↔ Gervasio` colapsa de **`+0,35` (`partner`) $\rightarrow$ `−0,75` (`enemy`)** (`Δ = −1,10`).
   - **Afecto PAD [24]:** el placer de `Nalia` cae de **`+0,75 → −0,30`** y su activación (*arousal*) sube al techo **`0,55 → 1,00`**.
   - **`MoralLedger`:** se registra un agravio grave de **`0,00 → −0,95`**.
   - **`KinshipEngine` + `BiTemporalStore`:** se ejecuta automáticamente `divorce("Nalia", "Gervasio", "infidelidad expuesta", tick=50)`, preservando intacta la historia bi-temporal (**`as_of(15) = ["casado con Gervasio"]`** frente a **`as_of(50) = ["divorciado de Gervasio"]`**).
   - **Repercusión política en `GovernanceEngine`:** al presentar `Gervasio` la moción `LOWER_TAXES`, su hermano `Hal` vota **`YES (+0,742)`** (`"defiende márgenes artesanales; lealtad familiar (hermano)"`), mientras su ex-cónyuge `Nalia` —pese a pertenecer exactamente a la **misma facción** (`gremio_artesanos`)— vota **`NO (−0,428)`** (`"defiende márgenes artesanales; desconfianza ToM hacia Gervasio; ruptura matrimonial previa; rivalidad social (enemy, af=-0.75)"`), produciendo una divergencia electoral de **`Δ = 1,170`** puramente atribuible al drama emergente.

El **Diagrama 4** captura la secuencia cronológica íntegra de estos eventos entre los siete actores y motores implicados:

```mermaid
sequenceDiagram
    participant Ger as "Gervasio (Esposo)"
    participant Val as "Valia (Amante)"
    participant Nal as "Nalia (Esposa)"
    participant Bru as "Bruno (Testigo)"
    participant Tre as "Tressa (Confidente)"
    participant Kin as "Kinship + BiTemporal"
    participant Gov as "GovernanceEngine"

    Note over Ger,Nal: T-10: Boda Nalia + Gervasio (partner · af +0,35 · susp 0,10)
    Ger->>Kin: marry(Nalia, Gervasio, T-10)
    Kin-->>Nal: BiTemporal: estado_civil = "casado con Gervasio"

    Note over Ger,Val: T-25: Inicio de affair secreto (status = hidden · knowers = 2)
    Ger->>Val: start_extramarital_affair()
    Ger->>Ger: ToM record_other_belief(Nalia, fidelidad, "fiel")
    Note right of Nal: Nalia mantiene FALSA CREENCIA<br/>(susp=0,10 · af=+0,35 · P=+0,75)

    Note over Bru: T-40: Co-localizacion en Taberna
    Bru->>Bru: check_secret_witnessing() -> status = rumored (knowers = 3)
    Bru->>Tre: T-45: attempt_gossip_leak() -> knowers = 4
    Tre->>Nal: T-50: expose_affair() -> status = exposed (knowers = 5)

    Nal->>Nal: ToM susp 0,10->0,95 · Af +0,35->-0,75 (enemy)<br/>PAD P +0,75->-0,30, A->1,00 · MoralLedger -0,95
    Nal->>Kin: divorce(Nalia, Gervasio, "infidelidad expuesta", T-50)
    Kin-->>Nal: as_of(15)="casado" | as_of(50)="divorciado"

    Note over Ger,Gov: T-60: Gervasio propone LOWER_TAXES en Asamblea
    Ger->>Gov: propose_contextual_motion(LOWER_TAXES)
    Gov-->>Ger: Hermano Hal: +0,742 YES (lealtad familiar)
    Gov-->>Nal: Ex-conyuge Nalia: -0,428 NO (ToM + divorcio + enemy · Delta=1,170)
```

*Diagrama 4. Diagrama de secuencia (`sequenceDiagram`) de la cascada completa de secretos con Teoría de la Mente de 2.º orden, co-localización de testigos, filtración por chisme, divorcio bi-temporal y repercusión en la Asamblea.*

### 7.2 `RumorEpidemicEngine`: Mutación por Pánico PAD e Inoculación Escéptica

Complementando la difusión estructurada de hechos de `SocialKnowledgeDiffusionEngine`, [`core/epidemic_rumors.py`](../../core/epidemic_rumors.py#L23-L112) modela la dinámica epidemiológica de rumores informales al estilo de los procesos de contagio SIR [23] con deformación afectiva dependiente del estado **PAD** del emisor [24] y resistencia cognitiva del receptor:

1. **Mutación emocional por pánico ([`transmit_rumor()`](../../core/epidemic_rumors.py#L44-L112)):** si el emisor se encuentra en estado de pánico ($\text{arousal} > 0{,}65 \land \text{pleasure} < -0{,}20$), el rumor muta al transmitirse añadiendo la cláusula catastrofista `"¡Podríamos perderlo todo antes del mediodía!"` y amplificando su sesgo de peligro en `danger_bias = min(1.0, danger_bias + 0.25)`.
2. **Inoculación escéptica por desconfianza (`trust < 0,30`):** si la confianza afectiva que el receptor mantiene hacia el emisor es inferior a `0,30`, el receptor **rechaza el rumor** (`accepted = False`, `skepticism_applied = True`), interrumpiendo la cadena de contagio sin contaminar su córtex.

En nuestra traza controlada sobre el rumor inicial *"Se escucharon derrumbes extraños en la galería norte de Peña Gris."* (`danger_bias = 0,20`):
- **Salto 1 (`Valia` en pánico [$P = -0{,}45, A = 1{,}00$] $\rightarrow$ `Bruno`):** el rumor muta agregando la alarma catastrofista, `danger_bias` salta de **`0,20 → 0,45`**, y `Bruno` lo acepta (`hops = 1`, `accepted = True`).
- **Salto 2 (`Bruno` $\rightarrow$ `Marta` escéptica con `trust = 0,25 < 0,30`):** `Marta` activa el filtro escéptico (`accepted = False`, `skepticism_applied = True`), deteniendo el brote informativo.

La **Figura 8** combina la evolución cuantitativa en cinco hitos de las cuatro variables internas de `Nalia` junto con el diagrama de flujo de la epidemia de rumores e inoculación.

![Cascada de Secretos con Teoría de la Mente de 2.º Orden (Nalia–Gervasio–Valia) y Epidemia de Rumores con Filtro Escéptico](images/art05_fig08_secretos_tom_2orden_y_epidemia_rumores.svg)

*Figura 8. (Arriba) Evolución simultánea de sospecha `ToM` (`0,10 → 0,95`), afinidad (`+0,35 → −0,75`), placer PAD (`+0,75 → −0,30`) y `MoralLedger` (`0,00 → −0,95`) de `Nalia` a lo largo de los `5` hitos de la cascada secreta (`T-10` a `T-50`), manteniendo intacta la falsa creencia durante `T-25..T-45`. (Abajo) Flujo empírico de `RumorEpidemicEngine`: amplificación por pánico PAD de `Valia` (`danger_bias 0,20 → 0,45`) y corte por escepticismo en `Marta` (`trust = 0,25 < 0,30`).*

---

## 8. Salud Comunitaria y Justicia Comarcal (Fase 8A)

La Fase 8 completa la arquitectura institucional cerrando dos dimensiones materiales sin las cuales la comunidad carece de red de protección y de estado de derecho: la **atención sanitaria solidaria** y la **aplicación proporcional de la justicia**, ambas implementadas en [`core/health_justice_engine.py`](../../core/health_justice_engine.py) (`557` líneas).

### 8.1 Red Sanitaria: `6` Curanderas/Boticarias, `3` Dolencias, Drenaje Energético y Solidaridad `0,0 MP`

El motor identifica automáticamente mediante [`is_healer()`](../../core/health_justice_engine.py#L116-L119) a las **`6` curanderas y boticarias** del censo de `205` habitantes (`Elena`, `Maeve`, `Beltrán`, `Yvaine`, `Silvano`, `Clemencia`) y gestiona `3` patologías definidas en [`AILMENT_SPECS`](../../core/health_justice_engine.py#L22-L50):

| Dolencia (`ailment_type`) | Nombre Clínico | Severidad | Duración Natural | Drenaje cada `8` Ticks | Remedio | Tarifa Base | ¿Contagiosa? |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: | :---: |
| `fiebre_estacional` | Fiebre Estacional del Valle | `0,60` | `192` ticks (`2,0` días) | `−0,030` energía | Infusión de Sauce y Tomillo | `6,0 MP` | **Sí** |
| `agotamiento_temporal` | Agotamiento por Temporal | `0,45` | `120` ticks (`1,25` días) | `−0,025` energía | Caldo Reconstituyente de Raíces | `5,0 MP` | No |
| `catarro_humedo` | Catarro de Nieblas | `0,35` | `144` ticks (`1,5` días) | `−0,015` energía | Ungüento Balsámico de Enebro | `4,0 MP` | **Sí** |

*Tabla 7. Parámetros fisiológicos, económicos y epidemiológicos de las tres dolencias en [`core/health_justice_engine.py#L22-L50`](../../core/health_justice_engine.py#L22-L50).*

Al contraer una dolencia mediante [`infect_npc()`](../../core/health_justice_engine.py#L143-L195), el paciente sufre una caída inicial inmediata de energía (`−0,20`, p. ej. `0,85 → 0,65`), un hecho bi-temporal `estado_salud = "enfermo: ..."` y, mientras permanece sin tratamiento, [`tick_health_and_justice()`](../../core/health_justice_engine.py#L407-L514) drena su energía cada `8` ticks (`cur_tick % 8 == 0`) hasta un suelo fisiológico de seguridad (`0,08`) que evita muertes arbitrarias por fiebre común. Si el número de enfermos simultáneos alcanza **`≥ 3`**, el motor activa automáticamente un **atractor sanitario comunitario `attr_brote_salud`** en `NarrativeFieldManager` (verificado empíricamente: `outbreak_attractor_spawned = True`), alertando al colectivo.

Cuando una boticaria ejecuta [`treat_patient()`](../../core/health_justice_engine.py#L197-L277), aplica una **regla de justicia social económica**:

$$\text{Tarifa}(h, p, a) = \begin{cases} 0{,}0\text{ MP} \;\;(\text{cuidado solidario}) & \text{si } \text{familia}(h, p) \lor \text{silver}(p) < c_a + 1{,}0 \\ c_a \text{ MP} \;+\; \tau_{\text{tax}}\,c_a \text{ (a Tesorería)} & \text{si paciente solvente} \end{cases}$$

El tratamiento cura la dolencia al instante, inyecta `+0,35` de energía (con techo `1,00`), actualiza el hecho bi-temporal a `estado_salud = "sano"`, registra un favor en el `MoralLedger` del paciente (`+0,45` si pagó o `+0,65` si recibió atención gratuita solidaria) y fortalece el vínculo 5D en `SocialBondsEngine`. En nuestra validación emparejada sobre `fiebre_estacional` iniciada en `T-10` (`energy = 0,65`):
- **`Valia` (solvente, curada por `Elena` en `T-42`):** tras drenar `0,65 → 0,53`, rebota instantáneamente a **`0,88`**, abona **`6,0 MP`** + **`0,48 MP`** de impuesto (`8 %`) a Tesorería y retorna a `estado_salud = "sano"`.
- **`Bruno` (control no tratado):** continúa drenando `−0,03` cada `8` ticks hasta alcanzar el piso de postración **`0,08`** en `T-160`, permaneciendo incapacitado hasta la remisión natural en **`T-202`** (`192` ticks después del contagio).
- **`Tressa` (insolvente con `4,0 MP`, `catarro_humedo`):** recibe el *Ungüento Balsámico de Enebro* de `Elena` a **`0,0 MP` (`tax = 0,0 MP`)** por solidaridad comunitaria.

### 8.2 Justicia Comarcal: `18` Guardias, `3` Delitos, Recaudación a Tesorería y Detención por Insolvencia

Mediante [`is_guard()`](../../core/health_justice_engine.py#L121-L125), el sistema reconoce a los **`18` guardias y patrulleros comarcales** del censo (`Belisario`, `Roderick`, `Selene`, `Bjorn`, `Amadeo`, `Fulgencio`, `Alba`, `Faustino`, `Marina`, `Baudilio`, entre otros) encargados de investigar y sancionar las `3` tipologías delictivas de [`CRIME_SPECS`](../../core/health_justice_engine.py#L52-L73):

| Tipología Delictiva (`crime_type`) | Denominación Legal | Multa Nominal (`MP`) | Detención si Insolvente | Severidad | Caso Empírico Evaluado (`Belisario`) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `fraude_comercial` | Fraude Comercial y Moneda Falsa | `22,0` | `96` ticks (`1,0` día) | `0,80` | `Julian` (`80→58 MP`): paga **`22,0 MP`**, `0` ticks detención |
| `altercado_rivalidad` | Altercado Público por Rivalidad | `12,0` | `48` ticks (`0,5` días) | `0,55` | `Garret` (`40→28 MP`): paga **`12,0 MP`**, `0` ticks detención |
| `hurto_desesperado` | Hurto Menor por Necesidad | `10,0` | `48` ticks (`0,5` días) | `0,45` | `Hal` (`5→2 MP`, insolvente): paga **`3,0 MP`** + **`48` ticks** detención |

*Tabla 8. Código sancionador comarcal en [`core/health_justice_engine.py#L52-L73`](../../core/health_justice_engine.py#L52-L73) y trazas empíricas de los tres procesos ejecutados por el sargento `Belisario`.*

La lógica de [`investigate_and_enforce()`](../../core/health_justice_engine.py#L316-L405) protege un mínimo vital de `2,0 MP` al infractor insolvente y garantiza proporcionalidad estricta:

$$\text{MultaCobrada}(o, k) = \min\!\Big(F_k,\;\; \max\!\big(0,\; \text{silver}(o) - 2{,}0\big)\Big)$$

Si $\text{MultaCobrada}(o, k) < F_k$, se activa detención preventiva temporal durante $D_k$ ticks (`detained_until[o] = tick + D_k`, consultable mediante [`is_detained()`](../../core/health_justice_engine.py#L137-L141) para restringir movilidad). Todo el importe recaudado ingresa íntegramente en la **Tesorería Comunal** (`governance.treasury_silver += fine_collected`, subiendo de **`120,0 → 142,0 → 154,0 → 157,0 MP`**, un ingreso neto de **`+37,0 MP`** en los tres casos), eleva la sospecha `ToM` del guardia sobre el infractor a **`0,55`** e inscribe un hecho bi-temporal permanente **`antecedente_penal`** que sobrevive al reinicio en `SQLite`.

El **Diagrama 5** y la **Figura 9** sintetizan el doble bucle institucional de salud y justicia junto con sus curvas medidas.

```mermaid
flowchart LR
    subgraph SALUD ["Pilar Sanitario (6 Curanderas / Boticarias)"]
        INF["Contagio / Temporal<br/>infect_npc() · −0,20 energia"] --> DRN["Drenaje cada 8 ticks<br/>hasta suelo 0,08"]
        DRN --> BROTE{"¿Enfermos >= 3?"}
        BROTE -- "Si" --> ATT["Spawn attr_brote_salud<br/>en NarrativeField"]
        DRN --> TRT["treat_patient()"]
        TRT --> SOL{"¿Solvente y<br/>no familiar?"}
        SOL -- "Si" --> FEE["Cobra 4–6 MP + impuesto<br/>a Tesoreria Comunal"]
        SOL -- "No" --> FREE["Cuidado solidario 0,0 MP<br/>MoralLedger +0,65"]
        FEE --> CURE["Energia +0,35 · estado_salud='sano'<br/>BiTemporal + SQLite"]
        FREE --> CURE
    end

    subgraph JUSTICIA ["Pilar Judicial (18 Guardias Comarcales)"]
        REP["Denuncia / Deteccion<br/>report_crime()"] --> ENF["investigate_and_enforce()"]
        ENF --> PAY{"¿silver - 2 MP >= multa?"}
        PAY -- "Si (solvente)" --> FINE["Cobro integro 10–22 MP<br/>a Tesoreria · 0t detencion"]
        PAY -- "No (insolvente)" --> DET["Cobro parcial (min. vital 2 MP)<br/>+ Detencion 48–96 ticks"]
        FINE --> REC["ToM susp = 0,55<br/>antecedente_penal bi-temporal"]
        DET --> REC
    end
```

*Diagrama 5. Flujo dual (`flowchart LR`) de los subsistemas de Salud Comunitaria y Justicia Comarcal en [`core/health_justice_engine.py`](../../core/health_justice_engine.py), ambos retroalimentando la Tesorería Comunal de `GovernanceEngine` y el almacén bi-temporal.*

![Salud Comunitaria (Curva de Drenaje Energético vs. Curación) y Justicia Comarcal (Multas a Tesorería y Detención)](images/art05_fig09_salud_boticarias_y_justicia_guardia.svg)

*Figura 9. (Izquierda) Comparativa longitudinal de energía ante `fiebre_estacional` entre `Valia` (curada por `Elena` en `T-42`, rebote `0,53 → 0,88`) y `Bruno` (sin tratamiento, drenaje hasta `0,08` y remisión natural en `T-202`), más resumen de atención solidaria `0,0 MP` a `Tressa` y brote sanitario. (Derecha) Recaudación acumulada en Tesorería (`120,0 → 157,0 MP`, `+37,0 MP`) y régimen de detención ante los tres delitos procesados por `Belisario`.*

### 8.3 Persistencia Transaccional `SQLite` (`WAL`) y Consistencia Institucional tras Reinicio

Una sociedad emergente cuyos decretos, hijos recién nacidos, divorcios, mentorías, deudas morales o antecedentes penales desaparecen al reiniciar el proceso pierde todo valor experimental. Por ello, [`SQLiteStateStore`](../../memory/persistence.py#L34-L270) (invocado desde [`WorldServer.save_state()` / `load_state()`](../../core/world_server.py#L521-L531)) opera en modo **`PRAGMA journal_mode=WAL`** con integridad referencial (`PRAGMA foreign_keys=ON`, [`memory/persistence.py#L45-L57`](../../memory/persistence.py#L45-L57)) y vuelca **en una única transacción atómica** todos los motores societales junto con el córtex 6-modal de cada agente hidratado:

- **Claves de `world_state` (`memory/persistence.py#L209-L235`):** `governance_state` (facciones, impuestos, Tesorería, `policy_history` bi-temporal y `boycotted_entities`), `agency_toolbox_state` (préstamos activos y liquidados), `kinship_state` (árbol `PARENT_OF`, `MarriageRecord`, `PregnancyRecord`, `dynamic_npcs` y fallecidos), `social_bonds_state` (vínculos 5D y mentorías), `secrets_drama_state` (secretos, `knowers` y asuntos), `health_justice_state` (dolencias, `detained_until` e incidentes penales), `agent_institutions` (contratos y `MoralLedger`) y `city_market`.
- **Tablas relacionales de agente (`memory/persistence.py#L69-L160`, `L256-L267`):** `agents` (incluyendo los modelos mentales `ToM` de 1.º y 2.º orden `attributed_world_beliefs` y `second_order_beliefs`), `core_memory_blocks`, `cortex_memories`, `bitemporal_facts`, `entity_relations`, `procedural_skills` y `archival_documents`.

La supervivencia exacta de este estado tras cerrar y reinstanciar completamente `WorldServer` desde disco se verifica de forma obligatoria en los Benchmarks **`#16`**, **`#17`** y **`#19`** (Sección 9).

---

## 9. Verificación Empírica Integral: Scoreboard de `8/8` Benchmarks de Sociedad Emergente y ToM

Todos los mecanismos descritos en las Secciones 2–8 no son especificaciones teóricas: están blindados por **`8` benchmarks reproducibles automatizados** en [`experiments/benchmarks/society_benchmarks.py`](../../experiments/benchmarks/society_benchmarks.py) (más `#3` y `#8` de la batería cognitiva–social) y por la suite completa de **`67/67` tests `pytest`**. La **Tabla 9** y la **Figura 10** recogen el veredicto medido en vivo sobre Aethelgard v40.

| # | Identificador del Benchmark | Subsistemas Auditados | Métricas Clave Verificadas en Vivo | Veredicto |
| :-: | :--- | :--- | :--- | :-: |
| `#3` | `ToM_Dynamic_Contradiction_And_FalseBelief` | `TheoryOfMindEngine` (1.º y 2.º orden) | `TP=4, FP=0, TN=4, FN=0` · **`Precision = 1,00`**, **`Recall = 1,00`**, **`F1 = 1,00`** · *Sally–Anne* `Bruno` (`tahona_bruno` vs. `taberna_el_roble`) | **PASS** |
| `#8` | `LivingWorld_Fraud_Distrust_And_Guild_Rumor` | `SocialReputationEngine` + `SocialKnowledgeDiffusionEngine` | Víctima `Valia` bloquea en **`0` tok** · Rumor llega a `Bruno`: **`SUSPICIOUS` (`−0,467`)**, `ToM = 0,35`, recargo **`+30 %`** | **PASS** |
| `#15` | `Phase6A_Climate_Market_Bilateral_Trade_Contracts_Loans_Build` | `CityResourceMarket` + `NPCAgencyToolbox` + `MoralLedger` | Harina **`15,0 → 44,56 → 25,02 MP`** tras subsidio · `attr_escasez_climatica` · comercio con impuesto + `TRADES_WITH` · contrato cumplido · impago préstamo en `MoralLedger` · obra financiada | **PASS** |
| `#16` | `Phase6B_Emergent_Assembly_BiTemporal_Laws_Boycott_SQLite` | `GovernanceEngine` + `BiTemporalStore` + `SQLite` | `205` NPCs en `4` facciones · impuesto `8 % → 4 %` (`as_of` verificado) · `ley_vigente` + atractor · `GUILD_BOYCOTT` bloquea a `Kaelen` (no estafado) · recarga `SQLite` íntegra | **PASS** |
| `#17` | `Phase7A_Kinship_Marriage_Birth_Growth_Mentorship_SQLite` | `KinshipEngine` + `SocialBondsEngine` + `SkillLibrary` + `SQLite` | `12` relaciones en Familia Thorne · bloqueo consanguinidad `Jarek+Nalia` · boda `Nalia+Gervasio` · nacimiento dinámico **`Brisa`** (`205→206`, `cousin` de `Aurelia`, `grandchild` de `Ronald`) · crecimiento a `aprendiz` · mentoría `Bruno→Hal` · `SQLite` | **PASS** |
| `#18` | `Phase7B_Extramarital_ToM_FalseBelief_Divorce_Nepotism_Inheritance` | `SecretsAndDramaEngine` + `ToM` + `GovernanceEngine` + `KinshipEngine` | Falsa creencia antes de exposición · testigo `Bruno` · chisme + divorcio `as_of` · sesgo político **`Hal +0,742 YES`** vs. **`Nalia −0,428 NO`** · herencia **`Ronald 120 MP`** | **PASS** |
| `#19` | `Phase8A_Health_Healer_And_Justice_Guard_SQLite` | `HealthAndJusticeEngine` + `GovernanceEngine` + `SQLite` | `Valia` enferma $\rightarrow$ `Elena` cura (`sano`, `MoralLedger > 0`) · `Hal` (`5 MP`) `hurto_desesperado` $\rightarrow$ `Belisario` recauda **`3,0 MP`** a Tesorería + **`48t`** detención + `antecedente_penal` bi-temporal + `SQLite` | **PASS** |
| `#20` | `Phase8B_DecoupledCortex_v40_vs_FullHistory_Baseline` | Córtex Desacoplado v40 vs. Historial Completo `4K` (`14` días) | **v40: `12/12` (`100 %`)** con **`478,8` tok/consulta** (`p95 = 1.800 ms`) vs. **Baseline `4K`: `3/12` (`25 %`, `67` entradas truncadas)** · Baseline sin límite: **`8.238,1` tok** $\rightarrow$ **`94,2 %` ahorro de tokens** | **PASS** |

*Tabla 9. Resumen completo de los `8` benchmarks de sociedad emergente, Teoría de la Mente y escalabilidad longitudinal (`8/8 PASS = 100 %`, datos exactos en `scratch/art05_empirical_data.json`).*

![Scoreboard Integral de 8/8 Benchmarks de Sociedad Emergente y Comparativa Longitudinal v40 vs. Full-History 4K](images/art05_fig10_scoreboard_8_benchmarks_sociedad_emergente.svg)

*Figura 10. (Izquierda) Panel de verificación de los `8` benchmarks institucionales y de Teoría de la Mente (`8/8 PASS`). (Derecha) Evidencia longitudinal del Benchmark `#20` a `14` días: precisión de recuperación sobre eventos sociales/legales/familiares (`100 %` en Aethelgard v40 frente a `25 %` en ventana deslizante `4K`) y ahorro de **`94,2 %`** en tokens frente al historial completo sin truncar (`478,8` vs. `8.238,1` tokens).*

Resulta especialmente revelador el resultado del **Benchmark `#20`** ([`experiments/benchmarks/society_benchmarks.py#L551-L580`](../../experiments/benchmarks/society_benchmarks.py#L551-L580)): en una sociedad activa donde ocurren ventas, rumores, leyes, bodas, nacimientos, divorcios, curaciones y multas durante `14` días simulados, una arquitectura basada únicamente en concatenar el historial en una ventana de contexto de `4.096` tokens trunca **`67` entradas históricas** y colapsa al **`25 %` de precisión (`3/12`)**; mantener el historial íntegro sin recortar exige **`8.238,1` tokens** por turno (crecimiento lineal ilimitado). En contraste, el córtex desacoplado de Aethelgard v40 mantiene **`12/12` (`100 %`)** con apenas **`478,8` tokens promedio** (**`94,2 %`** menos contexto), confirmando en el plano societal lo que *Zep/Graphiti* [25], *Letta/MemGPT* [27], *Mem0* [28], *A-MEM* [29], *HippoRAG 2* [30] y *LongMemEval* [31] han señalado para la memoria conversacional.

---

## 10. Comparativa con el Estado del Arte y Limitaciones Honestas

### 10.1 Posicionamiento frente a Simuladores Sociales de Referencia

La **Tabla 10** sitúa la arquitectura social de Aethelgard v40 frente a siete hitos de la literatura en vida artificial, drama social interactivo y sociedades de agentes con LLM:

| Dimensión Arquitectónica | *Sugarscape* [6] | *Comme il Faut* [12] / *Talk of the Town* [13] | *Generative Agents* [4] | *Concordia* [5] | *Project Sid* [2] / *AgentSociety* [3] | **Aethelgard v40 (Este Trabajo)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Escala poblacional simulada** | Cientos (reglas) | Decenas–cientos (simb.) | `25` agentes | Decenas (GM) | `100–10.000` (nube) | **`205` base (`260` tope, CPU local)** |
| **Clima $\rightarrow$ Topología $\rightarrow$ Mercado elástico** | Espacial simple | No | No | Mediado GM | Parcial / macro | **Sí (`30` pasos, caravanas `15 %`, 5+ bienes)** |
| **Gobernanza + Tesorería + Leyes `as_of`** | No | No | Elección informal | Reglas GM | Impuestos/leyes LLM | **Sí (`4` facciones, `6` mociones, `as_of` SQLite)** |
| **Reputación 5 niveles + Difusión + Crédito** | No | Redes de creencia | Difusión texto | Mediado GM | Emergente texto | **Sí (`<0,05 ms`, factor `0,40`, `0 %` vs `10 %`)** |
| **Genealogía 3G + Anti-consanguinidad + Herencia** | Reproducción básica | **Sí** (muy fuerte) | No | No | No / demografía macro | **Sí (`12` rel., `8` códigos bloqueo, `lab/realistic`)** |
| **Secretos con ToM 2.º orden (*Sally–Anne*)** | No | Creencias de 1.º orden | No explícito | No explícito | No explícito | **Sí (`SecretsAndDrama` + `ToM` + divorcio + voto)** |
| **Salud solidaria + Justicia con recaudación** | Metabolismo | No | No | Mediado GM | Policial/macro | **Sí (`6` curanderas `0 MP` solid., `18` guardias)** |
| **Coste LLM por tick de simulación social** | `0` | `0` | Alto (*LLM/step*) | Alto (*GM/step*) | Muy alto (API nube) | **`0` tok/tick** (LLM reservado a narrativa/diálogo) |

*Tabla 10. Comparativa estructural entre Aethelgard v40 y siete arquitecturas de referencia en ciencias sociales computacionales y simulación de NPCs con LLM.*

### 10.2 Limitaciones Honestas y Deuda Técnica Identificada

Una evaluación científica rigurosa exige documentar explícitamente los límites actuales detectados durante nuestra auditoría del código fuente de las Fases 6–8:

1. **Supermayoría estructural de `gremio_artesanos` (`72,2 %`) en votaciones censales plenas:** sobre el censo completo de `205` NPCs, `148` pertenecen al gremio artesanal frente a `27` de la Cámara Mercantil, `18` de la Guardia y `12` del Círculo Erudito. Si una asamblea convocara al `100 %` de la comarca en lugar de un **quórum representativo focal o parlamentario**, los artesanos dominarían sistemáticamente votaciones fiscales como `LOWER_TAXES` o `SOLIDARITY_PRICE_CAP`. Una evolución natural consiste en incorporar representación ponderada por distritos/gremios o un Senado Comarcal bicameral.
2. **Herencia limitada a liquidez en monedas de plata (`estate_silver`):** [`_process_natural_passing()`](../../core/kinship_engine.py#L797-L863) reparte equitativamente el saldo en plata entre cónyuge e hijos, pero todavía no transfiere la titularidad legal de locales comerciales, talleres ni inventarios de bienes físicos ni contempla testamentos desiguales entre herederos. Además, cuando un habitante sin herederos fallece (como `Yvaine`, `96,0 MP` y `heirs = []` en la simulación demográfica de `3` años), ese caudal aún no revierte automáticamente a la Tesorería Comunal como herencia vacante (*bona vacantia*).
3. **Dos motores de difusión parcialmente paralelos:** actualmente coexisten [`SocialKnowledgeDiffusionEngine`](../../memory/social_diffusion.py) (que propaga hechos bi-temporales, habilidades y alertas comerciales con procedencia `0,40`) y [`RumorEpidemicEngine`](../../core/epidemic_rumors.py) (que modela la exageración emocional PAD y el rechazo escéptico en rumores libres). Unificarlos bajo un único grafo epidémico con firma de procedencia y atenuación por salto enriquecería aún más el comportamiento colectivo.
4. **Cadencia del pulso autónomo de salud y justicia sobre agentes hidratados:** [`tick_health_and_justice()`](../../core/health_justice_engine.py#L407-L514) ejecuta inspecciones periódicas cada `48` ticks sobre el subconjunto de agentes hidratados (`active_agents`) y sus localizaciones; extender la propagación epidemiológica ligera (`SIR`) a los NPCs en Tier 2/Tier 3 de `CogLOD` permitirá simular olas estacionales comarcales completas manteniendo el presupuesto de `7,51 ms/tick`.
5. **Validación de decisiones políticas puramente simbólica frente a debate lingüístico multiagente:** el voto en `GovernanceEngine` es `100 %` auditable, rápido y libre de alucinaciones, pero no incluye todavía una ronda previa de persuasión retórica vía LLM en Tier 1 donde los líderes de facción negocien enmiendas antes de pulsar el botón de voto.

---

## 11. Conclusiones y Hoja de Ruta hacia el Artículo 06

Este quinto artículo ha demostrado que es posible construir una **sociedad emergente multicapa, persistente y auditable sobre `205` habitantes en hardware local** sin sacrificar ni rigor institucional ni velocidad de ejecución. Al acoplar causalmente:
- **Clima, `30` pasos topográficos y `CityResourceMarket`** (con quiebras de stock reales, elasticidad hasta `3,50×` y alivio cuantificado de `−29,7 %` en pico inflacionario mediante subsidio y tope `2,0×`),
- **Gobernanza de `4` facciones y `6` mociones** con Tesorería efectiva, embargos gremiales vinculantes e historial bi-temporal `as_of`,
- **Reputación de `5` niveles en `<0,05 ms`**, difusión gremial con atenuación epistémica `0,40` y crédito diferenciado por parentesco (`0 %` vs. `+10 %`),
- **Genealogía inferencial 3G**, cortafuegos anti-consanguinidad de `8` códigos, demografía viva (`lab`/`realistic`), red afectiva 5D (`78 → 603` vínculos en `10` días), nepotismo electoral y mentoría *Voyager* (`65 %` vs. `45 %`),
- **Secretos con Teoría de la Mente de 2.º orden (*Sally–Anne*)**, divorcio bi-temporal, epidemia emocional de rumores con inoculación escéptica,
- **Salud comunitaria solidaria (`6` boticarias)** y **Justicia comarcal recaudatoria (`18` guardias)**,

Aethelgard v40 consigue **`8/8` (`100 %`) en todos los benchmarks societales y de ToM**, **`67/67` en la suite `pytest`** y **`100 %` de precisión longitudinal a `14` días con un `94,2 %` de ahorro en tokens** respecto al historial completo. Todo el estado social sobrevive íntegro a reinicios en `SQLite` y alimenta directamente la memoria que cada NPC recuerda al hablar con el jugador.

En el **[Artículo 06 (Cierre de la Serie)](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)** —*Evaluación Experimental Integral a 91 Días, Batería de 20 Benchmarks Científicos, Simulaciones Pareadas a 90 Días con LLM Local (`Gemma 4 E2B` + `LFM3 1.7B`), Perfilado CPU/RAM/SQLite y Reproducibilidad*— integramos la batería completa de los **`20` benchmarks**, los resultados pareados LLM frente a heurístico sobre `90` días simulados (`8.640` ticks), el análisis del observatorio web y el mapa abierto de líneas futuras de investigación, complementados además por el caso de estudio micro-sociológico de [El Salón de las Rosas (`6/6`)](salon_de_las_rosas/README.md).

---

## 12. Referencias Bibliográficas

[1] Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press.

[2] Altera.AL, Yang, R., et al. (2024). *Project Sid: Many-agent simulations toward AI civilization*. arXiv:2411.00114.

[3] Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025). *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691.

[4] Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023. arXiv:2304.03442.

[5] Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., Cunningham, W. A., Osindero, S., Karmon, D., & Leibo, J. Z. (2023). *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space using Concordia*. Google DeepMind. arXiv:2312.03664.

[6] Epstein, J. M., & Axtell, R. (1996). *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press.

[7] Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.

[8] Downs, A. (1957). *An Economic Theory of Democracy*. Harper & Row.

[9] Schelling, T. C. (1978). *Micromotives and Macrobehavior*. W. W. Norton & Company.

[10] Premack, D., & Woodruff, G. (1978). *Does the chimpanzee have a theory of mind?* Behavioral and Brain Sciences, 1(4), 515–526.

[11] Wimmer, H., & Perner, J. (1983). *Beliefs about beliefs: Representation and constraining function of wrong beliefs in young children's understanding of deception*. Cognition, 13(1), 103–128.

[12] McCoy, J., Treanor, M., Samuel, B., Reed, A. A., Mateas, M., & Wardrip-Fruin, N. (2014). *Social Story Worlds with Comme il Faut*. IEEE Transactions on Computational Intelligence and AI in Games, 6(2), 97–112.

[13] Ryan, J., Mateas, M., & Wardrip-Fruin, N. (2016). *Characters Who Speak Their Minds: Dialogue Generation in Talk of the Town*. Proceedings of AAAI AIIDE 2016.

[14] Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.

[15] Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024). *ExpeL: LLM Agents Are Experiential Learners*. Proceedings of AAAI 2024. arXiv:2308.10144.

[16] Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. Advances in NeurIPS 2023. arXiv:2303.11366.

[17] Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023). *Humanoid Agents: Platform for Simulating Human-like Generative Agents*. Proceedings of EMNLP 2023. arXiv:2310.05418.

[18] Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2024). *Cognitive Architectures for Language Agents (CoALA)*. Transactions on Machine Learning Research (TMLR). arXiv:2309.02427.

[19] Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023). *Lyfe Agents: Generative agents for low-cost real-time social interactions*. arXiv:2310.02172.

[20] Molino, A., et al. (2026). *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine*. arXiv:2611.11064. https://arxiv.org/abs/2611.11064

[21] Granovetter, M. S. (1973). *The Strength of Weak Ties*. American Journal of Sociology, 78(6), 1360–1380.

[22] Dunbar, R. I. M. (1998). *The social brain hypothesis*. Evolutionary Anthropology, 6(5), 178–190.

[23] Kermack, W. O., & McKendrick, A. G. (1927). *A contribution to the mathematical theory of epidemics*. Proceedings of the Royal Society of London A, 115(772), 700–721.

[24] Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. MIT Press.

[25] Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory (Graphiti)*. arXiv:2501.13956.

[26] Bhardwaj, A., et al. (2026). *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane*. arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1

[27] Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems (Letta)*. arXiv:2310.08560.

[28] Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. arXiv:2504.19413.

[29] Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. arXiv:2502.12110.

[30] Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)*. arXiv:2502.14802.

[31] Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*. Proceedings of ICLR 2025. arXiv:2410.10813.

[32] Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024). *Generative Agent Simulations of 1,000 People*. arXiv:2411.10109.

[33] Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024). *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo)*. Proceedings of ACL 2024. arXiv:2402.17753.

[34] Mian, M., et al. (2026). *LLM-Based NPCs in Video Games: A Systematic Mapping Study*. arXiv:2611.05427. https://arxiv.org/abs/2611.05427

[35] Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). *Large Language Models and Games: A Survey and Roadmap*. IEEE Transactions on Games. arXiv:2402.18659.

[36] Vectorize / Hindsight (2026). *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers*. https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models

---

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Índice de la Serie](README.md) · ◀️ [Artículo 04: Autonomía D2A, Utility GOAP + HTN, ExpeL, Dreaming y CogLOD](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · ▶️ [Artículo 06: Evaluación 91 Días, 20 Benchmarks, Perfilado y Reproducibilidad](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)
