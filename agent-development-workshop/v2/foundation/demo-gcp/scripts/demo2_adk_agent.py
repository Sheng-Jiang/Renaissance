#!/usr/bin/env python3
"""DEMO-2 CLI: ADK 3-Tool Agent & Deterministic verify_poem_rhythm Referee (SCAR-3)."""

import json


def main() -> None:
    trace = [
        {
            "step": 1,
            "thought": "Need Su Shi mid-autumn corpus -> call search_ancient_poetry",
            "action": "search_ancient_poetry('中秋 明月 苏轼')",
            "observation": {"title": "水调歌头·明月几时有", "author": "苏轼"},
        },
        {
            "step": 2,
            "thought": "Verify Round 1 draft via pure-function deterministic referee",
            "action": "verify_poem_rhythm(draft_round_1)",
            "observation": {"isValid": False, "errors": ["第2句 孤平"]},
        },
        {
            "step": 3,
            "thought": "Targeted rewrite (Round 2 / max 3) -> re-run referee",
            "action": "verify_poem_rhythm(draft_round_2)",
            "observation": {"isValid": True, "score": 100, "errors": []},
        },
        {
            "step": 4,
            "thought": "Check runtime dependencies via get_system_health",
            "action": "get_system_health()",
            "observation": {
                "cloud_run": "healthy",
                "cloud_tasks_queue_depth": 0,
                "memorystore_redis": "healthy",
                "cloud_sql_pgvector": "healthy",
            },
        },
    ]
    print("=== DEMO-2 · ADK 3-Tool ReAct Trace (max_rounds=3) ===")
    print(json.dumps(trace, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

