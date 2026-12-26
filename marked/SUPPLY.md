# Three leaves, allowing four-cliques

This extends [Carlos Ibáñez Sánchez, Part III](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md). Throughout, $G$ is five-clique-free with maximum degree at most thirteen. Let $F\subseteq G$ be minimal without a certificate for its own maximal cliques. Use the link properties in [LOCAL](../threshold/LOCAL.md). Every nonisolated vertex has at least eight neighbours in $F$, and each edge has two common neighbours in $F$.

## 1. Costs

Take a vertex $v$ of degree $d$ in $G$ and an independent set $J$ **in $G$** contained in $N_F(v)$. Designate three members of $J$ as leaves. For each leaf $i$ write
$$
 C_i=N_G(v)\cap N_G(i),\quad c_i=|C_i|\ge2,\quad
 E_i=N_G(i)\setminus N_G[v],\quad \ell_i=\max(0,7-c_i).
$$
Choose $\ell_i$ vertices $P_i\subseteq E_i$ on nonbare spokes from $i$. There are at least that many, by the degree bound in $F$. This leaves at most five vertices of $E_i$ outside $P_i$, since $|E_i|\le12-c_i$.

In the next section we prescribe pairs of vertices within each $P_i$. A set avoiding the prescribed pairs cannot, together with $i$, contain a maximal clique of $G$ through $i$ using just those exterior points. We ensure that the three sets of prescriptions together can be made admissible with at most six edges, in the sense of [PAIR](PAIR.md), by dropping a small number of points.

Here are sufficient conditions. For the table use only the guaranteed counts
$$
 a_i=|N_G(i)\cap N_F(v)|\le c_i.
$$
Sort the three $a_i$ in increasing order and require them to dominate one listed triple coordinatewise. We still choose the reserve sizes $\ell_i$ using the actual $c_i$.

| Points we may drop | Sufficient triples |
|---|---|
| 1 | $(2,4,6)$ or $(3,3,4)$ |
| 2 | $(2,3,4)$ or $(3,3,3)$ |
| 3 | $(2,2,4)$ or $(2,3,3)$ |
| 4 | $(2,2,3)$ |
| 5 | $(2,2,2)$ |

If the applicable row costs $b$, remove the centre, the three leaves, the $d-|J|$ neighbours of $v$ outside $J$, every vertex of any $E_i\setminus P_i$ and the at most $b$ dropped points. A vertex removed for one leaf is lost to all leaves. The total removed is at most
$$
 19+d-|J|+b. \tag{1}
$$
In particular if $n\ge71$ and $b\le |J|+11-d$, at least 41 points remain. Restrict the surviving marks and apply PAIR to obtain ten free vertices. Adjoin the three independent leaves. They have no neighbours in $J$ and each can only see retained elements of its reserve among the ten vertices. The prescription property applies. Finally adjoin $v$. Its only selected neighbours are in $J$, an independent set on nonbare spokes. This gives fourteen free vertices.

## 2. One reserve

The link of $i$ in $G$ is four-clique-free. Any graph on at most five vertices with this exclusion has a proper colouring with three colours. For five vertices use two disjoint missing edges as colour classes if possible. Otherwise the missing edges all meet pairwise and, since they cannot form a star by the clique exclusion, they form a triangle. Its three vertices form one independent class. Smaller graphs follow by adding isolated vertices.

Colour $G[P_i]$ this way. Mark all edges of that induced graph lying on no triangle there, and all edges between the first two colour classes. This meets every nontrivial maximal clique and marks exactly one edge per triangle. A maximal clique of $G$ through $i$ with all its other vertices in $P_i$ uses at least two of those vertices by eligibility. They form a maximal clique in $G[P_i]$, so the marks suffice. In particular no two marks from this leaf occur in the same triangle of $G$.

For $a_i=c_i=3$ we need a choice of four points for which the marked edges omit a four-cycle. If there are five eligible points some four do not induce a four-cycle, since otherwise the five four-sets would count twenty edge incidences, not divisible by three. If the induced graph on four points has a triangle then the rule above uses at most two marks (a triangle with at most one extra edge, or a diamond). Thus only the case of precisely four eligible points inducing a four-cycle needs further attention.

Here $i$ has exactly eight neighbours in $F$, namely $v$, the three common neighbours and the four exterior points. Since $a_i=c_i$, all three common neighbours see $v$ in $F$ too. If any edge of the cycle has a common neighbour in $C_i$, it need not be marked since the corresponding triangle through $i$ extends in $G$. No larger clique through $i$ and only these exterior points is possible. Such an edge always exists. The function `four_cycle` of [supply.py](supply.py) checks this using all failed links on eight vertices. In the $F$-link of $i$ choose the position of $v$ with its three neighbours. Of the 202 resulting cases, for every partition of the remaining vertices into two independent pairs, some neighbour of $v$ in this link sees members of both pairs. Take the two independent classes of the exterior four-cycle. A point common to these two selected vertices supplies the desired extension. Omitting that mark preserves the one-mark-per-triangle property.

## 3. All overlaps

For lower bounds $2,3,4,6$ on $a_i$, respectively, the graphs of marks on a reserve are contained in the following templates. Extra isolated points can be added before embedding.

* At two, the star on five vertices, $K_{2,3}$ or the five-cycle. Indeed any triangle-free graph on at most five vertices is bipartite or is a five-cycle.
* At three, the star on four vertices or a four-vertex path. If $c_i=3$ the four-cycle has just been excluded. If $c_i>3$ there are at most three points in this reserve. When the table uses only a lower bound of two, even a four-cycle fits in the five-vertex templates.
* At four, a path on three vertices.
* At six, no edges.

The templates are allowed to add edges, even on pairs absent in $G$. Give each genuine surviving edge one of the leaves which prescribed it as its colour. By §2 every triangle in the union of genuine marks uses all three colours. If some count is at least four then one colour has matching number at most one. In that case the union contains neither two disjoint triangles nor a four-clique. Indeed in a four-clique with every triangle using all three colours, opposite edges have the same colour and each colour is used.

The function `overlays` places one template on top of another graph by choosing how many vertices to identify, the subset of the old vertices to use, and an ordered selection of distinct vertices of the new template to map onto it. The unused new vertices are fresh. We can ignore permutations of those fresh vertices. The first two templates are combined this way, then the third. Relabelling the union after the first step is harmless since all placements of the third are considered. No restriction is placed on overlaps, including points shared by all three leaves.

For each resulting union, `need` tests whether at most the allowed number of vertex deletions gives at most six remaining edges on at most eight endpoints, with no triangle or six-cycle. The test stops as soon as these conditions hold. Otherwise it tries deleting each nonisolated vertex. Success also works on every subgraph. If this test fails and one colour has matching number at most one, `sufficient` looks for a four-clique or two disjoint triangles in the template union. It recursively checks deletion of **each possible single edge** of this obstruction, since some such edge must be absent in the genuine marking. These edge deletions only test possible subgraphs. They do not consume the vertex budget. The program fails if any necessary branch remains unresolved.

This checks the entire table of §1. Dropping an isolated point introduced only by a template is unnecessary, so the resulting bound applies to the actual sets.
