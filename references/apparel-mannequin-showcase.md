# Vidframe Apparel Porcelain-Mannequin Showcase Spec (Semir / 9:16 Node Canvas)

Production prompt specification for **Semir (`森马`) & commercial brand apparel 9:16 vertical porcelain-mannequin showcase videos** built on a minimal node canvas: **5 × 9:16 still keyframes → 5 × independent I2V clips (`>= 4s` each) + 1 × 5-shot merged Seedance 2.5 reel (`13–15s`, default `15s`)**.

**Core principle:** Showcase the **hero outerwear's craftsmanship and silhouette** on a 100% rigid inanimate porcelain mannequin with strict `9:16` full-bleed geometry, track-isolated brand assets (`womenswear` vs. `menswear`), bold unmistakable motion, and bespoke non-templated 5-shot choreography.

---

## 1. Pre-Flight Input Gate

Before writing any shot:
1. **Require visual evidence**: Never invent garments when an outfit flat-lay/photo is missing—ask the user to upload the flat-lay and confirm any special requirements (`敞开/闭合`, `戴帽/落帽`, `女装/男装`).
2. **Audit every uploaded image directly**: Verify gender track, store architecture & plinth type (`circular rotating turntable` vs. `static rectangular plinth`), coat length (`cropped` / `hip-length` / `mid-thigh` / `below-knee`), belt vs. beltless waist cut, zipper/placket type, collar/hood hardware, detail swatches, inner layers, bottoms/tights, exact buckle/button counts, and bag placement.

---

## 2. Output Contract (Overrides 9-Block Cinema Format)

Output copy-paste-ready Markdown directly in this exact 3-part structure—**zero background prose, zero 9-block cinema headers (`GLOBAL STYLE / SCENE / AUDIO`), zero game-engine buzzwords (`Unreal / Octane / Raytracing`), and zero BGM, music, sound, or foley descriptions anywhere**:

1. **`### 一、5 张 9:16 静帧首帧图 Prompt`**: `首帧 01`–`首帧 05`, each with an explicit reference wiring line (`参考：...`) and one dense positive English prompt block (` ```text `).
2. **`### 二、5 条独立图生视频（I2V）Prompt`**: `视频节点 01`–`视频节点 05`, each set to **`>= 4s` (`4s`)**, written as **one action-first pure English paragraph** with **one clear primary movement**.
3. **`### 三、5 镜合并多镜直出视频 Prompt（Seedance 2.5 · 同时连首帧 01–05，设 15s · 无 BGM）`**: Global material + `ABSOLUTE RIGIDITY LOCK` header followed by `Shot 1 (0.0–3.0s)` through `Shot 5 (12.0–15.0s)` with `Hard cut.` between shots, synced 1:1 to `首帧 01–05`.

---

## 3. Dual Brand Asset Tracks (Never Cross-Contaminate)

Select the track strictly from the uploaded flat-lay, mannequin turnaround, and store reference:

| Attribute | Track A: Womenswear (`女装` · Default) | Track B: Menswear (`男装`) |
| --- | --- | --- |
| **Boutique Environment** | Warm beige travertine & lime-plaster store (`空展台精品店底图`): left arched sheer-curtain window, olive vase, curved bench, hanging rack; right warm arched niche + bronze-framed side glass | Cool concrete & brushed stainless-steel store (`男装空展台精品店底图`): grey micro-cement floor, black ceiling track lights, tall black-framed left windows + dark charcoal modular sofa + steel cube with translucent lime-green acrylic block, ceiling-hung stainless racks along raw/dark concrete back wall, right backlit fluted-glass shelving cabinet |
| **Display Base (Lower 20%, ~82% Width)** | **Motorized circular honed beige-travertine turntable** with thick cylindrical rim and warm-white recessed base underglow | **STATIC low wide rectangular matte dark charcoal-slate display plinth** layered over an asymmetric brushed stainless-steel stepped base accent on the right front edge (**NEVER write turntable or plinth rotation**) |
| **Right Wall Glass Lock** | Bronze-framed glass strictly reflects only empty opposite window light and pale travertine corridor depth with zero mannequin reflection | Backlit fluted-glass shelving cabinet shows clean architectural store depth with zero mannequin reflection |
| **Motion Authority** | Motorized turntable rotation (carrying the frozen figure as one rigid solid) **OR** smooth camera movement | **100% camera-driven motion only** — rectangular plinth and figure stay completely fixed in every shot |
| **Close-Up / Medium Bokeh** | Enlarged warm travertine plaster tones, bright left sheer-curtain daylight edge, faint warm right niche glow | Enlarged cool matte-grey architectural concrete and brushed stainless-steel tones, crisp left storefront daylight edge, faint distant backlit fluted-glass shelf glow |

### Verbatim Mannequin Identity Locks (Mandatory on Every Face-Visible Still)

- **Womenswear (`女白模三视图`)**:
  `matte alabaster-white porcelain skin with subtle wrist and knee joint seams, ultra-light minimalist makeup, calm dark-brown almond eyes with thin delicate lashes and clean bare eyelids, soft pale-brown eyebrows, clean bare matte porcelain cheeks with virtually zero blush, sheer pale muted nude-beige lips, and long chest-length silky dark-brown layered straight hair with full soft side-swept bangs`
- **Menswear (`男白模三视图`)**:
  `athletic lean male proportions, broad shoulders, seamless matte alabaster-white porcelain skin, monochrome sculpted matte-white facial features with calm sculpted pale-white eyes, subtle sculpted brow ridge, defined jawline, clean matte-white lips, and sculpted matte alabaster-white short tousled layered hair with textured parted bangs ending cleanly at the upper nape` *(zero brown hair, zero colored eyes/makeup, zero dark BJD joint seams)*.

---

## 4. Layered Reference Wiring Iron Law (`分层连线防串色`)

- **Full-body shots (`全身镜`)**: `对应性别空展台精品店底图 + 对应性别白模三视图 + 本套平铺图` (secondary full-body shot adds `本套首帧 01`). **Never wire a previous outfit's dressed full-body image** (prevents scarf/bag/garment color bleed).
- **Medium & head-and-shoulders shots (`中景 / 头肩近景`)**: `对应性别白模三视图 + 本套首帧 01 + 本套平铺图` (prevents facial degradation into a blank faceless head).
- **Garment craftsmanship macro close-ups (`服装工艺特写`)**: `本套首帧 01 + 本套平铺图`.

---

## 5. Hero Product Dominance & Anti-Template 5-Shot Choreography

### Hero Outerwear Priority (`主推外套是唯一核心商品`)
- **Full-body shot(s)** establish the complete coordinated outfit cleanly without omitting visible flat-lay pieces.
- **Medium, macro, and head-and-shoulders shots MUST dedicate ~85%+ of visual weight and text focus to the hero outerwear's own craftsmanship** (baffle seams, curved/diagonal yokes, two-way zipper tracks, slanted zip welt pockets, recessed ribbed knit inner storm cuffs, collar bungee drawcord loops, resting 3D quilted hood volume, fabric weave).
- **Never** turn close-ups or portraits into showcases for belts, neckties, plaid shirts, inner vests, shoes, or bags. **Never** start camera motion on boots/shoes or tilt down toward footwear.

### Anti-Template Choreography (`拒绝固定 5 镜模板`)
Never repeat the stale fixed sequence (`01 front wide → 02 rear wide → 03 85mm waist → 04 70° side → 05 100mm head-and-shoulders`) across outfits. Design a distinct 5-shot editorial rhythm tailored to each garment's signature structure:
- Vary **focal lengths & elevations**: `38mm` eye-level opener, `70mm` high-angle `30°` downward rear-shoulder hood crane-arc, `105mm` macro cuff/hem/pocket diagonal pull-back, `55mm` side-turn boxy silhouette reveal, `85mm` vertical torso tracking glide, `100mm` straight axial collar-hardware push-in.
- Keep **adjacent shot facing orientations staggered** and lock **exactly one clean primary motion** per I2V clip.

---

## 6. Hard Physical, Aspect-Ratio & Anti-Defect Guardrails

| Failure Mode | Positive Rule & Hard Guardrail |
| --- | --- |
| **Shot 1 black letterbox bars / vertical aspect stretch** | Open & close every still with `Strict 9:16 vertical tall portrait aspect ratio, edge-to-edge full-bleed 9:16...`. Open every I2V & Seedance prompt with `Strict 9:16 vertical full-bleed video in exact 9:16 portrait aspect ratio, continuing seamlessly from Frame 0 with identical proportions and full corner-to-corner coverage (strictly zero black bars, zero letterboxing, and zero aspect stretching)`. **Keep `38mm eye-level perspective` in full-body stills ONLY — omit `38mm` from all video prompts.** |
| **GPT node `1052×1455` (`2:3`) feeding `1080×1920` (`9:16`) I2V** | Prompt text alone cannot override an image node locked to `Auto` / `2:3`. When diagnosing stretch/black bars/bottom outpainting, verify still output pixels are native `9:16` (`1080×1920`, `1584×2816`, `576×1024`), or insert a `9:16` crop/refine node between still and video. If center-cropping `2:3 → 9:16`, reduce full-body base width from `~82%` to `~64%` so side edges never clip. |
| **Video looks nearly frozen ("像没动") or violates min duration** | Every independent I2V clip MUST be **`>= 4s` (`4s`)** phrased continuously `across the entire 4-second shot`; merged Seedance 2.5 runs **`15s` (`3.0s × 5`)**. Replace timid `6°–8°` micro-moves with unmistakable amplitudes: turntable spins **`50°–70°`** (verify bird's-eye CW/CCW direction!), orbital camera arcs **`25°–40°`**, lateral portrait glides **`20°` + gentle forward push**, or full-span dolly-ins / vertical glides / diagonal pull-backs. |
| **Mannequin breathes, blinks, turns head, or slips on turntable** | Enforce `ABSOLUTE RIGIDITY LOCK`: 100% inanimate frozen porcelain—strictly zero breathing, blinking, eye shift, head turn, limb/coat-panel/hair/cap/bag/tie sway; arms hang straight down, hands never touch bags; shoes/boots stay rigidly fused to the exact same spots on the stone/slate top (zero slipping or empty spin under feet). |
| **Long hair clips through resting back hood (`发丝穿模`)** | For long-haired female mannequins whenever the jacket hood rests down, explicitly sweep her chest-length hair **cleanly forward over her front shoulders ahead of the collar**, leaving the resting quilted back hood **100% bare, smooth, and unobstructed**. |
| **Shot 5 spawns a metal pole / retail torso stand (`变成衣架台子`)** | In ALL medium, macro, and head-and-shoulders prompts (both stills and videos), strictly **omit** `floor`, `podium`, `plinth`, `ceiling`, `stand`, `pole`, `pedestal`, `bust`, and `waist cut-off`. Crop head-and-shoulders tightly (`100mm`, `3x` closer, crown strictly to **upper collarbone / mid-chest**, never down near the coat hem), state `with the full-length standing figure continuing far below the bottom frame edge`, and pair in video ONLY with **forward push-in** or **lateral glide + gentle forward push** (never pull-back or downward tilt). |
| **Mini skirt pokes impossibly below a below-knee coat hem in rear view** | A mid-thigh mini skirt worn under a below-knee coat is visible ONLY inside the open front at mid-thigh. In **rear views**, omit `skirt` entirely and describe ONLY the intact continuous back coat hem directly above porcelain knees/tights and boots. |
| **Phantom waist belt / hood-up / hidden inner hardware leaks** | Default to **bare-headed** (or separate flat-lay cap) with jacket hood resting smoothly behind shoulders unless hood-up is requested. Keep belted waist-cinched parkas closed & belted; wear boxy/layered coats (or user-requested `敞开` looks) cleanly unzipped open. Write `smooth uninterrupted beltless horizontal baffles` for beltless cuts; write `clean smooth padded bottom hem` outside dedicated macro detail shots; keep all still-frame descriptions positive (avoid `no podium`, `never bare legs`, `no hood`). |

---

## 7. Automated Pre-Delivery Verification

When saving an apparel mannequin prompt pack to Markdown, lint it before handoff:

- Set `SKILL_DIR` to the absolute directory containing `SKILL.md` (and `lint_prompt_doc.py` / `inspect_video.py`). On Windows, if `python` is unavailable, rerun with `py -3`.

```bash
python "${SKILL_DIR}/scripts/lint_prompt_doc.py" "<path-to-apparel-prompts.md>" --mode apparel
```

Resolve all `[ERROR]` findings (BGM/audio/engine leaks, `< 4s` single I2V duration, `38mm` in video prompts, `floor/podium/plinth/ceiling/stand` in medium/close-ups, menswear turntable/female leaks, unguarded human motion, missing `9:16` locks) and inspect every `[WARN]` item.
