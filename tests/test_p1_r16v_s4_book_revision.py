"""Editorial traceability checks, not scientific validation."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "research"
B = ROOT / "book"

def load(name):
    return json.loads((R / name).read_text(encoding="utf-8"))

class BookV03Tests(unittest.TestCase):
    def test_revision_and_historical_firewall(self):
        m = load("R16V-S4-book-revision.json")
        p = load("R16U-S3-disposition.json")
        self.assertEqual(m["version"], "0.3")
        self.assertEqual(m["status"], "UNREVIEWED_EDITORIAL_DRAFT")
        self.assertEqual(m["H1"], p["H1"])
        self.assertEqual(m["open_issues"], p["open_issues"])
        self.assertFalse(m["independent_review_completed"])
        self.assertFalse(m["scientific_novelty_established"])
        self.assertEqual(m["new_scientific_experiments"], 0)
        self.assertEqual(m["historical_book"]["version"], "0.2")
        self.assertEqual(set(m["historical_book"]["blobs"]),
                         {"book/" + p.name for p in B.glob("*.md")})
        self.assertTrue(all(len(v)==40 for v in m["historical_book"]["blobs"].values()))
        self.assertIn(m["historical_book"]["commit"], (B/"index.md").read_text())

    def test_release_metadata(self):
        self.assertIn("v0.3", (B/"index.md").read_text())
        self.assertIn("v0.3", (ROOT/"README.md").read_text())
        self.assertIn("۰٫۳", (ROOT/"README.fa.md").read_text())
        build = (ROOT/"scripts/build_book.sh").read_text()
        self.assertEqual(build.count("Working scientific monograph v0.3"), 2)
        self.assertIn("glossary.md", build)

    def test_scores_preserved(self):
        chapter = (B/"06-experimental-design.md").read_text()
        r8 = load("R8-development-summary-seed20261101.json")
        self.assertIn(f'{r8["baseline_brier_expected_mean"]:.12f}', chapter)
        self.assertEqual(r8["baseline_brier_expected_mean"],
                         r8["baseline_plus_r1_brier_expected_mean"])
        r11 = load("R11-unknown-time-prediction-results-20261102.json")
        for arm in ("raw", "standard_dp"):
            self.assertIn(f'{r11["results"][arm]["prediction"]["mean_expected_brier"]:.12f}', chapter)
        r12 = load("R12-cross-grammar-results-20261102.json")
        for arm in ("interaction","state_dp"):
            self.assertIn(f'{r12["runs"][arm]["result"]["mean_expected_brier"]:.12f}', chapter)
        for run in load("R16Q-GOG2a-CI-summary-20261128.json")["runs"]:
            for arm, scores in run["report"]["comparison"].items():
                self.assertIn(f'{scores["cpu_ms"]:.6f}', chapter)
            c = run["report"]["comparison"]
            self.assertGreater(c["adaptive_components"]["cpu_ms"],
                               c["goalwise_index"]["cpu_ms"])
        self.assertIn("zero confirmatory H1 samples", chapter)

if __name__ == "__main__":
    unittest.main()
