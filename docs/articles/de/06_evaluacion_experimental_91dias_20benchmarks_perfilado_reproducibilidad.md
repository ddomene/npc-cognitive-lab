# Artikel 06 — Umfassende 91-Tage-Evaluation, Batterie aus 20 Wissenschaftlichen Benchmarks, Gepaarte 90-Tage-Simulationen mit Lokalem LLM, CPU/RAM/SQLite-Profiling und Reproduzierbarkeit

> ⬅️ [Zurück zum Haupt-README](../../../README.de.md) · 📚 [Serienindex](README.md) · ◀️ [Artikel 05: Emergente Gesellschaft, Governance, 3G-Verwandtschaft, ToM-Geheimnisse & Justiz](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · 🌹 [Subserie: El Salón de las Rosas](salon_de_las_rosas/README.md)  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) · [🇬🇧 English](../en/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) · [🇫🇷 Français](../fr/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) · 🇩🇪 **Deutsch**
>
> **Reihe:** NPC Cognitive Lab — Umfassende Wissenschaftliche Dokumentation (**Artikel 06 von 06 · Abschlussbeitrag und Flaggschiff-Artikel**)  
> **Auditierte Module:** [`experiments/benchmarks/__init__.py`](../../../experiments/benchmarks/__init__.py), [`experiments/benchmarks/memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py), [`experiments/benchmarks/autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py), [`experiments/benchmarks/society_benchmarks.py`](../../../experiments/benchmarks/society_benchmarks.py), [`experiments/comparative_llm_eval.py`](../../../experiments/comparative_llm_eval.py), [`experiments/ablation_and_external_eval.py`](../../../experiments/ablation_and_external_eval.py), [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py), [`experiments/logger.py`](../../../experiments/logger.py), [`core/memory_profiler.py`](../../../core/memory_profiler.py), [`memory/persistence.py`](../../../memory/persistence.py), [`server.py`](../../../server.py), [`core/api_routes.py`](../../../core/api_routes.py), [`main.py`](../../../main.py), [`inspect_brain.py`](../../../inspect_brain.py), [`tests/`](../../../tests/)  
> **Reproduzierbare empirische Evidenz:** Längsschnittevaluation `91` Tage (`8.806` Ticks): **`12/12` (`100 %`)** vs. **`3/12` (`25 %`)** bei `4K`/`8K`, **`98,9 %`** Token-Ersparnis (`564,9` vs. `50.359,2`) · Batterie aus **`20/20` Benchmarks PASS (`100 %`)** in `26,54 s` · *LongMemEval/LoCoMo*: **`19/20` (`95,0 %`)** + `5`-Seed-Ablation (**`0,9014 ± 0,0209`** vs. `0,1643` lexikalisch, **`5,49×`**) · Gepaarte `90`-Tage-Simulationen Run 1 vs. Run 2 (`0` *Fallbacks* bei `31/31` LLM-Aufrufen, Live-Test `Gemma 4 E2B` **`4/4` vs. `0/4`**) · Uninstrumentiertes Profiling **`3,39 ms/Tick`** (`0,907 ms/Tick` Hintergrund), **`4,02 MB`** Peak-Heap `tracemalloc`, `SQLite WAL` **`1,64 MB`** nach `30` Tagen (`100 %` Integrität) · **`67/67` `pytest`-Tests PASS** (`14` Module), **`72` REST-Routen**, **`0` Blöcke `except: pass`**

![Flaggschiff-Titelillustration: Astrolabium-Chronometer für die 91-Tage-Längsschnittevaluation über einem SQLite-Gedächtnisgewölbe, umgeben von 20 Verifikationsprismen, Effizienzkurven gegenüber Kontextkollaps und einem isometrischen CogLOD-Netzwerk gekoppelt an den Dual-Router](../images/art06_portada_evaluacion_91dias_laboratorio_aethelgard.png)

---

## Zusammenfassung (*Abstract*)

In den vorangegangenen fünf Artikeln dieser Reihe haben wir die entkoppelte kognitive Architektur von **NPC Cognitive Lab (Aethelgard v40)** Subsystem für Subsystem konstruiert, formalisiert und verifiziert: die fünfschichtige Gesamtarchitektur (**Artikel 01**), den 6-modalen Gedächtnis-Kortex mit bitemporalem `as_of`-Index, selbsteditierendem *Core Memory* und hybrider 5-Kanal-RRF-Suche (**Artikel 02**), die Submillisekunden-Filterung `FastDecisionGate` sowie den lokalen Dual-LLM-Router (**Artikel 03**), die intrinsische Autonomieschleife `D2A + Utility GOAP + HTN + ExpeL + Dreaming + CogLOD` (**Artikel 04**) und die vier Säulen der emergenten Gesellschaft der Phasen 6–8 (**Artikel 05**). In der Forschung zu generativen Agenten überwiegen jedoch kurze qualitative Demonstrationen, die selten Zeithorizonte von simulierten Monaten, Multi-Seed-Ablationsstudien, direkte Kopf-an-Kopf-Vergleiche gegen Vollfenster-Baselines oder rigorose Audits von CPU, RAM, Festplatte und Nebenläufigkeit überstehen [4, 19, 20, 43, 44].

Dieser sechste und abschließende Artikel der ersten Reihe — konzipiert als **Flaggschiff-Artikel für empirische Validierung, System-Profiling und reproduzierbare Softwaretechnik** — unterzieht die vollständige Plattform Aethelgard v40 (`205` Einwohner, `20` Biome, `30` Pässe, `162` Orte, `100` Parzellen, `96` Python-Module und `72` REST-Routen) einer **fünfstufigen Evaluationspyramide**, die nach den Prinzipien experimenteller Falsifizierbarkeit und reproduzierbarer Computerwissenschaft entworfen wurde [42, 43, 44]:

1. **Multi-Horizont-Vergleichsstudie über `91` Tage (`8.806` Ticks, `5` Horizonte × `12` bereichsübergreifende Abfragen = `60` Evaluationen):** Während sequenzielle Vollhistorien-Baselines (*Full-History Prompt Stuffing*) mit realistischen Kontextfenstern von `4.096` und `8.192` Tokens katastrophaler Amnesie durch FIFO-Abschneidung erliegen (`685` bzw. `625` verlorene Einträge an Tag 91) und auf **`25,0 %` (`3/12`)** kollabieren — bei einer ungedeckelten Historie, die linear auf **`50.359,2` Tokens/Anfrage** anwächst —, hält der Entkoppelte Kortex v40 **`12/12` (`100,0 %`, 95-%-Wilson-KI `[75,8 %; 100 %]` pro Horizont und `60/60`, 95-%-KI `[94,0 %; 100 %]` aggregiert)** bei einem nahezu konstanten Verbrauch von **`513,8 → 564,9` Tokens/Anfrage** (**`98,9 %` Ersparnis** und **`89,1×`** Kompression gegenüber der ungedeckelten Historie; **`86,1 %`** Ersparnis gegenüber `4K`) sowie einem Aufbereitungsmedian `p50` von `3,99–18,10 ms`.
2. **Master-Batterie aus `20/20` nicht-tautologischen wissenschaftlichen Benchmarks (Phasen 1–8):** in isolierten Umgebungen auf lokaler CPU in insgesamt **`26,54 s`** ausgeführt (`18/20` schließen in `<0,65 s` ab) und sieben Funktionsfamilien abdeckend (`100 %` PASS).
3. **Externe Standardevaluation *LongMemEval / LoCoMo* (`20` Items) und Multi-Seed-Ablationsstudie (`5` Seeds: `7, 13, 21, 42, 99`):** Aethelgard v40 erreicht **`19/20` (`95,0 %`)** insgesamt (`4/4` bei Multi-Session-Synthese, zeitlicher Wissensaktualisierung, Präferenzen/Reputation sowie Enthaltung bei falschen Prämissen; `3/4` bei Single-Session-Recall unter `18` Distraktoren). Die Ablation bestätigt, dass der vollständige Kortex (**`0,9014 ± 0,0209`**) die lexikalische Baseline (**`0,1643 ± 0,0000`**) um **`+0,7371` (`5,49×`)** übertrifft, und quantifiziert den kausalen Beitrag der neuronalen ONNX-384d-Embeddings (**`+0,4105` MRR**), des bitemporalen Speichers (**`+66,7 pp`** bei der zeitlichen Genauigkeit `as_of`) und des Graphen/A-MEM (**`+5,7 pp`** bei Recall@3).
4. **Gepaarte Ganzsaison-Simulationen (`90` Tage, `8.640` Ticks) mit lokalem LLM (`Gemma 4 E2B` + `LFM3 1.7B`) gegenüber heuristischer Kontrolle:** Wir vergleichen systematisch **Run 1** (vor Optimierung) und **Run 2** (nach Mikrooptimierungen: `reasoning_effort="none"`, Sekundär-Bypass bei `FastDecisionGate`, Budget von `80` Tokens und FACS-Parser). Run 2 reduziert die gesamte Wall-Clock-Zeit um **`−22,0 %`** (`1.214,02 s → 946,55 s`), eliminiert `100 %` der *Fallbacks* von `LFM3 1.7B` (**`3 → 0`** bei `31/31` Aufrufen), steigert die Generierungsgeschwindigkeit von `Gemma 4 E2B` um **`+55,8 %`** (`4,3 → 6,7 tok/s`), vervielfacht die Jaccard-Diversität der nächtlichen *Dreaming*-Reflexionen von **`0,019 → 0,839` (`44,2×`)** und gewinnt im abschließenden Live-Test an Tag 90 mit realem `Gemma 4 E2B` **`4/4` (`100 %`, `1.053,5` Tok, `9,03 s`) gegenüber `0/4` (`0 %`, `4.446,2` Tok, `19,48 s`)** der `4K`-Baseline.
5. **System-Profiling (`cProfile`, `tracemalloc`, `MemoryProfiler`, `SQLite WAL`) und Software-Engineering-Audit:** Ohne Instrumentierung laufen die `205` NPCs mit **`0,907 ms/Tick`** im reinen Hintergrundbetrieb und **`3,390 ms/Tick`** (`295 Ticks/s`) im vollen Produktionsmodus mit `4` hydrierten Agenten, Markt und Phasen 1–8 (Grenzkosten **`~0,26 ms/Tick`** pro zusätzlichem hydriertem Agenten, gegenüber einem **`9,41×`**-Overhead durch den Profiler selbst). Der mittels `tracemalloc` gemessene Python-*Heap* bleibt nach `5` Tagen bei **`3,72 MB` aktuell / `4,02 MB` Peak** (`35,99 KB/NPC` im Durchschnitt laut `MemoryProfiler`, `0` Speicherlecks). Die atomare `SQLite (WAL)`-Persistenz sichert die gesamte Welt nach **`30` simulierten Tagen (`2.880` Ticks)** in **`104,93 ms`**, lädt sie in **`164,30 ms`** mit **`100 %` Integrität** neu, belegt lediglich **`1.680 KB` (`1,64 MB`)** und zeigt sublineare Sättigung von `cortex_memories` (`1.001 → 1.220` Zeilen zwischen Tag 7 und Tag 30 dank *Dreaming*). Das statische Audit bestätigt **`96` Basis-`.py`-Dateien (`29.665` LOC)** mit **`0` stillen `except: pass`-Blöcken**, Reduktionen von **`−69,0 %` bis `−94,4 %`** in den sechs historischen Monolithen, **`72` REST-Routen** (`13` *lock-free*) sowie **`67` `pytest`-Tests (`67/67` PASS in `175,32 s`, nach Ergänzung der `3` *Cognitive-Seeding*-Tests für El Salón de las Rosas)**. Abschließend dokumentieren wir formal die Bedrohungen der Validität, das exakte Reproduzierbarkeitshandbuch und die wissenschaftliche Roadmap **`v41–v45`**.

**Schlüsselwörter:** *91-Tage-Längsschnittevaluation, Full-History Prompt Stuffing, Wissenschaftliche Benchmarks, LongMemEval, LoCoMo, Multi-Seed-Ablationsstudie, Gepaarte 90-Tage-Simulationen, cProfile-Profiling, tracemalloc, SQLite-WAL-Persistenz, Lock-Free-Nebenläufigkeit, Bedrohungen der Validität, Reproduzierbare Computerwissenschaft.*

---

## 1. Einleitung: Von der qualitativen Demonstration zur falsifizierbaren empirischen Validierung

Der jüngste Aufschwung generativer Agenten auf Basis großer Sprachmodelle (LLMs) hat visuell beeindruckende Demonstrationen in simulierten Umgebungen hervorgebracht — von den Alltagsroutinen der `25` Bewohner in *Generative Agents* [1] über *Game-Master*-vermittelte Welten in *Concordia* [24] bis hin zu Cloud-basierten synthetischen Zivilisationen in *Project Sid* [22] und *AgentSociety* [23]. Die aktuellsten systematischen Übersichtsstudien zu LLM-gesteuerten NPCs [3, 4] und zum Langzeitgedächtnis in Agenten [19, 20, 29] gelangen jedoch übereinstimmend zu einer kritischen Diagnose: **Die experimentelle Evaluation des Forschungsfelds leidet unter vier strukturellen Defiziten, die eine Unterscheidung zwischen reproduzierbarer Ingenieurskunst und bloßen Labor-Illusionen verhindern:**

1. **Zeitliche Kurzsichtigkeit (*Short-Horizon Bias*):** Die meisten Evaluationen messen Interaktionen über wenige Gesprächszüge oder `1–2` simulierte Tage, in denen die gesamte Historie noch vollständig in ein Kontextfenster von `4K` oder `8K` Tokens passt. In diesem trivialen Regime verdeckt das naive Einspeisen der kompletten Historie (*Full-History Prompt Stuffing*) seinen unausweichlichen späteren Zusammenbruch [19, 29]. Erst wenn die Simulation die erste Woche überschreitet und sich **`30`–`91` Tagen** nähert, tritt die strukturelle Kluft zwischen $O(T)$-wachsenden Ansätzen und entkoppelten Architekturen mit $O(1)$-Kontextabruf offen zutage [8, 10, 14].
2. **Fehlende kontrollierte Ablationen mit statistischer Varianz:** Eine einzelne Kennzahl aus einem einzigen Zufalls-Seed erlaubt keinen Rückschluss darauf, ob ein Leistungsgewinn auf neuronalen Embeddings, dem bitemporalen Index, dem Entitätengraphen oder bloß auf einer günstigen Prompt-Formulierung beruht [44]. Ohne Multi-Seed-Ablationsstudien (Mittelwert $\pm 1\sigma$) bleibt der kausale Beitrag jeder kognitiven Schicht unbelegt.
3. **Tautologische Evaluationen losgelöst von realer Systemleistung:** Viele Arbeiten stützen sich ausschließlich auf subjektive LLM-as-a-Judge-Bewertungen, ohne zu prüfen, ob der Agent widersprüchliche `as_of`-Fakten korrekt auflöst, Marktpreise nach einem Datenbankneustart konsistent hält oder Latenzen erreicht, die auf lokaler Consumer-Hardware tragfähig sind (`ms/Tick`, RAM-Heap in MB, Speicherplatz und Anfrage-Nebenläufigkeit) [5, 6, 43].
4. **Kluft zwischen LLM-freier Simulation und realem Live-LLM-Verhalten:** Lokal quantisierte Modelle (`1,7B–4B`) auf CPU bringen reale Inferenzlatenzen, versteckte Reasoning-Modi, heterogene Regieanweisungsformate und Risiken von RAM-*Thrashing* mit sich, die in abgekoppelten synthetischen Tests nie auftreten. Erst eine **gepaarte Ganzsaison-Simulation (`90` Tage)**, die denselben Seed mit und ohne Dual-LLM-Router kontrastiert — ergänzt durch einen direkten Kopf-an-Kopf-Test mit einem realen Modell an Tag 90 —, schließt die Lücke zwischen Theorie und Produktion.

Um diesen vier Anforderungen rigoros gerecht zu werden, gliedert das Experimentallabor von **Aethelgard v40** seine gesamte Evidenz in eine **5-stufige Empirische Verifikationspyramide**, dargestellt in **Abbildung 1**.

![5-stufige Empirische Verifikationspyramide und reproduzierbares Experimentalprotokoll von Aethelgard v40](images/art06_fig01_piramide_verificacion_protocolo_experimental.svg)

*Abbildung 1. (Links) Fünfstufige Verifikationspyramide aus Unit-/Regressionstests (`64` Kerntests + `3` Tests für El Salón de las Rosas = `67` `pytest`-Tests), CPU/RAM/SQLite-Profiling, der Batterie aus `20/20` wissenschaftlichen Benchmarks, dem externen Standard *LongMemEval/LoCoMo* (`20Q`) mit `5`-Seed-Ablation, der `91`-Tage-Vergleichsstudie (`v40` vs. `4K`/`8K`) sowie den gepaarten `90`-Tage-Simulationen mit lokalem LLM. (Rechts) Vollständige Oberfläche reproduzierbarer Befehle, REST-Telemetrie und statischer Hygienemetriken.*

Der vollständige operative Ablauf, der diese fünf Stufen von einer sauberen Installation bis zu den JSON-Berichten und dem Regressions-Audit verkettet, ist in **Diagramm 1** formalisiert:

```mermaid
flowchart TD
    ENV["Lokale Reproduzierbare Umgebung<br/>Python 3.14 + requirements.txt + ONNX 384d (224 MB)"] --> L1["Stufe 1 · Pytest-Suite (14 Module · 67 Tests)<br/>python -m pytest"]
    L1 --> L2["Stufe 2 · 20 Wissenschaftliche Benchmarks (Phasen 1–8)<br/>ScientificBenchmarkSuite.run_full_scientific_suite()"]
    L2 --> L3["Stufe 3 · LongMemEval 20Q + 5-Seed-Ablation<br/>ExternalEvalAndAblationSuite (7, 13, 21, 42, 99)"]
    L3 --> L4["Stufe 4 · 91-Tage-Vergleichsstudie (8.806 Ticks)<br/>Decoupled v40 vs Full-History 4K / 8K / Uncapped"]
    L4 --> L5{"LM Studio online<br/>localhost:1234/v1?"}
    L5 -- "Ja (Dual Gemma 4 + LFM3)" --> S90["Stufe 5 · Gepaarte 90-Tage-Simulation<br/>Run 1 vs Run 2 + Live-Head-to-Head Tag 90 (4/4 vs 0/4)"]
    L5 -- "Nein (Offline-Modus)" --> H90["Deterministische 90-Tage-Kontrolle<br/>Heuristische Kognitions-Engine (0 Cloud-APIs)"]
    L2 --> PROF["System-Profiling<br/>cProfile + tracemalloc + MemoryProfiler + SQLite WAL 30d"]
    S90 --> ART["Versionierte JSON-Berichte in data/*.json<br/>+ REST-Telemetrie (72 Routen) + SVG-Abbildungen"]
    H90 --> ART
    PROF --> ART
```

*Diagramm 1. Vollständige Pipeline (`flowchart TD`) des reproduzierbaren Experimentalprotokolls von Aethelgard v40. Jede Stufe arbeitet deterministisch mit expliziten Seeds und erzeugt auditierbare JSON-Artefakte auf der Festplatte.*

---

## 2. Experimentelle Methodik, falsifizierbare Hypothesen und mathematische Metriken

In Anlehnung an die Methodik empirischer Software-Engineering-Experimente nach Wohlin et al. [42] und die Reproduzierbarkeits-Checkliste für maschinelles Lernen nach Pineau et al. [44] formulieren wir vor der empirischen Datenerhebung explizit **sechs falsifizierbare Hypothesen ($H_1$–$H_6$)** und spezifizieren für jede Hypothese die abhängige Variable, das quantitative Widerlegungskriterium sowie das exakte Instrumentierungsmodul im Repository (**Tabelle 1**).

| ID | Falsifizierbare Hypothese | Abhängige Variable und Formel | Widerlegungskriterium | Instrument im Repository |
| :-: | :--- | :--- | :--- | :--- |
| **$H_1$** | **Immunität gegenüber Längsschnitt-Amnesie über `91` Tage** | Genauigkeit über `12` bereichsübergreifende Abfragen bei $D \in \{1,7,14,30,91\}$ und Token-Ersparnis $S(91)$ | Genauigkeit v40 $< 95\,\%$ oder Ersparnis vs. ungedeckelt $< 90\,\%$ an Tag 91 | [`experiments/comparative_llm_eval.py`](../../../experiments/comparative_llm_eval.py#L194-L362) |
| **$H_2$** | **Nicht-redundanter kausaler Beitrag jeder Kortex-Schicht** | Zusammengesetzter Multi-Seed-Score ($5$ Seeds) von `Full` vs. ablatierte Varianten (`No_Neural`, `No_BiTemporal`, `No_Graph`, `Lexical`) | Gewinn von `Full` gegenüber beliebiger Ablation $\le 0$ oder Gesamtgewinn vs. lexikalisch $< 0{,}50$ | [`experiments/ablation_and_external_eval.py`](../../../experiments/ablation_and_external_eval.py#L248-L411) |
| **$H_3$** | **Erhalt sämtlicher funktionaler Invarianten (Phasen 1–8)** | Bestehensquote über alle `20` isolierten Benchmarks + `67` Regressionstests | Beliebiger Benchmark `< PASS` oder Regression im getrackten Quellcode | [`experiments/benchmarks/__init__.py`](../../../experiments/benchmarks/__init__.py#L24-L95) |
| **$H_4$** | **Realer Mehrwert des optimierten Dual-LLM-Routers über `90` Tage** | *Fallback*-Rate, Jaccard-/TTR-Diversität und Live-Treffer an Tag 90 mit realem `Gemma 4 E2B` | Fallbacks $> 0$ in Run 2, LLM-Diversität $\le$ Heuristik oder Gleichstand in Live-Sonden Tag 90 | [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py#L249-L669) |
| **$H_5$** | **Zeitliche und räumliche Skalierbarkeit auf Consumer-CPU** | Uninstrumentierte Latenz `ms/Tick` (`205` NPCs), Grenzsteigung pro hydriertem Agenten und `tracemalloc`-Peak-Heap | Produktionslatenz $> 10\text{ ms/Tick}$ oder unbeschränktes überlineares RAM-Wachstum | `cProfile` + `tracemalloc` + [`core/memory_profiler.py`](../../../core/memory_profiler.py#L115-L511) |
| **$H_6$** | **Verlustfreie transaktionale Persistenz und Speicherplatzbegrenzung** | *Round-Trip*-Integrität `SQLite WAL` (`1d–30d`), `save/load`-Latenz und Zeilenwachstumsrate | Integrität $< 100\,\%$, `save_world` $> 500\text{ ms}$ oder DB $> 10\text{ MB}$ nach `30` Tagen | [`memory/persistence.py`](../../../memory/persistence.py#L34-L732) |

*Tabelle 1. Matrix der sechs falsifizierbaren Hypothesen ($H_1$–$H_6$), welche die Gesamtevaluation von Aethelgard v40 strukturieren.*

### 2.1 Formale mathematische Definitionen der Metriken

Um exakte Vergleichbarkeit mit der Literatur zu Information Retrieval und Agentengedächtnis (*LongMemEval* [19], *LoCoMo* [20], *RRF* [30], *BM25* [31]) sicherzustellen, legen wir die im gesamten Experimentalcode verwendeten analytischen Definitionen fest:

1. **Deterministischer Token-Schätzer für Spanisch (`estimate_tokens`, [`comparative_llm_eval.py#L32-L36`](../../../experiments/comparative_llm_eval.py#L32-L36)):** Für reproduzierbare Vergleiche unabhängig vom externen Tokenizer eines bestimmten Anbieters wird die Token-Anzahl jeder Zeichenkette $x$ konservativ mit `3,8` Zeichen/Token geschätzt (zusätzlich verifiziert gegen die realen `prompt_tokens` von `Gemma 4 E2B` in Abschnitt 6.2):

$$\widehat{\text{Tok}}(x) = \begin{cases} 0 & \text{falls } |x| = 0 \\ \max\!\left(1,\; \text{round}\!\left(\dfrac{|x|}{3{,}8}\right)\right) & \text{falls } |x| > 0 \end{cases}$$

2. **Kontextkompressionsfaktor $C(T)$ und prozentuale Ersparnis $S(T)$ am Zeithorizont $T$:** Seien $\bar{\tau}_{\text{v40}}(T)$ die mittleren Kontext-Tokens von Aethelgard v40 und $\bar{\tau}_{\text{unc}}(T)$ die Tokens der ungekürzten chronologischen Historie:

$$C(T) = \frac{\bar{\tau}_{\text{unc}}(T)}{\bar{\tau}_{\text{v40}}(T)}, \qquad S(T) = \left(1 - \frac{\bar{\tau}_{\text{v40}}(T)}{\bar{\tau}_{\text{unc}}(T)}\right) \times 100\,\%$$

3. **Retrieval-Metriken und zusammengesetzter Ablationsscore ([`ablation_and_external_eval.py#L248-L411`](../../../experiments/ablation_and_external_eval.py#L248-L411)):** Gegeben eine Menge von $Q$ Abfragen und der Rang $r_q \in \{1, 2, \dots\} \cup \{\infty\}$ des ersten relevanten Dokuments für die Abfrage $q$:

$$\text{MRR} = \frac{1}{Q}\sum_{q=1}^{Q} \frac{1}{r_q}, \qquad \text{Recall@3} = \frac{1}{Q}\sum_{q=1}^{Q} \mathbb{I}(r_q \le 3)$$

$$\text{Composite} = 0{,}40 \cdot \text{MRR} + 0{,}30 \cdot \text{Recall@3} + 0{,}30 \cdot \text{Acc}_{\text{temporal}}$$

4. **Wilson-Konfidenzintervall ($95\,\%$) für exakte Anteile [39]:** Da mehrere Tests $p = 1{,}00$ erreichen (`12/12`, `20/20`, `60/60`), degeneriert das klassische Normalintervall $\hat{p} \pm z\sqrt{\hat{p}(1-\hat{p})/n}$ auf Breite null. Wir verwenden das **Wilson-Score-Intervall** ($z = 1{,}96$):

$$\text{KI}_{95\,\%}^{\text{Wilson}}(k, n) = \frac{\hat{p} + \dfrac{z^2}{2n} \pm z\sqrt{\dfrac{\hat{p}(1-\hat{p})}{n} + \dfrac{z^2}{4n^2}}}{1 + \dfrac{z^2}{n}}, \qquad \hat{p} = \frac{k}{n}$$

5. **Lexikalische Diversität und paarweise Jaccard-Distanz ([`seasonal_llm_vs_heuristic_eval.py#L75-L118`](../../../experiments/seasonal_llm_vs_heuristic_eval.py#L75-L118)):** Für eine Menge von $M$ Textausgaben $\{t_1, \dots, t_M\}$ mit normalisierten Token-Mengen $\{W_1, \dots, W_M\}$:

$$\text{TTR} = \frac{\left|\bigcup_{m=1}^{M} W_m\right|}{\sum_{m=1}^{M} |W_m|}, \qquad \bar{d}_{J} = \frac{2}{M(M-1)} \sum_{1 \le i < j \le M} \left(1 - \frac{|W_i \cap W_j|}{|W_i \cup W_j|}\right)$$

wobei $\bar{d}_{J} \to 0$ identische Schablonenvorlagen anzeigt (Kollaps der Variabilität) und $\bar{d}_{J} \to 1$ maximale lexikalische Originalität zwischen aufeinanderfolgenden Episoden oder Gesprächszügen markiert.

---

## 3. Vergleichende Längsschnittevaluation über `91` Tage (`8.806` Ticks): Entkoppelter Kortex v40 vs. *Full-History Stuffing*

Der wissenschaftliche Kern des Projekts besteht darin, empirisch nachzuweisen, dass **die Trennung von persistentem Gedächtnis und LLM-Aufmerksamkeitsfenster** sowohl das Phänomen *Lost in the Middle* [29] als auch die Amnesie durch FIFO-Abschneidung über eine gesamte Jahreszeit hinweg eliminiert. Das in [`ComparativeArchitectureEvaluator.run_multi_horizon_comparison()`](../../../experiments/comparative_llm_eval.py#L194-L362) implementierte Protokoll führt **exakt dieselbe Längsschnittgeschichte** von Aethelgard von Tag 1 bis Tag 91 (`T-8806`) parallel auf drei Systemen aus:
- **System A (`DecoupledCortex_v40`):** `FastDecisionGate` (`0` Tokens, sofern anwendbar) + festes `CoreMemory` + hybride 5-Kanal-RRF-Suche (`top-5`) + `BiTemporalMemoryStore` (`as_of`) + synaptisches Pruning via *Dreaming* (Ebbinghaus-Vergessenskurve [34]).
- **System B (`FullHistoryStuffing_4K`):** chronologische Konkatenation sämtlicher Ereignisse und Züge mit FIFO-Abschneidung ab **`4.096` Tokens** ([`FullHistoryStuffingBaseline`](../../../experiments/comparative_llm_eval.py#L39-L86)), repräsentativ für reguläre lokale Hardware.
- **System C (`FullHistoryStuffing_8K`):** identische FIFO-Architektur bei verdoppeltem Kontextbudget von **`8.192` Tokens**, ergänzt um die exakte Protokollierung der **ungedeckelten Historie (`uncapped`)** als theoretische $O(T)$-Kostenreferenz.

### 3.1 Multi-Horizont-Entwicklung (`D1`, `D7`, `D14`, `D30`, `D91`)

Die in [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json) protokollierten Ergebnisse sind in **Tabelle 2** zusammengefasst und in **Abbildung 2** vollständig visualisiert.

| Horizont (`Tick`) | Aktive Erinnerungen v40 | Genauigkeit v40 (95-%-Wilson-KI) | Ø Tokens v40 | Latenz `p50` / `p95` v40 (`ms`) | Genauigkeit `4K` (Abgeschnitten) | Genauigkeit `8K` (Abgeschnitten) | Ungedeckelte Historie (`Tok`) | Kompression $C(T)$ | Ersparnis vs. Ungedeckelt $S(T)$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Tag 1** (`T-166`) | `59` | **`12/12` (`100 %`)** `[75,8–100]` | **`513,8`** | `12,76` / `2.106,4` | `8/12` (`66,7 %`) · `0` | `8/12` (`66,7 %`) · `0` | `1.180,3` | `2,30×` | **`56,5 %`** |
| **Tag 7** (`T-742`) | `100` | **`12/12` (`100 %`)** `[75,8–100]` | **`542,9`** | `3,99` / `2.839,9` | `3/12` (`25,0 %`) · `12` | `8/12` (`66,7 %`) · `0` | `4.448,5` | `8,19×` | **`87,8 %`** |
| **Tag 14** (`T-1414`) | `137` | **`12/12` (`100 %`)** `[75,8–100]` | **`556,2`** | `6,21` / `3.043,6` | `3/12` (`25,0 %`) · `68` | `6/12` (`50,0 %`) · `3` | `8.271,6` | `14,87×` | **`93,3 %`** |
| **Tag 30** (`T-2950`) | `193` | **`12/12` (`100 %`)** `[75,8–100]` | **`563,5`** | `11,57` / `3.627,8` | `4/12` (`33,3 %`) · `196` | `4/12` (`33,3 %`) · `136` | `17.044,9` | `30,25×` | **`96,7 %`** |
| **Tag 91** (`T-8806`) | `338` | **`12/12` (`100 %`)** `[75,8–100]` | **`564,9`** | `18,10` / `2.752,5` | **`3/12` (`25,0 %`) · `685`** | **`3/12` (`25,0 %`) · `625`** | **`50.359,2`** | **`89,15×`** | **`98,9 %`** |
| **Aggregiert (`5` Hor.)** | — | **`60/60` (`100 %`)** `[94,0–100]` | **`548,3`** | `10,53` / `2.874,1` | **`21/60` (`35,0 %`)** `[24,2–47,6]` | **`29/60` (`48,3 %`)** `[36,2–60,7]` | `16.260,9` | — | **`98,9 %` (T91)** |

*Tabelle 2. Vollständige Längsschnittentwicklung von Genauigkeit, Tokens pro Anfrage, Kompression $C(T)$, Ersparnis $S(T)$ und FIFO-abgeschnittenen Einträgen aus [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json). Die Spitze bei `p95` (`2,1–3,6 s`) entspricht ausschließlich der erstmaligen Berechnung von ONNX-Embeddings bei nicht gecachten Abfragen, während der Median `p50` zwischen `4` und `18 ms` verbleibt.*

![91-Tage-Längsschnittevaluation (8.806 Ticks): Genauigkeit, Token-Skalierung im Log10-Maßstab und Amnesie durch FIFO-Abschneidung](images/art06_fig02_evaluacion_91dias_precision_tokens_truncado.svg)

*Abbildung 2. (A) Genauigkeit über `12` Ground-Truth-Abfragen im Verlauf von `91` Tagen: v40 bleibt konstant bei `100 %` (`12/12`), `4K` fällt bereits an Tag 7 auf `25 %` ab und `8K` reproduziert den `25-%`-Kollaps an Tag 91. (B) Logarithmisches Token-Wachstum pro Anfrage: Die ungedeckelte Historie wächst linear auf `50.359` Tokens (~`553` zusätzliche Tok/Tag), während v40 asymptotisch gegen `564,9` Tokens konvergiert (`+9,9 %` gesamt über `91` Tage gegenüber `+4.167 %` bei der Rohhistorie). (C) Horizontkarten mit den per FIFO verlorenen Einträgen (`0 → 685` bei `4K`, `0 → 625` bei `8K`), prozentualer Ersparnis und aktiven Erinnerungen von `Valia`.*

### 3.2 Anatomie des Versagens: Heatmap `12` Abfragen × `5` Horizonte

Die aggregierte Betrachtung verbirgt, *warum* Sliding-Window-Modelle scheitern. **Abbildung 3** und **Tabelle 3** sezieren alle **`60` Zellen (`12` Abfragen × `5` Horizonte)** und legen **zwei grundlegend verschiedene, irreduzible Versagensmechanismen** frei:

1. **Strukturelle bitemporale Blindheit ab Tag 1 (`Q04`, `Q05`, `Q07`, `Q08` — `0/20` Treffer bei `4K` und `8K`):** Selbst an Tag 1 mit **`0` abgeschnittenen Einträgen** verfehlen die Baselines `4K` und `8K` `100 %` der zeitlichen Abfragen, die einen aktuellen von einem historischen Zustand unterscheiden müssen (`Q04` Weizenpreis *vor* der Krise vs. `Q05` *aktueller* Preis; `Q07` Familienstand `casado` [verheiratet] bei `T-15` vs. `Q08` `divorciado` [geschieden] bei `T-50`). Da alte und neue Fakten ohne Gültigkeitsintervalle `[event_tick, valid_until_tick]` in einem flachen Textstrom vermischt werden, fehlt linearem Fließtext eine deterministische `as_of(tick)`-Semantik [10, 14].
2. **Progressive Erosion durch FIFO-Verdrängung (`Q02`, `Q03`, `Q06`, `Q09`, `Q11`):** An Tag 1, solange noch alles ins Fenster passt, treffen `4K` und `8K` diese fünf Abfragen (`8/12`). Mit fortschreitender Tageschronik (~`553` Tokens/Tag) verdrängt jedoch das `4K`-Fenster die Gründungsereignisse **zwischen Tag 1 und Tag 7** (`12` abgeschnittene Einträge $\rightarrow$ `Q02`, `Q03`, `Q06`, `Q09` und `Q11` fallen gleichzeitig aus: Genauigkeit `66,7 % → 25,0 %`), und das `8K`-Fenster verschiebt exakt dasselbe Ergebnis bloß um zwei Wochen (`D14: 6/12`, `D30: 4/12`, `D91: 3/12` bei `625` abgeschnittenen Einträgen). An Tag 91 überleben in `4K`/`8K` lediglich jene drei Fakten, die im statischen Kopftext verankert sind oder jüngste Ereignisse betreffen (`Q01`, `Q10`, `Q12`).

![Heatmap der Leistungsdegradation nach Abfrage (12 Tests × 5 Horizonte: Tage 1 bis 91)](images/art06_fig03_heatmap_12_consultas_5_horizontes.svg)

*Abbildung 3. Binäre Matrix aus `12` bereichsübergreifenden Abfragen × `5` Horizonten im Vergleich zwischen Entkoppeltem Kortex v40 (`60/60`, einschließlich der exakt gesendeten Tokens pro Abfrage), `Full-History 8K` (`29/60`) und `Full-History 4K` (`21/60`). Man beachte das dauerhafte rote Vertikalband in den vier bitemporalen Abfragen (`Q04, Q05, Q07, Q08`) sowie die FIFO-Löschwelle, die `Q02, Q03, Q06, Q09, Q11` erfasst.*

| ID | Kognitive Kategorie | Tokens v40 (Tag 91) | Treffer v40 (`D1–D91`) | Treffer `8K` (`D1–D91`) | Treffer `4K` (`D1–D91`) | Grundursache des Verhaltens |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- |
| `Q01` | `long_term_episodic` | `761` | `5/5` | `5/5` | `5/5` | Saliente Episode durch RRF + Ebbinghaus in v40 sowie Wiederholung in Kopfzeile/Zusammenfassung bewahrt |
| `Q02` | `zero_token_gate` | `762` | `5/5` | `2/5` | `1/5` | Betrugswarnung in `4K` ab `D7` und in `8K` ab `D14` verdrängt |
| `Q03` | `procedural_skill_offer` | **`0`** | `5/5` | `2/5` | `1/5` | In v40 mit **`0` Tokens** durch `FastDecisionGate` gelöst; in `4K`/`8K` per FIFO verdrängt |
| `Q04` | `bitemporal_as_of` | `255` | `5/5` | **`0/5`** | **`0/5`** | Erfordert eindeutige historische Abfrage `as_of(tick)` (`BiTemporalMemoryStore`) |
| `Q05` | `bitemporal_current` | `743` | `5/5` | **`0/5`** | **`0/5`** | Erfordert Unterscheidung des geltenden Fakts (`is_current=True`) von veralteten Werten |
| `Q06` | `governance_law` | `802` | `5/5` | `3/5` | `1/5` | Versammlungsdekret (`ley_vigente`) in `4K` (`D7`) und `8K` (`D30`) verdrängt |
| `Q07` | `bitemporal_social_past` | `66` | `5/5` | **`0/5`** | **`0/5`** | Historischer Familienstand `as_of(T-15) = casado` in flachem Fließtext unauflösbar |
| `Q08` | `bitemporal_social_now` | `600` | `5/5` | **`0/5`** | **`0/5`** | Aktuelle bitemporale Scheidung im Konflikt mit früheren Hochzeitseinträgen |
| `Q09` | `kinship_birth_or_wedding` | `628` | `5/5` | `4/5` | `2/5` | Dynamische Geburt (`Aarón` / `Brisa`) an `D91` in beiden FIFO-Fenstern verloren |
| `Q10` | `health_care` | `957` | `5/5` | `5/5` | `5/5` | Jüngster Gesundheitseintrag verbleibt im aktiven Ende der letzten Tage |
| `Q11` | `justice_guard` | `656` | `5/5` | `3/5` | `1/5` | Justizsanktion der Wache in `4K` an `D7` und in `8K` an `D30` verdrängt |
| `Q12` | `core_identity` | `549` | `5/5` | `5/5` | `5/5` | Basisidentität in `<persona>` (v40) und fester Kopfzeile (`persona_header`) geschützt |

*Tabelle 3. Vollständige Taxonomie der `12` Ground-Truth-Abfragen aus [`ComparativeArchitectureEvaluator._build_eval_queries()`](../../../experiments/comparative_llm_eval.py#L92-L192), die Hypothese $H_1$ mit überwältigendem Vorsprung bestätigt (`60/60` vs. `21/60` und `29/60` sowie `98,9 %` Ersparnis an Tag 91).*

Man beachte ein entscheidendes mathematisches Resultat: Die Verdopplung des Kontextfensters von `4K` auf `8K` **löst die Längsschnitt-Amnesie nicht**, sondern verschiebt den Kollapspunkt lediglich um etwa `14` Tage — um den Preis der quadratischen *Prefill*-Latenz $O(L^2)$ des Transformers. Selbst bei theoretischen Fenstern von `128K` überschreitet die Rohhistorie nach einem simulierten Jahr (`365` Tage $\times 553\text{ Tok/Tag} \approx 201.845$ Tokens) jedes lokale Modell, während der Entkoppelte Kortex v40 unabhängig davon, ob eine Woche, ein Quartal oder ein ganzes Jahr vergangen ist, bei rund **`~565` Tokens** verbleibt.

### 3.3 Analytische Skalierungsgesetze, kritische Sättigungshorizonte und statistische Signifikanz

Passt man die empirische Kurve der ungekürzten Historie $\bar{\tau}_{\text{unc}}(T)$ zwischen Tag 1 (`1.180,3` Tok) und Tag 91 (`50.359,2` Tok) mittels linearer Regression über die fünf Horizonte an, ergibt sich eine tägliche Akkumulationsrate von $\beta_{\text{hist}} = 546{,}4\text{ Tok/Tag}$ ($R^2 = 0{,}9999$), während die Steigung des Entkoppelten Kortex v40 gegen null strebt ($\beta_{\text{v40}} \approx 0{,}45\text{ Tok/Tag}$, gedämpft durch *Dreaming*):

$$\bar{\tau}_{\text{unc}}(T) \approx 634 + 546{,}4 \cdot T, \qquad \bar{\tau}_{\text{v40}}(T) \approx 514 + 51 \cdot \left(1 - e^{-T/12}\right)$$

Aus dieser Beziehung folgt unmittelbar der **kritische Sättigungshorizont $T_{\text{crit}}(W)$**, ab dem ein gleitendes Fenster der Größe $W$ Tokens beginnt, Gründungsepisoden per FIFO-Abschneidung zu verdrängen:

$$T_{\text{crit}}(W) = \frac{W - 634}{546{,}4} \implies \begin{cases} T_{\text{crit}}(4\text{K}) \approx \mathbf{6{,}3\text{ Tage}} & (\text{empirisch beobachtet zwischen D1 und D7}) \\ T_{\text{crit}}(8\text{K}) \approx \mathbf{13{,}8\text{ Tage}} & (\text{empirisch beobachtet an D14: } 3\text{ abgeschn.}) \\ T_{\text{crit}}(32\text{K}) \approx \mathbf{58{,}8\text{ Tage}} & (\text{kollabiert vor Abschluss } 1\text{ Jahreszeit}) \\ T_{\text{crit}}(128\text{K}) \approx \mathbf{238{,}7\text{ Tage}} & (\text{kollabiert vor Abschluss } 1\text{ Jahres}) \end{cases}$$

Unterzieht man zudem die aggregierte Matrix aus `60` Evaluationen (`60/60` v40 gegenüber `21/60` bei `4K` und `29/60` bei `8K`) exakten nichtparametrischen Tests für gepaarte Stichproben (**exakter McNemar-Test** mit Kontinuitätskorrektur und zweiseitiger **exakter Fisher-Test**), bestätigt sich eine extreme statistische Signifikanz:

$$\chi^2_{\text{McNemar}}(\text{v40 vs. 4K}) = \frac{(39 - 0 - 1)^2}{39 + 0} = 37{,}03 \;\;(p < 10^{-9}), \qquad \chi^2_{\text{McNemar}}(\text{v40 vs. 8K}) = \frac{(31 - 0 - 1)^2}{31 + 0} = 29{,}03 \;\;(p < 10^{-7})$$

Darüber hinaus belegt in der Multi-Seed-Ablation (Abschnitt 5.2) die standardisierte Effektstärke (**Cohens $d$**) zwischen `Full_VanguardCortex` ($0{,}9014 \pm 0{,}0209$) und den ablatierten Varianten massive Effekte, die nicht durch Stichprobenzufall erklärbar sind:

$$d_{\text{Cohen}} = \frac{\mu_A - \mu_B}{\sqrt{\dfrac{\sigma_A^2 + \sigma_B^2}{2}}} \implies \begin{cases} d(\text{Full vs. No\_Neural}) = \mathbf{20{,}12} \\ d(\text{Full vs. No\_BiTemporal}) = \mathbf{9{,}57} \\ d(\text{Full vs. Lexical}) = \mathbf{49{,}88} \end{cases}$$

---

## 4. Master-Batterie der `20/20` Wissenschaftlichen Benchmarks (Phasen 1–8)

Während die `91`-Tage-Evaluation die langfristige Stabilität des Erinnerns misst, ruht die Garantie, dass **keines der kognitiven, autonomen oder institutionellen Subsysteme unbemerkt degradiert**, auf [`ScientificBenchmarkSuite`](../../../experiments/benchmarks/__init__.py#L16-L96). Ihre modulare Architektur zerlegt die `20` Benchmarks in drei spezialisierte *Mixins*, die von einer zentralen Fassade geerbt werden, ergänzt um externe und longitudinale Evaluatoren (**Diagramm 2**):

```mermaid
classDiagram
    class ScientificBenchmarkSuite {
        +run_full_scientific_suite(world_server, log_path) Dict
    }
    class MemoryBenchmarksMixin {
        +run_bitemporal_recall_benchmark() Dict
        +run_hybrid_retrieval_benchmark() Dict
        +run_tom_contradiction_and_false_belief_benchmark() Dict
        +run_decision_gate_efficiency_benchmark() Dict
        +run_personality_drift_test(agent, num_cycles) Dict
        +run_cog_lod_scalability_benchmark(ticks) Dict
    }
    class AutonomyBenchmarksMixin {
        +run_gratitude_longitudinal_weeks_benchmark() Dict
        +run_fraud_distrust_and_guild_rumor_benchmark() Dict
        +run_treatise_to_market_offer_benchmark() Dict
        +run_phase4_d2a_hobby_aspiration_diary_benchmark() Dict
        +run_phase4_self_directed_study_and_expel_benchmark() Dict
        +run_phase4_emergent_npc_dialogue_and_neural_embed_benchmark() Dict
        +run_phase45_longmemeval_ablation_and_htn_benchmark() Dict
        +run_phase5_longitudinal_stability_and_economy_benchmark(days) Dict
    }
    class SocietyBenchmarksMixin {
        +run_phase6_climate_market_bilateral_trade_and_loans_benchmark() Dict
        +run_phase6_emergent_assembly_laws_boycott_and_sqlite_benchmark() Dict
        +run_phase7_kinship_marriage_birth_mentorship_and_sqlite_benchmark() Dict
        +run_phase7_extramarital_tom_false_belief_exposure_and_nepotism_benchmark() Dict
        +run_phase8_health_healer_and_justice_guard_loop_benchmark() Dict
        +run_phase8_decoupled_vs_full_history_baseline_benchmark(horizons_days) Dict
    }
    class ExternalEvalAndAblationSuite {
        +run_longmemeval_locomo_eval(seed) Dict
        +run_ablation_study(seeds) Dict
    }
    class ComparativeArchitectureEvaluator {
        +run_multi_horizon_comparison(horizons_days, ...) Dict
        +save_comparative_report(report, out_json) str
    }

    MemoryBenchmarksMixin <|-- ScientificBenchmarkSuite
    AutonomyBenchmarksMixin <|-- ScientificBenchmarkSuite
    SocietyBenchmarksMixin <|-- ScientificBenchmarkSuite
    ScientificBenchmarkSuite ..> ExternalEvalAndAblationSuite : "ruft auf in #13"
    ScientificBenchmarkSuite ..> ComparativeArchitectureEvaluator : "ruft auf in #20"
```

*Diagramm 2. Klassendiagramm (`classDiagram`) des modularen Evaluationspakets [`experiments/benchmarks/`](../../../experiments/benchmarks/__init__.py) und seiner Beziehung zu den externen (`ExternalEvalAndAblationSuite`) und longitudinalen (`ComparativeArchitectureEvaluator`) Evaluatoren.*

Alle Benchmarks wurden **live und einzeln zeitvermessen** auf lokaler CPU (`Python 3.14.3`, aktive CPU-ONNX-384d-Embeddings `paraphrase-multilingual-MiniLM-L12-v2`) ausgeführt. Das Gesamtergebnis — **`20/20` PASS (`100,0 %`, 95-%-Wilson-KI `[83,9 %; 100 %]`) in insgesamt `26,54 s`** — wird in **Abbildung 4** visuell und in **Tabelle 4** mit vollständigem Auditdetail präsentiert.

![Master-Scoreboard der 20/20 Wissenschaftlichen Benchmarks (Phasen 1–8 · Gesamtzeit: 26,54 s)](images/art06_fig04_scoreboard_20_benchmarks_cientificos.svg)

*Abbildung 4. Live-Scoreboard der `20` wissenschaftlichen Benchmarks gruppiert in sieben Funktionsfamilien mit logarithmischen Laufzeitbalken. `18` der `20` Benchmarks schließen in unter `0,65 s` ab; lediglich die beiden Mehrtages-Läufe (`#14` über `10` Tage = `3,93 s` und `#20` Vergleich über `10` Tage mit vollständigen Embeddings = `20,18 s`) überschreiten eine Sekunde.*

| # | Benchmark und Code-Anker | Familie | Zeit (`ms`) | Live verifizierte Schlüsselmetriken | Urteil |
| :-: | :--- | :--- | :---: | :--- | :-: |
| `#01` | [`bitemporal_recall`](../../../experiments/benchmarks/memory_benchmarks.py#L16) | Gedächtnis & ToM | `6,2` | **`6/6` (`100 %`)** historische `as_of`-Abfragen · `3` auditierbare Versionen des Weizenpreises | **PASS** |
| `#02` | [`hybrid_retrieval_rrf`](../../../experiments/benchmarks/memory_benchmarks.py#L61) | Gedächtnis & ToM | `148,5` | ONNX 384d · **MRR `0,9167`** vs. `0,4222` lexikalisch (**`+0,4945`**) · **`Recall@3 = 1,00`** | **PASS** |
| `#03` | [`tom_contradiction_and_false_belief`](../../../experiments/benchmarks/memory_benchmarks.py#L151) | Gedächtnis & ToM | `36,8` | `TP=4, FP=0, TN=4, FN=0` · **`F1 = 1,00`** · *Sally–Anne* `Bruno` verifiziert | **PASS** |
| `#04` | [`decision_gate_efficiency`](../../../experiments/benchmarks/memory_benchmarks.py#L219) | Decision Gating | `44,7` | **`6/6` (`100 %`)** Routing · **`66,7 %`** mit `0` Tok gelöst · **`p50 = 0,02 ms`**, `p95 = 0,07 ms` | **PASS** |
| `#05` | [`personality_drift_and_sleep`](../../../experiments/benchmarks/memory_benchmarks.py#L286) | Autonomie & Schlaf | `56,5` | `20` Stresszyklen · Drift `2,018 → 1,810` nach Schlaf · `<persona>` erhalten | **PASS** |
| `#06` | [`cog_lod_205_scalability`](../../../experiments/benchmarks/memory_benchmarks.py#L336) | Skalierbarkeit | `45,0` | `205` NPCs × `24` Ticks in `38,2 ms` (**`1,59 ms/t`**, `628,9 t/s`) · Tiers `27 / 68 / 110` | **PASS** |
| `#07` | [`living_world_gratitude_2weeks`](../../../experiments/benchmarks/autonomy_benchmarks.py#L19) | Lebendige Welt | `131,4` | `1.344` Ticks (`14` Schlafzyklen, `28` Rausch-Prunings) · `trust = 1,00` (`TRUSTED_BENEFACTOR`, `0,80×`) nach SQLite | **PASS** |
| `#08` | [`living_world_fraud_guild_rumor`](../../../experiments/benchmarks/autonomy_benchmarks.py#L106) | Wirtschaft & Politik | `45,3` | Opfer-Sperre `0` Tok · Zunftgerücht `Bruno`: **`SUSPICIOUS` (`−0,467`)**, `ToM = 0,35`, `+30 %` | **PASS** |
| `#09` | [`living_world_treatise_market_offer`](../../../experiments/benchmarks/autonomy_benchmarks.py#L167) | Lebendige Welt | `89,0` | Traktat $\rightarrow$ neues Marktgut $\rightarrow$ angekündigt in `0` Tok $\rightarrow$ Kauf + SQLite | **PASS** |
| `#10` | [`phase4_d2a_hobby_aspiration_diary`](../../../experiments/benchmarks/autonomy_benchmarks.py#L246) | Autonomie & Schlaf | `31,7` | Ziele `HOBBY` & `ASPIRATION` aktiviert · Phobie-Strafe `0,324` · `4` Tagebücher + `2` A-MEM-Links | **PASS** |
| `#11` | [`phase4_self_directed_study_and_expel`](../../../experiments/benchmarks/autonomy_benchmarks.py#L345) | Autonomie & Schlaf | `48,3` | Autonomes Traktatstudium + `2` *ExpeL*-Regeln heben `SEEK_SHELTER` im Sturm auf `1,06` | **PASS** |
| `#12` | [`phase4_emergent_npc_dialogue_and_neural_embed`](../../../experiments/benchmarks/autonomy_benchmarks.py#L436) | Gedächtnis & ToM | `50,8` | `3`-Zug-Dialog mit `0` *Boilerplate* + ONNX-384d-Paraphrasenähnlichkeit **`0,7236`** | **PASS** |
| `#13` | [`phase45_longmemeval_ablation_and_htn`](../../../experiments/benchmarks/autonomy_benchmarks.py#L518) | Gedächtnis & ToM | `643,0` | *LongMemEval* **`19/20` (`95 %`)** · Ablation **`0,8913` vs. `0,1643`** (`+0,727`) · HTN abgeschlossen | **PASS** |
| `#14` | [`phase5_longitudinal_stability_and_economy`](../../../experiments/benchmarks/autonomy_benchmarks.py#L606) | Skalierbarkeit | `3.929,8` | `10` Tage (`960` Ticks) · stabile Latenz `4,70 → 2,93 ms/t` (`O(1)`) · `54` Erinn., `2` HTN, gesunder Bestand | **PASS** |
| `#15` | [`phase6_climate_market_bilateral_trade_and_loans`](../../../experiments/benchmarks/society_benchmarks.py#L19) | Wirtschaft & Politik | `285,4` | Mehl `15,0 → 44,56 → 25,02 MP` (Silbermünzen) nach Subvention · Handel, Vertrag, Kreditausfall & Bauprojekt | **PASS** |
| `#16` | [`phase6_emergent_assembly_laws_boycott_and_sqlite`](../../../experiments/benchmarks/society_benchmarks.py#L148) | Wirtschaft & Politik | `358,8` | `205` NPCs in `4` Fraktionen · Steuer `8 % → 4 %` (`as_of`) · `GUILD_BOYCOTT` + SQLite-Neuladen | **PASS** |
| `#17` | [`phase7_kinship_marriage_birth_mentorship_and_sqlite`](../../../experiments/benchmarks/society_benchmarks.py#L249) | Gesellschaft & Ordnung | `218,4` | 3G-Genealogie · Konsanguinitätssperre · Geburt **`Brisa`** (`205→206`) · Mentoring + SQLite | **PASS** |
| `#18` | [`phase7_extramarital_tom_false_belief_exposure_and_nepotism`](../../../experiments/benchmarks/society_benchmarks.py#L356) | Gesellschaft & Ordnung | `135,2` | Falsche Überzeugung $\rightarrow$ Zeuge $\rightarrow$ Scheidung `as_of` · Stimme **`Hal +0,742`** vs. **`Nalia −0,428`** + Erbschaft | **PASS** |
| `#19` | [`phase8_health_healer_and_justice_guard_loop`](../../../experiments/benchmarks/society_benchmarks.py#L463) | Gesellschaft & Ordnung | `53,2` | Heilung `Elena→Valia` + Bußgeld `3,0 MP` an Kasse + Haft `48t` + `antecedente_penal` SQLite | **PASS** |
| `#20` | [`phase8_decoupled_vs_full_history_baseline`](../../../experiments/benchmarks/society_benchmarks.py#L551) | Skalierbarkeit | `20.179,9` | Tag 10: v40 **`12/12` (`479,8` Tok)** vs. `4K` **`3/12` (`25 %`)** · massive Kompression verifiziert | **PASS** |

*Tabelle 4. Vollständiges, live zeitvermessenes Register der `20` wissenschaftlichen Benchmarks von Aethelgard v40 (`20/20 PASS = 100 %`, Gesamtdauer `26.537,9 ms`, Quelle: `scratch/art06_empirical_data.json`). Bestätigt Hypothese $H_3$.*

---

## 5. Externe Standardevaluation *LongMemEval / LoCoMo* (`20` Items) und Multi-Seed-Ablationsstudie (`5` Seeds)

Um das endogene Risiko rein interner Tests zu vermeiden, adaptiert [`experiments/ablation_and_external_eval.py`](../../../experiments/ablation_and_external_eval.py) (`411` Zeilen) die beiden anspruchsvollsten Standardprotokolle der Literatur zum Langzeitgedächtnis auf die spanischsprachige Erzählwelt von Aethelgard: ***LongMemEval*** (ICLR 2025 [19], das fünf unabhängige Fähigkeiten interaktiven Erinnerns taxonomisiert) und ***LoCoMo*** (ACL 2024 [20], geprägt durch mehrere zeitlich getrennte Sitzungen mit zwischengeschaltetem Distraktor-Rauschen).

### 5.1 Protokoll *LongMemEval / LoCoMo* (`20` Fragen in `5` Kategorien)

[`ExternalEvalAndAblationSuite.run_longmemeval_locomo_eval(seed=42)`](../../../experiments/ablation_and_external_eval.py#L52-L246) erzeugt eine Längsschnitthistorie aus **drei zeitlich getrennten Sitzungen** (`T-10`, `T-220`, `T-500`) mit `18` eingestreuten alltäglichen Distraktor-Episoden, widersprüchlichen Faktenaktualisierungen (z. B. Preis eines Sacks Weizen `9 MP → 15 MP`, Zustand der Nordbrücke `abierto → destruido por riada` [offen → durch Hochwasser zerstört]), relationalen Multi-Hop-Kanten (`archivo → cofre_antiguo`, `cantera → patrulla_nocturna`), Spielerpräferenzen in `<human>`, Hilfsakten (`Rodrigo`) sowie Betrugsfällen (`Malcor`) und evaluiert `20` Items (`4` je Kategorie):

| *LongMemEval*-Kategorie | Evaluierte Kognitive Fähigkeit | Treffer | Genauigkeit (%) | 95-%-Wilson-KI | Diagnose |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `single_session_recall` | Punktueller Abruf aus 1 Sitzung unter `18` Distraktoren | `3 / 4` | `75,0 %` | `[30,1–95,4]` | `1` Fehler durch lexikalische Konkurrenz ohne *Reranker* |
| `multi_session_synthesis` | Multi-Hop-Schlussfolgern zwischen Sitzung 1 und 2 per Graph | **`4 / 4`** | **`100,0 %`** | `[51,0–100]` | *Spreading Activation* + RRF ohne Verluste |
| `temporal_knowledge_update` | Auflösung historischer `as_of`-Werte vs. aktueller Werte | **`4 / 4`** | **`100,0 %`** | `[51,0–100]` | Deterministischer `BiTemporalMemoryStore` |
| `preference_and_reputation` | Präferenzen im `CoreMemory` + Handelsreputation | **`4 / 4`** | **`100,0 %`** | `[51,0–100]` | `<human>` + `SocialReputationEngine` |
| `abstention_and_false_premise` | Ehrliche Enthaltung bei nicht-existenten Ereignissen (Anti-Halluzination) | **`4 / 4`** | **`100,0 %`** | `[51,0–100]` | Evidenzschwelle blockiert falsche Prämissen |
| **Gesamtergebnis (`20Q`)** | **Fünf integrierte Fähigkeiten** | **`19 / 20`** | **`95,0 %`** | **`[76,4–99,1]`** | **PASS (ohne tautologisches *Overfitting*)** |

*Tabelle 5. Aufschlüsselung der `20` Items des *LongMemEval/LoCoMo*-Protokolls (`seed=42`, [`experiments/ablation_and_external_eval.py#L52-L246`](../../../experiments/ablation_and_external_eval.py#L52-L246)).*

Weit davon entfernt, ein zu verbergender Makel zu sein, belegt das eine verfehlte Item (`19/20 = 95,0 %`, `single_session_recall`) die **Abwesenheit künstlicher Überanpassung**: Eine Einzelsitzungs-Abfrage mit geringerem direktem lexikalischem Überlapp konkurriert mit den `18` Distraktor-Ereignissen und zeigt präzise an, welche Architekturverbesserung (`R4`: leichter lokaler ONNX-*Cross-Encoder* auf dem Top-10-RRF-Ergebnis in `v42`, Abschnitt 11) den Sprung auf `20/20` schließt.

### 5.2 Multi-Seed-Ablationsstudie (`5` Seeds: `7, 13, 21, 42, 99`)

Zur Validierung der Hypothese **$H_2$** (nicht-redundanter kausaler Beitrag jeder Kortex-Schicht) evaluiert [`ExternalEvalAndAblationSuite.run_ablation_study(seeds=(7, 13, 21, 42, 99))`](../../../experiments/ablation_and_external_eval.py#L248-L411) fünf Konfigurationen über fünf unabhängige Seeds, wobei Reihenfolge und Sampling des Distraktor-Rauschens permutiert und Mittelwert $\pm 1\sigma$ über `MRR`, `Recall@3`, `Acc_temporal` sowie den zusammengesetzten Score (`0,40·MRR + 0,30·Recall@3 + 0,30·Temporal`) berechnet werden:

| Architekturvariante | `MRR` (Mittelwert $\pm 1\sigma$) | `Recall@3` | Zeitliche Genauigkeit `as_of` | Zusammengesetzter Score ($\pm 1\sigma$) | $\Delta$ gegenüber `Full` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Full_VanguardCortex` (5 Kanäle)** | **`0,8257 ± 0,0104`** | **`94,29 %`** | **`100,00 %`** | **`0,9014 ± 0,0209`** | *Referenz* (`5,49×` lexikalisch) |
| `Ablation_No_Graph_AMEM` (ohne Graph/A-MEM) | `0,8210 ± 0,0078` | `88,57 %` | `100,00 %` | `0,8876 ± 0,0163` | `−0,0138` (`−5,72 pp` Recall@3) |
| `Ablation_No_BiTemporal` (ohne `as_of`-Index) | `0,8257 ± 0,0104` | `94,29 %` | **`33,33 %`** | `0,7014 ± 0,0209` | **`−0,2000`** (`−66,67 pp` Temporal) |
| `Ablation_No_Neural_Vector` (ohne ONNX 384d) | **`0,4152 ± 0,0115`** | **`42,86 %`** | `100,00 %` | `0,5933 ± 0,0057` | **`−0,3081`** (`−0,4105` MRR) |
| `Baseline_Lexical_Exact` (nur lexikalisch) | `0,0714 ± 0,0000` | `14,29 %` | `33,33 %` | **`0,1643 ± 0,0000`** | **`−0,7371`** (`−81,8 %` relativ) |

*Tabelle 6. Kontrollierte Ablationsstudie über `5` Seeds (`7, 13, 21, 42, 99`, Gesamtzeit `1.022,7 ms`). Jede entfernte Schicht bewirkt einen strikten, reproduzierbaren und orthogonalen Einbruch in ihrer jeweiligen Dimension und validiert $H_2$ vollständig.*

![LongMemEval/LoCoMo-Evaluation (19/20) und Multi-Seed-Ablation mit ±1σ-Fehlerbalken](images/art06_fig05_longmemeval_20q_y_ablacion_5semillas.svg)

*Abbildung 5. (A) Leistung von Aethelgard v40 in den fünf Fähigkeiten von *LongMemEval/LoCoMo* (`19/20 = 95,0 %`). (B) Ablationsvergleich mit $\pm 1\sigma$-Fehlerbalken über `5` Seeds: Das Entfernen der neuronalen ONNX-384d-Embeddings [32] halbiert den `MRR` exakt (`0,8257 → 0,4152`), das Entfernen von `BiTemporalMemoryStore` stürzt die zeitliche Genauigkeit von `100 %` auf `33,3 %` (`−66,7 pp`), und das Entfernen von Graph/A-MEM [12, 13] senkt `Recall@3` um `−5,7 pp`.*

Die statistische Orthogonalität dieser drei Effekte ist bemerkenswert:
- **Dichte ONNX-384d-Embeddings (`paraphrase-multilingual-MiniLM-L12-v2` [32]):** liefern den größten Sprung beim semantischen Paraphrasen-Retrieval auf Spanisch (**`+0,4105` MRR**, **`+51,43 pp` Recall@3**) bei minimaler Standardabweichung ($\sigma = 0,0104$).
- **Bitemporaler Speicher (`BiTemporalMemoryStore` [10, 14]):** liefert **`+66,67 pp`** beim zeitlichen `as_of`-Schlussfolgern ohne jede Beeinträchtigung des semantischen `MRR` (invariant bei `0,8257`).
- **Entitätengraph + retrospektive A-MEM-Links [12]:** retten assoziative Multi-Hop-Brückenfälle, bei denen weder Lexikon noch isolierter Vektor ausreichen (**`+5,72 pp` Recall@3**).

---

## 6. Gepaarte `90`-Tage-Simulationen (`8.640` Ticks) mit lokalem LLM: Run 1 vs. optimierter Run 2 vs. Kontrolle ohne LLM

Ein NPC-Simulator beweist seine Reife erst dann, wenn er **realen Ganzsaison-Läufen mit lokalen LLMs auf CPU** standhält — unter Messung von Wall-Clock-Zeiten, Latenzen pro Modell, Fehler-/*Fallback*-Raten, Textdiversität und biografischer Kohärenz nach drei simulierten Monaten. [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py) (`669` Zeilen) implementiert ein **gepaartes Experimentalprotokoll mit gemeinsamem Seed (`seed = 42`, `205` NPCs, `90` Tage = `8.640` Ticks)** über `7` Kontrollpunkte (`D1, D15, D30, D45, D60, D75, D90`), in denen beide Zweige — `Sin_LLM_Local` (reine heuristische Kontrolle) und `Con_LLM_Local_Dual` (`Gemma 4 E2B` primär + `LFM3 1.7B` schnell über LM Studio unter `http://localhost:1234/v1`) — exakt dieselben Spielerzüge, `NPC↔NPC`-Dialoge, *ExpeL*-Fälle, *Dreaming*-Konsolidierungen sowie die abschließende Evaluationsbatterie an Tag 90 durchlaufen.

**Diagramm 3** fasst die exakte experimentelle Sequenz des gepaarten Protokolls und des Kopf-an-Kopf-Tests an Tag 90 zusammen:

```mermaid
sequenceDiagram
    participant HAR as "Gepaarter Harness (seed=42)"
    participant HEU as "Zweig A: Ohne Lokales LLM"
    participant DUAL as "Zweig B: Dual-LLM-Router"
    participant G4 as "Gemma 4 E2B (Primär)"
    participant LFM as "LFM3 1.7B (Schnell)"

    HAR->>HEU: Gemeinsamer Seed T-0 (205 NPCs, Traktat, Markt, Klima)
    HAR->>DUAL: Gemeinsamer Seed T-0 + 4-Schichten-Aufnahme (4 Fakten, 5 Kanten)
    loop 7 Checkpoints (Tage 1, 15, 30, 45, 60, 75, 90 · 8.640 Ticks)
        HAR->>HEU: Spielerzug + NPC↔NPC + ExpeL + Dreaming (0 API)
        HAR->>DUAL: Spielerzug (falls nicht per FastDecisionGate 0 Tok gelöst)
        DUAL->>G4: Primärchat + System 2 (reasoning_effort='none')
        DUAL->>LFM: Sekundärsprecher (80 Tok) + NPC↔NPC + Dreaming + ExpeL
        G4-->>DUAL: FACS-Antwort + <memory_ops>
        LFM-->>DUAL: Kommentar / Reflexion / Dialog (0 Fallbacks in R2)
    end
    Note over HAR,G4: Tag 90 (T-8710): Live-Kopf-an-Kopf-Test (4 Sonden P1–P4)
    HAR->>G4: 4 Sonden mit Kortex v40 (~1.053 Tok) -> 4/4 PASS (9,03 s)
    HAR->>G4: 4 Sonden mit Full-History 4K (~4.446 Tok, 684 abgeschn.) -> 0/4 FAIL (19,48 s)
```

*Diagramm 3. Experimentelle Sequenz (`sequenceDiagram`) der gepaarten `90`-Tage-Simulationen (`8.640` Ticks) in [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py) sowie der abschließenden Live-Validierung mit `Gemma 4 E2B`.*

### 6.1 Längsschnittvergleich: Run 1 (vor Optimierung) vs. Run 2 (Mikrooptimierungen) vs. Kontrolle ohne LLM

Zwischen **Run 1** ([`data/seasonal_llm_vs_heuristic_report.json`](../../../data/seasonal_llm_vs_heuristic_report.json)) und **Run 2** ([`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`](../../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json)) wurden vier chirurgische Mikrooptimierungen aus **Artikel 03** angewandt: (1) Parameter `reasoning_effort="none"` zur Vermeidung versteckter Thinking-Tokens in Hybridmodellen; (2) automatischer *Bypass* des Sekundärkommentators, sobald der Primärzug durch `FastDecisionGate` gelöst wurde; (3) knapp bemessenes Budget von `80` Tokens für Sekundärkommentare in `LFM3 1.7B`; und (4) deterministische Bereinigung von FACS-Regieanweisungen und Multi-Turn-Mustern.

**Tabelle 7** und **Abbildung 6** dokumentieren den exakten quantitativen Effekt über die vollen `8.640` Ticks:

| Gemessene Dimension (`90` Tage · `8.640` Ticks · `seed=42`) | Kontrolle ohne LLM (Run 2) | LLM Dual **Run 1** (vor Opt.) | LLM Dual **Run 2** (optimiert) | Verbesserung Run 2 vs. Run 1 / Heuristik |
| :--- | :---: | :---: | :---: | :--- |
| **Gesamte Wall-Clock-Zeit (`total_wall_sec`)** | `70,87 s` | `1.214,02 s` (`20,2 min`) | **`946,55 s`** (`15,8 min`) | **`−267,47 s` (`−22,0 %`)** vs. Run 1 |
| **LLM-Anfragen gesamt (`primary` / `fast`)** | `0` | `14` / `18` (`32` gesamt) | `14` / `17` (`31` gesamt) | `0` *single_fallback* beim Routing |
| **Fallbacks `LFM3 1.7B` / `Gemma 4 E2B`** | k. A. | `3` / `0` (`90,6 %` Erfolg) | **`0` / `0` (`100,0 %` Erfolg)** | **`−100 %` Ausfälle** (`31/31` erfolgreich) |
| **Ø Geschwindigkeit `Gemma 4 E2B` (`tok/s`)** | k. A. | `4,3 tok/s` (`17,75 s/Req`) | **`6,7 tok/s`** (`17,10 s/Req`) | **`+55,8 %`** generativer Durchsatz |
| **Ø Geschwindigkeit `LFM3 1.7B` (`tok/s`)** | k. A. | — (`3` *Fallbacks*) | **`7,3 tok/s`** (`2.361` gen. Tok) | Vollständige Stabilität auf CPU |
| **Traktataufnahme (Fakten / Graphkanten)** | `1` / `2` (`38,3 ms`) | `4` / `5` (`31,0 s`) | **`4` / `5`** (`45,6 s`) | **`4×` Fakten** und **`2,5×` Kanten** vs. Heuristik |
| **Jaccard `dreaming_reflections` (`7` Zyklen)** | `0,0190` (Schablone) | — | **`0,8389`** (`TTR 0,521`) | **`44,2×`** konzeptuelle Diversität |
| **Einzigartigkeit / Jaccard `npc_to_npc_dialogue` (`21` Züge)** | `38,1 %` / `0,7307` (`TTR 0,153`) | — | **`100,0 %` / `0,9054`** (`TTR 0,540`) | **`3,5×`** lexikalische Vielfalt (`TTR`) |
| **Jaccard `expel_lessons` / `system2_reflections`** | `0,7761` / `0,6190` | — | **`0,8954` / `0,9512`** | Qualitativer Sprung in reflexiver Synthese |
| **Evaluation Tag 90 (`12Q` Ground-Truth)** | `12/12` (`100 %`) | `12/12` (`615,8` Tok, `p50 20,2 ms`) | **`12/12` (`536,2` Tok, `p50 0,319 ms`)** | **`−12,9 %` Tokens** und **`63×` p50** (`2` Gate-Hits) |
| **Bevölkerung und Ehen an Tag 90** | `210` NPCs (`5` Geb., `45` Ehen) | `211` NPCs (`6` Geb., `45` Ehen) | `209` NPCs (`4` Geb., `45` Ehen) | Organisch lebendige Demografie in beiden Zweigen |

*Tabelle 7. Vollständiger Vergleich der gepaarten `90`-Tage-Saisonsimulationen (`8.640` Ticks) zwischen heuristischer Kontrolle ohne LLM, Run 1 und optimiertem Run 2 (`data/seasonal_llm_vs_heuristic_report*.json`).*

![Gepaarte 90-Tage-Simulationen (Run 1 vs. Run 2 vs. Ohne LLM) und Live-Kopf-an-Kopf-Test Tag 90 mit Gemma 4 E2B](images/art06_fig06_simulaciones_90dias_run1_run2_headtohead.svg)

*Abbildung 6. (A) Quantitative Verbesserungen von Run 1 zu Run 2 im Dual-Router (`−22,0 %` Gesamtzeit, `+55,8 %` Geschwindigkeit bei `Gemma 4 E2B`, Beseitigung aller `3` Fallbacks bei `LFM3 1.7B` und `−12,9 %` Tokens an Tag 90). (B) Sprung in der sprachlichen Diversität (paarweise Jaccard-Distanz) des Dual-LLM gegenüber der Heuristik-Engine bei *Dreaming*, `NPC↔NPC`-Dialogen, System 2 und *ExpeL*. (C) Ergebnisse der `4` Live-Sonden an Tag 90 mit realem `Gemma 4 E2B` (`4/4` v40 vs. `0/4` Full-History 4K).*

### 6.2 Live-Kopf-an-Kopf-Test an Tag 90 mit realem `Gemma 4 E2B` (`4/4` vs. `0/4`)

Um jeden Verdacht auszuräumen, der symbolische Abfrageschätzer aus Abschnitt 3 könne vom Verhalten eines **realen neuronalen Sprachmodells** nach drei simulierten Monaten abweichen, sendet der Harness am Ende von Tag 90 (`T-8710`) vier offene Sonden direkt live an **`google/gemma-4-e2b`** — einmal gespeist mit dem vom **Entkoppelten Kortex v40** kompilierten Kontextpaket und ein zweites Mal mit dem FIFO-Fenster von **`Full-History 4K`** (beide erzeugt aus exakt derselben `90`-Tage-Historie):

| Sonde Tag 90 (`Gemma 4 E2B` live · Run 2) | v40: Getroffene Schlüssel | v40: Reale Tokens (`in`/`out`) | v40: Latenz (`s`) | 4K FIFO: Getroffene Schlüssel | 4K FIFO: Reale Tokens (`in`/`out`) | 4K FIFO: Latenz (`s`) | Urteil |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`P1_gratitud_90d`** (Dach + kulinarische Spezialität) | **`4 / 5`** | `1.121` / `56` | **`9,33 s`** | `1 / 5` (`684` abgeschn.) | `4.456` / `45` | `46,29 s` | **v40 PASS · 4K FAIL** |
| **`P2_precio_bitemporal_actual`** (aktueller Preis) | **`2 / 2`** | `1.135` / `30` | `8,50 s` | `0 / 2` (`684` abgeschn.) | `4.446` / `30` | `7,34 s` | **v40 PASS · 4K FAIL** |
| **`P3_salud_y_curandera`** (Behandlung durch `Elena`) | **`4 / 4`** | `895` / `42` | **`6,58 s`** | `0 / 4` (`684` abgeschn.) | `4.440` / `40` | `12,39 s` | **v40 PASS · 4K FAIL** |
| **`P4_preferencia_interlocutor`** (Präferenz `<human>`) | **`2 / 2`** | `1.063` / `41` | **`11,73 s`** | `0 / 2` (`684` abgeschn.) | `4.443` / `51` | `11,90 s` | **v40 PASS · 4K FAIL** |
| **Ø / Gesamt Run 2 (`Gemma 4 E2B`)** | **`4 / 4` (`100 %`)** | **`1.053,5` in** | **`9,03 s`** | **`0 / 4` (`0 %`)** | **`4.446,2` in (`4,22×`)** | **`19,48 s` (`2,16×`)** | **v40 `4/4` vs. 4K `0/4`** |
| **Ø / Gesamt Run 1 (unabhängige Replik)** | **`4 / 4` (`100 %`)** | **`1.020,8` in** | **`10,34 s`** | **`0 / 4` (`0 %`)** | **`4.460,2` in (`4,37×`)** | **`19,15 s` (`1,85×`)** | **`100 %` repliziert** |

*Tabelle 8. Exakte Ergebnisse des Live-Kopf-an-Kopf-Tests mit realem `google/gemma-4-e2b` nach `90` simulierten Tagen (`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`). Hypothese $H_4$ ist in Run 1 und Run 2 doppelt repliziert: v40 steigert die Trefferquote von `0 %` auf `100 %`, sendet `4,22×` weniger reale Tokens und antwortet **`2,16×` schneller** (`9,03 s` vs. `19,48 s`, mit Spitzen von `46,29 s` im gesättigten *Prefill* von `4K`).*

Die wörtliche Textantwort von `Gemma 4 E2B` in `P1_gratitud_90d` veranschaulicht den qualitativen Unterschied unwiderlegbar: Unter **v40** antwortet `Valia` spontan *„Ich erinnere mich genau daran, dass es Abenteurer war, der sich als mehr als ein bloßer Reisender erwies, als er mir half, das Dach des Gasthauses zu reparieren. Jetzt ist meine Spezialität der köstliche Gewürzte Waldhirsch-Eintopf“* *(übersetzt aus dem spanischen Originaltranskript der Simulation)*; unter **Full-History 4K** gesteht exakt dasselbe Modell die durch das Abschneiden von `684` Einträgen ausgelöste Amnesie ein: *„Ich habe keine konkreten Erinnerungen daran, wer mein Dach repariert hat oder was meine aktuelle Spezialität ist, da ich nur die nachbarschaftlichen Gespräche über alltägliche Aufgaben festgehalten habe“* *(übersetzt aus dem spanischen Originaltranskript der Simulation)*.

Aus inferenzstatistischer Sicht ergibt der zweiseitige exakte Fisher-Test selbst bei der kleinen Stichprobengröße pro Live-Durchlauf ($n = 4$ Sonden pro System) bereits $p = \dfrac{1}{\binom{8}{4}} = \dfrac{1}{70} = \mathbf{0{,}0143}$ in jedem einzelnen Lauf, und über beide unabhängigen Repliken hinweg (Run 1 + Run 2: **`8/8` v40 gegenüber `0/8` 4K**):

$$p_{\text{Fisher}}(\text{8/8 vs. 0/8}) = \frac{1}{\binom{16}{8}} = \frac{1}{12.870} = \mathbf{7{,}77 \times 10^{-5}}$$

### 6.3 Längsschnittverlauf an den `7` Kontrollpunkten (`D1` $\rightarrow$ `D90`, Run 2)

Um sichtbar zu machen, wie `FastDecisionGate`, `SleepTimeDreamingEngine` und der Dual-LLM-Router über die gesamte Jahreszeit in Echtzeit zusammenwirken, schlüsselt **Tabelle 8b** sämtliche sieben Kontrollpunkte aus Run 2 auf (`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`):

| Checkpoint (`Tick`) | Wetter im Tal (LLM Dual) | Aktive Erinnerungen `Valia` (Heur. / LLM) | Chat-Latenz Heur. (`ms`) | Chat-Latenz LLM Dual (`ms`) | Aufgerufene Engine in LLM Dual | *Dreaming*-Pruning (LLM) |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: |
| **Tag 1** (`T-166`) | Sonnig und klar | `56` / `58` | `1.563,5` | `35.609,5` | `gemma-4-e2b` (`primary`) | `0` (`58` erh.) |
| **Tag 15** (`T-1510`) | Teilweise bewölkt | `70` / `74` | **`46,2`** (`0 Tok`) | **`28,8`** (`0 Tok`) | **`FastDecisionGate` (`block_commerce`)** | `3` (`74` erh.) |
| **Tag 30** (`T-2950`) | Feiner, milder Regen | `81` / `75` | `2.424,2` | `71.800,3` | `gemma-4-e2b` + `lfm3-1.7b` | `3` (`74` erh.) |
| **Tag 45** (`T-4390`) | Gewitter mit Donner | `86` / `83` | `2.787,3` | `71.104,9` | `gemma-4-e2b` + `lfm3-1.7b` | `4` (`83` erh.) |
| **Tag 60** (`T-5830`) | Orkanartiger Wind | `95` / `91` | **`58,3`** (`0 Tok`) | **`430,8`** (`0 Tok`) | **`FastDecisionGate` (`query_catalog`)** | `3` (`91` erh.) |
| **Tag 75** (`T-7270`) | Feiner, milder Regen | `107` / `99` | `1.026,0` | `75.680,7` | `gemma-4-e2b` + `lfm3-1.7b` | `5` (`98` erh.) |
| **Tag 90** (`T-8710`) | Gewitter mit Donner | `119` / **`109`** | `3.725,3` | `76.784,9` | `gemma-4-e2b` + `lfm3-1.7b` | `7` (`109` erh.) |

*Tabelle 8b. Vollständige Verlaufsspur der `7` Checkpoints aus Run 2 (`8.640` Ticks). Besonders deutlich ist der Kontrast an den Tagen 15 und 60: Betrifft der Zug eine Betrugssperre oder eine Katalogabfrage zum Handwerksangebot, antwortet `FastDecisionGate` in **`28,8 ms`** bzw. **`430,8 ms`** mit **`0` LLM-Tokens** (eine Beschleunigung um **`>1.200×`** gegenüber einem deliberativen Zug mit beiden lokalen LLMs), während das nächtliche *Dreaming*-Pruning das aktive Archiv von `Valia` nach drei vollen Monaten auf nur **`109` Erinnerungen** begrenzt.*

---

## 7. CPU-Leistungsprofiling (`cProfile`), lineare Skalierung und Analyse des Instrumentierungs-Overheads

Echtzeit-Skalierbarkeit auf Consumer-Hardware ohne dedizierte GPU ist eine Grundvoraussetzung für lebendige Welten [5, 6]. Um mit wissenschaftlicher Strenge zu prüfen, wo genau jede Millisekunde CPU-Zeit über alle **`205` NPCs** verbraucht wird, führen wir ein duales Protokoll über `480` Ticks (`5` vollständige simulierte Tage) mit `4` fokalen hydrierten Agenten (`Valia`, `Bruno`, `Tressa`, `Belisario`), territorialem Markt und aktiven Phasen 1–8 durch:

1. **Instrumentierte Messung mit `cProfile` + `tracemalloc`** zur Extraktion des vollständigen Aufrufbaums und des exakten CPU-Anteils je Funktion.
2. **Uninstrumentierte Wall-Clock-Messung ohne Profiler** (reines `time.perf_counter()`) über dieselben `480` Ticks sowie über einen Sweep hydrierter Agenten $N_{\text{hyd}} \in \{0, 4, 12, 24\}$, um den verbreiteten Fehlschluss zu vermeiden, instrumentierte Zeiten mit realen Produktionslatenzen zu verwechseln.

### 7.1 Top-12 CPU-Hotspots (`cProfile`) und Amdahlsches Gesetz

**Tabelle 9** fasst die `12` Funktionen des Projekts mit der höchsten kumulierten Rechenzeit über `480` Ticks zusammen (`15.287,2 ms` kumuliert in `step()` unter gleichzeitiger `cProfile + tracemalloc`-Instrumentierung):

| Rang | Modul und Funktion | Zeile | Aufrufe (`480` Ticks) | Eigenzeit (`self ms`) | Kumulierte Zeit (`cum ms`) | Anteil an `step()` (%) | Architektonische Einordnung |
| :-: | :--- | :-: | :---: | :---: | :---: | :---: | :--- |
| `1` | `core/autonomous_simulation.py` · `step()` | [`L242`](../../../core/autonomous_simulation.py#L242) | `480` | `39,1` | `15.287,2` | `100,0 %` | Zirkadiane Hauptschleife + Phasen 1–8 |
| `2` | `core/autonomous_simulation.py` · `_evaluate_and_move_npcs()` | [`L581`](../../../core/autonomous_simulation.py#L581) | `480` | `622,1` | `9.883,0` | **`64,6 %`** | Mobilitätskern und CogLOD-Bewertung |
| `3` | `core/autonomous_simulation.py` · `_determine_target_location()` | [`L143`](../../../core/autonomous_simulation.py#L143) | `59.700` | `913,9` | `8.294,2` | **`54,3 %`** | Dispatch mit verlustfreiem Memoization-Cache |
| `4` | `core/autonomy_engine.py` · `choose_action()` | [`L155`](../../../core/autonomy_engine.py#L155) | **`14.650`** | `4.652,2` | `6.784,6` | **`44,4 %`** | `UtilityGOAPPlanner` (`9` Ziele + Phobien) |
| `5` | `core/autonomous_simulation.py` · `_simulate_spontaneous_interactions()` | [`L700`](../../../core/autonomous_simulation.py#L700) | `480` | `87,6` | `2.365,7` | `15,5 %` | Raumbegegnungen + soziale Diffusion |
| `6` | `core/npc_dialogue_engine.py` · `conduct_dialogue()` | [`L105`](../../../core/npc_dialogue_engine.py#L105) | `708` | `295,3` | `2.125,2` | `13,9 %` | Fundierte Synthese von `NPC↔NPC`-Dialogen |
| `7` | `core/npc_dialogue_engine.py` · `_extract_speaker_grounding()` | [`L21`](../../../core/npc_dialogue_engine.py#L21) | `1.416` | `36,6` | `1.586,4` | `10,4 %` | Extraktion von Gedächtnisankern pro Zug |
| `8` | `memory/cognitive_cortex.py` · `retrieve_hybrid_detailed()` | [`L380`](../../../memory/cognitive_cortex.py#L380) | `101` | `611,5` | `1.531,1` | `10,0 %` | Hybride 5-Kanal-RRF-Suche |
| `9` | `core/autonomous_simulation.py` · `_process_homeostasis_and_rest()` | [`L829`](../../../core/autonomous_simulation.py#L829) | `480` | `474,7` | `1.195,9` | `7,8 %` | D2A-Triebe + zirkadiane Erholung |
| `10` | `core/chronos_weather.py` · `get_atmospheric_state()` | [`L319`](../../../core/chronos_weather.py#L319) | `960` | `119,5` | `781,6` | `5,1 %` | Mikroklima und Temperaturen in `20` Biomen |
| `11` | `core/autonomy_engine.py` · `compute_phobia_penalty()` | [`L118`](../../../core/autonomy_engine.py#L118) | `13.440` | `323,1` | `491,9` | `3,2 %` | Kontinuierliche Strafe der `7` Phobie-Archetypen |
| `12` | `memory/cognitive_cortex.py` · `record_memory()` | [`L111`](../../../memory/cognitive_cortex.py#L111) | `1.092` | `68,6` | `483,6` | `3,2 %` | Episodisches Einfügen mit `lazy_embed=True` |

*Tabelle 9. Top-12 CPU-Hotspots gemessen mit `cProfile` über `480` Ticks (`205` NPCs, `4` hydriert). Man beachte die direkte Bestätigung der Memoization: Von `59.700` Aufrufen von `_determine_target_location()` erreichten nur `14.650` (`24,5 %`) tatsächlich `choose_action()`, wodurch **`45.050` GOAP-Auswertungen (`75,5 %`)** verlustfrei eingespart wurden.*

### 7.2 Uninstrumentierte Regime ohne Profiler, lineares Skalierungsmodell und Instrumentierungs-Overhead

Nach dem Abschalten von `cProfile` und `tracemalloc` zeigen die reinen Wall-Clock-Messungen (**Tabelle 10** und **Abbildung 7**) die tatsächliche Betriebsgeschwindigkeit der Engine auf Consumer-CPU und quantifizieren den Verzerrungsfaktor $\eta_{\text{prof}}$ des Profilings exakt:

$$\eta_{\text{prof}} = \frac{T_{\text{instrumentiert}}}{T_{\text{uninstrumentiert}}} = \frac{31{,}89\text{ ms/Tick}}{3{,}39\text{ ms/Tick}} = \mathbf{9{,}41\times}$$

| Betriebsregime (`205` NPCs · lokale CPU) | Ticks | Ø Latenz (`ms/Tick`) | Durchsatz (`Ticks/s`) | Simulierte Tage pro Sekunde | Beobachtungen |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Reiner Hintergrund (`0` hydrierte Agenten)** | `480` | **`0,907 ms/Tick`** | **`1.102,5`** | `11,48` Tage/s | Nur `205`-Population + Klima + CogLOD |
| **Standard-Produktion (`4` hydriert + Phasen 1–8)** | `480` | **`3,390 ms/Tick`** | **`295,0`** | **`3,07` Tage/s** | **`1` volles Jahr (`35.040t`) in `118,8 s`** |
| **Flach Tier-1 ohne Cache (`4` hydr., `205` in T1)** | `48` | `6,239 ms/Tick` | `160,3` | `1,67` Tage/s | **`1,84×`** langsamer als CogLOD + Cache |
| **Skalierungs-Sweep (`0` / `4` / `12` / `24` hydriert)** | `96` je | `1,72` / `3,57` / `4,44` / `8,04` | `582` → `124` | `6,06` → `1,30` Tage/s | Sanftes lineares Wachstum (`~0,26 ms/Tick/NPC`) |
| **Instrumentiert (`cProfile` + `tracemalloc`)** | `480` | `31,890 ms/Tick` | `31,4` | `0,33` Tage/s | Instrumentierungs-Overhead **`9,41×`** |

*Tabelle 10. Uninstrumentierte reale Latenzen im Vergleich zu instrumentierten Messungen auf Consumer-CPU (`scratch/art06_empirical_data.json`). Eindeutige Bestätigung von Hypothese $H_5$.*

Passt man den Hydrierungs-Sweep $N_{\text{hyd}} \in \{0, 4, 12, 24\}$ nach der Methode der kleinsten Quadrate an, ergibt sich das prädiktive Latenzmodell pro Tick für `205` Einwohner:

$$\widehat{T}_{\text{tick}}(N_{\text{hyd}}) \approx \underbrace{1{,}76\text{ ms}}_{\text{Basis } 205\text{ NPCs + Welt}} + \underbrace{0{,}258\text{ ms} \cdot N_{\text{hyd}}}_{\text{Grenzkosten pro hydriertem Agenten}}, \qquad R^2 \approx 0{,}98$$

Gemäß dem **Amdahlschen Gesetz** [40] läuft die Simulation einer vollständigen Region selbst mit `24` gleichzeitig hydrierten Charakteren samt vollem 6-modalem Kortex (`8,04 ms/Tick`), nachdem `_evaluate_and_move_npcs()` durch `CogLOD` + Memoization (`75,5 %` Cache-Treffer in diesem Lauf; `78,4 %` im fokalen Sweep von Artikel 04) auf eine Grundlast von `~1,76 ms` gesenkt wurde, weiterhin **`>120×` schneller als Echtzeit** (`1` Tick = `15` simulierte Minuten = `900.000 ms`).

![Anatomie der CPU-Leistung (cProfile), uninstrumentierte Regime und lineare Skalierungskurve hydrierter Agenten](images/art06_fig07_perfilado_cpu_cprofile_y_escalado_hidratados.svg)

*Abbildung 7. (A) Top-10-Hotspot-Funktionen in `cProfile` (`480` Ticks, `205` NPCs). (B) Vergleich im logarithmischen Maßstab über die vier Latenzregime (`0,91 ms/t` reiner Hintergrund, `3,39 ms/t` volle Produktion, `6,24 ms/t` flach ohne Cache und `31,89 ms/t` instrumentiert). (C) Empirische lineare Skalierungskurve beim Hydrieren von `0 → 4 → 12 → 24` vollständigen Agenten (`0,26 ms/Tick` pro zusätzlichem Agenten).*

---

## 8. RAM-Speicherprofiling (`tracemalloc`), `MemoryProfiler`-Audit und Anti-Leak-Garantien

Die zweite Achse der Hypothese **$H_5$** erfordert den Nachweis, dass die Simulation von `205` NPCs weder Speicherlecks (*Memory Leaks*) noch quadratische Explosionen $O(N^2)$ über simulierte Tage und Wochen erleidet. Wir kombinieren zwei komplementäre Werkzeuge: den nativen Python-Heap-Allokations-Tracer (`tracemalloc`, abgetastet alle `48` Ticks = `0,5` Tage über `5` Tage) und das schichtweise Struktur-Audit [`PopulationMemoryAudit`](../../../core/memory_profiler.py#L454-L511) ([`MemoryProfiler.profile_agent()`](../../../core/memory_profiler.py#L127-L413)).

### 8.1 Python-Heap-Verlauf (`tracemalloc`) und Anti-Leak-Obergrenzen

Wie im linken Panel von **Abbildung 8** zu sehen ist, startet der Python-*Heap* bei `T-0` mit **`0,706 MB`** (Katalog aus `205` NPCs, `20` Biomen, `162` Räumen, `100` Parzellen, 3G-Genealogiegraph und `78` Startbindungen) und wächst moderat, während die `4` hydrierten Agenten Erinnerungen erfassen und das soziale Netz von `78 → 408` Bindungen expandiert:
- **Tag 1 (`T-96`):** `1,606 MB` aktuell / `1,660 MB` Peak (`175` Bindungen).
- **Tag 2 (`T-192`):** `2,027 MB` aktuell / `2,126 MB` Peak (`246` Bindungen).
- **Tag 3 (`T-288`):** `2,976 MB` aktuell / `3,076 MB` Peak (`314` Bindungen).
- **Tag 4 (`T-384`):** `3,498 MB` aktuell / `3,795 MB` Peak (`361` Bindungen).
- **Tag 5 (`T-480`):** **`3,717 MB` aktuell / `4,021 MB` Peak** (`408` Bindungen), mit drastischer Abflachung zwischen Tag 4,5 (`3,701 MB`) und Tag 5,0 (`3,717 MB` — lediglich **`+16 KB` netto** in einem halben Tag!).

Zu diesem Python-Fußabdruck von `~4 MB` kommt ausschließlich die gemeinsam genutzte *Singleton*-Engine für neuronale CPU-ONNX-Embeddings hinzu (quantisiertes `paraphrase-multilingual-MiniLM-L12-v2`: `224,16 MB` auf Platte, einmalig im nativen Speicher für alle `205` NPCs geladen). Die Abwesenheit unbegrenzten Wachstums über mehrjährige Horizonte wird durch **vier deterministische Obergrenzen im Code** abgesichert:
1. **Pruning oberflächlicher Bindungen:** `SocialBondsEngine.prune_stale_stranger_bonds(max_bonds=2500)` deckelt die 5D-Kanten, um das quadratische Limit von `20.910` Paaren zu verhindern.
2. **Obergrenze des inaktiven *Dreaming*-Archivs:** `SleepTimeDreamingEngine` bewahrt Erinnerungen mit hoher Wichtigkeit/Valenz und kürzt das inaktive Archiv auf `120` Einträge pro Agent (**Artikel 04**).
3. **Ringpuffer für Ereignisse und Verträge:** `autonomous_events_log` wird in der Persistenz auf die letzten `150` Ereignisse begrenzt, `MoralLedger` auf die letzten `60` Einträge und inaktive `mentorships` auf `200`.
4. **Verzögerte Einbettung (`lazy_embed=True`):** Routineepisoden erzeugen erst dann 384d-Vektoren, wenn sie abgefragt oder konsolidiert werden, sodass Zehntausende redundanter *float32*-Matrizen vermieden werden.

### 8.2 Aufschlüsselung nach kognitiven Schichten (`MemoryProfiler`)

**Tabelle 11** und das rechte Panel von **Abbildung 8** zeigen die reale Aufschlüsselung durch [`PopulationMemoryAudit.audit_population()`](../../../core/memory_profiler.py#L480-L484) für die vier fokalen Agenten nach `5` Tagen (`480` Ticks):

| Hydrierter Agent | Gesamtspeicher (`KB`) | Geschätzte Gesamt-Tokens | Episodisch (`Items` / `%` Bytes) | Bitemporal (`Fakten` / `KB`) | Entitätengraph (`Knoten+Kanten` / `KB`) | *Skills* (`n` / `KB`) | *Core Memory* (`4` Blöcke / `KB`) | Sättigungsdiagnose |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Belisario`** | `46,15 KB` | `4.628` | `90` / `84,5 %` | `8` / `1,83 KB` | `44` / `1,55 KB` | `3` / `1,51 KB` | `1,35 KB` | `MODERATE` (gesund) |
| **`Bruno`** | `39,78 KB` | `4.314` | `66` / `74,3 %` | `12` / `2,65 KB` | `66` / `2,58 KB` | `5` / `2,53 KB` | `1,64 KB` | `MODERATE` (gesund) |
| **`Valia`** | `28,71 KB` | `3.699` | `47` / `74,9 %` | `9` / `2,12 KB` | `40` / `1,25 KB` | `3` / `1,50 KB` | `1,70 KB` | `MODERATE` (gesund) |
| **`Tressa`** | `25,93 KB` | `3.196` | `42` / `75,3 %` | `8` / `1,88 KB` | `43` / `1,43 KB` | `2` / `0,97 KB` | `1,52 KB` | `MODERATE` (gesund) |
| **Mittelwert (`4` NPCs)** | **`35,14 KB`** | **`3.959`** | `61,3` / `77,3 %` | `9,3` / `2,12 KB` | `48,3` / `1,70 KB` | `3,3` / `1,63 KB` | `1,55 KB` | **`0` `CRITICAL`-Alarme** |

*Tabelle 11. Schichtweise Aufschlüsselung in Bytes und geschätzten Tokens durch [`core/memory_profiler.py`](../../../core/memory_profiler.py#L127-L484) nach `480` Ticks. Selbst bei `3.959` insgesamt im Kortex gespeicherten Tokens injiziert der RRF-Retriever nur ~`550` relevante Tokens pro Gesprächszug in den LLM-Prompt.*

![RAM-Speicherprofiling (tracemalloc) und Aufschlüsselung nach kognitiven Schichten (MemoryProfiler)](images/art06_fig08_perfilado_ram_tracemalloc_y_memory_profiler.svg)

*Abbildung 8. (A) Entwicklung des mittels `tracemalloc` gemessenen Python-*Heaps* (`0,71 → 3,72 MB` aktuell, Peak `4,02 MB`) zusammen mit der Ausdehnung der 5D-Bindungen (`78 → 408`) und Übersicht der Anti-Leak-Obergrenzen. (B) Gestapelte Balken nach kognitiver Schicht laut `MemoryProfiler` für die vier hydrierten Agenten an Tag 5 (`74 %–85 %` episodisch, der Rest kompakt verteilt auf bitemporal, Graph, *Skills*, *Core Memory* und HTN).*

---

## 9. Atomare `SQLite (WAL)`-Persistenz, `JSON`-Export und Crash-Recovery (`1d` $\rightarrow$ `30d`)

Ein Labor für persistente lebendige Welten erfordert, dass sämtliche kognitiven, sozialen, ökonomischen und legislativen Zustände Server-Neustarts oder Rechnermigrationen ohne partielle Korruption unversehrt überstehen [16, 41]. [`SQLiteStateStore`](../../../memory/persistence.py#L34-L732) implementiert einen transaktionalen Speicher in einer einzigen lokalen Datei (`data/aethelgard.db`), konfiguriert mit **`PRAGMA journal_mode=WAL`** (*Write-Ahead Logging* [41]) und **`PRAGMA foreign_keys=ON`** ([`memory/persistence.py#L45-L57`](../../../memory/persistence.py#L45-L57)).

Der WAL-Modus liefert drei entscheidende Vorteile in einem nebenläufigen Webserver (`ThreadingHTTPServer`): (a) parallele Leseanfragen des Web-Observatoriums werden während eines transaktionalen Speichervorgangs niemals blockiert; (b) sequenzielles Schreiben in das `-wal`-Journal reduziert wahlfreie Festplatten-Synchronisationen (`fsync`) drastisch und hält Speicherlatenzen im Bereich weniger Dutzend Millisekunden; und (c) der Block `try / commit / except rollback` garantiert Alles-oder-Nichts-Atomizität gegenüber Stromausfällen oder Ausnahmen.

### 9.1 Physisches relationales Schema aus `8` Tabellen

**Diagramm 4** zeigt das exakte physische Schema aus [`SQLiteStateStore._init_schema()`](../../../memory/persistence.py#L59-L162) mit referenzieller Kaskadierung (`ON DELETE CASCADE`) von `agents` auf die sechs kognitiven Gedächtnistabellen sowie den Schlüssel–JSON-Speicher `world_state` (`14` institutionelle Schlüssel der Phasen 1–8):

```mermaid
erDiagram
    WORLD_STATE {
        text key PK
        text value_json
        real updated_at
    }
    AGENTS ||--o{ CORE_MEMORY_BLOCKS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ CORTEX_MEMORIES : "ON_DELETE_CASCADE"
    AGENTS ||--o{ BITEMPORAL_FACTS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ ENTITY_RELATIONS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ PROCEDURAL_SKILLS : "ON_DELETE_CASCADE"
    AGENTS ||--o{ ARCHIVAL_DOCUMENTS : "ON_DELETE_CASCADE"

    AGENTS {
        text name PK
        text role
        text current_goal
        int autonomy_unlocked
        int internal_tick
        text pad_json
        text drives_json
        real silver_coins
        text beliefs_json
    }
    CORE_MEMORY_BLOCKS {
        text agent_name PK
        text label PK
        text value
        int char_limit
        int read_only
    }
    CORTEX_MEMORIES {
        text id PK
        text agent_name FK
        text modality
        text content
        int tick
        real importance
        int is_active
        text embedding_json
    }
    BITEMPORAL_FACTS {
        text id PK
        text agent_name FK
        text subject
        text predicate
        text object_value
        int event_tick
        int valid_until_tick
        int is_current
    }
    ENTITY_RELATIONS {
        text agent_name PK
        text source_entity PK
        text target_entity PK
        text relation_type PK
        real weight
        real sentiment
    }
    PROCEDURAL_SKILLS {
        text agent_name PK
        text skill_id PK
        text skill_json
    }
    ARCHIVAL_DOCUMENTS {
        text agent_name PK
        text doc_id PK
        text doc_json
    }
```

*Diagramm 4. Physisches Schema (`erDiagram`) der `8` relationalen Tabellen in [`memory/persistence.py#L59-L162`](../../../memory/persistence.py#L59-L162). Die Spalte `agents.pad_json` serialisiert den PAD-Affekt [35], `agents.beliefs_json` persistiert ToM-Mentalmodelle 1. und 2. Ordnung [37], und `procedural_skills` speichert die ausführbaren *Voyager*-Fertigkeiten [2].*

### 9.2 Längsschnitt-Benchmark `SQLite WAL` und `JSON`-Export (`1`, `7`, `14` und `30` Tage)

Zur Überprüfung der Hypothese **$H_6$** simulieren wir eine Welt mit **`205` NPCs und `6` vollständig hydrierten Agenten** (`Valia`, `Bruno`, `Tressa`, `Belisario`, `Elena`, `Julian`) über **`30` simulierte Tage (`2.880` Ticks)** und messen an den Meilensteinen `D1`, `D7`, `D14` und `D30` die drei kritischen Operationen — [`save_world()`](../../../memory/persistence.py#L164-L390), [`load_world()`](../../../memory/persistence.py#L392-L669) in einen frisch instanziierten `WorldServer` sowie [`export_json()`](../../../memory/persistence.py#L671-L732) — zusammen mit exakter Dateigröße und Zeilenanzahl pro Tabelle (**Tabelle 12** und **Abbildung 9**):

| Horizont (`Ticks`) | `save_world` WAL (`ms`) | `load_world` Neuladen (`ms`) | `export_json` (`ms`) | Größe `.db` (`KB`) | Größe `.json` (`KB`) | `cortex_memories` | `bitemporal_facts` | `entity_relations` | `procedural_skills` | 5D-Bindungen | *Round-Trip*-Integrität |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Tag 1** (`96t`) | **`44,29`** | **`30,78`** | `41,34` | `696,0` | `756,8` | `324` | `36` | `10` | `6` | `184` | **`100 %` OK ✓** |
| **Tag 7** (`672t`) | **`48,33`** | **`31,59`** | `75,94` | `1.152,0` | `1.577,8` | `1.001` | `64` | `28` | `15` | `482` | **`100 %` OK ✓** |
| **Tag 14** (`1.344t`) | `121,03` | `128,24` | `173,02` | `1.444,0` | `1.948,4` | `1.117` | `93` | `36` | `19` | `686` | **`100 %` OK ✓** |
| **Tag 30** (`2.880t`) | **`104,93`** | **`164,30`** | `131,13` | **`1.680,0` (`1,64 MB`)** | `2.213,2` | **`1.220`** | `119` | `40` | `21` | `1.007` | **`100 %` OK ✓** |

*Tabelle 12. Live-Benchmark für atomare `SQLite (WAL)`-Persistenz und wissenschaftlichen `JSON`-Export bei `205` NPCs und `6` hydrierten Agenten (`scratch/art06_empirical_data.json`). Darüber hinaus hält `world_state` konstant `14` institutionelle Schlüssel, `core_memory_blocks` `24` Blöcke (`4 × 6` Agenten) und `archival_documents` wächst von `9 → 13` Traktaten.*

![Benchmark der atomaren SQLite-(WAL)-Persistenz und des JSON-Exports über Horizonte von 1 bis 30 Tagen](images/art06_fig09_persistencia_sqlite_wal_y_export_json_30dias.svg)

*Abbildung 9. (A) Latenzen von `save_world` (`44–121 ms`), `load_world` (`31–164 ms`) und `export_json` (`41–173 ms`) zwischen Tag 1 und Tag 30. (B) Sublineares Wachstum der `.db`-Datei (`696 → 1.680 KB`) und des `.json`-Exports (`757 → 2.213 KB`). (C) Exakte Zeilenzahlen je `SQLite`-Tabelle: Zwischen Tag 7 und Tag 30 (`+23` Tage) wächst `cortex_memories` dank nächtlicher *Dreaming*-Konsolidierung [9] lediglich um `+219` Zeilen (`+21,9 %`) und bestätigt $H_6$.*

Die Verlangsamung des Datenbankwachstums ist aufschlussreich: Während der ersten `7` Tage wächst die Datenbank mit `+65,1 KB/Tag`, während die Anfangserinnerungen entstehen; zwischen Tag 7 und Tag 30, sobald `SleepTimeDreamingEngine` das stationäre Regime erreicht (Deduplizierung und Ebbinghaus-Pruning), sinkt die Wachstumsrate auf **`+22,9 KB/Tag`** (**`2,84×` geringer**), sodass ein vollständiger Monat Multi-Agenten-Simulation in **`1,64 MB`** mit atomarem Speichern in knapp **`0,10 s`** persistiert wird.

Das in `SQLiteStateStore` ausgeführte Transaktions-, Fehlerisolations- und *Round-Trip*-Verifikationsprotokoll ist in **Diagramm 7** zusammengefasst (einschließlich des projizierten Plattenvolumenmodells $\widehat{V}_{\text{DB}}(D)$):

$$\widehat{V}_{\text{DB}}(D) \approx \begin{cases} 631 + 65{,}1 \cdot D\text{ KB} & \text{falls } 1 \le D \le 7 \;\;(\text{Anfangsfüllphase}) \\ 1.152 + 22{,}9 \cdot (D - 7)\text{ KB} & \text{falls } D > 7 \;\;(\text{stationäres Dreaming-Regime}) \end{cases}$$

```mermaid
sequenceDiagram
    participant WS as "WorldServer (RAM · 205 NPCs)"
    participant ST as "SQLiteStateStore (WAL)"
    participant DB as "data/aethelgard.db + -wal"
    participant WS2 as "Neuer WorldServer (Neuladen)"

    WS->>ST: save_world(world_server, city_market)
    ST->>DB: BEGIN IMMEDIATE (PRAGMA journal_mode=WAL · foreign_keys=ON)
    ST->>DB: INSERT OR REPLACE world_state (14 Blobs Phasen 1–8)
    ST->>DB: DELETE FROM agents (CASCADE) + INSERT agents + 6 Kortex-Tabellen
    alt Ohne I/O-Fehler
        ST->>DB: Atomares COMMIT (44–121 ms · 0 Lesesperren)
    else Ausnahme oder Absturz
        ST->>DB: Vollständiges ROLLBACK (vorheriger Zustand intakt)
    end
    Note over WS2,DB: Kaltstart des Servers (Crash-Recovery-Test)
    WS2->>ST: load_world(ws_reload, city_market)
    ST->>DB: SELECT world_state + 7 Agenten-Tabellen (31–164 ms)
    ST-->>WS2: Stellt Tick, 205 NPCs, as_of-Gesetze, Bindungen, Geheimnisse & ToM wieder her (100 % OK)
```

*Diagramm 7. Protokoll für transaktionale Persistenz und Wiederherstellung nach Kaltstart (`sequenceDiagram`), implementiert in [`memory/persistence.py`](../../../memory/persistence.py#L45-L669).*

---

## 10. Software-Engineering, *Lock-Free* HTTP-Nebenläufigkeit, Web-Observatorium und `pytest`-Suite (`67` Tests)

Eine Forschungsarchitektur ist nur dann produktionstauglich und durch Dritte auditierbar, wenn ihr Quellcode frei von fragilen Monolithen, Nebenläufigkeits-Engpässen und verschluckten Ausnahmen ist [43]. In diesem Abschnitt auditieren wir automatisiert die Kerncodebasis (`96` `.py`-Dateien, `29.665` Zeilen Python-Code, `7` modulare Web-Assets) sowie den aktualisierten Satz aus **`67` automatisierten Tests** in `14` Modulen.

### 10.1 *Lock-Free* HTTP-Nebenläufigkeit (`72` REST-Routen) und modulares Web-Observatorium

[`server.py`](../../../server.py) (`258` Zeilen) liefert gleichzeitig das statische Web-Observatorium (`web/`) aus und verteilt die **`72` REST-Routen** aus [`core/api_routes.py`](../../../core/api_routes.py) (`713` Zeilen) in $O(1)$. Sein Nebenläufigkeitsdesign trennt die Routen strikt in vier Dispatch-Tabellen, je nachdem, ob sie exklusiven Zugriff auf `world_server.state_lock` benötigen oder **außerhalb des globalen Locks (*lock-free*)** laufen, damit eine langsame lokale LLM-Generierung (`10–30 s`) weder die Lesezugriffe des 2D-Kartografie-Atlas noch des *Brain Inspector* einfriert:

- **`GET_LOCKED_ROUTES` (`30` Routen, [`core/api_routes.py#L286`](../../../core/api_routes.py#L286)):** verzögerungsfreie Lesezugriffe (`<2 ms`) auf Weltzustand, Raumkarte, Klimatransit, Agentengehirne, `MemoryProfiler`, Evolution, Markt, Reputation, Fraktionen, Genealogie, Bindungen, Gesundheit und Justiz.
- **`GET_UNLOCKED_ROUTES` (`6` *lock-free*-Routen, [`core/api_routes.py#L75`](../../../core/api_routes.py#L75)):** `/api/llm/status`, `/api/llm/models`, `/api/llm/router`, `/api/benchmarks/run`, `/api/benchmarks/ablation` und `/api/benchmarks/compare_baseline`.
- **`POST_LOCKED_ROUTES` (`29` Routen, [`core/api_routes.py#L398`](../../../core/api_routes.py#L398)):** atomare Mutationen für Simulation, Handel, Versammlungen, Verwandtschaft, Geheimnisse, Gesundheit/Justiz und Persistenz (geschützt gegen *Path Traversal* und beliebige Dateiendungen durch [`_resolve_safe_persistence_path()`](../../../server.py#L53-L87), das sämtliche HTTP-Lese-/Schreibzugriffe auf das Innere von `data/` beschränkt).
- **`POST_UNLOCKED_ROUTES` (`7` *lock-free*-Routen, [`core/api_routes.py#L383`](../../../core/api_routes.py#L383)):** `/api/chat/say`, `/api/chat/whisper`, `/api/llm/config`, `/api/llm/router`, `/api/llm/select`, `/api/llm/benchmark` und `/api/llm/query`.

**Diagramm 5** illustriert den Fluss nebenläufiger Anfragen zwischen dem modularen Web-Observatorium (`0` Inline-CSS/JS), `ThreadingHTTPServer`, der Routen-Trennwand sowie den Simulations- und LLM-Engines:

```mermaid
flowchart LR
    subgraph WEB ["Modulares Web-Observatorium (0 Inline-CSS/JS)"]
        HTML["web/index.html (1.793 Z)"]
        CSS["web/styles.css (786 Z)"]
        CART["cartography_engine.js (2.405 Z)<br/>2D-Atlas · 20 Biome · 30 Pässe"]
        APP["app.js (1.871 Z)<br/>Chat · Räume · Handel"]
        BRAIN["brain_modal.js (1.293 Z)<br/>Canvas-Graphen · Core · as_of"]
        LAB["lab_ui.js (1.099 Z)<br/>Labor Phasen 2–8 · Benchmarks"]
    end

    subgraph HTTP ["server.py (258 Z) · ThreadingHTTPServer"]
        DISP["O(1)-Dispatch · core/api_routes.py<br/>72 REST-Endpunkte"]
        LOCK["59 Routen mit state_lock<br/>30 GET + 29 POST (<2 ms)"]
        FREE["13 Lock-Free-Routen<br/>6 GET + 7 POST (LLM / Bench)"]
        SAFE["_resolve_safe_persistence_path()<br/>Anti-Path-Traversal -> nur data/"]
    end

    subgraph CORE ["Kognitives Backend & Persistenz"]
        WS["WorldServer (538 Z) + 205 NPCs"]
        LLM["Dual-LLM-Router<br/>Gemma 4 E2B + LFM3 1.7B"]
        DB["SQLiteStateStore (WAL)<br/>data/aethelgard.db"]
    end

    WEB --> DISP
    DISP --> LOCK
    DISP --> FREE
    LOCK --> WS
    LOCK --> SAFE
    SAFE --> DB
    FREE --> LLM
    LLM -. "kurzer Lock nur beim Schreiben des Zugs" .-> WS
```

*Diagramm 5. Nebenläufigkeitsarchitektur (`flowchart LR`) des HTTP/REST-Servers (`72` Routen) und des modularen Web-Observatoriums (`7` eigenständige Assets, `0` Inline-CSS/JS). Die `13` *lock-free*-Routen entkoppeln Netzwerk-I/O zum lokalen LLM vom gemeinsam genutzten Simulationszustand.*

### 10.2 Automatisierte `pytest`-Suite (`14` Module · `67` Tests) und Anti-Monolith-Refactoring

Die Regressionsabdeckung umfasst `14` spezialisierte Testdateien in [`tests/`](../../../tests/) (**Tabelle 13** und **Abbildung 10A**, deren historische Kernmessung die `13` Basismodule / `64` Tests erfasste, bevor die `3` *Cognitive-Seeding*-Tests für El Salón de las Rosas ergänzt wurden):

| Testdatei (`tests/`) | Tests | Zeit (`s`) | Verifizierter Bereich |
| :--- | :---: | :---: | :--- |
| [`test_phase1_core.py`](../../../tests/test_phase1_core.py) | `8` | `0,83` | Katalog `205` NPCs, `20` Biome, `30` Pässe, `162` Räume, Legacy-Hygiene |
| [`test_phase2_research.py`](../../../tests/test_phase2_research.py) | `7` | `86,41` | Bitemporal `as_of`, 5-Kanal-RRF, `ToM`, `FastDecisionGate`, *Dreaming*, `CogLOD` |
| [`test_phase3_living_world.py`](../../../tests/test_phase3_living_world.py) | `4` | `22,60` | 2-Wochen-Dankbarkeit, Betrug/Zunftgerücht, Traktat $\rightarrow$ Markt, *Seeding* |
| [`test_phase4_real_autonomy.py`](../../../tests/test_phase4_real_autonomy.py) | `6` | `19,79` | D2A-Homöostase, Phobien, Selbststudium, *ExpeL*, `NPC↔NPC`-Dialoge, ONNX 384d, *LongMemEval* |
| [`test_phase5_longitudinal.py`](../../../tests/test_phase5_longitudinal.py) | `5` | `3,67` | `10`-Tage-Stabilität, Anti-Loop-HTN, Handwerksmarkt, keine Speicherlecks |
| [`test_phase6_politics_economy.py`](../../../tests/test_phase6_politics_economy.py) | `4` | `16,13` | Klima $\rightarrow$ Markt, Handel/Kredite, 4 Fraktionen, `as_of`-Versammlungen, Boykott |
| [`test_phase7_social_family.py`](../../../tests/test_phase7_social_family.py) | `4` | `0,62` | 3G-Genealogie, Anti-Konsanguinität, Geburten, Mentoring, ToM-Geheimnisse 2. Ordnung, Nepotismus |
| [`test_phase8_health_justice_and_eval.py`](../../../tests/test_phase8_health_justice_and_eval.py) | `3` | `46,24` | Gesundheit (`6` Heilerinnen), Justiz (`18` Wachen), Vergleich v40 vs. `4K` |
| [`test_dual_llm_router.py`](../../../tests/test_dual_llm_router.py) | `6` | `1,85` | Anti-*Thrashing*, OpenAI-Mock-Server, Sekundär-*Bypass*, `reasoning_effort`, FACS |
| [`test_persistence_and_cli.py`](../../../tests/test_persistence_and_cli.py) | `3` | `1,16` | `SQLite-WAL`-Speichern/Neuladen, JSON-Export, CLI-Befehle (`main.py`) |
| [`test_block1_perf_security.py`](../../../tests/test_block1_perf_security.py) | `6` | `4,40` | *Path-Traversal*-Schutz, *lock-free*-I/O, Memoization-Cache, Collection-Limits |
| [`test_block2_modularization.py`](../../../tests/test_block2_modularization.py) | `4` | `0,80` | Null Inline-CSS/JS, `100 %` statische `onclick`-Auflösung, modulare Web-Integrität |
| [`test_block3_backend_architecture.py`](../../../tests/test_block3_backend_architecture.py) | `4` | `0,06` | `0` stille `except: pass`-Blöcke, Tabelle aus `72` REST-Routen, entkoppelte Services |
| [`test_salon_de_las_rosas_seeding.py`](../../../tests/test_salon_de_las_rosas_seeding.py) | `3` | `2,82` | `5` *Cognitive-Seeding*-Presets für El Salón de las Rosas, `PAD`/bitemporal & `SQLite WAL` |
| **Gesamte `pytest`-Suite (aktuell)** | **`67`** | **`175,32 s`** *(live)* | **`67/67` PASS (`100 %`)** *(vorherige Kernmessung aus `13` Modulen: `64` Tests in `211,26 s`)* |

*Tabelle 13. Vollständige Aufschlüsselung der `14` Testmodule in [`tests/`](../../../tests/). In der jüngsten Live-Verifikation auf dem aktuellen sauberen Repository bestanden **`67/67` (`100 %`)** in `175,32 s` (die `13` Kernmodule in Abbildung 10A entsprechen dem vorangegangenen Profiling-Lauf mit `64` Tests in `211,26 s`, der anschließend um die `3` Tests der Fallstudie [El Salón de las Rosas](salon_de_las_rosas/README.md) erweitert wurde).*

Parallel dazu dokumentieren **Tabelle 14** und **Abbildung 10B–C** den quantitativen Rückbau der sechs ursprünglichen Monolithen sowie die mittels Abstract-Syntax-Tree-Analyse (`ast.parse`) über sämtliche **`96` Python-Dateien** verifizierten statischen Qualitätsmetriken:

| Refaktorisiertes Historisches Modul | LOC Vorher | LOC Nachher (Auditiert) | Reduktion (%) | Angewandte Dekompositionsstrategie |
| :--- | :---: | :---: | :---: | :--- |
| [`experiments/benchmarks/`](../../../experiments/benchmarks/__init__.py) | `1.756` | **`98`** (Fassade) | **`−94,4 %`** | Paket aus 3 *Mixins* (`memory`, `autonomy`, `society`) |
| [`core/world_catalog.py`](../../../core/world_catalog.py) | `5.302` | **`434`** | **`−91,8 %`** | Datenextraktion nach `data/world_catalog_npcs.json` |
| [`main.py`](../../../main.py) | `942` | **`146`** | **`−84,5 %`** | `O(1)`-Dispatch in `core/cli_commands.py` |
| [`web/index.html`](../../../web/index.html) | `7.323` | **`1.793`** | **`−75,5 %`** | Vollständige Trennung in `6` JS + `styles.css` (`0` *inline*) |
| [`core/world_server.py`](../../../core/world_server.py) | `1.810` | **`538`** | **`−70,3 %`** | Facade-Pattern + 3 Services (`chat`, `brain`, `economy_politics`) |
| [`server.py`](../../../server.py) | `833` | **`258`** | **`−69,0 %`** | Explizite Routentabellen für `72` Endpunkte in `core/api_routes.py` |
| **Globales AST-Audit (`96` `.py`-Dateien)** | — | **`29.665` LOC** | — | **`0` stille `except: pass`-Blöcke verifiziert** |

*Tabelle 14. Direkt am Repository gemessenes Audit für modulare Architektur und statische Codequalität (`scratch/art06_empirical_data.json`).*

![Pytest-Abdeckung (64 Tests in 13 Modulen), Monolith-Reduktion und Lock-Free HTTP-Nebenläufigkeit](images/art06_fig10_suite_pytest_64_y_refactorizacion_modular.svg)

*Abbildung 10. (A) Exakte Laufzeiten und Testanzahlen in den `13` `pytest`-Dateien. (B) Reduktion der Codezeilen zwischen `−69,0 %` und `−94,4 %` in den sechs historischen Monolithen. (C) Karten für statische Hygiene und Nebenläufigkeit: `72` REST-Routen (`13` *lock-free*), `0` `except: pass`-Blöcke über `96` Python-Dateien und `0` Inline-CSS/JS-Code.*

### 10.3 Inventar des interaktiven Web-Observatoriums und der CLI-Inspektionswerkzeuge

Die wissenschaftliche Beobachtbarkeit in Echtzeit hängt weder von externen Frameworks noch von fragilen Frontend-Build-Ketten ab: Sie wird direkt in reinem HTML5/CSS3/ES6 aus [`web/`](../../../web/) ausgeliefert und durch zwei auditierbare Terminal-Schnittstellen ([`main.py`](../../../main.py) und [`inspect_brain.py`](../../../inspect_brain.py)) ergänzt (**Tabelle 14b**):

| Asset / Einstiegspunkt | Größe (`LOC` / `KB`) | Wissenschaftliche und operative Verantwortung |
| :--- | :---: | :--- |
| [`web/index.html`](../../../web/index.html) | `1.793 Z` (`136,1 KB`) | Semantisches Grundgerüst des Observatoriums (`0` Inline-CSS/JS, `100 %` `onclick` in `test_block2` verifiziert) |
| [`web/styles.css`](../../../web/styles.css) | `786 Z` (`19,8 KB`) | Dunkles visuelles System einer Wissenschaftskonsole, Modale, Tabs und Responsivität |
| [`web/cartography_engine.js`](../../../web/cartography_engine.js) | `2.405 Z` (`95,7 KB`) | Panoramischer 2D-Fantasy-Atlas auf Canvas: `20` Biome, `30` Pässe mit Live-Wetterblockaden und `205` Markern |
| [`web/app.js`](../../../web/app.js) | `1.871 Z` (`100,6 KB`) | Orchestrator für Räume, Hauptchat, ToM-Flüstern, Territorialmarkt, Handel und schrittweise Simulation |
| [`web/brain_modal.js`](../../../web/brain_modal.js) | `1.293 Z` (`60,8 KB`) | Interaktiver *Brain Inspector*: epistemische/episodische Canvas-Graphen, *Core-Memory*-Editor, `as_of`-Abfragen, `MemoryProfiler` und *Cognitive Seeding* |
| [`web/lab_ui.js`](../../../web/lab_ui.js) | `1.099 Z` (`60,0 KB`) | Labor-Panel Phasen 2–8: Browser-Ausführung der `20` Benchmarks, Ablation, Versammlungen, Genealogie, Geheimnisse, Gesundheit/Justiz und `SQLite` |
| [`web/avatars_svg.js`](../../../web/avatars_svg.js) + [`web/offline_data.js`](../../../web/offline_data.js) | `493 Z` (`265,8 KB`) | Deterministischer prozeduraler SVG-Porträtgenerator nach Merkmalen/Beruf sowie statisches Katalog-Backup für Offline-Vorschau |
| [`main.py`](../../../main.py) + [`inspect_brain.py`](../../../inspect_brain.py) | `263 Z` (`9,2 KB`) | Interaktive REPL-Konsole (`CLI_COMMAND_HANDLERS`) und tabellarischer forensischer Kortex-Viewer ohne Browser |

*Tabelle 14b. Vollständiges Inventar der Web- und CLI-Observability-Schicht des Labors (`0` npm-/Bundler-Abhängigkeiten, sofortiger Start über `python server.py 8000`).*

---

## 11. Stand der Technik, Bedrohungen der Validität, Reproduzierbarkeitshandbuch und Roadmap (`v41–v45`)

### 11.1 Multidimensionale Positionierung gegenüber dem Stand der Technik

**Abbildung 11** synthetisiert die strukturelle Positionierung von Aethelgard v40 gegenüber acht wegweisenden Plattformen aus zwei Forschungsfeldern, die sich bislang weitgehend getrennt entwickelt haben: den **Gedächtnissystemen für Agenten** (*Letta/MemGPT* [8, 9], *Zep/Graphiti* [10], *Mem0* [11], *A-MEM* [12], *HippoRAG 2* [13], *SuperLocalMemory 4.0* [14], *Hindsight* [15], *MemoryLake* [16], *MemoryLayer* [17], *Supermemory* [18]) und den **Simulatoren lebendiger Welten und generativer Gesellschaften** (*Generative Agents* [1], *Concordia* [24], *Project Sid* [22], *AgentSociety* [23], *Humanoid Agents* [25], *D2A* [26], *Comme il Faut* / *Talk of the Town* [38], *CoALA* [7]).

![Multidimensionale Positionierung gegenüber dem Stand der Technik auf 8 Architekturachsen](images/art06_fig11_comparativa_multidimensional_estado_del_arte.svg)

*Abbildung 11. (A) 8-Achsen-Radarpolygon im Vergleich zwischen Aethelgard v40, *Project Sid/AgentSociety*, *Letta/Zep* und *Generative Agents*. (B) Detaillierte Vergleichsmatrix von `8` Referenzplattformen hinsichtlich Skalierung, Bitemporalität, `0`-Token-Auflösung, `D2A+HTN`-Autonomie, sozialer Institutionen und lokaler CPU-Ausführung.*

Der spezifische Mehrwert von Aethelgard v40 liegt darin, **beide Hemisphären in einer einzigen *Local-First*-Steuerungsebene zu vereinen**: Während reine Gedächtnismanager (*Letta*, *Zep*, *SuperLocalMemory*) im Retrieval brillieren, aber weder Klimatopologie noch Wirtschaft, Governance, Verwandtschaft oder Gesundheit/Justiz besitzen, und Cloud-Großsimulatoren (*Project Sid*, *AgentSociety*) soziale Phänomene nur um den Preis massiver Cloud-Token-Budgets sowie ohne bitemporale `as_of`-Abfragen oder Submillisekunden-*Gating* erreichen, integriert Aethelgard v40 **beide Hälften auf regulärer Consumer-CPU in `3,39 ms/Tick` und `4 MB` Python-Heap**.

### 11.2 Bedrohungen der Validität (*Threats to Validity*)

Entsprechend der Taxonomie nach Wohlin et al. [42] dokumentieren wir rigoros und transparent die **vier Familien von Bedrohungen der Validität**, die in dieser Evaluation vorliegen (**Tabelle 15**):

| Validitätstyp | Konkret identifizierte Bedrohung | Potenzielle Auswirkung | Gegenmaßnahme in v40 und künftige Arbeit |
| :--- | :--- | :--- | :--- |
| **Interne Validität** | Zeitliche Verzerrung durch Instrumentierung (`cProfile` + `tracemalloc` = `9,41×` *Overhead*) sowie thermische CPU-Schwankungen bei der LLM-Inferenz | Überschätzung realer Latenzen oder Verwechslung von OS-*Jitter* mit Regressionen | Strikte Trennung von uninstrumentierter vs. instrumentierter Zeitmessung; gepaarte Repliken Run 1 und Run 2 mit gemeinsamem Seed (`seed=42`) |
| **Konstruktvalidität** | Der Schätzer `len(text)/3.8` und die Schlüsselwortprüfung bei den `4` Live-Sonden sind Approximationen pragmatischer Qualität | Tiefere stilistische Nuancen oder langfristige dramatische Kohärenz könnten unvollständig erfasst werden | Ergänzt um reale `prompt_tokens` von `Gemma 4 E2B`, Jaccard-/TTR-/FACS-Diversität sowie *LongMemEval* `20Q` mit Enthaltung; in `v43` folgt blinde menschliche Evaluation |
| **Externe Validität** | Live-Experimente auf Spanisch und zwei lokale Modelle (`Gemma 4 E2B` + `LFM3 1.7B`) bei einem Katalog von `205` NPCs | Generalisierung auf weitere Sprachen (EN/FR/DE), Modelle (`Qwen 2.5/3`, `Llama 3.2`) und Populationen `>1.000` [21] noch offen | Mehrsprachige ONNX-384d-Embeddings unterstützen bereits 50+ Sprachen; in `v43–v45` (`R7`, `R8`, `R9`) werden mehrsprachiger Pool und Föderation ausgebaut |
| **Statistische Validität** | Der Live-Kopf-an-Kopf-Test umfasst $n = 4$ Sonden pro Lauf (begrenzt durch `46 s` CPU-Zeit bei `4K`), und *LongMemEval* umfasst $n = 20$ Items | Breite Konfidenzintervalle bei kleinen Stichproben pro Unterkategorie | Konsequenter Einsatz von **95-%-Wilson-Score-Intervallen** [39], Multi-Horizont-Aggregation (`60/60`, KI `[94,0–100 %]`) und `5`-Seed-Ablation ($\pm 1\sigma$) |

*Tabelle 15. Formales Audit der Bedrohungen der Validität (intern, Konstrukt, extern und statistisch) gemäß Wohlin et al. [42].*

### 11.3 Exaktes Reproduzierbarkeitshandbuch (Schritt für Schritt)

Gemäß den Prinzipien reproduzierbarer Computerwissenschaft [43, 44] kann jede Forscherin und jeder Forscher **100 % der Ergebnisse, Tabellen und Berichte der Artikel 01–06** auf einem lokalen Rechner ohne API-Schlüssel oder externe Dienste mit den folgenden exakten Befehlen ab dem Wurzelverzeichnis des Repositorys replizieren:

```bash
# 1. Einrichtung der reproduzierbaren Umgebung (Python 3.10+ / 3.14 empfohlen)
pip install -r requirements.txt

# 2. Stufe 1 — Vollständige Regressions- und Engineering-Suite (67 Tests in 14 Modulen)
python -m pytest -v

# 3. Stufe 2 — Master-Batterie der 20 wissenschaftlichen Benchmarks (Phasen 1–8, ~26 s)
python -m experiments.benchmarks

# 4. Stufe 3 — Standardevaluation LongMemEval/LoCoMo (20Q) und Multi-Seed-Ablation
python -m experiments.ablation_and_external_eval

# 5. Stufe 4 — Vergleichende 91-Tage-Längsschnittevaluation (erzeugt data/comparative_eval_report.json)
python -m experiments.comparative_llm_eval

# 6. Stufe 5 — Gepaarte 90-Tage-Simulation (erfordert LM Studio unter http://localhost:1234/v1 für den LLM-Zweig)
python -m experiments.seasonal_llm_vs_heuristic_eval

# 7. Mikro-soziologische 90-Tage-Fallstudie — El Salón de las Rosas (5 gesäte Bewohnerinnen)
python -m experiments.salon_de_las_rosas_90d_eval

# 8. Start des interaktiven Web-Observatoriums (2D-Atlas, Brain Inspector, Labor Phasen 2–8)
python server.py 8000
# Öffnen unter http://localhost:8000  |  Interaktiver Konsolenmodus: python main.py
```

### 11.4 Wissenschaftliche Roadmap (`v41` $\rightarrow$ `v45`): Zehn priorisierte offene Linien

Jede der offen benannten Grenzen aus den Artikeln 01 bis 06 übersetzt sich in eine konkrete Engineering- und Forschungslinie, priorisiert in der Matrix **Wissenschaftlicher Impact vs. Rechenaufwand** (**Abbildung 12**) und organisiert im kontinuierlichen Evolutionszyklus von **Diagramm 6**:

1. **`R1` (`v41`, hoher Impact / geringer Aufwand):** Vereinheitlichung von `SocialKnowledgeDiffusionEngine` und `RumorEpidemicEngine` zu einem einzigen epidemischen Graphen mit Herkunftssignatur (`0,40`), PAD-Mutation und Skepsisfilter.
2. **`R2` (`v41`):** Ausweitung der Vererbung in `KinshipEngine` auf Eigentum an Werkstätten/Läden, Inventare sowie Heimfall (*bona vacantia*) an die Gemeindekasse bei fehlenden Erben.
3. **`R3` (`v41`):** Einführung eines **Zweikammer-Regionalsenats** / zunftgewichteter Quoren (zur Abmilderung der `72,2-%`-Handwerker-Supermehrheit, inspiriert von Ostroms polyzentrischen Institutionen [36]).
4. **`R4` (`v42`):** Ergänzung eines leichtgewichtigen lokalen ONNX-*Cross-Encoders* auf dem Top-10-RRF-Ergebnis, um das letzte verfehlte *LongMemEval*-Item (`19/20 → 20/20`) bei höchstens `+15 ms` Zusatzlatenz zu schließen.
5. **`R5` (`v42`):** Leichtgewichtige epidemiologische Ausbreitung (`SIR`) auf NPCs in den `CogLOD`-Tiers 2 und 3 zur Simulation vollständiger saisonaler Krankheitswellen in der Region.
6. **`R6` (`v43`):** Optionale rhetorische Überzeugungs- und Änderungsantragsrunde per LLM in Tier 1 vor Ausführung der auditierbaren Abstimmungsfunktion.
7. **`R7` (`v43`):** Mehrsprachige Evaluationsbatterie (`ES/EN/FR/DE`) auf demselben ONNX-384d-Kern.
8. **`R8` (`v44`):** Heterogenes Multi-Modell-Routing (`3+` Profile `Qwen`/`Gemma`/`LFM3`) mit 4-Bit-quantisierter spekulativer Dekodierung.
9. **`R9` (`v45`):** Verteilte Föderation von `5` vernetzten Regionen jenseits der Schwelle von **`1.000+` persistenten NPCs** [21] mit Migrationen und überregionalem Handel.
10. **`R10` (`v42`):** Standardisierter *OpenTelemetry*- / *Prometheus*-Export für Latenz- und Speichermonitoring in Grafana.

![Wissenschaftliche Roadmap v41–v45: Matrix Wissenschaftlicher Impact vs. Engineering-Komplexität und Versionszeitplan](images/art06_fig12_hoja_de_ruta_cientifica_v41_v45.svg)

*Abbildung 12. (Links) Priorisierungsmatrix der `10` Initiativen `R1`–`R10` nach wissenschaftlichem Impact und Engineering-Komplexität. (Rechts) Bündelung in Release-Meilensteine von `v41` bis zur Multi-Regionen-Föderation `v45`.*

```mermaid
stateDiagram-v2
    [*] --> v40_Basis : "Reihe 01–06 veröffentlicht · 20/20 Bench · 91T (98,9 %)"
    v40_Basis --> v41_Institutionell : "R1 Vereinte Diffusion + R2 Immobilien + R3 Senat"
    v41_Institutionell --> v42_Praezision : "R4 Cross-Encoder (20/20) + R5 SIR CogLOD + R10 OTel"
    v42_Praezision --> v43_Deliberation : "R6 LLM-Debatte Tier 1 + R7 Eval ES/EN/FR/DE"
    v43_Deliberation --> v44_MultiLLM : "R8 Heterogener Pool 3+ Modelle (Qwen/Gemma/LFM3)"
    v44_MultiLLM --> v45_Foederation : "R9 5 Föderierte Regionen (1.000+ NPCs)"
    v45_Foederation --> [*] : "Gewahrte Invariante: 0 Tok/Tick Hintergrund + SQLite as_of"
```

*Diagramm 6. Evolutionszyklus (`stateDiagram-v2`) der wissenschaftlichen Roadmap `v40 → v45`, bei dem in jeder Iteration die drei Gründungsinvarianten des Labors gewahrt bleiben.*

---

## 12. Abschließende Synthese der Reihe (Artikel 01–06) und Schlussfolgerungen

Mit diesem sechsten Artikel schließt die erste vollständige Reihe der wissenschaftlichen Dokumentation von **NPC Cognitive Lab (Aethelgard v40)**. In ihrer Gesamtheit belegen die sechs Arbeiten — mehr als **`57.000` Fachwörter**, **`51` redaktionelle Illustrationen und SVG-Vektorgrafiken**, **`23` Mermaid-Diagramme** sowie **`205` nachverfolgte Literaturverweise** — eine geschlossene Kernthese:

> **Der Weg zu wahrhaft lebendigen, persistenten und auf lokaler Hardware skalierbaren virtuellen Welten besteht nicht darin, das Kontextfenster des LLM endlos zu vergrößern, sondern darin, strukturelle Kognition vom generativen Modell zu entkoppeln.**

Indem jede Verantwortung dem jeweils geeigneten Rechensubstrat zugewiesen wird — im Einklang mit der *CoALA*-Taxonomie [7], Kahnemans Dual-Prozess-Architektur System 1 / System 2 [33] und dem *Hindsight*-Prinzip [15] — vereint das System sechs kohärente Schichten:
1. **Entkoppelte Architektur und regionale Topologie ([Artikel 01](01_introduccion_arquitectura_cognitiva_desacoplada.md)):** `205` NPCs, `20` Biome, `30` Pässe, `162` Räume und `100` Parzellen persistent auf Festplatte gespeichert.
2. **6-modales bitemporales Gedächtnis ([Artikel 02](02_cortex_6modal_bitemporal_core_memory_rrf.md)):** `BiTemporalMemoryStore` (`as_of`), selbsteditierendes `CoreMemory` und hybride `5`-Kanal-RRF-Suche (`ONNX 384d` + `BM25` + *Spreading Activation* + `PAD` + `A-MEM`), nachgewiesen in der Ablation (`0,9014` vs. `0,1643` lexikalisch) und in *LongMemEval* (`19/20`).
3. **Submillisekunden-Urteil und Dual-Routing ([Artikel 03](03_fast_decision_gating_sistema12_enrutador_dual_llm.md)):** `FastDecisionGate` in `<0,05 ms` bei `0` Tokens + lokaler Dual-Router (`Gemma 4 E2B` + `LFM3 1.7B`) mit `0` *Fallbacks* und `+55,8 %` Beschleunigung in Run 2.
4. **Intrinsische Autonomie und Skalierbarkeit ([Artikel 04](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md)):** `9` `D2A`-Triebe [25, 26], `Utility GOAP` + `7` Phobie-Archetypen, `HTN` + *Voyager* [2], *ExpeL/Reflexion* [27, 28], nächtliche *Dreaming*-Konsolidierung [9, 34] sowie `CogLOD` + Memoization (`3,39 ms/Tick` im Produktionsbetrieb).
5. **Emergente institutionelle Gesellschaft ([Artikel 05](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md)):** Klima-$\rightarrow$-Pass-$\rightarrow$-Markt-Ökonomie, Governance aus `4` Fraktionen [36], `5`-stufige Reputation, 3G-Genealogie mit Anti-Konsanguinität [38], 5D-Bindungsnetz, Geheimnisse mit Theory of Mind 2. Ordnung (*Sally–Anne* [37]), solidarische Gesundheitspflege und regionale Justiz.
6. **Umfassende empirische Validierung und Reproduzierbarkeit (dieser Artikel 06):** **`12/12` (`100 %`) über `91` Tage** bei **`98,9 %` Token-Ersparnis** (`89,1×` Kompression), **`20/20` Benchmarks PASS**, **`4/4` vs. `0/4`** live mit `Gemma 4 E2B` an Tag 90, **`4,02 MB`** Peak-Heap `tracemalloc`, **`1,64 MB`** in `SQLite WAL` nach `30` Tagen bei `100 %` Integrität, **`72` REST-Routen** (`13` *lock-free*) und **`0` `except: pass`-Blöcke**.

Alle sechs falsifizierbaren Hypothesen ($H_1$–$H_6$) wurden quantitativ bestätigt — ohne Cloud-Infrastruktur und ohne intransparente Bewertungsverfahren. Aethelgard v40 ist damit als offene, verifizierbare und erweiterbare Plattform für die nächste Generation der Forschung zu autonomen Agenten und persistenten synthetischen Gesellschaften etabliert.

---

## 13. Literaturverzeichnis

[1] Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023. arXiv:2304.03442. https://arxiv.org/abs/2304.03442

[2] Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291. https://arxiv.org/abs/2305.16291

[3] Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). *Large Language Models and Games: A Survey and Roadmap*. IEEE Transactions on Games. arXiv:2402.18659. https://arxiv.org/abs/2402.18659

[4] Mian, M., et al. (2026). *LLM-Based NPCs in Video Games: A Systematic Mapping Study*. arXiv:2611.05427. https://arxiv.org/abs/2611.05427

[5] Molino, A., et al. (2026). *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine*. arXiv:2611.11064. https://arxiv.org/abs/2611.11064

[6] Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023). *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions*. arXiv:2310.02172. https://arxiv.org/abs/2310.02172

[7] Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2024). *Cognitive Architectures for Language Agents (CoALA)*. Transactions on Machine Learning Research (TMLR). arXiv:2309.02427. https://arxiv.org/abs/2309.02427

[8] Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems (Letta)*. arXiv:2310.08560. https://arxiv.org/abs/2310.08560

[9] Letta Documentation (2025–2026). *Memory Blocks, Sleep-Time Compute & Dreaming*. https://docs.letta.com/configuration/memory

[10] Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory (Graphiti)*. arXiv:2501.13956. https://arxiv.org/abs/2501.13956

[11] Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. arXiv:2504.19413. https://arxiv.org/abs/2504.19413

[12] Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. arXiv:2502.12110. https://arxiv.org/abs/2502.12110

[13] Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)*. arXiv:2502.14802. https://arxiv.org/abs/2502.14802

[14] Bhardwaj, A., et al. (2026). *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, Bi-Temporal Recall, and Verifiable Transactions*. arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1

[15] Vectorize / Hindsight (2026). *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers*. https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models

[16] MemoryLake (2026). *Persistent AI Memory for Games & Best Memory Systems for AI Game NPCs and Worlds*. https://www.memorylake.ai/solutions/games

[17] Scitrera (2025–2026). *MemoryLayer: Memory Infrastructure for AI Agents*. https://memorylayer.ai/

[18] Supermemory AI (2025–2026). *Memory Engine for AI: A Brain-Inspired Design*. https://supermemory.ai/blog/memory-engine/

[19] Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*. Proceedings of ICLR 2025. arXiv:2410.10813. https://arxiv.org/abs/2410.10813

[20] Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024). *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo)*. Proceedings of ACL 2024. arXiv:2402.17753. https://arxiv.org/abs/2402.17753

[21] Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024). *Generative Agent Simulations of 1,000 People*. arXiv:2411.10109. https://arxiv.org/abs/2411.10109

[22] Altera.AL, Yang, R., et al. (2024). *Project Sid: Many-agent simulations toward AI civilization*. arXiv:2411.00114. https://arxiv.org/abs/2411.00114

[23] Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025). *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. https://arxiv.org/abs/2502.08691

[24] Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., Cunningham, W. A., Osindero, S., Karmon, D., & Leibo, J. Z. (2023). *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space using Concordia*. Google DeepMind. arXiv:2312.03664. https://arxiv.org/abs/2312.03664

[25] Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023). *Humanoid Agents: Platform for Simulating Human-like Generative Agents*. Proceedings of EMNLP 2023. arXiv:2310.05418. https://arxiv.org/abs/2310.05418

[26] Wang, Y., et al. (2024). *D2A: Desire-Driven Autonomy for Generative Agents*. arXiv:2412.17152. https://arxiv.org/abs/2412.17152

[27] Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024). *ExpeL: LLM Agents Are Experiential Learners*. Proceedings of AAAI 2024. arXiv:2308.10144. https://arxiv.org/abs/2308.10144

[28] Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. Advances in NeurIPS 2023. arXiv:2303.11366. https://arxiv.org/abs/2303.11366

[29] Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. Transactions of the Association for Computational Linguistics (TACL), 12, 157–173. arXiv:2307.03172. https://arxiv.org/abs/2307.03172

[30] Cormack, G. V., Clarke, C. L. A., & Buettcher, S. (2009). *Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods*. Proceedings of ACM SIGIR 2009, 758–759.

[31] Robertson, S., & Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. Foundations and Trends in Information Retrieval, 3(4), 333–389.

[32] Reimers, N., & Gurevych, I. (2020). *Making Monolingual Sentence Embeddings Multilingual using Knowledge Distillation*. Proceedings of EMNLP 2020. arXiv:2004.09813. https://arxiv.org/abs/2004.09813

[33] Kahneman, D. (2011). *Thinking, Fast and Slow*. Farrar, Straus and Giroux, New York.

[34] Ebbinghaus, H. (1885). *Über das Gedächtnis: Untersuchungen zur experimentellen Psychologie*. Duncker & Humblot, Leipzig.

[35] Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. MIT Press, Cambridge, MA.

[36] Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press.

[37] Premack, D., & Woodruff, G. (1978) & Wimmer, H., & Perner, J. (1983). *Does the chimpanzee have a theory of mind?* Behavioral and Brain Sciences, 1(4), 515–526 · *Beliefs about beliefs: Representation and constraining function of wrong beliefs in young children's understanding of deception*. Cognition, 13(1), 103–128.

[38] McCoy, J., Treanor, M., Samuel, B., Reed, A. A., Mateas, M., & Wardrip-Fruin, N. (2014) & Ryan, J., Mateas, M., & Wardrip-Fruin, N. (2016). *Social Story Worlds with Comme il Faut* (IEEE TCIAIG, 6(2), 97–112) · *Characters Who Speak Their Minds: Dialogue Generation in Talk of the Town* (AAAI AIIDE 2016).

[39] Wilson, E. B. (1927). *Probable inference, the law of succession, and statistical inference*. Journal of the American Statistical Association, 22(158), 209–212.

[40] Amdahl, G. M. (1967). *Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities*. Proceedings of AFIPS Spring Joint Computer Conference, 483–485.

[41] Hipp, D. R. (2020). *SQLite Write-Ahead Logging (WAL) & Atomic Commit Architecture*. SQLite Engineering Documentation. https://www.sqlite.org/wal.html

[42] Wohlin, C., Runeson, P., Höst, M., Ohlsson, M. C., Regnell, B., & Wesslén, A. (2012). *Experimentation in Software Engineering*. Springer-Verlag, Berlin/Heidelberg.

[43] Peng, R. D. (2011). *Reproducible Research in Computational Science*. Science, 334(6060), 1226–1227.

[44] Pineau, J., Vincent-Lamarre, P., Sinha, K., Larivière, V., Beygelzimer, A., d'Alché-Buc, F., Fox, E., & Larochelle, H. (2021). *Improving Reproducibility in Machine Learning Research (A Report from the NeurIPS 2019 Reproducibility Program)*. Journal of Machine Learning Research (JMLR), 22(164), 1–20.

---

> ⬅️ [Zurück zum Haupt-README](../../../README.de.md) · 📚 [Serienindex (Vollständig 6/6)](README.md) · ◀️ [Artikel 05: Emergente Gesellschaft, Governance, 3G-Verwandtschaft, ToM-Geheimnisse & Justiz](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · 🌹 [Subserie: El Salón de las Rosas (6/6)](salon_de_las_rosas/README.md)
