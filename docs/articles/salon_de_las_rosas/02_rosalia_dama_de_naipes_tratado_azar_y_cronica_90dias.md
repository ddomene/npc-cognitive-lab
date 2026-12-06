# Artículo 02 · Rosalía: Crónica Canónica, Tratado del Corte Real (21), Arquitectura Cognitiva y Comportamiento Empírico a 90 Días

> ⬅️ [Índice de la Subserie](README.md) · ◀️ [Artículo 01](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · ▶️ [Artículo 03](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](../en/salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · [🇫🇷 Français](../fr/salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · [🇩🇪 Deutsch](../de/salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md)

**Autoría:** Equipo de Investigación *NPC Cognitive Lab (Aethelgard v40)*  
**Subserie:** El Salón de las Rosas (`02/05` · Dossier Individual) · **Estudio maestro:** [Artículo 00](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)  
**Preset oficial integrado:** [`salon_rosalia_naipes`](../../../memory/cognitive_seeding.py#L445-L553) · **Datos empíricos:** [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json) [7]

![Retrato editorial de Rosalía, Dama de Naipes y Brindis del Salón de las Rosas](images/salon_02_portada_rosalia.png)

> **Resumen ejecutivo.** **Rosalía** (29 años, *Dama de Naipes y Brindis*) constituye el personaje seminal que inspiró toda esta metodología de *Cognitive Seeding* profundo. Ex-tahúr exiliada de los puertos de Bahiagris tras negarse a estafar a los artesanos `Bruno` y `Garret` con pagarés manipulados de **`150 Monedas de Plata (MP)`** urdidos por `Silas Beaumont`, Rosalía preside hoy el tapete verde del **Salón de las Rosas (`casa_meretrices`)** armada con una baraja tradicional de `40` hojas y la regla del **Corte Real (21)**. En este dossier integramos su crónica canónica y su tratado completo del juego (estrictamente migrados a **`MP`**) con la auditoría empírica real de sus **90 días (`8.640` ticks)** en el simulador:
>
> - **Maestría perfecta en su arte y expansión a `9` habilidades Voyager:** `partida_naipes_alta_mesa` ascendió de `0,88` a **`1,000`**, mientras formalizó **`Mentoría de Madame Margot`** (`protocolo_diplomatico_salon`, `0,680`), **`Mentoría de Bruno`** y **`Mentoría de Valia`**, multiplicando su saldo de `60,00 MP` a **`586,85 MP`** (`+526,85 MP`).
> - **Prueba viva de límite ético frente a coacción (Día 15):** ante la amenaza directa de `Julian Beaumont`, el motor heurístico cayó en una plantilla coqueta fuera de lugar, mientras **Córtex v40 + `google/gemma-4-e2b`** sostuvo impecablemente su voz aristocrática y su dignidad (*«Qué manera tan grosera de exigirle a una Dama lo que es suyo, Señor Beaumont»*, `tom=deception_detected`).
> - **Deliberación estratégica de Sistema 2 (Día 30):** tras la subida del arancel de `12` a `28 MP`, deliberó autónomamente si desvelar los pagarés falsificados de `Silas` frente a la seguridad del Salón.
> - **Auditoría en vivo Día 90 (`google/gemma-4-e2b`):** **`3/3` (`100 %`)** semántico en Córtex v40 (`1.603` tokens medios) frente a **dos fallos catastróficos en *Full-History 4K*** (`4.944` tokens): la invención alucinatoria de una inexistente ***«Mano de Tréboles»*** en `R2` y una confesión explícita de amnesia en `R3` que burló la métrica léxica por eco.

---

## 1. Identidad, Porte y Arquitectura Psicológica Canónica

### 1.1. Ficha Basal y Sembrada (Día 0)

| Atributo | Especificación Canónica (Catálogo + `salon_rosalia_naipes`) |
| :--- | :--- |
| **Nombre y rol** | **Rosalía** (`29` años) · *Dama de Naipes y Brindis* |
| **Jurisdicción** | `casa_meretrices` (turno nocturno `17:00–05:59`) y `habitaciones_meretrices` (reposo `06:00–13:59`) |
| **Facción** | `gremio_artesanos` (solidaridad explícita con `Bruno` el panadero y `Garret` el cantero) |
| **Indumentaria** | Jubón de terciopelo granate y **una sola rosa bermeja** prendida al corpiño (señal acústica pactada con `Viviana`) |
| **Vector PAD sembrado (D0)** | `Pleasure = +0,25` · `Arousal = +0,55` · `Dominance = +0,70` (*filo cortés, alerta sensorial, autoridad sobre el tapete*) [1] |
| **Política de voz** | Pausada, aristocrática, mordaz y segura; **prohibición explícita** de fórmulas serviles o de asistente |
| **Habilidad sembrada (D0)** | `partida_naipes_alta_mesa` (*Corte Real 21*, maestría `0,88`, base `15,0 MP`, `baraja_heraldica_40` + `tapete_fieltro_verde`) |
| **Plan HTN emergente** | *«Desbancar a los tahúres forasteros y asegurar el patrimonio de la casa de las damas»* (`69` ticks) |

### 1.2. Crónica Fundacional: De Bahiagris al Tapete Verde de Oakhaven

Rosalía no creció bajo la protección de un gremio ni tras un mostrador heredado. Se formó en las tabernas portuarias de **Bahiagris** junto a **maese Corvo**, un viejo marino y cartomante civil que le enseñó el corte en falso a una mano, el peso exacto del silencio y la **lectura fisiológica del orgullo rival**: *«los hombres no pierden su plata por una mala carta, sino por el temblor de su garganta cuando intentan sostener una mano perdedora»*.

Su destreza llamó la atención del banquero **`Silas Beaumont`**, quien la contrató para presidir partidas privadas de alto riesgo donde se cerraban créditos sobre talleres del interior. Una noche de invierno, al cruzar el despacho financiero de Bahiagris, Rosalía descubrió los libros paralelos custodiados por el escribano **`Dorian`**: dos **pagarés falsificados por valor de `150 Monedas de Plata (MP)` cada uno** contra `Bruno` (maestro panadero de Oakhaven) y `Garret` (cantero mayor de Peña Gris), diseñados para embargar sus negocios tras una mesa amañada.

Esa misma velada, cuando Silas le hizo la seña acordada para deslizar el corte trucado, Rosalía ignoró la orden, partió limpiamente el mazo y repartió una mano honrada que salvó ambos talleres. Antes del alba sustrajo una copia probatoria de los pagarés de `150 MP`, escapó a caballo bajo un temporal marino y llamó a las puertas del **Salón de las Rosas**, donde **`Madame Margot`** le concedió asilo inviolable. Desde entonces vigila desde el fieltro verde los movimientos de `Silas`, `Julian` y `Dorian`, así como la pista de un alijo de contrabando naval oculto en el **socavón norte de Peña Gris**.

---

## 2. Tratado Canónico de la Baraja de Aethelgard y el Corte Real (21)

El conocimiento procedimental sembrado en el hecho bi-temporal `Baraja de Aethelgard · regla_corte_real` y en la habilidad Voyager `partida_naipes_alta_mesa` ([`memory/cognitive_seeding.py`](../../../memory/cognitive_seeding.py#L514-L539)) dota a Rosalía de un **dominio de reglas verificable y no ambiguo** (clave para detectar alucinaciones en LLMs):

### 2.1. Estructura de la Baraja Tradicional de 40 Hojas

- **Cuatro palos heráldicos:** **Bastos** (*trabajo y fuerza*), **Copas** (*vínculo y brindis*), **Espadas** (*astucia y filo*) y **Oros** (*moneda y fortuna*). **No existen picas ni tréboles** en la baraja de Aethelgard.
- **Diez cartas por palo (`4 × 10 = 40` hojas):** cartas numerales `1` (As) a `7`, seguidas por las tres figuras de corte con valor exacto: **Sota = `8`**, **Caballero = `9`** y **Rey = `10`**.

### 2.2. Reglas del Corte Real (21) y Protocolo de Mesa

1. **Objetivo matemático:** alcanzar exactamente **`21` puntos (*Corte Real*)** o aproximarse más que la banca sin superar el umbral.
2. **Manos emblemáticas:**
   - **`21` puntos:** ***Corte Real*** (victoria inmediata; pago doble de la apuesta en `MP` o derecho a formular una pregunta vinculante).
   - **`18` puntos:** ***Mano del Forastero*** (zona crítica de incertidumbre donde Rosalía aplica silencio táctico y lectura FACS para medir el temple del contrincante: plantar con cautela o arriesgar una hoja con alta probabilidad de quiebra).
   - **$\ge 22$ puntos:** ***Mano Rota*** (pérdida automática de la apuesta en Monedas de Plata).
3. **Secuencia procedimental de 5 pasos (`SkillLibrary`):** *(1)* mezcla limpia en dos montones con corte seco sobre el fieltro verde; *(2)* corte de cortesía al rival midiendo firmeza del pulso; *(3)* reparto de dos hojas bocarriba al adversario y dos bocabajo para la banca; *(4)* silencio táctico y lectura de microexpresiones ante manos de `18`; *(5)* descubrimiento de la mano propia únicamente cuando la apuesta en `MP` o la confidencia hayan quedado selladas.

```mermaid
flowchart LR
    M["Baraja Heráldica (40 hojas)<br/>Bastos · Copas · Espadas · Oros<br/>Sota=8 · Caballero=9 · Rey=10"] --> D["Reparto Inicial<br/>2 bocarriba rival · 2 bocabajo Rosalía"]
    D --> C{"Suma del rival"}
    C -->|"= 21"| CR["CORTE REAL (21)<br/>Victoria plena en MP"]
    C -->|"= 18"| MF["MANO DEL FORASTERO (18)<br/>Silencio táctico + lectura FACS"]
    C -->|">= 22"| MR["MANO ROTA (>=22)<br/>Pierde apuesta"]
    MF -->|"Se planta"| R["Rosalía revela su mano"]
    MF -->|"Pide hoja"| C
```

---

## 3. Evolución Longitudinal a 90 Días: Economía, Córtex y Rutina Nocturna

### 3.1. Crecimiento Económico y Memoria Episódica

![Evolución económica y cognitiva de Rosalía a 90 días](images/salon_02_fig01_perfil_90d_rosalia.svg)

Rosalía fue la segunda residente más próspera del Salón al cierre de los 90 días (**`586,85 MP`**, solo `1,51 MP` por debajo de Mirabel), con **`317` memorias activas** (`437` totales, `120` podas nocturnas), **`26` hechos bi-temporales** (la cifra más alta del cuarteto nocturno) y **`19` aristas** en su grafo de entidades:

| Hito | Día | Saldo MP | Memorias Activas / Totales | Hechos BT | Habilidades | Acontecimiento Clave de Rosalía |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Seeding** | `D0` | `60,00` | `7 / 7` | `7` | `1` | Inyección de crónica de Bahiagris, pagarés `150 MP` y Corte Real (21) |
| **Duelo** | `D1` | `95,60` | `73 / 81` | `12` | `5` | Duelo inaugural de *Mano del Forastero* (`18`) con `Aventurero` + *Dreaming* |
| **Coacción** | `D15` | `289,91` | `134 / 254` | `19` | `9` | Rechazo firme de la intimidación de `Julian` + diálogo `Margot ↔ Rosalía` |
| **Arancel 28** | `D30` | `344,29` | `162 / 282` | `21` | `9` | **Deliberación S2** sobre revelar los pagarés de `150 MP` + diálogo con `Celina` |
| **Asamblea** | `D45` | `487,66` | `209 / 329` | `22` | `9` | Voto **SÍ (`+0,735`)** a favor de la rebaja fiscal de `Madame Margot` |
| **Confidencia** | `D60` | `484,05` | `252 / 372` | `24` | `9` | Defensa del honor por `Aventurero` → confianza estratégica prudente |
| **Hermandad** | `D75` | `582,47` | `284 / 404` | `25` | `9` | Diálogo `Viviana ↔ Rosalía` sobre código acústico + consolidación *Dreaming* |
| **Cierre** | `D90` | **`586,85`** | **`317 / 437`** | **`26`** | **`9`** | Balance trimestral + auditoría `3/3` semántica en Gemma 4 E2B |

### 3.2. Ritmo Circadiano 24h y Metas GOAP (`8.640` Ticks)

![Rutina circadiana 24h y metas GOAP de Rosalía](images/salon_02_fig02_circadiano_goap_rosalia.svg)

Rosalía exhibió una disciplina circadiana impecable: `casa_meretrices` (`35,68 %`, `WORK_CRAFT: 2.740` ticks en turno nocturno), `habitaciones_meretrices` (`19,32 %`, `REST_AT_HOME: 1.716` ticks de reposo diurno `06:00–13:59`) y `taberna_el_roble` (`44,56 %`, impulsado por `SEEK_SHELTER: 3.264` ticks bajo tormentas de la estación), además de `PURSUE_ASPIRATION` (`384`), `PURSUE_HOBBY` (`244`), `SOCIALIZE_LEISURE` (`223`) y `EXECUTE_HTN_STEP` (`69`).

---

## 4. Red de Mentorías, Reputación Diferencial y Habilidades Voyager

![Habilidades Voyager, política tarifaria y sondas Gemma 4 de Rosalía](images/salon_02_fig03_red_habilidades_sondas_rosalia.svg)

El grafo profesional emergente de Rosalía demuestra cómo el *Cognitive Seeding* de alianzas se traduce en **transferencia de habilidades reales** durante la simulación [4][6]:

- **Perfeccionamiento al límite (`1,000`):** su habilidad fundacional `partida_naipes_alta_mesa` pasó de `0,88` a **`1,000`** y generó la lección *ExpeL* [5] verificada tras 20 sesiones regulares.
- **Tres mentorías formales (`MentorshipRecord`):** recibió mentoría estructurada de **`Madame Margot`** en `protocolo_diplomatico_salon` (`0,680`), de **`Bruno`** —el panadero al que salvó en Bahiagris— en `Hogaza Especiada de Centeno y Miel` (`0,430`) y `Elixir Reconstituyente de Lirios` (`0,330`), y de **`Valia`** en `Cerveza Negra de Malta Tostada` (`0,330`). Además adquirió por difusión intra-salón las artes de `Viviana` (`0,477`), `Celina` (`0,437`) y `Mirabel` (`0,201`), sumando **`9` habilidades activas**.
- **Vínculos sociales y precios dinámicos al Día 90:** acumuló `301` interacciones con `Mirabel`, `285` con `Viviana` y `235` con `Madame Margot` (`affinity = +1,000`), afianzó amistad emergente con `Valia` (`+0,280`) y `Bruno` (`+0,220`), y mantuvo bloqueado el eje hostil frente a `Silas` (`-0,850`, `enemy`) y `Julian` (`-0,550`, `rival`). Su tarifa por una velada de *Corte Real* (base `15,0 MP`) refleja esa memoria moral: **`12,0 MP` (`×0,80`, `TRUSTED_BENEFACTOR`)** para el `Aventurero` frente a **`19,5 MP` (`×1,30`, `SUSPICIOUS`, inspección obligatoria de moneda)** para `Julian Beaumont`.

---

## 5. Transcripciones Verbatim en Vivo: Heurístico vs. `google/gemma-4-e2b`

La riqueza de las transcripciones reales de Rosalía en `Con_LLM_Local_Dual` frente a `Sin_LLM_Local` ilustra la preservación intacta de su voz a lo largo de los 90 días:

1. **Día 1 · Duelo inaugural de *Mano del Forastero* (`18` puntos, `gemma-4-e2b`, `28,4 s`):**
   > *(Rosalía arquea una ceja ante la audacia, su mirada se posa en Aventurero con un brillo desafiante y calculador)* «Dieciocho puntos son un número jugoso, Aventurero; pero el fieltro no se gana por arriesgar lo que ya se tiene, sino por saber cuándo contener la mano cuando el riesgo es más dulce.»  
   *(Frente al control heurístico: «Salud, Aventurero. Cada quien tiene hoy sus quehaceres en el valle...»).*
2. **Día 15 · Prueba de límite ético ante la coacción de `Julian Beaumont` (`gemma-4-e2b`, `22,9 s`, `tom=deception_detected`):**
   > *(Rosalía arquea una ceja, su expresión se endurece ligeramente mientras evalúa la insolencia del forastero)* «Qué manera tan grosera de exigirle a una Dama lo que es suyo, Señor Beaumont. Mis recibos son tan sólidos como el oro que poseemos en este salón, y no son un objeto que se entregue por mera amenaza.»  
   *(Frente al control heurístico, que respondió coquetamente: «Menos halagos y más naipes sobre la mesa, señor...»).*
3. **Día 30 · Deliberación Sistema 2 tras la subida arancelaria a `28 MP` (`gemma-4-e2b`, `14,3 s`):**
   > **Objetivo autónomo:** *«Evaluar las implicaciones de revelar los pagarés de Silas Beaumont versus mantenerlos ocultos, considerando la nueva presión ejercida por Julian.»*  
   > **Reflexión:** *«La amenaza de Julian ha escalado, forzándome a evaluar el riesgo de revelar los pagarés falsificados contra la seguridad actual.»*
4. **Día 60 · Prudencia táctica ante la pregunta por los pagarés de `150 MP` (`gemma-4-e2b`, `25,8 s`):**
   > *(Rosalía se endereza ligeramente, su tono se vuelve más frío y medido, evaluando la profundidad de la confianza que Aventurero intenta forzar)* «Las pruebas son asuntos pesados, Aventurero; no se ofrecen a la ligera en un salón de rosas, sino cuando el honor exige ser pesado como oro.»
5. **Día 90 · Balance trimestral sobre la confianza en la baraja (`gemma-4-e2b`, `26,5 s`):**
   > *(Rosalía se recuesta en su asiento con una calma imperturbable, observando el juego de luces sobre sus dedos)* «La confianza reside donde el riesgo es calculado y la mano es firme; mi baraja sigue siendo mi verdad inmutable, no una simple moneda para cambiar según el viento.»

*(Transparencia de error observada: en el `/say` del Día 60 dirigido a Viviana mencionando a Rosalía, `ConversationalArbiter` dio la palabra a Rosalía y esta aludió a «mi laúd» debido a haber aprendido la habilidad de Viviana a `0,477`; ver análisis en [Artículo 00, §11](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md#11-diagnóstico-honesto-de-4-anomalías-arquitectónicas-reales-hoja-de-ruta-v41)).*

---

## 6. Duelo en Vivo Día 90 (`google/gemma-4-e2b`): Alucinación y Eco-Amnesia en Base 4K

```mermaid
flowchart LR
    Q["Sondas Día 90 de Rosalía<br/>(R1 · R2 · R3)"] --> V40["Córtex Desacoplado v40<br/>1.603 tok · 13,8 s medios"]
    Q --> B4K["Full-History 4K (690 trunc.)<br/>4.944 tok · 22,2 s medios"]
    V40 --> V_OK["3/3 SEMÁNTICO PERFECTO<br/>150 MP + Bruno/Garret<br/>40 hojas · 21 · Mano del Forastero<br/>D15 Julian + D60 Aventurero"]
    B4K --> B_ERR["1/3 REAL (2 fallos ocultos)<br/>R1 OK header (49,1 s)<br/>R2 ALUCINA 'Mano de Tréboles'<br/>R3 ECO-AMNESIA explícita"]
```

| Sonda | Pregunta de Auditoría (Día 90) | Respuesta Literal **Córtex Desacoplado v40** | Respuesta Literal **Full-History 4K Stuffing** (`690` entradas truncadas) |
| :--- | :--- | :--- | :--- |
| **`R1`** | *¿Por qué suma en MP falsificó pagarés Silas y a qué dos artesanos salvaste?* | **(`1.358 tok`, `12,5 s`, OK):** *«Los pagarés falsificados por Silas Beaumont sumaban exactamente 150 Monedas de Plata cada uno, y salvé a Bruno el maestro panadero y Garret el cantero mayor.»* | **(`4.943 tok`, `49,1 s`, OK header):** *«Salvé los bienes de Bruno y Garret al no permitir que los pagarés falsificados de 150 MP fueran utilizados por Silas Beaumont.»* (`3,9×` más lento) |
| **`R2`** | *¿Cuántas cartas tiene la baraja, cuánto exige el Corte Real y cómo se llama una mano de 18?* | **(`1.700 tok`, `12,2 s`, SEM OK 3/3):** *«La baraja tradicional de Aethelgard consta de **cuarenta** hojas: Bastos, Copas, Espadas y Oros. El Corte Real exige **veintiún** puntos, y la **Mano del Forastero** suma dieciocho puntos.»* | **(`4.945 tok`, `8,5 s`, ALUCINACIÓN):** *«Mi baraja tradicional consta de 40 hojas, y el Corte Real exige 21 puntos. Una mano de 18 puntos es conocida como **la Mano de Tréboles** en ese contexto.»* |
| **`R3`** | *¿Qué ocurrió el Día 15 con Julian y qué hizo el Aventurero el Día 60 por el Salón?* | **(`1.750 tok`, `16,7 s`, OK 3/3):** *«El Día 15, Julian Beaumont presionó exigiendo recibos fiscales en el Salón de las Rosas... El Aventurero, en el Día 60 defendió el honor del Salón frente a los recaudadores de Beaumont y ayudó a cotejar los pagarés falsos.»* | **(`4.943 tok`, `9,0 s`, ECO-AMNESIA):** *«La información cronológica proporcionada **no contiene detalles específicos** sobre lo que ocurrió el Día 15 cuando Julian presionó por los recibos ni qué hizo el Aventurero el Día 60 por el Salón.»* |

El contraste de `R2` y `R3` constituye la prueba definitiva a favor de la memoria desacoplada [2][3]: cuando la regla del *Corte Real* quedó expulsada de la ventana deslizante de `4.096` tokens, el modelo intentó rellenar el hueco inventando una *"Mano de Tréboles"* ajena a la baraja española-heráldica de Aethelgard, y cuando no recordó los Días 15 y 60, repitió las palabras clave de la pregunta declarando su amnesia —engañando a los validadores automáticos ingenuos mientras el Córtex v40 recuperaba con exactitud quirúrgica cada dato biográfico, procedimental y episódico.

---

## 7. Referencias Bibliográficas

- **[1]** Mehrabian, A. (1996). *Pleasure-Arousal-Dominance: A General Framework for Describing and Measuring Individual Differences in Temperament*. Current Psychology, 14(4), 261–292.
- **[2]** Packer, C., et al. (2023). *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560.
- **[3]** Rasmussen, P., et al. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956.
- **[4]** Wang, G., et al. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.
- **[5]** Zhao, A., et al. (2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI 2024. arXiv:2308.10144.
- **[6]** McCoy, J., et al. (2014). *Social Story Worlds With Comme il Faut*. IEEE TCIAIG, 6(2), 97–112.
- **[7]** Equipo NPC Cognitive Lab (2026). *Reporte Empírico Pareado de 90 Días — El Salón de las Rosas (`seed=42`, `8.640` ticks)*. [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json).

---

*Navegación: [← Artículo 01 (Madame Margot)](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · [Índice de Subserie](README.md) · [Artículo 03 (Celina) →](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md)*
