#!/usr/bin/env python3
"""
Validator for Agent Foundation Kit (WOW-AF-201, v2 — Stage 1 of 2).

Enforces single-source kit integrity inspired by courseware-kit-schema-v0.2.md Appendix A:
  1. All 12 schedule blocks (D1-B1..D3-B4), 14 modules (M01..M14), 6 demos (DEMO-1..DEMO-6),
     and 7 production scars (SCAR-1..SCAR-7) in course.yaml are mutually consistent (both ways),
     and schedule block times sum cleanly to declared daily & total contact hours.
  2. All 12 blocks, all 14 modules, and all 7 scars are covered across the 20 scored items.
  3. Point total equals exactly 100 excluding spares; uniform points within each item type.
  4. Type distribution matches 5:2:3 (10 Single : 4 Multi : 6 True/False); spares separated.
  5. Difficulty distribution matches Intermediate (中级) 6:3:1 (12 Easy : 6 Medium : 2 Hard),
     with difficulty strictly in {1, 2, 3}.
  6. Item hygiene: safe answer type checks, no leaked type labels in stems, punctuation check, T/F A/B.
  7. All referenced artifacts exist; all relative Markdown links and table widths are valid.
  8. Confidentiality guard: zero occurrences of forbidden client strings (CJK-safe) across v2/foundation/.

Uses Ruby's stdlib YAML loader via subprocess fallback if PyYAML is absent on system Python.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parent.parent

FORBIDDEN_TERMS = ("Umicore", "CAT-X", "Sika", "Peterson", "LaCl3", "NMC", "一诺", "桑园")
EXPECTED_MODULES = {f"M{i:02d}" for i in range(1, 15)}
EXPECTED_DEMOS = {f"DEMO-{i}" for i in range(1, 7)}
EXPECTED_SCARS = {f"SCAR-{i}" for i in range(1, 8)}
EXPECTED_BLOCK_COUNT = 12
EXPECTED_ITEM_COUNT = 20

_FENCE_OPEN_RE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
_TIME_RANGE_RE = re.compile(r"^(\d{2}):(\d{2})-(\d{2}):(\d{2})$")


def contains_forbidden_term(term: str, text: str) -> bool:
    if term.isascii():
        return bool(
            re.search(rf"(?<![A-Za-z0-9_]){re.escape(term)}(?![A-Za-z0-9_])", text, re.IGNORECASE)
        )
    return term in text


def update_fence_state(line: str, state: tuple[str, int] | None) -> tuple[tuple[str, int] | None, bool]:
    if state is None:
        m = _FENCE_OPEN_RE.match(line)
        if m:
            marker, info = m.group(1), m.group(2)
            if marker[0] == "`" and "`" in info:
                return None, False
            return (marker[0], len(marker)), True
        return None, False
    ch, n = state
    if re.match(rf"^\s*{re.escape(ch)}{{{n},}}\s*$", line):
        return None, True
    return state, False


def parse_block_minutes(time_range: str) -> int | None:
    m = _TIME_RANGE_RE.match(time_range.strip())
    if not m:
        return None
    sh, sm, eh, em = (int(x) for x in m.groups())
    mins = (eh * 60 + em) - (sh * 60 + sm)
    return mins if mins > 0 else None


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

    course = load_yaml(KIT_ROOT / "course.yaml")
    bank = load_yaml(KIT_ROOT / "assessment" / "foundation_exam_bank.yaml")

    # 1. Schedule blocks & contact-hours arithmetic
    valid_blocks: set[str] = set()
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
            if not set(b.get("modules", [])).issubset(EXPECTED_MODULES):
                failures.append(f"Block {bid} references invalid modules {b.get('modules')}")
            if not set(b.get("demos", [])).issubset(EXPECTED_DEMOS):
                failures.append(f"Block {bid} references invalid demos {b.get('demos')}")
            if not set(b.get("scars", [])).issubset(EXPECTED_SCARS):
                failures.append(f"Block {bid} references invalid scars {b.get('scars')}")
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

    if len(valid_blocks) != EXPECTED_BLOCK_COUNT:
        failures.append(f"Expected {EXPECTED_BLOCK_COUNT} schedule blocks, found {len(valid_blocks)}")

    # 2. Modules, demos, scars bidirectional integrity in course.yaml
    mod_ids = {m["id"] for m in course.get("modules", [])}
    if mod_ids != EXPECTED_MODULES:
        failures.append(f"Module mismatch: {mod_ids ^ EXPECTED_MODULES}")
    for m in course.get("modules", []):
        if m["block_id"] not in valid_blocks:
            failures.append(f"Module {m['id']} references invalid block {m['block_id']}")
        if not set(m.get("demo_ids", [])).issubset(EXPECTED_DEMOS):
            failures.append(f"Module {m['id']} references invalid demo_ids {m.get('demo_ids')}")
        if not set(m.get("scar_ids", [])).issubset(EXPECTED_SCARS):
            failures.append(f"Module {m['id']} references invalid scar_ids {m.get('scar_ids')}")

    demo_ids = {d["id"] for d in course.get("demos", [])}
    if demo_ids != EXPECTED_DEMOS:
        failures.append(f"Demo mismatch: {demo_ids ^ EXPECTED_DEMOS}")
    for d in course.get("demos", []):
        if d["block_id"] not in valid_blocks:
            failures.append(f"Demo {d['id']} references invalid block {d['block_id']}")
        if not set(d["module_ids"]).issubset(mod_ids):
            failures.append(f"Demo {d['id']} references invalid modules {d['module_ids']}")

    scar_ids = {s["id"] for s in course.get("scars", [])}
    if scar_ids != EXPECTED_SCARS:
        failures.append(f"Scar mismatch: {scar_ids ^ EXPECTED_SCARS}")
    for s in course.get("scars", []):
        if not set(s["block_ids"]).issubset(valid_blocks):
            failures.append(f"Scar {s['id']} references invalid blocks {s['block_ids']}")
        if not set(s["module_ids"]).issubset(mod_ids):
            failures.append(f"Scar {s['id']} references invalid modules {s['module_ids']}")

    # 3. Referenced artifacts exist
    for key, rel in course.get("artifacts", {}).items():
        if not (KIT_ROOT / rel).exists():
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
        cov_blocks.add(it["taught_in_block"])
        cov_modules.add(it["module_id"])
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

    # Item-level hygiene across items + spares
    for it in items + spares:
        iid = it["id"]
        if it.get("difficulty") not in (1, 2, 3):
            failures.append(f"{iid}: invalid difficulty '{it.get('difficulty')}' (must be 1, 2, or 3)")
        if it["taught_in_block"] not in valid_blocks:
            failures.append(f"{iid}: invalid taught_in_block '{it['taught_in_block']}'")
        if it["module_id"] not in EXPECTED_MODULES:
            failures.append(f"{iid}: invalid module_id '{it['module_id']}'")
        if it.get("scar_id") is not None and it["scar_id"] not in EXPECTED_SCARS:
            failures.append(f"{iid}: invalid scar_id '{it['scar_id']}'")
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
            if it["type"] == 1 and (
                not isinstance(ans, list)
                or len(ans) < 2
                or not all(isinstance(a, str) for a in ans)
                or not set(ans).issubset(opts)
            ):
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

    # 5. Markdown links, table widths & confidentiality guard
    for path in sorted(KIT_ROOT.rglob("*")):
        if not path.is_file() or path.suffix not in (".md", ".yaml", ".yml", ".py"):
            continue
        text = path.read_text(encoding="utf-8")
        # Skip scanning validator's own FORBIDDEN_TERMS declaration line
        scan_text = text
        if path.resolve() == Path(__file__).resolve():
            scan_text = "\n".join(
                ln for ln in text.splitlines() if "FORBIDDEN_TERMS" not in ln
            )
        for term in FORBIDDEN_TERMS:
            if contains_forbidden_term(term, scan_text):
                failures.append(f"Confidential term '{term}' found in {path.relative_to(KIT_ROOT)}")

        if path.suffix != ".md":
            continue
        lines = text.splitlines()
        fence_state: tuple[str, int] | None = None
        block: list[str] = []
        for idx, line in enumerate(lines, 1):
            fence_state, is_fence = update_fence_state(line, fence_state)
            if is_fence or fence_state is not None:
                continue
            for m in re.finditer(r"\[[^\]]*\]\(([^)#]+)(?:#[^)]*)?\)", line):
                target = m.group(1)
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                tpath = (
                    Path(urllib.parse.unquote(target[7:]))
                    if target.startswith("file://")
                    else (path.parent / target).resolve()
                )
                if not tpath.exists():
                    failures.append(f"Broken link {path.name}:{idx} -> {target}")
            s = line.strip()
            if s.startswith("|") and s.endswith("|"):
                block.append(s)
            elif block:
                cols = {len(r.strip("|").split("|")) for r in block}
                if len(cols) > 1:
                    failures.append(f"Table column mismatch in {path.name} near line {idx}: {cols}")
                block = []
        if block:
            cols = {len(r.strip("|").split("|")) for r in block}
            if len(cols) > 1:
                failures.append(f"Table column mismatch in {path.name} at EOF: {cols}")

    if failures:
        print("VALIDATION FAILED:")
        for f in failures:
            print(f"  - {f}")
        return 1

    print(
        f"VALIDATION PASSED: {len(valid_blocks)}/12 blocks | {len(mod_ids)}/14 modules | "
        f"{len(demo_ids)}/6 demos | {len(scar_ids)}/7 scars | "
        f"{total_sched_minutes / 60:.2f}h schedule exact | "
        f"{len(items)} items ({total_pts} pts, 5:2:3 types, 6:3:1 Intermediate difficulty) + "
        f"{len(spares)} spares | zero confidential hits | all links & tables clean."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
