# Triangle-free certificates from order 73 at free number thirteen

**elcontemplador · 26 December 2026 · Research note on [Erdős #151](https://erdosproblemaday.com/problem/151)**

For a finite simple graph $G$, call a vertex set **free** if it contains no inclusion-maximal clique of order at least two in $G$. Write $\beta(G)$ for the maximum size of a free set, $\tau(G)=|V(G)|-\beta(G)$ for the corresponding clique-transversal number and $H(n)$ for the least independence number among triangle-free graphs on $n$ vertices. A **certificate** is a triangle-free spanning subgraph of $G$ containing an edge of every nontrivial maximal clique of $G$.

**Theorem.** Every graph on $n\ge73$ vertices with $\beta(G)\le13$ has a certificate.

**Corollary.** For $n\ge73$,
$$
\beta(G)\ge\min\{H(n),14\}.
$$
In particular $\tau(G)\le73-H(73)$ for every graph on 73 vertices.

Indeed an independent set in a certificate is free, and for $\beta(G)\ge14$ the first inequality is automatic. To specialize to 73, we use [Kolodyazhny’s graph](https://www.ramseygraphs.org/graph/3-15-73-1) proving $R(3,15)\ge74$. The small [standalone checker](order73.py) reads its original graph6 data, checks the absence of triangles and directly counts 246,029 independent sets of size fourteen and none of size fifteen. This gives $H(73)\le14$. The proof does not assume $H(73)=14$.

The [previous result](../threshold/THIRTEEN.md) covers $n<R(3,14)$, in particular through 66. A gap for the all-order bound at level fourteen remains for $R(3,14)\le n<73$, if that interval is nonempty. The full problem stays open.

## Method and precedents

We use [HOST](../threshold/HOST.md) for the reduction to a five-clique-free graph and the [local theorem](../threshold/LOCAL.md) for the existence of a dense link in a minimal obstruction. The latter is the only computer-assisted lemma needed here. See its [two implementations and checks](../threshold/CHECKS.md). We then exclude that link by a neighbourhood count and simultaneous replacements. In particular nine independent choices between ends of bare edges can force too many vertices to see a fixed set of four.

The earlier [pivot](../threshold/PIVOT.md) and [exchange](../threshold/EXCHANGE.md) arguments grew out of Exten298's work. The source trail for these and the clique-trace reduction is in [CREDIT](../threshold/CREDIT.md). The [general gap theorem of 21ybv](https://github.com/21ybv/erdos-clique-transversals/blob/50f9ec5c3e6e93190800a8d1a999897003d31e40/proofs/151/MAIN_THEOREM.md) gives a sufficient order of $50+3\cdot14-17=75$ with the upper bound $R(3,11)\le50$. [Carlos Ibáñez Sánchez](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md) obtains the desired clique-transversal bound from 71 in the $K_4$-free case, including the same numerical application of Kolodyazhny's example. Our theorem permits four-cliques. No priority claim is needed for the argument.

## 1. Host and core

Suppose there is a counterexample of order $n\ge73$. Take one $G$ minimizing triangles and then maximizing bare edges, those on no triangle. As in HOST it has diameter at most two, permits no proper safe deletion and has maximum degree at most thirteen. At each vertex $s$, the nonbare degree $j(s)$ is zero or at least five. Call $s$ pure in the former case. Put $\delta(s)=13-d_G(s)$.

There is no five-clique. Indeed the preceding note and [Angeltveit's upper bound](https://arxiv.org/abs/2401.00392) $R(3,10)\le41$ give the following bounds on the order with free number at most $b$ for $0\le b\le9$,
$$
U_b=0,2,5,8,13,17,22,27,35,40 .
$$
For a maximal clique of size $5\le q\le14$, put $a=14-q$. The trace count in HOST applies with $U_a$, since the residual graph at each anchor has free number at most $a$. For $q\ge6$ the order bound $U_a+(q-1)a-q+2$ is at most 71. At $q=5$ use the sharper count in HOST, under “Five anchors”. Its argument that the shared trace excess is at least ten uses only the absence of a proper safe deletion. We obtain $n\le5+40+4\cdot9-10=71$.

Choose a subgraph $F$ of $G$ with as few edges as possible without a certificate for its own maximal cliques. Discard its isolates. As in LOCAL every proper edge deletion allows a colouring satisfying all surviving original clauses. In fact each edge belongs to at least two distinct maximal cliques. Otherwise delete it and restore it blue if its only positive clause already has a red edge. If it does not, restore it red since every triangle through it lies in that one clique and the other edges there are blue. Thus each edge has two **nonadjacent** common neighbours. By the single-link test of LOCAL (the first five rows, independent of all other links) $\delta_{\min}(F)\ge8$, and by the local theorem some vertex $v$ of degree $h\ge9$ in $F$ has $e\ge14$ edges in its $F$-link.

## 2. Accounting

Write $S=N_G(v)$, $d=|S|$, $T=N_F(v)$ and $P=S\setminus T$. Call $T$ the core pivots and $P$ the extras. For an outsider $x\notin S\cup\{v\}$ write $k(x)$ for its number of contacts in $S$, with bare edges counted twice. Define
$$
B=\sum_{p\in P}(2\delta(p)+j(p)),\qquad
E=\sum_x(k(x)-4)_+,\qquad r=14-d.
$$
The contribution through $s\in S$ to $\sum_x k(x)$ is
$$
24-d_{G[S]}(s)-2\delta(s)-j(s)+[sv\text{ is nonbare}].
$$
The core pays at least $7h$ from $j$ less the indicators, and at least $2e$ internal incidences. At each extra having the indicator one, use an internal incidence to cover it.

As in PIVOT, distribute charges from the deficits $(4-k(x))_+$ among $S$. Write $L_s$ for the load at $s$ and $H$ for the **unallocated** total (distinct from the function $H(n)$). Consequently
$$
2e+7h+B+E+\sum_{s\in S}(2r-L_s)
\le 2d(28-d)-4(n-1)+H. \tag{1}
$$
In particular $2e+7h\ge91$. At $d=9,10,11,12,13$ the right side before $H$ is bounded above respectively by $54,72,86,96,102$.

Here are the charging details. The compatible outsiders $W$ are those for which $S+x$ is free. Their contacts are nonbare, and every outsider has a contact by diameter two. An independent subset of $W$ joins $S$, so $\alpha(G[W])\le13-d$. Write $N=|W|$ and $W_i=\{x\in W:k(x)=i\}$, $w_i=|W_i|$.

For incompatible outsiders of positive deficit use PIVOT §2 throughout.

* A bare contact is unique among bare contacts and there is at most one other contact. Assign two or one strong units at the bare contact respectively. Call an outsider having only the bare contact **exact**.
* Two ordinary (nonbare) contacts are adjacent. Assign one strong unit to each.
* For three ordinary contacts the graph on them has an edge. Assign one strong unit at the centre of a path or at any vertex of a triangle. In the single-edge case assign half a weak unit at each end of that edge.

Compatible outsiders are charged only when specified. The options we use are two strong units at the sole contact for $W_1$, a weak half at each contact for $W_2$, a weak third at each for $W_3$. The first two options each leave one unit unallocated per vertex.

At $s$ each participant (positively charged outsider) can join $S-s$. A strong participant either has a bare edge to $s$ or all its retained contacts see $s$. Thus the strong participants, together with any independent subset of the weak participants, join $S-s$. Indeed a clique involving several participants cannot be maximal if it contains a strong one. Either its bare spoke forbids such adjacency, or the clique extends to $s$. Let $a$ be the number of strong participants at $s$. Then $a\le r$.

For half-unit participants, each has at most one retained contact missing $s$, and such a contact is nonadjacent to all its other retained contacts. Group the half-unit participants by this exceptional contact, using singleton groups where there is none. A free subset of the disjoint union of the induced graphs on the groups joins $S-s$ with all strong participants. A blocking clique with several such participants would need the common exceptional contact and could have no other retained contact, forcing a whole nontrivial maximal clique in one group. Thus for $r-a=0,1,2,3,4$ the number of half-unit participants is at most $0,2,5,8,13$ respectively. All weak participants together number at most twelve since $v$ uses a neighbour of $s$. They also number at most three for $r-a=1$ and eight for $r-a=2$, by independence in a four-clique-free link and $R(3,4)=9$.

We record a further use of grouping. At any $y\in W$ group the vertices of $N_G(y)\cap W_1$ by their sole contact in $S$. Free subsets of the separate induced graphs together join $S$. A clique entirely among these outsiders extends by $y$. One meeting $S$ and these outsiders must use a single contact $s$. Since the contact is nonbare, a blocking clique must use a nontrivial maximal clique from that group. Hence the sum of the free numbers of the groups is at most $13-d$. Each group has size at most $r$ since all of $W_1$ at a common contact can be charged there as strong participants. When $r\le4$ a group has size at most twice its free number, by $U_1=2$. Thus
$$
|N_G(y)\cap W_1|\le2(13-d)\qquad (d\ge10). \tag{2}
$$

## 3. Restrictions on compatible outsiders

For $d=9,10,11$ use only the charges $W_1,W_2$. Then $H\le N$. With $a$ strong and $u$ half-unit participants we have $L_s\le2a+u/2$ and $u\le6(2r-L_s)$ by the bounds $0,2,5,8,12,12$ for $r-a=0,\ldots,5$. Full load always needs $r$ participants of two units, exact or with sole nonbare contact in $S$. Nonfull load loses at least one unit. The possible deficits give
$$
B+E+\sum(2r-L_s)\le N-b,\qquad
b=37,19,5\quad(d=9,10,11).
$$
So at least $d+b-N$ pivots have full load. There are at most $39,26,13$ compatible vertices respectively. Indeed a five-clique-free graph of independence number at most two has at most thirteen vertices by $R(3,5)=14$. In $W$ each vertex has at most twelve neighbours there and its nonneighbours have independence number smaller by at least one, giving the other two bounds successively.

**Excluding a sole contact.** Suppose $X\subset W$ and $S$ accepts no three members of $X$ together. If $|X|\ge12$, then $X$ avoids $W_1$. Indeed the nonneighbours of any $y$ in $X$, other than $y$, form a clique of size at most four. The neighbours are four-clique-free with independence number at most two, so at most eight. Each vertex thus has at least seven neighbours and at least three nonneighbours. Every edge in $X$ is nonbare since the other neighbours at one end could not all miss the other. If $x\in X$ has sole contact $s$, take $y$ missing $x$. For each other nonneighbour $z$ of $y$, $S+x+z$ must fail to be free or $y$ can join. Thus $sxz$ must be a maximal triangle. Two choices of $z$ would extend this triangle since the nonneighbours of $y$ form a clique. This proves the assertion.

If $N\ge12+13(11-d)$, a member $x\in W_1$ can be kept while removing $11-d$ successive closed neighbourhoods inside $W$. At each step choose another vertex missing $x$, possible as $x$ has at most twelve neighbours there. The chosen vertices are independent and miss all survivors. The survivors then form an $X$ as above by the free number bound. Hence in this range $w_1=0$.

**Full pivots.** If $a'$ exact outsiders are present at $s$, then on deleting from $W$ all their bare neighbours, at most $a'(13-d)$ vertices, the remainder has independence number at most $r-a'$. Indeed an independent set there joins $S-s$ together with the $a'$ exact outsiders, which are independent with no retained contacts.

There is a refinement for $d=11$ when the three participants at a full pivot include at most one from $W_1$. The participants are independent with no retained contacts. Each remaining member of $W$ needs a bare edge to one of the three. At most one can have any given participant as its sole such neighbour. Two with the same sole bare neighbour are nonadjacent and could join together in its place. Each of the three has at most two bare neighbours in $W$. Hence for $M$ remaining members we have $2M-3\le6$, or $M\le4$.

### Three small degrees

* For $d=11$ we have $5\le N\le13$ and at least $16-N$ full pivots. A full pivot with three exact outsiders is impossible by the refinement. Thus $w_1\ge16-N$, in particular $N\ge8$, so the refinement rules out even two exact outsiders at a full pivot. Hence $w_1\ge2(16-N)$, implying $N\ge11$. Since $w_1>0$, the sole-contact exclusion forces $N=11$. This contradicts $4N\ge w_1(N-5)$ from (2).
* For $d=10$ we have $19\le N\le26$ and at least $29-N$ full pivots. Three exact outsiders would leave at least ten vertices of independence number at most one, impossible. So $w_1\ge2(29-N)$ and $N\ge20$. Two exact outsiders now leave at least fourteen vertices of independence number at most two, impossible. Hence $w_1\ge3(29-N)>0$, so $N\le24$ by the sole-contact exclusion. The inequality $6N\ge w_1(N-14)$ from (2) fails throughout $20\le N\le24$.
* For $d=9$, $37\le N\le39$ with at least seven full pivots. A full pivot cannot have five exact outsiders, which would cover at most twenty vertices by bare contacts. Hence $w_1>0$ and $N\le37$. At $N=37$ there is no slack in (1). All loads are full and $H=N$. In particular no $W_2$ vertex can occur, as it would supply half-units. To exclude $W_3$, also charge the thirds from §2. For $r-a=1,2,3$ the weak load is at most $3/2,4,8/2+4/3$ respectively, and for $r-a\ge4$ it is at most six. Thus every load remains at most $2r$. Then $H=w_1+w_2$ and $w_1=37$. Each member has at least ten neighbours within $W$, as nonneighbours have independence number at most three and hence number at most 26. Grouping by sole contact as in §2, the sum of the group free numbers at any vertex is at most four. Each group has size at most five, hence at most $5/2$ times its free number with equality only at size five. Thus all nonempty groups at each vertex have size five. Since the total number with a common sole contact is at most five and every member has neighbours, $W$ is partitioned into groups of five, impossible.

This leaves degrees twelve and thirteen. Their budgets in (1) after paying $2e+7h\ge91$ are respectively $5+H$ and $11$.

## 4. A witness observation

A witness for two pivots is an outsider with bare edges to both. Call it light if $k\le5$, heavy otherwise. For any pure extra $p$ of degree thirteen, $N_G(p)$ is an independent thirteen-set. Each vertex outside it needs a bare neighbour in it, since otherwise it could join the set. Two vertices with the same sole bare neighbour are nonadjacent, so they could replace that neighbour together. Hence there is at most one with each such sole neighbour.

No other pivot sees $p$, since $pv$ is bare. Every core pivot $s$ needs a witness with $p$, since the edge $sv$ is nonbare. Among the other pure extras at most one lacks a witness with $p$, since two would have the same sole bare neighbour $v$ in $N_G(p)$. A pure extra of degree twelve has witnesses to all but at most three core pivots. Indeed two nonadjacent exceptions could join its neighbourhood together. The exceptions therefore form a clique in the four-clique-free link of $v$.

### A switch lemma

Suppose a fixed set $D$ of four vertices and nine disjoint bare edges avoiding it have the property that $D$ together with any choice of one end of each edge is free. Put $Y$ equal to the vertices outside these 22. Each member of $Y$ must have a neighbour in $D$. Otherwise choose the end missing it on each edge (the edge is bare), obtaining a free fourteen-set on addition. Hence
$$
51\le |Y|\le\sum_{x\in D}|N_G(x)\cap Y|\le52.
$$
In particular two losses are impossible, counting repeated neighbours in $Y$ only once. The same argument for ten edges and three fixed vertices is impossible even without the two losses.

For any pure pivot $p$, call a pivot $s\ne p$ switchable if it has a light witness with $p$. One can replace $s$ by that witness whenever $p$ is removed. All such witnesses are independent, their other retained contacts number at most one each and are nonbare, and they miss all participants at $p$ (which have a bare contact there). Thus after replacing $p$ by $r$ participants at $p$ one can independently switch any of these pivots. If there are nine switchable pivots, take nine. In degree twelve the four fixed vertices are the two participants, sharing neighbour $p$, and two original pivots sharing $v$. In degree thirteen there are three original pivots sharing $v$ and a participant. Both violate the switch lemma.

## 5. Degree twelve

Here $W$ is a clique of size at most four. If $N\ge3$ each member has cost at least two. Otherwise a member $x$ with sole contact $s$ needs a maximal triangle with $s$ and every other member, since $S$ accepts no pair and every pair already lies on a triangle. Two other members would extend such a triangle.

Full load four requires a pair of strong participants giving two units each, and other loads are at most three. With only incompatible charges, $H\le8$ by the clique argument above. Let $f$ count pivots having two exact outsiders. If $N\ge3$ each compatible vertex has at least two contacts and charging the $W_2$ option gives $H\le N\le4$. Hence at least $12-5-4=3$ pivots have full load and are counted by $f$. Every compatible vertex needs a bare neighbour in each such pair and two cannot share one. This rules out $N\ge3$.

Use now both $W_1,W_2$ charges, so $H\le N\le2$. If $N>0$, $f\le8$, by the eight available bare edges of each compatible vertex. At most nine pivots can have full load. Indeed each beyond the $f$ needs a member of $W_1$, and with two distinct sole contacts $xy$ must be bare for $W=\{x,y\}$, giving $f\le7$. Thus for $N>0$ the load losses sum to at least three. As
$$
B+E+\sum(4-L_s)+7(h-9)\le5+N,\tag{3}
$$
we must have $h=9$ also when $N=0$.

Call an extra ready when it is pure of degree thirteen and has two participants. A nonready extra costs at least two in $B$ and losses together. First suppose some extra $p$ is ready. It has at most eight switchable pivots. If another extra were nonpure, (3) and the minimum three losses when $N>0$ would force $N=0,E=0$. All nine core pivots would be switchable, impossible. Thus all three extras are pure.

We claim each ready $p$ has at least two heavy witnesses, counted as distinct outsiders. Let $J$ consist of all other pivots not switchable at $p$. We have $|J|\ge3$. The only possible bare contacts of $J$ in the independent thirteen-set $N_G(p)$ are $v$ for the other extras and heavy witnesses. If at most one such heavy witness is present, at most one core pivot is in $J$, since none sees $v$ by a bare edge and two cannot have the same sole bare neighbour in $N_G(p)$. Then $J$ is independent, and could replace those at most two contacts, impossible.

So $E\ge4$. For $N=0$ this leaves at most one unit for all losses and $B$. For $N>0$ we must have $N=2$, $B=0$, exactly three unit losses and $E=4$. Thus all extras are ready, and in both cases $E\le5$. There are at most two heavy outsiders, each with $k\le7$. Both must have bare contacts to all three extras and hence no other bare contacts. All nine core pivots are consequently switchable at every extra, a contradiction.

It remains to consider the case without any ready extra. Then $N>0$, and six of the $5+N$ units are used at the extras. In particular all extras are pure, $E\le1$, and at most one core pivot has nonfull load. At least two extras are of degree thirteen with one exact participant each. To see this, there are at least three nonfull pivots. A nonfull pivot other than a degree-thirteen extra with load exactly two uses at least one unit beyond the six. Indeed an extra of lower degree spends at least two already in $B$, and a degree-thirteen extra has load at most two by the hypothesis here. A pure extra with load two from only one participant has an exact outsider.

All compatible vertices have sole contacts. Indeed they cannot see a pure pivot. At a core pivot $s$ seeing a compatible vertex $y$ with at least two contacts, full load is impossible. A pair of exact outsiders cannot block $y$, since both see $s$. If instead it has an exact outsider and a compatible sole-contact $x$ at $s$, then $x,y$ and the exact outsider join $S-s$, since all three see $s$ and only $y$ has a retained contact. Thus $y$ would force two nonfull core pivots.

Choose $x\in W_1$ and let $g$ count distinct sole contacts. Let $l$ count nonfull core pivots. Then $f\ge9-l-g$ and $l+E\le1$. The bare contacts of $x$ already include one member of each of the $f$ pairs and, for $g=2$, the other compatible vertex. Thus there are at most $8-f-(g-1)\le l$ further bare neighbours. Choose a degree-thirteen extra $p$ with a single exact participant $z$ such that $xz$ is not bare, possible by the two choices above.

Replace $p$ by $z,x$. This gives a free thirteen-set since $z$ has no retained contacts and $x$ is compatible. All nine core pivots and at least one other extra have light witnesses with $p$, by §4 and $E\le1$. Choose one for each. Discard those with a bare edge to $x$ and those with $k=5$, at most $l+E\le1$ total. Nine remain and can be switched independently. Their witnesses are mutually nonadjacent, have no retained contact after their switches, miss $z$ and have no bare edge to $x$. In the switch lemma the two fixed original pivots share $v$, and $x$ loses its sole contact in $S$ since all of $S$ except $p$ lies outside $Y$. This contradicts the lemma and finishes degree twelve.

The [degree-thirteen argument](DEGREE13.md) rules out the last possibility. This contradicts the existence of the vertex $v$ supplied by the local theorem and finishes the proof.
