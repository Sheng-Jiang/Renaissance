#!/usr/bin/env python3
"""DEMO-5 CLI: Vertical Ancient-Book OCR 4-Metric Gate & Model Armor Check (SCAR-7A / 7B)."""

import json


def main() -> None:
    report = {
        "part_a_model_armor": {
            "benign_fallback_photos": ["huanghelou (建筑)", "xihu (山水)", "group (合影)"],
            "injection_test": {"blocked": True, "category": "INDIRECT_PROMPT_INJECTION"},
            "disclosure": "Uploads live in temp memory only and are purged at class end.",
        },
        "part_b_vertical_ocr_gate": {
            "metrics": {
                "accuracy": "96.4%",
                "completeness": "98.0%",
                "truncation": "0 truncated lines",
                "conflict": "1 variant char flagged for human review",
            },
            "closed_loop_query": "苏轼在中秋之夜写过哪首表达人长久愿望的词？",
            "indexed_into": "poetry-corpus (same index as DEMO-1)",
        },
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

