# Vidframe

[English](#vidframe) | [中文说明](#中文说明)

**AI Cinema Video, Cover Creative Director & Seedance 2.5 Prompt Skill** — an Agent Skill for authoring, linting, and debugging commercial short-form AI video storyboards, high-CTR multi-platform covers (`16:9` / `4:3` / `3:4`), still-frame prompts, and image-to-video (I2V) prompts.

## Features

One entry point chooses Explore, Quick, Production, Revision or Diagnosis alongside content, model and delivery scope, with internal complexity-scaled gates for shot time-state (`t=0.00s` still separation), 3D space/motion logic, hybrid-style asset protection, 10-axis shot differentiation, executable camera translation, 3-layer duration budgeting, and bidirectional cross-shot state propagation. See [SKILL.md](SKILL.md) for the routing index. Use the original Cinema contract with `--mode legacy`. Existing Python lint_document callers retain historical checks.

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

入口按本轮交付与任务复杂度按需启用阶段和内部自检：包含五段镜头时间状态管理（首帧严格 `t=0.00s`）、三维空间与运动逻辑核验、混合风格与角色资产保护、全片十维镜头差异化判断、摄影术语到可执行视觉指令转换、三层时长预算（AI 生成/有效动作/成片剪辑）、视觉信息优先级（`P0–P4`）与十项跨镜状态双向修改传播。剧情检查人物知情范围、末态与下镜初态，定稿对白直接执行。局改只同步实际受影响镜头。品牌活动需核对当期适用范围。专业示例和镜头技术见 [入口索引](SKILL.md)。

### 校验约定

`python scripts/lint_prompt_doc.py doc.md --mode standard --fix clean.md` 只向不存在的新文件写入标题与 text 围栏间去空行的结果。省略 --fix 只读。ERROR 返回 1，WARN 和 FORMAT 默认不阻断，--strict 也拦截后两类。参数或路径错误返回 2。

- compact 可用纯文本，standard 可选区块。自动模式识别服装、普通 Markdown 和裸文本。裸视频写 AUDIO 或其他独立九段标题便于识别。多镜分段用原 **视频prompt** 标题和 text 围栏。extended 检查九段视频，cover 检查封面，apparel 保留人模专规，legacy 或 cinema 保留历史格式等级。
- 可选独立行示例，使用同一商品或台词 ID 对齐。可放在执行说明区，无需传入模型。

```text
定稿价格[套餐A]：59.9元
执行价格[套餐A]：59.9元
定稿对白[S3a]店员：<定稿原文>
AUDIO[S3a]店员：<定稿原文>
```

将占位符换成项目定稿。常规模式按发声时窗检查语速，交谈是否自然由创作者结合上下文判断。按固定词组、句长和对白占比给出的旧提示仅在 legacy、cinema 和底层 lint_document 中保留。

普通话时窗建议写 `VO "<定稿原文>" (1.0-2.0s)`，分号或换行隔开声源。超过 7.2 音节/秒警告，超过 8 按预算报错。非可见声源仍查容量。未标 ID 的自由文本、旧表格与英文别名对应、重叠声源、真实嘴型、商品及附件内容需人工核对。通过检查不代表生成已验收。Windows 若 WinGet 链接不可执行，将实际 FFmpeg bin 置于本次 PATH 首位。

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
