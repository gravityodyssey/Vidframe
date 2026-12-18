# Still vs. Video Rules, Time-State, 3D Logic & Hybrid Asset Protection

Internal pre-generation verification rules distilled from real AI image/video failures. Run internally scaled to task complexity—skip heavy multi-layer checks on simple single-beat requests and never dump raw checklists onto the user.

---

## 1. Shot Time-State Management (五段镜头时间状态管理)

Before writing a start frame, video prompt, or optional end frame, separate the shot internally into five time states:

1. **Initial State (`t = 0.00s`)** — Exact starting posture, spacing, environment, and already-present cues.
2. **Action Initiation** — First physical trigger or camera start.
3. **Action Development** — Travel, interaction, escalation, or state transition.
4. **Climax** — Peak physical impact, transformation, reveal, or emotional turn.
5. **Final State** — Ending posture, changed environment/prop state, and closing composition (maps to optional End Frame).

### Non-Negotiable First-Frame Law
- **First frame = `Initial State (t = 0.00s)` ONLY.**
- **Forbid premature spoilers**: Never write unoccurred actions, collisions, destruction, explosions, prop triggers, costume swaps, late character/object entrances, or event outcomes into Frame 0.
- **Allow present foreshadowing**: Already-existing hazards, environmental clues, distant threats, and physical runway/clear space for upcoming action belong in Frame 0.
- **Never copy storyboard prose verbatim into a still prompt**: A storyboard summarizes `Initial -> Climax -> Final`; a still prompt must freeze ONLY `t = 0.00s`.

### Still-Frame vs. Video Split

| Dimension | Still-Frame Prompt (`首帧静态prompt` · `t = 0.00s`) | Video Prompt (`视频prompt` · `0.00s -> End`) |
| --- | --- | --- |
| **Time scope** | Single frozen instant (`Initial State`); optional End Frame freezes `Final State` | `Action Initiation -> Development -> Climax -> Final State` |
| **Pose & gravity** | Grounded weight or poised starting stance, clear contact shadows, distinct separate silhouettes | Launches, impacts, collapses, prop triggers, transformations, door slams |
| **Crowd & NPCs** | Well-spaced calm figures in natural proportions clear of extreme edge stretch | Coordinated multi-layer reactions synced to hero peak beats |
| **Optical language** | Stylized lenses (`16mm`, `14mm`, `fisheye`) paired with proportion locks inside safe zone (`x 15%–85%`) | Recoil tremor, speed-ramp, crane/orbital arcs, rack focus, optical zoom shifts |
| **Avoid** | Video timestamps (`0.00s to 2.00s`), `distortion`, `warped`, `chaotic crowd`, `mid-air flying limb`, `motion-blurred people` | Dead-freezing interactive props at frame 0 just to avoid clipping |

### Preserving Stylized Lenses & Surgical Revisions
- **Do not strip stylized lenses** when fixing edge warping: remove warp-inviting words (`distortion`, `warped`), constrain lens curvature to architecture/terrain, and place subjects inside the optical safe zone with explicit natural proportion locks.
- **Surgical revision**: When framing/lens feel works and only one entity fails, keep camera angle, focal length, lighting, and layout verbatim; patch only the failing entity.

---

## 2. 3D Space, Gravity & Motion Logic Verification (三维空间与运动逻辑核验)

Before authoring an action, chase, interaction, or complex spatial shot, verify 9 physical facts internally:

1. **Terrain elevation & gravity vector**: Which side is uphill vs. downhill? Enforce authentic gravity (never let a downhill rider spawn in a valley and slide uphill toward camera).
2. **Subject start & target positions**: Where does the subject begin at `t = 0.00s` and where must they end?
3. **Body orientation & eye-line direction**: Where do torso and gaze point at `t = 0.00s`?
4. **Actual travel vector**: Does travel direction match body/board/vehicle heading and slope gravity?
5. **Vehicle & equipment heading**: Do wheels, skis, boards, or props point cleanly along the travel path?
6. **Opponents & secondary moving subjects**: Are pursuer and pursued moving along coherent vectors (no accidental opposite-direction head-on collision when staging a chase)?
7. **Camera position, optical axis & travel direction**: If camera rides ahead looking back uphill at a chase, both pursuer and pursued face toward camera downhill—never mix a front-facing pursuer with a rear-facing fleeing hero.
8. **Screen projection & spatial depth**: Do midground/background terrain cues (peaks, cliffs, corridor walls, street depth) prevent unintended flat-plain compression at ultra-low camera heights?
9. **Composition headroom for upcoming motion**: Does Frame 0 leave enough runway, limb clearance, and top/side headroom for the planned gesture, entrance, or camera sweep?

### 3D Physical Solidity & Occlusion
- **Transparent-barrier occlusion**: For glass doors/windows/cabinets, state explicitly which 3D side limbs and props remain on.
- **Exact prop inventory**: Count real handles/props visible in Frame 0; never invent phantom handles or duplicate a moving prop across opposite frame corners (`防道具合二为一`).
- **Remaining movement headroom**: Measure unobstructed travel gap before driving motion (e.g., push an already-open door further outward toward bumpers rather than dead-freezing it or clipping inward across bodies).
- **Visible exit cavity (`先验洞口，再写下落`)**: Never drop objects through sealed glass/containers unless an open chute/exit is visibly present in Frame 0.

---

## 3. Hybrid Visual Style & Character Asset Protection (混合视觉风格与角色资产保护)

When blending live-action/photorealistic environments with stylized, mascot, animated, or non-human characters, manage **six visual layers independently**:

1. **Environment realism** (authentic terrain, architecture, atmosphere, weather)
2. **Character design** (silhouette, facial geometry, stylized anatomy, signature markings)
3. **Character proportions** (height ratio, head-to-body ratio, compact/stylized limbs)
4. **Material rendering** (plush, matte vinyl, painted metal, coarse weave, scarred CG hide vs. skin)
5. **Lighting integration** (shared key direction, rim light, bounce fill, grounded contact shadows)
6. **Motion physics** (weight, inertia, recoil, secondary cloth/particle response)

### Asset-Fidelity Rules
- **Photorealistic environments must NEVER overwrite stylized character design**: Explicitly anchor defining stylized silhouettes, contours, facial markings, materials, and wardrobe details—and guard against realistic biological drift when needed (e.g., preventing a stylized creature from reverting to generic realistic wildlife).
- **View-matched reference selection**: Match each shot's camera angle to the most informative reference view (front, 3/4, pure profile, rear). When a character's core identity lives in profile or 3/4 silhouette, avoid forcing an unanchored extreme angle that erases signature contours; never wire whole multi-view turnarounds blindly into incompatible framing without specifying which view/features lock.
- **Non-standard body proportion assessment**: For short-limbed, chibi, plush, or non-human proportions, evaluate whether tight cropping, occlusion, or extreme wide perspective will cause the model to hallucinate standard adult human limbs/legs. Keep proportion anchors visible when drift risk is high—while **preserving full creative freedom** to use close-ups, partial framing, or stylized angles whenever intentionally designed and protected.
- **Surface realism & focus control**: Counter greasy/plastic AI sheen with explicit dry matte/fabric/material finishes; when foreground particles or props rush past a key subject, lock aperture and focus explicitly (`e.g., T4.0 pinned on subject eyes/face, zero autofocus hunting`).

---

## 4. Visual Information Priority (P0–P4) & Multi-Layer Seeding

For complex shots, rank elements internally before writing prompts:
- **P0 — Core narrative event**: The irreversible beat or reveal that justifies the shot.
- **P1 — Primary subject & essential interaction**: Unmistakable hero/opponent identity, contact, and spatial clarity.
- **P2 — Supporting action**: Secondary gestures, follow-through, minor reactions.
- **P3 — Environmental & physical feedback**: Snow plumes, dust rings, reflections, wind flutter, light flicker.
- **P4 — Decorative detail**: Extra atmospheric motes, distant background polish.

**Budget triage rule:** Whenever model capacity, slot count, or shot duration is tight, cut or simplify from `P4 -> P3 -> P2` first—**never sacrifice `P0` or `P1`**.

### Seeding & Eye-Line Discipline
- **Seed only `t = 0.00s` layers**: Place already-present reactive bystanders, props, or background life calmly inside Frame 0 with separated silhouettes, then trigger timestamped reactions in video. Do not conjure late-entering props into Frame 0 (let late entrances arrive cleanly on-time in video).
- **In-scene eye-lines**: Reserve direct-to-lens stares for motivated hooks, complicity, or payoffs; keep mid-action gazes locked on in-scene targets, paths, or partners.
