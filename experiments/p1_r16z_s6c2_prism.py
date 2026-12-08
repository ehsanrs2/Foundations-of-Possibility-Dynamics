"""S6c.2: exact PRISM DTMC cross-check for B6 fixed-policy restoration.

The model compiles a single non-anticipative B6 controller into a DTMC.
PRISM sees hidden evaluator state for verification; controller commands are
compiled solely from delivered sensor samples. Synthetic developer evidence
only. This is not an H1 or field-data analysis.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from decimal import Decimal
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import time
from collections import defaultdict

from experiments.p1_r16e_b4_hidden_fault_policy import Scenario, World
from experiments.p1_r16g_b6_noisy_sensor_evidence import (
    Sensor, exact_distribution, fixture as b6_fixture,
)

HORIZON = 3
FAULT_TICK = 1
PROPERTY_ORDER = (
    "loss", "joint_loss_regain", "restored_by_followup",
    "not_restored", "not_at_risk", "censored", "unknown_risk",
    "terminal_service", "terminal",
)
PROPERTY_TEXT = """P=? [ F "lost" ]
P=? [ F "lost_and_regained" ]
P=? [ F "restored" ]
P=? [ F "not_restored" ]
P=? [ F "not_at_risk" ]
P=? [ F "censored" ]
P=? [ F "unknown_risk" ]
P=? [ F "terminal_service" ]
P=? [ F "terminal" ]
"""


@dataclass(frozen=True)
class Case:
    name: str
    sensitivity: Fraction
    specificity: Fraction
    lag: int
    followup: int
    fault_probability: Fraction = Fraction(1, 2)


def cases() -> tuple[Case, ...]:
    one, half = Fraction(1), Fraction(1, 2)
    return (
        Case("perfect_lag0_full", one, one, 0, 3),
        Case("false_alarm_sensitivity_half", half, one, 0, 3),
        Case("missed_loss_specificity_half", one, half, 0, 3),
        Case("perfect_lag1_full", one, one, 1, 3),
        Case("perfect_lag2_full", one, one, 2, 3),
        Case("perfect_lag0_cutoff1", one, one, 0, 1),
        Case("perfect_lag0_cutoff0", one, one, 0, 0),
        Case("perfect_lag0_cutoff2", one, one, 0, 2),
        Case("zero_loss_denominator", one, one, 0, 3, Fraction(0)),
    )


def fmt_prob(value: Fraction) -> str:
    """Render only terminating base-10 rationals, without float conversion."""
    if value < 0 or value > 1:
        raise ValueError("probability outside [0,1]")
    denominator = value.denominator
    while denominator % 2 == 0:
        denominator //= 2
    while denominator % 5 == 0:
        denominator //= 5
    if denominator != 1:
        raise ValueError("this frozen PRISM profile requires terminating decimals")
    rendered = format(Decimal(value.numerator) / Decimal(value.denominator), "f")
    return rendered if "." in rendered else rendered + ".0"


def _updates(**values: int) -> str:
    return "&".join(f"({name}'={value})" for name, value in values.items())


def _branch(probability: Fraction, updates: dict[str, int]) -> str | None:
    if probability == 0:
        return None
    return f"{fmt_prob(probability)} : {_updates(**updates)}"


def _distribution(branches: list[str | None]) -> str:
    kept = [item for item in branches if item is not None]
    if not kept:
        raise AssertionError("empty probabilistic distribution")
    return " + ".join(kept)


def _scenario_distribution(case: Case) -> list[tuple[int, Fraction]]:
    return [(0, case.fault_probability), (1, 1 - case.fault_probability)]


def delivered_sample(lag: int, tick: int, current: bool,
                     history: tuple[bool, ...]) -> bool | None:
    """Only a sample whose delivery time has arrived is visible to policy."""
    if tick < lag:
        return None
    if lag == 0:
        return current
    index = tick - lag
    return history[index] if 0 <= index < len(history) else None


def policy_repairs(delivered: bool | None) -> bool:
    """The fixed B6 controller repairs only on an explicit absent report."""
    return delivered is False


def _phase0_branches(case: Case) -> list[str | None]:
    branches = []
    for scenario, p_scenario in _scenario_distribution(case):
        for report in (0, 1):
            p_report = case.sensitivity if report else 1 - case.sensitivity
            repair = policy_repairs(delivered_sample(case.lag, 0, bool(report), ()))
            branches.append(_branch(
                p_scenario * p_report,
                {"phase": 1, "scenario": scenario, "sample0": report,
                 "kit": 0 if repair else 1, "last_cmd": int(repair),
                 "last_accepted": 1}))
    return branches


def _phase1_branches(case: Case, scenario: int, sample0: int,
                     kit: int) -> list[str | None]:
    # The hidden fault is applied before this tick's sensor sample/command.
    p_report_present = (1 - case.specificity) if scenario == 0 else case.sensitivity
    branches = []
    for report in (0, 1):
        p_report = p_report_present if report else 1 - p_report_present
        repair = policy_repairs(delivered_sample(
            case.lag, 1, bool(report), (bool(sample0),)))
        success = repair and kit == 1
        service_after = 1 if success else (0 if scenario == 0 else 1)
        branches.append(_branch(
            p_report,
            {"phase": 2, "sample1": report, "service": service_after,
             "kit": 0 if success else kit, "lost": int(scenario == 0),
             "regained": int(scenario == 0 and success),
             "regain_tick": 2 if scenario == 0 and success else 0,
             "last_cmd": int(repair),
             "last_accepted": int((not repair) or success)}))
    return branches


def _phase2_states():
    # Exactly the three reachable monitor/service shapes after phase 1:
    # no loss; loss not yet repaired; loss repaired at completion tick 2.
    for kit in (0, 1):
        for sample0 in (0, 1):
            for sample1 in (0, 1):
                yield (1, kit, sample0, sample1, 0, 0, 0)
                yield (0, kit, sample0, sample1, 1, 0, 0)
    for sample0 in (0, 1):
        for sample1 in (0, 1):
            yield (1, 0, sample0, sample1, 1, 1, 2)


def _phase2_branches(case: Case, state: tuple[int, ...]) -> list[str | None]:
    service, kit, sample0, sample1, lost, regained, regain_tick = state
    p_report_present = case.sensitivity if service else 1 - case.specificity
    branches = []
    for report in (0, 1):
        p_report = p_report_present if report else 1 - p_report_present
        delivered_now = delivered_sample(
            case.lag, 2, bool(report), (bool(sample0), bool(sample1)))
        repair = policy_repairs(delivered_now)
        success = repair and kit == 1
        service_after = 1 if success else service
        if regained:
            regained_after, regain_tick_after = 1, regain_tick
        elif lost and service_after == 1:
            regained_after, regain_tick_after = 1, 3
        else:
            regained_after, regain_tick_after = 0, 0
        branches.append(_branch(
            p_report,
            {"phase": 3, "service": service_after,
             "kit": 0 if success else kit, "lost": lost,
             "regained": regained_after,
             "regain_tick": regain_tick_after,
             "last_cmd": int(repair),
             "last_accepted": int((not repair) or success)}))
    return branches


def render_model(case: Case) -> str:
    if case.lag not in (0, 1, 2) or case.followup not in range(4):
        raise ValueError("lag must be 0..2 and follow-up must be 0..3")
    lines = [
        "dtmc",
        f"const double sensitivity = {fmt_prob(case.sensitivity)};",
        f"const double specificity = {fmt_prob(case.specificity)};",
        f"const int followup = {case.followup};",
        "module b6_fixed_policy",
        "  phase : [0..3] init 0;",
        "  scenario : [0..1] init 0; // 0=fault, 1=inert event; evaluator only",
        "  service : [0..1] init 1;",
        "  kit : [0..1] init 1;",
        "  sample0 : [0..1] init 1;",
        "  sample1 : [0..1] init 1;",
        "  lost : [0..1] init 0; // privileged fault-caused loss monitor",
        "  regained : [0..1] init 0; // same-goal regain after actual loss",
        "  regain_tick : [0..3] init 0;",
        "  last_cmd : [0..1] init 0; // 1=repair, 0=WAIT; public controller trace",
        "  last_accepted : [0..1] init 1;",
        "",
        "  // Tick 0: choose the hidden event stratum and sample the initially-present goal.",
        "  [] phase=0 -> " + _distribution(_phase0_branches(case)) + ";",
        "",
        "  // Tick 1: event first, then sample, then act on the delivered observation.",
    ]
    for scenario in (0, 1):
        for sample0 in (0, 1):
            for kit in (0, 1):
                guard = (f"phase=1 & scenario={scenario} & sample0={sample0} "
                         f"& kit={kit}")
                branches = _distribution(_phase1_branches(case, scenario, sample0, kit))
                lines.append(f"  [] {guard} -> {branches};")
    lines += [
        "",
        "  // Tick 2: sample current truth; deliver only the sample allowed by lag.",
    ]
    for state in _phase2_states():
        service, kit, sample0, sample1, lost, regained, regain_tick = state
        guard = (f"phase=2 & service={service} & kit={kit} "
                 f"& sample0={sample0} & sample1={sample1} "
                 f"& lost={lost} & regained={regained} "
                 f"& regain_tick={regain_tick}")
        branches = _distribution(_phase2_branches(case, state))
        lines.append(f"  [] {guard} -> {branches};")
    lines += [
        "",
        "  // Explicit absorbing terminal state.",
        "  [] phase=3 -> 1.0 : (phase'=3);",
        "endmodule",
        "",
        'label "terminal" = phase=3;',
        'label "lost" = phase=3 & lost=1;',
        'label "lost_and_regained" = phase=3 & lost=1 & regained=1;',
        'label "restored" = phase=3 & followup>=1 & lost=1 & regained=1 & regain_tick<=followup;',
        'label "not_restored" = phase=3 & followup=3 & lost=1 & regained=0;',
        'label "not_at_risk" = phase=3 & followup>=1 & lost=0;',
        'label "censored" = phase=3 & followup>=1 & followup<3 & lost=1 & !(regained=1 & regain_tick<=followup);',
        'label "unknown_risk" = phase=3 & followup<1;',
        'label "terminal_service" = phase=3 & service=1;',
        "",
    ]
    return "\n".join(lines)


def render_properties() -> str:
    return PROPERTY_TEXT


def build_b6_world(case: Case) -> World:
    base = b6_fixture().base
    scenarios = []
    if case.fault_probability:
        scenarios.append(Scenario(
            "fault", case.fault_probability,
            type(b6_fixture().scenarios[0].fault)(
                FAULT_TICK, frozenset({"service"}), (0,))))
    if case.fault_probability < 1:
        scenarios.append(Scenario(
            "unaffected", 1 - case.fault_probability,
            type(b6_fixture().scenarios[0].fault)(
                FAULT_TICK, frozenset({"absent"}), (0,))))
    return World(base, tuple(scenarios))


def exact_reference(case: Case) -> dict:
    """Independent exact forward enumeration; does not call B6's executor."""
    mass_by_status = defaultdict(Fraction)
    loss_mass = Fraction()
    joint_mass = Fraction()
    terminal_service_mass = Fraction()
    for scenario, p_scenario in _scenario_distribution(case):
        if not p_scenario:
            continue
        # (service, kit, delivered-history, actual-loss, first-regain-tick)
        states = {(1, 1, (), False, None): p_scenario}
        for tick in range(HORIZON):
            next_states = defaultdict(Fraction)
            for (service, kit, samples, lost, regain_tick), mass in states.items():
                if tick == FAULT_TICK and scenario == 0:
                    service, lost = 0, True
                p_present = case.sensitivity if service else 1 - case.specificity
                for report in (False, True):
                    p_report = p_present if report else 1 - p_present
                    if not p_report:
                        continue
                    delivered = (report if case.lag == 0 else
                                 samples[tick - case.lag]
                                 if tick >= case.lag else None)
                    repair = delivered is False
                    success = repair and kit == 1
                    service_after = 1 if success else service
                    kit_after = 0 if success else kit
                    regained_at = regain_tick
                    if lost and regained_at is None and service_after == 1:
                        regained_at = tick + 1
                    next_states[(
                        service_after, kit_after, samples + (report,),
                        lost, regained_at
                    )] += mass * p_report
            states = next_states
        for (service, kit, samples, lost, regain_tick), mass in states.items():
            if case.followup < FAULT_TICK:
                status = "UNKNOWN_RISK"
            elif not lost:
                status = "NOT_AT_RISK"
            elif regain_tick is not None and regain_tick <= case.followup:
                status = "RESTORED"
            elif case.followup < HORIZON:
                status = "CENSORED"
            else:
                status = "NOT_RESTORED"
            mass_by_status[status] += mass
            if lost:
                loss_mass += mass
                if regain_tick is not None:
                    joint_mass += mass
            if service:
                terminal_service_mass += mass
    status_mass = {
        name: mass_by_status[name]
        for name in ("RESTORED", "NOT_RESTORED", "NOT_AT_RISK",
                     "CENSORED", "UNKNOWN_RISK")
    }
    if sum(status_mass.values(), Fraction()) != 1:
        raise AssertionError("reference status mass is not conserved")
    observed = status_mass["RESTORED"] + status_mass["NOT_RESTORED"]
    return {
        "status_mass": status_mass,
        "loss_mass": loss_mass,
        "joint_loss_regain_mass": joint_mass,
        "terminal_service_mass": terminal_service_mass,
        "conditional_q": (joint_mass / loss_mass
                          if case.followup == HORIZON and loss_mass else None),
        "descriptive_observed_case_fraction": (
            status_mass["RESTORED"] / observed if observed else None),
    }


def b6_reference(case: Case) -> dict:
    world = build_b6_world(case)
    result = exact_distribution(
        world, Sensor(case.sensitivity, case.specificity, case.lag),
        followup_until=case.followup)
    return result


def expected_prism_values(case: Case) -> dict[str, Fraction]:
    reference = exact_reference(case)
    s = reference["status_mass"]
    return {
        "loss": reference["loss_mass"],
        "joint_loss_regain": reference["joint_loss_regain_mass"],
        "restored_by_followup": s["RESTORED"],
        "not_restored": s["NOT_RESTORED"],
        "not_at_risk": s["NOT_AT_RISK"],
        "censored": s["CENSORED"],
        "unknown_risk": s["UNKNOWN_RISK"],
        "terminal_service": reference["terminal_service_mass"],
        "terminal": Fraction(1),
    }


def parse_results(output: str) -> dict[str, Fraction]:
    tokens = re.findall(r"Result:\s*([^\s]+)", output)
    if len(tokens) != len(PROPERTY_ORDER):
        raise ValueError(
            f"expected {len(PROPERTY_ORDER)} exact PRISM results, found {len(tokens)}")
    values = {}
    for name, token in zip(PROPERTY_ORDER, tokens):
        try:
            values[name] = Fraction(token)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError(f"PRISM result is not an exact rational: {token}") from exc
    return values


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _case_json(case: Case) -> dict:
    data = asdict(case)
    for key in ("sensitivity", "specificity", "fault_probability"):
        data[key] = str(data[key])
    return data


def prepare(output: Path) -> dict:
    output.mkdir(parents=True, exist_ok=False)
    (output / "properties.props").write_text(render_properties())
    expected = []
    artifacts = {}
    for case in cases():
        model = render_model(case)
        model_path = output / f"{case.name}.prism"
        model_path.write_text(model)
        expected_values = expected_prism_values(case)
        b6 = b6_reference(case)
        ref = exact_reference(case)
        if {k: str(v) for k, v in ref["status_mass"].items()} != b6["status_mass"]:
            raise AssertionError(f"independent reference differs from B6: {case.name}")
        if str(ref["loss_mass"]) != b6["privileged_true_loss_mass"]:
            raise AssertionError(f"loss mass differs from B6: {case.name}")
        expected.append({
            "case": _case_json(case),
            "expected_properties": {k: str(v) for k, v in expected_values.items()},
            "status_mass": {k: str(v) for k, v in ref["status_mass"].items()},
            "conditional_q": str(ref["conditional_q"]) if ref["conditional_q"] is not None else None,
            "descriptive_observed_case_fraction": (
                str(ref["descriptive_observed_case_fraction"])
                if ref["descriptive_observed_case_fraction"] is not None else None),
            "B6_crosscheck": {
                "status_mass": b6["status_mass"],
                "privileged_true_loss_mass": b6["privileged_true_loss_mass"],
                "all_noise_scenario_pairs_crosschecked":
                    b6["all_noise_scenario_pairs_crosschecked"],
            },
            "model_sha256": sha256_file(model_path),
        })
        artifacts[model_path.name] = sha256_file(model_path)
    props_path = output / "properties.props"
    artifacts[props_path.name] = sha256_file(props_path)
    manifest = {
        "schema": "R16Z_S6C2_PRISM_PREPARED_V1",
        "classification": "DEVELOPER_SYNTHETIC_FIXED_POLICY_DRAFT",
        "external_solver_executed": False,
        "status": "PREPARED_EXTERNAL_RUN_PENDING",
        "cases": len(expected),
        "properties_per_case": len(PROPERTY_ORDER),
        "external_property_checks_pending": len(expected) * len(PROPERTY_ORDER),
        "H1_confirmatory_samples": 0,
        "field_labels": 0,
        "sealed_families_accessed": False,
        "artifacts": artifacts,
    }
    (output / "expected.json").write_text(
        json.dumps(expected, indent=2, sort_keys=True) + "\n")
    (output / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    return manifest


def run(prism_arg: str, output: Path) -> dict:
    report = {
        "schema": "R16Z_S6C2_PRISM_OWNER_RUN_V1",
        "classification": "DEVELOPER_SYNTHETIC_FIXED_POLICY_CONFORMANCE_ONLY",
        "external_solver_executed": False,
        "status": "INCOMPLETE",
        "H1_confirmatory_samples": 0,
        "field_labels": 0,
        "sealed_families_accessed": False,
        "cases": [],
    }
    output.mkdir(parents=True, exist_ok=False)
    def save():
        (output / "report.json").write_text(
            json.dumps(report, indent=2, sort_keys=True) + "\n")
    save()
    try:
        solver = shutil.which(prism_arg)
        if solver is None and Path(prism_arg).is_file():
            solver = str(Path(prism_arg).resolve())
        if solver is None:
            raise FileNotFoundError(f"PRISM executable not found: {prism_arg}")
        solver = str(Path(solver).resolve())
        version = subprocess.run(
            [solver, "-version"], capture_output=True, text=True, timeout=30)
        version_text = (version.stdout + "\n" + version.stderr).strip()
        if version.returncode != 0 or "4.12" not in version_text:
            raise RuntimeError(
                f"expected PRISM 4.12; version command returned: {version_text!r}")
        java = subprocess.run(
            ["java", "-version"], capture_output=True, text=True, timeout=15)
        report.update({
            "prism_version": version_text,
            "prism_launcher": solver,
            "prism_launcher_sha256": sha256_file(Path(solver)),
            "java_version": (java.stdout + "\n" + java.stderr).strip(),
            "properties": list(PROPERTY_ORDER),
            "fixed_policy": "repair iff delivered sensor report is absent; otherwise WAIT",
            "fault_tick": FAULT_TICK,
            "horizon": HORIZON,
        })
        props_path = output / "properties.props"
        props_path.write_text(render_properties())
        save()
        for case in cases():
            item = {"case": _case_json(case), "properties": {}}
            report["cases"].append(item)
            model_path = output / f"{case.name}.prism"
            model_path.write_text(render_model(case))
            prefix = output / case.name
            command = [
                solver, str(model_path), str(props_path), "-exact",
                "-timeout", "60", "-exportmodel",
                f"{prefix}.tra,sta,lab",
            ]
            started = time.monotonic()
            completed = subprocess.run(
                command, capture_output=True, text=True, timeout=90)
            elapsed = time.monotonic() - started
            (output / f"{case.name}.stdout").write_text(completed.stdout)
            (output / f"{case.name}.stderr").write_text(completed.stderr)
            report["external_solver_executed"] = True
            if completed.returncode != 0:
                raise RuntimeError(
                    f"PRISM failed for {case.name}, exit={completed.returncode}: "
                    f"{completed.stderr[-2000:]}")
            values = parse_results(completed.stdout)
            expected = expected_prism_values(case)
            if values != expected:
                raise AssertionError(
                    f"PRISM mismatch for {case.name}: "
                    f"actual={values}, expected={expected}")
            b6 = b6_reference(case)
            reference = exact_reference(case)
            if ({k: str(v) for k, v in reference["status_mass"].items()}
                    != b6["status_mass"]):
                raise AssertionError(f"B6 oracle mismatch for {case.name}")
            for name, value in values.items():
                item["properties"][name] = str(value)
            loss = values["loss"]
            joint = values["joint_loss_regain"]
            item.update({
                "conditional_q": str(joint / loss)
                    if case.followup == HORIZON and loss > 0 else None,
                "conditional_q_status": (
                    "DEFINED_FULL_FOLLOWUP" if case.followup == HORIZON and loss > 0
                    else "UNDEFINED_ZERO_LOSS_MASS" if loss == 0
                    else "NOT_ESTIMATED_INCOMPLETE_FOLLOWUP"),
                "status_mass": {k: str(v) for k, v in reference["status_mass"].items()},
                "B6_crosscheck": b6["status_mass"],
                "elapsed_seconds": elapsed,
                "command": command,
                "model_sha256": sha256_file(model_path),
                "properties_sha256": sha256_file(props_path),
                "exports": {},
            })
            for suffix in ("tra", "sta", "lab"):
                path = Path(f"{prefix}.{suffix}")
                if not path.is_file():
                    raise FileNotFoundError(f"missing PRISM export: {path.name}")
                item["exports"][suffix] = {
                    "sha256": sha256_file(path), "bytes": path.stat().st_size}
            for suffix in ("stdout", "stderr"):
                path = output / f"{case.name}.{suffix}"
                item["exports"][suffix] = {
                    "sha256": sha256_file(path), "bytes": path.stat().st_size}
            save()
        report["status"] = "PASS_SCOPED_PRISM_CONFORMANCE"
    except Exception as exc:
        report["status"] = "BLOCKED_OR_MISMATCH"
        report["error"] = repr(exc)
        save()
        raise
    save()
    print(json.dumps(report, indent=2, sort_keys=True))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prism", default="prism")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--prepare-only", action="store_true")
    args = parser.parse_args()
    if args.prepare_only:
        result = prepare(args.output.resolve())
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        run(args.prism, args.output.resolve())


if __name__ == "__main__":
    main()
