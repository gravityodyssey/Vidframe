import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
SKILL_DIR = TESTS_DIR.parent
INSPECTOR_SCRIPT = SKILL_DIR / "scripts" / "inspect_video.py"

HAS_FFMPEG = bool(shutil.which("ffmpeg") and shutil.which("ffprobe"))


@unittest.skipUnless(HAS_FFMPEG, "ffmpeg and ffprobe are required for inspector tests")
class TestInspectVideo(unittest.TestCase):
    def _run_ffmpeg(self, args: list[str]) -> None:
        proc = subprocess.run(
            ["ffmpeg", "-y", "-v", "error", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(proc.returncode, 0, msg=f"ffmpeg synth failed: {proc.stderr}")

    def test_clean_9_16_with_timed_audio_and_timestamps(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            clip = tmp / "clean_9_16.mp4"
            out_dir = tmp / "inspect_out"
            run_cwd = tmp / "external_cwd"
            run_cwd.mkdir()

            # 2.0s 180x320 clip with 1000Hz tone strictly during 0.8s..1.4s
            self._run_ffmpeg(
                [
                    "-f",
                    "lavfi",
                    "-i",
                    "testsrc2=s=180x320:d=2.0:r=24",
                    "-f",
                    "lavfi",
                    "-i",
                    "sine=f=1000:r=44100:d=2.0",
                    "-af",
                    "volume=0:enable='not(between(t,0.8,1.4))'",
                    "-c:v",
                    "libx264",
                    "-pix_fmt",
                    "yuv420p",
                    "-c:a",
                    "aac",
                    "-shortest",
                    str(clip),
                ]
            )

            proc = subprocess.run(
                [sys.executable, str(INSPECTOR_SCRIPT), str(clip), "--out", str(out_dir)],
                cwd=str(run_cwd),
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
            self.assertTrue((out_dir / "overview_grid.jpg").stat().st_size > 0)
            self.assertTrue((out_dir / "closeup_grid.jpg").stat().st_size > 0)
            self.assertTrue((out_dir / "audio.mp3").stat().st_size > 0)

            meta = json.loads((out_dir / "metadata.json").read_text(encoding="utf-8"))
            self.assertTrue(meta["overview_grid"]["timestamps_burned"])
            self.assertTrue(meta["closeup_grid"]["timestamps_burned"])
            self.assertEqual(meta["framing"]["nearest_standard"], "9:16")
            self.assertFalse(meta["framing"]["letterbox_candidate"])
            self.assertEqual(meta["framing"]["aspect_risk_flags"], [])

            intervals = meta["audio"]["active_intervals"]
            self.assertGreaterEqual(len(intervals), 1)
            self.assertAlmostEqual(intervals[0]["start"], 0.8, delta=0.15)
            self.assertAlmostEqual(intervals[0]["end"], 1.4, delta=0.15)

    def test_letterboxed_9_16_detects_top_bottom_bars(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            clip = tmp / "letterbox.mp4"
            out_dir = tmp / "inspect_out"

            self._run_ffmpeg(
                [
                    "-f",
                    "lavfi",
                    "-i",
                    "testsrc2=s=180x240:d=1.2:r=24,pad=180:320:0:40:black",
                    "-c:v",
                    "libx264",
                    "-pix_fmt",
                    "yuv420p",
                    str(clip),
                ]
            )

            proc = subprocess.run(
                [sys.executable, str(INSPECTOR_SCRIPT), str(clip), "--out", str(out_dir), "--preset", "none"],
                cwd=str(tmp),
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
            meta = json.loads((out_dir / "metadata.json").read_text(encoding="utf-8"))
            framing = meta["framing"]
            self.assertTrue(framing["letterbox_candidate"])
            self.assertEqual(framing["bar_orientation"], "top_bottom")
            self.assertGreaterEqual(framing["margins"]["top"], 30)
            self.assertGreaterEqual(framing["margins"]["bottom"], 30)

    def test_non_native_2_3_flags_aspect_risk(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            clip = tmp / "two_thirds.mp4"
            out_dir = tmp / "inspect_out"

            self._run_ffmpeg(
                [
                    "-f",
                    "lavfi",
                    "-i",
                    "testsrc2=s=200x300:d=1.0:r=24",
                    "-c:v",
                    "libx264",
                    "-pix_fmt",
                    "yuv420p",
                    str(clip),
                ]
            )

            proc = subprocess.run(
                [sys.executable, str(INSPECTOR_SCRIPT), str(clip), "--out", str(out_dir), "--preset", "none"],
                cwd=str(tmp),
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
            meta = json.loads((out_dir / "metadata.json").read_text(encoding="utf-8"))
            flags = set(meta["framing"]["aspect_risk_flags"])
            self.assertIn("NON_NATIVE_9_16_ASPECT", flags)
            self.assertIn("NEAR_2_3_STRETCH_RISK", flags)


if __name__ == "__main__":
    unittest.main()
