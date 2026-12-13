#!/usr/bin/env python3
"""Unit tests for google-flow-prompt validator, token/syllable estimators, and package tooling."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "skills" / "google-flow-prompt" / "scripts"
FIXTURES_PATH = ROOT / "tests" / "fixtures" / "cases.json"

sys.path.insert(0, str(SCRIPTS_DIR))
import check_flow_prompt as checker  # noqa: E402


class TestCheckFlowPromptFixtures(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cases = json.loads(FIXTURES_PATH.read_text(encoding="utf-8"))

    def test_minimum_fixture_count(self) -> None:
        self.assertGreaterEqual(len(self.cases), 28)

    def test_all_fixture_cases(self) -> None:
        for case in self.cases:
            with self.subTest(case=case["id"]):
                res = checker.check_document(
                    case["text"],
                    model=case.get("model", "auto"),
                    fmt=case.get("format", "auto"),
                    pace=case.get("pace", "normal"),
                    raw=case.get("raw", False),
                    strict=case.get("strict", False),
                    expect_stop=case.get("expect_stop", "none"),
                    tier=case.get("tier", "auto"),
                )
                self.assertEqual(
                    res["exit_code"],
                    case["expected_exit"],
                    f"{case['id']}: got exit={res['exit_code']} findings={res['findings']}",
                )
                if "expected_kind" in case:
                    self.assertEqual(res["response_kind"], case["expected_kind"], case["id"])
                if "expected_codes" in case:
                    got_codes = {f["code"] for f in res["findings"]}
                    for code in case["expected_codes"]:
                        self.assertIn(code, got_codes, f"{case['id']}: missing {code} in {got_codes}")


class TestEstimatorsAndEdgeCases(unittest.TestCase):
    def test_bpe_estimator_disjoint_and_non_ascii(self) -> None:
        # Pure JSON punctuation must not be double-counted in ASCII bucket
        self.assertEqual(checker.estimate_bpe_tokens("{}"), 2)
        # Non-ASCII/non-Thai (emoji) must count > 0
        self.assertGreaterEqual(checker.estimate_bpe_tokens("🎬🎥"), 2)
        # Thai weighting ~0.65/char
        self.assertEqual(checker.estimate_bpe_tokens("สวัสดีครับ"), 7)

    def test_thai_syllable_estimator_controls(self) -> None:
        # Golden 55-char 8s dialogue should pass 8s normal ceiling (<=22 syl / <=60 chars)
        golden = "ถ้วยดินเผาใบนี้ปั้นมือทีละใบ ผิวเรียบจับสบายมือมากเลยค่ะ"
        syl, tchars = checker.estimate_thai_syllables(golden)
        self.assertEqual(tchars, 55)
        self.assertLessEqual(syl, 22)
        # Implicit-vowel Thai words should produce non-zero realistic syllable estimates
        imp_syl, _ = checker.estimate_thai_syllables("คนจนกินนม")
        self.assertGreaterEqual(imp_syl, 3)

    def test_lure_regex_positive_and_negative_matrix(self) -> None:
        positives = [
            "กับดักล่อ",
            "หลอกล่อ",
            "ล่อซื้อ",
            "ล่อลวง",
            "ล่อตา",
            "ล่อนก",
            "ตัวล่อ",
            "เหยื่อล่อ",
            "ล่อปลา",
            "จับล่อ",
        ]
        negatives = [
            "คล่องมือ",
            "คล่องตัว",
            "คล่องแคล่ว",
            "กล่อง",
            "ปล่องไฟ",
            "กล่อมเด็ก",
            "ปล่อยมือ",
            "ล่องเรือ",
            "ล่องหน",
            "หล่อมาก",
            "หล่อน",
            "ล่อเลี้ยง",
        ]
        for word in positives:
            masked = checker.mask_compounds(word, checker.BENIGN_LURE_COMPOUNDS)
            self.assertIsNotNone(checker.VEO_LURE_RE.search(masked), f"False negative on {word}")
        for word in negatives:
            masked = checker.mask_compounds(word, checker.BENIGN_LURE_COMPOUNDS)
            self.assertIsNone(checker.VEO_LURE_RE.search(masked), f"False positive on {word}")

    def test_cli_stdin_json_and_strict_escalation(self) -> None:
        sample = (
            "ก่อนกดสร้างบน Flow: ตรวจ Settings -> ปิด Return silent videos\n\n"
            "**ช็อต 1 · Omni Flash 1.2 · 16:9 · 8s**\n"
            "```text\n"
            "Subject & Action: Barista pouring coffee.\n"
            "Audio: Man says: \"เปิดมายี่สิบหนึ่งปีแล้ว\"\n"
            "In a single continuous shot, no scene cuts. No subtitles.\n"
            "```\n"
        )
        proc_warn = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "check_flow_prompt.py"), "-", "--json"],
            input=sample,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc_warn.returncode, 1)
        payload = json.loads(proc_warn.stdout)
        self.assertEqual(payload["warn_count"], 1)
        self.assertEqual(payload["spec_policy_errors"][0]["code"], "THAI_SPEECH_ET_RULE")

        proc_strict = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "check_flow_prompt.py"), "-", "--strict"],
            input=sample,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc_strict.returncode, 2)

    def test_realism_tier_parsing_and_guardrails(self) -> None:
        # Nano Banana Pro must not falsely parse as tier="pro"; Thai "วิดีโอ" must not parse as tier="good"
        nbp_doc = (
            "**ภาพต้นวิดีโอ · Nano Banana Pro · Still · 9:16**\n"
            "```text\n"
            "28-year-old Thai woman standing at a wooden desk in warm daylight, 26mm smartphone lens.\n"
            "```\n"
        )
        res_nbp = checker.check_document(nbp_doc)
        self.assertEqual(res_nbp["blocks"][0]["tier"], "unspecified")
        self.assertIn("DEPRECATED_NANO_BANANA_PRO", {f["code"] for f in res_nbp["findings"]})

        # Destructive quality words inside Avoid: must never false-trigger REALISM_DESTRUCTIVE_QUALITY_CUE
        avoid_blurry_doc = (
            "ก่อนกดสร้างบน Flow: ตรวจ Settings -> ปิด Return silent videos\n\n"
            "**ช็อต 1 · Veo 3.1 Lite · Ingredients · มือสมัครเล่น · 9:16 · 8s** (แนบ: ตัวละคร 1)\n"
            "```text\n"
            "Subject & Action: Attached Character 1 lifting a 14 cm tumbler with a casual smile.\n"
            "Scene & Light: Tidy everyday wooden home desk with mixed overhead LED and window light.\n"
            "Camera: Slightly off-center 26mm smartphone handheld shot, deep focus, natural handheld micro-sway.\n"
            "Audio: Friendly 28-year-old Thai woman voice says: \"แก้วใบนี้จับถนัดมือดีมากเลยค่ะ\" SFX: soft tap. Ambient: indoor air.\n"
            "Avoid: subtitles, captions, blurry, watermark, logo\n"
            "```\n"
        )
        res_avoid = checker.check_document(avoid_blurry_doc, strict=True)
        self.assertEqual(res_avoid["exit_code"], 0, res_avoid["findings"])
        self.assertEqual(res_avoid["blocks"][0]["tier"], "amateur")

        # CLI --tier amateur flags studio/cinema polish with Exit 1 (Exit 2 under --strict)
        polished_shot = (
            "ก่อนกดสร้างบน Flow: ตรวจ Settings -> ปิด Return silent videos\n\n"
            "**ช็อต 1 · Veo 3.1 Lite · Ingredients · 9:16 · 8s** (แนบ: ตัวละคร 1)\n"
            "```text\n"
            "Subject & Action: Attached Character 1 presenting a 14 cm tumbler smoothly.\n"
            "Scene & Light: Clean studio lighting with three-point lighting setup.\n"
            "Camera: 50mm lens, shallow depth of field, slow dolly-in.\n"
            "Audio: Warm Thai woman voice says: \"แก้วใบนี้ดีมากเลยค่ะ\" SFX: soft tap. Ambient: indoor air.\n"
            "Avoid: subtitles, captions, on-screen text, watermark, logo\n"
            "```\n"
        )
        proc_warn = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "check_flow_prompt.py"), "-", "--tier", "amateur", "--json"],
            input=polished_shot,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc_warn.returncode, 1)
        payload = json.loads(proc_warn.stdout)
        self.assertIn("REALISM_TIER_POLISH_CONFLICT", {f["code"] for f in payload["findings"]})

        proc_strict = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "check_flow_prompt.py"), "-", "--tier", "amateur", "--strict"],
            input=polished_shot,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc_strict.returncode, 2)

    def test_validate_package_and_gemini_export(self) -> None:
        v = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_package.py")],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(v.returncode, 0, v.stdout + v.stderr)

        e = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "export_gemini_skill.py"), "--check"],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(e.returncode, 0, e.stdout + e.stderr)


if __name__ == "__main__":
    unittest.main()
