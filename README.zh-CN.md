# copywriting-learning · 实证商业文案技能包

[English README](README.md) · [实战一：同一产品 × 六大体裁](#实战一同一产品--六大体裁防火墙kova-64-电动磨豆机) · [实战二：B2B 展会客户跟进](#实战二b2b-客户沟通展会发完目录已读不回) · [技能架构与工作原理](#技能架构与工作原理) · [面向人群](#面向人群who-is-this-for) · [知识库全景](#知识库全景概览-catalogjson-r17) · [快速上手](#快速上手)

## 告别 AI 文案的“废话堆砌与体裁串味”：懂该说什么，更懂在不同载体该克制掉什么

`copywriting-learning` 是一个面向广告、社媒图文、短视频脚本、详情页、营销邮件与 1 对 1 客户沟通的**实证商业文案技能**。它不靠堆砌形容词和模板话术，而是通过**六大体裁防火墙、真实产品事实与客户原话（VoC）、受众认知（Awareness 1–5）× 细分市场成熟度（Sophistication 1–5）判断、可追溯经典案例、原生自由对照位与离线客观机检（`qa_check.py`）**，把每一份文案落到实处。

- **不把详情页规则硬套到品牌广告上**：六大体裁各有唯一主任务——品牌海报守住极简留白与 1–3 秒停滑，详情页再全面启用「事实 → 具体动作 → 适用边界」三阶梯。
- **不让案例库把大模型“教成套路腔”**：面对方向未定的短标题、广告主标与视频前 3 秒钩子，刻意保留 1 个**由干净子代理在零技能上下文下盲产的「原生自由对照位」**。
- **不拿重流程拖慢小改稿与常规新稿**：任务启动按轻重自动分流（局部微调 / 常规明确起稿 / 审稿诊断 / 按需升级查案例与盲产），客观门禁 `QA-1`–`QA-5` 盯紧会让买家买错东西的细节，不以个人风格偏好退稿。

**v1.5.3 · `catalog.json` `r17` · 41 项核验信源 · 35 条可检索方法（`M-001`–`M-035`） · 58 组中英双语案例（全量补齐渠道标签与经典书一手英文原句） · 1 套实证英文声音母版（`V-candid-product-en`） · `--lang en|zh` 双语分轨 · `qa_check.py`（工程单位大小写与正负号精确校验）**

[浏览中文案例索引](library/README.md) · [English Case Index](library/README.en.md) · [写作指南与六大体裁](references/writing.md) · [客观验收门禁](references/copy-qa-gate.md) · [实证声音母版规范](library/voices/README.md) · [搭配 `art-direction-learning` 联动](https://github.com/XavierCrea/art-direction-learning)

---

## 实战一：同一产品 × 六大体裁防火墙（`KOVA 64` 电动磨豆机）

**专打「宽度 + 体裁分寸」：** 用同一台 64mm 单份电动磨豆机（虚构演示型号 `KOVA 64`，`¥3,699`，严格锁定同一组已核实硬件事实与诚实边界，零虚构参数），连续交付 6 种完全不同的商业文案。读者一眼可见：**不是不会写严谨参数和边界，而是懂得只在对的载体里写**。

![案例一：同一台 KOVA 64 电动磨豆机 × 六大体裁防火墙全景展板卡](docs/assets/kova64-six-genres-zh.png)

- **短钩子保留 3 方向（含干净子代理原生对照位），长结构直交 1 套主稿**：体裁 1（品牌/户外短标）、体裁 2（信息流图内主标）与体裁 4（短视频前 3 秒钩子）各给 2 个案例推导方向 + 1 个零技能上下文干净子代理盲产的原生自由对照位；体裁 3（长图文）、体裁 5（详情页三阶梯）与体裁 6（换箱理由促销邮件）按规范各交付 1 套逻辑完整的成稿。
- **强反差验证防火墙**：体裁 1 只留 `800转磨浅烘，从不卡豆。`（零参数、零免责），体裁 2 严格区分“图内 1 句狠主标 vs 图外配文”并附给 `art-direction-learning` 的图字交接说明，体裁 5 才全面摊开双刀选型、拍粉实测 `≤0.1g` 条件、无大豆仓定位与刀盘耗材除外条款，体裁 6 用“换纸浆箱省 18% 运费余下 38 台”的真实经营理由做促销（`M-019`）。
- **全部 16 项交付片段均已通过 `scripts/qa_check.py` 离线机检（`PASS · warnings: []`）**。

[查看完整 6 组中文成稿、全部 3 角度原文、图文交接与 `qa_check.py` 实测输出](docs/kova-64-showcase.zh-CN.md)

---

## 实战二：B2B 客户沟通——展会发完目录，客户已读不回

**专打「深度诊断 + Before vs After 改稿对比」：** 与消费品多体裁投放不同，1 对 1 外贸沟通最忌讳推销腔、编造参数和把筛选成本甩给买家。面对只有两句话、事实残缺的真实困境：

> *“我在展会开发到一个对口客户，聊完发了邮件和产品目录，客户就再没回复，怎么重新激活兴趣？”*

![案例二：B2B 展会发完目录客户沉默——Before vs After 邮件结构对照与方法溯源](docs/assets/b2b-followup-compare-zh.png)

- **先诊断，不盲写模板**：资料不足时，技能先排查三大真实卡点（目录型号太多没帮他筛、展位上有个技术问题没答透、或采购排期延后），列出需要从展会笔记补齐的事实清单，再按三种对应情景给出结构化跟进方案。
- **信件与附件严格分工**：借用 `M-001`、`M-005`、`M-019`、[布莱销售信与附件分工](library/cases/C-bly-sales-letter-brochure-reply.md) 与 [休格曼秤重问询](library/cases/C-sugarman-scale-buyer-questions.md)，把目录规格留给附件，邮件正文控制在 **54 词**，只做三件事：**接回展位原话 → 缩到 2 个候选型号并点明唯一选型变量 → 给一个一句话就能回（且允许回复“排到下季度”）的下一步**。

[查看完整排查思路、所需素材清单与三种英文跟进邮件结构](docs/trade-show-follow-up.zh-CN.md)

---

## 技能架构与工作原理

### 1. 轻重按需分流 + 六大体裁防火墙

`copywriting-learning v1.5.3` 拒绝替写作者提前做死决定，启动时先按任务轻重分流，只有遇到卡点、方向未定或整页重构时才升级调用案例库与干净子代理：

```mermaid
flowchart LR
    IN["输入：产品事实 / VoC 原话 / 旧稿"] --> TRI{"任务轻重分流"}
    TRI -->|"1. 局部改写 / 快回"| FAST["直接精修<br/>仅过 QA-1–QA-5 红线"]
    TRI -->|"2. 事实与方向明确的常规起稿"| DIRECT["过体裁默认边界直接写<br/>不强行查案例或盲产"]
    TRI -->|"3. 审稿 / 诊断旧稿"| REV["四条审稿习惯<br/>定位最贵断层 · 不造假改写"]
    TRI -->|"4. 卡壳 / 方向未定 / 整页重构"| DRAFT["按需升级四步实证流<br/>查 58 组案例 (--lang 分轨) + 短钩子留原生对照位"]
    DIRECT --> QA["客观验收门禁 QA-1–QA-5<br/>含买家误解自检 + qa_check.py 精确边界机检"]
    DRAFT --> QA
    REV --> QA
    FAST --> QA
    QA --> HANDOFF["交付主稿 / 多角度方案<br/>需要出图时按需交接 art-direction-learning"]
```

| 能力模块 | 对应文件 | 解决什么真实问题 |
| :--- | :--- | :--- |
| **六大体裁防火墙与写作流** | [references/writing.md](references/writing.md) | 确立 6 类体裁的**默认分工**（防把详情页规则硬套到品牌广告），同时按读者当前动作与是否独立传播允许合理例外（如 B2B 工程师在信息流靠核心规格选型的技术卡）；冷流量与红海竞争按需调用 `M-028`、`M-029`。 |
| **客观验收门禁 + 精确边界机检** | [references/copy-qa-gate.md](references/copy-qa-gate.md) · [scripts/qa_check.py](scripts/qa_check.py) | `QA-1` 增加**“买家只看这句会以为拿到什么”**防误购自检；`qa_check.py` 对电压/电流/型号/尺寸采用完整边界匹配（`10V` 不再误匹配 `110V`），不误伤 `seamless tubing` 等工程术语，并显式标明仅作格式与词表检查（`fact_claims_verified: false`）。 |
| **原生自由对照位（防案例腔）** | [references/writing.md](references/writing.md) §四 | 短标题、广告主标、视频开场钩子方向未定时，在 1–2 个案例推导角度外，由**零技能上下文的干净子代理**盲产 1 个原生角度；用户选中后只过 `QA-1`–`QA-5`，绝不修回套路腔。 |
| **实证声音母版库（中英分轨）** | [library/voices/README.md](library/voices/README.md) | 严禁凭空编造声音模板；严格按 `language`（`en` / `zh`）独立建卡防串味。已内置首套实证英文母版 `V-candid-product-en`（实采 Basecamp、Linear、Stripe 与 Marketing Examples），用户既有品牌规范始终优先。 |
| **中英检索、`--lang` 路由与原子演进** | [scripts/library.py](scripts/library.py) · [references/learning.md](references/learning.md) | 支持 CJK bi-gram 自然口语检索、`--lang en|zh` 语种精准过滤与 `preferred_markdown_path` 自动切卡（`cases/en/` vs `cases/`）、EPUB 章节定位、`apply-patch` 原子更新与 `feedback add`。 |
| **按需图字交接协议** | [references/writing.md](references/writing.md) §三 | 纯文字交付不附加冗余表单；需要搭配 [`art-direction-learning`](https://github.com/XavierCrea/art-direction-learning) 出图时，清晰交接「图字分工」「图内 vs 图外边界」与「硬保留项」。 |

### 2. 仓库即技能：平铺结构一览

```text
copywriting-learning/
├── SKILL.md                   # 技能主入口、按需分流与双语 --lang 路由（v1.5.3）
├── references/                # 按需加载指南（保持精简）
│   ├── writing.md             # 六大体裁防火墙、VoC、双语路由、图文交接与原生对照位
│   ├── copy-qa-gate.md        # QA-1–QA-5 客观验收红线、买家误解自检与 12 种渠道预设
│   ├── learning.md            # 拆书、拆案与实战反馈入库指南
│   ├── knowledge-contract.md  # Schema、证据分级与补丁格式规范
│   └── source-guide.md        # 来源核验与引证边界
├── library/                   # 双语可检索知识库（catalog.json r17）
│   ├── catalog.json           # 41 来源 · 35 方法 · 58 案例 · 1 反馈
│   ├── cases/ & cases/en/     # 58 组（116 份）中英双语案例卡片
│   └── voices/                # 实证声音母版（按语种分轨，含 V-candid-product-en）
├── scripts/
│   ├── library.py             # 中英检索（--lang en|zh）、批量 get、原子补丁与校验
│   └── qa_check.py            # 零依赖离线精确边界质检脚本（12 种体裁预设）
├── tests/                     # qa_check.py 边界与防误伤回归测试
├── docs/                      # 实战完整演练页（KOVA 64 一物六用 & B2B 展会跟进）
└── tools/                     # 翻译同步指纹校验（check_translations.py）与索引渲染
```

---

## 面向人群（Who Is This For）

| 角色 | 常见真实痛点 | 怎么用 `copywriting-learning` | 高频入口 |
| :--- | :--- | :--- | :--- |
| **DTC 品牌主 / 跨境电商与运营** | 同一款产品既要发极简品牌海报、又要跑信息流、拍短视频、写详情页，AI 动不动写串味还堆满 `Revolutionary / 黑科技` 套话。 | 用六大体裁防火墙把同一组核实事实拆成不同载体分寸，配合 `M-028` / `M-029` 定标红海阶段，交付前过 `qa_check.py`。 | 六大体裁写稿流 + `qa_check.py` |
| **B2B 外贸业务 / 工业品市场负责人** | 展会发完目录客户已读不回、客户砍价只会说“贵但质量好”、技术参数很强却写不成采购关心的价值。 | 调取布莱、休格曼、壳牌车队净收益账本与 Zebra 岗位动作案例，先诊断缺口、严守信件与附件分工、绝不编造参数。 | 症状路由 + 案例检索 |
| **文案策划 / 内容创作者 / 代理商** | 多轮改稿容易被固定模板带偏成“案例腔”；给客户提报缺少可溯源的方法与原著页码依据。 | 依托 6 本经典原著核验页码撑腰，短钩子保留「干净子代理原生自由对照位」保住鲜活度，出图时无缝交接 `art-direction-learning`。 | 经典案例库 + 原生对照位 |
| **AI 工作流与 Agent Skill 开发者** | 静态 Prompt 越堆越长、缺乏确定性验收门槛，也无法把实战反馈安全回写到知识库。 | 直接复用 `scripts/library.py`（CJK bi-gram + 原子 `apply-patch` + `feedback add`）与 `scripts/qa_check.py` 离线门禁。 | CLI 工具链 + `learning.md` |

---

## 知识库全景概览 (`catalog.json` `r17`)

全库通过 `learning_origin` 严格区分**经典原著典籍（`book_canon`）**、**外部实证与方法基准（`benchmark_study`）**、**实战共创拆解（`co_dissected_teardown`）**与**任务反馈（`task_feedback`）**，所有经典案例均区分原作观察、可迁移写法与现代 `QA-1`–`QA-5` 边界：

| 来源与分类 (`learning_origin`) | 已核阅的核心著作、研究与案例（共 `41` 项） | 提炼的方法（`35` 条）与双语案例（`58` 组 = `116` 份卡） |
| :--- | :--- | :--- |
| **Harry Dry《Marketing Examples》** (`benchmark_study`) | 实采核验 11 篇官网原文与 16 张关键配图（17 条精修、转化文案、形容词短论、八重修辞、5 篇冷邮件拆解、对话感指南与 Design Academy VoC 采集） | 净增 `M-032`–`M-035` · `4` 组双语案例（逐句排雷改写、单句八重修辞、B2B 冷邮件四模式、对话感与客户原话采集） |
| **Eugene M. Schwartz《Breakthrough Advertising》** (`book_canon`) | 2004 Boardroom 复刻版核验（Ch. 1–14 正文与跋完整，引言末约两页与索引缺失如实标 `partial_review`） | 净增 `M-028`–`M-031` + 增量升级 `M-005`/`006`/`009`/`012`/`019` · `4` 组高密度双语主题卡（五阶段认知与 Postum 重启、五阶段成熟度与机制破局、渐进共识/重定义/Collier 降价理由、媒介伪装/克制零形容词/架构重排） |
| **Joseph Sugarman《文案训练手册》** (`book_canon`) | 滑梯效应、买家提问序列、安装顾虑前置、单款聚焦、真实细节与试吃体验 | `M-001`–`M-006`、`M-016`–`M-019`、`M-022`–`M-023` · `13` 组双语案例（Fireball、DC-10、Magic Stat、瑞士军表、葡萄柚、秤重问询等） |
| **David Ogilvy《奥格威谈广告》** (`book_canon`) | 具象品质细节、定位连贯性、可查用信息广告、买家可重算净收益账本、服务实证、第二名挑战者定位 | `M-008`–`M-015` · `7` 组双语案例（劳斯莱斯、多芬、林索、壳牌车队油、沃勒斯、壳牌管道、爱维斯） |
| **Robert W. Bly《文案创作完全手册》** (`book_canon`) | 标题筛选读者、按具体工况收窄 B2B 卖点、审查真实数字的隐含主张、销售信与附件分工 | 关联 `M-002`/`M-003`/`M-011`–`M-015`/`M-019`/`M-023` · `4` 组双语案例（布莱克默泵、库存发货隐含主张、销售信回邮等） |
| **Robert Cialdini《影响力》** (`book_canon`) | 免费体验互惠、承诺一致性、同类人证言、权威身份匹配、真实稀缺与供应提前量 | `M-024` 及交易提案/信任方法 · `6` 组双语案例（免费试吃、街访见证、桑卡咖啡、牛肉供货通知、曲奇实验等） |
| **Steve Krug《Don't Make Me Think（第 3 版）》** (`book_canon`) | 删掉网页欢迎客套与压缩说明、首屏清晰定位、链接与标题一致、真实客服 FAQ | `M-025`–`M-026`（页面扫读与首屏微文案） |
| **VeryGoodCopy Micro-Lessons & 公开实证案例** (`benchmark_study`) | Eddie Shleyner 18 篇写作工艺短课 + Zebra × Saddle Creek B2B 仓储现代化白皮书 | `M-007`、`M-020`–`M-021` · `19` 组双语案例（亲历细节去 AI 腔、展示而非告知、微场景节奏、岗位动作证明等） |
| **街头共创实拍拆解** (`co_dissected_teardown`) | 2026 新一代小米 SU7「卡布里蓝」户外大牌与「蓝色慢游节」传播拆解 | `M-027` · `1` 组双语案例（颜色体感短句与跨触点信息分工） |

---

## 快速上手

### 安装与升级（与 `art-direction-learning` 完全一致，直接跟踪主分支）

仓库根目录即完整可用技能，直接 `git clone` 到 Agent 技能目录，日后 `git pull` 即可同步最新迭代（无需单独下载 Release 压缩包）：

```bash
# Antigravity 全局安装
git clone https://github.com/XavierCrea/copywriting-learning.git ~/.gemini/config/skills/copywriting-learning

# 项目级 / Codex 安装
git clone https://github.com/XavierCrea/copywriting-learning.git .agents/skills/copywriting-learning
```

内置检索、校验与质检脚本均仅依赖 Python 3.9+ 标准库，无需安装任何第三方包。

### 日常命令速查

在技能根目录（含 `SKILL.md`）运行：

```bash
# 1. 中英文自然口语检索（--brief 最省上下文，--lang en|zh 自动过滤语种并切卡）
python3 scripts/library.py search "冷邮件 没回复" --lang en --brief --limit 3
python3 scripts/library.py search "清醒 去黑话" --kind voices --lang en --brief

# 2. 批量调取方法（自动带出 linked_case_ids）与案例
python3 scripts/library.py get M-034 C-me-b2b-cold-email-patterns --lang en

# 3. 交付前跑客观质检门禁（支持 brand_ad / outdoor_short / meta_primary / editorial_long / video_hook / pdp_section / cold_email 等 12 种预设）
python3 scripts/qa_check.py --file draft.txt --preset brand_ad

# 4. 校验资料库完整性、文件存在性与 58 篇英文卡片同步指纹
python3 scripts/library.py validate --check-files
python3 tools/check_translations.py
```

### 与 `art-direction-learning` 组合联动

`copywriting-learning` 既可独立使用，也可与姊妹仓库 [`art-direction-learning`](https://github.com/XavierCrea/art-direction-learning) 协同：
- **`copywriting-learning`** 负责按六大体裁决定**说什么、克制掉什么、按什么顺序说**，并把关事实边界与客观机检；
- **[`art-direction-learning`](https://github.com/XavierCrea/art-direction-learning)** 承接**构图骨架、实拍/代码/AI 制作通道与视觉成图验收**。

[更新记录](CHANGELOG.md) · [维护指南](MAINTAINING.md) · [知识记录规范](references/knowledge-contract.md) · [问题反馈](https://github.com/XavierCrea/copywriting-learning/issues)
