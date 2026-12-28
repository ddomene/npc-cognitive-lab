<div align="center">

# 🧠 NPC Cognitive Lab — Multi-Epochen-Engine v2.0 (Aethelgard & Darüber Hinaus)

**Wissenschaftliches Labor für Autonome Zivilisationen, Offene Erfindung & Generationengeschichte mit Entkoppeltem Gedächtnis**

🌐 **Sprache:** [🇪🇸 Español](README.md) · [🇬🇧 English](README.en.md) · [🇫🇷 Français](README.fr.md) · 🇩🇪 **Deutsch**

[![Besucher](https://visitor-badge.laobi.icu/badge?page_id=npc-cognitive-lab-aethelgard-v40&left_text=Besucher)](https://visitor-badge.laobi.icu)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)
[![Tests](https://img.shields.io/badge/Pytest-182%2F182%20PASS-22c55e)](tests/)
[![Benchmarks](https://img.shields.io/badge/v1%20Benchmarks-20%2F20%20PASS-0ea5e9)](experiments/benchmarks/)
[![v2 Experimente](https://img.shields.io/badge/v2%20Experimente-2%2F2%20PASS-f59e0b)](experiments/v2_experiments.py)
[![Historiker](https://img.shields.io/badge/Welthistoriker%20%C2%A716-Grounding%20100%25%20%C2%B7%208%2F8%20Metriken-3b82f6)](core/world_historian.py)
[![Artikel](https://img.shields.io/badge/Wissenschaftliche%20Artikel-12%20Artikel%20(ES%2FEN%2FFR%2FDE)-22c55e)](docs/articles/de/README.md)
[![LLM](https://img.shields.io/badge/Lokales%20LLM-Dual%20Router%20(Gemma%204%20%2B%20LFM3)-a855f7)](core/llm_client.py)

</div>

---

## 🚀 Neuerungen in Engine v2.0 (Blöcke 0–18 · 100 % Multi-Epochen & Emergente Geschichte)

* **Multi-Epochen-Engine & 7 Deklarative Welten (`eras/`, `worlds/`, `core/era_engine.py`, `core/world_loader.py`):** 4 JSON-Epochenpakete (`antiquity_100ce`, `aethelgard_medieval`, `contemporary_2026`, `future_2500`) und 7 dynamisch geladene Welten/Gesellschaften (`1..N` Biome, `0..E` Pässe, `1..M` Orte, `0..K` Parzellen), konfigurierbarer Kalender, durchgängiger `world_seed` sowie Modus `closed_era` / `continuous_evolution`.
* **Der Welthistoriker — Faktenbasierte Forensische Chroniken (`core/world_historian.py`, `core/historian_exporter.py`, `web/historian_studio.js`):** schreibgeschützter Beobachter über aktive und archivierte Ereignisse auf **6 Ebenen** (Global, Biografien Lebender & Verstorbener `✝`, Familiengeschichte mit **SVG-Stammbaum**, Lokal, Institutionell, Technologisch), **6 redaktionelle Stile**, strikte Trennung Kausalität vs. Zeugen, Kontrast *Objektive Fakten vs. Gerüchte/Propaganda*, **Anti-Halluzinations-Prüfer** (`grounding_score = 1.0`) + optionales LLM-Fact-Checking-Gate, **HTML5/Markdown/JSON-Export** für Chroniken & Einzeldossiers sowie **8 PFC-Metrikdimensionen** (`/api/v2/pfc_metrics`).
* **Offene Wissenschaft, 7-Schichten-Kontinuität & Rhythmusinvariante Multiskala (`core/science_invention_engine.py`, `core/generational_continuity.py`, `core/multiscale_engine.py`):** Erfindung ohne festen Tech-Tree (`v1 → v2 → v3`, Obsoleszenz, Verlust & Wiederentdeckung), Erbregime ohne Skill-Klonen, physische Denkmäler, konfliktbehaftete Familiennarrative (im Live-Dialog abrufbar), Kulturgenese, organischer Institutionszyklus, 7 Zeitskalen (`tick` bis `century`) mit persistentem Jahresakkumulator, autonome Epochenabstimmung und **Multi-Gesellschafts**-Hybridisierung.

### ⚡ 60-Sekunden-Live-Demo (Welthistoriker-Studio §16)
```bash
python server.py --port 8000 --seed 2026
```
1. Öffnen Sie **http://localhost:8000** und wechseln Sie zum Tab **`📜 Historiador del Mundo (§16)`**.
2. Klicken Sie auf **`⚡ Demo 1`** (Kausalkette *Krise → Gesetz → Gerücht*, klickbare `[evt_...]`-Zitate, HTML/MD-Dossier-Export) oder **`🏛️ Demo 2`** (**5 Generationen / 125 Jahre**, SVG-Stammbaum, `0` Widersprüche) sowie **`⚖️ Mundos Gemelos`**.
3. Oder direkt im Terminal: `python main.py --no-llm --seed 2026 --cmd "/demo five_generations"`.

---

## 🎯 Überblick

**NPC Cognitive Lab (Aethelgard v40)** ist eine *Local-First*-Forschungsplattform, die empirisch zeigt, wie Nicht-Spieler-Charaktere (NPCs) mit **vom LLM entkoppeltem kognitivem Gedächtnis** über **simulierte Monate hinweg (91+ Tage)** biografische, soziale, wirtschaftliche und politische Kohärenz bewahren — bei nur **~565 Tokens pro Anfrage** (**98,9 % Token-Ersparnis** gegenüber Full-History-Prompt-Stuffing), ohne Gedächtnisverlust und auf regulärer Consumer-Hardware.

Die lebendige Welt von **Aethelgard** umfasst:
* **205 organische NPCs** mit fester Identität, tiefer Psyche (Träume, existenzielle Sehnsüchte, rationale Ängste, irrationale Phobien), **PAD**-Affektmodell (*Pleasure–Arousal–Dominance*), 9 homöostatischen **D2A**-Trieben sowie Tag-/Nacht-Tagesabläufen.
* **20 Biome**, **30 Inter-Biom-Pässe** mit Echtzeit-Mikroklima-Blockaden, **162 Orte** (öffentlich, gewerblich und privat mit Zugangsregeln) sowie **100 bebaubare Gemeindeparzellen**.
* **Vollständige SQLite-Persistenz + JSON-Export** (`data/aethelgard.db`) für reproduzierbare Speicherstände.
* **Interaktive Web-Oberfläche** mit panoramischem 2D-Fantasy-Atlas, Echtzeit-*Brain Inspector* (epistemische/episodische Canvas-Graphen, Core-Memory-Editor, bitemporale Fakten, Cognitive Seeding), zirkadianem Observatorium und wissenschaftlichem Labor für die Phasen 2–8.

---

## 🏗️ Kognitive Architektur & Module (Phasen 1–8)

### 1. Entkoppelter Gedächtnis-Kortex (`memory/`)
* **6 strukturierte Modalitäten (`VanguardCognitiveCortex`):** `EVENT`, `DIALOGUE`, `FACT`, `REFLECTION`, `SKILL`, `ARCHIVAL`.
* **Bitemporales Gedächtnis (`bi_temporal.py`):** exakte Point-in-Time-Abfragen (`as_of(tick)`) und nicht-destruktive Fakteninvalidierung bei sich ändernden Weltzuständen.
* **Selbsteditierendes Core Memory (`core_memory.py`, `memory_tools.py`):** persistente Blöcke `<persona>`, `<human>`, `<active_task>`, `<scratchpad>` und `<skills>`, die der Agent eigenständig über `<memory_ops>` aktualisiert.
* **Hybride 5-Kanal-RRF-Suche (`embeddings.py`):** *Reciprocal Rank Fusion* aus:
  1. Dichter Vektor-Kosinusähnlichkeit (**CPU-ONNX 384d** `paraphrase-multilingual-MiniLM-L12-v2` via `fastembed`, mit automatischem Fallback auf eine 256d-NumPy-Projektion).
  2. **Okapi BM25** mit gecachter Normalisierung und Stemming (`@lru_cache`).
  3. Multi-Hop-**Spreading Activation** über den Entitäten- und Beziehungsgraphen.
  4. Zeitlichem Zerfall (*Recency*) und affektiver **PAD**-Kongruenz, ergänzt durch retrospektive **A-MEM**-Assoziationslinks.
* **Fast Decision Gate (`core/decision_gating.py`):** beantwortet Faktenabfragen, prozedurale Fertigkeiten und ethische Grenzen in **< 1 ms bei 0 Tokens** und eskaliert nur offene oder deliberative Interaktionen an das LLM.
* **4-Schichten-Literaturaufnahme (`knowledge_ingestion.py`) & Schlafkonsolidierung (`dreaming.py`):** beim Lesen eines Traktats extrahiert der NPC semantische Tripel, kompiliert ausführbare *Voyager*-Fertigkeiten (`ExecutableSkill`), archiviert den Text, erweitert sein echtes Marktangebot und festigt seine Meisterschaft im Schlaf.

### 2. Autonomie, Wirtschaft, Politik, Verwandtschaft & Ordnung (`core/`)
* **D2A + Utility GOAP + HTN + ExpeL/Reflexion (`autonomy_engine.py`, `planner.py`, `experiential_learning.py`):** dynamische Bewertung von 9 konkurrierenden Zielen, Extraktion praktischer Erfahrungsregeln nach Erfolgen/Rückschlägen und **Cognitive LOD (Tiers 1–3)** für alle 205 NPCs.
* **Territoriale Wirtschaft & Emergente Governance (`governance_engine.py`, `agency_tools.py`, `resource_market.py`):** 4 politische Fraktionen, wetterbedingte Routensperren gekoppelt an Marktknappheit und Preise, bilateraler NPC↔NPC-Handel, formelle Verträge, befristete Kredite, autonome Gemeinschaftsbauten sowie rationale Versammlungsabstimmungen (Steuern, Zölle, Subventionen, Preisdeckel und Zunftboykotte).
* **Familie, Demografie, Soziale Bindungen & Geheimnisse (`kinship_engine.py`, `social_bonds_engine.py`, `secrets_and_drama_engine.py`):** echte 3-Generationen-Genealogie (Eltern, Kinder, Geschwister, Großeltern, Enkel, Onkel/Tanten, Neffen/Nichten, Cousins, Schwiegerverwandte), Anti-Konsanguinitätsprüfung, bitemporale Ehen/Scheidungen, dynamische Geburten neuer NPCs (`lab`- und `realistic`-Modi mit optionaler Sterblichkeit/Vererbung), Mentoring mit echtem *Skill*-Klonen, außereheliche Affären mit **Theory of Mind 2. Ordnung** (Zeugen, selektive Gerüchte, Aufdeckung) und saisonale Feste.
* **Gesundheit & Regionale Justiz (`health_justice_engine.py`):** autonome Heilerinnen zur Diagnose und Behandlung von Beschwerden sowie Wachen, die Anzeigen untersuchen, Bußgelder für die Gemeindekasse einziehen und temporäre Haft verhängen.

### 3. Lokaler Dual-Model-LLM-Router (`core/llm_client.py`)
* Kompatibel mit **LM Studio** (oder jedem OpenAI-kompatiblen lokalen Server unter `http://localhost:1234/v1`).
* Automatische aufgabenbasierte Weiterleitung:
  * **Primärmodell** (z. B. `google/gemma-4-e2b`): Hauptdialoge, ToM-Flüstern und System-2-Deliberation.
  * **Schnellmodell** (z. B. `lfm3-1.7b`): Sekundärsprecher, spontane NPC↔NPC-Dialoge, *Dreaming*, ExpeL-Reflexionen und strukturierte JSON-Extraktionen (~4× schneller auf CPU).
* **Natives Anti-Thrashing:** prüft über `/api/v0/models`, welche Modelle tatsächlich im RAM geladen sind (`state == "loaded"`), um ständiges Nachladen von der Festplatte zu verhindern. Im Offline-Betrieb erfolgt ein nahtloser Fallback auf die kognitive Heuristik-Engine.

---

## 📊 Verifizierte Empirische Ergebnisse

### 91-Tage-Vergleichsstudie (`data/comparative_eval_report.json`)
Reproduzierbarer Benchmark über 12 bereichsübergreifende Abfragen (Langzeit-Episodengedächtnis, 0-Token-Warnungen, erlernte Buch-Fertigkeiten, bitemporale `as_of`-Abfragen, Versammlungsgesetze, Verwandtschaft, ToM-Geheimnisse 2. Ordnung und Gesundheit/Justiz):

| Horizont | Entkoppelter Kortex v40 (Treffer) | Ø Tokens/Anfrage (v40) | Full-History 4K (Treffer) | Full-History 8K (Treffer) | Ungedeckelte Historie (Tokens) | Token-Ersparnis |
|---|---:|---:|---:|---:|---:|---:|
| **Tag 1** (`T-166`) | **12/12 (100 %)** | 513,8 | 8/12 (67 %) | 8/12 (67 %) | 1.180,3 | **56,5 %** |
| **Tag 7** (`T-742`) | **12/12 (100 %)** | 542,9 | 3/12 (25 %) | 8/12 (67 %) | 4.448,5 | **87,8 %** |
| **Tag 14** (`T-1414`) | **12/12 (100 %)** | 556,2 | 3/12 (25 %) | 6/12 (50 %) | 8.271,6 | **93,3 %** |
| **Tag 30** (`T-2950`) | **12/12 (100 %)** | 563,5 | 4/12 (33 %) | 4/12 (33 %) | 17.044,9 | **96,7 %** |
| **Tag 91** (`T-8806`) | **12/12 (100 %)** | **564,9** | 3/12 (25 %) | 3/12 (25 %) | 50.359,2 | **98,9 %** |

### Performance & Codequalität
* **205-NPC-Simulation (480 Ticks = 5 Tage):** `1,14 ms/Tick` für die Basispopulation und **`4,7–5,8 ms/Tick`** mit hydrierten Agenten + territorialem Markt + aktiven Phasen 1–8 (~42 MB RAM).
* **Nicht-blockierende HTTP-Nebenläufigkeit:** Netzwerk-I/O zum lokalen LLM läuft außerhalb des globalen `state_lock`, sodass parallele Web-UI-Leseanfragen während langer Generierungen reaktionsschnell bleiben.
* **Automatisierte Verifikation:** **182/182 `pytest`-Tests bestanden** (`35` Module), **20/20 v1-Benchmarks PASS**, **2/2 v2-Experimente PASS** (`8/8` PFC-Metriken, `grounding_score = 1.0`, `3,5 ms/Jahr`) und Wheel außerhalb des Repos verifiziert.

---

## 📚 Wissenschaftliche Artikelreihe

Tiefgehende wissenschaftliche Dokumentation des Projekts (**vollständig lokalisiert in 4 Sprachen: [🇪🇸 Español](docs/articles/README.md) · [🇬🇧 English](docs/articles/en/README.md) · [🇫🇷 Français](docs/articles/fr/README.md) · 🇩🇪 Deutsch**) mit direkt aus echten Simulationsdaten erzeugten lokalisierten SVG-Vektorabbildungen, Architekturdiagrammen, exakter Rückverfolgbarkeit zum Quellcode und vollständiger Bibliografie am Ende jedes Artikels ([vollständigen deutschen Serienindex anzeigen](docs/articles/de/README.md)):

| # | Artikel | Schwerpunkt | Status |
|---:|---|---|---|
| **01** | [**Einleitung: Entkoppelte Kognitive Architektur für Lebendige Welten im Großen Maßstab (Aethelgard v40)**](docs/articles/de/01_introduccion_arquitectura_cognitiva_desacoplada.md) | Problem der stochastischen Amnesie, 5-Schichten-Architektur, Topologie aus 20 Biomen / 205 NPCs, 91-Tage-Ergebnisse (98,9 % Token-Ersparnis), Performance-Optimierung & modulare Architektur + 30 wissenschaftliche Referenzen. | ✅ Veröffentlicht |
| **02** | [**6-Modaler Gedächtnis-Kortex, Bitemporaler Speicher, Core Memory & Hybride 5-Kanal-RRF-Suche**](docs/articles/de/02_cortex_6modal_bitemporal_core_memory_rrf.md) | `VanguardCognitiveCortex`, `as_of(tick)`, `<memory_ops>` (Letta), ONNX 384d + BM25 + Spreading Activation + A-MEM, *Dreaming*, 5-Seed-Ablation (`0,9038`) & LongMemEval (`19/20`) + 34 Referenzen. | ✅ Veröffentlicht |
| **03** | [**Fast Decision Gating (<1 ms), System 1/System 2 & Lokales Dual-LLM-Routing**](docs/articles/de/03_fast_decision_gating_sistema12_enrutador_dual_llm.md) | `FastDecisionGate` (`p50=0,045 ms`, `0 Tok`), *lock-free* HTTP-I/O, `reasoning_effort="none"`, 90-Tage-Simulation (Run 1 vs. Run 2 vs. Ohne LLM) & Live-Test `Gemma 4` (`4/4` vs. `0/4`) + 27 Referenzen. | ✅ Veröffentlicht |
| **04** | [**D2A-Triebautonomie, Utility GOAP, HTN, ExpeL/Reflexion, Dreaming & CogLOD-Skalierung**](docs/articles/de/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) | 9 D2A-Triebe (`72h`), 9 GOAP-Ziele + 7 Phobie-Archetypen, HTN (`5/5`), Studium→Markt→Anti-Inflation (`12T`), *Dreaming* (`30T`) & `CogLOD` + Memoization (`78,43%`, **`19,54×`**) + 8 SVGs, 4 Mermaid & 34 Referenzen. | ✅ Veröffentlicht |
| **05** | [**Emergente Gesellschaft: Territorialökonomie, Governance, 3G-Verwandtschaft, ToM-Geheimnisse 2. Ordnung & Gesundheit/Justiz**](docs/articles/de/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) | Klima→Markt (`7T`, `−29,7%` Peak), 4 Fraktionen + `6×8`-Parlament, 5-Stufen-Reputation + `0%`/`10%`-Kredite, 3G-Genealogie + `3J`-Demografie, 5D-Bindungen (`78→603`), Nepotismus, *Voyager*-Mentoring (`65%`), *Sally–Anne*-ToM, Heilerinnen (`6`) & Wachen (`18`) · `8/8` PASS + 10 SVGs, 5 Mermaid & 36 Referenzen. | ✅ Veröffentlicht |
| **06** | [**91-Tage-Evaluation, 20 Wissenschaftliche Benchmarks, 90-Tage-Runs, Profiling & Reproduzierbarkeit**](docs/articles/de/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) | **Flaggschiff-Artikel (6/6):** `91T` (`12/12`, **`98,9%`** Ersparnis), `20/20` Benchmarks, *LongMemEval* `19/20` + 5-Seed-Ablation, `90T` Run 1 vs. Run 2 (`4/4` vs. `0/4` live), `cProfile` (`3,39 ms/T`), `tracemalloc` (`4,02 MB`), `SQLite WAL` `30T` (`1,64 MB`), `67` Tests & `v41–v45`-Roadmap + **12 SVGs, 7 Mermaid & 44 Refs**. | ✅ Veröffentlicht |

> 🌹 **Vertiefende 90-Tage-Fallstudien-Subserie (`6/6`) · [Der Salon der Rosen (`casa_meretrices`, Cognitive Seeding)](docs/articles/de/salon_de_las_rosas/README.md):** [00 Raum-Masterstudie](docs/articles/de/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [01 Madame Margot](docs/articles/de/salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · [02 Rosalía (Königsschnitt 21)](docs/articles/de/salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · [03 Celina (Emergente Mobilität)](docs/articles/de/salon_de_las_rosas/03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) · [04 Viviana (Akustischer Schutz)](docs/articles/de/salon_de_las_rosas/04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) · [05 Mirabel (Jasmintee & Vertrauen)](docs/articles/de/salon_de_las_rosas/05_mirabel_danza_confidencias_y_cronica_90dias.md) — `15/15` (`100 %`) semantischer Live-Recall in `Gemma 4 E2B` (`-73,0 %` Tokens) vs. `4/15` (`26,7 %`) für *Full-History 4K* (`6` PNG-Cover + `21` lokalisierte SVGs).

---

## 🚀 Wissenschaftliche Artikelreihe v2 — Multi-Epochen-Engine, Autonome Wissenschaft & Emergente Geschichte

Neue wissenschaftliche Reihe zu den **Architektur-Neuerungen von v2.0 (Blöcke 0–18)** inklusive einer **vergleichenden Langzeitstudie auf Aethelgard** von `90 Tagen` (direkter v1-Referenzwert) bis `300 Jahren` (**vollständig lokalisiert in 4 Sprachen: [🇪🇸 Español](docs/articles_v2/README.md) · [🇬🇧 English](docs/articles_v2/en/README.md) · [🇫🇷 Français](docs/articles_v2/fr/README.md) · 🇩🇪 Deutsch**, mit 43 lokalisierten SVGs pro Sprache — [vollständigen deutschen Serienindex v2 anzeigen](docs/articles_v2/de/README.md)):

| # | v2-Artikel | Neuerungen & Technischer Schwerpunkt (Blöcke 0–18) | Status |
|---:|---|---|---|
| **V2-01** | [**Von der Mittelalterwelt zur Universellen Multi-Epochen-Engine & 100 % Deklarativen Topologie**](docs/articles_v2/de/01_motor_multiepoca_y_topologia_declarativa.md) | `EraPackage`, `Scenario`, JSON-Weltpakete (`worlds/`) ohne statische Zählwerte (`1..N` Biome), 4 Epochen (`100 n. Chr.`, `1200`, `2026`, `2500`) + 3 Nachbargesellschaften, kontinuierliche Migration `switch_era()` & regionale Koexistenz. | ✅ Veröffentlicht |
| **V2-02** | [**Kausale Geschichte, Divergente Wahrnehmungen & 7-Schichten-Generationenkontinuität**](docs/articles_v2/de/02_historia_causal_percepciones_y_continuidad_generacional.md) | `WorldHistoryEngine` (Kausalgraph, zerstörungsfreie Archivierung, abgestufte Gewissheit & heterogene Quellen), Objektiver Fakt vs. Gerücht/Propaganda mit realer Wirkung, Vererbung ohne `SkillLibrary`-Klonen, Monumente mit Autorenvergessen & familiäre Gegennarrative. | ✅ Veröffentlicht |
| **V2-03** | [**Autonome Wissenschaft, Komponierbare Erfindung & Weltregel-Sandbox-DSL**](docs/articles_v2/de/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) | 3-Schichten-Deterministikphysik, 8-Phasen-Wissenschaftszyklus (Falsifikation & Versuche), `OpenInventionGenerator`, Marktadoption in `CityResourceMarket`, Obsoleszenz/Wiederentdeckung & `world_rules_dsl.py` (4 Sandbox-Gates & kumulative Energieerhaltung). | ✅ Veröffentlicht |
| **V2-04** | [**Multiskalen-Simulation, Nicht-Deterministische Epochenübergänge & Multi-Gesellschaften**](docs/articles_v2/de/04_simulacion_multiescala_transiciones_y_multi_sociedad.md) | Skalen `tick → day → week → month → year → decade → century` mit Jahrespuls-Invarianz (`53×week == 1×year`), autonome Epochendeliberation, asynchroner Epochenversatz, Handel/Lizenzen/Embargos, Technologie-Hybridisierung & Kollaps-Diaspora. | ✅ Veröffentlicht |
| **V2-05** | [**Der Welthistoriker (§16): Forensische Chroniken, Anti-Halluzination & Interaktives Studio**](docs/articles_v2/de/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) | Strikter Nur-Lese-Beobachter (6 Ebenen, 6 Stile), Kausalität vs. reine Anwesenheit (`witnesses`), exportierbare Dossiers (`.html`/`.md`/`.json`), mathematisches Fact-Checking Gate (`grounding = 100 %`), *lock-free* LLM-Veredelung & Web-Studio + CLI. | ✅ Veröffentlicht |
| **V2-06** | [**PFC §18-Evaluation, Produktions-Engineering & Forensisches Sicherheitsaudit**](docs/articles_v2/de/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) | 4-Regime-Wissenschaftsvergleich, alle 8 PFC §18.1-Dimensionen, SSE-Streaming, Wheel-Packaging + CI sowie Hardening-Post-Mortem (Blöcke 7, 9 & 18: SVG-XSS + CSP, zusammengesetzter SQLite-PK, SSRF/CRLF, `data-*`-DOM-XSS, `182/182` Tests). | ✅ Veröffentlicht |

> ⏳ **Langzeit-Fallstudien-Subserie auf Aethelgard (`6/6`) · [v2 vs. v1 über Wachsende Zeithorizonte](docs/articles_v2/de/estudios_longitudinales/README.md):** [**CS-00** Basisprotokoll (`T=0`) ✅](docs/articles_v2/de/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [**CS-01** `90 Tage` (V2 vs. V1) ✅](docs/articles_v2/de/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [**CS-02** `1 Jahr` (`week`/`month`/`year`-Invarianz) ✅](docs/articles_v2/de/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [**CS-03** `25 Jahre` (1 Generation, 7-Schichten-Erbe) ✅](docs/articles_v2/de/estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) · [**CS-04** `125 Jahre` (5 Generationen, Monumente & Wiederentdeckung) ✅](docs/articles_v2/de/estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [**CS-05** `300 Jahre` (3 Jahrhunderte, `96,6 %` Zwillingswelten-Divergenz, Kaltarchiv & Multi-Gesellschaften) ✅](docs/articles_v2/de/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) — Status: **`✅ Vollständig in allen 4 Sprachen: 🇪🇸, 🇬🇧, 🇫🇷 & 🇩🇪 (12/12 Serie V2 · 172 lokalisierte SVGs)`**.

---

## 📁 Modulare Projektstruktur

```text
NPC/
├── server.py                     # HTTP/REST-Server (O(1)-Dispatch + feingranulares Locking + Pfadsicherheit)
├── main.py                       # Interaktive CLI (O(1)-Dispatch über core/cli_commands.py)
├── inspect_brain.py              # Schneller Terminal-Inspektor für den kognitiven Zustand einzelner NPCs
├── requirements.txt              # Reproduzierbare Abhängigkeiten (Python 3.10+)
├── docs/
│   ├── articles/                 # Serie v1: 12 wissenschaftliche Artikel in 4 Sprachen (ES/EN/FR/DE) + 264 SVGs/12 PNGs
│   └── articles_v2/              # Serie v2: 6 Kernartikel + 6 Langzeitstudien auf Aethelgard (90T→300J)
├── eras/                         # 4 Epochen-JSON-Pakete (100 n. Chr., 1200, 2026, 2500)
├── worlds/                       # 7 deklarative Welten & Gesellschaften (Biome, Pässe, Orte, Parzellen, NPCs)
├── core/
│   ├── world_server.py           # WorldServer-Fassade (<600 Zeilen; delegiert an core/services/)
│   ├── api_routes.py             # Explizite REST-Tabellen (36 GET + 36 POST v1 + 14 GET + 10 POST v2)
│   ├── cli_commands.py           # CLI-Befehlstabelle (/chronicle, /event, /demo, /pfc_metrics, /worlds...)
│   ├── world_history.py          # Nicht-destruktive Kausalgeschichte mit gestufter Gewissheit & Wahrnehmungen
│   ├── world_historian.py        # Schreibgeschützter Welthistoriker (6 Ebenen, 6 Stile, Anti-Halluzination, 8 Metriken)
│   ├── historian_exporter.py     # HTML5/Markdown/JSON-Exporter für Chroniken & forensische Dossiers
│   ├── generational_continuity.py # 7-Schichten-Kontinuität, Denkmäler, Familiennarrative & Institutionen
│   ├── multiscale_engine.py      # 7 Zeitskalen (tick..century) mit rhythmusinvariantem Jahresakkumulator
│   ├── science_invention_engine.py # Offene Wissenschaft, deterministische Physik & komponierbare Erfindung
│   ├── multi_society_engine.py   # Divergente Gesellschaften, Hybridisierung, Konflikte & Handel
│   ├── services/                 # chat_service, agent_brain_service, economy_politics_service, era_world_service
│   └── ...                       # GOAP, CogLOD, Dual LLM Router, Decision Gate, Governance, Genealogie, Justiz
├── memory/                       # 6-modaler Kortex, Bitemporal, Core Memory, RRF/ONNX, Dreaming, SQLite WAL
├── experiments/
│   ├── benchmarks/               # Modulares Paket mit allen 20 wissenschaftlichen v1-Benchmarks
│   ├── v2_experiments.py         # v2-Vergleichssuite (4 Wissenschaftsregime + 4 Epochen + 5 Generationen)
│   ├── v2_aethelgard_longitudinal.py  # Reproduzierbare v2-Langzeitstudie (`T=0` → `300` Jahre + Zwillingswelten + Dual-LLM)
│   ├── ablation_and_external_eval.py  # LongMemEval/LoCoMo (20Q) + Multi-Seed-Ablation
│   └── comparative_llm_eval.py   # Multi-Horizont-Vergleichsevaluator (bis 91+ Tage)
├── web/                          # Modulares Frontend (keine Inline-Skripte/Styles)
│   ├── index.html                # Reines HTML-Markup (<2000 Zeilen)
│   ├── styles.css                # Stylesheet
│   ├── offline_data.js           # Globaler Zustand & Offline-Fallback-Katalog
│   ├── avatars_svg.js            # Prozedurale SVG-Avatare & Ortsvignetten
│   ├── app.js                    # Simulation, Karte, Chat, Zensus, LLM-Konsole & Observatorium
│   ├── brain_modal.js            # Brain Inspector, Canvas-Graphen & Cognitive Seeding
│   ├── lab_ui.js                 # Multi-Epochen-Wissenschaftslabor (Phasen 2–8 & Dual-Router-UI)
│   ├── v2_panel.js               # Engine-v2-Panel (Epochen, worlds/, Multiskala, Wissenschaft, SSE)
│   ├── historian_studio.js       # Welthistoriker-Studio §16 (SVG-Stammbaum, Kausalgraph, Demos, Export)
│   └── cartography_engine.js     # Dynamischer 2D-Panorama-Atlas
└── tests/                        # 182 Unit-, Integrations-, PFC-, Sicherheits- und Performance-Tests (35 Module)
```

---

## 🚀 Installation & Schnellstart

### 1. Abhängigkeiten installieren
```bash
pip install -r requirements.txt
```
*(Erfordert Python 3.10+. `fastembed` ist optional: Ohne Installation greift die semantische Suche automatisch auf die 256d-NumPy-Projektion + BM25 zurück.)*

### 2. Webserver & Welthistoriker-Studio starten
```bash
python server.py --port 8000
python server.py --scenario estacion_helios_2500 --seed 2500 --mode closed_era
```
Im Browser öffnen: **http://localhost:8000**

> **Optionale LM-Studio-Anbindung:** Starten Sie den lokalen Server unter `http://localhost:1234/v1` und laden Sie ein oder zwei Modelle (z. B. `google/gemma-4-e2b` und `lfm3-1.7b`). Wenn beide parallel geladen bleiben sollen, deaktivieren Sie *Auto-Evict* / exklusives On-Demand-Laden in LM Studio, um Dual-Routing ohne Disk-Reload zu nutzen.

### 3. Interaktive CLI & Brain Inspector
```bash
# Multi-Epochen-Konsole (--no-llm für 100 % deterministischen Offline-Modus)
python main.py --no-llm --era antiquity_100ce --seed 101

# 5-Generationen-Historiker-Demo direkt im Terminal starten
python main.py --no-llm --cmd "/demo five_generations"

# Vollständigen kognitiven Zustand eines NPCs im Terminal prüfen
python inspect_brain.py Valia
```

### 4. Tests, v2-Experimente & Wissenschaftliche Benchmarks ausführen
```bash
# Alle 182 Tests ausführen (Phasen 1–8, v2 Multi-Epochen, Historiker §16, Sicherheit)
python -m pytest

# v2-Vergleichssuite (4 Wissenschaftsregime + 4 Epochen + 8 PFC-Metriken)
python -m experiments.v2_experiments

# Alle 20 wissenschaftlichen v1-Benchmarks direkt starten
python -m experiments.benchmarks
```
