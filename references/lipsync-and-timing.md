# Lip-Sync Timing Budget, Vocal Acting Profiles & Graphic Separation

Prevent "audio starts early while lips stay closed", clipped final syllables, flat commercial-announcer recitation, and garbled AI on-screen text.

按声源逐句区分画内、画外、旁白 VO、内心、电话、重叠对白和后配。J-cut 声音先入，L-cut 声音延续，按实际可见嘴部区间同步，电话和配音也按可见性判断。重叠按说话人单算并试听可懂度。非可见也核时间容量。以下闭嘴保护仅针对可见发声且有抢声风险的镜头，停顿与画布时长按实录或试读安排。普通话估算超载按生产预算处理，并非生理极限，录音实测优先。

## 1. Spoken Dialogue Timing Formula (Seedance 2.5)

When a prompt forces too many syllables into a narrow mouth-open window, video models keep visual lips closed until the scripted blocking cue while pushing audio onset earlier into the silent action window.

### Empirical Mandarin Speech Cadence

Count **spoken Mandarin syllables**, converting digits/prices into how they are read aloud:
- Example: `"59.9元"` → `"五十九块九"` (`5` syllables) or `"五十九点九元"` (`6` syllables).
- Example: `"1100个游戏币"` → `"一千一百个游戏币"` (`8` syllables).

| Cadence | Rate | Recommended Use |
| --- | --- | --- |
| Measured deadpan / restrained | `5.5–6.2` syllables/sec | Understated reactions, deadpan comedy, quiet interrogations |
| Natural everyday conversational | `6.3–7.2` syllables/sec | Standard clerk/bystander dialogue, natural price quotes, candid interviews |
| WARN tight / ERROR overload | `> 7.2 to 8.0 / > 8.0` syllables/sec | **Danger zone** — may cause early audio desync or clipped endings |

### 画布与发声预算

先按定稿试读。有录音时按实际音轨确定起止点。没有录音时，用口读音节数除以适合角色的语速估算净发声时间，另计实际停顿、动作留白和尾部剪辑余量。重叠声源分别计算，合并时避免重复计算重叠时间。句长和对白镜头比例均不决定文风。

根据完整气口和对方反应分段。停顿发生在语意或表演需要的位置，时长随情境而定。若现有画布放不下，先协调动作和剪点，再考虑延长画布或跨镜延续声音。保留[对白定稿及必传商业信息](dialogue-director.md)。

## 2. The `ZERO EARLY-SPEECH` Triple Lock

For visible speech at risk of starting too early in an Extended prompt, align the silent action across the three blocks. Replace the illustrative timings below with the actual performance windows.

1. **In `LOCKS`**:
   ```text
   - ZERO EARLY-SPEECH & EXACT 2.00S–4.60S FULL-LINE LIP-SYNC LOCK: From 0.00s through 1.95s, enforce strictly ZERO voice, ZERO speech, and ZERO dialogue while <subject>'s lips remain cleanly sealed shut throughout <lead-in action>. ONLY starting at 2.00s (after <physical trigger completes at 1.95s>) does speech audio begin in natural, frame-accurate lip synchronization: "<Clause 1>" (`2.00–2.85s`), brief 0.30s pause (`2.85–3.15s`), and "<Clause 2>" (`3.15–4.60s`), with distinct visible lip articulation matching every syllable—never rushing, clipping, or starting audio early. From 4.60s through 6.00s, <subject> closes lips naturally into a quiet hold through the final frame.
   ```
2. **In `FIRST FRAME AND BLOCKING`**:
   - Explicitly note `(lips tightly sealed, zero speech)` during `0.00–1.95s`.
   - Specify **Motivated Delivery** (gaze shift, breath/beat, casual physical business, or deliberate direct-to-lens look—never forced universal busy-work) and clause-by-clause timestamps inside `2.00–4.60s`.
   - Specify clean lip closure and hold through the canvas end.
3. **In `AUDIO`**:
   - Explicitly state `—with strictly ZERO speech or voice before 2.00s—then <subject>'s <Vocal Profile description> starting precisely at 2.00s ("<Clause 1>" 2.00–2.85s, brief silent beat, "<Clause 2>" 3.15–4.60s)` with natural room acoustics and explicit anti-announcer guardrail before ending with `Strictly dry natural ambient foley only.`

## 2.5 Vocal Acting Profiles (Anti-Announcer System)

Never default every speaking role to a single `low-projection / vocal fry` whisper—that creates its own monotone template. Choose the profile that fits the character's Voiceprint from Phase 1.5, while holding one shared floor: **real room acoustics + strictly zero commercial-announcer cadence or theatrical enunciation**.

| Vocal Profile | Typical Roles | Prompt Acoustic & Cadence Cues (for `AUDIO`) |
| --- | --- | --- |
| **1. Everyday Casual (`日常自然`)** | Store clerk, barista, bystander, friend | `unpolished everyday conversational tone, casual unhurried delivery, relaxed natural room acoustics, zero commercial-announcer polish` |
| **2. Deadpan Restrained (`冷面克制`)** | Deadpan boss, stoic inspector, dry-humor lead | `flat restrained deadpan delivery, minimal pitch fluctuation, deliberate brief beat before the second clause, natural room tone, zero theatrical emphasis` |
| **3. Emotionally Unsteady (`情绪波动失控`)** | Flustered customer, panicked staff, heated argument | `uneven flustered cadence, audible breath intake, slight mid-line speed-up and clipped rhythm, raw on-location acoustics, zero staged melodrama` |
| **4. Documentary / Reporter (`纪实新闻采访`)** | Street reporter, official briefing, bodycam officer | `clear matter-of-fact field-interview / on-duty cadence, crisp yet unscripted spoken rhythm, natural outdoor/hallway acoustics, zero TV-ad announcer projection` |
| **5. Deadpan-Earnest Comedy (`喜剧一本正经反差`)** | Absurd expert, overly serious clerk, sudden comedic flip | `earnest matter-of-fact sincerity (or abrupt comedic tempo break), grounded everyday vocal texture in real room air, zero exaggerated cartoon or commercial read` |

## 3. On-Screen Text vs. NLE Overlay Split

AI video models reliably garble dynamic small typography, timestamps, and scrolling banners.

- **Always add in post-production (NLE: CapCut / Premiere / AE)**:
  - Broadcast `● LIVE` badges and breaking-news chyrons;
  - Body-worn camera overlays (`REC ● 00:16:42  AXON BODY 4`);
  - Promotional price title cards and subtitles.
  - Lock the AI prompt positively + explicitly: `strictly zero on-screen text, chyrons, news banners, LIVE badges, timestamps, HUD overlays, subtitles, or watermarks.`
- **Keep in-camera only when diegetic & reference-locked**:
  - Physical storefront neon signs or handheld placards already rendered cleanly on a verified start-frame reference image.

## 4. Proactive Native Audio vs. NLE Dub Strategy

Do not treat NLE dubbing only as emergency repair—choose the audio path deliberately based on performance demands:

| Shot Dialogue Type | Recommended Audio Path | Why |
| --- | --- | --- |
| Short `3–10` syllable casual or deadpan lines | **Seedance native audio** (with Vocal Profile + `ZERO EARLY-SPEECH` lock) | High native naturalness with minimal acoustic drift; zero post-sync overhead. |
| Subtle comedic irony, regional dialect cadence, nuanced subtext, or high-stakes hero punchlines | **Native lip-sync + NLE human / reference-acted dub** | Let Seedance lock accurate lip articulation and micro-expressions; replace dry AI timbre in NLE with a natural phone/room recording (or reference-acted voice) blended with matching room reverb and ambient foley. |
| Visually clean clip with accurate mouth timing but mistimed/missing audio (verified via `inspect_video.py`) | **Zero-cost NLE rescue** | Mute raw clip and align fresh voice directly to the exact frame timestamp where lip opening starts (e.g., `2.40s` or `2.72s`). |
