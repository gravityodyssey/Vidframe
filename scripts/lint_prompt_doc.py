#!/usr/bin/env python3
"""
Vidframe Prompt Document Linter (lint_prompt_doc.py)
Validates Seedance 2.5 / AI Cinema Markdown prompt documents (`--mode cinema`)
and 9:16 apparel porcelain-mannequin prompt packs (`--mode apparel`, auto-detected):
  1. Cinema mode: Markdown formatting, 9 mandatory uppercase video blocks, AUDIO tail,
     canvas duration alignment, still/cover hygiene, and Mandarin lip-sync timing
  2. Apparel mode: 9:16 aspect locks, >=4s single-I2V floor, zero BGM/audio/engine terms,
     no 38mm in video prompts, medium/close-up floor/podium/plinth/ceiling/stand bans,
     menswear static-plinth/monochrome isolation, rigidity locks, and motion amplitude checks
"""

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

REQUIRED_VIDEO_SECTIONS = [
    "GLOBAL STYLE",
    "SCENE",
    "CHARACTERS",
    "LOCATION",
    "LOCKS",
    "FIRST FRAME AND BLOCKING",
    "OPTICS / CAMERA",
    "LIGHTING",
    "AUDIO",
]

AUDIO_TAIL = "Strictly dry natural ambient foley only."

STILL_RISKY_PATTERNS = [
    (r"\bdistortion\b", "distortion"),
    (r"\bwarped\b", "warped"),
    (r"\bdistorted\b", "distorted"),
    (r"\bchaotic crowd\b", "chaotic crowd"),
    (r"\bmid-air kick\b", "mid-air kick"),
    (r"\bflying kick\b", "flying kick"),
    (r"\bmotion-blurred\s+(?:people|pedestrians|crowd)\b", "motion-blurred people"),
]

NEGATION_PREFIX = re.compile(
    r"(?:zero|no|without|free of|avoid|never)\s+(?:\w+\s+){0,3}$", re.IGNORECASE
)

HUMAN_TERMS = re.compile(
    r"\b(?:officer|officers|man|woman|men|women|pedestrian|pedestrians|crowd|person|people|driver|passenger|clerk|patron|couple)\b",
    re.IGNORECASE,
)

PROPORTION_GUARDS = re.compile(
    r"(?:natural\s+(?:human\s+)?(?:body\s+)?proportions|optical\s+safe\s+zone|distinct\s+separate\s+silhouettes)",
    re.IGNORECASE,
)


COVER_SLOP_PATTERNS = [
    (r"\b(?:brushed-?(?:brass\s+)?gold|metallic\s+gold)\s+(?:display|text|typography|font|foil)\b", "metallic gold text"),
    (r"\b(?:red\s+arrows?|yellow\s+circles?|starburst\s+badges?)\b", "clickbait graphic overlay"),
    (r"\bopen-mouth(?:ed)?\s+(?:surprise|shock|face)\b", "open-mouth clickbait cliché"),
    (r"\b(?:divider\s+lines?|hairline\s+divider|artificial\s+dark\s+sidebar)\b", "ad-flyer panel/divider"),
    (r"\b(?:purple|violet)\s+(?:tint|haze|gradient|glow)\b", "violet/purple tint slop"),
]

COVER_HEADING_RE = re.compile(r"(?:封面|thumbnail|cover)", re.IGNORECASE)


@dataclass
class Finding:
    level: str  # ERROR or WARN
    line: int
    section: str
    message: str


def estimate_mandarin_syllables(text: str) -> int:
    """Estimate spoken Mandarin syllables including Chinese price/number readings."""
    syllables = 0

    # Handle Chinese price form like "59.9元" -> "五十九块九" (5 syllables, not 6)
    def replace_price(m: re.Match) -> str:
        nonlocal syllables
        whole, frac = m.group(1), m.group(2)
        w_val = int(whole) if whole.isdigit() else 0
        w_syl = 1 if w_val < 10 else (3 if w_val < 100 else 4)
        syllables += w_syl + 1 + len(frac)  # e.g. 五十九 + 块 + 九
        return ""

    stripped = re.sub(r"(\d+)\.(\d+)\s*元", replace_price, text)

    # Expand remaining decimal/integer numbers (e.g. 59.9 -> 5, 1100 -> 4)
    def replace_num(m: re.Match) -> str:
        nonlocal syllables
        raw = m.group(0)
        if "." in raw:
            whole, frac = raw.split(".", 1)
            w_val = int(whole) if whole.isdigit() else 0
            w_syl = 1 if w_val < 10 else (3 if w_val < 100 else 4)
            syllables += w_syl + 1 + len(frac)
        else:
            n = len(raw)
            if raw.endswith("00") and n == 4:
                syllables += 4  # e.g. 一千一百
            elif n <= 2:
                syllables += max(1, n + (1 if n == 2 else 0))
            else:
                syllables += n
        return ""

    stripped = re.sub(r"\d+(?:\.\d+)?", replace_num, stripped)
    cjk_chars = re.findall(r"[\u4e00-\u9fff]", stripped)
    syllables += len(cjk_chars)
    return syllables


def extract_spoken_chinese_quotes(block_text: str) -> list[str]:
    """Extract likely spoken Chinese dialogue quotes (excluding storefront signs / HUD tags)."""
    candidates = []
    # Match "..." or “...” or 「...」
    patterns = [
        r'"([^"\n]{3,80})"',
        r"“([^”\n]{3,80})”",
        r"「([^」\n]{3,80})」",
    ]
    signage_ban = re.compile(r"(?:JOYOUS\s+CAMP|CAM\s+\d+|Entrance|LIVE|AXON|BREAKING|娃娃集合营)", re.IGNORECASE)
    for pat in patterns:
        for m in re.finditer(pat, block_text):
            q = m.group(1).strip()
            cjk = re.findall(r"[\u4e00-\u9fff]", q)
            if len(cjk) < 3:
                continue
            if signage_ban.search(q):
                continue
            candidates.append(q)
    return candidates


def parse_heading_canvas_seconds(heading: str) -> float | None:
    m = re.search(r"画布设\s*\*{0,2}\s*(\d+(?:\.\d+)?)\s*秒", heading)
    return float(m.group(1)) if m else None


def find_dialogue_window(video_text: str) -> tuple[float, float] | None:
    """Find the primary spoken dialogue start and end timestamps inside a video prompt."""
    # Look for explicit lock headers or speaking window mentions first
    patterns = [
        r"EXACT\s+(\d+(?:\.\d+)?)S\s*[–-]\s*(\d+(?:\.\d+)?)S",
        r"speaking\s+window\s*\(`?(\d+(?:\.\d+)?)\s*[–-]\s*(\d+(?:\.\d+)?)s`?\)",
        r"From\s+(\d+(?:\.\d+)?)s?\s+to\s+(\d+(?:\.\d+)?)s?.{0,220}?(?:delivers?|delivering|speaks?|speech|lip-sync|articulation|punchline)",
        r"From\s+(\d+(?:\.\d+)?)s?\s*[–-]\s*(\d+(?:\.\d+)?)s?.{0,220}?(?:delivers?|delivering|speaks?|speech|lip-sync|articulation|punchline)",
    ]
    for pat in patterns:
        m = re.search(pat, video_text, re.IGNORECASE | re.DOTALL)
        if m:
            st, en = float(m.group(1)), float(m.group(2))
            if en > st:
                return (st, en)
    return None


def lint_document(path: Path) -> tuple[list[Finding], dict]:
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    findings: list[Finding] = []
    stats = {"still_prompts": 0, "video_prompts": 0, "node_blocks": 0}

    cur_h1 = "(top)"
    cur_h2 = "(top)"
    cur_h1_sec = None
    cur_h2_sec = None

    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        if line.startswith("# ") and not line.startswith("## "):
            cur_h1 = stripped
            cur_h2 = stripped
            cur_h1_sec = parse_heading_canvas_seconds(cur_h1)
            cur_h2_sec = None
            i += 1
            continue

        if line.startswith("## "):
            cur_h2 = stripped
            cur_h2_sec = parse_heading_canvas_seconds(cur_h2)
            i += 1
            continue

        # Check **推荐连接的节点** blocks for 禁连项
        if stripped == "**推荐连接的节点**":
            stats["node_blocks"] += 1
            block_start = i + 1
            j = i + 1
            has_ban = False
            if j < n and lines[j].strip() == "":
                findings.append(
                    Finding(
                        "WARN",
                        j + 1,
                        cur_h2,
                        "Blank line immediately after **推荐连接的节点** (spec prefers zero blank line).",
                    )
                )
            while j < n:
                s = lines[j].strip()
                if s.startswith("#") or s in ("**首帧静态prompt**", "**封面静态prompt**", "**视频prompt**", "---"):
                    break
                if "**禁连项**" in s:
                    has_ban = True
                j += 1
            if not has_ban:
                findings.append(
                    Finding(
                        "ERROR",
                        block_start,
                        cur_h2,
                        "Missing '- **禁连项**：' entry inside **推荐连接的节点** block.",
                    )
                )
            i = j
            continue

        # Check **首帧静态prompt**, **封面静态prompt**, and **视频prompt** blocks
        if stripped in ("**首帧静态prompt**", "**封面静态prompt**", "**视频prompt**"):
            is_video = stripped == "**视频prompt**"
            is_cover = stripped == "**封面静态prompt**" or bool(COVER_HEADING_RE.search(cur_h2))
            header_line = i + 1
            j = i + 1
            if j < n and lines[j].strip() == "":
                findings.append(
                    Finding(
                        "ERROR",
                        j + 1,
                        cur_h2,
                        f"Blank line found immediately after {stripped}; must open ```text on the next line.",
                    )
                )
                while j < n and lines[j].strip() == "":
                    j += 1

            if j >= n or not lines[j].strip().startswith("```"):
                findings.append(
                    Finding("ERROR", header_line, cur_h2, f"{stripped} is not followed by a fenced code block.")
                )
                i += 1
                continue

            if lines[j].strip() != "```text":
                findings.append(
                    Finding(
                        "WARN",
                        j + 1,
                        cur_h2,
                        f"Expected ```text fence after {stripped}, found '{lines[j].strip()}'.",
                    )
                )

            code_start = j + 1
            k = code_start
            while k < n and lines[k].strip() != "```":
                k += 1
            if k >= n:
                findings.append(Finding("ERROR", code_start, cur_h2, f"Unclosed code fence after {stripped}."))
                break

            body_lines = lines[code_start:k]
            body = "\n".join(body_lines)

            if not is_video:
                stats["still_prompts"] += 1
                lint_still_prompt(body, code_start + 1, cur_h2, findings)
                if is_cover:
                    lint_cover_prompt(body, code_start + 1, cur_h2, findings)
            else:
                stats["video_prompts"] += 1
                expected_sec = cur_h2_sec if cur_h2_sec is not None else cur_h1_sec
                lint_video_prompt(body, body_lines, code_start + 1, cur_h2, expected_sec, findings)

            i = k + 1
            continue

        i += 1

    return findings, stats


def lint_still_prompt(body: str, start_line: int, section: str, findings: list[Finding]) -> None:
    for pat, label in STILL_RISKY_PATTERNS:
        for m in re.finditer(pat, body, re.IGNORECASE):
            prefix = body[max(0, m.start() - 35) : m.start()]
            if NEGATION_PREFIX.search(prefix):
                continue
            # Allow subtle barrel distortion specifically describing a CRT monitor screen
            ctx = body[max(0, m.start() - 50) : min(len(body), m.end() + 50)]
            if label == "distortion" and re.search(r"CRT|barrel\s+distortion", ctx, re.IGNORECASE):
                continue
            findings.append(
                Finding(
                    "WARN",
                    start_line,
                    section,
                    f"Risky still-frame keyword '{label}' found (may deform NPCs/limbs): '...{ctx.strip()}...'",
                )
            )

    if re.search(r"\b(?:fisheye|16mm)\b", body, re.IGNORECASE) and HUMAN_TERMS.search(body):
        if not PROPORTION_GUARDS.search(body):
            findings.append(
                Finding(
                    "WARN",
                    start_line,
                    section,
                    "Stylized fisheye/16mm still includes human subjects without explicit natural-proportion or optical-safe-zone protection.",
                )
            )

    if not re.search(r"zero\s+(?:[\w,\s-]+)?(?:subtitles|watermarks|text)", body, re.IGNORECASE):
        findings.append(
            Finding(
                "WARN",
                start_line,
                section,
                "Still-frame prompt lacks explicit zero-text / zero-subtitles / zero-watermarks guardrail.",
            )
        )


def lint_cover_prompt(body: str, start_line: int, section: str, findings: list[Finding]) -> None:
    for pat, label in COVER_SLOP_PATTERNS:
        for m in re.finditer(pat, body, re.IGNORECASE):
            prefix = body[max(0, m.start() - 35) : m.start()]
            if NEGATION_PREFIX.search(prefix):
                continue
            ctx = body[max(0, m.start() - 40) : min(len(body), m.end() + 40)]
            findings.append(
                Finding(
                    "WARN",
                    start_line,
                    section,
                    f"Cover anti-slop warning ('{label}'): '...{ctx.strip()}...'",
                )
            )

    # Enforce 1-4 short words typography discipline if baked-in quotes exist
    quotes = re.findall(r'"([^"\n]{2,80})"', body)
    total_quotes = list(dict.fromkeys(q.strip() for q in quotes if not q.strip().startswith("#")))
    if len(total_quotes) > 1:
        findings.append(
            Finding(
                "WARN",
                start_line,
                section,
                f"Cover specifies {len(total_quotes)} separate quoted text blocks ({total_quotes}); keep max 1 distilled headline (0-4 words).",
            )
        )
    for q in total_quotes:
        cjk = re.findall(r"[\u4e00-\u9fff]", q)
        words = q.split()
        if len(cjk) > 6 or (not cjk and len(words) > 4):
            findings.append(
                Finding(
                    "WARN",
                    start_line,
                    section,
                    f"Cover headline too long for 160x90 px readability ('{q}'); distill to 1-4 words (<= 6 Chinese characters).",
                )
            )


def lint_video_prompt(
    body: str,
    body_lines: list[str],
    start_line: int,
    section: str,
    expected_sec: float | None,
    findings: list[Finding],
) -> None:
    # 1. Check all 9 uppercase headers in exact order
    positions = {}
    for idx, ln in enumerate(body_lines):
        s = ln.strip()
        if s in REQUIRED_VIDEO_SECTIONS and s not in positions:
            positions[s] = idx

    missing = [sec for sec in REQUIRED_VIDEO_SECTIONS if sec not in positions]
    if missing:
        findings.append(
            Finding(
                "ERROR",
                start_line,
                section,
                f"Video prompt missing mandatory sections: {', '.join(missing)}",
            )
        )
    else:
        ordered = [positions[sec] for sec in REQUIRED_VIDEO_SECTIONS]
        if ordered != sorted(ordered):
            findings.append(
                Finding(
                    "ERROR",
                    start_line,
                    section,
                    "Video prompt 9 mandatory sections are out of canonical order.",
                )
            )

    # 2. Check LOCKS bullet format
    if "LOCKS" in positions and "FIRST FRAME AND BLOCKING" in positions:
        locks_text = "\n".join(body_lines[positions["LOCKS"] + 1 : positions["FIRST FRAME AND BLOCKING"]])
        if not re.search(r"^\s*-\s+[A-Z0-9.\s/&–-]+\bLOCK\b", locks_text, re.MULTILINE):
            findings.append(
                Finding("WARN", start_line + positions["LOCKS"], section, "LOCKS section has no '- ... LOCK:' item.")
            )

    # 3. Check FIRST FRAME AND BLOCKING structure & Shot end timestamp
    max_shot_end = None
    if "FIRST FRAME AND BLOCKING" in positions and "OPTICS / CAMERA" in positions:
        ffb_text = "\n".join(body_lines[positions["FIRST FRAME AND BLOCKING"] + 1 : positions["OPTICS / CAMERA"]])
        if not re.search(r"^\s*(?:Opens identically on|Locked directly on)\b", ffb_text):
            findings.append(
                Finding(
                    "WARN",
                    start_line + positions["FIRST FRAME AND BLOCKING"],
                    section,
                    "FIRST FRAME AND BLOCKING should open with 'Opens identically on ...' or 'Locked directly on ...'.",
                )
            )
        shots = re.findall(r"Shot\s+\d+\s*\((\d+(?:\.\d+)?)\s*[–-]\s*(\d+(?:\.\d+)?)s\):", ffb_text)
        if not shots:
            findings.append(
                Finding(
                    "ERROR",
                    start_line + positions["FIRST FRAME AND BLOCKING"],
                    section,
                    "FIRST FRAME AND BLOCKING missing 'Shot 1 (0.0–X.Xs):' timestamp header.",
                )
            )
        else:
            max_shot_end = max(float(en) for _, en in shots)

    # 4. Check AUDIO tail
    if "AUDIO" in positions:
        audio_text = "\n".join(body_lines[positions["AUDIO"] + 1 :]).strip()
        if not audio_text.endswith(AUDIO_TAIL):
            findings.append(
                Finding(
                    "ERROR",
                    start_line + positions["AUDIO"],
                    section,
                    f"AUDIO section must end verbatim with '{AUDIO_TAIL}'.",
                )
            )

    # 5. Check canvas duration consistency
    gs_sec = None
    if "GLOBAL STYLE" in positions and "SCENE" in positions:
        gs_text = "\n".join(body_lines[positions["GLOBAL STYLE"] + 1 : positions["SCENE"]])
        m_gs = re.search(r"\bOne\s+(\d+(?:\.\d+)?)-second\b", gs_text, re.IGNORECASE)
        if m_gs:
            gs_sec = float(m_gs.group(1))

    if expected_sec is not None:
        if gs_sec is not None and abs(gs_sec - expected_sec) > 0.05:
            findings.append(
                Finding(
                    "ERROR",
                    start_line,
                    section,
                    f"Canvas duration mismatch: heading declares {expected_sec}s but GLOBAL STYLE states {gs_sec}s.",
                )
            )
        if max_shot_end is not None and abs(max_shot_end - expected_sec) > 0.05:
            findings.append(
                Finding(
                    "ERROR",
                    start_line,
                    section,
                    f"Canvas duration mismatch: heading declares {expected_sec}s but final Shot ends at {max_shot_end}s.",
                )
            )

    # 6. Mandarin lip-sync overload & zero-early-speech check
    quotes = extract_spoken_chinese_quotes(body)
    if quotes:
        # Deduplicate sub-clauses contained inside a full sentence quote
        unique_quotes = []
        for q in sorted(set(quotes), key=len, reverse=True):
            if not any(q in existing for existing in unique_quotes):
                unique_quotes.append(q)
        total_syllables = sum(estimate_mandarin_syllables(q) for q in unique_quotes)
        win = find_dialogue_window(body)
        if win:
            st, en = win
            dur = en - st
            rate = total_syllables / dur if dur > 0 else 999.0
            if rate > 8.0:
                rec = total_syllables / 6.8
                findings.append(
                    Finding(
                        "ERROR",
                        start_line,
                        section,
                        f"LIP-SYNC OVERLOAD: ~{total_syllables} Mandarin syllables ({' / '.join(unique_quotes)}) squeezed into {dur:.2f}s ({st:.2f}–{en:.2f}s, {rate:.1f} syl/s > 8.0). Expand window to >= {rec:.2f}s (consider 6s canvas) to avoid early-speech desync.",
                    )
                )
            elif rate > 7.2:
                findings.append(
                    Finding(
                        "WARN",
                        start_line,
                        section,
                        f"Tight Mandarin lip-sync pace: ~{total_syllables} syllables in {dur:.2f}s ({rate:.1f} syl/s). Verify natural pacing.",
                    )
                )
            if st >= 0.50:
                has_silence_lock = bool(
                    re.search(
                        r"ZERO\s+EARLY-SPEECH|ZERO\s+voice|ZERO\s+speech|lips\s+(?:remain\s+)?(?:cleanly\s+|tightly\s+)?(?:sealed|closed)",
                        body,
                        re.IGNORECASE,
                    )
                )
                if not has_silence_lock:
                    findings.append(
                        Finding(
                            "WARN",
                            start_line,
                            section,
                            f"Spoken dialogue starts at {st:.2f}s without an explicit ZERO EARLY-SPEECH / sealed-lips silence lock during 0.00–{st:.2f}s.",
                        )
                    )


APPAREL_FORBIDDEN_GLOBAL = [
    (r"\b(?:BGM|soundtrack|background music|sound effects?|ambient foley|dry natural ambient foley)\b", "BGM/audio/foley"),
    (r"\b(?:Unreal Engine|Octane Render|Raytracing|V-Ray|Cinema 4D|Blender Cycles)\b", "game-engine/3D buzzword"),
    (r"^\s*(?:GLOBAL STYLE|FIRST FRAME AND BLOCKING|OPTICS / CAMERA|AUDIO)\s*$", "9-block cinema tag"),
]

APPAREL_CLOSEUP_FORBIDDEN = re.compile(
    r"\b(?:floor|podium|plinth|ceiling|metal\s+pole|display\s+stand|pedestal|bust|waist\s+cut-off)\b",
    re.IGNORECASE,
)

APPAREL_STILL_NEGATIVE_TRIGGERS = re.compile(
    r"\b(?:no\s+podium|never\s+bare\s+legs|no\s+hood|no\s+skirt|no\s+floor|no\s+ceiling)\b",
    re.IGNORECASE,
)

APPAREL_HUMAN_MOTION = re.compile(
    r"\b(?:breathing|blinking|head\s+turn|hair\s+sway|eye\s+shift|eye\s+movement)\b",
    re.IGNORECASE,
)

APPAREL_NEGATION_WINDOW = re.compile(
    r"(?:zero|no|without|never|free\s+of|strictly\s+zero)\b",
    re.IGNORECASE,
)

APPAREL_WEAK_MOTION = re.compile(
    r"\b(?:[1-9]|1[0-2])\s*-?\s*degrees?\b|\bmicro-tilt\b|\bmicro-arc\b",
    re.IGNORECASE,
)

APPAREL_BOOT_ORIGIN = re.compile(
    r"(?:starting|rising|tilting\s+down|dipping)\s+(?:directly\s+)?(?:from|onto|toward)\s+(?:the\s+)?(?:boots|shoes)",
    re.IGNORECASE,
)


def detect_document_mode(text: str) -> str:
    has_cinema_headers = bool(
        re.search(r"^\*\*(?:首帧静态prompt|封面静态prompt|视频prompt)\*\*\s*$", text, re.MULTILINE)
    )
    has_apparel_headers = bool(
        re.search(r"^#{2,4}\s+(?:首帧\s*0?\d+|视频节点\s*0?\d+|.*5\s*镜合并)", text, re.MULTILINE)
    )
    if has_apparel_headers and not has_cinema_headers:
        return "apparel"
    return "cinema"


def lint_apparel_common(body: str, start_line: int, section: str, findings: list[Finding]) -> None:
    for pat, label in APPAREL_FORBIDDEN_GLOBAL:
        m = re.search(pat, body, re.IGNORECASE | re.MULTILINE)
        if m:
            findings.append(
                Finding(
                    "ERROR",
                    start_line,
                    section,
                    f"Forbidden apparel-workflow token ({label}): '{m.group(0).strip()}'.",
                )
            )
    if "9:16" not in body:
        findings.append(
            Finding(
                "ERROR",
                start_line,
                section,
                "Missing explicit '9:16' aspect-ratio lock inside prompt body.",
            )
        )


def lint_apparel_document(path: Path) -> tuple[list[Finding], dict]:
    raw = path.read_text(encoding="utf-8-sig")
    lines = raw.splitlines()
    findings: list[Finding] = []
    stats = {"still_prompts": 0, "video_prompts": 0, "node_blocks": 0}

    is_menswear = bool(
        re.search(r"男装|男白模|male\s+(?:display\s+)?mannequin|male\s+porcelain|menswear", raw, re.IGNORECASE)
    )
    is_long_coat = bool(re.search(r"below-knee|mid-calf|knee-level", raw, re.IGNORECASE))

    cur_heading = "(top)"
    i = 0
    n = len(lines)
    while i < n:
        stripped = lines[i].strip()
        if re.match(r"^#{2,4}\s+", stripped):
            cur_heading = stripped
            i += 1
            continue

        if stripped.startswith("```"):
            code_start = i + 1
            k = code_start
            while k < n and lines[k].strip() != "```":
                k += 1
            if k >= n:
                findings.append(Finding("ERROR", code_start, cur_heading, "Unclosed code fence."))
                break
            body = "\n".join(lines[code_start:k]).strip()
            line_no = code_start + 1

            is_still = bool(re.search(r"首帧\s*0?\d+", cur_heading)) and not bool(
                re.search(r"视频节点|合并|直出", cur_heading)
            )
            is_i2v = bool(re.search(r"视频节点\s*0?\d+", cur_heading))
            is_merged = bool(re.search(r"5\s*镜合并|多镜直出|Seedance", cur_heading, re.IGNORECASE))

            if is_still:
                stats["still_prompts"] += 1
                if re.search(r"参考[：:]", cur_heading):
                    stats["node_blocks"] += 1
                lint_apparel_common(body, line_no, cur_heading, findings)

                is_fullbody = bool(re.search(r"全身|全景", cur_heading))
                is_rear = bool(re.search(r"背面|后背|后左|后右", cur_heading))

                if not is_fullbody:
                    m_forb = APPAREL_CLOSEUP_FORBIDDEN.search(body)
                    if m_forb:
                        findings.append(
                            Finding(
                                "ERROR",
                                line_no,
                                cur_heading,
                                f"Medium/close-up still contains forbidden token '{m_forb.group(0)}' (causes pull-back or retail pole stand).",
                            )
                        )

                m_neg = APPAREL_STILL_NEGATIVE_TRIGGERS.search(body)
                if m_neg:
                    findings.append(
                        Finding(
                            "WARN",
                            line_no,
                            cur_heading,
                            f"Negative trigger phrasing '{m_neg.group(0)}' in still prompt; replace with positive physical description.",
                        )
                    )

                if is_menswear:
                    if re.search(r"circular[\w\s-]{0,30}turntable|travertine\s+turntable", body, re.IGNORECASE):
                        findings.append(
                            Finding(
                                "ERROR",
                                line_no,
                                cur_heading,
                                "Menswear track uses static rectangular slate-and-steel plinth, not a circular travertine turntable.",
                            )
                        )
                    if re.search(
                        r"dark-brown\s+almond\s+eyes|nude-beige\s+lips|female\s+BJD|chest-length\s+silky\s+dark-brown",
                        body,
                        re.IGNORECASE,
                    ):
                        findings.append(
                            Finding(
                                "ERROR",
                                line_no,
                                cur_heading,
                                "Menswear still contains female BJD facial/hair identity terms (male mannequin is monochrome sculpted white).",
                            )
                        )

                if is_rear and is_fullbody and is_long_coat and re.search(r"mini\s+skirt|pleated\s+skirt", body, re.IGNORECASE):
                    findings.append(
                        Finding(
                            "WARN",
                            line_no,
                            cur_heading,
                            "Rear full-body still of a long coat mentions a mini/pleated skirt (risks hallucinating a skirt peeking below knee hem).",
                        )
                    )

            elif is_i2v:
                stats["video_prompts"] += 1
                lint_apparel_common(body, line_no, cur_heading, findings)

                m_dur = re.search(r"(\d+(?:\.\d+)?)\s*(?:s\b|秒)", cur_heading, re.IGNORECASE)
                if m_dur and float(m_dur.group(1)) < 4.0:
                    findings.append(
                        Finding(
                            "ERROR",
                            line_no,
                            cur_heading,
                            f"Single I2V duration ({m_dur.group(1)}s) is below the mandatory 4s minimum floor.",
                        )
                    )

                if "\n\n" in body:
                    findings.append(
                        Finding(
                            "WARN",
                            line_no,
                            cur_heading,
                            "Single I2V prompt should be one continuous action-first English paragraph.",
                        )
                    )

                if re.search(r"\b38mm\b", body, re.IGNORECASE):
                    findings.append(
                        Finding(
                            "ERROR",
                            line_no,
                            cur_heading,
                            "Video prompt contains '38mm' (keep 38mm in full-body stills only; omit from I2V to avoid letterbox bars/stretching).",
                        )
                    )

                is_fullbody_v = bool(re.search(r"全身|全景", cur_heading))
                if not is_fullbody_v:
                    m_forb = APPAREL_CLOSEUP_FORBIDDEN.search(body)
                    if m_forb:
                        findings.append(
                            Finding(
                                "ERROR",
                                line_no,
                                cur_heading,
                                f"Medium/close-up I2V contains forbidden token '{m_forb.group(0)}'.",
                            )
                        )

                for m_boot in APPAREL_BOOT_ORIGIN.finditer(body):
                    pre = body[max(0, m_boot.start() - 35) : m_boot.start()]
                    if not APPAREL_NEGATION_WINDOW.search(pre):
                        findings.append(
                            Finding(
                                "ERROR",
                                line_no,
                                cur_heading,
                                f"Camera motion starts from or dips toward footwear: '{m_boot.group(0)}'.",
                            )
                        )

                m_weak = APPAREL_WEAK_MOTION.search(body)
                if m_weak:
                    findings.append(
                        Finding(
                            "WARN",
                            line_no,
                            cur_heading,
                            f"Small movement amplitude '{m_weak.group(0)}' may look nearly static in Seedance 2.5.",
                        )
                    )

                for m_hm in APPAREL_HUMAN_MOTION.finditer(body):
                    pre = body[max(0, m_hm.start() - 75) : m_hm.start()]
                    if not APPAREL_NEGATION_WINDOW.search(pre):
                        findings.append(
                            Finding(
                                "ERROR",
                                line_no,
                                cur_heading,
                                f"Unguarded human motion term '{m_hm.group(0)}' violates 100% rigid mannequin lock.",
                            )
                        )

                if is_menswear:
                    if re.search(r"motorized[\w\s-]{0,30}turntable|turntable\s+rotat|circular[\w\s-]{0,30}turntable", body, re.IGNORECASE):
                        findings.append(
                            Finding(
                                "ERROR",
                                line_no,
                                cur_heading,
                                "Menswear video triggers turntable rotation on a static rectangular slate plinth (use camera-driven motion only).",
                            )
                        )

            elif is_merged:
                stats["video_prompts"] += 1
                lint_apparel_common(body, line_no, cur_heading, findings)

                if re.search(r"\b38mm\b", body, re.IGNORECASE):
                    findings.append(
                        Finding(
                            "ERROR",
                            line_no,
                            cur_heading,
                            "Merged Seedance prompt contains '38mm' (omit 38mm from video prompts to avoid letterbox bars/stretching).",
                        )
                    )

                shots = re.findall(r"Shot\s+\d+\s*\((\d+(?:\.\d+)?)\s*[–-]\s*(\d+(?:\.\d+)?)s", body)
                if len(shots) != 5:
                    findings.append(
                        Finding(
                            "WARN",
                            line_no,
                            cur_heading,
                            f"Expected 5 timestamped shots in merged Seedance prompt, found {len(shots)}.",
                        )
                    )
                else:
                    end_sec = max(float(en) for _, en in shots)
                    if end_sec < 13.0 or end_sec > 15.0:
                        findings.append(
                            Finding(
                                "WARN",
                                line_no,
                                cur_heading,
                                f"Merged Seedance duration ends at {end_sec}s (expected 13–15s).",
                            )
                        )

                if is_menswear and re.search(
                    r"motorized[\w\s-]{0,30}turntable|turntable\s+rotat|circular[\w\s-]{0,30}turntable",
                    body,
                    re.IGNORECASE,
                ):
                    findings.append(
                        Finding(
                            "ERROR",
                            line_no,
                            cur_heading,
                            "Menswear merged prompt references turntable rotation on a static rectangular slate plinth.",
                        )
                    )

            i = k + 1
            continue

        i += 1

    return findings, stats


def main():
    parser = argparse.ArgumentParser(
        description="Lint Seedance 2.5 / Vidframe Markdown prompt documents for cinema, cover, and apparel mannequin workflows."
    )
    parser.add_argument("file", help="Path to Markdown prompt document")
    parser.add_argument(
        "--mode",
        choices=("auto", "cinema", "apparel"),
        default="auto",
        help="Validation mode (default: auto-detect from headings)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat WARN findings as non-zero exit failures as well",
    )
    args = parser.parse_args()

    doc_path = Path(args.file).resolve()
    if not doc_path.is_file():
        print(f"[ERROR] File not found: {doc_path}", file=sys.stderr)
        sys.exit(2)

    raw_text = doc_path.read_text(encoding="utf-8-sig")
    mode = detect_document_mode(raw_text) if args.mode == "auto" else args.mode
    if mode == "apparel":
        findings, stats = lint_apparel_document(doc_path)
    else:
        findings, stats = lint_document(doc_path)
    errors = [f for f in findings if f.level == "ERROR"]
    warns = [f for f in findings if f.level == "WARN"]

    print(f"=== VIDFRAME PROMPT LINT ({mode.upper()}): {doc_path.name} ===")
    print(
        f"Scanned: {stats['still_prompts']} still prompt(s) | {stats['video_prompts']} video prompt(s) | {stats['node_blocks']} node block(s)"
    )
    if not findings:
        print("Result : PASS (0 errors, 0 warnings)")
        sys.exit(0)

    for f in findings:
        print(f"[{f.level}] L{f.line} | {f.section}\n        {f.message}")

    print(f"\nSummary: {len(errors)} error(s), {len(warns)} warning(s)")
    if errors or (args.strict and warns):
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
