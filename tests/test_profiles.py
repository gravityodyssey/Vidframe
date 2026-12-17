import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts import lint_prompt_doc as lint


class Profiles(unittest.TestCase):
    def check(self, text, mode="standard"):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "doc.md"
            path.write_text(text, encoding="utf8")
            return {f.rule_id: f.level for f in lint.validate(path, mode)[0]}

    def test_spacing(self):
        text = "**视频prompt**\r\n\r\n```text\r\nStill room.\r\n```"
        self.assertEqual(self.check(text, "auto"), {"HEADER_BLANK_LINE": "FORMAT"})
        self.assertEqual(self.check(text, "legacy")["HEADER_BLANK_LINE"], "ERROR")
        self.assertEqual(lint.fix_spacing(text), text.replace("\r\n\r\n", "\r\n"))

    def test_compact(self):
        self.assertFalse(self.check("Locked camera. One person in a silent office.", "compact"))

    def test_extended(self):
        text = (Path(__file__).parent / "fixtures/cinema_valid.md").read_text("utf8")
        self.assertNotIn("ERROR", self.check(text, "extended").values())
        self.assertIn("VIDEO_MISSING_SECTIONS", self.check("AUDIO\nSilence", "extended"))

    def test_empty_fence(self):
        self.assertIn("EMPTY_PROMPT", self.check("**视频prompt**\n```text\n```"))

    def test_canvas(self):
        text = "画布设 5 秒\nGLOBAL STYLE\nOne 6-second shot"
        self.assertEqual(self.check(text)["CANVAS_DURATION_MISMATCH"], "ERROR")

    def test_price(self):
        self.assertEqual(self.check("定稿价格：59.9元\n执行价格：69元")["PRICE_CONFLICT"], "ERROR")
        self.assertFalse(self.check("价格[A]：59.9元\n价格[B]：69元"))

    def test_ensemble(self):
        text = '定稿对白[a]甲：来了\n定稿对白[b]乙：走吧\nAUDIO[a]甲：来了\nAUDIO[b]乙：走吧'
        self.assertFalse(self.check(text))
        self.assertEqual(self.check(text.replace("[b]乙：走吧", "[b]甲：走吧", 1))["SPEAKER_CONFLICT"], "ERROR")
        self.assertEqual(self.check(text+"啊")["DIALOGUE_CONFLICT"], "ERROR")

    def test_vo(self):
        text = 'AUDIO\n1.00s-2.00s VO "今天我们一起去看电影吧"'
        result = self.check(text)
        self.assertIn("SPEECH_OVERLOAD", result)
        self.assertFalse(any(k.startswith("LIPSYNC") for k in result))
        self.assertIn("LIPSYNC_MISSING_SILENCE_LOCK", self.check(text.replace("VO", "Lead says")))

    def test_conversation_uses_speaking_window(self):
        for line in ("我觉得吧", "说实话", "你确定要两杯吗？", "甲乙丙丁" * 7):
            text = f'AUDIO\n0.00s-6.00s Lead says "{line}" in a casual voice. Strictly dry natural ambient foley only.'
            with self.subTest(line=line):
                for mode in ("auto", "compact", "standard"):
                    self.assertEqual(self.check(text, mode), {})
                self.assertIn("LIPSYNC_OVERLOAD", self.check(text.replace("6.00s", "0.20s")))

    def test_style_warnings_are_legacy_only(self):
        doc = (Path(__file__).parent / "fixtures/cinema_dialogue_risks.md").read_text("utf8")
        style = {"DIALOGUE_DENSITY_HIGH", "DIALOGUE_AI_CLICHE", "DIALOGUE_LONG_UTTERANCE"}
        for mode in ("legacy", "cinema"):
            self.assertTrue(style.issubset(self.check(doc, mode)))
        for mode in ("auto", "standard", "extended"):
            findings = self.check(doc, mode)
            self.assertTrue(style.isdisjoint(findings))
            self.assertEqual(findings["DIALOGUE_PROMO_STUFFING"], "WARN")
            self.assertEqual(findings["DIALOGUE_FLAT_VOICE_SPEC"], "WARN")

    def test_inspection_rate(self):
        script = Path(lint.__file__).with_name("inspect_video.py")
        result = subprocess.run([sys.executable, str(script), "x", "--out", ".", "--fps", "nan"],
                                capture_output=True)
        self.assertIn(b"finite and positive", result.stderr)
