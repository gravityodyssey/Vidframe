# Vidframe Viral Meme Discovery & Meme-to-Cinema Pipeline

End-to-end operational guide for discovering `< 15`-day viral memes from live video platforms, verifying true origins without search-summary hallucination or browser timeouts, deconstructing meme mechanics across four axes, and translating internet lore into shootable Vidframe Cinema AI storyboards.

**Core principle:** Search engines lag behind live short-video culture and hallucinate fresh meme origins; run time-boxed, 3-tier live verification on meme-encyclopedia channels first, deconstruct the meme's audio/visual/fatigue structure, then elevate it through grounded ARRI deadpan realism and clean-plate NLE separation.

---

## Stage 1 — Time-Boxed Live Platform Discovery (Cross-Platform Triangulation)

Compute the exact target window from current local date (`now - N days` to `now`, e.g., `15` days) and query live video indexes rather than relying on SEO roundup articles.

### Platform Priority & Query Strategy

1. **Bilibili (`search.bilibili.com/video`) — Primary Chinese Meme Hub**:
   - Query meme-encyclopedia keywords: `梗百科`, `梗指南`, `热梗盘点`, `每周热梗`, and `<M>月热梗`.
   - Combine two sort modes:
     - **Peak reach inside window**: `order=click&pubtime_begin_s=<unix_start>&pubtime_end_s=<unix_end>` (surfaces top-viewed explainers strictly within the window).
     - **Breaking 24–48h radar**: `order=pubdate` (catches surging memes before view counts peak).
   - Extract structured sub-selectors per `.bili-video-card` (`title`, `href`, `author`, `date`, `views`, `duration`). Never concatenate raw card `innerText`, which merges view count and danmaku digits.
2. **YouTube (`www.youtube.com/results`) — Cross-Platform & Overseas-to-CN Bridge**:
   - Query `梗百科`, `迷因百科`, `梗指南`, and `热梗盘点` with upload-date filter (`sp=EgIIAw==` this week, `sp=EgIIBA==` this month).
   - Captures overseas meme transfers (gaming, analog horror, brain-rot, music memes) that enter Chinese channels within days.
3. **Gated Platforms (e.g., Douyin / Xiaohongshu) — Strict Non-Bypass Triangulation**:
   - Check once; if a mandatory login wall or CAPTCHA blocks search results, **stop immediately and record the platform as gated**. Never attempt to bypass gates or solve CAPTCHAs.
   - Recover Douyin-origin memes indirectly via cross-platform encyclopedia credits (`#dy...原创`, pinned source links, Bilibili/YouTube explainers) and Baidu Video (`baidu.com/sf/vsearch?pd=video`).
4. **Web Search (`search_web`) — Secondary Context Only**:
   - Use only to supplement mainstream cultural events, official annual buzzwords, or non-video press coverage—never as sole authority for `< 15`-day video meme origins.

### Signal Ranking & Stratification

Group discovered memes into distinct tiers rather than a flat list:
- **Tier A — Cross-Channel Mega-Memes**: Covered independently by `>= 2` encyclopedia/roundup creators with high combined views.
- **Tier B — Surging Single-Channel / Overseas-Transfer Memes**: Rapid 24–72h view velocity on top encyclopedia accounts.
- **Tier C — Vertical Niche Breakouts**: High-view vertical encyclopedias (gacha/二游, esports, sports, tabletop/IP communities).
- **Tier D — Mainstream / Seasonal Background Trends**: Official buzzword lists and holiday/event formats.

**Stage 1 completion criterion:** Deduplicated table of live videos strictly inside the target date window across `>= 2` accessible platforms, with exact title, creator, publish date, view count, URL, and cross-channel frequency tally.

---

## Stage 2 — 3-Tier Ground-Truth Origin Verification (Anti-Hallucination & Anti-Timeout Gate)

Web search summarizers routinely misattribute new memes by snapping unfamiliar terms to older homonyms or generic tropes. Conversely, scrubbing video frames indiscriminately across dozens of clips causes multi-minute browser hangs. Enforce a strict 3-tier escalation budget:

| Tier | Method | Time Cost | Scope & Hard Cap |
| :--- | :--- | :--- | :--- |
| **Tier 1** | Search-card DOM extraction (titles, dates, views, URLs) | Fast (`< 15s`) | Broad discovery across 20–40 cards per query |
| **Tier 2** | Video-page lightweight metadata pass (description, cited source BVs/credits, music/topic tags, pinned + top 5–10 comments — **zero playback**) | Medium (`~30–60s` batch) | Top 8–12 shortlisted candidate videos; resolves ~75% of meme origins cleanly |
| **Tier 3** | Surgical player frame-scrubbing (capture hardcoded Chinese subtitles & cited clip frames) | Expensive | **Hard cap**: max `3–4` timestamps (`~15%, 45%, 75%, 90%`) on **at most 1–2 authoritative explainer videos** ONLY when Tier 2 leaves origin or convergence ambiguous |

### Non-Negotiable Verification Rules

1. **Contradiction override**: Whenever a live video's tags, pinned comment, or cited source clip contradicts a `search_web` summary, treat the live video evidence as authoritative and discard the web guess.
2. **Trace cited source clips**: Encyclopedia videos often link or credit the exact viral ancestor (e.g., original game cutscene, Douyin creator tag, BGM loop upload); inspect that ancestor's metadata before summarizing.
3. **Never batch-scrub 5+ videos in one browser turn**: If multiple deep dives are needed, complete Tier 2 first, present findings, or isolate Tier 3 strictly to the user-selected meme.

**Stage 2 completion criterion:** Every meme presented to the user has a live-verified origin, primary source/creator cue, and concrete usage context—zero unverified guesses.

---

## Stage 3 — 4-Axis Viral Meme Deconstruction (Deep Content Analysis)

Before ideating a creative video around a selected meme, map its anatomy across four axes:

1. **Axis 1 — Origin Lineage & Convergence**:
   - Determine whether the meme is **single-source** or a **multi-thread convergence** (e.g., `Audio/Dialogue Thread` + `Parody Trigger` + `Fictional Visual Universe`).
   - Identify the exact ironic flip (where earnest/exaggerated source material triggered mass deadpan subversion).
2. **Axis 2 — Audio, Pacing & Edit Formula**:
   - Lock the **dialogue/VO anchor**: exact canonical line, spoken Mandarin syllable count, emotional cadence (e.g., grave movie-trailer confession vs. deadpan sigh).
   - Lock the **BGM anchor**: primary viral track(s) including exact speed/pitch variants (e.g., `0.85x` slowed/pitched) and the beat-drop cut cadence (`3–5s` setup -> hard cut on drop -> `2.5–3.2s` escalation beats).
3. **Axis 3 — Derivative Genre Taxonomy (二创流派矩阵)**:
   - Cluster top-viewed videos into concrete archetypes with representative view counts (e.g., `BGM loop anchor`, `deadpan academic/expert breakdown`, `15s reversal skit`, `anime/game/chibi crossover`, `AIGC absurd escalation`, `encyclopedia roundup & counter-roast`).
   - Use view-count distribution to spot **high-upside cross-genre whitespace** rather than cloning oversaturated templates.
4. **Axis 4 — Lifecycle & Fatigue Check**:
   - Scan for backlash/fatigue videos (`吐槽烂梗`, comment burnout) vs. **second-wind decoupling** (one thread saturating while a detachable audio/visual template surges elsewhere).
   - Anchor the creative concept on the freshest surviving hook or an elevated production-value contrast.

**Stage 3 completion criterion:** A concise 4-axis brief explicitly naming the convergence lineage, canonical audio/BGM cadence, top derivative genres, and chosen creative differentiation angle.

---

## Stage 4 — Meme-to-Cinema Translation Bridge (Handoff to Vidframe Phases 1–3)

Translate the 4-axis brief into a Vidframe Project Lock Sheet using five positive craft rules before writing still/video prompts:

1. **Cinema Realism × Absurd Lore Contrast**:
   - Pair absurd internet tropes with grounded `ARRI Alexa Mini LF` live-action documentary cinematography, natural daylight color temperatures, authentic dust/water/stone physics, and **deadpan performances**.
   - Avoid cartoon exaggeration, plastic CGI gloss, and violet/purple neon haze—even supernatural effects (e.g., static arcs) should read as crisp physical phenomena (`icy blue-white electrical arcs` casting real brief specular reflections on dirt and fabric).
2. **IP-Safe Visual Homage**:
   - Convert copyrighted crossover references (specific game characters, branded armor, anime IPs) into original, instantaneously legible visual archetypes that preserve 100% of the comedic recognition with zero trademark/copyright infringement.
3. **Clean AI Plate + NLE Signage Split**:
   - Iconic Chinese text memes (village signposts, crimson warning banners, punchline end cards) must appear in AI stills/videos as **physically blank, weathered matte props** (`strictly zero on-screen text, signage lettering, subtitles, or watermarks`), paired with an explicit `> **【后期叠加：...】**` tracking/overlay block right below the video prompt.
4. **Dual-Path Audio Architecture**:
   - **Hook shot with spoken signature line**: Size the speaking window to measured dramatic cadence (`5.5–6.2` Mandarin syllables/s) and apply the `ZERO EARLY-SPEECH` triple lock (`references/lipsync-and-timing.md`). This gives creators both usable native lip-sync **and** an exact frame timestamp to mute-swap the iconic viral VO in NLE.
   - **Escalation montage canvases**: Enforce `PURE PHYSICAL ACTION & ZERO DIALOGUE LOCK` with rich timestamped dry physical foley ending in `Strictly dry natural ambient foley only.`, keeping cuts cleanly aligned (`3.0s` / `3.2s`) for NLE BGM beat-drops.
5. **Mandatory Cinema Spec & Lint Gate**:
   - Author the full prompt pack following `references/prompt-spec.md`, `references/still-vs-video-rules.md`, and `references/lipsync-and-timing.md`, keeping character reference sheets isolated per canvas (`- **禁连项**：`).
   - Run `python "${SKILL_DIR}/scripts/lint_prompt_doc.py" "<path-to-prompt-doc.md>"` (or `py -3 "${SKILL_DIR}/scripts/lint_prompt_doc.py"` on Windows if `python` is unavailable) and resolve all findings to **0 errors, 0 warnings** before delivery.

---

## Quick Reference — Pipeline Failure Modes & Counters

| Failure Mode | Positive Counter |
| :--- | :--- |
| `search_web` hallucinates `< 15`-day meme origins | Verify via Bilibili/YouTube live cards + Tier 2 desc/tags/comments; override web guesses whenever live video evidence diverges. |
| Browser subagent hangs scrubbing 10+ clips | Enforce Tier 1 -> Tier 2 zero-playback pass first; cap Tier 3 frame scrubbing to `<= 3–4` timestamps on `<= 1–2` authoritative explainers. |
| Douyin/Xiaohongshu login wall blocks search | Stop immediately without bypassing; triangulate Douyin-origin memes through cross-platform encyclopedia credits (`#dy...原创`) and Baidu Video. |
| AI renders garbled Chinese banners/signposts | Lock physical sign/banner surfaces strictly blank in still & video prompts and emit `> **【后期叠加：...】**` NLE instructions. |
| Meme adaptation feels like cheap AI slop or infringes IP | Apply `ARRI Alexa Mini LF` deadpan documentary contrast, original recognizable visual archetypes, and dialogue-free escalation shots ready for viral BGM drops. |
