# Day 3 — Scale It & Ship It

*Theme: multi-agent orchestration, enterprise scale, and shipping responsibly. Codebase: **ClawSwarm → OpenClaw**.*

**Goal:** Go from one agent to a coordinated team, learn to operate inside a codebase too big to read, and close the loop with the governance an agent needs before it touches real users. End on capstone demos.

**Outcome / Quality Gate:** A two-agent ClawSwarm completes a real task via cross-agent messaging, and the learner's capstone demo passes the final Quality Gate.

---

## Run sheet

| Time | Block | Format |
|---|---|---|
| 9:00–9:20 | Recap + the scaling problem | Lecture |
| 9:20–10:00 | ClawSwarm: orchestration patterns | Lecture |
| 10:00–11:30 | Lab A — Two-agent ClawSwarm | Hands-on |
| 11:30–11:45 | Break | |
| 11:45–12:30 | OpenClaw: navigating enterprise scale | Lecture + demo |
| 12:30–13:30 | Lunch | |
| 13:30–14:15 | Lab B — Architecture treasure hunt | Hands-on |
| 14:15–15:00 | Agent governance & ops | Lecture + checklist |
| 15:00–15:30 | Capstone polish + feature freeze | Hands-on |
| 15:30–16:15 | **Capstone demos** (Quality Gate) | Presentations |
| 16:15–16:30 | Close + paths forward | Reflection |

---

## 9:00–9:20 · Recap + the scaling problem

One agent hits two walls: the **context window** (it can't hold a big task) and **serial throughput** (it does one thing at a time). The fix isn't a bigger model — it's *more agents with smaller jobs and a shared memory.* That's today.

---

## 9:20–10:00 · ClawSwarm: orchestration patterns

Source: [module-6 / Day-4 ClawSwarm](../../module-6/Day-4-Multi-Agent-Iteration/01_ClawSwarm_Deep_Dive_Slides.md).

The canonical roles in a **Planner → Coder → Reviewer** workflow:
- **Planner** (a stronger model) — breaks the goal into a DAG of tasks.
- **Coder** (a faster model) — executes individual file modifications.
- **Reviewer** — runs the build/linter and bounces errors back to the Coder.

Where humans fit: **we set goals and define boundaries.** The rest loops autonomously.

**Shared memory as a blackboard** — the key trick for beating context limits. Agents read/write centralized files to hold state across hundreds of API calls:
- `GOALS.md` — what we're trying to achieve.
- `DECISIONS.md` — choices made and why.
- `PROJECT_STATUS.md` — current state of play.

---

## 10:00–11:30 · Lab A — Two-agent ClawSwarm

Guide: [ClawSwarm Guide](../../module-6/Day-4-Multi-Agent-Iteration/02_ClawSwarm_Guide.md).

Each learner spins up a **2-agent cluster** (e.g., Researcher + Engineer) that exchange **JSON-structured payloads** (via Docker Compose) to complete a task they brought from homework.

Minimum bar: the two agents pass at least one message each way and jointly produce an artifact neither could alone. Have them watch the blackboard files mutate in real time — that's the "aha."

> Stretch: add the third role (Reviewer) that gates the Engineer's output and forces one revision cycle.

**Facilitation:** the common failure is agents talking past each other — message schemas drift. That's the lesson: multi-agent reliability is a *contract* problem. Point at `DECISIONS.md` as the source of truth.

---

## 11:45–12:30 · OpenClaw: navigating enterprise scale

Source: [module-8 / Day-2 OpenClaw](../../module-8/Day-2-OpenClaw-Deep-Dive/01_OpenClaw_Slides.md).

The jump from your 2-agent toy to a **430K+ line monorepo** (CLI · Gateway · Agent Runtime · Plugin System · Infrastructure). The mindset shift:
- You **can't** read every file.
- You **must** trace specific paths through the architecture.
- AI helps you search — **you verify every answer by reading the code.**

The method: start from the edges (a CLI command), follow the data (what happens to a user message?), map the patterns (middleware? event-driven? plugin dispatch?), ask AI then confirm.

---

## 13:30–14:15 · Lab B — Architecture treasure hunt

Guide: [Codebase Navigation Guide](../../module-8/Day-2-OpenClaw-Deep-Dive/02_Codebase_Navigation_Guide.md).

Learners trace **3 critical paths** inward through the OpenClaw monorepo (e.g., "a user message from CLI to tool execution") and write a short architecture finding. This is the same loop they built on Day 1 — now they recognize it at 100x scale. The recognition *is* the deliverable.

> Stretch: find where the Plugin System enforces (or fails to enforce) the security boundaries they red-teamed on Day 2.

---

## 14:15–15:00 · Agent governance & ops

Sources: [module-2 / Day-5 Governance Lab](../../module-2/Day-5-Governance-Lab/01_Governance_Lab_Slides.md) · [module-8 / Day-3 Security Audit (LLM threat modeling)](../../module-8/Day-3-Security-Audit/01_Security_Audit_Slides.md).

Before an agent meets real users, walk the **pre-flight checklist** — synthesize everything from the three days:

1. **Boundaries** — least privilege; sandboxed; explicit allow-list of tools and paths. (Day 2)
2. **Verification** — a human Quality Gate or automated test gates consequential actions. (every day)
3. **Memory hygiene** — what's stored, where, for how long; can the user see and delete it.
4. **Observability** — logs of every tool call and decision; you can answer "what did it do and why."
5. **Failure plan** — what happens on hallucination or tool error; rollback and kill-switch.
6. **Injection resistance** — third-party content (skills, web, files) treated as untrusted input.

Frame this as the difference between a demo and a product. The Renaissance line: *human verification is non-negotiable for agents.*

---

## 15:00–15:30 · Capstone polish + feature freeze

At 15:00, **feature freeze** — borrowed from the hackathon discipline: stop building, start polishing. A clean 3-step agent demos better than a broken 10-step one. Learners rehearse a tight 4-minute demo once with a stopwatch.

---

## 15:30–16:15 · Capstone demos (final Quality Gate)

Each learner (or pair) gives a **4-minute demo** of the agent they carried across all three days. Required to pass:
- The agent runs live and uses **multiple routed tools** + **persistent memory**.
- They name **one boundary** that contains it (least privilege / sandbox).
- They show **one verification** step that gates its output.
- Bonus: a multi-agent handoff.

Graded pass / revise against the governance checklist. This is the capstone Quality Gate.

---

## 16:15–16:30 · Close + paths forward

Tie the ladder together: they built **Nanobot**, secured it into **NanoClaw**, scaled it toward **ClawSwarm**, and navigated **OpenClaw**. Point onward:
- Deepen orchestration with the full ClawSwarm/hackathon track ([module-6](../../module-6/)).
- Production reliability — SLOs, chaos, observability, incident response ([module-5](../../module-5/)).
- Enterprise security & threat modeling ([module-8 / Day-3](../../module-8/Day-3-Security-Audit/01_Security_Audit_Slides.md)).

### Instructor notes
- Lab A is the day's biggest risk for time overrun — keep the 2-agent bar firm; the 3rd role is stretch only.
- The governance block is what makes this a *professional* workshop and not a hackathon; don't let demos crowd it out.
- Collect the three Quality Gate artifacts (Day 1 skill, Day 2 audit, Day 3 demo) as the completion record.
