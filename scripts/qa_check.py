#!/usr/bin/env python3
"""Objective copywriting QA checker for length fit, AI-slop buzzwords, risky claims, scannability, and hard constraints."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

HAN_RE = re.compile(r"[\u3400-\u9fff]")
WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
SENT_SPLIT_RE = re.compile(r"[.!?。！？\n]+")

PRESETS: dict[str, dict[str, int | str]] = {
    # Genre 1: Brand / Print / Outdoor Ads
    "brand_ad": {"max_chars_en": 110, "max_words_en": 20, "max_chars_zh": 35, "note": "One sharp hook + optional short subline; keep specs & disclaimers on PDP"},
    "outdoor_short": {"max_words_en": 10, "max_chars_zh": 15, "note": "Readable in ~2 seconds at passing distance"},
    # Genre 2: Social Short Posts & Feed Statics
    "meta_primary": {"max_chars_en": 125, "max_chars_zh": 60, "note": "Hook must land before the 'See more' fold"},
    # Genre 3: Long-Form Social / Editorial / Stories (no total cap; checks paragraphs, AI slop, risky claims)
    "editorial_long": {"max_para_words_en": 80, "max_para_chars_zh": 160, "note": "Check paragraph scannability, AI slop, and compliance without capping total length"},
    # Genre 4: Short Video / Spoken Scripts
    "video_hook": {"max_words_en": 15, "max_chars_zh": 25, "note": "Spoken opening within first 2-3 seconds"},
    # Genre 5: Landing Pages / PDPs / E-Commerce Listings
    "hero_headline": {"max_chars_en": 75, "max_words_en": 12, "max_chars_zh": 18, "note": "Above-the-fold clarity in a single glance"},
    "pdp_section": {"max_words_en": 95, "max_chars_zh": 150, "max_para_words_en": 55, "max_para_chars_zh": 100, "note": "Split duties with visual; avoid text wall"},
    "amazon_title": {"max_chars_en": 200, "max_chars_zh": 60, "note": "Core category + key differentiator in first 80 chars"},
    "amazon_bullet": {"max_chars_en": 500, "max_chars_zh": 140, "note": "Benefit lead + verified fact + fit limit"},
    "cta": {"max_chars_en": 30, "max_words_en": 5, "max_chars_zh": 8, "note": "Action verb + clear destination"},
    # Genre 6: 1-to-1 Business Communication & Email
    "email_subject": {"max_chars_en": 50, "max_chars_zh": 22, "max_words_en": 9, "note": "Mobile inbox preview truncates ~35-50 chars"},
    "cold_email": {"max_words_en": 125, "max_chars_zh": 200, "max_para_words_en": 45, "max_para_chars_zh": 90, "note": "Keep outreach scannable on one phone screen"},
}

AI_SLOP_EN = [
    "delve",
    "delves",
    "delving",
    "elevate",
    "elevates",
    "elevating",
    "seamlessly",
    "seamless experience",
    "seamless integration",
    "seamless workflow",
    "seamless solution",
    "seamless performance",
    "game-changer",
    "game changer",
    "revolutionize",
    "revolutionizes",
    "revolutionary",
    "cutting-edge",
    "cutting edge",
    "state-of-the-art",
    "world-class",
    "next-level",
    "unleash",
    "unleashes",
    "unlock the power",
    "tapestry",
    "robust solution",
    "look no further",
    "in today's fast-paced world",
    "in an era of",
    "redefine the way",
    "synergy",
    "holistic approach",
    "unparalleled",
    "unmatched",
]

AI_SLOP_ZH = [
    "赋能",
    "颠覆",
    "匠心",
    "极致体验",
    "重新定义",
    "一站式解决方案",
    "全方位",
    "重磅",
    "降维打击",
    "破圈",
    "引领行业",
    "痛点闭环",
    "行业标杆",
    "黑科技",
    "奢享",
    "尊享",
]

# Context-scoped high-risk / absolute compliance claims (avoid false positives on everyday words like "best", "forever", "guarantee", "第一眼", "最好先")
RISKY_CLAIMS_EN = [
    r"(?<!\w)#1\b",
    r"\bno\.?\s*1\b",
    r"\bnumber\s+one\b",
    r"\bworld['’]?s\s+best\b",
    r"\bbest[- ]in[- ]class\b",
    r"\b100%\b",
    r"\b100%\s+guaranteed\b",
    r"\bguaranteed\s+results?\b",
    r"\bmoney[- ]back\s+guarantee\b",
    r"\brisk[- ]free\b",
    r"\bcure[sd]?\b",
    r"\bclinically\s+proven\b",
    r"\bzero\s+risk\b",
    r"\bnever\s+fails?\b",
]

RISKY_CLAIMS_ZH = [
    "行业第一",
    "全网第一",
    "销量第一",
    "全国第一",
    "全球第一",
    "第一品牌",
    "全网最好",
    "行业最好",
    "全网最低",
    "唯一",
    "绝对",
    "最佳",
    "最强",
    "最安全",
    "100%",
    "百分之百",
    "保证提升",
    "稳赚",
    "根治",
    "永久有效",
    "零风险",
]

PASSIVE_EN_RE = re.compile(r"\b(?:is|are|was|were|be|been|being)\s+[a-z]+ed\b", re.IGNORECASE)
ENGINEERING_UNIT_RE = re.compile(r"^[+\-\u2212]?\d+(?:\.\d+)?\s*[A-Za-z\u00b5\u03bc\u03a9\u00b0%]{1,5}$")


def term_matches(term: str, text: str) -> bool:
    """Enforce alphanumeric/numeric boundaries for codes, numbers, and units (so '10V' never
    matches '110V' or '-10V', '15A' never matches '115A', and '20mA' never matches '20MA'),
    while keeping case-insensitive matching for plain English phrases and substring match for pure CJK."""
    t = term.strip()
    if not t:
        return False
    if re.search(r"[A-Za-z0-9]", t):
        is_eng_unit = bool(ENGINEERING_UNIT_RE.match(t))
        flags = 0 if is_eng_unit else re.IGNORECASE
        if t[0] in ("-", "\u2212"):
            core = r"[-\u2212]" + re.escape(t[1:])
            prefix = r"(?<![A-Za-z0-9.])"
        elif t[0] == "+":
            core = re.escape(t)
            prefix = r"(?<![A-Za-z0-9.])"
        else:
            core = re.escape(t)
            prefix = r"(?<![A-Za-z0-9.])" if re.match(r"[A-Za-z0-9]", t[0]) else ""
        if t[-1].isdigit():
            suffix = r"(?![A-Za-z0-9]|\.\d)"
        elif re.match(r"[A-Za-z0-9]", t[-1]):
            suffix = r"(?![A-Za-z0-9])"
        else:
            suffix = ""
        pattern = prefix + core + suffix
        for m in re.finditer(pattern, text, flags):
            start = m.start()
            if t[0].isdigit() and start > 0 and text[start - 1] in ("-", "\u2212"):
                # Reject unary negative sign (e.g. '-10V', '(-10V)', '输出-10V'), while allowing range dashes like '5-10V'
                prev2 = text[start - 2] if start >= 2 else ""
                if start == 1 or not re.match(r"[A-Za-z0-9]", prev2):
                    continue
            return True
        return False
    return t.casefold() in text.casefold()


def detect_script(text: str) -> str:
    han_count = len(HAN_RE.findall(text))
    latin_words = len(WORD_RE.findall(text))
    if han_count >= max(4, latin_words):
        return "zh"
    return "en"


def find_en_phrase(text: str, phrase: str) -> bool:
    pattern = r"(?<![A-Za-z0-9])" + re.escape(phrase) + r"(?![A-Za-z0-9])"
    return bool(re.search(pattern, text, re.IGNORECASE))


def analyze(
    text: str,
    preset: str | None = None,
    max_chars: int | None = None,
    max_words: int | None = None,
    require_terms: list[str] | None = None,
    forbid_terms: list[str] | None = None,
) -> dict:
    clean = text.strip()
    script = detect_script(clean)
    char_count = len(clean)
    cjk_count = len(HAN_RE.findall(clean))
    word_count = len(WORD_RE.findall(clean))
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", clean) if p.strip()]
    sentences = [s.strip() for s in SENT_SPLIT_RE.split(clean) if s.strip()]
    exclamations = clean.count("!") + clean.count("！")

    fails: list[dict] = []
    warnings: list[dict] = []

    # QA-2: Length / preset checks
    if preset:
        spec = PRESETS[preset]
        if script == "zh":
            limit_c = spec.get("max_chars_zh")
            if isinstance(limit_c, int) and char_count > limit_c:
                warnings.append({
                    "gate": "QA-2",
                    "issue": f"超出 {preset} 中文参考上限（{char_count} > {limit_c} 字符）",
                    "note": spec["note"],
                })
            para_limit = spec.get("max_para_chars_zh")
            if isinstance(para_limit, int):
                long_paras = [i + 1 for i, p in enumerate(paragraphs) if len(p) > para_limit]
                if long_paras:
                    warnings.append({
                        "gate": "QA-5",
                        "issue": f"第 {long_paras} 段偏长（>{para_limit} 字符），移动端扫读负担高",
                    })
        else:
            limit_c = spec.get("max_chars_en")
            limit_w = spec.get("max_words_en")
            if isinstance(limit_c, int) and char_count > limit_c:
                warnings.append({
                    "gate": "QA-2",
                    "issue": f"Exceeds {preset} char budget ({char_count} > {limit_c} chars)",
                    "note": spec["note"],
                })
            if isinstance(limit_w, int) and word_count > limit_w:
                warnings.append({
                    "gate": "QA-2",
                    "issue": f"Exceeds {preset} word budget ({word_count} > {limit_w} words)",
                    "note": spec["note"],
                })
            para_limit = spec.get("max_para_words_en")
            if isinstance(para_limit, int):
                long_paras = [i + 1 for i, p in enumerate(paragraphs) if len(WORD_RE.findall(p)) > para_limit]
                if long_paras:
                    warnings.append({
                        "gate": "QA-5",
                        "issue": f"Paragraph(s) {long_paras} exceed {para_limit} words; split for scannability",
                    })

    if max_chars is not None and char_count > max_chars:
        fails.append({"gate": "QA-2", "issue": f"超出硬性字符上限：{char_count} > {max_chars}"})
    if max_words is not None and word_count > max_words:
        fails.append({"gate": "QA-2", "issue": f"超出硬性词数上限：{word_count} > {max_words}"})

    # QA-3: Risky absolute / compliance claims
    risky_hits: list[str] = []
    for pat in RISKY_CLAIMS_EN:
        for m in re.finditer(pat, clean, re.IGNORECASE):
            risky_hits.append(m.group(0))
    for term in RISKY_CLAIMS_ZH:
        if term in clean:
            risky_hits.append(term)
    risky_hits = sorted(set(risky_hits), key=str.casefold)
    if risky_hits:
        warnings.append({
            "gate": "QA-3",
            "issue": "检测到绝对化或高风险合规用词，需确认是否有本轮已核验依据与平台合规口径",
            "matches": risky_hits,
        })

    # QA-4: AI-slop & hollow buzzwords
    slop_hits: list[str] = []
    for phrase in AI_SLOP_EN:
        if find_en_phrase(clean, phrase):
            slop_hits.append(phrase)
    for phrase in AI_SLOP_ZH:
        if phrase in clean:
            slop_hits.append(phrase)
    slop_hits = sorted(set(slop_hits), key=str.casefold)
    if slop_hits:
        warnings.append({
            "gate": "QA-4",
            "issue": "检测到高频 AI 套话或空洞形容词，建议删去或替换为具体动作、物件与真实场景",
            "matches": slop_hits,
        })

    # QA-5: Scannability & hard constraints
    if exclamations >= 3:
        warnings.append({
            "gate": "QA-5",
            "issue": f"感叹号偏多（{exclamations} 个），容易显得推销腔过重",
        })

    if script == "en" and sentences:
        avg_words = round(word_count / len(sentences), 1)
        if avg_words > 24 and word_count >= 40:
            warnings.append({
                "gate": "QA-5",
                "issue": f"Average English sentence length is high ({avg_words} words/sentence); consider splitting long sentences",
            })
        passives = PASSIVE_EN_RE.findall(clean)
        if len(passives) >= 3 and len(sentences) > 0 and (len(passives) / len(sentences)) >= 0.4:
            warnings.append({
                "gate": "QA-5",
                "issue": "High passive-voice ratio; prefer active verbs showing what the reader or product does",
                "matches": passives[:6],
            })
    else:
        avg_words = round(char_count / len(sentences), 1) if sentences else 0.0
        if avg_words > 45 and char_count >= 90:
            warnings.append({
                "gate": "QA-5",
                "issue": f"中文平均句长偏长（{avg_words} 字/句），建议拆短提升扫读节奏",
            })

    if not preset:
        for idx, p in enumerate(paragraphs, 1):
            if (script == "zh" and len(p) > 150) or (script == "en" and len(WORD_RE.findall(p)) > 70):
                warnings.append({
                    "gate": "QA-5",
                    "issue": f"第 {idx} 段较长（文字墙风险），建议按信息点拆段或改用列表",
                })

    for term in require_terms or []:
        if not term_matches(term, clean):
            fails.append({"gate": "QA-5", "issue": f"缺少必须保留的内容：{term}"})

    for term in forbid_terms or []:
        if term_matches(term, clean):
            fails.append({"gate": "QA-5", "issue": f"命中禁止项：{term}"})

    status = "FAIL" if fails else ("WARN" if warnings else "PASS")
    verdict_map = {
        "PASS": "格式与词表检查通过；事实、参数与交期承诺尚未核验",
        "WARN": "格式或词表存在提示；事实、参数与交期承诺尚未核验",
        "FAIL": "格式或硬约束未通过；同时须人工核验事实与交期承诺",
    }
    return {
        "status": status,
        "verdict": verdict_map[status],
        "check_scope": "format_and_lexicon_only",
        "fact_claims_verified": False,
        "detected_script": script,
        "preset": preset,
        "metrics": {
            "chars": char_count,
            "cjk_chars": cjk_count,
            "en_words": word_count,
            "paragraphs": len(paragraphs),
            "sentences": len(sentences),
            "exclamations": exclamations,
        },
        "fails": fails,
        "warnings": warnings,
        "manual_reminder": "QA-1 须人工复核：确认文中参数、认证、证言、价格和交期均有本轮出处；凡涉标配/选配、兼容与交期，追问“如果买家只看这一句，他会以为自己拿到什么、什么时候拿到？”。",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--file", type=Path, help="待检查文案文件路径")
    src.add_argument("--text", help="直接传入待检查文案文本")
    parser.add_argument("--preset", choices=sorted(PRESETS), help="按六大体裁渠道预设检查长度与段落节奏")
    parser.add_argument("--max-chars", type=int, help="硬性最大字符数（超过判 FAIL）")
    parser.add_argument("--max-words", type=int, help="硬性最大英文词数（超过判 FAIL）")
    parser.add_argument("--require", nargs="*", default=[], help="必须包含的词或参数（缺失判 FAIL）")
    parser.add_argument("--forbid", nargs="*", default=[], help="禁止出现的词（命中判 FAIL）")
    parser.add_argument("--strict", action="store_true", help="存在 FAIL 时返回退出码 1")
    args = parser.parse_args()

    text = args.file.expanduser().read_text(encoding="utf-8") if args.file else args.text
    result = analyze(
        text=text,
        preset=args.preset,
        max_chars=args.max_chars,
        max_words=args.max_words,
        require_terms=args.require,
        forbid_terms=args.forbid,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if args.strict and result["status"] == "FAIL":
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
