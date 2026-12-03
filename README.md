# Vidframe

**AI Cinema Video, Cover Creative Director & Seedance 2.5 Prompt Skill** — an Agent Skill for authoring, linting, and debugging commercial short-form AI video storyboards, high-CTR multi-platform covers (`16:9` / `4:3` / `3:4`), still-frame prompts, and image-to-video (I2V) prompts.

## Features

- **Structured Prompt Spec (`references/prompt-spec.md`)**: Canonical Markdown workflow for Seedance 2.5 & commercial AI video reels—enforcing reference slot assignments, `- **禁连项**：` isolation rules, zero blank lines before prompt blocks, and all 9 uppercase video prompt sections (`GLOBAL STYLE` through `AUDIO`).
- **Thumbnail & Cover Creative Director (`references/thumbnail-director.md`)**: High-CTR cover framework (MrBeast/Ryan Trahan visual conflict + ARRI photorealism + `160x90 px` readability gate), native `16:9` / `4:3` / `3:4` 3-layer re-blocking, anti-promo-flyer color rules, and `0–4` word copy distillation.
- **Still vs. Video Discipline (`references/still-vs-video-rules.md`)**: Keeps stylized optical choices (`16mm fisheye`, `18mm worm's-eye`) without warping NPC anatomy, enforces 3D transparent-barrier occlusion solidity, prevents phantom prop hallucination, and guides two-phase dynamic camera choreography.
- **Lip-Sync & Timing Guardrails (`references/lipsync-and-timing.md`)**: Mandarin spoken-syllable timing budget, canvas sizing (`5s` / `6s` / `8s`), `ZERO EARLY-SPEECH` triple lock, and clean AI plate + NLE graphic overlay separation.
- **Apparel Porcelain-Mannequin Showcase (`references/apparel-mannequin-showcase.md`)**: Minimal node-canvas workflow for Semir (`森马`) & commercial 9:16 apparel showcases (`5 stills → 5 × >=4s action-first I2V + 15s 5-shot Seedance 2.5`, zero BGM), separating womenswear (circular travertine turntable + female BJD) from menswear (static rectangular slate-and-steel plinth + monochrome sculpted male mannequin), enforcing hero-outerwear dominance, non-templated choreography, hair/hem/stand anti-defect locks, and strict `9:16` pixel hygiene.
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
│   ├── thumbnail-director.md
│   ├── apparel-mannequin-showcase.md
│   ├── still-vs-video-rules.md
│   └── lipsync-and-timing.md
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
# Lint a cinema storyboard or apparel mannequin prompt document (auto-detects mode)
python scripts/lint_prompt_doc.py path/to/storyboard.md
python scripts/lint_prompt_doc.py path/to/apparel-prompts.md --mode apparel

# Inspect a generated video clip (overview + 10fps lip close-up + audio timeline)
python scripts/inspect_video.py path/to/clip.mp4 --out ./inspect_out --preset lips
```
