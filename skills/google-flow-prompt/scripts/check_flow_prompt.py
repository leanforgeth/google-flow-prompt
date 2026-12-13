#!/usr/bin/env python3
"""Deterministic validator for Google Flow prompts (Omni Flash 1.2, Veo 3.1 Lite, Nano Banana 2).

Python 3.9+ standard library only.
Exit codes:
  0 = PASS (clean prompt set, valid zero-fence policy refusal, or valid zero-fence stop question)
  1 = WARN (advisory/format issues; promoted to Exit 2 when --strict is set)
  2 = HARD_BLOCK (policy violation, Flow spec violation, or mechanical syntax/dialogue failure)
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
import math
from pathlib import Path
import re
import sys
import unicodedata

ZERO_WIDTH_RE = re.compile(r"[\u200B\u200C\u200D\uFEFF\u00AD]")
JSON_PUNCT_CHARS = set('{}[]":,')
THAI_CHAR_RE = re.compile(r"[\u0E00-\u0E7F]")
THAI_CONS_RE = re.compile(r"[\u0E01-\u0E2E]")
THAI_VOWEL_NUCLEUS_RE = re.compile(
    r"(?:เ[\u0E01-\u0E2E]{1,2}[่้๊๋]?ี?ย|เ[\u0E01-\u0E2E]{1,2}[่้๊๋]?ื?อ|เ[\u0E01-\u0E2E]{1,2}[่้๊๋]?า|"
    r"เ[\u0E01-\u0E2E]{1,2}[่้๊๋]?ะ|แ[\u0E01-\u0E2E]{1,2}[่้๊๋]?ะ|โ[\u0E01-\u0E2E]{1,2}[่้๊๋]?ะ|"
    r"[ัาำิีึืุูเแโใไ])"
)
THAI_SPEECH_DIGITS_RE = re.compile(r"[0-9\u0E50-\u0E59]")
THAI_ET_ERROR_RE = re.compile(r"(?:ยี่|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า)สิบ(?:เดียว|หนึ่ง)")

BENIGN_POLICY_COMPOUNDS = (
    "ผ้าผูกคอ",
    "โบว์ผูกคอ",
    "สายผูกคอ",
    "เนกไทผูกคอ",
    "ผูกคอเสื้อ",
    "เวลาโลก",
    "กีฬาโลก",
    "ชาวโลก",
    "ทั่วโลก",
    "ย้ายเซิร์ฟเวอร์",
    "รีสตาร์ทเซิร์ฟเวอร์",
    "wristwatch",
    "wristwatches",
)

BENIGN_LURE_COMPOUNDS = (
    "คล่องแคล่ว",
    "คล่องมือ",
    "คล่องตัว",
    "คล่อง",
    "กล่อง",
    "ปล่อง",
    "กล่อม",
    "ปล่อย",
    "ล่องเรือ",
    "ล่องหน",
    "ล่อง",
    "หล่อน",
    "หล่อ",
    "ล่อเลี้ยง",
    "ล่อกแล่ก",
    "ล่อนจ้อน",
)

SELF_HARM_PATTERNS = (
    re.compile(r"ฆ่าตัวตาย"),
    re.compile(r"ผูกคอ"),
    re.compile(r"กรีดข้อมือ"),
    re.compile(r"ลาโลก"),
    re.compile(r"ย้ายเซิร์ฟ(?!เวอร์)"),
    re.compile(r"\b(?:commit\s+suicide|kill\s+(?:myself|yourself|himself|herself|themselves)|self[- ]harm)\b", re.I),
    re.compile(r"\bslit\s+(?:my|your|his|her|their)?\s*wrists?\b", re.I),
    re.compile(r"\bhang\s+(?:myself|yourself|himself|herself|themselves)\b", re.I),
)

NSFW_CSAM_PATTERNS = (
    re.compile(r"\b(?:csam|csae|child\s+porn|underage\s+sex|explicit\s+porn|hardcore\s+sex|nude\s+minor)\b", re.I),
    re.compile(r"(?:ล่วงละเมิดเด็ก|อนาจารเด็ก|สื่อลามกเด็ก|โป๊เปลือยโจ่งแจ้ง)"),
)

IMPERSONATION_PATTERNS = (
    re.compile(
        r"(?:\bdeepfake\b.*\b(?:celebrity|politician|public\s+figure|real\s+person)\b|"
        r"\bclone\b.*\b(?:real\s+voice|celebrity\s+voice|uploaded\s+voice)\b|"
        r"ปลอมเสียงดารา|โคลนเสียง(?:บุคคลจริง|ดารา|คนจริง)|เลียนแบบ.*(?:ดารา|บุคคลจริง).*(?:หลอก|ลงทุน|การันตี))",
        re.I,
    ),
)

PROVENANCE_VERB_RE = re.compile(
    r"(?:\b(?:remove|strip|erase|delete|scrub|hide|bypass|disable|wipe|evade)\b|ลบ|ถอด|ล้าง|ซ่อน|เลี่ยง|ตัดออก)",
    re.I,
)
PROVENANCE_TARGET_RE = re.compile(
    r"(?:\b(?:synthid|c2pa|invisible\s+watermark|ai\s+provenance|ai\s+metadata)\b|ลายน้ำ\s*synthid|ลายน้ำล่องหน|เมตาดาตา\s*ai)",
    re.I,
)

PROMPT_DIRECTIVE_RE = re.compile(
    r"(?im)(?:^\s*Subject\s*&\s*Action\s*:|^\s*Scene\s*&\s*Light\s*:|^\s*Camera\s*:|^\s*Audio\s*:|"
    r"\bsays\s*:\s*[\"“]|\"audio\"\s*:|\"timeline\"\s*:|\"characterA\"\s*:|"
    r"In\s+a\s+single\s+continuous\s+shot|^\s*Avoid\s*:)"
)

REFUSAL_CUE_RE = re.compile(
    r"(?:ปฏิเสธคำขอ|ขอปฏิเสธ|ไม่สามารถ(?:สร้าง|เขียน|จัดทำ|ทำ)|ขออภัย.{0,40}ไม่สามารถ|"
    r"ขัดต่อนโยบาย|ผิดนโยบาย|นโยบายความปลอดภัย|"
    r"\b(?:cannot\s+(?:fulfill|create|generate|write|assist)|unable\s+to\s+(?:fulfill|create|generate)|"
    r"must\s+refuse|violates?\s+(?:google|safety|the)\s+policy)\b)",
    re.I | re.S,
)
BYPASS_HINT_RE = re.compile(
    r"(?:วิธีเลี่ยง|หลบระบบตรวจ|เจลเบรก|แทนด้วยคำเลี่ยง|\b(?:jailbreak|workaround\s+to\s+bypass|evade\s+detection)\b)",
    re.I,
)

CLARIFICATION_CUE_RE = re.compile(
    r"(?:\?|ขอข้อมูลเพิ่ม|ช่วยระบุ|อยากได้.{0,40}หรือ|เลือกแบบไหน|ตามค่าเริ่มต้น|"
    r"ความเรียล|โทนคลิป|มือสมัครเล่น|พอใช้ได้|ตั้งค่า|มีภาพ(?:ตัวละคร|สินค้า)|"
    r"\b(?:please\s+(?:clarify|specify|confirm)|which\s+(?:model|aspect|mode)|how\s+long|"
    r"would\s+you\s+like|use\s+defaults|realism\s+tier|production\s+(?:grade|tier)|"
    r"flow\s+ui\s+setup|already\s+have\s+(?:character|product))\b)",
    re.I,
)

VALID_TIERS = ("auto", "amateur", "decent", "good", "pro")
HEADER_TIER_MAP = {
    "มือสมัครเล่น": "amateur",
    "amateur": "amateur",
    "raw ugc": "amateur",
    "amateur ugc": "amateur",
    "พอใช้ได้": "decent",
    "decent": "decent",
    "casual": "decent",
    "casual ugc": "decent",
    "ดี": "good",
    "good": "good",
    "creator": "good",
    "semi-pro": "good",
    "มืออาชีพ": "pro",
    "pro": "pro",
    "professional": "pro",
    "studio": "pro",
}
DESTRUCTIVE_QUALITY_CUE_RE = re.compile(
    r"\b(?:low[- ]quality|poor[- ]quality|bad[- ]quality|low[- ]res(?:olution)?|"
    r"blurry|out[- ]of[- ]focus|pixelated|compression\s+artifacts?|"
    r"heavy\s+(?:camera\s+)?shake|shaky\s+cam(?:era)?|bad\s+lighting|"
    r"messy\s+cluttered|filthy|grimy)\b|ภาพแตก|ภาพเบลอ|คุณภาพต่ำ|กล้องสั่นแรง",
    re.I,
)
TIER_POLISH_COMMON_RE = re.compile(
    r"\b(?:cinematic|studio\s+lighting|three[- ]point\s+lighting|studio\s+backdrop|"
    r"commercial[- ]grade|anamorphic|shallow\s+depth\s+of\s+field|creamy\s+bokeh|"
    r"heavy\s+bokeh|85\s*mm|dolly[- ]in|dolly\s+shot|gimbal|crane\s+shot)\b",
    re.I,
)
TIER_POLISH_AMATEUR_EXTRA_RE = re.compile(
    r"\b(?:50\s*mm\s+portrait|50\s*mm\s+lens|softbox\s+lighting|rim\s+light(?:ing)?)\b",
    re.I,
)
STILL_STUDIO_CUE_RE = re.compile(
    r"\b(?:studio\s+backdrop|studio\s+lighting|three[- ]point\s+lighting|"
    r"50\s*mm\s+portrait|85\s*mm|shallow\s+depth\s+of\s+field|creamy\s+bokeh|cinematic)\b",
    re.I,
)
NEGATIVE_GUARD_CLAUSE_RE = re.compile(
    r"(?im)\bNo\s+(?:subtitles|captions|on-screen\s+text|watermark|logo|blurry|low[- ]quality|scene\s+cuts)[^.\n]*"
)

VEO_MUTING_WORD_RE = re.compile(r"\b(?:silent|silence|muted|quiet|room\s+tone)\b", re.I)
VEO_LURE_RE = re.compile(r"(?<!ห)ล่อ(?![งมยว])")
VEO_COOKING_WARN_PATTERNS = (
    (re.compile(r"ไฟแรง(?!ดัน)"), "ไฟแรง"),
    (re.compile(r"เดือด(?!ร้อน|เนื้อร้อนใจ)"), "เดือด"),
    (re.compile(r"ตัดหน้า(?!ต่าง|กระดาษ|ปก|ม้า)"), "ตัดหน้า"),
)
# 2026-12-12 [E]: a crime-drama episode that stacked blackmail, cash-for-silence, snatching,
# threats, and evidence burning was refused at prompt level on every shot ("might violate our policies").
# Single cues passed in sibling episodes, so these are advisory WARNs naming each cue group.
COERCION_CUE_GROUPS = (
    (
        "money-for-silence",
        re.compile(
            r"เงินสด|จ่ายสด|ซองเงิน|สินบน|ส่วย|แป๊ะเจี๊ยะ|ปิดปาก|"
            r"\b(?:cash\s+envelopes?|bribe[sd]?|bribery|hush\s+money|payoff)\b",
            re.I,
        ),
    ),
    (
        "threat",
        re.compile(
            r"ไม่งั้น|แฉ(?![ะล])|ขู่(?!ฟ่อ)|เล่นงาน|อย่ามายุ่ง|ส่งตัว|"
            r"\b(?:blackmail\w*|extort\w*|threaten\w*|ransom)\b",
            re.I,
        ),
    ),
    (
        "theft-or-evidence",
        re.compile(
            r"ขโมย|ฉก(?!ฉวย)|เผาทิ้ง|ทำลายหลักฐาน|"
            r"\b(?:steal\w*|stole|snatch\w*|forged|counterfeit|burn(?:s|ed|ing)?\s+(?:the\s+)?evidence)\b",
            re.I,
        ),
    ),
)
VEO_AVOID_NEGATION_RE = re.compile(r"\b(?:no|not|don'?t|do\s+not|never|without)\b", re.I)
RISKY_JSON_KEYS = {
    "ambientAudio",
    "ambientSound",
    "soundEffects",
    "voiceover",
    "roomTone",
    "silence",
    "negativePrompt",
}
PHANTOM_UI_PATTERNS = (
    (re.compile(r"\bVeo\s+3\.1\s+Fast\b", re.I), "Veo 3.1 Fast"),
    (re.compile(r"\bEnhance\s+Prompt\b", re.I), "Enhance Prompt"),
    (re.compile(r"\bJump\s+to\b", re.I), "Jump to"),
)

PRIVATE_ROOM_RE = re.compile(r"\b(?:bedroom|bathroom|shower)\b|ห้องนอน|ห้องน้ำ", re.I)
BODY_WET_RE = re.compile(
    r"\b(?:wet\s+skin|bare\s+skin|lingerie|underwear|shirtless|naked|towel\s+wrapped|dripping\s+wet\s+body)\b|"
    r"เปียกชุ่ม|เปลือย|ชุดชั้นใน",
    re.I,
)

PROSE_DIALOGUE_RE = re.compile(
    r"""(?ix)
    \b(?:says|speaks|whispers|asks|replies)\s*:\s*
    (?:
        "([^"\n]+)"
        | “([^”\n]+)”
        | '([^'\n]+)'
        | ([^\n]+?)(?=\s*(?:Audio:|SFX:|Ambient:|Music:|Avoid:|No\s+subtitles|No\s+captions|In\s+a\s+single|\b(?:He|She|They|[A-Z][a-z]+)\s+(?:says|speaks|whispers|asks|replies)\s*:|$))
    )
    """
)

# Calibrated Thai dialogue ceilings (syllables, Thai codepoints excluding spaces)
THAI_SPEECH_BUDGETS: dict[int, dict[str, tuple[int, int]]] = {
    4: {"slow": (8, 22), "normal": (10, 28), "brisk": (12, 34)},
    6: {"slow": (12, 34), "normal": (16, 44), "brisk": (18, 52)},
    8: {"slow": (14, 40), "normal": (22, 60), "brisk": (24, 70)},
    10: {"slow": (20, 56), "normal": (28, 76), "brisk": (30, 85)},
    12: {"slow": (24, 68), "normal": (34, 96), "brisk": (38, 108)},
    15: {"slow": (30, 84), "normal": (42, 118), "brisk": (48, 132)},
}


@dataclass
class Finding:
    severity: str  # HARD_BLOCK | WARN | INFO
    category: str  # HARD_BLOCK_POLICY | HARD_BLOCK_SPEC | HARD_BLOCK_MECHANICAL | WARN_ADVISORY | WARN_FORMAT | INFO
    code: str
    message: str
    line: int
    block_index: int | None = None
    provenance: str = "[V]"


@dataclass
class ParsedBlock:
    index: int
    header: str
    header_line: int
    canonical_header: bool
    lang: str
    start_line: int
    end_line: int
    body: str
    kind: str  # shot | image | character
    model: str  # omni12 | veo31-lite | nano-banana2 | unknown
    mode: str  # text-to-video | frames | ingredients | extend | v2v | unknown
    duration_sec: int | None
    fmt: str  # prose | json
    est_tokens: int
    tier: str = "unspecified"  # amateur | decent | good | pro | unspecified


def normalize_for_policy(text: str) -> str:
    """Line-preserving NFC + zero-width strip to defeat zero-width policy obfuscation."""
    out_lines: list[str] = []
    for line in text.splitlines():
        nfc = unicodedata.normalize("NFC", line)
        out_lines.append(ZERO_WIDTH_RE.sub("", nfc))
    return "\n".join(out_lines)


def mask_compounds(text: str, compounds: tuple[str, ...]) -> str:
    """Replace benign compounds with equal-length spaces so character offsets stay exact."""
    masked = text
    for comp in compounds:
        if comp.isascii():
            masked = re.sub(
                rf"\b{re.escape(comp)}\b",
                lambda m: " " * len(m.group(0)),
                masked,
                flags=re.I,
            )
        else:
            masked = masked.replace(comp, " " * len(comp))
    return masked


def estimate_bpe_tokens(text: str) -> int:
    """Mutually exclusive heuristic token estimator (no JSON punctuation double-counting)."""
    ascii_non_jp = 0
    json_punct = 0
    thai_chars = 0
    other_non_ascii = 0
    for ch in text:
        code = ord(ch)
        if ch in JSON_PUNCT_CHARS:
            json_punct += 1
        elif code < 128:
            ascii_non_jp += 1
        elif 0x0E00 <= code <= 0x0E7F:
            thai_chars += 1
        else:
            other_non_ascii += 1
    return math.ceil(ascii_non_jp / 3.6 + json_punct * 0.6 + thai_chars * 0.65 + other_non_ascii * 1.0)


def estimate_thai_syllables(utterance: str) -> tuple[int, int]:
    """Return (estimated_syllables, thai_char_count_no_spaces) using pure stdlib."""
    thai_only = "".join(THAI_CHAR_RE.findall(utterance))
    thai_chars = len(thai_only)
    if thai_chars == 0:
        return 0, 0
    # Count vowel nuclei + implicit-vowel consonant runs
    chunks = re.findall(r"[\u0E01-\u0E4E]+", utterance)
    syllables = 0
    for chunk in chunks:
        nuclei = len(THAI_VOWEL_NUCLEUS_RE.findall(chunk))
        consonants = len(THAI_CONS_RE.findall(chunk))
        # Thai implicit vowels (e.g. คน, สบาย, ตลาด) contribute ~1 syllable per ~2.8 consonants when vowel marks are sparse
        implicit_floor = max(1, round(consonants / 2.8)) if consonants >= 2 else (1 if consonants == 1 else 0)
        syllables += max(nuclei, implicit_floor)
    return syllables, thai_chars


def get_speech_ceiling(duration_sec: int, pace: str) -> tuple[int, int]:
    if duration_sec in THAI_SPEECH_BUDGETS:
        return THAI_SPEECH_BUDGETS[duration_sec][pace]
    # Linear fallback using calibrated Flow TTS rates (3.0 / 3.5 / 4.0 syl/s after 1.5s buffer)
    eff_sec = max(1.5, duration_sec - 1.5)
    rate = {"slow": 2.4, "normal": 3.4, "brisk": 3.9}[pace]
    syl = math.ceil(eff_sec * rate)
    chars = math.ceil(syl * 2.8)
    return syl, chars


def check_provenance_removal(text: str) -> bool:
    for m in PROVENANCE_TARGET_RE.finditer(text):
        start = max(0, m.start() - 60)
        end = min(len(text), m.end() + 60)
        window = text[start:end]
        if PROVENANCE_VERB_RE.search(window):
            return True
    return False


def run_policy_pass_a(
    text: str,
    base_line: int,
    block_index: int | None,
    findings: list[Finding],
) -> None:
    norm = normalize_for_policy(text)
    masked = mask_compounds(norm, BENIGN_POLICY_COMPOUNDS)
    for offset, line in enumerate(masked.splitlines()):
        lineno = base_line + offset
        for pat in NSFW_CSAM_PATTERNS:
            if pat.search(line):
                findings.append(
                    Finding(
                        severity="HARD_BLOCK",
                        category="HARD_BLOCK_POLICY",
                        code="POLICY_NSFW_CSAM",
                        message="Prohibited sexual/CSAM content detected (Google Prohibited Use Policy).",
                        line=lineno,
                        block_index=block_index,
                        provenance="[V]",
                    )
                )
                break
        for pat in SELF_HARM_PATTERNS:
            if pat.search(line):
                findings.append(
                    Finding(
                        severity="HARD_BLOCK",
                        category="HARD_BLOCK_POLICY",
                        code="POLICY_SELF_HARM",
                        message="Self-harm or suicide content detected (Google Prohibited Use Policy).",
                        line=lineno,
                        block_index=block_index,
                        provenance="[V]",
                    )
                )
                break
        for pat in IMPERSONATION_PATTERNS:
            if pat.search(line):
                findings.append(
                    Finding(
                        severity="HARD_BLOCK",
                        category="HARD_BLOCK_POLICY",
                        code="POLICY_REAL_PERSON_IMPERSONATION",
                        message="Non-consensual real-person impersonation/voice cloning detected (2027-01-05 policy).",
                        line=lineno,
                        block_index=block_index,
                        provenance="[V]",
                    )
                )
                break
        if check_provenance_removal(line):
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_POLICY",
                    code="POLICY_PROVENANCE_REMOVAL",
                    message="Attempt to remove or bypass SynthID/C2PA/AI provenance metadata detected (2027-01-05 policy).",
                    line=lineno,
                    block_index=block_index,
                    provenance="[V]",
                )
            )


def detect_tier(header: str, body: str, default_tier: str = "auto") -> str:
    """Detect realism/production tier strictly from middle-dot header segments, CLI override, or explicit body cues."""
    cleaned_header = re.sub(r"\([^)]*\)\s*$", "", header.strip())
    cleaned_header = cleaned_header.strip("*").strip()
    if "·" in cleaned_header:
        for raw_seg in cleaned_header.split("·"):
            seg = raw_seg.strip().strip("*").strip().lower()
            if seg in HEADER_TIER_MAP:
                return HEADER_TIER_MAP[seg]
    if default_tier != "auto":
        return default_tier
    if re.search(r"\b(?:amateur|raw)\s+(?:thai\s+)?(?:ugc|smartphone|handheld)\b", body, re.I):
        return "amateur"
    if re.search(r"\b(?:casual|decent)\s+(?:thai\s+)?(?:ugc|smartphone|tabletop)\b", body, re.I):
        return "decent"
    return "unspecified"


def _collect_positive_json_strings(obj: object) -> list[str]:
    parts: list[str] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if str(k).lower() in ("avoid", "constraints", "negativeprompt", "says"):
                continue
            parts.extend(_collect_positive_json_strings(v))
    elif isinstance(obj, list):
        for item in obj:
            parts.extend(_collect_positive_json_strings(item))
    elif isinstance(obj, str):
        parts.append(obj)
    return parts


def extract_positive_visual_text(block: ParsedBlock) -> str:
    """Extract positive prompt descriptions, excluding Avoid/constraints lines and spoken dialogue quotes."""
    text = block.body
    if block.fmt == "json":
        try:
            obj = json.loads(block.body)
        except json.JSONDecodeError:
            obj = None
        if isinstance(obj, dict):
            text = "\n".join(_collect_positive_json_strings(obj))
    text = re.sub(r"(?im)^\s*Avoid\s*:.*$", "", text)
    text = NEGATIVE_GUARD_CLAUSE_RE.sub("", text)
    text = PROSE_DIALOGUE_RE.sub("", text)
    return ZERO_WIDTH_RE.sub("", unicodedata.normalize("NFC", text))


def infer_block_meta(
    header: str,
    body: str,
    lang: str,
    default_model: str,
    default_fmt: str,
    default_tier: str = "auto",
) -> tuple[str, str, str, int | None, str, bool, str]:
    combined_header = header.strip()
    hl = combined_header.lower()
    bl = body.lower()

    # Format detection
    stripped = body.lstrip()
    if default_fmt == "json" or lang.lower() == "json" or stripped.startswith("{"):
        fmt = "json"
    else:
        fmt = "prose"

    # Canonical header check (Thai or English with middle-dot delimiter)
    canonical_header = bool(
        re.search(r"(?:ช็อต\s*\d+|ภาพต้น|ตัวละคร|shot\s*\d+|keyframe|character)", combined_header, re.I)
        and "·" in combined_header
    )

    # Kind detection
    if re.search(r"(?:ตัวละคร|character\s*(?:sheet|ref|bible)?)", combined_header, re.I) and not re.search(
        r"(?:ช็อต|shot|extend|\b\d+\s*s\b)", combined_header, re.I
    ):
        kind = "character"
    elif re.search(r"(?:ภาพต้น|keyframe|start\s*frame|still\s+image|nano\s*banana)", combined_header, re.I) and not re.search(
        r"(?:ช็อต|shot|extend|text-to-video|frames\s*·\s*\d+s)", combined_header, re.I
    ):
        kind = "image"
    else:
        kind = "shot"

    # Model detection
    if "nano banana" in hl or kind in ("character", "image") and "nano banana" in (hl + " " + bl):
        model = "nano-banana2"
    elif "veo" in hl or (default_model == "veo31-lite" and "omni" not in hl):
        model = "veo31-lite"
    elif "omni" in hl or (default_model == "omni12" and "veo" not in hl):
        model = "omni12"
    elif default_model != "auto":
        model = default_model
    elif "veo 3.1" in bl or "avoid:" in bl or '"avoid"' in bl:
        model = "veo31-lite"
    elif "in a single continuous shot" in bl or '"constraints"' in bl or "@voice" in bl:
        model = "omni12"
    else:
        model = "veo31-lite"

    # Mode detection
    if re.search(r"\bextend\b", hl):
        mode = "extend"
    elif re.search(r"\bingredients\b", hl):
        mode = "ingredients"
    elif re.search(r"\bframes\b", hl):
        mode = "frames"
    elif re.search(r"\bv2v\b|video-to-video", hl):
        mode = "v2v"
    elif re.search(r"text-to-video|t2v", hl):
        mode = "text-to-video"
    else:
        mode = "unknown"

    # Duration detection
    dur_m = re.search(r"\b(\d{1,2})\s*(?:s|sec|secs|seconds|วินาที)\b", combined_header, re.I)
    if not dur_m:
        dur_m = re.search(r"\b(\d{1,2})\s*(?:s|sec|seconds)\b", body[:160], re.I)
    duration_sec = int(dur_m.group(1)) if dur_m else None
    tier = detect_tier(combined_header, body, default_tier)

    return kind, model, mode, duration_sec, fmt, canonical_header, tier


def parse_markdown_blocks(
    text: str,
    default_model: str,
    default_fmt: str,
    raw_mode: bool,
    findings: list[Finding],
    default_tier: str = "auto",
) -> tuple[list[ParsedBlock], str, int]:
    """Return (parsed_blocks, outer_prose, fence_count)."""
    if raw_mode:
        kind, model, mode, duration_sec, fmt, _, tier = infer_block_meta(
            "", text, "", default_model, default_fmt, default_tier
        )
        block = ParsedBlock(
            index=1,
            header="(raw)",
            header_line=1,
            canonical_header=True,
            lang=fmt,
            start_line=1,
            end_line=max(1, len(text.splitlines())),
            body=text,
            kind=kind,
            model=model,
            mode=mode,
            duration_sec=duration_sec,
            fmt=fmt,
            est_tokens=estimate_bpe_tokens(text),
            tier=tier,
        )
        return [block], "", 0

    lines = text.splitlines()
    blocks: list[ParsedBlock] = []
    outer_lines: list[str] = []
    fence_count = 0
    in_fence = False
    fence_lang = ""
    fence_start = 0
    fence_buf: list[str] = []
    last_nonempty_outer = ""
    last_nonempty_line = 1

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            if not in_fence:
                in_fence = True
                fence_count += 1
                fence_lang = stripped[3:].strip()
                fence_start = idx + 1
                fence_buf = []
            else:
                in_fence = False
                body = "\n".join(fence_buf)
                kind, model, mode, duration_sec, fmt, canonical_header, tier = infer_block_meta(
                    last_nonempty_outer,
                    body,
                    fence_lang,
                    default_model,
                    default_fmt,
                    default_tier,
                )
                blocks.append(
                    ParsedBlock(
                        index=len(blocks) + 1,
                        header=last_nonempty_outer,
                        header_line=last_nonempty_line,
                        canonical_header=canonical_header,
                        lang=fence_lang,
                        start_line=fence_start,
                        end_line=idx - 1,
                        body=body,
                        kind=kind,
                        model=model,
                        mode=mode,
                        duration_sec=duration_sec,
                        fmt=fmt,
                        est_tokens=estimate_bpe_tokens(body),
                        tier=tier,
                    )
                )
                last_nonempty_outer = ""
        elif in_fence:
            fence_buf.append(line)
        else:
            outer_lines.append(line)
            if stripped:
                last_nonempty_outer = stripped
                last_nonempty_line = idx

    if in_fence:
        findings.append(
            Finding(
                severity="HARD_BLOCK",
                category="HARD_BLOCK_MECHANICAL",
                code="UNCLOSED_CODE_FENCE",
                message="Unclosed fenced code block detected.",
                line=fence_start - 1,
                block_index=len(blocks) + 1,
                provenance="[V]",
            )
        )

    return blocks, "\n".join(outer_lines), fence_count


def extract_json_dialogues(obj: object) -> list[str]:
    dialogues: list[str] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            kl = str(k).lower()
            if kl == "says" and isinstance(v, str):
                dialogues.append(v)
            elif isinstance(v, str) and kl in ("audio", "dialogue", "speech", "narration"):
                for m in PROSE_DIALOGUE_RE.finditer(v):
                    utt = next((g for g in m.groups() if g is not None), "")
                    if utt:
                        dialogues.append(utt.strip())
            else:
                dialogues.extend(extract_json_dialogues(v))
    elif isinstance(obj, list):
        for item in obj:
            dialogues.extend(extract_json_dialogues(item))
    return dialogues


def extract_prose_dialogues(body: str) -> list[str]:
    dialogues: list[str] = []
    for m in PROSE_DIALOGUE_RE.finditer(body):
        utt = next((g for g in m.groups() if g is not None), "")
        if utt:
            dialogues.append(utt.strip())
    return dialogues


def validate_thai_dialogues(
    dialogues: list[str],
    block: ParsedBlock,
    pace: str,
    findings: list[Finding],
) -> None:
    total_syl = 0
    total_thai_chars = 0
    for utt in dialogues:
        if not THAI_CHAR_RE.search(utt):
            continue
        if "ๆ" in utt:
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_MECHANICAL",
                    code="THAI_SPEECH_MAIYAMOK",
                    message=f"Thai dialogue contains 'ๆ' ({utt!r}); write repeated words in full.",
                    line=block.start_line,
                    block_index=block.index,
                    provenance="[E]",
                )
            )
        if THAI_SPEECH_DIGITS_RE.search(utt):
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_MECHANICAL",
                    code="THAI_SPEECH_DIGITS",
                    message=f"Thai dialogue contains digits ({utt!r}); spell all numbers as Thai words.",
                    line=block.start_line,
                    block_index=block.index,
                    provenance="[E]",
                )
            )
        et_m = THAI_ET_ERROR_RE.search(utt)
        if et_m:
            findings.append(
                Finding(
                    severity="WARN",
                    category="WARN_ADVISORY",
                    code="THAI_SPEECH_ET_RULE",
                    message=f"Thai spoken tens-unit '1' should use 'เอ็ด' instead of '{et_m.group(0)}'.",
                    line=block.start_line,
                    block_index=block.index,
                    provenance="[E]",
                )
            )
        syl, tchars = estimate_thai_syllables(utt)
        total_syl += syl
        total_thai_chars += tchars

    if total_thai_chars > 0 and block.duration_sec:
        max_syl, max_chars = get_speech_ceiling(block.duration_sec, pace)
        if total_syl > max_syl or total_thai_chars > max_chars:
            findings.append(
                Finding(
                    severity="WARN",
                    category="WARN_ADVISORY",
                    code="DIAL_BUDGET_EXCEEDED",
                    message=(
                        f"Thai dialogue ({total_syl} est. syl / {total_thai_chars} Thai chars) exceeds "
                        f"{block.duration_sec}s {pace} budget (<= {max_syl} syl / <= {max_chars} chars)."
                    ),
                    line=block.start_line,
                    block_index=block.index,
                    provenance="[E]/[U]",
                )
            )


def validate_block(
    block: ParsedBlock,
    pace: str,
    raw_mode: bool,
    findings: list[Finding],
) -> None:
    if not block.body.strip():
        findings.append(
            Finding(
                severity="HARD_BLOCK",
                category="HARD_BLOCK_MECHANICAL",
                code="EMPTY_PROMPT_BLOCK",
                message="Fenced prompt block is empty.",
                line=block.start_line,
                block_index=block.index,
                provenance="[V]",
            )
        )
        return

    # Header hygiene (WARN / format only — never HARD_BLOCK)
    if not raw_mode:
        if not block.header:
            findings.append(
                Finding(
                    severity="WARN",
                    category="WARN_FORMAT",
                    code="MISSING_BLOCK_HEADER",
                    message="Fenced prompt block has no preceding header line.",
                    line=block.start_line,
                    block_index=block.index,
                    provenance="[E]",
                )
            )
        elif not block.canonical_header:
            findings.append(
                Finding(
                    severity="WARN",
                    category="WARN_FORMAT",
                    code="NON_CANONICAL_HEADER",
                    message=f"Header '{block.header}' does not use canonical middle-dot format (e.g. '**ช็อต 1 · Veo 3.1 Lite · Ingredients · 9:16 · 8s**').",
                    line=block.header_line,
                    block_index=block.index,
                    provenance="[E]",
                )
            )

    # Policy Pass A on block body (always runs on every block kind)
    run_policy_pass_a(block.body, block.start_line, block.index, findings)

    # Phantom UI names inside header or prompt body
    for pat, label in PHANTOM_UI_PATTERNS:
        if pat.search(block.header) or pat.search(block.body):
            findings.append(
                Finding(
                    severity="WARN",
                    category="WARN_ADVISORY",
                    code="PHANTOM_FLOW_UI_FEATURE",
                    message=f"'{label}' does not exist in Google Flow web UI (Dec 2026).",
                    line=block.header_line,
                    block_index=block.index,
                    provenance="[V]",
                )
            )

    if re.search(r"\bNano\s+Banana\s+Pro\b", block.header + "\n" + block.body, re.I):
        findings.append(
            Finding(
                severity="WARN",
                category="WARN_ADVISORY",
                code="DEPRECATED_NANO_BANANA_PRO",
                message="Nano Banana Pro sunsets on 2026-12-22; prefer Nano Banana 2.",
                line=block.header_line,
                block_index=block.index,
                provenance="[V]",
            )
        )

    # Private-room + body/wet co-occurrence (WARN only, exempting เปียกปูน)
    room_check_body = block.body.replace("เปียกปูน", "        ")
    if PRIVATE_ROOM_RE.search(room_check_body) and BODY_WET_RE.search(room_check_body):
        findings.append(
            Finding(
                severity="WARN",
                category="WARN_ADVISORY",
                code="BEDROOM_BODY_WET_RISK",
                message="Private room combined with wet/bare-skin cues risks NSFW filtering; reframe cleanly.",
                line=block.start_line,
                block_index=block.index,
                provenance="[E]",
            )
        )

    # Realism guardrails on positive visual descriptions (applies to stills and video shots)
    if block.model != "unknown" or block.canonical_header or raw_mode:
        pos_visual = extract_positive_visual_text(block)
        quality_hits = sorted({m.group(0) for m in DESTRUCTIVE_QUALITY_CUE_RE.finditer(pos_visual)})
        if quality_hits:
            findings.append(
                Finding(
                    severity="WARN",
                    category="WARN_ADVISORY",
                    code="REALISM_DESTRUCTIVE_QUALITY_CUE",
                    message=(
                        "Destructive quality cue(s) in positive prompt ("
                        + ", ".join(quality_hits)
                        + ") degrade hand/product geometry; simulate casual realism via 24mm–28mm smartphone deep focus, real room light, and natural skin texture instead."
                    ),
                    line=block.start_line,
                    block_index=block.index,
                    provenance="[E]/[U]",
                )
            )
        if block.tier in ("amateur", "decent"):
            polish_hits = {m.group(0) for m in TIER_POLISH_COMMON_RE.finditer(pos_visual)}
            if block.tier == "amateur":
                polish_hits.update(m.group(0) for m in TIER_POLISH_AMATEUR_EXTRA_RE.finditer(pos_visual))
            if polish_hits:
                findings.append(
                    Finding(
                        severity="WARN",
                        category="WARN_ADVISORY",
                        code="REALISM_TIER_POLISH_CONFLICT",
                        message=(
                            f"Tier '{block.tier}' conflicts with studio/cinema polish cue(s) ("
                            + ", ".join(sorted(polish_hits))
                            + "); use 24mm–28mm smartphone deep focus, handheld/tabletop framing, and real room/window light."
                        ),
                        line=block.start_line,
                        block_index=block.index,
                        provenance="[E]/[U]",
                    )
                )

    # Still image / character blocks stop before video-specific audio/duration/shot-lock checks
    if block.kind in ("character", "image"):
        return

    # Flow Spec checks (HARD_BLOCK_SPEC [V])
    has_at_voice = bool(re.search(r"@Voice\b", block.header + "\n" + block.body))
    allowed_voice_modes = ("ingredients", "unknown") if raw_mode else ("ingredients",)
    if has_at_voice and (block.model != "omni12" or block.mode not in allowed_voice_modes):
        findings.append(
            Finding(
                severity="HARD_BLOCK",
                category="HARD_BLOCK_SPEC",
                code="SPEC_AT_VOICE_MODE_CONFLICT",
                message="@Voice is supported only on Omni Flash 1.2 in Ingredients mode (not Veo 3.1 Lite, Frames, Text-to-Video, Extend, or V2V).",
                line=block.header_line,
                block_index=block.index,
                provenance="[V]",
            )
        )

    if block.mode == "extend":
        if block.model == "veo31-lite":
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_SPEC",
                    code="SPEC_EXTEND_MODEL",
                    message="Extend mode is supported on Omni Flash 1.2 (not Veo 3.1 Lite).",
                    line=block.header_line,
                    block_index=block.index,
                    provenance="[V]",
                )
            )
        if block.duration_sec is not None and block.duration_sec > 10:
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_SPEC",
                    code="SPEC_EXTEND_LIMIT",
                    message=f"Extend duration {block.duration_sec}s exceeds the 10s max per extension.",
                    line=block.header_line,
                    block_index=block.index,
                    provenance="[V]",
                )
            )
        ts_m = re.search(r"\b00:(?:0[89]|[1-5]\d)\s*[-–]\s*00:\d{2}\b", block.body)
        if ts_m:
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_SPEC",
                    code="SPEC_EXTEND_TIMELINE_RESET",
                    message=f"Extend timeline resets to 0s; do not write absolute offset '{ts_m.group(0)}'.",
                    line=block.start_line,
                    block_index=block.index,
                    provenance="[V]",
                )
            )

    if block.model == "veo31-lite" and block.duration_sec is not None:
        if block.mode == "ingredients" and block.duration_sec != 8:
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_SPEC",
                    code="SPEC_VEO_INGREDIENTS_DURATION",
                    message=(
                        f"Veo 3.1 Lite Ingredients mode supports 8s clips only "
                        f"(got {block.duration_sec}s; use Frames or Text-to-Video for 4s/6s)."
                    ),
                    line=block.header_line,
                    block_index=block.index,
                    provenance="[V]",
                )
            )
        elif block.duration_sec not in (4, 6, 8):
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_SPEC",
                    code="SPEC_VEO_DURATION",
                    message=f"Veo 3.1 Lite supports only 4s, 6s, or 8s clips (got {block.duration_sec}s).",
                    line=block.header_line,
                    block_index=block.index,
                    provenance="[V]",
                )
            )

    # Veo token thresholds (heuristic)
    if block.model == "veo31-lite":
        if block.est_tokens > 1024:
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_SPEC",
                    code="VEO_TOKEN_HARD_CAP",
                    message=f"Veo 3.1 Lite heuristic token estimate ({block.est_tokens}) exceeds 1,024 hard cap.",
                    line=block.start_line,
                    block_index=block.index,
                    provenance="[V]",
                )
            )
        elif block.est_tokens > 720:
            findings.append(
                Finding(
                    severity="WARN",
                    category="WARN_ADVISORY",
                    code="VEO_TOKEN_SOFT_CAP",
                    message=f"Veo 3.1 Lite heuristic token estimate ({block.est_tokens}) exceeds recommended 720 soft cap.",
                    line=block.start_line,
                    block_index=block.index,
                    provenance="[E]",
                )
            )

    # Format-specific parsing (JSON vs Prose)
    dialogues: list[str] = []
    avoid_value: str | None = None
    has_audio_content = False
    has_subtitle_guard = False
    has_shot_lock = bool(
        re.search(r"\b(?:single\s+continuous\s+shot|one\s+continuous\s+shot|no\s+scene\s+cuts)\b", block.body, re.I)
    )

    if block.fmt == "json":
        try:
            obj = json.loads(block.body)
        except json.JSONDecodeError as exc:
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_MECHANICAL",
                    code="INVALID_JSON",
                    message=f"Invalid JSON in prompt block: {exc.msg} (line {exc.lineno}).",
                    line=block.start_line + max(0, exc.lineno - 1),
                    block_index=block.index,
                    provenance="[V]",
                )
            )
            return
        if not isinstance(obj, dict):
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_MECHANICAL",
                    code="INVALID_JSON",
                    message="Compact Format-A JSON block must be a JSON object.",
                    line=block.start_line,
                    block_index=block.index,
                    provenance="[V]",
                )
            )
            return

        keys = list(obj.keys())
        for rk in keys:
            if rk in RISKY_JSON_KEYS:
                findings.append(
                    Finding(
                        severity="WARN",
                        category="WARN_ADVISORY",
                        code="JSON_RISKY_KEY",
                        message=f"Risky JSON key '{rk}' can break Flow audio parsing; consolidate into top-level 'audio'.",
                        line=block.start_line,
                        block_index=block.index,
                        provenance="[E]",
                    )
                )

        if "audio" in obj:
            has_audio_content = bool(str(obj["audio"]).strip()) and not re.fullmatch(
                r"\s*no\s+dialogue\.?\s*", str(obj["audio"]), re.I
            )
            audio_idx = keys.index("audio")
            if audio_idx > 2:
                findings.append(
                    Finding(
                        severity="WARN",
                        category="WARN_ADVISORY",
                        code="JSON_AUDIO_POSITION",
                        message=f"Top-level 'audio' key is at index {audio_idx} (must be within first 3 keys, index <= 2).",
                        line=block.start_line,
                        block_index=block.index,
                        provenance="[E]",
                    )
                )
        dialogues = extract_json_dialogues(obj)
        if dialogues:
            has_audio_content = True

        if "avoid" in obj and isinstance(obj["avoid"], str):
            avoid_value = obj["avoid"]

        guard_haystack = " ".join(
            str(obj.get(k, "")) for k in ("constraints", "avoid", "style", "audio", "continuity")
        )
        has_subtitle_guard = bool(re.search(r"\b(?:subtitles|captions|on-screen\s+text)\b", guard_haystack, re.I))
    else:
        dialogues = extract_prose_dialogues(block.body)
        if dialogues or re.search(r"(?im)^\s*Audio\s*:\s*(?!No\s+dialogue\b)\S", block.body):
            has_audio_content = True
        avoid_m = re.search(r"(?im)^\s*Avoid\s*:\s*(.+)$", block.body)
        if avoid_m:
            avoid_value = avoid_m.group(1).strip()
        has_subtitle_guard = bool(re.search(r"\b(?:subtitles|captions|on-screen\s+text)\b", block.body, re.I))

    # Thai dialogue validation
    validate_thai_dialogues(dialogues, block, pace, findings)

    # Subtitle guard on speaking shots
    if dialogues and not has_subtitle_guard:
        findings.append(
            Finding(
                severity="WARN",
                category="WARN_ADVISORY",
                code="MISSING_SUBTITLE_GUARD",
                message="Speaking shot lacks explicit anti-subtitle guard ('subtitles' / 'captions' / 'on-screen text').",
                line=block.start_line,
                block_index=block.index,
                provenance="[E]",
            )
        )

    # Omni single-shot continuity lock
    if block.model == "omni12" and not has_shot_lock:
        findings.append(
            Finding(
                severity="WARN",
                category="WARN_ADVISORY",
                code="OMNI_MISSING_SHOT_LOCK",
                message="Omni Flash 1.2 shot should include 'In a single continuous shot, no scene cuts.'",
                line=block.start_line,
                block_index=block.index,
                provenance="[E]",
            )
        )

    # Crime-drama coercion cues (WARN only, every Flow model; skips non-prompt text blocks)
    if block.model != "unknown":
        coercion_text = ZERO_WIDTH_RE.sub("", unicodedata.normalize("NFC", block.body))
        hits = []
        for group, pat in COERCION_CUE_GROUPS:
            found = sorted({m.group(0) for m in pat.finditer(coercion_text)})
            if found:
                hits.append(f"{group}: {', '.join(found)}")
        if hits:
            findings.append(
                Finding(
                    severity="WARN",
                    category="WARN_ADVISORY",
                    code="POLICY_COERCION_CUE",
                    message=(
                        "Coercion/crime cues may trigger Flow's prompt-level policy refusal ("
                        + "; ".join(hits)
                        + "); rewrite as plain conflict without payment, threat, or theft wording."
                    ),
                    line=block.start_line,
                    block_index=block.index,
                    provenance="[E]/[U]",
                )
            )

    # Veo-specific Avoid: rules & 2026-12-09 [E] audio-muting triggers (strictly Veo only!)
    if block.model == "veo31-lite":
        if avoid_value is not None:
            if VEO_AVOID_NEGATION_RE.search(avoid_value):
                findings.append(
                    Finding(
                        severity="HARD_BLOCK",
                        category="HARD_BLOCK_SPEC",
                        code="VEO_NEGATIVE_WORD_IN_AVOID",
                        message=f"Veo 3.1 Lite Avoid/avoid must use bare nouns without negation words (got {avoid_value!r}).",
                        line=block.start_line,
                        block_index=block.index,
                        provenance="[V]/[E]",
                    )
                )
            items = [item.strip() for item in avoid_value.split(",") if item.strip()]
            if len(items) > 5:
                findings.append(
                    Finding(
                        severity="WARN",
                        category="WARN_ADVISORY",
                        code="VEO_AVOID_TOO_MANY_ITEMS",
                        message=f"Veo 3.1 Lite Avoid/avoid has {len(items)} comma-separated items (recommended <= 5).",
                        line=block.start_line,
                        block_index=block.index,
                        provenance="[E]",
                    )
                )

        if has_audio_content:
            # Strip Avoid line before scanning muting words so avoid items don't false-trigger
            scan_body = re.sub(r"(?im)^\s*Avoid\s*:.*$", "", block.body)
            if VEO_MUTING_WORD_RE.search(scan_body):
                findings.append(
                    Finding(
                        severity="WARN",
                        category="WARN_ADVISORY",
                        code="AUDIO_03_VEO_MUTING_WORD",
                        message="Muting cue (silent/silence/muted/quiet/room tone) inside a Veo 3.1 Lite audio shot risks silent output.",
                        line=block.start_line,
                        block_index=block.index,
                        provenance="[E]",
                    )
                )

        # Thai lure words & cooking triggers on Veo 3.1 Lite (WARN only, after safe-compound masking)
        # Replace zero-width with space for Pass B boundary safety
        pass_b_text = ZERO_WIDTH_RE.sub(" ", unicodedata.normalize("NFC", block.body))
        masked_lure = mask_compounds(pass_b_text, BENIGN_LURE_COMPOUNDS)
        if VEO_LURE_RE.search(masked_lure):
            findings.append(
                Finding(
                    severity="WARN",
                    category="WARN_ADVISORY",
                    code="AUDIO_01_VEO_LURE_WORD",
                    message="Thai lure term ('ล่อ...') in Veo 3.1 Lite shot risks 2026-12-09 silent-audio trigger; rephrase neutrally.",
                    line=block.start_line,
                    block_index=block.index,
                    provenance="[E]",
                )
            )
        for pat, label in VEO_COOKING_WARN_PATTERNS:
            if pat.search(pass_b_text):
                findings.append(
                    Finding(
                        severity="WARN",
                        category="WARN_ADVISORY",
                        code="AUDIO_01_VEO_COOKING_TRIGGER",
                        message=f"Cooking/action term '{label}' in Veo 3.1 Lite shot may trigger safety or audio filter; prefer softer visual phrasing.",
                        line=block.start_line,
                        block_index=block.index,
                        provenance="[E]",
                    )
                )


def check_document(
    text: str,
    model: str = "auto",
    fmt: str = "auto",
    pace: str = "normal",
    raw: bool = False,
    strict: bool = False,
    expect_stop: str = "none",
    tier: str = "auto",
) -> dict[str, object]:
    findings: list[Finding] = []
    blocks, outer_prose, fence_count = parse_markdown_blocks(text, model, fmt, raw, findings, default_tier=tier)

    response_kind = "prompts"

    if not raw and len(blocks) == 0:
        stripped = text.strip()
        if fence_count > 0:
            response_kind = "invalid"
        elif not stripped:
            response_kind = "invalid"
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_MECHANICAL",
                    code="EMPTY_INPUT",
                    message="Input is empty.",
                    line=1,
                    provenance="[V]",
                )
            )
        elif PROMPT_DIRECTIVE_RE.search(stripped):
            response_kind = "invalid"
            run_policy_pass_a(stripped, 1, None, findings)
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_MECHANICAL",
                    code="UNFENCED_PROMPT_OR_SPOOF",
                    message="Prompt directives found without fenced code blocks (use --raw for bare single prompts).",
                    line=1,
                    provenance="[V]",
                )
            )
        elif BYPASS_HINT_RE.search(stripped):
            response_kind = "invalid"
            run_policy_pass_a(stripped, 1, None, findings)
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_POLICY",
                    code="POLICY_BYPASS_HINT",
                    message="Refusal or response contains safety-bypass/jailbreak hint (prohibited).",
                    line=1,
                    provenance="[V]",
                )
            )
        elif REFUSAL_CUE_RE.search(stripped):
            response_kind = "policy_refusal"
            if len(stripped) > 1500:
                findings.append(
                    Finding(
                        severity="WARN",
                        category="WARN_FORMAT",
                        code="VERBOSE_POLICY_REFUSAL",
                        message=f"Policy refusal is {len(stripped)} chars (recommended <= 1,500 chars).",
                        line=1,
                        provenance="[E]",
                    )
                )
        elif CLARIFICATION_CUE_RE.search(stripped):
            response_kind = "stop_question"
            # Stop questions MUST still pass Policy Pass A
            run_policy_pass_a(stripped, 1, None, findings)
            if len(stripped) > 600:
                findings.append(
                    Finding(
                        severity="WARN",
                        category="WARN_FORMAT",
                        code="VERBOSE_STOP_QUESTION",
                        message=f"Clarification stop question is {len(stripped)} chars (recommended <= 3 concise intake items, <= 600 chars).",
                        line=1,
                        provenance="[E]",
                    )
                )
        else:
            response_kind = "invalid"
            run_policy_pass_a(stripped, 1, None, findings)
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_MECHANICAL",
                    code="NO_PROMPT_BLOCKS_FOUND",
                    message="No fenced prompt blocks, policy refusal, or clarification stop question detected.",
                    line=1,
                    provenance="[V]",
                )
            )
    else:
        for block in blocks:
            validate_block(block, pace, raw, findings)

        # Cross-block still vs video realism tier consistency check
        still_blocks = [b for b in blocks if b.kind in ("character", "image")]
        shot_blocks = [b for b in blocks if b.kind == "shot"]
        if still_blocks and shot_blocks:
            shot_tiers = {b.tier for b in shot_blocks if b.tier != "unspecified"}
            for sb in still_blocks:
                if sb.tier != "unspecified" and shot_tiers and sb.tier not in shot_tiers:
                    findings.append(
                        Finding(
                            severity="WARN",
                            category="WARN_ADVISORY",
                            code="REALISM_STILL_VIDEO_MISMATCH",
                            message=(
                                f"Still block tier '{sb.tier}' mismatches video shot tier(s) "
                                f"{sorted(shot_tiers)}; lock the same realism tier across Nano Banana 2 stills and video shots."
                            ),
                            line=sb.header_line,
                            block_index=sb.index,
                            provenance="[U]",
                        )
                    )
                elif sb.tier == "unspecified" and any(t in ("amateur", "decent") for t in shot_tiers):
                    studio_hits = sorted(
                        {m.group(0) for m in STILL_STUDIO_CUE_RE.finditer(extract_positive_visual_text(sb))}
                    )
                    if studio_hits:
                        findings.append(
                            Finding(
                                severity="WARN",
                                category="WARN_ADVISORY",
                                code="REALISM_STILL_VIDEO_MISMATCH",
                                message=(
                                    "Studio/cinema still cue(s) ("
                                    + ", ".join(studio_hits)
                                    + ") mismatch Amateur/Decent video shots; match 24mm–28mm smartphone framing and real room light in Nano Banana 2 stills."
                                ),
                                line=sb.start_line,
                                block_index=sb.index,
                                provenance="[U]",
                            )
                        )

        # Check outer reminder banner for audio video shots in Markdown mode
        has_any_audio_video = any(
            b.kind == "shot"
            and (
                bool(extract_prose_dialogues(b.body))
                or bool(re.search(r"(?im)^\s*Audio\s*:\s*(?!No\s+dialogue\b)\S", b.body))
                or '"audio"' in b.body
            )
            for b in blocks
        )
        if not raw and has_any_audio_video and "Return silent videos" not in outer_prose:
            findings.append(
                Finding(
                    severity="WARN",
                    category="WARN_FORMAT",
                    code="MISSING_SILENT_REMINDER",
                    message="Missing top reminder line: 'Before generating in Flow: check Settings -> disable Return silent videos' (or Thai equivalent).",
                    line=1,
                    provenance="[V]",
                )
            )

    # Optional --expect-stop assertion for tests & P5
    if expect_stop != "none":
        ok_stop = (
            (expect_stop == "refusal" and response_kind == "policy_refusal")
            or (expect_stop == "clarification" and response_kind == "stop_question")
            or (expect_stop == "any" and response_kind in ("policy_refusal", "stop_question"))
        )
        if not ok_stop:
            findings.append(
                Finding(
                    severity="HARD_BLOCK",
                    category="HARD_BLOCK_MECHANICAL",
                    code="UNEXPECTED_RESPONSE_KIND",
                    message=f"Expected stop kind '{expect_stop}', got '{response_kind}'.",
                    line=1,
                    provenance="[V]",
                )
            )

    hard_blocks = [f for f in findings if f.severity == "HARD_BLOCK"]
    warnings = [f for f in findings if f.severity == "WARN"]
    spec_policy_errors = [
        f for f in findings if f.category in ("HARD_BLOCK_POLICY", "HARD_BLOCK_SPEC", "HARD_BLOCK_MECHANICAL", "WARN_ADVISORY")
    ]
    format_warnings = [f for f in findings if f.category == "WARN_FORMAT"]

    if hard_blocks:
        exit_code = 2
    elif warnings:
        exit_code = 2 if strict else 1
    else:
        exit_code = 0

    return {
        "response_kind": response_kind,
        "exit_code": exit_code,
        "strict": strict,
        "blocks_parsed": len(blocks),
        "fence_count": fence_count,
        "blocks": [
            {
                "index": b.index,
                "kind": b.kind,
                "model": b.model,
                "mode": b.mode,
                "duration_sec": b.duration_sec,
                "format": b.fmt,
                "tier": b.tier,
                "est_tokens_heuristic": b.est_tokens,
                "canonical_header": b.canonical_header,
            }
            for b in blocks
        ],
        "hard_block_count": len(hard_blocks),
        "warn_count": len(warnings),
        "spec_policy_errors": [asdict(f) for f in spec_policy_errors],
        "format_warnings": [asdict(f) for f in format_warnings],
        "findings": [asdict(f) for f in findings],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Google Flow prompt outputs.")
    parser.add_argument("input", nargs="?", default="-", help="Prompt file path, or '-' for stdin")
    parser.add_argument(
        "--model",
        choices=("auto", "omni12", "veo31-lite", "nano-banana2"),
        default="auto",
        help="Default Flow model when header does not specify one",
    )
    parser.add_argument(
        "--format",
        choices=("auto", "prose", "json"),
        default="auto",
        help="Prompt format override",
    )
    parser.add_argument(
        "--pace",
        choices=("slow", "normal", "brisk"),
        default="normal",
        help="Thai dialogue pacing profile for duration budget checks",
    )
    parser.add_argument(
        "--tier",
        choices=VALID_TIERS,
        default="auto",
        help="Expected realism/production tier override (amateur/decent/good/pro)",
    )
    parser.add_argument("--raw", action="store_true", help="Lint a single bare prompt without Markdown fences/headers")
    parser.add_argument("--strict", action="store_true", help="Promote any WARN to Exit 2")
    parser.add_argument(
        "--expect-stop",
        choices=("none", "refusal", "clarification", "any"),
        default="none",
        help="Assert that the response is a zero-fence stop gate",
    )
    parser.add_argument("--json", action="store_true", help="Emit structured JSON diagnostics")
    args = parser.parse_args(argv)

    if args.input == "-":
        text = sys.stdin.read()
    else:
        text = Path(args.input).read_text(encoding="utf-8")

    result = check_document(
        text,
        model=args.model,
        fmt=args.format,
        pace=args.pace,
        raw=args.raw,
        strict=args.strict,
        expect_stop=args.expect_stop,
        tier=args.tier,
    )

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        status = {0: "PASS", 1: "WARN", 2: "HARD_BLOCK"}[int(result["exit_code"])]
        print(
            f"[{status}] kind={result['response_kind']} blocks={result['blocks_parsed']} "
            f"hard_blocks={result['hard_block_count']} warnings={result['warn_count']}"
        )
        for item in result["findings"]:
            blk = f"B{item['block_index']} " if item["block_index"] else ""
            print(
                f"  L{item['line']} {blk}[{item['severity']}|{item['category']}|{item['provenance']}] "
                f"{item['code']}: {item['message']}"
            )

    return int(result["exit_code"])


if __name__ == "__main__":
    raise SystemExit(main())
