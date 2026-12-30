#!/usr/bin/env python3
"""
Validator for Agent Foundation Kit (WOW-AF-201, v2 — Stage 1 of 2).

Enforces single-source kit integrity inspired by courseware-kit-schema-v0.2.md Appendix A:
  1. 12 unique schedule blocks (D1-B1..D3-B4), 14 unique modules (M01..M14), 6 unique demos
     (DEMO-1..DEMO-6), and 7 unique scars (SCAR-1..SCAR-7) mutually consistent (both ways),
     with schedule block times summing cleanly to declared daily & total contact hours.
  2. All 12 blocks, all 14 modules, and all 7 scars are covered across the 20 scored items.
  3. Point total equals exactly 100 excluding spares; uniform points within each item type.
  4. Exactly 20 scored items; type ratio 5:2:3 (10:4:6); spares separated.
  5. Difficulty ratio matches Intermediate (中级) 6:3:1 (12:6:2), strictly int in {1, 2, 3}.
  6. Item hygiene: strict type/difficulty codes, provenance matches block modules, safe answer
     type checks, no leaked type labels, punctuation check, T/F A/B.
  7. Referenced artifacts exist; CommonMark-aware Markdown links & table widths are valid.
  8. Confidentiality guard: zero occurrences of forbidden client strings (CJK-safe) across v2/foundation/.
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

EXPECTED_MODULES = {f"M{i:02d}" for i in range(1, 15)}
EXPECTED_DEMOS = {f"DEMO-{i}" for i in range(1, 7)}
EXPECTED_SCARS = {f"SCAR-{i}" for i in range(1, 8)}
EXPECTED_BLOCK_COUNT = 12
EXPECTED_ITEM_COUNT = 20

__all__ = ["FORBIDDEN_TERMS", "contains_forbidden_term", "parse_block_minutes", "validate"]


def validate(kit_root: Path = KIT_ROOT) -> tuple[list[str], str]:
    failures: list[str] = []

    course = load_yaml(kit_root / "course.yaml")
    bank = load_yaml(kit_root / "assessment" / "foundation_exam_bank.yaml")

    # 1. Schedule blocks, uniqueness & contact-hours arithmetic
    valid_blocks: set[str] = set()
    total_blocks = 0
    block_modules_map: dict[str, set[str]] = {}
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
            raw_mods = b.get("modules")
            if not is_str_list(raw_mods) or not set(raw_mods).issubset(EXPECTED_MODULES):
                failures.append(f"Block {bid} references invalid modules {raw_mods!r}")
                block_modules_map.setdefault(bid, set())
            else:
                block_modules_map.setdefault(bid, set()).update(raw_mods)
            raw_demos = b.get("demos")
            if not is_str_list(raw_demos) or not set(raw_demos).issubset(EXPECTED_DEMOS):
                failures.append(f"Block {bid} references invalid demos {raw_demos!r}")
            raw_scars = b.get("scars")
            if not is_str_list(raw_scars) or not set(raw_scars).issubset(EXPECTED_SCARS):
                failures.append(f"Block {bid} references invalid scars {raw_scars!r}")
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

    # 2. Modules, demos, scars uniqueness & bidirectional integrity in course.yaml
    mod_ids: set[str] = set()
    for m in course.get("modules", []):
        mid = m["id"]
        if mid in mod_ids:
            failures.append(f"Duplicate module ID '{mid}'")
        mod_ids.add(mid)
        if m.get("block_id") not in valid_blocks:
            failures.append(f"Module {mid} references invalid block {m.get('block_id')!r}")
        raw_dids = m.get("demo_ids")
        if not is_str_list(raw_dids) or not set(raw_dids).issubset(EXPECTED_DEMOS):
            failures.append(f"Module {mid} references invalid demo_ids {raw_dids!r}")
        raw_sids = m.get("scar_ids")
        if not is_str_list(raw_sids) or not set(raw_sids).issubset(EXPECTED_SCARS):
            failures.append(f"Module {mid} references invalid scar_ids {raw_sids!r}")
    if mod_ids != EXPECTED_MODULES:
        failures.append(f"Module mismatch: {mod_ids ^ EXPECTED_MODULES}")

    demo_ids: set[str] = set()
    for d in course.get("demos", []):
        did = d["id"]
        if did in demo_ids:
            failures.append(f"Duplicate demo ID '{did}'")
        demo_ids.add(did)
        if d.get("block_id") not in valid_blocks:
            failures.append(f"Demo {did} references invalid block {d.get('block_id')!r}")
        raw_mids = d.get("module_ids")
        if not is_str_list(raw_mids) or not set(raw_mids).issubset(mod_ids):
            failures.append(f"Demo {did} references invalid modules {raw_mids!r}")
    if demo_ids != EXPECTED_DEMOS:
        failures.append(f"Demo mismatch: {demo_ids ^ EXPECTED_DEMOS}")

    scar_ids: set[str] = set()
    for s in course.get("scars", []):
        sid = s["id"]
        if sid in scar_ids:
            failures.append(f"Duplicate scar ID '{sid}'")
        scar_ids.add(sid)
        raw_bids = s.get("block_ids")
        if not is_str_list(raw_bids) or not set(raw_bids).issubset(valid_blocks):
            failures.append(f"Scar {sid} references invalid blocks {raw_bids!r}")
        raw_mids = s.get("module_ids")
        if not is_str_list(raw_mids) or not set(raw_mids).issubset(mod_ids):
            failures.append(f"Scar {sid} references invalid modules {raw_mids!r}")
    if scar_ids != EXPECTED_SCARS:
        failures.append(f"Scar mismatch: {scar_ids ^ EXPECTED_SCARS}")

    # 3. Referenced artifacts exist
    for key, rel in course.get("artifacts", {}).items():
        if not (kit_root / rel).exists():
            failures.append(f"Missing artifact '{key}': {rel}")

    # 4. Exam bank validation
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
    cov_blocks: set[str] = set()
    cov_modules: set[str] = set()
    cov_scars: set[str] = set()

    for it in items:
        t = it.get("type")
        if is_valid_type_code(t):
            by_type[t].append(it)
        diff = it.get("difficulty")
        if is_valid_difficulty(diff):
            by_diff[diff] += 1
        cov_blocks.add(it.get("taught_in_block"))
        cov_modules.add(it.get("module_id"))
        if it.get("scar_id"):
            cov_scars.add(it["scar_id"])

    for t, group in by_type.items():
        pts = {g["points"] for g in group}
        if len(pts) > 1:
            failures.append(f"Non-uniform point values within type {t}: {pts}")

    if (len(by_type[0]), len(by_type[1]), len(by_type[2])) != (10, 4, 6):
        failures.append(
            f"20-item bank must follow 10:4:6 (5:2:3), got "
            f"{(len(by_type[0]), len(by_type[1]), len(by_type[2]))}"
        )
    if (by_diff[1], by_diff[2], by_diff[3]) != (12, 6, 2):
        failures.append(
            f"Intermediate 20-item bank must follow 12:6:2 (6:3:1) difficulty, got {by_diff}"
        )

    if cov_blocks != valid_blocks:
        failures.append(f"Uncovered blocks in items: {sorted(valid_blocks - cov_blocks)}")
    if cov_modules != EXPECTED_MODULES:
        failures.append(f"Uncovered modules in items: {sorted(EXPECTED_MODULES - cov_modules)}")
    if cov_scars != EXPECTED_SCARS:
        failures.append(f"Uncovered scars in items: {sorted(EXPECTED_SCARS - cov_scars)}")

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
        mod_id = it.get("module_id")
        if block_id not in valid_blocks:
            failures.append(f"{iid}: invalid taught_in_block '{block_id}'")
        if mod_id not in EXPECTED_MODULES:
            failures.append(f"{iid}: invalid module_id '{mod_id}'")
        elif block_id in valid_blocks and mod_id not in block_modules_map.get(block_id, set()):
            failures.append(f"{iid}: module_id '{mod_id}' is not taught in block '{block_id}'")
        if it.get("scar_id") is not None and it["scar_id"] not in EXPECTED_SCARS:
            failures.append(f"{iid}: invalid scar_id '{it['scar_id']}'")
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
            if t == 1 and not is_valid_multi_answer(ans, opts, allow_concat_str=False):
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

    # 5. Markdown links, table widths & confidentiality guard
    for path in sorted(kit_root.rglob("*")):
        if not path.is_file() or path.suffix not in (".md", ".yaml", ".yml", ".py"):
            continue
        text = path.read_text(encoding="utf-8")
        skip_decl = path.name in ("validate_foundation.py", "harness_lib.py")
        for term in scan_confidential_terms(text, skip_declaration=skip_decl):
            failures.append(f"Confidential term '{term}' found in {path.relative_to(kit_root)}")

        if path.suffix == ".md":
            failures.extend(scan_markdown_links_and_tables(path, path.name))

    summary = (
        f"VALIDATION PASSED: {len(valid_blocks)}/12 blocks | {len(mod_ids)}/14 modules | "
        f"{len(demo_ids)}/6 demos | {len(scar_ids)}/7 scars | "
        f"{total_sched_minutes / 60:.2f}h schedule exact | "
        f"{len(items)} items ({total_pts} pts, 5:2:3 types, 6:3:1 Intermediate difficulty) + "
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
