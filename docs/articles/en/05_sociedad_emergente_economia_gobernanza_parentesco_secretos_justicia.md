# Article 05 — Emergent Society, Territorial Economy, Factional Governance, 3G Kinship, Second-Order Theory-of-Mind Secrets, Community Health, and Regional Justice

> ⬅️ [Back to main README](../../../README.en.md) · 📚 [Article Series Index](README.md) · ◀️ [Article 04: D2A Autonomy, Utility GOAP + HTN, ExpeL, Dreaming & CogLOD](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · ▶️ [Article 06: 91-Day Evaluation, 20 Benchmarks, Profiling & Reproducibility](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · [🇩🇪 Deutsch](../de/05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md)
>
> **Series:** NPC Cognitive Lab — Comprehensive Scientific Documentation (Article 05 of 06)  
> **Audited modules:** [`core/resource_market.py`](../../../core/resource_market.py), [`core/spatial_topology.py`](../../../core/spatial_topology.py), [`core/services/economy_politics_service.py`](../../../core/services/economy_politics_service.py), [`core/governance_engine.py`](../../../core/governance_engine.py), [`core/agency_tools.py`](../../../core/agency_tools.py), [`core/social_institutions.py`](../../../core/social_institutions.py), [`core/reputation_commerce.py`](../../../core/reputation_commerce.py), [`memory/social_diffusion.py`](../../../memory/social_diffusion.py), [`core/kinship_engine.py`](../../../core/kinship_engine.py), [`core/social_bonds_engine.py`](../../../core/social_bonds_engine.py), [`core/secrets_and_drama_engine.py`](../../../core/secrets_and_drama_engine.py), [`core/theory_of_mind.py`](../../../core/theory_of_mind.py), [`core/epidemic_rumors.py`](../../../core/epidemic_rumors.py), [`core/health_justice_engine.py`](../../../core/health_justice_engine.py), [`core/world_server.py`](../../../core/world_server.py), [`memory/persistence.py`](../../../memory/persistence.py), [`experiments/benchmarks/society_benchmarks.py`](../../../experiments/benchmarks/society_benchmarks.py)  
> **Reproducible empirical evidence:** Society & ToM Benchmarks (`#3`, `#8`, `#15`–`#20`): **`8/8` PASS (`100%`)** · Controlled `7`-day climate–market simulation (`672` ticks, `3` branches) · Balanced parliament `6` motions × `8` voters over the `205`-NPC census in `4` factions · Living demography `3` years (`1,095` days) · `10`-day social bond network (`78 → 603` edges) · Second-order ToM secret cascade + rumor epidemic · Health loop (`6` healers) and justice loop (`18` guards) · `pytest` suite: **`67/67` PASS**

![Editorial cover: Emergent Society of Aethelgard — territorial economy and caravans, four-faction legislative assembly, three-generation genealogy, Theory-of-Mind secret network, apothecaries, and regional justice](../images/art05_portada_sociedad_emergente_aethelgard.png)

---

## Abstract

Robust individual cognition —a bi-temporal 6-modal memory (**Article 02**), a sub-millisecond dual router (**Article 03**), and an autonomous `D2A + Utility GOAP + HTN + ExpeL + Dreaming + CogLOD` loop (**Article 04**)— is a necessary yet insufficient condition for a population of `205` non-player characters (NPCs) to behave as a **genuinely emergent society**. When an economy is modeled as random price fluctuations disconnected from geography, politics is reduced to cosmetic menus with no real treasury, families are plain text strings without a genealogical graph, and secrets leak through global omniscience, the simulation collapses into a collection of isolated individuals who share a map but lack institutions.

This fifth article presents, mathematically formalizes, and empirically validates the complete **Emergent Society (Phases 6–8)** architecture of **NPC Cognitive Lab (Aethelgard v40)**, deployed directly on top of `VanguardCognitiveCortex`, `BiTemporalStore`, `TheoryOfMindEngine`, `MoralLedger`, `NarrativeFieldManager`, and transactional `SQLite` persistence. The architecture couples four institutional pillars running on a consumer CPU without relying on *LLM-per-tick* calls:

1. **Territorial Economy and Bilateral Agency (Phase 6A):** causal coupling between per-biome weather, the `30` topographic passes of `SpatialTopologyNetwork` (storms cut caravans down to `15%`), scarcity-elastic pricing in `CityResourceMarket`, the bilateral tools of `NPCAgencyToolbox` (`NPC↔NPC` commerce with tax collection, contracts with due dates, `0%` family loans versus `+10%` commercial loans, and sponsorship of public works across `100` buildable plots), and the `5`-tier commercial arbiter `SocialReputationEngine` paired with multi-hop guild diffusion (`SocialKnowledgeDiffusionEngine`).
2. **Factional Governance and Bi-Temporal Legislation (Phase 6B):** deterministic assignment of all `205` NPCs into `4` real factions (`gremio_artesanos`, `camara_mercantil`, `guardia_comarcal`, `circulo_erudito`), `6` contextual motions brought before the Assembly with an auditable electoral utility function (faction, liquidity, treasury, core values, `ToM` suspicion, and social/kinship bias), real fiscal collection into the Communal Treasury, binding guild embargoes (`GUILD_BOYCOTT`), and a bi-temporal legislative history queryable via `query_policy_as_of(key, tick)`.
3. **3G Kinship, Living Demography, 5D Social Bonds, and Second-Order Theory-of-Mind Secrets (Phase 7):** three-generation inferential genealogical graph (`KinshipEngine`, `12` relationship types), rigid anti-consanguinity firewall (`CLOSE_BLOOD_CODES`, `8` blocked codes), bi-temporal marriages and divorces, conception, dynamic births (`205 → 206+`), stage-based aging (`infante → niño → aprendiz → adulto`), optional mortality above age `80` with silver estate inheritance, a 5D affective network (`SocialBondsEngine`, `8` stages and $O(N^2)$ pruning at `2,500` bonds), *Voyager* mentorship cloning executable skills at **`65%`** mastery (versus **`45%`** in informal diffusion), nepotistic electoral bias (`+0.280` to `−0.550`), and the asymmetric secret engine `SecretsAndDramaEngine` coupled with second-order *Sally–Anne* false beliefs (`TheoryOfMindEngine`) and emotional epidemic rumor spread with a skepticism filter (`RumorEpidemicEngine`).
4. **Community Health and Regional Justice (Phase 8):** `6` healers/apothecaries treating `3` ailments with periodic energy drain (fair fee plus tax for solvent citizens and solidarity care at `0.0 MP` —where `MP` denotes Silver Coins, *Monedas de Plata*— for relatives or insolvent citizens, plus an automatic health-outbreak attractor once `≥3` citizens fall ill) and `18` regional guards processing `3` crime categories by collecting fines into the Treasury, enforcing temporary detention upon insolvency, and inscribing bi-temporal criminal records.

Live reproducible experiments on Aethelgard v40 confirm that: (a) all **`8/8` benchmarks** covering emergent society, `ToM`, and longitudinal scalability pass at **`100%`** (`F1 = 1.00` on contradictions and *Sally–Anne* false belief, `12/12` recall at `14` days with **`94.2%`** token savings versus full history); (b) in a controlled `7`-day climate–market simulation (`672` ticks), blocking `granja` and `bosque` triggers a total flour stockout (`0.00 units`) and an inflationary peak of **`52.49 MP` (`3.50×`)**, whereas Assembly legislative intervention (`EMERGENCY_SUBSIDY` + `SOLIDARITY_PRICE_CAP` `2.0×`) cushions minimum stock to **`12.15 units`**, trims peak inflation by **`−29.7%`** (`36.89 MP`), caps timber at **`20.00 MP`** (vs. `23.67 MP`), and spends exactly **`60.0 MP`** in real Treasury funds (`120.0 → 60.0 MP`); (c) `3`-hop guild fraud diffusion (`Valia → Bruno → Tressa → Kaelen`) invariably converges to `trust = −0.467`, `ToM = 0.350`, and a `1.30×` surcharge plus coin inspection thanks to the `0.40` provenance factor; (d) the social network expands organically from **`78 → 603` bonds** over `10` days, and exposing a secret affair sends `Nalia`'s `ToM` suspicion soaring from `0.10 → 0.95`, collapses affinity `+0.35 → −0.75` (`enemy`), records a bi-temporal divorce (`as_of(15) = casado` vs. `as_of(50) = divorciado`), and opens a voting gap of **`Δ = 1.170`** between the proposer's brother (`Hal: +0.742 YES`) and his betrayed ex-spouse (`Nalia: −0.428 NO`); and (e) curative treatment at `T-42` reverses energy drain (`0.53 → 0.88` versus untreated collapse down to the `0.08` floor) while `Belisario`'s patrol collects **`+37.0 MP`** net for the Treasury (`120.0 → 157.0 MP`) and detains the insolvent offender for `48` ticks.

**Keywords:** *Emergent Society, Agent-Based Economics, Institutional Governance (Ostrom), Bi-Temporal Legislation, Commercial Reputation, Guild Diffusion, Three-Generation Kinship, Anti-Consanguinity, Living Demography, 5D Social Bonds, Electoral Nepotism, Second-Order Theory of Mind (Sally–Anne), Rumor Epidemics, Community Health, Regional Justice.*

---

## 1. Introduction: From the Autonomous Agent to an Emergent Institutional Society

Computational social sciences have spent three decades demonstrating that complex macroscopic phenomena —spatial segregation [9], the collapse or stewardship of common-pool resources [1], the evolution of reciprocal cooperation [7], and the emergence of prices and wealth inequality [6]— can arise from simple local rules among heterogeneous agents. With the advent of Large Language Models (LLMs), the field has taken a qualitative leap toward linguistic and cognitive simulations of synthetic societies: *Generative Agents* demonstrated emergent social coordination among `25` inhabitants in Smallville [4]; *Concordia* formalized physical and social mediation via a *Game Master* [5]; *Project Sid* scaled simulations toward hundreds of agents exhibiting roles, trade, rules, and shared culture [2]; and *AgentSociety* modeled large-scale social dynamics with institutions and socioeconomic surveys [3], complemented by simulations of `1,000` real individuals [32] and systematic reviews of LLM-based NPCs by Mian et al. (2026) [34] and Gallotta et al. (2024) [35].

Yet when transferring these breakthroughs from short laboratory experiments into a persistent, locally executed simulator of `205` inhabitants with longitudinal memory and real-time conversation [19, 20, 31, 33], **five recurring pathologies** emerge that undermine institutional credibility:

1. **Decorative economy decoupled from territory:** many simulators synthesize price swings via Gaussian noise or verbal promises in the *prompt* without tying together weather, blocked physical passes, depletable inventories, real liquidity in Silver Coins (`MP`), or fiscal collection. A merchant complains of "terrible scarcity" while an infinite shop sells goods at a fixed sticker price.
2. **Theatrical politics without bi-temporal binding:** purely textual LLM votes tend to dilute accountability: a decree is mentioned in dialogue yet never alters the actual tax rate, never deducts silver from a communal treasury, never blocks a sanctioned fraudster from trading, and cannot be audited retrospectively ("what law was in force on Day 15 before the reform?").
3. **Genealogical amnesia and flat relationships:** classic narrative world generators such as *Comme il Faut (CiF)* [12] and *Talk of the Town* [13] established that believable social drama requires explicit networks of kinship, social norms, asymmetric memory, and demographic transitions. In flat LLM architectures, relationships collapse into a single friendship float or free-form text: there is no transitive inference of cousins, grandparents, or in-laws, no structural barrier against consanguineous unions, and clans never evolve through births, apprenticeships, or inheritance.
4. **Social omniscience and lack of second-order Theory of Mind:** if a secret (such as an affair or fraud) is posted onto a global bulletin board readable by every agent, the epistemic asymmetry that defines human social life vanishes [10, 11]. A betrayed spouse must hold a **verifiable false belief** (*Sally–Anne*) until an eyewitness or a gossip chain leaks the truth, triggering a measurable affective, moral, marital, and political shockwave.
5. **Physiological immunity and civic impunity:** in societies lacking operational illnesses or law-enforcement bodies capable of issuing sanctions, economic vulnerability and rivalry never produce structural consequences —neither community solidarity toward the poor, nor fine collection, nor criminal records that endure in historical memory.

**NPC Cognitive Lab (Aethelgard v40)** resolves all five pathologies by applying the same guiding principle of **cognitive decoupling** consolidated across Articles 01–04 [18, 25, 26, 36]: **physical, economic, fiscal, genealogical, affective, epistemic, health, and judicial laws execute as deterministic, auditable, `SQLite`-serializable causal engines, while every institutional consequence is automatically injected into the 6-modal `VanguardCognitiveCortex` of each affected NPC (bi-temporal `as_of` facts, entity graph, `TheoryOfMindEngine`, `MoralLedger`, and `NarrativeFieldManager`)**. In this way, the LLM never hallucinates social reality: **it narrates, argues, and reasons over a rigorously consistent institutional state**.

**Figure 1** summarizes the macro-architecture of Phases 6–8 and its bidirectional coupling over the shared cognitive substrate.

![Macro-Architecture of Emergent Society (Phases 6–8): Four Coupled Institutional Pillars](images/art05_fig01_arquitectura_sociedad_emergente_fases678.svg)

*Figure 1. Macro-architecture of the four institutional pillars of Aethelgard v40 (Phases 6A, 6B, 7, and 8), interconnected through the shared cognitive substrate (`VanguardCognitiveCortex`, `BiTemporalStore`, `TheoryOfMindEngine`, `MoralLedger`, `NarrativeFieldManager`) and persisted transactionally in `data/aethelgard.db`.*

To provide a unified view of the data model underpinning the entire society —before dissecting each engine— **Diagram 1** presents the Entity–Relationship schema connecting individuals, kinship, 5D bonds, mentorships, secrets, legislative motions, loans, and criminal incidents:

```mermaid
erDiagram
    NPC ||--o{ KINSHIP_EDGE : "PARENT_OF"
    NPC ||--o{ MARRIAGE_RECORD : "marries_or_divorces"
    NPC ||--o{ PREGNANCY_RECORD : "gestates_offspring"
    NPC ||--o{ SOCIAL_BOND : "maintains_5D_bond"
    NPC ||--o{ MENTORSHIP_RECORD : "mentor_or_apprentice"
    NPC ||--o{ SECRET_RECORD : "actor_target_or_knower"
    NPC ||--o{ POLITICAL_MOTION : "proposes_or_votes"
    NPC ||--o{ LOAN_RECORD : "borrower_or_lender"
    NPC ||--o{ AILMENT_RECORD : "suffers_or_heals"
    NPC ||--o{ CRIME_INCIDENT : "offender_victim_or_guard"

    NPC {
        string name PK
        string role
        string faction_id
        string family_name
        int age
        string life_stage
        float silver_coins
    }
    KINSHIP_EDGE {
        string parent_name FK
        string child_name FK
        string relation_code
    }
    MARRIAGE_RECORD {
        string marriage_id PK
        string spouse_a FK
        string spouse_b FK
        int married_tick
        int divorced_tick
        string status
    }
    PREGNANCY_RECORD {
        string pregnancy_id PK
        string mother FK
        string father FK
        int conceived_tick
        int due_tick
        bool delivered
    }
    SOCIAL_BOND {
        string pair_key PK
        float affinity
        float trust
        float romantic
        float respect
        float familiarity
        string stage
    }
    MENTORSHIP_RECORD {
        string mentorship_id PK
        string mentor FK
        string apprentice FK
        int skills_transferred
        int lessons_transferred
    }
    SECRET_RECORD {
        string secret_id PK
        string secret_type
        string status
        string knowers_set
        int created_tick
    }
    POLITICAL_MOTION {
        string motion_id PK
        string motion_type
        string proposer_name FK
        string status
        int votes_yes
        int votes_no
    }
    LOAN_RECORD {
        string loan_id PK
        string borrower FK
        string lender FK
        float principal
        float repayment_due
        string status
    }
    AILMENT_RECORD {
        string ailment_id PK
        string patient FK
        string ailment_type
        bool active
        string cured_by
    }
    CRIME_INCIDENT {
        string incident_id PK
        string offender FK
        string crime_type
        float fine_collected
        int detained_until_tick
    }
```

*Diagram 1. Entity–Relationship model (`erDiagram`) of the institutional and social structures in Aethelgard v40. Every entity serializes deterministically via `to_dict()` / `load_dict()` into the world's `SQLite` snapshot and projects auditable facts into the cortex of each involved NPC.*

---

## 2. Closed-Loop Territorial Economy: Weather $\rightarrow$ Topographic Passes $\rightarrow$ Market $\rightarrow$ Assembly (Phase 6A)

Aethelgard's economy is not a random number generator, but a **physical–spatial flow system with political feedback** implemented across [`core/spatial_topology.py`](../../../core/spatial_topology.py), [`core/resource_market.py`](../../../core/resource_market.py), and [`core/services/economy_politics_service.py`](../../../core/services/economy_politics_service.py).

### 2.1 Route Topology, Commodities, and Scarcity Elasticity

The regional map spans `20` biomes interconnected by `30` traversable passes (`SpatialPass`, [`core/spatial_topology.py#L26-L36`](../../../core/spatial_topology.py#L26-L36)). Each pass defines adverse weather thresholds that halt commercial transit (`check_pass_transit()`, [`core/spatial_topology.py#L387`](../../../core/spatial_topology.py#L387)). Whenever [`get_climate_disrupted_biomes()`](../../../core/services/economy_politics_service.py#L261-L297) detects storms, blizzards, or extreme fog across passes leading into Oakhaven (`valle`), it flags the origin biome as logistically severed.

The central exchange [`CityResourceMarket`](../../../core/resource_market.py#L38-L50) manages `5` core commodities tied to their producing biome —plus any novel artisan goods dynamically created by NPCs after studying treatises (**Article 04**, Section 5):

| Commodity ID | Commercial Name | Origin Biome | Base Price (`MP`) | Initial Stock (`units`) | Daily Consumption (`units/day`) | Target Buffer (`1.6×`) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| `trigo` | Highland Wheat Sacks | `granja` | `8.00` | `50.0` | `12.0` | `19.2` |
| `harina` | Fine White Bread Flour | `granja` | `15.00` | `30.0` | `10.0` | `16.0` |
| `madera_roble` | Seasoned Shadowgreen Oak Firewood | `bosque` | `10.00` | `40.0` | `8.0` | `12.8` |
| `herramientas_hierro` | Forged Iron & Cutting Tools | `cantera` | `45.00` | `15.0` | `2.0` | `3.2` |
| `cebada_malta` | Valley Malted Barley & Hops | `costa` | `12.00` | `25.0` | `6.0` | `9.6` |

*Table 1. Core commodity catalog in [`CityResourceMarket.__init__()`](../../../core/resource_market.py#L40-L47), directly coupled to each producing biome (`origin_biome`) and structural daily demand.*

At every time step $\Delta t$ ticks (with $96$ ticks per simulated day, $f_d = \Delta t / 96$), [`simulate_consumption_and_replenishment()`](../../../core/resource_market.py#L103-L155) updates inventories and prices through four exact couplings:

1. **Consumption and elastic caravan supply:** let $S_c(t)$ be the current stock of commodity $c$, $D_c$ its daily consumption, $P_c^{(0)}$ its base price, and $P_c(t)$ its prevailing price. Step consumption is $C_c = D_c \cdot f_d$. Gross replenishment $R_c^{(0)}$ responds to whether inventory dips below the target buffer $B_c = 1.6 \cdot D_c$:

$$R_c^{(0)} = \begin{cases} D_c \cdot \left(1.05 + \min\!\left(1.20,\; \max\!\left(0,\; \left(\dfrac{P_c(t)}{\max(0.5, P_c^{(0)})} - 1\right)\cdot 0.65\right)\right)\right) \cdot f_d & \text{if } S_c(t) < 1.6\,D_c \\[10pt] 0.82\,D_c \cdot f_d & \text{if } S_c(t) \ge 1.6\,D_c \end{cases}$$

2. **Climate coupling, tariffs, and emergency subsidy:** let $\mathcal{B}_{\text{cut}}$ denote the set of biomes with severed transit routes, $\tau_{\text{tar}}$ the active caravan tariff, and $\mathbb{I}_{\text{sub}} \in \{0, 1\}$ the activation of the `EMERGENCY_SUBSIDY` decree (applicable to `harina` and `trigo`). The tariff factor is $\phi_{\text{tar}} = \max(0.65,\; 1 - \max(0,\; \tau_{\text{tar}} - 0.05)\cdot 1.4)$. Effective replenishment $R_c$ is then:

$$R_c = R_c^{(0)} \cdot \begin{cases} 0.15 & \text{if } \text{origin}(c) \in \mathcal{B}_{\text{cut}} \\ \phi_{\text{tar}} & \text{otherwise} \end{cases} \;+\; 0.45\,D_c\,f_d \cdot \mathbb{I}_{\text{sub}} \cdot \mathbb{I}_{c \in \{\text{harina}, \text{trigo}\}}$$

3. **Stock update and scarcity price elasticity:** after updating $S_c(t+\Delta t) = \max(0,\; S_c(t) - C_c + R_c)$, [`MarketCommodity.update_price_from_scarcity()`](../../../core/resource_market.py#L27-L36) computes the inventory coverage ratio over `3` days of consumption:

$$\rho_c = \frac{\max(0.01,\; S_c)}{\max(1.0,\; 3\,D_c)}, \qquad m(\rho_c) = \begin{cases} 1 + 2.5\,(1 - \rho_c) & \text{if } \rho_c < 1 \\[6pt] \max\!\big(0.50,\; 1 - 0.15\,(\rho_c - 1)\big) & \text{if } \rho_c \ge 1 \end{cases}$$

$$P_c^{\text{raw}} = \text{clip}\!\left(P_c^{(0)} \cdot m(\rho_c),\; P_c^{\min},\; P_c^{\max}\right), \qquad P_c = \begin{cases} \max(P_c^{\min},\; 0.80\,P_c^{\text{raw}}) & \text{if } \mathbb{I}_{\text{sub}}=1 \land c \in \{\text{harina}, \text{trigo}\} \\ P_c^{\text{raw}} & \text{otherwise} \end{cases}$$

When the Assembly enacts `SOLIDARITY_PRICE_CAP` with multiplier $\kappa_{\text{cap}} = 2.0$, the ceiling $P_c^{\max}$ of all staple commodities is dynamically recomputed as $\max(2\,P_c^{\min},\; \kappa_{\text{cap}}\,P_c^{(0)})$ ([`core/resource_market.py#L123-L124`](../../../core/resource_market.py#L123-L124)), curbing speculative spirals without completely freezing the price signal. Conversely, artisan goods invented by NPCs (`comm.producer_npc is not None`) are never replenished by outside caravans (`replenished = 0.0`, consumption scaled by `×0.45`): their supply depends exclusively on the artisan's autonomous physical production (**Article 04**).

4. **Automatic narrative feedback:** inside [`step_market_with_climate_and_politics()`](../../../core/services/economy_politics_service.py#L298-L324), whenever climate-induced supply cuts are detected (`last_supply_disruptions`), the engine automatically spawns a dynamic attractor `attr_escasez_climatica` in `NarrativeFieldManager` (weight `1.8`, half-life `48` ticks) that alerts the entire population to the crisis and enables contextual convening of the Assembly.

**Diagram 2** illustrates the full closed causal loop connecting weather, pass topology, market, narrative field, and legislation:

```mermaid
flowchart TD
    CLIM["Per-Biome Weather<br/>Storm in granja / bosque"] --> TOPO["SpatialTopologyNetwork<br/>30 passes · check_pass_transit()"]
    TOPO --> CUT{"Is route into Oakhaven<br/>blocked?"}
    CUT -- "No" --> NORM["Normal elastic replenishment<br/>multiplied by tariff factor"]
    CUT -- "Yes" --> DROP["Caravans cut to 15%<br/>last_supply_disruptions active"]
    DROP --> MKT["CityResourceMarket<br/>Stock drops · Scarcity pushes price up to 3.5x"]
    NORM --> MKT
    MKT --> ATTR["NarrativeFieldManager<br/>Spawn attr_escasez_climatica (weight 1.8)"]
    ATTR --> PROP["GovernanceEngine<br/>propose_contextual_motion()"]
    PROP --> VOTE["4-Faction Assembly<br/>Rational vote + ToM + Social Bias"]
    VOTE --> ENACT{"Motions passed?<br/>(yes > no)"}
    ENACT -- "EMERGENCY_SUBSIDY" --> SUB["Treasury -20 MP/use<br/>+45% extra stock · -20% flour/wheat price"]
    ENACT -- "SOLIDARITY_PRICE_CAP" --> CAP["Cap P_max = 2.0 x P_base<br/>Curbs speculation on timber/wheat"]
    ENACT -- "Rejected" --> FREE["Unregulated market<br/>Risk of total stockout"]
    SUB --> LAW["BiTemporalStore + SQLite<br/>ley_vigente · query_policy_as_of()"]
    CAP --> LAW
    LAW --> MKT
```

*Diagram 2. Closed causal loop (`flowchart TD`) coupling regional weather, pass topology, endogenous price formation, narrative attractor emergence, parliamentary deliberation, and fiscal execution on the market.*

### 2.2 Controlled 7-Day Experiment (`672` Ticks): Three Parallel Branches

To quantitatively isolate the impact of weather and legislative response without confounding variables, we executed three twin `7`-day branches (`672` ticks, sampled every `12` ticks) starting from identical initial conditions (`harina = 15.00 MP`, `stock = 30.0 units`, `madera_roble = 10.00 MP`, `Treasury = 120.0 MP`):

- **Branch 1 — Normal Weather (Control):** all routes remain clear across all `7` days.
- **Branch 2 — Storm without Intervention:** a severe storm blocks `granja` and `bosque` across Days 2 through 5 (`T-96` to `T-480`), with no Assembly intervention.
- **Branch 3 — Storm + Assembly Intervention:** identical storm (`T-96` to `T-480`), but the Assembly deliberates and passes `EMERGENCY_SUBSIDY` at `T-288` (`5 YES / 0 NO`) and `SOLIDARITY_PRICE_CAP` (`2.0×`) at `T-360` (`5 YES / 0 NO`), renewing the subsidy upon expiration.

**Figure 2** and **Table 2** present the full empirical trajectory captured directly from `CityResourceMarket` + `GovernanceEngine`.

![Weather → Passes → Market → Legislative Assembly Coupling over 7 Days (672 Ticks)](images/art05_fig02_economia_clima_mercado_subsidio_7dias.svg)

*Figure 2. Controlled `7`-day (`672`-tick) simulation across three branches: (A) fine white flour price (`MP`) under clear weather, unmitigated storm, and storm with subsidy + solidarity cap; (B) physical flour inventory collapsing to `0.00 units` versus the cushioned buffer of `12.15 units`; (C) containment of timber price at the legal `20.00 MP` (`2.0×`) ceiling versus `23.67 MP` uncapped, paired with actual Communal Treasury disbursement (`120.0 → 60.0 MP`).*

| Economic Indicator (`7` days · `672` ticks) | Branch 1: Normal Weather | Branch 2: Storm without Law | Branch 3: Storm + Assembly | Net Assembly Effect (B3 vs. B2) |
| :--- | :---: | :---: | :---: | :---: |
| **Peak `harina` price (`MP`)** | `30.96` | **`52.49`** (`3.50×`) | **`36.89`** (`2.46×`) | **`−15.60 MP` (`−29.7%`)** |
| **Final Day-7 `harina` price (`MP`)** | `30.96` | `32.43` | **`21.74`** | **`−10.69 MP` (`−33.0%`)** |
| **Minimum `harina` stock (`units`)** | `17.23` | **`0.00`** (total *stockout*) | **`12.15`** | **`+12.15 units`** (averts famine) |
| **Final Day-7 `harina` stock (`units`)** | `17.23` | `16.05` | **`20.26`** | **`+4.21 units` (`+26.2%`)** |
| **Peak `trigo` price (`MP`)** | `8.60` | **`23.32`** (`2.92×`) | **`12.47`** (`1.56×`) | **`−10.85 MP` (`−46.5%`)** |
| **Peak `madera_roble` price (`MP`)** | `10.00` | **`23.67`** (`2.37×`) | **`20.00`** (`2.00×` cap) | **`−3.67 MP` (`−15.5%`)** |
| **Final Communal Treasury (`MP`, base `120.0`)** | `120.0` | `120.0` | **`60.0`** | **`−60.0 MP` real fiscal cost** |

*Table 2. Quantitative comparison across the three branches of the `7`-day climate–market experiment (`scratch/art05_empirical_data.json`). Note the realistic fiscal trade-off: the Assembly prevents flour stockout and trims peak inflation by nearly `30%`, yet consumes half of the Communal Treasury reserve (`60.0 MP`), generating genuine fiscal pressure for future tax motions.*

---

## 3. Emergent Governance, 4 Factions, Rational Voting, and Bi-Temporal Legislative History (Phase 6B)

Inspired by Elinor Ostrom's principles of polycentric governance [1] and Anthony Downs' economic models of rational electoral choice [8], [`core/governance_engine.py`](../../../core/governance_engine.py) turns politics into an auditable institutional process free of opaque text or scripted outcomes.

### 3.1 Real 4-Faction Census over All `205` NPCs

At world initialization, [`GovernanceEngine.register_population_factions()`](../../../core/governance_engine.py#L124-L133) deterministically classifies every one of the `205` inhabitants via [`assign_faction_for_npc(role, biome_id)`](../../../core/governance_engine.py#L51-L63) into one of the four factions defined in [`FACTIONS_CATALOG`](../../../core/governance_engine.py#L19-L48):

| Faction (`faction_id`) | Institutional Name | Population (`N=205`) | Share (%) | Preferred Tax Ceiling | Programmatic Priorities |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `gremio_artesanos` | Guild of Artisans and Valley Workshops | **`148`** | **`72.2%`** | `10%` | `precios_justos`, `impuestos_bajos`, `subsidio_escasez`, `obras_comunales` |
| `camara_mercantil` | Mercantile Chamber and Greybay Customs | **`27`** | **`13.2%`** | `16%` | `libre_precio`, `tesoreria_solida`, `aranceles`, `contratos` |
| `guardia_comarcal` | Regional Guard and Pass Patrol | **`18`** | **`8.8%`** | `15%` | `orden`, `tesoreria_solida`, `boicot_estafadores`, `obras_comunales` |
| `circulo_erudito` | Scholarly and Priestly Circle of the Dawn | **`12`** | **`5.9%`** | `12%` | `solidaridad`, `subsidio_escasez`, `obras_comunales`, `cultura` |

*Table 3. Real distribution of the four institutional factions across the complete `205`-inhabitant census of Aethelgard ([`core/governance_engine.py#L19-L63`](../../../core/governance_engine.py#L19-L63)).*

### 3.2 Taxonomy of the 6 Contextual Motions and Electoral Utility Function

Through [`propose_contextual_motion()`](../../../core/governance_engine.py#L203-L298), any agent can propose motions arising directly from live world conditions (or via automatic contextual selection triggered by market crises, low treasury reserves, fraud recorded in the bi-temporal cortex, or available buildable plots):

1. `LOWER_TAXES`: reduces commercial tax by `−4%` (floor `4%`).
2. `RAISE_TAXES`: raises commercial tax by `+4%` (ceiling `18%`) to restore Treasury solvency.
3. `EMERGENCY_SUBSIDY`: disburses `20.0 MP` from the Treasury (when funds allow) to activate the flour/wheat subsidy for `192` ticks (`2` days).
4. `SOLIDARITY_PRICE_CAP`: imposes a `2.0×` price ceiling on staple commodities for `192` ticks (`2` days).
5. `COMMUNAL_BUILD_GRANT`: allocates `35.0 MP` from the Treasury to an available buildable plot (contributing equivalent construction materials in `WorldServer`).
6. `GUILD_BOYCOTT`: enacts an **official commercial embargo** against a fraudulent entity (`boycotted_entities`) that blocks transactions across all of Aethelgard, even with merchants who were never personally defrauded.

For every voter $i$ and motion $m$ introduced by proposer $p$, [`evaluate_voter_decision()`](../../../core/governance_engine.py#L300-L420) computes a **bounded scalar electoral utility** $V(i, m) \in [-1.0,\; +1.0]$ with full natural-language traceability (`rationale`):

$$V(i, m) = \text{clip}\!\Big( U_{\text{fac}}(i, m) + U_{\text{prop}}(i, p) + U_{\text{ToM}}(i, p) + U_{\text{rel}}(i, p) + \Delta_{\text{soc}}(i, p),\; -1.0,\; +1.0 \Big)$$

where:
- $U_{\text{fac}}(i, m)$ aggregates faction alignment, personal silver liquidity (`silver_coins`), Communal Treasury health (`treasury_silver`), core values (`core_values`), and bi-temporal fraud facts known to $i$ ([`core/governance_engine.py#L317-L380`](../../../core/governance_engine.py#L317-L380)).
- $U_{\text{prop}}(i, p) = +0.60 \cdot \mathbb{I}_{i = p}$ captures the proposer's commitment to their own initiative.
- $U_{\text{ToM}}(i, p) = -0.45 \cdot s_{i \to p}^{\text{ToM}} \cdot \mathbb{I}_{s_{i \to p}^{\text{ToM}} \ge 0.35}$ penalizes proposals coming from agents under epistemic suspicion.
- $U_{\text{rel}}(i, p) = +0.25 \cdot \text{sentiment}(i \to p)$ incorporates relationship valence stored in `VanguardCognitiveCortex`.
- $\Delta_{\text{soc}}(i, p) \in [-0.55,\; +0.45]$ introduces the **Phase 7 social and kinship bias** computed by [`SocialBondsEngine.get_political_social_bias()`](../../../core/social_bonds_engine.py#L303-L333) (analyzed in Section 6.2).

Individual verdicts follow a three-band rule with symmetric indifference threshold $\theta = 0.15$:

$$\text{Vote}(i, m) = \begin{cases} \texttt{YES} & \text{if } V(i, m) \ge +0.15 \\ \texttt{NO} & \text{if } V(i, m) \le -0.15 \\ \texttt{ABSTAIN} & \text{if } |V(i, m)| < 0.15 \end{cases}$$

A motion is enacted inside [`conduct_assembly_vote()`](../../../core/governance_engine.py#L422-L496) only under a **strict majority** ($\text{YES} > \text{NO}$): **a tie fails**. Upon passage, [`_enact_motion()`](../../../core/governance_engine.py#L498-L571) executes the actual fiscal/economic change, logs an entry in `policy_history` temporally queryable via [`query_policy_as_of(key, tick)`](../../../core/governance_engine.py#L189-L201), inserts a bi-temporal `ley_vigente` fact into the cortex of every hydrated agent, and broadcasts a dynamic `attr_ley_*` attractor into the narrative field.

### 3.3 Empirical Balanced Parliament (`6` Motions × `8` Voters)

To inspect the ideological clash among the four factions without the artisan demographic majority masking deliberative balance, we evaluated all `6` motions across a parity parliament of `8` citizens (`2` representatives per faction: `Valia` and `Bruno` for Artisans; `Julian` and `Samira` for the Mercantile Chamber; `Belisario` and `Roderick` for the Regional Guard; `Elena` and `Marta` for the Scholarly Circle). **Figure 3** displays the full `205`-NPC census alongside the heatmap of all `48` individual votes and their exact utility scores.

![4-Faction Census over 205 NPCs and Parliamentary Voting Matrix (6 Motions × 8 Voters)](images/art05_fig03_facciones_205_y_matriz_votacion_asamblea.svg)

*Figure 3. (Left) Real distribution of Aethelgard's `205` inhabitants across the four institutional factions and their programmatic priorities. (Right) Complete matrix of `6` motions × `8` parliamentarians showing exact utility $V(i, m)$, verdict (`YES`/`NO`/`ABST`), Treasury impact, and final outcome.*

Three key findings emerge from this `48`-vote matrix:

1. **Real legislative deadlock on a fiscal tie (`LOWER_TAXES`):** with a moderate Treasury (`70.0 MP < 90.0 MP`), the Artisan + Scholar coalition votes `YES` (`Valia +1.00`, `Bruno +0.70`, `Elena +0.35`, `Marta +0.35`), while Mercantile Chamber + Regional Guard unanimously block (`−0.45` across all four) out of fear of defunding the region. The **`4 YES / 4 NO` outcome defeats the tax cut**, demonstrating authentic political tension.
2. **Pragmatic crisis realignment (`RAISE_TAXES`, `EMERGENCY_SUBSIDY`, `SOLIDARITY_PRICE_CAP`):** when the Treasury drops to `55.0 MP`, the Scholarly Circle joins Mercantile + Guard (`+0.30`), passing the tax hike (`6Y/2N`) over artisan opposition (`−0.15`). On `SOLIDARITY_PRICE_CAP`, the Mercantile Chamber defends free pricing alone (`Julian −0.45`, `Samira −0.45`), losing `6Y/2N`. On `EMERGENCY_SUBSIDY`, `Julian` abstains (`0.00`) while the other `7` vote `YES`, disbursing exactly `20.0 MP` (`110.0 → 90.0 MP`).
3. **Evidence- and principle-driven embargo (`GUILD_BOYCOTT` against `Malcor`):** only `Valia` (direct victim holding a bi-temporal scam fact, `+0.70`) and `Belisario` (Guard proposer, `+1.00`), joined by `Bruno` and `Samira` (via honesty/fair-trade core values, `+0.35`), cross the threshold, approving the boycott **`4 YES / 0 NO / 4 ABSTAIN`** —and immediately blocking `Malcor` from trading with an unharmed third party (`Kaelen`, verified in Benchmark `#16`).

---

## 4. Bilateral Economic Agency, 5-Tier Commercial Reputation, Guild Diffusion, and Credit (Phase 6A)

While `CityResourceMarket` and `GovernanceEngine` regulate regional macroeconomics, person-to-person transactions rest on four coupled modules: [`core/agency_tools.py`](../../../core/agency_tools.py), [`core/social_institutions.py`](../../../core/social_institutions.py), [`core/reputation_commerce.py`](../../../core/reputation_commerce.py), and [`memory/social_diffusion.py`](../../../memory/social_diffusion.py).

### 4.1 `SocialReputationEngine`: Commercial Policy in $<0.05\text{ ms}$ and the `0.40` Provenance Rule

Before closing any sale (both player↔NPC and NPC↔NPC), [`SocialReputationEngine.evaluate_commercial_policy()`](../../../core/reputation_commerce.py#L58-L169) fuses three layers of the seller's cortex regarding counterparty $j$ in under `0.05 ms` and **`0` LLM tokens**:

1. **Relationship graph (`cortex.relations`):** weights positive edges (`GRATEFUL_TO +0.65`, `FAMILY_OF +0.55`, `INDEBTED_TO +0.45`, `ALLIED_WITH +0.40`, `TRUSTS +0.35`, `APPRENTICE_OF +0.35`) and negative edges (`SCAMMED_BY −0.80`, `DECEIVED_BY −0.75`, `HOSTILE_TO −0.70`, `SUSPECTS −0.50`) multiplied by $\max(0.35, |w_r|)$.
2. **Active bi-temporal facts (`bi_temporal.query_current_facts()`):** detects `alerta_estafa` (`−0.45`) or positive `estatus_confianza`/`reputacion_comercial` (`+0.42`), attenuated by an **epistemic provenance factor** $\alpha_{\text{src}}$:

$$\alpha_{\text{src}} = \begin{cases} 1.00 & \text{if direct experience } (\texttt{direct\_observation}) \\ 0.40 & \text{if social transmission or rumor } (\texttt{social\_transmission}) \end{cases}$$

3. **Theory of Mind (`sheet.tom`):** whenever suspicion $s_{\text{ToM}} > 0.15$ or recorded deceptions $n_{\text{dec}} > 0$, subtracts $\Delta_{\text{ToM}} = -\big(0.45\cdot\max(0, s_{\text{ToM}} - 0.10) + \min(0.25,\; 0.12\,n_{\text{dec}})\big)$.

The bounded score $T(i, j) \in [-1.0,\; +1.0]$ deterministically selects one of five commercial tiers (`CommercialPolicy`):

| Commercial Tier (`tier`) | Threshold $T(i, j)$ | Price Multiplier | Trade Allowed? | Coin Inspection? | Measured Empirical Evidence in Aethelgard |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `TRUSTED_BENEFACTOR` | $T \ge +0.40$ | **`0.80×`** (`−20%`) | Yes | No | `Valia → Benefactor`: $T = +1.000$ (`GRATEFUL_TO +0.60` + `2× gratitude +0.42`) |
| `FRIENDLY` | $+0.15 \le T < +0.40$ | **`0.90×`** (`−10%`) | Yes | No | `Valia → Friend`: $T = +0.158$ (`TRUSTS +0.16`) |
| `NEUTRAL` | $-0.20 < T < +0.15$ | **`1.00×`** (standard) | Yes | No | `Valia → Stranger`: $T = 0.000$ (no prior history) |
| `SUSPICIOUS` | $-0.55 < T \le -0.20$ | **`1.30×`** (`+30%`) | Yes (cautious) | **Yes** | `Bruno/Tressa/Kaelen → Fraudster` (1–3 hop rumor): **$T = -0.467$**, `ToM = 0.350` |
| `BLACKLISTED_FRAUDSTER` | $T \le -0.55$ | **`0.00×`** (total veto) | **No (0 tok)** | **Yes** | `Valia → Fraudster` (direct victim): **$T = -1.000$**, `ToM = 0.750` |

*Table 4. Truth table and live empirical measurements across the five tiers of [`SocialReputationEngine`](../../../core/reputation_commerce.py#L42-L169).*

Observe the **core epistemic property** separating direct experience from guild hearsay: when a swindler pays `Valia` with counterfeit coins, she immediately classifies him as `BLACKLISTED_FRAUDSTER` ($T = -1.000$, `allow_trade = False`, blocked at `0` LLM tokens). When she shares space at the tavern with `Bruno`, [`SocialKnowledgeDiffusionEngine.diffuse_knowledge_in_location()`](../../../memory/social_diffusion.py#L36-L273) propagates the warning tagged `source_type="social_transmission"`. Thanks to the $\alpha_{\text{src}} = 0.40$ factor, `Bruno` —and after a 2nd hop `Tressa`, and after a 3rd hop `Kaelen`— does not impose an absolute ban without firsthand proof, instead converging exactly to **`SUSPICIOUS`** ($T = -0.467 = -0.17_{\text{graph}} - 0.18_{\text{rumor}} - 0.11_{\text{ToM}}$), demanding physical coin inspection and levying a **`+30%`** deterrent surcharge (`1.30×`). Only when the Assembly ratifies an official `GUILD_BOYCOTT` (Section 3.3) does the sanction escalate into a region-wide absolute prohibition.

### 4.2 Bilateral Tools (`NPCAgencyToolbox`), `MoralLedger`, and `0%` vs. `+10%` Credit

[`NPCAgencyToolbox`](../../../core/agency_tools.py#L41-L440) exposes a typed catalog (`TOOL_SCHEMAS`, [`core/agency_tools.py#L32-L39`](../../../core/agency_tools.py#L32-L39)) of `5` auditable economic actions that any hydrated NPC can execute with real effects on silver balances, inventories, taxes, relationships, and moral memory:

1. **Bilateral trade (`trade_with_npc`, [`L51-L125`](../../../core/agency_tools.py#L51-L125)):** checks absence of an embargo via `is_boycotted()` and the seller's `allow_trade` policy, applies the reputational multiplier to market price, deducts buyer silver, routes active sales tax to `GovernanceEngine.collect_tax()`, and writes reciprocal `TRADES_WITH` edges into both cortices.
2. **Formal bilateral contracts (`propose_contract` / `settle_due_contracts`, [`L126-L222`](../../../core/agency_tools.py#L126-L222)):** creates a `SocialContract` ([`core/social_institutions.py#L11-L25`](../../../core/social_institutions.py#L11-L25)) with a maturity tick. Upon successful settlement (`Valia ↔ Bruno`, `12.0 MP`, tax collected `0.96 MP` at `8%`), it credits a favor in [`MoralLedger`](../../../core/social_institutions.py#L35-L81) (`+0.35`); upon default (`Tressa ↔ Bruno`), it logs a grievance (`−0.40`) and raises `ToM` suspicion (`+0.22`).
3. **Kinship-differentiated credit system (`request_loan` / `settle_due_loans`, [`L224-L325`](../../../core/agency_tools.py#L224-L325)):** when a borrower requests principal $L$, the engine queries the `KinshipEngine` graph to distinguish **solidarity family credit** from **standard commercial credit**:

$$\text{Repayment}(b, l, L) = \begin{cases} L \cdot 1.00 \;\;(\mathbf{0\%\text{ interest}}) & \text{if } b \text{ and } l \text{ are direct blood or in-law relatives} \\ L \cdot 1.10 \;\;(\mathbf{+10\%\text{ interest}}) & \text{if commercial loan between non-relatives} \end{cases}$$

In our paired empirical trial over `20.0 MP` with a `20`-tick term:
- **Family loan (`Bruno → Hal`, father→son):** required exactly **`20.0 MP`** (`0%`), was repaid on time, and raised `Bruno`'s `MoralLedger` balance toward `Hal` to **`+0.35`**.
- **Commercial loan (`Valia → Tressa`, non-relatives):** required **`22.0 MP`** (`+10%`), defaulted due to insolvency, and drove `Valia`'s `MoralLedger` balance toward `Tressa` down to **`−0.55`**, raising her `ToM` suspicion to **`0.40`**.
4. **Autonomous patronage of communal builds (`contribute_to_communal_build`, [`L327-L378`](../../../core/agency_tools.py#L327-L378)):** allows a solvent NPC to invest silver into any of the region's `100` buildable plots (`+12` timber and `+10` stone per contribution or project completion), generating bi-temporal patronage facts and community gratitude.

**Figure 4** jointly visualizes the five reputation tiers, the `3`-hop guild diffusion chain, and the measured contrast across family loans, commercial loans, and bilateral contracts.

![5-Tier Commercial Reputation, 3-Hop Guild Diffusion, and Credit/Contractual System](images/art05_fig04_reputacion_5niveles_difusion_y_credito.svg)

*Figure 4. (Left) `SocialReputationEngine` tiers, price multipliers (`0.80×` to `0.00×`), and invariant convergence across `3`-hop guild diffusion (`Valia → Bruno → Tressa → Kaelen`: $T = -0.467$, `ToM = 0.350`, `1.30×`). (Right) Empirical comparison between a repaid `0%` family loan (`+0.35` in `MoralLedger`), a defaulted `+10%` commercial loan (`−0.55` and `ToM = 0.40`), and bilateral contract settlements.*

---

## 5. Three-Generation Genealogical Graph, Anti-Consanguinity Firewall, and Living Demography (Phase 7A)

Unlike systems that store surnames as mere descriptive strings, [`core/kinship_engine.py`](../../../core/kinship_engine.py) (`961` lines) builds a **directed, inferential three-generation genealogical graph** capable of automatically deducing `12` kinship categories, blocking consanguineous unions, conducting bi-temporal marriages and divorces, gestating new NPCs with full personal identities, and executing aging, optional mortality, and inheritance.

### 5.1 3G Genealogical Inference and Initial Census (`T = 0`)

From primary `PARENT_OF` edges (`parents_of[child]`, `children_of[parent]`) together with active marital links (`spouses`) and historical marital records (`ex_spouses`), [`KinshipEngine.get_relationship(a, b)`](../../../core/kinship_engine.py#L315-L358) dynamically infers 1st-, 2nd-, and 3rd-degree relationships without materializing dense pairwise matrices:

- **1st degree:** `parent` / `child` (biological), `spouse` / `ex_spouse` (marital).
- **2nd degree:** `sibling` (sharing at least one parent), `grandparent` / `grandchild` (composition of two `PARENT_OF` edges).
- **3rd degree:** `uncle_aunt` / `nephew_niece` (parent's sibling or sibling's child), `cousin` (child of an uncle/aunt), `in_law` (parents or siblings of a current spouse, or spouse of a sibling).

A live scan of the baseline `205`-NPC census at `T = 0` ([`KinshipEngine.initialize_from_catalog()`](../../../core/kinship_engine.py#L135-L240)) yields the foundational demographic structure summarized in **Table 5**:

| Genealogical Census Metric (`T = 0`) | Measured Empirical Value | Structural Breakdown |
| :--- | :---: | :--- |
| **Baseline total population** | **`205` NPCs** | `203` in stage `adulto` (adult), `2` in stage `anciano` (elder, `>65` yrs) |
| **Age range and mean** | **`18–68` years** (mean **`38.0`**) | Coherent generational spacing across parents, children, and grandchildren |
| **Family groups / household units** | **`92` groups** (`14` bloodline clans) | Encompasses nuclear households, guild homes, and 3-generation clans |
| **Initial active marriages** | **`11` couples** | `22` spouses linked with explicit `MarriageRecord` history |
| **Primary `PARENT_OF` edges** | **`47` edges** | Backbone of the ascending/descending family tree |
| **Sibling pairs (`sibling`)** | **`20` pairs** | Dynamically inferred via shared parent |
| **Grandparent–grandchild pairs (`grandparent`)** | **`5` pairs** | 2nd-generation inference (e.g., `Thorne Family`) |
| **Uncle/aunt–nephew/niece pairs (`uncle_aunt`)** | **`5` pairs** | 3rd-degree collateral inference |

*Table 5. Complete structural snapshot of the initial genealogical graph at `T = 0` (`scratch/art05_empirical_data.json`).*

### 5.2 Anti-Consanguinity Firewall (`CLOSE_BLOOD_CODES`) and the Thorne Family Tree

To safeguard the ethical and biological integrity of every emergent romantic or marital bond, [`CLOSE_BLOOD_CODES`](../../../core/kinship_engine.py#L35-L38) defines a closed set of **`8` blocked consanguineous kinship codes**:

$$\mathcal{C}_{\text{block}} = \{\texttt{self},\; \texttt{parent},\; \texttt{child},\; \texttt{sibling},\; \texttt{grandparent},\; \texttt{grandchild},\; \texttt{uncle\_aunt},\; \texttt{nephew\_niece}\}$$

This firewall enforces compliance across **three simultaneous architectural layers**:
1. In [`SocialBondsEngine.record_social_interaction()`](../../../core/social_bonds_engine.py#L135-L136), any interaction between two NPCs satisfying `are_closely_related(a, b) == True` deterministically clamps `bd.romantic = 0.0` and prevents transitions into the `courting` or `partner` stages.
2. In [`KinshipEngine.marry()`](../../../core/kinship_engine.py#L433-L496), every marriage request first verifies marital exclusivity and then evaluates `are_closely_related(a, b)`, rejecting with an explicit diagnostic any pair falling inside $\mathcal{C}_{\text{block}}$.
3. In [`KinshipEngine.conceive_child()`](../../../core/kinship_engine.py#L549-L590), conception is authorized exclusively for non-consanguineous couples (while enforcing the safe population cap `max_population = 260`).

**Figure 5** reconstructs the live three-generation tree of the **Thorne Family** —including the authorized exogamous marriage between `Nalia` and `Gervasio`, the dynamic birth of their daughter `Brisa` (who is instantaneously inferred as **granddaughter** of `Ronald`/`Remedios`, **niece** of `Jarek`/`Braulio`, and **cousin** of `Aurelia`/`Cosme`), and the verdicts across all `5` anti-consanguinity firewall probes.

![Three-Generation Family Tree (Thorne Family), Dynamic Birth of Brisa, and Anti-Consanguinity Matrix](images/art05_fig05_genealogia_3generaciones_y_consanguinidad.svg)

*Figure 5. (Left) Verified genealogical graph of the Thorne Family across three generations (`G1` grandparents `Ronald`+`Remedios` $\rightarrow$ `G2` children `Jarek`, `Nalia`, `Braulio` $\rightarrow$ `G3` grandchildren `Aurelia`, `Cosme`, plus dynamically born daughter `Brisa` following the `Nalia`+`Gervasio` marriage, with automatic cousin/niece/granddaughter inference). (Right) `CLOSE_BLOOD_CODES` firewall verdicts across `5` control pairs.*

### 5.3 Dual Living Demography (`lab` vs. `realistic`), Life Stages, and Silver Inheritance

[`DemographyConfig`](../../../core/kinship_engine.py#L41-L56) provides two selectable temporal scales tailored to the experimental objective:

| Demographic Parameter | `lab` Mode (Accelerated Scientific Observation) | `realistic` Mode (Historical Campaign) |
| :--- | :---: | :---: |
| **Gestation length (`gestation_ticks`)** | `30` days (`2,880` ticks) | `270` days (`25,920` ticks) |
| **Stage duration (`stage_ticks`)** | `91` days / `1` season (`8,736` ticks) | `6` years (`210,240` ticks) |
| **`infante → niño → aprendiz → adulto` progression** | Days `0 → 91 → 182 → 273` (`3` seasons) | Ages `0 → 7 → 14 → 18` |
| **Safe population cap (`max_population`)** | `260` inhabitants | `260` inhabitants |
| **Natural mortality (`mortality_enabled`)** | Optional (`False` by default; toggleable `>80` yrs) | Optional (`False` by default; toggleable `>80` yrs) |

*Table 6. Dual parameterization of [`DemographyConfig`](../../../core/kinship_engine.py#L41-L56) in `KinshipEngine`.*

When `deliver_due_births()` ([`core/kinship_engine.py#L603-L734`](../../../core/kinship_engine.py#L603-L734)) completes a gestation, it instantiates a **complete new NPC record** with a unique non-colliding given name (`BABY_NAMES_FEMALE` / `BABY_NAMES_MALE`), family surname, household residence, inherited trade aptitude from the parental workshop (`inherited_role_potential`), bidirectional `PARENT_OF` edges, immediate synchronization into the parents' and grandparents' cortices, and a community birth ritual (`attr_nacimiento_*`). As [`tick_demography()`](../../../core/kinship_engine.py#L736-L795) advances, newborns progress through all four life stages (`infante` [infant] $\rightarrow$ `niño` [child] $\rightarrow$ `aprendiz` [apprentice] assigned to the family workshop $\rightarrow$ full `adulto` [adult] with an active trade).

When optional natural mortality is enabled (`mortality_enabled = True`), every year change in `chronos.year` subjects every inhabitant with $\text{age} \ge 80$ to a rising annual probability of natural passing ([`core/kinship_engine.py#L788-L794`](../../../core/kinship_engine.py#L788-L794)):

$$p_{\text{death}}(\text{age}) = \min\!\Big(0.65,\;\; 0.12 + 0.06 \cdot (\text{age} - 80)\Big), \qquad \forall\,\text{age} \ge 80$$

Upon a death, [`_process_natural_passing()`](../../../core/kinship_engine.py#L797-L863) removes the NPC from the active census and current location, marks the surviving spouse as `viudo` (widowed), records bereavement memories across the family, emits a funeral attractor, and **equitably divides the Silver Coin estate (`estate_silver`)** among direct heirs (spouse + children), as verified in `Ronald`'s estate (`120.0 MP` distributed among `Remedios` and his children in Benchmark `#18`) and in the `3`-year (`1,095`-day) demographic run plotted in **Figure 6**.

![3-Year Living Demography (Lab Mode): Births, Life-Stage Transitions, and Mortality with Inheritance](images/art05_fig06_demografia_viva_3anios_etapas_herencia.svg)

*Figure 6. Longitudinal `3`-year demographic simulation (`1,095` days in `lab` mode, `mortality_enabled = True`): (Left) total population trajectory (`205 → 210 → 209`) with `5` dynamic births (`Brisa`, `Celia`, `Aarón`, `Brais`, `Ciro`), `15` life-stage transitions (`infante → niño → aprendiz → adulto`), and `1` natural old-age passing (`Yvaine`, age `81` at `T-70560`, estate `96.0 MP`). (Right) Temporal breakdown of the mortality hazard curve $p_{\text{death}}(\text{age})$ and verified estate inheritance (`Ronald: 120.0 MP`).*

---

## 6. 5D Social Bonds Network, Electoral Nepotism, and *Voyager* Mentorship (Phase 7A)

Kinship defines the structural ties of blood and alliance, but the everyday affective fabric —friendships, courtships, mercantile rivalries, bitter enmities, and master–apprentice craft transmissions— resides in [`core/social_bonds_engine.py`](../../../core/social_bonds_engine.py) (`364` lines). Drawing on Granovetter's theory of weak ties [21], Dunbar's social cognitive ceiling [22], and relational closeness in *Humanoid Agents* [17], the engine represents every dyadic relationship as a **continuous five-dimensional vector (`SocialBond`)** bounded in RAM to avert the $O(N^2)$ combinatorial explosion of `20,910` possible pairs across `205` agents.

### 6.1 5D Vector, 8-Stage State Machine, and Superficial-Tie Pruning (`max_bonds = 2,500`)

Each undirected edge indexed by `pair_key(a, b)` ([`L53-L55`](../../../core/social_bonds_engine.py#L53-L55)) tracks five continuous dimensions:

$$\mathbf{b}_{a,b} = \Big(\text{affinity} \in [-1, 1],\; \text{trust} \in [0, 1],\; \text{romantic} \in [0, 1],\; \text{respect} \in [0, 1],\; \text{familiarity} \in [0, 1]\Big)$$

After every social interaction logged via [`record_social_interaction()`](../../../core/social_bonds_engine.py#L119-L146), familiarity increases by `+0.06` (capped at `1.00`), the romantic component is forced to `0.0` whenever `are_closely_related(a, b)` holds, and [`_compute_stage()`](../../../core/social_bonds_engine.py#L99-L117) deterministically classifies the edge into one of **`8` discrete stages** ranked by precedence:

1. **Active spouse (`is_spouse`):** `partner` if $\text{affinity} > -0.25$; otherwise degrades to `rival`.
2. **Severe hostility:** `enemy` if $\text{affinity} \le -0.60$; `rival` if $-0.60 < \text{affinity} \le -0.25$.
3. **Romantic axis (only when `not close_blood`):** `partner` if $\text{romantic} \ge 0.72 \land \text{affinity} \ge 0.50$; `courting` if $\text{romantic} \ge 0.42 \land \text{affinity} \ge 0.30$.
4. **Friendship and familiarity axis:** `close_friend` if $\text{affinity} \ge 0.68 \land \text{trust} \ge 0.60$; `friend` if $\text{affinity} \ge 0.32$; `acquaintance` if $\text{familiarity} \ge 0.15$; and `stranger` in all remaining cases.

Whenever total edge count exceeds `2,500` (~`24` active ties on average per inhabitant, sustaining strong clusters and useful weak bridges well below Dunbar's limit [22]), [`prune_stale_stranger_bonds()`](../../../core/social_bonds_engine.py#L148-L165) purges exclusively `stranger`/`acquaintance` edges with $|\text{affinity}| < 0.20$, $\text{romantic} = 0.0$, $\le 2$ interactions, and inactivity $\ge 288$ ticks (`3` days), trimming the table down to `85%` of capacity (`2,125`) without ever deleting friendships, courtships, kinship ties, or rivalries.

**Diagram 3** formalizes the complete finite-state machine of a 5D social bond:

```mermaid
stateDiagram-v2
    [*] --> stranger : "First encounter (familiarity < 0.15)"
    stranger --> acquaintance : "familiarity >= 0.15"
    stranger --> [*] : "O(N^2) pruning if idle >= 288t & |af| < 0.20"
    acquaintance --> [*] : "O(N^2) pruning if idle >= 288t & <= 2 inter."
    acquaintance --> friend : "affinity >= 0.32"
    friend --> close_friend : "affinity >= 0.68 & trust >= 0.60"
    friend --> courting : "not close_blood · rom >= 0.42 & af >= 0.30"
    close_friend --> courting : "not close_blood · rom >= 0.42 & af >= 0.30"
    courting --> partner : "rom >= 0.72 & af >= 0.50 (or Marriage)"
    acquaintance --> rival : "affinity <= -0.25"
    friend --> rival : "affinity <= -0.25"
    partner --> rival : "marital crisis (affinity <= -0.25)"
    rival --> enemy : "affinity <= -0.60 (betrayal / exposure)"
    partner --> enemy : "exposed affair + divorce (af = -0.75)"
```

*Diagram 3. Finite-state machine (`stateDiagram-v2`) of the `8` `SocialBond` stages in [`core/social_bonds_engine.py#L99-L165`](../../../core/social_bonds_engine.py#L99-L165), incorporating anti-consanguinity enforcement and stale superficial-tie pruning.*

In our empirical run over the complete `205`-NPC population across **`10` simulated days (`960` ticks)**, the affective network expanded from **`78` initial seed bonds** (`11` `partner`, `47` `close_friend`, `20` `friend` derived from `T = 0` families) to **`603` active bonds** (`7.73×` organic growth): `310` `stranger`, `154` `acquaintance` (Granovetter weak bridges [21]), `41` `friend`, `70` `close_friend`, `4` emergent `courting` couples (for instance, `Nemesio de Recolectores ↔ Saturnina` with `affinity = 0.60, trust = 0.75, romantic = 0.56`), and `24` `partner`.

### 6.2 Electoral Nepotism and Political Rivalry (`get_political_social_bias`)

Politics in real societies is never purely ideological: blood ties, close friendships, bitter divorces, and personal rivalries bend votes on identical legislative proposals. [`SocialBondsEngine.get_political_social_bias()`](../../../core/social_bonds_engine.py#L303-L333) injects an additive, auditable social bias $\Delta_{\text{soc}}(v, p) \in [-0.55,\; +0.45]$ into `GovernanceEngine` (Section 3.2):

$$\Delta_{\text{soc}}(v, p) = \text{clip}\!\Big(\delta_{\text{kin}}(v, p) + \delta_{\text{bond}}(v, p),\;\; -0.55,\;\; +0.45\Big)$$

with two orthogonal terms:

$$\delta_{\text{kin}}(v, p) = \begin{cases} +0.28 & \text{if } \text{rel}(v,p) \in \{\texttt{spouse}, \texttt{parent}, \texttt{child}, \texttt{sibling}\} \\ +0.14 & \text{if } \text{rel}(v,p) \in \{\texttt{grandparent}, \texttt{grandchild}, \texttt{uncle\_aunt}, \texttt{nephew\_niece}, \texttt{cousin}, \texttt{in\_law}\} \\ -0.35 & \text{if } \text{rel}(v,p) = \texttt{ex\_spouse} \\ 0.00 & \text{otherwise} \end{cases}$$

$$\delta_{\text{bond}}(v, p) = \begin{cases} -0.32 & \text{if } \text{stage}(v,p) \in \{\texttt{enemy}, \texttt{rival}\} \lor \text{affinity}(v,p) \le -0.30 \\ +0.16 & \text{if } \text{stage}(v,p) \in \{\texttt{close\_friend}, \texttt{partner}\} \land \delta_{\text{kin}} \neq +0.28 \\ 0.00 & \text{otherwise} \end{cases}$$

Our complete sweep measured across `9` relational configurations toward the same proposer (`Gervasio`) spans the exact range **`+0.280` (sibling/spouse/parent)** $\rightarrow$ **`+0.160` (close friend)** $\rightarrow$ **`+0.140` (brother-in-law / in-law)** $\rightarrow$ **`0.000` (unconnected)** $\rightarrow$ **`−0.190` (amicable ex-spouse, `−0.35 + 0.16`)** $\rightarrow$ **`−0.320` (commercial rival)** $\rightarrow$ **`−0.550` (hostile ex-spouse after infidelity, clamped from `−0.35 − 0.32 = −0.67`)**.

### 6.3 Formal *Voyager* Mentorship (`65%`) versus Casual Diffusion (`45%`)

Bridging the individual autonomy of **Article 04** —*Voyager*-style executable skill libraries [14] and *ExpeL*/*Reflexion* verbal rules [15, 16]— with intergenerational cultural transmission, [`establish_mentorship()`](../../../core/social_bonds_engine.py#L188-L227) and [`transfer_mentorship_knowledge()`](../../../core/social_bonds_engine.py#L229-L298) allow a master artisan to pass concrete competencies onto an apprentice:

1. **Cloning `ExecutableSkill` (*Voyager*):** selects a skill not yet possessed by the apprentice, performs a deep clone (`copy.deepcopy`), stamps `source_origin = "Mentoría de <Mentor>"`, and sets initial mastery retention to **`65%`**:

$$M_{\text{apprentice}}^{\text{mentorship}} = \max\!\big(0.25,\;\; 0.65 \cdot M_{\text{mentor}}\big) \quad \text{vs.} \quad M_{\text{listener}}^{\text{casual diffusion}} = \max\!\big(0.20,\;\; 0.45 \cdot M_{\text{mentor}}\big)$$

2. **Transmission of *ExpeL* lessons:** retrieves active reflections tagged `metadata["expel_lesson"] = True` and injects them into the apprentice's reflective memory labeled `[Aprendido de mi mentor ...]`, accelerating adaptation without forcing the apprentice to endure the same physical setback.
3. **Relationship graph:** establishes reciprocal `MENTOR_OF` and `APPRENTICE_OF` edges (`weight = 0.88`, `sentiment = +0.55`), boosting affinity (`+0.22`), trust (`+0.25`), and respect (`+0.35`).

In our paired contrast on the artisan skill **`Hogaza Especiada de Centeno y Miel.`** (*Spiced Rye and Honey Loaf*) mastered by baker `Bruno` ($M = 0.80$):
- His formal apprentice **`Hal`** immediately inherits **`M = 0.52`** (`65%`, provenance `"Mentoría de Bruno"`).
- The casual tavern listener **`Tressa`** (via [`SocialKnowledgeDiffusionEngine`](../../../memory/social_diffusion.py#L36-L273)) picks up the same technique at **`M = 0.36`** (`45%`, provenance `"maestro:Bruno"`), validating a **`+44.4%` relative structural advantage** (`+0.16` mastery points) in favor of the guild institution of mentorship.

**Figure 7** presents all three empirical demonstrations of `SocialBondsEngine`: the `10`-day network expansion, the diverging electoral nepotism gradient, and the *Voyager* mentorship premium.

![5D Social Bonds Network (78 → 603 in 10 Days), Electoral Nepotism Gradient, and Voyager Mentorship (65% vs. 45%)](images/art05_fig07_vinculos_nepotismo_y_mentoria_voyager.svg)

*Figure 7. (A) Organic growth of 5D social bonds from `78` seed edges (`T = 0`) to `603` edges by Day 10 (`960` ticks) across all `205` inhabitants. (B) Diverging gradient of electoral social bias $\Delta_{\text{soc}}$ (`+0.280` down to `−0.550`) for a single proposer. (C) Live transfer of `Bruno`'s Voyager skill (`0.80`) to his apprentice `Hal` (`0.52`, `65%`) compared with casual diffusion to `Tressa` (`0.36`, `45%`).*

---

## 7. Second-Order Theory-of-Mind Secrets (*Sally–Anne*), Scandal, and Rumor Epidemics (Phase 7B)

The fundamental boundary separating a global event log from a psychologically believable society is **epistemic asymmetry**: *who knows what, and what each agent believes another agent knows* [10, 11]. Aethelgard v40 operationalizes this capability by coupling three specialized engines: [`core/theory_of_mind.py`](../../../core/theory_of_mind.py) (`257` lines), [`core/secrets_and_drama_engine.py`](../../../core/secrets_and_drama_engine.py) (`372` lines), and [`core/epidemic_rumors.py`](../../../core/epidemic_rumors.py) (`112` lines).

### 7.1 `TheoryOfMindEngine` and the 5-Phase Cascade of an Extramarital Secret

[`TheoryOfMindEngine`](../../../core/theory_of_mind.py#L41-L257) maintains inside each agent a dictionary of mental models of others (`MentalModelOfOther`, [`L29-L40`](../../../core/theory_of_mind.py#L29-L40)) storing: (a) perceived intent; (b) continuous `suspicion_level` $\in [0, 1]$; (c) list of detected deceptions; and (d) the second-order attributed-belief map `attributed_beliefs[fact_key] = (believed_value, observed_tick)`.

When [`evaluate_false_belief(target, fact_key, actual_current_value)`](../../../core/theory_of_mind.py#L71-L104) compares the last belief `target` observed against the current state of the world, it reproduces the classic **Sally–Anne** false-belief paradigm [11]: for example, in Benchmark `#3`, `Valia` knows that `Bruno` believes the guild chest is still in `tahona_bruno` (last seen at `T-10`) even though its actual location is now `taberna_el_roble`, explicitly predicting his mistaken behavior (`Precision = 1.00`, `Recall = 1.00`, `F1 = 1.00` across dynamic contradictions and false beliefs).

[`SecretsAndDramaEngine`](../../../core/secrets_and_drama_engine.py#L46-L372) translates this mechanism directly into emergent social drama via four causal operations:

1. **Clandestine initiation and false-belief installation ([`start_extramarital_affair()`](../../../core/secrets_and_drama_engine.py#L55-L138)):** when `Gervasio` (married to `Nalia` at `T-10`) begins a secret romance with `Valia` at `T-25`, the secret is instantiated with `status = "hidden"` and `knowers = {Gervasio, Valia}`. Crucially, **nothing whatsoever is written to `Nalia`'s cortex**. Instead, `Gervasio`'s `TheoryOfMindEngine` logs the second-order attributed belief `record_other_belief("Nalia", "fidelidad_gervasio", "fiel", tick=25)`: `Gervasio` **knows that `Nalia` holds a false belief** (`evaluate_false_belief(...)["has_false_belief"] == True`), while `Nalia` keeps her affinity (`+0.35`), PAD pleasure (`+0.75`), and low suspicion (`0.10`) completely intact.
2. **Eyewitness detection via co-location ([`check_secret_witnessing()`](../../../core/secrets_and_drama_engine.py#L140-L186)):** at `T-40`, `Bruno` physically shares the tavern with `Gervasio` and `Valia` during a clandestine meeting. Witnessing the encounter adds `Bruno` to `knowers` (`2 → 3`), shifts the secret to `status = "rumored"`, and writes a private episode into `Bruno`'s cortex —while `Nalia` still remains unaware.
3. **Selective gossip leakage ([`attempt_gossip_leak()`](../../../core/secrets_and_drama_engine.py#L188-L233)):** at `T-45`, `Bruno` confides the secret to `Tressa` (`knowers: 3 → 4`), propagating the fact tagged `provenance = "social_transmission"` while respecting trust and loyalty filters toward the parties involved.
4. **Disclosure to the betrayed spouse, affective-moral collapse, and bi-temporal divorce ([`expose_affair()`](../../../core/secrets_and_drama_engine.py#L235-L346)):** at `T-50`, `Tressa` exposes the betrayal to `Nalia` (`knowers: 4 → 5`, `status = "exposed"`). In a single auditable causal step, a shockwave propagates across **six simultaneous layers**:
   - **`TheoryOfMindEngine`:** `nalia_tom_suspicion` jumps from **`0.10 → 0.95`** (`+0.85`).
   - **`SocialBondsEngine`:** `Nalia ↔ Gervasio` affinity plummets from **`+0.35` (`partner`) $\rightarrow$ `−0.75` (`enemy`)** (`Δ = −1.10`).
   - **PAD Affect [24]:** `Nalia`'s pleasure drops from **`+0.75 → −0.30`** while arousal spikes to its ceiling **`0.55 → 1.00`**.
   - **`MoralLedger`:** a severe grievance is inscribed from **`0.00 → −0.95`**.
   - **`KinshipEngine` + `BiTemporalStore`:** `divorce("Nalia", "Gervasio", "infidelidad expuesta", tick=50)` executes automatically, preserving intact bi-temporal history (**`as_of(15) = ["casado con Gervasio"]`** versus **`as_of(50) = ["divorciado de Gervasio"]`**).
   - **Political fallout in `GovernanceEngine`:** when `Gervasio` proposes `LOWER_TAXES`, his brother `Hal` votes **`YES (+0.742)`** (*"defends artisan margins; family loyalty (brother)"*), whereas his ex-spouse `Nalia` —despite belonging to the exact **same faction** (`gremio_artesanos`)— votes **`NO (−0.428)`** (*"defends artisan margins; ToM distrust toward Gervasio; prior marital breakup; social rivalry (enemy, af=-0.75)"*), opening an electoral divergence of **`Δ = 1.170`** driven purely by emergent drama.

**Diagram 4** captures the full chronological sequence of these events across all seven participating actors and engines:

```mermaid
sequenceDiagram
    participant Ger as "Gervasio (Husband)"
    participant Val as "Valia (Lover)"
    participant Nal as "Nalia (Wife)"
    participant Bru as "Bruno (Witness)"
    participant Tre as "Tressa (Confidante)"
    participant Kin as "Kinship + BiTemporal"
    participant Gov as "GovernanceEngine"

    Note over Ger,Nal: T-10: Nalia + Gervasio Wedding (partner · af +0.35 · susp 0.10)
    Ger->>Kin: marry(Nalia, Gervasio, T-10)
    Kin-->>Nal: BiTemporal: estado_civil = "casado con Gervasio"

    Note over Ger,Val: T-25: Secret affair starts (status = hidden · knowers = 2)
    Ger->>Val: start_extramarital_affair()
    Ger->>Ger: ToM record_other_belief(Nalia, fidelidad, "fiel")
    Note right of Nal: Nalia holds FALSE BELIEF<br/>(susp=0.10 · af=+0.35 · P=+0.75)

    Note over Bru: T-40: Co-location in Tavern
    Bru->>Bru: check_secret_witnessing() -> status = rumored (knowers = 3)
    Bru->>Tre: T-45: attempt_gossip_leak() -> knowers = 4
    Tre->>Nal: T-50: expose_affair() -> status = exposed (knowers = 5)

    Nal->>Nal: ToM susp 0.10->0.95 · Af +0.35->-0.75 (enemy)<br/>PAD P +0.75->-0.30, A->1.00 · MoralLedger -0.95
    Nal->>Kin: divorce(Nalia, Gervasio, "infidelidad expuesta", T-50)
    Kin-->>Nal: as_of(15)="casado" | as_of(50)="divorciado"

    Note over Ger,Gov: T-60: Gervasio proposes LOWER_TAXES in Assembly
    Ger->>Gov: propose_contextual_motion(LOWER_TAXES)
    Gov-->>Ger: Brother Hal: +0.742 YES (family loyalty)
    Gov-->>Nal: Ex-spouse Nalia: -0.428 NO (ToM + divorce + enemy · Delta=1.170)
```

*Diagram 4. Sequence diagram (`sequenceDiagram`) of the full second-order Theory-of-Mind secret cascade, eyewitness co-location, gossip leakage, bi-temporal divorce, and Assembly voting fallout.*

### 7.2 `RumorEpidemicEngine`: PAD Panic Mutation and Skeptical Inoculation

Complementing structured fact diffusion in `SocialKnowledgeDiffusionEngine`, [`core/epidemic_rumors.py`](../../../core/epidemic_rumors.py#L23-L112) models the epidemiological spread of informal rumors in the tradition of SIR contagion processes [23], enriched with affective distortion governed by the sender's **PAD** state [24] and cognitive resistance by the receiver:

1. **Panic-induced emotional mutation ([`transmit_rumor()`](../../../core/epidemic_rumors.py#L44-L112)):** if the sender is in panic ($\text{arousal} > 0.65 \land \text{pleasure} < -0.20$), the rumor mutates during transmission by appending the catastrophic clause `"¡Podríamos perderlo todo antes del mediodía!"` (*"We could lose everything before noon!"*) and amplifying its danger bias by `danger_bias = min(1.0, danger_bias + 0.25)`.
2. **Skeptical inoculation from distrust (`trust < 0.30`):** if the receiver's affective trust toward the sender falls below `0.30`, the receiver **rejects the rumor** (`accepted = False`, `skepticism_applied = True`), halting contagion without polluting their cortex.

In our controlled trace on the seed rumor *"Strange collapses were heard in the northern gallery of Grey Crag."* (*"Se escucharon derrumbes extraños en la galería norte de Peña Gris."*, `danger_bias = 0.20`):
- **Hop 1 (`Valia` in panic [$P = -0.45, A = 1.00$] $\rightarrow$ `Bruno`):** the rumor mutates by appending the catastrophic alarm, `danger_bias` jumps from **`0.20 → 0.45`**, and `Bruno` accepts it (`hops = 1`, `accepted = True`).
- **Hop 2 (`Bruno` $\rightarrow$ skeptical `Marta` with `trust = 0.25 < 0.30`):** `Marta` triggers the skepticism filter (`accepted = False`, `skepticism_applied = True`), stopping the informational outbreak dead in its tracks.

**Figure 8** combines the five-milestone quantitative trajectory of `Nalia`'s four internal state variables with the empirical flow of the rumor epidemic and skeptical cutoff.

![Second-Order Theory-of-Mind Secret Cascade (Nalia–Gervasio–Valia) and Rumor Epidemic with Skepticism Filter](images/art05_fig08_secretos_tom_2orden_y_epidemia_rumores.svg)

*Figure 8. (Top) Simultaneous evolution of `Nalia`'s `ToM` suspicion (`0.10 → 0.95`), affinity (`+0.35 → −0.75`), PAD pleasure (`+0.75 → −0.30`), and `MoralLedger` (`0.00 → −0.95`) across the `5` milestones of the secret cascade (`T-10` to `T-50`), preserving her false belief intact throughout `T-25..T-45`. (Bottom) Empirical flow of `RumorEpidemicEngine`: PAD panic amplification by `Valia` (`danger_bias 0.20 → 0.45`) and skeptical cutoff at `Marta` (`trust = 0.25 < 0.30`).*

---

## 8. Community Health and Regional Justice (Phase 8A)

Phase 8 completes the institutional architecture by closing two material dimensions without which a community lacks both a social safety net and the rule of law: **solidarity healthcare** and **proportional law enforcement**, both implemented in [`core/health_justice_engine.py`](../../../core/health_justice_engine.py) (`557` lines).

### 8.1 Healthcare Network: `6` Healers/Apothecaries, `3` Ailments, Energy Drain, and `0.0 MP` Solidarity Care

The engine automatically identifies via [`is_healer()`](../../../core/health_justice_engine.py#L116-L119) the **`6` healers and apothecaries** in the `205`-inhabitant census (`Elena`, `Maeve`, `Beltrán`, `Yvaine`, `Silvano`, `Clemencia`) and models `3` clinical conditions specified in [`AILMENT_SPECS`](../../../core/health_justice_engine.py#L22-L50):

| Ailment (`ailment_type`) | Clinical Name | Severity | Natural Duration | Drain Every `8` Ticks | Remedy | Base Fee | Contagious? |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: | :---: |
| `fiebre_estacional` | Valley Seasonal Fever | `0.60` | `192` ticks (`2.0` days) | `−0.030` energy | Willow & Thyme Infusion | `6.0 MP` | **Yes** |
| `agotamiento_temporal` | Storm Exhaustion | `0.45` | `120` ticks (`1.25` days) | `−0.025` energy | Restorative Root Broth | `5.0 MP` | No |
| `catarro_humedo` | Mist Cold | `0.35` | `144` ticks (`1.5` days) | `−0.015` energy | Balsamic Juniper Ointment | `4.0 MP` | **Yes** |

*Table 7. Physiological, economic, and epidemiological parameters of the three ailments in [`core/health_justice_engine.py#L22-L50`](../../../core/health_justice_engine.py#L22-L50).*

Upon contracting an illness via [`infect_npc()`](../../../core/health_justice_engine.py#L143-L195), the patient suffers an immediate initial energy drop (`−0.20`, e.g., `0.85 → 0.65`), receives a bi-temporal fact `estado_salud = "enfermo: ..."` (*ill*), and —for as long as they remain untreated— [`tick_health_and_justice()`](../../../core/health_justice_engine.py#L407-L514) drains energy every `8` ticks (`cur_tick % 8 == 0`) down to a physiological safety floor (`0.08`) that prevents arbitrary death from common fevers. Whenever simultaneous active cases reach **`≥ 3`**, the engine automatically emits a **community health-outbreak attractor `attr_brote_salud`** in `NarrativeFieldManager` (empirically verified: `outbreak_attractor_spawned = True`), alerting the populace.

When an apothecary executes [`treat_patient()`](../../../core/health_justice_engine.py#L197-L277), she enforces a **social-justice pricing rule**:

$$\text{Fee}(h, p, a) = \begin{cases} 0.0\text{ MP} \;\;(\text{solidarity care}) & \text{if } \text{family}(h, p) \lor \text{silver}(p) < c_a + 1.0 \\ c_a \text{ MP} \;+\; \tau_{\text{tax}}\,c_a \text{ (to Treasury)} & \text{if solvent patient} \end{cases}$$

Treatment immediately cures the ailment, restores `+0.35` energy (capped at `1.00`), updates the bi-temporal fact to `estado_salud = "sano"` (*healthy*), logs a favor in the patient's `MoralLedger` (`+0.45` if paid or `+0.65` if solidarity care was rendered free of charge), and reinforces the 5D edge in `SocialBondsEngine`. In our paired validation on `fiebre_estacional` triggered at `T-10` (`energy = 0.65`):
- **`Valia` (solvent, healed by `Elena` at `T-42`):** after draining `0.65 → 0.53`, rebounds instantaneously to **`0.88`**, pays **`6.0 MP`** + **`0.48 MP`** tax (`8%`) to the Treasury, and returns to `estado_salud = "sano"`.
- **`Bruno` (untreated control):** keeps draining `−0.03` every `8` ticks until bottoming out at the **`0.08`** prostration floor by `T-160`, remaining incapacitated until natural remission at **`T-202`** (`192` ticks post-infection).
- **`Tressa` (insolvent with `4.0 MP`, `catarro_humedo`):** receives the *Balsamic Juniper Ointment* from `Elena` at **`0.0 MP` (`tax = 0.0 MP`)** under community solidarity.

### 8.2 Regional Justice: `18` Guards, `3` Crime Categories, Treasury Fine Collection, and Insolvency Detention

Using [`is_guard()`](../../../core/health_justice_engine.py#L121-L125), the system identifies the **`18` regional guards and patrol officers** in the census (`Belisario`, `Roderick`, `Selene`, `Bjorn`, `Amadeo`, `Fulgencio`, `Alba`, `Faustino`, `Marina`, `Baudilio`, among others) responsible for investigating and sanctioning the `3` crime categories defined in [`CRIME_SPECS`](../../../core/health_justice_engine.py#L52-L73):

| Crime Category (`crime_type`) | Legal Designation | Nominal Fine (`MP`) | Detention if Insolvent | Severity | Evaluated Empirical Case (`Belisario`) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `fraude_comercial` | Commercial Fraud & Counterfeit Coin | `22.0` | `96` ticks (`1.0` day) | `0.80` | `Julian` (`80→58 MP`): pays **`22.0 MP`**, `0` ticks detention |
| `altercado_rivalidad` | Public Brawl over Rivalry | `12.0` | `48` ticks (`0.5` days) | `0.55` | `Garret` (`40→28 MP`): pays **`12.0 MP`**, `0` ticks detention |
| `hurto_desesperado` | Petty Theft from Need | `10.0` | `48` ticks (`0.5` days) | `0.45` | `Hal` (`5→2 MP`, insolvent): pays **`3.0 MP`** + **`48` ticks** detention |

*Table 8. Regional sanction code in [`core/health_justice_engine.py#L52-L73`](../../../core/health_justice_engine.py#L52-L73) and empirical traces of the three cases enforced by Sergeant `Belisario`.*

The enforcement logic in [`investigate_and_enforce()`](../../../core/health_justice_engine.py#L316-L405) preserves a `2.0 MP` subsistence floor for insolvent offenders and guarantees strict proportionality:

$$\text{FineCollected}(o, k) = \min\!\Big(F_k,\;\; \max\!\big(0,\; \text{silver}(o) - 2.0\big)\Big)$$

Whenever $\text{FineCollected}(o, k) < F_k$, temporary preventive detention is triggered for $D_k$ ticks (`detained_until[o] = tick + D_k`, queryable via [`is_detained()`](../../../core/health_justice_engine.py#L137-L141) to restrict movement). Every collected coin flows directly into the **Communal Treasury** (`governance.treasury_silver += fine_collected`, rising from **`120.0 → 142.0 → 154.0 → 157.0 MP`**, a net revenue gain of **`+37.0 MP`** across the three cases), elevates the guard's `ToM` suspicion of the offender to **`0.55`**, and inscribes a permanent bi-temporal **`antecedente_penal`** (criminal record) fact that survives `SQLite` restarts.

**Diagram 5** and **Figure 9** synthesize the dual institutional health-and-justice loop together with its empirical trajectories.

```mermaid
flowchart LR
    subgraph SALUD ["Health Pillar (6 Healers / Apothecaries)"]
        INF["Contagion / Storm<br/>infect_npc() · -0.20 energy"] --> DRN["Drain every 8 ticks<br/>down to 0.08 floor"]
        DRN --> BROTE{"Ill citizens >= 3?"}
        BROTE -- "Yes" --> ATT["Spawn attr_brote_salud<br/>in NarrativeField"]
        DRN --> TRT["treat_patient()"]
        TRT --> SOL{"Solvent and<br/>non-relative?"}
        SOL -- "Yes" --> FEE["Charge 4-6 MP + tax<br/>to Communal Treasury"]
        SOL -- "No" --> FREE["Solidarity care 0.0 MP<br/>MoralLedger +0.65"]
        FEE --> CURE["Energy +0.35 · estado_salud='sano'<br/>BiTemporal + SQLite"]
        FREE --> CURE
    end

    subgraph JUSTICIA ["Justice Pillar (18 Regional Guards)"]
        REP["Report / Detection<br/>report_crime()"] --> ENF["investigate_and_enforce()"]
        ENF --> PAY{"silver - 2 MP >= fine?"}
        PAY -- "Yes (solvent)" --> FINE["Full fine 10-22 MP<br/>to Treasury · 0t detention"]
        PAY -- "No (insolvent)" --> DET["Partial fine (2 MP floor)<br/>+ Detention 48-96 ticks"]
        FINE --> REC["ToM susp = 0.55<br/>bi-temporal antecedente_penal"]
        DET --> REC
    end
```

*Diagram 5. Dual workflow (`flowchart LR`) of the Community Health and Regional Justice subsystems in [`core/health_justice_engine.py`](../../../core/health_justice_engine.py), both feeding back into `GovernanceEngine`'s Communal Treasury and the bi-temporal store.*

![Community Health (Energy Drain vs. Healing Curve) and Regional Justice (Treasury Fines and Detention)](images/art05_fig09_salud_boticarias_y_justicia_guardia.svg)

*Figure 9. (Left) Longitudinal energy comparison under `fiebre_estacional` between `Valia` (healed by `Elena` at `T-42`, rebound `0.53 → 0.88`) and `Bruno` (untreated, draining to `0.08` until natural remission at `T-202`), plus `0.0 MP` solidarity care for `Tressa` and the outbreak attractor. (Right) Cumulative Treasury fine revenue (`120.0 → 157.0 MP`, `+37.0 MP`) and detention outcomes across the three offenses processed by `Belisario`.*

### 8.3 Transactional `SQLite` (`WAL`) Persistence and Post-Restart Institutional Consistency

An emergent society whose decrees, newborn children, divorces, mentorships, moral debts, or criminal records vanish upon process restart holds no experimental value. Accordingly, [`SQLiteStateStore`](../../../memory/persistence.py#L34-L270) (invoked from [`WorldServer.save_state()` / `load_state()`](../../../core/world_server.py#L521-L531)) operates in **`PRAGMA journal_mode=WAL`** with referential integrity (`PRAGMA foreign_keys=ON`, [`memory/persistence.py#L45-L57`](../../../memory/persistence.py#L45-L57)) and commits **in a single atomic transaction** every societal engine alongside the 6-modal cortex of each hydrated agent:

- **`world_state` keys (`memory/persistence.py#L209-L235`):** `governance_state` (factions, taxes, Treasury, bi-temporal `policy_history`, and `boycotted_entities`), `agency_toolbox_state` (active and settled loans), `kinship_state` (`PARENT_OF` graph, `MarriageRecord`, `PregnancyRecord`, `dynamic_npcs`, and deceased records), `social_bonds_state` (5D bonds and mentorships), `secrets_drama_state` (secrets, `knowers`, and affairs), `health_justice_state` (ailments, `detained_until`, and crime incidents), `agent_institutions` (contracts and `MoralLedger`), and `city_market`.
- **Relational agent tables (`memory/persistence.py#L69-L160`, `L256-L267`):** `agents` (including 1st- and 2nd-order `ToM` mental models `attributed_world_beliefs` and `second_order_beliefs`), `core_memory_blocks`, `cortex_memories`, `bitemporal_facts`, `entity_relations`, `procedural_skills`, and `archival_documents`.

Exact survival of this entire state after shutting down and fully re-instantiating `WorldServer` from disk is mandatorily verified in Benchmarks **`#16`**, **`#17`**, and **`#19`** (Section 9).

---

## 9. Comprehensive Empirical Verification: Scoreboard of `8/8` Emergent Society & ToM Benchmarks

Every mechanism formalized in Sections 2–8 is not a theoretical design document: it is guarded by **`8` automated reproducible benchmarks** in [`experiments/benchmarks/society_benchmarks.py`](../../../experiments/benchmarks/society_benchmarks.py) (alongside `#3` and `#8` from the cognitive–social suite) and by the full **`67/67` `pytest` test suite**. **Table 9** and **Figure 10** report the live verified verdicts on Aethelgard v40.

| # | Benchmark Identifier | Audited Subsystems | Key Live Verified Metrics | Verdict |
| :-: | :--- | :--- | :--- | :-: |
| `#3` | `ToM_Dynamic_Contradiction_And_FalseBelief` | `TheoryOfMindEngine` (1st & 2nd order) | `TP=4, FP=0, TN=4, FN=0` · **`Precision = 1.00`**, **`Recall = 1.00`**, **`F1 = 1.00`** · *Sally–Anne* `Bruno` (`tahona_bruno` vs. `taberna_el_roble`) | **PASS** |
| `#8` | `LivingWorld_Fraud_Distrust_And_Guild_Rumor` | `SocialReputationEngine` + `SocialKnowledgeDiffusionEngine` | Victim `Valia` blocks in **`0` tok** · Rumor reaches `Bruno`: **`SUSPICIOUS` (`−0.467`)**, `ToM = 0.35`, surcharge **`+30%`** | **PASS** |
| `#15` | `Phase6A_Climate_Market_Bilateral_Trade_Contracts_Loans_Build` | `CityResourceMarket` + `NPCAgencyToolbox` + `MoralLedger` | Flour **`15.0 → 44.56 → 25.02 MP`** post-subsidy · `attr_escasez_climatica` · taxed trade + `TRADES_WITH` · contract fulfilled · loan default in `MoralLedger` · build funded | **PASS** |
| `#16` | `Phase6B_Emergent_Assembly_BiTemporal_Laws_Boycott_SQLite` | `GovernanceEngine` + `BiTemporalStore` + `SQLite` | `205` NPCs in `4` factions · tax `8% → 4%` (`as_of` verified) · `ley_vigente` + attractor · `GUILD_BOYCOTT` blocks `Kaelen` (unharmed) · intact `SQLite` reload | **PASS** |
| `#17` | `Phase7A_Kinship_Marriage_Birth_Growth_Mentorship_SQLite` | `KinshipEngine` + `SocialBondsEngine` + `SkillLibrary` + `SQLite` | `12` relations in Thorne Family · consanguinity block `Jarek+Nalia` · marriage `Nalia+Gervasio` · dynamic birth **`Brisa`** (`205→206`, `cousin` of `Aurelia`, `grandchild` of `Ronald`) · growth to `aprendiz` · mentorship `Bruno→Hal` · `SQLite` | **PASS** |
| `#18` | `Phase7B_Extramarital_ToM_FalseBelief_Divorce_Nepotism_Inheritance` | `SecretsAndDramaEngine` + `ToM` + `GovernanceEngine` + `KinshipEngine` | False belief prior to exposure · witness `Bruno` · gossip + `as_of` divorce · political bias **`Hal +0.742 YES`** vs. **`Nalia −0.428 NO`** · estate **`Ronald 120 MP`** | **PASS** |
| `#19` | `Phase8A_Health_Healer_And_Justice_Guard_SQLite` | `HealthAndJusticeEngine` + `GovernanceEngine` + `SQLite` | `Valia` ill $\rightarrow$ `Elena` cures (`sano`, `MoralLedger > 0`) · `Hal` (`5 MP`) `hurto_desesperado` $\rightarrow$ `Belisario` collects **`3.0 MP`** to Treasury + **`48t`** detention + bi-temporal `antecedente_penal` + `SQLite` | **PASS** |
| `#20` | `Phase8B_DecoupledCortex_v40_vs_FullHistory_Baseline` | Decoupled Cortex v40 vs. `4K` Full-History (`14` days) | **v40: `12/12` (`100%`)** at **`478.8` tok/query** (`p95 = 1,800 ms`) vs. **`4K` Baseline: `3/12` (`25%`, `67` truncated entries)** · Unbounded baseline: **`8,238.1` tok** $\rightarrow$ **`94.2%` token savings** | **PASS** |

*Table 9. Complete summary of the `8` benchmarks for emergent society, Theory of Mind, and longitudinal scalability (`8/8 PASS = 100%`, exact data in `scratch/art05_empirical_data.json`).*

![Comprehensive Scoreboard of 8/8 Emergent Society Benchmarks and Longitudinal Comparison v40 vs. Full-History 4K](images/art05_fig10_scoreboard_8_benchmarks_sociedad_emergente.svg)

*Figure 10. (Left) Verification scoreboard of all `8` institutional and Theory-of-Mind benchmarks (`8/8 PASS`). (Right) Longitudinal `14`-day evidence from Benchmark `#20`: recall accuracy on social/legal/family events (`100%` for Aethelgard v40 vs. `25%` for a `4K` sliding window) and **`94.2%`** token savings versus untruncated full history (`478.8` vs. `8,238.1` tokens).*

The result of **Benchmark `#20`** ([`experiments/benchmarks/society_benchmarks.py#L551-L580`](../../../experiments/benchmarks/society_benchmarks.py#L551-L580)) is particularly telling: in an active society generating trades, rumors, laws, weddings, births, divorces, medical treatments, and fines across `14` simulated days, an architecture that merely concatenates event history into a `4,096`-token context window truncates **`67` historical entries** and collapses to **`25%` accuracy (`3/12`)**; preserving the entire history untruncated demands **`8,238.1` tokens** per turn (unbounded linear growth). By contrast, Aethelgard v40's decoupled cortex sustains **`12/12` (`100%`)** using just **`478.8` average tokens** (**`94.2%`** less context), confirming at the societal scale what *Zep/Graphiti* [25], *Letta/MemGPT* [27], *Mem0* [28], *A-MEM* [29], *HippoRAG 2* [30], and *LongMemEval* [31] have established for conversational memory.

---

## 10. Comparison with the State of the Art and Honest Limitations

### 10.1 Positioning Against Reference Social Simulators

**Table 10** positions Aethelgard v40's social architecture alongside seven landmarks in artificial life, interactive social drama, and LLM-driven agent societies:

| Architectural Dimension | *Sugarscape* [6] | *Comme il Faut* [12] / *Talk of the Town* [13] | *Generative Agents* [4] | *Concordia* [5] | *Project Sid* [2] / *AgentSociety* [3] | **Aethelgard v40 (This Work)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Simulated population scale** | Hundreds (rules) | Tens–hundreds (symb.) | `25` agents | Dozens (GM) | `100–10,000` (cloud) | **`205` base (`260` cap, local CPU)** |
| **Weather $\rightarrow$ Topology $\rightarrow$ Elastic market** | Simple spatial | No | No | GM-mediated | Partial / macro | **Yes (`30` passes, `15%` caravans, 5+ goods)** |
| **Governance + Treasury + `as_of` laws** | No | No | Informal election | GM rules | LLM taxes/laws | **Yes (`4` factions, `6` motions, `as_of` SQLite)** |
| **5-tier reputation + Diffusion + Credit** | No | Belief networks | Text diffusion | GM-mediated | Emergent text | **Yes (`<0.05 ms`, `0.40` factor, `0%` vs `10%`)** |
| **3G genealogy + Anti-consanguinity + Inheritance** | Basic reproduction | **Yes** (very strong) | No | No | No / macro demography | **Yes (`12` rel., `8` block codes, `lab/realistic`)** |
| **Second-order ToM secrets (*Sally–Anne*)** | No | 1st-order beliefs | Not explicit | Not explicit | Not explicit | **Yes (`SecretsAndDrama` + `ToM` + divorce + vote)** |
| **Solidarity health + Revenue-raising justice** | Metabolism | No | No | GM-mediated | Policing/macro | **Yes (`6` healers `0 MP` solid., `18` guards)** |
| **LLM cost per social simulation tick** | `0` | `0` | High (*LLM/step*) | High (*GM/step*) | Very high (cloud API) | **`0` tok/tick** (LLM reserved for dialogue/narrative) |

*Table 10. Structural comparison between Aethelgard v40 and seven landmark architectures across computational social science and LLM-based NPC simulation.*

### 10.2 Honest Limitations and Identified Technical Debt

Rigorous scientific evaluation requires documenting the current boundaries uncovered during our source-code audit of Phases 6–8:

1. **Structural supermajority of `gremio_artesanos` (`72.2%`) in full-census ballots:** across all `205` NPCs, `148` belong to the Artisan Guild versus `27` in the Mercantile Chamber, `18` in the Guard, and `12` in the Scholarly Circle. Were an assembly to poll `100%` of the population rather than a **focal or parliamentary representative quorum**, artisans would systematically dominate fiscal votes such as `LOWER_TAXES` or `SOLIDARITY_PRICE_CAP`. A natural extension is weighted district/guild representation or a bicameral Regional Senate.
2. **Inheritance currently restricted to silver liquidity (`estate_silver`):** [`_process_natural_passing()`](../../../core/kinship_engine.py#L797-L863) divides Silver Coins equitably among spouse and children, but does not yet transfer legal title to shops, workshops, or physical commodity inventories, nor does it support unequal wills across heirs. Moreover, when an heirless citizen passes away (such as `Yvaine`, `96.0 MP` and `heirs = []` in the `3`-year demographic run), that estate does not yet escheat automatically to the Communal Treasury as *bona vacantia*.
3. **Two partially parallel diffusion engines:** [`SocialKnowledgeDiffusionEngine`](../../../memory/social_diffusion.py) (which propagates bi-temporal facts, skills, and trade alerts with `0.40` provenance) and [`RumorEpidemicEngine`](../../../core/epidemic_rumors.py) (which models PAD emotional exaggeration and skeptical rejection on free-form rumors) currently coexist side by side. Unifying them under a single provenance-signed epidemic graph with hop attenuation would further enrich collective behavior.
4. **Autonomous health and justice cadence scoped to hydrated agents:** [`tick_health_and_justice()`](../../../core/health_justice_engine.py#L407-L514) executes periodic sweeps every `48` ticks across hydrated agents (`active_agents`) and their rooms; extending lightweight epidemiological (`SIR`) propagation to Tier 2/Tier 3 `CogLOD` NPCs will allow full region-wide seasonal waves while keeping within the `7.51 ms/tick` budget.
5. **Purely symbolic legislative voting without multi-agent rhetorical debate:** voting in `GovernanceEngine` is `100%` auditable, fast, and hallucination-free, yet does not yet include a preceding Tier 1 LLM rhetorical persuasion round in which faction leaders negotiate amendments before casting their ballots.

---

## 11. Conclusions and Roadmap Toward Article 06

This fifth article has demonstrated that it is possible to build a **multi-layered, persistent, auditable emergent society of `205` inhabitants on local hardware** without compromising either institutional rigor or execution speed. By causally coupling:
- **Weather, `30` topographic passes, and `CityResourceMarket`** (producing genuine stockouts, scarcity elasticity up to `3.50×`, and a quantified `−29.7%` reduction in peak inflation via subsidies and a `2.0×` price cap),
- **Governance across `4` factions and `6` motions** with a live Treasury, binding guild embargoes, and bi-temporal `as_of` law history,
- **5-tier reputation in `<0.05 ms`**, guild diffusion with `0.40` epistemic attenuation, and kinship-differentiated credit (`0%` vs. `+10%`),
- **3G inferential genealogy**, an `8`-code anti-consanguinity firewall, living demography (`lab`/`realistic`), a 5D affective network (`78 → 603` bonds in `10` days), electoral nepotism, and *Voyager* mentorship (`65%` vs. `45%`),
- **Second-order Theory-of-Mind secrets (*Sally–Anne*)**, bi-temporal divorce, and emotional rumor epidemics with skeptical inoculation,
- **Solidarity community healthcare (`6` apothecaries)** and **revenue-raising regional justice (`18` guards)**,

Aethelgard v40 achieves **`8/8` (`100%`) across all societal and ToM benchmarks**, **`67/67` on the `pytest` suite**, and **`100%` longitudinal recall at `14` days with `94.2%` token savings** over full-history baselines. Every piece of institutional state survives process restarts intact in `SQLite` and directly feeds the memory each NPC recalls when conversing with the player.

In **[Article 06 (Series Finale)](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)** —*Comprehensive 91-Day Experimental Evaluation, 20-Benchmark Scientific Suite, Paired 90-Day Local-LLM Simulations (`Gemma 4 E2B` + `LFM3 1.7B`), CPU/RAM/SQLite Profiling, and Reproducibility*— we integrate the full **`20`-benchmark** battery, paired LLM-versus-heuristic results over `90` simulated days (`8,640` ticks), the web observatory analysis, and an open roadmap of future research directions, further complemented by the micro-sociological case study of [*The Rose Salon* (`6/6`)](salon_de_las_rosas/README.md).

---

## 12. References

[1] Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press.

[2] Altera.AL, Yang, R., et al. (2024). *Project Sid: Many-agent simulations toward AI civilization*. arXiv:2411.00114.

[3] Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025). *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691.

[4] Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023. arXiv:2304.03442.

[5] Vezhnevets, A. S., Agapiou, J. P., Aharon, A., Ziv, R., Matyas, J., Duéñez-Guzmán, E. A., Cunningham, W. A., Osindero, S., Karmon, D., & Leibo, J. Z. (2023). *Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space using Concordia*. Google DeepMind. arXiv:2312.03664.

[6] Epstein, J. M., & Axtell, R. (1996). *Growing Artificial Societies: Social Science from the Bottom Up*. Brookings Institution Press / MIT Press.

[7] Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.

[8] Downs, A. (1957). *An Economic Theory of Democracy*. Harper & Row.

[9] Schelling, T. C. (1978). *Micromotives and Macrobehavior*. W. W. Norton & Company.

[10] Premack, D., & Woodruff, G. (1978). *Does the chimpanzee have a theory of mind?* Behavioral and Brain Sciences, 1(4), 515–526.

[11] Wimmer, H., & Perner, J. (1983). *Beliefs about beliefs: Representation and constraining function of wrong beliefs in young children's understanding of deception*. Cognition, 13(1), 103–128.

[12] McCoy, J., Treanor, M., Samuel, B., Reed, A. A., Mateas, M., & Wardrip-Fruin, N. (2014). *Social Story Worlds with Comme il Faut*. IEEE Transactions on Computational Intelligence and AI in Games, 6(2), 97–112.

[13] Ryan, J., Mateas, M., & Wardrip-Fruin, N. (2016). *Characters Who Speak Their Minds: Dialogue Generation in Talk of the Town*. Proceedings of AAAI AIIDE 2016.

[14] Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.

[15] Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024). *ExpeL: LLM Agents Are Experiential Learners*. Proceedings of AAAI 2024. arXiv:2308.10144.

[16] Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. Advances in NeurIPS 2023. arXiv:2303.11366.

[17] Wang, Z., Chiu, Y. Y., & Chiu, Y. C. (2023). *Humanoid Agents: Platform for Simulating Human-like Generative Agents*. Proceedings of EMNLP 2023. arXiv:2310.05418.

[18] Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2024). *Cognitive Architectures for Language Agents (CoALA)*. Transactions on Machine Learning Research (TMLR). arXiv:2309.02427.

[19] Kaiya, Z., Naim, M., Kondic, J., Cortes, M., Ge, J., Luo, S., Yang, G. R., & Ahn, A. (2023). *Lyfe Agents: Generative agents for low-cost real-time social interactions*. arXiv:2310.02172.

[20] Molino, A., et al. (2026). *GARP: Real-Time Generative Agents on Local Hardware in a Game Engine*. arXiv:2611.11064. https://arxiv.org/abs/2611.11064

[21] Granovetter, M. S. (1973). *The Strength of Weak Ties*. American Journal of Sociology, 78(6), 1360–1380.

[22] Dunbar, R. I. M. (1998). *The social brain hypothesis*. Evolutionary Anthropology, 6(5), 178–190.

[23] Kermack, W. O., & McKendrick, A. G. (1927). *A contribution to the mathematical theory of epidemics*. Proceedings of the Royal Society of London A, 115(772), 700–721.

[24] Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. MIT Press.

[25] Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., & Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory (Graphiti)*. arXiv:2501.13956.

[26] Bhardwaj, A., et al. (2026). *SuperLocalMemory 4.0: The Governed Memory Operating System for AI Agents Unifying Information-Geometric Retrieval, a Self-Organizing Learning Brain, Bi-Temporal Recall, Verifiable Transactions, and Multi-Tenant Governance in One Local-First Control Plane*. arXiv:2608.08253v1. https://arxiv.org/abs/2608.08253v1

[27] Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). *MemGPT: Towards LLMs as Operating Systems (Letta)*. arXiv:2310.08560.

[28] Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. arXiv:2504.19413.

[29] Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. arXiv:2502.12110.

[30] Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)*. arXiv:2502.14802.

[31] Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*. Proceedings of ICLR 2025. arXiv:2410.10813.

[32] Park, J. S., Zou, C. Q., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., Willer, R., Liang, P., & Bernstein, M. S. (2024). *Generative Agent Simulations of 1,000 People*. arXiv:2411.10109.

[33] Maharana, A., Lee, D.-H., Tulyakov, S., Bansal, M., Barbieri, F., & Fang, Y. (2024). *Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo)*. Proceedings of ACL 2024. arXiv:2402.17753.

[34] Mian, M., et al. (2026). *LLM-Based NPCs in Video Games: A Systematic Mapping Study*. arXiv:2611.05427. https://arxiv.org/abs/2611.05427

[35] Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). *Large Language Models and Games: A Survey and Roadmap*. IEEE Transactions on Games. arXiv:2402.18659.

[36] Vectorize / Hindsight (2026). *Introducing Hindsight Models: Memory 2.5x Cheaper and 2x Faster, with Better Answers*. https://hindsight.vectorize.io/blog/2026/11/03/hindsight-models

---

> ⬅️ [Back to main README](../../../README.en.md) · 📚 [Article Series Index](README.md) · ◀️ [Article 04: D2A Autonomy, Utility GOAP + HTN, ExpeL, Dreaming & CogLOD](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · ▶️ [Article 06: 91-Day Evaluation, 20 Benchmarks, Profiling & Reproducibility](06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md)
