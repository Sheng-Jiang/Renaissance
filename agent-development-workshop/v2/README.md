# Agent Development Workshop `v2` — Two-Stage Technical Ladder

**Technical Sister Track to [`/wow-flight-simulator`](../../wow-flight-simulator/README.md) · Google Cloud Native Spine (Dec 2026)**

`v2` replaces the legacy June 2026 `OpenClaw` bootcamp ([`../v1/`](../v1/README.md)) with a **two-stage production engineering ladder**. Engineers earn their cloud AI scars in **Stage 1 (`WOW-AF-201`, Foundation)** before stepping up to enterprise harnesses, multi-agent protocols, continuous `evalset` drift ops, and `Principal Access Boundary` governance in **Stage 2 (`WOW-AA-301`, Architect)**.

---

## The Two-Stage Progression

| Stage | Folder & SKU | Level & Duration | Target Audience | Primary Focus & Reference Spine | Assessment Calibration |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **Stage 1** | **[`foundation/`](foundation/README.md)** (`WOW-AF-201`) | Intermediate · 3 Days (19.5h) | Cloud/App Engineers, Tech Leads, AI Delivery Squads | **Agent Foundation:** 14 modules × 6 live demos × 7 real production scars built on the `Poetry / 声律华章` 6-panel Web `DemoHub` + CLI scripts ported natively to Google Cloud (`Gemini`, `Agent Search`/`Workflow Builder`, `Antigravity` teaser, `ADK` + deterministic `verify_poem_rhythm` referee, `Cloud Run` + `Cloud Tasks`/`Pub/Sub`, 3-tier `Memorystore Redis` → `Cloud SQL pgvector` pre-filter → `Firestore`/`Vector Search`, multimodal photo-to-poem + `Model Armor` + vertical ancient-book OCR loop, `Secret Manager` + `Cloud Trace`/OpenTelemetry). Primary format: **Lecture + 6 Live Demos** (Day 3 QR photo-to-poem is the signature hands-on moment), with optional sandbox lab extension. | 20 items · 100 pts · `5:2:3` types · **`6:3:1` Intermediate** difficulty + 2 spares |
| **Stage 2** | **[`architect/`](architect/README.md)** (`WOW-AA-301`) | Advanced · 3 Days (19.5h) | Internal FDEs, Agentic/Cloud Architects, AI Security/Platform Pods | **Agentic Architect & Harness Engineering:** 100% aligned to Google Cloud's *Professional Agentic Architect* exam guide (`11/11` sections, `28/28` tools). Sandboxed `Antigravity` skills/hooks/subagents, `ADK` `Memory Bank` & `Agent/Skill Registry`, tenant-isolated RAG + `MCP`/`A2A`, `ADK evalset` CI gates & drift safari, `Agent Identity` `Principal Access Boundary (PAB)`, `Agent Gateway`, `Model Armor`, and `HITL` interrupts. | 20 items · 100 pts · `5:2:3` types · **`6:2:2` Advanced** difficulty + 2 spares |

---

## Why Foundation Before Architect?

Teams routinely stall when jumping straight to multi-agent graphs (`A2A`), policy boundaries (`PAB`), or automated autoraters without first surviving single-agent production realities:

1. **Stage 1 (`WOW-AF-201`) removes blind spots:** SDK timeouts (`15s` vs. `100s`), silent 0-row RAG fallbacks, non-deterministic LLM self-grading, CPU-blind container autoscaling, missing DB tables wiping audit logs, `pgvector` post-filter recall wipeouts, and vertical OCR/prompt-injection hazards.
2. **Stage 2 (`WOW-AA-301`) industrializes the Reuse Layer:** Once engineers can build *one* survivable cloud AI service end-to-end, Stage 2 equips them to standardize coding-agent harnesses, orchestrate multi-agent `MCP`/`A2A` topologies, automate drift detection, and pass Google Cloud's *Professional Agentic Architect* blueprint.

---

## Modular Freshness Slot — [`real-practice-in-focus/`](real-practice-in-focus/README.md)

Reusable 15-minute, 5-part practitioner briefings that evolve independently of the core exam-aligned spine:
- **[`EP01` — Lauren Tan (`@poteto` / 土豆姐): The Inverted Trust Pyramid & Prose Diet](real-practice-in-focus/EP01_Lauren_Tan_Poteto_Inverted_Trust_Pyramid.md)** (`pstack`, `noodle`, `TLA+` verification meta-skills, *"go deep before going parallel"*, and 3 enterprise reality checks). Primary slot: `WOW-AA-301` `D1-B4`; teaser: `WOW-AF-201` `M03`.

---

## Portfolio Context

- **Layer 3 — Business, PMO & Hybrid Delivery Governance:** [`/wow-flight-simulator`](../../wow-flight-simulator/README.md) (`WOW-FS-101`, `r1.0.0`, 2 days)
- **Layer 2 → Layer 1 — Technical Agent Ladder (`v2`):**
  - Stage 1: [`foundation/`](foundation/README.md) (`WOW-AF-201`, 3 days)
  - Stage 2: [`architect/`](architect/README.md) (`WOW-AA-301`, 3 days)
- **Archived Quarry:** [`../v1/`](../v1/README.md) (June 2026 `OpenClaw` era — preserved read-only)

