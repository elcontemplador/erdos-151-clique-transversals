# Triangle-free certificates at order 69

**elcontemplador · Research draft for [Erdős #151](https://erdosproblemaday.com/problem/151)**

For a finite simple graph $G$ let $\beta(G)$ be the maximum size of a vertex set containing no inclusion-maximal clique of order at least two of $G$. Call such a set free. Let $H(n)$ denote the minimum independence number of a triangle-free graph on $n$ vertices.

**Theorem.** Every graph $G$ of order 69 with $\beta(G)\le13$ has a spanning triangle-free subgraph containing an edge of every nontrivial maximal clique of $G$.

In particular $\beta(G)\ge H(69)$. If $\beta(G)\le13$, an independent set of this subgraph is free in $G$. Otherwise use $H(69)\le14$ by restriction of [the 73-vertex example](../../level14/README.md). Complements of free sets meet all the cliques in the question. Together with [the argument from 70](../SEVENTY.md) this proves the proposed bound for orders 69 through 73. The theorem does not cover orders 67 or 68 or settle the general question.

The starting points are [Carlos Ibáñez Sánchez's work](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md), the pivot argument of Exten298, the [local certificate calculation](../../threshold/LOCAL.md), [the marked ten-set results](../paths/RESERVES.md), and [the preceding restricted argument at 69](../sixtynine/PROOF.md). See the [credits](../../threshold/CREDIT.md) and [verification guide](README.md). The last argument was for graphs without a four-clique. Here the host can have four-cliques and five-cliques.

## 1. Two minimality arguments

A certificate is a colouring of the edges red or blue such that no triangle is red and every nontrivial maximal clique has a red edge. Minimize the number of edges in a counterexample of order 69. No proper edge deletion can leave each old nontrivial maximal clique containing a new one. Such a deletion would preserve the upper bound on the free number, and a certificate afterwards would work before the deletion.

**First use the actual maximal cliques of the host.** Choose an inclusion-minimal unsatisfiable family of positive requirements to hit nontrivial maximal cliques of $G$, always forbidding red triangles. Write $F$ for the union of the edges of these cliques, retaining all vertices. Three steps lead to a finite list.

1. [ANCHORS](ANCHORS.md) proves that no vertex of positive degree in $F$ belongs to a five-clique in $G$. The idea is to reduce the possible contacts with such a clique until one can extend *any* red-triangle-free colouring across the clique while hitting every positive requirement meeting it. The marked selections used below remain valid even if other five-cliques occur.
2. [SELECTION](SELECTION.md) gives lists of pairs $L=G[T], A=F[T]$ at every active centre $v$, with $T=N_F(v)$. It uses contacts and the impossibility of adding a centre and three leaves to a free ten-set. The choice of marks is confined to vertices active in $F$.
3. [COLOUR](COLOUR.md) reduces these lists by comparing possible colours on the two ends of an edge. A colouring leaving exactly one requirement unsatisfied supplies a witness at every edge of its clique. It is necessary to use a common identification of the pages for all requirements through that edge. The calculation first removes positive four-cliques. It then uses all six edges of a four-clique simultaneously to eliminate **all** four-cliques in $F$. The output of [core.py](core.py) is 2,505 possible rows $(s,L,A)$, where $s=[d_G(v)\le12]$.

**Now change to minimality for a graph's own cliques.** A certificate of $F$ for its own maximal cliques would hit each of the positive requirements, because these remain maximal in $F$. Thus there is none. Choose a spanning subgraph $J\subseteq F$ with the fewest edges having no certificate for its own maximal cliques. There is no assumption on $\beta(F)$ or $\beta(J)$. The free number hypothesis is used on $G$ throughout.

Every edge of $J$ lies in at least two triangles. Otherwise restore it after deletion, colouring it red if it was in none and choosing a colour preventing a monochromatic triangle if it was in one. All other surviving triangles remain maximal since $J$ is $K_4$-free. Thus the sole condition in $J$ is that every triangle has both colours.

If $m,t$ are the numbers of edges and triangles in $J$ then $t\ge m$. For if $t<m$ the homogeneous real system requiring the sum of edge variables in each triangle to vanish has a nonzero solution. Every triangle with a nonzero entry has both signs. Colour by sign there, and take a certificate on the proper subgraph of zero edges. This would give a certificate on $J$.

From now on take $T=N_J(v), h=|T|, A=J[T], L=G[T]$ at each nonisolated vertex of $J$. Henceforth the colours concern only $J$. We will contradict
$$
 \sum_v (3h-2e(A)) = 6m-6t\le0. \tag{1}
$$

## 2. Passing to the smaller links

The neighbourhood $T$ is a subset of the previous one. Thus each $L$ is an induced subgraph of a retained old host link and $A$ is a spanning subgraph of the corresponding restriction of the old $F$-link. The graph $A$ is triangle-free. The same need not hold for $L$.

For precision, here are the inputs used from the [restricted proof](../sixtynine/PROOF.md).

* Its §1 applies to $J$. Each $A$ has minimum degree at least two, is nonbipartite after any one edge deletion, and has order at least eight. Such robustness on a triangle-free graph implies that every vertex has at least three other nonneighbours. Otherwise its neighbourhood and the rest would give a bipartition with at most one internal edge.
* The colour arguments in §4 only involve the triangle-free links of $J$. They apply unchanged. For example, on an edge $vi$ with four pages a possible opposite link of order eight requires a nonempty projected family of two-element sets, of size at most two with no complementary pair, on some boundary at this end. Use $\texttt{can_meet_eight}$ there. At each position with $p_i=d_A(i)$ use the degree lower bound $\max(8,p_i+4)$ at the other end, raised to nine if that four-page test fails.
* The contact count is [SELECTION §2](SELECTION.md#2-a-contact-inequality), with $J$ in place of $F$. It uses the actual host degrees, that the active degrees of $J$ are at least eight and that its edges are nonbare. We may weaken the coefficient of $\max\delta'_i$ from eight to four, as in the restricted proof.
* For the selections in §§2, 5 and 6 of the restricted proof use the **scores below** and independent sets in $L$. In particular no lower bound of three on the number of exterior vertices is assumed.

[sublink.py](sublink.py) takes every subset of at least eight old positions. The link inherited from $F$ must already have minimum degree two and robustness since it contains the desired $A$. This gives 4,614 bases. Try every spanning subgraph of the inherited link with minimum degree two, require robustness and use the contact bound with the degree lower bounds and zero for the other nonnegative costs. There are 21,460 possibilities.

For an independent set of $j\ge3$ points in $L$ use any three as leaves, retaining the others as $R$. By [SELECTION §5](SELECTION.md#5-using-information-at-the-other-end) an assignment of scores I, H, B with sum at least $25-s-j$ is impossible. The other end supplies three capacities on the nonneighbours of the opposite root in its **host** link excluding that root. Use exactly the empty-compulsory-set test of [reserves.py](reserves.py), with $J$ in place of $F$. It marks every bare link edge on the chosen points and one edge per selected triangle. Each marked endpoint is active in $J$ and hence active in $F$.

Here is a finite check justifying reuse of the basic lower bounds. If the root on the supplying side has link degree $p$ in the smaller graph and $u$ in its host link, add $u+s$ on that side to the three capacities. For all 209,657 incidences of the 21,460 possibilities these numbers are at least the following amounts **plus $p$** componentwise.

| $p$ | Supplying centre of degree 8 in $J$ | Supplying centre of degree at least 9 in $J$ |
|---|---|---|
| 2 | 2, 4, 5 | 3, 4, 5 |
| 3 | 2, 4, 4 | 2, 4, 5 |
| 4 | 2, 3, 3 | 2, 3, 4 |
| at least 5 | 2, 3, 3 | 2, 3, 3 |

The function $\texttt{check_basic}$ tests all 129 distinct numerical profiles. This comparison includes cases with only two exterior points. At the receiving end add $\delta_i=t_i-p_i$ as before. Thus the displayed table plus $t_i$ really is a lower bound at the receiver.

Identify pairs by simultaneous relabelling of both graphs. Test the independent triples using these basic scores. Of the 2,790 resulting rows use the procedure of [the restricted proof §5](../sixtynine/PROOF.md#5-matching-the-two-ends-of-an-edge), with the new capacities and one further field in each profile. This is the isomorphism type in $G$ of the graph induced on the common pages. It must agree at the two ends. All later comparisons of colours and adjacent positions take place in the $J$ layer.

The stages in [network.py](../sixtynine/network.py) leave 2,788 rows after the first restrictions, 2,115 after matching, and 1,907 after the adjacent-position colour test and iteration. There are 10,226 extended labels and 1,923,131 ordered pairs of possible opposite labels. For each of the 38 rows with $2e(A)\ge3h$ prescribe the set of neighbours having degree eight in $J$. Keep all compatible options by the covering procedure of [catalogue.py](../sixtynine/catalogue.py). Use one unrestricted alternative for every other row. There are 10,463 alternatives in total. The same tests at order at most nine on the opposite Wagner link and singleton projections as in the restricted proof give 469 disjunctions over 689 inputs.

## 3. Four pages

Suppose $vi$ has four pages $U$ in $J$, with $2e(A)\ge3h$ at $v$. Use the [simultaneous recolouring test](../sixtynine/PROOF.md#6-recolouring-the-four-pages-simultaneously) with the following distinction. In $J$ these pages are independent. In $G$ they need not be. Four positions in the dense rows have an edge on their pages in $G$, in each case exactly one.

Start with a colouring after deleting just $vi$ from $J$. Restrict it off both centres. At each end the allowed choices of red spokes on $U$ form a nonempty family. Every pair of choices, one on each side, has nonempty intersection and union different from $U$. Otherwise we could restore $vi$ in some colour. Call this blocking. Vary the spokes of each $u\in U$ off the two centres, projecting to the edges in the two link boundaries. All four variations are independent because no edge of $J$ joins two pages. Consequently the entire Cartesian product must preserve blocking. Only the starting entry needs the two families to be nonempty.

Use [fourpages.py](fourpages.py). For each choice of the rooted links at the two ends try all 24 permutations of the pages and all 16 degree-eight masks on them. At a page require a single link with adjacent positions corresponding to the two centres, using allowed opposite labels for both. Take the families of changes on this page as in the restricted proof §6, including the relaxation allowing a fixed row in the stated cases. The original modes there also apply, with the additional restrictions at $X$ rooted at position 8. The search of [compatible.c](../sixtynine/compatible.c) checks the product.

* **No host edge on the pages.** Here $U$ is an independent four-set in both host links. Each ordered triple of scores must sum to at most 20, by §2 with $j=4$. Use the upper bounds obtained by subtracting the basic lower bounds at the other two positions, exactly as in the restricted proof. This uses the checked numerical profiles above. The 2,276 ordered rooted pairs admit 1,235 outcomes, counting the mode and number of degree-eight pages.
* **One host edge on the pages.** Omit those independent-set bounds altogether. At each end collect the allowed opposite labels for each page from the alternatives of §2. Use all records with the same rooted smaller link and with this host edge in the indicated position. Keep alternatives with unspecified degree mask or with the chosen mask on the four pages. Take unions separately by position, which can only relax the condition. Match the host edge, degree mask and page positions by the same permutation. If position $j$ on the left corresponds to $\pi(j)$ on the right, a mask on the left is sent to the right by reading its positions in order $\pi^{-1}$. This includes the two-bit mask of the host edge. The 93 ordered rooted pairs admit 20 outcomes.

In either case retain an outcome when at least one test succeeds. All comparisons are regenerated. The key used for the outcomes distinguishes these two cases, even if the same ordered pair of smaller rooted links occurs in both.

## 4. Integer contradiction

Use [slots.py](../sixtynine/slots.py) with this distinction for the product tests. Follow [the restricted proof §7](../sixtynine/PROOF.md#7-a-short-integer-certificate) for the category labels and the disjunctions involving the three additional modes. The enumeration gives 8,876 rows before reciprocal support and 8,812 afterwards. All choices of labels in an actual graph are covered. In particular a category may depend on the representative labelling. It suffices to fix one such labelling at each vertex and allow all page identifications.

For completeness let $a_{vi}$ be ten times the category of position $i$ at $v$ plus its page count. For each triangle $vij$ of $J$ charge the incidence $(v,i,j)$ the integer
$$
 P(a_{vi},a_{iv},a_{vj})
$$
from [prices.txt](prices.txt), with missing entries zero. The first line is the unit $M=25{,}600$. The remaining 324 rows are triples and their signed integer values. Use [charges.py](../sixtynine/charges.py).

1. At each position take the worst possible **sum** over its adjacent positions in $A$, maximizing over a single choice of opposite role for that position. Retain multiplicities. Across the 2,067 resulting vertex tests the sum at each nonisolated vertex of $J$ is strictly less than $M(3h-2e(A))$. The minimum slack is 44.
2. On each triangle use three possible ordered pairs of roles at the three corners, with opposite roles allowed along all three edges. The sum over the six orders of the three vertices is nonnegative. There are 1,689 distinct tests up to sorting the summands. The minimum is zero.

In the actual graph the chosen opposite role cannot do worse than the maximum in the first test. Every ordered incidence is counted once by vertices and once by triangles. Sum over the nonisolated vertices of $J$, a nonempty set since an edgeless graph has a certificate. The total must be nonnegative and strictly less than $M(6m-6t)\le0$ by (1). This contradiction proves the theorem.
