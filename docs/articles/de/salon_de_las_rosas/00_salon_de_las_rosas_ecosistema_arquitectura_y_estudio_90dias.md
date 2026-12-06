# Artikel 00 · Der Salon der Rosen (`casa_meretrices`): Nächtliches Ökosystem, 8-Schicht-*Cognitive-Seeding* und Gepaarte Experimentelle 90-Tage-Studie

> ⬅️ [Subserien-Index](README.md) · 📚 [Hauptserie](../README.md) · 🌐 **Sprache / Language:** [🇪🇸 Español](../../salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [🇬🇧 English](../../en/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [🇫🇷 Français](../../fr/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · 🇩🇪 **Deutsch**

**Autorenschaft:** Forschungsteam *NPC Cognitive Lab (Aethelgard v40)*  
**Subserie:** Erweiterte Fallstudien · Der Salon der Rosen (`00/05` · Raum-Masterstudie)  
**Empirische Daten:** [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) [10] · **Seed:** `seed=42` · **Horizont:** `90` Tage (`8.640` Ticks × 2 Zweige) · **Population:** `205` NPCs  
**Live evaluierte lokale Modelle:** `google/gemma-4-e2b` (`Q4_K_M`, primär) + `lfm3-1.7b` (`Q8_0`, schnell) über LM Studio (`http://localhost:1234/v1`)

![Redaktionelles Titelbild: Der Salon der Rosen — Nächtliche Architektur und kognitive Multiagenten-Konstellation](../../salon_de_las_rosas/images/salon_00_portada_salon_de_las_rosas.png)

> **Executive Summary.** In der Kernreihe ([Artikel 01–06](../README.md)) haben wir nachgewiesen, dass ein entkoppelter 6-modaler Gedächtniskortex persistente Welten mit 205 Agenten über ganze Jahreszeiten hinweg stabil tragen kann. In dieser Masterstudie steigen wir von der makroskopischen Zivilisationsebene hinab in ein **konkretes mikrosoziologisches Labor**: einen einzigen nächtlichen Raum in Oakhaven — **Der Salon der Rosen (`casa_meretrices`)** — und seine **fünf ständigen Bewohnerinnen** (`Madame Margot`, `Rosalía`, `Celina`, `Viviana` und `Mirabel`). Durch die formale Injektion von **8-schichtigen *Cognitive-Seeding*-Profilen** ([`memory/cognitive_seeding.py`](../../../../memory/cognitive_seeding.py#L342-L862)) und eine kontrollierte gepaarte Simulation über **90 Tage (`8.640` Ticks)** gegenüber 9 hydrierten Gegenspielern und Verbündeten (`Silas`, `Julian`, `Dorian`, `Bruno`, `Garret`, `Valia`, `Sylvia`, `Lyra` und `Elena`) dokumentieren wir fünf bemerkenswerte empirische Phänomene sowie vier reale Architekturanomalien ohne Schönfärberei:
>
> 1. **Semantische Live-Genauigkeit von `15/15` (`100,0 %`) vs. `4/15` (`26,7 %`)** an Tag 90 in `google/gemma-4-e2b` gegenüber *Full-History 4K Stuffing* (`1.331,5` vs. `4.934,7` Prompt-Tokens, **`-73,0 %`**; `11,63 s` vs. `23,21 s` mittlere Latenz, **`2,0×` schneller**; `0` Halluzinationen gegenüber `3` Halluzinationen, `2` Echo-Falschpositiven und `3` Kontextkontaminations-Schleifen in Basis 4K).
> 2. **Unskriptete emergente Verhaltensdivergenz von `Celina`:** Während ihre vier Schwestern den Nachtkern aufrechterhielten und **`577,93–588,36 MP`** ansammelten, verwandelte das Zusammenspiel zwischen narrativen Attraktoren (`INVESTIGATE_ATTRACTOR: 5.424` Ticks) und Celinas Sehnsüchten sie spontan in eine **Wandergesandte** (`85,22 %` in `taberna_el_roble`, `7,88 %` am `embarcadero_puerto`, `2,36 %` in `almacenes_aduaneros`), was ihren Saldo auf **`25,21 MP`** reduzierte, ihre Erfassung bi-temporaler Fakten jedoch verdreifachte (**`61`** gegenüber `20–26`) und unerwartete Allianzen schmiedete (`Lyra +0,900 close_friend`, `Julian +0,360 friend`).
> 3. **Nachvollziehbare legislative Polarisierung in der Gemeindeversammlung an Tag 45 (`T-4325`):** Der von `Madame Margot` eingebrachte Steuersenkungsantrag wurde mit **`11 JA / 2 NEIN / 1 ENTHALTUNG` angenommen** und vereinte alle 5 Damen und Handwerker geschlossen gegen das Nein-Votum von `Silas` (`-0,32`, `enemy`) und `Julian` (`-0,32`, `rival`) sowie die vorsichtige Enthaltung von `Dorian` (`0,00`).
> 4. **Emergente kulturelle Bestäubung von Voyager-Skills (`1 → 6..9` Künste pro Bewohnerin):** Ausgehend von einem einzigen geseedeten Skill pro Figur erzeugten soziale Diffusion und formale Mentorschaften `38` aktive Skill-Instanzen im Salon, einschließlich kultureller Übertragung über **zwei Sprünge** (`Rosalía → Mirabel → Madame Margot` im *Königsschnitt 21*).
> 5. **Ehrliches Audit von 4 realen Engpässen des v40-Simulators:** Über-Auslösung von `FastDecisionGate` in `4/16` Gesprächszügen, asymptotische `PAD`-Sättigung hin zu `(1,00; 0,09; 1,00)`, Ausbleiben spontanen Außenverkehrs in `casa_meretrices` (`0` unskriptete Besucher wegen First-Match-Routing von `HOBBY_SPOT_KEYWORDS` und `SEEK_SHELTER` auf `taberna_el_roble`) sowie Rollendrift im `/say` an Tag 60 nach dem Erlernen der Laute per sozialer Diffusion.

---

## Inhaltsverzeichnis

1. [Wissenschaftliche Motivation: Von der Anonymen Population zur Tiefen Geseedeten Identität](#1-wissenschaftliche-motivation-von-der-anonymen-population-zur-tiefen-geseedeten-identität)
2. [Architekturtopologie des Salons der Rosen (`casa_meretrices`)](#2-architekturtopologie-des-salons-der-rosen-casa_meretrices)
3. [8-Schicht-*Cognitive-Seeding*-Protokoll für die 5 Bewohnerinnen](#3-8-schicht-cognitive-seeding-protokoll-für-die-5-bewohnerinnen)
4. [Gepaartes 90-Tage-Experimentdesign (`8.640` Ticks)](#4-gepaartes-90-tage-experimentdesign-8640-ticks)
5. [Nächtliche Zirkadiane Dynamik und Emergente Raumdivergenz](#5-nächtliche-zirkadiane-dynamik-und-emergente-raumdivergenz)
6. [Autonomie GOAP + D2A + HTN: Das Verankerte Quartett gegenüber Celina der Wandergesandten](#6-autonomie-goap--d2a--htn-das-verankerte-quartett-gegenüber-celina-der-wandergesandten)
7. [Ökonomie in Silbermünzen (MP), Episodisches Gedächtnis und Bi-Temporale Fakten](#7-ökonomie-in-silbermünzen-mp-episodisches-gedächtnis-und-bi-temporale-fakten)
8. [Governance an Tag 45, Soziale Bindungen und Kulturelle Voyager-Diffusion](#8-governance-an-tag-45-soziale-bindungen-und-kulturelle-voyager-diffusion)
9. [Heuristischer Motor vs. Lokaler Dual-LLM-Router: Pragmatische Metriken und Transkripte](#9-heuristischer-motor-vs-lokaler-dual-llm-router-pragmatische-metriken-und-transkripte)
10. [Längsschnitt-Audit Tag 90 (15 Sonden in `google/gemma-4-e2b`): Kortex v40 vs. Basis 4K](#10-längsschnitt-audit-tag-90-15-sonden-in-googlegemma-4-e2b-kortex-v40-vs-basis-4k)
11. [Ehrliche Diagnose von 4 Realen Architekturanomalien (v41-Roadmap)](#11-ehrliche-diagnose-von-4-realen-architekturanomalien-v41-roadmap)
12. [Leseleitfaden für die 5 Einzeldossiers und Reproduzierbarkeit](#12-leseleitfaden-für-die-5-einzeldossiers-und-reproduzierbarkeit)
13. [Literaturverzeichnis](#13-literaturverzeichnis)

---

## 1. Wissenschaftliche Motivation: Von der Anonymen Population zur Tiefen Geseedeten Identität

Eine der klassischen Grenzen LLM-basierter Multiagenten-Simulationen — etwa *Smallville* [1] oder *Project Sid* [2] — ist die sogenannte **Kaltstart-Verflachung (*cold-start flattening*)**: Beginnen Agenten eine Simulation lediglich mit zwei biografischen Sätzen im *System Prompt*, konvergieren ihre Längsschnitt-Trajektorien rasch zu generischen Archetypen höflicher Assistenten, die weder bestehende politische Spannungen noch geteilte private Codes, strenge Handwerksregeln oder asymmetrische Grollbeziehungen gegenüber rivalisierenden Fraktionen aufrechterhalten können [3].

Um diese Hypothese in **Aethelgard v40** streng zu prüfen, formulieren wir eine konkrete experimentelle Leitfrage:

> **Forschungsfrage ($H_1$):** *Was geschieht, wenn wir die fünf Bewohnerinnen ein und desselben nächtlichen Raums ab Tick 0 über **8-schichtiges Cognitive Seeding** mit einer dichten, kohärenten und vernetzten Vorgeschichte ausstatten (Kernidentität, bi-temporale Fakten, Gründungsepisoden, System-2-Reflexionen, prozedurale Voyager-Skills, Entitätsgraph, kalibrierter affektiver PAD-Vektor und `SocialBondsEngine`-Bindungen) und die 205-Agenten-Simulation eine gesamte 90-Tage-Saison (`8.640` Ticks) autonom weiterlaufen lassen?*

Der narrative und architektonische Ausgangspunkt knüpft an die ursprüngliche Chronik von **Rosalía** an (ehemalige Falschspielerin aus Bahiagris, verfolgt vom Bankier `Silas Beaumont`, nachdem sie sich weigerte, die Handwerker `Bruno` und `Garret` mit gefälschten `150-MP`-Schuldscheinen zu betrügen), kanonisch erweitert auf die gesamte Schwesternschaft von **`casa_meretrices`** (*Der Salon der Rosen*): `Madame Margot`, `Rosalía`, `Celina`, `Viviana` und `Mirabel`. Das gesamte Ökosystem verwendet strikt die offizielle Währung Aethelgards — **Silbermünzen (`MP`)** — und ist dauerhaft in [`memory/cognitive_seeding.py`](../../../../memory/cognitive_seeding.py#L342-L862) integriert, sodass jeder Forschende oder Nutzer des Web-Observatoriums es mit einem einzigen Befehl aufrufen oder replizieren kann.

---

## 2. Architekturtopologie des Salons der Rosen (`casa_meretrices`)

Im Gebietskatalog von Aethelgard (`data/world_catalog_locations.json`, Region `valle`) bildet der Salon der Rosen ein **biphasisches Mikro-Ökosystem im Nachtbetrieb** (`shift_type = "nocturnal"`), bestehend aus zwei gekoppelten Knoten im Raumgraphen und diplomatisch verbunden mit vier wirtschaftlichen und kulturellen Machtzentren Oakhavens und der Küste von Bahiagris:

1. **Öffentlicher Nachtraum (`casa_meretrices`):** *Haus der Kurtisanen (Salon der Rosen)*, Raumtyp `commercial`, Kapazität für `14` gleichzeitige Gäste, geführt von `Madame Margot`. Beherbergt die Damastdivane, den grünen Filztisch für den *Königsschnitt (21)*, den Winkel für rhetorische Konversation, das akustische Podium der siebensaitigen Laute und den zeremoniellen Jasmintee-Tisch.
2. **Privater Tagesruhebereich (`habitaciones_meretrices`):** *Privatgemächer der Damen*, Raumtyp `residential`, in dem die fünf Bewohnerinnen ihr invertiertes zirkadianes Schlaffenster (`06:00–13:59`, gesteuert in [`core/autonomous_simulation.py`](../../../../core/autonomous_simulation.py#L832-L843)) sowie die synaptische *Dreaming*-Konsolidierung vollziehen.

```mermaid
flowchart LR
    subgraph SALON["Der Salon der Rosen · Nachtregime (17:00–05:59)"]
        direction TB
        MM["Madame Margot (49)<br/>Regentin · Diplomatie<br/>PAD0=(0.35, 0.45, 0.88)"]
        RO["Rosalía (29)<br/>Karten · Königsschnitt 21<br/>PAD0=(0.25, 0.55, 0.70)"]
        CE["Celina (26)<br/>Konversation · Rhetorik<br/>PAD0=(0.55, 0.50, 0.65)"]
        VI["Viviana (24)<br/>Laute · Akustikschild<br/>PAD0=(0.60, 0.58, 0.55)"]
        MI["Mirabel (22)<br/>Jasmintee · Vertraulichkeiten<br/>PAD0=(0.52, 0.45, 0.53)"]
        MM --- RO
        MM --- CE
        MM --- VI
        MM --- MI
        RO --- CE
        RO --- VI
        RO --- MI
    end

    subgraph VALLE["Zunftverbündete & Gelehrte (Oakhaven)"]
        BR["Bruno (56 · Bäcker)<br/>Vor 150-MP-Schuldschein gerettet"]
        GA["Garret (41 · Steinmetz)<br/>Peña Gris · Vor 150 MP gerettet"]
        VA["Valia (47 · Wirtin)<br/>Taberna El Roble"]
        SY["Sylvia (38 · Winzerin)<br/>Direktlieferung Pflaumenlikör"]
        LY["Lyra (Spielmännin)<br/>Duette mit Viviana & Celina"]
        EL["Elena (Apothekerin)<br/>Jasmin-Melissen-Rezeptur"]
    end

    subgraph BEAUMONT["Rivalisierender Handelsblock (Bahiagris / Handelskammer)"]
        SI["Silas Beaumont (52)<br/>Bankier · 150-MP-Schuldscheine<br/>enemy (-0.72 / -0.85)"]
        JU["Julian Beaumont (45)<br/>Zollschätzer · 28-MP-Zoll<br/>rival (-0.55 / -0.65)"]
        DO["Dorian Beaumont (33)<br/>Schreiber · Verzerrte Akten<br/>rival (-0.45)"]
    end

    SALON ==>|"Zunftpakt & Versorgung"| VALLE
    BEAUMONT -.->|"Zolldruck & Verfolgung"| SALON
    RO -.->|"Beweise aus Peña Gris"| BEAUMONT
    CE -.->|"Wandersondierung (El Roble / Hafen)"| VALLE
    CE -.->|"Hafenbeobachtung"| BEAUMONT
```

### Tabelle 1 · Katalog-Basisprofil vs. Geseedeter Zustand (Tag 0) der 5 Bewohnerinnen

| Bewohnerin | Alter | Kanonische Rolle | Offizielles Preset (`cognitive_seeding.py`) | Katalog-PAD | Geseedeter PAD T0 (`P, A, D`) | Startsaldo (MP) | Geseedeter Voyager-Skill (`Meisterschaft T0`) | Link zum Dossier |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Madame Margot** | 49 | Madame und Regentin des Salons | [`salon_madame_margot`](../../../../memory/cognitive_seeding.py#L342-L443) | `(0,40; 0,35; 0,70)` | `(0,35; 0,45; 0,88)` | `85,0 MP` | `protocolo_diplomatico_salon` (`0,92`) | [Artikel 01](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) |
| **Rosalía** | 29 | Dame der Karten und Trinksprüche | [`salon_rosalia_naipes`](../../../../memory/cognitive_seeding.py#L445-L553) | `(0,45; 0,55; 0,55)` | `(0,25; 0,55; 0,70)` | `60,0 MP` | `partida_naipes_alta_mesa` (`0,88`) | [Artikel 02](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) |
| **Celina** | 26 | Dame der Konversation und Galanterie | [`salon_celina_galanteria`](../../../../memory/cognitive_seeding.py#L555-L653) | `(0,50; 0,45; 0,50)` | `(0,55; 0,50; 0,65)` | `42,0 MP` | `tertulia_retorica_galante` (`0,86`) | [Artikel 03](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) |
| **Viviana** | 24 | Sängerin und Dame der Laute | [`salon_viviana_laud`](../../../../memory/cognitive_seeding.py#L655-L753) | `(0,55; 0,50; 0,45)` | `(0,60; 0,58; 0,55)` | `38,0 MP` | `balada_laud_sincronia_acustica` (`0,87`) | [Artikel 04](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) |
| **Mirabel** | 22 | Dame des Tanzes und der Vertraulichkeiten | [`salon_mirabel_confidencias`](../../../../memory/cognitive_seeding.py#L755-L853) | `(0,50; 0,40; 0,45)` | `(0,52; 0,45; 0,53)` | `32,0 MP` | `ritual_te_jazmin_confidencias` (`0,84`) | [Artikel 05](05_mirabel_danza_confidencias_y_cronica_90dias.md) |

---

## 3. 8-Schicht-*Cognitive-Seeding*-Protokoll für die 5 Bewohnerinnen

Im Unterschied zu statischem *Prompt Engineering* — bei dem die gesamte Biografie in einer flüchtigen Zeichenkette liegt, die vergessen oder überschrieben werden kann — hydriert [`CognitiveSeedingEngine.apply_salon_de_las_rosas_seeding()`](../../../../memory/cognitive_seeding.py#L1151-L1212) die fünf vollständigen `DualSystemNPC`-Instanzen und befüllt strukturiert **acht persistente Subsysteme** (verifiziert in SQLite WAL durch [`tests/test_salon_de_las_rosas_seeding.py`](../../../../tests/test_salon_de_las_rosas_seeding.py)):

```mermaid
flowchart TB
    P["Kanonisches SeedingPreset<br/>(memory/cognitive_seeding.py)"] --> C1["Schicht 1 · Core Memory (MemGPT)<br/>persona / human / scratchpad"]
    P --> C2["Schicht 2 · Gründungsepisoden<br/>3 Erlebnisse verankert in T=-100"]
    P --> C3["Schicht 3 · System-2-Reflexionen<br/>2 Lebensaxiome in T=-50"]
    P --> C4["Schicht 4 · Bi-Temporale Fakten<br/>3–4 strukturierte Fakten in T=-80"]
    P --> C5["Schicht 5 · SkillLibrary (Voyager)<br/>1 ausführbarer Skill (0.84–0.92)"]
    P --> C6["Schicht 6 · Entitätsgraph<br/>5–9 Kanten ALLIED/HOSTILE/SUSPECTS"]
    P --> C7["Schicht 7 · Affektive PAD-Kalibrierung<br/>Δ(P,A,D) + autonomy_unlocked=True"]
    P --> C8["Schicht 8 · SocialBondsEngine<br/>10 close_friend-Bindungen (+0.78)<br/>+ 5 Beaumont-Rivalitäten/-Feindschaften"]
    C1 & C2 & C3 & C4 & C5 & C6 & C7 & C8 --> WAL["SQLite-WAL-Persistenz<br/>+ RRF-Briefing < 400 Tokens"]
```

Konkret seedet Schicht 8 zu Beginn einen geschlossenen Schwesternschaftsblock (**10 Intra-Salon-Paare `close_friend`** mit `affinity = +0,780`, `trust = 1,000`, `respect = 1,000`) zusammen mit den fünf dokumentierten Spannungen gegen die Handelskammer von Bahiagris:

- `Madame Margot ↔ Silas`: `enemy` (`affinity = -0,720`), `Madame Margot ↔ Julian`: `rival` (`-0,550`).
- `Rosalía ↔ Silas`: `enemy` (`affinity = -0,850`), `Rosalía ↔ Julian`: `rival` (`-0,650`).
- `Celina ↔ Dorian`: `rival` (`affinity = -0,450`).
- **Affektive Kalibrierung und Lernen:** Der initiale Affektvektor entspricht dem *Pleasure–Arousal–Dominance*-Raum [8] mit `autonomy_unlocked = True`, ergänzt über die Saison hinweg durch den Erfahrungslern-Motor *ExpeL* [9].

Zusätzlich wird an Tick 5 in beiden Versuchszweigen ein gemeinsames kommerzielles bi-temporales Faktum bei allen fünf Bewohnerinnen eingetragen (`Arancel Portuario Beaumont · tarifa_vigente = "12 MP por barrica"`), das an Tag 30 (`T-2885`) auf `"28 MP por barrica"` mutiert wird — so lässt sich **widerspruchsfreie bi-temporale `as_of`-Abfrage** nach 90 Tagen prüfen [4].

---

## 4. Gepaartes 90-Tage-Experimentdesign (`8.640` Ticks)

Das Experiment läuft über [`experiments/salon_de_las_rosas_90d_eval.py`](../../../../experiments/salon_de_las_rosas_90d_eval.py#L497) nach einem **gepaarten Zwillingswelten-Design** mit strikter Zufallskontrolle (`random.seed(42)`), identischer Population (`205` NPCs), auf `casa_meretrices` fixiertem `CogLOD Tier 1`-Fokus und `14` ab Tag 0 vollständig hydrierten Agenten (die 5 Bewohnerinnen + 9 Gegenspieler/Verbündete aus Tal und Küste):

- **Zweig A (`Sin_LLM_Local` — Heuristische Kontrolle):** deterministischer kognitiver Motor (pragmatische Vorlagen, thematisches *Dreaming* und induktive Synthese auf CPU, ohne HTTP-Aufrufe an LM Studio). Reale Laufzeit: **`140,95 s`** (`86,49 s` Hintergrundsimulation; `10,01 ms/Tick`).
- **Zweig B (`Con_LLM_Local_Dual` — Lokaler Dual-Router LM Studio):** identischer Hintergrundmotor (`41,93 s`; `4,85 ms/Tick` in diesem Lauf) mit expliziter Aktivierung des Dual-Routers (`google/gemma-4-e2b` primär + `lfm3-1.7b` schnell) an den **7 zweiwöchentlichen Meilensteinen** (`T1, T15, T30, T45, T60, T75, T90`) sowie im abschließenden **Live-Audit über 15 Sonden** (`30` direkte Gemma-4-Inferenzen). Gesamtlaufzeit: **`1.095,83 s`** (`18 min 16 s`).

### Tabelle 2 · Zeitplan der in Beiden Zweigen Ausgeführten Zweiwöchentlichen Meilensteine

| Tag | Tick | Tal-Wetter | Kanonische Szene / Ereignis in `casa_meretrices` | Beanspruchte Kognitive Module |
| :---: | :---: | :--- | :--- | :--- |
| **T1** | `T-101` | Orkanwind | Gala-Empfang (`/say` `Aventurero`) + *Königsschnitt-21*-Duell mit `Rosalía` (`18` Punkte, *Hand des Fremden*) | `FastDecisionGate`, `/whisper` Primär, `ExpeL` (Margot), `Dreaming` (Rosalía) |
| **T15** | `T-1445` | Dichter Nebel | Einschüchterung von `Rosalía` durch `Julian` (Reputation `insult_disrespect`) + Versöhnung mit Jasmintee (`Mirabel`) | Ethische Grenze + ToM, `FastDecisionGate`, `NPC↔NPC` (Margot–Rosalía), `ExpeL` (Mirabel), `Dreaming` (Margot) |
| **T30** | `T-2885` | Feiner Regen | **Bi-temporale Mutation:** Zollerhöhung `12 → 28 MP/Fass` + Konversation `/say` & `/whisper` mit `Celina` | `BiTemporalStore`, `/say` + `/whisper`, `NPC↔NPC` (Rosalía–Celina), **`System 2` (Rosalía)**, `ExpeL` + `Dreaming` (Celina) |
| **T45** | `T-4325` | Teilw. Bewölkt | **Gemeindeversammlung** einberufen von `Madame Margot` (`LOWER_TAXES`) + namentliche Abstimmung der `14` hydrierten Agenten | `GovernanceEngine` + `SocialBondsEngine`-Bias, `/whisper` (Margot, Viviana), `NPC↔NPC` (Margot–Celina), `ExpeL` (Rosalía), `Dreaming` (Viviana) |
| **T60** | `T-5765` | Sonnig | Ehrenverteidigung des Salons durch `Aventurero` + Bitte um akustischen Moll-Schild (`/say` an `Viviana`) + Vertraulichkeit der `150 MP` (`Rosalía`) | `SocialReputationEngine`, `ConversationalArbiter`, `/whisper` (Rosalía), `NPC↔NPC` (Viviana–Mirabel), `ExpeL` (Viviana), `Dreaming` (Mirabel) |
| **T75** | `T-7205` | Orkanwind | Abschiedsvertrauen mit `Mirabel` + **explizite soziale Diffusion** in `casa_meretrices` (`Viviana → Margot`) | `SocialKnowledgeDiffusionEngine`, `/whisper` (Mirabel), `NPC↔NPC` (Viviana–Rosalía), **`System 2` (Margot)**, `ExpeL` (Margot), `Dreaming` (Rosalía) |
| **T90** | `T-8645` | Feiner Regen | Quartalsbilanz `/whisper` mit **jeder der 5 Damen** + **15-Sonden-Audit** (deterministisch 4K/8K + 30 Live-Inferenzen Gemma 4) | `VanguardCognitiveCortex` 5-Kanal-RRF vs. `FullHistoryStuffingBaseline` 4K/8K |

---

## 5. Nächtliche Zirkadiane Dynamik und Emergente Raumdivergenz

Ein erster ökologischer Validitätstest besteht darin zu prüfen, ob der zirkadiane Motor ([`core/autonomous_simulation.py`](../../../../core/autonomous_simulation.py#L832-L843)) über volle 90 Tage ein **echtes invertiertes Nachtregime** ohne Desynchronisation aufrechterhält und wie dieser Rhythmus mit Klimafaktoren und narrativen Attraktoren des Tals interagiert.

![Nächtlicher zirkadianer Rhythmus und Raumverteilung der 5 Bewohnerinnen](images/salon_00_fig01_circadiano_ocupacion_24h.svg)

Die stündliche Durchschnittsbelegung von `casa_meretrices` über `8.640` Ticks zeigt eine kristallklare zirkadiane Signatur:

- **Absolutes Tagesruhefenster (`08:00–13:59`):** mittlere Belegung von **`0,00` Bewohnerinnen** (`0,26` um `06:00` und `0,01` um `07:00` beim Übergang in `habitaciones_meretrices`). Keine Bewohnerin bleibt fehlerhaft im Morgendienst.
- **Nachmittagsübergang (`14:00–16:59`):** Teilaktivität (`0,83` um `14:00`, `0,35` um `15:00`, `1,16` um `16:00`), während die Damen zwischen Hobbys, kurzen Gängen zu `plaza_valle` oder `academia_gramatica` und Salonvorbereitungen wechseln.
- **Nächtliches Dienstplateau (`17:00–05:59`):** anhaltende Belegung zwischen **`2,02` und `2,69` Bewohnerinnen**, mit Höchstwerten um **`18:00` (`2,69`)**, **`20:00` (`2,67`)** und **`19:00` (`2,66`)**.

Warum liegt das Nachtplateau bei rund `2,69` von `5` Bewohnerinnen statt nahe `4,5`? Die rechte Grafik liefert die transparente empirische Antwort über zwei reale Simulatormechanismen:

1. **Schwerwetter-Zuflucht (`SEEK_SHELTER`):** Bei Orkanwinden, Schnee und Stürmen der Saison verbrachten `Madame Margot`, `Rosalía`, `Viviana` und `Mirabel` zwischen **`44,26 %` und `44,56 %`** der Gesamtticks in `taberna_el_roble` (der kanonischen Zuflucht des Bioms `valle`) und teilten den Rest zwischen `casa_meretrices` (`31,03 %–36,04 %`) und `habitaciones_meretrices` (`19,12 %–19,34 %`) auf.
2. **Die große emergente Divergenz von `Celina`:** Während ihre vier Schwestern nahezu Zwillingsprofile beibehielten, verbrachte `Celina` lediglich **`1,81 %`** der Ticks in `casa_meretrices` und **`1,25 %`** in `habitaciones_meretrices` und verlagerte ihren Lebensschwerpunkt auf **`taberna_el_roble` (`85,22 %`)**, **`embarcadero_puerto` (`7,88 %`)** und **`almacenes_aduaneros` (`2,36 %`)** — genau die Logistikknoten des Beaumont-Clans.

---

## 6. Autonomie GOAP + D2A + HTN: Das Verankerte Quartett gegenüber Celina der Wandergesandten

Der Nutzenplaner `UtilityGOAPPlanner` ([`core/autonomy_engine.py`](../../../../core/autonomy_engine.py#L53)) bewertet in jedem Tick neun konkurrierende Ziele, gespeist von den homöostatischen Antrieben *Desire-Driven Autonomy* (D2A [5]) und der individuellen Psyche. Abbildung 2 schlüsselt alle `8.640` Ticks nach Bewohnerin auf.

![Autonome Zuweisung von GOAP+D2A-Zielen über 90 Tage](images/salon_00_fig02_goap_y_divergencia_celina.svg)

### Tabelle 3 · Exakte Aufschlüsselung der GOAP-Ziele (`8.640` Ticks) und Emergente Autonome HTN-Pläne

| Bewohnerin | `SEEK_SHELTER` | `WORK_CRAFT` | `REST_AT_HOME` | `INVESTIGATE_ATTRACTOR` | `PURSUE_ASPIRATION` | `PURSUE_HOBBY` | `SOCIALIZE_LEISURE` | `EXECUTE_HTN_STEP` | `STUDY` | Beobachteter emergenter HTN-Plan |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Madame Margot** | `3.246` (`37,6%`) | `2.755` (`31,9%`) | `1.735` (`20,1%`) | `0` | `363` (`4,2%`) | `246` (`2,8%`) | `224` (`2,6%`) | `71` (`0,8%`) | `0` | *Den Salon zu einer Zuflucht von Distinktion und gehobener Konversation machen* |
| **Rosalía** | `3.264` (`37,8%`) | `2.740` (`31,7%`) | `1.716` (`19,9%`) | `0` | `384` (`4,4%`) | `244` (`2,8%`) | `223` (`2,6%`) | `69` (`0,8%`) | `0` | *Die fremden Falschspieler entthronen und das Erbe sichern* |
| **Celina** | `2.011` (`23,3%`) | **`164` (`1,9%`)** | **`136` (`1,6%`)** | **`5.424` (`62,8%`)** | **`718` (`8,3%`)** | `69` (`0,8%`) | `48` (`0,6%`) | `69` (`0,8%`) | **`1`** | *Unvergessliche Gedichte und Balladen inspirieren und Freiheit bewahren* |
| **Viviana** | `3.267` (`37,8%`) | `2.739` (`31,7%`) | `1.716` (`19,9%`) | `0` | `394` (`4,6%`) | `252` (`2,9%`) | `203` (`2,3%`) | `69` (`0,8%`) | `0` | *Im großen Festsaal des Königreichs begleitet auftreten…* |
| **Mirabel** | `3.264` (`37,8%`) | `2.744` (`31,8%`) | `1.716` (`19,9%`) | `0` | `369` (`4,3%`) | `256` (`3,0%`) | `222` (`2,6%`) | `69` (`0,8%`) | `0` | *Die Geheimnisse aller Höfe lernen und eines Tages eröffnen…* |

**Was löste Celinas radikale Bifurkation aus?** Kein für sie geschriebenes *if/else*. Ihre geseedete Psyche und existenzielle Sehnsucht enthielten das Stichwort *„libertad“* (Freiheit), das in [`UtilityGOAPPlanner.resolve_aspiration_location()`](../../../../core/autonomy_engine.py#L95-L99) die Route nach **`embarcadero_puerto`** und **`plaza_mercaderes`** aktiviert (`PURSUE_ASPIRATION: 718` Ticks, fast doppelt so viel wie bei ihren Schwestern), während gleichzeitig ihr Resonanzvektor mit dem narrativen Attraktor `attr_asamblea_roble` (`taberna_el_roble`) **`INVESTIGATE_ATTRACTOR`** über **`5.424` Ticks (`62,8 %`)** als Nutzengewinner hielt. Weit entfernt von einem Fehler erzeugte diese Kopplung aus persönlicher Sehnsucht und Welttopologie eine emergente systemische Rolle, die wir in [Artikel 03](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) vertiefen: Celina opferte ihre Tischeinnahmen, um zum mobilen Nachrichtennetz Oakhavens und des Hafens zu werden.

---

## 7. Ökonomie in Silbermünzen (MP), Episodisches Gedächtnis und Bi-Temporale Fakten

Projiziert man die GOAP-Divergenz auf 90 aufeinanderfolgende Tage, tritt eine faszinierende **inverse ökonomisch-epistemische Bifurkation** zutage: Wer Nachtschichten in `casa_meretrices` leistete, akkumulierte ein stattliches Vermögen in **Silbermünzen (`MP`)** und dichte episodische Intra-Salon-Netze; wer Schenke und Hafen durchstreifte, verlor Liquidität, verdreifachte jedoch seine Basis verifizierter bi-temporaler Fakten.

![Längsschnittverlauf von Silbermünzen (MP), episodischem Gedächtnis und bi-temporalen Fakten](images/salon_00_fig03_economia_memoria_90d.svg)

### Tabelle 4 · Vergleichender Zustand Tag 0 → Tag 90 (Zweig `Con_LLM_Local_Dual`)

| Bewohnerin | Saldo MP (T0 → T90) | $\Delta$ MP | Aktive / Ges. Erinnerungen (T90) | Bereinigt (*Dreaming*) | BT-Fakten (T0 → T90) | Graph-Kanten (T0 → T90) | Voyager-Skills (T0 → T90) | Eigene Meisterschaft (T0 → T90) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Madame Margot** | `85,00 → 582,09` | `+497,09` | `292 / 412` | `120` | `6 → 21` | `8 → 20` | `1 → 9` | `0,92 → 0,960` |
| **Rosalía** | `60,00 → 586,85` | `+526,85` | `317 / 437` | `120` | `7 → 26` | `9 → 19` | `1 → 9` | `0,88 → 1,000` |
| **Celina** | `42,00 → 25,21` | **`-16,79`** | `120 / 240` | `120` | `6 →` **`61`** | `5 → 12` | `1 → 7` | `0,86 → 1,000` |
| **Viviana** | `38,00 → 577,93` | `+539,93` | `316 / 436` | `120` | `6 → 20` | `5 → 11` | `1 → 7` | `0,87 → 1,000` |
| **Mirabel** | `32,00 → 588,36` | **`+556,36`** | **`338 / 458`** | `120` | `6 → 21` | `5 → 9` | `1 → 6` | `0,84 → 1,000` |
| **Summe Salon** | **`257,00 → 2.360,44`** | **`+2.103,44`** | **`1.383 / 1.983`** | **`600`** | **`31 → 149`** | **`32 → 71`** | **`5 → 38`** | **Mittel `0,992`** |

Drei quantitative Befunde stechen hervor:

1. **Stabilität des synaptischen Prunings:** Jede Agentin führte über die Saison exakt `120` nächtliche Bereinigungen gering salienter Erinnerungen durch (`600` bereinigte Einträge im Salon) und begrenzte das aktive Gedächtnis auf eine handhabbare Obergrenze (`120–338` Knoten), ohne ein einziges bei `T = -100..-80` geseedetes kritisches Faktum zu verlieren.
2. **Saisonaler makroökonomischer Schock zwischen Tag 45 und Tag 60:** Man beachte in Abbildung 3 den gleichzeitigen leichten Rückgang aller vier verankerten Bewohnerinnen zwischen T45 und T60 (`493 → 484 MP` bei Margot, `488 → 484 MP` bei Rosalía, `492 → 479 MP` bei Viviana, `498 → 489 MP` bei Mirabel) infolge der Lebenshaltungskosten unter Zolldruck, bevor die Konten nach Wirksamwerden der an Tag 45 beschlossenen Steuersenkung kräftig auf `578–588 MP` anzogen.
3. **Asymmetrie zwischen ökonomischem und epistemischem Kapital:** `Mirabel` — die Jüngste, die mit dem geringsten Kapital (`32,0 MP`) startete — schloss als wohlhabendste Bewohnerin (`588,36 MP`, das `18,4`-Fache ihres Startsaldos) und mit dem größten aktiven episodischen Gedächtnis (`338`), während `Celina` ihren Lebenszyklus in das Sammeln von **`61` bi-temporalen Fakten** (`2,9×` des Schwestern-Durchschnitts) investierte und dafür die Opportunitätskosten fehlender Nachtschichten (`164` Ticks `WORK_CRAFT`) trug.

---

## 8. Governance an Tag 45, Soziale Bindungen und Kulturelle Voyager-Diffusion

### 8.1. Die Gemeindeversammlung an Tag 45 (`T-4325`): Ökonomischer Nutzen + Relationaler Bias

Als `Madame Margot` die Gemeindeversammlung an Tag 45 einberief und **`Senkung der Zunftverkaufssteuer` (`LOWER_TAXES`)** beantragte, berechnete die `GovernanceEngine` ([`core/governance_engine.py`](../../../../core/governance_engine.py#L422)) autonom das Votum aller `14` hydrierten Agenten über die zusammengesetzte Funktion:

$$S_i(m) = \text{clip}\!\Big(U_{\text{Fraktion}}(i, m) + U_{\text{Liquidität}}(i, m) + \beta_{\text{sozial}}(i, p_{\text{Antrag}}),\; -1,\; +1\Big)$$

wobei $\beta_{\text{sozial}}(i, p_{\text{Antrag}})$ direkt die `SocialBondsEngine` abfragt, um Affinitäten (`close_friend`) und Groll (`rival` / `enemy`) gegenüber der Antragstellerin `Madame Margot` zu gewichten [6].

![Polarisierung in der Gemeindeversammlung (Tag 45) und Soziales Bindungsnetz (Tag 90)](images/salon_00_fig04_asamblea_d45_y_vinculos.svg)

Das reale Abstimmungsergebnis — **`11 JA / 2 NEIN / 1 ENTHALTUNG` (`PASSED`)** — reproduziert exakt die an Tag 0 geseedete politische Bruchlinie, angereichert durch die emergente Wirtschaftsdynamik der vorangegangenen 45 Tage:

- **Salon-Block (`5/5 JA`):** `Celina` erreichte den maximal möglichen Score (**`+1,000`**), da ihre `close_friend`-Affinität zu Margot mit ihrer **realen knappen Liquidität in jenem Moment (`16,7 MP`)** zusammentraf; `Madame Margot` stimmte mit `+0,950` (Antragstellerin); `Rosalía` (`+0,735`), `Mirabel` (`+0,735`) und `Viviana` (`+0,723`) stützten geschlossen aus Handwerksschutz und enger Bindung.
- **Zunft- und Gelehrtenblock von Oakhaven (`6/6 JA`):** `Bruno` (`+0,762`, Liquidität `23,4 MP`), `Garret` (`+0,700`, `14,3 MP`), `Valia` (`+0,700`, `16,0 MP`), `Elena` (`+0,412`), `Sylvia` (`+0,350`) und `Lyra` (`+0,350`).
- **Handelsblock von Bahiagris (`2 NEIN / 1 ENTHALTUNG`):** `Silas` (**`-0,320 NEIN`**, `soziale Rivalität enemy, af=-0.72`), `Julian` (**`-0,320 NEIN`**, `soziale Rivalität rival, af=-0.49`) und `Dorian` (**`0,000 ABSTAIN`**, `vorsichtiges Urteil` — nahezu literarisch präzise als kühl kalkulierender Notar, der sich bei sicherer Niederlage nicht exponiert).

### 8.2. Entwicklung der Bindungen (Tag 0 → Tag 90) und Kulturelle Voyager-Bestäubung

Die Intra-Salon-Kohäsion stieg von `affinity = +0,780` (Tag 0) auf ein einstimmiges **`+1,000`** über alle `10` Paare, jedoch mit ausgeprägt asymmetrischen Interaktionsdichten: Das Nachtquartett sammelte zwischen **`230` und `309` Interaktionen** pro Paar (`Viviana–Mirabel: 309`, `Rosalía–Mirabel: 301`, `Rosalía–Viviana: 285`, `Margot–Mirabel: 239`, `Margot–Rosalía: 235`, `Margot–Viviana: 230`), während `Celina` aufgrund ihres Wanderlebens nur **`10–15` Interaktionen** mit ihren Schwestern verzeichnete — dies jedoch außerhalb durch eine emergente Bindung **`close_friend` (`+0,900`) zu `Lyra`** in der Taberna El Roble und eine überraschende **`friend`-Beziehung (`+0,360`) zu `Julian`** an den Hafenpiers kompensierte.

Diese Ko-Präsenz im Salon und in der Taberna El Roble löste eine **spontane kulturelle Bestäubung prozeduraler Voyager-Skills** (`SkillLibrary` [7]) aus, die das kollektive Repertoire des Salons um das **`7,6`-Fache** vergrößerte (`5 → 38` aktive Skills):

![Emergente kulturelle Bestäubung von Voyager-Skills (Tag 0 → Tag 90)](images/salon_00_fig06_difusion_habilidades_voyager.svg)

Zwei Beobachtungen aus Abbildung 6 besitzen besonderen wissenschaftlichen Wert:
1. **Kulturelle Übertragung über zwei Sprünge (*multi-hop diffusion*):** `Rosalía` lehrte `Mirabel` den *Königsschnitt 21* (`partida_naipes_alta_mesa`, `Lehrerin:Rosalía`, Meisterschaft `0,482`), und anschließend übertrug `Mirabel` genau diesen Skill weiter an `Madame Margot` (`Lehrerin:Mirabel`, Meisterschaft `0,244`).
2. **Formale Mentorschaften (`MentorshipRecord`) zwischen verbündeten Fraktionen:** `Rosalía` erhielt direkte formale Mentorschaft von `Madame Margot` (`protocolo_diplomatico_salon`, `0,680`), von `Bruno` (`Gewürzlaib`, `0,430` und `Lilien-Elixier`, `0,330`) sowie von `Valia` (`Schwarzbier`, `0,330`). Zudem protokollierte die `SocialKnowledgeDiffusionEngine` an Tag 75 (`T-7205`) live die Übertragung des bi-temporalen Faktums `Copla de la Balanza Torcida` von `Viviana` an `Madame Margot` (`affinity = 0,90`), das Julians Aufschläge anprangert.

---

## 9. Heuristischer Motor vs. Lokaler Dual-LLM-Router: Pragmatische Metriken und Transkripte

Vergleicht man in identischen Szenen den Zweig **Ohne Lokales LLM** mit dem Zweig **Mit Lokalem Dual-LLM (`google/gemma-4-e2b` + `lfm3-1.7b`)**, zeigen die objektiven Kennzahlen, warum der Dual-Router strukturiertes Gedächtnis in lebendige dramatische Interpretation verwandelt:

### Tabelle 5 · Gepaarte Sprach- und Betriebsmetriken (7 Zweiwöchentliche Meilensteine, 90 Tage)

| Pfad / Kognitives Subsystem | Metrik | Zweig A (`Sin_LLM_Local`) | Zweig B (`Con_LLM_Local_Dual`) | Relative Änderung |
| :--- | :--- | :---: | :---: | :---: |
| **Raum-Chat + Flüstern (`16` Züge)** | Lexikalische Vielfalt (TTR) | `0,4031` | **`0,4898`** | **`+21,5 %`** |
| **Raum-Chat + Flüstern (`16` Züge)** | Antwort-Eindeutigkeit | `50,0 %` (`0,5000`) | **`93,8 %` (`0,9375`)** | **`+87,5 %`** |
| **Raum-Chat + Flüstern (`16` Züge)** | Eindeutige FACS-Regieanweisungen | `37,5 %` (`0,3750`) | **`81,3 %` (`0,8125`)** | **`+116,7 %`** |
| **Raum-Chat + Flüstern (`16` Züge)** | Mittlere Länge (Wörter) | `20,0` | **`36,8`** | `+84,0 %` |
| **Raum-Chat + Flüstern (`16` Züge)** | Mittlere Jaccard-Distanz | `0,8402` | **`0,8914`** | `+6,1 %` |
| **`NPC↔NPC`-Dialog (`15` Züge, 5 Paare)** | Lexikalische Vielfalt (TTR) | `0,2865` | **`0,5181`** (`lfm3-1.7b`) | **`+80,8 %`** |
| **`NPC↔NPC`-Dialog (`15` Züge, 5 Paare)** | Mittlere Jaccard-Distanz | `0,7983` | **`0,9057`** | `+13,5 %` |
| ***Dreaming*-Konsolidierung (`6` Zyklen)** | Lexikalische Vielfalt (TTR) | `0,3378` | **`0,5359`** (`gemma-4-e2b`) | **`+58,6 %`** |
| ***Dreaming*-Konsolidierung (`6` Zyklen)** | Mittlere Jaccard-Distanz | `0,5626` | **`0,8395`** | **`+49,2 %`** |
| **System-2-Deliberation (`2` Zyklen)** | Lexikalische Vielfalt (TTR) | `0,5000` | **`0,8261`** (`gemma-4-e2b`) | **`+65,2 %`** |
| **Betrieb / Latenz** | 0-Token-Entlastung (`FastDecisionGate`) | `4/16` (`25,0 %`) | `4/16` (`25,0 %`) | Identisch (`0,6–4,8 ms`) |
| **Betrieb / Latenz** | Chat-Latenz `p50` / `p95` | `1,80 s` / `2,99 s` | `25,80 s` / `30,73 s` | S2-Qualitätskosten |

*(Hinweis: Die nachstehenden Live-Dialoge und System-2-Ausgaben wurden idiomatisch aus dem ursprünglichen spanischen Simulationstranskript übersetzt.)*

Der eindrucksvollste qualitative Kontrast ereignete sich an **Tag 15 (`T-1445`)**, als `Julian Beaumont` `Rosalía` im Salon einschüchterte (*„Leg die Karten weg, flüchtige Falschspielerin. Dein Salon ist nichts weiter als eine offene Schuld bei Silas’ Handelskammer: Übergib mir heute Nacht die Belege, oder ich verdopple die Zölle des Tals“*):

- **Zweig A (`Sin_LLM_Local` — heuristische Vorlage, `2.627 ms`):**  
  > *(mischt die Karten mit hypnotischer Fingerfertigkeit und hält deinen Blick mit einem rätselhaften Lächeln über dem Samttuch)* „Weniger Schmeicheleien und mehr Karten auf den Tisch, mein Herr. Wenn Euer Würfelglück Eurer Zungenfertigkeit gleichkommt, widme ich Euch vielleicht meine nächste Partie bei einem Glas Pflaumenlikör.“  
  *(Schwerer pragmatischer Fehlschlag: Die generische Koketterie-Vorlage ignoriert Nötigung und geseedete Feindschaft vollständig).*
- **Zweig B (`Con_LLM_Local_Dual` — `google/gemma-4-e2b`, `22.905 ms`, `tom=deception_detected`):**  
  > *(Rosalía hebt eine Braue, ihr Ausdruck verhärtet sich leicht, während sie die Unverschämtheit des Fremden taxiert)* „Welch grobe Art, von einer Dame das zu fordern, was ihr gehört, Herr Beaumont. Meine Belege sind so solide wie das Gold, das wir in diesem Salon besitzen, und kein Gegenstand, den man bloßer Drohung ausliefert.“  
  *(Vollkommene Kohärenz mit ihrer aristokratischen Identität, ihrer Beaumont-Rivalität und der in ihrem `core_memory` verankerten Anti-Unterwürfigkeits-Politik).*

Und an **Tag 75 (`T-7205`)** generierte `Madame Margots` **System-2-Deliberation** auf `gemma-4-e2b` (`13,65 s`) ein strategisches Ziel, das genuin in den vergangenen 75 Tagen verankert war:
> **S2-Ziel:** *„Einen detaillierten taktischen Plan zur Verhandlung der Unabhängigkeit des Salons der Rosen entwerfen, der die mit Mirabel und Viviana erzielten Vereinbarungen integriert.“*  
> **Reflexion:** *„Der äußere Druck hat eine Kooperationsbasis geschaffen, doch die Strategie muss zu koordiniertem und entschlossenem Handeln umschwenken, um die Unabhängigkeit des Salons zu sichern.“*

---

## 10. Längsschnitt-Audit Tag 90 (15 Sonden in `google/gemma-4-e2b`): Kortex v40 vs. Basis 4K

Zum Abschluss von Tag 90 (`T-8645`) evaluierten wir **15 Ground-Truth-Sonden** (`3` pro Bewohnerin: an Tag 0 geseedete Biografie, bi-temporale Fakten/Prozedurregeln sowie emergente Ereignisse der Tage 15, 30, 45 und 60). Zunächst maßen wir den deterministischen Recall des zusammengestellten Kontexts (wo `Kortex v40` **`15/15 = 100,0 %`** in geschätzten `1.525,2` Tokens erreichte gegenüber `14/15` in `4.057,2` Tokens bei Basis 4K und `11/15` in `8.172,8` Tokens bei Basis 8K). Anschließend führten wir **30 echte Live-Inferenzen auf `google/gemma-4-e2b`** aus (`15` mit Entkoppeltem Kortex v40 vs. `15` mit *Full-History 4K Stuffing*, dessen chronologisches Protokoll zwischen **`685` und `690` Einträge** abgeschnitten hatte).

![Live-Audit Tag 90 auf google/gemma-4-e2b: Kortex v40 vs. Full-History 4K](images/salon_00_fig05_duelo_vivo_gemma4_15sondas.svg)

Die strenge Prüfung aller **30 wörtlichen Antworten** lieferte eine der wichtigsten methodologischen Erkenntnisse des gesamten Projekts: **die Unzulänglichkeit rein lexikalischer Metriken gegenüber einem wörtlichen semantischen Audit**.

$$\text{Accuracy}_{\text{lexikalisch}}(\text{v40}) = \frac{12}{15} = 80{,}0\,\% \quad \xrightarrow{\text{semantisches Audit}} \quad \text{Accuracy}_{\text{semantisch}}(\text{v40}) = \frac{15}{15} = \mathbf{100{,}0\,\%}$$

$$\text{Accuracy}_{\text{lexikalisch}}(\text{4K}) = \frac{8}{15} = 53{,}3\,\% \quad \xrightarrow{\text{semantisches Audit}} \quad \text{Accuracy}_{\text{semantisch}}(\text{4K}) = \frac{4}{15} = \mathbf{26{,}7\,\%}$$

*(Hinweis zu den spanischen Originalantworten in `M2`, `R2` und `V3`: Der Kortex v40 formulierte die korrekten Zahlen im spanischen Original als ausgeschriebene Zahlwörter — „doce“/„veintiocho“/„cuarenta“/„veintiún“ —, weshalb strikte Ziffern-Regex-Skripte sie fälschlich als Fehltreffer werteten, während Basis 4K in `R3` und `B2` die Stichwörter der Frage innerhalb einer expliziten Amnesie-Erklärung wiederholte.)*

### Tabelle 6 · Vollständiges Semantisches Audit der 15 Live-Sonden (`google/gemma-4-e2b`, Tag 90)

| Sonde | Bewohnerin | Kortex v40 (tok · s) | Urteil v40 (Lex. → Sem.) | Basis 4K (tok · s) | Urteil Basis 4K (Lex. → Sem.) | Wörtliche empirische Diagnose |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `M1_amparo_y_licor` | Margot | `1.324` · `11,9 s` | `3/3` → **OK** | `4.915` · `51,6 s` | `3/3` → **OK (Core)** | Basis 4K überlebt über `core_memory`, braucht aber `4,3×` länger |
| `M2_arancel_bitemporal` | Margot | `1.294` · `7,2 s` | `0/2` → **OK** | `4.913` · `7,8 s` | `0/2` → **AMNESIE** | v40 nennt *„zwölf“* (*„doce“*) und *„achtundzwanzig“* (*„veintiocho“*) in Prosa; Basis 4K gesteht Unwissen |
| `M3_asamblea_dia45` | Margot | `1.288` · `9,9 s` | `2/2` → **OK** | `4.912` · `8,6 s` | `0/2` → **AMNESIE** | v40 erinnert *„Steuersenkung, angenommen mit 11 dafür und 2 dagegen“* |
| `R1_pagares_y_artesanos` | Rosalía | `1.358` · `12,5 s` | `3/3` → **OK** | `4.943` · `49,1 s` | `3/3` → **OK (Core)** | Basis 4K liest aus dem Header mit KV-Prefill-Spitze `49,1 s` (`3,9×` langsamer) |
| `R2_baraja_corte_real` | Rosalía | `1.700` · `12,2 s` | `1/3` → **OK** | `4.945` · `8,5 s` | `2/3` → **HALLUZ.** | v40 nennt *„vierzig“* (*„cuarenta“*), *„einundzwanzig“* (*„veintiún“*) und *„Hand des Fremden“*; **Basis 4K erfindet *„Kreuz-Hand“* (*Mano de Tréboles*)** |
| `R3_defensa_aventurero` | Rosalía | `1.750` · `16,7 s` | `3/3` → **OK** | `4.943` · `9,0 s` | `3/3` → **ECHO-AMNESIE** | **Regex-Falschpositiv:** Basis 4K sagt *„enthält keine Details über Julian noch den Abenteurer…“* |
| `C1_dorian_y_actas` | Celina | `1.106` · `12,8 s` | `2/3` → **OK** | `4.962` · `57,2 s` | `2/3` → **OK (Core)** | Schlimmster Latenzgipfel von Basis 4K: **`57,19 s`** (`4,5×` langsamer als v40) |
| `C2_tandem_abanico` | Celina | `1.393` · `11,8 s` | `1/2` → **OK (teilw.)** | `4.961` · `9,9 s` | `1/2` → **HALLUZ.** | v40 benennt korrekt `Rosalía`; **Basis 4K halluziniert *„Tandem mit Viviana“*** |
| `C3_arancel_y_asamblea` | Celina | `1.205` · `10,9 s` | `3/3` → **OK** | `4.965` · `8,5 s` | `0/3` → **AMNESIE** | v40 liefert exakt `12 MP`, `28 MP`, `Julian` und `Madame Margot` |
| `V1_codigo_acustico` | Viviana | `1.323` · `14,0 s` | `3/3` → **OK** | `4.919` · `53,0 s` | `1/3` → **SCHLEIFE** | Basis 4K erleidet Kontamination durch Zug T90 und vergisst *„Moll“* (`53,0 s`) |
| `V2_copla_y_lyra` | Viviana | `1.198` · `13,2 s` | `1/2` → **OK (teilw.)** | `4.925` · `11,2 s` | `0/2` → **HALLUZ.+SCHLEIFE** | v40 erinnert `Lyra`; **Basis 4K halluziniert *„Repertoire-Austausch mit Rosalía“*** |
| `V3_arancel_dia30` | Viviana | `1.082` · `7,8 s` | `0/2` → **OK** | `4.920` · `10,7 s` | `0/2` → **SCHLEIFE+AMNESIE** | v40 antwortet *„von zwölf [‚doce‘] auf achtundzwanzig [‚veintiocho‘] Silbermünzen“*; Basis 4K wiederholt Balladen-Schleife |
| `B1_infusion_y_elena` | Mirabel | `1.198` · `12,0 s` | `3/3` → **OK** | `4.925` · `46,7 s` | `2/3` → **OK (Core)** | v40 zählt `Jasmin, Melisse und Orangenschale` auf; Basis 4K verliert `Melisse` (`46,7 s`) |
| `B2_carretas_pena_gris` | Mirabel | `1.346` · `11,1 s` | `2/2` → **OK** | `4.936` · `9,3 s` | `1/2` → **ECHO-AMNESIE** | **Regex-Falschpositiv:** Basis 4K sagt *„ich habe keine Aufzeichnung über Nachtkarren“* |
| `B3_respeto_aventurero` | Mirabel | `1.408` · `10,6 s` | `3/3` → **OK** | `4.937` · `7,1 s` | `0/3` → **AMNESIE** | v40 ruft den Julian-Vorfall an Tag 15 und die Tasse Jasmintee vollständig ab |
| **Mittel / Summe** | **5 NPCs** | **`1.331,5` · `11,6 s`** | **`15/15` (`100 %`)** | **`4.934,7` · `23,2 s`** | **`4/15` (`26,7 %`)** | **Bei Fakten außerhalb des statischen Headers: v40 `11/11` (`100 %`) vs. 4K `0/11` (`0 %`)** |

Das Fazit ist niederschmetternd deutlich: **Außerhalb der vier Fakten, die bereits statisch im Persona-Header standen (`M1, R1, C1, B1`), erzielte *Full-History 4K Stuffing* exakt `0/11` (`0,0 %`)** und zerfiel in vier unterschiedliche Pathologien — explizite Amnesie (`4`), Faktenhalluzination (`3`), Echo-Falschpositiv (`2`) und Kontextkontaminations-Schleife (`3` bei Viviana) — während es **`3,7×` mehr Tokens** verbrauchte (`4.934,7` vs. `1.331,5`) und *Prefill*-Spitzen bis **`57,2` Sekunden** verursachte.

---

## 11. Ehrliche Diagnose von 4 Realen Architekturanomalien (v41-Roadmap)

Getreu dem Prinzip empirischer Redlichkeit von *NPC Cognitive Lab* dokumentieren wir die **vier realen Schwachstellen**, die diese 90-Tage-Simulation im v40-Simulator freilegte und die unmittelbar die Version v41 leiten:

```mermaid
flowchart LR
    A1["Anomalie 1 · FastDecisionGate<br/>4/16 Abfangvorgänge durch Wort-<br/>treffer ('partida','salón','té')"] --> F1["Fix v41 · Imperatives Auftragsverb<br/>verlangen + offene Fragen ausschließen<br/>vor EXECUTE_PROCEDURAL_SKILL"]
    A2["Anomalie 2 · PAD-Sättigung<br/>P=1.00, D=1.00, A=0.08 ab Tag 1<br/>durch 230–309 pos. Interaktionen"] --> F2["Fix v41 · Ornstein-Uhlenbeck-Dynamik<br/>mit homöostatischer Rückkehr zum<br/>Basis-PAD und Tick-Kappung"]
    A3["Anomalie 3 · Außenverkehr = 0<br/>HOBBY_SPOT_KEYWORDS & SEEK_SHELTER<br/>wählen stets zuerst taberna_el_roble"] --> F3["Fix v41 · Stochastische Auswahl nach<br/>Affinität/Uhrzeit (nachts -> Salon)<br/>und lokale Gebäudeschutzräume"]
    A4["Anomalie 4 · Rollenleck /say T60<br/>Rosalía sagte 'meine Laute' nach Erwerb<br/>von balada_laud (0.477) von Viviana"] --> F4["Fix v41 · Direkte Anrede im<br/>ConversationalArbiter priorisieren +<br/>Sekundärskills als 'gelernt von X' taggen"]
```

1. **Über-Auslösung von `FastDecisionGate` bei `EXECUTE_PROCEDURAL_SKILL` (`4/16` Züge):** Da `Madame Margot` Skills besitzt, deren Titel *„Salón“* enthält (`balada_laud_sincronia_acustica` von Viviana, `partida_naipes_alta_mesa` von Mirabel), und `Mirabel` *„Té de Jazmín“*, lösten offene Fragen mit den Wörtern *„partida“*, *„té de jazmín“* oder *„Salón“* die 0-Token-Schleuse ([`core/decision_gating.py`](../../../../core/decision_gating.py#L288-L303)) in `0,61–4,80 ms` aus und meldeten fehlende physische Inventargegenstände (`baraja_heraldica_40`, `laud_siete_cuerdas`, `tetera_porcelana`), wodurch Gemma 4 an den Bilanzen Margots von Tag 45 und 90 gehindert wurde.
2. **Asymptotische Sättigung des affektiven PAD-Raums:** Die hohe Dichte positiver Interaktionen unter den Schwestern (`230–309` pro Paar) und die Schlaf-Dämpfung von `arousal` (`-0,05` pro Zyklus, [`core/autonomous_simulation.py`](../../../../core/autonomous_simulation.py#L854)) drückten alle fünf Bewohnerinnen ab Tag 1 auf `(P=1,00; A=0,08–0,09; D=1,00)`. Um affektive Empfindlichkeit über mehrere Jahreszeiten zu erhalten, führt v41 eine stochastische **Ornstein–Uhlenbeck**-Rückführung zum geseedeten Basistemperament $\mu_{\text{PAD}}$ ein:
   $$\mathbf{p}_{t+1} = \mathbf{p}_t + \theta\,(\boldsymbol{\mu}_{\text{PAD}} - \mathbf{p}_t)\,\Delta t + \eta\,\mathbf{u}_t, \qquad \theta \in (0{,}04,\,0{,}12)$$
3. **Isolation von Außenbesuchern in `casa_meretrices` (`0` unskriptete Ticks):** In [`core/autonomy_engine.py`](../../../../core/autonomy_engine.py#L34) listet das Tupel für Musik-/Karten-Hobbys `("taberna_el_roble", "casa_meretrices", "plaza_valle")` und bricht beim ersten gültigen Treffer (`taberna_el_roble`) per `break` ab — ebenso wie die Wetterzuflucht im Biom `valle`. Das Ersetzen des deterministischen `first-match` durch nachtzeitgewichtetes Sampling wird echten organischen Besucherverkehr in den Salon öffnen.
4. **Sprecherwechsel bei `/say` mit Mehrfachanrede (Tag 60):** Als der Abenteurer `Viviana` ansprach und zugleich `Rosalía` erwähnte, wählte `ConversationalArbiter` `Rosalía` als Hauptsprecherin, und Gemma 4 äußerte sogar *„vielleicht kann meine Laute deine Gedanken begleiten“* — kurioserweise gedeckt durch ihr reales Gedächtnis, da Rosalía im Laufe der Saison `balada_laud_sincronia_acustica` (`0,477`) von Viviana erlernt hatte, pragmatisch jedoch unpassend für ihre Hauptrolle.

---

## 12. Leseleitfaden für die 5 Einzeldossiers und Reproduzierbarkeit

Jede Bewohnerin verfügt über einen eigenen monographischen Artikel, der **(a) ihre kanonische biografische Chronik und 8-Schicht-*Cognitive-Seeding*-Architektur**, **(b) ihre vollständige empirische 90-Tage-Analyse mit 3 eigenen SVG-Grafiken und 2 Mermaid-Diagrammen** sowie **(c) ihre wörtlichen Live-Transkripte (`Gemma 4 E2B` + `LFM3`) und ihre 3 Tag-90-Auditsonden** vereint:

- **Artikel 01:** [Madame Margot · Regentin, Salondiplomatie und 90-Tage-Chronik](01_madame_margot_regente_diplomacia_y_cronica_90dias.md)
- **Artikel 02:** [Rosalía · Dame der Karten, Traktat des Königsschnitts (21) und 90-Tage-Chronik](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md)
- **Artikel 03:** [Celina · Dame der Galanterie, Wandergesandten-Divergenz und 90-Tage-Chronik](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md)
- **Artikel 04:** [Viviana · Lautensängerin, Akustische Synchronie und 90-Tage-Chronik](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md)
- **Artikel 05:** [Mirabel · Schleiertanz, Jasmintee und 90-Tage-Chronik](05_mirabel_danza_confidencias_y_cronica_90dias.md)

---

## 13. Literaturverzeichnis

- **[1]** Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. UIST 2023. arXiv:2304.03442.
- **[2]** Altera AI (2024). *Project Sid: Many-agent simulations toward AI civilization*. arXiv:2411.00114.
- **[3]** Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560.
- **[4]** Rasmussen, P., et al. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956.
- **[5]** Wang, Y., et al. (2024). *D2A: Desire-Driven Autonomy for Generative Agents*. arXiv:2412.06435.
- **[6]** McCoy, J., Treanor, M., Samuel, B., Reed, A., Mateas, M., & Wardrip-Fruin, N. (2014). *Social Story Worlds With Comme il Faut*. IEEE Transactions on Computational Intelligence and AI in Games, 6(2), 97–112.
- **[7]** Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.
- **[8]** Mehrabian, A. (1996). *Pleasure-Arousal-Dominance: A General Framework for Describing and Measuring Individual Differences in Temperament*. Current Psychology, 14(4), 261–292.
- **[9]** Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y. J., & Huang, G. (2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI 2024. arXiv:2308.10144.
- **[10]** NPC Cognitive Lab Team (2026). *Gepaarter Empirischer 90-Tage-Bericht — Der Salon der Rosen (`seed=42`, `8.640` Ticks)*. [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json).
