"""S2b offline citation and status consistency, not scientific validation."""
import json
from pathlib import Path
import unittest

R = Path(__file__).resolve().parents[1] / "research"
REGISTER = json.loads((R / "R16T-S2b-source-register.json").read_text(encoding="utf-8"))
PRIOR = json.loads((R / "R16S-S2-source-register.json").read_text(encoding="utf-8"))
REPORT = (R / "R16T-S2b-formal-prior-art.md").read_text(encoding="utf-8")


class S2bRegisterTests(unittest.TestCase):
    def test_new_and_revisited_sources(self):
        previous = {s["id"] for s in PRIOR["sources"]}
        current = {s["id"] for s in REGISTER["sources"]}
        self.assertEqual(len(current), len(REGISTER["sources"]))
        self.assertEqual(len(current - previous), 7)
        self.assertEqual(current & previous, {"L07"})
        self.assertEqual(len(previous | current), 20)
        for source in REGISTER["sources"]:
            self.assertIn(source["id"], REPORT)
            self.assertIn(source["url"], REPORT)
            self.assertTrue(source["access"])

    def test_scope_and_access_limits(self):
        self.assertTrue(REGISTER["queries"])
        self.assertTrue(REGISTER["deferred"])
        self.assertTrue(any("502" in s["access"] for s in REGISTER["sources"]))
        for key in ("systematic_review_completed", "independent_review_completed",
                    "external_solver_executed"):
            self.assertFalse(REGISTER[key])

    def test_no_confirmatory_promotion(self):
        self.assertEqual(REGISTER["H1_confirmatory_samples"], 0)
        self.assertFalse(REGISTER["sealed_families_accessed"])
        s1 = json.loads((R / "R16R-S1-status.json").read_text(encoding="utf-8"))
        self.assertEqual(s1["H1"]["status"], "DRAFT_NOT_PREREGISTERED")
        self.assertEqual(s1["H1"]["confirmatory_samples"], 0)


if __name__ == "__main__":
    unittest.main()
