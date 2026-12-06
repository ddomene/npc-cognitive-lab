# Artikel 05 — Emergente Gesellschaft, Territorialökonomie, Fraktions-Governance, 3G-Verwandtschaft, Geheimnisse mit Theory of Mind 2. Ordnung, Gemeindegesundheit und Bezirksjustiz

> ⬅️ [Zurück zur Haupt-README](../../../README.de.md) · 📚 [Serienverzeichnis](README.md) · ◀️ [Artikel 04: Autonomie D2A, Utility GOAP + HTN, ExpeL, Dreaming und CogLOD](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · ▶️ [Artikel 06: 91-Tage-Evaluation, 20 Benchmarks, Profiling und Reproduzierbarkeit](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · [🇬🇧 English](../en/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · [🇫🇷 Français](../fr/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · 🇩🇪 **Deutsch**
>
> **Reihe:** NPC Cognitive Lab — Umfassende Wissenschaftliche Dokumentation (Artikel 05 von 06)  
> **Auditierte Module:** [`core/resource_market.py`](../../../core/resource_market.py), [`core/spatial_topology.py`](../../../core/spatial_topology.py), [`core/services/economy_politics_service.py`](../../../core/services/economy_politics_service.py), [`core/governance_engine.py`](../../../core/governance_engine.py), [`core/agency_tools.py`](../../../core/agency_tools.py), [`core/social_institutions.py`](../../../core/social_institutions.py), [`core/reputation_commerce.py`](../../../core/reputation_commerce.py), [`memory/social_diffusion.py`](../../../memory/social_diffusion.py), [`core/kinship_engine.py`](../../../core/kinship_engine.py), [`core/social_bonds_engine.py`](../../../core/social_bonds_engine.py), [`core/secrets_and_drama_engine.py`](../../../core/secrets_and_drama_engine.py), [`core/theory_of_mind.py`](../../../core/theory_of_mind.py), [`core/epidemic_rumors.py`](../../../core/epidemic_rumors.py), [`core/health_justice_engine.py`](../../../core/health_justice_engine.py), [`core/world_server.py`](../../../core/world_server.py), [`memory/persistence.py`](../../../memory/persistence.py), [`experiments/benchmarks/society_benchmarks.py`](../../../experiments/benchmarks/society_benchmarks.py)  
> **Reproduzierbare empirische Evidenz:** Gesellschafts- und ToM-Benchmarks (`#3`, `#8`, `#15`–`#20`): **`8/8` PASS (`100 %`)** · Kontrollierte Klima-Markt-Simulation über `7` Tage (`672` Ticks, `3` Zweige) · Paritätisches Parlament `6` Anträge × `8` Stimmberechtigte auf dem Zensus von `205` NPCs in `4` Fraktionen · Lebendige Demografie `3` Jahre (`1.095` Tage) · Bindungsnetz `10` Tage (`78 → 603` Kanten) · Geheimniskaskade mit ToM 2. Ordnung + Gerüchte-Epidemie · Gesundheits- (`6` Heilerinnen) und Justizregelkreis (`18` Wachen) · `pytest`-Suite: **`67/67` PASS**

![Redaktionelles Titelbild: Emergente Gesellschaft von Aethelgard — Territorialökonomie und Karawanen, gesetzgebende Versammlung aus vier Fraktionen, Genealogie über drei Generationen, Geheimnisnetzwerk mit Theory of Mind, Apothekerinnen und Bezirksjustiz](../images/art05_portada_sociedad_emergente_aethelgard.png)

---

## Zusammenfassung (*Abstract*)

Eine robuste individuelle Kognition — ein 6-modales bitemporales Gedächtnis (**Artikel 02**), ein dualer Router im Submillisekundenbereich (**Artikel 03**) sowie ein autonomer Regelkreis aus `D2A + Utility GOAP + HTN + ExpeL + Dreaming + CogLOD` (**Artikel 04**) — stellt eine notwendige, jedoch noch keine hinreichende Bedingung dafür dar, dass sich eine Population von `205` Nicht-Spieler-Charakteren (NPCs) wie eine **genuin emergente Gesellschaft** verhält. Wird die Wirtschaft als zufällige Preisfluktuation abgekoppelt von der Geografie modelliert, beschränkt sich Politik auf kosmetische Menüs ohne reale Gemeindekasse, bleiben Familien bloße Textzeichenketten ohne genealogischen Graphen und sickern Geheimnisse durch globale Allwissenheit durch, so zerfällt die Simulation in eine Ansammlung isolierter Individuen, die sich zwar eine Karte teilen, aber keine Institutionen.

Dieser fünfte Artikel präsentiert, formalisiert mathematisch und validiert empirisch die vollständige Architektur der **Emergenten Gesellschaft (Phasen 6–8)** von **NPC Cognitive Lab (Aethelgard v40)**, die unmittelbar auf `VanguardCognitiveCortex`, `BiTemporalStore`, `TheoryOfMindEngine`, `MoralLedger`, `NarrativeFieldManager` und transaktionaler `SQLite`-Persistenz aufsetzt. Die Architektur koppelt vier institutionelle Säulen, die auf einer Consumer-CPU ohne Abhängigkeit von *LLM-per-Tick*-Aufrufen ausgeführt werden:

1. **Territorialökonomie und Bilaterale Agency (Phase 6A):** kausale Kopplung zwischen Biomklima, den `30` topografischen Pässen von `SpatialTopologyNetwork` (Unwetter reduzieren Karawanen auf `15 %`), den knappheitselastischen Preisen von `CityResourceMarket`, den bilateralen Werkzeugen `NPCAgencyToolbox` (`NPC↔NPC`-Handel mit Steuererhebung, befristete Verträge, Darlehen zu `0 %` innerhalb der Familie gegenüber `+10 %` im Handel sowie Sponsoring von Bauprojekten auf `100` bebaubaren Parzellen) und dem 5-stufigen Handelsarbitrator `SocialReputationEngine` in Verbindung mit mehrstufiger Gildendiffusion (`SocialKnowledgeDiffusionEngine`).
2. **Fraktions-Governance und Bitemporale Gesetzgebung (Phase 6B):** automatische Verteilung der `205` NPCs auf `4` reale Fraktionen (`gremio_artesanos`, `camara_mercantil`, `guardia_comarcal`, `circulo_erudito`), `6` kontextuelle Anträge vor der Versammlung mit auditierbarer elektoraler Nutzenfunktion (Fraktion, Liquidität, Gemeindekasse, Kernwerte, `ToM`-Verdacht und sozialer/familiärer Bias), effektive Einnahmenerhebung zugunsten der Gemeindekasse, verbindliche Gildenembargos (`GUILD_BOYCOTT`) sowie eine bitemporale Gesetzeshistorie, abfragbar über `query_policy_as_of(key, tick)`.
3. **3G-Verwandtschaft, Lebendige Demografie, 5D-Bindungen und Geheimnisse mit Theory of Mind 2. Ordnung (Phase 7):** inferentieller genealogischer Graph über drei Generationen (`KinshipEngine`, `12` Beziehungstypen), strikte Anti-Konsanguinitäts-Firewall (`CLOSE_BLOOD_CODES`, `8` gesperrte Codes), bitemporale Eheschließungen und Scheidungen, Empfängnis, dynamische Geburten (`205 → 206+`), stufenweises Aufwachsen (`infante → niño → aprendiz → adulto`), optionale Alterssterblichkeit `>80` Jahre mit Silbererbschaftsverteilung, 5D-Affektnetzwerk (`SocialBondsEngine`, `8` Stadien und $O(N^2)$-Pruning bei `2.500` Bindungen), *Voyager*-Mentoring, das ausführbare Fertigkeiten auf **`65 %`** Meisterschaft klont (gegenüber **`45 %`** bei informeller Diffusion), nepotistischer politischer Bias (`+0,280` bis `−0,550`) sowie die Engine für asymmetrische Geheimnisse `SecretsAndDramaEngine`, gekoppelt an *Sally–Anne*-Fehlannahmen 2. Ordnung (`TheoryOfMindEngine`) und emotionale epidemische Gerüchteausbreitung mit Skepsisfilter (`RumorEpidemicEngine`).
4. **Gemeindegesundheit und Bezirksjustiz (Phase 8):** `6` Heilerinnen/Apothekerinnen, die `3` Leiden mit periodischem Energieverlust behandeln (fairer Tarif mit Steuer für Zahlungsfähige und solidarische Versorgung zu `0,0 MP` für Verwandte oder Zahlungsunfähige, zuzüglich eines automatischen Gesundheitsattraktors ab `≥3` Erkrankten), sowie `18` Bezirkswachen, die `3` Deliktarten bearbeiten, Bußgelder für die Gemeindekasse einziehen, bei Zahlungsunfähigkeit temporäre Haft anordnen und bitemporale Vorstrafen eintragen.

Die reproduzierbaren Live-Experimente auf Aethelgard v40 bestätigen: (a) Sämtliche **`8/8` Benchmarks** zu emergenter Gesellschaft, `ToM` und Längsschnittskalierbarkeit bestehen zu **`100 %`** (`F1 = 1,00` bei Widersprüchen und *Sally–Anne*-Fehlannahme, `12/12` im `14`-Tage-Gedächtnis bei **`94,2 %`** Token-Ersparnis gegenüber der vollständigen Historie); (b) in einer kontrollierten `7`-tägigen Klima-Markt-Simulation (`672` Ticks) führt die Blockade von `granja` und `bosque` zu einem vollständigen Mehl-Stockout (`0,00 Stk.`) und einem Inflationsgipfel von **`52,49 MP` (`3,50×`)**, während das gesetzgeberische Eingreifen der Versammlung (`EMERGENCY_SUBSIDY` + `SOLIDARITY_PRICE_CAP` `2,0×`) den Mindestbestand auf **`12,15 Stk.`** abfedert, die Preisspitze um **`−29,7 %`** (`36,89 MP`) kappt, Holz bei **`20,00 MP`** deckelt (vs. `23,67 MP`) und exakt **`60,0 MP`** realer Mittel aus der Gemeindekasse beansprucht (`120,0 → 60,0 MP`); (c) die `3`-Sprung-Gildendiffusion von Betrug (`Valia → Bruno → Tressa → Kaelen`) reproduziert invariant `trust = −0,467`, `ToM = 0,350` sowie den Aufschlag `1,30×` + Münzprüfung dank des Herkunftsfaktors `0,40`; (d) das soziale Netzwerk wächst innerhalb von `10` Tagen organisch von **`78 → 603` Bindungen**, und die Enthüllung einer heimlichen Untreue lässt `Nalias` `ToM`-Verdacht von `0,10 → 0,95` schnellen, stürzt die Affinität von `+0,35 → −0,75` (`enemy`), verbucht die bitemporale Scheidung (`as_of(15) = verheiratet` vs. `as_of(50) = geschieden`) und erzeugt eine Stimmkluft von **`Δ = 1,170`** zwischen dem Bruder des Antragstellers (`Hal: +0,742 YES`) und seiner betrogenen Ex-Ehefrau (`Nalia: −0,428 NO`); und (e) die Heilbehandlung bei `T-42` kehrt den Energieverlust um (`0,53 → 0,88` gegenüber dem unbehandelten Verfall bis zum Floor `0,08`), während `Belisarios` Patrouille netto **`+37,0 MP`** für die Gemeindekasse einnimmt (`120,0 → 157,0 MP`) und den zahlungsunfähigen Täter für `48` Ticks in Haft nimmt.

**Schlüsselwörter:** *Emergente Gesellschaft, Agentenbasierte Ökonomie, Institutionelle Governance (Ostrom), Bitemporale Gesetzgebung, Handelsreputation, Gildendiffusion, 3-Generationen-Verwandtschaft, Anti-Konsanguinität, Lebendige Demografie, 5D-Sozialbindungen, Elektoraler Nepotismus, Theory of Mind 2. Ordnung (Sally–Anne), Gerüchte-Epidemie, Gemeindegesundheit, Bezirksjustiz.*

---

## 1. Einleitung: Vom Autonomen Agenten zur Emergenten Institutionellen Gesellschaft

Die rechnergestützten Sozialwissenschaften demonstrieren seit drei Jahrzehnten, dass komplexe makroskopische Phänomene — räumliche Segregation [9], Kollaps oder Nachhaltigkeit von Allmendegütern [1], Evolution reziproker Kooperation [7], Preisbildung und Ungleichheit [6] — aus einfachen lokalen Regeln zwischen heterogenen Agenten hervorgehen können. Mit dem Aufkommen Großer Sprachmodelle (LLMs) hat das Forschungsfeld einen qualitativen Sprung hin zu sprachlichen und kognitiven Simulationen synthetischer Gesellschaften vollzogen: *Generative Agents* zeigte emergente soziale Koordination zwischen `25` Bewohnern in Smallville [4]; *Concordia* formalisierte physische und soziale Vermittlung über einen *Game Master* [5]; *Project Sid* skalierte die Simulation auf Hunderte von Agenten mit Rollen, Handel, Regeln und gemeinsamer Kultur [2]; und *AgentSociety* modellierte großskalige gesellschaftliche Dynamiken mit Institutionen und sozioökonomischen Befragungen [3], ergänzt durch Simulationsstudien mit `1.000` realen Personen [32] sowie die systematischen Übersichten zu LLM-gestützten NPCs von Mian et al. (2026) [34] und Gallotta et al. (2024) [35].

Überträgt man diese Fortschritte jedoch von kurzzeitigen Laborexperimenten auf einen persistenten, lokal betriebenen Simulator mit `205` Bewohnern, Langzeitgedächtnis und Echtzeitdialog [19, 20, 31, 33], treten **fünf wiederkehrende Pathologien** auf, die jede institutionelle Glaubwürdigkeit zerstören:

1. **Dekorative, vom Territorium abgekoppelte Wirtschaft:** Viele Simulatoren erzeugen Preisschwankungen über Gaußsches Rauschen oder verbale Zusicherungen im *Prompt*, ohne Klima, blockierte physische Routen, erschöpfbare Lagerbestände, reale Liquidität in Silbermünzen (`MP`) oder Steuererhebung zu koppeln. Ein Händler beklagt „schreckliche Knappheit“, während sein unendliches Warenlager Güter zu Festpreisen abgibt.
2. **Theatralische Politik ohne bitemporale Bindungswirkung:** Rein textuelle LLM-Abstimmungen verwässern regelmäßig die Rechenschaftspflicht: Ein Dekret wird im Dialog erwähnt, verändert aber weder den realen Steuersatz noch bucht es Mittel aus einer Gemeindekasse ab, verhindert keinen Handel mit einem sanktionierten Betrüger und lässt sich nicht retrospektiv prüfen („Welches Gesetz galt an Tag 15 vor der Reform?“).
3. **Genealogische Amnesie und flache Beziehungen:** Klassische narrative Weltgeneratoren wie *Comme il Faut (CiF)* [12] und *Talk of the Town* [13] haben gezeigt, dass glaubwürdiges soziales Drama explizite Verwandtschaftsnetze, Normen, asymmetrische Erinnerung und demografische Übergänge verlangt. In flachen LLM-Architekturen schrumpfen Beziehungen auf einen einzigen Freundschaftswert oder Freitext zusammen: Es gibt keine transitive Inferenz von Cousins, Großeltern oder Schwägern, keine strukturellen Barrieren gegen blutsverwandte Ehen, und Sippen entwickeln sich weder durch Geburten noch durch Lehrverhältnisse oder Erbschaften weiter.
4. **Soziale Allwissenheit und Fehlen von Theory of Mind 2. Ordnung:** Wird ein Geheimnis (etwa Untreue oder Betrug) auf eine globale Tafel geschrieben, die alle Agenten einsehen, verschwindet die epistemische Asymmetrie, die das menschliche Zusammenleben prägt [10, 11]. Ein betrogener Ehepartner muss eine **verifizierbare Fehlannahme** (*Sally–Anne*) aufrechterhalten, bis ein Augenzeuge oder eine Klatschkette den Sachverhalt durchsickern lässt und einen messbaren affektiven, moralischen, ehelichen und politischen Umbruch auslöst.
5. **Physiologische Immunität und zivile Straflosigkeit:** In Gesellschaften ohne wirksame Krankheiten und ohne sanktionsfähige Sicherheitsorgane bleiben wirtschaftliche Verwundbarkeit und Rivalität ohne strukturelle Konsequenzen — weder entsteht Solidarität gegenüber Mittellosen noch fließen Bußgelder, und es bilden sich keine Vorstrafen, die im historischen Gedächtnis fortbestehen.

**NPC Cognitive Lab (Aethelgard v40)** löst diese fünf Pathologien nach demselben Leitprinzip der **kognitiven Entkopplung**, das in den Artikeln 01–04 etabliert wurde [18, 25, 26, 36]: **Physische, ökonomische, fiskalische, genealogische, affektive, epistemische, gesundheitliche und rechtliche Gesetzmäßigkeiten laufen als deterministische, auditierbare und in `SQLite` serialisierbare Kausal-Engines, während jede institutionelle Folge automatisch in den 6-modalen `VanguardCognitiveCortex` jedes betroffenen NPCs eingespeist wird (bitemporale Fakten `as_of`, Entitätsgraph, `TheoryOfMindEngine`, `MoralLedger` und `NarrativeFieldManager`)**. Auf diese Weise halluziniert das LLM niemals die soziale Wirklichkeit: **Es erzählt, argumentiert und schlussfolgert auf Basis eines strikt konsistenten institutionellen Zustands.**

**Abbildung 1** fasst die Makroarchitektur der Phasen 6–8 und ihre bidirektionale Kopplung über das gemeinsame kognitive Substrat zusammen.

![Makroarchitektur der Emergenten Gesellschaft (Phasen 6–8): Vier Gekoppelte Institutionensäulen](images/art05_fig01_arquitectura_sociedad_emergente_fases678.svg)

*Abbildung 1. Makroarchitektur der vier institutionellen Säulen von Aethelgard v40 (Phasen 6A, 6B, 7 und 8), vernetzt über das gemeinsame kognitive Substrat (`VanguardCognitiveCortex`, `BiTemporalStore`, `TheoryOfMindEngine`, `MoralLedger`, `NarrativeFieldManager`) und transaktional persistiert in `data/aethelgard.db`.*

Um vor der Detailanalyse der einzelnen Engines ein einheitliches Bild des der gesamten Gesellschaft zugrunde liegenden Datenmodells zu vermitteln, zeigt **Diagramm 1** das Entity-Relationship-Schema, das Individuen, Verwandtschaft, 5D-Bindungen, Mentorings, Geheimnisse, Gesetzesanträge, Kredite und Strafvorfälle miteinander verknüpft:

```mermaid
erDiagram
    NPC ||--o{ KINSHIP_EDGE : "PARENT_OF"
    NPC ||--o{ MARRIAGE_RECORD : "heiratet_oder_scheidet"
    NPC ||--o{ PREGNANCY_RECORD : "traegt_Nachkommen_aus"
    NPC ||--o{ SOCIAL_BOND : "pflegt_5D_Bindung"
    NPC ||--o{ MENTORSHIP_RECORD : "Mentor_oder_Lehrling"
    NPC ||--o{ SECRET_RECORD : "Akteur_Ziel_oder_Mitwisser"
    NPC ||--o{ POLITICAL_MOTION : "beantragt_oder_stimmt"
    NPC ||--o{ LOAN_RECORD : "Kreditnehmer_oder_Geber"
    NPC ||--o{ AILMENT_RECORD : "erkrankt_oder_heilt"
    NPC ||--o{ CRIME_INCIDENT : "Taeter_Opfer_oder_Wache"

    NPC {
        string name PK
        string role
        string faction_id
        string family_name
        int age
        string life_stage
        float silver_coins
    }
    KINSHIP_EDGE {
        string parent_name FK
        string child_name FK
        string relation_code
    }
    MARRIAGE_RECORD {
        string marriage_id PK
        string spouse_a FK
        string spouse_b FK
        int married_tick
        int divorced_tick
        string status
    }
    PREGNANCY_RECORD {
        string pregnancy_id PK
        string mother FK
        string father FK
        int conceived_tick
        int due_tick
        bool delivered
    }
    SOCIAL_BOND {
        string pair_key PK
        float affinity
        float trust
        float romantic
        float respect
        float familiarity
        string stage
    }
    MENTORSHIP_RECORD {
        string mentorship_id PK
        string mentor FK
        string apprentice FK
        int skills_transferred
        int lessons_transferred
    }
    SECRET_RECORD {
        string secret_id PK
        string secret_type
        string status
        string knowers_set
        int created_tick
    }
    POLITICAL_MOTION {
        string motion_id PK
        string motion_type
        string proposer_name FK
        string status
        int votes_yes
        int votes_no
    }
    LOAN_RECORD {
        string loan_id PK
        string borrower FK
        string lender FK
        float principal
        float repayment_due
        string status
    }
    AILMENT_RECORD {
        string ailment_id PK
        string patient FK
        string ailment_type
        bool active
        string cured_by
    }
    CRIME_INCIDENT {
        string incident_id PK
        string offender FK
        string crime_type
        float fine_collected
        int detained_until_tick
    }
```

*Diagramm 1. Entity-Relationship-Modell (`erDiagram`) der institutionellen und sozialen Strukturen von Aethelgard v40. Jede Entität wird deterministisch über `to_dict()` / `load_dict()` in den `SQLite`-Speicherabzug der Welt serialisiert und projiziert auditierbare Fakten in den Kortex der beteiligten NPCs.*

---

## 2. Territorialökonomie im Geschlossenen Regelkreis: Klima $\rightarrow$ Topografische Pässe $\rightarrow$ Markt $\rightarrow$ Versammlung (Phase 6A)

Die Wirtschaft von Aethelgard ist kein Zufallszahlengenerator, sondern ein **physisch-räumliches Flusssystem mit politischer Rückkopplung**, implementiert zwischen [`core/spatial_topology.py`](../../../core/spatial_topology.py), [`core/resource_market.py`](../../../core/resource_market.py) und [`core/services/economy_politics_service.py`](../../../core/services/economy_politics_service.py).

### 2.1 Topologie der Routen, Rohstoffe und Knappheitselastizität

Die Regionalkarte gliedert sich in `20` Biome, die über `30` passierbare Übergänge (`SpatialPass`, [`core/spatial_topology.py#L26-L36`](../../../core/spatial_topology.py#L26-L36)) miteinander verbunden sind. Jeder Pass legt Unwetterschwellen fest, oberhalb derer der Handelsverkehr unterbrochen wird (`check_pass_transit()`, [`core/spatial_topology.py#L387`](../../../core/spatial_topology.py#L387)). Registriert [`get_climate_disrupted_biomes()`](../../../core/services/economy_politics_service.py#L261-L297) Stürme, Schneestürme oder extremen Nebel auf den Pässen nach Oakhaven (`valle`), markiert das System das Herkunftsbiom als logistisch abgeschnitten.

Der Zentralmarkt [`CityResourceMarket`](../../../core/resource_market.py#L38-L50) verwaltet `5` Kernrohstoffe, die jeweils an ihr Herkunftsbiom gebunden sind — zuzüglich jedes neuen Handwerksguts, das NPCs nach dem Studium von Abhandlungen dynamisch erschaffen (**Artikel 04**, Abschnitt 5):

| Rohstoff-ID | Handelsbezeichnung | Herkunftsbiom | Basispreis (`MP`) | Anfangsbestand (`Stk.`) | Tagesverbrauch (`Stk./Tag`) | Zielpuffer (`1,6×`) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| `trigo` | Säcke Hochlandweizen | `granja` | `8,00` | `50,0` | `12,0` | `19,2` |
| `harina` | Backstarkes Weißmehl | `granja` | `15,00` | `30,0` | `10,0` | `16,0` |
| `madera_roble` | Trockenes Eichenbrennholz aus Sombraverde | `bosque` | `10,00` | `40,0` | `8,0` | `12,8` |
| `herramientas_hierro` | Schmiede- und Schnittwerkzeuge | `cantera` | `45,00` | `15,0` | `2,0` | `3,2` |
| `cebada_malta` | Gemälzte Gerste und Talhopfen | `costa` | `12,00` | `25,0` | `6,0` | `9,6` |

*Tabelle 1. Basiskatalog der Rohstoffe in [`CityResourceMarket.__init__()`](../../../core/resource_market.py#L40-L47), mit direkter Bindung an das Herkunftsbiom (`origin_biome`) und die strukturelle Tagesnachfrage.*

In jedem Zeitschritt $\Delta t$ Ticks (bei $96$ Ticks pro simuliertem Tag, $f_d = \Delta t / 96$) aktualisiert [`simulate_consumption_and_replenishment()`](../../../core/resource_market.py#L103-L155) Bestände und Preise gemäß vier exakten Kopplungen:

1. **Verbrauch und elastisches Karawanenangebot:** Sei $S_c(t)$ der aktuelle Bestand des Rohstoffs $c$, $D_c$ dessen Tagesverbrauch, $P_c^{(0)}$ sein Basispreis und $P_c(t)$ der geltende Marktpreis. Der Schrittverbrauch beträgt $C_c = D_c \cdot f_d$. Die Bruttonachlieferung $R_c^{(0)}$ reagiert darauf, ob der Bestand unter den Zielpuffer $B_c = 1{,}6 \cdot D_c$ fällt:

$$R_c^{(0)} = \begin{cases} D_c \cdot \left(1{,}05 + \min\!\left(1{,}20,\; \max\!\left(0,\; \left(\dfrac{P_c(t)}{\max(0{,}5, P_c^{(0)})} - 1\right)\cdot 0{,}65\right)\right)\right) \cdot f_d & \text{falls } S_c(t) < 1{,}6\,D_c \\[10pt] 0{,}82\,D_c \cdot f_d & \text{falls } S_c(t) \ge 1{,}6\,D_c \end{cases}$$

2. **Klimakopplung, Zölle und Notfallsubvention:** Sei $\mathcal{B}_{\text{cut}}$ die Menge der Biome mit unterbrochener Route, $\tau_{\text{tar}}$ der geltende Karawanenzoll und $\mathbb{I}_{\text{sub}} \in \{0, 1\}$ der Aktivierungsstatus des Dekrets `EMERGENCY_SUBSIDY` (anwendbar auf `harina` und `trigo`). Der Zollfaktor lautet $\phi_{\text{tar}} = \max(0{,}65,\; 1 - \max(0,\; \tau_{\text{tar}} - 0{,}05)\cdot 1{,}4)$. Die effektive Nachlieferung $R_c$ ergibt sich zu:

$$R_c = R_c^{(0)} \cdot \begin{cases} 0{,}15 & \text{falls } \text{origin}(c) \in \mathcal{B}_{\text{cut}} \\ \phi_{\text{tar}} & \text{sonst} \end{cases} \;+\; 0{,}45\,D_c\,f_d \cdot \mathbb{I}_{\text{sub}} \cdot \mathbb{I}_{c \in \{\text{harina}, \text{trigo}\}}$$

3. **Bestandsfortschreibung und Knappheitselastizität der Preise:** Nach der Aktualisierung $S_c(t+\Delta t) = \max(0,\; S_c(t) - C_c + R_c)$ berechnet [`MarketCommodity.update_price_from_scarcity()`](../../../core/resource_market.py#L27-L36) das Deckungsverhältnis bezogen auf `3` Verbrauchstage:

$$\rho_c = \frac{\max(0{,}01,\; S_c)}{\max(1{,}0,\; 3\,D_c)}, \qquad m(\rho_c) = \begin{cases} 1 + 2{,}5\,(1 - \rho_c) & \text{falls } \rho_c < 1 \\[6pt] \max\!\big(0{,}50,\; 1 - 0{,}15\,(\rho_c - 1)\big) & \text{falls } \rho_c \ge 1 \end{cases}$$

$$P_c^{\text{raw}} = \text{clip}\!\left(P_c^{(0)} \cdot m(\rho_c),\; P_c^{\min},\; P_c^{\max}\right), \qquad P_c = \begin{cases} \max(P_c^{\min},\; 0{,}80\,P_c^{\text{raw}}) & \text{falls } \mathbb{I}_{\text{sub}}=1 \land c \in \{\text{harina}, \text{trigo}\} \\ P_c^{\text{raw}} & \text{sonst} \end{cases}$$

Beschließt die Versammlung `SOLIDARITY_PRICE_CAP` mit dem Multiplikator $\kappa_{\text{cap}} = 2{,}0$, wird die Preisobergrenze $P_c^{\max}$ aller Grundrohstoffe dynamisch auf $\max(2\,P_c^{\min},\; \kappa_{\text{cap}}\,P_c^{(0)})$ neu festgesetzt ([`core/resource_market.py#L123-L124`](../../../core/resource_market.py#L123-L124)), wodurch Spekulationsspiralen verhindert werden, ohne das Preissignal vollständig einzufrieren. Umgekehrt werden von NPCs erschaffene Handwerksgüter (`comm.producer_npc is not None`) niemals durch externe Karawanen aufgefüllt (`replenished = 0.0`, Verbrauch skaliert mit `×0,45`): Ihr Angebot hängt ausschließlich von der autonomen physischen Produktion des Handwerkers ab (**Artikel 04**).

4. **Automatische narrative Rückkopplung:** Registriert [`step_market_with_climate_and_politics()`](../../../core/services/economy_politics_service.py#L298-L324) klimabedingte Lieferunterbrechungen (`last_supply_disruptions`), erzeugt die Engine automatisch einen dynamischen Attraktor `attr_escasez_climatica` im `NarrativeFieldManager` (Gewicht `1,8`, Halbwertszeit `48` Ticks), der die gesamte Bevölkerung für die Krise sensibilisiert und die kontextuelle Einberufung der Versammlung freischaltet.

**Diagramm 2** veranschaulicht den vollständigen geschlossenen Kausalkreislauf zwischen Klima, Topologie, Markt, Narrativfeld und Gesetzgebung:

```mermaid
flowchart TD
    CLIM["Biomklima<br/>Sturm in granja / bosque"] --> TOPO["SpatialTopologyNetwork<br/>30 Pässe · check_pass_transit()"]
    TOPO --> CUT{"Route nach Oakhaven<br/>blockiert?"}
    CUT -- "Nein" --> NORM["Normale elastische Nachlieferung<br/>multipliziert mit Zollfaktor"]
    CUT -- "Ja" --> DROP["Karawanen auf 15 % reduziert<br/>last_supply_disruptions aktiv"]
    DROP --> MKT["CityResourceMarket<br/>Bestand fällt · Knappheit hebt Preis bis 3,5×"]
    NORM --> MKT
    MKT --> ATTR["NarrativeFieldManager<br/>Spawn attr_escasez_climatica (Gewicht 1,8)"]
    ATTR --> PROP["GovernanceEngine<br/>propose_contextual_motion()"]
    PROP --> VOTE["Versammlung der 4 Fraktionen<br/>Rationales Votum + ToM + Sozial-Bias"]
    VOTE --> ENACT{"Antrag angenommen?<br/>(yes > no)"}
    ENACT -- "EMERGENCY_SUBSIDY" --> SUB["Gemeindekasse −20 MP/Einsatz<br/>+45 % Zusatzbestand · −20 % Mehl-/Weizenpreis"]
    ENACT -- "SOLIDARITY_PRICE_CAP" --> CAP["Deckel P_max = 2,0 × P_base<br/>Bremst Spekulation bei Holz/Weizen"]
    ENACT -- "Abgelehnt" --> FREE["Markt ohne Eingriff<br/>Risiko totalen Stockouts"]
    SUB --> LAW["BiTemporalStore + SQLite<br/>ley_vigente · query_policy_as_of()"]
    CAP --> LAW
    LAW --> MKT
```

*Diagramm 2. Geschlossener Kausalkreislauf (`flowchart TD`), der Regionalklima, Passtopologie, endogene Preisbildung, Emergenz narrativer Attraktoren, parlamentarische Beratung und fiskalische Wirkung auf den Markt koppelt.*

### 2.2 Kontrolliertes 7-Tage-Experiment (`672` Ticks): Drei Parallele Zweige

Um die Wirkung von Klima und gesetzgeberischer Antwort ohne Störvariablen quantitativ zu isolieren, führten wir drei identisch initialisierte Zweige über `7` Tage (`672` Ticks, Abtastung alle `12` Ticks) aus denselben Ausgangsbedingungen heraus durch (`harina = 15,00 MP`, `stock = 30,0 Stk.`, `madera_roble = 10,00 MP`, `Gemeindekasse = 120,0 MP`):

- **Zweig 1 — Normalklima (Kontrolle):** Alle Routen bleiben über alle `7` Tage hinweg frei.
- **Zweig 2 — Sturm ohne Eingriff:** Ein heftiger Sturm blockiert `granja` und `bosque` während der Tage 2 bis 5 (`T-96` bis `T-480`) ohne Eingreifen der Versammlung.
- **Zweig 3 — Sturm + Eingriff der Versammlung:** Identischer Sturm (`T-96` bis `T-480`), doch die Versammlung berät und verabschiedet `EMERGENCY_SUBSIDY` bei `T-288` (`5 YES / 0 NO`) sowie `SOLIDARITY_PRICE_CAP` (`2,0×`) bei `T-360` (`5 YES / 0 NO`) und verlängert die Subvention entsprechend ihrer Geltungsdauer.

**Abbildung 2** und **Tabelle 2** zeigen die vollständige empirische Entwicklung, die unmittelbar auf `CityResourceMarket` + `GovernanceEngine` aufgezeichnet wurde.

![Kopplung Klima → Pässe → Markt → Gesetzgebende Versammlung über 7 Tage (672 Ticks)](images/art05_fig02_economia_clima_mercado_subsidio_7dias.svg)

*Abbildung 2. Kontrollierte `7`-Tage-Simulation (`672` Ticks) in drei Zweigen: (A) Preis für Weißmehl (`MP`) bei klarem Wetter, Sturm ohne Eingriff und Sturm mit Subvention + Solidaritätsdeckel; (B) Zusammenbruch des physischen Mehlbestands auf `0,00 Stk.` gegenüber dem abgefederten Puffer von `12,15 Stk.`; (C) Begrenzung des Holzpreises am gesetzlichen Deckel `20,00 MP` (`2,0×`) gegenüber `23,67 MP` ohne Deckel, gekoppelt an den realen Abfluss aus der Gemeindekasse (`120,0 → 60,0 MP`).*

| Wirtschaftsindikator (`7` Tage · `672` Ticks) | Zweig 1: Normalklima | Zweig 2: Sturm ohne Gesetz | Zweig 3: Sturm + Versammlung | Nettoeffekt der Versammlung (Z3 vs. Z2) |
| :--- | :---: | :---: | :---: | :---: |
| **Preisspitze `harina` (`MP`)** | `30,96` | **`52,49`** (`3,50×`) | **`36,89`** (`2,46×`) | **`−15,60 MP` (`−29,7 %`)** |
| **Endpreis `harina` an Tag 7 (`MP`)** | `30,96` | `32,43` | **`21,74`** | **`−10,69 MP` (`−33,0 %`)** |
| **Minimalbestand `harina` (`Stk.`)** | `17,23` | **`0,00`** (Total-*Stockout*) | **`12,15`** | **`+12,15 Stk.`** (verhindert Hungersnot) |
| **Endbestand `harina` an Tag 7 (`Stk.`)** | `17,23` | `16,05` | **`20,26`** | **`+4,21 Stk.` (`+26,2 %`)** |
| **Preisspitze `trigo` (`MP`)** | `8,60` | **`23,32`** (`2,92×`) | **`12,47`** (`1,56×`) | **`−10,85 MP` (`−46,5 %`)** |
| **Preisspitze `madera_roble` (`MP`)** | `10,00` | **`23,67`** (`2,37×`) | **`20,00`** (`2,00×` Deckel) | **`−3,67 MP` (`−15,5 %`)** |
| **Endstand Gemeindekasse (`MP`, Basis `120,0`)** | `120,0` | `120,0` | **`60,0`** | **`−60,0 MP` reale Fiskalkosten** |

*Tabelle 2. Quantitativer Vergleich der drei Zweige des `7`-tägigen Klima-Markt-Experiments (`scratch/art05_empirical_data.json`). Man beachte den realistischen fiskalischen Zielkonflikt (*Trade-off*): Die Versammlung verhindert den Mehl-Engpass und kappt die Spitzeninflation um nahezu `30 %`, opfert dafür jedoch die Hälfte der Rücklage der Gemeindekasse (`60,0 MP`), was fiskalischen Druck für künftige Steueranträge erzeugt.*

---

## 3. Emergente Governance, 4 Fraktionen, Rationales Votum und Bitemporale Gesetzeshistorie (Phase 6B)

Inspiriert von Elinor Ostroms Prinzipien polyzentrischer Governance [1] sowie Anthony Downs’ ökonomischen Modellen rationaler Wahlentscheidung [8] verwandelt [`core/governance_engine.py`](../../../core/governance_engine.py) Politik in einen auditierbaren institutionellen Prozess ohne intransparenten Freitext und ohne vorprogrammierte Ergebnisse.

### 3.1 Realer Zensus der 4 Fraktionen über die `205` NPCs

Beim Weltstart ordnet [`GovernanceEngine.register_population_factions()`](../../../core/governance_engine.py#L124-L133) jeden der `205` Bewohner über [`assign_faction_for_npc(role, biome_id)`](../../../core/governance_engine.py#L51-L63) deterministisch einer der vier in [`FACTIONS_CATALOG`](../../../core/governance_engine.py#L19-L48) definierten Fraktionen zu:

| Fraktion (`faction_id`) | Institutioneller Name | Population (`N=205`) | Anteil (%) | Bevorzugte Steuerobergrenze | Programmatische Prioritäten |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `gremio_artesanos` | Handwerker- und Werkstattgilde des Tals | **`148`** | **`72,2 %`** | `10 %` | `precios_justos`, `impuestos_bajos`, `subsidio_escasez`, `obras_comunales` |
| `camara_mercantil` | Handels- und Zollkammer von Bahiagris | **`27`** | **`13,2 %`** | `16 %` | `libre_precio`, `tesoreria_solida`, `aranceles`, `contratos` |
| `guardia_comarcal` | Bezirkswache und Passpatrouille | **`18`** | **`8,8 %`** | `15 %` | `orden`, `tesoreria_solida`, `boicot_estafadores`, `obras_comunales` |
| `circulo_erudito` | Gelehrten- und Priesterkreis der Morgenröte | **`12`** | **`5,9 %`** | `12 %` | `solidaridad`, `subsidio_escasez`, `obras_comunales`, `cultura` |

*Tabelle 3. Reale Verteilung der vier Fraktionen auf den vollständigen Zensus von `205` Bewohnern Aethelgards ([`core/governance_engine.py#L19-L63`](../../../core/governance_engine.py#L19-L63)).*

### 3.2 Taxonomie der 6 Kontextanträge und Funktion des Elektoralen Nutzens

Über [`propose_contextual_motion()`](../../../core/governance_engine.py#L203-L298) kann jeder Agent Anträge einbringen, die unmittelbar aus dem lebendigen Weltzustand hervorgehen (oder durch automatische kontextuelle Auswahl bei Marktkrise, niedriger Gemeindekasse, im bitemporalen Kortex erfasstem Betrug oder freien bebaubaren Parzellen ausgelöst werden):

1. `LOWER_TAXES`: senkt die Handelssteuer um `−4 %` (Untergrenze `4 %`).
2. `RAISE_TAXES`: erhöht die Handelssteuer um `+4 %` (Obergrenze `18 %`) zur Sanierung der Gemeindekasse.
3. `EMERGENCY_SUBSIDY`: schüttet `20,0 MP` aus der Gemeindekasse aus (bei vorhandener Deckung), um die Mehl-/Weizensubvention für `192` Ticks (`2` Tage) zu aktivieren.
4. `SOLIDARITY_PRICE_CAP`: verhängt eine Preisobergrenze von `2,0×` auf Grundrohstoffe für `192` Ticks (`2` Tage).
5. `COMMUNAL_BUILD_GRANT`: weist `35,0 MP` aus der Gemeindekasse einer freien Bauparzelle zu (einschließlich äquivalenter Materialzufuhr im `WorldServer`).
6. `GUILD_BOYCOTT`: verhängt ein **offizielles Handelsembargo** gegen eine betrügerische Entität (`boycotted_entities`), das Transaktionen in ganz Aethelgard sperrt — selbst bei Händlern, die niemals direkt betrogen wurden.

Für jeden Stimmberechtigten $i$ und jeden vom Antragsteller $p$ eingebrachten Antrag $m$ berechnet [`evaluate_voter_decision()`](../../../core/governance_engine.py#L300-L420) einen **beschränkten skalaren elektoralen Nutzen** $V(i, m) \in [-1{,}0,\; +1{,}0]$ mit vollständiger Rückverfolgbarkeit in natürlicher Sprache (`rationale`):

$$V(i, m) = \text{clip}\!\Big( U_{\text{fac}}(i, m) + U_{\text{prop}}(i, p) + U_{\text{ToM}}(i, p) + U_{\text{rel}}(i, p) + \Delta_{\text{soc}}(i, p),\; -1{,}0,\; +1{,}0 \Big)$$

wobei:
- $U_{\text{fac}}(i, m)$ Fraktionsausrichtung, persönliche Silberliquidität (`silver_coins`), Zustand der Gemeindekasse (`treasury_silver`), Kernwerte (`core_values`) sowie die $i$ bekannten bitemporalen Betrugsfakten aggregiert ([`core/governance_engine.py#L317-L380`](../../../core/governance_engine.py#L317-L380)).
- $U_{\text{prop}}(i, p) = +0{,}60 \cdot \mathbb{I}_{i = p}$ den Eigenimpuls des Antragstellers für seine eigene Initiative abbildet.
- $U_{\text{ToM}}(i, p) = -0{,}45 \cdot s_{i \to p}^{\text{ToM}} \cdot \mathbb{I}_{s_{i \to p}^{\text{ToM}} \ge 0{,}35}$ Anträge von Agenten unter epistemischem Verdacht bestraft.
- $U_{\text{rel}}(i, p) = +0{,}25 \cdot \text{sentiment}(i \to p)$ die Beziehungsvalenz aus `VanguardCognitiveCortex` einfließen lässt.
- $\Delta_{\text{soc}}(i, p) \in [-0{,}55,\; +0{,}45]$ den **sozialen und familiären Bias aus Phase 7** einbringt, berechnet von [`SocialBondsEngine.get_political_social_bias()`](../../../core/social_bonds_engine.py#L303-L333) (analysiert in Abschnitt 6.2).

Das individuelle Votum folgt einer Dreibandregel mit symmetrischer Indifferenzschwelle $\theta = 0{,}15$:

$$\text{Stimme}(i, m) = \begin{cases} \texttt{YES} & \text{falls } V(i, m) \ge +0{,}15 \\ \texttt{NO} & \text{falls } V(i, m) \le -0{,}15 \\ \texttt{ABSTAIN} & \text{falls } |V(i, m)| < 0{,}15 \end{cases}$$

Ein Antrag wird in [`conduct_assembly_vote()`](../../../core/governance_engine.py#L422-L496) ausschließlich bei **strikter Mehrheit** ($\text{YES} > \text{NO}$) verabschiedet: **Ein Patt scheitert.** Bei Annahme vollzieht [`_enact_motion()`](../../../core/governance_engine.py#L498-L571) die reale steuerliche bzw. wirtschaftliche Änderung, trägt einen Datensatz in `policy_history` ein, der zeitpunktspezifisch per [`query_policy_as_of(key, tick)`](../../../core/governance_engine.py#L189-L201) abfragbar ist, speist einen bitemporalen Fakt `ley_vigente` in den Kortex aller hydrierten Agenten ein und emittiert einen dynamischen Attraktor `attr_ley_*` in das Narrativfeld.

### 3.3 Empirisches Paritätisches Parlament (`6` Anträge × `8` Stimmberechtigte)

Um den ideologischen Konflikt zwischen den vier Fraktionen sichtbar zu machen, ohne dass die demografische Mehrheit der Handwerker das deliberative Gleichgewicht überdeckt, evaluierten wir die `6` Anträge in einem paritätischen Parlament aus `8` Bürgern (`2` Vertreter je Fraktion: `Valia` und `Bruno` für die Handwerker; `Julian` und `Samira` für die Handelskammer; `Belisario` und `Roderick` für die Bezirkswache; `Elena` und `Marta` für den Gelehrtenkreis). **Abbildung 3** zeigt den vollständigen Zensus der `205` NPCs zusammen mit der Heatmap aller `48` Einzelstimmen und ihrer exakten Nutzenwerte.

![Politischer Zensus von 4 Fraktionen (205 NPCs) und Abstimmungsmatrix des Parlaments (6 Anträge × 8 Stimmberechtigte)](images/art05_fig03_facciones_205_y_matriz_votacion_asamblea.svg)

*Abbildung 3. (Links) Reale Verteilung der `205` Bewohner Aethelgards auf die vier institutionellen Fraktionen und ihre programmatischen Prioritäten. (Rechts) Vollständige Matrix aus `6` Anträgen × `8` Parlamentariern mit exaktem Nutzen $V(i, m)$, Votum (`YES`/`NO`/`ABST`), Auswirkung auf die Gemeindekasse und Endergebnis.*

Aus dieser Matrix von `48` Stimmen treten drei zentrale Befunde hervor:

1. **Reale Gesetzgebungsblockade bei fiskalischem Patt (`LOWER_TAXES`):** Bei moderater Gemeindekasse (`70,0 MP < 90,0 MP`) stimmt die Koalition aus Handwerkern und Gelehrten mit `YES` (`Valia +1,00`, `Bruno +0,70`, `Elena +0,35`, `Marta +0,35`), doch Handelskammer und Bezirkswache blockieren geschlossen (alle vier mit `−0,45`) aus Sorge vor einer Unterfinanzierung der Region. Das Ergebnis **`4 YES / 4 NO` weist die Steuersenkung zurück** und belegt genuine politische Spannung.
2. **Pragmatische Koalitionsbildung in der Krise (`RAISE_TAXES`, `EMERGENCY_SUBSIDY`, `SOLIDARITY_PRICE_CAP`):** Fällt die Gemeindekasse auf `55,0 MP`, schließt sich der Gelehrtenkreis Handelskammer und Wache an (`+0,30`) und verabschiedet die Steuererhöhung (`6Y/2N`) gegen den Widerstand der Handwerker (`−0,15`). Bei `SOLIDARITY_PRICE_CAP` verteidigt die Handelskammer im Alleingang die freie Preisbildung (`Julian −0,45`, `Samira −0,45`), unterliegt jedoch `6Y/2N`. Bei `EMERGENCY_SUBSIDY` enthält sich `Julian` (`0,00`), während die übrigen `7` mit `YES` stimmen und exakt `20,0 MP` ausschütten (`110,0 → 90,0 MP`).
3. **Evidenz- und prinzipienbasiertes Embargo (`GUILD_BOYCOTT` gegen `Malcor`):** Lediglich `Valia` (Opfer mit bitemporalem Betrugsfakt, `+0,70`) und `Belisario` (Antragsteller der Wache, `+1,00`) sowie `Bruno` und `Samira` (aufgrund von Werten wie Ehrlichkeit/fairem Handel, `+0,35`) überschreiten die Schwelle, wodurch der Boykott mit **`4 YES / 0 NO / 4 ABSTAIN`** verabschiedet wird — und `Malcor` unmittelbar gegenüber einem niemals betrogenen Dritten (`Kaelen`, verifiziert in Benchmark `#16`) sperrt.

---

## 4. Bilaterale Ökonomische Agency, 5-Stufen-Handelsreputation, Gildendiffusion und Kreditwesen (Phase 6A)

Während `CityResourceMarket` und `GovernanceEngine` die regionale Makroökonomie steuern, ruhen Transaktionen zwischen Individuen auf vier gekoppelten Modulen: [`core/agency_tools.py`](../../../core/agency_tools.py), [`core/social_institutions.py`](../../../core/social_institutions.py), [`core/reputation_commerce.py`](../../../core/reputation_commerce.py) und [`memory/social_diffusion.py`](../../../memory/social_diffusion.py).

### 4.1 `SocialReputationEngine`: Handelspolitik in $<0{,}05\text{ ms}$ und Herkunftsregel `0,40`

Vor dem Abschluss jedes Handelsgeschäfts (sowohl Spieler↔NPC als auch NPC↔NPC) fusioniert [`SocialReputationEngine.evaluate_commercial_policy()`](../../../core/reputation_commerce.py#L58-L169) in weniger als `0,05 ms` und mit **`0` LLM-Tokens** drei Ebenen aus dem Kortex des Verkäufers über das Gegenüber $j$:

1. **Beziehungsgraph (`cortex.relations`):** gewichtet positive Relationen (`GRATEFUL_TO +0,65`, `FAMILY_OF +0,55`, `INDEBTED_TO +0,45`, `ALLIED_WITH +0,40`, `TRUSTS +0,35`, `APPRENTICE_OF +0,35`) und negative Relationen (`SCAMMED_BY −0,80`, `DECEIVED_BY −0,75`, `HOSTILE_TO −0,70`, `SUSPECTS −0,50`), multipliziert mit $\max(0{,}35, |w_r|)$.
2. **Aktuelle bitemporale Fakten (`bi_temporal.query_current_facts()`):** erkennt `alerta_estafa` (`−0,45`) sowie positive `estatus_confianza`/`reputacion_comercial` (`+0,42`), gedämpft durch einen **epistemischen Herkunftsfaktor** $\alpha_{\text{src}}$:

$$\alpha_{\text{src}} = \begin{cases} 1{,}00 & \text{falls direkte Beobachtung } (\texttt{direct\_observation}) \\ 0{,}40 & \text{falls soziale Weitergabe oder Gerücht } (\texttt{social\_transmission}) \end{cases}$$

3. **Theory of Mind (`sheet.tom`):** Überschreitet der Verdachtspegel $s_{\text{ToM}} > 0{,}15$ oder liegen dokumentierte Täuschungen $n_{\text{dec}} > 0$ vor, wird $\Delta_{\text{ToM}} = -\big(0{,}45\cdot\max(0, s_{\text{ToM}} - 0{,}10) + \min(0{,}25,\; 0{,}12\,n_{\text{dec}})\big)$ abgezogen.

Der beschränkte Wert $T(i, j) \in [-1{,}0,\; +1{,}0]$ bestimmt deterministisch die Handelsstufe (`CommercialPolicy`):

| Handelsstufe (`tier`) | Schwellenwert $T(i, j)$ | Preismultiplikator | Handel erlaubt? | Münzprüfung? | Gemessene empirische Evidenz in Aethelgard |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `TRUSTED_BENEFACTOR` | $T \ge +0{,}40$ | **`0,80×`** (`−20 %`) | Ja | Nein | `Valia → Wohltäter`: $T = +1{,}000$ (`GRATEFUL_TO +0,60` + `2× Dankbarkeit +0,42`) |
| `FRIENDLY` | $+0{,}15 \le T < +0{,}40$ | **`0,90×`** (`−10 %`) | Ja | Nein | `Valia → Freund`: $T = +0{,}158$ (`TRUSTS +0,16`) |
| `NEUTRAL` | $-0{,}20 < T < +0{,}15$ | **`1,00×`** (Standard) | Ja | Nein | `Valia → Unbekannter`: $T = 0{,}000$ (keine Vorgeschichte) |
| `SUSPICIOUS` | $-0{,}55 < T \le -0{,}20$ | **`1,30×`** (`+30 %`) | Ja (Vorsicht) | **Ja** | `Bruno/Tressa/Kaelen → Betrüger` (Gerücht 1–3 Sprünge): **$T = -0{,}467$**, `ToM = 0,350` |
| `BLACKLISTED_FRAUDSTER` | $T \le -0{,}55$ | **`0,00×`** (Totalveto) | **Nein (0 tok)** | **Ja** | `Valia → Betrüger` (direktes Opfer): **$T = -1{,}000$**, `ToM = 0,750` |

*Tabelle 4. Wahrheitstabelle und empirische Messwerte der fünf Stufen von [`SocialReputationEngine`](../../../core/reputation_commerce.py#L42-L169).*

Man beachte die **zentrale epistemische Eigenschaft**, die direkte Erfahrung vom Gildengerücht trennt: Bezahlt ein Betrüger bei `Valia` mit Falschgeld, stuft sie ihn unverzüglich als `BLACKLISTED_FRAUDSTER` ein ($T = -1{,}000$, `allow_trade = False`, Blockade bei `0` LLM-Tokens). Teilt sie daraufhin in der Taverne denselben Raum mit `Bruno`, verbreitet [`SocialKnowledgeDiffusionEngine.diffuse_knowledge_in_location()`](../../../memory/social_diffusion.py#L36-L273) die Warnung mit `source_type="social_transmission"`. Dank des Faktors $\alpha_{\text{src}} = 0{,}40$ verhängt `Bruno` — und nach dem 2. Sprung `Tressa` sowie nach dem 3. Sprung `Kaelen` — kein absolutes Veto ohne direkte Beweise, sondern konvergiert exakt auf **`SUSPICIOUS`** ($T = -0{,}467 = -0{,}17_{\text{Graph}} - 0{,}18_{\text{Gerücht}} - 0{,}11_{\text{ToM}}$), verlangt eine physische Münzprüfung und erhebt einen Abschreckungsaufschlag von **`+30 %`** (`1,30×`). Erst wenn die Versammlung einen offiziellen `GUILD_BOYCOTT` ratifiziert (Abschnitt 3.3), eskaliert das Veto zu einem absoluten regionalen Handelsverbot.

### 4.2 Bilaterale Werkzeuge (`NPCAgencyToolbox`), `MoralLedger` und Darlehen `0 %` vs. `+10 %`

[`NPCAgencyToolbox`](../../../core/agency_tools.py#L41-L440) stellt einen typisierten Katalog (`TOOL_SCHEMAS`, [`core/agency_tools.py#L32-L39`](../../../core/agency_tools.py#L32-L39)) aus `5` auditierbaren ökonomischen Aktionen bereit, die jeder hydrierte NPC mit realen Effekten auf Silber, Inventare, Steuern, Beziehungen und das moralische Gedächtnis ausführen kann:

1. **Bilateraler Handel (`trade_with_npc`, [`L51-L125`](../../../core/agency_tools.py#L51-L125)):** prüft das Fehlen eines Embargos (`is_boycotted()`) sowie die Verkäuferpolitik `allow_trade`, wendet den Reputationsmultiplikator auf den Marktpreis an, zieht das Silber vom Käufer ab, führt die geltende Steuer über `GovernanceEngine.collect_tax()` ab und legt wechselseitige `TRADES_WITH`-Kanten in beiden Kortizes an.
2. **Formelle bilaterale Verträge (`propose_contract` / `settle_due_contracts`, [`L126-L222`](../../../core/agency_tools.py#L126-L222)):** registriert einen `SocialContract` ([`core/social_institutions.py#L11-L25`](../../../core/social_institutions.py#L11-L25)) mit Fälligkeitsdatum. Bei erfolgreicher Abwicklung (`Valia ↔ Bruno`, `12,0 MP`, erhobene Steuer `0,96 MP` bei `8 %`) wird ein Gefallen im [`MoralLedger`](../../../core/social_institutions.py#L35-L81) verbucht (`+0,35`); bei Vertragsbruch (`Tressa ↔ Bruno`) wird eine Kränkung (`−0,40`) eingetragen und der `ToM`-Verdacht erhöht (`+0,22`).
3. **Verwandtschaftsdifferenziertes Kreditsystem (`request_loan` / `settle_due_loans`, [`L224-L325`](../../../core/agency_tools.py#L224-L325)):** Beantragt ein Kreditnehmer ein Darlehen $L$, konsultiert die Engine den Graphen von `KinshipEngine`, um zwischen **familiärem Solidarkredit** und **regulärem Handelskredit** zu unterscheiden:

$$\text{Rückzahlung}(b, l, L) = \begin{cases} L \cdot 1{,}00 \;\;(\mathbf{0\,\%\text{ Zinsen}}) & \text{falls } b \text{ und } l \text{ direkte oder angeheiratete Verwandte sind} \\ L \cdot 1{,}10 \;\;(\mathbf{+10\,\%\text{ Zinsen}}) & \text{falls Handelskredit zwischen Nicht-Verwandten} \end{cases}$$

In unserem gepaarten empirischen Test über `20,0 MP` bei `20` Ticks Laufzeit:
- **Familiendarlehen (`Bruno → Hal`, Vater→Sohn):** forderte exakt **`20,0 MP`** (`0 %`), wurde pünktlich getilgt und hob `Brunos` `MoralLedger`-Saldo gegenüber `Hal` auf **`+0,35`** an.
- **Handelskredit (`Valia → Tressa`, nicht verwandt):** forderte **`22,0 MP`** (`+10 %`), geriet wegen Zahlungsunfähigkeit in Verzug, ließ `Valias` `MoralLedger` gegenüber `Tressa` auf **`−0,55`** abstürzen und trieb ihren `ToM`-Verdacht auf **`0,40`**.
4. **Autonomes Sponsoring kommunaler Bauwerke (`contribute_to_communal_build`, [`L327-L378`](../../../core/agency_tools.py#L327-L378)):** ermöglicht zahlungsfähigen NPCs, Silber in eine der `100` bebaubaren Parzellen der Region zu investieren (`+12` Holz und `+10` Stein je Beitrag bzw. Bauabschluss), was bitemporale Mäzenatentumsfakten und kollektive Dankbarkeit erzeugt.

**Abbildung 4** visualisiert gemeinsam die fünf Reputationsstufen, die `3`-Sprung-Gildendiffusionskette sowie den gemessenen Kontrast zwischen Familienkrediten, Handelskrediten und Verträgen.

![5-Stufen-Handelsreputation, Gildendiffusion über 3 Sprünge und Kredit-/Vertragssystem](images/art05_fig04_reputacion_5niveles_difusion_y_credito.svg)

*Abbildung 4. (Links) Stufen der `SocialReputationEngine`, Preismultiplikatoren (`0,80×` bis `0,00×`) und invariante Konvergenz der Gildendiffusion über `3` Sprünge (`Valia → Bruno → Tressa → Kaelen`: $T = -0{,}467$, `ToM = 0,350`, `1,30×`). (Rechts) Empirischer Vergleich zwischen getilgtem `0 %`-Familiendarlehen (`+0,35` im `MoralLedger`), notleidendem `+10 %`-Handelskredit (`−0,55` und `ToM = 0,40`) sowie Abwicklung bilateraler Verträge.*

---

## 5. Genealogischer 3-Generationen-Graph, Anti-Konsanguinitäts-Firewall und Lebendige Demografie (Phase 7A)

Im Gegensatz zu Systemen, die Familiennamen bloß als beschreibende Zeichenkette speichern, errichtet [`core/kinship_engine.py`](../../../core/kinship_engine.py) (`961` Zeilen) einen **gerichteten, inferentiellen genealogischen Graphen über drei Generationen**, der automatisch `12` Verwandtschaftskategorien ableitet, blutsverwandte Verbindungen unterbindet, bitemporale Ehen und Scheidungen vollzieht, neue NPCs mit eigener Identität hervorbringt sowie Alterung, optionale Sterblichkeit und Erbschaften verarbeitet.

### 5.1 3G-Genealogische Inferenz und Anfangszensus (`T = 0`)

Ausgehend von den primären `PARENT_OF`-Kanten (`parents_of[child]`, `children_of[parent]`) sowie den aktiven (`spouses`) und historischen (`ex_spouses`) Eheverknüpfungen inferiert [`KinshipEngine.get_relationship(a, b)`](../../../core/kinship_engine.py#L315-L358) dynamisch Verwandtschaftsgrade 1., 2. und 3. Ordnung, ohne dichte Matrizen materialisieren zu müssen:

- **1. Grad:** `parent` / `child` (biologisch), `spouse` / `ex_spouse` (ehelich).
- **2. Grad:** `sibling` (mindestens ein gemeinsamer Elternteil), `grandparent` / `grandchild` (Komposition zweier `PARENT_OF`-Kanten).
- **3. Grad:** `uncle_aunt` / `nephew_niece` (Geschwisterteil eines Elternteils oder Kind eines Geschwisters), `cousin` (Kind von Onkel/Tante), `in_law` (Eltern oder Geschwister des aktuellen Ehepartners bzw. Ehepartner eines Geschwisters).

Die reale Auswertung des Anfangszensus von `205` NPCs bei `T = 0` ([`KinshipEngine.initialize_from_catalog()`](../../../core/kinship_engine.py#L135-L240)) liefert die in **Tabelle 5** zusammengefasste demografische Grundstruktur:

| Kennzahl des genealogischen Zensus (`T = 0`) | Gemessener empirischer Wert | Strukturelles Detail |
| :--- | :---: | :--- |
| **Gesamte Basispopulation** | **`205` NPCs** | `203` in der Phase `adulto`, `2` in der Phase `anciano` (`>65` Jahre) |
| **Altersspanne und Durchschnittsalter** | **`18–68` Jahre** (Mittel **`38,0`**) | Kohärente Generationenstaffelung zwischen Eltern, Kindern und Enkeln |
| **Familiengruppen / -einheiten** | **`92` Gruppen** (`14` Blutsverwandtschafts-Clans) | Umfasst Kernhaushalte, Gildenhaushalte und 3-Generationen-Clans |
| **Aktive Ausgangsehen** | **`11` Paare** | `22` verknüpfte Ehepartner mit `MarriageRecord`-Historie |
| **Primäre `PARENT_OF`-Kanten** | **`47` Verknüpfungen** | Fundament des auf- und absteigenden Stammbaums |
| **Geschwisterpaare (`sibling`)** | **`20` Paare** | Dynamisch über gemeinsame Eltern inferiert |
| **Großeltern–Enkel-Paare (`grandparent`)** | **`5` Paare** | Inferenz 2. Generation (z. B. `Familie Thorne`) |
| **Onkel/Tante–Neffe/Nichte-Paare (`uncle_aunt`)** | **`5` Paare** | Kollaterale Inferenz 3. Grades |

*Tabelle 5. Vollständige Bestandsaufnahme des initialen genealogischen Graphen bei `T = 0` (`scratch/art05_empirical_data.json`).*

### 5.2 Anti-Konsanguinitäts-Firewall (`CLOSE_BLOOD_CODES`) und Stammbaum der Familie Thorne

Zur Sicherung der ethischen und biologischen Integrität jeder emergenten romantischen oder ehelichen Verbindung definiert [`CLOSE_BLOOD_CODES`](../../../core/kinship_engine.py#L35-L38) eine abgeschlossene Menge von **`8` gesperrten Blutsverwandtschaftscodes**:

$$\mathcal{C}_{\text{block}} = \{\texttt{self},\; \texttt{parent},\; \texttt{child},\; \texttt{sibling},\; \texttt{grandparent},\; \texttt{grandchild},\; \texttt{uncle\_aunt},\; \texttt{nephew\_niece}\}$$

Diese Firewall greift gleichzeitig auf **drei Architekturebenen**:
1. In [`SocialBondsEngine.record_social_interaction()`](../../../core/social_bonds_engine.py#L135-L136) erzwingt jede Interaktion zwischen zwei NPCs mit `are_closely_related(a, b) == True` deterministisch `bd.romantic = 0.0` und verhindert den Übergang in die Stadien `courting` oder `partner`.
2. In [`KinshipEngine.marry()`](../../../core/kinship_engine.py#L433-L496) prüft jeder Heiratsantrag zunächst die eheliche Einzigkeit und anschließend `are_closely_related(a, b)`, wobei jeder Versuch innerhalb von $\mathcal{C}_{\text{block}}$ mit expliziter Diagnose zurückgewiesen wird.
3. In [`KinshipEngine.conceive_child()`](../../../core/kinship_engine.py#L549-L590) wird eine Empfängnis ausschließlich nicht blutsverwandten Paaren gestattet (unter Wahrung der Populationskapazitätsgrenze `max_population = 260`).

**Abbildung 5** rekonstruiert den realen Drei-Generationen-Stammbaum der **Familie Thorne** — einschließlich der zulässigen exogamen Ehe zwischen `Nalia` und `Gervasio`, der dynamischen Geburt ihrer Tochter `Brisa` (die augenblicklich als **Enkelin** von `Ronald`/`Remedios`, **Nichte** von `Jarek`/`Braulio` und **Cousine** von `Aurelia`/`Cosme` inferiert wird) sowie der Ergebnisse der `5` Prüfungen der Anti-Konsanguinitäts-Firewall.

![3-Generationen-Stammbaum (Familie Thorne), Dynamische Geburt von Brisa und Anti-Konsanguinitäts-Matrix](images/art05_fig05_genealogia_3generaciones_y_consanguinidad.svg)

*Abbildung 5. (Links) Verifizierter genealogischer Graph der Familie Thorne über drei Generationen (`G1` Großeltern `Ronald`+`Remedios` $\rightarrow$ `G2` Kinder `Jarek`, `Nalia`, `Braulio` $\rightarrow$ `G3` Enkel `Aurelia`, `Cosme` sowie die nach der Heirat `Nalia`+`Gervasio` dynamisch geborene Tochter `Brisa` mit automatischer Inferenz von Cousine/Nichte/Enkelin). (Rechts) Urteil der `CLOSE_BLOOD_CODES`-Firewall über `5` Kontrollpaare.*

### 5.3 Duale Lebendige Demografie (`lab` vs. `realistic`), Lebensphasen und Silbererbschaft

[`DemographyConfig`](../../../core/kinship_engine.py#L41-L56) bietet je nach experimenteller Zielsetzung zwei wählbare Zeitskalen:

| Demografie-Parameter | Modus `lab` (Beschleunigte wissenschaftliche Beobachtung) | Modus `realistic` (Historische Kampagne) |
| :--- | :---: | :---: |
| **Schwangerschaftsdauer (`gestation_ticks`)** | `30` Tage (`2.880` Ticks) | `270` Tage (`25.920` Ticks) |
| **Dauer je Lebensphase (`stage_ticks`)** | `91` Tage / `1` Saison (`8.736` Ticks) | `6` Jahre (`210.240` Ticks) |
| **Übergang `infante → niño → aprendiz → adulto`** | Tage `0 → 91 → 182 → 273` (`3` Jahreszeiten) | Jahre `0 → 7 → 14 → 18` |
| **Sichere Populationsgrenze (`max_population`)** | `260` Bewohner | `260` Bewohner |
| **Natürliche Sterblichkeit (`mortality_enabled`)** | Optional (`False` standardmäßig; aktivierbar `>80` Jahre) | Optional (`False` standardmäßig; aktivierbar `>80` Jahre) |

*Tabelle 6. Duale Parametrisierung von [`DemographyConfig`](../../../core/kinship_engine.py#L41-L56) in `KinshipEngine`.*

Schließt `deliver_due_births()` ([`core/kinship_engine.py#L603-L734`](../../../core/kinship_engine.py#L603-L734)) eine Schwangerschaft ab, instanziiert die Engine einen **vollständigen neuen NPC-Datensatz** mit eindeutigem, unvergebenem Vornamen (`BABY_NAMES_FEMALE` / `BABY_NAMES_MALE`), Familiennamen, familiärem Wohnsitz, vom elterlichen Betrieb vererbtem Berufspotenzial (`inherited_role_potential`), bidirektionalen `PARENT_OF`-Kanten, sofortiger Synchronisation mit den Kortizes von Eltern und Großeltern sowie einem Gemeinschaftsritual (`attr_nacimiento_*`). Im Fortschreiten von [`tick_demography()`](../../../core/kinship_engine.py#L736-L795) durchlaufen Neugeborene die vier Lebensphasen (`infante` [Säugling] $\rightarrow$ `niño` [Kind] $\rightarrow$ `aprendiz` [Lehrling in der Familienwerkstatt] $\rightarrow$ `adulto` [volljähriger Berufstätiger]).

Ist die optionale natürliche Sterblichkeit aktiviert (`mortality_enabled = True`), unterliegt beim jährlichen Wechsel von `chronos.year` jeder Bewohner mit $\text{Alter} \ge 80$ einer jährlich steigenden Wahrscheinlichkeit eines natürlichen Todes ([`core/kinship_engine.py#L788-L794`](../../../core/kinship_engine.py#L788-L794)):

$$p_{\text{death}}(\text{Alter}) = \min\!\Big(0{,}65,\;\; 0{,}12 + 0{,}06 \cdot (\text{Alter} - 80)\Big), \qquad \forall\,\text{Alter} \ge 80$$

Bei einem Todesfall entfernt [`_process_natural_passing()`](../../../core/kinship_engine.py#L797-L863) den NPC aus dem aktiven Zensus und seinem Aufenthaltsort, markiert den überlebenden Ehepartner als `viudo` (verwitwet), speichert Trauererinnerungen in der Familie, erzeugt einen Begräbnisattraktor und **verteilt den Silberbestand (`estate_silver`) zu gleichen Teilen** unter den direkten Erben (Ehepartner + Kinder) — wie bei `Ronalds` Nachlass (`120,0 MP`, aufgeteilt unter `Remedios` und ihren Kindern in Benchmark `#18`) sowie in der in **Abbildung 6** dargestellten `3`-Jahres-Demografiesimulation (`1.095` Tage) verifiziert.

![Lebendige Demografie über 3 Jahre (Lab-Modus): Geburten, Lebensphasen-Übergänge und Sterblichkeit mit Erbschaft](images/art05_fig06_demografia_viva_3anios_etapas_herencia.svg)

*Abbildung 6. Demografische Längsschnittsimulation über `3` Jahre (`1.095` Tage im `lab`-Modus, `mortality_enabled = True`): (Links) Entwicklung der Gesamtpopulation (`205 → 210 → 209`) mit `5` dynamischen Geburten (`Brisa`, `Celia`, `Aarón`, `Brais`, `Ciro`), `15` Lebensphasen-Übergängen (`infante → niño → aprendiz → adulto`) und `1` natürlichen Alterssterbefall (`Yvaine`, `81` Jahre bei `T-70560`, Nachlass `96,0 MP`). (Rechts) Zeitliche Aufschlüsselung der Sterblichkeitsrisikokurve $p_{\text{death}}(\text{Alter})$ und der verifizierten Erbschaftsverteilung (`Ronald: 120,0 MP`).*

---

## 6. Netzwerk 5D-Sozialer Bindungen, Elektoraler Nepotismus und *Voyager*-Mentoring (Phase 7A)

Verwandtschaft definiert die strukturellen Bande von Blut und Eheallianz, doch das alltägliche affektive Gewebe — Freundschaften, Werbungen, Handelsrivalitäten, tödliche Feindschaften und handwerkliche Meister–Lehrling-Übertragungen — lebt in [`core/social_bonds_engine.py`](../../../core/social_bonds_engine.py) (`364` Zeilen). Im Einklang mit Granovetters Theorie schwacher Bindungen [21], Dunbars sozial-kognitiver Grenze [22] und der relationalen Nähe aus *Humanoid Agents* [17] repräsentiert die Engine jede dyadische Beziehung als **kontinuierlichen fünfdimensionalen Vektor (`SocialBond`)**, der im RAM gedeckelt ist, um die kombinatorische $O(N^2)$-Explosion von `20.910` möglichen Paaren über `205` Agenten zu vermeiden.

### 6.1 5D-Vektor, 8-Stadien-Automat und Beschneidung Oberflächlicher Bindungen (`max_bonds = 2.500`)

Jede ungerichtete, durch `pair_key(a, b)` ([`L53-L55`](../../../core/social_bonds_engine.py#L53-L55)) identifizierte Kante führt fünf kontinuierliche Dimensionen:

$$\mathbf{b}_{a,b} = \Big(\text{affinity} \in [-1, 1],\; \text{trust} \in [0, 1],\; \text{romantic} \in [0, 1],\; \text{respect} \in [0, 1],\; \text{familiarity} \in [0, 1]\Big)$$

Nach jeder von [`record_social_interaction()`](../../../core/social_bonds_engine.py#L119-L146) erfassten sozialen Interaktion steigt die Vertrautheit (`familiarity`) um `+0,06` (Obergrenze `1,00`), wird die romantische Komponente bei `are_closely_related(a, b) == True` zwangsweise auf `0,0` gesetzt, und [`_compute_stage()`](../../../core/social_bonds_engine.py#L99-L117) klassifiziert die Bindung deterministisch in eines von **`8` diskreten Stadien** nach strikter Rangfolge:

1. **Aktiver Ehepartner (`is_spouse`):** `partner`, falls $\text{affinity} > -0{,}25$; andernfalls Herabstufung auf `rival`.
2. **Schwere Feindseligkeit:** `enemy`, falls $\text{affinity} \le -0{,}60$; `rival`, falls $-0{,}60 < \text{affinity} \le -0{,}25$.
3. **Romantische Achse (nur falls `not close_blood`):** `partner`, falls $\text{romantic} \ge 0{,}72 \land \text{affinity} \ge 0{,}50$; `courting`, falls $\text{romantic} \ge 0{,}42 \land \text{affinity} \ge 0{,}30$.
4. **Freundschafts- und Bekanntschaftsachse:** `close_friend`, falls $\text{affinity} \ge 0{,}68 \land \text{trust} \ge 0{,}60$; `friend`, falls $\text{affinity} \ge 0{,}32$; `acquaintance`, falls $\text{familiarity} \ge 0{,}15$; und `stranger` in allen übrigen Fällen.

Überschreitet die Gesamtzahl der Bindungen `2.500` (~`24` aktive Bindungen im Mittel pro Bewohner, sodass die Topologie starker Bindungen und nützlicher schwacher Brücken deutlich unterhalb der Dunbar-Schwelle [22] verbleibt), bereinigt [`prune_stale_stranger_bonds()`](../../../core/social_bonds_engine.py#L148-L165) ausschließlich `stranger`/`acquaintance`-Paare mit $|\text{affinity}| < 0{,}20$, $\text{romantic} = 0{,}0$, $\le 2$ Interaktionen und einer Inaktivität von $\ge 288$ Ticks (`3` Tagen) und stutzt die Tabelle auf `85 %` des Limits (`2.125`), ohne jemals Freundschaften, Werbungen, Familienbande oder Rivalitäten zu löschen.

**Diagramm 3** formalisiert den vollständigen Zustandsautomaten einer 5D-Bindung:

```mermaid
stateDiagram-v2
    [*] --> stranger : "Erstes Treffen (familiarity < 0,15)"
    stranger --> acquaintance : "familiarity >= 0,15"
    stranger --> [*] : "O(N^2)-Pruning bei Inaktivitaet >= 288t und |af| < 0,20"
    acquaintance --> [*] : "O(N^2)-Pruning bei Inaktivitaet >= 288t und <= 2 Inter."
    acquaintance --> friend : "affinity >= 0,32"
    friend --> close_friend : "affinity >= 0,68 und trust >= 0,60"
    friend --> courting : "not close_blood · rom >= 0,42 und af >= 0,30"
    close_friend --> courting : "not close_blood · rom >= 0,42 und af >= 0,30"
    courting --> partner : "rom >= 0,72 und af >= 0,50 (oder Hochzeit)"
    acquaintance --> rival : "affinity <= -0,25"
    friend --> rival : "affinity <= -0,25"
    partner --> rival : "Ehekrise (affinity <= -0,25)"
    rival --> enemy : "affinity <= -0,60 (Verrat / Enthuellung)"
    partner --> enemy : "enthuellte Untreue + Scheidung (af = -0,75)"
```

*Diagramm 3. Endlicher Zustandsautomat (`stateDiagram-v2`) der `8` Stadien von `SocialBond` in [`core/social_bonds_engine.py#L99-L165`](../../../core/social_bonds_engine.py#L99-L165), einschließlich des Anti-Konsanguinitäts-Schutzes und des Prunings veralteter oberflächlicher Bindungen.*

In unserer empirischen Ausführung über die gesamte Population von `205` NPCs während **`10` simulierter Tage (`960` Ticks)** entwickelte sich das Affektnetz von **`78` initialen Saatbindungen** (`11` `partner`, `47` `close_friend`, `20` `friend` aus den Familien bei `T = 0`) auf **`603` aktive Bindungen** (`×7,73` organisches Wachstum): `310` `stranger`, `154` `acquaintance` (schwache Brücken nach Granovetter [21]), `41` `friend`, `70` `close_friend`, `4` emergente Paare im Stadium `courting` (beispielsweise `Nemesio de Recolectores ↔ Saturnina` mit `affinity = 0,60, trust = 0,75, romantic = 0,56`) sowie `24` `partner`.

### 6.2 Elektoraler Nepotismus und Politische Rivalität (`get_political_social_bias`)

Politik in realen Gesellschaften ist niemals rein ideologisch: Familienbande, enge Freundschaften, traumatische Scheidungen und Rivalitäten verzerren das Abstimmungsverhalten selbst bei identischen Anträgen. [`SocialBondsEngine.get_political_social_bias()`](../../../core/social_bonds_engine.py#L303-L333) speist einen additiven, auditierbaren Bias $\Delta_{\text{soc}}(v, p) \in [-0{,}55,\; +0{,}45]$ in die `GovernanceEngine` (Abschnitt 3.2) ein:

$$\Delta_{\text{soc}}(v, p) = \text{clip}\!\Big(\delta_{\text{kin}}(v, p) + \delta_{\text{bond}}(v, p),\;\; -0{,}55,\;\; +0{,}45\Big)$$

mit zwei orthogonalen Summanden:

$$\delta_{\text{kin}}(v, p) = \begin{cases} +0{,}28 & \text{falls } \text{rel}(v,p) \in \{\texttt{spouse}, \texttt{parent}, \texttt{child}, \texttt{sibling}\} \\ +0{,}14 & \text{falls } \text{rel}(v,p) \in \{\texttt{grandparent}, \texttt{grandchild}, \texttt{uncle\_aunt}, \texttt{nephew\_niece}, \texttt{cousin}, \texttt{in\_law}\} \\ -0{,}35 & \text{falls } \text{rel}(v,p) = \texttt{ex\_spouse} \\ 0{,}00 & \text{sonst} \end{cases}$$

$$\delta_{\text{bond}}(v, p) = \begin{cases} -0{,}32 & \text{falls } \text{stage}(v,p) \in \{\texttt{enemy}, \texttt{rival}\} \lor \text{affinity}(v,p) \le -0{,}30 \\ +0{,}16 & \text{falls } \text{stage}(v,p) \in \{\texttt{close\_friend}, \texttt{partner}\} \land \delta_{\text{kin}} \neq +0{,}28 \\ 0{,}00 & \text{sonst} \end{cases}$$

Der vollständige Parameterdurchlauf über `9` Beziehungskonstellationen gegenüber ein und demselben Antragsteller (`Gervasio`) durchschreitet exakt das gesamte Spektrum **`+0,280` (Bruder/Ehepartner/Elternteil)** $\rightarrow$ **`+0,160` (enge Freundin)** $\rightarrow$ **`+0,140` (Schwager/angeheiratet)** $\rightarrow$ **`0,000` (keine Bindung)** $\rightarrow$ **`−0,190` (Ex-Ehepartner ohne Hass, `−0,35 + 0,16`)** $\rightarrow$ **`−0,320` (Handelsrivale)** $\rightarrow$ **`−0,550` (verfeindete Ex-Ehefrau nach Untreue, gedeckelt von `−0,35 − 0,32 = −0,67`)**.

### 6.3 Formelles *Voyager*-Mentoring (`65 %`) gegenüber Beiläufiger Diffusion (`45 %`)

Um die Brücke zwischen der individuellen Autonomie aus **Artikel 04** — ausführbaren Fertigkeitsbibliotheken nach *Voyager*-Art [14] sowie verbalen *ExpeL*/*Reflexion*-Regeln [15, 16] — und intergenerationeller Kulturübertragung zu schließen, ermöglichen [`establish_mentorship()`](../../../core/social_bonds_engine.py#L188-L227) und [`transfer_mentorship_knowledge()`](../../../core/social_bonds_engine.py#L229-L298) einem Meister, reale Kompetenzen auf einen Lehrling zu übertragen:

1. **Klonen von `ExecutableSkill` (*Voyager*):** wählt eine Fertigkeit aus, die der Lehrling noch nicht besitzt, erstellt eine tiefe Kopie (`copy.deepcopy`), setzt `source_origin = "Mentoría de <Mentor>"` und weist eine anfängliche Meisterschaftsretention von **`65 %`** zu:

$$M_{\text{Lehrling}}^{\text{Mentoring}} = \max\!\big(0{,}25,\;\; 0{,}65 \cdot M_{\text{Mentor}}\big) \quad \text{vs.} \quad M_{\text{Zuhörer}}^{\text{Zufallsdiffusion}} = \max\!\big(0{,}20,\;\; 0{,}45 \cdot M_{\text{Mentor}}\big)$$

2. **Übertragung von *ExpeL*-Lektionen:** sucht aktive Reflexionen mit `metadata["expel_lesson"] = True` und injiziert sie mit der Kennzeichnung `[Aprendido de mi mentor ...]` in das reflexive Gedächtnis des Lehrlings, wodurch sich dessen Anpassungskurve beschleunigt, ohne dass er denselben physischen Fehler selbst durchleiden muss.
3. **Beziehungsgraph:** legt wechselseitige Kanten `MENTOR_OF` und `APPRENTICE_OF` an (`weight = 0,88`, `sentiment = +0,55`) und stärkt Affinität (`+0,22`), Vertrauen (`+0,25`) und Respekt (`+0,35`).

In unserem gepaarten Vergleich anhand der handwerklichen Fertigkeit **`Gewürzter Roggen-Honig-Laib.`** (`Hogaza Especiada de Centeno y Miel.`), die vom Bäckermeister `Bruno` ($M = 0{,}80$) beherrscht wird:
- Sein formeller Lehrling **`Hal`** erbt unmittelbar **`M = 0,52`** (`65 %`, Herkunft `"Mentoría de Bruno"`).
- Die gelegentliche Zuhörerin in der Taverne **`Tressa`** (über [`SocialKnowledgeDiffusionEngine`](../../../memory/social_diffusion.py#L36-L273)) erwirbt dieselbe Technik lediglich auf **`M = 0,36`** (`45 %`, Herkunft `"maestro:Bruno"`), was einen strukturellen Vorteil von **`+44,4 %` relativ** (`+0,16` Meisterschaftspunkte) zugunsten der Gildeninstitution des Mentorings belegt.

**Abbildung 7** präsentiert die drei empirischen Belege der `SocialBondsEngine`: das `10`-tägige Netzwerkwachstum, den divergierenden Gradienten des elektoralen Nepotismus und den Vorsprung des *Voyager*-Mentorings.

![5D-Bindungsnetzwerk (78 → 603 in 10 Tagen), Gradient des Elektoralen Nepotismus und Voyager-Mentoring (65 % vs. 45 %)](images/art05_fig07_vinculos_nepotismo_y_mentoria_voyager.svg)

*Abbildung 7. (A) Organische Expansion der 5D-Sozialbindungen von `78` Saatbindungen (`T = 0`) auf `603` Bindungen an Tag 10 (`960` Ticks) über alle `205` Bewohner. (B) Divergierender Gradient des politischen Bias $\Delta_{\text{soc}}$ (`+0,280` bis `−0,550`) gegenüber demselben Antragsteller. (C) Reale Übertragung von `Brunos` Voyager-Fertigkeit (`0,80`) an seinen Lehrling `Hal` (`0,52`, `65 %`) gegenüber beiläufiger Diffusion an `Tressa` (`0,36`, `45 %`).*

---

## 7. Geheimnisse mit Theory of Mind 2. Ordnung (*Sally–Anne*), Skandal und Gerüchte-Epidemie (Phase 7B)

Der grundlegende Unterschied zwischen einem globalen Ereignisprotokoll und einer psychologisch glaubwürdigen Gesellschaft liegt in der **epistemischen Asymmetrie**: *wer weiß was, und was glaubt jeder Agent darüber, was ein anderer Agent weiß* [10, 11]. Aethelgard v40 realisiert diese Fähigkeit durch die Kopplung dreier spezialisierter Engines: [`core/theory_of_mind.py`](../../../core/theory_of_mind.py) (`257` Zeilen), [`core/secrets_and_drama_engine.py`](../../../core/secrets_and_drama_engine.py) (`372` Zeilen) und [`core/epidemic_rumors.py`](../../../core/epidemic_rumors.py) (`112` Zeilen).

### 7.1 `TheoryOfMindEngine` und die 5-Phasen-Kaskade eines Außerehelichen Geheimnisses

[`TheoryOfMindEngine`](../../../core/theory_of_mind.py#L41-L257) verwaltet in jedem Agenten ein Verzeichnis mentaler Modelle Dritter (`MentalModelOfOther`, [`L29-L40`](../../../core/theory_of_mind.py#L29-L40)), das Folgendes speichert: (a) wahrgenommene Absicht; (b) kontinuierlichen Verdachtspegel `suspicion_level` $\in [0, 1]$; (c) Liste erkannter Täuschungen; sowie (d) die Karte zugeschriebener Überzeugungen 2. Ordnung `attributed_beliefs[fact_key] = (believed_value, observed_tick)`.

Vergleicht [`evaluate_false_belief(target, fact_key, actual_current_value)`](../../../core/theory_of_mind.py#L71-L104) die zuletzt von `target` beobachtete Überzeugung mit dem aktuellen Weltzustand, reproduziert es das klassische **Sally–Anne**-Fehlannahme-Paradigma [11]: In Benchmark `#3` weiß `Valia` beispielsweise, dass `Bruno` glaubt, die Gildentruhe befinde sich weiterhin in `tahona_bruno` (gesehen bei `T-10`), obwohl ihr tatsächlicher Standort inzwischen `taberna_el_roble` ist, und sagt sein Fehlverhalten explizit voraus (`Precision = 1,00`, `Recall = 1,00`, `F1 = 1,00` über dynamische Widersprüche und Fehlannahmen).

[`SecretsAndDramaEngine`](../../../core/secrets_and_drama_engine.py#L46-L372) überträgt diesen Mechanismus über vier kausale Operationen unmittelbar in emergentes soziales Drama:

1. **Heimlicher Beginn und Installation der Fehlannahme ([`start_extramarital_affair()`](../../../core/secrets_and_drama_engine.py#L55-L138)):** Beginnt `Gervasio` (seit `T-10` mit `Nalia` verheiratet) bei `T-25` eine heimliche Affäre mit `Valia`, entsteht das Geheimnis mit `status = "hidden"` und `knowers = {Gervasio, Valia}`. Entscheidend ist: **Es wird absolut nichts in `Nalias` Kortex geschrieben.** Stattdessen verbucht `Gervasios` `TheoryOfMindEngine` die zugeschriebene Überzeugung 2. Ordnung `record_other_belief("Nalia", "fidelidad_gervasio", "fiel", tick=25)`: `Gervasio` **weiß, dass `Nalia` einer Fehlannahme unterliegt** (`evaluate_false_belief(...)["has_false_belief"] == True`), während `Nalia` ihre unveränderte Affinität (`+0,35`), ihren PAD-Pleasure-Wert (`+0,75`) und ihren niedrigen Verdacht (`0,10`) beibehält.
2. **Augenzeuge durch räumliche Ko-Lokalisation ([`check_secret_witnessing()`](../../../core/secrets_and_drama_engine.py#L140-L186)):** Bei `T-40` trifft `Bruno` in der Taverne physisch mit `Gervasio` und `Valia` während eines heimlichen Treffens zusammen. Durch seine Beobachtung tritt `Bruno` in `knowers` ein (`2 → 3`), das Geheimnis geht in `status = "rumored"` über und eine private Episode wird in `Brunos` Kortex eingetragen — `Nalia` bleibt jedoch weiterhin ahnungslos.
3. **Selektives Durchsickern durch Klatsch ([`attempt_gossip_leak()`](../../../core/secrets_and_drama_engine.py#L188-L233)):** Bei `T-45` vertraut `Bruno` das Geheimnis `Tressa` an (`knowers: 3 → 4`), verbreitet den Fakt mit `provenance = "social_transmission"` und beachtet dabei Vertrauens- und Loyalitätsfilter gegenüber den Beteiligten.
4. **Enthüllung gegenüber der betrogenen Ehefrau, affektiv-moralischer Kollaps und bitemporale Scheidung ([`expose_affair()`](../../../core/secrets_and_drama_engine.py#L235-L346)):** Bei `T-50` offenbart `Tressa` den Betrug gegenüber `Nalia` (`knowers: 4 → 5`, `status = "exposed"`). In einem einzigen auditierbaren Kausalschritt wird eine Kaskade über **sechs Ebenen gleichzeitig** ausgelöst:
   - **`TheoryOfMindEngine`:** `nalia_tom_suspicion` springt von **`0,10 → 0,95`** (`+0,85`).
   - **`SocialBondsEngine`:** Die Affinität `Nalia ↔ Gervasio` bricht von **`+0,35` (`partner`) $\rightarrow$ `−0,75` (`enemy`)** ein (`Δ = −1,10`).
   - **PAD-Affekt [24]:** `Nalias` Pleasure fällt von **`+0,75 → −0,30`**, während ihr Arousal an die Obergrenze **`0,55 → 1,00`** schießt.
   - **`MoralLedger`:** Eine schwere Kränkung von **`0,00 → −0,95`** wird eingetragen.
   - **`KinshipEngine` + `BiTemporalStore`:** Automatisch wird `divorce("Nalia", "Gervasio", "infidelidad expuesta", tick=50)` vollzogen, wobei die bitemporale Geschichte unversehrt erhalten bleibt (**`as_of(15) = ["casado con Gervasio"]`** gegenüber **`as_of(50) = ["divorciado de Gervasio"]`**).
   - **Politische Auswirkung in `GovernanceEngine`:** Bringt `Gervasio` den Antrag `LOWER_TAXES` ein, stimmt sein Bruder `Hal` mit **`YES (+0,742)`** (`"defiende márgenes artesanales; lealtad familiar (hermano)"`), während seine Ex-Ehefrau `Nalia` — obwohl sie exakt **derselben Fraktion** (`gremio_artesanos`) angehört — mit **`NO (−0,428)`** stimmt (`"defiende márgenes artesanales; desconfianza ToM hacia Gervasio; ruptura matrimonial previa; rivalidad social (enemy, af=-0.75)"`), was eine rein aus dem emergenten Drama herrührende Stimmpolarisierung von **`Δ = 1,170`** hervorruft.

**Diagramm 4** erfasst die vollständige chronologische Abfolge dieser Ereignisse zwischen den sieben beteiligten Akteuren und Engines:

```mermaid
sequenceDiagram
    participant Ger as "Gervasio (Ehemann)"
    participant Val as "Valia (Geliebte)"
    participant Nal as "Nalia (Ehefrau)"
    participant Bru as "Bruno (Zeuge)"
    participant Tre as "Tressa (Vertraute)"
    participant Kin as "Kinship + BiTemporal"
    participant Gov as "GovernanceEngine"

    Note over Ger,Nal: T-10: Hochzeit Nalia + Gervasio (partner · af +0,35 · susp 0,10)
    Ger->>Kin: marry(Nalia, Gervasio, T-10)
    Kin-->>Nal: BiTemporal: estado_civil = "casado con Gervasio"

    Note over Ger,Val: T-25: Beginn heimlicher Affaere (status = hidden · knowers = 2)
    Ger->>Val: start_extramarital_affair()
    Ger->>Ger: ToM record_other_belief(Nalia, fidelidad, "fiel")
    Note right of Nal: Nalia behaelt FEHLANNAHME<br/>(susp=0,10 · af=+0,35 · P=+0,75)

    Note over Bru: T-40: Ko-Lokalisation in der Taverne
    Bru->>Bru: check_secret_witnessing() -> status = rumored (knowers = 3)
    Bru->>Tre: T-45: attempt_gossip_leak() -> knowers = 4
    Tre->>Nal: T-50: expose_affair() -> status = exposed (knowers = 5)

    Nal->>Nal: ToM susp 0,10->0,95 · Af +0,35->-0,75 (enemy)<br/>PAD P +0,75->-0,30, A->1,00 · MoralLedger -0,95
    Nal->>Kin: divorce(Nalia, Gervasio, "infidelidad expuesta", T-50)
    Kin-->>Nal: as_of(15)="casado" | as_of(50)="divorciado"

    Note over Ger,Gov: T-60: Gervasio beantragt LOWER_TAXES in der Versammlung
    Ger->>Gov: propose_contextual_motion(LOWER_TAXES)
    Gov-->>Ger: Bruder Hal: +0,742 YES (Familienloyalitaet)
    Gov-->>Nal: Ex-Ehefrau Nalia: -0,428 NO (ToM + Scheidung + enemy · Delta=1,170)
```

*Diagramm 4. Sequenzdiagramm (`sequenceDiagram`) der vollständigen Geheimniskaskade mit Theory of Mind 2. Ordnung, Augenzeugen-Ko-Lokalisation, Durchsickern per Klatsch, bitemporaler Scheidung und Rückwirkung auf die Versammlung.*

### 7.2 `RumorEpidemicEngine`: PAD-Panikmutation und Skeptische Inokulation

Ergänzend zur strukturierten Faktendiffusion der `SocialKnowledgeDiffusionEngine` modelliert [`core/epidemic_rumors.py`](../../../core/epidemic_rumors.py#L23-L112) die epidemiologische Dynamik informeller Gerüchte nach Art von SIR-Ansteckungsprozessen [23] mit affektiver Verzerrung in Abhängigkeit vom **PAD**-Zustand des Senders [24] und kognitiver Resistenz des Empfängers:

1. **Emotionale Mutation durch Panik ([`transmit_rumor()`](../../../core/epidemic_rumors.py#L44-L112)):** Befindet sich der Sender im Panikzustand ($\text{arousal} > 0{,}65 \land \text{pleasure} < -0{,}20$), mutiert das Gerücht bei der Weitergabe, indem die katastrophisierende Klausel `"¡Podríamos perderlo todo antes del mediodía!"` (*„Wir könnten noch vor Mittag alles verlieren!“*) angehängt und der Gefahrenbias auf `danger_bias = min(1.0, danger_bias + 0.25)` verstärkt wird.
2. **Skeptische Inokulation durch Misstrauen (`trust < 0,30`):** Liegt das affektive Vertrauen des Empfängers gegenüber dem Sender unter `0,30`, **weist der Empfänger das Gerücht zurück** (`accepted = False`, `skepticism_applied = True`) und unterbricht die Ansteckungskette, ohne seinen Kortex zu kontaminieren.

In unserem kontrollierten Verlauf auf dem Ausgangsgerücht *„Im Nordstollen von Peña Gris wurden seltsame Einstürze gehört.“* (*„Se escucharon derrumbes extraños en la galería norte de Peña Gris.“*, `danger_bias = 0,20`):
- **Sprung 1 (`Valia` in Panik [$P = -0{,}45, A = 1{,}00$] $\rightarrow$ `Bruno`):** Das Gerücht mutiert unter Hinzufügung des Katastrophenalarms, `danger_bias` springt von **`0,20 → 0,45`**, und `Bruno` akzeptiert es (`hops = 1`, `accepted = True`).
- **Sprung 2 (`Bruno` $\rightarrow$ skeptische `Marta` mit `trust = 0,25 < 0,30`):** `Marta` aktiviert den Skepsisfilter (`accepted = False`, `skepticism_applied = True`) und stoppt den Informationsausbruch.

**Abbildung 8** kombiniert die quantitative Entwicklung der vier inneren Variablen von `Nalia` über fünf Meilensteine hinweg mit dem Flussdiagramm der Gerüchte-Epidemie und ihrer Inokulation.

![Geheimniskaskade mit Theory of Mind 2. Ordnung (Nalia–Gervasio–Valia) und Gerüchte-Epidemie mit Skepsisfilter](images/art05_fig08_secretos_tom_2orden_y_epidemia_rumores.svg)

*Abbildung 8. (Oben) Gleichzeitige Entwicklung von `ToM`-Verdacht (`0,10 → 0,95`), Affinität (`+0,35 → −0,75`), PAD-Pleasure (`+0,75 → −0,30`) und `MoralLedger` (`0,00 → −0,95`) von `Nalia` entlang der `5` Meilensteine der Geheimniskaskade (`T-10` bis `T-50`), bei unversehrter Fehlannahme während `T-25..T-45`. (Unten) Empirischer Fluss der `RumorEpidemicEngine`: Verstärkung durch `Valias` PAD-Panik (`danger_bias 0,20 → 0,45`) und Abbruch durch Skepsis bei `Marta` (`trust = 0,25 < 0,30`).*

---

## 8. Gemeindegesundheit und Bezirksjustiz (Phase 8A)

Phase 8 vervollständigt die institutionelle Architektur, indem sie zwei materielle Dimensionen schließt, ohne die eine Gemeinschaft weder ein soziales Sicherungsnetz noch Rechtsstaatlichkeit besitzt: **solidarische Gesundheitsversorgung** und **verhältnismäßige Rechtsdurchsetzung**, beide implementiert in [`core/health_justice_engine.py`](../../../core/health_justice_engine.py) (`557` Zeilen).

### 8.1 Gesundheitsnetz: `6` Heilerinnen/Apothekerinnen, `3` Leiden, Energieverlust und Solidarität zu `0,0 MP`

Über [`is_healer()`](../../../core/health_justice_engine.py#L116-L119) identifiziert die Engine automatisch die **`6` Heilerinnen und Apothekerinnen** im Zensus der `205` Bewohner (`Elena`, `Maeve`, `Beltrán`, `Yvaine`, `Silvano`, `Clemencia`) und verwaltet die `3` in [`AILMENT_SPECS`](../../../core/health_justice_engine.py#L22-L50) definierten Krankheitsbilder:

| Leiden (`ailment_type`) | Klinische Bezeichnung | Schweregrad | Natürliche Dauer | Verlust alle `8` Ticks | Heilmittel | Basistarif | Ansteckend? |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: | :---: |
| `fiebre_estacional` | Saisonfieber des Tals | `0,60` | `192` Ticks (`2,0` Tage) | `−0,030` Energie | Weiden-Thymian-Aufguss | `6,0 MP` | **Ja** |
| `agotamiento_temporal` | Sturmbedingte Erschöpfung | `0,45` | `120` Ticks (`1,25` Tage) | `−0,025` Energie | Kräftigende Wurzelbrühe | `5,0 MP` | Nein |
| `catarro_humedo` | Nebelkatarrh | `0,35` | `144` Ticks (`1,5` Tage) | `−0,015` Energie | Wohltuender Wacholderbalsam | `4,0 MP` | **Ja** |

*Tabelle 7. Physiologische, ökonomische und epidemiologische Parameter der drei Leiden in [`core/health_justice_engine.py#L22-L50`](../../../core/health_justice_engine.py#L22-L50).*

Zieht sich ein NPC über [`infect_npc()`](../../../core/health_justice_engine.py#L143-L195) ein Leiden zu, erleidet der Patient einen unmittelbaren anfänglichen Energieabfall (`−0,20`, z. B. `0,85 → 0,65`), erhält einen bitemporalen Fakt `estado_salud = "enfermo: ..."` und verliert im unbehandelten Zustand über [`tick_health_and_justice()`](../../../core/health_justice_engine.py#L407-L514) alle `8` Ticks (`cur_tick % 8 == 0`) Energie bis zu einer physiologischen Sicherheitsuntergrenze (`0,08`), die willkürliche Todesfälle durch gewöhnliches Fieber verhindert. Erreicht die Zahl gleichzeitig Erkrankter **`≥ 3`**, aktiviert die Engine automatisch einen **kommunalen Gesundheitsattraktor `attr_brote_salud`** im `NarrativeFieldManager` (empirisch verifiziert: `outbreak_attractor_spawned = True`) und warnt damit die Gemeinschaft.

Führt eine Apothekerin [`treat_patient()`](../../../core/health_justice_engine.py#L197-L277) aus, wendet sie eine **Regel wirtschaftlich-sozialer Gerechtigkeit** an:

$$\text{Gebühr}(h, p, a) = \begin{cases} 0{,}0\text{ MP} \;\;(\text{Solidarversorgung}) & \text{falls } \text{Familie}(h, p) \lor \text{silver}(p) < c_a + 1{,}0 \\ c_a \text{ MP} \;+\; \tau_{\text{tax}}\,c_a \text{ (an Gemeindekasse)} & \text{falls Patient zahlungsfähig} \end{cases}$$

Die Behandlung heilt das Leiden sofort, führt `+0,35` Energie zu (gedeckt bei `1,00`), aktualisiert den bitemporalen Fakt auf `estado_salud = "sano"`, verbucht einen Gefallen im `MoralLedger` des Patienten (`+0,45` bei Bezahlung bzw. `+0,65` bei kostenloser Solidarversorgung) und stärkt die 5D-Bindung in der `SocialBondsEngine`. In unserer gepaarten Validierung zu `fiebre_estacional` mit Ausbruch bei `T-10` (`energy = 0,65`):
- **`Valia` (zahlungsfähig, geheilt von `Elena` bei `T-42`):** Nach dem Rückgang `0,65 → 0,53` schnellt sie sofort auf **`0,88`** zurück, entrichtet **`6,0 MP`** + **`0,48 MP`** Steuer (`8 %`) an die Gemeindekasse und kehrt zu `estado_salud = "sano"` zurück.
- **`Bruno` (unbehandelte Kontrolle):** verliert weiter `−0,03` alle `8` Ticks, bis er bei `T-160` den Erschöpfungs-Floor **`0,08`** erreicht, und bleibt bis zur natürlichen Remission bei **`T-202`** (`192` Ticks nach Ansteckung) entkräftet.
- **`Tressa` (zahlungsunfähig mit `4,0 MP`, `catarro_humedo`):** erhält den *Wohltuenden Wacholderbalsam* von `Elena` aus kommunaler Solidarität für **`0,0 MP` (`tax = 0,0 MP`)**.

### 8.2 Bezirksjustiz: `18` Wachen, `3` Delikte, Bußgeldeinnahmen für die Gemeindekasse und Haft bei Zahlungsunfähigkeit

Über [`is_guard()`](../../../core/health_justice_engine.py#L121-L125) erkennt das System die **`18` Bezirkswachen und Passpatrouillen** des Zensus (`Belisario`, `Roderick`, `Selene`, `Bjorn`, `Amadeo`, `Fulgencio`, `Alba`, `Faustino`, `Marina`, `Baudilio` u. a.), die für die Untersuchung und Ahndung der `3` Deliktarten in [`CRIME_SPECS`](../../../core/health_justice_engine.py#L52-L73) zuständig sind:

| Deliktart (`crime_type`) | Rechtliche Bezeichnung | Nominales Bußgeld (`MP`) | Haft bei Insolvenz | Schweregrad | Empirisch geprüfter Fall (`Belisario`) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `fraude_comercial` | Handelsbetrug und Falschgeld | `22,0` | `96` Ticks (`1,0` Tag) | `0,80` | `Julian` (`80→58 MP`): zahlt **`22,0 MP`**, `0` Ticks Haft |
| `altercado_rivalidad` | Öffentlicher Rivalitätsstreit | `12,0` | `48` Ticks (`0,5` Tage) | `0,55` | `Garret` (`40→28 MP`): zahlt **`12,0 MP`**, `0` Ticks Haft |
| `hurto_desesperado` | Kleindiebstahl aus Not | `10,0` | `48` Ticks (`0,5` Tage) | `0,45` | `Hal` (`5→2 MP`, insolvent): zahlt **`3,0 MP`** + **`48` Ticks** Haft |

*Tabelle 8. Regionaler Sanktionskatalog in [`core/health_justice_engine.py#L52-L73`](../../../core/health_justice_engine.py#L52-L73) und empirische Spuren der drei von Sergeant `Belisario` durchgeführten Verfahren.*

Die Logik von [`investigate_and_enforce()`](../../../core/health_justice_engine.py#L316-L405) schützt ein Existenzminimum von `2,0 MP` für den zahlungsunfähigen Täter und gewährleistet strikte Verhältnismäßigkeit:

$$\text{ErhobeneStrafe}(o, k) = \min\!\Big(F_k,\;\; \max\!\big(0,\; \text{silver}(o) - 2{,}0\big)\Big)$$

Unterschreitet $\text{ErhobeneStrafe}(o, k) < F_k$, wird eine temporäre Präventivhaft über $D_k$ Ticks verhängt (`detained_until[o] = tick + D_k`, abfragbar via [`is_detained()`](../../../core/health_justice_engine.py#L137-L141) zur Einschränkung der Bewegungsfreiheit). Der gesamte eingezogene Betrag fließt vollständig in die **Gemeindekasse** (`governance.treasury_silver += fine_collected`, Anstieg von **`120,0 → 142,0 → 154,0 → 157,0 MP`**, ein Nettozufluss von **`+37,0 MP`** aus den drei Fällen), hebt den `ToM`-Verdacht der Wache gegenüber dem Täter auf **`0,55`** an und schreibt einen dauerhaften bitemporalen Fakt **`antecedente_penal`** ein, der einen Neustart über `SQLite` überdauert.

**Diagramm 5** und **Abbildung 9** fassen die doppelte institutionelle Schleife aus Gesundheit und Justiz samt ihren gemessenen Kurven zusammen.

```mermaid
flowchart LR
    subgraph SALUD ["Gesundheitssaeule (6 Heilerinnen / Apothekerinnen)"]
        INF["Ansteckung / Sturm<br/>infect_npc() · −0,20 Energie"] --> DRN["Energieverlust alle 8 Ticks<br/>bis Floor 0,08"]
        DRN --> BROTE{"Kranke >= 3?"}
        BROTE -- "Ja" --> ATT["Spawn attr_brote_salud<br/>im NarrativeField"]
        DRN --> TRT["treat_patient()"]
        TRT --> SOL{"Zahlungsfaehig und<br/>nicht verwandt?"}
        SOL -- "Ja" --> FEE["Erhebt 4–6 MP + Steuer<br/>fuer Gemeindekasse"]
        SOL -- "Nein" --> FREE["Solidarversorgung 0,0 MP<br/>MoralLedger +0,65"]
        FEE --> CURE["Energie +0,35 · estado_salud='sano'<br/>BiTemporal + SQLite"]
        FREE --> CURE
    end

    subgraph JUSTICIA ["Justizsaeule (18 Bezirkswachen)"]
        REP["Anzeige / Entdeckung<br/>report_crime()"] --> ENF["investigate_and_enforce()"]
        ENF --> PAY{"silver - 2 MP >= Strafe?"}
        PAY -- "Ja (zahlungsfaehig)" --> FINE["Voller Einzug 10–22 MP<br/>an Gemeindekasse · 0t Haft"]
        PAY -- "Nein (insolvent)" --> DET["Teileinzug (Existenzmin. 2 MP)<br/>+ Haft 48–96 Ticks"]
        FINE --> REC["ToM susp = 0,55<br/>bitemporales antecedente_penal"]
        DET --> REC
    end
```

*Diagramm 5. Dualer Ablauf (`flowchart LR`) der Subsysteme für Gemeindegesundheit und Bezirksjustiz in [`core/health_justice_engine.py`](../../../core/health_justice_engine.py), die beide in die Gemeindekasse von `GovernanceEngine` und in den bitemporalen Speicher zurückkoppeln.*

![Gemeindegesundheit (Energieverlustkurve vs. Heilung) und Bezirksjustiz (Bußgelder an Gemeindekasse und Haft)](images/art05_fig09_salud_boticarias_y_justicia_guardia.svg)

*Abbildung 9. (Links) Längsschnittvergleich der Energie bei `fiebre_estacional` zwischen `Valia` (von `Elena` bei `T-42` geheilt, Rücksprung `0,53 → 0,88`) und `Bruno` (unbehandelt, Abfall bis `0,08` und natürliche Remission bei `T-202`), zuzüglich Übersicht der solidarischen `0,0 MP`-Pflege für `Tressa` und des Gesundheitsausbruchs. (Rechts) Kumulierte Einnahmen der Gemeindekasse (`120,0 → 157,0 MP`, `+37,0 MP`) und Haftregelung bei den drei von `Belisario` bearbeiteten Delikten.*

### 8.3 Transaktionale `SQLite`-Persistenz (`WAL`) und Institutionelle Konsistenz nach Neustart

Eine emergente Gesellschaft, deren Dekrete, neugeborene Kinder, Scheidungen, Mentorings, moralische Schulden oder Vorstrafen beim Prozessneustart verschwinden, verliert jeden experimentellen Wert. Deshalb arbeitet [`SQLiteStateStore`](../../../memory/persistence.py#L34-L270) (aufgerufen über [`WorldServer.save_state()` / `load_state()`](../../../core/world_server.py#L521-L531)) im Modus **`PRAGMA journal_mode=WAL`** mit referenzieller Integrität (`PRAGMA foreign_keys=ON`, [`memory/persistence.py#L45-L57`](../../../memory/persistence.py#L45-L57)) und schreibt **in einer einzigen atomaren Transaktion** sämtliche Gesellschafts-Engines zusammen mit dem 6-modalen Kortex jedes hydrierten Agenten auf die Festplatte:

- **Schlüssel in `world_state` (`memory/persistence.py#L209-L235`):** `governance_state` (Fraktionen, Steuern, Gemeindekasse, bitemporale `policy_history` und `boycotted_entities`), `agency_toolbox_state` (aktive und getilgte Darlehen), `kinship_state` (`PARENT_OF`-Baum, `MarriageRecord`, `PregnancyRecord`, `dynamic_npcs` und Verstorbene), `social_bonds_state` (5D-Bindungen und Mentorings), `secrets_drama_state` (Geheimnisse, `knowers` und Affären), `health_justice_state` (Leiden, `detained_until` und Strafvorfälle), `agent_institutions` (Verträge und `MoralLedger`) sowie `city_market`.
- **Relationale Agententabellen (`memory/persistence.py#L69-L160`, `L256-L267`):** `agents` (einschließlich der `ToM`-Mentalmodelle 1. und 2. Ordnung `attributed_world_beliefs` und `second_order_beliefs`), `core_memory_blocks`, `cortex_memories`, `bitemporal_facts`, `entity_relations`, `procedural_skills` und `archival_documents`.

Das exakte Fortbestehen dieses Zustands nach vollständigem Schließen und Neuinstanziieren von `WorldServer` von der Festplatte wird in den Benchmarks **`#16`**, **`#17`** und **`#19`** verbindlich überprüft (Abschnitt 9).

---

## 9. Umfassende Empirische Verifikation: Scoreboard der `8/8` Benchmarks zu Emergenter Gesellschaft und ToM

Alle in den Abschnitten 2–8 beschriebenen Mechanismen sind keine bloßen theoretischen Spezifikationen: Sie sind durch **`8` automatisierte, reproduzierbare Benchmarks** in [`experiments/benchmarks/society_benchmarks.py`](../../../experiments/benchmarks/society_benchmarks.py) (zuzüglich `#3` und `#8` der kognitiv-sozialen Testbatterie) sowie durch die vollständige Suite aus **`67/67` `pytest`-Tests** abgesichert. **Tabelle 9** und **Abbildung 10** dokumentieren das live auf Aethelgard v40 gemessene Gesamturteil.

| # | Benchmark-Bezeichner | Auditierte Subsysteme | Live verifizierte Schlüsselmetriken | Urteil |
| :-: | :--- | :--- | :--- | :-: |
| `#3` | `ToM_Dynamic_Contradiction_And_FalseBelief` | `TheoryOfMindEngine` (1. und 2. Ordnung) | `TP=4, FP=0, TN=4, FN=0` · **`Precision = 1,00`**, **`Recall = 1,00`**, **`F1 = 1,00`** · *Sally–Anne* `Bruno` (`tahona_bruno` vs. `taberna_el_roble`) | **PASS** |
| `#8` | `LivingWorld_Fraud_Distrust_And_Guild_Rumor` | `SocialReputationEngine` + `SocialKnowledgeDiffusionEngine` | Opfer `Valia` blockiert bei **`0` tok** · Gerücht erreicht `Bruno`: **`SUSPICIOUS` (`−0,467`)**, `ToM = 0,35`, Aufschlag **`+30 %`** | **PASS** |
| `#15` | `Phase6A_Climate_Market_Bilateral_Trade_Contracts_Loans_Build` | `CityResourceMarket` + `NPCAgencyToolbox` + `MoralLedger` | Mehl **`15,0 → 44,56 → 25,02 MP`** nach Subvention · `attr_escasez_climatica` · Handel mit Steuer + `TRADES_WITH` · Vertrag erfüllt · Kreditausfall im `MoralLedger` · Bauwerk finanziert | **PASS** |
| `#16` | `Phase6B_Emergent_Assembly_BiTemporal_Laws_Boycott_SQLite` | `GovernanceEngine` + `BiTemporalStore` + `SQLite` | `205` NPCs in `4` Fraktionen · Steuer `8 % → 4 %` (`as_of` geprüft) · `ley_vigente` + Attraktor · `GUILD_BOYCOTT` sperrt `Kaelen` (nicht betrogen) · vollständiger `SQLite`-Reload | **PASS** |
| `#17` | `Phase7A_Kinship_Marriage_Birth_Growth_Mentorship_SQLite` | `KinshipEngine` + `SocialBondsEngine` + `SkillLibrary` + `SQLite` | `12` Relationen in Familie Thorne · Konsanguinitäts-Sperre `Jarek+Nalia` · Hochzeit `Nalia+Gervasio` · dynamische Geburt **`Brisa`** (`205→206`, `cousin` von `Aurelia`, `grandchild` von `Ronald`) · Wachstum bis `aprendiz` · Mentoring `Bruno→Hal` · `SQLite` | **PASS** |
| `#18` | `Phase7B_Extramarital_ToM_FalseBelief_Divorce_Nepotism_Inheritance` | `SecretsAndDramaEngine` + `ToM` + `GovernanceEngine` + `KinshipEngine` | Fehlannahme vor Enthüllung · Zeuge `Bruno` · Klatsch + Scheidung `as_of` · politischer Bias **`Hal +0,742 YES`** vs. **`Nalia −0,428 NO`** · Erbschaft **`Ronald 120 MP`** | **PASS** |
| `#19` | `Phase8A_Health_Healer_And_Justice_Guard_SQLite` | `HealthAndJusticeEngine` + `GovernanceEngine` + `SQLite` | `Valia` krank $\rightarrow$ `Elena` heilt (`sano`, `MoralLedger > 0`) · `Hal` (`5 MP`) `hurto_desesperado` $\rightarrow$ `Belisario` zieht **`3,0 MP`** für Gemeindekasse ein + **`48t`** Haft + bitemporales `antecedente_penal` + `SQLite` | **PASS** |
| `#20` | `Phase8B_DecoupledCortex_v40_vs_FullHistory_Baseline` | Entkoppelter Kortex v40 vs. Vollhistorie `4K` (`14` Tage) | **v40: `12/12` (`100 %`)** bei **`478,8` tok/Abfrage** (`p95 = 1.800 ms`) vs. **Baseline `4K`: `3/12` (`25 %`, `67` abgeschnittene Einträge)** · Unbegrenzte Baseline: **`8.238,1` tok** $\rightarrow$ **`94,2 %` Token-Ersparnis** | **PASS** |

*Tabelle 9. Vollständige Übersicht der `8` Benchmarks zu emergenter Gesellschaft, Theory of Mind und Längsschnittskalierbarkeit (`8/8 PASS = 100 %`, exakte Daten in `scratch/art05_empirical_data.json`).*

![Umfassendes Scoreboard der 8/8 Benchmarks zu Emergenter Gesellschaft und Längsschnittvergleich v40 vs. Full-History 4K](images/art05_fig10_scoreboard_8_benchmarks_sociedad_emergente.svg)

*Abbildung 10. (Links) Verifikationspanel der `8` institutionellen und Theory-of-Mind-Benchmarks (`8/8 PASS`). (Rechts) Längsschnittevidenz aus Benchmark `#20` über `14` Tage: Abrufpräzision über soziale, rechtliche und familiäre Ereignisse (`100 %` in Aethelgard v40 gegenüber `25 %` beim gleitenden `4K`-Fenster) sowie **`94,2 %`** Token-Ersparnis gegenüber der ungekürzten Vollhistorie (`478,8` vs. `8.238,1` Tokens).*

Besonders aufschlussreich ist das Ergebnis von **Benchmark `#20`** ([`experiments/benchmarks/society_benchmarks.py#L551-L580`](../../../experiments/benchmarks/society_benchmarks.py#L551-L580)): In einer lebendigen Gesellschaft, in der über `14` simulierte Tage hinweg Verkäufe, Gerüchte, Gesetze, Hochzeiten, Geburten, Scheidungen, Heilungen und Bußgelder stattfinden, schneidet eine Architektur, die lediglich die Historie in einem `4.096`-Token-Kontextfenster konkateniert, **`67` historische Einträge** ab und bricht auf **`25 %` Präzision (`3/12`)** ein; die vollständige, ungekürzte Mitführung der Historie erfordert **`8.238,1` Tokens** pro Zug (unbegrenztes lineares Wachstum). Im Gegensatz dazu hält der entkoppelte Kortex von Aethelgard v40 **`12/12` (`100 %`)** mit lediglich **`478,8` Tokens im Durchschnitt** (**`94,2 %`** weniger Kontext) und bestätigt damit auf gesellschaftlicher Ebene, was *Zep/Graphiti* [25], *Letta/MemGPT* [27], *Mem0* [28], *A-MEM* [29], *HippoRAG 2* [30] und *LongMemEval* [31] für konversationelles Gedächtnis aufgezeigt haben.

---

## 10. Vergleich mit dem Stand der Technik und Ehrliche Limitationen

### 10.1 Positionierung gegenüber Referenz-Gesellschaftssimulatoren

**Tabelle 10** verortet die Gesellschaftsarchitektur von Aethelgard v40 im Vergleich zu sieben Meilensteinen der Literatur aus künstlichem Leben, interaktivem Sozialdrama und LLM-gestützten Agentengesellschaften:

| Architekturdimension | *Sugarscape* [6] | *Comme il Faut* [12] / *Talk of the Town* [13] | *Generative Agents* [4] | *Concordia* [5] | *Project Sid* [2] / *AgentSociety* [3] | **Aethelgard v40 (Diese Arbeit)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Simulierte Populationsskala** | Hunderte (Regeln) | Dutzende–Hunderte (symb.) | `25` Agenten | Dutzende (GM) | `100–10.000` (Cloud) | **`205` Basis (`260` Deckel, lokale CPU)** |
| **Klima $\rightarrow$ Topologie $\rightarrow$ Elastischer Markt** | Einfach räumlich | Nein | Nein | GM-vermittelt | Partiell / makro | **Ja (`30` Pässe, Karawanen `15 %`, 5+ Güter)** |
| **Governance + Kasse + `as_of`-Gesetze** | Nein | Nein | Informelle Wahl | GM-Regeln | LLM-Steuern/-Gesetze | **Ja (`4` Fraktionen, `6` Anträge, `as_of` SQLite)** |
| **5-Stufen-Reputation + Diffusion + Kredit** | Nein | Überzeugungsnetze | Textdiffusion | GM-vermittelt | Textuell emergent | **Ja (`<0,05 ms`, Faktor `0,40`, `0 %` vs. `10 %`)** |
| **3G-Genealogie + Anti-Konsanguinität + Erbe** | Basis-Reproduktion | **Ja** (sehr stark) | Nein | Nein | Nein / Makrodemografie | **Ja (`12` Rel., `8` Sperrcodes, `lab/realistic`)** |
| **Geheimnisse mit ToM 2. Ordnung (*Sally–Anne*)** | Nein | Überzeugungen 1. Ordnung | Nicht explizit | Nicht explizit | Nicht explizit | **Ja (`SecretsAndDrama` + `ToM` + Scheidung + Votum)** |
| **Solidargesundheit + Justiz mit Einnahmen** | Metabolismus | Nein | Nein | GM-vermittelt | Polizei / makro | **Ja (`6` Heilerinnen `0 MP` solid., `18` Wachen)** |
| **LLM-Kosten pro Sozialsimulations-Tick** | `0` | `0` | Hoch (*LLM/step*) | Hoch (*GM/step*) | Sehr hoch (Cloud-API) | **`0` tok/Tick** (LLM reserviert für Narrativ/Dialog) |

*Tabelle 10. Struktureller Vergleich zwischen Aethelgard v40 und sieben Referenzarchitekturen aus den rechnergestützten Sozialwissenschaften und der LLM-NPC-Simulation.*

### 10.2 Ehrliche Limitationen und Identifizierte Technische Schulden

Eine strenge wissenschaftliche Evaluation erfordert die explizite Dokumentation gegenwärtiger Grenzen, die bei unserem Quellcode-Audit der Phasen 6–8 identifiziert wurden:

1. **Strukturelle Supermehrheit von `gremio_artesanos` (`72,2 %`) bei Vollzensus-Abstimmungen:** Im vollständigen Zensus von `205` NPCs gehören `148` der Handwerkergilde an, gegenüber `27` in der Handelskammer, `18` in der Wache und `12` im Gelehrtenkreis. Würde eine Versammlung `100 %` der Region statt eines **fokalen oder parlamentarischen Repräsentativquorums** einberufen, würden die Handwerker fiskalische Abstimmungen wie `LOWER_TAXES` oder `SOLIDARITY_PRICE_CAP` systematisch dominieren. Eine naheliegende Weiterentwicklung besteht in bezirks-/gildengewichteter Repräsentation oder einem Zweikammer-Regionalsenat.
2. **Erbschaft begrenzt auf Silberliquidität (`estate_silver`):** [`_process_natural_passing()`](../../../core/kinship_engine.py#L797-L863) verteilt das Silberguthaben zu gleichen Teilen an Ehepartner und Kinder, überträgt jedoch bislang weder das rechtliche Eigentum an Ladenlokalen, Werkstätten oder physischen Wareninventaren noch unterstützt es ungleiche Testamente zwischen Erben. Zudem fällt das Vermögen eines ohne Erben verstorbenen Bewohners (wie `Yvaine`, `96,0 MP` und `heirs = []` in der `3`-Jahres-Demografiesimulation) derzeit noch nicht automatisch als erbloses Gut (*bona vacantia*) an die Gemeindekasse zurück.
3. **Zwei teilweise parallele Diffusions-Engines:** Gegenwärtig koexistieren [`SocialKnowledgeDiffusionEngine`](../../../memory/social_diffusion.py) (die bitemporale Fakten, Fertigkeiten und Handelswarnungen mit Herkunftsfaktor `0,40` verbreitet) und [`RumorEpidemicEngine`](../../../core/epidemic_rumors.py) (die emotionale PAD-Übertreibung und skeptische Zurückweisung bei freien Gerüchten modelliert). Ihre Vereinheitlichung unter einem einzigen epidemischen Graphen mit Herkunftssignatur und Sprungdämpfung würde das kollektive Verhalten weiter bereichern.
4. **Taktung des autonomen Gesundheits- und Justizpulses auf hydrierte Agenten:** [`tick_health_and_justice()`](../../../core/health_justice_engine.py#L407-L514) führt alle `48` Ticks periodische Prüfungen auf der Teilmenge hydrierter Agenten (`active_agents`) und ihren Standorten aus; eine Ausweitung leichtgewichtiger epidemiologischer Ausbreitung (`SIR`) auf NPCs in Tier 2/Tier 3 von `CogLOD` wird vollständige regionale Saisonwellen ermöglichen und dabei das Budget von `7,51 ms/Tick` einhalten.
5. **Rein symbolische Validierung politischer Entscheidungen ohne sprachliche Multi-Agenten-Debatte:** Das Votum in `GovernanceEngine` ist zu `100 %` auditierbar, schnell und frei von Halluzinationen, umfasst jedoch noch keine vorgeschaltete rhetorische Überzeugungsrunde per LLM in Tier 1, in der Fraktionsführer Änderungsanträge aushandeln, bevor sie ihre Stimme abgeben.

---

## 11. Schlussfolgerungen und Fahrplan zu Artikel 06

Dieser fünfte Artikel hat gezeigt, dass es möglich ist, eine **mehrschichtige, persistente und auditierbare emergente Gesellschaft über `205` Bewohner auf lokaler Hardware** aufzubauen, ohne weder institutionelle Strenge noch Ausführungsgeschwindigkeit zu opfern. Durch die kausale Kopplung von:
- **Klima, `30` topografischen Pässen und `CityResourceMarket`** (mit realen Lagerengpässen, Knappheitselastizität bis `3,50×` und einer quantifizierten Entlastung von `−29,7 %` bei der Spitzeninflation durch Subvention und `2,0×`-Deckel),
- **Governance mit `4` Fraktionen und `6` Anträgen** samt realer Gemeindekasse, verbindlichen Gildenembargos und bitemporaler Gesetzeshistorie `as_of`,
- **5-Stufen-Reputation in `<0,05 ms`**, Gildendiffusion mit epistemischer Dämpfung `0,40` und verwandtschaftsdifferenziertem Kreditwesen (`0 %` vs. `+10 %`),
- **inferentieller 3G-Genealogie**, Anti-Konsanguinitäts-Firewall über `8` Codes, lebendiger Demografie (`lab`/`realistic`), 5D-Affektnetz (`78 → 603` Bindungen in `10` Tagen), elektoralem Nepotismus und *Voyager*-Mentoring (`65 %` vs. `45 %`),
- **Geheimnissen mit Theory of Mind 2. Ordnung (*Sally–Anne*)**, bitemporaler Scheidung und emotionaler Gerüchte-Epidemie mit skeptischer Inokulation,
- **solidarischer Gemeindegesundheit (`6` Apothekerinnen)** und **einnahmenwirksamer Bezirksjustiz (`18` Wachen)**,

erzielt Aethelgard v40 **`8/8` (`100 %`) in sämtlichen Gesellschafts- und ToM-Benchmarks**, **`67/67` in der `pytest`-Suite** sowie **`100 %` Längsschnittpräzision über `14` Tage bei `94,2 %` Token-Ersparnis** gegenüber der Vollhistorie. Der gesamte gesellschaftliche Zustand überdauert Neustarts vollständig in `SQLite` und speist unmittelbar das Gedächtnis, aus dem jeder NPC im Gespräch mit dem Spieler schöpft.

Im **[Artikel 06 (Abschluss der Reihe)](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)** — *Umfassende Experimentelle 91-Tage-Evaluation, Batterie aus 20 Wissenschaftlichen Benchmarks, Gepaarte 90-Tage-Simulationen mit Lokalem LLM (`Gemma 4 E2B` + `LFM3 1.7B`), CPU/RAM/SQLite-Profiling und Reproduzierbarkeit* — führen wir die gesamte Batterie der **`20` Benchmarks**, die gepaarten Ergebnisse von LLM gegenüber Heuristik über `90` simulierte Tage (`8.640` Ticks), die Analyse des Web-Observatoriums sowie die offene Forschungs-Roadmap zusammen, ergänzt durch die mikrosoziologische Fallstudie [Der Salon der Rosen (`6/6`)](salon_de_las_rosas/README.md).

---

## 12. Literaturverzeichnis

[1] Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press.

[2] Altera.AL, Yang, R., et al. (2024). *Project Sid: Many-agent simulations toward AI civilization*. arXiv:2411.00114.

[3] Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025). *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691.

[4] Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023. arXiv:2304.03442.

[5] Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., Cunningham, W. A., Osindero, S., Karmon, D., & Leibo, J. Z. (2023). *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space using Concordia*. Google DeepMind. arXiv:2312.03664.

[6] Epstein, J. M., & Axtell, R. (1996). *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press.

[7] Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.

[8] Downs, A. (1957). *An Economic Theory of Democracy*. Harper & Row.

[9] Schelling, T. C. (1978). *Micromotives and Macrobehavior*. W. W. Norton & Company.

[10] Premack, D., & Woodruff, G. (1978). *Does the chimpanzee have a theory of mind?* Behavioral and Brain Sciences, 1(4), 515–526.

[11] Wimmer, H., & Perner, J. (1983). *Beliefs about beliefs: Representation and constraining function of wrong beliefs in young children's understanding of deception*. Cognition, 13(1), 103–128.

[12] McCoy, J., Treanor, M., Samuel, B., Reed, A. A., Mateas, M., & Wardrip-Fruin, N. (2014). *Social Story Worlds with Comme il Faut*. IEEE Transactions on Computational Intelligence and AI in Games, 6(2), 97–112.

[13] Ryan, J., Mateas, M., & Wardrip-Fruin, N. (2016). *Characters Who Speak Their Minds: Dialogue Generation in Talk of the Town*. Proceedings of AAAI AIIDE 2016.

[14] Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.

[15] Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024). *ExpeL: LLM Agents Are Experiential Learners*. Proceedings of AAAI 2024. arXiv:2308.10144.

[16] Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. Advances in NeurIPS 2023. arXiv:2303.11366.

[17] Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023). *Humanoid Agents: Platform for Simulating Human-like Generative Agents*. Proceedings of EMNLP 2023. arXiv:2310.05418.

[18] Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2024). *Cognitive Architectures for Language Agents (CoALA)*. Transactions on Machine Learning Research (TMLR). arXiv:2309.02427.

[19] Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023). *Lyfe Agents: Generative agents for low-cost real-time social interactions*. arXiv:2310.02172.

[20] Molino, A., et al. (2026). *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine*. arXiv:2611.11064. https://arxiv.org/abs/2611.11064

[21] Granovetter, M. S. (1973). *The Strength of Weak Ties*. American Journal of Sociology, 78(6), 1360–1380.

[22] Dunbar, R. I. M. (1998). *The social brain hypothesis*. Evolutionary Anthropology, 6(5), 178–190.

[23] Kermack, W. O., & McKendrick, A. G. (1927). *A contribution to the mathematical theory of epidemics*. Proceedings of the Royal Society of London A, 115(772), 700–721.

[24] Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. MIT Press.

[25] Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory (Graphiti)*. arXiv:2501.13956.

[26] Bhardwaj, A., et al. (2026). *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane*. arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1

[27] Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems (Letta)*. arXiv:2310.08560.

[28] Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. arXiv:2504.19413.

[29] Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. arXiv:2502.12110.

[30] Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)*. arXiv:2502.14802.

[31] Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*. Proceedings of ICLR 2025. arXiv:2410.10813.

[32] Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024). *Generative Agent Simulations of 1,000 People*. arXiv:2411.10109.

[33] Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024). *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo)*. Proceedings of ACL 2024. arXiv:2402.17753.

[34] Mian, M., et al. (2026). *LLM-Based NPCs in Video Games: A Systematic Mapping Study*. arXiv:2611.05427. https://arxiv.org/abs/2611.05427

[35] Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). *Large Language Models and Games: A Survey and Roadmap*. IEEE Transactions on Games. arXiv:2402.18659.

[36] Vectorize / Hindsight (2026). *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers*. https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models

---

> ⬅️ [Zurück zur Haupt-README](../../../README.de.md) · 📚 [Serienverzeichnis](README.md) · ◀️ [Artikel 04: Autonomie D2A, Utility GOAP + HTN, ExpeL, Dreaming und CogLOD](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · ▶️ [Artikel 06: 91-Tage-Evaluation, 20 Benchmarks, Profiling und Reproduzierbarkeit](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)
