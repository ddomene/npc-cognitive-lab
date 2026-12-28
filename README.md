<div align="center">

# 🧠 NPC Cognitive Lab — Motor Multi-Época v2.0 (Aethelgard & Más Allá)

**Laboratorio Científico de Civilizaciones Autónomas, Ciencia Abierta e Historia Generacional con Arquitectura Cognitiva Desacoplada**

🌐 **Idioma / Language:** 🇪🇸 **Español** · [🇬🇧 English](README.en.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

[![Visitas](https://visitor-badge.laobi.icu/badge?page_id=npc-cognitive-lab-aethelgard-v40&left_text=Visitas)](https://visitor-badge.laobi.icu)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)
[![Tests](https://img.shields.io/badge/Pytest-182%2F182%20PASS-22c55e)](tests/)
[![Benchmarks](https://img.shields.io/badge/Benchmarks%20v1-20%2F20%20PASS-0ea5e9)](experiments/benchmarks/)
[![Experimentos v2](https://img.shields.io/badge/Experimentos%20v2-2%2F2%20PASS-f59e0b)](experiments/v2_experiments.py)
[![PFC](https://img.shields.io/badge/Historiador%20%C2%A716-Grounding%20100%25%20%C2%B7%208%2F8%20M%C3%A9tricas-3b82f6)](core/world_historian.py)
[![Artículos](https://img.shields.io/badge/Art%C3%ADculos%20Cient%C3%ADficos-12%20Art%C3%ADculos%20(ES%2FEN%2FFR%2FDE)-22c55e)](docs/articles/README.md)
[![LLM](https://img.shields.io/badge/LLM%20Local-Dual%20Router%20(Gemma%204%20%2B%20LFM3)-a855f7)](core/llm_client.py)

</div>

---

## 🚀 Novedades Motor v2.0 (Bloques 0–18 · Cierre 100 % Multiépoca e Historia Emergente)

* **Motor Multiépoca y 7 Mundos Declarativos (`eras/`, `worlds/`, `core/era_engine.py`, `core/world_loader.py`):** 4 paquetes de época (`antiquity_100ce`, `aethelgard_medieval`, `contemporary_2026`, `future_2500`) y 7 mundos/sociedades cargados desde JSON con topología 100 % dinámica (`1..N` biomas, `0..E` pasos, `1..M` salas, `0..K` solares), calendario configurable, `world_seed` reproducible, Modalidad A (época cerrada) y Modalidad B (evolución continua).
* **El Historiador del Mundo — Crónicas Forenses Basadas en Hechos (`core/world_historian.py`, `core/historian_exporter.py`, `web/historian_studio.js`):** observador de solo lectura sobre hechos activos y archivados con **6 niveles** (global, biografía de vivos y fallecidos `✝`, historia familiar con **árbol genealógico SVG**, local, institucional y tecnológica), **6 estilos editoriales**, separación causalidad vs. testigos, contraste *Hecho Objetivo vs. Percepciones/Rumores*, **verificador matemático anti-alucinación** (`grounding_score = 1.0`) + Fact-Checking Gate para LLM opcional, **exportación `.html`/`.md`/`.json`** de crónicas y expedientes individuales, y **8 dimensiones de métricas PFC** (`/api/v2/pfc_metrics`).
* **Ciencia Abierta, Continuidad en 7 Capas y Multiescala Invariante (`core/science_invention_engine.py`, `core/generational_continuity.py`, `core/multiscale_engine.py`):** invención sin árbol prefijado (`v1 → v2 → v3`, obsolescencia, pérdida y redescubrimiento), herencia por régimen sin clonar habilidades (`zero_auto_cloned_skills=True`), monumentos conmemorativos, relatos familiares en disputa (citados en diálogo vivo), génesis cultural, ciclo orgánico de instituciones, 7 escalas temporales (`tick`, `day`, `week`, `month`, `year`, `decade`, `century`) con acumulador anual invariante, transiciones con voto social autónomo (`adopt`/`debate`/`resist`), coexistencia regional gradual y **Multi-Sociedad** con hibridación y comercio.

### ⚡ Demostración en 60 Segundos (Estudio Forense del Historiador)
```bash
python server.py --port 8000 --seed 2026
```
1. Abre **http://localhost:8000** y entra en la pestaña **`📜 Historiador del Mundo (§16)`**.
2. Pulsa **`⚡ Demo 1: Crisis → Ley → Rumor`** para ver en vivo una cadena causal completa, hacer clic en cualquier cita `[evt_...]` y contrastar *Hecho Objetivo* vs. *Propaganda* (con descarga HTML/MD del expediente).
3. Pulsa **`🏛️ Demo 2: 5 Generaciones (125a)`** para generar 5 generaciones emergentes (`0` contradicciones, `0` aristas rotas), navegar por **Historia Familiar** (árbol genealógico SVG), inspeccionar un antepasado fallecido `✝` o comparar 2 semillas con **`⚖️ Mundos Gemelos`**.
4. También disponible en CLI sin navegador: `python main.py --no-llm --seed 2026 --cmd "/demo five_generations"`.

---

## 🎯 Visión General

**NPC Cognitive Lab (Aethelgard v40)** es un entorno experimental *local-first* diseñado para demostrar cómo agentes no jugadores (NPCs) con **memoria cognitiva desacoplada del LLM** sostienen coherencia biográfica, social, económica y política durante **meses simulados (91+ días)** usando **~565 tokens por consulta** (un **98,9% menos** que inyectar el historial completo), sin pérdida de memoria y ejecutándose en hardware doméstico.

El mundo vivo de **Aethelgard** integra:
* **205 NPCs orgánicos** con identidad fija, psique (sueños, anhelos, miedos racionales, fobias irracionales), afecto **PAD** (*Pleasure–Arousal–Dominance*), 9 pulsiones homeostáticas **D2A** y turnos circadianos (diurnos/nocturnos).
* **20 biomas**, **30 pasos inter-bioma** sensibles a microclimas en tiempo real, **162 salas** (públicas, comerciales y privadas con régimen de acceso) y **100 solares edificables**.
* **Persistencia SQLite + exportación JSON** completa y reproducible (`data/aethelgard.db`).
* **Interfaz Web Interactiva** con Atlas Cartográfico 2D panorámico, Brain Inspector en tiempo real (grafos epistémico/episódico, memoria Core, hechos bi-temporales, Cognitive Seeding), Observatorio Circadiano y Laboratorio Científico de Fases 2–8.

---

## 🏗️ Arquitectura Cognitiva y Módulos (Fases 1–8)

### 1. Córtex de Memoria Desacoplado (`memory/`)
* **6 modalidades estructuradas (`VanguardCognitiveCortex`):** `EVENT`, `DIALOGUE`, `FACT`, `REFLECTION`, `SKILL`, `ARCHIVAL`.
* **Memoria Bi-Temporal (`bi_temporal.py`):** consultas exactas en un punto del tiempo (`as_of(tick)`) e invalidación no destructiva cuando cambia el estado del mundo.
* **Core Memory auto-editable (`core_memory.py`, `memory_tools.py`):** bloques persistentes `<persona>`, `<human>`, `<active_task>`, `<scratchpad>` y `<skills>` actualizables por el propio agente (`<memory_ops>`).
* **Recuperación Híbrida RRF 5-Canales (`embeddings.py`):** fusión *Reciprocal Rank Fusion* combinando:
  1. Similitud vectorial densa (**ONNX CPU 384d** `paraphrase-multilingual-MiniLM-L12-v2` vía `fastembed`, con fallback automático a proyección densa NumPy 256d).
  2. **Okapi BM25** con normalización y *stemming* en español (`@lru_cache`).
  3. **Spreading Activation** multi-salto sobre el grafo de entidades y relaciones.
  4. Decaimiento temporal (*recency*) y congruencia emocional **PAD** + enlaces asociativos retrospectivos **A-MEM**.
* **Fast Decision Gate (`core/decision_gating.py`):** resuelve micro-decisiones fácticas, habilidades procedimentales y frenos éticos en **< 1 ms y 0 tokens**, escalando al LLM solo cuando la interacción es abierta o deliberativa.
* **Ingestión Documental en 4 capas (`knowledge_ingestion.py`) y Consolidación Nocturna (`dreaming.py`):** al leer un tratado, el NPC extrae hechos semánticos, compila habilidades ejecutables (`ExecutableSkill` estilo *Voyager*), archiva el texto, amplía su oferta real en el mercado y consolida su maestría al dormir.

### 2. Autonomía, Economía, Política, Familia y Orden Social (`core/`)
* **Autonomía D2A + Utility GOAP + HTN + ExpeL/Reflexion (`autonomy_engine.py`, `planner.py`, `experiential_learning.py`):** evaluación dinámica de 9 metas competitivas, aprendizaje de lecciones prácticas tras éxitos/contratiempos y **Cognitive LOD (Tiers 1–3)** para escalar los 205 NPCs.
* **Economía Territorial y Gobernanza Emergente (`governance_engine.py`, `agency_tools.py`, `resource_market.py`):** 4 facciones políticas, cortes climáticos acoplados a escasez y precios del mercado, comercio bilateral NPC↔NPC, contratos formales, préstamos con vencimiento, patrocinio autónomo de obras comunales, asambleas legislativas con votación racional (impuestos, aranceles, subsidios, topes de precios y embargos gremiales).
* **Familia, Demografía, Vínculos y Secretos (`kinship_engine.py`, `social_bonds_engine.py`, `secrets_and_drama_engine.py`):** árbol genealógico real de 3 generaciones (padres, hijos, hermanos, abuelos, nietos, tíos, sobrinos, primos y políticos), validación anti-consanguinidad, matrimonios/divorcios bi-temporales, nacimientos dinámicos de nuevos NPCs (modos `lab` y `realistic` con mortalidad/herencia opcional), mentoría con clonación real de *skills*, relaciones extramatrimoniales con **Teoría de la Mente de 2.º orden** (testigos, filtración selectiva y exposición) y festivales estacionales.
* **Salud y Justicia Comarcal (`health_justice_engine.py`):** curanderas autónomas que diagnostican y tratan dolencias + guardias que investigan denuncias, cobran multas a la tesorería comunal y aplican detenciones temporales.

### 3. Enrutador Dual de LLM Local (`core/llm_client.py`)
* Compatible con **LM Studio** (u otro servidor OpenAI-compatible en `http://localhost:1234/v1`).
* Enrutamiento automático por tipo de tarea:
  * **Modelo Primario** (p. ej. `google/gemma-4-e2b`): chat principal, susurros ToM y deliberación de Sistema 2.
  * **Modelo Rápido** (p. ej. `lfm3-1.7b`): comentarista secundario, diálogos NPC↔NPC, *dreaming*, ExpeL y extracciones JSON (~4× más rápido en CPU).
* **Anti-thrashing nativo:** consulta `/api/v0/models` para detectar qué modelos están realmente cargados en RAM (`state == "loaded"`) y evitar descargas/recargas continuas desde disco. Si el servidor está offline, degrada de forma transparente al motor cognitivo heurístico.

---

## 📊 Resultados Empíricos Verificados

### Evaluación Comparativa a 91 Días (`data/comparative_eval_report.json`)
Comparación reproducible sobre 12 consultas transversales (memoria a largo plazo, alertas 0-token, habilidades aprendidas de tratados, consultas bi-temporales `as_of`, leyes de asamblea, parentesco, secretos ToM 2.º orden y salud/justicia):

| Horizonte | Córtex Desacoplado v40 (Aciertos) | Tokens/Consulta (v40) | Full-History 4K (Aciertos) | Full-History 8K (Aciertos) | Historial Sin Tope (Tokens) | Ahorro de Tokens |
|---|---:|---:|---:|---:|---:|---:|
| **Día 1** (`T-166`) | **12/12 (100%)** | 513,8 | 8/12 (67%) | 8/12 (67%) | 1.180,3 | **56,5%** |
| **Día 7** (`T-742`) | **12/12 (100%)** | 542,9 | 3/12 (25%) | 8/12 (67%) | 4.448,5 | **87,8%** |
| **Día 14** (`T-1414`) | **12/12 (100%)** | 556,2 | 3/12 (25%) | 6/12 (50%) | 8.271,6 | **93,3%** |
| **Día 30** (`T-2950`) | **12/12 (100%)** | 563,5 | 4/12 (33%) | 4/12 (33%) | 17.044,9 | **96,7%** |
| **Día 91** (`T-8806`) | **12/12 (100%)** | **564,9** | 3/12 (25%) | 3/12 (25%) | 50.359,2 | **98,9%** |

### Rendimiento y Calidad del Código
* **Simulación 205 NPCs (480 ticks = 5 días):** `1,14 ms/tick` en población base y **`4,7–5,8 ms/tick`** con agentes hidratados + mercado territorial + Fases 1–8 activas (~42 MB RAM).
* **Concurrencia HTTP:** la E/S de red hacia el LLM local se ejecuta fuera del `state_lock` global para no bloquear las lecturas concurrentes del panel web.
* **Verificación automatizada:** **182/182 tests `pytest` en verde** (`35` módulos), **20/20 benchmarks v1 PASS**, **2/2 experimentos v2 PASS** (`8/8` métricas PFC, `grounding_score = 1.0`, `3,5 ms/año` en compresión) y wheel verificado fuera del repositorio.

---

## 📚 Serie de Artículos Científicos

Documentación científica en profundidad del proyecto (**disponible íntegramente en 4 idiomas: 🇪🇸 Español · [🇬🇧 English](docs/articles/en/README.md) · [🇫🇷 Français](docs/articles/fr/README.md) · [🇩🇪 Deutsch](docs/articles/de/README.md)**), con figuras vectoriales SVG localizadas generadas desde datos reales del simulador, diagramas de arquitectura, trazabilidad exacta al código fuente y bibliografía completa al final de cada entrega ([ver índice completo de la serie](docs/articles/README.md)):

| # | Artículo | Enfoque Principal | Estado |
|---:|---|---|---|
| **01** | [**Introducción: Arquitectura Cognitiva Desacoplada para Mundos Vivos a Gran Escala (Aethelgard v40)**](docs/articles/01_introduccion_arquitectura_cognitiva_desacoplada.md) | Amnesia estocástica, visión global en 5 capas, topología de 20 biomas / 205 NPCs, resultados empíricos a 91 días (98,9% ahorro de tokens), optimización de rendimiento e ingeniería modular + 30 referencias científicas. | ✅ Publicado |
| **02** | [**Córtex 6-Modal, Almacén Bi-Temporal, Core Memory y Recuperación Híbrida RRF 5-Canales**](docs/articles/02_cortex_6modal_bitemporal_core_memory_rrf.md) | `VanguardCognitiveCortex`, `as_of(tick)`, `<memory_ops>` (Letta), ONNX 384d + BM25 + Spreading Activation + A-MEM, *Dreaming*, ablación 5-semillas (`0,9038`) y LongMemEval (`19/20`) + 34 referencias. | ✅ Publicado |
| **03** | [**Fast Decision Gating (<1 ms), Sistema 1/Sistema 2 y Enrutamiento Dual de LLM Local**](docs/articles/03_fast_decision_gating_sistema12_enrutador_dual_llm.md) | `FastDecisionGate` (`p50=0,045 ms`, `0 tok`), E/S *lock-free*, `reasoning_effort="none"`, simulación pareada 90 días (Run 1 vs. Run 2 vs. Sin LLM) y prueba en vivo `Gemma 4` (`4/4` vs. `0/4`) + 27 referencias. | ✅ Publicado |
| **04** | [**Autonomía D2A, Utility GOAP, HTN, ExpeL/Reflexion, Dreaming y Escalabilidad CogLOD**](docs/articles/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) | 9 pulsiones D2A (`72h`), 9 metas GOAP + 7 arquetipos fóbicos, HTN (`5/5`), estudio→mercado→maestría anti-inflación (`12d`), *Dreaming* (`30d`) y `CogLOD` + caché (`78,43%`, **`19,54×`**) + 8 SVG, 4 Mermaid y 34 referencias. | ✅ Publicado |
| **05** | [**Sociedad Emergente: Economía Territorial, Gobernanza, Parentesco 3G, Secretos ToM 2.º Orden y Salud/Justicia**](docs/articles/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) | Clima→mercado (`7d`, `−29,7%` pico), 4 facciones + parlamento `6×8`, reputación 5 niveles + crédito `0%`/`10%`, genealogía 3G + demografía `3` años, red 5D (`78→603`), nepotismo, mentoría *Voyager* (`65%`), ToM *Sally–Anne*, salud (`6`) y justicia (`18`) · `8/8` PASS + 10 SVG, 5 Mermaid y 36 referencias. | ✅ Publicado |
| **06** | [**Evaluación Experimental a 91 Días, 20 Benchmarks Científicos, Simulaciones 90 Días, Perfilado y Reproducibilidad**](docs/articles/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) | **Artículo Estrella (6/6):** `91d` (`12/12`, **`98,9%`** ahorro), `20/20` benchmarks, *LongMemEval* `19/20` + ablación `5` semillas, `90d` Run 1 vs. Run 2 (`4/4` vs. `0/4` vivo), `cProfile` (`3,39 ms/t`), `tracemalloc` (`4,02 MB`), `SQLite WAL` `30d` (`1,64 MB`), `67` tests y hoja de ruta `v41–v45` + **12 SVG, 7 Mermaid y 44 refs**. | ✅ Publicado |

> 🌹 **Subserie de Casos de Estudio Avanzados (`6/6`) · [El Salón de las Rosas (`casa_meretrices`, 90 Días con Cognitive Seeding)](docs/articles/salon_de_las_rosas/README.md):** [00 Estudio Maestro de Sala](docs/articles/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [01 Madame Margot](docs/articles/salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · [02 Rosalía (Corte Real 21)](docs/articles/salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · [03 Celina (Divergencia Itinerante)](docs/articles/salon_de_las_rosas/03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) · [04 Viviana (Escudo Acústico)](docs/articles/salon_de_las_rosas/04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) · [05 Mirabel (Té de Jazmín)](docs/articles/salon_de_las_rosas/05_mirabel_danza_confidencias_y_cronica_90dias.md) — `15/15` (`100 %`) recall semántico vivo en `Gemma 4 E2B` (`-73,0 %` tokens) vs. `4/15` (`26,7 %`) de *Full-History 4K* (`6` portadas PNG + `21` SVG validados).

---

## 🚀 Serie de Artículos Científicos v2 — Motor Multiépoca, Ciencia Autónoma e Historia Emergente

Nueva serie científica dedicada íntegramente a las novedades arquitectónicas de **v2.0 (Bloques 0–18)** y a un **estudio longitudinal comparado sobre Aethelgard** desde `90 días` (referencia directa de la v1) hasta `300 años` (**disponible íntegramente en 4 idiomas: 🇪🇸 Español · [🇬🇧 English](docs/articles_v2/en/README.md) · [🇫🇷 Français](docs/articles_v2/fr/README.md) · [🇩🇪 Deutsch](docs/articles_v2/de/README.md)**, con 43 SVGs localizados por idioma · [ver índice completo de la Serie v2](docs/articles_v2/README.md)):

| # | Artículo v2 | Novedades y Alcance Técnico (Bloques 0–18) | Estado |
|---:|---|---|---|
| **V2-01** | [**Del Mundo Medieval al Motor Universal Multiépoca y Topología 100 % Declarativa**](docs/articles_v2/01_motor_multiepoca_y_topologia_declarativa.md) | `EraPackage`, `Scenario`, mundos JSON (`worlds/`) sin recuentos fijos (`1..N` biomas), 4 épocas (`100 d. C.`, `1200`, `2026`, `2500`) + 3 sociedades vecinas, migración continua `switch_era()` y coexistencia regional gradual. | ✅ Publicado |
| **V2-02** | [**Historia Causal, Percepciones Divergentes y Continuidad Generacional en 7 Capas**](docs/articles_v2/02_historia_causal_percepciones_y_continuidad_generacional.md) | `WorldHistoryEngine` (grafo causal, archivo no destructivo, certezas graduadas y fuentes heterogéneas), Hecho Objetivo vs. Rumor/Propaganda con efecto real, herencia sin clonar `SkillLibrary`, monumentos con olvido de autoría y relatos familiares en conflicto. | ✅ Publicado |
| **V2-03** | [**Ciencia Autónoma, Invención Composable y Sandbox DSL de Reglas del Mundo**](docs/articles_v2/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) | Física determinista en 3 capas, ciclo científico de 8 fases (falsación y ensayos), `OpenInventionGenerator`, adopción económica en `CityResourceMarket`, obsolescencia/redescubrimiento y `world_rules_dsl.py` (4 puertas en sandbox y conservación acumulada). | ✅ Publicado |
| **V2-04** | [**Simulación Multiescala, Transiciones No Deterministas y Ecosistema Multi-Sociedad**](docs/articles_v2/04_simulacion_multiescala_transiciones_y_multi_sociedad.md) | Escalas `tick → day → week → month → year → decade → century` con invariancia anual (`53×week == 1×year`), deliberación social autónoma de época, desfase asíncrono inter-civilizatorio, comercio/regalías/embargos, hibridación tecnológica y diáspora por colapso. | ✅ Publicado |
| **V2-05** | [**El Historiador del Mundo (§16): Crónicas Forenses, Anti-Alucinación y Estudio Interactivo**](docs/articles_v2/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) | Observador estricto de solo lectura en 6 niveles y 6 estilos, causalidad vs. mera presencia (`witnesses`), expedientes exportables (`.html`/`.md`/`.json`), Fact-Checking Gate (`grounding = 100 %`), redacción LLM *lock-free* y Estudio Web + CLI. | ✅ Publicado |
| **V2-06** | [**Evaluación PFC §18, Ingeniería de Producción y Auditoría Forense de Seguridad**](docs/articles_v2/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) | Comparativa de 4 regímenes científicos, 8 dimensiones PFC §18.1, SSE, wheel + CI, y post-mortem del hardening integral (Bloques 7, 9 y 18: SVG XSS + CSP, PK compuesta SQLite, SSRF/CRLF, DOM XSS `data-*`, `182/182` tests). | ✅ Publicado |

> ⏳ **Subserie de Casos de Estudio Longitudinales sobre Aethelgard (`6/6`) · [Comparativa v2 vs. v1 a Distintas Longitudes Temporales](docs/articles_v2/estudios_longitudinales/README.md):** [**CS-00** Protocolo Base (`T=0`) ✅](docs/articles_v2/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [**CS-01** `90 Días` (V2 vs. V1) ✅](docs/articles_v2/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [**CS-02** `1 Año` (invariancia `week`/`month`/`year`) ✅](docs/articles_v2/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [**CS-03** `25 Años` (1 generación, herencia 7 capas) ✅](docs/articles_v2/estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) · [**CS-04** `125 Años` (5 generaciones, monumentos y redescubrimiento) ✅](docs/articles_v2/estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [**CS-05** `300 Años` (3 siglos, mundos gemelos `96,6 %`, archivo frío y multi-sociedad) ✅](docs/articles_v2/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) — Estado: **`✅ Completo en los 4 idiomas: 🇪🇸, 🇬🇧, 🇫🇷 y 🇩🇪 (12/12 Serie V2 · 172 SVGs localizados)`**.

---

## 📁 Estructura Modular del Proyecto

```text
NPC/
├── server.py                     # Servidor HTTP/REST (despacho O(1) + bloqueo fino + seguridad rutas)
├── main.py                       # Consola CLI interactiva (despacho O(1) vía core/cli_commands.py)
├── inspect_brain.py              # Inspector CLI rápido de estado cognitivo por NPC
├── requirements.txt              # Dependencias reproducibles (Python 3.10+)
├── docs/
│   ├── articles/                 # Serie v1: 12 artículos científicos en 4 idiomas (ES/EN/FR/DE) + 264 SVGs/12 PNGs
│   └── articles_v2/              # Serie v2: 6 artículos troncales + 6 estudios longitudinales sobre Aethelgard (90d→300a)
├── eras/                         # 4 paquetes JSON de época (100 d. C., 1200, 2026, 2500)
├── worlds/                       # 7 mundos y sociedades declarativos (biomas, pasos, salas, solares, NPCs)
├── core/
│   ├── world_server.py           # Facade principal del mundo (<600 líneas; delega en core/services/)
│   ├── api_routes.py             # Tablas REST explícitas (36 GET + 36 POST v1 + 14 GET + 10 POST v2)
│   ├── cli_commands.py           # Tabla de comandos CLI (/chronicle, /event, /demo, /pfc_metrics, /worlds...)
│   ├── world_history.py          # Registro causal con archivo no destructivo, certeza graduada y percepciones
│   ├── world_historian.py        # Historiador de solo lectura (6 niveles, 6 estilos, anti-alucinación, 8 métricas)
│   ├── historian_exporter.py     # Exportador HTML5/Markdown/JSON de crónicas y expedientes forenses
│   ├── generational_continuity.py # Continuidad en 7 capas, monumentos, relatos en disputa, cultura e instituciones
│   ├── multiscale_engine.py      # 7 escalas temporales (tick..century) con acumulador anual invariante
│   ├── science_invention_engine.py # Ciencia abierta, física determinista e invención composable
│   ├── multi_society_engine.py   # Sociedades divergentes, hibridación, conflictos y comercio inter-civilizatorio
│   ├── services/                 # chat_service, agent_brain_service, economy_politics_service, era_world_service
│   └── ...                       # GOAP, CogLOD, LLM Dual Router, Decision Gate, gobernanza, genealogía, salud/justicia
├── memory/                       # Córtex 6-modal, Bi-Temporal, Core Memory, RRF/ONNX, Dreaming, SQLite WAL
├── experiments/
│   ├── benchmarks/               # Paquete modular con los 20 benchmarks científicos v1
│   ├── v2_experiments.py         # Suite comparativa v2 (4 regímenes científicos + 4 épocas + 5 generaciones)
│   ├── v2_aethelgard_longitudinal.py  # Estudio longitudinal reproducible v2 (`T=0` → `300` años + Mundos Gemelos + LLM dual)
│   ├── ablation_and_external_eval.py  # LongMemEval/LoCoMo (20Q) + ablación multi-semilla
│   └── comparative_llm_eval.py   # Evaluador comparativo multi-horizonte (hasta 91+ días)
├── web/                          # Frontend modular (0 scripts/estilos inline)
│   ├── index.html                # Markup HTML puro (<2000 líneas)
│   ├── styles.css                # Hoja de estilos
│   ├── offline_data.js           # Estado global y respaldo offline
│   ├── avatars_svg.js            # Avatares SVG y viñetas procedimentales
│   ├── app.js                    # Simulación, mapa, chat, censo, consola LLM y observatorio
│   ├── brain_modal.js            # Brain Inspector, grafos Canvas y Cognitive Seeding
│   ├── lab_ui.js                 # Laboratorio Científico Multiépoca (Fases 2–8 y Router Dual)
│   ├── v2_panel.js               # Panel Motor v2 (épocas, worlds/, multiescala, ciencia, SSE)
│   ├── historian_studio.js       # Estudio Forense del Historiador §16 (árbol SVG, grafo causal, demos, export)
│   └── cartography_engine.js     # Atlas Cartográfico 2D panorámico dinámico
└── tests/                        # 182 pruebas unitarias, integración, PFC, seguridad y rendimiento (35 módulos)
```

---

## 🚀 Instalación y Uso Rápido

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```
*(Funciona con Python 3.10+. `fastembed` es opcional: si no está instalado, el motor de recuperación cambia automáticamente a la proyección densa NumPy 256d + BM25.)*

### 2. Iniciar el Servidor Web + Estudio del Historiador
```bash
python server.py --port 8000                        # Por defecto: Aethelgard (1200)
python server.py --scenario estacion_helios_2500 --seed 2500 --mode closed_era
```
Abre en tu navegador: **http://localhost:8000**

> **Conexión opcional con LM Studio:** inicia el servidor local en `http://localhost:1234/v1` y carga uno o dos modelos (p. ej. `google/gemma-4-e2b` y `lfm3-1.7b`). Si cargas ambos a la vez, desactiva *Auto-Evict* / carga bajo demanda excluyente en LM Studio para aprovechar el enrutamiento dual sin recargas de disco.

### 3. Consola CLI interactiva e Inspector Cerebral
```bash
# Consola interactiva multiépoca (--no-llm para modo 100 % offline determinista)
python main.py --no-llm --era antiquity_100ce --seed 101

# Lanzar demo del Historiador de 5 generaciones directamente desde terminal
python main.py --no-llm --cmd "/demo five_generations"

# Inspeccionar el cerebro completo de un NPC desde terminal
python inspect_brain.py Valia
```

### 4. Ejecutar Tests, Experimentos v2 y Benchmarks Científicos
```bash
# Batería completa de 182 tests (Fases 1–8, Motor v2, PFC §§1–19, Historiador, seguridad y arquitectura)
python -m pytest

# Suite comparativa v2 (4 regímenes científicos + 4 épocas + 8 métricas PFC)
python -m experiments.v2_experiments

# Ejecutar directamente los 20 benchmarks científicos v1
python -m experiments.benchmarks
```
