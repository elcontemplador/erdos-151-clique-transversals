# A reduction to the four-clique-free case from order 53

## 1. Statement

A graph here is finite, simple and undirected. A **forbidden clique** is an inclusion-maximal clique of size at least two in the whole graph. Call a vertex set **free** if it contains no forbidden clique. Write $\beta(G)$ for the maximum size of a free set. The minimum size of a clique transversal is $|V(G)|-\beta(G)$.

**Reduction theorem.** Suppose $|V(G)|\ge 53$ and $\beta(G)\le 11$. Then $G$ has a spanning $K_4$-free subgraph in which every free set is free in $G$.

Our main application is the case at order 53 left by [the reduction of twinkevangelism](SOURCES.md). [21ybv](https://github.com/21ybv/erdos-clique-transversals/blob/50f9ec5c3e6e93190800a8d1a999897003d31e40/proofs/151/PROOF_upto60_simple.md) already gives a different proof of the numerical range. With the existing $K_4$-free results and Ramsey bounds this gives $\beta(G)\ge\min\{H(n),12\}$ for all graphs of order $n$, hence the conjectured inequality through order 60. See [the deduction](COROLLARY.md) for the precise dependencies. We do not decide $R(3,12)$ or the conjecture at arbitrary orders.

**Credit and reading guide.** The safe deletions, trace method, mixed edge count, neighbourhood charges and profile reduction in §§2–6 build directly on the work in [twinkevangelism/erdos-research](SOURCES.md). We include the details needed here, with a smaller finite check. The new steps proposed in §§7–9 are to coordinate deletions at different members of one four-clique, classify the inexpensive choices in their neighbourhoods, and exchange a shared vertex for two exclusive ones in several counts at once. For a short read, start with the three cases at the end of §6. All finite checks in this note use the Python standard library. The published Ramsey inputs are separate.

## 2. Preliminary facts

A free set in an induced subgraph stays free in its host. The open neighbourhood $N(v)$ is free, so $\Delta(G)\le\beta(G)$. A deletion is **safe** if every old forbidden clique contains a new one. Safety composes and cannot increase $\beta$. A forbidden clique whose edges survive a deletion stays maximal.

We recall two elementary facts about edge colourings. If red and blue can be assigned so that no triangle is monochromatic, retain all edges in no triangle and all triangle edges of the less frequent colour on triangle edges. The retained graph is triangle-free. It meets every old forbidden clique in an edge, so its independent sets are free.

In a subgraph minimal in edges with no such colouring, write $m$ for the number of edges and $t$ for the number of triangles. Then $t\ge m$. Indeed the real triangle versus edge incidence matrix has trivial kernel. For a nonzero vector in the kernel colour its nonzero coordinates by sign. Each triangle meeting them has both signs. Colour the remaining proper edge subset by minimality. In particular any graph with each edge in at most two triangles admits the colouring.

**Small thresholds.** Every graph on at least $T_j$ vertices has a free $j$-set, where
$$
(T_1,\ldots,T_8)=(1,3,6,9,14,18,23,28).
$$
Induct from $T_1=1$, using the [classical triangle-free Ramsey upper bounds](SOURCES.md) for the remaining entries. If $\beta\le b$ at order $n=T_{b+1}$ and $vw$ has $c$ common neighbours, delete $v$ and $N(v)\setminus N(w)$. Any free set on the remainder accepts $v$, since a clique using $v$ would extend to the absent $w$. Thus $n-1-d(v)+c<T_b$. This gives $c\le T_b+b-n\le2$. The colouring argument and the Ramsey bound give the contradiction. Put $U_b=T_{b+1}-1$ for $0\le b\le7$.

**An extra fact for $K_4$-free graphs.** In an edge-minimal uncolourable $K_4$-free graph every nonisolated vertex has degree at least eight. Here is a proof of the small-link extension used in the literature. Colour the graph without a vertex of positive degree at most seven. Its link, the graph on its neighbours, is triangle-free. A bipartite link allows opposite spoke colours on its two parts. A link with an odd cycle but no pentagon must be a chordless seven-cycle. Alternate the spoke colours except at one edge, giving both ends there the colour opposite to that edge.

Otherwise fix a five-cycle. Map the at most two other link vertices to cycle vertices so that adjacent vertices have adjacent images, fixing the cycle. Two cycle neighbours force their unique common neighbour as image. One cycle neighbour allows either of its neighbours as image. The only compatibility issue is when the two extra vertices are adjacent, in which case their cycle-neighbour sets are disjoint. Two forced images must then be adjacent. For one forced image the possible single neighbour of the other is reachable from it by a walk of length two. For two single neighbours use a walk of length three between the distinct neighbours. A vertex with no cycle neighbour can simply use a neighbour of the other image. At least three of the five classes are singletons, hence some consecutive two are. Alternate the colours of the classes except at this pair, using the colour opposite to its unique edge there. This extends the colouring in all cases.

## 3. A minimal graph and its traces

Take a spanning subgraph with fewest edges subject to every original forbidden clique containing one of its forbidden cliques. Continue to write $G$ for it. It has $\beta\le11$ and permits no proper safe deletion.

A pair $ij$ in a clique of size at least three must have a **blocking clique**, a forbidden clique containing $i,j$ for which both faces obtained by dropping one of $i,j$ separately have outside extensions. Otherwise deleting $ij$ makes at least one such face maximal in each destroyed clique. In particular a blocking triangle needs both other edges in further triangles.

Fix a forbidden clique $Q$ of size $q\ge4$. For each vertex $u$ outside it let $T_u=N(u)\cap Q$ be its trace. Write $Z$ for the vertices with empty trace, $z=|Z|$, and $B_i=N(i)\setminus Q$ for each $i\in Q$. Let
$$
W=\sum_{u\notin Q} (|T_u|-1)_+ .
$$
For each $i$ the $q-1$ sets $B_i\cap B_j$ for $j\ne i$ are distinct. If two agree, the corresponding $j,k$ are adjacent twins in the link of $i$. Deleting $ij$ is safe. Every destroyed maximal clique contains $k$, and dropping $j$ leaves a maximal clique since a putative new extender adjacent to $i,k$ also saw $j$ before the deletion.

It follows that $W\ge2q-2$. If some trace contains a triple, keep that triple and successively remove all other members of $Q$, restricting only the original exterior traces. Each removal from four or more members loses at least two units, since at least three distinct pair signatures at the removed member require two shared exterior vertices. At the final triple one trace contributes two and at least two others meet the triple in exactly two points to distinguish the three pairs. If there are no traces of size three or more then every pair needs a trace containing it, or it is safely deletable. Here $\binom q2\ge2q-2$.

With $a=11-q+1$ we have $0\le a$ and $|B_i|\le a$. Any free set in $G[Z\cup B_i]$ accepts $Q\setminus\{i\}$, since any clique using a new vertex avoids $Z$ and extends to $i$. Thus if $q\ge5$,
$$
n+W=q+z+\sum_i |B_i|\le q+U_a+(q-1)a .
$$
For $5\le q\le12$ this gives $n\le U_a+(q-1)a-q+2\le52$. Since $\Delta(G)\le11$ by the free open neighbourhoods, no clique has size thirteen or more. Hence $\omega(G)\le4$.

Suppose a four-clique remains. Call its members **anchors**, vertices in exactly one support $B_i$ **singletons**, and vertices in two or three supports **shared vertices**. Denote the number of triple traces by $t$. Write
$$
s_i=|B_i|=8-d_i,\quad D=\sum_i d_i,\quad
z=n-36+W+D\ge17+W+D,\quad r_i=z+s_i .
$$

At an anchor $i$, an independent set in its link meeting every maximal link clique, including isolated vertices, permits deletion of all other spokes. Every retained spoke becomes a maximal edge. The deletion is proper since the link contains a triangle. It follows that $B_i\setminus B_j$ spans an edge whenever $i\ne j$. Otherwise that difference together with $j$ is such an independent set. A maximal link clique missing $j$ must contain a nonneighbour of $j$ in the link.

## 4. Counting edges in a residual graph

The following version allows us to **discard some of $B_i$**, which will be important in §9. Take $B\subseteq B_i$. For each $j\ne i$ select an independent subset of the singletons at $j$ which have a neighbour in $B_j$ but no neighbour in $B_j\cap B$. Let $Y$ be their union, with no restriction between groups. Put $A=Z\cup Y$, $R=G[A\cup B]$, $r=|R|$.

**Lemma.** We have $\beta(R)\le8$, $r\le35$, and at orders $31\le r\le35$,
$$
e_G(A)+e_G(A,B)\ge f(r),\qquad
\begin{array}{c|rrrrr}
 r&31&32&33&34&35\\ \hline
 f(r)&95&104&118&129&140 .
\end{array}
$$
Here $e_G(A)$ counts internal edges, $e_G(A,B)$ counts crossings, and $f$ is the [published minimum](SOURCES.md) for a triangle-free graph with independence number at most eight. If $B=B_i$, then $r\le34$.

*Proof.* For a spanning subgraph of $R$ call its forbidden cliques meeting $A$ **hits**. Take $H$ with fewest edges subject to every hit of $R$ containing a hit of $H$. A vertex set avoiding all hits of $H$ can be enlarged by $Q\setminus\{i\}$ to give a free set in $G$. In fact a forbidden clique inside the original set would be maximal in $R$ and meet $A$, since $B$ extends to $i$. A clique using a new anchor misses $Z$. If it uses no selected singleton it extends to $i$. If it uses a selected singleton at $j$, the only possible anchor is $j$, there can be no second selected singleton by independence within that group, and no member of $B$ by the choice of the singleton. The spoke to $j$ extends by the required neighbour in $B_j$.

Thus a set avoiding the hits of $H$ has size at most eight. This gives $\beta(H),\Delta(H)\le8$. The same reasoning applies to $R$ itself. For any graph of order at least 31 and free number at most eight, the argument below gives a triangle-free graph on its vertices with independence number at most eight when the graph is $K_4$-free. We first verify this hypothesis for $H$.

Indeed any four-clique $C$ of $H$ meets $A$ because $B$ cannot contain a four-clique. The distinct-signature argument in §3 still works. For twins $j,k$ in a link, drop the twin $j$ chosen so that either $j\notin A$ or $k\in A$. Every destroyed hit then has a surviving maximal face meeting $A$. Preserving the hits of $H$ in this way preserves the required condition on the hits of $R$ by transitivity. With no triple trace, an uncovered pair in $C$ would allow a deletion leaving a maximal face meeting $A$ too. Thus $W(C)\ge6$ for traces in $H$. Applying the support count of §3 with $a=8-4+1=5$ gives $r+6\le4+17+3\cdot5=36$, impossible when $r\ge31$.

Now $H$ has the colouring in §2. If it did not, take a minimal uncolourable subgraph. Every active vertex has degree eight in both graphs. Let $v$ be one of them. Every vertex outside its closed $H$-neighbourhood must see one of its eight neighbours, or it could join the open neighbourhood. At most one may see just a given neighbour, since two could replace that neighbour, their possible mutual edge extending to it. There are therefore at least $2(r-9)-8$ crossings from the open neighbourhood to the exterior. Hence the link spans at most
$$
\big(8\cdot7-2(r-9)+8\big)/2=41-r\le10
$$
edges. But the minimal uncolourable subgraph has at least as many triangles as edges, so at least twelve edges on average per active link. This is impossible. The colouring gives independence at most eight in a triangle-free graph, so $r\le35$ by $R(3,9)=36$.

It remains to pay for internal edges of $B$. In $H$ a vertex in $B$ has at least $r-28$ neighbours in $A$. Otherwise remove it and those neighbours. The remaining graph on at least 28 vertices supplies a free eight-set. This set avoids all hits of $H$ and can take back the vertex, because every hit through it must meet $A$. Thus its degree in $B$ is at most $36-r$. At $r=31$ at most one vertex has degree five in $B$. Two such vertices have at most six neighbours in $A$ altogether, and deleting the two vertices and those neighbours leaves at least 23 vertices. A free seven-set could accept both, again avoiding all hits.

If $m$ internal edges of $B$ use $u$ vertices then $2m\le4u+1$, hence $m\le2u$. At each of these $u$ vertices its neighbours in $A$ span an edge in $H$. Otherwise delete its edges to $B$. Every lost hit contains a retained spoke to $A$, now a maximal edge. Also, each internal edge of $B$ belongs to some hit by minimality, hence to a triangle. Thus at least $m+2u$ edges lie in triangles. Keeping the less frequent colour on triangle edges drops at least $m$ edges. We obtain
$$
f(r)\le e(H)-m\le e_G(A)+e_G(A,B).
$$
At $r=35$ the last quantity is strictly below 140 if $B=B_i$, since $\Delta(R)\le8$ and $B_i$ spans an edge. This proves the lemma.

## 5. The degree budget

In particular $r_i\le34$, so $W+D-\min_i d_i\le9$. We have $6\le W\le9$, either $D\le3$ or all $d_i=1$, and $31\le r_i\le34$. Indeed $D-\min_i d_i\ge3\min_i d_i$, with equality only if all deficits are equal. Write
$$
e=e_G(Z),\quad x_i=e_G(Z,B_i),\quad X=\sum_i x_i,\quad
P=\sum_i f(r_i),\qquad 4e+X\ge P .
$$

Write $b_i$ for the singleton count at $i$, and $A_i$ for the number of these singletons **active** in the sense of having a neighbour in $B_i$. Put $h$ equal to the number of triple traces containing only anchors of positive deficit, and set $\ell=2$ for the sorted deficits $0111$, $\ell=4$ for $1111$, and $\ell=0$ otherwise. Count repeated crossings by
$$
C=\sum_{v\text{ shared}}(|T_v|-1)\,|N(v)\cap Z|.
$$
The inequality we need is
$$
4e+X+\sum_i(1+d_i)A_i
\le14z+2C+\sum_i(1+d_i)b_i+t+h+\ell . \tag{1}
$$

For the proof put $\delta=\sum_{w\in Z}(11-d_G(w))$. Then $2e+X+\delta=11z+C$. A vertex $w\in Z$ misses $i$ if it misses $B_i$. Call it an owner at $i$ if it sees exactly one vertex there. This ownership is eligible if the vertex is shared or an active singleton, in either case giving a spoke to $i$ that lies in a triangle.

At most $1+d_i$ vertices own the same vertex at $i$. They could replace it in $N(i)$, since their mutual cliques extend to it. Also a support with $d_i=0$ cannot be missed, as $w$ could join $N(i)$. For $d_i=1$ at most two vertices miss that support. Among three there is always a free pair since three mutually adjacent vertices form a triangle. Such a pair could join $N(i)$.

For fixed $w$, let $m$ be its number of misses and $k$ its number of eligible ownerships. Insert into $N(w)$ the missed anchors and one representative anchor for each distinct vertex it owns eligibly, stopping at three insertions. This is free. Any single such anchor has at most one neighbour in $N(w)$ and that spoke extends. No two chosen anchors have a common neighbour in $N(w)$, and a proper subset of $Q$ extends. Thus $11-d_G(w)$ covers the number of insertions.

Counting two units per insertion pays for $2m+k$ except for the following losses. Three eligible ownerships at a single vertex lose one unit. That vertex has triple trace, and the same loss can occur only once for this vertex if any incident anchor has zero deficit, or at most twice otherwise. The total is at most $t+h$. When truncated at three insertions we have $2m+k\le4+m$. A further loss is possible only for $m\ge3$. At $0111$ there are at most six misses in total and $m\le3$, giving at most two units of loss. At $1111$ there are at most eight misses and the loss per vertex is at most $m/2$. This gives $\ell$.

At each support, twice the misses plus all its owners count at least $2z-x_i$. The ineligible owners number at most $(1+d_i)(b_i-A_i)$. Summing gives
$$
2\delta\ge8z-X-\sum_i(1+d_i)(b_i-A_i)-t-h-\ell .
$$
Substitution proves (1).

### Excluding $z\ge26$

The distinct signatures give $b_i\le6-d_i$ and $\sum_i b_i=32-D-2W+t$. A pair vertex has at most eight neighbours in $Z$ by the residual degree bound. A triple vertex has at most six, since its three adjacent anchors must be distinguished by at least two further vertices of its link outside $Z$, or adjacent twins permit a deletion. Hence $C\le8W-4t$.

We can subtract another $u$ units from this bound for every $z$. The following table only needs this saving at $z=26$.

* For $t=0$ take $u=6$. On each anchor pair, if two pair vertices are adjacent, either one requires yet another neighbour outside $Z$ distinguishing the anchors in its link. Otherwise the pair needs a blocking triangle, whose third vertex has at least two distinct neighbours besides its anchors outside $Z$.
* For $t=1$ the three pairs through the omitted anchor need pair vertices. At least two more pair vertices inside the triple distinguish its three signatures. Hence $W\ge7$ and at least $10-W$ of the first three pairs have unique vertices, each needed for a blocking triangle. Take $u=10-W$.
* For $t\ge2$ take $u=0$.

Thus $6t+2u$ saves at least $12,12,10,8$ for $W=6,7,8,9$. The term $h$ is zero except possibly at $0111$. There $W=6$ and the three deficient anchors see at least $6+h$ shared incidences, since there are $12-t$ in all and the remaining anchor sees at most $6-t-h$. This absorbs $h$ in the bound $\sum d_i b_i+h\le15$.

At $z=27$ all deficits are one and $W=6$. Use $h\le t$ with zero saving. Consequently the following table bounds the right side of (1) by $14(z+W)+32-D+\sum d_i(6-d_i)+\ell$ less the stated saving. At fixed $z$ and deficits the bound is largest at the largest permitted $W$, displayed below. The case $z>27$ is impossible since $r_i\le34$.

| $z$ | max $W$ | sorted deficits | $P$ | upper |
|---:|---:|:---:|---:|---:|
|26|9|0000|516|514|
|26|8|0001|505|502|
|26|7|0002|491|488|
|26|7|0011|494|490|
|26|6|0003|482|474|
|26|6|0012|480|478|
|26|6|0111|483|482|
|27|6|1111|516|514|

Each line contradicts $4e+X\ge P$. We now have $z\le25$ and $W+D\le8$.

## 6. Reducing the shared traces

We give a small version of the overlapping-clique test in [the earlier work](SOURCES.md). It uses neither the identities of singletons nor the individual deficits. The code is [overlaps.py](overlaps.py). The complete finite rule is as follows.

1. List multisets of $p$ pair traces and $t$ triple traces, $6\le W=p+2t\le8$, up to renaming the four anchors. Enforce distinct signatures at each anchor. If a pair has no common exterior neighbour, the two opposite faces of $Q$ must have extensions, since $Q$ is then the only possible blocker.
2. For each such multiset try all assignments of edges between two shared vertices whose traces meet in at least two anchors. Vertices of identical triple trace cannot be adjacent, since that gives a five-clique. For an anchor pair $i,j$, every common neighbour is an anchor or one of the shared vertices just listed. All adjacencies among these common neighbours are determined.
3. For each four-clique $Q'$ through $i,j$ other than $Q$, let $S=Q'\cap Q$. Look up the current list in all labellings of $Q'$. Require a row whose traces meeting $S$ in at least two points agree **exactly**, with multiplicities, with those seen from $Q'$. These traces are determined since every exterior vertex in question sees two old anchors of $S$. Reject any five-clique on the pair. For each new member $v$ of $Q'$ bound its degree into the old $Z$ by eight less the minimum, over the matching rows, of the number of shared traces containing $v$ and touching $S$. Those vertices are outside the old $Z$ and additional to the three neighbours in $Q'$.
4. For each pair $i,j$, a possible blocking four-clique must have both its faces opposite $i,j$ extended, as seen in its row or a matching row. If there is no such possibility, require a common neighbour isolated among the common neighbours. This gives a candidate for a blocking triangle. If unique, it can have at most seven neighbours in $Z$ since both its spokes have further extensions by distinct vertices.
5. For $W=8$ necessarily $D=0$, $z=25$. From (1) we require $C+t\ge53$. To bound $C$ from above use the preceding upper bounds, the initial bounds eight and six, and the degree bounds in $G$ and $Z\cup B_i$ after counting known neighbours outside $Z$.
6. Delete a row only if every assignment fails. Repeat until stable. Actual rows of **all** four-cliques survive simultaneously by induction. Allowing different matching rows for different tests can only weaken the rejections.

There are 52 initial rows. The successive survivor counts are 48, 20, 6, 6. Five of the six have only pair traces among their shared traces. The sixth consists of one vertex per pair and a single triple vertex.

**Excluding the sixth row.** No four-clique can now block an edge, because it would need two extended faces. Thus every pair has a blocking triangle. Suppose $Q=abcd$ has the sixth row, with $x$ on $abc$. In $abcx$ the only triple vertex is $d$, so $x$ needs three further neighbours seeing exactly one of $abc$, one for each of the three pairs through $x$. Hence $x$ has at most five neighbours in $Z$. Each of the six pair vertices has at most seven. Now
$$
472\le4e+X\le350+2(42+10)+17+1=472.
$$
No singleton is active. Each pair vertex has exactly one additional neighbour through each of its two anchors, and $x$ has exactly three further neighbours outside $Z$. These must be the three pair vertices on $ad,bd,cd$, since a singleton seeing one of $abc$ and adjacent to $x$ would be active. Each of these three pair vertices therefore needs exactly one further neighbour through $d$. No singleton there is active, so the three would induce a one-regular graph, impossible.

**Only pair traces remain among shared traces.** For each anchor pair $ij$ choose a **port** $p_{ij}$ giving a blocking triangle. It is nonadjacent to all other vertices of trace $ij$. In $B_i$ let $h_i(v)$ be the degree of $v$ within that support. For the port $p=p_{ij}$, both $h_i(p)$ and $h_j(p)$ are positive and the two neighbour sets are disjoint. Thus
$$
s_p=9-h_i(p)-h_j(p)-|N(p)\cap Z|\ge0.
$$
For each additional pair vertex on $ij$ use the bound $8-\max(h_i(v),h_j(v))$ on its degree into $Z$ from the two residual graphs. Put
$$
K_i=2\sum_{p\ \mathrm{port\ at}\ i}(h_i(p)-1)
+\sum_{v\ \mathrm{additional\ pair\ vertex\ at}\ i}h_i(v).
$$
Consequently $2C\le16W-12-\sum K_i-2\sum_p s_p$. By (1), with $b_i\le5-d_i$,
$$
4e+X+\sum_i \big(K_i+(1+d_i)A_i\big)+2\sum_p s_p
\le 14(z+W)+20-D+\sum_i d_i(5-d_i). \tag{2}
$$

For each ordered pair $i,j$, let $y_{ij}$ be the largest size of an independent set of active singletons at $i$ missing $B_i\cap B_j$. Set $Y_i=\sum_{j\ne i}y_{ij}$, $k_j=\sum_{i\ne j}y_{ij}$. By §4 we can enlarge the residual at $j$ by $k_j$ vertices. It has at most 34 vertices and maximum degree at most eight, so
$$
e+x_j\ge f(r_j+k_j)-8k_j . \tag{3}
$$
The improvement over $f(r_j)$ is at least $3k_j$, except at $r_j=31$ where it is at least $3k_j-2$.

### Excluding $z=25$

Group the pair vertices at $i$ by their other anchor. Type $111$ means three groups of size one. Type $211$ has one doubled group. We use $K_i+A_i+3Y_i\ge6$ for $111$ and at least three for $211$. These local bounds are checked in [links.py](links.py) with the rule in §7. They also follow from the [prior link argument](SOURCES.md), which uses just one singleton per eligible target.

At $z=25$, (2) and (3) give the following bounds on the sum of those four costs. The upper bound is the right side of (2) less $P$, plus two per $r_j=31$. The lower bound adds the indicated local bounds, counting zero for other types.

| $W$ | deficits | pattern of repeated pairs | upper | lower |
|---:|:---:|:---|---:|---:|
|6|0000|none|−18|24|
|6|0001|none|−1|24|
|6|0002|none|11|24|
|6|0011|none|16|24|
|7|0000|one doubled|−4|18|
|7|0001|one doubled|13|18|
|8|0000|one tripled|10|12|
|8|0000|two incident doubles|10|12|
|8|0000|two disjoint doubles|10|12|

Thus every four-clique has one of the following forms.

* $z=23$, one vertex per pair, all anchors of degree eleven.
* $z=24$, one vertex per pair, at most one anchor of degree ten and the others of degree eleven.
* $z=24$, one doubled pair and one vertex on every other pair, all anchors of degree eleven.

In particular no two four-cliques share an edge. A shared triangle has already been excluded, and two vertices on the same pair cannot be adjacent when one of them is a port.

## 7. Deleting spokes at several anchors

Here is the local operation used to finish the proof. In $B_i$ ignore the inactive singletons, which are isolated there and whose spokes we always keep. Call a subset of the remaining vertices a **choice** if it is independent and hits every edge of $G[B_i]$ lying in no triangle of $G[B_i]$. We record just which pair vertices a choice contains.

**One anchor.** A choice cannot contain all pair vertices, or all except one entire group. If it did, keep its spokes and, for an omitted group, also the spoke to the corresponding partner. Delete the other spokes from $i$ apart from inactive singleton spokes. The retained neighbours are independent. Every lost maximal triangle through $i$ contains a retained spoke, now a maximal edge. Any lost four-clique through $i$ contains its opposite triangle, now maximal because no outside vertex sees a triple of that four-clique. This is a proper safe deletion. This argument works already for types $111$ and $211$ in the $z=25$ calculation, after excluding all triple traces. In those types the only triangles in the link touching the partners in $Q$ are the partner triangle itself.

**Several anchors.** Now take the final forms of §6. Mark some anchors, making a choice at each. Delete some edges inside $Q$, subject to three requirements.

1. The graph remaining on $Q$ is triangle-free and has an edge incident to a marked anchor.
2. Whenever a pair vertex on $ij$ is chosen at either end, delete $ij$.
3. For each deleted $ij$, every vertex on that pair is chosen at at least one of $i,j$.

At each marked $i$, retain the spokes to its choice and to its inactive singletons, deleting the rest of the edges from $i$ to $B_i$. Change no other edges.

**This is safe.** Every retained edge incident to a marked anchor is now maximal. Its surviving partners in $Q$ are independent, its retained exterior neighbours are independent, and rule 2 prevents edges between those sets. This covers $Q$. Any lost maximal triangle on two anchors either uses a deleted anchor pair covered by rule 3 or uses a surviving pair with a marked endpoint. A lost maximal triangle with just one anchor $i$ uses an edge of $B_i$ in no triangle there, so it too contains a retained spoke. Any other lost four-clique meets $Q$ just at a marked anchor. Its opposite face is unchanged and becomes maximal if missed by the choice, since that face had no other extension. Any lost clique uses a changed edge, hence a marked anchor or a deleted pair of anchors. A maximal edge could not be lost, since all deleted spokes to active or shared vertices extend. This proves safety, contradicting minimality whenever the three rules can be met.

Call a type $111$ anchor a **prism anchor** if its three ports form a triangle and it has no active singletons. Its link off its isolated vertices is a triangular prism. It can choose any one of its ports or none. There is at most one prism anchor in $Q$. Indeed, given two, delete the edges of a perfect matching of $Q$ pairing each of them with a different one of the other anchors. Mark the two prism anchors and let each choose its matched port. The remaining four-cycle meets the three rules.

## 8. The local calculation and the doubled pair

Use the doubled integer cost
$$
L_i=2(K_i+A_i)+9Y_i .
$$
Here are the additional local facts needed, proved by the small enumeration [links.py](links.py).

* For $111$, a prism anchor costs 12. Every other anchor costs at least 34. If such an anchor costs at most 40, either it has choices selecting just one port for at least **two different partners**, or its nonisolated support is a five-cycle on the three ports and two nonadjacent active singletons. In the five-cycle the two singletons have one common neighbouring port, and the other two ports are adjacent. Its cost is 34.
* For $211$ the cost is at least eight. For **any two** such links with costs at most 22 each and sum at most 30, there are choices, one per link, whose union covers the doubled group, identifying its port with its port and its second vertex with its second vertex.

**Enumeration rule.** Use three labelled ports, an optional fourth pair vertex in the first group, and $0\le A_i\le 8-(3+\text{number of extra vertices})$ active singletons. Enumerate every simple graph on these vertices, requiring positive degree for the ports and active singletons. The two vertices of a doubled group are nonadjacent. Reject any edge in two triangles of the support, since these give four-cliques sharing a triple with the anchor. Omitted inactive singletons make no difference. Permuting active singletons allows their neighbourhoods among the pair vertices to be sorted. All graphs on the active singletons are still tried. Compute $K_i$ from degrees, and $y_{ij}$ by checking all subsets of the active singletons missing the corresponding group. Before trying the edges between singletons, one may bound $y_{ij}$ below by one if the available set is nonempty. Only costs up to the claimed cutoffs need to be inspected. Enumerate choices by the definition in §7 and reject the impossible one-anchor patterns. No assumption on colours or on edges between different supports is used. Before any further symmetry reduction the sorted calculation gives 1 prism, 9 sets of adjacencies with two possible partners and 3 pentagons. It checks 35 doubled supports and 348 ordered pairs.

For $r_j=32$ the improvement in (3) is at least $9k_j/2$. For $r_j=31$ it is at least $(9k_j-7)/2$. Hence
$$
\sum_i L_i\le 2\left[14(z+W)+20-D+\sum_i d_i(5-d_i)-P\right]
 +7|\{j:r_j=31\}|.
$$

| $z$ | $W$ | deficits | upper bound |
|---:|---:|:---:|---:|
|24|6|0000|48|
|24|6|0001|79|
|24|7|0000|76|
|23|6|0000|120|

With no doubled pair the sum is at least $12+3\cdot34=114$, ruling out both first rows.

In the doubled case write $ab$ for that pair, $c,d$ for the other anchors. At least one of $c,d$ must be a prism anchor, since otherwise the cost is at least $2\cdot34+2\cdot8>76$. Take $d$ to be the prism anchor. Then $c$ costs at least 34, leaving at most 30 for $a,b$ together and at most 22 each. Make choices at $a,b$ covering both vertices on $ab$. Delete $ab$ and every pair from $a,b$ to $c,d$ selected via its pair vertex. Mark $a,b,d$.

* If any of the four pairs between $\{a,b\}$ and $\{c,d\}$ remains, delete $cd$ and let $d$ choose its port for $c$. The remaining graph on $Q$ is a nonempty subgraph of a four-cycle.
* If all four have gone, keep $cd$ and let $d$ choose nothing. The only remaining edge $cd$ has a marked endpoint.

Both cases satisfy the three rules of §7. This excludes the doubled pair.

## 9. Exchanging a port for two singletons

In the last row there must be exactly one prism anchor $v$, as $4\cdot34>120$. Each other anchor costs at most $120-12-2\cdot34=40$. If any such anchor $i$ could select just one port for either of two partners, it could pick a partner other than $v$. Delete that pair and the opposite pair, with $i$ and $v$ choosing the two matched ports as in §7. So each of the three other supports must have the five-cycle form.

All six ports now have degree two in each of their two supports. Thus $|N(p)\cap Z|=5-s_p$. The total $\sum_i(K_i+A_i)$ is $6+3\cdot8=30$. Inequality (2) reads
$$
4e+X+2\sum_p s_p\le396 . \tag{4}
$$

For each target $j$ start with $Z\cup B_j$. Each five-cycle anchor $i$ distinct from $j$ supplies one net extra vertex. If its port $p_{ij}$ sees just one of its two active singletons, add the other. If it sees both, remove $p_{ij}$ and add both. The latter is the **exchange**. It works because the two singletons are nonadjacent and now see none of the retained $B_i\cap B_j$. There is no condition between different sources by §4.

Write $m_j$ for the number of sources and $E_j$ for the set of exchanged ports at target $j$. At $j$ we have removed $|E_j|$ ports and added $m_j+|E_j|$ singletons. The order is $31+m_j$, with $m_v=3$ and the other three values two. Compared with $e+x_j$, the mixed edge count loses the crossings from the removed ports and gains at most eight edges per added vertex by the residual degree bound. An edge between two added vertices may be counted twice, which only increases this upper bound. Thus
$$
e+x_j\ \ge\ f(31+m_j)-8m_j-\sum_{p\in E_j}(3+s_p).
$$
Each five-cycle has exactly one port seeing both singletons. This gives exactly three exchanges over all targets, and a port is exchanged at most twice. Summing yields
$$
4e+X+2\sum_p s_p\ \ge\ (129-24)+3(118-16)-9=402,
$$
contradicting (4). This proves the reduction theorem.
