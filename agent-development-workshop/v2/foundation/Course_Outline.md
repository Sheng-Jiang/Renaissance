# Agent Foundation (`WOW-AF-201`, `v2`) — Commercial Course Outline

**3 Days (19.5 Contact Hours) · Intermediate · Stage 1 of the Two-Stage Google Cloud Agentic Ladder**

---

## Executive Summary

Most enterprise AI initiatives do not fail because the foundation model is too weak—they fail on **production plumbing**: timeouts that kill running requests, silent empty RAG fallbacks, containers that refuse to scale because CPU looks idle, vector queries that silently drop minority filters, unguarded image uploads, and audit logs that record a service account instead of the human who clicked submit.

**Agent Foundation (`WOW-AF-201`)** is a practitioner-led, 3-day intensive built around **one running reference application (`Poetry / 声律华章`)**, **6 threaded live demos**, and **7 real production scars** harvested from live deployments—delivered natively on **Google Cloud** (with swappable Azure and domestic multi-cloud skins).

Graduates leave ready to ship reliable single- and multi-tool cloud AI applications—and prepared to step up directly into **Stage 2: Agentic Architect & Harness Engineering ([`WOW-AA-301`](../architect/README.md))**.

---

## Who Should Attend

- Backend, full-stack, and cloud engineers moving LLM/RAG prototypes into production
- Tech leads and solution engineers owning enterprise AI reliability, cost, and latency
- Cohorts preparing to advance into **Stage 2 (`WOW-AA-301`)** and the Google Cloud *Professional Agentic Architect* blueprint

## Delivery Modes

| Mode | Environment Needed | Best For |
| :--- | :--- | :--- |
| **Lecture + 6 Live Demos (Primary)** | Single projector + browser + participant phones | Standard proven format (matches `Azure-AI-三天精讲`): works even in restricted corporate networks via Live/Mock **`DemoHub`**. Day 3 **`DEMO-5A`** QR **photo-to-poem** is the single live participant hands-on moment |
| **Optional Hands-On Lab Extension** | Shared Google Cloud sandbox (or local Docker) | Engineering squads who want to additionally execute `ADK`, `Cloud Run`, `pgvector`, `Redis`, `Model Armor`, and `Cloud Trace` CLI scripts directly |

---

## 3-Day Curriculum Overview

### Day 1 — Cloud AI Foundations, Grounding & Deterministic Agents (`M01`–`M04` · 6.5h)
- **M01:** Cloud AI 5-layer stack & API discipline (*Scar: `15s` SDK timeout vs. `100s` run + shared retry signal*)
- **M02:** Prompting, RAG's 3 core decisions & grounding with **`DEMO-1`** (RAG On/Off toggle in `Gemini` + `Agent Search`, *Scar: silent 0-row RAG fallback*)
- **M03:** Low-code triage (`Workflow Builder`) vs. custom code + **`Antigravity` coding-agent teaser**
- **M04:** Deterministic tool-calling agents in `ADK` with pure-function referee (`verify_poem_rhythm`, max-3 self-correction loop, 4-poet parallel collaboration) & **`DEMO-2`**

### Day 2 — Cloud Architecture, Async Queues & 3-Tier Data (`M05`–`M09` · 6.5h)
- **M05:** Containerizing AI apps & `Cloud Run` concurrency/event autoscaling (*Scar: flat CPU during LLM I/O wait*)
- **M06:** Async queues (`Cloud Tasks`/`Pub/Sub`), `HTTP 202`, idempotency keys, DLQ & **`DEMO-3`** 5-request burst (*Scar: missing DB tables wiping rate limits & audit logs*)
- **M07:** Vector storage & hybrid retrieval (`Firestore`/`Vector Search` + `Cloud SQL pgvector`, *Scars: post-filter recall wipeout & serverless connection storm*)
- **M08 & M09:** 3-tier semantic cache (`Memorystore Redis` L1 **`1.8ms` HIT, ~76×** → `Cloud SQL pgvector` L2 / `Firestore` L3 **`28–138ms` MISS**), TTL invalidation & data pipeline hygiene with **`DEMO-4`** (*`978`-poem corpus, `0.57%` 白居易 post-filter wipeout*)

### Day 3 — Multimodal Reality, Security Boundaries & Day-2 Ops (`M10`–`M14` · 6.5h)
- **M10:** Multimodal photo-to-poem & open-upload indirect prompt injection defense (`Gemini` Vision + `Model Armor`) with **`DEMO-5A`** mobile QR live session
- **M11:** Complex vertical traditional Chinese ancient-book OCR pipeline (**Accuracy / Completeness / Truncation / Conflict**, thresholds set by error cost) feeding verified chunks **back into `DEMO-1`'s index** (**`DEMO-5B`**)
- **M12:** *"Boundaries live in code & IAM, never prompts"* — `Secret Manager` zero-plaintext, 3-tier auth, end-user identity audit logs & desensitized enterprise redlines (**`DEMO-6A`**)
- **M13 & M14:** OpenTelemetry trace waterfall (`Cloud Trace` / 2 Cloud Logging queries, **`DEMO-6B`**), alerting/circuit-breakers, 30-day rollout checklist & bridge to **Stage 2 (`WOW-AA-301`)**

---

## Certification & Quality Assurance

- **Intermediate Exam Bank:** 20 calibrated scenario items (100 pts, `5:2:3` Single/Multi/T-F, `6:3:1` Easy/Medium/Hard) + 2 separate spares, automated by `assessment/validate_foundation.py`.
- **Take-Home Assets:** Full 3-day Marp slide decks, `Demo_Playbook_GCP.md`, `Real_Production_Scars.md`, and the Live/Mock dual-driver `DemoHub` specification.

---

## 中文课程大纲摘要（管理层与技术负责人速览）

- **课程定位：** **`WOW-AF-201` Agent Foundation（第一阶段 · 中级 · 3 天 / 19.5 学时）**，为进入第二阶段 **`WOW-AA-301` Agentic Architect（高级 · 对标 Google Cloud 认证蓝图）** 打下扎实的云原生 AI 工程底座。
- **差异化亮点：** 拒绝空谈框架与玩具 Demo。以真实上线并演进过的 **「声律华章 / Poetry」** 作为统一参考应用，基于 **14 个模块 × 6 个串联现场演示（支持 Live / Mock 双驱动与零虚拟机受限内网教室）× 7 个真实生产踩坑记录（超时截断、RAG 静默 0 行、确定性规则裁判、CPU 假空闲扩容、缺表静默与连接风暴、pgvector 后过滤召回清零、竖排古籍 OCR 与提示词注入防线）**，全部原生落地 Google Cloud（并保留 Azure 与国产多云可替换皮肤）。
- **核心收益：** 结业后团队能够独立交付可观测、可限流、有硬安全边界、低幻觉且可异步扛峰值的生产级 LLM 与 Agent 服务，并清晰掌握 30 天企业落地清单与下一阶段架构师进阶路径。

