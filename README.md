# Vidframe

[English](#vidframe) | [中文说明](#中文说明)

**AI Cinema Video, Cover Creative Director & Seedance 2.5 Prompt Skill** — an Agent Skill for authoring, linting, and debugging commercial short-form AI video storyboards, high-CTR multi-platform covers (`16:9` / `4:3` / `3:4`), still-frame prompts, and image-to-video (I2V) prompts.

## Features

- **[Midjourney stills](references/midjourney-stills.md)** for cinema, covers, apparel and brand presets. Keep MJ flags on the image side. The existing linter checks explicit canvas ratios, V9 conflicts and leakage into video prompts. [Worked handoff](references/midjourney-example.md).

- **Structured Prompt Spec (`references/prompt-spec.md`)**: Canonical Markdown workflow for Seedance 2.5 & commercial AI video reels—enforcing reference slot assignments, `- **禁连项**：` isolation rules, mandatory `**镜头内容简述**：` short descriptions before every `**首帧静态prompt**`, zero blank lines before prompt blocks, and all 9 uppercase video prompt sections (`GLOBAL STYLE` through `AUDIO`).
- **Thumbnail & Cover Creative Director (`references/thumbnail-director.md`)**: High-CTR cover framework (MrBeast/Ryan Trahan visual conflict + ARRI photorealism + `160x90 px` readability gate), native `16:9` / `4:3` / `3:4` 3-layer re-blocking, anti-promo-flyer color rules, and `0–4` word copy distillation.
- **Creative Direction, Color Script & Rhythm (`references/creative-direction.md`)**: Optional Phase 1.2 director framework for new concepts—Visual Thesis, anti-mediocrity 3-angle divergence, Five Anchors, Three-Jobs & Three-Detail laws (banning lazy adjectives), Walter Murch cut priority, Rhythm Ladders with pre-impact pauses, Micro Color Scripts for `LIGHTING`, and independent 6-point Creative QA.
- **Camera Language & Move Vocabulary (`references/camera-language.md`)**: AI-executable cinematography guide for `OPTICS / CAMERA`—9 look-alike move distinctions (`pan vs. truck`, `zoom vs. dolly`, etc.), 22-move vocabulary, feeling & scene-task cheat sheets (static-first discipline), sealed `Start → End → Speed → Direction` specs, and `9:16` vs. `16:9` ratio physics.
- **Still vs. Video Discipline (`references/still-vs-video-rules.md`)**: Keeps stylized optical choices (`16mm fisheye`, `18mm worm's-eye`) without warping NPC anatomy, enforces 3D transparent-barrier occlusion solidity, prevents phantom prop hallucination, mandates anti-dead-set 3-layer blocking (seeding background life in stills and driving reactions + environment feedback in video), and guides two-phase dynamic camera choreography.
- **Dialogue Director (`references/dialogue-director.md`)**: Dedicated Phase 1.5 Chinese dialogue workflow—scene/intent analysis, Character Voiceprints, silence-first cuts, commercial prop/NLE decoupling, three-track drafting, short-form dramaturgy moves (exposition as ammunition, end-weight punchlines, prop-driven trialogue), 6-question anti-cringe audit, syllable review tiers, and prioritized contrastive anti-cringe examples before Phase 2 English prompting.
- **Lip-Sync, Vocal Profiles & Timing Guardrails (`references/lipsync-and-timing.md`)**: Mandarin spoken-syllable timing budget, non-uniform beat-and-breath pacing, 5 character Vocal Profiles (anti-announcer system), canvas sizing (`5s` / `6s` / `8s`), `ZERO EARLY-SPEECH` triple lock, proactive native-vs-NLE dubbing matrix, and clean AI plate + NLE graphic separation.
- **Apparel Porcelain-Mannequin Showcase (`references/apparel-mannequin-showcase.md`)**: Minimal node-canvas workflow for Semir (`森马`) & commercial 9:16 apparel showcases (`5 stills → 5 × >=4s action-first I2V + 15s 5-shot Seedance 2.5`, zero BGM), separating womenswear (circular travertine turntable + female BJD) from menswear (static rectangular slate-and-steel plinth + monochrome sculpted male mannequin), enforcing hero-outerwear dominance, non-templated choreography, hair/hem/stand anti-defect locks, and strict `9:16` pixel hygiene.
- **Joyous Camp Brand Preset (`references/joyous-camp-preset.md`)**: Token-saving fast-track preset for Joyous Camp (`娃娃集合营`) & Bingo 哥 9:16 commercial shorts—locking canonical local asset paths, verbatim Bingo 哥 plush identity & deadpan vocal profile, offer/NLE overlay rules, universal `禁连项` isolation, and a direct 2-shot Hook-reuse blueprint without re-scanning historical project folders.
- **Viral Meme Discovery & Meme-to-Cinema Pipeline (`references/viral-meme-pipeline.md`)**: Operational workflow for mining `< 15`-day trending memes from live video encyclopedias (`Bilibili` / `YouTube` + non-bypass triangulation for gated platforms), verifying true origins with a time-boxed 3-tier protocol, deconstructing memes across four axes (`lineage`, `audio/BGM`, `derivative taxonomy`, `fatigue`), and translating viral lore into IP-safe deadpan ARRI cinema storyboards with clean-plate NLE overlays.
- **Automated Verification Scripts (`scripts/`)**:
  - `scripts/inspect_video.py`: FFmpeg/FFprobe diagnostic inspector producing `5fps` overview grids, `10fps` lip/face/custom ROI close-up grids, extracted `audio.mp3`, and exact `0.001s` active sound intervals + `0.1s` RMS dB timeline.
  - `scripts/lint_prompt_doc.py`: Automated Markdown linter validating cinema storyboards (`--mode cinema`), covers, and 9:16 apparel porcelain-mannequin prompt packs (`--mode apparel`, auto-detected by default).

## Directory Structure

```text
vidframe/
├── SKILL.md
├── README.md
├── .gitignore
├── references/
│   ├── prompt-spec.md
│   ├── midjourney-stills.md
│   ├── midjourney-example.md
│   ├── creative-direction.md
│   ├── camera-language.md
│   ├── dialogue-director.md
│   ├── thumbnail-director.md
│   ├── apparel-mannequin-showcase.md
│   ├── joyous-camp-preset.md
│   ├── still-vs-video-rules.md
│   ├── lipsync-and-timing.md
│   └── viral-meme-pipeline.md
└── scripts/
    ├── inspect_video.py
    └── lint_prompt_doc.py
```

## Installation

### Antigravity (Global Skill)

```powershell
git clone https://github.com/gravityodyssey/Vidframe.git "$HOME\.gemini\config\skills\vidframe"
```

### Workspace / Cross-Runtime Skill (`.agents/skills/`)

```bash
git clone https://github.com/gravityodyssey/Vidframe.git .agents/skills/vidframe
```

## Script Usage

Requirements: Python 3.10+ (`ffmpeg` and `ffprobe` on `PATH` for video inspection).

```bash
# Resolve SKILL_DIR to the vidframe skill directory first (Windows fallback: use `py -3` if `python` is unavailable)
# Lint a cinema storyboard or apparel mannequin prompt document (auto-detects mode)
python "${SKILL_DIR}/scripts/lint_prompt_doc.py" path/to/storyboard.md
python "${SKILL_DIR}/scripts/lint_prompt_doc.py" path/to/apparel-prompts.md --mode apparel

# Inspect a generated video clip (overview + 10fps lip close-up + timestamps + framing/border check + audio timeline)
python "${SKILL_DIR}/scripts/inspect_video.py" path/to/clip.mp4 --out ./inspect_out --preset lips

# Run unit regression tests (zero third-party dependencies)
python -m unittest discover -s "${SKILL_DIR}/tests" -v
```

---

## 中文说明

**AI 影视短片导演、高点击率封面创意指导与 Seedance 2.5 提示词 Skill** —— 用于编写、自动质检与诊断商业短片 AI 分镜、多平台高点击率封面（`16:9` / `4:3` / `3:4`）、9:16 服装白瓷人模展示提示词包，以及静帧与图生视频（I2V）提示词。

### 核心功能

- **[Midjourney 静帧工作流](references/midjourney-stills.md)**。指定 MJ 后沿用原有分支，区分灵感图、风格和编辑附件，仅将验收后的成图接入视频。质检脚本检查画幅、V9 参数冲突与视频块中的 MJ 参数。[查看首帧、视频与封面联动样例](references/midjourney-example.md)。

- **结构化提示词规范（`references/prompt-spec.md`）**：面向 Seedance 2.5 与商业 AI 短片的权威 Markdown 编排标准——强制规范参考图槽位分配、`- **禁连项**：` 防串污染隔离规则、每条 `**首帧静态prompt**` 前必附的 `**镜头内容简述**：` 镜头摘要、提示词标题下零空行约束，以及 `GLOBAL STYLE` 至 `AUDIO` 共 9 段大写视频提示词区块。
- **高点击率封面创意指导（`references/thumbnail-director.md`）**：融合头部创作者视觉冲突策略、ARRI 实拍质感与 `160x90 px` 缩略图可读性门禁，支持 `16:9` / `4:3` / `3:4` 原生三层构图重排、反促销牛皮癣配色规范与 `0–4` 词极简文案提炼。
- **视觉导演、色彩脚本与节奏设计（`references/creative-direction.md`）**：面向从零构思新片或创意拔高的可选 Phase 1.2 导演体系——涵盖视觉核心命题（Visual Thesis）、反平庸三方案发散、全片五锚定、单镜三责与三细节法则（禁用空泛形容词）、沃尔特·默奇剪辑六原则、含冲击前停顿的节奏阶梯、直接喂给 `LIGHTING` 的轻量色彩脚本，以及与技术 Linter 严格分离的 6 项独立创意审校。
- **摄影机语言与运镜词典（`references/camera-language.md`）**：面向 `OPTICS / CAMERA` 区块的 AI 可执行运镜速查——涵盖 9 组易混运镜辨析（如 `Pan vs. Truck`、`Zoom vs. Dolly`）、22 种运镜词典、按情绪与场景任务选镜速查表（坚持“静态优先、有动机才动”）、`Start → End → Speed → Direction` 五要素封装规范，以及 `9:16` 竖屏与 `16:9` 横屏画幅物理适配。
- **静帧与视频物理纪律（`references/still-vs-video-rules.md`）**：在保留 `16mm 鱼眼`、`18mm 低机位广角` 等风格化镜头的同时避免路人肢体畸变，锁定玻璃等 3D 透明障碍物的遮挡前后关系、禁止凭空捏造道具，强制中远景三层立体调度（首帧冷静预埋次层路人/动物/道具，视频同步驱动次层反应与环境物理反馈防背景变摆设），并设计两阶段动态运镜。
- **中文台词导演工作流（`references/dialogue-director.md`）**：独立 Phase 1.5 中文对白创作门禁——涵盖情境与动作意图分析、角色声纹表（Voiceprint）、静音优先砍词、商业信息“道具/后期优先且服从 Brief 不擅删”剥离、三声道发散、短片高张力对白技法（解说当武器 / 句尾落点 / 三边对话）、6 问反尴尬审校、音节分档审查参考，以及按商业反转 / 热梗伪纪实 / 剧情微短剧排序的成对反尬语料库。
- **口型同步、声线表演与时序护栏（`references/lipsync-and-timing.md`）**：基于中文口语发音音节测算语速预算、非匀速气口停顿、5 档角色化 `Vocal Profile`（反广告播音腔体系）、画布时长匹配（`5s` / `6s` / `8s`）、`ZERO EARLY-SPEECH` 三重锁、原生直出 vs 后期真声分流策略，以及干净 AI 底片与剪辑软件后期贴片分离。
- **9:16 服装白瓷人模展示工作流（`references/apparel-mannequin-showcase.md`）**：面向森马（Semir）及商业服装的极简节点画布工作流（`5 张 9:16 静帧首帧图 → 5 条 >=4s 动作优先独立 I2V + 1 条 15s 五镜直出 Seedance 2.5`，零 BGM），严格隔离**女装**（可旋转圆弧米色洞石展台 + 女 BJD 白瓷人模）与**男装**（固定静止的深灰板岩配拉丝不锈钢矩形地台 + 单色雕塑感男白瓷人模），确保中近景以主推外套工艺为核心、拒绝固定五镜模板、防范发丝穿模 / 下摆穿帮 / 衍生零售衣架杆，并严格锁定原生 `9:16` 满画幅像素。
- **娃娃集合营系列快轨预设（`references/joyous-camp-preset.md`）**：面向「娃娃集合营 / Bingo 哥」9:16 商业短片的省时省 Token 预设——集中锁死官方本地资产路径、Bingo 哥实体毛绒外貌与冷感淡定声纹、`59.9元/1100币` 后期叠加规范、通用 `禁连项` 及 2 镜爆款 Hook 接镜模板，开新片无需反复检索历史项目目录。
- **热点梗发掘与爆款转影视工作流（`references/viral-meme-pipeline.md`）**：面向近半个月时效热梗的端到端发掘与二创转化机制——覆盖 B 站 / YouTube 实时“梗百科 / 梗指南 / 迷因百科”精准时间窗检索与登录墙合规交叉溯源、防幻觉防超时的三层验证漏斗、四维热梗拆解框架（起源合流 / 音画节奏 / 二创流派矩阵 / 疲劳周期），以及将抽象网梗升维为低乱码、无版权风险、适配爆款 BGM 卡点的电影级写实 AI 分镜。
- **自动化验证与诊断脚本（`scripts/`）**：
  - `scripts/inspect_video.py`：基于 FFmpeg/FFprobe 的视频诊断工具，可输出 `5fps` 全景拼图、`10fps` 唇部 / 面部 / 自定义区域（ROI）特写拼图、提取后的 `audio.mp3`，以及 `0.001s` 精度发声区间与 `0.1s` RMS 分贝时间线。
  - `scripts/lint_prompt_doc.py`：Markdown 提示词自动质检脚本，默认自动识别模式，支持校验影视分镜（`--mode cinema`）、封面提示词及 9:16 服装白瓷人模提示词（`--mode apparel`）。

### 目录结构

```text
vidframe/
├── SKILL.md
├── README.md
├── .gitignore
├── references/
│   ├── prompt-spec.md
│   ├── midjourney-stills.md
│   ├── midjourney-example.md
│   ├── creative-direction.md
│   ├── camera-language.md
│   ├── dialogue-director.md
│   ├── thumbnail-director.md
│   ├── apparel-mannequin-showcase.md
│   ├── joyous-camp-preset.md
│   ├── still-vs-video-rules.md
│   ├── lipsync-and-timing.md
│   └── viral-meme-pipeline.md
└── scripts/
    ├── inspect_video.py
    └── lint_prompt_doc.py
```

### 安装方式

#### Antigravity（全局 Skill）

```powershell
git clone https://github.com/gravityodyssey/Vidframe.git "$HOME\.gemini\config\skills\vidframe"
```

#### 工作区 / 跨运行时 Skill（`.agents/skills/`）

```bash
git clone https://github.com/gravityodyssey/Vidframe.git .agents/skills/vidframe
```

### 脚本用法

运行环境：Python 3.10+（使用视频诊断脚本时需在 `PATH` 中安装 `ffmpeg` 和 `ffprobe`）。

```bash
# 先将 SKILL_DIR 解析为 vidframe 技能所在绝对目录（Windows 若无 python 命令可改用 py -3）
# 检查影视分镜或服装白瓷人模提示词文档（默认自动识别模式）
python "${SKILL_DIR}/scripts/lint_prompt_doc.py" path/to/storyboard.md
python "${SKILL_DIR}/scripts/lint_prompt_doc.py" path/to/apparel-prompts.md --mode apparel

# 诊断已生成的视频片段（全景拼图 + 10fps 唇部特写 + 时间戳水印 + 画幅黑边检测 + 音频时间线）
python "${SKILL_DIR}/scripts/inspect_video.py" path/to/clip.mp4 --out ./inspect_out --preset lips

# 运行零依赖单元测试回归套件
python -m unittest discover -s "${SKILL_DIR}/tests" -v
```
