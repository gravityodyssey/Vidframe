# Vidframe Thumbnail & Cover Creative Director Spec

High-CTR cover/thumbnail creative system combining top YouTube creator storytelling principles (MrBeast, Ryan Trahan, Airrack, Mark Rober), ARRI live-action realism, strict anti-slop discipline, and native aspect-ratio adaptation (`16:9` / `4:3` / `3:4`).

**Ultimate priority (in strict sequence):**
1. **STOP THE SCROLL** — visually arresting silhouette & contrast.
2. **COMMUNICATE THE IDEA** — central conflict readable in `< 1 second`.
3. **CREATE CURIOSITY** — make viewers click to discover *how* or *why*.

---

## 1. Required Project Input Brief

Collect or extract these 6 fields before ideation:

- **Video Title**: Working title or theme.
- **Video Concept**: 1–2 sentence premise.
- **Main Subject / Character**: Exact physical appearance, wardrobe, expression profile.
- **Core Selling Point**: The most unexpected, absurd, impressive, or high-stakes truth in the video.
- **Target Platform & Aspect Ratio(s)**: e.g., YouTube/Bilibili (`16:9`, `>=1280x720`), Douyin Horizontal (`4:3`), Douyin Vertical (`3:4`).
- **Authoritative References**: Official character sheets + verified scene/prop frames.

---

## 2. Pre-Design Creative Strategy (Complete Before Prompting)

Explicitly define these 6 strategic answers first—communicate **ONE dominant visual idea** rather than summarizing the entire plot:

1. **Single strongest click reason**: Why must a stranger stop scrolling right now?
2. **Most compelling frozen moment**: Which single physical instant visualizes that hook?
3. **Primary visual conflict / contrast**: Pick the sharpest juxtaposition (`tiny vs. giant`, `one trigger vs. hundreds of aftermath items`, `deadpan calm vs. total chaos`, `low cost vs. absurd payoff`).
4. **Character-object physical interaction**: What is the character physically holding, confronting, or triggering? *(Never default to empty passive posing.)*
5. **Show vs. withhold**: What reads immediately at a glance, and what question stays unanswered to drive curiosity?
6. **Typography necessity check**: Would **0 text** beat text, or does **1 ultra-distilled punchline (1–4 words)** sharpen the hook?

---

## 3. Six Visual Art-Direction Principles

### A. One Dominant Visual Anchor
- Establish one unmistakable focal center occupying ~`35%–60%` of the frame with razor-sharp silhouette separation from midground and background. Eliminate competing secondary focal points.

### B. Extreme Visual Contrast
- Drive contrast through real scale, count, emotion, or juxtaposition (`one compact bucket of coins` vs. `hundreds of giant plushies burying a supercar`; `deadpan tuxedo creature` vs. `flashing police response`) rather than meaningless explosion effects or saturated neon slop.

### C. Character-Object Interaction
- The character-to-key-object relationship carries more story than displaying both separately. Ensure believable physics, grounded contact, clear grip, zero phantom props, and zero limb/glass clipping.

### D. Three-Layer Composition & Native Aspect-Ratio Re-Blocking
Never crop blindly across ratios—re-block spacing natively per deliverable:
1. **Foreground**: Dominant character + tactile trigger object (`35%–60%` visual weight).
2. **Midground**: The core visual event / chaotic payoff / absurd interaction.
3. **Background**: Minimal environmental context (sky breathing room, street/venue clue, distant narrative tension).

| Aspect Ratio | Primary Use | Composition & Safe-Zone Rules |
| --- | --- | --- |
| **`16:9` Horizontal** (`>=1280x720`) | YouTube, Bilibili, widescreen embeds | Asymmetric rule-of-thirds spread: foreground hero on left/right third (`x 10%–48%`), absurd event across opposite two-thirds, optional upper-corner natural sky/wall negative space. |
| **`4:3` Horizontal** | Douyin Horizontal Cover (`横封面4:3`) | Tighter horizontal interlock so neither trigger prop nor midground payoff crops at edges; reserve clean upper corner (`y 6%–26%`) for distilled copy; keep bottom `18%` UI-clear. |
| **`3:4` Vertical** | Douyin Vertical Cover (`竖封面3:4`), Xiaohongshu | Vertical 3-layer stack: lower-mid foreground hero (`y 34%–92%`, clear of bottom `16%` UI), chaotic payoff rising across center-right behind shoulder, clean sky/wall headroom at `y 6%–22%` for title placement. |

### E. Color, Lighting & Anti-Spam Discipline
- **ARRI Alexa Mini LF live-action character**: Premium cinema-lens rendering (`28mm–40mm`, `T2.4–T2.8`), natural depth of field, authentic highlight roll-off, rich natural shadows, subtle 35mm organic grain, realistic fur/skin/metal/glass textures.
- **Strict negative bans**: Zero plastic CGI gloss, zero fake HDR, zero artificial skin smoothing, zero excessive glow, zero violet/purple haze washes.
- **Anti-Casino / Anti-Flyer Rule**: Never isolate the hero against an artificial dark void beside metallic brushed-gold numbers, green gambling baize, or piled discount banners—use real environmental negative space (open dusk sky, sunlit street, or clean institutional concrete) so the cover reads like theatrical cinema key art, not spam ads.

### F. Emotional Truth Over Clickbait Clichés
- Match facial emotion cleanly to the story (`deadpan humor`, quiet tension, disbelief, cold confidence). **Never** default to exaggerated YouTube open-mouth shock faces unless genuinely warranted. For cheerful/playful mascot IPs, preserve their natural confident/amused expression from official turnarounds rather than overriding with a stern closed-mouth glare that turns plush lips into a gloomy downturned frown.

---

## 4. Typography Distillation & Anti-Clutter Ban

1. **Test Zero-Text First**: Evaluate whether pure visual conflict creates stronger curiosity on its own.
2. **When Text Earns Its Place (`1–4` short words / max `2–6` Chinese characters)**:
   - Distill to ONE comedic, high-curiosity essence (e.g., `「管够」`, `「1100币的后果」`, `「59.9抓到报警？」`)—**never** repeat full video titles, **never** stack multi-line promos (brand name + slogan + divider + price + quantity).
   - Treat copy as secondary design typography inside **natural negative space** (open sky/wall bokeh), never inside an artificially carved black sidebar.
   - Use bold matte ivory-white (`#FFFFFF` / `#F7F4EE`) or deep charcoal (`#18181B`) sans-serif with subtle drop shadow—**zero** metallic gold foil, glowing neon strokes, tilted badges, arrows, circles, emojis, or fake UI icons.
   - Prefer crisp clean text-free AI plates + post-production (NLE/PS) typography when rapid A/B testing copy or avoiding complex character strokes.

---

## 5. Mandatory `160 × 90 px` Mobile Readability Gate

Before finalizing any cover concept or prompt, evaluate mentally at tiny `160 × 90` pixel scale:
1. Can the main subject silhouette be recognized instantaneously?
2. Can the central conflict/story event be understood in under 1 second?
3. Is figure-ground tonal contrast crisp and separated?
4. Do composition and short text (if used) stay uncluttered when tiny?
5. Does it trigger genuine curiosity ("what happened / how?"), not promo fatigue?
6. Does it look completely distinct from generic clickbait/ad-flyer thumbnails?

**If any check is NO → redesign before outputting the prompt.**

---

## 6. Cover Prompt Deliverable Structure

Output every cover prompt strictly with Vidframe metadata headers and zero borders/mockups/watermarks:
- `## <横/竖封面>｜<概念标题>（<16:9 / 4:3 / 3:4>）`
- `**推荐连接的节点**` + `- **禁连项**：`
- `**封面静态prompt**` (or `**首帧静态prompt**`) followed directly (zero blank line) by ```` ```text ```` encoding camera/lens realism, exact spatial %, 3-layer blocking, character-object grip, lighting contrast, zero-clutter guardrails, and exact 0–4 word negative-space typography spec.
