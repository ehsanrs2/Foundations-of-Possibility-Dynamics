# Chapter 4 — Candidate measures and consistency

**Status: descriptive measures, historical candidates and distinct endpoints.**

## 4.1 Why new-goal counts miss resilience

Let $\mathcal R^0$ and $\mathcal R^+$ be individually reachable registered goal sets without and with optional construction, all other initial conditions, constraints and goals fixed.

$$\mathrm{GOG}=|\mathcal R^+\setminus\mathcal R^0|.$$

Every baseline history remains legal in the enlarged permission set. Thus $\mathcal R^0\subseteq\mathcal R^+$ and GOG is nonnegative. This is definitional, not a new law. Adding an intermediate reachable bridge to the registered goals may change GOG without changing the action system. GOG neither counts backup routes nor measures utility, joint feasibility or probability.

## 4.2 Historical generative backup redundancy gain (GBR)

For baseline-reachable goal $g$, let $\mathcal P_g^j$ be the individually feasible plans under permission arm $j\in\{0,+\}$. With a declared failure-exposure universe $F$, $D_F(p)$ is the support of plan $p$ intersected with $F$. The historical binary indicator and gain are

$$b_g^j=\mathbf{1}\{\exists p\ne q\in\mathcal P_g^j:\ D_F(p)\cap D_F(q)=\varnothing\},$$

$$\mathrm{GBR}_{gain}=\sum_{g\in\mathcal R^0}(b_g^+-b_g^0).$$

Under unchanged exposure and nested feasible plan sets, each difference is zero or one; therefore the gain lies between zero and the number of baseline goals. These bounds refer to the historical mathematical definition, not an assurance of physical independence. Empty exposure makes the disjointness predicate vacuous, duplicate aliases can create artificial pairs, and zero deadline slack can render a pair practically fragile. Preserve the historical quantity rather than retrospectively editing its definition.

## 4.3 Scoped physical R1 and joint R10 readiness

R1 is the later scoped pair candidate under a declared physical event ontology. Each individually feasible plan has canonical key K=(goal, set of physical mechanism IDs, duration, cost) and the union of its declared exposed event IDs as its footprint. After normalization, an empty plan set yields zero; any unmapped support is rejected; if any feasible normalized path has an empty exposed footprint, the whole assessment is undefined (INSUFFICIENT_FAULT_COVERAGE), even if two other paths have disjoint footprints. Otherwise the indicator is one exactly when two different canonical keys have disjoint exposed event footprints. Shared protected mechanisms are allowed; distinct keys do not imply disjoint physical mechanism sets. Protected dependencies require justification. A model label is not independently authenticated physical identity. See [Appendix C](../appendices/C-fault-event-ontology.md).

A disjoint pair of nonempty event footprints requires a minimum hitting set of size at least two. The reverse fails: footprints {a,b}, {b,c}, {a,c} have hitting-set size two but no disjoint pair. The distinction between packing and transversal size is familiar combinatorics.

R10 instead asks whether a **single** legal pre-event prefix can prepare the channels under shared stock and a common deadline. It is ordinary augmented-state feasibility, not R1 and not the original GBR gain. N1 found R1 redundant with raw mode/stock in the C2a population; same R1 and cut can correspond to very different exact recovery probabilities. See [N1](../research/R16M-N1-novelty-and-R1-decision.md).

## 4.4 A potential trivialization

If the complete admissible input is $X$ and a feature is deterministic $Z=f(X)$, then $(X,Z)$ has no additional information about a target beyond $X$. A restricted predictor may nevertheless benefit from a summary that makes learning or computation easier. Test that benefit under matched information, training and complete compute accounting. The R8 and C2a development results do not show such benefit for R1; they do not prove universal uselessness.

## 4.5 Retention and strict restoration

For a fixed policy $\pi$, let $L$ mean a named goal was active immediately before a fault and absent immediately after. Let $R$ be its subsequent reacquisition on that same trajectory by $H$ (set only after true loss). The conditional target is

$$q_\pi(X)=\frac{\Pr_\pi(L\cap R\mid X)}{\Pr_\pi(L\mid X)}$$

when the denominator is positive and the follow-up complete. The model evaluator observes the latent state; the acting policy only sees its admitted history. Retention and first attainment are not restoration. Unknown risk and censored follow-up are separate dispositions, not zeros. The numerator and denominator must refer to the same policy: a ratio of separately optimized probabilities need not optimize the ratio.

## 4.6 Hypotheses and value

GOG is a descriptive permission contrast. Historical H1 concerns incremental prediction of actual-loss-conditioned restoration by pre-fault R1; it is paused, unregistered and untested confirmatorily. Causal intervention effects need a separate design. Increasing optional feasible actions cannot reduce optimal utility under unchanged objectives and nested policies, but a positive GOG may add no value. Neither R10 nor D06 replaces H1.

For exact historical definitions and counterexamples see [Appendix A](../appendices/A-mathematical-propositions.md), [Appendix D](../appendices/D-predictive-estimands.md), and the [pre-revision chapters](https://github.com/ehsanrs2/Foundations-of-Possibility-Dynamics/tree/6ef13ee91684dc55f0bd1c33fa5e16c7213968a5/book).
