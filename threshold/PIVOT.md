# A local triangle bound in the host

Use [the host graph](HOST.md), a five-clique-free graph with $\beta\le12$, diameter at most two and $n\ge61$. The nonbare degree $j(s)$ is zero or at least five. Put $\delta(s)=12-d_G(s)$. A nonbare edge is one belonging to a triangle.

Let $F$ be any subgraph of minimum degree at least eight in which every edge is in at least two triangles. We prove that every vertex of core degree $h=d_F(v)\ge9$ has at most thirteen edges in the core link $F[N_F(v)]$. The proof develops Exten298's pivot argument for four-clique-free graphs, with changes for the additional cliques possible here. See [sources](CREDIT.md).

## 1. Accounting

Set $S=N_G(v)$, $d=|S|$, $T=N_F(v)$, $P=S\setminus T$ and $e=e(F[T])$. For $x$ outside $S\cup\{v\}$ write $k(x)$ for the number of neighbours of $x$ in $S$, counting bare edges twice. The sum of the contributions through $s\in S$ is obtained by adding its number of exterior edges and its number of exterior bare edges. Its individual contribution is
$$
22-d_{G[S]}(s)-2\delta(s)-j(s)+[vs\text{ is nonbare}].
$$
Every member of $T$ has $j(s)\ge8$ and a nonbare spoke to $v$. Each member of $P$ with a nonbare spoke pays its indicator by an internal incidence at that member, outside the count $2e$. Therefore
$$
2e+7h+\sum_{s\in P}(2\delta(s)+j(s))+E
\le22d-4(n-1-d)+\sum_x(4-k(x))_+,\qquad
E=\sum_x(k(x)-4)_+ .\tag{1}
$$

Assume $h\ge9$ and $e\ge14$, so $2e+7h\ge91$. We distribute the deficits $(4-k(x))_+$ among the pivots $s\in S$.

## 2. Pivots

Call $x$ compatible if $S+x$ is free. Let $W$ be the set of compatible outsiders. An independent subset of $W$ joins $S$, so $\alpha(G[W])\le12-d$. Every outsider has a contact in $S$ by diameter two. Compatible outsiders have only nonbare contacts there.

A charge to $s$ uses an outsider $x$ adjacent to $s$ that can join $S-s$. Call a participant strong if either its edge to the pivot is bare or every retained contact is adjacent to the pivot. We will label any remaining participants weak and may also use the weak label when it is sufficient. For incompatible outsiders of positive deficit use these rules.

* With a bare contact there is just one such contact, and at most one other contact. Assign the deficit of one or two to the bare contact. This is a strong participant. It cannot see another participant at the pivot.
* With two ordinary contacts they must be adjacent. Assign one strong unit to each.
* With three ordinary contacts the graph on them has at least one edge. For a path charge its middle vertex one strong unit, and for a triangle charge any one vertex one strong unit. For a single edge split one unit equally between its ends as weak charges.

These choices do allow $x$ to join $S-s$. For the three-contact path no edge remains, and for a triangle the retained pair with $x$ extends by $s$. For the single-edge case the third contact is isolated among the three. Ordinary here means nonbare.

For $d=9,10$ also charge the compatible vertices. Give two strong units at the only contact for $k=1$, half a weak unit at each contact for $k=2$, and a third of a weak unit at each contact for $k=3$. This leaves just one unit uncovered at each compatible vertex of cost one or two. Higher costs have no deficit. At $d=11,12$ we will only charge the incompatible vertices.

At any pivot all its participants lie in the free set $N_G(s)$. The strong participants and any independent subset of the weak ones join $S-s$ simultaneously. Indeed an obstruction involving several participants cannot use a strong one. Either its bare spoke forbids adjacency to any other participant, or all the retained old vertices in the obstruction see $s$, and the clique extends by $s$.

There is a useful stronger bound for the weak participants receiving a half-unit. Each has at most one retained contact $t$ missing $s$. If there is such a contact it is nonadjacent to any other retained contact of the participant. Group these half-unit participants by this exceptional contact $t$, assigning those without one to isolated singleton groups. Take the disjoint union of the graphs inside the groups. A free subset of this union can join $S-s$ together with all strong participants, ignoring any third-unit participants. Indeed a mixed obstruction with several of the chosen half-unit participants needs a retained vertex missing $s$, hence a common $t$, and cannot use any further retained vertex. The participant part must be a nontrivial maximal clique in its group, since it is maximal together with $t$. This proves the claim.

Write $a$ for the number of strong participants and $b=13-d$. We have $a\le b$. By [the small thresholds](HOST.md), for $b-a=0,1,2,3,4$ the number of half-unit participants is at most $0,2,5,8,13$ respectively. For all weak participants together the corresponding bounds from independence are $0,3,8,11,11$. The graph in $N_G(s)$ is four-clique-free, $R(4,3)=9$, and $v$ consumes a neighbour of $s$.

## 3. Degrees nine and ten

For $d=9,10$ the load $L_s$ at each pivot is at most $2b$. For $b-a=1,2$ use respectively three or eight weak participants each charged at most half. For $b-a\ge3$ use at most eleven. With $w$ the number of compatible outsiders of cost at most two, (1) gives
$$
91\le22d-4(60-d)+2bd+w-\sum_s(2b-L_s).
$$

For $d=9$ this requires $w\ge25$. Each member of $W$ sees at most eleven others in $W$ and its nonneighbours there have independence number at most two and clique number at most four, so number at most thirteen by $R(3,5)=14$. Thus $|W|\le25$. Equality forces an eleven-regular graph on 25 vertices, impossible.

For $d=10$ we need
$$
11+\sum_s(6-L_s)\le w\le |W|\le13,
$$
again by $R(3,5)=14$. At a pivot let $u$ count the half-unit participants. We claim $u\le10(6-L_s)$. To see this, for $a=0,1,2$ take the bounds $8,5,2$ on $u$ and $11,8,3$ on the total weak count. The respective loads are at most $5,11/2,16/3$ by giving the other weak participants at most one third each. At $a=3$ there are no weak participants. In particular load six requires three strong participants each contributing two.

The following restrictions use the full compatible set $W$. Write $M_y$ for the nonneighbours of $y$ in $W$ excluding $y$. This is a clique, so every member of $W$ has at least $|W|-5\ge6$ neighbours there. Every edge inside $W$ is nonbare. Otherwise the other five or more neighbours at one end would all be nonneighbours of the other end. Also $|M_y|\ge |W|-9$ since the neighbours in $W$ induce a four-clique-free graph of independence number at most two.

Suppose $x$ has cost one and sole contact $s$. For any $y\in M_x$ and any $z\in M_y-\{x\}$, the pair $x,z$ cannot join $S$ since then $y$ could join too. The pair is nonbare, and the sole possibility is that $xzs$ is a maximal triangle. Consequently $|M_y|\le2$. Two choices of $z$ would see each other and $s$, extending that triangle. If $|W|\ge12$ this is impossible, so all $w$ low-cost vertices have cost two. They supply $2w\ge22$ half-unit participations. Summing the upper bound on $u$ gives at most $10(w-11)\le20$, a contradiction.

Thus $|W|=w=11$ and all pivots have load six. All eleven compatible vertices have cost one. Every $M_y$ has size exactly two, and its two members have the same sole contact by the preceding argument. In the complement on $W$ each component is a cycle of length at least four. Some cycle has odd length, hence length at least five. Stepping by two shows all its vertices share a sole contact. They would be strong participants at the same pivot, exceeding three.

## 4. Degree eleven

Here charge only incompatible outsiders, with $b=2$. Full load four requires two **exact** outsiders, each with a single contact in $S$, a bare edge to the pivot. Every other pivot has load at most three. Indeed with one strong participant there are at most two half-units and with none there are at most five. Write $f$ for the number of full pivots and $C=\sum_{x\in W}(4-k(x))_+$. From (1),
$$
C\ge1+\sum_s(4-L_s)\ge1+11-f .
$$
The set $W$ is a clique of at most four. If it has at least three members, each has cost at least two. Otherwise a member with sole contact $s$ needs a maximal triangle with $s$ and every other member, since no pair from $W$ can join $S$ and every pair already belongs to a triangle. Two other members would extend such a triangle. Thus $C\le8$ and $f\ge4$.

Each compatible vertex must have a bare edge to an exact outsider in every full pair. The two exact outsiders are nonadjacent, have no retained contacts and can replace the pivot together. A compatible vertex could join them in the absence of such a bare edge. Adjacent compatible vertices cannot share a bare neighbour. Therefore $|W|\le2$. Each has a nonbare contact in $S$, hence at least five nonbare neighbours and at most seven bare neighbours. As $C>0$ this gives $f\le7$. Since $C\le6$, the only possibilities are $f=6,7$ and $C\ge5$. There are two compatible vertices $x,y$ and one, say $x$, has sole contact $s$.

At $s$ any two participants capable of simultaneous replacement could do so together with $x$, a contradiction. They all lie in $N_G(s)$ and $x$ has no retained contact. If a strong participant occurs it is alone. Otherwise there are at most two weak ones by the half-unit group argument with one available place. Hence $L_s\le2$. This rules out $f=6$, since the five nonfull pivots would all need load three.

For $f=7$ both compatible vertices already use seven bare edges, so $xy$ is nonbare. Preventing the pair from joining $S$ requires $y$ to see $s$. There is no strong participant at $s$, since it could then join $S-s$ with $x,y$. The strong-participant argument excludes a mixed obstruction using it, and $x$ has no retained contact. Thus $L_s\le1$, and the loss of at least three there plus one at each of three other nonfull pivots contradicts $C\le6$.

## 5. Degree twelve

There are no compatible outsiders. Here $b=1$ and each pivot receives at most two units. Unless it has an exact outsider its load is at most one, since a strong participant is alone and there are at most two half-unit participants. By (1), $h=9$ and
$$
\sum_{s\in P}(2\delta(s)+j(s))+\sum_{s\in S}(2-L_s)+E
\le 96-63-2e\le5 .
$$
The [exchange argument](EXCHANGE.md) excludes this case. This proves the local triangle bound.
