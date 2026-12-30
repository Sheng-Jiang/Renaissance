# Agentic Architect & Harness Engineering: A 3-Day Intensive (`WOW-AA-301`, `v2`)

**Technical Sister Track to [`/wow-flight-simulator`](../../../wow-flight-simulator/README.md) · Stage 2 of 2 (follows [`WOW-AF-201` Agent Foundation](../foundation/README.md)) · 100% Aligned to Google Cloud's *Professional Agentic Architect* Exam Blueprint (Dec 2026)**

Move beyond toy agent loops and framework tours. In three intensive days, experienced software engineers and cloud architects design, harness, evaluate, deploy, and govern production-grade multi-agent systems on Google Cloud—mastering the **Reuse Layer**, **Context & Harness Engineering (`Guides + Sensors`)**, **continuous production `evalset` pipelines**, and **outside-model `Principal Access Boundary (PAB)` governance**.

---

## Why `v2` Replaces the `v1` OpenClaw Ladder

The June 2026 `v1` workshop in [`../../v1/`](../../v1/README.md) (`Nanobot → NanoClaw → ClawSwarm → OpenClaw`) taught how to wire an agent `while` loop from scratch. By late 2026, two industry shifts made that framing obsolete—and created a much higher-value target (documented in [FDE_Relevance_Deep_Research_Dec2026.md](../../../Background/FDE_Relevance_Deep_Research_Dec2026.md)):

1. **Coding agents commoditized boilerplate loops, exposing the Harness & Deployment Wall:** Roughly 80% of enterprise agent failures now stem from context rot, missing evaluation sensors, identity/permission leaks, and "integration amnesia" (driving Gartner's forecast that 70% of vendor-FDE builds will be abandoned by 2028).
2. **Google Cloud codified the production stack ([professional_agentic_architect_exam_guide_english.pdf](../../../Background/professional_agentic_architect_exam_guide_english.pdf)):** Only **13%** of the *Professional Agentic Architect* exam covers low-code/prompting tools; **87%** tests coding-agent harnesses (`Antigravity` skills, plugins, hooks, rules, subagents), custom `ADK` / `MCP` / `A2A` orchestration, `Agent Registry` / `Skill Registry` reuse, continuous `evalset` / drift troubleshooting, and `Agent Identity` / `Principal Access Boundary (PAB)` / `Model Armor` / `HITL` governance.

| Dimension | `v1` Workshop (June 2026 — `../../v1/`) | `v2` Agentic Architect (Dec 2026 — This Folder) |
| :--- | :--- | :--- |
| **Target Buyer** | Western developer bootcamp (no channel) | Enterprise architecture/platform pods, cloud/telco certification channels, internal FDE v2.0 teams |
| **Technical Spine** | `Nanobot → NanoClaw → ClawSwarm → OpenClaw` | **Google Cloud Agentic Stack** (`Antigravity`, `ADK`, `MCP`/`A2A`, `Agent/Skill Registry`, `Cloud Run`/`Agent Runtime`, `PAB`, `Model Armor`) |
| **Swappable Skin Rule** | Hard-coupled to OpenClaw repos | Pedagogical spine versioned (`v2`) **independently** of tool skin (`gcp-agentic-2026.12`, swappable to multi-cloud/domestic per [courseware-kit-schema-v0.2.md](../../../courseware-kit-schema-v0.2.md)) |
| **Lab Philosophy** | Build greenfield bots from zero | **Scar-Tissue & Harness Labs:** constrain coding agents, wire tenant-isolated RAG + `A2A`, catch silent drift & reasoning loops, block `PAB` overreach |
| **Certification & QA** | Informal daily demo check | **100% mapped to all 11 Google exam sections (`1.1`–`5.2`) & all 28 in-scope tools** + daily **Quality Gates** + executable validator (`assessment/validate_kit.py`) |

---

## 100% Exam Coverage Map (3 Days · 19.5 Contact Hours)

| Google Exam Domain | Exam Weight | Covered Where | Core Hands-On Deliverable / Quality Gate |
| :--- | :---: | :--- | :--- |
| **Section 1:** Building agents using low-code tools (`1.1`, `1.2`) | **~13%** | **Day 1 AM** (`D1-B1`, `D1-B2`) | Triage matrix + `Gemini Enterprise Workflow Builder` / `CX Agent Studio` state flow over multimodal & `Agent Search` data |
| **Section 2:** Using coding agents for application development (`2.1`, `2.2`) | **~17%** | **Day 1 PM** (`D1-B3`, `D1-B4`) | **Lab 1 & 2:** Sandboxed `Antigravity` (`Cloud Workstations`/`GKE`) configured with `MCP`, progressive-disclosure `SKILL.md`, `before_tool` hook, subagent & `Agents CLI` |
| **Section 3:** Developing custom agents (`3.1`, `3.2`, `3.3`) | **~33%** | **Day 2 Full Day** (`D2-B1`–`D2-B4`) | **Lab 3 & 4:** Custom `ADK` agents with `Memory Bank`, `Skill/Agent Registry`, tenant-isolated `Vector Search`/`Agent Retrieval` + reranking, and multi-agent `MCP` + `A2A` graph handoff |
| **Section 4:** Evaluating and deploying agentic workflows (`4.1`, `4.2`) | **~22%** | **Day 3 AM** (`D3-B1`, `D3-B2`) | **Lab 5:** Golden dataset + `ADK evalset` & `Gen AI evaluation service` CI gate; deploy on `Cloud Run`/`Agent Runtime` and fix 3 live production scars (drift, reasoning loop, latency) |
| **Section 5:** Securing and governing agentic workflows (`5.1`, `5.2`) | **~15%** | **Day 3 PM** (`D3-B3`, `D3-B4`) | **Lab 6:** OAuth 2.0 tool auth + `Agent Identity` `Principal Access Boundary (PAB)` + `Agent Gateway` + `Model Armor` + `HITL` interrupt surviving red-team audit |

---

## Folder Contents

```text
agent-development-workshop/v2/architect/
├── README.md                                        # This overview & exam alignment map
├── course.yaml                                      # Canonical single-source manifest (WOW-AA-301, v2)
├── Course_Outline_Commercial.md                     # Client-facing outline (EN + ZH executive block)
├── Day-1-Instructor-Guide.md                        # Minute-by-minute Day 1 guide (Sections 1 & 2 — 30%)
├── Day-2-Instructor-Guide.md                        # Minute-by-minute Day 2 guide (Section 3 — 33%)
├── Day-3-Instructor-Guide.md                        # Minute-by-minute Day 3 guide (Sections 4 & 5 — 37%)
├── Labs_and_Quality_Gates.md                        # Specs for Labs 1–6 + 8 named reasoning-error rubrics
├── Slides_Overview_Marp.md                          # Marp kickoff & architecture spine slide deck
├── Day-1-Slides_Marp.md                             # Full Day 1 Marp deck (Sections 1 & 2, EP01, Gate 1)
├── Day-2-Slides_Marp.md                             # Full Day 2 Marp deck (Section 3, Labs 3–4, Gate 2)
├── Day-3-Slides_Marp.md                             # Full Day 3 Marp deck (Sections 4 & 5, Labs 5–6, Gate 3)
└── assessment/
    ├── exam_blueprint_and_sample_bank.yaml          # Section/tool traceability + calibrated scenario items
    └── validate_kit.py                              # Executable validator (coverage, provenance & v0.2 rules)
```

---

## Portfolio Fit Alongside `wow-flight-simulator`

- **Layer 3 (Business, PMO & Hybrid Delivery Governance):** [`/wow-flight-simulator`](../../../wow-flight-simulator/README.md) (`WOW-FS-101`, 2 days) trains PMs, Process Owners, and Sponsors to govern hybrid human–AI projects.
- **Layer 2 Foundation (Prerequisite / Companion):** [`../foundation/`](../foundation/README.md) (`WOW-AF-201`, 3 days, Intermediate) builds the cloud AI engineering, container/queue async scaling, 3-tier vector storage, multimodal OCR, and production-readiness muscle using the `Poetry / 声律华章` reference app.
- **Layer 2 & Layer 1 (Agentic Architecture, Harnesses & Cloud Governance):** **`WOW-AA-301` (this 3-day kit)** trains the **Internal FDEs / Agentic Architects** who build the `ADK` runtimes, `Antigravity` skill/hook harnesses, `evalset` sensors, and `Principal Access Boundaries` underneath Layer 3.
- **Modular Freshness Slot:** [`../real-practice-in-focus/`](../real-practice-in-focus/README.md) — includes [`EP01` (Lauren Tan / `@poteto`, Inverted Trust Pyramid)](../real-practice-in-focus/EP01_Lauren_Tan_Poteto_Inverted_Trust_Pyramid.md) wired into `D1-B4` before `LAB-2`.
