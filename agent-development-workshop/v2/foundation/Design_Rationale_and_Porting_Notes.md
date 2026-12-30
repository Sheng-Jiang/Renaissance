# Design Rationale & Porting Notes (`WOW-AF-201`, `v2`)

Distilled from the course selection and porting decision records (`演示应用选型与移植方案_r0.1.0` → `r0.2.0` → `r0.3.0`), with **zero confidential client identifiers**.

---

## 1. Why `Poetry / 声律华章` Won Over a Custom Demo App

Earlier in course design, a custom-built "IT Ops & Compliance Assistant" (`r0.2.0`, 2–2.5k LOC) was briefly evaluated and **rejected** in favor of porting the existing production app **`Poetry / 声律华章`** (`r0.3.0`):

> **Core Lesson:** *"A custom-built demo app has no scars."* Enterprise audiences can immediately smell a demo built purely for teaching—it only shows *"how nice the cloud looks when nothing breaks."* Real production scars teach far more than clean toy demos.

### Four Structural Reasons `Poetry` Works
1. **One Thread Across All 6 Demos:** Rather than 6 disconnected toy snippets, Day 3's `Cloud Trace` waterfall inspects the exact RAG + Agent + Queue + 3-Tier Cache pipeline built on Days 1–2.
2. **A Built-In Deterministic Referee (`checkPoem()` / `verify_poem_rhythm`):** Pure function, objective pass/fail, returning exact line/tone errors fed back into the max-3-round loop (`agenticLoop.ts`).
3. **Instant Classroom Verifiability:** Attendees do not need bidding or finance domain expertise to judge output quality—tone/rhyme errors light up as hard numbers.
4. **Built-In Parallel Multi-Agent Pattern:** 4 poets = 4 parallel model executions with disjoint knowledge scopes and reshuffled model assignments (*"persona comes from the prompt, not the model"*).

---

## 2. Why `Bid2` Stays a Desensitized Case Study Only (Never Live Code)

Enterprise bidding/compliance tooling (`Bid2`) had strong domain overlap, but three hard rules keep it strictly as **Day 3 desensitized architecture cases (Cases A & B)**—never opened live in class:
1. **Confidentiality:** Real client source documents are read-only and strictly prohibited from classroom distribution.
2. **Scope vs. Clock:** Full multi-mode architecture and thousands of tests overwhelm a 30-minute demo slot.
3. **Deployment Narrative:** Air-gapped / VPC-first private deployment contrasts with a public-cloud architecture course.

What survives into class are pure, reusable **engineering redlines**:
- **Case A (Day 3 S18):** 5 silent empty paths treated as normal → distinguish *"truly none"* vs. *"you asked wrong."*
- **Case B (Day 3 S25):** Declared vs. implemented gap → *"Security is not what's written in a doc; security is a test that turns red when violated."*

---

## 3. Closing the `Demo 5` Gap Cleanly

`Poetry` originally had no image or PDF input. Rather than abandoning the scarred app, **`Demo 5` is split into two halves bolted onto the same pipeline**:
1. **Part A (~15 min) — Attendee Photo → Poem:** Multimodal model extracts imagery text and feeds straight into the existing prose-to-poem chain (`buildGeneratePrompt` → referee loop). **This is the single live participant hands-on moment in standard delivery**—high memorability, ~150 LOC of new glue, wrapped in `Model Armor` screening + **3 fallback photos** + **end-of-class upload purge**.
2. **Part B (~15 min) — Vertical Ancient-Book OCR → Closed Loop:** Scanned vertical traditional Chinese pages → `Document AI` / Vision → structured JSON → `1536`-dim embedding → written into **`Demo 1`'s exact search index**, closing the 3-day loop (*plus optional 5-min synthetic invoice PDF*).

---

## 4. Non-Negotiable Technical & Delivery Guardrails

- **Slides First:** *"Slides are the delivery obligation; the live demo app is the bonus."*
- **Demo Cut Priority Order (if setup/time tightens):** Cut **(1) ancient-book OCR pipeline → (2) async queue (degrade to sync + talk) → (3) Redis cache tier**. **Never cut photo-to-poem (`DEMO-5A`).**
- **Language Split Constraint:** App and async workers stay **Node.js / TypeScript** because `rhythmEngine.ts` depends on the **160,000-line 平水韵 table** (not worth porting to Python). **Python** is strictly for corpus-loading scripts and CLI verification demos.
- **Never Touch `Poetry` Production:** Always run classroom replicas (`gcp-foundation-2026.12` or archived `Poetry@52475d4`), never the live production backend.

---

## 5. Multi-Cloud Skin Mapping Summary

| Capability | Google Cloud (`gcp-foundation-2026.12`) | Azure Legacy (`azure-foundry-2026.09`) |
| :--- | :--- | :--- |
| LLM / Vision | `Gemini` (Vertex AI Model Garden) | Azure OpenAI `GPT-4o` |
| Low-Code & RAG | `Workflow Builder` + `Agent Search` | Prompt Flow + Azure AI Search |
| Custom Agent | `ADK` (+ `Antigravity` teaser for `v2/architect/`) | Foundry Agent Service / Framework |
| Containers & Build | `Cloud Run` + `Cloud Build` + `Artifact Registry` | Container Apps + `az acr build` + ACR |
| Async & Events | `Cloud Tasks` / `Pub/Sub` + `Eventarc` | Service Bus + Event Grid |
| 3-Tier Data | `Memorystore Redis` → `Cloud SQL pgvector` → `Firestore` | Managed Redis → PostgreSQL `pgvector` → Cosmos DB |
| OCR & Safety | `Document AI` + `Model Armor` | Document Intelligence + Content Safety |
| Secrets & OTel | `Secret Manager` + `Workload Identity` + `Cloud Trace`/`Logging` | Key Vault + Managed Identity + App Insights / KQL |

