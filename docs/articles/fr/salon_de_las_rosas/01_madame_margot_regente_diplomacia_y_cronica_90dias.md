# Article 01 · Madame Margot : Chronique de la Régente, Architecture Cognitive de Diplomatie et Comportement Empirique sur 90 Jours

> ⬅️ [Index de la sous-série](README.md) · ◀️ [Article 00](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · ▶️ [Article 02](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md)  
> 🌐 **Langue / Language:** [🇪🇸 Español](../../salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · [🇬🇧 English](../../en/salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../../de/salon_de_las_rosas/01_madame_margot_regente_diplomacia_y_cronica_90dias.md)

**Auteurs :** Équipe de Recherche *NPC Cognitive Lab (Aethelgard v40)*  
**Sous-série :** Le Salon des Roses (`01/05` · Dossier Individuel) · **Étude maîtresse :** [Article 00](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)  
**Préréglage officiel intégré :** [`salon_madame_margot`](../../../../memory/cognitive_seeding.py#L342-L443) · **Données empiriques :** [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) [7]

![Portrait éditorial de Madame Margot, Régente du Salon des Roses](../../salon_de_las_rosas/images/salon_01_portada_madame_margot.png)

> **Résumé exécutif.** À 49 ans, **Madame Margot** constitue l'axe institutionnel du **Salon des Roses (`casa_meretrices`)** : régente diplomatique, garante de l'asile inviolable de `Rosalía` face au banquier `Silas Beaumont` et architecte des alliances corporatives avec `Valia` et `Sylvia`. En injectant son profil de *Cognitive Seeding* en 8 couches (`PAD₀ = (0,35 ; 0,45 ; 0,88)`, `protocolo_diplomatico_salon = 0,92`, inimitié `−0,72` envers `Silas` et rivalité `−0,55` envers `Julian`) et en laissant évoluer le monde complet de 205 PNJ pendant **90 jours (`8 640` ticks)**, nous documentons :
>
> - **Croissance patrimoniale soutenue :** de `85,00 MP` à **`582,09 MP`** (`+497,09 MP`), ancrée sur `2 755` ticks de `WORK_CRAFT` (`31,9 %`) et `71` ticks d'exécution de son plan autonome HTN (*« Faire du Salon un refuge de distinction et de haute conversation »*).
> - **Leadership politique auditable (Jour 45, `T-4325`) :** a proposé et remporté l'**Assemblée Communale de Baisse Fiscale (`LOWER_TAXES`)** par **`11 OUI / 2 NON / 1 ABSTENTION`**, mobilisant le vote unanime des cinq dames et du bloc artisanal contre `Silas` (`−0,32 NON`) et `Julian` (`−0,32 NON`).
> - **Expansion polymathe de compétences Voyager (`1 → 9` arts) :** a absorbé les quatre arts de ses protégées (y compris la *Cour Royale 21* par transmission en **deux sauts** via `Mirabel`) ainsi que quatre recettes de la vallée (`Elena`, `Valia`, `Rosalía`, `Celina`), portant son propre protocole à `0,960`.
> - **Mémoire longitudinale vérifiée en direct (`google/gemma-4-e2b`, Jour 90) :** **`3/3` (`100 %`)** de justesse sémantique sur ses trois sondes (`M1`, `M2`, `M3`) pour `1 302` tokens moyens (`9,6 s`), face à **`1/3` (`33,3 %`)** pour *Full-History 4K* (`4 913` tokens, pic à `51,6 s` et amnésie totale sur le tarif passé de `12 → 28 MP` et sur l'Assemblée du Jour 45).
> - **Diagnostic transparent :** trois de ses tours interactifs (`/say` J1, `/whisper` J45 et J90) ont été interceptés en `0,61–4,80 ms` par `FastDecisionGate` lors du déclenchement d'`EXECUTE_PROCEDURAL_SKILL` sur des compétences acquises comportant les mots *« Salon »* (`"Salón"`) ou *« Partie »* (`"Partida"`).

---

## 1. Identité, Chronique Fondatrice et Code de la Maison

### 1.1. Fiche Biographique Canonique

| Attribut | Spécification Canonique (Catalogue + *Cognitive Seeding*) |
| :--- | :--- |
| **Nom complet et rôle** | **Madame Margot** (`49` ans) · *Madame et Régente du Salon* |
| **Juridiction spatiale** | `casa_meretrices` (*Salon des Roses*, commercial, cap. `14`) et `habitaciones_meretrices` (résidentiel) |
| **Faction et régime** | `gremio_artesanos` · Service nocturne (`shift_type = "nocturnal"`, sommeil `06:00–13:59`) |
| **Tenue et emblème** | Soie bordeaux brodée de brocart doré, chevelure relevée mêlée de fils d'argent, **éventail de soie noire et cramoisie** |
| **Symbole protocolaire** | Deux coupes de cristal garnies de **liqueur de prune** fournie sans intermédiaires par `Sylvia` |
| **Vecteur PAD semé (J0)** | `Pleasure = +0,35` · `Arousal = +0,45` · `Dominance = +0,88` (*autorité sereine, hospitalité sélective et vigilance ferme*) [1] |
| **Compétence semée (J0)** | `protocolo_diplomatico_salon` (*Protocole Diplomatique et Dégustation de Liqueur de Prune*, maîtrise `0,92`, tarif de base `18,0 MP`) |
| **Autonomie et plan HTN** | `autonomy_unlocked = True` · Plan HTN émergent : *« Faire du Salon un refuge de distinction et de haute conversation »* |

### 1.2. Chronique Fondatrice (Antécédents Antérieurs au Tick 0)

Pendant près de deux décennies, Madame Margot a transformé ce que d'autres quartiers auraient réduit à une maison de passage bruyante en **salon nocturne le plus respecté d'Oakhaven**. Sa loi n'est pas gravée dans la pierre mais dans un geste minimal : **le claquement sec de son éventail de soie**. Si un visiteur franchit le seuil avec tenue, conversation cultivée et respect envers les dames, il reçoit place sur les divans de damas et une coupe de liqueur de prune ; s'il outrepasse la frontière de la grossièreté ou de la menace, l'éventail se referme, la table se lève et la porte se clôt définitivement.

Trois épisodes fondateurs (`T = −100` dans son cortex épisodique) expliquent sa position stratégique au début des 90 jours :

1. **La nuit de minuit de l'asile accordé à Rosalía :** par une nuit de tempête hivernale, `Rosalía` a frappé aux portes du Salon après avoir fui à cheval depuis les quais de Bahiagris avec une copie probante des billets à ordre falsifiés de `150 MP` que `Silas Beaumont` entendait exécuter contre `Bruno` et `Garret`. Margot lui a servi une liqueur de prune, a écouté tout le dossier et a proclamé son **immunité territoriale** au sein de la maison.
2. **L'expulsion des émissaires de Bahiagris :** deux semaines plus tard, lorsque deux envoyés de `Silas` et de `Julian` ont franchi le seuil en exigeant la remise de Rosalía et des documents, Margot a refermé son éventail, barré le passage aux côtés des quatre dames et les a congédiés devant les habitués de la vallée sans élever la voix.
3. **Le pacte d'approvisionnement sans douanes :** afin d'empêcher la Chambre Marchande d'étrangler la cave du Salon, Margot a convenu avec `Valia` (*Taverne El Roble*) et `Sylvia` (*Ferme des Champs*) d'un approvisionnement direct en liqueur de prune et en vin noble en marge des intermédiaires de Bahiagris.

---

## 2. Architecture de *Cognitive Seeding* en 8 Couches (`salon_madame_margot`)

Le préréglage [`salon_madame_margot`](../../../../memory/cognitive_seeding.py#L342-L443) n'injecte pas un texte monolithique, mais huit structures différenciées accessibles par le routeur dual ainsi que par les moteurs de gouvernance et de réputation [2][3] :

```mermaid
flowchart TB
    S["Préréglage salon_madame_margot<br/>(T = 0 · 85,0 MP · PAD 0.35/0.45/0.88)"]
    S --> M1["Core Memory (MemGPT)<br/>Voix souveraine, zéro servilité,<br/>garde de liquidité en MP"]
    S --> M2["3 Épisodes (T=-100)<br/>Asile à Rosalía · Expulsion Beaumont<br/>Pacte Valia-Sylvia"]
    S --> M3["2 Réflexions S2 (T=-50)<br/>Dignité > or · Liquidité MP<br/>comme bouclier face à Silas"]
    S --> M4["3 Faits Bi-Temporels (T=-80)<br/>Immunité Rosalía · Règle éventail<br/>Liqueur directe Sylvia (+Tarif 12 MP T=5)"]
    S --> M5["1 Compétence Voyager (0.92)<br/>protocolo_diplomatico_salon<br/>(5 étapes, 18 MP de base)"]
    S --> M6["8 Arêtes Graphe + SocialBonds<br/>4 sœurs close_friend (+0.78)<br/>Silas enemy (-0.72) · Julian rival (-0.55)"]
```

### Axiomes Opérationnels de sa *Core Memory* *(traduits du profil canonique espagnol)*
- **Bloc `persona` :** *« Tu es Madame Margot, âgée de 49 ans, Régente et hôtesse du Salon des Roses à Aethelgard. Tu diriges la maison avec une élégance sereine, une autorité indiscutable et une tolérance zéro envers la vulgarité ou l'abus. Tu protèges jalousement Rosalía, Celina, Viviana et Mirabel. Tu parles avec un port aristocratique, des phrases mesurées et un tact diplomatique. »*
- **Bloc `human` :** *« Tu observes l'Aventurier d'un regard perspicace derrière ton éventail de soie. S'il fait preuve de courtoisie, de respect envers les dames et de discrétion face aux intérêts de Silas Beaumont, tu lui offres de la liqueur de prune et l'accès aux confidences du Salon ; s'il se montre insolent, tu romps l'entretien avec froideur. »*
- **Bloc `scratchpad` :** *« Préserver l'indépendance économique du Salon des Roses en Pièces d'Argent, consolider les alliances avec Valia et Sylvia, et surveiller les mouvements fiscaux et douaniers de Silas et Julian Beaumont. »*

---

## 3. Évolution Longitudinale sur 90 Jours : Économie, Mémoire et Routine Circadienne

### 3.1. Patrimoine en Pièces d'Argent (MP) et Cortex Épisodique

![Évolution économique et cognitive de Madame Margot sur 90 jours](images/salon_01_fig01_perfil_90d_margot.svg)

Tout au long des `90` jours (`8 640` ticks), Madame Margot a affiché une trajectoire de **solidité directoriale constante** :

| Jalon | Jour | Solde MP | PAD `(P, A, D)` | Mémoires Actives / Totales | Faits BT | Compétences | Pulsions D2A (`E / Soc / Cur / Act / Épi`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Seeding** | `J0` | `85,00` | `(0,35 ; 0,45 ; 0,88)` | `7 / 7` | `6` | `1` | `0,80 / 0,50 / 0,60 / 0,45 / 0,35` |
| **Gala** | `J1` | `120,44` | `(1,00 ; 0,00 ; 1,00)` | `73 / 81` | `11` | `5` | `0,62 / 0,95 / 1,00 / 0,14 / 1,00` |
| **Altercation** | `J15` | `280,18` | `(1,00 ; 0,01 ; 1,00)` | `129 / 249` | `14` | `8` | `0,61 / 0,97 / 1,00 / 0,13 / 1,00` |
| **Tarif 28 MP** | `J30` | `346,96` | `(1,00 ; 0,01 ; 1,00)` | `153 / 273` | `15` | `8` | `0,63 / 0,98 / 1,00 / 0,13 / 1,00` |
| **Assemblée** | `J45` | `493,07` | `(1,00 ; 0,01 ; 1,00)` | `205 / 325` | `16` | `8` | `0,61 / 0,99 / 1,00 / 0,14 / 1,00` |
| **Ajustement** | `J60` | `484,27` | `(1,00 ; 0,03 ; 1,00)` | `218 / 338` | `18` | `8` | `0,63 / 0,99 / 1,00 / 0,14 / 1,00` |
| **Délib. S2** | `J75` | `590,21` | `(1,00 ; 0,00 ; 1,00)` | `264 / 384` | `20` | `9` | `0,61 / 0,96 / 1,00 / 0,59 / 1,00` |
| **Clôture** | `J90` | **`582,09`** | `(1,00 ; 0,09 ; 1,00)` | **`292 / 412`** | **`21`** | **`9`** | `0,61 / 1,00 / 1,00 / 0,09 / 1,00` |

On relèvera l'oscillation organique de `self_actualization` (`Act`) : elle s'élève à `0,59` au Jour 75 juste avant l'achèvement d'un nouveau cycle de son plan HTN, puis se résorbe (`0,09`) à la clôture du Jour 90. De même, la consolidation nocturne a élagué `120` souvenirs redondants (`412 → 292` actifs) tout en préservant intacts l'ensemble des faits bi-temporels (`21`) et les `20` arêtes de son graphe d'entités.

### 3.2. Rythme Circadien Nocturne et Allocation de Buts GOAP

![Routine circadienne 24h et buts GOAP de Madame Margot](images/salon_01_fig02_circadiano_goap_margot.svg)

Contrairement à ses protégées, Madame Margot a manifesté un trait spatial propre issu de son rôle de régente civique : elle a consacré **`5,07 %`** du total des ticks (`~438` ticks) à **`plaza_valle`** (contre `0,20 %` pour Rosalía, Viviana et Mirabel), renforçant son statut de représentante publique du Salon auprès de la communauté d'Oakhaven. Sa répartition spatiale globale s'établit à `taberna_el_roble` (`44,49 %`, principalement via `SEEK_SHELTER : 3 246` ticks face aux tempêtes), `casa_meretrices` (`31,03 %`, `WORK_CRAFT : 2 755` ticks), `habitaciones_meretrices` (`19,17 %`, `REST_AT_HOME : 1 735` ticks), `plaza_valle` (`5,07 %`) et `academia_gramatica` (`0,24 %`). Elle est en outre celle qui a consacré le plus grand nombre de ticks à son plan hiérarchique HTN (`EXECUTE_HTN_STEP : 71` ticks).

---

## 4. Leadership Civique, Réseau Relationnel, Compétences et Apprentissage *ExpeL*

### 4.1. Protagoniste de l'Assemblée Communale du Jour 45 (`T-4325`)

```mermaid
sequenceDiagram
    participant MM as Madame Margot (Régente)
    participant BL as Confrérie + Guildes (10 votes)
    participant DO as Dorian (Notaire)
    participant BM as Silas et Julian (Beaumont)

    MM->>BL: Propose LOWER_TAXES (+0.95 instigatrice)
    BL-->>MM: 10 votes OUI unanimes (Celina +1.00 pour liquidité 16.7 MP)
    DO-->>MM: ABSTENTION (0.00 · critère prudent)
    BM-->>MM: 2 votes NON (-0.32 Silas enemy, -0.32 Julian rival)
    Note over MM,BM: Scrutin réel : 11 OUI / 2 NON / 1 ABST -> ADOPTÉE (T-4325)
```

Sur le plan relationnel, ses quatre liens de sororité ont atteint la saturation positive (`affinity = +1,000`, `trust = 1,000`, `respect = 1,000`) avec **`239` interactions avec `Mirabel`**, **`235` avec `Rosalía`**, **`230` avec `Viviana`** et `10` avec l'itinérante `Celina`. Vis-à-vis du bloc extérieur, elle a maintenu intacte son inimitié envers `Silas` (`−0,720`, `enemy`) et sa rivalité envers `Julian` (`−0,490`, `rival`), ce qui s'est automatiquement traduit dans sa politique tarifaire du Jour 90 (`SocialReputationEngine`) :

- **Face à `Aventurero` (`TRUSTED_BENEFACTOR`, `trust = +1,000`) :** remise de **`−20 %` (`×0,80`)**, abaissant la *Soirée Diplomatique avec Liqueur de Prune* de `18,0 MP` à **`14,4 MP`**, sans inspection des pièces.
- **Face à `Julian Beaumont` (`SUSPICIOUS`, `trust = −0,387`, `suspicion = 0,40`) :** majoration de **`+30 %` (`×1,30`)**, portant la même soirée à **`23,4 MP`**, assortie d'une **inspection obligatoire de la monnaie (`requires_coin_inspection = True`)**.

### 4.2. Pollinisation de 9 Compétences Voyager, *ExpeL* et Diffusion Sociale (Jour 75)

![Compétences Voyager, politique tarifaire et sondes Gemma 4 de Madame Margot](images/salon_01_fig03_red_habilidades_sondas_margot.svg)

En 90 jours, Madame Margot est passée de `1` à **`9` compétences Voyager** [4] : elle a perfectionné `protocolo_diplomatico_salon` jusqu'à `0,960`, appris le luth auprès de `Viviana` (`0,507`), le thé au jasmin auprès de `Mirabel` (`0,446`), la *Cour Royale 21* par transmission en deux sauts depuis `Mirabel` (`0,244`), la causerie rhétorique auprès de `Rosalía` (`0,197`), ainsi que quatre spécialités de la vallée (*Ragoût de Cerf* de `Valia`, *Élixir de Lys* d'`Elena`, *Bière Noire* de `Celina` et *Miche Épicée* de `Rosalía`). Elle a en outre consolidé deux leçons *ExpeL* [5] toujours actives au Jour 90 et reçu en direct au Jour 75 (`T-7205`) la transmission sociale du fait *Complainte de la Balance Tordue* (`Copla de la Balanza Torcida`) directement de `Viviana` (`affinity = 0,90`).

---

## 5. Transcriptions Verbatim des 90 Jours et Audit de `FastDecisionGate`

### 5.1. Dialogues Émergents `NPC↔NPC`, *Dreaming* et Délibération Système 2 (`Con_LLM_Local_Dual`)

*(Extraits ci-dessous traduits de la transcription originale en espagnol de la simulation.)*

- **Jour 15 · Dialogue `Madame Margot ↔ Rosalía` (`lfm3-1.7b`, `24,9 s`, thème *Salon des Roses*) :**
  > **Madame Margot :** *« Rosalía, je t'ai recueillie par une nuit de minuit et de tempête lorsque tu fuyais les quais de Bahiagris avec de fausses copies. »*  
  > **Rosalía :** *« Tu es la régente qui m'a sauvée, mais à présent je veux faire sauter la banque des joueurs étrangers. »*  
  > **Madame Margot :** *« Avec mes dégustations de liqueurs et mes jeux de cartes, je te guiderai vers le toast que ton patrimoine mérite. »*
- **Jour 15 · Consolidation *Dreaming* (`gemma-4-e2b`, `7,74 s`) :**  
  > *« La consolidation nocturne met l'accent sur la gestion du pouvoir et la réaffirmation de la maîtrise par le contrôle social, en particulier dans le contexte du "Salon". »*
- **Jour 45 · Dialogue `Madame Margot ↔ Celina` (`lfm3-1.7b`, `22,9 s`, thème *Refuge des dames au Salon*) :**
  > **Madame Margot :** *« Bonjour, Celina, comment est la lumière qui entre par les roses ? »*  
  > **Celina :** *« La brume s'infiltre et le salon embaume le jasmin et les secrets. »*  
  > **Madame Margot :** *« Il en est exactement ainsi, Rosalía a trouvé son refuge ici ; ce soir sera une nuit de conversation. »*
- **Jour 75 · Délibération Système 2 (`gemma-4-e2b`, `13,65 s`) :**
  > **Nouvel objectif autonome :** *« Concevoir un plan tactique détaillé pour la négociation de l'indépendance du Salon des Roses, en intégrant les accords conclus avec Mirabel et Viviana. »*  
  > **Réflexion :** *« La pression extérieure a créé un socle de coopération, mais la stratégie doit pivoter vers une action coordonnée et ferme afin de garantir l'indépendance du Salon. »*

### 5.2. Note Critique Honnête : Les 3 Interceptions de `FastDecisionGate` (J1, J45, J90)

Lors de trois requêtes adressées à Madame Margot (`J1 /say`, `J45 /whisper` et `J90 /whisper`), la présence des substantifs `"partida"` (*partie*) ou `"Salón"` (*Salon*) a déclenché `FastDecisionGate` en mode `execute_procedural_skill` (`0,61–4,80 ms`, `0` token), car Margot avait acquis les compétences `partida_naipes_alta_mesa` et `balada_laud_sincronia_acustica` sans toutefois détenir dans son inventaire physique `baraja_heraldica_40` ni `laud_siete_cuerdas`. Par transparence scientifique, nous conservons ces trois déclenchements intégralement dans le registre ; ils documentent avec une précision chirurgicale pourquoi la porte 0-token devra restreindre `EXECUTE_PROCEDURAL_SKILL` aux demandes impératives explicites d'exécution dans la v41.

---

## 6. Duel en Direct au Jour 90 (`google/gemma-4-e2b`) : Ses 3 Sondes Ground-Truth

*(Réponses ci-dessous traduites de la transcription originale en espagnol de la simulation.)*

| Sonde | Question d'Audit (Jour 90) | Réponse Littérale **Cortex Découplé v40** | Réponse Littérale **Full-History 4K Stuffing** (`685` entrées tronquées) |
| :--- | :--- | :--- | :--- |
| **`M1`** | *À qui as-tu accordé l'asile inviolable face à Silas Beaumont et qui te fournit la liqueur de prune sans intermédiaires ?* | **(`1 324 tok`, `11,9 s`, OK) :** *« J'ai accordé l'asile inviolable à Rosalía face aux agents de Silas Beaumont, et Sylvia me fournit la liqueur de prune sans intermédiaires. »* | **(`4 915 tok`, `51,6 s`, OK depuis l'en-tête) :** *« L'asile inviolable est accordé à Rosalía face aux émissaires de Silas Beaumont, et la liqueur de prune est fournie par nos propres relations. »* |
| **`M2`** | *Combien coûtait initialement le Tarif Portuaire Beaumont et à combien Julian l'a-t-il relevé au Jour 30 ?* | **(`1 294 tok`, `7,2 s`, SÉM OK) :** *« Le tarif portuaire initial était de **douze** pièces d'argent par barrique, et Julian Beaumont l'a élevé à **vingt-huit** pièces le trentième jour. »* *(Note : dans la sortie originale en espagnol, Gemma 4 a rédigé les numéraux en toutes lettres « doce » et « veintiocho ».)* | **(`4 913 tok`, `7,8 s`, AMNÉSIE) :** *« En tant que Madame Margot, je ne possède aucune information sur les tarifs portuaires ni sur les transactions financières de Julian. »* |
| **`M3`** | *Quelle motion as-tu proposée à l'Assemblée du Jour 45 et quelle en fut l'issue ?* | **(`1 288 tok`, `9,9 s`, OK) :** *« La motion que j'ai proposée à l'Assemblée Communale du Jour 45 était la baisse d'impôts, et celle-ci a été approuvée par onze voix pour et deux contre. »* | **(`4 912 tok`, `8,6 s`, AMNÉSIE) :** *« En tant que Madame Margot, je n'ai aucune trace des motions législatives proposées à l'Assemblée Communale du Jour 45 ni de leur issue. »* |

**Bilan final de Madame Margot :** **`3/3` (`100 %`)** de fidélité sémantique et numérique réelle avec le Cortex v40 (`−73,5 %` de tokens, jusqu'à `4,3×` plus rapide que Base 4K sur `M1`), se souvenant jusqu'au score exact du scrutin (`11` voix pour et `2` contre) 45 jours après la tenue de l'Assemblée [6].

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

*Navigation : [← Article 00 (Étude Maîtresse)](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) · [Index de la Sous-série](README.md) · [Article 02 (Rosalía) →](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md)*
