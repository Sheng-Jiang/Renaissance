# Day 1 Instructor Guide — Cloud AI Foundations, RAG Grounding & Deterministic Agents

**Course:** Agent Foundation (`WOW-AF-201`, `v2` — Stage 1 of 2)  
**Slide Decks:** [`Day-1-Slides_zh_Marp.md`](Day-1-Slides_zh_Marp.md) (53 slides, primary) · [`Day-1-Slides_Marp.md`](Day-1-Slides_Marp.md) (English companion)  
**Live Demos:** `DEMO-1` (`Demo1PromptFlowPanel`) · `DEMO-2` (`Demo2AgentPanel`) via [`demo-gcp/`](demo-gcp/README.md)  
**Contact Hours:** `6.5h` (`09:00–17:15`, matching `course.yaml` exact)

---

## Run Sheet

| Time | Block | Module(s) | Chinese Deck Cue | Key Output / Scar |
| :--- | :---: | :---: | :---: | :--- |
| `09:00–10:30` | **`D1-B1`** | `M01` | `S1–S15` | Cloud AI 5-layer stack, 4 exception types, **`SCAR-1`** (`15s` vs. `100s` + shared retry signal) |
| `10:30–10:45` | Break | | | |
| `10:45–12:15` | **`D1-B2`** | `M02` | `S16–S31` | 三问 task test, `### 格律诗作` contract, **`SCAR-2`** (`0.57%` 白居易 fail-open) + **`DEMO-1`** |
| `12:15–13:30` | Lunch | | | |
| `13:30–15:00` | **`D1-B3`** | `M03` | `S32–S40` | Agent 4-loop, chatbot vs. script vs. agent, `intentDetector.ts`, `Antigravity` + **`EP01`** teaser |
| `15:00–15:15` | Break | | | |
| `15:15–17:15` | **`D1-B4`** | `M04` | `S41–S53` | 4-point tool contract, **`SCAR-3`** (`checkPoem()` referee), 4-poet reshuffle + **`DEMO-2`** + wrap |

---

## Coaching Notes by Block

- **`D1-B1` (`M01`, `S1–S15`):** Anchor on `S4` (`Poetry / 声律华章`) immediately — remind learners *"every concept lands on one real line of code."* On `S13` (`SCAR-1`), stress **both** bugs: `15s` default SDK timeout vs. `100s` LLM run **and** reusing one timeout signal across retries.
- **`D1-B2` (`M02`, `S16–S31` + `DEMO-1`):** Pause 2 minutes on **`S17` (三问)** — ask pairs to score one real project from their own company. In **`DEMO-1`** (`http://localhost:8080` or `demo1_rag_compare.py --compare --empty-guard`), run RAG OFF (~`36` groundedness) → RAG ON + Few-shot (`95`) → `simulateEmpty` toggling Bad Fail-Open vs. `EMPTY_RETRIEVAL`.
- **`D1-B3` (`M03`, `S32–S40`):** Highlight **`S35`** (`intentDetector.ts` counts characters `20/28/40/56` with **zero LLM call**). Close `S37` with the 2-minute **`EP01` (Lauren Tan / `@poteto`)** teaser: *"If you want to go fast, go deep first."*
- **`D1-B4` (`M04`, `S41–S53` + `DEMO-2`):** Repeat *"give the model a referee it cannot talk out of its verdict"* on `S44`. Run **`DEMO-2`** (`Demo2AgentPanel` / `demo2_adk_agent.py`) and read the ReAct trace **in troubleshooting order (`S38`)**: intent → tool choice → args → raw return → synthesis. End with the **3 closing mantras (`S52`)**.

