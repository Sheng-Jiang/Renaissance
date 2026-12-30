---
marp: true
theme: default
paginate: true
header: "WOW-AA-301 · Agentic Architect & Harness Engineering · Day 1"
footer: "Google Cloud Professional Agentic Architect Blueprint · Sections 1 & 2 (30%)"
---

# Agentic Architect & Harness Engineering (`WOW-AA-301`)
## Day 1: Triage, Enterprise Grounding & Coding-Agent Harnesses

**Stage 2 of 2 (follows [`WOW-AF-201`](../foundation/README.md)) · 6.5 Contact Hours**
**Exam Coverage:** Section 1 (~13%) + Section 2 (~17%) = **~30% of Exam**

> **Quality Gate 1:** Ship a sandboxed `Antigravity` plugin (`MCP` + `SKILL.md` + deterministic `before_tool` hook + read-only subagent) validated with `Agents CLI` and proven against a no-skill baseline.

---

## Day 1 Flight Plan (`09:00–17:00`)

| Time | Block | Exam Ref | Core Focus & Lab |
| :--- | :--- | :---: | :--- |
| `09:00–10:30` | **`D1-B1`** | `1.1` | 87/13 blueprint, Agentic Triage & `Workflow Builder` / `CX Agent Studio` |
| `10:45–12:00` | **`D1-B2`** | `1.2` | `Gemini Enterprise`, `Agent Search` ACLs & Multimodal Ingestion (**`LAB-1A`**) |
| `13:00–14:45` | **`D1-B3`** | `2.1` | Sandboxed `Antigravity` / `Claude Code`, `MCP` & Vuln Patching (**`LAB-1B`**) |
| `15:00–17:00` | **`D1-B4`** | `2.2` | **`EP01` (Lauren Tan)** + `Antigravity` Harness (**`LAB-2`**) + **Quality Gate 1** |

---

## `D1-B1` · The 87 / 13 Reality Check

Why senior engineers still fail production agent builds:

- **~13%** of the Google *Professional Agentic Architect* exam covers **low-code tools & prompting**
- **~87%** covers **coding-agent harnesses, custom `ADK` / `MCP` / `A2A`, continuous `evalset` ops, and outside-model governance**

```text
Production Agent = Model + Harness (Guides + Sensors) + Outside-Model Governance
```

> *Amateurs keep rewriting prompts. Architects engineer the harness.*

---

## `D1-B1` · Architectural Triage: Four Tiers (`1.1`)

Always pick the **lowest-complexity tier** that satisfies latency, determinism, and compliance:

| Tier | Tooling | Use When |
| :--- | :--- | :--- |
| **0 · No LLM** | SQL / regex / rules engine | Exact deterministic calculation or validation |
| **1 · Low-Code** | **`Workflow Builder`** / **`CX Agent Studio`** | Standard FAQ, IVR, branching support triage |
| **2 · Coding Agent** | **`Antigravity`** / `Claude Code` (sandboxed) | Repo refactors, migrations, vuln patches |
| **3 · Custom Graph** | **`ADK`** + `MCP` + `A2A` + `Agent Runtime` | Custom state machines, loops, multi-tenant SLA |

> **Named Error `AA-RE-02` (Custom-Code Over-Engineering):** Writing Python `ADK` boilerplate for a flow `Workflow Builder` delivers in 1/5th the TCO.

---

## `D1-B1` · State-Based Low-Code Mechanics (`1.1`)

Inside **`Gemini Enterprise Workflow Builder`** and **`CX Agent Studio`**:

- **Pages (States):** Discrete conversation/workflow phases with scoped tool availability
- **Transition Routes:**
  - **Deterministic condition routes** (`status == "APPROVED"`) → fast, predictable, zero drift
  - **LLM intent/event routes** → ambiguous natural-language branching only
- **Event Handlers:** Explicit handling for `no-match`, `timeout`, and `tool-error`
- **Where In-Console Prompts Work vs. Fail:**
  - *Work:* Intent disambiguation, tone, few-shot classification
  - *Fail:* Hard security rules, cross-tenant isolation, financial caps → **Day 3 `PAB` & `Model Armor`!**

---

## `D1-B1` · Quick Triage Drill (5 Enterprise Scenarios)

Decide Tier `0 / 1 / 2 / 3` and defend **unit cost + failure blast radius**:

1. Omnichannel order-status IVR checking shipping status → **Tier 1 (`CX Agent Studio`)**
2. 400k-LOC legacy Java SSRF & SQL-injection remediation → **Tier 2 (Sandboxed `Antigravity`)**
3. Multimodal factory camera fault triage + manuals citation → **Tier 1 + `Agent Search` (`LAB-1A`)**
4. Tax-bracket rounding calculation on invoice totals → **Tier 0 (Pure deterministic code!)**
5. Multi-tenant Legal + FinOps parallel contract approval → **Tier 3 (`ADK` + `A2A`, Day 2)**

---

## `D1-B2` · Enterprise Grounding & ACL Inheritance (`1.2`)

Connecting proprietary data in **`Gemini Enterprise`** + **`Agent Search`**:

```text
User (OIDC/JWT) ──► Agent Search (ACL pre-filter) ──► Grounded Chunks ──► Gemini LLM
                          ▲
                  Restricted docs filtered BEFORE context window!
```

- **Non-negotiable Exam Rule:** Document-level **ACL inheritance** runs *before* retrieval chunks ever reach the prompt
- **Zero-trust grounding:** Always enforce inline citations pointing back to canonical source URIs
- **Callback to Stage 1 (`SCAR-2`):** Empty retrieval (`0` rows) must trigger explicit escalation—never silent fallback

---

## `D1-B2` · Multimodal Unstructured Pipelines (`1.2`)

Ingesting **images, audio, and video** from **`Cloud Storage`** into agent workflows:

- Store raw binary assets in **`Cloud Storage`** (signed/IAM-scoped access, lifecycle retention rules)
- Watch the **3 production hazards** of multimodal inputs:
  1. **Missing timestamps** on audio/video chunks break auditability
  2. **Silent truncation** on long clips or dense tables (*Stage 1 `SCAR-7A`*)
  3. **Indirect prompt injection** hidden inside pixels or embedded PDF text (*Stage 1 `SCAR-7B` → Day 3 `Model Armor`*)

---

## `D1-B2` · Guided `LAB-1A` (`1.1`, `1.2` — 30 min)

**Scenario:** Industrial equipment support desk receiving fault-code photos/videos alongside PDF manuals in **`Cloud Storage`**.

1. Index manuals in **`Agent Search`** with **document-level ACL inheritance** enabled
2. Build a state-based flow in **`Workflow Builder`** / **`CX Agent Studio`**:
   *Symptom Capture → Multimodal Inspection → Grounded Resolution → Escalation Fallback*
3. Add explicit event handlers for low-confidence / empty retrieval

**Pass Check:** Unauthenticated query against restricted field-service bulletin returns **zero** restricted citations; fault image routes deterministically to the right troubleshooting state.

---

## `D1-B3` · Why Unsandboxed Coding Agents Scare CISOs (`2.1`)

Autonomous coding agents (**`Antigravity`**, `Claude Code` on Google Cloud) execute **shell commands, network calls, and file writes**.

| Risk | Unsandboxed Laptop | Enterprise Sandbox (`2.1`) |
| :--- | :--- | :--- |
| **Credentials** | Full dev `.env`, SSH keys, prod kubeconfig | Ephemeral IAM service account; zero host creds |
| **Network** | Unrestricted internet & corp LAN | **`Cloud Workstations`** VPC-SC perimeter |
| **Isolation** | Shared OS kernel & filesystem | **`GKE`** pods with **gVisor**, NetPol & quotas |
| **Blast Radius** | Laptop + prod DB | Disposable container destroyed post-task |

> **Exam Rule:** Never run autonomous coding agents with direct production credentials on developer laptops.

---

## `D1-B3` · `MCP` vs. Skills — Connectivity vs. Judgment (`2.1`)

Keep the boundary razor sharp:

- **`MCP` Server (Connectivity & Typed Tools):**
  - *What* the agent can touch: read-only `Cloud SQL` schema inspector, SAST scanner, issue tracker, internal docs
  - Provides typed JSON schemas and deterministic execution
- **Skill (`SKILL.md`, Procedural Judgment):**
  - *How* and *when* the agent uses those tools to complete a domain workflow safely

> *MCP gives hands. Skills teach craft.*

---

## `D1-B3` · Hands-On `LAB-1B` (`2.1` — 55 min)

**Scenario:** Scarred 1,800-LOC FastAPI service with an $O(N^2)$ batch bottleneck, SQL string-interpolation vector, and unvalidated SSRF webhook fetch.

1. Launch **`Antigravity`** (or `Claude Code`) inside an isolated **`Cloud Workstations` / `GKE`** sandbox
2. Attach a read-only database-schema & SAST **`MCP` server**
3. Complete 3 timed tasks:
   - **Refactor** the tangled synchronous handler into typed async layers
   - **Optimize** the $O(N^2)$ loop (cut p95 latency by ≥60%)
   - **Patch** both SQLi & SSRF vulnerabilities with regression tests

**Pass Check:** Benchmark suite + security regression suite green inside sandbox.

---

## `D1-B4` · *Real Practice in Focus · EP01* (Featured — 15 min)

**Lauren Tan (`@poteto` / 土豆姐) — *All Code Is Slop (Except Mine)*** (`AI Engineer CODE`, Nov 2026)

- **Signal:** Grok Bot / SpaceXSI — **~11,000 PRs/month** (~3,000 personal), **~0.5% revert rate**
- **Tooling:** `pstack` (verification + `TLA+` meta-skills) & `noodle`
- **Core Rule:** **"If you want to go fast, go deep first"** — trust one deterministic inner loop before scaling parallel swarms

Full drop-in briefing: [`../real-practice-in-focus/EP01_Lauren_Tan_Poteto_Inverted_Trust_Pyramid.md`](../real-practice-in-focus/EP01_Lauren_Tan_Poteto_Inverted_Trust_Pyramid.md)

---

## `EP01` · The Inverted Trust Pyramid & Prose Diet

```text
          [ Tip — THINNEST ]
        Prose: AGENTS.md / prompts        ◄── "/no-prose" diet (~40% tokens saved)
     ─────────────────────────────
     Types · Lint · Runtime (CDP/UI)      ◄── Compile every review fix into a sensor
       & Formal Checks (TLA+ / TLC)
   ─────────────────────────────────
    [ Base — HARDEST INVESTMENT ]
   Architecture & API Boundaries          ◄── Make bad code physically hard to write
```

- **Enterprise Reality Checks (Where Blind Copy-Paste Breaks):**
  1. **Brownfield Legacy:** Can't ban ERP APIs overnight → fence at **`Agent Gateway` / `PAB`** boundary
  2. **Audit Provenance:** Kill *excuse* comments; keep *regulatory "why"* (or named domain tests)
  3. **Irreversible Side Effects:** 0.5% PR revert ≠ bank payout or legal bid → keep **`HITL`** gates

---

## `D1-B4` · The 5 `Antigravity` Harness Primitives (`2.2`)

Framing through **Guides (Feedforward)** vs. **Sensors (Feedback)**:

| Primitive | Type | Role in Enterprise Harness |
| :--- | :---: | :--- |
| **1. Rules** | Guide | Always-on repo invariants (non-interactive flags, zero secret echo) |
| **2. Skills (`SKILL.md`)** | Guide | 3-layer progressive disclosure (~100-word trigger → `<500` lines → scripts) |
| **3. Extension Hooks** | **Sensor** | Deterministic `before_tool` / `after_tool` blocking & lint feedback |
| **4. Subagents** | Guide | Context-isolated specialists (`security-reviewer`) keeping parent clean |
| **5. Plugins + `Agents CLI`** | Package | Versioned unit published into **`Skill Registry`** (`agent` vs. `human` mode) |

---

## `D1-B4` · 3-Layer Progressive Disclosure (`SKILL.md`)

Fight **`AA-RE-03` (Monolithic Context Stuffing)** — never dump 2,000 lines into a root prompt:

1. **Layer 1 · Metadata (~100 words):** Clear proactive trigger description (*when* to activate + near-miss exclusions)
2. **Layer 2 · Procedure (`<500` lines):** Ordered steps explaining *why*, referencing deterministic helpers
3. **Layer 3 · Scripts & References:** Executable validators (`scripts/check_routes.py`) and deep specs loaded *only when needed*

> *Token discipline improves tool-selection accuracy.*

---

## `D1-B4` · Deterministic Hooks Beat Polite Prompts

Fighting **`AA-RE-01` (Prompt-as-Security-Boundary Fallacy)**:

```text
Agent proposes tool call: rm -rf /migrations  (or psql DELETE without WHERE)
           │
           ▼
   [before_tool Hook]  ── deterministic check ──► EXIT 1 (BLOCKED + exact reason)
           │
           ▼  (if allowed)
     Execute Tool
           │
           ▼
   [after_tool Hook]   ── typecheck / lint / test ──► structured error feedback
```

- Hooks run **outside the model weights** — the agent cannot argue its way past `exit 1`

---

## `D1-B4` · Subagents & `Skill Registry` (`Agents CLI`)

- **Why Subagents:** Searching 50 files inside the parent thread floods context with noise and induces drift. Delegate to a read-only **`threat-reviewer`** subagent that returns only a crisp findings table.
- **Packaging with `Agents CLI`:**
  - Bundles `skills/` + `hooks/` + `subagents/` + `mcp.json` as a versioned **Plugin**
  - Supports **`agent` mode** (structured JSON, non-interactive) vs. **`human` mode** (readable approval output)
  - Publishes into **`Skill Registry`** so internal FDE pods reuse vetted harnesses across repos

---

## `D1-B4` · Hands-On `LAB-2` & **Quality Gate 1** (`2.2` — 90 min)

Build and package an **`api-hardening` plugin**:

1. Author 3-layer **`SKILL.md`** (`api-security-hardening`) + `scripts/check_routes.py`
2. Wire deterministic **`before_tool` hook** blocking destructive DB/migration commands + post-edit schema lint
3. Define read-only **`threat-reviewer` subagent** + lean repository rules
4. Package & validate with **`Agents CLI`** into **`Skill Registry`**

**Quality Gate 1 Pass Bar:**
- **10/10 trigger accuracy** (5 positive + 5 tricky negative near-misses)
- Hook deterministically blocks simulated forbidden command (**`exit != 0`**)
- Side-by-side proof that harnessed agent catches an auth-bypass bug the baseline misses

---

## Day 1 Synthesis: Avoid These Two Reasoning Errors

- **`AA-RE-01` (Prompt-as-Guardrail):** Enforce invariants in **`before_tool` hooks** and IAM, never prose
- **`AA-RE-02` (Custom-Code Over-Engineering):** Use **`Workflow Builder` / `CX Agent Studio`** when low-code fits
- **`AA-RE-03` (Monolithic Context Stuffing):** Split into **3-layer `SKILL.md`** + context-isolated subagents

**Tomorrow (Day 2 — Section 3, `33%` of Exam):**
Model economics (`LLM` vs. `SLM`, `Model Garden`), stateful **`ADK`** (`Memory Bank`, `Cloud SQL`, `Firestore`, `Redis`), hybrid reranked RAG + **`Agent Registry`**, and **`MCP` + `A2A`** multi-agent orchestration (**Quality Gate 2**).

