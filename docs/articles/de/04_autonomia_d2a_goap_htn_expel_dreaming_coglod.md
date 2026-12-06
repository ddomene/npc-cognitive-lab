# Artikel 04 — Wunschgetriebene Autonomie (`D2A`), `Utility GOAP` + `HTN`-Planung, Erfahrungslernen (`ExpeL`/`Reflexion`), Nächtliche Konsolidierung (`Dreaming`) und `CogLOD`-Skalierbarkeit auf 205 NPCs

> ⬅️ [Zurück zur Haupt-README](../../../README.de.md) · 📚 [Serienverzeichnis](README.md) · ◀️ [Artikel 03: FastDecisionGate, System 1/2 und Lokaler Dual-LLM-Router](03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · ▶️ [Artikel 05: Emergente Gesellschaft, Governance, 3G-Verwandtschaft, ToM-Geheimnisse und Justiz](05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md)  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · [🇬🇧 English](../en/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · [🇫🇷 Français](../fr/04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · 🇩🇪 **Deutsch**
>
> **Reihe:** NPC Cognitive Lab — Umfassende Wissenschaftliche Dokumentation (Artikel 04 von 06)  
> **Auditierte Module:** [`core/homeostasis.py`](../../../core/homeostasis.py), [`core/autonomy_engine.py`](../../../core/autonomy_engine.py), [`core/psyche.py`](../../../core/psyche.py), [`core/emotions.py`](../../../core/emotions.py), [`core/planner.py`](../../../core/planner.py), [`core/experiential_learning.py`](../../../core/experiential_learning.py), [`core/narrative_attractors.py`](../../../core/narrative_attractors.py), [`core/world_books.py`](../../../core/world_books.py), [`memory/knowledge_ingestion.py`](../../../memory/knowledge_ingestion.py), [`memory/skill_library.py`](../../../memory/skill_library.py), [`core/emergent_economy.py`](../../../core/emergent_economy.py), [`memory/dreaming.py`](../../../memory/dreaming.py), [`core/cog_lod.py`](../../../core/cog_lod.py), [`core/autonomous_simulation.py`](../../../core/autonomous_simulation.py)  
> **Reproduzierbare empirische Evidenz:** Benchmarks `#5–#14` + `HTN_Curriculum_Adaptation`: **`11/11` PASS (`100 %`)** · Zirkadiane Simulation `72 h` (`288` Ticks) · Schleife Studium→Markt→Meisterschaft `12` Tage · *Dreaming*-Konsolidierung `30` Tage (`2.880` Ticks) · `CogLOD`-Profiling + Memoization (`205` NPCs, `480` Ticks, **`19,54×`**) · `pytest`-Suite: **`67/67` PASS**

![Redaktionelles Titelbild: Astrolabium der Wunschgetriebenen Autonomie D2A, topografische CogLOD-Ringe Tiers 1–3 und synaptische Wellen der nächtlichen Dreaming-Konsolidierung](../images/art04_portada_autonomia_d2a_coglod.png)

---

## Zusammenfassung (*Abstract*)

Ein zuverlässiges persistentes Gedächtnis (**Artikel 02**) und eine Entscheidungsschranke im Submillisekundenbereich (**Artikel 03**) lösen die Frage, wie ein Nicht-Spieler-Charakter (NPC) sich erinnert und dem Spieler antwortet, beantworten jedoch nicht die Grundfrage lebendiger Welten: **Was tun die `205` Bewohner einer Region, wenn der Spieler gerade nicht mit ihnen spricht?** Klassische Branchenlösungen greifen auf statische Zeitpläne (*if-else* nach Tageszeit) zurück, die die Immersion sofort zerstören, sobald ein Unwetter aufzieht oder sich der Markt verändert; umgekehrt brechen rein generative Architekturen auf Basis großer Sprachmodelle (LLMs), die das Modell in jedem Simulationsschritt um eine Handlungsentscheidung bitten, rechnerisch zusammen, sobald sie über etwa zwanzig Agenten hinaus skalieren sollen.

Dieser vierte Artikel präsentiert, formalisiert mathematisch und evaluiert empirisch den **Geschlossenen Regelkreis Intrinsischer Autonomie** von **NPC Cognitive Lab (Aethelgard v40)**, der sechs Subsysteme in einem gekoppelten Zyklus vereint, ohne das LLM pro Simulationstick aufzurufen: (1) eine Engine für **Künstliche Homöostase mit 9 Antrieben**, inspiriert von *Desire-Driven Autonomy (D2A)* und *Humanoid Agents* (`HomeostaticDrive`), ergänzt durch eine **nicht geklonte Tiefenpsyche** (`PsycheProfile`, 7 nach Beruf/Biom differenzierte phobische Archetypen), dreidimensionalen **PAD**-Affekt (*Pleasure–Arousal–Dominance*) sowie **Narrative Potenzialfelder** (`NarrativeFieldManager`); (2) einen kompetitiven Nutzenplaner **`UtilityGOAPPlanner`**, der **9 gleichzeitige Ziele** mit Wetter-/Ermüdungsdämpfung, kontinuierlicher phobischer Aversion (`−0,45 · Intensität`) und Modulation durch Erfahrungsregeln bewertet; (3) einen **Hierarchischen Aufgabenplaner (`HTN`) mit Auto-Curriculum nach *Voyager*-Vorbild** (`AutoCurriculum`), reflexiver Injektion von Korrektur-Teilaufgaben (`corr_*`) und einer Anti-Schleifen-Abklingzeit (*Cooldown*) von `480` Ticks (`5` Tagen); (4) eine Engine für **nicht-parametrisches Erfahrungslernen (`ExpeL` + `Reflexion`)**, die handlungsleitende Regeln in den bitemporalen Speicher destilliert, bei Misserfolgen epistemischen Hunger auslöst und die Meisterschaft gezielt an gestaffelten Meilensteinen `(2, 5, 10, 20)` anhebt; (5) einen **geschlossenen epistemisch-ökonomischen Regelkreis**, in dem der Agent autonom beschließt, eine physische Abhandlung (`WORLD_TREATISES`) zu studieren, diese über **4 Gedächtnisebenen** assimiliert, ein neues Handwerksgut im `CityResourceMarket` registriert und Chargen entsprechend der realen Nachfrage produziert; sowie (6) die Engine für **synaptische Schlafkonsolidierung (`SleepTimeDreamingEngine`)** zusammen mit der Stratifizierung **`CognitiveLODManager` (Tiers 1–3)** und einem **verlustfreien Memoization-Cache** (`_unhydrated_decision_cache`).

Unsere umfassende empirische Live-Evaluation auf Aethelgard v40 zeigt: (a) Sämtliche **11 Benchmarks** zu Autonomie, Schlaf und Skalierbarkeit erreichen **`11/11` PASS (`100 %`)**, einschließlich `5/5` (`100 %`) HTN-Wiederherstellung bei Hindernissen; (b) in einer kontinuierlichen `72`-Stunden-Simulation (`288` Ticks) aktiviert `Valia` (tagaktiv) organisch **alle 9 kompetitiven Ziele**, während `Belisario` (Nachtpatrouille) in invertierter zirkadianer Phase arbeitet (`8/9` Ziele) und beide unter Sturmbedingungen sofort `SEEK_SHELTER` priorisieren; (c) die phobische Bestrafung bewirkt **verifizierbare kausale Ziel- und Ortsumkehrungen** (`Garret` fällt in der Mine von `0,819` auf `0,468` und weicht auf sein Hobby aus; `Bruno` fällt am Vulkan von `0,822` auf `0,498` und flieht ins botanische Heiligtum); (d) im `12`-tägigen Zyklus Studium→Markt steigert `Tressa` ihre praktizierte Meisterschaft von `0,300 → 1,000` und ihr Kapital von `25,0 → 194,32 MP` (`7,77×`), während eine Kontrollfertigkeit ohne Nachfrage über `11` aufeinanderfolgende Nächte hinweg **streng bei `0,415` eingefroren** bleibt, was die Wirksamkeit des Anti-Inflations-Wächters belegt; (e) über `30` Tage (`2.880` Ticks, `27` Schlafzyklen) entfernt `SleepTimeDreamingEngine` **`1.082` Rauscherinnerungen** (`868` dedupliziert + `214` beschnitten), hält das inaktive Archiv strikt am Deckel **`120`** begrenzt und bewahrt den biografischen Meilenstein von Tag 1 an **`7/7` Kontrollpunkten (`100 %`) in den Top-3-RRF** bei einem per `tracemalloc` gemessenen RAM-Bedarf von `14,98 MB`; und (f) `CogLOD` in Kombination mit verlustfreier Memoization (**`78,43 %`** Trefferquote über `58.216` nicht hydrierte Aufrufe) senkt die Tick-Kosten für alle `205` NPCs von **`146,64 ms/Tick`** (flache Tier-1-Simulation) auf **`7,51 ms/Tick`** und erzielt damit eine reale Beschleunigung von **`19,54×`** auf einer Consumer-CPU.

**Schlüsselwörter:** *Desire-Driven Autonomy (D2A), Utility GOAP, Hierarchische HTN-Planung, Voyager Auto-Curriculum, ExpeL, Reflexion, Sleep-Time Compute (Dreaming), Ebbinghaus-Vergessenskurve, PAD-Modell, Kausale Phobien, Cognitive Level of Detail (CogLOD), Verlustfreie Memoization.*

---

## 1. Einleitung: Jenseits Starrer Zeitpläne und Passiver Agenten

Die jüngste Forschung zu generativen Agenten hat gezeigt, dass LLMs in kleinen experimentellen Umgebungen reichhaltige soziale Interaktionen hervorbringen können: *Generative Agents* simulierte `25` Bewohner in Smallville [3], *Humanoid Agents* integrierte physiologische Grundbedürfnisse und relationale Nähe [2], *Concordia* schlug vor, Handlungen über einen physisch-sozialen *Game Master* zu vermitteln [8], *D2A (Desire-Driven Autonomy)* formulierte eine wunschgeleitete Planung auf Grundlage der menschlichen Bedürfnistheorie [1], und großskaligere Vorhaben wie *Project Sid* [9] sowie *AgentSociety* [10] untersuchten Hunderte von Agenten in Richtung ökonomischer und zivilgesellschaftlicher Dynamiken.

Dennoch identifizieren die systematische Kartierungsstudie von Mian et al. (2026) über `377` Publikationen zu LLM-gestützten NPCs [13], die Übersichtsarbeit von Gallotta et al. [14] sowie Echtzeitstudien auf lokaler Hardware wie *GARP* [11] und *Lyfe Agents* [12] eine **strukturelle Kluft**, die akademische Demonstrationen von produktiven persistenten Welten trennt:

1. **Starre Skriptparalyse (*Static Scheduling*):** In traditionellen Videospielen arbeiten NPCs feste Zeitplantabellen ab (`08:00 → Werkstatt`, `13:00 → Taverne`, `22:00 → Bett`). Blockiert ein Schneesturm den Gebirgspass, geht auf dem Markt das Mehl aus oder erlernt der Handwerker an der Akademie ein neues Rezept, bleibt der statische Zeitplan blind dafür. Die Figuren wirken wie Automaten in einer Endlosschleife und zeigen niemals echte Handlungsmacht.
2. **Rechnerische Unmöglichkeit von *LLM-per-Tick*:** Am entgegengesetzten Extrem ist es mathematisch unmöglich, für eine Region mit `205` Bewohnern in jedem Simulationstick ein lokales LLM aufzurufen, um zu entscheiden, wohin eine Figur gehen oder welche Aufgabe sie ausführen soll. Selbst mit einem schnellen `1,7B`-Modell bei `~2,5 s` pro Entscheidung (empirisch gemessen in Artikel 03) würde die Auswertung eines einzigen Ticks für `205` Agenten **`512` Sekunden (~`8,5` Minuten Echtzeit für jeweils 15 simulierte Minuten)** beanspruchen, und ein vollständiger Tag mit `96` Ticks würde **`13,6` Stunden** ununterbrochene Rechenzeit verschlingen — noch ohne ein einziges Gespräch mit dem Spieler.
3. **Fehlen von kontinuierlichem Lernen und Konsolidierung:** Agenten, die ihr Gedächtnis weder konsolidieren noch beschneiden, erleiden über simulierte Wochen hinweg eine $O(N^2)$-Degradation [16, 18, 25], und Agenten ohne nicht-parametrische Schleifen nach Art von *ExpeL* [5] oder *Reflexion* [6] wiederholen Nacht für Nacht identische Fehler (wie das Hineinlaufen in Unwetter oder das Ausgehen von Rohstoffen), da die Gewichte des neuronalen Netzes eingefroren bleiben.

Aethelgard v40 löst diese Triade im Einklang mit Kahnemans dualer Kognitionsarchitektur System 1 / System 2 [33], der kognitiven Taxonomie von *CoALA* [7], der operationellen Trennung von *Hindsight Models* [23] sowie dem Entkopplungsprinzip von *SuperLocalMemory 4.0* [15], *MemoryLayer* [34] und *MemoryLake* [24]: **Autonome Entscheidungsfindung, hierarchische Planung, Homöostase, phobische Vermeidung, synaptisches Pruning und Hintergrundökonomie laufen als deterministische, auditierbare symbolisch-mathematische Engine im Millisekundenbereich ab, während der Lokale Dual-LLM-Router ausschließlich für selektive sprachliche Anreicherung in Tier 1 (`Dreaming`, `ExpeL`, emergenter Dialog und Spielergespräch) reserviert bleibt.**

**Abbildung 1** zeigt die integrierte Architektur der sechs Phasen, aus denen dieser geschlossene Regelkreis intrinsischer Autonomie besteht.

![Geschlossener Regelkreis Intrinsischer Autonomie D2A, Utility GOAP, HTN, ExpeL, Dreaming und CogLOD](images/art04_fig01_arquitectura_autonomia_d2a_goap_htn.svg)

*Abbildung 1. Sechsphasige Architektur des geschlossenen Autonomieregelkreises in Aethelgard v40. Jeder Simulationstick (`15` simulierte Minuten, `96` Ticks/Tag) durchläuft D2A-Homöostase und Psyche, den 9-Ziele-Bewerter `UtilityGOAPPlanner`, die physische/HTN-Ausführung mit wetterabhängigem BFS-Routing, das nicht-parametrische Lernen `ExpeL`/`Reflexion` sowie bei Eintritt der zirkadianen Ruhephase die synaptische Konsolidierung `SleepTimeDreamingEngine` — vollständig eingebettet in die Stratifizierung `CognitiveLODManager` (Tiers 1–3).*

Der vollständige Kontrollfluss innerhalb von [`AutonomousSimulationEngine.step()`](../../../core/autonomous_simulation.py#L242-L301) ist in **Diagramm 1** formalisiert:

```mermaid
flowchart TD
    T["Fortschreibung der zirkadianen Uhr<br/>chronos.advance_time(1) · 15 min/Tick"] --> LOD["Topologische CogLOD-Neuberechnung<br/>_refresh_cog_lod_tiers() · Tiers 1 / 2 / 3"]
    LOD --> G3{"Ist Tier == 3 und<br/>tick % 4 != 0?"}
    G3 -- "Ja (75% Ersparnis)" --> BG["Hintergrund O(1)<br/>simulate_background_tick()"]
    G3 -- "Nein (auswerten)" --> HYD{"Agent hydriert<br/>in active_agents?"}
    HYD -- "Nein (201 Hintergrund-NPCs)" --> MEMO{"Treffer in<br/>_unhydrated_decision_cache?"}
    MEMO -- "Ja (78,43%)" --> MOVE["Ortswechsel & Wetter-BFS<br/>auswerten"]
    MEMO -- "Nein (21,57%)" --> GOAP["UtilityGOAPPlanner.choose_action()<br/>9 Ziele + Phobien + ExpeL"]
    HYD -- "Ja (Fokus / Hydriert)" --> HTNCHK["AutoCurriculum HTN<br/>Spawn wenn Cooldown >= 480t"]
    HTNCHK --> GOAP
    GOAP --> MOVE
    MOVE --> BLOCK{"Inter-Biom-Pass<br/>durch Unwetter gesperrt?"}
    BLOCK -- "Ja" --> REF["Umleitung zu Biom-Zuflucht<br/>+ Reflexion(viaje, Misserfolg)"]
    BLOCK -- "Nein" --> EXEC["_execute_goal_consequences()<br/>STUDY / WORK / HTN / HOBBY / ASPIRATION"]
    EXEC --> EXPEL["ExperientialLearningEngine<br/>Reflexion (Misserfolg) · ExpeL (Meilensteine 2,5,10,20)"]
    REF --> EXPEL
    EXPEL --> HOME["Homöostase & Ruhe<br/>_process_homeostasis_and_rest()"]
    BG --> HOME
    HOME --> SLEEP{"Schlaffenster<br/>und neuer Tag?"}
    SLEEP -- "Ja" --> DREAM["SleepTimeDreamingEngine<br/>Ebbinghaus-Pruning + Synthese + Probe + PAD"]
    SLEEP -- "Nein" --> NEXT["Nächster Tick"]
    DREAM --> NEXT
```

*Diagramm 1. Realer Ausführungsfluss eines Ticks in [`core/autonomous_simulation.py`](../../../core/autonomous_simulation.py#L242-L875), der die CogLOD-Tier-3-Filterung, den verlustfreien Memoization-Cache, den 9-Ziele-Planer, das wetterabhängige BFS-Routing, die kausale Konsequenzausführung, das verbale Reinforcement `ExpeL`/`Reflexion` und den Nachtzyklus `Dreaming` miteinander verzahnt.*

---

## 2. Künstliche Homöostase mit 9 Antrieben (`D2A`) und Zirkadiane Tag-/Nachtdynamik

### 2.1. Theoretische Grundlage und Zeitliche Entwicklungsgleichungen

In Anlehnung an die Selbstbestimmungstheorie von Ryan und Deci [32], die Architektur *Desire-Driven Autonomy (D2A)* [1] und das Grundbedürfnismodell von *Humanoid Agents* [2] entspringt das Alltagsverhalten einer Figur nicht einer äußeren Stechuhr, sondern der **inneren homöostatischen Spannung** zwischen physiologischen Defiziten und psychologischen Wünschen höherer Ordnung.

In [`core/homeostasis.py`](../../../core/homeostasis.py#L11-L87) pflegt jeder hydrierte Agent einen kontinuierlichen Zustandsvektor mit **9 auf `[0, 1]` begrenzten Dimensionen**, gesteuert durch die Konstanten aus [`config.py`](../../../config.py#L17-L26) (`ENERGY_DECAY = 0,005`, `SOCIAL_DECAY = 0,004`, `CURIOSITY_GAIN = 0,008`, `AUTONOMY_GAIN = 0,006`):

$$\mathbf{h}(t) = \bigl[\, E(t),\, S_{\text{soc}}(t),\, C(t),\, A_{\text{aut}}(t),\, \Sigma(t),\, N_{\text{sust}}(t),\, R_{\text{rec}}(t),\, U_{\text{act}}(t),\, H_{\text{ep}}(t) \,\bigr]^\top \in [0, 1]^9$$

Beim Fortschreiten um $\Delta t$ Ticks über `HomeostaticDrive.tick(elapsed_ticks)` ([`homeostasis.py`](../../../core/homeostasis.py#L28-L43)) zerfallen die Antriebe in **zwei entgegengesetzte Familien**: drei **sich erschöpfende Reserven** (Energie, soziale Sättigung und körperliche Versorgung), eine **abklingende transiente Spannung** (Überraschungsladung bei Anomalien) sowie fünf **anwachsende Wünsche**, die sich während der Routine anstauen (Neugier, Autonomiedrang, Erholungsbedürfnis für Hobbys, Selbstverwirklichung und epistemischer Hunger):

$$
\begin{aligned}
E(t + \Delta t) &= \max\bigl(0,\; E(t) - 0{,}005\,\Delta t\bigr) \\
S_{\text{soc}}(t + \Delta t) &= \max\bigl(0,\; S_{\text{soc}}(t) - 0{,}004\,\Delta t\bigr) \\
N_{\text{sust}}(t + \Delta t) &= \max\bigl(0,\; N_{\text{sust}}(t) - 0{,}018\,\Delta t\bigr) \\
\Sigma(t + \Delta t) &= \max\bigl(0,\; \Sigma(t) - 0{,}050\,\Delta t\bigr) \\
C(t + \Delta t) &= \min\bigl(1,\; C(t) + 0{,}008\,\Delta t\bigr) \\
A_{\text{aut}}(t + \Delta t) &= \min\bigl(1,\; A_{\text{aut}}(t) + 0{,}006\,\Delta t\bigr) \\
R_{\text{rec}}(t + \Delta t) &= \min\bigl(1,\; R_{\text{rec}}(t) + 0{,}025\,\Delta t\bigr) \\
U_{\text{act}}(t + \Delta t) &= \min\bigl(1,\; U_{\text{act}}(t) + 0{,}018\,\Delta t\bigr) \\
H_{\text{ep}}(t + \Delta t) &= \min\bigl(1,\; H_{\text{ep}}(t) + 0{,}015\,\Delta t\bigr)
\end{aligned}
$$

**Tabelle 1** fasst die operative Semantik, Anfangswerte, Raten pro Tick (`15` Min.), die charakteristische Zeit bis zur Sättigung/Erschöpfung sowie den Befriedigungsoperator jedes der 9 Antriebe zusammen.

| # | Antrieb (`HomeostaticDrive`) | Startwert | Rate / Tick | Richtung | Zeit bis Extremum (ohne Aktion) | Befriedigungs- / Störungsoperator | Primär gekoppeltes GOAP-Ziel |
|---:|---|---:|---:|:---:|---:|---|---|
| 1 | `energy` ($E$) | `0,80` | `−0,005` | Reserve ↓ | `160` Ticks (`40 h`) | `Dreaming` stellt $E \leftarrow 1{,}0$ wieder her; Mahlzeit `+0,20` | `REST_AT_HOME` / `WORK_CRAFT` |
| 2 | `social_need` ($S_{\text{soc}}$) | `0,50` | `−0,004` | Reserve ↓ | `125` Ticks (`31,2 h`) | `satisfy_social(+0,15..0,40)` bei Gespräch / Gasthaus | `SOCIALIZE_LEISURE` |
| 3 | `sustenance` ($N_{\text{sust}}$) | `0,80` | `−0,018` | Reserve ↓ | `44` Ticks (`11,1 h`) | `satisfy_sustenance(+0,45)` in Taverne/Marktplatz | `SOCIALIZE_LEISURE` |
| 4 | `surprise_charge` ($\Sigma$) | `0,00` | `−0,050` | Schock ↓ | `20` Ticks (`5 h` Abklingen) | `inject_surprise(s)`: $+\,0{,}40\,s$ falls $s>0{,}3$; Schlaf $\rightarrow 0$ | System-2-Unterbrechung |
| 5 | `curiosity` ($C$) | `0,60` | `+0,008` | Wunsch ↑ | `50` Ticks (`12,5 h`) | `satisfy_curiosity(−0,15..0,30)`; Schlaf `−0,20` | `INVESTIGATE_ATTRACTOR`, `STUDY`, `HTN` |
| 6 | `autonomy_drive` ($A_{\text{aut}}$) | `0,70` | `+0,006` | Wunsch ↑ | `50` Ticks (`12,5 h`) | `reset_autonomy_pressure()` $\rightarrow 0{,}30$ nach Erwachen | `PURSUE_ASPIRATION`, `INVESTIGATE_ATTRACTOR` |
| 7 | `recreation_need` ($R_{\text{rec}}$) | `0,40` | `+0,025` | Wunsch ↑ | `24` Ticks (`6,0 h`) | `satisfy_recreation(−0,58)` nach Hobbyausübung | `PURSUE_HOBBY` |
| 8 | `self_actualization` ($U_{\text{act}}$) | `0,45` | `+0,018` | Wunsch ↑ | `31` Ticks (`7,6 h`) | `satisfy_actualization(−0,40..0,55)` bei HTN/Lebensziel | `PURSUE_ASPIRATION`, `EXECUTE_HTN_STEP` |
| 9 | `epistemic_hunger` ($H_{\text{ep}}$) | `0,35` | `+0,015` | Wunsch ↑ | `43` Ticks (`10,8 h`) | `satisfy_epistemic(−0,65)` bei Abhandlungslektüre (`−0,4·Δ` auf $C$) | `STUDY_SELF_DIRECTED` |

Ein entscheidendes kausales Detail liegt in [`inject_surprise(anomaly_score)`](../../../core/homeostasis.py#L63-L70): Erleidet die Figur einen realen Rückschlag (ein Unwetter blockiert ihre Route, ein Rohstoff wird knapp oder eine Aufgabe misslingt), erhöht das System bei `anomaly_score > 0,30` nicht nur die akute Spannung ($\Delta \Sigma = +0{,}40\,s$), sondern **überträgt motivationale Energie auf Exploration und Lernen** ($\Delta C = +0{,}25\,s$, $\Delta A_{\text{aut}} = +0{,}20\,s$, $\Delta H_{\text{ep}} = +0{,}22\,s$). Darüber hinaus injiziert ein beruflicher Misserfolg in `ExperientialLearningEngine.record_experience()` ([`experiential_learning.py`](../../../core/experiential_learning.py#L128-L131)) unmittelbar $s = 0{,}55$ sowie einen zusätzlichen Impuls $\Delta H_{\text{ep}} = +0{,}28$, sodass Misserfolge den NPC organisch in die Bibliothek treiben (`STUDY_SELF_DIRECTED`).

### 2.2. Differenziertes Zirkadianes Regime und Live-Evidenz über 72 Stunden (`288` Ticks)

Aethelgard beherbergt **`180` tagaktive NPCs** und **`25` nachtaktive NPCs** (`shift_type == "nocturnal"`, darunter Nachtwächter, Patrouillen, Leuchtturmwärter, Astronomen und Minenposten). In [`UtilityGOAPPlanner.choose_action()`](../../../core/autonomy_engine.py#L217-L227) definieren beide Regime orthogonale zirkadiane Zeitfenster, die die Nutzenfunktionen sanft modulieren, ohne Notfälle zu unterdrücken:

* **Tagschicht (`diurnal`):** Ruhezeit `22:00–06:00`, Arbeitszeit `07:00–13:00` und `15:00–18:00`, Sozial-/Mittagsfenster `13:00–15:00` und `19:00–22:00`, Hobbyfenster `17:00–20:00`.
* **Nachtschicht (`nocturnal`):** Tagesruhe `06:00–14:00`, Nachtdienst `17:00–06:00`, Sozialfenster `14:00–17:00`, Hobbyfenster `15:00–18:00`.

Zur Validierung dieser Dynamik unter realen Bedingungen führten wir eine kontinuierliche Simulation über **`72` Stunden (`288` Ticks, `seed=42`)** mit zwei gleichzeitig hydrierten realen Bewohnern des Oakhaven-Tals durch: **`Valia`** (*Oberste Gastwirtin und Schankwirtin*, Tagschicht, Hobby *„Am Tagesende am Kaminfeuer die Laute spielen“*) und **`Belisario`** (*Sergeant der Nachtpatrouille*, Nachtschicht, Hobby *„Schnitzen von Schachfiguren aus Knochen“*), wobei an Tag 2 zwischen `10:00` und `14:00` Uhr (Ticks `136–151`) ein schweres Unwetter (`tormenta`) injiziert wurde. **Abbildung 2** zeigt die vollständigen Verläufe Tick für Tick.

![Reale zirkadiane Kurven über 72 Stunden für die tagaktive Valia und den nachtaktiven Belisario](images/art04_fig02_curvas_circadianas_72h_diurno_vs_nocturno.svg)

*Abbildung 2. Reale Tick-für-Tick-Entwicklung (`288` Ticks = `72` Stunden) von vier D2A-Antrieben (`energy`, `recreation_need`, `epistemic_hunger`, `self_actualization`) zusammen mit dem Band des jeweils gewinnenden GOAP-Ziels für `Valia` (Panel A, tagaktiv) und `Belisario` (Panel B, nachtaktiv). Panel C schlüsselt die exakte Zielverteilung über die 72 Stunden auf.*

Die empirischen Befunde aus **Abbildung 2** bestätigen drei Schlüsseleigenschaften der D2A-Emergenz:
1. **Spontane Aktivierung des gesamten Repertoires (`9/9` Ziele bei `Valia`, `8/9` bei `Belisario`):** Ohne jedes externe Skript durchläuft `Valia` fließend alle **9 Ziele** des Systems (`WORK_CRAFT` `84` Ticks, `INVESTIGATE_ATTRACTOR` `83`, `REST_AT_HOME` `55`, `PURSUE_HOBBY` `19`, `SEEK_SHELTER` `17`, `PURSUE_ASPIRATION` `14`, `SOCIALIZE_LEISURE` `8`, `EXECUTE_HTN_STEP` `5` und `STUDY_SELF_DIRECTED` `3`). Immer wenn die rosa Kurve (`recreation_need`) oder die violette Kurve (`self_actualization`) ein abendliches Maximum erreicht, löst sie `PURSUE_HOBBY` oder `PURSUE_ASPIRATION` aus und zeigt nach der Ausführung das klassische **homöostatische Sägezahnmuster**.
2. **Exakte zirkadiane Inversion ohne Code-Duplikation:** `Belisario` patrouilliert die gesamte Nacht hindurch (`WORK_CRAFT` `150` Ticks), schläft von `06:00` bis `14:00` Uhr (`REST_AT_HOME` `81` Ticks — Indigostreifen um 8 Stunden gegenüber `Valia` phasenverschoben), pflegt nach dem Aufwachen soziale Kontakte und schnitzt Schachfiguren (`14:00–18:00`, `SOCIALIZE_LEISURE` `15`, `PURSUE_HOBBY` `11`, `PURSUE_ASPIRATION` `7`, `EXECUTE_HTN_STEP` `5`, `STUDY_SELF_DIRECTED` `2`). Da er in diesem Zeitfenster keine thematische Affinität zu den drei aktiven statischen Attraktoren des Tals aufweist, verschwendet er keine Ticks auf `INVESTIGATE_ATTRACTOR` (`0` Ticks gegenüber `83` bei `Valia`, deren Werte von Gemeinschaft und Gastwirtschaft unmittelbar mit der Versammlung in *El Roble* und dem Jahrmarkt auf dem Hauptplatz resonieren).
3. **Synchronisierte kausale Unterbrechung bei Unwetter:** Während des Sturms an Tag 2 (Ticks `136–151`) schalten sowohl `Valia` (mitten in der Arbeit) als auch `Belisario` (in der Ruhe-/Vorbereitungsphase) sofort auf `SEEK_SHELTER` um (exakt jeweils `17` Ticks einschließlich Austritts-/Übergangstick) und belegen den Vorrang physischen Überlebens vor gewöhnlichen Routinen.

---

## 3. Tiefenpsyche, Affektives `PAD`-Modell und Narrative Attraktoren

### 3.1. Nicht Geklonte Psychologische Singularität und die 7 Phobischen Archetypen

Eine wiederkehrende Kritik an LLM-basierten Multi-Agenten-Simulationen (*Generative Agents* [3], *1,000 People* [26]) ist die Verhaltenshomogenisierung: Wird Dutzenden von Figuren dieselbe generische Psyche-Schablone zugewiesen, reagieren alle mit denselben Vorlieben und Ängsten. In Aethelgard v40 modelliert [`core/psyche.py`](../../../core/psyche.py#L9-L51) jeden Geist über `PsycheProfile` (`dreams_and_hopes`, `existential_longing`, `rational_fears`, `irrational_phobias: List[PhobiaTrigger]`, `passions`, `aversiones`), und [`core/services/agent_brain_service.py`](../../../core/services/agent_brain_service.py#L51-L160) hydriert jeden der `205` Bewohner unter Wahrung seiner **einzigartigen existenziellen Sehnsucht aus dem Katalog** (z. B. `Bruno`: *„Seinen hundertjährigen Sauerteig an seinen Sohn weiterzugeben, bevor kommerzielle Hektik das Handwerk zerstört“*; `Valia`: *El Roble* zu einer sicheren Zuflucht zu machen) und weist **7 nach Beruf und Biom differenzierte phobische Archetypen** zu (**Tabelle 2**):

| # | Phobischer Archetyp (`PhobiaTrigger`) | Berufe / Biome | Lexikalische Auslöser (`keywords`) | Intensität $I$ | GOAP-Strafe ($-0{,}45\,I$) | Beispiel im Katalog |
|---:|---|---|---|---:|---:|---|
| 1 | Klaustrophobie vor unterirdischen Einstürzen | Bergleute, Steinmetze, `cantera`, `subterraneo` | `derrumbe`, `encierro`, `oscuridad`, `claustrofobia` | `0,78` | **`−0,351`** | `Garret` (Steinmetz) |
| 2 | Aversion gegen Schiffbrüche und Nebelböen | Fischer, Seeleute, `costa`, `lago`, `isla`, `delta`, `fiordos` | `naufragio`, `ahogamiento`, `niebla`, `tormenta` | `0,74` | **`−0,333`** | `Sira` (Fischerin) |
| 3 | Panik vor Werkstatt- und Ofenbränden | Gastwirte, Köche, Bäcker, Zimmerleute | `incendio`, `fuego`, `llamas`, `ceniza` | `0,72` | **`−0,324`** | `Bruno`, `Valia` |
| 4 | Akute Angst vor Aufruhr und Plünderung | Schätzer, Zöllner, Bankiers, Kaufleute | `saqueo`, `motín`, `incendio`, `ruina` | `0,70` | **`−0,315`** | `Samira` (Kauffrau) |
| 5 | Furcht vor Seuchen und kontaminierten Heilmitteln | Apotheker, Heiler, Alchemisten, `pantano`, `selva` | `plaga`, `veneno`, `contagio`, `podredumbre` | `0,68` | **`−0,306`** | `Elena` (Apothekerin) |
| 6 | Höhenschwindel vor Abgründen und Bergstürmen | Bergbewohner, Jäger, Astronomen, `montana`, `canon`, `tundra` | `abismo`, `alturas`, `caida`, `tormenta` | `0,66` | **`−0,297`** | `Bjorn` (Jäger) |
| 7 | Schreckhaftigkeit bei schweren Stürmen und Feuer | Übrige Bewohner und landwirtschaftliche Berufe | `tormenta`, `incendio`, `derrumbe` | `0,62` | **`−0,279`** | `Ronald` (Landwirt) |

Jede Phobie wirkt auf **zwei orthogonalen Ebenen**: Auf der reaktiv-somatischen Ebene (`System1Reactive`, Artikel 03) löst ein verbaler oder umgebungsbezogener Reiz mit ihren Schlüsselwörtern sofortiges Erschrecken und FACS-Mimik aus; auf der räumlich-strategischen Ebene (`UtilityGOAPPlanner`) bestraft sie kontinuierlich jedes Ziel, dessen Umgebung diese Auslöser evoziert (Abschnitt 4.2).

### 3.2. Dreidimensionaler Affektraum `PAD` und Emotionale Trägheit

Auf Grundlage des klassischen umweltpsychologischen Modells von Mehrabian und Russell [30] repräsentiert [`core/emotions.py`](../../../core/emotions.py#L10-L92) den affektiven Zustand mittels `PADCoordinates` in $[-1, 1] \times [0, 1] \times [-1, 1]$: **Pleasure** ($P$, hedonische Valenz), **Arousal** ($A$, physiologische Erregung) und **Dominance** ($D$, Gefühl von Handlungsmacht und Kontrolle). Jeder `EmotionalState` unterscheidet das Basaltemperament $\mathbf{p}_{\text{base}}$ vom Momentanzustand $\mathbf{p}(t)$ und unterliegt:
* **Begrenzten kausalen Störungen:** $\mathbf{p}(t^+) = \text{clamp}\bigl(\mathbf{p}(t) + \Delta \mathbf{p}\bigr)$ bei jeder Wahrnehmung, Mahlzeit, beruflichen Niederlage, Hobbyausübung oder Transaktion.
* **Affektiver Trägheit zur Basislinie:** `decay_towards_baseline(rate=0,15)` wendet eine exponentielle Relaxation $\mathbf{p} \leftarrow \mathbf{p} + 0{,}15\,(\mathbf{p}_{\text{base}} - \mathbf{p})$ an, während jeder reguläre Tick die Erregung um $\Delta A = -0{,}02\,\Delta t$ abbaut ([`core/agent.py`](../../../core/agent.py#L406)).
* **Dauerhafter Plastizität der Handlungsmacht:** Nach einem Autonomie-Erwachen (System 2) verschiebt `elevate_dominance_permanently(boost=0,50)` sowohl $D_{\text{base}}$ (gedeckelt bei `0,80`) als auch $D(t)$ und rekonfiguriert das Verhaltensprofil des NPC dauerhaft.
* **Klassifikation in 9 diskrete Affektzustände (`_derive_label()`):** Partitioniert den Raum $(A, P, D)$ anhand dreier Aktivierungsbänder ($A > 0{,}7$, $0{,}4 < A \le 0{,}7$, $A \le 0{,}4$) sowie der Vorzeichen von $P$ und $D$ (von *„Panik / Extremer Alarm“* oder *„Zorn / Defensive Aggressivität“* bis *„Gelassenheit / Handwerkerstolz“*).

### 3.3. Narrative Potenzialfelder (`NarrativeFieldManager`)

Damit makroskopische Weltereignisse (ein Jahrmarkt, ein im Steinbruch entdecktes Runentor, ein umstrittenes Gesetz oder ein jahreszeitliches Fest) NPCs organisch anziehen, ohne ihnen per Skript das Erscheinen vorzuschreiben, implementiert [`core/narrative_attractors.py`](../../../core/narrative_attractors.py#L10-L166) **Narrative Potenzialfelder** (`3` anfängliche statische Attraktoren + bis zu `10` dynamische Attraktoren mit Verfallszeitpunkt `expires_at_tick`). Für jeden aktiven Attraktor $\alpha$ mit Intensität $I_\alpha \in [0{,}2, 1{,}0]$ und Themen-Tags $T_\alpha$ wird die subjektive Resonanz beim Agenten $i$ (dessen lexikalisches Profil $B_i$ Leidenschaften, Träume, Kernwerte, Rolle und Namen konkateniert) in [`evaluate_resonance()`](../../../core/narrative_attractors.py#L133-L166) definiert als:

$$\text{rel}(i, \alpha) = \frac{\bigl|\{\tau \in T_\alpha : \tau \in B_i\}\bigr|}{\max\bigl(1,\, |T_\alpha|\bigr)}, \qquad \text{Res}(i, \alpha) = 0{,}55\,\text{rel}(i, \alpha) + 0{,}30\,I_\alpha + 0{,}15\,C_i$$

Nur Attraktoren oberhalb der Schwelle $\text{Res}(i, \alpha) > 0{,}20$ treten in den Nutzenwettbewerb für `INVESTIGATE_ATTRACTOR` ein; dadurch zieht ein wirtschaftliches Ereignis Kaufleute und Gastwirtinnen an, während ein unterirdischer Fund Steinmetze, Wachen und Gelehrte anlockt.

---

## 4. Kompetitiver Nutzenplaner (`UtilityGOAPPlanner`): Mathematische Formulierung der 9 Ziele und Kausale Phobische Aversion

### 4.1. Exakte Formulierung der 9 Nutzenfunktionen

Inspiriert von Orkins klassischen GOAP-Grundlagen [27] und Marks Verhaltensmathematik der Utility AI [28] ersetzt [`UtilityGOAPPlanner.choose_action()`](../../../core/autonomy_engine.py#L155-L373) binäre Entscheidungsbäume durch die gleichzeitige Maximierung über eine Menge $\mathcal{G} = \{g_1, \dots, g_9\}$ aus neun kompetitiven Zielen:

$$g^*(i, t) = \arg\max_{g \in \mathcal{G}} \tilde{U}_g(i, t)$$

Bezeichnen wir mit $w_{\text{rest}}, w_{\text{work}}, w_{\text{soc}}, w_{\text{hob}} \in \{0, 1\}$ die Indikatoren der (tag- oder nachtaktiven) zirkadianen Zeitfenster, mit $w_{\text{sev}} = \mathbb{I}[\text{Wetter} \in \{\texttt{tormenta}, \texttt{nieve}, \texttt{viento\_fuerte}\}]$ den Unwetterindikator, mit $u_{\text{aut}} \in \{0, 1\}$ den Zustand `autonomy_unlocked`, mit $m_i$ die Silbermünzen (`silver_coins`) und mit $e_{\text{storm}} \in \{0, 1\}$ das Vorhandensein einer auf Sturm oder Zuflucht bezogenen Lektion `leccion_experiencial*` im bitemporalen Speicher. Die **neun Roh-Nutzenfunktionen** $U_g(i, t)$, wie sie exakt in [`core/autonomy_engine.py`](../../../core/autonomy_engine.py#L233-L346) implementiert sind, lauten:

1. **Ruhe im eigenen Heim (`REST_AT_HOME`, L234–238):**
   $$U_{\text{rest}} = \min\Bigl(1{,}25,\; 0{,}78\,(1 - E) + (0{,}45\,w_{\text{rest}} + 0{,}04\,(1 - w_{\text{rest}})) + 0{,}10\,\mathbb{I}[A < 0{,}25]\Bigr)$$

2. **Handwerk und berufliche Produktion (`WORK_CRAFT`, L241–247):**
   $$P_{\text{econ}}(m_i) = \begin{cases} 0{,}35 & m_i < 15 \\ 0{,}15 & 15 \le m_i < 35 \\ 0{,}05 & m_i \ge 35 \end{cases}, \qquad U_{\text{work}} = \Bigl[(0{,}56\,w_{\text{work}} + 0{,}10\,(1 - w_{\text{work}})) + P_{\text{econ}}(m_i) + 0{,}14\,E\Bigr] \cdot \gamma_{\text{work}}$$
   wobei die nächtliche Erschöpfungsdämpfung $\gamma_{\text{work}} = 0{,}35$ beträgt, falls $w_{\text{rest}} = 1 \land E < 0{,}45$ (und sonst `1,0`).

3. **Sozialisierung und Versorgung (`SOCIALIZE_LEISURE`, L250–257):**
   $$U_{\text{soc}} = \Bigl[0{,}50\,(1 - S_{\text{soc}}) + 0{,}45\,\max(0,\, 0{,}70 - N_{\text{sust}}) + (0{,}36\,w_{\text{soc}} + 0{,}06\,(1 - w_{\text{soc}}))\Bigr] \cdot (0{,}25\,w_{\text{rest}} + (1 - w_{\text{rest}}))$$

4. **Kausale Schutzsuche bei Unwetter (`SEEK_SHELTER`, L260–266):**
   $$U_{\text{shel}} = \begin{cases} 0{,}78 & \text{falls } w_{\text{sev}} = 1 \land w_{\text{rest}} = 1 \\ 0{,}92 + 0{,}14\,e_{\text{storm}} & \text{falls } w_{\text{sev}} = 1 \land w_{\text{rest}} = 0 \\ 0{,}02 & \text{falls } w_{\text{sev}} = 0 \end{cases}$$
   Man beachte die **direkte Kopplung an `ExpeL`/`Reflexion`**: Ein Agent ohne Vorerfahrung erzielt bei Tagessturm `0,920`; nachdem er jedoch einen Wetter-Rückschlag erlitten und seine Erfahrungsregel destilliert hat, steigt sein Nutzen auf **`1,060`** (`+0,140`) und setzt sich sogar gegenüber extremen Studienspitzen (`1,013`) oder HTN-Plänen (`0,988`) durch.

5. **Untersuchung eines narrativen Attraktors (`INVESTIGATE_ATTRACTOR`, L269–286):**
   Existiert ein primärer resonierender Attraktor $\alpha^*$ mit gültigem Raum, gilt:
   $$U_{\text{attr}} = \bigl(0{,}52\,\text{Res}(i, \alpha^*) + 0{,}28\,C + 0{,}14\,A_{\text{aut}} + 0{,}28\,u_{\text{aut}}\bigr) \cdot \gamma_{\text{attr}}$$
   mit $\gamma_{\text{attr}} = 0{,}40$, falls $w_{\text{rest}} = 1 \land E < 0{,}35$ (und $U_{\text{attr}} = 0{,}04$, falls kein resonierender Attraktor vorliegt).

6. **Ausführung eines hierarchischen Planschritts (`EXECUTE_HTN_STEP`, L289–303):**
   Besitzt der aktive Plan `status == "active"` und eine atomare Aktion mit gültigem Zielort, gilt:
   $$U_{\text{htn}} = \bigl((0{,}78\,u_{\text{aut}} + 0{,}56\,(1 - u_{\text{aut}})) + 0{,}14\,C + 0{,}12\,U_{\text{act}}\bigr) \cdot \gamma_{\text{htn}}$$
   mit $\gamma_{\text{htn}} = 0{,}35$, falls $w_{\text{rest}} = 1 \lor E < 0{,}28 \lor w_{\text{sev}} = 1$.

7. **Ausübung eines persönlichen Hobbys (`PURSUE_HOBBY`, L306–314):**
   $$U_{\text{hob}} = \bigl(0{,}72\,R_{\text{rec}} + (0{,}24\,w_{\text{hob}} + 0{,}04\,(1 - w_{\text{hob}})) + 0{,}15\,\mathbb{I}[P < 0{,}10]\bigr) \cdot \gamma_{\text{hob}}$$
   mit $\gamma_{\text{hob}} = 0{,}25$, falls $w_{\text{rest}} = 1 \lor w_{\text{sev}} = 1 \lor E < 0{,}25$. Der Term $+0{,}15\,\mathbb{I}[P < 0{,}10]$ realisiert **hedonische Selbstregulation**: Ein niedergeschlagener NPC sucht aktiv sein Hobby auf (Lautenspiel, Botanik, Angeln, Schnitzen), um seine Stimmung zu heben.

8. **Verfolgung von Lebenszielen (`PURSUE_ASPIRATION`, L317–325):**
   $$U_{\text{asp}} = \bigl(0{,}68\,U_{\text{act}} + 0{,}18\,A_{\text{aut}} + 0{,}18\,u_{\text{aut}}\bigr) \cdot \gamma_{\text{asp}}$$
   mit $\gamma_{\text{asp}} = 0{,}28$, falls $w_{\text{rest}} = 1 \lor E < 0{,}30 \lor w_{\text{sev}} = 1$.

9. **Selbstgesteuertes Studium von Abhandlungen (`STUDY_SELF_DIRECTED`, L328–346):**
   Findet `select_book_for_npc()` eine ungelesene Abhandlung mit strikter thematischer Affinität (`score > 0`), gilt:
   $$U_{\text{study}} = \bigl(0{,}72\,H_{\text{ep}} + 0{,}24\,C + 0{,}12\,u_{\text{aut}}\bigr) \cdot \gamma_{\text{study}}$$
   mit $\gamma_{\text{study}} = 0{,}25$, falls $w_{\text{rest}} = 1 \lor E < 0{,}30 \lor w_{\text{sev}} = 1$ (und `0,000`, falls keine relevanten ungelesenen Abhandlungen existieren).

Darüber hinaus wird die Auflösung thematischer Zielorte für Hobbys (`HOBBY_SPOT_KEYWORDS`, 6 semantische Familien) und Lebensziele (`resolve_aspiration_location()`, 3 Achsen: Freiheit/Exploration, Wissen/Mysterium und Gemeinschaft/Gerechtigkeit) durch begrenzte Klassencaches (`_hobby_loc_cache`, `_aspiration_loc_cache`, `_MAX_LOC_CACHE = 4096`) beschleunigt, die wiederholte Zeichenketten-Suchen in jedem Tick vermeiden.

### 4.2. Kontinuierliche Phobische Bestrafung und Kausale Zielumkehr

Vor der Ausführung von $\arg\max$ expandiert [`compute_phobia_penalty()`](../../../core/autonomy_engine.py#L118-L153) jeden Zielkandidaten semantisch anhand von vier Umgebungsfamilien (z. B. `volcan/forja/horno` $\mapsto$ `fuego incendio calor lava`; `mina/socavon/caverna` $\mapsto$ `derrumbe oscuridad encierro claustrofobia`; `montana/mirador/atalaya` $\mapsto$ `alturas abismo caida tormenta`; `lago/pantano/isla/puerto` $\mapsto$ `agua ahogamiento niebla naufragio`) und subtrahiert die höchste aktivierte Phobiestrafe von jedem nicht-essenziellen Ziel ($g \notin \{\text{REST\_AT\_HOME}, \text{SEEK\_SHELTER}\}$):

$$\tilde{U}_g(i, t) = \max\Bigl(0{,}01,\; U_g(i, t) - \max_{\phi \in \Phi_i,\, \text{match}(\phi, \text{loc}_g, \text{Wetter})} 0{,}45\,I_\phi\Bigr)$$

**Abbildung 3** vereint die exakte Live-Auswertung der Heatmap `7 Szenarien × 9 Ziele` für `Valia` mit dem quantitativen Ranking der `7` phobischen Archetypen sowie unserem kausalen Experiment zur Ziel- und Ortsumkehr.

![GOAP-Nutzenmatrix 9 Ziele über 7 Szenarien und kausales Experiment zur phobischen Aversion](images/art04_fig03_matriz_utilidad_9_metas_y_fobias.svg)

*Abbildung 3. Panel A: Exakte `UtilityGOAPPlanner`-Nutzenmatrix der 9 kompetitiven Ziele unter 7 kanonischen Zuständen von `Valia` (hervorgehoben: der Sprung `0,920 → 1,060` durch `ExpeL`-Verstärkung bei Sturm). Panel B: Kausale Bestrafung `−0,45 · I` der 7 phobischen Archetypen des Katalogs. Panel C: Ceteris-paribus-Experiment mit und ohne Phobie für `Garret`, `Bruno` und `Sira`.*

Die drei experimentellen Fälle in Panel C von **Abbildung 3** verdeutlichen die Überlegenheit einer Modellierung von Angst als **kontinuierlicher Term im Nutzenraum** gegenüber einem starren booleschen Verbot:
* **`Garret` (Steinmetz, Klaustrophobie $I = 0{,}78$, Strafe `−0,351`):** Um `17:00 Uhr` bei moderatem Erholungsbedürfnis (`0,68`) würde er ohne Phobie nach `mina_socavon_norte` gehen (`WORK_CRAFT = 0,819`); bei Aktivierung seiner realen Phobie bricht der Nutzen der Mine auf **`0,468`** ein, und der Planer **kehrt Ziel und Zielort kausal um**, sodass er nach `taller_carpinteria_valle` (`PURSUE_HOBBY`) wechselt.
* **`Bruno` (Bäckermeister, Brandpanik $I = 0{,}72$, Strafe `−0,324`):** Läge sein Arbeitsplatz in `gran_fundicion_volcan`, fällt sein Arbeitsnutzen von `0,822 → 0,498`, was eine sofortige kausale Umleitung zu `santuario_arbol_antiguo` (`PURSUE_HOBBY`, seinem Hobby der Wildbotanik) bewirkt.
* **`Sira` (Fischerin, Aversion gegen Schiffbrüche/Nebel $I = 0{,}74$, Strafe `−0,333`):** In `lago_muelle` unter `niebla` um `10:00 Uhr` (mitten in der Arbeitszeit, außerhalb des Freizeitfensters) sinkt ihr Nutzen drastisch (`0,819 → 0,486`), doch mangels hinreichend starker konkurrierender Alternativen am Vormittag **harrt sie unter Spannung bei ihrem Broterwerb aus** — ein psychologischer Realismus, der mit harten Regeln der Form `if phobia: forbid()` unmöglich wäre.

---

## 5. Hierarchische Aufgabenplanung (`HTN`), Auto-Curriculum nach *Voyager*-Vorbild und Reflexive Fehlerbehebung

Während `UtilityGOAPPlanner` die taktische Entscheidung Tick für Tick löst, erfordern mehrstufige Lebensprojekte (etwa das Festigen eines Gildennetzwerks, das Nachforschen zu Gerüchten oder das Bewahren eines traditionellen Handwerks) strukturierte Kontinuität über mehrere Räume hinweg. Auf Grundlage der formalen Theorie hierarchischer Aufgabennetzwerke *SHOP2* von Nau et al. [29] und der offenen Auto-Curriculum-Schleife von *Voyager* [4] implementiert [`core/planner.py`](../../../core/planner.py#L11-L229) eine dreistufige Hierarchie: `HierarchicalPlan` $\rightarrow$ `Milestone` $\rightarrow$ `AtomicAction` (`physical_use`, `talk`, `move`, `observe`, `acquire`, `prepare`).

### 5.1. Organische Generierung, Anti-Schleifen-Cooldown und Lebenszyklus

In [`AutonomousSimulationEngine._determine_target_location()`](../../../core/autonomous_simulation.py#L198-L217) erzeugt ein hydrierter Agent automatisch einen ausführbaren Plan, sobald er keinen aktiven Plan besitzt und eine von zwei Bedingungen erfüllt: entweder ist seine Autonomie erwacht (`autonomy_unlocked == True`) oder er erreicht ein hohes Niveau an Selbstverwirklichung ($U_{\text{act}} \ge 0{,}68$). `AutoCurriculum.generate_plan_from_existential_dream()` instanziiert drei auf Rolle und reale Sehnsucht der Figur zugeschnittene Planarchetypen (*Autonomer Zweck*, *Handwerkserbe* und *Lebensziel*), stets verankert an existierenden Räumen der Karte (`workplace_id`, `leisure_spot_id`, `plaza_valle`, `academia_gramatica`).

Eine kritische ingenieurwissenschaftliche Erkenntnis aus unseren Mehrwochensimulationen war das **Syndrom der endlosen HTN-Schleife**: Ohne Refraktärzeit schloss ein Agent seinen Plan binnen 24 Stunden ab und generierte am nächsten Tag sofort denselben Plan erneut, wodurch Erinnerungen und Statistiken künstlich aufgebläht wurden. Aethelgard v40 führt daher einen **Längsschnitt-Cooldown von `480` Ticks (`5` vollständigen Tagen)** ein, gesteuert über `_last_htn_completed_tick` ([`autonomous_simulation.py`](../../../core/autonomous_simulation.py#L203-L206)). Wie unsere kontinuierliche `30`-Tage-Simulation (Abschnitt 8) bestätigt, vollendet `Valia` exakt **`6` HTN-Pläne in `30` Tagen** ($30 / 5 = 6$), wodurch jede zyklische Drift eliminiert wird.

### 5.2. Reflexive Anpassung bei Misserfolgen (`on_task_failure()`)

Scheitert eine `AtomicAction` in der Ausführung an einem physischen, klimatischen oder wirtschaftlichen Hindernis, delegiert `DualSystemNPC.handle_task_failure()` ([`core/agent.py`](../../../core/agent.py#L359-L370)) an [`AutoCurriculum.on_task_failure()`](../../../core/planner.py#L188-L229) und führt vier atomare Transformationen aus:
1. Protokolliert den Misserfolg in `failure_history` (begrenztes Fenster der letzten `100` Vorfälle).
2. Speichert eine negative episodische Erinnerung hoher Salienz (`importance = 0,88`, `valence = −0,35`, `provenance = "direct_experience"`) im Kortex des Agenten.
3. Setzt `failed_action.failed = False` zurück, um das ursprüngliche Ziel zu bewahren, anstatt es aufzugeben.
4. **Fügt an Index `0`** des aktiven Meilensteins (`cur_ms.actions.insert(0, correction_action)`) eine neue atomare Aktion `corr_{id}_{n}` vom Typ `"prepare"` ein, die gezielt darauf ausgerichtet ist, die Ursache der Blockade zu beheben, bevor der gescheiterte Schritt erneut versucht wird.

**Diagramm 2** formalisiert den vollständigen Zustandsautomaten des HTN-Zyklus und seiner Fehlerbehebung:

```mermaid
stateDiagram-v2
    [*] --> Idle: Kein aktiver Plan
    Idle --> Active: autonomy_unlocked oder self_actualization >= 0.68\n(und delta_tick >= 480 seit letztem Plan)
    Active --> ExecutingAction: UtilityGOAP wählt EXECUTE_HTN_STEP
    ExecutingAction --> MilestoneCheck: complete_current_action() OK\n(+0.40 actualization, +0.20 P, +0.15 D)
    ExecutingAction --> AdaptingFailure: Physisches / Wetter- / Bestands-Hindernis\non_task_failure(act, reason)
    AdaptingFailure --> Active: Speichert Erinnerung (imp=0.88)\nFügt corr_* an cur_ms.actions[0] ein\nSetzt act.failed = False zurück
    MilestoneCheck --> Active: Noch ausstehende Aktionen oder Meilensteine
    MilestoneCheck --> Completed: Alle Meilensteine abgeschlossen\ncompleted_goals_count += 1
    Completed --> Cooldown480: Speichert _last_htn_completed_tick = cur_tick
    Cooldown480 --> Idle: Nach 480 Ticks (5 Tagen)
```

*Diagramm 2. Zustandsautomat von `AutoCurriculum` und `HierarchicalPlan` in [`core/planner.py`](../../../core/planner.py#L46-L229), einschließlich der dynamischen Einfügung von Korrektur-Teilaufgaben und der 5-tägigen Längsschnitt-Abklingzeit.*

In der Live-Ausführungsspur für **`Bruno`** (*Handwerkserbe: Seinen hundertjährigen Sauerteig weitergeben*, Panel A von **Abbildung 4**) wird die Aktion `act_p1` (*Sauerteigkultur und Ofen in `tahona_mostrador` prüfen*) erfolgreich abgeschlossen; als bei `act_p2` die Blockade *„Weg durch Unwetter am Hochlandpass versperrt“* injiziert wird, fügt der Planer automatisch `corr_act_p2_1` ein, der Agent löst zuerst die Umgehung/Vorbereitung, wiederholt `act_p2` auf `plaza_valle`, schließt Meilenstein `ms_pan_1` ab und schreitet zu `ms_pan_2` (`act_p3` in `taberna_el_roble` und `act_p4` in `tahona_mostrador`) voran. Im formalen Benchmark `HTN_Curriculum_Adaptation` werden sämtliche **`5/5` injizierten Hindernisse (`100 %`)** deterministisch überwunden.

---

## 6. Nicht-Parametrisches Erfahrungslernen (`ExpeL` und `Reflexion`) und sein Rückkopplungskreis

Die Gewichte eines LLMs mittels *Fine-Tuning* für jede individuelle Erfahrung jedes der `205` NPCs zu aktualisieren, ist hinsichtlich Kosten, Speicherbedarf und katastrophaler Interferenz nicht praktikabel. Stattdessen übernimmt Aethelgard v40 das von *Reflexion* (Shinn et al., NeurIPS 2023 [6]) und *ExpeL* (Zhao et al., AAAI 2024 [5]) begründete Paradigma des **nicht-parametrischen Erfahrungslernens**, implementiert in [`core/experiential_learning.py`](../../../core/experiential_learning.py#L16-L217).

### 6.1. Zwei Komplementäre Regime: Misserfolg (`Reflexion`) vs. Akkumulierte Praxis (`ExpeL`)

Wann immer ein Agent sein Handwerk ausübt (`WORK_CRAFT`), unterwegs auf eine wetterbedingte Sperrung stößt oder eine Handwerksproduktion abschließt, zeichnet `ExperientialLearningEngine.record_experience()` die episodische Trajektorie im Kortex auf und aktiviert zwei getrennte Zweige:

1. **`Reflexion`-Zweig (wenn `outcome_success == False`, L92–132):**
   * **Anti-ONNX-Explosionswächter (Cooldown von `96` Ticks = `24 h` pro Domäne):** Hält ein Unwetter oder ein Mangel über mehrere aufeinanderfolgende Ticks an, verhindert `is_repeat_failure = (current_tick - last_ref_tick) < 96` die wiederholte Berechnung neuronaler Embeddings und die Duplizierung von Reflexionen (`lazy_embed=True`, Rückgabe `reflexion_cooldown_skipped`) und beschränkt sich auf die Modulation mittels `inject_surprise(0,30)`.
   * **Strukturierte Destillation:** Ist der Lokale Dual-Router aktiv, sendet er die Aufgabe `expel_reflection` an das Schnellmodell (`lfm3-1.7b`, `max_tokens = 110`, JSON `{"lesson": "..."}`); im deterministischen Modus oder bei Netzwerkausfall synthetisiert er eine kontextualisierte Kausalregel in vier Kategorien (Unwetter/Zuflucht, Knappheit/Zahlungsunfähigkeit, Technik/Abhandlung oder allgemeine Vorbereitung).
   * **Kopplung an die Wunsch-Engine:** Löst `inject_surprise(0,55)` aus und erhöht **`epistemic_hunger += 0,28`**, wodurch ein praktischer Rückschlag unmittelbar in reale Lernmotivation umgewandelt wird.

2. **`ExpeL`-Zweig (wenn `outcome_success == True`, L134–173):**
   * **$O(1)$-Trajektorienzähler pro Domäne:** `_exp_success_counts[domain]` vermeidet das Durchsuchen von `cortex.items` in jedem Tick.
   * **Gestaffelte Meilensteine `(2, 5, 10, 20)` Sitzungen:** Ein praktisches Meisterschafts-*Insight* wird ausschließlich an diesen logarithmischen Schwellen destilliert, sodass das episodische Gedächtnis nicht nach jedem Arbeitstag mit repetitivem Selbstlob überflutet wird.
   * **Streng zielgerichteter Meisterschaftszuwachs (`+0,04`):** Anstatt pauschal alle Fertigkeiten des NPC zu belohnen, lokalisiert die Engine die tatsächlich ausgeübte Fertigkeit über exakte `skill_id` (oder maximale lexikalische Übereinstimmung von Tokens $>3$ Zeichen zwischen Aktivität und `name/category/produced_item_name`) und hebt ausschließlich `target_sk.mastery_level = min(1,0, m + 0,04)` an.

3. **Konsolidierung in 3 Gedächtnisstrukturen ohne Leck geschützter Meilensteine (L174–210):**
   * Verankert die Regel als bitemporalen Fakt `leccion_experiencial:<Domäne>` mit `confidence = 0,92` (den `UtilityGOAPPlanner` in jedem Tick abfragt, um den `+0,14`-Bonus für `SEEK_SHELTER` zu aktivieren).
   * **Rotation genau eines *protected_landmark* pro Domäne:** Hebt den Schutz älterer `ExpeL`-Reflexionen derselben Domäne auf, bevor die neue mit `protected_landmark = True` markiert wird; so kann das nächtliche Pruning veraltete Versionen entfernen, ohne jemals die aktuell gültige Regel zu vergessen.
   * Überschreibt den Block `<scratchpad>` in `CoreMemory` mit der frisch destillierten Lektion, sodass sie im nächsten Dialog der Figur sofort zur Verfügung steht.

**Abbildung 4** zeigt gemeinsam die reale HTN-Wiederherstellungsspur von `Bruno`, die Regelarchitektur von `ExpeL`/`Reflexion` sowie den quantitativen Kontrast der sprachlichen Qualität aus der gepaarten `90`-Tage-Simulation (**Run 2**, Artikel 03).

![HTN-Wiederherstellungsspur von Bruno, ExpeL/Reflexion-Zyklus und 90-Tage-Vergleich aus Run 2](images/art04_fig04_htn_recuperacion_y_expel_reflexion.svg)

*Abbildung 4. Panel A: Realer Ausführungs- und reflexiver Anpassungsbaum von `Bruno` (`HTN_Curriculum_Adaptation = 5/5 PASS`). Panel B: Cooldown-Mechanik, gestaffelte Meilensteine und wörtliches Zitat von `lfm3-1.7b` an Tag 30 von Run 2 (`7,65 s`). Panel C: Wirkung des Lokalen Dual-Routers gegenüber dem heuristischen Fallback auf lexikalischen Reichtum (`TTR`) und Inter-Episoden-Diversität (*Jaccard-Distanz*) von `Dreaming` und `ExpeL` über `90` Tage.*

Wie Panel C von **Abbildung 4** quantifiziert (entnommen aus [`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`](../../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json)), bewahren die deterministischen Regeln `100 %` der operativen Kausalität (`SEEK_SHELTER 0,920 → 1,060`, `TTR = 0,596`, `Jaccard = 0,776`), während das Zuschalten des Lokalen Dual-Routers (`gemma-4-e2b` für `Dreaming` + `lfm3-1.7b` für `ExpeL`) `ExpeL` auf `TTR = 0,713` (`1,20×`) und `Jaccard = 0,895` (`1,15×`) anhebt und die nächtliche `Dreaming`-Synthese radikal transformiert, indem es ihren lexikalischen Reichtum um das **`4,26×`** (`0,122 → 0,521`) und ihre Inter-Nacht-Diversität um das **`44,2×`** (`0,019 → 0,839`) vervielfacht. **Tabelle 2b** veranschaulicht diese qualitative Kluft anhand realer wörtlicher Ausgaben aus dem gepaarten 90-Tage-Lauf *(idiomatisch aus dem spanischen Originaltranskript übersetzt)*:

| Subsystem und Tag | Deterministische Engine (Ohne LLM · `0 Tok`) | Lokaler Dual-Router (`Gemma 4 E2B` + `LFM3 1.7B`) |
|---|---|---|
| **ExpeL / Reflexion (Tag 30)** | *„Eine Reserve an Silbermünzen zurücklegen und kritische Vorräte auffüllen, bevor die Führung der Taverne El Roble begonnen wird.“* | *„Prüfe stets die Verfügbarkeit von trockenem Feuerholz, bevor du das Feuer entfachst, um Unterbrechungen am Herdfeuer zu vermeiden.“* (`lfm3-1.7b`, `7,65 s`) |
| **Nächtliches Dreaming (Tag 15)** | *„Nächtliche Konsolidierung (T-1510) zu Aventurero, Bruno, Malcor: nach 5 relevanten Erlebnissen (...), diese Episoden laden zu aufmerksamer Beobachtung ein.“* | *„Die Interaktion mit Malcor bestärkte die Notwendigkeit, feste Grenzen bei Geschäften zu ziehen, während die Gespräche mit Bruno und das persönliche Ziel auf eine aktive Suche nach Wissen und den Wunsch nach einem sicheren Raum hindeuten.“* (`gemma-4-e2b`, `14,54 s`) |
| **Nächtliches Dreaming (Tag 45)** | Wiederkehrende Strukturvorlage (`Jaccard = 0,019` zwischen aufeinanderfolgenden Nächten) | *„Die Beharrlichkeit in der handwerklichen Meisterschaft (Eintopf, Schmiede) verbindet sich mit der Suche nach Frieden und Ruhe, die sich in den Bezügen zu Kräutern und Ritualen widerspiegelt.“* (`gemma-4-e2b`, `11,50 s`, `Jaccard = 0,839`) |

---

## 7. Geschlossener Epistemisch-Ökonomischer Regelkreis: Selbstgesteuertes Studium, 4-Ebenen-Ingestion und Anti-Inflations-Meisterschaft

Eine der größten Herausforderungen in Simulatoren lebendiger Welten besteht darin, die Kluft zwischen **dem, was ein Agent lernt**, und **dem, was sich physisch in der Weltwirtschaft verändert**, zu schließen. In vielen LLM-basierten Systemen kann ein NPC „ein Buch lesen“ und dessen Inhalt im Chat kommentieren, während sein Inventar, sein Handwerk und die Marktpreise völlig unverändert bleiben. Aethelgard v40 schließt diesen Kreislauf vollständig durch die Kopplung von fünf Modulen (`world_books.py`, `knowledge_ingestion.py`, `skill_library.py`, `emergent_economy.py` und `resource_market.py`).

### 7.1. Katalog Physischer Abhandlungen und Strikte Thematische Spezialisierung

[`core/world_books.py`](../../../core/world_books.py#L22-L163) platziert **`8` technische und philosophische Abhandlungen** in drei realen Gebäuden der Welt (`academia_gramatica`, `observatorio_astral_bosque` und `templo_del_alba`), zusammengefasst in **Tabelle 3**:

| `book_id` | Titel der Abhandlung | Autor | Kategorie | Physischer Standort | Abgeleitetes Produkt / Fertigkeit |
|---|---|---|---|---|---|
| `book_alta_cocina` | *Kompendium der Hohen Küche von Aethelgard* | Meister Gaston von Sylvia | `cocina` | `academia_gramatica` | *Gewürzter Waldhirsch-Eintopf* |
| `book_masa_madre` | *Abhandlung über Sauerteige und Roggenbrote* | Meisterin Helga von Oakhaven | `panaderia` | `academia_gramatica` | *Gewürzter Roggen-Honig-Laib* |
| `book_forja_templada` | *Handbuch des Gehärteten Stahls und der Feinschmiede* | Meister Borin von Graufels | `forja` | `academia_gramatica` | *Schmieden eines Messers aus gehärtetem Stahl* |
| `book_alquimia_lirios` | *Angewandte Kräuterkunde des Spiegelsees* | Gelehrte Fiona Lindqvist | `alquimia` | `observatorio_astral_bosque` | *Kräftigendes Elixier aus Seelilien* |
| `book_cerveza_abadia` | *Kunst des Röstmalzes und der Abteibiere* | Bruder Herminio von El Roble | `cocina` | `academia_gramatica` | *Schwarzbier aus Röstmalz und Wacholder* |
| `book_carpinteria_noble` | *Abhandlung über Kunsttischlerei und Eichenschnitzerei* | Meister Lucas von Grünschatten | `carpinteria` | `academia_gramatica` | *Geschnitzte versiegelte Eichentruhe* |
| `book_comercio_justo` | *Kodex der Gewichte, Verträge und des Ehrlichen Handels* | Handelskammer von Graubucht | `leyes` | `academia_gramatica` | *Vertragsprüfung und Gildenwaage* |
| `book_filosofia_voluntad` | *Meditationen über den Willen und das Lebendige Gedächtnis* | Meister Aldous vom Tal | `filosofia` | `templo_del_alba` | Prinzipien der Reflexion und Gemeinschaft |

Um absurde Themenabweichungen zu verhindern (z. B. dass eine Köchin eine Schmiedeabhandlung liest oder ein Bäcker Kunsttischlerei studiert), verlangt [`select_book_for_npc()`](../../../core/world_books.py#L133-L163) eine **strikt positive Affinität (`score > 0`)**: Jede Übereinstimmung zwischen `book.role_keywords` und dem zusammengesetzten Profil `{role} {hobby} {dreams_text}` addiert `+2` Punkte, während Querschnittsabhandlungen (`filosofia`, `leyes`) lediglich `+1` Punkt bei expliziten Interessen an Lektüre, Gerechtigkeit oder Handel beitragen (verifiziert in Benchmark `#13`: `book_specialization_strict = True`).

### 7.2. Von der Lektüre zum Markt und zur Autonomen Produktion

**Diagramm 3** zeichnet die vollständige Sequenz vom epistemischen Impuls bis zur Handelstransaktion mit dem Spieler bei `0` Tokens nach:

```mermaid
sequenceDiagram
    autonumber
    participant D as HomeostaticDrive (Tressa)
    participant G as UtilityGOAPPlanner
    participant S as AutonomousSimulationEngine
    participant K as KnowledgeIngestionEngine (4 Ebenen)
    participant M as CityResourceMarket
    participant F as FastDecisionGate (0 Tok)
    participant N as SleepTimeDreamingEngine

    D->>G: epistemic_hunger=0.98, curiosity=0.88
    G-->>S: WINNER = STUDY_SELF_DIRECTED (1.013) -> academia_gramatica
    S->>S: Physischer Ortswechsel zu Akademie und Lehrsaal des Tals
    S->>K: ingest_treatise_and_update_offer("Compendio de Alta Cocina")
    K->>K: Ebene 1: BiTemporal FACTS + EntityGraph<br/>Ebene 2: ExecutableSkill (mastery=0.300)<br/>Ebene 3: archival_documents[doc_coc_*]<br/>Ebene 4: CoreMemory <skills>/<active_task>
    K->>M: register_artisan_product(base=6.0 MP, stock=4.0, producer=Tressa)
    S->>D: satisfy_epistemic(-0.65) -> 0.375, PAD(+0.28 P, +0.15 D)
    Note over F,M: Der Spieler fragt „Was verkaufst du heute?“ und kauft 2 Stk.
    F-->>M: QUERY_COMMERCIAL_OFFER (0 Tokens, <0.2 ms) + execute_player_trade
    M-->>S: Bestand fällt auf 2.0 Stk. (< Schwelle 6.0) + Netto-Silber an Tressa
    S->>M: EmergentEconomyEngine.execute_npc_autonomous_production(+2 Stk. -> 4.0)
    S->>K: skill.execute_procedural_task() + ExpeL-Meilensteine (2, 5, 10)
    Note over N: Bei Einbruch der Nacht in ihrer Wohnung
    N->>K: Synaptische Konsolidierung (+0.08 falls praktiziert, 0.00 ohne Praxis)
```

*Diagramm 3. Durchgängige Kausalsequenz, die einen inneren Lernimpuls in reales Kapital, ein dynamisches Angebot im `CityResourceMarket` und eine im Schlaf konsolidierte prozedurale Spezialisierung überführt.*

### 7.3. Empirisches 12-Tage-Experiment und Nachweis des Anti-Inflations-Wächters

Um sowohl die ökonomische Leistung als auch die Disziplin des prozeduralen Lernens quantitativ zu überprüfen, führten wir ein kontrolliertes **`12`-Tage-Experiment mit `Tressa`** durch:
1. Angetrieben von `epistemic_hunger = 0,98` wählt `Tressa` `STUDY_SELF_DIRECTED`, begibt sich zu `academia_gramatica`, liest das *Kompendium der Hohen Küche von Aethelgard* (wodurch ihr epistemischer Hunger auf `0,375` sinkt), kompiliert `skill_estofado_especiado_de_ci` (`mastery = 0,300`) und registriert `artesania_estofado_especiado_de_ciervo_del_bos` im `CityResourceMarket` zu `6,0 MP` (`stock = 4,0`).
2. Als **experimentelle Kontrolle** geben wir ihr zusätzlich die Abhandlung *Kunst des Röstmalzes und der Abteibiere* (*Schwarzbier aus Röstmalz und Wacholder*, ebenfalls mit `mastery = 0,300` und `stock = 4,0`).
3. Während der folgenden `12` Tage fragt der Markt ausschließlich den *Waldhirsch-Eintopf* nach (`2` Stk./Tag), was autonome Nachproduktionen (`execute_npc_autonomous_production()`), `ExpeL`-Sitzungen und nächtliche `Dreaming`-Zyklen auslöst; demgegenüber erhält das *Schwarzbier* an Tag 1 eine einzige initiale Charge (beim Anstieg von `4,0 → 6,0` Stk., womit die Angebotsobergrenze von `6,0` in [`core/emergent_economy.py`](../../../core/emergent_economy.py#L175) erreicht wird) und **wird in den verbleibenden `11` Tagen nie wieder nachgefragt oder praktiziert**.

Die Entwicklungsgleichung der Meisterschaft vereint drei überprüfbare Beiträge: direkte physische Praxis mit abnehmenden Grenzerträgen ([`memory/skill_library.py`](../../../memory/skill_library.py#L88-L89)), `ExpeL`-Meilensteine ([`core/experiential_learning.py`](../../../core/experiential_learning.py#L172)) sowie nächtliche synaptische Konsolidierung unter Bedingung realer Ausübung ([`memory/dreaming.py`](../../../memory/dreaming.py#L247-L256)):

$$m_{t+1} = \min\Bigl(1{,}0,\; m_t + 0{,}05\,(1 - m_t)\,\mathbb{I}[\text{Charge}] + 0{,}04\,\mathbb{I}[n_p \in \{2,5,10,20\}] + \Delta_{\text{sleep}}\Bigr)$$

$$\Delta_{\text{sleep}} = \begin{cases} 0{,}08 & \text{falls } m < 0{,}98 \land n_p > n_{\text{last\_sleep}} \\ 0{,}05 & \text{falls } m \le 0{,}45 \land n_{\text{last\_sleep}} = -1 \text{ (Erststudium)} \\ 0{,}00 & \text{sonst (Anti-Inflations-Wächter)} \end{cases}$$

**Abbildung 5** zeigt den exakten Verlauf beider Meisterschaftskurven sowie des Nettokapitals von `Tressa`.

![Regelkreis vom selbstgesteuerten Studium zum Markt und Meisterschaftskurve mit Anti-Inflations-Wächter](images/art04_fig05_bucle_estudio_tratado_mercado_maestria.svg)

*Abbildung 5. Oberes Band: 6-stufige Kausalpipeline, verifiziert an `Tressa`. Panel A: Reale 12-Tage-Progression der praktizierten Fertigkeit (`0,300 → 1,000`, mit `ExpeL`-Sprüngen an den Tagen 2, 5 und 10) gegenüber der Kontrolle ohne Nachfrage (`Schwarzbier`, flach bei `0,415` von Tag 1 bis Tag 12). Panel B: Kapitalakkumulation von `Tressa` (`25,0 → 194,32 MP`, `7,77×`) bei stabilem Bestand von `4,0 Stk.`.*

Die Daten bestätigen zwei kritische Invarianten: (1) Die nachgefragte Fertigkeit entwickelt sich glatt und glaubwürdig (`0,300 → 0,415 → 0,564 [ExpeL #2] → 0,666 → 0,763 → 0,895 [ExpeL #5] → 0,980 → 0,981..0,983 → 1,000 [ExpeL #10]`) und erwirtschaftet **`+169,32 MP`** netto für `Tressa`; und (2) die Fertigkeit ohne Nachfrage bleibt über **`11` aufeinanderfolgende Schlafnächte hinweg streng bei `0,415` eingefroren**, womit die klassische Pathologie von Simulatoren ausgeschlossen wird, in denen NPCs allein durch Schlafen ohne Ausübung ihres Handwerks zu absoluten Meistern aufsteigen.

---

## 8. Berechnung im Ruhezustand und Nächtliche Synaptische Konsolidierung (`SleepTimeDreamingEngine`)

Im biologischen Gehirn ist der Schlaf kein Leerlaufzustand, sondern ein Zeitfenster für hippocampo-neokortikale Konsolidierung und synaptisches Pruning. Direkt inspiriert vom Konzept des *Sleep-Time Compute & Dreaming* von *Letta* [16], dem Konsolidierungs- und Pruning-Lebenszyklus von *Mem0* [22], der bioinspirierten Architektur von *Supermemory* [18], dem adaptiven Zerfall von *MemoryLayer* [34] sowie der Ebbinghaus-Vergessenskurve [31], wird [`SleepTimeDreamingEngine.execute_sleep_dreaming_cycle()`](../../../memory/dreaming.py#L36-L304) automatisch einmal pro simuliertem Tag ausgelöst, sobald ein hydrierter Agent in seinem zirkadianen Fenster zu Hause ruht (`23:00–05:59` tagaktiv, `06:00–13:59` nachtaktiv; [`autonomous_simulation.py`](../../../core/autonomous_simulation.py#L831-L874)).

### 8.1. Die Fünf Phasen der Nächtlichen Konsolidierung

1. **Phase 1 — Mehrstufiges Ebbinghaus-Pruning, Zeitstempel-freie Deduplizierung und Physiologische Obergrenzen (L55–145):**
   Die aktiven Einträge werden vom jüngsten zum ältesten absteigend nach `(tick, importance)` sortiert, um bei wiederkehrenden Routinen stets die aktuellste Instanz zu bewahren. Einträge der Typen `BACKGROUND`, `FACT`, `SKILL` sowie jede mit `protected_landmark = True` markierte Erinnerung (Dankbarkeit, Betrug, Abhandlungsangebot, aktuelle `ExpeL`-Lektion je Domäne) sind **immun gegen das Pruning**. Auf ungeschützte Episoden und Dialoge wird eine Kaskade angewendet:
   * **Sofortiges Rausch-Pruning:** $\text{imp} < 0{,}30 \implies \text{deaktivieren}$.
   * **Mittelfristiger Zerfall ($>2$ Tage = `192` Ticks):** $\Delta t > 192 \land \text{imp} < 0{,}68 \implies \text{deaktivieren}$.
   * **Langfristiger Zerfall ($>7$ Tage = `672` Ticks):** $\Delta t > 672 \land \text{imp} < 0{,}75 \implies \text{deaktivieren}$.
   * **Normalisierte Deduplizierung (`_dedup_fingerprint()`, L29–33):** Entfernt Zeitmarken `(T-XXXX)` und `[TAG T-XXXX]` per regulärem Ausdruck, bevor die ersten `75` normalisierten Zeichen verglichen werden; dies verhindert, dass identische Alltagsroutinen verschiedener Tage den Kortex sättigen.
   * **Strenge physiologische Obergrenzen (`L24–26`, `L109–144`):**
     * `MAX_ACTIVE_EPISODIC = 110`: Bei Überschreitung von `110` bleiben ausschließlich die `110` Einträge mit der höchsten **Ebbinghaus-Retentionsstärke** erhalten:
       $$R_{\text{Ebb}}(m, t) = \text{importance}(m) \cdot \exp\!\left(-\frac{\max(0,\, t - \text{tick}(m))}{288}\right)$$
       wobei die charakteristische Zeitkonstante $\tau = 288$ Ticks exakt **`3` simulierten Tagen** entspricht.
     * `MAX_ACTIVE_REFLECTIONS = 14`: Behält die `14` jüngsten bzw. salientesten ungeschützten Reflexionen bei.
     * `MAX_INACTIVE_ARCHIVE = 120`: Entfernt überschüssige älteste inaktive Einträge physisch aus `cortex.items` sowie `_bm25_tokens_cache` und **bereinigt verwaiste A-MEM-Verknüpfungen** (`linked_memory_ids`) [20], wodurch über Monate oder Jahre hinweg eine $O(1)$-Komplexität in Arbeitsspeicher und SQLite-Persistenz garantiert wird.

2. **Phase 2 — Induktive Reflexive Synthese (Nächtliches System 2, L146–210):**
   Wählt bis zu `5` neue saliente Erlebnisse ($\text{imp} \ge 0{,}60$, `tick > _last_sleep_tick`) aus und synthetisiert eine integrative Reflexion (`importance = 0,88`) über `gemma-4-e2b` (`task_type="dreaming"`, `max_tokens = 220`), sofern das lokale LLM online ist, oder über deterministische thematische Entitätengruppierung und mittlere Valenz im Offline-Modus (`grounded_thematic_dreaming`).

3. **Phase 3 — Begrenzte Aktualisierung von `CoreMemory` (L212–240):**
   Aktualisiert den Block `<human>`, indem **ausschließlich die vorherige Zeile `- Consolidación T-...` ersetzt wird** (was ein unbegrenztes lineares Wachstum von `<human>` über Wochen hinweg verhindert), und überschreibt `<scratchpad>` mit der aktuellen Nachtsynthese [17].

4. **Phase 3.5 — Anti-Inflations-Synapsenprobe für Fertigkeiten (L242–273):**
   Konsolidiert ausschließlich Fertigkeiten, die seit dem letzten Schlafzyklus neu studiert oder praktiziert wurden (`_last_consolidated_practices`, vgl. Abschnitt 7.3).

5. **Phasen 4 und 5 — Bitemporaler Abgleich und Homöostatisch-Affektive Wiederherstellung (L275–290):**
   Zählt gültige bitemporale Fakten neu aus, setzt $E \leftarrow 1{,}0$ und $\Sigma \leftarrow 0{,}0$ zurück, reduziert die Neugier um `−0,20` (mit Untergrenze `0,20`) und dämpft den PAD-Raum zurück in Richtung Basislinie:
   $$P_{\text{post}} = 0{,}75\,P_{\text{pre}} + 0{,}25\,P_{\text{base}}, \qquad A_{\text{post}} = A_{\text{base}}$$
   Bewusst realistisch wird die **Dominanz ($D$)** beim Schlafen nicht automatisch zurückgesetzt: Ein schweres Trauma oder ein Autonomie-Erwachen hinterlässt eine nachhaltige strukturelle Spur im Kontroll- und Handlungsgefühl der Figur.

### 8.2. Längsschnittevidenz über 30 Tage (`2.880` Ticks) und Benchmark `#5`

Um `SleepTimeDreamingEngine` einem realistischen Stresstest zu unterziehen, führten wir **zwei komplementäre Experimente** durch: (a) eine kontinuierliche Simulation über **`30` Tage (`2.880` Ticks, `seed=42`)** mit hydrierten Agenten `Valia`, `Bruno`, `Tressa` und `Julian`, einem an Tag 1 injizierten Dankbarkeits-Meilenstein (*„Half nach dem großen Schneesturm bei der Reparatur des Dachs der Taverne El Roble“*) und RAM-Profiling via `tracemalloc`; sowie (b) **Benchmark `#5` (`Personality_Stress_Drift_And_Sleep_Recovery`)**, bei dem `20` aufeinanderfolgende adversariale Reize ohne Reset auf `Bruno` einwirken, gefolgt von einem einzelnen Nachtzyklus. **Abbildung 6** fasst beide Ergebnisse zusammen.

![Nächtliche Dreaming-Konsolidierung über 30 Tage und PAD-Erholung in Benchmark #5](images/art04_fig06_dreaming_ebbinghaus_30_dias_y_deriva_pad.svg)

*Abbildung 6. Panel A: Tägliche Entwicklung der Gedächtnisspeicher von `Valia` über 30 Tage (`27` Schlafzyklen), die die strikte Einhaltung der Obergrenzen `MAX_ACTIVE_EPISODIC = 110` (`79` an Tag 30), `MAX_ACTIVE_REFLECTIONS = 14` (`16` inkl. 2 geschützter ExpeL-Meilensteine) und `MAX_INACTIVE_ARCHIVE = 120` (flach bei `120` von Tag 5 bis Tag 30) sowie eine `7/7`-Retentionsrate (`100 %`) des Tag-1-Meilensteins in den Top-3-RRF belegt. Panel B: Kumulierte Entfernung von `1.082` Erinnerungen (`868` dedupliziert + `214` beschnitten) und RAM-Bedarf (`2,01 → 14,98 MB`). Panel C: Exakter Verlauf von Benchmark `#5` bei `Bruno` (`20` Stressschritte + Schlaf in Schritt `S`).*

**Tabelle 4** dokumentiert die exakten Kontrollpunkte der `30`-tägigen Längsschnittreihe:

| Tag | Tick | Aktive Episoden ($\le 110$) | Aktive Reflexionen | Geschützte Meilensteine | Inaktives Archiv ($\le 120$) | Kum. Dedup | Kum. Pruning | HTN-Pläne | Meilenstein T1 Top-3 RRF | RAM `tracemalloc` (MB) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| **1** | `96` | `22` | `3` | `5` | `24` | `24` | `0` | `1` | ✅ `True` | `2,01` |
| **3** | `288` | `32` | `8` | `5` | `115` | `102` | `13` | `1` | — | `3,36` |
| **5** | `480` | `30` | `11` | `6` | **`120`** | `183` | `27` | `1` | ✅ `True` | `4,60` |
| **10** | `960` | `35` | **`16`** | `6` | **`120`** | `407` | `59` | `2` | ✅ `True` | `7,05` |
| **15** | `1.440` | `43` | **`16`** | `8` | **`120`** | `620` | `100` | `4` | ✅ `True` | `10,01` |
| **20** | `1.920` | `66` | **`16`** | `10` | **`120`** | `701` | `138` | `5` | ✅ `True` | `11,47` |
| **25** | `2.400` | `51` | **`16`** | `11` | **`120`** | `799` | `181` | `5` | ✅ `True` | `13,23` |
| **30** | `2.880` | **`79`** | **`16`** | `12` | **`120`** | **`868`** | **`214`** | **`6`** | ✅ **`True` (`7/7`)** | **`14,98`** |

In **Benchmark `#5`** (Panel C von **Abbildung 6**) treibt die kumulierte Belastung durch `20` Stressreize (bewaffneter Bandit, Scheunenbrand, ungerechte Anschuldigung gegen die Gilde) `Bruno` von seiner Basislinie $(P=+0{,}35, A=0{,}40, D=+0{,}50)$ bis an das Extrem $(P=-1{,}00, A=1{,}00, D=-1{,}00)$ mit einer euklidischen Drift von $\|\Delta(P,D)\| = \mathbf{2{,}0180}$. Ein einziger Nachtzyklus von `SleepTimeDreamingEngine` reduziert die Drift um **`−10,3 %`** (`2,0180 → 1,8095`), stellt das `Arousal` vollständig auf den Basalwert wieder her (`1,000 → 0,400`, `−60 %`), regeneriert `25 %` des `Pleasure`-Werts (`−1,000 → −0,662`) und hält den Kernblock `<persona>` **zu 100 % unverändert** (`PASS`).

---

## 9. Skalierbarkeit auf 205 NPCs: `CognitiveLODManager` (Tiers 1–3), Wetter-BFS-Sperrungen und Verlustfreie Memoization

### 9.1. Topologische 3-Stufen-Stratifizierung (`CogLOD`)

Inspiriert von den *Level-of-Detail*-Techniken aus 3D-Grafikengines sowie den Multi-Agenten-Architekturen von *GARP* [11], *Project Sid* [9] und *Lyfe Agents* [12], weist [`CognitiveLODManager`](../../../core/cog_lod.py#L22-L115) jedem der `205` Bewohner dynamisch eine virtuelle kognitive Distanz in Abhängigkeit von der Topologie der `20` Biome von [`SpatialTopologyNetwork`](../../../core/spatial_topology.py#L36-L160) zu ([`autonomy_engine.py`](../../../core/autonomy_engine.py#L376-L385)):

$$d_{\text{cog}}(i, p) = \begin{cases} 5{,}0\text{ m} & \text{falls } \text{loc}(i) = \text{loc}(p) \quad (\text{selber Raum} \Rightarrow \textbf{Tier 1}) \\ 22{,}0\text{ m} & \text{falls } \text{bioma}(i) = \text{bioma}(p) \quad (\text{selbes Biom} \Rightarrow \textbf{Tier 1}) \\ 65{,}0\text{ m} & \text{falls } \text{bioma}(i) \in \mathcal{N}_{\text{ady}}(\text{bioma}(p)) \quad (\text{Nachbarbiom} \Rightarrow \textbf{Tier 2}) \\ 180{,}0\text{ m} & \text{im übrigen Kartengebiet} \quad (\text{Hintergrundbevölkerung} \Rightarrow \textbf{Tier 3}) \end{cases}$$

**Tabelle 5** vergleicht die kognitiven Fähigkeiten, die Aktualisierungskadenz und die Wirtschaftspolitik über die drei Stufen hinweg:

| Eigenschaft | Tier 1 (`Foco_Activo_Inmersivo`) | Tier 2 (`Proximidad_Barrio`) | Tier 3 (`Fondo_Estadistico_Distrito`) |
|---|---|---|---|
| **Topologischer Bereich** | `≤ 30 m` (selber Raum oder Fokusbiom) | `30–100 m` (angrenzende Biome) | `> 100 m` (übrige der 20 Biome) |
| **GOAP-Frequenz in der Simulation** | Jeder Tick (`1/1`) | Jeder Tick (`1/1`) | **Alle `4` Ticks (`1/4` → `−75 %` Auswertungen)** |
| **Nicht-dringliche Ortswechsel-Wahrscheinlichkeit** | `0,65` (dringend = `1,00`) | `0,40` (dringend = `1,00`) | `0,40` (dringend = `1,00`) |
| **Rekursive ToM / Akustik / Atomares HTN** | ✅ Aktiviert | ❌ Eingespart | ❌ Eingespart |
| **`NPC↔NPC`-Dialog mit lokalem LLM** | ✅ Zulässig, wenn beide Tier 1 sind | ❌ Emergente Heuristik-Engine | ❌ Emergente Heuristik-Engine |
| **Homöostase & Ökonomie bei hydrierten Agenten** | `agent.tick_time(1)` + reale Produktion | `agent.tick_time(1)` + reale Produktion | `simulate_background_tick()` $O(1)$ (`0,06–0,14 MP/Tick`) |
| **Steuersenke & täglicher Lebensunterhalt** | `2,4–3,2 MP/Tag` + Zehnt $0{,}04\max(0, m - 95)$ | `2,4–3,2 MP/Tag` + progressiver Zehnt | `2,4–3,2 MP/Tag` + progressiver Zehnt |

### 9.2. Verlustfreie Memoization (`_unhydrated_decision_cache`) und Wetter-BFS-Sperrungen

Obwohl `CogLOD` die Rechenlast in Tier 3 drastisch senkt, ist es in einer Region mit `~201` gleichzeitig nicht hydrierten Bewohnern redundant, in jedem Tick sämtliche Nutzenformeln von `UtilityGOAPPlanner` neu auszuwerten: Für einen nicht hydrierten NPC (`agent_obj is None`) hängt die Entscheidung ausschließlich von seinem **diskreten Zeitplanregime** (nicht von der genauen Uhrzeit innerhalb desselben Blocks), dem Mikroklima seines Bioms, seiner Schicht, seinen Wohn-/Arbeitsorten sowie zwei booleschen Schwellenwerten seines PAD-Vektors (`pleasure < 0,10`, `arousal < 0,25`) ab.

[`AutonomousSimulationEngine._determine_target_location()`](../../../core/autonomous_simulation.py#L158-L196) verdichtet diese Invariante zu einem exakten Cache-Schlüssel `cache_key` pro nicht hydriertem NPC:

```python
cache_key = (
    sched_regime,               # boolesches Tupel aktiver zirkadianer Zeitfenster
    biome_weather,              # aktuelles Mikroklima im Biom des NPC
    len(valid_locs),            # topologische Integrität der Karte
    res_id, work_id, shift,     # feste Orts- und Schichtanker der Figur
    pad.get("pleasure", 0.2) < 0.10,
    pad.get("arousal", 0.3) < 0.25,
)
```

Diese Memoization ist **mathematisch verlustfrei (`0 %` Verhaltensdivergenz)**: Sie liefert exakt dasselbe Ergebnis wie eine Neuberechnung von `UtilityGOAPPlanner.choose_action()`, reduziert die Entscheidungskosten jedoch auf eine $O(1)$-Dictionary-Abfrage, solange der NPC im selben Zeitplanblock und Mikroklima verbleibt. Bevor zudem irgendein Biomwechsel vollzogen wird, führt [`SpatialTopologyNetwork.find_travel_route()`](../../../core/autonomous_simulation.py#L609-L642) eine Breitensuche (**BFS**) über die `30` Inter-Biom-Pässe aus, die dynamisch durch `nieve`, `tormenta`, `viento_fuerte`, `niebla` oder `ola_calor` gesperrt werden können; ist die Route unterbrochen, leitet die Engine den Agenten in die sichere Zuflucht seines Bioms um und löst `Reflexion` (`domain="viaje"`) aus.

**Diagramm 4** fasst die Skalierungspipeline aus `CogLOD`, Memoization und BFS zusammen:

```mermaid
flowchart LR
    P["Spielerfokus<br/>(Biom p)"] --> R["Distanzabbildung<br/>5 m / 22 m / 65 m / 180 m"]
    R --> T1["Tier 1 (Fokus)<br/>14–27 NPCs<br/>Voller Tick + LLM + HTN"]
    R --> T2["Tier 2 (Nachbarbiome)<br/>38–68 NPCs<br/>S1 + GOAP + Cache"]
    R --> T3["Tier 3 (Hintergrund)<br/>110–153 NPCs<br/>1/4 Ticks + O(1)-Ökonomie"]
    T2 --> C{"_unhydrated_decision_cache<br/>78,43% Trefferquote"}
    T3 --> C
    C -- "Treffer O(1)" --> BFS["BFS 30 Wetterpässe<br/>SpatialTopologyNetwork"]
    C -- "Fehltreffer" --> U["UtilityGOAPPlanner"] --> BFS
    T1 --> U
    BFS -- "Offen" --> MV["Ortswechsel + Tagebuch"]
    BFS -- "Gesperrt" --> SH["Biom-Zuflucht + Reflexion"]
```

*Diagramm 4. Populationsskalierungs-Pipeline von Aethelgard v40, die eine 3-Ring-`CogLOD`-Stratifizierung, verlustfreie Memoization für nicht hydrierte NPCs und topologische BFS-Validierung wetterbedingter Passsperrungen kombiniert.*

### 9.3. Reales Empirisches Profiling auf 205 NPCs (`480` Ticks = `5` Tage) und Ehrliche Kritik an Mikrobenchmarks

Wir evaluierten die vollständige Architektur über `480` Ticks (`5` simulierte Tage, `seed=42`, `4` hydrierte Fokusagenten + `201` im Hintergrund) in drei Ceteris-paribus-Konfigurationen und in drei unterschiedlichen Fokusbiomen (**Abbildung 7**).

![CogLOD-Skalierbarkeit Tiers 1–3, Memoization 78,43 Prozent, 19,54x Beschleunigung und Zielhistogramm über 205 NPCs](images/art04_fig07_coglod_escalabilidad_memoizacion_205_npcs.svg)

*Abbildung 7. Panel A: Reale Verteilung der `205` NPCs auf Tiers 1–3 je nach Aufenthaltsbiom des Spielers (`Tal`, `Küste` und `Gebirge`). Panel B: Reale gemessene Kosten in `ms/Tick` im Vergleich zwischen flacher Tier-1-Simulation aller 205 Agenten (`146,64 ms/t`), CogLOD ohne Cache (`9,29 ms/t`), CogLOD + Memoization (`7,51 ms/t` → **`19,54×`**) und Benchmark `#6` (`2,44 ms/t`), bei einer exakten Cache-Trefferquote von **`78,43 %`** (`45.660 / 58.216`). Panel C: Reale prozentuale Verteilung der 9 Ziele über `5` Tage im Vergleich der Gesamtpopulation (`59.794` Auswertungen) gegenüber den `4` hydrierten Agenten (`1.578` Auswertungen).*

Die Messdaten aus **Abbildung 7** liefern drei empirische Schlussfolgerungen von hohem ingenieurwissenschaftlichem Wert:

1. **Reale Beschleunigung um `19,54×` bei `78,43 %` Cache-Trefferquote:** Zwingt man sämtliche `205` NPCs hydriert in ein flaches Tier 1, erfordert dies **`146,64 ms/Tick`** (`6,8 Ticks/s`). Das Aktivieren von `CogLOD` Tier 1–3 mit verzögerter Hydrierung drückt die Zeit auf **`9,29 ms/Tick`** (`15,78×`), und das Zuschalten von `_unhydrated_decision_cache` erzielt **`45.660` Treffer bei `58.216` Abfragen (`78,43 %`)**, wodurch die Latenz weiter auf **`7,51 ms/Tick`** (`133,2 Ticks/s`, insgesamt **`19,54×`** und zusätzliche **`+24 %`** gratis durch den Cache) sinkt. In Benchmark `#6` (24 Ticks reiner Populationssimulation ohne schwere hydrierte Agenten) erreicht die Leistung **`2,44 ms/Tick` (`409,2 Ticks/s`)**.
2. **Getreue stratifizierte Emergenz über alle 9 Ziele:** In Panel C halten die `201` nicht hydrierten Hintergrundbewohner einen glaubwürdigen Lebenspuls aufrecht, verteilt auf `REST_AT_HOME` (`35,2 %`), `WORK_CRAFT` (`31,7 %`), `SOCIALIZE_LEISURE` (`14,9 %`), `SEEK_SHELTER` (`14,2 %`) und `PURSUE_HOBBY` (`3,1 %`), während die `4` hydrierten Fokusagenten die volle psychologische Bandbreite aller **9 Ziele** entfalten (`INVESTIGATE_ATTRACTOR` `30,2 %`, `WORK_CRAFT` `25,7 %`, `REST_AT_HOME` `17,2 %`, `SEEK_SHELTER` `13,1 %`, `PURSUE_HOBBY` `6,0 %`, `PURSUE_ASPIRATION` `3,0 %`, `SOCIALIZE_LEISURE` `2,6 %`, `STUDY_SELF_DIRECTED` `1,3 %`, `EXECUTE_HTN_STEP` `0,9 %`).
3. **Ehrliche methodische Anmerkung — Warum ein synthetischer Mikrobenchmark `CogLOD` unterschätzen kann:** Führt man den vererbten Alias `run_cog_lod_performance_benchmark()` ([`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L399-L428)) mit steigender Anzahl $N \in \{10, 25, 50, 100, 205\}$ bereits hydrierter Agenten aus, sinkt der gemessene Faktor von `1,30×` ($N=10$) auf `0,68×` ($N=205$, `0,068 s` flach vs. `0,101 s` *coglod*). Woher rührt dieses scheinbar paradoxe Ergebnis gegenüber dem realen **`19,54×`**? Weil jener isolierte Mikrobenchmark lediglich zwei winzige Operationen gegeneinander stellt (`drives.tick(1) + system1.evaluate_reaction()` gegenüber `simulate_background_tick()`, das in jeder Iteration eine beschreibende Zeichenkette `f"Horneó hogazas..."` formatiert) und dabei die tatsächlichen Kosten der vollständigen Simulationsschleife vollständig ausblendet: die 9-Ziele-GOAP-Auswertung, RRF-/BM25-Graphen, episodische Einträge, emergente Dialoge, nächtliche Konsolidierung und den `cur_tick % 4`-Filter von Tier 3. Dieser Kontrast illustriert ein Grundprinzip der Evaluation kognitiver Systeme: **Erst End-to-End-Profiling über die vollständige Simulationsschleife erfasst die realen Gewinne der `CogLOD`-Stratifizierung.**

---

## 10. Umfassende Experimentelle Evaluation: 11/11 Wissenschaftliche Benchmarks auf `PASS`

Zur Konsolidierung der reproduzierbaren Verifikation aller in diesem Artikel beschriebenen Subsysteme führten wir in isolierten deterministischen Umgebungen (`enable_local_llm=False`, `seed=42`) die vollständige Batterie der **11 Benchmarks** zu Autonomie, Schlaf, Lernen und Skalierbarkeit (`#5` bis `#14` plus `HTN_Curriculum_Adaptation`) aus und erzielten **`11/11` PASS (`100 %`)**, in vollständiger Übereinstimmung mit der Gesamtsuite von Aethelgard v40 (`20/20` Benchmarks PASS und `67/67` `pytest`-Unit-Tests PASS). **Abbildung 8** zeigt die vollständige Verifikationstafel.

![Vollständiges Scoreboard der 11 wissenschaftlichen Benchmarks zu Autonomie, Schlaf und Skalierbarkeit — alle auf PASS](images/art04_fig08_scoreboard_11_benchmarks_autonomia.svg)

*Abbildung 8. Experimentelle Verifikationstafel der 11 live auf Aethelgard v40 ausgeführten Benchmarks zu Autonomie, Längsschnittgedächtnis, nicht-parametrischem Lernen und Skalierbarkeit.*

**Tabelle 6** dokumentiert Code-Herkunft, wissenschaftliches Bestehenskriterium und exakten empirischen Messwert jeder Prüfung:

| ID | Benchmark (`ScientificBenchmarkSuite`) | Quellmodul | Live gemessene Metrik | Bestehenskriterium | Status |
|---:|---|---|---|---|:---:|
| `#5` | `Personality_Stress_Drift_And_Sleep_Recovery` | [`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L286-L333) | Drift `2,0180 → 1,8095` (`−10,3 %`); `Arousal 1,0 → 0,4`; `<persona>` intakt | `post ≤ pre` und `<persona>` unveränderlich | ✅ **PASS** |
| `#6` | `CogLOD_205_NPCs_Scalability` | [`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L336-L354) | **`2,44 ms/Tick`** (`409,2 Ticks/s`); `T1=27, T2=68, T3=110` | `< 250 ms/Tick` bei 205 NPCs | ✅ **PASS** |
| `HTN` | `HTN_Curriculum_Adaptation` | [`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L359-L377) | **`5/5`** Hindernisse überwunden (`100 %`, Teilaufgabe `corr_*`) | Wiederherstellungsrate $\ge 0{,}90$ | ✅ **PASS** |
| `#7` | `LivingWorld_Gratitude_2Weeks_Persistence` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L19-L100) | `1.344` Ticks, `14` Schlafzyklen, `28` Prunings, Top-3-RRF nach SQLite, `−20 %` | Überlebt Pruning + SQLite + Rabatt | ✅ **PASS** |
| `#8` | `LivingWorld_Fraud_Distrust_And_Guild_Rumor` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L106-L161) | `0`-Tok-Sperre bei `Valia`, Gerücht an `Bruno` (`trust=−0,467`), `+30 %` | Sperre + Verbreitung + Partner-Aufschlag | ✅ **PASS** |
| `#9` | `LivingWorld_Treatise_To_Organic_Market_Offer` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L167-L240) | Neues Gut registriert, Gate `0` Tok, Kauf + Gutschrift + SQLite | Geschlossener Kreis + Persistenz | ✅ **PASS** |
| `#10` | `Phase4_D2A_Hobby_Aspiration_Phobia_AMEM_Diary` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L246-L339) | `HOBBY` + `ASPIRATION` + Vulkanphobie `−0,324` + `4` Tagebuch + `2` A-MEM | 4/4 D2A- und A-MEM-Garantien | ✅ **PASS** |
| `#11` | `Phase4_SelfDirected_Study_And_ExpeL_Reflexion` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L345-L430) | `Tressa` liest Abhandlung autonom + `2` Regeln + `SHELTER = 1,060` | Autonomes Studium + `SHELTER ≥ 1,02` | ✅ **PASS** |
| `#12` | `Phase4_Emergent_NPC_Dialogue_And_Neural_Embeddings` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L436-L512) | `3` Züge ohne Schablonen + ONNX-`384d`-Marge **`+0,687`** (`0,724` vs. `0,037`) | 0 Schablonen + Marge $\ge 0{,}15$ | ✅ **PASS** |
| `#13` | `Phase45_LongMemEval20Q_MultiSeedAblation_LiveHTN` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L518-L600) | LongMemEval **`19/20`** (`95 %`), Ablation **`+0,727`**, `3` Live-HTN-Schritte | Alle Unterkriterien PASS | ✅ **PASS** |
| `#14` | `Phase5_Longitudinal_O1_Stability_Pruning_And_Economy` | [`autonomy_benchmarks.py`](../../../experiments/benchmarks/autonomy_benchmarks.py#L606-L691) | `10` Tage (`960` Ticks): T1 `8,46` → T10 **`4,77 ms/t`**, `62` Erinn., `2` HTN, lebender Bestand | $O(1)$-Stabilität + Pruning + Markt | ✅ **PASS** |

### Exakte Reproduzierbarkeit

Jeder Forscher kann die vollständige Benchmark-Suite sowie sämtliche Unit-Tests vom Wurzelverzeichnis des Repositories aus in weniger als einer Minute replizieren (ohne GPU und ohne externe APIs):

```powershell
$env:PYTHONPATH = "."
python -m experiments.benchmarks
pytest -q
```

---

## 11. Kritische Diskussion, Ehrliche Grenzen und Zukünftige Arbeit

Mit wissenschaftlicher Sorgfalt sind vier strukturelle Grenzen — ergänzt um eine konkrete methodische Verbesserungsmaßnahme — festzuhalten, die bei unserem Audit und unseren Experimenten zutage traten, zusammen mit klaren architektonischen Weiterentwicklungslinien:

1. **Kognitive Asymmetrie zwischen hydrierten NPCs und nicht hydrierter Hintergrundbevölkerung:** Wie **Abbildung 7C** gezeigt hat, verwenden die `201` nicht hydrierten Bewohner deterministische zirkadiane Näherungen in `UtilityGOAPPlanner` (`curiosity=0,45`, `epistemic_hunger=0,25`, ohne eigene narrative Felder oder HTN-Pläne), bis der Spieler mit ihnen interagiert oder sie explizit hydriert werden. Dies erklärt die Beschleunigung von **`19,54×`**, bedeutet jedoch, dass Ziele höherer Ordnung (`STUDY_SELF_DIRECTED`, `EXECUTE_HTN_STEP`, `INVESTIGATE_ATTRACTOR`) ausschließlich in der hydrierten Teilmenge emergieren. Eine natürliche Weiterentwicklung besteht in einer **automatischen dynamischen Promotion/Dehydrierung nach Nähe (Tier 1 $\leftrightarrow$ Tier 3)** mit SQLite-Unterbau, die temporär die `~15–25` Nachbarn im Fokusbiom des Spielers hydriert und ihren Zustand beim Entfernen persistiert.
2. **Phobieerkennung auf Basis fester lexikalischer Umgebungsexpansion:** `compute_phobia_penalty()` expandiert Zielorts-Bezeichner in vier semantische Familien (`volcan/forja`, `mina/caverna`, `montana/atalaya`, `lago/puerto`). Zwar ist dies wirksam und arbeitet im Mikrosekundenbereich, erfasst jedoch keine dynamischen Umweltgefahren, die sich nicht im Raumbezeichner widerspiegeln (etwa ein vorübergehender Brand in einer Taverne im Tal). Eine Kopplung der Phobiestrafe an **dynamische Raumzustands-Tags** (`location.active_hazards`) sowie an **dichte Affordanz-Embeddings** würde diese Grenze beseitigen.
3. **Langsames Anwachsen von `protected_landmarks` über mehrjährige Zeithorizonte:** In unserer `30`-Tage-Simulation (**Tabelle 4**) hielten die physiologischen Obergrenzen Episoden (`79 ≤ 110`), Reflexionen (`16`) und das inaktive Archiv (`120`) streng beschränkt. Dennoch wuchs die Zahl geschützter Meilensteine (`protected_landmark=True`) allmählich von `5` (Tag 1) auf `12` (Tag 30) durch die Akkumulation biografischer Ereignisse und bemerkenswerter Transaktionen an, was `active_total` von `31` auf `167` anhob. Über Zeithorizonte von mehreren simulierten Jahren (> `1.000` Tage) empfiehlt sich die Einführung einer **hierarchischen Meilenstein-Destillation pro Jahreszeit** (*Episodic-to-Biographical Compaction* nach Art von *Zep* [19] und *HippoRAG 2* [21]), die ältere Meilensteine in eine einzige jahreszeitliche `BACKGROUND`-Zusammenfassung verschmilzt.
4. **Persistenz der Dominanz-Narbe (`D`) nach akutem Stress:** In Benchmark `#5` stellte `SleepTimeDreamingEngine` das `Arousal` vollständig (`1,0 → 0,4`) und `25 %` des `Pleasure`-Werts wieder her, beließ jedoch $D = -1{,}00$ nach `20` aufeinanderfolgenden Traumata. Obwohl psychologisch vertretbar (Schlaf beruhigt die physiologische Alarmbereitschaft, löscht jedoch keine erlernte Hilflosigkeit), sollte das Modell eine **soziale Regeneration der Dominanz** nach wiederholten Zyklen handwerklichen Erfolgs, gemeinschaftlicher Unterstützung oder Behandlung im Tempel bzw. in der Apotheke integrieren.
5. **Refaktorierung des vererbten Mikrobenchmarks `run_cog_lod_performance_benchmark()`:** Wie in Abschnitt 9.3 dokumentiert, würden der Ersatz der unnötigen Zeichenkettenformatierung in `simulate_background_tick()` durch verzögerte Formatierung (*lazy formatting*) sowie die Ausrichtung des Mikrobenchmarks an der realen Schleife von `AutonomousSimulationEngine` die Diskrepanz zwischen Mikrobenchmark (`0,68×`) und realer Systemleistung (`19,54×`) schließen.

---

## 12. Fazit und Übergang zu Artikel 05

Dieser vierte Artikel hat nachgewiesen, dass es möglich ist, genuin autonome NPCs zu konstruieren — gesteuert durch **9 kontinuierliche homöostatische Antriebe (`D2A`)**, **nicht geklonte Psyche und 7 phobische Archetypen**, **9 kompetitive Ziele (`UtilityGOAPPlanner`)**, **hierarchische Planung mit Selbstheilung (`HTN` `5/5`)**, **nicht-parametrisches Erfahrungslernen (`ExpeL`/`Reflexion`)**, **selbstgesteuertes Studium gekoppelt an reale Produktion** sowie **nächtliche synaptische Konsolidierung (`Dreaming`)** —, die eine Bevölkerung von **`205` Bewohnern in `7,51 ms/Tick` (`19,54×` schneller als eine flache Simulation)** bei über simulierte Monate hinweg in $O(1)$ begrenztem Speicher und **`11/11` wissenschaftlichen Benchmarks auf `PASS`** tragen.

Nachdem nun das **Gedächtnis** (**Artikel 02**), die **Gesprächsgrenze und Dual-Inferenz** (**Artikel 03**) sowie die **individuelle Autonomie auf Populationsebene** (**Artikel 04**) gelöst sind, besteht der nächste logische Schritt darin zu beobachten, was geschieht, wenn `205` autonome Agenten dauerhaft unter physischer Knappheit, politischen Institutionen, Familienbanden, Geheimnissen und Justiz miteinander interagieren. Im kommenden **Artikel 05 (*Emergente Gesellschaft: Klima→Markt-Ökonomie, Governance, Verwandtschaft, ToM-Geheimnisse und Regionale Ordnung*)** auditieren und messen wir, wie Gildengesetze, Boykotte, Kredite, drei demografische Generationen, durch Theory of Mind 2. Ordnung aufgedeckte Untreue sowie Gesundheits- und Justizzyklen in Aethelgard v40 emergieren.

---

## 13. Wissenschaftliche Literatur

1. Wang, Y., Chen, Y., Zhong, F., Ma, L., & Wang, Y. (2024/2025). *Simulating Human-like Daily Activities with Desire-driven Autonomy (D2A)*. ICLR / arXiv:2412.06435. https://arxiv.org/abs/2412.06435
2. Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023). *Humanoid Agents: Platform for Simulating Human-like Generative Agents*. arXiv:2310.05418. https://arxiv.org/abs/2310.05418
3. Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. UIST 2023 / arXiv:2304.03442. https://arxiv.org/abs/2304.03442
4. Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. TMLR / arXiv:2305.16291. https://arxiv.org/abs/2305.16291
5. Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2023/2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI / arXiv:2308.10144. https://arxiv.org/abs/2308.10144
6. Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. NeurIPS 2023 / arXiv:2303.11366. https://arxiv.org/abs/2303.11366
7. Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023). *CoALA: Cognitive Architectures for Language Agents*. Transactions on Machine Learning Research (TMLR) / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
8. Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., et al. (2023). *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia*. Google DeepMind / arXiv:2312.03664. https://arxiv.org/abs/2312.03664
9. Altera / MIT (2024). *Project Sid: Many-Agent Simulations Toward AI Civilization*. arXiv:2411.00114. https://arxiv.org/abs/2411.00114
10. Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., et al. (2025). *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. https://arxiv.org/abs/2502.08691
11. Molino, A., et al. (2026). *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine*. arXiv:2611.11064. https://arxiv.org/abs/2611.11064
12. Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023). *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions*. arXiv:2310.02172. https://arxiv.org/abs/2310.02172
13. Mian, M., et al. (2026). *LLM-Based NPCs in Video Games: A Systematic Mapping Study*. arXiv:2611.05427. https://arxiv.org/abs/2611.05427
14. Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). *Large Language Models and Games: A Survey and Roadmap*. arXiv:2402.18659. https://arxiv.org/abs/2402.18659
15. Bhardwaj, A., et al. (2026). *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane*. arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1
16. Letta Documentation (2025–2026). *Memory & Dreaming: Asynchronous Sleep-Time Compute and MemFS*. https://docs.letta.com/configuration/memory
17. Letta Documentation (2025–2026). *Memory Blocks (Core Memory) & Agent Memory: How to Build Agents That Learn and Remember*. https://docs.letta.com/v1-sdk/memory/memory-blocks · https://www.letta.com/blog/agent-memory/
18. Supermemory AI (2025–2026). *Memory Engine for AI: A Brain-Inspired Design*. https://supermemory.ai/blog/memory-engine/
19. Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956. https://arxiv.org/abs/2501.13956
20. Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. arXiv:2502.12110. https://arxiv.org/abs/2502.12110
21. Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)*. arXiv:2502.14802. https://arxiv.org/abs/2502.14802
22. Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. arXiv:2504.19413. https://arxiv.org/abs/2504.19413
23. Vectorize / Hindsight (2026). *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers*. https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models
24. MemoryLake (2026). *Persistent AI Memory for Games & 9 Best Memory Systems for AI Game NPCs & Worlds in 2026*. https://www.memorylake.ai/solutions/games · https://www.memorylake.ai/en/blogs/best-memory-systems-for-ai-game-npcs-and-worlds
25. Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*. ICLR / arXiv:2410.10813. https://arxiv.org/abs/2410.10813
26. Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024) & Park, J. S. et al. (2024). *LoCoMo: Evaluating Very Long-Term Conversational Memory of LLM Agents* (`arXiv:2402.17753`) & *Generative Agent Simulations of 1,000 People* (`arXiv:2411.10109`). https://arxiv.org/abs/2402.17753 · https://arxiv.org/abs/2411.10109
27. Orkin, J. (2006). *Three States and a Plan: The A.I. of F.E.A.R.* Proceedings of the Game Developers Conference (GDC 2006), San Jose, CA.
28. Mark, D. (2009). *Behavioral Mathematics for Game AI*. Course Technology / Cengage Learning.
29. Nau, D. S., Au, T.-C., Ilghami, O., Kuter, U., Murdock, J. W., Wu, D., & Yaman, F. (2003). *SHOP2: An HTN Planning System*. Journal of Artificial Intelligence Research (JAIR), 20, 379–404.
30. Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. MIT Press, Cambridge, MA.
31. Ebbinghaus, H. (1885). *Über das Gedächtnis: Untersuchungen zur experimentellen Psychologie*. Duncker & Humblot, Leipzig.
32. Ryan, R. M., & Deci, E. L. (2000). *Self-Determination Theory and the Facilitation of Intrinsic Motivation, Social Development, and Well-Being*. American Psychologist, 55(1), 68–78.
33. Kahneman, D. (2011). *Thinking, Fast and Slow*. Farrar, Straus and Giroux, New York.
34. Scitrera (2025–2026). *MemoryLayer: Memory Infrastructure for AI Agents*. https://github.com/scitrera/memorylayer · https://memorylayer.ai/
