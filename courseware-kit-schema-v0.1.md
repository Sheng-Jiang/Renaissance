# Courseware Kit Schema v0.1

*A target specification for AI-course production, derived from the structural conventions of accredited courseware.*

**Provenance.** This schema was reverse-engineered from the *anatomy* of legacy accredited kits — filenames, artifact roles, versioning, unit skeletons, production specs. No content, wording, exercises, diagrams or instructional material from those kits is reproduced, adapted or referenced here. Those kits are third-party licensed IP and are treated as read-only history. What is portable is the manufacturing pattern, which is not anyone's IP.

**Purpose.** To define what "a finished course" means, so that (a) a kit can be judged complete or incomplete objectively, and (b) an agent harness has a build target rather than a vague instruction to "make courseware."

---

## 1. The kit is the unit of sale

Not the deck. Not the repo. The **kit** — a versioned bundle of artifacts sufficient for someone who is not the author to deliver the course.

Two properties follow:

- **Stable SKU.** Each course gets a short immutable course code, assigned once and never reused. Everything in the kit carries it. The code is how the course is referred to in contracts, invoices, catalogues and the file system. Human-readable titles change; the code does not.
- **Kit-level semantic version.** `r<major>.<minor>.<patch>` applies to the whole kit, not to individual files. Every file in a kit carries the same version string. A course is never partly at one version and partly at another.

The completeness test: *could a competent instructor who has never met the author deliver this course from the kit alone?* If not, it isn't a kit, it's material.

---

## 2. Artifact set

| Artifact | Code | Audience | Role | Required |
|---|---|---|---|---|
| Instructor Guide | `IG` | Instructor | The book, with delivery notes, timings, facilitation cues, exercise answers, and Gate rubrics | **Yes** |
| Student Handbook | `SH` | Learner | The same book, learner rendering — notes and answers stripped, note space added | **Yes** |
| Slides | `PPT` | Projected | One file **per module**, never one monolith; plus a parallel distribution export | **Yes** |
| Roadmap | `RM` | Instructor | Per-unit navigation: how each unit maps to objectives, assessment, and prerequisite units | Recommended |
| Lab / Exercise pack | `LAB` | Learner | Runnable material — repos, datasets, environment spec, starter state, reset procedure | **Yes** for technical courses |
| Cover / binding assets | `CVR`, `TAB` | Production | Front matter and tab dividers | Only if printed |
| Production spec | — | Printer / ops | Bill of materials: what gets made, in what format, to what spec | Only if printed |

**The IG/SH rule is the load-bearing one.** Two audience renderings, one source. If IG and SH are maintained as separate documents they will diverge inside two revisions. This is the single most valuable convention in the whole legacy archive and the one most often skipped by modern courseware.

---

## 3. Naming convention

```
<COURSECODE>_<ShortName>_<Part>_<ARTIFACT>.r<version>_<producer>.<ext>
```

Example shape: `AGT7100_AgentDev_Mod3_PPT.r1.2.0_SJ.pptx`

Rules:
- Course code first — the file system sorts by course automatically.
- `Part` is `ModN` / `UnitN` / `DayN`, one scheme per kit, never mixed.
- Artifact code before the version, so all IG files of a course group together.
- Version immediately before the producer tag, so a version bump is a mechanical string replacement across the kit.
- Producer tag identifies who is accountable for this rendering. Useful the moment a partner or channel co-brands.

The value here is not aesthetic. It is that **the filename alone answers: which course, which part, which audience, which version, whose.** No database required, no README required. That property survives email, WeChat, USB drives, and a client's SharePoint — which is where training material actually lives.

---

## 4. Versioning rules

- **Patch** (`r1.0.1`) — typo, broken link, corrected figure. No re-delivery impact.
- **Minor** (`r1.1.0`) — content updated, exercise changed, tooling version bumped. Instructor must re-read the affected unit. Existing cohorts unaffected.
- **Major** (`r2.0.0`) — structure, objectives or assessment changed. Instructor requalification. Cannot be mixed with prior version in one delivery.

For AI courseware, add one rule the legacy archive had no need for:

- **Tool-layer versions bump independently of the spine.** A course must be able to go from `r1.3.0` to `r1.4.0` because a model or CLI changed, without implying the pedagogy changed. This is the difference between a course that survives the AI tooling churn and one that is stale in six months.

---

## 5. Unit internal structure

Every unit, without exception:

```
Unit N: <Title>
  N.1 … N.x   Numbered content sections
  N.x+1       Exercise — named, narrative, applied
  N.x+2       Unit Summary
  N.x+3       Verification — test questions or Quality Gate
```

And **Unit 1 is always course meta**, never content:

```
Unit 1: Course Introduction
  1.1  Introductions (instructor and cohort)
  1.2  What this course is
  1.3  Learning objectives
  1.4  Agenda
  1.5  How this course is assessed / what "passing" means
  1.6  Opening exercise — low-stakes, gets everyone talking
```

Two observations worth carrying:

**Exercises are named, not numbered.** The legacy kits gave every exercise a narrative title — a family, a business, a scenario. Learners remember "the one with the laundry," not "Exercise 2.8." Naming is retention infrastructure, not decoration.

**Every unit ends in verification.** This is the structural ancestor of the Quality Gate: no unit closes without the learner proving something. The Gate is a stronger version of the same instinct — proof by demo, passing test, or audit artifact rather than by recall question — and it is the right upgrade for AI-era material, where recall is worthless and verification is the entire skill being taught.

---

## 6. Single-source principle

One authored source per course. Every artifact is a **render** of it, never a hand-maintained sibling.

```
source/
  course.yaml          SKU, version, objectives, audience, prerequisites, agenda
  unit-01.md … unit-N.md   content, with audience-scoped blocks
  exercises/           named exercises + solutions
  labs/                repos, datasets, env spec, reset procedure
  assets/              diagrams as source, not as exported images
→ renders to: IG, SH, PPT, RM, LAB pack
```

Audience scoping is the mechanism: a block marked instructor-only appears in the IG and is absent from the SH. Solutions, timings, facilitation cues and Gate rubrics are all instructor-scoped. The learner rendering is a strict subset plus note space.

The legacy archive achieved this with InDesign and a production team. The modern version is a build step, and it is the concrete, testable core of "AI as delivery form."

---

## 7. Production spec

Included only when the kit is physically produced, but the *principle* generalises: **the kit carries its own bill of materials.** Legacy kits shipped an explicit print instruction — which documents, what paper weight, crop marks, binding type, A4 versus Letter.

The digital equivalent, which belongs in every kit:

- Delivery format (in-person / remote / hybrid) and what changes in each
- Contact hours and the per-day schedule
- Cohort size range, and what breaks outside it
- Prerequisites, and how they are verified before day 1
- Environment requirements, including anything region-dependent (model and tool availability, network access)
- What the learner leaves with

This section is what a procurement department reads. It is also the section that most independently-produced AI courseware simply does not have, which is why it loses to worse content from an accredited vendor.

---

## 8. What to leave behind

Not everything in the legacy pattern is worth carrying:

- **Print-first production.** Cover pages, tab dividers, glossy stock, spiral binding. Dead weight.
- **Monolithic revision cycles.** Kits revised annually by a production team. AI material cannot move that slowly.
- **Frozen exported assets.** Diagrams exported once into a layout file and re-drawable only by the original designer. Keep diagrams as source.
- **Exam-scheme coupling.** The legacy unit structure was shaped by an accreditation body's syllabus. Useful discipline, wrong master. Objectives and Gates should be set by what the learner must be able to *do*.
- **Format lock-in.** The archive is 9 GB of `.ppt`, Flash modules and MindManager maps — material rendered unusable by its own tooling choices inside a decade.

---

## 9. Gap analysis: Renaissance against this schema

| Requirement | Status |
|---|---|
| Stable course code / SKU | Absent |
| Kit-level semantic version | Absent — modules carry ad-hoc version suffixes |
| Instructor Guide | Partial — 3 days of ~40 |
| Student Handbook | **Absent entirely** |
| Slides, per module | Present (Marp → PPTX) — the strongest part |
| Roadmap | Absent |
| Lab pack with environment spec | Partial — prerequisites listed in prose, no reset procedure |
| Single source, dual render | Absent — no IG/SH split exists to render |
| Production / delivery spec | Partial — schedule and prerequisites in the 3-day README only |
| Unit-closing verification | **Present and strong** — the Quality Gate |
| Named narrative exercises | Partial |

**Reading:** the content spine is in good shape and the verification thread is better than the legacy archive's. What is missing is the *packaging* — the layer that makes material buyable by an organisation rather than usable by its author. The 3-day agent workshop is roughly 60% of a compliant kit. The other 37 days are roughly 30%.

---

## 10. Implications for the harness

What an agent can build reliably against this schema:

- Render IG and SH from one source with audience scoping — deterministic, testable
- Generate and bump versions across every file in a kit
- Validate kit completeness: is every required artifact present, at one version, with every unit closing in verification?
- Localise a kit — full EN/ZH renderings from one source, including the tool-layer substitution for a domestic cohort
- Regenerate the tool layer when a model, CLI or platform changes, without touching the spine

What must stay human:

- The spine — objectives, sequence, what "good" looks like
- Gate rubrics and the judgement of whether a learner passed
- The named exercises, which are where the teaching actually lives

**The build target, stated as a test:** a kit passes when every required artifact is present, all at one version, IG and SH render from one source without divergence, every unit closes in verification, and the delivery spec answers what a procurement department asks. That is a check an agent can run, and it is the honest measure of whether courseware is finished.

---

*v0.1 — derived from structural conventions only. Next revision should be driven by an attempt to actually build one compliant kit, which will expose what this specification gets wrong.*
