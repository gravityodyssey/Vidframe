# Lip-Sync Timing Budget, Vocal Acting Profiles & Graphic Separation

Prevent "audio starts early while lips stay closed", clipped final syllables, flat commercial-announcer recitation, and garbled AI on-screen text.

按声源逐句区分画内、画外、旁白 VO、内心、电话、重叠对白和后配。J-cut 声音先入，L-cut 声音延续，按实际可见嘴部区间同步，电话和配音也按可见性判断。重叠按说话人单算并试听可懂度。非可见也核时间容量。以下闭嘴保护仅针对可见发声且有抢声风险的镜头，停顿与画布表为经验示例。普通话估算超载按生产预算处理，并非生理极限，录音实测优先。

## 1. Spoken Dialogue Timing Formula (Seedance 2.5)

When a prompt forces too many syllables into a narrow mouth-open window, video models keep visual lips closed until the scripted blocking cue while pushing audio onset earlier into the silent action window.

### Empirical Mandarin Speech Cadence

Count **spoken Mandarin syllables**, converting digits/prices into how they are read aloud:
- Example: `"59.9元"` → `"五十九块九"` (`5` syllables) or `"五十九点九元"` (`6` syllables).
- Example: `"1100个游戏币"` → `"一千一百个游戏币"` (`8` syllables).
- Natural everyday commercial quote: `"五十九块九，够你抓到我下班。"` (`5 + 7` = **12 spoken syllables**, comfortable on a 5s–6s canvas).
- Natural longer rundown / impatient burst: `"今天搞活动，五十九块九一千一百个币，抓不完别找我退。"` (`5 + 5 + 6 + 7` = **23 spoken syllables**, suggested 6s canvas with explicit pauses).

| Cadence | Rate | Recommended Use |
| --- | --- | --- |
| Measured deadpan / restrained | `5.5–6.2` syllables/sec | Understated reactions, deadpan comedy, quiet interrogations |
| Natural everyday conversational | `6.3–7.2` syllables/sec | Standard clerk/bystander dialogue, natural price quotes, candid interviews |
| WARN tight / ERROR overload | `> 7.2 to 8.0 / > 8.0` syllables/sec | **Danger zone** — may cause early audio desync or clipped endings |

### Canvas Duration Sizing Table (Aligned With Phase 1.5 Length Review Tiers)

Total canvas time = `Lead-in Silent Action` + `Spoken Window` + `Closed-Lip Hold (≥ 0.60s)`:

| Spoken Syllables | Phase 1.5 Review Tier | Minimum Speech Window | Recommended Lead-In | Recommended Hold | Canvas Setting |
| --- | --- | --- | --- | --- | --- |
| `3–10` syllables | Preferred concise range | `1.30–1.90s` | `1.80–2.40s` | `0.70–0.90s` | **5 seconds** |
| `11–15` syllables | Normal conversational range | `1.90–2.60s` | `1.50–2.00s` | `0.60–0.85s` | **5–6 seconds** (prefer **6s** if lead-in > 1.8s) |
| `16–25` syllables | Review trigger (verify dramatic motivation) | `2.60–3.60s` | `1.40–1.95s` | `0.65–0.85s` | **6 seconds** (mandatory) |
| `> 25` syllables | Heavy review (consider split or VO) | `> 3.60s` | Split across shots or trim lead-in | `≥ 0.60s` | **8 seconds** or split |

**Non-negotiable rule:** Never delete a mandatory business offer/price detail required by the client brief just to squeeze into a 5-second canvas. Default hard numbers/mechanics to physical props or clean NLE overlays when the brief permits (`references/dialogue-director.md`); when spoken delivery IS brief-mandated, bump the canvas to **6 seconds**, trim idle lead-in, and trim head/tail buffer cleanly in the NLE.

### 1.5 Non-Uniform Beat-and-Breath Pacing (Anti-Metronome Rule)

Splitting a line into evenly spaced syllable chunks teaches video models to read Mandarin like a textbook metronome. Preserve real spoken asymmetry:
- Keep single short clauses (`3–10` syllables) inside one unbroken breath rather than artificially slicing every 3 characters.
- Whenever a line pivots in attitude or lands a deadpan beat (e.g., `"抓不完……别走。"` or `"五十九块九，够你抓到我下班。"`), carve an explicit `0.25–0.45s` **silent beat** (`brief pause / subtle eye shift`) between clauses so speech bursts unevenly like real conversation.

## 2. The `ZERO EARLY-SPEECH` Triple Lock

Whenever silent physical action precedes speech (e.g., sliding coins or turning around before speaking), synchronize the silence boundary in **three separate blocks**:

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
