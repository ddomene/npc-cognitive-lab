# Changelog

Todos los cambios relevantes de **NPC Cognitive Lab** se documentan en este archivo.

## [2.0.0] — Motor Multiépoca, Ciencia Autónoma Abierta y Sociedad Generacional (Rama `v2`)

### Arquitectura Multiépoca, Historia Causal y Continuidad (Bloques 0–2)
- **Motor Multiépoca (`EraPackage` + `Scenario`):** 4 paquetes nativos (`antiquity_100ce`, `aethelgard_medieval`, `contemporary_2026`, `future_2500`) con divisas, perfiles de comunicación/viaje, facciones, biomas y calendarios propios (`core/era_engine.py`, `core/services/era_world_service.py`).
- **Migración continua sin pérdida de identidad:** `switch_era()` migra habitantes, familias y memorias entre épocas registrando `MigrationRecord` auditable.
- **Historia causal y continuidad generacional en 7 capas:** grafo causal `WorldHistoryEngine`, continuidad institucional/documental/cultural (`GenerationalContinuityEngine`) e historiador grounded de solo lectura (`WorldHistorian`) con crónicas en 6 niveles (global, biografía, familia, local, institucional, tecnológica).

### Ciencia Autónoma, Invención Composable y Evolución Abierta (Bloques 3–6)
- **Física determinista e invención composable:** `ScienceAndInventionEngine` con 3 capas estrictas (realidad física, conocimiento individual, conocimiento institucional), ciclo científico de 8 fases y validación determinista independiente del LLM.
- **Simulación multiescala y reglas DSL:** `MultiscaleSimulationEngine` (días, meses, años, décadas, siglos), `EraTransitionEvaluator` no determinista escalado por distancia de época, `WorldRuleExtensionEngine` con validación en sandbox y `MultiSocietyEngine` con desfase asíncrono de épocas.
- **Autonomía abierta (Bloque 5):** `OpenInventionGenerator` combinatorio basado en propiedades físicas, meta GOAP `RESEARCH_AND_INVENT` y `ScienceAutonomyDriver` integrado en ticks y compresión multiescala (descubrimientos, iteraciones v2+, obsolescencia y redescubrimiento autónomo).
- **Civilización sostenible y conciencia cognitiva (Bloque 6):** demografía equilibrada a 300+ años con inmigración orgánica de colonos, persistencia SQLite completa cross-era sin resurrecciones, adopción económica real de tecnologías emergentes en `CityResourceMarket` con bonos tangibles y conciencia de época/inventos en diálogos y briefing cognitivo.

### Seguridad, Producto, Empaquetado y Cierre Pre-Release (Bloques 7–9)
- **Laboratorio de divergencia y tiempo real (Bloque 8):** `GET /api/v2/compare_seeds` (lock-free), comercio/regalías/embargos inter-civilizatorios (`POST /api/v2/societies/trade`) y streaming SSE (`GET /api/v2/stream`).
- **Hardening HTTP/CLI/LLM (Bloques 7 & 9):** validación estricta de payloads y tipos en todas las rutas REST (`0` crashes HTTP 500 en fuzzing), límite anti-DoS de 2 MB y tope de ticks, protección anti-SSRF en `/api/llm/config`, `127.0.0.1` por defecto, parser JSON tolerante a texto de cierre (`JSONDecoder.raw_decode`), caché LRU real en `HybridEmbeddingEngine` y escapado XSS integral en `web/*.js`.
- **Paridad multi-época total y cierre de empaquetado (Bloque 9):** `pyproject.toml` completo con `py-modules` y `package-data` (`core/data/*.json`, `web/*`), arranque `--era`/`--port`/`--host` en servidor y CLI, endpoint `POST /api/v2/world/reset` + botón *Escenario Nativo* con sincronización completa del mapa/UI, esquema uniforme `list[dict]` en `/api/world["regions"]`, erradicación completa de fugas medievales y restos `FreeBuck`, y CI en GitHub Actions (Python 3.11–3.13 + verificación de wheel).
- **Mundos y Sociedades Declarativos con Topología 100 % Dinámica (Bloque 10):** desacoplamiento completo de biomas, pasos inter-bioma, salas y solares edificables a paquetes JSON en `worlds/<world_id>/` (`core/world_loader.py`) sin recuentos estáticos (`1..N` biomas, `0..E` pasos, `1..M` salas, `0..K` solares). Incluye los 4 escenarios históricos/futuristas + 3 sociedades vecinas jugables (`soc_forja_alta`, `soc_valle_fluvial`, `soc_isla_bruma`) enlazadas a `MultiSocietyEngine`, `SpatialTopologyNetwork` y `ChronosWeatherEngine` instanciables por mundo (`ws.topology`), `GET /api/v2/worlds`, recarga por `scenario_id` en API/CLI (`--scenario`, `/worlds`), expansión territorial en tiempo de ejecución y Web UI/Cartografía 100 % dinámica.

---

## [1.0.0] — Aethelgard Cognitive Lab v40 (Rama `master`)
- Arquitectura dual Sistema 1 / Sistema 2 + Córtex 6-modal desacoplado (Letta Core Memory, Zep Bi-Temporal, GraphRAG, Voyager SkillLibrary, A-MEM, ExpeL/Reflexion) y recuperación híbrida RRF 5-canales.
- Simulación autónoma GOAP + CogLOD para 205 NPCs en 20 biomas y 162 ubicaciones, gobernanza emergente, genealogía y red social, salud/justicia, enrutador dual LLM local (LM Studio) y 20 benchmarks científicos ground-truth.
