# Day 1 Instructor Guide — Triage, Context Engineering & Coding-Agent Harnesses

**Course:** Agentic Architect & Harness Engineering (`WOW-AA-301`, `v2`)  
**Exam Coverage:** **Section 1 (~13%)** (`1.1`, `1.2`) + **Section 2 (~17%)** (`2.1`, `2.2`) = **~30% of Exam**  
**Contact Hours:** 6.5h (09:00–17:00)  
**Quality Gate 1:** Learner configures a sandboxed `Antigravity` workspace with an `MCP` server, authors a progressive-disclosure `SKILL.md` + deterministic `before_tool` hook + subagent, verifies it via `Agents CLI`, and proves measurable lift over a no-skill baseline.

---

## Run Sheet

| Time | Block | Exam Ref | Format |
| :--- | :--- | :---: | :--- |
| 09:00–10:30 | **D1-B1** · Agentic Triage & State-Based Low-Code Workflows | `1.1` | Kickoff lecture + live `Workflow Builder` / `CX Agent Studio` build |
| 10:30–10:45 | Break | | |
| 10:45–12:00 | **D1-B2** · Enterprise Grounding & Multimodal Ingestion | `1.2` | Guided **Lab 1A** (`Gemini Enterprise`, `Agent Search`, `Cloud Storage`) |
| 12:00–13:00 | Lunch | | |
| 13:00–14:45 | **D1-B3** · Sandboxed Coding Agents, MCP & Vuln Patching | `2.1` | Mini-lecture + **Lab 1B** (`Antigravity`, `Claude Code`, `GKE`/Workstations) |
| 14:45–15:00 | Break | | |
| 15:00–17:00 | **D1-B4** · Harness Engineering in Antigravity & **Quality Gate 1** | `2.2` | **Lab 2** (`SKILL.md`, plugins, hooks, rules, subagents, `Agents CLI`) + Gate 1 |

---

## D1-B1 · 09:00–10:30 · Agentic Triage & State-Based Low-Code Workflows (`1.1`)

**Slides:** `Slides_Overview_Marp.md` (Slides 1–6).

1. **Opening Frame — The 87 / 13 Reality Check (20 min):**
   - Show the official weight distribution of Google's *Professional Agentic Architect* exam: **13% low-code/prompting vs. 87% harness, custom ADK architecture, evals, and outside-model security**.
   - Introduce the core equation: `Agent = Model + Harness (Guides + Sensors)`.
   - **Architectural Triage Rule (Exam trap favorite!):** Never write custom Python `ADK` code when a managed deterministic state flow in **`Gemini Enterprise Workflow Builder`** (formerly *Agent Designer*) or **`Customer Experience Agent Studio (CX Agent Studio)`** satisfies latency, channel, and compliance needs—and conversely, never force complex multi-step code execution or custom transactional compensation into a console prompt template.

2. **State-Based Low-Code Mechanics (`1.1` — 40 min):**
   - Live walkthrough in `CX Agent Studio` / `Workflow Builder`:
     - **State-based topology:** Pages (states), transition routes (deterministic condition vs. LLM intent/event transitions), and event handlers (timeout, no-match, tool error fallback).
     - **In-console system instructions & prompt templates:** Where few-shot examples and structured chain-of-thought help (ambiguous intent classification) vs. where they fail (enforcing hard security rules—preview Day 3 `Model Armor` & `PAB`!).

3. **Quick Table Triage Drill (30 min):**
   - Present 5 enterprise scenarios (e.g., omnichannel order-status IVR, 400k-LOC legacy Java vulnerability patcher, multimodal factory inspection triage, regulated capex Change Request router, internal HR policy Q&A).
   - Pairs classify each into: **(a) Deterministic script/SQL (no LLM!)**, **(b) `Gemini Enterprise` / `CX Agent Studio` low-code**, **(c) Coding agent (`Antigravity` / `Claude Code`)**, or **(d) Custom `ADK` multi-agent graph**—and defend unit cost & failure blast radius.

---

## D1-B2 · 10:45–12:00 · Enterprise Grounding & Multimodal Ingestion (`1.2`)

1. **Connecting Proprietary Data Safely (25 min):**
   - Architecture of **`Gemini Enterprise`** + **`Agent Search`** (formerly *Vertex AI Search*): connectors, document ACL inheritance (critical exam point: *search respects caller identity ACLs before chunks ever enter the LLM context!*), and grounded citations.
2. **Multimodal Unstructured Pipelines (20 min):**
   - Ingesting **video, audio, and high-res images** from **`Cloud Storage`** into agentic workflows (e.g., factory QA camera clip + maintenance audio note + scanned PDF invoice—callback to real vertical/complex layout OCR scars!).
   - Failure mode to highlight: *timestamps, silent truncation on long video/audio, and indirect prompt injection hidden inside uploaded images* (bridges to Day 3 `Model Armor`).
3. **Guided Lab 1A (30 min):** See `Labs_and_Quality_Gates.md` (`LAB-1A`). Wire an `Agent Search` datastore + multimodal `Cloud Storage` bucket into a `Workflow Builder` state transition with citation enforcement.

---

## D1-B3 · 13:00–14:45 · Sandboxed Coding Agents, MCP & Vulnerability Patching (`2.1`)

1. **Why Unsandboxed Coding Agents Are a CISO Nightmare (25 min):**
   - An autonomous coding agent (`Antigravity`, `Claude Code` on Google Cloud) has shell execution, network reach, and filesystem write privileges.
   - **Exam architecture rule (`2.1`):** Run enterprise coding agents inside **ephemeral, isolated sandboxes**—**`Cloud Workstations`** (VPC-SC perimeter, no local laptop credential sprawl, IAM service-account scoping) or **sandboxed `GKE` pods** (gVisor, network policies, resource quotas).
2. **Configuring Coding Agents via `MCP` & Skills (25 min):**
   - Difference between **MCP servers** (*connectivity*: typed tools/resources to issue trackers, Cloud SQL read-only schema inspector, internal docs) vs. **Skills** (*procedural judgment*: how and when to execute a workflow).
3. **Hands-On Lab 1B — Refactor, Optimize & Patch (`2.1` — 55 min):**
   - Learners attach a local read-only schema/lint **MCP server** to `Antigravity` (or `Claude Code` on Vertex) inside a container/workstation sandbox and complete three timed tasks on a scarred FastAPI service:
     1. **Refactor** a tangled 350-line synchronous handler into typed async service layers without breaking tests.
     2. **Optimize** an $O(N^2)$ query/serialization bottleneck using profiling sensors.
     3. **Patch** two seeded application-layer vulnerabilities (an SQL string-interpolation path and an SSRF webhook fetch) verified by regression tests.

---

## D1-B4 · 15:00–17:00 · Harness Engineering in Antigravity & Quality Gate 1 (`2.2`)

> **Featured Slot (15 min, optional drop-in) — *Real Practice in Focus · EP01*:** Walk through [EP01_Lauren_Tan_Poteto_Inverted_Trust_Pyramid.md](../real-practice-in-focus/EP01_Lauren_Tan_Poteto_Inverted_Trust_Pyramid.md) (*Grok Bot / `pstack` / Inverted Trust Pyramid / Prose Diet*) right before `LAB-2` to anchor why `AA-RE-01` (*Prompt-as-Guardrail*) and `AA-RE-02` (*Monolithic Context Dump*) kill agent throughput in practice—plus the 3 enterprise reality checks (brownfield fences, regulatory provenance, irreversible side effects).

1. **Anatomy of an Enterprise `Antigravity` Harness (`2.2` — 30 min):**
   - Walk through the 5 customization primitives tested in `2.2` (using Thoughtworks' **Guides vs. Sensors** lens):
     - **Rules** (always-on feedforward repository invariants—e.g., non-interactive CLI flags, zero secret echoing).
     - **Skills (`SKILL.md` + `references/` + `scripts/`)** (3-layer progressive disclosure: ~100-word trigger description → <500-line procedure explaining *why* → deterministic scripts).
     - **Extension Hooks** (deterministic sensors firing `before_tool` / `after_tool`—refusing destructive commands or running typecheck/lint feedback automatically).
     - **Subagents** (context-isolated specialists—e.g., read-only `security-auditor` or `schema-reviewer` keeping 50-file searches out of the parent context window).
     - **Plugins & `Agents CLI`** (packaging skills + hooks + subagents + MCP configs into a versioned unit managed via **`Agents CLI`** across `agent` vs. `human` execution modes and registered in **`Skill Registry`**).

2. **Hands-On Lab 2 — Build & Package an Enterprise Harness (`2.2` — 60 min):**
   - See `Labs_and_Quality_Gates.md` (`LAB-2`). Learners build a complete `api-hardening` plugin: 1 `SKILL.md` (with primary-key traceability), 1 deterministic `before_tool` hook blocking raw secret/production-DB mutations, 1 read-only `security-reviewer` subagent, and validate via `Agents CLI`.

3. **Quality Gate 1 (30 min):**
   - Automated check: (a) 10-query trigger test (5 positive, 5 tricky negative near-misses), (b) hook deterministically blocks a simulated forbidden command (`exit != 0`), and (c) side-by-side comparison proves the harnessed agent catches a subtle auth-bypass bug that the un-harnessed baseline misses.
   - Diagnose any failures using `AA-RE-01` (Prompt-as-Guardrail) or `AA-RE-02` (Monolithic Context Dump) from `Labs_and_Quality_Gates.md`.
