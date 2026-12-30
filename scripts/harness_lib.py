#!/usr/bin/env python3
"""
Single-source shared primitives for the Renaissance deterministic verification harness.

Imported by:
  - scripts/check_repo.py
  - agent-development-workshop/v2/foundation/assessment/validate_foundation.py
  - agent-development-workshop/v2/architect/assessment/validate_kit.py
  - scripts/test_harness.py
"""

from __future__ import annotations

import json
import re
import subprocess
import urllib.parse
from pathlib import Path

FORBIDDEN_TERMS: tuple[str, ...] = (
    "Umicore",
    "CAT-X",
    "Sika",
    "Peterson",
    "LaCl3",
    "NMC",
    "一诺",
    "桑园",
)

_FENCE_OPEN_RE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
_YAML_KV_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*\s*:\s*.*$")
_MARP_TRUE_RE = re.compile(r"^marp\s*:\s*true\s*$", re.IGNORECASE)
_TIME_RANGE_RE = re.compile(r"^(\d{2}):(\d{2})-(\d{2}):(\d{2})$")
_FORBIDDEN_DECL_RE = re.compile(
    r"^\s*FORBIDDEN_TERMS(?:\s*:\s*[^=]+)?\s*=\s*\(.*?\)",
    re.MULTILINE | re.DOTALL,
)


def is_str_list(val: object) -> bool:
    """Return True if val is a list containing only strings."""
    return isinstance(val, list) and all(isinstance(x, str) for x in val)


def is_valid_type_code(val: object) -> bool:
    """Return True strictly for integer item type codes 0, 1, or 2 (rejects bool/str)."""
    return type(val) is int and val in (0, 1, 2)


def is_valid_difficulty(val: object) -> bool:
    """Return True strictly for integer difficulty codes 1, 2, or 3 (rejects bool/str)."""
    return type(val) is int and val in (1, 2, 3)


def is_valid_multi_answer(
    ans: object, opts: dict, *, allow_concat_str: bool = False
) -> bool:
    """Validate multi-select answer safely without raising TypeError on unhashable items."""
    if allow_concat_str and isinstance(ans, str):
        chars = list(ans.strip())
        return len(chars) >= 2 and len(set(chars)) == len(chars) and set(chars).issubset(opts)
    if isinstance(ans, list):
        return (
            len(ans) >= 2
            and all(isinstance(a, str) for a in ans)
            and len(set(ans)) == len(ans)
            and set(ans).issubset(opts)
        )
    return False


def contains_forbidden_term(term: str, text: str) -> bool:
    """Return True if term appears in text (ASCII boundaries for ASCII, substring for CJK)."""
    if term.isascii():
        return bool(
            re.search(rf"(?<![A-Za-z0-9_]){re.escape(term)}(?![A-Za-z0-9_])", text, re.IGNORECASE)
        )
    return term in text


def scan_confidential_terms(text: str, *, skip_declaration: bool = False) -> list[str]:
    """Return all forbidden terms found in text."""
    scan_text = _FORBIDDEN_DECL_RE.sub("", text) if skip_declaration else text
    return [term for term in FORBIDDEN_TERMS if contains_forbidden_term(term, scan_text)]


def update_fence_state(
    line: str, state: tuple[str, int] | None
) -> tuple[tuple[str, int] | None, bool]:
    """CommonMark-aware fenced code block state transition.

    Returns (next_state, is_fence_delimiter_line).
    """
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


def strip_frontmatter(text: str) -> tuple[bool, list[str]]:
    """Validate and strip Marp YAML frontmatter.

    Requires line 0 == '---', a closing '---', a non-empty block containing strictly
    key: value mapping lines, and at least one 'marp: true' directive.
    """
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


def parse_block_minutes(time_range: str) -> int | None:
    """Parse 'HH:MM-HH:MM' into positive duration in minutes, or None if invalid."""
    m = _TIME_RANGE_RE.match(time_range.strip())
    if not m:
        return None
    sh, sm, eh, em = (int(x) for x in m.groups())
    if not (0 <= sh <= 23 and 0 <= eh <= 23 and 0 <= sm <= 59 and 0 <= em <= 59):
        return None
    mins = (eh * 60 + em) - (sh * 60 + sm)
    return mins if mins > 0 else None


def find_unescaped_dollar_pair(text: str) -> bool:
    """Detect >= 2 unescaped currency/shell '$' tokens in prose outside code/simple math."""
    scrub = re.sub(r"`[^`]*`", "", text)
    scrub = scrub.replace(r"\$", "")
    scrub = re.sub(r"\$[A-Za-z]\([^$]*\)\$", "", scrub)
    bad_dollars = re.findall(r"(?<!\\)\$(?=\d|\s|[A-Z_][A-Z0-9_]+\b)", scrub)
    return len(bad_dollars) >= 2


def load_yaml(path: Path) -> dict:
    """Load YAML using PyYAML if available, falling back to Ruby stdlib YAML."""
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


def scan_markdown_links_and_tables(md_path: Path, display_name: str | None = None) -> list[str]:
    """Check relative Markdown links and table column counts using CommonMark fence tracking."""
    label = display_name or md_path.name
    issues: list[str] = []
    lines = md_path.read_text(encoding="utf-8").splitlines()
    fence_state: tuple[str, int] | None = None
    tbl: list[str] = []
    for idx, line in enumerate(lines, 1):
        fence_state, is_fence = update_fence_state(line, fence_state)
        if is_fence or fence_state is not None:
            continue
        for m in re.finditer(r"\[[^\]]*\]\(([^)#]+)(?:#[^)]*)?\)", line):
            target = m.group(1)
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            target_path = (
                Path(urllib.parse.unquote(target[7:]))
                if target.startswith("file://")
                else (md_path.parent / target).resolve()
            )
            if not target_path.exists():
                issues.append(f"Broken link {label}:{idx} -> {target}")
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            tbl.append(s)
        elif tbl:
            cols = {len(r.strip("|").split("|")) for r in tbl}
            if len(cols) > 1:
                issues.append(f"Table column mismatch {label} near line {idx}: {cols}")
            tbl = []
    if tbl:
        cols = {len(r.strip("|").split("|")) for r in tbl}
        if len(cols) > 1:
            issues.append(f"Table column mismatch {label} at EOF: {cols}")
    return issues
