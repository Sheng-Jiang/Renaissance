---
marp: true
theme: default
paginate: true
header: "WOW-AF-201 · Agent Foundation (Stage 1 of 2) · Day 1"
footer: "Reference App: Poetry / 声律华章 · Google Cloud Native Spine (v2)"
---

# Agent Foundation (`WOW-AF-201`)
## Day 1: Cloud AI Foundations, RAG Grounding & Deterministic Agents

**3-Day Scarred-Production Intensive · Google Cloud Native (`v2`)**
**Stage 1 of 2:** Foundation (`WOW-AF-201`) → Agentic Architect (`WOW-AA-301`)

> *No toy notebooks. One working reference app. Seven real production scars.*

---

## Why We Build Stage 1 Before Stage 2

- Most enterprise AI failures aren't model IQ failures—they are **plumbing failures**
- **Stage 1 (`WOW-AF-201`, 3 days, Intermediate):** Build, ground, containerize, cache, secure, and observe **one survivable cloud AI service**
- **Stage 2 (`WOW-AA-301`, 3 days, Advanced):** Scale to enterprise harnesses (`Antigravity`), `Agent/Skill Registry`, `MCP`/`A2A`, `ADK evalset` drift ops, and `PAB` security

> **Rule of Thumb:** Survive `15s` timeouts and `0`-row RAG fallbacks *before* designing multi-agent graphs.

---

## Day 1 Roadmap (6.5 Contact Hours)

| Time Block | Module | Focus | Live Demo / Scar |
| :--- | :--- | :--- | :--- |
| `D1-B1` (09:00–10:30) | **`M01`** | Cloud AI 5-Layer Stack & Model API Discipline | `SCAR-1` (`15s` vs. `100s` timeout) |
| `D1-B2` (10:45–12:15) | **`M02`** | Prompting, RAG 3 Decisions & Grounding | **`DEMO-1`** · `SCAR-2` (Silent 0-row RAG) |
| `D1-B3` (13:30–15:00) | **`M03`** | Low-Code Triage, `Workflow Builder` & `Antigravity` Teaser | Decision Matrix |
| `D1-B4` (15:15–17:15) | **`M04`** | Deterministic Tool-Calling Agents (`ADK` + Referee) | **`DEMO-2`** · `SCAR-3` (Prosody referee) |

---

## Our Running Thread: `Poetry / 声律华章`

`Stamp: Reference App · Poetry / 声律华章`

- A real, full-stack classical Chinese poetry generation, verification, and ancient-book ingestion platform
- **6-panel Web `DemoHub` + CLI scripts** ported natively to **Google Cloud**
- **Live / Mock Dual-Driver:** runs live against GCP APIs when keys are set, or deterministic sandbox traces offline in locked-down rooms
- **One story across 3 days:** Day 1 builds the agent → Day 2 scales it across 3 data tiers → Day 3 OCRs ancient books *back into Day 1's index*

---

## `M01` · The Cloud AI 5-Layer Stack

`Stamp: Reference App · Poetry / 声律华章`

| Layer | Responsibility | Google Cloud Primary |
| :--- | :--- | :--- |
| **L5 · Experience & Channels** | Web UI, mobile QR, streaming SSE, async job polling | `Cloud Run` / Firebase Hosting |
| **L4 · Orchestration & Agents** | Prompts, RAG flows, deterministic tool loops | `Workflow Builder`, `ADK` |
| **L3 · Model Access** | Routing, quotas, structured output, fallback | `Gemini` (Vertex AI) |
| **L2 · Data & Grounding** | Corpus storage, vectors, cache, session state | `Memorystore`, `Cloud SQL pgvector`, `Firestore` |
| **L1 · Trust, SecOps & Infra** | IAM, secrets, safety filters, traces, audit logs | `Secret Manager`, `Model Armor`, `Cloud Trace` |

---

## `M01` · Treat Model APIs as Slow, Variable & Billable

Traditional CRUD microservice vs. LLM endpoint:

| Property | Typical REST API | Production LLM Call |
| :--- | :--- | :--- |
| **Latency (p95)** | `50ms – 300ms` | `4s – 120s` (reasoning/long context) |
| **Determinism** | Exact output for same input | Stochastic (temperature, model drift) |
| **Failure Cost** | Near-zero | **Billed tokens even if client disconnects** |
| **UX Pattern** | Wait for full JSON | Stream TTFT or return `HTTP 202` async |

---

## `M01` · Real Scar #1: `15s` SDK Timeout vs. `100s` Model Run (+ Shared Retry Signal)

`Stamp: Real Scar · From Production History · SCAR-1`

- **Symptom:** Client UI reports "generation failed" at **`15s`**, while server logs show the backend call succeeded at `~95s–100s`. Worse, **a retry loop shared one timeout signal**, so after the first slow call timed out, **every subsequent retry failed instantly**.
- **Root Cause:** Default HTTP/SDK timeout built for fast CRUD microservices left untouched on a slow LLM call—and reusing one `AbortSignal` / timeout across retries.
- **Hard Rule:**
  1. Explicitly set timeouts across **all 4 hops**: Browser → Gateway/LB → App Server → Model SDK
  2. **Create a fresh timeout signal on every retry**
  3. Stream TTFT for interactive flows; move `>15s` work to **`HTTP 202` async queue** (`DEMO-3`)

---

## `M01` · Practical API Discipline Checklist

- **Timeouts:** Explicit connect + read timeout; never rely on silent SDK defaults
- **Retries:** Exponential backoff + jitter **only on idempotent / transient `429`/`503`**—never blind retry on `504` after a billed write
- **Structured Outputs:** Enforce JSON schema at API boundary and validate with Pydantic/Zod
- **Cost & Token Guardrails:** Log `input_tokens`, `output_tokens`, `latency_ms`, and `model_version` on every call
- **Kill Switch:** Model routing config lives outside code so you can downgrade/swap in minutes

---

## `M02` · Prompting Is Engineering, Not Poetry

Four structural elements of every production prompt:

1. **Role & Scope Boundary:** What the model *must* and *must never* claim
2. **Grounded Context Block:** Clearly delimited retrieved snippets with `[source_id]` tags
3. **Output Contract:** Strict JSON schema or citation format
4. **Refusal / Abstention Clause:** Exact behavior when context is missing or ambiguous

> *If your prompt still says "please be accurate and don't hallucinate," you don't have a contract—you have a wish.*

---

## `M02` · RAG's 3 Decisions That Actually Matter

`Stamp: Reference App · Poetry / 声律华章`

1. **Chunking Strategy (Boundary > Size):**
   - Split poems by stanza/poem boundary with author + dynasty metadata attached—never mid-couplet at arbitrary 512 chars
2. **Embedding & Hybrid Search:**
   - Combine **dense semantic similarity** with **lexical/metadata filters** (dynasty, author, meter) for exact names and citations
3. **Grounding & Citation Contract:**
   - Require source IDs for factual claims; reject/flag uncited quotes before displaying to the user

---

## `M02` · Real Scar #2: Silent 0-Row RAG Fallback

`Stamp: Real Scar · From Production History · SCAR-2`

- **Symptom:** Three poets' outputs subtly drifted "off-style" for a long time with **HTTP 200 OK** and **zero alerts**. On the **`978`-poem corpus**, **白居易 (Bai Juyi)** represented only **`0.57%`**, so global `limit: 100` recall + post-filter returned **`0` rows on ~1/3 of his queries**.
- **Root Cause:** Retrieval was **fail-open**—when it returned `0` rows (or failed), code quietly passed `context = ""` and kept generating without basis.
- **Hard Rule:**
  - **Empty retrieval is a first-class state—never a silent pass-through.**
  - Always log `retrieval_hit_count` and alert on abnormal `0`-row spikes
  - Distinguish *"truly none exists"* from *"you asked wrong / backend failed"*

---

## `M02` · Live Demo 1 — RAG On/Off & Empty-Retrieval Guard

`Stamp: Live Demo 1 · Demo1PromptFlowPanel · Gemini + Agent Search`

1. **RAG = OFF:** Ask a mid-autumn prompt → Search node bypassed, **groundedness ~`36`** (generic output, no real classical allusion)
2. **RAG = ON + Few-shot:** Re-run exact prompt → hits 《水调歌头》 & 《望月怀远》, **groundedness `94+`**, **metric compliance `100%`**
3. **Trigger `SCAR-2`:** Flip mismatched filter (`dynasty = "nonexistent"`)
   - Compare **Bad Mode** (silent fallback → fabricated answer)
   - vs. **Production Mode** (`EMPTY_RETRIEVAL` banner + zero fabrication + structured log)

> **Takeaway:** Never judge RAG by its happy path. Test what happens when retrieval returns `0`.

---

## `M03` · Build vs. Configure: Low-Code Triage Matrix

When to stay in **`Workflow Builder` / `Agent Search`** vs. drop into **custom `ADK` code**:

| Signal | Stay Low-Code (`Workflow Builder`) | Go Code-First (`ADK` + Cloud Run) |
| :--- | :--- | :--- |
| **Control Flow** | Mostly linear / simple branch FAQ & triage | Loops, strict retries, custom state machines |
| **Verification** | Soft rubric / human review | Deterministic rule engine (`verify_poem_rhythm`) |
| **Latency & Cost** | Standard interactive SLA | Custom 3-tier cache, async queues, SLA tuning |
| **Integration** | Standard enterprise connectors / `Agent Search` | Legacy DBs, custom auth, binary pipelines |
| **Time to First Value** | **Hours to 2 days** | **1–3 weeks** |

---

## `M03` · Fast-Forward: The `Antigravity` Coding-Agent Teaser

`Bridge to Stage 2 · WOW-AA-301`

- In Stage 1, we write and inspect the cloud service directly so you own every failure mode
- In **Stage 2 (`WOW-AA-301`)**, you stop writing boilerplate by hand and engineer **coding-agent harnesses** in **`Antigravity`**:
  - Progressive-disclosure `SKILL.md` packs
  - Deterministic `before_tool` / `after_tool` hooks
  - Sandboxed `MCP` servers & subagents
  - Automated `Agents CLI` workflows

> *Build it cleanly once in Stage 1 so you can constrain an agent to build it safely in Stage 2.*
> *Real Practice in Focus (`EP01` — Lauren Tan / `@poteto`):* **"If you want to go fast, go deep first"** — earn trust in one deterministic inner loop before scaling parallel agents (`../real-practice-in-focus/EP01_Lauren_Tan_Poteto_Inverted_Trust_Pyramid.md`).

---

## `M04` · What Makes an Agent Different from a Chain?

- **Chain / Workflow:** Developer decides the exact sequence (`A → B → C`) at design time
- **Tool-Calling Agent:** Model decides *which tool to call next* based on intermediate observations—inside a **bounded loop**
- **Mandatory Guardrails on Every Agent Loop:**
  - Hard **`max_iterations`** cap (ours: **3 rounds**)
  - Strict tool input/output JSON schemas
  - Read-only vs. mutating tool separation
  - Full step-by-step ReAct trace logged for debugging

---

## `M04` · Real Scar #3: The LLM Cannot Grade Its Own Homework

`Stamp: Real Scar · From Production History · SCAR-3`

- **Task:** Generate a 7-char classical *jueju* obeying strict *ping-ze* tonal patterns and rhyme groups
- **Failure Mode:** Ask the LLM (or a second LLM) *"Are all tones valid?"* → confident **"Yes, perfect!"** on broken lines
- **Root Cause:** Probabilistic token predictors are terrible at exact combinatorial checking and biased toward agreeing with fluent text
- **Hard Rule:** **Give the model a referee it cannot talk out of its verdict.**
  - Extract exact business/domain rules into pure deterministic code (`@poetry/core` `verify_poem_rhythm`)
  - Return **structured JSON violations** (`line`, `pos`, `expected`, `actual`)

---

## `M04` · Anatomy of the `ADK` Referee Loop (`Poetry / 声律华章`)

`Stamp: Reference App · Poetry / 声律华章`

```text
User Prompt
    │
    ▼
[ADK Agent: Draft Poem] ◄──────────────────────────┐
    │                                              │
    ▼                                              │
[Tool: verify_poem_rhythm()]  ── FAIL (JSON diff) ─┤ (Round < 3)
    │                                              │
    ├── PASS ──► Return Poem + Verified Badge      │
    └── Round == 3 FAIL ──► Return Best + Violations (never infinite loop)
```

Three tools exposed cleanly to `ADK`:
1. `search_ancient_poetry` (grounded citations)
2. `verify_poem_rhythm` (pure-function deterministic referee)
3. `get_system_health` (runtime dependency check)

---

## `M04` · Live Demo 2 — ReAct Trace & Max-3 Self-Correction

`Stamp: Live Demo 2 · Demo2AgentPanel · ADK`

1. Run a Su Shi mid-autumn request: **Thought 1** calls `search_ancient_poetry` (《水调歌头》) → **Thought 2** calls `verify_poem_rhythm` → **Thought 3** calls `get_system_health`
2. Show **`SCAR-3`**: when a draft fails *ping-ze* / rhyme rules, `verify_poem_rhythm` returns structured JSON violations (`isValid: false`, `errors`) the model cannot talk its way out of
3. Watch targeted rewrite → **`PASS`** (hard cap: **max 3 rounds** prevents runaway token burn)

> **Engineering Pattern:** Works equally well for SQL syntax validators, tax calculators, policy rules, and schema checkers.

---

## `M04` · Scaling the Pattern: 4-Poet Parallel Collaboration

When one prompt needs multiple viewpoints without slowing latency:

- Fan out in parallel across 4 scoped personas/drafts (e.g., *Tang regulated*, *Song lyric*, *minimalist*, *historical allusion*)
- Run the **same deterministic referee** across all 4 outputs concurrently
- Rank/select or synthesize using **objective pass scores**, not model vibes
- Bound total fan-out latency with **per-branch timeout + partial-result fallback**

> **Stage 2 Preview:** In `WOW-AA-301`, this evolves into multi-agent `A2A` topologies with `Agent Registry` discovery.

---

## `M04` · Debugging ReAct Traces: 3 Patterns to Spot Immediately

1. **Tool Thrashing:** Agent calls the same search tool 3× with identical args → fix error message clarity & tool docstring
2. **Schema Drift:** Model invents optional parameters or drops required fields → tighten JSON schema & add validation error hint
3. **Silent Guess:** Agent skips `search_ancient_poetry` and answers from memory → inspect prompt priority or force tool routing on grounded intents

---

## Day 1 Synthesis & Reality Check

Today we replaced three classic prototype illusions with hard engineering rules:

1. **`SCAR-1` (`M01`):** LLM calls are slow and billable—align all 4 timeout hops, stream TTFT, and move `>15s` work async
2. **`SCAR-2` (`M02`):** Empty RAG (`0` rows) is a first-class state—never silently pass `context = ""`
3. **`SCAR-3` (`M04`):** Never let an LLM grade exact rules—wrap pure deterministic code as a tool (`verify_poem_rhythm`, max 3 rounds)

**Tomorrow (Day 2):** We put this agent inside **containers**, survive traffic bursts with **`Cloud Tasks` `HTTP 202`**, and solve **post-filter recall wipeouts** across a **3-tier `Redis` → `pgvector` → `Firestore` data stack**.

