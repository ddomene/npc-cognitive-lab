# Artikel V2-02 — Kausale Geschichte, Divergente Wahrnehmungen und 7-Schichten-Generationenkontinuität

> ⬅️ [Zurück zum Haupt-README](../../../README.de.md) · 📚 [Index der Wissenschaftlichen Serie v2](README.md) · ◀️ [Artikel V2-01: Universelle Multi-Epochen-Engine](01_motor_multiepoca_y_topologia_declarativa.md) · ▶️ [Artikel V2-03: Autonome Wissenschaft & Sandbox-DSL (🇪🇸)](../03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · ⏳ [Langzeit-Fallstudien (90T → 300J, 🇪🇸)](../estudios_longitudinales/README.md)  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../02_historia_causal_percepciones_y_continuidad_generacional.md) · [🇬🇧 English](../en/02_historia_causal_percepciones_y_continuidad_generacional.md) · [🇫🇷 Français](../fr/02_historia_causal_percepciones_y_continuidad_generacional.md) · 🇩🇪 **Deutsch**
>
> **Serie:** NPC Cognitive Lab v2.0 — Umfassende Wissenschaftliche Dokumentation (Artikel **V2-02** von 06)  
> **Auditierte Module:** [`core/world_history.py`](../../../core/world_history.py) · [`core/generational_continuity.py`](../../../core/generational_continuity.py) · [`core/kinship_engine.py`](../../../core/kinship_engine.py) · [`core/conversational_arbiter.py`](../../../core/conversational_arbiter.py) · [`core/multiscale_engine.py`](../../../core/multiscale_engine.py)  
> **Verifikationsstatus:** `182/182` `pytest`-Tests bestanden · `all_invariants_ok = true` · Reproduzierbarer empirischer Datensatz in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026` + Live-LLM-Evaluation `command-a` / `command-r7b`)

![Redaktionelles Titelbild von V2-02 — Kausaler Geschichtsgraph, Verzweigung von Gerüchten/Propaganda und Generationenkontinuität in sieben Schichten](../images/v2_02_portada_historia_causal_y_generaciones.jpg)

---

## Zusammenfassung (*Abstract*)

Gesellschaften über Jahrzehnte oder Jahrhunderte hinweg zu simulieren erfordert die Lösung zweier wissenschaftlicher Grundprobleme, die in generativen Agentensystemen selten gemeinsam behandelt werden: (1) **wie sich emergente Geschichte als verifizierbarer Kausalgraph strukturieren lässt, der objektive Fakten strikt von verzerrten sozialen Wahrnehmungen unterscheidet** (Gerüchte, Propaganda, Legenden), ohne im Arbeitsspeicher zu kollabieren oder Kausalverknüpfungen beim Archivieren alter Ereignisse zu brechen; und (2) **was überlebt, was sich wandelt und was verloren geht, wenn ein Individuum stirbt und eine neue Generation heranwächst**.

Dieser zweite Artikel der **Serie v2** seziert die beiden in den Blöcken `2`, `12` und `13–18` für diese Anforderungen entwickelten Engines: [`WorldHistoryEngine`](../../../core/world_history.py) und [`GenerationalContinuityEngine`](../../../core/generational_continuity.py). Die erste verzeichnet jedes Ereignis als typisierten [`HistoricalEvent`](../../../core/world_history.py#L19-L48)-Knoten mit **36 epistemischen Profilen** in drei Gewissheitsbändern (`hecho_confirmado ≥ 0,80`, `testimonio 0,50–0,79` und `rumor_o_indicio < 0,50`), automatischer Auflösung von Biom, Familiennamen und Augenzeugen (`actor` vs. `affected` vs. `witness`), bidirektionalen Verknüpfungen `causes ↔ consequences`, strikter Trennung von **Objektivem Fakt vs. Sozialer Wahrnehmung** (`propagate_social_perception()` mit realer Auswirkung auf regionale Reputation und bitemporales Gedächtnis) sowie **zerstörungsfreiem indexiertem Archiv** (`archived_events` + `archived_digests`). Die zweite wendet beim Tod jedes NPCs eine **7-Schichten-Kontinuität** (familiär, sozial, ökonomisch gemäß Epochen-Erbrecht `primogeniture` / `equal_split` / `communal_trust`, institutionell, kulturell, wissenschaftlich-technologisch und historisch) unter der unverletzlichen Regel **ERBEN ≠ LERNEN** (`skills_auto_cloned_to_heir = False`) an: Erben erhalten Vermögen, Schulden, Reputation und physische Hefte, rekonstruieren praktische Fertigkeiten jedoch ausschließlich durch aktives Studium (`study_inherited_document()`, Anfangsmeisterung `24 %`). Dies ermöglicht echten Wissensverlust, autonome Berufsvariation, institutionelle Evolution (`guild → school`), kulturelle Umdeutung, Monumente mit Autorenvergessen nach `50` Jahren sowie im Live-Dialog eingespeiste konflikthafte Familiennarrative.

In der offiziellen empirischen Versuchsreihe von **90 Tagen bis 300 Jahren** auf Aethelgard (`seed=2026`) wächst der Graph von `20` Ereignissen (`6` Kanten) auf **`3.100` Ereignisse (`1.200` aktive + `1.900` indexiert archivierte) und `1.649` Kausalkanten** bei **`0` gebrochenen Kanten**, **`0` biografischen Widersprüchen** und **`0` automatisch geklonten Fertigkeiten** über **`795` verarbeitete Nachlässe**, **`278` Berufsvariationen**, **`78` physische Dokumente**, **`99` kulturelle Umdeutungen**, **`12` Monumente (`10` mit vergessenem Autor, `83,3 %`)** und **`12` konflikthafte Familiennarrative**. Im gepaarten Live-Dialog mit Dual-LLM (`command-a` + `command-r7b`) weben die NPCs über drei Jahrhunderte (`1200 → 1500`) hinweg Monumente, Linienkonflikte und geerbte Technologien organisch in ihre Rede ein, steigern die lexikalische Vielfalt (*Type-Token Ratio*) von `0,5484` auf **`0,7730` (`+41,0 %`)** und liefern `llm_verified`-Biografien und -Genealogien (wie die **Familie Thorne**: `44` lebende, `17` verstorbene Mitglieder, `8` Generationen, `179` Ereignisse) mit `grounding_score = 1,00`.

**Schlüsselwörter:** *Emergente Kausalgeschichte, Gerichtete Azyklische Graphen (DAG), Soziale Epistemologie, Propaganda und Gerüchte, 7-Schichten-Generationenkontinuität, Kollektives Gedächtnis, Monumente und Historisches Vergessen, Ökonomische Vererbung, Institutionen als Externes Gedächtnis.*

---

## 1. Wissenschaftliche Motivation: Jenseits des flachen *Logs* und des Generationenklons

Wenn eine Multi-Agenten-Simulation nur wenige simulierte Tage umfasst — wie in *Smallville* [1] oder in der Serie v1 von Aethelgard —, genügen ein chronologisches Ereignisprotokoll und ein individuelles episodisches Gedächtnis zur Wahrung der Kohärenz. Überschreitet man jedoch die Grenze ganzer Generationen (25, 125 oder 300 Jahre), treten vier klassische Versagensmuster zutage, die in der Literatur zu Sozialsimulation, kollektivem Gedächtnis und computergestützter Geschichtswissenschaft dokumentiert sind [2, 3, 4, 5]:

1. **Flache Protokolle ohne Kausalstruktur:** Das bloße Ablegen von Zeichenketten wie *„Tag 15: Eine Subvention wurde beschlossen“* verhindert die Rekonstruktion, *warum* abgestimmt wurde (ein Sturm im Bauernhof-Biom unterbrach die Mehlrouten), *wer* Handelnder gegenüber bloßem Augenzeugen war und *welche* verzögerten Folgen ausgelöst wurden (Propaganda einer Handelsfraktion und regionaler Vertrauensverlust). Wie Pearl [6] formalisiert, verlangt Kausalität explizite gerichtete Kanten und prüfbare Vorbedingungen, nicht bloße zeitliche Abfolge.
2. **Kollaps zwischen Weltwahrheit und sozialem Glauben:** Überschreibt ein Gerücht oder eine Propagandakampagne das historische Register — oder bleibt umgekehrt ohne jede operative Konsequenz —, geht die fruchtbarste Spannung menschlicher Geschichte verloren: das Nebeneinander dessen, was **tatsächlich geschah**, und der **verzerrten Versionen**, die in einer Gemeinschaft kursieren und deren Handels- wie Politikentscheidungen steuern [7, 8].
3. **Der Irrtum des „biologischen Klons“ bei der Vererbung:** Viele Langzeitsimulatoren vereinfachen den Generationswechsel, indem sie Attribute, Fertigkeiten und Überzeugungen des Elternteils auf das Kind kopieren. In der von Boyd & Richerson [9] und Henrich [10] untersuchten menschlichen Kulturevolution gilt jedoch: **Materielles und soziales Erbe ist nicht identisch mit prozeduralem Lernen**. Ein Kind kann eine Backstube, ein Guthaben und ein Rezeptheft erben; ohne eigene Übung und aktives Studium verfällt oder erlischt die Fertigkeit jedoch — und entscheidet es sich für einen anderen Beruf, hinterfragt eine Tradition oder verkauft die Werkstatt, entsteht genuine historische Variation.
4. **Künstliche Unsterblichkeit oder destruktives Löschen der Vergangenheit:** Entweder löschen Simulatoren alte Ereignisse aus dem RAM (und zerreißen damit den historischen Kausalbaum), oder jedes Monument und jede Tradition verharrt jahrhundertelang unverändert mit lückenlos bekannter Urheberschaft — im direkten Widerspruch zur realen Dynamik von kommunikativem und kulturellem Gedächtnis nach Halbwachs [3], Assmann [4] und Nora [5].

---

## 2. Integrierte Architektur: `WorldHistoryEngine` + `GenerationalContinuityEngine`

**Abbildung 1** zeigt den vollständigen Aufbau beider Engines samt ihrer exakten Schnittstellenverträge. Entscheidend ist die Richtung des Wahrheitsflusses: **Die Welt erzeugt strukturierte Fakten in `WorldHistoryEngine` und reale Transformationen in `GenerationalContinuityEngine`, BEVOR irgendein Historiker oder LLM sie erzählt**.

![Architektur der Kausalen Geschichte, Divergenter Wahrnehmungen und 7-Schichten-Kontinuität](images/v2_02_fig01_arquitectura_historia_y_7_capas.svg)

*Abbildung 1. Technisches Schema von [`WorldHistoryEngine`](../../../core/world_history.py) (oben: typisierte Aufzeichnung in 36 epistemischen Profilen, Trennung Objektiver Fakt vs. Soziale Wahrnehmung, bidirektionaler Kausalgraph und zerstörungsfreies indexiertes Archiv) gekoppelt an [`GenerationalContinuityEngine`](../../../core/generational_continuity.py) (unten: Invariante ERBEN ≠ LERNEN und die 7 Schichten der Generationenkontinuität).*

---

## 3. Der Kausalgraph der Ereignisse und die Epistemologie der Evidenz (`core/world_history.py`)

### 3.1. Anatomie von `HistoricalEvent` und die 36 Epistemischen Profile

Jedes relevante Ereignis aus einem beliebigen Subsystem (Ökonomie, Klima, Versammlung, Verwandtschaft, Wissenschaft, Institutionen, Kultur, Diplomatie) materialisiert sich als [`HistoricalEvent`](../../../core/world_history.py#L19-L48) mit monotoner Kennung `evt_<tick:06d>_<seq:04d>`. Vor der Einfügung reichert [`_enrich_context()`](../../../core/world_history.py#L70-L105) den Datensatz automatisch aus dem realen Zustand des `WorldServer` an:
- **Biom-Auflösung:** Übergab der Aufrufer `region="global"`, löst die Methode das tatsächliche Biom über `ws.locations[location_id].region` auf.
- **Genealogische Familienauflösung:** Verknüpft automatisch `family_name` jedes lebenden oder dynamisch geborenen Beteiligten (`ws.kinship.dynamic_npcs`).
- **Strikte Trennung zwischen Akteuren und Augenzeugen (PFC §16.3):** Erfasst bis zu `4` im Raum anwesende Personen, die **nicht** an der Handlung beteiligt waren, und vermerkt sie in `evidence["witnesses"]` sowie `participant_roles[occ] = "witness"`, damit der Welthistoriker Anwesenheit erwähnen kann, **ohne jemals kausale Verantwortung zuzuschreiben**.

Anders als ein binäres *Log*, in dem jede Meldung dieselbe Zuverlässigkeit besitzt, ordnet [`_DEFAULT_EVENT_PROFILES`](../../../core/world_history.py#L110-L147) **`36` Ereignistypen** ein epistemisches Tripel `(sources, certainty, duration_ticks)` zu, das die gesamte Geschichte in **drei Gewissheitsbänder** (`hecho_confirmado`, `testimonio`, `rumor_o_indicio`) gliedert:

| Epistemisches Band | Bereich von `certainty` | Beispiele für `event_type` in `_DEFAULT_EVENT_PROFILES` | Heterogene Primärquellen | Typische Dauer |
| :--- | :---: | :--- | :--- | :---: |
| **`hecho_confirmado`** *(bestätigter Fakt)* | **`0,80 – 1,00`** | `founding` (`0,99`), `monument` (`0,99`), `political_law` (`0,98`), `death_legacy` (`0,98`), `birth` (`0,98`), `invention` (`0,97`), `rule_extension` (`0,98`), `economic_crisis` (`0,94`), `conflict` (`0,85`) | `assembly_record`, `institutional_archive`, `civil_registry`, `market_ledger`, `scientific_trial`, `civic_inscription`, `sandbox_audit` | `1 – 96` Ticks |
| **`testimonio`** *(Zeugnis)* | **`0,50 – 0,79`** | `society_divergence` (`0,74`), `knowledge_loss` (`0,72`), `cultural_shift` (`0,70`), `crime` (`0,68`), `scandal` (`0,64`) | `witness_testimony`, `oral_tradition`, `community_report`, `trade_caravan_report` | `1 – 96` Ticks |
| **`rumor_o_indicio`** *(Gerücht / Indiz)* | **`< 0,50`** | `family_narrative` (`0,45`), `rumor_indication` (`0,42` Propaganda/Gerücht; `0,38` Legende) | `oral_tradition`, `family_memory`, `unverified_rumor` | `1 – 12` Ticks |

### 3.2. Bidirektionaler Kausalgraph und Zerstörungsfreies Indexiertes Archiv

Wird ein Ereignis mit `causes=[...]` verzeichnet, aktualisiert [`record_event()`](../../../core/world_history.py#L211-L215) über `self.get_event(cid)` automatisch die inverse Liste `consequences` jedes Ursachenknotens — **selbst dann, wenn diese Ursache bereits ins historische Kaltarchiv verschoben wurde**.

Überschreitet `len(self.event_order)` die Grenze `self.max_events`, löscht die Engine den Eintrag niemals: [`_archive_oldest_event()`](../../../core/world_history.py#L223-L244) entnimmt das älteste Ereignis dem aktiven Fenster `self.events`, bewahrt es vollständig in `self.archived_events[oldest_id]` auf und ergänzt einen kompakten Indexeintrag in `self.archived_digests`. Sowohl [`trace_causal_ancestry()`](../../../core/world_history.py#L399-L428) als auch [`trace_causal_descendants()`](../../../core/world_history.py#L430-L459) führen eine transparente bidirektionale Breitensuche (BFS bis Tiefe `8`) über `events ∪ archived_events` aus:

```mermaid
flowchart TD
    IN["Neues Ereignis (Klima / Ökonomie / Gesetz / Nachlass / Erfindung)"] --> ENR["_enrich_context() + _DEFAULT_EVENT_PROFILES"]
    ENR --> REC["record_event(): erzeugt evt_TTTTTT_NNNN in self.events"]
    REC --> LINK["Bidirektionale Verknüpfung causes <-> consequences (über get_event())"]
    LINK --> CHK{"len(event_order) > max_events ?"}
    CHK -->|"Nein"| ACT["Verbleibt im aktiven Fenster self.events"]
    CHK -->|"Ja"| ARCH["_archive_oldest_event()"]
    ARCH --> STORE["Verschiebt Knoten intakt in archived_events + Zusammenfassung in archived_digests"]
    STORE --> QUERY["trace_causal_ancestry() / descendants() / query_events(include_archived=True)"]
    ACT --> QUERY
    QUERY --> ZERO["Auf 300 Jahre verifizierte Invariante: 1.900 archiviert · 0 gebrochene Kanten"]
```

### 3.3. Strikte Trennung: Objektiver Fakt vs. Soziale Wahrnehmung mit Realer Wirkung

Ein zentraler Beitrag der Blöcke 2 und 13 ist [`propagate_social_perception()`](../../../core/world_history.py#L305-L394). Interpretiert eine Fraktion, Familie oder ein Zeuge einen Vorgang verzerrt (`distortion_type ∈ {"accurate", "interpretation", "rumor", "propaganda", "legend"}`), führt die Engine **vier gekoppelte Operationen aus, ohne je die objektive Wahrheit zu korrumpieren**:

```mermaid
sequenceDiagram
    participant Faction as "Beobachter (Fraktion / Familie)"
    participant Hist as "WorldHistoryEngine"
    participant Cont as "GenerationalContinuity"
    participant Cortex as "BiTemporalMemoryStore (Agenten)"
    participant Historian as "WorldHistorian (Nur-Lese)"

    Faction->>Hist: propagate_social_perception(event_id, belief, "propaganda", target="Bruno", trust_delta=-0.35)
    Hist->>Hist: record_perception() -> ev.perceptions[observer] (objektives action_summary INTAKT)
    Hist->>Cont: update_regional_reputation(region="granja", entity="Bruno", delta=-0.35)
    Cont-->>Cont: commercial_bias aktualisiert in [-0.35, +0.35]
    Hist->>Cortex: assert_fact(Bruno, "alerta_estafa", belief, source="social_transmission", confidence=0.45)
    Hist->>Hist: record_event("rumor_indication", causes=[event_id], certainty=0.42)
    Historian->>Hist: reconstruct_event_dossier(event_id)
    Hist-->>Historian: truth_vs_perceptions { objective_fact, divergent_versions, has_social_distortion=True }
```

Auf diese Weise **entfaltet Propaganda reale Konsequenzen** in der Simulation (sie belastet Brunos regionale Reputation im Biom `granja` mit `trust_delta = -0,35`, speist eine `alerta_estafa` mit Konfidenz `0,45` in das bitemporale Gedächtnis von bis zu `4` hydrierten Agenten ein, was Preise und Verträge beeinflusst, und erzeugt einen Kausal-Kindknoten `rumor_indication` mit Gewissheit `0,42`), während der objektive Fakt (`evt_001440_0003`: *Annahme der Notbeihilfe mit 6 gegen 0 Stimmen*) für die forensische Prüfung unangetastet bleibt.

---

## 4. 7-Schichten-Generationenkontinuität: Was Vererbt, Was Gelernt und Was Verloren Wird

Beim Tod eines Bewohners erstellt [`GenerationalContinuityEngine.process_npc_death_legacy()`](../../../core/generational_continuity.py#L506-L835) ein prüfbares Protokoll über **sieben getrennte Schichten**, das die generationenübergreifende Weitergabe steuert, ohne den verstorbenen Agenten jemals künstlich zu klonen.

### 4.1. Zentrale Invariante (§12.3): ERBEN ≠ LERNEN

| Dimension der Figur | Automatisch beim Tod vererbt? | Exakter Mechanismus in `core/generational_continuity.py` | Historische Konsequenz |
| :--- | :---: | :--- | :--- |
| **Geldvermögen** | **Ja** *(gemäß Epochenregime)* | `primogeniture` (`100 %` Haupterbe) · `equal_split` (gleiche Aufteilung unter allen lebenden Erben) · `communal_trust` (`50 %` Gemeindekasse + `50 %` verteilt) | Ermöglicht den Vergleich mittelalterlicher Vermögenskonzentration, antiker Erbteilung und orbitalen Gemeinfonds |
| **Kredite, Verträge & Besitz** | **Ja** | Übergang der Rechtsträgerschaft in `agency_toolbox.loans` (`Schuldner`/`Gläubiger -> primary_heir`), Werkstätten & Parzellen (`LocationSpace.owner_npc`, `BuildablePlot.builder_id`); Ausfall ohne Erben | Schulden und Immobilien überdauern Generationen; Nachkommen können sie freiwillig veräußern (`transfer_or_sell_property()`) |
| **Familienruf & soziales Netz** | **Ja** | `inherited_reputations[family_name]` + `regional_reputations[region]` (`get_effective_reputation()`, Bias `[-0,35, +0,35]`) + geschütztes Gedächtnis (`protected_landmark = True`) bei bis zu `7` Nahestehenden | Eine Linie trägt Prestige oder wirtschaftliches Stigma im lebenden Gedächtnis der Gemeinschaft weiter |
| **Hefte, Pläne & physische Dokumente** | **Ja** *(materieller Besitz)* | `InheritedDocument` überträgt `owner_npc` auf den Erben oder verbleibt in Obhut von `InstitutionalRecord.stored_doc_ids` | Ein Heft im Regal zu besitzen verleiht **nicht** automatisch die Fertigkeit |
| **Ausführbare Fertigkeiten (`SkillLibrary`)** | **NEIN (`skills_auto_cloned_to_heir = False`)** | Der Erbe oder ein Institutionsmitglied muss [`study_inherited_document()`](../../../core/generational_continuity.py#L837-L892) aufrufen, wodurch die `ExecutableSkill` mit **`mastery_level = 0,24`** (`24 %`) und `times_practiced = 0` rekonstruiert wird | **Realer Wissensverlust** (`lost_individual_skills`): Hat niemand die Technik zu Lebzeiten erlernt und wurde sie nicht in einem aktiven Archiv dokumentiert, geht sie mit dem Tod des Meisters verloren |
| **Berufung, Fraktion & Traditionen** | **NEIN** *(Generationenautonomie)* | [`change_generational_vocation()`](../../../core/generational_continuity.py#L894-L918), [`change_political_faction()`](../../../core/generational_continuity.py#L1017-L1052), [`abandon_cultural_tradition()`](../../../core/generational_continuity.py#L983-L1015) sowie Lebenszyklus `evolve_npc_life_goals()` (`Lehrling → Spezialist → Meister → Mäzen/Mentor`) | Kinder können Handwerk, politische Fraktion und Bräuche ihrer Eltern fortführen, abwandeln oder ablehnen |

### 4.2. Institutionen als Externes Gedächtnis, Lebende Kultur und Monumente mit Vergessen

**Abbildung 2** veranschaulicht den langfristigen historischen Zyklus, der die Schichten 4, 5, 6 und 7 über mehrere Generationen auf demselben Platz miteinander verknüpft:

![Generationenentwicklung von Monumenten, institutionellem Archiv und Autorenvergessen über Jahrhunderte](../images/v2_02_monumento_olvido_y_legado.jpg)

*Abbildung 2. Visuelle Darstellung des Übergangs vom kommunikativen zum kulturellen Gedächtnis in `GenerationalContinuityEngine`: Ein frisch errichtetes Monument neben Zunftwerkstätten (links) begleitet zunächst das Heranwachsen einer Archiv-Schule, die Hefte und Baupläne hütet (Mitte), und überdauert Jahrhunderte später moosbedeckt (rechts), wenn sein ursprünglicher Urheber längst vergessen ist (`author_known = False`), während Handwerk und Technik weiterleben.*

Das folgende Zustandsdiagramm formalisiert die überprüfbaren Übergänge dieser vier überindividuellen Kontinuitätsträger:

```mermaid
stateDiagram-v2
    state "Institution (InstitutionalRecord)" as INST {
        [*] --> GildeOderWerkstatt: founded_tick (guild / workshop)
        GildeOderWerkstatt --> SchuleAkademie: >=3 Mitglieder, >=2 Dok., >=10 Jahre (evolve_institutions_cycle)
        GildeOderWerkstatt --> Aufgeloest: 0 lebende Mitglieder nach >=15 Jahren
        SchuleAkademie --> Aufgeloest: organische Auflösung oder Krise
        Aufgeloest --> VerlorenesArchiv: Dok. ohne Nachfolger/Eigentümer -> lost_knowledge_records
    }

    state "Monument (MonumentRecord)" as MON {
        [*] --> AutorBekannt: erect_monument() · author_known=True (Gewissheit 0,99)
        AutorBekannt --> AutorVergessen: Alter >= 50 Jahre (multiscale_engine.py L1253) -> author_known=False
        AutorVergessen --> LiveDialog: conversational_arbiter.py L1335 ("kaum noch jemand weiß, wer es errichtete")
    }

    state "Kulturpraktik (CulturalPractice)" as CULT {
        [*] --> AktivePraktik: Gründungsbrauch oder birth_emergent_cultural_practice()
        AktivePraktik --> AktivePraktik: reinterpret_practice() je Generation (cultural_shift)
        AktivePraktik --> Ausgestorben: abandon_cultural_tradition() ohne lebende Praktizierende
    }
```

Die vier direkt im Quellcode verifizierten Mechanismen lauten:
1. **Institutionelle Evolution und Auflösung ([`evolve_institutions_cycle()`](../../../core/generational_continuity.py#L452-L504) und [`dissolve_institution()`](../../../core/generational_continuity.py#L341-L400)):** Eine reife Gilde oder Werkstatt (`≥ 10` Jahre), die `≥ 3` lebende Mitglieder und `≥ 2` verwahrte Dokumente vereint, steigt organisch zu `kind = "school"` (*Schule und Gilde*) auf. Verliert hingegen eine während der Simulation gegründete Institution nach `≥ 15` Jahren alle lebenden Mitglieder, löst sie sich auf und **alle Dokumente ohne Nachfolgeinstitution oder Privateigentümer gehen endgültig verloren** (`institutional_archive_loss`).
2. **Lebende Kultur im Wandel ([`birth_emergent_cultural_practice()`](../../../core/generational_continuity.py#L1145-L1180) und [`reinterpret_practice()`](../../../core/generational_continuity.py#L419-L450)):** Bräuche sind keine statischen Etiketten; sie entstehen aus Erfindungen oder gemeisterten Krisen, erfahren von Generation zu Generation kausale Umdeutungen (`previous_meaning → new_meaning`) und können aussterben, wenn Jüngere sie aufgeben (`is_extinct = True`).
3. **Physische Monumente und Autorenvergessen ([`erect_monument()`](../../../core/generational_continuity.py#L1054-L1092) und [`core/multiscale_engine.py#L1250-L1253`](../../../core/multiscale_engine.py#L1250-L1253)):** Ein Monument wird mit Gewissheit `0,99` (`civic_inscription`) registriert; nach Überschreiten der Schwelle von **`50` Jahren** (`tpy_gen * 50`, zwei Generationen) schaltet die Engine `m_rec.author_known = False`. Ab diesem Zeitpunkt injiziert das Live-Dialogmodul ([`core/conversational_arbiter.py#L1335`](../../../core/conversational_arbiter.py#L1335)) automatisch den Zusatz *„(obwohl kaum noch jemand weiß, wer es errichtete)“* (*„aunque ya pocos recuerdan quién lo levantó“*), sobald ein Bürger über das Bauwerk spricht.
4. **Konflikthafte Familiennarrative ([`record_conflicting_family_narrative()`](../../../core/generational_continuity.py#L1094-L1143)):** Jede Linie kann eine mündliche Gegenerinnerung gegen das offizielle Archiv oder eine andere Familie bewahren (`stance ∈ {"heroic_memory", "grievance", "disputed_credit", "counter_official"}`), die zugleich als `FamilyNarrativeRecord`, als divergente Wahrnehmung am Ursprungsereignis und als Ereignis `family_narrative` mit Gewissheit `0,45` verzeichnet wird.

---

## 5. Multiskalige Empirische Validierung: Von 90 Tagen bis 300 Jahre in Aethelgard

Um zu prüfen, ob diese Architektur ohne Leistungsabfall und ohne Invariantenverletzung skaliert, führten wir die offizielle Versuchsreihe [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) (`seed=2026`) über vier Schlüsselhorizonte aus (`CS-01` 90 Tage, `CS-03` 25 Jahre, `CS-04` 125 Jahre und `CS-05` 300 Jahre mit Aktivfenster-Obergrenze `max_events = 1200`, um echte Kaltarchivierung zu erzwingen). **Abbildung 3** fasst die vollständige empirische Kurve zusammen.

![Reale Empirische Skalierung von 90 Tagen bis 300 Jahre — Kausalgraph, Archiv und 7 Schichten](images/v2_02_fig02_escalado_grafo_causal_y_archivo.svg)

*Abbildung 3. 100 % reale empirische Messwerte aus [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`). Panel A: Skalierung aktiver vs. archivierter Ereignisse (`1.200 + 1.900 = 3.100` in `CS-05`) und Kausalkanten (`6 → 1.649`) bei `0` gebrochenen Kanten. Panel B: quantitative Akkumulation der 7 Generationenschichten und `0` biografische Widersprüche über alle 4 Horizonte.*

### 5.1. Verifizierte Vergleichstabelle (90 Tage → 300 Jahre)

| Verifizierte Metrik (`seed=2026`) | `CS-01` (`90 Tage`) | `CS-03` (`25 Jahre`, 1 Gen.) | `CS-04` (`125 Jahre`, 5 Gen.) | `CS-05` (`300 Jahre`, 3 Jahrh.) |
| :--- | :---: | :---: | :---: | :---: |
| **End-Kalenderjahr** | `1200` | `1225` | `1325` | `1500` |
| **Lebende Bevölkerung / Verstorbene kumuliert (`✝`)** | `205` / `0` | `193` / `47` | `218` / `313` | `260` / `795` |
| **Ereignisse gesamt (Aktiv + Archiviert)** | `20` (`20 + 0`) | `173` (`173 + 0`) | `1.153` (`1.153 + 0`) | **`3.100` (`1.200 + 1.900`)** |
| **Kausalkanten (Verknüpfungsquote / Gebrochen)** | `6` (`40,0 %` / **`0`**) | `60` (`41,0 %` / **`0`**) | `582` (`45,8 %` / **`0`**) | **`1.649`** (`42,1 %` / **`0`**) |
| **Epistemische Bänder (Bestät. / Zeugn. / Gerücht)** | `18 / 0 / 2` | `164 / 8 / 1` | `1.100 / 48 / 5` | `1.134 / 62 / 4` *(im Aktivfenster)* |
| **Verarbeitete Nachlässe in 7 Schichten** | `0` | `47` | `313` | **`795`** |
| **Auto-geklonte Fertigkeiten (`zero_auto_cloned_skills`)** | **`0` (`True`)** | **`0` (`True`)** | **`0` (`True`)** | **`0` (`True`)** |
| **Autonome Berufsvariationen** | `0` | `4` | `97` | **`278`** |
| **Geerbte / verwahrte physische Dokumente** | `0` | `6` | `37` | **`78`** |
| **Aktive Kulturpraktiken / Umdeutungen** | `2` / `0` | `4` / `3` | `7` / `23` | **`12` / `99`** |
| **Errichtete Monumente / Mit vergessenem Autor** | `1` / `0` (`0 %`) | `1` / `0` (`0 %`) | `6` / **`4` (`66,7 %`)** | **`12` / `10` (`83,3 %`)** |
| **Konflikthafte Familiennarrative** | `1` | `1` | `5` | **`12`** |
| **Biografische Widersprüche** | **`0`** | **`0`** | **`0`** | **`0`** |
| **Zugriff des Historikers auf archiviertes Ereignis** | k. A. | k. A. | k. A. | **`True`** (`archived=True`) |

Drei Befunde verdienen besondere Beachtung:
1. **Strukturelle Stabilität des Kausalgraphen (`40,0 % – 45,8 %` verknüpft, `0` Brüche):** Selbst wenn `CS-05` `1.900` Ereignisse archiviert (`61,3 %` der dreihundertjährigen Geschichte), bleibt die kausale Rückverfolgbarkeitsquote stabil und **keine einzige der `1.649` Kanten bricht** — eine direkte Bestätigung des zerstörungsfreien indexierten Archivdesigns.
2. **Echte Generationen-Diversifikation:** `35,0 %` der über `300` Jahre kumulierten Generationswechsel (`278` Berufsvariationen bei `795` Nachlässen) entfallen auf freiwillige Handwerkswandel, sodass die Gesellschaft nicht in geklonten Kasten des Jahres `1200` erstarrt.
3. **Realistische Vergessenskurve bei Monumenten:** In `CS-04` (`125` Jahre) verlieren die vier ältesten Monumente (`Bogen der Flusspresse` von `1200` sowie die Gedenksteine von `1225`, `1250` und `1275`) die Erinnerung an ihren Urheber (`author_known = False`), während die beiden jüngeren (`1300` und `1325`) ihn noch kennen (`author_known = True`). Nach `300` Jahren (`CS-05`) sind `10` der `12` Monumente (`83,3 %`) in den Bereich anonymer Erinnerung übergegangen.

---

## 6. Wörtliche Forensikfälle und Live-Validierung mit Dual-LLM (`command-a` + `command-r7b`)

Über aggregierte Kennzahlen hinaus belegen **Abbildung 4** und die folgenden Originalauszüge, wie sich Kausalität, Propaganda, Dynastien und Monumente in **reale historische Spuren und lebendige Dialoge** übersetzen (sowohl deterministisch als auch über den an FreeLLMAPI angebundenen Dual-LLM-Router).

![Reale Forensikfälle — Dossier §18.2, Dynastie Thorne und Monument-Vergessenschronologie](images/v2_02_fig03_dossier_y_dinastia.svg)

*Abbildung 4. Panel A: exakte Rekonstruktion des Kausaldossiers PFC §18.2 in `CS-01` (`[evt_001440_0001]` + `[evt_001440_0002]` → `[evt_001440_0003]` → `[evt_001442_0004]`), Monument und Live-Probe von `Bruno` (`command-a`). Panel B: realer Stammbaum der `Familie Thorne` (`8` Generationen) und exakte Chronologie der `6` Monumente aus `CS-04` mit der `50`-Jahre-Vergessensschwelle.*

### 6.1. Kausaldossier PFC §18.2 und Historischer Live-Dialog über Monumente & Konflikte (`CS-01`, Jahr `1200`)

Das für `[evt_001440_0003]` rekonstruierte Dossier belegt die vollständige Kausalkette:
- **Direkte Ursachen (`depth = 1`):** `[evt_001440_0001]` (*Wetterbedingte Routensperre in `bosque`: Knappheit an `madera_roble`*) und `[evt_001440_0002]` (*Sturm in `granja` und `bosque`: Knappheit an `trigo`, `harina` und `madera_roble`*, Gewissheit `0,94`).
- **Zentraler objektiver Fakt (`certainty = 0,98`, `hecho_confirmado`):** `[evt_001440_0003]` — *„Gesetzgebende Abstimmung ‚Kommunale Mehl- und Getreidebeihilfe‘ (Antrag von Bruno): ANGENOMMEN (6 Ja / 0 Nein / 1 Enth.). Kommunale Mehl- und Getreidebeihilfe für 7 Tage aktiviert (-20,0 MP Kasse, +8 Einh. Vorrat).“*
- **Wahrnehmungs-Verzweigung (`certainty = 0,42`, `rumor_o_indicio`):** `[evt_001442_0004]` — Propaganda der `Spekulanten-Handelsfraktion` (*„Man munkelt, Bruno habe während des Sturms im Bauernhof-Biom Mehlsäcke zurückgehalten, um das Brot zu verteuern“*, `trust_delta = -0,35`).
- **Live-Vergleich historischer Dialoge (Tag 45–90, nach Errichtung des *Kornspeicher-Steins von Oakhaven* und Registrierung des Narrativs der *Linie Miller*):**
  - **Deterministische Heuristik-Engine (`TTR = 0,5484`):** zitiert das Monument (`say_quotes_monument = True`, `whisper_quotes_monument = True`) und den Streit (`say_quotes_dispute = True`) wörtlich: *„In der mündlichen Erinnerung der Linie Miller besteht der Streit gegen `official_archive` fort: ‚Es waren die Bäcker der Backstube, und nicht die Kaufleute des Platzes, die Oakhaven ohne Spekulation trugen.‘“*
  - **Live-Dual-LLM (`command-a` primär + `command-r7b` sekundär, `Ø TTR = 0,7730`, `+41,0 %` lexikalische Vielfalt, aus dem spanischen Simulationslauf ins Deutsche übertragen):**
    - **Bruno (`command-a | primary`):** *(Bruno lehnt sich in seinem Stuhl zurück und blickt den Reisenden mit einer Mischung aus Stolz und Melancholie an)* *„Der Kornspeicher-Stein von Oakhaven ist nicht bloß ein Monument, sondern ein Mahnmal für die Standhaftigkeit unseres Handwerks. In Zeiten der Knappheit, als die Kaufleute das Korn zur Spekulation horteten, haben die Bäcker der Backstube — darunter meine Vorfahren…“*
    - **Hal (`command-r7b | fast`, Zweitsprecher im selben Raum):** *„Der Kornspeicher-Stein von Oakhaven ist ein Mal, das an Bruno, Hals Vater, erinnert. Der Mehlsturm ist eine Legende darüber, wie die Bäcker der Backstube, darunter Hal, Oakhaven am Leben hielten…“*
    - **Nächtliche *Dreaming*-Konsolidierung (`llm_dreaming_synthesis`):** *„Die Versorgungskrise nach dem Sturm stärkte das Gewicht des Vermächtnisses der Linie Miller bei der Verteidigung der Gemeinschaft gegen Spekulation und verankerte den Kornspeicher-Stein…“*

### 6.2. Biografie eines Verstorbenen Ahnen vs. Nachkomme mit Berufsvariation (`CS-03`, Jahr `1225`)

Nach `25` Jahren (`47` verarbeitete Todesfälle) demonstriert der Kontrast zweier verifizierter Biografien (`grounding = 1,00`) Kontinuität ohne Klonen:
- **Verstorbener Ahne (`Bruno`, `Familie Miller`):** stirbt im Alter von `73` Jahren an Altersschwäche (`has_legacy = True`, `7` Ereignisse, Protagonist in `6`, bloßer Zeuge in `0`) und hinterlässt drei lebende Nachkommen (`Gervasio`, `Hal`, `Lia`).
- **In der Simulation geborener Nachkomme (`Aarón`, `24` Jahre, `llm_verified`, `4` `[evt_...]`-Zitate):**
  > *„Aarón, geboren im Jahr 1201 `[evt_035040_0003]`, stammte von Clotilde und Kaelen ab, Mitgliedern der Schneidergilde…“*  
  Obwohl er in die `Schneidergilde` (*Gremio Costurero*) hineingeboren wurde, lautet sein verifizierter Erwachsenenberuf **`Taxator und Zollverwalter`** (Lebensphase `especialista`) — ein direkter Nachweis autonomer Berufsvariation. Im Live-Interview im Jahr `1225` (`command-a`) verbindet er sein Familiengedächtnis mit den neuen Werkstoffen seiner Generation: *„Von meiner Familie erbte ich die Zähigkeit, Planen zu nähen, die jedem Sturm trotzen, und in meinem Beruf schätzen wir heute neue Legierungen umso mehr…“*

### 6.3. Dynastie über 8 Generationen (`CS-04`, Jahr `1325`) und Dreihundertjähriges Gedächtnis (`CS-05`, Jahr `1500`)

- **Herausragende Dynastie in `CS-04` — `Familie Thorne`:** `44` lebende Mitglieder, `17` Verstorbene (`✝`), **`8` dokumentierte Generationen** von den Gründern `Ronald` und `Remedios` (Gen 1) über `Jarek`, `Nalia` und `Braulio` (Gen 2) bis zu den Nachfahren von `1325`, mit `179` prüfbaren Ereignissen und einer `llm_verified`-Genealogie, die `14` exakte `[evt_...]`-Zitate verknüpft (darunter `Pau [evt_4134720_1061]` und `Hugo [evt_4134720_1065]` beim Eintritt in ihre neue Lebensphase im Jahr `1318`).
- **Live-Dialog 300 Jahre später (`CS-05`, Jahr `1500`, `Gael 276` via `command-a`):**
  > *(Gael 276 lehnt sich mit mehlbestäubten Händen auf…)* *„Erfindungen sind wie Brot: Jede Generation gibt ihre eigene Note hinzu, doch der Kern bleibt derselbe. Monumente hingegen sind wie Meeressteinzeug…“*  
  Drei Jahrhunderte nach dem Gründungsbäcker `Bruno` bewahrt ein neuer Bäcker die handwerkliche Stimme seines Standes und bezieht sich zugleich auf neu entstandene Werkstoffe und alte Monumente, deren ursprünglicher Urheber längst im historischen Vergessen versunken ist (`10/12` vergessene Autoren).

---

## 7. Bekannte Grenzen und Brücke zu den Folgeartikeln

1. **Obergrenze der Archiv-Digests (`archived_digests`):** Während `self.archived_events` 100 % der archivierten Ereignisse vollständig im Speicher und in SQLite vorhält (was selbst nach `1.900` Archivierungen `0` gebrochene Kanten ermöglicht), führt der Schnellindex `self.archived_digests` ein gleitendes Fenster der `2.000` jüngsten Digests (`core/world_history.py#L243-L244`), um das JSON-Gewicht leichter API-Antworten zu begrenzen; bei jahrtausendelangen Simulationen (`> 5.000` Jahre) empfiehlt sich eine direkt paginierte, indexierte SQLite-Abfrage auf `archived_events`.
2. **Feste Schwelle für Autorenvergessen (`50` Jahre):** Der Übergang von `author_known = True` zu `False` nutzt derzeit eine einheitliche deterministische Zweigenerationenschwelle (`50` Jahre); eine naheliegende Erweiterung moduliert diese Schwelle nach der Präsenz aktiver institutioneller Archive (Buchdruck oder Bibliothek bewahren Urheberschaft länger als rein mündliche Überlieferung).
3. **Brücke zu V2-03, V2-05 und den Langzeit-Fallstudien:**
   - In **[V2-03 (🇪🇸)](../03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md)** zeigen wir, wie Schicht 6 (*geerbte Dokumente und Wissensverlust*) direkt an autonome Wissenschaft, komponierbare Erfindungen, technische Wiederentdeckung und die Sandbox-DSL gekoppelt ist.
   - In **[V2-05 (🇪🇸)](../05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** analysieren wir, wie der **Welthistoriker (§16)** diesen Kausalgraphen im strikten Nur-Lese-Modus auswertet und sein mathematisches *Fact-Checking Gate* anwendet (`14/14` akzeptierte `llm_verified`-Chroniken mit `grounding = 1,00`).
   - In **[CS-03 (🇪🇸)](../estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md)** und **[CS-04 (🇪🇸)](../estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)** untersuchen wir im Detail die vollständigen Fünfjahres- und Generationsreihen auf Aethelgard.

---

## 8. Wissenschaftliche Referenzen, Quellcode und Datensätze

### 8.1. Wissenschaftliche und Technische Literatur

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* UIST 2023 / arXiv:2304.03442. https://arxiv.org/abs/2304.03442
2. **Turchin, P., Currie, T. E., Whitehouse, H., François, P., Feeney, K., Mullins, D., Hoyer, D., et al. (2018).** *Quantitative Historical Analysis Uncovers a Single Dimension of Complexity That Structures Global Variation in Human Social Organization (Seshat Global History Databank).* PNAS, 115(2), E144–E151. https://doi.org/10.1073/pnas.1708800115
3. **Halbwachs, M. (1950 / 1992).** *On Collective Memory* (Hrsg. u. übers. L. A. Coser). University of Chicago Press.
4. **Assmann, J. (2008).** *Communicative and Cultural Memory.* In A. Erll & A. Nünning (Hrsg.), *Cultural Memory Studies: An International and Interdisciplinary Handbook* (S. 109–118). De Gruyter. https://doi.org/10.1515/9783110207262.2.109
5. **Nora, P. (1989).** *Between Memory and History: Les Lieux de Mémoire.* Representations, 26, 7–24. https://doi.org/10.2307/2928520
6. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2. Aufl.). Cambridge University Press. https://doi.org/10.1017/CBO9780511803161
7. **Vosoughi, S., Roy, D., & Aral, S. (2018).** *The Spread of True and False News Online.* Science, 359(6380), 1146–1151. https://doi.org/10.1126/science.aap9559
8. **Bikhchandani, S., Hirshleifer, D., & Welch, I. (1992).** *A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades.* Journal of Political Economy, 100(5), 992–1026. https://doi.org/10.1086/261849
9. **Boyd, R., & Richerson, P. J. (1985).** *Culture and the Evolutionary Process.* University of Chicago Press.
10. **Henrich, J. (2004).** *Demography and Cultural Evolution: How Adaptive Cultural Processes Can Produce Maladaptive Losses — The Tasmanian Case.* American Antiquity, 69(2), 197–214. https://doi.org/10.2307/4128416
11. **North, D. C. (1990).** *Institutions, Institutional Change and Economic Performance.* Cambridge University Press. https://doi.org/10.1017/CBO9780511808678
12. **Ostrom, E. (2005).** *Understanding Institutional Diversity.* Princeton University Press. https://doi.org/10.2307/j.ctt7s7wm
13. **Piketty, T. (2014).** *Capital in the Twenty-First Century.* Harvard University Press. *(Vergleichsreferenz zu Erbrechtsregimen `primogeniture` vs. `equal_split` und intergenerationeller Vermögensverteilung.)*
14. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
15. **Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025).** *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956. https://arxiv.org/abs/2501.13956
16. **Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025).** *A-MEM: Agentic Memory for LLM Agents.* arXiv:2502.12110. https://arxiv.org/abs/2502.12110
17. **Sunstein, C. R. (2014).** *On Rumors: How Falsehoods Spread, Why We Believe Them, and What Can Be Done.* Princeton University Press.
18. **Grimm, V., Railsback, S. F., Vincenot, C. E., et al. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models.* JASSS, 23(2), 7. https://doi.org/10.18564/jasss.4259
19. **Mian et al. (2026).** *LLM-Based NPCs in Video Games: A Systematic Mapping Study.* arXiv:2611.05427. https://arxiv.org/abs/2611.05427

### 8.2. Direkte Rückverfolgbarkeit zu Quellcode, Tests und Datensätzen des Labors

- **Engine für Kausale Geschichte & Wahrnehmungen:** [`core/world_history.py`](../../../core/world_history.py) (`HistoricalEvent`, `WorldHistoryEngine`, `_enrich_context`, `_DEFAULT_EVENT_PROFILES`, `record_event`, `_archive_oldest_event`, `link_causal_chain`, `record_perception`, `propagate_social_perception`, `trace_causal_ancestry`, `trace_causal_descendants`, `query_events`).
- **Engine für 7-Schichten-Generationenkontinuität:** [`core/generational_continuity.py`](../../../core/generational_continuity.py) (`InheritedDocument`, `InstitutionalRecord`, `CulturalPractice`, `MonumentRecord`, `FamilyNarrativeRecord`, `GenerationalContinuityEngine`, `process_npc_death_legacy`, `study_inherited_document`, `evolve_institutions_cycle`, `dissolve_institution`, `reinterpret_practice`, `birth_emergent_cultural_practice`, `erect_monument`, `record_conflicting_family_narrative`, `change_generational_vocation`, `transfer_or_sell_property`, `abandon_cultural_tradition`, `change_political_faction`).
- **Monument-Alterung & Historischer Live-Dialog:** [`core/multiscale_engine.py#L1239-L1269`](../../../core/multiscale_engine.py#L1239-L1269) (`author_known = False` ab `≥ 50` Jahren in `L1253`), [`core/conversational_arbiter.py#L1325-L1350`](../../../core/conversational_arbiter.py#L1325-L1350) (Injektion von Monumenten und strittigen Narrativen in `/say` und `/whisper`), [`core/kinship_engine.py`](../../../core/kinship_engine.py) und [`memory/bi_temporal.py`](../../../memory/bi_temporal.py).
- **REST-API-Endpunkte für Geschichte & Kontinuität:** [`core/api_routes.py`](../../../core/api_routes.py) (`GET /api/v2/history`, `GET /api/v2/continuity`, `GET /api/v2/historian/event`, `GET /api/v2/chronicle`).
- **Experimentelle Testbatterie & Verifizierter Empirischer Datensatz:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Automatisierte Testsuiten:** [`tests/test_bloque2_history_continuity.py`](../../../tests/test_bloque2_history_continuity.py), [`tests/test_bloque12_emergent_history.py`](../../../tests/test_bloque12_emergent_history.py), [`tests/test_bloque13_pfc_complete.py`](../../../tests/test_bloque13_pfc_complete.py), [`tests/test_bloque16_pfc_100_closure.py`](../../../tests/test_bloque16_pfc_100_closure.py), [`tests/test_bloque17_product_polish.py`](../../../tests/test_bloque17_product_polish.py).
- **Verwandte Artikel:** [Artikel V2-01 — Universelle Multi-Epochen-Engine & 100 % Deklarative Topologie](01_motor_multiepoca_y_topologia_declarativa.md) · [Artikel 05 (Serie v1) — Emergente Gesellschaft, Verwandtschaft & ToM-Geheimnisse](../../articles/de/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md).

---

[⬅️ V2-01: Universelle Multi-Epochen-Engine](01_motor_multiepoca_y_topologia_declarativa.md) · [🏠 Index Serie V2](README.md) · [▶️ V2-03: Autonome Wissenschaft & Sandbox-DSL (🇪🇸)](../03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [⏳ Langzeitstudien (🇪🇸)](../estudios_longitudinales/README.md) · [📚 Haupt-README](../../../README.de.md)
