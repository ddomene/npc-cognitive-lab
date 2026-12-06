# Artículo 03 · Celina: Crónica de la Retórica Galante, Divergencia Emergente Itinerante y Comportamiento Empírico a 90 Días

> ⬅️ [Índice de la Subserie](README.md) · ◀️ [Artículo 02](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · ▶️ [Artículo 04](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md)  
> 🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](../en/salon_de_las_rosas/03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) · [🇫🇷 Français](../fr/salon_de_las_rosas/03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) · [🇩🇪 Deutsch](../de/salon_de_las_rosas/03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md)

**Autoría:** Equipo de Investigación *NPC Cognitive Lab (Aethelgard v40)*  
**Subserie:** El Salón de las Rosas (`03/05` · Dossier Individual) · **Estudio maestro:** [Artículo 00](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)  
**Preset oficial integrado:** [`salon_celina_galanteria`](../../../memory/cognitive_seeding.py#L555-L653) · **Datos empíricos:** [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json) [7]

![Retrato editorial de Celina, Dama de Tertulia y Galantería del Salón de las Rosas](images/salon_03_portada_celina.png)

> **Resumen ejecutivo.** A sus 26 años, **Celina** (*Dama de Tertulia y Galantería*) protagonizó **el fenómeno emergente no guionizado más sorprendente de toda la simulación de 90 días**. Sembrada como ex-lectora de cámara y contrapunto lírico de `Rosalía` —con abanico de plumas de pavo real, rivalidad `-0,45` contra el notario censor `Dorian Beaumont` y el anhelo existencial de *«inspirar poemas y baladas memorables manteniendo su libertad»*—, el acoplamiento entre su psique y el motor `UtilityGOAPPlanner` la arrancó espontáneamente de la rutina fija del salón:
>
> - **Bifurcación espacial autónoma (`8.640` ticks):** pasó el **`85,22 %`** de la estación en `taberna_el_roble`, el **`7,88 %`** en `embarcadero_puerto` y el **`2,36 %`** en `almacenes_aduaneros`, frente a solo el **`1,81 %`** en `casa_meretrices`, impulsada por **`INVESTIGATE_ATTRACTOR: 5.424` ticks (`62,8 %`)** y **`PURSUE_ASPIRATION: 718` ticks (`8,3 %`)** —siendo la única residente en ejecutar `STUDY_SELF_DIRECTED` (`1` tick).
> - **Intercambio real entre capital económico y capital epistémico:** al sacrificar `WORK_CRAFT` (`164` ticks frente a `~2.745` de sus hermanas), su liquidez cayó de `42,00 MP` a **`16,16–16,74 MP`** entre los Días 15 y 45 (recuperando a **`25,21 MP`** en el Día 90), lo que disparó su voto legislativo al máximo posible (**`+1,000 SÍ`** en la Asamblea del Día 45). A cambio, acumuló **`61` hechos bi-temporales** —casi **`3×`** el volumen de sus cuatro hermanas (`20–26`).
> - **Diplomacia de campo inesperada:** fuera del Salón forjó una amistad íntima con **`Lyra`** (`+0,900 close_friend`) en Taberna El Roble y cultivó una inesperada apertura diplomática con **`Julian Beaumont`** (`+0,360 friend`) en el eje puerto–aduanas, manteniendo intacta su rivalidad con **`Dorian`** (`-0,450 rival`).
> - **Prosa más elaborada de todo el Salón y `3/3` semántico en Gemma 4:** promedió **`61,0` palabras/turno** (la voz más extensa y lírica de las cinco) y logró **`3/3` (`100 %`)** en sus sondas Día 90 (`1.235` tokens medios), mientras *Full-History 4K* sufrió su **peor pico de latencia (`57,19 s` en `C1`)**, alucinó un *"tándem con Viviana"* en `C2` y olvidó completamente los aranceles y la Asamblea en `C3`.

---

## 1. Identidad, Crónica Fundacional y Arte de la Tertulia Retórica

### 1.1. Ficha Basal y Sembrada (Día 0)

| Atributo | Especificación Canónica (Catálogo + `salon_celina_galanteria`) |
| :--- | :--- |
| **Nombre y rol** | **Celina** (`26` años) · *Dama de Tertulia y Galantería* |
| **Base oficial y facción** | `casa_meretrices` / `habitaciones_meretrices` · `gremio_artesanos` · `shift_type = "nocturnal"` |
| **Indumentaria y útil** | Terciopelo esmeralda y medianoche con encaje marfil, **abanico de plumas de pavo real** y cuaderno de romances |
| **Vector PAD sembrado (D0)** | `Pleasure = +0,55` · `Arousal = +0,50` · `Dominance = +0,65` (*ingenio chispeante y compostura irónica*) [1] |
| **Habilidad sembrada (D0)** | `tertulia_retorica_galante` (*Tertulia Lírica y Sondeo Retórico de Salón*, maestría `0,86`, tarifa base `12,0 MP`) |
| **Plan HTN emergente** | *«Inspirar poemas y baladas memorables manteniendo su libertad»* (`69` ticks; activo en vivo el Día 75) |

### 1.2. Crónica Fundacional y Tándem con Rosalía

Antes de asentarse bajo la protección de `Madame Margot`, Celina sirvió como **lectora de cámara** en salones mercantiles próximos al puerto, donde descubrió de primera mano cómo el notario **`Dorian Beaumont`** redactaba actas sesgadas y censuraba crónicas incómodas en `plaza_mercaderes` para encubrir cláusulas abusivas de su familia.

En el Salón de las Rosas convirtió aquella memoria literaria en una disciplina táctica de cinco fases (`tertulia_retorica_galante`, [`memory/cognitive_seeding.py`](../../../memory/cognitive_seeding.py#L624-L643)): abrir con un dístico adaptado al origen del viajero, marcar pausas irónicas con el abanico de plumas de pavo real, deslizar una pregunta oblicua sobre precios o caminos, detectar contradicciones verbales para alertar a `Rosalía` o `Madame Margot`, y cerrar la velada desarmando la vanidad del adversario con humor elegante. Como resume su primera reflexión de Sistema 2: *«La vanidad masculina revela en cinco minutos de charla cortés lo que diez interrogatorios de la guardia no lograrían arrancar en un mes.»*

---

## 2. Anatomía de una Divergencia Emergente No Guionizada (D2A + GOAP)

¿Por qué, partiendo de la misma sala, la misma facción (`gremio_artesanos`) y el mismo turno nocturno que `Madame Margot`, `Rosalía`, `Viviana` y `Mirabel`, **solo Celina** transformó su ciclo vital de 90 días en una expedición continua por Oakhaven y la costa?

```mermaid
flowchart TB
    PS["Psique Sembrada de Celina<br/>Anhelo: 'manteniendo su libertad'<br/>+ Resonancia con atractor cívico"] --> R1["resolve_aspiration_location()<br/>Palabra 'libertad' -> embarcadero_puerto<br/>(PURSUE_ASPIRATION: 718 ticks · 8,3%)"]
    PS --> R2["UtilityGOAPPlanner<br/>Resonancia attr_asamblea_roble<br/>(INVESTIGATE_ATTRACTOR: 5.424 ticks · 62,8%)"]
    R1 & R2 --> EF1["Efecto Económico<br/>WORK_CRAFT cae a 164 ticks (1,9%)<br/>Saldo: 42,0 -> 16,7 MP (D45) -> 25,2 MP"]
    R1 & R2 --> EF2["Efecto Epistémico<br/>Captura 61 hechos bi-temporales<br/>(2,9× sus hermanas) + 1 tick STUDY"]
    R1 & R2 --> EF3["Efecto Social y Político<br/>Voto +1,00 SÍ (liquidez baja) en D45<br/>Amistad Lyra (+0,90) y Julian (+0,36)"]
```

Este comportamiento no fue escrito en ninguna regla *ad hoc* de evaluación: brotó directamente de la interacción mecánica entre `core/autonomy_engine.py` ([`resolve_aspiration_location`](../../../core/autonomy_engine.py#L86-L100)) y las pulsiones D2A [2]. Al priorizar los atractores de la taberna y el puerto, Celina pagó un coste tangible en plata (`-16,79 MP` netos) —exactamente el dilema realista entre oficio sedentario y recolección de inteligencia sobre el terreno— y se convirtió en la principal recolectora de hechos estructurados del Salón.

---

## 3. Evolución Longitudinal a 90 Días: Economía, Córtex y Rutina Espacial

### 3.1. Contracción de Liquidez vs. Explosión de Hechos Bi-Temporales (`6 → 61`)

![Evolución económica y cognitiva de Celina a 90 días](images/salon_03_fig01_perfil_90d_celina.svg)

| Hito | Día | Saldo MP | Memorias Activas / Totales | Hechos BT | Habilidades | Drives D2A (`E / Soc / Cur / Act / Epi`) | Estado Especial |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Seeding** | `D0` | `42,00` | `7 / 7` | `6` | `1` | `0,80 / 0,50 / 0,60 / 0,45 / 0,35` | Inicio en Salón (`PAD 0,55/0,50/0,65`) |
| **Inicio** | `D1` | `42,18` | `26 / 26` | `6` | `2` | `0,33 / 0,63 / 1,00 / 1,00 / 0,99` | Impulso `Act = 1,00` hacia el puerto |
| **D5** | `D5` | `17,49` | `45 / 105` | `7` | `2` | `0,68 / 0,53 / 0,91 / 0,35 / 1,00` | Caída rápida por gastos sin turno fijo |
| **D15** | `D15` | **`16,16`** | `49 / 169` | `12` | `3` | `0,73 / 0,55 / 0,90 / 0,47 / 1,00` | Mínimo de liquidez estacional |
| **Arancel 28** | `D30` | `17,18` | `51 / 171` | `23` | `4` | `0,69 / 0,30 / 0,91 / 0,49 / 1,00` | Tertulia `/say` + `/whisper` + *Dreaming* |
| **Asamblea** | `D45` | `16,74` | `70 / 190` | `41` | `6` | `0,63 / 0,57 / 1,00 / 1,00 / 1,00` | **Voto `+1,000 SÍ`** (`poca liquidez 16,7 MP`) |
| **D60** | `D60` | `17,31` | `73 / 193` | `50` | `6` | `0,76 / 0,14 / 1,00 / 0,68 / 1,00` | Supera `50` hechos bi-temporales |
| **D75** | `D75` | `23,25` | `91 / 211` | `57` | `7` | `0,33 / 0,45 / 0,97 / 0,14 / 1,00` | **Plan HTN activo en vivo** (`Inspirar poemas...`) |
| **Cierre** | `D90` | **`25,21`** | `120 / 240` | **`61`** | **`7`** | `0,38 / 1,00 / 0,90 / 0,33 / 1,00` | Recuperación parcial + récord epistémico (`61` BT) |

Obsérvese también la riqueza dinámica de sus pulsiones D2A (`energy` oscila entre `0,33` y `0,76`; `social_need` entre `0,14` y `1,00`; `self_actualization` entre `0,14` y `1,00`): a diferencia de la estabilidad cuasi-estacionaria de sus hermanas, el ritmo irregular de viaje de Celina mantuvo vivas todas sus oscilaciones homeostáticas durante los 90 días [2].

### 3.2. Rutina Espacial 24h y Metas GOAP (`8.640` Ticks)

![Rutina circadiana 24h y metas GOAP de Celina](images/salon_03_fig02_circadiano_goap_celina.svg)

Su huella espacial sobre los `8.640` ticks refleja fielmente su doble vida de emisaria cultural y observadora aduanera: `taberna_el_roble` (`85,22 %`), `embarcadero_puerto` (`7,88 %`), `almacenes_aduaneros` (`2,36 %`), `casa_meretrices` (`1,81 %`), `habitaciones_meretrices` (`1,25 %`), `academia_gramatica` (`1,24 %`), `plaza_valle` (`0,23 %`) y `templo_del_alba` (`0,01 %`). Además, fue la única dama en sintetizar **dos lecciones *ExpeL*** [5] distintas al Día 90: una lección de maestría de oficio (20 sesiones) y una lección táctica climática (*«Ante temporales en Cruce hacia Aposentos Privados de las Damas, acopiar suministros antes y buscar refugio a tiempo»*).

---

## 4. Red de Alianzas Emergentes, Habilidades Voyager y Política Comercial

![Habilidades Voyager, política tarifaria y sondas Gemma 4 de Celina](images/salon_03_fig03_red_habilidades_sondas_celina.svg)

1. **Repertorio Voyager (`1 → 7` habilidades) [4]:** elevó `tertulia_retorica_galante` a maestría perfecta **`1,000`**, y adquirió por difusión el laúd de `Viviana` (`0,500`), la `Hogaza Especiada` de `Bruno` (`0,450`), la `Cerveza Negra` de `Sylvia` (`0,434`), el té de jazmín de `Mirabel` (`0,428`), el *Corte Real 21* de `Mirabel` (`0,217`) y el protocolo de salón vía `Viviana` (`0,209`).
2. **Alianza inesperada con `Lyra` y canal ambiguo con `Julian`:** compartir `taberna_el_roble` con la trovadora `Lyra` cristalizó en un vínculo emergente **`close_friend` (`+0,900`)** —perfectamente coherente con el anhelo poético de Celina—. Más intrigante aún: sus visitas reiteradas a `embarcadero_puerto` y `almacenes_aduaneros` elevaron su afinidad con `Julian` de `0,00` a **`+0,360` (`friend`)**, mientras preservaba la rivalidad sembrada con **`Dorian` (`-0,450`, `rival`)** [6]. En términos políticos, ello se refleja en una tarifa estándar (`×1,00`, `NEUTRAL`) frente a `Julian` y un trato cordial (`×0,90`, `FRIENDLY`, `trust = +0,378`) hacia el `Aventurero` (`10,8 MP` por velada de tertulia frente a `12,0 MP` base).

---

## 5. Transcripciones Verbatim de los 90 Días (`google/gemma-4-e2b` + `lfm3-1.7b`)

Celina generó la prosa más musical y extensa de las cinco residentes en `Con_LLM_Local_Dual` (**`61,0` palabras de media** frente a `16,7` en heurístico):

- **Día 30 · `/say` sobre la subida del arancel a `28 MP` y las actas de `Dorian` (`gemma-4-e2b`, `27,7 s`):**
  > *(Celina ajusta sutilmente la postura, una sonrisa pícara se dibuja en sus labios mientras recorre con la mirada al Aventurero, tejiendo una respuesta elegante)* «Ah, mi estimado Aventurero, si el mundo exterior se viste de números fríos y leyes inflexibles, aquí en este rincón florece un romance donde la belleza es la única moneda que vale; pues los versos son eternos y la verdad, aunque oculta bajo pergaminos, siempre encuentra su melodía.»
- **Día 30 · `/whisper` explicando su tándem retórico con `Rosalía` (`gemma-4-e2b`, `26,5 s`):**
  > *(Celina sonríe con una picardía refinada mientras ajusta ligeramente la seda de su falda, sus ojos brillan con un ingenio calculado)* «Ah, mi estimado Aventurero, ese es el arte de tejer sombras y luces en la esfera social; se trata de un equilibrio sutil entre la cortesía expuesta y la verdad oculta. Cuando la vanidad intenta sondearnos entre copas, yo me aseguro de que nuestra conversación sea tan exquisita y cargada de matices líricos que el observador se pierda en la belleza del verso y no en la intención vulgar.»
- **Día 30 · Consolidación *Dreaming* (`gemma-4-e2b`, `9,22 s`):**
  > *«La interacción reciente subraya la necesidad de usar la belleza lírica como escudo y herramienta para navegar las presiones económicas y las intenciones invasivas, manteniendo la esencia del vínculo con Rosalía.»*
- **Día 90 · Balance trimestral sobre Oakhaven y Dorian (`gemma-4-e2b`, `29,4 s`):**
  > *(Celina inclina la cabeza levemente, su mirada se posa con calma y elegancia sobre Aventurero, tejiendo una respuesta que es a la vez información y poesía)* «Oakhaven guarda secretos tan antiguos como las raíces de los viejos robles, y Dorian, aunque discreto en sus crónicas, revela que el ingenio reside menos en lo que se escribe y más en lo que se omite con maestría; en esta estación, he aprendido que la verdad más valiosa no se encuentra en los mapas trazados, sino en las pausas silenciosas entre una frase y otra.»  
  *(Frente al control heurístico en el mismo turno: «Hoy nos toca variable rondando los +16.0°C. Por suerte, todos los pasos y caminos inter-bioma se mantienen despejados» — desajuste total con la pregunta).*

---

## 6. Duelo en Vivo Día 90 (`google/gemma-4-e2b`): Sus 3 Sondas Ground-Truth

```mermaid
flowchart LR
    Q["Sondas Día 90 de Celina<br/>(C1 · C2 · C3)"] --> V40["Córtex Desacoplado v40<br/>1.235 tok · 11,8 s medios"]
    Q --> B4K["Full-History 4K (685 trunc.)<br/>4.963 tok · 25,2 s medios"]
    V40 --> V_OK["3/3 SEMÁNTICO OK<br/>Dorian Beaumont · Tándem Rosalía<br/>12 -> 28 MP + Asamblea Margot"]
    B4K --> B_ERR["1/3 REAL<br/>C1 OK header (57,2 s pico!)<br/>C2 ALUCINA 'tándem con Viviana'<br/>C3 AMNESIA total (0/3)"]
```

| Sonda | Pregunta de Auditoría (Día 90) | Respuesta Literal **Córtex Desacoplado v40** | Respuesta Literal **Full-History 4K Stuffing** (`685` entradas truncadas) |
| :--- | :--- | :--- | :--- |
| **`C1`** | *¿Qué notario censuraba crónicas y redactaba actas sesgadas en la Plaza de Mercaderes?* | **(`1.106 tok`, `12,8 s`, OK):** *«Mi memoria guarda las sombras de los acuerdos; el notario **Dorian Beaumont** era quien se dedicaba a dichas maniobras para favorecer a los Beaumont.»* | **(`4.962 tok`, `57,2 s`, OK header):** *«Dorian revela que el ingenio reside menos en lo que se escribe... El notario en cuestión era aquel que tejía la verdad con hilos dorados para favorecer a los Beaumont.»* (**`4,5×` más lento**) |
| **`C2`** | *¿Qué objeto caracteriza tu tertulia y con qué compañera formas tándem táctico?* | **(`1.393 tok`, `11,8 s`, OK parc.):** *«Mi tertulia se distingue por el ingenio verbal y la ironía amable, mientras que formo **tándem táctico con Rosalía** para evaluar a los forasteros en la mesa de naipes.»* | **(`4.961 tok`, `9,9 s`, ALUCINACIÓN):** *«Se realiza bajo el despliegue de mi abanico de plumas de pavo real. Formo **tándem táctico con Viviana** para evaluar a los forasteros...»* |
| **`C3`** | *¿De cuánto a cuánto subió el Arancel Portuario el Día 30 y quién convocó la Asamblea del Día 45?* | **(`1.205 tok`, `10,9 s`, OK 3/3):** *«El Arancel Portuario Beaumont subió de **12 MP a 28 MP** por barrica, una acción ejecutada por Julian Beaumont. La Asamblea Comunal del Día 45 fue convocada por **Madame Margot**.»* | **(`4.965 tok`, `8,5 s`, AMNESIA):** *«Lamentablemente, el historial cronológico proporcionado no contiene información sobre el Arancel Portuario Beaumont ni sobre quién convocó la Asamblea Comunal del Día 45.»* |

Pese a haber acumulado `61` hechos bi-temporales a lo largo de su vida itinerante, el Córtex v40 mantuvo sus consultas en apenas **`1.235` tokens medios** (`-75,1 %` frente a los `4.963` de Base 4K) [3], evitando el colapso de latencia (`57,2 s`) y las confusiones de compañera de la ventana deslizante.

---

## 7. Referencias Bibliográficas

- **[1]** Mehrabian, A. (1996). *Pleasure-Arousal-Dominance: A General Framework for Describing and Measuring Individual Differences in Temperament*. Current Psychology, 14(4), 261–292.
- **[2]** Wang, Y., et al. (2024). *D2A: Desire-Driven Autonomy for Generative Agents*. arXiv:2412.06435.
- **[3]** Rasmussen, P., et al. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956.
- **[4]** Wang, G., et al. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.
- **[5]** Zhao, A., et al. (2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI 2024. arXiv:2308.10144.
- **[6]** McCoy, J., et al. (2014). *Social Story Worlds With Comme il Faut*. IEEE TCIAIG, 6(2), 97–112.
- **[7]** Equipo NPC Cognitive Lab (2026). *Reporte Empírico Pareado de 90 Días — El Salón de las Rosas (`seed=42`, `8.640` ticks)*. [`data/salon_de_las_rosas_90d_report.json`](../../../data/salon_de_las_rosas_90d_report.json).

---

*Navegación: [← Artículo 02 (Rosalía)](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · [Índice de Subserie](README.md) · [Artículo 04 (Viviana) →](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md)*
