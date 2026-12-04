# Changelog

[简体中文](CHANGELOG.md)

## v1.5.3

- **Hardened engineering-unit matching in `scripts/qa_check.py`**: Numeric engineering quantities (`20mA`, `5mW`, `10mΩ`, `10V`) now enforce **case-sensitive units and sign boundaries** (`20MA` no longer passes `20mA`; `-10V`, `−10V`, and `输出-10V` no longer pass `10V`, while range expressions like `5-10V` and plain English phrases remain flexible); expanded `tests/test_qa_check.py` to 9 regression tests.
- **Enforced evidence-stage integrity & verified-quote flags in `scripts/library.py`**: `validate()` now rejects unbacked `field_validated` / `user_endorsed` tags and `infer_evidence_stage()` derives stages strictly from verified feedback/market-result records; `get` and `search` now expose `has_verified_original_english` so readable English translations are clearly separated from verified original English quotations; added `tests/test_library.py` (4 regression tests).
- **100% `channels` coverage (`catalog.json` `r17`) & single-source Markdown case prose**: Backfilled `channels` across all 50 legacy cases (58/58 covered, so `--channel email` now finds Bly's sales-letter case); scoped `tools/render_cases.py` to index rendering/verification only so hand-maintained Chinese Markdown case cards are never overwritten; reconciled Rolls-Royce body copy word count consistently to `607 words` across both Chinese and English cards.
- **Resolved cross-file rule conflicts & redundancy**: Split [references/copy-qa-gate.md](references/copy-qa-gate.md) cleanly into blocking failures (`FAIL` / must fix) vs. human-review advisories (`WARN` / literal engineering usage allowed); aligned [references/writing.md](references/writing.md) visual handoff with B2B spec-card exceptions, centralized draft-count/subagent precedence in `SKILL.md`, and clarified `M-007` vs. `M-025` vs. `M-032`; replaced duplicated genre numbers with plain carrier names in [library/voices/V-candid-product-en.md](library/voices/V-candid-product-en.md).

## v1.5.2

- **Added Harry Dry (*Marketing Examples*) copywriting & cold-email pack (`catalog.json` `r14`)**: Reviewed 11 live articles and 16 original embedded graphics; added 11 web sources (`S-me-*`), 4 methods (`M-032` sentence-level anti-fluff & eraser audit, `M-033` eight classical rhetorical devices for short headlines, `M-034` B2B cold email PPP / value-upfront / advice-email / 1-liner patterns, `M-035` single-question VoC capture & kitchen-table read-aloud check), and 4 bilingual case pairs (`C-me-*`).
- **Backfilled verified English originals across four classic books (`catalog.json` `r15`–`r16`)**: Verified original English EPUB editions of *Ogilvy on Advertising*, *The Adweek Copywriting Handbook*, *The Copywriter's Handbook* (4th ed.), and *Influence, New and Expanded* (2021); added EPUB chapter-locator support (`format: "epub"`), backfilled verbatim English quotations into 29 classic book cases (including correcting Rolls-Royce body word count to `607 words` per Ch. 2), and honestly tagged `C-cialdini-sanka-authority` as `en_translated` after confirming its removal in the 2021 expanded edition. Library now holds **41 sources · 35 methods (`M-001`–`M-035`) · 58 bilingual cases (116 cards) · 1 verified voice archetype · 1 feedback**.
- **Shipped first empirical native English voice archetype (`V-candid-product-en`)**: Sampled live public English pages from Basecamp, Linear, Stripe, and Marketing Examples to build Candid Product Voice (`library/voices/V-candid-product-en.md` & `voices.json`, `language: "en"`, `evidence_stage: "source_verified"`), with explicit language-separation rules in `library/voices/README.md`.
- **Added `--lang en|zh` filtering and card routing in `scripts/library.py`**: Both `search` and `get` now support `--lang en|zh` and output `preferred_markdown_path` (`cases/en/` for English original-quote cards, `cases/` for Chinese cards; `--lang zh` matches only native Chinese cases/voices while unfiltered search enables cross-language structural borrowing); codified the 3-row bilingual routing rule in [SKILL.md](SKILL.md) and [references/writing.md](references/writing.md).

## v1.5.1

- **Fixed exact-boundary parameter matching & verdict honesty in `scripts/qa_check.py`**: `--require` and `--forbid` now enforce alphanumeric/numeric boundaries for codes, voltages, currents, and dimensions (`10V` no longer passes on `110V`, and `15A` no longer matches `115A` or `15Ah`); narrowed `seamless` in `AI_SLOP_EN` to marketing collocations so engineering phrases like `seamless tubing` are not false-flagged; added explicit `verdict` and `fact_claims_verified: false` fields so format `PASS` is never mistaken for verified facts; added regression tests in `tests/test_qa_check.py`.
- **Added buyer-misinterpretation check to `QA-1`**: Whenever copy touches included vs. optional items, compatibility, pricing, or lead time, explicitly verify *"If the buyer only reads this line, what will they think they get and when?"*; fixed `Two 64mm Red Titanium burrs.` in `docs/kova-64-showcase.md` to `Choose your 64mm Red Titanium burrs.`
- **Softened rigid defaults & added a direct-draft middle tier**: [SKILL.md](SKILL.md) now routes clear-direction drafts directly to writing + QA without forcing case lookup or blind subagent runs; [references/writing.md](references/writing.md) reframes the 6-Genre Firewall from "sole task" to "default task" with reader-driven exceptions (such as B2B technical selection cards in LinkedIn feeds).

## v1.5.0

- **Flat repository layout & `main`-branch workflow matching `art-direction-learning`**: Removed the extra nested folder so `SKILL.md`, `library/`, `references/`, and `scripts/` live at the repository root. Users install via `git clone` and update via `git pull` on `main` (no separate GitHub Release workflow).
- **6-Genre Copy Firewall & Three-Track Triage**:
  - Rebuilt [SKILL.md](SKILL.md) and [references/writing.md](references/writing.md) around a 6-Genre Copy Firewall (Brand/Outdoor, Social Feed Static, Long-Form Editorial, Short Video Script, PDP/Landing Page, and 1-to-1 Email), scoping the Fact → Concrete Use → Limit ladder strictly to PDPs and technical quotes.
  - Added [Copy QA Gate](references/copy-qa-gate.md) (`QA-1`–`QA-5`) and deterministic checker `scripts/qa_check.py` (12 channel presets, context-scoped compliance risk matching, and bilingual AI-slop detection).
  - Added the **Blank-Slate Native Option** (clean subagent with zero skill/library context) for open-ended short hooks, an empirical empty [Voice Scaffold](library/voices/README.md) (populated strictly from verified real brand samples), and an on-demand 3-point copy-visual handoff for `art-direction-learning`.
- **Net-Increment *Breakthrough Advertising* Ingestion (`catalog.json` `r13`)**:
  - Verified Eugene M. Schwartz’s *Breakthrough Advertising* (2004 Boardroom reissue of 1966 edition, honestly marked `partial_review`): added 1 source (`S-schwartz-breakthrough-2004`), upgraded 5 existing methods (`M-005 v5`, `M-006 v4`, `M-009 v4`, `M-012 v3`, `M-019 v5`), added 4 net-new methods (`M-028`–`M-031`: Awareness 1–5, Market Sophistication 1–5, Gradualization, Format Camouflage & Understatement), and authored 4 high-density bilingual thematic case cards (8 files). Library now holds **26 sources · 31 methods · 54 bilingual cases (108 cards) · 1 feedback**.
  - Upgraded `scripts/library.py` with CJK bi-gram natural-language search, domain synonym expansion, reverse `linked_case_ids` on `get`, atomic patching, and `feedback add`.
- **Refreshed Bilingual Showcases**: Added the `KOVA 64` coffee grinder "One Product × Six Genres" showcase ([English](docs/kova-64-showcase.md) · [中文](docs/kova-64-showcase.zh-CN.md)) alongside the B2B trade-show follow-up case study.

## v1.4.0

- Added an optional workflow with `art-direction-learning` for ads, hero sections, product pages, and trade-show materials. Pass along the copy hierarchy, supporting evidence, and conditions the visual treatment needs to preserve.
- Added four bilingual cases from Robert W. Bly's *The Copywriter's Handbook*, bringing the library to 50 entries. The writing guide includes ways to find and apply them to headlines, application-specific claims, implied promises, and sales follow-ups.

## v1.3.0

- Added one bilingual Xiaomi SU7 Capri Blue copy teardown with an original English exercise and clear evidence limits. The library now contains 46 cases and exercises.
- Added three writing methods for spare web instructions, clear homepage wording and FAQs, and sensory outdoor copy.
- Search and library summaries now distinguish books, external articles and case reports, collaborative teardowns, and task feedback.
- Reorganized both homepages into six sections. The full trade-show follow-up walkthrough and three email structures have dedicated pages.

## v1.2.2

- Added full English notes for all 45 cases, with writing-craft analysis, labeled original exercises, and links to the Chinese pages and sources.
- Added English titles and tags and bilingual descriptions of common writing problems for 45 cases and 24 methods. Search gives titles and tags more weight than mentions in longer notes.
- Retrieve multiple records in one command and open available case pages from either language.
- Apply reviewed updates with a preview, validation, revision checks, and a backup of the previous catalog.
- Work from confirmed facts through concrete use and conditions. Explore distinct angles for short copy and deliver one main draft for long copy by default.

## v1.1.2

- Expanded the writing guide with practical ways to select information for a reader, develop a benefit, make language concrete, build a short scene, shape rhythm, and tighten copy while preserving meaning.
- Added guidance for diagnosing weak ads and checking what readers might infer from a claim.
- Removed workbench roles and handoff instructions from the skill.
- Added 18 VeryGoodCopy Micro-Lesson notes with sources, conditions for reuse, and English exercises. Both case indexes now cover 45 entries.

## v0.1.2

- Added English versions of the homepage, case index, changelog, and maintainer guide, along with English text in the skill's interface.
- Expanded Getting started to show what to include in a brief. Added examples of English product-page copy and a customer reply based on the Zebra and Saddle Creek case and the scale-weight inquiry case.
- Clarified how to look up a case from an English brief by its ID, brand name, or indexed terms.

## v0.1.1

- Made case-based reasoning part of the writing workflow. Find a relevant case, reuse a technique, revise the draft using current facts, and record traceable feedback when authorized.
- Added walkthroughs for applying cases to a customer reply and an ad headline, including when a second case can help with editing.

## v0.1.0

- Added workflows for drafting, analyzing cases, and learning from feedback across ads, product copy, product pages, marketing emails, and brand copy.
- Included 27 cases and 24 writing methods with sources, application steps, and evidence limits.
- Bundled the searchable library with the skill and made the case pages browsable on GitHub.
