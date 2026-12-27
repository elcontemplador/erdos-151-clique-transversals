# Selection and the two link graphs

Assume a graph $G$ on 69 vertices with free number at most thirteen and no triangle-free certificate. Minimize the number of edges. A deletion is safe if every old nontrivial maximal clique contains a new one. It preserves the upper bound on the free number, and a certificate after the deletion would be a certificate before it. Hence there is no proper safe deletion. Use [the five-anchor argument](ANCHORS.md), including its last section on marked ten-sets.

## 1. Minimal positive requirements

A requirement is to hit one specified maximal clique of $G$ of order at least two with a red edge. Throughout we forbid red triangles. Choose an inclusion-minimal unsatisfiable family of requirements. Write $F$ for the spanning graph formed by the union of the edges of its cliques. We may work entirely in $F$, giving all other edges of $G$ the colour blue. Call the vertices of positive degree in $F$ active.

We have the following facts.

* No active vertex belongs to a five-clique in $G$ by ANCHORS §5. In particular every link in $G$ of an active vertex is $K_4$-free.
* Any proper spanning subgraph of $F$ admits a colouring satisfying all requirements surviving whole there. Indeed the lost edges belong to requirements, so the surviving family is proper. Also, for each individual requirement there is a colouring missing **just it**.
* For every edge of $F$ its common neighbours in $F$ include a nonadjacent pair. If they formed a clique there would be just one requirement through this edge. Restore the edge after its deletion, making it red exactly when the other edges of that clique are all blue. Every new triangle lies in the same clique. This would meet all requirements.

Let $v$ be active. Set
$$
 S=N_G(v),\quad d=|S|,\quad s=[d\le12],\quad
 T=N_F(v),\quad h=|T|,\quad L=G[T],\quad A=F[T].
$$
All open neighbourhoods are free, so $h\le d\le13$. Both $L$ and $A$ have minimum degree at least two and contain no four-clique. A requirement using $v$ projects to a clique of $A$ maximal even in $L$. Call this a demand. The full potential list consists of the maximal cliques of $L$ all of whose edges belong to $A$. The actual list is a sublist covering the points of $A$, since every spoke belongs to some requirement.

A boundary is a colouring of $A$ with no red triangle. A red spoke set must be independent in the red boundary and must meet each demand having no red edge. Every boundary obtained from a colouring of $F-v$ meeting its surviving requirements fails this test for the actual list, hence also for the full potential list and for the list of **all** maximal cliques of $A$. This last test is the [local calculation](../../threshold/LOCAL.md#3-finite-lemma), giving $h\ge8$. In particular the eight-point test on four-cycles in [SUPPLY §2](../SUPPLY.md#2-one-reserve) still applies.

Each bipartition of $A$ leaves at least two edges inside the parts. Otherwise make one part the red spoke set. When there is one internal edge, choose its part for red spokes exactly if that edge is blue. Every crossing demand gets a red spoke, and a demand inside a part can only be the internal edge itself. Thus the spokes always extend. This robustness property passes to $L$.

For any point $i$ in $A$ the other points nonadjacent to $i$ include an adjacent pair. Otherwise these points together with $i$ form an independent transversal of all maximal cliques of $A$. In particular $p_i=d_A(i)\le h-3$. The $p_i$ common neighbours in $F$ of $v,i$ are the pages of $vi$. Write $h_i=d_F(i)$. We also need
$$
 h+h_i-p_i=|N_F(v)\cup N_F(i)|\ge12. \tag{1}
$$
The bounds $h,h_i\ge\max(8,p_i+3)$ leave only $h=h_i=8,p_i=5$.

**The five-page edge.** [eight.py](eight.py) checks this last possibility with [links13.py](../../threshold/links13.py). Enumerate the order-eight graphs $A$ of the stated minimum degree and clique bound, with maximum degree at least five and each neighbourhood containing two nonadjacent points. Take every sublist of maximal cliques covering all points. If a list has no failed boundary, no sublist can have one. The 192 remaining graph-list pairs all have maximum degree five. There are 252 ways to specify a root of degree five in them.

Apply the two-inclusion test of [LOCAL §2](../../threshold/LOCAL.md#2-transfer-across-an-edge) **only at this root**, allowing all 252 possibilities on the other side. Use the actual chosen list at each link. The test in [COLOUR §1](COLOUR.md#1-two-inclusions) explains why it is necessary also with this minimality convention. For the common page graph and its colours, use all permutations producing their least representation. Among these minimize also the set of single pages demanded on this edge, which must agree at the two ends. All ties are used. Any solution with only this edge deleted gives a two-sided state. The first filtering round leaves zero roots, proving (1).

## 2. A contact inequality

Write $t_i=d_L(i)$, $\delta_i=t_i-p_i$ and $s_i=[d_G(i)\le12]$. At the opposite end use $L_i=G[N_F(i)]$ and $A_i=F[N_F(i)]$. Put
$$
 q_i=d_{L_i}(v),\quad \delta'_i=q_i-p_i,\quad
 C_i=S\cap N_G(i),\quad c_i=|C_i|.
$$
The $\delta_i$ edges in $L\setminus A$ at $i$ give extra neighbours beyond the $q_i$. Thus $c_i\ge q_i+\delta_i$, $h+\delta'_i\le13-s$ and $h_i+\delta_i\le13-s_i$.

Suppose $d=13$. Count exterior edges into $S$ with bare edges counted twice, where bare means belonging to no triangle in $G$. The [contact count for order 71](../SEVENTY_ONE.md#2-a-short-budget-at-full-degree) gives at least $4\cdot55-2\cdot13=194$. Its lower-bound argument uses only the free number and $d$. In particular the three weak participants there cannot block each other since a blocking triangle would extend by the third.

Start with at most $24\cdot13$ units since each member of $S$ already sees $v$. Deduct four per internal edge of $G[S]$, two per degree deficit at $i\in T$ with $s_i=1$, and one per nonbare exterior contact. The last include all exterior contacts of $F$, numbering
$$
 \sum_{i\in T}(h_i-1)+\sum_{y\in S\setminus T}d_F(y)-2e(F[S]).
$$
The cut $F[T,S\setminus T]$ has $\sum_i\delta'_i$ edges. Its endpoints outside $T$ number at least $\max_i\delta'_i$, with degree at least eight each. In the edge deduction $4e(G[S])-2e(F[S])$, count $4e(L)-2e(A)$ inside $T$ and at least two per cut edge. It follows that
$$
7h+4e(L)-2e(A)+
\sum_{i\in T}(h_i-8+2s_i+2\delta'_i)+8\max_{i\in T}\delta'_i
\le118 .\tag{2}
$$
The factor eight here uses the whole degree allowance from those endpoints. In [the earlier triangle-free link proof](../sixtynine/PROOF.md#3-contacts-and-enumeration) four was sufficient.

This gives $e(L)\le\lfloor(118-7h)/2\rfloor$. At $h=13$ it forces $L=A$ to be a union of cycles. None is a triangle by the nonadjacent page condition. By robustness there are at least two odd cycles, hence at least three since the total order is odd. This would require at least fifteen points. Thus $8\le h\le12$ in both cases. For $s=1$ use the Turán bound $e(L)\le\lfloor h^2/3\rfloor$.

## 3. Retaining neighbours and selecting ten points

Choose three leaves $K\subset T$ and extra points $R\subset T\setminus K$. Require $L[K\cup R]$ to be triangle-free and to have each of its edges in a triangle of $L$. For each leaf use the notation
$$
 R_i=R\cap N_L(i),\quad E_i=N_G(i)\setminus N_G[v],\quad
 D_i=N_F(i)\setminus N_G[v],\quad |D_i|=h_i-q_i-1 .
$$
Choose an exterior reserve $P_i\subseteq D_i$. Remove $v$ and the leaves and all of $S\setminus(K\cup R)$. Remove also each $E_i\setminus P_i$. At adjacent leaves ensure no common exterior point survives. Marks on $P_i\cup R_i$ must hit every maximal clique in $G$ through $i$ with its other points there. All these points are active, even for the alternatives involving a fourth leaf. The spokes of $i$ to $R_i$ are nonbare by $v$, those to $P_i$ by membership in $F$.

If at most 28 points are removed, the marked ten-set rules of [ANCHORS §6](ANCHORS.md#6-ten-set-selection-away-from-the-support) apply on at least 41 points for the patterns below. The free ten-set avoiding all marks can accept $v$ and $K$. Indeed any triangle through $v$ on this selection extends, and no larger clique through $v$ occurs. A selected clique using two adjacent leaves cannot contain a third point outside $N_G[v]$. Within $S$ it extends by $v$. The remaining possible obstructions through one leaf have marks. Marks are planned first, then restricted after all deletions, using the hereditary selection rules.


### Initial choices without knowing opposite links

Use [RESERVES §§2–5](../paths/RESERVES.md#2-selecting-the-leaves) with the following explicit changes.

* We need 28 deletions or fewer. Take $|P_i|=(7-c_i)_+$ from $D_i$, so each leaf costs at most five exterior deletions. The starting cost is at most $16+d-|R|$. Thus the available drops are $b=s-1+|R|$ before any payment for separating reserves. Skip tests with negative budget.
* The ordinary-edge bound there is (1). In the extra restriction of RESERVES §4, the two nonadjacent twins of $F$ are adjacent in $G$. Every clique required through one would extend by the other in $G$, impossible. These facts replace all uses there of minimality for a graph's own maximal cliques.
* At every leaf the ambient link is $K_4$-free by activity. Any fifth eligible vertex used in an exchange is chosen in $D_i$. The four-cycle test was justified in §1. A four-clique or a five-clique elsewhere in $G$ is immaterial. Every mark, even one used in a hypothetical alternative, has both endpoints active. This includes the fourth marking when using the independent-four rule. In particular their union cannot be a five-clique, and the ten-set rule applies with the original restrictions on triangles and chords.

For clarity, these are the precise successive tests in [links.c](links.c). A successful test rules out the link.

**Independent sets.** For independent $J$ of size $j\ge3$ take the three largest $t_i$ as leaves, writing $x\le y\le w$ for their values. The rest are retained, so $b=j-4+s$. The function $\texttt{cheap}$ uses

| $b$ | Sufficient conditions |
|---:|---|
| $\ge4$ | always |
| 3 | $w\ge3$ |
| 2 | $y\ge3$ or $w\ge4$ |
| 1 | $y\ge3,w\ge4$ or $w\ge6$ or $x\ge3$ |
| 0 | $y\ge3,w\ge6$ |

These are the single-reserve prices of RESERVES §3. With $w\ge6$ one group is unmarked and one drop reduces either of the other groups to three marks on four points. In the case $b=1,x\ge3$ there is a fourth point in $J$, so RESERVES §5 applies. Any further points of $J$ stay independent of the four.

If four members of $J$ have value at least four, use also the [four-high test](../sixtynine/PROOF.md#2-selecting-three-leaves), with its [short check](../sixtynine/four_high.py). Each marking is a subgraph of a two-edge path, with nonadjacent tips if both edges occur. Indeed on a triangle in the reserve mark just one edge. This gives a suitable triple even at zero drops.

**Three leaves with at most one edge.** Write $a_i=t_i-|R_i|$ and require each $a_i\ge2$. First assume that the exterior reserves of adjacent leaves are disjoint. Lower any three to two if $R_i$ is nonempty. For the adjusted values $x\le y\le w$ the function $\texttt{row}$ uses the table above with these restrictions and additions.

* At one drop it uses $y\ge3,w\ge4$, and also $x\ge3$ if there is an adjacent pair or a single retained vertex seeing an odd number of leaves. This is precisely the first part of RESERVES §5.
* At zero drops with an adjacent pair add $x\ge4$ and the alternative $x\ge3,y\ge5$.
* For three independent leaves and a single retained vertex seeing just one leaf of degree four, try the two alternative retained vertices of RESERVES §5. The other alternative must see the first and that leaf and neither other leaf. With the three at the affected leaf left unadjusted, for $s=1$ use $y\ge4,w\ge6$ or $x\ge3,w\ge4$. For $s=0$ use $y\ge6$ or $x\ge3,y\ge4,w\ge6$. In the former alternative for zero drops only one marked group is needed, and in the latter one can use the two-group rule.

When $ij$ is an adjacent pair, write $p=|N_L(i)\cap N_L(j)|$, $m=\max(t_i,t_j)$. In addition to zero, test every positive cost up to each of two bounds, subtracting the cost from $b$. See [the overlap argument](../paths/RESERVES.md#4-adjacent-leaves).

1. For a positive minimum intersection use the bound $\min(7-m,7-t_i-\delta_j,7-t_j-\delta_i)$. Take also the minimum with $3-p$ for an edge of $A$, and with one in the extra restriction of RESERVES §4. Increase $a_i,a_j$ by the cost plus $\delta_j,\delta_i$ respectively. When $A$ is unknown use just the cost as the increase, and use the upper bound $\min(7-m,\max(3-p,6-m))$.
2. For an intersection created by exchanges use the bound $\min(7-m,[t_i=3]+[t_j=3])$. Increase both values by the cost.

In both positive-cost cases decrease a resulting three on either of those leaves to two, retaining the usual adjustment at the third. The tests must succeed for **all** the possibilities in use.

## 4. Generating the links

The tests with unknown $A$ persist on induced enlargement. Existing edges and nonedges and triangles witnessing a retained edge persist. The values for the same choices can only rise. Lowering a three to two still gives a nondecreasing function. The positive-intersection bound cannot increase. For the exchange bound allow also degrees below three in an unfinished host, to maintain this monotonicity. In the two-alternative rule, if the degree four rises then $a_i$ is already at least four and no alternative is needed. During generation floor the degrees at two in the independent-set test. They reach at least two in a finished graph.

[hosts.py](hosts.py) adds a minimum-degree vertex at a time, retaining actual relabellings via [links13.py](../../threshold/links13.py). If the new degree is $k$, every old degree below $k$ must see the new vertex and $k$ is at most the old minimum plus one. For each possible final size consider the edge cap in §2 and require that the new minimum degree can reach two. One vertex still to add needs at least two more edges, and two or more need at least three, by the degree lower bounds. Reject any addition completing a four-clique. Check robustness on completed $L$.

For each $L$ enumerate spanning sublinks $A$ by deleting edges in increasing order and keeping minimum degree two. In (2) we can already use $h_i-8\ge\max(0,p_i+4-h)$ by (1). This lower bound for the left side does not decrease on an edge deletion since the base cost rises by two. Require the full potential list to cover all spokes and to admit a failed boundary. Failure for a smaller $A$ would still give failure upon restoring edges blue and using the enlarged potential list. Thus these three tests may stop an entire branch. The other tests, including nonadjacent pages and the more specific selections with $A$ known, are applied only to the current pair. The code skips the more specific leaf test when $A=L$. This can only retain extra pairs.

For the existence test $\texttt{adversary}$ colours the edges of $A$ recursively with no red triangle. If there is a spoke choice hitting every demand still lacking a red edge and independent even with all undecided edges treated as red, abandon this branch. An edge of $A$ in no triangle there and in no potential demand can always be taken red in seeking a failed boundary. This only restricts the spoke choices.

| $s$ | $h$ | Partial graphs | Completed $L$ | Pairs $L,A$ |
|---:|---:|---:|---:|---:|
| 1 | 8 | 2,207 | 624 | 211 |
| 1 | 9 | 2,277 | 420 | 418 |
| 1 | 10 | 1,177 | 129 | 70 |
| 1 | 11 | 361 | 34 | 16 |
| 1 | 12 | 18 | 11 | 3 |
| 0 | 8 | 6,203 | 2,856 | 918 |
| 0 | 9 | 29,992 | 14,186 | 46,113 |
| 0 | 10 | 38,872 | 18,103 | 411,003 |
| 0 | 11 | 15,366 | 5,339 | 44,328 |
| 0 | 12 | 977 | 756 | 700 |

The last column counts labelled sublinks for each representative host. The subsequent calculations begin with these 503,780 pairs.


## 5. Using information at the other end

The file [reserves.py](reserves.py) refines the selections using possible opposite links among the surviving rows. A row is $z=(s,L,A)$. For each of its positions $i$ use an integer identifier for the following data.

* The number $p_i$ and the sorted list, over the pages, of degree pairs in the two graphs induced on those pages by $A,L$.
* The values $h,\delta_i,s$.
* The scores supplied to the opposite end as described below.

Possible opposite identifiers must agree on the first item, obey (1), and meet both degree inequalities preceding (2).

### Scores

First take independent leaves and require $R_i\subseteq N_F(i)$, so the retained neighbours of each leaf are pages of $vi$. At the opposite link $L_i$ we know $D_i$ exactly. It consists of the nonneighbours of the point $v$ there, excluding $v$ itself. For each possible subset of $D_i$ used as $P_i$ and each specified $R_i$ mark edges on $P_i\cup R_i$ by the following rule.

1. Mark every edge lying on no triangle of the **whole** $L_i$.
2. Mark exactly one edge per triangle on the selected points. An edge can hit more than one triangle. Search all ways, rejecting any second mark on a triangle.

This hits the required maximal cliques. Any edge in this selected graph extending to a triangle of $L_i$ already extends with $i$ to a four-clique in $G$. The remaining possible obstructions through $i$ are an unextended edge with $i$ or a triangle with $i$. A second mark on any ambient triangle in one group would also be a second mark on a selected triangle, since the two edges specify all three points. Thus we can use [the two-group lemma](../paths/RESERVES.md#1-two-groups-of-marks) with one leaf assigned each of the following types.

| Type | Marks at most | Marked points at most |
|---|---:|---:|
| I | 0 | 0 |
| H | 3 | 4 |
| B | 6 | 5 |

For each type maximize $|P_i|$. The compulsory $R_i$ are independent, so the empty exterior choice is always available. To obtain a lower bound using just $r=|R_i|$ minimize each answer over independent $r$-subsets of the pages in $L_i$. Use zero if there is no such subset, a harmless default for an unrealizable identification. We use only $0\le r\le4$. To these three numbers add $q_i+s_i$ at the opposite end, then $\delta_i$ at the current end. Each resulting score is a lower bound for $c_i+s_i+|P_i|$ for the indicated type.

The number removed in §3 is at most
$$
 1+d-|R|+\sum_{i\in K}(12-s_i-c_i-|P_i|).
$$
Thus we rule out a row whenever some assignment of the three types to the three leaves has scores summing to at least $22-s-|R|$. The mark choices at three independent leaves can be made separately.

### Filtering the rows

Start with $R_i=\varnothing$ at every leaf. For each independent triple maximize $|R|$ under §3. The routine $\texttt{triples}$ branches on a triangle or on an edge bare in $L$. Take componentwise minima for the three scores, for each term $h_i-8+2s_i+2\delta'_i$ of (2) and for $\delta'_i$ itself over all currently possible opposite identifiers. With these optimistic bounds discard any row forced out by a selection or by (2), and discard rows lacking any possible opposite type at some position. Repeat with the smaller supply of types until stable. The initial 1,025 types give 30,428 surviving rows.

Next allow $R_i$ of sizes zero through four and regenerate the identifiers, now 8,004. The routine $\texttt{leaves}$ keeps the largest possible $R$ for each triple and vector of sizes $|R_i|$. In $\texttt{mutual}$ test also each individual opposite option at one position with the lower bounds at the others. Since a sum reaching the threshold excludes a choice, this amounts to strict upper bounds on its scores. Keep an option only if the reversed pair of types also occurs somewhere among the surviving options. Iterate. There remain 18,022 rows and 4,843,664 options summed over positions, counting repetitions. This same procedure is available after later exclusions.

## 6. Overlaps charged to adjacent leaves

One later refinement in [adjacent.py](adjacent.py) allows one or two edges among the leaves $K$. Require every such edge $ij$ to lie in $A$ and on a triangle of $A$. Keep the requirements of §3 on $K\cup R$ and of §5 on $R_i$, including their size cap.

At $i$ exclude from the exterior choices all members of $D_i$ adjacent in $G$ to any leaf $j$ adjacent to $i$. Thus every common exterior neighbour of an adjacent pair is removed twice in the cost sum before taking the union. For each leaf edge $ij$ choose one end $i$ to receive a saving of $|D_i\cap N_G(j)|$. These savings may be added. In fact each exterior vertex charged along one or more edges is removed by every leaf incident with those edges. The leaf graph is a forest, so the number of such edges is at most one less than the number of those leaves. It never exceeds the overcount. Add the savings to the corresponding scores and use the same sum test.

Here is how the information is matched. In the opposite link $L_i$ both $j$ and each member of $R_i$ are pages at $v$. The one or two adjacent leaves seen from $i$ are independent of one another and of $R_i$. For each such $j$ record the following data.

* Its degree on the pages in the $F$ layer.
* Its degree on the pages in the $G$ layer.
* Whether this end receives the saving for $ij$.

At the current centre the first two are $|N_A(i)\cap N_A(j)|$ and $|N_A(i)\cap N_L(j)|$. These same numbers can be computed with $v$ the root at the opposite end. The condition on a triangle of $A$ makes the first number positive. For each opposite type, sorted list of these triples and size of $R_i$, minimize over all realisations there, including the choices of the named points. Apply the savings **before** the minimization. A missing entry cannot represent an actual placement. At an isolated leaf retain the earlier scores.

The function $\texttt{triples4}$ tries all choices of which end receives each saving. As in §5 we can exclude whole rows or individual opposite options before repeating reciprocal pruning. The step is used after the first colour and degree tests in [COLOUR](COLOUR.md). At that stage it reduces 3,585 rows to 3,068.
