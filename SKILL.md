---
name: vidframe
description: >-
  Use when mining viral "梗百科"/"梗指南"/"迷因百科" memes into AI short-film
  storyboards, writing or fixing cringe Chinese dialogue ("台词尴尬"/"对白重写"),
  authoring or debugging Seedance 2.5 / I2V cinema prompts, designing video
  covers (16:9, 4:3, 3:4), preparing Midjourney (MJ) stills, references or
  first frames for these workflows, creating 9:16 Semir (森马) porcelain-mannequin
  apparel showcases, producing Joyous Camp ("娃娃集合营" / "Bingo哥") 9:16
  commercial shorts, or fixing NPC warping, clipping, weak motion, lip-sync
  desync, 9:16 black bars, or AI text garbling. Also trigger on "Vidframe",
  "热梗盘点", "白瓷人模", "娃娃集合营", "Bingo哥", "首帧静态prompt",
  "封面静态prompt", "视频prompt", "台词定稿", or "补镜".
---

# Vidframe — AI Cinema Video, Thumbnail & Prompt Director

Direct commercial short-form AI films (Seedance 2.5 and I2V workflows) and high-CTR video covers/thumbnails with cinema blocking, still-vs-video discipline, World-Class Thumbnail creative strategy, objective frame/audio diagnosis, and automated prompt linting.

**Core principle:** Static stills, high-CTR covers, and I2V motion are distinct craft disciplines; strategize one dominant visual conflict first, enforce clean format specs, and diagnose clips with extracted frames and audio timestamps before editing prompts.

## Workflow

**Script Path Convention:** Retain the absolute directory containing this `SKILL.md` as `SKILL_DIR` and invoke all tools as `python "${SKILL_DIR}/scripts/..."` (never assume workspace CWD; on Windows, use `py -3` if `python` is unavailable).

### Branch Check — Select One Workflow Route

**Optional Midjourney stills (MJ 首帧 / 封面 / 参考图)**: When requested or locked for the project, keep the route below and apply [references/midjourney-stills.md](references/midjourney-stills.md) at the still stage, including covers, apparel and brand presets. Map source roles separately from downstream video slots. Deliver only the requested stages. For a first frame alone, use the still section of [references/prompt-spec.md](references/prompt-spec.md). Keep all MJ flags out of video blocks. Without MJ, preserve the original workflow.

- **Viral meme mining & Meme-to-Cinema (`"梗百科"` / `"梗指南"` / `"迷因百科"` / `"热梗盘点"`)**: Read **[references/viral-meme-pipeline.md](references/viral-meme-pipeline.md)** first, then execute Cinema Phases 1–3.
- **Video covers / thumbnails (`16:9`, `4:3`, `3:4`)**: Read **[references/thumbnail-director.md](references/thumbnail-director.md)** first, then run Phase 3 linting before delivery.
- **Semir (`森马`) / brand apparel 9:16 porcelain-mannequin showcases**: Read **[references/apparel-mannequin-showcase.md](references/apparel-mannequin-showcase.md)** first (overrides 9-block Cinema format), then lint with `python "${SKILL_DIR}/scripts/lint_prompt_doc.py" "<doc.md>" --mode apparel`.
- **Joyous Camp (`娃娃集合营` / `Bingo哥`) 9:16 shorts**: Read **[references/joyous-camp-preset.md](references/joyous-camp-preset.md)** first (locks official Bingo 哥 identity, vocal profile, local asset paths, offer rules, and Hook-reuse fast track without scanning historical folders), then follow Format A (preset + `prompt-spec.md` + lint) or Format B (full Cinema Phases).
- **Cinema storyboards & I2V videos**: Follow Phases 1 → 1.2 (optional creative direction for new concepts) → 1.5 (when dialogue exists) → 2–4 below.

### Phase 1 — Lock Project Non-Negotiables (Before Writing Any Shot)

Establish or confirm a concise **Project Lock Sheet** with the user:
- **Commercial red lines**: mandatory product/offer info, pricing/mechanics, brand callouts, and whether each item must be spoken aloud or can live on physical props / NLE overlays.
- **Signature beats**: must-keep hook/comedy/hero shots and emotional pacing.
- **Visual anchors**: aspect ratio (e.g. `9:16` / `16:9`), target video model & canvas durations, master character/location references.

**Hard guardrails:**
- Never delete mandatory commercial info or signature beats to solve a timing, lip-sync, or dialogue-naturalness problem—default hard prices/counts to physical props or `> **【后期叠加：...】**` when the brief allows, or expand canvas duration when spoken delivery is brief-mandated.
- When inheriting an older handoff document or timeline, confirm with the user which prior decisions still apply before cutting or rewriting scenes.

### Phase 1.2 — Creative Direction & Visual Thesis (Optional — New Concepts / Creative Upgrade)

For fresh concepts or when elevating a generic draft (skip for surgical single-shot edits), **read [references/creative-direction.md](references/creative-direction.md)** before locking the shot list:
- Pitch 2–3 distinct visual treatments to beat the safest chronological default, lock a 1-sentence **Visual Thesis** + **Five Anchors**, plan the **Rhythm Ladder** (with a pre-impact pause), and map a lightweight 3–5 beat **Micro Color Script** for `LIGHTING`.

### Phase 1.5 — Dialogue Director (Required Whenever Any Shot Has Spoken Lines)

**Read [references/dialogue-director.md](references/dialogue-director.md)** and complete the Chinese dialogue lock pass **before** authoring English video prompts (skip for zero-dialogue reels):
1. **Scene & Character Analysis**: define speaker state, dramatic verb, visual no-repeat zone, and subtext.
2. **Character Voiceprint**: lock per-role length/cadence habits, register boundaries, and Vocal Profile (must pass blind-read distinction).
3. **Silence-First & Commercial Decoupling**: cut lines that repeat visual action; keep every required commercial detail, prioritizing props/NLE overlays unless the brief mandates spoken delivery.
4. **Three-Track Generation & Anti-Cringe Review**: generate 3 structurally distinct tracks (`Silence/Minimal`, `Subtext/Contrast`, `Everyday Verisimilitude`), apply short-form dramaturgy moves (exposition as ammunition, end-weight punchlines, prop-driven trialogue, beat escalation), audit via the 6-question red-team checklist, and lock verbatim Chinese lines in a `### 角色声纹与对白定稿` table.

### Phase 2 — Author Storyboard, Still Prompts & Video Prompts

Consult the specialized reference files on demand before drafting:
- **Always read [references/prompt-spec.md](references/prompt-spec.md)** before writing or editing any prompt document. Enforce the exact Markdown hierarchy, slot assignments, `- **禁连项**：`, mandatory `**镜头内容简述**：` immediately before every `**首帧静态prompt**`, zero blank lines under prompt headers, and all 9 uppercase video prompt blocks.
- **Read [references/camera-language.md](references/camera-language.md)** when selecting motivated camera moves, avoiding look-alike move confusion (`pan vs. truck`, `zoom vs. dolly`), or authoring sealed `Start → End → Speed → Direction` instructions in `OPTICS / CAMERA`.
- **Read [references/still-vs-video-rules.md](references/still-vs-video-rules.md)** when writing still-frame prompts, stylized wide/fisheye optics, 3D physical interactions (doors/glass/props), multi-layer blocking, or high-impact camera choreography.
- **Read [references/lipsync-and-timing.md](references/lipsync-and-timing.md)** whenever a shot contains spoken dialogue, Mandarin lip-sync, Vocal Profile direction, or on-screen graphics/overlays. Copy locked Chinese lines from Phase 1.5 **verbatim**—never improvise or pad spoken Chinese inside English prompts.

**Key authoring rules:**
- **Surgical edits over full rewrites**: When the user likes a shot's framing/lens energy and asks to fix a localized flaw (e.g., background NPC anatomy), preserve the original composition, angle, and stylized lens—patch only the failing detail.
- **Mandatory still-shot summary (`镜头内容简述`)**: Immediately before every `**首帧静态prompt**` header (outside the ```text code block), write one concise 1–2 sentence `**镜头内容简述**：...` line describing subject positions, eye-lines, core action, and framing so the shot can be reviewed at a glance.
- **Anti-dead-set 3-layer blocking**: Never leave `>= 2.0s` medium/wide shots as solo hero acting on a frozen set—seed secondary bystanders/patrons/animals and reactive props calmly in frame-0 stills (`distinct separate silhouettes`), then trigger primary action + live secondary reactions + physical environment feedback together in `FIRST FRAME AND BLOCKING`.
- **Combined canvas sync**: When multiple shots share one video generation canvas, updating any shot's still prompt requires immediately updating the combined video prompt for that canvas.
- **Clean AI plates + NLE graphics**: Keep news banners, `LIVE` badges, bodycam timestamps, and price overlays out of AI generation; specify a post-production overlay callout (`> **【后期叠加：...】**`) instead.

### Phase 3 — Pre-Delivery Lint Gate

Before presenting any newly written or edited prompt document to the user, run:

```bash
python "${SKILL_DIR}/scripts/lint_prompt_doc.py" "<path-to-prompt-doc.md>"
```

Resolve all `[ERROR]` findings (missing blocks, canvas duration mismatch, blank-line violations, missing `禁连项`, lip-sync window overload) and inspect every `[WARN]` item—including dialogue risk alerts (`DIALOGUE_AI_CLICHE`, `DIALOGUE_PROMO_STUFFING`, `DIALOGUE_LONG_UTTERANCE`, `DIALOGUE_DENSITY_HIGH`, `DIALOGUE_FLAT_VOICE_SPEC`). Keep technical linting strictly separate from Creative QA (`references/creative-direction.md` §5: anti-mediocrity, three-jobs, three-details, motivated camera, rhythm, and color continuity).

### Phase 4 — Evidence-First Video Diagnosis & Polish

When a user reports defects in a generated clip (lip-sync lag, clipping, flat camera, frozen props), **do not guess from text** and **do not fan out concurrent multi-agent rewrites on the same shot**:

1. Inspect the generated clip objectively with `"${SKILL_DIR}/scripts/inspect_video.py"`:
   ```bash
   python "${SKILL_DIR}/scripts/inspect_video.py" "<clip.mp4>" --out "<scratch-dir>" --preset lips
   ```
   (Run with `--help` for custom `--crop`, `--fps`, `--noise-db`, and `--preset` options; on Windows, use `py -3` if `python` is unavailable.)
2. Visually examine the generated overview and close-up contact sheets and listen to/read the extracted `audio.mp3` plus `audio_timeline.txt` to pinpoint exact timestamps and physical causes.
3. Inspect the actual start-frame image before editing I2V prompts: verify 3D occlusion sides (e.g., which side of glass a hand occupies), exact existing prop counts (never invent phantom handles/props), and remaining physical movement headroom.
4. Apply the targeted prompt fix, then re-run `python "${SKILL_DIR}/scripts/lint_prompt_doc.py"` to verify zero regressions.

## Quick Reference — Iron Guardrails

| Failure Mode | Positive Rule to Enforce |
| --- | --- |
| NPC limbs warp in still frames | Write grounded, balanced still poses inside optical safe zones; ban `distortion` in stills while preserving stylized lenses (`16mm fisheye`, `18mm`) paired with natural human proportion locks. |
| Hand clips through glass / phantom props | Inspect start frame first; lock limbs explicitly to the unobstructed side of transparent surfaces and match exact prop counts. |
| Anti-clipping fix kills entrance impact | Drive motion further along remaining unobstructed physical travel (`78° -> 102°` outward slam) + two-phase camera choreography (impact tremor -> speed-ramped closing glide). |
| Audio starts early while mouth stays shut | Calculate Mandarin duration (`~5.5–7.0` syllables/s), size canvas to 6s when needed, and enforce `ZERO EARLY-SPEECH` triple lock across `LOCKS`, `BLOCKING`, and `AUDIO`. |
| Cringe ad-copy or announcer-style dialogue | Complete Phase 1.5 (`references/dialogue-director.md`) before Phase 2: silence-first cuts, Voiceprints, commercial prop/NLE decoupling, Motivated Delivery, and a character-matched Vocal Profile (zero commercial announcer cadence). |
| Reference slot cross-contamination | List explicit slot order and `- **禁连项**：` per segment; isolate character sheets, flat angles, old-audio videos, and mismatched visual media styles. |
| Missing shot summary or blank-line break | Always place `**镜头内容简述**：...` right above every `**首帧静态prompt**` (outside ```text) and keep zero blank lines immediately beneath prompt headers. |
| Foreground focus hunting / greasy glare | Lock subject eyes/lips at `T4.0` (`zero rack focus`) and specify dry satin-matte surfaces with clean neutral-warm skin fill. |
| Hero acts on a dead/frozen background set | Seed reactive bystanders/patrons/animals & secondary props calmly in frame-0 stills (`distinct separate silhouettes`, safe zones), then trigger all 3 layers in `FIRST FRAME AND BLOCKING` (primary action + live secondary reactions + physical environment feedback; exempt `<= 1.5s` macro/close-ups). |
| Vertical 9:16/3:4 shot flips to 16:9 | Place a native vertical reference in Slot 1, push `16:9` turnarounds to trailing auxiliary slots, and explicitly lock generator output aspect ratio. |
| Plushie clips through sealed glass / mascot frown or cropped head | Verify visible exit holes in Frame 0 before writing drops (otherwise lift/hold behind sealed glass); respect Frame-0 short-limb poses, ban coin-stomping foot close-ups, and never use `死鱼眼` or frown-inducing closed-lip overrides. |

## Maintainer Sync

When modifying this skill inside its maintainer repository (`origin` pointing to `gravityodyssey/Vidframe.git`), always run `python -m unittest discover -s "${SKILL_DIR}/tests" -v`, commit the changes cleanly, and run `git push origin main` to sync to GitHub.
