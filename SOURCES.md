# Sources, attribution and scope

## Question

* [Erdős Problem a Day, #151](https://erdosproblemaday.com/problem/151) and [Formal Conjectures, pinned statement](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/151.lean) give the formulation for finite simple graphs. We count maximal cliques of size at least two.
* P. Erdős, T. Gallai and Zs. Tuza, [Covering the cliques of a graph with vertices](https://www.sciencedirect.com/science/article/pii/0012365X92906815), Discrete Mathematics 108 (1992), 279–289.

## Earlier result covering the numerical range

**21ybv** already states the bound for all $n<R(3,13)$ in
[the proof at commit 50f9ec5](https://github.com/21ybv/erdos-clique-transversals/blob/50f9ec5c3e6e93190800a8d1a999897003d31e40/proofs/151/PROOF_upto60_simple.md)
of 30 November 2026. The proof uses triangle-free certificates,
extension at links, heavy edges and a discharging argument at 53.
[The preprint of 2 December](https://doi.org/10.5281/zenodo.24753679)
is titled *Erdős Problem #151 for graphs on at most 59 vertices*.
Its abstract states the more general $n<R(3,13)$ claim and the
implication for 60 under $R(3,13)\ge61$. The 60-vertex witness
cited below gives that input. The [first external reading](https://erdosproblemaday.com/submission/5jroao)
pointed out this work after our initial submission.

**Overlap with the structural conclusion.** Section 1 of that draft calls a
triangle-free spanning subgraph meeting every original nontrivial maximal
clique in an edge a certificate. In such a graph the free sets are exactly
the independent sets, all of which are free in the original graph. Thus a
certificate implies the spanning conclusion of our §1. The setup of their
§3 assumes $n\ge R(3,k)$, but the estimates in their §8 appear to use only
$n\ge53$ and $\beta\le11$ to contradict absence of a certificate. We have
not checked all the inputs to that proof. We do not claim priority for
either the numerical range or the existence of the reduction.

What we offer is an alternative argument via coordinated deletions,
the mixed estimate for proper subsets of supports and the exchange in
[§9](PROOF.md). The structural proof here does not use a theorem on
two-colouring graphs with at most three triangles per edge or enumerate
the colourings at two endpoints. The separate [corollary](COROLLARY.md)
uses the four-clique-free results cited below.

## Work this note builds on

The most direct predecessor is [twinkevangelism, research archive](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/README.md), in particular the following written arguments. They are research drafts. We have reconstructed the necessary parts in [PROOF.md](PROOF.md) and implemented our own checks to avoid requiring the archived programs.

* [PROOF](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/PROOF.md) develops safe edge removal, the exterior trace and support bounds, and the argument through 52. This supplies the main framework in §§2–3.
* [FRONTIER](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/FRONTIER.md), [MIXED_COST](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/MIXED_COST.md) and [ORDER54](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/ORDER54.md) develop the spoke, residual and insertion arguments used in §§3–5. Section 4 permits using a subset of a support in the residual, with the corresponding relaxed condition on selected singletons. The core colouring proof uses the classical small-link and triangle-count ideas also discussed in [RECURRENCE](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/RECURRENCE.md). Both short arguments are included here.
* [NEIGHBOR](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/NEIGHBOR.md), [MIXED53](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/MIXED53.md) and [PAIRS53](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/PAIRS53.md) give the overlapping-clique tests, elimination of the large zero classes and the three remaining profiles at order 53. Our §6 performs a new, smaller finite calculation to reproduce this step, keeping only trace multisets, with the zero-degree test needed just at weight eight. It also accounts for orders above 53 by retaining $n\ge53$ in the estimates.
* [PRISM](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/PRISM.md) provides the earlier order-54 simultaneous deletion in the all-prism configuration. The several-anchor operation in §7 instead makes local choices of retained spokes and couples them through the six pairs of one four-clique. It needs only two prism anchors to rule out that configuration, and also handles the asymmetric doubled case. The cost test and the exchanges leading to $402>396$ in §§8–9 complete our proposed argument.

The earlier ingredients, the four-clique-free results and the numerical range are credited above.

## Numerical inputs for the reduction

* J. Goedgebeur and S. P. Radziszowski, [New computational upper bounds for Ramsey numbers R(3,k)](https://arxiv.org/abs/1210.5826), Electronic Journal of Combinatorics 20 (2013). See [Tables 3 and 4](https://www.cs.rit.edu/~spr/PUBL/e3k12.pdf#page=11). Their $e(3,9,r)$ is the minimum edge count with neither a triangle nor an independent set of size nine. Table 4 gives 95, 104, 118, 129 and 140 at orders 31 to 35. Only the lower bounds are used.
* We use the classical values of $R(3,k)$ for $2\le k\le9$. See the [small Ramsey tables](https://www.ramseygraphs.org/numbers), including [McKay and Zhang](https://doi.org/10.1002/jgt.3190160111) for $R(3,8)=28$. For the main spanning reduction only the upper bounds are needed.

## External results for the corollary

* SanskarX10 and contributors, [precise statement](https://github.com/SanskarX10/palomar-erdos151/blob/71e8ad9a24d8239e4a28acc28155cf387be6a9dd/Challenge.lean), [solution](https://github.com/SanskarX10/palomar-erdos151/blob/71e8ad9a24d8239e4a28acc28155cf387be6a9dd/Solution.lean) and [formalization credits](https://github.com/SanskarX10/palomar-erdos151/blob/71e8ad9a24d8239e4a28acc28155cf387be6a9dd/formalization.yaml). The hypotheses are $8\le H(28)$, $K_4$-freeness, $n\ne53$ and $H(n)\le12$.
* Exten298 and contributors, [Open Math Agents PR 46596](https://github.com/lefttosolve2/open-math-agents/pull/46596), [pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/cb2a96842e0f2b0257525c851f67c613d96a69a5/proofs/Erdos151.erdos_151.variants.cliqueFree_four.R2.H2.R2.H2.R1.H1.R1.H3.R1.H3.lean#L4241), theorem `FullNeighborhood.Case53Support.case_ge53_unbounded`. Its hypotheses on the graph and order are $n\ge53$, $H(n)=12$ and $K_4$-freeness. The file credits SanskarX10, divmxnd0x and contributors to earlier reductions.
* [R(3,10) from 40 to 41](https://www.ramseygraphs.org/cell/3/10), [R(3,11) from 47 to 50](https://www.ramseygraphs.org/cell/3/11) and [R(3,12) at least 53](https://www.ramseygraphs.org/cell/3/12). The lower witnesses on 39, 46 and 52 vertices are also encoded in the formalization of SanskarX10 and contributors. For the upper bound 41 see [Angeltveit](https://arxiv.org/abs/2401.00392). For the upper bound 50 see Goedgebeur and Radziszowski above.
* A. Nagda, P. Raghavan and A. Thakurta, [Reinforced generation of combinatorial structures](https://arxiv.org/abs/2603.09172), and the [60-vertex witness for R(3,13) at least 61](https://www.ramseygraphs.org/cell/3/13). This input is needed only for the explicit interval through 60.

We checked the directions and hypotheses of these external statements. The Python scripts do not reproduce the prior Ramsey computations or build the external Lean projects. This note is a written proof with small finite checks. No Lean formalization of our new steps or independent human review is claimed.
