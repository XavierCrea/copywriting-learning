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

    def test_engineering_unit_is_case_sensitive(self) -> None:
        code_ma_bad, res_ma_bad = run_qa("Standby current is 20MA.", "--require", "20mA", "--strict")
        self.assertEqual(code_ma_bad, 1)
        self.assertEqual(res_ma_bad["status"], "FAIL")

        code_ma_ok, res_ma_ok = run_qa("Standby current is 20mA.", "--require", "20mA", "--strict")
        self.assertEqual(code_ma_ok, 0)
        self.assertEqual(res_ma_ok["status"], "PASS")

        code_mw_bad, _ = run_qa("Idle draw under 5MW.", "--require", "5mW", "--strict")
        self.assertEqual(code_mw_bad, 1)

        code_ohm_bad, _ = run_qa("Internal resistance 10MΩ.", "--require", "10mΩ", "--strict")
        self.assertEqual(code_ohm_bad, 1)

        code_ohm_ok, _ = run_qa("Internal resistance 10mΩ.", "--require", "10mΩ", "--strict")
        self.assertEqual(code_ohm_ok, 0)

    def test_signed_numeric_parameter_boundary(self) -> None:
        for bad_text in ("Output: -10V", "Output: (−10V)", "输出-10V保护"):
            code_bad, res_bad = run_qa(bad_text, "--require", "10V", "--strict")
            self.assertEqual(code_bad, 1, msg=bad_text)
            self.assertEqual(res_bad["status"], "FAIL", msg=bad_text)

        code_range, _ = run_qa("Supports 5-10V input range.", "--require", "10V", "--strict")
        self.assertEqual(code_range, 0)

        code_neg_ok, _ = run_qa("Negative rail −10V regulated.", "--require=-10V", "--strict")
        self.assertEqual(code_neg_ok, 0)

        code_neg_bad, _ = run_qa("Positive rail 10V regulated.", "--require=-10V", "--strict")
        self.assertEqual(code_neg_bad, 1)

    def test_plain_english_require_remains_case_insensitive(self) -> None:
        code, res = run_qa("Start a Free Trial with no card required.", "--require", "free trial", "--strict")
        self.assertEqual(code, 0)
        self.assertEqual(res["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
