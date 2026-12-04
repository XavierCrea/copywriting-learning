# 更新记录

[English](CHANGELOG.en.md)

## v1.5.3

- **加固 `scripts/qa_check.py` 工程量纲精度**：对带数字的工程单位（如 `20mA`、`5mW`、`10mΩ`、`10V`）启用**单位区分大小写 + 正负号前边界检查**（`20MA` 不再误满足 `20mA`，`-10V` / `−10V` / `输出-10V` 不再误满足 `10V`，同时保留 `5-10V` 范围与普通英文短语宽松匹配）；`tests/test_qa_check.py` 扩充至 9 项回归测试。
- **加固 `scripts/library.py` 证据诚实度校验与英文原句区分**：`validate()` 拦截缺乏对应已核验市场/反馈证据的 `field_validated` / `user_endorsed` 错标，`infer_evidence_stage()` 严格由真实证据推导；`get` / `search` 新增 `has_verified_original_english` 布尔字段，把“可读英文笔记卡”与“已核验一手英文原句”明确区分；新增 `tests/test_library.py` 4 项回归测试。
- **全库 58 篇案例 100% 补齐 `channels` 标签（`catalog.json` `r17`）并确立 Markdown 为正文真源**：一次性为剩余 50 篇老案例补齐适用渠道（`--channel email` 现可直接检索到 Bly 销售信等指南推荐案例）；收敛 `tools/render_cases.py` 仅负责生成/核对 `library/README.md` 索引与文件存在性，不再覆写手写中文案例卡；同步将劳斯莱斯中英卡片正文与结果摘要统一校对为英文原版 `607 words / 607 词`。
- **消除跨文件规则冲突与冗余**：[references/copy-qa-gate.md](references/copy-qa-gate.md) 明确拆分**阻断硬错（必须修）**与**人工复核提醒（`WARN`，字面/工程用法可保留）**；[references/writing.md](references/writing.md) 明确设计交接段沿用 B2B 选型图/独立海报保留关键规格例外、明定 `SKILL.md` 为稿数与子代理触发的唯一裁决源、补齐 `M-032`–`M-035` 症状路由与 `M-007`/`M-025`/`M-032` 精简分工；[library/voices/V-candid-product-en.md](library/voices/V-candid-product-en.md) 改用载体名称替代易错位数字编号。

## v1.5.2

- **新增 Harry Dry《Marketing Examples》高信噪比改写与冷邮件实证包（`catalog.json` `r14`）**：精读 11 篇官网原文及 16 张关键配图，新增 11 项来源（`S-me-*`）、4 条方法（`M-032` 逐句排雷与去落地页黑话、`M-033` 单句八重古典修辞节奏、`M-034` B2B 冷邮件 PPP/先给价值/请教信/单句问、`M-035` 单问题采集客户原话与餐桌朗读检验）与 4 组中英双语案例卡（`C-me-*`）。
- **补全四本经典著作一手英文原版回填（`catalog.json` `r15`–`r16`）**：核验 *Ogilvy on Advertising*、*The Adweek Copywriting Handbook*、*The Copywriter's Handbook*（第 4 版）与 *Influence, New and Expanded*（2021）四本英文原版 EPUB，新增 4 项英文原版来源（支持 `format: "epub"` 章节定位），为 29 篇经典案例补录逐字核验的一手英文原句与英文版出处（同步修正劳斯莱斯正文英文原版 `607 words` 校对），并将 2021 扩充版已移除的 `C-cialdini-sanka-authority` 诚实标为 `en_translated`。全库现为 **41 来源 · 35 方法（`M-001`–`M-035`） · 58 组中英双语案例（116 份卡） · 1 实证声音母版 · 1 反馈**。
- **落地首套实证英文声音母版 `V-candid-product-en`**：实采 Basecamp、Linear、Stripe 与 Marketing Examples 公开英文原页，沉淀清醒产品官派语域母版（`library/voices/V-candid-product-en.md` & `voices.json`，`language: "en"`，`evidence_stage: "source_verified"`），并在 `voices/README.md` 确立双语通用、声音母版按 `language` 分轨防串味规范。
- **升级 `scripts/library.py` 语种精准分轨与对应卡片路由**：新增 `--lang en|zh` 筛选（`search` 与 `get` 均支持）并自动输出 `preferred_markdown_path`（`--lang en` 优先指向 `cases/en/` 原句卡，`--lang zh` 仅命中纯中文原生案例与中文母版，不传 `--lang` 时跨语言借骨架）；同步将三行双语调用规则固化进 [SKILL.md](SKILL.md) 与 [references/writing.md](references/writing.md)。

## v1.5.1

- **修复 `scripts/qa_check.py` 数值与单位子串漏洞并明确检查边界**：`--require` / `--forbid` 对型号、电压、电流、尺寸等含 ASCII 字母数字的词改用完整边界匹配（`10V` 不再误匹配 `110V`，`15A` 不再误匹配 `115A` 或 `15Ah`）；将英文 AI 套话词中的 `seamless` 收窄为营销搭配，避免误伤 `seamless tubing` 等工程术语；输出结果新增 `verdict` 与 `fact_claims_verified: false`，明确区分“格式与词表通过”和“事实/交期已核验”；新增 `tests/test_qa_check.py` 回归测试。
- **强化 `QA-1` 防买家误购核对**：凡涉及标配/选配、兼容、价格与交期，加入“如果买家只看这一句，他会以为自己拿到什么、什么时候拿到？”自检；同步修正英文实战页 `kova-64-showcase.md` 中易被误读为标配两副刀盘的 `Two 64mm Red Titanium burrs.` 措辞。
- **松绑规则刚性、补齐常规起稿中间档**：[SKILL.md](SKILL.md) 新增“事实与方向都清楚的常规起稿”直写档位，将查案例库与干净子代理盲产收束为按需升级；[references/writing.md](references/writing.md) 将六大体裁的“唯一核心任务”调整为“默认核心任务”，允许 B2B 技术选型信息流卡等场景按读者动作保留少量关键决策参数。

## v1.5.0

- **仓库结构与维护方式对齐 `art-direction-learning`**：平铺技能根目录（`SKILL.md`、`library/`、`references/`、`scripts/` 直接在仓库根部），通过 `git clone` 与 `git pull` 跟踪 `main` 分支更新，不再单独维护 GitHub Release 压缩包流程。
- **六大体裁防火墙与轻重三分流架构**：
  - 重构 [SKILL.md](SKILL.md) 与 [references/writing.md](references/writing.md)，建立「品牌/户外、信息流静态、社媒长图文、短视频脚本、详情页/落地页、1 对 1 沟通」六大体裁边界，将「事实 → 动作 → 边界」三阶梯限定于详情页与工况报价场景，避免把详情页规则硬套到品牌广告。
  - 新增 [客观验收门禁](references/copy-qa-gate.md)（`QA-1`–`QA-5`）与离线机检脚本 `scripts/qa_check.py`（覆盖 12 种体裁预设，精准拦截超长截断、高风险合规词与中英文 AI 套话，不误伤日常词）。
  - 引入方向未定短钩子的**「原生自由对照位（Blank-Slate Native Option）」**（零技能上下文干净子代理盲产），建立严格实证的 [声音母版空架子](library/voices/README.md)（仅基于真实品牌范文沉淀，不凭空编造），并保留按需搭配 `art-direction-learning` 的 3 项图字交接协议。
- **净增量入库《Breakthrough Advertising》（`catalog.json` `r13`）**：
  - 核阅 Eugene M. Schwartz《Breakthrough Advertising》（Boardroom Books 2004 复刻 1966 年版，`partial_review`），新增 1 项来源（`S-schwartz-breakthrough-2004`）、增量升级 5 条既有方法（`M-005 v5`、`M-006 v4`、`M-009 v4`、`M-012 v3`、`M-019 v5`）、净增 4 条核心方法（`M-028`–`M-031`：五阶段受众认知、五阶段细分市场成熟度、渐进共识链、媒介伪装与低形容词克制）与 4 组共 8 份高密度中英双语主题案例卡。全库现为 **26 来源 · 31 方法 · 54 组中英双语案例（108 份卡） · 1 反馈**。
  - 升级 `scripts/library.py`：支持中英文 CJK bi-gram 自然口语检索、领域同义词扩展、`linked_case_ids` 反向关联、原子补丁与 `feedback add`。
- **双语首页实战更新**：新增 `KOVA 64` 电动磨豆机「同一产品 × 六大体裁防火墙」全景实战（[中文演练](docs/kova-64-showcase.zh-CN.md) · [English](docs/kova-64-showcase.md)），并与保留的 B2B 展会客户跟进形成“一宽一深”双案例结构。

## v1.4.0

- 在广告、首屏、详情页和展会物料的图文任务中，可按需搭配 `art-direction-learning`，传递文案层级、核实依据和必须保留的条件。
- 新增布莱《文案创作完全手册》的 4 个双语案例，案例库共 50 项。写作指南加入可按困境检索的入口，覆盖标题、工况卖点、隐含主张和邮件跟进。

## v1.3.0

- 新增小米 SU7 卡布里蓝户外文案的中英双语拆解，包括可借鉴的感官写法、使用条件和自拟英文练习。案例库共 46 项。
- 新增 3 条写作方法，覆盖网页说明精简、首屏定位与真实 FAQ、户外感官短句。
- 检索和资料库统计可区分书籍、外部文章与案例、共创拆解和任务反馈。
- 中英文首页改为六段式，完整展会跟进分析与三种英文邮件结构有独立示范页。

## v1.2.2

- 补齐 45 篇英文案例分析，加入英文措辞和句式提炼，标注自拟练习，并与中文案例及出处互相链接。
- 为 45 个案例和 24 条方法补齐英文标题、标签和中英文写作困境。检索优先参考标题、标签等字段。
- 一次读取多个记录，返回已有中英文案例页的路径。
- 用小份补丁预览和更新资料库，校验候选内容、检查版本冲突、保留旧版备份。
- 卖点按事实、动作和条件推导。短文案可比较多个切口，长文案默认交付一套主稿。

## v1.1.2

- 写作指南增加六项操作，涵盖读者取舍、利益角度、具体表达、短故事、用词与节奏、精简与保真。
- 广告改稿检查受众、交易条件和表达。核对承诺时也检查读者可能从措辞中推断出的结果。
- 技能移除工作台的岗位分工和团队交接要求。
- 案例库加入 18 篇 VeryGoodCopy 短课提炼，附出处、适用条件和英文练习。中英文索引共覆盖 45 项。

## v0.1.2

- 提供中英文首页、案例索引、更新记录和维护说明，技能界面增加英文入口。
- 「开始使用」说明怎样提供成品要求、目标读者、下一步和可核实的要点。用 Zebra × Saddle Creek 和秤的重量问询案例演示英文产品页与客户回复。
- 英文简报可以通过案例编号、品牌名或现有索引词找到相关案例。

## v0.1.1

- 将案例推理写入文案调用流程。根据用户原话检索案例、提取可用的写法、用本次事实写稿并修订，经授权留存有出处的反馈。
- 首页展示客户回复与广告标题的案例调用过程，明确何时借用第二例来补足写法或精简措辞。

## v0.1.0

- 提供文案创作、案例拆解和学习更新的流程说明，覆盖广告、产品卖点、详情页、营销邮件与品牌文案。
- 收录 27 个案例和 24 条写作方法。记录保留出处、应用步骤和证据范围。
- 技能随附可检索资料库。读者可以在 GitHub 浏览案例，也可以下载整个技能目录使用。
