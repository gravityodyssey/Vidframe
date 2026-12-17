# Joyous Camp (`娃娃集合营`) — Brand Series Preset & Fast-Track Spec

Fast-track production preset for **Joyous Camp (`娃娃集合营`)** vertical `9:16` AI commercial shorts featuring mascot **Bingo 哥** on **Seedance 2.5**.

本期简报优先。以下锁定限对应活动，A/B 为可选模板，软广、群戏、IP 连载和宣传片可仅继承形象与资产。无现成 Hook 不假设素材可用。

**Token-Saving Zero-Search Rule:** Everything canonical about Bingo 哥's appearance, vocal profile, store/claw-machine assets, commercial offer, slot wiring, and 2-shot Hook-reuse structure is locked below. **Do NOT scan `D:\AAA-IP\A娃娃账号\` or historical `scratch/joyous-camp-*` folders** to rediscover brand settings. Only inspect a new user-provided Hook `.mp4` (via `scripts/inspect_video.py`) or new guest character reference when explicitly supplied.

---

## 1. Fast-Track Route Selection

- **Format A — Viral Hook-Reuse 2-Shot Ad (`爆款 Hook 接镜抽象硬广` · Default, `~9–10.5s`)**:
  Read **this file + `references/prompt-spec.md`** only (skip `creative-direction.md` and `camera-language.md`; read `dialogue-director.md` / `lipsync-and-timing.md` only if writing complex multi-beat dialogue). Run `scripts/lint_prompt_doc.py` before delivery.
- **Format B — Multi-Shot Narrative / Parody Film (`多镜剧情/武侠/热点二创` · `15–45s`)**:
  Apply this preset's character/asset/offer locks alongside the requested Production stages. If needed, prepare a `16:9` `#D8D8D8` 3-view turnaround (`镜头 0 首帧`) first whenever introducing a new guest character.

---

## 2. Commercial Non-Negotiables & Clean-Plate Rules

- **Brand**: `娃娃集合营` (`JOYOUS CAMP`)
- **Historical offer (only if confirmed for current campaign)**: `59.9元` / `59块9` + `1100个币` / `1100个游戏币` + `空手/抓空兜底`（如“空手走算我的”“抓空算我的”）. Vary opening hook phrasing per video so scripts never feel copy-pasted.
- **Clean AI Plates + NLE Overlays**: Never render Chinese subtitles, price tags, QR codes, or brand banners in AI generation. Always place a `> **【后期叠加：...】**` block directly after the video prompt specifying:
  1. Bottom safe-zone high-contrast subtitles synced to Bingo's speaking start timestamp.
  2. Top/margin clean price bar **`娃娃集合营 · 59.9元 = 1100个游戏币`** appearing when the offer is spoken.
  3. Contrast BGM (`-18 dB` under voice) entering right on Bingo's speaking beat after pure physical foley.

---

## 3. Canonical Local Assets (`D:\AAA-IP\A娃娃账号\`)

| Role | Canonical Path | Purpose |
| --- | --- | --- |
| **Bingo 主图** | `D:\AAA-IP\A娃娃账号\人物\Bingo哥\bingo-studio-reference.png` | Primary identity lock (matte-black plush body, smooth bright-red top knob, yellow oval eyes, thick red lips, charcoal 3-piece suit, **no glasses**) |
| **Bingo 三视图** | `D:\AAA-IP\A娃娃账号\人物\Bingo哥\bingo-three-view-turnaround.png` | Locks `~115 cm` plush proportions, stubby arms, wide rounded feet |
| **Bingo 表情板** | `D:\AAA-IP\A娃娃账号\人物\Bingo哥\bingo-expression-sheet.png` | Locks **top-left cell** (`厚亮红唇紧闭、冷感淡定平视`) for frame-0, impact, and tail hold |
| **实景机台** | `D:\AAA-IP\A娃娃账号\11.23\assets\欢乐营夹娃娃机.png` | Dark-navy lower cabinet, glowing pink `JOYOUS CAMP` marquee, hot-pink white-flower interior, yellow plushies + red-plaid-bandana corgi, yellow-trimmed `{ JOYOUS CAMP }` deck with pink joystick & white round button |
| **机台四视图** | `D:\AAA-IP\A娃娃账号\11.23\assets\欢乐营抓娃娃机四视图.png` | Multi-angle or outdoor standalone claw machine scenes |
| **门店浅粉内景** | `D:\AAA-IP\A娃娃账号\11.23\assets\粉彩粉色毛绒玩具店 interior.png` | Optional Slot 5 for pastel blush-pink plush shelves & dry cream-grey terrazzo floor |
| **局部特写（按需）** | `D:\AAA-IP\A娃娃账号\11.23\assets\粉彩抓娃娃机控制面板特写.png` / `三视角格纹围巾柯基玩偶展台.png` | Only when shooting dedicated control-panel or corgi-prize close-ups |

- **Vertical-First Slot Anchor**: Always place native vertical assets (`粉彩粉色毛绒玩具店 interior.png` `941×1672`, `bingo-studio-reference.png` `1086×1448`, `欢乐营夹娃娃机.png` `1024×1536`) in Slots 1–3 for `9:16` / `3:4` shots; never place `16:9` `bingo-three-view-turnaround.png` (`1664×936`) or horizontal `欢乐营抓娃娃机四视图.png` in Slot 1 of a vertical generation.

---

## 4. Verbatim Bingo 哥 Identity & Vocal Locks

### Physical Description (Copy-Paste into Still `首帧` & Video `CHARACTERS`)
- **Default scale**: `~115 cm` real physical plush mascot standing solidly on dry floor (use `~55 cm` only for special tabletop/machine-roof parody roles when requested).
- **Verbatim Identity Block**:
  `plump egg-shaped ultra-matte black short-pile velvet body, taut smooth firm vivid bright-red ultra-short-pile velvet rounded top knob (smooth dense dome with zero long fur, zero shaggy yarn strands, and zero maroon darkening), thick matte-black oval felt eyebrows, bright-yellow oval eye patches with dark vertical pupils (strictly zero glasses), oversized thick bright-red plush lips, tailored matte charcoal-black coarse-weave three-piece suit jacket, buttoned waistcoat, crisp white shirt collar, and matte black tie, short stubby fingerless matte-black velvet mitten hands (strictly keeping authentic ~115 cm stubby arm proportions, zero stretched human arms or fingers), and wide rounded matte-black velvet feet planted solidly on the dry floor`

### Vocal Profile & Lip-Sync Timing
- **Vocal Profile**: `dry, calm, slightly gravelly deadpan Mandarin voice` (anti-announcer, zero shouting, zero salesy hype).
- **Syllable Budget**: Target `25–30` Mandarin syllables across `~4.6–5.0s` (`5.2–6.0 syllables/s`).
- **Triple Timing Lock**:
  1. `0.00s` to `~2.00–2.35s`: `ZERO EARLY-SPEECH`, thick red plush lips sealed shut during incoming prop impact + deadpan glance + turn back to camera.
  2. Speaking window (`~2.05/2.35s` to `~7.00/7.20s`): Frame-accurate thick-red-lip articulation, matching verbatim Chinese lines with short natural beats (`0.10–0.15s`).
  3. Tail buffer (`>= 0.80s` to `8.00s`): Sealed-lip stone-cold deadpan stare through the final frame.

### Expression, Store Payoff & Occlusion Guardrails
- **Expression & Anti-Frown Guardrail**: **Never** use `死鱼眼` (`dead-fish eyes`). For covers/thumbnails or when matching the smiling turnaround, preserve Bingo 哥's **bright alert yellow oval eyes, slightly raised black eyebrows, and relaxed playful confident smile**—never force `lips firmly sealed shut` + gloomy `deadpan` over a smiling reference (which warps thick red lips into a sad downturned frown). For pre-speech video silence windows (`0.00–~1.85s`), specify `calm, alert yellow eyes and neutral gently closed red lips` (`冷感淡定平视`, zero downturned frown).
- **Store Payoff & Sealed-Glass Guardrail**: Never stage Bingo 哥 stomping/kicking coins or dipping the camera to shoe-only close-ups that crop his head; prefer a clean **match-action right-hand console tap** with both feet stationary. Keep the motorized steel claw and plushies **100% sealed inside the front glass** (lift and hold suspended inside upper glass—never drop downward through a non-existent prize chute).

### Universal `禁连项` (Mandatory in Every Node Block)
- **Never wire** old GTA-era images (gold-rimmed glasses or orange jumpsuit).
- **Never wire** the external Hook `.mp4` or screenshots from outdoor/gym/pool Hook footage into Shot 2 AI nodes (prevents exterior lighting, walls, trees, or props from contaminating the indoor store).
- **Never wire** exported images/videos containing burned-in subtitles, price overlays, or watermarks.

---

## 5. Format A Blueprint — 2-Shot Hook-Reuse Ad (`9:16` · `8s` Canvas)

1. **Shot 1 (Hook Reuse · `~1.3–2.5s`)**: If the user supplies a Hook `.mp4`, inspect its exact peak-exit timestamp (`scripts/inspect_video.py`) and trim right after the object/splash exits frame, keeping raw physical impact audio.
2. **Shot 2 (New Generation · 1 Still + 1 × `8s` Single-Take Seedance 2.5 Canvas)**:
   - **Same-Direction Kinetic Handoff (`同向动势接镜`)**: Match Shot 1's exit direction (left→right or right→left). Position the incoming flying object/splash in the upper corner (`y 12%–29%`), cleanly **above and clear of Bingo's red top knob (`y ~36%`)** so his yellow eyes and red lips stay 100% unobstructed.
   - **Short-Arm Guardrail**: Bingo **never** reaches out to catch incoming objects—keep his stubby mittens relaxed at his hips during impact, using at most one small casual palm-out hip gesture toward the machine during the offer line.
   - **Standard Slot Wiring**:
     - **Shot 2 Still**: Slot 1 `bingo-studio-reference.png` · Slot 2 `bingo-expression-sheet.png` · Slot 3 `bingo-three-view-turnaround.png` · Slot 4 `欢乐营夹娃娃机.png` · Optional Slot 5 `粉彩粉色毛绒玩具店 interior.png`.
     - **Shot 2 Video**: Slot 1 Generated Shot 2 Still (`0.00s` lock) · Slot 2 `bingo-studio-reference.png` · Slot 3 `bingo-expression-sheet.png` · Slot 4 `欢乐营夹娃娃机.png`.
   - **Optics & Lighting Baseline**: `ARRI Alexa Mini LF`, `28mm cinema prime at T4.0` (focus pinned strictly on Bingo's yellow eyes & thick red lips, zero rack focus), subtle `35mm` film grain, `~95 cm` eye-to-chest height handheld-stabilized rig, brief impact micro-tremor synced to prop hit + slow subtle `~6%` forward push-in as Bingo turns back into lens; `4200K` neutral-warm bright store ceiling light, dry satin-matte cream-grey terrazzo floor (`zero wet mirror puddles`, `zero plastic CG gloss`).
   - **Delivery Extras**: Always include the `**镜头内容简述**：` line directly above `**首帧静态prompt**`, a `> **【后期叠加：...】**` callout, and a brief appendix with 2–3 drop-in alternative Chinese offer phrasing variants (`5.2–6.0 syl/s`) so the creator can swap lines without regenerating blocking.
