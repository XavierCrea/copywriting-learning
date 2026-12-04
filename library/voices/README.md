# 实证声音与语域母版库 (`library/voices/`)

本目录用于沉淀**有真实优秀文本与可追溯来源支撑**的商业声音母版（Voice & Register Archetypes），采用**按「语言气质与句式节奏」分类**（而非按行业赛道硬切）的架构，实现 **六大体裁防火墙 × 案例说服策略 × 实证声音母版（本目录）** 三轴正交解耦。

> **语种分轨原则（双语通用、互不串味）**：`copywriting-learning` 本身面向中英文商业写作与双语使用者通用；但“声音母版”直接控制具体语种的句式节奏、停顿与选词肌理，因此本目录严格按 `language`（`"en"` / `"zh"`）独立建卡与检索（`--kind voices --lang en|zh`）。写英文文案时只对齐 `language: "en"` 英文原生母版，写中文文案时不硬套英文母版句式，反之亦然。

> **状态说明**：本目录持续按需沉淀真实一手样本（宁缺毋滥）；对暂无对应语种母版的场景，平时写稿依托「六大体裁防火墙 + 案例库 + 真隔离原生自由对照位」即可自然运作。

---

## 实证入库铁律（绝不空想编造）

1. **禁止模型凭先验记忆空想撰写母版**：每一份入库的声音母版必须基于**用户实际收集的优秀品牌广告合集、真实官网/邮件/专栏原文样本**提炼，并逐条附带可追溯来源与真实原句观察，严禁拍脑袋编造通用模板。
2. **严格证据分级**：
   - `source_verified`：已逐句拆解真实品牌原文样本（至少 3–5 句代表性原话），提炼出可复现的句式、用词与留白规律；
   - `user_endorsed`：已在用户项目或对话中获用户认可或采用；
   - `field_validated`：已在真实投放、邮件回复或转化场景中获得验证结果。
3. **三轴正交解耦（支持单手法借用，绝不覆盖品牌规范）**：
   - 声音母版只管**口吻、句长节奏、用词温度与修辞克制度**；体裁边界由 `references/writing.md` 管理，客观底线由 `references/copy-qa-gate.md` 把关；
   - 调用时可整体参考，也可只借用其中某一项节奏手法；**用户本轮明确提供的品牌手册或过往定稿永远优先**。

---

## 待实证扩展的语言气质象限（按需收集，宁缺毋滥）

以下 5 个象限仅作为未来收集真实样本时的分类雷达，不设硬性配额，遇到真正让你眼前一亮的真实案例再按 [_TEMPLATE.md](_TEMPLATE.md) 拆解入库：

| 语言气质象限 | 核心句式与用词特征 | 现实世界灵感雷达（待收集真实原稿） | 已入库母版 |
| :--- | :--- | :--- | :--- |
| **1. 极简体感派**<br>*Restrained Sensory* | 极短句、极少形容词，用一个可感知的物理细节或节奏定调 | Apple 官网大字、KINTO、小米 SU7 户外 | *(空位，待实证)* |
| **2. 机智反差 / 自嘲派**<br>*Sharp Wit & Contrast* | 主动说大实话、反讽或颠覆常识，一口气破除硬广防备 | DDB 经典大众甲壳虫、Oatly 包装、IKEA 海报、Avis | *(空位，待实证)* |
| **3. 清醒产品官派**<br>*Candid Product Voice* | 像聪明同行在白板前讲道理，去黑话、直指行业荒谬痛点 | Basecamp (37signals)、Linear、Stripe | [`V-candid-product-en`](V-candid-product-en.md) (`en` · `source_verified`) |
| **4. 冷静工程实证派**<br>*Precision Technical* | 工况 + 动作 + 清晰边界，零情绪修饰，靠精确赢得专业信任 | McMaster-Carr、Keysight、Fluke、Zebra | *(空位，待实证)* |
| **5. 温润叙事散文派**<br>*Editorial Narrative* | 有呼吸感、有具体时间地点人物，不催单但让人产生向往 | Aesop、Patagonia、Monocle | *(空位，待实证)* |

---

## 检索与登记方式

入库新声音母版后，同步在 [voices.json](voices.json) 登记元数据，即可通过 CLI 检索与校验：

```bash
python3 scripts/library.py search "极简 体感" --kind voices --brief
python3 scripts/library.py get V-<voice-id>
python3 scripts/library.py validate --check-files
```
