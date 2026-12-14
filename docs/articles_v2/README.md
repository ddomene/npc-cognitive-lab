# 🚀 Serie de Artículos Científicos v2 — Motor Multiépoca, Ciencia Autónoma e Historia Emergente

> ⬅️ [Volver al README principal](../../README.md) · 📚 [Ver Serie v1 (Aethelgard v40, 12/12 publicados)](../articles/README.md)  
> 🌐 **Flujo editorial de idiomas:** validación integral primero en **🇪🇸 Español**; traducción posterior a **🇬🇧 English · 🇫🇷 Français · 🇩🇪 Deutsch** al cerrar la serie (mismo protocolo que la Serie v1).

Esta serie documenta de forma rigurosa, reproducible y basada en datos empíricos reales del simulador el salto arquitectónico de **NPC Cognitive Lab v2.0** (Bloques `0–18`): desde el motor universal multiépoca y topología 100 % declarativa hasta la ciencia autónoma composable, la simulación multiescala de siglos, el **Historiador del Mundo (§16)** con verificación matemática anti-alucinación y el endurecimiento integral de seguridad y persistencia.

Cada entrega incluye figuras vectoriales SVG generadas a partir de corridas reproducibles con semilla fija, portadas editoriales ilustradas/cartográficas (`.jpg`/`.svg`), diagramas de arquitectura Mermaid, expedientes forenses `[evt_...]` trazables al código fuente y bibliografía científica primaria.

---

## Parte I · Serie Troncal v2 — Novedades y Arquitectura (`6/6`)

| # | Artículo | Alcance Técnico y Científico (Bloques 0–18) | Estado |
|---:|---|---|---|
| **V2-01** | [**Del Mundo Medieval al Motor Universal Multiépoca y Topología 100 % Declarativa**](01_motor_multiepoca_y_topologia_declarativa.md) | `EraPackage`, `Scenario`, paquetes JSON en `worlds/` sin recuentos fijos (`1..N` biomas, `1..M` salas, `0..K` solares), 4 épocas (`100 d. C.`, `1200`, `2026`, `2500`) + 3 sociedades vecinas, migración continua `switch_era()`, reversión auditable y coexistencia regional gradual. | ✅ Publicado |
| **V2-02** | [**Historia Causal, Percepciones Divergentes y Continuidad Generacional en 7 Capas**](02_historia_causal_percepciones_y_continuidad_generacional.md) | `WorldHistoryEngine` (grafo causal dirigido, archivo indexado no destructivo, certezas graduadas y fuentes heterogéneas), separación Hecho Objetivo vs. Rumor/Propaganda con impacto comercial/político, herencia por régimen sin clonar `SkillLibrary`, monumentos con olvido de autoría, relatos familiares en conflicto y evolución institucional/cultural. | ✅ Publicado |
| **V2-03** | [**Ciencia Autónoma, Invención Composable y Sandbox DSL de Reglas del Mundo**](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) | Física determinista en 3 capas (realidad física, saber individual, saber institucional), ciclo científico de 8 fases (hipótesis, falsación y ensayos), `OpenInventionGenerator`, adopción económica en `CityResourceMarket`, obsolescencia/redescubrimiento y `world_rules_dsl.py` (4 puertas en sandbox sin `eval`/`exec` y conservación acumulada de energía). | ✅ Publicado |
| **V2-04** | [**Simulación Multiescala, Transiciones No Deterministas y Ecosistema Multi-Sociedad**](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) | Escalas `tick → day → week → month → year → decade → century` con invariancia de pulso anual (`53×week == 1×year`), deliberación social autónoma de transición de época (`societal_choice="auto"`), desfase asíncrono inter-civilizatorio, comercio/regalías/embargos, hibridación tecnológica y diáspora por colapso. | ✅ Publicado |
| **V2-05** | [**El Historiador del Mundo (§16): Crónicas Forenses, Anti-Alucinación y Estudio Interactivo**](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) | Observador estricto de solo lectura en 6 niveles y 6 estilos editoriales, distinción causalidad vs. mera presencia (`witnesses`), expedientes forenses exportables (`.html`/`.md`/`.json`), Fact-Checking Gate matemático (`grounding_score = 1.0`), redacción opcional LLM *lock-free* y Estudio Web + CLI (`/demo`, `/event`, `/chronicle`). | ✅ Publicado |
| **V2-06** | [**Evaluación PFC §18, Ingeniería de Producción y Auditoría Forense de Seguridad**](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) | Comparativa de 4 regímenes científicos, las 8 dimensiones PFC §18.1, streaming SSE, empaquetado wheel no editable + CI multi-versión, y post-mortem técnico del hardening integral (Bloques 7, 9 y 18: SVG XSS + CSP, PK compuesta SQLite, SSRF/CRLF, DOM XSS `data-*`, `182/182` tests). | ✅ Publicado |

---

## Parte II · Subserie de Casos de Estudio Longitudinales sobre Aethelgard (`6/6` ✅ Completa en 🇪🇸 Español)

> ⏳ [**Abrir índice y protocolo completo de los Estudios Longitudinales sobre Aethelgard**](estudios_longitudinales/README.md)  
> Escenario protagonista: **Aethelgard (`aethelgard_oakhaven_1200`, 20 biomas, 162 salas, 205 NPCs)** para habilitar una **comparativa empírica directa contra la Serie v1** a 90 días y extender el análisis hasta **1 año, 25 años, 125 años y 300 años** bajo semillas reproducibles.

| # | Horizonte | Artículo de Caso de Estudio (Aethelgard v2 vs. v1) | Eje Experimental Principal | Estado |
|---:|---|---|---|---:|
| **CS-00** | **`T = 0`** | [**Protocolo Experimental Longitudinal y Anatomía Base de Aethelgard v2**](estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) | Diseño reproducible con semillas fijas, línea base `T=0`, correspondencia exacta de métricas V1 vs. V2 y matriz de las 8 dimensiones PFC §18.1. | ✅ Publicado |
| **CS-01** | **`90 Días`** | [**Horizonte 90 Días — Comparativa Directa Aethelgard v2 vs. Aethelgard v1**](estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) | Referencia exacta de la Serie v1: memoria viva + grafo causal §18.2 (*tormenta → escasez → asamblea/ley → propaganda*), ciencia autónoma temprana y diálogo histórico vivo. | ✅ Publicado |
| **CS-02** | **`1 Año`** | [**Horizonte 1 Año — Ciclo Estacional Completo e Invariancia Multiescala**](estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) | `365 días` completos: contraste exacto `53×week == 13×month == 1×year`, estacionalidad climática, primeros hitos demográficos y rendimiento `18,31 ms/año`. | ✅ Publicado |
| **CS-03** | **`25 Años`** | [**Horizonte 25 Años (1 Generación) — Herencia en 7 Capas, Ciencia Orgánica y Relevo**](estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) | Primera cohorte generacional: `47` legados sin clonar `SkillLibrary`, `6` tecnologías (`v1→v2`) en mercado, diálogo vivo G2 (`TTR 0,9024`) y `3/3` crónicas `command-a` (`1.00`). | ✅ Publicado |
| **CS-04** | **`125 Años`** | [**Horizonte 125 Años (5 Generaciones) — Dinastías, Monumentos y Redescubrimiento**](estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) | Relevo completo de 5 generaciones (`9,94 ms/año`): Dinastía Thorne (`8` niveles), `97` variaciones vocacionales, `4/6` monumentos con olvido de autoría, redescubrimiento técnico y `0` contradicciones. | ✅ Publicado |
| **CS-05** | **`300 Años`** | [**Horizonte 300 Años (3 Siglos) y Mundos Gemelos — Divergencia Contrafactual, Archivo Frío, Multi-Sociedad y Escala**](estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) | Mundos Gemelos (`96,6 %` divergencia tech bajo convergencia `K=260`), archivo frío (`1.900`, `13,91 MB` RAM, SQLite `7,16 MB`), brecha multi-sociedad `1.300 a`, `12,18 ms/año` sin `tracemalloc`, `16,64×` TTR `command-a` y consolidado `CS-00→CS-05`. | ✅ Publicado |
