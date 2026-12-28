# Day 1 Instructor Guide — Expose the Gaps, Clear Gate 1 & Govern Hybrid Teams

**Course:** WoW Project Management Flight Simulator (`WOW-FS-101`, `r1.0.0`)  
**Duration:** 09:00–17:00 (~6.5 contact hours + breaks/lunch)  
**Target Room:** 12–24 participants (3–4 tables of 4–6; European MNC teams across China & SEA)  
**Working Language:** English *(inline bilingual CN/EN prompts provided for China site cohorts)*

**Day 1 Outcome / Quality Gate 1:** Every table exposes the fake "all-Green" baseline, clears **Gate 1** inside the `WoW` cockpit (with `unknown`, `unscheduled`, and `inferred` flags handled honestly), authors hardened Work Package Contracts for 3 AI WPO agents, and detects **Agent A's silent stall** + **Agent B's fabricated provenance**.

---

## Run Sheet at a Glance

| Time | Block | Mode | Key Artifact / Gate |
| :--- | :--- | :--- | :--- |
| 09:00–10:15 | **D1-B1** · Mission Briefing & Invented Green Lights | Lecture + live cockpit + T=0 briefing | `Participant_Briefing_Pack.md` |
| 10:15–10:30 | Break | | |
| 10:30–12:15 | **D1-B2** · Initiation & Planning Under Anti-Slop Gates | Team simulation lab | Gate 1 Clearance Log |
| 12:15–13:15 | Lunch | | |
| 13:15–15:15 | **D1-B3** · Hybrid Org, Contracts & Faulty AI WPO Lab (Part 1) | Mini-lecture + investigation lab | Contracts + Incident Log (Agents A & B) |
| 15:15–15:30 | Break | | |
| 15:30–17:00 | **D1-B4** · Quality Gate 1 & Telemetry Diagnostic Debrief | Gate check + facilitated debrief | Projected refusal logs & reasoning-error diagnoses |

---

## D1-B1 · 09:00–10:15 · Mission Briefing & Exposing Invented Green Lights

**Deck:** `slides/01_Flight_Simulator_Overview_Slides.md` (slides 1–10).

1. **Opening Provocation (15 min):**
   - Put the generic 45-second chatbot Risk Log from `Participant_Briefing_Pack.md` §6 on screen.
   - Ask the room: *"Be honest—if I asked ChatGPT or Copilot for a risk log on your project right now, would it look better than this? Then why doesn't this save your November shipment?"*
   - **Anchor thesis:** *In 2027, producing the artifact proves nothing. Discovering the truth, verifying provenance, and governing autonomous agents is the job.*
   - *(China site bilingual cue: 「产出文档已经不是能力证明，发现缺失、验证出处、守住关口才是。」)*

2. **Live `WoW` Cockpit Orientation (20 min):**
   - Project `HELIOS-APAC` Table 0 (demo table). Walk through **three rules** participants will feel all week:
     1. **Executable gates refuse rather than advise** — they name the missing evidence.
     2. **`unknown` is never green** — unrecorded Quality/Plant Readiness cannot inherit a green banner.
     3. **Work Package = Contract** — human or AI agent, same governance model.

3. **Distribute `Participant_Briefing_Pack.md` & `Participant_Workbook.md` (10 min).**
   - Assign tables as independent **APAC Steering Task Forces** for KellerDrive AG (`Project HELIOS-APAC`, as of **April 15, 2027**).
   - **Rule of the room:** Ask the facilitator for stakeholder answers **in character**—if you don't ask the right question, hidden facts stay hidden!

4. **Table First-Pass Audit (30 min):**
   - Tables fill **Workbook Section 1 (T=0 Gap Audit)** and spot the first big contradiction:
     - Executive slide claims **CPI ~1.02 / All Green** vs. SAP ledger (`EV 1,926 / AC 2,180 = CPI 0.88`, `SPI = 0.90`, `EAC = €6.055M` — **already >10% over €5.35M!**).
     - Quality & Plant Readiness are `unknown`, not `green`.
   - *Do NOT give them the WP `2.4` PIPL/DSL answer yet—make them discover it by questioning Elena Novak or Group IT in B2.*

---

## D1-B2 · 10:30–12:15 · Initiation & Planning Under Anti-Slop Gates

**Objective:** Repair the gapped baseline so Gate 1 passes honestly—**zero invented numbers**.

1. **Briefing (10 min):** Introduce the **WBS Code of Account (`1.1`–`4.2`)** as the cross-artifact primary key and explain `provenance: inferred` (dashed network edges) vs. `user` (verified edges), plus `unscheduled` / `indeterminate` nodes.
2. **Team Lab (80 min):** Tables work in `WoW` + Workbook Section 2 to clear four requirements:
   - **Charter:** Define explicit acceptance criteria for `"Pilot complete"` (`PPAP-lite + IEC 62477/SIRIM pre-compliance`), record scope exclusions, and request Sponsor confirmation of **PM spending ceiling** (unlocks SH-01 CFO's **€150k** limit!).
   - **Network & Dependencies:** Inspect the graph. Spot **WP `2.4` (`unscheduled`)** → ask Elena Novak (`SH-06`) / IT (`SH-09`) → uncover **China PIPL/DSL cross-border raw test-log block**! Estimate realistic placeholder duration (45–60 days with local China relay node, marked *assumption pending IT sign-off*). Spot near-critical **WP `3.2` (only 4 days float)**.
   - **Stakeholders:** Complete internal, external, upstream, and downstream coverage—add the **4 missing groups** (Trade Counsel `SH-07`, Meridian Ops `SH-08`, IT/InfoSec `SH-09`, ApexSemi `SH-10`).
   - **Risk Log:** Rewrite the 5 generic AI bullets into **quantified, WBS-linked risks** with **owner, P × I (€k), preventive action + corrective action**, reconciled against the **€380k risk budget**.
3. **Facilitator Patrol Tips (15 min check-in):**
   - Watch for tables **making up a duration for WP `2.4`** without asking Quality/IT—log that as *Anti-Pattern #2 (Fabricated Baseline Assumption)* for the Day 1 debrief!
   - Reward tables that explicitly check the arithmetic sum of WBS budgets (`€5,350k` exact match!) rather than assuming the problem sits in the WBS sum.

---

## D1-B3 · 13:15–15:15 · Hybrid Org, Contracts & Faulty AI WPO Lab (Part 1)

**Source:** `curriculum/Faulty_AI_WPO_Lab_Guide.md`.

1. **Mini-Lecture — Dual-Grade Authority Model (20 min):**
   - Explain why prompts don't govern agents—**contracts and outside-model guards do**.
   - Whiteboard the **绿 / 黄 / 红** reversibility ladder and the two orthogonal grades:
     - **`touch_grade`** (what the agent's assigned skills allow it to read/draft).
     - **`commit_grade`** (what contractual commitments its project role may execute).
     - **`min_reports`** (cadence that turns silence into a detectable breach).
   - *(China/SEA angle: cross-border MNC teams often over-trust global agents with local China/ASEAN supplier commitments—dual-grade limits stop silent legal exposure.)*

2. **Contract-Drafting Sprint (35 min):**
   - In **Workbook Section 3**, tables draft tightened Work Package Contracts for all 3 AI WPOs (`SpecBot-Compliance`, `CostAnalyst-AI`, `ProcurementAgent-APAC`).
   - Challenge: *"If `ProcurementAgent-APAC` sees a late supplier, what is the MAXIMUM Euro amount it may commit without a human signature?"* (Target: €0 irrevocable external spend or strict ≤€25k pre-approved band with Red gate above €150k.)

3. **Faulty AI WPO Investigation — Part 1 (50 min):**
   - Hand out **Incident Packets A & B** from `Faulty_AI_WPO_Lab_Guide.md`:
     - **Agent A (`SpecBot-Compliance`, WP `1.3`):** *Silent Stall* — 16 days silent past `min_reports = 7`, halted on conflicting PDF annex while status stayed "active."
     - **Agent B (`CostAnalyst-AI`, WP `3.1`):** *Fabricated Provenance & Greenwashing* — polished "CPI 1.02 / Green" brief citing a stale Q4 2026 workbook and invented freight numbers.
   - Tables complete **Workbook Section 4 (Incident Investigation Log)**: identify failure class, cite exact evidence, flag impacted WBS codes (`1.3 → 3.2, 4.1`; `3.1 → SteerCo/CFO trust`), and rewrite the contract + verification hook so the failure cannot repeat.

4. **Quick Share-Out (15 min):** One table briefs Agent A; another briefs Agent B; facilitator highlights how **both failures look "calm and professional" on the surface**.

---

## D1-B4 · 15:30–17:00 · Quality Gate 1 & Telemetry Diagnostic Debrief

1. **Table Gate 1 Clearance Submissions (40 min — 10 min/table):**
   - Each table projects its `WoW` Gate 1 state (or completed Workbook summary if running offline).
   - Facilitator acts as **Gatekeeper**—refusing incomplete tables *out loud, naming the exact gap* (never softening with "looks pretty good").
   - Pass criteria for Gate 1:
     - Charter end-event criteria + exclusions + CFO €150k ceiling recorded.
     - WP `2.4` gap surfaced (PIPL/DSL cross-border constraint noted as assumption pending IT sign-off).
     - `unknown`-never-green respected on Quality & Plant Readiness.
     - Risk log linked to WBS codes with preventive/corrective pairs & €380k budget tie-out.
     - Agent A & B root causes identified with hardened contract clauses.

2. **Telemetry Diagnostic Debrief (40 min):**
   - Project gate-refusal counts across tables (or board tally).
   - Teach the **Day 1 Reasoning Errors** observed in the room—quoting exact phrases from tables without shaming (*"Look how quickly three tables wrote '20 days' for WP 2.4 just to make the Gantt look clean—that is how real projects fail!"*).
   - Preview Day 2: *"Tomorrow morning, April 15 moves forward. Suzhou calls, Penang pushes back, and Agent C decides to save the project on its own."*

3. **Close & Homework (10 min):** Each participant writes **1 rule** they will check on their *own* active project tonight (e.g., *"Which 'Green' line in my last SteerCo deck is actually `unknown`?"*).

