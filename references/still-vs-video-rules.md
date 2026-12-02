# Still vs. Video Rules, Physical Solidity & Dynamic Camera Design

Rules distilled from real I2V production failures so first frames generate cleanly and video motion carries genuine cinematic weight.

## 1. Still-Frame vs. Video Prompt Split

Never copy-paste video-motion language into a still-frame prompt.

| Dimension | Still-Frame Prompt (`首帧静态prompt`) | Video Prompt (`视频prompt`) |
| --- | --- | --- |
| **Pose & gravity** | Planted feet, balanced weight, clear hand grips, distinct separate silhouettes | Kicks, lunges, collapses, door slams, swift arm releases, avalanches |
| **Crowd & NPCs** | Well-spaced candid figures in natural proportions (`distinct separate silhouettes`), kept clear of extreme corner stretch | Coordinated multi-layer crowd reactions (filming on phones, stepping back, traffic creeping) |
| **Optical language** | Keep stylized lenses (`16mm fisheye`, `18mm ultra-wide`) when creatively required, paired with explicit natural human proportion locks inside the optical safe zone (`x 15%–85%`) | Add camera shake, recoil tremor, speed-ramp, crane/dolly arcs, rotor vibration, exposure auto-gain |
| **Forbidden/risky terms** | Avoid `distortion`, `warped`, `chaotic crowd`, `mid-air flying limb`, `motion-blurred people` | Avoid freezing interactive props completely static in frame 0 just to avoid clipping |

### Preserving Stylized Lenses Without Breaking NPC Anatomy

Do **not** strip stylized lens choices (`fisheye`, `ultra-wide`) when fixing distorted humans. Instead:
1. Remove trigger words that invite anatomical warping (`distortion`, `heavy barrel warp across people`).
2. Keep the stylized lens (`16mm ultra-wide fisheye chest-mounted body-worn camera`) and constrain curvature to architecture (`showing subtle curved corridor walls and doorframe edges while keeping natural human body proportions`).
3. Place human subjects explicitly inside the optical safe zone (`x 16%–44%, y 20%–92%`, `both feet planted firmly on the concrete floor`).

### Surgical Revision Protocol

When the user says a first version had great lens feel/framing and only wants localized fixes (e.g., deformed background NPCs):
- Keep the exact camera angle, focal length, lighting, and hero layout verbatim from the preferred draft.
- Patch only the failing entities (spacing, stance, grounded contact, clear silhouettes).
- Never delete background life entirely or change lens angle unless the user requests a new composition.

## 2. 3D Physical Occlusion & Unobstructed Momentum

Before writing an I2V prompt from a fixed start frame, inspect the start-frame image for three physical facts:

1. **Transparent-barrier occlusion**: If hands interact with glass doors, windows, or display cabinets, state explicitly which 3D side the forearm and hand stay on (`right forearm and hand remain strictly on the interior aisle side of the left glass pane`).
2. **Exact prop inventory**: Count real handles, bars, and props visible in the start frame. Never invent extra handles (e.g., spawning a second low door handle for a short character when the door only has one adult-height pull bar—describe the character pushing the solid lower metal stile instead).
3. **Remaining movement headroom (Never dead-freeze props)**:
   - **Anti-pattern**: Start frame shows doors already open `~78°`; prompt overcorrects with *"keep doors completely wide open shifting only a fraction"* and the character passively drops their arm. Result: dead stroll with zero impact.
   - **Positive pattern**: Measure the remaining physical gap (`~78°` open still leaves `15°–25°` before touching flanking cabinets). Drive explosive motion **strictly in the unobstructed outward direction** (`SHOVE both open glass doors violently FURTHER OUTWARD 78° -> 102° until the metal frames slam into the cabinet bumpers with a crisp 2–3° elastic rebound`), while forbidding inward closing across bodies.

## 3. High-Impact Two-Phase Camera Choreography

A constant-speed level dolly matching subject walking speed neutralizes scale change and kills visual punch. For heroic entrances or peak beats, design a **two-phase camera move**:

- **Phase 1 — Impact Burst (`0.00–0.55s`, real-time cadence)**:
  - Mount a wide prime low (`24mm–28mm` at `40–50 cm` height tilted slightly upward).
  - Sync a brief shockwave micro-tremor and crisp backward snap-recoil directly to the physical impact (door slam into stops, heavy boot stomp, twilight flare sweep, shaking dust motes).
- **Phase 2 — Speed-Ramped Closing Glide (`0.55–5.00s`, commanding slow-motion swagger)**:
  - Speed-ramp smoothly from burst into muscular slow motion.
  - Track backward along a subtle rising arc (`45 cm -> 70 cm` height with `~6°` upward pitch) **slightly slower than the subjects' forward stride** so they actively close distance on the wide-angle lens—swelling from doorway full-body scale into an imposing cowboy-shot two-shot while foreground props (e.g., heavy buckets) heft sharply higher.

## 4. Multi-Layer Cinematic Blocking (With Restraint)

Think like a film director blocking three layers simultaneously:
1. **Primary action**: Hero movement, weight transfer, decisive prop interaction.
2. **Secondary/group reaction**: Nearby officer stepping clear, clerk leaning forward tracking a swaying stack, pedestrians raising phones, adjacent passenger bracing a giant prop.
3. **Environment/prop feedback**: Vehicle suspension jolt, swaying palm fronds, alternating cruiser lightbars glinting on roofs, dust shaking off doorframes, glass reflection flashes.

**Restraint check**: Match blocking density to shot duration. A `1.2s` shock cut needs one razor-clean mechanical lunge; a `2.0–3.5s` establishing or escalation shot benefits from layered foreground/midground/background motion.

## 5. Surface Realism & Optical Focus Control

- **Eliminate greasy/plastic AI sheen**: Specify dry satin-matte flooring (`dry satin-matte dark grey terrazzo tiles with soft diffused sheen, zero wet mirror puddles`), natural neutral-warm skin pores (`free of greasy orange-red specular spill`), matte coarse wool weave, and light-absorbing short-pile velvet.
- **Prevent foreground autofocus hunting**: Whenever props rush toward camera in front of a speaking/staring hero (e.g., coins sliding down a table), stop down to `T4.0` and write an explicit `- T4.0 SUBJECT FOCUS LOCK:` pinning focus strictly on the hero's eyes and lips while keeping foreground moving props softly readable (`strictly zero rack focus, zero autofocus hunting`).
