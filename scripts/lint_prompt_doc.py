#!/usr/bin/env python3
"""
Vidframe Prompt Document Linter (lint_prompt_doc.py)
Validates Seedance 2.5 / AI Cinema Markdown prompt documents (`--mode cinema`)
and 9:16 apparel porcelain-mannequin prompt packs (`--mode apparel`, auto-detected):
  1. Cinema mode: Markdown formatting, 9 mandatory uppercase video blocks, AUDIO tail,
     canvas duration alignment, still/cover hygiene, per-window Mandarin lip-sync timing,
     and WARN-level dialogue risk hints (cliché, promo stuffing, length tiers, density, vocal profile)
  2. Apparel mode: 9:16 aspect locks, >=4s single-I2V floor, zero BGM/audio/engine terms,
     no 38mm in video prompts, medium/close-up floor/podium/plinth/ceiling/stand/pole bans,
     heading-inherited menswear/womenswear isolation, rigidity locks, and shared video checks
"""

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

# ---------------------------------------------------------------------------
# Cinema / Cover Rules
# ---------------------------------------------------------------------------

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

CANONICAL_CINEMA_HEADERS = ("**首帧静态prompt**", "**封面静态prompt**", "**视频prompt**")
NEAR_MISS_CINEMA_HEADER_RE = re.compile(
    r"^\*\*\s*(首帧静态|封面静态|视频)\s*prompt\s*\*\*$", re.IGNORECASE
)

GENERIC_SIGNAGE_BAN_RE = re.compile(
    r"(?:CAM\s+\d+|LIVE|AXON|BREAKING|REC\b|TIMESTAMP|HUD)", re.IGNORECASE
)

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

STILL_SUMMARY_RE = re.compile(
    r"(?:镜头(?:内容)?简[述介]|画面(?:内容)?简[述介]|内容简[述介]|shot\s+summary)(?:\s|\*)*[：:](?:\s|\*)*\S+",
    re.IGNORECASE,
)

STILL_TIMELINE_LEAK_RE = re.compile(
    r"\b(?:"
    r"Shot\s+\d+\s*\(\s*\d+(?:\.\d+)?\s*[–-]\s*\d+(?:\.\d+)?s\s*\)|"
    r"\d{1,2}\.\d+\s*s\s*(?:to|[–-])\s*\d{1,2}(?:\.\d+)?\s*s|"
    r"\d{1,2}\s*s\s*(?:to|[–-])\s*\d{1,2}\.\d+\s*s|"
    r"(?:from|between)\s+\d{1,2}(?:\.\d+)?\s*s\s*(?:to|and|[–-])\s*\d{1,2}(?:\.\d+)?\s*s"
    r")\b",
    re.IGNORECASE,
)

NAMED_CAMERA_JARGON_RE = re.compile(
    r"\b(?:"
    r"MRMC\s+Bolt|Bolt\s+(?:high-?speed|robotic|arm|rig|crane)|"
    r"Technocrane|Russian\s+Arm|U-Crane|"
    r"Kendrick\s+Lamar|HUMBLE\.?|"
    r"Wes\s+Anderson|Tarantino|Spielberg|Michael\s+Bay|Wong\s+Kar-?wai|"
    r"Christopher\s+Nolan|Edgar\s+Wright|David\s+Fincher|Stanley\s+Kubrick"
    r")\b",
    re.IGNORECASE,
)

CAMERA_EXECUTABLE_CUES = (
    re.compile(
        r"\b(?:\d{1,3}mm|wide-?angle|telephoto|fisheye|macro|focal\s+length|zoom(?:s|ing)?|rack\s+focus|shallow\s+depth|deep\s+focus)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:eye-?level|low-?angle|high-?angle|overhead|top-?down|ground-?level|chest-?height|waist-?height|shoulder-?height|dutch\s+angle|pitched|angled\s+(?:up|down)|mounted\s+at|\d+\s*(?:cm|m)\s+above)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:dolly|track(?:s|ing)|orbit(?:s|ing)|whip-?pan|arc(?:s|ing)|push(?:es|ing)\s+in|pull(?:s|ing)\s+back|boom(?:s|ing)|crane(?:s|ing)|sweep(?:s|ing)|tilts?|pans?|parallax|foreground|background|horizon|pivots?|locks?\s+off|static\s+tripod|stationary)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:\d+(?:\.\d+)?s|decelerat|accelerat|snap(?:s|ping)?\s+to\s+a\s+(?:dead\s+)?stop|dead\s+stop|hold(?:s|ing)?|pause|settl(?:es|ing)|ramping|slow-?motion|constant\s+speed)\b",
        re.IGNORECASE,
    ),
)

VIDEO_BEAT_RANGE_RE = re.compile(
    r"(?<!\()\b\d{1,2}(?:\.\d+)?\s*s?\s*(?:to|[–-])\s*\d{1,2}(?:\.\d+)?\s*s\b(?!\):)",
    re.IGNORECASE,
)

# Keep the historical style heuristics available to legacy callers.
# Current profiles check the actual speaking window instead of targeting a sentence length.
LEGACY_DIALOGUE_STYLE = frozenset({
    "DIALOGUE_AI_CLICHE", "DIALOGUE_LONG_UTTERANCE", "DIALOGUE_DENSITY_HIGH",
})

DIALOGUE_CLICHE_PATTERNS = [
    (r"不是[^，。！？\n]{1,12}[，,]?\s*而是", "symmetrical rhetoric (不是……而是)"),
    (r"你以为[^，。！？\n]{1,14}[？?，,]?\s*(?:其实|错)", "ad-hook rhetoric (你以为……其实/错)"),
    (r"既然[^，。！？\n]{1,12}[，,]?\s*不如", "essay rhetoric (既然……不如)"),
    (r"真正的[^，。！？\n]{1,10}(?:从不|才是)", "aphorism cliché"),
    (r"这才是真正的", "aphorism cliché"),
    (
        r"游戏才刚刚开始|奉陪到底|有本事|让我看看你的|后果自负|你确定要",
        "stage-play/translationese cliché",
    ),
    (r"有意思", "potential stage-play cliché (verify context)"),
    (
        r"家人们|谁懂啊|直接拉满|性价比拉满|格局打开|狠狠拿捏|绝绝子|DNA动了|冲就完了",
        "stale livestream/internet slang",
    ),
    (r"不仅如此|无疑", "written essay connector"),
    (
        r"^(?:我认为|我觉得吧|你知道吗|听我说|老实说|说实话)[，,、\s]?",
        "filler throat-clearing opener (verify dramatic need)",
    ),
]

DIALOGUE_LITERARY_CONNECTORS_RE = re.compile(r"竟然|仿佛|简直|因此|然而|毕竟|彻底")

DIALOGUE_PRICE_RE = re.compile(
    r"(?:\d+(?:\.\d+)?\s*[元块折]|(?:[一二三四五六七八九十百千万两]+块[一二三四五六七八九]?)|(?:[一二三四五六七八九十百千万两]+[元折]))"
)
DIALOGUE_COUNT_OFFER_RE = re.compile(
    r"(?:\d+\s*[个件杯币瓶盒次万千]|(?:[一二三四五六七八九十百千万两]+[个件杯币瓶盒次]))"
)
DIALOGUE_PROMO_BOOSTER_RE = re.compile(
    r"(?:双倍|全场|限时|特价|免费|包邮|立减|抢购|优惠|划算|性价比|全部|所有|全抓空|直接拿去|只要|仅需|还怪|有本事|赶紧|快来)"
)

VOCAL_PROFILE_CUES_RE = re.compile(
    r"\b(?:"
    r"conversational|unpolished|casual|offhand|unhurried|matter-of-fact|relaxed\s+natural|"
    r"everyday\s+(?:voice|tone|speech|cadence|delivery|vocal)|"
    r"deadpan|restrained|understated|minimal\s+pitch|low-projection|throwaway|monotone|"
    r"flat\s+(?:restrained|delivery|tone|cadence)|"
    r"flustered|breathless|unsteady|uneven\s+(?:cadence|rhythm|pacing)|audible\s+breath|"
    r"stumbling|clipped\s+rhythm|impatient|exasperated|panicked|frustrated|"
    r"field-?interview|on-duty|reporter|documentary|unscripted|candid\s+(?:street|interview|delivery)|"
    r"earnest|sincerity|comedic\s+tempo|dry\s+humor|"
    r"room\s+(?:acoustics|air|reverb)|on-location\s+acoustics|"
    r"natural\s+(?:outdoor|hallway|interior|room)\s+acoustics|"
    r"zero\s+(?:commercial-?)?announcer|zero\s+theatrical|zero\s+(?:tv-?ad|ad)\s+announcer|no\s+announcer"
    r")\b",
    re.IGNORECASE,
)

# ---------------------------------------------------------------------------
# Apparel Track Configuration (isolated at module top for P1/P2 extraction)
# ---------------------------------------------------------------------------

APPAREL_TRACK_PROFILES = {
    "womenswear": {
        "heading_tokens": re.compile(
            r"女装|女白模|womenswear|female\s+(?:display\s+)?mannequin|female\s+BJD",
            re.IGNORECASE,
        ),
    },
    "menswear": {
        "heading_tokens": re.compile(
            r"男装|男白模|menswear|male\s+(?:display\s+)?mannequin|male\s+porcelain",
            re.IGNORECASE,
        ),
        "forbidden_still_turntable": re.compile(
            r"circular[\w\s-]{0,30}turntable|travertine\s+turntable",
            re.IGNORECASE,
        ),
        "forbidden_still_identity": re.compile(
            r"dark-brown\s+almond\s+eyes|nude-beige\s+lips|female\s+BJD|chest-length\s+silky\s+dark-brown",
            re.IGNORECASE,
        ),
        "forbidden_video_turntable": re.compile(
            r"motorized[\w\s-]{0,30}turntable|turntable\s+rotat|circular[\w\s-]{0,30}turntable",
            re.IGNORECASE,
        ),
    },
}

CONTRASTIVE_TRACK_CLAUSE_RE = re.compile(
    r"(?:区别于|不同于|非|不是|切忌|禁止使用|unlike|not|rather\s+than|vs\.?)\s*"
    r"(?:男装|女装|男白模|女白模|menswear|womenswear|male\s+(?:display\s+)?mannequin|female\s+(?:display\s+)?mannequin|male\s+porcelain|female\s+BJD)",
    re.IGNORECASE,
)

APPAREL_FORBIDDEN_GLOBAL = [
    (r"\b(?:BGM|soundtrack|background music|sound effects?|ambient foley|dry natural ambient foley)\b", "BGM/audio/foley"),
    (r"\b(?:Unreal Engine|Octane Render|Raytracing|V-Ray|Cinema 4D|Blender Cycles)\b", "game-engine/3D buzzword"),
    (r"^\s*(?:GLOBAL STYLE|FIRST FRAME AND BLOCKING|OPTICS / CAMERA|AUDIO)\s*$", "9-block cinema tag"),
]

# Guard against fashion "stand collar" / "stand-up collar" while blocking retail "stand" and "pole".
APPAREL_CLOSEUP_FORBIDDEN = re.compile(
    r"\b(?:floor|podium|plinth|ceiling|metal\s+pole|display\s+stand|pedestal|bust|waist\s+cut-off|"
    r"stand(?!\s*(?:-?up)?\s*collar)|pole)\b",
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

APPAREL_CLOSEUP_HEADING_RE = re.compile(
    r"中景|近景|特写|头肩|半身|细节|领口|袖口|"
    r"\b(?:medium|close[\s-]*up|macro|portrait|head[\s-]*and[\s-]*shoulders|detail)\b",
    re.IGNORECASE,
)
APPAREL_FULLBODY_HEADING_RE = re.compile(
    r"全身|全景|定场|"
    r"\b(?:full[\s-]*body|full[\s-]*length|wide\s+shot|establishing|head-to-toe)\b",
    re.IGNORECASE,
)
APPAREL_REAR_HEADING_RE = re.compile(
    r"背面|后背|后左|后右|背影|\b(?:rear|back\s+view|behind)\b",
    re.IGNORECASE,
)
APPAREL_SHOT_CLOSEUP_RE = re.compile(
    r"\b(?:medium|close[\s-]*up|macro|portrait|head[\s-]*and[\s-]*shoulders|collarbone|"
    r"continuing\s+far\s+below|waist-up|chest-up|tightly\s+framed)\b|"
    r"中景|近景|特写|头肩",
    re.IGNORECASE,
)


@dataclass
class Finding:
    level: str  # ERROR or WARN
    rule_id: str
    line: int
    section: str
    message: str


def _configure_stdio() -> None:
    """Ensure UTF-8 stdout/stderr on Windows consoles without failing on restricted streams."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


# ---------------------------------------------------------------------------
# Mandarin Number & Syllable Estimation
# ---------------------------------------------------------------------------

_CN_DIGITS = "零一二三四五六七八九"


def _under_10000_mandarin(val: int) -> str:
    if val == 0:
        return ""
    if val < 10:
        return _CN_DIGITS[val]
    if val < 20:
        unit = _CN_DIGITS[val % 10] if val % 10 else ""
        return f"十{unit}"
    if val < 100:
        tens, unit = divmod(val, 10)
        return f"{_CN_DIGITS[tens]}十{_CN_DIGITS[unit] if unit else ''}"
    if val < 1000:
        hundreds, rem = divmod(val, 100)
        if rem == 0:
            return f"{_CN_DIGITS[hundreds]}百"
        if rem < 10:
            return f"{_CN_DIGITS[hundreds]}百零{_CN_DIGITS[rem]}"
        if rem < 20:
            unit = _CN_DIGITS[rem % 10] if rem % 10 else ""
            return f"{_CN_DIGITS[hundreds]}百一十{unit}"
        return f"{_CN_DIGITS[hundreds]}百{_under_10000_mandarin(rem)}"
    thousands, rem = divmod(val, 1000)
    if rem == 0:
        return f"{_CN_DIGITS[thousands]}千"
    if rem < 100:
        return f"{_CN_DIGITS[thousands]}千零{_under_10000_mandarin(rem)}"
    return f"{_CN_DIGITS[thousands]}千{_under_10000_mandarin(rem)}"


def int_to_mandarin_text(n: int) -> str:
    """Convert a non-negative integer (< 10^8) to natural spoken Mandarin reading."""
    if n == 0:
        return "零"
    if n < 10000:
        return _under_10000_mandarin(n)
    wan, rem = divmod(n, 10000)
    wan_text = f"{_under_10000_mandarin(wan)}万"
    if rem == 0:
        return wan_text
    if rem < 1000:
        return f"{wan_text}零{_under_10000_mandarin(rem)}"
    return f"{wan_text}{_under_10000_mandarin(rem)}"


def estimate_mandarin_syllables(text: str) -> int:
    """Estimate spoken Mandarin syllables including exact Chinese price/number readings."""
    syllables = 0

    # Decimal Chinese price like "59.9元" -> "五十九块九" (5), "19.9元" -> "十九块九" (4)
    def replace_decimal_price(m: re.Match) -> str:
        nonlocal syllables
        whole_str, frac_str = m.group(1), m.group(2).rstrip("0")
        whole_reading = int_to_mandarin_text(int(whole_str)) if len(whole_str) < 8 else whole_str
        syllables += len(whole_reading) + 1  # +1 for 块/元
        if frac_str:
            syllables += len(frac_str)
        return ""

    stripped = re.sub(r"(\d+)\.(\d+)\s*[元块]", replace_decimal_price, text)

    # Integer Chinese price like "10元" -> "十块" (2), "100元" -> "一百块" (3)
    def replace_int_price(m: re.Match) -> str:
        nonlocal syllables
        whole_str = m.group(1)
        whole_reading = int_to_mandarin_text(int(whole_str)) if len(whole_str) < 8 else whole_str
        syllables += len(whole_reading) + 1
        return ""

    stripped = re.sub(r"(\d+)\s*[元块]", replace_int_price, stripped)

    # Remaining plain decimal or integer numbers
    def replace_num(m: re.Match) -> str:
        nonlocal syllables
        raw = m.group(0)
        if "." in raw:
            whole_str, frac_str = raw.split(".", 1)
            whole_reading = int_to_mandarin_text(int(whole_str)) if len(whole_str) < 8 else whole_str
            syllables += len(whole_reading) + 1 + len(frac_str)
        else:
            syllables += len(raw) if len(raw) >= 8 else len(int_to_mandarin_text(int(raw)))
        return ""

    stripped = re.sub(r"\d+(?:\.\d+)?", replace_num, stripped)
    cjk_chars = re.findall(r"[\u4e00-\u9fff]", stripped)
    syllables += len(cjk_chars)
    return syllables


# ---------------------------------------------------------------------------
# Cinema Parsing & Per-Window Lip-Sync Extraction
# ---------------------------------------------------------------------------


def extract_spoken_chinese_quotes(block_text: str, min_cjk: int = 3) -> list[str]:
    """Extract likely spoken Chinese dialogue quotes (excluding generic HUD/camera tags)."""
    candidates = []
    patterns = [
        r'"([^"\n]{2,80})"',
        r"“([^”\n]{2,80})”",
        r"「([^」\n]{2,80})」",
    ]
    for pat in patterns:
        for m in re.finditer(pat, block_text):
            q = m.group(1).strip()
            cjk = re.findall(r"[\u4e00-\u9fff]", q)
            if len(cjk) < min_cjk:
                continue
            if GENERIC_SIGNAGE_BAN_RE.search(q):
                continue
            candidates.append(q)
    return candidates


def dedupe_quotes(quotes: list[str]) -> list[str]:
    """Drop shorter duplicate clauses already contained inside a fuller quote, preserving chronological order."""
    ordered = list(dict.fromkeys(quotes))
    kept: set[str] = set()
    for q in sorted(ordered, key=len, reverse=True):
        if not any(q in existing for existing in kept):
            kept.add(q)
    return [q for q in ordered if q in kept]


def parse_heading_canvas_seconds(heading: str) -> float | None:
    m = re.search(r"画布设\s*\*{0,2}\s*(\d+(?:\.\d+)?)\s*秒", heading)
    return float(m.group(1)) if m else None


def find_dialogue_window(text: str) -> tuple[float, float] | None:
    """Find an explicit spoken dialogue start/end timestamp inside a section or shot."""
    patterns = [
        r"EXACT\s+(\d+(?:\.\d+)?)S\s*[–-]\s*(\d+(?:\.\d+)?)S",
        r"speaking\s+window\s*\(`?(\d+(?:\.\d+)?)\s*[–-]\s*(\d+(?:\.\d+)?)s`?\)",
        r"starting\s+(?:precisely\s+)?at\s+(\d+(?:\.\d+)?)s?\s*(?:to|through|[–-])\s*(\d+(?:\.\d+)?)s?",
        r"(?:From|voice|speech|dialogue)\s+(?:from\s+|at\s+)?(\d+(?:\.\d+)?)s?\s*(?:to|through|[–-])\s*(\d+(?:\.\d+)?)s?.{0,220}?(?:delivers?|delivering|speaks?|speech|lip-sync|articulation|punchline|voice|dialogue)",
    ]
    for pat in patterns:
        m = re.search(pat, text, re.IGNORECASE | re.DOTALL)
        if m:
            st, en = float(m.group(1)), float(m.group(2))
            if en > st:
                return (st, en)
    return None


def _is_valid_chinese_quote(q: str, min_cjk: int = 2) -> bool:
    q = q.strip()
    if len(re.findall(r"[\u4e00-\u9fff]", q)) < min_cjk:
        return False
    return not GENERIC_SIGNAGE_BAN_RE.search(q)


def _extract_timed_clause_windows(section_text: str) -> list[tuple[float, float, list[str]]]:
    """
    Extract (start, end, quotes) windows from explicit quote+timestamp pairs inside a section.
    Matches quote-before-time first so list separators cannot hijack the next quote.
    """
    pairs: list[tuple[float, float, str]] = []
    consumed_spans: list[tuple[int, int]] = []

    def _overlaps(a: int, b: int) -> bool:
        return any(not (b <= cs or a >= ce) for cs, ce in consumed_spans)

    # Pass A: "Quote" (`2.00–2.75s`) or "Quote" 2.00-2.75s
    pat_a = re.compile(
        r'["“「]([^"”」\n]{2,80})["”」]\s*(?:at|from|in)?\s*\(?`?(\d+(?:\.\d+)?)\s*s?\s*(?:[–-]|to)\s*(\d+(?:\.\d+)?)\s*s?`?\)?',
        re.IGNORECASE,
    )
    for m in pat_a.finditer(section_text):
        q, st_s, en_s = m.group(1).strip(), m.group(2), m.group(3)
        st, en = float(st_s), float(en_s)
        if en > st and _is_valid_chinese_quote(q, min_cjk=2):
            pairs.append((st, en, q))
            consumed_spans.append((m.start(), m.end()))

    # Pass B: 2.00-2.75s: "Quote", 2.00-2.75s "Quote", or From 0.60s to 2.00s, Boss speaks "Quote"
    pat_b = re.compile(
        r'(?:from|at|between)?\s*\(?`?(\d+(?:\.\d+)?)\s*s?\s*(?:[–-]|to)\s*(\d+(?:\.\d+)?)\s*s?`?\)?'
        r'(?:\s*[:：]\s*|[\s,]+[^"“「\n]{0,35}?\b(?:delivers?|delivering|speaks?|speaking|says?|saying|voice|dialogue|line|VO|旁白|画外音|内心独白|off-screen)\b[^"“「\n]{0,35}?\s*|\s+)'
        r'["“「]([^"”」\n]{2,80})["”」]',
        re.IGNORECASE,
    )
    for m in pat_b.finditer(section_text):
        if _overlaps(m.start(), m.end()):
            continue
        st, en, q = float(m.group(1)), float(m.group(2)), m.group(3).strip()
        if en > st and _is_valid_chinese_quote(q, min_cjk=2):
            pairs.append((st, en, q))

    if not pairs:
        return []

    pairs.sort(key=lambda item: (item[0], item[1]))
    windows: list[tuple[float, float, list[str]]] = []
    cur_st, cur_en, cur_quotes = pairs[0][0], pairs[0][1], [pairs[0][2]]
    for st, en, q in pairs[1:]:
        if st - cur_en <= 0.35:
            cur_en = max(cur_en, en)
            cur_quotes.append(q)
        else:
            windows.append((cur_st, cur_en, dedupe_quotes(cur_quotes)))
            cur_st, cur_en, cur_quotes = st, en, [q]
    windows.append((cur_st, cur_en, dedupe_quotes(cur_quotes)))
    return windows


def _parse_shot_ranges(ffb_text: str) -> list[tuple[float, float, str]]:
    """Split FIRST FRAME AND BLOCKING into [(shot_start, shot_end, shot_text), ...]."""
    matches = list(
        re.finditer(r"Shot\s+\d+\s*\((\d+(?:\.\d+)?)\s*[–-]\s*(\d+(?:\.\d+)?)s\):", ffb_text)
    )
    shots: list[tuple[float, float, str]] = []
    for idx, m in enumerate(matches):
        end_pos = matches[idx + 1].start() if idx + 1 < len(matches) else len(ffb_text)
        shots.append((float(m.group(1)), float(m.group(2)), ffb_text[m.start() : end_pos]))
    return shots


def _resolve_shot_start(st: float, shot_ranges: list[tuple[float, float, str]]) -> float:
    for shot_st, shot_en, _ in shot_ranges:
        if (shot_st - 0.05) <= st <= (shot_en + 0.05):
            return shot_st
    return 0.0


def extract_dialogue_windows_for_video(
    sections: dict[str, str], shot_ranges: list[tuple[float, float, str]]
) -> list[tuple[float, float, list[str], float]]:
    """
    Extract speaking windows with strict mutually exclusive precedence:
      1. AUDIO section
      2. FIRST FRAME AND BLOCKING (evaluated per Shot N)
      3. LOCKS section
    Returns list of (start_sec, end_sec, deduped_quotes, enclosing_shot_start_sec).
    """
    results: list[tuple[float, float, list[str], float]] = []

    # Priority 1: AUDIO
    audio_text = sections.get("AUDIO", "")
    if audio_text:
        timed = _extract_timed_clause_windows(audio_text)
        if timed:
            for st, en, quotes in timed:
                results.append((st, en, quotes, _resolve_shot_start(st, shot_ranges)))
            return results
        quotes = dedupe_quotes(extract_spoken_chinese_quotes(audio_text))
        win = find_dialogue_window(audio_text)
        if quotes and win:
            st, en = win
            return [(st, en, quotes, _resolve_shot_start(st, shot_ranges))]

    # Priority 2: FIRST FRAME AND BLOCKING (per Shot N)
    ffb_text = sections.get("FIRST FRAME AND BLOCKING", "")
    if ffb_text:
        if shot_ranges:
            for shot_st, _shot_en, shot_body in shot_ranges:
                timed = _extract_timed_clause_windows(shot_body)
                if timed:
                    for st, en, quotes in timed:
                        results.append((st, en, quotes, shot_st))
                    continue
                quotes = dedupe_quotes(extract_spoken_chinese_quotes(shot_body))
                win = find_dialogue_window(shot_body)
                if quotes and win:
                    results.append((win[0], win[1], quotes, shot_st))
            if results:
                return results
        else:
            timed = _extract_timed_clause_windows(ffb_text)
            if timed:
                return [(st, en, quotes, 0.0) for st, en, quotes in timed]

    # Priority 3: LOCKS
    locks_text = sections.get("LOCKS", "")
    if locks_text:
        timed = _extract_timed_clause_windows(locks_text)
        if timed:
            return [(st, en, quotes, _resolve_shot_start(st, shot_ranges)) for st, en, quotes in timed]
        quotes = dedupe_quotes(extract_spoken_chinese_quotes(locks_text))
        win = find_dialogue_window(locks_text)
        if quotes and win:
            st, en = win
            return [(st, en, quotes, _resolve_shot_start(st, shot_ranges))]

    return []


# ---------------------------------------------------------------------------
# Cinema / Cover Document Linter
# ---------------------------------------------------------------------------


# Midjourney flags belong to the still, never to the downstream Seedance prompt.
MJ_FLAG = re.compile(
    r"(?<!\S)--(aspect|ar|version|v|niji|sref|sw|sv|iw|oref|ow|cref|cw|edit|"
    r"raw|stylize|s|chaos|c|weird|w|seed|profile|p|thinking|quality|q|turbo|"
    r"draft|tile|hd|sd|fast|relax|no|repeat|r|stealth|public|exp)(?=\s|$)",
    re.IGNORECASE,
)


def lint_mj_flags(
    body: str, line: int, section: str, findings: list[Finding], *,
    video: bool, apparel: bool = False,
) -> None:
    """Check explicit MJ suffixes. No inference about unseen UI selections."""
    matches = list(MJ_FLAG.finditer(body))
    if not matches:
        return
    flags = [m[1].lower() for m in matches]
    if video:
        findings.append(Finding(
            "ERROR", "MJ_VIDEO_FLAGS", line + body[:matches[0].start()].count("\n"),
            section, f"Move Midjourney flags ({matches[0][0]}) to the still prompt.",
        ))
        return

    def error(code: str, message: str) -> None:
        findings.append(Finding("ERROR", code, line, section, message))

    models = re.findall(r"(?<!\S)--(v|version|niji)\s+(\d+(?:\.\d+)?)(?=\s|$)", body, re.I)
    if len(models) > 1:
        error("MJ_MODEL_CONFLICT", "Select a single Midjourney or Niji model.")
    if any(key.lower() != "niji" and value in {"9", "9.0"} for key, value in models):
        old = set(flags) & {"quality", "q", "oref", "ow", "cref", "cw", "turbo"}
        if old:
            error("MJ_V9_LEGACY", f"V9 does not accept: {', '.join(sorted(old))}.")
    if "edit" in flags and "tile" in flags:
        error("MJ_EDIT_TILE", "Run editing and tiling separately.")

    ratios = re.findall(r"(?<!\S)--(?:ar|aspect)\s+([1-9]\d{0,8}):([1-9]\d{0,8})(?=\s|$)", body, re.I)
    targets = re.findall(r"(?<![\d:])([1-9]\d{0,8})[:：]([1-9]\d{0,8})(?![\d:])", section)
    target = ("9", "16") if apparel else (targets[0] if len(targets) == 1 else None)
    if len(ratios) != flags.count("ar") + flags.count("aspect") or len(ratios) > 1:
        error("MJ_RATIO", "Use one --ar W:H with positive integers.")
    elif ratios and target:
        w, h = ratios[0]
        if int(w) * int(target[1]) != int(h) * int(target[0]):
            error("MJ_RATIO", f"Requested {w}:{h}, expected {target[0]}:{target[1]}.")
    elif target and models and not ratios:
        findings.append(Finding(
            "WARN", "MJ_RATIO_MISSING", line, section,
            f"Specify --ar {target[0]}:{target[1]} or verify the selected UI aspect ratio.",
        ))


def lint_document(path: Path) -> tuple[list[Finding], dict]:
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    findings: list[Finding] = []
    stats = {"still_prompts": 0, "video_prompts": 0, "node_blocks": 0, "dialogue_video_prompts": 0}

    cur_h1 = "(top)"
    cur_h2 = "(top)"
    cur_h1_sec = None
    cur_h2_sec = None
    cur_section_start = 0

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
            cur_section_start = i
            i += 1
            continue

        if line.startswith("## "):
            cur_h2 = stripped
            cur_h2_sec = parse_heading_canvas_seconds(cur_h2)
            cur_section_start = i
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
                        "NODE_BLANK_LINE",
                        j + 1,
                        cur_h2,
                        "Blank line immediately after **推荐连接的节点** (spec prefers zero blank line).",
                    )
                )
            while j < n:
                s = lines[j].strip()
                if (
                    s.startswith("#")
                    or s in CANONICAL_CINEMA_HEADERS
                    or NEAR_MISS_CINEMA_HEADER_RE.match(s)
                    or s == "---"
                ):
                    break
                if "**禁连项**" in s:
                    has_ban = True
                j += 1
            if not has_ban:
                findings.append(
                    Finding(
                        "ERROR",
                        "MISSING_BAN_SLOT",
                        block_start,
                        cur_h2,
                        "Missing '- **禁连项**：' entry inside **推荐连接的节点** block.",
                    )
                )
            i = j
            continue

        # Check **首帧静态prompt**, **封面静态prompt**, **视频prompt** (and near-miss typos)
        is_exact = stripped in CANONICAL_CINEMA_HEADERS
        m_near = None if is_exact else NEAR_MISS_CINEMA_HEADER_RE.match(stripped)
        if is_exact or m_near:
            if m_near:
                kind_key = m_near.group(1)
                expected_hdr = f"**{kind_key}prompt**"
                findings.append(
                    Finding(
                        "WARN",
                        "NEAR_MISS_HEADER",
                        i + 1,
                        cur_h2,
                        f"Near-miss prompt header '{stripped}'; expected exact '{expected_hdr}'.",
                    )
                )
                is_video = kind_key == "视频"
                is_cover = kind_key == "封面静态" or bool(COVER_HEADING_RE.search(cur_h2))
                is_first_frame_still = kind_key == "首帧静态" and not is_cover
            else:
                is_video = stripped == "**视频prompt**"
                is_cover = stripped == "**封面静态prompt**" or bool(COVER_HEADING_RE.search(cur_h2))
                is_first_frame_still = stripped == "**首帧静态prompt**" and not is_cover

            header_line = i + 1
            if is_first_frame_still:
                pre_text = "\n".join(lines[cur_section_start:i])
                if not STILL_SUMMARY_RE.search(pre_text):
                    findings.append(
                        Finding(
                            "ERROR",
                            "STILL_MISSING_SUMMARY",
                            header_line,
                            cur_h2,
                            "Missing short shot description ('**镜头内容简述**：...') before '**首帧静态prompt**'.",
                        )
                    )
            j = i + 1
            if j < n and lines[j].strip() == "":
                findings.append(
                    Finding(
                        "ERROR",
                        "HEADER_BLANK_LINE",
                        j + 1,
                        cur_h2,
                        f"Blank line found immediately after {stripped}; must open ```text on the next line.",
                    )
                )
                while j < n and lines[j].strip() == "":
                    j += 1

            if j >= n or not lines[j].strip().startswith("```"):
                findings.append(
                    Finding(
                        "ERROR",
                        "MISSING_CODE_FENCE",
                        header_line,
                        cur_h2,
                        f"{stripped} is not followed by a fenced code block.",
                    )
                )
                i += 1
                continue

            if lines[j].strip() != "```text":
                findings.append(
                    Finding(
                        "WARN",
                        "NON_TEXT_FENCE",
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
                findings.append(
                    Finding(
                        "ERROR",
                        "UNCLOSED_FENCE",
                        code_start,
                        cur_h2,
                        f"Unclosed code fence after {stripped}.",
                    )
                )
                break

            body_lines = lines[code_start:k]
            body = "\n".join(body_lines)
            if not body.strip():
                findings.append(Finding("ERROR", "EMPTY_PROMPT", code_start + 1, cur_h2, "Empty prompt."))
            lint_mj_flags(body, code_start + 1, cur_h2, findings, video=is_video)

            if not is_video:
                stats["still_prompts"] += 1
                lint_still_prompt(body, code_start + 1, cur_h2, findings)
                if is_cover:
                    lint_cover_prompt(body, code_start + 1, cur_h2, findings)
            else:
                stats["video_prompts"] += 1
                expected_sec = cur_h2_sec if cur_h2_sec is not None else cur_h1_sec
                if lint_video_prompt(body, body_lines, code_start + 1, cur_h2, expected_sec, findings):
                    stats["dialogue_video_prompts"] += 1

            i = k + 1
            continue

        # Flag orphaned prompt-like code fences (ignore blockquotes and 附录 sections)
        if re.match(r"^```(?:text)?\s*$", stripped):
            in_appendix = "附录" in cur_h1 or "附录" in cur_h2
            k = i + 1
            while k < n and lines[k].strip() != "```":
                k += 1
            if k >= n:
                findings.append(
                    Finding(
                        "ERROR",
                        "UNCLOSED_FENCE",
                        i + 1,
                        cur_h2,
                        "Unclosed code fence outside recognized prompt header.",
                    )
                )
                break
            if not in_appendix:
                findings.append(
                    Finding(
                        "WARN",
                        "UNRECOGNIZED_CODE_BLOCK",
                        i + 1,
                        cur_h2,
                        "Fenced ```text block appears outside a recognized prompt header (**首帧静态prompt** / **封面静态prompt** / **视频prompt**) and was not validated as a prompt.",
                    )
                )
            i = k + 1
            continue

        i += 1

    if stats["still_prompts"] + stats["video_prompts"] == 0:
        findings.append(
            Finding(
                "ERROR",
                "EMPTY_DOC",
                1,
                "(document)",
                "No valid prompt blocks found (0 still prompts, 0 video prompts).",
            )
        )
    elif stats["video_prompts"] >= 4:
        dlg_ratio = stats["dialogue_video_prompts"] / stats["video_prompts"]
        if dlg_ratio > 0.75:
            findings.append(
                Finding(
                    "WARN",
                    "DIALOGUE_DENSITY_HIGH",
                    1,
                    "(document)",
                    f"High spoken-dialogue density: {stats['dialogue_video_prompts']}/{stats['video_prompts']} video canvases ({dlg_ratio:.0%}) contain dialogue (> 75%). Review Silence-First cuts to keep visual/foley breathing room.",
                )
            )

    return findings, stats


def lint_still_prompt(body: str, start_line: int, section: str, findings: list[Finding]) -> None:
    for pat, label in STILL_RISKY_PATTERNS:
        for m in re.finditer(pat, body, re.IGNORECASE):
            prefix = body[max(0, m.start() - 35) : m.start()]
            if NEGATION_PREFIX.search(prefix):
                continue
            ctx = body[max(0, m.start() - 50) : min(len(body), m.end() + 50)]
            if label == "distortion" and re.search(r"CRT|barrel\s+distortion", ctx, re.IGNORECASE):
                continue
            findings.append(
                Finding(
                    "WARN",
                    "STILL_RISKY_TERM",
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
                    "FISHEYE_NO_PROPORTION_GUARD",
                    start_line,
                    section,
                    "Stylized fisheye/16mm still includes human subjects without explicit natural-proportion or optical-safe-zone protection.",
                )
            )

    if not re.search(r"zero\s+(?:[\w,\s-]+)?(?:subtitles|watermarks|text)", body, re.IGNORECASE):
        findings.append(
            Finding(
                "WARN",
                "STILL_MISSING_ZERO_TEXT",
                start_line,
                section,
                "Still-frame prompt lacks explicit zero-text / zero-subtitles / zero-watermarks guardrail.",
            )
        )

    m_tl = STILL_TIMELINE_LEAK_RE.search(body)
    if m_tl:
        findings.append(
            Finding(
                "WARN",
                "STILL_TIMELINE_LEAK",
                start_line,
                section,
                f"Still-frame prompt contains video timeline progression '{m_tl.group(0)}'; first-frame stills must depict t=0.00s Initial State only.",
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
                    "COVER_SLOP_TERM",
                    start_line,
                    section,
                    f"Cover anti-slop warning ('{label}'): '...{ctx.strip()}...'",
                )
            )

    quotes = re.findall(r'"([^"\n]{2,80})"', body)
    total_quotes = list(dict.fromkeys(q.strip() for q in quotes if not q.strip().startswith("#")))
    if len(total_quotes) > 1:
        findings.append(
            Finding(
                "WARN",
                "COVER_MULTI_QUOTE",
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
                    "COVER_HEADLINE_LONG",
                    start_line,
                    section,
                    f"Cover headline too long for 160x90 px readability ('{q}'); distill to 1-4 words (<= 6 Chinese characters).",
                )
            )


def lint_dialogue_risks(
    sections: dict[str, str],
    windows: list[tuple[float, float, list[str], float]],
    start_line: int,
    section: str,
    findings: list[Finding],
) -> bool:
    """
    Emit strictly WARN-level dialogue risk reminders (never hard errors).
    Returns True if this video prompt contains spoken Chinese dialogue.
    """
    audio_text = sections.get("AUDIO", "")
    utterances: list[tuple[str, float | None, float | None, int]] = []

    if windows:
        for st, en, quotes, _shot_start in windows:
            combined = "".join(quotes)
            syl = sum(estimate_mandarin_syllables(q) for q in quotes)
            utterances.append((combined, st, en, syl))
    else:
        fallback_quotes = dedupe_quotes(extract_spoken_chinese_quotes(audio_text, min_cjk=2))
        for q in fallback_quotes:
            utterances.append((q, None, None, estimate_mandarin_syllables(q)))

    if not utterances:
        return False

    seen_cliche_keys: set[tuple[str, str]] = set()
    for utterance, st, en, syl in utterances:
        # 1. Syllable length review tiers (reference checkpoint, not a creative ban)
        time_tag = f" ({st:.2f}–{en:.2f}s)" if (st is not None and en is not None) else ""
        if syl > 25:
            findings.append(
                Finding(
                    "WARN",
                    "DIALOGUE_LONG_UTTERANCE",
                    start_line,
                    section,
                    f"Heavy length review (~{syl} Mandarin syllables > 25{time_tag}): '{utterance}' — evaluate splitting across shots, trimming redundancy, or moving factual details to VO/NLE.",
                )
            )
        elif syl > 15:
            findings.append(
                Finding(
                    "WARN",
                    "DIALOGUE_LONG_UTTERANCE",
                    start_line,
                    section,
                    f"Extended spoken window (~{syl} Mandarin syllables > 15{time_tag}): '{utterance}' — verify dramatic motivation and check if filler can be trimmed (review tier, not a hard ban).",
                )
            )

        # 2. High-risk AI cliché / rhetorical template hints
        for pat, label in DIALOGUE_CLICHE_PATTERNS:
            m = re.search(pat, utterance)
            if m:
                key = (label, utterance)
                if key not in seen_cliche_keys:
                    seen_cliche_keys.add(key)
                    findings.append(
                        Finding(
                            "WARN",
                            "DIALOGUE_AI_CLICHE",
                            start_line,
                            section,
                            f"Dialogue risk hint ({label}, matched '{m.group(0)}'): '{utterance}' — review the surrounding conversation before editing.",
                        )
                    )
        stacked_connectors = sorted(set(DIALOGUE_LITERARY_CONNECTORS_RE.findall(utterance)))
        if len(stacked_connectors) >= 2:
            key = ("stacked_literary", utterance)
            if key not in seen_cliche_keys:
                seen_cliche_keys.add(key)
                findings.append(
                    Finding(
                        "WARN",
                        "DIALOGUE_AI_CLICHE",
                        start_line,
                        section,
                        f"Dialogue risk hint (stacked written connectors: {', '.join(stacked_connectors)}): '{utterance}' — check spoken naturalness.",
                    )
                )

        # 3. Promo-flyer stuffing check
        has_price = bool(DIALOGUE_PRICE_RE.search(utterance))
        has_count = bool(DIALOGUE_COUNT_OFFER_RE.search(utterance))
        boosters = list(dict.fromkeys(DIALOGUE_PROMO_BOOSTER_RE.findall(utterance)))
        has_ad_punct = bool(re.search(r"[？?！!]", utterance))
        if (
            (has_price and has_count)
            or ((has_price or has_count) and len(boosters) >= 1 and (has_ad_punct or len(boosters) >= 2))
            or len(boosters) >= 3
        ):
            findings.append(
                Finding(
                    "WARN",
                    "DIALOGUE_PROMO_STUFFING",
                    start_line,
                    section,
                    f"Possible promo-flyer stuffing in spoken dialogue: '{utterance}' — verify whether exact price/count/promo mechanics can move to a physical prop or NLE overlay per commercial brief.",
                )
            )

    # 4. Vocal Profile / anti-announcer acoustic direction check in AUDIO
    if audio_text and not VOCAL_PROFILE_CUES_RE.search(audio_text):
        findings.append(
            Finding(
                "WARN",
                "DIALOGUE_FLAT_VOICE_SPEC",
                start_line,
                section,
                "AUDIO section includes spoken dialogue without a Vocal Profile or acoustic acting cue (e.g., everyday casual, deadpan restrained, flustered/uneven, documentary/reporter, natural room acoustics, or zero commercial-announcer cadence).",
            )
        )

    return True


def lint_video_prompt(
    body: str,
    body_lines: list[str],
    start_line: int,
    section: str,
    expected_sec: float | None,
    findings: list[Finding],
) -> bool:
    # 1. Check all 9 uppercase headers in exact order
    positions: dict[str, int] = {}
    for idx, ln in enumerate(body_lines):
        s = ln.strip()
        if s in REQUIRED_VIDEO_SECTIONS and s not in positions:
            positions[s] = idx

    missing = [sec for sec in REQUIRED_VIDEO_SECTIONS if sec not in positions]
    if missing:
        findings.append(
            Finding(
                "ERROR",
                "VIDEO_MISSING_SECTIONS",
                start_line,
                section,
                f"Video prompt missing mandatory sections: {', '.join(missing)}",
            )
        )
    ordered = [positions[sec] for sec in REQUIRED_VIDEO_SECTIONS if sec in positions]
    if ordered != sorted(ordered):
        findings.append(
            Finding(
                "ERROR",
                "VIDEO_SECTION_ORDER",
                start_line,
                section,
                "Video prompt mandatory sections are out of canonical order.",
            )
        )

    # Slice present sections cleanly by line order
    sections: dict[str, str] = {}
    ordered_present = sorted(positions.items(), key=lambda kv: kv[1])
    for idx, (sec_name, pos) in enumerate(ordered_present):
        next_pos = ordered_present[idx + 1][1] if idx + 1 < len(ordered_present) else len(body_lines)
        sections[sec_name] = "\n".join(body_lines[pos + 1 : next_pos])

    # 2. Check LOCKS bullet format
    locks_text = sections.get("LOCKS", "")
    if "LOCKS" in positions:
        if not re.search(r"^\s*-\s+[A-Z0-9.\s/&–-]+\bLOCK\b", locks_text, re.MULTILINE):
            findings.append(
                Finding(
                    "WARN",
                    "LOCKS_FORMAT",
                    start_line + positions["LOCKS"],
                    section,
                    "LOCKS section has no '- ... LOCK:' item.",
                )
            )

    # 3. Check FIRST FRAME AND BLOCKING structure & Shot end timestamp
    max_shot_end = None
    shot_ranges: list[tuple[float, float, str]] = []
    ffb_text = sections.get("FIRST FRAME AND BLOCKING", "")
    if "FIRST FRAME AND BLOCKING" in positions:
        if not re.search(r"^\s*(?:Opens identically on|Locked directly on)\b", ffb_text):
            findings.append(
                Finding(
                    "WARN",
                    "FFB_OPENING",
                    start_line + positions["FIRST FRAME AND BLOCKING"],
                    section,
                    "FIRST FRAME AND BLOCKING should open with 'Opens identically on ...' or 'Locked directly on ...'.",
                )
            )
        shot_ranges = _parse_shot_ranges(ffb_text)
        if not shot_ranges:
            findings.append(
                Finding(
                    "ERROR",
                    "FFB_MISSING_SHOT",
                    start_line + positions["FIRST FRAME AND BLOCKING"],
                    section,
                    "FIRST FRAME AND BLOCKING missing 'Shot 1 (0.0–X.Xs):' timestamp header.",
                )
            )
        else:
            max_shot_end = max(en for _, en, _ in shot_ranges)

    # 4. Check AUDIO tail
    if "AUDIO" in positions:
        audio_text = sections.get("AUDIO", "").strip()
        if not audio_text.endswith(AUDIO_TAIL):
            findings.append(
                Finding(
                    "ERROR",
                    "AUDIO_TAIL_MISMATCH",
                    start_line + positions["AUDIO"],
                    section,
                    f"AUDIO section must end verbatim with '{AUDIO_TAIL}'.",
                )
            )

    # 5. Check canvas duration consistency
    gs_sec = None
    if "GLOBAL STYLE" in positions:
        gs_text = sections.get("GLOBAL STYLE", "")
        m_gs = re.search(r"\bOne\s+(\d+(?:\.\d+)?)-second\b", gs_text, re.IGNORECASE)
        if m_gs:
            gs_sec = float(m_gs.group(1))

    if expected_sec is not None:
        if gs_sec is not None and abs(gs_sec - expected_sec) > 0.05:
            findings.append(
                Finding(
                    "ERROR",
                    "CANVAS_DURATION_MISMATCH",
                    start_line,
                    section,
                    f"Canvas duration mismatch: heading declares {expected_sec}s but GLOBAL STYLE states {gs_sec}s.",
                )
            )
        if max_shot_end is not None and abs(max_shot_end - expected_sec) > 0.05:
            findings.append(
                Finding(
                    "ERROR",
                    "CANVAS_DURATION_MISMATCH",
                    start_line,
                    section,
                    f"Canvas duration mismatch: heading declares {expected_sec}s but final Shot ends at {max_shot_end}s.",
                )
            )

    # 6. Per-window Mandarin lip-sync overload & zero-early-speech check
    windows = extract_dialogue_windows_for_video(sections, shot_ranges)
    has_silence_lock = bool(
        re.search(
            r"ZERO\s+EARLY-SPEECH|ZERO\s+voice|ZERO\s+speech|lips\s+(?:remain\s+)?(?:cleanly\s+|tightly\s+)?(?:sealed|closed)",
            body,
            re.IGNORECASE,
        )
    )
    for st, en, quotes, shot_start in windows:
        dur = en - st
        if dur <= 0:
            continue
        total_syllables = sum(estimate_mandarin_syllables(q) for q in quotes)
        rate = total_syllables / dur
        audio = sections.get("AUDIO", "")
        clauses = re.split(r"[;\n；]", audio)
        related = [c for c in clauses if any(q in c for q in quotes)]
        hidden = bool(related) and all(re.search(
            r"画外|旁白|内心|无可见嘴型|\b(?:VO|V\.O|voice[- ]?over|off[- ]?screen)\b", c, re.I
        ) for c in related)
        if expected_sec is not None and en > expected_sec + .05:
            findings.append(Finding("ERROR", "SPEECH_OUTSIDE_CANVAS", start_line, section,
                                    f"Speech ends at {en}s beyond canvas {expected_sec}s."))
        if rate > 8.0:
            rec = total_syllables / 6.8
            findings.append(
                Finding(
                    "ERROR",
                    "SPEECH_OVERLOAD" if hidden else "LIPSYNC_OVERLOAD",
                    start_line,
                    section,
                    f"Speech overload: ~{total_syllables} Mandarin syllables ({' / '.join(quotes)}) squeezed into {dur:.2f}s ({st:.2f}–{en:.2f}s, {rate:.1f} syl/s > 8.0). Expand window to >= {rec:.2f}s or verify recorded timing.",
                )
            )
        elif rate > 7.2:
            findings.append(
                Finding(
                    "WARN",
                    "SPEECH_TIGHT" if hidden else "LIPSYNC_TIGHT",
                    start_line,
                    section,
                    f"Tight Mandarin speech pace: ~{total_syllables} syllables in {dur:.2f}s ({rate:.1f} syl/s). Verify natural pacing.",
                )
            )
        if not hidden and (st - shot_start) >= 0.50 and not has_silence_lock:
            findings.append(
                Finding(
                    "WARN",
                    "LIPSYNC_MISSING_SILENCE_LOCK",
                    start_line,
                    section,
                    f"Spoken dialogue starts at {st:.2f}s (shot start {shot_start:.2f}s) without an explicit ZERO EARLY-SPEECH / sealed-lips silence lock.",
                )
            )

    # 6.5. Executable camera translation & per-shot action density checks (WARN-only)
    optics_text = sections.get("OPTICS / CAMERA", "")
    if optics_text:
        m_jargon = NAMED_CAMERA_JARGON_RE.search(optics_text)
        if m_jargon:
            cue_hits = sum(1 for rx in CAMERA_EXECUTABLE_CUES if rx.search(optics_text))
            if cue_hits < 2:
                findings.append(
                    Finding(
                        "WARN",
                        "VIDEO_UNTRANSLATED_RIG_JARGON",
                        start_line + positions["OPTICS / CAMERA"],
                        section,
                        f"OPTICS / CAMERA relies on named rig/director/MV shorthand ('{m_jargon.group(0)}') without concrete executable geometry (focal length, start position, trajectory, subject motion/parallax, or speed/settle).",
                    )
                )

    for shot_st, shot_en, shot_body in shot_ranges:
        shot_dur = shot_en - shot_st
        if shot_dur <= 0:
            continue
        # Strip the leading "Shot N (a-bs):" header before counting inner action beats.
        inner_body = re.sub(r"^Shot\s+\d+\s*\([^)]+\)\s*:", "", shot_body, count=1)
        beat_ranges = VIDEO_BEAT_RANGE_RE.findall(inner_body)
        beat_count = len(beat_ranges)
        if (shot_dur <= 4.0 and beat_count >= 5) or (beat_count >= 6 and (shot_dur / beat_count) < 0.70):
            findings.append(
                Finding(
                    "WARN",
                    "VIDEO_ACTION_OVERPACKED",
                    start_line + positions["FIRST FRAME AND BLOCKING"],
                    section,
                    f"Shot ({shot_st:g}–{shot_en:g}s, {shot_dur:.1f}s) packs {beat_count} distinct timestamped beats ({shot_dur / beat_count:.2f}s/beat); evaluate extending AI Generation Duration, splitting shots, dropping P2-P4 details, or deferring fast cuts to NLE.",
                )
            )

    # 7. WARN-level dialogue risk checks (cliché, promo stuffing, length tiers, vocal profile)
    return lint_dialogue_risks(sections, windows, start_line, section, findings)


# ---------------------------------------------------------------------------
# Document Mode Detection & Apparel Linter
# ---------------------------------------------------------------------------


def detect_document_mode(text: str) -> str:
    has_cinema_headers = bool(
        re.search(
            r"^\*\*\s*(?:首帧静态|封面静态|视频)\s*prompt\s*\*\*\s*$",
            text,
            re.MULTILINE | re.IGNORECASE,
        )
    )
    has_apparel_headers = bool(
        re.search(
            r"^#{2,4}\s+.*(?:首帧\s*0?\d+|视频节点\s*0?\d+|5\s*镜合并|(?:still|keyframe|video\s+node|i2v(?:\s+clip|\s+node)?)\s*0?\d+|5-?shot\s+merged|merged\s+seedance)",
            text,
            re.MULTILINE | re.IGNORECASE,
        )
    )
    if has_apparel_headers and not has_cinema_headers:
        return "apparel"
    return "cinema"


def _detect_track_in_heading(heading_text: str) -> str | None:
    cleaned = CONTRASTIVE_TRACK_CLAUSE_RE.sub(" ", heading_text)
    has_men = bool(APPAREL_TRACK_PROFILES["menswear"]["heading_tokens"].search(cleaned))
    has_women = bool(APPAREL_TRACK_PROFILES["womenswear"]["heading_tokens"].search(cleaned))
    if has_men and not has_women:
        return "menswear"
    if has_women and not has_men:
        return "womenswear"
    return None


def _resolve_active_track(track_stack: dict[int, str | None]) -> str:
    for lvl in (4, 3, 2, 1):
        if track_stack.get(lvl):
            return track_stack[lvl]  # type: ignore[return-value]
    return "womenswear"


def classify_apparel_framing(heading: str, body: str) -> tuple[bool, bool]:
    """Return (is_fullbody, is_rear) supporting Chinese and English titles."""
    is_rear = bool(APPAREL_REAR_HEADING_RE.search(heading))
    if APPAREL_CLOSEUP_HEADING_RE.search(heading):
        return False, is_rear
    if APPAREL_FULLBODY_HEADING_RE.search(heading):
        return True, is_rear
    if re.search(r"\b(?:full[\s-]*body|full[\s-]*length)\b", body, re.IGNORECASE) and not re.search(
        r"continuing\s+far\s+below", body, re.IGNORECASE
    ):
        return True, is_rear
    return False, is_rear


def _is_shot_segment_fullbody(seg: str) -> bool:
    if APPAREL_SHOT_CLOSEUP_RE.search(seg):
        return False
    return bool(APPAREL_FULLBODY_HEADING_RE.search(seg))


def lint_apparel_common(body: str, start_line: int, section: str, findings: list[Finding]) -> None:
    for pat, label in APPAREL_FORBIDDEN_GLOBAL:
        m = re.search(pat, body, re.IGNORECASE | re.MULTILINE)
        if m:
            findings.append(
                Finding(
                    "ERROR",
                    "APPAREL_FORBIDDEN_TOKEN",
                    start_line,
                    section,
                    f"Forbidden apparel-workflow token ({label}): '{m.group(0).strip()}'.",
                )
            )
    if "9:16" not in body:
        findings.append(
            Finding(
                "ERROR",
                "APPAREL_MISSING_9_16",
                start_line,
                section,
                "Missing explicit '9:16' aspect-ratio lock inside prompt body.",
            )
        )


def lint_apparel_video_common(
    body: str,
    line_no: int,
    section: str,
    track: str,
    findings: list[Finding],
) -> None:
    """Shared validation for both single I2V clips and 5-shot merged Seedance prompts."""
    lint_apparel_common(body, line_no, section, findings)

    if re.search(r"\b38mm\b", body, re.IGNORECASE):
        findings.append(
            Finding(
                "ERROR",
                "APPAREL_VIDEO_38MM",
                line_no,
                section,
                "Video prompt contains '38mm' (keep 38mm in full-body stills only; omit from video prompts to avoid letterbox bars/stretching).",
            )
        )

    for m_boot in APPAREL_BOOT_ORIGIN.finditer(body):
        pre = body[max(0, m_boot.start() - 35) : m_boot.start()]
        if not APPAREL_NEGATION_WINDOW.search(pre):
            findings.append(
                Finding(
                    "ERROR",
                    "APPAREL_BOOT_ORIGIN",
                    line_no,
                    section,
                    f"Camera motion starts from or dips toward footwear: '{m_boot.group(0)}'.",
                )
            )

    m_weak = APPAREL_WEAK_MOTION.search(body)
    if m_weak:
        findings.append(
            Finding(
                "WARN",
                "APPAREL_WEAK_MOTION",
                line_no,
                section,
                f"Small movement amplitude '{m_weak.group(0)}' may look nearly static in Seedance 2.5.",
            )
        )

    for m_hm in APPAREL_HUMAN_MOTION.finditer(body):
        pre = body[max(0, m_hm.start() - 75) : m_hm.start()]
        if not APPAREL_NEGATION_WINDOW.search(pre):
            findings.append(
                Finding(
                    "ERROR",
                    "APPAREL_HUMAN_MOTION",
                    line_no,
                    section,
                    f"Unguarded human motion term '{m_hm.group(0)}' violates 100% rigid mannequin lock.",
                )
            )

    if track == "menswear":
        if APPAREL_TRACK_PROFILES["menswear"]["forbidden_video_turntable"].search(body):
            findings.append(
                Finding(
                    "ERROR",
                    "APPAREL_MENSWEAR_TURNTABLE",
                    line_no,
                    section,
                    "Menswear video references turntable rotation on a static rectangular slate plinth (use camera-driven motion only).",
                )
            )


def lint_apparel_document(path: Path) -> tuple[list[Finding], dict]:
    raw = path.read_text(encoding="utf-8-sig")
    lines = raw.splitlines()
    findings: list[Finding] = []
    stats = {"still_prompts": 0, "video_prompts": 0, "node_blocks": 0, "dialogue_video_prompts": 0}

    track_stack: dict[int, str | None] = {1: None, 2: None, 3: None, 4: None}
    section_long_coat = False

    cur_heading = "(top)"
    i = 0
    n = len(lines)
    while i < n:
        stripped = lines[i].strip()
        m_hdr = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m_hdr:
            cur_lvl = len(m_hdr.group(1))
            hdr_text = m_hdr.group(2)
            cur_heading = stripped
            for deeper in range(cur_lvl + 1, 5):
                track_stack[deeper] = None
            if cur_lvl <= 2:
                section_long_coat = False
            detected_track = _detect_track_in_heading(hdr_text)
            if detected_track:
                track_stack[cur_lvl] = detected_track
            else:
                track_stack[cur_lvl] = None
            if re.search(r"below-knee|mid-calf|knee-level", hdr_text, re.IGNORECASE):
                section_long_coat = True
            i += 1
            continue

        if stripped.startswith("```"):
            code_start = i + 1
            k = code_start
            while k < n and lines[k].strip() != "```":
                k += 1
            if k >= n:
                findings.append(
                    Finding("ERROR", "UNCLOSED_FENCE", code_start, cur_heading, "Unclosed code fence.")
                )
                break
            body = "\n".join(lines[code_start:k]).strip()
            line_no = code_start + 1
            active_track = _resolve_active_track(track_stack)
            if re.search(r"below-knee|mid-calf|knee-level", body, re.IGNORECASE):
                section_long_coat = True

            is_i2v = bool(
                re.search(
                    r"视频节点\s*0?\d+|\b(?:video\s+node|i2v(?:\s+clip|\s+node)?)\s*0?\d+",
                    cur_heading,
                    re.IGNORECASE,
                )
            )
            is_merged = (not is_i2v) and bool(
                re.search(
                    r"5\s*镜合并|多镜直出|5-?shot\s+merged|merged\s+seedance|Seedance",
                    cur_heading,
                    re.IGNORECASE,
                )
            )
            is_still = (
                (not is_i2v)
                and (not is_merged)
                and bool(
                    re.search(
                        r"首帧\s*0?\d+|\b(?:still|keyframe)\s*0?\d+",
                        cur_heading,
                        re.IGNORECASE,
                    )
                )
                and not bool(re.search(r"视频节点|合并|直出", cur_heading))
            )

            if is_still or is_i2v or is_merged:
                lint_mj_flags(body, line_no, cur_heading, findings, video=not is_still, apparel=True)

            if is_still:
                stats["still_prompts"] += 1
                if re.search(r"参考[：:]", cur_heading):
                    stats["node_blocks"] += 1
                lint_apparel_common(body, line_no, cur_heading, findings)

                is_fullbody, is_rear = classify_apparel_framing(cur_heading, body)

                if not is_fullbody:
                    m_forb = APPAREL_CLOSEUP_FORBIDDEN.search(body)
                    if m_forb:
                        findings.append(
                            Finding(
                                "ERROR",
                                "APPAREL_CLOSEUP_FORBIDDEN",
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
                            "APPAREL_STILL_NEGATIVE",
                            line_no,
                            cur_heading,
                            f"Negative trigger phrasing '{m_neg.group(0)}' in still prompt; replace with positive physical description.",
                        )
                    )

                if active_track == "menswear":
                    if APPAREL_TRACK_PROFILES["menswear"]["forbidden_still_turntable"].search(body):
                        findings.append(
                            Finding(
                                "ERROR",
                                "APPAREL_MENSWEAR_TURNTABLE",
                                line_no,
                                cur_heading,
                                "Menswear track uses static rectangular slate-and-steel plinth, not a circular travertine turntable.",
                            )
                        )
                    if APPAREL_TRACK_PROFILES["menswear"]["forbidden_still_identity"].search(body):
                        findings.append(
                            Finding(
                                "ERROR",
                                "APPAREL_MENSWEAR_FEMALE_LEAK",
                                line_no,
                                cur_heading,
                                "Menswear still contains female BJD facial/hair identity terms (male mannequin is monochrome sculpted white).",
                            )
                        )

                if is_rear and is_fullbody and section_long_coat and re.search(
                    r"mini\s+skirt|pleated\s+skirt", body, re.IGNORECASE
                ):
                    findings.append(
                        Finding(
                            "WARN",
                            "APPAREL_REAR_SKIRT_LEAK",
                            line_no,
                            cur_heading,
                            "Rear full-body still of a long coat mentions a mini/pleated skirt (risks hallucinating a skirt peeking below knee hem).",
                        )
                    )

            elif is_i2v:
                stats["video_prompts"] += 1
                lint_apparel_video_common(body, line_no, cur_heading, active_track, findings)

                m_dur = re.search(r"(\d+(?:\.\d+)?)\s*(?:s\b|秒)", cur_heading, re.IGNORECASE)
                head_dur = float(m_dur.group(1)) if m_dur else None
                if head_dur is not None and head_dur < 4.0:
                    findings.append(
                        Finding(
                            "ERROR",
                            "APPAREL_I2V_TOO_SHORT",
                            line_no,
                            cur_heading,
                            f"Single I2V heading duration ({m_dur.group(1)}s) is below the mandatory 4s minimum floor.",
                        )
                    )

                body_dur_matches = re.findall(
                    r"\b(\d+(?:\.\d+)?)\s*-?\s*seconds?\b|\b(\d+(?:\.\d+)?)\s*s\s+(?:shot|clip|video)\b",
                    body,
                    re.IGNORECASE,
                )
                body_durs = [float(a or b) for a, b in body_dur_matches]
                for bd in body_durs:
                    if bd < 4.0:
                        findings.append(
                            Finding(
                                "ERROR",
                                "APPAREL_I2V_TOO_SHORT",
                                line_no,
                                cur_heading,
                                f"Single I2V body states duration {bd:g}s, below the mandatory 4s minimum floor.",
                            )
                        )
                    if head_dur is not None and abs(head_dur - bd) > 0.1:
                        findings.append(
                            Finding(
                                "ERROR",
                                "APPAREL_DURATION_CONFLICT",
                                line_no,
                                cur_heading,
                                f"Single I2V duration conflict: heading states {head_dur:g}s but body states {bd:g}s.",
                            )
                        )

                if "\n\n" in body:
                    findings.append(
                        Finding(
                            "WARN",
                            "APPAREL_I2V_MULTI_PARAGRAPH",
                            line_no,
                            cur_heading,
                            "Single I2V prompt should be one continuous action-first English paragraph.",
                        )
                    )

                is_fullbody_v, _ = classify_apparel_framing(cur_heading, body)
                if not is_fullbody_v:
                    m_forb = APPAREL_CLOSEUP_FORBIDDEN.search(body)
                    if m_forb:
                        findings.append(
                            Finding(
                                "ERROR",
                                "APPAREL_CLOSEUP_FORBIDDEN",
                                line_no,
                                cur_heading,
                                f"Medium/close-up I2V contains forbidden token '{m_forb.group(0)}'.",
                            )
                        )

            elif is_merged:
                stats["video_prompts"] += 1
                lint_apparel_video_common(body, line_no, cur_heading, active_track, findings)

                shots = re.findall(r"Shot\s+\d+\s*\((\d+(?:\.\d+)?)\s*[–-]\s*(\d+(?:\.\d+)?)s", body)
                if len(shots) != 5:
                    findings.append(
                        Finding(
                            "WARN",
                            "APPAREL_MERGED_SHOT_COUNT",
                            line_no,
                            cur_heading,
                            f"Expected 5 timestamped shots in merged Seedance prompt, found {len(shots)}.",
                        )
                    )
                if shots:
                    end_sec = max(float(en) for _, en in shots)
                    if end_sec < 13.0 or end_sec > 15.0:
                        findings.append(
                            Finding(
                                "WARN",
                                "APPAREL_MERGED_DURATION",
                                line_no,
                                cur_heading,
                                f"Merged Seedance duration ends at {end_sec}s (expected 13–15s).",
                            )
                        )

                # Per-shot medium/close-up forbidden token check inside merged 5-shot prompt
                shot_segments = re.split(r"(?=Shot\s+\d+\s*\(\d)", body)
                for seg in shot_segments:
                    if not re.match(r"^Shot\s+\d+\s*\(", seg.strip()):
                        continue
                    if not _is_shot_segment_fullbody(seg):
                        m_forb = APPAREL_CLOSEUP_FORBIDDEN.search(seg)
                        if m_forb:
                            shot_tag = seg.strip().split(":", 1)[0]
                            findings.append(
                                Finding(
                                    "ERROR",
                                    "APPAREL_CLOSEUP_FORBIDDEN",
                                    line_no,
                                    f"{cur_heading} [{shot_tag}]",
                                    f"Non-fullbody merged shot contains forbidden token '{m_forb.group(0)}'.",
                                )
                            )

            else:
                findings.append(
                    Finding(
                        "WARN",
                        "UNRECOGNIZED_CODE_BLOCK",
                        line_no,
                        cur_heading,
                        "Fenced block under apparel heading did not match still/I2V/merged prompt patterns and was skipped.",
                    )
                )

            i = k + 1
            continue

        i += 1

    if stats["still_prompts"] + stats["video_prompts"] == 0:
        findings.append(
            Finding(
                "ERROR",
                "EMPTY_DOC",
                1,
                "(document)",
                "No valid apparel prompt blocks found (0 still prompts, 0 video prompts).",
            )
        )

    return findings, stats


FORMAT_RULES = {
    "HEADER_BLANK_LINE", "NODE_BLANK_LINE", "NON_TEXT_FENCE",
    "VIDEO_SECTION_ORDER", "LOCKS_FORMAT", "NEAR_MISS_HEADER",
}
ADVISORY = {
    "MISSING_BAN_SLOT", "STILL_MISSING_SUMMARY", "STILL_MISSING_ZERO_TEXT",
    "FFB_OPENING", "FFB_MISSING_SHOT", "AUDIO_TAIL_MISMATCH", "STILL_RISKY_TERM",
}


def check_agreements(text, findings):
    """Compare explicit declarations by stable ID only, independent of order."""
    prices, approved, executed = {}, {}, {}
    for line, raw in enumerate(text.splitlines(), 1):
        price = re.fullmatch(r"(?:定稿价格|执行价格|价格)(?:\[(.+?)\])?[:：]\s*[¥￥]?(\d+(?:\.\d+)?)元?", raw.strip())
        if price:
            key, value = price.groups()
            if prices.setdefault(key, float(value)) != float(value):
                findings.append(Finding("ERROR", "PRICE_CONFLICT", line, key or "价格", raw))
        cue = re.fullmatch(r"(定稿对白|AUDIO)\[([^]]+)\]\s*([^:：]+)[:：]\s*(.+)", raw.strip())
        if cue:
            kind, key, name, words = cue.groups()
            target = approved if kind == "定稿对白" else executed
            target.setdefault(key, []).append((line, name.strip(), words.strip('“”"')))
    for key, rows in approved.items():
        _, speaker, words = rows[0]
        for line, name, actual in rows[1:] + executed.get(key, []):
            if speaker != name:
                findings.append(Finding("ERROR", "SPEAKER_CONFLICT", line, key, f"{speaker} / {name}"))
            if words != actual:
                findings.append(Finding("ERROR", "DIALOGUE_CONFLICT", line, key, f"{words} / {actual}"))
        if key not in executed:
            findings.append(Finding("WARN", "VERIFY_AUDIO", rows[0][0], key, "Check execution manually."))


def validate(path, mode):
    text = path.read_text(encoding="utf-8-sig")
    automatic = mode == "auto"
    if automatic:
        mode = detect_document_mode(text)
        if mode == "cinema" and not re.search(r"(?m)^(?:#|[*]{2}|```)", text):
            mode = "compact"
        elif mode == "cinema":
            mode = "standard"
    if mode == "apparel":
        findings, stats = lint_apparel_document(path)
    else:
        findings, stats = lint_document(path)
        if mode in ("compact", "standard", "cover", "extended") and not (
            stats["still_prompts"] or stats["video_prompts"]
        ) and not re.search(r"(?m)^[*]{2}.*prompt", text, re.I):
            findings = [f for f in findings if f.rule_id not in ("EMPTY_DOC", "UNRECOGNIZED_CODE_BLOCK")]
            body = text.strip()
            if body.startswith("```") and body.endswith("```"):
                body = "\n".join(body.splitlines()[1:-1]).strip()
            outline = automatic and mode == "standard" and body.startswith("#") and "```" not in body
            if outline or not body or text.count("```") % 2:
                findings.append(Finding("ERROR", "EMPTY_DOC", 1, mode, "Missing content or unclosed fence."))
            else:
                video = mode == "extended" or bool(set(body.splitlines()).intersection(REQUIRED_VIDEO_SECTIONS))
                stats["video_prompts" if video else "still_prompts"] = 1
                lint_mj_flags(body, 1, mode, findings, video=video)
                if mode == "cover":
                    lint_cover_prompt(body, 1, mode, findings)
                if video:
                    lint_video_prompt(body, body.splitlines(), 1, mode, parse_heading_canvas_seconds(body), findings)
        if mode in ("compact", "standard"):
            findings = [f for f in findings if f.rule_id != "VIDEO_MISSING_SECTIONS"]
        if mode not in ("legacy", "cinema"):
            findings = [f for f in findings if f.rule_id not in LEGACY_DIALOGUE_STYLE]
            for finding in findings:
                if mode in ("compact", "standard") and finding.rule_id == "AUDIO_TAIL_MISMATCH":
                    finding.level = "FORMAT"
                elif finding.rule_id in FORMAT_RULES:
                    finding.level = "FORMAT"
                elif finding.rule_id in ADVISORY:
                    finding.level = "WARN"
    check_agreements(text, findings)
    return findings, stats


def fix_spacing(text):
    """Only remove empty lines between a known prompt header and text fence."""
    lines = text.splitlines(keepends=True)
    result = []
    fenced = False
    for line in lines:
        if line.strip() == "```text" and not fenced:
            i = len(result)
            while i and not result[i-1].strip():
                i -= 1
            if i and re.fullmatch(r"[*]{2}(首帧静态|视频|封面静态)prompt[*]{2}", result[i-1].strip()):
                del result[i:]
        if line.strip().startswith("```"):
            fenced = not fenced
        result.append(line)
    return "".join(result)


def main():
    _configure_stdio()
    parser = argparse.ArgumentParser(
        description="Lint Seedance 2.5 / Vidframe Markdown prompt documents for cinema, cover, and apparel mannequin workflows."
    )
    parser.add_argument("file", help="Path to Markdown prompt document")
    parser.add_argument(
        "--mode",
        choices=("auto", "cinema", "apparel", "compact", "standard", "extended", "cover", "legacy"),
        default="auto",
        help="Validation mode (default: auto-detect from headings)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat WARN findings as non-zero exit failures as well",
    )
    parser.add_argument("--fix", metavar="NEW_FILE", help="Write spacing fixes to a new copy")
    args = parser.parse_args()

    doc_path = Path(args.file).resolve()
    if not doc_path.is_file():
        print(f"[ERROR] File not found: {doc_path}", file=sys.stderr)
        sys.exit(2)

    mode = args.mode
    if args.fix:
        original = doc_path.read_bytes().decode("utf-8")
        doc_path = Path(args.fix)
        try:
            with doc_path.open("xb") as out:
                out.write(fix_spacing(original).encode("utf-8"))
        except OSError as exc:
            parser.error(str(exc))
    findings, stats = validate(doc_path, mode)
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
        print(f"[{f.level}] [{f.rule_id}] L{f.line} | {f.section}\n        {f.message}")

    print(f"\nSummary: {len(errors)} error(s), {len(warns)} warning(s), {len(findings)-len(errors)-len(warns)} format")
    if errors or (args.strict and findings):
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
