"""Replay pinned pre-repair developer diagnostics and compare current behavior."""
from dataclasses import replace
import json
import subprocess
import sys
import types

from experiments import p1_r16e_b4_hidden_fault_policy as b4
from experiments import p1_r16h_b7_testbed_feasibility as b7

BASE = "1ba7e079f6bb064a91026d9cfd4a7bac196e4b84"


def historical_module(path, name):
    text = subprocess.check_output(["git", "show", f"{BASE}:{path}"], text=True)
    module = types.ModuleType(name)
    sys.modules[name] = module
    exec(compile(text, f"{BASE}:{path}", "exec"), module.__dict__)
    return module


def audit():
    old4 = historical_module("experiments/p1_r16e_b4_hidden_fault_policy.py",
                             "_s6b_historical_b4")
    old7 = historical_module("experiments/p1_r16h_b7_testbed_feasibility.py",
                             "_s6b_historical_b7")
    before, after = old4.audit(), b4.audit()
    if before != after:
        raise AssertionError("historical B4 audit changed")
    old7audit, new7audit = old7.audit(), b7.audit()
    if old7audit != new7audit:
        raise AssertionError("historical B7 audit changed")
    changes = {}
    for name in ("early_cutoff", "retained_early", "contradictory_regain",
                 "uncertain_order", "recovery_at_cutoff"):
        record = b7.synthetic_demo()
        if name in ("early_cutoff", "retained_early"):
            record["trial"]["followup_until"] = "2026-01-01T00:00:03.500Z"
        if name == "retained_early":
            record["assessor"].update(held_after=True, regained_at=None)
        if name == "contradictory_regain":
            record["assessor"]["held_after"] = True
        if name == "uncertain_order":
            record["assessor"]["held_before_at"] = "2026-01-01T00:00:02.999Z"
        if name == "recovery_at_cutoff":
            record["trial"]["followup_until"] = "2026-01-01T00:00:07Z"
        changes[name] = {"before": old7.validate_structure(record),
                         "after": b7.validate_structure(record)}
    expectations = {
        "early_cutoff": ("CENSORED", "UNKNOWN_RISK"),
        "retained_early": ("NOT_AT_RISK", "UNKNOWN_RISK"),
        "contradictory_regain": ("NOT_AT_RISK", None),
        "uncertain_order": ("RESTORED", None),
        "recovery_at_cutoff": ("RESTORED", "CENSORED"),
    }
    for name, pair in changes.items():
        if (pair["before"]["endpoint_dry_run"],
                pair["after"]["endpoint_dry_run"]) != expectations[name]:
            raise AssertionError(f"unexpected boundary diagnostic {name}")
        if any(result["field_evidence_admitted"] for result in pair.values()):
            raise AssertionError("field admission forbidden")
    world = b4.hidden_repair_fixture()
    world = b4.World(replace(world.base, horizon=3, actions=(
        replace(world.base.actions[0], consumes=(1,)), world.base.actions[1])),
        world.scenarios)
    actions = b4._commands(world.base, {"a": "repair_alias", "b": "other_alias"})
    visible = b4._projection(world.base, None)
    word = (b4.WAIT, "repair_alias")
    observed = b4._run_one(world, world.scenarios[0], word + (b4.WAIT,),
                           visible, actions, False)[0][1]
    repaired = b4._history_pre_snapshot(world, 0, word, visible, actions, False)
    if observed[1][1] or repaired != observed[2][0] or repaired != ((), (1,)):
        raise AssertionError("disabled alias prefix mismatch")
    return {"classification": "DEVELOPER_REGRESSION_ONLY",
            "baseline_commit": BASE, "historical_B4_audit_unchanged": True,
            "historical_B4_audit": after, "historical_B7_audit_unchanged": True,
            "B4_repaired_prefix": {"word": word, "accepted": observed[1][1],
                                   "reconstructed_pre": repaired,
                                   "executor_pre": observed[2][0]},
            "B7_before_after": changes, "H1_confirmatory_samples": 0,
            "field_labels": 0, "sealed_families_accessed": False}


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
