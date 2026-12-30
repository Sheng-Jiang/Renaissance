#!/usr/bin/env python3
"""
Unit & mutation tests for the Renaissance deterministic verification harness.

Run with:
    python3 -m unittest discover -s scripts -p "test_*.py" -v
"""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS_DIR.parent
FOUNDATION_ASSESS = REPO_ROOT / "agent-development-workshop" / "v2" / "foundation" / "assessment"
ARCHITECT_ASSESS = REPO_ROOT / "agent-development-workshop" / "v2" / "architect" / "assessment"

for p in (SCRIPTS_DIR, FOUNDATION_ASSESS, ARCHITECT_ASSESS):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import check_repo  # noqa: E402
import harness_lib  # noqa: E402
import validate_foundation  # noqa: E402
import validate_kit  # noqa: E402


def _make_mirrored_temp_repo(tmp: str, kit_rel: str) -> Path:
    """Create a temp repo mirroring external symlinked targets while copying kit_rel."""
    root = Path(tmp) / "Renaissance"
    root.mkdir()
    for name in ("Background", "wow-flight-simulator", "courseware-kit-schema-v0.2.md"):
        src = REPO_ROOT / name
        if src.exists():
            (root / name).symlink_to(src)
    adw = root / "agent-development-workshop"
    adw.mkdir()
    (adw / "v1").symlink_to(REPO_ROOT / "agent-development-workshop" / "v1")
    v2 = adw / "v2"
    v2.mkdir()
    real_v2 = REPO_ROOT / "agent-development-workshop" / "v2"
    for child in real_v2.iterdir():
        if child.name == Path(kit_rel).name:
            shutil.copytree(
                child,
                v2 / child.name,
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
            )
        else:
            (v2 / child.name).symlink_to(child)
    return v2 / Path(kit_rel).name


class TestSharedPrimitives(unittest.TestCase):
    def test_single_source_forbidden_terms(self) -> None:
        self.assertEqual(harness_lib.FORBIDDEN_TERMS, check_repo.FORBIDDEN_TERMS)
        self.assertEqual(harness_lib.FORBIDDEN_TERMS, validate_foundation.FORBIDDEN_TERMS)
        self.assertEqual(harness_lib.FORBIDDEN_TERMS, validate_kit.FORBIDDEN_TERMS)

    def test_contains_forbidden_term_cjk_and_ascii(self) -> None:
        self.assertTrue(harness_lib.contains_forbidden_term("一诺", "客户一诺的投标案例"))
        self.assertTrue(harness_lib.contains_forbidden_term("桑园", "基于桑园留出集测试"))
        self.assertTrue(harness_lib.contains_forbidden_term("CAT-X", "客户CAT-X项目方案"))
        self.assertTrue(harness_lib.contains_forbidden_term("NMC", "battery NMC-811"))
        self.assertFalse(harness_lib.contains_forbidden_term("NMC", "UNMC"))

    def test_strip_frontmatter(self) -> None:
        ok, body = harness_lib.strip_frontmatter("---\nmarp: true\ntheme: default\n---\n# Slide 1\n")
        self.assertTrue(ok)
        self.assertEqual(body, ["# Slide 1"])

        # Exact PR #1 follow-up mutation: delete closing "---" of real Day-1-Slides_zh_Marp.md
        real = (
            REPO_ROOT / "agent-development-workshop" / "v2" / "foundation" / "Day-1-Slides_zh_Marp.md"
        ).read_text(encoding="utf-8")
        lines = real.splitlines()
        close_idx = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
        mutated = "\n".join(lines[:close_idx] + lines[close_idx + 1 :]) + "\n"
        ok_mut, _ = harness_lib.strip_frontmatter(mutated)
        self.assertFalse(ok_mut)

        self.assertFalse(harness_lib.strip_frontmatter("---\n---\n# Slide 1\n")[0])
        self.assertFalse(harness_lib.strip_frontmatter("---\ntheme: default\n---\n# Slide 1\n")[0])
        self.assertFalse(harness_lib.strip_frontmatter("---\nmarp: true\n# No closer\n")[0])

    def test_update_fence_state_commonmark(self) -> None:
        st = None
        st, is_f = harness_lib.update_fence_state("````markdown", st)
        self.assertEqual((st, is_f), (("`", 4), True))
        st, is_f = harness_lib.update_fence_state("```text", st)
        self.assertEqual((st, is_f), (("`", 4), False))
        st, is_f = harness_lib.update_fence_state("```", st)
        self.assertEqual((st, is_f), (("`", 4), False))
        st, is_f = harness_lib.update_fence_state("```` trailing", st)
        self.assertEqual((st, is_f), (("`", 4), False))
        st, is_f = harness_lib.update_fence_state("````", st)
        self.assertEqual((st, is_f), (None, True))

        st, is_f = harness_lib.update_fence_state("~~~yaml", None)
        self.assertEqual((st, is_f), (("~", 3), True))
        st, is_f = harness_lib.update_fence_state("~~~", st)
        self.assertEqual((st, is_f), (None, True))

        # Backtick info string containing backticks is not a valid opening fence
        st, is_f = harness_lib.update_fence_state("```foo`bar", None)
        self.assertEqual((st, is_f), (None, False))

    def test_find_unescaped_dollar_pair(self) -> None:
        self.assertTrue(harness_lib.find_unescaped_dollar_pair("Costs $100 and $200"))
        self.assertTrue(harness_lib.find_unescaped_dollar_pair("Check $FOO plus $BAR"))
        self.assertFalse(harness_lib.find_unescaped_dollar_pair(r"Costs \$100 and \$200"))
        self.assertFalse(harness_lib.find_unescaped_dollar_pair("Use `$1` and `$2`"))
        self.assertFalse(harness_lib.find_unescaped_dollar_pair("An $O(N^2)$ loop vs $O(N)$"))

    def test_parse_block_minutes(self) -> None:
        self.assertEqual(harness_lib.parse_block_minutes("15:15-17:15"), 120)
        self.assertEqual(harness_lib.parse_block_minutes("15:15-17:00"), 105)
        self.assertIsNone(harness_lib.parse_block_minutes("17:00-15:00"))
        self.assertIsNone(harness_lib.parse_block_minutes("25:00-26:00"))
        self.assertIsNone(harness_lib.parse_block_minutes("invalid"))


class TestFoundationMutations(unittest.TestCase):
    def test_clean_copy_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kit = _make_mirrored_temp_repo(tmp, "v2/foundation")
            failures, _ = validate_foundation.validate(kit)
            self.assertEqual(failures, [])

    def test_list_answer_on_single_item_fails_cleanly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kit = _make_mirrored_temp_repo(tmp, "v2/foundation")
            bank = kit / "assessment" / "foundation_exam_bank.yaml"
            txt = bank.read_text(encoding="utf-8")
            bank.write_text(txt.replace('answer: "B"', 'answer: ["B"]', 1), encoding="utf-8")
            failures, _ = validate_foundation.validate(kit)
            self.assertTrue(any("AF-01: single answer" in f for f in failures), failures)

    def test_missing_item_count_and_ratios_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kit = _make_mirrored_temp_repo(tmp, "v2/foundation")
            bank = kit / "assessment" / "foundation_exam_bank.yaml"
            txt = bank.read_text(encoding="utf-8")
            cut = txt.index('  - id: "AF-13"')
            spares = txt.index("\nspares:")
            bank.write_text(txt[:cut] + txt[spares:], encoding="utf-8")
            failures, _ = validate_foundation.validate(kit)
            self.assertTrue(any("Expected exactly 20 scored items" in f for f in failures), failures)
            self.assertTrue(any("10:4:6" in f for f in failures), failures)

    def test_invalid_module_back_reference_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kit = _make_mirrored_temp_repo(tmp, "v2/foundation")
            cy = kit / "course.yaml"
            txt = cy.read_text(encoding="utf-8")
            cy.write_text(txt.replace('scar_ids: ["SCAR-7"]', 'scar_ids: ["SCAR-9"]', 1), encoding="utf-8")
            failures, _ = validate_foundation.validate(kit)
            self.assertTrue(any("invalid scar_ids" in f for f in failures), failures)

    def test_schedule_arithmetic_mismatch_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kit = _make_mirrored_temp_repo(tmp, "v2/foundation")
            cy = kit / "course.yaml"
            txt = cy.read_text(encoding="utf-8")
            cy.write_text(txt.replace('time: "15:15-17:15"', 'time: "15:15-17:00"', 1), encoding="utf-8")
            failures, _ = validate_foundation.validate(kit)
            self.assertTrue(any("block sum" in f for f in failures), failures)

    def test_cjk_confidential_term_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kit = _make_mirrored_temp_repo(tmp, "v2/foundation")
            readme = kit / "README.md"
            readme.write_text(readme.read_text(encoding="utf-8") + "\n客户一诺的资料\n", encoding="utf-8")
            failures, _ = validate_foundation.validate(kit)
            self.assertTrue(any("一诺" in f for f in failures), failures)


class TestArchitectMutations(unittest.TestCase):
    def test_clean_copy_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kit = _make_mirrored_temp_repo(tmp, "v2/architect")
            failures, _ = validate_kit.validate(kit)
            self.assertEqual(failures, [])

    def test_list_answer_on_single_item_fails_cleanly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kit = _make_mirrored_temp_repo(tmp, "v2/architect")
            bank = kit / "assessment" / "exam_blueprint_and_sample_bank.yaml"
            txt = bank.read_text(encoding="utf-8")
            bank.write_text(txt.replace('answer: "B"', 'answer: ["B"]', 1), encoding="utf-8")
            failures, _ = validate_kit.validate(kit)
            self.assertTrue(any("single answer" in f for f in failures), failures)

    def test_invalid_multi_select_option_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kit = _make_mirrored_temp_repo(tmp, "v2/architect")
            bank = kit / "assessment" / "exam_blueprint_and_sample_bank.yaml"
            txt = bank.read_text(encoding="utf-8")
            bank.write_text(txt.replace('answer: "AC"', 'answer: "AZ"', 1), encoding="utf-8")
            failures, _ = validate_kit.validate(kit)
            self.assertTrue(any("multi answer" in f for f in failures), failures)

    def test_invalid_block_exam_section_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kit = _make_mirrored_temp_repo(tmp, "v2/architect")
            cy = kit / "course.yaml"
            txt = cy.read_text(encoding="utf-8")
            cy.write_text(txt.replace('exam_sections: ["1.1"]', 'exam_sections: ["9.9"]', 1), encoding="utf-8")
            failures, _ = validate_kit.validate(kit)
            self.assertTrue(any("invalid exam_sections" in f for f in failures), failures)

    def test_schedule_arithmetic_mismatch_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kit = _make_mirrored_temp_repo(tmp, "v2/architect")
            cy = kit / "course.yaml"
            txt = cy.read_text(encoding="utf-8")
            cy.write_text(txt.replace('time: "15:00-17:00"', 'time: "15:00-16:45"', 1), encoding="utf-8")
            failures, _ = validate_kit.validate(kit)
            self.assertTrue(any("block sum" in f for f in failures), failures)

    def test_cjk_confidential_term_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kit = _make_mirrored_temp_repo(tmp, "v2/architect")
            readme = kit / "README.md"
            readme.write_text(readme.read_text(encoding="utf-8") + "\n客户桑园材料\n", encoding="utf-8")
            failures, _ = validate_kit.validate(kit)
            self.assertTrue(any("桑园" in f for f in failures), failures)


if __name__ == "__main__":
    unittest.main()

