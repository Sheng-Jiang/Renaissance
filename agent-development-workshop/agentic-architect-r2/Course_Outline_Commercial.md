# Commercial Course Outline — Agentic Architect & Harness Engineering (`WOW-AA-301`)

**Duration:** 3 Days (19.5 Contact Hours) · **Level:** Advanced / Practitioner-Architect  
**Certification Alignment:** 100% mapped to the **Google Cloud Professional Agentic Architect** Exam Guide (`13% / 17% / 33% / 22% / 15%`)  
**Delivery Modes:** Enterprise In-House Cohort · Cloud / Telco Partner Certification Bootcamp · Live Virtual Lab Cohort

---

## Executive Positioning (Why Enterprises Buy This Course in 2027)

Most enterprise agent initiatives do not fail because the base LLM lacks intelligence—they fail at **Day 91**: when prototypes meet legacy data permissions, context rot, silent retrieval drift, runaway reasoning loops, and missing access boundaries (driving Gartner's forecast that 70% of vendor-built agentic systems will be abandoned by 2028).

This 3-day intensive trains **internal Forward Deployed Engineers (FDE v2.0), Platform Engineers, and Cloud Architects** on the exact formula defining production AI engineering:

$$\text{Reliable Enterprise Agent} = \text{Model Selection} + \text{Declarative Harness (Guides \& Sensors)} + \text{Outside-Model Governance}$$

Participants work on a **realistic, scarred enterprise multi-agent codebase**—not greenfield toy bots—while covering **every domain and all 28 in-scope tools** of Google Cloud's *Professional Agentic Architect* certification.

---

## Learning Objectives

By the close of Day 3, participants will be able to:
1. **Triage Low-Code vs. Custom Code (`Section 1 · 13%`):** Build state-based workflows in `Gemini Enterprise Workflow Builder` and `CX Agent Studio` over proprietary `Agent Search` and multimodal assets—and apply hard architectural kill-switches when custom code is required.
2. **Engineer Coding-Agent Harnesses (`Section 2 · 17%`):** Configure `Antigravity` and `Claude Code` inside isolated `GKE` / `Cloud Workstations` sandboxes with `MCP` servers, progressive-disclosure `SKILL.md` packs, deterministic hooks, rules, subagents, and `Agents CLI`.
3. **Architect Custom Stateful & Multi-Agent Systems (`Section 3 · 33%`):** Select optimal models (`LLM` vs. `SLM`, `Model Garden` OSS vs. SaaS), build `ADK` agents backed by `Memory Bank` / `Cloud SQL` / `Firestore` / `Redis`, enforce `Agent Identity` over `RAG Engine` / `Vector Search` with reranking, register reusable assets in `Agent Registry` & `Skill Registry`, and orchestrate `MCP` + `Agent2Agent (A2A)` workflows.
4. **Automate Evaluation & Diagnose Production Scars (`Section 4 · 22%`):** Build golden datasets, `ADK evalset` CI regression gates, `Gen AI evaluation service` pipelines, and custom autoraters; deploy across `Agent Runtime`, `Cloud Run`, and `GKE`; troubleshoot live drift, reasoning loops, and tool-latency spikes in `Cloud Trace` & `Cloud Logging`.
5. **Enforce Outside-Model Security & Governance (`Section 5 · 15%`):** Lock down agent-to-tool OAuth 2.0, `Principal Access Boundary (PAB)` policies, `Agent Gateway` monitoring, `Model Armor`, `Sensitive Data Protection`, and deterministic Human-in-the-Loop (`HITL`) interrupts.

---

## 3-Day Agenda Overview

| Day | Morning (09:00–12:15) | Afternoon (13:15–17:00) | End-of-Day Verification |
| :--- | :--- | :--- | :--- |
| **Day 1** · *Triage & Coding-Agent Harnesses* | Low-code state flows (`Workflow Builder`, `CX Agent Studio`), `Agent Search` & multimodal ingestion (**Lab 1A**) | Sandboxed `Antigravity` / `Claude Code`, `MCP` wiring, vuln patching (**Lab 1B**), custom `SKILL.md`, hooks, subagents & `Agents CLI` (**Lab 2**) | **Quality Gate 1:** Custom skill + deterministic hook blocks unsafe action & beats no-skill baseline |
| **Day 2** · *Custom ADK, RAG & A2A Swarms* | `LLM` vs. `SLM` / `Model Garden` economics; stateful `ADK` agents, `Memory Bank` & `Skill Registry` (**Lab 3**) | Hybrid `RAG Engine` / `Vector Search` + reranking + `Agent Identity`; multi-agent `MCP` + `A2A` orchestration via `Agent Registry` (**Lab 4**) | **Quality Gate 2:** 2-agent `ADK` + `A2A` workflow completes cross-domain task with zero tenant leak |
| **Day 3** · *Eval Sensors, Drift Ops & PAB Governance* | Golden sets, `ADK evalset`, `Gen AI evaluation service` & autoraters (**Lab 5A**); `Agent Runtime` / `Cloud Run` deployment & **Drift/Loop Safari** (**Lab 5B**) | OAuth 2.0, `Principal Access Boundary (PAB)` & `Agent Gateway` (**Lab 6A**); `Model Armor`, DLP & `HITL` red-team (**Lab 6B**) + **Mock Certification Exam** | **Quality Gate 3:** CI `evalset` passes, `PAB` + `Model Armor` stop red-team exploit, mock exam debriefed |

---

## Target Audience

- Cloud Architects, Solutions Architects, and Principal/Senior Software Engineers preparing for **Google Cloud Certified Professional Agentic Architect**.
- Internal **Forward Deployed Engineering (FDE v2.0)** and **AI Platform** teams building reusable enterprise agent infrastructure.
- AI Security, SRE, and Governance Engineers responsible for production agent reliability and compliance.

---

## 中文课程大纲摘要（适用于大中华区企业内训与云/运营商认证渠道）

- **课程名称：** 企业级智能体架构师与 Harness 工程实战（3 天 / 18–19.5 学时 · 高级）
- **认证对齐：** 100% 覆盖 Google Cloud *Professional Agentic Architect* 认证考纲五大模块（低代码编排 13% · 编程智能体与 Harness 定制 17% · ADK/RAG/MCP/A2A 自定义智能体开发 33% · 持续评测与生产排障 22% · Agent Identity/PAB/Model Armor 安全治理 15%）；同时支持按企业环境切换为**多云 / 国产大模型（Qwen / DeepSeek）兼容底座**。
- **适用人群：** 企业内部驻场工程师（FDE）、AI 平台架构师、云架构师、技术负责人及 AI 安全合规工程师。
- **教学特色：** 摒弃“零伤疤玩具 Demo”，采用带真实生产缺陷的企业级多智能体代码仓进行**故障狩猎（Drift / 死循环 / 越权调用 / 多模态间接注入）**，每日设置硬性 **Quality Gate（质量关口）**，配套结业模拟考与逐题推理诊断。
- *注：培训中讲师会根据学员的技术背景与企业实际云底座情况进行适当调整。*
