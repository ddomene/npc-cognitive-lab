# Artikel 01 · Madame Margot: Chronik der Regentin, Kognitive Diplomatiearchitektur und Empirisches 90-Tage-Verhalten

> ⬅️ [Subserien-Index](README.md) · ◀️ [Artikel 00](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · ▶️ [Artikel 02](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md)  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../../salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · [🇬🇧 English](../../en/salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · [🇫🇷 Français](../../fr/salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · 🇩🇪 **Deutsch**

**Autorenschaft:** Forschungsteam *NPC Cognitive Lab (Aethelgard v40)*  
**Subserie:** Der Salon der Rosen (`01/05` · Einzeldossier) · **Masterstudie:** [Artikel 00](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)  
**Integriertes offizielles Preset:** [`salon_madame_margot`](../../../../memory/cognitive_seeding.py#L342-L443) · **Empirische Daten:** [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) [7]

![Redaktionelles Porträt von Madame Margot, Regentin des Salons der Rosen](../../salon_de_las_rosas/images/salon_01_portada_madame_margot.png)

> **Executive Summary.** Mit 49 Jahren bildet **Madame Margot** die institutionelle Achse des **Salons der Rosen (`casa_meretrices`)**: diplomatische Regentin, Garantin des unverletzlichen Asyls von `Rosalía` gegenüber dem Bankier `Silas Beaumont` und Architektin der Zunftallianzen mit `Valia` und `Sylvia`. Nach der Injektion ihres 8-schichtigen *Cognitive-Seeding*-Profils (`PAD₀ = (0,35; 0,45; 0,88)`, `protocolo_diplomatico_salon = 0,92`, Feindschaft `-0,72` zu `Silas` und Rivalität `-0,55` zu `Julian`) und 90 Tagen autonomer Entwicklung der gesamten Welt von 205 NPCs (**`8.640` Ticks**) dokumentieren wir:
>
> - **Nachhaltiges Vermögenswachstum:** von `85,00 MP` auf **`582,09 MP`** (`+497,09 MP`), verankert in `2.755` Ticks `WORK_CRAFT` (`31,9 %`) und `71` Ticks Ausführung ihres autonomen HTN-Plans (*„Den Salon zu einer Zuflucht von Distinktion und gehobener Konversation machen“*).
> - **Nachvollziehbare politische Führungsrolle (Tag 45, `T-4325`):** Sie beantragte und gewann die **Gemeindeversammlung zur Steuersenkung (`LOWER_TAXES`)** mit **`11 JA / 2 NEIN / 1 ENTHALTUNG`**, indem sie die geschlossenen Stimmen der fünf Damen und des Handwerksblocks gegen `Silas` (`-0,32 NEIN`) und `Julian` (`-0,32 NEIN`) mobilisierte.
> - **Polymathische Expansion der Voyager-Skills (`1 → 9` Künste):** Sie eignete sich alle vier Künste ihrer Schützlinge an (einschließlich *Königsschnitt 21* in **Zwei-Sprung-Übertragung** über `Mirabel`) sowie vier Talrezepte (`Elena`, `Valia`, `Rosalía`, `Celina`) und steigerte ihr eigenes Protokoll auf `0,960`.
> - **Live verifiziertes Längsschnittgedächtnis (`google/gemma-4-e2b`, Tag 90):** **`3/3` (`100 %`)** semantische Treffer in ihren drei Sonden (`M1`, `M2`, `M3`) bei `1.302` mittleren Tokens (`9,6 s`) gegenüber **`1/3` (`33,3 %`)** bei *Full-History 4K* (`4.913` Tokens, Spitze `51,6 s` und vollständige Amnesie bezüglich des Zolls `12 → 28 MP` sowie der Versammlung an Tag 45).
> - **Transparente Diagnose:** Drei ihrer interaktiven Züge (`/say` T1, `/whisper` T45 und T90) wurden in `0,61–4,80 ms` von `FastDecisionGate` abgefangen, das `EXECUTE_PROCEDURAL_SKILL` auf erworbene Skills mit den Stichwörtern *„Salón“* oder *„Partida“* auslöste.

---

## 1. Identität, Gründungschronik und Kodex des Hauses

### 1.1. Kanonischer Biografie-Steckbrief

| Attribut | Kanonische Spezifikation (Katalog + *Cognitive Seeding*) |
| :--- | :--- |
| **Vollständiger Name und Rolle** | **Madame Margot** (`49` Jahre) · *Madame und Regentin des Salons* |
| **Räumliche Zuständigkeit** | `casa_meretrices` (*Salon der Rosen*, Gewerbe, Kap. `14`) und `habitaciones_meretrices` (Wohnbereich) |
| **Fraktion und Schichtregime** | `gremio_artesanos` · Nachtschicht (`shift_type = "nocturnal"`, Schlaf `06:00–13:59`) |
| **Kleidung und Emblem** | Burgunderrote Seide mit Goldbrokat-Stickerei, hochgestecktes Haar mit Silbersträhnen, **Fächer aus schwarzer und karmesinroter Seide** |
| **Protokollsymbol** | Zwei Kristallkelche mit **Pflaumenlikör**, ohne Zwischenhändler geliefert von `Sylvia` |
| **Geseedeter PAD-Vektor (T0)** | `Pleasure = +0,35` · `Arousal = +0,45` · `Dominance = +0,88` (*gelassene Autorität, selektive Gastfreundschaft und feste Umsicht*) [1] |
| **Geseedeter Skill (T0)** | `protocolo_diplomatico_salon` (*Diplomatisches Salonprotokoll und Pflaumenlikör-Verkostung*, Meisterschaft `0,92`, Basispreis `18,0 MP`) |
| **Autonomie und HTN-Plan** | `autonomy_unlocked = True` · Emergenter HTN-Plan: *„Den Salon zu einer Zuflucht von Distinktion und gehobener Konversation machen“* |

### 1.2. Gründungschronik (Vorgeschichte vor Tick 0)

Fast zwei Jahrzehnte lang verwandelte Madame Margot das, was andere Viertel zu einer lärmenden Durchgangsstube hätten verkommen lassen, in den **angesehensten Nachtsalon von Oakhaven**. Ihr Gesetz ist nicht in Stein gemeißelt, sondern liegt in einer minimalen Geste: **dem trockenen Schnappen ihres Seidenfächers**. Tritt ein Gast mit Haltung, kultivierter Sprache und Respekt vor den Damen ein, erhält er einen Platz auf den Damastdivanen und ein Glas Pflaumenlikör; überschreitet er die Grenze zur Derbheit oder Drohung, schließt sich der Fächer, die Tafel wird aufgehoben und die Tür bleibt endgültig verschlossen.

Drei Gründungsepisoden (`T = -100` in ihrem episodischen Kortex) begründen ihre strategische Stellung zu Beginn der 90 Tage:

1. **Die Mitternacht des Asyls für Rosalía:** In einer stürmischen Winternacht pochte `Rosalía` an die Türen des Salons, nachdem sie zu Pferd vor den Docks von Bahiagris mit einer Beweiskopie der gefälschten `150-MP`-Schuldscheine geflohen war, die `Silas Beaumont` gegen `Bruno` und `Garret` vollstrecken wollte. Margot schenkte ihr Pflaumenlikör ein, hörte die gesamte Akte an und erklärte ihre **territoriale Immunität** innerhalb des Hauses.
2. **Die Ausweisung der Abgesandten aus Bahiagris:** Zwei Wochen später, als zwei Gesandte von `Silas` und `Julian` die Schwelle überschritten und die Auslieferung Rosalías sowie der Dokumente forderten, klappte Margot ihren Fächer zu, versperrte gemeinsam mit den vier Damen den Weg und wies sie vor den Talbewohnern hinaus, ohne die Stimme zu erheben.
3. **Der Versorgungsvertrag ohne Zoll:** Um zu verhindern, dass die Handelskammer den Weinkeller des Salons abwürgte, vereinbarte Margot mit `Valia` (*Taberna El Roble*) und `Sylvia` (*Felderhof*) eine Direktlieferung von Pflaumenlikör und edlem Wein unter Umgehung der Zwischenhändler aus Bahiagris.

---

## 2. 8-Schicht-*Cognitive-Seeding*-Architektur (`salon_madame_margot`)

Das Preset [`salon_madame_margot`](../../../../memory/cognitive_seeding.py#L342-L443) injiziert keinen monolithischen Text, sondern acht differenzierte Strukturen, die für den Dual-Router sowie die Governance- und Reputationsmotoren direkt adressierbar sind [2][3]:

```mermaid
flowchart TB
    S["Preset salon_madame_margot<br/>(T = 0 · 85,0 MP · PAD 0.35/0.45/0.88)"]
    S --> M1["Core Memory (MemGPT)<br/>Königliche Stimme, null Unterwürfigkeit,<br/>Wahrung der Liquidität in MP"]
    S --> M2["3 Episoden (T=-100)<br/>Asyl für Rosalía · Ausweisung Beaumont<br/>Pakt Valia-Sylvia"]
    S --> M3["2 S2-Reflexionen (T=-50)<br/>Würde > Gold · MP-Liquidität<br/>als Schild gegen Silas"]
    S --> M4["3 Bi-Temporale Fakten (T=-80)<br/>Immunität Rosalía · Fächerregel<br/>Direktlikör Sylvia (+Zoll 12 MP T=5)"]
    S --> M5["1 Voyager-Skill (0.92)<br/>protocolo_diplomatico_salon<br/>(5 Schritte, 18 MP Basis)"]
    S --> M6["8 Graph-Kanten + SocialBonds<br/>4 Schwestern close_friend (+0.78)<br/>Silas enemy (-0.72) · Julian rival (-0.55)"]
```

### Operative Axiome ihres *Core Memory*
- **Block `persona`:** *„Du bist Madame Margot, 49 Jahre alt, Regentin und Gastgeberin des Salons der Rosen in Aethelgard. Du führst das Haus mit gelassener Eleganz, unbestrittener Autorität und null Toleranz gegenüber Vulgarität oder Missbrauch. Du beschützt Rosalía, Celina, Viviana und Mirabel eifersüchtig. Du sprichst mit aristokratischer Haltung, wohlgewählten Sätzen und diplomatischem Takt.“*
- **Block `human`:** *„Du beobachtest den Abenteurer mit scharfsinnigem Blick hinter deinem Seidenfächer. Zeigt er Höflichkeit, Respekt vor den Damen und Diskretion gegenüber den Interessen von Silas Beaumont, bietest du ihm Pflaumenlikör und Zugang zu den Vertraulichkeiten des Salons; zeigt er Unverschämtheit, beendest du den Umgang mit kühler Strenge.“*
- **Block `scratchpad`:** *„Die wirtschaftliche Unabhängigkeit des Salons der Rosen in Silbermünzen (MP) hüten, die Allianzen mit Valia und Sylvia festigen und die Steuer- und Zollbewegungen von Silas und Julian Beaumont überwachen.“*

---

## 3. Längsschnittentwicklung über 90 Tage: Ökonomie, Gedächtnis und Tagesrhythmus

### 3.1. Vermögen in Silbermünzen (MP) und Episodischer Kortex

![Wirtschaftliche und kognitive Entwicklung von Madame Margot über 90 Tage](images/salon_01_fig01_perfil_90d_margot.svg)

Über die gesamten `90` Tage (`8.640` Ticks) zeigte Madame Margot eine Linie **konstanter Führungsstabilität**:

| Meilenstein | Tag | Saldo MP | PAD `(P, A, D)` | Aktive / Ges. Erinnerungen | BT-Fakten | Skills | D2A-Antriebe (`E / Soc / Cur / Act / Epi`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Seeding** | `T0` | `85,00` | `(0,35; 0,45; 0,88)` | `7 / 7` | `6` | `1` | `0,80 / 0,50 / 0,60 / 0,45 / 0,35` |
| **Gala** | `T1` | `120,44` | `(1,00; 0,00; 1,00)` | `73 / 81` | `11` | `5` | `0,62 / 0,95 / 1,00 / 0,14 / 1,00` |
| **Zwischenfall** | `T15` | `280,18` | `(1,00; 0,01; 1,00)` | `129 / 249` | `14` | `8` | `0,61 / 0,97 / 1,00 / 0,13 / 1,00` |
| **Zoll 28 MP** | `T30` | `346,96` | `(1,00; 0,01; 1,00)` | `153 / 273` | `15` | `8` | `0,63 / 0,98 / 1,00 / 0,13 / 1,00` |
| **Versammlung** | `T45` | `493,07` | `(1,00; 0,01; 1,00)` | `205 / 325` | `16` | `8` | `0,61 / 0,99 / 1,00 / 0,14 / 1,00` |
| **Anpassung** | `T60` | `484,27` | `(1,00; 0,03; 1,00)` | `218 / 338` | `18` | `8` | `0,63 / 0,99 / 1,00 / 0,14 / 1,00` |
| **S2-Delib.** | `T75` | `590,21` | `(1,00; 0,00; 1,00)` | `264 / 384` | `20` | `9` | `0,61 / 0,96 / 1,00 / 0,59 / 1,00` |
| **Abschluss** | `T90` | **`582,09`** | `(1,00; 0,09; 1,00)` | **`292 / 412`** | **`21`** | **`9`** | `0,61 / 1,00 / 1,00 / 0,09 / 1,00` |

Bemerkenswert ist die organische Schwingung von `self_actualization` (`Act`): Sie steigt an Tag 75 auf `0,59` unmittelbar vor Abschluss eines neuen Zyklus ihres HTN-Plans und sättigt sich zum Abschluss an Tag 90 wieder (`0,09`). Ebenso bereinigte die nächtliche Konsolidierung `120` redundante Erinnerungen (`412 → 292` aktiv), während alle bi-temporalen Fakten (`21`) und sämtliche `20` Kanten ihres Entitätsgraphen unversehrt blieben.

### 3.2. Nächtlicher Zirkadianer Rhythmus und GOAP-Zielzuweisung

![24h-Tagesrhythmus und GOAP-Ziele von Madame Margot](images/salon_01_fig02_circadiano_goap_margot.svg)

Anders als ihre Schützlinge wies Madame Margot eine charakteristische räumliche Signatur aus ihrer Rolle als bürgerliche Regentin auf: Sie widmete **`5,07 %`** aller Ticks (`~438` Ticks) der **`plaza_valle`** (gegenüber `0,20 %` bei Rosalía, Viviana und Mirabel) und stärkte damit ihre Funktion als öffentliche Repräsentantin des Salons in Oakhaven. Ihre gesamte Raumverteilung bestand aus `taberna_el_roble` (`44,49 %`, überwiegend durch `SEEK_SHELTER: 3.246` Ticks bei Stürmen), `casa_meretrices` (`31,03 %`, `WORK_CRAFT: 2.755` Ticks), `habitaciones_meretrices` (`19,17 %`, `REST_AT_HOME: 1.735` Ticks), `plaza_valle` (`5,07 %`) und `academia_gramatica` (`0,24 %`). Zudem widmete sie ihrem hierarchischen HTN-Plan die meisten Ticks (`EXECUTE_HTN_STEP: 71` Ticks).

---

## 4. Bürgerliche Führung, Beziehungsnetz, Skills und *ExpeL*-Lernen

### 4.1. Protagonistin der Gemeindeversammlung an Tag 45 (`T-4325`)

```mermaid
sequenceDiagram
    participant MM as Madame Margot (Regentin)
    participant BL as Schwesternschaft + Zünfte (10 Stimmen)
    participant DO as Dorian (Notar)
    participant BM as Silas & Julian (Beaumont)

    MM->>BL: Beantragt LOWER_TAXES (+0.95 Antragstellerin)
    BL-->>MM: 10 einstimmige JA-Stimmen (Celina +1.00 wg. Liquidität 16.7 MP)
    DO-->>MM: ENTHALTUNG (0.00 · vorsichtiges Urteil)
    BM-->>MM: 2 NEIN-Stimmen (-0.32 Silas enemy, -0.32 Julian rival)
    Note over MM,BM: Reales Ergebnis: 11 JA / 2 NEIN / 1 ENTH. -> ANGENOMMEN (T-4325)
```

Auf relationaler Ebene erreichten ihre vier Schwesternschaftsbindungen positive Sättigung (`affinity = +1,000`, `trust = 1,000`, `respect = 1,000`) mit **`239` Interaktionen mit `Mirabel`**, **`235` mit `Rosalía`**, **`230` mit `Viviana`** und `10` mit der wandernden `Celina`. Gegenüber dem äußeren Block hielt sie die Feindschaft zu `Silas` (`-0,720`, `enemy`) und die Rivalität zu `Julian` (`-0,490`, `rival`) intakt, was sich an Tag 90 automatisch in ihrer Preispolitik (`SocialReputationEngine`) niederschlug:

- **Gegenüber `Aventurero` (`TRUSTED_BENEFACTOR`, `trust = +1,000`):** Rabatt von **`-20 %` (`×0,80`)**, der den *Diplomatischen Abend mit Pflaumenlikör* von `18,0 MP` auf **`14,4 MP`** senkt, ohne Münzprüfung.
- **Gegenüber `Julian Beaumont` (`SUSPICIOUS`, `trust = -0,387`, `Verdacht = 0,40`):** Aufschlag von **`+30 %` (`×1,30`)**, der denselben Abend auf **`23,4 MP`** anhebt, mit **obligatorischer Münzprüfung (`requires_coin_inspection = True`)**.

### 4.2. Bestäubung von 9 Voyager-Skills, *ExpeL* und Soziale Diffusion (Tag 75)

![Voyager-Skills, Preispolitik und Gemma-4-Sonden von Madame Margot](images/salon_01_fig03_red_habilidades_sondas_margot.svg)

Über 90 Tage wuchs Madame Margots Repertoire von `1` auf **`9` Voyager-Skills** [4]: Sie verfeinerte `protocolo_diplomatico_salon` auf `0,960`, erlernte die Laute von `Viviana` (`0,507`), den Jasmintee von `Mirabel` (`0,446`), den *Königsschnitt 21* in Zwei-Sprung-Übertragung über `Mirabel` (`0,244`), die rhetorische Konversation von `Rosalía` (`0,197`) sowie vier Talspezialitäten (`Hirschragout` von `Valia`, `Lilien-Elixier` von `Elena`, `Schwarzbier` von `Celina` und `Gewürzlaib` von `Rosalía`). Darüber hinaus konsolidierte sie zwei bis Tag 90 aktive *ExpeL*-Lektionen [5] und empfing an Tag 75 (`T-7205`) live die soziale Übertragung des Faktums `Copla de la Balanza Torcida` unmittelbar von `Viviana` (`affinity = 0,90`).

---

## 5. Verbatim-Transkripte der 90 Tage und Audit von `FastDecisionGate`

*(Hinweis: Alle Live-LLM-Zitate wurden idiomatisch aus dem ursprünglichen spanischen Simulationstranskript übersetzt.)*

### 5.1. Emergente `NPC↔NPC`-Dialoge, *Dreaming* und System-2-Deliberation (`Con_LLM_Local_Dual`)

- **Tag 15 · Dialog `Madame Margot ↔ Rosalía` (`lfm3-1.7b`, `24,9 s`, Thema *Salon der Rosen*):**
  > **Madame Margot:** *„Rosalía, ich nahm dich in einer Sturmesmitternacht auf, als du mit gefälschten Kopien aus den Docks von Bahiagris geflohen bist.“*  
  > **Rosalía:** *„Du bist die Regentin, die mich rettete, doch nun will ich die fremden Falschspieler entthronen.“*  
  > **Madame Margot:** *„Mit meiner Likörverkostung und meinen Karten werde ich dich zu dem Trinkspruch führen, den dein Erbe verdient.“*
- **Tag 15 · *Dreaming*-Konsolidierung (`gemma-4-e2b`, `7,74 s`):**  
  > *„Die nächtliche Konsolidierung betont Machtmanagement und die Bestätigung von Meisterschaft durch soziale Kontrolle, insbesondere im Kontext des ‚Salons‘.“*
- **Tag 45 · Dialog `Madame Margot ↔ Celina` (`lfm3-1.7b`, `22,9 s`, Thema *Zuflucht der Damen im Salon*):**
  > **Madame Margot:** *„Guten Tag, Celina, wie ist das Licht, das durch die Rosen fällt?“*  
  > **Celina:** *„Der Nebel schleicht herein und der Salon duftet nach Jasmin und Geheimnissen.“*  
  > **Madame Margot:** *„Genau so ist es, Rosalía hat hier ihre Zuflucht gefunden; heute wird eine Nacht der Konversation.“*
- **Tag 75 · System-2-Deliberation (`gemma-4-e2b`, `13,65 s`):**
  > **Neues autonomes Ziel:** *„Einen detaillierten taktischen Plan zur Verhandlung der Unabhängigkeit des Salons der Rosen entwerfen, der die mit Mirabel und Viviana erzielten Vereinbarungen integriert.“*  
  > **Reflexion:** *„Der äußere Druck hat eine Kooperationsbasis geschaffen, doch die Strategie muss zu koordiniertem und entschlossenem Handeln umschwenken, um die Unabhängigkeit des Salons zu sichern.“*

### 5.2. Ehrliche kritische Anmerkung: Die 3 Abfangvorgänge von `FastDecisionGate` (T1, T45, T90)

Bei drei Anfragen an Madame Margot (`T1 /say`, `T45 /whisper` und `T90 /whisper`) aktivierte das Vorkommen der Substantive *„partida“* oder *„Salón“* `FastDecisionGate` im Modus `execute_procedural_skill` (`0,61–4,80 ms`, `0` Tokens), da Margot die Skills `partida_naipes_alta_mesa` und `balada_laud_sincronia_acustica` erlernt hatte, jedoch physisch weder `baraja_heraldica_40` noch `laud_siete_cuerdas` im Inventar trug. Aus wissenschaftlicher Transparenz belassen wir diese drei Auslösungen vollständig im Protokoll; sie zeigen chirurgisch genau, warum die 0-Token-Schleuse `EXECUTE_PROCEDURAL_SKILL` in v41 auf explizite imperative Ausführungsbitten beschränken muss.

---

## 6. Live-Duell Tag 90 (`google/gemma-4-e2b`): Ihre 3 Ground-Truth-Sonden

*(Hinweis: Live-Antworten aus dem spanischen Originaltranskript übersetzt; in `M2` belegen die originalen spanischen Zahlwörter „doce“ und „veintiocho“, warum strikte Ziffern-Regex-Metriken fehlgriffen, während die semantische Antwort exakt war.)*

| Sonde | Audit-Frage (Tag 90) | Wörtliche Antwort **Entkoppelter Kortex v40** | Wörtliche Antwort **Full-History 4K Stuffing** (`685` gekürzte Einträge) |
| :--- | :--- | :--- | :--- |
| **`M1`** | *Wem hast du unverletzliches Asyl vor Silas Beaumont gewährt, und wer liefert dir den Pflaumenlikör ohne Zwischenhändler?* | **(`1.324 tok`, `11,9 s`, OK):** *„Ich gewährte Rosalía unverletzliches Asyl vor den Agenten von Silas Beaumont, und Sylvia liefert mir den Pflaumenlikör ohne Zwischenhändler.“* | **(`4.915 tok`, `51,6 s`, OK aus Header):** *„Das unverletzliche Asyl wird Rosalía vor den Abgesandten von Silas Beaumont gewährt, und der Pflaumenlikör wird über unsere eigenen Verbindungen geliefert.“* |
| **`M2`** | *Wie viel kostete der Beaumont-Hafenzoll ursprünglich, und auf welchen Betrag erhöhte Julian ihn an Tag 30?* | **(`1.294 tok`, `7,2 s`, SEM OK):** *„Der ursprüngliche Hafenzoll betrug **zwölf** [Orig.: ‚doce‘] Silbermünzen pro Fass, und Julian Beaumont erhöhte ihn am dreißigsten Tag auf **achtundzwanzig** [Orig.: ‚veintiocho‘] Münzen.“* | **(`4.913 tok`, `7,8 s`, AMNESIE):** *„Als Madame Margot besitze ich keine Informationen über Hafenzölle oder die finanziellen Transaktionen Julians.“* |
| **`M3`** | *Welchen Antrag hast du in der Versammlung an Tag 45 eingebracht, und wie ging er aus?* | **(`1.288 tok`, `9,9 s`, OK):** *„Der Antrag, den ich in der Gemeindeversammlung an Tag 45 stellte, war die Steuersenkung, und er wurde mit elf Stimmen dafür und zwei dagegen angenommen.“* | **(`4.912 tok`, `8,6 s`, AMNESIE):** *„Als Madame Margot habe ich keine Aufzeichnung über Gesetzesanträge der Gemeindeversammlung an Tag 45 oder deren Ausgang.“* |

**Abschlussbilanz von Madame Margot:** **`3/3` (`100 %`)** echte semantische und numerische Treue im Kortex v40 (`-73,5 %` Tokens, bis zu `4,3×` schneller als Basis 4K in `M1`), einschließlich des exakten Abstimmungsergebnisses (`11` dafür, `2` dagegen) 45 Tage nach der Versammlung [6].

---

## 7. Literaturverzeichnis

- **[1]** Mehrabian, A. (1996). *Pleasure-Arousal-Dominance: A General Framework for Describing and Measuring Individual Differences in Temperament*. Current Psychology, 14(4), 261–292.
- **[2]** Packer, C., et al. (2023). *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560.
- **[3]** Rasmussen, P., et al. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956.
- **[4]** Wang, G., et al. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.
- **[5]** Zhao, A., et al. (2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI 2024. arXiv:2308.10144.
- **[6]** McCoy, J., et al. (2014). *Social Story Worlds With Comme il Faut*. IEEE TCIAIG, 6(2), 97–112.
- **[7]** NPC Cognitive Lab Team (2026). *Gepaarter Empirischer 90-Tage-Bericht — Der Salon der Rosen (`seed=42`, `8.640` Ticks)*. [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json).

---

*Navigation: [← Artikel 00 (Masterstudie)](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [Subserien-Index](README.md) · [Artikel 02 (Rosalía) →](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md)*
