# Vidframe Camera Language & Move Vocabulary (OPTICS / CAMERA Guide)

Executable cinematography and camera-movement guide for Seedance 2.5 and AI I2V `OPTICS / CAMERA` blocks.

Use this vocabulary after deciding what the viewer needs to see. The detailed move fields below apply to executable video prompts. A concise shooting script may describe a static frame or a change in framing without filling every field.

**Core principle:** *An adjective makes the model guess; a sealed camera instruction tells it what to do.* Never write vague filler (`"cinematic gliding camera"`, `"dynamic movement"`). Always seal every camera choice with exact physical parameters: `Move Type + Direction + Start → End + Speed + Trigger + What Stays Still`.

> **Scope boundary:** This guide governs **motivated move selection and camera grammar**. For optical safe zones, fisheye proportion locks, 3D transparent-barrier occlusion, anti-clipping headroom, and 3-layer blocking, read [`references/still-vs-video-rules.md`](still-vs-video-rules.md).

---

## 1. The 9 Look-Alike Camera Pairs (防混淆运镜对照表)

Most AI camera drift happens because two moves look similar in prose while moving physically differently:

| Pair | True Physical Difference | How to Seal It in `OPTICS / CAMERA` |
| --- | --- | --- |
| **Pan vs. Truck** | **Pan** rotates horizontally in place (turns head); **Truck** translates the whole camera sideways (steps sideways). | Write `"pivots left in place"` (pan) vs. `"slides laterally left along counter, foreground edges racing past"` (truck). |
| **Tilt vs. Pedestal** | **Tilt** pitches up/down from a fixed height; **Pedestal** raises/lowers the whole camera with lens level. | Use **Tilt** (`boots → face`); use **Pedestal** (`rises 40 cm vertically over desk lip, horizon level`). |
| **Zoom vs. Dolly** | **Zoom** changes focal length only (uniform scaling); **Dolly** moves the camera through 3D space (foreground/background parallax shifts). | Specify `"optical focal zoom 35mm → 70mm, camera position locked"` vs. `"physical dolly push-in, foreground edge slides clear"`. |
| **Handheld vs. Gimbal** | Same travel path, opposite motion texture: **Handheld** keeps operator breath/footsteps; **Gimbal** smooths footsteps while keeping inertia. | Specify `"restrained shoulder-rig handheld with subtle operator breathing"` vs. `"stabilized gimbal follow with smooth inertial settle"`. |
| **Crane/Jib vs. Pedestal** | **Crane** swings along an arc (height, distance, and downward pitch all change together); **Pedestal** moves strictly vertically. | Use **Crane** to open a vast space; use **Pedestal** purely to clear a foreground obstacle. |
| **POV vs. FPV** | **POV** borrows a character's eyes (can be static); **FPV** is flight physics (route, bank angle, speed, altitude). | Write `"first-person eye-level POV with subtle head turn"` vs. `"low FPV skim diving through doorway without clipping"`. |
| **Barrel Roll vs. Dutch Angle** | **Barrel Roll** continuously rotates the horizon; **Dutch Angle** tilts once and holds steady. | State exact roll direction/angle/end state (`"15° slow clockwise roll settling level"`) vs. `"held 12° Dutch cant"`. |
| **Dolly Zoom vs. Plain Zoom** | **Dolly Zoom** travels one way while zooming the opposite way (subject keeps scale, background stretches/crushes). | Anchor a deep corridor/doorframe: `"dolly pulls back while lens zooms in 24mm → 50mm, subject scale held constant"`. |
| **Long Take vs. Slow Motion** | **Long Take** means zero edits (`single continuous shot, no cuts`); **Slow Motion** alters playback speed and can still cut. | Never mix terms; write `"single continuous unedited shot"` separately from `"speed-ramp into 0.5x slow motion"`. |

---

## 2. 22-Move AI-Executable Vocabulary (22 种运镜词典)

Do **not** cycle through moves as a template. A locked-off frame can outperform a crane.

### 12 Basic Moves

| Move | Physical Behavior & Best Use | Essential Prompt Lock |
| --- | --- | --- |
| **1. Static / Locked-Off** | Zero camera travel/rotation; world & acting carry the beat (dialogue, deadpan comedy, impact hold). | State `"locked tripod, position and framing strictly static"` so AI doesn't add micro-3% float. |
| **2. Pan** | Horizontal pivot in place (reveal off-frame threat, survey space, link two speakers). | State `left/right`, exact start anchor, and exact stop target. |
| **3. Whip Pan** | Ultra-fast horizontal blur snap between reaction/exit or edit bridge. | Name exact `from -> to` targets and `"settles cleanly without overshoot"`. |
| **4. Tilt** | Vertical pitch in place (boots to hero face, tall architecture, detail reveal). | Specify `"tilts up/down from [start] to [end], camera base fixed"`. |
| **5. Zoom** | Focal-length change without moving camera (comic punch via crash zoom; detail tightening). | Specify `"slow optical zoom"` or `"crisp crash zoom"` + start/end subject framing. |
| **6. Rack Focus** | Shifts sharp plane from foreground to deep background (or reverse) to pass narrative attention. | Explicitly pair with depth separation (`T2.0–T2.8`); ban accidental hunting elsewhere. |
| **7. Dolly Push-In** | Camera advances physically toward subject with genuine parallax (decision, realization, pressure). | State `"slow physical push-in"` + exact trigger moment and stop framing (e.g., MCU). |
| **8. Dolly Pull-Out** | Camera retreats physically to reveal isolation, scale, or true context around subject. | Define what new environment/bystanders enter frame by the end timestamp. |
| **9. Truck (Lateral Slide)** | Camera translates sideways parallel to subject/counter (cross-frame walk, reveals behind pillars). | Name direction + parallax foreground object sliding past lens edge. |
| **10. Tracking / Follow** | Moves alongside, behind, or leading a traveling character at matched or offset speed. | State exact relative side (`leading 1.2m ahead` / `three-quarter rear follow`). |
| **11. Pedestal** | Vertical lift/drop keeping horizon level (rising over counter/crowd to reveal hidden subject). | Explicitly lock `"horizon remains strictly level"` so it doesn't tilt. |
| **12. Orbit (Arc)** | Curves horizontally around subject while rotating background (confrontation, hero turn, product shape). | Specify fraction + direction (`"20° counterclockwise chest-height arc"`), never vague `"360 spin"`. |

### 10 Advanced Moves

| Move | Physical Behavior & Best Use | Essential Prompt Lock |
| --- | --- | --- |
| **13. Handheld** | Organic human operator micro-weight (documentary, backstage, rising panic). | Calibrate intensity (`"restrained documentary handheld, face always legible"`). |
| **14. Gimbal Follow** | Liquid floating follow through doorways/corridors (walk-and-talk, continuous entrance). | State distance, height, and smooth inertial deceleration on stop. |
| **15. Crane / Jib** | Sweeping mechanical arc lifting + pitching down (ceremony, grand scale, finale release). | Write exact height delta (`eye-level -> 3.5m high`) and final wide state. |
| **16. Drone / Aerial** | Elevated exterior flight revealing architecture, traffic, or terrain scale. | Specify altitude, downward pitch (`45°`), flight speed, and lock target. |
| **17. POV (First-Person)** | Subjective eye-line of character (clue discovery, bodycam, operating gear). | Add visible body/hand edge or subtle head turn; keep foreground hands clear of clipping. |
| **18. FPV** | Agile skimming flight route (chases, doorway skim transitions). | Bound bank angle (`max 25° bank`) and keep solid obstacle clearance. |
| **19. Dutch Angle** | Static tilted horizon (`10°–20°`) signaling unease, power skew, or absurdity. | Specify exact tilt degree and `"held steady"`—never wobble randomly. |
| **20. Barrel Roll** | Horizon rotates around Z-axis (vertigo, fainting, surreal transition). | State subtle vs. full roll (`"slow 15° tilt"` vs. `"180° roll"`), speed, and end stop. |
| **21. Dolly Zoom** | Counter-tracking push/pull + opposite zoom (sudden dread, realization shock). | Requires deep background geometry (corridor, neon street, shelving aisles). |
| **22. Staged Long Take** | Uncut continuous multi-beat choreography (`single continuous shot, no cuts`). | Plot subject blocking first, then max 2 camera phases tied to clear physical triggers. |

---

## 3. Pick by Feeling & Scene Task (情绪与场景任务选镜速查)

Never pick a camera move because it "looks cool." Choose strictly from what changes inside the story or viewer:

### Choose by Feeling

| Desired Feeling | Primary Choice | Watch Out For |
| --- | --- | --- |
| **Calm, deadpan, objective** | Static / Locked-Off | Don't add restless micro-drift when performance/composition already holds. |
| **Intimate, dawning decision** | Slow Dolly Push-In | Keep travel modest; land cleanly on the emotional beat or eye shift. |
| **Tense, suspicious, pressured** | Slow Push, Slow Zoom, or Small Orbit | Pick **one** move—never combine all three in a 5s shot. |
| **Lonely, abandoned, comedic reveal** | Slow Pull-Out | End frame must reveal surrounding emptiness or context that flips the meaning. |
| **Suspense / off-frame discovery** | Pan, Tilt, or Rack Focus | Name what stays hidden first and the exact second the reveal settles. |
| **Sudden shock or comedic snap** | Whip Pan, Fast Push, or Crash Zoom | Lock crisp start/end targets and settle immediately (zero mushy bounce). |
| **Raw documentary / bodycam** | Restrained Handheld or POV | Keep subject eyes/lips readable; escalate shake only when physical chaos erupts. |
| **Awe, power, towering scale** | Tilt Up, Pedestal Up, or Crane | Tilt shows vertical height; Pedestal clears foreground cover; Crane opens full space. |
| **Psychological dread / world closing in** | Dolly Zoom or Tight Orbit | Anchor deep background cues (aisles, doorframe, neon corridor). |

### Choose by Scene Task (Default vs. Upgrade)

| Scene Task | Default (Safe & Clean) | Motivated Upgrade |
| --- | --- | --- |
| **Key spoken line / monologue** | Static locked-off | Subtle push-in starting strictly at the emotional turn |
| **Two-person dialogue** | Static two-shot or clean singles | Rack focus passing between foreground/background depths |
| **Character crossing frame** | Lateral Truck | Side tracking with foreground parallax (pillars, shelves, glass) |
| **Clue / prop discovery** | Tilt, Pan, or Rack Focus | Slow push for gradual realization; whip/crash zoom for comic shock |
| **Hero / boss entrance** | Low-angle Tilt Up or Pedestal | Two-phase recoil + speed-ramped closing glide (`still-vs-video-rules.md §3`) |
| **Product / counter handoff** | Static or Rack Focus | Short `15°–25°` arc to catch texture/edge light (keep T4.0 on hero/label) |
| **Scene exit / aftermath** | Static hold after exit | Slow pull-out leaving the character small inside empty space |

**Fastest Decision Gate:**
- Performance carries the beat on its own → **Static**
- Internal shift inside character → **Push-In**
- Environment re-contextualizes character → **Pull-Out**
- New info is off-frame → **Pan / Tilt** | Already in-frame at another depth → **Rack Focus**

---

## 4. Translating Terminology into Executable Visual Instructions (摄影术语 → 可执行视觉指令)

Keep standard cinematography terminology and rig references as concise shorthand, **but never rely solely on equipment brands, director names, film titles, or music-video references** (`e.g., "MRMC Bolt", "Technocrane", "Spielberg oner", "HUMBLE. crane"`) to communicate complex motion—AI video models cannot reliably translate brand/title shorthand into exact pixel motion on their own.

### 8-Parameter Executable Expansion (For Complex Moves)
Whenever a shot requires complex movement, translate the move into concrete physical & optical facts inside `OPTICS / CAMERA` and `FIRST FRAME AND BLOCKING`:
1. **Starting composition (`起始构图`)**: Initial shot size, subject placement, horizon pitch.
2. **Camera initial position (`摄影机初始位置`)**: Mounting height, distance, and side relative to subject.
3. **Actual camera trajectory (`摄影机实际运动轨迹`)**: Physical 3D path (`dive`, `135° rising circular arc`, `lateral truck`, `forward push`), direction, and obstacle clearance.
4. **Subject screen-position change (`主体在画面中的位置变化`)**: Whether subject stays mathematically pinned dead-center, swells from wide to MCU, or exits a specific frame edge.
5. **Background parallax & perspective shift (`背景视差与透视变化`)**: How foreground/background planes slide, stretch, compress, or whip-blur around the subject.
6. **Acceleration, deceleration & dead-stop holds (`加速度、减速度与停顿`)**: Exact timestamps of bursts, speed-ramps, and zero-overshoot static holds.
7. **Focal-length change (`焦距变化`)**: Fixed prime vs. optical zoom range (`e.g., 135mm -> 24mm` counter-zoom, `24mm -> 85mm` snap-zoom).
8. **Final composition (`最终构图`)**: Ending shot size, horizon state, and focus plane.

### Simple-Shot Sealed Baseline & Optional Multi-Phase Moves
- For straightforward shots, keep `OPTICS / CAMERA` lean: **Lens & T-stop + Mount height/pitch + Move & direction + Start -> End framing + Holds/Fixed elements**.
- **Optional two-phase kinetic move** *(use only when genre/beat calls for impact burst—never as a default)*: pair a brief real-time impact recoil/burst (`0.00–0.55s`) with a motivated speed-ramped closing glide or orbital arc that changes subject scale meaningfully instead of matching subject speed passively.
- **Aspect-ratio physics (`9:16` vs. `16:9`)**:
  - **Vertical `9:16`**: Vertical travel (**Tilt, Pedestal, Crane**) and Z-depth moves (**Dolly Push-In / Pull-Out**) read strongly; lateral trucks need center-safe blocking clear of top/bottom UI overlays.
  - **Horizontal `16:9` / `4:3`**: Lateral **Truck**, **Orbit**, wide **Pull-Outs**, and deep **Dolly Zooms** maximize horizontal parallax.

---

## 5. Film-Wide Shot Differentiation & Style Neutrality (全片镜头差异化与审美中立)

For multi-shot films, audit the shot list internally across **10 differentiation axes**:
1. **Shot size (`景别`)**
2. **Focal length (`焦段`)**
3. **Camera height (`机位高度`)**
4. **Viewing direction (`观察方向`)**
5. **Subject composition placement (`主体构图位置`)**
6. **Camera trajectory (`摄影机运动轨迹`)**
7. **Speed change (`镜头速度变化`)**
8. **Action type (`动作类型`)**
9. **Visual climax (`视觉高潮`)**
10. **Narrative function (`镜头叙事功能`)**

### Differentiation & Restraint Rules
- **Eliminate unmotivated repetition**: Flag consecutive or cross-scene shots that accidentally recycle the exact same viewing angle, diagonal slope/entry vector, framing template, or action climax without dramatic purpose.
- **Protect intentional repetition**: Explicitly **allow** motivated visual motifs, symmetrical bookends, rhythmic parallel cuts, deadpan repetition, and static locked-off shots whenever they serve emotion, theme, or rhythm.
- **Anti-default aesthetic law**: Never treat high-speed FPV, heavy orbits, wide-angle distortion, Dutch angles, rapid crash-zooms, or any single signature technique as default quality. Quiet static minimalism in an emotional drama, restrained editorial glides in a fashion film, and kinetic wide-angle moves in extreme sports are equally valid—**camera language obeys genre, character emotion, narrative intent, and visual style**.

---

*Distilled and adapted for Seedance 2.5 / Vidframe AI cinema production from [`AustinZ21/cinematic-skills`](https://github.com/AustinZ21/cinematic-skills) (`skills/shot-director`, MIT License; move vocabulary adapted from [@AdrianPunk115](https://x.com/AdrianPunk115)).*
