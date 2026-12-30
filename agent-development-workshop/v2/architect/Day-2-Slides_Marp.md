---
marp: true
theme: default
paginate: true
header: "WOW-AA-301 · Agentic Architect & Harness Engineering · Day 2"
footer: "Google Cloud Professional Agentic Architect Blueprint · Section 3 (33%)"
---

# Agentic Architect & Harness Engineering (`WOW-AA-301`)
## Day 2: Custom `ADK` Architecture, Domain RAG & Multi-Agent Protocols

**Stage 2 of 2 · 6.5 Contact Hours · Largest Single Exam Domain (`33%`)**
**Exam Coverage:** Section `3.1` + `3.2` + `3.3`

> **Quality Gate 2:** Ship a 2-agent **`ADK`** workflow with `Memory Bank`, `Skill/Agent Registry`, tenant-isolated reranked RAG, and authenticated **`MCP` + `A2A`** handoffs passing a cross-tenant leak test.

---

## Day 2 Flight Plan (`09:00–17:00`)

| Time | Block | Exam Ref | Core Focus & Lab |
| :--- | :--- | :---: | :--- |
| `09:00–10:15` | **`D2-B1`** | `3.1` | 3-Axis Model Economics (`Gemini` LLM vs. SLM, SaaS vs. `Model Garden` OSS) |
| `10:30–12:15` | **`D2-B2`** | `3.1` | Stateful **`ADK`**, `Memory Bank`, Data Stratification & `Skill Registry` (**`LAB-3 P1`**) |
| `13:15–15:00` | **`D2-B3`** | `3.2` | `RAG Engine`, Reranking, `BigQuery` MCP, **`Agent Identity`** & `Agent Registry` (**`LAB-3 P2`**) |
| `15:15–17:00` | **`D2-B4`** | `3.3` | **`MCP` vs. `A2A`**, Topologies, `agent policies` (**`LAB-4`**) + **Quality Gate 2** |

---

## `D2-B1` · The 3-Axis Model Selection Matrix (`3.1`)

Never default blindly to the largest frontier model on every hop:

1. **Reasoning Depth vs. Cost/Latency:**
   - **Frontier LLM (`Gemini Pro` tier):** Ambiguous planning, cross-document conflict arbitration, final synthesis
   - **SLM (`Gemini Flash` / `Flash-Lite` / 8B–27B):** High-volume extraction, routing, formatting (**10×–25× cheaper**, `<400ms` TTFT)
2. **Managed SaaS vs. Self-Hosted OSS (`Model Garden` on `GKE`):**
   - **SaaS (`Gemini LLMs` on Vertex):** Zero infra ops, burst elasticity, managed SLAs
   - **Self-Hosted OSS (`Gemma`, `Qwen`, `Llama`):** Sovereign/air-gapped residency, custom LoRA/DPO weights, high-utilization fixed GPU economics

---

## `D2-B1` · Model Routing Architecture Pattern

```text
Incoming Request
   │
   ▼
[Router: Gemini Flash-Lite / SLM]  ── simple lookup / extraction ──► Cheap Fast Path
   │
   └── ambiguous / multi-clause conflict ──► [Gemini Pro / Specialist OSS Endpoint]
```

**FinOps Exercise (30 min):** Defend model + hosting + token break-even for:
1. **10,000-RPS telemetry classifier** → SLM / distilled model (SaaS or fixed GPU)
2. **Sovereign healthcare claims reviewer** → Self-hosted OSS in `Model Garden` / VPC
3. **Cross-repo migration planner** → Frontier LLM with coding-agent harness

---

## `D2-B2` · `ADK` Core Primitives & Callbacks (`3.1`)

Why **`ADK` (`Agent Development Kit`)** replaces ad-hoc prompt loops:

- **Typed agent definitions:** Explicit model, instruction, tools, sub-agents, and output schemas
- **Deterministic lifecycle callbacks:**
  - `before_model` / `after_model` (context shaping, redaction, telemetry)
  - `before_tool` / `after_tool` (schema checks, rate limits, policy blocks)
- **Local-to-cloud parity:** Run & debug locally with exact same graph before deploying to **`Agent Runtime`** or **`Cloud Run`**

> *Callback to Stage 1 (`SCAR-3`): hard rules stay in deterministic code, never skippable prompts.*

---

## `D2-B2` · State & Memory Stratification (Classic Exam Discriminator!)

Match every Google Cloud store to its **exact** state job:

| Service | State Role | When to Choose |
| :--- | :--- | :--- |
| **`Memory Bank` + Sessions** | Conversational & episodic memory | Turn history + extracted long-term user/workflow preferences |
| **`Memorystore for Redis`** | Hot ephemeral cache & locks | Sub-ms response cache, distributed tool rate-limit locks, stream state |
| **`Firestore`** | Reactive document/event state | Low-latency real-time UI cockpit & status updates |
| **`Cloud SQL` (PostgreSQL)** | ACID system of record | Transactional approvals, agreements, relational audit trails |

---

## `D2-B2` · `Skill Registry` & `Agents CLI` Integration (`3.1`)

Fighting **"integration amnesia"** across enterprise FDE pods:

- Publish vetted, versioned skills into **`Skill Registry`** rather than copy-pasting markdown between repos
- Pull & verify skills via **`Agents CLI`**:
  - **`agent` mode:** deterministic structured output for CI and autonomous pipelines
  - **`human` mode:** readable diff & approval prompt for operators
- Pair with Stage 1 lesson (`Bid2` Case B): *a registered skill is only trusted when backed by a failing-red verification test*

---

## `D2-B2` · Hands-On `LAB-3` Part 1 (`3.1` — 50 min)

**Scenario:** Multi-tenant Contract & Compliance Specialist remembering cross-session preferences with strict tenant isolation.

1. Wire **model routing in `ADK`**: `Gemini Flash` for clause extraction → `Gemini Pro` (or `Model Garden` endpoint) for conflict reasoning
2. Configure **4 state tiers**: managed sessions + **`Memory Bank`**, **`Memorystore for Redis`** rate-limit locks, **`Firestore`** live UI status, **`Cloud SQL`** ACID approvals
3. Pull a shared capability from **`Skill Registry`** via **`Agents CLI`**

**Check:** Restart the container and confirm cross-session episodic memory survives via `Memory Bank`.

---

## `D2-B3` · Production RAG Beyond Naive Cosine (`3.2`)

Four upgrades over prototype chunk-and-embed:

1. **Structural Chunking:** Split on headers, clauses, and table boundaries — never blind 500-token slices
2. **Hybrid Retrieval:** Dense vectors (**`RAG Engine`** / **`Vector Search`**) + lexical BM25 for exact SKUs, clause IDs, and contract codes
3. **Cross-Encoder Reranking (**`Agent Retrieval`**):** Cut "top-K distraction" where near-duplicate irrelevant chunks poison tool selection
4. **Metadata Pre-Filtering:** Push `tenant_id` & `effective_date` *inside* the vector scan (*remember Stage 1 `SCAR-6`: post-filtering wipes out selective slices!*)

---

## `D2-B3` · Structured + Unstructured Grounding (`BigQuery` + `RAG`)

Real enterprise questions span **both** PDFs and tabular ledgers:

```text
                ┌──► [Agent Retrieval / Vector Search]  ──► Contract PDFs (Cloud Storage)
[ADK Agent] ────┤
                └──► [BigQuery MCP Tool (read-only SQL)] ──► Spend, SLAs & Invoice Ledgers
```

- **Never** dump 100,000 CSV rows into a vector index expecting exact `SUM()` arithmetic
- Route exact aggregations & trend queries to **`BigQuery`** via a governed read-only **`MCP`** tool
- Route policy semantics & citations to **`Vector Search`** / **`RAG Engine`**

---

## `D2-B3` · `Agent Identity` & The Reuse Layer (`3.2`)

```text
[Orchestrator Agent]  ── Agent Identity A (read-only routing)
[Retrieval Agent]     ── Agent Identity B (tenant-scoped Vector Search + BigQuery)
[Approval Agent]      ── Agent Identity C (Cloud SQL write + HITL gate)
```

- **Named Error `AA-RE-08` (God-Mode Shared Service Account):** Running all agents under one shared IAM identity turns *any* RAG prompt injection into production write access
- **`Agent Registry` + Custom `MCP` Servers:** Wrap `Cloud SQL`, `BigQuery`, and SaaS APIs once into vetted, discoverable `MCP` servers under scoped **`Agent Identity`**

---

## `D2-B3` · Hands-On `LAB-3` Part 2 (`3.2` — 45 min)

1. Connect **`Agent Retrieval` / `Vector Search`** with **cross-encoder reranking** over multi-tenant contract clauses
2. Attach a custom **`Cloud SQL` + `BigQuery` `MCP` server** registered in **`Agent Registry`**
3. Bind a dedicated, least-privilege **`Agent Identity`** principal to the specialist agent

**Check:** Adversarial near-duplicate clause distractors drop out after reranking; Tenant B query against Tenant A records returns **0 leaked rows**.

---

## `D2-B4` · `MCP` vs. `Agent2Agent (A2A)` Boundary (`3.3`)

One of the highest-yield exam discriminators:

| Dimension | **`MCP`** (Agent ↔ Tool / Resource) | **`A2A`** (Agent ↔ Agent) |
| :--- | :--- | :--- |
| **Connects** | Agent to deterministic tools, APIs, DB schemas | Autonomous peer/specialist agents (across teams/runtimes) |
| **Discovery** | Tool schemas / `MCP` server manifest | **Agent Cards** published in **`Agent Registry`** |
| **Execution** | Typically synchronous typed call | Task lifecycle states, async streaming artifacts |
| **Anti-Pattern** | Wrapping a peer reasoning agent as a stateless tool | Using `A2A` for a simple SQL lookup |

> **Named Error `AA-RE-04`:** Confusing `MCP` (tool connectivity) with `A2A` (autonomous delegation).

---

## `D2-B4` · Choosing Multi-Agent Topologies (`3.3`)

Three canonical orchestration patterns in **`ADK`** & **`Agent Runtime`**:

1. **Sequential Pipeline:** Deterministic stages (`Extract → Validate → Summarize`) — predictable, sum of latencies
2. **Parallel Fan-Out / Gather:** Independent domain reviews (`Legal ∥ FinOps ∥ Security`) — cuts p95 latency **~3×**; requires explicit conflict-merge rule
3. **Graph / Supervisory Loop:** Cyclic state machine with conditional routing, **retry budgets**, and **`agent policies`** escalation

> *Remember `EP01` & Stage 1: never parallelize unverified inner loops.*

---

## `D2-B4` · Preventing Agent Ping-Pong with `agent policies`

Multi-agent failure modes to design against **before** shipping:

- **Infinite Debate Loop:** Two peer agents politely asking each other to "double check" forever → enforce **max delegation depth** in **`agent policies`**
- **Schema Drift on Handoff:** Specialist returns prose instead of typed artifact → validate handoff JSON contract before passing upstream
- **Silent Partial Failure:** One parallel branch times out → surface explicit `DEGRADED_BRANCH` flag, never silently approve

---

## `D2-B4` · Hands-On `LAB-4` & **Quality Gate 2** (`3.3` — 60 min)

Scale to a 3-role architecture: ***Orchestrator → Parallel Legal & FinOps Evaluators → Compliance Approver***

1. Publish specialist **Agent Cards** in **`Agent Registry`**
2. Wire parallel fan-out + handoffs in **`ADK`** over **`A2A`** (while tools stay behind **`MCP`**)
3. Enforce **`agent policies`** capping max delegation depth and handoff JSON schemas
4. Deploy onto **`Agent Runtime`**

**Quality Gate 2 Pass Bar:**
- Parallel `A2A` handoff finishes inside latency budget
- Malformed specialist payload triggers structured retry/fallback (no infinite ping-pong)
- Cross-tenant test (Tenant B → Tenant A vectors/SQL) returns **`0` leaked rows**

---

## Day 2 Synthesis: Avoid These Two Reasoning Errors

- **`AA-RE-04` (`MCP` vs. `A2A` Confusion):** Tools → **`MCP`**; peer autonomous agents → **`A2A` + `Agent Registry`**
- **`AA-RE-08` (God-Mode Shared Service Account):** Give every specialist role its own least-privilege **`Agent Identity`**

**Tomorrow (Day 3 — Sections 4 & 5, `37%` of Exam):**
- **`ADK evalset`** & **`Gen AI evaluation service`** CI gates (`BigQuery` drift tracking)
- Production Scar Safari in **`Cloud Trace` / `Cloud Logging`** (`Agent Runtime` vs. `Cloud Run` vs. `GKE`)
- **`Principal Access Boundary (PAB)`**, **`Agent Gateway`**, **`Model Armor`**, **`Sensitive Data Protection`**, **`HITL`** Red-Team + Mock Exam (**Quality Gate 3**)

