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
4. **Visible Exit / Cavity Verification (`先验洞口，再写下落`)**:
   - Never instruct an object to drop *into* or *out of* a sealed container (e.g., a plushie dropping down a claw machine's prize chute) unless an unobstructed drop hole or chute is visibly present in Frame 0. When a cabinet is packed solid with no visible exit, keep the object safely lifted and suspended behind the sealed glass (`strictly behind the front glass, never dropping downward`) so it never clips through glass or console panels.
5. **Mascot / Short-Limb Frame-0 Pose Respect (`顺应首帧短手体态`)**:
   - For short-limbed plush mascots (`~115 cm`), never force unnatural mid-motion contortions that contradict Frame 0 (such as swinging straight hanging arms behind the back while running at high speed); keep limbs aligned with Frame 0 or use unobstructed side gestures, and never dip the camera to foot-only close-ups that crop the mascot's head out of frame.

## 3. High-Impact Two-Phase Camera Choreography

A constant-speed level dolly matching subject walking speed neutralizes scale change and kills visual punch. For heroic entrances or peak beats, design a **two-phase camera move**:

- **Phase 1 — Impact Burst (`0.00–0.55s`, real-time cadence)**:
  - Mount a wide prime low (`24mm–28mm` at `40–50 cm` height tilted slightly upward).
  - Sync a brief shockwave micro-tremor and crisp backward snap-recoil directly to the physical impact (door slam into stops, heavy boot stomp, twilight flare sweep, shaking dust motes).
- **Phase 2 — Speed-Ramped Closing Glide (`0.55–5.00s`, commanding slow-motion swagger)**:
  - Speed-ramp smoothly from burst into muscular slow motion.
  - Track backward along a subtle rising arc (`45 cm -> 70 cm` height with `~6°` upward pitch) **slightly slower than the subjects' forward stride** so they actively close distance on the wide-angle lens—swelling from doorway full-body scale into an imposing cowboy-shot two-shot while foreground props (e.g., heavy buckets) heft sharply higher.

## 4. Multi-Layer Cinematic Blocking (With Restraint)

Never let a `>= 2.0s` medium or wide shot degrade into **dead-set solo acting**—where the hero performs alone in front of frozen cardboard scenery or statue-like bystanders. Think like a film director blocking **three active layers simultaneously**, synchronized across still and video prompts:

1. **Primary action**: Hero movement, weight transfer, decisive prop interaction.
2. **Secondary/group reaction (human, patron, or animal)**: Nearby bystanders stepping clear or ducking, background store patrons spinning around wide-eyed / spilling items / raising phones to film, onlookers sipping tea unfazed for deadpan contrast, livestock/birds/dogs scattering or alerting.
3. **Environment/prop feedback**: Radial dust shockwaves, rattling carts/firewood/benches, swaying branches/banners/poles, brief marquee/signage voltage flicker, concentric water waves, falling leaves or straw, glass reflection flashes.

### Still-to-Video Seeding Rule (先埋入、再驱动)

Never conjure reactive background humans or animals out of thin air mid-shot in a video prompt, and never leave seeded background life static:
1. **Seed in Frame 0 (`首帧静态prompt`)**: Place every reactive bystander, store patron, animal, or secondary prop explicitly inside the start frame—in **calm grounded poses**, `natural human body proportions`, and `distinct separate silhouettes` tucked cleanly in mid/background zones clear of the hero's head, face, and extreme edge stretch.
2. **Trigger in Video (`FIRST FRAME AND BLOCKING`)**: Give each seeded secondary layer an explicit **timestamped reaction** synced to the hero's peak action/impact (`e.g., 0.55–1.80s background patrons spin around wide-eyed and step back while the clerk drops a coin cup`) plus physical environment feedback (`dust ring, flickering marquee, scattering birds`).
3. **Dead-Set Shot Audit (`一镜一检`)**: Before delivering any storyboard, scan every `>= 2.0s` medium or wide shot—if only the primary subject moves while background people, animals, or props sit completely inert, patch both the still frame (seeding) and video blocking (reactions + environment feedback) before linting.

**Restraint & Focus Check**: Match blocking density to shot duration and framing. Exempt tight hero close-ups or `<= 1.5s` shock inserts where background life causes clutter; for `2.0–8.0s` establishing, escalation, or commercial shots, keep secondary reactions physically separated from the hero's silhouette and pair them with a `T4.0` focus lock (`strictly zero rack focus`) so the set feels genuinely alive without stealing focus from the hero.

### In-Scene Eye-Lines & Single-Prop Integrity

- **Reserve direct lens stares strictly for hook openers and comedic/commercial payoffs**: Across middle action and escalation shots, direct characters' gazes strictly toward in-scene opponents, props, or action paths (`eye-line locked on partner/object, ZERO camera stare`). Breaking the fourth wall in every consecutive shot turns I2V action into static mugging.
- **Avoid phantom prop duplication/merging (`防道具合二为一`)**: Never draw a swinging rope/pendulum log paused at one upper corner in Frame 0 while asking the video prompt to sweep it in from the opposite side—I2V models spawn a second moving prop and merge both mid-shot. Anchor single moving props along an unobstructed existing path or use a grounded solid target instead.
- **Avoid micro-3% static camera drifts**: Unless holding a deliberate deadpan freeze beat after impact, give action shots measurable camera movement (`10–20%` push-in, `15°–22°` low orbital arc, or push-to-impact snap pull-back recoil) rather than locked tripod security-cam framing.

## 5. Surface Realism & Optical Focus Control

- **Eliminate greasy/plastic AI sheen**: Specify dry satin-matte flooring (`dry satin-matte dark grey terrazzo tiles with soft diffused sheen, zero wet mirror puddles`), natural neutral-warm skin pores (`free of greasy orange-red specular spill`), matte coarse wool weave, and light-absorbing short-pile velvet.
- **Prevent foreground autofocus hunting**: Whenever props rush toward camera in front of a speaking/staring hero (e.g., coins sliding down a table), stop down to `T4.0` and write an explicit `- T4.0 SUBJECT FOCUS LOCK:` pinning focus strictly on the hero's eyes and lips while keeping foreground moving props softly readable (`strictly zero rack focus, zero autofocus hunting`).
