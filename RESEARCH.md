# Research log

## 26 December 2026

**Question.** Does every graph have a clique transversal of size at most $n-H(n)$? The general question remains open. See [sources](SOURCES.md) for all thresholds used below.

**Selecting the gap.** The short public summaries stop at different places. The original K4-free route through twelve had an exception at 53. Exten298's intermediate theorem covers that case for K4-free graphs. The research archive of twinkevangelism leaves three configurations for the unrestricted order 53 after eliminating larger cliques. We targeted that gap in this particular approach. We subsequently learned of the earlier argument by 21ybv, recorded below.

**Approaches set aside.** Projecting every graph to a triangle-free edge set that meets all its maximal cliques would be convenient, but in the K4-free case this would force an edge two-colouring avoiding monochromatic triangles, which fails in general. Even deleting just one edge safely can fail everywhere on the line graph of the complete graph on five vertices. The [example](example.py) checks this directly. Trying to treat two ports of a doubled pair identically also misses the possibility that the two endpoints protect different triangles.

**Steps retained.** A marked anchor can protect one of its spokes when the other spoke endpoints are chosen compatibly. Coordinating these choices around a four-clique leads to a short limit on the local costs. In the last configuration, counting only additions that keep the entire initial support misses an exchange. Dropping one port at a target can admit two singletons. Its missing zero-degree contribution is already budgeted twice, sufficient even if both endpoints make that exchange.

**Falsification and checks.** Two adversarial AI reviews examined the written reduction and the finite enumeration separately. One review also checked the cited formal statements and the direction of the numerical bounds. The code review reconstructed the projection and local selections independently. During development a deliberately looser neighbourhood test produced an extra low-cost graph consisting of two triangles sharing an edge. In a support this would give two four-cliques sharing a triple, already excluded in section 6. The final code and text explicitly enforce this hypothesis. The independent audit uses sets on labelled vertices and recovers the conclusions. A separate illustration checks all subsets of a ten-vertex graph. We have not compiled the external Lean projects locally, repeated the prior Ramsey upper-bound searches, or obtained human review.

**Next mathematical question.** At the next threshold one needs a reduction for $\beta\le12$ starting at 61 vertices. The analogous four-clique supports can have nine members and the residual independent-set bound becomes nine. The old edge-cost table no longer applies. A useful next test is to couple the residual degree counts at different anchors or find a stronger exchange respecting both endpoints of a repeated pair. No result at that threshold is claimed in this note.

## First external reading and correction

The [first reading](https://erdosproblemaday.com/submission/5jroao) of
[43af857](https://github.com/elcontemplador/erdos-151-clique-transversals/tree/43af857a9dd1a0fab4e9fe2de9bbce34f7ce4f3d)
returned PARTIAL pending a second assessment. The reviewer checked
§§7–9, recovered the bounds 396 and 402, reproved §4 with a proper
subset of the support and ran all four programs. Their separate
enumeration agreed on the 1/9/3 cases, 35 doubled supports and 348
ordered pairs. The first reading did not reconstruct §§2–6 in full
or rebuild the external Lean proofs.

The same review drew our attention to [21ybv's earlier argument](https://github.com/21ybv/erdos-clique-transversals/blob/50f9ec5c3e6e93190800a8d1a999897003d31e40/proofs/151/PROOF_upto60_simple.md).
We verified its stated scope at the November commit and checked
the December preprint's title, abstract, date and byline against
[the DOI metadata](https://doi.org/10.5281/zenodo.24753679). We have
corrected the descriptions of the consequence. The order-53 gap was
specific to the approach we followed. No priority claim is made for
the bound through 60.

On reading §§1, 3 and 8 of 21ybv more closely, we found the certificate
conclusion there appears to subsume the structural one here as well.
See [sources](SOURCES.md) for the exact implication and the difference
between the setup in §3 and the estimates in §8. We focus on the
argument and its reusable lemmas.

**Further exploration.** An [internally reviewed extension](next/CAP13.md) of the deletion proof
works at order 63 with free number at most twelve. However, the
[earlier project summary](https://github.com/21ybv/erdos-clique-transversals/blob/50f9ec5c3e6e93190800a8d1a999897003d31e40/proofs/151/MAIN_THEOREM.md)
already reports triangle-free certificates whenever $n-m\ge3k-17$
and $m$ forces a free $(k-3)$-set. Taking $k=13,m=41$ also gives
63. We set aside a separate submission at that order. The concrete
remaining targets for our method are orders 61 and 62.

## Review update · 26 December 2026

At 16:11 UTC [Erdős Problem a Day](https://erdosproblemaday.com/submission/5jroao)
reported **VERIFIED** for the order-53 argument at
[43af857](https://github.com/elcontemplador/erdos-151-clique-transversals/tree/43af857a9dd1a0fab4e9fe2de9bbce34f7ce4f3d).
A third reader covered §§2–6. The reviewers report two independent
readings of every section, an independent implementation reproducing
the 52, 48, 20, 6, 6 projection counts and the six rows, a check of the
five published edge minima, and clean Lean builds of the two prior
results with a bridge to the hypotheses in the corollary. These were
AI reviews. The order-63 supplement was outside their remit.

The two textual clarifications suggested by the reviewer now appear
in §§3 and 5. The open-neighbourhood bound excludes clique sizes
above twelve. The extra saving in the repeated crossings works
independently of the size of the zero-trace set. The tabulated
inequalities only use it at $z=26$.

## Level thirteen · 26 December 2026

**Target.** We sought a certificate in the two unrestricted orders
left by the order-63 result, 61 and 62. The [new proof](threshold/THIRTEEN.md)
uses a different strategy and also gives all previous levels. See the
[attribution and comparison](threshold/CREDIT.md) for the roles of
Exten298, 21ybv, twinkevangelism and other contributors.

**Obstacles and changes.** Attempting to force a four-clique-free
spanning graph through individual edge deletions gave too little
slack. We instead exclude only five-cliques, proving the required
edge prices for the residual graphs using the degree-eight case of
the local theorem. At order 61 the resulting count would force
$645\le630$. For the remaining graph we work with a minimal subgraph
lacking a certificate for its own maximal cliques. The full lists of
patterns across a common edge allow four-cliques while controlling
the number of triangles. Grouping half-unit charges by a common
retained contact improves the pivot bounds. Weighted contacts bound
the overcount when several exchanges share a witness.

**A failed proof step.** A first version used a claimed uniqueness
of the connected locally Wagner graph. The [October account](https://erdosproblemaday.com/day/151-k10-the-core-is-locally-wagner)
gave a counterexample which we [reconstructed](threshold/flags.py).
We removed the classification entirely. Equality in the incidence
bound leaves order eight and size twelve at every link. A fresh
transfer test on all such links gives 163, 87, 12, 0 states.

**Checks.** The two [implementations](threshold/CHECKS.md) agree
on all 9,941 candidate link types and every state at eight stages.
The five explicit Ramsey graphs pass the independent-set checks.
Separate AI reviewers checked the revised local argument and the
host, pivot, exchange and lower-level arguments. This proof assumes
the cited Ramsey values and edge minima. There is no claim of
external verification of this new note here.

**Next mathematical question.** Can the fourteen-vertex guarantee
be brought down to the actual jump at $R(3,14)$? The
[order-71 theorem](https://doi.org/10.5281/zenodo.25332928)
uses the absence of four-cliques. At free number thirteen, formula
(H) leaves both five- and six-cliques at order 67. The present
argument alone does not settle those cases.

## Further work on 26 December 2026

The [marked argument](marked/SEVENTY_ONE.md) gives the fourteen-level bound from order 71 for unrestricted graphs. It uses the two-centre and three-leaf framework of Carlos Ibáñez Sánchez. The order-72 version keeps independent neighbours. At order 71 the centre can keep some additional neighbours across triangles, using two possible candidates in one exceptional step. The final state transfer removes all 39 dense types in the first pass.

Earlier drafts needed two corrections. For a diamond with one triangle already hit by two outer marks, use an outer edge of the unhit triangle. For the four-cycle exclusion use the degree in $G[N_F(v)]$ to certify the common spokes, while keeping the actual common count to size the exterior reserve. The scripts and corrected arguments received separate internal checks. Neither the order-71 extension nor the order-72 proof has an external verdict here. No claim of priority or of a full solution is made.

## Order 70 in the four-clique-free class · 27 December 2026

[Proof](marked/SEVENTY_TF.md). Simply lowering the deletion budget in the order-71 method leaves positive contributions, even in triangle-free links. Allowing all seven-mark inputs also ran into endpoint and lifting obstructions. We use a short explicit list of additional path patterns, and a six-cycle with two missing alternating triangles. The exceptional placement for three disjoint three-vertex paths would require three ordinary vertices to see pairwise distinct ends of the same path.

Testing three four-point reserves up to the identifications in the code left 27 placements in 10,370. Their pairwise intersections force each support to equal the symmetric difference of the other two. Comparing different triples at a fixed centre removes the last positive contributions. Equality holds throughout by incidence rank. The order-ten links then allow a better five-point reserve at a neighbouring vertex, since the link and its ambient graph must coincide there too.

The first version used two Boolean solvers to check the smaller endpoint problems. The public check branches directly on triangles, and at ten endpoints uses two triangle-free vertex classes. All four main commands run without third-party packages. Extra checks count labelled placements via the seven Venn regions and build links by a different deletion order. These checks are internal. None of the subsequent extensions is part of the original tracker verdict.

The remaining order-70 question for this approach is how to allow four-cliques. They complicate both the marks on exterior neighbours and the argument from repeated supports. The general Erdős problem stays open.

## 27 December · Allowing four-cliques at order 70

[Proof and reproduction](marked/SEVENTY.md). The path selection lemma needs simultaneous certificates when both a marked core of ten points and several ordinary components are possible. Even after extending the library of paths, the naive three-leaf strategy still left obstructions. We separated the two exterior choices at adjacent leaves. In a minimum positive intersection, the omissions made at one leaf also remove points at the other. The limiting pair with identical neighbourhoods cannot occur in a minimum obstruction. Independent four-sets and alternative retained neighbours are also used.

The ten remaining dense types all disappear at the first transfer. This is a finite extension and does not settle the gap at 67–69. The code uses Boolean solvers and direct finite enumeration. The earlier external verdict concerns a different threshold.

## External review of the preceding threshold · 27 December 2026

[Erdős Problem a Day](https://erdosproblemaday.com/submission/jnk52w) checked the threshold-13 proof and independently reproduced the local link calculation at 877f048. The reviewer found no earlier unrestricted claim for orders 61–62 in their search. The [order-53 review](https://erdosproblemaday.com/submission/5jroao) also records a correction of priority in favour of 21ybv. The two verdicts leave the threshold-14 work above outside their scope.

## Order 69 without four-cliques · 27 December 2026

The [calculation](marked/sixtynine/PROOF.md) compares the triangle and edge counts by two routes. In an edge-minimal obstruction the triangle equations have full column rank. To contradict this, a table of directed incidence prices uses the two ends of each edge and the next position in a triangle. Its 442 integers pass 1,218 vertex and 2,734 triangle tests. The smallest strict vertex slack is 41 in units of 1/25,600. [Instructions and dependencies](marked/sixtynine/README.md).

Earlier exploratory filters were too strong. A pair of projected colour patterns on three pages can consist of two incomparable subsets. The calculation now requires two distinct choices when applicable. It also tries all 24 page identifications at four-page edges after a symmetry reduction lost cases. An independent implementation of this step reproduced all 2,047 outcomes across 6,282 pairs of rooted links. A separate computation of the disjunctions reproduced the price inequalities. These are internal checks. No external verdict for this step is claimed.

The remaining obstacle at order 69 is a host with a four-clique. The rank lower bound on the triangle count still holds. Every larger clique with a nonzero edge contains a triangle with that edge, so it receives both signs. A maximal clique with only zero edges survives in the subgraph of zero edges. However, a blue triangle can now extend to a larger clique, and the recolouring tests and the upper bound on the triangle count need new justification.

## Review of orders 70–73 · 27 December 2026

The [first reading](https://erdosproblemaday.com/submission/94iu2c) returned **PARTIAL**. The reviewer finished five stages, checked the small path controls and reported no error. The main path loop timed out on their side. PAIRS, RESERVES and parts of the large-clique argument still need external checking. The [saved transcripts](marked/paths/REPLAY.md) include all six stages and an isolated run of paths from the submitted version. The optional split driver checks the same profile lists in shorter sessions. In a separate replay, twelve parts of 442 and six of 433 recovered the exact seven and four full profiles, respectively. All three native checks found a common colouring at every required host visit. This concerns the proof for orders 70–73 only.

## 27 December 2026 · Arbitrary hosts of order 69

[Main proof](marked/all69/PROOF.md) · [Verification guide](marked/all69/README.md)

Starting with a minimal obstruction for its own cliques left us unable to exclude four-cliques at this order. We first keep the positive requirements of an inclusion-minimal list of **host** cliques, and use only their edges. Removing the possibility of an active five-clique uses the trace argument and a general extension of a partial colouring over the five vertices. The anchored deletion in the excess-ten case must use a retained spoke at a **modified** end. The other end alone could leave a spoke in a triangle. The corrected test goes through all 2,401 retained-spoke choices including 37 restorations. In the case with 31 vertices of empty trace and excess ten, two other supports of size nine suffice.

Each actual requirement has a witness missing that requirement alone. A first link search with two simultaneous graphs and a single identification of the pages for each edge leaves 2,505 possible links. No active link contains a triangle in the requirement layer. A previous attempt to pass directly to the four-clique-free calculation would have lost information. The host can still have extra edges on the pages, and the neighbour set can shrink upon taking a second minimal obstruction. We therefore regenerate the smaller links, check the reserve bounds on 129 profiles, and separate the 93 additional four-page comparisons having one host edge. The final integer contradiction uses 324 entries, with minimum vertex slack 44 and minimum triangle sum zero.

The new replay has a short direct check of boundary colourings, a first stage for the minimal family and a second stage for the smaller graph. An independent implementation, starting with the filtered network, reconstructed the 8,812 surviving rows and both sets of integer comparisons. A separate direct small-graph test compared colour and selection decisions. These internal checks do not constitute an external review of the theorem. The order-69 argument leaves 67 and 68 outside the current range and gives no general solution from order 74.
