---
marp: true
theme: default
paginate: true
header: "WOW-AF-201 · Agent Foundation (Stage 1 of 2) · Day 2"
footer: "Reference App: Poetry / 声律华章 · Google Cloud Native Spine (v2)"
---

# Agent Foundation (`WOW-AF-201`)
## Day 2: Cloud Architecture, Async Queues & 3-Tier Data Foundations

**3-Day Scarred-Production Intensive · Google Cloud Native (`v2`)**
*From a working single-process agent to a survivable cloud service.*

---

## Day 2 Roadmap (6.5 Contact Hours)

| Time Block | Module | Focus | Live Demo / Scar |
| :--- | :--- | :--- | :--- |
| `D2-B1` (09:00–10:30) | **`M05`** | Containerizing AI Apps & `Cloud Run` Concurrency Scaling | `SCAR-4` (Idle CPU trap) |
| `D2-B2` (10:45–12:15) | **`M06`** | Async Queues (`Cloud Tasks`/`Pub/Sub`), `HTTP 202` & DLQ | **`DEMO-3`** · `SCAR-5A` (Missing tables) |
| `D2-B3` (13:30–15:00) | **`M07`** | Vector Storage & Hybrid Retrieval (`Firestore` + `pgvector`) | `SCAR-5B` (Conn storm) · `SCAR-6` |
| `D2-B4` (15:15–17:00) | **`M08`–`M09`** | 3-Tier Cache (`Redis` → `pgvector` → `Firestore`) & Hygiene | **`DEMO-4`** · `SCAR-6` (Recall wipeout) |

---

## `M05` · Containerizing AI Apps Without Shipping Bloat

`Stamp: Reference App · Poetry / 声律华章`

- **Multi-stage builds:** Keep compiler toolchains out of runtime images (fast cold starts on `Cloud Run`)
- **Pinned dependencies:** Lock Python/Node + tokenizer/SDK versions so builds are reproducible
- **Non-root user + read-only filesystem:** Limit blast radius if a parser or upload library misbehaves
- **Zero baked-in secrets:** Inject config via env vars / `Secret Manager` references at runtime (verified in `DEMO-6`)
- **Fast health endpoints:** Separate **`/healthz` (liveness)** from **`/readyz` (schema + deps ready)**

---

## `M05` · Real Scar #4: The Idle CPU Autoscaling Trap

`Stamp: Real Scar · From Production History · SCAR-4`

- **Symptom:** 40 concurrent users hit the API. Response latency skyrockets past `30s`. You open the autoscaler dashboard—and it **refuses to scale past 1 instance** because **CPU sits at `5%`**!
- **Root Cause:** Waiting on outbound HTTPS streams from `Gemini` burns almost zero CPU. It burns **open sockets, concurrency slots, and memory**.
- **Hard Rule:**
  - **API Gateway / Orchestrator (`Cloud Run`):** Autoscale on **request concurrency** (`max-instance-request-concurrency`), not CPU
  - **Async Workers:** Autoscale on **queue depth / oldest-message age**
  - **Cold Starts:** Set `min-instances >= 1` on latency-sensitive user-facing services

---

## `M05` · Sync vs. Async Execution Decision

| Work Duration | Pattern | HTTP Response |
| :--- | :--- | :--- |
| **`< 3s`** (Cache hit, quick lookup) | Synchronous REST | `200 OK` |
| **`3s – 15s`** (Single-pass generation) | Streaming SSE (TTFT `< 1.5s`) | `200 text/event-stream` |
| **`> 15s`** (Multi-round agent, batch OCR, report) | **Async Queue (`Cloud Tasks`/`Pub/Sub`)** | **`202 Accepted` + `job_id`** |

> *Remember `SCAR-1`: never hold an HTTP connection open for `100s` waiting on a model run.*

---

## `M06` · Async Queues: `HTTP 202`, Idempotency & DLQ

`Stamp: Reference App · Poetry / 声律华章`

```text
Client ──POST /generate──► Cloud Run API ──enqueue──► Cloud Tasks / Pub/Sub
Client ◄─ 202 {job_id} ──   (<120ms)                         │
                                                             ▼
                                                   Cloud Run Worker
                                                  (idempotent handler)
                                                     │            │
                                                OK (state)   Max retries
                                                     │            ▼
                                                     ▼      Dead-Letter Queue
                                               Job DB / SSE   (inspect & replay)
```

Three non-negotiables:
1. **Idempotency Key:** Duplicate deliveries never generate/bill twice
2. **Bounded Retries + Backoff:** Don't DDoS your own rate-limited LLM API
3. **Dead-Letter Queue (DLQ):** Poison messages land visibly for triage—never vanish

---

## `M06` · Real Scar #5A: Two Missing Collections Silently Returning `"allow"`

`Stamp: Real Scar · From Production History · SCAR-5`

- **Symptom:** Everything looked completely healthy—zero errors—until someone checked usage and found **zero rows recorded**.
- **Root Cause:** Two collections (daily budget/usage cap and HITL logs) were **never created**. Log-write failures were ignored by callers, and **every exception branch in the budget check returned `"allow"` (silent fail-open)**—quietly disabling daily limits.
- **Hard Rule:**
  - **Fail-open must be an explicit architectural decision paired with logs and alerts—never a default inside a `catch` block.**
  - Run schema-version checks inside `/readyz` so missing security/audit tables fail closed before live traffic arrives.

---

## `M06` · Live Demo 3 — 5-Request `HTTP 202` Burst & DLQ

`Stamp: Live Demo 3 · Demo3AsyncQueuePanel · Cloud Run + Cloud Tasks`

1. Fire **5 concurrent long-running requests** (Request #5 duplicates an `idempotency_key`)
2. Observe instant **`HTTP 202 Accepted` (`<120ms`)** with `job_id`s—zero client timeout
3. Watch queue depth trigger worker processing & drain to `SUCCEEDED`
4. Trigger 1 poison job → verify retry backoff → inspect payload in **DLQ**
5. Inspect the `/readyz` snippet that blocks startup if `rate_limits` / `audit_logs` tables are missing

> **Contrast:** Without the queue, this exact 5-request burst stalls UI tabs and burns duplicate retries.

---

## `M07` · Why One Vector Store Is Rarely Enough

`Stamp: Reference App · Poetry / 声律华章`

Modern AI apps have **three distinct read patterns**:

| Pattern | Latency Target | Best Tool (Google Cloud) |
| :--- | :--- | :--- |
| **Exact / semantic hot repeat** | **`~1–3ms`** | `Memorystore for Redis` (L1) |
| **Structured SQL + metadata + vector** | **`~15–40ms`** | `Cloud SQL` PostgreSQL + `pgvector` (L2) |
| **Canonical large corpus / document store** | **`~100–200ms`** | `Firestore` / `Vector Search` (L3) |

---

## `M07` · Real Scar #5B: Serverless Connection Storm

`Stamp: Real Scar · From Production History · SCAR-5`

- **Symptom:** `Cloud Run` scales from `2` to `40` instances during a burst. Each instance opens a default pool of `10` DB connections → `400` connections slam `Cloud SQL`, crashing Postgres with **`too many connections`** (taking down unrelated endpoints too).
- **Hard Rule:**
  - **Never** leave unbounded pools inside autoscaled serverless handlers
  - Cap per-container pool size (`max_connections` × `max_instances` < DB limit with headroom)
  - Place a **connection pooler** (PgBouncer / Cloud SQL Auth Proxy tuning) in front of PostgreSQL
  - Cache hot read paths in `Redis` so spikes don't even touch Postgres

---

## `M07` · Real Scar #6: Post-Filter Wipeout on `978`-Poem Corpus (`limit: 100`)

`Stamp: Real Scar · From Production History · SCAR-6`

- **What Happened in `Poetry / 声律华章` (measured 2026-08-10):**
  1. On CloudBase (`poetry-corpus`, **`978` classical poems**), semantic search lacked metadata filtering—so it ran **global `limit: 100` recall followed by in-app post-filtering** by `author`
  2. **白居易 (Bai Juyi)** represented only **`0.57%`** of the corpus → **1/3 of his queries returned `0` rows!** (苏轼 / 李清照 / 白居易 frequently returned empty)
- **Two-Part Hard Rule:**
  1. **Push metadata predicates *before* or *inside* the vector scan** (pre-filtering)
  2. **Balance the corpus:** `POET_TARGET = 120` (**`~12%`** per battle poet; empirical floor **`~5%`** so filtered recall never empties)

---

## `M07` · Pre-Filter vs. Post-Filter SQL Mental Model

**Broken (Post-Filter — global top-100 recall wiped out `0.57%` 白居易):**
```sql
SELECT * FROM (
  SELECT id, author, content, embedding <=> \$1 AS dist
  FROM poem_lines ORDER BY dist LIMIT 100
) topk
WHERE author = '白居易';  -- often 0 rows when crowded out!
```

**Fixed (Pre-Filter — returns author's true nearest neighbors):**
```sql
SELECT id, author, content, embedding <=> \$1 AS dist
FROM poem_lines
WHERE author = '白居易'   -- filter applied BEFORE taking top K
ORDER BY dist LIMIT 5;
```

*(Also mirror with `Firestore` `where('author','==',...) + findNearest` and `RediSearch` `@author:{...} => [KNN 5 ...]`; verify `EXPLAIN ANALYZE` on large tables.)*

---

## `M08` · The 3-Tier Semantic Cache Architecture

`Stamp: Reference App · Poetry / 声律华章`

```text
Incoming Query
   │
   ├─► L1: Memorystore Redis (~1.8ms HIT) ── exact/semantic key ──► Return (zero LLM cost!)
   │         │ MISS
   ├─► L2: Cloud SQL pgvector (~28ms) ── pre-filtered hybrid ────► Populate L1 & Return
   │         │ MISS
   └─► L3: Firestore / Vector Search (~138ms) ── canonical corpus ► Backfill L2 + L1 & Return
```

- **Why it pays for itself:** Cuts p95 latency by **10×–76×** *and* slashes embedding/LLM token spend on repeated enterprise queries.
- **Golden Cache Rule:** Every cache key **must include `tenant_id`**, `role_scope`, and `model_version`—never leak User A's cached answer to User B!

---

## `M08` · Cache Invalidation & TTL Strategy

- **Exact Cache (Query Hash):** Safe with longer TTL (`24h`–`7d`), invalidated on corpus version bump
- **Semantic Cache (Embedding Similarity ≥ `0.95`):**
  - Beware **false positives**: *"policy for China"* vs. *"policy for Germany"* are very close in embedding space!
  - Always include **explicit entity/metadata keys** (`region`, `tenant_id`, `dynasty`) alongside cosine similarity
- **Version Prefixing:** Embed `index_version` in key name (`v3:tenantA:...`) for instant zero-downtime cache invalidation after re-indexing

---

## `M08` · Live Demo 4 — 3-Tier Benchmark & Pre-Filter Recall Proof

`Stamp: Live Demo 4 · Demo4ThreeTierPanel · Redis + pgvector + Firestore`

1. **Query `"明月几时有"` (`--author 苏轼`) twice:**
   - First query (`Redis` MISS): L2 / L3 response **`~28ms – 138ms`**
   - Second query (`Redis` HIT): L1 response drops to **`1.8ms` (~76× faster!)**
2. **Trigger `SCAR-6` (Pre-Filter vs. Post-Filter):**
   - **Pre-Filter (`WHERE author = '苏轼'` inside scan):** **`3/3` (100%) recall**
   - **Post-Filter (global `limit: 100` → filter):** crowded out to **1 or 0** *(plus `"春风得意马蹄疾" --author 白居易`)*
3. Inspect cache TTL + tenant-key isolation

---

## `M09` · Data Pipeline Hygiene & Idempotent Re-Indexing

Every RAG system slowly rots unless ingestion is engineered like production ETL:

1. **Content Hashing (`SHA-256`):** Skip unchanged docs; re-embed only diffs (saves 80–95% of re-index spend)
2. **Atomic Swap / Version Tag:** Write new index generation (`index_v4`), run smoke query (`hit_count > 0`), *then* flip alias
3. **Dead-Chunk Cleanup:** Deleted source documents must be purged from **L1 cache, L2 `pgvector`, and L3 store**
4. **Provenance Metadata:** Store `source_uri`, `page_num`, `ocr_confidence`, and `ingested_at` on every chunk

> *Tomorrow morning in `DEMO-5B`, our vertical ancient-book OCR pipeline will feed straight into this exact index.*

---

## Day 2 Synthesis & Reality Check

Today we turned a fragile prototype into a scalable cloud architecture:

1. **`SCAR-4` (`M05`):** Autoscale LLM services on **concurrency & queue depth**, never idle CPU
2. **`SCAR-5A` (`M06`):** Decouple slow runs with **`HTTP 202` + DLQ**, and **fail closed** on missing rate-limit/audit tables
3. **`SCAR-5B` (`M07`):** Bound pools / use PgBouncer so serverless bursts don't storm `Cloud SQL`
4. **`SCAR-6` (`M07`–`M08`):** **Pre-filter** metadata inside `pgvector` (`0% → 100%` recall) behind a tenant-scoped **3-tier cache**

**Tomorrow (Day 3):** **Multimodal photo-to-poem (live QR)**, **`Model Armor` prompt-injection defense**, **vertical ancient-book OCR closing the loop back to `DEMO-1`**, **hard IAM/Secret boundaries**, and **OpenTelemetry observability**.

