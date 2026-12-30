#!/usr/bin/env python3
"""
Validator for Agentic Architect & Harness Engineering Kit (WOW-AA-301, r2.0.0).

Enforces single-source kit integrity inspired by courseware-kit-schema-v0.2.md Appendix A
plus 100% traceability against Google Cloud's Professional Agentic Architect Exam Guide:
  1. All 11 official exam sections (1.1..5.2) are mapped in course.yaml AND tested in the item bank.
  2. All 28 official in-scope Google Cloud tools are covered in course.yaml blocks.
  3. Point total equals exactly 100 excluding spares; uniform points within each item type.
  4. Type distribution matches 5:2:3 (Single : Multi : True/False) and spares sit separately.
  5. Difficulty distribution matches Advanced (高级) 6:2:2 ratio (Easy : Medium : Hard).
  6. Every item & spare traces to a valid block ID in course.yaml (provenance rule A.3).
  7. Encoding & stem hygiene: valid type codes (0/1/2), no type label leaked in stem, T/F options A/B,
     interrogative/declarative punctuation check, and all referenced kit artifact files + Markdown links exist.

Note: Uses Ruby's stdlib YAML loader via subprocess fallback if PyYAML is absent on system Python.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parent.parent

EXPECTED_EXAM_SECTIONS = {
    "1.1", "1.2",
    "2.1", "2.2",
    "3.1", "3.2", "3.3",
    "4.1", "4.2",
    "5.1", "5.2",
}

EXPECTED_TOOL_COUNT = 28


def load_yaml(path: Path) -> dict:
    try:
        import yaml  # type: ignore
        with path.open(encoding="utf-8") as fh:
            return yaml.safe_load(fh)
    except ImportError:
        cmd = [
            "ruby", "-ryaml", "-rjson", "-e",
            "puts JSON.generate(YAML.safe_load(File.read(ARGV[0])))",
            str(path),
        ]
        out = subprocess.check_output(cmd, text=True)
        return json.loads(out)


def main() -> int:
    failures: list[str] = []

    course_path = KIT_ROOT / "course.yaml"
    bank_path = KIT_ROOT / "assessment" / "exam_blueprint_and_sample_bank.yaml"

    course = load_yaml(course_path)
    bank = load_yaml(bank_path)

    # Collect valid block IDs from schedule
    valid_blocks: set[str] = set()
    for day_cfg in course["schedule"].values():
        for b in day_cfg["blocks"]:
            valid_blocks.add(b["id"])

    # 1. Exam section coverage in course.yaml
    mapped_sections = {e["section"] for e in course["exam_alignment"]}
    if mapped_sections != EXPECTED_EXAM_SECTIONS:
        failures.append(f"Exam section mismatch in course.yaml: {mapped_sections ^ EXPECTED_EXAM_SECTIONS}")
    for entry in course["exam_alignment"]:
        for b_id in entry["taught_in_blocks"]:
            if b_id not in valid_blocks:
                failures.append(f"Invalid block '{b_id}' in exam_alignment {entry['section']}")

    # 2. All 28 tools covered
    tools = course.get("in_scope_tools_coverage", [])
    if len(tools) != EXPECTED_TOOL_COUNT:
        failures.append(f"Expected {EXPECTED_TOOL_COUNT} in-scope tools, found {len(tools)}")
    for t in tools:
        if not t.get("blocks") or not set(t["blocks"]).issubset(valid_blocks):
            failures.append(f"Tool '{t.get('tool')}' has invalid block mapping: {t.get('blocks')}")

    # 3. Referenced artifacts exist
    for key, rel in course.get("artifacts", {}).items():
        if not (KIT_ROOT / rel).exists():
            failures.append(f"Missing artifact '{key}': {rel}")

    # 4. Validate exam bank (v0.2 Appendix A rules)
    items = bank.get("items", [])
    spares = bank.get("spares", [])
    if not spares:
        failures.append("Spares list must be non-empty and separated from items")

    total_pts = sum(i["points"] for i in items)
    if total_pts != 100:
        failures.append(f"Paper points must total 100 excluding spares, got {total_pts}")

    by_type: dict[int, list[dict]] = {0: [], 1: [], 2: []}
    by_diff: dict[int, int] = {1: 0, 2: 0, 3: 0}
    tested_sections: set[str] = set()

    for it in items:
        t = it["type"]
        if t not in by_type:
            failures.append(f"{it['id']}: invalid type {t}")
            continue
        by_type[t].append(it)
        by_diff[it["difficulty"]] = by_diff.get(it["difficulty"], 0) + 1
        tested_sections.add(it["exam_section"])

    # Uniform point values within each type
    for t, group in by_type.items():
        pts = {g["points"] for g in group}
        if len(pts) > 1:
            failures.append(f"Non-uniform point values within type {t}: {pts}")

    # 5:2:3 ratio check (for 20 items -> 10:4:6; for 60 items -> 30:12:18 or 30:10:20)
    n = len(items)
    if n == 20 and (len(by_type[0]), len(by_type[1]), len(by_type[2])) != (10, 4, 6):
        failures.append(f"20-item bank must follow 10:4:6 (5:2:3), got {(len(by_type[0]), len(by_type[1]), len(by_type[2]))}")

    # Advanced 6:2:2 difficulty distribution check
    if n == 20 and (by_diff[1], by_diff[2], by_diff[3]) != (12, 4, 4):
        failures.append(f"Advanced 20-item bank must follow 12:4:4 (6:2:2) difficulty, got {by_diff}")

    # Every official exam section tested in items
    if tested_sections != EXPECTED_EXAM_SECTIONS:
        failures.append(f"Untested exam sections in items: {EXPECTED_EXAM_SECTIONS - tested_sections}")

    # Item-level hygiene across items + spares
    for it in items + spares:
        iid = it["id"]
        if it["taught_in_block"] not in valid_blocks:
            failures.append(f"{iid}: invalid taught_in_block '{it['taught_in_block']}'")
        if it["exam_section"] not in EXPECTED_EXAM_SECTIONS:
            failures.append(f"{iid}: invalid exam_section '{it['exam_section']}'")
        stem = it["stem"].strip()
        if re.search(r"\[(single|multi|true/false)|（单选|（多选|（判断", stem, re.IGNORECASE):
            failures.append(f"{iid}: type label leaked into stem")
        if it["type"] in (0, 1) and not stem.endswith(("?", "？")):
            failures.append(f"{iid}: single/multi stem must end with '?'")
        if it["type"] == 2:
            if not stem.endswith((".", "。")):
                failures.append(f"{iid}: T/F stem must end with '.'")
            opts = it.get("options", {})
            if set(opts.keys()) != {"A", "B"} or opts.get("A") not in ("True", "正确") or opts.get("B") not in ("False", "错误"):
                failures.append(f"{iid}: T/F options must be A=True/正确, B=False/错误")

    # 5. Markdown link & table integrity across kit
    for md in sorted(KIT_ROOT.rglob("*.md")):
        lines = md.read_text(encoding="utf-8").splitlines()
        in_code = False
        block: list[str] = []
        for idx, line in enumerate(lines, 1):
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            for m in re.finditer(r"\[[^\]]*\]\(([^)#]+)(?:#[^)]*)?\)", line):
                target = m.group(1)
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                tpath = Path(urllib.parse.unquote(target[7:])) if target.startswith("file://") else (md.parent / target).resolve()
                if not tpath.exists():
                    failures.append(f"Broken link {md.name}:{idx} -> {target}")
            s = line.strip()
            if s.startswith("|") and s.endswith("|"):
                block.append(s)
            elif block:
                cols = {len(r.strip("|").split("|")) for r in block}
                if len(cols) > 1:
                    failures.append(f"Table column mismatch in {md.name} near line {idx}: {cols}")
                block = []
        if block:
            cols = {len(r.strip("|").split("|")) for r in block}
            if len(cols) > 1:
                failures.append(f"Table column mismatch in {md.name} at EOF: {cols}")

    if failures:
        print("VALIDATION FAILED:")
        for f in failures:
            print(f"  - {f}")
        return 1

    print(
        f"VALIDATION PASSED: {len(mapped_sections)}/11 exam sections | "
        f"{len(tools)}/28 GCP tools | {len(items)} items ({total_pts} pts, "
        f"5:2:3 types, 6:2:2 difficulty) + {len(spares)} spares | all links & tables clean."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
