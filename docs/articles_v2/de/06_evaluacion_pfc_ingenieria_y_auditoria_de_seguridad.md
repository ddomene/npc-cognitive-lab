# V2-06 · PFC §18-Evaluation, Produktions-Engineering und Forensisches Sicherheitsaudit

> **Wissenschaftliche Artikelreihe NPC Cognitive Lab V2 — Teil I (Architektur & Grundlagen · Abschluss `6/6`)**  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🇬🇧 English](../en/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🇫🇷 Français](../fr/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · 🇩🇪 **Deutsch**  
> **Dokument:** `V2-06` · **Status:** ✅ Veröffentlicht · **Evaluierte Engine:** `NPC Cognitive Lab v2.0.0` (Branch `v2`, `182/182` bestandene `pytest`-Tests)  
> **Empirischer Datensatz:** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`all_invariants_ok = true`, `seed=2026`, `twin_seed=7777`) · **CI:** [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml)

[⬅️ V2-05: Der Welthistoriker (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🏠 Index Serie V2](README.md) · [▶️ CS-00: Basisprotokoll (T=0, 🇪🇸)](../estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [⏳ Teil II: Langzeitstudien (🇪🇸)](../estudios_longitudinales/README.md) · [📚 Haupt-README](../../../README.de.md)

---

![Titelbild V2-06: Multi-Regime-Evaluation, Produktions-Engineering und Defense in Depth](../images/v2_06_portada_evaluacion_y_seguridad.jpg)
*Redaktionelle Illustration V2-06: Computergestützte Zitadelle für Verifikation und Defense in Depth. Die vier Versuchskuppeln repräsentieren die vier verglichenen Wissenschaftsregime (`control`, `expressive_only`, `scientific_autonomous` und `mixed_society`), gekrönt von Multiparameter-Prüfringen nach PFC §18.1 und außen abgeschirmt gegen XSS-, SSRF-, Traversal- und Ressourcenerschöpfungs-Vektoren.*

---

## Zusammenfassung (*Executive Summary*)

Der Schritt von einem akademischen Prototyp autonomer Agenten zu einem reproduzierbaren, produktionstauglichen Forschungslabor verlangt die Lösung zweier gleichermaßen kritischer Ebenen: **empirisch nachzuweisen, dass das emergente Verhalten mehr ist als eine bloße narrative Fassade**, und **die gesamte Infrastruktur (HTTP, Nebenläufigkeit, SQLite-Persistenz, Packaging und Sicherheit) einem kompromisslosen forensischen Audit zu unterziehen**.

Dieser sechste und abschließende Artikel von Teil I der Wissenschaftlichen Serie V2 dokumentiert vollständig die vier tragenden Säulen von **NPC Cognitive Lab v2.0.0**:

1. **Kontrollierte experimentelle Evaluation von 4 Wissenschaftsregimen (PFC §18):** In einem kontrollierten 5-Tage-Lauf (`pdf1_four_regime_science_comparison`) produziert `expressive_only` zwar `12` dekorative Textideen, jedoch **`0` valide Technologien, `0` Materialien und `0` Marktprodukte (`0,0 %` Validität)**; im Gegensatz dazu falsifizieren `scientific_autonomous` und `mixed_society` `10–11` Hypothesen durch `20–22` Physikversuche, validieren **`8–10` Technologien (`100 %` funktionale Validität)**, erreichen `20` Nutzer und entwickeln das Physikmodell von `v1.0.0` auf `v1.2.0` weiter.
2. **Langzeitvalidierung aller 8 PFC §18.1-Dimensionen (`90 Tage` → `300 Jahre`):** In Aethelgard (`CS-05`, Jahr `1500`) erreicht die Engine **`3.100` rückverfolgbare Ereignisse** (`1.200` RAM + `1.900` archiviert), **`1.649` Kausalkanten mit `0` gebrochenen Verknüpfungen**, **`0` biografische Widersprüche** über alle `5` Horizonte, `795` Nachlässe bei `0` automatischem `SkillLibrary`-Klonen, `100 %` Historiker-*Grounding* (`14/14` Live-Chroniken mit `command-a`) und einen Arbeitsspeicher-Peak von **`13,91 MB`**.
3. **CI-verifiziertes Produktions-Engineering:** strikte Einhaltung aller `4` Zeilenbudgets (`world_server.py 569/600`, `server.py 259/260`, `main.py 175/180`, `web/index.html 1.948/2.000`), begrenztes **Server-Sent-Events**-Streaming (`MAX_CONCURRENT_SSE = 16`, HTTP `429`), 300-Jahre-SQLite-`WAL`-Persistenz in **`7.328 KB`** (`555,13 ms` Speichern / `226,65 ms` Laden), **Python `3.11–3.13`** CI-Matrix sowie automatische Verifikation eines **nicht-editierbaren *Wheels*** in einer isolierten `/tmp`-Umgebung.
4. **Forensisches Sicherheits-Post-Mortem (Blöcke 7, 9 und 18):** empirische Reproduktion und endgültige Behebung von **14 Schwachstellen und latenten Bugs in Block 18** (`2` Kritisch, `6` Hoch, `4` Mittel, `2` Niedrig) — darunter Reflected XSS in SVG-Endpunkten + CSP-*Sandbox*, `sqlite3.IntegrityError`-Absturz durch `31` Präfix-Kollisionen realer Namen, `19` DOM-XSS-Vektoren in `onclick`, SSRF-Bypasses (`::ffff:169.254.169.254`, Oktal, CRLF), Path Traversal in `world_loader.py` sowie Leck bei kumulativer Energieerhaltung in der DSL — dauerhaft abgesichert durch **`182/182` bestandene automatisierte Tests**.

---

## 1. Experimentelle Evaluation PFC §18: Vier Regime und Acht Dimensionen

### 1.1 Kontrollierter Vergleich der 4 Wissenschaftsregime (`pdf1_four_regime_science_comparison`)

Ein verbreiteter Einwand gegen LLM-basierte generative Welten (Park et al., 2023) lautet, dass Agenten wortreich über Erfindungen oder Experimente *sprechen* können, ohne dass physische, ökonomische oder echte empirische Falsifikationskonsequenzen eintreten (*narratives Theater*). Um diese Hypothese messbar zu widerlegen, führt [`experiments/v2_experiments.py`](../../../experiments/v2_experiments.py) ein vierarmiges Versuchssetup unter identischen Anfangsbedingungen (`5` simulierte Tage) aus, dessen offizielle Metriken in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`cross_cutting_v2_modules.science_4_regimes`) archiviert sind:

![Abb. 1: Empirischer Vergleich der 4 Wissenschaftsregime und Matrix der 8 PFC §18.1-Dimensionen](images/v2_06_fig01_comparativa_4_regimenes_y_8_dimensiones_pfc.svg)
*Abbildung 1: Panel A: exakte Resultate von `pdf1_four_regime_science_comparison` über alle 4 Regime (`control`, `expressive_only`, `scientific_autonomous`, `mixed_society`) mit klarer Trennung zwischen dekorativer Textgenerierung (`12` Ideen, `0` Technologien) und echter physikalischer Falsifikation (`10–11` falsifizierte Hypothesen, `8–10` zu `100 %` valide Technologien). Panel B: die 8 formalen PFC §18.1-Dimensionen gemessen bei 300 Jahren (`CS-05`, Jahr `1500`).*

| Versuchsmetrik (`5` simulierte Tage) | 1. `control` | 2. `expressive_only` | 3. `scientific_autonomous` | 4. `mixed_society` |
|---|---:|---:|---:|---:|
| **Expressive Ideen (rein dekorativer Text)** | `0` | **`12`** | `0` | `0` |
| **Gestartete formale Untersuchungen** | `0` | `0` | `8` | **`10`** |
| **Formulierte / falsifizierte Hypothesen (Popper)** | `0 / 0` | `0 / 0` | `16` / **`10`** | `20` / **`11`** |
| **Ausgeführte Physikversuche (`trials_count`)** | `0` | `0` | **`22`** | `20` |
| **Validierte emergente Materialien** | `0` | `0` | `6` | **`9`** |
| **Validierte emergente Technologien** | `0` | `0` | `8` | **`10`** |
| **Funktionale Validitätsrate** | `0,0 %` | `0,0 %` | **`100,0 %`** | **`100,0 %`** |
| **Emergente Produkte in `CityResourceMarket`** | `0` | `0` | `8` | **`10`** |
| **Kumulierte Nutzer (`total_adopters`)** | `0` | `0` | **`20`** | **`20`** |
| **Verschiedene gelöste Probleme (`diversity`)** | `0` | `0` | `5` | **`7`** |
| **Aktive DSL-Regelmodifikatoren / Version** | `0` (`v1.0.0`) | `0` (`v1.0.0`) | `2` (**`v1.2.0`**) | `2` (**`v1.2.0`**) |
| **Ausführungszeit (`elapsed_ms`)** | `3.058,23 ms` | `1.871,83 ms` | `2.776,65 ms` | `2.307,55 ms` |

Aus den Daten ergeben sich unmittelbar zwei Schlüsse:

1. **Saubere statistische Trennung zwischen Rhetorik und operativer Wissenschaft:** Der Arm `expressive_only` erzeugt `12` narrative Behauptungen, aber `0` Materialwirkung, `0` handelbare Produkte und `0` Fortschritt des Physikmodells (`v1.0.0`).
2. **Vorteil sozialer Vielfalt (`mixed_society` vs. `scientific_autonomous`):** Die Kombination autonomer Forscher mit heterogenen Produktions- und Gesellschaftsrollen erhöht validierte Technologien um `+25 %` (`8 → 10`), emergente Materialien um `+50 %` (`6 → 9`) und die Vielfalt gelöster Probleme um `+40 %` (`5 → 7`) bei kürzerer Wandzeit (`2,31 s` vs. `2,78 s`), unter Wahrung von `100 %` wissenschaftlicher Kalibrierung und echter empirischer Falsifikation (`55 %` verworfene Hypothesen in `mixed_society` und `62,5 %` in `scientific_autonomous` im Einklang mit Poppers Falsifikationismus; Popper, 1959).

### 1.2 Konsolidierte Langzeitmatrix der 8 PFC §18.1-Dimensionen (`90 Tage` → `300 Jahre`)

Über das Kurzzeitexperiment hinaus auditiert `WorldHistorian.compute_pfc_history_metrics()` die **8 formalen Qualitätsdimensionen der Geschichte** (PFC §18.1) über alle fünf Horizonte Aethelgards (`horizons_summary` im offiziellen Datensatz):

| Dimension PFC §18.1 | `CS-01` (90T · 1200) | `CS-02` (1J · 1201) | `CS-03` (25J · 1225) | `CS-04` (125J · 1325) | `CS-05` (300J · 1500) | Invariante |
|---|---:|---:|---:|---:|---:|---|
| **1. Kausale Nachvollziehbarkeit** (Er. / Kanten / gebr.) | `20` / `6` / `0` | `11` / `0` / `0` | `173` / `60` / `0` | `1.153` / `582` / `0` | **`3.100`** (`1.900` Arch.) / `1.649` / `0` | ✅ `0` gebrochen |
| **2. Biografische Kohärenz** (Widersprüche) | `0` | `0` | `0` | `0` | `0` | ✅ `0/5` |
| **3. Generationenkontinuität** (Nachl. / 0 Klon) | `0` / ✔ | `0` / ✔ | `47` / ✔ | `313` / ✔ | **`795`** / ✔ | ✅ `0` Klonen |
| **4. Kultur & Institutionen** (Monum. / Narrative) | `1` / `1` | `0` / `0` | `1` / `1` | `6` / `5` | **`12`** / **`12`** | ✅ Lebende Divergenz |
| **5. Verlust & Wiederentdeckung** (verg. Aut. / Wiederentd.) | `0` / `0` | `0` / `0` | `0` / `0` | `4` / **`1`** | **`10`** / `0` | ✅ Realist. Vergessen |
| **6. Historische Vielfalt** (Typen / Quellen) | `8` / `11` | `4` / `7` | `15` / `18` | **`17`** / **`18`** | `15` / `15` | ✅ Mehrquellen |
| **7. Historiker-Treue** (Grounding) | `1,00` (`6/6` live) | `1,00` | `1,00` (`3/3` live) | `1,00` (`2/2` live) | `1,00` (`3/3` live) | ✅ `14/14` PASS |
| **8. Leistung & Skalierung** (Wall-Time / RAM-Peak) | `79,72 s` | `0,16 s` | `19,99 s` | `18,96 s` | `17,57 s` / **`13,91 MB`** | ✅ `< 14 MB` RAM |

*(Hinweis: Die Gesamtwandzeiten von `CS-01`, `CS-03`, `CS-04` und `CS-05` schließen die Live-Runden gegen FreeLLMAPI ein — in `CS-01` `6` Chroniken plus Dual-Dialoge bei `9,48 ms` reiner Kompression; die reine 300-Jahre-Kompression in `CS-05` benötigte `15,61 s` unter `tracemalloc` — `52,05 ms/Jahr` — und `3,65 s` ohne Profiler in der Zwillingswelt — `12,18 ms/Jahr` — bei nachhaltig `260` aktiven NPCs.)*

---

## 2. Produktions-Engineering: Zeilenbudgets, SSE, 300-Jahre-SQLite und Multi-Version-CI

Die Robustheit eines Langzeitsimulators hängt gleichermaßen von seinen kognitiven Algorithmen wie von seiner operativen Architektur ab. Abbildung 2 fasst die vier in Version `2.0.0` konsolidierten Produktionssäulen zusammen.

![Abb. 2: Produktions-Engineering — Zeilenbudgets, SSE, 300-Jahre-SQLite und CI-Wheel](images/v2_06_fig02_arquitectura_produccion_sse_sqlite_ci.svg)
*Abbildung 2: Vier verifizierte operative Säulen von `NPC Cognitive Lab v2.0.0`: (1) strikte Zeilenbudgets in 4 Schlüsseldateien, (2) begrenztes SSE-Streaming und lock-free Nebenläufigkeit, (3) 300-Jahre-SQLite-WAL-Benchmark mit `0` Zustandsverlust sowie (4) Multi-Version-CI-Pipeline Python `3.11–3.13` mit nicht-editierbarer Wheel-Prüfung.*

### 2.1 Modularitätsdisziplin und Strikte Zeilenbudgets

Um ein Zurückfallen in unwartbare Monolithen zu verhindern, erzwingt das Repository harte Zeilengrenzen, die automatisiert geprüft werden ([`tests/test_bloque17_product_polish.py`](../../../tests/test_bloque17_product_polish.py), `test_p6_http_security_headers_and_budgets`):

| Orchestrator-Datei | Aktuelle Zeilen | Zulässiges Limit | Reserve | Angewandtes Delegationsmuster |
|---|---:|---:|---:|---|
| [`core/world_server.py`](../../../core/world_server.py) | **`569`** | `600` | `31` Zeilen (`94,8 %`) | Dienste ausgelagert in `core/services/era_world_service.py`, `world_historian.py`, `multiscale_engine.py`, `multi_society_engine.py` |
| [`server.py`](../../../server.py) | **`259`** | `260` | `1` Zeile (`99,6 %`) | Deklarative Routentabellen (`GET_*_ROUTES`, `POST_*_ROUTES`) & SSE ausgelagert in [`core/api_routes.py`](../../../core/api_routes.py) (`1.703` Zeilen) |
| [`main.py`](../../../main.py) | **`175`** | `180` | `5` Zeilen (`97,2 %`) | CLI-Befehle (`/chronicle`, `/event`, `/demo`, `/timeskip`, `/science` usw.) delegiert an [`core/cli_commands.py`](../../../core/cli_commands.py) |
| [`web/index.html`](../../../web/index.html) | **`1.948`** | `2.000` | `52` Zeilen (`97,4 %`) | Modulare Frontend-Logik getrennt in `web/app.js`, `web/historian_studio.js`, `web/cartography_engine.js`, `web/v2_panel.js`, `web/brain_modal.js`, `web/lab_ui.js` |

### 2.2 Server-Sent-Events-Streaming (`GET /api/v2/stream`) und Nebenläufigkeitskontrolle

Das Echtzeit-Observabilitäts-Panel nutzt den Push-Stream **`GET /api/v2/stream`** (`Content-Type: text/event-stream; charset=utf-8`), implementiert in [`core/api_routes.py`](../../../core/api_routes.py#L765-L806) nach dem WHATWG-Server-Sent-Events-Standard mit expliziten Produktions-Schutzmechanismen:

- **Schutz vor Thread-Erschöpfung (DoS):** Ein `threading.BoundedSemaphore(MAX_CONCURRENT_SSE)` mit Kapazität **`16`** (`MAX_CONCURRENT_SSE = 16`, Zeile 33) weist überschüssige Verbindungen mit **HTTP `429 Too Many Requests`** ab, ohne den Server zu blockieren, und garantiert die Freigabe im `finally`-Block bei `BrokenPipeError`, `ConnectionResetError` oder geregeltem Abbruch über `max_events`.
- **Leseisolation pro Puls:** Jedes `v2_state`-Ereignis belegt `state_lock` ausschließlich während des Zusammenbaus des JSON-Snapshots (`build_v2_stream_event`, `<1 ms`) und gibt es unmittelbar vor dem Socket-Schreiben und Schlafen (`interval_ms` `50–30.000 ms`) wieder frei.
- **Konfigurierbares CORS und deterministischer Abschluss:** Respektiert `NPC_CORS_ORIGIN` (beseitigt das starre `*`) und setzt `Connection: close` samt `handler.close_connection = True`, sobald `max_events > 0` für Tests und programmatische Sonden gesetzt ist.
- **Payload-Limit und *thread-sicherer* LLM-Client:** Jeder `POST` durchläuft `parse_json_request_body()` mit Deckel **`MAX_HTTP_BODY_BYTES = 2 MB`** (HTTP `413` bei Überschreitung), während [`core/llm_client.py`](../../../core/llm_client.py#L108) Konfiguration, Telemetrie und Dual-Router (`command-a` primär + `command-r7b` schnell) mit einem internen `threading.RLock()` absichert, Geheimnisse redigiert (`"has_api_key": bool(self.api_key)`), `<think>...</think>`-Blöcke entfernt sowie höfliches Pacing und Backoff bei `HTTP 429` unter Beachtung von `retryAtMs` (gedeckelt auf `65 s`) implementiert. Im vollständigen Langzeitlauf erzielte dieser Client **`24/26` (`92,31 %`) erfolgreiche Aufrufe bei `73,6 tok/s`** und `0` exponierten Zugangsdaten.

### 2.3 SQLite-`WAL`-Persistenz über 300 Jahre (`CS-05` Round-Trip)

Das Subsystem [`memory/persistence.py`](../../../memory/persistence.py) läuft im Modus `PRAGMA journal_mode=WAL` mit `PRAGMA foreign_keys=ON` und zusammengesetzten Primärschlüsseln `(agent_name, id)` in `cortex_memories` und `bitemporal_facts`. Die Round-Trip-Probe auf der dreihundertjährigen Welt `CS-05` (`sqlite_300y_probe`) ergab:

| Persistenzmetrik (`CS-05`, Jahr `1500`) | Gemessener Wert | Verifizierte Garantie |
|---|---:|---|
| **Dateigröße der SQLite-Datenbank** | **`7.328,0 KB`** (`7,16 MB`) | Kompakte Speicherung für volle 3 Jahrhunderte |
| **Speicherlatenz (`save_world`)** | **`555,13 ms`** | Vollständiges transaktionales Schreiben ohne Korruption |
| **Ladelatenz (`load_world`)** | **`226,65 ms`** | Wiederherstellung unter einer Viertelsekunde |
| **Erhaltene Ereignisse (aktiv + archiviert)** | **`3.100`** (`1.200 + 1.900`) | `100 %` von Kausalgraph und Kaltarchiv intakt |
| **Wiederhergestellte Bevölkerung & Ökonomie** | **`260` NPCs · Währung `MP`** | Vollständige Synchronisation von `city_market`, Kalender & Topologie (`invariant_ok = true`) |

### 2.4 Nicht-Editierbares *Wheel*-Packaging (`pyproject.toml`) und Multi-Version-CI

[`pyproject.toml`](../../../pyproject.toml) deklariert `npc-cognitive-lab` (`v2.0.0`, `requires-python >= 3.10`, minimale Kernabhängigkeit `numpy>=1.26.0`, optionale Extras `embeddings` und `dev`), stellt zwei installierbare *Entrypoints* bereit (`npc-lab-server = "server:run_server"` und `npc-lab-cli = "main:main"`) und bündelt explizit `core/data/*.json`, `web/*` und `worlds/*/*.json` via `setuptools.build_meta` (PEP 517/518/621).

Der Continuous-Integration-Workflow in [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml) durchläuft vier verkettete Phasen auf **Python `3.11`, `3.12` und `3.13`** (zusätzlich lokal verifiziert auf **Python `3.14.3`**):

```mermaid
flowchart LR
    S1["1. Python-Matrix<br/>ubuntu-latest<br/>3.11 · 3.12 · 3.13<br/>pip install -e .[dev]"] --> S2["2. CI-Regression<br/>25 pytest-Suiten<br/>Blöcke 0–18 + API/CLI<br/>+ Dual-Router"]
    S2 --> S3["3. v2-Experimente<br/>python -m<br/>experiments.v2_experiments<br/>4 Regime + Twins + DSL"]
    S3 --> S4["4. Wheel Nicht-Edit.<br/>venv /tmp/wheel_verify_venv<br/>pip install . (außerhalb Repo)<br/>web/ + ≥7 worlds + 8/8 PFC + 1,0"]
```

Phase 4 ist für verlässliches Deployment zentral: Sie legt eine frische virtuelle Umgebung unter `/tmp/wheel_verify_venv` an, führt `pip install .` (**nicht-editierbar** in `site-packages`) aus, wechselt das Arbeitsverzeichnis nach `/tmp`, um jede versehentliche Abhängigkeit vom lokalen Repo zu kappen, und prüft, dass `server`, `main`, `web/index.html`, `web/historian_studio.js`, mindestens `7` Pakete aus `worlds/`, alle `8/8` Dimensionen von `compute_pfc_history_metrics()` sowie `grounding_score == 1,0` vollständig eigenständig funktionieren.

---

## 3. Forensisches Sicherheits-Post-Mortem: Defense in Depth (Blöcke 7, 9 und 18)

Keine komplexe Software erreicht Produktionsreife ohne systematische adversariale Audits. Zwischen Block 7 und Block 18 durchlief das Projekt drei vollständige forensische Prüfzyklen aus AST-Analyse, Zeile-für-Zeile-Review, HTTP-Fuzzing mit Typ- und Null-Werten, Live-Injektionstests und Epochen-übergreifenden SQLite-Migrationstests.

![Defense-in-Depth-Architektur in 6 Ringen von NPC Cognitive Lab v2.0](images/v2_06_defensa_en_profundidad_y_ci.svg)
*Architekturschema V2-06: Defense-in-Depth-Modell in 6 konzentrischen Ringen (Saltzer & Schroeder, 1975), vom HTTP/CSP/DOM-Rand bis zur transaktionalen Integrität zusammengesetzter Primärschlüssel in SQLite und nicht-editierbarer CI-Prüfung.*

### 3.1 Entwicklung des Hardenings in den Blöcken 7 und 9 (Fundament)

Vor dem umfassenden Block-18-Audit legten zwei Härtungswellen das Sicherheitsfundament:

- **Block 7 ([`tests/test_bloque7_hardening_and_parity.py`](../../../tests/test_bloque7_hardening_and_parity.py)):** strikte Pfadisolierung von `/api/persistence/*` innerhalb von `data/` via `os.path.realpath` + `os.path.commonpath` ([`server.py`](../../../server.py#L53-L88)), erste Anti-SSRF-Barriere bei der LLM-Endpunktkonfiguration, Anti-DoS-Limit `MAX_HTTP_BODY_BYTES = 2 MB`, begrenzte LRU-Kompaktierung kognitiver Caches, Persistenz von Inventar und Phase-C-Bindungen in SQLite sowie Beseitigung mittelalterlicher Vokabel-Leaks in modernen/zukünftigen Epochen.
- **Block 9 ([`tests/test_bloque9_prerelease_v2.py`](../../../tests/test_bloque9_prerelease_v2.py)):** erschöpfendes HTTP-Fuzzing mit `null`-Payloads, unerwarteten Listen und falschen Typen über alle v1/v2-Routen mit **`0` HTTP-`500`-Fehlern**, fehlertolerante Extraktion strukturierten JSONs bei nachgestellter LLM-Prosa (*trailing prose*), initiales Packaging in `pyproject.toml`, Synchronisation von `/api/v2/world/reset` und erste Frontend-XSS-Bereinigung.

### 3.2 Technisches Post-Mortem von Block 18: 14 Reproduzierte und Behobene Befunde

Nach Abschluss aller PFC-Funktionalitäten (Blöcke 10–17) deckte ein tiefgehendes adversariales Audit **14 reale Befunde (`2` Kritisch, `6` Hoch, `4` Mittel und `2` Niedrig)** auf, die live reproduziert und vollständig in Block 18 samt eigener Testsuite [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py) (`546` Zeilen, `10` forensische Prüfungen — einschließlich des in `CS-05` entdeckten Regressionstests für den Modus `continuous` bei autonomer Epochendeliberation) behoben wurden.

![Abb. 3: Forensisches Post-Mortem des Sicherheits-Hardenings (Blöcke 7, 9 und 18)](images/v2_06_fig03_postmortem_hardening_bloques_7_9_18.svg)
*Abbildung 3: Schweregrad-Taxonomie der 14 Befunde aus Block 18 (`14/14` behoben) und Forensik-Matrix der reproduzierten Angriffsvektoren gegenüber ihren dauerhaften Mitigierungen in Code und Tests.*

#### Gehärteter HTTP-Inspektions- und Nebenläufigkeits-Trichter

```mermaid
flowchart TD
    REQ["Eingehende HTTP-Anfrage<br/>(GET / POST)"] --> B1{"POST: Größe <= 2 MB<br/>& gültiges JSON?"}
    B1 -- "Nein" --> E413["HTTP 400 / 413<br/>Sofortige Ablehnung"]
    B1 -- "Ja / GET" --> B2{"SVG-Endpunkt<br/>(/avatar, /location/image)?"}
    B2 -- "Ja" --> SVG["C1: _safe_svg_token(hash)<br/>+ CSP default-src 'none'; sandbox<br/>+ X-Content-Type-Options: nosniff"]
    B2 -- "Nein" --> B3{"LLM-URL oder Dateipfad<br/>(/llm/config, /persistence, loader)?"}
    B3 -- "Ja" --> SSRF["H2/H3: CRLF/Oktal/0.0.0.0 gesperrt<br/>IPv4-mapped IPv6 unwrap + DNS-Check<br/>commonpath(realpath) in worlds/ & data/"]
    B3 -- "Nein" --> B4{"SSE-Streaming<br/>(/api/v2/stream)?"}
    B4 -- "Ja" --> SSE["H6: BoundedSemaphore(16)<br/>HTTP 429 bei Überlast + NPC_CORS_ORIGIN"]
    B4 -- "Nein" --> B5{"LLM-I/O-Route<br/>(chat, /chronicle?use_llm)?"}
    B5 -- "Ja" --> UNL["H4/M1: Phase 1 Snapshot unter Lock<br/>Phase 2 ohne state_lock + LMBionicClient RLock"]
    B5 -- "Nein" --> LCK["LOCKED-Route mit state_lock<br/>+ Validatoren _parse_int/_parse_float"]
```

#### Kritischer Fall `C1` — Reflected XSS in SVG-Endpunkten (`CWE-79`)
- **Reproduzierter Vektor:** `GET /api/avatar?npc="><script>alert(1)</script><g x="` und `GET /api/location/image?id=...` lieferten HTTP `200` mit `Content-Type: image/svg+xml` und interpolierten den ungeschützten Parameter direkt in Attribute `id="grad_{name}_{seed}"` ohne CSP-Header.
- **Dauerhafte Behebung:** [`core/visual_assets.py`](../../../core/visual_assets.py#L30-L31) ersetzt jede Benutzereingabe-Interpolation in SVG-IDs durch `_safe_svg_token("grad"|"clip"|"bg"|"c", seed)` (strikt alphanumerischer Hash), und [`server.py`](../../../server.py#L134-L141) setzt in `_send_svg_response()` die strikte Richtlinie `Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; sandbox` zusammen mit `X-Content-Type-Options: nosniff` und `X-Frame-Options: SAMEORIGIN` auf allen Antworten (W3C CSP Level 3).

#### Kritischer Fall `C2` — `sqlite3.IntegrityError`-Absturz durch Präfix-Kollisionen Realer Namen
- **Entdeckte Ursache:** `VanguardCognitiveCortex` kürzte bei der ID-Erzeugung den Agentennamen auf `[:3]` (`mem_mir_bac_0001`) und `BiTemporalMemoryStore` auf `[:4]` (`fact_dra._0001`), während die SQLite-Tabellen `cortex_memories` und `bitemporal_facts` einen globalen `id TEXT PRIMARY KEY` nutzten. Ein Audit des realen Katalogs fand **`31` reale Kollisionsgruppen in Aethelgard** (`Mira`/`Mirabel`, `Silas`/`Silverio`/`Silvano`, `Dorian`/`Dorotea`, `Callum`/`Calixto`, `Tariq`/`Tarik` usw.) sowie `1` in `contemporary_2026` (`Dra. Elena Rivas`/`Dra. Nadia Benítez`). Zudem führte das Wiederherstellen von `_item_counter` mittels `COUNT(*)` nach früherem Pruning zu stillen Kollisionen.
- **Zerstörungsfreie Behebung:** automatische Schemamigration in [`memory/persistence.py`](../../../memory/persistence.py#L156-L255) auf **`PRIMARY KEY (agent_name, id)`** unter Erhalt aller bestehenden Datenbanken, deterministischer 6-Zeichen-Hash des vollen Namens bei neuen IDs und Wiederherstellung des tatsächlichen maximalen Ganzzahl-Suffixes beim Laden:

```mermaid
sequenceDiagram
    autonumber
    participant DB as "Legacy-SQLite (id TEXT PRIMARY KEY)"
    participant Mig as "persistence.py (_init_db)"
    participant Cortex as "CognitiveCortex / BiTemporal"

    Mig->>DB: PRAGMA table_info(cortex_memories) + bitemporal_facts
    alt Altes Schema (einfacher PK auf id)
        Mig->>DB: CREATE TABLE *_v2 (..., PRIMARY KEY (agent_name, id))
        Mig->>DB: INSERT OR IGNORE INTO *_v2 SELECT * FROM *
        Mig->>DB: DROP TABLE * + ALTER TABLE *_v2 RENAME TO *
    end
    Cortex->>Cortex: IDs mit stabilem 6-Zeichen-Hash des vollen Namens
    Cortex->>DB: save_world(Mira + Mirabel + 31 Kollisionsgruppen) → 0 IntegrityError
    Mig->>Cortex: load_world() → setzt _item_counter = max(echter_Ganzzahl_Suffix)
```

#### Vollständige Übersicht der Befunde Hoch (`H1–H6`), Mittel (`M1–M4`) und Niedrig (`L1–L2`)

| ID | CWE / Klasse | Vor Block 18 reproduzierte Schwachstelle / Bug | Verifizierte Behebung in Code & Tests |
|---|---|---|---|
| **`H1`** | `CWE-79` DOM-XSS | `19` `onclick="fn('${esc(val)}')"`-Handler in `web/*.js` brachen bei Apostrophen (`O'Brien`) und erlaubten JS-Ausführung (`');alert(1)//`); `brain_modal.js` injizierte ungeschütztes `innerHTML`; `historian_studio.js` kürzte nach dem Escaping | Vollständige Migration auf sichere HTML-`data-*`-Attribute (`this.dataset.*` / `this.getAttribute('data-eid')`), lückenloses Escaping mit `_bmEsc()` und Kürzen vor dem Escaping |
| **`H2`** | `CWE-918` / `CWE-113` | `_validate_llm_endpoint_url()` akzeptierte CRLF (`\r\n`), `0.0.0.0`, `[::]`, Fragmente `#`, IPv4-mapped IPv6 (`[::ffff:169.254.169.254]`), FQDN-Schlusspunkt (`metadata.google.internal.`), Dezimal-IP (`2852039166`) und Oktal-IP (`0177.0.0.1`) | Vollhärtung in [`core/api_routes.py`](../../../core/api_routes.py#L102-L179): Sperre für Steuerzeichen/Credentials/Fragmente, Ablehnung nicht-kanonischer Zahlen-IPs, Unwrap von `ip.ipv4_mapped`, Cloud-Metadaten-Sperre & DNS-Prüfung im Remote-Modus |
| **`H3`** | `CWE-22` Path Traversal | `load_world_package('../eras/future_2500')` las beliebige JSON-Dateien außerhalb von `worlds/` | Explizite Ablehnung von `/`, `\`, `..`, NUL & absoluten Pfaden + Prüfung `os.path.commonpath([realpath(cand), realpath(worlds_dir)])` in [`core/world_loader.py`](../../../core/world_loader.py#L179) |
| **`H4`** | Nebenläufigkeit / Bug | `WorldHistorian` rief `llm.generate_response()` auf (in `LMBionicClient` nicht existent) und `/api/v2/chronicle` hielt `state_lock` über die gesamte HTTP-Inferenz hinweg | Implementierung von [`LMBionicClient.generate_response()`](../../../core/llm_client.py#L504) + 2-Phasen-Entkopplung `polish_chronicle_unlocked()` in [`core/api_routes.py`](../../../core/api_routes.py#L565-L626) |
| **`H5`** | Zustandsintegrität | Laden eines `future_2500`-SQLite-Stands (`48×200`, `CS`, erweitertes Biom) auf mittelalterlichem Server beließ `MP`, `harina`/`trigo`, Kalender `96×365` und verlor dynamische Biome | Vollsynchronisation von `city_market`, `ticks_per_day`, `days_per_year` und `topology.to_dict()` beim Speichern & Laden in [`memory/persistence.py`](../../../memory/persistence.py) |
| **`H6`** | `CWE-400` DoS / CORS | `stream_v2_sse` sendete `Access-Control-Allow-Origin: *` unter Ignorierung von `NPC_CORS_ORIGIN` und erlaubte unbegrenzte parallele SSE-Verbindungen | Nutzung von `NPC_CORS_ORIGIN` + `BoundedSemaphore(16)` mit HTTP `429` und garantierter Freigabe in `finally` ([`core/api_routes.py`](../../../core/api_routes.py#L765-L806)) |
| **`M1`** | `CWE-362` Race Cond. | `_post_chat_say`/`_whisper` (`UNLOCKED`) lasen `ws.locations`/`ws.npcs` ohne Lock; `LMBionicClient` mutierte Metriken unsynchronisiert | Auflösung von *Defaults* unter `ws.state_lock` und internes `threading.RLock()` in [`core/llm_client.py`](../../../core/llm_client.py#L108) |
| **`M2`** | Validierung / DSL-Physik | Fehlerhafte Payloads erzeugten HTTP `500` in `/api/v2/rules/propose`; zwei gestapelte `1,08×`-Regeln auf Wirkungsgrad `0,88` ergaben `1,026 > 1,0`; `multiscale/advance` akzeptierte `bool` | Defensive Typ-/Endlichkeitsprüfung und kumulative Produktprüfung in [`core/world_rules_dsl.py`](../../../core/world_rules_dsl.py#L262) (`1,026 > 1,0` im `dsl_sandbox_audit` abgelehnt); Umstellung auf `_parse_int()` |
| **`M3`** | Multi-Epochen / Gate | `configure_demography` erzwang mittelalterliches Minimum `210`; `_YEAR_RE` übersah `"en 2999"`; `generate_biography("   ")` warf `IndexError` | Dynamische Untergrenze `max(10, len(self.npcs))`, erweitertes `_YEAR_RE` (blockiert `2999` im Adversarial-Test) und Schutz gegen Leerstrings |
| **`M4`** | Lokales CLI-DoS | `/timeskip 99999 century` hing den Prozess mit fast `10` Millionen Jahren auf; `"--5"` brach den Parser | Einheitliche Obergrenzen wie in der REST-API (`years <= 200`, `decades <= 20`) und sicheres Parsing in [`core/cli_commands.py`](../../../core/cli_commands.py) |
| **`L1–L2`** | Qualität / UI | `2` unerreichbare doppelte Zweige bei SVG-Kopfbedeckungen (`visual_assets.py`) und `11` verwaiste DOM-IDs in `web/*.js` | Kopfbedeckungen wiederhergestellt und DOM-Referenzen mit `web/index.html` (`hud-tick-counter`) synchronisiert |

---

## 4. Regressionssuite (`182/182` PASS) und Brücke zu Teil II

Das vollständige automatisierte Prüfnetz umfasst **`35` Testdateien unter `tests/`** mit **`182` bestandenen `pytest`-Fällen**:

- **`172` Tests im Hauptblock** (Blöcke `0–18`, Backend-Architektur, Modularisierung, v2-API/CLI, Dual-LLM-Router, Sicherheit und Regression).
- **`7` ONNX-/Semantik-Embedding-Tests** in eigenem Prozess ([`tests/test_phase2_research.py`](../../../tests/test_phase2_research.py)).
- **`3` ONNX-Tests für Gesundheit, Justiz und Evaluation** in eigenem Prozess ([`tests/test_phase8_health_justice_and_eval.py`](../../../tests/test_phase8_health_justice_and_eval.py)).

Mit diesem Artikel ist **Teil I — Architektur und Grundlagen von NPC Cognitive Lab v2 (`6/6`)** abgeschlossen und vollständig auditiert. Ab hier unterzieht **Teil II — Subserie der Langzeit-Fallstudien auf Aethelgard ([`CS-00` bis `CS-05` (🇪🇸)](../estudios_longitudinales/README.md))** exakt diese verifizierte Engine sechs eigenständigen Experimentalstudien (`T = 0`, `90 Tage` vs. Serie V1, `1 Jahr`, `25 Jahre`, `125 Jahre` und `300 Jahre` + Zwillingswelten) und untersucht eingehend die emergente demografische, ökonomische, wissenschaftliche und narrative Dynamik auf vollständigen empirischen Datensätzen.

---

## 5. Direkte Rückverfolgbarkeit zu Quellcode, CI und Testsuiten

| Bereich | Auditierte Dateien im Repository |
|---|---|
| **4-Regime-Evaluation & Langzeitbenchmark** | [`experiments/v2_experiments.py`](../../../experiments/v2_experiments.py) · [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) |
| **Formale Metriken PFC §18.1** | [`core/world_historian.py`](../../../core/world_historian.py#L1048-L1205) (`compute_pfc_history_metrics`) |
| **HTTP-Server, SVG-CSP & `data/`-Isolierung** | [`server.py`](../../../server.py) (`259/260` Zeilen) · [`core/visual_assets.py`](../../../core/visual_assets.py#L30-L31) |
| **Begrenztes SSE, SSRF/CRLF & Lock-Free-Routen** | [`core/api_routes.py`](../../../core/api_routes.py#L32-L179) · [`core/api_routes.py`](../../../core/api_routes.py#L765-L806) · [`core/world_loader.py`](../../../core/world_loader.py#L179) |
| **SQLite-WAL-Persistenz & Zusammengesetzter PK** | [`memory/persistence.py`](../../../memory/persistence.py#L93-L266) · [`memory/cognitive_cortex.py`](../../../memory/cognitive_cortex.py) · [`memory/bi_temporal.py`](../../../memory/bi_temporal.py) |
| **Dual-LLM-Client, `RLock` & Bearer-Schwärzung** | [`core/llm_client.py`](../../../core/llm_client.py#L90-L325) · [`core/llm_client.py`](../../../core/llm_client.py#L504-L570) |
| **Kumulative DSL-Energieerhaltung** | [`core/world_rules_dsl.py`](../../../core/world_rules_dsl.py#L205-L275) |
| **Wheel-Packaging & Multi-Version-CI** | [`pyproject.toml`](../../../pyproject.toml) · [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml) |
| **Hardening- & Abschlusssuiten (`B7`, `B9`, `B17`, `B18`)** | [`tests/test_bloque7_hardening_and_parity.py`](../../../tests/test_bloque7_hardening_and_parity.py) · [`tests/test_bloque9_prerelease_v2.py`](../../../tests/test_bloque9_prerelease_v2.py) · [`tests/test_bloque17_product_polish.py`](../../../tests/test_bloque17_product_polish.py) · [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py) |

---

## 6. Wissenschaftliche Referenzen, Sicherheitsstandards und Engineering

1. **Popper, K. R. (1959).** *The Logic of Scientific Discovery* (Empirischer Falsifikationismus als Abgrenzungskriterium). Hutchinson, London.
2. **Saltzer, J. H., & Schroeder, M. D. (1975).** *The Protection of Information in Computer Systems* (Prinzipien minimaler Rechte, vollständiger Mediation und Defense in Depth). Proceedings of the IEEE, 63(9), 1278–1308. [https://doi.org/10.1109/PROC.1975.9939](https://doi.org/10.1109/PROC.1975.9939)
3. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
4. **Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. [https://arxiv.org/abs/2502.08691](https://arxiv.org/abs/2502.08691)
5. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization*. arXiv:2411.00114. [https://arxiv.org/abs/2411.00114](https://arxiv.org/abs/2411.00114)
6. **OWASP Foundation (2024).** *OWASP Application Security Verification Standard (ASVS) v4.0.3*. [https://owasp.org/www-project-application-security-verification-standard/](https://owasp.org/www-project-application-security-verification-standard/)
7. **OWASP Foundation (2024).** *Server-Side Request Forgery (SSRF) Prevention Cheat Sheet*. [https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
8. **OWASP Foundation (2024).** *DOM based XSS Prevention Cheat Sheet & Content Security Policy Cheat Sheet*. [https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
9. **W3C (2024).** *Content Security Policy Level 3 — W3C Working Draft* (`default-src 'none'; sandbox`-Isolierung für SVG-Dokumente). [https://www.w3.org/TR/CSP3/](https://www.w3.org/TR/CSP3/)
10. **MITRE Corporation (2024).** *CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')*. [https://cwe.mitre.org/data/definitions/79.html](https://cwe.mitre.org/data/definitions/79.html)
11. **MITRE Corporation (2024).** *CWE-918: Server-Side Request Forgery (SSRF)* & *CWE-113: HTTP Response/Request Splitting (CRLF Injection)*. [https://cwe.mitre.org/data/definitions/918.html](https://cwe.mitre.org/data/definitions/918.html)
12. **MITRE Corporation (2024).** *CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')*. [https://cwe.mitre.org/data/definitions/22.html](https://cwe.mitre.org/data/definitions/22.html)
13. **MITRE Corporation (2024).** *CWE-400: Uncontrolled Resource Consumption* & *CWE-362: Concurrent Execution using Shared Resource with Improper Synchronization ('Race Condition')*. [https://cwe.mitre.org/data/definitions/400.html](https://cwe.mitre.org/data/definitions/400.html)
14. **WHATWG (2024).** *HTML Living Standard — §9.2 Server-Sent Events (`text/event-stream`)*. [https://html.spec.whatwg.org/multipage/server-sent-events.html](https://html.spec.whatwg.org/multipage/server-sent-events.html)
15. **Hipp, D. R. / SQLite Consortium (2024).** *Write-Ahead Logging (`PRAGMA journal_mode=WAL`) & Foreign Key Support (`PRAGMA foreign_keys=ON`)*. [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
16. **Python Packaging Authority (PyPA) (2020–2024).** *PEP 517 (Build-System Independent Builds), PEP 518 (`pyproject.toml`) & PEP 621 (Storing Project Metadata in `pyproject.toml`)*. [https://peps.python.org/pep-0621/](https://peps.python.org/pep-0621/)
17. **Fowler, M. (2006 / 2024).** *Continuous Integration* (Automatisierte Multi-Version-Prüfung und reproduzierbares Packaging). [https://martinfowler.com/articles/continuousIntegration.html](https://martinfowler.com/articles/continuousIntegration.html)
18. **Zeller, A., Gopinath, R., Böhme, M., Fraser, G., & Holler, C. (2023).** *The Fuzzing Book: Tools and Techniques for Generating Software Tests*. CISPA Helmholtz Center for Information Security. [https://www.fuzzingbook.org/](https://www.fuzzingbook.org/)
19. **IETF (2022).** *RFC 9110: HTTP Semantics* (Sicherheitsheader, Statuscodes `413`/`429` und strikte Syntaxprüfung). [https://www.rfc-editor.org/rfc/rfc9110](https://www.rfc-editor.org/rfc/rfc9110)
20. **NIST (2022).** *Secure Software Development Framework (SSDF) Version 1.1 (NIST SP 800-218)*. National Institute of Standards and Technology. [https://doi.org/10.6028/NIST.SP.800-218](https://doi.org/10.6028/NIST.SP.800-218)

---

[⬅️ V2-05: Der Welthistoriker (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🏠 Index Serie V2](README.md) · [▶️ CS-00: Basisprotokoll (T=0, 🇪🇸)](../estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [⏳ Teil II: Langzeitstudien (🇪🇸)](../estudios_longitudinales/README.md) · [📚 Haupt-README](../../../README.de.md)
