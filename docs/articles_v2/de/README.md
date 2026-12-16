# 🚀 Wissenschaftliche Artikelreihe v2 — Multi-Epochen-Engine, Autonome Wissenschaft & Emergente Geschichte

> ⬅️ [Zurück zum Haupt-README](../../../README.de.md) · 📚 [Serie v1 anzeigen (Aethelgard v40, 12/12 veröffentlicht)](../../articles/de/README.md)  
> 🌐 **Sprachen / Languages:** [🇪🇸 Español](../README.md) · [🇬🇧 English](../en/README.md) · [🇫🇷 Français](../fr/README.md) · 🇩🇪 **Deutsch** *(Teil I `6/6` abgeschlossen; Teil II `1/6`)*

Diese Reihe dokumentiert streng, reproduzierbar und ausschließlich auf Basis realer empirischer Simulationsdaten den Architektursprung von **NPC Cognitive Lab v2.0** (Blöcke `0–18`): von der universellen Multi-Epochen-Engine und 100 % deklarativen Raumtopologie über komponierbare autonome Wissenschaft, mehrskalige Jahrhundert-Simulation und den **Welthistoriker (§16)** mit mathematischem Anti-Halluzinations-Gate bis hin zur umfassenden Sicherheits- und Persistenzhärtung.

Jede Ausgabe enthält vektorielle SVG-Abbildungen aus reproduzierbaren Läufen mit festem Seed, redaktionelle/kartografische Titelbilder (`.jpg`/`.svg`), Mermaid-Architekturdiagramme, bis zum Quellcode rückverfolgbare Forensik-Akten `[evt_...]` sowie eine vollständige wissenschaftliche Primärbibliografie.

---

## Teil I · Hauptreihe v2 — Architektur & Neuerungen (`6/6` auf 🇩🇪 · vollständig in allen 4 Sprachen)

| # | Artikel | Technischer & Wissenschaftlicher Schwerpunkt (Blöcke 0–18) | Status (🇩🇪) |
|---:|---|---|---|
| **V2-01** | [**Von der Mittelalterwelt zur Universellen Multi-Epochen-Engine & 100 % Deklarativen Topologie**](01_motor_multiepoca_y_topologia_declarativa.md) | `EraPackage`, `Scenario`, JSON-Pakete in `worlds/` ohne statische Zählwerte (`1..N` Biome, `1..M` Orte, `0..K` Parzellen), 4 Epochen (`100 n. Chr.`, `1200`, `2026`, `2500`) + 3 Nachbargesellschaften, kontinuierliche Migration `switch_era()`, prüfbares Rollback & graduelle regionale Koexistenz. | ✅ Veröffentlicht |
| **V2-02** | [**Kausale Geschichte, Divergente Wahrnehmungen & 7-Schichten-Generationenkontinuität**](02_historia_causal_percepciones_y_continuidad_generacional.md) | `WorldHistoryEngine` (gerichteter Kausalgraph, zerstörungsfreies Kaltarchiv, abgestufte Gewissheit & heterogene Quellen), Objektiver Fakt vs. Gerücht/Propaganda mit realer Wirkung, Erbrecht ohne `SkillLibrary`-Klonen, Monumente mit Autorenvergessen & familiäre Gegennarrative. | ✅ Veröffentlicht |
| **V2-03** | [**Autonome Wissenschaft, Komponierbare Erfindung & Weltregel-Sandbox-DSL**](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) | 3-Schichten-Deterministikphysik, 8-Phasen-Wissenschaftszyklus (Falsifikation & Versuche), `OpenInventionGenerator`, ökonomische Adoption in `CityResourceMarket`, Obsoleszenz/Wiederentdeckung & `world_rules_dsl.py` (4 Sandbox-Gates ohne `eval`/`exec` & kumulative Energieerhaltung). | ✅ Veröffentlicht |
| **V2-04** | [**Multiskalen-Simulation, Nicht-Deterministische Übergänge & Multi-Gesellschaften**](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) | Skalen `tick → day → week → month → year → decade → century` mit Jahrespuls-Invarianz (`53×week == 1×year`), autonome Epochendeliberation (`societal_choice="auto"`), asynchroner Epochenversatz, Handel/Lizenzen/Embargos, Technologie-Hybridisierung & Kollaps-Diaspora. | ✅ Veröffentlicht |
| **V2-05** | [**Der Welthistoriker (§16): Forensische Chroniken, Anti-Halluzination & Interaktives Studio**](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) | Strikter Nur-Lese-Beobachter auf 6 Ebenen & 6 Stilen, Kausalität vs. reine Anwesenheit (`witnesses`), exportierbare Dossiers (`.html`/`.md`/`.json`), mathematisches Fact-Checking Gate (`grounding_score = 1,0`), *lock-free* LLM-Veredelung & Web-Studio + CLI (`/demo`, `/event`, `/chronicle`). | ✅ Veröffentlicht |
| **V2-06** | [**PFC §18-Evaluation, Produktions-Engineering & Forensisches Sicherheitsaudit**](06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) | 4-Regime-Wissenschaftsvergleich, alle 8 PFC §18.1-Dimensionen, SSE-Streaming, nicht-editierbares Wheel + Multi-Version-CI sowie Hardening-Post-Mortem (Blöcke 7, 9 & 18: SVG-XSS + CSP, zusammengesetzter SQLite-PK, SSRF/CRLF, DOM-XSS `data-*`, `182/182` Tests). | ✅ Veröffentlicht |

---

## Teil II · Subserie der Langzeit-Fallstudien auf Aethelgard (`1/6` auf 🇩🇪 · `6/6` auf 🇪🇸/🇬🇧/🇫🇷)

> ⏳ [**Vollständigen Index der Langzeitstudien öffnen (🇩🇪)**](estudios_longitudinales/README.md) · [**🇪🇸 Español**](../estudios_longitudinales/README.md) · [**🇬🇧 English**](../en/estudios_longitudinales/README.md) · [**🇫🇷 Français**](../fr/estudios_longitudinales/README.md)  
> Haupt-Szenario: **Aethelgard (`aethelgard_oakhaven_1200`, 20 Biome, 162 Orte, 205 NPCs)** für einen **direkten empirischen Vergleich mit Serie v1** über 90 Tage und die Ausweitung auf **1 Jahr, 25 Jahre, 125 Jahre und 300 Jahre** unter reproduzierbaren Seeds.

| # | Horizont | Langzeit-Fallstudie (Aethelgard v2 vs. v1) | Zentrale Forschungsachse | Status (🇩🇪) |
|---:|---|---|---|---:|
| **CS-00** | **`T = 0`** | [Langzeit-Versuchsprotokoll & Basisanatomie von Aethelgard v2](estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) | Reproduzierbares Design mit festen Seeds, Baseline `T=0`, exakte V1-vs.-V2-Metrikzuordnung & 8 PFC §18.1-Dimensionen. | ✅ Veröffentlicht |
| **CS-01** | **`90 Tage`** | [Horizont 90 Tage — Direkter Vergleich Aethelgard v2 vs. Aethelgard v1](../estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) *(🇪🇸)* | Exakte Referenz von Serie v1: lebendes Gedächtnis + Kausalkette §18.2 (*Sturm → Knappheit → Versammlung/Gesetz → Propaganda*), frühe Wissenschaft & historischer Live-Dialog. | 🔄 In Übersetzung |
| **CS-02** | **`1 Jahr`** | [Horizont 1 Jahr — Vollständiger Jahreszyklus & Multiskalen-Invarianz](../estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) *(🇪🇸)* | `365` volle Tage: exakte Übereinstimmung `53×week == 13×month == 1×year`, Klimasaisonalität, erste demografische Meilensteine & `18,31 ms/Jahr`. | 🔄 In Übersetzung |
| **CS-03** | **`25 Jahre`** | [Horizont 25 Jahre (1 Generation) — 7-Schichten-Erbe, Organische Wissenschaft & Wechsel](../estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) *(🇪🇸)* | Erste Generationskohorte: `47` Nachlässe ohne `SkillLibrary`-Klonen, `6` Markttechnologien (`v1→v2`), G2-Live-Dialog (`TTR 0,9024`) & `3/3` `command-a`-Chroniken (`1,00`). | 🔄 In Übersetzung |
| **CS-04** | **`125 Jahre`** | [Horizont 125 Jahre (5 Generationen) — Dynastien, Monumente & Wiederentdeckung](../estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) *(🇪🇸)* | 5 Generationen (`9,94 ms/Jahr`): Thorne-Dynastie (`8` Stufen), `97` Berufswechsel, `4/6` Monumente mit vergessenem Autor, technische Wiederentdeckung & `0` Widersprüche. | 🔄 In Übersetzung |
| **CS-05** | **`300 Jahre`** | [Horizont 300 Jahre (3 Jahrhunderte) & Zwillingswelten — Divergenz, Kaltarchiv & Skalierung](../estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) *(🇪🇸)* | Zwillingswelten (`96,6 %` Tech-Divergenz bei Konvergenz `K=260`), Kaltarchiv (`1.900`, `13,91 MB` RAM, SQLite `7,16 MB`), `1.300 J.` Gesellschafts-Versatz, `12,18 ms/Jahr` (ohne `tracemalloc`), `16,64×` TTR & Konsolidierung `CS-00→CS-05`. | 🔄 In Übersetzung |
