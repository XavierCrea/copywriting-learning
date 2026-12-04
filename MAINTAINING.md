# 如何维护 Copywriting

[English](MAINTAINING.en.md)

本项目按版本发布。想法或反馈可以先记在 GitHub Issues。准备修改时，新建一个分支，按具体任务试用。确认写法、证据和交付符合预期后，再通过 Pull Request 合并到 `main`。这样每次更新的差异都能单独查看。 [项目反馈](https://github.com/XavierCrea/copywriting-learning/issues)

## 改哪里

| 改动 | 文件 |
| --- | --- |
| 改技能的适用范围、入口或整体流程 | [SKILL.md](SKILL.md) |
| 改选案例、写稿、质检或归档的详细要求 | [references/](references) |
| 新增或修订来源、写作方法、案例和反馈 | [catalog.json](library/catalog.json) |
| 沉淀实证声音母版 | [voices/](library/voices/README.md) |

案例和方法应保留已有编号。确认补丁内容后，在仓库根目录运行 `python3 scripts/library.py apply-patch --file patch.json --check-files`。脚本递增变更记录的版本和资料库版本。记录应写清来源、适用条件、适用渠道（`channels`）及证据范围。[知识记录和补丁格式](references/knowledge-contract.md)

## 核验资料库与翻译同步

改好 `catalog.json` 或中英文案例页后，在仓库根目录运行下面的命令：

```bash
python3 scripts/library.py validate --check-files
python3 tools/check_translations.py
```

英文案例页独立编写，生成脚本不会覆盖。修改案例或其关联来源、方法后，对照新记录审核英文页，同时检查英文表达练习（含 `## English writing craft` 章节）；自拟英文不能标成原广告引文。只对已审核的案例记录同步状态：

```bash
python3 tools/check_translations.py --record C-fireball-question-sequence
python3 tools/check_translations.py
```

同步清单记录案例、关联来源与方法，以及英文页面的指纹。缺页、多余页面、页面改动未审核或来源变化都会使检查失败。记录同步状态本身不会自动翻译或验证文字质量。

提交前看一遍改动，试检索一个受影响的关键词并打开相应的案例链接。新增或修订案例时，同步更新中英文索引的题名、用法与链接。有重要能力变化时，更新中英文首页。[英文案例索引](library/README.en.md)

## 持续更新（与 `art-direction-learning` 一致）

本仓库直接通过 `main` 分支持续演进，不再单独制作 GitHub Release 或发布压缩包。重大能力或知识库升级时，同步更新 `SKILL.md` 中的版本号、中英文首页与更新记录后推送 `main`，用户直接 `git pull` 即可升级。[中文更新记录](CHANGELOG.md) · [英文更新记录](CHANGELOG.en.md)
