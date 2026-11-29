# Chapter 6 — Experimental systems and controlled comparisons

**Status: completed development comparisons and prospective validation boundary. No confirmatory P1 result.**

## 6.1 From specification to measured development

Earlier G0–G4 work cross-checked small deterministic state and plan searches, consumable resources, fault boundaries and perfect-foresight versus executable policies. R3/R7 tracked actual loss and regain on the same fixed-policy trajectory and removed privileged notification of a silent event. B1–B6 added bounded semantic checks, projected trace and command-response comparisons, hidden faults, observation lag/noise and separate censoring/unknown-risk labels. These were software and construct-validity exercises, not independent samples.

The historical protocol is retained in [Protocol P1](../research/protocol.md) and the [v0.2 chapters](https://github.com/ehsanrs2/Foundations-of-Possibility-Dynamics/tree/6ef13ee91684dc55f0bd1c33fa5e16c7213968a5/book). The later [H1 draft](../research/P1-H1-study-design-v0.1.md) governs the candidate endpoint and feature identity. It is not preregistered. The original structural feature is R1, not R10 or GOG. N1 recommends pausing confirmatory preparation.

## 6.2 Predictive development evidence

Each row below concerns a different designed population, model configuration or feature. Lower expected Brier is better. Do not compare absolute scores across rows as though they came from the same experiment. Model-exact probabilities are targets; these are not observed real-world frequencies.

| Study and comparison | Baseline | Augmented | Interpretation |
|---|---:|---:|---|
| R8 raw vs raw + R1 | 0.182841176250 | 0.182841176250 | Zero gain; R1 zero on all 84 designed settings |
| R11 raw vs raw + joint readiness DP | 0.163607515992 | 0.163115603693 | Small development gain on repeated structures |
| R12 conventional interaction vs state-DP readiness | 0.165522792238 | 0.164259405297 | Small gain on separated designed grammars |
| C2a raw vs raw + R1 | 0.1595602648531204 | 0.16040127346668326 | R1 worse on DEV_EVAL |
| C2a raw vs raw + conventional readiness DP | 0.1595602648531204 | 0.1552048132360558 | Conventional comparator better on DEV_EVAL |

Sources: [R8 archive](../research/R8-development-summary-seed20261101.json), [R11 archive](../research/R11-unknown-time-prediction-results-20261102.json), [R12 archive](../research/R12-cross-grammar-results-20261102.json), [C2a recorded execution](https://github.com/ehsanrs2/Foundations-of-Possibility-Dynamics/actions/runs/45558400768), [S1 synthesis](../research/R16R-S1-scientific-synthesis.md).

C1-Runner executed six learned arms under matched process caps but repeated structural configurations across training and tuning. C2a assigned different developer grammars to training, tuning and DEV_EVAL, with 36 groups and 108 parameter rows in all. These were designed fixtures, not independently sampled systems. Equal caps and feature slots do not prove equal effective capacity, actual compute or fair full-model access. All outcomes remain development-only. R11 and R12 study readiness, not the primary R1 feature.

N1 revisited the same C2a rows and found R1 determined by raw mode and positive stock in that population. In 18 of 27 cells matched on mode, stock, prior, R1 and cut, exact restoration probabilities differed. The widest matched example has probabilities 3/4 and 1/8. This exposes information loss in the static summary but is not a causal estimate or an external holdout. See [N1](../research/R16M-N1-novelty-and-R1-decision.md).

## 6.3 Exact computational comparisons

GOG-1a compared full state-layer search, Pareto dominance and shared/goal-wise relevance slicing. It retained resource-producing actions even if their output was not a relevant goal capability. All methods preserved earliest goal times on the specified fixtures. GOG-1b added indexed reverse-dependency closure and a bounded factorial scaling suite; the advantage of goal-wise decomposition varied with dependency structure and full preprocessing cost.

GOG-2a compared adaptive components against ordinary singleton indexing and fixed grouping. Its two recorded CI runs used the same 28 developer fixtures, five methods and three process repetitions each.

| Method | PR median worker CPU (ms) | Main median worker CPU (ms) | Action checks |
|---|---:|---:|---:|
| State layers | 27.990821 | 20.994592 | 25718 |
| Shared index | 22.996642 | 17.996220 | 10243 |
| Goal-wise index | 12.005228 | 8.996418 | 3329 |
| Fixed pairs | 13.997600 | 9.995484 | 4767 |
| Adaptive components | 16.994168 | 11.996382 | 5283 |

Source: [archived GOG-2a CI summaries](../research/R16Q-GOG2a-CI-summary-20261128.json). Adaptive grouping preserved exact results but had higher aggregate CPU and process-wall medians than ordinary singleton indexing in both runs. These are repeated measurements on reused cases, not independent domain replications or stable timing estimates. Different counters cannot be added as equal-cost operations. Process caps include virtual address space, not a hard measured RSS limit. The current adaptive advantage claim is paused.

## 6.4 Evidence admission and operational pilot

R14 inspected an actual third-party LANL node-fault mirror (23,739 nonblank data rows; publisher listing 23,741, difference unresolved). R15 could not authenticate the original publisher file or establish same-job loss and restart lineage. Node administrative fix times are not strict service restoration labels. See [R15](../research/R15-original-source-and-job-lineage-gate.md).

B7a executed a real stop and restart of an owned local child process with a persistent work ID, and a no-restart control. The operator and assessor were the same; the workload was trivial. It is local feasibility, not independent field validation. See [B7a](../research/R16L-B7a-local-process-operational-pilot.md).

## 6.5 Prospective comparison contract

Only a separately justified, independently reviewed and frozen protocol could reopen H1. Define independent system units, physical event coverage, policy observation restrictions, actual loss, full follow-up and censoring, a meaningful effect criterion and precision justification. Match raw pre-event inputs, strong conventional fixed-policy comparators, training and complete compute budget. Freeze the primary feature and endpoint before accessing held-out outcomes. Report failures, unknown eligibility, coverage and uncertainty. Do not treat repeated prior settings or shocks within a system as independent samples.

Current count: **zero confirmatory H1 samples; zero independently admitted field H1 labels.** No sealed family accessed. The historical H1 draft is paused, not statistically rejected or replaced.
