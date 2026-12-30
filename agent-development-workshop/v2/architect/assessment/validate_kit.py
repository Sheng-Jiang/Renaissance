#!/usr/bin/env python3
"""
Validator for Agentic Architect & Harness Engineering Kit (WOW-AA-301, v2 — Stage 2 of 2).

Enforces single-source kit integrity inspired by courseware-kit-schema-v0.2.md Appendix A
plus 100% traceability against Google Cloud's Professional Agentic Architect Exam Guide:
  1. All 11 official exam sections (1.1..5.2) are mapped bidirectionally (no duplicates) AND tested.
  2. All 28 official in-scope Google Cloud tools are covered in course.yaml blocks.
  3. 12 unique schedule blocks whose times sum cleanly to declared daily (6.5h) & total (19.5h) hours.
  4. Point total equals exactly 100 excluding spares; uniform points within each item type.
  5. Exactly 20 scored items; type ratio 5:2:3 (10:4:6); spares separated.
  6. Difficulty ratio matches Advanced (高级) 6:2:2 (12:4:4), strictly int in {1, 2, 3}.
  7. Item hygiene: strict type/difficulty codes, provenance matches block exam_sections, safe multi
     answer checks (accepts list of strings or concatenated letters like 'AC'), no leaked labels,
     punctuation check, T/F A/B.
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
    is_str_list,
    is_valid_difficulty,
    is_valid_multi_answer,
    is_valid_type_code,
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
EXPECTED_BLOCK_COUNT = 12
EXPECTED_ITEM_COUNT = 20

__all__ = ["FORBIDDEN_TERMS", "contains_forbidden_term", "parse_block_minutes", "validate"]


def validate(kit_root: Path = KIT_ROOT) -> tuple[list[str], str]:
    failures: list[str] = []

    course = load_yaml(kit_root / "course.yaml")
    bank = load_yaml(kit_root / "assessment" / "exam_blueprint_and_sample_bank.yaml")

    # 1. Schedule blocks, uniqueness, contact-hours arithmetic & block exam_sections
    valid_blocks: set[str] = set()
    total_blocks = 0
    block_sections_map: dict[str, set[str]] = {}
    total_sched_minutes = 0
    for day_name, day_cfg in course["schedule"].items():
        day_minutes = 0
        for b in day_cfg["blocks"]:
            bid = b["id"]
            total_blocks += 1
            if bid in valid_blocks:
                failures.append(f"Duplicate schedule block ID '{bid}'")
            else:
                valid_blocks.add(bid)
            mins = parse_block_minutes(str(b.get("time", "")))
            if mins is None:
                failures.append(f"Block {bid} has invalid time range '{b.get('time')}'")
            else:
                day_minutes += mins
            raw_secs = b.get("exam_sections")
            if not is_str_list(raw_secs) or not raw_secs or not set(raw_secs).issubset(EXPECTED_EXAM_SECTIONS):
                failures.append(f"Block {bid} has invalid exam_sections {raw_secs!r}")
                block_sections_map.setdefault(bid, set())
            else:
                block_sections_map.setdefault(bid, set()).update(raw_secs)
        declared_day_mins = round(float(day_cfg.get("contact_hours", 0)) * 60)
        if day_minutes != declared_day_mins:
            failures.append(
                f"{day_name} block sum ({day_minutes} min) != declared contact_hours ({declared_day_mins} min)"
            )
        total_sched_minutes += day_minutes

    if total_blocks != EXPECTED_BLOCK_COUNT:
        failures.append(f"Expected {EXPECTED_BLOCK_COUNT} schedule blocks, found {total_blocks}")

    declared_total_mins = round(float(course.get("format", {}).get("contact_hours", 0)) * 60)
    if total_sched_minutes != declared_total_mins:
        failures.append(
            f"Total schedule sum ({total_sched_minutes} min) != format.contact_hours ({declared_total_mins} min)"
        )

    # 2. Bidirectional exam section coverage in course.yaml (reject duplicate section rows)
    seen_sections: set[str] = set()
    for entry in course["exam_alignment"]:
        sec = entry["section"]
        if sec in seen_sections:
            failures.append(f"Duplicate exam_alignment section '{sec}'")
        seen_sections.add(sec)
        raw_blocks = entry.get("taught_in_blocks")
        if not is_str_list(raw_blocks):
            failures.append(f"Invalid taught_in_blocks in exam_alignment {sec}: {raw_blocks!r}")
            continue
        for b_id in raw_blocks:
            if b_id not in valid_blocks:
                failures.append(f"Invalid block '{b_id}' in exam_alignment {sec}")
            elif sec not in block_sections_map.get(b_id, set()):
                failures.append(
                    f"exam_alignment {sec} lists block '{b_id}', which does not list '{sec}' in exam_sections"
                )
    if seen_sections != EXPECTED_EXAM_SECTIONS:
        failures.append(f"Exam section mismatch in course.yaml: {seen_sections ^ EXPECTED_EXAM_SECTIONS}")
    for b_id, secs in block_sections_map.items():
        for sec in secs:
            matching = [e for e in course["exam_alignment"] if e["section"] == sec]
            if not matching or not any(
                is_str_list(e.get("taught_in_blocks")) and b_id in e["taught_in_blocks"]
                for e in matching
            ):
                failures.append(
                    f"Block '{b_id}' lists exam_section '{sec}', missing from exam_alignment.taught_in_blocks"
                )

    # 3. All 28 tools covered
    tools = course.get("in_scope_tools_coverage", [])
    if len(tools) != EXPECTED_TOOL_COUNT:
        failures.append(f"Expected {EXPECTED_TOOL_COUNT} in-scope tools, found {len(tools)}")
    for t in tools:
        raw_blocks = t.get("blocks")
        if not is_str_list(raw_blocks) or not raw_blocks or not set(raw_blocks).issubset(valid_blocks):
            failures.append(f"Tool '{t.get('tool')}' has invalid block mapping: {raw_blocks!r}")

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
        t = it.get("type")
        if is_valid_type_code(t):
            by_type[t].append(it)
        diff = it.get("difficulty")
        if is_valid_difficulty(diff):
            by_diff[diff] += 1
        tested_sections.add(it.get("exam_section"))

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

    # Item-level hygiene across items + spares (single pass — zero duplicate messages)
    for it in items + spares:
        iid = it["id"]
        t = it.get("type")
        if not is_valid_type_code(t):
            failures.append(f"{iid}: invalid type {t!r} (must be int 0, 1, or 2)")
        diff = it.get("difficulty")
        if not is_valid_difficulty(diff):
            failures.append(f"{iid}: invalid difficulty '{diff}' (must be 1, 2, or 3)")
        block_id = it.get("taught_in_block")
        exam_sec = it.get("exam_section")
        if block_id not in valid_blocks:
            failures.append(f"{iid}: invalid taught_in_block '{block_id}'")
        if exam_sec not in EXPECTED_EXAM_SECTIONS:
            failures.append(f"{iid}: invalid exam_section '{exam_sec}'")
        elif block_id in valid_blocks and exam_sec not in block_sections_map.get(block_id, set()):
            failures.append(f"{iid}: exam_section '{exam_sec}' is not taught in block '{block_id}'")
        stem = str(it.get("stem", "")).strip()
        if re.search(r"\[(single|multi|true/false)|（单选|（多选|（判断", stem, re.IGNORECASE):
            failures.append(f"{iid}: type label leaked into stem")
        opts = it.get("options", {})
        ans = it.get("answer")
        if t in (0, 1):
            if not stem.endswith(("?", "？")):
                failures.append(f"{iid}: single/multi stem must end with '?'")
            if t == 0 and (not isinstance(ans, str) or ans not in opts):
                failures.append(f"{iid}: single answer '{ans}' must be a valid option string")
            if t == 1 and not is_valid_multi_answer(ans, opts, allow_concat_str=True):
                failures.append(f"{iid}: multi answer '{ans}' invalid")
        elif t == 2:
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
        f"VALIDATION PASSED: {len(seen_sections)}/11 exam sections | "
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
