# Day 2 Instructor Guide — Cloud Architecture, Async Queues & 3-Tier Data Foundations

**Course:** Agent Foundation (`WOW-AF-201`, `v2` — Stage 1 of 2)  
**Slide Decks:** [`Day-2-Slides_zh_Marp.md`](Day-2-Slides_zh_Marp.md) (46 slides, primary) · [`Day-2-Slides_Marp.md`](Day-2-Slides_Marp.md) (English companion)  
**Live Demos:** `DEMO-3` (`Demo3AsyncQueuePanel`) · `DEMO-4` (`Demo4ThreeTierPanel`) via [`demo-gcp/`](demo-gcp/README.md)  
**Contact Hours:** `6.5h` (`09:00–17:15`, matching `course.yaml` exact)

---

## Run Sheet

| Time | Block | Module(s) | Chinese Deck Cue | Key Output / Scar |
| :--- | :---: | :---: | :---: | :--- |
| `09:00–10:30` | **`D2-B1`** | `M05` | `S1–S11` | `Artifact Registry` / `Cloud Build` / `Cloud Run`, **`SCAR-4`** (idle CPU trap), 5-step container debug |
| `10:30–10:45` | Break | | | |
| `10:45–12:15` | **`D2-B2`** | `M06` | `S12–S22` | `Cloud Tasks` / `Pub/Sub` / `Eventarc`, **`SCAR-5A`** (2 missing collections fail-open) + **`DEMO-3`** |
| `12:15–13:30` | Lunch | | | |
| `13:30–15:00` | **`D2-B3`** | `M07` | `S23–S36` | `Firestore` + `Cloud SQL pgvector`, **`SCAR-5B`** (connection storm) & **`SCAR-6`** (`0.57%` 白居易) |
| `15:00–15:15` | Break | | | |
| `15:15–17:15` | **`D2-B4`** | `M08`, `M09` | `S37–S46` | `Memorystore Redis` semantic cache, 3-tier flow, cost breakdown + **`DEMO-4`** + wrap |

---

## Coaching Notes by Block

- **`D2-B1` (`M05`, `S1–S11`):** Walk learners through **`S11` (5-step container troubleshooting)** — remind them 4 of 5 failures have nothing to do with the LLM. On `S9`, connect **`SCAR-4`** directly back to Day 1's `100s` run: idle CPU does *not* mean idle capacity.
- **`D2-B2` (`M06`, `S12–S22` + `DEMO-3`):** Pause on **`S20` (`SCAR-5A`)** — *"fail-open must be an explicit architectural decision paired with alerts, never a default inside `catch`."* Open `/readyz?simulate_missing_table=1` live to prove `HTTP 503` fail-closed readiness. Then fire the **5-request `HTTP 202` burst** in `DEMO-3`, show request #5 deduplicated, send 1 poison job to DLQ, and replay it.
- **`D2-B3` (`M07`, `S23–S36`):** Draw the `SCAR-6` whiteboard comparison (`limit: 100` global recall + app filter vs. `WHERE author = '白居易' ORDER BY embedding <=> $1 LIMIT 5`). Cite the measured **2026-08-10** numbers (`978` poems, `0.57%` 白居易 → 1/3 empty, balanced `POET_TARGET=120` → `~12%`, `5%` floor). Flag **PgBouncer / bounded pools** for serverless connection storms (`SCAR-5B`).
- **`D2-B4` (`M08`–`M09`, `S37–S46` + `DEMO-4`):** Click Execute **twice** in `DEMO-4` (`138ms` MISS → **`1.8ms` HIT, ~76× speedup**), then switch dropdown to **白居易** and **苏轼** to contrast Pre-Filter (`100%`) vs. Post-Filter recall wipeout. Also run `demo4_three_tier.py "春风得意马蹄疾" --author 白居易 --compare`.

