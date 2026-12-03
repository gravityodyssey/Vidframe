---
name: vidframe
description: >-
  Use when creating, revising, or debugging AI video storyboards, still-frame prompts,
  cover/thumbnail creative concepts & prompts (16:9, 4:3, 3:4), or image-to-video (I2V)
  prompts for Seedance 2.5 and commercial short-form films, or when diagnosing generated
  clips/covers with NPC distortion, hand/glass clipping, weak motion impact, lip-sync
  desync (early audio), spam-flyer clutter, low CTR readability, reference slot pollution,
  or AI text garbling. Also trigger on "Vidframe", "首帧静态prompt", "封面静态prompt",
  "视频prompt", or "补镜".
---

# Vidframe — AI Cinema Video, Thumbnail & Prompt Director

Direct commercial short-form AI films (Seedance 2.5 and I2V workflows) and high-CTR video covers/thumbnails with cinema blocking, still-vs-video discipline, World-Class Thumbnail creative strategy, objective frame/audio diagnosis, and automated prompt linting.

**Core principle:** Static stills, high-CTR covers, and I2V motion are distinct craft disciplines; strategize one dominant visual conflict first, enforce clean format specs, and diagnose clips with extracted frames and audio timestamps before editing prompts.

## Workflow

### Branch Check — Video Storyboard vs. Cover / Thumbnail

- **Creating or redesigning video covers / thumbnails** (`16:9` YouTube/Bilibili, `4:3` / `3:4` Douyin, Xiaohongshu): Read **[references/thumbnail-director.md](references/thumbnail-director.md)** first. Complete the 6-point Creative Strategy Brief (`STOP THE SCROLL -> COMMUNICATE THE IDEA -> CREATE CURIOSITY`), lock one visual conflict + character-object interaction, apply extreme visual contrast and native ratio re-blocking, pass the `160 × 90 px` mobile readability gate, keep copy at `0–4` distilled words in natural negative space (zero casino-flyer stacks/arrows/open-mouth slop), then run Phase 3 linting before delivery.
- **Creating, revising, or debugging storyboards & I2V videos**: Follow Phases 1–4 below.

### Phase 1 — Lock Project Non-Negotiables (Before Writing Any Shot)

Establish or confirm a concise **Project Lock Sheet** with the user:
- **Commercial red lines**: mandatory product/offer lines, pricing/mechanics, and brand callouts.
- **Signature beats**: must-keep hook/comedy/hero shots and emotional pacing.
- **Visual anchors**: aspect ratio (e.g. `9:16` / `16:9`), target video model & canvas durations, master character/location references.

**Hard guardrails:**
- Never delete mandatory commercial lines or signature beats to solve a technical timing or lip-sync problem—expand canvas duration or tighten lead-in action instead.
- When inheriting an older handoff document or timeline, confirm with the user which prior decisions still apply before cutting or rewriting scenes.

### Phase 2 — Author Storyboard, Still Prompts & Video Prompts

Consult the specialized reference files on demand before drafting:
- **Always read [references/prompt-spec.md](references/prompt-spec.md)** before writing or editing any prompt document. Enforce the exact Markdown hierarchy, slot assignments, `- **禁连项**：`, zero blank lines under prompt headers, and all 9 uppercase video prompt blocks.
- **Read [references/still-vs-video-rules.md](references/still-vs-video-rules.md)** when writing still-frame prompts, stylized wide/fisheye optics, 3D physical interactions (doors/glass/props), multi-layer blocking, or high-impact camera choreography.
- **Read [references/lipsync-and-timing.md](references/lipsync-and-timing.md)** whenever a shot contains spoken dialogue, Mandarin lip-sync, or on-screen graphics/overlays.

**Key authoring rules:**
- **Surgical edits over full rewrites**: When the user likes a shot's framing/lens energy and asks to fix a localized flaw (e.g., background NPC anatomy), preserve the original composition, angle, and stylized lens—patch only the failing detail.
- **Combined canvas sync**: When multiple shots share one video generation canvas, updating any shot's still prompt requires immediately updating the combined video prompt for that canvas.
- **Clean AI plates + NLE graphics**: Keep news banners, `LIVE` badges, bodycam timestamps, and price overlays out of AI generation; specify a post-production overlay callout (`> **【后期叠加：...】**`) instead.

### Phase 3 — Pre-Delivery Lint Gate

Before presenting any newly written or edited prompt document to the user, run:

```bash
python scripts/lint_prompt_doc.py "<path-to-prompt-doc.md>"
```

Resolve all `[ERROR]` findings (missing blocks, canvas duration mismatch, blank-line violations, missing `禁连项`, lip-sync window overload) and inspect every `[WARN]` item.

### Phase 4 — Evidence-First Video Diagnosis & Polish

When a user reports defects in a generated clip (lip-sync lag, clipping, flat camera, frozen props), **do not guess from text** and **do not fan out concurrent multi-agent rewrites on the same shot**:

1. Inspect the generated clip objectively with `scripts/inspect_video.py`:
   ```bash
   python scripts/inspect_video.py "<clip.mp4>" --out "<scratch-dir>" --preset lips
   ```
   (Run with `--help` for custom `--crop`, `--fps`, `--noise-db`, and `--preset` options.)
2. Visually examine the generated overview and close-up contact sheets and listen to/read the extracted `audio.mp3` plus `audio_timeline.txt` to pinpoint exact timestamps and physical causes.
3. Inspect the actual start-frame image before editing I2V prompts: verify 3D occlusion sides (e.g., which side of glass a hand occupies), exact existing prop counts (never invent phantom handles/props), and remaining physical movement headroom.
4. Apply the targeted prompt fix, then re-run `python scripts/lint_prompt_doc.py` to verify zero regressions.

## Quick Reference — Iron Guardrails

| Failure Mode | Positive Rule to Enforce |
| --- | --- |
| NPC limbs warp in still frames | Write grounded, balanced still poses inside optical safe zones; ban `distortion` in stills while preserving stylized lenses (`16mm fisheye`, `18mm`) paired with natural human proportion locks. |
| Hand clips through glass / phantom props | Inspect start frame first; lock limbs explicitly to the unobstructed side of transparent surfaces and match exact prop counts. |
| Anti-clipping fix kills entrance impact | Drive motion further along remaining unobstructed physical travel (`78° -> 102°` outward slam) + two-phase camera choreography (impact tremor -> speed-ramped closing glide). |
| Audio starts early while mouth stays shut | Calculate Mandarin duration (`~5.5–7.0` syllables/s), size canvas to 6s when needed, and enforce `ZERO EARLY-SPEECH` triple lock across `LOCKS`, `BLOCKING`, and `AUDIO`. |
| Reference slot cross-contamination | List explicit slot order and `- **禁连项**：` per segment; isolate character sheets, flat angles, old-audio videos, and mismatched visual media styles. |
| Foreground focus hunting / greasy glare | Lock subject eyes/lips at `T4.0` (`zero rack focus`) and specify dry satin-matte surfaces with clean neutral-warm skin fill. |
| Cover reads like casino flyer or clickbait | Use ONE 3-layer real-world visual conflict + character-object grip passing the `160x90 px` test, deadpan truth over open-mouth shock, and `0–4` distilled matte words in natural negative space (never brushed-gold price lists or black sidebars). |
