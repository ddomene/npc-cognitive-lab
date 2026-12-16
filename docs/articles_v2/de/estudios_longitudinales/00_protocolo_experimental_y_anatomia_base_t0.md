# CS-00 · Langzeit-Versuchsprotokoll und Basisanatomie von Aethelgard v2 (`T = 0`)

> **Subserie der Langzeit-Fallstudien über Aethelgard v2 (`CS-00` von `05`)**  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../../estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [🇬🇧 English](../../en/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [🇫🇷 Français](../../fr/estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · 🇩🇪 **Deutsch**  
> **Horizont:** `T = 0` (`Jahr 1200 n. Chr.`, `tick = 0`) · **Status:** ✅ Veröffentlicht · **Engine:** `NPC Cognitive Lab v2.0.0` (`182/182` `pytest`-Tests PASS)  
> **Reproduzierbares Skript:** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py) · **Offizieller Datensatz:** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`report_version = 2.1.0`, `seed = 2026`, `twin_seed = 7777`, `all_invariants_ok = true`)

[⬅️ V2-06: PFC §18-Evaluation & Sicherheit](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🏠 Index Langzeitstudien](README.md) · [▶️ CS-01: Horizont 90 Tage (V2 vs. V1) (🇪🇸)](../../estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [📚 Index Serie V2](../README.md) · [🌹 Mit Serie V1 vergleichen (90 Tage)](../../../articles/de/salon_de_las_rosas/README.md) · [🏠 Haupt-README](../../../../README.de.md)

---

![Kartografisches Titelbild CS-00: Realer Topologiegraph von Aethelgard T=0 und Langzeit-Zeitleiter über drei Jahrhunderte](images/cs_00_portada_protocolo_aethelgard_t0.svg)
*Kartografisches Titelbild CS-00: Realer Topologiegraph der 20 Biome und 30 Pässe von Aethelgard zum Zeitpunkt `T = 0` (`aethelgard_oakhaven_1200`, Zahl in jedem Knoten = ansässige NPCs), projiziert auf die sechs Meilensteine des Langzeitprotokolls (`CS-00` bis `CS-05`, von `0` bis `10,51` Millionen Ticks) sowie dessen kontrafaktische Verzweigung zur Zwillingswelt (`twin_seed = 7777`).*

---

## Zusammenfassung

In der agentenbasierten Sozialsimulation (*Agent-Based Modeling*, ABM) erschwert die Präsentation langzeitiger Ergebnisse ohne zuvor festgelegten, transparenten Methodenvertrag — der Ausgangszustand, Pseudozufalls-Seed, Zuordnung zu früheren Referenzlinien und Falsifikationsinvarianten exakt benennt — die Trennung zwischen echter Emergenz und Selektionsverzerrung (Grimm et al., 2006, 2020; Peng, 2011).

Dieses Auftaktdokument (`CS-00`) fixiert das **reproduzierbare Versuchsprotokoll** und die **exakte Basisanatomie zum Zeitpunkt `T = 0` (`Jahr 1200 n. Chr.`)**, die den fünf nachfolgenden Langzeitstudien von Teil II zugrunde liegen (`CS-01`: `90 Tage`, `CS-02`: `1 Jahr`, `CS-03`: `25 Jahre`, `CS-04`: `125 Jahre` und `CS-05`: `300 Jahre` + Zwillingswelten). Die tragenden Merkmale des Experiments sind:

1. ***Ceteris-paribus*-Äquivalenz mit Serie V1 über `90` Tage:** Verwendet wird exakt dieselbe Basiswelt wie in *Aethelgard v40* — **`20` Biome, `30` Pässe, `162` Orte, `100` bebaubare Parzellen, `205` Ausgangsbürger mit `205` einzigartigen Berufen (`100 %`), `92` Familienlinien und ein Kalender mit `96` Ticks/Tag (`8.640` Ticks in `90` Tagen)** — nun jedoch zu 100 % deklarativ geladen aus [`worlds/aethelgard_oakhaven_1200/`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json).
2. **Saubere Isolation zwischen Horizonten und feste Seeds:** Jede Fallstudie (`CS-01`..`CS-05`) startet aus einer frischen Instanz bei `T = 0` mit dem Primär-Seed **`seed = 2026`** (sowie **`twin_seed = 7777`** für das kontrafaktische `300`-Jahre-Experiment in `CS-05`), wodurch jede Restkontamination zwischen Zeithorizonten ausgeschlossen ist.
3. **Hybride Evaluation (deterministisch + Live-Dual-LLM):** Die gesamte Messbatterie läuft in `184.676,67 ms` (`3 min 05 s`) und kombiniert reproduzierbare deterministische Simulation mit **`26` Live-Inferenzrunden** (`command-a` primär + `command-r7b` schnell über FreeLLMAPI, `24/26` erfolgreich = `92,31 %`, `73,6 Tok/s`, entkoppelte lokale CPU-Embeddings und `0` Zugangsdaten-Lecks).
4. **Vertrag über `12` harte Invarianten (`all_invariants_ok = true`):** Das Skript zertifiziert den Bericht nur dann, wenn gleichzeitig `0` gebrochene Kausalkanten, `0` biografische Widersprüche, `0` automatisches Klonen von Fertigkeiten, `grounding_score = 1.0`, Jahrespuls-Invarianz, intakte SQLite-Persistenz nach `300` Jahren und verifizierte Divergenz zwischen Zwillingswelten erfüllt sind.

---

## 1. Warum Aethelgard (`aethelgard_oakhaven_1200`) und V1-vs.-V2-Entsprechung

Obwohl **NPC Cognitive Lab v2** eine universelle Multi-Epochen-Engine ist, die Antike (`100 n. Chr.`), Gegenwart (`2026`) und Orbitalstation (`2500`) ausführen kann, folgt die Wahl von **Aethelgard (`aethelgard_oakhaven_1200`)** als Leitszenario der Langzeit-Subserie einer klaren methodischen Entscheidung: Sie ermöglicht einen **direkten empirischen Vergleich mit Serie V1** ([Artikel 01–06](../../../articles/de/README.md) und [Der Salon der Rosen, 90 Tage](../../../articles/de/salon_de_las_rosas/README.md)) am gemeinsamen Ankerpunkt von **`90` Tagen (`8.640` Ticks)** und erweitert dieselbe Gesellschaft anschließend auf Zeitskalen, die **bis zu `1.217×` länger** sind (`300` Jahre = `10.512.000` Ticks).

### 1.1 Metrik-Entsprechungsmatrix: Serie V1 (`v40`) vs. Serie V2 (`v2.0`)

| Messachse | Serie V1 (`Aethelgard v40`, bis `90–91` Tage) | Serie V2 (`Aethelgard v2.0`, `90 Tage → 300 Jahre`) | Direkter Vergleichspunkt |
|---|---|---|---|
| **Topologie & Ausgangsgröße** | `20` hartkodierte Biome, `162` Orte, `205` NPCs (`96` Ticks/Tag) | Dieselben `20` Biome, `30` Pässe, `162` Orte, `100` Parzellen & `205` NPCs aus deklarativem JSON | `CS-00` (`T=0`) & `CS-01` (`90T`) |
| **Individuelles Gedächtnis & Dialog** | 6-modaler Kortex, *Bi-Temporal*, *Core Memory*, *Dreaming*, *ExpeL*, `FastDecisionGate`, TTR & FACS im Dialog | Derselbe Kortex + automatische Zitate von Monumenten und strittigen Familienerzählungen im Live-Dialog (`say`/`whisper` + `command-a`/`command-r7b`) | `CS-01` (`90T`), `CS-03` (`25J`), `CS-04` (`125J`) |
| **Geschichte & Kausalität** | Flaches Ereignisprotokoll pro Sitzung (ohne Kausalgraph und getrennte Wahrnehmungen) | `WorldHistoryEngine` (gerichteter Kausal-DAG, `0` gebrochene Kanten, zerstörungsfreies Kaltarchiv, Quarantäne Fakt vs. Propaganda) | `CS-01` (`evt_001440_0003`) → `CS-05` (`3.100` Er.) |
| **Demografie & Kontinuität** | Isolierter `3`-Jahre-Test (`Art. 05`) ohne mehrschichtige Vererbung oder Kulturwandel | Vererbung auf `7` Schichten ohne `SkillLibrary`-Klonen, Berufsvariation, Monumente mit Autorenvergessen, `5`–`13` Generationen | `CS-03` (`25J`), `CS-04` (`125J`), `CS-05` (`300J`) |
| **Wissenschaft & Ökonomie** | Territorialmarkt Klima→Pässe→Preise mit statischen *Commodities* | 8-Phasen-Wissenschafts-Engine + `OpenInventionGenerator` + Adoption emergenter Erfindungen in `CityResourceMarket` + Sandbox-DSL | `CS-01` → `CS-05` (`85` Techs, `74` Materialien) |
| **Narration & Verifikation** | Manuelle Zusammenfassungen / punktuelle Gedächtnistests (`LongMemEval` `19/20`) | `WorldHistorian (§16)`: `6` Ebenen × `6` Stile, mathematisches Fact-Checking Gate (`14/14` live `grounding = 1.0`), Export `.html`/`.md`/`.json` | `CS-01`, `CS-03`, `CS-04`, `CS-05` |
| **Persistenz & Performance** | SQLite `WAL` `30` Tage (`1,64 MB`), `tracemalloc` (`4,02 MB`) | SQLite `WAL` zusammengesetzter PK `300` Jahre (`7,16 MB`, `555 ms` Save / `227 ms` Load), `13,91 MB` Spitzen-RAM, `12,18 ms/Jahr` (`52,05 ms/Jahr` mit `tracemalloc`) | `CS-01` → `CS-05` |

---

## 2. Exakte Basisanatomie von Aethelgard zum Zeitpunkt `T = 0` (`Jahr 1200 n. Chr.`)

Jede Zahl in diesem Abschnitt stammt unmittelbar aus dem Schnappschuss `CS-00_baseline` in [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) sowie aus der deterministischen Ladung von [`worlds/aethelgard_oakhaven_1200/`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json) (Initialisierungs- und Basis-Auditzeit: `4.269,35 ms`).

### 2.1 Deklarative Hydrierung bei `T = 0`

```mermaid
graph TD
    subgraph PKG["Deklaratives Paket worlds/aethelgard_oakhaven_1200/"]
        M["manifest.json<br/>(era=aethelgard_medieval · Jahr 1200 · hub=valle)"]
        B["biomes.json<br/>(20 Biome · 30 Klimapässe)"]
        L["locations.json<br/>(162 begehbare Orte)"]
        P["plots.json<br/>(100 bebaubare Parzellen)"]
    end

    subgraph CORE["WorldServer bei T = 0 (tick = 0 · seed = 2026)"]
        TOP["SpatialTopology<br/>(Graph 20 Knoten · 30 Kanten)"]
        POP["Ausgangspopulation<br/>(205 NPCs · 205 Berufe · 92 Linien)"]
        KIN["KinshipSystem<br/>(11 Ehen · 30 Nachkommen / 47 Bindungen)"]
        CONT["ContinuityEngine<br/>(4 Institutionen · 2 Praktiken)"]
        SCI["ScienceEngine v1.0.0<br/>(15 Materialien · 5 Energiequellen)"]
        MS["MultiSocietyEngine<br/>(3 Nachbargesellschaften im Jahr 1200)"]
    end

    PKG --> TOP
    PKG --> POP
    POP --> KIN
    M --> CONT
    M --> SCI
    M --> MS
    CORE --> SNAP["Snapshot T0_Y1200<br/>events=0 · contradictions=0 · grounding=1.0"]
```

### 2.2 Territorialstruktur: 12 Kernbiome vs. 8 Grenzbiome

Die Geografie von Aethelgard ist nicht gleichförmig, sondern bewusst in **zwei strukturelle Ringe** gegliedert, die Handelsrouten, Stürme auf Passpreisen und demografische Streuung über drei Jahrhunderte hinweg prägen (Abbildung 1):

![Abb. 1: Territorialanatomie von Aethelgard bei T = 0 (20 Biome, 162 Orte, 100 Parzellen und 205 NPCs)](images/cs_00_fig01_anatomia_territorial_20_biomas.svg)
*Abbildung 1: Exakte Verteilung von Bewohnern (`205`), Orten (`162`) und bebaubaren Parzellen (`100`) auf die 20 Biome von Aethelgard zum Zeitpunkt `T = 0`. Die 12 Kernbiome (blau) konzentrieren `91,2 %` der Bevölkerung (`187` NPCs) und `100 %` der städtischen bzw. produktiven Parzellen; die 8 Grenzbiome (bernsteinfarben) fungieren als abgelegene Enklaven (`18` NPCs, `8,8 %`) und Ressourcenreserven.*

| Territorialring | Enthaltene Biome | Orte (`Σ=162`) | Parzellen (`Σ=100`) | NPCs bei `T=0` (`Σ=205`) | Systemische Rolle in der Simulation |
|---|---|---:|---:|---:|---|
| **Zentraler Hub (`1`)** | `valle` (*Talsiedlung — Oakhaven*) | `14` | `9` | **`27`** (`13,2 %`) | Hauptplatz, gesetzgebende Versammlung, Zentralmarkt & Knotenpunkt der Pässe |
| **Kernring (`11`)** | `costa` (`20`), `bosque` (`19`), `granja` (`18`), `cantera` (`16`), `volcan` (`16`), `lago` (`15`), `desierto` (`15`), `montana` (`14`), `pantano` (`14`), `isla` (`10`), `subterraneo` (`3`) | `119` | `91` | **`160`** (`78,0 %`) | Primärversorgung (`trigo`, `harina`, `madera_roble`, Minerale) & bauliche Expansion (`8–9` Parzellen je Biom) |
| **Grenzring (`8`)** | `fiordos` (`3`), `ceniza` (`3`), `monolitos` (`3`), `tundra` (`3`), `delta` (`2`), `canon` (`2`), `estepa` (`1`), `selva` (`1`) | `29` | `0` | **`18`** (`8,8 %`) | Periphere Zonen geringer Dichte (`3–4` Orte je Biom), lange Routen & verzögerte Diffusion von Innovationen und Gerüchten |
| **Gesamt Aethelgard** | **`20` Biome verbunden durch `30` `SpatialPass`** | **`162`** | **`100`** | **`205`** (`100 %`) | 100 % deklarative Topologie ohne starre Zählwerte |

### 2.3 Demografie, Fraktionen, Institutionen & Gründerlinien bei `T = 0`

![Abb. 2: Demografische, politische und genealogische Ausgangsstruktur von Aethelgard bei T = 0](images/cs_00_fig02_demografia_facciones_y_linajes_t0.svg)
*Abbildung 2: Ausgangs-Alterspyramide (Mittelwert `38,04` Jahre), politische Verteilung auf die vier Gründerfraktionen, kulturelle Institutionen/Praktiken sowie die 12 zahlreichsten Familienlinien unter den 92 bei `T = 0` registrierten Geschlechtern.*

Die exakten Parameter des Ausgangszensus bei `T = 0` sichern berufliche Vielfalt und demografische Tragfähigkeit, ohne künstliche Eingriffe über mehrhundertjährige Horizonte zu erfordern:

- **Ausgangs-Alterskohorte (`205` NPCs):** Altersspanne `18–68` Jahre (**Mittelwert `38,04` Jahre**): `18–29` Jahre (`63` · `30,7 %`), `30–44` Jahre (`75` · `36,6 %`), `45–59` Jahre (`57` · `27,8 %`) und `60–68` Jahre (`10` · `4,9 %`); Lebensstadien `203` Erwachsene und `2` Senioren; Geschlecht `120` männlich (`58,5 %`) und `85` weiblich (`41,5 %`); zirkadiane Rhythmen **`180` tagaktiv (`87,8 %`) und `25` nachtaktiv (`12,2 %`)** (einschließlich des in Serie V1 untersuchten Nachtökosystems des Salons der Rosen).
- **Berufe & Gründungsverwandtschaft:** **`205` einzigartige Berufe (`100 %` anfängliche Spezialisierung)** gruppiert in **`92` Familien und Gemeinschaften** (angeführt von `Familia Thorne` mit `7` Mitgliedern, gefolgt von `Beaumont`, `Sterling`, `Vane`, `Al-Khatib`, `Frostborn` und `Comunidad El Roble` mit jeweils `6` Mitgliedern), **`11` aktive Ehen (`22` verheiratet / `183` ledig)** und **`30` Nachkommen mit Filiation (`47` Verwandtschaftsbindungen)** vorab im `KinshipSystem` registriert.
- **Politisches & institutionelles Gleichgewicht (`T = 0`):**
  - *Fraktionen:* `Gremio de Artesanos y Obradores del Valle` (**`148`**, `72,2 %`), `Cámara Mercantil y Aduanas de Bahiagris` (**`27`**, `13,2 %`), `Guardia Comarcal y Patrulla de Pasos` (**`18`**, `8,8 %`) und `Círculo Erudito y Sacerdotal del Alba` (**`12`**, `5,9 %`).
  - *Gründungsinstitutionen (`4` aktiv):* `Gremio de Obradores de Oakhaven` (`guild`), `Academia de Gramática y Tratados` (`school`), `Archivo del Templo del Alba` (`archive`) und `Cámara Mercantil de Bahiagris` (`chamber`).
  - *Kulturelle Praktiken (`2` aktiv):* `Feria de la Cosecha y el Pan` (`feria_cosecha`) und `Vigilia de los Maestros de Taller` (`vigilia_forja`).
- **Ökonomische & physikalische Basis (`model_version = "1.0.0"`):** `5` essenzielle *Commodities* in `CityResourceMarket` (`trigo`, `harina`, `madera_roble`, `herramientas_hierro`, `cebada_malta`; Währung `MP`, *Monedas de Plata* / Silbermünzen), **`15` physikalische Basismaterialien** (`acero_inoxidable`, `agua`, `arcilla`, `arena_silice`, `cal`, `carbon_vegetal`, `cobre`, `estano`, `fibras_lino`, `grafito`, `hierro`, `madera_roble`, `marmol`, `piedra_granito`, `silicio_puro`) und **`5` Energiequellen** (`fuerza_humana`, `lena_fuego`, `carbon_horno`, `corriente_fluvial`, `red_electrica`), mit `0` emergenten Technologien und `0` registrierten Ereignissen beim Start (`tick = 0`).

---

## 3. Langzeit-Versuchsprotokoll, Seeds und Invariantenvertrag

Die gesamte Langzeitstudie von Teil II wird über ein einziges deterministisches und prüfbares Skript ausgeführt ([`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py), `1.493` Zeilen) — angelehnt an die Leitlinien des ODD-Protokolls (*Overview, Design concepts, Details*; Grimm et al., 2020) sowie die FAIR-Prinzipien für rechnergestützte Reproduzierbarkeit (Wilkinson et al., 2016; Sandve et al., 2013).

![Abb. 3: Langzeit-Versuchsprotokoll (CS-00 → CS-05) und 7 deklarative Welten](images/cs_00_fig03_protocolo_longitudinal_y_ecosistema_7_mundos.svg)
*Abbildung 3: Panel A: Logarithmische Zeitleiter der 6 experimentellen Meilensteine von `T = 0` bis `300` Jahre (`10,51` Millionen Ticks) mit Verzweigung zur Zwillingswelt (`twin_seed = 7777`). Panel B: Vergleichendes Inventar der 7 in `CS-00` geladenen deklarativen Pakete, das Aethelgard (`205` NPCs) in das universelle Multi-Epochen- und Multi-Gesellschafts-Ökosystem einordnet.*

### 3.1 Isolierte Ausführungspipeline und Live-Dual-LLM-Modus

```mermaid
flowchart LR
    CLI["CLI: python -m experiments.v2_aethelgard_longitudinal<br/>--seed 2026 --twin-seed 7777 [--use-live-llm]"] --> C0["CS-00 (T=0)<br/>Anatomie + 4 Epochen<br/>+ 7 Welten (4,27 s)"]
    C0 --> C1["CS-01 (90T · 8.832t)<br/>Kette §18.2 + Dialog<br/>+ 6 LLM-Stile"]
    C1 --> C2["CS-02 (1J · 365T)<br/>Reihe M0..M12 +<br/>Invarianz 53w=13m=1y"]
    C2 --> C3["CS-03 (25J · 1G)<br/>7-Schichten-Erbe +<br/>4 LLM-Sonden (3 Chr. + 1 Dial.)"]
    C3 --> C4["CS-04 (125J · 5G)<br/>Monumente + Vergessen +<br/>3 LLM-Sonden (2 Chr. + 1 Dial.)"]
    C4 --> C5["CS-05 (300J · 3 Jahrh.)<br/>Archiv 1.900 + SQLite +<br/>4 LLM + Twin seed=7777"]
    C5 --> CC["Querschnittsblöcke<br/>4 Regime + DSL +<br/>switch_era + Gate"]
    CC --> GATE{"Prüfinstanz der<br/>12 Harten Invarianten"}
    GATE -- "all_invariants_ok = true" --> OUT["data/v2_aethelgard_longitudinal_report.json<br/>(~193 KB · 0 Geheimnisse)"]
```

Jeder einzelne Zeithorizont (`CS-01`..`CS-05`) instanziiert einen **vollständig frischen `WorldServer`** bei `T = 0` mit explizitem `random.seed(seed)`, bevor die Uhr vorrückt. Ist `--use-live-llm` aktiv, verbindet `LiveLLMConfig` (`core/llm_client.py`) den Dual-Router mit dem lokalen OpenAI-kompatiblen Anbieter (`http://127.0.0.1:31415/v1`):

- **Primärmodell:** `command-a` (Hauptdialoge, System 2, *Dreaming*, *ExpeL* sowie alle `14` verifizierten Chroniken des Historikers).
- **Schnellmodell:** `command-r7b` (rasche Sekundärrepliken im Modus `dual_forced`).
- **Quotenkontrolle & Zugangsdatenhygiene:** Höfliches Pacing `pace_sec = 1.2`, Wiederholungen bei `HTTP 429` (`max_429_retries = 2` unter Achtung von `retryAtMs`), lokale CPU-Embeddings (`enable_remote_embeddings = False`) sowie Auslesen des API-Schlüssels ausschließlich aus der Umgebungsvariable `NPC_LLM_API_KEY` (niemals in Quellcode oder JSON geschrieben; `_detach_live_llm()` schwärzt den Router-Zustand und gibt nur `has_api_key` aus).

### 3.2 Die 12 Harten Zertifizierungsinvarianten (`all_invariants_ok = true`)

Kein Ergebnis wird veröffentlicht, wenn auch nur eine dieser zwölf am Ende des Benchmarks automatisch ausgeführten Prüfungen fehlschlägt:

| # | Im Code geprüfte Invariante | Akzeptanzkriterium | Status im Bericht `v2.1.0` |
|---:|---|---|---|
| 1 | **Globale kausale Integrität** | `broken_causal_edges == 0` über alle `5` Horizonte (`CS-01`..`CS-05`) | ✅ `0` gebrochene bei `1.649` Kanten (`CS-05`) |
| 2 | **Biografische Kohärenz ohne Widersprüche** | `biographical_contradictions == 0` (weder postmortale Handlungen noch Kinder älter als Eltern) | ✅ `0` in `5/5` Horizonten |
| 3 | **Kein Fertigkeiten-Klonen im Erbgang** | `zero_auto_cloned_skills == true` über alle `795` Nachlässe aus `300` Jahren | ✅ `true` in allen Nachlässen |
| 4 | **Mathematische Treue des Historikers** | `grounding_score == 1.0` im deterministischen Modus und in `14/14` Live-LLM-Chroniken | ✅ `1.0000` Minimum |
| 5 | **Adversarielle Sperre des Fact-Checking Gate** | Injektion `evt_999999_9999` + Jahr `2999` zu `100 %` blockiert | ✅ `hallucination_blocked = true` |
| 6 | **Zeitskalen-Pulsinvarianz (§15.4)** | `53×week == 13×month == 1×year` liefern identische Population und Invarianten | ✅ Verifiziert in `CS-02` |
| 7 | **Transparenter Zugriff auf das Kaltarchiv** | `reconstruct_event_dossier("evt_035040_0001")` löst über `1.900` archivierte Ereignisse auf | ✅ `archived_historian_access_ok = true` |
| 8 | **SQLite-Roundtrip bei `300` Jahren** | `save_world` + `load_world` bewahrt `3.100` Ereignisse, `260` NPCs und Währung `MP` | ✅ `invariant_ok = true` (`7.328 KB`) |
| 9 | **Nicht-deterministische Divergenz (Zwillingswelten)** | `seed = 2026` vs. `twin_seed = 7777` erzeugen divergierende Technologiepfade | ✅ `94 %` Divergenz bei `100` J. (`CS-05`) |
| 10 | **Kumulative Energieerhaltung (DSL)** | Gültige Regel akzeptiert (`v1.1.0`) und gestapelter Wert `1.026 > 1.0` abgewiesen | ✅ `stacked_violation_rejected = true` |
| 11 | **Multi-Epochen-Migration & prüfbares Rollback** | `switch_era` auf `contemporary_2026` → Koexistenz → `rollback` mit `205` intakten NPCs | ✅ `rollback_success = true` |
| 12 | **Wissenschaftliche Überlegenheit über 4 Regime** | `scientific_autonomous` & `mixed_society` validieren Technologien; `expressive_only` = `0` | ✅ `passed = true` |

---

## 4. Universelles Kontext-Ökosystem: 4 Epochen und 7 Welten bei `T = 0`

Um nachzuweisen, dass die Aethelgard-Baseline nicht von mittelalterspezifischem Code abhängt, lädt und prüft `CS-00` gleichzeitig alle **`7` deklarativen Pakete** unter `worlds/` — die **`4` universellen Epochen** sowie die **`3` Nachbargesellschaften**, die an Aethelgards `MultiSocietyEngine` gekoppelt sind:

| `world_id` (`worlds/`) | `era_id` | Startjahr | Währung | Biome / Pässe | Orte / Parzellen | NPCs | Modus / Rolle in der Subserie |
|---|---|---:|---|---:|---:|---:|---|
| **`aethelgard_oakhaven_1200`** | `aethelgard_medieval` | `1200` | `MP` | **`20` / `30`** | **`162` / `100`** | **`205`** | `continuous` · **Haupt-Szenario (`CS-00`–`CS-05`)** |
| `ostia_nova_100ce` | `antiquity_100ce` | `100` | `DN` | `4` / `4` | `12` / `3` | `12` | `continuous` · Universelle Referenz Klassische Antike |
| `metropolis_nova_2026` | `contemporary_2026` | `2026` | `EUR` | `4` / `4` | `10` / `2` | `10` | `independent` · Migrationsziel für `switch_era` + Rollback |
| `estacion_helios_2500` | `future_2500` | `2500` | `CS` | `3` / `3` | `6` / `1` | `8` | `independent` · Orbitale Referenz (`travel_speed = 6.0×`) |
| `soc_forja_alta` | `aethelgard_medieval` | `1200` | `MP` | `3` / `2` | `7` / `3` | `8` | `continuous` · Metallurgischer Nachbar (*Hohe Gipfel*) |
| `soc_valle_fluvial` | `aethelgard_medieval` | `1200` | `MP` | `3` / `3` | `7` / `3` | `8` | `continuous` · Hydraulischer Nachbar (*Agrarbund*) |
| `soc_isla_bruma` | `aethelgard_medieval` | `1200` | `MP` | `2` / `1` | `5` / `2` | `6` | `continuous` · Isolierter Nachbar (*Inselenklave*) |

Bei `T = 0` starten die drei Nachbargesellschaften **synchron** in derselben Epoche (`aethelgard_medieval`, `multi_society_asynchronous_lag = false`, `multi_society_hybrid_techs = 0`) und bilden einen sauberen Ausgangspunkt, bevor ihre unterschiedlichen Ressourcenausstattungen und Handelsöffnungen ab `CS-03`–`CS-05` zu Epochenversatz, Lizenzgebühren und technologischer Hybridisierung führen:

```mermaid
graph LR
    AET["Aethelgard — Tal von Oakhaven<br/>(20 Biome · 205 NPCs · Jahr 1200)"]
    FA["soc_forja_alta<br/>Bergbau-Konföderation<br/>(3 Biome · 8 NPCs · Jahr 1200)"]
    VF["soc_valle_fluvial<br/>Fluss-Agrarbund<br/>(3 Biome · 8 NPCs · Jahr 1200)"]
    IB["soc_isla_bruma<br/>Inselenklave Bruma<br/>(2 Biome · 6 NPCs · Jahr 1200)"]

    AET <-->|"Handel · Migration · Diffusion"| FA
    AET <-->|"Handel · Hydraulik · Wissen"| VF
    AET <-.->|"Teilisolation · Seerouten"| IB
    FA <-->|"Bergbau-Agrar-Austausch"| VF
```

---

## 5. Gefährdungen der Validität, Exakte Reproduktion und Rückverfolgbarkeit

Zur Wahrung methodischer Redlichkeit dokumentiert `CS-00` drei bekannte Grenzen des Langzeitprotokolls:

1. **Externe Stochastizität im Live-LLM-Teilsatz:** Während die deterministische Simulation und das Archiv `T0..T300` mit `--seed 2026 --twin-seed 7777` bitgenau reproduzierbar sind, hängen die `26` generativen Live-Text-Sonden (`--use-live-llm`, `temperature = 0.2`) vom lokalen Anbieter `command-a`/`command-r7b` und dessen Netzwerklatenz ab; deshalb speichert der Bericht sämtliche wörtlichen Auszüge, Zitate und exakten TTR-Werte gemeinsam mit der deterministischen Baseline.
2. **Zeitkompression über mehrhundertjährige Horizonte:** Entsprechend der Multiskalen-Architektur (`V2-04`) simuliert `CS-01` auf `tick`/`day`-Granularität (`8.640` Ticks), während `CS-03`–`CS-05` kalibrierte `year`/`decade`/`century`-Kompression einsetzen, die vorab durch den Invarianztest in `CS-02` validiert wird.
3. **Ein Primär-Seed + ein kontrafaktischer Zwillings-Seed:** Die kontrafaktische Analyse in `CS-05` kontrastiert ein Weltpaar (`seed = 2026` vs. `twin_seed = 7777`) über `300` Jahre sowie einen dedizierten `100`-Jahre-Vergleich (`compare_civilization_seeds`); künftige statistische Varianzverteilungsstudien erfordern Parameter-Sweeps über `N ≥ 20` Seeds.

### Exakte Reproduktionsbefehle

```bash
# 1. Vollständige deterministische Reproduktion (CS-00 bis CS-05 + Querschnittsblöcke, ~28 s ohne LLM)
python -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777

# 2. Vollständige Reproduktion mit Live-Dual-LLM-Sonden (erfordert NPC_LLM_API_KEY in der Umgebung)
python -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777 \
  --use-live-llm --llm-url http://127.0.0.1:31415/v1 \
  --primary-model command-a --fast-model command-r7b
```

### Direkte Rückverfolgbarkeit im Repository

- **Deklaratives Basispaket:** [`worlds/aethelgard_oakhaven_1200/manifest.json`](../../../../worlds/aethelgard_oakhaven_1200/manifest.json), [`biomes.json`](../../../../worlds/aethelgard_oakhaven_1200/biomes.json), [`locations.json`](../../../../worlds/aethelgard_oakhaven_1200/locations.json), [`plots.json`](../../../../worlds/aethelgard_oakhaven_1200/plots.json).
- **Bei `T = 0` initialisierte Engine & Dienste:** [`core/world_server.py`](../../../../core/world_server.py), [`core/spatial_topology.py`](../../../../core/spatial_topology.py), [`core/era_engine.py`](../../../../core/era_engine.py), [`core/generational_continuity.py`](../../../../core/generational_continuity.py), [`core/science_invention_engine.py`](../../../../core/science_invention_engine.py), [`core/multi_society_engine.py`](../../../../core/multi_society_engine.py).
- **Experimentalsuite & offizieller empirischer Bericht:** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).

---

## 6. Wissenschaftliche und Methodische Referenzen

1. **Grimm, V., Berger, U., Bastiansen, F., Eliassen, S., Ginot, V., Giske, J., Goss-Custard, J., Grand, T., Heinz, S. K., Huse, G., Huth, A., Jepsen, J. U., Jørgensen, C., Mooij, W. M., Müller, B., Pe'er, G., Piou, C., Railsback, S. F., Robbins, A. M., Robbins, M. M., Rossmanith, E., Rüger, N., Strand, E., Souissi, S., Stillman, R. A., Vabø, R., Visser, U., & DeAngelis, D. L. (2006).** *A standard protocol for describing individual-based and agent-based models (ODD)*. Ecological Modelling, 198(1–2), 115–126. [https://doi.org/10.1016/j.ecolmodel.2006.04.023](https://doi.org/10.1016/j.ecolmodel.2006.04.023)
2. **Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., Edmonds, B., Ge, J., Giske, J., Groeneveld, J., Johnston, A. S. A., Milles, A., Nabe-Nielsen, J., Polhill, J. G., Radchuk, V., Rohwäder, M.-S., Stillman, R. A., Thiele, J. C., & Ayllón, D. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models: A Second Update to Improve Clarity, Replication, and Structural Realism*. Journal of Artificial Societies and Social Simulation (JASSS), 23(2), 7. [https://doi.org/10.18564/jasss.4259](https://doi.org/10.18564/jasss.4259)
3. **Railsback, S. F., & Grimm, V. (2019).** *Agent-Based and Individual-Based Modeling: A Practical Introduction* (2nd ed.). Princeton University Press.
4. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press. [https://doi.org/10.7551/mitpress/3374.001.0001](https://doi.org/10.7551/mitpress/3374.001.0001)
5. **Axelrod, R. (1997).** *Advancing the Art of Simulation in the Social Sciences*. In R. Conte, R. Hegselmann, & P. Terna (Eds.), *Simulating Social Phenomena* (pp. 21–40). Springer. [https://doi.org/10.1007/978-3-662-03366-1_2](https://doi.org/10.1007/978-3-662-03366-1_2)
6. **Sargent, R. G. (2013).** *Verification and Validation of Simulation Models*. Journal of Simulation, 7(1), 12–24. [https://doi.org/10.1057/jos.2012.20](https://doi.org/10.1057/jos.2012.20)
7. **Peng, R. D. (2011).** *Reproducible Research in Computational Science*. Science, 334(6060), 1226–1227. [https://doi.org/10.1126/science.1213847](https://doi.org/10.1126/science.1213847)
8. **Sandve, G. K., Nekrutenko, A., Taylor, J., & Hovig, E. (2013).** *Ten Simple Rules for Reproducible Computational Research*. PLoS Computational Biology, 9(10), e1003285. [https://doi.org/10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285)
9. **Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., Appleton, G., Axton, M., Baak, A., Blomberg, N., Boiten, J.-W., da Silva Santos, L. B., Bourne, P. E., Bouwman, J., Brookes, A. J., Clark, T., Crosas, M., Dillo, I., Dumon, O., Edmunds, S., Evelo, C. T., Finkers, R., ... & Mons, B. (2016).** *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data, 3, 160018. [https://doi.org/10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18)
10. **Wilensky, U., & Rand, W. (2015).** *An Introduction to Agent-Based Modeling: Modeling Natural, Social, and Engineered Complex Systems with NetLogo*. MIT Press.
11. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
12. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. [https://arxiv.org/abs/2502.08691](https://arxiv.org/abs/2502.08691)
13. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization*. arXiv:2411.00114. [https://arxiv.org/abs/2411.00114](https://arxiv.org/abs/2411.00114)
14. **Gilbert, N. (2019).** *Agent-Based Models* (2nd ed.). SAGE Publications. [https://doi.org/10.4135/9781526477095](https://doi.org/10.4135/9781526477095)
15. **Turchin, P. (2018).** *Historical Dynamics: Why States Rise and Fall* (Quantitative mehrhundertjährige Dynamik von Populationen und Institutionen). Princeton University Press.
16. **Templin, M. C. (1957).** *Certain Language Skills in Children: Their Development and Interrelationships* (*Type-Token Ratio*, TTR). University of Minnesota Press.
17. **Campbell, D. T., & Stanley, J. C. (1963).** *Experimental and Quasi-Experimental Designs for Research* (Interne/externe Validität und Kontrolle von Referenzlinien). Houghton Mifflin.
18. **L'Ecuyer, P. (2012).** *Random Number Generation* (Reproduzierbare Seeds und unabhängige Zufallsströme für Zwillingsexperimente). In J. E. Gentle, W. K. Härdle, & Y. Mori (Eds.), *Handbook of Computational Statistics* (pp. 35–71). Springer. [https://doi.org/10.1007/978-3-642-21551-3_3](https://doi.org/10.1007/978-3-642-21551-3_3)

---

[⬅️ V2-06: PFC §18-Evaluation & Sicherheit](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🏠 Index Langzeitstudien](README.md) · [▶️ CS-01: Horizont 90 Tage (V2 vs. V1) (🇪🇸)](../../estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [📚 Index Serie V2](../README.md) · [🌹 Mit Serie V1 vergleichen (90 Tage)](../../../articles/de/salon_de_las_rosas/README.md) · [🏠 Haupt-README](../../../../README.de.md)
