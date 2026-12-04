#!/usr/bin/env python3
"""Search, batch-get, validate, record feedback, and atomically patch the copywriting-learning library."""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from copy import deepcopy
from datetime import date
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile
import unicodedata

GROUPS = ("sources", "methods", "cases", "feedback")
SEARCH_KINDS = ("all", "sources", "methods", "cases", "feedback", "voices")
LEARNING_ORIGINS = {"book_canon", "benchmark_study", "co_dissected_teardown", "task_feedback"}
STATUS_VALUES = {"reference", "candidate", "validated", "retired"}
EVIDENCE_STAGES = {"source_verified", "user_endorsed", "field_validated"}
EVIDENCE_TYPES = {"editorial_feedback", "delivery_check", "market_result"}
LANGUAGE_VALUES = {"en", "zh", "en_translated"}
LANG_FILTER_VALUES = {"en", "zh"}
CRAFT_SCOPES = {"universal", "en_craft", "zh_craft"}
CHANNEL_VALUES = {
    "ad",
    "ad_print",
    "ad_social",
    "b2b_collateral",
    "brand-story",
    "brand_ad",
    "brand_story",
    "customer_reply",
    "editorial_long",
    "email",
    "exhibition",
    "headline",
    "landing-page",
    "landing_page",
    "microcopy",
    "outdoor",
    "pdp",
    "video_script",
}
MAX_HISTORY_REVISIONS = 5

BASE = {"id", "version", "title"}
REQUIRED = {
    "sources": BASE | {"kind", "reading_status", "reviewed_locations", "retrieved_at"},
    "methods": BASE | {"tags", "status", "source_refs", "rule", "applies_when", "limits", "steps", "checks", "validation_refs"},
    "cases": BASE | {"tags", "status", "source_refs", "case_type", "observations", "analysis", "outcome_evidence", "transfer_limits"},
    "feedback": BASE | {"kind", "evidence_type", "source_locator", "observation", "verified", "task_id"},
}

TOKEN = re.compile(r"[a-z0-9]+(?:[:.-][a-z0-9]+)*|[\u3400-\u9fff]+")
HAN = re.compile(r"[\u3400-\u9fff]")
HAN_RUN = re.compile(r"[\u3400-\u9fff]{2,}")
SAFE_ID = re.compile(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*")

STOP_WORDS = set(
    "a an and are as at be but by can could do does for from had has have how i in is it "
    "me my of on or our should that the their them they this to us was we were what when where "
    "which who why will with would you your s t not no so too very just make makes get gets".split()
)

ZH_STOP_BIGRAMS = {
    "没有", "不是", "什么", "为什", "么在", "怎么", "怎样", "如何", "哪里", "哪些",
    "可以", "一个", "一种", "这个", "那个", "这样", "那样", "这么", "那么", "起来",
    "看起", "太多", "显得", "感觉", "非常", "有点", "应该", "需要", "如果", "就是",
    "还是", "或者", "以及", "通过", "进行", "使用", "时候", "地方", "东西", "问题",
    "意思", "因为", "所以", "但是", "不过", "而且", "并且", "虽然", "可是", "已经",
    "正在", "根本", "实际", "写得", "写的", "怎么", "太重", "没人", "人看", "很强",
}

SYNONYM_EXPANSIONS: tuple[tuple[tuple[str, ...], tuple[str, ...]], ...] = (
    # Cold email / B2B follow-up / outreach
    (
        ("开发信", "冷启动", "冷邮件", "没回复", "不回复", "催单", "跟进", "cold email", "outreach", "follow-up", "follow up", "no reply"),
        ("邮件", "采购", "买家疑问", "目录", "行动引导", "交易条件", "catalog follow-up", "buyer questions", "email", "offer", "next step"),
    ),
    # Amazon / e-commerce PDP / bullet points / product listing
    (
        ("亚马逊", "五点", "五点描述", "详情页", "商品页", "主图卖点", "amazon", "bullet", "bullets", "listing", "pdp", "dtc"),
        ("卖点", "产品事实", "利益", "参数", "规格", "安装顾虑", "单品", "选型", "feature to benefit", "specific detail", "specs", "objection"),
    ),
    # Landing page / Hero / Bounce rate / Tagline / SaaS onboarding
    (
        ("着陆页", "落地页", "跳出率", "官网", "首页", "首屏", "onboarding", "saas", "hero", "landing page", "bounce"),
        ("首屏文案", "价值口号", "tagline", "页面扫读", "客套话", "操作说明", "标题一致性", "web instructions", "above the fold", "faq"),
    ),
    # CTA / conversion / buttons / offer
    (
        ("cta", "按钮", "没人点", "转化低", "转化率", "下单", "询盘少", "click", "conversion"),
        ("交易条件", "行动引导", "保障", "试用", "风险", "异议", "offer", "guarantee", "sample", "objection", "next step"),
    ),
    # AI-sounding / generic / template / adjectives
    (
        ("ai味", "ai腔", "模板", "假大空", "套话", "像机器", "空洞", "形容词", "slop", "generic", "robotic", "cliche", "ai writing"),
        ("真实经历", "亲历细节", "具体化", "展示而非告知", "产品事实", "人工", "artificial writing", "lived experience", "showing vs telling", "specific detail"),
    ),
    # Pricing / expensive / discount / high-ticket
    (
        ("太贵", "价格贵", "溢价", "砍价", "议价", "高客单", "expensive", "pricing", "price objection", "discount"),
        ("成本", "净收益", "品质细节", "计算", "总成本", "total cost", "pricing objection", "craftsmanship", "roi", "saving"),
    ),
    # Trade show / exhibition / booth / invite
    (
        ("展会", "展位", "邀请函", "背板", "易拉宝", "线下", "booth", "exhibition", "trade show", "invitation"),
        ("户外广告", "观看距离", "品牌辨识", "目录", "跟进", "选型资料", "billboard", "outdoor", "catalog"),
    ),
    # Short video / social feed / hook
    (
        ("短视频", "抖音", "tiktok", "reels", "前3秒", "停滑", "小红书", "信息流", "社媒", "hook", "social ad"),
        ("视频", "脚本", "分镜", "开头", "阅读门槛", "感官", "标题", "video", "opening", "headline"),
    ),
    # Localization / cross-border / translationese
    (
        ("出海", "中译英", "翻译腔", "中式英语", "本地化", "跨境", "海外市场", "chinglish", "localization", "translation"),
        ("目标市场", "跨文化", "多语言", "买家语言", "本地化", "cross-border", "target market", "audience language"),
    ),
    # Customer reply / support / complaint / objection
    (
        ("客户回复", "客服", "售后", "差评", "投诉", "顾虑", "怀疑", "customer reply", "support", "complaint", "doubt"),
        ("异议", "信任", "友善", "服务记录", "共同立场", "真实", "objection", "trust", "service", "warranty", "faq"),
    ),
    # Editing / too long / concise
    (
        ("太长", "啰嗦", "精简", "删改", "压缩", "改稿", "润色", "too long", "wordy", "trim", "concise", "edit"),
        ("精简", "编辑", "压缩", "客套话", "节奏", "信息保真", "concision", "compression", "editing"),
    ),
    # Awareness / market sophistication / crowded market / new mechanism
    (
        ("认知阶段", "成熟度", "红海", "内卷", "同质化", "麻木", "老品", "冷流量", "机制", "awareness", "sophistication", "mechanism", "unaware", "crowded"),
        ("认知阶段", "市场成熟度", "新机制", "老品重启", "大众需求", "awareness", "sophistication", "new mechanism", "cold traffic", "sub-market"),
    ),
    # Gradualization / redefinition / discount reason-why
    (
        ("渐进", "第一眼不信", "太复杂", "重定义", "缺陷反转", "降价理由", "促销", "打折", "清仓", "早鸟", "gradualization", "redefinition", "justified price cut", "clearance", "promo"),
        ("渐进说服", "重定义", "缺陷反转", "降价理由", "促销邮件", "价格锚定", "gradualization", "redefinition", "justified price cut", "reason why"),
    ),
    # Camouflage / understatement / ad architecture
    (
        ("硬广", "伪装", "原生广告", "克制", "坦诚", "浮夸", "品牌替换", "架构重排", "camouflage", "understatement", "sincerity", "hard sell", "brand substitution"),
        ("媒介伪装", "克制", "去硬广味", "架构重排", "品牌替换测试", "camouflage", "understatement", "deadly sincerity", "page architecture"),
    ),
)


def emit(value):
    print(json.dumps(value, ensure_ascii=False, indent=2))


def locate_catalog(root_arg):
    skill_root = Path(__file__).resolve().parents[1]
    config_path = skill_root / "references/library-location.json"
    config = json.loads(config_path.read_text(encoding="utf-8"))
    override = root_arg or os.environ.get("COPYWRITING_LIBRARY_ROOT")
    if override:
        root = Path(override).expanduser().resolve()
    else:
        root = (skill_root / Path(config["default_library_root"]).expanduser()).resolve()
    catalog = (root / config["catalog"]).resolve()
    if not catalog.is_relative_to(root):
        raise ValueError("资料库索引必须在资料库目录内")
    if not catalog.is_file():
        raise ValueError("资料库不可读，请用 --library 指定已有资料库：" + str(catalog))
    return root, catalog


def parse_catalog(contents):
    data = json.loads(contents)
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("不支持的资料库格式")
    for group in GROUPS:
        if not isinstance(data.get(group), list):
            raise ValueError(group + " 必须是数组")
    return data


def load_voices(root: Path) -> list[dict]:
    voices_path = root / "voices" / "voices.json"
    if not voices_path.is_file():
        return []
    try:
        payload = json.loads(voices_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    voices = payload.get("voices", []) if isinstance(payload, dict) else []
    return [v for v in voices if isinstance(v, dict) and has_text(v.get("id"))]


def all_records(data):
    return [(group, item) for group in GROUPS for item in data[group]]


def has_text(value):
    return isinstance(value, str) and bool(value.strip())


def text_list(value):
    return isinstance(value, list) and all(has_text(item) for item in value)


def infer_learning_origin(record, group, sources_by_id):
    explicit = record.get("learning_origin")
    if isinstance(explicit, str) and explicit in LEARNING_ORIGINS:
        return explicit
    if group == "feedback":
        return "task_feedback"
    if group == "voices":
        return "benchmark_study"
    if group == "sources":
        kind = record.get("kind")
        if kind == "book":
            return "book_canon"
        if kind == "field_teardown":
            return "co_dissected_teardown"
        return "benchmark_study"
    for ref in record.get("source_refs", []):
        sid = ref.get("source_id") if isinstance(ref, dict) else None
        src = sources_by_id.get(sid) if isinstance(sid, str) else None
        if src:
            s_origin = infer_learning_origin(src, "sources", sources_by_id)
            if s_origin in ("co_dissected_teardown", "book_canon"):
                return s_origin
    return "benchmark_study"


def derived_evidence_stage(record, group, feedback_by_id):
    if group == "feedback":
        if record.get("verified") is True and record.get("evidence_type") == "market_result":
            return "field_validated"
        if record.get("verified") is True:
            return "user_endorsed"
        return "source_verified"
    vrefs = record.get("validation_refs", [])
    if isinstance(vrefs, list) and vrefs:
        stages = set()
        for fid in vrefs:
            fb = feedback_by_id.get(fid)
            if fb and fb.get("verified") is True:
                if fb.get("evidence_type") == "market_result":
                    stages.add("field_validated")
                else:
                    stages.add("user_endorsed")
        if "field_validated" in stages:
            return "field_validated"
        if "user_endorsed" in stages:
            return "user_endorsed"
    oe = record.get("outcome_evidence")
    if isinstance(oe, dict) and oe.get("verification_status") == "verified_market_result":
        return "field_validated"
    return "source_verified"


def infer_evidence_stage(record, group, feedback_by_id):
    # Derive evidence_stage from verified feedback / market-result evidence rather than trusting unbacked tags
    return derived_evidence_stage(record, group, feedback_by_id)


def infer_language(record, group, sources_by_id):
    explicit = record.get("language")
    if isinstance(explicit, str) and explicit in LANGUAGE_VALUES:
        return explicit
    if group == "methods":
        scope = record.get("craft_scope")
        if isinstance(scope, str) and scope in CRAFT_SCOPES:
            return scope
        return "universal"
    if group == "sources":
        sid = str(record.get("id", "")).lower()
        if "-cn-" in sid or sid.endswith("-cn") or "-zh-" in sid:
            return "zh"
        title = str(record.get("title", ""))
        if HAN.search(title):
            return "zh"
        return "en"
    if group == "cases":
        langs = []
        for ref in record.get("source_refs", []):
            sid = ref.get("source_id") if isinstance(ref, dict) else None
            src = sources_by_id.get(sid) if isinstance(sid, str) else None
            if src:
                langs.append(infer_language(src, "sources", sources_by_id))
        if "en" in langs:
            return "en"
        if "zh" in langs:
            return "zh"
        return "en"
    if group == "voices":
        vid = str(record.get("id", "")).lower()
        if vid.endswith("-zh"):
            return "zh"
        if vid.endswith("-en"):
            return "en"
    return None


def build_method_case_links(data) -> dict[str, list[str]]:
    links: dict[str, list[str]] = {m["id"]: [] for m in data.get("methods", []) if isinstance(m, dict) and has_text(m.get("id"))}
    for case in data.get("cases", []):
        if not isinstance(case, dict) or not has_text(case.get("id")):
            continue
        for mid in case.get("method_ids", []):
            if mid in links:
                links[mid].append(case["id"])
    return links


def validate(root, data, check_files):
    errors, warnings, records = [], [], {}
    if not isinstance(data.get("revision"), int) or isinstance(data.get("revision"), bool) or data["revision"] < 1:
        errors.append("revision 需要为正整数")
    for group, item in all_records(data):
        if not isinstance(item, dict):
            errors.append(group + " 包含非对象条目")
            continue
        label = str(item.get("id", "无编号"))
        missing = REQUIRED[group] - item.keys()
        if missing:
            errors.append(label + " 缺少字段：" + ", ".join(sorted(missing)))
        if not has_text(item.get("id")):
            errors.append(label + " 的 id 无效")
        elif item["id"] in records:
            errors.append(label + " 编号重复")
        else:
            records[item["id"]] = (group, item)
        version = item.get("version")
        if not isinstance(version, int) or isinstance(version, bool) or version < 1:
            errors.append(label + " version 需要为正整数")
        if not has_text(item.get("title")):
            errors.append(label + " 的 title 不能为空")
        if "title_en" in item and not has_text(item["title_en"]):
            errors.append(label + " 的 title_en 不能为空")
        if "tags_en" in item and not text_list(item["tags_en"]):
            errors.append(label + " 的 tags_en 必须为非空字符串的数组")
        if "channels" in item:
            chs = item["channels"]
            if not text_list(chs) or not chs or any(ch not in CHANNEL_VALUES for ch in chs):
                errors.append(label + " 的 channels 包含无效渠道值")
        if "evidence_stage" in item and item["evidence_stage"] not in EVIDENCE_STAGES:
            errors.append(label + " 的 evidence_stage 无效")
        if "language" in item and item["language"] not in LANGUAGE_VALUES:
            errors.append(label + " 的 language 必须为 en、zh 或 en_translated")
        if "craft_scope" in item and item["craft_scope"] not in CRAFT_SCOPES:
            errors.append(label + " 的 craft_scope 必须为 universal、en_craft 或 zh_craft")
        if "when_stuck" in item:
            symptoms = item["when_stuck"]
            if not isinstance(symptoms, dict) or set(symptoms) != {"zh", "en"} or any(
                not text_list(values) or not values for values in symptoms.values()
            ):
                errors.append(label + " 的 when_stuck 需要 zh、en 各一组非空症状")

    sources = {key: item for key, (group, item) in records.items() if group == "sources"}
    feedback = {key: item for key, (group, item) in records.items() if group == "feedback"}
    methods = {key for key, (group, _) in records.items() if group == "methods"}
    for source in sources.values():
        sid = source["id"]
        if source.get("reading_status") not in {"registered", "metadata_only", "partial_review", "full_review"}:
            errors.append(sid + " 阅读状态无效")
        if source.get("kind") == "book":
            if source.get("format") != "epub":
                pages = source.get("pdf_pages")
                if not isinstance(pages, int) or isinstance(pages, bool) or pages < 1:
                    errors.append(sid + " PDF 页数无效")
            if source.get("original_availability") == "citation_only":
                if "path" in source or "sha256" in source:
                    errors.append(sid + " 仅提供书目引用的记录应省去本地文件路径与指纹")
                continue
            rel = source.get("path")
            if not isinstance(rel, str) or Path(rel).is_absolute():
                errors.append(sid + " 需要库内相对路径")
                continue
            path = (root / rel).resolve()
            if not path.is_relative_to(root):
                errors.append(sid + " 文件越出资料库")
                continue
            digest = source.get("sha256")
            if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
                errors.append(sid + " SHA-256 无效")
            if check_files:
                if not path.is_file():
                    errors.append(sid + " 原始文件缺失")
                elif hashlib.sha256(path.read_bytes()).hexdigest() != source.get("sha256"):
                    errors.append(sid + " 文件指纹变化，需重新核对来源版本")

    referenced_methods = set()
    for group in ("methods", "cases"):
        for record in data[group]:
            if not isinstance(record, dict):
                continue
            rid = str(record.get("id", "无编号"))
            if record.get("status") not in STATUS_VALUES:
                errors.append(rid + " 成熟度状态无效")
            if not text_list(record.get("tags")):
                errors.append(rid + " 的 tags 必须为非空字符串的数组")
            refs = record.get("source_refs")
            if not isinstance(refs, list) or not refs:
                errors.append(rid + " 需要来源引用")
                continue
            for ref in refs:
                sid = ref.get("source_id") if isinstance(ref, dict) else None
                source = sources.get(sid) if isinstance(sid, str) else None
                if not source:
                    errors.append(rid + " 引用了不存在的来源")
                    continue
                if source.get("kind") == "book":
                    if source.get("format") == "epub":
                        if not has_text(ref.get("locator")):
                            errors.append(rid + " 引用 EPUB 书籍需要 locator 章节定位")
                    else:
                        reviewed = {p for loc in source.get("reviewed_locations", []) for p in loc.get("pdf_pages", [])}
                        used = ref.get("pdf_pages")
                        pages = source.get("pdf_pages")
                        if type(pages) is not int or not isinstance(used, list) or not used or any(
                            type(p) is not int or not 1 <= p <= pages or p not in reviewed for p in used
                        ):
                            errors.append(rid + " 引用页不在实际已读范围内")
            if record.get("status") == "validated":
                proof = record.get("validation_refs", [])
                if not text_list(proof) or not proof or any(
                    pid not in feedback or feedback[pid].get("verified") is not True for pid in proof
                ):
                    errors.append(rid + " 缺少已核验反馈，不能标为 validated")
            explicit_stage = record.get("evidence_stage")
            if explicit_stage in ("user_endorsed", "field_validated"):
                actual_stage = derived_evidence_stage(record, group, feedback)
                stage_rank = {"source_verified": 0, "user_endorsed": 1, "field_validated": 2}
                if stage_rank[actual_stage] < stage_rank[explicit_stage]:
                    errors.append(
                        f"{rid} 缺少对应已核验市场/反馈证据（实际推导为 {actual_stage}），不能标为 {explicit_stage}"
                    )
            if group == "cases":
                method_ids = record.get("method_ids")
                if method_ids is None:
                    warnings.append(f"{rid} 未关联 method_ids")
                elif not text_list(method_ids) or any(key not in methods for key in method_ids):
                    errors.append(rid + " 引用了不存在的方法")
                else:
                    if not method_ids:
                        warnings.append(f"{rid} 的 method_ids 为空")
                    referenced_methods.update(method_ids)
                if record.get("case_type") not in {
                    "deployed", "author_report", "counterfactual_rewrite", "writing_exercise", "synthetic", "comparative_field_teardown"
                }:
                    errors.append(rid + " 案例类型无效")
                if not has_text(record.get("analysis")) or not all(
                    text_list(record.get(field)) for field in ("observations", "transfer_limits")
                ):
                    errors.append(rid + " 需要文本分析、观察和适用边界")
                evidence = record.get("outcome_evidence")
                if not isinstance(evidence, dict) or not all(
                    has_text(evidence.get(field)) for field in ("evidence_type", "claim", "verification_status")
                ):
                    errors.append(rid + " 效果证据缺少类型、主张或核验状态")
                elif (
                    record.get("case_type") in {"counterfactual_rewrite", "writing_exercise", "synthetic"}
                    and evidence["verification_status"] == "verified_market_result"
                ):
                    errors.append(rid + " 假设改写/练习不能标为真实市场结果")
                if check_files and SAFE_ID.fullmatch(rid):
                    zh_card = root / "cases" / f"{rid}.md"
                    en_card = root / "cases/en" / f"{rid}.md"
                    if not zh_card.is_file():
                        warnings.append(f"{rid} 缺少中文案例卡 cases/{rid}.md")
                    if not en_card.is_file():
                        warnings.append(f"{rid} 缺少英文案例卡 cases/en/{rid}.md")

    orphan_methods = sorted(mid for mid in methods if mid not in referenced_methods)
    for mid in orphan_methods:
        warnings.append(f"{mid} 当前无关联案例（孤儿方法，后续可优先补充案例）")

    # Optional check of voices.json if present
    voices_path = root / "voices" / "voices.json"
    if voices_path.is_file():
        try:
            vdata = json.loads(voices_path.read_text(encoding="utf-8"))
            vlist = vdata.get("voices", []) if isinstance(vdata, dict) else None
            if not isinstance(vlist, list):
                errors.append("voices/voices.json 的 voices 必须为数组")
            else:
                vseen = set()
                for v in vlist:
                    vid = v.get("id") if isinstance(v, dict) else None
                    if not has_text(vid) or vid in vseen:
                        errors.append(f"voices.json 包含无效或重复 ID：{vid}")
                    else:
                        vseen.add(vid)
                    if isinstance(v, dict) and v.get("evidence_stage") in ("user_endorsed", "field_validated"):
                        v_actual = derived_evidence_stage(v, "voices", feedback)
                        stage_rank = {"source_verified": 0, "user_endorsed": 1, "field_validated": 2}
                        if stage_rank[v_actual] < stage_rank[v["evidence_stage"]]:
                            errors.append(
                                f"{vid} 缺少对应已核验反馈证据（实际推导为 {v_actual}），不能标为 {v['evidence_stage']}"
                            )
                    if check_files and isinstance(v, dict) and has_text(v.get("markdown_path")):
                        vmd = (root / v["markdown_path"]).resolve()
                        if not vmd.is_relative_to(root) or not vmd.is_file():
                            warnings.append(f"{vid} 对应的语域文件缺失：{v['markdown_path']}")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"voices/voices.json 无法解析：{exc}")

    return errors, warnings


def search_text(value):
    if isinstance(value, str):
        return " ".join(TOKEN.findall(unicodedata.normalize("NFKC", value).casefold()))
    if isinstance(value, dict):
        value = list(value.values())
    if isinstance(value, list):
        return " ".join(search_text(item) for item in value)
    return ""


def extract_query_terms(query: str) -> tuple[set[str], set[str], set[str]]:
    """Return (direct_terms, bigram_terms, synonym_terms) for bilingual natural-language search."""
    normalized = search_text(query)
    raw_tokens = normalized.split()
    direct_terms = {t for t in raw_tokens if t not in STOP_WORDS}
    bigram_terms: set[str] = set()
    for token in raw_tokens:
        for run in HAN_RUN.findall(token):
            if len(run) >= 3:
                for i in range(len(run) - 1):
                    bg = run[i : i + 2]
                    if bg not in ZH_STOP_BIGRAMS:
                        bigram_terms.add(bg)
            elif len(run) == 2 and run not in ZH_STOP_BIGRAMS:
                direct_terms.add(run)

    # Synonym expansion on raw normalized query and individual tokens
    raw_lower = unicodedata.normalize("NFKC", query).casefold()
    synonym_terms: set[str] = set()
    for triggers, expansions in SYNONYM_EXPANSIONS:
        matched = False
        for trig in triggers:
            if HAN.search(trig):
                if trig in raw_lower:
                    matched = True
                    break
            else:
                if f" {trig} " in f" {normalized} " or trig in raw_lower:
                    matched = True
                    break
        if matched:
            for exp in expansions:
                exp_norm = search_text(exp)
                if exp_norm:
                    synonym_terms.add(exp_norm)
                    for part in exp_norm.split():
                        if part not in STOP_WORDS and len(part) >= 2:
                            synonym_terms.add(part)

    # Avoid double counting terms already present directly
    bigram_terms -= direct_terms
    synonym_terms -= direct_terms
    synonym_terms -= bigram_terms
    return direct_terms, bigram_terms, synonym_terms


def search_fields(record, group):
    if group == "voices":
        fields = {
            3: [record.get(key) for key in ("id", "title", "title_en", "tags", "tags_en", "when_stuck")],
            2: [record.get("channels"), record.get("summary"), record.get("summary_en"), record.get("register")],
            1: [record.get("dos"), record.get("donts"), record.get("best_for"), record.get("anti_patterns")],
        }
        return {weight: [search_text(value) for value in values] for weight, values in fields.items()}
    application = record.get("application")
    application = application if isinstance(application, dict) else {}
    fields = {
        3: [record.get(key) for key in ("id", "title", "title_en", "tags", "tags_en", "when_stuck")],
        2: [
            record.get("rule"),
            record.get("applies_when"),
            record.get("reusable_move"),
            record.get("channels"),
            record.get("case_type"),
            *(application.get(key) for key in ("trigger", "applies_when", "use_when")),
        ],
        1: [
            record.get(key)
            for key in ("analysis", "observations", "transfer_limits", "limits", "steps", "checks", "author", "original_title")
        ],
    }
    return {weight: [search_text(value) for value in values] for weight, values in fields.items()}


def search_catalog(
    root: Path,
    data: dict,
    query: str,
    kind: str | None,
    limit: int,
    origin_filter: str | None = None,
    channel_filter: str | None = None,
    status_filter: str | None = None,
    evidence_stage_filter: str | None = None,
    lang_filter: str | None = None,
    min_score: float = 0.0,
    brief: bool = False,
    verbose: bool = False,
):
    normalized = search_text(query)
    direct_terms, bigram_terms, synonym_terms = extract_query_terms(query)
    if (not direct_terms and not bigram_terms and not synonym_terms) or not 1 <= limit <= 30:
        raise ValueError("需要有效关键词，limit 范围为 1-30")

    sources_by_id = {s.get("id"): s for s in data.get("sources", []) if isinstance(s, dict) and s.get("id")}
    feedback_by_id = {f.get("id"): f for f in data.get("feedback", []) if isinstance(f, dict) and f.get("id")}
    method_links = build_method_case_links(data)

    pool: list[tuple[str, dict]] = []
    if kind in (None, "all"):
        pool.extend(all_records(data))
        pool.extend(("voices", v) for v in load_voices(root))
    elif kind == "voices":
        pool.extend(("voices", v) for v in load_voices(root))
    else:
        pool.extend((kind, item) for item in data[kind])

    records = []
    for group, record in pool:
        rec_status = record.get("status", record.get("reading_status"))
        if status_filter is None and rec_status == "retired":
            continue
        if status_filter is not None and rec_status != status_filter:
            continue
        rec_origin = infer_learning_origin(record, group, sources_by_id)
        if origin_filter is not None and rec_origin != origin_filter:
            continue
        rec_stage = infer_evidence_stage(record, group, feedback_by_id)
        if evidence_stage_filter is not None and rec_stage != evidence_stage_filter:
            continue
        if channel_filter is not None:
            rec_channels = record.get("channels") or []
            if channel_filter not in rec_channels:
                continue
        rec_lang = infer_language(record, group, sources_by_id)
        if lang_filter is not None:
            if group == "methods":
                allowed_scopes = {"universal", f"{lang_filter}_craft"}
                if rec_lang not in allowed_scopes:
                    continue
            elif rec_lang != lang_filter:
                continue
        records.append((group, record, rec_origin, rec_stage, rec_lang))

    # Also match authored Chinese tag/when_stuck phrases contained inside a Chinese query run
    han_queries = [t for t in direct_terms if HAN.search(t)]
    if han_queries:
        for _, record, _, _, _ in records:
            phrases = search_text([record.get("tags"), (record.get("when_stuck") or {}).get("zh")])
            for phrase in phrases.split():
                if len(phrase) >= 2 and HAN.search(phrase) and any(phrase in q for q in han_queries):
                    direct_terms.add(phrase)
        bigram_terms -= direct_terms
        synonym_terms -= direct_terms

    def match_weight(needle: str, fields: dict[int, list[str]]) -> int:
        if HAN.search(needle):
            return max((w for w, values in fields.items() if any(needle in v for v in values)), default=0)
        return max((w for w, values in fields.items() if any(f" {needle} " in f" {v} " for v in values)), default=0)

    results = []
    for group, record, rec_origin, rec_stage, rec_lang in records:
        fields = search_fields(record, group)
        score = 0.0
        for term in direct_terms:
            score += match_weight(term, fields)
        for bg in bigram_terms:
            score += 0.75 * match_weight(bg, fields)
        for syn in synonym_terms:
            score += 0.5 * match_weight(syn, fields)
        if len(normalized.split()) > 1:
            score += 2.0 * match_weight(normalized, fields)
        if query.strip().casefold() == record["id"].casefold():
            score += 100.0
        score = round(score, 2)
        if score <= 0 or score < min_score:
            continue

        raw_summary = record.get("rule") or record.get("reusable_move") or record.get("summary") or record.get("analysis") or ""
        ws = record.get("when_stuck") or {}
        ws_key = "en" if lang_filter == "en" and ws.get("en") else "zh"
        pref_md = None
        if group == "cases" and SAFE_ID.fullmatch(record["id"]):
            pref_folder = "cases/en" if lang_filter == "en" else "cases"
            cand_md = (root / pref_folder / f"{record['id']}.md").resolve()
            if cand_md.is_relative_to(root) and cand_md.is_file():
                pref_md = cand_md.relative_to(root).as_posix()
        elif group == "voices" and has_text(record.get("markdown_path")):
            pref_md = record["markdown_path"]
        if brief:
            row = {
                "group": group,
                "id": record["id"],
                "score": score,
                "title": record.get("title_en") if lang_filter == "en" and record.get("title_en") else record["title"],
                "learning_origin": rec_origin,
                "language": rec_lang,
                "channels": record.get("channels", []),
                "when_stuck": (ws.get(ws_key) or [])[:2],
                "summary": (record.get("summary_en") if lang_filter == "en" and record.get("summary_en") else raw_summary)[:140],
            }
            if pref_md:
                row["preferred_markdown_path"] = pref_md
            if group == "cases":
                row["has_verified_original_english"] = rec_lang == "en"
            if group == "methods":
                row["linked_case_count"] = len(method_links.get(record["id"], []))
        else:
            row = {
                "group": group,
                "id": record["id"],
                "learning_origin": rec_origin,
                "evidence_stage": rec_stage,
                "language": rec_lang,
                "title": record["title"],
                **{key: record[key] for key in ("title_en", "tags_en") if key in record},
                "version": record.get("version", 1),
                "status": record.get("status", record.get("reading_status", "active")),
                "channels": record.get("channels", []),
                "score": score,
                "tags": record.get("tags", []),
                "source_refs": record.get("source_refs", []),
                "summary": raw_summary[:240],
            }
            if pref_md:
                row["preferred_markdown_path"] = pref_md
            if group == "cases":
                row["has_verified_original_english"] = rec_lang == "en"
            if group == "methods":
                row["linked_case_ids"] = method_links.get(record["id"], [])
            if verbose:
                for extra in ("when_stuck", "applies_when", "limits", "transfer_limits", "method_ids", "case_type"):
                    if extra in record:
                        row[extra] = record[extra]
        results.append(row)

    results.sort(key=lambda row: (-row["score"], row["id"]))
    return {"query": query, "total_matches": len(results), "results": results[:limit]}


def get_records(root, data, ids, lang_filter: str | None = None):
    sources_by_id = {s.get("id"): s for s in data.get("sources", []) if isinstance(s, dict) and s.get("id")}
    feedback_by_id = {f.get("id"): f for f in data.get("feedback", []) if isinstance(f, dict) and f.get("id")}
    method_links = build_method_case_links(data)
    voices = load_voices(root)

    matches = {key: [] for key in ids}
    for group, record in all_records(data):
        key = record["id"]
        if key in matches:
            matches[key].append((group, record))
    for voice in voices:
        key = voice["id"]
        if key in matches:
            matches[key].append(("voices", voice))

    unresolved = [key for key, rows in matches.items() if len(rows) != 1]
    if unresolved:
        raise ValueError("记录不存在或编号重复：" + ", ".join(unresolved))

    results = []
    for key in ids:
        group, original = matches[key][0]
        record = dict(original)
        record["learning_origin"] = infer_learning_origin(record, group, sources_by_id)
        record["evidence_stage"] = infer_evidence_stage(record, group, feedback_by_id)
        record["language"] = infer_language(record, group, sources_by_id)
        if group == "methods":
            record["linked_case_ids"] = method_links.get(key, [])
        if group == "cases":
            for field, folder in (("markdown_path", "cases"), ("markdown_path_en", "cases/en")):
                record.pop(field, None)
                if not SAFE_ID.fullmatch(key):
                    continue
                path = (root / folder / f"{key}.md").resolve()
                if path.is_relative_to(root) and path.is_file():
                    record[field] = path.relative_to(root).as_posix()
            if lang_filter == "en" and record.get("markdown_path_en"):
                record["preferred_markdown_path"] = record["markdown_path_en"]
            elif record.get("markdown_path"):
                record["preferred_markdown_path"] = record["markdown_path"]
            record["has_verified_original_english"] = record["language"] == "en"
        results.append({"group": group, "record": record})
    return results[0] if len(ids) == 1 else {"records": results}


def merge_patch(data, patch):
    if not isinstance(patch, dict) or set(patch) != {"base_revision", "reason", "changes"}:
        raise ValueError("补丁需要 base_revision、reason 和 changes 三个字段")
    base = patch["base_revision"]
    if type(base) is not int or base < 1 or not has_text(patch["reason"]):
        raise ValueError("补丁需要有效的引用版本和变更说明")
    if base != data["revision"]:
        raise ValueError(f"补丁基于 r{base}，当前库为 r{data['revision']}。请重读并核对变更。")
    changes = patch["changes"]
    if not isinstance(changes, list) or not changes:
        raise ValueError("补丁至少需要一条变更")

    candidate = deepcopy(data)
    positions = {
        row["id"]: (group, i)
        for group in GROUPS for i, row in enumerate(candidate[group])
    }
    seen, results = set(), []
    for change in changes:
        if not isinstance(change, dict) or set(change) != {"op", "group", "record"}:
            raise ValueError("每条变更需要 op、group 和 record")
        op, group, record = change["op"], change["group"], change["record"]
        if op not in ("add", "update") or group not in GROUPS or not isinstance(record, dict):
            raise ValueError("只接受资料库分组内的 add 或 update 记录")
        key = record.get("id")
        if not isinstance(key, str) or not SAFE_ID.fullmatch(key) or "version" in record:
            raise ValueError("需要有效记录 ID，version 由命令生成")
        if key in seen:
            raise ValueError("同一补丁内记录重复：" + key)
        seen.add(key)
        if op == "add":
            if key in positions:
                raise ValueError("要新增的记录已存在：" + key)
            version = 1
            candidate[group].append({**record, "version": version})
        else:
            if key not in positions or positions[key][0] != group:
                raise ValueError("要更新的记录在指定分组中不存在：" + key)
            i = positions[key][1]
            original = candidate[group][i]
            merged = {**original, **record}
            if merged == original:
                raise ValueError("记录没有实际变更：" + key)
            version = original["version"] + 1
            candidate[group][i] = {**merged, "version": version}
        results.append({"op": op, "group": group, "id": key, "version": version})

    candidate["revision"] = base + 1
    candidate["updated_at"] = date.today().isoformat()
    candidate.setdefault("change_log", []).append({
        "revision": candidate["revision"],
        "date": candidate["updated_at"],
        "reason": patch["reason"],
        "added": [row["id"] for row in results if row["op"] == "add"],
        "updated": [row["id"] for row in results if row["op"] == "update"],
    })
    return candidate, results


@contextmanager
def catalog_lock(path):
    lock = path.with_name(f".{path.name}.lock")
    try:
        fd = os.open(lock, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError as exc:
        raise ValueError(f"资料库已锁定：{lock}") from exc
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(f"{os.getpid()}\n")
        yield
    finally:
        lock.unlink()


def atomic_write(path, contents, mode):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False) as handle:
        pending = Path(handle.name)
        try:
            handle.write(contents)
            handle.flush()
            os.fsync(handle.fileno())
            handle.close()
            pending.chmod(mode)
            os.replace(pending, path)
        finally:
            pending.unlink(missing_ok=True)


def prune_history(history: Path):
    backups = []
    for p in history.glob("catalog-r*.json"):
        m = re.fullmatch(r"catalog-r(\d+)\.json", p.name)
        if m:
            backups.append((int(m.group(1)), p))
    backups.sort(key=lambda pair: pair[0])
    for _, old in backups[:-MAX_HISTORY_REVISIONS]:
        old.unlink(missing_ok=True)


def apply_catalog_patch(root, catalog, original, data, patch, dry_run, check_files):
    candidate, changes = merge_patch(data, patch)
    errors, warnings = validate(root, candidate, check_files)
    result = {
        "ok": not errors,
        "applied": False,
        "dry_run": dry_run,
        "library": str(root),
        "catalog_revision": data["revision"],
        "candidate_revision": candidate["revision"],
        "changes": changes,
        "errors": errors,
        "warnings": warnings,
    }
    if errors or dry_run:
        return result

    contents = (json.dumps(candidate, ensure_ascii=False, allow_nan=False, indent=2) + "\n").encode("utf-8")
    with catalog_lock(catalog):
        if catalog.read_bytes() != original:
            raise ValueError("资料库在检查期间改变。请重读并核对补丁。")
        history = catalog.parent / "history"
        backup = history / f"catalog-r{data['revision']}.json"
        if history.is_symlink() or backup.is_symlink():
            raise ValueError("历史目录和备份必须是库内的真实文件")
        history.mkdir(exist_ok=True)
        mode = stat.S_IMODE(catalog.stat().st_mode)
        if not backup.exists():
            atomic_write(backup, original, mode)
        elif backup.read_bytes() != original:
            raise ValueError(f"已存在不同内容的历史备份：{backup}")
        atomic_write(catalog, contents, mode)
        prune_history(history)
    return {**result, "applied": True, "catalog_revision": candidate["revision"], "backup": str(backup)}


def next_feedback_id(data: dict) -> str:
    nums = []
    for fb in data.get("feedback", []):
        m = re.fullmatch(r"F-(\d+)", str(fb.get("id", "")))
        if m:
            nums.append(int(m.group(1)))
    return f"F-{(max(nums) if nums else 0) + 1:03d}"


def build_feedback_patch(data: dict, args) -> dict:
    fb_id = args.id or next_feedback_id(data)
    record = {
        "id": fb_id,
        "kind": "feedback",
        "learning_origin": "task_feedback",
        "title": args.title,
        "evidence_type": args.evidence_type,
        "source_locator": args.source_locator,
        "observation": args.observation,
        "verified": bool(args.verified),
        "task_id": args.task_id if args.task_id else None,
        "date": args.date or date.today().isoformat(),
    }
    if args.title_en:
        record["title_en"] = args.title_en
    if args.methods_used:
        record["methods_used"] = args.methods_used
    if args.cases_used:
        record["cases_used"] = args.cases_used
    if args.reusable_lesson:
        record["reusable_lesson"] = args.reusable_lesson
    return {
        "base_revision": data["revision"],
        "reason": f"Add feedback {fb_id}: {args.title}",
        "changes": [{"op": "add", "group": "feedback", "record": record}],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--library", help="资料库根目录，置于子命令之前")
    subs = parser.add_subparsers(dest="command", required=True)

    subs.add_parser("summary", help="查看资料库规模、渠道覆盖与来源阅读范围")

    search = subs.add_parser("search", help="中英文加权检索（支持中文自然口语 bi-gram 与同义词）")
    search.add_argument("query")
    search.add_argument("--kind", choices=SEARCH_KINDS)
    search.add_argument("--origin", choices=sorted(LEARNING_ORIGINS))
    search.add_argument("--channel", choices=sorted(CHANNEL_VALUES))
    search.add_argument("--status", choices=sorted(STATUS_VALUES))
    search.add_argument("--evidence-stage", choices=sorted(EVIDENCE_STAGES))
    search.add_argument("--lang", choices=sorted(LANG_FILTER_VALUES), help="按来源/母版语种筛选并指向对应语种卡片（methods 保留 universal 与对应语种工艺）")
    search.add_argument("--min-score", type=float, default=0.0)
    search.add_argument("--brief", action="store_true", help="精简输出，节省上下文")
    search.add_argument("--verbose", action="store_true", help="完整输出，包含症状与适用边界")
    search.add_argument("--limit", type=int, default=8)

    get = subs.add_parser("get", help="按 ID 批量读取完整记录（方法自动附关联案例 ID）")
    get.add_argument("ids", nargs="+")
    get.add_argument("--lang", choices=sorted(LANG_FILTER_VALUES), help="指定优先返回的案例卡片语种路径（preferred_markdown_path）")

    check = subs.add_parser("validate", help="校验结构、引用完整性、孤儿方法与案例文件")
    check.add_argument("--check-files", action="store_true", help="另核对书籍原件指纹、案例卡片与语域文件")

    apply = subs.add_parser("apply-patch", help="校验并写入已审核的记录补丁")
    apply.add_argument("--file", required=True, type=Path)
    apply.add_argument("--dry-run", action="store_true", help="预览变更和校验结果，不写入资料库")
    apply.add_argument("--check-files", action="store_true", help="同时核对已保存的书籍原件和指纹")

    fb = subs.add_parser("feedback", help="记录结构化项目反馈")
    fb_subs = fb.add_subparsers(dest="feedback_cmd", required=True)
    fb_add = fb_subs.add_parser("add", help="新增一条任务反馈记录")
    fb_add.add_argument("--id", help="可选反馈 ID，省略时自动编号如 F-002")
    fb_add.add_argument("--title", required=True, help="中文标题")
    fb_add.add_argument("--title-en", help="可选英文标题")
    fb_add.add_argument("--evidence-type", required=True, choices=sorted(EVIDENCE_TYPES))
    fb_add.add_argument("--source-locator", required=True, help="反馈来源与日期定位")
    fb_add.add_argument("--observation", required=True, help="客观反馈与验证范围说明")
    fb_add.add_argument("--task-id", default=None, help="关联任务 ID（可选）")
    fb_add.add_argument("--verified", action="store_true", help="标记为已核验反馈")
    fb_add.add_argument("--methods-used", nargs="*", help="本次使用的方法 ID 列表")
    fb_add.add_argument("--cases-used", nargs="*", help="本次使用的案例 ID 列表")
    fb_add.add_argument("--reusable-lesson", help="可复用的经验总结")
    fb_add.add_argument("--date", help="反馈日期 YYYY-MM-DD")
    fb_add.add_argument("--dry-run", action="store_true", help="预览反馈记录，不写入")

    args = parser.parse_args()
    root, catalog = locate_catalog(args.library)
    original = catalog.read_bytes()
    data = parse_catalog(original)
    sources_by_id = {s.get("id"): s for s in data.get("sources", []) if isinstance(s, dict) and s.get("id")}
    context = {"library": str(root), "catalog_revision": data["revision"]}

    if args.command == "summary":
        by_origin = {}
        for g in GROUPS:
            g_counts = {}
            for item in data[g]:
                orig = infer_learning_origin(item, g, sources_by_id)
                g_counts[orig] = g_counts.get(orig, 0) + 1
            by_origin[g] = g_counts
        by_channel: dict[str, int] = {}
        for c in data["cases"]:
            for ch in c.get("channels", []):
                by_channel[ch] = by_channel.get(ch, 0) + 1
        voices = load_voices(root)
        counts = {g: len(data[g]) for g in GROUPS}
        counts["voices"] = len(voices)
        emit({
            **context,
            "counts": counts,
            "by_learning_origin": by_origin,
            "cases_by_channel": dict(sorted(by_channel.items())),
            "sources": [
                {
                    **{k: s.get(k) for k in ("id", "title", "reading_status", "pdf_pages", "coverage_note", "reviewed_locations")},
                    "learning_origin": infer_learning_origin(s, "sources", sources_by_id),
                }
                for s in data["sources"]
            ],
        })
    elif args.command == "get":
        emit({**context, **get_records(root, data, args.ids, lang_filter=args.lang)})
    elif args.command == "search":
        res = search_catalog(
            root,
            data,
            args.query,
            args.kind,
            args.limit,
            origin_filter=args.origin,
            channel_filter=args.channel,
            status_filter=args.status,
            evidence_stage_filter=args.evidence_stage,
            lang_filter=args.lang,
            min_score=args.min_score,
            brief=args.brief,
            verbose=args.verbose,
        )
        if res["total_matches"] == 0:
            ch_hint = "（--channel 仅匹配已标注渠道标签的条目）" if args.channel else ""
            print(
                f"[hint] 未命中「{args.query}」{ch_hint}：可尝试换更短的核心症状词（如 异议/报价/首屏/精简/邮件），或放宽 --channel/--origin/--lang 过滤。",
                file=sys.stderr,
            )
        emit({**context, **res})
    elif args.command == "apply-patch":
        patch = json.loads(args.file.expanduser().read_text(encoding="utf-8"))
        result = apply_catalog_patch(root, catalog, original, data, patch, args.dry_run, args.check_files)
        emit(result)
        return 0 if result["ok"] else 1
    elif args.command == "feedback":
        patch = build_feedback_patch(data, args)
        result = apply_catalog_patch(root, catalog, original, data, patch, args.dry_run, check_files=False)
        emit(result)
        return 0 if result["ok"] else 1
    else:
        errors, warnings = validate(root, data, args.check_files)
        result = {
            **context,
            "ok": not errors,
            "checked_files": args.check_files,
            "counts": {**{g: len(data[g]) for g in GROUPS}, "voices": len(load_voices(root))},
            "errors": errors,
            "warnings": warnings,
        }
        if args.check_files:
            books = [source for source in data["sources"] if isinstance(source, dict) and source.get("kind") == "book"]
            citation_only = [source.get("id", "无编号") for source in books if source.get("original_availability") == "citation_only"]
            result["local_book_count"] = len(books) - len(citation_only)
            result["citation_only_books"] = citation_only
        emit(result)
        return 1 if errors else 0
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError, KeyError, TypeError) as exc:
        emit({"ok": False, "error": str(exc)})
        raise SystemExit(2)
