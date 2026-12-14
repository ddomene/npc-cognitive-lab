# Artikel V2-04 — Multiskalen-Simulation, Nicht-Deterministische Übergänge und Multi-Gesellschafts-Ökosystem

> ⬅️ [Zurück zum Haupt-README](../../../README.de.md) · 📚 [Index der Wissenschaftlichen Serie v2](README.md) · ◀️ [Artikel V2-03: Autonome Wissenschaft & Sandbox-DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · ▶️ [Artikel V2-05: Der Welthistoriker (§16, 🇪🇸)](../05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · ⏳ [Langzeit-Fallstudien (90T → 300J, 🇪🇸)](../estudios_longitudinales/README.md)  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🇬🇧 English](../en/04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🇫🇷 Français](../fr/04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · 🇩🇪 **Deutsch**
>
> **Serie:** NPC Cognitive Lab v2.0 — Umfassende Wissenschaftliche Dokumentation (Artikel **V2-04** von 06)  
> **Auditierte Module:** [`core/multiscale_engine.py`](../../../core/multiscale_engine.py) · [`core/multi_society_engine.py`](../../../core/multi_society_engine.py) · [`core/services/era_world_service.py`](../../../core/services/era_world_service.py) · [`core/resource_market.py`](../../../core/resource_market.py)  
> **Verifikationsstatus:** `182/182` `pytest`-Tests bestanden · `all_invariants_ok = true` · Reproduzierbarer empirischer Datensatz in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`, `twin_seed=7777`)

![Redaktionelles Titelbild von V2-04 — Multiskalen-Uhrwerk von Ticks bis zu Jahrhunderten und Archipel dreier Zivilisationen im asynchronen Epochenversatz](../images/v2_04_portada_multiescala_multisociedad.jpg)

---

## Zusammenfassung (*Abstract*)

Die Erforschung der emergenten Geschichte einer Zivilisation steht vor einem klassischen Rechenparadoxon: In Echtzeit (`1 Tick = 15 Minuten`) erforderte die Simulation von `300 Jahren` genau **`10.512.000` Ticks** — unmöglich auf lokaler Desktop-Hardware, wenn jeder Tick detaillierte Routinen ausführt. Eine naive Zeitkompression führt jedoch typischerweise zu zwei gravierenden Artefakten: (1) **Schrittgrößenabhängigkeit** (wöchentliches Fortschreiten liefert andere Bevölkerungs- oder Geburtenzahlen als jährliches) und (2) **teleologischer Determinismus** (Zivilisationen springen beim Überschreiten eines Kalenderjahrs automatisch in die nächste Epoche und ignorieren sozialen Widerstand oder Nachbarschaftsasymmetrien).

Dieser vierte Artikel der **Serie v2** stellt die drei in den Blöcken `4`, `8`, `12`, `13` und `16` entworfenen Subsysteme vor, um die *longue durée* [1] mit algorithmischer Strenge zu meistern: (1) [`MultiscaleSimulationEngine`](../../../core/multiscale_engine.py#L546), welche **7 kontinuierliche Zeitskalen** (`tick → day → week → month → year → decade → century`) unter einem **invarianten Jahrespuls-Akkumulator** (`_annual_pulse_counter`) und prüfbaren Protokollen [`CompressionIntervalLog`](../../../core/multiscale_engine.py#L37-L71) vereint; (2) [`EraTransitionEvaluator`](../../../core/multiscale_engine.py#L74-L543), der **6 nach Evolutionsdistanz skalierte Strukturbedingungen** auswertet (`forced_by_calendar = False`) und den Übergang durch **autonome Bürgerdeliberation** (`adopt`, `debate` oder `resist`) entscheidet, wobei Minderheiten-Dissens in `WorldHistory` dokumentiert wird; sowie (3) [`MultiSocietyEngine`](../../../core/multi_society_engine.py#L62-L691), die Nachbargesellschaften mit unterschiedlicher Ausstattung co-simuliert (`soc_forja_alta`, `soc_valle_fluvial`, `soc_isla_bruma`) und dabei divergente Spezialisierung, Handel und Lizenz-Tantiemen, Embargos, Konflikte, **Technologie-Hybridisierung**, **asynchronen Epochenversatz** und **Fachkräfte-Diaspora nach Kollaps** hervorbringt.

Wir validieren alle drei Garantien empirisch in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json): (a) In `CS-02` (1 Jahr, `seed=2026`) liefern die drei Pfade **`53×week`, `13×month` und `1×year` bit-identische Endzustände** (`calendar_year_end = 1201`, `annual_pulse_counter = 1`, `population_end = 206`, `births = 1`, `deaths = 0`, `marriages = 0`); (b) in `CS-05` (`300 Jahre`, `1200 → 1500`) verarbeitet die Engine `850` dynamische Geburten, `795` Todesfälle mit 7-Schichten-Nachlass und `3.100` Ereignisse bei begrenztem sublinearem Aufwand von **`38,1–52,1 ms/Jahr`** unter `tracemalloc`-Profiling (**`12,18 ms/Jahr`** real ohne Profiler in der Zwillingswelt, `3,65 s` für 3 Jahrhunderte), einem RAM-Peak von **`13,91 MB`** (`tracemalloc`) und einer SQLite-Datei von **`7,16 MB`** (`save = 555 ms`, `load = 227 ms`); und (c) im Multi-Gesellschafts-Ökosystem tauschen `soc_forja_alta` (`openness = 0,72`) und `soc_valle_fluvial` (`openness = 0,78`) Techniken aus, hybridisieren `hybrid_irrigacion_e_hid__metalurgia_y_maq` und erreichen **`future_2500`** (`wealth = 16.978` bzw. `17.382`), während `soc_isla_bruma` (`openness = 0,22`, Barriere `0,72–0,88`) **alle 3 Innovationen aus kulturellem Widerstand ablehnt** und in **`aethelgard_medieval`** verharrt — ein realer asynchroner Versatz von `2` Epochen (`Wohlstandskluft = 2,16×`, `Bevölkerung = 4,50×`).

**Schlüsselwörter:** *Multiskalen-Simulation, Zeitrhythmus-Invarianz, Longue Durée, Nicht-Deterministische Übergänge, Autonome Soziale Deliberation, Multi-Gesellschafts-Ökosystem, Technologie-Hybridisierung, Asynchroner Versatz, Computergestützte Kliodynamik.*

---

## 1. Wissenschaftliche Motivation: Die *Longue Durée* Meistern ohne Agenten-Autonomie zu Opfern

Der Historiker Fernand Braudel [1] unterschied drei simultane Rhythmen menschlicher Geschichte: die Kurzzeit des Ereignisses (*événementielle*: ein Dialog, ein Sturm, eine Abstimmung), die mittlere Zeit der Konjunktur (*conjoncture*: Ernten, Preiszyklen, Berufslaufbahnen) und die **lange Dauer** (*longue durée*: Generationswechsel, Reifung von Institutionen, Divergenz benachbarter Zivilisationen). In agentenbasierter Simulation und diskreter Ereignissystemtheorie (*DEVS*, Zeigler et al. [2]) erfordert die widerspruchsfreie Kopplung dieser drei Skalen die Lösung dreier Kernprobleme:

1. **Invarianz gegenüber der Schrittgranularität (PFC §15.4):** Beobachtet ein Forscher ein Jahr in `53` Wochenschritten (`week`), ein zweiter in `13` Monatsschritten (`month`) und ein dritter in einem einzigen Jahressprung (`year`), müssen Makrodemografie und Kalender konsistent und invariant bleiben — niemals dürfen Geburten- oder Wissenschaftsraten um `52×` anwachsen, bloß weil eine feinere Zeitskala gewählt wurde.
2. **Ablehnung des chronologischen Determinismus (PFC §6.1–6.2):** Wie Diamond [3], Mokyr [4], Acemoglu & Robinson [5] sowie die Kliodynamik Turchins (*Seshat* [6]) dokumentieren, ist technologischer oder institutioneller Epochenwandel **keine Funktion der Jahreszahl**. Eine technisch leistungsfähige Gesellschaft mit starkem Zunftwiderstand kann einen Übergang aufschieben oder ablehnen, den eine offenere Gesellschaft Jahrzehnte früher vollzieht.
3. **Asynchrone Interaktion heterogener Zivilisationen (PFC §7):** Keine Gesellschaft entwickelt sich im Vakuum. Handel, kulturelle Barrieren, Fachkräftemigration, Technologie-Hybridisierung und Krisen-Diasporen erzeugen reale Asymmetrien, in denen Gesellschaften verschiedener Epochen koexistieren, Handel treiben oder einander blockieren [3, 7, 8].

---

## 2. Multiskalen-, Deliberations- und Multi-Gesellschafts-Architektur

**Abbildung 1** fasst die drei in [`core/multiscale_engine.py`](../../../core/multiscale_engine.py) und [`core/multi_society_engine.py`](../../../core/multi_society_engine.py) integrierten Blöcke zusammen.

![Multiskalen-Architektur, Nicht-Deterministische Übergänge und Multi-Gesellschafts-Ökosystem](images/v2_04_fig01_arquitectura_multiescala_y_multisociedad.svg)

*Abbildung 1. Integration der drei zeitlichen und zivilisatorischen Schichten von NPC Cognitive Lab v2.0: (1) kontinuierliche 7-Skalen-Leiter mit invariantem Jahrespuls-Akkumulator, (2) nicht-deterministischer Evaluator mit 6 Bedingungen + autonomer Bürgerdeliberation (`adopt`/`debate`/`resist`), und (3) Multi-Gesellschafts-Ökosystem mit Spezialisierung, Hybridisierung, asynchronem Versatz und Kollaps-Diaspora.*

---

## 3. Kontinuierliche Zeitkompression und Zeitrhythmus-Invarianz (§15.4)

### 3.1. Die 7 Kontinuierlichen Skalen und der Jahrespuls-Akkumulator

[`TIME_SCALES_TICKS`](../../../core/multiscale_engine.py#L25-L33) definiert ein exaktes Kontinuum über dem operativen Kalender der jeweiligen Epoche (`96` Ticks/Tag, `365` Tage/Jahr in Aethelgard, dynamisch konfigurierbar über `ws.chronos`):

| Skala (`scale`) | Ticks pro Schritt | Zeitäquivalent | Haupteinsatz in der Simulation |
| :--- | :---: | :---: | :--- |
| `tick` | `1` | `15` Minuten | Raumdialog, Bewegung, Mikro-Ereignisse |
| `day` | `96` | `24` Stunden | Zirkadiane Zyklen, Tagesmarkt, *Dreaming*-Schlaf |
| `week` | `672` | `7` Tage | Verlauf von Klimakrisen, Wochenhandel |
| `month` | `2.880` | `30` Tage | Saisonales Monitoring (`CS-02`), Werkstattversuche |
| `year` | `35.040` | `365` Tage | Demografie-Pulse, Lebensläufe, autonome Wissenschaft |
| `decade` | `350.400` | `10` Jahre | Generationswechsel (`CS-03`), institutionelle Reifung |
| `century` | `3.504.000` | `100` Jahre | Säkulare Geschichte (`CS-04`, `CS-05`), Monument-Vergessen |

Um **Zeitrhythmus-Invarianz** zu garantieren, entkoppelt [`MultiscaleSimulationEngine.advance_compressed()`](../../../core/multiscale_engine.py#L564) das feine Vorrücken der Uhr (`ws.chronos.tick`) vom Auslösen jährlicher Makroprozesse (Altern, Sterblichkeit mit 7-Schichten-Erbe, nicht-blutsverwandte Ehen unter Beachtung von `CLOSE_BLOOD_CODES`, Geburten, komprimierte Wissenschaftspulse und Multi-Gesellschafts-Zyklen):

```mermaid
flowchart TD
    REQ["advance_compressed(scale, steps, seed)"] --> TICKS["Berechne total_ticks = steps * TIME_SCALES_TICKS[scale]"]
    TICKS --> ACC["Aktualisiere kontinuierlichen Zeitakkumulator + Chronos-Kalender"]
    ACC --> CHK{"Vollständige Jahresschwelle (days_per_year) überschritten?"}
    CHK -->|"Nein (z. B. week 1..51)"| SUB["Nur kontinuierlicher Uhr-/Klimafortschritt + Intervallprotokoll"]
    CHK -->|"Ja (je überschrittenem exaktem Jahr)"| PULSE["Erhöhe _annual_pulse_counter und seede RNG(seed, pulse_idx)"]
    PULSE --> DEMO["Altern -> Mortalität (7 Schichten) -> Ehen -> Geburten"]
    DEMO --> SCI["Komprimierter Wissenschaftspuls + Institutionen + Monumente (50 J.)"]
    SCI --> MSOC["step_inter_society_cycle() + advance_era_coexistence()"]
    MSOC --> INT{"Unterbrechung durch kritisches Ereignis oder auto_deliberate_era?"}
    INT -->|"Ja"| LOG["Schließe prüfbares CompressionIntervalLog (ms, Geb., Tod., Ereign.)"]
    INT -->|"Nein"| LOG
```

Jede Ausführung erzeugt ein [`CompressionIntervalLog`](../../../core/multiscale_engine.py#L37-L71) mit `start_tick`, `end_tick`, `population_start/end`, `births_count`, `deaths_count`, `legacies_processed`, `lost_skills_count`, `inventions_count`, `elapsed_wall_ms` und allen erzeugten Ereignis-IDs.

### 3.2. Empirische Invarianzprüfung (`CS-02`) und 300-Jahre-Profiling (`CS-05`)

**Abbildung 2** zeigt die beiden anspruchsvollsten quantitativen Nachweise der Multiskalen-Engine: bit-identische Invarianz in `CS-02` (Panel A) sowie Stabilität von Demografie, CPU (`ms/Jahr`) und RAM (`tracemalloc`) über drei Jahrhunderte in `CS-05` (Panel B).

![Zeitrhythmus-Invarianz und 300-Jahre-Skalen-Profiling](images/v2_04_fig02_invarianza_ritmo_y_rendimiento_300a.svg)

*Abbildung 2. Panel A: kontrollierter Test PFC §15.4 (`CS-02`, `seed=2026`) mit bit-identischen Ergebnissen über `53×week`, `13×month` und `1×year`, neben dem realen 300-Jahre-Ressourcenprofil (`13,91 MB` RAM, `52,05 ms/Jahr`, SQLite `7,16 MB`). Panel B: vollständige Bevölkerungsdynamik Aethelgards (`1200 → 1500`: Generationen-Flaschenhals `1250`, Erholung und stabiles Gleichgewicht am Deckel `260`) sowie stabile Latenz je simuliertem Jahr.*

| Zeitmarke (`CS-05`, `seed=2026`) | Jahr | Lebende Bev. | Geburten kum. | Todesfälle kum. | Ereignisse ges. (Archiv.) | Ø Latenz (`ms/Jahr`) | Multi-Gesell.-Versatz (`lag`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`J0` (Start)** | `1200` | `205` | `0` | `0` | `0` (`0`) | `—` | `False` (`3/3` mittelalt.) |
| **`J50` (Ablösung Gründerkohorte)** | `1250` | `93` | `71` | `183` | `412` (`0`) | `44,32` | **`True`** (`2` in `2500`, `1` in `1200`) |
| **`J100` (Generationen-Expansion)** | `1300` | `128` | `164` | `241` | `739` (`0`) | `38,09` | **`True`** |
| **`J150` (Vollständige Erholung)** | `1350` | `207` | `317` | `315` | `1.192` (`0`) | `41,24` | **`True`** |
| **`J200` (Tragfähigkeitsdeckel)** | `1400` | `260` | `502` | `447` | `1.804` (`604`) | `45,47` | **`True`** |
| **`J250` (Aktives Kaltarchiv)** | `1450` | `260` | `681` | `626` | `2.448` (`1.248`) | `49,89` | **`True`** |
| **`J300` (Dreihundertjahrfeier)** | `1500` | **`260`** | **`850`** | **`795`** | **`3.100` (`1.900`)** | **`52,05`** | **`True`** · RAM-Peak **`13,91 MB`** |

Zwei wissenschaftliche Beobachtungen ragen in dieser Zeitreihe hervor:
1. **Nicht-triviale Demografiekurve (Flaschenhals + Erholung):** Zwischen `1200` und `1250` sinkt die Bevölkerung beim Ableben der 205 Gründerbewohner organisch auf `93` Lebende ab, erholt sich dann bis `1350` auf `207` und stabilisiert sich am konfigurierten Deckel von `260` Einwohnern (`850` Geburten gegenüber `795` Todesfällen in drei Jahrhunderten) — ohne Aussterben und ohne unkontrollierte Explosion.
2. **Sublineare Rechenskalierbarkeit:** Dank der zerstörungsfreien indexierten Archivierung (`max_events = 1200` in `CS-05`) bewegt sich der Aufwand je simuliertem Jahr unter `tracemalloc` lediglich zwischen `38,09` und `52,05 ms/Jahr` — `15,61 s` reine Kompression (`17,57 s` Gesamtwandzeit) bei **`13,91 MB`** RAM-Spitze; ohne den Overhead des `tracemalloc`-Tracers absolviert die Zwillingswelt (`twin_world`) die **3 Jahrhunderte in `3,65 s` reiner Kompression (`12,18 ms/Jahr`)** — samt vollständiger SQLite-Persistenz von **`7.328 KB`** (`save = 555 ms`, `load = 227 ms`, `invariant_ok = True`).

---

## 4. Nicht-Deterministische Epochenübergänge und Autonome Bürgerdeliberation (§6)

![Illustration zur Autonomen Gesellschaftlichen Epochendeliberation und dem Inter-Gesellschafts-Versatz](../images/v2_04_deliberacion_y_desfase_asincrono.jpg)

*Abbildung 3. Visuelle Darstellung der nicht-deterministischen Bürgerdeliberation über einen Epochenwechsel und der Handels-/Embargogrenze zwischen Gesellschaften unterschiedlicher kultureller Offenheit.*

### 4.1. Die 6 Nach Evolutionsdistanz Skalierten Strukturbedingungen

[`EraTransitionEvaluator.evaluate_transition_readiness()`](../../../core/multiscale_engine.py#L187-L347) prüft sechs objektive Dimensionen der lebenden Welt mit dynamischen Schwellen gemäß `era_distance = max(0, rank(target) - rank(current))` ([`_requirements_for_transition()`](../../../core/multiscale_engine.py#L88-L184)):

1. **`technical_capacity` (obligatorisch):** Mindestanzahl validierter Technologien (`1` bis `12`), emergenter Materialien (`1` bis `8`), Iterationen `v2+` (`0` bis `4`), Hochtemperaturenergie (`≥ 900 °C`, Pflicht ab Distanz `≥ 2` oder Ziel `future_2500`) sowie elektrische Kapazität / fortgeschrittene Energieerzeugung (Pflicht für Distanz `3` oder `→ future_2500` ab Distanz `2`).
2. **`economic_capacity`:** Gütervielfalt in `CityResourceMarket` und mittlere Liquidität der Bewohner.
3. **`institutional_capacity`:** Mindestzahl aktiver Institutionen (`2` bis `4`: Schulen, Archive, Räte, Gilden).
4. **`demand_pressure`:** Unterschiedliche gelöste Probleme, abgestimmte Anträge und Bevölkerungsmasse.
5. **`diffusion_reach`:** Kumulierte Technologie-Nutzer (`3` bis `18`) und archivierte Technikdokumente.
6. **`stability_or_pressure`:** Mindestvolumen rückverfolgbarer historischer Ereignisse (`5` bis `60`) und lebende Bevölkerung.

Der Wahrheitswert `eligible` wird nur aktiv, wenn **zwingend** `technical_capacity` sowie mindestens `min_met ∈ {4, 5, 6}` der 6 Bedingungen erfüllt sind, bei explizitem **`forced_by_calendar = False`**.

### 4.2. Autonome Bürgerabstimmung und Protokollierung von Minderheiten-Dissens

Selbst bei `eligible = True` erfolgt der Übergang **nicht automatisch**: [`deliberate_era_transition_autonomously()`](../../../core/multiscale_engine.py#L430-L543) beruft eine repräsentative Stichprobe von bis zu `12` lebenden Bürgern (vorrangig hydrierte Agenten) ein und berechnet jede individuelle Haltung `stance` aus dem realen Agentenzustand:

$$\text{stance}_i = \underbrace{(+0{,}28 \text{ falls eligible sonst } -0{,}25)}_{\text{strukturelle Reife}} + \underbrace{0{,}35 \cdot \mathbb{I}[\text{Nutzer}]}_{\text{Technikpraxis}} + \underbrace{0{,}28 \cdot \mathbb{I}[\text{Innov.-Werte}]}_{\text{Offenheit}} - \underbrace{0{,}26 \cdot \mathbb{I}[\text{Vorsicht/Ordnung}]}_{\text{Konservatismus}} + \underbrace{(+0{,}14 \text{ falls } S_i \ge 65;\; -0{,}16 \text{ falls } S_i < 20)}_{\text{Solvenz}}$$

Jeder Abstimmende votiert `adopt` ($\text{stance} \ge 0{,}22$ und `eligible`), `resist` ($\text{stance} \le -0{,}18$) oder `debate` (Übergangszone). Die kollektive Auflösung folgt dem nachstehenden Sequenzdiagramm und trägt zudem die **divergente Wahrnehmung der überstimmten Minderheit** in `WorldHistoryEngine` ein ([`Zeilen 522–537`](../../../core/multiscale_engine.py#L522-L537)):

```mermaid
sequenceDiagram
    participant Sim as "Multiscale / API / CLI"
    participant Eval as "EraTransitionEvaluator"
    participant Pop as "Bis zu 12 Lebende Wähler + Governance"
    participant WS as "WorldServer (switch_era)"
    participant Hist as "WorldHistoryEngine"

    Sim->>Eval: deliberate_era_transition_autonomously(ws, target_era_id)
    Eval->>Eval: evaluate_transition_readiness() -> 6 Bedingungen (forced_by_calendar=False)
    Eval->>Pop: Berechne stance_i (Werte, Fraktion, Tech-Nutzung, Liquidität)
    Pop-->>Eval: vote_tally { adopt, debate, resist } + Einzelbegründungen
    alt eligible UND adopt > resist + 0.5 * debate
        Eval->>WS: switch_era(target_era_id) -> startet graduelle Koexistenz
    else resist > adopt UND resist >= debate
        Eval->>Hist: record_event("political_decision", "Gesellschaft widersteht Übergang")
    else Keine bindende Mehrheit
        Eval->>Hist: record_event("political_decision", "Versammlungen debattieren ohne Beschluss")
    end
    Eval->>Hist: record_perception(last_eid, observer="Minderheitssektor", distortion="interpretation")
    Eval-->>Sim: Ergebnis + vote_tally + prüfbare Einzelstimmen
```

---

## 5. Multi-Gesellschafts-Ökosystem: Divergenz, Hybridisierung, Asynchroner Versatz & Diaspora (`core/multi_society_engine.py`)

Der abschließende Baustein der säkularen Architektur co-simuliert **mehrere benachbarte Gesellschaften parallel** — jede zusätzlich hinterlegt durch ein vollständiges deklaratives JSON-Weltpaket unter [`worlds/soc_forja_alta/`](../../../worlds/soc_forja_alta/manifest.json), [`worlds/soc_valle_fluvial/`](../../../worlds/soc_valle_fluvial/manifest.json) und [`worlds/soc_isla_bruma/`](../../../worlds/soc_isla_bruma/manifest.json).

### 5.1. Gleichung für Selektive Adoption vs. Kulturellen Widerstand

In [`step_inter_society_cycle()`](../../../core/multi_society_engine.py#L204-L463) bewertet jedes Gesellschaftspaar mit offener Route den Transfer jeder bekannten Technologie `tid` über den Adoptionsantrieb:

$$\text{adoption\_drive} = \text{openness}_{\text{dst}} \cdot (1 - \text{knowledge\_barrier}) \cdot \bigl(0{,}6 + 0{,}4 \cdot \max(0,\, \text{diplomacy})\bigr)$$

- Gilt $\text{adoption\_drive} \ge 0{,}35$: Die Zielgesellschaft **adoptiert** die Technik (`inter_society_tech_exchange`).
- Gilt $\text{adoption\_drive} < 0{,}35$ und $\text{openness}_{\text{dst}} < 0{,}30$: Die Zielgesellschaft **lehnt sie explizit aus kulturellem Widerstand ab** (`rejected_tech_ids`, `inter_society_tech_resistance`).
- **Technologie-Hybridisierung ([`Zeilen 369–416`](../../../core/multi_society_engine.py#L369-L416)):** Unterhalten zwei offene Gesellschaften ($\text{openness} \ge 0{,}55$) gute Diplomatie ($\ge 0{,}25$) bei niedriger Wissensbarriere ($\le 0{,}50$) und komplementären Spezialisierungen (`spec_a ≠ spec_b`), synthetisieren sie eine **neue Hybridtechnologie** (`hybrid_<spec_a>__<spec_b>`), erhöhen ihren `innovation_index` (`+0,40`), verzeichnen ein Ereignis `innovation` (`certainty = 0,92`) und erzeugen eine **neue emergente Kulturpraktik** (`Wissensbegegnung ...`) in `GenerationalContinuityEngine`.
- **Asynchroner Epochenaufstieg ([`Zeilen 419–436`](../../../core/multi_society_engine.py#L419-L436)):** Jede Gesellschaft steigt unabhängig in `ERA_STAGE_ORDER` auf, sobald sie gleichzeitig `innovation_index ≥ 1,6`, `wealth ≥ 800`, `openness ≥ 0,55` und `≥ 2` bekannte Technologien erfüllt.
- **Live-Handel, Tantiemen, Embargos und Kollaps-Diaspora:** [`execute_inter_society_trade()`](../../../core/multi_society_engine.py#L498-L595) importiert Spezialitäten der Nachbarn direkt in `CityResourceMarket` (*Gehärteter Barren der Hochgipfel*, *Talschleuse & Edelgetreide des Tals*, *Kartografie & Konserven der Nebelinsel*), exportiert eigene Technologien gegen Tantiemen oder verhängt Embargos; fällt hingegen eine Gesellschaft auf `wealth ≤ 20` oder `population ≤ 12` (`status = "collapsed"`), emigrieren ihre überlebenden Spezialisten automatisch (`migrate_specialist()`) samt ihrer Technologie in eine offene Nachbargesellschaft.

### 5.2. Reale Empirische Ergebnisse nach 300 Jahren (`CS-05`, Jahr `1500`)

**Abbildung 4** und der folgende Beziehungsgraph dokumentieren den exakten Endzustand der drei Gesellschaften in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`CS-05_300_years_and_twins.primary_world.multi_society_overview`):

![Reales Multi-Gesellschafts-Ökosystem nach 300 Jahren — Asynchroner Versatz und Hybridisierung](images/v2_04_fig03_ecosistema_multisociedad_y_desfase.svg)

*Abbildung 4. Panel A: realer Graph von Austausch, Hybridisierung und kulturellem Widerstand im Jahr `1500` (`CS-05`). Panel B: über 3 Jahrhunderte kumulierte sozioökonomische Kluft zwischen offenen Gesellschaften (`future_2500`) und isolierter Gesellschaft (`aethelgard_medieval`). Panel C: Matrix dynamischer Anforderungen nach Evolutionsdistanz in `EraTransitionEvaluator`.*

```mermaid
graph LR
    FA["Konföderation Forja Alta<br/>Epoche: future_2500 · Bev.: 416<br/>Wohlstand: 16.978 · Innov.: 40,0"]
    VF["Liga Valle Fluvial<br/>Epoche: future_2500 · Bev.: 1.378<br/>Wohlstand: 17.382 · Innov.: 34,0"]
    IB["Insel-Enklave Isla de la Bruma<br/>Epoche: aethelgard_medieval (LAG -2)<br/>Bev.: 306 · Wohlstand: 8.048 · Innov.: 12,0"]

    FA <-->|"Allianz dipl=+0,65 · Barriere=0,20<br/>Vol.=897,5 · drive=0,54<br/>HYBRID hybrid_irrigacion__metalurgia"| VF
    VF -.->|"dipl=+0,15 · Barriere=0,72 · Vol.=495,5<br/>drive=0,04 -> 3 TECHS ABGELEHNT"| IB
    FA x--x|"Route gesperrt · dipl=-0,10 · Barriere=0,88<br/>Vol.=2,0 (De-facto-Embargo)"| IB
```

| Gesellschaft (`society_id`) | Epoche Start → Ende (`1500`) | Offenheit (`openness`) | Bevölkerung (`1200 → 1500`) | Wohlstand (`1200 → 1500`) | `innovation_index` | Bekannte Technologien (`Abgelehnt`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`soc_forja_alta`** | `medieval` → **`future_2500`** | `0,72` | `95` → **`416`** | `640` → **`16.978`** | **`40,0`** | `forja_alta_presion`, `canales_hidraulicos`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** (`0` abgel.) |
| **`soc_valle_fluvial`** | `medieval` → **`future_2500`** | `0,78` | `140` → **`1.378`** | `720` → **`17.382`** | **`34,0`** | `canales_hidraulicos`, `forja_alta_presion`, **`hybrid_irrigacion_e_hid__metalurgia_y_maq`** (`0` abgel.) |
| **`soc_isla_bruma`** | `medieval` → **`aethelgard_medieval`** | **`0,22`** | `55` → **`306`** | `310` → **`8.048`** | `12,0` | `navegacion_estelar_local` (**`3` abgelehnt:** `canales`, `forja`, `hybrid`) |

Das Resultat bestätigt empirisch eine Kernhypothese der vergleichenden Wirtschaftsgeschichte [3, 5]: Unter exakt denselben universellen Regeln **genügen kulturelle Abschottung (`openness = 0,22`) und epistemische Barrieren (`0,72–0,88`), um einen zivilisatorischen Versatz von zwei vollen Epochen**, eine Wohlstandskluft von **`2,16×`** (`17.382` vs. `8.048`) und eine Bevölkerungskluft von **`4,50×`** (`1.378` vs. `306`) hervorzubringen — bei gleichzeitiger Bewahrung der lokalen technischen Identität und Autonomie der Inselenklave (*lokale Sternennavigation*).

---

## 6. Bekannte Grenzen und Anknüpfung in der Serie v2

1. **Makro- vs. Mikro-Auflösung bei Nachbargesellschaften:** Während die Hauptwelt (`Aethelgard`) ihre `205–260` individuellen NPCs samt Genealogien, 6-modalem Kortex und 7-Schichten-Nachlässen simuliert, entwickeln sich die Nachbargesellschaften innerhalb von `MultiSocietyEngine` auf einer hoch performanten Meso-Makro-Ebene (`O(S²)` pro Puls), die an Markt und Geschichte der Hauptwelt gekoppelt ist. Jede Nachbargesellschaft lässt sich jedoch jederzeit über `POST /api/v2/world/reset` oder `--world soc_forja_alta` mit ihrem Paket `worlds/soc_*/` zur vollständigen Hauptwelt befördern.
2. **Deterministische Aufstiegsschwelle der Nachbargesellschaften:** In `MultiSocietyEngine` nutzt der Epochenaufstieg der Nachbarn ein kompaktes Kriterium (`innovation_index ≥ 1,6`, `wealth ≥ 800`, `openness ≥ 0,55`, `≥ 2` Techs), das den Aufstieg von `Forja Alta` und `Valle Fluvial` bis `future_2500` innerhalb der ersten `50` komprimierten Jahre beschleunigte; eine Kalibrierung der Steigung von `innovation_index` im Dekadenmaßstab ermöglicht feiner abgestufte Übergänge (`medieval → 2026 → 2500`) über mehrere Jahrhunderte.
3. **Brücke zu `V2-05` und `V2-06`:**
   - In **[V2-05 (🇪🇸)](../05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** seziert die Studie den **Welthistoriker (§16)**, der dieses gesamte säkulare Geflecht (`3.100` Ereignisse, `1.900` archiviert, `3` Gesellschaften, `8` Generationen) in prüfbare forensische Chroniken mit `100 %` Live-*Grounding* (`14/14` mit `command-a`) verdichtet.
   - In **[V2-06 (🇪🇸)](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md)** schließen wir die Hauptreihe mit den 8 PFC §18.1-Dimensionen, Produktions-Engineering und dem Sicherheitshardening-Post-Mortem aus Block 18 ab.

---

## 7. Wissenschaftliche Referenzen, Quellcode und Datensätze

### 7.1. Wissenschaftliche und Technische Literatur

1. **Braudel, F. (1958).** *Histoire et Sciences sociales : La longue durée.* Annales. Histoire, Sciences Sociales, 13(4), 725–753. https://doi.org/10.3406/ahess.1958.2781
2. **Zeigler, B. P., Muzy, A., & Kofman, E. (2018).** *Theory of Modeling and Simulation: Discrete Event & Iterative System Computational Foundations* (3. Aufl.). Academic Press. https://doi.org/10.1016/C2016-0-03987-6
3. **Diamond, J. (1997).** *Guns, Germs, and Steel: The Fates of Human Societies.* W. W. Norton & Company.
4. **Mokyr, J. (1990).** *The Lever of Riches: Technological Creativity and Economic Progress.* Oxford University Press.
5. **Acemoglu, D., & Robinson, J. A. (2012).** *Why Nations Fail: The Origins of Power, Prosperity, and Poverty.* Crown Business.
6. **Turchin, P., Whitehouse, H., François, P., Slingerland, E., & Collard, M. (2012).** *A Historical Database of Sociocultural Evolution (Cliodynamics / Seshat).* Cliodynamics, 3(2), 271–293. https://doi.org/10.21237/C7clio3215770
7. **Turchin, P., Currie, T. E., Whitehouse, H., et al. (2018).** *Quantitative Historical Analysis Uncovers a Single Dimension of Complexity That Structures Global Variation in Human Social Organization.* PNAS, 115(2), E144–E151. https://doi.org/10.1073/pnas.1708800115
8. **Rogers, E. M. (2003).** *Diffusion of Innovations* (5. Aufl.). Free Press.
9. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up.* MIT Press.
10. **Schelling, T. C. (1978).** *Micromotives and Macrobehavior.* W. W. Norton & Company.
11. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves.* Free Press.
12. **Ostrom, E. (1990).** *Governing the Commons: The Evolution of Institutions for Collective Action.* Cambridge University Press. https://doi.org/10.1017/CBO9780511807763
13. **North, D. C. (1990).** *Institutions, Institutional Change and Economic Performance.* Cambridge University Press.
14. **Grimm, V., Railsback, S. F., Vincenot, C. E., et al. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models.* JASSS, 23(2), 7. https://doi.org/10.18564/jasss.4259
15. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
16. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691
17. **Weinan, E. (2011).** *Principles of Multiscale Modeling.* Cambridge University Press. https://doi.org/10.1017/CBO9780511977329
18. **Boyd, R., & Richerson, P. J. (1985).** *Culture and the Evolutionary Process.* University of Chicago Press.

### 7.2. Direkte Rückverfolgbarkeit zu Quellcode, Paketen, Tests und Datensätzen

- **Multiskalen-Engine & Nicht-Deterministischer Evaluator:** [`core/multiscale_engine.py`](../../../core/multiscale_engine.py) (`TIME_SCALES_TICKS`, `CompressionIntervalLog`, `EraTransitionEvaluator._requirements_for_transition`, `evaluate_transition_readiness`, `enact_or_defer_transition`, `deliberate_era_transition_autonomously`, `MultiscaleSimulationEngine.advance_compressed`).
- **Multi-Gesellschafts-Engine:** [`core/multi_society_engine.py`](../../../core/multi_society_engine.py) (`ERA_STAGE_ORDER`, `SocietyProfile`, `InterSocietyRelation`, `MultiSocietyEngine`, `migrate_specialist`, `step_inter_society_cycle`, `execute_inter_society_trade`, `_inject_inter_society_imports`).
- **Weltpakete der 3 Nachbargesellschaften:** [`worlds/soc_forja_alta/manifest.json`](../../../worlds/soc_forja_alta/manifest.json), [`worlds/soc_valle_fluvial/manifest.json`](../../../worlds/soc_valle_fluvial/manifest.json), [`worlds/soc_isla_bruma/manifest.json`](../../../worlds/soc_isla_bruma/manifest.json).
- **REST-API-Routen & Seed-Komparator:** [`core/api_routes.py`](../../../core/api_routes.py) (`GET /api/v2/multiscale`, `/api/v2/societies`, `/api/v2/compare_seeds`, `POST /api/v2/multiscale/advance`, `/api/v2/societies/step`, `/api/v2/societies/trade`) und [`core/services/era_world_service.py`](../../../core/services/era_world_service.py) (`compare_civilization_seeds`).
- **Experimentalsuiten & Offizieller Empirischer Datensatz:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) (`run_cs02_1_year`, `run_cs05_300_years_and_twins`) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Automatisierte Testsuiten:** [`tests/test_bloque4_multiscale_rules.py`](../../../tests/test_bloque4_multiscale_rules.py), [`tests/test_bloque8_v2_product_leap.py`](../../../tests/test_bloque8_v2_product_leap.py), [`tests/test_bloque13_pfc_complete.py`](../../../tests/test_bloque13_pfc_complete.py), [`tests/test_bloque16_pfc_100_closure.py`](../../../tests/test_bloque16_pfc_100_closure.py).
- **Verwandte Artikel:** [Artikel V2-01 — Universelle Multi-Epochen-Engine](01_motor_multiepoca_y_topologia_declarativa.md) · [Artikel V2-02 — Kausale Geschichte & Kontinuität](02_historia_causal_percepciones_y_continuidad_generacional.md) · [Artikel V2-03 — Autonome Wissenschaft & Sandbox-DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [Artikel V2-05 — Der Welthistoriker (§16, 🇪🇸)](../05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md).

---

[⬅️ V2-03: Autonome Wissenschaft & Sandbox-DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [🏠 Index Serie V2](README.md) · [▶️ V2-05: Der Welthistoriker (§16, 🇪🇸)](../05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [⏳ Langzeitstudien (🇪🇸)](../estudios_longitudinales/README.md) · [📚 Haupt-README](../../../README.de.md)
