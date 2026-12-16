# CS-01 · Horizont 90 Tage — Direkter Vergleich Aethelgard v2 vs. Aethelgard v1

> **Subserie der Langzeit-Fallstudien über Aethelgard v2 (`CS-01` von `05`)**  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../../estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🇬🇧 English](../../en/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · [🇫🇷 Français](../../fr/estudios_longitudinales/01_horizonte_90_dias_comparativa_v2_vs_v1.md) · 🇩🇪 **Deutsch**  
> **Horizont:** `90 Tage` (`8.832` Ticks · `Jahr 1200 n. Chr.`) · **Status:** ✅ Veröffentlicht · **Seed:** `seed = 2026`  
> **Gegenübergestellte Datensätze:** V2 [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) vs. V1 [`data/seasonal_llm_vs_heuristic_report.json`](../../../../data/seasonal_llm_vs_heuristic_report.json) · [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) · [`data/comparative_eval_report.json`](../../../../data/comparative_eval_report.json)

[⬅️ CS-00: Basisprotokoll (`T = 0`)](00_protocolo_experimental_y_anatomia_base_t0.md) · [🏠 Index Langzeitstudien](README.md) · [▶️ CS-02: Horizont 1 Jahr & Invarianz (🇪🇸)](../../estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [📚 Index Serie V2](../README.md) · [🌹 Serie V1 (Der Salon der Rosen, 90T)](../../../articles/de/salon_de_las_rosas/README.md) · [🏠 Haupt-README](../../../../README.de.md)

---

![Titelbild CS-01: Direkter 90-Tage-Vergleich Aethelgard v1 vs. Aethelgard v2](images/cs_01_portada_90_dias_v2_vs_v1.svg)
*Titelbild CS-01: Struktureller und chronologischer Kontrast zwischen Aethelgard v1 (`v40`, `8.640` Ticks) und Aethelgard v2 (`CS-01`, `8.832` Ticks) über exakt dieselben `20` Biome, `162` Orte und `205` Ausgangsbürger, mit Darstellung der sieben realen Meilensteine `T0 → T90`.*

---

## Zusammenfassung

Der Horizont von **`90` Tagen** ist der einzige gemeinsame experimentelle Ankerpunkt zwischen der **Wissenschaftlichen Serie V1** (*Aethelgard v40*, `8.640` Ticks in [Artikel 06](../../../articles/de/06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md) und [Der Salon der Rosen](../../../articles/de/salon_de_las_rosas/00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)) und der **Wissenschaftlichen Serie V2**. Bei identischem Territorium (`20` Biome, `162` Orte), identischer Ausgangspopulation (`205` NPCs) und identischem Kalender (`96` Ticks/Tag) quantifiziert `CS-01` präzise, was sich ändert, wenn eine kognitive Gesellschaft die sechs v2-Engines integriert: gerichtete Kausalgeschichte, Wahrnehmungsquarantäne, kulturelle Kontinuität, autonome Wissenschaft, Multiskalen-Kompression und den Welthistoriker (§16).

Die empirischen Daten aus `CS-01_90_days` belegen fünf messbare Sprünge in exakt denselben 90 Tagen:

1. **Beschleunigung um `11,2×` bis `15,2×` in Wall-Clock-Zeit:** Die reine `90`-Tage-Simulation mit hybrider Kompression (`day` + `192` wissenschaftliche Live-Ticks) benötigt **`7,13 s`** gegenüber `79,59 s` in V1 ohne LLM (`11,2×`), und der vollständige Lauf einschließlich **`12` Live-Dual-LLM-Sonden** (`command-a` + `command-r7b`) schließt in **`79,72 s`** ab, gegenüber `1.214,02 s` (`20,2 min`) in V1 `seasonal` (`15,2×`) und `1.095,83 s` in *Der Salon der Rosen* (`13,7×`).
2. **Emergenz von sechs in V1 nicht existierenden Strukturschichten (`v1_vs_v2_90d_delta`):** In 90 Tagen konsolidieren sich **`20` verifizierbare historische Ereignisse** (`8` Typen, `11` Quellen, `19` Multi-Tick-Ereignisse), **`6` gerichtete Kausalkanten (`0` gebrochen)**, **`3` Ereignisse mit divergenten, in Quarantäne gestellten Wahrnehmungen**, **`1` Gedenkmonument** (*Piedra del Granero de Oakhaven* / Kornspeicherstein), **`1` Streit um mündliche Erinnerung** (*Linaje Miller* vs. `official_archive`) und **`2` emergente Technologien** (`1` Material + `2` Produkte in `CityResourceMarket`) — gegenüber `0` in V1.
3. **Vollständiger kognitiver Live-Zyklus, verankert im historischen Gedächtnis (`100 %`):** Die `6` kognitiven Sonden (`room_say`, `whisper`, `npc_to_npc`, `ExpeL`, `Dreaming`, `System 2`) integrieren spontan das Monument und den Streit aus `T45`. Die TTR im Dialog von `Bruno` (`command-a`) steigt von `0,5484` (heuristisch) auf **`0,6583`** bei `room_say` (`+20,0 %`) und **`0,6957`** bei `whisper` (**`+26,9 %`**) und übertrifft damit die `0,5903` von V1 `Gemma 4 E2B`.
4. **100 % verifiziertes Audit der `6` Historiker-Stile (§16):** Die `6` Live-Chroniken (`cronica`, `biografia`, `informe`, `genealogia`, `historia_regional`, `resumen_politico`) bestehen das Fact-Checking Gate mit **`grounding_score = 1.0000`**, **`0` unblockierten Halluzinationen**, einem mittleren TTR-Sprung von **`+88,0 %`** (`0,3068 → 0,5768`) und einem forensischen HTML5-Dossier von `3.753` Bytes für `evt_001440_0003`.
5. **`2,5×` höhere SQLite-Persistenzeffizienz:** Die Sonde `sqlite_day75_probe` serialisiert `75` vollständige Tage (inklusive Kausalgraph, Wissenschaft und Kontinuität) in **`1.676,0 KB` (`1,64 MB`)** — denselben Plattenplatz, den in V1 `30` Tage belegten — mit `195,14 ms` Speicherzeit, `125,34 ms` Ladezeit und `100 %` Erhaltung (`invariant_ok = true`).

---

## 1. Direkter *Ceteris-Paribus*-Vergleich: Aethelgard v1 vs. Aethelgard v2 nach 90 Tagen

Die folgende Tabelle stellt die offiziellen JSON-Berichte beider Systeme am gemeinsamen Horizont von `90` Tagen direkt gegenüber:

| Dimension / Empirische Metrik | V1 `seasonal` (`90T` · `seed=42`) | V1 *Salon der Rosen* (`90T` · `seed=42`) | **V2 `CS-01` (`90T` · `seed=2026`)** | Sprung / Delta V1 → V2 |
|---|---:|---:|---:|---|
| **Basiswelt & Population** | `20` Biome, `162` Orte, `205` NPCs | `20` Biome, `162` Orte, `205` NPCs | `20` Biome, `30` Pässe, `162` Orte, `205` NPCs | **Topologie 100 % JSON** |
| **Simulierte Ticks** | `8.640` Ticks (`tick`-für-`tick`) | `8.640` Ticks (`tick`-für-`tick`) | `8.832` Ticks (`6×15T` + `192t` Live-Wissenschaft) | **Hybride Multiskala** |
| **Zeit ohne LLM (reine Simulation)** | `79,59 s` (`6,79 ms/t`) | `140,95 s` (`10,01 ms/t`) | **`7,13 s`** | **`11,2×` – `19,8×` schneller** |
| **Gesamtzeit mit Live-Dual-LLM** | `1.214,02 s` (`20,2 min`) | `1.095,83 s` (`18,3 min`) | **`79,72 s`** (`12` Sonden `command-a`/`r7b`) | **`13,7×` – `15,2×` schneller** |
| **TTR Spielerdialog (Primär-LLM)** | `0,5903` (`Gemma 4 E2B`) | `0,4898` global / `0,6588` Rosalía | **`0,6583`** (`say`) · **`0,6957`** (`whisper`) | **`+11,5 %` bis `+17,9 %` vs. V1** |
| **Kausalgraph (`WorldHistory`)** | `0` Ereignisse / `0` Kanten | `0` Ereignisse / `0` Kanten | **`20` Ereignisse / `6` Kanten (`0` gebrochen)** | **Neue v2-Kausalschicht** |
| **Divergente Wahrnehmungen (§10.4)** | `0` | `0` | **`3` Ereignisse mit Gerücht/Propaganda** | **Wahrheit vs. Propaganda** |
| **Monumente & mündliche Streitfälle** | `0` / `0` | `0` / `0` | **`1` Monument / `1` Streit, im Chat zitiert** | **Lebendiges kollektives Gedächtnis** |
| **Autonome Wissenschaft & Markt** | `0` Techs / `0` Mat. | `0` Techs / `0` Mat. | **`2` Techs / `1` Mat. / `2` Marktprodukte** | **Operative Innovation** |
| **Historiker §16 & Fact-Checking Gate** | Nicht vorhanden | Nicht vorhanden | **`6/6` Stile · `grounding = 1.0000`** | **Null Halluzinationen** |
| **SQLite-`WAL`-Persistenz** | `1,64 MB` (`30T`, Art. 06) | — | **`1.676,0 KB` (`1,64 MB`, `75T`, `195 ms` Save)** | **`2,5×` Horizont / gleiche MB** |

![Abb. 1: 15-Tage-Verlauf T0 → T90 und Quantitativer Sprung V1 vs. V2](images/cs_01_fig01_linea_temporal_d0_d90_y_delta_v1_v2.svg)
*Abbildung 1: Panel A: exakter 15-Tage-Verlauf von `CS-01` von `D0` bis `D90` mit den zwei Stufen historischer Komplexität (`D15` Kausalkette Krise/Gesetz/Propaganda und `D60` autonome Wissenschaftsimpulse). Panel B: Kontrast von Wall-Clock-Zeit und neuen strukturellen Dimensionen gegenüber den V1-Berichten.*

### 1.1 Vollständige 15-Tage-Reihe (`D0 → D90`) aus `CS-01_90_days.timeline`

| Meilenstein | Tick | Ereignisse gesamt | Kausalkanten (`gebrochen`) | Kausalquote | Versch. Typen | Versch. Quellen | Diverg. Wahrnehm. | Techs / Mat. / Markt | Monumente / Streitfälle |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| **`D0`** | `0` | `0` | `0` (`0`) | `0,000` | `0` | `0` | `0` | `0` / `0` / `0` | `0` / `0` |
| **`D15`** | `1.440` | `4` | `3` (`0`) | **`1,000`** | `3` | `6` | `1` | `0` / `0` / `0` | `0` / `0` |
| **`D30`** | `2.880` | `5` | `3` (`0`) | `0,800` | `3` | `6` | `1` | `0` / `0` / `0` | `0` / `0` |
| **`D45`** | `4.320` | `7` | `5` (`0`) | `0,857` | `5` | `8` | `1` | `0` / `0` / `0` | **`1`** / **`1`** |
| **`D60`** | `5.952` | **`20`** | **`6`** (`0`) | `0,400` | **`8`** | **`11`** | **`3`** | **`2` / `1` / `2`** | `1` / `1` |
| **`D75`** | `7.392` | `20` | `6` (`0`) | `0,400` | `8` | `11` | `3` | `2` / `1` / `2` | `1` / `1` |
| **`D90`** | `8.832` | **`20`** | **`6`** (`0`) | `0,400` | **`8`** | **`11`** | **`3`** | **`2` / `1` / `2`** | **`1` / `1`** |

---

## 2. Kausale Chronologie der 90 Tage: Klima, Politik, Kultur und Wissenschaft

Anders als ein passives chronologisches Protokoll verwebt jede Phase von `CS-01` prüfbare Kausalkanten innerhalb der `WorldHistoryEngine` — von der anfänglichen Versorgungskrise bis zur frühen technologischen Innovation in `D60`:

```mermaid
flowchart LR
    subgraph D15["Meilenstein D15 · T-1440 (Kausaltest PFC §18.2)"]
        E1["evt_001440_0001<br/>economic_crisis<br/>Ausfall madera_roble (bosque)"]
        E2["evt_001440_0002<br/>economic_crisis<br/>Ausfall trigo/harina (granja)"]
        E3["evt_001440_0003<br/>political_law (98%)<br/>Subvention Bruno: 6 Ja / 0 Nein / 1 Enth.<br/>(-20 MP · +8 Einh.)"]
        E4["evt_001442_0004<br/>rumor_indication<br/>Propaganda: Bruno hortete Mehl<br/>(Quarantäne, E3 unverändert)"]
        E1 --> E3
        E2 --> E3
        E3 --> E4
    end

    subgraph D45["Meilenstein D45 · T-4320 (Kulturelles Gedächtnis)"]
        E6["evt_004320_0006<br/>monument<br/>Piedra del Granero de Oakhaven"]
        E7["evt_004321_0007<br/>family_narrative<br/>Streit Linaje Miller vs. Archiv"]
        E3 --> E6
        E3 --> E7
    end

    subgraph D60["Meilenstein D60 · T-5760..5952 (Embargo & Live-Wissenschaft)"]
        E9["evt_005761_0009<br/>Handelsembargo Valia → Bruno"]
        SCI["192 Ticks scientific_autonomous<br/>Beobachtungen Eiche + Flussenergie<br/>→ 1 Material · 2 Techs · 2 Marktprodukte"]
    end

    D15 --> D45
    D45 --> D60
```

- **Meilenstein `D15` (`T-1440`) — Kausaler Ereignistest PFC §18.2:** Ein Sturm über `granja` unterbricht die Versorgung und leert den `harina`-Bestand (`1,0` Einh.), was `evt_001440_0001` und `evt_001440_0002` auslöst. Die von `Bruno` einberufene Versammlung (`7` hydrierte Wähler: `Bruno`, `Valia`, `Tressa`, `Nessa`, `Marta`, `Julian`, `Hal`) beschließt die *Kommunale Mehl- und Getreidesubvention* (`evt_001440_0003`, `6 Ja / 0 Nein / 1 Enth.`, `-20,0 MP`, `+8` Einh., Gewissheit `98 %`, Dauer `4` Ticks). Zwei Ticks später (`T-1442`) streut die *Spekulierende Händlerfraktion* diffamierende Propaganda (`evt_001442_0004`), die **in `perceptions` isoliert** bleibt, ohne das Gesetzesprotokoll zu verfälschen. In diesem Moment gehören `100 %` der Ereignisse (`ratio = 1,000`) zu einer verifizierbaren Kausalkette, und das forensische Dossier wird als eigenständiges HTML5 in **`3.753` Bytes** exportiert.
- **Meilenstein `D45` (`T-4320`) — Monumentalisierung und mündliche Erinnerung im Konflikt:** Die *Piedra del Granero de Oakhaven* (`evt_004320_0006`) wird errichtet und an das Dekret `evt_001440_0003` gebunden; zugleich wird die familiäre Gegenerzählung der *Linaje Miller* registriert (`evt_004321_0007`): *„Es waren die Bäcker der Backstube und nicht die Händler vom Marktplatz, die Oakhaven ohne Spekulation getragen haben.“* Unmittelbar darauf rufen sowohl `broadcast_general_room_chat` als auch `whisper_direct_npc_chat` mit `Bruno` in `casa_miller` das Monument und den Streit ab und zitieren sie explizit (`say_quotes_monument = true`, `say_quotes_dispute = true`, `whisper_quotes_monument = true`, heuristische TTR `0,5484`).
- **Meilenstein `D60` (`T-5760` → `T-5952`) — Wissenschaftlicher Start in Echtzeit:** Nach `192` Ticks (`2` simulierte Tage) im Regime `scientific_autonomous` springt der historische Graph von `7` auf **`20` Ereignisse** (`+185,7 %`), nimmt ein offizielles Handelsembargo von `Valia` gegen `Bruno` auf (`evt_005761_0009`), registriert experimentelle Beobachtungen zur Eichenholzknappheit (`evt_005761_0010`) sowie zu Flussenergiemodulen (`evt_005857_0014`) und gipfelt in **`1` emergenten Material, `2` validierten Technologien und `2` neuen Produkten in `CityResourceMarket`**.

---

## 3. Vollständiger Kognitiver Live-Zyklus (`Dual LLM`: `command-a` + `command-r7b`)

Um zu belegen, dass die historische v2-Integration die reale kognitive Qualität verbessert — und nicht bloß die deterministischen Vorlagen —, führt `CS-01` einen vollständigen Kreislauf aus **`6` kognitiven Live-Sonden** plus **`6` Historiker-Chroniken** über den Dual-Router aus (`command-a` primär + `command-r7b` schnell über FreeLLMAPI, `dual_forced`).

![Abb. 2: Vollständiger Kognitiver Live-Zyklus (Dual LLM) und Lexikalischer TTR-Sprung in CS-01](images/cs_01_fig02_bucle_cognitivo_vivo_dual_llm_d45_d90.svg)
*Abbildung 2: Panel A: Latenz und historische Verankerung der 6 kognitiven Live-Sonden (`19,70 s` kombiniert). Panel B: Sprung des lexikalischen Reichtums (TTR) gegenüber dem heuristischen Modus und V1 `Gemma 4`, zusammen mit der realen Telemetrie des Dual-Routers (`command-a` `74,2 Tok/s` und `command-r7b` `75,8 Tok/s` mit `0` Fallbacks bei beiden Modellen; `2` frühere Fallbacks traten während des Starts auf `google/gemma-4-e2b` auf).*

```mermaid
sequenceDiagram
    autonumber
    participant C as Chronist (Spieler)
    participant B as Bruno (command-a · primary)
    participant H as Hal (command-r7b · fast)
    participant V as Valia (multi-turn)
    participant Mem as V2-Kortex (ExpeL · Dreaming · S2)

    C->>B: room_say in casa_miller ("Erzähl mir von Geschichte, Monumenten und Streit")
    B-->>C: [FACS + TTR 0,6583] Zitiert Kornspeicherstein und Widerstand der Bäcker
    H-->>C: [command-r7b · 0,5–1,8 s] Bestätigt mit Verweis auf Vater Bruno und Linaje Miller
    C->>B: Direktes whisper ("Woran erinnerst du dich bei den Streitigkeiten?")
    B-->>C: [TTR 0,6957 · +26,9%] "Brot ist ein Pakt... der Sauerteig lügt nicht"
    B->>V: npc_to_npc (3 Züge · 1,97 s)
    V-->>B: Schutz des Sauerteigs und Zuflucht in El Roble
    B->>Mem: ExpeL (0,56 s) → Anti-Spekulations- und Reserveregel
    B->>Mem: Dreaming (1,89 s) → Synthese Krise + Linaje Miller + Kornspeicherstein
    B->>Mem: System 2 (2,81 s) → neues Ziel: Protokoll fairer Verteilung
```

### 3.1 Reale Auszüge der 6 Kognitiven Sonden (`CS-01`)

Alle folgenden Texte sind wörtliche Ausgaben aus [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json) (ursprünglich auf Spanisch generiert; hier ins Deutsche übertragen):

| Kognitive Sonde | Modell / Engine | Latenz | TTR | Realer Auszug aus dem Simulator (übersetzt) |
|---|---|---:|---:|---|
| **`room_say` (primär)** | `command-a` (`primary`) | `9.481,04 ms` *(Paar)* | **`0,6583`** | *(Bruno lehnt sich in seinem Stuhl zurück und blickt den Reisenden mit einer Mischung aus Stolz und Melancholie an)* „Der Kornspeicherstein von Oakhaven ist nicht nur ein Monument, er ist eine Erinnerung an die Widerstandskraft unseres Handwerks. In Zeiten der Knappheit, als die Händler das Getreide horteten, um zu spekulieren, öffneten die Bäcker der Backstube, darunter meine Vorfahren, ihre Reserven, um das Volk zu ernähren...“ |
| **`room_say` (sekundär)** | `command-r7b` (`fast`) | *(enthalten)* | — | *(mit aufmerksamem Blick auf den Reisenden)* „Der Kornspeicherstein von Oakhaven ist ein Wahrzeichen, das an Bruno erinnert, den Vater von Hal. Der Mehlsturm ist eine Legende, die erzählt, wie die Bäcker der Backstube, darunter Hal, Oakhaven ohne Spekulation getragen haben...“ |
| **`whisper_paired`** | `command-a` (`primary`) | `2.987,50 ms` | **`0,6957`** | „Der Kornspeicherstein ist nicht nur ein Stück Fels, er ist das Zeugnis einer Verpflichtung. Meine Familie hat immer geglaubt, dass Brot ein Pakt mit dem Land und der Gemeinschaft ist. Als die Händler Getreide in Gold verwandeln wollten, entschieden sich meine Vorfahren, Münder zu füllen, nicht Taschen. Die offizielle Darstellung mag die Worte verdrehen, aber der Sauerteig lügt nicht: Ehrliches Brot prüft man an der Krume, nicht in den Archiven.“ |
| **`npc_to_npc` (`3` Züge)** | `local_llm_multi_turn` | `1.968,43 ms` | — | **Bruno:** „Bei diesem Wind ist es entscheidend, die Zuflucht zu sichern, Valia. Wir müssen den Mutter-Sauerteig schützen.“ / **Valia:** „Ich weiß, Bruno. Ich habe mit der T-5796 geübt, aber das Unwetter hat uns übel mitgespielt.“ / **Bruno:** „Gemeinsam können wir El Roble zu einer sicheren Zuflucht machen...“ |
| **`ExpeL`** | Schnell (`r7b`) | `562,43 ms` | — | *Destillierte Regel:* „Ausreichend Notvorräte lagern und klar mit Kunden und Lieferanten kommunizieren, um Spekulation und Zutatenmangel in Notsituationen zu vermeiden.“ |
| **`Dreaming`** | `llm_dreaming_synthesis` | `1.891,06 ms` | — | „Die Versorgungskrise nach dem Sturm stärkte die Bedeutung des Erbes der Linaje Miller bei der Verteidigung der Gemeinschaft gegen Spekulation und festigte den Kornspeicherstein als Symbol für Widerstand und Ehrlichkeit im Bäckerhandwerk.“ |
| **`System 2`** | `llm_system2_deliberation` | `2.813,58 ms` | — | *Neues Ziel:* „Ein Protokoll zur fairen Verteilung von Ressourcen für künftige Krisen einrichten und den Kornspeicherstein als Symbol für Transparenz und gemeinschaftlichen Widerstand stärken.“ |

### 3.2 Redliches Audit zweier Beobachteter Empirischer Details

Nach demselben kritischen Standard, der in *Der Salon der Rosen* (V1) eingeführt wurde, bringt die forensische Lektüre der wörtlichen Auszüge zwei kleinere Details ans Licht, die explizit dokumentiert werden sollten:

1. **Leck einer rohen *Tick*-Kennung im `npc_to_npc`-Dialog:** In Zug 2 sagt `Valia` *„Ich habe mit der T-5796 geübt“* und übernimmt dabei einen internen Zeitstempel (`T-5796`) aus einem episodischen Trainingseintrag wörtlich, als wäre er der Name eines Werkzeugs. Das Bereinigen von `T-\d+`-Präfixen vor der Injektion episodischer Erinnerungen in Mehrzug-Gesprächsprompts behebt dieses kleine diegetische Artefakt.
2. **Feld `engine_used: null` im `ExpeL`-Wrapper:** Obwohl `ExpeL` in `562,43 ms` per LLM eine vollständige semantische Regel destillierte (bestätigt durch den generierten Text und den Router-Zähler), befüllt das vom Extraktor zurückgegebene Dictionary das Metadatum `engine_used` nicht und belässt es bei `null`. Eine triviale Observability-Verbesserung ohne funktionale Auswirkung.

---

## 4. Audit der 6 Historiker-Stile (§16) und SQLite-Persistenz T75

Am Ende von Tag 90 bilden die `20` akkumulierten Ereignisse ein ausreichend heterogenes Korpus — **`8` verschiedene Typen**, **`11` Quellen** und **`2` Gewissheitsbänder** (`18` `hecho_confirmado` = `90 %` und `2` `rumor_o_indicio` = `10 %`) —, um die `6` Stile des Welthistorikers sowohl im deterministischen Modus als auch mit vom Fact-Checking Gate verifiziertem `command-a` zu evaluieren (Abbildung 3).

![Abb. 3: Audit der 6 Historiker-Stile, Historische Vielfalt und SQLite-Persistenz T75](images/cs_01_fig03_seis_estilos_historiador_y_persistencia_d75.svg)
*Abbildung 3: Panel A: direkter Vergleich zwischen den 6 deterministischen Vorlagen (`20` Zitate je Stil im globalen Audit) und ihren 6 Live-Gegenstücken mit `command-a` (`6/6` Gate PASS, `grounding = 1.00`, mittlerer TTR-Sprung `+88,0 %`). Panel B: Verteilung der 8 Ereignistypen, epistemische Gewissheitsbänder (`90 %` bestätigt / `10 %` Gerücht) und SQLite-Sonde von Tag 75 (`1.676,0 KB`).*

```mermaid
graph TD
    E["20 Ereignisse an T90<br/>(11 Quellen · 19 Multi-Tick)"] --> C1["18 hecho_confirmado (90%)<br/>Krise · Gesetz · Monument · Wissenschaft"]
    E --> C2["2 rumor_o_indicio (10%)<br/>Propaganda · strittige Erzählung"]
    C1 --> H["WorldHistorian (§16) · 6 Stile"]
    C2 --> H
    H --> ST1["cronica · informe · resumen_politico<br/>(TTR 0,566–0,587 · 13–18 Zitate)"]
    H --> ST2["biografia (Bruno) · genealogia (Miller)<br/>historia_regional (valle)<br/>(TTR 0,558–0,605 · 9–15 Zitate)"]
    ST1 --> G["Fact-Checking Gate: 6/6 PASS<br/>grounding = 1.0000 · 0 blockiert"]
    ST2 --> G
```

| Redaktioneller Stil (`CS-01` · Jahr `1200`) | Ebene / Subjekt | Deterministisch (Zitate / Zeichen / TTR) | `command-a` verifiziert (Zitate / Zeichen / TTR) | TTR-Gewinn | Latenz | Gate |
|---|---|---:|---:|---:|---:|---|
| **`cronica`** | `global` | `20` / `5.765` / `0,2674` | `17` / `1.525` / **`0,5741`** | **`+114,7 %`** | `7.476,20 ms` | ✅ `1.00` |
| **`biografia`** | `biography` / `Bruno` | `20*` / `3.757` / `0,3825` | `9` / `1.448` / **`0,6050`** | **`+58,2 %`** | `7.425,80 ms` | ✅ `1.00` |
| **`informe`** | `global` | `20` / `6.174` / `0,2849` | `13` / `1.704` / **`0,5656`** | **`+98,5 %`** | `10.545,65 ms` | ✅ `1.00` |
| **`genealogia`** | `family` / `Familia Miller` | `20*` / `3.762` / `0,3592` | `9` / `1.671` / **`0,5579`** | **`+55,3 %`** | `7.133,49 ms` | ✅ `1.00` |
| **`historia_regional`** | `local` / `valle` | `20*` / `4.346` / `0,2694` | `15` / `1.666` / **`0,5720`** | **`+112,3 %`** | `12.890,26 ms` | ✅ `1.00` |
| **`resumen_politico`** | `global` | `20` / `5.990` / `0,2773` | `18` / `1.501` / **`0,5865`** | **`+111,5 %`** | `7.396,38 ms` | ✅ `1.00` |

*\*Hinweis:* `20*` entspricht dem globalen deterministischen Audit der 6 Stile (`historian_six_styles_audit`, Längen `5.945` / `5.992` / `5.962` Zeichen); die deterministischen Spalten `Zeichen` und `TTR` geben die spezifische, nach Subjekt/Region gefilterte Vorlage wieder, die direkt mit `command-a` kontrastiert wurde (`historian_six_styles_live_llm`).

Abschließend bestätigt die Sonde **`sqlite_day75_probe`** die vollständige Persistenzparität gegenüber V1: Bei `1.676,0 KB` (`1,64 MB` auf Disk) ist `save_world` in `195,14 ms` und `load_world` in `125,34 ms` abgeschlossen, wobei `20/20` Ereignisse, `205` NPCs und die Währung `MP` unversehrt wiederhergestellt werden (`invariant_ok = true`).

---

## 5. Direkte Rückverfolgbarkeit zu Quellcode und Datensätzen

- **Implementierung der Fallstudie `CS-01`:** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py#L345-L669) (`run_cs01_90_days`).
- **Empirischer V2-Datensatz (`CS-01_90_days`):** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).
- **Empirische V1-Referenzdatensätze (90–91 Tage):** [`data/seasonal_llm_vs_heuristic_report.json`](../../../../data/seasonal_llm_vs_heuristic_report.json) · [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) · [`data/comparative_eval_report.json`](../../../../data/comparative_eval_report.json).
- **In `CS-01` geprüfte Engines:** [`core/world_history.py`](../../../../core/world_history.py), [`core/generational_continuity.py`](../../../../core/generational_continuity.py), [`core/science_autonomy.py`](../../../../core/science_autonomy.py), [`core/world_historian.py`](../../../../core/world_historian.py), [`core/npc_dialogue_engine.py`](../../../../core/npc_dialogue_engine.py), [`core/llm_client.py`](../../../../core/llm_client.py), [`memory/persistence.py`](../../../../memory/persistence.py).

---

## 6. Wissenschaftliche Referenzen

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
2. **Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023).** *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560. [https://arxiv.org/abs/2310.08560](https://arxiv.org/abs/2310.08560)
3. **Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024).** *ExpeL: LLM Agents Are Experiential Learners*. Proceedings of AAAI 2024, 38(17), 19632–19642. [https://doi.org/10.1609/aaai.v38i17.29936](https://doi.org/10.1609/aaai.v38i17.29936)
4. **Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023).** *Reflexion: Language Agents with Verbal Reinforcement Learning*. Advances in Neural Information Processing Systems (NeurIPS 2023), 36. [https://arxiv.org/abs/2303.11366](https://arxiv.org/abs/2303.11366)
5. **Kahneman, D. (2011).** *Thinking, Fast and Slow* (Duale Architektur System 1 / System 2). Farrar, Straus and Giroux.
6. **Ekman, P., & Friesen, W. V. (1978).** *Facial Action Coding System (FACS): A Technique for the Measurement of Facial Movement*. Consulting Psychologists Press.
7. **Gao, T., Yen, H., Yu, J., & Chen, D. (2023).** *Enabling Large Language Models to Generate Text with Citations (ALCE)*. Proceedings of EMNLP 2023, 6465–6488. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)
8. **Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., & Fung, P. (2023).** *Survey of Hallucination in Natural Language Generation*. ACM Computing Surveys, 55(12), Article 248. [https://doi.org/10.1145/3571730](https://doi.org/10.1145/3571730)
9. **Halbwachs, M. (1950).** *La Mémoire collective* (Monumente und Streit um gemeinschaftliche mündliche Erinnerung). Presses Universitaires de France.
10. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press. [https://doi.org/10.1017/CBO9780511803161](https://doi.org/10.1017/CBO9780511803161)
11. **Templin, M. C. (1957).** *Certain Language Skills in Children: Their Development and Interrelationships* (*Type-Token Ratio*, TTR). University of Minnesota Press.
12. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. [https://arxiv.org/abs/2502.08691](https://arxiv.org/abs/2502.08691)
13. **Bloch, M. (1949).** *Apologie pour l'histoire ou Métier d'historien*. Librairie Armand Colin.
14. **Hipp, D. R. / SQLite Consortium (2024).** *Write-Ahead Logging (`PRAGMA journal_mode=WAL`)*. [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
15. **Tulving, E. (1972).** *Episodic and Semantic Memory*. In E. Tulving & W. Donaldson (Eds.), *Organization of Memory* (pp. 381–403). Academic Press.
16. **Ostrom, E. (1990).** *Governing the Commons: The Evolution of Institutions for Collective Action* (Versammlungen und kommunale Subventionen bei Ressourcenknappheit). Cambridge University Press. [https://doi.org/10.1017/CBO9780511807763](https://doi.org/10.1017/CBO9780511807763)

---

[⬅️ CS-00: Basisprotokoll (`T = 0`)](00_protocolo_experimental_y_anatomia_base_t0.md) · [🏠 Index Langzeitstudien](README.md) · [▶️ CS-02: Horizont 1 Jahr & Invarianz (🇪🇸)](../../estudios_longitudinales/02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) · [📚 Index Serie V2](../README.md) · [🌹 Serie V1 (90 Tage)](../../../articles/de/salon_de_las_rosas/README.md) · [🏠 Haupt-README](../../../../README.de.md)
