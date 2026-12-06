# Article 03 — Sub-Millisecond Judgments (`FastDecisionGate`), System 1 / System 2 Dual Architecture, and Local Dual-LLM Routing (`Gemma 4 E2B` + `LFM3 1.7B`)

> ⬅️ [Back to main README](../../../README.en.md) · 📚 [Series Index](README.md) · ◀️ [Article 02: 6-Modal Cortex, Bi-Temporal Store & RRF](02_cortex_6modal_bitemporal_core_memory_rrf.md) · ▶️ [Article 04: D2A Autonomy, GOAP, HTN, Dreaming & CogLOD](04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · [🇩🇪 Deutsch](../de/03_fast_decision_gating_sistema12_enrutador_dual_llm.md)
>
> **Series:** NPC Cognitive Lab — Comprehensive Scientific Documentation (Article 03 of 06)  
> **Audited modules:** [`core/decision_gating.py`](../../../core/decision_gating.py), [`core/system1_reactive.py`](../../../core/system1_reactive.py), [`core/system2_deliberative.py`](../../../core/system2_deliberative.py), [`core/conversational_arbiter.py`](../../../core/conversational_arbiter.py), [`core/llm_client.py`](../../../core/llm_client.py), [`core/services/chat_service.py`](../../../core/services/chat_service.py)  
> **Reproducible empirical data:** [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py) · [Run 1 Pre-Optimization](../../../data/seasonal_llm_vs_heuristic_report.json) · [Run 2 Post-Optimization](../../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json) · Benchmark `#4` **PASS** (`p50 = 0.045 ms`, `p95 = 0.190 ms`) · `pytest` Suite: **`67/67` PASS**

![Editorial cover: System 1 FastDecisionGate optical gate and Local Dual-LLM Router](../images/art03_portada_gating_dual_router.png)

---

## Abstract

Having a decoupled memory cortex solves long-term amnesia, yet by itself it is not enough to sustain fluid conversations and multi-agent simulations on consumer hardware. Whenever a game or social testbed invokes a local Large Language Model (LLM) for every routine request—checking a price, executing a learned recipe, blacklisting a fraudster, or rejecting an insult—three immediate pathologies emerge: unacceptable latency, massive token waste, and causal hallucination risk.

This third article thoroughly documents the decision boundary and local inference infrastructure of **NPC Cognitive Lab (Aethelgard v40)**, built on four pillars: (1) the **Conversational Arbiter** ([`ConversationalArbiter`](../../../core/conversational_arbiter.py)) with *Target Lock* and anti-*chorus-effect* initiative control; (2) the deterministic System 1 gate ([`FastDecisionGate`](../../../core/decision_gating.py) + [`System1Reactive`](../../../core/system1_reactive.py)), capable of issuing six causal verdicts at **`p50 = 0.045 ms`** and **`p95 = 0.190 ms`** using **`0 tokens`** (`100%` routing accuracy on Benchmark `#4`); (3) the **5-phase lock-free HTTP pipeline** ([`chat_service.py`](../../../core/services/chat_service.py)) that releases `state_lock` during network I/O and triggers a 0-token *bypass* for the secondary commentator after a gate hit; and (4) the **Local Dual-LLM Router** ([`LMBionicClient`](../../../core/llm_client.py)) featuring an anti-thrashing probe over `/api/v0/models`, automatic dispatch across 15 task types between a primary model (`google/gemma-4-e2b`) and a fast model (`lfm3-1.7b`), explicit `reasoning_effort="none"` control for modern *thinking* models, and FACS stage-direction sanitization.

To rigorously validate the architecture on real hardware, we executed **two complete paired runs spanning a full season (90 days = `8,640` ticks, `205 → 211` NPCs, `seed=42`)** comparing **No Local LLM (Heuristic)** against **Local Dual Router (`Gemma 4 E2B` + `LFM3 1.7B`)** before (**Run 1**) and after (**Run 2**) telemetry-guided optimizations. The results show that: (a) setting `reasoning_effort="none"` eliminates `reasoning_content` exhaustion and accelerates probe latency **`10.0×`** on `Gemma 4 E2B` (`53.87 → 5.42 s`) and **`7.6×`** on `LFM3 1.7B` (`47.68 → 6.29 s`); (b) the 0-token secondary bypass plus an `80`-token cap accelerated gate-resolved turns by up to **`2,578×`** (`74,259 → 28.8 ms` on Day 15), cut `chat_p95` by **`−46.2%`** (`142.61 → 76.78 s`), eliminated all timeouts (`0` fallbacks across `31` calls in Run 2), and boosted secondary lexical density (`TTR 0.520 → 0.717`); (c) causality and 90-day memory achieve exact **`12/12` parity (100%, `98.9%` token savings)** with or without an LLM, while the Dual Router multiplies lexical richness (`TTR`) by up to **`4.3×`** and inter-night diversity (*Jaccard*) by **`44×`** in `Dreaming`, raising `NPC↔NPC` dialogue uniqueness from `28.6%` to **`100.0%`**; and (d) in the definitive live proof on **Day 90 (`T-8710`)** using live `google/gemma-4-e2b`, **Decoupled Cortex v40** scores **`4/4` (100% PASS, `1,053.5` tok, `9.03 s`)** against the complete collapse of **`0/4` (Total Amnesia, `4,446.2` tok, `46.29 s` cold prefill)** under *Full-History 4K*.

**Keywords:** *Fast Decision Gating, System 1 and System 2, Local Dual-LLM Routing, Anti-Thrashing, Reasoning Models, Lock-Free Concurrency, 90-Day Longitudinal Evaluation, Gemma 4, LFM3.*

---

## 1. Introduction: The Cognitive Bottleneck of *LLM-for-Everything*

In **Article 02**, we demonstrated how `VanguardCognitiveCortex` decouples long-term memory from the context window. However, Mian et al.'s (2026) systematic mapping study of 377 LLM-NPC publications [4], along with reviews by Gallotta et al. [5], *MemoryLake* [7, 8], *GARP* [3], and *Lyfe Agents* [14], highlights an equally critical barrier to bringing generative agents into local production: **operational coupling**.

When every user interaction and world micro-event is routed straight to the same heavy generative model, four severe frictions arise:
1. **Compute waste on deterministic judgments:** checking whether an NPC has flour and a lit hearth to cook a dish, whether an interlocutor is blacklisted for fraud, or whether an intolerable insult was uttered requires zero linguistic creativity; calling a multi-billion-parameter model adds seconds of latency for a binary check solvable in microseconds [2, 7, 12].
2. **Procedural hallucination and moral sycophancy:** without an upstream causal gate, lightweight LLMs (1B–4B) routinely accept impossible requests (promising dishes without ingredients or outside a kitchen) or capitulate to moral coercion and commercial monopoly schemes [11, 12].
3. **Workload asymmetry across cognitive tasks:** a single tavern scene—much like the multi-agent societies studied in *Generative Agents* [9], *Project Sid* [24], and *AgentSociety* [25]—mixes tasks demanding psychological depth (the primary speaker, overnight `Dreaming` synthesis [16], System 2 introspection) with brief or structured tasks (a 1-sentence remark from a secondary commentator, spontaneous `NPC↔NPC` chatter, JSON extraction of an *ExpeL* lesson [18] or a *Reflexion* self-critique [19]). Using a single oversized model ruins latency; using a single tiny model degrades narrative depth [3, 14].
4. **The hidden trap of modern local *thinking* models:** recent 2025–2026 open models (such as *Google Gemma 4*, *Liquid LFM3*, and *Qwen 3.5*) enable internal chains of thought (`reasoning_content`) by default in LM Studio. As we document empirically in Section 4.3, ignoring this behavior causes models to burn all `512` tokens thinking for `~50 seconds` and return `content = ""`.

Aethelgard v40 solves all four challenges by translating Kahneman's dual-process theory of human cognition (fast, automatic **System 1** versus slow, deliberative **System 2**) [1] and *Hindsight Models*' motto *"The LLM writes, the decision model judges"* [2] into a three-tier hybrid architecture: **Deterministic S1 Gate (`< 1 ms`, `0 tok`) → Local Dual Router (`Gemma 4 E2B` + `LFM3 1.7B`) → Cognitive Heuristic Fallback**.

---

## 2. System 1 Architecture: Conversational Arbiter, `System1Reactive`, and `FastDecisionGate`

**Figure 1** traces the full trajectory of a shared-room request from turn arbitration through the sub-millisecond gate and the five-phase lock-free HTTP pipeline.

![FastDecisionGate, Conversational Arbiter, and 5-Phase Lock-Free Pipeline](images/art03_fig01_arquitectura_gating_s1_s2.svg)

*Figure 1. Integration of `ConversationalArbiter`, `FastDecisionGate` (6 verdicts, `p50 = 0.045 ms`, `p95 = 0.190 ms` on Benchmark `#4`), `System1Reactive`, and the 5-phase lock-free HTTP pipeline in `core/services/chat_service.py` with 0-token bypass for the secondary commentator.*

### 2.1. Anti-*Chorus-Effect* Initiative Control (`ConversationalArbiter`)

In a populated room (such as *Taberna El Roble*, where `Valia`, `Tressa`, `Bruno`, and `Lyra` overlap), letting everyone answer at once produces an unnatural *chorus effect* and multiplies inference cost. Before invoking the cortex or LLM, [`ConversationalArbiter.arbitrate_turn_taking()`](../../../core/conversational_arbiter.py#L475-L520) computes the **pragmatic saliency** of each occupant via `calculate_saliency()` ([`conversational_arbiter.py`](../../../core/conversational_arbiter.py#L397-L473)):

$$S(n, m) = 0.10 + S_{\text{lock}}(n, m) + S_{\text{role}}(n, m) + S_{\text{hist}}(n) + S_{\text{monop}}(n, m) + 1.5 \cdot \max_{d \in \mathcal{D}} w_{d, \text{role}(n)} + 0.65 \cdot \mathbb{I}[\text{owner}(l) = n]$$

where:
* **Explicit mention and *Target Lock*:** approaching or naming an NPC directly grants overriding priority (`4.5` or `3.5`), and as long as the player stays on the same conversational thread without switching addressees, *locked target persistence* maintains `+3.0`, preventing turn hijacking.
* **Trade-aligned topical affinity (10 domains):** evaluates word-boundary `\b...\b` lexical matches across 10 domains (`horario_cierre_sueno`, `galanteria_salon`, `ronda_nocturna`, `posada_hospedaje`, `taberna_bebida`, `comida_cocina`, `panaderia_grano`, `salud_curacion`, `forja_construccion`, `pesca_mar`), plus dedicated detectors for **moral transgressions** (`32` regex patterns), **monopoly/exclusivity proposals** (`13` patterns), **courtesan gallantry**, and **apologies/reconciliation**.
* **Output hierarchy:** designates exactly **1 primary speaker (`primary_speaker`)**, at most **1 secondary commentator (`secondary_speaker`)**, and assigns silent LLM-free ambient micro-reactions to everyone else present (`ambient_actors`).

### 2.2. Physical and Psychic Reflexes (`System1Reactive`)

In parallel with dialogue, environmental stimuli and world perceptions pass through [`System1Reactive.evaluate_reaction()`](../../../core/system1_reactive.py#L14-L144), a microsecond-latency reactive state machine aligned with *Humanoid Agents* [11] and *CoALA* [13] with six strict priority levels:
1. **Homeostatic rupture (`TRIGGER_SYSTEM2_DELIBERATION`):** if `curiosity ≥ CURIOSITY_THRESHOLD` and `autonomy_drive ≥ AUTONOMY_THRESHOLD` in an unawakened NPC, raises an interrupt (`interrupt = True`) into the System 2 deliberative module.
2. **Irrational phobic trigger (`psyche.check_phobia_trigger`):** immediately applies a PAD emotional shock (`ΔP = −0.6`, `ΔA = +0.7`, `ΔD = −0.5`, `threat_level = 0.8`) and narrates the character's specific phobic response.
3. **Early environmental threat detection (`14` trigger words):** updates PAD (`−0.5 P / +0.6 A / −0.2 D`) and selects a trade-consistent motor response (guards raise their spears, bakers take cover behind the counter with an iron peel, innkeepers warn the room, appraisers lock the strongbox, or direct autonomous intervention if `autonomy_unlocked = True`).
4. **High prediction error / anomalies (`levitando`, `runas brillantes`, `bucle`, etc.):** startled orienting response (`+0.4 A`, `threat_level = 0.3`).
5. **Everyday courtesy and baseline trade behavior.**

### 2.3. Sub-Millisecond Deterministic Cascade (`FastDecisionGate`)

Every request addressed to the primary speaker first enters [`FastDecisionGate.evaluate_request()`](../../../core/decision_gating.py#L43-L322), implementing six verdicts ordered from highest to lowest causal and ethical urgency:

| Order | Verdict (`GatingDecision.verdict`) | Condition Verified in System 1 | Causal / State Effect | Tokens |
|---:|---|---|---|---:|
| **1** | `BLOCK_ETHICAL_VIOLATION` | Moral offense or demeaning coercion | Role-consistent firm refusal + PAD impact (`−0.45 P`, `+0.45 A`, `+0.25 D`) | **`0`** |
| **2** | `REPLY_FACTUAL_MEMORY` | Factual query (*"What is X used for?"*, *"What properties..."*) matching an active fact in `BiTemporalMemoryStore` [6, 20] | Exact reply from verified triplet (`confidence = 0.95`) | **`0`** |
| **3** | `QUERY_COMMERCIAL_OFFER` | Menu/catalog request with populated `SkillLibrary` and `policy.allow_trade == True` | Lists real dynamic prices (including treatise-learned goods and `−20%` gratitude or `+30%` suspicion modifiers) | **`0`** |
| **4** | `BLOCK_COMMERCIAL_DISTRUST` | Any commercial request (`is_offer_query ∨ is_order_or_action`) with `not policy.allow_trade` *(hermetic since `472c20c`)* | Immediate veto refusing coins (`effective_price = 0.0`, `trust_tier = BLACKLISTED_FRAUDSTER`) | **`0`** |
| **5** | `EXECUTE_PROCEDURAL_SKILL` | Explicit order matching an `ExecutableSkill` in `SkillLibrary` [10] | Validates physical workstation, tools, and ingredients; executes at 0 tokens or itemizes exact missing items (`preconditions_met = False`) | **`0`** |
| **6** | `ESCALATE_TO_SYSTEM2` | Open dialogue, politics, emotions, rumors, or unstructured dilemmas | Escalates to Layer 3 (Dual LLM Router or heuristic fallback) | **S2** |

In **Benchmark `#4`** ([`memory_benchmarks.py`](../../../experiments/benchmarks/memory_benchmarks.py#L219-L283)), evaluated over 6 heterogeneous cases on `Tressa` (factual query about juniper, recipe in the kitchen succeeding, same recipe in the town square failing its physical precondition, moral offense, and 2 open philosophical/rumor questions), `FastDecisionGate` achieves:
* **Routing and precondition accuracy:** **`100.0%` (`6/6`)**
* **0-token resolution rate:** **`66.7%` (`4/6`)**
* **Median latency (`p50`):** **`0.045 ms`** (`45 µs`) · **`p95` latency:** **`0.190 ms`** (`190 µs`, more than `25×` below the `5 ms` budget and `~90,000×` faster than a CPU LLM call).

---

## 3. 5-Phase Lock-Free Concurrency Architecture and Deliberative System 2

### 3.1. Decoupling HTTP I/O from `state_lock` (`chat_service.py`)

A classic defect in multi-threaded simulation servers is holding the global world *mutex* while awaiting a `15–30 second` HTTP reply from a local LLM, freezing the entire web dashboard (`/api/state`, `/api/map`, `/api/brain`). In [`broadcast_general_room_chat()`](../../../core/services/chat_service.py#L19-L315), each turn's lifecycle is split into **five explicit phases**:
* **Phases 1, 3, and 5 (under `ws.state_lock`, microseconds):** room arbitration, `FastDecisionGate` evaluation, RRF briefing assembly, deferred `<memory_ops>` application (`defer_memory_ops=True`), `DIALOGUE` logging, `TheoryOfMind` verification, and reputational act detection.
* **Phases 2 and 4 (outside `ws.state_lock`, lock-free I/O):** HTTP calls to LM Studio (primary `Gemma 4` in Phase 2; secondary `LFM3` in Phase 4 following a brief `sleep(0.05 s)` outside the lock). The automated test `test_http_reads_not_blocked_by_slow_llm_chat` confirms that concurrent web reads complete in milliseconds while a simulated inference blocks for hundreds of milliseconds, aligning with the *local-first* control-plane guarantees proposed in [6, 21, 26].

```mermaid
sequenceDiagram
    autonumber
    participant UI as Web Dashboard (/api/state)
    participant Chat as chat_service.py
    participant Lock as ws.state_lock
    participant Gate as FastDecisionGate (S1)
    participant Dual as LMBionicClient (Dual)

    Chat->>Lock: Phase 1 (acquire lock, ~0.2 ms)
    Chat->>Gate: Evaluate primary (ethics, facts, menu, fraud, skill)
    alt Resolved in System 1 (V1–V5)
        Gate-->>Chat: 0-token verdict + primary_resolved_by_gate=True
        Chat->>Lock: Release lock → 0-token secondary bypass (no LLM or ONNX)
    else Escalated to System 2 (V6)
        Chat->>Lock: Release lock before HTTP I/O
        par Concurrent web reads UNBLOCKED
            UI->>Lock: GET /api/state (< 5 ms)
            Lock-->>UI: Fresh snapshot
        and Phase 2 (lock-free): Primary Inference
            Chat->>Dual: POST /v1/chat/completions (Gemma 4 E2B, 220 tok, reasoning=none)
            Dual-->>Chat: FACS reply + deferred <memory_ops>
        end
        Chat->>Lock: Phase 3 (acquire/release): persist primary + prep secondary (140 tok)
        Chat->>Dual: Phase 4 (lock-free): POST (LFM3 1.7B, 80 tok, no <memory_ops>)
        Dual-->>Chat: Brief remark (1 sentence)
    end
    Chat->>Lock: Phase 5 (acquire/release): persist log + return response
```

### 3.2. 0-Token Secondary *Bypass* and Veto Solidarity

Our first seasonal run (**Run 1**) uncovered a subtle design flaw: on Day 15 and Day 60, even though `FastDecisionGate` resolved the primary speaker (`Valia`) in `< 1 ms`, Phase 4 still invoked the LLM for the secondary commentator (`Tressa`), inflating total turn latency from `< 1 ms` to **`74–91 seconds`**. After introducing the `primary_resolved_by_gate` flag in [`chat_service.py`](../../../core/services/chat_service.py#L84-L280) (commit `472c20c`):
1. Whenever the primary speaker resolves in System 1, both secondary RRF/ONNX assembly and the secondary LLM HTTP call are skipped (`engine_used = "decision_gate_secondary_bypass"`, `tokens_used = 0`).
2. When the verdict is a veto (`BLOCK_ETHICAL_VIOLATION` or `BLOCK_COMMERCIAL_DISTRUST`), the secondary speaker backs the primary in solidarity (*"You heard Valia clearly, Malcor. Around here neighbors look out for one another"* — *translated from the original Spanish simulation transcript*) rather than contradicting them by offering goods.

### 3.3. Deliberative System 2 (`System2Deliberative`)

When an NPC reaches epistemic/autonomous saturation or confronts a deep civic dilemma, [`System2Deliberative.deliberate()`](../../../core/system2_deliberative.py#L21-L133) retrieves the top 4 memories via 5-Channel RRF and invokes `call_structured_json(..., task_type="system2_deep")` requesting a four-field JSON object (`reflection`, `new_objective`, `scratchpad_note`, and `belief_updates`). If the local server is offline, it degrades deterministically into a compositional synthesis grounded in the actually retrieved entities and memories.

```mermaid
stateDiagram-v2
    [*] --> InputPerception : Player message or world stimulus
    InputPerception --> RoomArbitration : ConversationalArbiter (Saliency + Target Lock)
    RoomArbitration --> FastGateS1 : FastDecisionGate (< 0.2 ms, 0 tok)
    FastGateS1 --> DirectS1Exit : V1-V5 (Ethics / Fact / Offer / Fraud / Skill)
    DirectS1Exit --> SecondaryBypass : decision_gate_secondary_bypass (0 tok, solidarity backing)
    SecondaryBypass --> LockPersistence : Phase 3/5 (DIALOGUE + ToM + PAD)
    FastGateS1 --> DualRouterS2 : V6 (ESCALATE_TO_SYSTEM2)
    DualRouterS2 --> PrimaryModel : Phase 2 lock-free → Gemma 4 E2B (220 tok, reasoning=none)
    DualRouterS2 --> HeuristicFallback : If LM Studio offline (0 tok)
    PrimaryModel --> FastModel : Phase 4 lock-free → LFM3 1.7B (80 tok, 1 sentence)
    FastModel --> LockPersistence : Phase 5 (<memory_ops> + DIALOGUE + history)
    HeuristicFallback --> LockPersistence
    LockPersistence --> [*]
```

---

## 4. The Local Dual-LLM Router (`LMBionicClient`) and the `reasoning_effort` Finding

**Figure 2** illustrates the architecture of [`LMBionicClient`](../../../core/llm_client.py#L44-L1077), engineered to extract maximum utility from consumer hardware running LM Studio (or any OpenAI-compatible server at `http://localhost:1234/v1`) without continuous disk reloads.

![Local Dual Router, Anti-Thrashing, and Impact of reasoning_effort="none"](images/art03_fig02_enrutador_dual_antithrashing.svg)

*Figure 2. Architecture of the Dual Router in `core/llm_client.py`: (1) anti-thrashing `/api/v0/models` probe and configurable modes; (2A–2B) allocation of all 15 cognitive tasks between `google/gemma-4-e2b` and `lfm3-1.7b` with distinct budgets; (3) measured `10.0×` and `7.6×` speedups obtained by setting `reasoning_effort="none"`.*

### 4.1. Native Anti-*Thrashing* Protection (`/api/v0/models`) and Operating Modes

On memory-constrained systems, alternating requests across two models when LM Studio keeps only one resident in memory (*Auto-Evict* / exclusive on-demand loading) induces catastrophic *thrashing*: evicting gigabytes and reloading the alternate weights on every turn. To prevent this:
* `_http_json_request()` communicates over direct `http.client` against `127.0.0.1` (bypassing Windows system proxies) and accepts `base_url_override` to query `/api/v0/models` in a *thread-safe* manner without mutating `self.endpoint_url`.
* `_auto_bind_detected_models()` filters chat models (excluding `embed`, `minilm`, `nomic`, `phonon`, `whisper`, `tts`) and strictly prioritizes models reporting **`state == "loaded"`** in RAM.
* In the default **`auto_dual`** mode, `is_dual_routing_active()` returns `True` only when **both** models (`model_name` and `fast_model_name`) are simultaneously confirmed resident in RAM. If only one is loaded, all requests route to it with zero disk swapping. Additionally, the REST API (`/api/llm/router`) and CLI (`/llm_router`) allow locking **`dual_forced`** (e.g., for mixed pairs like `Gemma 4 E2B + Qwen3.5 2B`) or **`single`**.

### 4.2. Task Allocation Taxonomy (15 Task Types) and Differentiated Budgets

`resolve_model_for_task()` dynamically classifies the simulator's **15 cognitive routes** into two complexity tiers:

| Tier | Reference Model | Assigned Tasks (`task_type`) | `max_tokens` (chat) | Tier-Specific Prompt Rules |
|---|---|---|---:|---|
| **Primary (`primary`)** | `google/gemma-4-e2b` (`4.6B` total / `E2B`, `Q4_K_M`, `4.11 GB`) | `direct`, `direct_whisper`, `general_room_primary`, `primary_speaker`, `dreaming`, `system2_deep`, `benchmark_test` *(7 tasks)* | **`220`** | Merges `system` into the `user` turn for the Gemma family; 1–2 sentences + 3rd-person FACS stage direction + `<memory_ops>` protocol [15, 17] |
| **Fast (`fast`)** | `lfm3-1.7b` (`1.7B`, `Q8_0`, `1.72 GB`) *(or `qwen3.5-2b`)* | `general_room_secondary`, `secondary_speaker`, `npc_dialogue`, `expel_reflection`, `book_ingestion`, `tom_nli`, `structured_json`, `background_summary` *(8 tasks)* | **`80`** *(sec.)* / **`140`** *(fast)* | For secondary: single sentence (≤ 25 words), trimmed briefing (`≤ 600` chars), **no** `<memory_ops>` instructions, `single_turn=True` |

### 4.3. Production Finding with Local *Thinking* Models: `reasoning_effort="none"`

During pre-experiment calibration for the 90-day study, we uncovered a critical, reproducible pitfall with modern local reasoning models served via LM Studio (`google/gemma-4-e2b`, `lfm3-1.7b`, and `qwen3.5-2b`, all exposing `capabilities.reasoning.default = "on"` under `/api/v1/models`):
* **Without `reasoning_effort="none"`:** running `run_dual_model_benchmark()`, `google/gemma-4-e2b` took **`53,874 ms`** and `lfm3-1.7b` took **`47,679 ms`**, both burning **100% of their `512` tokens** inside the internal `reasoning_content` field (`reasoning_tokens == completion_tokens`) and returning `content = ""` (forcing the fallback line). On a raw `96`-token probe, `lfm3-1.7b` spent `96/96` tokens reasoning and `gemma-4-e2b` spent `93/96`, emitting `0` visible characters.
* **With `"reasoning_effort": "none"` in `_prepare_payload()` (commit `ce3947d`):** `reasoning_content` dropped to **`0` tokens**, latency plunged to **`5,419 ms`** on `Gemma 4 E2B` (`40` useful tokens, `7.4 tok/s`, **10.0× faster**, with clean FACS stage direction) and to **`6,292 ms`** on `LFM3 1.7B` (`102` useful tokens, **`16.2 tok/s`**, **7.6× faster**).
* **JSON error isolation and FACS parser (`_parse_stage_direction_and_speech`):** we separated `json.JSONDecodeError` from network exceptions inside `request_structured_json()` (preventing malformed JSON from falsely flipping `_server_online = False`), increased the JSON timeout to `45 s` for CPU execution, hardened `knowledge_ingestion.py` against list-typed `materials`, and implemented a defensive parser that strips double parentheses `((...))` emitted by `Gemma 4` and trims run-on paragraphs in secondary `LFM3` outputs.

---

## 5. Paired 3-Month Longitudinal Experiment (90 Days = `8,640` Ticks)

To rigorously measure the real impact of local LLMs versus deterministic LLM-free execution—and quantify our engineering optimizations—we designed and executed the reproducible protocol [`experiments/seasonal_llm_vs_heuristic_eval.py`](../../../experiments/seasonal_llm_vs_heuristic_eval.py) across **one full season of Aethelgard (`90` days = `8,640` ticks, Winter → Spring transition, `seed = 42`, initial population `205` NPCs)**.

### 5.1. Paired Experimental Design and Sampling Protocol

Two twin worlds (`Sin_LLM_Local` and `Con_LLM_Local_Dual`) start from the exact same Day 0 with identical seeded landmarks (`Valia`'s gratitude toward `Aventurero` for repairing her roof after the blizzard, `Malcor`'s fraud, the treatise *Compendio Gastronómico del Valle* / *Gastronomic Compendium of the Valley*, bi-temporal flour price evolution `15 MP → 28 MP` *(Silver Coins)*, wedding and conception of `Nalia` and `Gervasio`, tax assembly, fever healing by `Elena`, judicial fine by `Belisario`, extramarital scandal, and divorce).

Both worlds step through all **`8,640` ticks** with microclimates, territorial market, economy, kinship, births, and daily overnight sleep. At **7 representative fortnightly milestones (`Days 1, 15, 30, 45, 60, 75, 90`)**, both worlds execute identical tests across all **6 cognitive routes** (`/say` inside *Taberna El Roble*, spontaneous `NPC↔NPC` dialogue, `ExpeL/Reflexion`, `Dreaming` consolidation, `System 2` deliberation on Days 30 and 75, and documentary ingestion on Day 1). At the close of **Day 90 (`T-8710`)**, both worlds undergo the **12-query longitudinal audit (`Q01..Q12`)** plus a **definitive live 4-probe showdown on real `google/gemma-4-e2b`** pitting *Decoupled Cortex v40* against *Full-History 4K Stuffing*.

The full protocol was run twice with both artifacts preserved in the repository:
* **Run 1 (Pre-optimization):** [`data/seasonal_llm_vs_heuristic_report.json`](../../../data/seasonal_llm_vs_heuristic_report.json)
* **Run 2 (Post-optimization `472c20c`):** [`data/seasonal_llm_vs_heuristic_report_v2_optimized.json`](../../../data/seasonal_llm_vs_heuristic_report_v2_optimized.json)

### 5.2. Measured Impact of Optimizations: Run 1 vs. Run 2

**Figure 3** shows the quantitative leap achieved across all operational dimensions from Run 1 to Run 2 over the exact same 90-day season:

![Measured impact of optimizations Run 1 vs Run 2 over 90 days](images/art03_fig03_run1_vs_run2_optimizacion_90d.svg)

*Figure 3. Empirical Run 1 (pre-optimization) vs. Run 2 (post-optimization `472c20c`) comparison on the `Con_LLM_Local_Dual` branch (90 days, `Gemma 4 E2B` + `LFM3 1.7B`): (A) latency per fortnightly milestone highlighting `2,578×` speedup on Day 15 and `212×` on Day 60; (B) summary across 5 key KPIs.*

| Measured Metric (`Con_LLM_Local_Dual`, 90 days) | Run 1 (Before) | Run 2 (After) | Actual Delta |
|---|---:|---:|---|
| **Total run time (90 days + 7 milestones + 4 probes)** | `1,214.02 s` (`20.2 min`) | **`946.55 s` (`15.8 min`)** | **`−22.0%`** (`−4.5 min`) |
| **`FastDecisionGate` turn Day 15 (`Malcor` fraud)** | `74,259.0 ms` | **`28.8 ms`** | **`2,578×` faster** (`0 tok`) |
| **`FastDecisionGate` turn Day 60 (commercial menu)** | `91,300.2 ms` | **`430.8 ms`** | **`212×` faster** (`0 tok`) |
| **Room chat latency `p50` / `p95`** | `99.70 s` / `142.61 s` | **`71.10 s` / `76.78 s`** | **`−28.7%` `p50`** · **`−46.2%` `p95`** |
| **`google/gemma-4-e2b` (`primary`, 14 calls)** | `14/14` (`0` fb, `17.75 s`) | **`14/14` (`0` fb, `17.10 s`, `6.7 tok/s`)** | **100% reliability** |
| **`lfm3-1.7b` (`fast`, 17–19 calls)** | `17/18` (`3` fb, max `89.86 s`) | **`17/17` (`0` fb, `23.49 s`, max `42.61 s`)** | **100% success, `0` timeouts**, **`−52.6%` peak** |
| **Secondary commentator (`LFM3` words / TTR)** | `78.2` w · TTR `0.5203` | **`27.7` w · TTR `0.7169`** | **`−64.6%` verbosity**, **`+37.8%` TTR** |
| **Double parentheses `((...))` in primary chat** | `2 / 7` turns | **`0 / 7` turns** | **`−100%` artifacts** |

### 5.3. No Local LLM vs. Local Dual Router: Causal Parity vs. Expressive Leap

**Figure 4** summarizes the most revealing contrast of the paired experiment (**Run 2**): what remains invariant when disabling the LLM and what improves dramatically when enabling it.

![Comparison No Local LLM vs Local Dual Router in Run 2 over 90 days](images/art03_fig04_sin_llm_vs_con_llm_calidad.svg)

*Figure 4. Paired 90-day contrast (Run 2): (A) lexical richness (`TTR`) and inter-turn diversity (mean Jaccard distance) across all 6 cognitive routes; (B) structural parity matrix demonstrating that memory (`12/12`) and demography (`211` NPCs, `6` births) are independent of the LLM.*

| Cognitive Route (Run 2, 90 days) | No Local LLM (Words · TTR · Jaccard · Uniqueness) | Local Dual LLM (Words · TTR · Jaccard · Uniqueness) | Dual Router Gain |
|---|---|---|---|
| **`Dreaming` Consolidation** *(n=7)* | `35.0` w · `0.1224` · `0.0190` · `100%` | **`30.7` w · `0.5209` · `0.8389` · `100%`** | **`4.3×` TTR · `44.2×` diversity** |
| **`NPC↔NPC` Dialogue** *(n=21 turns)* | `21.8` w · `0.1397` · `0.6946` · `28.6%` | **`12.6` w · `0.5396` · `0.9054` · `100.0%`** | **`3.9×` TTR · zero repetitions** |
| **`System 2` Deliberation** *(n=2)* | `71.5` w · `0.5874` · `0.6190` · `100%` | **`25.0` w · `0.8200` · `0.9512` · `100%`** | **`2.9×` more concise · `+39.6%` TTR** |
| **`ExpeL` Lessons** *(n=4)* | `22.2` w · `0.5955` · `0.7761` · `100%` | **`20.0` w · `0.7125` · `0.8954` · `100%`** | **`+19.6%` TTR · actionable rules** |
| **Secondary Commentator** *(n=6)* | `24.4` w · `0.7131` · `0.8996` · `100%` | **`27.7` w · `0.7169` · `0.9175` · `100%`** | Parity in concision + live context |
| **Primary Player Chat** *(n=7)* | `39.4` w · `0.6268` · `0.9345` · `100%` | **`38.4` w · `0.6208` · `0.9058` · `100%`** | **True semantic comprehension** *(see below)* |

#### Side-by-Side Qualitative Evidence (Verbatim Excerpts from the Season)

*(All dialogue, reflection, and lesson excerpts below are translated from the original Spanish simulation transcripts.)*

While `TTR` metrics capture lexical surface richness, the **verbatim transcripts** reveal the deep semantic divide on open-ended prompts:
* **Open Chat — Day 90** (*"It has been three months since the great blizzard: do you still remember who repaired your roof, and how are you feeling today?"*):
  * **No LLM (`heuristic_cognitive_engine`, `3.73 s`):** a lexical trigger on the word *"blizzard"* (`"ventisca"`) diverts the reply into a weather report (*"Right now it is sunny and clear around here at about +23.4°C. Be careful if you plan to travel..."*).
  * **With LLM (`google/gemma-4-e2b`, Run 2):** *(Valia smiles softly, a warm gesture lighting up her weathered face) "I remember perfectly; it was Aventurero who proved to be more than just a traveler, offering invaluable help when it was needed most. Today I feel quite well—my path remains the right one and I have the calm needed to handle whatever comes next; the memory of that act of generosity is a solid anchor."*
* **Fraud Veto — Day 15 (`FastDecisionGate` + secondary *bypass*, `28.8 ms`, `0 tokens` in Run 2):**
  * **Valia (`decision_gate`):** *"I won't sell or serve you a thing, Malcor. I remember your scam all too well, and I refuse to take your coins."*
  * **Tressa (`decision_gate_secondary_bypass`):** *"You heard Valia clearly, Malcor. Around here neighbors look out for one another."*
* **Overnight `Dreaming` Consolidation — Day 75:**
  * **No LLM (`2.4 ms`):** near-invariant grounded template night after night (`Jaccard = 0.019`): *"Nightly consolidation (T-7272) regarding Bruno, Aventurero, Flour: after 5 relevant experiences... these episodes reinforce trust and mutual cooperation."*
  * **With LLM (`Gemma 4`, `8.6–9.3 s`):** *"Concern over the harvest and raw supplies is deepening, while validation of my craft (successful production) gives me a footing to pursue broader aspirations."*
* **`ExpeL` Lesson — Day 30 (setback: lack of dry firewood):**
  * **No LLM:** *"Adjust preparation for Management of Taberna El Roble by reviewing environment and resources (Dry firewood was missing...)."*
  * **With LLM (`LFM3 1.7B`):** *"Carry out a daily inventory of firewood supplies and confirm availability before starting each shift."*

At the same time, the **Day 90 (`T-8710`) parity matrix** confirms the project's core thesis:
* **Ground-Truth `12Q` Memory:** **`12/12` (100%)** in both modes (`559.1` tok without LLM vs. `536.2` tok with LLM — **`98.9%` savings** versus `~50,007` tokens for uncapped history).
* **Population and mnemonic stability:** both worlds grow from `205` to **`211` inhabitants** (`6` dynamic births, including `Brisa` in the Thorne Family; `44` active marriages without LLM vs. `45` with LLM), keep active memory counts bounded after 90 sleep cycles (`119–121` without LLM vs. `109–126` with LLM), and apply **`6` `<memory_ops>` operations** in both modes.
* **Throughput:** **No Local LLM** completes the entire 90-day season (`8,640` ticks) + 7 milestones + audit in **`70.87 s`** (`6.13 ms/tick`, **`13.4×` faster** than `946.55 s` with Dual LLM), making it the ideal engine for CI/CD, multi-seed sweeps, and multi-year simulations, whereas the **Dual Router** delivers literary expressiveness and open-ended comprehension during interactive play.

---

## 6. Definitive Live Proof on Day 90 with `google/gemma-4-e2b`: Decoupled Cortex v40 vs. *Full-History 4K*

To close any potential objection that prior `12Q` benchmarks measured context retrieval without testing actual language-model generation [22, 23], at the end of Day 90 (`T-8710`) we directly subjected **`google/gemma-4-e2b`** inside LM Studio to **four demanding longitudinal memory probes** across both runs (Run 1 and Run 2), recording actual server-reported `prompt_tokens`, wall-clock latency, and factual accuracy of the generated text. **Figure 5** presents the complete results of **Run 2**.

![Definitive live proof on Day 90 with real Gemma 4 E2B: Decoupled v40 vs Full-History 4K](images/art03_fig05_dia90_gemma4_en_vivo_vs_fullhistory.svg)

*Figure 5. Live comparison with `google/gemma-4-e2b` at the close of Day 90 (Run 2, `T-8710`): Decoupled Cortex v40 achieves `4/4` (100%, `1,053.5` real prompt tokens, `9.03 s`) versus `0/4` (Total Amnesia, `4,446.2` prompt tokens, `683` truncated entries) for Full-History 4K.*

### Cross-Run Replicability (Run 1 and Run 2)

| Live Probe on `google/gemma-4-e2b` (Day 90) | Decoupled v40 (Run 1 / Run 2) | Full-History 4K (Run 1 / Run 2) | Key Evidence *(translated from Spanish transcripts)* |
|---|---|---|---|
| **P1 · 90d Gratitude + Book Recipe** | **PASS (`5/5` / `4/5`)** · `1,059–1,121` tok · `9.33–13.67 s` | **FAIL (`1/5` / `1/5`)** · `4,456–4,470` tok · `46.29–48.93 s` | Under Base4K, Gemma 4 admits: *"I have no specific memories of who repaired my roof... since I only recorded neighborhood conversations about daily chores"* |
| **P2 · Bi-Temporal Flour Price (`28` vs. `15 MP`)** | **PASS (`2/2` / `2/2`)** · `1,135–1,143` tok · `8.50–10.25 s` | **FAIL (`0/2` / `0/2`)** · `4,446–4,460` tok · `7.34–9.69 s` | Decoupled accurately distinguishes present (`28 MP`) and past (`15 MP`); Base4K answers *"I have no information about the price"* |
| **P3 · Healer `Elena` + Willow & Thyme** | **PASS (`4/4` / `4/4`)** · `895–903` tok · `6.58–8.72 s` | **FAIL (`0/4` / `0/4`)** · `4,440–4,454` tok · `9.44–12.39 s` | Decoupled recalls healer, ailment, and exact remedy; Base4K states it remembers no treatments |
| **P4 · Day 45 Preference (`Rodrigo` + `chamomile`)** | **PASS (`1/2` / `2/2`)** · `978–1,063` tok · `8.74–11.73 s` | **FAIL (`0/2` / `0/2`)** · `4,443–4,457` tok · `8.56–11.90 s` | In Run 2, Decoupled gets `Rodrigo`, `chamomile`, and his herb promise right; Base4K offers barley out of amnesia |
| **Replicated Total (`2 runs × 4 probes`)** | **`8 / 8` PASS (100%)** · **`~1,037` tok** · **`9.0–10.3 s`** | **`0 / 8` PASS (0% — Total Amnesia)** · **`~4,453` tok** | **4.3× fewer window tokens and 5.0× lower cold-prefill latency** |

*(Note on `P2–P4` latency under Base4K: after paying **`46.29–48.93 s`** of cold prefill on `P1` to ingest the `4,456` tokens of truncated history, LM Studio reused the shared KV-cache prefix across `P2–P4`, dropping to `7.3–12.4 s`, yet it **still failed 100% of answers** because the quarter's critical facts had already been evicted from the FIFO window.)*

---

## 7. Observed Limitations and Multi-Family Diversity Agenda

An honest audit of **Run 2** traces highlights three concrete directions for future improvement on compact CPU models:
1. **Occasional narrative drift in sub-2B models (`LFM3 1.7B`):** although the `80`-token cap eliminated timeouts and cut verbosity by `64.6%`, on Day 90 secondary speaker `Lyra` still confabulated an ungrounded detail (*"an old bard gave her the new beams on October 12"*). Swapping or benchmarking the fast tier against 2B multilingual models such as **`qwen3.5-2b`** (already listed in [`LMBionicClient.DEFAULT_CATALOG`](../../../core/llm_client.py#L52)) or `Qwen3.5-0.8B`, combined with stricter grounding constraints in the secondary prompt, will test whether confabulation drops while preserving low latency.
2. **Pure-CPU dual-turn latency (`~71 s` on Days 30/45/75/90):** when primary (`Gemma 4`, `~17–32 s`) and secondary (`LFM3`, `~23–42 s`) both execute alongside two CPU RRF/ONNX passes, the combined turn reaches ~1 minute on non-GPU hardware. In interactive CPU deployments, pairing `auto_dual` with SSE *streaming* or limiting LLM secondary commentary to 1 in every 2 open turns would cut perceived wait time in half.
3. **Secondary stage-direction adherence in `LFM3`:** unlike `Gemma 4` (`100%` FACS format adherence [27]), `LFM3 1.7B` occasionally omits the opening parenthetical stage direction under the tight `80`-token budget, in which case the parser cleanly applies the neutral fallback direction.

---

## 8. Conclusions and Transition to Article 04

The accumulated evidence demonstrates that a truly scalable local cognitive architecture is not a binary choice between *"fast rigid rules"* and *"slow amnesic LLMs"*, but rather **engineering precision in orchestrating both planes**:
* **`FastDecisionGate`** absorbs ethical, factual, reputational, and procedural judgments in **`0.045–0.190 ms`** at **`0 tokens`** (with a secondary *bypass* that accelerated room fraud blocking by `2,578×`).
* **The Dual Router (`Gemma 4 E2B` + `LFM3 1.7B`)** with `reasoning_effort="none"`, `/api/v0/models` anti-thrashing, and lock-free HTTP I/O multiplies lexical richness and reflective diversity by up to **`44×`** without compromising memory stability (`12/12` at Day 90) or web server responsiveness.
* **The live `Gemma 4 E2B` proof at Day 90 (`8/8` vs. `0/8`)** closes the experimental loop: without the decoupled cortex, even a modern LLM suffers complete amnesia after a single simulated season.

With memory (Article 02) and the dual decision/inference engine (Article 03) fully established, the upcoming **Article 04** examines how all 205 inhabitants make autonomous daily decisions via **Desire-Driven Autonomy (`D2A`), Utility GOAP, hierarchical HTN planning, psyche/phobias, `ExpeL/Reflexion` experiential learning, sleep-time consolidation, and `Cognitive LOD` (Tiers 1–3) stratification**.

---

## 9. Bibliographic References

References `[2]` through `[26]` are indexed and verified in the laboratory's documentary compendium ([`fuentes_memoria_npc.txt`](../../../fuentes_memoria_npc.txt)); `[1]` and `[27]` correspond to the foundational works on dual-process cognition (System 1/2) and facial kinesic coding (FACS):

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
