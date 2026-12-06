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
