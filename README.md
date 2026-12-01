# NPC Cognitive Lab (v40) - Cognitive Seeding, Master Fantasy Atlas & Panorámica Cartográfica 2D

Simulador de Arquitectura Cognitiva de NPCs de Siguiente Generación para Videojuegos y Mundos Abiertos.
Basado en investigación científica de vanguardia: *Voyager* (NVIDIA/Caltech), *Project Sid* (Altera/MIT), *Generative Agents* (Stanford), *GARP* (Godot Engine), *Hindsight Models* (Vectorize.io), *SuperLocalMemory 4.0* (arXiv 2026) y marcos avanzados de memoria (*Letta*, *MemGPT*, *Zep/Graphiti*, *MemoryLake*).

---

## 🌟 Novedades de la Versión 40 (Cognitive Seeding, Inyección Acelerada de Memoria y Gran Atlas Cartográfico)

### 1. Inyección Acelerada de Memoria & Cognitive Seeding (`memory/cognitive_seeding.py`)
- **Aceleración del Tiempo Subjetivo del NPC:**
  - Permite "sembrar" de forma instantánea vivencias profundas, conclusiones existenciales de Sistema 2, hechos bi-temporales verificables y habilidades procedimentales para auditar cómo muta la conducta y la autonomía de un personaje en tiempo real.
- **5 Arquetipos Cognitivos Preconfigurados (1 Clic en el Brain Inspector):**
  1. **⚖️ El Comerciante Estafado (Trauma Financiero):** Ha sufrido un timo devastador con pagarés falsificados; desarrolla fobia a deudas, exige pago por adelantado en plata y comprueba cada moneda.
  2. **🕶️ Despertar de Agencia y Conciencia:** Ha detectado anomalías y repeticiones mecánicas en los vecinos; rompe con el guion preestablecido, desbloquea libre albedrío (`autonomy_unlocked = True`) y busca aliados conscientes.
  3. **🍷 Dama de Intrigas de la Corte:** Conoce la carta negra del capitán Varek en Peña Gris, la misteriosa puerta sellada y los embargos de tierras de los Beaumont.
  4. **🌿 Gran Polímata y Maestro Artesano:** Asimila conocimientos enciclopédicos botánicos y la habilidad procedimental ejecutable de destilación del *Elixir Reconstituyente de Lirios del Lago*.
  5. **🛡️ Veterano de Guardia & Centinela Comunal:** Treinta años de patrullas alpinas; detecta embustes al instante, instinto marcial y cero tolerancia al crimen.
- **Inyección Narrativa Libre a Medida:**
  - Permite redactar cualquier vivencia biográfica personalizada, reconfigurar la afinidad relacional hacia el Aventurero (Amigo íntimo, Enemigo jurado, Sospechoso) y desbloquear autonomía ontológica.
- **Endpoints REST y UI:**
  - `GET /api/npc/seeding_presets` y `POST /api/npc/inject_memory`.
  - Nueva pestaña interactiva `⚡ Inyección Acelerada (Seeding)` y botón `⚡ Inyectar Memoria` en el encabezado del Brain Inspector.

### 2. Gran Rediseño Cartográfico 2D (+60% de Tamaño & Modo Atlas Panorámico)
- **Superficie Visual Ampliada al Menos un 60%:**
  - El lienzo cartográfico pasa de 720px a **1150px de altura mínima** (+60% de área en pantalla), permitiendo una inspección holgada y majestuosa de los 20 biomas y 162 salas.
  - **Botón `🗖 Atlas Panorámico (+60%)`:** Permite alternar con un solo clic entre la vista integrada de panel y un **Modo Pantalla Completa inmersivo de borde a borde**.
- **Estética de Atlas de Fantasía de Alta Gama:**
  - **Cartela Monumental Renacentista:** Grabado heráldico barroco *"ORBIS AETHELGARDIS — ANNO DOMINI 1026"* con doble filete dorado, volutas renacentistas y hojas de laurel.
  - **Rosa de los Vientos Náutica de 16 Puntas:** Brújula facetada en oro y latón con sombreado tridimensional, flor de lis en el Norte y rubí carmesí central.
  - **Fondo Oceánico con Batimetría & Portulanos:** Carta marina con cuadrícula de líneas de rumbo náutico (*rhumb lines*) y curvas de profundidad en brazas/fathoms náuticos.
  - **Oleaje Marino Rompiente Animado:** Tres líneas concéntricas de espuma marina animada que avanzan y rompen rítmicamente contra las costas de los 20 biomas.
  - **Relieve Continental Suizo (Hillshading):** Cordilleras rocosas nevadas facetadas con luz de poniente y sombras proyectadas en pizarra, arboledas densas sombreadas, meandros fluviales orgánicos y lagunas de atolones de coral.
  - **Tráfico Mercantil en Calzadas Reales:** Caravanas de mercaderes y viajeros animados (partículas doradas en tránsito continuo) que recorren los caminos entre biomas.
  - **Neatline Graduado:** Marco exterior náutico con divisiones alternadas de cuadrantes y medallones de los cuatro vientos en las esquinas.

---

## 🌟 Novedades de la Versión 39 (Ingestión de Conocimiento, Decision Gating y Habilidades Procedimentales)

### 1. Ingestión de Libros y Conocimiento Estructurado (`memory/knowledge_ingestion.py`)
- **Procesamiento de Literatura en 4 Capas de Memoria:**
  - Los NPCs ya no dependen del texto sin procesar en el prompt. Al leer un libro, tratado o manual (de cocina, forja, herboristería, leyes):
    1. **Memoria Semántica:** Extrae tripletas ontológicas *(Sujeto - Predicado - Objeto)* y propiedades (`cortex.bi_temporal` y `cortex.relations`).
    2. **Memoria Procedimental (Biblioteca de Habilidades estilo Voyager):** Compila esquemas de acción ejecutables (`ExecutableSkill`) con precondiciones físicas, herramientas, pasos atómicos y efectos medibles.
    3. **Memoria Archivística (Letta / MemFS):** Indexa el texto completo del libro con procedencia (`literature`), autor y citas textuales para consultas históricas sin saturar el prompt activo.
    4. **Memoria Central (Letta Core Memory):** Actualiza de inmediato los bloques `<persona>` y `<skills>` en contexto para que el NPC sea consciente de sus nuevas competencias.
- **Botón en UI:** Botón `📖 Leer Libro / Manual` en el modal del Brain Inspector y endpoint `POST /api/npc/read_book`.

### 2. Fast Decision Gating y Juicios Operacionales (Hindsight & GARP)
- **"The LLM writes, the decision model judges":**
  - Resuelve más del 90% de las micro-decisiones y peticiones rutinarias en **< 1 ms y a 0 tokens**:
    - Si el jugador pide una comida o artesanía dominada, el evaluador comprueba las precondiciones físicas y ejecuta la tarea procedimental directamente.
    - Si falta una herramienta o ingrediente, responde con exactitud causal en vez de alucinar.
    - Si el usuario hace una consulta fáctica directa (*"¿Para qué sirve el enebro?"*), responde al instante desde su memoria bi-temporal.
    - Si se detecta una transgresión moral, activa el freno ético de Sistema 1 en 0 ms.
    - **Solo si la interacción es abierta, creativa o existencial**, escala a Sistema 2 (Inferencia deliberativa con el LLM).

### 3. Consolidación Nocturna y Ensayo en el Sueño (`memory/dreaming.py`)
- **Ensayo Mental de Habilidades:**
  - Durante el reposo nocturno a medianoche, las habilidades leídas o practicadas durante el día reciben consolidación sináptica, incrementando su nivel de maestría (`mastery_level`) en un +10% cada noche.
  - El Sistema 2 sintetiza reflexiones inductivas de orden superior y actualiza el scratchpad de memoria central.

### 4. Difusión Social de Recuerdos y Habilidades (`memory/social_diffusion.py`)
- **Propagación Interpersonal (Project Sid & MemoryLake style):**
  - Cuando los NPCs coinciden en una sala (ej. en la taberna o la plaza), evalúan su afinidad relacional y comparten rumores, hechos bi-temporales o se enseñan recetas y técnicas de oficio.
  - El conocimiento se propaga por la comunidad con procedencia `social_transmission`.
  - Botón `👥 Difusión Social` disponible en la cabecera del mapa y endpoint `POST /api/social/diffuse`.

---
## 🌟 Novedades de la Versión 38 (Peticiones Concretas de Comida, Cero NPCs Fantasma y Acotaciones en Tercera Persona)

### 1. Reconocimiento de Bocadillos, Pernil Asado y Pedidos Concretos de Comida
- **Fin de las Respuestas Evasivas en Pedidos de Taberna:**
  - Se ampliaron los diccionarios léxicos y semánticos (`TOPIC_AFFINITIES["comida_cocina"]` y CASO 5 en el Árbitro Conversacional) para reconocer términos directos: *bocadillo, bocadillos, jamón asado, pernil, emparedado, lomo, chacina, embutido, cecina, pan con, ración, desayuno, almuerzo, merienda*.
  - **Servicio Coordinado de Taberna:**
    - Si el usuario pide *«¿Puedes ponerme un bocadillo de jamón asado?»* y **Tressa** está en la cocina, Tressa limpia la hoja de su cuchillo, abre una hogaza crujiente de Bruno y dispone generosas lascas de pernil asado con manteca y hierbas del robledal por 2 Monedas de Plata.
    - Si **Valia** está presente en el mostrador, Valia canta el pedido a la cocina y cobra la comanda, mientras Tressa asoma con la tabla humeante.
    - Si **Herminio** está en las barricas, ofrece su jarra de cerveza tostada de roble para acompañar la grasa del pernil.

### 2. Blindaje Estricto contra NPCs Fantasma (`loc.occupants`)
- **Presencia Física Real:**
  - Ni el hablante secundario (`secondary_speaker`) ni los actores ambientales (`ambient_actors`) pueden ser seleccionados si no figuran explícitamente en la lista de `location.occupants` de ese turno.
  - Se eliminaron las apariciones automáticas de Valia o Nessa cuando no están presentes en la estancia (por ejemplo, si están durmiendo arriba en `posada_habitaciones`).

### 3. Acotaciones Escénicas Estrictamente en Tercera Persona para el LLM (Gemma 4)
- **Directiva 4 Reforzada en `core/llm_client.py`:**
  - Se corrigió la tendencia del modelo a redactar la acotación dirigida al usuario en segunda persona (*"levantas la ceja"*).
  - La directiva exige estrictamente la tercera persona referida al propio personaje (*"Tressa levanta una ceja y apoya el cucharón sobre la madera..."*).
- **Directiva 11 para Atención Inmediata de Alimentos:**
  - El modelo tiene prohibido desviar peticiones de alimentos sólidos hacia conversaciones vacías o consumo de tragos cuando el usuario ha pedido viandas.

---

## 🌟 Novedades de la Versión 37 (Salón de las Damas, Galantería Cortesana y Acústica Circadiana Fiel)

### 1. Nueva Localización en Poblado del Valle: Casa de las Meretrices (Salón de las Rosas)
- **Caserón de Recreo y Veladas Nocturnas (`casa_meretrices`):**
  - Caserón señorial de dos plantas con cortinajes de terciopelo granate, alfombras espesas, divanes de damasco y candelabros de latón.
  - Abierta durante la noche (**18:00 a 05:00**), ofreciendo veladas con música de laúd, juegos de naipes, copas de vino dulce de Sylvia y conversación culta.
  - Aposentos privados en la planta superior (`habitaciones_meretrices`), donde las damas descansan durante las horas diurnas (**06:00 a 15:00**).
  - Viñeta gráfica SVG exclusiva con fachada señorial, farolillos carmesí y rosa bermeja ornamental.

### 2. Elenco Nocturno del Salón: Madame Margot y las 4 Doncellas
- **Madame Margot (Madame y Regente del Salón - 49 años):**
  - Matrona distinguida y protectora; viste túnica de terciopelo borgoña, peineta de carey dorada y abanico de plumas de avestruz. Vela por la discreción, el orden y la seguridad de sus doncellas.
- **Celina (Dama de Tertulia y Galantería - 26 años):**
  - Cultivada, ingeniosa y de verbo ágil tras su abanico de plumas de pavo real; gusta de romances líricos y juegos de palabras.
- **Viviana (Cantora y Dama del Laúd - 24 años):**
  - Trovadora y música; responde a los requiebros corteses arrancando notas dulces y baladas románticas en su laúd de ébano.
- **Rosalía (Dama de Naipes y Brindis - 29 años):**
  - Audaz y enigmática; mezcla las cartas con destreza sobre el tapete de terciopelo y reta a los caballeros a medir su suerte.
- **Mirabel (Dama de Danza y Confidencias - 22 años):**
  - Grácil y reservada; viste velos de seda carmesí y ofrece té de jazmín con ademanes delicados y escucha compasiva.

### 3. Protocolo de Galantería Cortesana vs. Cero Tolerancia a la Zafiedad
- **Coqueteos Sutiles y Galantería (Aceptados y Correspondidos con Encanto):**
  - Si el forastero dedica piropos educados, versos o requiebros galantes (*"dama hermosa", "me cautivan vuestros ojos", "un brindis por la dama"*), las doncellas y Madame responden con ingenio, sonrisas cómplices, miradas tras el abanico y agradable conversación de salón.
- **Peticiones Deshonestas o Groserías (Rechazo Tajante y Dignidad):**
  - Si el viajero traspasa la raya con proposiciones explícitas o insolencias (*"te pago por sexo", "ven a mi cama"*), Madame Margot interviene golpeando su abanico con autoridad implacable para exigir respeto, y las doncellas cierran el abanico guardando una distancia gélida.

### 4. Acústica Circadiana Fiel en Plaza Mayor y Espacios Nocturnos
- **Fin del Desfase de "Ajetreo Matutino" a Medianoche:**
  - `getLocationAcoustics` evalúa ahora la hora real: a las 00:00 o 00:45 en la Plaza Mayor, la acústica describe el silencio de los soportales, el murmullo solitario de la fuente de piedra, el viento frío y el paso mesurado de los rondadores.
- **Indumentaria y Utilería de Serenos Nocturnos:**
  - Amadeo (Rondador de Faroles y Puertas) y Belisario (Sargento de Patrulla) portan farol de aceite de latón dorado, capa oscura encerada y vara de sereno / lanza de guardia, erradicando cualquier alusión a delantales de cocina.
- **Canal de Sala `/say` sin Forzar Susurros:**
  - Las respuestas a intervenciones en voz alta en la sala se emiten limpiamente en canal abierto con la insignia `★ HABLANTE PRINCIPAL`.

### 5. Censo Total de 205 NPCs y 162 Salas
- **205 NPCs:** Todos con hogar, puesto de trabajo, horarios diurnos/nocturnos y avatares vectoriales SVG procedimentales.
- **162 Salas en 20 Biomas:** Con viñetas ilustradas en la cabecera del chat, tarjeta de exploración e inspector cartográfico 2D.

---

## Modos de Ejecución

### 1. Iniciar el Servidor Web Completo con Frontend Visual
```bash
python3 server.py [puerto]
# Por defecto puerto 8000 -> Abrir en el navegador: http://localhost:8000
```
*Abre http://localhost:8000 para explorar el nuevo Salón de las Damas, la cartografía táctica 2D, el censo de 205 NPCs y el chat espacial con avatares.*

### 2. Comprobar el Cerebro de Madame Margot o Celina desde Terminal
```bash
python3 inspect_brain.py "Madame Margot"
python3 inspect_brain.py "Celina"
python3 inspect_brain.py --all
```

### 3. Consola Interactiva (CLI)
```bash
python3 main.py
/where
/say Buenas noches
/goto casa_meretrices
/say Buenas noches damas, tenéis una sonrisa deslumbrante
```
