---
marp: true
theme: default
paginate: true
header: "Agentic Architect & Harness Engineering · WOW-AA-301 (r2.0.0)"
footer: "Aligned to Google Cloud Professional Agentic Architect · FDE v2.0 Technical Track"
---

# Agentic Architect & Harness Engineering
## Designing, Evaluating & Governing Production Agent Systems

**3-Day Intensive (`WOW-AA-301`, `r2.0.0`) · 19.5 Contact Hours**  
*100% Aligned to the Google Cloud Professional Agentic Architect Exam Blueprint*

---

## Why 2026 Changed the Architect's Job

- Any developer with a coding agent can scaffold a demo bot in **20 minutes**.
- Yet **~80% of enterprise agent failures** happen *after* the demo—at **Day 91**:
  - Context rot & unvetted `SKILL.md` sprawl ("integration amnesia")
  - Silent retrieval drift & runaway 90,000-token reasoning loops
  - Confused-deputy permission leaks & indirect multimodal prompt injection

> **Core Formula:** $\text{Production Agent} = \text{Model} + \text{Harness (Guides + Sensors)} + \text{Outside-Model Governance}$

---

## The 87 / 13 Signal in Google's New Exam Blueprint

| Exam Domain | Weight | Architectural Reality |
| :--- | :---: | :--- |
| **1 · Low-Code Agent Tools** (`Gemini Enterprise`, `CX Agent Studio`) | **~13%** | Triage fast—don't over-code standard state flows |
| **2 · Coding Agents** (`Antigravity` skills, hooks, rules, subagents, `MCP`) | **~17%** | **Context & Harness Engineering** inside sandboxes |
| **3 · Custom Agents** (`ADK`, `Memory Bank`, RAG/rerank, `Agent/Skill Registry`, `A2A`) | **~33%** | **The Reuse Layer** & multi-agent protocol contracts |
| **4 · Evaluating & Deploying** (`ADK evalset`, autoraters, `Cloud Run`/`Agent Runtime`, drift) | **~22%** | **Feedback Sensors** & production trace forensics |
| **5 · Securing & Governing** (`Agent Identity`, `PAB`, `Agent Gateway`, `Model Armor`, `HITL`) | **~15%** | **Outside-Model Guardrails** (prompts ≠ IAM!) |

---

## Three Layers of Enterprise Agent Architecture

```text
Layer 3 · Organizational Governance (PMO / Sponsor / WoW Flight Simulator)
          Problem Discovery · Stage Gates · Dual-Grade Contracts · Business ROI
───────────────────────────────────────────────────────────────────────────────
Layer 2 · Harness, Evals & Guardrails (THIS COURSE — Sections 2, 4, 5 · 54%)
          Antigravity Skills/Hooks · ADK Evalsets & Drift Ops · PAB / Model Armor / HITL
───────────────────────────────────────────────────────────────────────────────
Layer 1 · Runtime, Memory & Protocols (THIS COURSE — Sections 1, 3 · 46%)
          Gemini / Model Garden SLMs · ADK · MCP & A2A · Agent/Skill Registry · Cloud Run
```

---

## Guides (Feedforward) vs. Sensors (Feedback)

When an enterprise agent fails, **amateurs rewrite the prompt; architects fix the harness**:

- **Feedforward Guides (Before Action):**
  - Repository rules, 3-layer progressive-disclosure `SKILL.md`, typed `MCP` schemas, `Agent Cards` in `Agent Registry`.
- **Feedback Sensors & Hard Bounds (During & After Action):**
  - `before_tool` / `after_tool` hooks, `Principal Access Boundary (PAB)`, `Model Armor`, `ADK evalset` trajectory checks, `Cloud Trace` loop circuit-breakers, and `HITL` interrupts.

---

## 3-Day Flight Plan & Daily Quality Gates

- **Day 1 — Triage & Coding-Agent Harnesses (`30%`):**  
  `Workflow Builder` / `CX Agent Studio` + `Agent Search` multimodal → Sandboxed `Antigravity` + `MCP` + `SKILL.md` + `before_tool` hook → **Quality Gate 1**
- **Day 2 — Custom `ADK`, Reranked RAG & `A2A` Swarms (`33%`):**  
  LLM vs. SLM (`Model Garden`) → `ADK` + `Memory Bank` + `Skill/Agent Registry` → Tenant-isolated RAG → `MCP` + `A2A` orchestration → **Quality Gate 2**
- **Day 3 — Continuous Evals, Scar Safari & `PAB` Security (`37%`):**  
  `ADK evalset` & autoraters → Fix 3 live scars in `Cloud Trace` → `Agent Identity` `PAB` + `Agent Gateway` + `Model Armor` + `HITL` Red-Team + Mock Exam → **Quality Gate 3**
