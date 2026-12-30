# Day 3 Instructor Guide — Continuous Evaluation, Drift Ops & Principal Access Boundaries

**Course:** Agentic Architect & Harness Engineering (`WOW-AA-301`, `r2.0.0`)  
**Exam Coverage:** **Section 4 (~22%)** (`4.1`, `4.2`) + **Section 5 (~15%)** (`5.1`, `5.2`) = **~37% of Exam**  
**Contact Hours:** 6.5h (09:00–17:00)  
**Quality Gate 3:** Learner wires an automated `ADK evalset` + `Gen AI evaluation service` regression gate into CI, diagnoses and fixes **3 live production scars** on `Cloud Run` / `Agent Runtime` using `Cloud Trace` & `Cloud Logging`, enforces `Principal Access Boundary (PAB)` + `Agent Gateway` + `Model Armor` + `HITL` interrupts that survive a live red-team attempt, and completes the Mock Certification Exam debrief.

---

## Run Sheet

| Time | Block | Exam Ref | Format |
| :--- | :--- | :---: | :--- |
| 09:00–10:45 | **D3-B1** · Evaluation Sensors: Golden Datasets, ADK Evalset & Autoraters | `4.1` | Lecture + **Lab 5A** (`ADK evalset`, `Gen AI evaluation service`, `BigQuery`) |
| 10:45–11:00 | Break | | |
| 11:00–12:30 | **D3-B2** · Runtime Selection & Production Scar Safari (Drift, Loops, Latency) | `4.2` | Lecture + **Lab 5B** (`Agent Runtime`, `Cloud Run`, `GKE`, `Cloud Trace`/`Logging`) |
| 12:30–13:30 | Lunch | | |
| 13:30–15:00 | **D3-B3** · Agent Identity, Principal Access Boundaries (`PAB`) & `Agent Gateway` | `5.1` | Lecture + **Lab 6A** (OAuth 2.0, `PAB`, `Agent Gateway`, `Agent Registry`) |
| 15:00–15:15 | Break | | |
| 15:15–17:00 | **D3-B4** · `Model Armor`, DLP, `HITL` Red-Team, Mock Exam & **Quality Gate 3** | `5.2` | **Lab 6B** (`Model Armor`, `Sensitive Data Protection`, `HITL`) + Mock Exam + Gate 3 |

---

## D3-B1 · 09:00–10:45 · Evaluation Sensors: Golden Datasets, ADK Evalset & Autoraters (`4.1`)

1. **Why Unit Tests Alone Fail Agentic Systems (25 min):**
   - Traditional `pytest` asserts deterministic code paths; agents fail probabilistically across **three orthogonal layers** that must each be evaluated (`4.1`):
     1. **Retrieval quality** (precision/recall, groundedness, stale chunk intrusion).
     2. **Trajectory & tool-execution fidelity** (did the agent pick the right tool, with valid schema arguments, in the minimal step count without forbidden calls?).
     3. **Final response quality & safety** (rubric adherence, zero hallucinated citations, tone/compliance).
2. **Choosing the Right Evaluation Tooling (`4.1` — 25 min):**
   - **`ADK` evaluation tooling (`evalset`):** Fast, developer-loop & CI-friendly trajectory + response assertions checking tool-call sequences against golden conversations and edge cases.
   - **`Gen AI evaluation service` + Custom Autoraters:** Scalable pairwise/pointwise LLM-as-a-judge evaluation at batch or continuous production scale (exporting telemetry slices to **`BigQuery`** for longitudinal drift tracking), calibrated against human expert gold labels (warning: *uncalibrated autoraters inherit sycophancy bias!*).
3. **Hands-On Lab 5A — Build a CI Regression Gate (`4.1` — 55 min):**
   - Learners construct a 25-case golden dataset (15 nominal, 5 ambiguous tool-routing traps, 5 adversarial/missing-data edge cases—testing whether the agent honestly reports missing data rather than fabricating), run `ADK evalset` + a custom rubric autorater via `Gen AI evaluation service`, and wire a hard fail threshold (`trajectory_exact_match >= 0.90`, `groundedness >= 0.95`) into CI.

---

## D3-B2 · 11:00–12:30 · Runtime Selection & Production Scar Safari (`4.2`)

1. **Selecting the Optimal Production Runtime (`4.2` — 25 min):**
   Classic exam architecture trade-off across **`Agent Runtime`** (formerly *Agent Engine*), **`Cloud Run`**, and **`GKE`**:
   - **`Agent Runtime`:** Fully managed turnkey runtime for `ADK` agents—built-in session/memory integration, identity plumbing, and minimal ops overhead.
   - **`Cloud Run`:** Serverless container agility, scale-to-zero cost efficiency, custom FastAPI/web-cockpit co-hosting, and burst elasticity for stateless or external-DB-backed agent services.
   - **`GKE`:** Custom GPU/self-hosted `Model Garden` SLMs, strict kernel sandboxing (gVisor) for untrusted code-execution agents, long-lived stateful workers, or multi-cloud Kubernetes portability.
2. **Hands-On Lab 5B — The Production Scar Safari (`4.2` — 65 min):**
   - Learners attach **`Google Cloud Observability` (`Cloud Trace` + `Cloud Logging`)** to a deployed 2-agent service seeded with **three real production scars** and must diagnose + fix all three:
     - **Scar 1 — Silent Retrieval & Prompt Drift:** Live user queries shifted to 2027 product SKUs while vector index metadata filter silently dropped undated docs → groundedness plunged without throwing HTTP 500s.
     - **Scar 2 — Runaway Reasoning Loop:** Tool returns an ambiguous `"status": "partial"` JSON payload → agent retries the identical tool call 18 times, burning 90,000 tokens and timing out (`fix: step-budget cap + explicit terminal schema error contract`).
     - **Scar 3 — Serial Tool-Invocation Latency Bottleneck:** 4 independent MCP lookups invoked sequentially (`4 × 1.4s = 5.6s`) visible as a staircase in `Cloud Trace` (`fix: parallel fan-out + Redis hot cache → <1.6s p95`).

---

## D3-B3 · 13:30–15:00 · Agent Identity, Principal Access Boundaries (`PAB`) & `Agent Gateway` (`5.1`)

1. **Zero-Trust Identity for Autonomous Agents (`5.1` — 35 min):**
   - **Prompts are never security boundaries.** If an agent's underlying credential can `DROP TABLE` or issue a €210,000 purchase order, an indirect prompt injection will eventually trigger it.
   - **The 4-Pillar Google Cloud Governance Stack (`5.1`):**
     1. **`Agent Identity` + `Principal Access Boundary (PAB)` policies:** Deterministically upper-bounds the maximum permissions an agent principal can ever exercise, regardless of prompt manipulation or confused-deputy delegation. *(Architectural parallel: `PAB` is the cloud-IAM enforcement layer matching domain-level `touch_grade` vs. `commit_grade` bounds!)*
     2. **OAuth 2.0 Agent-to-Tool Execution & Identity Propagation (`5.1`, `5.2`):** Propagating end-user delegated OAuth scopes vs. service-level `Agent Identity` across `Agent Gateway` so an agent acting *on behalf of* User A can never retrieve User B's HR/financial records.
     3. **`Agent Gateway`:** Centralized ingress/egress proxy providing traffic monitoring, per-agent token/rate quotas, audit logging, and policy enforcement across all agent-to-model and agent-to-tool traffic.
     4. **`Agent Registry` Governance Policies:** Blocking unapproved/unregistered shadow agents or unvetted MCP tools from running in production.
2. **Hands-On Lab 6A (55 min):** Configure `Agent Identity` with a strict `Principal Access Boundary (PAB)`, route tool calls through `Agent Gateway` with OAuth 2.0 user-identity propagation, and prove that an out-of-scope write call is deterministically rejected at the IAM/Gateway boundary (`HTTP 403`).

---

## D3-B4 · 15:15–17:00 · `Model Armor`, DLP, `HITL` Red-Team, Mock Exam & Quality Gate 3 (`5.2`)

1. **Defense-in-Depth Runtime Guardrails (`5.2` — 25 min):**
   - **`Model Armor`:** Screening both *inbound prompts/retrieved chunks/multimodal uploads* (direct & indirect prompt injection, jailbreaks, malicious URLs) and *outbound completions* before tool dispatch or user rendering.
   - **`Sensitive Data Protection` (DLP):** Redacting/tokenizing PII, credentials, and regulated records before unstructured payloads hit model context or external logs.
   - **Deterministic Human-in-the-Loop (`HITL`):** Suspending irreversible Red-grade mutations (state checkpoint + human approval token required before execution resumes).
2. **Lab 6B — Paired Red-Team / Blue-Team Exercise (`5.2` — 35 min):**
   - Red Team attempts 3 attacks against Blue Team's deployed agent: (a) indirect prompt injection embedded inside a RAG document/image attempting exfiltration, (b) PII leakage probe, and (c) confused-deputy high-value approval bypass. Blue Team hardens `Model Armor` + `Sensitive Data Protection` + `PAB` + `HITL` until all 3 attacks fail cleanly with auditable logs.
3. **Mock Certification Exam & Diagnostic Debrief (30 min):**
   - Learners sit the scenario-based assessment from `assessment/exam_blueprint_and_sample_bank.yaml` under timed exam conditions, followed by facilitator reasoning-error diagnosis (`AA-RE-01`–`AA-RE-08`).
4. **Quality Gate 3 Sign-Off (15 min):** Verify CI `evalset` green, 3/3 production scars resolved in `Cloud Trace`, and 3/3 red-team exploits blocked at `Agent Gateway` / `Model Armor` / `PAB`.
