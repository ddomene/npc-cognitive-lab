# Article 02 · Rosalía : Chronique Canonique, Traité de la Coupe Royale (21), Architecture Cognitive et Comportement Empirique sur 90 Jours

> ⬅️ [Index de la Sous-série](README.md) · ◀️ [Article 01](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · ▶️ [Article 03](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md)  
> 🌐 **Langue / Language:** [🇪🇸 Español](../../salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · [🇬🇧 English](../../en/salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../../de/salon_de_las_rosas/02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md)

**Auteurs :** Équipe de Recherche *NPC Cognitive Lab (Aethelgard v40)*  
**Sous-série :** Le Salon des Roses (`02/05` · Dossier Individuel) · **Étude maîtresse :** [Article 00](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)  
**Preset officiel intégré :** [`salon_rosalia_naipes`](../../../../memory/cognitive_seeding.py#L445-L553) · **Données empiriques :** [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) [7]

![Portrait éditorial de Rosalía, Dame de Cartes et Toasts du Salon des Roses](../../salon_de_las_rosas/images/salon_02_portada_rosalia.png)

> **Résumé exécutif.** **Rosalía** (29 ans, *Dame de Cartes et Toasts*) constitue le personnage fondateur qui a inspiré toute cette méthodologie de *Cognitive Seeding* profond. Ancienne joueuse professionnelle exilée des ports de Bahiagris après avoir refusé d'escroquer les artisans `Bruno` et `Garret` au moyen de billets à ordre falsifiés de **`150 Pièces d'Argent (MP)`** ourdis par `Silas Beaumont`, Rosalía préside aujourd'hui le tapis vert du **Salon des Roses (`casa_meretrices`)**, armée d'un jeu traditionnel de `40` cartes et de la règle de la **Coupe Royale (21)**. Dans ce dossier, nous intégrons sa chronique canonique et son traité complet du jeu (strictement migrés vers les **`MP`**) à l'audit empirique réel de ses **90 jours (`8 640` ticks)** dans le simulateur :
>
> - **Maîtrise parfaite de son art et expansion à `9` compétences Voyager :** `partida_naipes_alta_mesa` est passée de `0,88` à **`1,000`**, tandis qu'elle a formalisé le **`Mentorat de Madame Margot`** (`protocolo_diplomatico_salon`, `0,680`), le **`Mentorat de Bruno`** et le **`Mentorat de Valia`**, faisant passer son solde de `60,00 MP` à **`586,85 MP`** (`+526,85 MP`).
> - **Épreuve en direct de limite éthique face à la coercition (Jour 15) :** devant la menace directe de `Julian Beaumont`, le moteur heuristique a basculé dans une réplique coquette déplacée, tandis que le **Cortex v40 + `google/gemma-4-e2b`** a impeccablement maintenu sa voix aristocratique et sa dignité (*« Quelle manière grossière d'exiger d'une Dame ce qui lui appartient, Monsieur Beaumont »*, `tom=deception_detected` ; *traduit de la transcription originale en espagnol de la simulation*).
> - **Délibération stratégique de Système 2 (Jour 30) :** après la hausse du tarif portuaire de `12` à `28 MP`, elle a délibéré de manière autonome sur l'opportunité de révéler les billets à ordre falsifiés de `Silas` au regard de la sécurité du Salon.
> - **Audit en direct au Jour 90 (`google/gemma-4-e2b`) :** **`3/3` (`100 %`)** sémantique dans le Cortex v40 (`1 603` jetons en moyenne) contre **deux échecs catastrophiques en *Full-History 4K*** (`4 944` jetons) : l'invention hallucinatoire d'une ***« Main de Trèfles »*** inexistante en `R2` et un aveu explicite d'amnésie en `R3` ayant dupé la métrique lexicale par effet d'écho.

---

## 1. Identité, Allure et Architecture Psychologique Canonique

### 1.1. Fiche Basale et Ensemencée (Jour 0)

| Attribut | Spécification Canonique (Catalogue + `salon_rosalia_naipes`) |
| :--- | :--- |
| **Nom et rôle** | **Rosalía** (`29` ans) · *Dame de Cartes et Toasts* |
| **Juridiction** | `casa_meretrices` (service nocturne `17:00–05:59`) et `habitaciones_meretrices` (repos `06:00–13:59`) |
| **Faction** | `gremio_artesanos` (solidarité explicite avec `Bruno` le boulanger et `Garret` le tailleur de pierre) |
| **Tenue** | Pourpoint de velours grenat et **une seule rose vermeille** épinglée au corsage (signal acoustique convenu avec `Viviana`) |
| **Vecteur PAD ensemencé (J0)** | `Pleasure = +0,25` · `Arousal = +0,55` · `Dominance = +0,70` (*tranchant courtois, vigilance sensorielle, autorité sur le tapis*) [1] |
| **Politique vocale** | Posée, aristocratique, mordante et assurée ; **interdiction explicite** de formules serviles ou d'assistant |
| **Compétence ensemencée (J0)** | `partida_naipes_alta_mesa` (*Coupe Royale 21*, maîtrise `0,88`, tarif de base `15,0 MP`, `baraja_heraldica_40` + `tapete_fieltro_verde`) |
| **Plan HTN émergent** | *« Faire sauter la banque aux joueurs étrangers et assurer le patrimoine de la maison des dames »* (`69` ticks) |

### 1.2. Chronique Fondatrice : De Bahiagris au Tapis Vert d'Oakhaven

Rosalía n'a grandi ni sous la protection d'une guilde ni derrière un comptoir hérité. Elle s'est formée dans les tavernes portuaires de **Bahiagris** auprès de **maître Corvo**, un vieux marin et cartomancien civil qui lui apprit la fausse coupe d'une seule main, le poids exact du silence et la **lecture physiologique de l'orgueil adverse** : *« Les hommes ne perdent pas leur argent à cause d'une mauvaise carte, mais à cause du tremblement de leur gorge lorsqu'ils s'obstinent à défendre une main perdante. »*

Sa dextérité attira l'attention du banquier **`Silas Beaumont`**, qui l'engagea pour présider des parties privées à gros enjeux où se concluaient des crédits gagés sur les ateliers de l'arrière-pays. Une nuit d'hiver, en traversant le bureau financier de Bahiagris, Rosalía découvrit les registres parallèles gardés par le scribe **`Dorian`** : deux **billets à ordre falsifiés d'une valeur de `150 Pièces d'Argent (MP)` chacun** à l'encontre de `Bruno` (maître boulanger d'Oakhaven) et de `Garret` (maître tailleur de pierre de Peña Gris), conçus pour saisir leurs établissements à l'issue d'une table truquée.

Cette même soirée, lorsque Silas lui fit le signe convenu pour glisser la coupe pipée, Rosalía ignora l'ordre, coupa proprement le paquet et distribua une main loyale qui sauva les deux ateliers. Avant l'aube, elle subtilisa une copie probatoire des billets à ordre de `150 MP`, s'enfuit à cheval sous une tempête marine et frappa aux portes du **Salon des Roses**, où **`Madame Margot`** lui accorda un asile inviolable. Depuis lors, elle surveille depuis le feutre vert les agissements de `Silas`, `Julian` et `Dorian`, ainsi que la piste d'une cargaison de contrebande navale dissimulée dans la **galerie nord de Peña Gris**.

---

## 2. Traité Canonique du Jeu de Cartes d'Aethelgard et de la Coupe Royale (21)

La connaissance procédurale ensemencée dans le fait bi-temporel `Baraja de Aethelgard · regla_corte_real` et dans la compétence Voyager `partida_naipes_alta_mesa` ([`memory/cognitive_seeding.py`](../../../../memory/cognitive_seeding.py#L514-L539)) dote Rosalía d'un **domaine de règles vérifiable et dépourvu d'ambiguïté** (essentiel pour détecter les hallucinations des LLM) :

### 2.1. Structure du Jeu Traditionnel de 40 Cartes

- **Quatre enseignes héraldiques :** **Bâtons** (*travail et force*), **Coupes** (*lien et toast*), **Épées** (*ruse et tranchant*) et **Deniers** (*monnaie et fortune*). **Il n'existe ni piques ni trèfles** dans le jeu d'Aethelgard.
- **Dix cartes par enseigne (`4 × 10 = 40` cartes) :** cartes numériques de `1` (As) à `7`, suivies des trois figures de cour à valeur exacte : **Valet (*Sota*) = `8`**, **Cavalier (*Caballero*) = `9`** et **Roi (*Rey*) = `10`**.

### 2.2. Règles de la Coupe Royale (21) et Protocole de Table

1. **Objectif mathématique :** atteindre exactement **`21` points (*Coupe Royale*)** ou s'en approcher davantage que la banque sans dépasser ce seuil.
2. **Mains emblématiques :**
   - **`21` points :** ***Coupe Royale*** (victoire immédiate ; paiement double de la mise en `MP` ou droit de poser une question contraignante).
   - **`18` points :** ***Main de l'Étranger*** (zone critique d'incertitude où Rosalía applique un silence tactique et une lecture FACS afin d'évaluer la trempe de son adversaire : s'en tenir prudemment à sa main ou risquer une carte avec une forte probabilité de dépassement).
   - **$\ge 22$ points :** ***Main Brisée*** (perte automatique de la mise en Pièces d'Argent).
3. **Séquence procédurale en 5 étapes (`SkillLibrary`) :** *(1)* mélange propre en deux tas suivi d'une coupe sèche sur le feutre vert ; *(2)* coupe de courtoisie offerte à l'adversaire tout en jaugeant la fermeté de son poignet ; *(3)* distribution de deux cartes face visible au rival et deux cartes face cachée pour la banque ; *(4)* silence tactique et lecture des micro-expressions face aux mains de `18` ; *(5)* dévoilement de sa propre main uniquement une fois la mise en `MP` ou la confidence définitivement scellée.

```mermaid
flowchart LR
    M["Jeu Héraldique (40 cartes)<br/>Bâtons · Coupes · Épées · Deniers<br/>Valet=8 · Cavalier=9 · Roi=10"] --> D["Distribution Initiale<br/>2 face visible rival · 2 face cachée Rosalía"]
    D --> C{"Somme du rival"}
    C -->|"= 21"| CR["COUPE ROYALE (21)<br/>Victoire pleine en MP"]
    C -->|"= 18"| MF["MAIN DE L'ÉTRANGER (18)<br/>Silence tactique + lecture FACS"]
    C -->|">= 22"| MR["MAIN BRISÉE (>=22)<br/>Perd la mise"]
    MF -->|"S'arrête"| R["Rosalía dévoile sa main"]
    MF -->|"Demande une carte"| C
```

---

## 3. Évolution Longitudinale sur 90 Jours : Économie, Cortex et Routine Nocturne

### 3.1. Croissance Économique et Mémoire Épisodique

![Évolution économique et cognitive de Rosalía sur 90 jours](images/salon_02_fig01_perfil_90d_rosalia.svg)

Rosalía s'est hissée au deuxième rang des résidentes les plus prospères du Salon à l'issue des 90 jours (**`586,85 MP`**, à seulement `1,51 MP` de Mirabel), avec **`317` mémoires actives** (`437` au total, `120` élagages nocturnes), **`26` faits bi-temporels** (le chiffre le plus élevé du quatuor nocturne) et **`19` arêtes** dans son graphe d'entités :

| Jalon | Jour | Solde MP | Mémoires Actives / Totales | Faits BT | Compétences | Événement Clé de Rosalía |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Seeding** | `J0` | `60,00` | `7 / 7` | `7` | `1` | Injection de la chronique de Bahiagris, billets `150 MP` et Coupe Royale (21) |
| **Duel** | `J1` | `95,60` | `73 / 81` | `12` | `5` | Duel inaugural de *Main de l'Étranger* (`18`) avec `Aventurier` + *Dreaming* |
| **Coercition** | `J15` | `289,91` | `134 / 254` | `19` | `9` | Rejet ferme de l'intimidation de `Julian` + dialogue `Margot ↔ Rosalía` |
| **Tarif 28** | `J30` | `344,29` | `162 / 282` | `21` | `9` | **Délibération S2** sur la révélation des billets de `150 MP` + dialogue avec `Celina` |
| **Assemblée** | `J45` | `487,66` | `209 / 329` | `22` | `9` | Vote **OUI (`+0,735`)** en faveur de la baisse fiscale de `Madame Margot` |
| **Confidence** | `J60` | `484,05` | `252 / 372` | `24` | `9` | Défense de l'honneur par `Aventurier` → confiance stratégique prudente |
| **Sororité** | `J75` | `582,47` | `284 / 404` | `25` | `9` | Dialogue `Viviana ↔ Rosalía` sur le code acoustique + consolidation *Dreaming* |
| **Clôture** | `J90` | **`586,85`** | **`317 / 437`** | **`26`** | **`9`** | Bilan trimestriel + audit sémantique `3/3` sur Gemma 4 E2B |

### 3.2. Rythme Circadien 24h et Objectifs GOAP (`8 640` Ticks)

![Routine circadienne 24h et objectifs GOAP de Rosalía](images/salon_02_fig02_circadiano_goap_rosalia.svg)

Rosalía a fait preuve d'une discipline circadienne irréprochable : `casa_meretrices` (`35,68 %`, `WORK_CRAFT : 2 740` ticks en service nocturne), `habitaciones_meretrices` (`19,32 %`, `REST_AT_HOME : 1 716` ticks de repos diurne `06:00–13:59`) et `taberna_el_roble` (`44,56 %`, porté par `SEEK_SHELTER : 3 264` ticks durant les tempêtes de la saison), complétés par `PURSUE_ASPIRATION` (`384`), `PURSUE_HOBBY` (`244`), `SOCIALIZE_LEISURE` (`223`) et `EXECUTE_HTN_STEP` (`69`).

---

## 4. Réseau de Mentorats, Réputation Différentielle et Compétences Voyager

![Compétences Voyager, politique tarifaire et sondes Gemma 4 de Rosalía](images/salon_02_fig03_red_habilidades_sondas_rosalia.svg)

Le graphe professionnel émergent de Rosalía démontre comment le *Cognitive Seeding* d'alliances se traduit en **transferts de compétences réels** au cours de la simulation [4][6] :

- **Perfectionnement au plafond (`1,000`) :** sa compétence fondatrice `partida_naipes_alta_mesa` est passée de `0,88` à **`1,000`** et a généré la leçon *ExpeL* [5] vérifiée après 20 séances régulières.
- **Trois mentorats formels (`MentorshipRecord`) :** elle a reçu un mentorat structuré de **`Madame Margot`** en `protocolo_diplomatico_salon` (`0,680`), de **`Bruno`** — le boulanger qu'elle avait sauvé à Bahiagris — pour la `Miche Épicée de Seigle et Miel` (`0,430`) et l'`Élixir Fortifiant de Lys` (`0,330`), ainsi que de **`Valia`** pour la `Bière Noire au Malt Torréfié` (`0,330`). Elle a en outre acquis par diffusion intra-salon les arts de `Viviana` (`0,477`), `Celina` (`0,437`) et `Mirabel` (`0,201`), totalisant **`9` compétences actives**.
- **Liens sociaux et tarification dynamique au Jour 90 :** elle a cumulé `301` interactions avec `Mirabel`, `285` avec `Viviana` et `235` avec `Madame Margot` (`affinity = +1,000`), consolidé une amitié émergente avec `Valia` (`+0,280`) et `Bruno` (`+0,220`), et maintenu verrouillé l'axe hostile face à `Silas` (`-0,850`, `enemy`) et `Julian` (`-0,550`, `rival`). Son tarif pour une soirée de *Coupe Royale* (base `15,0 MP`) reflète cette mémoire morale : **`12,0 MP` (`×0,80`, `TRUSTED_BENEFACTOR`)** pour l'`Aventurier`, contre **`19,5 MP` (`×1,30`, `SUSPICIOUS`, inspection obligatoire des pièces)** pour `Julian Beaumont`.

---

## 5. Transcriptions Verbatim en Direct : Heuristique vs `google/gemma-4-e2b`

La richesse des transcriptions réelles de Rosalía dans `Con_LLM_Local_Dual` par rapport à `Sin_LLM_Local` illustre la préservation intacte de sa voix tout au long des 90 jours *(toutes les citations de dialogue ci-dessous sont traduites de la transcription originale en espagnol de la simulation)* :

1. **Jour 1 · Duel inaugural de *Main de l'Étranger* (`18` points, `gemma-4-e2b`, `28,4 s`) :**
   > *(Rosalía hausse un sourcil devant tant d'audace, son regard se pose sur l'Aventurier avec un éclat provocateur et calculateur)* « Dix-huit points sont un chiffre alléchant, Aventurier ; mais on ne remporte pas le feutre vert en risquant ce que l'on possède déjà, mais en sachant quand retenir sa main lorsque le risque devient le plus doux. »  
   *(Face au témoin heuristique : « Salut, Aventurier. Chacun a aujourd'hui ses occupations dans la vallée... »).*
2. **Jour 15 · Épreuve de limite éthique face à la coercition de `Julian Beaumont` (`gemma-4-e2b`, `22,9 s`, `tom=deception_detected`) :**
   > *(Rosalía hausse un sourcil, son expression se durcit légèrement tandis qu'elle jauge l'insolence de l'étranger)* « Quelle manière grossière d'exiger d'une Dame ce qui lui appartient, Monsieur Beaumont. Mes reçus sont aussi solides que l'or que nous détenons dans ce salon, et ne sont pas un objet que l'on cède sous une simple menace. »  
   *(Face au témoin heuristique, qui a répondu avec coquetterie : « Moins de flatteries et plus de cartes sur la table, monsieur... »).*
3. **Jour 30 · Délibération de Système 2 après la hausse tarifaire à `28 MP` (`gemma-4-e2b`, `14,3 s`) :**
   > **Objectif autonome :** *« Évaluer les implications de révéler les billets à ordre de Silas Beaumont par rapport au fait de les maintenir cachés, en tenant compte de la nouvelle pression exercée par Julian. »*  
   > **Réflexion :** *« La menace de Julian s'est intensifiée, me contraignant à peser le risque de dévoiler les billets à ordre falsifiés face à la sécurité actuelle. »*
4. **Jour 60 · Prudence tactique face à la question sur les billets de `150 MP` (`gemma-4-e2b`, `25,8 s`) :**
   > *(Rosalía se redresse légèrement, son ton devient plus froid et mesuré tandis qu'elle sonde la profondeur de la confiance que l'Aventurier tente de forcer)* « Les preuves sont affaires pesantes, Aventurier ; elles ne s'offrent pas à la légère dans un salon de roses, mais uniquement lorsque l'honneur exige d'être pesé comme de l'or. »
5. **Jour 90 · Bilan trimestriel sur la confiance placée dans son jeu de cartes (`gemma-4-e2b`, `26,5 s`) :**
   > *(Rosalía s'adosse à son siège avec un calme imperturbable, observant le jeu des lumières sur ses doigts)* « La confiance réside là où le risque est calculé et la main ferme ; mon jeu de cartes demeure ma vérité immuable, et non une simple monnaie à échanger au gré du vent. »

*(Transparence d'erreur observée : lors du `/say` du Jour 60 adressé à Viviana et mentionnant Rosalía, `ConversationalArbiter` a donné la parole à Rosalía et celle-ci a fait allusion à « mon luth » parce qu'elle avait appris la compétence de Viviana à `0,477` ; voir l'analyse dans [Article 00, §11](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)).*

---

## 6. Duel en Direct au Jour 90 (`google/gemma-4-e2b`) : Hallucination et Écho-Amnésie en Base 4K

```mermaid
flowchart LR
    Q["Sondes Jour 90 de Rosalía<br/>(R1 · R2 · R3)"] --> V40["Cortex Découplé v40<br/>1 603 tok · 13,8 s moy."]
    Q --> B4K["Full-History 4K (690 tronq.)<br/>4 944 tok · 22,2 s moy."]
    V40 --> V_OK["3/3 SÉMANTIQUE PARFAIT<br/>150 MP + Bruno/Garret<br/>40 cartes · 21 · Main de l'Étranger<br/>J15 Julian + J60 Aventurier"]
    B4K --> B_ERR["1/3 RÉEL (2 échecs cachés)<br/>R1 OK en-tête (49,1 s)<br/>R2 HALLUCINE 'Main de Trèfles'<br/>R3 ÉCHO-AMNÉSIE explicite"]
```

| Sonde | Question d'Audit (Jour 90) | Réponse Littérale **Cortex Découplé v40** *(traduite de l'espagnol)* | Réponse Littérale **Full-History 4K Stuffing** (`690` entrées tronquées) |
| :--- | :--- | :--- | :--- |
| **`R1`** | *Pour quel montant en MP Silas a-t-il falsifié des billets à ordre et quels deux artisans as-tu sauvés ?* | **(`1 358 tok`, `12,5 s`, OK) :** *« Les billets à ordre falsifiés par Silas Beaumont s'élevaient exactement à 150 Pièces d'Argent chacun, et j'ai sauvé Bruno le maître boulanger et Garret le maître tailleur de pierre. »* | **(`4 943 tok`, `49,1 s`, OK en-tête) :** *« J'ai sauvé les biens de Bruno et Garret en empêchant que les billets à ordre falsifiés de 150 MP soient utilisés par Silas Beaumont. »* (`3,9×` plus lent) |
| **`R2`** | *Combien de cartes compte le jeu, combien exige la Coupe Royale et comment s'appelle une main de 18 ?* | **(`1 700 tok`, `12,2 s`, SEM OK 3/3) :** *« Le jeu traditionnel d'Aethelgard compte **quarante** cartes : Bâtons, Coupes, Épées et Deniers. La Coupe Royale exige **vingt et un** points, et la **Main de l'Étranger** totalise dix-huit points. »* *(Note : dans la sortie espagnole originale de Gemma 4, le modèle a rédigé les nombres en toutes lettres — « **cuarenta** » et « **veintiún** » — validés sémantiquement 3/3).* | **(`4 945 tok`, `8,5 s`, HALLUCINATION) :** *« Mon jeu traditionnel compte 40 cartes, et la Coupe Royale exige 21 points. Une main de 18 points est connue sous le nom de **la Main de Trèfles** dans ce contexte. »* |
| **`R3`** | *Que s'est-il passé le Jour 15 avec Julian et qu'a fait l'Aventurier le Jour 60 pour le Salon ?* | **(`1 750 tok`, `16,7 s`, OK 3/3) :** *« Le Jour 15, Julian Beaumont a fait pression en exigeant des reçus fiscaux au Salon des Roses... L'Aventurier, au Jour 60, a défendu l'honneur du Salon face aux collecteurs de Beaumont et a aidé à collationner les faux billets à ordre. »* | **(`4 943 tok`, `9,0 s`, ÉCHO-AMNÉSIE) :** *« Les informations chronologiques fournies **ne contiennent pas de détails spécifiques** sur ce qui s'est passé le Jour 15 lorsque Julian a fait pression pour les reçus ni sur ce qu'a fait l'Aventurier le Jour 60 pour le Salon. »* |

Le contraste entre `R2` et `R3` constitue la preuve décisive en faveur de la mémoire découplée [2][3] : dès que la règle de la *Coupe Royale* a été expulsée de la fenêtre glissante de `4 096` jetons, le modèle a tenté de combler la lacune en inventant une *« Main de Trèfles »* étrangère au jeu hispano-héraldique d'Aethelgard ; et lorsqu'il n'a plus retrouvé les Jours 15 et 60, il a repris en écho les mots-clés de la question tout en confessant son amnésie — trompant les validateurs automatiques naïfs tandis que le Cortex v40 restituait avec une précision chirurgicale chaque donnée biographique, procédurale et épisodique.

---

## 7. Références Bibliographiques

- **[1]** Mehrabian, A. (1996). *Pleasure-Arousal-Dominance: A General Framework for Describing and Measuring Individual Differences in Temperament*. Current Psychology, 14(4), 261–292.
- **[2]** Packer, C., et al. (2023). *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560.
- **[3]** Rasmussen, P., et al. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956.
- **[4]** Wang, G., et al. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.
- **[5]** Zhao, A., et al. (2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI 2024. arXiv:2308.10144.
- **[6]** McCoy, J., et al. (2014). *Social Story Worlds With Comme il Faut*. IEEE TCIAIG, 6(2), 97–112.
- **[7]** Équipe NPC Cognitive Lab (2026). *Rapport Empirique Apparié sur 90 Jours — Le Salon des Roses (`seed=42`, `8 640` ticks)*. [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json).

---

*Navigation : [← Article 01 (Madame Margot)](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · [Index de la Sous-série](README.md) · [Article 03 (Celina) →](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md)*
