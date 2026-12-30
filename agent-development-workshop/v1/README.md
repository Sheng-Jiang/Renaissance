# Building AI Agents: A 3-Day Intensive Workshop

*Renaissance Developer Academy · Agent Development Track*

> **Active `v2` Edition (Dec 2026) — [`../v2/`](../v2/README.md) (`WOW-AA-301`)**  
> Looking for the updated **3-Day Agentic Architect & Harness Engineering Intensive (`v2`)** aligned 100% to Google Cloud's *Professional Agentic Architect* Exam Guide (`Antigravity` skills/hooks/subagents, `ADK`, `MCP`/`A2A`, `Agent/Skill Registry`, `evalset`/drift ops, `Principal Access Boundary` & `Model Armor`)? Go to [`../v2/`](../v2/README.md). These June 2026 `v1` OpenClaw-based materials remain preserved as historical quarry.

> **Active `v2` Edition (Dec 2026) — [`../v2/`](../v2/README.md) (`WOW-AA-301`)**  
> Looking for the updated **3-Day Agentic Architect & Harness Engineering Intensive (`v2`)** aligned 100% to Google Cloud's *Professional Agentic Architect* Exam Guide (`Antigravity` skills/hooks/subagents, `ADK`, `MCP`/`A2A`, `Agent/Skill Registry`, `evalset`/drift ops, `Principal Access Boundary` & `Model Armor`)? Go to [`../v2/`](../v2/README.md). These June 2026 `v1` OpenClaw-based materials remain preserved as historical quarry.

Build one real autonomous agent, end to end, in three days — then learn to secure it, scale it to a swarm, and navigate it at enterprise scale. This workshop adapts the strongest agent-focused material from across the eight-module Renaissance curriculum into a single, self-contained intensive.

---

## Why this course is different from the existing proposal

The earlier [5-day proposal](../../proposal-for-5-day-agent-development.md) spread agent content thinly across a week and treated the four OpenClaw codebases as scattered references. This redesign tightens everything around **one through-line**: a single agent the learner builds, hardens, and scales using the OpenClaw ecosystem as a deliberate progression of difficulty.

| | Old 5-day proposal | This 3-day workshop |
|---|---|---|
| Spine | Loose day-by-day topic tour | One agent carried across all 3 days; OpenClaw ecosystem as a difficulty ladder |
| Pacing | 5 days, assumes strong fundamentals | 3 days, built-in on-ramp for a mixed cohort |
| Verification | Mentioned | A graded "Quality Gate" checkpoint each day |
| Missing pieces | Skipped tool-routing depth, governance, observability | Folds in tool-selection, structured memory, failure modes, and an agent ops/governance close |
| Deliverable | A single markdown doc | Full kit: this syllabus, three instructor guides, and a presentation deck |

---

## The spine: the OpenClaw ecosystem as a difficulty ladder

Every day climbs one rung. The learner never throws work away — each agent is the previous one, leveled up.

```mermaid
graph LR
    N["Nanobot\n~4K lines Python\nThe loop, tools, memory"]
    NC["NanoClaw\ncontainer-isolated\nSecurity & sandboxing"]
    CS["ClawSwarm\nmulti-agent orchestrator\nPlanner / Coder / Reviewer"]
    OC["OpenClaw\n430K-line monorepo\nEnterprise navigation"]
    N --> NC --> CS --> OC
```

- **Nanobot** — minimal, auditable, ~4,000 lines of Python. The right place to *see* the whole agent loop. (Day 1)
- **NanoClaw** — the same agent, stripped down and locked inside a distroless Docker container. The right place to *break* an agent and then defend it. (Day 2)
- **ClawSwarm** — a multi-agent orchestrator (Planner → Coder → Reviewer) coordinating over shared-memory "blackboards." The right place to *scale horizontally*. (Day 3 AM)
- **OpenClaw** — a 430K+ line enterprise monorepo. The right place to learn you *can't read everything* and must trace paths and verify. (Day 3 PM)

---

## Who this is for

A **mixed-level bootcamp cohort**. Learners can write basic Python (or Node) and use Git, but range from "never built an agent" to "shipped a side-project bot." The design absorbs that spread:

- A **45-minute on-ramp** on Day 1 morning gets everyone to the same baseline (API keys, environment, the mental model of the agent loop).
- **Stretch goals** on every lab keep the fast learners busy without leaving anyone behind.
- **Pair-and-share** checkpoints let stronger learners reinforce by teaching.

### Prerequisites (send 1 week ahead)
- Basic Python or Node.js; comfort on the command line.
- Git/GitHub account and a working `git` install. (Learners who need a refresher: the [GitHub Bootcamp add-on](../../module-1/Add-On-GitHub-Bootcamp/01_GitHub_Bootcamp_Slides.md) is optional pre-work.)
- Docker Desktop installed and running (required for Day 2).
- An API key (Claude, Gemini, or a local **Ollama** instance for cost-free runs).
- Repos pre-forked: `Nanobot`, `NanoClaw`, `ClawSwarm` starter, and read access to the `OpenClaw` monorepo.

---

## Learning outcomes

By the end of the three days a learner can:

1. Explain and trace the core agent loop — `message → prompt/LLM → tool extraction → execution → loop` — in a real codebase.
2. Build and extend a working single agent with a custom skill/tool.
3. Diagnose the two failure classes that sink agents — **tool-selection errors** and **confident hallucination** — and design prompts and descriptions that prevent them.
4. Give an agent **structured, persistent memory** (short-term, long-term, episodic) backed by files.
5. Contain an autonomous agent under the **principle of least privilege**, and red-team it for workspace escapes and prompt injection.
6. Stand up a **multi-agent** Planner/Coder/Reviewer workflow coordinating over shared blackboards.
7. Navigate an **enterprise-scale** agent codebase by tracing paths rather than reading everything.
8. Apply an **agent governance / ops** checklist before putting an agent in front of real users.

---

## The Quality Gate (the verification thread)

The Renaissance core value is *creating clarity from chaos*, and its non-negotiable rule for AI work is **human verification**. Every day ends at a **Quality Gate**: a short, concrete checkpoint where the learner must prove their agent does what they claim — by demoing it, by showing a passing test, or by producing an audit artifact. Agents that "probably work" do not pass. This is graded lightly (pass / revise) and is the backbone of the workshop.

---

## Schedule at a glance

| | **Day 1 — Build It** | **Day 2 — Make It Capable & Safe** | **Day 3 — Scale It & Ship It** |
|---|---|---|---|
| **Theme** | The agent loop, hands-on | Tools, memory, failure modes, sandboxing | Multi-agent, enterprise scale, governance |
| **Codebase** | Nanobot | Nanobot → NanoClaw | ClawSwarm → OpenClaw |
| **AM** | On-ramp + agent anatomy; read & run Nanobot | Multi-tool routing + structured memory | ClawSwarm: Planner/Coder/Reviewer lab |
| **PM** | Extend Nanobot with a custom skill | Failure modes (Bug Safari) + NanoClaw security lab | OpenClaw navigation + governance + capstone demos |
| **Quality Gate** | Your agent runs locally and uses your new skill | Your agent has 3 tools + persistent memory and survives a red-team attempt | A two-agent swarm completes a task; capstone demo passes |

Each day is roughly 6.5 contact hours: 9:00–12:00, lunch, 13:00–16:30, with the Gate at the end.

---

## Package contents

- **`README.md`** — this syllabus / course overview.
- **`Day-1-Instructor-Guide.md`** — minute-by-minute run sheet, talking points, lab setup, stretch goals, and Gate rubric.
- **`Day-2-Instructor-Guide.md`** — same, for tools, memory, failure modes, and sandboxing.
- **`Day-3-Instructor-Guide.md`** — same, for multi-agent orchestration, enterprise navigation, governance, and capstone.
- **`Agent_Development_Workshop_Overview.pptx`** — a presentable overview deck for kicking off the workshop or pitching it to stakeholders.

---

## Source materials (what this is adapted from)

This workshop reuses and re-sequences existing Renaissance assets. Instructors can pull slides and labs directly:

| Workshop segment | Source in repo |
|---|---|
| Agent anatomy & the loop | [module-1 / Day-3 Agent Architecture](../../module-1/Day-3-Agent-Architecture/01_Agent_Architecture_Slides.md) |
| Read & run Nanobot | [module-1 / Day-3 / Nanobot Deep Dive](../../module-1/Day-3-Agent-Architecture/02_Exercise_Nanobot_Deep_Dive.md) |
| Extend Nanobot | [module-1 / Day-3 / Extend Nanobot](../../module-1/Day-3-Agent-Architecture/03_Exercise_Extend_Nanobot.md) |
| Prompt structure (on-ramp) | [module-2 / Day-1 Prompt Engineering](../../module-2/Day-1-Prompt-Engineering/01_Prompt_Engineering_Slides.md) |
| Multi-tool & memory | [module-2 / Day-4 Advanced Agents](../../module-2/Day-4-Advanced-Agents/01_Advanced_Agents_Slides.md) · [Multi-Tool Sprint](../../module-2/Day-4-Advanced-Agents/02_Sprint_Multi_Tool.md) · [Memory Sprint](../../module-2/Day-4-Advanced-Agents/03_Sprint_Memory_System.md) |
| Failure modes | [module-2 / Day-2 AI Bug Safari](../../module-2/Day-2-AI-Bug-Safari/01_Bug_Safari_Slides.md) |
| Verification / review | [module-2 / Day-3 Review Workflows](../../module-2/Day-3-Review-Workflows/01_Review_Workflows_Slides.md) |
| Sandboxing & security | [module-4 / Day-4 Agent Security NanoClaw](../../module-4/Day-4-Agent-Security-NanoClaw/01_Agent_Security_Slides.md) · [Security Lab](../../module-4/Day-4-Agent-Security-NanoClaw/02_Security_Lab.md) |
| Multi-agent orchestration | [module-6 / Day-4 ClawSwarm](../../module-6/Day-4-Multi-Agent-Iteration/01_ClawSwarm_Deep_Dive_Slides.md) · [ClawSwarm Guide](../../module-6/Day-4-Multi-Agent-Iteration/02_ClawSwarm_Guide.md) |
| Enterprise navigation | [module-8 / Day-2 OpenClaw](../../module-8/Day-2-OpenClaw-Deep-Dive/01_OpenClaw_Slides.md) · [Navigation Guide](../../module-8/Day-2-OpenClaw-Deep-Dive/02_Codebase_Navigation_Guide.md) |
| Governance & ops | [module-2 / Day-5 Governance Lab](../../module-2/Day-5-Governance-Lab/01_Governance_Lab_Slides.md) · [Security Audit (LLM threat modeling)](../../module-8/Day-3-Security-Audit/01_Security_Audit_Slides.md) |

> Slides are Marp Markdown and compile straight to `.pptx`/`.html`. Keep the Nanobot → NanoClaw → ClawSwarm → OpenClaw naming as the connective tissue throughout.
