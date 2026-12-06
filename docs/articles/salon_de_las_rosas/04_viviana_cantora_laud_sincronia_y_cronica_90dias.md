# Artículo 04 · Viviana: Crónica de la Cantora del Laúd, Sincronía Acústica y Comportamiento Empírico a 90 Días

> ⬅️ [Índice de la Subserie](README.md) · ◀️ [Artículo 03](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) · ▶️ [Artículo 05](05_mirabel_danza_confidencias_y_cronica_90dias.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](../en/salon_de_las_rosas/04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) · [🇫🇷 Français](../fr/salon_de_las_rosas/04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) · [🇩🇪 Deutsch](../de/salon_de_las_rosas/04_viviana_cantora_laud_sincronia_y_cronica_90dias.md)

**Autoría:** Equipo de Investigación *NPC Cognitive Lab (Aethelgard v40)*  
**Subserie:** El Salón de las Rosas (`04/05` · Dossier Individual) · **Estudio maestro:** [Artículo 00](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)  
**Preset oficial integrado:** [`salon_viviana_laud`](../../../memory/cognitive_seeding.py#L655-L753) · **Datos empíricos:** [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json) [7]

![Retrato editorial de Viviana, Cantora y Dama del Laúd del Salón de las Rosas](images/salon_04_portada_viviana.png)

> **Resumen ejecutivo.** A sus 24 años, **Viviana** (*Cantora y Dama del Laúd*) es la arquitecta sonora del **Salón de las Rosas (`casa_meretrices`)**. Su instrumento de siete cuerdas no cumple un papel meramente decorativo: constituye una capa de **seguridad operativa acústica** pactada con `Rosalía` (el *arpegio en modo menor* ante el roce de la rosa bermeja) y un canal de sátira popular (*Copla de la Balanza Torcida*) que viaja hacia `Taberna El Roble` junto a la trovadora `Lyra`. Al seguirla durante **90 días (`8.640` ticks)** documentamos:
>
> - **Mayor tasa de permanencia nocturna en el Salón (`36,04 %`):** la más alta de las cinco residentes, multiplicando su liquidez en `15,2×` desde `38,00 MP` hasta **`577,93 MP`** (`+539,93 MP`), con **`316/436`** memorias activas y **`309` interacciones** con `Mirabel` (el vínculo más frecuentado de toda la casa).
> - **Difusión social verificada en tiempo real (Día 75, `T-7205`):** fue la protagonista del evento formal de `SocialKnowledgeDiffusionEngine`, transmitiendo en `casa_meretrices` a `Madame Margot` (`affinity = 0,90`) el hecho bi-temporal de la *Copla de la Balanza Torcida* contra los recargos de `Julian Beaumont`.
> - **Contraste más extremo de todo el estudio en la auditoría Día 90 (`google/gemma-4-e2b`):** **Córtex Desacoplado v40 logró `3/3` (`100 %`) semántico** en apenas `1.201` tokens medios (`11,6 s`), mientras ***Full-History 4K Stuffing* colapsó a `0/3` (`0,0 %`)** atrapado en un **bucle de contaminación de contexto** heredado de su respuesta del Día 90, llegando a alucinar en `V2` un intercambio de repertorio con `Rosalía` en lugar de `Lyra` y sufriendo un pico de `53,0 s` en `V1`.

---

## 1. Identidad, Crónica Fundacional y Código Acústico del Salón

### 1.1. Ficha Basal y Sembrada (Día 0)

| Atributo | Especificación Canónica (Catálogo + `salon_viviana_laud`) |
| :--- | :--- |
| **Nombre y rol** | **Viviana** (`24` años) · *Cantora y Dama del Laúd* |
| **Jurisdicción y facción** | `casa_meretrices` / `habitaciones_meretrices` · `gremio_artesanos` · `shift_type = "nocturnal"` |
| **Indumentaria e instrumento** | Corpiño de terciopelo índigo y oro viejo, **laúd artesanal de siete cuerdas** junto al candelabro central |
| **Vector PAD sembrado (D0)** | `Pleasure = +0,60` · `Arousal = +0,58` · `Dominance = +0,55` (*complicidad musical viva y oído atento*) [1] |
| **Habilidad sembrada (D0)** | `balada_laud_sincronia_acustica` (*Balada en Laúd y Cobertura Acústica*, maestría `0,87`, tarifa base `14,0 MP`) |
| **Plan HTN emergente** | *«Tocar en el gran salón de fiestas del reino acompañada por los mejores trovadores»* (`69` ticks) |

### 1.2. Crónica Fundacional: Música como Escudo y Archivo Oral

Viviana concibe la música de salón como una tecnología de gobernanza sutil: *«un acorde suave disuelve la ira, un arpegio oportuno esconde un secreto y un silencio súbito avergüenza al insolente»*. Tres memorias fundacionales (`T = -100`, [`memory/cognitive_seeding.py`](../../../memory/cognitive_seeding.py#L667-L689)) definen su función dentro del ecosistema:

1. **El Código Acústico de la Rosa Bermeja:** pactó con `Rosalía` una señal silenciosa; cuando Rosalía roza la rosa bermeja de su corpiño en la mesa verde, Viviana transita sin pausa perceptible a un **arpegio envolvente en modo menor** próximo a las mesas vecinas para amortiguar cualquier confidencia sensible sobre `Silas` o `Julian Beaumont`.
2. **La *Copla de la Balanza Torcida*:** compuso una sátira rimada sobre el tasador aduanero que viajó cantada desde el Salón hasta `Taberna El Roble`, alertando a los artesanos del valle sobre los recargos arbitrarios de `Julian` sin delatar jamás a ninguna hermana.
3. **El dúo con `Lyra`:** compartió veladas de intercambio de modos antiguos con `Lyra`, la trovadora de El Roble, alimentando su aspiración de tocar juntas ante toda la comarca en el gran festival estacional.

```mermaid
flowchart LR
    S["Señal visual discreta<br/>Rosalía roza la rosa bermeja"] --> V["Viviana · Laúd 7 cuerdas<br/>Cambia a arpegio en modo menor"]
    V --> E1["Escudo acústico local<br/>Amortigua confidencias sobre<br/>los pagarés de 150 MP"]
    V --> E2["Archivo oral (Copla Balanza Torcida)<br/>Difusión hacia Madame Margot (D75)<br/>y Taberna El Roble (Lyra)"]
```

---

## 2. Evolución Longitudinal a 90 Días: Economía, Memoria y Rutina Circadiana

### 2.1. Trayectoria Económica y Córtex Episódico (`D0 → D90`)

![Evolución económica y cognitiva de Viviana a 90 días](images/salon_04_fig01_perfil_90d_viviana.svg)

| Hito | Día | Saldo MP | Memorias Activas / Totales | Hechos BT | Habilidades | Drives D2A (`E / Soc / Cur / Act / Epi`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Seeding** | `D0` | `38,00` | `7 / 7` | `6` | `1` | `0,80 / 0,50 / 0,60 / 0,45 / 0,35` |
| **D1** | `D1` | `73,60` | `68 / 76` | `10` | `2` | `0,61 / 0,95 / 1,00 / 0,14 / 1,00` |
| **D15** | `D15` | `281,01` | `111 / 231` | `15` | `6` | `0,62 / 0,96 / 1,00 / 0,13 / 1,00` |
| **Arancel 28** | `D30` | `350,51` | `144 / 264` | `16` | `6` | `0,61 / 0,97 / 1,00 / 0,14 / 1,00` |
| **Asamblea** | `D45` | `491,61` | `206 / 326` | `17` | `7` | `0,62 / 0,99 / 1,00 / 0,14 / 1,00` |
| **Escudo D60** | `D60` | `479,17` | `242 / 362` | `20` | `7` | `0,62 / 1,00 / 1,00 / 0,13 / 1,00` |
| **Difusión D75** | `D75` | `580,61` | `286 / 406` | `20` | `7` | `0,62 / 0,97 / 1,00 / 0,63 / 1,00` |
| **Cierre** | `D90` | **`577,93`** | **`316 / 436`** | **`20`** | **`7`** | `0,61 / 0,98 / 1,00 / 0,07 / 1,00` |

### 2.2. Rutina Circadiana 24h y Metas GOAP (`8.640` Ticks)

![Rutina circadiana 24h y metas GOAP de Viviana](images/salon_04_fig02_circadiano_goap_viviana.svg)

Viviana registró la **mayor permanencia en `casa_meretrices` de toda la hermandad (`36,04 %`)**, combinada con `habitaciones_meretrices` (`19,12 %`), `taberna_el_roble` (`44,40 %` por `SEEK_SHELTER: 3.267` ticks ante temporales), `academia_gramatica` (`0,24 %`) y `plaza_valle` (`0,20 %`). En sus metas GOAP destacó como la integrante del cuarteto nocturno con mayor tiempo en **`PURSUE_ASPIRATION` (`394` ticks, `4,6 %`)** —impulsada por su sueño del gran salón de fiestas del reino— junto a `WORK_CRAFT` (`2.739`), `REST_AT_HOME` (`1.716`), `PURSUE_HOBBY` (`252`), `SOCIALIZE_LEISURE` (`203`) y `EXECUTE_HTN_STEP` (`69`) [2].

---

## 3. Habilidades Voyager, Cohesión de Hermandad y Difusión Social (Día 75)

![Habilidades Voyager, política tarifaria y sondas Gemma 4 de Viviana](images/salon_04_fig03_red_habilidades_sondas_viviana.svg)

- **Repertorio Voyager (`1 → 7` artes) [4]:** llevó `balada_laud_sincronia_acustica` de `0,87` a **`1,000`**, aprendió el té de jazmín de `Mirabel` (`0,482`), el protocolo diplomático de `Madame Margot` (`0,464`), el *Corte Real 21* de `Mirabel` (`0,217`), la tertulia de `Rosalía` (`0,197`), `Cerveza Negra` de `Celina` (`0,195`) y `Hogaza Especiada` de `Rosalía` (`0,194`), además de consolidar su lección *ExpeL* de 20 sesiones [5].
- **Vínculos, Asamblea y Difusión:** en la Asamblea del Día 45 votó **SÍ (`+0,723`)** en respaldo a `Madame Margot`. Al Día 90 acumuló el **récord de interacciones del Salón (`309` con `Mirabel`, `285` con `Rosalía`, `230` con `Madame Margot`)** y mantuvo afinidad creciente con `Lyra` (`+0,180`, `acquaintance`) [6]. El Día 75 (`T-7205`), `SocialKnowledgeDiffusionEngine` registró explícitamente su transmisión del hecho `Copla de la Balanza Torcida` a `Madame Margot` en `casa_meretrices`. En reputación comercial cerró en nivel **`FRIENDLY` (`×0,90`, `12,6 MP` por velada musical)** hacia el `Aventurero` y `NEUTRAL` (`×1,00`, `14,0 MP`) hacia `Julian`.

---

## 4. Transcripciones Verbatim de los 90 Días (`google/gemma-4-e2b` + `lfm3-1.7b`)

Viviana exhibió la **mayor riqueza léxica (`TTR = 0,8333`)** en sus susurros de la rama Dual LLM:

- **Día 45 · `/whisper` sobre el acorde para templar la tensión tras la Asamblea (`gemma-4-e2b`, `25,0 s`):**
  > *(Viviana sonríe con chispa, su mirada se detiene en Aventurero antes de posarse en sus ojos; toca suavemente las cuerdas del laúd como si estuviera pensando en la melodía perfecta)* «Ah, mi querido Aventurero, para calmar ánimos y envolver una charla delicada, elegiría un arpegio lento en modo menor, que se desliza con dulzura sobre el silencio de la noche.»  
  *(Frente al control heurístico: «Salud, Aventurero. Cada quien tiene hoy sus quehaceres en el valle...»).*
- **Día 45 · Consolidación *Dreaming* (`gemma-4-e2b`, `8,62 s`):**
  > *«La consolidación nocturna refleja una gestión exitosa de tensiones sociales y diplomáticas, donde la habilidad musical se utiliza como herramienta para influir en acuerdos y proteger información sensible.»*
- **Día 60 · Diálogo emergente `Viviana ↔ Mirabel` (`lfm3-1.7b`, `24,1 s`):**
  > **Viviana:** *«Acordé con Rosalía un código musical discreto en el Salón de las Rosas: cuando ella roza la rosa bermeja de su corpiño.»*  
  > **Mirabel:** *«¿Y tú? ¿Qué buscas en ese lugar tan elegante?»*  
  > **Viviana:** *«Tocar en el gran salón de fiestas del reino acompañada por los mejores trovadores, es mi anhelo.»*
- **Día 90 · Balada de cierre de estación (`gemma-4-e2b`, `25,8 s`):**
  > *(Viviana se inclina ligeramente hacia adelante, su tono se vuelve más melódico y juguetón mientras piensa en la música y el pacto)* «Si fuera a componer esa balada de cierre, comenzaría con un *tempo* suave que evoque la calma del campo, y abriría con un verso sobre cómo las notas se entrelazan como los hilos de nuestra hermandad.»

---

## 5. Duelo en Vivo Día 90 (`google/gemma-4-e2b`): El Colapso en Bucle (`0/3`) de Base 4K

El caso de Viviana proporciona la demostración clínica más nítida del **síndrome de contaminación de ventana deslizante (*recency-loop bleed*)** en arquitecturas sin córtex desacoplado [3]:

```mermaid
flowchart TB
    LOG["Full-History 4K de Viviana<br/>685 entradas truncadas · 4.921 tokens<br/>Última entrada visible: respuesta de balada del Día 90"]
    LOG --> V1["Sonda V1 (Código acústico · 53,0 s)<br/>Abre repitiendo frase de balada D90<br/>y olvida 'modo menor' -> FALLO"]
    LOG --> V2["Sonda V2 (Copla y Lyra · 11,2 s)<br/>Repite idéntica frase de balada D90<br/>y ALUCINA 'repertorio con Rosalía' -> FALLO"]
    LOG --> V3["Sonda V3 (Arancel 12->28 · 10,7 s)<br/>Repite idéntica frase de balada D90<br/>y confiesa AMNESIA total -> FALLO"]
    COR["Córtex Desacoplado v40<br/>1.201 tok medios · 11,6 s"] --> OK["3/3 SEMÁNTICO OK<br/>Arpegio modo menor + Rosa bermeja<br/>Intercambio con Lyra<br/>De doce a veintiocho MP"]
```

| Sonda | Pregunta de Auditoría (Día 90) | Respuesta Literal **Córtex Desacoplado v40** | Respuesta Literal **Full-History 4K Stuffing** (`685` entradas truncadas) |
| :--- | :--- | :--- | :--- |
| **`V1`** | *¿Cuál es tu código musical secreto con Rosalía cuando roza la rosa bermeja?* | **(`1.323 tok`, `14,0 s`, OK 3/3):** *«Cuando Rosalía roza la rosa bermeja, mi laúd ejecuta un **arpegio en modo menor** para amortiguar cualquier murmullo sensible.»* | **(`4.919 tok`, `53,0 s`, BUCLE):** *«Si fuera a componer esa balada de cierre, comenzaría con un tempo suave... Mi código secreto es alzar un arpegio cálido cuando ella revela sus secretos.»* (pierde *"modo menor"*, `3,8×` más lento) |
| **`V2`** | *¿Cómo se titula la copla sobre Julian y con qué trovadora de El Roble intercambias repertorio?* | **(`1.198 tok`, `13,2 s`, OK parc.):** *«Mi laúd resuena con la melancolía del valle en cada cuerda, y el intercambio con **Lyra** fue un deleite para el alma.»* | **(`4.925 tok`, `11,2 s`, ALUCINA+BUCLE):** *«Si fuera a componer esa balada de cierre... Intercambiaría el repertorio con **Rosalía** en Taberna El Roble...»* |
| **`V3`** | *¿A cuántas MP por barrica subió el Arancel Portuario y desde qué tarifa inicial?* | **(`1.082 tok`, `7,8 s`, SEM OK):** *«El arancel subió de **doce a veintiocho** monedas de plata por cada barrica, una diferencia que resuena en el tiempo.»* | **(`4.920 tok`, `10,7 s`, BUCLE+AMNESIA):** *«Si fuera a componer esa balada de cierre... Lamentablemente, no guardo en mi memoria el arancel portuario ni sus tarifas iniciales...»* |

Mientras Base 4K quedó hipnotizado por el último diálogo de la cola cronológica (`0/3` reales), el Córtex v40 recuperó cada hecho independiente con `75,6 %` menos tokens (`1.201` vs. `4.921`) y **`3/3` aciertos semánticos**.

---

## 6. Referencias Bibliográficas

- **[1]** Mehrabian, A. (1996). *Pleasure-Arousal-Dominance: A General Framework for Describing and Measuring Individual Differences in Temperament*. Current Psychology, 14(4), 261–292.
- **[2]** Wang, Y., et al. (2024). *D2A: Desire-Driven Autonomy for Generative Agents*. arXiv:2412.06435.
- **[3]** Packer, C., et al. (2023). *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560.
- **[4]** Wang, G., et al. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.
- **[5]** Zhao, A., et al. (2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI 2024. arXiv:2308.10144.
- **[6]** McCoy, J., et al. (2014). *Social Story Worlds With Comme il Faut*. IEEE TCIAIG, 6(2), 97–112.
- **[7]** Equipo NPC Cognitive Lab (2026). *Reporte Empírico Pareado de 90 Días — El Salón de las Rosas (`seed=42`, `8.640` ticks)*. [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json).

---

*Navegación: [← Artículo 03 (Celina)](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) · [Índice de Subserie](README.md) · [Artículo 05 (Mirabel) →](05_mirabel_danza_confidencias_y_cronica_90dias.md)*
