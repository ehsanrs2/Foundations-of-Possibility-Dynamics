"""S3 ledger integrity only, not novelty or independent review validation."""
import json
from pathlib import Path
import unittest

R = Path(__file__).resolve().parents[1] / "research"
LEDGER = json.loads((R / "R16U-S3-disposition.json").read_text(encoding="utf-8"))
REPORT = (R / "R16U-S3-novelty-disposition.md").read_text(encoding="utf-8")
TEMPLATE = (R / "R16U-S3-review-response-template.md").read_text(encoding="utf-8")

class S3DispositionTests(unittest.TestCase):
    def test_decisions_traceable(self):
        items = LEDGER["items"]
        self.assertEqual([x["id"] for x in items],
                         [f"D{i:02}" for i in range(1, 9)])
        source_ids = {s["id"] for name in LEDGER["source_registers"]
                      for s in json.loads((R / name).read_text(encoding="utf-8"))["sources"]}
        self.assertEqual(len(source_ids), 20)
        for item in items:
            self.assertIn(item["id"], REPORT)
            self.assertTrue(item["boundary"] and item["exit"])
            self.assertTrue(set(item["antecedents"]) <= source_ids)
            for name in item["evidence"]:
                self.assertTrue((R / name).is_file(), name)

    def test_unproven_claims_not_promoted(self):
        items = {x["id"]: x for x in LEDGER["items"]}
        self.assertEqual(items["D03"]["disposition"], "PAUSE_CONFIRMATORY_PREPARATION")
        self.assertEqual(items["D04"]["disposition"], "PAUSE_ADAPTIVE_TUNING")
        self.assertEqual(items["D06"]["category"], "NOVELTY_CANDIDATE")
        self.assertEqual(items["D06"]["disposition"], "REVIEW_BEFORE_PROSPECTIVE_PROTOCOL")
        self.assertEqual(items["D08"]["category"], "UNSUPPORTED")
        for key in ("independent_review_completed", "systematic_review_completed",
                    "scientific_novelty_established", "external_solver_executed"):
            self.assertFalse(LEDGER[key])

    def test_historical_firewall_and_open_issues(self):
        prior = json.loads((R / "R16R-S1-status.json").read_text(encoding="utf-8"))
        self.assertEqual(LEDGER["H1"], prior["H1"])
        self.assertEqual(LEDGER["open_issues"], [3, 8, 9, 10, 11, 12])
        self.assertEqual(LEDGER["book_version"], "0.2_UNCHANGED")
        for item in LEDGER["items"]:
            self.assertIn("| " + item["id"] + " | | | |", TEMPLATE)

if __name__ == "__main__":
    unittest.main()
