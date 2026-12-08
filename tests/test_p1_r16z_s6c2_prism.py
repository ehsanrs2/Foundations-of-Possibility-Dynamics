"""S6c.2 finite DTMC exporter and independent exact-reference controls."""
from fractions import Fraction
import re
import unittest

from experiments.p1_r16z_s6c2_prism import (
    cases, fmt_prob, render_model, render_properties, exact_reference,
    b6_reference, expected_prism_values, _phase0_branches,
    _phase1_branches, _phase2_branches, _phase2_states,
    delivered_sample, policy_repairs, parse_results, PROPERTY_ORDER,
)


def branch_mass(branches):
    return sum((Fraction(item.split(":", 1)[0].strip())
                for item in branches if item is not None), Fraction())


def update_value(branch, name):
    match = re.search(r"\(" + re.escape(name) + r"'=([01])\)", branch)
    if not match:
        raise AssertionError(f"missing {name}' update in {branch!r}")
    return int(match.group(1))


class PrismDTMCContractTests(unittest.TestCase):
    def test_nine_frozen_cases_and_nine_properties(self):
        self.assertEqual(len(cases()), 9)
        self.assertEqual(len(PROPERTY_ORDER), 9)
        self.assertEqual(render_properties().count("P=?"), 9)

    def test_exact_reference_matches_existing_b6_for_every_case(self):
        for case in cases():
            with self.subTest(case=case.name):
                own = exact_reference(case)
                b6 = b6_reference(case)
                self.assertEqual(
                    {k: str(v) for k, v in own["status_mass"].items()},
                    b6["status_mass"])
                self.assertEqual(str(own["loss_mass"]),
                                 b6["privileged_true_loss_mass"])
                self.assertEqual(sum(own["status_mass"].values()), Fraction(1))

    def test_hand_computable_full_followup_conditional_probabilities(self):
        expected = {
            "perfect_lag0_full": (Fraction(1, 2), Fraction(1, 2), Fraction(1)),
            "false_alarm_sensitivity_half": (
                Fraction(1, 2), Fraction(1, 4), Fraction(1, 2)),
            "missed_loss_specificity_half": (
                Fraction(1, 2), Fraction(3, 8), Fraction(3, 4)),
            "perfect_lag1_full": (Fraction(1, 2), Fraction(1, 2), Fraction(1)),
            "perfect_lag2_full": (Fraction(1, 2), Fraction(0), Fraction(0)),
        }
        for case in cases():
            if case.name not in expected:
                continue
            with self.subTest(case=case.name):
                ref = exact_reference(case)
                loss, joint, q = expected[case.name]
                self.assertEqual(ref["loss_mass"], loss)
                self.assertEqual(ref["joint_loss_regain_mass"], joint)
                self.assertEqual(ref["conditional_q"], q)

    def test_followup_cutoffs_do_not_turn_unknown_or_censored_into_failure(self):
        by_name = {case.name: case for case in cases()}
        expected = {
            "perfect_lag0_cutoff0": {"UNKNOWN_RISK": Fraction(1)},
            "perfect_lag0_cutoff1": {
                "CENSORED": Fraction(1, 2), "NOT_AT_RISK": Fraction(1, 2)},
            "perfect_lag0_cutoff2": {
                "RESTORED": Fraction(1, 2), "NOT_AT_RISK": Fraction(1, 2)},
        }
        for name, values in expected.items():
            with self.subTest(case=name):
                mass = exact_reference(by_name[name])["status_mass"]
                for status, probability in values.items():
                    self.assertEqual(mass[status], probability)
                self.assertIsNone(exact_reference(by_name[name])["conditional_q"])

    def test_zero_loss_probability_has_undefined_conditional_q(self):
        case = next(x for x in cases() if x.name == "zero_loss_denominator")
        ref = exact_reference(case)
        self.assertEqual(ref["loss_mass"], 0)
        self.assertEqual(ref["joint_loss_regain_mass"], 0)
        self.assertIsNone(ref["conditional_q"])
        self.assertEqual(ref["status_mass"]["NOT_AT_RISK"], 1)

    def test_all_probabilistic_command_distributions_sum_to_one(self):
        for case in cases():
            with self.subTest(case=case.name, phase=0):
                self.assertEqual(branch_mass(_phase0_branches(case)), 1)
            for scenario in (0, 1):
                for sample0 in (0, 1):
                    for kit in (0, 1):
                        with self.subTest(case=case.name, phase=1,
                                          scenario=scenario, sample0=sample0, kit=kit):
                            self.assertEqual(
                                branch_mass(_phase1_branches(case, scenario,
                                                             sample0, kit)), 1)
            for state in _phase2_states():
                with self.subTest(case=case.name, phase=2, state=state):
                    self.assertEqual(branch_mass(_phase2_branches(case, state)), 1)

    def test_policy_is_only_a_function_of_delivered_observation(self):
        for lag in range(3):
            for tick in range(3):
                for current in (False, True):
                    history = tuple((i % 2) == 0 for i in range(tick))
                    delivered = delivered_sample(lag, tick, current, history)
                    expected = (delivered is False)
                    self.assertEqual(policy_repairs(delivered), expected)
        self.assertFalse(policy_repairs(None))
        self.assertTrue(policy_repairs(False))
        self.assertFalse(policy_repairs(True))

    def test_phase1_action_choice_does_not_depend_on_hidden_fault_stratum(self):
        for case in cases():
            for sample0 in (0, 1):
                for kit in (0, 1):
                    fault = _phase1_branches(case, 0, sample0, kit)
                    inert = _phase1_branches(case, 1, sample0, kit)
                    for report in (0, 1):
                        if fault[report] is None or inert[report] is None:
                            continue
                        self.assertEqual(update_value(fault[report], "last_cmd"),
                                         update_value(inert[report], "last_cmd"))

    def test_rendered_models_are_dtmc_with_separate_loss_and_regain_monitors(self):
        for case in cases():
            model = render_model(case)
            with self.subTest(case=case.name):
                self.assertTrue(model.startswith("dtmc\n"))
                self.assertIn('label "lost" =', model)
                self.assertIn('label "lost_and_regained" =', model)
                self.assertIn('label "unknown_risk" =', model)
                self.assertIn('label "censored" =', model)
                self.assertIn('label "terminal_service" =', model)
                self.assertNotIn("Pmax", model)
                self.assertNotIn("Pmin", model)

    def test_exact_probability_format_rejects_nonterminating_rational(self):
        self.assertEqual(fmt_prob(Fraction(1, 2)), "0.5")
        self.assertEqual(fmt_prob(Fraction(1, 4)), "0.25")
        with self.assertRaises(ValueError):
            fmt_prob(Fraction(1, 3))

    def test_parse_exact_prism_results(self):
        output = "\n".join(f"Result: {v} (exact)" for v in
                           ("1/2", "1/4", "1/4", "1/4", "1/2",
                            "0", "0", "3/4", "1"))
        parsed = parse_results(output)
        self.assertEqual(parsed["loss"], Fraction(1, 2))
        self.assertEqual(parsed["joint_loss_regain"], Fraction(1, 4))
        self.assertEqual(parsed["terminal"], Fraction(1))
        with self.assertRaises(ValueError):
            parse_results("Result: 0.5 (exact)")

    def test_expected_property_map_matches_independent_reference(self):
        for case in cases():
            with self.subTest(case=case.name):
                expected = expected_prism_values(case)
                ref = exact_reference(case)
                self.assertEqual(expected["loss"], ref["loss_mass"])
                self.assertEqual(expected["joint_loss_regain"],
                                 ref["joint_loss_regain_mass"])
                self.assertEqual(expected["terminal"], 1)


if __name__ == "__main__":
    unittest.main()
