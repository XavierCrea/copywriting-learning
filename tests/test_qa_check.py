#!/usr/bin/env python3
"""Regression tests for scripts/qa_check.py boundary matching, engineering-term handling, and verdict honesty."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
QA_SCRIPT = REPO_ROOT / "scripts/qa_check.py"


def run_qa(text: str, *extra_args: str) -> tuple[int, dict]:
    proc = subprocess.run(
        [sys.executable, str(QA_SCRIPT), "--text", text, *extra_args],
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.returncode, json.loads(proc.stdout)


class TestQaCheck(unittest.TestCase):
    def test_require_voltage_does_not_match_substring(self) -> None:
        code, res = run_qa("Connect to a 110V supply.", "--require", "10V", "--strict")
        self.assertEqual(code, 1)
        self.assertEqual(res["status"], "FAIL")

        code_ok, res_ok = run_qa("Connect to a 10V supply.", "--require", "10V", "--strict")
        self.assertEqual(code_ok, 0)
        self.assertEqual(res_ok["status"], "PASS")

    def test_require_current_and_model_boundaries(self) -> None:
        code_a, res_a = run_qa("Rated at 115A continuous.", "--require", "15A", "--strict")
        self.assertEqual(code_a, 1)
        self.assertEqual(res_a["status"], "FAIL")

        code_ah, res_ah = run_qa("15Ah lithium pack.", "--require", "15A", "--strict")
        self.assertEqual(code_ah, 1)
        self.assertEqual(res_ah["status"], "FAIL")

        code_m, res_m = run_qa("Uses M30 bolts.", "--require", "M3", "--strict")
        self.assertEqual(code_m, 1)
        self.assertEqual(res_m["status"], "FAIL")

        code_dec, res_dec = run_qa("Weight is 10.5 kg.", "--require", "10", "--strict")
        self.assertEqual(code_dec, 1)
        self.assertEqual(res_dec["status"], "FAIL")

    def test_require_unit_adjacent_to_cjk_matches(self) -> None:
        code, res = run_qa("64mm红钛刀，400W伺服。", "--require", "64mm", "400W", "--strict")
        self.assertEqual(code, 0)
        self.assertEqual(res["status"], "PASS")

        code_bad, res_bad = run_qa("164mm红钛刀，1400W伺服。", "--require", "64mm", "400W", "--strict")
        self.assertEqual(code_bad, 1)
        self.assertEqual(res_bad["status"], "FAIL")

    def test_forbid_does_not_false_trigger_on_superstring(self) -> None:
        code, res = run_qa("Connect to a 110V supply.", "--forbid", "10V", "--strict")
        self.assertEqual(code, 0)
        self.assertEqual(res["status"], "PASS")

    def test_engineering_seamless_tubing_not_flagged_while_marketing_slop_is(self) -> None:
        _, res_eng = run_qa("Use seamless tubing for high-pressure lines.")
        self.assertEqual(res_eng["status"], "PASS")
        self.assertEqual(res_eng["warnings"], [])

        _, res_slop = run_qa("A seamless experience that seamlessly elevates your workflow.")
        self.assertEqual(res_slop["status"], "WARN")
        gates = {w["gate"] for w in res_slop["warnings"]}
        self.assertIn("QA-4", gates)

    def test_unverified_promise_verdict_is_explicitly_format_only(self) -> None:
        _, res = run_qa("Ships tomorrow.")
        self.assertEqual(res["status"], "PASS")
        self.assertEqual(res["check_scope"], "format_and_lexicon_only")
        self.assertFalse(res["fact_claims_verified"])
        self.assertIn("尚未核验", res["verdict"])


if __name__ == "__main__":
    unittest.main()
