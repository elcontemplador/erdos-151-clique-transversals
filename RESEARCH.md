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
