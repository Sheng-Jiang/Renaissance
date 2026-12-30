# WoW Project Management Flight Simulator (`r1.0.0`)

**Governed AI Project Management — Learned Under Fire, Not on Slides.**

A 2-day enterprise simulation workshop (and modular 4 × 3h global online cohort) built on the **WoW declarative method compiler and AI-PM cockpit**. Instead of producing throwaway LLM drafts, participants run a cross-border European–APAC industrial project inside an executable governance cockpit where **stage gates refuse rather than advise**, **`unknown` is never rendered green**, and **human specialists work alongside AI Work Package Owner (WPO) agents under one authority model**.

> **Tagline:** *Because it is baked, it can be custom-baked.*

---

## Why This Course Exists

1. **Artifact production is dead as proof of competence.** Any LLM drafts a plausible WBS, risk log, or status deck in 60 seconds. The scarce human skill in 2027 is **discovery, interrogation, contract design, verification, and executive defense**.
2. **Every other workshop teaches "AI as helper."** This workshop puts **three imperfect AI WPO agents** inside the project—a silent staller, a confident greenwasher, and an overreaching spender—so PMs practice catching real agent failure modes before they hit the Sponsor.
3. **Methodology is swappable.** The core simulation spine is method-neutral (Stage-Gate + Hybrid Governance). When delivered to **next level consulting (nlc)** clients in China and Southeast Asia, a thin overlay binds it to NLC's project management method (the compiled `methods/nlc` pack); when sold directly or on the open internet, it runs completely free of NLC IP.

---

## Target Audience

- **Primary Enterprise Channel (NLC APAC Revenue-Share):** European (DACH / EU) industrial, manufacturing, chemical, energy, and medtech MNC subsidiaries operating across **China** (Shanghai, Suzhou, Tianjin, Shenzhen) and **Southeast Asia** (Singapore, Penang, Thailand, Vietnam).
- **Direct & Open-Internet Cohorts:** Practicing PMs, R&D / industrialization leads, PMO directors, tech leads transitioning to hybrid human–AI delivery, and global teams joining timezone-bridged (`15:00–18:00 SGT/CST = 08:00–11:00 CET`) live online cohorts.
- **Working Language:** English-first (with bilingual EN/ZH facilitation hooks noted in instructor guides for China site deliveries).

---

## IP Ownership Summary

| Layer | Owner | Commercial Rule |
| :--- | :--- | :--- |
| **`WoW` Platform** (`wowc`, `wow-server`, `wow-app`, simulator engine) | **Proprietary (Ours — 100%)** | Never assigned; licensed per cohort / seat / ARR. |
| **Course Design** (pedagogy, `Project HELIOS-APAC` world pack, shock scripts, Faulty AI WPO labs, diagnostic rubrics, workbook, slides, open-web funnel) | **Proprietary (Ours — 100%)** | Revenue-shared when delivered to NLC clients; 100% ours on direct & open-internet channels. |
| **NLC Project Management Method** (the compiled `methods/nlc` pack, `overlays/nlc-apac/`, MIST/PCP terminology & NLC's existing client base) | **NLC (Method & Existing Clients)** | Used strictly inside authorized NLC engagements. |
| **Client Context** (`embeddings/<client>.yaml`, live project data) | **End Client** | Zero cross-client reuse or leakage. |

See [design/IP_and_Commercial_Model.md](design/IP_and_Commercial_Model.md) for the full revenue-share and channel-conflict framework.

---

## Repository Map

```text
wow-flight-simulator/
├── README.md                                  # This overview & quick-start guide
├── course.yaml                                # Single-source course manifest (r1.0.0)
├── design/
│   ├── IP_and_Commercial_Model.md             # IP boundaries, NLC rev-share modes & conflict rules
│   └── WoW_Simulator_Runtime_Spec.md          # Mapping to real WoW APIs + minimal Simulator delta
├── world-pack/                                # 100% original non-confidential flagship world
│   ├── world.yaml                             # Machine-parseable schema (Project HELIOS-APAC)
│   ├── Participant_Briefing_Pack.md           # T=0 gapped dossier handed to participants
│   └── Hidden_Ground_Truth_and_Shocks.md      # Facilitator-only truth, personas & Shocks S1–S4
├── curriculum/
│   ├── Day-1-Instructor-Guide.md              # Minute-by-minute Day 1 run sheet (6.5h)
│   ├── Day-2-Instructor-Guide.md              # Minute-by-minute Day 2 run sheet (6.5h)
│   ├── Participant_Workbook.md                # Structured decision-capture workbook
│   ├── Faulty_AI_WPO_Lab_Guide.md             # Signature lab: 3 seeded AI agent failure modes
│   └── Diagnostic_Rubric_and_Scoring.md       # 10 reasoning-error diagnoses + Capability Dossier
├── overlays/
│   ├── nlc-apac/
│   │   ├── overlay.yaml                                  # Thin NLC MIST/PCP binding for China & SEA clients
│   │   ├── Outline-WoW-PM-Flight-Simulator-2-Day.pdf     # Walter-ready 1-page A4 client outline
│   │   ├── Outline-WoW-PM-Flight-Simulator-2-Day.html    # Print-CSS source (with assets/*.png)
│   │   └── Outline-WoW-PM-Flight-Simulator-2-Day.md      # Markdown mirror
│   └── open-web/
│       └── Open_Internet_Course_Blueprint.md  # 4-tier open-internet product ladder & GTM plan
└── slides/
    ├── 01_Flight_Simulator_Overview_Slides.md # Marp deck: Day 1 kickoff & mission briefing
    └── 02_Beat2_Custom_Bake_Slides.md         # Marp deck: Day 2 Beat 2 live custom-bake
```

---

## Quick Start for Facilitators

1. **Read the runtime contract:** Confirm whether you are running in *Runnable Today* mode or with the Simulator Mode endpoints per [design/WoW_Simulator_Runtime_Spec.md](design/WoW_Simulator_Runtime_Spec.md).
2. **Load the flagship world:** Verify `world-pack/world.yaml` (`Project HELIOS-APAC` — KellerDrive AG SiC inverter industrialization across Munich, Suzhou, Penang, and Singapore). Never expose `world-pack/Hidden_Ground_Truth_and_Shocks.md` to participants before debrief.
3. **Select your channel overlay:**
   - Delivering to an NLC client in China or SEA → apply [overlays/nlc-apac/overlay.yaml](overlays/nlc-apac/overlay.yaml).
   - Delivering direct or online → use the method-neutral Stage-Gate / Hybrid spine and [overlays/open-web/Open_Internet_Course_Blueprint.md](overlays/open-web/Open_Internet_Course_Blueprint.md).
4. **Print / distribute participant artifacts only:** [world-pack/Participant_Briefing_Pack.md](world-pack/Participant_Briefing_Pack.md) and [curriculum/Participant_Workbook.md](curriculum/Participant_Workbook.md).
5. **Run the debrief with telemetry:** Score tables and individuals using [curriculum/Diagnostic_Rubric_and_Scoring.md](curriculum/Diagnostic_Rubric_and_Scoring.md)—diagnose the specific reasoning error, never a vague rubric score.

---

## Relationship to Other Folders in This Repo

- `module-1/` through `module-8/` and `agent-development-workshop/v1/` are **legacy quarry material** preserved untouched; [`agent-development-workshop/v2/`](../agent-development-workshop/v2/README.md) is the 3-day technical sister track.
- `courseware-kit-schema-v0.2.md` informed this kit's semantic versioning (`r1.0.0`), independent runtime compatibility pinning, single-source manifest (`course.yaml`), and diagnostic grading tradition—without imposing legacy China Mobile Class B forms.

