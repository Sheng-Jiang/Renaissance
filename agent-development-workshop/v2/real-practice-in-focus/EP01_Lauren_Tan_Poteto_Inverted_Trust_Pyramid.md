# EP01 · Lauren Tan (`@poteto` / 土豆姐): The Inverted Trust Pyramid & Prose Diet

**Component:** Real Practice in Focus · **Duration:** 15 minutes (4 drop-in slides below)  
**Primary Placement:** Stage 2 [`WOW-AA-301`](../architect/README.md) — `D1-B4` Harness Engineering (immediately before `LAB-2`)  
**Cross-Links:** Stage 1 [`WOW-AF-201`](../foundation/README.md) `M03` (`Antigravity` teaser) · Layer 3 [`WOW-FS-101`](../../../wow-flight-simulator/README.md) (delegation autonomy)  
**Source Signal:** Lauren Tan (*AI Engineer CODE*, Nov 2026), *"All Code Is Slop (Except Mine)"*; open-source tooling `pstack` (Cursor/Claude Code skills) and `noodle` (orchestration).

---

## Instructor Briefing (5-Part Run Sheet)

1. **The Signal (2 min):** Former Meta React Compiler core engineer (now engineering lead on xAI / SpaceXSI's **Grok Bot**). Reportedly shipping **~11,000 PRs/month** (~3,000 landed by her personally, many auto-merged overnight) with a **~0.5% revert rate**.
2. **The Core Mechanism (4 min):**
   - **Inverted Trust Pyramid ("Poteto Pyramid"):** Put maximum investment at the bottom and minimum at the top:
     - **Base (Hardest):** Architecture & API boundaries that make bad code physically hard to write (e.g., banning error-prone APIs like `useEffect` in product code, enforcing import-graph boundaries).
     - **Middle:** Strict types, custom lint rules, runtime verification (Playwright / Chrome DevTools Protocol), and **formal verification** (`TLA+` model checking for concurrency/state machines via `pstack` meta-skills like `/create-formal-verification-skill` and `/statechart`).
     - **Tip (Thinnest):** Natural-language prose (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`, system prompts).
   - **Prose Diet (`/no-prose`):** Long rule-file "小作文" and excuse comments are **negative assets**—burning ~40% of context tokens, ignored once momentum kicks in, and seeding viral bad workarounds (`setTimeout` hacks copied by future agents).
   - **Compile Every Correction Into a Permanent Sensor:** Never fix a recurring agent mistake with a one-off chat message—turn it into a compiler error, custom lint rule, hook, or failing test.
   - **"If You Want to Go Fast, Go Deep First":** Never spin up parallel agent swarms until one agent's inner loop (*understand → edit → self-verify*) is deterministic and trustworthy.
3. **Spine Connection (3 min):**
   - **`WOW-AF-201` (Foundation):** Direct echo of our three mantras—**给模型配一个裁判** (`verify_poem_rhythm`), **边界在代码里，不在提示词里**, and `Bid2` Case B (**"安全不是写在文档里，是有一条会变红的测试"**). Explains *why* Stage 1 precedes Stage 2.
   - **`WOW-AA-301` (Architect):** Directly cures `AA-RE-01` (*Prompt-as-Guardrail*) and `AA-RE-02` (*Monolithic Context Dump*) before learners build `LAB-2` (`SKILL.md` + deterministic `before_tool` hook + subagent). Broadens `D3-B1` evaluation sensors beyond LLM-as-judge (`ADK evalset`) to runtime UI & lightweight formal state checks.
   - **`WOW-FS-101` (PM / Governance):** Grant high agent autonomy / auto-merge *only after* verification sensors exist—never by wishful thinking.
4. **Enterprise Reality Check — 3 Places Where Blind Copying Breaks (4 min):**
   - **Brownfield Legacy vs. Owned Stack:** Enterprises running 15-year ERP/SAP/microservices cannot ban legacy APIs repo-wide overnight. Place deterministic fences at the **boundary** (`Agent Gateway`, `Principal Access Boundary`, contract tests, typed wrappers).
   - **Excuse Comments vs. Regulatory Provenance:** Delete *"// hack: wait 500ms"* comments aggressively. Do **not** delete *"// Per 2026 tax circular §4.2, round pre-aggregation"* audit provenance—keep regulatory *why* (or encode it as named domain tests).
   - **Reversible Web PRs vs. Irreversible Side Effects:** Overnight auto-merge is sane when a 0.5% revert rate just rolls back code. It is unacceptable for financial payouts, legal bid submissions (`Bid2` redline), or destructive production writes—those require deterministic `HITL` gates.
5. **Monday-Morning Action (2 min):** Open your repo's `AGENTS.md` / `SKILL.md` / `.cursorrules`. Pick **3 rules written in prose** and convert them into a **linter rule, `before_tool` hook, or failing CI test**—then delete the prose lines.

---

## Drop-In Marp Slides (4 Slides)

````markdown
---
marp: true
theme: default
paginate: true
header: "Real Practice in Focus · EP01 · Lauren Tan (@poteto)"
footer: "WOW-AA-301 D1-B4 (primary) · WOW-AF-201 M03 (teaser)"
---

# Real Practice in Focus · EP01
## Lauren Tan (`@poteto` / 土豆姐): The Inverted Trust Pyramid

- **Who:** Engineering Lead, Grok Bot (SpaceXSI / xAI); React Compiler core alumni
- **Talk:** *All Code Is Slop (Except Mine)* · *AI Engineer CODE* (Nov 2026)
- **Tools:** `pstack` (verification skills, `TLA+` meta-skills) & `noodle`
- **Signal:** **~11,000 PRs/mo** (~3,000 personal) · **~0.5% revert rate**

> *Throughput doesn't come from spinning up 20 agents. It comes from trusting one.*

---

## The Inverted Trust Pyramid ("Poteto Pyramid")

```text
          [ Tip — THINNEST ]
        Prose: AGENTS.md / prompts        ◄── Delete bloat ("/no-prose", ~40% tokens saved)
     ─────────────────────────────
     Types · Lint · Runtime (CDP/UI)      ◄── Compile every review fix into a sensor
       & Formal Checks (TLA+ / TLC)
   ─────────────────────────────────
    [ Base — HARDEST INVESTMENT ]
   Architecture & API Boundaries          ◄── Make bad code physically hard to write
```

- **Go deep before going parallel:** Earn trust in one deterministic inner loop before scaling swarms
- **No excuse comments:** Excuses hide ugly hacks that future agents copy virally

---

## How It Maps to Our Course Spine

| Our Track | Connection |
| :--- | :--- |
| **`WOW-AF-201` (Foundation)** | **给模型配一个裁判** (`verify_poem_rhythm`) · `Bid2` Case B (*"security is a test that turns red"*) |
| **`WOW-AA-301` (Architect)** | Cures `AA-RE-01` (*Prompt-as-Guardrail*) & `AA-RE-02` (*Monolithic Context Dump*) in `LAB-2` |
| **`WOW-FS-101` (Governance)** | Grant delegation autonomy *only after* deterministic sensors exist |

> *Bonus for `D3-B1`:* Pair `ADK evalset` (LLM-as-judge) with runtime & formal state checks.

---

## Enterprise Reality Check & Monday-Morning Move

**Where blind copy-paste breaks in enterprise IT:**
1. **Brownfield Legacy:** Can't ban ERP APIs overnight → fence at **`Agent Gateway` / `PAB`** boundary
2. **Audit Provenance:** Kill *excuse* comments; keep *regulatory "why"* (or named domain tests)
3. **Irreversible Side Effects:** 0.5% PR revert ≠ bank payout or legal bid → keep **`HITL`** gates

**Monday-Morning Move:**
Pick **3 prose rules** in your `AGENTS.md` / `SKILL.md` this week → convert each to a **linter, hook, or CI test** → delete the prose.
````

