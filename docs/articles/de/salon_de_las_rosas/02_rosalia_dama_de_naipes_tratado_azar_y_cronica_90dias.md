# Artikel 02 · Rosalía: Kanonische Chronik, Traktat des Königsschnitts (21), Kognitive Architektur und Empirisches 90-Tage-Verhalten

> ⬅️ [Subserien-Index](README.md) · ◀️ [Artikel 01](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · ▶️ [Artikel 03](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md)  
> 🌐 **Sprache / Language:** [🇪🇸 Español](../../salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · [🇬🇧 English](../../en/salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · [🇫🇷 Français](../../fr/salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · 🇩🇪 **Deutsch**

**Autorenschaft:** Forschungsteam *NPC Cognitive Lab (Aethelgard v40)*  
**Subserie:** Der Salon der Rosen (`02/05` · Einzeldossier) · **Masterstudie:** [Artikel 00](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)  
**Integriertes offizielles Preset:** [`salon_rosalia_naipes`](../../../../memory/cognitive_seeding.py#L445-L553) · **Empirische Daten:** [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) [7]

![Redaktionelles Porträt von Rosalía, Dame der Karten und Trinksprüche im Salon der Rosen](../../salon_de_las_rosas/images/salon_02_portada_rosalia.png)

> **Executive Summary.** **Rosalía** (29 Jahre, *Dame der Karten und Trinksprüche*) ist die Ursprungsfigur, die diese gesamte Methodik des tiefen *Cognitive Seeding* inspirierte. Als ehemalige Falschspielerin aus den Häfen von Bahiagris verbannt, nachdem sie sich weigerte, die Handwerker `Bruno` und `Garret` mit gefälschten Schuldscheinen über **`150 Silbermünzen (MP)`** von `Silas Beaumont` zu betrügen, führt Rosalía heute den grünen Spieltisch im **Salon der Rosen (`casa_meretrices`)** — bewaffnet mit einem traditionellen `40`-Blatt-Deck und der Regel des **Königsschnitts (21)**. In diesem Dossier verbinden wir ihre kanonische Chronik und ihr vollständiges Spieltraktat (strikt auf **`MP`** migriert) mit dem realen empirischen Audit ihrer **90 Tage (`8.640` Ticks)** im Simulator:
>
> - **Perfekte Meisterschaft ihrer Kunst und Expansion auf `9` Voyager-Skills:** `partida_naipes_alta_mesa` stieg von `0,88` auf **`1,000`**, während sie formale **`Mentorschaft von Madame Margot`** (`protocolo_diplomatico_salon`, `0,680`), **`Mentorschaft von Bruno`** und **`Mentorschaft von Valia`** abschloss und ihr Vermögen von `60,00 MP` auf **`586,85 MP`** (`+526,85 MP`) vervielfachte.
> - **Live-Test der ethischen Grenze gegenüber Nötigung (Tag 15):** Angesichts der direkten Drohung von `Julian Beaumont` rutschte der heuristische Motor in eine unpassend kokette Vorlage ab, während **Kortex v40 + `google/gemma-4-e2b`** ihre aristokratische Stimme und Würde tadellos wahrte (*„Welch grobe Art, von einer Dame das zu fordern, was ihr gehört, Herr Beaumont“*, `tom=deception_detected`).
> - **Strategische System-2-Deliberation (Tag 30):** Nach der Zollerhöhung von `12` auf `28 MP` wog sie autonom ab, ob sie die gefälschten Schuldscheine von `Silas` offenlegen oder die Sicherheit des Salons vorziehen sollte.
> - **Live-Audit Tag 90 (`google/gemma-4-e2b`):** **`3/3` (`100 %`)** semantisch im Kortex v40 (`1.603` mittlere Tokens) gegenüber **zwei katastrophalen Ausfällen in *Full-History 4K*** (`4.944` Tokens): der halluzinatorischen Erfindung einer nicht existierenden ***„Kreuz-Hand“ (*Mano de Tréboles*)*** in `R2` sowie einem expliziten Amnesie-Eingeständnis in `R3`, das die lexikalische Metrik durch Echo täuschte.

---

## 1. Identität, Auftreten und Kanonische Psychologische Architektur

### 1.1. Basis- und Seeding-Steckbrief (Tag 0)

| Attribut | Kanonische Spezifikation (Katalog + `salon_rosalia_naipes`) |
| :--- | :--- |
| **Name und Rolle** | **Rosalía** (`29` Jahre) · *Dame der Karten und Trinksprüche* |
| **Zuständigkeit** | `casa_meretrices` (Nachtschicht `17:00–05:59`) und `habitaciones_meretrices` (Ruhe `06:00–13:59`) |
| **Fraktion** | `gremio_artesanos` (explizite Solidarität mit `Bruno` dem Bäcker und `Garret` dem Steinmetz) |
| **Kleidung** | Granatrotes Samtwams und **eine einzelne zinnoberrote Rose** am Mieder (akustisches Signal mit `Viviana`) |
| **Geseedeter PAD-Vektor (T0)** | `Pleasure = +0,25` · `Arousal = +0,55` · `Dominance = +0,70` (*höfliche Schärfe, sensorische Wachsamkeit, Autorität am Filz*) [1] |
| **Stimmenpolitik** | Ruhig, aristokratisch, bissig und selbstsicher; **ausdrückliches Verbot** unterwürfiger oder assistentenhafter Floskeln |
| **Geseedeter Skill (T0)** | `partida_naipes_alta_mesa` (*Königsschnitt 21*, Meisterschaft `0,88`, Basis `15,0 MP`, `baraja_heraldica_40` + `tapete_fieltro_verde`) |
| **Emergenter HTN-Plan** | *„Die fremden Falschspieler entthronen und das Erbe des Hauses der Damen sichern“* (`69` Ticks) |

### 1.2. Gründungschronik: Von Bahiagris zum Grünen Filz von Oakhaven

Rosalía wuchs weder im Schutz einer Zunft noch hinter einem ererbten Ladentisch auf. Sie lernte ihr Handwerk in den Hafenschenken von **Bahiagris** bei **Meister Corvo**, einem alten Seemann und zivilen Kartenleger, der ihr den einhändigen falschen Schnitt, das präzise Gewicht der Stille und das **physiologische Lesen rivalisierenden Stolzes** beibrachte: *„Männer verlieren ihr Silber nicht wegen einer schlechten Karte, sondern wegen des Zitterns ihrer Kehle, wenn sie ein verlorenes Blatt zu halten versuchen.“*

Ihre Fingerfertigkeit weckte das Interesse des Bankiers **`Silas Beaumont`**, der sie für private Hochrisiko-Partien anheuerte, an denen Kredite auf Werkstätten des Landesinneren verhandelt wurden. In einer Winternacht entdeckte Rosalía beim Durchqueren des Finanzkontors von Bahiagris die vom Schreiber **`Dorian`** gehüteten Parallelbücher: zwei **gefälschte Schuldscheine über je `150 Silbermünzen (MP)`** gegen `Bruno` (Bäckermeister in Oakhaven) und `Garret` (Obersteinmetz von Peña Gris), entworfen, um deren Betriebe nach einer gezinkten Partie zu pfänden.

Noch am selben Abend, als Silas ihr das vereinbarte Zeichen für den gezinkten Schnitt gab, ignorierte Rosalía den Befehl, hob den Stapel sauber ab und gab ein ehrliches Blatt, das beide Werkstätten rettete. Vor Morgengrauen entwendete sie eine Beweiskopie der `150-MP`-Schuldscheine, floh zu Pferd durch einen Seesturm und klopfte an die Pforten des **Salons der Rosen**, wo **`Madame Margot`** ihr unverletzliches Asyl gewährte. Seither beobachtet sie vom grünen Filz aus die Züge von `Silas`, `Julian` und `Dorian` sowie die Spur eines im **Nordschacht von Peña Gris** versteckten Schmuggelverstecks.

---

## 2. Kanonisches Traktat des Decks von Aethelgard und des Königsschnitts (21)

Das im bi-temporalen Faktum `Baraja de Aethelgard · regla_corte_real` und im Voyager-Skill `partida_naipes_alta_mesa` ([`memory/cognitive_seeding.py`](../../../../memory/cognitive_seeding.py#L514-L539)) geseedete prozedurale Wissen stattet Rosalía mit einer **eindeutig prüfbaren Regeldomäne** aus (entscheidend zur Halluzinationserkennung in LLMs):

### 2.1. Struktur des Traditionellen 40-Blatt-Decks

- **Vier heraldische Farben:** **Stäbe (*Bastos*)** (*Arbeit und Kraft*), **Kelche (*Copas*)** (*Bindung und Trinkspruch*), **Schwerter (*Espadas*)** (*List und Schneide*) und **Münzen (*Oros*)** (*Silber und Glück*). **Es existieren weder Pik noch Kreuz** im Deck von Aethelgard.
- **Zehn Karten pro Farbe (`4 × 10 = 40` Blätter):** Zahlenkarten `1` (Ass) bis `7`, gefolgt von den drei Hofkarten mit festem Wert: **Bube (*Sota*) = `8`**, **Ritter (*Caballero*) = `9`** und **König (*Rey*) = `10`**.

### 2.2. Regeln des Königsschnitts (21) und Tischprotokoll

1. **Mathematisches Ziel:** exakt **`21` Punkte (*Königsschnitt* / *Corte Real*)** erreichen oder näher als die Bank herankommen, ohne die Schwelle zu überschreiten.
2. **Emblematische Hände:**
   - **`21` Punkte:** ***Königsschnitt*** (*Corte Real* — sofortiger Sieg; doppelte Auszahlung des Einsatzes in `MP` oder Recht auf eine verbindliche Frage).
   - **`18` Punkte:** ***Hand des Fremden*** (*Mano del Forastero* — kritische Unsicherheitszone, in der Rosalía taktisches Schweigen und FACS-Lesung anwendet, um die Nervenstärke des Gegners zu prüfen: vorsichtig halten oder ein weiteres Blatt mit hohem Bruchrisiko ziehen).
   - **$\ge 22$ Punkte:** ***Gebrochene Hand*** (*Mano Rota* — automatischer Verlust des Einsatzes in Silbermünzen).
3. **5-stufige Prozedursequenz (`SkillLibrary`):** *(1)* sauberes Mischen in zwei Hälften mit trockenem Schnitt auf grünem Filz; *(2)* höfliches Abhebenlassen des Gegners zur Prüfung der Pulsruhe; *(3)* Austeilen zweier offener Blätter an den Gegner und zweier verdeckter für die Bank; *(4)* taktisches Schweigen und Mikroexpressions-Lesung bei `18`-Punkte-Händen; *(5)* Aufdecken des eigenen Blatts erst nach Besiegelung des `MP`-Einsatzes oder der Vertraulichkeit.

```mermaid
flowchart LR
    M["Heraldisches Deck (40 Blätter)<br/>Stäbe · Kelche · Schwerter · Münzen<br/>Bube=8 · Ritter=9 · König=10"] --> D["Erstausteilung<br/>2 offen Gegner · 2 verdeckt Rosalía"]
    D --> C{"Summe des Gegners"}
    C -->|"= 21"| CR["KÖNIGSSCHNITT (21)<br/>Voller Sieg in MP"]
    C -->|"= 18"| MF["HAND DES FREMDEN (18)<br/>Taktisches Schweigen + FACS-Lesung"]
    C -->|">= 22"| MR["GEBROCHENE HAND (>=22)<br/>Einsatz verloren"]
    MF -->|"Hält"| R["Rosalía deckt ihr Blatt auf"]
    MF -->|"Zieht Blatt"| C
```

---

## 3. Längsschnittentwicklung über 90 Tage: Ökonomie, Kortex und Nachtroutine

### 3.1. Wirtschaftswachstum und Episodisches Gedächtnis

![Wirtschaftliche und kognitive Entwicklung von Rosalía über 90 Tage](images/salon_02_fig01_perfil_90d_rosalia.svg)

Rosalía schloss als zweitwohlhabendste Bewohnerin des Salons nach 90 Tagen ab (**`586,85 MP`**, nur `1,51 MP` hinter Mirabel), mit **`317` aktiven Erinnerungen** (`437` insgesamt, `120` nächtliche Prunings), **`26` bi-temporalen Fakten** (Höchstwert im Nachtquartett) und **`19` Kanten** in ihrem Entitätsgraphen:

| Meilenstein | Tag | Saldo MP | Aktive / Ges. Erinnerungen | BT-Fakten | Skills | Schlüsselereignis von Rosalía |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Seeding** | `T0` | `60,00` | `7 / 7` | `7` | `1` | Injektion der Bahiagris-Chronik, `150-MP`-Schuldscheine und Königsschnitt (21) |
| **Duell** | `T1` | `95,60` | `73 / 81` | `12` | `5` | Eröffnungsduell *Hand des Fremden* (`18`) mit `Aventurero` + *Dreaming* |
| **Nötigung** | `T15` | `289,91` | `134 / 254` | `19` | `9` | Entschlossene Zurückweisung von `Julians` Drohung + Dialog `Margot ↔ Rosalía` |
| **Zoll 28** | `T30` | `344,29` | `162 / 282` | `21` | `9` | **S2-Deliberation** zur Offenlegung der `150-MP`-Schuldscheine + Dialog mit `Celina` |
| **Versammlung** | `T45` | `487,66` | `209 / 329` | `22` | `9` | **JA-Stimme (`+0,735`)** für `Madame Margots` Steuersenkung |
| **Vertraulichkeit** | `T60` | `484,05` | `252 / 372` | `24` | `9` | Ehrenverteidigung durch `Aventurero` → kluges strategisches Vertrauen |
| **Schwesternschaft** | `T75` | `582,47` | `284 / 404` | `25` | `9` | Dialog `Viviana ↔ Rosalía` über Akustik-Code + *Dreaming*-Konsolidierung |
| **Abschluss** | `T90` | **`586,85`** | **`317 / 437`** | **`26`** | **`9`** | Quartalsbilanz + `3/3` semantisches Audit in Gemma 4 E2B |

### 3.2. 24h-Tagesrhythmus und GOAP-Ziele (`8.640` Ticks)

![24h-Tagesrhythmus und GOAP-Ziele von Rosalía](images/salon_02_fig02_circadiano_goap_rosalia.svg)

Rosalía zeigte tadellose zirkadiane Disziplin: `casa_meretrices` (`35,68 %`, `WORK_CRAFT: 2.740` Ticks in der Nachtschicht), `habitaciones_meretrices` (`19,32 %`, `REST_AT_HOME: 1.716` Ticks Tagesschlaf `06:00–13:59`) und `taberna_el_roble` (`44,56 %`, getrieben von `SEEK_SHELTER: 3.264` Ticks bei Saisonstürmen), ergänzt durch `PURSUE_ASPIRATION` (`384`), `PURSUE_HOBBY` (`244`), `SOCIALIZE_LEISURE` (`223`) und `EXECUTE_HTN_STEP` (`69`).

---

## 4. Mentorschaftsnetz, Differenzielle Reputation und Voyager-Skills

![Voyager-Skills, Preispolitik und Gemma-4-Sonden von Rosalía](images/salon_02_fig03_red_habilidades_sondas_rosalia.svg)

Rosalías emergenter Berufsgraph belegt, wie sich *Cognitive Seeding* von Allianzen in **reale Skill-Übertragungen** während der Simulation übersetzt [4][6]:

- **Perfektionierung bis ans Limit (`1,000`):** Ihr Gründungsskill `partida_naipes_alta_mesa` stieg von `0,88` auf **`1,000`** und erzeugte nach 20 regulären Sitzungen die verifizierte *ExpeL*-Lektion [5].
- **Drei formale Mentorschaften (`MentorshipRecord`):** Sie erhielt strukturierte Mentorschaft von **`Madame Margot`** in `protocolo_diplomatico_salon` (`0,680`), von **`Bruno`** — dem Bäcker, den sie in Bahiagris rettete — in `Gewürzlaib aus Roggen und Honig` (`0,430`) und `Stärkendes Lilien-Elixier` (`0,330`), sowie von **`Valia`** in `Schwarzbier aus Röstmalz` (`0,330`). Zusätzlich erwarb sie durch Intra-Salon-Diffusion die Künste von `Viviana` (`0,477`), `Celina` (`0,437`) und `Mirabel` (`0,201`) — insgesamt **`9` aktive Skills**.
- **Soziale Bindungen und dynamische Preise an Tag 90:** Sie sammelte `301` Interaktionen mit `Mirabel`, `285` mit `Viviana` und `235` mit `Madame Margot` (`affinity = +1,000`), festigte emergente Freundschaften mit `Valia` (`+0,280`) und `Bruno` (`+0,220`) und hielt die feindliche Achse gegenüber `Silas` (`-0,850`, `enemy`) und `Julian` (`-0,550`, `rival`) fest verriegelt. Ihr Tarif für einen *Königsschnitt*-Abend (Basis `15,0 MP`) spiegelt dieses moralische Gedächtnis wider: **`12,0 MP` (`×0,80`, `TRUSTED_BENEFACTOR`)** für den `Aventurero` gegenüber **`19,5 MP` (`×1,30`, `SUSPICIOUS`, obligatorische Münzprüfung)** für `Julian Beaumont`.

---

## 5. Live-Verbatim-Transkripte: Heuristik vs. `google/gemma-4-e2b`

*(Hinweis: Live-Antworten idiomatisch aus dem ursprünglichen spanischen Simulationstranskript übersetzt.)*

Die Ausdruckstiefe von Rosalías realen Transkripten in `Con_LLM_Local_Dual` gegenüber `Sin_LLM_Local` belegt die ungebrochene Wahrung ihrer Stimme über 90 Tage:

1. **Tag 1 · Eröffnungsduell *Hand des Fremden* (`18` Punkte, `gemma-4-e2b`, `28,4 s`):**
   > *(Rosalía zieht angesichts der Kühnheit eine Braue hoch, ihr Blick ruht mit herausforderndem, kalkulierendem Glanz auf dem Abenteurer)* „Achtzehn Punkte sind eine verlockende Zahl, Abenteurer; doch am Filz gewinnt man nicht, indem man riskiert, was man bereits hält, sondern indem man weiß, wann die Hand stillhält, wenn das Risiko am süßesten lockt.“  
   *(Gegenüber der heuristischen Kontrolle: „Seid gegrüßt, Abenteurer. Jeder hat heute seine Pflichten im Tal…“).*
2. **Tag 15 · Test der ethischen Grenze gegen `Julian Beaumonts` Nötigung (`gemma-4-e2b`, `22,9 s`, `tom=deception_detected`):**
   > *(Rosalía hebt eine Braue, ihr Ausdruck verhärtet sich leicht, während sie die Unverschämtheit des Fremden taxiert)* „Welch grobe Art, von einer Dame das zu fordern, was ihr gehört, Herr Beaumont. Meine Belege sind so solide wie das Gold, das wir in diesem Salon besitzen, und kein Gegenstand, den man bloßer Drohung ausliefert.“  
   *(Gegenüber der heuristischen Kontrolle, die kokett erwiderte: „Weniger Schmeicheleien und mehr Karten auf den Tisch, mein Herr…“).*
3. **Tag 30 · System-2-Deliberation nach der Zollerhöhung auf `28 MP` (`gemma-4-e2b`, `14,3 s`):**
   > **Autonomes Ziel:** *„Die Folgen einer Offenlegung der Schuldscheine von Silas Beaumont gegenüber ihrer Geheimhaltung abwägen, unter Berücksichtigung des neuen Drucks durch Julian.“*  
   > **Reflexion:** *„Julians Drohung ist eskaliert und zwingt mich, das Risiko einer Enthüllung der gefälschten Schuldscheine gegen die gegenwärtige Sicherheit abzuwägen.“*
4. **Tag 60 · Taktische Umsicht auf die Frage nach den `150-MP`-Schuldscheinen (`gemma-4-e2b`, `25,8 s`):**
   > *(Rosalía richtet sich leicht auf, ihr Ton wird kühler und gemessener, während sie die Tiefe des Vertrauens prüft, das der Abenteurer erzwingen will)* „Beweise sind schwerwiegende Dinge, Abenteurer; man reicht sie nicht leichtfertig in einem Rosensalon herum, sondern erst dann, wenn die Ehre verlangt, sie wie Gold abzuwägen.“
5. **Tag 90 · Quartalsbilanz über das Vertrauen im Kartenspiel (`gemma-4-e2b`, `26,5 s`):**
   > *(Rosalía lehnt sich mit unerschütterlicher Ruhe zurück und beobachtet das Lichtspiel über ihren Fingern)* „Vertrauen wohnt dort, wo das Risiko berechnet und die Hand ruhig ist; mein Deck bleibt meine unveränderliche Wahrheit, keine bloße Münze, die man nach dem Wind wechselt.“

*(Transparenz zu einem beobachteten Fehler: Beim `/say` an Tag 60 an Viviana, das Rosalía erwähnte, gab `ConversationalArbiter` Rosalía das Wort, worauf sie auf „meine Laute“ verwies, da sie Vivianas Skill auf `0,477` erlernt hatte; siehe Analyse in [Artikel 00, §11](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md#11-ehrliche-diagnose-von-4-realen-architekturanomalien-v41-roadmap)).*

---

## 6. Live-Duell Tag 90 (`google/gemma-4-e2b`): Halluzination und Echo-Amnesie in Basis 4K

```mermaid
flowchart LR
    Q["Tag-90-Sonden von Rosalía<br/>(R1 · R2 · R3)"] --> V40["Entkoppelter Kortex v40<br/>1.603 tok · 13,8 s Mittel"]
    Q --> B4K["Full-History 4K (690 gekürzt)<br/>4.944 tok · 22,2 s Mittel"]
    V40 --> V_OK["3/3 PERFEKT SEMANTISCH<br/>150 MP + Bruno/Garret<br/>40 Blätter · 21 · Hand des Fremden<br/>T15 Julian + T60 Aventurero"]
    B4K --> B_ERR["1/3 REAL (2 verdeckte Fehler)<br/>R1 OK Header (49,1 s)<br/>R2 HALLUZINIERT 'Kreuz-Hand'<br/>R3 Explizite ECHO-AMNESIE"]
```

*(Hinweis: In `R2` schrieb der Kortex v40 im spanischen Original „cuarenta“ und „veintiún“ als ausgeschriebene Zahlwörter, weshalb nur die semantische Prüfung die volle 3/3-Genauigkeit korrekt erfasst.)*

| Sonde | Audit-Frage (Tag 90) | Wörtliche Antwort **Entkoppelter Kortex v40** | Wörtliche Antwort **Full-History 4K Stuffing** (`690` gekürzte Einträge) |
| :--- | :--- | :--- | :--- |
| **`R1`** | *Über welche Summe in MP fälschte Silas Schuldscheine, und welche beiden Handwerker hast du gerettet?* | **(`1.358 tok`, `12,5 s`, OK):** *„Die von Silas Beaumont gefälschten Schuldscheine beliefen sich auf exakt 150 Silbermünzen pro Stück, und ich rettete Bruno den Bäckermeister sowie Garret den Obersteinmetz.“* | **(`4.943 tok`, `49,1 s`, OK Header):** *„Ich rettete die Güter von Bruno und Garret, indem ich verhinderte, dass die gefälschten 150-MP-Schuldscheine von Silas Beaumont eingesetzt wurden.“* (`3,9×` langsamer) |
| **`R2`** | *Wie viele Karten hat das Deck, wie viel verlangt der Königsschnitt und wie heißt eine 18er-Hand?* | **(`1.700 tok`, `12,2 s`, SEM OK 3/3):** *„Das traditionelle Deck von Aethelgard besteht aus **vierzig** [Orig.: ‚cuarenta‘] Blättern: Stäbe, Kelche, Schwerter und Münzen. Der Königsschnitt erfordert **einundzwanzig** [Orig.: ‚veintiún‘] Punkte, und die **Hand des Fremden** [*Mano del Forastero*] zählt achtzehn Punkte.“* | **(`4.945 tok`, `8,5 s`, HALLUZINATION):** *„Mein traditionelles Deck besteht aus 40 Blättern, und der Königsschnitt erfordert 21 Punkte. Eine 18-Punkte-Hand ist in diesem Zusammenhang als **die Kreuz-Hand** [*la Mano de Tréboles*] bekannt.“* |
| **`R3`** | *Was geschah an Tag 15 mit Julian, und was tat der Abenteurer an Tag 60 für den Salon?* | **(`1.750 tok`, `16,7 s`, OK 3/3):** *„An Tag 15 übte Julian Beaumont im Salon der Rosen Druck aus und forderte Steuerbelege… Der Abenteurer verteidigte an Tag 60 die Ehre des Salons gegen Beaumonts Steuereintreiber und half beim Abgleich der gefälschten Schuldscheine.“* | **(`4.943 tok`, `9,0 s`, ECHO-AMNESIE):** *„Die bereitgestellte chronologische Information **enthält keine spezifischen Details** darüber, was an Tag 15 geschah, als Julian Belege forderte, noch was der Abenteurer an Tag 60 für den Salon tat.“* |

Der Kontrast zwischen `R2` und `R3` liefert den schlagenden Beweis zugunsten entkoppelten Gedächtnisses [2][3]: Sobald die Regel des *Königsschnitts* aus dem gleitenden `4.096`-Token-Fenster verdrängt war, füllte das Modell die Lücke mit einer dem spanisch-heraldischen Deck von Aethelgard völlig fremden *„Kreuz-Hand“* (*Mano de Tréboles*); und als es die Tage 15 und 60 vergessen hatte, wiederholte es schlicht die Schlüsselwörter der Frage, um seine Amnesie zu erklären — was naive automatische Prüfer täuschte, während der Kortex v40 jedes biografische, prozedurale und episodische Detail präzise zurückholte.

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

*Navigation: [← Artikel 01 (Madame Margot)](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · [Subserien-Index](README.md) · [Artikel 03 (Celina) →](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md)*
