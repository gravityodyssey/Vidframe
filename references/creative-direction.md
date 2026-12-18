# Vidframe Creative Direction, Color Script & Rhythm Guide

## 摄影构思

从本片要留下的印象出发，选取能改变观众理解的观察位置。草稿已经写出镜号时也先区分必留内容与暂拟拍法。若有多种拍法，内部比较它们让观众看见、误判或错过什么，选最合适的一种。无需固定风格选单或向用户展示推演。

- 品牌 TVC 先找品牌与事件的联系。时装片对照商品图和上身图，找出穿着后最值得看的轮廓、材质或结构。让身体动作、光线和背景使它可读，核对关键瞬间是否被遮挡、裁掉或一闪而过。替换商品仍无差别时，调整动作或构图。保留客户要求的商品证据与落版时间。
- 剧情看观众与角色各自何时知情。决定信息在镜内变化、切后揭示还是由画外声带入。切换前后比较注意力、空间关系、情绪或节奏的变化。道具出现不自动获得特写。
- 复核时试删一镜，判断会失去什么。无损可合并或删除，锁定镜头保留。若沿用草稿的全部切点，确认每次切换仍有作用。检查合并后的动作时长、视线、方向和总时长。简稿只写影响执行的选择。

## 剧情与连载

先找人物在这场戏里想从谁那里得到什么、为何现在行动、关系和障碍使哪种选择有代价。把“接着发生”换成“因为他这样选，对方只好……”。升级可来自失去退路或关系变化。用动作、回避与潜台词显示情绪转折。开场可用人物习惯、异常细节、气氛或视觉吸引，无固定秒数、幕数、高潮或反转。

悬疑分开记录观众和双方何时得知线索。观众先知产生戏剧反讽，后知要有回看成立的伏笔。例如甲说没来过，却顺手抬起卡住的门把；乙只看到门开，下一场不能直接指认。双人戏可先同框建立轴线，再由听者反应改变权力。荒诞喜剧让角色认真维护错误前提，生活流或情感戏可停在未回答的动作。伪纪录片考虑拍摄者能否在场。非线性剪辑分开事件顺序与揭示顺序，转场用动作、声音或视线接力。商业剧情用商品改变解决办法，移去商品再看因果是否成立。

## 跨镜状态追踪与双向修改传播（内部机制）

单镜修改或多镜串联时，在内部逐镜追踪以下 **10 项末态状态**（与前镜衔接核对 `末态 → 变化依据 → 下镜初态`；续集同步回查前集事实与未兑现承诺；仅在多人多时线难以追踪时才输出对照表）：
1. **角色位置**（含知情范围与交接物体时哪只手何时松开）
2. **角色朝向**（含屏幕运动方向、轴线与视线）
3. **角色服装**（含脸、发型、体型、声线与战损/状态）
4. **道具持有与消耗状态**（归属、位置、开合、已触发或已销毁）
5. **对手存在与行动状态**（在场、被困、退场或追击矢量）
6. **环境变化**（破坏痕迹、地形段位、天气或路径改变）
7. **运动速度**（静止、缓行、冲刺、腾空、急停等动作相位）
8. **情绪状态**（含情绪余量与人物关系变化）
9. **光影条件**（时间段、色温、主光方向与天气氛围）
10. **尾帧构图**（景别、焦点落点与出画方向）

**双向修改传播规则**：任意镜头改动时，内部先分析上下游影响再动笔：
- **向前检查**：补齐或修正必要的铺垫、起因、道具来源与入画衔接（避免下游出现无源头的变化）。
- **向后检查**：沿时间线逐镜向下核查，直到该状态被下一次明确事件（如换装、对手退场、切场）覆盖为止。
- **同步清单**：将受影响项同步更新至脚本、分镜表、资产引用（含禁连项）、首尾帧 Prompt、视频 Prompt 及生成节点依赖关系。
- **严禁无故重写未受影响的镜头**；刻意剪辑断裂须让观众读懂意图。

以下广告发散、节奏和 QA 是可选工具，按任务复杂度启用，只用与本片目标有关的条目。

## 1. Optional Phase 1.2 — Visual Thesis & Anti-Mediocrity Divergence

**When to run:** Fresh storyboard concepts from scratch, or whenever the user wants to elevate a flat/predictable draft. **Skip** for surgical single-shot edits, mechanical defect fixes, or `apparel` showcase mode.

### A. Compare treatments when useful

Use the perspective and timing decisions in 摄影构思. Derive alternatives from this brief and its constraints.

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

When tightening a commercial, try giving each shot **at least one** dramatic job—if it performs none (`"pretty establishing shot"` or `"generic product spin"`), cut or merge it:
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
- **Spatial geography lock**: For classical coverage keep left-to-right screen direction, threat/exit vector, and eye-line matches consistent across cuts (`e.g., Customer enters left-to-right; Clerk faces left behind steel counter; Exit door stays frame-left`). Never trade spatial readability for random whip-pans.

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

### D. Action Complexity & Three-Layer Duration Budget (动作复杂度与三层时长预算)

Never conflate how long a shot runs in the final edit with how much physical time an AI video generator needs to execute clean physics. Manage three durations independently:

1. **AI Generation Duration (`AI 生成画布时长`)**: The raw clip length requested from the generator (e.g., `5s`, `6s`, `8s`, `10s`), sized for clean acceleration, inertia, and tail settle.
2. **Usable Action Duration (`有效动作时长`)**: The clean core window inside the generated clip where action, lip-sync, or camera geometry holds without early-start artifacts or tail drift.
3. **Final Editorial Duration (`成片剪辑时长`)**: The trimmed duration placed on the NLE timeline (e.g., cutting `2.8s` of peak action out of a `6s` generation, or speed-ramping in post).

**Feasibility check (internal):** Before locking a shot's generation duration, weigh 6 complexity drivers: **action count**, **active subject count**, **state transitions** (e.g., prop trigger, costume swap, trap), **camera trajectory complexity**, **physical interactions/collisions**, and **intentional pause / dead-stop holds**.

**Over-budget resolution (never mechanically cram all beats into a fixed short clip):**
- **Extend AI Generation Duration** (e.g., `5s → 6s–8s`) so beats breathe and NLE trims the best window.
- **Split into two shots** when one clip tries to carry two distinct climaxes or contradictory camera geometries.
- **Drop lower-priority `P2–P4` beats** (`references/still-vs-video-rules.md §4`) to protect `P0`/`P1`.
- **Defer speed-ramps, impact flashes, or tight whip-cuts to NLE post-production** rather than forcing fragile micro-timings inside a single I2V pass.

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
4. **Motivated & Differentiated Camera (`references/camera-language.md §4–5`)**: Does every camera move translate complex maneuvers into executable geometry, avoid unmotivated composition/action repetition across the film, and serve the scene's genre/emotion (including staying locked off when stillness serves the beat)?
5. **Rhythm, Pause & Duration Budget**: Do shot lengths step smoothly with a clear breath/pause before peak payoff, realistic three-layer duration budgets (`AI Generation / Usable Action / Final Editorial`), and zero mechanically crammed beats?
6. **Cross-Shot State & Color Continuity**: Do all 10 end-of-shot states, bidirectional revision propagation, eye-trace, and the micro color script hold coherently across every cut?

---

*Distilled and adapted for Vidframe from [`smixs/visual-skills`](https://github.com/smixs/visual-skills) (`video/references/dramaturgy.md`, Serge Shima, CC BY 4.0 — attribution required), [`cajias/agentic-video-skills`](https://github.com/cajias/agentic-video-skills) (`plugins/cinematic-director`, MIT License), and [`Benitoow/cinema-skills`](https://github.com/Benitoow/cinema-skills) (`skills/color-script` & `skills/cut-list`, MIT License).*
