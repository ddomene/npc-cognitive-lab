# V2-05 · Der Welthistoriker (§16): Forensische Chroniken, Anti-Halluzinations-Fact-Checking-Gate und Interaktives Studio

> **Wissenschaftliche Artikelreihe NPC Cognitive Lab V2 — Teil I (Architektur & Grundlagen)**  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🇬🇧 English](../en/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🇫🇷 Français](../fr/05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · 🇩🇪 **Deutsch**  
> **Dokument:** `V2-05` · **Status:** ✅ Veröffentlicht · **Evaluierte Engine:** `NPC Cognitive Lab v2` (Branch `v2`, `182/182` bestandene Tests)  
> **Empirischer Datensatz:** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`14/14` mit `command-a` verifizierte Live-LLM-Chroniken · `grounding_score = 1,0000` · `0` unblockierte Halluzinationen)

[⬅️ V2-04: Multiskalen-Simulation, Übergänge & Multi-Gesellschaften](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🏠 Index Serie V2](README.md) · [▶️ V2-06: PFC §18-Evaluation, Engineering & Sicherheit (🇪🇸)](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [📚 Haupt-README](../../../README.de.md)

---

![Titelbild V2-05: Der Welthistoriker und das Mathematische Anti-Halluzinations-Gate](../images/v2_05_portada_historiador_forense.jpg)
*Redaktionelle Illustration V2-05: Historiografisches Observatorium im strikten Nur-Lese-Modus. Links projizieren Tontafeln, Annalen und objektive Simulatorregister einen gerichteten Kausalgraphen verifizierbarer Ereignisse; im Zentrum blockiert und lenkt das mathematische Prüf-Gate (`Fact-Checking Gate`) Halluzinations- und Anachronismus-Stränge ab, während ausschließlich rückverfolgbare Strahlen in multiformatige Chroniken durchgelassen werden.*

---

## Zusammenfassung (*Executive Summary*)

In Multi-Agenten-Simulationen mit langfristigem Geschichtsgedächtnis scheitert der Übergang vom bloßen *Speichern von Ereignissen* zum *wissenschaftlich rigorosen Erklären der Geschichte einer Gesellschaft* regelmäßig an demselben strukturellen Fehler: Die Erzählung wird ohne formale Verifikation einem Großen Sprachmodell (LLM) überlassen. Ohne deterministische Barriere fügen generative Erzähler Anachronismen ein, verwechseln physische Anwesenheit mit kausaler Urheberschaft, kontaminieren objektive Fakten mit Fraktionsgerüchten und blockieren die Simulationsschleife über Sekunden hinweg durch Netzwerk-Inferenz.

Dieser Artikel präsentiert Architektur, mathematische Invarianten und empirische Live-Validierung des **Welthistorikers (`WorldHistorian`, PFC §16)** aus [`core/world_historian.py`](../../../core/world_historian.py) (`1.205` Zeilen) samt seinem redaktionellen Exporter ([`core/historian_exporter.py`](../../../core/historian_exporter.py)), seiner zweiphasigen *lock-free* HTTP-Pipeline ([`core/api_routes.py`](../../../core/api_routes.py)) und seinem Interaktiven Forensik-Studio ([`web/historian_studio.js`](../../../web/historian_studio.js)).

Die empirischen Ergebnisse des Aethelgard-Langzeitbenchmarks (`90 Tage` → `300 Jahre`, mit Live-Dual-Inferenz über `command-a` via FreeLLMAPI) belegen vier zentrale Garantien:

1. **Verifizierte Akzeptanzrate von `100 %` (`14/14` Live-Chroniken):** Alle `14` von `command-a` über `4` Zeithorizonte (`CS-01`, `CS-03`, `CS-04`, `CS-05`) verfassten Chroniken passierten das *Fact-Checking Gate* mit **`grounding_score = 1,0000`**, **`166` rückverfolgbaren `[evt_...]`-Zitaten** (`Mittelwert = 11,86` Zitate/Chronik) und **`0` unblockierten Halluzinationen**.
2. **Massiver Sprung der lexikalischen Vielfalt ohne Einbuße an Rückverfolgbarkeit:** Das mittlere *Type-Token Ratio* (TTR) steigt von `0,2224` (deterministische Vorlage) auf `0,5815` (`+161,5 %`). In den `6` Redaktionsstilen von `CS-01` klettert das TTR um `+88,0 %` (`0,3068 → 0,5768`); beim Skalieren auf `300` Jahre (`CS-05`), wo deterministische Annalen auf TTR `0,0374` (`97,6 KB`) abfallen, hält die verifizierte Synthese ein TTR von **`0,6223`** (**`16,64×`** vielfältiger und **`98,5 %`** kompakter).
3. **Deterministische adversariale Blockade und Kaltarchiv-Kontinuität:** Die kontrollierte Injektion einer nicht existenten ID (`evt_999999_9999`) und eines anachronistischen Jahrs (`2999`) wird zu `100 %` abgefangen, der Entwurf verworfen und die deterministische Basis mit `engine_mode = "llm_fallback_deterministic"` zurückgegeben. Nach `300` Jahren (`CS-05`) rekonstruiert `reconstruct_event_dossier("evt_035040_0001")` lückenlose Dossiers über **`1.900` kalt archivierte Ereignisse** neben `1.200` aktiven (`3.100` gesamt, `1.649` Kausalkanten, **`0` gebrochene Kanten**).
4. **Blockadefreie Nebenläufigkeit und Sicherheitshärtung:** Die LLM-Redaktion (`3,31–12,89 s` je Chronik) läuft vollständig außerhalb von `ws.state_lock` (`polish_chronicle_unlocked`, Block 18 H4), während Web-Studio und HTML5-Exporter (`3.753` Bytes für `evt_001440_0003`) sämtliche Ausgaben gegen DOM-XSS (`CWE-79`) absichern.

---

## 1. Das Epistemische Problem Synthetischer Historiografie

Die moderne akademische Geschichtswissenschaft — von Leopold von Rankes kritisch-dokumentarischer Methode (1824) bis zur Quellen- und Kausalitätskritik von Marc Bloch (1949) und Edward H. Carr (1961) — ruht auf einer unverzichtbaren Unterscheidung: **Eine historische Aussage ist nur legitim, wenn sie auf eine überprüfbare Quelle verweist, Fakt von parteiischem Zeugnis trennt und bloße räumliche Gleichzeitigkeit von wirksamer Kausalität unterscheidet**.

Versucht man, einen „automatischen Chronisten“ in einer LLM-gestützten Multi-Agenten-Umgebung (wie den von Park et al., 2023 begründeten generativen Welten) zu errichten, treten fünf in der Halluzinations- und Attributionsforschung gut dokumentierte Pathologien auf (Ji et al., 2023; Gao et al., 2023):

| Pathologie naiver LLM-Erzähler | Typisches Symptom in der Simulation | Architekturgarantie in `NPC Cognitive Lab v2` |
|---|---|---|
| **1. Zustandskontamination (*Lore Drift*)** | Der Erzähler verändert NPC-Erinnerungen oder erschafft beim Zusammenfassen nicht existente Entitäten | `WorldHistorian` ist strikt **Nur-Lese-Beobachter** (`read_only_observer = True`); er schreibt niemals in `WorldHistoryEngine`, `GenerationalContinuityEngine` oder `npcs` |
| **2. Halluzination von Zitaten & Jahreszahlen** | Das LLM erfindet Schlachten, Zukunftsjahre (`2999`) oder plausible, aber falsche Kausalverknüpfungen | **Mathematisches Fact-Checking Gate** (`audit_chronicle_grounding`): fordert Regex `[evt_...] ∈ Historie`, Jahre ∈ registrierte Jahre sowie `≥1` Zitat; bei Fehler Verwerfen und Rückgabe der deterministischen Basis |
| **3. Verwechslung von Anwesenheit & Kausalität** | Ein NPC, der bloß als Augenzeuge im Raum war, erscheint als Täter oder Urheber | Formale Trennung §16.3 (`_classify_participant_roles`): trennt `actors`, `affected`, `witnesses` und emittiert `causal_caution_note` |
| **4. Verschmelzung von Wahrheit & Propaganda** | Ein böswilliges Fraktionsgerücht überschreibt das reale Simulatorgeschehen | Strukturelle Quarantäne §10.4: `truth_vs_perceptions` trennt `objective_fact` von `divergent_versions` (`rumor`, `propaganda`, `legend`) |
| **5. Server-Einfrieren während der Inferenz** | Ein LLM-Aufruf (`5–13 s`) unter globalem *Lock* legt die Weltticks lahm | **Zweiphasige *lock-free* Pipeline (Block 18 H4):** Phase 1 kompiliert den Snapshot unter `state_lock` (`<5 ms`); Phase 2 ruft LLM & Gate in `polish_chronicle_unlocked()` ohne Locks auf |

---

## 2. Nur-Lese-Architektur: `WorldHistorian` (§16.1–§16.5)

Das Modul [`core/world_historian.py`](../../../core/world_historian.py) (`1.205` Zeilen) kapselt die Klasse `WorldHistorian`, die im `WorldServer` als reiner Inspektionsdienst instanziiert wird. Keine ihrer Methoden mutiert Kalender, Ereignisse, Verwandtschaftsbeziehungen oder Ökonomie.

![Abb. 1: Nur-Lese-Architektur des Welthistorikers und Fact-Checking Gate H4](images/v2_05_fig01_arquitectura_historiador_y_gate.svg)
*Abbildung 1: Vollständige Architektur von `WorldHistorian` (§16), Trennung zwischen Phase 1 unter `state_lock` (`<5 ms`) und Phase 2 `polish_chronicle_unlocked()` ohne Lock-Halten während der I/O zu `command-a`, samt mathematischer Anti-Halluzinations-Prüfung und Auslieferung in Web-Studio, CLI und Multiformat-Export.*

### 2.1 Matrix aus 6 Beobachtungsebenen × 6 Redaktionsstilen

Um sowohl mikrobiografische Fragen („Wie wechselte Aarón seinen Beruf?“) als auch dreihundertjährige Makrosynthesen („Wie entwickelte sich das Oakhaven-Tal zwischen 1200 und 1500?“) zu beantworten, trennt der Historiker orthogonal **welchen Ausschnitt des Geschichtsgraphen er abfragt** (`6` Ebenen) von **welchem rhetorischen Register und Aufbau er folgt** (`6` in `HISTORIAN_STYLES` definierte Stile, [`core/world_historian.py`](../../../core/world_historian.py#L36-L43)):

```mermaid
flowchart TD
    subgraph Sources["Unveränderliche Register (Nur-Lese)"]
        WH["WorldHistoryEngine<br/>(events RAM + archived_events)"]
        CE["GenerationalContinuityEngine<br/>(Dokumente, Monumente, Praktiken)"]
        KS["KinshipEngine & Demografie<br/>(Linien, Stammbäume, Verstorbene)"]
        SC["ScienceAndInventionEngine & MultiSociety<br/>(Materialien, Techs v1-v3, Diffusion)"]
    end

    subgraph Levels["6 Beobachtungsebenen (§16.2)"]
        L1["1. biography<br/>(lebender oder verstorbener NPC)"]
        L2["2. family_history<br/>(Dynastie & Generationen)"]
        L3["3. local_history<br/>(Region / Biom / Ort)"]
        L4["4. institutional_history<br/>(Gilden, Schulen, Gesetze)"]
        L5["5. technological_history<br/>(Entdeckungen & Diffusion)"]
        L6["6. global_chronicle<br/>(Weltpanorama)"]
    end

    subgraph Styles["6 Redaktionsstile (HISTORIAN_STYLES)"]
        S1["cronica<br/>(Union-Find-Kapitel)"]
        S2["biografia<br/>(Lebensbogen & Rollen §16.3)"]
        S3["informe<br/>(technisches Forensik-Dossier)"]
        S4["genealogia<br/>(Stammbaum & Weitergabe)"]
        S5["historia_regional<br/>(Territorium & Monumente)"]
        S6["resumen_politico<br/>(Krisen, Gesetze & Fraktionen)"]
    end

    subgraph Delivery["Konsum & Sicherer Export"]
        EXP["historian_exporter.py<br/>.html (_esc) · .md · .json"]
        WEB["Web-Studio<br/>historian_studio.js"]
        CLI["Interaktive CLI<br/>/chronicle · /event · /demo"]
    end

    Sources --> Levels
    Levels --> Styles
    Styles --> Delivery
```

| Ebene (`method`) | Zielentität | Kreuzgeprüfte Quellen | Zentrales Verifikationsdetail |
|---|---|---|---|
| **Biografie** (`generate_biography`) | Lebender oder verstorbener NPC ✝ | `WorldHistory` + `Kinship` + `npcs` | Berechnet `participation_breakdown` (`protagonist_count`, `affected_count`, `witness_only_count`) gegen falsche Kausalzuschreibungen |
| **Familiengeschichte** (`generate_family_history`) | Linie / Dynastie | `KinshipEngine` + `GenerationalContinuityEngine` | Berechnet Generationentiefe `_gen_depth`, lebende/verstorbene Mitglieder & mündliche Konfliktnarrative (`family_narratives`) |
| **Lokalgeschichte** (`generate_local_history`) | Region, Biom oder Ort | `WorldHistoryEngine` + `monuments` + `regional_reputations` | Rekonstruiert Klimakrisen, Bauwerke und kumulierte territoriale Reputation |
| **Institutionsgeschichte** (`generate_institutional_history`) | Gilde, Schule, Versammlung | `GenerationalContinuityEngine.institutions` + `documents` | Verfolgt Gründung, Dokumentenproduktion, Reformen und Auflösungen |
| **Technikgeschichte** (`generate_technological_history`) | Einzelne oder globale Technik | `ScienceAndInventionEngine` + `WorldHistoryEngine` | Zeichnet Beobachtung → Hypothese → Validierung → Iterationen `v1→v3`, Verlust und Wiederentdeckung nach |
| **Globale Chronik** (`generate_global_chronicle`) | Gesamte Welt (Tick-Spanne) | `events ∪ archived_events` | Verarbeitet bis zu `500` Quellereignisse pro deterministischer Chronik mit automatischen Kausalkapiteln |

### 2.2 Automatische Kausalkapitel mittels *Union-Find* (`_build_causal_chapters`)

Eine Chronik, die Ereignisse bloß zeitstempelsortiert aneinanderreiht (*Annales*), wird bei Hunderten paralleler Vorgänge unlesbar. In [`core/world_historian.py`](../../../core/world_historian.py#L474-L544) wendet `_build_causal_chapters()` eine disjunkte Mengenstruktur (*Disjoint-Set / Union-Find* mit Pfadkompression; Tarjan, 1975) auf die `causes`- und `consequences`-Kanten der ausgewählten Ereignisse an:

1. Jedes Ereignis beginnt in seiner eigenen Menge (`parent_map[e.event_id] = e.event_id`).
2. Für jede interne Kausalkante $(u \to v)$ verschmilzt `_union(u, v)` beide Knoten zur selben kausalen Zusammenhangskomponente.
3. Jede Zusammenhangskomponente mit $|C| \ge 2$ wird chronologisch nach `(tick, event_id)` sortiert und zu einem **prüfbaren Erzählkapitel** mit automatischem Titel (`"Kausalkette (Quelltyp → Zieltyp)"`), Zeitspanne (`"Jahre y0–y1"`) und streng topologisch abgeleiteten Kausalkonnektoren geformt:
   - Wurzel einer Kette: *„Der Zyklus beginnt im Jahr…“*
   - Knoten mit mehreren Ursachen ($|\text{causes}| > 1$): *„Durch das Zusammenwirken von $k$ vorherigen Faktoren im Jahr…“*
   - Direkte Folge ($|\text{causes}| = 1$): *„Als dokumentierte Folge im Jahr…“*
4. Jedes Ereignis mit registrierter Gewissheit unter `0,80` erhält automatisch sein abgestuftes epistemisches Etikett über `_classify_certainty()` ([`core/world_historian.py#L59-L64`](../../../core/world_historian.py#L59-L64)): **`hecho_confirmado`** ($\ge 0{,}80$), **`testimonio`** ($0{,}50\text{–}0{,}79$) und **`rumor_o_indicio`** ($< 0{,}50$).

Im 125-Jahre-Langzeitexperiment (`CS-04_125_years`) extrahierte dieser Algorithmus automatisch **`48` zusammenhängende Kausalkapitel** aus `500` Quellereignissen mit **`501` validen `[evt_...]`-Zitaten** und **`grounding_score = 1,0000`**.

### 2.3 Formale Rollentrennung (§16.3): Kausalität gegenüber Bloßer Anwesenheit

Einer der häufigsten Fehler automatischer Geschichtsschreibung ist der Fehlschluss *cum hoc ergo propter hoc*: War ein Agent während eines Todesfalls oder Aufruhrs bloß im selben Raum anwesend, neigt ein LLM dazu, ihm eine Beteiligung oder Auslösung zuzuschreiben. `WorldHistorian._classify_participant_roles()` ([`core/world_historian.py`](../../../core/world_historian.py#L67-L93)) zerlegt die Beteiligten jedes `HistoricalEvent` anhand von `participant_roles` und `evidence["witnesses"]` in vier disjunkte Mengen:

- **`actors`**: aktive Rollen (`actor`, `proposer`, `buyer`, `seller`, `patron_builder`, `guardian`, `spouse`, `learner`, `inventor`, `creditor`, `founder`).
- **`affected`**: betroffene Subjekte (`affected`, `victim`, `patient`, `ward`, `debtor`).
- **`witnesses`**: Augenzeugen (`witness` oder in `evidence["witnesses"]` gelistet).
- **`other`**: Teilnehmer mit generischer Rolle (`participant`, Abstimmende in der Versammlung).

Ist `witnesses` nicht leer, erzeugt das Dossier explizit die Klausel `causal_caution_note`: *„Augenzeugen wird keine direkte Kausalität zugeschrieben“*, und exakt dieselbe Regel wird als Restriktion Nummer 3 in den Prompt von `_try_llm_verified_polish()` ([`core/world_historian.py`](../../../core/world_historian.py#L173)) eingespeist.

---

## 3. Das Mathematische Fact-Checking Gate und die Lock-Free Pipeline H4

### 3.1 Mathematische Formulierung von `audit_chronicle_grounding()`

Das Herzstück der wissenschaftlichen Glaubwürdigkeit des Historikers liegt in [`audit_chronicle_grounding()`](../../../core/world_historian.py#L95-L149). Es verlässt sich nicht auf ein weiteres „Richter-LLM“ (das zu korrelierten Verzerrungen oder Selbstbestätigung neigt), sondern auf zwei deterministische reguläre Extraktoren, geprüft gegen die vollständige Vereinigung aktiver und archivierter Ereignisse ($\mathcal{E} = E_{\text{RAM}} \cup E_{\text{archived}}$):

- **Extraktor für Ereigniszitate:**
  ```python
  _EVENT_ID_RE = re.compile(r"\bevt_\d+_\d+\b")
  ```
- **Extraktor für explizite Kalenderjahres-Nennungen:**
  ```python
  _YEAR_RE = re.compile(
      r"\b(?:año|años)\s+(-?\d{1,5})\b|\b(?:en|hacia|desde|hasta|durante)\s+(?:el\s+)?(\d{3,4})\b",
      re.IGNORECASE,
  )
  ```

Sei $C$ die Menge der aus dem Erzähltext extrahierten `[evt_...]`-Kennungen, $V_{\text{id}} = \{e.\text{event\_id} \mid e \in \mathcal{E}\}$ das Universum existierender Kennungen, $Y$ die Menge der extrahierten Jahreszahlen und $V_{\text{year}} = \{e.\text{calendar\_year} \mid e \in \mathcal{E}\} \cup \{y_{\text{aktuell}}\}$ die Menge valider Jahre. Wir definieren:

$$
I_{\text{bad}} = C \setminus V_{\text{id}}, \qquad
Y_{\text{bad}} = Y \setminus V_{\text{year}}, \qquad
C_{\text{ok}} = |C \cap V_{\text{id}}|
$$

Der Fundierungswert (*grounding score*) berechnet sich als:

$$
\text{grounding\_score} =
\begin{cases}
1.0 & \text{falls } |C| = 0 \text{ und } |Y_{\text{bad}}| = 0, \\
\dfrac{C_{\text{ok}}}{\max\!\left(1,\; |C| + |Y_{\text{bad}}|\right)} & \text{sonst.}
\end{cases}
$$

Der Text besteht die Prüfung (`passed = True`) genau dann, wenn $I_{\text{bad}} = \emptyset$ und $Y_{\text{bad}} = \emptyset$. Stammt der Text von einem LLM (`_try_llm_verified_polish`, [`core/world_historian.py`](../../../core/world_historian.py#L190-L198)), erzwingt das Gate zusätzlich eine verschärfte Anti-Ausweichbedingung:

$$
\text{accept\_llm}(d) \iff \text{passed}(d) \;\land\; |C(d)| \ge 1
$$

Dies blockiert sowohl **aktive Halluzinationen** (Erfinden einer ID oder eines Jahrs) als auch **stilles Ausweichen** (generische Prosa ohne jedes überprüfbare Zitat). Scheitert das Prädikat, wird der Entwurf vollständig verworfen, `hallucinations_blocked` inkrementiert, die exakte Begründung in `blocked_reasons` festgehalten und die zuvor verifizierte deterministische Chronik ausgeliefert (`engine_mode = "llm_fallback_deterministic"`).

```mermaid
flowchart TD
    A["Deterministische Basischronik<br/>(grounding = 1,00)"] --> B{"use_llm=true und<br/>LLM aktiviert?"}
    B -- "Nein" --> Z1["Ausgabe: engine_mode = 'deterministic'<br/>passed = true · score = 1,00"]
    B -- "Ja (Phase 2 ohne state_lock)" --> C["Geschlossenes Paket events[-25:]<br/>temp=0,2 · max_tokens=550"]
    C --> D["LLM-Inferenz (command-a)<br/>Entwurf d"]
    D --> E{"len(d) >= 25<br/>ohne Netzfehler?"}
    E -- "Nein" --> Z1
    E -- "Ja" --> F["audit_chronicle_grounding(d)<br/>Regex _EVENT_ID_RE + _YEAR_RE"]
    F --> G{"I_bad == ∅ UND<br/>Y_bad == ∅ UND<br/>|C(d)| >= 1 ?"}
    G -- "JA (14/14 im Live-Lauf)" --> Z2["AKZEPTIERT<br/>engine_mode = 'llm_verified'<br/>grounding_score = 1,00"]
    G -- "NEIN (Halluzination / Auslassung)" --> H["VOLLSTÄNDIGES VERWERFEN<br/>hallucinations_blocked += k<br/>blocked_reasons = notes"]
    H --> Z3["VERIFIZIERTER FALLBACK<br/>engine_mode = 'llm_fallback_deterministic'<br/>Gibt Basistext aus (score = 1,00)"]
```

### 3.2 Zweiphasige Lock-Free-Nebenläufigkeit (Block 18 H4)

Während des forensischen Nebenläufigkeitsaudits in Block 18 wurde ein kritischer Engpass in der HTTP-Route `GET /api/v2/chronicle` identifiziert: Enthält die Anfrage `?use_llm=true`, kann der Aufruf an den Inferenzanbieter zwischen `3,3` und `12,9` Sekunden dauern. Eine Ausführung innerhalb von `GET_LOCKED_ROUTES` hielt `ws.state_lock` über die gesamte Netzwerkwartezeit hinweg fest und blockierte Simulationsticks sowie alle weiteren Dashboard-Anfragen.

Die in [`core/api_routes.py`](../../../core/api_routes.py#L565-L626) (registriert in `GET_UNLOCKED_ROUTES`) umgesetzte Lösung zerlegt die Verarbeitung in **zwei saubere Phasen**:

```mermaid
sequenceDiagram
    autonumber
    participant UI as "Web-Studio / HTTP-Client"
    participant API as "GET /api/v2/chronicle (UNLOCKED)"
    participant Lock as "ws.state_lock"
    participant Hist as "WorldHistorian"
    participant LLM as "FreeLLMAPI (command-a)"

    UI->>API: GET /api/v2/chronicle?level=global&style=cronica&use_llm=true
    rect rgb(14, 30, 52)
        Note over API,Hist: PHASE 1 — Feiner Lock (< 5 ms)
        API->>Lock: acquire()
        API->>Hist: generate_global_chronicle(..., use_llm=False)
        Hist-->>API: chron_base (deterministisch, grounding=1,00)
        API->>Hist: Extrahiert unveränderliches events_snap aus world_history
        API->>Lock: release()
    end
    Note right of Lock: Simulator & WebSockets laufen<br/>ohne Blockaden weiter
    rect rgb(28, 20, 48)
        Note over API,LLM: PHASE 2 — Ohne state_lock (3,3–12,9 s I/O)
        API->>Hist: polish_chronicle_unlocked(chron_base, events_snap)
        Hist->>LLM: POST /v1/chat/completions (events[-25:], temp=0,2)
        LLM-->>Hist: Erzählentwurf mit [evt_...]-Zitaten
        Hist->>Hist: audit_chronicle_grounding(Entwurf, events_snap)
        Hist-->>API: chron_final (llm_verified oder determ. Fallback)
    end
    API-->>UI: 200 OK JSON (+ optionaler HTML/MD/JSON-Export)
```

### 3.3 Kontrollierter Adversarial-Test des Fact-Checking Gates

Das Versuchsprotokoll (`experiments/v2_aethelgard_longitudinal.py`) unterzieht das Gate unter `cross_cutting_v2_modules.historian_fact_checking_gate` in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) explizit zwei gegensätzlichen Entwürfen:

| Adversarialer Testfall | Von `audit_chronicle_grounding` geprüfte Eingabe | `invalid_citations` | `unsupported_years` | Gate-Ergebnis |
|---|---|---:|---:|---|
| **Fall 1 · Sauberer Entwurf** | Prosa mit validen `[evt_...]`-Zitaten und in `WorldHistory` vorhandenen Jahren | `[]` | `[]` | ✅ `clean_passed = true` · `clean_score = 1,0` |
| **Fall 2 · Injizierte Halluzination** | *„Im Jahr 2999 zerstörte ein Komet die Schmiede […] und [evt_999999_9999]“* | `["evt_999999_9999"]` | `[2999]` | 🛡️ `hallucination_blocked = true` → Verwerfen + determ. Fallback (`1,00`) |

---

## 4. Empirische Live-Evaluation (FreeLLMAPI · `command-a`): 6 Stile und 3 Jahrhunderte

Um nachzuweisen, dass das Fact-Checking Gate weder so restriktiv ist, dass es reale LLMs systematisch abweist, noch so lax, dass es falsche Zitate durchlässt, wurden **`14` historiografische Live-Sonden** mit dem Primärmodell `command-a` (`http://127.0.0.1:31415/v1`, `temperature = 0,2`, `max_tokens = 550`) über vier Zeithorizonte Aethelgards ausgeführt: `CS-01` (`90 Tage`, Jahr `1200`), `CS-03` (`25 Jahre`, Jahr `1225`), `CS-04` (`125 Jahre`, Jahr `1325`) und `CS-05` (`300 Jahre`, Jahr `1500`).

![Abb. 2: Empirische Live-Evaluation (command-a) über 6 Stile und 3 Jahrhunderte](images/v2_05_fig02_evaluacion_vivo_6_estilos_y_3_siglos.svg)
*Abbildung 2: Empirische Live-Resultate von `command-a` über alle 14 Chroniken des offiziellen Reports. Panel A: Sprung der lexikalischen Vielfalt (TTR) zwischen deterministischer Vorlage und verifizierter Prosa in den 6 Redaktionsstilen von `CS-01` (`+88,0 %` Mittelwert). Panel B: Langzeitstabilität des verifizierten TTR (`~0,58`) gegenüber dem Verfall deterministischer Annalen von `90 Tagen` bis `300 Jahren` (`16,64×` in `CS-05`, redaktionelle Kompression `98,5 %`), samt Aufschlüsselung der 8 Langzeitsonden.*

### 4.1 Vollständige Empirische Tabelle der 14 Live-Verifizierten Chroniken

Sämtliche nachstehenden Werte stammen ohne Interpolation oder synthetische Daten direkt aus [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json):

| # | Horizont | Sonde (`label`) | Ebene | Stil | Subjekt | Basis-TTR | LLM-TTR | TTR-Gewinn | Länge (Zeichen) | `[evt]`-Zitate | Latenz (ms) | Modus & Gate |
|---:|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `CS-01` (90T) | `CS01_cronica` | `global` | `cronica` | `global` | `0,2674` | `0,5741` | **`+114,7 %`** | `5.765 → 1.525` | `17` | `7.476,20` | ✅ `llm_verified` (`1,00`) |
| 2 | `CS-01` (90T) | `CS01_biografia` | `biography` | `biografia` | `Bruno` | `0,3825` | `0,6050` | **`+58,2 %`** | `3.757 → 1.448` | `9` | `7.425,80` | ✅ `llm_verified` (`1,00`) |
| 3 | `CS-01` (90T) | `CS01_informe` | `global` | `informe` | `global` | `0,2849` | `0,5656` | **`+98,5 %`** | `6.174 → 1.704` | `13` | `10.545,65` | ✅ `llm_verified` (`1,00`) |
| 4 | `CS-01` (90T) | `CS01_genealogia` | `family` | `genealogia` | `Familia Miller` | `0,3592` | `0,5579` | **`+55,3 %`** | `3.762 → 1.671` | `9` | `7.133,49` | ✅ `llm_verified` (`1,00`) |
| 5 | `CS-01` (90T) | `CS01_historia_regional` | `local` | `historia_regional` | `valle` | `0,2694` | `0,5720` | **`+112,3 %`** | `4.346 → 1.666` | `15` | `12.890,26` | ✅ `llm_verified` (`1,00`) |
| 6 | `CS-01` (90T) | `CS01_resumen_politico` | `global` | `resumen_politico` | `global` | `0,2773` | `0,5865` | **`+111,5 %`** | `5.990 → 1.501` | `18` | `7.396,38` | ✅ `llm_verified` (`1,00`) |
| 7 | `CS-03` (25J) | `CS03_bio_deceased` | `biography` | `biografia` | `Bruno ✝` | `0,2809` | `0,5615` | **`+99,9 %`** | `4.041 → 1.274` | `6` | `5.180,37` | ✅ `llm_verified` (`1,00`) |
| 8 | `CS-03` (25J) | `CS03_bio_descendant` | `biography` | `biografia` | `Aarón` (G2) | `0,5891` | `0,6569` | **`+11,5 %`** | `1.101 → 702` | `4` | `3.307,28` | ✅ `llm_verified` (`1,00`) |
| 9 | `CS-03` (25J) | `CS03_chronicle_25y` | `global` | `cronica` | `global` | `0,1564` | `0,6114` | **`+290,9 %`** | `32.645 → 1.606` | `18` | `7.275,43` | ✅ `llm_verified` (`1,00`) |
| 10 | `CS-04` (125J) | `CS04_dynasty` | `family` | `genealogia` | `Familia Thorne` | `0,0915` | `0,4688` | **`+412,3 %`** | `32.874 → 1.361` | `14` | `7.430,96` | ✅ `llm_verified` (`1,00`) |
| 11 | `CS-04` (125J) | `CS04_chronicle_125y` | `global` | `cronica` | `global` | `0,0406` | `0,5254` | **`12,94×`** | `91.746 → 1.332` | `11` | `7.548,18` | ✅ `llm_verified` (`1,00`) |
| 12 | `CS-05` (300J) | `CS05_chronicle_300y` | `global` | `cronica` | `global` | `0,0374` | `0,6223` | **`16,64×`** | `97.645 → 1.430` | `11` | `7.948,06` | ✅ `llm_verified` (`1,00`) |
| 13 | `CS-05` (300J) | `CS05_political_300y` | `global` | `resumen_politico` | `global` | `0,0384` | `0,5928` | **`15,44×`** | `97.872 → 1.355` | `12` | `7.528,43` | ✅ `llm_verified` (`1,00`) |
| 14 | `CS-05` (300J) | `CS05_forensic_300y` | `global` | `informe` | `global` | `0,0390` | `0,6408` | **`16,43×`** | `98.074 → 1.314` | `9` | `7.885,26` | ✅ `llm_verified` (`1,00`) |
| **Σ / μ** | **4 Horizonte** | **`14/14` Sonden** | **4 Ebenen** | **6 Stile** | **Aethelgard** | **`0,2224`** | **`0,5815`** | **`+161,5 %`** | **Kompression bis `98,7 %`** | **`166` (`μ=11,86`)** | **`μ=7.640,84`** | **`14/14` PASS (`100 %`)** |

Der wichtigste quantitative Befund ist das **Phänomen der redaktionellen Skalendivergenz**: Während die lexikalische Vielfalt deterministischer Vorlagen über Jahrhunderte von Annalen hinweg logarithmisch kollabiert (`0,2674 → 0,1564 → 0,0406 → 0,0374`) infolge wiederholter Strukturformeln über `98 KB` Text, hält die durch das Gate verifizierte Synthese eine stabile lexikalische Vielfalt im Band **`0,469–0,657`** (`0,525–0,657` bei globalen Chroniken und Biografien; `0,469` in der Thorne-Genealogie) und erzielt nach `300` Jahren bis zu **`16,64×`** höhere Wortvielfalt bei **`0` gebrochenen Zitaten** und `7,45 s` Medianlatenz (vollständig *lock-free* ausgeführt).

### 4.2 Verifizierte Originalauszüge über Drei Jahrhunderte (`1200–1500 n. Chr.`)

Die folgenden vier Passagen sind live von `command-a` erzeugte und mit `grounding_score = 1,00` freigegebene Ausgaben des offiziellen Benchmarks (aus dem spanischen Lauf originalgetreu ins Deutsche übertragen):

> **1. Globale Chronik (`CS-01` · Jahr `1200`, `17` verifizierte Zitate, TTR `0,5741`):**  
> *„Im Jahr 1200 n. Chr. sah sich das Oakhaven-Tal in Aethelgard einer Reihe von Wirtschaftskrisen infolge wetterbedingter Unterbrechungen der Versorgungsrouten gegenüber. Die Knappheit an Eichenholz `[evt_001440_0001]` und Weizen `[evt_001440_0002]` führte zur Verabschiedung der von Bruno vorgeschlagenen ‚Kommunalen Mehl- und Getreidebeihilfe‘ `[evt_001440_0003]`, wofür er später mit der Errichtung des ‚Kornspeicher-Steins von Oakhaven‘ `[evt_004320_0006]` geehrt wurde. Unbestätigte Gerüchte behaupteten jedoch, Bruno habe Mehlsäcke zurückgehalten, um das Brot zu verteuern `[evt_001442_0004]`, im Gegensatz zur Familienerinnerung der Linie Miller, die die Versorgung Oakhavens den Bäckern zuschrieb `[evt_004321_0007]`.“*

> **2. Biografie eines G2-Nachkommen — Einhaltung der Kausalneutralität §16.3 (`CS-03` · Jahr `1225`, `Aarón`, `4` Zitate):**  
> *„Aarón, geboren im Jahr 1201 `[evt_035040_0003]`, war Nachkomme von Clotilde und Kaelen, Mitgliedern der Schneidergilde. In seiner Jugend widmete er sich dem Schmiedehandwerk, genauer als Werkzeugschmied. Im Jahr 1219 wechselte Aarón jedoch seinen Beruf zum Taxator und Zollverwalter `[evt_665760_0112]`, ein Wandel unter dem Einfluss der generationellen Arbeitsnachfrage. Im Laufe seines Lebens wurde er Zeuge des Todes von Serafín im Jahr 1211 `[evt_385440_0050]` und von Casiano im Jahr 1217 `[evt_595680_0095]`, beide aus Altersschwäche und ohne Haupterben. Diese Ereignisse hatten keinen direkten Einfluss auf den Lebensweg Aaróns, der seine Laufbahn in der Zollverwaltung bis zu seinem letzten bekannten Eintrag fortsetzte.“*

Man beachte, wie präzise sich die Rollenregel §16.3 in Prosa übersetzt: `command-a` berichtet die von Aarón bezeugten Todesfälle, **ohne ihm irgendeine kausale Schuld daran zuzuschreiben**.

> **3. Wissenschaftschronik nach `125` Jahren (`CS-04` · Jahr `1325`, `11` Zitate, TTR `0,5254`):**  
> *„Im Jahr 1323 entdeckte und validierte Xavi 52 einen neuen Werkstoff, das ‚Wasser-Eisen-Kupfer-Verbundlaminat (Gen 3) #31‘, mit einer Temperaturbeständigkeit von 800,5 °C und einer Bruchrate von 0,02 `[evt_4309920_1129]`. Im selben Jahr validierte Xavi 52 zudem funktional die Technologie ‚Elektrischer Induktionsofen aus Ultrafeuerfest-Keramik (Eisen-Kupfer-Graphit, Gen 4) v3‘ mit einem Wirkungsgrad von 0,72 und einer Temperaturgrenze von 1650 °C `[evt_4309920_1130]`. Blas 26 replizierte und übernahm diese Technologie über Mentoring `[evt_4309920_1131]`.“*

> **4. Dreihundertjahres-Chronik (`CS-05` · Jahr `1500`, Generation 12 → 13, `11` Zitate, TTR `0,6223`):**  
> *„Im Jahr 1500 erlebte das Oakhaven-Tal eine Reihe bedeutsamer Ereignisse, die den Übergang von Generation 12 zu 13 markierten. Zu den bemerkenswertesten Vorgängen zählten die altersbedingten Todesfälle von Joel 279 und Lope 281, deren Nachlässe ohne Wissensverlust von Amara 323 bzw. Zeno 354 übernommen wurden `[evt_10512000_3076, evt_10512000_3077]`. Eheallianzen stärkten die Bande zwischen den Familien: Brais 331 (Familie Thorne) und Amara 353 (Marsch-Köhler) `[evt_10512000_3078]` sowie Marc 372 (Taiga-Fallensteller) und Zoe 352 (Eremiten von Santa Bruma) `[evt_10512000_3079]` verbanden ihre Linien…“*

---

## 5. Forensik-Dossier, Kaltarchiv und Interaktives Studio

![Konzeptdiorama: Dreiflügeliges Forensik-Observatorium des Welthistorikers](../images/v2_05_estudio_forense_y_gate.jpg)
*Konzeptillustration V2-05: Architektonische Darstellung der drei Flügel des Historiker-Studios. Links: Kammer unveränderlicher Archive mit datierten, über Kausalfäden verbundenen Registern; Mitte: optischer Forensik-Tisch mit Doppellinse, die die prüfbare Kausalkette von subjektiven Versionen und Gerüchten (in einer Quarantänesphäre isoliert) scheidet; rechts: Redaktionsgalerie mit den sechs Stilbänden, interaktivem Stammbaum und exportierbaren Dossiers.*

### 5.1 Anatomie des Realen Forensik-Dossiers (`evt_001440_0003`, PFC §18.2)

Die in PFC §18.2 definierte „Ereignisprobe“ fordert, jedes beliebige historische Ereignis auswählen und auf einen Blick rekonstruieren zu können: (a) direkte und indirekte Ursachen, (b) den objektiven Fakt samt exakten Vorbedingungen, (c) die Rollentrennung (§16.3), (d) unmittelbare und verzögerte Folgen sowie (e) den Kontrast zu verzerrten Wahrnehmungen oder sozialer Propaganda ohne Korrumpierung der Simulatorwahrheit.

Im Szenario `CS-01` erzeugte `reconstruct_event_dossier("evt_001440_0003")` ([`core/world_historian.py`](../../../core/world_historian.py#L549-L592)) das in Abbildung 3 dargestellte vollständige Forensik-Dossier:

![Abb. 3: Adversarialer Gate-Test und Forensik-Dossier evt_001440_0003](images/v2_05_fig03_gate_antialucinacion_y_expediente_forense.svg)
*Abbildung 3: Panel A: empirisches Ergebnis des kontrollierten Tests des Fact-Checking Gates (sauberer Entwurf vs. injizierte Halluzination mit `evt_999999_9999` und Jahr `2999`) sowie Nachweis des transparenten Zugriffs auf das Kaltarchiv aus `1.900` Ereignissen in `CS-05`. Panel B: vollständige Sezierung des realen Dossiers `evt_001440_0003` (`CS-01`) mit beiden Vorgängerkrisen, sechs Abstimmenden, Propaganda-Quarantäne und Folgeereignis `evt_001442_0004`.*

- **Kausale Vorgänger (`depth = 1`):** `evt_001440_0001` (Wetter-Routensperre für `madera_roble` in `bosque`) und `evt_001440_0002` (gleichzeitige Sperre in `bosque` und `granja` für `trigo`, `harina` und `madera_roble`).
- **Objektiver Fakt (`certainty = 0,98`, `hecho_confirmado`, `duration_ticks = 4`):** *Gesetzgebende Abstimmung ‚Kommunale Mehl- und Getreidebeihilfe‘ (Antrag Bruno): ANGENOMMEN (6 Ja / 0 Nein / 1 Enth.). Aktiviert für 7 Tage (`-20,0 MP`, `+8 Einh.`), Anfangs-Schatzkammer `100,0 MP` und Quellen `["assembly_record", "institutional_archive"]`.*
- **Rollenaufschlüsselung (§16.3):** `actors = ["Bruno"]`, `other = ["Valia", "Tressa", "Nessa", "Marta", "Julian", "Hal"]`, `affected = []`, `witnesses = []`.
- **Quarantänisierte Propaganda (`has_social_distortion = True`):** Beobachter `Spekulanten-Handelsfraktion`, Typ `propaganda` (`T-1442`): *„Man munkelt, Bruno habe während des Sturms im Bauernhof-Biom Mehlsäcke zurückgehalten, um das Brot zu verteuern.“*
- **Verknüpfte Folge (`depth = 1`):** `evt_001442_0004` (`rumor_indication`), verzeichnet als sozialer Gerüchteumlauf ohne das Abstimmungsprotokoll zu überschreiben.
- **Eigenständiger Export:** `export_event_dossier_html()` erzeugt ein druckfertiges HTML5-Dossier von **`3.753` Bytes** mit Gewissheitssiegel und visueller Gegenüberstellung *Objektiver Fakt vs. Propaganda*.

### 5.2 Forensische Kontinuität über das Kaltarchiv nach 3 Jahrhunderten (`CS-05`)

Überschreitet die Simulation das RAM-Budget aktiver Ereignisse (`1.200` Ereignisse in `WorldHistory`), verschiebt die Engine alte Ereignisse unter Beibehaltung von Zusammenfassungen und Kausalindizes nach `archived_events`. Ein klassisches Versagen historischer Engines ist der Verlust der Auflösbarkeit alter Zitate beim Übergang ins Kaltarchiv.

In `CS-05` (Jahr `1500`, `300` simulierte Jahre) verwaltet das System **`1.200` aktive + `1.900` archivierte Ereignisse (`3.100` gesamt)** sowie **`1.649` Kausalkanten mit `0` gebrochenen Verknüpfungen**. Der direkte Aufruf `reconstruct_event_dossier("evt_035040_0001")` — ein drei Jahrhunderte zurückliegendes Ereignis — liefert `success = True`, `archived = True` und `archived_historian_access_ok = True` und beweist damit lückenlose Rückverfolgbarkeit über die Grenze zwischen Heißspeicher und Kaltarchiv hinweg.

### 5.3 Interaktives Forensik-Studio, Anti-XSS-Export und 8-Metriken-Panel PFC §18.1

Der Welthistoriker steht zeitgleich über drei konsistente Schnittstellen bereit:

1. **Interaktives Web-Studio ([`web/historian_studio.js`](../../../web/historian_studio.js), `557` Zeilen):**
   - Synchronisierte Auswahl für `6` Ebenen, `6` Stile, dynamischen Subjektkatalog (`get_subject_catalog`) und Schalter für verifizierte LLM-Redaktion (`use_llm`).
   - **Klickbarer SVG-Kausalgraph (`_hsRenderCausalGraphSvg`)** mit Farbcodierung nach Domäne (Krisen rot `#ef4444`, Gesetze/Übergänge bernstein `#f59e0b`, Wissenschaft smaragd `#10b981`, Linien violett `#a855f7`) sowie Sichtmarkierung `👁` bei divergenten Wahrnehmungen.
   - **Interaktiver SVG-Stammbaum (`_hsRenderFamilyTreeSvg`)** nach Generationen (`G1..Gn`), über den sich mit einem Klick die verifizierte Biografie jedes lebenden oder verstorbenen Ahnen ✝ öffnen lässt.
   - **Anti-DOM-XSS-Härtung (`CWE-79`):** Alle klickbaren `[evt_...]`-Zitate, SVG-Knoten und Biografie-Schaltflächen nutzen `_hsEsc()` sowie sichere DOM-Attribute (`data-eid` / `data-npc`, ausgelesen via `this.getAttribute(...)`) anstelle von String-Interpolation in `onclick`-Literalen.
   - **Reproduzierbare 1-Klick-Demos (`POST /api/v2/historian/demo`):** `crisis_chain` (Sturm → Knappheit → Notgesetz → Spekulanten-Propaganda) und `five_generations` (`125` komprimierte Jahre + Chronik + hervorgehobenes Dossier) sowie den visuellen Zwillingswelten-Komparator (`hsCompareTwinWorlds`).
2. **Multiformat-Redaktionsexporter ([`core/historian_exporter.py`](../../../core/historian_exporter.py), `363` Zeilen):**
   - Exportiert sowohl vollständige Chroniken als auch einzelne Forensik-Dossiers als **`.html`** (druckfertiges, eigenständiges HTML5 mit universellem `html.escape()` auf jedem Feld), **`.md`** (prüfbare Markdown-Tabellen) und **`.json`** (vollständige reproduzierbare Nutzlast).
3. **CLI-Schnittstelle ([`core/cli_commands.py`](../../../core/cli_commands.py#L1074-L1235)):**
   - Befehle `/chronicle [Ebene] [Subjekt] [--style ...] [--llm] [--export pfad.html|md|json]`, `/event [event_id] [--export ...]`, `/demo <crisis_chain|five_generations> [seed]` und `/pfc_metrics`.

#### Entwicklung des Formalen PFC §18.1-Dashboards (`compute_pfc_history_metrics()`) in Aethelgard

Der Historiker selbst berechnet live die `8` formalen Bewertungskriterien für historische Qualität aus PFC §18.1 ([`core/world_historian.py`](../../../core/world_historian.py#L1048-L1205)). Die Tabelle fasst die realen Messwerte über alle fünf simulierten Horizonte zusammen:

| Horizont | Jahr | Ereignisse (RAM + Arch.) | Kausalkanten (gebr.) | Biogr. Widersprüche | Nachlässe | Glob. Chronik-Zitate | Historiker-Grounding | Kompressions-Tempo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`CS-01` (90 Tage)** | `1200` | `20` (`20 + 0`) | `6` (`0` gebr.) | **`0`** (`Score 1,0`) | `0` | `20` | **`100 %` (`1,00`)** | `38,54 ms/Jahr` |
| **`CS-02` (1 Jahr)** | `1201` | `11` (`11 + 0`) | `0` (`0` gebr.) | **`0`** (`Score 1,0`) | `0` | `11` | **`100 %` (`1,00`)** | `18,31 ms/Jahr` |
| **`CS-03` (25 Jahre)** | `1225` | `173` (`173 + 0`) | `60` (`0` gebr.) | **`0`** (`Score 1,0`) | `47` | `173` | **`100 %` (`1,00`)** | `32,63 ms/Jahr` |
| **`CS-04` (125 Jahre)** | `1325` | `1.153` (`1.153 + 0`) | `582` (`0` gebr.) | **`0`** (`Score 1,0`) | `313` | `501` (`48` Kap.) | **`100 %` (`1,00`)** | `9,94 ms/Jahr` |
| **`CS-05` (300 Jahre)** | `1500` | **`3.100`** (`1.200 + 1.900`) | **`1.649`** (`0` gebr.) | **`0`** (`Score 1,0`) | `795` | `501` | **`100 %` (`1,00`)** | `52,05 ms/Jahr` |

---

## 6. Ehrliche Grenzen und Offene Forschungsfront

Wissenschaftliche Redlichkeit gebietet es, nicht nur das Bewiesene, sondern auch die exakte Grenze der aktuellen Garantien zu dokumentieren — unmittelbar beobachtet an den Live-Daten dieses Experiments:

1. **Strukturelles Grounding vs. feingranulare semantische Implikation (*Claim-Level NLI*):** `audit_chronicle_grounding()` garantiert mathematisch `0` erfundene IDs, `0` anachronistische Jahre und zwingende Zitatpräsenz. Dennoch paraphrasierte `command-a` in der Sonde `CS01_biografia` (`Bruno`) das reale Abstimmungsergebnis `6 Ja / 0 Nein / 1 Enth.` aus `[evt_001440_0003]` als *„einstimmig angenommen“* (streng zutreffend bezüglich Gegenstimmen, aber unpräzise bezüglich der Enthaltung). Diese verbleibende Klasse rhetorischer Unschärfen erfordert eine zweite Prüfinstanz für atomare Textimplikation (etwa *FActScore* nach Min et al., 2023 oder schlanke lokale NLI-Klassifikatoren).
2. **Faktenfenster in der Prompt-Packung (`events[-25:]`):** Um Latenz zu begrenzen und Kontextfenster lokaler Modelle nicht zu überladen, injiziert `_try_llm_verified_polish()` ([`core/world_historian.py`](../../../core/world_historian.py#L165)) die `25` jüngsten Ereignisse der Abfrage (`max_tokens = 550`). Über `125–300` Jahre (`1.153–3.100` Ereignisse) deckt die deterministische Fassung bis zu `500` Quellereignisse in Kausalkapiteln ab, während die LLM-Fassung das jüngste Fenster synthetisiert. Eine hierarchische *Map-Reduce*-Architektur über die Kausalkapitel (`_build_causal_chapters`) könnte in V3 volle drei Jahrhunderte mit gleichmäßiger Zeitabdeckung verdichten.
3. **Externe Anbieterlatenz (`3,3–12,9 s`):** Obwohl die *lock-free* Phase 2 (Block 18 H4) garantiert, dass die Simulation während der Redaktion nie stockt, nimmt der Endnutzer die Generierungszeit bei aktiviertem `use_llm=true` wahr. Der sofortige deterministische Modus (`<5 ms`) steht stets als prüfbare Baseline und automatischer Fallback bei Ausfällen oder *Rate Limits* bereit.

---

## 7. Rückverfolgbarkeit zu Quellcode, Endpunkten, CLI und Testsuite

Jede Aussage, Gleichung und Kennzahl dieses Artikels verweist direkt auf ihre Implementierung und automatisierte Prüfung im Repository:

| Komponente | Datei im Repository | Geprüfter Umfang / Zeilen |
|---|---|---|
| **Welthistoriker-Engine (§16)** | [`core/world_historian.py`](../../../core/world_historian.py) | `1.205` Zeilen · `HISTORIAN_STYLES`, `_classify_participant_roles`, `audit_chronicle_grounding`, `_try_llm_verified_polish`, `polish_chronicle_unlocked`, `_build_causal_chapters`, `reconstruct_event_dossier`, `compute_pfc_history_metrics` |
| **Redaktions- & Forensik-Exporter** | [`core/historian_exporter.py`](../../../core/historian_exporter.py) | `363` Zeilen · `export_chronicle_{markdown,html}`, `export_event_dossier_{markdown,html}`, Anti-XSS-Escaping `_esc` |
| **Lock-Free HTTP-Routen H4 & Demos** | [`core/api_routes.py`](../../../core/api_routes.py#L565-L656) | `GET /api/v2/chronicle` (2 Phasen H4), `/api/v2/historian/catalog`, `/api/v2/historian/event`, `/api/v2/pfc_metrics`, [`POST /api/v2/historian/demo`](../../../core/api_routes.py#L1589-L1690) |
| **Interaktives Web-Forensik-Studio** | [`web/historian_studio.js`](../../../web/historian_studio.js) | `557` Zeilen · Klickbarer SVG-Graph, SVG-Stammbaum, `data-eid`/`data-npc` Anti-DOM-XSS, 8 PFC §18.1-KPIs, 1-Klick-Export |
| **CLI-Befehle des Historikers** | [`core/cli_commands.py`](../../../core/cli_commands.py#L1074-L1235) | `/chronicle`, `/event`, `/demo`, `/pfc_metrics` |
| **Langzeitbenchmark + LLM-Sonden** | [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) | Reproduzierbare Ausführung `90T → 300J` + `14` `command-a`-Sonden + adversarialer Gate-Test |
| **Offizieller Empirischer Datensatz** | [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) | `~193 KB` (`187.896` Bytes LF / `193.190` Bytes CRLF) · `all_invariants_ok = true` · `14/14` `llm_verified` · `0` Zugangsdaten-Leaks |
| **Forensik- & Gate-Blockade-Tests** | [`tests/test_bloque14_historian_forensics.py`](../../../tests/test_bloque14_historian_forensics.py) | Rollen §16.3, Kausalkapitel, Anti-Halluzinations-Gate, `.html`/`.md`/`.json`-Export |
| **Demo-Studio- & PFC-Abschluss-Tests** | [`tests/test_bloque15_historian_demo_studio.py`](../../../tests/test_bloque15_historian_demo_studio.py) · [`tests/test_bloque16_pfc_100_closure.py`](../../../tests/test_bloque16_pfc_100_closure.py) | Demos `crisis_chain`/`five_generations`, Kaltarchiv-Dossier, 8 PFC §18.1-Metriken |
| **Sicherheits- & Lock-Free-H4-Tests** | [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py) | Prüfung von `polish_chronicle_unlocked`, XSS-Härtung & Regression (`182/182` PASS) |

---

## 8. Wissenschaftliche und Technische Referenzen

1. **Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., & Fung, P. (2023).** *Survey of Hallucination in Natural Language Generation*. ACM Computing Surveys, 55(12), Article 248, 1–38. [https://doi.org/10.1145/3571730](https://doi.org/10.1145/3571730)
2. **Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020).** *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. Advances in Neural Information Processing Systems (NeurIPS 2020), 33, 9459–9474. [https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)
3. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. Proceedings of EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
4. **Min, S., Krishna, K., Lyu, X., Lewis, M., Yih, W., Koh, P. W., Iyyer, M., Zettlemoyer, L., & Hajishirzi, H. (2023).** *FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation*. Proceedings of EMNLP 2023, 12076–12100. [https://doi.org/10.18653/v1/2023.emnlp-main.741](https://doi.org/10.18653/v1/2023.emnlp-main.741)
5. **Manakul, P., Liusie, A., & Gales, M. J. F. (2023).** *SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models*. Proceedings of EMNLP 2023, 9004–9017. [https://doi.org/10.18653/v1/2023.emnlp-main.557](https://doi.org/10.18653/v1/2023.emnlp-main.557)
6. **Asai, A., Wu, Z., Wang, Y., Sil, A., & Hajishirzi, H. (2024).** *Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection*. International Conference on Learning Representations (ICLR 2024). [https://arxiv.org/abs/2310.11511](https://arxiv.org/abs/2310.11511)
7. **Rashkin, H., Nikolaev, V., Lamm, M., Aroyo, L., Collins, M., Das, D., Petrov, S., Tomar, G. S., Turc, I., & Reitter, D. (2023).** *Measuring Attribution in Natural Language Generation Models (AIS)*. Computational Linguistics, 49(4), 777–840. [https://doi.org/10.1162/coli_a_00486](https://doi.org/10.1162/coli_a_00486)
8. **Thorne, J., Vlachos, A., Christodoulopoulos, C., & Mittal, A. (2018).** *FEVER: a Large-scale Dataset for Fact Extraction and VERification*. Proceedings of NAACL-HLT 2018, 809–819. [https://doi.org/10.18653/v1/N18-1074](https://doi.org/10.18653/v1/N18-1074)
9. **Tang, L., Laban, P., & Durrett, G. (2024).** *MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents*. Proceedings of EMNLP 2024. [https://arxiv.org/abs/2404.10774](https://arxiv.org/abs/2404.10774)
10. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
11. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien* (*The Historian's Craft*). Librairie Armand Colin, Paris.
12. **Carr, E. H. (1961).** *What Is History?*. Macmillan / University of Cambridge (Trevelyan Lectures).
13. **von Ranke, L. (1824).** *Geschichten der romanischen und germanischen Völker von 1494 bis 1514* (Quellenkritik und Primärquellen). G. Reimer, Leipzig/Berlin.
14. **Halbwachs, M. (1950).** *La Mémoire collective*. Presses Universitaires de France, Paris.
15. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2. Aufl.). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
16. **Tarjan, R. E. (1975).** *Efficiency of a Good But Not Linear Set Union Algorithm*. Journal of the ACM, 22(2), 215–225. [https://doi.org/10.1145/321879.321884](https://doi.org/10.1145/321879.321884)
17. **Templin, M. C. (1957).** *Certain Language Skills in Children: Their Development and Interrelationships* (Grundlagen des *Type-Token Ratio*, TTR). University of Minnesota Press.
18. **OWASP Foundation (2024).** *Cross Site Scripting Prevention Cheat Sheet & DOM-based XSS Prevention (CWE-79)*. [https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
19. **MITRE Corporation (2024).** *CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')*. [https://cwe.mitre.org/data/definitions/79.html](https://cwe.mitre.org/data/definitions/79.html)
20. **W3C (2013).** *PROV-DM: The PROV Data Model — W3C Recommendation* (Forensische Provenienz von Entitäten, Aktivitäten und Agenten). [https://www.w3.org/TR/prov-dm/](https://www.w3.org/TR/prov-dm/)

---

[⬅️ V2-04: Multiskalen-Simulation, Übergänge & Multi-Gesellschaften](04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [🏠 Index Serie V2](README.md) · [▶️ V2-06: PFC §18-Evaluation, Engineering & Sicherheit (🇪🇸)](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [📚 Haupt-README](../../../README.de.md)
