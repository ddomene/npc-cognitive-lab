# Erweiterte Subserie · Der Salon der Rosen (90 Tage mit *Cognitive Seeding*)

> ⬅️ [Allgemeiner Artikelindex](../README.md) · 🌐 **Sprache / Language:** [🇪🇸 Español](../../salon_de_las_rosas/README.md) · [🇬🇧 English](../../en/salon_de_las_rosas/README.md) · [🇫🇷 Français](../../fr/salon_de_las_rosas/README.md) · 🇩🇪 **Deutsch**

> **Empirische Längsschnitt-Fallstudie**, fokussiert auf einen vollständigen Raum von **Aethelgard (`casa_meretrices` — Haus der Kurtisanen / Salon der Rosen)** und seine **5 Hauptbewohnerinnen**, die an Tag 0 mit 8-schichtigen *Cognitive-Seeding*-Profilen injiziert und über eine vollständige gepaarte **90-Tage-Simulation (`8.640` Ticks, `205` NPCs, `seed=42`)** unter **Heuristischem Kontrollmotor** vs. **Lokalem Dual-LLM-Router (`google/gemma-4-e2b` primär + `lfm3-1.7b` schnell)** beobachtet wurden.

![Redaktionelles Titelbild der Subserie Der Salon der Rosen](../../salon_de_las_rosas/images/salon_00_portada_salon_de_las_rosas.png)

## 1. Verzeichnis der 6 Artikel der Subserie

| # | Datei | Protagonistin / Umfang | Geseedeter Skill (T0 → T90) | Saldo MP (T0 → T90) | Gemma-4-Sonden T90 (v40 vs. 4K) | Abbildungen |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: |
| **00** | [00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) | **Raum-Masterstudie (`casa_meretrices`)** · Ökosystem, gepaartes Protokoll, Versammlung T45, Voyager-Bestäubung und Audit von 4 realen Anomalien | 5 geseedet → 38 aktive Instanzen | 257,0 → 2.360,4 MP | **15/15 (100 %)** sem. vs. **4/15 (26,7 %)** | 1 PNG + 6 SVGs + 3 Mermaid |
| **01** | [01_madame_margot_regente_diplomacia_y_cronica_90dias.md](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) | **Madame Margot** (49, Regentin des Salons) · Diplomatie, unverletzliches Asyl, Antragstellerin der Versammlung T45 (`11 JA / 2 NEIN / 1 ENTH.`) und S2 T75 | `protocolo_diplomatico_salon` (`0,92 → 0,96`, 9 Künste) | 85,0 → 582,09 MP | **3/3** sem. vs. **1/3** | 1 PNG + 3 SVGs + 2 Mermaid |
| **02** | [02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) | **Rosalía** (29, Dame der Karten und Trinksprüche) · Kanonische Chronik, 40-Blatt-Deck, Königsschnitt (21), 150-MP-Schuldscheine und ethische Grenze gegen Julian | `partida_naipes_alta_mesa` (`0,88 → 1,00`, 9 Künste) | 60,0 → 586,85 MP | **3/3** sem. vs. **1/3** | 1 PNG + 3 SVGs + 2 Mermaid |
| **03** | [03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) | **Celina** (26, Dame der Konversation und Galanterie) · Unskriptete emergente Divergenz: Wandergesandte (`85,2 %` El Roble, `61` BT-Fakten, `Lyra +0,90`) | `tertulia_retorica_galante` (`0,86 → 1,00`, 7 Künste) | 42,0 → 25,21 MP | **3/3** sem. vs. **1/3** | 1 PNG + 3 SVGs + 2 Mermaid |
| **04** | [04_viviana_cantora_laud_sincronia_y_cronica_90dias.md](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) | **Viviana** (24, Sängerin und Dame der Laute) · Akustischer Moll-Schutzschild, *Copla de la Balanza Torcida*, reale Diffusion T75 und 4K-Schleifenkollaps | `balada_laud_sincronia_acustica` (`0,87 → 1,00`, 7 Künste) | 38,0 → 577,93 MP | **3/3** sem. vs. **0/3** | 1 PNG + 3 SVGs + 2 Mermaid |
| **05** | [05_mirabel_danza_confidencias_y_cronica_90dias.md](05_mirabel_danza_confidencias_y_cronica_90dias.md) | **Mirabel** (22, Dame des Tanzes und der Vertraulichkeiten) · Jasmin- und Melissentee, größtes Aktivgedächtnis (`338/458`), höchster Saldo (`588,36 MP`) und höchste Kohäsion (`309` Int.) | `ritual_te_jazmin_confidencias` (`0,84 → 1,00`, 6 Künste) | 32,0 → 588,36 MP | **3/3** sem. vs. **2/3** *(1 Core + 0 Echo)* → **1/3** sem. | 1 PNG + 3 SVGs + 2 Mermaid |

## 2. Direkte Reproduzierbarkeit

Sämtliche Daten, Grafiken und Transkripte dieser Subserie stammen unmittelbar aus dem Quellcode und dem im Repository persistierten empirischen Bericht (ohne die früheren Läufe der Hauptserie zu überschreiben):

- **Dauerhaft im Simulator integrierte Presets:** [`memory/cognitive_seeding.py`](../../../../memory/cognitive_seeding.py#L342-L862) und [`apply_salon_de_las_rosas_seeding()`](../../../../memory/cognitive_seeding.py#L1151-L1212).
- **Automatisierte Testsuite (`pytest`):** [`tests/test_salon_de_las_rosas_seeding.py`](../../../../tests/test_salon_de_las_rosas_seeding.py).
- **Gepaartes 90-Tage-Experimentskript:** [`experiments/salon_de_las_rosas_90d_eval.py`](../../../../experiments/salon_de_las_rosas_90d_eval.py).
- **Vollständiger 90-Tage-JSON-Bericht (`8.640` Ticks × 2 Zweige + 30 Gemma-4-Inferenzen):** [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json).

```bash
# 1. Cognitive Seeding der 5 Bewohnerinnen und SQLite-WAL-Persistenz prüfen
python -m pytest tests/test_salon_de_las_rosas_seeding.py -v

# 2. Gepaarte 90-Tage-Simulation reproduzieren (erfordert LM Studio auf localhost:1234 für den Dual-Zweig)
python -m experiments.salon_de_las_rosas_90d_eval
```

---

*Zurück zum [allgemeinen Artikelindex](../README.md) · Kernreihe: [01](../01_introduccion_arquitectura_cognitiva_desacoplada.md) · [02](../02_cortex_6modal_bitemporal_core_memory_rrf.md) · [03](../03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · [04](../04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · [05](../05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · [06](../06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md).*
