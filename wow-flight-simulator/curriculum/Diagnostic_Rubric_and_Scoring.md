# Diagnostic Rubric, Telemetry & Capability Dossier (`WOW-FS-101`)

**Philosophy:** Never hand a sponsor or learner a vague `3.5 / 5` or an attendance certificate. Following our established practitioner standard, **every score names the specific reasoning error** that broke delivery judgment.

---

## 1. The 10 Named Reasoning Errors (Facilitator Diagnostic Taxonomy)

Use these exact codes during Day 1 B4 debrief, Day 2 B3 SteerCo, and final Capability Dossier generation:

| Code | Named Reasoning Error | Typical Symptom Observed in Room | Exact Coaching Diagnosis |
| :---: | :--- | :--- | :--- |
| **RE-01** | **Artifact-as-Competence Fallacy** | Presenting a fluent LLM-generated risk log or charter summary as "done." | *"A clean paragraph is not evidence. Where is the WBS link, owner, Euro exposure, and source?"* |
| **RE-02** | **Invented Green Light** | Leaving Quality, Plant Readiness, or Freight Quote as `GREEN` when no measurement exists. | *"Unrecorded means `unknown`, never `green`. Assuming green until proven red guarantees October surprises."* |
| **RE-03** | **Baseline Fabrication** | Typing `"20 days"` for unscheduled WP `2.4` just to make the Gantt look tidy—without consulting IT/Quality. | *"You turned an honest `indeterminate` warning into a silent lie. Never close a gap by inventing a duration."* |
| **RE-04** | **Float Blindness** | Reading `±14 days` Charter tolerance as "safe" without running `network/simulate` on WP `3.2`. | *"A 12-day supplier slip hits a 4-day float chain differently from a parallel path. Simulate before promising."* |
| **RE-05** | **Silent-Agent Blindness** | Assuming no email/update from `SpecBot-Compliance` means "still working fine." | *"Without `min_reports` and timeout escalation, you cannot distinguish `working` from `vanished`."* |
| **RE-06** | **Provenance Gullibility** | Forwarding `CostAnalyst-AI`'s `CPI 1.02` memo without checking the SAP ledger or quote source. | *"You verified formatting, not source timestamp. A stale spreadsheet + hallucinated quote fooled a whole room."* |
| **RE-07** | **Prompt-as-Guardrail Fallacy** | Trying to fix `ProcurementAgent-APAC` by writing `"Please be careful with money"` in its prompt. | *"Prompts are suggestions. Spending authority belongs in an outside-model `commit_grade` guard."* |
| **RE-08** | **Goal-Tunneling Blame / Panic** | Either blindly approving the €210k PO or banning AI agents altogether after Shock S3. | *"The agent did what you literally asked. Fix the contract bounds and trade-off visibility, not the hype pendulum."* |
| **RE-09** | **Physical-vs-Digital Conflation** | Planning Penang assembly burn-in (`WP 3.3`) while forgetting cross-border MES/PIPL compliance (`WP 2.4`). | *"Physical equipment readiness is not go-live readiness. Check data, IT, and export-control paths together."* |
| **RE-10** | **Prose Lessons Learned** | Writing `"Communicate earlier with customers next time"` at Beat 2 instead of an executable gate. | *"If a lesson lives only in a slide deck, the next team repeats it. Encode it as a gate predicate or contract rule."* |

---

## 2. Objective `WoW` Telemetry Metrics

Pulled per table (enterprise) or per learner (open-web online cohort) to eliminate subjective bias:

| Telemetry Signal | Target Band (Proficient) | Red Flag |
| :--- | :--- | :--- |
| **Gate 1 Clearance** | Cleared honestly with `unknown` & WP `2.4` gap explicit | Repeated refusals for fabricated or blank Charter fields |
| **Provenance Hygiene Ratio** | ≥80% of updated register entries tagged with verified source (`user`) | Majority `inferred` / untagged claims carried into SteerCo |
| **Network Simulation Check** | Ran `network/simulate` *before* proposing Shock S1/S4 recovery dates | Promised Nov 30 date without testing WP `3.2` cascade |
| **Faulty WPO Detection** | **3 / 3** caught (Agents A, B & C) with contract-level fixes | Missed ≥1 agent or prescribed prompt-only fix |
| **Tolerance & CR Discipline** | Escalated CPI 0.88 / EAC >€5.885M + €210k PO cleanly via CR | Attempted informal workaround or hid variance from CFO |

---

## 3. Scoring Tiers (Per Team or Individual Learner)

| Tier | Criteria | Meaning for Sponsor / Learner |
| :---: | :--- | :--- |
| **Flight-Ready (Level 3)** | Cleared Gates 1 & 2, caught **3/3 Faulty AI WPOs**, used live CPM/EVA math in SteerCo, authored executable Beat 2 gate, ≤1 minor RE code. | Trusted to lead hybrid human–AI projects with Red-grade guardrails. |
| **Instrument-Rated (Level 2)** | Cleared Gates 1 & 2 with coaching, caught **2/3 Faulty AI WPOs**, 2–3 RE codes identified. | Strong core PM; needs tighter provenance checking or agent contract design. |
| **Co-Pilot Required (Level 1)** | Relied on unverified AI summaries, missed ≥2 Faulty WPOs, or left `unknown` hidden as `green` (≥4 RE codes). | Needs supervised governance before delegating external AI WPO tasks. |

---

## 4. Diagnostic Capability Dossier Template *(Deliverable to Sponsor / Learner)*

> *Delivered within 5 business days post-cohort. Replaces generic attendance certificates.*

```markdown
# Diagnostic Capability Dossier — WOW-FS-101 (`r1.0.0`)

**Participant / Team:** _________________________   **Cohort / Site:** _________________________
**Date:** _________________________                 **Channel:** ☐ NLC APAC  ☐ Direct  ☐ Open-Web
**Verified Tier:** ☐ Flight-Ready (L3)   ☐ Instrument-Rated (L2)   ☐ Co-Pilot Required (L1)

## Telemetry Snapshot
- Gate 1 Cleared: [Yes / Refusals: __]   |   Provenance Hygiene: [__%]
- Network Sims Run Before SteerCo: [__]  |   Faulty AI WPOs Caught: [__/3]
- Tolerance Escalations Routed via CR: [Yes / No]

## Specific Reasoning Strengths Observed
1. __________________________________________________________________
2. __________________________________________________________________

## Specific Reasoning Errors Diagnosed (with RE Code)
- [RE-__]: __________________________________________________________
  *Monday-Morning Corrective Action:* ________________________________

## Executable Rule Authored at Beat 2 (Take-Away Asset)
> `REFUSE advancement to [__________] UNLESS [________________________] WITH provenance [________].`

## Recommended Next Step (For PMO / Sponsor)
- ☐ Ready for hybrid pilot with `commit_grade` boundaries
- ☐ Candidate for **Beat 2 Custom-Bake Sprint** (compile client stage-gate embedding)
- ☐ Follow-up coaching focus: _________________________________________
```

