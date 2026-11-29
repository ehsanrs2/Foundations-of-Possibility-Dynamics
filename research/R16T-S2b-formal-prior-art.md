# R16-T / S2b — Formal prior-art boundary and causal estimands

29 November 2026. Source main 03798a28065509f9501d163f4df9ee2c59d36f51 (merged #50). Targeted follow-up to S2a; not independent or systematic review. No external solver run, new predictive benchmark, field sample or H1 test.

## 1. Scope and source access

The [register](R16T-S2b-source-register.json) records seven new selected records (including the PRISM manual), one revisited source and the actual targeted queries and retrieval limits. Murata technical text was retrieved in the earlier session and indexed excerpts remain accessible; direct reopening and page images failed. The Baier extended paper was available as extracted text (abstract, introduction and start of Section 4), but page rendering failed. Wagner and Altenberg's first article page and abstract were visually checked. The principal-stratification and network-recovery records are abstract-level; the investment book is a publisher record, not a read chapter. No claims of comprehensive theorem review or search completeness.

## 2. Established comparators

| Record | Prior work and relevance | Remaining boundary |
|---|---|---|
| L14 [Murata 1989, Petri nets: Properties, analysis and applications](https://www-dssz.informatik.tu-cottbus.de/publications/materials/Murata_1989_pn_survey.pdf), Proc IEEE 77(4), 541–580 | Weighted firing and complementary-place constructions provide ordinary resource and Boolean-state representations. | The reduction below is our scoped derivation, not an attributed theorem about GOG. |
| L15 [PRISM manual: Syntax and Semantics](https://www.prismmodelchecker.org/manual/PropertySpecification/SyntaxAndSemantics) | Official examples include conditional probability as a ratio of probability queries. | A fixed-policy restoration monitor is needed; no PRISM execution. |
| L16 [Baier, Klein, Klüppelholz & Märcker 2014, Computing Conditional Probabilities in Markovian Models Efficiently](https://wwwtcs.inf.tu-dresden.de/ALGI/PUB/TACAS14/conditional-tacas14-extended.pdf) | Conditional temporal properties in Markov chains and conditional reachability optimization in MDPs are established research problems. | Do not transfer their algorithmic complexity result to arbitrary partially observed restoration policies or the book's broad model. |
| L17 [Dixit & Pindyck, Investment under Uncertainty](https://press.princeton.edu/books/ebook/9781400830176/investment-under-uncertainty-pdf) | Relevant real-options antecedent; value of the ability to invest is a different question from counting reachable goals. | Publisher record only; no chapter-level comparison. |
| L18 [Wagner & Altenberg 1996, Complex Adaptations and the Evolution of Evolvability](https://arep.med.harvard.edu/pdf/Wagner96.pdf), Evolution 50(3), 967–976 | Evolvability concerns how variation maps to phenotypes capable of improvement; representation and modularity matter. | GOG fixes its represented types and goal ontology; it neither models a genotype-phenotype map nor estimates evolutionary improvement. |
| L19 [Frangakis & Rubin 2002, Principal Stratification in Causal Inference](https://pubmed.ncbi.nlm.nih.gov/11890317/), Biometrics 58, 21–29 | Conditioning on post-treatment outcomes can undermine a causal comparison; principal strata use joint potential values. | The causal track needs its own estimand and identification assumptions. No effect identified here. |
| L20 [Logothetis & Trivedi 1997, The Effect of Detection and Restoration Times for Error Recovery in Communication Networks](https://research.ibm.com/publications/the-effect-of-detection-and-restoration-times-for-error-recovery-in-communication-networks) | Markov regenerative reward models distinguish failure, repair, detection and restoration and account for resource contention. Direct antecedent to part of B4–B7's problem space. | Abstract does not establish exact endpoint equivalence or provide a measured comparator for the project. |
| L07 [Bruneau et al. 2003, seismic resilience framework](https://journals.sagepub.com/doi/abs/10.1193/1.1623497) | Complementary reliability, consequence and recovery-time objectives; redundancy and resources contribute to resilience. | Revisited S2a source. Not an exact proof of equivalence or a new metric priority claim. |

## 3. Scoped constructive reachability reduction to weighted P/T nets

Use only the deterministic no-shock, unit-tick, finite-capability profile of S1: held capability set C, resource vector r with nonnegative integer entries, horizon H, action prerequisite set P, single output o, consumption k and yield y, and construction flag. WAIT advances the clock. Capabilities are durable. No negative prerequisites, concurrency, or external events.

Represent every capability c by two places c_present and c_absent with exactly one token in their union; initialize from C. Use one resource place per resource coordinate with r_i tokens. Introduce H+1 clock places T_0,...,T_H with exactly one clock token. At each t below H, introduce action transitions:

* Consume the T_t token and produce T_(t+1). For prerequisites other than o use a unit self-loop on the present place. Input resource weights are k_i and output weights are y_i; both arcs are allowed on a resource place.
* If o is absent, consume its absent token and produce its present token. Include this variant only if o is not a prerequisite.
* If o is present, use a single unit self-loop on o_present, covering both its held-output test and any identical prerequisite (do not double the input weight). Preserve the absent place. The action still consumes/yields resources; an already-held output does not imply a no-op.
* WAIT is a clock-token transfer without other arcs. E0 omits generative transitions; E+ includes them. At T_H no further transition is enabled.

**Argument:** the complementary-place and clock invariants hold initially and are preserved by every enabled transition. The resource input arcs enforce the same pre-action affordability test, and firing produces precisely r-k+y. The two output variants implement set union rather than duplicate tokens, and the prerequisite self-loops enforce positive prerequisites. At an encoded legal state each legal original action has precisely one enabled variant at that tick, and each enabled transition decodes to a legal action or WAIT. Induction on the clock proves a labeled history correspondence up to variant labels. Each individually attained goal and its earliest tick therefore agrees between the original and the net, separately in E0 and E+. Consequently the GOG set difference is preserved. The net is bounded over H because resource increments are bounded per step. No claim is made about arbitrary Petri-net reachability, general fault/POMDP equivalence, or complexity advantage. The tick places serialize actions; this construction does not preserve general concurrent semantics.

This is an explanatory encoding using established machinery. It narrows the claim of a distinct mathematical foundation; a real external-net comparison would require a separately checked translation and solver execution.

## 4. Conditional restoration, fixed policies and optimization

Following S1/S2a, for the fixed policy and complete follow-up let L mean a declared active goal was actually lost at the fault boundary, and R mean that same goal was subsequently regained by H. The hidden monitor sets lost only on actual fault-caused loss and then sets regained_after_loss on subsequent reacquisition; flags are absorbing. Use latent state, pending observations, event chronology and policy memory in the induced finite DTMC. The controller does not receive monitor flags or latent truth unless admitted by its original information contract. If a physical tick has several encoded substeps, use an explicit clock or a corresponding encoded-step bound, not H blindly.

For a fixed policy and admitted stochastic law, the conditional endpoint is

    q(pi) = Pr_pi(L and R) / Pr_pi(L), if Pr_pi(L) > 0.

With one transition per tick and appropriate monitor updates, illustrative PRISM queries are P=? [ F<=H "regained_after_loss" ] and P=? [ F<=H "lost" ]. Divide only when the denominator is positive and both queries refer to the **same induced policy model**. This is conceptual, not executed or verified PRISM syntax for an exported model. An unknown field eligibility or incomplete follow-up is not a zero probability. L15 provides an example of a ratio of probability queries; L16 treats conditional temporal probability computation and optimization more generally.

**Optimization counterexample:** consider two available policies with exact model probabilities:

| Policy | Pr(L) | Pr(L and R) | q |
|---|---:|---:|---:|
| A | 1/2 | 1/2 | 1 |
| B | 1 | 3/4 | 3/4 |

The maximum conditional probability is 1, but the ratio of separately maximized numerator and denominator is 3/4. The optimum of the ratio is not obtained by dividing independent optima. These stipulated probabilities are a mathematical counterexample, not experimental data. A standard control comparator must optimize the same objective with the same information restrictions; a terminal goal probability is not a substitute.

## 5. Causal conditioning: prevention can change the risk set

For two equally frequent latent strata A and B, consider a construction intervention that prevents the loss in A and changes nothing in B:

| Stratum | Without construction | With construction |
|---|---|---|
| A | actual loss, then regain | retained, no loss |
| B | actual loss, no regain | actual loss, no regain |

Loss risk drops from 1 to 1/2; strict restoration among the lost falls from 1/2 to 0; unrecovered-loss mass remains 1/2. The always-loss stratum B has unchanged outcome. No causal harm to restoration in that stratum follows from the observed conditional comparison. The risk set changed. This is a finite counterexample, not a claim about a sampled population. For a single fault and complete follow-up, the probability of loss without regain equals Pr(L) - Pr(L and R). Under recurrent losses, that event is not automatically terminal unavailability.

L19 is the causal antecedent for post-treatment selection. The project needs to distinguish intervention effects on loss risk, joint loss-and-regain, unresolved loss, and restoration among a defined potential-outcome stratum. Principal-stratum membership is not generally directly observed or identified by randomization alone. No causal estimand is adopted as a replacement for the historical fixed-policy H1.

## 6. Capability count, value and evolvability

For nested permissions and an unchanged objective, the optimum of a utility maximization over a larger feasible policy set cannot be lower (provided old policies remain admissible). Yet GOG can be positive with zero incremental optimal value. For example, an optional costly action makes a new named goal reachable, but that goal has zero utility and no other beneficial effects. Ignoring the action remains optimal. GOG counts an attainment difference, not option value, willingness to pay, probability of future success, or information-theoretic control. L17 is a lead for a deeper real-options comparison, not a claim this simple observation appears in a particular chapter.

L18's representation issue reinforces the distinction between changing the set of held capability instances within a fixed type universe and changing the map that generates possible phenotypic variation. The current G2 model provides the former only. Open-ended evolution, adjacent possible and unrepresented novelty are not established by the current implementations.

## 7. S3 decision boundary

S2a's thirteen records plus seven additional selected records now give twenty unique records including technical documentation, not twenty full-text reviewed papers. The synthesis and reductions support these conclusions:

* The current bounded deterministic core is expressible by ordinary planning and weighted P/T nets. Fixed-policy restoration is expressible via a monitor and ordinary probabilistic reachability.
* R1 predictive advantage remains unsupported in the existing development record (R8 null, C2a negative). GOG adaptive grouping remains negative versus ordinary singleton indexing in the reused development suite. Do not reopen these by changing the outcome after seeing results.
* A possible contribution is an explicit, auditable operational framework separating creation, loss, retention and regain, with honest negative examples and verified scoped encodings. Its originality and practical value remain unestablished.
* Next S3 should issue a **developer novelty disposition and external-review packet** with each candidate contribution, strongest known antecedents, the exact remaining distinction, required evidence and retirement criterion. It is not independent peer review. A systematic search, full-text reliability/real-options comparison, stronger external planner/model-checker evaluation and independent evidence remain open.

Preserve the historical [S1 synthesis](R16R-S1-scientific-synthesis.md), [S2a comparison](R16S-S2a-literature-comparison.md) and [N1 decision](R16M-N1-novelty-and-R1-decision.md). H1 is DRAFT_NOT_PREREGISTERED, sealed families untouched, zero confirmatory or independently admitted field samples. No new experiment or general scientific law is claimed.
