# Choosing three leaves at order 70

**elcontemplador · Research draft for [Erdős 151](https://erdosproblemaday.com/problem/151) · 27 December 2026**

This is the selection argument for [the order 70 theorem](../SEVENTY.md). It uses the two-centre and three-leaf methods of [Carlos Ibáñez Sánchez](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md), as extended in [PAIR](../PAIR.md), [SUPPLY](../SUPPLY.md) and [PAIRS](PAIRS.md). A free set contains no inclusion-maximal clique of order at least two of the **whole** graph.

## 1. Two groups of marks

Let $G$ be $K_5$-free, $U\subseteq V(G)$ with $|U|\ge41$. We seek ten free vertices in $U$ avoiding all marked edges of $G[U]$. Call a marking standard here if it is allowed at level ten of PAIR or is one of the path lists in PAIRS, excluding the separate cycle rule. The standard family is closed under vertex deletion.

**Two-group lemma.** The ten vertices also exist when the marks are the union of

* at most six edges on at most five points,
* at most three edges on at most four points,

provided that no triangle of $G$ contains two edges of the same group. The groups may intersect. In fact if their union is triangle-free, the triangle condition on each group can be omitted except on the six unlabelled graphs in $\texttt{SPECIAL}$ in [twosets.py](twosets.py). This last statement applies to the actual marking on $U$.

**Proof.** There is no marked triangle since it would contain two marks of one group. Generate all triangle-free graphs without isolates in the two size ranges by the minimum-degree recursion of [LOCAL](../../threshold/LOCAL.md). Overlay two such graphs in all ways, allowing a vertex of the second to coincide with any unused vertex of the first or to be new. The helper $\texttt{parts}$ from SUPPLY permutes the shared vertices first. The names of new vertices are immaterial. Discard marked triangles and standard markings. If either group was empty the marking was standard. There are 127 additional shapes up to relabelling.

Follow PAIRS §1 with the same minimum counterexample $D$. For each shape, test its marked endpoints by [endpoints.py](endpoints.py). For a special shape run this test for every partition of its edges into the two groups satisfying the size limits. An edge occurring twice can be assigned to either group. For every path of two edges in one group, forbid the edge between its tips in the host. This restriction is inherited by every subgraph considered in the test. The six cases in increasing order of the number of vertices, then edges and then the adjacency tuple give 9, 7, 2, 2, 1 and 1 distinct lists of forbidden pairs. In all other shapes no extra clauses are needed. All tests exclude a counterexample on the endpoints. As there are at most nine endpoints, PAIRS §1 now handles independent ordinary vertices.

For adjacent ordinary vertices use PAIRS §§2–3 unchanged. The assignments of the marked vertices are pairs of subsets, specifying which centre sees each point. To remove symmetry we enumerate all adjacency-preserving permutations by extending a partial permutation one vertex at a time. Mark all images of a tested pair, including exchange of centres. These permutations need only preserve the uncoloured marking because the tests at this stage use no group restrictions.

For clarity, the initial marking may contain a six-cycle and may have nine edges. In the numerical cuts it is the **output** that has the cap of seven. With no common point kept, two sides of at most four vertices and one crossing mark cannot give a six-cycle. With one common point the sides without a crossing mark meet in a cut vertex. With two common points the combined choice has at most five points. Larger common choices stand alone and have at most five points. The one-extra-edge rule with common points only allows an extra edge when one exclusive choice is empty, with the size limits of $\texttt{nominal}$. In the matching rule any six-cycle using both sides needs two crossing marks and at least six side vertices, a combination the test excludes. A nonpositive target in that rule leaves at most a matching on nine endpoints, hence at most four marks on eight points. The detailed test uses the full eight-set conclusion of PAIRS and examines the output marking directly.

The function $\texttt{placements}$ in [profiles.py](profiles.py) tests all these assignments. Our full run had 143 endpoint tests, 6,711,858 size tests and 30,350 detailed placements. Counting distinct profiles within each shape and summing gives 28,720. Of these, 95 required the exact-side test. No profile survives the exact-side test of PAIRS §3. Thus there is no need for §§4–5 for these extra shapes. This proves the lemma.

## 2. Selecting the leaves

Suppose that $G$ has order at least 70, maximum degree at most thirteen and no $K_5$. Let $F\subseteq G$ be a spanning subgraph with the fewest edges among those lacking a certificate for their own maximal cliques. Use the local facts of [LOCAL](../../threshold/LOCAL.md) and PAIR. In particular every positive degree in $F$ is at least eight, every edge of $F$ has two nonadjacent common neighbours in $F$, and
$$
 |N_F(i)\cup N_F(j)|\ge12\quad(ij\in E(F)).
$$
The last inequality is the ordinary-edge bound of PAIR with no prescribed edges.

At a centre $v$ put $S=N_G(v)$, $d=|S|$, $T=N_F(v)$, $L=G[T]$ and $A=F[T]$. Choose three leaves $K\subset T$ inducing zero edges or one edge $ij$ in $L$. Choose also $R\subseteq T\setminus K$. Require $L[K\cup R]$ to be triangle-free, with every edge on a triangle in $L$. In particular two adjacent leaves have no common neighbour in $R$.

For each leaf $i$ write
$$
 \begin{aligned}
 d_i&=d_L(i), &R_i&=R\cap N_L(i), &a_i&=d_i-|R_i|,\\
 C_i&=S\cap N_G(i), &c_i&=|C_i|, &\ell_i&=(7-c_i)_+,\\
 E_i&=N_G(i)\setminus N_G[v], &D_i&=N_F(i)\setminus N_G[v].
 \end{aligned}
$$
Require $a_i\ge2$. Take $P_i\subseteq D_i$ of size $\ell_i$, possible since $d_F(i)\ge8$. Then $|E_i\setminus P_i|\le5$. For the moment assume that, for the adjacent leaves if present, $s$ further deletions make the two exterior reserves disjoint. We use $P_i$ below for the remaining reserve. Section 4 calculates the cost and simultaneous size reductions. For independent leaves take $s=0$.

On each $B_i=P_i\cup R_i$ mark edges hitting every maximal clique of $G$ through $i$ that could use just the other vertices of $B_i$. More precisely, for each such clique we mark an edge among its other vertices. Every spoke to $B_i$ is nonbare. Thus the other vertices form a nontrivial maximal clique of $G[B_i]$. If $c_i\ge7$, only $R_i$ remains, an independent set since $L[K\cup R]$ is triangle-free, and no marks are needed. Otherwise $|B_i|\le7-a_i$ before the reductions, at most five. Use SUPPLY §2, which marks edges lying on no triangle and one edge per triangle of the link by a three-colouring. No two marks of this leaf occur together on a triangle in $G$.

If four points include a triangle we can take a star of marks. On a diamond take the shared edge and on a triangle with a pendant edge take the pendant edge and one triangle edge at its attachment. If there are no triangles we use all edges, except when omitting one edge of a four-cycle as justified below.

Write $\epsilon=1$ for $d\le12$ and $\epsilon=0$ for $d=13$. We can drop a further
$$
 b=|R|+\epsilon-s
$$
points when this is nonnegative. Delete $v$, the three leaves, the $d-3-|R|$ other members of $S\setminus R$, the original complements of the exterior choices, the $s$ common points and the further dropped points. This deletes at most
$$
 16+d-|R|+s+b\le29
$$
vertices. At least 41 vertices remain at any of the orders under consideration. We plan the drops first, then restrict marks to the vertices actually remaining. A point lost to another leaf can only reduce what is selected. Where a marking condition is used below we ensure it survives all such vertex deletions.

Apply the ten-set lemma appropriate to the surviving marks. When adding the leaves, a maximal clique through just one of them is blocked by its marks. A clique using both adjacent leaves cannot involve a selected common neighbour by disjointness and the condition on $R$. The edge $ij$ itself extends by $v$. Finally the selected neighbours of $v$ are contained in $K\cup R$. Their spokes are nonbare, every triangle through $v$ using them extends in $G$, and a larger clique through $v$ is impossible on this selection. We have fourteen free vertices.

## 3. Prices for single reserves

Initially give a leaf the value $a_i$. Section 4 increases it by the number of prescribed simultaneous losses at that leaf when the exterior choices overlap. In all cases a value $m$ gives a reserve on at most $7-m$ points if $c_i<7$, and otherwise no marks. Lower a three to two if $R_i$ is nonempty or if its exterior reserve was shrunk by the overlap step. Section 5 gives an exception for two alternative choices of $R$.

A three that is kept has at most three marks on four points. Only a four-cycle needing all four marks needs attention. When $R_i=\varnothing$ and $d_i=3$, four exterior points require $c_i=3$. If $|D_i|\ge5$, take the four already chosen and any fifth. One of the five four-subsets does not induce a four-cycle, since otherwise the sum of their edge counts would be twenty, whereas each edge occurs three times. This takes at most one exchange. If $|D_i|=4$, then $d_F(i)=8$ and all three common points are joined to $i$ and to $v$ in $F$. The four-cycle test of SUPPLY §2 applies. An edge of that cycle can be omitted because the corresponding triangle through $i$ extends by a common point.

Here are the resulting bounds. A cover pays for deleting all marks of a leaf by dropping points.

| Value at least | Points incident with marks at most | Marks at most | Cover at most |
|---:|---:|---:|---:|
| 2 | 5 | 6 | 3 |
| 3 | 4 | 3 | 2 |
| 4 | 3 | 2 | 1 |
| 5 | 2 | 1 | 1 |
| 6 | 0 | 0 | 0 |

For a value two, one drop suffices to leave at most three marks on four points. Indeed a triangle-free nonbipartite graph on at most five points is a five-cycle. Otherwise delete one vertex on a smaller side of a bipartition if needed. At most one vertex remains there.

After these adjustments sort the values as $x\le y\le w$. The following sufficient tests are implemented in [dense70.py](dense70.py).

| Available drops | Any one of these conditions suffices |
|---:|---|
| At least 4 | Always |
| 3 | $w\ge3$ |
| 2 | $y\ge3$ or $w\ge4$ |
| 1 | $y\ge3,\ w\ge4$, or $x\ge3$ in the cases in §5 |
| 0 | $y\ge3,\ w\ge6$, or with an adjacent pair either $x\ge4$ or $x\ge3,\ y\ge5$ |

To see the first four rows, cover the highest group. If needed, pay one further point to reduce one remaining value-two group to the smaller size in §1. The same argument gives the first zero-drop condition. For the other zero-drop cases the two adjacent leaves have disjoint supports. A triangle of marks would have to use all three leaves, hence is impossible. When $x\ge3,\ y\ge5$ there are at most five edges on eight endpoints. When $x\ge4$ we have three stars of at most two edges each. A six-cycle would require the three two-edge paths to follow one another around it, so each two would meet. If all nine endpoints occur the shape is $333$. Otherwise we have at most six marks on eight endpoints. These are standard markings.

## 4. Adjacent leaves

Let $i,j$ be the adjacent leaves. If $c_i\ge7$ or $c_j\ge7$, one exterior reserve is empty. Choose the other with the four-cycle adjustment of §3 if needed. This is included in the zero-overlap test. Otherwise write
$$
 h_i=d_F(i),\quad \eta_i=c_i-|C_i\cap N_F(i)|,\quad
 \delta_i=d_i-d_A(i),\quad \Delta_i=h_i-8+\eta_i.
$$
Then $\Delta_i\ge\eta_i\ge\delta_i\ge0$ and $|D_i|=\ell_i+\Delta_i$. The analogous equations hold at $j$. With $r=|D_i\cap D_j|$, the least possible intersection of the exterior choices, before four-cycle adjustments, is
$$
 s=(r-\Delta_i-\Delta_j)_+.
$$
Indeed, remove $\Delta_i,\Delta_j$ points from the respective available sets, covering as much of the common part as possible.

**Positive minimum.** The two omitted sets can be taken disjoint and inside the common part. Drop the $s$ remaining common vertices. The original $P_i$ loses these $s$ vertices and also the $\Delta_j$ omitted at the other leaf, since points of $D_i\cap D_j$ are in both $E_i,E_j$. Accordingly increase $a_i$ by $s+\delta_j$, and $a_j$ by $s+\delta_i$. We allow a four-cycle if a reduced reserve ends up with four points, as in §3. These bounds use just the guaranteed losses. They imply
$$
 s\le\min(7-d_i-\delta_j,7-d_j-\delta_i).
$$
If $ij\in E(A)$, let $p=|N_L(i)\cap N_L(j)|$. The two leaves have at least $1+p-\eta_i-\eta_j$ other common $F$-neighbours in $N_G[v]$. By the ordinary-edge bound of §2,
$$
 r+1+p-\eta_i-\eta_j\le h_i+h_j-12,
 \qquad s\le3-p.
$$
If $ij\notin E(A)$, both $\delta$ values are at least one, so $s\le6-\max(d_i,d_j)$. Even without specifying $A$ we can therefore use the larger of $3-p$ and $6-\max(d_i,d_j)$, together with the trivial $7-\max(d_i,d_j)$, and ignore both $\delta$ gains.

**An extra restriction.** Suppose $d_i=d_j=4$, $\delta_i=\delta_j=1$ and $N_A(i)=N_A(j)$. Then $s\le1$. Otherwise $s=2$ forces
$$
 2+\Delta_j\le\ell_i\le3,\qquad
 2+\Delta_i\le\ell_j\le3.
$$
Thus both $\Delta$ values are one, $c_i=c_j=4$, both degrees in $F$ are eight, and both exterior sets $D_i,D_j$ consist of the same four vertices. In $F$ the two leaves have identical open neighbourhoods, consisting of those four vertices, $v$ and their three common neighbours in $A$. This is impossible. Isolate $i$ and take a certificate, available by minimality. Restore its spokes with the colours of the corresponding spokes at $j$. The leaves are nonadjacent in $F$. Every red triangle that uses $i$ would copy one at $j$, and every maximal clique through $i$ copies one through $j$. All other nontrivial maximal cliques survived the deletion.

**Zero minimum.** Start with disjoint choices. At most one exchange per leaf as in §3 may now be required, and only at a leaf with $d_i=3$ or $d_j=3$ respectively. If the intersection becomes positive, pay for its removal. Thus test all costs from one up to
$$
 \min\big(7-\max(d_i,d_j),\ [d_i=3]+[d_j=3]\big),
$$
where brackets are indicators. At cost $s$ increase both values by $s$ only and again allow a four-cycle on any newly reduced four points. In the disjoint outcome there is no reduction and the corrected choices apply. All tests must succeed, including zero. This also covers any unnecessary exchanges counted by the program.

## 5. Three high reserves and one drop

Call a reserve high if its adjusted value is at least three, so that it has at most three marks on four points. If any one of three high reserves is a star, including the empty case, drop a point covering it if needed and use §1 on the other two. Thus in a difficult case all three markings are nonstars, each on four points. With the choices in §§2–3, each is either an induced two-edge matching or a path on four vertices whose tips may be adjacent. In particular points at distance two along that path are nonadjacent in $G$.

The first check in [four.py](four.py) overlaps three such markings, in nondecreasing type order, in every way. Start with one copy of the first graph. At each step choose the shared vertices of the existing graph and use the permutations of SUPPLY for the new one. Keep all the stated nonedges of the matchings and paths. Exclude a marked five-clique. Try dropping one point to leave a standard marking. Of the enumerated placements, 35 remain. Every one has **six points**, every point belonging to exactly two supports, and each two supports meeting in exactly two points. These are counts of the enumeration, with possible isomorphic repetitions.

Consequently we succeed in each of the following situations.

* There is an adjacent pair. The two corresponding supports are disjoint, since their exterior overlap has already been removed and they cannot share a retained neighbour.
* There is a single retained vertex, adjacent to exactly one or all three leaves. In a difficult case that vertex belongs to exactly one or all three supports. In fact each of the four positions of every nonstar reserve occurs in its support.

The latter argument applies also with the following alternative. At a leaf $i$ of degree four in $L$ let $s,t$ be two adjacent neighbours in $L$. For each of $s,t$ separately suppose we can find two other leaves of degree at least three in $L$, nonadjacent to one another, to $i$ and to that choice of retained vertex. The partners for the two choices may differ. Fix $P_i$ before deciding which triple to use. As in [the order 71 proof](../SEVENTY_ONE.md), we can use value three for $i$. If both choices give a four-cycle, the three exterior points induce a path and both $s,t$ see its tips. For a tip $u$, the triangle $isu$ extends by $t$, so choose $s$ and omit $su$. All three values are now at least three and the retained point sees just one leaf.

**An independent four-set.** Suppose $J\subseteq T$ is independent in $L$, has four vertices, and three of them have $d_i\ge3$. Choose exterior reserves for all four in advance. Use the three high vertices as leaves and the fourth as the retained vertex. This allows one drop. If the procedure above fails we are in one of the 35 placements. Switch the fourth vertex into the triple, retaining instead one of the original three. We can choose which one to switch. All reserves are unchanged because $J$ is independent.

Here is the remaining check in [four.py](four.py).

1. For each pair of the old high markings try every point of the six as a drop, keeping choices where the pair together, after deletion, has at most three marks on at most four points. When the fourth marking is empty the code verifies that one such choice already leaves a marking allowed by PAIR.
2. Overlay the possible nonempty fourth marking, any triangle-free graph with at most six edges on at most five points. Retain all the previous nonedges, exclude a five-clique, and forbid closing a triangle on two edges of the fourth marking. These tests are on the joint graph **before** switching. Every mark is an actual edge of $G$, including marks of the leaf that will be switched out.
3. For each such placement try the choices from step 1. Remove the chosen point also from the fourth marking. The joint marking must be allowed by PAIR or be triangle-free and outside $\texttt{SPECIAL}$, with this condition tested recursively after further vertex deletions. This uses the last part of §1 because the two high markings grouped together need not obey its chord condition. Every one of the 77,651 placements admits a choice.

Only three leaves and their complements are paid for, since the decision is made before deleting any vertices. This proves the independent-four rule.

## Reproduction

After [PAIR](../PAIR.md), the [four-cycle test](../SUPPLY.md#2-one-reserve) of SUPPLY with $\texttt{python3 -I -B ../supply.py --cycle-only}$ and [PAIRS](PAIRS.md), run the following from the directory of this note.

~~~sh
python3 -I -B twosets.py
python3 -I -B four.py
python3 -I -B dense70.py
~~~

For parallel checking, $\texttt{twosets.py}$ accepts a start and an exclusive stop, covering the indices from 0 to 126. The range is printed with the totals. A complete run must cover all 127 indices. The final script is described in [SEVENTY](../SEVENTY.md).
