# Recolouring at a missing vertex

**Local theorem.** Every finite $K_5$-free graph in which each vertex of degree at least nine belongs to at most thirteen triangles has a triangle-free spanning subgraph meeting every inclusion-maximal clique of order at least two in an edge.

This property of a triangle-free subgraph will be called a certificate. An edge colouring represents a certificate if there is no red triangle and every nontrivial maximal clique has a red edge. All graphs are finite, simple and undirected. The local theorem does not impose any order, free-number or diameter condition.

## 1. Minimal obstruction

Take a graph $F$ violating the theorem with the fewest edges and delete isolates. The degree and triangle hypothesis is hereditary for subgraphs. $F$ is connected, as otherwise certificates could be combined. Think of one negative clause per triangle (forbidding all red) and one positive clause per maximal clique of size at least two. Deleting any nonempty set of edges allows the remaining edges to be coloured satisfying **all original clauses containing no deleted edge**. A certificate of the smaller graph suffices since a surviving maximal clique stays maximal. In subsequent recolourings we impose just the surviving original clauses.

Every edge of $F$ lies on at least two triangles. An edge on none can be restored red. An edge on just one is in no other nontrivial maximal clique, so one of the two colours works. For a vertex $v$ write $L_v=F[N_F(v)]$ for its link and put $h_v=|L_v|$, $e_v=e(L_v)$. Links are $K_4$-free and have minimum degree at least two. In particular $h_v\ge3$ and $e_v\ge h_v$. For $h_v\ge9$ we have $e_v\le13$, so $h_v\le13$.

Remove the star of $v$, meaning all incident edges. Consider a satisfying assignment of the surviving clauses. Restrict its colours to $L_v$. The red link edges contain no triangle. A red spoke set must be independent in the red link graph and meet every all-blue maximal clique in $L_v$, counting singletons. This is also sufficient. Indeed the only lost clauses are the triangles and maximal cliques through $v$. Call a boundary colouring with no such choice a **failed state**. A **realized** state is obtained from a satisfying assignment after removal of the star. There is at least one, and every realized state is failed.

## 2. Transfer across an edge

Consider an edge $vw$ in $F$. Its pages are the common neighbours $C=N_F(v)\cap N_F(w)$. In $L_v$, the vertex $w$ has neighbourhood $C$. Group the failed states at $v$ by their colouring of $L_v-w$. Within a group the only varying colours are those from $w$ to $C$. Record a pattern as the subset of $C$ receiving red edges from $w$.

Start with a list of states containing all realized states at every link. A group at the root $w$ now gives the following data.

* The coloured graph on $C$.
* $X$, all subsets of $C$ attainable by red spokes from $v$ when its spokes other than $vw$ are restored against the fixed colouring of $L_v-w$. Ignore all clauses containing $vw$. Thus we choose a red-independent subset of $L_v-w$ hitting all all-blue maximal cliques of the **original** link $L_v$ that avoid $w$, then project onto $C$. This list depends only on the group boundary.
* $Y$, the patterns at $w$ in the currently listed states of the group.

Consider a realized state of this group, with pattern $y\in Y$. In a realizing assignment remove the spokes at $w$ as well. This fixes a group boundary $L_w-v$ at the other end. Let $X'$ be its corresponding list of choices for $w$. The original pattern $y$ belongs to $X'$. Every choice in $X'$ produces a realizing assignment with $v$ missing, with the same boundary $L_v-w$, so $X'\subseteq Y$. If $X$ is nonempty, every choice in $X$ likewise gives a realizing assignment with $w$ missing. This gives another listed group, with patterns $Y'$ and $X\subseteq Y'$. The two group boundaries agree on the coloured page graph. Choices at either end are determined entirely by that end's link with its root removed and the specified original clique demands. No clause through both ends survives the removal of $vw$.

Consequently, when $X\ne\varnothing$ a necessary test for retaining $y$ is that there exists another group after identifying the coloured page graphs by some isomorphism with
$$
y\in X'\subseteq Y,\qquad \varnothing\ne X\subseteq Y'.
$$
We allow the other group to come from any candidate link, even another copy of the same type. When $X$ is empty we leave the state untested at this root.

There is one further requirement at **every** root. Start with a satisfying assignment after deleting only $vw$. Removing the star of $v$ gives a realized state for which $X$ contains the old red pattern from $v$ to $C$. Thus at least one state must pass the test with $X$ nonempty at this root. If no such state survives the test at a root we may discard the entire link.

Apply these rules simultaneously at all roots and repeat. By induction no realized state is lost. For this induction one may put the state of any actual link on each isomorphic representative by every identification. The rules only need overestimates of the sets of realizations and allow every page isomorphism.

## 3. Finite lemma

For all $K_4$-free links of minimum degree at least two on three to thirteen vertices, restricting to at most thirteen edges at order at least nine, these tests give the following necessary conditions.

1. The link has at least eight vertices.
2. A link with just one triangle has degrees $3,3,4$ at its triangle.
3. A link with more than one triangle has exactly two. They share an edge with both ends of degree four and the two other vertices of degree three.
4. For a link with at most one triangle, $2e_v\le3h_v$.

### Reproducing the finite lemma

Run `python3 -I -B links13.py` with Python 3.10 or later, from this directory. The [standalone program](links13.py) does not use external data. The graph generator removes a minimum-degree vertex in reverse. For an order-$n$ graph with edge cap $m$ and minimum degree at least $d$ the parent has at most $m-d$ edges and minimum degree at least $\max(0,d-1)$. Restore a new vertex of degree $k\ge d$, joining every old vertex of degree below $k$ and requiring all final degrees to be at least $k$. We need only $k\le1+\delta(\mathrm{parent})$. Reject a neighbourhood containing a triangle, which would produce a four-clique. Every graph sought is covered. The function `representative` only permutes vertices. Even a failure to identify some duplicates would be harmless.

For each edge colouring its red set is encoded as an integer $b$. Bit $b$ of a bitset represents membership in a family of colourings. The red masks of successive edges alternate runs of zeros and ones of lengths $1,2,4,\dots$. The program excludes all-red triangles and tries every spoke set. An independent set hitting all maximal cliques works on every boundary and permits an early exit. Otherwise the remaining colourings are exactly the failed states. The initial counts are as follows.

| Order | Links | Links with failures | Failed states |
|---|---:|---:|---:|
| 3 | 1 | 0 | 0 |
| 4 | 2 | 0 | 0 |
| 5 | 8 | 0 | 0 |
| 6 | 41 | 0 | 0 |
| 7 | 285 | 0 | 0 |
| 8 | 3339 | 52 | 393 |
| 9 | 3135 | 222 | 4083 |
| 10 | 2340 | 198 | 4041 |
| 11 | 683 | 40 | 507 |
| 12 | 97 | 3 | 18 |
| 13 | 10 | 0 | 0 |

For a fixed link and root, `root_blocks` first computes $X$ against every boundary, then groups the failed states and generates all permutations taking the coloured page graph to its least form. Distinct states within one group have distinct page patterns. The masks in `filter_states` use subsets of pages as bit indices. One normalized orientation at the tested end and all normalizing orientations at the other cover all isomorphisms. The pairs (links, states) are
$$
(515,9042),\quad(119,3545),\quad(93,3429),\quad(92,3405),
$$
then unchanged. The final routine `conclusion` checks the four assertions, including the shape of the common edge. This completes the first calculation.

## 4. Closing the argument

Suppose two four-cliques in $F$ share a triangle $abc$ and have fourth vertices $s,t$. All three links at $a,b,c$ have the two-triangle pattern. In each, $s$ has degree three, so the edges $sa,sb,sc$ each belong to precisely three triangles of $F$. The link at $s$ would therefore have a triangle with degrees $3,3,3$, contrary to the finite lemma. Thus no link has more than one triangle.

The real triangle-edge incidence matrix of $F$ has full column rank. Otherwise, in a nonzero null vector colour the positive edges red and the negative ones blue. Every triangle touching the support gets both colours, and any nontrivial maximal clique touching it contains a touched triangle. Use minimality on the zero entries to finish. Hence the number of triangles is at least the number of edges. But
$$
6(\#\text{triangles}-\#\text{edges})=\sum_v(2e_v-3h_v)\le0 .
$$
Equality must hold at every vertex. Since $e_v\le13$ when $h_v\ge9$, we have $2e_v<3h_v$ there. Thus every link has eight vertices and twelve edges.

Repeat the transfer test starting from **all** failed states of links on eight vertices with twelve edges, including any types already discarded. This is safe because the equality condition now holds at both ends of every edge. The routine `equality_rounds` gives
$$
(14,163),\quad(2,87),\quad(1,12),\quad(0,0).
$$
No realized state can be lost, but no state remains. This proves the theorem, without requiring any classification of graphs by their neighbourhoods.
