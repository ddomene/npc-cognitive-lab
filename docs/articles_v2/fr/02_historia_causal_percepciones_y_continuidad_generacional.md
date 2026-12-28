# Article V2-02 — Histoire Causale, Perceptions Divergentes et Continuité Générationnelle en 7 Couches

> ⬅️ [Retour au README principal](../../../README.fr.md) · 📚 [Index de la Série Scientifique v2](README.md) · ◀️ [Article V2-01 : Moteur Universel Multi-Époques](01_motor_multiepoca_y_topologia_declarativa.md) · ▶️ [Article V2-03 : Science Autonome et Sandbox DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · ⏳ [Études de Cas Longitudinales (90j → 300a)](estudios_longitudinales/README.md)  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../02_historia_causal_percepciones_y_continuidad_generacional.md) · [🇬🇧 English](../en/02_historia_causal_percepciones_y_continuidad_generacional.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../de/02_historia_causal_percepciones_y_continuidad_generacional.md)
>
> **Série :** NPC Cognitive Lab v2.0 — Documentation Scientifique Intégrale (Article **V2-02** sur 06)  
> **Modules audités :** [`core/world_history.py`](../../../core/world_history.py) · [`core/generational_continuity.py`](../../../core/generational_continuity.py) · [`core/kinship_engine.py`](../../../core/kinship_engine.py) · [`core/conversational_arbiter.py`](../../../core/conversational_arbiter.py) · [`core/multiscale_engine.py`](../../../core/multiscale_engine.py)  
> **État de vérification :** `182/182` tests `pytest` au vert · `all_invariants_ok = true` · Jeu de données empirique reproductible dans [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026` + évaluation LLM en direct `command-a` / `command-r7b`)

![Couverture éditoriale de V2-02 — Graphe d'histoire causale, bifurcation de rumeurs/propagande et continuité générationnelle en sept couches](../images/v2_02_portada_historia_causal_y_generaciones.jpg)

---

## Résumé (*Abstract*)

Simuler des sociétés qui perdurent sur des décennies ou des siècles exige de résoudre deux problèmes scientifiques rarement abordés conjointement dans les systèmes d'agents génératifs : (1) **comment structurer l'histoire émergente sous la forme d'un graphe causal vérifiable qui distingue les faits objectifs des perceptions sociales biaisées** (rumeurs, propagande, légendes) sans s'effondrer en mémoire ni briser les liens lors de l'archivage d'événements anciens ; et (2) **ce qui survit, ce qui se transforme et ce qui se perd lorsqu'un individu décède et qu'émerge une nouvelle génération**.

Ce deuxième article de la **Série v2** dissèque les deux moteurs construits dans les Blocs `2`, `12` et `13–18` pour répondre à ce double défi : [`WorldHistoryEngine`](../../../core/world_history.py) et [`GenerationalContinuityEngine`](../../../core/generational_continuity.py). Le premier enregistre chaque fait sous la forme d'un nœud [`HistoricalEvent`](../../../core/world_history.py#L19-L48) typé selon **36 profils épistémiques** répartis en trois bandes de certitude (`hecho_confirmado ≥ 0,80`, `testimonio 0,50–0,79` et `rumor_o_indicio < 0,50`), avec résolution automatique du biome, des patronymes et des témoins oculaires (`actor` vs. `affected` vs. `witness`), liens bidirectionnels `causes ↔ consequences`, séparation stricte **Fait Objectif vs. Perception Sociale** (`propagate_social_perception()` à impact réel sur la réputation régionale et la mémoire bi-temporelle) et **archivage indexé non destructif** (`archived_events` + `archived_digests`). Le second applique au décès de chaque PNJ une **continuité en 7 couches** (familiale, sociale, économique selon le régime de l'époque `primogeniture` / `equal_split` / `communal_trust`, institutionnelle, culturelle, scientifico-technologique et historique) sous la règle invariante **HÉRITER ≠ APPRENDRE** (`skills_auto_cloned_to_heir = False`) : les héritiers reçoivent patrimoine, dettes, réputation et carnets physiques, mais ne reconstruisent les compétences pratiques que par étude active (`study_inherited_document()`, maîtrise initiale de `24 %`), rendant possibles la perte réelle de savoir, la variation vocationnelle autonome, l'évolution institutionnelle (`guild → school`), la réinterprétation culturelle, les monuments frappés d'oubli d'auteur au bout de `50` ans et les récits familiaux conflictuels injectés dans le dialogue vivant.

Dans la batterie empirique officielle de **90 jours à 300 ans** sur Aethelgard (`seed=2026`), le graphe croît de `20` événements (`6` arêtes) à **`3 100` événements (`1 200` actifs + `1 900` archivés indexés) et `1 649` arêtes causales**, tout en maintenant **`0` arête brisée**, **`0` contradiction biographique** et **`0` clonage automatique de compétences** au fil de **`795` legs traités**, **`278` variations vocationnelles**, **`78` documents physiques**, **`99` réinterprétations culturelles**, **`12` monuments (`10` à l'auteur oublié, `83,3 %`)** et **`12` récits familiaux en conflit**. Dans le dialogue vivant apparié avec le LLM dual (`command-a` + `command-r7b`), les PNJ intègrent organiquement monuments, querelles de lignée et technologies héritées sur trois siècles (`1200 → 1500`), portant la richesse lexicale (*Type-Token Ratio*) de `0,5484` à **`0,7730` (`+41,0 %`)** et produisant des biographies et généalogies `llm_verified` (telle la **Famille Thorne** : `44` vivants, `17` défunts, `8` générations, `179` événements) avec `grounding_score = 1,00`.

**Mots-clés :** *Histoire Causale Émergente, Graphes Acycliques Orientés (DAG), Épistémologie Sociale, Propagande et Rumeurs, Continuité Générationnelle en 7 Couches, Mémoire Collective, Monuments et Oubli Historique, Héritage Économique, Institutions comme Mémoire Externe.*

---

## 1. Motivation Scientifique : Au-delà du Journal Plat et du Clone Générationnel

Lorsqu'une simulation multi-agents s'exécute sur quelques jours simulés — comme dans *Smallville* [1] ou dans la Série v1 d'Aethelgard —, un journal chronologique d'événements et une mémoire épisodique individuelle suffisent à préserver la cohérence. En revanche, dès que l'on franchit la frontière des générations (25, 125 ou 300 ans), quatre défaillances classiques documentées dans la littérature sur la simulation sociale, la mémoire collective et l'histoire computationnelle apparaissent [2, 3, 4, 5] :

1. **Journaux plats sans structure causale :** stocker des chaînes textuelles telles que *« Jour 15 : une subvention a été votée »* empêche de reconstituer *pourquoi* elle a été votée (une tempête dans la ferme ayant coupé les routes de farine), *qui* en fut l'acteur principal par opposition à un simple témoin présent, et *quels* effets différés elle a déclenchés (propagande d'une faction marchande et perte de confiance régionale). Comme le formalise Pearl [6], la causalité exige des arêtes orientées explicites et des préconditions vérifiables, et non une simple antériorité temporelle.
2. **Confusion entre Vérité du Monde et Croyance Sociale :** si une rumeur ou une campagne de propagande écrase le registre historique ou demeure sans conséquences opérationnelles, on perd la tension la plus féconde de l'histoire humaine : la coexistence entre ce qui s'est **réellement produit** et les **versions déformées** qui circulent au sein d'une communauté et influencent ses décisions commerciales et politiques [7, 8].
3. **L'erreur du « clone biologique » dans l'héritage générationnel :** de nombreux simulateurs de longue durée simplifient la relève générationnelle en recopiant les attributs, compétences et croyances du parent vers l'enfant. Or, dans l'évolution culturelle humaine étudiée par Boyd & Richerson [9] et Henrich [10], **l'héritage matériel et social n'équivaut pas à l'apprentissage procédural** : un fils peut hériter d'une boulangerie, d'un pécule et d'un carnet de recettes, mais s'il ne pratique ni n'étudie activement, ce savoir-faire se dégrade ou s'éteint ; et s'il choisit de changer de métier, de contester une tradition ou de vendre l'atelier, il engendre une variation historique authentique.
4. **Immortalité artificielle ou effacement destructif du passé :** soit les simulateurs purgent les événements anciens de la RAM (brisant l'arbre causal historique), soit chaque monument et tradition demeure immuable et parfaitement attribué pendant des siècles, en contradiction avec les dynamiques réelles de mémoire communicative vs. mémoire culturelle étudiées par Halbwachs [3], Assmann [4] et Nora [5].

---

## 2. Architecture Intégrée : `WorldHistoryEngine` + `GenerationalContinuityEngine`

La **Figure 1** présente la conception complète des deux moteurs ainsi que leurs contrats exacts d'interaction. On remarquera la direction du flux de vérité : **le monde produit des faits structurés dans `WorldHistoryEngine` et des transformations réelles dans `GenerationalContinuityEngine` AVANT qu'aucun historien ou LLM ne les raconte**.

![Architecture d'Histoire Causale, Perceptions Divergentes et Continuité Générationnelle en 7 Couches](images/v2_02_fig01_arquitectura_historia_y_7_capas.svg)

*Figure 1. Schéma technique de [`WorldHistoryEngine`](../../../core/world_history.py) (en haut : enregistrement typé en 36 profils épistémiques, séparation Fait Objectif vs. Perception Sociale, graphe causal bidirectionnel et archive indexée non destructive) couplé à [`GenerationalContinuityEngine`](../../../core/generational_continuity.py) (en bas : invariant HÉRITER ≠ APPRENDRE et les 7 couches de continuité générationnelle).*

---

## 3. Le Graphe Causal des Événements et l'Épistémologie de la Preuve (`core/world_history.py`)

### 3.1. Anatomie de `HistoricalEvent` et des 36 Profils Épistémiques

Chaque événement significatif produit par n'importe quel sous-système (économie, climat, assemblée, parenté, science, institutions, culture, diplomatie) se matérialise sous la forme d'un [`HistoricalEvent`](../../../core/world_history.py#L19-L48) muni d'un identifiant monotone `evt_<tick:06d>_<seq:04d>`. Avant son insertion, [`_enrich_context()`](../../../core/world_history.py#L70-L105) enrichit automatiquement l'enregistrement à partir de l'état réel du `WorldServer` :
- **Résolution du biome :** si l'appelant a transmis `region="global"`, le moteur résout le biome réel depuis `ws.locations[location_id].region`.
- **Résolution généalogique des familles :** associe automatiquement `family_name` à chaque participant vivant ou dynamique (`ws.kinship.dynamic_npcs`).
- **Séparation stricte entre acteurs et témoins oculaires (PFC §16.3) :** capture jusqu'à `4` occupants présents dans le lieu qui n'ont **pas** pris part à l'action, en les inscrivant dans `evidence["witnesses"]` et `participant_roles[occ] = "witness"` afin que l'Historien puisse mentionner qui a assisté à un fait **sans jamais lui attribuer de responsabilité causale**.

Contrairement à un journal binaire où tous les faits disposent de la même fiabilité, [`_DEFAULT_EVENT_PROFILES`](../../../core/world_history.py#L110-L147) assigne à **`36` types d'événements** un triplet épistémique `(sources, certainty, duration_ticks)` qui classe l'ensemble de l'histoire en **trois bandes de certitude** (`hecho_confirmado`, `testimonio`, `rumor_o_indicio`) :

| Bande Épistémique | Plage de `certainty` | Exemples de `event_type` dans `_DEFAULT_EVENT_PROFILES` | Sources Primaires Hétérogènes | Durée Typique |
| :--- | :---: | :--- | :--- | :---: |
| **`hecho_confirmado`** | **`0,80 – 1,00`** | `founding` (`0,99`), `monument` (`0,99`), `political_law` (`0,98`), `death_legacy` (`0,98`), `birth` (`0,98`), `invention` (`0,97`), `rule_extension` (`0,98`), `economic_crisis` (`0,94`), `conflict` (`0,85`) | `assembly_record`, `institutional_archive`, `civil_registry`, `market_ledger`, `scientific_trial`, `civic_inscription`, `sandbox_audit` | `1 – 96` ticks |
| **`testimonio`** | **`0,50 – 0,79`** | `society_divergence` (`0,74`), `knowledge_loss` (`0,72`), `cultural_shift` (`0,70`), `crime` (`0,68`), `scandal` (`0,64`) | `witness_testimony`, `oral_tradition`, `community_report`, `trade_caravan_report` | `1 – 96` ticks |
| **`rumor_o_indicio`** | **`< 0,50`** | `family_narrative` (`0,45`), `rumor_indication` (`0,42` propagande/rumeur ; `0,38` légende) | `oral_tradition`, `family_memory`, `unverified_rumor` | `1 – 12` ticks |

### 3.2. Graphe Causal Bidirectionnel et Archive Indexée Non Destructive

Lors de l'enregistrement d'un événement muni de `causes=[...]`, [`record_event()`](../../../core/world_history.py#L211-L215) met automatiquement à jour la liste inverse `consequences` de chaque événement cause — **même si cette cause a déjà été transférée dans l'archive historique** — via `self.get_event(cid)`.

Lorsque `len(self.event_order)` dépasse `self.max_events`, le moteur ne détruit jamais l'enregistrement : [`_archive_oldest_event()`](../../../core/world_history.py#L223-L244) extrait l'événement le plus ancien de la fenêtre active `self.events`, le conserve intégralement dans `self.archived_events[oldest_id]` et ajoute un résumé indexé dans `self.archived_digests`. Tant [`trace_causal_ancestry()`](../../../core/world_history.py#L399-L428) que [`trace_causal_descendants()`](../../../core/world_history.py#L430-L459) exécutent un parcours BFS bidirectionnel (jusqu'à la profondeur `8`) de manière transparente sur `events ∪ archived_events` :

```mermaid
flowchart TD
    IN["Nouvel événement (climat / économie / loi / legs / invention)"] --> ENR["_enrich_context() + _DEFAULT_EVENT_PROFILES"]
    ENR --> REC["record_event() : crée evt_TTTTTT_NNNN dans self.events"]
    REC --> LINK["Lien bidirectionnel causes <-> consequences (via get_event())"]
    LINK --> CHK{"len(event_order) > max_events ?"}
    CHK -->|"Non"| ACT["Reste dans la fenêtre active self.events"]
    CHK -->|"Oui"| ARCH["_archive_oldest_event()"]
    ARCH --> STORE["Déplace le nœud intact vers archived_events + résumé dans archived_digests"]
    STORE --> QUERY["trace_causal_ancestry() / descendants() / query_events(include_archived=True)"]
    ACT --> QUERY
    QUERY --> ZERO["Invariant vérifié à 300 ans : 1 900 archivés · 0 arête brisée"]
```

### 3.3. Séparation Stricte : Fait Objectif vs. Perception Sociale à Effet Réel

Une contribution essentielle des Blocs 2 et 13 réside dans [`propagate_social_perception()`](../../../core/world_history.py#L305-L394). Lorsqu'une faction, une famille ou un témoin interprète un fait de manière biaisée (`distortion_type ∈ {"accurate", "interpretation", "rumor", "propaganda", "legend"}`), le moteur exécute **quatre actions couplées sans jamais corrompre la vérité objective** :

```mermaid
sequenceDiagram
    participant Faction as "Observateur (Faction / Famille)"
    participant Hist as "WorldHistoryEngine"
    participant Cont as "GenerationalContinuity"
    participant Cortex as "BiTemporalMemoryStore (Agents)"
    participant Historian as "WorldHistorian (Lecture seule)"

    Faction->>Hist: propagate_social_perception(event_id, belief, "propaganda", target="Bruno", trust_delta=-0.35)
    Hist->>Hist: record_perception() -> ev.perceptions[observer] (action_summary OBJECTIF INTACT)
    Hist->>Cont: update_regional_reputation(region="granja", entity="Bruno", delta=-0.35)
    Cont-->>Cont: commercial_bias mis à jour dans [-0.35, +0.35]
    Hist->>Cortex: assert_fact(Bruno, "alerta_estafa", belief, source="social_transmission", confidence=0.45)
    Hist->>Hist: record_event("rumor_indication", causes=[event_id], certainty=0.42)
    Historian->>Hist: reconstruct_event_dossier(event_id)
    Hist-->>Historian: truth_vs_perceptions { objective_fact, divergent_versions, has_social_distortion=True }
```

Ainsi, la propagande **produit des effets tangibles** au sein de la simulation (elle pénalise la réputation régionale de `Bruno` dans `granja` avec `trust_delta = -0.35`, injecte une `alerta_estafa` de confiance `0,45` dans la mémoire bi-temporelle de jusqu'à `4` agents hydratés, ce qui affecte prix et contrats, et crée un nœud causal enfant `rumor_indication` de certitude `0,42`), tandis que le fait objectif (`evt_001440_0003` : *approbation par 6 voix contre 0 de la subvention d'urgence*) demeure immuable pour l'audit forensique.

---

## 4. Continuité Générationnelle en 7 Couches : Ce qui s'Hérite, Ce qui s'Apprend et Ce qui se Perd

Au décès d'un habitant, [`GenerationalContinuityEngine.process_npc_death_legacy()`](../../../core/generational_continuity.py#L506-L835) élabore un registre auditable en **sept couches différenciées** qui articule la transmission intergénérationnelle sans jamais recourir au clonage artificiel de l'agent défunt.

### 4.1. Invariant Central (§12.3) : HÉRITER ≠ APPRENDRE

| Dimension du Personnage | Héritée automatiquement au décès ? | Mécanisme Exact dans `core/generational_continuity.py` | Conséquence Historique |
| :--- | :---: | :--- | :--- |
| **Patrimoine monétaire** | **Oui** *(selon le régime d'époque)* | `primogeniture` (`100 %` à l'héritier principal) · `equal_split` (partage équitable entre tous les héritiers vivants) · `communal_trust` (`50 %` à la Trésorerie Communale + `50 %` partagés) | Permet de comparer la concentration patrimoniale médiévale, l'égalitarisme classique et le fonds commun orbital |
| **Prêts, contrats et propriétés** | **Oui** | Transfert de titularité dans `agency_toolbox.loans` (`débiteur`/`créancier -> primary_heir`), ateliers et parcelles (`LocationSpace.owner_npc`, `BuildablePlot.builder_id`) ; défaut de paiement en l'absence d'héritiers | Les dettes et biens immobiliers persistent entre générations ; un descendant peut les céder volontairement (`transfer_or_sell_property()`) |
| **Réputation familiale et réseau social** | **Oui** | `inherited_reputations[family_name]` + `regional_reputations[region]` (`get_effective_reputation()`, biais `[-0,35, +0,35]`) + mémoire protégée (`protected_landmark = True`) chez jusqu'à `7` proches | Une lignée porte un prestige ou un stigmate commercial et affectif dans la mémoire vivante de la communauté |
| **Carnets, plans et documents physiques** | **Oui** *(possession matérielle)* | `InheritedDocument` transfère `owner_npc` à l'héritier ou passe sous la garde d'`InstitutionalRecord.stored_doc_ids` | Posséder un carnet sur une étagère **n'octroie pas** automatiquement la recette |
| **Compétences exécutables (`SkillLibrary`)** | **NON (`skills_auto_cloned_to_heir = False`)** | L'héritier ou membre institutionnel doit invoquer [`study_inherited_document()`](../../../core/generational_continuity.py#L837-L892), qui reconstruit la `ExecutableSkill` avec **`mastery_level = 0,24`** (`24 %`) et `times_practiced = 0` | **Perte réelle de connaissance** (`lost_individual_skills`) : si personne n'a appris la technique du vivant du maître ni ne l'a consignée dans une archive active, elle disparaît à sa mort |
| **Vocation, faction et traditions** | **NON** *(autonomie générationnelle)* | [`change_generational_vocation()`](../../../core/generational_continuity.py#L894-L918), [`change_political_faction()`](../../../core/generational_continuity.py#L1017-L1052), [`abandon_cultural_tradition()`](../../../core/generational_continuity.py#L983-L1015) et évolution de vie `evolve_npc_life_goals()` (`aprendiz → especialista → maestro → patrocinador_referente`) | Les enfants peuvent poursuivre, adapter ou rejeter le métier, le parti et les coutumes de leurs parents |

### 4.2. Institutions comme Mémoire Externe, Culture Vivante et Monuments Frappés d'Oubli

La **Figure 2** illustre le cycle historique de longue durée reliant les Couches 4, 5, 6 et 7 sur plusieurs générations au sein d'une même place :

![Évolution générationnelle des monuments, archives institutionnelles et oubli d'auteur à travers les siècles](../images/v2_02_monumento_olvido_y_legado.jpg)

*Figure 2. Représentation visuelle du passage de la mémoire communicative à la mémoire culturelle dans `GenerationalContinuityEngine` : un monument fraîchement érigé près d'ateliers guildiens (à gauche) accompagne d'abord la maturation d'une école-archive qui conserve carnets et plans (au centre), puis demeure debout des siècles plus tard couvert de mousse (à droite), lorsque son auteur initial est déjà oublié (`author_known = False`) tandis que la vie artisanale et technique se poursuit.*

Le diagramme d'états suivant formalise les transitions vérifiables de ces quatre vecteurs de continuité supra-individuelle :

```mermaid
stateDiagram-v2
    state "Institution (InstitutionalRecord)" as INST {
        [*] --> GuildeOuAtelier: founded_tick (guild / workshop)
        GuildeOuAtelier --> EcoleAcademie: >=3 membres, >=2 docs, >=10 ans (evolve_institutions_cycle)
        GuildeOuAtelier --> Dissoute: 0 membre vivant après >=15 ans
        EcoleAcademie --> Dissoute: dissolution organique ou crise
        Dissoute --> ArchivePerdue: docs sans successeur ni propriétaire -> lost_knowledge_records
    }

    state "Monument (MonumentRecord)" as MON {
        [*] --> AuteurConnu: erect_monument() · author_known=True (certitude 0,99)
        AuteurConnu --> AuteurOublie: âge >= 50 ans (multiscale_engine.py L1253) -> author_known=False
        AuteurOublie --> DialogueVivant: conversational_arbiter.py L1335 (peu se souviennent qui l'a érigé)
    }

    state "Pratique Culturelle (CulturalPractice)" as CULT {
        [*] --> PratiqueActive: fondatrice ou birth_emergent_cultural_practice()
        PratiqueActive --> PratiqueActive: reinterpret_practice() à chaque génération (cultural_shift)
        PratiqueActive --> Eteinte: abandon_cultural_tradition() sans pratiquants vivants
    }
```

Les quatre mécanismes vérifiés directement dans le code source sont les suivants :
1. **Évolution et extinction institutionnelles ([`evolve_institutions_cycle()`](../../../core/generational_continuity.py#L452-L504) et [`dissolve_institution()`](../../../core/generational_continuity.py#L341-L400)) :** une guilde ou un atelier mûr (`≥ 10` ans) cumulant `≥ 3` membres vivants et `≥ 2` documents en dépôt évolue organiquement vers `kind = "school"` (*École et Guilde*). Inversement, si une institution fondée durant la simulation perd tous ses membres vivants après `≥ 15` ans, elle se dissout et **les documents dépourvus d'institution successeure ou de propriétaire privé sont définitivement perdus** (`institutional_archive_loss`).
2. **Culture vivante en transformation ([`birth_emergent_cultural_practice()`](../../../core/generational_continuity.py#L1145-L1180) et [`reinterpret_practice()`](../../../core/generational_continuity.py#L419-L450)) :** les pratiques ne sont pas des étiquettes figées ; elles naissent d'inventions ou de crises surmontées, se réinterprètent causalement de génération en génération (`previous_meaning → new_meaning`) et peuvent s'éteindre si les jeunes les abandonnent (`is_extinct = True`).
3. **Monuments physiques et oubli d'auteur ([`erect_monument()`](../../../core/generational_continuity.py#L1054-L1092) et [`core/multiscale_engine.py#L1250-L1253`](../../../core/multiscale_engine.py#L1250-L1253)) :** un monument est consigné avec une certitude de `0,99` (`civic_inscription`), mais passé le seuil de **`50` ans** (`tpy_gen * 50`, deux générations), le moteur bascule `m_rec.author_known = False`. À partir de cet instant, le module de dialogue vivant ([`core/conversational_arbiter.py#L1335`](../../../core/conversational_arbiter.py#L1335)) injecte automatiquement la clause *« *(bien que peu se souviennent encore de qui l'a érigé)* »* lorsqu'un citoyen évoque le monument.
4. **Récits familiaux en conflit ([`record_conflicting_family_narrative()`](../../../core/generational_continuity.py#L1094-L1143)) :** toute lignée peut conserver une mémoire orale opposée aux archives officielles ou à une autre famille (`stance ∈ {"heroic_memory", "grievance", "disputed_credit", "counter_official"}`), enregistrée simultanément comme `FamilyNarrativeRecord`, comme perception divergente sur l'événement d'origine et comme événement `family_narrative` de certitude `0,45`.

---

## 5. Validation Empirique Multi-Échelles : De 90 Jours à 300 Ans sur Aethelgard

Afin d'évaluer si cette architecture passe à l'échelle sans dégradation ni rupture d'invariant, nous avons exécuté la batterie officielle [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) (`seed=2026`) couvrant quatre jalons clés (`CS-01` 90 jours, `CS-03` 25 ans, `CS-04` 125 ans et `CS-05` 300 ans avec une limite de fenêtre active `max_events = 1200` afin de déclencher un archivage réel). La **Figure 3** synthétise l'ensemble de la courbe empirique.

![Montée en Échelle Empirique Réelle de 90 Jours à 300 Ans — Graphe Causal, Archive et 7 Couches](images/v2_02_fig02_escalado_grafo_causal_y_archivo.svg)

*Figure 3. Données empiriques 100 % réelles issues de [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`). Panneau A : croissance des événements actifs vs. archivés (`1 200 + 1 900 = 3 100` dans `CS-05`) et des arêtes causales (`6 → 1 649`) avec `0` arête brisée. Panneau B : accumulation quantitative des 7 couches générationnelles et `0` contradiction biographique sur les 4 horizons.*

### 5.1. Tableau Comparatif Vérifié (90 Jours → 300 Ans)

| Métrique Vérifiée (`seed=2026`) | `CS-01` (`90 jours`) | `CS-03` (`25 ans`, 1 gén.) | `CS-04` (`125 ans`, 5 gén.) | `CS-05` (`300 ans`, 3 siècles) |
| :--- | :---: | :---: | :---: | :---: |
| **Année calendaire finale** | `1200` | `1225` | `1325` | `1500` |
| **Population vivante / Défunts cumulés (`✝`)** | `205` / `0` | `193` / `47` | `218` / `313` | `260` / `795` |
| **Événements totaux (Actifs + Archivés)** | `20` (`20 + 0`) | `173` (`173 + 0`) | `1 153` (`1 153 + 0`) | **`3 100` (`1 200 + 1 900`)** |
| **Arêtes causales (Ratio relié / Brisées)** | `6` (`40,0 %` / **`0`**) | `60` (`41,0 %` / **`0`**) | `582` (`45,8 %` / **`0`**) | **`1 649`** (`42,1 %` / **`0`**) |
| **Bandes épistémiques (Conf. / Témoin. / Rumeur)** | `18 / 0 / 2` | `164 / 8 / 1` | `1 100 / 48 / 5` | `1 134 / 62 / 4` *(en fenêtre active)* |
| **Legs traités en 7 couches** | `0` | `47` | `313` | **`795`** |
| **Compétences auto-clonées (`zero_auto_cloned_skills`)** | **`0` (`True`)** | **`0` (`True`)** | **`0` (`True`)** | **`0` (`True`)** |
| **Variations vocationnelles autonomes** | `0` | `4` | `97` | **`278`** |
| **Documents physiques hérités / conservés** | `0` | `6` | `37` | **`78`** |
| **Pratiques culturelles actives / Réinterprétations** | `2` / `0` | `4` / `3` | `7` / `23` | **`12` / `99`** |
| **Monuments érigés / À l'auteur oublié** | `1` / `0` (`0 %`) | `1` / `0` (`0 %`) | `6` / **`4` (`66,7 %`)** | **`12` / `10` (`83,3 %`)** |
| **Récits familiaux en conflit** | `1` | `1` | `5` | **`12`** |
| **Contradictions biographiques** | **`0`** | **`0`** | **`0`** | **`0`** |
| **Accès de l'Historien à un événement archivé** | N/A | N/A | N/A | **`True`** (`archived=True`) |

Trois résultats méritent une analyse particulière :
1. **Stabilité structurelle du graphe causal (`40,0 % – 45,8 %` reliés, `0` rupture) :** même lorsque `CS-05` archive `1 900` événements (soit `61,3 %` de l'histoire tricentenaire), le taux de traçabilité causale demeure constant et **aucune des `1 649` arêtes ne se brise**, validant la conception de l'archive indexée non destructive.
2. **Diversification générationnelle authentique :** `35,0 %` des relèves cumulées sur `300` ans (`278` variations vocationnelles pour `795` legs) correspondent à des changements volontaires de métier, empêchant la société de se figer en castes clonées de l'an `1200`.
3. **Courbe réaliste d'oubli des monuments :** dans `CS-04` (`125` ans), les quatre monuments les plus anciens (*Arc de la Presse Fluviale* de `1200` et les jalons de `1225`, `1250` et `1275`) perdent la mémoire de leur auteur (`author_known = False`), tandis que les deux plus récents (`1300` et `1325`) la conservent encore (`author_known = True`). À `300` ans (`CS-05`), `10` des `12` monuments (`83,3 %`) ont basculé dans le domaine de la mémoire anonyme.

---

## 6. Cas Forensiques Littéraux et Validation en Direct avec LLM Dual (`command-a` + `command-r7b`)

Au-delà des chiffres agrégés, la **Figure 4** et les extraits littéraux suivants démontrent comment les mécanismes de causalité, de propagande, de dynasties et de monuments se traduisent en **traces historiques et dialogues vivants réels** (aussi bien en mode déterministe que sur le Routeur Dual LLM en direct connecté à FreeLLMAPI).

![Cas Forensiques Réels — Dossier §18.2, Dynastie Thorne et Chronologie d'Oubli des Monuments](images/v2_02_fig03_dossier_y_dinastia.svg)

*Figure 4. Panneau A : reconstruction exacte du Dossier Causal PFC §18.2 dans `CS-01` (`[evt_001440_0001]` + `[evt_001440_0002]` → `[evt_001440_0003]` → `[evt_001442_0004]`), monument et extrait littéral en direct de `Bruno` (`command-a`). Panneau B : arbre réel de la `Famille Thorne` (`8` générations) et chronologie exacte des `6` monuments de `CS-04` mettant en évidence le seuil d'oubli de `50` ans.*

### 6.1. Dossier Causal PFC §18.2 et Dialogue Vivant sur les Monuments et Disputes (`CS-01`, Année `1200`)

Le dossier reconstruit pour `[evt_001440_0003]` documente la chaîne complète :
- **Causes directes (`depth = 1`) :** `[evt_001440_0001]` (*coupure climatique dans `bosque` : pénurie de `madera_roble`*) et `[evt_001440_0002]` (*tempête dans `granja` et `bosque` : pénurie de `trigo`, `harina` et `madera_roble`*, certitude `0,94`).
- **Fait objectif central (`certainty = 0,98`, `hecho_confirmado`) :** `[evt_001440_0003]` — *« Vote législatif "Subvention Communale de Farine et de Grain" (proposée par Bruno) : APPROUVÉE (6 Oui / 0 Non / 1 Abst.). Subvention Communale de Farine et de Grain activée pour 7 jours (-20,0 MP de trésorerie, +8 unités d'approvisionnement). »*
- **Bifurcation perceptive (`certainty = 0,42`, `rumor_o_indicio`) :** `[evt_001442_0004]` — propagande de la `Faction Marchande Spéculatrice` (*« Il se murmure que Bruno a retenu des sacs de farine pendant la tempête à granja pour faire monter le prix du pain »*, `trust_delta = -0,35`).
- **Comparaison en direct du dialogue historique (Jour 45–90, après l'érection de la *Pierre du Grenier d'Oakhaven* et l'enregistrement du récit de la *Lignée Miller*) :**
  - **Moteur Heuristique Déterministe (`TTR = 0,5484`) :** cite littéralement le monument (`say_quotes_monument = True`, `whisper_quotes_monument = True`) et la querelle (`say_quotes_dispute = True`) : *« Dans la mémoire orale de la Lignée Miller persiste encore la dispute face à official_archive : "Ce sont les fourniers de la boulangerie, et non les marchands de la place, qui ont soutenu Oakhaven sans spéculer." »*
  - **LLM Dual en direct (`command-a` primaire + `command-r7b` secondaire, `TTR moyen = 0,7730`, `+41,0 %` de richesse lexicale) :**
    - **Bruno (`command-a | primary`) :** *(Bruno s'adosse à sa chaise, regardant le voyageur avec une expression mêlant fierté et mélancolie)* *« La Pierre du Grenier d'Oakhaven n'est pas un simple monument, c'est un rappel de la résistance de notre métier. Aux temps de pénurie, quand les marchands accaparaient le grain pour spéculer, les fourniers de la boulangerie, parmi lesquels mes ancêtres... »*
    - **Hal (`command-r7b | fast`, intervenant secondaire dans le même lieu) :** *« La Pierre du Grenier d'Oakhaven est un repère qui rappelle Bruno, le père de Hal. La tempête de farine est une légende qui raconte comment les fourniers de la boulangerie, dont Hal, ont soutenu Oakhaven... »*
    - **Consolidation nocturne *Dreaming* (`llm_dreaming_synthesis`) :** *« La crise d'approvisionnement consécutive à la tempête a renforcé l'importance de l'héritage de la Lignée Miller dans la défense de la communauté face à la spéculation, consolidant la Pierre du Grenier... »*

### 6.2. Biographie d'un Ancêtre Défunt vs. Descendant à Variation Vocationnelle (`CS-03`, Année `1225`)

Après `25` ans (`47` décès traités), le contraste entre deux biographies vérifiées (`grounding = 1,00`) démontre la continuité sans clonage :
- **Ancêtre défunt (`Bruno`, `Famille Miller`) :** décède de vieillesse à `73` ans (`has_legacy = True`, `7` événements, protagoniste dans `6`, simple témoin dans `0`), laissant trois descendants vivants (`Gervasio`, `Hal`, `Lia`).
- **Descendant né dans la simulation (`Aarón`, `24` ans, `llm_verified`, `4` citations `[evt_...]`) :**
  > *« Aarón, né en l'an 1201 `[evt_035040_0003]`, fut descendant de Clotilde et Kaelen, membres de la Guilde des Couturiers... »*  
  Bien qu'il soit né dans la `Guilde des Couturiers`, son métier adulte vérifié est **`Évaluateur et Directeur des Douanes`** (stade `especialista`), confirmant la variation vocationnelle autonome. Et interrogé en direct en l'an `1225` (`command-a`), il intègre sa mémoire familiale aux nouveaux matériaux de sa génération : *« De ma famille j'ai hérité la trempe nécessaire pour coudre des toiles qui résistent à n'importe quelle tempête, et dans mon métier, nous accordons désormais davantage de valeur aux nouveaux alliages... »*

### 6.3. Dynastie de 8 Générations (`CS-04`, Année `1325`) et Mémoire Tricentenaire (`CS-05`, Année `1500`)

- **Dynastie phare dans `CS-04` — `Famille Thorne` :** `44` membres vivants, `17` défunts (`✝`), **`8` générations documentées** depuis les fondateurs `Ronald` et `Remedios` (Gén. 1), en passant par `Jarek`, `Nalia` et `Braulio` (Gén. 2), jusqu'aux descendants de `1325`, avec `179` événements vérifiables et une généalogie `llm_verified` reliant `14` citations `[evt_...]` exactes (telles que `Pau [evt_4134720_1061]` et `Hugo [evt_4134720_1065]` atteignant leur nouveau stade de vie en `1318`).
- **Dialogue vivant 300 ans plus tard (`CS-05`, Année `1500`, `Gael 276` via `command-a`) :**
  > *(Gael 276, les mains enfarinées, s'appuie...)* *« Les inventions sont comme le pain : chaque génération ajoute sa touche, mais l'essence reste la même. Les monuments, en revanche, sont comme le grès marin... »*  
  Trois siècles après le boulanger fondateur `Bruno`, un nouveau fournier perpétue la voix artisanale de son métier tout en évoquant des matériaux émergents et d'anciens monuments dont l'auteur originel appartient déjà à l'oubli historique (`10/12` monuments oubliés).

---

## 7. Limites Connues et Articulation avec les Articles Suivants

1. **Plafond des résumés d'archive (`archived_digests`) :** tandis que `self.archived_events` conserve 100 % des événements archivés intacts en mémoire et dans SQLite (autorisant `0` arête brisée même après `1 900` événements archivés), l'index rapide `self.archived_digests` maintient une fenêtre glissante des `2 000` résumés les plus récents (`core/world_history.py#L243-L244`) afin de contenir le volume JSON des réponses légères de l'API ; pour des simulations millénaires (`> 5 000` ans), il conviendra de paginer directement `archived_events` par requête SQLite indexée.
2. **Seuil fixe d'oubli d'auteur (`50` ans) :** le passage de `author_known = True` à `False` repose actuellement sur un seuil déterministe uniforme de deux générations (`50` ans) ; une extension naturelle consistera à moduler ce seuil selon la présence d'archives institutionnelles actives (imprimerie ou bibliothèque préservant l'attribution plus longtemps que la tradition purement orale).
3. **Passerelle vers V2-03, V2-05 et les Études Longitudinales :**
   - Dans **[V2-03](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md)**, nous montrons comment la Couche 6 (*documents hérités et perte de savoir*) s'articule directement avec la science autonome, les inventions composables, la redécouverte technique et le sandbox DSL.
   - Dans **[V2-05](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)**, nous disséquons la manière dont l'**Historien du Monde (§16)** consomme ce graphe causal en mode strictement lecture seule et applique son *Fact-Checking Gate* mathématique (`14/14` chroniques `llm_verified` approuvées avec `grounding = 1,00`).
   - Dans **[CS-03](estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md)** et **[CS-04](estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)**, nous analysons en détail les séries quinquennales et générationnelles complètes sur Aethelgard.

---

## 8. Références Bibliographiques, Code Source et Jeux de Données

### 8.1. Littérature Scientifique et Technique

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* UIST 2023 / arXiv:2304.03442. https://arxiv.org/abs/2304.03442
2. **Turchin, P., Currie, T. E., Whitehouse, H., François, P., Feeney, K., Mullins, D., Hoyer, D., et al. (2018).** *Quantitative Historical Analysis Uncovers a Single Dimension of Complexity That Structures Global Variation in Human Social Organization (Seshat Global History Databank).* PNAS, 115(2), E144–E151. https://doi.org/10.1073/pnas.1708800115
3. **Halbwachs, M. (1950 / 1992).** *On Collective Memory* (Éd. et trad. L. A. Coser). University of Chicago Press.
4. **Assmann, J. (2008).** *Communicative and Cultural Memory.* In A. Erll & A. Nünning (Eds.), *Cultural Memory Studies: An International and Interdisciplinary Handbook* (pp. 109–118). De Gruyter. https://doi.org/10.1515/9783110207262.2.109
5. **Nora, P. (1989).** *Between Memory and History: Les Lieux de Mémoire.* Representations, 26, 7–24. https://doi.org/10.2307/2928520
6. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2ᵉ éd.). Cambridge University Press. https://doi.org/10.1017/CBO9780511803161
7. **Vosoughi, S., Roy, D., & Aral, S. (2018).** *The Spread of True and False News Online.* Science, 359(6380), 1146–1151. https://doi.org/10.1126/science.aap9559
8. **Bikhchandani, S., Hirshleifer, D., & Welch, I. (1992).** *A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades.* Journal of Political Economy, 100(5), 992–1026. https://doi.org/10.1086/261849
9. **Boyd, R., & Richerson, P. J. (1985).** *Culture and the Evolutionary Process.* University of Chicago Press.
10. **Henrich, J. (2004).** *Demography and Cultural Evolution: How Adaptive Cultural Processes Can Produce Maladaptive Losses — The Tasmanian Case.* American Antiquity, 69(2), 197–214. https://doi.org/10.2307/4128416
11. **North, D. C. (1990).** *Institutions, Institutional Change and Economic Performance.* Cambridge University Press. https://doi.org/10.1017/CBO9780511808678
12. **Ostrom, E. (2005).** *Understanding Institutional Diversity.* Princeton University Press. https://doi.org/10.2307/j.ctt7s7wm
13. **Piketty, T. (2014).** *Capital in the Twenty-First Century.* Harvard University Press. *(Référence comparative sur les régimes d'héritage `primogeniture` vs. `equal_split` et la distribution patrimoniale intergénérationnelle.)*
14. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
15. **Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025).** *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956. https://arxiv.org/abs/2501.13956
16. **Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025).** *A-MEM: Agentic Memory for LLM Agents.* arXiv:2502.12110. https://arxiv.org/abs/2502.12110
17. **Sunstein, C. R. (2014).** *On Rumors: How Falsehoods Spread, Why We Believe Them, and What Can Be Done.* Princeton University Press.
18. **Grimm, V., Railsback, S. F., Vincenot, C. E., et al. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models.* JASSS, 23(2), 7. https://doi.org/10.18564/jasss.4259
19. **Mian et al. (2026).** *LLM-Based NPCs in Video Games: A Systematic Mapping Study.* arXiv:2611.05427. https://arxiv.org/abs/2611.05427

### 8.2. Traçabilité Directe vers le Code Source, les Tests et les Jeux de Données du Laboratoire

- **Moteur d'Histoire Causale et de Perceptions :** [`core/world_history.py`](../../../core/world_history.py) (`HistoricalEvent`, `WorldHistoryEngine`, `_enrich_context`, `_DEFAULT_EVENT_PROFILES`, `record_event`, `_archive_oldest_event`, `link_causal_chain`, `record_perception`, `propagate_social_perception`, `trace_causal_ancestry`, `trace_causal_descendants`, `query_events`).
- **Moteur de Continuité Générationnelle en 7 Couches :** [`core/generational_continuity.py`](../../../core/generational_continuity.py) (`InheritedDocument`, `InstitutionalRecord`, `CulturalPractice`, `MonumentRecord`, `FamilyNarrativeRecord`, `GenerationalContinuityEngine`, `process_npc_death_legacy`, `study_inherited_document`, `evolve_institutions_cycle`, `dissolve_institution`, `reinterpret_practice`, `birth_emergent_cultural_practice`, `erect_monument`, `record_conflicting_family_narrative`, `change_generational_vocation`, `transfer_or_sell_property`, `abandon_cultural_tradition`, `change_political_faction`).
- **Vieillissement des Monuments et Dialogue Historique Vivant :** [`core/multiscale_engine.py#L1239-L1269`](../../../core/multiscale_engine.py#L1239-L1269) (`author_known = False` à `≥ 50` ans en `L1253`), [`core/conversational_arbiter.py#L1325-L1350`](../../../core/conversational_arbiter.py#L1325-L1350) (injection de monuments et récits disputés dans `/say` et `/whisper`), [`core/kinship_engine.py`](../../../core/kinship_engine.py) et [`memory/bi_temporal.py`](../../../memory/bi_temporal.py).
- **Points de Terminaison API REST d'Histoire et de Continuité :** [`core/api_routes.py`](../../../core/api_routes.py) (`GET /api/v2/history`, `GET /api/v2/continuity`, `GET /api/v2/historian/event`, `GET /api/v2/chronicle`).
- **Batterie Expérimentale et Jeu de Données Empirique Vérifié :** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Suites de Tests Automatisés :** [`tests/test_bloque2_history_continuity.py`](../../../tests/test_bloque2_history_continuity.py), [`tests/test_bloque12_emergent_history.py`](../../../tests/test_bloque12_emergent_history.py), [`tests/test_bloque13_pfc_complete.py`](../../../tests/test_bloque13_pfc_complete.py), [`tests/test_bloque16_pfc_100_closure.py`](../../../tests/test_bloque16_pfc_100_closure.py), [`tests/test_bloque17_product_polish.py`](../../../tests/test_bloque17_product_polish.py).
- **Articles associés :** [Article V2-01 — Moteur Universel Multi-Époques et Topologie 100 % Déclarative](01_motor_multiepoca_y_topologia_declarativa.md) · [Article 05 (Série v1) — Société Émergente, Parenté et Secrets ToM](../../articles/fr/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md).

---

[⬅️ V2-01 : Moteur Universel Multi-Époques](01_motor_multiepoca_y_topologia_declarativa.md) · [🏠 Index Série V2](README.md) · [▶️ V2-03 : Science Autonome et Sandbox DSL](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [⏳ Études Longitudinales](estudios_longitudinales/README.md) · [📚 README Principal](../../../README.fr.md)
