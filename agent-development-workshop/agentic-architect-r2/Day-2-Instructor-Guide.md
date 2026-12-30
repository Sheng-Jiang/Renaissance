# Day 2 Instructor Guide — Custom ADK Architecture, Domain RAG & Multi-Agent Protocols

**Course:** Agentic Architect & Harness Engineering (`WOW-AA-301`, `r2.0.0`)  
**Exam Coverage:** **Section 3 (~33% — Largest Single Domain on the Exam!)** (`3.1`, `3.2`, `3.3`)  
**Contact Hours:** 6.5h (09:00–17:00)  
**Quality Gate 2:** Learner ships a 2-agent **ADK** workflow (`Planner/Triage` + `Compliance/Retrieval Specialist`) backed by managed session/memory, `Skill Registry` & `Agent Registry`, tenant-isolated `Vector Search`/`Agent Retrieval` with reranking, and authenticated **`MCP` + `Agent2Agent (A2A)`** handoffs—passing a cross-tenant isolation check.

---

## Run Sheet

| Time | Block | Exam Ref | Format |
| :--- | :--- | :---: | :--- |
| 09:00–10:15 | **D2-B1** · Model Economics & Architecture Selection | `3.1` | Lecture + decision matrix (`Gemini`, `Model Garden`, LLM vs. SLM) |
| 10:15–10:30 | Break | | |
| 10:30–12:15 | **D2-B2** · Stateful ADK Agents: Sessions, Memory Bank & Skill Registry | `3.1` | Lecture + **Lab 3 (Part 1)** (`ADK`, `Memory Bank`, `Cloud SQL`, `Firestore`, `Redis`, `Agents CLI`) |
| 12:15–13:15 | Lunch | | |
| 13:15–15:00 | **D2-B3** · Enterprise RAG, Reranking, Agent Identity & Custom MCP | `3.2` | Lecture + **Lab 3 (Part 2)** (`RAG Engine`, `Vector Search`, `Agent Identity`, `BigQuery`) |
| 15:00–15:15 | Break | | |
| 15:15–17:00 | **D2-B4** · Multi-Agent Orchestration (`MCP` + `A2A`) & **Quality Gate 2** | `3.3` | **Lab 4** (`Agent Registry`, `Agent Runtime`, `A2A`, `agent policies`) + Gate 2 |

---

## D2-B1 · 09:00–10:15 · Model Economics & Architecture Selection (`3.1`)

1. **The Three-Axis Model Selection Matrix (`3.1` — 45 min):**
   Every Section `3.1` architecture scenario on the exam tests trade-offs across **cost, latency, data residency/security, and reasoning depth**:
   - **Frontier LLM (`Gemini Pro / Ultra` tier) vs. SLM (`Gemini Flash / Flash-Lite` or fine-tuned 8B–27B):** Use frontier LLMs for ambiguous planning, complex synthesis, and edge-case arbitration; route high-volume classification, extraction, and deterministic tool-formatting to SLMs (often 10×–25× cheaper and <400ms TTFT).
   - **Managed SaaS API (`Gemini LLMs` on Vertex) vs. Self-Hosted / OSS (`Model Garden` on `GKE` / GPU nodes):** Choose SaaS for rapid elasticity, zero infra ops, and managed SLAs; choose self-hosted OSS (`Gemma`, `Qwen`, `Llama` via `Model Garden`) when hard sovereign/air-gapped residency, custom LoRA/DPO weights, or fixed high-utilization GPU economics dominate.
2. **Case Walkthrough (30 min):** Given 3 realistic workloads (10,000-RPS telemetry classifier, sovereign-regulated healthcare claims reviewer, cross-repo architectural migration planner), teams defend model + hosting choices and compute token FinOps break-even.

---

## D2-B2 · 10:30–12:15 · Stateful ADK Agents: Sessions, Memory Bank & Skill Registry (`3.1`)

1. **ADK (`Agent Development Kit`) Core Primitives (30 min):**
   - Why `ADK` replaced ad-hoc prompt wrappers: typed agent definitions, deterministic lifecycle callbacks (`before_model`, `before_tool`, `after_tool`—note from production: *keep hard security enforcement in the execution layer, never solely in a skippable prompt!*), and native local-to-cloud parity.
2. **State & Memory Stratification (`3.1` — 25 min):**
   Map each Google Cloud storage service to its exact state job (classic exam discriminator!):
   - **Managed Sessions & `Agent Platform Memory Bank`:** Turn-by-turn conversational session state + extracted long-term episodic/semantic user & workflow memories across sessions.
   - **`Memorystore for Redis`:** Sub-millisecond hot cache, distributed tool-call rate-limit locks, and ephemeral streaming state.
   - **`Firestore`:** Low-latency document/event state for real-time reactive UI cockpits.
   - **`Cloud SQL` (PostgreSQL):** Transactional system-of-record state, ACID agreements/approvals, and relational audit trails.
3. **Lab 3 (Part 1 — 50 min):** Build a core `ADK` agent wired to `Memory Bank` + `Cloud SQL` transactional state, pull a shared capability from **`Skill Registry`** via **`Agents CLI`** (demonstrating `agent` vs. `human` CLI output/approval modes).

---

## D2-B3 · 13:15–15:00 · Enterprise RAG, Reranking, Agent Identity & Custom MCP (`3.2`)

1. **Production RAG Beyond Naive Cosine Similarity (`3.2` — 35 min):**
   - **`RAG Engine`**, **`Agent Retrieval`**, and **`Vector Search`**: chunking structural boundaries (tables/headers, not blind 500-token slices), choosing domain-appropriate embedding models, **hybrid lexical + dense retrieval**, and **cross-encoder reranking** to prevent "top-K distraction" where irrelevant chunks poison tool selection.
   - Structured enterprise analytics grounding: pairing `Vector Search` over `Cloud Storage` PDFs with governed SQL/semantic queries against **`BigQuery`**.
2. **`Agent Identity` & The Reuse Layer (`Agent Registry` + `MCP` — 25 min):**
   - **Never share a god-mode service account across agents!** Bind distinct **`Agent Identity`** principals per agent role.
   - Publishing prebuilt and custom **`MCP` servers** (wrapping `Cloud SQL`, `BigQuery`, and third-party SaaS APIs) into **`Agent Registry`** so internal FDE pods reuse vetted integrations instead of writing one-off glue (fighting "integration amnesia").
3. **Lab 3 (Part 2 — 45 min):** Attach `Agent Retrieval` / `Vector Search` (with reranking enabled) + a custom `Cloud SQL` `MCP` server to the `ADK` agent under a least-privilege `Agent Identity`, and verify tenant isolation.

---

## D2-B4 · 15:15–17:00 · Multi-Agent Orchestration (`MCP` + `A2A`) & Quality Gate 2 (`3.3`)

1. **`MCP` vs. `Agent2Agent (A2A)` — Know the Boundary (`3.3` — 25 min):**
   - **`MCP` (Agent ↔ Tool / Resource):** Connects an agent to deterministic tools, schemas, and data sources.
   - **`A2A` (Agent ↔ Agent):** Connects autonomous peer/specialist agents (potentially across different teams, runtimes, or frameworks) via Agent Cards discovered in **`Agent Registry`**, task lifecycle states, and streaming artifact exchange.
2. **Choosing the Right Topology in `ADK` & `Agent Runtime` (20 min):**
   - **Sequential pipeline:** Deterministic multi-stage processing (e.g., Extract → Validate → Summarize).
   - **Parallel fan-out / gather:** Independent domain checks (e.g., Legal + FinOps + Security risk scan running concurrently to cut p95 latency 3×).
   - **Graph / Supervisory loop:** Cyclic state machine with conditional routing, retry budgets, and escalation policies (`agent policies`).
3. **Hands-On Lab 4 & Quality Gate 2 (60 min):**
   - See `Labs_and_Quality_Gates.md` (`LAB-4`). Stand up a 2-agent `ADK` topology discovering a specialist via `Agent Registry` and delegating a task over **`A2A`** while enforcing `agent policies` and `Agent Identity` scoping.
   - **Quality Gate 2 Check:** (1) Parallel/A2A handoff completes within latency budget; (2) malformed payload triggers structured retry/fallback rather than infinite chat ping-pong; (3) Tenant B query against Tenant A vector/SQL records returns `0` leaked rows.
