# Stage 2 (`WOW-AA-301`) 2-Day Compression Spec

> **Status:** Draft spec saved `2027-01-01` — **no live curriculum files have been modified yet.** All active Stage 2 files remain on the validated 3-day / `19.5h` (12-block) baseline until implementation begins next week.

---

## 1. Rationale

Compressing Stage 2 (`WOW-AA-301`, Agentic Architect & Harness Engineering) from **3 days (`19.5h`, 12 blocks)** to **2 days (`13.0h`, 8 blocks)** improves both delivery cadence and portfolio fit:

- **Clean 5-day workweek:** Stage 1 ([`WOW-AF-201`](../foundation/README.md), 3 days) + Stage 2 ([`WOW-AA-301`](README.md), 2 days) = **3 + 2 = 5 days** end-to-end.
- **Zero overlap with Stage 1:** Stage 1 already covers low-code triage basics, `Cloud Run` async scaling, `Memorystore Redis` / `Cloud SQL pgvector` / `Firestore`, `Model Armor`, and OpenTelemetry fundamentals, so Stage 2 can move faster through Section 1 and focus lab time on harnesses, `ADK` / `A2A`, `evalset`, and `Principal Access Boundary (PAB)`.
- **100% exam traceability preserved:** Retains all **11/11** Google Cloud *Professional Agentic Architect* exam sections (`1.1`–`5.2`) and all **28/28** in-scope GCP tools from [course.yaml](course.yaml).

---

## 2. Proposed 2-Day Schedule (`13.0h`, 8 Blocks)

| Day & Block | Time (Duration) | Proposed 2-Day Scope | Exam Sections | Hands-On / Gate |
| :--- | :--- | :--- | :---: | :--- |
| **Day 1 · `D1-B1`** | `09:00–10:15` (75m) | Agentic Triage & Enterprise Grounding (fast-track; Stage 1 covered basics) | `1.1`, `1.2` | Live demo walkthrough (condenses old `LAB-1A`) |
| **Day 1 · `D1-B2`** | `10:30–12:15` (105m) | Sandboxed Coding Agents & `Antigravity` Harness (`MCP`, `SKILL.md`, hooks, subagents, `Agents CLI`) + [`EP01`](../real-practice-in-focus/EP01_Lauren_Tan_Poteto_Inverted_Trust_Pyramid.md) | `2.1`, `2.2` | **Lab 1** (merges `LAB-1B` + `LAB-2`) |
| **Day 1 · `D1-B3`** | `13:15–15:00` (105m) | Custom `ADK` Agents, Model Economics (`Model Garden`) & Tenant-Isolated Reranked RAG | `3.1`, `3.2` | **Lab 2** (core of `LAB-3`) |
| **Day 1 · `D1-B4`** | `15:15–17:00` (105m) | Multi-Agent Orchestration (`MCP` + `A2A`, `Agent Registry`, `Agent Runtime`) | `3.3` | **Lab 2 cont. + Gate 1** (merges `LAB-4`) |
| **Day 2 · `D2-B1`** | `09:00–10:45` (105m) | Continuous Eval Sensors: Golden Datasets, `ADK evalset`, Autoraters & `BigQuery` CI Gate | `4.1` | **Lab 3A** (was `LAB-5A`) |
| **Day 2 · `D2-B2`** | `11:00–12:30` (90m) | Runtime Deployment (`Cloud Run`/`GKE`/`Agent Runtime`) & 3-Scar Drift/Loop/Latency Safari | `4.2` | **Lab 3B** (was `LAB-5B`) |
| **Day 2 · `D2-B3`** | `13:30–15:00` (90m) | `Agent Identity`, `Principal Access Boundary (PAB)` & `Agent Gateway` | `5.1` | **Lab 4A** (was `LAB-6A`) |
| **Day 2 · `D2-B4`** | `15:15–17:00` (105m) | `Model Armor`, `SDP`/DLP, `HITL` Interrupts, Red-Team & Mock Exam Debrief | `5.2` | **Lab 4B + Gate 2** (was `LAB-6B`) |

**Contact-hours check:**
- Day 1: `75 + 105 + 105 + 105 = 390 min` = **`6.5h`**
- Day 2: `105 + 90 + 90 + 105 = 390 min` = **`6.5h`**
- Total: `780 min` = **`13.0h`** (8 blocks)

---

## 3. Lab & Quality Gate Consolidation Map

Preserves all 8 named architectural reasoning errors (`AA-RE-01`–`AA-RE-08`) from [Labs_and_Quality_Gates.md](Labs_and_Quality_Gates.md) and keeps `EP01` (Lauren Tan / `@poteto`) immediately ahead of the harness build in `D1-B2`.

| Current (3-Day / 3 Gates) | Target (2-Day / 2 Gates) | Block | Change Summary |
| :--- | :--- | :---: | :--- |
| `LAB-1A` (Grounded State Flow) | Live Demo Walkthrough | `D1-B1` | Instructor-driven walkthrough to save 45m of setup overhead |
| `LAB-1B` + `LAB-2` (Sandbox Patch + Harness) | **Lab 1** | `D1-B2` | Single sandboxed repo combining vuln fix + `SKILL.md` / `before_tool` hook / subagent / `Agents CLI` |
| `LAB-3` + `LAB-4` (`ADK` + RAG + `A2A`) | **Lab 2 + Quality Gate 1** | `D1-B3`, `D1-B4` | Pre-wired `Memory Bank` / `Cloud SQL` starter so learners focus on model routing, reranking, `A2A` handoff & Gate 1 |
| `LAB-5A` (`ADK evalset` CI Gate) | **Lab 3A** | `D2-B1` | Retained intact |
| `LAB-5B` (3-Scar Drift/Loop/Latency Safari) | **Lab 3B** | `D2-B2` | Retained intact |
| `LAB-6A` (`PAB` + `Agent Gateway`) | **Lab 4A** | `D2-B3` | Retained intact |
| `LAB-6B` (`Model Armor` / DLP / `HITL` Red-Team) | **Lab 4B + Quality Gate 2** | `D2-B4` | Retained intact with final Red-Team + mock exam debrief |

---

## 4. Implementation Checklist (Next Week)

- [ ] [course.yaml](course.yaml): Set `duration_days: 2`, `contact_hours: 13.0`, replace 12 schedule blocks with the 8 blocks above, and re-map `exam_alignment` (`11/11` sections) and `in_scope_tools_coverage` (`28/28` tools).
- [ ] Instructor guides: Consolidate `Day-1-Instructor-Guide.md`, `Day-2-Instructor-Guide.md`, and `Day-3-Instructor-Guide.md` into `Day-1-Instructor-Guide.md` and `Day-2-Instructor-Guide.md`; retire `Day-3-Instructor-Guide.md`.
- [ ] Slide decks: Consolidate `Day-1-Slides_Marp.md`, `Day-2-Slides_Marp.md`, and `Day-3-Slides_Marp.md` into `Day-1-Slides_Marp.md` and `Day-2-Slides_Marp.md`; retire `Day-3-Slides_Marp.md`; update [Slides_Overview_Marp.md](Slides_Overview_Marp.md).
- [ ] Core docs: Update [Labs_and_Quality_Gates.md](Labs_and_Quality_Gates.md), [Course_Outline_Commercial.md](Course_Outline_Commercial.md), [architect/README.md](README.md), [v2/README.md](../README.md), and Stage 1 bridge mentions pointing to `WOW-AA-301` (`3 days` → `2 days`).
- [ ] [assessment/exam_blueprint_and_sample_bank.yaml](assessment/exam_blueprint_and_sample_bank.yaml): Re-map `taught_in_block` for all 20 scored items + 2 spares to `D1-B1`–`D2-B4` while preserving `10:4:6` (`5:2:3`) item types and `12:4:4` (`6:2:2`) Advanced difficulty ratios.
- [ ] [assessment/validate_kit.py](assessment/validate_kit.py): Update `EXPECTED_BLOCK_COUNT = 8` (schedule arithmetic auto-checks against `course.yaml` `contact_hours: 13.0`).
- [ ] [scripts/test_harness.py](../../../scripts/test_harness.py): Update `TestArchitectMutations` fixtures/assertions to match the 8-block / 2-day baseline.
- [ ] Re-run `python3 scripts/check_repo.py && python3 -m unittest discover -s scripts -p "test_*.py" -v` (both must exit `0`).

---

## 5. Open Decisions Before Implementation

1. **Section 1 (`1.1`, `1.2`) scope:** Keep condensed to 75m in `D1-B1` so `WOW-AA-301` remains 100% standalone aligned to the *Professional Agentic Architect* exam guide (**recommended**), vs. dropping Section 1 entirely and requiring Stage 1 strictly.
2. **Follow-on deliverables after compression:** Decide whether to build runnable starter/scarred lab repositories for `LAB-1`–`LAB-4B` and/or Chinese (`_zh_Marp.md`) decks for Stage 2.

