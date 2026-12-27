# A triangle calculation at order 69

**elcontemplador · Research draft for [Erdős #151](https://erdosproblemaday.com/problem/151) · 27 December 2026**

In a finite simple graph, a set is free if it contains no inclusion-maximal clique of order at least two of the **whole graph**. Let $\beta(G)$ be the maximum size of a free set. A certificate is a triangle-free spanning subgraph containing an edge of every such clique.

**Theorem.** If $G$ is $K_4$-free on 69 vertices and $\beta(G)\le13$, then $G$ has a certificate.

Thus $\beta(G)\ge H(69)$ for $K_4$-free graphs of this order, where $H(n)$ is the minimum independence number of a triangle-free graph on $n$ vertices. Indeed, independent sets of a certificate are free, and $H(69)\le14$ by restriction of [the 73-vertex example](../../level14/README.md). Together with [the result from order 70](../SEVENTY.md) this gives a certificate for every $K_4$-free graph of order at least 69 with $\beta(G)\le13$. The argument here is restricted to that class. It does not settle the general conjecture.

The selection argument uses the two-centre and three-leaf methods of [Carlos Ibáñez Sánchez](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md), the contact bound of [§2 of the order 71 note](../SEVENTY_ONE.md#2-a-short-budget-at-full-degree) and our earlier marked lemmas. The recolouring tests develop the [missing-vertex method](../../threshold/LOCAL.md). See the [credits](../../threshold/CREDIT.md) for previous work.

## 1. Why the number of triangles matters

Assume a counterexample. Every open neighbourhood in $G$ is free, so $\Delta(G)\le13$. Choose a spanning subgraph $F\subseteq G$ with as few edges as possible among those without a certificate for their **own** maximal cliques. We use the free number hypothesis only on $G$.

Colour an edge red if included in a certificate and blue otherwise. A certificate of any proper spanning subgraph satisfies all surviving original constraints, since a surviving maximal clique stays maximal. In particular every edge of $F$ is in at least two triangles. An edge in none could be restored red after deletion. An edge in just one could be restored in a colour preventing that triangle from being monochromatic. All maximal nontrivial cliques of $F$ are therefore triangles. The sole requirement on the colours is now that every triangle has both colours.

Write $m,t$ for the numbers of edges and triangles of $F$. Then $t\ge m$. Otherwise the homogeneous system with an unknown for each edge and the sum zero around each triangle has a nonzero real solution. Colour its nonzero entries by sign. Any triangle touching one has both signs. The zero edges form a proper spanning subgraph and have a certificate, completing the colouring. The same proof in fact shows that the matrix has full column rank.

For each nonisolated $v$ put
$$
 S=N_G(v),\quad d=|S|,\quad s=[d\le12],\quad
 T=N_F(v),\quad h=|T|,\quad L=G[T],\quad A=F[T].
$$
Call $L$ the host link and $A$ the link. Both are triangle-free of minimum degree at least two. The budget of this vertex will be $3h-2e(A)$. Its sum over all nonisolated vertices is $6m-6t\le0$. We will assign integers to directed incidences of edges with triangles. Each triangle will receive six integers with nonnegative sum, while at each vertex the outgoing sum will be strictly below 25,600 times its budget. This is impossible.

**Robust links.** Each bipartition of $A$ leaves at least two edges inside the parts. Otherwise delete all spokes at $v$, take a certificate, and use the partition to colour the spokes. Interchange colours if necessary to avoid a monochromatic triangle on the one internal edge. We call this necessary condition robustness. It passes to $L$. In either link every vertex has at least three other vertices not adjacent to it, by partitioning into its independent neighbourhood and the rest.

A triangle-free graph on at most seven vertices cannot be robust. If it is nonbipartite, a shortest odd cycle has length seven or five. In the first case the graph is a chordless cycle. In the second case, make one edge on the five-cycle monochromatic and all others bichromatic. Each of at most two outside vertices has at most two neighbours on the cycle. To make both neighbours the same colour, avoid the two edges between them on the shorter path when choosing the monochromatic edge. If the outside vertices are nonadjacent, at most four edges have been forbidden. If adjacent, their neighbour sets on the cycle are disjoint. With both nonempty and at least one of size two, some cycle edge runs between the sets, since the cycle has independence number two. Keep this edge bichromatic as well. If both sets have size two, they are two disjoint distance-two pairs on the cycle, so their two shorter paths share an edge. At most four edges in total are forbidden. For two singleton sets, make their points opposite by keeping the edge between them bichromatic if adjacent, or choosing the monochromatic edge on their shorter two-edge path otherwise. An empty set imposes no further restriction. In all cases the outside vertices can be properly coloured relative to each other and the cycle. This proves $8\le h\le13$.

## 2. Selecting three leaves

For $i\in T$ put $t_i=d_L(i)$, $p_i=d_A(i)$, $\delta_i=t_i-p_i$ and $h_i=d_F(i)$. The $p_i$ common neighbours of $v,i$ in $F$ are called the pages of the edge $vi$. At the opposite end let $q_i$ be the degree of $v$ in $L_i=G[N_F(i)]$ and put $A_i=F[N_F(i)]$, so $q_i=p_i+\delta'_i$. We have
$$
 c_i=|S\cap N_G(i)|\ge q_i+\delta_i,\qquad
 D_i=N_F(i)\setminus N_G[v],\qquad |D_i|=h_i-q_i-1\ge3.
$$
Indeed, the $\delta_i$ edges at $i$ in $L\setminus A$ are absent from $F$, so they give extra common neighbours beyond the $q_i$.

Choose an independent $J$ in $L$ of size $j\ge3$ and three distinct leaves in $J$. For each leaf choose a reserve $P_i\subseteq D_i$. Delete $v$, the three leaves, the $d-j$ other vertices of $S\setminus J$, and at every leaf its neighbours outside $N_G[v]$ except $P_i$. This costs at most
$$
 d+4-j+36-\sum_i(c_i+s_i+|P_i|),
 \qquad s_i=[d_G(i)\le12].
$$
Groups can overlap. A reserve point lost in another deletion can only help. Mark all edges of $G[P_i]$ that remain. If the cost is at most 28, at least 41 points remain. A free ten-set among them avoiding the marks can be augmented by the centre and the leaves. The retained neighbours of the centre are independent, as are the three leaves, and all retained spokes of a leaf and all spokes from the centre into $J$ lie on triangles. Every possible selected triangle through a leaf away from the centre has a marked edge.

Use [RESERVES §1](../paths/RESERVES.md#1-two-groups-of-marks) for one reserve of each of these types.

| Type | Edges at most | Points incident with edges at most |
|---|---:|---:|
| I | 0 | 0 |
| H | 3 | 4 |
| B | 6 | 5 |

No triangle in $G$ has two marks of one group since all points in it are neighbours of the leaf and $G$ has no four-clique. The score for a type at $i$ is
$$
 \delta_i+q_i+s_i+\max|P_i|,
$$
where the maximum is over that type. Isolates of the marking can be included. If three scores in any assignment of the three types sum to at least $25-s-j$ we have the desired contradiction. This is also used when $j=3$.

### Initial lower bounds

Before the opposite link is known, the following triples plus $t_i$ in every coordinate are lower bounds on the scores in the order I, H, B.

| Pages | $h_i\ge8$ | $h_i\ge9$ |
|---|---|---|
| 2 | 2,4,5 | 3,4,5 |
| 3 | 2,4,4 | 2,4,5 |
| 4 | 2,3,3 | 2,3,4 |
| at least 5 | 2,3,3 | 2,3,3 |

For I take two points or three if $|D_i|\ge6$ by $R(3,3)=6$. For B take up to five points. For H, three suffice and among any five some four span at most three edges by averaging. If $q_i=3,h_i=8$ the four outside points cannot induce a four-cycle. Otherwise give that cycle its proper two-colouring. Each of the three neighbours of $v$ in $L_i$ sees at most one colour class on the cycle, so these independent neighbours can be coloured properly. Colour $v$ with at most one conflict, violating robustness. These arguments give the table when $q_i=p_i$. For larger $q_i$ the increase $q_i-p_i$ compensates any decrease in the guaranteed reserve. The one exceptional four-cycle issue for H occurs when going from five points to four, where three points already suffice after that compensation.

### Cheap exclusions in the host

Start instead with $(7-c_i)_+$ points per leaf, which always exist by $h_i\ge8$. This costs at most five exterior deletions per leaf and leaves $b=j-4+s$ further drops. A value $t_i=2$ gives type B and one further drop suffices for H, by the four-subset observation. At value 3, if four reserve points are needed, choose them to avoid a four-cycle as above. Thus values at least 3 allow H, values at least 4 give at most two edges on three points, and values at least 6 give I. The respective costs of removing every mark for lower bounds 2,3,4,6 on the value are at most 3,2,1,0.

Write $x\le y\le w$ for the three largest values in $J$. The following exclusions follow by covering the highest group and, if necessary, reducing one remaining group to H.

| Drops | Sufficient conditions |
|---|---|
| $b\ge4$ | always |
| $b=3$ | $w\ge3$ |
| $b=2$ | $y\ge3$ or $w\ge4$ |
| $b=1$ | $y\ge3,w\ge4$ or $w\ge6$ |
| $b=0$ | $y\ge3,w\ge6$ |

For $b=1,x\ge3$ we also use [the independent-four rule of RESERVES §5](../paths/RESERVES.md#5-three-high-reserves-and-one-drop), applied to the three high leaves and any fourth member of $J$. There are at least four members since $b=1$. The available drop and the option of switching the fourth leaf are exactly those of that rule. The other members of $J$ remain independent of them all.

Four values at least four in $J$ suffice even with zero drops. Each group is a subgraph of a two-edge path, with the tips nonadjacent in the host if both edges occur. Some triple has neither a marked triangle nor a marked six-cycle. To see the small check in [four_high.py](four_high.py), enlarge shorter paths to full two-edge paths using fresh points. This preserves existing cycles and the condition on the tips. If every triple is bad, every pair intersects, since a triangle uses all three groups and a six-cycle uses all three paths consecutively. Start with one labelled path and add paths with at most two fresh points each, testing the tip nonedges and every new triple. There are 1, 15, 66, 0 prefixes by depth. A good triple has at most six edges. With at most eight endpoints use [PAIR](../PAIR.md). With nine endpoints it is three disjoint paths of order three, covered by [PAIRS](../paths/PAIRS.md). The conditions persist after any losses of reserve points.

## 3. Contacts and enumeration

Suppose $d=13$. For each of the 55 vertices outside $N_G[v]$, count edges into $S$ with a bare edge (one in no triangle of $G$) counting twice. The sum is at least $4\cdot55-2\cdot13=194$ by the [contact argument](../SEVENTY_ONE.md#2-a-short-budget-at-full-degree). This uses only $\beta(G)\le13$, $d=13$ and the absence of a five-clique. In the case here the weak participants at any one point of $S$ must form a clique and hence number at most two.

With 24 units at each vertex of $S$ the deductions can total at most $312-194=118$. The internal edges of $G[S]$ cost four each. We also lose at least $2s_i$ at each $i\in T$, and one unit for each nonbare exterior contact. The latter include all exterior contacts of $F$. Let $Y$ consist of the vertices of $S\setminus T$ touched by $F[T,S\setminus T]$. That cut has $\sum\delta'_i$ edges. The number of exterior contacts of $F$ at all of $S$ is
$$
 \sum_{i\in T}(h_i-1)+\sum_{y\in S\setminus T}h_y-2e(F[S]).
$$
Here $e(F[S])=e(A)+\sum\delta'_i+e(F[S\setminus T])$ and
$e(G[S])\ge e(L)+\sum\delta'_i+e(F[S\setminus T])$.
Using $h_y\ge8$ on $Y$ and $|Y|\ge\max\delta'_i$ we obtain, with room to spare,
$$
 7h+4e(L)-2e(A)+
 \sum_{i\in T}(h_i-8+2s_i+2\delta'_i)+4\max_{i\in T}\delta'_i
 \le118.
$$
Also $h+\delta'_i\le13-s$, and symmetrically $h_i+\delta_i\le13-s_i$.

[Census](census.py) first generates $L$. Use the caps $\lfloor(118-7h)/2\rfloor$ for $s=0$ and $\lfloor h^2/4\rfloor$ for $s=1$. The cheap exclusions of §2 survive induced enlargement. Degree at least $8-s$ is excluded using the independent neighbourhood with at least four drops. Vertices of degree below two in a partial graph can only have their values increased later.

Restore a minimum-degree vertex at each growth step. Its neighbours are independent. If the restored degree is $k$, all previous vertices of degree below $k$ are neighbours and $k$ is at most the previous minimum plus one. With $r$ vertices still to come each current degree must reach two by adding at most $r$, and the remaining edges number at least two for $r=1$ and at least three for $r\ge2$. The latter follows from summing degrees, with at most one edge between the last two if $r=2$. The generator keeps a representative by an actual relabelling. It checks robustness on finished links.

Enumerate every spanning subgraph $A\subseteq L$ of minimum degree two by deleting edges in increasing order. Require robustness. Apply the scores of §2 and the contact inequality at their current lower bounds. Initially $h_i\ge\max(8,p_i+4)$. For four pages we can sometimes require $h_i\ge9$ by §4.

| $h$ | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|
| Host, $s=0$ | 7 | 60 | 520 | 605 | 267 | 0 |
| Host, $s=1$ | 7 | 25 | 33 | 10 | 6 | 0 |
| Retained records | 48 | 446 | 1541 | 951 | 217 | 0 |

In all 580,306 subgraphs are visited. The 3,203 records consist of the flag $s$, both links and the list of lower bounds on $h_i$.

## 4. Colours on the boundary of a star

Here and below, on a subgraph formed by deleting edges of $F$ we require just that surviving triangles have both colours. Minimality guarantees a starting colouring whenever something has been deleted. A boundary at $v$ is a colouring of the edges of $A$. Call a boundary failed if one cannot add the spokes from $v$ satisfying all triangles. Every boundary realized by a colouring of $F-v$ must be failed. The operations in [stars.py](stars.py) keep supersets of these realized boundaries.

Fix a position $i$ in $A$. With the edges of $A-i$ coloured, let $P$ consist of the possible red spoke sets projected to the $p=p_i$ pages, ignoring $vi$. For each assignment to all spokes except $vi$, the constraints on the boundary are elementary. Two red spokes require a blue edge between them when present, and two blue spokes require a red edge. This gives [projection](census.py), represented by one bit per boundary colouring. If $y$ is the red subset among the $p$ edges at $i$ in $A$, failure is equivalent to
$$
 x\cap y\ne\varnothing,\qquad x\cup y\ne [p]
 \quad \text{for every }x\in P.
$$
Indeed the two conditions preclude red and blue respectively on $vi$. Call this relation between two sets blocking. The case $P=\varnothing$ is detected by failure at $y=\varnothing$. Such groups of boundaries are exempt from the one-root filters below.

At $i$, with the boundary of $A_i-v$ fixed, let $Q$ be the analogous projection. In a colouring of $F-v$ we can vary the star of $i$ through **all** of $Q$, without changing the boundary on $A-i$. Thus the set of retained values $y$ in that group must contain all of $Q$, including the starting value, whenever that value is realized. All pairs in $P\times Q$ are blocking. Conversely, for a necessary existence test at any specified root, start with a colouring of $F-vi$ (deleting just the edge). It gives both $P,Q$ nonempty. This is the reason for the final test called $\texttt{live}$ at **each** root. It does not require the same colouring at different roots.

**Three pages.** For each root take the largest number $b$ of failed $y$ in any group with $P\ne\varnothing$, or zero if none. Call $4-b$ the kind. Each nonempty proper subset of the three pages has exactly three blockers. The empty and full sets have none. Thus $b\le3$. A nonempty projection with a blocker cannot be a singleton when $b\le2$, since a singleton of this kind gives three failures on its own boundary.

For two actual opposite roots use a colouring with just their edge deleted. Both $P,Q$ are nonempty and block one another. We have $b\ge|Q|$ at the first end and $b'\ge|P|$ at the second. If both families have at least two members then $b+b'\ge4$. If either is a singleton, the corresponding maximum is three and the other is at least one. Again $b+b'\ge4$, so the two kinds sum to at most four. If the opposite kind is at least two, each realized value in a group with $P\ne\varnothing$ must have a second distinct retained value in that group. The two values need not be comparable by inclusion.

**Four pages against degree eight.** In $A_i$ of order eight the three nonneighbours of $v$ induce a path of order three by robustness. Its middle vertex is $u$. Every page sees $u$ or one or both tips, and cannot see both kinds. The graph $A_i-v$ is bipartite. There must be two pages of each kind, since otherwise one could add $v$ with at most one conflict. Call the pages seeing $u$ the first pair. Each has only that neighbour in $A_i-v$.

Use a colouring of $F-vi$. Both proper bipartitions of $A_i-v$ supply spoke assignments for any fixed boundary there. Blocking against them forces each $x\in P$ to choose one member of each pair. If it chooses $a$ and omits $b$ in the first pair, then in the assignment with that pair red one cannot turn $a$ blue, as this would remove the only red agreement. Hence the boundary edge $au$ is blue. In the complementary assignment one cannot turn $b$ red, so $bu$ is red. All $x$ choose the same first member. The family $P$ must therefore be nonempty, consist of two-element sets, have size at most two and contain no complementary pair. This is the test $\texttt{can_meet_eight}$.

**Further one-root restrictions.** For four pages and an opposite link of order eight we also enumerate the actual choices of $Q$ from all small links. Generate the seven triangle-free robust links of order eight and minimum degree two by the minimum-degree construction alone. For every root with four pages take every boundary and all page permutations. Retain the nonempty projected families that block some nonempty choice on the first side. A surviving value in a group with $P\ne\varnothing$ must be in a whole such family contained in the retained values. For a general opposite link we also record whether it admits a singleton projection consisting of a nontrivial page subset. When it cannot, apply the second-value condition.

### Two adjacent leaves

Let $i,j$ be adjacent in $A$ and both of degree eight in $F$. Use $p=p_i,q=p_j$ and let $r$ count pages of $ij$, including $v$. Then $2\le r\le4$. Apply this test for $p+q\le6$. In a colouring of $F-v$ remove the stars of $i,j$. At $i$ take the two adjacent roots $v,j$ in its eight-vertex link. On deleting those roots, project every allowable spoke assignment to the $p-1$ other pages of $vi$ and the $r-1$ other pages of $ij$. The two sets of positions are disjoint by triangle-freeness of the link. Enumerate these families for all small links, roots, orders within both blocks and boundary colours. Do the same at $j$ with $q,r$.

Take a pair of families. For every pair of members, try both colours on $ij$ satisfying the $r-1$ remaining triangles on that edge. For red the two red sets on the common block must be disjoint, for blue their union must cover that block. Record the first blocks and the colour of $ij$. The resulting family of $p+q-1$ bits must be fully retained with the other edges of $A$ fixed. Indeed, assignments on the two stars impose no additional joint condition. The real family contains the starting value. Keep the union of such contained families. This is the operation $\texttt{retain}$. Removing a family whose every point is already covered by smaller families contained in it preserves the operation.

All the one-root and two-leaf filters for a prescribed set of restrictions are iterated until stable, followed by the existence test at each root. An empty set or failed existence test proves impossibility under the prescribed restrictions.

## 5. Matching the two ends of an edge

Use [network.py](network.py). A first profile at position $i$ consists of the page count, $h,\delta_i,s$, three numbers and the flag that the current minimum for $h_i$ exceeds eight. The numbers are $t_i+s$ plus the three reserve capacities of the induced graph on the nonneighbours of $i$ in $L$, excluding $i$. Thus the opposite profile supplies all three scores at $i$ after adding $\delta_i$. The fixed-degree restrictions of §3, the page count and the degree flags give initial possible opposite profiles.

For any current lists use componentwise minima of the opposite scores and the contact costs, including the argument of the maximum in §3. These bounds may come from different choices. All tests are monotone in these quantities. Remove a record if its bounds violate the contact inequality or allow a selection in §2. For each single choice substitute its quantities at its own position and repeat the tests to remove this choice if impossible. One can restrict the selection tests to triples containing the substituted position. Also require reciprocal support. This means that each allowed opposite profile must occur with a list allowing the original one. Repeat to stability, then allow the one-root colour tests for positions of at least four pages forced opposite degree eight. There remain 2,860 records.

**A further test on the pages.** Label each position by its profile, its current list and its three-page kind (zero for other counts). Two labels match if their lists allow each other's profiles and the sum of kinds is at most four. Extend the label by the unordered list of labels on its pages, retaining multiplicities. For two extended labels at opposite ends we now require a bijection of their pages. A pair of pages may be matched only if some record contains adjacent positions whose unextended labels match the labels of the respective pages. Indeed the common vertex has the two centres adjacent in its link. The test only asks for existence for each pair separately.

This gives a symmetric relation on extended labels. Use it to update opposite profiles and the previous restrictions. At a three-page position having only opposite kinds at least two apply the second-value condition. Rebuild the labels and repeat to stability. There are 2,047 records. Now at each record prescribe the neighbours forced to degree eight by the extended relation, and run §4 including adjacent leaves. Of the 1,830 remaining records, two more disappear on rebuilding and iterating the previous restrictions. The resulting 1,828 records give 4,937 extended labels with 645,054 ordered pairs of possible opposite labels.

### Conditional lists

For a record with $2e(A)\ge3h$, [catalogue.py](catalogue.py) tries every mask $x$ of the positions having opposite degree eight. At each position take only the opposite labels satisfying the degree choice. Test the numerical minima again and apply §4 for the specified low positions. We also cover all reserve-compatible choices by products of lists. Whenever the three **maximum** scores for an ordered triple reach the selection threshold, every actual assignment must avoid attaining at least one of those maxima. Branch by removing all maximizers at one of the three positions. An empty list is a dead end. At a terminal product all combinations satisfy the score restrictions. Discarding products contained in others preserves the cover. Intersect each product with the degree choices and keep the nonempty results. For $2e(A)<3h$ take one unrestricted alternative, denoting unknown degree choices by $x=-1$. There are 9,265 alternatives in total.

At the 967 distinct pairs $(A,x)$ with specified mask and order at most nine we also test restrictions on the opposite links. The tuple
$$
 W=(224,208,168,84,42,21,11,7)
$$
encodes the Wagner graph by adjacency masks, bit zero denoting vertex zero. At each degree-eight neighbour on three pages we may restrict its link to $W$. Use just this link in the two-leaf test and require at least two values in each realized nonexempt group, since each root of $W$ has kind two. At four-page positions we may forbid a singleton projection on the opposite side. Run §4 for subsets of these restrictions. When a subset fails, any stronger prescription also fails. Retain the 710 inclusion-minimal failures over all pairs. Each imposes a disjunction, requiring at least one of its restrictions to be false.

## 6. Recolouring the four pages simultaneously

Consider an edge $vi$ with four pages and with $2e(A)\ge3h$ at $v$. Use $(A,i)$ for its rooted link there, and $(B,j)$ at the other end. Try all 24 identifications of the pages. Denote the common vertices by $U$. They are independent even in $G$. The other neighbours of the two ends in $F$ are disjoint.

Start from a colouring of $F-vi$ and remove both centres. A record here is a pair of boundary colourings on $A-i,B-j$. They have no edge in common. Call the record blocked if every pair in the two projections of §4 is blocking. Call it live if both projections are nonempty. The original colouring gives a live blocked record.

For each $u\in U$, the edges at $u$ on the two boundaries form a row. In the graph without both centres, vary the star of $u$, projecting to this row. Different such stars can be changed independently, since no triangle contains two members of $U$. Thus each row has a family of permitted values containing its starting value, and the **entire Cartesian product must be blocked**. Any unblocked record could be extended by both centres and their edge. Some records in the product can have an empty projection. Only the starting record needs to be live.

[Products](products.py) tests this necessary condition as follows.

1. For the two boundary tables list the projections for all colourings. For a left colouring also tabulate all page subsets blocking every member of its projection. The right projection in the common order must be contained in that table. There are at most 13 boundary edges per side in this calculation.
2. Try all 16 choices of which pages have degree eight. On each side the four pages form an independent set in the centre's host link. For each page position with page count $p$ relative to that centre, use the lower bounds in §2 with $t_i=p$ and the chosen degree class. Reducing $t_i$ to $p_i$ weakens the lower bound. Each ordered triple must have total at most 20, by $j=4$ and $s\ge0$ in §2. This gives a separate upper bound for each of the three scores at each position by subtracting lower bounds for the other two. If a triple of lower bounds already exceeds 20, skip the choice.
3. For each page $u$ the two centres occupy adjacent positions of a single record at $u$. Their extended labels must be possible opposites of the page positions on the two sides. Take the union of possibilities over all records with those rooted links at the centres. At the common vertex require the chosen degree class and check its two triples of profile numbers against the respective upper bounds. The omitted additions $\delta_i$ from the centres are nonnegative. An empty list is impossible.
4. For each allowed common link delete the two centre positions and project legal spoke assignments to the two blocks of the row, just as in §4. Use every boundary colouring and all permutations within each block independently. To limit work, if **any** permitted link has order above nine, or has order nine with more than four projected bits, allow the starting row alone as a family. This is safe because it is a subset of the true choices containing the starting value. Otherwise retain all the generated families, keeping just inclusion-minimal ones **for each starting value**.
5. For each live blocked record ask whether one can take one family per row so that the product is blocked. The routine in [compatible.c](compatible.c) extends one row at a time and checks every change against all combinations of the earlier rows. A failed prefix can never recover because later rows permit their unchanged values. Changes are stored as exclusive-or differences from the initial bits, using 16 bits per side.
6. Retain the number of degree-eight pages if some identification, choice and starting record passes. For
   $X=(448,416,336,304,140,74,37,19,15)$ rooted at position 8, additionally try each combination of two restrictions on the pages. The low bit of the mode (value 1) requires every degree-eight page to have link $W$. The other bit (value 2) excludes order-nine links with at most twelve edges. Use these restrictions in step 3 before allowing a fixed row in step 4.

There are 6,282 ordered pairs of rooted links to test, including 754 beginning with $(X,8)$. Exactly 829 pairs allow some outcome. For mode zero the numbers of allowed pairs for zero through four degree-eight pages are 643, 595, 479, 43, 0. Modes 1, 2 and 3 supply respectively 94, 112 and 81 further outcomes counted with multiplicity over pairs and counts. All 2,047 outcomes are regenerated during verification.

## 7. A short integer certificate

[Slots](slots.py) assigns a label to each position in each alternative. It remembers the extended label, a category and page count, the singleton flag on four pages and, for those positions, the rooted link and the number of degree-eight pages if known. At every position, whatever the page count, we also keep the known number of degree-eight pages or the unknown flag next to the list of opposite choices. Use the category table in the code literally. These are names chosen to make the price table small. No invariance under graph automorphisms is needed. Fix once and for all one labelling representing each vertex's record.

At each position replace possible opposite extended labels by **all** their realizations as labels. For four pages require the mode-zero result of §6 in each direction with a known count, and agreement when both counts are known. Impose every disjunction of §5. At $X$ also impose three disjunctions, one per nonzero mode. Either the opposite rooted link at 8 is allowed at this mode and count or a page violates one of the requested restrictions. The page positions here are 0 through 3. Category 0 means $W$, categories 1 and 2 are the other order-eight cases, and 15 is precisely the order-nine class with at most twelve edges. To enforce a disjunction, take the union of the branches satisfying each alternative by restricting the corresponding list. No simultaneous choice is lost.

Require reciprocal support of labels with matching counts of degree-eight pages at every edge with both counts known. Iterate until stable, discarding entries with a missing choice at any position. An actual graph survives by choosing its own realized data throughout. The 7,699 rows before this step leave 7,642 afterwards.

Now keep only the role $a=10\cdot\text{category}+p$ at each position. The possible roles at the other end form a set $D$. The roles of the adjacent positions in $A$ form a **multiset** $C$. Each position represents an outgoing edge at the centre, each entry of $C$ a triangle through it. The price file gives a scale $M=25600$ on the first line and 442 rows $a,b,c,w$ meaning $P(a,b,c)=w$. Other prices are zero.

The integer checker [charges.py](charges.py) tests two statements.

* **At a vertex** the sum over its positions of
  $\max_{b\in D}\sum_{c\in C}P(a,b,c)$ is less than $M(3h-2e(A))$. There are 1,218 distinct tests, with minimum slack 41.
* **At a triangle** let the ordered pairs of outgoing roles at its three corners be $(a,b),(c,d),(e,f)$, with opposite pairs along the edges $(a,c),(b,e),(d,f)$. For each triple of observed corner pairs with possible opposite pairs test
  $$
  P(a,c,b)+P(b,e,a)+P(c,a,d)+P(d,f,c)+P(e,b,f)+P(f,d,e)\ge0.
  $$
  There are 98 ordered corner pairs, 380 ordered opposite pairs and 2,734 distinct tests up to sorting the six summands. The minimum sum is zero.

In the actual graph take the actual opposite role on every edge. The vertex maxima can only decrease. Summing now counts each directed incidence exactly once, so the two tests contradict §1. This proves the theorem.

The [optional search](regenerate.py) uses a linear program with auxiliary variables for the maxima, minimizes the sum of absolute prices and tries rounding upwards at finer scale with a numerical tolerance of $10^{-7}$. The [integer file](prices.txt) can be checked directly without a numerical optimizer. For build instructions and the underlying marked results see [the guide](README.md).
