# Maintaining Copywriting

[简体中文](MAINTAINING.md)

Start from a branch and try the change on a realistic writing task. Use a pull request to review the copy, supporting evidence, and deliverable before merging into `main`. [Open an issue or share feedback](https://github.com/XavierCrea/copywriting-learning/issues)

## Where to make changes

| To change | Edit |
| --- | --- |
| When the skill is used or how it works overall | [SKILL.md](SKILL.md) |
| How the skill finds cases, drafts, checks QA, and records feedback | [references/](references) |
| Sources, methods, cases, and feedback | [catalog.json](library/catalog.json) |
| Empirical voice samples | [voices/](library/voices/README.md) |
| English case analysis and writing craft | [English case pages](library/cases/en) |
| English case titles and ways to use them | [English case index](library/README.en.md) |

Keep case and method IDs stable. For a reviewed catalog update, run `python3 scripts/library.py apply-patch --file patch.json --check-files` from the repository root. The tool updates the version of each changed record and the catalog revision. Include the source, `channels`, conditions of use, and scope of the evidence. [Record and patch format in Chinese](references/knowledge-contract.md)

## Validate the catalog and translation sync

After editing the catalog or case pages, run the following commands from the repository root:

```bash
python3 scripts/library.py validate --check-files
python3 tools/check_translations.py
```

English pages are authored separately and are never overwritten by the renderer. After changing a case or a referenced source/method, review its English page against the updated record, preserve evidence limits, and check the wording of its practice (including `## English writing craft`). Keep reconstructed English distinct from verified quotations. Then acknowledge only the reviewed case:

```bash
python3 tools/check_translations.py --record C-fireball-question-sequence
python3 tools/check_translations.py
```

The translation manifest fingerprints the case and its referenced sources/methods, plus the English page. Checks fail for missing, extra, or changed pages and stale source records. Acknowledgement records review; it does not translate or verify the prose automatically. Update the English index's title, writing technique, and link when its case changes. Try a search that should find the affected case and open the links. Update both versions of the homepage when the skill's capabilities change.

## Ongoing updates (aligned with `art-direction-learning`)

This repository evolves directly on `main` without separate GitHub Releases or release archives. For notable capability or library updates, bump the version in `SKILL.md`, update both homepages and changelogs, and push to `main` so users stay current via `git pull`. [English changelog](CHANGELOG.en.md) · [Chinese changelog](CHANGELOG.md)
