# Runnable Google Cloud `DemoHub` (`WOW-AF-201`, `v2`)

Self-contained, zero-`node_modules` port of the **6-panel `Poetry / 声律华章` `DemoHub`** and **6 standalone Python CLI scripts** natively targeting **Google Cloud** with a **Live / Mock Dual-Driver Engine**.

## Quick Start (Local — Works Offline Immediately)

```bash
cd agent-development-workshop/v2/foundation/demo-gcp
node server.mjs
# Open http://localhost:8080  (badge shows "MOCK · SANDBOX" when offline)
```

To enable live Gemini API calls (with explicit per-retry `AbortController` per `SCAR-1`):

```bash
export GEMINI_API_KEY="<your-key>"
export GOOGLE_CLOUD_PROJECT="<your-gcp-project>"
node server.mjs
# Badge automatically switches to "LIVE · GCP"
```

## Deploy to Google Cloud Run

> **Security Note:** Never deploy `--allow-unauthenticated` with a paid `GEMINI_API_KEY` exposed. Use IAM auth (`--no-allow-unauthenticated` + `gcloud run services proxy`) or set `DEMO_ACCESS_TOKEN` for live deployments; reserve public unauthenticated URLs for **`MOCK · SANDBOX`** mode only.

```bash
# 1. Build container image
gcloud builds submit --tag REGION-docker.pkg.dev/PROJECT/wow-af-201/demohub:v2 .

# 2A. LIVE · GCP mode (authenticated, with optional per-tenant rate limit)
gcloud run deploy wow-af-201-demohub \
  --image REGION-docker.pkg.dev/PROJECT/wow-af-201/demohub:v2 \
  --concurrency 80 --min-instances 1 --no-allow-unauthenticated \
  --set-env-vars "MAX_LIVE_CALLS_PER_MIN=10,DEMO_ACCESS_TOKEN=<random-token>"
# Access privately from instructor laptop:
gcloud run services proxy wow-af-201-demohub --port=8080

# 2B. MOCK · SANDBOX classroom mode (zero paid API key)
gcloud run deploy wow-af-201-demohub-mock \
  --image REGION-docker.pkg.dev/PROJECT/wow-af-201/demohub:v2 \
  --concurrency 80 --allow-unauthenticated
```

## Automated Smoke Test

```bash
node test_server.mjs
```

Verifies `/healthz`, fail-closed `/readyz?simulate_missing_table=1` (`SCAR-5A`), Demo 1 RAG `36 → 95` + `EMPTY_RETRIEVAL` (`SCAR-2`), Demo 2 3-tool `ADK` loop + deterministic `verify_poem_rhythm` (`SCAR-3`), Demo 3 `HTTP 202` burst + idempotency + DLQ, Demo 4 L1 `1.8ms` (~76×) + Pre-Filter vs. Post-Filter (`SCAR-6`), Demo 5A `Model Armor` block + Demo 5B OCR **closing the live loop back into Demo 1**, and Demo 6 zero-plaintext / 6-field audit / OTel waterfall.

## 6 Standalone CLI Scripts (`scripts/`)

All 6 scripts run with stdlib Python 3 (zero `pip install` needed for sandbox mode):

- `python3 scripts/demo1_rag_compare.py --compare --empty-guard`
- `python3 scripts/demo2_adk_agent.py`
- `python3 scripts/demo3_async_burst.py` *(optional `--url http://localhost:8080` for live burst)*
- `python3 scripts/demo4_three_tier.py "明月几时有" --author 苏轼 --compare`
- `python3 scripts/demo5_ancient_book.py`
- `python3 scripts/demo6_secrets_otel.py`

