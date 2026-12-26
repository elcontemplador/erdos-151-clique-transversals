# Preparing the host graph

This note is part of the proof in [THIRTEEN.md](THIRTEEN.md). All graphs are finite, simple and undirected. A set is **free** if it contains no inclusion-maximal clique of size at least two. Write $\beta$ for the largest size of a free set. A **certificate** is a triangle-free spanning subgraph containing an edge of each such clique. Equivalently, every independent set of the subgraph is free in the original graph.

The following argument is based on [twinkevangelism's five-clique exclusion](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/NEIGHBOR.md) and [the signature argument](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/RIGIDITY.md). It replaces enumeration of the shared traces by a count.

## Minimality

Suppose that some graph of order $n\ge61$ has $\beta\le12$ and no certificate. Among all such graphs of that order choose $G$ minimizing the number of triangles and then maximizing the number of **bare** edges, those on no triangle.

Every open neighbourhood is free. In particular $\Delta(G)\le12$. If two nonadjacent vertices had no common neighbour, adding their edge would add a bare edge without destroying any old nontrivial maximal clique. A certificate after addition with that edge removed would certify the original graph, since the added edge cannot be in an old clique. This proves diameter at most two.

A deletion is **safe** if every old nontrivial maximal clique contains a new one. It preserves the upper bound on $\beta$ and a certificate after deletion would work before deletion too. A safe deletion cannot remove a bare edge and any other proper deletion reduces the number of triangles. Thus there is no proper safe deletion.

At a vertex $v$ a set of neighbours which is independent and hits every maximal clique of its link, including singletons, permits us to keep just the spokes to that set. Every kept spoke becomes bare, which gives safety. Consequently the nonbare degree $j(v)$ is either zero or at least five. Indeed delete the isolated vertices of the link. On at most four remaining vertices a triangle-free link is bipartite, so one part meets every maximal clique. For a link with a triangle on at most four vertices one can pick a vertex of the triangle also adjacent to the fourth vertex, if present. It meets every maximal clique. Add back the isolated vertices to the chosen set in both cases. If the link had an edge, some spoke would be deleted.

## Small thresholds and traces

A free set in an induced subgraph stays free in its host. The order of a graph of free number at most $b$ is bounded, for $0\le b\le7$, by the respective numbers
$$
U_b=0,2,5,8,13,17,22,27 .
$$
Here and below use the known values $R(3,k)=1,3,6,9,14,18,23,28,36$ for $1\le k\le9$. The base case $b=0$ holds because every singleton is free. For $1\le b\le7$, argue inductively at order $U_b+1$. If $\beta\le b$, then for an edge $vw$ with $c$ common neighbours one may delete $v$ and its neighbours other than the common ones. Any free set on the remainder accepts $v$, since the absent $w$ extends every clique involving $v$. Thus
$$
U_b+1-1-d(v)+c\le U_{b-1},\qquad c\le U_{b-1}+b-U_b\le2 .
$$
Thus a five-clique is impossible, and the maximum degree is at most seven. Apply [the local theorem](LOCAL.md) to obtain a certificate. A certificate gives a free $(b+1)$-set by the Ramsey bound. Larger orders follow by restriction.

For the trace count take any graph $J$ admitting no proper safe deletion. For a maximal clique $Q$ of size $q\ge4$ put
$$
Z=\{x\notin Q:N_J(x)\cap Q=\varnothing\},\quad z=|Z|,\quad
B_i=N_J(i)\setminus Q\ (i\in Q),\quad T_x=N_J(x)\cap Q,
$$
$$
W=\sum_{x\notin Q}(|T_x|-1)_+,\qquad |J|+W=q+z+\sum_i |B_i|.
$$

The signatures $B_i\cap B_j$ at a fixed $i$ are distinct as $j$ varies in $Q-i$. If two agree, the corresponding $j,k$ are adjacent twins in the link of $i$. Deleting $ij$ would then be safe. Each destroyed maximal clique necessarily contained $k$, and the face omitting $j$ remains maximal because any other extender seeing $i,k$ also saw $j$.

It follows that $W\ge2q-2$. If some trace contains a triple, retain this triple and remove all other anchors successively, restricting only the original exterior traces. Each removal down to three anchors loses at least two units, since the removed anchor has at least three distinct pair signatures on the remaining anchors, requiring at least two shared traces. At the final three, the trace through all three contributes two and at least two other traces contribute one each to distinguish their pairs. Without any triple, every pair must have a trace, since otherwise the pair's only maximal clique is $Q$ and deleting the pair leaves a maximal face. Here $\binom q2\ge2q-2$.

When $\beta(J)\le b$, each support has size at most $a=b+1-q$. A free set of $J[Z\cup B_i]$ accepts $Q-i$, as every clique meeting the added anchors avoids $Z$ and extends to $i$. Therefore if $a\le7$,
$$
|J|\le U_a+(q-1)a-q+2. \tag{H}
$$

## A preliminary case

Any graph $R$ with $\beta(R)\le8$ and $|R|\ge27$ has a certificate. Indeed choose a minimum-edge spanning subgraph in which each old nontrivial maximal clique contains a new one. It has free number at most eight and admits no proper safe deletion. With $b=8$ formula (H) gives order at most 26 for $5\le q\le9$. The spanning graph is therefore five-clique-free, and its maximum degree is at most eight. Apply [the local theorem](LOCAL.md). The certificate lifts to $R$ by the choice of subgraph. In particular $|R|\le35$ since $R(3,9)=36$.

## Larger cliques

Use $J=G$ and $b=12$. For $6\le q\le13$ the bound (H) is at most 58. Thus no clique of size six or more occurs. Suppose $Q$ is a five-clique.

### The residual price

At each $i$ let $R=G[Z\cup B_i]$. A set avoiding all nontrivial maximal cliques of $R$ meeting $Z$ accepts $Q-i$ as a free set in $G$. This uses the preceding argument and the fact that any clique in $B_i$ extends to $i$. Thus its size is at most eight. In particular $\beta(R),\Delta(R)\le8$. Each vertex of $B_i$ has at least $|R|-28$ neighbours in $Z$. Otherwise deleting that vertex and its neighbours in $Z$ leaves at least 28 vertices. A free eight-set there could accept the deleted vertex without creating a forbidden clique meeting $Z$.

The preliminary case shows $|R|\le35$. The support $B_i$ spans an edge. Otherwise in the link at $i$ the independent set $(B_i\setminus B_j)\cup\{j\}$, for $j\in Q-i$, would hit every maximal clique. Every maximal clique missing $j$ must contain a nonneighbour of $j$. This gives a proper safe deletion.

At $|R|=35$ a certificate in $R$ has independence number at most eight. By the [published minimum](CREDIT.md) it has at least 140 edges, and $e(R)\le8\cdot35/2=140$. Thus $R$ itself is triangle-free. Deleting its internal edges of $B_i$ leaves independence number at most eight by the property of the maximal cliques meeting $Z$. That contradicts the same minimum. Consequently
$$
z+|B_i|\le34,\qquad n+W\le5+34+4\cdot8=71.
$$
At $|R|=34$ the analogous minimum applied to a certificate gives $e(R)\ge129$.

### Five anchors

For completeness the signature count from [the order-63 supplement](../next/CAP13.md) works without change. A pair $i,j$ has a blocking maximal clique containing it with both opposite faces admitting exterior extensions, one missing $i$ and one missing $j$. Otherwise deleting $ij$ alone would be safe. All ten exterior pair signatures $B_i\cap B_j$ are distinct. If two coincided, take a blocker for the first pair. It contains the second pair since all its vertices outside $Q$ see both ends of that pair. Drop an endpoint of the first pair outside the second. Its face extension is outside $Q$, sees the second pair and misses the dropped endpoint, a contradiction.

Each anchor occurs in at least three traces of size at least two. Otherwise its four local signatures require all four two-bit strings, giving two triples and a pair without exterior extension. This pair's blocker must be $Q$, requiring a four-trace through the anchor. Write $p,t,u$ for the counts of traces of sizes two, three, four. If $W=p+2t+3u\le9$ then $15\le2W-t-2u$ gives $t+2u\le3$. No pair has empty signature, since that would require two four-traces. The at least $10-p\ge1+2t+3u$ pairs without their own pair trace require distinct nonempty signatures on $t+u$ positions. For $t+u\le2$ this exceeds $2^{t+u}-1$. The last case $t=3,u=0$ would require seven nonempty signatures with twelve total incidences, exceeding nine. Thus $W=10$, $n=61$, all supports have size eight and $z=26$.

Let $e=e(Z)$, $X=\sum_i e(Z,B_i)$ and $M=\sum_i e(B_i)$. Every residual has order 34. Every member of a support has at least six neighbours in $Z$ and at most two inside that support. Thus $M\le40$. There are $61-5-26=30$ distinct vertices in the union of the supports. Counting incidences at $Z$ gives
$$
2e+30\cdot6\le12\cdot26,\qquad e\le66 .
$$
Each shared vertex has at most eight neighbours in $Z$ by the residual degree bound. Repetitions in $X$ therefore contribute at most $8W=80$, so $2e+X\le12\cdot26+80=392$. Summing the five edge minima gives
$$
645\le5e+X+M\le3\cdot66+392+40=630,
$$
a contradiction. This proves $\omega(G)\le4$.
