# S6c.1 — TINA external conformance candidate

6 December 2026. **Prepared, external execution not performed.** The offline ZIP prepared earlier has now been integrated on a branch based on merged PR #56 (da918df253a610e5c512b5408afb112f57ee694b, all 28 PR workflows successful). The eleven original fixtures and acceptance maps are unchanged. The integration adds a sixth offline test for the G2 API and all 22 expected maps, and records missing-binary failures in report.json rather than raising before report initialization. Neither change is evidence of external execution.

## Frozen scope and acceptance

Use G2 bfs_postfault with zero-effect tick-0 fault, finite fixed vocabulary, durable named capabilities, positive prerequisites, one output, optional WAIT, integer stock, weighted consumption and yield, serial unit ticks, horizon <=4, at most two resources. Eleven manually specified fixtures, each under E0 and E+; expected earliest maps are fixed in fixtures() before external execution. They include initial goal at tick zero, insufficient resources and deadline, already-held and repeated resource-producing actions, self prerequisite, two resource dimensions and AND requirements, mutually exclusive individual goals and backup-only creation. No joint-reachability claim.

Export only from action declarations, not G2 states or expected answers. Complementary places encode capabilities, weighted arcs consume/produce stock, one-hot clock gates domain actions. A held output has one self-loop, including a self prerequisite; absent output transfers its complement token. WAIT advances the clock. Goal/tick probes are marking-preserving self-loops. They are instrumentation, not domain actions; no deadlock/liveness or performance claim. The exact untimed marking graph is requested using TINA -R -aut -sp 0 -tp 1 -wp 0, with -s 0 and a per-arm 20-second subprocess timeout. No internal state enumeration limit. The strict AUT parser checks counts, labels, state reachability, clock consistency, probe self-loops and exactly one WAIT per pre-horizon state. It does not prove solver graph completeness.

Accept only if all 22 arms match both hand expectations and G2 earliest dictionaries and all observed goal-tick sets agree. Archive net, aut, stdout, stderr, binary path/hash, input/output SHA-256 and report. Any error blocks PASS. No comparative performance claim or independent human/empirical validation.

## Tool and reproduction

Official [TINA downloads](https://projects.laas.fr/tina/download.php), [manual](https://projects.laas.fr/tina/manuals/tina.html), [formats](https://projects.laas.fr/tina/manuals/formats.html). Intended version: 4.0.0, installed from trusted official distribution, publisher checksum not verified by this project. Record actual version and binary SHA-256. No fake solver or mock execution accepted.

From the repository root, with the branch containing these files checked out:

    uv run python -m unittest discover -s tests -p test_p1_r16z_s6c1_tina.py -v

    command -v tina
    uv run python -m experiments.p1_r16z_s6c1_tina --tina tina --output "$(mktemp -d)/results"

If tina is not on PATH, use its actual executable path (not the illustrative placeholder /absolute/path/to/tina). Output directory must not already exist. Preserve output and report on failure; version/installation or output-format incompatibilities are blockers, not counterexamples to the mathematics. The local offline ZIP previously passed five contract tests; the sixth test and external execution remain subject to verification. No H1 registration, field labels or sealed-family access. RT09 remains open until actual external evidence is reviewed.


## Subsequent execution record (2026-12-06)

The owner subsequently reported a successful real TINA run, with six focused tests and all 22 arms matching. See [results](R16Z-S6c1-tina-results.md) and [summary](R16Z-S6c1-tina-owner-run-20261206.json). The original protocol above preserves the pre-execution scope and acceptance conditions; this update does not claim independent replication.
