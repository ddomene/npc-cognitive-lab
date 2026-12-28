# CS-02 · Horizont 1 Jahr — Vollständiger Jahreszyklus und Multiskalen-Invarianz

> **Subserie der Langzeit-Fallstudien über Aethelgard v2 (`CS-02` von `05`)**  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../../estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [🇬🇧 English](../../en/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [🇫🇷 Français](../../fr/estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · 🇩🇪 **Deutsch**  
> **Horizont:** `1 Sonnenjahr` (`365 Tage` · `35.040` Ticks · `Jahr 1200 → 1201 n. Chr.`) · **Status:** ✅ Veröffentlicht · **Seed:** `seed = 2026`  
> **Offizieller Datensatz:** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (`CS-02_1_year`, `rhythm_invariance_test.invariance_ok = true`, `160,85 ms` gesamt)

[⬅️ CS-01: Horizont 90 Tage (V2 vs. V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🏠 Index Langzeitstudien](README.md) · [▶️ CS-03: Horizont 25 Jahre (1 Generation) (🇪🇸)](../../estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) · [📚 Index Serie V2](../README.md) · [🏠 Haupt-README](../../../../README.de.md)

---

![Titelbild CS-02: Jahreszeiten-Astrolabium M1-M12 und Zeitskalen-Invarianz 53xweek == 13xmonth == 1xyear](images/cs_02_portada_horizonte_1_ano_invariancia.svg)
*Titelbild CS-02: Jahreszeiten-Astrolabium der 12 Monate des ersten Sonnenjahres von Aethelgard (links, mit den monatlichen Klimakrisen-Pulsen, der Sommerruhe `M7–M9` und dem abschließenden Jahrespuls in `M12`) sowie exakte Konvergenz der drei Invarianz-Uhren `53×week`, `13×month` und `1×year` auf einen bit-identischen demografischen Zustand im Jahr `1201` (rechts).*

---

## Zusammenfassung

Während `CS-01` (`90 Tage`) die direkte Äquivalenz und Überlegenheit von V2 gegenüber V1 bei mikro-täglicher Auflösung validierte, bürge ein ungesicherter Sprung von `90` Tagen auf `25`, `125` oder `300` Jahre ein fatales methodisches Risiko in der Multiskalen-Modellierung: **die Drift durch Zeitdiskretisierung**. Wenn das schrittweise Vorrücken einer Welt Woche für Woche eine andere Demografie erzeugt als Monat für Monat oder Jahr für Jahr, wäre jede mehrhundertjährige historische Schlussfolgerung ein Artefakt der Schrittweite und keine emergente Eigenschaft der Gesellschaft (Zeigler et al., 2018; Weinan, 2011).

Die Fallstudie **`CS-02` (`1 Jahr` = `365 Tage` = `35.040` Ticks)** schließt dieses Bindeglied durch zwei komplementäre, vollständig organische Experimente (ohne künstliche Eingriffe oder erzwungene Krisen), die in insgesamt **`160,85 ms`** ausgeführt werden (`seed = 2026`):

1. **Vollständiger monatlicher Jahreszyklus (`M0 → M12`):** `12` Schritte `month` (je `30` Tage) plus `5` Schritte `day` vollenden die exakt `365` Sonnentage (`Jahr 1200 → 1201`) in **`18,27 ms` reiner Kompression (`18,31 ms/Jahr`, `0` hydrierte Agenten im RAM)** — was für eine gesamte Generation von `25` Jahren lediglich `457,75 ms` projiziert. Das Jahr zeigt eine klare organische Klimasaisonalität (`8` Routenschocks in Winter/Frühling/Herbst gegenüber **`0` Krisen während der Sommerruhe `M7–M9`**) und schließt in `M12` (`T-35040`) mit der ersten organischen Eheschließung (`11 → 12`) und der ersten Geburt (`205 → 206`).
2. **Kontrollierter Test der Zeitskalen-Invarianz (PFC §15.4):** Drei identische, frisch initialisierte Welten, die über **`53×week`** (`35.616` Ticks, `32,30 ms`), **`13×month`** (`37.440` Ticks, `34,28 ms`) und **`1×year`** (`35.040` Ticks, `34,34 ms`) fortgeschrieben werden, konvergieren auf ein **bit-identisches Ergebnis** (`calendar_year_end = 1201`, `annual_pulse_counter = 1`, `population_end = 206`, `births = 1`, `deaths = 0`, `marriages = 0`, relative Latenzstreuung `6,32 %` (`< 6,4 %`)) und verifizieren `invariance_ok = true`.
3. **Strukturelle Redlichkeit ohne Skriptung:** Die `11` in `M0..M12` registrierten Ereignisse (`4` Typen, `7` heterogene Quellen, `100 %` `hecho_confirmado`) weisen bewusst keine künstlichen Kausalkanten (`causal_edges = 0`), keine erzwungenen Monumente (`0`) und keine verfrühten Technologiesprünge (`0`) auf — bei `0` biografischen Widersprüchen und `grounding_score = 1.0000` (`11/11` verifizierte Zitate).

---

## 1. Das Problem der Zeitdiskretisierung und der Persistente Akkumulator (§15.4)

In ereignisdiskreten Simulatoren mit mehreren Zeitskalen (*Discrete Event System Specification*, DEVS; Zeigler et al., 2018) tritt der häufigste Fehler beim Kombinieren kleiner Schritte (`week`, `month`) mit jährlichen makrobiologischen Prozessen (Altern, Geburten, Sterblichkeit, Generationsübertragung) in zwei gegensätzlichen Formen auf:

- **Abrundungsfehler (Unterabtastung):** Berechnet die Engine `full_years = total_ticks // ticks_per_year` bei jedem Aufruf *zustandslos*, so ergibt das `53`-malige Vorrücken um `1 week` oder `12`-malige Vorrücken um `1 month` (`360` Tage) bei jedem Aufruf `0` volle Jahre: Die Welt schreitet im Kalender voran, ohne jemals zu altern oder einen biologischen Puls auszulösen, und verliert obendrein `5` Tage pro Jahr (`15` Jahre Drift alle `3` Jahrhunderte).
- **Überabtastungsfehler:** Wird hingegen der biologische Puls bei jedem sub-jährlichen Schritt unskaliert und ohne Akkumulation ausgelöst, vervielfachen sich jährliche Sterblichkeit und Fertilität um `12×` oder `52×`, was sofortiges Aussterben oder exponentielle Explosion bewirkt.

Die Architektur von [`MultiscaleSimulationEngine.advance_compressed()`](../../../../core/multiscale_engine.py#L602-L621) löst beide Pathologien über den persistenten Ganzzahl-Akkumulator **`_pending_annual_ticks`** (der auch in SQLite serialisiert wird, um Kontinuität über Speicherstände hinweg zu sichern). Sei $T_{\text{year}} = \text{days\_per\_year} \times \text{ticks\_per\_day}$ (in Aethelgard $365 \times 96 = 35.040$ Ticks) und $\Delta_{\text{scale}}$ die dynamische Dauer des angeforderten Schritts:

$$
T_{\text{eff}} = P_{\text{prev}} + \text{steps} \cdot \Delta_{\text{scale}}, \qquad
Y_{\text{full}} = \left\lfloor \frac{T_{\text{eff}}}{T_{\text{year}}} \right\rfloor, \qquad
P_{\text{new}} = T_{\text{eff}} \bmod T_{\text{year}}
$$

```mermaid
flowchart TD
    IN["advance_compressed(steps, scale, seed)<br/>total_ticks = steps × dynamic_scales[scale]"] --> ACC["T_eff = _pending_annual_ticks + total_ticks<br/>full_years = T_eff // ticks_per_year<br/>new_pending = T_eff % ticks_per_year"]
    ACC --> CHK{"full_years >= 1 ?"}
    CHK -- "Nein (sub-jährlicher Schritt M1..M11)" --> SUB["Erhöht chronos.tick += total_ticks<br/>Bewertet Klima/Routen/Markt des Zeitraums<br/>Speichert _pending_annual_ticks = new_pending"]
    CHK -- "Ja (überschreitet Sonnengrenze 35.040t)" --> LOOP["Schleife y_idx = 0 .. full_years - 1:<br/>_annual_pulse_counter += 1<br/>_run_annual_macro_pulse(rng, pulse_year_idx)"]
    LOOP --> REM["Schreitet restliche rem_ticks (new_pending) voran<br/>Persistiert _pending_annual_ticks = new_pending<br/>Protokolliert CompressionIntervalLog"]
```

Dieses Design entkoppelt die **Beobachtungskadenz der Forschenden** (`week`, `month`, `year`) vollständig von der **physikalischen Frequenz der biologischen Pulse** (exakt `1` Puls je `35.040` akkumulierte Ticks) und bewahrt exakte modulare Ganzzahlarithmetik ohne Gleitkommaabweichungen.

---

## 2. Anatomie des Vollständigen Jahreszyklus (`M0 → M12`, Jahr `1200 → 1201`)

Um zu beobachten, wie sich Aethelgard über ein ganzes Sonnenjahr hinweg entwickelt, ohne eine Gesetzeskrise oder einen manuellen Wissenschaftspuls zu erzwingen, schreitet `run_cs02_1_year()` ([`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L670-L736)) um `12` Schritte `month` (`12 × 2.880 = 34.560` Ticks = `360` Tage) gefolgt von `5` Schritten `day` (`480` Ticks = `5` Tage) voran — insgesamt exakt **`35.040` Ticks (`365` Tage)**.

![Abb. 1: Monatlicher Jahreszyklus M0 → M12 und Stabilisierung der Kompressionskosten](images/cs_02_fig01_ciclo_mensual_m0_m12_y_estacionalidad.svg)
*Abbildung 1: Panel A: kumulierte Ereignisbahn (`0 → 11`) und monatliche Pulse (`Δ`), die die Klimaepisoden in Winter/Frühling/Herbst, die vollständige Sommerruhe in `M7–M9` (`0` Krisen) und den demografischen Sprung beim Überschreiten von `35.040` Ticks in `M12` verdeutlichen. Panel B: Konvergenz der Rechenkosten `avg_ms_per_year` bis zur Stabilisierung bei `18,31 ms/Jahr`.*

### 2.1 Vollständige Monatsreihe (`M0 → M12`) aus `CS-02_1_year.timeline`

| Monat | Tick | Jahr | Population | Geb. / Tod | Ehen | Kum. Ereignisse (`Δ`) | Typen / Quellen | Mittl. Kosten (`ms/Jahr`) | Jahreszeitenphase / Beobachteter Meilenstein |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`M0`** | `0` | `1200` | `205` | `0` / `0` | `11` | `0` (`—`) | `0` / `0` | `0,00` | Basislinie `T = 0` (`CS-00`) |
| **`M1`** | `2.880` | `1200` | `205` | `0` / `0` | `11` | `1` (`+1`) | `1` / `2` | `16,22` | Winter · Erste klimabedingte Routenunterbrechung |
| **`M2`** | `5.760` | `1200` | `205` | `0` / `0` | `11` | `2` (`+1`) | `1` / `2` | `16,71` | Winter · Zweite klimabedingte Marktstörung |
| **`M3`** | `8.640` | `1200` | `205` | `0` / `0` | `11` | `2` (`0`) | `1` / `2` | `23,17` | Übergang Winter→Frühling (transitorischer ms/J-Peak) |
| **`M4`** | `11.520` | `1200` | `205` | `0` / `0` | `11` | `3` (`+1`) | `1` / `2` | `22,93` | Frühling · Dritte logistische Knappheitsepisode |
| **`M5`** | `14.400` | `1200` | `205` | `0` / `0` | `11` | `4` (`+1`) | `1` / `2` | `21,51` | Frühling · Vierte Klimaepisode |
| **`M6`** | `17.280` | `1200` | `205` | `0` / `0` | `11` | `5` (`+1`) | `1` / `2` | `20,41` | Spätfrühling · Fünfte Klimaepisode |
| **`M7`** | `20.160` | `1200` | `205` | `0` / `0` | `11` | `5` (`0`) | `1` / `2` | `19,29` | **Sommer · Sommerruhe (`0` Versorgungsunterbrechungen)** |
| **`M8`** | `23.040` | `1200` | `205` | `0` / `0` | `11` | `5` (`0`) | `1` / `2` | `18,35` | **Sommer · Sommerruhe (`0` Versorgungsunterbrechungen)** |
| **`M9`** | `25.920` | `1200` | `205` | `0` / `0` | `11` | `5` (`0`) | `1` / `2` | `17,68` | **Sommer · Sommerruhe (`0` Versorgungsunterbrechungen)** |
| **`M10`** | `28.800` | `1200` | `205` | `0` / `0` | `11` | `6` (`+1`) | `1` / `2` | `17,23` | Herbst · Wiedereinsetzen von Stürmen auf Handelsrouten |
| **`M11`** | `31.680` | `1200` | `205` | `0` / `0` | `11` | `7` (`+1`) | `1` / `2` | `16,94` | Spätherbst · Siebte Klimaunterbrechung |
| **`M12`** | **`35.040`** | **`1201`** | **`206`** | **`+1` / `0`** | **`12`** | **`11` (`+4`)** | **`4` / `7`** | **`18,31`** | **Jahresabschluss (`+5T`): Heirat + Geburt + Jahreszensus** |

Drei zentrale Eigenschaften prägen diese Monatsreihe:

1. **Authentische saisonale Modulation:** Während der ersten elf Monate (`M1–M11`) stammen alle registrierten Ereignisse ausschließlich aus dem Quellenpaar `["market_ledger", "climate_observation"]` (Routenunterbrechungen nach `bosque`, `cantera` oder `costa`) und konzentrieren sich auf feuchte bzw. winterliche Jahreszeiten (`M1–M2`, `M4–M6`, `M10–M12`) bei einem vollständigen Quartal sommerlicher Stabilität (`M7–M9`).
2. **Atomarer Neujahrsübergang (`T = 35.040`):** Durch das Hinzufügen der letzten `5` Sonnentage in `M12` überschreitet `_pending_annual_ticks` genau einmal die Schwelle `35.040` und löst den jährlichen demografischen Puls aus: die Eheschließung zwischen **Leoncio (`Familia Sterling`)** und **Tressa (`Comunidad El Roble`)** (Gewissheit `97 %`, Quellen `civil_registry` + `witness_testimony`), die Geburt von **Aarón** in der **`Familia Lindqvist`** (Kind von `Mira` und `Torcuato`, Gewissheit `98 %`, Quellen `civil_registry` + `family_memory`) sowie den Zensuseintrag `demographic_shift` (Gewissheit `95 %`, Quellen `demographic_census` + `simulator_state`), wodurch die Ereignistypen von `1 → 4` und die heterogenen Quellen von `2 → 7` ansteigen.
3. **Rechenbudget im komprimierten Modus (`hydrated_agents_count = 0`):** Da die Engine auf leichtgewichtigen demografischen und ökonomischen Registern operiert, ohne die vollständigen Kortizes aller `205` NPCs zu hydrieren (`_in_compressed_mode = True`), benötigt das gesamte Jahr lediglich **`18,27 ms`** Kompression (`18,31 ms/Jahr`) — gegenüber den `79,59 s`, die V1 für kaum ein Vierteljahr (`90` Tage) benötigte, was im komprimierten Makromodus einer effektiven Beschleunigung von über **`17.000×`** entspricht.

---

## 3. Kontrollierter Test der Zeitskalen-Invarianz (PFC §15.4)

Der anspruchsvollste methodische Beitrag von `CS-02` ist `rhythm_invariance_test`: der experimentelle Nachweis, dass das demografische Schicksal einer Zivilisation **nicht davon abhängt, ob Forschende wöchentliche, monatliche oder jährliche Schrittweiten wählen**.

![Abb. 2: Kontrollierter Test der Zeitskalen-Invarianz (53xweek vs 13xmonth vs 1xyear)](images/cs_02_fig02_prueba_invariancia_ritmo_temporal.svg)
*Abbildung 2: Panel A: nahezu identische Ausführungszeiten (`32,30–34,34 ms`, relative Streuung `6,32 %` / `< 6,4 %`) über alle drei Testzweige hinweg, neben der Erklärung der zwei klassischen Fehler, die `_pending_annual_ticks` beseitigt. Panel B: bit-identische Konvergenzmatrix über alle sieben Zustandsvariablen.*

```mermaid
sequenceDiagram
    autonumber
    participant A as Zweig A · 53×week (seed=2026)
    participant B as Zweig B · 13×month (seed=2026)
    participant C as Zweig C · 1×year (seed=2026)
    participant Acc as Akkumulator _pending_annual_ticks

    A->>Acc: 53 × 672 = 35.616 Ticks → full_years = 1, Rest = 576t
    B->>Acc: 13 × 2.880 = 37.440 Ticks → full_years = 1, Rest = 2.400t
    C->>Acc: 1 × 35.040 = 35.040 Ticks → full_years = 1, Rest = 0t
    Note over A,C: Alle 3 Zweige rufen _run_annual_macro_pulse(pulse_year_idx=1, rng=Random(2026)) auf
    Acc-->>A: Jahr 1201 · pop=206 · +1 Geb. · 0 Tod · 32,30 ms
    Acc-->>B: Jahr 1201 · pop=206 · +1 Geb. · 0 Tod · 34,28 ms
    Acc-->>C: Jahr 1201 · pop=206 · +1 Geb. · 0 Tod · 34,34 ms
```

| Geprüfte Variable (`seed = 2026`) | Zweig A (`53×week`) | Zweig B (`13×month`) | Zweig C (`1×year`) | Konvergenz |
|---|---:|---:|---:|---|
| **Gesamt vorgerückte Ticks** | `35.616` (`+576t` Rest) | `37.440` (`+2.400t` Rest) | `35.040` (`0t` Rest) | Rest im Akkumulator bewahrt |
| **End-Kalenderjahr (`calendar_year_end`)** | **`1201`** | **`1201`** | **`1201`** | ✅ **Identisch (`100 %`)** |
| **Ausgelöste Jahrespulse (`annual_pulse_counter`)** | **`1`** | **`1`** | **`1`** | ✅ **Identisch (`100 %`)** |
| **Endpopulation (`population_end`)** | **`206`** | **`206`** | **`206`** | ✅ **Identisch (`100 %`)** |
| **Geburten (`births_count`)** | **`1`** | **`1`** | **`1`** | ✅ **Identisch (`100 %`)** |
| **Todesfälle (`deaths_count`)** | **`0`** | **`0`** | **`0`** | ✅ **Identisch (`100 %`)** |
| **Eheschließungen im Puls (`marriages_count`)** | **`0`** | **`0`** | **`0`** | ✅ **Identisch (`100 %`)** |
| **Emergente Technologien (`technologies_count`)** | **`0`** | **`0`** | **`0`** | ✅ **Identisch (`100 %`)** |
| **Wall-Clock-Zeit (`elapsed_ms`)** | **`32,30 ms`** | **`34,28 ms`** | **`34,34 ms`** | ✅ **$\Delta = 6{,}32\,\%$ ($O(1)$/Jahr)** |

**Hinweis zum Feindeterminismus bei Eheschließungen (`1` in `M12` vs. `0` im Invarianztest):** Der Vergleich offenbart ein elegantes Detail der Seed-Rückverfolgbarkeit. In der Monatsreihe `M0..M12` erhielt der Abschlussschritt `5×day` den Seed `seed = 2026 + 365 = 2391` (wodurch die Heirat `Leoncio–Tressa` entstand), während alle drei Zweige von `rhythm_invariance_test` exakt denselben Seed `seed = 2026` erhielten — und alle drei reproduzierten bitgenau dasselbe Ergebnis (`0` Heiraten, `1` Geburt, `206` NPCs). Dies belegt, dass Variabilität ausschließlich vom expliziten Seed abhängt und niemals von der Zeitschrittweite.

---

## 4. PFC-§18.1-Profil nach Jahr 1 und Redliche Deutung der Organischen Nullwerte

![Abb. 3: PFC-§18.1-Profil nach Jahr 1 und Redlicher Vergleich CS-01 vs. CS-02 vs. CS-03](images/cs_02_fig03_perfil_pfc_1_ano_y_puente_multiescala.svg)
*Abbildung 3: Panel A: Verteilung der 4 organischen Ereignistypen, `100 %` bestätigte Gewissheit (`11/11`) und in `M12` verifizierte Meilensteine. Panel B: redliche Gegenüberstellung des gezielten Testdesigns aus `CS-01`, des rein organischen Jahres in `CS-02` und des generationellen Aufbruchs in `CS-03` (`25` Jahre).*

```mermaid
graph LR
    CS1["CS-01 (90 Tage)<br/>Gezielte Tests §18.2<br/>20 Er. · 6 Kanten · 2 Techs"] --> CS2["CS-02 (1 organisches Jahr)<br/>Null erzwungene Eingriffe<br/>11 Wurzel-Er. · 0 falsche Kanten · 100% Invarianz"]
    CS2 --> CS3["CS-03 (25 Jahre · 1 Gen.)<br/>Validierter organischer Start<br/>173 Er. · 60 Kanten · 47 Nachlässe · 6 Techs"]
```

Ein wesentlicher Aspekt wissenschaftlicher Redlichkeit in `CS-02` besteht darin, **vier reale Beobachtungen** des Berichts zu erklären, statt sie zu kaschieren:

1. **Warum `causal_edges = 0` in `CS-02`:** Ohne eine erzwungene Parlamentssitzung wie in `CS-01` (`D15`) sind sturmbedingte Versorgungskrisen, eine Heirat zwischen zwei Familien und eine Geburt in einer anderen Linie voneinander unabhängige Ereignisse. Dass die Engine `0` Kausalkanten verzeichnet, belegt, dass **`WorldHistory` niemals aus bloßer zeitlicher Nähe falsche Kausalverknüpfungen erfindet**.
2. **Warum `technologies_count = 0` am Ende von Jahr `1`:** Im organischen Jahreskompressionsmodus (`_run_annual_macro_pulse`) sammelt die autonome Wissenschaft Beobachtungen und Versuche über mehrjährige Zyklen an, um eine unrealistische Erfindungs-Inflation bereits im ersten Jahr zu vermeiden. Wie `CS-03` zeigen wird, kristallisieren sich die ersten emergenten Materialien und Technologien organisch ab den Jahren `2–3` heraus (`6` Technologien und `5` Materialien in `25` Jahren).
3. **Warum `monuments_count = 0` und `legacies_processed = 0`:** Bei einer jung-erwachsenen Ausgangskohorte (Mittelwert `38,04` Jahre und nur `10` Bürger $\ge 60$ Jahre bei `T = 0`) verläuft das erste Jahr mit `0` Todesfällen und noch ohne generationelle Gedenkmeilensteine.
4. **Restkopplung des globalen RNG in `chronos.biome_weathers`:** Ein isoliertes Reproduktionsaudit ergab, dass der demografische Puls von `MultiscaleSimulationEngine` zwar seine isolierte Instanz `random.Random(eff_seed)` nutzt (stets 100 % bit-identisch), die Klimaziehungen in `chronos.biome_weathers` jedoch noch aus dem globalen `random`-Generator von Python lesen. Die Kapselung eines dedizierten `random.Random` innerhalb von `ChronosWeather` bildet eine konkrete Verbesserung hin zu reinem Determinismus, die dank dieser Langzeitstudie identifiziert wurde.

---

## 5. Direkte Rückverfolgbarkeit zu Quellcode und Tests

- **Experimentalskript `CS-02`:** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L670-L736) (`run_cs02_1_year`).
- **Multiskalen-Engine & persistenter Akkumulator:** [`core/multiscale_engine.py`](../../../../core/multiscale_engine.py#L560-L705) (`_pending_annual_ticks`, `_annual_pulse_counter`, `advance_compressed`, `_run_annual_macro_pulse`).
- **Offizieller empirischer Datensatz (`CS-02_1_year`):** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).
- **Automatisierte Tests zu Multiskala & Zeitskalen-Invarianz:** [`tests/test_bloque4_multiscale_rules.py`](../../../../tests/test_bloque4_multiscale_rules.py) · [`tests/test_bloque16_pfc_100_closure.py`](../../../../tests/test_bloque16_pfc_100_closure.py).

---

## 6. Wissenschaftliche Referenzen

1. **Zeigler, B. P., Muzy, A., & Kofman, E. (2018).** *Theory of Modeling and Simulation: Discrete Event & Iterative System Computational Foundations* (3rd ed., formaler DEVS-Rahmen). Academic Press. [https://doi.org/10.1016/C2016-0-03987-6](https://doi.org/10.1016/C2016-0-03987-6)
2. **Weinan, E. (2011).** *Principles of Multiscale Modeling*. Cambridge University Press. [https://doi.org/10.1017/CBO9780511977329](https://doi.org/10.1017/CBO9780511977329)
3. **Fujimoto, R. M. (2000).** *Parallel and Distribution Simulation Systems* (Zeitliche Konsistenz und Synchronisation diskreter Uhren). Wiley-Interscience.
4. **Banks, J., Carson, J. S., Nelson, B. L., & Nicol, D. M. (2010).** *Discrete-Event System Simulation* (5th ed.). Pearson.
5. **Hairer, E., Lubich, C., & Wanner, G. (2006).** *Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations* (Invariantenerhaltung bei Variation der Schrittweite). Springer. [https://doi.org/10.1007/3-540-30666-8](https://doi.org/10.1007/3-540-30666-8)
6. **Grimm, V., et al. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models: A Second Update*. JASSS, 23(2), 7. [https://doi.org/10.18564/jasss.4259](https://doi.org/10.18564/jasss.4259)
7. **Sargent, R. G. (2013).** *Verification and Validation of Simulation Models*. Journal of Simulation, 7(1), 12–24. [https://doi.org/10.1057/jos.2012.20](https://doi.org/10.1057/jos.2012.20)
8. **L'Ecuyer, P. (2012).** *Random Number Generation* (Isolation von PRNG-Strömen für Reproduzierbarkeit über Zweige hinweg). Springer Handbook of Computational Statistics, 35–71. [https://doi.org/10.1007/978-3-642-21551-3_3](https://doi.org/10.1007/978-3-642-21551-3_3)
9. **Epstein, J. M., & Axtell, R. (1996).** *Growing Artificial Societies: Social Science from the Bottom Up*. MIT Press. [https://doi.org/10.7551/mitpress/3374.001.0001](https://doi.org/10.7551/mitpress/3374.001.0001)
10. **Railsback, S. F., & Grimm, V. (2019).** *Agent-Based and Individual-Based Modeling: A Practical Introduction* (2nd ed.). Princeton University Press.
11. **Turchin, P. (2018).** *Historical Dynamics: Why States Rise and Fall*. Princeton University Press.
12. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (Unterscheidung zwischen statistischer Koinzidenz und Kausalkante). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
13. **Law, A. M. (2015).** *Simulation Modeling and Analysis* (5th ed.). McGraw-Hill Education.
14. **Preston, S. H., Heuveline, P., & Guillot, M. (2001).** *Demography: Measuring and Modeling Population Processes* (Jährliche Geburten-, Heirats- und Expositionsraten). Blackwell.
15. **Wilensky, U., & Rand, W. (2015).** *An Introduction to Agent-Based Modeling*. MIT Press.
16. **Peng, R. D. (2011).** *Reproducible Research in Computational Science*. Science, 334(6060), 1226–1227. [https://doi.org/10.1126/science.1213847](https://doi.org/10.1126/science.1213847)

---

[⬅️ CS-01: Horizont 90 Tage (V2 vs. V1)](01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🏠 Index Langzeitstudien](README.md) · [▶️ CS-03: Horizont 25 Jahre (1 Generation) (🇪🇸)](../../estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md) · [📚 Index Serie V2](../README.md) · [🏠 Haupt-README](../../../../README.de.md)
