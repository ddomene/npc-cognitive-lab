# CS-05 · Horizont 300 Jahre (3 Jahrhunderte) und Zwillingswelten — Kontrafaktische Divergenz, Kaltarchiv, Multi-Gesellschaft und Skalierung

> **Subserie der Langzeit-Fallstudien über Aethelgard v2 (`CS-05` von `05` · Abschluss der Serie V2 auf Deutsch `12/12` — 100 % in allen 4 Sprachen)**  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../../estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · [🇬🇧 English](../../en/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · [🇫🇷 Français](../../fr/estudios_longitudinales/05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) · 🇩🇪 **Deutsch**  
> **Horizont:** `300 Jahre` (`3 Jahrhunderte` · `12` Generationen · `10.512.000` Ticks · `Jahr 1200 → 1500 n. Chr.`) · **Status:** ✅ Veröffentlicht · **Seeds:** `seed = 2026` vs. `twin_seed = 7777`  
> **Offizieller Datensatz:** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`CS-05_300_years_and_twins`, Welt A `13,91 MB` Spitzen-RAM, `3.100` Ereignisse [`1.200` RAM + `1.900` Archiv], Welt B `12,18 ms/Jahr` real ohne Profiler, **`96,6 %` Technologie-Divergenz**, `4/4` `command-a`-Sonden, `0` Widersprüche)

[⬅️ CS-04: Horizont 125 Jahre (5 Generationen)](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [🏠 Index Langzeitstudien](README.md) · [📚 Index Serie V2](../README.md) · [🏠 Haupt-README](../../../../README.de.md)

---

![Titelbild CS-05: 300 Jahre (3 Jahrhunderte) und Zwillingswelten — Kontrafaktische Divergenz, Kaltarchiv und Multi-Gesellschaft](images/cs_05_portada_300_anos_y_mundos_gemelos.svg)
*Titelbild CS-05: Links die kontrafaktische Verzweigung zweier bei `T = 0` (`1200 n. Chr.`) identischer Zivilisationen, die nach `300` Jahren (`10,51M` Ticks) auf ihrer logistischen Tragfähigkeit (`260` Einwohner) konvergieren, während ihr Technologiebaum zu `96,6 %` divergiert (`66` exklusiv A · `5` gemeinsam · `76` exklusiv B); rechts die Architektur mit begrenztem Speicher (`13,91 MB` RAM, `1.200` aktive Ereignisse + `1.900` im indexierten Kaltarchiv und `7,16 MB` in SQLite WAL) sowie die lebendige `1.300`-Jahre-Kluft zwischen Gesellschaften (`future_2500` vs. `aethelgard_medieval`).*

---

## Zusammenfassung

Die Fallstudie **`CS-05`** unterzieht **Aethelgard v2** dem anspruchsvollsten Langzeit-Stresstest der gesamten Reihe: **drei vollständigen Jahrhunderten (`300` Jahre, `12` menschliche Generationen, `10.512.000` simulierte Ticks, `1200 → 1500 n. Chr.`)**, dupliziert in einem kontrollierten Experiment **kontrafaktischer Zwillingswelten** (*Welt A* mit `seed = 2026` gegenüber *Welt B* mit `twin_seed = 7777`), die bei `T = 0` aus exakt demselben topologischen, demografischen und ökonomischen Katalog starten. Über den Nachweis hinaus, dass die Zivilisation in der *longue durée* weder kollabiert noch ihre Rechenkomplexität degradiert (Braudel, 1958), prüft `CS-05` gleichzeitig fünf kritische Architekturgrenzen:

1. **Kontrafaktische Divergenz von `96,6 %` bei logistischer Konvergenz (`260` Einwohner):** Ausgehend von exakt `205` Einwohnern und `0` Technologien im Jahr `1200` durchlaufen beide Welten unterschiedliche säkulare Depressionen im Jahr `1250` (`93` in Welt A vs. `119` in Welt B) und erreichen schließlich symmetrisch die logistische Tragfähigkeit der Gesellschaft (`max_population = 260`, `population_delta = 0`). Beim „Zurückspulen des Bandes der Geschichte“ (Gould, 1989) divergieren ihre techno-kulturellen Pfade jedoch nahezu vollständig: Im Jahr `1500` sammelt Welt A `71` eindeutige Technologienamen (`85` Instanzen gesamt) und Welt B `81` (`92` gesamt), mit lediglich **`5` gemeinsamen Technologien** (`66` exklusiv A, `76` exklusiv B $\rightarrow$ **Jaccard-Divergenz `96,6 %`**; `94 %` technologische und `100 %` materielle Divergenz nach `100` Jahren). Selbst das kulturelle Überleben divergiert: `0` erloschene Praktiken und `99` Umdeutungen in Welt A gegenüber **`4` erloschenen Praktiken** und `70` Umdeutungen in Welt B.
2. **Begrenzter Speicher (`13,91 MB` Spitzen-RAM), zerstörungsfreies Kaltarchiv (`1.900` Ereignisse) und SQLite-WAL-Persistenz (`7,16 MB`):** Durch Begrenzung des aktiven RAM-Fensters auf `max_history_events = 1.200` rotiert die Engine `1.900` ältere Ereignisse in Welt A (`2.004` in Welt B) transparent in `archived_events` und `archived_digests`, ohne eine einzige Kausalkante zu brechen (**`1.649` Kanten in Welt A und `1.634` in Welt B, beide mit `0` gebrochenen Kanten**). Der Historiker rekonstruiert erfolgreich dreihundert Jahre alte archivierte Dossiers (`reconstruct_event_dossier("evt_035040_0001")` liefert `archived = true`), und die vollständige `300`-Jahre-SQLite-Datenbank beansprucht lediglich **`7.328,0 KB` (`7,16 MB`)**, serialisiert in **`555,13 ms`** und lädt sämtliche `3.100` Ereignisse, `1.900` archivierten Einträge und `260` Einwohner unversehrt in **`226,65 ms`** zurück.
3. **Reale Leistung ohne Profiler von `12,18 ms/Jahr` (`3,65 s` für 3 Jahrhunderte):** Die asymmetrische Instrumentierung zwischen Welt A (profiliert mit `tracemalloc`: `52,05 ms/Jahr`, `15,61 s` Kompression) und Welt B (ohne `tracemalloc`: **`12,18 ms/Jahr`**, **`3,65 s` Kompression**, `4,58 s` Wall-Clock gesamt) beziffert exakt den Overhead des Python-Speichertracers (`~4,27×`) und belegt, dass die Engine **eine Generation von `25` Jahren in `304,5 ms`** und **drei Jahrhunderte in unter `4` Sekunden** auf konventioneller CPU ausführt.
4. **Lebendige Zivilisationskluft von `1.300` Jahren und redlicher Befund zu `era_deliberations`:** Das Multi-Gesellschafts-Subsystem (`multi_society_overview`) belegt echte asynchrone Koevolution: `soc_forja_alta` und `soc_valle_fluvial` kooperieren (`diplomacy = +0,65`, `trade_volume = 897,5`), hybridisieren die Technologie `hybrid_irrigacion_e_hid__metalurgia_y_maq` und steigen bis **`future_2500`** auf, während `soc_isla_bruma` (`openness = 0,22`, `knowledge_barrier = 0,72–0,88`) alle `3` externen Technologien ablehnt und in **`aethelgard_medieval`** verbleibt. Mit gleicher wissenschaftlicher Strenge dokumentieren wir, warum Aethelgard selbst im Lauf `v2.1.0` trotz über `85` Technologien `era_deliberations = []` behielt: eine reale Konfigurationsabweichung (`"mode": "continuous"` in [`manifest.json`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json#L7) gegenüber dem Literal `"continuous_evolution"`, das [`multiscale_engine.py`](../../../../core/multiscale_engine.py#L703-L704) damals verlangte), die inzwischen behoben und durch Regressionstest #182 (`182/182` PASS) abgesichert wurde.
5. **Dreihundertjahres-Synthese mit `command-a` bei bis zu `16,64×` lexikalischer Kompression und Gesamtkonsolidierung `CS-00 → CS-05`:** Im Jahr `1500` bestehen alle `4` Live-Sonden mit `command-a` das *Fact-Checking Gate* zu `100 %` (`grounding = 1.00`, `0` Halluzinationen) — allen voran der Dialog von `Gael 276` (*Bäckermeister*, `TTR = 0,8431`) und die globale Chronik (`97.645 → 1.430` Zeichen, **`-98,5 %`**, lexikalischer Reichtum **`0,0374 → 0,6223` = `16,64×`**). Beim Abschluss der gesamten Suite (`184,68 s`, `all_invariants_ok = true`) weisen alle **`14/14` Live-LLM-Chroniken (`100 %`)** und alle `6` Horizonte (`0T → 300J`) null biografische Widersprüche, null gebrochene Kausalkanten und null automatische Fertigkeiten-Klone über **`1.155` kumulierte Generationsnachlässe** hinweg nach.

---

## 1. Dreihundertjährige Nachhaltigkeit und Kontrafaktische Zwillingswelten (`1200 → 1500 n. Chr.`)

![Abb. 1: Kontrafaktische Zwillingswelten — Demografie, 96,6 % Technologie-Divergenz und Realkosten vs. tracemalloc](images/cs_05_fig01_mundos_gemelos_demografia_y_divergencia_300a.svg)
*Abbildung 1: Panel A: Bevölkerungsbahn über `300` Jahre in Welt A (`seed = 2026`, säkulares Tal von `93` im Jahr `1250`, logistische Sättigung bei `260` ab `1400`) gegenüber Welt B (`twin_seed = 7777`, Tal von `119` im Jahr `1250`, schrittweise Konvergenz `184 → 240 → 254 → 260`). Panel B: Technologie-Divergenzdiagramm im Jahr `1500` (`66` exklusiv A, `5` gemeinsam, `76` exklusiv B $\rightarrow$ `96,6 %` Jaccard-Divergenz) neben dem direkten Zeitkostenvergleich unter `tracemalloc` (`52,05 ms/Jahr`) vs. realer Ausführung (`12,18 ms/Jahr`).*

### 1.1 Vergleichende 50-Jahre-Reihe: Welt A (`seed = 2026`) vs. Welt B (`twin_seed = 7777`)

Beide Welten wurden mit `_make_aethelgard_world(..., max_history_events=1200)` initialisiert und in `6` Blöcken zu je `50` Jahren (`steps=5, scale="decade"`) vorgerückt, wobei `7` säkulare Schnappschüsse von `Y0_1200` bis `Y300_1500` erfasst wurden:

| Meilenstein (`Jahr`) | Tick | Bev. A / B | Geb. A / B | Nachl. A / B | Ereign. ges. A / B (`Archiv`) | Kanten A / B (`Gebr.`) | Techs A / B (`Obs.`) | Monum. (`Verg.`) A / B | Umdeut. A / B | `ms/Jahr` A* / B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`Y0_1200`** | `0` | `205` / `205` | `0` / `0` | `0` / `0` | `0` (`0`) / `0` (`0`) | `0` / `0` (`0`) | `0` / `0` (`0`/`0`) | `0` (`0`) / `0` (`0`) | `0` / `0` | `0,00` / `0,00` |
| **`Y50_1250`** | `1.752.000` | **`93`** / `119` | `71` / `97` | `183` / `183` | `412` (`0`) / `457` (`0`) | `144` / `151` (`0`) | `13` / `14` (`0`/`0`) | `2` (`0`) / `2` (`0`) | `7` / `7` | `44,32` / `10,78` |
| **`Y100_1300`** | `3.504.000` | `128` / `158` | `164` / `207` | `241` / `254` | `739` (`0`) / `864` (`0`) | `359` / `409` (`0`) | `28` / `30` (`0`/`2`) | `4` (`2`) / `4` (`2`) | `18` / `15` | `38,09` / `10,83` |
| **`Y150_1350`** | `5.256.000` | `207` / `184` | `317` / `336` | `315` / `357` | `1.192` (`0`) / `1.324` (`124`) | `654` / `686` (`0`) | `42` / `44` (`1`/`2`) | `6` (`4`) / `6` (`4`) | `33` / `26` | `41,24` / `11,21` |
| **`Y200_1400`** | `7.008.000` | **`260`** / `240` | `502` / `514` | `447` / `479` | `1.804` (`604`) / `1.879` (`679`) | `986` / `1.008` (`0`) | `57` / `59` (`1`/`2`) | `8` (`6`) / `8` (`6`) | `52` / `39` | `45,47` / `11,05` |
| **`Y250_1450`** | `8.760.000` | `260` / `254` | `681` / `678` | `626` / `629` | `2.448` (`1.248`) / `2.512` (`1.312`) | `1.286` / `1.337` (`0`) | `70` / `76` (`2`/`4`) | `10` (`8`) / `10` (`8`) | `75` / `54` | `49,89` / `11,40` |
| **`Y300_1500`** | **`10.512.000`** | **`260` / `260`** | **`850` / `867`** | **`795` / `812`** | **`3.100` (`1.900`) / `3.204` (`2.004`)** | **`1.649` / `1.634` (`0`)** | **`85` / `92` (`2`/`4`)** | **`12` (`10`) / `12` (`10`)** | **`99` / `70`** | **`52,05` / `12,18`** |

*\*Methodischer Hinweis:* Welt A lief unter `tracemalloc.start()`, um den exakten Python-Speichergipfel zu messen (`13,91 MB`, Wall-Clock gesamt `17.567,57 ms`), während Welt B ohne `tracemalloc` lief (`4.576,86 ms` Wall-Clock gesamt, **`3.652,92 ms` reine Kompression = `12,18 ms/Jahr`**). Diese Differenz isoliert einen reinen Overhead von `~4,27×`, der ausschließlich auf `tracemalloc` zurückgeht, und beweist, dass die Zeitskalierung ohne Profiler zwischen Jahr `50` (`10,78 ms/Jahr`) und Jahr `300` (`12,18 ms/Jahr`, kaum `+13 %` bei `6×` größerer Zeittiefe) nahezu flach bleibt.

### 1.2 Pfadabhängigkeit (*Path Dependence*) vs. Logistische Tragfähigkeit

```mermaid
flowchart LR
    T0["T = 0 (Jahr 1200)<br/>205 NPCs · 20 Biome<br/>0 Techs · 0 Ereignisse"]
    T0 -->|"seed = 2026"| A50["Welt A · Jahr 1250<br/>Säkulares Tal: 93 NPCs<br/>13 Techs · 7 Umdeut."]
    T0 -->|"twin_seed = 7777"| B50["Welt B · Jahr 1250<br/>Moderates Tal: 119 NPCs<br/>14 Techs · 7 Umdeut."]
    A50 -->|"Rasche Expansion<br/>+431 Geburten"| A200["Welt A · Jahr 1400<br/>Erreicht Deckel K = 260<br/>57 Techs · 604 archiviert"]
    B50 -->|"Allmähliche Expansion<br/>3 Praktiken erloschen"| B200["Welt B · Jahr 1400<br/>240 NPCs (< K)<br/>59 Techs · 679 archiviert"]
    A200 --> A300["Welt A · Jahr 1500<br/>260 NPCs · 85 Techs (71 einzig.)<br/>12 aktive Praktiken (0 erloschen)<br/>99 Umdeutungen"]
    B200 --> B300["Welt B · Jahr 1500<br/>260 NPCs · 92 Techs (81 einzig.)<br/>8 aktive Praktiken (4 erloschen)<br/>70 Umdeutungen"]
    A300 --> CMP["Kontrafaktischer Kontrast (300 Jahre)<br/>Δ Population = 0 (Logistische Konvergenz K = 260)<br/>Jaccard Tech = 1 - 5/147 = 96,6 % Divergenz<br/>(66 exklusiv A · 5 gemeinsam · 76 exklusiv B)"]
    B300 --> CMP
```

Das Zwillingswelten-Experiment bestätigt eine fundamentale Dualität der Komplexitätsforschung und Kulturevolution (Gould, 1989; Page, 2006; Arthur, 2009):

- **Konvergente makrostrukturelle Attraktoren:** Variablen, die an begrenzte physische oder demografische Rahmenbedingungen gekoppelt sind, konvergieren unabhängig vom Seed. Beide Welten durchlaufen exakt dasselbe *Kohortenecho* von `183` kumulierten Todesfällen bis Jahr `50` (`1250`), beide konvergieren auf die in [`core/kinship_engine.py`](../../../../core/kinship_engine.py#L45) definierte logistische Tragfähigkeit `K = 260` (`max_population: int = 260`), beide errichten `12` Monumente mit exakt **`10` vergessenen Autoren (`83,3 %`)** und beide bewahren `4` aktive Institutionen sowie `12` familiäre Gegenerzählungen.
- **Irreversible mikrohistorische und technologische Bifurkation (`96,6 %`):** Im offenen kombinatorischen Raum aus Problemen, Hypothesen, Materialien und Versuchsprotokollen löst die kleinste anfängliche stochastische Störung eine Kaskade von *Path Dependence* aus (David, 1985; Arthur, 2009). Die Jaccard-Distanz über die Menge eindeutiger Technologienamen im Jahr `1500` erreicht:

$$D_{\text{Jaccard}}(A, B) = 1 - \frac{|T_A \cap T_B|}{|T_A \cup T_B|} = 1 - \frac{5}{66 + 5 + 76} = 1 - \frac{5}{147} = 0{,}9660 \quad (96{,}6\,\%)$$

Dieser Befund wird unabhängig bestätigt durch das Dienstprogramm `compare_civilization_seeds` ([`core/services/era_world_service.py`](../../../../core/services/era_world_service.py)), das beim Vergleich von `seed = 2026` vs. `seed = 7777` über `10` Dekaden (`100` Jahre) in `aethelgard_medieval` exakt meldet: *„Technologie-Divergenz 94 % (`25` einzigartig A / `26` einzigartig B / `3` gemeinsam), Material-Divergenz `100 %`“*.

- **Divergente Kulturdrift:** Während Welt A **`12` aktive kulturelle Praktiken (`0` erloschen)** durch intensive semantische Anpassung bewahrt (**`99` Umdeutungen**), erleidet Welt B das **vollständige Erlöschen von `4` kulturellen Praktiken** (`8` aktiv, `70` Umdeutungen) sowie doppelt so viele durch Obsoleszenz verdrängte Technologien (`4` gegenüber `2`), begleitet von höherer Berufsmobilität (`301` Variationen und `716` biografische Meilensteine gegenüber `278` und `679` in Welt A).

---

## 2. Zerstörungsfreies Kaltarchiv, Begrenzter Speicher (`13,91 MB`) und SQLite-WAL-Persistenz

![Abb. 2: Zerstörungsfreies Kaltarchiv, 300-Jahre-SQLite-Persistenz und 1.300-Jahre-Kluft zwischen Gesellschaften](images/cs_05_fig02_archivo_frio_ram_sqlite_y_desfase_multisociedad.svg)
*Abbildung 2: Panel A: strikte Trennung zwischen dem aktiven RAM-Fenster (ab Jahr `1350` auf `1.200` Ereignisse gedeckelt) und dem indexierten Kaltarchiv (`1.900` Ereignisse in Welt A, `3.100` gesamt, `0` gebrochene Kanten), bei `13,91 MB` Spitzen-RAM und `7.328,0 KB` SQLite-WAL-Persistenz (`555,13 ms` Save / `226,65 ms` Load). Panel B: vergleichendes Profil der `3` autonomen Gesellschaften (`soc_forja_alta`, `soc_valle_fluvial` in `future_2500` vs. isolierte `soc_isla_bruma` in `aethelgard_medieval`).*

### 2.1 Kaltarchiv-Architektur ohne Bruch des Kausalgraphen

In einer mehrhundertjährigen Simulation würde das unbegrenzte Vorhalten sämtlicher historischer Objekte in aktiven Listen sowohl $O(N)$-Abfragen verlangsamen als auch den RAM-Bedarf treiben. In Aethelgard v2 implementiert [`WorldHistoryEngine._archive_oldest_event()`](../../../../core/world_history.py#L223-L245) eine **zerstörungsfreie Rotationspolitik**: Überschreitet `len(self.events)` den Grenzwert `max_events` (`1.200` in `CS-05`), wird das älteste Ereignis nicht gelöscht, sondern vollständig nach `self.archived_events` verschoben und als kompaktes Digest in `self.archived_digests` indexiert, während alle bidirektionalen `causes`/`consequences`-Verknüpfungen unversehrt erhalten bleiben:

```mermaid
flowchart TD
    EV["Neues HistoricalEvent<br/>(tick t, causes=[...])"] --> ACT["Aktives RAM-Fenster<br/>world_history.events<br/>(Deckel max_events = 1.200)"]
    ACT -->|"len > 1.200<br/>(ab ~Jahr 1351)"| ROT["_archive_oldest_event()<br/>core/world_history.py#L223"]
    ROT --> COLD["Indexiertes Kaltarchiv<br/>archived_events: 1.900 (A) / 2.004 (B)<br/>archived_digests: 1.900 Einträge"]
    ACT --> LOOK["get_event() / trace_causal_chain()<br/>Transparente Auflösung RAM ∪ Archiv<br/>1.649 Kanten · 0 gebrochen"]
    COLD --> LOOK
    LOOK --> HIST["WorldHistorian.reconstruct_event_dossier()<br/>Sonde 'evt_035040_0001'<br/>success = true · archived = true"]
    ACT --> SQL["SQLiteStateStore (WAL)<br/>7.328,0 KB (7,16 MB)<br/>save: 555,13 ms · load: 226,65 ms"]
    COLD --> SQL
    SQL --> INV["300-Jahre-Invariante<br/>3.100 Ereignisse · 1.900 archiviert<br/>260 NPCs · Währung 'MP' · OK"]
```

### 2.2 Empirische Integritäts-, Kaltarchiv- und SQLite-WAL-Verifikation (`sqlite_300y_probe`)

| Geprüfte Dimension (`CS-05` · Welt A, Jahr `1500`) | Messwert | Schwelle / Invariante | Status |
|---|---:|---|---|
| **Python-Spitzenspeicher (`tracemalloc`)** | **`13,91 MB`** | $< 128$ MB nach `300` Jahren | ✅ PASS |
| **Ereignisse aktiv im RAM / Archiviert / Gesamt** | `1.200` / **`1.900`** / **`3.100`** | Begrenztes Fenster $\le 1.200$, `0` Verlust | ✅ PASS |
| **Indexierte Digests im Kaltarchiv** | **`1.900`** | Gleich `archived_events_count` | ✅ PASS |
| **Forensik-Audit eines archivierten Ereignisses** | `evt_035040_0001` | `reconstruct_event_dossier()` $\rightarrow$ `archived = true` | ✅ PASS |
| **Verifizierte / Gebrochene Kausalkanten** | **`1.649`** / **`0`** | `broken_causal_edges == 0` (`ratio = 0,4208`) | ✅ PASS |
| **Epistemische Gewissheitsbänder (aktives Fenster)** | `1.134` best. / `62` Zeugn. / `4` Gerücht | `15` Typen · `15` Quellen · `47` diverg. Wahrn. | ✅ PASS |
| **Biografische Widersprüche (`795` Nachlässe)** | **`0`** | `coherence_score = 1,00` · `zero_auto_cloned_skills = true` | ✅ PASS |
| **SQLite-WAL-Datenbankgröße (`300` Jahre)** | **`7.328,0 KB` (`7,16 MB`)** | Plattenkompaktheit ($< 25$ KB/Jahr) | ✅ PASS |
| **Serialisierungslatenz (`save_ms`)** | **`555,13 ms`** | Vollständiger atomarer Schreibvorgang unter WAL | ✅ PASS |
| **Wiederherstellungslatenz (`load_ms`)** | **`226,65 ms`** | Bewahrt `3.100` Er., `1.900` arch., `260` NPCs, `"MP"` | ✅ PASS |

Ein bemerkenswertes Detail der Plattenskalierung: Den vollständigen Zustand einer Zivilisation nach drei Jahrhunderten zu speichern — `260` lebende NPCs, `795` Verstorbene/Nachlässe, `3.100` vollständige historische Ereignisse samt divergenter Wahrnehmungen, `85` Technologien, `74` Materialien, `78` Dokumente, `12` Monumente, `4` Institutionen, `20` Biome und `3` externe Gesellschaften — benötigt lediglich **`7,16 MB`** in SQLite (`24,4 KB` je simuliertem Jahr) und lädt in **`0,23` Sekunden** zurück, was die Praxistauglichkeit mehrhundertjähriger *Savegames* in Produktion belegt (Hipp, 2020).

### 2.3 Gesetz des Monument-Vergessens im 300-Jahre-Maßstab (`83,3 %`)

In Bestätigung der in [`CS-04`](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) entdeckten `~50`-Jahre-Schwelle entstehen über drei Jahrhunderte hinweg in beiden Welten exakt **`12` Monumente** (`2` pro `50`-Jahre-Intervall). Am Ende des Jahres `1500` ist bei **`10` der `12` Monumente (`83,3 %`) die Autorschaft vergessen** im lebendigen kommunikativen Gedächtnis (`forgotten_monument_authors = 10`): Allein die `2` im letzten halben Jahrhundert (`1450–1500`) errichteten Denkmäler bewahren das lebendige Wissen um ihren Schöpfer, während die `10` früheren (`1200–1450`) ausschließlich als anonyme *lieux de mémoire* fortbestehen (Nora, 1989; Assmann, 2008), bis der Historiker das Kaltarchiv befragt.

---

## 3. Multi-Gesellschafts-Ökosystem (`1.300` Jahre Versatz) und Diagnose von `era_deliberations`

### 3.1 Lebendige Zivilisationskluft zwischen Gesellschaften (`multi_society_overview`)

Parallel zur inneren Entwicklung Aethelgards simuliert [`MultiSocietyEngine`](../../../../core/multi_society_engine.py#L204) einen geopolitischen Archipel aus `3` Gesellschaften, die sich nach Ressourcenausstattung, Handelsoffenheit (`openness`) und epistemischer Barriere (`knowledge_barrier`) unterscheiden, und validiert die geografisch-institutionelle These ungleicher Entwicklung (Diamond, 1997; Acemoglu & Robinson, 2012):

| Gesellschaft | Archetyp / Schlüsselausstattung | Offenheit | Bev. | Reichtum | Innov. | Endepoche | Bekannte Technologien (`Hybrid`) | Abgelehnt |
|---|---|---:|---:|---:|---:|---|---|---|
| **`soc_forja_alta`** (*Bergbau-Konföderation der Hohen Gipfel*) | `mineral_montana` (`min 0,92`, `fuel 0,85`) | `0,72` | `416` | `16.978` | `40,0` | **`future_2500`** | `forja_alta_presion`, `canales_hidraulicos`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** | `0` |
| **`soc_valle_fluvial`** (*Fluss-Agrarbund*) | `fluvial_agraria` (`water 0,95`, `land 0,94`) | `0,78` | **`1.378`** | **`17.382`** | `34,0` | **`future_2500`** | `canales_hidraulicos`, `forja_alta_presion`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** | `0` |
| **`soc_isla_bruma`** (*Inselenklave Bruma*) | `aislada_costera` (`water 0,70`, `fuel 0,30`) | **`0,22`** | `306` | `8.048` | `12,0` | **`aethelgard_medieval`** | `navegacion_estelar_local` | **`3`** *(alle externen)* |

```mermaid
graph LR
    FA["soc_forja_alta<br/>Bergbau-Konföderation<br/>future_2500 · Innov 40,0<br/>Bev 416 · Reichtum 16.978"]
    VF["soc_valle_fluvial<br/>Fluss-Agrarbund<br/>future_2500 · Innov 34,0<br/>Bev 1.378 · Reichtum 17.382"]
    IB["soc_isla_bruma<br/>Inselenklave (Isoliert)<br/>aethelgard_medieval · Innov 12,0<br/>Bev 306 · Reichtum 8.048"]

    FA <-->|"Diplomatie +0,65 · Handel 897,5<br/>Barriere 0,20 · Route OPEN<br/>⇄ forja_alta_presion + canales_hidraulicos<br/>★ Hybrid: hybrid_irrigacion_e_hid__metalurgia_y_maq"| VF
    VF -.->|"Diplomatie +0,15 · Handel 495,5<br/>Barriere 0,72 · Route OPEN<br/>✖ 3 Ablehnungen (inter_society_tech_resistance)"| IB
    FA x-- "Diplomatie -0,10 · Handel 2,0<br/>Barriere 0,88 · Route CLOSED" --x IB
```

Die verifizierte Chronologie der **`10` gesellschaftsübergreifenden Ereignisse** (`recent_exchanges`) zeigt den exakten Kausalmechanismus der **`1.300`-Jahre-Kluft** (`future_2500` gegenüber `aethelgard_medieval`, `has_asynchronous_era_lag = true`):

1. **Tick `175.200` (Jahr `1205`) — Austausch, Hybridisierung und Widerstand:** Dank geringer epistemischer Barriere (`0,20`) und positiver Diplomatie (`+0,65`) tauschen `soc_forja_alta` und `soc_valle_fluvial` `forja_alta_presion` sowie `canales_hidraulicos` aus (`inter_society_tech_exchange`) und synthetisieren emergent die kombinierte Technologie **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** (`inter_society_hybridization`, Verschmelzung aus `metalurgia_y_maquinaria` + `irrigacion_e_hidraulica`). Im selben Zyklus versucht `soc_valle_fluvial`, alle `3` Technologien an `soc_isla_bruma` weiterzugeben, doch die hohe epistemische Barriere (`0,72`) und geringe Offenheit (`0,22`) lösen drei `inter_society_tech_resistance`-Ereignisse aus und blockieren jede externe Übernahme.
2. **Tick `350.400` (Jahr `1210`) — Erster Epochensprung:** Sowohl `soc_forja_alta` als auch `soc_valle_fluvial` erreichen die Innovationsschwelle und steigen in `contemporary_2026` auf (`society_era_advance`), während `soc_isla_bruma` zurückbleibt.
3. **Tick `700.800` (Jahr `1220`) — Zweiter Epochensprung und stabile Kluft:** Beide kooperierenden Gesellschaften schreiten zu `future_2500` fort (`society_era_advance`) und festigen einen lebendigen asynchronen Versatz von **`1.300` technologischen Jahren** gegenüber `soc_isla_bruma` (die ihre autarke Tradition `navegacion_estelar_local` ohne Kollaps bewahrt: `collapsed_societies = []`).

### 3.2 Redlicher Forensik-Befund: Warum `era_deliberations = []` in Aethelgard

Ein strenges wissenschaftliches Audit verbirgt unerwartete Anomalien nicht, sondern diagnostiziert sie bis auf die exakte Codezeile. Obwohl `run_cs05_300_years_and_twins()` `advance_compressed(..., auto_deliberate_era=True)` aufrief und Aethelgard mühelos über `85` Technologien erreichte (`78` emergente Marktprodukte), blieb das Feld `primary_world.era_deliberations` leer (`[]`), und sowohl Welt A als auch Welt B endeten in `era_id = "aethelgard_medieval"`.

Die direkte Quellcode-Inspektion identifiziert die genaue Ursache — eine **wörtliche Zeichenketten-Abweichung** zwischen Szenario-Manifest und Wächterbedingung der Multiskalen-Engine:

- In [`worlds/aethelgard_oakhaven_1200/manifest.json`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json#L7):
  ```json
  "mode": "continuous",
  ```
- In [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L703-L704) *(Version während des offiziellen Datensatzes `v2.1.0`)*:
  ```python
  if auto_deliberate_era and getattr(world_server.scenario, "mode", "continuous_evolution") == "continuous_evolution":
  ```

Beim Vergleich `"continuous" == "continuous_evolution"` wertete die Bedingung zu `False` aus und übersprang den Aufruf von `EraTransitionEvaluator.deliberate_era_transition_autonomously()` (zudem fehlte das Protokoll im Rückgabe-Dictionary von `advance_compressed()`). Dieser Befund lässt zwei komplementäre Schlüsse zu:

1. **Unversehrte Validität des Langzeitprotokolls `CS-00 → CS-05` (`v2.1.0`):** Dass Aethelgard in `aethelgard_medieval` verblieb, sicherte die strenge Vergleichbarkeit des Zwillingswelten-Experiments unter einheitlicher Währung (`"MP"`) und gleichem Normrahmen über alle `3` Jahrhunderte hinweg, während Epochenmigration, regionale Koexistenz und atomares *Rollback* unabhängig im Querschnittsblock `cross_cutting_v2_modules.era_migration_and_rollback` validiert wurden (Migration `aethelgard_medieval → contemporary_2026`, aktive Koexistenz zwischen `2` übernehmenden Regionen — `valle`, `cantera` — und `18` traditionellen Regionen mit `integration_progress = 0,1`, gefolgt von exaktem *Rollback* unter Erhalt aller `205` Einwohner).
2. **Im Repository angewandte Behebung (nach Datensatz `v2.1.0`):** Aufgrund dieses Audits wurde [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L703-L704) auf `scen_mode in ("continuous", "continuous_evolution")` normalisiert; zudem werden `era_deliberation` und `era_deliberations` im Rückgabewert von `advance_compressed()` ausgegeben ([`#L912-L913`](../../../../core/multiscale_engine.py#L912-L913)), und alle `4` Modi (`closed_era`, `independent`, `continuous`, `continuous_evolution`) wurden in [`core/era_engine.py`](../../../../core/era_engine.py#L196), [`core/services/era_world_service.py`](../../../../core/services/era_world_service.py#L446) und [`main.py`](../../../../main.py#L46) harmonisiert. Der Fix ist durch Regressionstest #182 (`test_continuous_mode_triggers_autonomous_era_deliberation_and_returns_audit` in [`tests/test_bloque18_security_and_bugfixes.py`](../../../../tests/test_bloque18_security_and_bugfixes.py), **`182/182` `pytest` PASS**) versiegelt, der nachweist, dass Aethelgard mit `auto_deliberate_era=True` organisch berät und wechselt (`1203 → contemporary_2026` mit `12/0/0`; `1227 → future_2500` mit `10/2/0`), während `closed_era` und `independent` den Übergang strikt blockieren. Der Datensatz `v2_aethelgard_longitudinal_report.json` (`v2.1.0`) bleibt unverändert als reproduzierbarer Beleg des Originallaufs archiviert.

---

## 4. Dreihundertjahres-Synthese mit `command-a` und Gesamtkonsolidierung der Serie (`CS-00 → CS-05`)

![Abb. 3: Dreihundertjahres-Synthese mit Live-command-a und Empirische Gesamtkonsolidierung der Subserie CS-00 → CS-05](images/cs_05_fig03_sintesis_tricentenaria_llm_y_consolidado_cs00_cs05.svg)
*Abbildung 3: Panel A: Leistung der `4` `command-a`-Sonden im Jahr `1500` (`Gael 276` mit `TTR = 0,8431` sowie `3` Historiker-Genres, die `~98 KB` Vorlage auf `~1,37 KB` verdichten bei TTR-Zuwächsen von `15,44×` bis `16,64×` und `grounding = 1,00`). Panel B: konsolidierte Übersicht aller `6` Langzeithorizonte (`CS-00` bis `CS-05`) mit dem Anstieg der Ereignisse (`0 → 3.100`), Technologien (`0 → 85`) und der Stabilität von `grounding_score = 1,00` bei `0` Widersprüchen und `0` gebrochenen Kanten über die gesamte Serie.*

### 4.1 Die `4` Live-Sonden mit `command-a` im Jahr `1500` (`25.844,35 ms`, `100 %` Gate PASS)

Zum Abschluss des dritten Jahrhunderts (`Tick 10.512.000`) wurde der Live-Dual-Router (`command-a` primär / `command-r7b` schnell) zugeschaltet, um Ausdruckskraft und Forensik-Qualität über eine Gesellschaft mit `3.100` Ereignissen und `12` Generationen akkumulierter Geschichte zu bewerten:

| Sonde `CS-05` (`Jahr 1500`) | Stil / Agent | Latenz | Kompression (`Vorlage → LLM`) | `TTR` (`Vorlage → LLM`) | `[evt_...]`-Zitate | `Grounding` / Gate |
|---|---|---:|---:|---:|---:|---|
| **300-Jahre-Dialog** | `Gael 276` (*Bäckermeister*) | **`2.364,98 ms`** | `N/A` (Live-Dialog) | **`0,8431`** *(Rekord in `CS-05`)* | `N/A` | ✅ `lm_bionic (command-a)` |
| **`CS05_chronicle_300y`** | `cronica` (global) | `7.948,06 ms` | `97.645 → 1.430` (**`-98,5 %`**) | `0,0374 → 0,6223` (**`16,64×`**) | **`11`** | ✅ **`1,0000`** (`0` block.) |
| **`CS05_political_300y`** | `resumen_politico` (global) | `7.528,43 ms` | `97.872 → 1.355` (**`-98,6 %`**) | `0,0384 → 0,5928` (**`15,44×`**) | **`12`** | ✅ **`1,0000`** (`0` block.) |
| **`CS05_forensic_300y`** | `informe` (global) | `7.885,26 ms` | `98.074 → 1.314` (**`-98,7 %`**) | `0,0390 → 0,6408` (**`16,43×`**) | **`9`** | ✅ **`1,0000`** (`0` block.) |

*(Ursprünglich auf Spanisch im offiziellen Datensatz protokolliert; im Folgenden zitatgetreu ins Deutsche übertragen.)*

**Realer Auszug des Dreihundertjahres-Dialogs (`Gael 276`, *Bäckermeister*, Jahr `1500`, `TTR = 0,8431`):**
> *(Gael 276 stützt sich mit mehlbestäubten Händen auf die hölzerne Theke seiner Werkstatt)*  
> *„Erfindungen sind wie Brot: Jede Generation fügt ihre eigene Note hinzu, doch das Wesen bleibt dasselbe. Monumente hingegen sind wie Seesteinzeug: widerstandsfähig gegen die Zeit, aber wenn wir sie nicht pflegen, verwittern sie. Ich frage mich, wie viele der alten Wahrzeichen noch Geschichten bewahren, die es wert sind, erinnert zu werden.“*

**Realer Auszug der globalen Dreihundertjahres-Chronik (`CS05_chronicle_300y`, `11` verifizierte Zitate, `16,64×` TTR):**
> *„Im Jahr 1500 erlebte das Tal von Oakhaven eine Reihe bedeutsamer Ereignisse, die den Übergang von Generation 12 zu Generation 13 markierten. Zu den bemerkenswertesten Vorgängen zählten die Alterstodesfälle von Joel 279 und Lope 281, deren Nachlässe ohne Wissensverlust von Amara 323 beziehungsweise Zeno 354 geerbt wurden `[evt_10512000_3076, evt_10512000_3077]`. Eheliche Verbindungen stärkten die Bande zwischen Familien: Brais 331 (Familia Thorne) und Amara 353 (Carboneros de Marisma) `[evt_10512000_3078]` sowie Marc 372 (Tramperos de la Taiga) und Zoe 352 (Ermitaños de Santa Bruma) `[evt_10512000_3079]` vereinten ihre Linien...“*

**Realer Auszug des Forensikberichts (`CS05_forensic_300y`, `9` verifizierte Zitate, `16,43×` TTR):**
> *„- Joel 279 verstirbt an Altersschwäche `[evt_10512000_3076]`. Haupterbin: Amara 323 (25.0 an Gütern, 0 Dokumente).  
> - Lope 281 verstirbt an Altersschwäche `[evt_10512000_3077]`. Haupterbe: Zeno 354 (25.0 an Gütern, 0 Dokumente).  
> [...]  
> - Verbindung zwischen Brais 331 (Familia Thorne) und Amara 353 (Carboneros de Marisma) `[evt_10512000_3078]`.  
> [...]  
> - Geburt von Brisa 391, Nachkomme von Diana 326 und Quim 346 (Carboneros de Marisma) `[evt_10512000_3080]`.“*

Zwei Details bestätigen den Wert des Historikers am Dreihundertjahres-Horizont: Erstens das **rückverfolgbare Fortbestehen der `Familia Thorne` bis in Generation 13** (`Brais 331`, direkter Nachfahre der in [`CS-04`](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) untersuchten Gründer); zweitens die **extreme narrative Kompression (`-98,5 %` bis `-98,7 %`)**, die `~98.000` Zeichen deterministischer Rohdaten zu dichten Zusammenfassungen verdichtet (`TTR` zwischen `0,5928` und `0,6408`, der höchste relative Sprung der gesamten Serie mit **`16,64×`**) und dabei `100 %` realer, verifizierter Zitate bewahrt (Gao et al., 2023).

### 4.2 Konsolidierte Mastertabelle der Langzeit-Subserie (`CS-00` → `CS-05`)

Die Gesamtausführung von [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py) absolvierte alle `6` Horizonte, das Zwillingswelten-Experiment und alle `4` Querschnittsmodule in **`184.676,67 ms` (`3 min 04,7 s`)** mit **`all_invariants_ok = true`**:

| Fall | Horizont | Ticks (`Endjahr`) | Endbev. | Nachlässe (`Zero-clone`) | Ereign. (`Archiv`) | Kanten (`Gebr.`) | Techs / Mat. | Monum. (`Verg.`) | Streit / Quellen | Kompression (`ms/Jahr`) | `Grounding` / Widerspr. |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **[`CS-00`](00_protocolo_experimental_y_anatomia_base_t0.md)** | `T = 0` (Basis) | `0` (`1200`) | `205` | `0` (`✅`) | `0` (`0`) | `0` (`0`) | `0` / `0` | `0` (`0`) | `0` / `0` | `N/A` | `1,00` / `0` |
| **[`CS-01`](01_horizonte_90_dias_comparativa_v2_vs_v1.md)** | `90 Tage` | `8.832` (`1200`) | `205` | `0` (`✅`) | `20` (`0`) | `6` (`0`) | `2` / `1` | `1` (`0`) | `1` / `11` | `38,54` | **`1,00` / `0`** |
| **[`CS-02`](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md)** | `1 Jahr` | `35.040` (`1201`) | `206` | `0` (`✅`) | `11` (`0`) | `0` (`0`) | `0` / `0` | `0` (`0`) | `0` / `7` | `18,31` | **`1,00` / `0`** |
| **[`CS-03`](03_horizonte_25_anos_primera_generacion_y_herencia.md)** | `25 Jahre` | `876.000` (`1225`) | `193` | `47` (`✅`) | `173` (`0`) | `60` (`0`) | `6` / `5` | `1` (`0`) | `1` / `18` | `32,63` | **`1,00` / `0`** |
| **[`CS-04`](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)** | `125 Jahre` | `4.380.000` (`1325`) | `218` | `313` (`✅`) | `1.153` (`0`) | `582` (`0`) | `38` / `31` | `6` (`4`) | `5` / `18` | **`9,94`** | **`1,00` / `0`** |
| **`CS-05` (A)** | **`300 Jahre`** | **`10.512.000` (`1500`)** | **`260`** | **`795` (`✅`)** | **`3.100` (`1.900`)** | **`1.649` (`0`)** | **`85` / `74`** | **`12` (`10`)** | **`12` / `15`** | `52,05`* | **`1,00` / `0`** |
| **`CS-05` (B)** | **`300 Jahre` (Twin)** | **`10.512.000` (`1500`)** | **`260`** | **`812` (`✅`)** | **`3.204` (`2.004`)** | **`1.634` (`0`)** | **`92` / `72`** | **`12` (`10`)** | **`12` / `15`** | **`12,18`** | **`1,00` / `0`** |

*\*`52,05 ms/Jahr` in Welt A enthält den `~4,27×`-Overhead von `tracemalloc` (`13,91 MB` Spitze); ohne Profiler erreicht Welt B **`12,18 ms/Jahr`**.*

### 4.3 Gesamtsynthese der LLM-Evaluation und Querschnittsmodule (`cross_cutting_v2_modules`)

1. **Globale Telemetrie des LLM-Routers (`live_llm_evaluation`):** Von `26` Live-Aufrufen an den Endpunkt `http://127.0.0.1:31415/v1` (`command-a` primär, `command-r7b` schnell) antworteten **`24` erfolgreich (`92,31 %`)**, während `2` ein resilientes *Fallback* auslösten, ohne die Simulation zu unterbrechen (`21` an Primär-, `3` an Schnellmodell; mittlere Latenz `6.700,65 ms`, `p50 = 7.425,80 ms`, `p95 = 12.890,26 ms`, mittlerer Durchsatz **`73,6 Tok/s`**). In NPC-Dialogen stieg die mittlere TTR von `0,5484` (heuristisch) auf **`0,7730` (`+41,0 %`)** bei `60 %` FACS-Regieanweisungen. Beim Historiker bestanden **`14/14` Live-LLM-Chroniken (`100 %`)** das *Fact-Checking Gate* mit `grounding_min = 1,00` und `0` akzeptierten Halluzinationen.
2. **Experiment der `4` Wissenschaftsregime (`science_4_regimes`, `passed = true`):** `control` (`0` Techs, `0` Produkte) und `expressive_only` (`12` expressive Ideen, `0` Techs, `0` Produkte) bestätigen, dass bloßes Sprechen über Wissenschaft die Welt nicht verändert; demgegenüber erzeugt `scientific_autonomous` **`8` Technologien (`6` Materialien, `16` Hypothesen, `10` falsifiziert, `22` Versuche, `8` Marktprodukte, `2` aktive DSL-Regeln, Version `1.2.0`)**, und `mixed_society` steigert den Ertrag auf **`10` Technologien (`9` Materialien, `10` Produkte, `7` gelöste Probleme)** bei funktionaler Validität **`1,00`**.
3. **Audit der DSL-Sandbox (`dsl_sandbox_audit`):** Eine erste gültige Regel auf `red_electrica` (`base_efficiency = 0,88 × 1,08 = 0,9504`) wird aktiviert und hebt das Modell auf `1.1.0`; beim Versuch, eine zweite multiplikative Regel daraufzustapeln, weist der physikalische Prüfer die kumulative Verletzung mit der Diagnose zurück: *„Verletzung der kumulativen Energieerhaltung: `'red_electrica'` (`0.88`) * `1.166` = `1.026 > 1.0`.“*
4. **Anti-Halluzinations-Gate des Historikers (`historian_fact_checking_gate`):** Akzeptiert sauberen Text mit `clean_score = 1,00` und blockiert deterministisch den adversariellen Entwurf, der eine erfundene ID (`evt_999999_9999`) und ein nicht belegtes Jahr (`2999`) injiziert.

---

## 5. Direkte Rückverfolgbarkeit zu Quellcode und Datensatz

- **Implementierung von `CS-05` & Querschnittsmodulen:** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L958-L1104) (`run_cs05_300_years_and_twins`).
- **Vollständiger offizieller empirischer Datensatz:** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`CS-05_300_years_and_twins`, `horizons_summary`, `live_llm_evaluation`, `cross_cutting_v2_modules`).
- **Zerstörungsfreies Kaltarchiv & Kausalgraph:** [`core/world_history.py`](../../../../core/world_history.py#L60-L61) (`archived_events`, `archived_digests`) und [`core/world_history.py`](../../../../core/world_history.py#L223-L245) (`_archive_oldest_event`).
- **Logistische Tragfähigkeit (`K = 260`):** [`core/kinship_engine.py`](../../../../core/kinship_engine.py#L45) (`max_population`) und [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L1140).
- **Multi-Gesellschafts-Engine & asynchroner Versatz:** [`core/multi_society_engine.py`](../../../../core/multi_society_engine.py#L204-L470) (`step_inter_society_cycle`) und [`core/multi_society_engine.py`](../../../../core/multi_society_engine.py#L667-L677) (`get_overview`).
- **Seed-Vergleich & Epochenmigration:** [`core/services/era_world_service.py`](../../../../core/services/era_world_service.py) (`compare_civilization_seeds`, `switch_era`, `advance_era_coexistence`, `rollback_last_migration`).
- **Wächter für Epochendeliberation & Manifest (behoben):** [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L703-L704) + Rückgabe [`#L912-L913`](../../../../core/multiscale_engine.py#L912-L913) vs. [`worlds/aethelgard_oakhaven_1200/manifest.json`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json#L7), mit Regressionstest in [`tests/test_bloque18_security_and_bugfixes.py`](../../../../tests/test_bloque18_security_and_bugfixes.py).
- **Forensik-Audit des Historikers & SQLite-Persistenz:** [`core/world_historian.py`](../../../../core/world_historian.py#L549) (`reconstruct_event_dossier`) und [`memory/persistence.py`](../../../../memory/persistence.py#L78) (`SQLiteStateStore`).

---

## 6. Wissenschaftliche Referenzen

1. **Braudel, F. (1958).** *Histoire et Sciences sociales: La longue durée*. Annales. Économies, Sociétés, Civilisations, 13(4), 725–753. [https://doi.org/10.3406/ahess.1958.2781](https://doi.org/10.3406/ahess.1958.2781)
2. **Gould, S. J. (1989).** *Wonderful Life: The Burgess Shale and the Nature of History* („Replaying the tape of life“ und kontrafaktische Kontingenz). W. W. Norton & Company.
3. **Diamond, J. (1997).** *Guns, Germs, and Steel: The Fates of Human Societies* (Geografie, Technologiediffusion und ungleiche Entwicklung mehrerer Gesellschaften). W. W. Norton & Company.
4. **Acemoglu, D., & Robinson, J. A. (2012).** *Why Nations Fail: The Origins of Power, Prosperity, and Poverty* (Offene vs. geschlossene Institutionen und säkulare Divergenz). Crown Business.
5. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves* (Kombinatorische Evolution und technologische Hybridisierung). Free Press.
6. **Page, S. E. (2006).** *Path Dependence*. Quarterly Journal of Political Science, 1(1), 87–115. [https://doi.org/10.1561/100.00000006](https://doi.org/10.1561/100.00000006)
7. **David, P. A. (1985).** *Clio and the Economics of QWERTY*. American Economic Review, 75(2), 332–337.
8. **Verhulst, P.-F. (1838).** *Notice sur la loi que la population suit dans son accroissement* (Logistische Populationsdynamik und Tragfähigkeit $K$). Correspondance Mathématique et Physique, 10, 113–121.
9. **Turchin, P., & Nefedov, S. A. (2009).** *Secular Cycles* (Mehrhundertjährige demografische Schwingungen). Princeton University Press.
10. **Henrich, J. (2015).** *The Secret of Our Success: How Culture Is Driving Human Evolution, Domesticating Our Species, and Making Us Smarter* (Kumulative Kulturevolution und vernetzte Populationsgröße). Princeton University Press.
11. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5th ed.) (Adoptionsbarrieren und kultureller Widerstand gegen externe Innovationen). Free Press.
12. **Assmann, J. (2008).** *Communicative and Cultural Memory*. In A. Erll & A. Nünning (Eds.), *Cultural Memory Studies* (pp. 109–118). De Gruyter. [https://doi.org/10.1515/9783110207262.2.109](https://doi.org/10.1515/9783110207262.2.109)
13. **Nora, P. (1989).** *Between Memory and History: Les Lieux de Mémoire*. Representations, 26, 7–24. [https://doi.org/10.2307/2928520](https://doi.org/10.2307/2928520)
14. **Jaccard, P. (1912).** *The Distribution of the Flora in the Alpine Zone* (Jaccard-Index und -Distanz für Mengendissimilarität). New Phytologist, 11(2), 37–50. [https://doi.org/10.1111/j.1469-8137.1912.tb05611.x](https://doi.org/10.1111/j.1469-8137.1912.tb05611.x)
15. **Hipp, R. D. (2020).** *SQLite Write-Ahead Logging (WAL) Architecture and Transactional Durability*. SQLite Technical Documentation. [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
16. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
17. **Templin, M. C. (1957).** *Certain Language Skills in Children* (*Type-Token Ratio*, TTR). University of Minnesota Press.
18. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press.

---

[⬅️ CS-04: Horizont 125 Jahre (5 Generationen)](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) · [🏠 Index Langzeitstudien](README.md) · [📚 Index Serie V2](../README.md) · [🏠 Haupt-README](../../../../README.de.md)
