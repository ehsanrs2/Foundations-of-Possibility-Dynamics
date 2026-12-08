"""Offline integrity of owner-reported TINA summary, not solver re-execution."""
import hashlib
import json
from pathlib import Path
import unittest
from experiments.p1_r16z_s6c1_tina import fixtures, export_net, project_reference

class TinaArchiveTests(unittest.TestCase):
    def test_owner_run_matches_frozen_declarations(self):
        path = Path(__file__).resolve().parents[1] / "research/R16Z-S6c1-tina-owner-run-20261206.json"
        report = json.loads(path.read_text())
        self.assertEqual(report["reported_status"], "PASS_SCOPED_CONFORMANCE")
        self.assertEqual(report["arms_matched"], 22)
        self.assertEqual(len(report["cases"]), 11)
        states = edges = 0
        for c, row in zip(fixtures(), report["cases"]):
            self.assertEqual(c.name, row["name"])
            self.assertEqual(row["GOG"], len(set(c.constructive) - set(c.ordinary)))
            for enabled in (False, True):
                arm = row["arms"]["constructive" if enabled else "ordinary"]
                expected = c.constructive if enabled else c.ordinary
                self.assertEqual(arm["hand_expected"], expected)
                self.assertEqual(arm["G2"], project_reference(c, enabled))
                self.assertEqual(arm["TINA"], expected)
                self.assertEqual(arm["TINA_goal_ticks"],
                                 {g:list(range(t, c.horizon+1)) for g,t in expected.items()})
                net, _ = export_net(c, enabled)
                self.assertEqual(arm["net_sha256"], hashlib.sha256(net.encode()).hexdigest())
                self.assertRegex(arm["aut_sha256"], r"^[0-9a-f]{64}$")
                states += arm["states"]
                edges += arm["edges"]
        self.assertEqual((states, edges), (116, 149))
        self.assertFalse(report["raw_artifacts_archived"])
        self.assertFalse(report["independent_review_completed"])
        self.assertEqual(report["H1_confirmatory_samples"], 0)
        self.assertFalse(report["sealed_families_accessed"])
