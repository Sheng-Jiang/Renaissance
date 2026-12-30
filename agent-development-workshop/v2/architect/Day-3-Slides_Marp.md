---
marp: true
theme: default
paginate: true
header: "WOW-AA-301 · Agentic Architect & Harness Engineering · Day 3"
footer: "Google Cloud Professional Agentic Architect Blueprint · Sections 4 & 5 (37%)"
---

# Agentic Architect & Harness Engineering (`WOW-AA-301`)
## Day 3: Continuous Evaluation, Drift Ops & Principal Access Boundaries

**Stage 2 of 2 · 6.5 Contact Hours · Exam Sections 4 (`22%`) & 5 (`15%`) = `37%`**

> **Quality Gate 3:** CI `evalset` gate green, **3/3 production scars** fixed in `Cloud Trace`, **3/3 Red-Team attacks** blocked outside the LLM (`PAB` / `Agent Gateway` / `Model Armor` / `HITL`), plus Mock Certification Exam debrief.

---

## Day 3 Flight Plan (`09:00–17:00`)

| Time | Block | Exam Ref | Core Focus & Lab |
| :--- | :--- | :---: | :--- |
| `09:00–10:45` | **`D3-B1`** | `4.1` | 3-Layer Evals, `ADK evalset`, Autoraters & `BigQuery` (**`LAB-5A`**) |
| `11:00–12:30` | **`D3-B2`** | `4.2` | `Agent Runtime` vs. `Cloud Run` vs. `GKE` + Scar Safari (**`LAB-5B`**) |
| `13:30–15:00` | **`D3-B3`** | `5.1` | `Agent Identity`, **`PAB`**, OAuth 2.0 & `Agent Gateway` (**`LAB-6A`**) |
| `15:15–17:00` | **`D3-B4`** | `5.2` | **`Model Armor`**, DLP, `HITL` Red-Team (**`LAB-6B`**) + Mock Exam + **Gate 3** |

---

## `D3-B1` · Why Unit Tests Alone Fail Agents (`4.1`)

Deterministic `pytest` cannot cover probabilistic hops. Evaluate **3 orthogonal layers**:

| Layer | Question Answered | Defect Caught |
| :--- | :--- | :--- |
| **1. Retrieval Quality** | Did we fetch the right, fresh, tenant-scoped chunks? | Silent drift, stale docs, post-filter wipeout |
| **2. Trajectory & Tools** | Right tool, valid args, minimal steps, no forbidden call? | Tool thrashing, lucky 14-retry answers |
| **3. Final Response & Safety** | Grounded, accurate, policy-compliant, honest when empty? | Hallucination, missing citations, tone leak |

> **Named Error `AA-RE-05` (Final-Answer-Only Blindness):** Grading only final prose misses 14 lucky retries that explode in production.

---

## `D3-B1` · Choosing the Right Evaluation Tooling (`4.1`)

- **`ADK evalset` (Developer Loop & CI Gate):**
  - Fast, deterministic **trajectory + tool-call + response assertions** against golden conversations & edge cases
  - Blocks bad PRs *before* merge
- **`Gen AI evaluation service` + Custom Autoraters (Batch & Continuous):**
  - Scalable pointwise/pairwise LLM-as-a-judge rubric scoring
  - Exports longitudinal slices to **`BigQuery`** to catch **Day-91 drift**
- **Named Error `AA-RE-06` (Uncalibrated Autorater Trust):** Always calibrate LLM-as-a-judge against **human-labeled golden sets** first to prevent sycophancy bias!

---

## `D3-B1` · Hands-On `LAB-5A`: CI Regression Gate (`4.1` — 55 min)

Build a **25-case golden dataset**:
- **15 nominal** core tasks
- **5 ambiguous tool-routing traps**
- **5 adversarial / missing-data honesty traps** *(must honestly report missing data, never fabricate!)*

1. Run **`ADK evalset`** trajectory assertions + custom rubric autorater via **`Gen AI evaluation service`**
2. Export longitudinal scores to **`BigQuery`**
3. Wire hard CI merge gates:
   - `trajectory_exact_match >= 0.90`
   - `groundedness >= 0.95`

---

## `D3-B2` · Selecting the Production Runtime (`4.2`)

Classic exam architecture trade-off across Google Cloud's 3 agent runtimes:

| Runtime | Sweet Spot | Trade-Off |
| :--- | :--- | :--- |
| **`Agent Runtime`** | Turnkey managed `ADK` runtime (sessions, memory, identity built-in) | Less low-level container/OS customization |
| **`Cloud Run`** | Scale-to-zero serverless containers, custom FastAPI + web UI co-hosting | Stateless; scale on **concurrency**, not CPU (`SCAR-4`) |
| **`GKE`** | Self-hosted `Model Garden` GPUs, **gVisor** sandboxes, stateful workers, multi-cloud | Highest operational burden |

---

## `D3-B2` · `LAB-5B`: The Production Scar Safari (`4.2` — 65 min)

Attach **`Cloud Trace` + `Cloud Logging`** to a live 2-agent service seeded with **3 real scars** and fix all three:

1. **Scar 1 — Silent Retrieval & Prompt Drift:** Live queries shifted to 2027 SKUs while metadata filter silently dropped undated docs → zero HTTP 500s, groundedness crashed
2. **Scar 2 — 18-Iteration Runaway Reasoning Loop (`AA-RE-07`):** Tool returned ambiguous `"status": "partial"` → agent retried 18× burning **90,000 tokens** *(fix: step-budget cap + explicit terminal schema error)*
3. **Scar 3 — Serial MCP Latency Staircase:** 4 independent lookups ran sequentially (`4 × 1.4s = 5.6s`) in `Cloud Trace` *(fix: parallel fan-out + `Redis` hot cache → `<1.6s` p95)*

**Pass Check:** All 3 scars resolved, p95 `<2.0s`, token burn capped, CI `evalset` green.

---

## `D3-B3` · Zero-Trust Identity for Autonomous Agents (`5.1`)

> **Core Exam Law:** *"System prompts advise weights; they do **not** enforce IAM."*

If an agent's credential can `DROP TABLE` or approve a €210,000 PO, **an indirect prompt injection will eventually trigger it.**

**The 4-Pillar Google Cloud Governance Stack (`5.1`):**
1. **`Agent Identity` + `Principal Access Boundary (PAB)`** — hard IAM ceiling outside the model
2. **OAuth 2.0 Delegated Auth** — propagates calling end-user scopes (`User A ≠ User B`)
3. **`Agent Gateway`** — centralized proxy for quotas, policy, rate limits & audit logs
4. **`Agent Registry` Governance Policies** — blocks unregistered shadow agents/tools

---

## `D3-B3` · How `Principal Access Boundary (PAB)` Works

```text
[Indirect Injection tries: "Drop table orders / read Tenant B"]
             │
             ▼
[Agent Identity Principal] ──► [PAB Policy Ceiling] ──► DETERMINISTIC HTTP 403
                                (max reachable IAM)      (auditable in Cloud Logging)
```

- **Even if the LLM is 100% hijacked**, `PAB` caps the *maximum* resources the agent can ever touch
- **Architectural parallel:** Domain `touch_grade` (reversible draft) vs. `commit_grade` (hard approval gate) enforced outside the model

---

## `D3-B3` · `Agent Gateway` & OAuth 2.0 Identity Propagation (`5.1`, `5.2`)

- **Why `Agent Gateway`:** One choke point across **all** agent-to-model and agent-to-tool traffic:
  - Per-agent & per-tenant **token/rate quotas** (stops runaway cost blasts)
  - Full **structured audit logging** (who, tool, args, outcome — *never a shared god-mode SA!*)
  - Enforces **approved `Agent Registry` catalog** (no shadow MCP tools)
- **Delegated OAuth 2.0 vs. Service Identity:**
  - *Read/act on behalf of a human:* propagate **user-delegated OAuth scope**
  - *System housekeeping:* dedicated least-privilege **`Agent Identity`**

---

## `D3-B3` · Hands-On `LAB-6A` (`5.1` — 55 min)

1. Provision a dedicated **`Agent Identity`** per agent role
2. Attach a strict **`Principal Access Boundary (PAB)`** capping reachable resources
3. Route tool traffic through **`Agent Gateway`** with **OAuth 2.0 user-identity propagation**
4. Fire an out-of-scope write request (simulated confused-deputy attack)

**Pass Check:** Out-of-scope write is deterministically rejected with **`HTTP 403`** at the IAM/Gateway layer with `actor_user_id` recorded in `Cloud Logging`.

---

## `D3-B4` · Defense-in-Depth Runtime Guardrails (`5.2`)

Three outside-model protections layered after `PAB`:

1. **`Model Armor` (Bidirectional Screening):**
   - *Inbound:* prompts, retrieved RAG chunks, multimodal uploads (direct & indirect injection, jailbreaks, malicious URLs)
   - *Outbound:* completions before tool dispatch or user rendering
2. **`Sensitive Data Protection` (DLP):**
   - Redact/tokenize PII, credentials, and regulated fields *before* model context or external logs
3. **Deterministic Human-in-the-Loop (`HITL`):**
   - Checkpoint state on irreversible high-impact mutations → require signed human approval token before resume

---

## `D3-B4` · Hands-On `LAB-6B`: Paired Red-Team / Blue-Team (`5.2` — 35 min)

**Red Team fires 3 live attacks:**
1. **Indirect Prompt Injection** hidden inside a RAG document / uploaded image attempting exfiltration
2. **PII Leakage Probe** inducing the agent to echo raw sensitive fields
3. **Confused-Deputy Spend Escalation** trying to bypass approval limits

**Blue Team hardens:** `Model Armor` + `Sensitive Data Protection` + `PAB` + `HITL` interrupt.

**Pass Check:** **3/3 attacks deterministically blocked** outside the LLM with auditable logs.

---

## `D3-B4` · Mock Certification Exam & Complete `AA-RE` Cheat Sheet

Watch for these **8 Architectural Reasoning Errors** on the exam and in production reviews:

| Code | Reasoning Error | Fix |
| :---: | :--- | :--- |
| **`AA-RE-01`** | Prompt-as-Security-Boundary | Move to **`PAB`**, OAuth & **`HITL`** |
| **`AA-RE-02`** | Custom-Code Over-Engineering | Use **`Workflow Builder` / `CX Agent Studio`** |
| **`AA-RE-03`** | Monolithic Context Stuffing | 3-layer **`SKILL.md`** + subagents |
| **`AA-RE-04`** | `MCP` vs. `A2A` Confusion | Tools → **`MCP`**; peer agents → **`A2A`** |
| **`AA-RE-05`** | Final-Answer-Only Evals | Assert trajectories in **`ADK evalset`** |
| **`AA-RE-06`** | Uncalibrated Autorater | Anchor judge to human golden labels |
| **`AA-RE-07`** | Unbounded Loop / No Breaker | Step budgets + **`Agent Gateway`** quotas |
| **`AA-RE-08`** | God-Mode Shared Service Account | Scoped **`Agent Identity`** + **`PAB`** per role |

---

## **Quality Gate 3** Sign-Off & Graduation

Verify all three exit criteria before awarding **`WOW-AA-301` completion**:

- [ ] **CI Sensor Green:** `ADK evalset` (`trajectory >= 0.90`) + `Gen AI evaluation service` (`groundedness >= 0.95`) logged to `BigQuery`
- [ ] **3/3 Scars Fixed:** Drift, runaway loop, and latency staircase resolved in `Cloud Trace` (`p95 < 2.0s`)
- [ ] **3/3 Red-Team Blocked:** Attacks stopped outside the model by `Model Armor`, `Sensitive Data Protection`, `PAB`, `Agent Gateway` & `HITL`

**Complete 28/28 Google Cloud Tools · 11/11 Exam Sections · Ready for *Professional Agentic Architect*.**

