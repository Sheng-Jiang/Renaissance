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

import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORBIDDEN_TERMS = ("Umicore", "CAT-X", "Sika", "Peterson", "LaCl3", "NMC", "一诺", "桑园")
EXPECTED_ZH_DECKS = {
    "Day-1-Slides_zh_Marp.md": (53, ("印", "真实教训", "演示 1", "演示 2")),
    "Day-2-Slides_zh_Marp.md": (46, ("印", "真实教训", "演示 3", "演示 4")),
    "Day-3-Slides_zh_Marp.md": (44, ("印", "企业参考案例", "演示 5", "演示 6")),
}

_FENCE_OPEN_RE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")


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
            # CommonMark: backtick fence info strings may not contain backticks
            if marker[0] == "`" and "`" in info:
                return None, False
            return (marker[0], len(marker)), True
        return None, False
    ch, n = state
    if re.match(rf"^\s*{re.escape(ch)}{{{n},}}\s*$", line):
        return None, True
    return state, False


_YAML_KV_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*\s*:\s*.*$")
_MARP_TRUE_RE = re.compile(r"^marp\s*:\s*true\s*$", re.IGNORECASE)


def strip_frontmatter(text: str) -> tuple[bool, list[str]]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return False, lines
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            fm_nonempty = [ln.strip() for ln in lines[1:idx] if ln.strip()]
            if not fm_nonempty:
                return False, lines
            if not all(_YAML_KV_RE.match(ln) for ln in fm_nonempty):
                return False, lines
            if not any(_MARP_TRUE_RE.match(ln) for ln in fm_nonempty):
                return False, lines
            return True, lines[idx + 1 :]
    return False, lines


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


def find_unescaped_dollar_pair(text: str) -> bool:
    # Ignore inline code spans, escaped \$, and valid simple inline math like $O(N^2)$
    scrub = re.sub(r"`[^`]*`", "", text)
    scrub = scrub.replace(r"\$", "")
    scrub = re.sub(r"\$[A-Za-z]\([^$]*\)\$", "", scrub)
    bad_dollars = re.findall(r"(?<!\\)\$(?=\d|\s|[A-Z_][A-Z0-9_]+\b)", scrub)
    return len(bad_dollars) >= 2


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
        lines = md.read_text(encoding="utf-8").splitlines()
        fence_state: tuple[str, int] | None = None
        tbl: list[str] = []
        for idx, line in enumerate(lines, 1):
            fence_state, is_fence = update_fence_state(line, fence_state)
            if is_fence or fence_state is not None:
                continue
            for m in re.finditer(r"\[[^\]]*\]\(([^)#]+)(?:#[^)]*)?\)", line):
                t = m.group(1)
                if t.startswith(("http://", "https://", "mailto:")):
                    continue
                target_path = (
                    Path(urllib.parse.unquote(t[7:]))
                    if t.startswith("file://")
                    else (md.parent / t).resolve()
                )
                if not target_path.exists():
                    failures.append(f"Broken link {md.relative_to(ROOT)}:{idx} -> {t}")
            s = line.strip()
            if s.startswith("|") and s.endswith("|"):
                tbl.append(s)
            elif tbl:
                cols = {len(r.strip("|").split("|")) for r in tbl}
                if len(cols) > 1:
                    failures.append(f"Table column mismatch {md.relative_to(ROOT)} near line {idx}: {cols}")
                tbl = []
        if tbl:
            cols = {len(r.strip("|").split("|")) for r in tbl}
            if len(cols) > 1:
                failures.append(f"Table column mismatch {md.relative_to(ROOT)} at EOF: {cols}")

    # 5. Confidentiality guard across v2/ and wow-flight-simulator/
    conf_roots = [ROOT / "agent-development-workshop" / "v2", ROOT / "wow-flight-simulator"]
    conf_hits = 0
    for base in conf_roots:
        for path in sorted(base.rglob("*")):
            if not path.is_file() or path.suffix not in (".md", ".yaml", ".yml", ".py"):
                continue
            text = path.read_text(encoding="utf-8")
            if path.name in ("validate_foundation.py", "check_repo.py"):
                text = "\n".join(ln for ln in text.splitlines() if "FORBIDDEN_TERMS" not in ln)
            for term in FORBIDDEN_TERMS:
                if contains_forbidden_term(term, text):
                    failures.append(f"Confidential term '{term}' in {path.relative_to(ROOT)}")
                    conf_hits += 1

    # 6. KaTeX unescaped `$` prose lint across v2/**/*.md
    katex_issues = 0
    v2_root = ROOT / "agent-development-workshop" / "v2"
    for md in sorted(v2_root.rglob("*.md")):
        fence_state = None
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
