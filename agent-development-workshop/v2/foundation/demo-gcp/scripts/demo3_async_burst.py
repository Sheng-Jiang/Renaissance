#!/usr/bin/env python3
"""DEMO-3 CLI: 5-Request HTTP 202 Async Spike + Idempotency + DLQ (SCAR-4 / SCAR-5A)."""

import argparse
import json
import time
import urllib.request


def run_local_sim() -> None:
    keys = ["k1", "k2", "k3", "k4", "k4"]
    seen: dict[str, str] = {}
    out = []
    for idx, key in enumerate(keys, 1):
        dedup = key in seen
        jid = seen.get(key, f"job-sim-{idx:03d}")
        seen.setdefault(key, jid)
        out.append({"req": idx, "http_status": 202, "job_id": jid, "idempotency_key": key, "deduplicated": dedup})
    print("=== DEMO-3 · Simulated 5-Request HTTP 202 Burst ===")
    print(json.dumps({"results": out, "dlq_demo": {"poison_job": "job-poison-001", "status": "DLQ"}}, ensure_ascii=False, indent=2))


def run_live(base_url: str) -> None:
    run_id = int(time.time() * 1000)
    keys = [f"cli-{run_id}-1", f"cli-{run_id}-2", f"cli-{run_id}-3", f"cli-{run_id}-4", f"cli-{run_id}-4"]
    out = []
    for idx, key in enumerate(keys, 1):
        payload = json.dumps({"prompt": f"CLI 并发任务 #{idx}", "idempotency_key": key}).encode("utf-8")
        req = urllib.request.Request(f"{base_url}/api/demo3/submit", data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            out.append({"req": idx, "http_status": resp.status, "body": json.loads(resp.read().decode("utf-8"))})
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--url", help="Optional running DemoHub base URL (e.g. http://localhost:8080)")
    args = p.parse_args()
    run_live(args.url.rstrip("/")) if args.url else run_local_sim()

