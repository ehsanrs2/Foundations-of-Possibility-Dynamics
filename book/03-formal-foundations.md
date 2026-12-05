# Chapter 3 — A finite mathematical model

**Status: definitions and scoped correspondence; not a new general transition theory.**

## 3.1 State and capabilities

In a broad model, the state is $(C_t,r_t,e_t)$, where $C_t\subseteq U$ is a set of held capability types, $r_t$ is a resource vector and $e_t$ represents environmental conditions. Specify the finite type universe $U$, goal predicates, horizon, initial inventory, admissible actions, and whether cost is cumulative or consumable stock. A fixed type universe is not open-ended novelty.

The implemented deterministic G2/GOG profile is narrower: a fixed finite type vocabulary, named goals tested by membership in the held set, durable capabilities, nonnegative integer stock, positive prerequisites, single-output atomic unit-tick actions and optional WAIT. There is no independent environmental transition in this no-shock profile. The broader predicate notation below denotes the membership test in the executable profile; arbitrary predicates would require a separately specified encoding. An action $a$ has prerequisites $P_a$, output $o_a$, consumption $k_a$, yield $y_a$, and a construction flag. It is legal if $P_a\subseteq C_t$ and $r_t\geq k_a$ componentwise. The next state is

$$
(C_{t+1},r_{t+1})=(C_t\cup\{o_a\},r_t-k_a+y_a).
$$

Even if the output is already held, an action may consume or yield resources. WAIT preserves state and advances time. This profile does not implement arbitrary latency, real-valued resource dynamics or concurrent actions. Shock extensions require an explicit event boundary and persistent disabled-action state.

## 3.2 Reachability and joint feasibility

For the deterministic no-shock profile and permission set $E$, define

$$
\mathcal R_E(s,H)=\{g\in\mathcal G:\exists\text{ legal history in }E,\exists t\le H,\ g(s_t)=1\}.
$$

The reference state s, horizon H, fixed registered goals and permission arm E must be stated. Acquisition is an actual state transition on a trajectory; a newly attainable goal under nested permissions is an existential contrast, not necessarily an executed acquisition or creation of a new type. The reachability evaluator uses the full modeled state; this does not imply the controller observes it. Each goal may have a different witness history. Joint attainment requires one history reaching a state satisfying the conjunction; individual reachability does not imply it. A resource budget of one kit may allow either of two constructions but not both. A closure that ignores stock, time or AND-prerequisites can be incorrect.

## 3.3 Ordinary state-space and Petri-net correspondence

Construct a layered graph with vertex $(t,C,r)$ and an edge for every legal action and WAIT. Resource coordinate $i$ cannot exceed its initial value plus $H$ times the maximum nonnegative one-step yield. Induction on the tick establishes legal history/path correspondence, so named reachable goals and earliest times coincide. The graph can be exponentially large; this is not a performance bound.

A weighted place/transition net gives another encoding. Each capability has complementary present/absent places carrying one token in total. Resource tokens implement weighted consumption and production. A one-hot clock serializes actions. Prerequisite self-loops test presence; separate variants for an absent or already-held output implement set union without duplicating tokens. These invariants preserve legal action histories and earliest goal ticks, separately under each permission set. The derivation is in [S2b](../research/R16T-S2b-formal-prior-art.md); no external net solver was executed.

## 3.4 Faults, observations and policies

A fault at a specified boundary can remove held capabilities, destroy stock (with a nonnegative remainder) and disable actions. The event realization may be latent. An executable policy chooses actions from the admitted observation and command history, not future faults or evaluator truth. In B4–B6, exact finite developer models distinguish latent event states, delivered observations, acceptance history and delayed/noisy sensors. A silent no-effect event must not give the policy a privileged notification. The controller and evaluator roles must be separated.

A fixed policy with its memory, pending observations and physical state induces a finite stochastic model in the bounded profile. Augment it with hidden evaluator flags for actual loss and subsequent regain; the controller does not receive these flags. This enables ordinary probability propagation for strict restoration. Optimization of terminal possession is a different problem from evaluating this fixed-policy endpoint.

## 3.5 Limits and representation

Bijective relabeling with preserved semantics is a weak invariance. Splitting a physical component, adding bookkeeping rules, or changing the goal ontology can alter counts and event supports. Behavioral equivalence requires a declared projection and command/response contract, not just label matching. B2/B3 are bounded deterministic trace/response checks, not a general stochastic equivalence theorem.

See [S1](../research/R16R-S1-scientific-synthesis.md), [S2a](../research/R16S-S2a-literature-comparison.md), [S2b](../research/R16T-S2b-formal-prior-art.md) and [Appendix A](../appendices/A-mathematical-propositions.md). The broad original formalism and development history remain in the [historical text](https://github.com/ehsanrs2/Foundations-of-Possibility-Dynamics/tree/6ef13ee91684dc55f0bd1c33fa5e16c7213968a5/book).
