# Turnkey Demo Playbook — Google Cloud (`WOW-AF-201`, `v2`)

**6 Threaded Live Demos · Reference App: `Poetry / 声律华章` (`DemoHub` + CLI Suite) · Live / Mock Dual-Driver Engine**

This playbook ports the working 6-panel **`Poetry / 声律华章` `DemoHub`** and CLI suite (preserved in `Poetry@52475d4` / `archive/2026-09-29-azure-flavor/DEMO-PLAYBOOK.md`) natively onto **Google Cloud**. A self-contained runnable edition lives right alongside this playbook in [`demo-gcp/`](demo-gcp/README.md) (`node demo-gcp/server.mjs` + 6 stdlib Python CLI scripts). Every demo tells one connected story: Day 1 builds the grounded app & deterministic agent, Day 2 scales it asynchronously across 3 data tiers, and Day 3 feeds newly OCR'd ancient books **back into Day 1's index** while proving hard security boundaries and end-to-end observability.

---

## 0. GCP 15-Resource SKU & 3-Day Cost Spec (Sandbox Reference)

Provision inside a single disposable GCP project (e.g., `us-central1` or `asia-southeast1`) at T-7 days, and **tear down immediately after Day 3** (`Cloud SQL` and `Memorystore Redis` are the main hourly cost drivers — spin them up just before Day 2 PM if optimizing budget).

| # | Google Cloud Resource | Minimal Classroom SKU / Tier | Used In | Est. Daily Cost (USD) |
| :-: | :--- | :--- | :---: | :---: |
| 1 | `Vertex AI` (`Gemini 2.5 Flash` / `Pro`) | Pay-as-you-go | `1, 2, 5` | ~\$0 (token-billed) |
| 2 | `Vertex AI` Project & Model Garden | Default | `1, 2` | \$0 |
| 3 | `Agent Search` (Vertex AI Search) | Standard Pay-as-you-go | `1, 2, 4, 5` | ~\$2.00/day |
| 4 | `Artifact Registry` | `< 1 GB` free tier / minimal | `3` | ~\$0.10/day |
| 5 | `Cloud Build` | 120 free build-min/day | `3` | \$0 |
| 6 | `Cloud Run` (API + Worker) | Scale-to-zero / `min-instances=1` during class | `3, 5` | ~\$0–\$0.30/day |
| 7 | `Cloud Tasks` / `Pub/Sub` + DLQ | Free tier covers workshop burst | `3` | \$0 |
| 8 | `Firestore` (Native + Vector Index) | Free tier + minimal reads/writes | `4` | ~\$0 |
| 9 | `Cloud SQL` for PostgreSQL + `pgvector` | `db-f1-micro` / `db-g1-small` | `4` | ~\$0.50–\$1.50/day |
| 10 | `Memorystore for Redis` | Basic `1 GB` (M1) | `4` | ~\$1.15/day |
| 11 | `Secret Manager` | 6 free active secret versions | `6` | \$0 |
| 12 | `Cloud Trace` & `Cloud Logging` | Free monthly ingestion tier | `6` | \$0 |
| 13 | `Cloud Storage` | Standard bucket (`< 1 GB`) | `3, 5` | ~\$0.02/day |
| 14 | `Document AI` (Layout / OCR) | Per-page pay-as-you-go | `5` | ~\$0 |
| 15 | `Model Armor` | Screening API (minimal classroom traffic) | `5` | ~\$0 |

> **Total 3-Day Sandbox Estimate:** ~**\$12–\$18 USD (¥90–130)**. For zero-cost / locked-down classrooms, run [`demo-gcp/server.mjs`](demo-gcp/README.md) in built-in **`MOCK · SANDBOX`** mode.

### Pre-Class Checklist (`B.1–B.4`)
- **`B.1` Base Environment:** `Node.js 20+` (`npm`), `Python 3.11+`, `gcloud CLI` authenticated, `Git`, browser signed into GCP Console + `http://localhost:8080`.
- **`B.2` Dependencies:** App & async workers run **Node.js / TypeScript** (zero external npm packages required for `demo-gcp/`); Python is used for corpus loading & CLI scripts (`demo-gcp/scripts/*.py`).
- **`B.3` Data Prep:** `978`-poem seed corpus (`POET_TARGET = 120`, `~12%` balanced share + `0.57%` raw 白居易 imbalance sample), `1536`-dim embeddings, 3–5 vertical traditional Chinese ancient-book scans, **3 fallback photos** (architecture / landscape / group), and **1 synthetic invoice PDF**.
- **`B.4` Pre-Deployment Verification:** Confirm `Gemini` replies, `Agent Search` returns hits, `Cloud SQL`/`Firestore`/`Redis` connect (or `MOCK` mode ready), `Model Armor` blocks test injection payload, and QR photo-upload endpoint resolves on mobile Wi-Fi.

---

## 1. Multi-Cloud Mapping Table (Swappable Tool Layer)

| Capability Layer | **Primary Skin: Google Cloud (`gcp-foundation-2026.12`)** | Legacy Reference: Azure (`azure-foundry-2026.09`) | Alternate: Domestic Multi-Cloud |
| :--- | :--- | :--- | :--- |
| **LLM & Multimodal Vision** | `Gemini` (Vertex AI) | Azure OpenAI (`GPT` + Vision) | Qwen / DeepSeek OpenAI-compatible gateway |
| **Grounding & Low-Code Flow** | `Agent Search` + `Workflow Builder` | Azure AI Search + Prompt Flow | Milvus/ES + Dify/Coze workflow |
| **Coding-Agent Teaser** | `Antigravity` (IDE / CLI / App) | GitHub Copilot / Claude Code | Claude Code / local coding agent |
| **Custom Agent Runtime** | `ADK` (Agent Development Kit) | Semantic Kernel / OpenAI Agents SDK | LangGraph / self-hosted `ADK` |
| **Serverless Containers** | `Cloud Run` + `Cloud Build` | Azure Container Apps + ACR | K8s / Knative + Harbor |
| **Async Queue & DLQ** | `Cloud Tasks` / `Pub/Sub` + Dead-Letter Topic | Azure Service Bus | RabbitMQ / Kafka + DLQ topic |
| **3-Tier Data & Cache** | `Memorystore Redis` (L1) → `Cloud SQL pgvector` (L2) → `Firestore` / `Vector Search` (L3) | Managed Redis → PostgreSQL `pgvector` → Cosmos DB | Redis → PostgreSQL `pgvector` → MongoDB/Object Store |
| **OCR & Content Safety** | `Document AI` / `Gemini` Vision + `Model Armor` | Document Intelligence + Content Safety | PaddleOCR/VL + WAF/Content Moderation |
| **Secrets & Observability** | `Secret Manager` + `Cloud Trace` / `Cloud Logging` (OpenTelemetry) | Key Vault + Application Insights | Vault/KMS + OpenTelemetry + Grafana Tempo/Loki |

---

## 2. Live / Mock Dual-Driver Engine, Language Split & Cut Order

The `DemoHub` UI reads cloud environment flags at boot:

- **LIVE Mode** (when `GOOGLE_CLOUD_PROJECT`, `GEMINI_API_KEY` or ADC, `REDIS_URL`, `DATABASE_URL` are populated): hits real Google Cloud APIs, logs live trace IDs, and returns actual timings.
- **MOCK Mode** (offline / locked-down enterprise classroom): automatically switches to deterministic high-fidelity traces matching the exact schemas, latencies, failure modes, and UI diffs—so **no network hiccup can ever stall a workshop**. A visible badge in the top-right corner (`LIVE · GCP` vs. `MOCK · SANDBOX`) keeps the instructor honest and transparent with the room.

> **Language Split (Source Constraint):** The web app and async workers stay **Node.js / TypeScript** because `rhythmEngine.ts` depends on the **160,000-line 平水韵 table** (not worth porting to Python). **Python** is reserved for corpus loading scripts and standalone CLI verification demos.
>
> **Demo Cut Priority Order (if setup/time tightens):** Cut in this order—**(1) ancient-book OCR pipeline → (2) async queue (degrade to sync + talk-through) → (3) Redis cache tier**. **Never cut photo-to-poem** (`DEMO-5A`): it is the single live participant hands-on moment in standard delivery and carries the highest classroom engagement value.

---

## 3. Prep & Reset Checklists

### T-7 Days
- Verify GCP sandbox project quotas (`Gemini` RPM, `Cloud Run` max instances, `Cloud SQL` tier, `Memorystore` size).
- Confirm `Model Armor` template blocks test prompt-injection payload while allowing benign cultural photos.
- Pre-load `Poetry` seed corpus (**`978` classical poems**, balanced via `POET_TARGET = 120` to **`~12%` per battle poet** above the `~5%` empirical floor, while preserving the raw `0.57%` 白居易 imbalance example for teaching `SCAR-2`/`SCAR-6`).
- Prepare **3 pre-selected fallback photos** (architecture / landscape / group) + **1 optional synthetic invoice PDF** (never real bills).

### T-3 Days
- Run a dry pass of all 6 `DemoHub` panels **in both `LIVE` and `MOCK` modes**.
- Test the Day 3 local QR URL on mobile Wi-Fi/hotspot (ensure HTTPS or Cloud Run URL resolves on attendee phones).
- Confirm opening disclosure copy for `DEMO-5A`: uploads live only in memory/temp storage and are **purged at the end of class**.
- Verify Day 2 `DEMO-3` DLQ contains zero leftover messages and `DEMO-4` Redis cache starts warm-testable.

### T-1 Day / Inter-Demo Reset
- **Between `DEMO-1` and `DEMO-2`:** Leave index intact; verify `DEMO-2` shows exact `verify_poem_rhythm` tool schema.
- **Between `DEMO-3` and `DEMO-4`:** Confirm `Cloud Tasks` queue drained to `0`; flush Redis L1 key before benchmarking Cold → Warm HIT.
- **Before `DEMO-5B`:** Keep 1 pre-scanned vertical traditional Chinese page ready as instant backup if live camera glare affects OCR.
- **Before `DEMO-6`:** Clear browser cache; keep the 2 Cloud Logging queries pasted in a scratch tab.

---

## 4. The 6 Threaded Live Demos

### `DEMO-1` · RAG On/Off Toggle & Empty-Retrieval Guard (`M02`, Day 1 AM)
- **`DemoHub` Panel / Script:** `Demo1PromptFlowPanel` (legacy ref: `demo1_promptflow_rag.py --compare`)
- **GCP Stack:** `Gemini` + `Agent Search` / `Workflow Builder`
- **Step-by-Step Script (8–10 min):**
  1. Ask a mid-autumn nostalgia prompt with **RAG = OFF**. Point out the Search node bypassed and **groundedness score ~`36`** (generic output lacking authentic classical allusion).
  2. Flip **RAG = ON + Few-shot**. Re-run the exact prompt; inspect retrieved chunks (《水调歌头》 & 《望月怀远》), similarity score, and inline source citation—**groundedness jumps to `94+`**, **metric compliance `100%`**.
  3. Trigger **`SCAR-2` (Silent 0-row fallback):** toggle a deliberately mismatched filter (`dynasty = "nonexistent"`). Contrast **Bad Mode** (quietly falls back to `context=""` and hallucinates) vs. **Production Mode** (explicit `EMPTY_RETRIEVAL` error + zero fabrication + structured log event).
- **Visual Proof:** Side-by-side `36` vs. `94+` groundedness & citations + explicit `retrieval_hit_count = 0` alert banner.
- **Offline Fallback:** Switch `DemoHub` to `MOCK` preset `rag-toggle-v2` (shows identical retrieved chunks and `EMPTY_RETRIEVAL` trace).

### `DEMO-2` · `ADK` 3-Tool Agent & Deterministic `verify_poem_rhythm` Referee (`M04`, Day 1 PM)
- **`DemoHub` Panel / Script:** `Demo2AgentPanel` (legacy ref: `demo2_agent_tools.py`)
- **GCP Stack:** `ADK` + pure-function `@poetry/core` `verify_poem_rhythm` tool *(+ 3-minute `Antigravity` teaser bridging from `M03` to Stage 2)*
- **Tools Exposed:** `search_ancient_poetry`, `verify_poem_rhythm` (deterministic tonal/rhyme referee), `get_system_health` (mirroring the `Demo指南` `get_system_status("nginx")` ops-plus-knowledge pattern).
- **Step-by-Step Script (12–15 min):**
  1. Show the ReAct trace for a Su Shi mid-autumn request: **Thought 1** calls `search_ancient_poetry` (returns 《水调歌头》) → **Thought 2** calls `verify_poem_rhythm` (checks *ping-ze* & rhyme) → **Thought 3** calls `get_system_health`.
  2. Show **`SCAR-3`**: the model cannot argue with `verify_poem_rhythm`—when a draft fails tone rules, it receives structured JSON violations (`isValid: false`, `errors`), self-corrects, and exits cleanly with `PASS` (hard cap: **max 3 rounds**).
  3. Briefly ask "what if a second LLM grades itself?" and contrast with deterministic pure code.
  4. **Quick `Antigravity` Teaser (3 min):** Show how Stage 2 (`WOW-AA-301`) puts this same referee mindset into coding-agent `before_tool` hooks and `SKILL.md` packs.
- **Visual Proof:** Multi-step ReAct waterfall showing tool call → structured error → targeted rewrite → `PASS`.
- **Offline Fallback:** `MOCK` trace `adk-rhythm-retry-3` replays the real Round 1 fail → Round 2 pass trace deterministically.

### `DEMO-3` · `Cloud Run` + `Cloud Tasks` 5-Request `HTTP 202` Spike & DLQ (`M06`, Day 2 AM)
- **`DemoHub` Panel / Script:** `Demo3AsyncQueuePanel` (legacy ref: `test_async_queue.py`)
- **GCP Stack:** `Cloud Run` + `Cloud Build` + `Cloud Tasks` / `Pub/Sub` + Dead-Letter Topic
- **Step-by-Step Script (10–12 min):**
  1. Fire **5 concurrent generation requests** (simulating `15s–90s` work) with identical `idempotency_key` on request #5 to prove dedupe.
  2. Show immediate **`HTTP 202 Accepted`** responses (`<120ms` API ACK) with `job_id`s—zero client timeout (`SCAR-1` solved!).
  3. Watch queue depth climb → `Cloud Run` worker scales on concurrency (`SCAR-4`) → jobs drain asynchronously to `SUCCEEDED`.
  4. Poison 1 message to demonstrate **retry backoff → Dead-Letter Queue (DLQ)** visibility (never silently dropped).
  5. Show the **`SCAR-5A`** readiness-probe snippet that **fails closed** if `rate_limits` or `audit_logs` tables are missing.
- **Visual Proof:** 5× `HTTP 202` timeline + live queue drain counter + 1 DLQ payload ready for replay.
- **Offline Fallback:** `MOCK` simulator streams realistic state transitions (`QUEUED → PROCESSING → SUCCEEDED / DLQ`).

### `DEMO-4` · 3-Tier Cache Benchmark & `pgvector` Pre-Filter Proof (`M07`/`M08`, Day 2 PM)
- **`DemoHub` Panel / Script:** `Demo4ThreeTierPanel` (legacy ref: `three_tier_query.py "明月几时有" --author 苏轼 --compare` / `"春风得意马蹄疾" --author 白居易 --compare`)
- **GCP Stack:** `Memorystore Redis` (L1) → `Cloud SQL pgvector` (L2) → `Firestore` / `Vector Search` (L3)
- **Step-by-Step Script (12–15 min):**
  1. Query `"明月几时有"` (filter `author = 苏轼`):
     - **First query (`Redis` MISS):** L2 / L3 response **`~28ms – 138ms`**.
     - **Second query (`Redis` HIT):** L1 response drops to **`1.8ms` (~76× faster)**.
  2. Trigger **`SCAR-6` (Post-Filter Recall Wipeout):**
     - **Pre-Filter (`WHERE author = '苏轼'` inside scan):** **`3/3` (100%) recall**.
     - **Post-Filter (global `limit: 100` recall → filter in app):** crowded out by high-frequency authors, returning **1 or 0**—mirroring the real CloudBase failure where **白居易 (`0.57%` of `978` poems)** returned `0` rows on 1/3 of queries before corpus balancing (`POET_TARGET = 120`, `~12%`, `5%` floor).
  3. Inspect TTL expiration, tenant-key isolation, and bounded pool sizing (`SCAR-5B`).
- **Visual Proof:** L1 `1.8ms` vs. L2/L3 `28–138ms` comparison + Pre-Filter `3/3` vs. Post-Filter `1/0` recall diff.
- **Offline Fallback:** `MOCK` panel renders captured benchmark telemetry and exact SQL `EXPLAIN` diff side-by-side.

### `DEMO-5` · Mobile QR Photo-to-Poem + `Model Armor` + Vertical OCR Closed Loop (`M10`/`M11`, Day 3 AM)
- **`DemoHub` Panel / Script:** `Demo5MultimodalDocPanel` (legacy ref: `ancient_book_pipeline.py`)
- **GCP Stack:** `Gemini` Vision + `Model Armor` + `Document AI` / Vision OCR → `Agent Search` / `pgvector` re-index
- **Part A — Audience QR Interaction & Injection Block (`M10`, 10 min — *the single live participant hands-on moment in standard delivery*):**
  1. State opening disclosure: uploads live only in memory/temp storage and are **purged at class end**. Display the QR code; 2–3 attendees snap a photo (or use the **3 pre-selected fallback photos**: architecture / landscape / group) and read the generated classical poem aloud.
  2. Toggle the **indirect prompt-injection test photo** embedding hidden instructions. Show **`Model Armor`** flagging and blocking the payload **before** it touches the agent tool loop (`SCAR-7B`).
- **Part B — Vertical Ancient-Book OCR Closed Loop (`M11`, 10 min):**
  1. Run a vertical traditional Chinese woodblock page through **naive horizontal OCR** (garbled reading order, margin/seal noise, truncated bottom column — `SCAR-7A`).
  2. Run through the **4-metric quality gate** (**Accuracy `准确率`**, **Completeness `完整率`**, **Truncation `截断`**, **Conflict `冲突`**, thresholds set by error cost) and **deliberately point out misread characters**.
  3. **Close the 3-day loop:** ingest the verified `1536`-dim chunk into **`DEMO-1`'s index** and re-query live in `DEMO-1`: **`"苏轼在中秋之夜写过哪首表达人长久愿望的词？"`**!
  4. *(Optional 5-min add-on):* Extract JSON fields from **1 synthetic invoice PDF** (never real bills).
- **Offline Fallback:** Built-in sample photos (3 fallbacks + adversarial note + vertical woodblock scan) execute end-to-end locally in `MOCK` mode.

### `DEMO-6` · Zero-Plaintext Secrets, OTel Waterfall & 2 Diagnostic Queries (`M12`/`M13`, Day 3 PM)
- **`DemoHub` Panel / Script:** `Demo6ObservabilityPanel` (legacy ref: `keyvault_demo.py` + `otel_demo.py`)
- **GCP Stack:** `Secret Manager` + `Cloud Trace` + `Cloud Logging` (OpenTelemetry)
- **Part A — Secrets & Auth Audit (`M12`, 6 min):**
  1. Run a live repo `grep` proving **zero plaintext API keys/passwords** in code or container manifests; confirm runtime fetch from `Secret Manager` + Workload Identity.
  2. Contrast a bad audit log (`actor: backend-sa@...`) against the fixed structured log (`actor_user_id`, `tenant_id`, `tool_name`, `hit_count` — `SCAR-7C`).
- **Part B — Trace Waterfall & 2 Log Explorer Queries (`M13`, 8 min):**
  1. Open one full request waterfall in `Cloud Trace` (OTel spans: `http.ingress` → `redis.l1` → `pgvector.l2` → `gemini.ttft` → `verify_poem_rhythm` → `response`). Show how fast you spot *where* 4.2s actually went.
  2. Run **2 saved Cloud Logging queries**:
     - **Query 1 (Silent Empty Retrieval Detector):** `jsonPayload.event="rag_search" AND jsonPayload.retrieval_hit_count=0`
     - **Query 2 (End-User Action & Safety Block Audit):** `jsonPayload.event="safety_block" OR jsonPayload.actor_user_id!=""`
- **Offline Fallback:** `MOCK` panel displays an interactive OTel span waterfall SVG/table and the exact pre-captured log JSON payloads matching Queries 1 & 2.

