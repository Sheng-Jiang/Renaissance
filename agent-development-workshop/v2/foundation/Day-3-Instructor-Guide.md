# Day 3 Instructor Guide — Multimodal Reality, Hard Security Boundaries & Production Readiness

**Course:** Agent Foundation (`WOW-AF-201`, `v2` — Stage 1 of 2)  
**Slide Decks:** [`Day-3-Slides_zh_Marp.md`](Day-3-Slides_zh_Marp.md) (44 slides, primary) · [`Day-3-Slides_Marp.md`](Day-3-Slides_Marp.md) (English companion)  
**Live Demos:** `DEMO-5` (`Demo5MultimodalDocPanel`) · `DEMO-6` (`Demo6ObservabilityPanel`) via [`demo-gcp/`](demo-gcp/README.md)  
**Contact Hours:** `6.5h` (`09:00–17:15`, matching `course.yaml` exact)

---

## Run Sheet

| Time | Block | Module(s) | Chinese Deck Cue | Key Output / Scar |
| :--- | :---: | :---: | :---: | :--- |
| `09:00–10:30` | **`D3-B1`** | `M10` | `S1–S10` | Multimodal hazards, **`SCAR-7B`** (`Model Armor` indirect injection), **`DEMO-5A`** QR photo-to-poem |
| `10:30–10:45` | Break | | | |
| `10:45–12:15` | **`D3-B2`** | `M11` | `S11–S19` | Vertical OCR, **4 metrics (`准确率/完整率/截断/冲突`)**, **`Bid2` Case A**, **`DEMO-5B`** closed loop |
| `12:15–13:30` | Lunch | | | |
| `13:30–15:00` | **`D3-B3`** | `M12` | `S20–S26` | `Secret Manager` / `Workload Identity`, 6-item audit, **`Bid2` Case B**, **`DEMO-6A`** |
| `15:00–15:15` | Break | | | |
| `15:15–17:15` | **`D3-B4`** | `M13`, `M14` | `S27–S44` | OTel waterfall, 2 `Cloud Logging` queries (**`DEMO-6B`**), full **M14**, Exam debrief & Stage 2 bridge |

---

## Coaching Notes by Block

- **`D3-B1` (`M10`, `S1–S10` + `DEMO-5A`):** **Mandatory opening disclosure** before sharing the QR link: *"Uploads live only in temp memory and are purged at class end."* Remember: this is the **single live participant hands-on moment** — have 2–3 attendees read their generated poem aloud (keep the **3 fallback photos** ready). Then trigger **`Model Armor`** indirect-injection blocking live.
- **`D3-B2` (`M11`, `S11–S19` + `DEMO-5B`):** **Deliberately point out OCR errors** — credibility comes from showing real scars, not hiding them. Click **"运行古籍管线并入库"**, then immediately switch back to **`DEMO-1`** and query **`"苏轼在中秋之夜写过哪首表达人长久愿望的词？"`** to close the 3-day loop live! *(Optional 5 min: walk through 1 synthetic invoice PDF.)* Pause on **`S18` (`Bid2` Case A)** — zero client files opened.
- **`D3-B3` (`M12`, `S20–S26` + `DEMO-6A`):** Run the live zero-plaintext check (`demo6_secrets_otel.py`), contrast bad `backend-sa@...` log against the **6 mandatory audit fields** (`S24`, noting China enterprise MLPS/等保, cross-border data, retention), and drive home **`S25` (`Bid2` Case B)**: *"Security is not what's written in a doc; security is a test that turns red when violated."*
- **`D3-B4` (`M13`–`M14`, `S27–S44` + `DEMO-6B`):** Open the **`Cloud Trace` waterfall (`S29`)** pointing out every bar maps to Days 1–2 (`redis` → `pgvector` → `gemini` → `verify_poem_rhythm`). Facilitate **Module 14 (`S36–S44`)** crisply (3 integration forms, 4 failure modes, `试点 → 加固 → 扩展 → 推广`, 5 ownership questions, 30-day *"get one number"* plan). Close with the **3 mantras (`S43`)**, administer/debrief `assessment/foundation_exam_bank.yaml`, and purge temporary `DEMO-5A` uploads publicly (`DELETE /api/demo5/uploads`).

