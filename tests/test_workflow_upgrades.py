import re
import tempfile
import unittest
from pathlib import Path

from scripts import lint_prompt_doc as lint

SKILL_ROOT = Path(__file__).resolve().parent.parent


class WorkflowUpgradeRulesTest(unittest.TestCase):
    def _validate(self, text: str, mode: str = "extended"):
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp) / "doc.md"
            doc.write_text(text, encoding="utf-8")
            findings, stats = lint.validate(doc, mode)
            return findings, stats

    def _rule_map(self, text: str, mode: str = "extended") -> dict[str, str]:
        findings, _ = self._validate(text, mode)
        return {f.rule_id: f.level for f in findings}

    def test_still_timeline_leak_warns_without_false_positive_on_vintage_era(self):
        leaky_still = """## 镜头 1 首帧｜雪坡对峙（16:9 · 新生成）

**推荐连接的节点**
- 第 1 槽：角色设定图
- **禁连项**：严禁连入旧穿模图

**镜头内容简述**：雪坡中景定场，角色站在起点准备滑行。

**首帧静态prompt**
```text
Photorealistic 16:9 cinema still, 35mm lens, snowboarder crouched at top of slope, from 0.00s to 1.50s launches forward and triggers trap, zero text, zero subtitles, zero watermarks.
```
"""
        rules = self._rule_map(leaky_still, "extended")
        self.assertEqual(rules.get("STILL_TIMELINE_LEAK"), "WARN")

        clean_vintage_still = """## 镜头 1 首帧｜复古街景（16:9 · 新生成）

**推荐连接的节点**
- 第 1 槽：角色设定图
- **禁连项**：严禁连入旧图

**镜头内容简述**：1980s-1990s 复古街口，角色停步观察对面路口，未开始过街。

**首帧静态prompt**
```text
Photorealistic 16:9 cinema still shot in 1980s-1990s 70s-80s vintage film palette, 50mm lens, 1/500s crisp shutter, woman standing still at wet crosswalk curb looking frame-right toward empty neon corner, natural human proportions, grounded shadows, zero text, zero subtitles, zero watermarks.
```
"""
        self.assertEqual(self._rule_map(clean_vintage_still, "extended"), {})

    def test_untranslated_camera_jargon_warns_only_when_missing_executable_geometry(self):
        untranslated = """## 第1段视频生成（画布设 **6 秒** · 1 镜头）

**推荐连接的节点**
- 第 1 槽：首帧图
- **禁连项**：严禁连入杂项图

**视频prompt**
```text
GLOBAL STYLE
One 6.00-second photorealistic 16:9 cinema clip, 24 fps, zero subtitles or watermarks.

SCENE
High-energy stunt beat.

CHARACTERS
Rider: exact match to Image 1.

LOCATION
Steep snowy ridge.

LOCKS
- EXACT IMAGE-TO-SHOT ASSIGNMENT LOCK: Assign Image 1 strictly to Shot 1 (0.0–6.0s).

FIRST FRAME AND BLOCKING
Opens identically on Image 1.

Shot 1 (0.0–6.0s): From 0.00s to 3.00s rider carves across the ridge. From 3.00s to 6.00s rider exits frame-right.

OPTICS / CAMERA
MRMC Bolt robotic arm style like Kendrick Lamar HUMBLE. MV.

LIGHTING
Crisp low alpine sun from frame-left.

AUDIO
Dry snow carving scrape and alpine wind. Strictly dry natural ambient foley only.
```
"""
        rules = self._rule_map(untranslated, "extended")
        self.assertEqual(rules.get("VIDEO_UNTRANSLATED_RIG_JARGON"), "WARN")

        translated = untranslated.replace(
            "MRMC Bolt robotic arm style like Kendrick Lamar HUMBLE. MV.",
            "24mm wide-angle lens starting 30cm above snow at low-angle; MRMC Bolt-style robotic swing tracks rider left-to-right with strong foreground ridge parallax, accelerating sharply at 1.40s and snapping to a dead stop at 4.80s to hold clean horizon framing.",
        )
        self.assertEqual(self._rule_map(translated, "extended"), {})

    def test_action_overpacked_warns_on_short_shot_with_many_beats(self):
        overpacked = """## 第1段视频生成（画布设 **4 秒** · 1 镜头）

**推荐连接的节点**
- 第 1 槽：首帧图
- **禁连项**：严禁连入杂项图

**视频prompt**
```text
GLOBAL STYLE
One 4.00-second photorealistic 16:9 action clip, 24 fps, zero subtitles or watermarks.

SCENE
Too many micro-events crammed into 4 seconds.

CHARACTERS
Runner: exact match to Image 1.

LOCATION
Narrow rain-slick alley.

LOCKS
- EXACT IMAGE-TO-SHOT ASSIGNMENT LOCK: Assign Image 1 strictly to Shot 1 (0.0–4.0s).

FIRST FRAME AND BLOCKING
Opens identically on Image 1.

Shot 1 (0.0–4.0s): 0.00s to 0.60s leaps over crate; 0.60s to 1.20s grabs key; 1.20s to 1.80s ducks beam; 1.80s to 2.50s kicks door open; 2.50s to 3.20s spins around; 3.20s to 4.00s vanishes down stairs.

OPTICS / CAMERA
28mm handheld tracking behind runner at waist-height, matching sprint momentum.

LIGHTING
Wet tungsten alley spill with deep shadows.

AUDIO
Rapid wet footsteps, metal clank, heavy door slam. Strictly dry natural ambient foley only.
```
"""
        rules = self._rule_map(overpacked, "extended")
        self.assertEqual(rules.get("VIDEO_ACTION_OVERPACKED"), "WARN")


class FiveGenreRegressionTest(unittest.TestCase):
    """Regression coverage across 5 distinct genres to ensure upgrades never overfit or break non-kinetic styles."""

    def _assert_clean(self, doc_text: str, mode: str = "extended"):
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp) / "genre.md"
            doc.write_text(doc_text, encoding="utf-8")
            findings, stats = lint.validate(doc, mode)
            self.assertEqual(
                findings,
                [],
                f"Expected 0 findings in {mode} mode, got: {[(f.level, f.rule_id, f.message) for f in findings]}",
            )
            self.assertGreater(stats["still_prompts"] + stats["video_prompts"], 0)

    def test_genre_1_narrative_drama_with_dialogue(self):
        doc = """# 雨夜便利店对峙（15 秒 剧情短片）

> **规格总览**：16:9，成片 15 秒，AI 生成画布 6 秒，有效动作 4.5 秒，成片取 4.0 秒。

## 镜头 1 首帧｜柜台沉默对峙（16:9 · 新生成）

**推荐连接的节点**
- 第 1 槽：角色定妆三视图（正面与 3/4 侧）
- **禁连项**：严禁连入其他场景剧照

**镜头内容简述**：凌晨便利店收银台两侧，顾客站在画面右侧盯住台面旧发票，店员位于左侧保持沉默。

**首帧静态prompt**
```text
Photorealistic 16:9 live-action cinema still, 50mm anamorphic lens at T2.0, eye-level two-shot across a stainless-steel convenience store counter at 2 AM; man in damp charcoal jacket stands at frame-right (x:62%-84%) with eyes fixed downward on a folded paper receipt resting flat on the counter, clerk in faded blue vest stands behind counter at frame-left (x:16%-38%) with hands resting flat beside register, distinct separate silhouettes, natural human proportions, flickering cool 5200K overhead fluorescent spill and warm street-lamp amber through rain-streaked glass behind them, zero text, zero subtitles, zero watermarks.
```

## 第1段视频生成（画布设 **6 秒** · 1 镜头）

**推荐连接的节点**
- 第 1 槽（Shot 1 首帧锁死）：镜头 1 首帧
- **禁连项**：严禁连入带字幕旧素材

**视频prompt**
```text
GLOBAL STYLE
One 6.00-second photorealistic 16:9 live-action drama scene, 24 fps, natural film grain, zero subtitles or watermarks.

SCENE
Quiet emotional confrontation over an old receipt; customer pushes it back without raising his voice.

CHARACTERS
Customer: exact match to Image 1, damp charcoal jacket, restrained quiet voice.
Clerk: exact match to Image 1, faded blue vest, silent listening posture.

LOCATION
Small late-night convenience store interior, steel counter across lower third, rain-beaded glass behind.

LOCKS
- EXACT IMAGE-TO-SHOT ASSIGNMENT LOCK: Assign Image 1 strictly to Shot 1 (0.0–6.0s).
- ZERO EARLY-SPEECH SILENCE LOCK: Both speakers keep lips cleanly sealed from 0.00s to 1.80s before Customer speaks.

FIRST FRAME AND BLOCKING
Opens identically on Image 1.

Shot 1 (0.0–6.0s): From 0.00s to 1.80s both figures remain still while fluorescent light hums and rain trails down glass; Customer's knuckles tighten slightly on the counter edge. From 1.80s to 4.10s Customer slides the receipt two inches forward without looking up and delivers "这单你当时明明收了现金。" in a quiet restrained voice. From 4.10s to 6.00s Clerk does not answer, gaze dropping slowly to the folded paper as silence holds.

OPTICS / CAMERA
50mm lens mounted on a slow dolly track at eye-level, creeping forward 15cm from 1.00s to 4.50s then settling cleanly into a static hold through 6.00s.

LIGHTING
Cool 5200K overhead fluorescent tube spill across counter, soft warm sodium rim through wet exterior window, natural skin tones.

AUDIO
0.00s-1.80s quiet refrigerator hum and distant rain on glass; 1.80s-4.10s Customer speaks "这单你当时明明收了现金。" in a deadpan restrained low-projection everyday voice with natural room acoustics and zero commercial-announcer cadence; 4.10s-6.00s paper slide friction and quiet room tone. Strictly dry natural ambient foley only.
```
"""
        self._assert_clean(doc, "extended")

    def test_genre_2_extreme_sports_with_translated_camera(self):
        doc = """# 陡坡滑板速降（12 秒 极限运动）

## 镜头 1 首帧｜山脊起滑准备（16:9 · 新生成）

**推荐连接的节点**
- 第 1 槽：滑手正面与侧面设定图
- **禁连项**：严禁连入平地街景参考

**镜头内容简述**：24mm 低角度广角位于弯道外侧，滑手位于高处山道起点正朝向下方陡坡加速，尚未压弯。

**首帧静态prompt**
```text
Photorealistic 16:9 action cinema still, 24mm wide-angle lens positioned 40cm above weathered mountain asphalt on the outer hairpin apex, downhill slope dropping steeply from upper-left to lower-right; lone downhill longboarder in matte black full-face helmet and scuffed leather suit tucked low on board at upper-left (x:24%-44%, y:26%-62%), board nose and rider gaze aligned cleanly down the descending grade toward lower-right exit room, crisp late-afternoon low-angle sunlight casting sharp downhill shadows, pine cliffs in deep valley background, natural human proportions, zero text, zero subtitles, zero watermarks.
```

## 第1段视频生成（画布设 **6 秒** · 1 镜头）

**推荐连接的节点**
- 第 1 槽（Shot 1 首帧锁死）：镜头 1 首帧
- **禁连项**：严禁连入平视静态人像参考

**视频prompt**
```text
GLOBAL STYLE
One 6.00-second photorealistic 16:9 extreme sports cinema shot, 24 fps, crisp outdoor motion clarity, zero subtitles or watermarks.

SCENE
Downhill longboarder carves past a low hairpin camera at speed, kicking gravel dust across sunlit asphalt.

CHARACTERS
Longboarder: exact match to Image 1, matte black helmet, scuffed protective leather suit, grounded board contact.

LOCATION
Steep alpine switchback road descending upper-left to lower-right, cliff guardrail along right margin, deep pine valley beyond.

LOCKS
- EXACT IMAGE-TO-SHOT ASSIGNMENT LOCK: Assign Image 1 strictly to Shot 1 (0.0–6.0s).
- PHYSICAL GRAVITY AND CONTACT LOCK: Longboard wheels stay firmly planted on the descending road surface with natural downhill acceleration.

FIRST FRAME AND BLOCKING
Opens identically on Image 1.

Shot 1 (0.0–6.0s): From 0.00s to 2.40s the rider accelerates straight down the steep grade from upper-left toward center foreground, leaning into a controlled toe-side carve as gloved fingertips graze asphalt. From 2.40s to 4.80s the rider whips past the lens within two meters, trailing urethane skid dust and loose gravel. From 4.80s to 6.00s the rider rockets down the lower-right switchback out of frame while sunlit dust drifts across the empty road.

OPTICS / CAMERA
24mm wide-angle lens starting 40cm above asphalt on the outer curve; Russian Arm-style low pursuit rig stays grounded on the outer edge, panning rapidly left-to-right with strong foreground road parallax as the rider passes at 2.40s, then decelerating smoothly to hold the empty descending hairpin from 4.80s to 6.00s.

LIGHTING
Warm golden-hour low sun from upper-left cutting bright rim light across helmet shell and airborne road dust, cool shadowed cliff face behind.

AUDIO
Rising urethane wheel roar on coarse asphalt, crisp leather wind-buffet, puck slide hiss at 2.20s-3.10s, Doppler pass-by whoosh fading into mountain wind. Strictly dry natural ambient foley only.
```
"""
        self._assert_clean(doc, "extended")

    def test_genre_3_fashion_apparel_showcase(self):
        doc = """# 女装针织开衫（9:16 展示）

### 首帧 01｜正面全身定场（参考：图 1 正面服装）
```text
Vertical 9:16 high-fashion luxury studio photograph, 38mm lens at waist height, minimalist warm cream limestone gallery with soft natural window daylight, slender female porcelain BJD display mannequin standing centered from head to toe on a circular travertine turntable, wearing the exact ivory ribbed knit cardigan and tailored charcoal trousers from the reference image, crisp fabric weave, natural studio shadows, zero text, zero watermarks.
```

### 视频节点 01｜正面全身缓推（4s）
```text
One 4-second vertical 9:16 luxury fashion I2V showcase clip starting identically on the reference still; smooth steady forward push-in combined with a clean 30-degree arc around the motionless female porcelain display mannequin as the circular travertine turntable completes a slow 25-degree turn, revealing natural knit texture under soft warm gallery light, strictly zero breathing, zero blinking, zero head turn, zero hair sway, 100% rigid sculpted mannequin stillness throughout.
```
"""
        self._assert_clean(doc, "apparel")

    def test_genre_4_static_emotional_drama(self):
        doc = """# 窗边读信（10 秒 静态情绪戏）

## 镜头 1 首帧｜午后窗边静坐（16:9 · 新生成）

**推荐连接的节点**
- 第 1 槽：老人肖像设定图
- **禁连项**：严禁连入高饱和广告图

**镜头内容简述**：固定机位中近景，老人独自坐在旧木桌旁，手中捏着展开的信纸，目光停在信纸上未动。

**首帧静态prompt**
```text
Photorealistic 16:9 intimate drama still, 65mm prime lens at T2.2 on a locked-off tripod at seated eye-level, quiet sunlit kitchen table; elderly woman in soft grey wool cardigan seated at frame-left (x:24%-56%) holding an unfolded handwritten paper letter lightly in both hands above a porcelain teacup, gentle afternoon window light casting soft shadow bands across the pale plaster wall behind her, calm still air, natural human proportions, zero text, zero subtitles, zero watermarks.
```

## 第1段视频生成（画布设 **6 秒** · 1 镜头）

**推荐连接的节点**
- 第 1 槽（Shot 1 首帧锁死）：镜头 1 首帧
- **禁连项**：严禁连入动态运镜素材

**视频prompt**
```text
GLOBAL STYLE
One 6.00-second photorealistic 16:9 quiet emotional cinema shot, 24 fps, delicate 35mm film grain, zero subtitles or watermarks.

SCENE
An unbroken locked-off emotional beat as an elderly woman finishes reading a letter and slowly folds it along its crease.

CHARACTERS
Elderly woman: exact match to Image 1, silver hair loosely pinned, grey wool cardigan, subtle restrained facial micro-expressions.

LOCATION
Quiet sunlit afternoon kitchen table near a sheer-curtained window, pale plaster wall with faint dust motes.

LOCKS
- EXACT IMAGE-TO-SHOT ASSIGNMENT LOCK: Assign Image 1 strictly to Shot 1 (0.0–6.0s).
- LOCKED-OFF TRIPOD STILLNESS LOCK: Camera remains 100% stationary throughout with zero push-in, pan, tilt, or handheld shake.

FIRST FRAME AND BLOCKING
Opens identically on Image 1.

Shot 1 (0.0–6.0s): From 0.00s to 2.60s the woman keeps reading silently as her breath slows and a slight tremor touches the lower corner of the paper. From 2.60s to 4.80s she lowers the letter onto the oak table and calmly folds it once along the existing crease with weathered fingers. From 4.80s to 6.00s her hand rests flat on the folded sheet as she gazes quietly toward the sunlit window off frame-right.

OPTICS / CAMERA
65mm prime lens at T2.2 locked completely off on a heavy static tripod at seated eye-level, constant focal length and fixed focus plane on her eyes and hands throughout all 6.00s.

LIGHTING
Soft directional 4800K late-afternoon window daylight from frame-right, gentle shadow falloff across her cardigan and oak table, natural warm skin rendering.

AUDIO
Soft distant neighborhood breeze, faint wall-clock tick, delicate paper crease fold at 3.20s-4.40s, quiet exhale at 4.90s. Strictly dry natural ambient foley only.
```
"""
        self._assert_clean(doc, "extended")

    def test_genre_5_comedy_short(self):
        doc = """# 咖啡机误操作（10 秒 喜剧短视频）

## 镜头 1 首帧｜信心满满按开关（9:16 · 新生成）

**推荐连接的节点**
- 第 1 槽：职场新人设定图
- **禁连项**：严禁连入穿模旧图

**镜头内容简述**：固定平视中景，新人站在茶水间银色咖啡机前，右手抬起正要按下按钮，身旁空杯已经放好，尚未出液。

**首帧静态prompt**
```text
Photorealistic 9:16 deadpan office comedy still, 35mm lens at chest-height on a steady tripod, bright minimalist office pantry; young office worker in crisp white shirt and lanyard stands centered (x:28%-72%) facing a chrome espresso machine on the counter in front of him, right index finger poised two centimeters above the brew button while his ceramic mug sits accidentally upside-down on the drip tray directly below the spout, calm neutral office fluorescent daylight, natural human proportions, grounded contact shadows, zero text, zero subtitles, zero watermarks.
```

## 第1段视频生成（画布设 **5 秒** · 1 镜头）

**推荐连接的节点**
- 第 1 槽（Shot 1 首帧锁死）：镜头 1 首帧
- **禁连项**：严禁连入无关背景人物图

**视频prompt**
```text
GLOBAL STYLE
One 5.00-second photorealistic 9:16 deadpan workplace comedy clip, 24 fps, crisp modern digital cinema look, zero subtitles or watermarks.

SCENE
Deadpan comedic realization: worker confidently presses brew while his mug sits upside-down, then freezes as dark espresso pools over the base.

CHARACTERS
Office worker: exact match to Image 1, white shirt, lanyard, deadpan understated physical timing.

LOCATION
Clean modern office pantry counter, chrome espresso machine center-lower frame, tiled backsplash behind.

LOCKS
- EXACT IMAGE-TO-SHOT ASSIGNMENT LOCK: Assign Image 1 strictly to Shot 1 (0.0–5.0s).
- PHYSICAL LIQUID SOLIDITY LOCK: Dark espresso streams cleanly onto the inverted ceramic mug base and spills across the steel drip tray without clipping through solid porcelain.
- ZERO EARLY-SPEECH SILENCE LOCK: Worker keeps lips cleanly sealed from 0.00s to 3.50s before speaking.

FIRST FRAME AND BLOCKING
Opens identically on Image 1.

Shot 1 (0.0–5.0s): From 0.00s to 1.00s the worker briskly taps the brew button and crosses his arms with quiet satisfaction, looking off toward the pantry window. From 1.00s to 2.90s dark espresso pours steadily onto the flat bottom of the upside-down mug and cascades neatly over all sides onto the steel grate. From 2.90s to 5.00s his eyes drift down to the pooling coffee, his arms stay rigidly folded, and his expression holds completely deadpan as he whispers "行，今天不喝了。" at 3.50s-4.60s.

OPTICS / CAMERA
35mm lens locked on a steady tripod at chest-height for dry observational timing; zero camera shake or zoom so the physical gag plays out cleanly in one frame.

LIGHTING
Even 5400K overhead office LED panels with crisp specular highlights on chrome machine and glossy dark coffee pool.

AUDIO
0.30s crisp plastic button click; 1.00s-3.40s rhythmic espresso pump hum and steady liquid splatter onto ceramic and metal grate; 3.50s-4.60s worker mutters "行，今天不喝了。" in a deadpan understated low-projection voice with natural room acoustics and zero commercial-announcer cadence. Strictly dry natural ambient foley only.
```
"""
        self._assert_clean(doc, "extended")


class CrossReferenceIntegrityTest(unittest.TestCase):
    def test_all_local_markdown_links_resolve(self):
        md_files = [SKILL_ROOT / "SKILL.md", SKILL_ROOT / "README.md"]
        md_files.extend(sorted((SKILL_ROOT / "references").glob("*.md")))
        link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")
        missing = []
        for md in md_files:
            content = md.read_text(encoding="utf-8")
            for target in link_re.findall(content):
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                resolved = (md.parent / target).resolve()
                if not resolved.exists():
                    missing.append((md.relative_to(SKILL_ROOT), target))
        self.assertEqual(missing, [], f"Broken local markdown links: {missing}")

    def test_general_modules_do_not_hardcode_project_specific_characters(self):
        general_files = [
            SKILL_ROOT / "SKILL.md",
            SKILL_ROOT / "references/still-vs-video-rules.md",
            SKILL_ROOT / "references/camera-language.md",
            SKILL_ROOT / "references/creative-direction.md",
            SKILL_ROOT / "references/prompt-spec.md",
        ]
        # General workflow modules must stay project-agnostic (project presets live in their own preset files).
        forbidden = re.compile(r"\b(?:snow\s*shark|雪山鲨鱼|滑雪鲨鱼)\b", re.IGNORECASE)
        hits = []
        for f in general_files:
            text = f.read_text(encoding="utf-8")
            if forbidden.search(text):
                hits.append(f.relative_to(SKILL_ROOT))
        self.assertEqual(hits, [], f"General module leaked project-specific hardcoding: {hits}")


if __name__ == "__main__":
    unittest.main()
