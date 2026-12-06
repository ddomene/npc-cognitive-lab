# Artikel 01 — Entkoppelte Kognitive Architektur für Lebendige Welten im Großen Maßstab: Grundlagen, Entwurf und Experimentelles Testlabor Aethelgard v40

> ⬅️ [Zurück zur Haupt-README](../../../README.de.md) · 📚 [Verzeichnis der Artikelreihe](README.md) · ▶️ [Artikel 02: 6-Modaler Kortex, Bitemporaler Speicher & RRF](02_cortex_6modal_bitemporal_core_memory_rrf.md)  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../01_introduccion_arquitectura_cognitiva_desacoplada.md) · [🇬🇧 English](../en/01_introduccion_arquitectura_cognitiva_desacoplada.md) · [🇫🇷 Français](../fr/01_introduccion_arquitectura_cognitiva_desacoplada.md) · 🇩🇪 **Deutsch**
>
> **Reihe:** NPC Cognitive Lab — Umfassende Wissenschaftliche Dokumentation (Artikel 01 von 06)  
> **Auditierte Architekturversion:** Aethelgard v40 (Phasen 1–8 + Dual-LLM-Router + Optimierungs- und Modularisierungsblöcke 1–3)  
> **Verifikationsstatus:** `67/67` `pytest`-Tests bestanden · `20/20` wissenschaftliche Benchmarks PASS · Reproduzierbare empirische Daten in [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json)

![Redaktionelles Titelbild von Aethelgard — Lebendige Welt gekoppelt an entkoppelte kognitive Gedächtnisgraphen](../images/fig00_portada_aethelgard.png)

---

## Zusammenfassung (*Abstract*)

Die direkte Integration großer Sprachmodelle (Large Language Models, LLMs) in Nicht-Spieler-Charaktere (NPCs) von Videospielen und sozialen Multi-Agenten-Simulationen stößt an eine gut dokumentierte strukturelle Grenze: **stochastische Amnesie** und das **unkontrollierte Wachstum des Kontextfensters** (*Context Bloat*). Hängt der biografische, relationale und faktische Zustand eines Agenten ausschließlich davon ab, Gesprächsverläufe in den *Prompt* zu konkatenieren, steigen die Token-Kosten linear mit der simulierten Zeit, die Abrufpräzision bricht bei Sättigung des Aufmerksamkeitsfensters drastisch ein, und die Latenz verhindert die Skalierung auf Populationen von Hunderten Bewohnern auf regulärer Consumer-Hardware.

Dieser erste Artikel stellt die Gesamtarchitektur von **NPC Cognitive Lab (Aethelgard v40)** vor — einem *Local-First*-Simulator, der **persistentes Gedächtnis, deterministische Ablaufsteuerung und sozioökonomische Dynamik vollständig von der LLM-Inferenz entkoppelt**. Das System vereint: (1) einen vereinheitlichten kognitiven Kortex mit **6 Modalitäten**, einem **bitemporalen** Speicher (`as_of(tick)`), selbsteditierendem Kerngedächtnis (*Core Memory*) und hybrider **5-Kanal-RRF-Suche** (neuronale CPU-ONNX-384d-Embeddings + Okapi BM25 + *Spreading Activation* + zeitlicher Zerfall + affektive PAD-Kongruenz + assoziative A-MEM-Verknüpfungen); (2) eine Entscheidungsschranke im Submillisekundenbereich (**Fast Decision Gate**, `< 1 ms`, `0 Tokens`), die routinemäßige kausale Urteile vom deliberativen Schlussfolgern trennt; (3) einen **Lokalen Dual-LLM-Router** (`google/gemma-4-e2b` + `lfm3-1.7b`) mit Anti-*Thrashing*-Erkennung und nicht-blockierender HTTP-E/A; sowie (4) eine lebendige Gesellschaft aus **205 NPCs**, **20 Biomen**, **30 Inter-Biom-Pässen**, **162 Räumen** und **100 bebaubaren Parzellen**, gesteuert durch wunschgetriebene Autonomie (**D2A + Utility GOAP + HTN + ExpeL/Reflexion**), **Cognitive-LOD-Stratifizierung (Tiers 1–3)**, emergente Governance, Territorialökonomie, 3-Generationen-Genealogie, Geheimnisse mit **Theory of Mind 2. Ordnung**, Gesundheitswesen und regionale Justiz.

In unserer reproduzierbaren Vergleichsevaluation über **1 bis 91 simulierte Tage** hält die entkoppelte Architektur eine konstante Genauigkeit von **100 % (`12/12`)** bei nahezu konstanten Kosten von **`564,9` Tokens pro Anfrage** an Tag 91 aufrecht, während *Full-History Prompt Stuffing* sowohl im 4K- als auch im 8K-Fenster auf **25 % (`3/12`)** einbricht (wobei die ungekürzte Historie **`50.359,2` Tokens** erreicht, was einer **Token-Ersparnis von 98,9 %** entspricht). Im Populationsbetrieb auf einer Consumer-CPU verarbeitet die Engine alle 205 NPCs in **`1,14 ms/Tick`** (Basispopulation) bzw. **`4,7–5,8 ms/Tick`** mit hydrierten Agenten, Markt und aktiven Phasen 1–8 innerhalb eines begrenzten Speicherbedarfs von **~42 MB RAM**.

**Schlüsselwörter:** *Entkoppelte Kognitive Architektur, Autonome NPCs, Bitemporales Gedächtnis, Reciprocal Rank Fusion (RRF), Fast Decision Gating, Multi-Agenten-Systeme, Theory of Mind, Local-First-Simulation.*

---

## 1. Einleitung und Motivation: Das Problem der Stochastischen Amnesie

In den vergangenen zwei Jahrzehnten stützten sich NPCs in offenen Spielwelten auf endliche Automaten (FSM), Verhaltensbäume (*Behavior Trees*) und verzweigte Skripte. Obwohl deterministisch und schnell, erzeugen diese Ansätze ontologisch statische Agenten: unfähig, nach der Lektüre eines Traktats ein neues Handwerk zu erlernen, sich an eine Schuld oder einen Betrug von vor drei Wochen zu erinnern, ein Gerücht mit affektiver Färbung in ihrer Zunft weiterzutragen oder rational über ein Gesetz entsprechend ihrer Fraktion und Verwandtschaft abzustimmen.

Das Aufkommen der LLMs öffnete die Tür für **generative Agenten** — eingeleitet durch die wegweisende Studie von Park et al. über 25 menschliche Simulakra in *Smallville* [1] und erweitert auf ausführbare Fertigkeiten in *Voyager* [2], Großgesellschaften in *Project Sid* [4], *Generative Agent Simulations of 1,000 People* [28] und *AgentSociety* [18] sowie physisch verankerte Umgebungen in *Concordia* [17]. Neuere Überblicksarbeiten und systematische Kartierungsstudien zu LLMs in Videospielen [3] — allen voran die Übersicht von Mian et al. (2026) über **377 Publikationen zu LLM-basierten NPCs** [5] — legen jedoch eine kritische Kluft zwischen Laborprototypen und der Konstruktion persistenter Welten offen: Lediglich **31 %** implementieren irgendeine Form von Langzeitgedächtnis und nur **38 %** integrieren Reflexionszyklen, sodass drei strukturelle Hindernisse fortbestehen, sobald der Charakterzustand an das Kontextfenster des Sprachmodells delegiert wird:

1. **Lineare Token-Explosion und Kontextfenster-Kollaps (*Context Bloat*):** Ein aktiver Agent in einer lebendigen Welt erzeugt täglich Dutzende Ereignisse (Ortswechsel, Handwerkstätigkeiten, Käufe und Verkäufe, Gespräche, Preisänderungen, Gesetze, Geburten). Nach einem simulierten Quartal (91 Tage) überschreitet sein Rohverlauf mühelos **50.000 Tokens**. Wie die Benchmarks *LongMemEval* [26] und *LoCoMo* [27] zeigen, erleiden selbst Langkontext-LLMs gravierende Einbrüche (~30 % oder mehr) beim zeitlichen Schlussfolgern, bei der Aktualisierung veralteter Fakten und beim Abruf zwischen Distraktoren, wenn ihnen ein strukturiertes Gedächtnis fehlt.
2. **Kausale Entkopplung und prozedurale Halluzination:** Ein LLM ohne deterministische Entscheidungsschranke neigt dazu, die Ausführung eines Rezepts, einer Zahlung oder eines Verkaufs zu versprechen oder zu „erfinden“, ohne zu prüfen, ob der NPC physisch über die Zutaten, Werkzeuge oder den Arbeitsplatz verfügt oder ob gegen den Spieler ein Zunftboykott bzw. ein Betrugseintrag vorliegt [13, 14].
3. **Unvereinbarkeit mit Latenzbudgets und lokaler Hardware:** Für jede Mikroentscheidung von mehr als 200 Bewohnern ein schweres Modell aufzurufen, macht Echtzeitsimulationen auf regulären Heimcomputern unmöglich [6, 20].

### Architektonische These von NPC Cognitive Lab (Aethelgard v40)

Unser Projekt basiert auf einer klaren Prämisse im Einklang mit formalen kognitiven Taxonomien wie *CoALA* [19] sowie *Local-First*- und neurowissenschaftlich inspirierten Gedächtnis-Betriebssystemen wie *Letta/MemGPT* [8, 9], *Zep/Graphiti* [11, 25], *Mem0* [10, 24], *MemoryLake* [14], *SuperLocalMemory 4.0* [7] und *Supermemory* [29]:

> **Das LLM ist weder das Gedächtnis noch die Physik-Engine des Agenten; es ist ausschließlich sein sprachliches und deliberatives System-2-Organ.** Identität, zeitlich gültige Fakten, ausführbare Fertigkeiten, Beziehungen, Triebe, Affekt und moralische Normen müssen in einem **persistenten, strukturierten Kortex** außerhalb des Sprachmodells leben — prüfbar und in Millisekunden abfragbar.

---

## 2. Architektonischer Gesamtüberblick über Aethelgard v40

**Abbildung 1** zeigt das Gesamtdiagramm der **fünf entkoppelten Schichten**, aus denen Aethelgard v40 besteht, samt dem genauen Datenfluss von den Weltreizen bis zur SQLite-Persistenz und der Rückkopplung in die Subsysteme der lebendigen Gesellschaft.

![Entkoppelte Kognitive Architektur von Aethelgard v40](images/fig01_arquitectura_cognitiva_desacoplada.svg)

*Abbildung 1. Schema der fünf entkoppelten Schichten von NPC Cognitive Lab (Aethelgard v40): (1) Welt und Wahrnehmung mit CogLOD, (2) Fast Decision Gate im Submillisekundenbereich (System 1), (3) Lock-Free Lokaler Dual-LLM-Router (System 2), (4) 6-modaler VanguardCognitiveCortex mit 5-Kanal-RRF und Dreaming sowie (5) Engines der Lebendigen Gesellschaft (Phasen 3–8).*

### 2.1. Schicht 1: Verkörperte Welt, Psyche und Wahrnehmung (`core/`)

Jeder der **205 Bewohner** (in isolierten Kopien geladen aus [`core/data/world_catalog_npcs.json`](../../../core/data/world_catalog_npcs.json) über [`core/world_catalog.py`](../../../core/world_catalog.py)) ist kein flaches Profil, sondern eine Entität ausgestattet mit:
* **Fester Identität und Charakterbogen (`core/character_sheet.py`):** Name, Alter, Geschlecht, kognitiver Stil, Grundwerte, Beruf, Wohnort, Arbeitsplatz, Schicht (`diurnal`/`nocturnal`), greifbares Inventar in Silbermünzen (*Monedas de Plata*, [`core/spatial_affordances.py`](../../../core/spatial_affordances.py)) sowie begrenzter biografischer Verlauf.
* **Tiefer Psyche (`core/psyche.py`):** Träume und Hoffnungen (`dreams_and_hopes`), einzigartige existenzielle Sehnsucht aus dem Katalog (`existential_longing`), rationale Ängste, Leidenschaften, Abneigungen sowie **irrationale Phobien, differenziert nach Beruf und Biom** (z. B. Klaustrophobie vor Einstürzen bei Bergleuten von *Peña Gris*, Feuerpanik bei Bäckern/Gastwirten, Höhenangst bei alpinen Wachposten), die Zielorte im Nutzenplaner kausal abwerten.
* **Kontinuierlichem affektivem PAD-Zustand und FACS-Kinesik (`core/emotions.py`, `core/kinesics.py`):** dreidimensionale *Pleasure–Arousal–Dominance*-Koordinaten, die sowohl den Dialogton als auch den affektkongruenten Gedächtnisabruf sowie die somatisch-proxemische Ausdrucksweise modulieren.
* **Zirkadianer Uhr und topologischen Mikroklimata (`core/chronos_weather.py`, `core/spatial_topology.py`):** Uhr mit 96 Ticks/Tag (15 simulierte Minuten pro Tick), dynamische Jahreszeiten und voneinander unabhängige Mikroklimata pro Biom, die Inter-Biom-Pässe physisch unterbrechen können.
* **Rekursiver Theory of Mind (`core/theory_of_mind.py`):** mentale Modelle über Dritte (`suspicion_level`, erschlossene Absicht, Überzeugungen 2. Ordnung sowie dynamische Widerspruchserkennung gegen den bitemporalen Speicher).

### 2.2. Schicht 2: Fast Decision Gate — System 1 im Submillisekundenbereich (`core/decision_gating.py`)

Inspiriert vom Prinzip *„The LLM writes, the decision model judges“* aus *Hindsight Models* [13] sowie der lokalen Ausführung in *GARP* [6] durchläuft jede Spielerinteraktion zunächst [`FastDecisionGate.evaluate_request()`](../../../core/decision_gating.py), bevor das LLM überhaupt berührt wird:
* **Axiologische und Würde-Schranke (`BLOCK_ETHICAL_VIOLATION`):** weist erniedrigende Angebote, Nötigungen oder moralische Grenzverletzungen in `0 ms` und bei `0 Tokens` mit rollenkonsistenten Antworten zurück.
* **Kausale Ausführung prozeduraler Fertigkeiten (`EXECUTE_PROCEDURAL_SKILL`):** fordert der Spieler ein Produkt oder ein in der `SkillLibrary` erlerntes Rezept an, prüft das Gate physische Vorbedingungen (Werkstatt-/Küchenstandort, Werkzeuge, Zutaten) und führt die Handlung aus oder meldet exakt, was fehlt — Halluzinationen werden so verhindert.
* **Direkte Faktenauflösung (`ANSWER_FROM_BITEMPORAL`):** bei überprüfbaren Fragen zu Einträgen im bitemporalen Speicher (Preise, eingespeiste Geheimnisse, Betrugswarnungen) antwortet das System augenblicklich aus dem strukturierten Gedächtnis, ohne Tokens zu verbrauchen.
* **Selektive Eskalation (`ESCALATE_TO_SYSTEM2`):** ausschließlich offene, kreative, emotionale oder existenzielle Gespräche eskalieren in Schicht 3.

### 2.3. Schicht 3: Lokaler Dual-LLM-Router und *Lock-Free*-Nebenläufigkeit (`core/llm_client.py`)

Um sprachliche Qualität und Geschwindigkeit auf lokaler Hardware ohne Rechenzentrums-GPU auszubalancieren, implementiert [`LMBionicClient`](../../../core/llm_client.py) einen **Dual-Router** über LM Studio (oder jeden OpenAI-kompatiblen Endpunkt unter `http://localhost:1234/v1`) mit direkten `http.client`-Verbindungen zu `127.0.0.1` (wodurch System-Proxy-Blockaden unter Windows umgangen werden):

| Routing-Stufe | Referenzmodell | Zugewiesene Aufgaben | Budget `max_tokens` | Beobachtetes Verhalten |
|---|---|---|---:|---|
| **Primär (`primary`)** | `google/gemma-4-e2b` | Hauptsprecher im Raum, direkte ToM-Flüsterdialoge, System-2-Deliberation | `512` *(deckt interne Reasoning-Tokens ab)* | Hohe psychologische Tiefe und Regieanweisungen in der 3. Person |
| **Schnell (`fast`)** | `lfm3-1.7b` | Sekundärkommentator, spontane NPC↔NPC-Dialoge, *Dreaming*, ExpeL, JSON-Extraktion | `200` | **~4× schneller auf CPU** (`~6,2 tok/s` live gemessen) |

Um *Thrashing* zu verhindern (ständiges Entladen und Neuladen von Modellen von der Festplatte, wenn in LM Studio *Auto-Evict* aktiv ist), fragt `check_server_status()` den nativen Endpunkt `/api/v0/models` mittels `base_url_override` ab (ohne `self.endpoint_url` zu mutieren, was *Thread-Safety* gewährleistet) und aktiviert den Dual-Modus nur dann, wenn **beide** Modelle `state == "loaded"` im RAM melden. Zudem erfolgt die HTTP-Inferenz in [`core/services/chat_service.py`](../../../core/services/chat_service.py) und [`server.py`](../../../server.py) **außerhalb des `state_lock`**, sodass parallele Leseanfragen des Web-Panels selbst während langer CPU-Generierungen in Millisekunden antworten.

### 2.4. Schicht 4: Vereinheitlichter 6-Modaler Kognitiver Kortex und 5-Kanal-RRF-Suche (`memory/`)

Der Gedächtniskern [`VanguardCognitiveCortex`](../../../memory/cognitive_cortex.py) organisiert die Erfahrung jedes NPCs in **sechs persistenten Modalitäten** (Tabelle 1) und synthetisiert dabei Muster aus *MemoryLake* [14], *MemoryLayer* [12], *Letta* [8, 9], *Zep/Graphiti* [11, 25], *Voyager* [2] und *A-MEM* [30].

| Modalität | Modul / Struktur | Kognitive Funktion | Budget im Prompt |
|---|---|---|---|
| **1. Core Memory** | [`memory/core_memory.py`](../../../memory/core_memory.py) (`CoreMemoryManager`) | Feste selbsteditierbare XML-Blöcke (`<persona>`, `<human>`, `<active_task>`, `<scratchpad>`, `<skills>`) | Fest und begrenzt (~80–160 Tok) |
| **2. Bitemporal (`FACT`)** | [`memory/bi_temporal.py`](../../../memory/bi_temporal.py) (`BiTemporalMemoryStore`) | Tripel `(Subjekt, Prädikat, Wert)` mit `event_tick`, `asserted_tick`, `valid_until_tick` und `as_of(tick)` | `0` im Ruhezustand; gezielte Injektion |
| **3. Episodisch (`EVENT`/`DIALOGUE`)** | [`memory/cognitive_cortex.py`](../../../memory/cognitive_cortex.py) | Erlebnisse mit PAD-Valenz, Provenienz (`direct_experience`, `social_transmission`, `literature`) und **A-MEM**-Links | Selektiver Top-K-Abruf |
| **4. Semantisch / Relational** | Entitätengraph + `spreading_activation()` | Typisierte Kanten (`FAMILY_OF`, `SPOUSE_OF`, `MENTOR_OF`, `SUSPECTS`, `TRUSTS`, `REQUIRES`, `PAIRS_WELL_WITH`) | RRF-Kanal 3 (2 Hops) |
| **5. Prozedural (`SKILL`)** | [`memory/skill_library.py`](../../../memory/skill_library.py) (`ExecutableSkill`) | Ausführbare Rezepte und Protokolle mit Werkzeugen, Materialien, Arbeitsstation und wachsendem Meisterschaftsgrad | `0` im Ruhezustand; ausführbar in S1 |
| **6. Archivarisch & Reflexiv (`ARCHIVAL`/`REFLECTION`)** | [`memory/knowledge_ingestion.py`](../../../memory/knowledge_ingestion.py), [`memory/dreaming.py`](../../../memory/dreaming.py) | Vollständige Traktate außerhalb des Prompts indexiert + induktive ExpeL/Reflexion-Regeln und Nachtkonsolidierung | Auf Abruf / Zusammenfassung |

#### Mathematische Formulierung der Hybriden 5-Kanal-RRF-Suche

Für eine Anfrage $q$ zum Zeitpunkt $t$ mit aktueller affektiver Valenz $v_{\text{cur}}$ bewertet `retrieve_hybrid_detailed()` die aktiven Erinnerungen $d \in \mathcal{M}$, indem fünf heterogene Kanäle mittels gewichteter **Reciprocal Rank Fusion (RRF)** kombiniert werden:

$$\mathrm{RRF}(d) = \sum_{c \in \{V, B, G\}} \frac{w_c \cdot \mathbb{I}[s_c(d) > \tau_c]}{k + \mathrm{rank}_c(d)} + \alpha \cdot s_V(d) + \sum_{c \in \{R, S\}} \frac{w_c \cdot g(d)}{k + \mathrm{rank}_c(d)}$$

wobei:
* $s_V(d) = \max(0, \cos(\mathbf{e}_q, \mathbf{e}_d))$ die Kosinusähnlichkeit über dichte **CPU-ONNX-384d**-Vektoren (`paraphrase-multilingual-MiniLM-L12-v2` via `fastembed`, mit *Lazy Batch Embedding* zur Vermeidung von Tick-Blockaden sowie automatischem Fallback auf eine dichte 256d-NumPy-Projektion) bezeichnet, mit $w_V = 2{,}2$, $\tau_V = 0{,}04$ und $\alpha = 0{,}16$.
* $s_B(d)$ der **Okapi-BM25**-Score ($k_1 = 1{,}5$, $b = 0{,}75$) über vortokenisierte und gecachte Tokens mit spanischer Normalisierung und Stemming (`@lru_cache`) ist, mit $w_B = 1{,}4$.
* $s_G(d)$ die maximale Aktivierung aus **Spreading Activation** (bis zu 2 Hops, Zerfallsfaktor $0{,}6$) im Entitätengraphen darstellt, mit $w_G = 1{,}15$.
* $s_R(d) = \exp(-\lambda \cdot (t - t_d))$ die Aktualität (*Recency*) und $s_S(d) = 0{,}45 \cdot \mathrm{imp}(d) + 0{,}35 \cdot \mathrm{conf}(d) + 0{,}20 \cdot (1 - \frac{|v_{\text{cur}} - v_d|}{2})$ die Salienz und PAD-Kongruenz misst ($w_R = 0{,}28$, $w_S = 0{,}38$).
* **Semantische Schranke $g(d)$:** nimmt den Wert $1{,}0$ an, sofern ein Signal im Vektor- ($\ge 0{,}22$), BM25- ($> 0$) oder Graphkanal ($> 0$) vorliegt, und wird andernfalls auf $0{,}25$ gedämpft. Diese Schranke verhindert, dass irrelevante, aber frische Distraktoren monatealte Schlüsselerinnerungen verdrängen.
* Abschließend propagieren die 3 am höchsten bewerteten Seed-Erinnerungen eine assoziative Verstärkung über die retrospektiven **A-MEM**-Verknüpfungen (`linked_memory_ids`), inspiriert von der Zettelkasten-Methode [30] und *HippoRAG 2* [23].

#### Vollständiger Ablauf eines Interaktiven Spielzugs

```mermaid
sequenceDiagram
    autonumber
    actor Spieler
    participant API as server.py / ChatService
    participant Gate as FastDecisionGate (S1)
    participant Cortex as VanguardCognitiveCortex
    participant Router as Dual LLM Router (S2)
    participant World as Lebendige Gesellschaft (ToM/Rep/Eco)

    Spieler->>API: /say oder /whisper (Nachricht)
    API->>Cortex: Phase 1 (mit state_lock): NPC hydrieren + RRF-Briefing
    API->>Gate: Ethik, Skill-Vorbedingungen und bitemporale Fakten prüfen
    alt In System 1 lösbar (< 1 ms, 0 Tokens)
        Gate-->>API: Direkte kausale Antwort (0 Tokens)
    else Offene / deliberative Interaktion
        API->>Router: Phase 2 (OHNE state_lock): Gemma 4 (primär) oder LFM3 (sekundär)
        Router-->>API: Antwort + ggf. <memory_ops> (Letta)
    end
    API->>Cortex: Phase 3 (mit state_lock): <memory_ops> anwenden + DIALOGUE + A-MEM speichern
    API->>World: ToM-Wahrheitsprüfung + PAD aktualisieren + Reputationsakt erkennen
    API-->>Spieler: Antwort mit Regieanweisung und kognitiver Telemetrie
```

### 2.5. Schicht 5: Echte Autonomie und Lebendige Gesellschaft (Phasen 3–8)

Auf dem kognitiven Kortex bauen sechs voneinander abhängige Engines auf, die Aethelgard zu einem Labor für emergente Sozialdynamik machen:
1. **D2A-Autonomie + Utility GOAP + HTN + ExpeL (`autonomy_engine.py`, `planner.py`, `experiential_learning.py`):** inspiriert von *D2A* [15], *Humanoid Agents* [16], *ExpeL* [21] und *Reflexion* [22] bewertet jeder NPC 9 konkurrierende Ziele (`REST_AT_HOME`, `WORK_CRAFT`, `SOCIALIZE_LEISURE`, `SEEK_SHELTER`, `INVESTIGATE_ATTRACTOR`, `EXECUTE_HTN_STEP`, `PURSUE_HOBBY`, `PURSUE_ASPIRATION`, `STUDY_SELF_DIRECTED`), destilliert wiederverwendbare Erfahrungsregeln ohne erneutes Modelltraining und konsolidiert seine Meisterschaft während des Nachtschlafs (`memory/dreaming.py`).
2. **Geschlossener Reputations- und Handelskreislauf (`reputation_commerce.py`, `social_diffusion.py`):** gute Taten erzeugen wochenlang anhaltende Dankbarkeitsrabatte (`-20%`); Betrugsfälle lösen Aufschläge (`+30%`), Handelssperren sowie die zunftinterne Verbreitung von Warnungen unter NPCs aus, die sich in Räumen begegnen.
3. **Territorialökonomie und Emergente Governance (`governance_engine.py`, `agency_tools.py`, `resource_market.py`):** wetterbedingte Passsperrungen verknappen den Rohstoffnachschub aus den betroffenen Biomen und treiben Preise hoch; NPCs treiben bilateralen Handel, schließen Verträge ab, nehmen Kredite auf, finanzieren Gemeinschaftsbauten und berufen Gesetzgebungsversammlungen ein, in denen sie nach Fraktion, ökonomischem Nutzen, familiärer Nähe und bitemporalen Erinnerungen abstimmen.
4. **3-Generationen-Verwandtschaft, Demografie und Mentoring (`kinship_engine.py`, `social_bonds_engine.py`):** echtes genealogisches Netz (Eltern, Kinder, Geschwister, Großeltern, Enkel, Onkel/Tanten, Neffen/Nichten, Cousins, Schwiegerverwandte), strikte Anti-Konsanguinitätssperre, bitemporale Ehen und Scheidungen, Schwangerschaft und dynamische Geburten neuer NPCs (`lab`- und `realistic`-Modi mit optionaler Sterblichkeit/Vererbung) sowie Mentoring mit echtem Klonen von `ExecutableSkill`.
5. **Geheimnisse und Drama mit Theory of Mind 2. Ordnung (`secrets_and_drama_engine.py`):** außereheliche Affären modelliert über asymmetrische Überzeugungen (wer weiß was, Augenzeugen in Räumen, selektive Gerüchteweitergabe und formelle Aufdeckung mit Auswirkungen auf Ehen, Bindungen und PAD-Emotionen).
6. **Gesundheit und Regionale Ordnung (`health_justice_engine.py`):** 6 autonome Heilerinnen, die Krankheitsausbrüche diagnostizieren und behandeln, sowie 18 Wachen, die Anzeigen untersuchen, Bußgelder zugunsten der Gemeindekasse verhängen und temporäre Haftstrafen vollziehen.

---

## 3. Das Experimentelle Testlabor: Topologie, Assets und Populationsskala

### 3.1. Räumliche Topologie aus 20 Biomen und 30 Inter-Biom-Pässen

**Abbildung 2** wird unmittelbar aus den realen Koordinaten und Kanten von [`SpatialTopologyNetwork`](../../../core/spatial_topology.py) sowie der Startverteilung des [`WorldServer`](../../../core/world_server.py) generiert. Die 30 Pässe gliedern sich in 6 physische Regime (`road`, `forest_trail`, `high_mountain_pass`, `maritime_channel`, `mine_shaft`, `wetland_ford`), jeweils mit spezifischen Wetter-Blockadebedingungen, die NPCs zum Aufsuchen von Schutz zwingen, *ExpeL*-Vorsichtslektionen anstoßen und Angebotsschocks im `CityResourceMarket` auslösen.

![Reale Topologie der 20 Biome und 30 Inter-Biom-Pässe von Aethelgard](images/fig02_topologia_20_biomas_aethelgard.svg)

*Abbildung 2. Realer Topologiegraph von Aethelgard (`SpatialTopologyNetwork`): 20 Biome, 30 nach physischem Regime differenzierte Inter-Biom-Pässe, 162 Räume und anfängliche Bewohnerzahl pro Biom.*

### 3.2. Prozedurale Visuelle Repräsentation der Umgebung

Das Web-Labor und die REST-API (`/api/avatar`, `/api/location/image`) erzeugen mittels [`core/visual_assets.py`](../../../core/visual_assets.py) (sowie dessen Client-Replik in [`web/avatars_svg.js`](../../../web/avatars_svg.js)) deterministisch vektorbasierte SVG-Assets aus der Ontologie jedes Charakters und jedes Raums. **Abbildung 3** zeigt eine reale Auswahl aus 6 zentralen Protagonisten (Gastwirtin, Bäcker, Köchin, Zoll-Schätzer, Kräuterkundige und Wachposten) zusammen mit 6 charakteristischen Orten des Tals, des Steinbruchs, der Küste und des Hochgebirges.

![Reale prozedurale visuelle Assets von Aethelgard](images/fig05_activos_visuales_aethelgard.svg)

*Abbildung 3. SVG-Porträts und Raumvignetten, direkt generiert durch `core/visual_assets.py` aus realen Katalogattributen (`core/data/world_catalog_npcs.json` und `core/world_catalog.py`).*

### 3.3. CogLOD-Stratifizierung, Fraktionen und Reale Engine-Performance

Um 205 Bewohner in Echtzeit ohne CPU-Überlastung zu simulieren, setzt die Engine **Cognitive Level of Detail (`core/cog_lod.py`)** ein und ordnet jeden NPC dynamisch gemäß seiner topologischen Distanz zum Spielerfokus einer von drei Stufen zu (Abbildung 4A):
* **Tier 1 (Aktiver Fokus, 27 NPCs — 13,2 %):** vollständige Simulation in jedem Tick, emergente Dialoge und höchste Priorität bei der LLM-Inferenz.
* **Tier 2 (Benachbarte Biome, 68 NPCs — 33,2 %):** GOAP-Auswertung mit verlustfreier Memoization nach zirkadianem Regime und gekoppelter Homöostase.
* **Tier 3 (Statistischer Hintergrund, 110 NPCs — 53,7 %):** Ortswechsel-Aktualisierung alle 4 Ticks und Hintergrundfortschritt in `O(1)`.

Durch empirisches Profiling mit `cProfile` und `tracemalloc` über **480 Ticks (5 simulierte Tage)** identifizierten und beseitigten wir drei kritische Engpässe (Block 1, Commit `ed3671b`): (a) verlustfreie Memoization von `UtilityGOAPPlanner.choose_action()` für nicht hydrierte NPCs sowie Überspringen der Phobieschleife, wenn keine Phobien vorliegen (~69 % der ursprünglichen CPU-Last); (b) `@lru_cache(maxsize=16384)` auf `normalize_spanish()` und `stem_spanish_token()`, ergänzt durch Vorberechnung angrenzender Biome in `_refresh_cog_lod_tiers()`; sowie (c) strikte Verwendung von `lazy_embed=True` bei routinemäßigen Tick-Ereignissen, um die ONNX-Inferenz in vektorisierte Batches auf Abruf zu verlagern. Das gemessene Resultat zeigt **Abbildung 4B**: eine Beschleunigung um **4,8×** in der Basispopulation (`5,49 → 1,14 ms/Tick`) und um **2,5×–3,0×** in der Vollsimulation mit 8 hydrierten Agenten und Markt (`14,28 → 4,73–5,80 ms/Tick`), bei einem Speicherbedarf von **~42 MB RAM**.

![CogLOD-Stratifizierung, politische Fraktionen und realer Performance-Gewinn pro Tick](images/fig04_ecosistema_poblacional_coglod_facciones.svg)

*Abbildung 4. (A) Reale Verteilung der 205 Bewohner von Aethelgard nach CogLOD-Stufe und auf die 4 politischen Fraktionen (`GovernanceEngine`). (B) Gemessene mittlere Latenz pro Tick vor und nach den Optimierungen aus Block 1 über 480 Ticks (5 vollständige Tage).*

---

## 4. Synthese der Empirischen Evidenz: 91-Tage-Evaluation und 20 Benchmarks

### 4.1. Entkoppelter Kortex v40 gegenüber *Full-History Prompt Stuffing* (1 bis 91 Tage)

Um die zentrale Projekthypothese quantitativ und ohne tautologische Tests zu validieren, führt [`ComparativeArchitectureEvaluator`](../../../experiments/comparative_llm_eval.py) ein Längsschnittszenario über **91 simulierte Tage (8.806 Ticks)** aus, akkumuliert dabei realistisches Hintergrundrauschen (Arbeitstage, Reisen, Handel, Versammlungen, dynamische Geburten, Geheimnisse sowie Gesundheits- und Justizereignisse) und bewertet **12 bereichsübergreifende Anfragen** an fünf Zeithorizonten (Tage 1, 7, 14, 30 und 91). Die exakten, in [`data/comparative_eval_report.json`](../../../data/comparative_eval_report.json) gespeicherten Ergebnisse sind in **Abbildung 5** visualisiert.

![Longitudinale Vergleichsevaluation über 1 bis 91 Tage — Genauigkeit und Token-Kosten](images/fig03_comparativa_91_dias_tokens_precision.svg)

*Abbildung 5. Empirischer Vergleich von Tag 1 bis Tag 91 (`data/comparative_eval_report.json`): (A) anhaltende Genauigkeit von 100 % (12/12) im Entkoppelten Kortex v40 gegenüber dem Einbruch auf 25 % (3/12) bei Full-History 4K und 8K; (B) nahezu konstantes Budget (~565 Tokens) gegenüber der linearen Explosion der vollständigen Historie (50.359 Tokens an Tag 91, Ersparnis von 98,9 %).*

Zwei Befunde verdienen besondere wissenschaftliche Hervorhebung:
1. **Immunität gegenüber dem Zeithorizont:** Zwischen Tag 1 und Tag 91 (einem Anstieg des Rohverlaufs um den Faktor **42,7×**) verändern sich die mittleren Kosten pro Anfrage in v40 lediglich um **+9,9 %** (`513,8 → 564,9` Tokens), bei unverändert `12/12` Treffern an allen fünf Zeithorizonten.
2. **Doppeltes Versagen des *Prompt Stuffing*:** Bereits an Tag 1 erreicht *Full-History* nur `8/12` (67 %), da sowohl die bitemporale `as_of(tick)`-Semantik als auch die Isolation von ToM-Überzeugungen 2. Ordnung fehlen; ab Tag 7 beginnt das 4K-Fenster kritische Meilensteine abzuschneiden (Abfall auf `3/12`, 25 %), und an Tag 91 erleidet selbst ein 8K-Fenster denselben Kollaps (`3/12`, 25 %).

### 4.2. Batterie aus 20 Reproduzierbaren Wissenschaftlichen Benchmarks

Jede Codeänderung wird über das Paket [`experiments/benchmarks/`](../../../experiments/benchmarks/) (`python -m experiments.benchmarks`) auditiert, das in drei thematische Module gegliedert ist und **20 nicht-tautologische wissenschaftliche Eigenschaften** prüft:

| Modul | Enthaltene Benchmarks (#1 bis #20) | Auditierte Dimension | Ergebnis |
|---|---|---|---|
| [`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py) | `#1` Bitemporal `as_of`, `#2` 5-Kanal-RRF vs. Lexikalisch, `#3` ToM-Widerspruch + Sally-Anne 2. Ordnung, `#4` Fast Decision Gate (Latenz & Ersparnis), `#5` Persönlichkeitsdrift & Schlaf, `#6` CogLOD-Skalierbarkeit 205 NPCs | Behaltensleistung, MRR/Recall@K-Präzision, ToM-F1, S1-Latenz und Durchsatz | **6/6 PASS** |
| [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py) | `#7` Longitudinale Dankbarkeit (Wochen), `#8` Betrug & Zunftgerücht, `#9` Traktat→Markt, `#10` D2A/Hobby/Aspiration/Tagebuch, `#11` Selbststudium + ExpeL, `#12` Emergenter Dialog + ONNX 384d, `#13` LongMemEval/LoCoMo 20Q + Multi-Seed-Ablation + HTN, `#14` Longitudinale Stabilität Phase 5 | Kontinuierliches Lernen, geschlossener Dokumentenkreislauf, Kanal-Ablation und Mehrwochen-Stabilität | **8/8 PASS** |
| [`society_benchmarks.py`](../../../experiments/benchmarks/society_benchmarks.py) | `#15` Klima→Markt + Bilateraler Handel + Kredite, `#16` Versammlungen, Gesetze, Boykott & SQLite, `#17` Genealogie, Hochzeiten, Geburten, Mentoring & SQLite, `#18` Untreue, ToM 2. Ordnung, Aufdeckung & Familien-Bias, `#19` Heilerinnen, Wachen, Bußgelder & Haft, `#20` Vergleich Entkoppelt vs. Full-History | Ökonomische, politische, demografische, soziale und juristische Emergenz sowie vergleichende externe Validität | **6/6 PASS** |

---

## 5. Software-Engineering, Modularität und Reproduzierbarkeit

Eine brillante kognitive Architektur verliert ihren wissenschaftlichen Wert, wenn der tragende Code monolithisch, fragil oder unauditierbar ist. Vor dem Einfrieren des experimentellen Szenarios wurden daher drei systematische Audit- und Refactoring-Blöcke ausgeführt (`ed3671b`, `3d257f1`, `f144793`), die im folgenden Moduldiagramm dargestellt sind:

```mermaid
flowchart LR
    subgraph Entrypoints["Einstiegspunkte (O(1)-Dispatch)"]
        SRV["server.py (234 Zeilen)"] --> ROUTES["core/api_routes.py (36 GET + 36 POST)"]
        CLI["main.py (139 Zeilen)"] --> CMDS["core/cli_commands.py (CLI_COMMAND_HANDLERS)"]
        INSP["inspect_brain.py"]
    end

    subgraph Facade["Modularer Kern (Fassade + Services)"]
        WS["core/world_server.py (538 Zeilen)"]
        WS --> S1["services/chat_service.py"]
        WS --> S2["services/agent_brain_service.py"]
        WS --> S3["services/economy_politics_service.py"]
        WS --> CAT["world_catalog.py + data/world_catalog_npcs.json"]
        WS --> SIM["autonomous_simulation.py + autonomy_engine.py"]
        WS --> SOC["governance + kinship + bonds + secrets + health_justice"]
    end

    subgraph MemoryBench["Gedächtnis & Evaluation"]
        MEM["memory/ (6-Modaler Kortex, RRF/ONNX, Dreaming)"]
        BENCH["experiments/benchmarks/ (20 Benchmarks)"]
        TESTS["tests/ (67 Pytest-Tests)"]
    end

    subgraph WebUI["Modulares Frontend (0 Inline-CSS/JS)"]
        HTML["web/index.html (1.793 Zeilen)"]
        HTML --> CSS["styles.css"]
        HTML --> JS["offline_data + avatars_svg + app + brain_modal + lab_ui + cartography_engine"]
    end

    ROUTES --> WS
    CMDS --> WS
    WS --> MEM
    BENCH --> WS
    SRV --> HTML
```

Die zentralen, im Repository verifizierten Meilensteine der Softwarequalität umfassen:
* **Beseitigung von Monolithen:** `core/world_catalog.py` schrumpfte von 5.302 auf **434 Zeilen** (−91,8 %); `web/index.html` von 7.323 auf **1.793 Zeilen** (−75,5 %, mit 0 Inline-CSS/JS und statisch verifizierter Auflösung von 100 % der `onclick`-Handler); `core/world_server.py` von 1.810 auf **538 Zeilen** (−70,3 %); `server.py` von 833 auf **234 Zeilen** (−71,9 %); `main.py` von 942 auf **139 Zeilen** (−85,2 %); und `experiments/benchmarks.py` (1.756 Zeilen) wurde als modulares Paket neu gegliedert.
* **Sicherheit, Nebenläufigkeit und Codehygiene:** strikter Schutz gegen *Path Traversal* und beliebige Dateiendungen unter `/api/persistence/*`, HTTP-E/A zum LLM vom globalen `state_lock` entkoppelt, **0 stille `except ...: pass`-Blöcke** über sämtliche 95 `.py`-Dateien hinweg sowie Obergrenzen/Pruning unter Wahrung aktiver Einträge in allen historischen Sammlungen für Mehrjahreshorizonte.
* **Unmittelbare Reproduzierbarkeit:** `pip install -r requirements.txt` gefolgt von `python -m pytest` reproduziert sämtliche **67 Tests** (in 14 Modulen, einschließlich der **20 Benchmarks** und der *Cognitive-Seeding*-Suite) ohne Cloud-Dienste oder externe API-Schlüssel.

---

## 6. Fahrplan der Wissenschaftlichen Artikelreihe

Dieser Artikel 01 steckt den Gesamtrahmen ab. Die fünf folgenden Artikel sezieren jedes Subsystem auf Ebene der Algorithmen, Datenstrukturen, realen Traces und statistischen Evaluation:
* **[Artikel 02](02_cortex_6modal_bitemporal_core_memory_rrf.md):** 6-Modaler Kortex, Bitemporales Gedächtnis, Core Memory (Letta), 5-Kanal-RRF (ONNX 384d + BM25 + Spreading Activation + A-MEM) und Multi-Seed-Ablationsstudie. *(Veröffentlicht)*
* **[Artikel 03](03_fast_decision_gating_sistema12_enrutador_dual_llm.md):** *Fast Decision Gating* im Submillisekundenbereich, duale System-1-/System-2-Architektur und Dual-LLM-Router (`Gemma 4 E2B` + `LFM3 1.7B`). *(Veröffentlicht)*
* **[Artikel 04](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md):** D2A-Autonomie + Utility GOAP + HTN + ExpeL/Reflexion, Schlafkonsolidierung (*Dreaming*), 4-Schichten-Dokumentenaufnahme und Cognitive LOD (`19,54×`). *(Veröffentlicht)*
* **[Artikel 05](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md):** Emergente Gesellschaft: Klima→Markt-Ökonomie, 4-Fraktionen-Governance, 3-Generationen-Genealogie, lebendige Demografie, 5D-Bindungen, ToM-Geheimnisse 2. Ordnung, kommunale Gesundheit und regionale Justiz (`8/8` Benchmarks PASS). *(Veröffentlicht)*
* **[Artikel 06](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md):** Vergleichsevaluation über `91` Tage (`98,9 %` Ersparnis), vollständige Batterie aus `20/20` wissenschaftlichen Benchmarks, gepaarte `90`-Tage-Simulationen mit lokalem LLM, CPU/RAM/SQLite-Profiling (`cProfile`/`tracemalloc`/`WAL`), Engineering über `67` Tests und Reproduzierbarkeitsprotokoll. *(Veröffentlicht — Vollständige Reihe 6/6)*
* **[Fallstudien-Subserie · El Salón de las Rosas (`6/6`)](salon_de_las_rosas/README.md):** Longitudinale empirische `90`-Tage-Studie (`8.640` Ticks) über einen kompletten Nachtraum (`casa_meretrices`) und seine `5` Bewohnerinnen mit 8-Schichten-*Cognitive Seeding* (`15/15` semantischer Live-Recall in `Gemma 4 E2B`). *(Veröffentlicht)*

---

## 7. Literaturverzeichnis

Alle nachfolgenden Quellen sind im Dokumentenkompendium des Labors abgeglichen und indexiert ([`fuentes_memoria_npc.txt`](../../../fuentes_memoria_npc.txt)):

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* arXiv:2304.03442. https://arxiv.org/abs/2304.03442
2. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
3. **Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024).** *Large Language Models and Games: A Survey and Roadmap.* arXiv:2402.18659. https://arxiv.org/abs/2402.18659
4. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
5. **Mian et al. (2026).** *LLM-Based NPCs in Video Games: A Systematic Mapping Study.* arXiv:2611.05427. https://arxiv.org/abs/2611.05427
6. **Molino et al. (2026).** *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine.* arXiv:2611.11064. https://arxiv.org/abs/2611.11064
7. **Bhardwaj et al. (2026).** *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane.* arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1
8. **Letta / UC Berkeley (2024–2026).** *Agent Memory: How to Build Agents That Learn and Remember* & *Memory Blocks (Core Memory) / Dreaming Documentation.* https://www.letta.com/blog/agent-memory/ · https://docs.letta.com/v1-sdk/memory/memory-blocks · https://docs.letta.com/configuration/memory
9. **Monigatti, L. (2024).** *Virtual Context Management with MemGPT and Letta.* https://www.leoniemonigatti.com/blog/memgpt.html
10. **Mem0 AI (2025).** *mem0: The Memory Layer for AI Agents.* GitHub Repository. https://github.com/mem0ai/mem0
11. **Zep AI (2024–2025).** *Introducing Zep & Graphiti Temporal Knowledge Graph Strategy.* https://www.getzep.com/blog/introducing-zep-memory-ai/ · https://www.getzep.com/blog/announcing-a-new-direction-for-zeps-open-source-strategy/
12. **Scitrera / MemoryLayer (2025–2026).** *MemoryLayer: Memory Infrastructure for AI Agents.* https://github.com/scitrera/memorylayer · https://memorylayer.ai/
13. **Vectorize.io (2026).** *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers (Fast Decision Gating).* https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models
14. **MemoryLake (2026).** *Persistent AI Memory for Games & 9 Best Memory Systems for AI Game NPCs & Worlds in 2026.* https://www.memorylake.ai/solutions/games · https://www.memorylake.ai/en/blogs/best-memory-systems-for-ai-game-npcs-and-worlds
15. **Wang, Y., Chen, Y., Zhong, F., Ma, L., & Wang, Y. (2024).** *Simulating Human-like Daily Activities with Desire-driven Autonomy (D2A).* ICLR / arXiv:2412.06435. https://arxiv.org/abs/2412.06435
16. **Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023).** *Humanoid Agents: Platform for Simulating Human-like Generative Agents.* arXiv:2310.05418. https://arxiv.org/abs/2310.05418
17. **Vezhnevets, A. S., et al. (Google DeepMind, 2023).** *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia.* arXiv:2312.03664. https://arxiv.org/abs/2312.03664
18. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691
19. **Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023).** *CoALA: Cognitive Architectures for Language Agents.* TMLR / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
20. **Kaiya, Z., et al. (2023).** *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions.* arXiv:2310.02172. https://arxiv.org/abs/2310.02172
21. **Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2023).** *ExpeL: LLM Agents Are Experiential Learners.* AAAI / arXiv:2308.10144. https://arxiv.org/abs/2308.10144
22. **Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023).** *Reflexion: Language Agents with Verbal Reinforcement Learning.* NeurIPS / arXiv:2303.11366. https://arxiv.org/abs/2303.11366
23. **Jiménez Gutiérrez, B., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025).** *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2).* arXiv:2502.14802. https://arxiv.org/abs/2502.14802
24. **Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025).** *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory.* arXiv:2504.19413. https://arxiv.org/abs/2504.19413
25. **Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025).** *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956. https://arxiv.org/abs/2501.13956
26. **Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024).** *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.* ICLR / arXiv:2410.10813. https://arxiv.org/abs/2410.10813
27. **Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024).** *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo).* ACL / arXiv:2402.17753. https://arxiv.org/abs/2402.17753
28. **Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024).** *Generative Agent Simulations of 1,000 People.* arXiv:2411.10109. https://arxiv.org/abs/2411.10109
29. **Supermemory AI (2025–2026).** *Memory Engine for AI: A Brain-Inspired Design.* https://supermemory.ai/blog/memory-engine/ · https://github.com/supermemoryai/supermemory
30. **Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025).** *A-MEM: Agentic Memory for LLM Agents.* arXiv:2502.12110. https://arxiv.org/abs/2502.12110
