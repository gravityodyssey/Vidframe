# Vidframe Dialogue Director (Phase 1.5 — Anti-Cringe Chinese Dialogue Craft)

Independent Chinese dialogue directing workflow for commercial short-form AI films, deadpan meme adaptations, mockumentaries, and narrative micro-dramas.

**Core principle:** Spoken Chinese dialogue is a distinct creative craft, not a string plugged into an English camera prompt. Lock character voiceprints, silence-first cuts, subtext, and anti-cringe review in a dedicated Chinese pass (**Phase 1.5**) before authoring the 9-block English Seedance prompts in Phase 2—separating dramatic writing from cinematography/timing engineering and keeping pre-production revision cheap.

---

## 1. Phase 1.5 — Six-Step Dialogue Director Pipeline

Run this workflow whenever a project contains spoken dialogue (skip for pure-action or zero-dialogue reels):

### Step 1 — Scene & Character Analysis (情境与动作意图)

Before drafting a single line, fill this 4-column card for every speaking beat:

| Field | Requirement | Forbidden Default |
| --- | --- | --- |
| **Speaker & Immediate State** | Concrete physical/mental state right now (e.g., sleepy night-shift clerk, impatient owner checking ledger) | Generic archetype label only (`老板`, `路人`) |
| **Dramatic Action (Verb)** | What the speaker is trying to *do to the other person* (brush off, test, quiet down, deflect, pressure) | `"介绍卖点"`, `"解释剧情"`, `"烘托气氛"`, `"提醒观众"` |
| **Visual / NLE Already Proven (No-Repeat Zone)** | Everything the camera, prop, or NLE overlay already communicates | Leaving blank (causes "narrating the shot" cringe) |
| **Subtext / Attitude** | What the speaker really feels or hides beneath the surface line | Stating the subtext literally in the dialogue |

### Step 2 — Character Voiceprint (角色声纹表)

Add a brief Voiceprint per speaking role in the Project Lock Sheet:
- **Typical sentence length & cadence**: e.g., terse `4–8` char bursts vs. rambling run-on justifications.
- **Register & syntax boundaries**: which phrasing fits their job/age/patience, and what they would *never* say (e.g., a bored clerk never uses rhetorical ad slogans; a deadpan cop states procedure without cracking jokes).
- **Vocal Profile**: assign one of the 5 profiles in `references/lipsync-and-timing.md` (`Everyday Casual`, `Deadpan Restrained`, `Emotionally Unsteady`, `Documentary / Reporter`, `Deadpan-Earnest Comedy`).

**Blind-Read Gate:** Cover the speaker names and read every line in sequence. If two characters sound interchangeable, rewrite until each voice is immediately distinguishable.

### Step 3 — Silence-First Audit & Commercial Info Decoupling

1. **Silence-First Gate**: For every planned spoken line, ask: *"If we mute this line and keep only the visual action, foley, and NLE text, does the viewer still understand >= 80% of the beat?"* If **yes**, delete the line and let blocking/sound carry the moment.
2. **Commercial Red-Line Decoupling (Never Delete Mandatory Client Info)**:
   - **Hard rule**: Never drop any mandatory price, offer mechanic, quantity, or brand requirement from the Project Lock Sheet.
   - **Default channel priority** (subject strictly to the commercial brief):
     1. **Diegetic props & NLE overlays first**: place exact decimal prices, bundle counts, and promo terms on physical props (receipts, price cards, counter screens) or clean `> **【后期叠加：...】**` NLE graphics so characters do not recite ad flyers verbatim.
     2. **Spoken delivery when brief-mandated or organically motivated**: if the client brief requires spoken price/offer mention, weave only the needed figure into realistic everyday speech (how a real clerk quotes a number) instead of stacking hook + price + quantity + CTA slogan into one breath.

### Step 4 — Three-Track Dialogue Generation (三声道发散)

To avoid first-draft mode collapse into ad copy or melodrama, generate **3 structurally distinct candidates** for every key spoken beat (never mere synonym swaps):

- **Track A — Silence / Minimalist (`0` words or `<= 4` chars)**: tests whether zero speech or a brief reaction works better.
- **Track B — Subtext / Oblique Contrast**: avoids stating the obvious; lets deadpan restraint, understatement, or irony collide with the visual.
- **Track C — Documentary / Everyday Verisimilitude**: sounds overheard in real life (omitted subjects, uneven rhythm, concrete mundane nouns, zero polish).

### Step 5 — Anti-Cringe Review (5 问反尴尬审校)

Evaluate candidates from a cold, skeptical editor stance (ideally in a separate clean review pass) using 5 tests:

1. **Dinner-Table Test (饭桌朗读测试)**: Read it aloud to a friend at normal volume—does it trigger instant physical cringe?
2. **Paid-Ad Radar (信息流硬广测试)**: Close your eyes and listen—does it sound like a performance-ad script or cheap vertical drama?
3. **Visual Echo Test (复读画面测试)**: Is the line explaining a joke, prop, or reaction the camera already showed clearly?
4. **Symmetry / Recitation Test (对仗朗诵测试)**: Is it suspiciously balanced (`不是……而是……`, `还怪……有本事……`), aphoristic, or written for reading rather than speaking?
5. **Cut-in-Half Test (砍半测试)**: Delete the first or second clause—does the line become sharper and more believable without losing intent?

When revising, bias toward **subtraction** and replacing abstract evaluations (`太划算了`, `很震撼`) with concrete lived details (`够你抓到我下班`, `老板明天不用开门了`).

### Step 6 — Chinese Dialogue Lock (中文对白定稿表)

Output a concise locked table before moving to Phase 2:

```markdown
### 角色声纹与对白定稿

| 镜头/段 | 说话人 | 声纹与 Vocal Profile | 定稿台词（Phase 2 原样引用） | 表演动机（Motivated Delivery） | 商业信息落位 |
| --- | --- | --- | --- | --- | --- |
| Shot 1 | 店员 | 日常自然（懒散报数，不反问） | `"五十九块九，够你抓到我下班。"` | 推桶后眼皮微抬随口报数，说完低头继续擦台 | 价格口播 + 后期净字 `1100币` |
```

**Phase 2 handoff rule:** Copy locked Chinese lines **verbatim** into `LOCKS`, `FIRST FRAME AND BLOCKING`, and `AUDIO`—never improvise or pad Chinese lines while authoring English camera prompts.

---

## 2. Syllable Length Review Tiers (Reference Guide — Not a Creative Ban)

Real humans sometimes utter 3 syllables and sometimes deliver a 20-syllable burst. Never force every character into clipped "3-word stoic minimalism"—that merely replaces ad-cringe with a new AI template. Treat syllable tiers as **review checkpoints** aligned with `references/lipsync-and-timing.md`:

| Spoken Syllables | Role | Review Action |
| --- | --- | --- |
| **`3–10` syllables** | Preferred concise range | Default check; leaves headroom for breath, gaze, and physical beats on 5s canvases. |
| **`11–15` syllables** | Normal conversational range | Accept freely when rhythm and voiceprint fit (5s–6s canvas). |
| **`16–25` syllables** | Review trigger (`WARN` in linter) | Verify why the character speaks this much in one beat (impatience, rant, realistic rundown); trim filler if redundant; size canvas to 6s. |
| **`> 25` syllables** | Heavy review trigger | Evaluate splitting across two shots, cutting redundancy, or moving factual details to VO/NLE graphics (8s canvas or split). |

---

## 3. Motivated Delivery Principle (Anti-Template Guard)

Do **not** force every speaker to perform busy-work (wiping glass, counting bills, turning away) while talking—universal busy-work becomes its own repetitive gimmick.

**Rule:** Every spoken line requires **Motivated Delivery**, not mandatory hand props. Valid motivations include:
- A quiet gaze shift or brief beat of eye contact before speaking;
- An audible breath, micro-hesitation, or trailing pause;
- Casual physical business already grounded in the scene;
- A deliberate, unblinking direct-to-lens look when the genre calls for fourth-wall deadpan.

Forbid only **unmotivated mannequin recitation** (standing stiffly, staring neutrally, reciting commercial copy on a flat metronome).

---

## 4. Prioritized Contrastive Anti-Cringe Corpus (成对反尬语料库)

Ordered by Vidframe's primary production genres. Study the **structural deletion**, not just the wording:

### Priority 1 — Commercial Products & Local-Life Reversal Ads (商业产品 / 本地生活反转广告)

| AI Cringe Draft | Human-Grounded Rewrite | What Was Fixed |
| --- | --- | --- |
| `"还怪手气差？59.9元，1100个游戏币——有本事全抓空。"` | **Option A (Offer on NLE `59.9 · 1100币`, deadpan boss):** `"抓不完，别走。"`<br>**Option B (Brief requires spoken price, bored clerk):** `"五十九块九，够你抓到我下班。"` | Stripped stacked flyer copy (`rhetorical hook + price + count + CTA`) and replaced synthetic slogan `"全抓空"` with concrete stakes or everyday speech. |
| `"今天所有游戏币全部双倍直接拿去抓完它"` | `"今天翻倍，拿去。"` *(or if fast rush is needed for comedy: `"行行行今天双倍，这一整桶全归你先拿走。"`)* | Removed translationese object `"它"` and redundant boosters (`所有/全部/直接`). |
| `"你以为这只是一杯普通咖啡？错！它采用云南手冲豆，只要九块九！"` | *(Barista slides cup across counter; NLE clean corner tag `9.9`)* `"九块九，别指望拉花，豆子是真的。"` | Killed `"你以为……错！"` ad structure; gave the barista a real human boundary and self-aware tone. |
| `"家人们谁懂啊，这个价位直接把性价比拉满了！"` | `"这价钱，老板明天还开不开门啊？"` | Eliminated expired internet slang and abstract marketing buzzword (`性价比拉满`). |

### Priority 2 — Viral Meme Deadpan & Mockumentary (热梗冷幽默 / 伪纪实)

| AI Cringe Draft | Human-Grounded Rewrite | What Was Fixed |
| --- | --- | --- |
| `"事情彻底失控了，这波简直离谱到让人不敢相信！"` | *(Bodycam officer staring at giant plushie pile, tired sigh)* `"先拍照，回头不好写报告。"` | Cut self-reported emotion (`离谱/不敢相信`) and literary adverbs (`彻底/简直`); grounded absurdity in bureaucratic routine. |
| `"有意思，看来真正的较量才刚刚开始。"` | `"行，你继续。"` | Replaced stage-play/anime cliché with flat real-world dismissal. |
| `"这波操作直接把格局打开了，真有点东西。"` | `"他真是来抓娃娃的？"` | Replaced forced meme commentary with a genuine bystander question. |

### Priority 3 — Narrative & Micro-Drama (剧情 / 微短剧)

| AI Cringe Draft | Human-Grounded Rewrite | What Was Fixed |
| --- | --- | --- |
| `"我真的很失望，你为什么总是这样敷衍我？"` | `"行，你忙你的。"` *(or longer emotional burst: `"上次你也这么说，后来呢？手机一关谁也找不着你。"`)* | Replaced literal emotion-labeling with either restrained subtext or specific lived grievance. |
| `"不是我不想帮你，而是这个规矩谁也不能破。"` | `"我帮你签了，明天谁替我上班？"` | Broke symmetrical written syntax (`不是……而是……`) into concrete personal consequence. |
| `"你确定要这么做吗？后果你承担得起吗？"` | `"想清楚啊，门一关就没回头路了。"` *(or shorter: `"真不改了？"`)* | Dropped dubbed-movie rhetorical doublet for natural spoken cadence. |

---

## 5. High-Risk AI Cliché Watchlist (Risk Signals — Context Always Wins)

`scripts/lint_prompt_doc.py` flags these patterns as **`WARN` risk reminders**—never hard errors—because context determines whether a phrase is earned (for example, `"有意思"` can work cleanly in the right mouth and pause):

- **Symmetrical / Essay Rhetoric**: `不是……而是……`, `你以为……其实……`, `既然……不如……`, `真正的……从不……`
- **Translationese / Stage-Play Clichés**: `游戏才刚刚开始`, `奉陪到底`, `有本事`, `让我看看你的`, `后果自负`, `你确定要`
- **Stale Slang / Livestream Fillers**: `家人们`, `谁懂啊`, `直接拉满`, `格局打开`, `狠狠拿捏`, `绝绝子`, `DNA动了`, `天花板`, `冲就完了`
- **Promo-Flyer Stuffing**: Combining exact price/digits + promotional quantity/discount terms + rhetorical/exclamation hook inside one spoken line.
- **Literary Connectors (when stacked in casual speech)**: `竟然`, `仿佛`, `简直`, `不仅如此`, `因此`, `然而`, `无疑`, `彻底`

---

## 6. Appendix — Optional A/B Blind-Test Protocol (Context Isolation Verification)

Phase 1.5 separates Chinese dialogue drafting from English prompt authoring primarily for **separation of concerns and low-cost pre-lock human review**. To empirically test whether English cinematography context also degrades Chinese naturalness on a given model, run this quick blind test:

1. Fix one identical scene brief, character, and commercial requirement.
2. **Arm A (Inline)**: Ask a clean session to author the full 9-block English Seedance prompt and invent the Chinese dialogue inline in one pass.
3. **Arm B (Isolated Phase 1.5)**: Ask a clean session to run Phase 1.5 in pure Chinese first, then hand the locked line verbatim to Phase 2.
4. Strip metadata and blind-score both outputs (1–5) across 4 axes: **Spoken Naturalness**, **Character Voice Distinction**, **Absence of Ad/Recitation Tone**, and **Actability in Video**.
5. Keep whichever workflow scores higher on your target model and retain winning samples in your project Voiceprint bank.
