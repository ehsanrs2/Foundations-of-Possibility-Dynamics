# Chapter 5 — A minimal constructed example

**Status: didactic model and counterexamples, not confirmatory evidence.**

## 5.1 Scenario and assumptions

A system initially has power, sensor, wire transmitter, LED, timer and assembly device. It can deliver an alarm through the wire; another plan constructs an optical transmitter using one kit and then delivers the alarm. Both paths need power and sensor. The illustrative exposure set includes the wire transmitter, LED, timer and assembly device; shared power and sensor are protected only by stipulation in this particular experiment.

## 5.2 Deterministic outcomes

| Computed quantity | Initially | After removing wire transmitter |
|---|---:|---:|
| Alarm reachable without construction | Yes | No |
| Alarm reachable with construction | Yes | Yes |
| GOG | 0 | 1 |
| Historical GBR gain | 1 | 0 |

Initially the new path does not add a new named end goal. After removing the wire, the alarm becomes reachable only in the constructive arm. Historical GBR gain is zero there because it sums only over baseline-reachable goals. None of these outcomes by itself proves an executed recovery: the alarm may not have been active before the event, or the witness may rely on advance knowledge.

## 5.3 Counterexamples

Removing shared power or sensor defeats both routes. Removing the kit or shortening the window can prevent construction. Duplicate software names may falsely suggest distinct physical backups; disjoint supports under a narrow exposure model can hide common causes. With two separate channels competing for one kit, either may be individually feasible while both cannot be jointly prepared.

For a separate causal example, suppose half of episodes lose and regain a service and half lose it without regain. Construction prevents loss in the first half and changes nothing in the second. Loss risk falls from 1 to 1/2, restoration among the lost falls from 1/2 to 0, and unresolved-loss mass remains 1/2. This does not imply harm to restoration in the always-loss group. It shows why endpoint denominators matter.

## 5.4 Reproduction

The original scenario is retained in [toy_case.py](../experiments/toy_case.py), [archived JSON](../experiments/toy_case_results_v0_1.json) and [regression checks](../tests/test_toy_case.py). G1 reconstructs the explicit rule graph in [p1_gate1.py](../experiments/p1_gate1.py). Run:

    python -m unittest tests.test_toy_case -v
    python -m experiments.toy_case

The causal example is a stipulated mathematical counterexample from [S2b](../research/R16T-S2b-formal-prior-art.md), not a measured dataset. Both demonstrate distinctions and limitations, not superiority of a metric or empirical effectiveness.
