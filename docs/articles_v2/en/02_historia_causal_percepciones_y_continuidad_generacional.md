# Article V2-02 — Causal History, Divergent Perceptions, and 7-Layer Generational Continuity

> ⬅️ [Back to main README](../../../README.en.md) · 📚 [Scientific Series v2 Index](README.md) · ◀️ [Article V2-01: Universal Multi-Era Engine](01_motor_multiepoca_y_topologia_declarativa.md) · ▶️ [Article V2-03: Autonomous Science and DSL Sandbox](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · ⏳ [Longitudinal Case Studies (90d → 300y)](estudios_longitudinales/README.md)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../02_historia_causal_percepciones_y_continuidad_generacional.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/02_historia_causal_percepciones_y_continuidad_generacional.md) · [🇩🇪 Deutsch](../de/02_historia_causal_percepciones_y_continuidad_generacional.md)
>
> **Series:** NPC Cognitive Lab v2.0 — Comprehensive Scientific Documentation (Article **V2-02** of 06)  
> **Audited modules:** [`core/world_history.py`](../../../core/world_history.py) · [`core/generational_continuity.py`](../../../core/generational_continuity.py) · [`core/kinship_engine.py`](../../../core/kinship_engine.py) · [`core/conversational_arbiter.py`](../../../core/conversational_arbiter.py) · [`core/multiscale_engine.py`](../../../core/multiscale_engine.py)  
> **Verification status:** `182/182` `pytest` tests passing · `all_invariants_ok = true` · Reproducible empirical dataset in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026` + live LLM evaluation `command-a` / `command-r7b`)

![Editorial cover of V2-02 — Causal history graph, rumor/propaganda bifurcation, and seven-layer generational continuity](../images/v2_02_portada_historia_causal_y_generaciones.jpg)

---

## Abstract

Simulating societies that endure across decades or centuries requires solving two scientific problems rarely addressed together in generative-agent architectures: (1) **how to structure emergent history as a verifiable causal graph that distinguishes objective facts from biased social perceptions** (rumors, propaganda, legends) without exhausting memory or severing links when old events are archived; and (2) **what survives, what transforms, and what is lost when an individual dies and a new generation emerges**.

This second article of **Series v2** dissects the two engines built across Blocks `2`, `12`, and `13–18` to solve both challenges: [`WorldHistoryEngine`](../../../core/world_history.py) and [`GenerationalContinuityEngine`](../../../core/generational_continuity.py). The former records every occurrence as a typed [`HistoricalEvent`](../../../core/world_history.py#L19-L48) node governed by **36 epistemic profiles** across three certainty bands (`hecho_confirmado ≥ 0.80`, `testimonio 0.50–0.79`, and `rumor_o_indicio < 0.50`), with automatic biome, surname, and eyewitness resolution (`actor` vs. `affected` vs. `witness`), bidirectional `causes ↔ consequences` links, strict separation of **Objective Fact vs. Social Perception** (`propagate_social_perception()` with real impact on regional reputation and bi-temporal memory), and a **non-destructive indexed archive** (`archived_events` + `archived_digests`). The latter applies **7-layer continuity** upon every NPC's death (familial, social, economic under era-specific regimes `primogeniture` / `equal_split` / `communal_trust`, institutional, cultural, scientific-technological, and historical) enforcing the invariant **INHERITING ≠ LEARNING** (`skills_auto_cloned_to_heir = False`): heirs inherit wealth, debts, reputation, and physical notebooks, yet can only rebuild practical skills through active study (`study_inherited_document()`, starting mastery `24%`), enabling real knowledge loss, autonomous vocational divergence, institutional evolution (`guild → school`), cultural reinterpretation, monuments with authorship forgetting after `50` years, and conflicting family narratives injected into live dialogue.

Across our official empirical battery spanning **90 days to 300 years** on Aethelgard (`seed=2026`), the graph scales from `20` events (`6` edges) to **`3,100` events (`1,200` active + `1,900` indexed archived) and `1,649` causal edges** while maintaining **`0` broken edges**, **`0` biographical contradictions**, and **`0` auto-cloned skills** across **`795` processed legacies**, **`278` vocational shifts**, **`78` physical documents**, **`99` cultural reinterpretations**, **`12` monuments (`10` with forgotten authorship, `83.3%`)**, and **`12` conflicting family narratives**. In paired live dialogue with our dual-LLM router (`command-a` + `command-r7b`), NPCs organically weave monuments, lineage disputes, and inherited technologies across three centuries (`1200 → 1500`), lifting lexical richness (*Type-Token Ratio*) from `0.5484` to **`0.7730` (`+41.0%`)** and yielding `llm_verified` biographies and genealogies (such as the **Thorne Family**: `44` living, `17` deceased, `8` generations, `179` events) at `grounding_score = 1.00`.

**Keywords:** *Emergent Causal History, Directed Acyclic Graphs (DAG), Social Epistemology, Propaganda and Rumors, 7-Layer Generational Continuity, Collective Memory, Monuments and Historical Forgetting, Economic Inheritance, Institutions as External Memory.*

---

## 1. Scientific Motivation: Beyond Flat Logs and Generational Cloning

When a multi-agent simulation spans only a few simulated days —as in *Smallville* [1] or Series v1 of Aethelgard— a chronological event log and individual episodic memory suffice for coherence. Yet once a simulation crosses generational boundaries (25, 125, or 300 years), four classic failures documented across social simulation, collective memory, and computational history emerge [2, 3, 4, 5]:

1. **Flat logs lacking causal structure:** storing plain text strings such as *"Day 15: a subsidy was approved"* makes it impossible to reconstruct *why* it passed (a storm on the farm cutting flour routes), *who* acted as protagonist versus mere bystander witness, and *what* delayed consequences followed (a merchant faction's propaganda campaign and regional trust erosion). As Pearl [6] formalizes, causality demands explicit directed edges and verifiable preconditions rather than mere temporal precedence.
2. **Collapse between World Truth and Social Belief:** if a rumor or propaganda campaign overwrites the historical record or has zero operational consequences, the simulation loses the most fertile tension in human history: the coexistence of **what actually happened** alongside the **distorted versions** circulating in a community and shaping its commercial and political decisions [7, 8].
3. **The "biological clone" fallacy in generational inheritance:** many long-horizon simulators simplify generational turnover by copying a parent's attributes, skills, and beliefs onto the child. In human cultural evolution studied by Boyd & Richerson [9] and Henrich [10], **material and social inheritance is not equivalent to procedural learning**: a child may inherit a bakehouse, a coin balance, and a recipe notebook, yet without active practice or study the craft degrades or goes extinct; and if the child switches trades, questions a custom, or sells the workshop, genuine historical variation emerges.
4. **Artificial immortality or destructive erasure of the past:** simulators either evict old events from RAM (shattering the historical causal tree) or freeze every monument and tradition as immutable and accurately attributed forever, contradicting the dynamics of communicative versus cultural memory analyzed by Halbwachs [3], Assmann [4], and Nora [5].

---

## 2. Integrated Architecture: `WorldHistoryEngine` + `GenerationalContinuityEngine`

**Figure 1** presents the complete architecture of both engines and their exact interaction contracts. Note the direction of the truth flow: **the world produces structured facts in `WorldHistoryEngine` and tangible state transitions in `GenerationalContinuityEngine` BEFORE any historian or LLM narrates them**.

![Architecture of Causal History, Divergent Perceptions, and 7-Layer Generational Continuity](images/v2_02_fig01_arquitectura_historia_y_7_capas.svg)

*Figure 1. Technical schematic of [`WorldHistoryEngine`](../../../core/world_history.py) (top: typed recording across 36 epistemic profiles, separation of Objective Fact vs. Social Perception, bidirectional causal graph, and non-destructive indexed archive) coupled with [`GenerationalContinuityEngine`](../../../core/generational_continuity.py) (bottom: INHERITING ≠ LEARNING invariant and the 7 layers of generational continuity).*

---

## 3. The Causal Event Graph and Epistemology of Evidence (`core/world_history.py`)

### 3.1. Anatomy of `HistoricalEvent` and the 36 Epistemic Profiles

Every significant occurrence produced by any subsystem (economy, weather, assembly, kinship, science, institutions, culture, diplomacy) materializes as a [`HistoricalEvent`](../../../core/world_history.py#L19-L48) bearing a monotonic identifier `evt_<tick:06d>_<seq:04d>`. Prior to insertion, [`_enrich_context()`](../../../core/world_history.py#L70-L105) automatically enriches the record from the live `WorldServer` state:
- **Biome resolution:** if the caller supplied `region="global"`, the engine resolves the concrete biome via `ws.locations[location_id].region`.
- **Genealogical family resolution:** automatically links each living or dynamic participant's `family_name` (`ws.kinship.dynamic_npcs`).
- **Strict actor vs. eyewitness separation (PFC §16.3):** captures up to `4` occupants present in the room who did **not** participate in the action, recording them under `evidence["witnesses"]` and `participant_roles[occ] = "witness"` so the World Historian can mention who witnessed an event **without ever attributing causal responsibility to them**.

Unlike a binary log where every entry carries identical reliability, [`_DEFAULT_EVENT_PROFILES`](../../../core/world_history.py#L110-L147) assigns **`36` event types** an epistemic triple `(sources, certainty, duration_ticks)` classifying all history into **three certainty bands** (`hecho_confirmado`, `testimonio`, `rumor_o_indicio`):

| Epistemic Band | `certainty` Range | Example `event_type` Entries in `_DEFAULT_EVENT_PROFILES` | Heterogeneous Primary Sources | Typical Duration |
| :--- | :---: | :--- | :--- | :---: |
| **`hecho_confirmado`** *(confirmed fact)* | **`0.80–1.00`** | `founding` (`0.99`), `monument` (`0.99`), `political_law` (`0.98`), `death_legacy` (`0.98`), `birth` (`0.98`), `invention` (`0.97`), `rule_extension` (`0.98`), `economic_crisis` (`0.94`), `conflict` (`0.85`) | `assembly_record`, `institutional_archive`, `civil_registry`, `market_ledger`, `scientific_trial`, `civic_inscription`, `sandbox_audit` | `1–96` ticks |
| **`testimonio`** *(testimony)* | **`0.50–0.79`** | `society_divergence` (`0.74`), `knowledge_loss` (`0.72`), `cultural_shift` (`0.70`), `crime` (`0.68`), `scandal` (`0.64`) | `witness_testimony`, `oral_tradition`, `community_report`, `trade_caravan_report` | `1–96` ticks |
| **`rumor_o_indicio`** *(rumor / trace)* | **`< 0.50`** | `family_narrative` (`0.45`), `rumor_indication` (`0.42` propaganda/rumor; `0.38` legend) | `oral_tradition`, `family_memory`, `unverified_rumor` | `1–12` ticks |

### 3.2. Bidirectional Causal Graph and Non-Destructive Indexed Archive

When recording an event with `causes=[...]`, [`record_event()`](../../../core/world_history.py#L211-L215) automatically updates the reverse `consequences` list of every causal predecessor —**even if that predecessor has already moved into the cold historical archive**— via `self.get_event(cid)`.

Whenever `len(self.event_order)` exceeds `self.max_events`, the engine never destroys historical records: [`_archive_oldest_event()`](../../../core/world_history.py#L223-L244) pops the oldest event from the active window `self.events`, preserves it intact inside `self.archived_events[oldest_id]`, and appends an indexed summary to `self.archived_digests`. Both [`trace_causal_ancestry()`](../../../core/world_history.py#L399-L428) and [`trace_causal_descendants()`](../../../core/world_history.py#L430-L459) execute transparent bidirectional BFS traversal (up to depth `8`) across `events ∪ archived_events`:

```mermaid
flowchart TD
    IN["New occurrence (weather / economy / law / legacy / invention)"] --> ENR["_enrich_context() + _DEFAULT_EVENT_PROFILES"]
    ENR --> REC["record_event(): creates evt_TTTTTT_NNNN in self.events"]
    REC --> LINK["Bidirectional link causes <-> consequences (via get_event())"]
    LINK --> CHK{"len(event_order) > max_events?"}
    CHK -->|"No"| ACT["Remains in active window self.events"]
    CHK -->|"Yes"| ARCH["_archive_oldest_event()"]
    ARCH --> STORE["Moves intact node to archived_events + digest to archived_digests"]
    STORE --> QUERY["trace_causal_ancestry() / descendants() / query_events(include_archived=True)"]
    ACT --> QUERY
    QUERY --> ZERO["Invariant verified at 300 years: 1,900 archived · 0 broken edges"]
```

### 3.3. Strict Separation: Objective Fact vs. Social Perception with Real Impact

A core contribution of Blocks 2 and 13 is [`propagate_social_perception()`](../../../core/world_history.py#L305-L394). When a faction, family, or witness interprets a fact with bias (`distortion_type ∈ {"accurate", "interpretation", "rumor", "propaganda", "legend"}`), the engine executes **four coupled actions without ever corrupting objective truth**:

```mermaid
sequenceDiagram
    participant Faction as "Observer (Faction / Family)"
    participant Hist as "WorldHistoryEngine"
    participant Cont as "GenerationalContinuity"
    participant Cortex as "BiTemporalMemoryStore (Agents)"
    participant Historian as "WorldHistorian (Read-Only)"

    Faction->>Hist: propagate_social_perception(event_id, belief, "propaganda", target="Bruno", trust_delta=-0.35)
    Hist->>Hist: record_perception() -> ev.perceptions[observer] (OBJECTIVE action_summary INTACT)
    Hist->>Cont: update_regional_reputation(region="granja", entity="Bruno", delta=-0.35)
    Cont-->>Cont: commercial_bias updated in [-0.35, +0.35]
    Hist->>Cortex: assert_fact(Bruno, "alerta_estafa", belief, source="social_transmission", confidence=0.45)
    Hist->>Hist: record_event("rumor_indication", causes=[event_id], certainty=0.42)
    Historian->>Hist: reconstruct_event_dossier(event_id)
    Hist-->>Historian: truth_vs_perceptions { objective_fact, divergent_versions, has_social_distortion=True }
```

Thus, propaganda **has real teeth** inside the simulation (penalizing `Bruno`'s regional reputation in `granja` by `trust_delta = -0.35`, injecting an `alerta_estafa` fact at confidence `0.45` into the bi-temporal memory of up to `4` hydrated agents affecting prices and contracts, and spawning a child causal node `rumor_indication` at certainty `0.42`), while the objective fact (`evt_001440_0003`: *passage by 6 votes to 0 of the emergency subsidy*) remains immutable for forensic audit.

---

## 4. 7-Layer Generational Continuity: What Is Inherited, What Is Learned, and What Is Lost

Upon an inhabitant's death, [`GenerationalContinuityEngine.process_npc_death_legacy()`](../../../core/generational_continuity.py#L506-L835) assembles an auditable record spanning **seven differentiated layers**, articulating cross-generational transmission without ever resorting to artificial cloning of the deceased agent.

### 4.1. Core Invariant (§12.3): INHERITING ≠ LEARNING

| Character Dimension | Automatically Inherited on Death? | Exact Mechanism in `core/generational_continuity.py` | Historical Consequence |
| :--- | :---: | :--- | :--- |
| **Monetary wealth** | **Yes** *(per era regime)* | `primogeniture` (`100%` to primary heir) · `equal_split` (equal division among all living heirs) · `communal_trust` (`50%` to Communal Treasury + `50%` divided) | Enables comparing medieval wealth concentration vs. classical egalitarianism vs. orbital common trust |
| **Loans, contracts, and property** | **Yes** | Title transfer in `agency_toolbox.loans` (`debtor`/`creditor -> primary_heir`), workshops, and plots (`LocationSpace.owner_npc`, `BuildablePlot.builder_id`); default if no heirs exist | Debts and real estate persist across generations; a descendant may voluntarily sell them (`transfer_or_sell_property()`) |
| **Family reputation and social network** | **Yes** | `inherited_reputations[family_name]` + `regional_reputations[region]` (`get_effective_reputation()`, bias `[-0.35, +0.35]`) + protected landmark memory (`protected_landmark = True`) in up to `7` close kin/contacts | A lineage carries commercial prestige or stigma and affective traces in living community memory |
| **Notebooks, blueprints, and physical documents** | **Yes** *(material possession)* | `InheritedDocument` transfers `owner_npc` to the heir or enters custody under `InstitutionalRecord.stored_doc_ids` | Owning a notebook on a shelf does **not** automatically confer the skill |
| **Executable skills (`SkillLibrary`)** | **NO (`skills_auto_cloned_to_heir = False`)** | The heir or institutional member must invoke [`study_inherited_document()`](../../../core/generational_continuity.py#L837-L892), reconstructing the `ExecutableSkill` at **`mastery_level = 0.24`** (`24%`) and `times_practiced = 0` | **Genuine knowledge loss** (`lost_individual_skills`): if nobody learned the technique in life and it was never archived, it vanishes when the master dies |
| **Vocation, faction, and traditions** | **NO** *(generational autonomy)* | [`change_generational_vocation()`](../../../core/generational_continuity.py#L894-L918), [`change_political_faction()`](../../../core/generational_continuity.py#L1017-L1052), [`abandon_cultural_tradition()`](../../../core/generational_continuity.py#L983-L1015), and life-stage progression `evolve_npc_life_goals()` (`aprendiz → especialista → maestro → patrocinador_referente`) | Children may continue, adapt, or reject their parents' trade, faction, and customs |

### 4.2. Institutions as External Memory, Living Culture, and Monuments with Forgetting

**Figure 2** illustrates the long-duration historical cycle linking Layers 4, 5, 6, and 7 across multiple generations on the same public square:

![Generational evolution of monuments, institutional archive, and authorship forgetting across centuries](../images/v2_02_monumento_olvido_y_legado.jpg)

*Figure 2. Visual representation of the transition from communicative memory to cultural memory in `GenerationalContinuityEngine`: a newly erected monument beside guild workshops (left) first accompanies the maturation of a school-archive safeguarding notebooks and blueprints (center), and remains standing centuries later covered in moss (right), when its original creator has faded into anonymity (`author_known = False`) while craft and technical life continue.*

The state diagram below formalizes the verifiable lifecycle transitions of these supra-individual continuity vehicles:

```mermaid
stateDiagram-v2
    state "Institution (InstitutionalRecord)" as INST {
        [*] --> GuildOrWorkshop: founded_tick (guild / workshop)
        GuildOrWorkshop --> SchoolAcademy: >=3 members, >=2 docs, >=10 years (evolve_institutions_cycle)
        GuildOrWorkshop --> Dissolved: 0 living members after >=15 years
        SchoolAcademy --> Dissolved: organic dissolution or crisis
        Dissolved --> LostArchive: docs without successor or owner -> lost_knowledge_records
    }

    state "Monument (MonumentRecord)" as MON {
        [*] --> AuthorRemembered: erect_monument() · author_known=True (certainty 0.99)
        AuthorRemembered --> AuthorForgotten: age >= 50 years (multiscale_engine.py L1253) -> author_known=False
        AuthorForgotten --> LiveDialogue: conversational_arbiter.py L1335 ("few still remember who raised it")
    }

    state "Cultural Practice (CulturalPractice)" as CULT {
        [*] --> ActivePractice: foundational or birth_emergent_cultural_practice()
        ActivePractice --> ActivePractice: reinterpret_practice() every generation (cultural_shift)
        ActivePractice --> Extinct: abandon_cultural_tradition() with no living practitioners
    }
```

The four mechanisms verified directly in source code are:
1. **Institutional evolution and extinction ([`evolve_institutions_cycle()`](../../../core/generational_continuity.py#L452-L504) and [`dissolve_institution()`](../../../core/generational_continuity.py#L341-L400)):** a mature guild or workshop (`≥ 10` years old) accumulating `≥ 3` living members and `≥ 2` archived documents organically ascends to `kind = "school"` (*School and Guild*). Conversely, if a simulation-founded institution loses all living members after `≥ 15` years, it dissolves and **any documents lacking a successor institution or private owner are permanently lost** (`institutional_archive_loss`).
2. **Living culture in flux ([`birth_emergent_cultural_practice()`](../../../core/generational_continuity.py#L1145-L1180) and [`reinterpret_practice()`](../../../core/generational_continuity.py#L419-L450)):** practices are not static tags; they emerge from inventions or overcome crises, undergo causal reinterpretation across generations (`previous_meaning → new_meaning`), and can go extinct when younger cohorts abandon them (`is_extinct = True`).
3. **Physical monuments and authorship forgetting ([`erect_monument()`](../../../core/generational_continuity.py#L1054-L1092) and [`core/multiscale_engine.py#L1250-L1253`](../../../core/multiscale_engine.py#L1250-L1253)):** each monument is recorded at certainty `0.99` (`civic_inscription`), but upon crossing the **`50`-year** threshold (`tpy_gen * 50`, two generations), the engine flips `m_rec.author_known = False`. From that moment onward, the live dialogue module ([`core/conversational_arbiter.py#L1335`](../../../core/conversational_arbiter.py#L1335)) automatically injects the clause *"*(though few still remember who raised it)*"* whenever a citizen refers to the landmark.
4. **Conflicting family narratives ([`record_conflicting_family_narrative()`](../../../core/generational_continuity.py#L1094-L1143)):** any lineage can maintain an oral tradition contradicting the official archive or a rival family (`stance ∈ {"heroic_memory", "grievance", "disputed_credit", "counter_official"}`), simultaneously registered as a `FamilyNarrativeRecord`, a divergent perception on the source event, and a `family_narrative` event at certainty `0.45`.

---

## 5. Multiscale Empirical Validation: From 90 Days to 300 Years in Aethelgard

To test whether this architecture scales without degradation or invariant violations, we ran the official battery [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) (`seed=2026`) covering four core milestones (`CS-01` 90 days, `CS-03` 25 years, `CS-04` 125 years, and `CS-05` 300 years with an active-window cap of `max_events = 1200` to force real archival turnover). **Figure 3** synthesizes the complete empirical scaling curve.

![Real Empirical Scaling from 90 Days to 300 Years — Causal Graph, Archive, and 7 Layers](images/v2_02_fig02_escalado_grafo_causal_y_archivo.svg)

*Figure 3. 100% real empirical data from [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`seed=2026`). Panel A: scaling of active vs. archived events (`1,200 + 1,900 = 3,100` in `CS-05`) and causal edges (`6 → 1,649`) with `0` broken edges. Panel B: quantitative accumulation across the 7 generational layers with `0` biographical contradictions across all 4 horizons.*

### 5.1. Verified Comparative Table (90 Days → 300 Years)

| Verified Metric (`seed=2026`) | `CS-01` (`90 days`) | `CS-03` (`25 years`, 1 gen.) | `CS-04` (`125 years`, 5 gen.) | `CS-05` (`300 years`, 3 centuries) |
| :--- | :---: | :---: | :---: | :---: |
| **Final calendar year** | `1200` | `1225` | `1325` | `1500` |
| **Living population / Cumulative deceased (`✝`)** | `205` / `0` | `193` / `47` | `218` / `313` | `260` / `795` |
| **Total events (Active + Archived)** | `20` (`20 + 0`) | `173` (`173 + 0`) | `1,153` (`1,153 + 0`) | **`3,100` (`1,200 + 1,900`)** |
| **Causal edges (Linked ratio / Broken)** | `6` (`40.0%` / **`0`**) | `60` (`41.0%` / **`0`**) | `582` (`45.8%` / **`0`**) | **`1,649`** (`42.1%` / **`0`**) |
| **Epistemic bands (Conf. / Testim. / Rumor)** | `18 / 0 / 2` | `164 / 8 / 1` | `1,100 / 48 / 5` | `1,134 / 62 / 4` *(in active window)* |
| **Processed 7-layer legacies** | `0` | `47` | `313` | **`795`** |
| **Auto-cloned skills (`zero_auto_cloned_skills`)** | **`0` (`True`)** | **`0` (`True`)** | **`0` (`True`)** | **`0` (`True`)** |
| **Autonomous vocational shifts** | `0` | `4` | `97` | **`278`** |
| **Inherited / archived physical documents** | `0` | `6` | `37` | **`78`** |
| **Active cultural practices / Reinterpretations** | `2` / `0` | `4` / `3` | `7` / `23` | **`12` / `99`** |
| **Erected monuments / Forgotten authorship** | `1` / `0` (`0%`) | `1` / `0` (`0%`) | `6` / **`4` (`66.7%`)** | **`12` / `10` (`83.3%`)** |
| **Conflicting family narratives** | `1` | `1` | `5` | **`12`** |
| **Biographical contradictions** | **`0`** | **`0`** | **`0`** | **`0`** |
| **Historian access to archived event** | N/A | N/A | N/A | **`True`** (`archived=True`) |

Three findings merit special attention:
1. **Structural stability of the causal graph (`40.0%–45.8%` linked, `0` breaks):** even when `CS-05` archives `1,900` events (`61.3%` of three-century history), causal traceability remains steady and **none of the `1,649` edges break**, validating the non-destructive indexed archive design.
2. **Genuine generational diversification:** `35.0%` of cumulative turnovers over `300` years (`278` vocational shifts across `795` legacies) represent voluntary occupational changes, preventing society from freezing into cloned castes from the year `1200`.
3. **Realistic monument forgetting curve:** in `CS-04` (`125` years), the four oldest monuments (*River Press Arch* from `1200` and the landmarks from `1225`, `1250`, and `1275`) lose creator attribution (`author_known = False`), whereas the two recent ones (`1300` and `1325`) retain it (`author_known = True`). At `300` years (`CS-05`), `10` of `12` monuments (`83.3%`) have crossed into anonymous cultural memory.

---

## 6. Verbatim Forensic Cases and Live Dual-LLM Validation (`command-a` + `command-r7b`)

Beyond aggregate metrics, **Figure 4** and the verbatim excerpts below demonstrate how causality, propaganda, dynasties, and monuments manifest as **real historical traces and live dialogues** (both in deterministic mode and through the live Dual-LLM Router connected to FreeLLMAPI).

![Real Forensic Cases — §18.2 Dossier, Thorne Dynasty, and Monument Forgetting Timeline](images/v2_02_fig03_dossier_y_dinastia.svg)

*Figure 4. Panel A: exact reconstruction of the PFC §18.2 Causal Dossier in `CS-01` (`[evt_001440_0001]` + `[evt_001440_0002]` → `[evt_001440_0003]` → `[evt_001442_0004]`), monument, and verbatim live sample from `Bruno` (`command-a`). Panel B: real family tree of the `Thorne Family` (`8` generations) and exact timeline of the `6` monuments in `CS-04` illustrating the `50`-year forgetting threshold.*

### 6.1. PFC §18.2 Causal Dossier and Live Dialogue on Monuments and Disputes (`CS-01`, Year `1200`)

The reconstructed dossier for `[evt_001440_0003]` documents the entire causal chain:
- **Direct causes (`depth = 1`):** `[evt_001440_0001]` (*climatic cut in `bosque`: shortage of `madera_roble`*) and `[evt_001440_0002]` (*storm in `granja` and `bosque`: shortage of `trigo`, `harina`, and `madera_roble`*, certainty `0.94`).
- **Core objective fact (`certainty = 0.98`, `hecho_confirmado`):** `[evt_001440_0003]` — *"Legislative vote 'Communal Flour and Grain Subsidy' (proposed by Bruno): APPROVED (6 Yes / 0 No / 1 Abst.). Communal Flour and Grain Subsidy activated for 7 days (-20.0 MP from treasury, +8 units of supply)."*
- **Perceptual bifurcation (`certainty = 0.42`, `rumor_o_indicio`):** `[evt_001442_0004]` — propaganda from the `Speculative Merchant Faction` (*"Rumors circulate that Bruno hoarded sacks of flour during the storm in `granja` to drive up bread prices"*, `trust_delta = -0.35`).
- **Live historical dialogue comparison (Day 45–90, after erecting the *Oakhaven Granary Stone* [*Piedra del Granero de Oakhaven*] and recording the *Miller Lineage* narrative):**
  - **Deterministic Heuristic Engine (`TTR = 0.5484`):** literally cites the monument (`say_quotes_monument = True`, `whisper_quotes_monument = True`) and the dispute (`say_quotes_dispute = True`): *"In the oral memory of the Miller Lineage, the dispute against `official_archive` still endures: 'It was the bakers of the bakehouse, and not the merchants of the square, who sustained Oakhaven without profiteering.'"*
  - **Live Dual LLM (`command-a` primary + `command-r7b` fast, mean `TTR = 0.7730`, `+41.0%` lexical richness):**
    - **Bruno (`command-a | primary`):** *(Bruno leans back in his chair, looking at the traveler with an expression blending pride and melancholy)* *"The Oakhaven Granary Stone is not merely a monument; it is a reminder of our craft's resilience. In times of scarcity, when merchants hoarded grain to speculate, the bakers of the bakehouse—among them my ancestors..."*
    - **Hal (`command-r7b | fast`, secondary commentator in the same room):** *"The Oakhaven Granary Stone is a landmark commemorating Bruno, Hal's father. The flour storm is a legend recounting how the bakers of the bakehouse, Hal among them, sustained Oakhaven..."*
    - **Nocturnal *Dreaming* consolidation (`llm_dreaming_synthesis`):** *"The supply crisis following the storm reinforced the importance of the Miller Lineage's legacy in defending the community against profiteering, consolidating the Granary Stone..."*

### 6.2. Deceased Ancestor Biography vs. Descendant with Vocational Shift (`CS-03`, Year `1225`)

After `25` years (`47` processed deaths), contrasting two verified biographies (`grounding = 1.00`) demonstrates continuity without cloning:
- **Deceased ancestor (`Bruno`, `Miller Family`):** dies of old age at `73` (`has_legacy = True`, `7` events, protagonist in `6`, mere witness in `0`), leaving three living descendants (`Gervasio`, `Hal`, `Lia`).
- **Simulation-born descendant (`Aarón`, age `24`, `llm_verified`, `4` `[evt_...]` citations):**
  > *"Aarón, born in the year 1201 `[evt_035040_0003]`, was a descendant of Clotilde and Kaelen, members of the Tailors' Guild (`Gremio Costurero`)..."*  
  Despite being born into the `Tailors' Guild`, his verified adult trade is **`Appraiser and Customs Manager`** (`especialista` life stage), confirming autonomous vocational divergence. When interviewed live in year `1225` (`command-a`), he blends family memory with his generation's emerging materials: *"From my family I inherited the fortitude to stitch canvas able to withstand any gale, and in my trade we now place greater value on the new alloys..."*

### 6.3. 8-Generation Dynasty (`CS-04`, Year `1325`) and Three-Century Memory (`CS-05`, Year `1500`)

- **Flagship dynasty in `CS-04` — `Thorne Family`:** `44` living members, `17` deceased (`✝`), **`8` documented generations** from founders `Ronald` and `Remedios` (Gen 1) through `Jarek`, `Nalia`, and `Braulio` (Gen 2) down to the descendants of `1325`, backed by `179` verifiable events and an `llm_verified` genealogy linking `14` exact `[evt_...]` citations (such as `Pau [evt_4134720_1061]` and `Hugo [evt_4134720_1065]` reaching their new life stage in `1318`).
- **Live dialogue 300 years later (`CS-05`, Year `1500`, `Gael 276` via `command-a`):**
  > *(Gael 276, hands dusted with flour, leans forward...)* *"Inventions are like bread: each generation adds its own touch, yet the essence remains the same. Monuments, on the other hand, are like marine stoneware..."*  
  Three centuries after the foundational baker `Bruno`, a descendant baker keeps the artisanal voice of his trade alive while alluding to emergent materials and ancient monuments whose original creators have already passed into historical anonymity (`10/12` forgotten monuments).

---

## 7. Known Limitations and Connection to Subsequent Articles

1. **Archive digest cap (`archived_digests`):** while `self.archived_events` retains 100% of archived events intact in memory and SQLite (ensuring `0` broken edges even across `1,900` archived events), the fast index `self.archived_digests` keeps a sliding window of the `2,000` most recent digests (`core/world_history.py#L243-L244`) to bound lightweight API JSON payload sizes; for millennial simulations (`> 5,000` years), direct indexed SQLite pagination over `archived_events` will be preferable.
2. **Fixed authorship-forgetting threshold (`50` years):** transitioning from `author_known = True` to `False` currently applies a uniform deterministic threshold of two generations (`50` years); a natural extension is modulating that threshold based on active institutional archives (e.g., printing presses or libraries preserving attribution longer than purely oral traditions).
3. **Bridge to V2-03, V2-05, and the Longitudinal Case Studies:**
   - In **[V2-03](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md)** we show how Layer 6 (*inherited documents and knowledge loss*) couples directly with autonomous science, composable inventions, technical rediscovery, and the DSL sandbox.
   - In **[V2-05](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md)** we dissect how the **World Historian (§16)** consumes this causal graph strictly read-only and enforces its mathematical *Fact-Checking Gate* (`14/14` live `llm_verified` chronicles accepted at `grounding = 1.00`).
   - In **[CS-03](estudios_longitudinales/03_horizonte_25_anos_primera_generacion_y_herencia.md)** and **[CS-04](estudios_longitudinales/04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md)** we examine the complete five-year and generational time series on Aethelgard.

---

## 8. Bibliographic References, Source Code, and Datasets

### 8.1. Scientific and Technical Literature

1. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior.* UIST 2023 / arXiv:2304.03442. https://arxiv.org/abs/2304.03442
2. **Turchin, P., Currie, T. E., Whitehouse, H., François, P., Feeney, K., Mullins, D., Hoyer, D., et al. (2018).** *Quantitative Historical Analysis Uncovers a Single Dimension of Complexity That Structures Global Variation in Human Social Organization (Seshat Global History Databank).* PNAS, 115(2), E144–E151. https://doi.org/10.1073/pnas.1708800115
3. **Halbwachs, M. (1950 / 1992).** *On Collective Memory* (Ed. & trans. L. A. Coser). University of Chicago Press.
4. **Assmann, J. (2008).** *Communicative and Cultural Memory.* In A. Erll & A. Nünning (Eds.), *Cultural Memory Studies: An International and Interdisciplinary Handbook* (pp. 109–118). De Gruyter. https://doi.org/10.1515/9783110207262.2.109
5. **Nora, P. (1989).** *Between Memory and History: Les Lieux de Mémoire.* Representations, 26, 7–24. https://doi.org/10.2307/2928520
6. **Pearl, J. (2009).** *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press. https://doi.org/10.1017/CBO9780511803161
7. **Vosoughi, S., Roy, D., & Aral, S. (2018).** *The Spread of True and False News Online.* Science, 359(6380), 1146–1151. https://doi.org/10.1126/science.aap9559
8. **Bikhchandani, S., Hirshleifer, D., & Welch, I. (1992).** *A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades.* Journal of Political Economy, 100(5), 992–1026. https://doi.org/10.1086/261849
9. **Boyd, R., & Richerson, P. J. (1985).** *Culture and the Evolutionary Process.* University of Chicago Press.
10. **Henrich, J. (2004).** *Demography and Cultural Evolution: How Adaptive Cultural Processes Can Produce Maladaptive Losses — The Tasmanian Case.* American Antiquity, 69(2), 197–214. https://doi.org/10.2307/4128416
11. **North, D. C. (1990).** *Institutions, Institutional Change and Economic Performance.* Cambridge University Press. https://doi.org/10.1017/CBO9780511808678
12. **Ostrom, E. (2005).** *Understanding Institutional Diversity.* Princeton University Press. https://doi.org/10.2307/j.ctt7s7wm
13. **Piketty, T. (2014).** *Capital in the Twenty-First Century.* Harvard University Press. *(Comparative reference on `primogeniture` vs. `equal_split` inheritance regimes and intergenerational wealth distribution.)*
14. **Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023).** *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291. https://arxiv.org/abs/2305.16291
15. **Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025).** *Zep: A Temporal Knowledge Graph Architecture for Agent Memory.* arXiv:2501.13956. https://arxiv.org/abs/2501.13956
16. **Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025).** *A-MEM: Agentic Memory for LLM Agents.* arXiv:2502.12110. https://arxiv.org/abs/2502.12110
17. **Sunstein, C. R. (2014).** *On Rumors: How Falsehoods Spread, Why We Believe Them, and What Can Be Done.* Princeton University Press.
18. **Grimm, V., Railsback, S. F., Vincenot, C. E., et al. (2020).** *The ODD Protocol for Describing Agent-Based and Other Simulation Models.* JASSS, 23(2), 7. https://doi.org/10.18564/jasss.4259
19. **Mian et al. (2026).** *LLM-Based NPCs in Video Games: A Systematic Mapping Study.* arXiv:2611.05427. https://arxiv.org/abs/2611.05427

### 8.2. Direct Traceability to Source Code, Tests, and Laboratory Datasets

- **Causal History and Perceptions Engine:** [`core/world_history.py`](../../../core/world_history.py) (`HistoricalEvent`, `WorldHistoryEngine`, `_enrich_context`, `_DEFAULT_EVENT_PROFILES`, `record_event`, `_archive_oldest_event`, `link_causal_chain`, `record_perception`, `propagate_social_perception`, `trace_causal_ancestry`, `trace_causal_descendants`, `query_events`).
- **7-Layer Generational Continuity Engine:** [`core/generational_continuity.py`](../../../core/generational_continuity.py) (`InheritedDocument`, `InstitutionalRecord`, `CulturalPractice`, `MonumentRecord`, `FamilyNarrativeRecord`, `GenerationalContinuityEngine`, `process_npc_death_legacy`, `study_inherited_document`, `evolve_institutions_cycle`, `dissolve_institution`, `reinterpret_practice`, `birth_emergent_cultural_practice`, `erect_monument`, `record_conflicting_family_narrative`, `change_generational_vocation`, `transfer_or_sell_property`, `abandon_cultural_tradition`, `change_political_faction`).
- **Monument Aging and Live Historical Dialogue:** [`core/multiscale_engine.py#L1239-L1269`](../../../core/multiscale_engine.py#L1239-L1269) (`author_known = False` at `≥ 50` years on `L1253`), [`core/conversational_arbiter.py#L1325-L1350`](../../../core/conversational_arbiter.py#L1325-L1350) (injection of monuments and disputed narratives into `/say` and `/whisper`), [`core/kinship_engine.py`](../../../core/kinship_engine.py), and [`memory/bi_temporal.py`](../../../memory/bi_temporal.py).
- **History and Continuity REST API Endpoints:** [`core/api_routes.py`](../../../core/api_routes.py) (`GET /api/v2/history`, `GET /api/v2/continuity`, `GET /api/v2/historian/event`, `GET /api/v2/chronicle`).
- **Experimental Battery and Verified Empirical Dataset:** [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json).
- **Automated Test Suites:** [`tests/test_bloque2_history_continuity.py`](../../../tests/test_bloque2_history_continuity.py), [`tests/test_bloque12_emergent_history.py`](../../../tests/test_bloque12_emergent_history.py), [`tests/test_bloque13_pfc_complete.py`](../../../tests/test_bloque13_pfc_complete.py), [`tests/test_bloque16_pfc_100_closure.py`](../../../tests/test_bloque16_pfc_100_closure.py), [`tests/test_bloque17_product_polish.py`](../../../tests/test_bloque17_product_polish.py).
- **Related Articles:** [Article V2-01 — Universal Multi-Era Engine and 100% Declarative Topology](01_motor_multiepoca_y_topologia_declarativa.md) · [Article 05 (Series v1) — Emergent Society, Kinship, and ToM Secrets](../../articles/en/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md).

---

[⬅️ V2-01: Universal Multi-Era Engine](01_motor_multiepoca_y_topologia_declarativa.md) · [🏠 Series V2 Index](README.md) · [▶️ V2-03: Autonomous Science and DSL Sandbox](03_ciencia_autonoma_invencion_composable_y_sandbox_dsl.md) · [⏳ Longitudinal Studies](estudios_longitudinales/README.md) · [📚 Main README](../../../README.en.md)
