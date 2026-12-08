import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
SKILL_DIR = TESTS_DIR.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
FIXTURES_DIR = TESTS_DIR / "fixtures"

sys.path.insert(0, str(SCRIPTS_DIR))
import lint_prompt_doc as linter  # noqa: E402


class TestMandarinSyllables(unittest.TestCase):
    def test_price_and_number_readings(self):
        cases = {
            "10": 1,            # 十
            "10元": 2,          # 十块
            "19.9元": 4,        # 十九块九
            "59.9元": 5,        # 五十九块九
            "59.9": 5,          # 五十九点九
            "100": 2,           # 一百
            "100元": 3,         # 一百块
            "199.9元": 7,       # 一百九十九块九
            "500": 2,           # 五百
            "1000": 2,          # 一千
            "1005": 4,          # 一千零五
            "1100": 4,          # 一千一百
            "还怪手气差？59.9元，1100个游戏币——有本事全抓空。": 24,  # 5 + 5 + 4 + 4 + 6
        }
        for expr, expected in cases.items():
            with self.subTest(expr=expr):
                self.assertEqual(linter.estimate_mandarin_syllables(expr), expected)


class TestCinemaLinter(unittest.TestCase):
    def test_cinema_valid(self):
        findings, stats = linter.lint_document(FIXTURES_DIR / "cinema_valid.md")
        self.assertEqual(stats["still_prompts"], 1)
        self.assertEqual(stats["video_prompts"], 1)
        self.assertEqual(findings, [])

    def test_cinema_invalid(self):
        findings, _ = linter.lint_document(FIXTURES_DIR / "cinema_invalid.md")
        ids = {f.rule_id for f in findings}
        expected = {
            "MISSING_BAN_SLOT",
            "HEADER_BLANK_LINE",
            "FISHEYE_NO_PROPORTION_GUARD",
            "STILL_MISSING_ZERO_TEXT",
            "COVER_SLOP_TERM",
            "COVER_MULTI_QUOTE",
            "COVER_HEADLINE_LONG",
            "VIDEO_MISSING_SECTIONS",
            "VIDEO_SECTION_ORDER",
            "CANVAS_DURATION_MISMATCH",
            "AUDIO_TAIL_MISMATCH",
            "LIPSYNC_OVERLOAD",
            "LIPSYNC_MISSING_SILENCE_LOCK",
            "LOCKS_FORMAT",
            "FFB_OPENING",
        }
        self.assertTrue(expected.issubset(ids), f"Missing rule IDs: {expected - ids}")

    def test_multi_window_dialogue_no_double_counting(self):
        findings, stats = linter.lint_document(FIXTURES_DIR / "cinema_multi_dialogue.md")
        self.assertEqual(stats["video_prompts"], 1)
        overloads = [f for f in findings if f.rule_id == "LIPSYNC_OVERLOAD"]
        self.assertEqual(len(overloads), 1)
        self.assertIn("4.50–6.00s", overloads[0].message)
        self.assertIn("~18 Mandarin syllables", overloads[0].message)

    def test_near_miss_header_and_orphan_code_block(self):
        findings, stats = linter.lint_document(FIXTURES_DIR / "cinema_near_miss_header.md")
        self.assertEqual(stats["video_prompts"], 1)
        errors = [f for f in findings if f.level == "ERROR"]
        warn_ids = {f.rule_id for f in findings if f.level == "WARN"}
        self.assertEqual(errors, [])
        self.assertIn("NEAR_MISS_HEADER", warn_ids)
        self.assertIn("UNRECOGNIZED_CODE_BLOCK", warn_ids)

    def test_empty_doc_fails_in_both_modes(self):
        empty_path = FIXTURES_DIR / "empty_doc.md"
        c_findings, _ = linter.lint_document(empty_path)
        a_findings, _ = linter.lint_apparel_document(empty_path)
        self.assertIn("EMPTY_DOC", {f.rule_id for f in c_findings if f.level == "ERROR"})
        self.assertIn("EMPTY_DOC", {f.rule_id for f in a_findings if f.level == "ERROR"})


class TestApparelLinter(unittest.TestCase):
    def test_valid_womenswear_bilingual_headings(self):
        path = FIXTURES_DIR / "apparel_valid_womenswear.md"
        self.assertEqual(linter.detect_document_mode(path.read_text(encoding="utf-8")), "apparel")
        findings, stats = linter.lint_apparel_document(path)
        self.assertEqual(stats["still_prompts"], 2)
        self.assertEqual(stats["video_prompts"], 3)
        self.assertEqual(findings, [])

    def test_valid_menswear_heading_inheritance_and_stand_collar(self):
        path = FIXTURES_DIR / "apparel_valid_menswear.md"
        self.assertEqual(linter.detect_document_mode(path.read_text(encoding="utf-8")), "apparel")
        findings, stats = linter.lint_apparel_document(path)
        self.assertEqual(stats["still_prompts"], 2)
        self.assertEqual(stats["video_prompts"], 3)
        self.assertEqual(findings, [])

    def test_mixed_tracks_do_not_bleed(self):
        path = FIXTURES_DIR / "apparel_mixed_tracks.md"
        findings, stats = linter.lint_apparel_document(path)
        self.assertEqual(stats["still_prompts"], 2)
        self.assertEqual(stats["video_prompts"], 2)
        self.assertEqual(findings, [])

    def test_invalid_apparel_catches_single_and_merged_violations(self):
        findings, _ = linter.lint_apparel_document(FIXTURES_DIR / "apparel_invalid.md")
        ids = {f.rule_id for f in findings}
        expected = {
            "APPAREL_CLOSEUP_FORBIDDEN",
            "APPAREL_MENSWEAR_TURNTABLE",
            "APPAREL_MENSWEAR_FEMALE_LEAK",
            "APPAREL_MISSING_9_16",
            "APPAREL_VIDEO_38MM",
            "APPAREL_I2V_TOO_SHORT",
            "APPAREL_DURATION_CONFLICT",
            "APPAREL_FORBIDDEN_TOKEN",
            "APPAREL_HUMAN_MOTION",
            "APPAREL_WEAK_MOTION",
            "APPAREL_BOOT_ORIGIN",
            "APPAREL_MERGED_SHOT_COUNT",
            "APPAREL_MERGED_DURATION",
        }
        self.assertTrue(expected.issubset(ids), f"Missing rule IDs: {expected - ids}")

        merged_findings = [f for f in findings if "5 镜合并" in f.section]
        merged_ids = {f.rule_id for f in merged_findings}
        self.assertTrue(
            {"APPAREL_BOOT_ORIGIN", "APPAREL_HUMAN_MOTION", "APPAREL_WEAK_MOTION", "APPAREL_CLOSEUP_FORBIDDEN"}.issubset(
                merged_ids
            ),
            f"Merged prompt missed shared rules: {merged_ids}",
        )


class TestLinterCLIExternalCWD(unittest.TestCase):
    def test_cli_runs_from_external_cwd(self):
        script = SCRIPTS_DIR / "lint_prompt_doc.py"
        with tempfile.TemporaryDirectory() as tmpdir:
            res_ok = subprocess.run(
                [sys.executable, str(script), str(FIXTURES_DIR / "cinema_valid.md")],
                cwd=tmpdir,
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res_ok.returncode, 0, msg=res_ok.stdout + res_ok.stderr)
            self.assertIn("Result : PASS", res_ok.stdout)

            res_err = subprocess.run(
                [sys.executable, str(script), str(FIXTURES_DIR / "empty_doc.md")],
                cwd=tmpdir,
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res_err.returncode, 1)
            self.assertIn("[EMPTY_DOC]", res_err.stdout)


if __name__ == "__main__":
    unittest.main()
