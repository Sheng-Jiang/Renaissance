#!/usr/bin/env python3
"""
Deterministic repository verification harness for Renaissance (dogfooding the Inverted Trust Pyramid).

Runs in one command (`python3 scripts/check_repo.py`):
  1. Stage 1 validator (`validate_foundation.py`).
  2. Stage 2 validator (`validate_kit.py`).
  3. Faithful Chinese Marp deck check: valid frontmatter, exact slide counts (53 / 46 / 44 = 143),
     and required practitioner stamps (`印`, `真实教训`, `演示`).
  4. Relative Markdown link & table column-width check across README.md, wow-flight-simulator/README.md,
     and all Markdown files under agent-development-workshop/.
  5. Confidentiality guard across agent-development-workshop/v2/ and wow-flight-simulator/ (CJK-safe).
  6. KaTeX unescaped `$` prose lint across agent-development-workshop/v2/**/*.md.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from harness_lib import (  # noqa: E402
    FORBIDDEN_TERMS,
    contains_forbidden_term,
    find_unescaped_dollar_pair,
    scan_confidential_terms,
    scan_markdown_links_and_tables,
    strip_frontmatter,
    update_fence_state,
)

ROOT = SCRIPTS_DIR.parent
EXPECTED_ZH_DECKS = {
    "Day-1-Slides_zh_Marp.md": (53, ("印", "真实教训", "演示 1", "演示 2")),
    "Day-2-Slides_zh_Marp.md": (46, ("印", "真实教训", "演示 3", "演示 4")),
    "Day-3-Slides_zh_Marp.md": (44, ("印", "企业参考案例", "演示 5", "演示 6")),
}

__all__ = [
    "FORBIDDEN_TERMS",
    "contains_forbidden_term",
    "find_unescaped_dollar_pair",
    "strip_frontmatter",
    "update_fence_state",
    "count_marp_slides",
]


def count_marp_slides(path: Path) -> tuple[bool, int, str]:
    text = path.read_text(encoding="utf-8")
    has_fm, body = strip_frontmatter(text)
    if not has_fm:
        return False, 0, text
    fence_state: tuple[str, int] | None = None
    breaks = 0
    for ln in body:
        fence_state, is_fence = update_fence_state(ln, fence_state)
        if is_fence or fence_state is not None:
            continue
        if ln.strip() == "---":
            breaks += 1
    return True, breaks + 1, text


def main() -> int:
    failures: list[str] = []

    # 1 & 2. Run kit validators
    for rel in (
        "agent-development-workshop/v2/foundation/assessment/validate_foundation.py",
        "agent-development-workshop/v2/architect/assessment/validate_kit.py",
    ):
        res = subprocess.run([sys.executable, str(ROOT / rel)], capture_output=True, text=True)
        if res.returncode != 0:
            failures.append(f"{rel} failed:\n{res.stdout}\n{res.stderr}".strip())
        else:
            print(res.stdout.strip())

    # 3. Chinese Marp faithful port checks
    zh_counts: list[str] = []
    zh_total = 0
    zh_dir = ROOT / "agent-development-workshop" / "v2" / "foundation"
    for fname, (expected_n, stamps) in EXPECTED_ZH_DECKS.items():
        p = zh_dir / fname
        if not p.exists():
            failures.append(f"Missing Chinese Marp deck: {fname}")
            continue
        has_fm, count, raw = count_marp_slides(p)
        if not has_fm:
            failures.append(f"{fname}: missing or unclosed Marp YAML frontmatter")
            zh_counts.append(f"{fname}: INVALID")
            continue
        if count != expected_n:
            failures.append(f"{fname}: expected {expected_n} slides, got {count}")
        for st in stamps:
            if st not in raw:
                failures.append(f"{fname}: missing required stamp '{st}'")
        zh_counts.append(f"{fname}: {count}")
        zh_total += count
    print(f"ZH MARP DECKS: {' | '.join(zh_counts)} | Total: {zh_total} slides")

    # 4. Relative Markdown links & table widths
    md_targets = [
        ROOT / "README.md",
        ROOT / "wow-flight-simulator" / "README.md",
        *sorted((ROOT / "agent-development-workshop").rglob("*.md")),
    ]
    for md in md_targets:
        failures.extend(scan_markdown_links_and_tables(md, str(md.relative_to(ROOT))))

    # 5. Confidentiality guard across v2/ and wow-flight-simulator/
    conf_roots = [ROOT / "agent-development-workshop" / "v2", ROOT / "wow-flight-simulator"]
    conf_hits = 0
    for base in conf_roots:
        for path in sorted(base.rglob("*")):
            if not path.is_file() or path.suffix not in (".md", ".yaml", ".yml", ".py"):
                continue
            text = path.read_text(encoding="utf-8")
            skip_decl = path.name in ("harness_lib.py", "validate_foundation.py", "validate_kit.py", "check_repo.py")
            for term in scan_confidential_terms(text, skip_declaration=skip_decl):
                failures.append(f"Confidential term '{term}' in {path.relative_to(ROOT)}")
                conf_hits += 1

    # 6. KaTeX unescaped `$` prose lint across v2/**/*.md
    katex_issues = 0
    v2_root = ROOT / "agent-development-workshop" / "v2"
    for md in sorted(v2_root.rglob("*.md")):
        fence_state: tuple[str, int] | None = None
        para: list[tuple[int, str]] = []
        for idx, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            fence_state, is_fence = update_fence_state(line, fence_state)
            if is_fence or fence_state is not None:
                continue
            if not line.strip() or line.strip() == "---":
                if para and find_unescaped_dollar_pair(" ".join(p for _, p in para)):
                    failures.append(
                        f"Possible unescaped '$' KaTeX pair in {md.relative_to(ROOT)}:{para[0][0]}"
                    )
                    katex_issues += 1
                para = []
                continue
            para.append((idx, line))
        if para and find_unescaped_dollar_pair(" ".join(p for _, p in para)):
            failures.append(
                f"Possible unescaped '$' KaTeX pair in {md.relative_to(ROOT)}:{para[0][0]}"
            )
            katex_issues += 1

    print(
        f"LINK/TABLE CHECK: {len(md_targets)} markdown files scanned | "
        f"Confidential hits: {conf_hits} | KaTeX '$' issues: {katex_issues}"
    )

    if failures:
        print("\nREPO CHECK FAILED:")
        for f in failures:
            print(f"  - {f}")
        return 1

    print("\nREPO CHECK PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
