#!/usr/bin/env python3
"""
Validator for Agentic Architect & Harness Engineering Kit (WOW-AA-301, v2 — Stage 2 of 2).

Enforces single-source kit integrity inspired by courseware-kit-schema-v0.2.md Appendix A
plus 100% traceability against Google Cloud's Professional Agentic Architect Exam Guide:
  1. All 11 official exam sections (1.1..5.2) are mapped bidirectionally in course.yaml AND tested.
  2. All 28 official in-scope Google Cloud tools are covered in course.yaml blocks.
  3. Schedule block times sum cleanly to declared daily (6.5h) & total (19.5h) contact hours.
  4. Point total equals exactly 100 excluding spares; uniform points within each item type.
  5. Exactly 20 scored items; type ratio matches 5:2:3 (10 Single : 4 Multi : 6 T/F); spares separated.
  6. Difficulty ratio matches Advanced (高级) 6:2:2 (12 Easy : 4 Medium : 4 Hard), strictly in {1, 2, 3}.
  7. Item hygiene: safe answer type checks (multi accepts list or concatenated letters like 'AC'),
     no leaked type labels, punctuation check, T/F A/B.
  8. Referenced artifacts exist; CommonMark-aware Markdown links & table widths are valid.
  9. Confidentiality guard: zero occurrences of forbidden client strings (CJK-safe) across v2/architect/.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = KIT_ROOT.parents[2]
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from harness_lib import (  # noqa: E402
    FORBIDDEN_TERMS,
    contains_forbidden_term,
    load_yaml,
    parse_block_minutes,
    scan_confidential_terms,
    scan_markdown_links_and_tables,
)

EXPECTED_EXAM_SECTIONS = {
    "1.1", "1.2",
    "2.1", "2.2",
    "3.1", "3.2", "3.3",
    "4.1", "4.2",
    "5.1", "5.2",
}
EXPECTED_TOOL_COUNT = 28
EXPECTED_ITEM_COUNT = 20

__all__ = ["FORBIDDEN_TERMS", "contains_forbidden_term", "parse_block_minutes", "validate"]


def _is_valid_multi_answer(ans: object, opts: dict) -> bool:
    if isinstance(ans, str):
        chars = list(ans.strip())
        return len(chars) >= 2 and len(set(chars)) == len(chars) and set(chars).issubset(opts)
    if isinstance(ans, list):
        return (
            len(ans) >= 2
            and len(set(ans)) == len(ans)
            and all(isinstance(a, str) for a in ans)
            and set(ans).issubset(opts)
        )
    return False


def validate(kit_root: Path = KIT_ROOT) -> tuple[list[str], str]:
    failures: list[str] = []

    course = load_yaml(kit_root / "course.yaml")
    bank = load_yaml(kit_root / "assessment" / "exam_blueprint_and_sample_bank.yaml")

    # 1. Schedule blocks, contact-hours arithmetic & block exam_sections
    valid_blocks: set[str] = set()
    block_sections_map: dict[str, set[str]] = {}
    total_sched_minutes = 0
    for day_name, day_cfg in course["schedule"].items():
        day_minutes = 0
        for b in day_cfg["blocks"]:
            bid = b["id"]
            valid_blocks.add(bid)
            mins = parse_block_minutes(str(b.get("time", "")))
            if mins is None:
                failures.append(f"Block {bid} has invalid time range '{b.get('time')}'")
            else:
                day_minutes += mins
            secs = set(b.get("exam_sections", []))
            if not secs or not secs.issubset(EXPECTED_EXAM_SECTIONS):
                failures.append(f"Block {bid} has invalid exam_sections {b.get('exam_sections')}")
            block_sections_map[bid] = secs
        declared_day_mins = round(float(day_cfg.get("contact_hours", 0)) * 60)
        if day_minutes != declared_day_mins:
            failures.append(
                f"{day_name} block sum ({day_minutes} min) != declared contact_hours ({declared_day_mins} min)"
            )
        total_sched_minutes += day_minutes

    declared_total_mins = round(float(course.get("format", {}).get("contact_hours", 0)) * 60)
    if total_sched_minutes != declared_total_mins:
        failures.append(
            f"Total schedule sum ({total_sched_minutes} min) != format.contact_hours ({declared_total_mins} min)"
        )

    # 2. Bidirectional exam section coverage in course.yaml
    mapped_sections = {e["section"] for e in course["exam_alignment"]}
    if mapped_sections != EXPECTED_EXAM_SECTIONS:
        failures.append(f"Exam section mismatch in course.yaml: {mapped_sections ^ EXPECTED_EXAM_SECTIONS}")
    for entry in course["exam_alignment"]:
        sec = entry["section"]
        for b_id in entry["taught_in_blocks"]:
            if b_id not in valid_blocks:
                failures.append(f"Invalid block '{b_id}' in exam_alignment {sec}")
            elif sec not in block_sections_map.get(b_id, set()):
                failures.append(
                    f"exam_alignment {sec} lists block '{b_id}', which does not list '{sec}' in exam_sections"
                )
    for b_id, secs in block_sections_map.items():
        for sec in secs:
            matching = [e for e in course["exam_alignment"] if e["section"] == sec]
            if not matching or b_id not in matching[0]["taught_in_blocks"]:
                failures.append(
                    f"Block '{b_id}' lists exam_section '{sec}', missing from exam_alignment.taught_in_blocks"
                )

    # 3. All 28 tools covered
    tools = course.get("in_scope_tools_coverage", [])
    if len(tools) != EXPECTED_TOOL_COUNT:
        failures.append(f"Expected {EXPECTED_TOOL_COUNT} in-scope tools, found {len(tools)}")
    for t in tools:
        if not t.get("blocks") or not set(t["blocks"]).issubset(valid_blocks):
            failures.append(f"Tool '{t.get('tool')}' has invalid block mapping: {t.get('blocks')}")

    # 4. Referenced artifacts exist
    for key, rel in course.get("artifacts", {}).items():
        if not (kit_root / rel).exists():
            failures.append(f"Missing artifact '{key}': {rel}")

    # 5. Validate exam bank (v0.2 Appendix A rules)
    items = bank.get("items", [])
    spares = bank.get("spares", [])
    if not spares:
        failures.append("Spares list must be non-empty and separated from items")

    if len(items) != EXPECTED_ITEM_COUNT:
        failures.append(f"Expected exactly {EXPECTED_ITEM_COUNT} scored items, got {len(items)}")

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
        diff = it.get("difficulty")
        if diff not in (1, 2, 3):
            failures.append(f"{it['id']}: invalid difficulty '{diff}' (must be 1, 2, or 3)")
        else:
            by_diff[diff] += 1
        tested_sections.add(it["exam_section"])

    for t, group in by_type.items():
        pts = {g["points"] for g in group}
        if len(pts) > 1:
            failures.append(f"Non-uniform point values within type {t}: {pts}")

    if (len(by_type[0]), len(by_type[1]), len(by_type[2])) != (10, 4, 6):
        failures.append(
            f"20-item bank must follow 10:4:6 (5:2:3), got "
            f"{(len(by_type[0]), len(by_type[1]), len(by_type[2]))}"
        )
    if (by_diff[1], by_diff[2], by_diff[3]) != (12, 4, 4):
        failures.append(
            f"Advanced 20-item bank must follow 12:4:4 (6:2:2) difficulty, got {by_diff}"
        )

    if tested_sections != EXPECTED_EXAM_SECTIONS:
        failures.append(f"Untested exam sections in items: {sorted(EXPECTED_EXAM_SECTIONS - tested_sections)}")

    # Item-level hygiene across items + spares
    for it in items + spares:
        iid = it["id"]
        if it.get("difficulty") not in (1, 2, 3):
            failures.append(f"{iid}: invalid difficulty '{it.get('difficulty')}' (must be 1, 2, or 3)")
        if it["taught_in_block"] not in valid_blocks:
            failures.append(f"{iid}: invalid taught_in_block '{it['taught_in_block']}'")
        if it["exam_section"] not in EXPECTED_EXAM_SECTIONS:
            failures.append(f"{iid}: invalid exam_section '{it['exam_section']}'")
        stem = it["stem"].strip()
        if re.search(r"\[(single|multi|true/false)|（单选|（多选|（判断", stem, re.IGNORECASE):
            failures.append(f"{iid}: type label leaked into stem")
        opts = it.get("options", {})
        ans = it.get("answer")
        if it["type"] in (0, 1):
            if not stem.endswith(("?", "？")):
                failures.append(f"{iid}: single/multi stem must end with '?'")
            if it["type"] == 0 and (not isinstance(ans, str) or ans not in opts):
                failures.append(f"{iid}: single answer '{ans}' must be a valid option string")
            if it["type"] == 1 and not _is_valid_multi_answer(ans, opts):
                failures.append(f"{iid}: multi answer '{ans}' invalid")
        elif it["type"] == 2:
            if not stem.endswith((".", "。")):
                failures.append(f"{iid}: T/F stem must end with '.'")
            if (
                set(opts.keys()) != {"A", "B"}
                or opts.get("A") not in ("True", "正确")
                or opts.get("B") not in ("False", "错误")
            ):
                failures.append(f"{iid}: T/F options must be A=True/正确, B=False/错误")
            if not isinstance(ans, str) or ans not in ("A", "B"):
                failures.append(f"{iid}: T/F answer '{ans}' must be 'A' or 'B'")

    # 6. Markdown links, table widths & confidentiality guard
    for path in sorted(kit_root.rglob("*")):
        if not path.is_file() or path.suffix not in (".md", ".yaml", ".yml", ".py"):
            continue
        text = path.read_text(encoding="utf-8")
        skip_decl = path.name in ("validate_kit.py", "harness_lib.py")
        for term in scan_confidential_terms(text, skip_declaration=skip_decl):
            failures.append(f"Confidential term '{term}' found in {path.relative_to(kit_root)}")

        if path.suffix == ".md":
            failures.extend(scan_markdown_links_and_tables(path, path.name))

    summary = (
        f"VALIDATION PASSED: {len(mapped_sections)}/11 exam sections | "
        f"{len(tools)}/28 GCP tools | {total_sched_minutes / 60:.2f}h schedule exact | "
        f"{len(items)} items ({total_pts} pts, 5:2:3 types, 6:2:2 difficulty) + "
        f"{len(spares)} spares | zero confidential hits | all links & tables clean."
    )
    return failures, summary


def main() -> int:
    failures, summary = validate(KIT_ROOT)
    if failures:
        print("VALIDATION FAILED:")
        for f in failures:
            print(f"  - {f}")
        return 1
    print(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
