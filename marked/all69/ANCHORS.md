# Five-cliques in the order 69 argument

**elcontemplador · Research draft for [Erdős #151](https://erdosproblemaday.com/problem/151)**

A free set contains no inclusion-maximal clique of order at least two. Write $\beta$ for its maximum size. A certificate is a set of red edges meeting every such clique and containing no triangle. All graphs here are finite and simple.

Suppose $G$ has order 69, $\beta(G)\le13$ and no proper safe edge deletion. A deletion is safe if each old nontrivial maximal clique contains a new one. These hypotheses hold in a minimum-edge counterexample to the certificate assertion. This note proves the following reduction.

* There is no six-clique. Every five-clique has exactly one exterior common neighbour per pair, with no exterior vertex seeing three of its members.
* Every triangle-free red colouring off a five-clique extends across it, still with no red triangle, hitting every maximal clique that meets it. In particular every vertex used by an inclusion-minimal unsatisfiable family of maximal cliques lies in **no** five-clique.
* The ten-set selection rules needed in this proof still apply when every marked endpoint lies in no five-clique. Other vertices of the selection problem may belong to five-cliques.

Run [anchors.py](anchors.py) with Python 3.10+ and the standard library. The earlier lemmas used below have their own checks. References to [HOST](../../threshold/HOST.md), [ANCHORS70](../ANCHORS70.md) and the [star lemma](../ANCHORS.md#star-marks) refer to those arguments with the stated numerical parameters.

## 1. Traces and the residual graphs

Let $Q$ be a maximal clique of size $q\ge5$. Call its vertices anchors. Each exterior vertex $x$ has trace $T_x=N_G(x)\cap Q$ of size $f_x$. Write
$$
 Z=\{x:f_x=0\},\quad z=|Z|,\quad
 B_i=\{x:i\in T_x\},\quad b_i=|B_i|,\quad
 W=\sum_x(f_x-1)_+ .
$$
Here and below the trace variables range over vertices outside $Q$. A shared point has $f_x\ge2$ and a singleton has $f_x=1$. An open neighbourhood is free. Thus $\Delta(G)\le13$ and
$$
69+W=q+z+\sum_i b_i,\qquad b_i\le14-q,\qquad W\ge2q-2 .
$$
For the last inequality use [the signature count](../../threshold/HOST.md#small-thresholds-and-traces). Each $B_i$ spans an edge. Otherwise $\{j\}\cup (B_i\setminus B_j)$ for any other anchor $j$ is an independent transversal of all maximal cliques in the link of $i$. Retaining just these spokes would be safe.

Write $R_i=G[Z\cup B_i]$ and $n_i=z+b_i$. Any set there avoiding the nontrivial maximal cliques of $R_i$ that meet $Z$ accepts $Q-i$. Indeed any clique using one of these anchors or lying entirely within $B_i$ extends by $i$. In particular $\Delta(R_i)\le\beta(R_i)\le14-q$. Use the order bounds
$$
(U_0,\ldots,U_9)=(0,2,5,8,13,17,22,27,35,40)
$$
for graphs of free number at most the indicated index, from HOST and ANCHORS70 §2. For any $k$ members of $B_i$ their combined neighbourhood in $Z$ has size at least $n_i-k-U_{14-q-k}$. Delete those members and their neighbours in $Z$. A free set on the remainder can take back those members and $Q-i$.

For $f_x>0$ let $d_x=|N_G(x)\cap Z|$, and put
$$
e=e(G[Z]),\qquad D=\sum_{f_x>0}d_x,\qquad S_i=\sum_{x\in B_i}d_x,\qquad S=\sum_i S_i .
$$
In particular $2e+D\le13z$. Formula (H) of HOST gives order at most 64 if $q\ge7$.

We use the edge minima in [Goedgebeur and Radziszowski, Tables 4 and 5](https://arxiv.org/pdf/1210.5826#page=11). For a triangle-free graph with independence number at most eight we use 118, 129 and 140 edges at orders 33, 34 and 35. With independence number at most nine we use 151 and 161 edges at orders 39 and 40. Only the indicated lower bounds are needed.

### Counting the edges of a residual certificate

When $R_i$ has a certificate, thin it to a triangle-free graph $F_i$ inclusion-minimal for still hitting all the nontrivial maximal cliques of $R_i$ that meet $Z$. Then $\alpha(F_i)\le14-q$. Write $m_i=e(F_i)$. Following [ANCHORS70 §2](../ANCHORS70.md#2-a-charge-for-edges-inside-the-support), assign each edge of $F_i[B_i]$ to a vertex $v\in Z$ in a clique it alone hits. For this fixed $i$ let $c_v$ count the edges from $v$ to $B_i$ omitted by $F_i$ and $a_v$ the edges assigned at $v$. Both endpoints of an assigned edge occur among the omissions. Hence
$$
 a_v\le\lfloor c_v^2/4\rfloor,\quad
 E_i=e+S_i-m_i\ \ge\ \sum_{v\in Z}(c_v-a_v),\quad
 g_i=\sum_{v\in Z}(a_v-c_v)_+ .
$$
In particular $E_i\ge-g_i$. Any omitted edge in $Z$ increases $E_i$ by one as well.

### Six anchors

For $q=6$ the [residual price argument](../../threshold/HOST.md#the-residual-price) gives $n_i\le34$. Indeed at 35 a certificate with independence number at most eight needs 140 edges, the maximum permitted, yet some edge of $B_i$ could then be dropped. Since $W\ge10$ and $b_i\le8$, the only possibilities are

* $z=25$, every $b_i=8$, $W=10$,
* $z=26$, every $b_i=8$ with at most one exception of size seven, $W\le11$.

All residuals have certificates by [HOST, preliminary case](../../threshold/HOST.md#a-preliminary-case). The minimum degree of $F_i$ is at least $n_i-28\ge5$, by applying $R(3,8)=28$ to the nonneighbours of a vertex. Thus $c_v\le3$ and $g_i=0$. Each $d_x$ is between five and eight. Consequently
$$
\sum_i m_i\le6e+D+8W\le4e+13z+8W.
$$
At $z=25$ we have $e\le67$ by the 38 nonempty traces. This gives $6\cdot118\le673$. At $z=26$ the 37 nonempty traces give $e\le76$ and $5\cdot129+118\le730$. Both are impossible.

## 2. Five anchors and the finite lists

Now $q=5$. Use [the five-anchor argument](../../threshold/HOST.md#five-anchors) up to its lower bound $W\ge10$. The ten pair signatures $B_i\cap B_j$ are distinct and each anchor sees at least three shared points. These parts of that argument use only the absence of safe deletions. Since $n_i\le40$ and $b_i\le9$, the possibilities are

| $W$ | $z$ | Sizes of the five supports |
|---:|---:|---|
| 10 | 29 | 9, 9, 9, 9, 9 |
| 10 | 30 | 9, 9, 9, 9, 8 |
| 10 | 31 | 9, 9, 9, 9, 7 or 9, 9, 9, 8, 8 |
| 11 | 30 | 9, 9, 9, 9, 9 |
| 11 | 31 | 9, 9, 9, 9, 8 |
| 12 | 31 | 9, 9, 9, 9, 9 |

One obtains the table from $z+\sum b_i=64+W$, with $b_i\le\min(9,40-z)$. A shared trace is encoded by a mask of length five. The function $\texttt{classify}$ enumerates multisets, including repeated masks, using all anchor permutations. It starts with the traces of sizes three and four. An uncovered pair requires its own two-trace unless the two opposite faces of $Q$ can extend. The remaining two-traces are arbitrary. Check the three-point minimum and distinct signatures.

For any pair $ij$, some maximal clique containing it has both faces opposite $i,j$ extendible after deleting $ij$, or that deletion would be safe. Such a clique is called a blocker. Every anchor in the intersection of **all** shared traces through $ij$ belongs to this blocker, by maximality. For the empty family take the intersection to be $Q$. Each of the two face extenders is exterior, since an anchor seeing the face also sees the omitted anchor. Thus for an intersection of size at least three, each one-ended deletion from that intersection must lie in a trace missing the deleted end. This is $\texttt{blocker_test}$.

| Excess | Before blocker test | After | Local shapes with three shared points | All supports have at least four shared points |
|---|---:|---:|---:|---:|
| 11 | 31 | 25 | 3 | 3 |
| 12 | 257 | 170 | 8 | 39 |

All 25 lists at excess eleven have no four-traces. In these lists if a triple has a pair private to it, the shared point $x$ of the triple satisfies $d_x\le7$. Indeed $Q$ cannot block the pair. The blocker is the triple with $x$, and the two distinct face extenders see $x$ and the third anchor. Thus $x$ has two neighbours in that support. This shortcut is used only at excess eleven.

### Local tests

At anchor $i$ let $r_i$ be the number of shared points and $s_i=b_i-r_i$. A singleton at $i$ is active if its spoke lies on a triangle. Write $k_i$ for their number. Let $H_i$ be the graph induced by the shared points there and the active singletons. The rest of the singletons are isolated in the link. The function $\texttt{local}$ tries all orders of the four other anchors and uses the least sorted tuple of shared masks on them. Add the $k_i$ active singletons. The edges among these $r_i+k_i$ points specify the remaining link completely.

The function $\texttt{links}$ tries every such edge set. It rejects an isolated active singleton or a five-clique of the link. Since $\Delta(R_i)\le9$ and the one- and two-point lower bounds on exterior contacts are $n_i-36$ and $n_i-29$, an internal degree is at most $9-(n_i-36)$ and two such degrees sum to at most $18-(n_i-29)$. Lower bounds on $n_i$ can be used in both tests.

For the next test omit one link point and start with the remaining set $U$. If a retained $y$ sees all the retained members of some maximal link clique $C$, remove $y$. Repeat until stable. Any nonempty fixed point gives a proper safe deletion at $i$. Indeed every $C\cap U$ must be nonempty and maximal in the retained link. Add the isolated singleton neighbours back throughout. Keep just the spokes to these points and $U$. A clique originally through $i$ then retains a maximal clique containing $i$. Cliques avoiding $i$ are unaffected. In $\texttt{rigid}$ we try each omitted point. In the variant omitting the requirement from the clique of four anchors, used only when there are no four-traces, $Q$ itself either remains intact or contains the new maximal clique $Q-i$. A fixed point again suffices.

### Adding singleton points

Suppose $i\ne j$. An active singleton $w$ at $i$ can be added to $R_j$ before selecting ten points and adjoining $Q-j$. Account for the new maximal cliques by marking the edges from $w$ to $B_i\cap B_j$. If there are at most six such edges, the star lemma applies once the augmented residual has order at least 41. Indeed every maximal clique contained in $V(R_j)\cup\{w\}\cup(Q\setminus\{j\})$ that uses $w$ and an anchor must use $i$ and at least one further member of this intersection. The single spoke is nonbare. More precisely, no mark is needed if no maximal link clique at $i$ through $w$ is contained in $\{w\}\cup(B_i\cap B_j)$. The function $\texttt{unsealed}$ records the destinations where some such singleton needs no mark.

Call a unique member of $B_i\cap B_j$ a bridge. With just one bridge, two active singletons at $i$ can be added together using star marks. On the two singletons and the bridge use one edge in the triangle case and all edges otherwise, as in ANCHORS70 §5. In particular $k_i\le1$ if such a destination has $n_j\ge39$. Singletons from **other** anchors needing no marks can be added alongside this group. A clique that uses an anchor cannot mix these groups because each singleton has just one anchor. Maximal cliques using no anchor are handled by the ten-set selection in the augmented induced graph.

For $z=31$ all $k_i=0$. At least two other anchors with $n_j=40$ are available and $\sum_{j\ne i}|B_i\cap B_j|\le W\le12$, so choose one with at most six common points. For both larger excesses none of the local three-shared-point shapes survives $\texttt{links}$ at $k_i=0$ and lower bound $n_i=39$. For $W=11,z=30$ each such shape has a bridge destination and also fails at $k_i=1$.


## 3. Excluding excesses eleven and twelve

Here $n_i=39$ or 40. [ANCHORS70 §2](../ANCHORS70.md#2-a-charge-for-edges-inside-the-support) gives the residual certificates of §1, with $m_i\ge151$ or 161 respectively. Every degree in $F_i$ is at least $n_i-36$, so $c_v\le6$ or 5. If $b_i=9$, every vertex in $Z$ sees the support, with at most nine seeing just one point. In fact two with the same unique neighbour could replace it in the support, since even an edge between them extends by that neighbour. Thus
$$
 S_i\ge 2z-9 +\sum_{v\in Z}(|N(v)\cap B_i|-2)_+ .
$$
Put $P_i=\sum_{T_x=\{i\}}d_x$, $P=\sum_iP_i$, and $T=\sum_{f_x\ge3}(f_x-2)d_x$. Since $2D=S+P-T$ and $2e+D\le13z$,
$$
4\sum_i m_i\le130z-S-5(P-T)-4\sum_i E_i. \tag{1}
$$
For any $s\ge2$ points of the same support the sum of their $d_x$ is at least $5s$ at order 39 or $6s-1$ at order 40. The pair bounds are ten and eleven. For the latter, if the minimum is at most five every other entry is at least eleven minus the minimum.

### Thirty-one points in Z

Here $4\le r_i\le6$, as the trace lists confirm. All support edges have their ends among these $r_i$ points. At order 40 the only possible positive $a_v-c_v$ requires $c_v=5$, $a_v=6$. At most one such contribution is possible since there are at most nine internal edges in the triangle-free certificate. The excess contacts at this $v$ contribute at least three. Therefore $S_i+4E_i\ge53-[r_i\ge5]$. At the one support of size eight, when present, the order is 39. There $S_i\ge40$ by partition into four pairs. Allow $4g_i$ up to $0,4,12$ for $r_i=4,5,6$ respectively by the same assignment count.

In $\texttt{at_31}$ use these losses from the baselines 53 and 40, and the preceding lower bounds on $P_i$. Bound $T$ by giving each relevant $d_x$ the value nine, reduced to seven for a triple with private pair at excess eleven. At excess twelve subtract one from the total if some support contains at most one two-trace. That support spans an edge and its singletons are isolated. At least one endpoint has trace size three or more and $d_x\le8$.

At excess eleven, (1) requires $5(P-T)$ minus the allowed losses to be at most
$$
4030-4(4\cdot161+151)-(4\cdot53+40)=598 .
$$
At excess twelve the corresponding bound is $4030-4\cdot805-265=545$. For each trace list, trying all five locations of the smaller support when applicable, the minimum violations are 12 and 5 respectively.

### A neighbourhood count at thirty points in Z

Now $W=11,z=30,b_i=9,n_i=39$ for all $i$. We claim
$$
 E_i\ge0\quad\Longrightarrow\quad Y_i:=S_i-51+4E_i\ge2 .\tag{2}
$$
It suffices to rule out $E_i=0$ with $S_i\le52$. Every vertex of $Z$ then has between one and three neighbours in $B_i$. At $1\le c_v\le3$ we have $a_v<c_v$. Equality $E_i=0$ thus forces no omissions and no edges of $F_i$ within the support.

Label each vertex of $Z$ by its set of neighbours in $B_i$ in this triangle-free certificate. Intersecting labels force nonadjacency. The union of the labels on an independent set contains at least as many points as the set, since we can adjoin the rest of the independent support and $\alpha(F_i)\le9$.

There are either nine singleton labels with at least twenty double labels, or eight with twenty-two double labels. Singleton labels are distinct. Let $U$ be the set of points with singleton representatives. Any double label $ab$ meeting $U$ occurs at most once, since two copies and a singleton representative would be independent.

On $U$ draw an edge $ab$ for each double label $ab$ there, forming a graph $H$. This edge forces adjacency of the two singleton representatives, or they and the double representative would be independent. Hence $H$ is triangle-free. For every unordered two-edge path $b,a,c$ of $H$, the representatives of $b,c$ are nonadjacent. The four representatives of $b,c,ab,ac$ cannot be independent. One of the edges from $b$ to $ac$ or from $c$ to $ab$ is needed. A single such edge cannot serve two paths, as using the other possible middle point would require the missing third edge of a triangle in $H$. Each singleton representative has degree at most eight in $Z$. Consequently
$$
 2e(H)+\sum_{x\in U}\binom{d_H(x)}2\le8|U|.
$$
For nine points and at least twenty edges, convexity gives a lower bound 110 on the left against 72. For eight points we have at least fourteen edges, as at most eight double labels use the missing point. Fourteen give equality at the minimum, with four degrees three and four degrees four. All eight double labels using the missing point occur. The singleton representatives have exhausted their degree allowance. Take two nonadjacent ones and their double representatives with the missing point. A further crossing edge is needed, a contradiction. This proves (2).

### The score for each support

There are just three trace lists remaining, with $t=0,1,2$ triples respectively. Every triple has a private pair. Each support has a bridge destination, $k_i\le1$ and $r_i\in\{4,5\}$. In particular $T\le7t$ and $\sum s_i=23+t$. Set
$$
 M_i=m_i-151,\quad A_i=P_i-5s_i,\quad
 C_i=4M_i+5A_i+Y_i .
$$
These first two quantities are nonnegative. Substitution in (1) gives
$$
 \sum_i C_i\le50+5(T-5t)\le50+10t .\tag{3}
$$
There is a useful congruence. Exactly $C_i=4e+5(A_i+S_i-131)$, so the five scores have one residue modulo five.

Put $p=s_i-k_i$. If $p=3$ use $4M_i+5A_i\ge0$. For $p\ge4$ use $4M_i+5A_i\ge5(p-2)$. Here is the deficit argument for the latter bound. If a singleton has $d_x<5$ then $A_i\ge s_i-2$ by the pair bound. Otherwise, when $A_i<p-2$, there are three inactive singletons with $d_x=5$. They are independent in $F_i$ with degrees at most five. Any two require at least ten neighbours between them by $R(3,8)=28$. Thus the three degrees equal five and their neighbourhoods in $Z$ are disjoint. The 33 vertices outside each closed neighbourhood induce at least 118 edges. The neighbourhood is independent so the sum of its degrees is at most $m_i-118$. Its total deficit from nine is at least $163-m_i$. Including all $p$ inactive singletons,
$$
 351-2m_i\ge3(163-m_i)+4p-A_i,\quad
 4M_i+5A_i\ge16p-52+A_i\ge5(p-2).
$$

To lower-bound $Y_i$, use (2) if no positive assignment gain is possible. There are at most six nonisolated support points, hence at most nine internal certificate edges. Only one vertex can have $a_v>c_v$. A gain of one needs at least five endpoints and six edges, and contributes at least three excess contacts. A gain of two needs six endpoints and eight edges, and a gain of three needs six and nine. At six endpoints the corresponding excess is at least four when $c_v=6$. Thus allow lower bounds $-1,-4,-8$ as these possibilities arise. The counts of points and edges in $H_i$ suffice as upper bounds for this purpose.

The functions $\texttt{options}$ and $\texttt{at_30}$ do the following.

1. For each local link keep $k_i$, the destinations where an active singleton can be added without a mark, the stated lower bound for $Y_i$, and whether a shared point on a triple has internal degree at least three. The latter implies $T\le7t-1$.
2. Try all 32 sets of anchors with an active singleton. If the singleton from $i$ can go to $j$ without a mark, there cannot be another active source outside $\{i,j\}$. Otherwise add these two points to $R_j$ with star marks from the second. There are at most five bridge points from that source.
3. For each possible common residue, round each score bound up to the next integer in that class, including the bound itself if it fits. Minimize separately at each anchor for each value of the triple flag, then try all combinations of flags. Add five to the left side of (3) if at least one flag is set.

The minimum adjusted sums for $t=0,1,2$ are 55, 65 and 80 against 50, 60 and 70. This excludes excess eleven at $z=30$.


## 4. Excess ten

All residuals have at least 38 points. The four lists in [patterns70.py](../patterns70.py) reappear. Three contain triples. In these three, the only local shapes with three shared points are $(1,6,10)$ and $(3,5,10)$ in masks on the other four anchors. In each shape the numbers of survivors of $\texttt{links}$ with the lower bound 38 and $k_i=0,1,2$ are $0,0,2$. Both survivors at two permit the addition of a singleton without a mark at any destination with a unique bridge.

Call a bridge $x$ from $i$ to $j$ sealed from $i$ if every active singleton at $i$ forms a maximal triangle with $i,x$. Only use this term when $k_i>0$. With at least three active singletons this cannot happen. They would be independent and three of them could be added together to $R_j$ with star marks centred at $x$. In each list with a triple there is a destination $j$ with bridges from two anchors having just three shared points. Add two active singletons of the first and one of the second needing no mark. This gives at least 41 points, impossible by §2. The function $\texttt{excess_ten}$ checks the shapes, destinations and the small link counts used here.

Thus the ten shared traces are the ten distinct pairs. Write $x_{ij}$ for the bridge of $i,j$. It has a neighbour in $H_i$. Otherwise delete the edge $ij$ of $Q$. The four-clique $Q-i$ is then maximal, and in the only other affected maximal clique $ijx_{ij}$ the edge $ix_{ij}$ is now bare, meaning in no triangle.

### At least two choices of destination

Suppose $k_i>0$ and at least three bridges are sealed from $i$. These three form an independent set, see all active singletons, and the active singletons form an independent set too. The fourth bridge $u=x_{ij}$ cannot see both an active singleton and one of the three. Otherwise the triangle witnessing sealing for that singleton and that bridge extends by $u$.

* If $u$ sees no active singleton, the three sealed bridges together with $j$ and all inactive singletons form an independent transversal of the maximal cliques of the link. Retain just the spokes to that transversal.
* If $u$ sees an active singleton, the four bridges are independent. Retain just the spokes to them and to the inactive singletons. The retained spokes are bare and hit all old cliques through $i$ except $Q$, which contains the new maximal clique $Q-i$.

Both are proper safe deletions. Thus each source with an active singleton can send one needing no mark to at least two destinations.

If $k_i\ge2$ and another source has an active singleton, the latter can send one needing no mark to a destination different from $i$. Add two from $i$ as well. If at least four sources have active singletons, some destination receives two offers needing no mark, by counting at least eight offers among five destinations. A third source distinct from that destination can contribute one more with at most one mark. Both cases are impossible.

### Four simultaneous changes

It remains to exclude a unique source with more than one active singleton. Leave this anchor $j$ unchanged. At the other four anchors, $H_i$ has four points without isolates. Every such graph has an independent transversal of its maximal cliques through any prescribed point, as checked on all edge sets by $\texttt{colours}$.

Choose a cyclic orientation on three of the four and point the fourth at $j$. At each modified anchor prescribe the bridge to its target. Keep the exterior spokes to an independent transversal containing that bridge and to the inactive singletons. At $j$ keep all exterior spokes.

Inside $Q$ delete a pair exactly when at least one **modified** end keeps the spoke to its bridge. Ignore the exterior spokes of $j$ in this decision. Thus for a pair $ij$ with $i$ modified, delete it precisely if $i$ keeps $ix_{ij}$. This guarantees a surviving bare spoke at a modified end of every deleted pair. Indeed no other retained exterior neighbour there sees the bridge, and the sole other anchor seeing the bridge has just lost its edge to that end.

The three pairs of the cyclic triple and the fourth pair directed towards $j$ were deleted. The remaining graph on $Q$ is bipartite across the triple and the pair. Every remaining edge there is bare, since at least one end was modified and lost its spoke to the unique bridge. If no pair remains, restore one whose bridge lost a spoke. Such an edge exists because the transversals of the four-point graphs omit a point. This restored edge is bare as well.

Each old triangle on two anchors thus contains a bare edge, either the pair itself or a spoke at a modified end. All old maximal cliques through just one modified anchor retain a bare spoke. Those through just $j$ are unaffected. Finally $Q$ contains a bare edge. This is a proper safe deletion and finishes the reduction. Each $H_i$ has four bridges and at most one active singleton. At least two of these graphs have just four points.

## 5. Extending an arbitrary boundary colouring

Give the edges of $G-Q$ any red and blue colouring without a red triangle. At each anchor colour the bare singleton spokes red. In $H_i$ choose a set of points whose spokes will be red, leaving the other spokes blue. Require the following.

1. No red edge in $H_i$ has both ends chosen.
2. Every maximal clique of $H_i$ with no red edge meets the chosen set.
3. At order four omit at least one bridge.

These conditions forbid red triangles using just this anchor and hit all maximal cliques using just this anchor. For at least three of the four bridges, one may prescribe its inclusion, separately. Here is the full count in $\texttt{colours}$. It tries all labelled graphs of the indicated orders with no isolate and no five-clique, all subsets of edges inducing no red triangle, and all point subsets satisfying the conditions. The first four points are the bridges.

| Order | Four possible prescriptions | Three | Fewer |
|---:|---:|---:|---:|
| 4 | 547 | 0 | 0 |
| 5 | 39,738 | 96 | 0 |

View a permissible prescription as a directed arc to the other anchor of the bridge. Each source forbids at most one arc. There are twenty cyclically oriented triples and each forbidden arc removes three. At least five cyclic triples survive. A complementary pair with neither direction available requires two mutual vetoes. Such pairs are disjoint, hence there are at most two of them and they spoil at most four cyclic triples. We can choose a cyclic triple and an oriented complementary pair. Prescribe these four arcs and choose legal spokes independently, including an arbitrary legal choice at the sink of the pair.

Colour an edge of $Q$ red precisely when both spokes to its bridge are blue. These edges cross the partition into the triple and the pair. If none are red, make one edge red with a blue spoke at its bridge. There is such a spoke by condition 3 at an anchor of order four. Every triangle with two anchors now has both colours. The clique $Q$ has a red edge but no red triangle, proving the extension.

Choose an inclusion-minimal unsatisfiable family of nontrivial maximal cliques of $G$, requiring a red edge in each and no red triangle anywhere. If any member touches $Q$, the members avoiding $Q$ form a proper subfamily. Restrict a solution for them to $G-Q$ and extend as just proved. This contradicts unsatisfiability. Thus the union $F$ of the edges of the family has no positive-degree vertex in **any** five-clique of $G$.

## 6. Ten-set selection away from the support

In the applications take a set $U$ of at least 41 points and any of the marked edge patterns at level ten in [PAIR](../PAIR.md), [PAIRS](../paths/PAIRS.md) or [RESERVES](../paths/RESERVES.md) used below. Each marked endpoint must lie in no five-clique of $G$. In particular we may take all endpoints in the positive-degree support of $F$. This last condition is enforced even when exchanging leaves or retaining extra neighbours. For an exterior reserve at leaf $i$ of centre $v$, choose from $N_F(i)\setminus N_G[v]$, or from the corresponding set for a subgraph of $F$. One cannot infer this condition just because an edge to $i$ belongs to a triangle in $G$.

We need ten free points avoiding the marks. If this fails in $G[U]$, choose a **spanning** subgraph $D$ of $G[U]$ with the fewest edges keeping every mark and still failing for its own maximal cliques. Any proper safe deletion of unmarked edges is impossible. The marked patterns and restrictions on edges or triangles are inherited. If $D$ has no five-clique, the cited ten-set lemmas apply.

Otherwise take a five-clique $Q$ in $D$. None of its points is marked. In $G$ its ten pair traces were unique and no trace was larger. In $D$ each pair needs an exterior witness, since deleting an unwitnessed pair would leave a maximal four-face in the only affected clique $Q$. Hence $W=10$ also in $D$.

Use $Z,B_i,R_i$ now for $D$. Write $m(X)$ for the minimum number of vertices meeting all marks with both ends in $X$. Deleting a cover of the marks in the open neighbourhood of anchor $j$ leaves a free set avoiding marks. Thus $|B_j|\le5+m(B_j)$. From $R_i$ remove a cover of its marks. A free six-set there would accept $Q-i$, so $|R_i|\le17+m(R_i)$ by $U_5=17$. For each $i$,
$$
51\le |U|+10=5+|R_i|+\sum_{j\ne i}|B_j|
\le42+m(R_i)+\sum_{j\ne i}m(B_j).
$$
The five families of marks counted on the right are disjoint, since their vertex sets meet pairwise in just one bridge. This rules out eight marks or fewer. With nine, equality for every $i$ requires all marks to be counted each time, and each restriction to be a matching. A mark outside all $B_j$ must lie in every $R_i$ and hence in $Z$. Marked degrees are therefore at most one in $Z$ and at most two elsewhere, since each point outside $Z\cup Q$ lies in at most two supports. Nine marks arise here only with six marks on at most five points in RESERVES. These have maximum degree at least three, a contradiction.

This proves the ten-set rule on $G[U]$. Such a set is free in $G$ as well, since a maximal clique of $G$ contained in $U$ stays maximal in the induced graph.
