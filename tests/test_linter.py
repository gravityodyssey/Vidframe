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
            "五十九块九，够你抓到我下班。": 12,  # 5 + 7
            "今天搞活动，五十九块九一千一百个币，抓不完别找我退。": 23,  # 5 + 5 + 6 + 7
            "还怪手气差？59.9元，1100个游戏币——有本事全抓空。": 24,  # 5 + 5 + 4 + 4 + 6 (boundary math coverage)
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
            "STILL_MISSING_SUMMARY",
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


class TestDialogueRiskLinter(unittest.TestCase):
    @staticmethod
    def _build_single_canvas_doc(line_text: str, audio_desc: str, dur: str = "5") -> str:
        return f"""# 临时对白测试（画布设 **{dur} 秒** · 1 镜头）

## 第 1 段视频生成（画布设 **{dur} 秒** · 1 镜头）

**推荐连接的节点**
- 第 1 槽：首帧 1
- **禁连项**：严禁连入旧音轨视频。

**视频prompt**
```text
GLOBAL STYLE
One {dur}.00-second photorealistic vertical 9:16 cinema reel, zero subtitles or watermarks.

SCENE
Single dialogue beat for unit verification.

CHARACTERS
Speaker (Shot 1): Matches Image 1 cleanly.

LOCATION
Small storefront counter.

LOCKS
- ZERO EARLY-SPEECH LOCK: Lips sealed 0.00-0.60s; speech runs 0.65-3.20s ("{line_text}" 0.65-3.20s); hold through {dur}.00s.

FIRST FRAME AND BLOCKING
Opens identically on Image 1.

Shot 1 (0.0-{dur}.0s): 0.00s to 0.60s Speaker pauses silently (lips sealed). 0.65s to 3.20s Speaker delivers "{line_text}" cleanly, holds through {dur}.00s.

OPTICS / CAMERA
28mm prime at T4.0.

LIGHTING
Natural neutral daylight.

AUDIO
0.00s-0.60s subtle ambient shuffle; 0.65s-3.20s {audio_desc} ("{line_text}" 0.65-3.20s), followed by quiet room tone through {dur}.00s. Strictly dry natural ambient foley only.
```
"""

    def test_dialogue_risks_fixture_emits_only_warns_and_all_five_rules(self):
        path = FIXTURES_DIR / "cinema_dialogue_risks.md"
        findings, stats = linter.lint_document(path)
        self.assertEqual(stats["video_prompts"], 4)
        self.assertEqual(stats["dialogue_video_prompts"], 4)

        errors = [f for f in findings if f.level == "ERROR"]
        self.assertEqual(errors, [], f"Dialogue risk checks must stay WARN-only, got ERRORs: {errors}")

        warn_ids = {f.rule_id for f in findings if f.level == "WARN"}
        expected = {
            "DIALOGUE_AI_CLICHE",
            "DIALOGUE_PROMO_STUFFING",
            "DIALOGUE_LONG_UTTERANCE",
            "DIALOGUE_FLAT_VOICE_SPEC",
            "DIALOGUE_DENSITY_HIGH",
        }
        self.assertTrue(expected.issubset(warn_ids), f"Missing WARN rule IDs: {expected - warn_ids}")

        all_messages = "\n".join(f.message for f in findings)
        self.assertIn("不是……而是", all_messages)
        self.assertIn("stale livestream/internet slang", all_messages)
        self.assertIn("stacked written connectors", all_messages)
        self.assertIn("今天所有游戏币全部双倍直接拿去抓完它", all_messages)
        self.assertIn("Heavy length review", all_messages)

        # CLI returns 0 by default (WARN-only) and 1 under --strict
        script = SCRIPTS_DIR / "lint_prompt_doc.py"
        res_default = subprocess.run(
            [sys.executable, str(script), str(path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(res_default.returncode, 0, msg=res_default.stdout + res_default.stderr)
        res_strict = subprocess.run(
            [sys.executable, str(script), str(path), "--strict"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(res_strict.returncode, 1, msg=res_strict.stdout + res_strict.stderr)

    def test_all_five_vocal_profiles_pass_and_bare_dry_voice_warns(self):
        profiles = {
            "everyday_casual": "Clerk's unpolished everyday conversational tone in natural room acoustics",
            "deadpan_restrained": "Boss's flat restrained deadpan delivery with minimal pitch fluctuation",
            "emotionally_unsteady": "Customer's flustered uneven cadence with audible breath intake",
            "documentary_reporter": "Reporter's clear matter-of-fact field-interview delivery",
            "deadpan_earnest_comedy": "Expert's earnest matter-of-fact sincerity with zero commercial-announcer cadence",
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            for name, audio_desc in profiles.items():
                doc_path = Path(tmpdir) / f"{name}.md"
                doc_path.write_text(
                    self._build_single_canvas_doc("抓不完，别走。", audio_desc),
                    encoding="utf-8",
                )
                findings, _ = linter.lint_document(doc_path)
                with self.subTest(profile=name):
                    self.assertEqual(findings, [])

            # Bare "dry voice" + generic post-speech "quiet room tone" must still warn
            bare_path = Path(tmpdir) / "bare_voice.md"
            bare_path.write_text(
                self._build_single_canvas_doc("抓不完，别走。", "Boss's dry voice"),
                encoding="utf-8",
            )
            bare_findings, _ = linter.lint_document(bare_path)
            self.assertEqual([f.rule_id for f in bare_findings], ["DIALOGUE_FLAT_VOICE_SPEC"])

    def test_natural_lines_and_short_multi_canvas_do_not_false_positive(self):
        natural_lines = [
            "五十九块九，够你抓到我下班。",
            "九块九，别指望拉花，豆子是真的。",
            "他竟然真来了，先把门带上。",
        ]
        # 3-canvas doc with 100% dialogue must NOT trigger DIALOGUE_DENSITY_HIGH (threshold requires >= 4 canvases)
        sections = []
        for idx, line_text in enumerate(natural_lines, start=1):
            sections.append(
                f"""# 第 {idx} 段（画布设 **5 秒** · 1 镜头）

**推荐连接的节点**
- 第 1 槽：首帧 {idx}
- **禁连项**：严禁连入旧音轨视频。

**视频prompt**
```text
GLOBAL STYLE
One 5.00-second photorealistic vertical 9:16 cinema reel, zero subtitles or watermarks.

SCENE
Natural dialogue beat {idx}.

CHARACTERS
Speaker {idx} (Shot 1): Matches Image 1 cleanly.

LOCATION
Neighborhood shop.

LOCKS
- ZERO EARLY-SPEECH LOCK: Lips sealed 0.00-0.55s; speech runs 0.60-3.20s ("{line_text}" 0.60-3.20s); hold through 5.00s.

FIRST FRAME AND BLOCKING
Opens identically on Image 1.

Shot 1 (0.0-5.0s): 0.00s to 0.55s Speaker pauses silently (lips sealed). 0.60s to 3.20s Speaker says "{line_text}" naturally, holds through 5.00s.

OPTICS / CAMERA
28mm prime at T4.0.

LIGHTING
Natural daylight.

AUDIO
0.00s-0.55s soft ambient rustle; 0.60s-3.20s Speaker's casual everyday conversational delivery in natural room acoustics with zero commercial-announcer cadence ("{line_text}" 0.60-3.20s). Strictly dry natural ambient foley only.
```
"""
            )
        with tempfile.TemporaryDirectory() as tmpdir:
            doc_path = Path(tmpdir) / "natural_three_canvas.md"
            doc_path.write_text("\n---\n\n".join(sections), encoding="utf-8")
            findings, stats = linter.lint_document(doc_path)
            self.assertEqual(stats["video_prompts"], 3)
            self.assertEqual(stats["dialogue_video_prompts"], 3)
            self.assertEqual(findings, [])

    def test_filler_opener_warns_without_false_positive_on_everyday_wo_juede(self):
        audio_desc = "Clerk's casual everyday conversational delivery in natural room acoustics with zero commercial-announcer cadence"
        with tempfile.TemporaryDirectory() as tmpdir:
            warn_path = Path(tmpdir) / "filler_opener.md"
            warn_path.write_text(
                self._build_single_canvas_doc("你知道吗，今天老板真不开了。", audio_desc),
                encoding="utf-8",
            )
            warn_findings, _ = linter.lint_document(warn_path)
            self.assertEqual([f.level for f in warn_findings], ["WARN"])
            self.assertEqual([f.rule_id for f in warn_findings], ["DIALOGUE_AI_CLICHE"])
            self.assertIn("filler throat-clearing opener", warn_findings[0].message)

            clean_path = Path(tmpdir) / "everyday_wo_juede.md"
            clean_path.write_text(
                self._build_single_canvas_doc("我觉得行，放柜台上吧。", audio_desc),
                encoding="utf-8",
            )
            clean_findings, _ = linter.lint_document(clean_path)
            self.assertEqual(clean_findings, [])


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
