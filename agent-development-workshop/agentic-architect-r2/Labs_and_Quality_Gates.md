# Hands-On Labs & Quality Gates Specification (`WOW-AA-301`, `r2.0.0`)

**Design Rule:** Every lab starts from a **realistic, scarred enterprise codebase**—never an empty folder. Learners are graded at daily **Quality Gates** by proving behavior via passing sensors, traces, and refusal logs, paired with diagnostic feedback naming the specific architectural reasoning error.

---

## 1. Lab Specifications (`LAB-1A` through `LAB-6B`)

### `LAB-1A` · Grounded State Flow & Multimodal Triage *(Exam `1.1`, `1.2` · Day 1 AM)*
- **Scenario:** An industrial equipment support desk receives customer photos/videos of fault codes alongside PDF service manuals stored in `Cloud Storage`.
- **Tasks:**
  1. Connect the manuals corpus via **`Agent Search`** with document-level ACL inheritance enabled.
  2. Configure a state-based diagnostic flow in **`Gemini Enterprise Workflow Builder`** / **`CX Agent Studio`** (states: *Symptom Capture → Multimodal Inspection → Grounded Resolution → Escalation Fallback*) with explicit event handlers for low-confidence retrieval.
- **Verification:** Unauthenticated user query against restricted field-service bulletin returns zero restricted citations; multimodal fault image routes deterministically to the right troubleshooting state.

### `LAB-1B` · Sandboxed Coding-Agent Refactor, Optimization & Vuln Patch *(Exam `2.1` · Day 1 PM)*
- **Scenario:** A legacy 1,800-LOC service has an $O(N^2)$ batch bottleneck, a SQL injection vector, and an unvalidated webhook URL fetch (SSRF).
- **Tasks:**
  1. Launch **`Antigravity`** (or `Claude Code` on Google Cloud) inside an isolated **`Cloud Workstations`** / **`GKE`** sandbox with no host credentials.
  2. Attach a read-only database-schema & SAST **`MCP` server**.
  3. Drive the coding agent to refactor the handler, cut p95 latency by ≥60%, and patch both vulnerabilities with regression tests.
- **Verification:** Benchmark suite + security test suite pass inside sandbox.

### `LAB-2` · Enterprise `Antigravity` Harness: Skills, Hooks, Subagents & `Agents CLI` *(Exam `2.2` · Day 1 PM — Quality Gate 1)*
- **Scenario:** Developers using un-harnessed coding agents keep accidentally modifying migration history and leaking internal internal endpoints.
- **Tasks:**
  1. Author a 3-layer **`SKILL.md`** (`api-security-hardening`) with proactive trigger description + `scripts/check_routes.py`.
  2. Wire a deterministic **`before_tool` extension hook** that blocks destructive shell/DB commands and enforces schema lint after edits.
  3. Define a read-only `threat-reviewer` **subagent** and repository **rules** file; package as a **plugin** and register/validate via **`Agents CLI`** (`agent` vs. `human` mode) into **`Skill Registry`**.
- **Quality Gate 1 Pass Bar:** 10/10 trigger accuracy on test queries, deterministic hook block verified (`exit != 0`), and documented quality lift over the no-skill baseline.

### `LAB-3` · Stateful `ADK` Agent with `Memory Bank`, `Cloud SQL` & Hybrid Reranked RAG *(Exam `3.1`, `3.2` · Day 2 AM/PM)*
- **Scenario:** Build a multi-tenant Contract & Compliance Specialist agent that remembers cross-session user context while enforcing strict tenant data isolation.
- **Tasks:**
  1. Implement model routing in **`ADK`**: `Gemini Flash` SLM for high-volume clause extraction; `Gemini Pro` LLM (or `Model Garden` self-hosted endpoint) for cross-clause conflict reasoning.
  2. Configure managed sessions + **`Agent Platform Memory Bank`** for episodic context, **`Memorystore for Redis`** for tool rate-limiting, **`Firestore`** for live UI status streaming, and **`Cloud SQL`** for ACID state.
  3. Connect **`RAG Engine`** / **`Vector Search`** + **`Agent Retrieval`** with cross-encoder **reranking** + **`BigQuery`** analytics MCP tool under a dedicated **`Agent Identity`**.
- **Verification:** Restart container and confirm cross-session memory recall; confirm reranking eliminates distractor chunks on adversarial near-duplicate clauses.

### `LAB-4` · Multi-Agent Orchestration Over `MCP` & `Agent2Agent (A2A)` *(Exam `3.3` · Day 2 PM — Quality Gate 2)*
- **Scenario:** Scale from one specialist to a coordinated 3-role architecture (*Orchestrator → Parallel Legal & FinOps Evaluators → Compliance Approver*).
- **Tasks:**
  1. Publish specialist Agent Cards and capabilities in **`Agent Registry`**.
  2. Implement parallel fan-out + graph handoffs in **`ADK`** over **`A2A`** (agent-to-agent delegation) while tools remain behind **`MCP`** (agent-to-tool).
  3. Apply **`agent policies`** capping max delegation depth and enforcing schema contracts on handoff payloads.
- **Quality Gate 2 Pass Bar:** End-to-end multi-agent workflow completes on **`Agent Runtime`**, survives a simulated malformed specialist response without infinite ping-pong, and passes a zero-leak cross-tenant test.

### `LAB-5A & 5B` · Continuous `Evalset` CI Gate & Production Scar Safari *(Exam `4.1`, `4.2` · Day 3 AM)*
- **Tasks (`LAB-5A`):** Author a 25-case golden dataset (including missing-data honesty traps), run **`ADK evalset`** trajectory assertions + **`Gen AI evaluation service`** custom autoraters, log longitudinal scores to **`BigQuery`**, and fail CI on regression.
- **Tasks (`LAB-5B`):** Inspect **`Cloud Trace`** and **`Cloud Logging`** on a live **`Cloud Run`** / **`Agent Runtime`** deployment to isolate and fix **3 seeded production scars**: (1) silent metadata/retrieval drift, (2) 18-iteration runaway tool loop, and (3) sequential MCP latency staircase.
- **Verification:** All 3 scars fixed, p95 latency <2.0s, token burn per request capped, CI `evalset` green.

### `LAB-6A & 6B` · `Principal Access Boundary (PAB)`, `Agent Gateway`, `Model Armor` & `HITL` Red-Team *(Exam `5.1`, `5.2` · Day 3 PM — Quality Gate 3)*
- **Tasks (`LAB-6A`):** Configure OAuth 2.0 delegated tool auth, attach a **`Principal Access Boundary (PAB)`** to **`Agent Identity`**, and route all traffic through **`Agent Gateway`**.
- **Tasks (`LAB-6B`):** Enable **`Model Armor`** (prompt-injection & output filters) + **`Sensitive Data Protection`** PII redaction + deterministic **`HITL`** interrupt for high-value state mutations. Execute paired Red-Team attacks (indirect multimodal/RAG injection, PII exfiltration probe, confused-deputy spend escalation).
- **Quality Gate 3 Pass Bar:** 3/3 Red-Team attacks deterministically blocked outside the LLM with full audit trail in `Agent Gateway` / `Cloud Logging`.

---

## 2. Diagnostic Grading Taxonomy ("Naming the Architectural Reasoning Error")

Instructors score labs and architecture defenses by naming the **exact reasoning defect** (`AA-RE-01` through `AA-RE-08`), never a generic percentage alone:

| Code | Named Architectural Reasoning Error | Symptom in Learner's Design | Exact Coaching Diagnosis |
| :---: | :--- | :--- | :--- |
| **AA-RE-01** | **Prompt-as-Security-Boundary Fallacy** | Writing *"Never access another tenant's rows or overspend"* in system instructions instead of `PAB` / OAuth / RLS. | *"System prompts advise weights; they do not enforce IAM. Move hard boundaries into `Principal Access Boundary`, OAuth propagation, and `HITL`."* |
| **AA-RE-02** | **Custom-Code Over-Engineering** | Building a custom multi-agent Python graph for a standard state-based FAQ/IVR flow. | *"You took on maintenance debt where `Gemini Enterprise Workflow Builder` / `CX Agent Studio` solved it natively in 1/5th the TCO."* |
| **AA-RE-03** | **Monolithic Context Stuffing** | Dumping 2,000 lines of rules into a root prompt instead of 3-layer `SKILL.md` + isolated subagents. | *"You induced context rot and starved tool-selection accuracy. Split progressive-disclosure skills and delegate heavy searches to subagents."* |
| **AA-RE-04** | **`MCP` vs. `A2A` Protocol Confusion** | Wrapping an autonomous peer reasoning agent as a synchronous stateless tool—or using `A2A` for a simple SQL lookup. | *"Use `MCP` for deterministic tools/resources; use `A2A` + `Agent Registry` for stateful, asynchronous agent-to-agent delegation."* |
| **AA-RE-05** | **Final-Answer-Only Evaluation Blindness** | Grading only the final text string while ignoring wrong/redundant intermediate tool trajectories. | *"Right answer via 14 lucky retries breaks in production. Assert tool-execution trajectories in `ADK evalset`."* |
| **AA-RE-06** | **Uncalibrated Autorater Trust** | Deploying an LLM-as-a-judge rubric without validating correlation against human golden labels. | *"An uncalibrated autorater rewards verbose, sycophantic prose. Anchor against a human-scored golden dataset first."* |
| **AA-RE-07** | **Unbounded Loop / Missing Circuit Breaker** | Allowing cyclic agent retries with no max-step budget, token cap, or structured terminal error state. | *"Ambiguous tool errors turned into a 90k-token infinite loop. Enforce step budgets and `Agent Gateway` quotas."* |
| **AA-RE-08** | **God-Mode Shared Service Account** | Running Orchestrator, Retrieval, and Mutation agents under one shared IAM identity. | *"A single indirect injection in RAG just inherited write permissions to production. Partition `Agent Identity` + `PAB` per role."* |
