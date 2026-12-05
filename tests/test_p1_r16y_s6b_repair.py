"""S6b targeted developer regressions; no sealed inputs or scientific claim."""
from dataclasses import replace
from fractions import Fraction
from itertools import product
import unittest

from experiments.p1_gate1 import Plan
from experiments.p1_gate2 import Action, Fault, Model
from experiments.p1_r3_policy_rollout import Case, FixedPolicy, Trial
from experiments.p1_r7_silent_observation import execute_observable, independent_observable_oracle
from experiments.fault_ontology_r1 import FaultOntology, assess
from experiments.p1_r16e_b4_hidden_fault_policy import (
    WAIT, _commands, _projection, _history_pre_snapshot, _run_one,
    World, belief_dp_value, history_oracle_value, hidden_repair_fixture,
    unknown_time_fixture,
)
from experiments.p1_r16h_b7_testbed_feasibility import synthetic_demo, validate_structure


class RepairRegressions(unittest.TestCase):
    def test_surviving_spare_does_not_determine_strict_restoration(self):
        fault = Fault(0, frozenset({"service"}), (0,))
        case = Case("declared_loss", Fraction(1), fault)
        policy = FixedPolicy(("restart", "prepare"), ("restart", "prepare"))
        for prerequisite, expected in (("spare", 1), ("stage", 0)):
            base = Model(frozenset({"service", "spare"}), frozenset({"service"}),
                         ("kit",), (1,), (
                             Action("restart", frozenset({prerequisite}),
                                    "service", (0,), (0,)),
                             Action("prepare", frozenset({"spare"}),
                                    "stage", (0,), (0,))),
                         1, Fault(0, frozenset(), (0,)))
            trial = Trial(base, policy, (case,))
            outcome = execute_observable(trial, case)
            self.assertEqual(outcome, independent_observable_oracle(trial, case))
            self.assertIn("spare", outcome.steps[0].observed_caps)
            self.assertIn("service", outcome.lost_at_fault)
            self.assertEqual(outcome.result("service"), expected)

    def test_r1_shared_protected_and_global_coverage(self):
        scope = FaultOntology("RT02", {"p": "shared", "a": "A", "b": "B",
                                       "c": "protected_C"},
                              {"a": frozenset({"ea"}), "b": frozenset({"eb"})},
                              {"p": "stipulated", "c": "stipulated"},
                              frozenset({"ea", "eb"}))
        a, b, c = (Plan("g", frozenset({"p", x}), 0, 1, False)
                   for x in ("a", "b", "c"))
        self.assertEqual(assess(frozenset({a, b}), "g", scope).indicator, 1)
        result = assess(frozenset({a, b, c}), "g", scope)
        self.assertEqual(result.status, "INSUFFICIENT_FAULT_COVERAGE")
        self.assertIsNone(result.indicator)
        self.assertIsNone(result.min_event_cut)

    def test_b4_aliased_disabled_command_prefix(self):
        world = hidden_repair_fixture()
        base = replace(world.base, horizon=3, actions=(
            replace(world.base.actions[0], consumes=(1,)),
            world.base.actions[1]))
        world = World(base, world.scenarios)
        names = {"a": "repair_alias", "b": "other_alias"}
        actions = _commands(base, names)
        visible = _projection(base, None)
        word = (WAIT, "repair_alias")
        self.assertEqual(_history_pre_snapshot(world, 0, word, visible, actions, False),
                         ((), (1,)))
        reply = _run_one(world, world.scenarios[0], word + (WAIT,),
                         visible, actions, False)[0][1]
        self.assertFalse(reply[1][1])
        self.assertEqual(reply[2][0], ((), (1,)))

    def test_b4_all_prefixes_alias_observation_and_resource_consistency(self):
        early = hidden_repair_fixture(reveal_sensors=True)
        base = replace(early.base, horizon=3, actions=(
            replace(early.base.actions[0], consumes=(1,), yields=(1,)),
            replace(early.base.actions[1], yields=(1,), generative=True)))
        early = World(base, early.scenarios)
        for world in (early, unknown_time_fixture()):
            aliases = {a.name: "canonical_" + a.name for a in world.base.actions}
            actions = _commands(world.base, aliases)
            visible = _projection(world.base, None)
            commands = (WAIT, *actions)
            for construction in (False, True):
                for i, sc in enumerate(world.scenarios):
                    for length in range(world.base.horizon):
                        for word in product(commands, repeat=length):
                            ref = _run_one(world, sc, word + (WAIT,), visible,
                                           actions, construction)[0][1][-1][0]
                            self.assertEqual(_history_pre_snapshot(
                                world, i, word, visible, actions, construction), ref)
                self.assertEqual(
                    history_oracle_value(world, "service", construction=construction,
                                         action_aliases=aliases),
                    belief_dp_value(world, "service", construction=construction,
                                    action_aliases=aliases))

    def test_historical_b4_fixture_values(self):
        for world, expected in ((hidden_repair_fixture(), Fraction(1, 2)),
                                (unknown_time_fixture(), Fraction(1))):
            for arm in (False, True):
                self.assertEqual(history_oracle_value(world, "service", construction=arm),
                                 expected)
                self.assertEqual(belief_dp_value(world, "service", construction=arm),
                                 expected)

    def dry_run(self, cutoff, *, error=20, retained=False):
        case = synthetic_demo()
        case["clock"]["max_error_ms"] = error
        case["trial"]["followup_until"] = "2026-01-01T00:00:" + cutoff + "Z"
        if retained:
            case["assessor"].update(held_after=True, regained_at=None)
        result = validate_structure(case)
        self.assertEqual(result["structural_status"], "PASS_SYNTHETIC_STRUCTURE_ONLY")
        self.assertFalse(result["field_evidence_admitted"])
        self.assertEqual(result["H1_confirmatory_samples"], 0)
        return result

    def test_b7_cutoff_requires_certain_postfault_snapshot(self):
        for cutoff in ("01", "03", "03.500", "04", "04.019"):
            for retained in (False, True):
                self.assertEqual(self.dry_run(cutoff, retained=retained)
                                 ["endpoint_dry_run"], "UNKNOWN_RISK")
        self.assertEqual(self.dry_run("04.020")["endpoint_dry_run"], "CENSORED")
        self.assertEqual(self.dry_run("04", error=0)["endpoint_dry_run"], "CENSORED")
        self.assertEqual(self.dry_run("04.020", retained=True)
                         ["endpoint_dry_run"], "NOT_AT_RISK")

    def test_b7_recovery_and_command_cutoff(self):
        for cutoff, expected, count in (
                ("05", "CENSORED", 0), ("06", "CENSORED", 0),
                ("06.020", "CENSORED", 1), ("07", "CENSORED", 1),
                ("07.020", "RESTORED", 1), ("10", "RESTORED", 1)):
            r = self.dry_run(cutoff)
            self.assertEqual(r["endpoint_dry_run"], expected)
            self.assertEqual(r["commands_by_cutoff"], count)
            self.assertEqual(r["regain_interval_overlaps_cutoff"], cutoff == "07")

    def test_b7_regain_without_loss_blocked(self):
        for key, value in (("held_before", False), ("held_after", True)):
            case = synthetic_demo()
            case["assessor"][key] = value
            r = validate_structure(case)
            self.assertIn("REGAIN_WITHOUT_ACTUAL_LOSS", r["reason_codes"])
            self.assertIsNone(r["endpoint_dry_run"])
            self.assertFalse(r["field_evidence_admitted"])

    def test_b7_overlapping_uncertainty_intervals_blocked(self):
        for section, key, value, reason in (
                ("assessor", "held_before_at", "2026-01-01T00:00:02.999Z",
                 "EVENT_CHRONOLOGY_UNCERTAIN"),
                ("assessor", "regained_at", "2026-01-01T00:00:04.001Z",
                 "RECOVERY_CHRONOLOGY_UNCERTAIN"),
                ("action", "delivered_at", "2026-01-01T00:00:05.999Z",
                 "ACTION_CHRONOLOGY_UNCERTAIN"),
                ("assessor", "regained_at", "2026-01-01T00:00:10Z",
                 "RECOVERY_CHRONOLOGY_UNCERTAIN")):
            case = synthetic_demo()
            target = case["controller"]["actions"][0] if section == "action" else case[section]
            target[key] = value
            r = validate_structure(case)
            self.assertIn(reason, r["reason_codes"])
            self.assertIsNone(r["endpoint_dry_run"])
            self.assertFalse(r["field_evidence_admitted"])


if __name__ == "__main__":
    unittest.main()
