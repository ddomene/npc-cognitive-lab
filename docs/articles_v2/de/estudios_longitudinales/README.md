# ⏳ Subserie der Langzeit-Fallstudien — Aethelgard v2 (`90 Tage` → `300 Jahre`)

> ⬅️ [Zurück zum Index der Serie v2](../README.md) · 🏠 [Zurück zum Haupt-README](../../../../README.de.md) · 🌹 [Mit Fallstudie v1 vergleichen (Der Salon der Rosen, 90 Tage)](../../../articles/de/salon_de_las_rosas/README.md)  
> 🌐 **Sprachen / Languages:** [🇪🇸 Español](../../estudios_longitudinales/README.md) · [🇬🇧 English](../../en/estudios_longitudinales/README.md) · [🇫🇷 Français](../../fr/estudios_longitudinales/README.md) · 🇩🇪 **Deutsch** *(1/6 veröffentlicht: `CS-00`)*

Diese Subserie evaluiert empirisch **ein und dieselbe Basiswelt — Aethelgard (`aethelgard_oakhaven_1200`, 20 Biome, 162 Orte, 205 initiale NPCs) — über fünf sukzessiv wachsende Zeithorizonte** (`90 Tage`, `1 Jahr`, `25 Jahre`, `125 Jahre` und `300 Jahre`) hinweg und ermöglicht damit:

1. **Direkter Vergleich mit der Serie v1** am gemeinsamen Horizont von **90 Tagen** (identische Topologie, identische Ausgangspopulation; quantitative Messung des Zugewinns durch Kausalgraph, divergente Wahrnehmungen, autonome Wissenschaft und den Welthistoriker §16 gegenüber dem kognitiven v1-Kortex).
2. **Mehrskalige Langzeitvalidierung** über für v1 unerreichbare Zeithorizonte (`1 Jahr` → `1 Generation` → `5 Generationen` → `3 Jahrhunderte`), unter Erfassung der **8 formalen PFC §18.1-Dimensionen**, biografischer Kohärenz (`0` Widersprüche), kausaler Integrität (`0` gebrochene Kanten), Historiker-Treue (`grounding_score = 1.0`) und der Divergenz zwischen Zwillingswelten.

## Übersicht der Ausgaben (`1/6` auf 🇩🇪 · `6/6` ✅ vollständig auf 🇪🇸 / 🇬🇧 / 🇫🇷)

| # | Horizont | Hauptskala | Schwerpunkt & Empirische Verifikation | Status (🇩🇪) |
|---:|---|---|---|---|
| **CS-00** | **`T = 0`** | Basisreferenz | [**Reproduzierbares Protokoll, feste Seeds, Ausgangskatalog von Aethelgard v2 (`205` NPCs, `20` Biome) & V1-vs.-V2-Zuordnung**](00_protocolo_experimental_y_anatomia_base_t0.md) | ✅ Veröffentlicht |
| **CS-01** | **`90 Tage`** | `tick` / `day` | [Direkter Vergleich mit V1 (`90T` / `8.832` Ticks): Kausalkette §18.2 (*Klima → Markt → Gesetz → Gerücht*), kognitiver Dual-LLM-Zyklus, 6 Stile & SQLite T75](../../estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) *(🇪🇸)* | 🔄 In Übersetzung |
| **CS-02** | **`1 Jahr`** | `week` / `month` / `year` | [Vollständiger Jahreszyklus (`M0..M12` in `18,27 ms`): exakte Zeitskaleninvarianz (`53×week == 13×month == 1×year`), Klimasaisonalität & erste demografische Meilensteine](../../estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) *(🇪🇸)* | 🔄 In Übersetzung |
| **CS-03** | **`25 Jahre`** | `month` / `year` | [1 vollständige Generation (`1200→1225`, `815,7 ms`): `47` Nachlässe auf 7 Schichten ohne `SkillLibrary`-Klonen, `6` Technologien (`v1→v2`), G2-Dialog (`TTR 0,9024`) & verifizierte Biografien](../../estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) *(🇪🇸)* | 🔄 In Übersetzung |
| **CS-04** | **`125 Jahre`** | `year` / `decade` | [5 vollständige Generationen (`1200→1325`, `9,94 ms/Jahr`): V-Kurve (`205→126→218`), Thorne-Dynastie (`8` Stufen), `4/6` Monumente mit vergessenem Autor, organische Wiederentdeckung & `48` Kapitel (`0` Widersprüche)](../../estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) *(🇪🇸)* | 🔄 In Übersetzung |
| **CS-05** | **`300 Jahre`** | `decade` / `century` | [3 Jahrhunderte + Zwillingswelten (`seed 2026` vs. `7777`): Konvergenz `260` vs. `96,6 %` Tech-Divergenz, Kaltarchiv (`1.900`, `13,91 MB` RAM, SQLite `7,16 MB`), Multi-Gesellschafts-Versatz `1.300 J.`, `12,18 ms/Jahr` & Konsolidierung `CS-00→CS-05`](../../estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) *(🇪🇸)* | 🔄 In Übersetzung |

## Regeln für Experimentelle Strenge & Reproduzierbarkeit

* **Offizielles Reproduktionsskript:** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py) (`python -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777`).
* **Verifizierter empirischer Datensatz (`all_invariants_ok = true`, `v2.1.0` mit 26 Live-Dual-LLM-Sonden, `184,7 s`):** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).
* **Keine synthetischen Daten:** Jede Tabelle, Kennzahl, SVG-Grafik und forensische Ereignisakte `[evt_...]` aller 6 Artikel stammt aus reproduzierbaren Läufen des realen Simulators mit festem Seed (`--seed`) und prüfbarer JSON-Protokollierung.
* **Übersetzungsstand:** Alle 6 Langzeitstudien samt ihrer 24 SVG-Grafiken sind bereits vollständig auf [🇪🇸 Español](../../estudios_longitudinales/README.md), [🇬🇧 English](../../en/estudios_longitudinales/README.md) und [🇫🇷 Français](../../fr/estudios_longitudinales/README.md) verfügbar; die deutsche Ausgabe wird schrittweise Artikel für Artikel lokalisiert (`CS-00` veröffentlicht).
