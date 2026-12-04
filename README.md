# copywriting-learning

[简体中文说明](README.zh-CN.md) · [Case 1: One Product × Six Genres](#case-1-one-product--six-genre-copy-firewall-kova-64-grinder) · [Case 2: B2B Trade-Show Follow-Up](#case-2-b2b-customer-communicationtrade-show-follow-up) · [How It Works](#architecture--how-it-works) · [Who Is This For](#who-is-this-for) · [Library Overview](#inside-the-library-catalogjson-r17) · [Get Started](#get-started)

## Stop shipping AI buzzword soup—and stop writing brand ads like spec sheets.

`copywriting-learning` is an evidence-based commercial copywriting skill for ads, social posts, short-video scripts, product pages, promotional emails, and 1-to-1 business communication. Rather than piling on adjectives or rigid templates, it pairs a **6-Genre Copy Firewall, verified product facts & Voice-of-Customer (VoC) verbatims, on-demand Awareness × Sophistication diagnosis, traceable book & case records, a clean-subagent Blank-Slate Native Option, and an offline objective QA script (`qa_check.py`)**.

- **Respect every channel's job:** Brand posters stay spare and uncluttered for a 1–3 second glance; the **Fact → Concrete Use → Fit Limit** ladder activates where buyers actually compare specs (PDPs and technical quotes).
- **Prevent "library-template" drift:** On open-ended headlines, feed hooks, and 3-second video openers, one slot is reserved for a **Blank-Slate Native Option drafted by a clean subagent with zero skill or library context**.
- **Right-size the workflow:** Routes light edits, clear-direction greenfield drafts, draft reviews, and open-ended multi-angle work on demand—tightening what could make buyers order the wrong thing (`QA-1`–`QA-5`) without pre-locking creative choices.

**v1.5.3 · `catalog.json` `r17` · 41 verified sources · 35 searchable methods (`M-001`–`M-035`) · 58 bilingual cases (100% channel-tagged, verified English originals across classic books) · 1 verified English voice (`V-candid-product-en`) · `--lang en|zh` routing · `qa_check.py` (unit-case & sign-exact)**

[English Case Index](library/README.en.md) · [中文案例索引](library/README.md) · [Writing Guide & 6-Genre Firewall](references/writing.md) · [Objective QA Gate](references/copy-qa-gate.md) · [Empirical Voice Spec](library/voices/README.md) · [Pairs with `art-direction-learning`](https://github.com/XavierCrea/art-direction-learning)

---

## Case 1: One Product × Six-Genre Copy Firewall (`KOVA 64` Grinder)

**Built for breadth & genre discipline:** Starting from one locked fact sheet for a fictionalized 64mm single-dose electric coffee grinder (`KOVA 64`, `` `$549` ``, zero invented specs), the skill produces six completely different commercial deliverables. Anyone scanning the card immediately sees **what the skill keeps in—and what it deliberately cuts out—for each channel**.

![Case 1: One KOVA 64 coffee grinder across six distinct copy genres](docs/assets/kova64-six-genres-en.png)

- **3 angles (incl. clean-subagent native option) on short hooks; 1 cohesive draft on long-form:** Genres 1 (brand/outdoor), 2 (social feed hook), and 4 (3-second video opener) each deliver 2 library-grounded angles + 1 zero-context Blank-Slate Native Option; Genres 3 (editorial), 5 (PDP 3-step ladder), and 6 (justified-reason promo email) ship 1 tightly crafted primary draft.
- **Sharp contrast across the firewall:** Genre 1 strips down to `800 RPM. Light roast. Zero stall.` (zero specs, zero footnotes); Genre 2 separates the single in-image hook from the out-of-image caption and hands off a 3-point visual brief to `art-direction-learning`; Genre 5 unfolds full burr selection, measured `≤ 0.1g` bellows conditions, single-dose limits, and warranty exclusions; Genre 6 backs a `` `$70` `` discount with a real packaging-transition reason (`M-019`) instead of fake urgency.
- **All 16 English copy pieces pass `scripts/qa_check.py` with zero warnings (`PASS · warnings: []`).**

[Read all 6 full English deliverables, 3-angle short hooks, visual handoff notes & `qa_check.py` output](docs/kova-64-showcase.md)

---

## Case 2: B2B Customer Communication—Trade-Show Follow-Up

**Built for diagnostic depth & Before vs. After rewriting:** 1-to-1 commercial communication lives by the opposite craft: zero ad-speak, zero invented specs, and minimum reply friction. Starting from a real, limited brief:

> *"I met a prospect at a trade show whose needs seemed like a good fit. I sent an email and then a product catalog. They stopped replying. How can I re-engage them?"*

![Case 2: B2B trade-show follow-up email comparison and method traceability](docs/assets/b2b-followup-compare-en.png)

- **Diagnose before drafting:** When context is incomplete, the skill isolates the most probable stalls (too many models to sort, an unanswered booth question, or shifted project timing), tells you which booth note to verify, and maps three concrete follow-up routes.
- **Divide labor between email and catalog:** Combining `M-001`, `M-005`, `M-019`, [Bly’s sales-letter division of labor](library/cases/en/C-bly-sales-letter-brochure-reply.md), and [Sugarman’s scale-weight inquiry](library/cases/en/C-sugarman-scale-buyer-questions.md), the email stops summarizing 40 pages and does three jobs in **54 words**: **anchor to the booth question → shortlist two models on the one physical variable that matters → offer a one-sentence reply prompt with a graceful timing out**.

[Read the full walkthrough, materials checklist, and three English email structures](docs/trade-show-follow-up.md)

---

## Architecture & How It Works

### 1. On-Demand Triage + 6-Genre Copy Firewall

`copywriting-learning v1.5.3` avoids pre-locking routine writing tasks—clear-direction drafts go straight to copy + QA, escalating to case lookup and clean-subagent blind drafting only when direction is open or stuck:

```mermaid
flowchart LR
    IN["Input: Verified Facts / VoC / Draft"] --> TRI{"Task Triage"}
    TRI -->|"1. Light Edit / Quick Reply"| FAST["Direct Revision<br/>QA-1–QA-5 Guardrails Only"]
    TRI -->|"2. Clear-Direction Draft"| DIRECT["Draft by Genre Default<br/>No Forced Lookup / Subagent"]
    TRI -->|"3. Review / Critique Draft"| REV["4 Review Habits<br/>Spot Costliest Gap · No Invented Facts"]
    TRI -->|"4. Stuck / Open-Ended / Rebuild"| DRAFT["Escalate to 4-Step Workflow<br/>58 Cases (--lang en/zh) + Native Option"]
    DIRECT --> QA["Objective QA Gate (QA-1–QA-5)<br/>Buyer-Misread Check + Exact-Boundary qa_check.py"]
    DRAFT --> QA
    REV --> QA
    FAST --> QA
    QA --> HANDOFF["Final Draft / Multi-Angle Options<br/>Optional Handoff to art-direction-learning"]
```

| Module | Source File | What It Solves |
| :--- | :--- | :--- |
| **6-Genre Firewall & Writing Guide** | [references/writing.md](references/writing.md) | Sets **default** boundaries across Brand/Outdoor, Social Feed, Editorial, Short Video, PDP, and 1-to-1 Email while permitting reader-driven exceptions (such as B2B spec-selection cards in LinkedIn feeds); triggers `M-028`/`M-029` on demand. |
| **Objective QA Gate + Exact-Boundary Checker** | [references/copy-qa-gate.md](references/copy-qa-gate.md) · [scripts/qa_check.py](scripts/qa_check.py) | Adds a buyer-misread check to `QA-1` (*"If the buyer only reads this line, what will they think they get?"*); `qa_check.py` enforces exact token boundaries on voltages/currents/models (`10V` won't match `110V`), spares engineering phrases like `seamless tubing`, and labels `PASS` explicitly as format/lexicon-only (`fact_claims_verified: false`). |
| **Blank-Slate Native Option** | [references/writing.md](references/writing.md) §4 | On open-ended headlines, taglines, feed hooks, and video openers, spawns a clean subagent with zero skill/library context alongside 1–2 library-grounded angles; if selected, only `QA-1`–`QA-5` apply. |
| **Empirical Voice Library (`en` / `zh` isolated)** | [library/voices/README.md](library/voices/README.md) | Never fabricates voice archetypes from model prior; strictly isolates voices by `language` (`en` vs. `zh`). Ships with `V-candid-product-en` (Candid Product Voice, sampled from Basecamp, Linear, Stripe & Marketing Examples); existing brand guidelines always win. |
| **Bilingual Search, `--lang` Routing & Atomic Updates** | [scripts/library.py](scripts/library.py) · [references/learning.md](references/learning.md) | CJK bi-gram natural-language search, `--lang en|zh` filtering with automatic `preferred_markdown_path` card routing (`cases/en/` vs. `cases/`), EPUB locator support, reverse `linked_case_ids` on `get`, atomic `apply-patch`, and `feedback add`. |
| **On-Demand Visual Handoff** | [references/writing.md](references/writing.md) §3 | Pure text tasks stay lean; when pairing with [`art-direction-learning`](https://github.com/XavierCrea/art-direction-learning), attaches a 3-point brief covering copy-visual division of labor, in-image vs. caption limits, and hard terms. |

### 2. Flat Repository Layout (Clone Straight Into Skills)

```text
copywriting-learning/
├── SKILL.md                   # Skill entry point, triage & bilingual --lang routing (v1.5.3)
├── references/                # Lean on-demand guides
│   ├── writing.md             # 6-Genre Firewall, VoC, bilingual routing, handoff & native option
│   ├── copy-qa-gate.md        # QA-1–QA-5 gate, buyer-misread check & 12 presets
│   ├── learning.md            # Book/case ingestion & feedback recording guide
│   ├── knowledge-contract.md  # Schema, evidence basis & patch contract
│   └── source-guide.md        # Source verification & citation limits
├── library/                   # Bilingual searchable library (catalog.json r17)
│   ├── catalog.json           # 41 sources · 35 methods · 58 cases · 1 feedback
│   ├── cases/ & cases/en/     # 58 bilingual case pairs (116 cards)
│   └── voices/                # Empirical language-isolated voices (V-candid-product-en)
├── scripts/
│   ├── library.py             # Bilingual search (--lang en|zh), batch get, atomic patch & validate
│   └── qa_check.py            # Zero-dependency exact-boundary QA checker (12 presets)
├── tests/                     # Regression tests for qa_check.py boundary & term matching
├── docs/                      # Full showcase walkthroughs (KOVA 64 & B2B Trade-Show)
└── tools/                     # Translation sync fingerprint checker & case renderer
```

---

## Who Is This For

| Role | Real Bottleneck | How `copywriting-learning` Helps | Main Entry |
| :--- | :--- | :--- | :--- |
| **DTC Brands & E-Commerce Operators** | One product needs a sparse poster, a feed hook, a 25s video, and a strict PDP—yet generic AI mixes genres and spams buzzwords. | Runs one locked fact sheet cleanly through the 6-Genre Firewall, calibrates crowded markets with `M-028`/`M-029`, and verifies with `qa_check.py`. | 6-Genre Workflow + `qa_check.py` |
| **B2B Export Sales & Industrial Marketers** | Trade-show prospects go silent after receiving a catalog; price objections turn into defensive excuses; strong specs fall flat. | Pulls Bly, Sugarman, Shell fleet math, and Zebra workflow cases to diagnose stalls first and keep emails concise and verifiable. | Symptom Routing + Case Library |
| **Copywriters & Creative Teams** | Repeated rounds drift into predictable templates; stakeholders ask why a headline or angle should work. | Grounds arguments in page-cited classics while protecting freshness via the clean-subagent Blank-Slate Native Option. | Classic Cases + Native Option |
| **AI Workflow & Skill Builders** | Giant static prompts stop scaling, lack deterministic QA checks, and cannot absorb real campaign feedback safely. | Reuses `scripts/library.py` (bilingual search, atomic `apply-patch`, `feedback add`) and `scripts/qa_check.py`. | CLI Tooling + `learning.md` |

---

## Inside the Library (`catalog.json` `r17`)

Every record separates **`book_canon`**, **`benchmark_study`**, **`co_dissected_teardown`**, and **`task_feedback`**, preserving exact edition/page or EPUB chapter locators, observed craft, transfer limits, and modern `QA-1`–`QA-5` guardrails:

| Source Group (`learning_origin`) | Verified Books, Studies & Teardowns (`41` total) | Methods (`35`) & Bilingual Cases (`58` pairs = `116` cards) |
| :--- | :--- | :--- |
| **Harry Dry, *Marketing Examples*** (`benchmark_study`) | 11 verified live pages & 16 embedded graphics (17 tips, conversion copy, adjectives, 8 rhetorical devices, 5 cold-email breakdowns, conversational guide, Design Academy VoC) | Net-new `M-032`–`M-035` · `4` bilingual cases (sentence-level anti-fluff rewrites, 8 rhetorical devices, 4 B2B cold-email patterns, conversational copy & VoC capture) |
| **Eugene M. Schwartz, *Breakthrough Advertising*** (`book_canon`) | 2004 Boardroom reissue verified (Ch. 1–14 & Epilogue complete; ~2 missing end-of-intro pages & index noted honestly as `partial_review`) | Net-new `M-028`–`M-031` + upgraded `M-005`/`006`/`009`/`012`/`019` · `4` high-density thematic bilingual cards (Awareness & Postum revival, Market Sophistication & mechanism shift, Gradualization/Redefinition/Collier price cuts, Format Camouflage/Understatement/Architecture) |
| **Joseph Sugarman, *The Adweek Copywriting Handbook*** (`book_canon`) | Slippery slide, buyer question sequence, early objection handling, single-model focus, tangible selection details | `M-001`–`M-006`, `M-016`–`M-019`, `M-022`–`M-023` · `13` bilingual cases (Fireball, DC-10, Magic Stat, Swiss Army watch, Grapefruit, Scale inquiry, etc.) |
| **David Ogilvy, *Ogilvy on Advertising*** (`book_canon`) | Specific quality detail, positioning continuity, useful-information ads, recalculable ROI math, service proof, challenger positioning | `M-008`–`M-015` · `7` bilingual cases (Rolls-Royce, Dove, Rinso, Shell fleet oil, Wallachs, Shell pipeline, Avis) |
| **Robert W. Bly, *The Copywriter's Handbook*** (`book_canon`) | Reader-filtering headlines, application-specific B2B narrowing, implied-claim audits, sales letter vs. brochure division | Linked to `M-002`/`M-003`/`M-011`–`M-015`/`M-019`/`M-023` · `4` bilingual cases (Blackmer pumps, Stock shipments, Sales letter follow-up, etc.) |
| **Robert Cialdini, *Influence*** (`book_canon`) | Reciprocity via samples, commitment shifts, peer testimonials, matched authority, documented scarcity & notice | `M-024` & offer/trust methods · `6` bilingual cases (Samples, Street testimonials, Sanka, Beef supply notice, Cookie experiment, etc.) |
| **Steve Krug, *Don't Make Me Think (3rd ed.)*** (`book_canon`) | Cutting welcome fluff & instructions, clear homepage taglines, link-heading alignment, real FAQs | `M-025`–`M-026` (web scanability & homepage microcopy) |
| **VeryGoodCopy Micro-Lessons & Public Case Studies** (`benchmark_study`) | 18 Eddie Shleyner writing-craft lessons + Zebra × Saddle Creek warehouse modernization whitepaper | `M-007`, `M-020`–`M-021` · `19` bilingual cases (lived detail vs. AI tone, showing vs. telling, micro-scenes, workflow proof, etc.) |
| **Collaborative Outdoor Teardown** (`co_dissected_teardown`) | 2026 Xiaomi SU7 Capri Blue mall billboard & campaign teardown | `M-027` · `1` bilingual case (sensory color copy & cross-touchpoint division) |

---

## Get Started

### Install & Update (Same Flat Workflow as `art-direction-learning`)

The repository root is the ready-to-use skill folder—clone straight into your agent skills directory and update via `git pull` on `main` (no separate GitHub Release archive needed):

```bash
# Antigravity global install
git clone https://github.com/XavierCrea/copywriting-learning.git ~/.gemini/config/skills/copywriting-learning

# Project-level / Codex install
git clone https://github.com/XavierCrea/copywriting-learning.git .agents/skills/copywriting-learning
```

All bundled scripts (`library.py`, `qa_check.py`) run on Python 3.9+ standard library with zero third-party dependencies.

### Common CLI Commands

Run from the skill root (where `SKILL.md` lives):

```bash
# 1. Bilingual natural-language search (--brief saves context; --lang en|zh routes cards & voices)
python3 scripts/library.py search "market sophistication new mechanism" --lang en --brief --limit 3
python3 scripts/library.py search "candid no fluff" --kind voices --lang en --brief

# 2. Fetch methods (auto-includes linked_case_ids) and cases together
python3 scripts/library.py get M-034 C-me-b2b-cold-email-patterns --lang en

# 3. Run objective offline QA checks (12 presets: brand_ad, outdoor_short, meta_primary, editorial_long, video_hook, pdp_section, cold_email, ...)
python3 scripts/qa_check.py --file draft.txt --preset brand_ad

# 4. Validate catalog integrity, file links, and all 58 English translation fingerprints
python3 scripts/library.py validate --check-files
python3 tools/check_translations.py
```

### Pairing with `art-direction-learning`

`copywriting-learning` works standalone or alongside its sister skill [`art-direction-learning`](https://github.com/XavierCrea/art-direction-learning):
- **`copywriting-learning`** sets **what to say, what to leave out by genre, and in what sequence**, backed by verified facts and `qa_check.py`;
- **[`art-direction-learning`](https://github.com/XavierCrea/art-direction-learning)** owns **composition patterns, photo/code/AI execution routing, and visual QA**.

[Changelog](CHANGELOG.en.md) · [Maintainer Guide](MAINTAINING.en.md) · [Knowledge Contract](references/knowledge-contract.md) · [Issues](https://github.com/XavierCrea/copywriting-learning/issues)
