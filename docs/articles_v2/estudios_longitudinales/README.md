# ⏳ Subserie de Casos de Estudio Longitudinales — Aethelgard v2 (`90 Días` → `300 Años`)

> ⬅️ [Volver al índice de la Serie v2](../README.md) · 🏠 [Volver al README principal](../../../README.md) · 🌹 [Comparar con Caso de Estudio v1 (El Salón de las Rosas, 90 días)](../../articles/salon_de_las_rosas/README.md)  
> 🌐 **Idiomas / Languages:** 🇪🇸 **Español** · [🇬🇧 English](../en/estudios_longitudinales/README.md) · [🇫🇷 Français](../fr/estudios_longitudinales/README.md) · [🇩🇪 Deutsch](../de/estudios_longitudinales/README.md)

Esta subserie evalúa empíricamente **un mismo mundo base — Aethelgard (`aethelgard_oakhaven_1200`, 20 biomas, 162 salas, 205 NPCs iniciales) — a lo largo de cinco horizontes temporales crecientes** (`90 días`, `1 año`, `25 años`, `125 años` y `300 años`), permitiendo:

1. **Comparación directa contra la Serie v1** en el horizonte común de **90 días** (misma topología, misma población inicial, midiendo qué aportan el grafo causal, las percepciones divergentes, la ciencia autónoma y el Historiador §16 sobre el córtex cognitivo v1).
2. **Validación longitudinal multiescala** en horizontes inalcanzables para la v1 (`1 año` → `1 generación` → `5 generaciones` → `3 siglos`), midiendo las **8 dimensiones formales PFC §18.1**, coherencia biográfica (`0` contradicciones), integridad causal (`0` aristas rotas), fidelidad del Historiador (`grounding_score = 1.0`) y divergencia entre mundos gemelos.

## Tabla de Entregas (`6/6` ✅ Completa en 🇪🇸 Español)

| # | Horizonte | Escala Principal | Enfoque y Verificación Empírica | Estado |
|---:|---|---|---|---|
| **CS-00** | **`T = 0`** | Referencia base | [**Protocolo reproducible, semillas fijas, catálogo inicial de Aethelgard v2 (`205` NPCs, `20` biomas) y correspondencia V1 vs. V2**](00_protocolo_experimental_y_anatomia_base_t0.md) | ✅ Publicado |
| **CS-01** | **`90 Días`** | `tick` / `day` | [**Comparativa directa con V1 (`90d` / `8.832` ticks): cadena causal §18.2 (*clima → mercado → ley → rumor*), bucle cognitivo Dual LLM, 6 estilos y SQLite D75**](01_horizonte_90_dias_comparativa_v2_vs_v1.md) | ✅ Publicado |
| **CS-02** | **`1 Año`** | `week` / `month` / `year` | [**Ciclo anual completo (`M0..M12` en `18,27 ms`): invariancia temporal exacta (`53×week == 13×month == 1×year`), estacionalidad climática y primeros hitos demográficos**](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) | ✅ Publicado |
| **CS-03** | **`25 Años`** | `month` / `year` | [**1 generación completa (`1200→1225`, `815,7 ms`): `47` legados en 7 capas sin clonar `SkillLibrary`, `6` techs (`v1→v2`), diálogo G2 (`TTR 0,9024`) y biografías verificadas**](03_horizonte_25_anos_primera_generacion_y_herencia.md) | ✅ Publicado |
| **CS-04** | **`125 Años`** | `year` / `decade` | [**5 generaciones completas (`1200→1325`, `9,94 ms/año`): curva V (`205→126→218`), Dinastía Thorne (`8` niveles), `4/6` monumentos con autor olvidado, redescubrimiento orgánico y `48` capítulos (`0` contradicciones)**](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) | ✅ Publicado |
| **CS-05** | **`300 Años`** | `decade` / `century` | [**3 siglos + Mundos Gemelos (`seed 2026` vs. `7777`): convergencia `260` vs. `96,6 %` divergencia tech, archivo frío (`1.900`, `13,91 MB` RAM, SQLite `7,16 MB`), desfase multi-sociedad `1.300 a`, `12,18 ms/año` y consolidado `CS-00→CS-05`**](05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) | ✅ Publicado |

## Reglas de Rigor Experimental y Reproducibilidad

* **Script reproducible oficial:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) (`python -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777`).
* **Dataset empírico verificado (`all_invariants_ok = true`, `v2.1.0` con 26 sondas LLM dual en vivo, `184,7 s`):** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
* **Cero datos sintéticos:** cada tabla, cifra, gráfica SVG y expediente `[evt_...]` de los 6 artículos proviene de corridas reproducibles ejecutadas en el simulador real con semilla fija (`--seed`) y volcadas en JSON auditables.
* **Verificación y edición completa en 4 idiomas:** cada entrega se ha publicado y validado primero en 🇪🇸 Español junto a sus figuras y portadas SVG, y ya está disponible íntegramente en [🇬🇧 English](../en/estudios_longitudinales/README.md), [🇫🇷 Français](../fr/estudios_longitudinales/README.md) y [🇩🇪 Deutsch](../de/estudios_longitudinales/README.md) (`43` SVGs localizados por idioma · `172` en total).
