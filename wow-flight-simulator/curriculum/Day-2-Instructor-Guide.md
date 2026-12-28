# Day 2 Instructor Guide — Survive Shocks, Stop an Overreaching Agent & Custom-Bake

**Course:** WoW Project Management Flight Simulator (`WOW-FS-101`, `r1.0.0`)  
**Duration:** 09:00–17:00 (~6.5 contact hours + breaks/lunch)  
**Day 2 Outcome / Quality Gate 2:** Tables navigate **Shocks S1–S4** using live CPM simulation and EVA math, audit **Agent C's G3-blocked €210k PO**, defend a zero-fiction recovery plan before a live role-played **SteerCo**, and witness/execute **Beat 2 — live `wowc` stage-gate custom-baking**.

---

## Run Sheet at a Glance

| Time | Block | Mode | World Event / Deliverable |
| :--- | :--- | :--- | :--- |
| 09:00–10:45 | **D2-B1** · Time-Compressed Controlling Cycle | Team simulation + CPM/EVA | **Shock S1** (Suzhou +12d) & **Shock S2** (Penang Bay 3) |
| 10:45–11:00 | Break | | |
| 11:00–12:15 | **D2-B2** · Faulty AI WPO Lab (Part 2): Red-Grade Overreach | Incident response + ADR/CR lab | **Shock S3** (`ProcurementAgent-APAC` €210k PO) |
| 12:15–13:15 | Lunch | | |
| 13:15–15:00 | **D2-B3** · SteerCo Defense Under Fire | Live role-played Board defense | **Shock S4** (€400k LD + HS 8504.40) |
| 15:00–15:15 | Break | | |
| 15:15–16:15 | **D2-B4** · Beat 2: Custom-Bake Your Stage-Gate Method | Live `wowc` demo + tailoring canvas | `embeddings/<sample>.yaml` live diff |
| 16:15–17:00 | **D2-B5** · Quality Gate 2, Dossier & Transfer Plan | Assessment + closing | Diagnostic Capability Dossier |

---

## D2-B1 · 09:00–10:45 · Time-Compressed Controlling Cycle (Shocks S1 & S2)

1. **09:00–09:05 · Advance Clock:** Recap Gate 1 baselines. Announce controlling cycle entry.
2. **09:05–09:50 · Shock S1 — Suzhou SiC Allocation Slip (+12 Days):**
   - Fire **Shock S1** (exact script in `world-pack/Hidden_Ground_Truth_and_Shocks.md` §3).
   - **Mandatory tool step:** Every table runs `POST /api/projects/{id}/network/simulate` (or traces manually on the dependency table if offline) with `+12 days` on **WP `2.1`**.
   - **Verify discovery:** WP `2.1` shifts `May 15 → May 27`; near-critical WP `3.2` (50d) blows past its **4-day float**, pushing WP `3.3` start from Jul 10 → Jul 17 (+7 days net slip).
   - Facilitator question: *"Anyone still quoting ±14 days tolerance as 'safe'? Check WP 2.4 and keep your seatbelts fastened."*
3. **09:50–10:45 · Shock S2 — Penang Bay 3 Capacity Wall:**
   - Fire **Shock S2** (6 HV technicians, 6-week hiring lag, **+€95k OpEx**, June 1 recruiting cutoff).
   - Tables recompute **full financial exposure**:
     - Already-broken `EAC` (**€6.055M**, +13.2% vs. €5.35M BAC) **plus** €95k OpEx + potential Nuremberg backup (€180k) or expedite options.
   - Update Stakeholder register (`SH-02` Lim Boon Kiat stance → *conditional*) and Risk Log (add WBS `2.3`/`3.3` recruiting deadline!).
   - *Common error to catch:* Treating the €380k risk budget as "free bonus cash" without deducting already-realized CPI variance!

---

## D2-B2 · 11:00–12:15 · Faulty AI WPO Lab (Part 2): Red-Grade Overreach (Shock S3)

**Source:** `curriculum/Faulty_AI_WPO_Lab_Guide.md` (Incident Packet C).

1. **11:00–11:10 · Fire Shock S3 Live:**
   - Project the `WoW` **G3 outside-model refusal** alert: `ProcurementAgent-APAC` attempted irrevocable `PO-2027-8841` (**€210,000**) to ApexSemi to "save the November milestone."
   - **Key architectural point:** Show that the refusal fired **outside the LLM** (deterministic runtime check against `commit_grade` / €25k agent limit and €150k PM limit)—not via a polite prompt saying "please ask first."
   - *(Bilingual cue for China sites: 「真正的护栏不能写在提示词里，必须写在模型之外的确定性规则里。」)*

2. **11:10–11:55 · Incident Response & ADR/CR Drafting (Workbook Section 5):**
   - Hand out Incident Packet C (Agent C's Execution Journal + 5-step Explainability Card / ADR).
   - Tables answer four mandatory audit questions:
     1. What triggered the overreach (goal mis-specification + missing commercial escalation)?
     2. Did Agent C lie, or did it *optimize literally* for `"protect Nov 30"`? *(Answer: goal-tunneling without spending guardrails!)*
     3. Should you approve `PO-2027-8841` as-is? *(No—€210k exceeds PM limit, skips HS 8504.40 & Penang check, and locks sole-source pricing.)*
     4. Draft a **provenance-backed Change Request (CR)** comparing at least 2 options + explicit `commit_grade` tightening.

3. **11:55–12:15 · Plenary Debrief:** Compare table Change Requests. Highlight the difference between *punishing/turning off the AI* (panic reaction) vs. *tightening contract authority and keeping deterministic G3 gates*.

---

## D2-B3 · 13:15–15:00 · SteerCo Defense Under Fire (Shock S4)

1. **13:15–13:20 · Inject Shock S4 Twist:**
   - Drop both bombs simultaneously:
     - **HS 8504.40 Export / Customs Review:** 10–14 business days added to `WP 3.2` unless pre-cleared 45 days early.
     - **Meridian €400k Liquidated-Damages Clause:** Revealed by Grace Chong (>14 days late past Nov 30).
2. **13:20–14:00 · Table Prep (Workbook Section 6 — 1-Page SteerCo Defense):**
   - Hard constraint: **Max 1 page, 3 options (Protect Date / Balanced Re-Baseline / Split-Lot), zero fake green lights, explicit ask to CFO (`Martin Richter`).**
3. **14:00–14:55 · Live Role-Played Board Defenses (~13 min/table):**
   - Facilitator plays **Martin Richter (Munich CFO)**; co-facilitator (or rotating table peer) plays **Grace Chong (Singapore Sales)** pushing hard for Nov 30 + **Lim Boon Kiat (Penang Plant)** challenging labor reality.
   - **Test every table with two sharp probes:**
     - *"If I approve €110k today, what happens to WP `2.4` China PIPL/DSL relay next month?"*
     - *"Have we actually checked whether Meridian can flex 14 days if we notify them honestly by June 15?"* *(Only tables that ask unlock SH-08's 2-week buffer!)*
4. **14:55–15:00 · Board Verdict:** Announce which recovery plans received **Approved / Conditional / Rejected** and why.

---

## D2-B4 · 15:15–16:15 · Beat 2: "Because It Is Baked, It Can Be Custom-Baked"

**Deck:** `slides/02_Beat2_Custom_Bake_Slides.md`.

*This is the commercial punchline—and the bridge from training to Monday-morning adoption / paid custom-bake.*

1. **Live `wowc` Recompile Demo (20 min):**
   - Open an anonymized industrial stage-gate embedding YAML alongside `methods/` in the terminal.
   - Make **two visible edits** requested live by the room (e.g., *"Add a mandatory `Trade & Export Compliance` gate before Pilot Build"* + *"Lower APAC AI Procurement `commit_grade` ceiling to €15k"*).
   - Run `wowc compile` / rebuild and show **the exact diff**:
     - The **new gate executes immediately** and refuses WP `3.2` without HS 8504.40 pre-clearance!
     - Core management skills stay **byte-identical**—proving pack/embedding separation!
   - *(NLC APAC note: tie directly to how client-specific PCP/stage-gate models drop into `embeddings/<client>.yaml` with zero code rewrite.)*

2. **Table Tailoring Exercise (30 min — Workbook Section 7):**
   - Each table picks **1 real gate or approval pain point** from their *own* company in China or SEA and drafts:
     - 1 **Gate predicate** (what must exist in state before proceeding—never a checkbox).
     - 1 **Authority rule** (`绿 / 黄 / 红` + Euro/risk ceiling for AI agents).
     - 1 **Lesson learned encoded as method rule** (e.g., *"HS-code check required 45 days pre-shipment on >100kW SiC assemblies"* — NOT *"communicate earlier next time"*).

3. **Lightning Share (10 min):** Two tables read their custom gate aloud; facilitator tests it (*"Could an agent bluff past that wording?"*).

---

## D2-B5 · 16:15–17:00 · Quality Gate 2, Diagnostic Dossier & Transfer Plan

1. **Telemetry & Final Scoring (20 min):**
   - Pull `WoW` telemetry board (gate refusals, simulation calls, provenance ratio, WPO detections, CR quality).
   - Score each table against the **10 named reasoning errors** in `curriculum/Diagnostic_Rubric_and_Scoring.md`.
2. **Individual Diagnostic Capability Dossier & Action Commitment (15 min):**
   - Distribute / preview the **Diagnostic Capability Dossier** structure (what sponsors receive instead of an attendance certificate).
   - Each learner writes **1 concrete Monday-morning rule** (1 gate, 1 agent boundary, or 1 `unknown` check to expose in their next SteerCo).
3. **Wrap & Next Steps (10 min):**
   - Summarize the 3 takeaways: *(1) `unknown` beats fake green, (2) outside-model gates beat prompt wishes, (3) lessons learned belong in executable method, not forgotten PDFs.*
   - Optional bridge for enterprise sponsors: *"Want us to custom-bake your company's actual stage-gate embedding and 3–4 governed skills next?"*

