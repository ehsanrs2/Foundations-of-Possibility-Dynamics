# S6c.1 — Owner-reported external TINA run, 6 December 2026

**Status: PASS_SCOPED_CONFORMANCE reported by the project owner.** The owner checked out research/r16z-s6c1-tina, synchronized the environment, passed six focused offline tests, and ran the real TINA executable on the eleven frozen cases under both permission arms. The supplied terminal transcript was parsed and all 22 earliest-goal maps and all goal-tick sets were checked against the reported hand expectations. The [machine-readable summary](R16Z-S6c1-tina-owner-run-20261206.json) records the reported per-arm maps, states, edges, hashes and times. The recorded reference branch head was 249d55869fa31dad9a526d7e78bb745f375372f8; the transcript does not include git rev-parse HEAD or a solver version banner. The executable path indicated tina-4.0.0, and the reported binary SHA-256 is recorded. This is not a separately authenticated binary or independent researcher replication.

| Case | E0 earliest | E+ earliest | GOG |
|---|---|---|---:|
| construction | none | bridge:1, service:2 | 2 |
| deadline | none | bridge:1 | 1 |
| stock_zero | none | none | 0 |
| already_held | service:0 | service:0 | 0 |
| backup_only | service:1 | service:1 | 0 |
| individual_not_joint | none | a:1, b:1 | 2 |
| held_output_yield | service:3 | service:3 | 0 |
| absent_then_held_yield | none | buffer:1, service:3 | 2 |
| two_resources_and_and | none | service:3 | 1 |
| weighted_consumption | none | none | 0 |
| output_required_but_absent | none | none | 0 |

All 22 arms agreed between hand expectations, G2 and TINA. Summed reported graph sizes: 116 states and 149 edges (including probe self-loops, repeated graphs across arms; not unique states across experiments). Only 4 cases have positive GOG; backup-only GOG is zero. The individual_not_joint case checks individual reachability only, not a joint query. Wall durations are single subprocess observations, not a speed benchmark.

The new offline archive consistency test compares the reported NET hashes to regenerated declarations and verifies the recorded maps against frozen fixture expectations. It cannot verify the AUT hashes without the raw AUT bytes. The full raw NET/AUT, stdout/stderr and binary remain outside this archive; retain the local output directory and transfer raw files if available. The uploaded transcript's SHA-256 records which text was reviewed, not authentication of execution.

## Disposition

S6c.1 supplies external-tool conformance evidence for the narrow deterministic no-effect-fault G2 profile, not proof over all instances, independent peer review, joint feasibility, stochastic restoration, general fault semantics or empirical validity. This supports the S2b correspondence on tested fixtures and reinforces that the core is expressible using established machinery. RT09 remains open for other endpoints and general scaling. Next S6c.2: freeze a finite fixed-policy probability comparison against actual PRISM, with actual loss and subsequent regain separately monitored, denominator-zero handling, and hand-computable rational controls. No H1 registration, field labels or sealed-family access.

## Subsequent raw archive review — 6 December 2026

The owner subsequently supplied the original tar.gz output archive and reported all seven focused tests passing. The original owner-run summary remains unchanged as a historical transcript-derived record. The raw archive was actually inspected in the chat execution environment, with 89 regular files (22 each of NET, AUT, stdout and stderr plus report.json). All 44 NET/AUT hashes agreed with report.json; all 22 stderr files were empty. A separate local parser and marking replay checked the entire supplied graph for each arm: decode the initial marking, enumerate enabled weighted P/T transitions, compare labels and successor decoded states against independent direct rules over the case declarations, reconstruct each destination marking, require one marking per state and one state per marking, and check closure, goal probes and earliest maps. No G2 or TINA code is imported in this replay. All 22 graphs passed, totaling 116 states and 149 edges. No new external solver run was made in the review environment. The seven owner-reported tests include the frozen declaration/NET hash check in the historical archive test.

See [raw audit metadata](R16Z-S6c1-tina-raw-audit-20261206.json) and [replay verifier](../scripts/verify_s6c1_tina_evidence.py). With the original owner archive preserved separately, reproduce using:

    uv run python scripts/verify_s6c1_tina_evidence.py /path/to/s6c1-tina-evidence.tar.gz

Compare its archive SHA-256 to the recorded metadata. The archive is not committed here (the original report contains local absolute paths); its raw bytes were reviewed, but the TINA binary and source provenance remain unauthenticated. The verifier is deliberately restricted to the generated NET/AUT grammar and this finite suite. It validates marking-graph closure and semantic agreement on supplied cases, not all P/T nets, actual solver provenance, joint-goal queries, stochastic recovery, performance or general scientific novelty. This supplements rather than replaces the owner-reported external execution.

Correction to the preceding narrative: five (not four) of the eleven cases have positive GOG, as the original table and machine-readable results already show. The underlying per-case values are unchanged. RT09 remains partly unresolved. No H1 registration, field labels, sealed access or independent scientific review.
