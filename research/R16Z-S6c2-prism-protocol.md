# R16-Z / S6c.2 — PRISM exact fixed-policy restoration protocol

**Date:** 8 December 2026. **Status:** prepared offline contract; actual PRISM execution pending. Developer/synthetic only. This is not a preregistration, causal analysis, field result or H1 evidence.

## 1. Question and strict scope

Can the existing B6 finite noisy-observation, delayed-delivery, one-goal/one-repair fixed-policy testbed be represented as a discrete-time Markov chain (DTMC), such that an external probabilistic model checker returns exactly the same probabilities as (a) an independent rational forward enumerator and (b) the existing B6 exact enumerator?

This is a narrow translation/conformance experiment, not a claim that PRISM validates all G2/B4–B7 models, identifies physical probabilities, optimizes the policy, or establishes scientific novelty. PRISM sees latent evaluator state to verify the DTMC; the acting controller is hard-coded as a deterministic function of delivered observations only. No MDP strategy synthesis or clairvoyant controller is used.

## 2. Frozen B6 semantics

- Horizon H=3, three one-tick decisions, one registered goal named service, initially held, and seed remains available.
- One ordinary repair action requires seed, produces the same goal service, consumes one kit, yields none, and is still an accepted resource-consuming action if service is already held. Inventory starts at one kit.
- At tick 1, before that tick's sensor sample and command, an exogenous hidden stratum is selected: fault with probability p=1/2 removes service; inert event with probability 1-p removes an absent capability. The fault is applied once. Thus actual loss L occurs iff the fault stratum is selected; the service is held immediately before it.
- At each tick, after the event if any and before the command, the evaluator samples the true service state. Sensor report probabilities are exact: sensitivity=P(report present | service present); specificity=P(report absent | service absent). Sensor errors are conditionally independent across ticks. The report sampled at t is delivered at t+lag. Before any report arrives, controller input is None, not an invented current value.
- The one fixed controller chooses repair iff the delivered report explicitly says absent; otherwise WAIT. The action may be rejected if the single kit was already spent. The controller receives no event stratum, fault time, true loss flag, latent service state or future reading.
- lost is a persistent evaluator monitor for actual fault-caused loss. regained is set only when the same goal is present after an action completion strictly after that loss. The first regain completion tick is recorded as 2 or 3. Retention and terminal possession are not restoration.

The B6 grammar and exact sensor-path distribution remain the source contract. The PRISM model is generated from this frozen fixture and separately checked against a new forward enumerator and B6's exact_distribution; it does not import B6's transition executor to compute the new reference.

## 3. Estimand and queries

For the fixed compiled policy and full follow-up H=3:

    q(pi) = Pr_pi(L and R) / Pr_pi(L), provided Pr_pi(L)>0

where R is first same-goal regain by the deadline on the same trajectory. Both probabilities are queried on the same induced DTMC. The properties file asks, in order:

1. P=? [ F "lost" ]
2. P=? [ F "lost_and_regained" ]
3. P=? [ F "restored" ]
4. P=? [ F "not_restored" ]
5. P=? [ F "not_at_risk" ]
6. P=? [ F "censored" ]
7. P=? [ F "unknown_risk" ]
8. P=? [ F "terminal_service" ]
9. P=? [ F "terminal" ]

lost and lost_and_regained are evaluator labels at terminal states. restored is restricted to the declared inclusive follow-up cutoff F. NOT_AT_RISK requires follow-up to cover the fault. A true loss without observed regain is CENSORED when F<H and NOT_RESTORED only at full H. If F precedes the fault, all trajectories are UNKNOWN_RISK. terminal_service is a deliberately separate control: a terminally held goal may have been retained, may have been regained after the cutoff, or may never have been lost.

The conditional q is reported **only** for full follow-up F=H and positive loss probability. It is null for zero loss mass and for incomplete follow-up, even if this particular toy model happens to have no censored mass at a cutoff. A descriptive observed-case fraction is never promoted to an identified population estimator.

## 4. Frozen configurations and exact expectations

Nine configurations × nine PRISM properties = 81 exact property checks:

| Configuration | Sensitivity | Specificity | Lag | Follow-up | Fault prior |
|---|---:|---:|---:|---:|---:|
| perfect_lag0_full | 1 | 1 | 0 | 3 | 1/2 |
| false_alarm_sensitivity_half | 1/2 | 1 | 0 | 3 | 1/2 |
| missed_loss_specificity_half | 1 | 1/2 | 0 | 3 | 1/2 |
| perfect_lag1_full | 1 | 1 | 1 | 3 | 1/2 |
| perfect_lag2_full | 1 | 1 | 2 | 3 | 1/2 |
| perfect_lag0_cutoff1 | 1 | 1 | 0 | 1 | 1/2 |
| perfect_lag0_cutoff0 | 1 | 1 | 0 | 0 | 1/2 |
| perfect_lag0_cutoff2 | 1 | 1 | 0 | 2 | 1/2 |
| zero_loss_denominator | 1 | 1 | 0 | 3 | 0 |

Hand-computable full-follow-up controls:

| Configuration | Pr(L) | Pr(L and R) | q | Restored | Not restored | Not at risk |
|---|---:|---:|---:|---:|---:|---:|
| perfect lag 0 | 1/2 | 1/2 | 1 | 1/2 | 0 | 1/2 |
| sensitivity 1/2, specificity 1 | 1/2 | 1/4 | 1/2 | 1/4 | 1/4 | 1/2 |
| sensitivity 1, specificity 1/2 | 1/2 | 3/8 | 3/4 | 3/8 | 1/8 | 1/2 |
| perfect lag 1 | 1/2 | 1/2 | 1 | 1/2 | 0 | 1/2 |
| perfect lag 2 | 1/2 | 0 | 0 | 0 | 1/2 | 1/2 |
| zero-loss prior | 0 | 0 | undefined | 0 | 0 | 1 |

Cutoff controls for perfect sensing, lag 0:
- F=0: UNKNOWN_RISK=1; no at-risk classification.
- F=1: CENSORED=1/2 and NOT_AT_RISK=1/2; an action at tick 1 completes at tick 2 and is not counted early.
- F=2: RESTORED=1/2 and NOT_AT_RISK=1/2.
- In each cutoff model, terminal possession is 1. This must not be substituted for the cutoff-specific restoration label.

All probabilities are exact rational values with terminating decimal transition weights. The runner requires PRISM's exact engine and parses rational results; approximate/statistical mode is not accepted.

## 5. Translation and verification

The generated DTMC has a finite phase clock 0..3, a hidden scenario variable, service and kit state, two sensor-history registers, a last-command/acceptance trace, and absorbing loss/regain monitors. Every probabilistic command's outgoing branch weights must sum exactly to one. The three phase layers encode event → sample → delivered-observation policy → action completion. Terminal states self-loop.

Offline tests check:
- exact independent forward enumeration against the existing B6 exact distribution for all nine configurations;
- the five B6 full-follow-up sensor/lag controls and exact q values;
- zero-denominator and UNKNOWN_RISK/CENSORED/RESTORED distinctions;
- branch probability conservation for every generated command distribution;
- policy action invariance across hidden event strata for identical delivered observations;
- the exact property order and result parser.

Actual acceptance requires all 81 results from PRISM 4.12's exact model checker to match the independent Fraction reference and B6 category masses; each status partition sums to one; Pr(terminal)=1; zero-loss q is null; all .tra/.sta/.lab, stdout/stderr, model/properties, binary launcher hash and version are archived. Any parser error, model deadlock before phase 3, approximate result, missing export, mismatch or timeout blocks the run. The .tra/.sta/.lab exports are retained for later raw-state review.

PRISM is not a second implementation of the policy; the policy is compiled into a DTMC. This experiment does not prove a general POMDP reduction, solve conditional-probability optimization over MDP policies, compare policy optimality, model recurrent failures, or estimate calibrated sensor rates.

## 6. Official tool and reproduction

Use the official [PRISM 4.12 download page](https://www.prismmodelchecker.org/download/) (released 5 December 2026) and [manual](https://www.prismmodelchecker.org/manual/all/). The manual documents DTMCs as discrete-time probabilistic models, exact arbitrary-precision checking, -version, -const, and explicit model exports. Linux/macOS binary installation requires Java 11 or newer and running the distribution's install.sh. The project records the installed launcher path/hash and prism -version; this does not authenticate the upstream package unless the publisher provides and the owner verifies a package digest/signature.

Offline controls and model preparation:

    uv run python -m unittest discover -s tests -p test_p1_r16z_s6c2_prism.py -v

    uv run python -m experiments.p1_r16z_s6c2_prism \
      --prepare-only --output /tmp/s6c2-prism-prepared

Actual external run (output directory must not already exist):

    command -v prism
    prism -version

    uv run python -m experiments.p1_r16z_s6c2_prism \
      --prism "$(command -v prism)" \
      --output /tmp/s6c2-prism-results

Expected final report status, only after all nine cases pass:

    PASS_SCOPED_PRISM_CONFORMANCE

Retain the complete output directory and provide it as a tar.gz archive for raw model-export review. Do not report external conformance from --prepare-only or CI offline tests.

## 7. Scientific disposition

This is a small synthetic check of one fixed policy under stipulated exact priors and sensor parameters. A pass would show that the frozen B6 endpoint and its exact finite distribution are represented consistently in an external DTMC model checker for these cases. It would not validate real sensor performance, independent fault probabilities, physical identity, causal effects, predictive benefit, H1, a new mathematical theory, or PRISM strategy synthesis. No confirmatory H1 samples, field labels, or sealed-family access are permitted. RT09 and the independent evidence/testbed limitations remain open.
