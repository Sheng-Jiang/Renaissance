# Day 1 — Build It

*Theme: the agent loop, hands-on. Codebase: **Nanobot**.*

**Goal:** Every learner leaves Day 1 with a working agent running on their own machine, extended with a skill they wrote themselves. By tonight, "an agent" is no longer a black box — it's a loop they can point to in code.

**Outcome / Quality Gate:** The learner's Nanobot fork runs locally and successfully invokes a custom skill they built.

---

## Run sheet

| Time | Block | Format |
|---|---|---|
| 9:00–9:45 | On-ramp: baseline everyone | Guided setup + mini-lecture |
| 9:45–10:45 | Agent anatomy: the loop | Lecture + live trace |
| 10:45–11:00 | Break | |
| 11:00–12:00 | Lab A — Read & run Nanobot | Hands-on, paired |
| 12:00–13:00 | Lunch | |
| 13:00–13:30 | Prompt structure for agents | Mini-lecture |
| 13:30–15:30 | Lab B — Extend Nanobot with a custom skill | Hands-on |
| 15:30–16:15 | Pair demos + code-read swap | Paired |
| 16:15–16:30 | **Quality Gate** + homework | Checkpoint |

---

## 9:00–9:45 · On-ramp (mixed-cohort equalizer)

The cohort ranges from "never built an agent" to "shipped a bot." Use this block to remove the environment friction that otherwise eats the morning.

Checklist projected on screen, learners work through it; helpers float:
- Repo forked and cloned (`Nanobot`).
- Python env created, dependencies installed.
- One of: API key exported (`ANTHROPIC_API_KEY` / `GEMINI_API_KEY`) **or** local Ollama model pulled and running.
- A "hello, are you alive" prompt returns a completion.

**Talking point while they work:** the only thing that separates a chatbot from an agent is that an agent can *act* — it can call tools and loop on the result. Everything today is about that one idea.

> Stretch (for those who finish setup in 10 minutes): skim Nanobot's directory tree and write down a guess at which file holds the main loop. We'll check it.

---

## 9:45–10:45 · Agent anatomy: the loop

Source slides: [module-1 / Day-3 Agent Architecture](../../module-1/Day-3-Agent-Architecture/01_Agent_Architecture_Slides.md).

Three properties that make something an *agent*, not an assistant:
- **Autonomy** — acts without step-by-step human prompting.
- **Persistence** — keeps state across turns and sessions.
- **Integration** — reaches the outside world via tools (files, APIs, shell, browser).

Then draw the loop on the board and **trace it live in Nanobot**:

```
user message
   → assemble prompt (system + memory + history + tool specs)
   → LLM call
   → parse response for a tool call
   → execute tool, capture result
   → feed result back into the loop
   → repeat until the LLM answers with no tool call
```

Have learners point to where each arrow lives in the Nanobot source. The payoff: the "magic" is a `while` loop with string parsing. Introduce the OpenClaw ladder here so they know where the week is going: **Nanobot (today) → NanoClaw (tomorrow, secured) → ClawSwarm & OpenClaw (Day 3, scaled).**

---

## 11:00–12:00 · Lab A — Read & run Nanobot

Guide: [Nanobot Deep Dive](../../module-1/Day-3-Agent-Architecture/02_Exercise_Nanobot_Deep_Dive.md).

Pairs work through:
1. Run Nanobot; give it a small task (e.g., "create a file and write a haiku in it"). Watch the loop in the logs.
2. Find and annotate: where memory lives, where tools are registered, where the message cycle iterates.
3. Each pair writes a 3-sentence "how this agent works" in their own words.

**Facilitation:** circulate and ask "show me the line where it decides to use a tool." If they can point at it, they've got the model.

> Stretch: run it against a local Ollama model *and* a hosted API; note where behavior diverges (smaller models pick tools worse — a preview of tomorrow's tool-selection problem).

---

## 13:00–13:30 · Prompt structure for agents

Source: [module-2 / Day-1 Prompt Engineering](../../module-2/Day-1-Prompt-Engineering/01_Prompt_Engineering_Slides.md).

Agents live or die on their system prompt. Teach the layered structure they'll reuse all week:
**Context · Task · Constraints · Output format · Verification hooks.**

Emphasize the last one. A verification hook ("after editing, run the test and report the result") is the in-prompt version of the Quality Gate. This is the bridge from "AI multiplier" to "human quality gate."

---

## 13:30–15:30 · Lab B — Extend Nanobot with a custom skill

Guide: [Extend Nanobot](../../module-1/Day-3-Agent-Architecture/03_Exercise_Extend_Nanobot.md).

Each learner adds **one** new skill to their agent. Offer a menu so the mixed cohort self-levels:
- **Starter:** a "word/line counter" or "current time/date" tool.
- **Core:** a GitHub issue summarizer (reads an issue, returns a 3-bullet summary).
- **Stretch:** a Markdown "Study Buddy" that reads a notes file and quizzes the user.

Deliverable per learner: the tool is registered, has a **precise description** (foreshadowing tomorrow), and the agent calls it correctly on demand.

**Facilitation cue:** when an agent calls the wrong tool, don't fix it for them — have them tighten the tool's description and re-run. That *is* the lesson.

---

## 15:30–16:15 · Pair demos + code-read swap

Each learner demos their skill to a partner, then reads the partner's skill code and asks one "what happens if…" question. Stronger learners reinforce by explaining; quieter ones get a low-stakes audience. This is also light verification practice.

---

## 16:15–16:30 · Quality Gate + homework

**Gate (pass / revise):** Live, the learner sends a prompt that triggers their custom skill and the agent completes it. No "it worked earlier" — it runs now.

**Homework:**
- One paragraph: "What is my agent *not* allowed to do, and what stops it?" (Primes Day 2 security.)
- Skim the [Bug Safari slides](../../module-2/Day-2-AI-Bug-Safari/01_Bug_Safari_Slides.md) — come ready to break things.

### Instructor notes
- The on-ramp is the highest-leverage block; protect it. A cohort that's all set up by 9:45 finishes Day 1 strong.
- Keep the OpenClaw ladder visible on a side board all three days.
- Common snag: Docker not needed today — defer all Docker troubleshooting to tomorrow morning to avoid rabbit holes.
