# Artikel V2-03 — Autonome Wissenschaft, Komponierbare Erfindung und Weltregel-Sandbox-DSL

> ⬅️ [Zurück zum Haupt-README](../../../README.de.md) · 📚 [Index der Wissenschaftlichen Serie v2](README.md) · ◀️ [Artikel V2-02: Kausale Geschichte & 7-Schichten-Kontinuität](02_historia_causal_percepciones_y_continuidad_generacional.md) · ▶️ [Artikel V2-04: Multiskala & Multi-Gesellschaften (🇪🇸)](../04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · ⏳ [Langzeit-Fallstudien (90T → 300J, 🇪🇸)](../estudios_longitudinales/README.md)  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [🇬🇧 English](../en/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [🇫🇷 Français](../fr/03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · 🇩🇪 **Deutsch**
>
> **Serie:** NPC Cognitive Lab v2.0 — Umfassende Wissenschaftliche Dokumentation (Artikel **V2-03** von 06)  
> **Auditierte Module:** [`core/science_invention_engine.py`](../../../core/science_invention_engine.py) · [`core/open_invention_generator.py`](../../../core/open_invention_generator.py) · [`core/science_autonomy.py`](../../../core/science_autonomy.py) · [`core/world_rules_dsl.py`](../../../core/world_rules_dsl.py) · [`core/resource_market.py`](../../../core/resource_market.py)  
> **Verifikationsstatus:** `182/182` `pytest`-Tests bestanden · `all_invariants_ok = true` · Reproduzierbarer empirischer Datensatz in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`, `twin_seed=7777` + Live-LLM-Validierung `command-a` / `command-r7b`)

![Redaktionelles Titelbild von V2-03 — Wissenschaftswerkstatt, mechanische Komposition über typisierte Ports und Physik-Konservierungs-Sandbox-DSL](../images/v2_03_portada_ciencia_autonoma_dsl.jpg)

---

## Zusammenfassung (*Abstract*)

Eine der häufigsten Illusionen in Multi-Agenten-Simulationen mit Sprachmodellen besteht darin, **wissenschaftliche Rhetorik** mit **funktionaler Erfindung** zu verwechseln: Ein LLM-gestützter Agent kann wortgewandt verkünden, er habe einen *„Perpetuum-Mobile-Motor“* oder *„unzerbrechlichen Stahl“* erfunden, ohne ein einziges Experiment durchzuführen oder seinen Entwurf überprüfbaren Naturgesetzen zu unterwerfen. Am anderen Extrem stehen klassische Videospiele mit **geschlossenen, fest verdrahteten Technologiebäumen** (*tech trees*), die jede echte Emergenz verhindern und zwei parallele Zivilisationen zwingen, exakt dieselben vorgezeichneten Rezepte abzuarbeiten.

Dieser dritte Artikel der **Serie v2** stellt die Architektur für **Autonome Wissenschaft, Komponierbare Erfindung und Sandbox-DSL** aus den Blöcken `3`, `4`, `5` und `18` von **NPC Cognitive Lab v2.0** vor. Das System ruht auf vier Säulen: (1) einer **strikten Trennung in drei Schichten** — Deterministische Physikalische Realität ([`PhysicalWorldModel`](../../../core/science_invention_engine.py#L174)), Falsifizierbares Individuelles Wissen und Institutionelles Wissen —, in der **`15` Basismaterialien**, **`5` Energiequellen** und **`9` Mechanismen mit typisierten Ports** rekursiv unter **3 klassischen Synergien und 4 offenen eigenschaftsbasierten Physikgesetzen** (feuerfeste Sinterung, Mischkristall-Legierung, interstitielle Kohlenstoffverstärkung und Kalt-Verbundlaminierung) kombiniert werden; (2) einem **8-phasigen Wissenschaftszyklus** (`observation → question → hypothesis → design → trial → replication → revision → communication`) mit echter popperscher Falsifikation und vier epistemischen Stufen (`heard_of → claims_to_know → performed_once → reproducible_mastery`); (3) einem **offenen Erfindungsgenerator ohne Obergrenze** ([`core/open_invention_generator.py`](../../../core/open_invention_generator.py) + [`ScienceAutonomyDriver`](../../../core/science_autonomy.py)), der reale Weltbedarfe erkennt, komponierbare Legierungen/Maschinen synthetisiert, Versionen iteriert (`v1 → v2 → v3`), handelbare Güter in `CityResourceMarket` registriert und Veralterung, Verlust sowie Wiederentdeckung unterstützt; sowie (4) einer **sicheren 4-Gate-Sandbox-DSL ohne `eval`/`exec`** ([`WorldRuleExtensionEngine`](../../../core/world_rules_dsl.py)), die Regel-Erweiterungen auf einer isolierten Kopie (`copy.deepcopy`) validiert, vorherige empirische Begründung verlangt, **kumulative Energieerhaltung** ($\eta_{\text{base}} \cdot \prod_i m_i \le 1{,}0$) erzwingt und Regressionstests über alle zuvor validierten Technologien ausführt.

In unserer kontrollierten experimentellen Evaluation von **4 Wissenschaftsregimen** erzeugt `expressive_only` zwar `12` textuelle Ideen, jedoch **`0` funktionale Technologien und `0` Marktprodukte**, während `scientific_autonomous` `8` Untersuchungen, `16` Hypothesen (**`10` falsifiziert = `62,5 %`**), `22` deterministische Versuche, **`8` Technologien mit `100 %` funktionaler Validität**, `6` emergente Materialien, `8` Marktprodukte und `2` DSL-Erweiterungen (`model_version = 1.2.0`) hervorbringt. Im Sandbox-DSL-Audit wird eine begrenzte Optimierung (`0,88 × 1,08 = 0,950`) sauber aktiviert (`1.0.0 → 1.1.0`), während ein zweiter gestapelter Patch (`0,88 × 1,166 = 1,026 > 1,0`) bei null Mutation der lebenden Welt blockiert wird. Über **300 Jahre** (`CS-01 → CS-05`) akkumuliert Aethelgard schließlich **`85` Technologien**, **`74` emergente Materialien** und **`78` Marktprodukte**, zeigt zwischen Zwillingswelten mit unterschiedlichen Seeds (`seed=2026` vs. `twin_seed=7777`) eine **Technologiedivergenz von `94 %` und Materialdivergenz von `100 %` nach 100 Jahren (`96,6 %` Technologiedivergenz nach 300 Jahren)** und belegt in `CS-04` realen Verlust samt Wiederentdeckung.

**Schlüsselwörter:** *Autonome Multi-Agenten-Wissenschaft, Komponierbare Erfindung, Poppersche Falsifikation, Deterministische 3-Schichten-Physik, Adjacent Possible, Offene Technologieevolution, Sandbox-DSL, Kumulative Energieerhaltung, Zwillingswelten.*

---

## 1. Wissenschaftliche Motivation: Gegen „Wissenschaftstheater“ und Geschlossene Tech-Bäume

Bei der Untersuchung technologischer und wissenschaftlicher Evolution in künstlichen Systemen treffen drei theoretische Traditionen zusammen, die selten in derselben ausführbaren Architektur vereint werden:
1. **Wissenschaftstheorie und Falsifikationismus:** Popper [1], Kuhn [2] und Lakatos [3] zeigten, dass wissenschaftlicher Fortschritt nicht im Anhäufen plausibel klingender Behauptungen besteht, sondern im Aufstellen **konkurrierender falsifizierbarer Hypothesen**, deren Prüfung an einer beobachterunabhängigen empirischen Realität, dem Verwerfen irriger Theorien und der Revision des Rahmens bei reproduzierbaren Anomalien.
2. **Kombinatorische Erfindungstheorie und offene Evolution (*Open-Endedness*):** Arthur [4], Basalla [5], Kauffman (*Adjacent Possible*) [6] und Mokyr [7] belegen, dass Technologien nicht aus geschlossenen Listen entstehen, sondern durch **rekursive Komposition** vorhandener Materialien, Energiequellen und Mechanismen — wobei Werkstoffe und Werkzeuge einer Generation zu den Bausteinen der nächsten werden.
3. **Autonome Agentensysteme mit externer Validierung:** Neuere Arbeiten wie *Voyager* [8], *The AI Scientist* [9], *Concordia* [10] sowie Studien zu offener Innovation in künstlichen Umgebungen [11, 12] verdeutlichen, dass LLMs hervorragende Generatoren von Hypothesen und Entwurfskandidaten, jedoch **schlechte physikalische Richter** sind: Ohne deterministische Umgebung zur Prüfung thermischer Grenzen, Anschlussports und Energieerhaltung halluziniert das Modell physikalisch unmögliche Erfindungen.

**NPC Cognitive Lab v2.0** löst diese Dichotomie nach derselben Entkopplungsregel, die bereits den Kognitiven Kortex prägte: **Der Agent (heuristisch oder LLM) ersinnt, formuliert Hypothesen und schlägt Baupläne vor; ausschließlich das deterministische Physikmodell (`PhysicalWorldModel`) entscheidet, ob der Werkstoff sintert oder verbrennt, ob die Maschine läuft oder versagt und ob eine neue Weltregel die Thermodynamik achtet.**

---

## 2. Physikalische 3-Schichten-Trennung und Offene Komponierbare Gesetze (`core/science_invention_engine.py`)

**Abbildung 1** zeigt die Gesamtarchitektur, welche die drei epistemologischen Schichten, den Mechanismus-Graph-Validator mit typisierten Ports und die 4-Gate-Sandbox-DSL verbindet.

![Architektur der 3-Schichten-Wissenschaft, Komponierbaren Erfindung und Sandbox-DSL](images/v2_03_fig01_arquitectura_ciencia_3capas_y_dsl.svg)

*Abbildung 1. Gesamtschema des wissenschaftlichen Subsystems von NPC Cognitive Lab v2.0: Schicht 1 (`PhysicalWorldModel`), Schicht 2 (8-Phasen-Zyklus und individuelle epistemische Stufen), Schicht 3 (`OpenInventionGenerator`, Markt und Archiv), deterministischer Validator `validate_machine_graph()` und 4-Gate-Sandbox-DSL (`core/world_rules_dsl.py`).*

### 2.1. Schicht 1: Deterministische Physikalische Realität (`PhysicalWorldModel`)

Anders als ein rein nominales Gegenstandsinventar modelliert [`PhysicalWorldModel`](../../../core/science_invention_engine.py#L174-L408) drei Familien quantitativer Primitive:
- **`15` Basismaterialien ([`MaterialSpec`](../../../core/science_invention_engine.py#L44-L60)):** Jeder Werkstoff trägt `9` kontinuierliche, überprüfbare Kenngrößen — Mohs-ähnliche Härte (`0–10`), Sprödigkeit (`0–1`), Dichte (`g/cm³`), Elastizität (`0–1`), maximale Temperaturbeständigkeit (`°C`), Leitfähigkeit (`0–1`), Korrosionsbeständigkeit (`0–1`), Verarbeitungskosten und Basis-Fehlerquote (`defect_rate`) — von `arcilla` (`780 °C`), `madera_roble` (`240 °C`), `cobre` (`1.050 °C`) und `hierro` (`1.380 °C`) bis zu `acero_inoxidable` (`1.450 °C`), `silicio_puro` (`1.410 °C`) und `grafito` (`2.200 °C`).
- **`5` Energiequellen ([`EnergySourceSpec`](../../../core/science_invention_engine.py#L64-L74)):** `lena_fuego` ($\eta = 0{,}42$, $T_{\max} = 820\text{ °C}$), `carbon_horno` ($\eta = 0{,}58$, $1\,320\text{ °C}$), `fuerza_humana` ($\eta = 0{,}65$), `corriente_fluvial` ($\eta = 0{,}72$) und `red_electrica` ($\eta = 0{,}88$, $1\,800\text{ °C}$), sämtlich unter der strikten Invariante $\eta \le 1{,}0$.
- **`9` komponierbare Mechanismen ([`MechanismSpec`](../../../core/science_invention_engine.py#L78-L88)):** Jeder Mechanismus deklariert explizit seine **typisierten Eingangs- und Ausgangsports** (`input_ports → output_ports`), Wirkungsgrad, Maximallast, Temperaturgrenze und Verschleißrate: `horno_barro`, `revestimiento_termico`, `fuelle_aire`, `rueda_hidraulica` (`[hydraulic] → [mechanical]`), `eje_engranaje`, `prensa_palanca` (`[mechanical, material] → [shaped_material]`), `recipiente_destilacion`, `turbina_generador` (`[mechanical] → [electrical]`) und `horno_induccion`.

### 2.2. Offene Rekursive Mischungsphysik (`evaluate_material_blend()`)

Damit NPCs Werkstoffe entdecken können, die **nie von Hand programmiert wurden** — und sie in späteren Generationen erneut miteinander kombinieren können (rekursive Komposition, Block 5) —, startet [`evaluate_material_blend()`](../../../core/science_invention_engine.py#L238-L408) mit dem über normalisierte Anteile $f_i$ gewichteten Mittelwert und wertet **zwei Ebenen deterministischer Physikgesetze** aus (mit auf $\pm 2\text{ \%}$ begrenzter reproduzierbarer Störung via `zlib.crc32`):

1. **Drei klassische historische Synergien:**
   - *Feuerfeste Sinterung* (`arcilla` + `arena_silice`, verstärkt durch `cal` bei $T \ge 700\text{ °C}$): steigert $T_{\max}$ um bis zu $+320\text{ °C} \cdot \text{flux}$ und senkt Sprödigkeit/Defekte.
   - *Bronzelegierung* (`cobre` $75\text{–}94\text{ \%}$ + `estano` $6\text{–}25\text{ \%}$ bei $T \ge 850\text{ °C}$): Härte $+2{,}4$, Korrosionsschutz $+0{,}12$.
   - *Eisenaufkohlung* (`hierro` + `carbon_vegetal` bei $T \ge 1\,050\text{ °C}$): Härte $+2{,}2$, Elastizität $+0{,}15$, $T_{\max} +90\text{ °C}$.
2. **Vier universelle eigenschaftsbasierte Physikgesetze (Block 5 — ohne geschlossene Liste):**
   - **Gesetz A (Sinterung einer feuerfesten Matrix):** beliebige $\ge 2$ Werkstoffe mit $\text{Leitfähigkeit} \le 0{,}35$ und $T_{\max} \ge 750\text{ °C}$ (einer $\ge 1\,100\text{ °C}$) gebrannt bei $T \ge 800\text{ °C}$.
   - **Gesetz B (Metallische Mischkristall-Legierung):** beliebige $\ge 2$ dichte Leiter ($\text{Leitf.} \ge 0{,}50$, $\rho \ge 6{,}5$) geschmolzen bei $T \ge 850\text{ °C}$, mit Zuwachs proportional zur Härtedifferenz $\Delta H$.
   - **Gesetz C (Interstitielle Kohlenstoff-/Graphitverstärkung):** hochtemperaturfester Kohlenstoff/Graphit ($T_{\max} \ge 1\,200\text{ °C}$, geringe Dichte) eingebettet in eine starre Matrix bei $T \ge 980\text{ °C}$.
   - **Gesetz D (Tieftemperatur-Verbundlaminierung):** ein elastischer Werkstoff ($\text{Elastizität} \ge 0{,}55$) verbunden mit einer starren Matrix ($H \ge 4{,}0$) bei $T \le 220\text{ °C}$ — das Gesetz hinter real in Aethelgard entdeckten Verbundwerkstoffen wie dem *Holz-Eisen-Verbund* oder dem *Wasser-Eisen-Kupfer-Verbundlaminat (Gen 3)*.
3. **Prüfbares thermisches Versagen:** Wird eine organische Komponente ($T_{\max} < 300\text{ °C}$) mit Anteil $f_i \ge 0{,}25$ über $T > 350\text{ °C}$ erhitzt, verbrennt die Mischung (`valid = False`, Härte $\times 0{,}35$, Defekte $+0{,}55$) und falsifiziert automatisch falsche Forscherhypothesen.

---

## 3. Der 8-Phasen-Wissenschaftszyklus, Komponierbare Erfindung und Ökonomische Adoption

Das folgende Flussdiagramm zeigt den gesamten Weg von einem beobachteten Weltbedarf oder einer Anomalie (`WorldNeedSensor`) bis zur physikalischen Validierung, Markteinführung in `CityResourceMarket` und möglicher Veralterung oder Wiederentdeckung:

```mermaid
flowchart TD
    NEED["WorldNeedSensor: Marktknappheit / Werkstattfehler / Klima / Neugier"] --> OBS["1. Beobachtung & 2. Frage (start_investigation)"]
    OBS --> HYP["3. Konkurrierende Hypothesen >= 2 (propose_hypothesis)"]
    HYP --> DES["4. Design & 5. Deterministischer Versuch (run_material_experiment)"]
    DES --> FALS{"Deckt sich Vorhersage mit PhysicalWorldModel?"}
    FALS -->|"Nein -> FALSIFIZIERT"| REV["status='falsified' -> 7. Revision / Eintrag WorldAnomaly"]
    FALS -->|"Ja -> BESTÄTIGT"| MAT["register_discovered_material() -> Neues emergentes MaterialSpec"]
    MAT --> INV["OpenMachineGraphSynthesizer -> propose_and_validate_invention()"]
    INV --> GRAPH{"validate_machine_graph(): Ports, T_max, eff <= 1.0"}
    GRAPH -->|"Abgelehnt"| REV
    GRAPH -->|"Validiert"| DEP["_deploy_technology_to_npc_and_market()"]
    DEP --> MKT["Neues Gut in CityResourceMarket + ExecutableSkill + InheritedDocument"]
    MKT --> REP["6. Replikation & 8. Kommunikation (Nutzer, v1 -> v2 -> v3)"]
```

### 3.1. Kognitives Routing Wissenschaftlicher Aufgaben und Vier Epistemische Stufen

In [`core/science_autonomy.py#L36-L44`](../../../core/science_autonomy.py#L36-L44) legt `SCIENTIFIC_TASK_ROUTING` explizit fest, welche Teilaufgaben an das Schnellmodell, welche an das Primärmodell und welche strikt an den deterministischen Kern geleitet werden:
- **Schnellmodell (`fast` / 2B):** `classify_observation` (`science_classify`), `propose_design_variation` (`science_variation`).
- **Primärmodell (`primary` / 4B+):** `generate_competing_hypotheses` (`science_hypothesis`), `interpret_contradiction` (`science_contradiction`), `design_open_invention` (`science_invention_design`).
- **Deterministische Engine (0 LLM):** `validate_physics_and_limits` (`deterministic_engine`).

Zugleich pflegt jeder NPC einen **abgestuften epistemischen Zustand** je Konzept oder Technologie (`EPISTEMIC_LEVELS`: `heard_of` → `claims_to_know` → `performed_once` → `reproducible_mastery`), sodass ein bloßes Gerücht über eine Hydraulikpresse den Zuhörer niemals magisch in einen Meisterkonstrukteur verwandelt.

### 3.2. Vollständiger Technologie-Lebenszyklus (Reife, Veralterung, Verlust und Wiederentdeckung)

Jede validierte Erfindung wird in einem [`TechnologyRecord`](../../../core/science_invention_engine.py#L143-L171) dokumentiert, das prüfbare Reifestufen durchläuft und direkt an Markt und Generationenkontinuität gekoppelt ist:

```mermaid
stateDiagram-v2
    [*] --> concept: Erstentwurf
    concept --> prototype: Erster Werkstattversuch
    prototype --> validated: validate_machine_graph() PASS
    validated --> reproducible: 1. unabhängige Replikation (replicate_and_adopt)
    reproducible --> industrializable: Mehrere Nutzer + archiviertes Dokument
    industrializable --> diffused: Breite Nutzung + Gut in CityResourceMarket
    diffused --> obsolete: Überholt durch Version v2/v3 (mark_technology_obsolete)
    validated --> lost: Brand / Tod ohne Nachfolger & Archiv (mark_technology_lost)
    diffused --> lost: Institutioneller Kollaps oder Dokumentenverlust
    lost --> rediscovered: Neuer Forscher rekonstruiert Design (rediscover_technology -> evt rediscovery)
    rediscovered --> validated: Wiederaufnahme in Physik- & Marktkatalog
```

Bei Aufruf von [`_deploy_technology_to_npc_and_market()`](../../../core/science_invention_engine.py#L1196-L1251) entfaltet die Erfindung **drei gleichzeitige, greifbare Wirkungen** in der simulierten Welt:
1. Sie registriert ein reales Handelsgut `MarketCommodity(category="tecnologia_emergente")` in [`CityResourceMarket`](../../../core/resource_market.py), dessen Preis sich aus Herstellungskosten sowie lebendem Angebot und Nachfrage berechnet.
2. Sie trägt eine ausführbare Fertigkeit (`ExecutableSkill`) in die `SkillLibrary` des Erfinders ein (und ausschließlich bei jenen, die sie replizieren oder ihre Pläne aktiv studieren).
3. Sie erzeugt ein kausales Ereignis `invention` (`certainty = 0,97`, `sources = ["scientific_trial", "workshop_log"]`) in `WorldHistoryEngine` und erstellt ein physisches Dokument `InheritedDocument`, das von einer Institution für kommende Generationen verwahrt werden kann.

---

## 4. Die 4-Gate-Sandbox-DSL: Weltregeln Erweitern ohne die Physik zu Brechen (`core/world_rules_dsl.py`)

Eine der heikelsten Aufgaben eines offenen Simulators (insbesondere bei jahrhundertelangem Einsatz von LLMs oder experimentellen Agenten) besteht darin, **eine Weiterentwicklung der Weltphysik bei reproduzierbaren Anomalien zuzulassen**, ohne jemals eine Code-Injection-Lücke (`CWE-94` / `CWE-95` [13]) zu öffnen oder Perpetua Mobilia zuzulassen.

[`WorldRuleExtensionEngine`](../../../core/world_rules_dsl.py#L82-L330) realisiert eine **streng typisierte deklarative DSL (null `eval`, null `exec`, null dynamischer Code)** mit genau **drei Domänen** und **festen Wertegrenzen**:
- `material_blend`: `add_thermal_resistance_c ∈ [-400, 900]`, `add_hardness ∈ [-3, 4]`, `add_defect_rate ∈ [-0.25, 0.40]`.
- `energy_conversion` und `process_efficiency`: `efficiency_multiplier ∈ [0.20, 1.35]`, `wear_multiplier ∈ [0.30, 2.50]`.

Jeder Vorschlag [`WorldRuleExtension`](../../../core/world_rules_dsl.py#L61-L79) muss atomar **vier sequenzielle Gates** auf einer isolierten Kopie (`sandbox_physics = copy.deepcopy(science_engine.physics)`) passieren:

```mermaid
sequenceDiagram
    participant NPC as "Forscher (Anomalie)"
    participant DSL as "WorldRuleExtensionEngine"
    participant SBX as "Sandbox copy.deepcopy(PhysicalWorldModel)"
    participant LIVE as "Lebendes PhysicalWorldModel + WorldHistory"

    NPC->>DSL: propose_rule_extension(domain, condition, effect, anomalies, hyps, trials)
    DSL->>DSL: Gate 1 (scientific_justification_gate): >=1 Anomalie + >=2 Hypothesen + >=1 Versuch
    DSL->>DSL: Gate 2 (dsl_whitelist_and_bounds): erlaubte Domäne, gültige Schlüssel, endlich (kein bool/NaN/Inf)
    DSL->>SBX: PhysicalWorldModel klonen + candidate_mod isoliert anwenden
    SBX->>SBX: Gate 3 (Physik-Invarianten): KUMULATIVE Energieerhaltung src.eff * Π(mult_i) <= 1.0 prüfen
    SBX->>SBX: Gate 4 (prior_technologies_regression_gate): ALLE früheren Techs re-validieren
    alt Besteht alle 4 Gates
        DSL->>LIVE: Modifier aktivieren + Version erhöhen (1.0.0 -> 1.1.0) + Ereignis rule_extension
        DSL-->>NPC: success=True, model_version="1.1.0"
    else Scheitert an beliebigem Gate (z. B. 0.88 * 1.166 = 1.026 > 1.0)
        DSL->>DSL: status="rejected" (lebende Welt 100 % unverändert)
        DSL-->>NPC: success=False, errors=["Verletzung der kumulativen Energieerhaltung..."]
    end
```

Besonders hervorzuheben ist die forensische Relevanz der während der Härtung in Block 18 ergänzten **kumulativen Erhaltung** (`M2`, [`core/world_rules_dsl.py#L251-L265`](../../../core/world_rules_dsl.py#L251-L265)): Eine Regel isoliert zu prüfen (`0,88 × 1,08 = 0,950 ≤ 1,0`) genügt nicht, wenn ein Akteur eine zweite identische Regel vorschlägt, die sich multiplikativ auf die erste stapelt ($\eta_{\text{ef}} = 0{,}88 \times 1{,}08 \times 1{,}08 = 1{,}026 > 1{,}0$). Gate 3 akkumuliert das Produkt **aller** aktiven Modifikatoren je Energiequelle und blockiert das Stapeln, noch bevor das lebende Modell berührt wird.

---

## 5. Verifizierte Empirische Ergebnisse

### 5.1. Kontrolliertes 4-Regime-Wissenschaftsexperiment (`science_4_regimes`)

**Abbildung 2** (Panel A) und die folgende Tabelle zeigen die exakten Resultate des 5-tägigen Vergleichsexperiments aus [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`cross_cutting_v2_modules.science_4_regimes`, `passed = True`):

![Vergleich der 4 Wissenschaftsregime, 300-Jahre-Akkumulation und Zwillingswelten-Divergenz](images/v2_03_fig02_comparativa_4_regimenes_y_curva_300a.svg)

*Abbildung 2. Panel A: empirischer Vergleich der 4 Wissenschaftsregime (`control`, `expressive_only`, `scientific_autonomous`, `mixed_society`) mit dem Nachweis, dass rhetorische Ideen ohne Validierung `0` Technologien liefern. Panel B: Akkumulation von Technologien, emergenten Materialien und Marktprodukten von 90 Tagen bis 300 Jahre sowie die verifizierte Divergenz zwischen Zwillingswelten (`seed=2026` vs. `twin_seed=7777`).*

| Versuchsregime (`5 Tage`) | Rhetor. Ideen | Untersuchungen | Hypothesen (`Falsif.`) | Versuche | Validierte Techs (`Validität`) | Emerg. Mat. | Marktprodukte | Nutzer | DSL-Regeln (`Version`) | Kalibrierung |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`control`** *(ohne Wissenschaft)* | `0` | `0` | `0` (`0`) | `0` | `0` (`0 %`) | `0` | `0` | `0` | `0` (`v1.0.0`) | `1,00` |
| **`expressive_only`** *(nur Text)* | **`12`** | `0` | `0` (`0`) | `0` | **`0`** (`0 %`) | **`0`** | **`0`** | `0` | `0` (`v1.0.0`) | `1,00` |
| **`scientific_autonomous`** | `0` | **`8`** | **`16` (`10` = `62,5 %`)** | **`22`** | **`8` (`100 %`)** | **`6`** | **`8`** | **`20`** | **`2` (`v1.2.0`)** | **`1,00`** |
| **`mixed_society`** | `0` | **`10`** | **`20` (`11` = `55,0 %`)** | **`20`** | **`10` (`100 %`)** | **`9`** | **`10`** | **`20`** | **`2` (`v1.2.0`)** | **`1,00`** |

Dieser Kontrast liefert eindeutige empirische Evidenz:
- **`expressive_only` entlarvt das Wissenschaftstheater:** Es generiert `12` plausibel klingende Erfindungsbehauptungen; mangels physikalischer Versuche und Graph-Validierung bleibt der funktionale Beitrag zur Welt (`CityResourceMarket`, `SkillLibrary`, `PhysicalWorldModel`) exakt **`0`**.
- **Echte Falsifikation (`55,0 % – 62,5 %`):** Mehr als die Hälfte der aufgestellten Hypothesen in `scientific_autonomous` (`10/16`) und `mixed_society` (`11/20`) werden **durch die deterministische Physik widerlegt** — ein Beleg dafür, dass die Engine keine garantierten Entdeckungen „verschenkt“.

### 5.2. Audit der Sandbox-DSL und Lebenszyklus Realer Erfindungen (`CS-03` und `CS-04`)

**Abbildung 3** zeigt sowohl das exakte Thermodynamik-Audit der Sandbox-DSL (`dsl_sandbox_audit`) als auch die realen emergenten Technologieprofile aus `CS-03` (Jahr `1225`) sowie den verifizierten Verlust- und Wiederentdeckungszyklus in `CS-04` (Jahr `1325`):

![Thermodynamisches Audit der Sandbox-DSL und Lebenszyklus realer Technologien](images/v2_03_fig03_auditoria_sandbox_dsl_y_ciclo_vida_tech.svg)

*Abbildung 3. Panel A: Live-Prüfung von Gate 3 zur kumulativen Erhaltung in `core/world_rules_dsl.py` (`red_electrica` `0,88 × 1,08 = 0,950` akzeptiert → `v1.1.0`; gestapelt `0,88 × 1,166 = 1,026 > 1,0` ohne Mutation abgelehnt). Panel B: sechs reale emergente Technologien aus `CS-03` (mit Erfindern, Versionen und Nutzern) sowie der Zyklus Erfindung → Verlust → Wiederentdeckung der `Hydraulikpresse von Oakhaven` in `CS-04`.*

### 5.3. 300-Jahre-Akkumulation, Zwillingswelten-Divergenz und Präsenz im Live-LLM-Dialog

Der aufschlussreichste Effekt des offenen komponierbaren Designs zeigt sich im Vergleich **zweier Zwillingswelten** (`CS-05`), die von **derselben Geografie (20 Biome, 162 Orte), denselben anfänglichen Naturgesetzen und denselben 205 NPCs** ausgehen und sich einzig im Zufalls-Seed unterscheiden (`seed=2026` gegenüber `twin_seed=7777`):

![Konzeptillustration zur Technologischen Divergenz in Zwillingswelten — Zwei emergente Technikpfade aus demselben Tal](../images/v2_03_mundos_gemelos_divergencia.jpg)

*Abbildung 4. Visuelle Darstellung der emergenten technologischen Divergenz in Zwillingswelten (`CS-05`): Unter identischen Anfangsgesetzen führen kleine frühe Unterschiede bei Bedarfen, Versuchen und entdeckten Werkstoffen zu völlig unterschiedlichen Technikpfaden (etwa hydraulischer vs. metallurgisch-thermischer Schwerpunkt) mit `94 %` Technologiedivergenz und `100 %` Materialdivergenz nach 100 Jahren.*

| Horizont / Vergleich (`Aethelgard`) | Technologien gesamt | Emergente Materialien | Güter in `CityResourceMarket` | Veralterungen | Verluste / Wiederentdeckungen | Multi-Gesell.-Hybride |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`CS-01` (`90 Tage`, Jahr `1200`)** | `2` | `1` | `2` | `0` | `0` / `0` | `0` |
| **`CS-03` (`25 Jahre`, Jahr `1225`)** | `6` | `5` | `6` | `0` | `0` / `0` | `1` |
| **`CS-04` (`125 Jahre`, Jahr `1325`)** | `38` | `31` | `37` | **`7`** | **`1` / `1`** | `1` |
| **`CS-05` Welt A (`300 Jahre`, `seed=2026`)** | **`85`** (`71` eindeutige Namen) | **`74`** | **`78`** | `2` | `0` / `0` | `1` |
| **`CS-05` Welt B (`300 Jahre`, `twin_seed=7777`)** | **`81` eindeutige Namen** | — | — | — | — | — |
| **Divergenz A vs. B (`300 J.` / `100 J.`)** | **`66` exkl. A · `76` exkl. B · `5` gem.** | **`100 %` Divergenz (100 J.)** | **`94 %` Tech-Divergenz (100 J.)** | — | — | — |

Entscheidend für die kognitive Immersion ist zudem, dass **diese emergenten Technologien und Materialien nicht in internen Tabellen isoliert bleiben**, sondern Gespräch und Gedächtnis der Bewohner im Live-Dual-LLM-Durchlauf (`command-a` + `command-r7b`, übersetzt aus dem spanischen Lauf) durchdringen:
- **Jahr `1200` (`CS-01`, emergenter Live-`NPC↔NPC`-Dialog):** `Valia` entgegnet `Bruno` spontan: *„Ich weiß, Bruno. Ich habe mit der T-5796 geübt, aber das Unwetter hat uns übel mitgespielt.“*
- **Jahr `1225` (`CS-03`, `Aarón`, 1. Generation):** *„…in meinem Beruf schätzen wir heute neue Legierungen umso mehr…“*
- **Jahr `1325` (`CS-04`, `llm_verified`-125-Jahre-Chronik):** *„Im Jahr 1323 entdeckte und validierte Xavi 52 einen neuen Werkstoff, das ‚Wasser-Eisen-Kupfer-Verbundlaminat (Gen 3)‘…“*
- **Jahr `1500` (`CS-05`, `Gael 276`, 3 Jahrhunderte später):** *„Erfindungen sind wie Brot: Jede Generation gibt ihre eigene Note hinzu, doch der Kern bleibt derselbe. Monumente hingegen sind wie Meeressteinzeug…“*

---

## 6. Bekannte Grenzen und Anknüpfung in der Serie v2

1. **Physikalische Abstraktion nullter Ordnung (skalare Materialgrößen):** `PhysicalWorldModel` wertet algebraische Materialgleichungen und Port-Netze in $< 0{,}2\text{ ms}$ aus (was Tausende Versuche über 3 Jahrhunderte auf der CPU ermöglicht), führt jedoch keine Finite-Elemente-Analyse (FEA) oder numerische Strömungsmechanik durch; Ziel ist **kausale Plausibilität, Falsifizierbarkeit und offene Komposition**, nicht industrielles CAD.
2. **Basiskatalog aus 9 primitiven Mechanismen:** Obwohl die rekursive Kombination emergenter Werkstoffe mit 9 Mechanismen über 3 Jahrhunderte `> 80` divergente Technologien erzeugt, würde das Hinzufügen weiterer Grundmechanismen (z. B. optische Linsen, Dampfventile oder Logikschaltungen) den Kombinationsraum weiter vergrößern, ohne den Validator umbauen zu müssen.
3. **Brücke zu `V2-04`, `V2-05` und `V2-06`:**
   - In **[V2-04 (🇪🇸)](../04_simulacion_multiescala_transiciones_y_multi_sociedad.md)** zeigen wir, wie diese Wissenschaftsdynamik auf säkularer Skala läuft (`MultiscaleSimulationEngine`), autonome Epochendeliberation auslöst (`EraTransitionEvaluator`) und Technologien zwischen Nachbargesellschaften ungleicher Entwicklung hybridisiert (`MultiSocietyEngine`).
   - In **[V2-05 (🇪🇸)](../05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** untersuchen wir, wie der Welthistoriker vollständige Technikgeschichten rekonstruiert (`generate_technological_history`) und jedes wissenschaftliche `[evt_...]` mathematisch prüft.

---

## 7. Wissenschaftliche Referenzen, Quellcode und Datensätze

### 7.1. Wissenschaftliche und Technische Literatur

1. **Popper, K. R. (1959).** *The Logic of Scientific Discovery.* Hutchinson / Routledge.
2. **Kuhn, T. S. (1962 / 2012).** *The Structure of Scientific Revolutions* (4. Aufl.). University of Chicago Press.
3. **Lakatos, I. (1978).** *The Methodology of Scientific Research Programmes.* Cambridge University Press. https://doi.org/10.1017/CBO9780511621123
4. **Arthur, W. B. (2009).** *The Nature of Technology: What It Is and How It Evolves.* Free Press / Simon & Schuster.
5. **Basalla, G. (1988).** *The Evolution of Technology.* Cambridge University Press. https://doi.org/10.1017/CBO9781107049864
6. **Kauffman, S. A. (2000).** *Investigations* (Theorie des *Adjacent Possible*). Oxford University Press.
7. **Mokyr, J. (2002).** *The Gifts of Athena: Historical Origins of the Knowledge Economy.* Princeton University Press. https://doi.org/10.2307/j.ctt7sv30
8. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
9. **Lu, C., Lu, C., Lange, R. T., Foerster, J., Clune, J., & Ha, D. (2024).** *The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery.* arXiv:2408.06292. https://arxiv.org/abs/2408.06292
10. **Vezhnevets, A. S., et al. (Google DeepMind, 2023).** *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia.* arXiv:2312.03664. https://arxiv.org/abs/2312.03664
11. **Stanley, K. O., Lehman, J., & Soros, L. (2017).** *Open-Endedness: The Last Grand Challenge You've Never Heard Of.* O'Reilly Media. https://www.oreilly.com/radar/open-endedness-the-last-grand-challenge-youve-never-heard-of/
12. **Hughes, E., Dennis, M., Parker-Holder, J., Behbahani, F., Mavalankar, A., Shi, Y., Schaul, T., & Rocktäschel, T. (Google DeepMind, 2024).** *Open-Endedness is Essential for Artificial Superhuman Intelligence.* ICML 2024 / arXiv:2406.04268. https://arxiv.org/abs/2406.04268
13. **MITRE Corporation (2024–2026).** *CWE-94 / CWE-95: Improper Control of Generation of Code ('Code Injection' / 'Eval Injection').* https://cwe.mitre.org/data/definitions/95.html
14. **Henrich, J. (2004).** *Demography and Cultural Evolution: How Adaptive Cultural Processes Can Produce Maladaptive Losses — The Tasmanian Case.* American Antiquity, 69(2), 197–214. https://doi.org/10.2307/4128416
15. **Schmidhuber, J. (2010).** *Formal Theory of Creativity, Fun, and Intrinsic Motivation (1990–2010).* IEEE Transactions on Autonomous Mental Development, 2(3), 230–247. https://doi.org/10.1109/TAMD.2010.2056368
16. **Fowler, M. (2010).** *Domain-Specific Languages.* Addison-Wesley Professional.
17. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
18. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691

### 7.2. Direkte Rückverfolgbarkeit zu Quellcode, Tests und Datensätzen des Labors

- **Wissenschaftsengine & Deterministische 3-Schichten-Physik:** [`core/science_invention_engine.py`](../../../core/science_invention_engine.py) (`MaterialSpec`, `EnergySourceSpec`, `MechanismSpec`, `ExperimentTrial`, `HypothesisRecord`, `ScientificInvestigation`, `TechnologyRecord`, `PhysicalWorldModel`, `evaluate_material_blend`, `validate_machine_graph`, `ScienceAndInventionEngine`, `mark_technology_obsolete`, `mark_technology_lost`, `rediscover_technology`, `_deploy_technology_to_npc_and_market`).
- **Offene Synthese ohne Obergrenze & Autonomer Treiber:** [`core/open_invention_generator.py`](../../../core/open_invention_generator.py) (`WorldNeedSensor`, `OpenMaterialSynthesizer`, `OpenMachineGraphSynthesizer`, `OpenProcessInnovator`) und [`core/science_autonomy.py`](../../../core/science_autonomy.py) (`ScienceAutonomyDriver`, `SCIENTIFIC_TASK_ROUTING`).
- **4-Gate-Sandbox-DSL & Kumulative Erhaltung:** [`core/world_rules_dsl.py`](../../../core/world_rules_dsl.py) (`ALLOWED_RULE_DOMAINS`, `ALLOWED_EFFECT_KEYS`, `WorldAnomaly`, `WorldRuleExtension`, `WorldRuleExtensionEngine.sandbox_validate_and_activate`).
- **Ökonomische Integration, Fertigkeiten & REST-Routen:** [`core/resource_market.py`](../../../core/resource_market.py), [`memory/skill_library.py`](../../../memory/skill_library.py), [`core/api_routes.py`](../../../core/api_routes.py) (`GET /api/v2/science`, `/api/v2/rules`, `POST /api/v2/science/investigate`, `/api/v2/science/invent`, `/api/v2/science/process`, `/api/v2/rules/propose`).
- **Experimentalsuiten & Offizieller Empirischer Datensatz:** [`experiments/v2_experiments.py`](../../../experiments/v2_experiments.py) (`V2ComparativeExperimentSuite.run_four_regime_science_comparison`), [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) und [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Automatisierte Testsuiten:** [`tests/test_bloque3_science_invention.py`](../../../tests/test_bloque3_science_invention.py), [`tests/test_bloque4_multiscale_rules.py`](../../../tests/test_bloque4_multiscale_rules.py), [`tests/test_bloque5_open_autonomy.py`](../../../tests/test_bloque5_open_autonomy.py), [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py).
- **Verwandte Artikel:** [Artikel V2-01 — Universelle Multi-Epochen-Engine](01_motor_multiepoca_y_topologia_declarativa.md) · [Artikel V2-02 — Kausale Geschichte & Generationenkontinuität](02_historia_causal_percepciones_y_continuidad_generacional.md).

---

[⬅️ V2-02: Kausale Geschichte & 7-Schichten-Kontinuität](02_historia_causal_percepciones_y_continuidad_generacional.md) · [🏠 Index Serie V2](README.md) · [▶️ V2-04: Multiskala & Multi-Gesellschaften (🇪🇸)](../04_simulacion_multiescala_transiciones_y_multi_sociedad.md) · [⏳ Langzeitstudien (🇪🇸)](../estudios_longitudinales/README.md) · [📚 Haupt-README](../../../README.de.md)
