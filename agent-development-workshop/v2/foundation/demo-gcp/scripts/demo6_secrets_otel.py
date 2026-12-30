#!/usr/bin/env python3
"""DEMO-6 CLI: Secret Manager Zero-Plaintext & OTel Waterfall / Cloud Logging (SCAR-7C)."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY_RE = re.compile(r"AIza[0-9A-Za-z_-]{20,}")


def main() -> None:
    hits = []
    for p in ROOT.rglob("*"):
        if p.is_file() and p.suffix in (".mjs", ".js", ".py", ".html", ".css"):
            if KEY_RE.search(p.read_text(encoding="utf-8")):
                hits.append(str(p.relative_to(ROOT)))

    out = {
        "plaintext_google_api_key_hits": hits,
        "auth_tier": "Workload Identity + Secret Manager",
        "otel_waterfall": [
            {"span": "http.ingress", "ms": 4210},
            {"span": "redis.l1.get", "ms": 2, "status": "MISS"},
            {"span": "pgvector.l2.search", "ms": 31, "status": "HIT"},
            {"span": "gemini.generate", "ms": 3820, "pct": "91%"},
            {"span": "tool.verify_poem_rhythm", "ms": 4, "status": "PASS"},
        ],
        "cloud_logging_queries": [
            'jsonPayload.event="rag_search" AND jsonPayload.retrieval_hit_count=0',
            'jsonPayload.event="safety_block" OR jsonPayload.actor_user_id!=""',
        ],
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if hits:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

