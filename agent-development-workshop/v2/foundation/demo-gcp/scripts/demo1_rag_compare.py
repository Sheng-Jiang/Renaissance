#!/usr/bin/env python3
"""DEMO-1 CLI: Workflow Builder + RAG On/Off & Empty-Retrieval Guard (SCAR-2)."""

import argparse
import json


def run(compare: bool, empty_guard: bool) -> None:
    query = "中秋怀人，皓月当空"
    off = {
        "mode": "RAG_OFF",
        "groundedness": 36,
        "metric_compliance": 72,
        "sources": [],
        "answer": "今夜月色皎洁，令人想起远方亲友。（无真实典故支撑）",
    }
    on = {
        "mode": "RAG_ON + Few-shot (Agent Search)",
        "groundedness": 95,
        "metric_compliance": 100,
        "sources": ["《水调歌头·明月几时有》（苏轼）", "《望月怀远》（张九龄）"],
        "answer": "明月几时有？把酒问青天。但愿人长久，千里共婵娟。",
    }
    print(f"Query: {query}")
    if compare:
        print("\n[CONTROL — RAG OFF]")
        print(json.dumps(off, ensure_ascii=False, indent=2))
    print("\n[EXPERIMENT — RAG ON]")
    print(json.dumps(on, ensure_ascii=False, indent=2))
    if empty_guard:
        print("\n[SCAR-2 — EMPTY RETRIEVAL GUARD]")
        print(json.dumps({
            "status": "EMPTY_RETRIEVAL",
            "retrieval_hit_count": 0,
            "action": "Block silent fail-open; log structured alert event.",
        }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--compare", action="store_true")
    p.add_argument("--empty-guard", action="store_true")
    args = p.parse_args()
    run(args.compare, args.empty_guard)

