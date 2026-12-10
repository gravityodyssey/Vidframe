# Vidframe Creative Direction, Color Script & Rhythm Guide

Visual storytelling, anti-mediocrity divergence, edit rhythm, micro color script, and independent creative QA for short-form AI cinema (`5s–30s` commercial reversals, deadpan meme adaptations, mockumentaries, and narrative micro-dramas).

**Core principle:** *Creative divergence happens before prompt authoring, and creative QA stays strictly independent from technical linting.* A pretty shot without a dramatic job is wallpaper; `scripts/lint_prompt_doc.py` guards structural/physical compliance, while this guide guards visual storytelling, originality, and edit rhythm.

---

## 1. Optional Phase 1.2 — Visual Thesis & Anti-Mediocrity Divergence

**When to run:** Fresh storyboard concepts from scratch, or whenever the user wants to elevate a flat/predictable draft. **Skip** for surgical single-shot edits, mechanical defect fixes, or `apparel` showcase mode.

### A. Anti-Mediocrity 3-Angle Divergence (Before Locking the Shot List)

Never accept the AI's safest chronological first instinct (e.g., wide establishing → talking medium → product close-up). Before committing to shots, sketch **2–3 distinct visual treatments** of the same brief and pick the strongest:

1. **Observational Deadpan / Mockumentary**: Static or bodycam/CCTV framing; characters take absurd stakes dead seriously while environment details carry the irony.
2. **Claustrophobic Subjective / Pressure POV**: Tight framing, foreground occlusion, rack focus, or low-angle proximity locking the viewer inside the character's tension.
3. **Power-Contrast Staging**: Wide negative space vs. doorway dominance, warm/cool color split, or sudden rhythmic pause right before the payoff cut.

### B. One-Sentence Visual Thesis & Five Anchors (全片五锚定)

Lock one concise **Visual Thesis** (how camera, staging, and color express the piece's core conflict) plus **5 anchors** before drafting Phase 2 prompts:

| Anchor | Requirement | Example (9:16 Commercial Reversal) |
| --- | --- | --- |
| **1. Core Emotion** | Single primary emotional spine | Quiet stubborn pride turning into deadpan panic |
| **2. Visual Motif** | Recurring visual rhyme across shots | Glass reflections / counter barrier separating two sides |
| **3. Anchor Object** | Physical prop holding the stakes | Overstuffed plastic coin bucket / stamped receipt |
| **4. Crack Beat** | The exact moment control breaks | Clerk slides bucket without looking; machine alarm trips |
| **5. Final Exit Image** | Last frame the viewer remembers | Lone customer buried up to waist in plushies, empty lobby |

---

## 2. Shot Dramaturgy, Three-Detail Law & Power Staging

### A. The Three-Jobs Rule (每镜三责门禁)

Every shot in the storyboard must perform **at least one** dramatic job—if it performs none (`"pretty establishing shot"` or `"generic product spin"`), cut or merge it:
1. **Change emotion** (shift in character, viewer, or power between two speakers).
2. **Advance action / information** (new physical event, discovery, or irreversible choice).
3. **Increase pressure** (stakes rise, deadline tightens, space narrows, witness arrives).

### B. The Three-Detail Law (Ban Lazy Adjectives)

Ban empty placeholder words inside prompts (`"cinematic"`, `"epic"`, `"stunning"`, `"masterpiece"`, `"beautiful lighting"`, `"he is sad"`). Ground every key shot with **three concrete physical facts**:
1. **Environmental Pressure**: A physical condition carrying mood—flickering overhead fluorescent tube, kettle steam, wet night asphalt, buzzing AC unit, tight stairwell walls, glass reflection.
2. **Body Micro-Action**: Emotion translated strictly into physical anatomy—jaw locks, knuckles whiten around cup, eyes drop a quarter-inch, shoulders inch toward doorway while gaze lingers back.
3. **Sound or Visual Motif Anchor**: Recurring perceptual hook—metal coin clink, second-hand tick, neon reflection on glass, heavy intake of breath.

### C. Power Staging & Spatial Clarity

Before writing dialogue or camera moves, establish **power geometry** and **1-sentence spatial geography**:
- **Power signals**: Standing dominates seated; doorway figure controls exit; character behind glass/reflection is psychologically distant; wide negative space isolates; shared frame without eye contact exposes broken intimacy.
- **Spatial geography lock**: Always keep left-to-right screen direction, threat/exit vector, and eye-line matches consistent across cuts (`e.g., Customer enters left-to-right; Clerk faces left behind steel counter; Exit door stays frame-left`). Never trade spatial readability for random whip-pans.

### D. Originality, Vertical Subject Budget & Platform/Brand Safety

- **Reference Inspiration ≠ Content Copying (`参考图只取内核，严禁照抄`)**: When the user shares viral reference screenshots or clips, extract only the comedic logic, contrast structure, or rhythm—never copy the reference's specific gag, prop, or scene setup verbatim.
- **9:16 / 3:4 Vertical Subject Budget (`竖屏前景主体上限`)**: Limit narrow vertical frames to **1 dominant visual conflict and at most 2–3 cleanly separated foreground/midground subjects**; omit secondary mascots or observers whenever a cleaner 1–2 subject composition reads faster and avoids visual clutter.
- **Platform-Safe & Brand-Safe Escalation**: Avoid gratuitous fistfights or beatings that trigger platform violence throttling, and never stage destructive gags (such as flying projectiles smashing a client storefront or stomping on brand merchandise/tokens).

---

## 3. Rhythm Ladder, Edit Priority & Audio Bridges

### A. Walter Murch Rule of Six (Cut Priority)

When choosing where and why to cut, respect priority order—never cut just for restless speed:
1. **Emotion (51%)** — Does the cut honor the emotional shift right now?
2. **Story (23%)** — Does it reveal new information or advance stakes?
3. **Rhythm (10%)** — Does it land cleanly on a physical/audio beat?
4. **Eye-Trace (7%)** — Does the next shot catch the viewer's eye near where the previous shot left it?
5. **2D Plane / Axis (5%)** & **3D Space (4%)** — Does screen direction and room geometry stay coherent?

### B. Rhythm Ladders & The Pre-Impact Pause

Shot durations should **step and breathe** rather than drone at identical 2.0s intervals:
- **Never stack 3 identical-length shots in a row** unless building hypnotic monotony intentionally.
- **Commercial / Reversal Ladder (`15s` example)**: `3.0s` (hook/pressure) → `2.0s` (escalation) → `1.5s` (reaction) → `0.8s` (macro prop detail) → **`0.6s–1.2s` HOLD / PAUSE** → `1.5s` (impact payoff) → `2.0s` (aftermath residue).
- **Pre-impact pause rule**: A brief stillness or breath immediately before the biggest cut amplifies impact far more than cutting faster.
- **Retention self-check (multi-shot > 15s)**: Flag any shot that merely repeats the emotional state of the previous shot without raising stakes or flipping perspective.

### C. Cut & Audio Bridge Motivation

Default to clean **straight hard cuts**. Use specialized bridges only when motivated by a beat:
- **J-Cut (Audio leads picture)**: Next shot's foley or opening line starts `0.3s–0.6s` over the previous visual tail to pull curiosity forward.
- **L-Cut (Audio trails picture)**: Reaction shot enters silently while the speaker's final word finishes off-screen (`check lip-sync safety in canvas isolation`).
- **Match / Action Cut**: Cut mid-gesture (door shove, cup slam) or across matching geometry; never rely on flash frames or generic whooshes.

---

## 4. Micro Color Script (轻量情绪色彩脚本)

Before finalizing `LIGHTING` blocks across multi-shot or multi-canvas films, map a 3–5 beat palette arc so the film evolves visually instead of drifting randomly:

| Beat | Emotion / Shift | Dominant & Accent | Contrast & Color Temp | Direct `LIGHTING` Prompt Cue |
| --- | --- | --- | --- | --- |
| **1. Hook** | Routine / numbness | Cool slate-grey + pale cyan (`#2B3440` / `#7EA8B8`) | Low-mid contrast, `5600K` flat overhead | Flat cold fluorescent tube spill, muted slate shadows, neutral matte skin |
| **2. Pressure** | Rising tension | Amber-sodium + dark olive (`#C9833A` / `#283026`) | Rising shadow contrast, mixed `4200K / 5600K` | Side sodium spill grazing brow, cooler cyan bounce on far wall |
| **3. Crack / Payoff** | Sudden absurd reveal | Crisp practical warm + stark white (`#E6A14D` / `#F2EFE9`) | High edge contrast, clean skin protection | Hard directional doorway backlight (`3800K`), clean natural-warm skin fill |
| **4. Aftermath** | Deadpan residue | Desaturated cool neutral (`#414952` / `#9A9E9F`) | Soft open shadows, quiet contrast | Diffused natural daylight falloff, zero saturated neon wash |

**Color continuity checks:** Name one **color motif** that transforms from setup to payoff (e.g., cold fluorescent cyan giving way to warm counter amber), keep human skin tones natural (`avoid heavy orange/green skin cast`), and keep NLE subtitle zones readable.

---

## 5. Independent Creative QA Checklist (独立创意导演审校)

Run this 6-point director audit **separately** from `scripts/lint_prompt_doc.py` before final delivery:

1. **Anti-Mediocrity**: Did we reject the generic chronological default in favor of a sharper visual thesis?
2. **Three-Jobs Test**: Does every single shot change emotion, advance information, or raise pressure?
3. **Three-Detail Grounding**: Does each key shot carry concrete environmental pressure + body micro-action + sound/motif anchor (zero `"cinematic"` / `"stunning"` filler)?
4. **Motivated Camera (`references/camera-language.md`)**: Does every camera move answer *"what changed?"*—or stay intentionally locked off?
5. **Rhythm & Pause**: Do shot lengths step smoothly with a clear breath/pause before peak payoff and zero consecutive redundant beats?
6. **Color & Spatial Continuity**: Do screen direction, eye-trace, and the micro color script hold coherently across every cut?

---

*Distilled and adapted for Vidframe from [`smixs/visual-skills`](https://github.com/smixs/visual-skills) (`video/references/dramaturgy.md`, Serge Shima, CC BY 4.0 — attribution required), [`cajias/agentic-video-skills`](https://github.com/cajias/agentic-video-skills) (`plugins/cinematic-director`, MIT License), and [`Benitoow/cinema-skills`](https://github.com/Benitoow/cinema-skills) (`skills/color-script` & `skills/cut-list`, MIT License).*
