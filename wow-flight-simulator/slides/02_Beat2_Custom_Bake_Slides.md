---
marp: true
theme: default
paginate: true
header: "Beat 2 · Custom-Bake Your Method · WOW-FS-101 (r1.0.0)"
footer: "Because it is baked, it can be custom-baked."
---

# Beat 2: Custom-Bake Your Method
## Turning Lessons Learned into Executable Governance

*Day 2 · 15:15–16:15*

---

## The Problem With "Lessons Learned" PDFs

Every project closes with sentences like:
- *"Engage regulatory & customs earlier next time."*
- *"Verify single-source supplier capacity earlier."*
- *"Review AI-generated budgets carefully."*

**Six months later, the next team makes the exact same mistake.**  
Prose does not execute. Slides do not refuse.

---

## One Engine, Many Methods

```text
  Method Pack (Slow-Changing Spine)        Client Embedding (Your Rules)
  ┌───────────────────────────────┐        ┌──────────────────────────────┐
  │ Alphas · Roles · Activities   │   +    │ Your Stage-Gates & SOPs      │
  │ RACI · Generic Gates          │        │ Your Spending Ceilings       │
  └───────────────────────────────┘        │ Your Export / Reg Predicates │
                   │                       └──────────────────────────────┘
                   └──────────► wowc compile ◄──────────┘
                                     │
                     Executable Gates · Cockpit · Agent Bounds
```

**Change the YAML → recompile → the cockpit and agent limits change live.**

---

## Live Demo: Two Edits, Zero Code Rewrite

Watch what happens when we edit the client embedding YAML right now:

1. **New Gate Predicate on `WP 3.2`:**  
   `REFUSE Pilot Shipment UNLESS hs_8504_40_preclearance == verified WITH provenance user.`
2. **Tightened APAC AI Authority Limit:**  
   Lower `ProcurementAgent-APAC` `commit_grade` ceiling from **€25,000 → €15,000**.

**Observe the diff:** New gate enforces immediately; core PM skills stay **byte-identical**.

---

## Your Turn (30 Min · Workbook Section 7)

Pick **one real bottleneck or failure** from your company in China or SEA and encode it:

1. **Executable Gate Predicate**  
   `REFUSE advancement to [____] UNLESS [________] WITH provenance [____].`
2. **Dual-Grade Agent Rule (`绿 / 黄 / 红`)**  
   `touch_grade = ____` · `commit_grade = ____` · `Hard limit = €____`
3. **One Lesson Learned → One Rule**  
   No slogans. Ask: *"Could a confident AI agent bluff past my wording?"*

---

## From Workshop → Monday Morning

1. **Tomorrow:** Spot **one `unknown`** hiding behind a `GREEN` line in your live SteerCo deck.
2. **This Month:** Put **`min_reports` + `commit_grade` limits** on every AI workflow touching external spend or compliance.
3. **Optional Next Step — Custom-Bake Sprint:** Compile **your organization's actual stage-gate embedding** + 3–4 governed `SKILL.md` packs usable on Monday morning.

