"""S6a review-ledger consistency only; not scientific or code-defect validation."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "research"
LEDGER = json.loads((R / "R16X-S6a-findings.json").read_text(encoding="utf-8"))
REPORT = (R / "R16X-S6a-critical-audit.md").read_text(encoding="utf-8")

class S6aReviewTests(unittest.TestCase):
    def test_findings_have_traceable_locations_and_acceptance(self):
        findings = LEDGER["findings"]
        self.assertEqual([x["id"] for x in findings],
                         [f"RT{i:02}" for i in range(1, 13)])
        self.assertEqual({x["lens"] for x in findings}, set("ABCDE"))
        for x in findings:
            self.assertTrue((ROOT / x["path"]).is_file(), x["path"])
            self.assertTrue(x["location"] and x["acceptance"])
            self.assertIn(x["id"], REPORT)
            self.assertEqual(x["state"], "OPEN")
        self.assertEqual(sum(x["severity"] == "HIGH" for x in findings), 9)

    def test_review_is_not_independent_or_confirmatory(self):
        self.assertEqual(LEDGER["classification"],
                         "SINGLE_ASSISTANT_MULTI_LENS_INTERNAL_REVIEW_NOT_INDEPENDENT")
        for key in ("reviewers_independent", "reviewer_invited",
                    "independent_review_completed", "scientific_novelty_established"):
            self.assertFalse(LEDGER[key])
        prior = json.loads((R / "R16U-S3-disposition.json").read_text(encoding="utf-8"))
        self.assertEqual(LEDGER["H1"], prior["H1"])
        self.assertEqual(LEDGER["open_issues"], prior["open_issues"])

if __name__ == "__main__":
    unittest.main()
