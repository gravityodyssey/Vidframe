# Lip-Sync Timing Budget, Anti-Early-Speech Lock & Graphic Separation

Prevent "audio starts early while lips stay closed", clipped final syllables, and garbled AI on-screen text.

## 1. Spoken Dialogue Timing Formula (Seedance 2.5)

When a prompt forces too many syllables into a narrow mouth-open window, video models keep visual lips closed until the scripted blocking cue while pushing audio onset earlier into the silent action window.

### Empirical Mandarin Speech Cadence

Count **spoken Mandarin syllables**, converting digits/prices into how they are read aloud:
- Example: `"59.9元"` → `"五十九块九"` (`5` syllables) or `"五十九点九元"` (`6` syllables).
- Example: `"1100个游戏币"` → `"一千一百个游戏币"` (`8` syllables).
- Full line `"还怪手气差？59.9元，1100个游戏币——有本事全抓空。"` ≈ `5 + 5 + 8 + 5` = **23 spoken syllables**.

| Cadence | Rate | Recommended Use |
| --- | --- | --- |
| Measured deadpan / dramatic | `5.5–6.2` syllables/sec | Crime-boss punchlines, interrogations |
| Natural crisp commercial | `6.5–7.2` syllables/sec | Standard hooks with numbers/offers |
| Hard ceiling (overload risk) | `> 7.5` syllables/sec | **Danger zone** — triggers early audio desync or clipped endings |

### Canvas Duration Sizing Table

Total canvas time = `Lead-in Silent Action` + `Spoken Window` + `Closed-Lip Hold (≥ 0.60s)`:

| Spoken Syllables | Minimum Speech Window | Recommended Lead-In | Recommended Hold | Canvas Setting |
| --- | --- | --- | --- | --- |
| `4–10` syllables | `1.50–1.90s` | `1.80–2.40s` | `0.70–0.90s` | **5 seconds** |
| `11–18` syllables | `2.00–2.80s` | `1.40–1.90s` | `0.60–0.80s` | **5–6 seconds** (prefer **6s**) |
| `19–25` syllables | `3.00–3.50s` | `1.50–1.95s` | `0.65–0.85s` | **6 seconds** (mandatory) |
| `> 25` syllables | `> 3.60s` | Split across shots or compress non-vocal action | `≥ 0.60s` | **8 seconds** or split |

**Non-negotiable rule:** Never delete a mandatory business offer/price phrase just to squeeze into a 5-second canvas. Bump the canvas to **6 seconds**, trim the idle opening (`0.00–0.35s`) and push/action (`0.35–1.95s`), and trim head/tail buffer cleanly in the NLE.

## 2. The `ZERO EARLY-SPEECH` Triple Lock

Whenever silent physical action precedes speech (e.g., pushing coins or turning around before speaking), synchronize the silence boundary in **three separate blocks**:

1. **In `LOCKS`**:
   ```text
   - ZERO EARLY-SPEECH & EXACT 2.00S–5.20S FULL-LINE LIP-SYNC LOCK: From 0.00s through 1.95s, enforce strictly ZERO voice, ZERO speech, and ZERO dialogue while <subject>'s lips remain cleanly sealed shut throughout <lead-in action>. ONLY starting at 2.00s (after <physical trigger completes at 1.95s>) does speech audio begin in crisp, frame-accurate lip synchronization across the 3.20-second speaking window: "<Clause 1>" (`2.00–2.75s`), "<Clause 2>" (`2.75–4.35s`), and "<Clause 3>" (`4.35–5.20s`), with distinct visible lip articulation matching every syllable—never rushing, clipping, or starting audio early. From 5.20s through 6.00s (a clean 0.80s hold), <subject> shuts lips cleanly into a calm deadpan stare through the final frame.
   ```
2. **In `FIRST FRAME AND BLOCKING`**:
   - Explicitly note `(lips tightly sealed, zero speech)` during `0.00–1.95s`.
   - Give clause-by-clause articulation timestamps inside `2.00–5.20s`.
   - Specify clean lip closure and hold from `5.20–6.00s`.
3. **In `AUDIO`**:
   - Explicitly state `—with strictly ZERO speech or voice before 2.00s—then <subject>'s dry voice starting precisely at 2.00s ("<Clause 1>" 2.00–2.75s, ...)` before ending with `Strictly dry natural ambient foley only.`

## 3. On-Screen Text vs. NLE Overlay Split

AI video models reliably garble dynamic small typography, timestamps, and scrolling banners.

- **Always add in post-production (NLE: CapCut / Premiere / AE)**:
  - Broadcast `● LIVE` badges and breaking-news chyrons;
  - Body-worn camera overlays (`REC ● 00:16:42  AXON BODY 4`);
  - Promotional price title cards and subtitles.
  - Lock the AI prompt positively + explicitly: `strictly zero on-screen text, chyrons, news banners, LIVE badges, timestamps, HUD overlays, subtitles, or watermarks.`
- **Keep in-camera only when diegetic & reference-locked**:
  - Physical storefront neon signs or handheld placards already rendered cleanly on a verified start-frame reference image.

## 4. Fast NLE Rescue Alternative (Zero Re-Generation)

When an existing clip has clean visuals and accurate mouth opening but wrong/missing audio (verified via `"${SKILL_DIR}/scripts/inspect_video.py"`), offer the user both paths transparently:
1. **Native re-generation**: Updated 6s prompt with `ZERO EARLY-SPEECH` lock (clean raw asset).
2. **Zero-cost NLE dub**: Mute the clip in the NLE and align fresh voiceover directly to the exact frame timestamp where mouth opening begins (e.g., `2.40s` or `2.72s`).
