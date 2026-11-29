# Chapter 2 — Relationship to existing research

**Status: targeted literature comparison, not a systematic or independent review.**

## 2.1 Reachability and viability

Ordinary planning already represents actions with preconditions and effects (Fikes and Nilsson, STRIPS, 1971). Temporal and numeric resource planning (Fox and Long, PDDL2.1, 2003) extends this modeling family. Viability theory (Aubin) asks whether dynamics can remain within admissible constraints, which differs from reaching a specified goal by a deadline. Neither a reachability query nor its combination with constraints is new merely because we call an action generative.

## 2.2 Adjacent possible and novelty

Tria et al. (2014) model correlated novelties and expanding opportunities; Di Bona et al. (2025) study higher-order novelties. Loreto, Servedio and Tria's The Science of the New (2026) is a direct antecedent to the broad ambition of a quantitative science of innovation. Our model fixes a type universe, unlike stronger notions of evolving representation. It is not a first theory of novelty. The 2026 book was examined at publisher-description level, not chapter by chapter.

## 2.3 Formal correspondences

| Established family | Closest object here | Limit of correspondence |
|---|---|---|
| STRIPS / PDDL | Actions, resources, horizon | Scoped deterministic compilation, not a new planner |
| Weighted Petri nets (Murata, 1989) | Stock tokens and capability transitions | Explicit complementary places and clock; no concurrent semantics asserted |
| Factored planning (Brafman and Domshlak, 2006) | Dependency-based goal decomposition | No superiority over their algorithm established |
| POMDP (Kaelbling et al., 1998) | Policies on observable histories | Latent loss monitor is not controller input |
| Probabilistic model checking (PRISM; Baier et al., 2014) | Conditional reachability after actual loss | Same fixed policy in both probabilities, not separate optimization |
| Fault trees (Ruijters and Stoelinga, 2015) | Event supports, cuts, common cause | No physical ontology or recovery calibration from cut alone |
| Resilience (Bruneau et al., 2003); Logothetis and Trivedi (1997) | Retention, detection delay, restoration and shared resources | Endpoint identity and policy must be explicit |

Chapter 3 explains why the bounded deterministic model can be encoded in ordinary state graphs and weighted P/T nets. Chapter 4 gives a fixed-policy restoration ratio. These are scoped explanatory correspondences, not external solver benchmarks.

## 2.4 Empowerment, real options and evolvability

Empowerment (Klyubin et al., 2005) concerns action-channel capacity, not a count of predicates. Real options (Dixit and Pindyck) concern the value of choices and timing under uncertainty, not the number of named reachable goals. Evolvability (Wagner and Altenberg, 1996) relates variation and genotype–phenotype mapping to the capacity for evolutionary improvement. Construction inside a fixed type vocabulary does not establish that capacity. Principal stratification (Frangakis and Rubin, 2002) is relevant when construction changes eligibility for loss; a conditional restoration comparison is not automatically causal.

## 2.5 Evidence and access

The [S2a source register](../research/R16S-S2-source-register.json) and [S2b register](../research/R16T-S2b-source-register.json) contain twenty distinct selected records including technical documentation, with search strings, access levels and failed retrievals. Many entries are abstracts or publisher descriptions. The [S2a comparison](../research/R16S-S2a-literature-comparison.md) and [S2b technical comparison](../research/R16T-S2b-formal-prior-art.md) document the actual scope. Full-text reliability, planning and novelty comparisons, comprehensive search and independent review remain open.

## 2.6 Disposition

The finite mathematical foundation is established machinery, while the integration of creation, loss, retention and regain is a provisional organization of concepts. The record does not support scientific priority or an independent discipline. See [S3](../research/R16U-S3-novelty-disposition.md) and the [bibliography](../references/references.md).
