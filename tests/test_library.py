#!/usr/bin/env python3
"""Regression tests for scripts/library.py evidence validation, channel coverage, and bilingual routing."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import library  # noqa: E402


class TestLibrary(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.root = REPO_ROOT / "library"
        cls.data = json.loads((cls.root / "catalog.json").read_text(encoding="utf-8"))

    def test_unbacked_field_validated_is_rejected(self) -> None:
        mutated = deepcopy(self.data)
        mutated["methods"][0]["evidence_stage"] = "field_validated"
        mutated["methods"][0]["validation_refs"] = []
        errors, _ = library.validate(self.root, mutated, check_files=False)
        self.assertTrue(any("field_validated" in err for err in errors), msg=errors)

        feedback_by_id = {f["id"]: f for f in mutated["feedback"]}
        self.assertEqual(
            library.infer_evidence_stage(mutated["methods"][0], "methods", feedback_by_id),
            "source_verified",
        )

    def test_all_cases_have_channels_and_email_filter_finds_bly(self) -> None:
        missing = [c["id"] for c in self.data["cases"] if not c.get("channels")]
        self.assertEqual(missing, [])

        res = library.search_catalog(
            self.root,
            self.data,
            query="sales letter brochure",
            kind="cases",
            limit=5,
            channel_filter="email",
            brief=True,
        )
        ids = [r["id"] for r in res["results"]]
        self.assertIn("C-bly-sales-letter-brochure-reply", ids)

    def test_get_distinguishes_readable_english_card_from_verified_original_quotes(self) -> None:
        sanka = library.get_records(self.root, self.data, ["C-cialdini-sanka-authority"], lang_filter="en")["record"]
        self.assertEqual(sanka["language"], "en_translated")
        self.assertFalse(sanka["has_verified_original_english"])
        self.assertEqual(sanka["preferred_markdown_path"], "cases/en/C-cialdini-sanka-authority.md")

        rolls = library.get_records(self.root, self.data, ["C-rolls-royce-specific-detail"], lang_filter="en")["record"]
        self.assertEqual(rolls["language"], "en")
        self.assertTrue(rolls["has_verified_original_english"])

    def test_lang_zh_filter_only_returns_native_chinese_cases(self) -> None:
        res_en = library.search_catalog(
            self.root, self.data, query="Rolls-Royce", kind="cases", limit=5, lang_filter="zh", brief=True
        )
        self.assertEqual(res_en["total_matches"], 0)

        res_zh = library.search_catalog(
            self.root, self.data, query="小米 蓝色", kind="cases", limit=5, lang_filter="zh", brief=True
        )
        self.assertEqual([r["id"] for r in res_zh["results"]], ["C-xiaomi-su7-2026-capri-blue-billboard-copy"])


if __name__ == "__main__":
    unittest.main()
