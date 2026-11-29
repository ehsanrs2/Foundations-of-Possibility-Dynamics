"""Offline provenance and scope checks; no network or independent review."""
import json
from pathlib import Path
import unittest

R = Path(__file__).resolve().parents[1] / "research"
REGISTER = json.loads((R / "R16S-S2-source-register.json").read_text(encoding="utf-8"))
REPORT = (R / "R16S-S2a-literature-comparison.md").read_text(encoding="utf-8")

class S2SourceTests(unittest.TestCase):
    def test_unique_selected_sources_and_citations(self):
        sources = REGISTER["sources"]
        self.assertEqual(len(sources), 13)
        self.assertEqual(len({s["id"] for s in sources}), 13)
        self.assertEqual(len({s["url"] for s in sources}), 13)
        for s in sources:
            self.assertIn(s["id"], REPORT)
            self.assertIn(s["url"], REPORT)
            self.assertTrue(s["access"])
            self.assertTrue(s["relevance"])

    def test_retrieval_limits_are_explicit(self):
        self.assertTrue(any("OPEN_403" in s["access"] for s in REGISTER["sources"]))
        self.assertGreater(len(REGISTER["queries"]), 10)
        self.assertTrue(REGISTER["deferred"])
        self.assertFalse(REGISTER["systematic_review_completed"])
        self.assertFalse(REGISTER["independent_review_completed"])

    def test_no_confirmation(self):
        self.assertEqual(REGISTER["H1_confirmatory_samples"], 0)
        self.assertFalse(REGISTER["sealed_families_accessed"])
        s1 = json.loads((R / "R16R-S1-status.json").read_text(encoding="utf-8"))
        self.assertEqual(s1["H1"]["status"], "DRAFT_NOT_PREREGISTERED")
        self.assertEqual(s1["H1"]["confirmatory_samples"], 0)

if __name__ == "__main__":
    unittest.main()
