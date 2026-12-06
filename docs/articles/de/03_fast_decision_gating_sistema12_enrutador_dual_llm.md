# Artikel 03 — Urteile im Submillisekundenbereich (`FastDecisionGate`), Duale System-1-/System-2-Architektur und Lokales Dual-LLM-Routing (`Gemma 4 E2B` + `LFM3 1.7B`)

> ⬅️ [Zurück zur Haupt-README](../../../README.de.md) · 📚 [Serienverzeichnis](README.md) · ◀️ [Artikel 02: 6-Modaler Kortex, Bitemporaler Speicher & RRF](02_cortex_6modal_bitemporal_core_memory_rrf.md) · ▶️ [Artikel 04: D2A-Autonomie, GOAP, HTN, Dreaming & CogLOD](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md)  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · [🇬🇧 English](../en/03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · [🇫🇷 Français](../fr/03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · 🇩🇪 **Deutsch**
>
> **Reihe:** NPC Cognitive Lab — Umfassende Wissenschaftliche Dokumentation (Artikel 03 von 06)  
> **Auditierte Module:** [`core/decision_gating.py`](../../../core/decision_gating.py), [`core/system1_reactive.py`](../../../core/system1_reactive.py), [`core/system2_deliberative.py`](../../../core/system2_deliberative.py), [`core/conversational_arbiter.py`](../../../core/conversational_arbiter.py), [`core/llm_client.py`](../../../core/llm_client.py), [`core/services/chat_service.py`](../../../core/services/chat_service.py)  
> **Reproduzierbare empirische Daten:** [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py) · [Run 1 Vor Optimierung](../../../data/seasonal_llm_vs_heuristic_report.json) · [Run 2 Nach Optimierung](../../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json) · Benchmark `#4` **PASS** (`p50 = 0,045 ms`, `p95 = 0,190 ms`) · `pytest`-Suite: **`67/67` PASS**

![Redaktionelles Titelbild: Optische System-1-Schranke FastDecisionGate und Lokaler Dual-LLM-Router](../images/art03_portada_gating_dual_router.png)

---

## Zusammenfassung (*Abstract*)

Ein entkoppelter Gedächtnis-Kortex löst zwar das Problem der Langzeitamnesie, genügt allein jedoch nicht, um flüssige Gespräche und Multi-Agenten-Simulationen auf Consumer-Hardware aufrechtzuerhalten. Ruft ein Videospiel oder Sozial-Labor für jede Routineanfrage — eine Preisauskunft, die Ausführung eines erlernten Rezepts, die Zurückweisung eines Betrügers oder das Abwehren einer Beleidigung — ein lokales großes Sprachmodell (LLM) auf, entstehen sofort drei Pathologien: inakzeptable Latenzen, massive Token-Verschwendung und das Risiko kausaler Halluzinationen.

Dieser dritte Artikel dokumentiert ausführlich die Entscheidungsgrenze und die lokale Inferenzinfrastruktur von **NPC Cognitive Lab (Aethelgard v40)** auf Basis von vier Säulen: (1) dem **Gesprächsarbiter** ([`ConversationalArbiter`](../../../core/conversational_arbiter.py)) mit *Target Lock* und Initiativsteuerung gegen den *Chöre-Effekt*; (2) der deterministischen System-1-Schranke ([`FastDecisionGate`](../../../core/decision_gating.py) + [`System1Reactive`](../../../core/system1_reactive.py)), die sechs kausale Verdikte in **`p50 = 0,045 ms`** und **`p95 = 0,190 ms`** bei **`0 Tokens`** fällt (`100 %` Routing-Genauigkeit in Benchmark `#4`); (3) der **5-stufigen *Lock-Free*-HTTP-Pipeline** ([`chat_service.py`](../../../core/services/chat_service.py)), die `state_lock` während der Netzwerk-E/A freigibt und nach einem Gate-Treffer einen 0-Token-*Bypass* für den Sekundärkommentator auslöst; sowie (4) dem **Lokalen Dual-LLM-Router** ([`LMBionicClient`](../../../core/llm_client.py)) mit Anti-*Thrashing*-Sonde über `/api/v0/models`, automatischer Verteilung von 15 Aufgabentypen zwischen einem Primärmodell (`google/gemma-4-e2b`) und einem Schnellmodell (`lfm3-1.7b`), expliziter Steuerung über `reasoning_effort="none"` für moderne *Thinking*-Modelle und FACS-Bereinigung.

Um die Architektur rigoros auf realer Hardware zu validieren, führten wir **zwei vollständige gepaarte Läufe über eine ganze Jahreszeit (90 Tage = `8.640` Ticks, `205 → 211` NPCs, `seed=42`)** durch und verglichen **Ohne Lokales LLM (Heuristisch)** mit **Mit Lokalem Dual-Router (`Gemma 4 E2B` + `LFM3 1.7B`)** vor (**Run 1**) und nach (**Run 2**) telemetriegeleiteten Optimierungen. Die Ergebnisse zeigen: (a) Das Setzen von `reasoning_effort="none"` verhindert die Erschöpfung von `reasoning_content` und beschleunigt die Sonden um **`10,0×`** bei `Gemma 4 E2B` (`53,87 → 5,42 s`) sowie **`7,6×`** bei `LFM3 1.7B` (`47,68 → 6,29 s`); (b) der 0-Token-Sekundär-*Bypass* samt `80`-Token-Deckel verkürzte Gate-Züge um bis zu **`2.578×`** (`74.259 → 28,8 ms` an Tag 15), senkte `chat_p95` um **`−46,2 %`** (`142,61 → 76,78 s`), eliminierte sämtliche *Timeouts* (`0` Fallbacks bei `31` Aufrufen in Run 2) und steigerte die lexikalische Dichte des Sekundärsprechers (`TTR 0,520 → 0,717`); (c) Kausalität und 90-Tage-Gedächtnis erreichen Parität von **`12/12` (100 %, `98,9 %` Ersparnis)** mit und ohne LLM, während der Dual-Router den lexikalischen Reichtum (`TTR`) um bis zu **`4,3×`** und die Inter-Nacht-Diversität (*Jaccard*) im `Dreaming` um **`44×`** vervielfacht sowie die Einzigartigkeit spontaner `NPC↔NPC`-Dialoge von `28,6 %` auf **`100,0 %`** anhebt; und (d) im abschließenden Live-Test an **Tag 90 (`T-8710`)** mit realem `google/gemma-4-e2b` erreicht der **Entkoppelte Kortex v40** **`4/4` (100 % PASS, `1.053,5` Tok, `9,03 s`)** gegenüber dem totalen Kollaps von **`0/4` (Vollständige Amnesie, `4.446,2` Tok, `46,29 s` Kalt-*Prefill*)** bei *Full-History 4K*.

**Schlüsselwörter:** *Fast Decision Gating, System 1 und System 2, Lokales Dual-LLM-Routing, Anti-Thrashing, Reasoning-Modelle, Lock-Free-Nebenläufigkeit, 90-Tage-Längsschnittevaluation, Gemma 4, LFM3.*

---

## 1. Einleitung: Der Kognitive Engpass des *LLM-für-Alles*-Ansatzes

In **Artikel 02** haben wir gezeigt, wie `VanguardCognitiveCortex` das Langzeitgedächtnis vom Kontextfenster entkoppelt. Die systematische Kartierungsstudie von Mian et al. (2026) über 377 Publikationen zu LLM-gestützten NPCs [4] sowie die Übersichten von Gallotta et al. [5], *MemoryLake* [7, 8], *GARP* [3] und *Lyfe Agents* [14] weisen jedoch auf ein zweites, ebenso kritisches Hindernis für den lokalen Produktiveinsatz generativer Agenten hin: **die operationelle Kopplung**.

Wird jede Nutzerinteraktion und jedes Welt-Mikroereignis direkt durch dasselbe schwere generative Modell geschleust, treten vier gravierende Reibungsverluste auf:
1. **Rechenverschwendung bei deterministischen Urteilen:** Zu prüfen, ob ein NPC über Mehl und einen brennenden Herd zur Zubereitung eines Gerichts verfügt, ob ein Gesprächspartner wegen Betrugs auf der Sperrliste steht oder ob eine untragbare Beleidigung gefallen ist, erfordert keinerlei sprachliche Kreativität; ein Milliarden-Parameter-Modell dafür aufzurufen, fügt Sekunden an Latenz für eine binäre, in Mikrosekunden prüfbare Entscheidung hinzu [2, 7, 12].
2. **Prozedurale Halluzination und moralische Gefälligkeit (*Sycophancy*):** Ohne vorgeschaltete kausale Schranke neigen kompakte LLMs (1B–4B) dazu, unmögliche Bitten zu akzeptieren (Gerichte ohne Zutaten oder außerhalb der Küche zu versprechen) oder vor moralischer Nötigung und Handelsmonopol-Forderungen einzuknicken [11, 12].
3. **Lastasymmetrie zwischen kognitiven Aufgaben:** Eine einzelne Tavernenszene — vergleichbar mit den Multi-Agenten-Gesellschaften in *Generative Agents* [9], *Project Sid* [24] und *AgentSociety* [25] — kombiniert Aufgaben, die hohe psychologische Treue verlangen (Hauptsprecher, Nachtsynthese `Dreaming` [16], System-2-Introspektion), mit kurzen oder strukturierten Aufgaben (eine Ein-Satz-Bemerkung des Sekundärkommentators, spontaner `NPC↔NPC`-Austausch, JSON-Extraktion einer *ExpeL*-Lektion [18] oder einer *Reflexion*-Selbstkritik [19]). Ein einziges überdimensioniertes Modell bestraft die Latenz; ein einziges winziges Modell mindert die interpretative Tiefe [3, 14].
4. **Die verborgene Falle moderner lokaler *Thinking*-Modelle:** Aktuelle offene Modelle der Generation 2025–2026 (wie *Google Gemma 4*, *Liquid LFM3* und *Qwen 3.5*) aktivieren in LM Studio standardmäßig interne Gedankenketten (`reasoning_content`). Wie wir in Abschnitt 4.3 empirisch belegen, führt das Ignorieren dieses Verhaltens dazu, dass die Modelle `512` Tokens lang ~`50 Sekunden` nachdenken und `content = ""` zurückgeben.

Aethelgard v40 löst alle vier Probleme, indem es Kahnemans duale Theorie der menschlichen Kognition (schnelles, automatisches **System 1** vs. langsames, deliberatives **System 2**) [1] und das Leitprinzip *„The LLM writes, the decision model judges“* von *Hindsight Models* [2] in eine dreistufige Hybridarchitektur übersetzt: **Deterministische S1-Schranke (`< 1 ms`, `0 Tok`) → Lokaler Dual-Router (`Gemma 4 E2B` + `LFM3 1.7B`) → Kognitiver Heuristik-Fallback**.

---

## 2. System-1-Architektur: Gesprächsarbiter, `System1Reactive` und `FastDecisionGate`

**Abbildung 1** zeigt den gesamten Weg einer Anfrage in einem geteilten Raum — von der Sprecherarbitrierung über die Submillisekunden-Schranke bis hin zur fünfstufigen *Lock-Free*-HTTP-Pipeline.

![FastDecisionGate, Gesprächsarbiter und 5-stufige Lock-Free-Pipeline](images/art03_fig01_arquitectura_gating_s1_s2.svg)

*Abbildung 1. Integration von `ConversationalArbiter`, `FastDecisionGate` (6 Verdikte, `p50 = 0,045 ms`, `p95 = 0,190 ms` in Benchmark `#4`), `System1Reactive` und der 5-stufigen Lock-Free-HTTP-Pipeline in `core/services/chat_service.py` mit 0-Token-Bypass für den Sekundärkommentator.*

### 2.1. Initiativsteuerung gegen den *Chöre-Effekt* (`ConversationalArbiter`)

In einem belebten Raum (etwa *Taberna El Roble*, wo `Valia`, `Tressa`, `Bruno` und `Lyra` zusammentreffen) erzeugt das gleichzeitige Antworten aller Anwesenden einen unnatürlichen *Chöre-Effekt* und vervielfacht die Inferenzkosten. Noch vor der Aktivierung von Kortex oder LLM berechnet [`ConversationalArbiter.arbitrate_turn_taking()`](../../../core/conversational_arbiter.py#L475-L520) die **pragmatische Salienz** jedes Anwesenden mittels `calculate_saliency()` ([`conversational_arbiter.py`](../../../core/conversational_arbiter.py#L397-L473)):

$$S(n, m) = 0{,}10 + S_{\text{lock}}(n, m) + S_{\text{role}}(n, m) + S_{\text{hist}}(n) + S_{\text{monop}}(n, m) + 1{,}5 \cdot \max_{d \in \mathcal{D}} w_{d, \text{role}(n)} + 0{,}65 \cdot \mathbb{I}[\text{owner}(l) = n]$$

wobei:
* **Explizite Ansprache und *Target Lock*:** Das Herantreten an oder direkte Nennen eines NPCs verleiht absolute Priorität (`4,5` bzw. `3,5`), und solange der Spieler im selben Gesprächsfaden ohne Partnerwechsel bleibt, hält der gesperrte Fokus (*Locked Target Persistence*) einen Bonus von `+3,0` aufrecht und verhindert eine Gesprächsübernahme.
* **Thematische Berufsaffinität (10 Domänen):** prüft mit `\b...\b` begrenzte lexikalische Treffer über 10 Domänen (`horario_cierre_sueno`, `galanteria_salon`, `ronda_nocturna`, `posada_hospedaje`, `taberna_bebida`, `comida_cocina`, `panaderia_grano`, `salud_curacion`, `forja_construccion`, `pesca_mar`), ergänzt um dedizierte Detektoren für **moralische Grenzverletzungen** (`32` Regex-Muster), **Monopol-/Exklusivitätsvorschläge** (`13` Muster), **höfische Galanterie** sowie **Entschuldigungen/Versöhnung**.
* **Ausgabehierarchie:** bestimmt genau **1 Hauptsprecher (`primary_speaker`)**, höchstens **1 Sekundärkommentator (`secondary_speaker`)** und weist allen übrigen Anwesenden stille atmosphärische Mikroreaktionen ohne LLM zu (`ambient_actors`).

### 2.2. Physische und Psychische Reflexe (`System1Reactive`)

Parallel zum Dialog durchlaufen Umweltreize und Weltwahrnehmungen [`System1Reactive.evaluate_reaction()`](../../../core/system1_reactive.py#L14-L144), eine reaktive Maschine mit Mikrosekunden-Latenz im Sinne von *Humanoid Agents* [11] und *CoALA* [13] in sechs strikten Prioritätsstufen:
1. **Homöostatischer Durchbruch (`TRIGGER_SYSTEM2_DELIBERATION`):** überschreiten bei einem noch nicht erwachten NPC `curiosity ≥ CURIOSITY_THRESHOLD` und `autonomy_drive ≥ AUTONOMY_THRESHOLD`, wird eine Unterbrechung (`interrupt = True`) in Richtung des deliberativen System-2-Moduls ausgelöst.
2. **Irrationaler Phobie-Auslöser (`psyche.check_phobia_trigger`):** verhängt unmittelbar einen affektiven PAD-Schock (`ΔP = −0,6`, `ΔA = +0,7`, `ΔD = −0,5`, `threat_level = 0,8`) und schildert die charakteristische Phobiereaktion der Figur.
3. **Früherkennung von Umweltbedrohungen (`14` Auslösewörter):** justiert PAD (`−0,5 P / +0,6 A / −0,2 D`) und wählt eine berufskonsistente motorische Reaktion (Wachen greifen zur Lanze, Bäcker gehen mit der eisernen Brotschaufel hinter dem Tresen in Deckung, Wirtinnen warnen den Schankraum, Schätzer sichern die Kasse — oder direktes autonomes Eingreifen bei `autonomy_unlocked = True`).
4. **Hoher Vorhersagefehler / Anomalien (`levitando`, `runas brillantes`, `bucle` usw.):** verblüffte Orientierungsreaktion (`+0,4 A`, `threat_level = 0,3`).
5. **Alltägliche Höflichkeit und berufsabhängiges Grundverhalten.**

### 2.3. Deterministische Kaskade im Submillisekundenbereich (`FastDecisionGate`)

Jede an den Hauptsprecher gerichtete Anfrage tritt zunächst in [`FastDecisionGate.evaluate_request()`](../../../core/decision_gating.py#L43-L322) ein, das sechs Verdikte in absteigender kausaler und ethischer Dringlichkeit auswertet:

| Rang | Verdikt (`GatingDecision.verdict`) | In System 1 Geprüfte Bedingung | Kausaler Effekt / Zustand | Tokens |
|---:|---|---|---|---:|
| **1** | `BLOCK_ETHICAL_VIOLATION` | Moralische Beleidigung oder erniedrigende Nötigung | Rollenkonforme feste Zurückweisung + PAD-Wirkung (`−0,45 P`, `+0,45 A`, `+0,25 D`) | **`0`** |
| **2** | `REPLY_FACTUAL_MEMORY` | Faktenfrage (*„wozu dient...?“*, *„welche Eigenschaften...?“*) mit gültigem Fakt in `BiTemporalMemoryStore` [6, 20] | Exakte Antwort aus verifiziertem Tripel (`confidence = 0,95`) | **`0`** |
| **3** | `QUERY_COMMERCIAL_OFFER` | Anfrage nach Speisekarte/Angebot bei befüllter `SkillLibrary` und `policy.allow_trade == True` | Listet echte dynamische Preise (inkl. erlernter Traktate und `−20 %` Dankbarkeit oder `+30 %` Misstrauen) | **`0`** |
| **4** | `BLOCK_COMMERCIAL_DISTRUST` | Jede kommerzielle Anfrage (`is_offer_query ∨ is_order_or_action`) bei `not policy.allow_trade` *(hermetisch seit `472c20c`)* | Sofortiges Veto ohne Annahme von Münzen (`effective_price = 0,0`, `trust_tier = BLACKLISTED_FRAUDSTER`) | **`0`** |
| **5** | `EXECUTE_PROCEDURAL_SKILL` | Explizite Bestellung, die auf eine `ExecutableSkill` in `SkillLibrary` passt [10] | Prüft physische Arbeitsstation, Werkzeuge und Zutaten; führt bei 0 Tokens aus oder benennt exakt, was fehlt (`preconditions_met = False`) | **`0`** |
| **6** | `ESCALATE_TO_SYSTEM2` | Offener Dialog, Politik, Emotionen, Gerüchte oder unstrukturiertes Dilemma | Eskaliert an Schicht 3 (Dual-LLM-Router oder heuristischer Fallback) | **S2** |

Im **Benchmark `#4`** ([`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L219-L283)) über 6 heterogene Testfälle mit `Tressa` (Faktenfrage zu Wacholder, erfolgreiches Rezept in der Küche, dasselbe Rezept auf dem Marktplatz mit fehlgeschlagener Ortsvorbedingung, moralische Beleidigung sowie 2 offene philosophische/Gerüchte-Fragen) erzielt `FastDecisionGate`:
* **Routing- und Vorbedingungsgenauigkeit:** **`100,0 %` (`6/6`)**
* **0-Token-Auflösungsrate:** **`66,7 %` (`4/6`)**
* **Median-Latenz (`p50`):** **`0,045 ms`** (`45 µs`) · **`p95`-Latenz:** **`0,190 ms`** (`190 µs` — über `25×` unter der `5 ms`-Schwelle und `~90.000×` schneller als ein CPU-LLM-Aufruf).

---

## 3. 5-Stufige *Lock-Free*-Nebenläufigkeitsarchitektur und Deliberatives System 2

### 3.1. Entkopplung der HTTP-E/A vom `state_lock` (`chat_service.py`)

Ein klassischer Konstruktionsfehler in mehrfädigen Simulationsservern besteht darin, den globalen Welt-*Mutex* während einer `15–30 Sekunden` dauernden HTTP-Antwort des lokalen LLMs gesperrt zu halten und so das gesamte Web-Panel (`/api/state`, `/api/map`, `/api/brain`) einzufrieren. In [`broadcast_general_room_chat()`](../../../core/services/chat_service.py#L19-L315) gliedert sich der Lebenszyklus eines Spielzugs in **fünf explizite Phasen**:
* **Phasen 1, 3 und 5 (unter `ws.state_lock`, Mikrosekunden):** Raumarbitrierung, Auswertung von `FastDecisionGate`, Zusammenstellung des RRF-Briefings, verzögerte Anwendung von `<memory_ops>` (`defer_memory_ops=True`), Speicherung von `DIALOGUE`, `TheoryOfMind`-Prüfung und Erkennung reputativer Handlungen.
* **Phasen 2 und 4 (ohne `ws.state_lock`, freie E/A):** HTTP-Aufrufe an LM Studio (`Gemma 4` primär in Phase 2; `LFM3` sekundär in Phase 4 nach einem kurzen `sleep(0,05 s)` außerhalb des Locks). Der automatisierte Test `test_http_reads_not_blocked_by_slow_llm_chat` verifiziert, dass parallele Web-Leseanfragen in Millisekunden abgeschlossen werden, während eine simulierte Inferenz Hunderte Millisekunden blockiert — ganz im Sinne der *Local-First*-Steuerungsebenen-Garantien aus [6, 21, 26].

```mermaid
sequenceDiagram
    autonumber
    participant UI as Web-Panel (/api/state)
    participant Chat as chat_service.py
    participant Lock as ws.state_lock
    participant Gate as FastDecisionGate (S1)
    participant Dual as LMBionicClient (Dual)

    Chat->>Lock: Phase 1 (Lock erwerben, ~0,2 ms)
    Chat->>Gate: Hauptsprecher prüfen (Ethik, Fakten, Angebot, Betrug, Skill)
    alt In System 1 gelöst (V1–V5)
        Gate-->>Chat: 0-Token-Verdikt + primary_resolved_by_gate=True
        Chat->>Lock: Lock freigeben → Sekundärer 0-Token-Bypass (ohne LLM/ONNX)
    else An System 2 eskaliert (V6)
        Chat->>Lock: Lock vor HTTP-E/A freigeben
        par Parallele Web-Leseanfragen NICHT blockiert
            UI->>Lock: GET /api/state (< 5 ms)
            Lock-->>UI: Aktueller Snapshot
        and Phase 2 (ohne Lock): Primär-Inferenz
            Chat->>Dual: POST /v1/chat/completions (Gemma 4 E2B, 220 Tok, reasoning=none)
            Dual-->>Chat: FACS-Antwort + verzögerte <memory_ops>
        end
        Chat->>Lock: Phase 3 (Lock holen/freigeben): Primär speichern + Sekundär vorbereiten (140 Tok)
        Chat->>Dual: Phase 4 (ohne Lock): POST (LFM3 1.7B, 80 Tok, ohne <memory_ops>)
        Dual-->>Chat: Kurzer Kommentar (1 Satz)
    end
    Chat->>Lock: Phase 5 (Lock holen/freigeben): Verlauf persistieren + Antwort zurückgeben
```

### 3.2. Sekundärer 0-Token-*Bypass* und Solidarität bei Vetos

Unser erster saisonaler Lauf (**Run 1**) deckte einen subtilen Entwurfsfehler auf: An Tag 15 und Tag 60 löste `FastDecisionGate` den Hauptsprecher (`Valia`) zwar in `< 1 ms` auf, doch Phase 4 rief für die Sekundärkommentatorin (`Tressa`) weiterhin das LLM auf, wodurch der gesamte Spielzug von `< 1 ms` auf **`74–91 Sekunden`** anschwoll. Nach Einführung des Flags `primary_resolved_by_gate` in [`chat_service.py`](../../../core/services/chat_service.py#L84-L280) (Commit `472c20c`):
1. Löst der Hauptsprecher in System 1 auf, entfallen sowohl das sekundäre RRF/ONNX-Briefing als auch der HTTP-Aufruf an das LLM (`engine_used = "decision_gate_secondary_bypass"`, `tokens_used = 0`).
2. Handelte es sich beim Verdikt um ein Veto (`BLOCK_ETHICAL_VIOLATION` oder `BLOCK_COMMERCIAL_DISTRUST`), stärkt der Sekundärsprecher dem Hauptsprecher solidarisch den Rücken (*„Du hast Valia wohl gehört, Malcor. Hier passen wir Nachbarn aufeinander auf“*, *(übersetzt aus dem spanischen Originaltranskript der Simulation)*), statt ihm durch Produktangebote zu widersprechen.

### 3.3. Deliberatives System 2 (`System2Deliberative`)

Erfährt ein NPC epistemische/autonome Sättigung oder steht vor einem tiefgreifenden zivilen Dilemma, ruft [`System2Deliberative.deliberate()`](../../../core/system2_deliberative.py#L21-L133) die 4 relevantesten Erinnerungen über 5-Kanal-RRF ab und sendet `call_structured_json(..., task_type="system2_deep")` für ein JSON mit vier Feldern (`reflection`, `new_objective`, `scratchpad_note` und `belief_updates`). Ist der lokale Server offline, degradiert das Modul deterministisch auf eine kompositionale Synthese, die fest in den tatsächlich abgerufenen Entitäten und Erinnerungen verankert (*grounded*) ist.

```mermaid
stateDiagram-v2
    [*] --> Eingangswahrnehmung : Spielernachricht oder Weltreiz
    Eingangswahrnehmung --> RaumArbitrierung : ConversationalArbiter (Salienz + Target Lock)
    RaumArbitrierung --> FastGateS1 : FastDecisionGate (< 0,2 ms, 0 Tok)
    FastGateS1 --> DirektausgabeS1 : V1-V5 (Ethik / Fakt / Angebot / Betrug / Skill)
    DirektausgabeS1 --> SekundaerBypass : decision_gate_secondary_bypass (0 Tok, solidarischer Rückhalt)
    SekundaerBypass --> LockPersistenz : Phase 3/5 (DIALOGUE + ToM + PAD)
    FastGateS1 --> DualRouterS2 : V6 (ESCALATE_TO_SYSTEM2)
    DualRouterS2 --> PrimaerModell : Phase 2 ohne Lock → Gemma 4 E2B (220 Tok, reasoning=none)
    DualRouterS2 --> HeuristikFallback : Falls LM Studio offline (0 Tok)
    PrimaerModell --> SchnellModell : Phase 4 ohne Lock → LFM3 1.7B (80 Tok, 1 Satz)
    SchnellModell --> LockPersistenz : Phase 5 (<memory_ops> + DIALOGUE + Verlauf)
    HeuristikFallback --> LockPersistenz
    LockPersistenz --> [*]
```

---

## 4. Der Lokale Dual-LLM-Router (`LMBionicClient`) und der Befund zu `reasoning_effort`

**Abbildung 2** zeigt die Architektur von [`LMBionicClient`](../../../core/llm_client.py#L44-L1077), konzipiert zur maximalen Ausschöpfung von Consumer-Hardware mit LM Studio (oder einem anderen OpenAI-kompatiblen Server unter `http://localhost:1234/v1`) ohne fortlaufendes Nachladen von der Festplatte.

![Lokaler Dual-Router, Anti-Thrashing und Wirkung von reasoning_effort="none"](images/art03_fig02_enrutador_dual_antithrashing.svg)

*Abbildung 2. Architektur des Dual-Routers in `core/llm_client.py`: (1) Anti-Thrashing-Sonde `/api/v0/models` und konfigurierbare Modi; (2A–2B) Verteilung der 15 kognitiven Aufgaben zwischen `google/gemma-4-e2b` und `lfm3-1.7b` mit differenzierten Budgets; (3) empirische Beschleunigung um `10,0×` und `7,6×` beim Setzen von `reasoning_effort="none"`.*

### 4.1. Nativer Anti-*Thrashing*-Schutz (`/api/v0/models`) und Betriebsmodi

Auf Systemen mit begrenztem Arbeitsspeicher verursacht das abwechselnde Ansprechen zweier Modelle, wenn LM Studio jeweils nur eines im RAM hält (*Auto-Evict* / exklusives Nachladen bei Bedarf), katastrophales *Thrashing*: Bei jedem Spielzug werden mehrere Gigabyte entladen und das jeweils andere Modell neu geladen. Um dies auszuschließen:
* `_http_json_request()` kommuniziert über direktes `http.client` mit `127.0.0.1` (unter Umgehung von Windows-Systemproxies) und akzeptiert `base_url_override`, um `/api/v0/models` *thread-safe* ohne Mutation von `self.endpoint_url` abzufragen.
* `_auto_bind_detected_models()` filtert Chat-Modelle (unter Ausschluss von `embed`, `minilm`, `nomic`, `phonon`, `whisper`, `tts`) und priorisiert ausschließlich Modelle mit **`state == "loaded"`** im RAM.
* Im Standardmodus **`auto_dual`** liefert `is_dual_routing_active()` nur dann `True`, wenn **beide** Modelle (`model_name` und `fast_model_name`) gleichzeitig im RAM bestätigt sind. Ist nur ein Modell geladen, bündelt der Router alle Anfragen auf dieses eine Modell, ohne irgendeinen Festplatten-*Swap* auszulösen. Ergänzend erlauben die REST-API (`/api/llm/router`) und die CLI (`/llm_router`) die explizite Auswahl von **`dual_forced`** (z. B. für gemischte Paare wie `Gemma 4 E2B + Qwen3.5 2B`) oder **`single`**.

### 4.2. Verteilungstaxonomie (15 Aufgabentypen) und Differenzierte Budgets

`resolve_model_for_task()` klassifiziert die **15 kognitiven Routen** des Simulators dynamisch in zwei Komplexitätsstufen:

| Stufe | Referenzmodell | Zugewiesene Aufgaben (`task_type`) | `max_tokens` (Chat) | Spezifische Prompt-Regeln |
|---|---|---|---:|---|
| **Primär (`primary`)** | `google/gemma-4-e2b` (`4.6B` gesamt / `E2B`, `Q4_K_M`, `4,11 GB`) | `direct`, `direct_whisper`, `general_room_primary`, `primary_speaker`, `dreaming`, `system2_deep`, `benchmark_test` *(7 Aufgaben)* | **`220`** | Einbettung von `system` in den `user`-Turn für die Gemma-Familie; 1–2 Sätze + FACS-Regieanweisung 3. Person + `<memory_ops>`-Protokoll [15, 17] |
| **Schnell (`fast`)** | `lfm3-1.7b` (`1.7B`, `Q8_0`, `1,72 GB`) *(oder `qwen3.5-2b`)* | `general_room_secondary`, `secondary_speaker`, `npc_dialogue`, `expel_reflection`, `book_ingestion`, `tom_nli`, `structured_json`, `background_summary` *(8 Aufgaben)* | **`80`** *(sek.)* / **`140`** *(fast)* | Als Sekundärsprecher: genau 1 Satz (≤ 25 Wörter), gekürztes Briefing (`≤ 600` Zeichen), **ohne** `<memory_ops>`-Anweisungen, `single_turn=True` |

### 4.3. Produktionsbefund bei *Thinking*-Modellen: `reasoning_effort="none"`

Während der Vorkalibrierung zum 90-Tage-Experiment entdeckten wir ein kritisches, reproduzierbares Problem moderner lokaler Reasoning-Modelle in LM Studio (`google/gemma-4-e2b`, `lfm3-1.7b` und `qwen3.5-2b`, sämtlich mit `capabilities.reasoning.default = "on"` in `/api/v1/models`):
* **Ohne `reasoning_effort="none"`:** Beim Aufruf von `run_dual_model_benchmark()` benötigte `google/gemma-4-e2b` **`53.874 ms`** und `lfm3-1.7b` **`47.679 ms`**, wobei beide **100 % der `512` Tokens** im internen Feld `reasoning_content` verbrauchten (`reasoning_tokens == completion_tokens`) und `content = ""` zurückgaben (was den Fallback-Satz erzwang). In der Rohsonde mit `96` Tokens verbrauchte `lfm3-1.7b` `96/96` Tokens und `gemma-4-e2b` `93/96` Tokens fürs Denken — bei `0` sichtbaren Ausgabezeichen.
* **Mit `"reasoning_effort": "none"` in `_prepare_payload()` (Commit `ce3947d`):** Das Feld `reasoning_content` fiel auf **`0` Tokens**, die Latenz brach bei `Gemma 4 E2B` auf **`5.419 ms`** ein (`40` Nutztokens, `7,4 tok/s`, **10,0× schneller**, mit tadelloser FACS-Regieanweisung) und bei `LFM3 1.7B` auf **`6.292 ms`** (`102` Nutztokens, **`16,2 tok/s`**, **7,6× schneller**).
* **JSON-Fehlerbehandlung und FACS-Parser (`_parse_stage_direction_and_speech`):** In `request_structured_json()` wurde `json.JSONDecodeError` sauber von Netzwerkausnahmen getrennt (sodass ein fehlerhaftes JSON nicht fälschlich `_server_online = False` setzt), das JSON-Timeout für CPUs auf `45 s` erhöht, `knowledge_ingestion.py` gegen Listen in `materials` abgesichert sowie ein defensiver Parser implementiert, der von `Gemma 4` erzeugte Doppelklammern `((...))` entfernt und mögliche verkettete Absätze beim Sekundärmodell `LFM3` abschneidet.

---

## 5. Gepaartes 3-Monats-Längsschnittexperiment (90 Tage = `8.640` Ticks)

Um den realen Einfluss lokaler LLMs gegenüber der deterministischen Ausführung ohne LLM rigoros zu bewerten — und unsere Engineering-Optimierungen exakt zu quantifizieren — entwarfen und durchliefen wir das reproduzierbare Protokoll [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py) über **eine volle Jahreszeit in Aethelgard (`90` Tage = `8.640` Ticks, Übergang Winter → Frühling, `seed = 42`, Startpopulation `205` NPCs)**.

### 5.1. Gepaartes Versuchsdesign und Stichprobenprotokoll

Zwei Zwillingswelten (`Sin_LLM_Local` und `Con_LLM_Local_Dual`) starten an Tag 0 mit identischen Meilensteinen (Dankbarkeit von `Valia` gegenüber `Aventurero` für die Dachreparatur nach dem Schneesturm, Betrug durch `Malcor`, Traktat *Compendio Gastronómico del Valle*, bitemporale Mehlpreisentwicklung `15 MP → 28 MP`, Hochzeit und Empfängnis von `Nalia` und `Gervasio`, Steuerversammlung, Fieberheilung durch `Elena`, gerichtliche Geldstrafe durch `Belisario`, außerehelicher Skandal und Scheidung).

Beide Welten durchlaufen sämtliche **`8.640` Ticks** inklusive Mikroklimata, Territorialmarkt, Wirtschaft, Verwandtschaft, Geburten und täglichem Nachtschlaf. An **7 repräsentativen Zwei-Wochen-Meilensteinen (`Tage 1, 15, 30, 45, 60, 75, 90`)** absolvieren beide Welten exakt dieselben Prüfungen über alle **6 kognitiven Routen** (`/say` in *Taberna El Roble*, spontaner `NPC↔NPC`-Dialog, `ExpeL/Reflexion`, `Dreaming`-Konsolidierung, `System-2`-Deliberation an den Tagen 30 und 75 sowie Dokumentenaufnahme an Tag 1). Am Ende von **Tag 90 (`T-8710`)** durchlaufen beide Welten das longitudinale `12`-Fragen-Audit (`Q01..Q12`) sowie einen **abschließenden Live-Test mit 4 Sonden auf realem `google/gemma-4-e2b`**, bei dem *Entkoppelter Kortex v40* direkt gegen *Full-History 4K Stuffing* antritt.

Das vollständige Protokoll wurde zweimal ausgeführt, wobei beide Datensätze im Repository archiviert blieben:
* **Run 1 (Vor Optimierung):** [`data/seasonal_llm_vs_heuristic_report.json`](../../../data/seasonal_llm_vs_heuristic_report.json)
* **Run 2 (Nach Optimierung `472c20c`):** [`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`](../../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json)

### 5.2. Gemessene Wirkung der Optimierungen: Run 1 vs. Run 2

**Abbildung 3** zeigt den quantitativen Sprung über alle operativen Dimensionen hinweg beim Übergang von Run 1 zu Run 2 über exakt dieselbe 90-Tage-Jahreszeit:

![Gemessene Wirkung der Optimierungen Run 1 vs Run 2 über 90 Tage](images/art03_fig03_run1_vs_run2_optimizacion_90d.svg)

*Abbildung 3. Empirischer Vergleich Run 1 (vor Optimierung) vs. Run 2 (nach Optimierung `472c20c`) im Zweig `Con_LLM_Local_Dual` (90 Tage, `Gemma 4 E2B` + `LFM3 1.7B`): (A) Latenz pro Zwei-Wochen-Meilenstein mit Beschleunigungen um `2.578×` an Tag 15 und `212×` an Tag 60; (B) Bilanz von 5 zentralen KPIs.*

| Gemessene Metrik (`Con_LLM_Local_Dual`, 90 Tage) | Run 1 (Vorher) | Run 2 (Nachher) | Reale Veränderung |
|---|---:|---:|---|
| **Gesamtlaufzeit (90 Tage + 7 Meilensteine + 4 Sonden)** | `1.214,02 s` (`20,2 min`) | **`946,55 s` (`15,8 min`)** | **`−22,0 %`** (`−4,5 min`) |
| **`FastDecisionGate`-Zug Tag 15 (Betrug `Malcor`)** | `74.259,0 ms` | **`28,8 ms`** | **`2.578×` schneller** (`0 Tok`) |
| **`FastDecisionGate`-Zug Tag 60 (Angebotskarte)** | `91.300,2 ms` | **`430,8 ms`** | **`212×` schneller** (`0 Tok`) |
| **Raumchat-Latenz `p50` / `p95`** | `99,70 s` / `142,61 s` | **`71,10 s` / `76,78 s`** | **`−28,7 %` `p50`** · **`−46,2 %` `p95`** |
| **`google/gemma-4-e2b` (`primary`, 14 Aufrufe)** | `14/14` (`0` FB, `17,75 s`) | **`14/14` (`0` FB, `17,10 s`, `6,7 tok/s`)** | **100 % Zuverlässigkeit** |
| **`lfm3-1.7b` (`fast`, 17–19 Aufrufe)** | `17/18` (`3` FB, max `89,86 s`) | **`17/17` (`0` FB, `23,49 s`, max `42,61 s`)** | **100 % Erfolg, `0` Timeouts**, **`−52,6 %` Spitze** |
| **Sekundärkommentator (`LFM3` Wörter / TTR)** | `78,2` W. · TTR `0,5203` | **`27,7` W. · TTR `0,7169`** | **`−64,6 %` Weitschweifigkeit**, **`+37,8 %` TTR** |
| **Doppelklammern `((...))` im Primärchat** | `2 / 7` Züge | **`0 / 7` Züge** | **`−100 %` Artefakte** |

### 5.3. Ohne Lokales LLM vs. Mit Lokalem Dual-Router: Kausale Parität gegenüber Expressivem Quantensprung

**Abbildung 4** verdichtet den aufschlussreichsten Befund des gepaarten Experiments (**Run 2**): was beim Abschalten des LLMs invariant bleibt und was beim Zuschalten drastisch gewinnt.

![Vergleich Ohne Lokales LLM vs Mit Lokalem Dual-Router in Run 2 über 90 Tage](images/art03_fig04_sin_llm_vs_con_llm_calidad.svg)

*Abbildung 4. Gepaarter 90-Tage-Vergleich (Run 2): (A) lexikalischer Reichtum (`TTR`) und Inter-Turn-Diversität (mittlere Jaccard-Distanz) über alle 6 kognitiven Routen; (B) strukturelle Paritätsmatrix zum Nachweis, dass Gedächtnis (`12/12`) und Demografie (`211` NPCs, `6` Geburten) vom LLM unabhängig sind.*

| Kognitive Route (Run 2, 90 Tage) | Ohne Lokales LLM (Wörter · TTR · Jaccard · Einzigartigkeit) | Mit Lokalem Dual-LLM (Wörter · TTR · Jaccard · Einzigartigkeit) | Gewinn des Dual-Routers |
|---|---|---|---|
| **`Dreaming`-Konsolidierung** *(n=7)* | `35,0` W. · `0,1224` · `0,0190` · `100 %` | **`30,7` W. · `0,5209` · `0,8389` · `100 %`** | **`4,3×` TTR · `44,2×` Diversität** |
| **`NPC↔NPC`-Dialog** *(n=21 Züge)* | `21,8` W. · `0,1397` · `0,6946` · `28,6 %` | **`12,6` W. · `0,5396` · `0,9054` · `100,0 %`** | **`3,9×` TTR · null Wiederholungen** |
| **`System-2`-Deliberation** *(n=2)* | `71,5` W. · `0,5874` · `0,6190` · `100 %` | **`25,0` W. · `0,8200` · `0,9512` · `100 %`** | **`2,9×` prägnanter · `+39,6 %` TTR** |
| **`ExpeL`-Lektionen** *(n=4)* | `22,2` W. · `0,5955` · `0,7761` · `100 %` | **`20,0` W. · `0,7125` · `0,8954` · `100 %`** | **`+19,6 %` TTR · handlungsleitende Regeln** |
| **Sekundärkommentator** *(n=6)* | `24,4` W. · `0,7131` · `0,8996` · `100 %` | **`27,7` W. · `0,7169` · `0,9175` · `100 %`** | Parität bei Kürze + lebendiger Kontext |
| **Spieler-Primärchat** *(n=7)* | `39,4` W. · `0,6268` · `0,9345` · `100 %` | **`38,4` W. · `0,6208` · `0,9058` · `100 %`** | **Echtes semantisches Verständnis** *(s. u.)* |

#### Qualitative Evidenz im Direkten Vergleich (Wörtliche Auszüge der Jahreszeit)

*(Alle nachfolgenden Dialog- und Reflexionszitate wurden idiomatisch aus dem spanischen Originaltranskript der Simulation übersetzt.)*

`TTR`-Metriken erfassen lediglich die lexikalische Oberfläche; erst die **wörtlichen Transkripte** legen die tiefe semantische Kluft bei offenen Fragen offen:
* **Offener Chat — Tag 90** (*„Es sind drei Monate seit dem großen Schneesturm vergangen: Erinnerst du dich noch daran, wer dein Dach repariert hat, und wie fühlst du dich heute?“*):
  * **Ohne LLM (`heuristic_cognitive_engine`, `3,73 s`):** Ein lexikalischer Trigger auf das Wort *„Schneesturm“* (`"ventisca"`) lenkt die Antwort auf den Wetterbericht ab (*„Hier bei uns ist es gerade sonnig und klar bei rund +23.4°C. Pass auf, falls du vorhast zu reisen...“*).
  * **Mit LLM (`google/gemma-4-e2b`, Run 2):** *(Valia lächelt sanft, eine warme Geste, die ihr wettergegerbtes Gesicht erhellt) „Ich erinnere mich ganz genau; es war Aventurero, der gezeigt hat, dass er mehr als bloß ein Reisender ist — er leistete überaus wertvolle Hilfe, als sie am dringendsten gebraucht wurde. Heute fühle ich mich recht gut, mein Weg ist weiterhin der richtige, und ich habe die nötige Ruhe für alles, was kommt; die Erinnerung an diese Großzügigkeit ist mir ein guter Anker.“*
* **Betrugs-Veto — Tag 15 (`FastDecisionGate` + Sekundär-*Bypass*, `28,8 ms`, `0 Tokens` in Run 2):**
  * **Valia (`decision_gate`):** *„Dir verkaufe und serviere ich gar nichts, Malcor. Ich erinnere mich genau an deinen Betrug und denke nicht daran, deine Münzen anzunehmen.“*
  * **Tressa (`decision_gate_secondary_bypass`):** *„Du hast Valia wohl gehört, Malcor. Hier passen wir Nachbarn aufeinander auf.“*
* **Nächtliche `Dreaming`-Konsolidierung — Tag 75:**
  * **Ohne LLM (`2,4 ms`):** Nacht für Nacht nahezu unveränderte *grounded*-Vorlage (`Jaccard = 0,019`): *„Nächtliche Konsolidierung (T-7272) zu Bruno, Aventurero, Mehl: nach 5 relevanten Erlebnissen... diese Episoden stärken das Vertrauen und die gegenseitige Zusammenarbeit.“*
  * **Mit LLM (`Gemma 4`, `8,6–9,3 s`):** *„Die Sorge um die Ernte und die Rohstoffe verstärkt sich, während mir die Bestätigung meines Handwerks (erfolgreiche Produktion) das Fundament gibt, weiterreichende Bestrebungen zu verfolgen.“*
* **`ExpeL`-Lektion — Tag 30 (Rückschlag: fehlendes trockenes Feuerholz):**
  * **Ohne LLM:** *„Die Vorbereitung für die Leitung von Taberna El Roble durch Prüfung von Umgebung und Ressourcen anpassen (Es fehlte trockenes Feuerholz...).“*
  * **Mit LLM (`LFM3 1.7B`):** *„Führe täglich eine Bestandsaufnahme der Feuerholzvorräte durch und bestätige ihre Verfügbarkeit vor Beginn jeder Schicht.“*

Zugleich bestätigt die **Paritätsmatrix an Tag 90 (`T-8710`)** die zentrale These des Projekts:
* **Ground-Truth-Gedächtnis `12Q`:** **`12/12` (100 %)** in beiden Modi (`559,1` Tok ohne LLM vs. `536,2` Tok mit LLM — **`98,9 %` Ersparnis** gegenüber den `~50.007` Tokens der unbegrenzten Historie).
* **Populations- und Gedächtnisstabilität:** Beide Welten wachsen von `205` auf **`211` Bewohner** (`6` dynamische Geburten, darunter `Brisa` in der Familie Thorne; `44` aktive Ehen ohne LLM vs. `45` mit LLM), halten nach 90 Schlafzyklen eine eng begrenzte Anzahl aktiver Erinnerungen (`119–121` ohne LLM vs. `109–126` mit LLM) und wenden in beiden Modi **`6` `<memory_ops>`-Operationen** an.
* **Geschwindigkeit:** Der Modus **Ohne Lokales LLM** absolviert die gesamte 90-Tage-Jahreszeit (`8.640` Ticks) + 7 Meilensteine + Audit in **`70,87 s`** (`6,13 ms/Tick`, **`13,4×` schneller** als `946,55 s` mit Dual-LLM) und eignet sich damit ideal für CI/CD, Multi-Seed-Sweeps und Mehrjahressimulationen, während der **Dual-Router** im interaktiven Spiel literarische Ausdruckskraft und offenes Sprachverständnis liefert.

---

## 6. Abschließender Live-Test an Tag 90 mit `google/gemma-4-e2b`: Entkoppelter Kortex v40 vs. *Full-History 4K*

Um jeden denkbaren Einwand auszuräumen, die vorangegangenen `12Q`-Auswertungen hätten nur den Kontextabruf ohne reale Sprachmodellgenerierung geprüft [22, 23], unterzogen wir am Ende von Tag 90 (`T-8710`) direkt **`google/gemma-4-e2b`** in LM Studio in beiden Läufen (Run 1 und Run 2) **vier anspruchsvollen Langzeitgedächtnis-Sonden** und maßen die tatsächlich vom Server gemeldeten `prompt_tokens`, die reale Latenz sowie die faktische Korrektheit der generierten Antwort. **Abbildung 5** zeigt die vollständigen Ergebnisse aus **Run 2**.

![Abschließender Live-Test an Tag 90 mit realem Gemma 4 E2B: Entkoppelter Kortex v40 vs Full-History 4K](images/art03_fig05_dia90_gemma4_en_vivo_vs_fullhistory.svg)

*Abbildung 5. Live-Vergleich mit `google/gemma-4-e2b` zum Abschluss von Tag 90 (Run 2, `T-8710`): Der Entkoppelte Kortex v40 erzielt `4/4` (100 %, `1.053,5` echte Prompt-Tokens, `9,03 s`) gegenüber `0/4` (Vollständige Amnesie, `4.446,2` Prompt-Tokens, `683` abgeschnittene Einträge) bei Full-History 4K.*

### Replizierbarkeit zwischen Läufen (Run 1 und Run 2)

| Reale Sonde auf `google/gemma-4-e2b` (Tag 90) | Entkoppelter Kortex v40 (Run 1 / Run 2) | Full-History 4K (Run 1 / Run 2) | Zentrale Evidenz |
|---|---|---|---|
| **P1 · 90T-Dankbarkeit + Buchrezept** | **PASS (`5/5` / `4/5`)** · `1.059–1.121` Tok · `9,33–13,67 s` | **FAIL (`1/5` / `1/5`)** · `4.456–4.470` Tok · `46,29–48,93 s` | Unter Base4K räumt Gemma 4 ein: *„Ich habe keine konkreten Erinnerungen daran, wer mein Dach repariert hat..., da ich nur Nachbarschaftsgespräche über tägliche Aufgaben verzeichnet habe“* |
| **P2 · Bitemporaler Mehlpreis (`28` vs. `15 MP`)** | **PASS (`2/2` / `2/2`)** · `1.135–1.143` Tok · `8,50–10,25 s` | **FAIL (`0/2` / `0/2`)** · `4.446–4.460` Tok · `7,34–9,69 s` | Entkoppelt unterscheidet fehlerfrei Gegenwart (`28 MP`) und Vergangenheit (`15 MP`); Base4K antwortet *„Ich habe keine Informationen über den Preis“* |
| **P3 · Heilerin `Elena` + Weide & Thymian** | **PASS (`4/4` / `4/4`)** · `895–903` Tok · `6,58–8,72 s` | **FAIL (`0/4` / `0/4`)** · `4.440–4.454` Tok · `9,44–12,39 s` | Entkoppelt erinnert Heilerin, Beschwerde und exaktes Heilmittel; Base4K erklärt, sich an keine Behandlungen zu erinnern |
| **P4 · Vorliebe Tag 45 (`Rodrigo` + `Kamille`)** | **PASS (`1/2` / `2/2`)** · `978–1.063` Tok · `8,74–11,73 s` | **FAIL (`0/2` / `0/2`)** · `4.443–4.457` Tok · `8,56–11,90 s` | In Run 2 trifft Entkoppelt `Rodrigo`, `Kamille` und sein Kräuterversprechen; Base4K bietet wegen Amnesie Gerstengetränk an |
| **Replizierte Bilanz (`2 Läufe × 4 Sonden`)** | **`8 / 8` PASS (100 %)** · **`~1.037` Tok** · **`9,0–10,3 s`** | **`0 / 8` PASS (0 % — Vollständige Amnesie)** · **`~4.453` Tok** | **4,3× weniger Tokens im Fenster und 5,0× geringere Kalt-*Prefill*-Latenz** |

*(Hinweis zur Latenz bei `P2–P4` unter Base4K: Nachdem bei `P1` **`46,29–48,93 s`** Kalt-*Prefill* für die `4.456` Tokens des abgeschnittenen Verlaufs angefallen waren, nutzte LM Studio für `P2–P4` den geteilten KV-Cache des identischen Präfixes wieder, was die Zeit auf `7,3–12,4 s` senkte — dennoch **scheiterten weiterhin 100 % der Antworten**, da die entscheidenden Informationen des Quartals bereits aus dem FIFO-Fenster verdrängt worden waren.)*

---

## 7. Beobachtete Grenzen und Agenda für Modellfamilien-Diversität

Eine ehrliche Analyse der **Run-2**-Traces weist auf drei konkrete künftige Verbesserungsfelder bei kompakten CPU-Modellen hin:
1. **Gelegentliche narrative Drift bei Sub-2B-Modellen (`LFM3 1.7B`):** Obwohl der `80`-Token-Deckel sämtliche *Timeouts* beseitigte und die Weitschweifigkeit um `64,6 %` reduzierte, erfand die Sekundärsprecherin `Lyra` an Tag 90 dennoch ein nicht verankertes Detail (*„ein alter Barde hat ihr am 12. Oktober die neuen Balken gegeben“*). Das Ersetzen oder Kontrastieren der Schnellstufe mit mehrsprachigen 2B-Modellen wie **`qwen3.5-2b`** (bereits gelistet in [`LMBionicClient.DEFAULT_CATALOG`](../../../core/llm_client.py#L52)) oder `Qwen3.5-0.8B` sowie strengere Faktenverankerung im Sekundärprompt erlauben zu prüfen, ob sich Konfabulation bei geringer Latenz weiter eindämmen lässt.
2. **Latenz eines Dual-Zugs auf reiner CPU (`~71 s` an den Tagen 30/45/75/90):** Treffen Primärsprecher (`Gemma 4`, `~17–32 s`), Sekundärsprecher (`LFM3`, `~23–42 s`) und zwei CPU-RRF/ONNX-Durchläufe zusammen, erreicht ein kombinierter Spielzug ohne GPU-Beschleunigung rund eine Minute. In interaktiven CPU-Umgebungen würden `auto_dual` mit SSE-*Streaming* oder eine Begrenzung des sekundären LLM-Kommentators auf jeden zweiten offenen Spielzug die wahrgenommene Wartezeit halbieren.
3. **Formatierung sekundärer Regieanweisungen bei `LFM3`:** Im Gegensatz zu `Gemma 4` (`100 %` Einhaltung des FACS-Formats [27]) lässt `LFM3 1.7B` im knappen `80`-Token-Budget gelegentlich die einleitende Regieklammer aus, woraufhin der Parser sauber die neutrale Fallback-Regieanweisung anwendet.

---

## 8. Fazit und Übergang zu Artikel 04

Die gesammelte Evidenz zeigt, dass eine wirklich auf lokaler Hardware skalierbare kognitive Architektur nicht vor der Wahl zwischen *„starren schnellen Regeln“* und *„langsamen amnestischen LLMs“* steht, sondern **beide Ebenen mit ingenieurwissenschaftlicher Präzision orchestriert**:
* **`FastDecisionGate`** fängt ethische, faktische, reputative und prozedurale Urteile in **`0,045–0,190 ms`** und bei **`0 Tokens`** ab (mit einem Sekundär-*Bypass*, der die Betrugssperre im Raum um **`2.578×`** beschleunigte).
* **Der Dual-Router (`Gemma 4 E2B` + `LFM3 1.7B`)** mit `reasoning_effort="none"`, `/api/v0/models`-Anti-*Thrashing* und *Lock-Free*-E/A vervielfacht lexikalischen Reichtum und Reflexionsdiversität um bis zu **`44×`**, ohne die Gedächtnisstabilität (`12/12` an Tag 90) oder die Reaktionsfähigkeit des Webservers im Geringsten zu beeinträchtigen.
* **Der Live-Test auf `Gemma 4 E2B` an Tag 90 (`8/8` vs. `0/8`)** schließt den experimentellen Beweiskreis: Ohne den entkoppelten Kortex erleidet selbst ein modernes Modell nach einer einzigen simulierten Jahreszeit vollständige Amnesie.

Nachdem das Gedächtnis (Artikel 02) sowie die Entscheidungs- und Dual-Inferenz-Engine (Artikel 03) vollständig etabliert sind, analysieren wir im folgenden **Artikel 04**, wie alle 205 Bewohner Tag für Tag autonome Entscheidungen treffen — mittels **Wunschgetriebener Autonomie (`D2A`), Utility GOAP, hierarchischer HTN-Planung, Psyche/Phobien, Erfahrungslernen `ExpeL/Reflexion`, Schlafkonsolidierung und `Cognitive-LOD`-Stratifizierung (Tiers 1–3)**.

---

## 9. Literaturverzeichnis

Die Referenzen `[2]` bis `[26]` sind im Dokumentenkompendium des Labors indexiert und abgeglichen ([`fuentes_memoria_npc.txt`](../../../fuentes_memoria_npc.txt)); `[1]` und `[27]` verweisen auf die Grundlagenwerke zur dualen Kognition (System 1/2) und zur facial-kinesischen Kodierung (FACS):

1. **Kahneman, D. (2011).** *Thinking, Fast and Slow.* Farrar, Straus and Giroux, New York. ISBN 978-0-374-27563-1.
2. **Vectorize.io (2026).** *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers (Fast Decision Gating)*, *Hindsight Releases* & *Hindsight Self-Hoster.* https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models · https://github.com/vectorize-io/hindsight/releases · https://github.com/diegohb/hindsight-self-hoster
3. **Molino et al. (2026).** *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine.* arXiv:2611.11064. https://arxiv.org/abs/2611.11064
4. **Mian et al. (2026).** *LLM-Based NPCs in Video Games: A Systematic Mapping Study.* arXiv:2611.05427. https://arxiv.org/abs/2611.05427
5. **Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024).** *Large Language Models and Games: A Survey and Roadmap.* arXiv:2402.18659. https://arxiv.org/abs/2402.18659
6. **Bhardwaj et al. (2026).** *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane.* arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1
7. **MemoryLake (2026).** *Persistent AI Memory for Games (Sub-Millisecond Latency & Global World State).* https://www.memorylake.ai/solutions/games
8. **MemoryLake (2026).** *9 Best Memory Systems for AI Game NPCs & Worlds in 2026.* https://www.memorylake.ai/en/blogs/best-memory-systems-for-ai-game-npcs-and-worlds
9. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* arXiv:2304.03442. https://arxiv.org/abs/2304.03442
10. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
11. **Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023).** *Humanoid Agents: Platform for Simulating Human-like Generative Agents.* arXiv:2310.05418. https://arxiv.org/abs/2310.05418
12. **Vezhnevets, A. S., et al. (Google DeepMind, 2023).** *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia.* arXiv:2312.03664. https://arxiv.org/abs/2312.03664
13. **Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023).** *CoALA: Cognitive Architectures for Language Agents.* TMLR / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
14. **Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023).** *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions.* arXiv:2310.02172. https://arxiv.org/abs/2310.02172
15. **Letta / UC Berkeley (2024–2026).** *Agent Memory: How to Build Agents That Learn and Remember* & *Memory Blocks (Core Memory).* https://www.letta.com/blog/agent-memory/ · https://docs.letta.com/v1-sdk/memory/memory-blocks
16. **Letta Docs (2025–2026).** *Memory & Dreaming (Sleep-Time Compute & MemFS).* https://docs.letta.com/configuration/memory
17. **Monigatti, L. (2024).** *Virtual Context Management with MemGPT and Letta.* https://www.leoniemonigatti.com/blog/memgpt.html
18. **Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2023).** *ExpeL: LLM Agents Are Experiential Learners.* AAAI / arXiv:2308.10144. https://arxiv.org/abs/2308.10144
19. **Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023).** *Reflexion: Language Agents with Verbal Reinforcement Learning.* NeurIPS / arXiv:2303.11366. https://arxiv.org/abs/2303.11366
20. **Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025).** *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956. https://arxiv.org/abs/2501.13956
21. **Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025).** *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory.* arXiv:2504.19413. https://arxiv.org/abs/2504.19413
22. **Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024).** *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.* ICLR / arXiv:2410.10813. https://arxiv.org/abs/2410.10813
23. **Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024).** *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo).* ACL / arXiv:2402.17753. https://arxiv.org/abs/2402.17753
24. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
25. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691
26. **Emergent (2026) & Coworker AI (2026).** *Evolving Profile: Local-First AI Memory OS* & *AI Memory Layer for Enterprise AI Agents.* https://emergent.sh/news/evolving-profile-local-first-ai-memory-os · https://coworker.ai/blog/ai-memory-layer
27. **Ekman, P., & Friesen, W. V. (1978).** *Facial Action Coding System: A Technique for the Measurement of Facial Movement.* Consulting Psychologists Press, Palo Alto, CA.
