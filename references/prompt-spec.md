# Vidframe Prompt Specification (Seedance 2.5 / AI Cinema Markdown)

以下完整模板适用 Extended 与历史 Cinema。Compact 可直接写正文，Standard 按需取段。沿用历史标题便于自动识别，严格排版用 legacy。服装按独立规范。

[Seedance 2.5 官方介绍](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) 描述单次最长 30 秒，具体入口以实际可选画幅、时长、参考类型为准。以下槽序、画布示例、防漂措辞来自制作经验，运镜为导演建议。未知权重、容量、身份保证均不推断。I2V 先核首帧物理余量，写动作起止与速度，尾帧可用时再指定终态。

## 1. Document-Level Hierarchy

Follow this top-to-bottom layout:

1. `# <Project Title>（<Total Duration> <Style Tag>）`
2. `> **规格总览**：...` (aspect ratio, final editorial length, shot count, target model, AI generation canvas budget vs. usable/editorial trim plan, asset summary)
3. `## 全片 XX 秒成片排布总表` (Markdown table: `顺序 | 成片时段 | 成片取值 | 镜头内容 | 素材来源或补镜方式 | 核心衔接与画面要点`; keep **AI Generation Duration**, **Usable Action Duration**, and **Final Editorial Duration** distinct whenever raw clips exceed the edited cut length)
4. `## 新增补镜与成片落位对照表` (when producing bridge/insert canvases: canvas timestamp vs edit extract window)
5. `### 通用基准资产` (character turnaround sheets, local verified clean clips, and where each sheet IS and IS NOT allowed)
6. Optional `### 角色声纹与对白定稿` (when any shot contains spoken dialogue: Character Voiceprints, verbatim Phase 1.5 locked Chinese lines, Motivated Delivery beats, Vocal Profiles, and commercial-info placement)
7. One `#` H1 section per generation canvas (`# 第一段｜...（画布设 **6 秒** · 成片取 `X.Xs` · N 镜头）`)
8. Optional `## 附录：剪辑转场逻辑与干净节点速查`

**Separator rule:** Place horizontal rules (`---`) **only** between `#` H1 sections and directly before `## 附录`. Do not scatter `---` between `##` H2 sub-sections inside the same canvas.

## 2. Still-Frame Section Format

When Midjourney is selected, apply [the MJ still handoff](midjourney-stills.md) inside this format. Put attachment roles in node bullets and the MJ suffix inside the still fence. Rebuild video slots from approved images.

**Time-state boundary:** Every start-frame still strictly depicts `t = 0.00s` (**Initial State** only—see [still-vs-video-rules.md](still-vs-video-rules.md) §1); never paste the full shot/storyboard action summary into the still prompt or spoil unoccurred impacts, prop triggers, swaps, or late entrances. When a shot uses dual start+end-frame control, author the optional end-frame still cleanly as **Final State** (`t = end`) under its own still block.

```markdown
## 镜头 1 首帧｜<简明镜头标题>（9:16 · 新生成 / 直接复用）

**推荐连接的节点**
- 第 1 槽：<参考图名称及锁定要素>
- <辅助参考图及用途>
- **禁连项**：<必须排除的参考图、人物三件套、旧穿模/带字幕素材、机位污染源>

**镜头内容简述**：<1–2 句中文简述本镜站位布局、核心物理动作、戏内视线朝向与机位高度，方便核对意图，严禁粘入英文提示词块内。>

**首帧静态prompt**
```text
<Single rich photorealistic cinema-still paragraph: camera/lens/grain, exact vertical/horizontal framing with x/y percentage regions, subject pose/proportions/materials, in-scene eye-line direction (`reserve lens stare for hook/payoff only`), secondary background figures/animals/reactive props seeded calmly clear of hero (`distinct separate silhouettes`), grounded contact shadows, lighting direction, zero text/subtitles/watermarks.>
```
```

**Strict formatting rules:**
- Zero blank lines between `**推荐连接的节点**` and the first `-` bullet.
- Every `**首帧静态prompt**` section **must** include a concise `**镜头内容简述**：...` line immediately before the `**首帧静态prompt**` header (outside the ```` ```text ```` block).
- Zero blank lines between `**首帧静态prompt**` and ```` ```text ````.
- Every still section must include a `- **禁连项**：` line.

## 3. Video Generation Section Format

```markdown
## 第X段视频生成（画布设 **6 秒** · 2 镜头）

**推荐连接的节点**
- 第 1 槽（Shot 1 首帧锁死）：<图 1>
- 第 2 槽（Shot 2 参考图）：<图 2>
- **禁连项**：<严禁连入的无关角色图、旧音轨/硬字幕视频、串风格参考图>

**视频prompt**
```text
GLOBAL STYLE
One 6.00-second photorealistic vertical 9:16 live-action cinema reel, 24 fps, shot on ARRI Alexa Mini LF... zero subtitles or watermarks.

SCENE
<Concise narrative beat overview and hard-cut transition logic.>

CHARACTERS
<Role name (Shot N): exact match to Image N, physical height/build, wardrobe/material texture, action boundary, and brief attitude/Voiceprint cue if speaking.>

LOCATION
<Shot 1 / Shot 2 concrete physical environment, spatial regions (`x`/`y` %), props, backdrop depth.>

LOCKS
- EXACT IMAGE-TO-SHOT ASSIGNMENT LOCK: Assign Image 1 strictly to Shot 1 (0.0–X.Xs) and Image 2 strictly to Shot 2 (X.X–6.0s) with one clean hard cut at X.XXs.
- <PHYSICAL SOLIDITY / FOCUS / LIP-SYNC / ZERO-GRAPHIC LOCK>: <Positive target + hard boundary.>

FIRST FRAME AND BLOCKING
Opens identically on Image 1 (<brief description of exact frame-0 state>).

Shot 1 (0.0–X.Xs): <Timestamped action progression (`0.00s to 0.40s`, `0.40s to ...`) including primary action, motivated vocal delivery if speaking (gaze shift, breath/beat, physical business, or deliberate direct-to-lens look—never unmotivated mannequin recitation), secondary/crowd reaction, prop/environment feedback, and ending buffer before hard cut.>
Shot 2 (X.X–6.0s): <Timestamped action progression ending with clean hold/buffer cleanly through 6.00s.>

OPTICS / CAMERA
<Lens focal length, T-stop, mounting height, pitch, movement choreography, speed-ramp, focus tracking.>

LIGHTING
<Key/backlight color temperatures, practical sources, specular vs matte behavior, shadow falloff.>

AUDIO
<Timestamped dry physical foley, environmental sound, and—if dialogue exists—exact vocal onset/end timestamps paired with a character-matched Vocal Profile (e.g., everyday casual, deadpan restrained, flustered/unsteady, documentary-reporter crisp, or deadpan-earnest comedy), natural room acoustics, and explicit zero commercial-announcer cadence.> Strictly dry natural ambient foley only.
```
```

**Strict formatting rules:**
- Zero blank lines between `**视频prompt**` and ```` ```text ````.
- All **9 uppercase section headers** must appear in exact order:
  1. `GLOBAL STYLE`
  2. `SCENE`
  3. `CHARACTERS`
  4. `LOCATION`
  5. `LOCKS`
  6. `FIRST FRAME AND BLOCKING`
  7. `OPTICS / CAMERA`
  8. `LIGHTING`
  9. `AUDIO`
- `LOCKS` uses `- ALL-CAPS LOCK:` bullets.
- `FIRST FRAME AND BLOCKING` opens with `Opens identically on ...` (or `Locked directly on ...`), followed by a blank line and `Shot 1 (0.0–X.Xs):`.
- `AUDIO` ends verbatim with `Strictly dry natural ambient foley only.`
- Canvas duration in the `##` heading (`画布设 **N 秒**`) must match `One N.00-second` and the final `Shot` end timestamp (`N.0s`).

## 4. Reference Slot & Media Isolation Rules

Prevent style, character, angle, and audio cross-contamination:

1. **Character sheet isolation**: Never attach main-character turnaround sheets to any canvas where that character does not appear.
2. **Angle/perspective isolation**: When generating an extreme angle (e.g., `45°` helicopter aerial or `18mm` upward worm's-eye POV), never connect eye-level or street-level reference photos—describe shared prop textures in text and keep reference images for human visual QA only.
3. **Media-style canvas separation**: Separate incompatible visual aesthetics (e.g., CRT surveillance, ENG broadcast helicopter, chest-mounted bodycam, theatrical live action) into isolated canvases (typically 5s–6s each) instead of cramming 4 incompatible styles into one 12s generation.
4. **Audio/subtitle isolation**: When re-recording lip-sync or clean plates, never connect previously exported videos that contain burned-in subtitles or mistimed voice tracks.
5. **Post-production graphic callouts**: Place NLE graphic overlays directly below the video prompt block as a blockquote:
   ```markdown
   > **【后期叠加：<贴片名称> · `X.XX 秒`】**
   > 在成片 `00:XX.XX–00:XX.XX` 由剪辑软件无损叠加 `<具体文字/角标>`，100% 规避模型生出乱码文字。
   ```
6. **Aspect-Ratio Slot-1 Anchor (`第 1 槽画幅锁死`)**: Always place a reference image whose native aspect ratio matches the target canvas (`9:16` / `3:4` vertical) in **Slot 1**, and push `16:9` horizontal turnaround sheets to trailing auxiliary slots (plus remind the user to lock the generator's output aspect ratio) so horizontal sheets never pull a vertical generation into `16:9`.
