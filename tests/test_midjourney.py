"""Check the MJ handoff through both production Markdown parsers."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import lint_prompt_doc as lint  # noqa: E402


class TestMidjourney(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.example = (ROOT / "references/midjourney-example.md").read_text(encoding="utf-8")
        cls.apparel = (ROOT / "tests/fixtures/apparel_valid_menswear.md").read_text(encoding="utf-8")

    def rules(self, text, apparel=False):
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp) / "prompt.md"
            doc.write_text(text, encoding="utf-8")
            check = lint.lint_apparel_document if apparel else lint.lint_document
            findings, _ = check(doc)
            return {f.rule_id for f in findings if f.rule_id.startswith("MJ_")}

    def test_example(self):
        findings, stats = lint.lint_document(ROOT / "references/midjourney-example.md")
        self.assertEqual(findings, [])
        self.assertEqual((stats["still_prompts"], stats["video_prompts"]), (2, 1))

    def test_legacy_flags_are_version_scoped(self):
        for flag in ["--q 2", "--quality 4", "--oref https://example.org/a.png --ow 100", "--turbo"]:
            with self.subTest(flag=flag):
                doc = self.example.replace("--v 9", "--version 9 " + flag)
                self.assertEqual(self.rules(doc), {"MJ_V9_LEGACY"})
                self.assertFalse(self.rules(doc.replace("--version 9", "--v 7")))

    def test_cover_and_still_have_separate_ratios(self):
        for ratio in ["--ar 9:16", "--ar 0:3", "--ar 4:3 --ar 16:9", "--aspect 16x9"]:
            self.assertEqual(self.rules(self.example.replace("--ar 16:9", ratio)), {"MJ_RATIO"})
        self.assertFalse(self.rules(self.example.replace("--ar 16:9", "--aspect 1920:1080")))
        self.assertEqual(self.rules(self.example.replace("--ar 9:16", "")), {"MJ_RATIO_MISSING"})

    def test_model_and_edit_conflicts(self):
        self.assertEqual(self.rules(self.example.replace("--raw", "--niji 8")), {"MJ_MODEL_CONFLICT"})
        self.assertEqual(self.rules(self.example.replace("--raw", "--edit https://example.org/a.jpg --tile")), {"MJ_EDIT_TILE"})

    def test_cinema_video_leak(self):
        self.assertEqual(self.rules(self.example.replace("one continuous take.", "one continuous take. --sref 23")), {"MJ_VIDEO_FLAGS"})

    def test_apparel(self):
        doc = self.apparel.replace("strict 9:16 framing.", "strict 9:16 framing. --v 9 --ar 9:16", 1)
        self.assertFalse(self.rules(doc, True))
        self.assertEqual(self.rules(doc.replace("--ar 9:16", "--ar 3:4"), True), {"MJ_RATIO"})
        for needle in ["Shot 1 (", "视频节点 01"]:
            with self.subTest(needle=needle):
                idx = doc.index(needle)
                pos = doc.index("\n", idx) if needle.startswith("Shot") else doc.index("\n", doc.index("```text", idx))
                self.assertIn("MJ_VIDEO_FLAGS", self.rules(doc[:pos] + "\n--seed 2" + doc[pos:], True))
