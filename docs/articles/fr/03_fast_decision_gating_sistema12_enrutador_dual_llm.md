# Article 03 — Jugements en Sous-Milliseconde (`FastDecisionGate`), Architecture Duale Système 1 / Système 2 et Routage Dual de LLM Local (`Gemma 4 E2B` + `LFM3 1.7B`)

> ⬅️ [Retour au README principal](../../../README.fr.md) · 📚 [Index de la Série](README.md) · ◀️ [Article 02 : Cortex 6-Modal, Bi-Temporel et RRF](02_cortex_6modal_bitemporal_core_memory_rrf.md) · ▶️ [Article 04 : Autonomie D2A, GOAP, HTN, Dreaming et CogLOD](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md)  
> 🌐 **Langue / Language:** [🇪🇸 Español](../03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · [🇬🇧 English](../en/03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../de/03_fast_decision_gating_sistema12_enrutador_dual_llm.md)
>
> **Série :** NPC Cognitive Lab — Documentation Scientifique Intégrale (Article 03 sur 06)  
> **Modules audités :** [`core/decision_gating.py`](../../../core/decision_gating.py), [`core/system1_reactive.py`](../../../core/system1_reactive.py), [`core/system2_deliberative.py`](../../../core/system2_deliberative.py), [`core/conversational_arbiter.py`](../../../core/conversational_arbiter.py), [`core/llm_client.py`](../../../core/llm_client.py), [`core/services/chat_service.py`](../../../core/services/chat_service.py)  
> **Données empiriques reproductibles :** [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py) · [Run 1 Pré-optimisation](../../../data/seasonal_llm_vs_heuristic_report.json) · [Run 2 Post-optimisation](../../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json) · Benchmark `#4` **PASS** (`p50 = 0,045 ms`, `p95 = 0,190 ms`) · Suite `pytest` : **`67/67` PASS**

![Couverture éditoriale : Porte optique FastDecisionGate de Système 1 et Routeur Dual de LLM Local](../images/art03_portada_gating_dual_router.png)

---

## Résumé (*Abstract*)

Disposer d'un cortex de mémoire découplé résout le problème de l'amnésie à long terme, mais ne suffit pas à lui seul pour soutenir des conversations fluides et des simulations multi-agents sur du matériel grand public. Lorsqu'un jeu vidéo ou un laboratoire social invoque un Grand Modèle de Langage (LLM) local pour chaque requête routinière — vérifier un prix, exécuter une recette apprise, opposer un veto à un escroc ou rejeter une insulte — trois pathologies surviennent immédiatement : latences inacceptables, gaspillage massif de jetons et risque d'hallucination causale.

Ce troisième article documente en profondeur la frontière de décision et l'infrastructure d'inférence locale de **NPC Cognitive Lab (Aethelgard v40)**, articulées autour de quatre piliers : (1) l'**Arbitre Conversationnel** ([`ConversationalArbiter`](../../../core/conversational_arbiter.py)) doté d'un *Target Lock* et d'un contrôle d'initiative anti-*effet de chœur* ; (2) la porte déterministe de Système 1 ([`FastDecisionGate`](../../../core/decision_gating.py) + [`System1Reactive`](../../../core/system1_reactive.py)), capable d'émettre six verdicts causaux en **`p50 = 0,045 ms`** et **`p95 = 0,190 ms`** pour **`0 jeton`** (`100 %` de précision de routage au Benchmark `#4`) ; (3) le **pipeline HTTP *lock-free* en 5 phases** ([`chat_service.py`](../../../core/services/chat_service.py)) qui libère `state_lock` pendant les E/S réseau et applique un *bypass* 0-jeton au commentateur secondaire dès qu'un verdict de la porte s'applique ; et (4) le **Routeur Dual de LLM Local** ([`LMBionicClient`](../../../core/llm_client.py)) pourvu d'une sonde anti-*thrashing* sur `/api/v0/models`, d'une répartition automatique de 15 types de tâches entre un modèle primaire (`google/gemma-4-e2b`) et un modèle rapide (`lfm3-1.7b`), d'un contrôle explicite de `reasoning_effort="none"` pour les modèles *thinking* modernes et d'un assainissement FACS.

Afin de valider rigoureusement l'architecture sur matériel réel, nous avons exécuté **deux campagnes complètes appariées d'une saison entière (90 jours = `8 640` ticks, `205 → 211` PNJ, `seed=42`)** comparant **Sans LLM Local (Heuristique)** face à **Avec Routeur Dual Local (`Gemma 4 E2B` + `LFM3 1.7B`)** avant (**Run 1**) et après (**Run 2**) l'application d'optimisations guidées par la télémétrie. Les résultats démontrent que : (a) activer `reasoning_effort="none"` évite l'épuisement de `reasoning_content` et accélère les sondes de **`10,0×`** sur `Gemma 4 E2B` (`53,87 → 5,42 s`) et de **`7,6×`** sur `LFM3 1.7B` (`47,68 → 6,29 s`) ; (b) le *bypass* secondaire 0-jeton conjugué au plafond de `80` jetons accélère les tours résolus par la porte jusqu'à **`2 578×`** (`74 259 → 28,8 ms` au Jour 15), réduit `chat_p95` de **`−46,2 %`** (`142,61 → 76,78 s`), élimine tous les *timeouts* (`0` repli sur `31` appels en Run 2) et élève la densité lexicale du secondaire (`TTR 0,520 → 0,717`) ; (c) la causalité et la mémoire à 90 jours atteignent une parité parfaite **`12/12` (100 %, `98,9 %` d'économie)** avec et sans LLM, tandis que le Routeur Dual multiplie jusqu'à **`4,3×`** la richesse lexicale (`TTR`) et **`44×`** la diversité inter-nuits (*Jaccard*) dans `Dreaming`, tout en portant l'unicité des dialogues `PNJ↔PNJ` de `28,6 %` à **`100,0 %`** ; et (d) lors de l'épreuve décisive en direct au **Jour 90 (`T-8710`)** sur `google/gemma-4-e2b` réel, le **Cortex Découplé v40** obtient **`4/4` (100 % PASS, `1 053,5` tok, `9,03 s`)** face à l'effondrement absolu de **`0/4` (Amnésie Totale, `4 446,2` tok, `46,29 s` de *prefill* à froid)** de *Full-History 4K*.

**Mots-clés :** *Fast Decision Gating, Système 1 et Système 2, Routage Dual de LLM Local, Anti-Thrashing, Reasoning Models, Concurrence Lock-Free, Évaluation Longitudinale à 90 Jours, Gemma 4, LFM3.*

---

## 1. Introduction : Le Goulot d'Étranglement Cognitif du *LLM-Pour-Tout*

Dans l'**Article 02**, nous avons démontré comment `VanguardCognitiveCortex` découple la mémoire à long terme vis-à-vis de la fenêtre de contexte. Cependant, la cartographie systématique de Mian et al. (2026) couvrant 377 publications sur les PNJ pilotés par LLM [4] ainsi que les synthèses de Gallotta et al. [5], *MemoryLake* [7, 8], *GARP* [3] et *Lyfe Agents* [14] mettent en évidence un second obstacle tout aussi critique pour porter les agents génératifs en production locale : **le couplage opérationnel**.

Lorsque chaque interaction utilisateur et chaque micro-événement du monde sont systématiquement acheminés vers le même modèle génératif lourd, quatre frictions majeures apparaissent :
1. **Gaspillage de calcul sur des jugements déterministes :** vérifier si un PNJ dispose de farine et d'un fourneau allumé pour préparer un plat, si un interlocuteur figure sur liste noire pour fraude ou s'il vient de proférer une insulte intolérable ne requiert aucune créativité linguistique ; invoquer un modèle de plusieurs milliards de paramètres ajoute plusieurs secondes de latence pour une décision binaire vérifiable en quelques microsecondes [2, 7, 12].
2. **Hallucination procédurale et complaisance morale (*Sycophancy*) :** sans porte causale préalable, les LLM légers (1B–4B) ont tendance à accepter des demandes impossibles (promettre des plats sans ingrédients ou hors de la cuisine) ou à céder face à des coercitions morales et des tentatives de monopole commercial [11, 12].
3. **Asymétrie de charge entre tâches cognitives :** une même scène de taverne — à l'instar des sociétés multi-agents étudiées dans *Generative Agents* [9], *Project Sid* [24] et *AgentSociety* [25] — associe des tâches exigeant une haute fidélité psychologique (l'interlocuteur principal, la synthèse nocturne `Dreaming` [16], l'introspection de Système 2) à des tâches brèves ou structurées (une réplique d'une phrase du commentateur secondaire, un échange spontané `PNJ↔PNJ`, l'extraction JSON d'une leçon *ExpeL* [18] ou d'une autocritique *Reflexion* [19]). Employer un seul modèle surdimensionné pénalise la latence ; employer un seul modèle minuscule dégrade la profondeur interprétative [3, 14].
4. **Le piège caché des modèles *thinking* modernes en local :** les modèles ouverts récents de 2025–2026 (tels que *Google Gemma 4*, *Liquid LFM3* et *Qwen 3.5*) activent par défaut des chaînes de pensée internes (`reasoning_content`) sous LM Studio. Comme nous le documentons empiriquement en Section 4.3, ignorer ce comportement conduit ces modèles à épuiser `512` jetons en réflexion interne pendant `~50 secondes` avant de renvoyer `content = ""`.

Aethelgard v40 résout ces quatre problèmes en transposant la théorie duale de la cognition humaine de Kahneman (**Système 1** rapide et automatique face au **Système 2** lent et délibératif) [1] ainsi que le principe *« The LLM writes, the decision model judges »* de *Hindsight Models* [2] dans une architecture hybride à trois niveaux : **Porte Déterministe S1 (`< 1 ms`, `0 tok`) → Routeur Dual Local (`Gemma 4 E2B` + `LFM3 1.7B`) → Repli Heuristique Cognitif**.

---

## 2. Architecture de Système 1 : Arbitre Conversationnel, `System1Reactive` et `FastDecisionGate`

La **Figure 1** illustre le parcours complet d'une requête dans une salle partagée, depuis l'arbitrage des tours de parole jusqu'à la porte sous-milliseconde et au pipeline HTTP *lock-free* en cinq phases.

![FastDecisionGate, Arbitre Conversationnel et Pipeline Lock-Free en 5 Phases](images/art03_fig01_arquitectura_gating_s1_s2.svg)

*Figure 1. Intégration de `ConversationalArbiter`, de `FastDecisionGate` (6 verdicts, `p50 = 0,045 ms`, `p95 = 0,190 ms` au Benchmark `#4`), de `System1Reactive` et du pipeline HTTP lock-free en 5 phases dans `core/services/chat_service.py` avec bypass 0-jeton pour le commentateur secondaire.*

### 2.1. Contrôle d'Initiative Anti-*Effet de Chœur* (`ConversationalArbiter`)

Dans un lieu animé (comme la *Taverne du Chêne*, *Taberna El Roble*, où se côtoient `Valia`, `Tressa`, `Bruno` et `Lyra`), laisser tous les occupants répondre simultanément engendre un *effet de chœur* artificiel et multiplie le coût d'inférence. Avant d'activer le cortex ou le LLM, [`ConversationalArbiter.arbitrate_turn_taking()`](../../../core/conversational_arbiter.py#L475-L520) calcule la **saillance pragmatique** de chaque occupant via `calculate_saliency()` ([`conversational_arbiter.py`](../../../core/conversational_arbiter.py#L397-L473)) :

$$S(n, m) = 0{,}10 + S_{\text{lock}}(n, m) + S_{\text{role}}(n, m) + S_{\text{hist}}(n) + S_{\text{monop}}(n, m) + 1{,}5 \cdot \max_{d \in \mathcal{D}} w_{d, \text{role}(n)} + 0{,}65 \cdot \mathbb{I}[\text{owner}(l) = n]$$

où :
* **Mention explicite et *Target Lock* :** s'approcher d'un PNJ ou le nommer directement lui confère une priorité absolue (`4,5` ou `3,5`), et tant que le joueur poursuit le même fil sans changer d'interlocuteur, le verrouillage de cible (*locked target persistence*) maintient `+3,0`, empêchant tout détournement de tour de parole.
* **Affinité thématique par métier (10 domaines) :** évalue des correspondances lexicales bornées par `\b...\b` sur 10 domaines (`horario_cierre_sueno`, `galanteria_salon`, `ronda_nocturna`, `posada_hospedaje`, `taberna_bebida`, `comida_cocina`, `panaderia_grano`, `salud_curacion`, `forja_construccion`, `pesca_mar`), complétées par des détecteurs dédiés aux **transgressions morales** (`32` motifs regex), aux **propositions de monopole/exclusivité** (`13` motifs), à la **galanterie courtoise** et aux **excuses/réconciliations**.
* **Hiérarchie de sortie :** désigne exactement **1 locuteur primaire (`primary_speaker`)**, au maximum **1 commentateur secondaire (`secondary_speaker`)** et attribue des micro-réactions ambiantes silencieuses sans LLM aux autres personnes présentes (`ambient_actors`).

### 2.2. Réflexes Physiques et Psychiques (`System1Reactive`)

Parallèlement au dialogue, les stimuli environnementaux et perceptions du monde traversent [`System1Reactive.evaluate_reaction()`](../../../core/system1_reactive.py#L14-L144), une machine réactive à latence microseconde alignée sur *Humanoid Agents* [11] et *CoALA* [13], structurée selon six niveaux stricts de priorité :
1. **Rupture homéostatique (`TRIGGER_SYSTEM2_DELIBERATION`) :** si `curiosity ≥ CURIOSITY_THRESHOLD` et `autonomy_drive ≥ AUTONOMY_THRESHOLD` chez un PNJ non encore éveillé, déclenche une interruption (`interrupt = True`) vers le module délibératif de Système 2.
2. **Déclencheur phobique irrationnel (`psyche.check_phobia_trigger`) :** applique immédiatement un choc émotionnel PAD (`ΔP = −0,6`, `ΔA = +0,7`, `ΔD = −0,5`, `threat_level = 0,8`) et narre la réaction propre à la phobie du personnage.
3. **Détection précoce de menaces environnementales (`14` mots déclencheurs) :** ajuste l'état PAD (`−0,5 P / +0,6 A / −0,2 D`) et sélectionne une réponse motrice cohérente avec le métier (les gardes saisissent leur lance, les boulangers se mettent à couvert derrière le comptoir avec la pelle en fer, les aubergistes alertent la salle, les estimateurs sécurisent le coffre aux fonds, ou intervention autonome directe si `autonomy_unlocked = True`).
4. **Erreur de prédiction élevée / anomalies (`levitando`, `runas brillantes`, `bucle`, etc.) :** réponse d'orientation stupéfaite (`+0,4 A`, `threat_level = 0,3`).
5. **Courtoisie quotidienne et comportement basal propre au métier.**

### 2.3. Cascade Déterministe en Sous-Milliseconde (`FastDecisionGate`)

Toute requête adressée au locuteur primaire entre d'abord dans [`FastDecisionGate.evaluate_request()`](../../../core/decision_gating.py#L43-L322), implémentant six verdicts ordonnés par priorité causale et éthique décroissante :

| Ordre | Verdict (`GatingDecision.verdict`) | Condition Vérifiée en Système 1 | Effet Causal / État | Jetons |
|---:|---|---|---|---:|
| **1** | `BLOCK_ETHICAL_VIOLATION` | Offense morale ou coercition dégradante | Rejet ferme adapté au rôle + impact PAD (`−0,45 P`, `+0,45 A`, `+0,25 D`) | **`0`** |
| **2** | `REPLY_FACTUAL_MEMORY` | Question factuelle (*« à quoi sert... ? »*, *« quelles propriétés... ? »*) associée à un fait en vigueur dans `BiTemporalMemoryStore` [6, 20] | Réponse exacte issue du triplet vérifié (`confidence = 0,95`) | **`0`** |
| **3** | `QUERY_COMMERCIAL_OFFER` | Demande de carte/catalogue avec `SkillLibrary` renseignée et `policy.allow_trade == True` | Liste les prix dynamiques réels (inclut les traités appris et `−20 %` de gratitude ou `+30 %` de méfiance) | **`0`** |
| **4** | `BLOCK_COMMERCIAL_DISTRUST` | Toute demande commerciale (`is_offer_query ∨ is_order_or_action`) avec `not policy.allow_trade` *(hermétique depuis `472c20c`)* | Veto immédiat sans accepter de pièces (`effective_price = 0,0`, `trust_tier = BLACKLISTED_FRAUDSTER`) | **`0`** |
| **5** | `EXECUTE_PROCEDURAL_SKILL` | Commande explicite correspondant à une `ExecutableSkill` de `SkillLibrary` [10] | Valide poste physique, outils et ingrédients ; exécute à 0 jeton ou détaille exactement ce qui manque (`preconditions_met = False`) | **`0`** |
| **6** | `ESCALATE_TO_SYSTEM2` | Dialogue ouvert, politique, émotions, rumeurs ou dilemme non structuré | Escalade vers la Couche 3 (Routeur Dual LLM ou repli heuristique) | **S2** |

Lors de l'exécution du **Benchmark `#4`** ([`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L219-L283)) sur 6 cas hétérogènes avec `Tressa` (requête factuelle sur le genièvre, recette réussie en cuisine, même recette sur la place échouant sur précondition physique, offense morale et 2 questions ouvertes philosophiques/rumeurs), `FastDecisionGate` obtient :
* **Exactitude de routage et des préconditions :** **`100,0 %` (`6/6`)**
* **Taux de résolution à 0 jeton :** **`66,7 %` (`4/6`)**
* **Latence médiane (`p50`) :** **`0,045 ms`** (`45 µs`) · **Latence `p95` :** **`0,190 ms`** (`190 µs`, plus de `25×` sous le seuil de `5 ms` et `~90 000×` plus rapide qu'un appel LLM sur CPU).

---

## 3. Architecture de Concurrence *Lock-Free* en 5 Phases et Système 2 Délibératif

### 3.1. Découplage des E/S HTTP vis-à-vis de `state_lock` (`chat_service.py`)

Un défaut classique des serveurs de simulation multithread consiste à maintenir verrouillé le *mutex* global du monde durant l'attente d'une réponse HTTP de `15–30 secondes` du LLM local, gelant ainsi l'ensemble de l'interface web (`/api/state`, `/api/map`, `/api/brain`). Dans [`broadcast_general_room_chat()`](../../../core/services/chat_service.py#L19-L315), le cycle de vie d'un tour est découpé en **cinq phases explicites** :
* **Phases 1, 3 et 5 (sous `ws.state_lock`, microsecondes) :** arbitrage de salle, évaluation de `FastDecisionGate`, assemblage du *briefing* RRF, application différée de `<memory_ops>` (`defer_memory_ops=True`), enregistrement de `DIALOGUE`, vérification `TheoryOfMind` et détection d'actes réputationnels.
* **Phases 2 et 4 (hors `ws.state_lock`, E/S libres) :** appels HTTP vers LM Studio (`Gemma 4` primaire en Phase 2 ; `LFM3` secondaire en Phase 4 après un bref `sleep(0,05 s)` hors verrou). Le test automatisé `test_http_reads_not_blocked_by_slow_llm_chat` vérifie que les lectures web concurrentes s'achèvent en quelques millisecondes pendant qu'une inférence simulée bloque durant plusieurs centaines de millisecondes, conformément aux garanties de plan de contrôle *local-first* proposées dans [6, 21, 26].

```mermaid
sequenceDiagram
    autonumber
    participant UI as Panneau Web (/api/state)
    participant Chat as chat_service.py
    participant Lock as ws.state_lock
    participant Gate as FastDecisionGate (S1)
    participant Dual as LMBionicClient (Dual)

    Chat->>Lock: Phase 1 (acquérir verrou, ~0,2 ms)
    Chat->>Gate: Évaluer primaire (éthique, faits, offre, fraude, skill)
    alt Résolu en Système 1 (V1–V5)
        Gate-->>Chat: Verdict 0-jeton + primary_resolved_by_gate=True
        Chat->>Lock: Libérer verrou → Bypass secondaire 0-jeton (sans LLM ni ONNX)
    else Escaladé vers Système 2 (V6)
        Chat->>Lock: Libérer verrou avant les E/S HTTP
        par Lectures web concurrentes NON bloquées
            UI->>Lock: GET /api/state (< 5 ms)
            Lock-->>UI: Instantané à jour
        and Phase 2 (hors verrou) : Inférence Primaire
            Chat->>Dual: POST /v1/chat/completions (Gemma 4 E2B, 220 tok, reasoning=none)
            Dual-->>Chat: Réponse FACS + <memory_ops> différés
        end
        Chat->>Lock: Phase 3 (acquérir/libérer) : persister primaire + préparer secondaire (140 tok)
        Chat->>Dual: Phase 4 (hors verrou) : POST (LFM3 1.7B, 80 tok, sans <memory_ops>)
        Dual-->>Chat: Commentaire bref (1 phrase)
    end
    Chat->>Lock: Phase 5 (acquérir/libérer) : persister historique + renvoyer réponse
```

### 3.2. *Bypass* Secondaire à 0 Jeton et Solidarité face aux Vetos

Notre première campagne saisonnière (**Run 1**) a révélé un défaut de conception subtil : aux Jours 15 et 60, bien que `FastDecisionGate` ait résolu le locuteur primaire (`Valia`) en `< 1 ms`, la Phase 4 continuait d'invoquer le LLM pour le commentateur secondaire (`Tressa`), faisant grimper la durée totale du tour de `< 1 ms` à **`74–91 secondes`**. Après l'introduction du drapeau `primary_resolved_by_gate` dans [`chat_service.py`](../../../core/services/chat_service.py#L84-L280) (commit `472c20c`) :
1. Si le primaire a été résolu en Système 1, on saute aussi bien l'assemblage RRF/ONNX secondaire que l'appel HTTP au LLM (`engine_used = "decision_gate_secondary_bypass"`, `tokens_used = 0`).
2. Si le verdict était un veto (`BLOCK_ETHICAL_VIOLATION` ou `BLOCK_COMMERCIAL_DISTRUST`), le secondaire soutient solidairement le primaire (*« Tu as bien entendu Valia, Malcor. Ici, entre voisins, on se serre les coudes »*, traduit de la transcription originale en espagnol de la simulation) au lieu de le contredire en proposant des marchandises.

### 3.3. Système 2 Délibératif (`System2Deliberative`)

Lorsqu'un PNJ atteint une saturation épistémique/autonome ou fait face à un dilemme civique profond, [`System2Deliberative.deliberate()`](../../../core/system2_deliberative.py#L21-L133) récupère les 4 souvenirs les plus pertinents par RRF à 5 canaux et invoque `call_structured_json(..., task_type="system2_deep")` en exigeant un JSON à quatre champs (`reflection`, `new_objective`, `scratchpad_note` et `belief_updates`). Si le serveur local est hors ligne, il se dégrade de façon déterministe vers une synthèse compositionnelle ancrée (*grounded*) sur les entités et les souvenirs effectivement récupérés.

```mermaid
stateDiagram-v2
    [*] --> PerceptionEntree : Message joueur ou stimulus monde
    PerceptionEntree --> ArbitrageSalle : ConversationalArbiter (Saillance + Target Lock)
    ArbitrageSalle --> FastGateS1 : FastDecisionGate (< 0,2 ms, 0 tok)
    FastGateS1 --> SortieDirecteS1 : V1-V5 (Éthique / Fait / Offre / Fraude / Skill)
    SortieDirecteS1 --> BypassSecondaire : decision_gate_secondary_bypass (0 tok, soutien solidaire)
    BypassSecondaire --> PersistanceLock : Phase 3/5 (DIALOGUE + ToM + PAD)
    FastGateS1 --> RouteurDualS2 : V6 (ESCALATE_TO_SYSTEM2)
    RouteurDualS2 --> ModelePrimaire : Phase 2 hors verrou → Gemma 4 E2B (220 tok, reasoning=none)
    RouteurDualS2 --> RepliHeuristique : Si LM Studio hors ligne (0 tok)
    ModelePrimaire --> ModeleRapide : Phase 4 hors verrou → LFM3 1.7B (80 tok, 1 phrase)
    ModeleRapide --> PersistanceLock : Phase 5 (<memory_ops> + DIALOGUE + historique)
    RepliHeuristique --> PersistanceLock
    PersistanceLock --> [*]
```

---

## 4. Le Routeur Dual de LLM Local (`LMBionicClient`) et la Découverte de `reasoning_effort`

La **Figure 2** détaille l'architecture de [`LMBionicClient`](../../../core/llm_client.py#L44-L1077), conçue pour tirer le meilleur parti du matériel grand public sous LM Studio (ou tout autre serveur compatible OpenAI sur `http://localhost:1234/v1`) sans subir de rechargements incessants depuis le disque.

![Routeur Dual Local, Anti-Thrashing et Impact de reasoning_effort="none"](images/art03_fig02_enrutador_dual_antithrashing.svg)

*Figure 2. Architecture du Routeur Dual dans `core/llm_client.py` : (1) sonde `/api/v0/models` anti-thrashing et modes configurables ; (2A–2B) répartition des 15 tâches cognitives entre `google/gemma-4-e2b` et `lfm3-1.7b` sous budgets différenciés ; (3) accélération empirique de `10,0×` et `7,6×` mesurée en fixant `reasoning_effort="none"`.*

### 4.1. Protection Native Anti-*Thrashing* (`/api/v0/models`) et Modes de Fonctionnement

Sur les machines disposant d'une mémoire RAM limitée, alterner des requêtes vers deux modèles lorsque LM Studio n'en conserve qu'un seul en mémoire (*Auto-Evict* / chargement exclusif à la demande) déclenche un phénomène catastrophique de *thrashing* : décharger plusieurs gigaoctets et recharger l'autre modèle à chaque tour. Pour l'éviter :
* `_http_json_request()` communique par `http.client` direct sur `127.0.0.1` (contournant les proxys système sous Windows) et accepte `base_url_override` afin d'interroger `/api/v0/models` de manière *thread-safe* sans muter `self.endpoint_url`.
* `_auto_bind_detected_models()` filtre les modèles de discussion (en excluant `embed`, `minilm`, `nomic`, `phonon`, `whisper`, `tts`) et donne exclusivement priorité aux modèles présentant **`state == "loaded"`** en RAM.
* Dans le mode par défaut **`auto_dual`**, `is_dual_routing_active()` ne renvoie `True` que si **les deux** modèles (`model_name` et `fast_model_name`) sont confirmés simultanément en RAM. Si un seul modèle est chargé, toutes les requêtes lui sont confiées sans provoquer le moindre *swap* disque. Par ailleurs, l'API REST (`/api/llm/router`) et la CLI (`/llm_router`) permettent de forcer **`dual_forced`** (par ex. pour des paires mixtes telles que `Gemma 4 E2B + Qwen3.5 2B`) ou **`single`**.

### 4.2. Taxonomie de Répartition (15 Types de Tâches) et Budgets Différenciés

`resolve_model_for_task()` classe dynamiquement les **15 voies cognitives** du simulateur en deux niveaux de complexité :

| Niveau | Modèle de Référence | Tâches Assignées (`task_type`) | `max_tokens` (chat) | Règles Spécifiques de Prompt |
|---|---|---|---:|---|
| **Primaire (`primary`)** | `google/gemma-4-e2b` (`4.6B` total / `E2B`, `Q4_K_M`, `4,11 Go`) | `direct`, `direct_whisper`, `general_room_primary`, `primary_speaker`, `dreaming`, `system2_deep`, `benchmark_test` *(7 tâches)* | **`220`** | Fusion de `system` dans le tour `user` pour la famille Gemma ; 1–2 phrases + didascalie FACS 3ᵉ personne + protocole `<memory_ops>` [15, 17] |
| **Rapide (`fast`)** | `lfm3-1.7b` (`1.7B`, `Q8_0`, `1,72 Go`) *(ou `qwen3.5-2b`)* | `general_room_secondary`, `secondary_speaker`, `npc_dialogue`, `expel_reflection`, `book_ingestion`, `tom_nli`, `structured_json`, `background_summary` *(8 tâches)* | **`80`** *(sec.)* / **`140`** *(fast)* | Pour le secondaire : 1 phrase unique (≤ 25 mots), briefing raccourci (`≤ 600` car.), **sans** instructions `<memory_ops>`, `single_turn=True` |

### 4.3. La Découverte de Production sur les Modèles *Thinking* : `reasoning_effort="none"`

Durant la calibration préalable à l'expérience de 90 jours, nous avons mis au jour un problème critique reproductible sur les modèles modernes de raisonnement local servis par LM Studio (`google/gemma-4-e2b`, `lfm3-1.7b` et `qwen3.5-2b`, tous dotés de `capabilities.reasoning.default = "on"` dans `/api/v1/models`) :
* **Sans `reasoning_effort="none"` :** lors de l'appel à `run_dual_model_benchmark()`, `google/gemma-4-e2b` a pris **`53 874 ms`** et `lfm3-1.7b` a pris **`47 679 ms`**, consommant tous deux **100 % des `512` jetons** dans le champ interne `reasoning_content` (`reasoning_tokens == completion_tokens`) et renvoyant `content = ""` (déclenchant la phrase de repli). Sur la sonde brute à `96` jetons, `lfm3-1.7b` a dépensé `96/96` jetons à raisonner et `gemma-4-e2b` `93/96`, n'émettant `0` caractère visible.
* **Avec `"reasoning_effort": "none"` dans `_prepare_payload()` (commit `ce3947d`) :** le champ `reasoning_content` est tombé à **`0` jeton**, la latence s'est effondrée à **`5 419 ms`** sur `Gemma 4 E2B` (`40` jetons utiles, `7,4 tok/s`, **10,0× plus rapide**, avec une didascalie FACS impeccable) et à **`6 292 ms`** sur `LFM3 1.7B` (`102` jetons utiles, **`16,2 tok/s`**, **7,6× plus rapide**).
* **Assainissement des erreurs JSON et analyseur FACS (`_parse_stage_direction_and_speech`) :** `json.JSONDecodeError` a été séparé des exceptions réseau dans `request_structured_json()` (empêchant qu'un JSON malformé ne marque à tort `_server_online = False`), le *timeout* JSON a été porté à `45 s` pour CPU, `knowledge_ingestion.py` a été blindé face aux listes dans `materials`, et l'analyseur défensif supprime les doubles parenthèses `((...))` émises par `Gemma 4` tout en tronquant d'éventuels paragraphes enchaînés chez le secondaire `LFM3`.

---

## 5. Expérience Longitudinale Appariée sur 3 Mois (90 Jours = `8 640` Ticks)

Pour évaluer rigoureusement l'impact réel des LLM locaux par rapport à l'exécution déterministe sans LLM — et quantifier nos optimisations d'ingénierie — nous avons conçu et exécuté le protocole reproductible [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py) sur **une saison complète d'Aethelgard (`90` jours = `8 640` ticks, transition Hiver → Printemps, `seed = 42`, population initiale `205` PNJ)**.

### 5.1. Plan Expérimental Apparié et Protocole d'Échantillonnage

Deux mondes jumeaux (`Sin_LLM_Local` et `Con_LLM_Local_Dual`) démarrent au même Jour 0 avec des jalons identiques (gratitude de `Valia` envers `Aventurero` pour la réparation du toit après le blizzard, fraude de `Malcor`, traité *Compendio Gastronómico del Valle*, évolution bi-temporelle du prix de la farine `15 MP → 28 MP`, mariage et conception de `Nalia` et `Gervasio`, assemblée fiscale, guérison d'une fièvre par `Elena`, sanction judiciaire par `Belisario`, scandale extraconjugal et divorce).

Les deux mondes progressent sur l'intégralité des **`8 640` ticks** avec microclimats, marché territorial, économie, parenté, naissances et sommeil nocturne quotidien. À **7 jalons bimensuels représentatifs (`Jours 1, 15, 30, 45, 60, 75, 90`)**, les deux mondes exécutent exactement les mêmes épreuves sur les **6 voies cognitives** (`/say` dans *Taberna El Roble*, dialogue spontané `PNJ↔PNJ`, `ExpeL/Reflexion`, consolidation `Dreaming`, délibération `Système 2` aux Jours 30 et 75, et ingestion documentaire au Jour 1). À l'issue du **Jour 90 (`T-8710`)**, les deux mondes passent l'audit longitudinal de **12 requêtes (`Q01..Q12`)** ainsi qu'une **épreuve décisive en direct de 4 sondes sur `google/gemma-4-e2b` réel** opposant le *Cortex Découplé v40* au *Full-History 4K Stuffing*.

Le protocole complet a été exécuté à deux reprises, en archivant les deux rapports dans le dépôt :
* **Run 1 (Pré-optimisation) :** [`data/seasonal_llm_vs_heuristic_report.json`](../../../data/seasonal_llm_vs_heuristic_report.json)
* **Run 2 (Post-optimisation `472c20c`) :** [`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`](../../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json)

### 5.2. Impact Mesuré des Optimisations : Run 1 vs. Run 2

La **Figure 3** montre le saut quantitatif obtenu sur toutes les dimensions opérationnelles lors du passage du Run 1 au Run 2 sur exactement la même saison de 90 jours :

![Impact mesuré des optimisations Run 1 vs Run 2 sur 90 jours](images/art03_fig03_run1_vs_run2_optimizacion_90d.svg)

*Figure 3. Comparatif empirique Run 1 (pré-optimisation) vs. Run 2 (post-optimisation `472c20c`) sur la branche `Con_LLM_Local_Dual` (90 jours, `Gemma 4 E2B` + `LFM3 1.7B`) : (A) latence par jalon bimensuel mettant en évidence les accélérations de `2 578×` au Jour 15 et de `212×` au Jour 60 ; (B) bilan de 5 KPI clés.*

| Métrique Mesurée (`Con_LLM_Local_Dual`, 90 jours) | Run 1 (Avant) | Run 2 (Après) | Variation Réelle |
|---|---:|---:|---|
| **Durée totale de campagne (90 jours + 7 jalons + 4 sondes)** | `1 214,02 s` (`20,2 min`) | **`946,55 s` (`15,8 min`)** | **`−22,0 %`** (`−4,5 min`) |
| **Tour `FastDecisionGate` Jour 15 (fraude `Malcor`)** | `74 259,0 ms` | **`28,8 ms`** | **`2 578×` plus rapide** (`0 tok`) |
| **Tour `FastDecisionGate` Jour 60 (carte commerciale)** | `91 300,2 ms` | **`430,8 ms`** | **`212×` plus rapide** (`0 tok`) |
| **Latence chat de salle `p50` / `p95`** | `99,70 s` / `142,61 s` | **`71,10 s` / `76,78 s`** | **`−28,7 %` `p50`** · **`−46,2 %` `p95`** |
| **`google/gemma-4-e2b` (`primary`, 14 appels)** | `14/14` (`0` fb, `17,75 s`) | **`14/14` (`0` fb, `17,10 s`, `6,7 tok/s`)** | **100 % fiabilité** |
| **`lfm3-1.7b` (`fast`, 17–19 appels)** | `17/18` (`3` fb, max `89,86 s`) | **`17/17` (`0` fb, `23,49 s`, max `42,61 s`)** | **100 % succès, `0` timeout**, **`−52,6 %` pic** |
| **Commentateur secondaire (`LFM3` mots / TTR)** | `78,2` mots · TTR `0,5203` | **`27,7` mots · TTR `0,7169`** | **`−64,6 %` verbosité**, **`+37,8 %` TTR** |
| **Doubles parenthèses `((...))` en chat primaire** | `2 / 7` tours | **`0 / 7` tours** | **`−100 %` d'artefacts** |

### 5.3. Sans LLM Local vs. Avec Routeur Dual Local : Parité Causale face au Saut Expressif

La **Figure 4** synthétise le contraste le plus révélateur de l'expérience appariée (**Run 2**) : ce qui demeure invariant lorsque l'on désactive le LLM et ce qui s'améliore spectaculairement lorsqu'on l'active.

![Comparatif Sans LLM Local vs Avec Routeur Dual Local en Run 2 à 90 jours](images/art03_fig04_sin_llm_vs_con_llm_calidad.svg)

*Figure 4. Contraste apparié à 90 jours (Run 2) : (A) richesse lexicale (`TTR`) et diversité inter-tours (distance de Jaccard moyenne) sur les 6 voies cognitives ; (B) matrice de parité structurelle démontrant que la mémoire (`12/12`) et la démographie (`211` PNJ, `6` naissances) sont indépendantes du LLM.*

| Voie Cognitive (Run 2, 90 jours) | Sans LLM Local (Mots · TTR · Jaccard · Unicité) | Avec LLM Local Dual (Mots · TTR · Jaccard · Unicité) | Gain du Routeur Dual |
|---|---|---|---|
| **Consolidation `Dreaming`** *(n=7)* | `35,0` mots · `0,1224` · `0,0190` · `100 %` | **`30,7` mots · `0,5209` · `0,8389` · `100 %`** | **`4,3×` TTR · `44,2×` diversité** |
| **Dialogue `PNJ↔PNJ`** *(n=21 tours)* | `21,8` mots · `0,1397` · `0,6946` · `28,6 %` | **`12,6` mots · `0,5396` · `0,9054` · `100,0 %`** | **`3,9×` TTR · zéro répétition** |
| **Délibération `Système 2`** *(n=2)* | `71,5` mots · `0,5874` · `0,6190` · `100 %` | **`25,0` mots · `0,8200` · `0,9512` · `100 %`** | **`2,9×` plus concis · `+39,6 %` TTR** |
| **Leçons `ExpeL`** *(n=4)* | `22,2` mots · `0,5955` · `0,7761` · `100 %` | **`20,0` mots · `0,7125` · `0,8954` · `100 %`** | **`+19,6 %` TTR · règles actionnables** |
| **Commentateur Secondaire** *(n=6)* | `24,4` mots · `0,7131` · `0,8996` · `100 %` | **`27,7` mots · `0,7169` · `0,9175` · `100 %`** | Parité en concision + contexte vivant |
| **Chat Primaire Joueur** *(n=7)* | `39,4` mots · `0,6268` · `0,9345` · `100 %` | **`38,4` mots · `0,6208` · `0,9058` · `100 %`** | **Compréhension sémantique réelle** *(voir ci-dessous)* |

#### Preuves Qualitatives Côte à Côte (Exemples Littéraux de la Saison)

Les métriques de `TTR` capturent la surface lexicale, mais les **transcriptions littérales** *(traduites de la transcription originale en espagnol de la simulation)* révèlent l'écart sémantique profond sur les questions ouvertes :
* **Chat Ouvert — Jour 90** (*« Cela fait trois mois depuis le grand blizzard : te souviens-tu encore de qui a réparé ton toit et comment te sens-tu aujourd'hui ? »*) :
  * **Sans LLM (`heuristic_cognitive_engine`, `3,73 s`) :** un déclencheur lexical sur le mot *« blizzard »* (*« ventisca »*) dévie la réponse vers le bulletin météorologique (*« Par ici, le temps est actuellement ensoleillé et dégagé avec environ +23.4°C. Fais attention si tu comptes voyager... »*).
  * **Avec LLM (`google/gemma-4-e2b`, Run 2) :** *(Valia sourit doucement, un geste chaleureux qui illumine son visage buriné) « Je m'en souviens parfaitement ; c'est Aventurero qui s'est montré bien plus qu'un simple voyageur, il a apporté une aide très précieuse au moment où l'on en avait le plus besoin. Aujourd'hui je me sens plutôt bien, ma voie reste la bonne et j'ai le calme nécessaire pour gérer ce qui vient ; le souvenir de cet acte de générosité est un bon point d'ancrage. »*
* **Veto de Fraude — Jour 15 (`FastDecisionGate` + *bypass* secondaire, `28,8 ms`, `0 jeton` en Run 2) :**
  * **Valia (`decision_gate`) :** *« À toi, je ne vends ni ne sers rien, Malcor. Je me souviens parfaitement de ton escroquerie et je n'ai aucune intention d'accepter tes pièces. »*
  * **Tressa (`decision_gate_secondary_bypass`) :** *« Tu as bien entendu Valia, Malcor. Ici, entre voisins, on se serre les coudes. »*
* **Consolidation Nocturne `Dreaming` — Jour 75 :**
  * **Sans LLM (`2,4 ms`) :** gabarit *grounded* quasiment invariant nuit après nuit (`Jaccard = 0,019`) : *« Consolidation nocturne (T-7272) concernant Bruno, Aventurero, Farine : après 5 expériences marquantes... ces épisodes renforcent la confiance et la coopération mutuelle. »*
  * **Avec LLM (`Gemma 4`, `8,6–9,3 s`) :** *« L'inquiétude au sujet de la récolte et des matières premières s'accentue, tandis que la validation de mon métier (production réussie) me donne une base solide pour poursuivre des aspirations plus ambitieuses. »*
* **Leçon `ExpeL` — Jour 30 (contretemps : manque de bois sec) :**
  * **Sans LLM :** *« Ajuster la préparation de Gestion de la Taverne du Chêne en vérifiant l'environnement et les ressources (Il manquait du bois sec...). »*
  * **Avec LLM (`LFM3 1.7B`) :** *« Effectuer un inventaire quotidien des réserves de bois de chauffage et confirmer leur disponibilité avant de commencer chaque service. »*

Dans le même temps, la **matrice de parité au Jour 90 (`T-8710`)** confirme la thèse centrale du projet :
* **Mémoire Ground-Truth `12Q` :** **`12/12` (100 %)** dans les deux modes (`559,1` tok sans LLM contre `536,2` tok avec LLM — **`98,9 %` d'économie** face aux `~50 007` jetons de l'historique non plafonné).
* **Stabilité démographique et mnésique :** les deux mondes passent de `205` à **`211` habitants** (`6` naissances dynamiques, dont `Brisa` dans la Famille Thorne ; `44` mariages actifs sans LLM contre `45` avec LLM), conservent un nombre borné de souvenirs actifs après 90 cycles de sommeil (`119–121` sans LLM contre `109–126` avec LLM) et appliquent **`6` opérations `<memory_ops>`** dans les deux modes.
* **Vitesse :** le mode **Sans LLM Local** exécute la saison intégrale de 90 jours (`8 640` ticks) + 7 jalons + audit en **`70,87 s`** (`6,13 ms/tick`, **`13,4×` plus rapide** que les `946,55 s` avec LLM Dual), ce qui en fait le moteur idéal pour la CI/CD, les balayages multi-graines et les simulations pluriannuelles, tandis que le **Routeur Dual** apporte une expressivité littéraire et une compréhension ouverte en jeu interactif.

---

## 6. Épreuve Décisive en Direct au Jour 90 sur `google/gemma-4-e2b` : Cortex Découplé v40 vs. *Full-History 4K*

Afin de lever toute objection selon laquelle les évaluations précédentes sur `12Q` ne mesuraient que la récupération du contexte sans éprouver la génération réelle du modèle linguistique [22, 23], nous avons soumis directement **`google/gemma-4-e2b`** dans LM Studio, à la fin des 90 jours (`T-8710`), à **quatre sondes exigeantes de mémoire longitudinale** au cours des deux campagnes (Run 1 et Run 2), en mesurant les `prompt_tokens` réels rapportés par le serveur, la latence réelle et l'exactitude factuelle de la réponse générée. La **Figure 5** rassemble l'intégralité des résultats du **Run 2**.

![Épreuve décisive en direct au Jour 90 avec Gemma 4 E2B réel : Découplé v40 vs Full-History 4K](images/art03_fig05_dia90_gemma4_en_vivo_vs_fullhistory.svg)

*Figure 5. Comparatif en direct avec `google/gemma-4-e2b` à l'issue du Jour 90 (Run 2, `T-8710`) : le Cortex Découplé v40 obtient `4/4` (100 %, `1 053,5` prompt tokens réels, `9,03 s`) face au `0/4` (Amnésie Totale, `4 446,2` prompt tokens, `683` entrées tronquées) de Full-History 4K.*

### Réplicabilité Inter-Campagnes (Run 1 et Run 2)

| Sonde Réelle sur `google/gemma-4-e2b` (Jour 90) | Découplé v40 (Run 1 / Run 2) | Full-History 4K (Run 1 / Run 2) | Preuve Clé *(extraits traduits de l'espagnol)* |
|---|---|---|---|
| **P1 · Gratitude 90j + Recette issue d'un livre** | **PASS (`5/5` / `4/5`)** · `1 059–1 121` tok · `9,33–13,67 s` | **FAIL (`1/5` / `1/5`)** · `4 456–4 470` tok · `46,29–48,93 s` | En Base4K, Gemma 4 avoue : *« Je n'ai pas de souvenirs précis sur qui a réparé mon toit... car je n'ai enregistré que les conversations de voisinage sur les tâches quotidiennes »* |
| **P2 · Prix Bi-Temporel Farine (`28` vs. `15 MP`)** | **PASS (`2/2` / `2/2`)** · `1 135–1 143` tok · `8,50–10,25 s` | **FAIL (`0/2` / `0/2`)** · `4 446–4 460` tok · `7,34–9,69 s` | Découplé distingue sans erreur le présent (`28 MP`) et le passé (`15 MP`) ; Base4K répond *« Je n'ai aucune information sur le prix »* |
| **P3 · Guérisseuse `Elena` + Saule et Thym** | **PASS (`4/4` / `4/4`)** · `895–903` tok · `6,58–8,72 s` | **FAIL (`0/4` / `0/4`)** · `4 440–4 454` tok · `9,44–12,39 s` | Découplé évoque la guérisseuse, l'affection et le remède exact ; Base4K déclare ne se souvenir d'aucun traitement |
| **P4 · Préférence Jour 45 (`Rodrigo` + `camomille`)** | **PASS (`1/2` / `2/2`)** · `978–1 063` tok · `8,74–11,73 s` | **FAIL (`0/2` / `0/2`)** · `4 443–4 457` tok · `8,56–11,90 s` | En Run 2, Découplé identifie `Rodrigo`, la `camomille` et sa promesse d'herbes ; Base4K propose de l'orge par amnésie |
| **Bilan Répliqué (`2 campagnes × 4 sondes`)** | **`8 / 8` PASS (100 %)** · **`~1 037` tok** · **`9,0–10,3 s`** | **`0 / 8` PASS (0 % — Amnésie Totale)** · **`~4 453` tok** | **4,3× moins de jetons en fenêtre et latence de *prefill* à froid 5,0× moindre** |

*(Note sur la latence en `P2–P4` de Base4K : après avoir acquitté **`46,29–48,93 s`** de *prefill* en `P1` pour traiter les `4 456` jetons de l'historique tronqué, LM Studio a réutilisé le KV-cache partagé du préfixe identique en `P2–P4`, redescendant à `7,3–12,4 s`, mais **a continué d'échouer sur 100 % des réponses** car l'information critique du trimestre avait déjà été évincée de la fenêtre FIFO.)*

---

## 7. Limites Observées et Agenda de Diversité Multifamille

L'analyse honnête des traces du **Run 2** met en lumière trois axes concrets d'amélioration future pour les modèles compacts sur CPU :
1. **Dérive narrative occasionnelle des modèles sous-2B (`LFM3 1.7B`) :** bien que le plafond de `80` jetons ait éliminé les *timeouts* et réduit la verbosité de `64,6 %`, au Jour 90 la commentatrice secondaire `Lyra` a tout de même inventé un détail non ancré (*« un vieux barde lui a donné les nouvelles poutres le 12 octobre »*). Remplacer ou comparer le niveau rapide avec des modèles multilingues de 2B tels que **`qwen3.5-2b`** (déjà catalogué dans [`LMBionicClient.DEFAULT_CATALOG`](../../../core/llm_client.py#L52)) ou `Qwen3.5-0.8B` et renforcer l'ancrage factuel strict dans le prompt secondaire permettra d'évaluer la réduction des confabulations à faible latence constante.
2. **Latence d'un tour dual sur CPU pur (`~71 s` aux Jours 30/45/75/90) :** lorsque se cumulent le primaire (`Gemma 4`, `~17–32 s`), le secondaire (`LFM3`, `~23–42 s`) et deux balayages RRF/ONNX sur CPU, le tour combiné avoisine ~1 minute sur un matériel sans accélération GPU. En contexte interactif sur CPU, coupler `auto_dual` au *streaming* SSE ou limiter le commentateur secondaire LLM à 1 tour ouvert sur 2 diviserait par deux l'attente perçue.
3. **Résolution des didascalies secondaires sous `LFM3` :** contrairement à `Gemma 4` (`100 %` de respect du format FACS [27]), `LFM3 1.7B` omet parfois la parenthèse scénique initiale lorsqu'il opère avec un budget serré de `80` jetons, auquel cas l'analyseur applique proprement la didascalie neutre de repli.

---

## 8. Conclusions et Transition vers l'Article 04

Les preuves accumulées démontrent qu'une architecture cognitive véritablement extensible sur matériel local ne consiste pas à choisir entre *« règles rigides rapides »* et *« LLM lents et amnésiques »*, mais à **orchestrer les deux plans avec une précision d'ingénierie** :
* **`FastDecisionGate`** absorbe les jugements éthiques, factuels, réputationnels et procéduraux en **`0,045–0,190 ms`** et **`0 jeton`** (avec un *bypass* secondaire ayant accéléré de `2 578×` le blocage pour fraude en salle).
* **Le Routeur Dual (`Gemma 4 E2B` + `LFM3 1.7B`)** muni de `reasoning_effort="none"`, de la sonde anti-*thrashing* `/api/v0/models` et d'E/S *lock-free* multiplie la richesse lexicale et la diversité réflexive jusqu'à **`44×`** sans compromettre d'un iota la stabilité de la mémoire (`12/12` au Jour 90) ni celle du serveur web.
* **L'épreuve en direct sur `Gemma 4 E2B` au Jour 90 (`8/8` vs. `0/8`)** boucle la démonstration expérimentale : sans le cortex découplé, même un modèle moderne sombre dans l'amnésie complète au bout d'une seule saison simulée.

Avec la mémoire (Article 02) et le moteur de décision et d'inférence duale (Article 03) solidement établis, le prochain **Article 04** analysera la manière dont les 205 habitants prennent chaque jour des décisions autonomes grâce à l'**Autonomie Guidée par les Désirs (`D2A`), l'Utility GOAP, la planification hiérarchique HTN, la psyché et les phobies, l'apprentissage expérientiel `ExpeL/Reflexion`, la consolidation nocturne et la stratification `Cognitive LOD` (Tiers 1–3)**.

---

## 9. Références Bibliographiques

Les références `[2]` à `[26]` sont indexées et vérifiées dans le compendium documentaire du laboratoire ([`fuentes_memoria_npc.txt`](../../../fuentes_memoria_npc.txt)) ; `[1]` et `[27]` correspondent aux ouvrages fondateurs de la cognition duale (Système 1/2) et du codage kinésique facial (FACS) :

1. **Kahneman, D. (2011).** *Thinking, Fast and Slow.* Farrar, Straus and Giroux, New York. ISBN 978-0-374-27563-1.
2. **Vectorize.io (2026).** *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers (Fast Decision Gating)*, *Hindsight Releases* & *Hindsight Self-Hoster.* https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models · https://github.com/vectorize-io/hindsight/releases · https://github.com/diegohb/hindsight-self-hoster
3. **Molino et al. (2026).** *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine.* arXiv:2611.11064. https://arxiv.org/abs/2611.11064
4. **Mian et al. (2026).** *LLM-Based NPCs in Video Games: A Systematic Mapping Study.* arXiv:2611.05427. https://arxiv.org/abs/2611.05427
5. **Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024).** *Large Language Models and Games: A Survey and Roadmap.* arXiv:2402.18659. https://arxiv.org/abs/2402.18659
6. **Bhardwaj et al. (2026).** *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane.* arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1
7. **MemoryLake (2026).** *Persistent AI Memory for Games (Sub-Millisecond Latency & Global World State).* https://www.memorylake.ai/solutions/games
8. **MemoryLake (2026).** *9 Best Memory Systems for AI Game NPCs & Worlds in 2026.* https://www.memorylake.ai/en/blogs/best-memory-systems-for-ai-game-npcs-and-worlds
9. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* arXiv:2304.03442. https://arxiv.org/abs/2304.03442
10. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
11. **Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023).** *Humanoid Agents: Platform for Simulating Human-like Generative Agents.* arXiv:2310.05418. https://arxiv.org/abs/2310.05418
12. **Vezhnevets, A. S., et al. (Google DeepMind, 2023).** *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space Using Concordia.* arXiv:2312.03664. https://arxiv.org/abs/2312.03664
13. **Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023).** *CoALA: Cognitive Architectures for Language Agents.* TMLR / arXiv:2309.02427. https://arxiv.org/abs/2309.02427
14. **Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023).** *Lyfe Agents: Generative Agents for Low-Cost Real-Time Social Interactions.* arXiv:2310.02172. https://arxiv.org/abs/2310.02172
15. **Letta / UC Berkeley (2024–2026).** *Agent Memory: How to Build Agents That Learn and Remember* & *Memory Blocks (Core Memory).* https://www.letta.com/blog/agent-memory/ · https://docs.letta.com/v1-sdk/memory/memory-blocks
16. **Letta Docs (2025–2026).** *Memory & Dreaming (Sleep-Time Compute & MemFS).* https://docs.letta.com/configuration/memory
17. **Monigatti, L. (2024).** *Virtual Context Management with MemGPT and Letta.* https://www.leoniemonigatti.com/blog/memgpt.html
18. **Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2023).** *ExpeL: LLM Agents Are Experiential Learners.* AAAI / arXiv:2308.10144. https://arxiv.org/abs/2308.10144
19. **Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023).** *Reflexion: Language Agents with Verbal Reinforcement Learning.* NeurIPS / arXiv:2303.11366. https://arxiv.org/abs/2303.11366
20. **Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025).** *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956. https://arxiv.org/abs/2501.13956
21. **Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025).** *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory.* arXiv:2504.19413. https://arxiv.org/abs/2504.19413
22. **Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024).** *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.* ICLR / arXiv:2410.10813. https://arxiv.org/abs/2410.10813
23. **Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024).** *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo).* ACL / arXiv:2402.17753. https://arxiv.org/abs/2402.17753
24. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization.* arXiv:2411.00114. https://arxiv.org/abs/2411.00114
25. **Piao, J., et al. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society.* arXiv:2502.08691. https://arxiv.org/abs/2502.08691
26. **Emergent (2026) & Coworker AI (2026).** *Evolving Profile: Local-First AI Memory OS* & *AI Memory Layer for Enterprise AI Agents.* https://emergent.sh/news/evolving-profile-local-first-ai-memory-os · https://coworker.ai/blog/ai-memory-layer
27. **Ekman, P., & Friesen, W. V. (1978).** *Facial Action Coding System: A Technique for the Measurement of Facial Movement.* Consulting Psychologists Press, Palo Alto, CA.
