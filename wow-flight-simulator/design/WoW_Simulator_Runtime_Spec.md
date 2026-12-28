# WoW Simulator Runtime Spec (`WOW-FS-101`)

**Purpose:** Keep the Flight Simulator course 100% honest to the actual `WoW` codebase (`wowc`, `wow-server`, `wow-app`). Separates **what runs today** from the **minimal 3-feature Simulator Mode delta** needed for hands-free cohort scaling and open-internet delivery.

---

## 1. Course Beat → Real `WoW` Primitive Mapping

Every mechanic taught in `WOW-FS-101` maps directly to a real, verified `WoW` subsystem—zero vaporware:

| Course Beat | Real `WoW` Subsystem / Route | How It Behaves in the Room |
| :--- | :--- | :--- |
| **Exposing "Invented Green Lights"** (Day 1 B1) | `routes/controlling.py` + `unknown`-never-green standing rule | Unrecorded quality/readiness dimensions render as **`unknown`** (never `green`). Overall standing resolves `red > yellow > unknown > green`—exposing the fake "all-Green" executive slide automatically. |
| **Gapped Charter & WBS Alignment** (Day 1 B2) | `routes/charter.py`, `routes/wbs.py`, `routes/stakeholders.py`, `routes/risks.py`, `routes/milestones.py` | WBS Code of Account (`1.1`–`4.3`) acts as the cross-register primary key. Charter, stakeholders, and risks render as views of `alpha_state`, not static forms. |
| **Dependency Honesty & Schedule Traps** (Day 1 B2 & Day 2 B1) | `routes/network.py` → `GET /api/projects/{id}/network` & `POST /api/projects/{id}/network/simulate` | Seeded links carry `provenance: inferred` (drawn dashed) until confirmed (`user`). `unscheduled` WP `2.4` leaves downstream nodes **`indeterminate`** (null dates + warning)—refusing to fabricate zero-day durations. `POST .../network/simulate` tests supplier slips without mutating baseline state. |
| **Hybrid Org & AI WPO Contracts** (Day 1 B3) | `routes/agreements.py`, `routes/raci.py`, `routes/admin_agents.py`, `wow.permissions` | Each delegated work package is a formal **agreement** specifying measurement, acceptance, and **`min_reports`**. Registered Agents carry dual authority: **`touch_grade`** (from skills) vs. **`commit_grade`** (from role). |
| **Silent Stall (`Agent A`)** (Day 1 B3) | `agreements` + `min_reports` breach detection | Missing periodic reports trigger an agreement breach—distinguishing *working* from *vanished*. |
| **Fabricated Provenance (`Agent B`)** (Day 1 B3) | `alpha_state` provenance tags + `ExplainabilityCard` | Outputs referencing unverified sources fail gate checks and expose provenance gaps inside the 5-step ADR. |
| **Red-Grade Overreach (`Agent C`)** (Day 2 B2) | Outside-model G3 guardrails (`wow/engine.py` + CLI refusal) + `routes/change_requests.py` + LangGraph Sponsor `interrupt()` | Runtime refuses Agent C's €210k expedite commitment above the €150k/role threshold (exit code / gate refusal) and routes the escalation to a Sponsor decision (`ChangeRequest`). |
| **SteerCo Defense & Health Review** (Day 2 B3) | `routes/status_reports.py`, `routes/controlling.py` (EVA + Gantt + Network), `routes/holders.py` | Teams brief from live project state—CPI/SPI, float on WP `3.2`, pending CRs, and Sponsor decisions—never disconnected slides. |
| **Beat 2: Live Custom-Bake** (Day 2 B4) | `wowc` compiler + `embeddings/<client>.yaml` + `presentation.yaml` | Editing a stage-gate embedding and recompiling changes active gates and declared cockpit views in front of the cohort while leaving core management skills unchanged. |

---

## 2. "Runnable Today" Mode (Zero New Engineering Required)

Before any Simulator Mode code is written, facilitators can run a live 3–4 table enterprise pilot **immediately** using the existing `wow-server` + `wow-app` stack:

| Step | Operational Procedure Today |
| :--- | :--- |
| **Pre-Class Setup (15 min)** | Create one project instance per table (e.g., `helios-t1`, `helios-t2`, `helios-t3`, `helios-t4`) using a dedicated `seed_helios_apac` helper modeled on `seed.py` (or, for quick demos before seeding, run on `skcore-rbm-demo` / `prince2-album-demo`—*note: never use confidential cases in public sales*). |
| **T=0 Briefing** | Load `as_of_date: 2027-04-15` in project state. Leave Quality/Plant Readiness unrecorded so the cockpit naturally displays `unknown`. Leave WP `2.4` duration unset so downstream nodes surface `indeterminate`. |
| **Faulty AI WPO Labs (A, B, C)** | Distribute the simulated Execution Journals and agent outputs from `curriculum/Faulty_AI_WPO_Lab_Guide.md` (PDF/Markdown handouts or pre-seeded agreements/CR notes). Run live refusal checks on the facilitator's projected screen for Agent C's G3 block. |
| **Shocks S1–S4** | Teams execute Shock S1 live via `POST /api/projects/{id}/network/simulate` (adding +12 days slip to WP `2.2` / `3.1`). Facilitator manually updates project state (or shares prepared JSON/UI card updates) for Shocks S2–S4 and checks pending Change Requests. |
| **Debrief** | Facilitator switches browser tabs across `helios-t1`…`t4` showing live gates, network diffs, risk registers, and pending CRs side by side, scoring against `curriculum/Diagnostic_Rubric_and_Scoring.md`. |
| **Reset After Cohort** | Restart local/ephemeral container (note: `wow-pm` SQLite resets on redeploy/scale-to-zero) or drop/re-seed the table projects cleanly. |

> **Critical Production Guard:** Never run a public workshop against a live client tenant. Always run cohorts on an isolated workshop deployment (`sim.thekingfilter.com` or local Docker image) with ephemeral DB state or dedicated tenant isolation.

---

## 3. Minimal Simulator Mode Engineering Delta (3 Features Only)

To unlock **Mode B (NLC-trainer-delivered cohorts)** and **Open-Internet Tier 1/2** without facilitator heroics, build **only** these three thin endpoints in `packages/wow-server` (no rewrite of `wowc` or `wow-app` core):

### Feature 1 · Cohort Cloning & Snapshot Reset
```text
POST /api/sim/cohorts                  # Clone world-pack seed into N isolated table projects
POST /api/sim/cohorts/{id}/reset       # Restore all tables (or one table) to T=0 or named checkpoint
```
- Stores immutable JSON snapshots of `world.yaml` milestones (`T0_baseline`, `D1_gate1`, `D2_post_s1`).
- Enforces strict cross-table isolation so Table 1 cannot peek at Table 2's state.
- **Unlocks:** Self-paced open-internet retries and zero-stress trainer resets between cohorts.

### Feature 2 · Facilitator Shock Injector
```text
GET  /api/sim/cohorts/{id}/shocks                  # List shocks S1–S4 & firing status
POST /api/sim/cohorts/{id}/shocks/{shock_id}/fire  # Atomically apply state delta to selected tables
```
- Mutates `as_of_date`, supplier WP duration/slip, stakeholder stance/influence, or injects a pre-authored Faulty AI WPO artifact (`min_reports` breach, fabricated-provenance memo, or blocked Red-grade CR attempt) **identically across all tables in one click**.
- Emits a WebSocket notification banner (`"NEW EVENT — SHOCK S1"`) into the cockpit header.
- Supports **scheduled timers** for async open-internet missions (e.g., S1 fires automatically once Gate 1 passes).

### Feature 3 · Multi-Table Telemetry Debrief Board
```text
GET  /api/sim/cohorts/{id}/telemetry   # Aggregated cohort metrics for facilitator projection
```
Captures objective behavioral telemetry per table/learner (no self-reported fluff):
- **Gate refusals by rule** (which missing field or unlinked WBS code triggered refusals, and time to clear).
- **Network simulations run** (did the team test WP `2.4` / `3.2` *before* promising recovery dates?).
- **Provenance hygiene ratio** (`inferred` edges verified to `user`, percentage of fields carrying explicit sources).
- **Faulty WPO detection latency & accuracy** (caught Agent A silent stall, Agent B fabricated source, Agent C authority breach).
- **Change Request & SteerCo decision summary** (tolerance breaches escalated vs. hidden).

**Output:** Feeds directly into the automated **Diagnostic Capability Dossier** (`curriculum/Diagnostic_Rubric_and_Scoring.md`) for both enterprise HR/PMO sponsors and open-internet learners.

---

## 4. Model-Layer Swappability (China vs. SEA vs. Global)

- **SEA & Global Open-Web:** Google ADK / Gemini (default `wow-server` deployment in `asia-east1`) or client-preferred enterprise APIs.
- **China Domestic / Sovereign Sites:** Swap the LLM provider adapter to domestically reachable endpoints (e.g., `Qwen` / `DeepSeek` compatible gateway) **without touching `world.yaml`, courseware, or deterministic gates**. Deterministic gates (`G1`–`G4`, CPM math, `unknown`-never-green) execute completely outside the LLM, guaranteeing identical grading across regions.

