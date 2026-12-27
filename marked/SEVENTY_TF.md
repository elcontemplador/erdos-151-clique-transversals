# Clique transversals at order 70 in graphs without a four-clique

**elcontemplador · 27 December 2026 · Research draft for [Erdős #151](https://erdosproblemaday.com/problem/151)**

A free set in a finite simple graph $G$ contains no inclusion-maximal clique of $G$ of order at least two. Write $\beta(G)$ for its largest size and $\tau(G)=|V(G)|-\beta(G)$. A certificate is a triangle-free spanning subgraph meeting each of these maximal cliques in an edge.

**Theorem.** If $G$ has no four-clique, has order $n\ge70$ and satisfies $\beta(G)\le13$, then $G$ has a certificate.

Consequently $\tau(G)\le n-\min\{H(n),14\}$ for this class, where $H(n)$ is the least independence number of a triangle-free graph of order $n$. Indeed an independent set in a certificate is free. Deleting vertices from [Kolodyazhny's 73-vertex example](../level14/README.md) shows that $H(70)\le14$. This proves the proposed bound at order 70 **under the four-clique exclusion**. The unrestricted problem remains open.

[Carlos Ibáñez Sánchez, version 4](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md) obtains the numerical bound from 71 in this class. His two-centre and three-leaf arguments are the starting point. See also [Nicolas Fernando Martini's discussion](https://github.com/rolottr/erdos-151-clique-transversals-cap16) and the [earlier credits](../threshold/CREDIT.md). Our [order 71 result](SEVENTY_ONE.md) allows four-cliques. Here the absence of four-cliques permits stronger selections. The main gain comes from using several triples of leaves at the same vertex. If each triple fails separately, their sets of four exterior neighbours have incompatible intersections.

## 1. Additional marked selections

Use [PAIR](PAIR.md), including its notation and its numerical Ramsey inputs. In a graph $G$ without a four-clique, a marking on $U\subseteq V(G)$ consists of edges of $G[U]$ whose two endpoints must never both be selected. A selection must also be free in **the entire graph**. A string of digits denotes disjoint paths of those orders. We need the following additions to PAIR. Each marking listed at level ten is meant exactly, apart from isolated vertices.

* At $t=8$ on at least 28 vertices allow eight marks on at most eight endpoints, with neither a triangle nor a six-cycle and excluding degree sequences $(1,1,2,2,2,2,3,3)$ and $(1,2,2,2,2,2,2,3)$. Degrees here ignore isolates.
* At $t=10$ on at least 41 vertices allow $8,54,522,333,432,442,22222$. For ten endpoints require that no triangle of $G$ contains two incident marks.
* At either level allow a six-cycle alone if neither of its alternating triples is a triangle of $G$.

The old selections are still available. They include triangle-free markings with no six-cycle, on at most eight endpoints, with at most seven edges at level eight and at most six edges at level ten. These combined families are closed under vertex deletion. In particular removing a vertex of $442$ can leave $432$. At level eight even arbitrary deletion of marks is permitted, since a proper subset of an eight-edge input without a six-cycle or of the pure cycle falls in the old family.

### 1.1. Finding adjacent ordinary vertices

Take a smallest obstruction in number of edges as in PAIR §1, here denoted by $D$. It is a spanning subgraph of $G[U]$ containing all marks with no certificate for its own maximal cliques that includes all marks. A vertex of positive degree outside the set $S$ of marked endpoints is ordinary. Such vertices have degree at least eight in $D$. Every unmarked edge is on at least two triangles and on some maximal clique without a mark. Use red for certificate edges and blue for all other edges.

First, $D[S]$ has a certificate containing the marks. Otherwise minimize the number of edges again on $S$. Only all-unmarked triangles remain to be hit, since an unmarked maximal edge is impossible in a minimum obstruction. For a pure six-cycle, any triangle with no mark would be an alternating triple, already excluded.

For the other markings with at most nine endpoints use `endpoint` in [pairs70.py](pairs70.py). Start with a partial host consisting of the marks. Ignore a branch as soon as the host contains a four-clique. For each partial host, find a triangle-free red graph on the complete set of pairs that contains the marks and hits every currently present all-unmarked triangle. Do this by choosing an unhit triangle and branching on each of its edges that would preserve the absence of red triangles. Iterate until a solution is found and enlarge it greedily. A previous solution that hits every current demand can be reused.

Any obstructing supergraph must contain a triangle missed by this solution. Otherwise restrict the red edges to the actual host, preserving every required hit. Accordingly branch on **adding the three edges of each possible missed triangle**, one triangle per branch. Every branch adds an edge and repeated hosts need be processed only once. The potential triangles can omit any that already create a four-clique together with the marks. The search terminates without an obstruction. The 116 old inputs and 44 additional eight-edge inputs visit 32,501 and 2,292 partial hosts respectively. The four nine-endpoint patterns $54,522,333,432$ visit 37,599, 118,915, 133,348 and 138,875 respectively.

At ten endpoints we use a vertex partition into two triangle-free parts. Here is a short check by `partition`. A four-clique-free graph on ten vertices has an independent triple by $R(3,4)=9$. Remove it. For each of the 685 possible graphs on seven vertices up to relabelling, list all partitions into two triangle-free parts, fixing one vertex on the second side. When one part is independent, append the entire triple there. Otherwise, for each possible triangle-free neighbourhood on the seven vertices, list the partitions to which a vertex with this neighbourhood can be added. One of the two intersections of its neighbourhood with the parts must be independent. For the three vertices removed these choices do not interfere. All triples of these lists, including repetitions, have nonempty intersection. After duplicate lists are merged, 120 unordered triples with repetitions need testing. Colour same-part edges red, crossing edges blue and all marks red. Every triangle has a red edge. A red triangle would need two crossing marks, impossible by hypothesis.

Suppose the ordinary vertices are independent. If there are none the preceding certificate suffices. For $|S|\le9$ each ordinary vertex $x$ sees all of $S$ in $D$ except possibly one vertex $w$. Its neighbourhood $T$ is triangle-free. A blue edge within $T$ in the certificate of $D[S]$ must lie on a triangle there. Its third vertex must be $w$ and at least one edge to $w$ is red. Colour the spokes to $T$ by copying the red neighbours of $w$, using blue elsewhere, or all blue when $T=S$. This hits every triangle through $x$ and a red triangle would copy a red triangle at $w$. All ordinary vertices can be dealt with independently.

For ten endpoints fix one ordinary vertex and its neighbourhood $T\subseteq S$ in $D$. Put $B=S\setminus T$, of size at most two. Colour all edges of $D[S]$ within each part red, all marks red and other edges blue. A red triangle would need two crossing marks. Every triangle has a red edge. It remains to colour the spokes at each ordinary $x$. All blue edges in its link touch $B$. If the vertices of $B$ in this link are independent, give just those vertices red spokes. If they are the ends $a,b$ of an edge, give red spokes to all neighbours of $a$ in this link. They are independent since the link is triangle-free. They include $b$ and meet every blue edge at $a$ or $b$. In either construction the remaining spokes are blue. Unmarked edges of $D$ are on triangles, so only triangles and the marks matter. This gives a certificate, a contradiction.

### 1.2. The two-centre step

Choose **any** adjacent ordinary $x,y$ in $D$. Follow PAIR §§3–5. In $G[U]$ the common set $C$ is independent and none of it will be retained. Write $c=|C|$, and $X,Y$ for the eligible exclusive neighbours, those on nonbare spokes. A nonbare edge is an edge on a triangle. Let $p_x,p_y$ be the vertex cover numbers of the marks visible in the respective neighbourhoods, $p=p_x+p_y$, and $E$ the number of marks invisible in both. The objective at order $t$ is to keep at least
$$
 g(t)+p-c,\qquad g(8)=4,\quad g(10)=5
$$
exclusive vertices, paying one more retained vertex per outside deletion. Mark all edges within each retained side as well as all surviving old marks. The former are triangle-free within each side. The lifting argument of PAIR then applies. For completeness we check the old cases in this class too. At level four on nine vertices a marking with at most seven edges on at most eight endpoints, with neither a triangle nor a six-cycle, has a vertex cover of size at most four by PAIR §2. An ordinary vertex would give four free neighbours even after deleting a cover. At level six on 18 vertices use the same marking family and $g(6)=1$ to reduce to four. At level eight use the original six-set result. At level ten use the extended eight-set result.

The bound $c+|X|+|Y|\ge10$ used in PAIR has a direct proof here. Inside $N_D(x)$ let $P$ consist of those vertices adjacent to $y$ in $G[U]$, and $Q$ of the remaining vertices except $y$. Then $P$ is independent and $y$ misses $Q$. If $D[Q]$ had at most one edge, delete the star of $x$ and colour the rest. Restore the spokes to $Q\cup\{y\}$ with one colour, opposite to the colour of the possible edge of $D[Q]$. Use the other colour on spokes to $P$. This satisfies all restored clauses, a contradiction. Hence $|X|\ge |Q|\ge3$ and similarly $|Y|\ge3$. Also $c+|X|,c+|Y|\ge7$ by the ordinary degree bound. These imply the required sum. We keep the original, weaker lower bounds in the size loop.

Here are details on the extent of the finite checks. The subsets $x',y'$ of marked endpoints seen by the two centres may be arbitrary with no mark inside their intersection. Exchange the centres freely. For paths we may reverse each path and permute equal components. Use $p_x,p_y\ge9-t$ and
$$
 \max(2,|x'\cap y'|)\le c\le
 \min(t-2+p_x-|x'\setminus y'|,\ t-2+p_y-|y'\setminus x'|).
$$
If $g(t)+p+E\le10$ use PAIR §4. That choice uses only the side sizes and the number of extra marks. If $c\ge g(t)+p+E$ delete an endpoint of each extra. Otherwise try all componentwise minimal exclusive sizes $a,b$ with $a+b\ge10-c$, $a\ge\max(0,7-c,11-t-p_y)$, and symmetrically for $b$. Each size must also fit all exclusive endpoints of visible marks on that side. The tests `nominal` and `cover_extras` from PAIR use the old seven-mark cap, with no common vertex retained. If the second test pays for some endpoints and the required exclusive size is now nonpositive, only the matching within $Z=S\setminus(x'\cup y')$ remains relevant. That matching has at most eight endpoints. Otherwise all ten original endpoints would lie in $Z$ and none would have been deleted, so the entire input would be a matching. This is $22222$, already handled by $g(t)+p+E\le10$.

For the 116 old inputs the numerical tests suffice with zero size rows at $t=6$ and 304,388 at $t=8$. At $t=10$ the 66 old inputs with at most six edges give 1,487,842 rows and again the numerical tests suffice. The empty marking is covered by PAIR §4. At $t=8$ there are 44 new eight-edge inputs up to relabelling. They and the pure cycle give 615,823 size rows after the initial skips. All pass the numerical tests. The next table gives the results for $t=10$.

| Marking | Size rows | Rows needing placements | Distinct placements | Left |
|---|---:|---:|---:|---:|
| $8$ | 66,187 | 8 | 8 | 0 |
| $54$ | 137,076 | 35 | 35 | 0 |
| $522$ | 41,959 | 0 | 0 | 0 |
| $333$ | 13,739 | 3 | 3 | 1 |
| $432$ | 69,855 | 3 | 3 | 0 |
| $442$ | 154,648 | 180 | 179 | 0 |
| $22222$ | 0 | 0 | 0 | 0 |
| Six-cycle | 6,460 | 0 | 0 | 0 |

For a detailed placement use `profile` of PAIR §6, including the convention of extra formal endpoints. Only genuine vertices on visible marks are compulsory. Complete each exclusive side to a maximal triangle-free graph on its own vertices. The routine `maximal_tf` generates all labelled possibilities by branching on each pair in turn and checking maximality at the end. Write $Z=S\setminus(x'\cup y')$. For every pair of completions containing all internal marks, try all $5+p-c+|Z|$ vertices among the two sides and $Z$. Count all completed internal edges and all retained marks. Require the extended eight-set conditions. If a pure six-cycle is used, each alternating triple must contain two vertices within a single side. Their pair is absent even in the completion and hence also absent in the host. Deleting any artificial edges or demands still works by the deletion property at level eight.

### 1.3. The last placement

The only remaining case is $333$ with $c=4,a=b=3,p=6,Z=\varnothing$. Number $C$ from 0 to 3, the sides 4 to 6 and 7 to 9. The marks are
$$
 04,\ 15,\ 26,\ 07,\ 18,\ 29 .
$$
Every marked endpoint belongs to a visible mark, so all are genuine. The requirement is to keep seven vertices, since $5+p-c=7$. Enlarging either side by one eligible vertex passes the same check. Indeed take four there and three on the other side. All old marks disappear when $C$ is omitted, leaving at most $4+2=6$ internal edges in two triangle-free graphs of orders four and three. Thus the sizes must be exact. At each centre all eight possible neighbours in $D$ must be present, since its degree is at least eight. In particular vertex 3 is ordinary and forms a triangle with $x,y$ in $D$.

The argument applies to every edge of this ordinary triangle. At each edge the centres must see opposite leaves of each of the three marked paths in $G[U]$, each centre seeing exactly one of the two leaves. Three binary choices cannot be pairwise different. This finishes the marked selections.

## 2. Three exterior reserves

Suppose the theorem fails. Fix $G$ as in its statement without a certificate. We have $\Delta(G)\le13$ since every open neighbourhood is free. Take a spanning subgraph $F\subseteq G$ with as few edges as possible without a certificate for its own maximal cliques. By [LOCAL §§1–3](../threshold/LOCAL.md), every edge is on at least two triangles of $F$ and every nonisolated vertex has at least eight neighbours. For the latter use only the failed-state test through degree seven. We impose no initial cap on the number of triangles through a vertex.

For nonisolated $v$ write
$$
 T=N_F(v),\quad h=|T|,\quad L=G[T],\quad S=N_G(v),\quad d=|S|.
$$
The graph $L$ is triangle-free, has minimum degree at least two, and contains the possibly smaller link $F[T]$. Call a vertex high if its degree in $L$ is at least three. Choose an independent $J$ of $L$ with three designated leaves. For each leaf $i$ take
$$
 C_i=S\cap N_G(i),\quad c_i=|C_i|\ge d_L(i),\quad
 E_i=N_G(i)\setminus N_G[v],\quad \ell_i=\max(0,7-c_i).
$$
Reserve $\ell_i$ points $P_i\subseteq E_i$ on nonbare spokes of $i$. There are enough by $d_F(i)\ge8$. At most five points of $E_i$ are outside the reserve. Mark all edges of $G[P_i]$. These induced graphs are triangle-free.

If the union of the marks can be made suitable for the ten-set selection by dropping $b\le |J|-3$ points, we have a contradiction. Indeed remove $v$, the three leaves, $S\setminus J$, all $E_i\setminus P_i$ and the dropped points. This removes at most
$$
 19+d-|J|+b\le29
$$
vertices. Shared deletions cost at most the sum, and restrictions of the marks by other deletions are allowed. There are at least 41 vertices left. Choose ten free vertices avoiding the surviving marks and add the three leaves. They see only points of their own reserves among the ten. No selected pair there is joined and all retained spokes are nonbare. Finally add $v$, whose selected neighbours are in $J$ on nonbare spokes. Since maximal cliques have order at most three this gives fourteen free vertices.

### 2.1. The four-point overlap calculation

At a high leaf a reserve of size four can be chosen to avoid a four-cycle. This is [SUPPLY §2](SUPPLY.md), including `four_cycle`, with $d_L(i)=c_i=3$ when four points are needed. In the forced case an edge of the cycle would have a common neighbour in $C_i$. This would give a four-clique with $i$. Fix such a choice once for each high leaf at the centre $v$.

Consider any three induced triangle-free reserves on at most four points each with no four-cycle. If one set of marks can be covered by one vertex, drop that vertex, or pay nothing if empty. The other two give at most six edges on at most eight endpoints. Their union has no triangle, as two edges of a triangle would belong to one triangle-free induced reserve. If there is a six-cycle it uses all six marks, and each alternating triple has two members in some one reserve. Their pair is absent there and hence in $G$. Thus the extended selection applies.

Otherwise every reserve is a path on four vertices or two independent edges. The following finite implication is enough. **Unless the union of the three supports has size six and each pair of supports intersects in exactly two points, one point can be dropped to make the marks admissible.**

The function `overlays` in [leaves70.py](leaves70.py) tries the four multisets of size three formed from the two types. For a new reserve identify an ordered subset of its vertices with any equally large subset of the existing vertices. The routine `parts` in [supply.py](supply.py) removes duplicates under reordering the new points. Retain all induced edges and nonedges within each support. New edges joining points of different earlier supports are allowed. Discard a four-clique in the union. For each possible deletion test the old six-mark condition or the seven path patterns in §1. For the ten-endpoint cases require that both tips of each two-edge path lie in a common original reserve. As they are nonadjacent among the marks, they are nonadjacent in $G$. Of 10,370 placements, 27 are left. All 27 have the claimed intersections. In particular any one of the three supports is the symmetric difference of the other two, by inclusion-exclusion.

### 2.2. Consequences within a link

The following situations are impossible.

1. An independent $J$ of size at least five with $|J|+\#\{\text{high vertices in }J\}\ge7$.
2. An independent four-set with three high members including one of degree at least four.
3. An independent four-set with all members high.
4. Two different triples of high vertices sharing two members, each triple contained in some independent four-set.

For (1), if three high leaves are available, spend at most two deletions. Cover the marks of one reserve by at most two vertices, then apply the two-reserve argument of §2.1. Otherwise use every high member as a leaf and fill the remaining leaf positions arbitrarily from $J$. For each low leaf spend at most one deletion. Its reserve has order at most five. Unless it is a five-cycle it is bipartite, so one deletion suffices to leave marks covered by a single vertex. For a five-cycle any of five deletions leaves a four-vertex path. If all low leaves have this form, fix all but one preliminary choice. At most one of the five choices for the last reserve can be exceptional, since its four-set would have to be the symmetric difference of the other two. Thus one further deletion suffices by §2.1. In this second case the number $r$ of high leaves is at most two and the total cost is at most $4-r\le |J|-3$. Apply all deletions to all three reserves at the end.

For (2) drop a cover of the reserve at the leaf of degree at least four, which has at most three points and needs at most one deletion. Use the other two high leaves as before. In (3) all triples would have to be exceptional. With two fixed supports the two others would be equal, contradicting the intersection size two in a different triple. For (4), again the two remaining leaves must have identical supports. These contain an edge. If the remaining leaves are adjacent they form a four-clique with that edge. If they are nonadjacent all four vertices are independent, contrary to (3).

## 3. Incidence equality and the last five links

Generate all possible $L$ of orders eight through thirteen with minimum degree two subject to §2.2. The routine `succeeds` lists independent sets recursively and stores the third vertex of each high triple under each of its pairs. A vertex of degree at least seven gives (1) at once. These rejection tests are preserved on enlarging an induced graph. Independent sets persist, and if a fourth member becomes high we can use (3). Thus we may prune at every order, even before the minimum degree reaches two.

The generator `possible_links` attaches a minimum-degree vertex. For a graph with minimum degree at least $r$ generate parents with minimum degree at least $\max(0,r-1)$. Try each new degree from $r$ through one plus the minimum degree of the parent. Include every old vertex of lower degree in the new neighbourhood and try all ways of completing it to an independent set of this size. Reduce up to relabelling. The counts are as follows.

| $h$ | Remaining $L$ | Maximum edges | $2e(L)=3h$ | Tight with failed states |
|---|---:|---:|---:|---:|
| 8 | 61 | 12 | 8 | 2 |
| 9 | 164 | 13 | 0 | 0 |
| 10 | 241 | 15 | 3 | 3 |
| 11 | 136 | 15 | 0 | 0 |
| 12 | 49 | 16 | 0 | 0 |
| 13 | 14 | 15 | 0 | 0 |

For every nonisolated vertex $v$ we have $2e(F[T])\le2e(L)\le3h$. The triangle-edge incidence matrix of $F$ has full column rank over the reals by [LOCAL §4](../threshold/LOCAL.md). To recall the reason, in a nonzero null vector colour by the sign on its support. Every triangle touching the support gets both colours. Use minimality to colour the edges outside the support. All edges lie in triangles and every triangle is maximal, so this gives a certificate. Hence there are at least as many triangles as edges. Summing $2e(F[T])-3h$ over vertices gives six times the difference between these counts. There must be equality at every vertex.

In particular $F[T]=L$ at **every** nonisolated vertex. Each such link admits a failed state by minimality. Only the five graphs in the last column remain. Two further checks exploit simultaneous equality.

* In each of the five possible links at a leaf $i$, take any position of $v$ with exactly two neighbours in this link. Among the remaining positions other than $v$ and its two neighbours one can choose five inducing at most three edges or a four-cycle and an isolate. The function `good_five` tries all five-sets at all 17 such positions.
* Each of the three order-ten links contains an independent four-set with at least two vertices of degree at least four, by `has_four`.

Suppose $h=10$ at a centre $v$. Use that four-set as $J$ and take two of its vertices of degree at least four as leaves. Drop a one-vertex cover of the first reserve if needed. The second has at most two marks on at most three points. Take a third leaf $i$ in $J$. If $c_i\ge3$ then any reserve has at most four vertices. If $c_i=2$ the two common neighbours in $F$ account for all common neighbours in $G$. Apply `good_five` in the link **at $i$**. The resulting points are exterior, their spokes nonbare and their induced graph in $G$ is exactly the one tested by simultaneous equality. Thus either way this reserve has at most three marks or has just a four-cycle among at most five vertices. The two remaining reserves have no triangle in their union, at most six edges and at most eight endpoints. Six edges would include a four-cycle and so cannot form a six-cycle. The single deletion therefore suffices, contradicting §2.

Only the two links of order eight remain. Apply the transfer of [LOCAL §2](../threshold/LOCAL.md) from scratch to their failed states. It requires only minimality and a list covering the actual links. The counts of links and states are
$$
 (2,126),\qquad (1,78),\qquad (1,12),\qquad (0,0).
$$
Every realized state must persist. This contradiction proves the theorem.

## 4. Reproduction and scope

Use Python 3.10+ with its standard library. The tested version is CPython 3.13. From this directory run

~~~text
python3 -I -S -B ../threshold/links13.py
python3 -I -S -B pairs70.py
python3 -I -S -B leaves70.py
python3 -I -S -B ../level14/order73.py
~~~

The optional checks [audit/venn70.py](audit/venn70.py) and [audit/links70.py](audit/links70.py) use different enumerations. The former fixes the seven Venn regions and uses all 15 labelled choices on four vertices per support. It gets 79,262 compatible placements and 152 exceptions of the same form. The latter attaches a maximum-degree vertex, tests isomorphism by explicit bijections and recomputes the final transfer by trying all spoke sets and common-neighbour permutations. Run both with Python without optimization so assertions are active.

The first program in the main list supplies the earlier local calculation. The next two generate all marked and link cases needed here from source. They use functions in `marks.py` and `supply.py`. The solver for the general five-clique-free case is unnecessary for this proof. The last program checks the example used in the numerical corollary. The proof uses the published Ramsey inputs of [PAIR](PAIR.md). This is a computer-assisted argument, with no claim of formal verification or external refereeing.
