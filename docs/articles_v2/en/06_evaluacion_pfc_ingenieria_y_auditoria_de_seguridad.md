# V2-06 · PFC §18 Evaluation, Production Engineering, and Forensic Security Audit

> **NPC Cognitive Lab V2 Scientific Series — Part I (Architecture and Foundations · Closure `6/6`)**  
> **Document:** `V2-06` · **Status:** ✅ Published · **Evaluated engine:** `NPC Cognitive Lab v2.0.0` (`v2` branch, `182/182` passing `pytest` tests)  
> **Empirical dataset:** [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`all_invariants_ok = true`, `seed=2026`, `twin_seed=7777`) · **CI:** [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · 🇬🇧 **English** · [🇫🇷 Français](../fr/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md) · [🇩🇪 Deutsch](../de/06_evaluacion_pfc_ingenieria_y_auditoria_de_seguridad.md)

[⬅️ V2-05: The World Historian (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🏠 V2 Series Index](README.md) · [▶️ CS-00: Base Protocol (T=0)](estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [⏳ Part II: Longitudinal Studies](estudios_longitudinales/README.md) · [📚 Main README](../../../README.en.md)

---

![V2-06 Cover: Multi-Regime Evaluation, Production Engineering, and Defense in Depth](../images/v2_06_portada_evaluacion_y_seguridad.jpg)
*Editorial illustration V2-06: Computational citadel of verification and defense in depth. The four experimental domes represent the four compared scientific regimes (`control`, `expressive_only`, `scientific_autonomous`, and `mixed_society`), crowned by PFC §18.1 multi-parameter audit rings and guarded along the perimeter by shields against XSS, SSRF, traversal, and resource-exhaustion vectors.*

---

## Executive Summary

Moving an autonomous-agent system from an academic prototype to a reproducible, production-deployable scientific laboratory requires solving two equally critical challenges: **empirically proving that emergent behavior goes beyond mere narrative theater**, and **subjecting the entire infrastructure (HTTP, concurrency, SQLite persistence, packaging, and security) to an uncompromising forensic audit**.

This sixth and final article of Part I of the V2 Scientific Series comprehensively documents the four pillars closing the **NPC Cognitive Lab v2.0.0** architecture:

1. **Controlled 4-regime scientific evaluation (PFC §18):** in a controlled `5`-day simulated run (`pdf1_four_regime_science_comparison`), the `expressive_only` regime generates `12` decorative narrative ideas but **`0` valid technologies, `0` materials, and `0` market products (`0.0%` validity)**; in stark contrast, `scientific_autonomous` and `mixed_society` falsify `10–11` hypotheses across `20–22` physical trials, validate **`8–10` technologies (`100%` functional validity)**, reach `20` adopters, and evolve the physical model from `v1.0.0` to `v1.2.0`.
2. **Longitudinal validation of the 8 PFC §18.1 dimensions (`90 days` → `300 years`):** in Aethelgard (`CS-05`, year `1500`), the engine achieves **`3,100` traceable events** (`1,200` RAM + `1,900` archived), **`1,649` causal edges with `0` broken links**, **`0` biographical contradictions** across all `5` horizons, `795` legacies with `0` automatic cloning of `SkillLibrary`, `100%` Historian grounding (`14/14` live chronicles with `command-a`), and a peak memory footprint of **`13.91 MB`**.
3. **CI-verified production engineering:** strict enforcement of all `4` line budgets (`world_server.py 569/600`, `server.py 259/260`, `main.py 175/180`, `web/index.html 1,948/2,000`), bounded **Server-Sent Events** streaming (`MAX_CONCURRENT_SSE = 16`, HTTP `429`), 300-year SQLite `WAL` persistence in **`7,328 KB`** (`555.13 ms` save / `226.65 ms` load), **Python `3.11–3.13`** CI matrix, and automated **non-editable *wheel* verification** in an isolated `/tmp` environment.
4. **Forensic security post-mortem (Blocks 7, 9, and 18):** empirical reproduction and permanent remediation of **14 vulnerabilities and latent bugs in Block 18** (`2` Critical, `6` High, `4` Medium, `2` Low) —including Reflected XSS in SVG endpoints + CSP *sandbox*, `sqlite3.IntegrityError` crashes from `31` real-name prefix collisions, `19` DOM XSS vectors in `onclick`, SSRF bypasses (`::ffff:169.254.169.254`, octal, CRLF), Path Traversal in `world_loader.py`, and cumulative energy-conservation drift in the DSL— sealed with **`182/182` passing automated tests**.

---

## 1. PFC §18 Experimental Evaluation: Four Regimes and Eight Dimensions

### 1.1 Controlled Comparison of 4 Scientific Regimes (`pdf1_four_regime_science_comparison`)

A common critique of LLM-driven generative worlds (Park et al., 2023) is that agents may *speak* eloquently about inventions or experiments without any real physical, economic, or empirical falsification consequences (*narrative theater*). To refute this hypothesis measurably, [`experiments/v2_experiments.py`](../../../experiments/v2_experiments.py) executes a four-arm controlled experiment under identical initial conditions (`5` simulated days), whose official metrics are preserved in [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) (`cross_cutting_v2_modules.science_4_regimes`):

![Fig. 1: Empirical Comparison of 4 Scientific Regimes and 8-Dimension PFC §18.1 Matrix](images/v2_06_fig01_comparativa_4_regimenes_y_8_dimensiones_pfc.svg)
*Figure 1: Panel A: exact results of `pdf1_four_regime_science_comparison` across the 4 regimes (`control`, `expressive_only`, `scientific_autonomous`, `mixed_society`), highlighting the sharp divide between decorative verbal generation (`12` ideas, `0` technologies) and real physical falsification (`10–11` falsified hypotheses, `8–10` technologies valid at `100%`). Panel B: the 8 formal PFC §18.1 dimensions measured at 300 years (`CS-05`, year `1500`).*

| Experimental metric (`5` simulated days) | 1. `control` | 2. `expressive_only` | 3. `scientific_autonomous` | 4. `mixed_society` |
|---|---:|---:|---:|---:|
| **Expressive ideas (decorative text only)** | `0` | **`12`** | `0` | `0` |
| **Formal investigations initiated** | `0` | `0` | `8` | **`10`** |
| **Hypotheses formulated / falsified (Popper)** | `0 / 0` | `0 / 0` | `16` / **`10`** | `20` / **`11`** |
| **Physical trials executed (`trials_count`)** | `0` | `0` | **`22`** | `20` |
| **Validated emergent materials** | `0` | `0` | `6` | **`9`** |
| **Validated emergent technologies** | `0` | `0` | `8` | **`10`** |
| **Functional validity rate** | `0.0%` | `0.0%` | **`100.0%`** | **`100.0%`** |
| **Emergent products in `CityResourceMarket`** | `0` | `0` | `8` | **`10`** |
| **Cumulative adopters (`total_adopters`)** | `0` | `0` | **`20`** | **`20`** |
| **Distinct problems solved (`diversity`)** | `0` | `0` | `5` | **`7`** |
| **Active DSL rule modifiers / version** | `0` (`v1.0.0`) | `0` (`v1.0.0`) | `2` (**`v1.2.0`**) | `2` (**`v1.2.0`**) |
| **Execution time (`elapsed_ms`)** | `3,058.23 ms` | `1,871.83 ms` | `2,776.65 ms` | `2,307.55 ms` |

Two conclusions emerge directly from the data:

1. **Clean statistical separation between rhetoric and operational science:** the `expressive_only` arm produces `12` narrative statements but `0` material impact, `0` marketable products, and `0` advancement of the physical model (`v1.0.0`).
2. **Advantage of social diversity (`mixed_society` vs. `scientific_autonomous`):** combining autonomous researcher agents with heterogeneous productive and social roles increases validated technologies by `+25%` (`8 → 10`), emergent materials by `+50%` (`6 → 9`), and problem-solving diversity by `+40%` (`5 → 7`) in less wall-clock time (`2.31 s` vs. `2.78 s`), while maintaining `100%` scientific calibration and genuine empirical falsification (`55%` of hypotheses rejected in `mixed_society` and `62.5%` in `scientific_autonomous`, reflecting the Popperian rigor of the physical simulator; Popper, 1959).

### 1.2 Longitudinal Consolidation of the 8 PFC §18.1 Dimensions (`90 days` → `300 years`)

Beyond the short-horizon science experiment, `WorldHistorian.compute_pfc_history_metrics()` audits all **8 formal historical-quality dimensions** (PFC §18.1) across the five horizons of Aethelgard (`horizons_summary` in the official dataset):

| PFC §18.1 Dimension | `CS-01` (90d · 1200) | `CS-02` (1y · 1201) | `CS-03` (25y · 1225) | `CS-04` (125y · 1325) | `CS-05` (300y · 1500) | Invariant |
|---|---:|---:|---:|---:|---:|---|
| **1. Causal traceability** (ev. / edges / broken) | `20` / `6` / `0` | `11` / `0` / `0` | `173` / `60` / `0` | `1,153` / `582` / `0` | **`3,100`** (`1,900` arch.) / `1,649` / `0` | ✅ `0` broken |
| **2. Biographical coherence** (contradictions) | `0` | `0` | `0` | `0` | `0` | ✅ `0/5` |
| **3. Generational continuity** (legacies / 0 clone) | `0` / ✔ | `0` / ✔ | `47` / ✔ | `313` / ✔ | **`795`** / ✔ | ✅ `0` cloning |
| **4. Culture & institutions** (monum. / narratives) | `1` / `1` | `0` / `0` | `1` / `1` | `6` / `5` | **`12`** / **`12`** | ✅ Live divergence |
| **5. Loss & rediscovery** (auth. forg. / redesc.) | `0` / `0` | `0` / `0` | `0` / `0` | `4` / **`1`** | **`10`** / `0` | ✅ Realistic oblivion |
| **6. Historical diversity** (types / sources) | `8` / `11` | `4` / `7` | `15` / `18` | **`17`** / **`18`** | `15` / `15` | ✅ Multi-source |
| **7. Historian fidelity** (grounding) | `1.00` (`6/6` live) | `1.00` | `1.00` (`3/3` live) | `1.00` (`2/2` live) | `1.00` (`3/3` live) | ✅ `14/14` PASS |
| **8. Performance & scale** (wall time / peak RAM) | `79.72 s` | `0.16 s` | `19.99 s` | `18.96 s` | `17.57 s` / **`13.91 MB`** | ✅ `< 14 MB` RAM |

*(Note: total wall times for `CS-01`, `CS-03`, `CS-04`, and `CS-05` include live rounds against FreeLLMAPI —in `CS-01` this covers `6` chronicles plus dual dialogues, with `9.48 ms` of pure compression—; pure `300`-year compression simulation in `CS-05` required `15.61 s` under `tracemalloc` —`52.05 ms/year`— and `3.65 s` unprofiled in the twin world —`12.18 ms/year`— with population sustained at `260` active NPCs.)*

---

## 2. Production Engineering: Line Budgets, SSE, 300-Year SQLite, and Multi-Version CI

The robustness of a long-running simulator depends as much on its operational architecture as on its cognitive algorithms. Figure 2 summarizes the four production-engineering subsystems consolidated in version `2.0.0`.

![Fig. 2: Production Engineering — Line Budgets, SSE, 300-Year SQLite, and Wheel CI](images/v2_06_fig02_arquitectura_produccion_sse_sqlite_ci.svg)
*Figure 2: Four verified operational pillars of `NPC Cognitive Lab v2.0.0`: (1) strict line budgets across 4 critical files, (2) bounded SSE streaming and lock-free concurrency, (3) 300-year SQLite WAL benchmark with `0` state loss, and (4) multi-version Python `3.11–3.13` CI pipeline with non-editable wheel verification.*

### 2.1 Modularity Discipline and Strict Line Budgets

To prevent regression into unmanageable monolithic files, the repository enforces hard line ceilings verified automatically in unit tests ([`tests/test_bloque17_product_polish.py`](../../../tests/test_bloque17_product_polish.py), `test_p6_http_security_headers_and_budgets`):

| Orchestrator file | Current lines | Allowed ceiling | Headroom | Delegation pattern applied |
|---|---:|---:|---:|---|
| [`core/world_server.py`](../../../core/world_server.py) | **`569`** | `600` | `31` lines (`94.8%`) | Services extracted to `core/services/era_world_service.py`, `world_historian.py`, `multiscale_engine.py`, `multi_society_engine.py` |
| [`server.py`](../../../server.py) | **`259`** | `260` | `1` line (`99.6%`) | Declarative route tables (`GET_*_ROUTES`, `POST_*_ROUTES`) and SSE externalized in [`core/api_routes.py`](../../../core/api_routes.py) (`1,703` lines) |
| [`main.py`](../../../main.py) | **`175`** | `180` | `5` lines (`97.2%`) | CLI commands (`/chronicle`, `/event`, `/demo`, `/timeskip`, `/science`, etc.) delegated to [`core/cli_commands.py`](../../../core/cli_commands.py) |
| [`web/index.html`](../../../web/index.html) | **`1,948`** | `2,000` | `52` lines (`97.4%`) | Modular logic split across `web/app.js`, `web/historian_studio.js`, `web/cartography_engine.js`, `web/v2_panel.js`, `web/brain_modal.js`, `web/lab_ui.js` |

### 2.2 Server-Sent Events Streaming (`GET /api/v2/stream`) and Concurrency Control

The live observability dashboard consumes the **`GET /api/v2/stream`** push stream (`Content-Type: text/event-stream; charset=utf-8`), implemented in [`core/api_routes.py`](../../../core/api_routes.py#L765-L806) in compliance with the WHATWG Server-Sent Events specification and explicit production safeguards:

- **Thread-exhaustion (DoS) prevention:** a `threading.BoundedSemaphore(MAX_CONCURRENT_SSE)` with a cap of **`16`** (`MAX_CONCURRENT_SSE = 16`, line 33) immediately rejects excess connections with **HTTP `429 Too Many Requests`** without blocking the server, guaranteeing slot release inside a `finally` block on `BrokenPipeError`, `ConnectionResetError`, or bounded `max_events` shutdown.
- **Per-pulse read isolation:** each `v2_state` event acquires `state_lock` strictly while assembling the JSON snapshot (`build_v2_stream_event`, `<1 ms`), releasing it immediately before writing to the socket and sleeping for `interval_ms` (`50–30,000 ms`).
- **Configurable CORS and deterministic teardown:** honors `NPC_CORS_ORIGIN` (eliminating the hardcoded `*` wildcard that bypassed deployment policies) and sets `Connection: close` with `handler.close_connection = True` whenever `max_events > 0` for automated tests and programmatic probes.
- **Payload cap and *thread-safe* LLM client:** every `POST` request passes through `parse_json_request_body()` with a hard cap of **`MAX_HTTP_BODY_BYTES = 2 MB`** (HTTP `413` on overflow), while [`core/llm_client.py`](../../../core/llm_client.py#L108) guards its configuration, telemetry, and dual router (`command-a` primary + `command-r7b` fast) with an internal `threading.RLock()`, secret redaction (`"has_api_key": bool(self.api_key)`), `<think>...</think>` stripping, polite pacing, and `HTTP 429` backoff honoring `retryAtMs` (capped at `65 s`). Across the full longitudinal benchmark, this client achieved **`24/26` (`92.31%`) successful calls at `73.6 tok/s`** with `0` exposed credentials.

### 2.3 300-Year SQLite `WAL` Persistence (`CS-05` Round-Trip)

The [`memory/persistence.py`](../../../memory/persistence.py) subsystem runs in `PRAGMA journal_mode=WAL` with `PRAGMA foreign_keys=ON` and composite primary keys `(agent_name, id)` on `cortex_memories` and `bitemporal_facts`. The full round-trip probe on the tricentennial `CS-05` world (`sqlite_300y_probe`) yielded:

| Persistence metric (`CS-05`, Year `1500`) | Measured value | Verified guarantee |
|---|---:|---|
| **SQLite database file size on disk** | **`7,328.0 KB`** (`7.16 MB`) | Compact storage for 3 full centuries |
| **Save latency (`save_world`)** | **`555.13 ms`** | Atomic transactional write with zero corruption |
| **Load latency (`load_world`)** | **`226.65 ms`** | Sub-quarter-second full restoration |
| **Preserved events (active + archived)** | **`3,100`** (`1,200 + 1,900`) | `100%` of causal graph and cold archive intact |
| **Restored population & economy** | **`260` NPCs · currency `MP`** | Complete synchronization of `city_market`, calendar, and topology (`invariant_ok = true`) |

### 2.4 Non-Editable *Wheel* Packaging (`pyproject.toml`) and Multi-Version CI

[`pyproject.toml`](../../../pyproject.toml) declares `npc-cognitive-lab` (`v2.0.0`, `requires-python >= 3.10`, minimal core dependency `numpy>=1.26.0`, optional extras `embeddings` and `dev`) and exposes two installable entry points (`npc-lab-server = "server:run_server"` and `npc-lab-cli = "main:main"`), explicitly bundling `core/data/*.json`, `web/*`, and `worlds/*/*.json` via `setuptools.build_meta` (PEP 517/518/621).

The Continuous Integration workflow in [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml) executes four chained stages across **Python `3.11`, `3.12`, and `3.13`** (and locally verified on **Python `3.14.3`**):

```mermaid
flowchart LR
    S1["1. Python Matrix<br/>ubuntu-latest<br/>3.11 · 3.12 · 3.13<br/>pip install -e .[dev]"] --> S2["2. CI Regression<br/>25 pytest suites<br/>Blocks 0–18 + API/CLI<br/>+ Dual Router"]
    S2 --> S3["3. v2 Experiments<br/>python -m<br/>experiments.v2_experiments<br/>4 Regimes + Twins + DSL"]
    S3 --> S4["4. Non-Editable Wheel<br/>venv /tmp/wheel_verify_venv<br/>pip install . (outside repo)<br/>web/ + ≥7 worlds + 8/8 PFC + 1.0"]
```

Stage 4 is decisive in deployment engineering: it provisions a clean virtual environment at `/tmp/wheel_verify_venv`, runs `pip install .` (**non-editable** installation into `site-packages`), switches the working directory to `/tmp` to sever any accidental dependency on the local repository tree, and verifies that `server`, `main`, `web/index.html`, `web/historian_studio.js`, at least `7` packages under `worlds/`, all `8/8` dimensions of `compute_pfc_history_metrics()`, and `grounding_score == 1.0` run completely autonomously.

---

## 3. Forensic Security Post-Mortem: Defense in Depth (Blocks 7, 9, and 18)

No complex software reaches production maturity without systematic adversarial audits. Between Block 7 and Block 18, the project completed three full forensic audit cycles combining AST analysis, line-by-line review, HTTP type and null fuzzing, live injection tests, and cross-era SQLite migration checks.

![Six-Ring Defense-in-Depth Architecture of NPC Cognitive Lab v2.0](images/v2_06_defensa_en_profundidad_y_ci.svg)
*Architectural diagram V2-06: Six concentric rings of defense in depth (Saltzer & Schroeder, 1975), spanning from the HTTP/CSP/DOM boundary down to transactional composite-key integrity in SQLite and non-editable CI verification.*

### 3.1 Hardening Evolution in Blocks 7 and 9 (Foundations)

Prior to the comprehensive Block 18 audit, two hardening waves laid the defensive foundation:

- **Block 7 ([`tests/test_bloque7_hardening_and_parity.py`](../../../tests/test_bloque7_hardening_and_parity.py)):** strict confinement of `/api/persistence/*` paths inside `data/` using `os.path.realpath` + `os.path.commonpath` ([`server.py`](../../../server.py#L53-L88)), initial anti-SSRF guard on LLM endpoint configuration, `MAX_HTTP_BODY_BYTES = 2 MB` anti-DoS cap, bounded LRU compaction for cognitive caches, SQLite persistence of Phase C inventories and bonuses, and elimination of medieval lexical leakage in modern/future eras.
- **Block 9 ([`tests/test_bloque9_prerelease_v2.py`](../../../tests/test_bloque9_prerelease_v2.py)):** exhaustive HTTP fuzzing with `null` payloads, unexpected lists, and malformed types across all v1/v2 routes achieving **`0` HTTP `500` errors**, tolerant recovery of structured JSON when an LLM appends *trailing prose*, initial packaging in `pyproject.toml`, `/api/v2/world/reset` synchronization, and initial frontend XSS sanitization.

### 3.2 Technical Post-Mortem of Block 18: 14 Reproduced and Remediated Findings

After completing all PFC features (Blocks 10–17), a deep adversarial audit uncovered **14 real findings (`2` Critical, `6` High, `4` Medium, and `2` Low)** reproduced live and completely remediated in Block 18 alongside its dedicated test suite [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py) (`546` lines, `10` forensic tests —including the `continuous` mode regression in autonomous era deliberation discovered during `CS-05`).

![Fig. 3: Forensic Security Hardening Post-Mortem (Blocks 7, 9, and 18)](images/v2_06_fig03_postmortem_hardening_bloques_7_9_18.svg)
*Figure 3: Severity taxonomy of the 14 Block 18 findings (`14/14` remediated) and forensic matrix mapping each reproduced attack vector to its permanent code and test mitigation.*

#### Hardened HTTP and Concurrency Inspection Funnel

```mermaid
flowchart TD
    REQ["Incoming HTTP request<br/>(GET / POST)"] --> B1{"POST: size <= 2 MB<br/>and valid JSON?"}
    B1 -- "No" --> E413["HTTP 400 / 413<br/>Immediate rejection"]
    B1 -- "Yes / GET" --> B2{"SVG endpoint<br/>(/avatar, /location/image)?"}
    B2 -- "Yes" --> SVG["C1: _safe_svg_token(hash)<br/>+ CSP default-src 'none'; sandbox<br/>+ X-Content-Type-Options: nosniff"]
    B2 -- "No" --> B3{"LLM URL or disk path<br/>(/llm/config, /persistence, loader)?"}
    B3 -- "Yes" --> SSRF["H2/H3: reject CRLF/octal/0.0.0.0<br/>unwrap IPv4-mapped IPv6 + DNS check<br/>commonpath(realpath) in worlds/ & data/"]
    B3 -- "No" --> B4{"SSE streaming<br/>(/api/v2/stream)?"}
    B4 -- "Yes" --> SSE["H6: BoundedSemaphore(16)<br/>HTTP 429 if full + NPC_CORS_ORIGIN"]
    B4 -- "No" --> B5{"LLM I/O route<br/>(chat, /chronicle?use_llm)?"}
    B5 -- "Yes" --> UNL["H4/M1: Phase 1 snapshot under lock<br/>Phase 2 without state_lock + LMBionicClient RLock"]
    B5 -- "No" --> LCK["LOCKED route with state_lock<br/>+ _parse_int/_parse_float validators"]
```

#### Critical Case `C1` — Reflected XSS on SVG Endpoints (`CWE-79`)
- **Reproduced vector:** `GET /api/avatar?npc="><script>alert(1)</script><g x="` and `GET /api/location/image?id=...` returned HTTP `200` with `Content-Type: image/svg+xml`, interpolating the unescaped parameter directly into `id="grad_{name}_{seed}"` attributes without a CSP header.
- **Permanent remediation:** [`core/visual_assets.py`](../../../core/visual_assets.py#L30-L31) replaces all user-input interpolation inside SVG identifiers with `_safe_svg_token("grad"|"clip"|"bg"|"c", seed)` (strictly alphanumeric hash), and [`server.py`](../../../server.py#L134-L141) attaches the strict policy `Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; sandbox` inside `_send_svg_response()`, alongside `X-Content-Type-Options: nosniff` and `X-Frame-Options: SAMEORIGIN` across all responses (W3C CSP Level 3).

#### Critical Case `C2` — `sqlite3.IntegrityError` Crash from Real-Name Prefix Collisions
- **Root cause uncovered:** `VanguardCognitiveCortex` generated IDs by truncating the agent name to `[:3]` (`mem_mir_bac_0001`) and `BiTemporalMemoryStore` to `[:4]` (`fact_dra._0001`), while the SQLite tables `cortex_memories` and `bitemporal_facts` used a global `id TEXT PRIMARY KEY`. Auditing the real catalog uncovered **`31` real collision groups in Aethelgard** (`Mira`/`Mirabel`, `Silas`/`Silverio`/`Silvano`, `Dorian`/`Dorotea`, `Callum`/`Calixto`, `Tariq`/`Tarik`, etc.) and `1` in `contemporary_2026` (`Dra. Elena Rivas`/`Dra. Nadia Benítez`). Moreover, restoring `_item_counter` via `COUNT(*)` caused silent collisions after earlier pruning.
- **Non-destructive remediation:** automatic schema migration in [`memory/persistence.py`](../../../memory/persistence.py#L156-L255) to **`PRIMARY KEY (agent_name, id)`** preserving legacy databases intact, deterministic `6`-character hash of the full name for newly generated IDs, and restoration of the true maximum integer suffix upon load:

```mermaid
sequenceDiagram
    autonumber
    participant DB as "Legacy SQLite (id TEXT PRIMARY KEY)"
    participant Mig as "persistence.py (_init_db)"
    participant Cortex as "CognitiveCortex / BiTemporal"

    Mig->>DB: PRAGMA table_info(cortex_memories) + bitemporal_facts
    alt Legacy schema (single-column PK on id)
        Mig->>DB: CREATE TABLE *_v2 (..., PRIMARY KEY (agent_name, id))
        Mig->>DB: INSERT OR IGNORE INTO *_v2 SELECT * FROM *
        Mig->>DB: DROP TABLE * + ALTER TABLE *_v2 RENAME TO *
    end
    Cortex->>Cortex: IDs with stable 6-char hash of full name
    Cortex->>DB: save_world(Mira + Mirabel + 31 collision groups) -> 0 IntegrityError
    Mig->>Cortex: load_world() -> restore _item_counter = max(real_integer_suffix)
```

#### Full Summary of High (`H1–H6`), Medium (`M1–M4`), and Low (`L1–L2`) Findings

| ID | CWE / Class | Vulnerability / Bug reproduced prior to Block 18 | Verified remediation in code and tests |
|---|---|---|---|
| **`H1`** | `CWE-79` DOM XSS | `19` `onclick="fn('${esc(val)}')"` handlers in `web/*.js` broke on apostrophes (`O'Brien`) and allowed JS execution (`');alert(1)//`); `brain_modal.js` injected unescaped `innerHTML`; `historian_studio.js` truncated after escaping | Complete migration to safe HTML `data-*` attributes (`this.dataset.*` / `this.getAttribute('data-eid')`), full `_bmEsc()` escaping, and pre-escape truncation |
| **`H2`** | `CWE-918` / `CWE-113` | `_validate_llm_endpoint_url()` accepted CRLF (`\r\n`), `0.0.0.0`, `[::]`, `#` fragments, IPv4-mapped IPv6 (`[::ffff:169.254.169.254]`), trailing FQDN dot (`metadata.google.internal.`), decimal IP (`2852039166`), and octal (`0177.0.0.1`) | Full hardening in [`core/api_routes.py`](../../../core/api_routes.py#L102-L179): control-char/credential/fragment rejection, non-canonical numeric IP blocking, `ip.ipv4_mapped` unwrap, cloud metadata blocking, and remote-mode DNS verification |
| **`H3`** | `CWE-22` Path Traversal | `load_world_package('../eras/future_2500')` read arbitrary JSON files outside `worlds/` | Explicit rejection of `/`, `\`, `..`, NUL, and absolute paths + `os.path.commonpath([realpath(cand), realpath(worlds_dir)])` check in [`core/world_loader.py`](../../../core/world_loader.py#L179) |
| **`H4`** | Concurrency / Bug | `WorldHistorian` invoked `llm.generate_response()` (missing on `LMBionicClient`), and `/api/v2/chronicle` held `state_lock` across the entire HTTP inference call | Implemented [`LMBionicClient.generate_response()`](../../../core/llm_client.py#L504) + two-phase decoupling via `polish_chronicle_unlocked()` in [`core/api_routes.py`](../../../core/api_routes.py#L565-L626) |
| **`H5`** | State Integrity | Loading a `future_2500` SQLite snapshot (`48×200`, `CS`, expanded biome) onto a medieval server left `MP`, `harina`/`trigo`, `96×365` calendar, and dropped dynamic biomes | Full synchronization of `city_market`, `ticks_per_day`, `days_per_year`, and `topology.to_dict()` on save and restore in [`memory/persistence.py`](../../../memory/persistence.py) |
| **`H6`** | `CWE-400` DoS / CORS | `stream_v2_sse` emitted `Access-Control-Allow-Origin: *` ignoring `NPC_CORS_ORIGIN` and permitted unbounded concurrent SSE streams | Enforced `NPC_CORS_ORIGIN` + `BoundedSemaphore(16)` returning HTTP `429` with guaranteed `finally` release ([`core/api_routes.py`](../../../core/api_routes.py#L765-L806)) |
| **`M1`** | `CWE-362` Race Cond. | `_post_chat_say`/`_whisper` (`UNLOCKED`) read `ws.locations`/`ws.npcs` without a lock; `LMBionicClient` mutated telemetry unsynchronized | Default resolution guarded under `ws.state_lock` and internal `threading.RLock()` inside [`core/llm_client.py`](../../../core/llm_client.py#L108) |
| **`M2`** | Validation / DSL Physics | Malformed payloads triggered HTTP `500` on `/api/v2/rules/propose`; stacking two `1.08×` rules on `0.88` efficiency yielded `1.026 > 1.0`; `multiscale/advance` accepted `bool` | Defensive type/finiteness validation and cumulative-product check in [`core/world_rules_dsl.py`](../../../core/world_rules_dsl.py#L262) (`1.026 > 1.0` rejected in `dsl_sandbox_audit`); migrated to `_parse_int()` |
| **`M3`** | Multi-Era Logic / Gate | `configure_demography` enforced a medieval floor of `210`; `_YEAR_RE` missed `"en 2999"`; `generate_biography("   ")` raised `IndexError` | Dynamic floor `max(10, len(self.npcs))`, expanded `_YEAR_RE` (blocking `2999` in the adversarial test), and empty-string guard |
| **`M4`** | Local CLI DoS | `/timeskip 99999 century` hung the process simulating nearly `10` million years; `"--5"` broke argument parsing | Upper bounds aligned with REST API (`years <= 200`, `decades <= 20`) and safe parsing in [`core/cli_commands.py`](../../../core/cli_commands.py) |
| **`L1–L2`** | Quality / UI | `2` unreachable duplicate branches in SVG headgear (`visual_assets.py`) and `11` orphaned DOM IDs in `web/*.js` | Headgear branches restored and DOM references synchronized with `web/index.html` (`hud-tick-counter`) |

---

## 4. Regression Suite (`182/182` PASS) and Bridge to Part II

The complete automated verification harness comprises **`35` test files in `tests/`**, with **`182` passing `pytest` test cases**:

- **`172` tests in the core suite** (Blocks `0–18`, backend architecture, modularization, v2 API/CLI, dual LLM router, security, and regression).
- **`7` ONNX / semantic-embedding tests** executed in a dedicated process ([`tests/test_phase2_research.py`](../../../tests/test_phase2_research.py)).
- **`3` ONNX health, justice, and evaluation tests** executed in a dedicated process ([`tests/test_phase8_health_justice_and_eval.py`](../../../tests/test_phase8_health_justice_and_eval.py)).

This article completes and audits **Part I — Architecture and Foundations of NPC Cognitive Lab v2 (`6/6`)**. From here, **Part II — Longitudinal Case Study Sub-Series on Aethelgard ([`CS-00` through `CS-05`](estudios_longitudinales/README.md))** subjects this exact verified engine to six dedicated experimental installments (`T = 0`, `90 days` vs. V1 Series, `1 year`, `25 years`, `125 years`, and `300 years` + Twin Worlds), analyzing emergent demographic, economic, scientific, and narrative dynamics in depth across complete empirical datasets.

---

## 5. Direct Traceability to Source Code, CI, and Test Suites

| Area | Audited repository files |
|---|---|
| **4-Regime Evaluation & Longitudinal Benchmark** | [`experiments/v2_experiments.py`](../../../experiments/v2_experiments.py) · [`experiments/v2_aethelgard_longitudinal.py`](../../../experiments/v2_aethelgard_longitudinal.py) · [`data/v2_aethelgard_longitudinal_report.json`](../../../data/v2_aethelgard_longitudinal_report.json) |
| **Formal PFC §18.1 Metrics** | [`core/world_historian.py`](../../../core/world_historian.py#L1048-L1205) (`compute_pfc_history_metrics`) |
| **HTTP Server, SVG CSP & `data/` Confinement** | [`server.py`](../../../server.py) (`259/260` lines) · [`core/visual_assets.py`](../../../core/visual_assets.py#L30-L31) |
| **Bounded SSE, SSRF/CRLF & Lock-Free Routes** | [`core/api_routes.py`](../../../core/api_routes.py#L32-L179) · [`core/api_routes.py`](../../../core/api_routes.py#L765-L806) · [`core/world_loader.py`](../../../core/world_loader.py#L179) |
| **SQLite WAL Persistence & Composite PK** | [`memory/persistence.py`](../../../memory/persistence.py#L93-L266) · [`memory/cognitive_cortex.py`](../../../memory/cognitive_cortex.py) · [`memory/bi_temporal.py`](../../../memory/bi_temporal.py) |
| **Dual LLM Client, `RLock` & Bearer Redaction** | [`core/llm_client.py`](../../../core/llm_client.py#L90-L325) · [`core/llm_client.py`](../../../core/llm_client.py#L504-L570) |
| **Cumulative DSL Conservation** | [`core/world_rules_dsl.py`](../../../core/world_rules_dsl.py#L205-L275) |
| **Wheel Packaging & Multi-Version CI** | [`pyproject.toml`](../../../pyproject.toml) · [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml) |
| **Hardening & Closure Suites (`B7`, `B9`, `B17`, `B18`)** | [`tests/test_bloque7_hardening_and_parity.py`](../../../tests/test_bloque7_hardening_and_parity.py) · [`tests/test_bloque9_prerelease_v2.py`](../../../tests/test_bloque9_prerelease_v2.py) · [`tests/test_bloque17_product_polish.py`](../../../tests/test_bloque17_product_polish.py) · [`tests/test_bloque18_security_and_bugfixes.py`](../../../tests/test_bloque18_security_and_bugfixes.py) |

---

## 6. Scientific References, Security Standards, and Engineering Standards

1. **Popper, K. R. (1959).** *The Logic of Scientific Discovery* (Empirical falsificationism as the criterion of scientific demarcation). Hutchinson, London.
2. **Saltzer, J. H., & Schroeder, M. D. (1975).** *The Protection of Information in Computer Systems* (Principles of least privilege, complete mediation, and defense in depth). Proceedings of the IEEE, 63(9), 1278–1308. [https://doi.org/10.1109/PROC.1975.9939](https://doi.org/10.1109/PROC.1975.9939)
3. **Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023).** *Generative Agents: Interactive Simulacra of Human Behavior*. Proceedings of UIST 2023, Article 2, 1–22. [https://doi.org/10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)
4. **Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025).** *AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society*. arXiv:2502.08691. [https://arxiv.org/abs/2502.08691](https://arxiv.org/abs/2502.08691)
5. **Altera / MIT (2024).** *Project Sid: Many-Agent Simulations Toward AI Civilization*. arXiv:2411.00114. [https://arxiv.org/abs/2411.00114](https://arxiv.org/abs/2411.00114)
6. **OWASP Foundation (2024).** *OWASP Application Security Verification Standard (ASVS) v4.0.3*. [https://owasp.org/www-project-application-security-verification-standard/](https://owasp.org/www-project-application-security-verification-standard/)
7. **OWASP Foundation (2024).** *Server-Side Request Forgery (SSRF) Prevention Cheat Sheet*. [https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
8. **OWASP Foundation (2024).** *DOM based XSS Prevention Cheat Sheet & Content Security Policy Cheat Sheet*. [https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
9. **W3C (2024).** *Content Security Policy Level 3 — W3C Working Draft* (`default-src 'none'; sandbox` isolation for SVG documents). [https://www.w3.org/TR/CSP3/](https://www.w3.org/TR/CSP3/)
10. **MITRE Corporation (2024).** *CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')*. [https://cwe.mitre.org/data/definitions/79.html](https://cwe.mitre.org/data/definitions/79.html)
11. **MITRE Corporation (2024).** *CWE-918: Server-Side Request Forgery (SSRF)* & *CWE-113: HTTP Response/Request Splitting (CRLF Injection)*. [https://cwe.mitre.org/data/definitions/918.html](https://cwe.mitre.org/data/definitions/918.html)
12. **MITRE Corporation (2024).** *CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')*. [https://cwe.mitre.org/data/definitions/22.html](https://cwe.mitre.org/data/definitions/22.html)
13. **MITRE Corporation (2024).** *CWE-400: Uncontrolled Resource Consumption* & *CWE-362: Concurrent Execution using Shared Resource with Improper Synchronization ('Race Condition')*. [https://cwe.mitre.org/data/definitions/400.html](https://cwe.mitre.org/data/definitions/400.html)
14. **WHATWG (2024).** *HTML Living Standard — §9.2 Server-Sent Events (`text/event-stream`)*. [https://html.spec.whatwg.org/multipage/server-sent-events.html](https://html.spec.whatwg.org/multipage/server-sent-events.html)
15. **Hipp, D. R. / SQLite Consortium (2024).** *Write-Ahead Logging (`PRAGMA journal_mode=WAL`) & Foreign Key Support (`PRAGMA foreign_keys=ON`)*. [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
16. **Python Packaging Authority (PyPA) (2020–2024).** *PEP 517 (Build-System Independent Builds), PEP 518 (`pyproject.toml`) & PEP 621 (Storing Project Metadata in `pyproject.toml`)*. [https://peps.python.org/pep-0621/](https://peps.python.org/pep-0621/)
17. **Fowler, M. (2006 / 2024).** *Continuous Integration* (Automated multi-version verification and reproducible packaging). [https://martinfowler.com/articles/continuousIntegration.html](https://martinfowler.com/articles/continuousIntegration.html)
18. **Zeller, A., Gopinath, R., Böhme, M., Fraser, G., & Holler, C. (2023).** *The Fuzzing Book: Tools and Techniques for Generating Software Tests*. CISPA Helmholtz Center for Information Security. [https://www.fuzzingbook.org/](https://www.fuzzingbook.org/)
19. **IETF (2022).** *RFC 9110: HTTP Semantics* (Security headers, `413`/`429` status codes, and strict syntax validation). [https://www.rfc-editor.org/rfc/rfc9110](https://www.rfc-editor.org/rfc/rfc9110)
20. **NIST (2022).** *Secure Software Development Framework (SSDF) Version 1.1 (NIST SP 800-218)*. National Institute of Standards and Technology. [https://doi.org/10.6028/NIST.SP.800-218](https://doi.org/10.6028/NIST.SP.800-218)

---

[⬅️ V2-05: The World Historian (§16)](05_historiador_del_mundo_cronicas_forenses_y_anti_alucinacion.md) · [🏠 V2 Series Index](README.md) · [▶️ CS-00: Base Protocol (T=0)](estudios_longitudinales/00_protocolo_experimental_y_anatomia_base_t0.md) · [⏳ Part II: Longitudinal Studies](estudios_longitudinales/README.md) · [📚 Main README](../../../README.en.md)
