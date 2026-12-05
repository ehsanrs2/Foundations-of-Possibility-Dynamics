# R16-X / S6a — Critical internal review of v0.3

**Status: internal AI-assisted multi-lens critical audit, NOT independent peer review.**
Reviewed source: [`595ae3cb8d53ac51edb2c9219168cff813e5321e`](https://github.com/ehsanrs2/Foundations-of-Possibility-Dynamics/tree/595ae3cb8d53ac51edb2c9219168cff813e5321e) (merged PR #53). The owner reports that independent human review is not currently feasible. S6a uses five analytical perspectives applied by the same assistant, not five independently recruited reviewers, external experts, or independent models. Its findings may share blind spots. S5's review packet (PR #54) passed all 28 workflows but remained open at inspection; its source pin is the same v0.3. This audit is based directly on main, not a stacked change to #54.

Scope: all ten chapters against selected appendices, implementations and archived development evidence; no exhaustive code audit, new systematic literature search, empirical experiment, or independent validation. The [machine-readable findings ledger](R16X-S6a-findings.json) records twelve open findings. HIGH means address or explicitly delimit before a stronger public scientific claim; MEDIUM means clarity or publication-integrity work. Severity is a proposed editorial priority, not an external verdict. Code defects below are established by source inspection and concrete traces, not by a newly executed regression suite.

## A — Mathematical validity

**Verdict: revise.** The scoped finite-state correspondence and nested permission argument remain defensible as elementary representation results. Neither establishes novelty or computational advantage.

### RT01 — Static survival is not strict restoration (HIGH)

Appendix A.6 computes the chance that at least one route survives: independent marginal failures p give 1-p²; perfectly correlated failures give 1-p. These are valid for the specified survival events, but the section calls them recovery probabilities. Consider a service active before a fault that removes its active transmitter. A spare route survives with certainty; a controller needs two legal actions to restart the service, but only one tick remains. Static spare survival is one, while conditional strict restoration under the executable policy is zero. Keep the existing calculation as a static reliability example and add an actual-loss-conditioned recovery witness. Do not equate survival, availability, existential post-fault reachability, and same-trajectory regain.

### RT02 — R1's precise predicate is weaker and more conservative than the chapter summary (HIGH)

Chapter 4.3 describes distinct physical mechanisms and nonempty disjoint footprints. Appendix C actually defines canonical key K=(goal, set of mechanisms, duration, cost); assess() uses distinct normalized Support records and returns undefined if ANY candidate path has an empty exposed footprint, before testing pairs. Shared protected mechanisms are allowed; two descriptions differing only in schedule can have different canonical keys. This is not a requirement of pairwise disjoint physical mechanism sets. The nonempty-exposure guard is global, not merely a filter on the two witnesses. For footprints {a}, {b}, and empty, the first two are disjoint, yet the contract requires INSUFFICIENT_FAULT_COVERAGE rather than indicator one. State this precisely in the book and glossary, retain the historical definition, and cover the mixed three-path case. The distinction does not establish a physical reliability result.

## B — Prior work and novelty

**Verdict: no current independent novelty claim.** S2a/b deliberately used targeted access to twenty selected records (including documentation). Existing planning, weighted P/T nets, stochastic control, fault-tree and restoration methods already cover much of the modeling vocabulary. No new literature search was performed in this review.

### RT07 — The remaining D06 question can collapse to existing good practice (HIGH)

The strongest rival to D06 is a competent reliability/evidence assessment procedure that already fixes service identity, actual-loss eligibility, chronology, censoring and audit trail. A comparison against an intentionally deficient terminal-availability label would be uninformative. D06 needs a real task and a matched competent comparator, primary-source verification of existing practice, independently adjudicated outcomes and prespecified joint error/coverage/cost criteria. Without these, retain D06 only as an open question; do not make a new experiment solely to manufacture novelty. No peer-reviewed contribution has been established by the literature map or S3 classification.

## C — Experimental methodology and evidence

**Verdict: retain development negatives; do not promote them to confirmatory or population inference.**

### RT06 — C2a's evaluation is internally paired but not an external prediction test (HIGH)

C2a evaluate() constructs features and exact truth in one worker for all registered settings, checks group/signature partitions, standardizes from TRAIN and fits ridge before computing TUNE/DEV_EVAL expected Brier. No direct label leakage into the fit is established by this inspection. However, the family assignment is designed; the signature is not a graph-isomorphism invariant; repeated priors are not independent physical systems. The same worker also incurs oracle cost; matching CPU/AS/wall caps and feature slots does not match information, actual candidate cost or effective model capacity. The exact model reference is a target producer, not a competitive full-input predictive arm. Preserve the observed R1-negative result within this scope. Any later justified comparison must isolate target production, match pre-fault inputs, account for candidate computation and use a stronger same-endpoint comparator. No H1 reopening on the existing cases.

### RT09 — Exact answers and repeated timing on reused fixtures are not general scaling evidence (HIGH)

The GOG-2a CI summaries report the same 28 cases across two executions. The adaptive method is slower than goal-wise indexing in aggregate medians; the suite cannot support a population timing estimate or general superiority of the baseline either. The independent implementation claim is limited to internal code separation, not independent tool provenance. External planner/net/model-checker conformance must compare exactly the registered goal/time and policy-conditioned endpoints, including failure, resource and observation semantics; it must not substitute a different easier property. Do not optimize the old suite again.

### RT12 — The local pilot is not independent field evidence (HIGH)

B7a stops and restarts an owned child process and uses the same operator as assessor. This can demonstrate process feasibility, but cannot independently attest physical event identity, service identity or a representative recovery distribution. LANL node-fault records are not verified same-job outcomes. The field evidence count remains zero. If independent observation is unavailable, state that empirical validity is unassessed rather than promote local or synthetic episodes.

## D — Conceptual and philosophical scope

**Verdict: the narrow operational interpretation is coherent if its boundaries are explicit.**

### RT08 — State vocabulary and the meaning of creation (MEDIUM)

Chapter 3 starts with general predicates and environmental states; the actual G2/GOG executable profile uses named held-token goals, consumable integer stock, durable output and an explicit tick. A proof for this profile cannot silently quantify arbitrary predicates, changing type universes or observational access. Distinguish acquisition on a trajectory, the existential set difference under nested permissions, and a genuinely new representable type. Specify reference state, arm, observer, goal predicate and deadline for each example. Philosophical language adds no predictive or ontological theorem.

### RT10 — The causal estimand needs defined outcomes under both interventions (MEDIUM)

Appendix D.1 gives E[Y(1)-Y(0)], while D.2 makes loss-conditioned outcome undefined for a zero denominator. In the case where an intervention prevents all actual loss, the strict conditional outcome in that arm does not exist. A numerical causal contrast cannot be obtained by coding that arm zero or one. Define a common unconditional endpoint (loss risk, loss-and-regain, unresolved-loss probability) or justify a well-defined always-loss target and identification assumptions. The latter is not automatically identified. The original prediction target remains conditional on actual loss under a fixed policy; causal work is untested.

## E — Adversarial counterexamples and engineering integrity

**Verdict: repair before claiming robust conformance.**

### RT03 — B4 canonical command alias in the independent history replay (HIGH)

In history_oracle_value(), the reconstructed prefix does:
- a = actions[past_cmd], where _commands maps canonical labels to Action objects;
- tests past_cmd not in banned;
- banned stores original action IDs from scenario.fault.disable.

By contrast, _command_step correctly tests a.name in disabled. A three-tick prefix WAIT, repair_alias with original action repair disabled at tick 1 can be falsely replayed as accepted at tick 2 whenever prerequisites and stock suffice. The replay then wrongly adds the output or changes stock. For a service initially active, a fault at tick 1 removing service and disabling repair, the real two-step response rejects repair_alias and leaves service absent; the prefix condition would admit it. If two cases reject for different hidden reasons, inconsistent reconstruction can also split observation groups. This proves an erroneous replay transition, not that every optimal value or the reported historical fixture is wrong. The terminal and reply branches also call shared _run_one, so the oracle is not wholly independent. Existing rename test checks belief_dp_value, not the history oracle on a post-fault prefix. Replace the ID comparison, test the actual observation at the following tick and compare history replay with the DP over alias/disable controls. Verify the affected historical results, do not erase them.

### RT04 — B7 follow-up before the post-fault observation (HIGH)

validate_structure() permits freeze <= followup <= deadline and freeze < before < fault < after <= deadline. It only returns UNKNOWN_RISK if followup < fault; then it derives eligibility from held_after even if after > followup. In synthetic_demo(), change followup_until from 10 s to 3.5 s, with fault=3 s and held_after_at=4 s unchanged. The current conditions still pass and the endpoint branch returns CENSORED using a future snapshot (or NOT_AT_RISK if held_after is true). A retrospective full truth log may exist, but a label advertised as evidence available by the cutoff must not borrow it. Define separate observation/evidence availability, reject inconsistent envelopes or explicitly label unknown eligibility. Test cutoff before fault, at fault, between fault and after, at after, and after regain.

### RT05 — B7 regain, clock uncertainty, and cutoff consistency (HIGH)

The synthetic validator checks regain chronology but never requires actual loss for a non-null regain time. Change synthetic_demo().assessor.held_after to true, leaving regain at 7 s: the record passes structural checks and reports NOT_AT_RISK although its regain annotation contradicts the strict endpoint. The 0–100 ms max_error_ms guard also does not enforce chronology under uncertainty; strict ordering of point timestamps separated by 1 ms with 20 ms per-clock error does not establish true ordering. Controller actions may be logged after followup with no distinction of complete retrospective trace versus admitted prefix. The local checksum covers only synthetic_payload, not the full envelope. These are defects or limitations in the STRUCTURAL dry run, not evidence that field records were wrongly admitted; the code always blocks actual admission. Require semantic consistency, interval-safe chronology or ambiguity, and an explicit cutoff contract. A digest is not independent attestation.

### RT11 — Reading artifact links and navigation (MEDIUM)

scripts/check_book.py checks local target paths after dropping fragments, only from book/*.md. build_book.sh concatenates Markdown sources into dist HTML/EPUB. A repository-relative reference can resolve in source but fail in dist or inside an EPUB; old fragment anchors can disappear after S4. Pandoc success does not establish math rendering, visual layout or navigability. Check exported links and section anchors, resolve repository-dependent targets to the pinned source, and inspect actual rendered reading copies. S5 includes the source tree as a fallback, not proof that the reading files are self-contained.

## Synthesis and priority

There is no reason to reject the elementary nested-permission result or the narrow state-space representation argument on the inspected record. There IS reason to revise the endpoint interpretation and R1 prose, repair B4 and B7 conformance, and constrain claims of independent implementation, external validity and novelty. The code problems are bounded to identified paths; their effect on other results is not yet measured. None proves general mathematical invalidity or falsifies a preregistered H1.

S6b should first close RT01–RT05 and RT08/RT10 with scoped corrections, explicit witnesses and regression tests (including actual observed prefixes and adverse evidence envelopes); archive before/after diagnostics. RT11 is a separate publication check. RT06/07/09/12 remain known scientific limits, not defects that another passing unit test can close. After the repair gate, S6c should use an actual established external tool against a frozen translation and independent input/output check. A new exporter sharing the candidate's transition code is not an independent reference by itself. If external execution fails, report the blocker rather than claim conformance. No automatic H1 reopening or synthetic field admission.

No separate reviewer judgments are fabricated. All six scientific issues #3 and #8–#12 remain open. No new claim of priority, independent peer review, causal effect, or scientific validation. H1 remains DRAFT_NOT_PREREGISTERED, zero confirmatory samples, zero independently admitted field labels, sealed families untouched.
