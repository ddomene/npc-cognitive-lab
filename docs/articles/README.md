# 📚 Serie de Artículos Científicos — NPC Cognitive Lab (Aethelgard v40)

> ⬅️ [Volver al README principal](../../README.md) · [🇬🇧 English](../../README.en.md) · [🇫🇷 Français](../../README.fr.md) · [🇩🇪 Deutsch](../../README.de.md)

Esta serie documenta de forma exhaustiva, reproducible y cuantitativamente verificada el diseño arquitectónico, los algoritmos cognitivos, la dinámica socio-económica y la evaluación empírica de **NPC Cognitive Lab (Aethelgard v40)**. Cada artículo incluye diagramas técnicos, figuras generadas a partir de datos reales del simulador, trazabilidad directa al código fuente y bibliografía científica contrastada.

## Índice de la Serie

| # | Artículo | Alcance Técnico y Científico | Estado |
|---:|---|---|---|
| **01** | [**Introducción: Arquitectura Cognitiva Desacoplada para Mundos Vivos a Gran Escala (Aethelgard v40)**](01_introduccion_arquitectura_cognitiva_desacoplada.md) | Problema de la amnesia estocástica, visión global de las 5 capas, topología de 20 biomas / 205 NPCs, evidencia comparativa a 91 días (98,9% ahorro de tokens), rendimiento e ingeniería modular. | ✅ Publicado |
| **02** | [**Córtex de Memoria 6-Modal, Almacén Bi-Temporal, Core Memory Auto-Editable y Recuperación Híbrida RRF 5-Canales**](02_cortex_6modal_bitemporal_core_memory_rrf.md) | `VanguardCognitiveCortex`, `BiTemporalMemoryStore` (`as_of`), `CoreMemory` auto-editable (`<memory_ops>`), embeddings ONNX 384d + Okapi BM25 + Spreading Activation + A-MEM, ingesta 4-capas, *Dreaming*, ablación 5-semillas y LongMemEval/LoCoMo (`19/20`). | ✅ Publicado |
| **03** | [**Juicios en Submilisegundos (`FastDecisionGate`), Arquitectura Dual Sistema 1/2 y Enrutamiento Dual de LLM Local**](03_fast_decision_gating_sistema12_enrutador_dual_llm.md) | `FastDecisionGate` (`p50=0,045 ms`, `0 tok`), `ConversationalArbiter`, tubería *lock-free* 5 fases, Enrutador Dual (`Gemma 4 E2B` + `LFM3 1.7B`), `reasoning_effort="none"`, simulación pareada a 90 días (Run 1 vs. Run 2 vs. Sin LLM) y prueba en vivo `4/4` vs. `0/4`. | ✅ Publicado |
| **04** | *Autonomía Impulsada por Deseos (D2A), Utility GOAP, ExpeL/Reflexion, Dreaming y Escalabilidad CogLOD* | 9 metas competitivas, psique y aversión fóbica, aprendizaje experiencial no paramétrico, consolidación nocturna sináptica, ingesta de tratados en 4 capas y estratificación CogLOD (Tiers 1–3). | 🔜 Próximo |
| **05** | *Sociedad Emergente: Economía Clima→Mercado, Gobernanza, Parentesco, Secretos ToM y Orden Comarcal* | 4 facciones, asambleas legislativas, comercio bilateral, préstamos, genealogía de 3 generaciones, demografía viva, mentoría *Voyager*, relaciones extramatrimoniales con ToM de 2.º orden, salud y justicia. | 🔜 Planificado |
| **06** | *Evaluación Experimental a 91 Días, 20 Benchmarks Científicos, Perfilado de Rendimiento y Reproducibilidad* | Protocolo completo de los 20 benchmarks, LongMemEval/LoCoMo (20Q), comparativa vs. *Full-History Stuffing*, perfilado `cProfile`/`tracemalloc`, persistencia SQLite y suite de 61 tests. | 🔜 Planificado |
