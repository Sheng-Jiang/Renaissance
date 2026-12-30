# Agent Foundation: Cloud AI Engineering, Data Foundations & Production Readiness (`WOW-AF-201`, `v2`)

**Stage 1 of 2 in the [`v2` Technical Ladder](../README.md) · Leads directly into [`WOW-AA-301` Agentic Architect](../architect/README.md) · Technical Sister Track to [`/wow-flight-simulator`](../../../wow-flight-simulator/README.md)**

Before architects can orchestrate `A2A` multi-agent graphs, enforce `Principal Access Boundary (PAB)` policies, or wire automated `ADK evalset` CI gates, engineers need to survive building **one real, reliable, observable cloud AI application**. This 3-day (19.5-hour) intensive delivers **14 practitioner modules**, **6 threaded live demos**, and **7 real production scars** anchored on a single working reference system—**`Poetry / 声律华章`**—ported natively onto **Google Cloud**.

---

## Why Stage 1 (`Foundation`) Precedes Stage 2 (`Architect`)

Most enterprise AI workshops skip straight from toy notebooks to multi-agent buzzwords. When those prototypes meet production traffic, they die on basic engineering faults: default SDK timeouts, silent empty RAG results, CPU-blind container autoscaling, missing audit tables, post-filter vector recall wipeouts, and unguarded file uploads.

- **Stage 1 (`WOW-AF-201`, this folder — Intermediate):** Teaches how to build, containerize, scale, cache, ground, secure, and observe a real LLM + Agent application using scarred-production lessons from day one.
- **Stage 2 ([`../architect/`](../architect/README.md), `WOW-AA-301` — Advanced):** Takes engineers who already command Stage 1 and elevates them to enterprise coding-agent harnesses (`Antigravity`), `Agent/Skill Registry` reuse, `MCP`/`A2A` orchestration, `ADK evalset` drift operations, and full *Professional Agentic Architect* exam alignment (`11/11` sections, `28/28` tools).

---

## 3-Day Map: 14 Modules × 6 Live Demos × 7 Production Scars

| Day | Time Block | Module(s) | Core Topic (Google Cloud Native Spine) | Threaded Demo | Production Scar(s) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Day 1** | `D1-B1` (09:00–10:30) | `M01` | Cloud AI 5-Layer Stack & Model API Discipline | — | `SCAR-1` (`15s` vs. `100s` + shared retry signal) |
| **Day 1** | `D1-B2` (10:45–12:15) | `M02` | Prompting, RAG 3 Decisions & Grounding (`Gemini` + `Agent Search`) | **`DEMO-1`** (RAG On/Off toggle) | `SCAR-2` (Silent 0-row RAG fallback) |
| **Day 1** | `D1-B3` (13:30–15:00) | `M03` | Low-Code Triage, `Workflow Builder` & `Antigravity` Coding-Agent Teaser | — | — |
| **Day 1** | `D1-B4` (15:15–17:15) | `M04` | Deterministic Tool-Calling Agents (`ADK` + `verify_poem_rhythm` referee, max-3 loop, 4-poet parallel collab) | **`DEMO-2`** (ReAct trace & referee loop) | `SCAR-3` (LLM self-grading prosody fails) |
| **Day 2** | `D2-B1` (09:00–10:30) | `M05` | Containerizing AI Apps & `Cloud Run` Concurrency / Event Scaling | — | `SCAR-4` (Idle CPU during LLM I/O wait) |
| **Day 2** | `D2-B2` (10:45–12:15) | `M06` | Async Queues (`Cloud Tasks` / `Pub/Sub`), `HTTP 202`, Idempotency & DLQ | **`DEMO-3`** (5-request `HTTP 202` spike) | `SCAR-5` (Missing tables silently wiping limits/audit) |
| **Day 2** | `D2-B3` (13:30–15:00) | `M07` | Vector Storage & Hybrid Retrieval (`Firestore` / `Vector Search` + `Cloud SQL pgvector`) | — | `SCAR-5` (Conn storm) · `SCAR-6` (Post-filter wipeout) |
| **Day 2** | `D2-B4` (15:15–17:15) | `M08`, `M09` | 3-Tier Semantic Cache (`Memorystore Redis` L1 → `pgvector` L2 → `Firestore` L3) & Pipeline Hygiene | **`DEMO-4`** (3-tier latency & pre-filter proof) | `SCAR-6` (Recall & TTL invalidation) |
| **Day 3** | `D3-B1` (09:00–10:30) | `M10` | Multimodal Photo-to-Poem & Open-Upload Defense (`Gemini` Vision + `Model Armor`) | **`DEMO-5A`** (Mobile QR photo-to-poem + block) | `SCAR-7` (Indirect prompt injection) |
| **Day 3** | `D3-B2` (10:45–12:15) | `M11` | Complex Vertical Ancient-Book OCR Pipeline (`Accuracy / Completeness / Truncation / Conflict` → feeds `DEMO-1`) | **`DEMO-5B`** (OCR → index closed loop) | `SCAR-7` (Vertical OCR scars) |
| **Day 3** | `D3-B3` (13:30–15:00) | `M12` | Security Boundaries in Code & IAM (`Secret Manager`, 3-tier auth, end-user audit, desensitized `Bid2` redlines) | **`DEMO-6A`** (Zero-plaintext `grep` + auth check) | `SCAR-7` (Service account vs. end-user audit) |
| **Day 3** | `D3-B4` (15:15–17:15) | `M13`, `M14` | OpenTelemetry Waterfall (`Cloud Trace` / Log Explorer), Alerting/Circuit-Breakers, 30-Day Rollout & Bridge to `WOW-AA-301` | **`DEMO-6B`** (Trace waterfall & 2 log queries) | — |

---

## Dual Delivery Modes (Enterprise-Ready)

Powered by the `Poetry / 声律华章` **Live / Mock Dual-Driver `DemoHub`**, this course runs cleanly in two modes without changing the slides:

1. **Standard Format — Lecture + 6 Threaded Live Demos (Primary):** Matches the proven `Azure-AI-三天精讲` delivery design: instructor drives all 6 `DemoHub` panels (`LIVE · GCP` or offline `MOCK · SANDBOX`), and **Day 3 `DEMO-5A` (QR photo-to-poem read aloud) is the single live participant hands-on moment**—making it ideal even for restricted corporate classrooms with zero VMs.
2. **Optional Hands-On Lab Extension:** When a client provisions a live Google Cloud sandbox project (or local Docker stack), engineers can additionally execute the 6 CLI + Web demos directly and inspect live `Cloud Tasks`, `pgvector`, `Memorystore Redis`, `Model Armor`, and `Cloud Trace` telemetry.

---

## Source Provenance & Swappable Cloud Skin

- **Pedagogical Lineage:** Adapted from the proven **14-module, 143-slide** practitioner baseline (`Azure-AI-三天精讲`, Aug 2026) and the working **`Poetry / 声律华章`** 6-panel React `DemoHub` + CLI suite (preserved in `Poetry@52475d4` / `archive/2026-09-29-azure-flavor/`).
- **Swappable Tool Layer (per [courseware-kit-schema-v0.2.md](../../../courseware-kit-schema-v0.2.md)):** Primary skin is **`gcp-foundation-2026.12`** (Google Cloud native); `course.yaml` also maps alternate profiles (`azure-foundry-2026.09` and `domestic-multicloud`).
- **Confidentiality Rule:** Zero confidential client documents or identifiers appear in this kit. Desensitized architectural lessons from prior enterprise bidding/compliance systems (`Bid2`) appear strictly as generic engineering redlines.

---

## Folder Contents

```text
agent-development-workshop/v2/foundation/
├── README.md                                  # This overview & 14×6×7 course map
├── course.yaml                                # Single-source manifest (WOW-AF-201, v2, Intermediate)
├── Course_Outline.md                          # Commercial outline (EN + 中文摘要)
├── Real_Production_Scars.md                   # Full catalog of 7 production scars & Stage 2 upgrades
├── Design_Rationale_and_Porting_Notes.md      # Why Poetry won, Demo 5 split, cut order, Node/Python split
├── Demo_Playbook_GCP.md                       # 15-resource GCP SKU/cost spec + B.1–B.4 + Demos 1–6
├── Day-1-Instructor-Guide.md                  # Minute-by-minute Day 1 run sheet (S1–S53, Demos 1–2)
├── Day-2-Instructor-Guide.md                  # Minute-by-minute Day 2 run sheet (S1–S46, Demos 3–4)
├── Day-3-Instructor-Guide.md                  # Minute-by-minute Day 3 run sheet (S1–S44, Demos 5–6)
├── Day-1-Slides_zh_Marp.md                    # Faithful 53-slide Chinese Marp port (GCP re-skinned)
├── Day-2-Slides_zh_Marp.md                    # Faithful 46-slide Chinese Marp port (GCP re-skinned)
├── Day-3-Slides_zh_Marp.md                    # Faithful 44-slide Chinese Marp port (GCP re-skinned, full M14)
├── Day-1-Slides_Marp.md                       # Concise English companion deck: M01–M04 + Demos 1–2
├── Day-2-Slides_Marp.md                       # Concise English companion deck: M05–M09 + Demos 3–4
├── Day-3-Slides_Marp.md                       # Concise English companion deck: M10–M14 + Demos 5–6
├── demo-gcp/                                  # Runnable zero-dep GCP DemoHub + 6 CLI scripts + Dockerfile
└── assessment/
    ├── foundation_exam_bank.yaml              # 20 items (100 pts, 5:2:3 types, 6:3:1 Intermediate) + 2 spares
    └── validate_foundation.py                 # Executable validator (coverage, ratios, links, confidentiality)
```

