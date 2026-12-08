# Claims and evidence ledger — revision 0.2

| ID | Claim | Status | Grounding |
|---|---|---|---|
| C-001 | Reachability and viability are established mathematical fields | Prior work | Aubin 1991 / 2009 |
| C-002 | Correlated and higher-order novelty have quantitative research traditions | Prior work | Tria 2014; Di Bona 2025; Loreto et al. 2026 |
| C-003 | Empowerment quantifies control via action-perception information | Prior work | Klyubin et al. 2005 |
| C-004 | A constructed backup can preserve a pre-existing goal without new end goals | Illustrated in toy | Chapter 5, executable code and tests |
| C-005 | GBR gain improves held-out recovery prediction beyond robust baselines | **Unverified hypothesis** | Requires preregistered P1 |
| C-006 | GBR gain is mathematically novel | **Unverified; may be a reparameterization** | Formal equivalence audit |
| C-007 | Effects generalize across chemical, ecological and AI systems | **Unsupported aspiration** | Independent empirical replication required |
| C-008 | A new scientific discipline has been established | **Not claimed** | No supporting evidence |
| C-009 | Illustrative program output agrees with archived result | Software regression result | Seven independent assertions (not hypothesis tests) |

| C-010 | Optional construction cannot reduce existential reachable goals under nested transitions | Proven conditional statement | Appendix A.2 |
| C-011 | GBR gain is bounded by the number of baseline-reachable goals | Proven conditional statement | Appendix A.3 |
| C-012 | Finite construction dynamics admit augmented-state transition representation | Proven conditional statement | Appendix A.5 |

**Policy:** Do not promote definitions, examples or hypotheses into findings without independent evidence and explicit uncertainty analysis. Retain null results.

C-013: On 64 seeded tiny systems plus shock variants, two independent solver implementations agreed across 256 comparisons. **Status: software verification only**, not empirical scientific validation. See [G0](G0-verification.md).

C-014: LEAN engine validation of GBR is **not yet performed**. See [integration decision](../integrations/lean/README.md).

C-015: Under G1's explicit finite, nonconsuming, sequential production assumptions, two enumeration strategies agreed on all **192 tested plan-set comparisons** and their candidate GOG/GBR values. **Status: bounded software verification only.** See [G1 audit](G1-verification.md).

C-016: GBR gain implies recovery under arbitrary correlated shocks. **Refuted by shared-component counterexample and exposure sensitivity.** See [G1 audit](G1-verification.md) and Chapter 7.

C-017: G2 implements post-fault existential reachability with finite consumable stock and one in-run boundary event, and compares DFS history enumeration to layered state search. **Status: software verification only.** See [G2](G2-verification.md). No statement about probabilistic resilience, GBR predictive value or real systems follows.

C-018: G3 distinguishes existential post-fault availability, retention, strict restoration conditional on *actual* fault-caused loss, and joint target attainability. **Status: operational definitions and bounded software checks only.** See [G3 report](G3-verification.md).

C-019: Individual attainability of two goals implies attainable simultaneous possession under shared consumable inventory. **False:** the one-kit/two-goal counterexample has both goals independently attainable but no joint feasible execution. See [G3 report](G3-verification.md).

C-020: G3 verifies GBR predictive superiority or non-clairvoyant adaptive policy quality. **Not claimed**; perfect foresight is part of the present diagnostic model.

C-021: G4 distinguishes a shared non-clairvoyant pre-shock prefix from scenario-dependent post-shock continuation under fully observed discrete shocks. **Status: operational modeling definition; software test only.** See [G4](G4-verification.md).

C-022: In a constructed single-kit, two-scenario example, a non-clairvoyant prefix attains exact modeled success 1/2 while advance scenario knowledge attains 1. **Status: analytical toy counterexample, not empirical probability or H1 evidence.**

C-023: Optimal non-clairvoyant joint-success probability does not exceed a scenario-clairvoyant upper bound under identical dynamics and scenario distribution. **Status: elementary conditional inequality, proved by max-sum ≤ sum-max; not a new general law.**


C-024: For full pre-failure information X and exact deterministic GBR feature Z=f(X), an unrestricted optimal predictor cannot improve its best attainable expected loss by adding Z to X. **Status: proved conditional information-redundancy statement; familiar property, not a novel theorem.** See [novelty audit](novelty-audit-v0.3.md).

C-025: Raw G1 GBR gain can equal 1 after adding a purely aliased second rule for the same declared physical implementation, while a physical-ID-aware check yields 0. **Status: constructed executable counterexample, not a population result.** See [metric audit](gbr-metric-audit-v0.3.md).

C-026: The numerical value of raw GBR is robust to omitted shared physical failure causes, token splitting and zero-slack alternative routes. **Status: false in explicit constructed counterexamples.** See [metric audit](gbr-metric-audit-v0.3.md).

C-027: GBR improves held-out non-clairvoyant recovery prediction beyond equal-information and equal-computation standard methods. **Status: H1 OPEN; no confirmatory test completed**.

C-028: A strict declaration of physical mechanism IDs, failure-event incidence and protected-component rationales can prevent the previously demonstrated alias-score false positive *under the declared R1 ontology*. **Status: constructed bounded modeling diagnostic, not real-world identification.** See [Appendix C](../appendices/C-fault-event-ontology.md).

C-029: Static survival under independent basic-event indicators differs for one shared event and two independent events in an illustrative two-route system (1/2 vs 3/4 when event failure probabilities equal 1/2). **Status: exact combinatorial toy calculation; not observed reliability or dynamic restoration**.

C-030: Definitional reachability gain, predictive benefit under matched information, and intervention-caused resilience benefit are three **distinct estimands**; none may substitute for evidence of another. **Status: conceptual separation; H1 remains untested.** See [Appendix D](../appendices/D-predictive-estimands.md).


C-031: Physical event-disjoint individual routes are not sufficient to ensure that a single non-clairvoyant policy can prepare both given shared consumable resources and preparation deadlines. **Status: exact constructed counterexample, not an empirical result.** See [R2](R2-resource-policy-bridge.md).

C-032: Under the fixed four-event toy distribution, the same R1 pair score of 1 coexists with policy success 1/2 (one kit, two preparation ticks), 3/4 (two kits, two ticks) and 1/2 (two kits, one tick). **Status: deterministic bounded-model comparison, not H1 predictive validation**.


C-033: A v0.1 prospective H1 design has been documented with a proposed pre-shock prediction moment, strict loss-conditioned restoration endpoint, matched-information conventional baselines and provisional generator-family split. **Status: unregistered design specification only, not results**. See [P1 draft](P1-H1-study-design-v0.1.md).

C-034: The normal approximation table gives hypothetical independent-system sample sizes that vary strongly with unobserved paired-loss dispersion and desired minimum Brier improvement. **Status: conditional mathematical planning illustration; actual power and n remain undetermined**. See [planning code](../experiments/p1_sample_size_sensitivity.py).

C-035: A final preregistered P1 study with independently validated recovery outcomes and held-out superiority of GBR exists. **Status: false; not claimed.** The study's core measurement, operational policy, generators, sample-size rationale, and comparison constraints remain open.


C-036: In a bounded G2 one-tick execution kernel, one fixed non-anticipative policy can produce a history-consistent binary label for strict post-fault restoration after actual loss, treating non-loss as undefined. **Status: R3 software/methods verification only, not measured predictive performance.** See [R3](R3-nonanticipative-strict-restoration.md).

C-037: In one hand-constructed three-scenario R3 example, eligible loss mass is 2/3 and conditional restoration success equals 1/2. **Status: exact fixture arithmetic, not a sampled population or statistical H1 finding.**


C-038: Four explicitly synthetic *development-side* generator grammars, three assigned TRAIN and one assigned TUNE, can be instantiated reproducibly with family/index-specific SHA-256-derived seeds and checked under the R3 trace oracle. **Status: software reproducibility gate, not independently validated families or H1 evidence.** See [R4](R4-development-family-boundary.md).

C-039: The R4 development builder refuses the two reserved SEALED family identifiers before generating seeds or instances. **Status: software API guard only; not a general information-security boundary or a scientific guarantee of independence.**


C-040: Bounded R5 development-only pilot infrastructure produces system-clustered, policy-specific strict-restoration and resource-use records under three fixed R3 policy variants on four synthetic TRAIN/TUNE grammars. **Status: exploratory diagnostics and software verification, not confirmatory H1 evidence.** See [R5](R5-development-pilot.md).

C-041: A 3/4 per-system actual-loss eligibility mass in R5 reflects fault-case construction (three service-loss cases, one retained case, all weighted equally), not an inferred real-world failure risk. **Status: exact sampling-design fact, not empirical observation or independently estimated prevalence.**


C-042: An explicit per-system *synthetic* independent-basic-event hazard law can replace R5's fixed 3/4 designed eligibility fraction and correctly report systems with zero actual-loss risk as having undefined conditional restoration. **Status: R6 model and software control; not externally calibrated failure incidence.** See [R6](R6-variable-risk-and-exact-baseline.md).

C-043: For a completely known finite scenario law X, exact marginalization of one fixed non-anticipative policy's strict-restoration outcome supplies the optimal pre-shock conditional probability under Brier loss. The expected excess loss of a competing probability q is (q−p*)². **Status: standard conditional-expectation identity and model-based demonstration, not a new Possibility Dynamics theorem nor H1 validation.**

C-044: A distinct scientific theory of dynamic possibility has been established as necessary by the experiments. **Status: NOT established.** The motivating questions, competing prior fields and explicit possible falsifiers are in [scientific motivation and boundaries](scientific-motivation-and-boundaries.md).


C-045: Under a *perfect-observation* finite model, an ineffective scheduled fault vector cannot legitimately change a policy's event-detected signal if no held capability, stock, or known disabled-action status changes. **Status: R7 definition and bounded software counterexample; not real-sensor evidence.** See [R7](R7-silent-event-observation.md).

C-046: Changing the observation contract from automatic fault-boundary notification (R3/R6) to change-triggered detection (R7) can alter an executable policy's action history without changing true goal loss. **Status: constructed diagnostic; no predictive/causal H1 inference.**


C-047: One developer-only ridge learner can compare common-fault-cut/topology/inventory baselines against the same model plus the R1 scoped pair indicator under identical pre-shock synthetic inputs, keeping the ideal full-model reference separate. **Status: bounded method comparison, not H1 confirmation.** See [R8](R8-development-predictive-baselines.md).

C-048: Under the declared R6 synthetic common-upstream fault identity, a pair of separately feasible plans is not necessarily an independent physical backup; an R1 predictor with no across-system variation cannot add discriminating signal. **Status: R8 construct-validity diagnostic (pending actual run), not a general mathematical theorem.**

C-049: R8 TRAIN/TUNE comparison (72 training and 12 tuning developer systems) obtained exactly zero incremental expected Brier improvement from the currently defined R1 scoped backup-pair indicator because the indicator was 0 for all 84 models under the declared common-upstream synthetic failure scope. **Status: executed negative developer-only construct-validity/prediction result, not final H1 or universal theorem.** See [R8 archive](R8-development-summary-seed20261101.json).


C-050: In six predeclared artificial R9 physical-control fixtures, a fully declared fault ontology distinguishes two separate event-exposed physical channels from two names for the same channel and a common-cause event, while preserving standard event min-cut controls. **Status: constructed finite examples only, not empirical physical validation.** See [R9](R9-physical-identity-and-budget.md).

C-051: A valid *individually feasible* fault-disjoint pair indicator and minimum event cut can remain unchanged (R1=1, min cut=2) while actual R7 fixed-policy restoration after loss differs between a one-kit and a two-kit system, because only one of the two preparation operations can be executed. **Status: resource/time counterexample, not a new predictive superiority theorem.**

C-052: Under a bounded full-model scenario enumeration where each evaluated timeline tick is one abstract unit and every case actually loses service, the partial evaluated mass yields rigorous conditional restoration lower/upper bounds without a fabricated exact point estimate. **Status: restricted software budget contract; no matched CPU/wall-time/memory across independent algorithms.**


C-053: In the predeclared R9 synthetic mechanism worlds, an exploratory *jointly executable pre-event backup* indicator differs from static separately feasible R1 under shared stock and preparation deadline; this is exactly a conventional augmented-state reachability property independently checkable by exhaustive chronological histories. **Status: bounded constructed-software correctness, not novel theorem or predictive H1.** See [R10](R10-joint-executable-backup-and-process-caps.md).

C-054: R10 launches static R1, augmented-state joint readiness and conventional finite-model policy marginalization in separate Linux subprocesses with the same **enforced 5-s wall/5-s CPU/256-MiB RLIMIT_AS caps** and measures observed time and peak RSS. Their outputs and statistical target remain different, so this is not an equal-objective predictive or work-parity result; the full H1 computation-matching requirement remains unsatisfied. **Status: bounded process-infrastructure validation only.**


C-055: One finite constructed task with a fault at an ex-ante unknown tick 1 or 2 permits a nonanticipative R7 policy to be evaluated under the same early/late prior available to all pre-event predictors; exact same-history conditional restoration is scored through familiar model marginalization. **Status: synthetic development-only software contract, not empirical or novel-theory evidence.** See [R11](R11-unknown-time-matched-task-predictive-pilot.md).

C-056: R11 compares the same trained Ridge conditional expected-Brier objective among raw topology/resource/fault-cut features and two independently computed versions of a prior-weighted joint-preparedness feature, using the same Linux process ceilings. The conventional state DP and independent history algorithm calculate the **same reachability-derived feature**; no independent predictive information is created. **Status: repeated-structure development model comparison, not H1 or external validation.**


C-057: R12 tests generalization only **between hand-designed synthetic action-graph grammars** with non-overlapping semantic graph signatures, not among independently observed physical systems. The cross-grammar holdout has nine direct TRAIN and eighteen distinct staged TUNE configurations repeated across prior settings; no legitimate field-domain uncertainty estimate follows. **Status: development-only representation transfer design, not external H1 validation.** See [R12](R12-cross-grammar-external-validity-readiness.md).

C-058: R12 adds a conventional interaction Ridge predictor and a full known-dynamics pre-fault exact-restoration Bayes reference to the same conditional expected-Brier development comparison as raw and augmented-state readiness learners. The exact oracle has different information/computation advantages and is NOT an equal-capacity learned model. **Status: synthetic standard-baseline stress test; no independent scientific novelty, no empirical H1.**

C-059: R12 produced a **developer-only cross-grammar synthetic** score difference (raw Brier 0.165914979088; raw + conventional interaction 0.165522792238; raw + standard-state readiness 0.164259405297; full-known-model ideal 0.162407769097), on 9 direct TRAIN and 18 staged TUNE graph signatures, repeated in 27/36 prior settings with no graph overlap. This is **not independent physical-system transfer or confirmatory H1**, and ordinary state DP and exhaustive history produce the same forecasts. **Status: executed contrived-transfer software result, not externally validated prediction.** See [R12 exact archive](R12-cross-grammar-results-20261102.json).


C-060: At R13, publisher descriptions of six institutional public datasets (PNNL event-correlated county outages, ORNL EAGLE-I, DOE-417, LANL node failures, Backblaze drive stats and Google cluster traces) do NOT establish the entire same-service actual-loss/restoration/policy observation chain needed for the original H1. **Status: reviewed public metadata ONLY, 0 raw observed rows or independent physical systems admitted; absence of documentation does not prove source records cannot contain further evidence.** See [R13 public source register](R13-public-source-admission-manifest.json).

C-061: An R13 fail-closed prototype distinguishes a genuine pre-fault-active and fault-lost service from unaffected service, missing/censored follow-up, cross-service action joins, post-fault leakage and aggregate counts; passing a schema, even with a self-declared OBSERVED origin, DOES NOT certify physical provenance. **Status: synthetic software contract and real-data feasibility blockers only, NOT H1 evaluation.** See [R13 audit](R13-public-data-admission-and-evidence-gaps.md).

C-062: R13 screened descriptions of six publicly documented real-world data sources and admitted **ZERO** independently verified physical strict-restoration records. Seven SYNTHETIC input-contract controls distinguished restoration, nonrestoration, censoring, no actual loss, aggregate-unit mismatch, post-fault leakage and invalid trajectory joins; no H1 empirical label or scientific novelty inference follows. **Status: executed negative real-data availability/provenance gate ONLY, not evidence of the H1 null.** See [R13 exact audit](R13-public-source-admission-results-20261104.json).


C-063: R14 implements a bounded raw-file intake for a Git-commit/blob-pinned third-party mirror of the released historical LANL failure/interrupt CSV (1996–2005), with real raw node-event rows inspected in CI, exact bytes SHA-256 archived and first-N schema/time quality screened. This validates **a real node-failure file was actually parsed**, not independent authentication of the original LANL distribution or service-goal restoration. A fault's node-level end time does not substitute for same-service goal recovery under a fixed observed policy. **Status: real auxiliary raw-data feasibility with zero original H1 field labels, no inferential validation.** See [R14 methodology](R14-lanl-actual-raw-node-fault-intake.md).

C-064: Initial R14 CI actually downloaded a pinned third-party archived copy of LANL 1996–2005 node failure data (253,144 compressed bytes; 26 CSV columns; 23,739 nonblank data rows; publisher listed 23,741, discrepancy not yet reconciled), and inspected first 256 rows' timestamp and cause fields. SHA-256 ed32fd254a013df79f5f475f4eac85980f7229735e100ac427343ef449a75140 fixes MIRROR bytes only; independent authentication of original LANL content and same-service/policy restoration remain absent. **Status: actual auxiliary node-failure raw records examined; zero external H1 labels.** See [R14](R14-lanl-actual-raw-node-fault-intake.md).

C-065: The second R14 pinned-mirror raw run recorded 23,740 physical CSV lines (one header and 23,739 nonblank data rows), 26 actual fields, and 256 consecutively selected parseable start/fix records with no observed reversed interval in that nonrepresentative sample. Publisher listing of 23,741 records remains **unreconciled with mirror data**; no verified same-service restoration, raw-original byte equality, or H1 labels were obtained. **Status: real-node data-format observation only, no external H1 inference.** See [exact R14 archive](R14-lanl-mirror-raw-audit-20261108.json).


C-066: At R15, the official LANL publisher's source-link probe returned URLError from a GitHub Actions worker; therefore the full original LA-UR failure file was NOT downloaded or authenticated against the R14 pinned third-party mirror. The 26 *actually observed* R14 CSV fields have system/node identity and fault interval but no explicit original-job, checkpoint restart, service-goal or recorded controller-policy identifiers. LANL publisher lists 489,376 System-20 usage and 433,490 event records, but these were NOT inspected for join semantics. Identical node/time overlap cannot establish causally linked restoration of the same original job. **Status: real node-data source/endpoint admission blockers; zero H1 evidence.** See [R15 report](R15-original-source-and-job-lineage-gate.md).

C-067: R15 first official publisher retrieval test in GitHub Actions returned URLError (not a general public-site inaccessibility proof). The 26 actual R14 mirrored LANL fault CSV fields have no explicit per-job restart/service/policy identifiers; separate System-20 usage/event files were published but NOT raw-inspected in R15. All 11 essential independently verified job-to-recovery conditions are unmet and the synthetic temporal-overlap collision demonstration proves that node/time coincidence is not a unique service join. No H1 field label or inferential comparison was produced. **Status: deterministic documented real-data linkage feasibility blocker.** See [R15 archive](R15-node-job-lineage-results-20261108.json).


## R16-A through R16-J — post-R15 development update (2026-11-25)

C-068: R16-A separates predictive H1, exploratory GOG, and causal intervention; B1 distinguishes newly reachable goals from additional routes and joint attainability. B2/B3 distinguish finite projected trace equality from command-response equivalence. **Status: scoped definitions and synthetic counterexamples**, not general representation invariance. See [B1](R16B-core-semantics-contract.md), [B2](R16C-B2-bounded-trace-equivalence.md), [B3](R16D-B3-command-response-policy-equivalence.md).

C-069: B4–B6 introduce hidden event laws, observer-restricted policies, actual loss and same-history recovery, delay/noise, censoring and unknown risk. Two software implementations cross-check tiny cases; B6 corrects pre-event cutoff eligibility without rewriting B5. **Status: provisional developer conformance only**, not empirical calibration or causal effect. See [B4](R16E-B4-hidden-fault-policy-conformance.md), [B5](R16F-B5-strict-restoration-lag-and-censoring.md), [B6](R16G-B6-noisy-observation-and-evidence-gate.md).

C-070: B7 validates manufactured episode envelopes and C1 checks comparator design. Neither authenticates an independent testbed or runs an actual field benchmark. **Status: structural feasibility only, zero independent H1 labels.** See [B7](R16H-B7-independent-testbed-feasibility.md), [C1](R16I-C1-fair-benchmark-design.md).

C-071: C1-Runner executes six learned comparator arms with measured process wall/CPU/RSS and identical Linux CPU/address-space/wall caps. TRAIN/TUNE reuse nine synthetic structures; no independent TEST. **Status: measured developer rehearsal only**, no inferential performance claim. See [R16-J](R16J-C1-runner-measured-development.md).

C-072: C2a proposes a group-disjoint developer comparison with a new dual-stage grammar, preserving static R1 semantics and separating known developer families from sealed P1 families. **Status: development protocol and implementation under review**, no new confirmation or claim of real-system independence. See [R16-K](R16K-C2-grouped-development-and-next-gates.md).

H1 remains DRAFT_NOT_PREREGISTERED, with zero confirmatory samples; R8's negative finding stands. See [dated progress manifest](R16K-progress-manifest.json).


## N1 — retrospective evidence and decision proposal (2026-11-25)

C-073: C2a's completed measured developer run reported grouped DEV_EVAL expected Brier 0.1595602648531204 (raw), 0.16040127346668326 (raw + R1), and 0.1552048132360558 (raw + conventional joint-readiness DP). **Negative developer comparison for R1**, not confirmatory H1 rejection. [CI run](https://github.com/ehsanrs2/Foundations-of-Possibility-Dynamics/actions/runs/45558400768).

C-074: B7a executed local owned-child stop, restart and no-restart controls in CI. Same-ID checkpoint continuation is a local engineering outcome, not independently observed field service restoration. **No independent assessor, no field H1 admission.** See [R16-L](R16L-B7a-local-process-operational-pilot.md).

C-075: N1 checks retrospective R1 information redundancy in the C2a population, with a triangle event-support counterexample delimiting any claimed universal equivalence to the event cut. Proposes pausing R1 confirmatory preparations pending independent critical review and a separate GOG-1 computational research plan. **Provisional decision; historical H1 draft unchanged, no sealed access, zero confirmatory units.** See [R16-M](R16M-N1-novelty-and-R1-decision.md).


## GOG-1a through GOG-2a — review checkpoint (2026-11-28)

C-076: GOG-1a and GOG-1b compare ordinary state-layer search, dominance and shared/goal-wise relevance slicing with exact earliest goal dictionaries in both construction arms. All resource producers and their prerequisite closures are retained. Bounded developer results illustrate work trade-offs; exactness and lower selected counters do not establish a general speedup or novel mathematics. See [R16-N](R16N-GOG1-exact-goal-slicing.md) and [R16-O](R16O-GOG1b-bounded-scaling.md).

C-077: GOG-2a adaptive dependency components preserve exact earliest goal dictionaries on 28 developer fixtures. On the PR and merged-main CI runs, the same deterministic work counts recur, but adaptive grouping has higher median CPU and end-to-end wall than ordinary goal-wise indexing on both runs. **Negative developer result for the proposed grouping method relative to singleton slicing; not independent-domain or statistical rejection of all grouping methods.** See [R16-P](R16P-GOG2a-adaptive-components.md) and [archived CI summaries](R16Q-GOG2a-CI-summary-20261128.json).

C-078: R16-Q proposes pausing adaptive grouping tuning on the reused developer suite and seeking independent critical review before further scientific claims or new prospective comparison. **Proposed decision, not independent reviewer acceptance.** GOG stays descriptive; R1 historical draft and negative results preserved; H1 DRAFT_NOT_PREREGISTERED, zero confirmatory samples or field labels, sealed families untouched. See [review and decision packet](R16Q-GOG-review-and-next-decision.md) and [current progress snapshot](R16Q-progress-manifest.json).


## S1 — bounded operational scientific synthesis (2026-11-28)

C-079: S1 explicitly distinguishes reachable goals, historical GBR gain, R1 scoped supports, R10 joint readiness, retention, actual-loss-conditioned strict same-history restoration and causal intervention. In the finite no-shock unit-tick profile, legal histories correspond to paths in an ordinary layered augmented-state graph, so exact reachability and earliest goal times coincide. This is a scoped representation argument, not an efficiency or mathematical-priority claim. **Status: author/developer synthesis for critical review**, no new experiment or independent validation. See [R16-R](R16R-S1-scientific-synthesis.md).

C-080: S1 retains R8/C2a negative R1 development comparisons, the distinct R11/R12 joint-readiness findings, N1 counterexamples, GOG-2a negative grouping result and B7/R15 evidence blockers. Recommends verified literature comparison and independent critical assessment before further novelty claims or reviewed book revision. **Status: proposed positioning as an operational framework; no completed systematic literature search, independent scientific review, new law, H1 preregistration or confirmatory samples.** See [S1 status](R16R-S1-status.json).


## S2a — targeted prior-art comparison (2026-11-29)

C-081: S2a records thirteen selected foundational/recent source records and the actual targeted web queries, explicitly distinguishes indexed abstracts from accessible article excerpts and book descriptions, and maps the current model to ordinary planning, constrained control, POMDP, reliability, novelty and empowerment. The bounded one-hot stock/time planning compilation and latent loss/regain monitor are scoped analytical correspondences, not new solver results. **Status: targeted developer literature map, not a systematic or independent review, priority finding, or proof of general equivalence.** S2b full-text and broader source review remains open. See [comparison](R16S-S2a-literature-comparison.md) and [source register](R16S-S2-source-register.json). Historical H1 remains unregistered; no sealed access or confirmatory samples.


## S2b — formal prior-art boundaries (2026-11-29)

C-082: S2b extends the targeted map with seven additional source records (including technical documentation) and revisits Bruneau et al. The finite deterministic no-shock unit-tick profile admits a weighted P/T-net encoding with complementary capability places, stock tokens, and a clock. Strict actual-loss-conditioned recovery under a fixed finite policy is expressible through an augmented stochastic-state monitor. Counterexamples distinguish separately optimized probability ratios, post-intervention risk-set selection and GOG from utility. **Status: scoped author/developer derivations and targeted source comparison, not external solver validation, systematic review, independent novelty assessment, or a new causal result.** See [S2b report](R16T-S2b-formal-prior-art.md) and [source register](R16T-S2b-source-register.json). H1 remains unregistered; no sealed access or confirmatory samples.


## S3 — developer novelty disposition (2026-11-29)

C-083: S3 classifies eight candidate claims as established scoped background, provisional integration, an untested methodological question, or unsupported. Retains the framework descriptively, pauses historical R1 and adaptive GOG advantage claims, and proposes withdrawing any current general-science or physical-law claim. D06 asks whether a traceable endpoint-admission workflow reduces assessment errors against competent existing practice; it is a separate review question, not a new H1 or a demonstrated result. All six scientific issues remain open; the independent reviewer template contains no verdicts. **Status: developer proposal, not independent review or scientific acceptance.** See [S3](R16U-S3-novelty-disposition.md), [decision ledger](R16U-S3-disposition.json) and [blank review template](R16U-S3-review-response-template.md). H1 remains DRAFT_NOT_PREREGISTERED, zero confirmatory or independently admitted field samples, sealed families untouched. Historical v0.2 preserved.


## S4 — editorial synthesis v0.3 (2026-11-29)

C-084: S4 rewrites all ten chapters around scoped operational attainability, established comparators, actual positive and negative development evidence, and explicit S3 dispositions. The historical v0.2 text is preserved at the pinned pre-revision commit with recorded blob IDs. The primary R1 and adaptive GOG advantage claims remain paused; D06 is untested and separate. **Status: unreviewed editorial draft, no new scientific experiment, independent review, systematic literature review or empirical validation.** H1 remains DRAFT_NOT_PREREGISTERED, zero confirmatory and independent field samples, sealed families untouched; all six scientific issues remain open. See [revision record](R16V-S4-book-revision.md) and [manifest](R16V-S4-book-revision.json).


## S5 — independent review preparation (2026-11-29)

C-085: S5 provides a reviewer guide, pinned v0.3 source snapshot, blank S3 review form, unsent invitation draft and a review-packet builder with byte-integrity checks. The snapshot's successful book CI is recorded separately from newly generated reading copies. **Status: review preparation only, no reviewer appointed or contacted, no independent judgment, new experiment or scientific promotion.** The original H1, sealed families and six open scientific issues remain unchanged. See [review guide](R16W-S5-review-guide.md) and [packet metadata](R16W-S5-review-packet.json).


## S6b — scoped corrections (2026-12-05)

C-086: S6b addresses RT01–RT05, RT08 and RT10 with text corrections, original-ID B4 prefix replay, conservative B7 retrospective cutoff and interval checks, and targeted developer regressions. Historical S6a findings and S5 packet stay pinned; the successor [repair record](R16Y-S6b-repair.md) specifies tests and remaining limitations. The dedicated workflow compares pinned original B4/B7 diagnostics and archives actual boundary changes. **Status: scoped developer repair, subject to regression verification; no independent scientific validation, causal identification or external solver execution.** RT06/07/09/11/12 remain open; no H1 promotion or sealed access.


## S6c.1 — external deterministic conformance (2026-12-06)

C-087: The owner-reported TINA run on the frozen 11-case, 22-arm deterministic G2 suite agrees with hand expectations and G2 earliest maps and all goal-tick sets. Six focused tests passed locally. The [archived summary](R16Z-S6c1-tina-owner-run-20261206.json) and [interpretation](R16Z-S6c1-tina-results.md) record source and binary provenance limits, per-arm hashes and counts. **Status: scoped external-tool conformance evidence from an owner-provided transcript; raw graph files and binary not independently inspected, no independent replication, novelty, performance, stochastic recovery or empirical claim.** RT09 remains partly unresolved; H1 paused, zero confirmatory and field samples, sealed families untouched.


C-088: The owner-supplied original S6c.1 output archive was inspected directly. All 44 NET/AUT hashes matched its report; a separate marking replay checked graph closure, enabled transition sets, decoded successors and probe results for all 22 finite graphs (116 states, 149 edges). Seven focused tests were reported passing by the owner. See [raw audit metadata](R16Z-S6c1-tina-raw-audit-20261206.json) and [results](R16Z-S6c1-tina-results.md). **Status: scoped raw-artifact verification; no fresh TINA run in the reviewing environment, independent binary authentication, peer review or empirical validation.** Original archive retained separately, RT09 remains partly unresolved, H1 and sealed families unchanged.


## S6c.2 — PRISM DTMC protocol (2026-12-08)

C-089: The owner-provided terminal transcript reports PRISM 4.12 exact execution of all 81 queries across nine synthetic fixed-policy B6 DTMC cases, ending `PASS_SCOPED_PRISM_CONFORMANCE`; the runner also reports exact agreement with its independent rational reference and B6 status masses. The launcher hash and per-case model/transition/state/label hashes are recorded in [the owner-run report](R16Z-S6c2-prism-owner-run-20261208.md). **Status: OWNER-RUN PASS REPORTED; raw archive review pending.** The `.tar.gz` was created by the owner-reported command but has not yet been uploaded or inspected here. This is only a synthetic translation/conformance check under stipulated priors and sensor parameters—not validation of those assumptions, real-world probabilities, general POMDP/MDP validity, causal effects, novelty or H1. H1 remains paused; zero confirmatory samples and field labels; sealed families untouched. See [S6c.2 protocol](R16Z-S6c2-prism-protocol.md) and [owner-run report](R16Z-S6c2-prism-owner-run-20261208.md).
