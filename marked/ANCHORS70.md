# Large cliques from order 70

**Research draft · elcontemplador · 27 December 2026**

**Lemma.** Let $G$ be a finite simple graph on $n\ge70$ vertices with free number at most thirteen and no proper safe edge deletion. Then $G$ has no five-clique.

We use [HOST](../threshold/HOST.md) and [ANCHORS](ANCHORS.md), including the star-mark lemma for arbitrary graphs on 41 vertices. A set is free if it contains no inclusion-maximal clique of size at least two. A deletion is safe if every old nontrivial maximal clique contains a new one. The order bounds $U_b$ for free number at most $b=0,\ldots,9$ are
$$0,2,5,8,13,17,22,27,35,40.$$
The edge minima used below are lower bounds from [Goedgebeur and Radziszowski, Tables 4 and 5](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i1p30/pdf/#page=11). For triangle-free graphs of independence number at most eight they give 118 and 129 edges on 33 and 34 vertices respectively. For independence number at most nine they give 151 and 161 edges on 39 and 40 vertices respectively.

## 1. Traces

Take an inclusion-maximal clique $Q$ of order $q\ge5$. For each $x$ outside it set $T_x=N_G(x)\cap Q$, $f_x=|T_x|$. Write $Z$ for the vertices with empty trace, $z=|Z|$, and $B_i$ for the vertices outside $Q$ seeing $i\in Q$. Set $b_i=|B_i|$ and $W=\sum_x(f_x-1)_+$. Then
$$
n+W=q+z+\sum_i b_i,\qquad W\ge 2q-2,\qquad b_i\le14-q.
$$
Here we use HOST and the fact that every open neighbourhood is free.

In the residual graph $R_i=G[Z\cup B_i]$, any set avoiding the nontrivial maximal cliques of $R_i$ that meet $Z$ accepts $Q-i$ as a free set in $G$. A clique using a new anchor or lying in $B_i$ would extend by $i$. Thus $\Delta(R_i)\le\beta(R_i)\le14-q$. For $x$ on a nonempty trace put $d_x=|N_G(x)\cap Z|$, $D=\sum_{f_x>0}d_x$, $e=e(G[Z])$. We have $2e+D\le13z$. For any $k$ members of $B_i$, their combined neighbourhood in $Z$ has size at least
$$
 z+b_i-k-U_{14-q-k}.
$$
Indeed, remove them and those neighbours. A free set on the remaining induced graph accepts the removed members and $Q-i$, since any clique using them avoids the retained part of $Z$ and extends by $i$.

Order at most 64 for $q\ge7$ follows from (H) of HOST. For $q=6$ the residual price in HOST gives $z+b_i\le34$. Thus $70\le n\le6+34+5\cdot8-10=70$. Equality forces all $b_i=8$, $z=26$, $W=10$. Each of the 38 vertices on nonempty traces has $6\le d_x\le8$, so $e\le55$. Each $R_i$ has at least 129 edges by HOST. Its support $B_i$ has maximum internal degree two. Summing gives
$$
774\le6e+D+8W+6\cdot8\le4\cdot55+338+80+48=686,
$$
a contradiction.

For $q=5$ the five-anchor count of HOST gives $W\ge10$. With $b_i\le9$ and $z+b_i\le40$ the possibilities are

| Case | $W$ | $z$ | Sizes $b_i$ |
|---|---:|---:|---|
| A | 11 | 31 | 9, 9, 9, 9, 9 |
| B | 10 | 31 | 9, 9, 9, 9, 8 |
| C | 10 | 30 | 9, 9, 9, 9, 9 |
| D | 10 | 31 | 9, 9, 9, 9, 9 |

The last row has $n=71$. Indeed $n\le5+40+4\cdot9-10=71$. At $n=70$ we lose one unit through a smaller support, a smaller value of $z$ or one more unit of excess.

Call a trace of size at least two shared. Let $r_i$ be the number of shared traces through $i$ and $s_i=b_i-r_i$. HOST gives $r_i\ge3$.

## 2. A charge for edges inside the support

Write $n_i=|R_i|$, $S_i=\sum_{x\in B_i}d_x$ and $S=\sum_i S_i$. Let $P=\sum_{f_x=1}d_x$ and $T=\sum_{f_x\ge3}(f_x-2)d_x$. Thus $2D=S+P-T$.

We justify both the order bound at free number nine used in §1 and the existence of the triangle-free certificates in the next paragraph. The argument here can be read independently of [THIRTEEN](../threshold/THIRTEEN.md). For any fixed order at least 39 suppose there is a graph with free number at most nine lacking a certificate, and minimize its edges. This graph has maximum degree at most nine and admits no proper safe deletion. Formula (H) of HOST gives order at most 34 if it contains a clique of order at least five. Otherwise take a spanning subgraph minimal without a certificate. [LOCAL](../threshold/LOCAL.md) gives a dense centre there of degree at least nine with at least fourteen edges among its neighbours. Thus both centre degrees are nine. Apply the [full-degree contact count](SEVENTY_ONE.md#2-a-short-budget-at-full-degree) with nine in place of thirteen. The same allocation applies because the entire open neighbourhood already has the maximum allowable free size. The nine neighbours each have at least eight nonbare incident edges. With $k(x)$ counting contacts to the neighbourhood and counting bare ones twice, the resulting bounds are
$$
 98=4(39-10)-2\cdot9\ \le\ \sum_x k(x)
 \ \le\ 16\cdot9-2\cdot14-7\cdot9=53.
$$
This is impossible. We used only the bounds up to $U_7$ and LOCAL in this argument. A certificate at order 41 gives a free ten-set by [Angeltveit's bound](https://arxiv.org/abs/2401.00392) $R(3,10)\le41$. Thus $U_9=40$ is valid. In each row of §1 all five residual graphs have order 39 or 40 and free number at most nine, as needed.

Thin the certificate to an inclusion-minimal triangle-free subgraph $F_i$ still hitting every nontrivial maximal clique of $R_i$ **meeting $Z$**. Every independent set of $F_i$ still accepts $Q-i$ by §1. Consequently $\alpha(F_i)\le9$ and $m_i=e(F_i)\ge151,161$ for $n_i=39,40$ respectively. Also $\delta(F_i)\ge n_i-36$ since the nonneighbours of any vertex, excluding itself, have independence number at most eight and order at most 35.

Assign each edge of $F_i[B_i]$ to one vertex $v\in Z$ in a maximal clique of $R_i$ where this is the only edge of $F_i$. Such a clique exists by minimality. Both edges to $v$ from the assigned pair are missing from $F_i$. Let $c_v$ count all edges from $v$ to $B_i$ in $R_i$ missing from $F_i$, and let $a_v$ be the number of assigned pairs there, for this fixed $i$. Then
$$
 c_v\le 9-(n_i-36),\qquad a_v\le\lfloor c_v^2/4\rfloor
$$
by the degree bounds and Mantel's theorem. Put $g_i=\sum_{v\in Z}(a_v-c_v)_+$. Counting missing edges and repetitions gives
$$
 m_i\le e+S_i+g_i,\qquad
 4\sum_i m_i\le130z-S-5(P-T)+4\sum_i g_i. \tag{1}
$$
For the second inequality use $20e+4S\le130z-10D+4S$.

A positive contribution needs $c_v=5$ or 6. At five it needs six distinct assigned edges and gains one unit. At six it gains at most three units on at most nine assigned edges. In either case it gains at most a third of the assigned edges. All assigned edges have both ends among the vertices incident to an internal support edge.

If $b_i=9$, every $v\in Z$ has a neighbour in $B_i$, since otherwise $B_i+v$ accepts $Q-i$. At most nine have just one neighbour there. Indeed, two with the same unique neighbour $x$ would join $B_i-x$, since even an edge between them extends by $x$. Thus
$$
 S_i\ge 2z-9+L_i,\qquad
 L_i=\sum_{v\in Z}(|N(v)\cap B_i|-2)_+ . \tag{2}
$$
In particular $L_i\ge 3g_i$ when positive gains can only come from $c_v=5$, and always $L_i\ge4g_i/3$.

## 3. Four short lists at excess ten

Write $p,t,u$ for the numbers of two-, three- and four-traces. Then $p+2t+3u=W$ and $2W-t-2u=\sum_i r_i\ge15$. At $W=10$ the following are all possibilities up to relabelling that pass three necessary tests. Each integer encodes a subset of anchors numbered 0 through 4 by its binary mask.

| Shared traces, with multiplicity | $t$ | $r_0,\ldots,r_4$ |
|---|---:|---|
| 3, 5, 6, 9, 10, 12, 17, 18, 20, 24 | 0 | 4, 4, 4, 4, 4 |
| 3, 5, 9, 14, 17, 22, 26 | 3 | 4, 4, 3, 3, 3 |
| 3, 12, 21, 22, 25, 26 | 4 | 3, 3, 3, 3, 4 |
| 7, 11, 21, 26, 28 | 5 | 3, 3, 3, 3, 3 |

Here is a direct count. As proved in HOST, the sets of exterior witnesses for the ten pairs are distinct. A pair with none needs both four-traces omitting one end each, since its only possible blocker is $Q$ itself. Thus at least $10-p=2t+3u$ pairs have no two-trace of their own and must be distinguished by their signatures in the $t+u$ larger traces. The signatures are nonempty if $u\le1$.

* If $u=2$ then $t\le1$. With no triples we would need six signatures in two positions. With one triple we would need all eight signatures in three positions, putting four pairs inside the triple.
* If $u=1$ then $t\le3$. At $t=0,1,2$ respectively we need 3, 5 or 7 distinct nonempty signatures in 1, 2 or 3 positions. The last possibility would again put four pairs inside a triple. For $t=3$ there is just one two-trace. The anchor outside the four-trace occurs in either two or three triples by $r_i\ge3$. With two, the two-trace must use that anchor. All six pairs inside the four-trace must be distinguished by the three triple positions, which have just $1+1+3=5$ incidences. Six distinct strings need at least seven. With three, at least five internal pairs must be distinguished by just three incidences, again impossible.
* Therefore $u=0$. For $t>0$, at least $2t$ distinct nonempty signatures in $t$ positions need at least $3t$ incidences. This uses all the pairs inside the triples. There are exactly $t$ singleton signatures and $t$ double signatures. In particular every triple contains one private pair and shares a pair with each of two other triples. The two-traces are distinct and use precisely the pairs not on triples. At $t=0$ this last assertion follows directly as well.

For $t>0$, take the auxiliary graph on the five anchors whose edges are the complements of the triples. Its line graph is simple and 2-regular, since triples sharing a pair correspond to adjacent edges. There are at most five edges, so that line graph is a single cycle. Ignoring isolated vertices, the auxiliary graph is either a three-edge star or a cycle. Indeed on every edge the endpoint degrees sum to four. A triangle is impossible since its three complements would share the opposite pair. The star, four-cycle and five-cycle give the last three rows above. The [small independent check](patterns70.py) enumerates multisets with these same necessary tests, using $\texttt{python3 -I -B patterns70.py}$.

Each three-trace contains a pair contained in no other trace, by inspection of the four lists. For such a pair $j,k$ with witness $x$ and third anchor $i$, a blocking maximal clique for deleting $jk$ must be $\{i,j,k,x\}$. It cannot be $Q$ because there are no four-traces. Both faces opposite $j,k$ must extend outside this clique or the deletion is safe. The extenders are distinct, both see $i,x$, and both are outside $Q$. Hence $x$ has at least two neighbours inside $B_i$ and $d_x\le7$. This proves $T\le7t$ at excess ten.

## 4. Singleton traces and the cases with 31 vertices in $Z$

For $n_i=40$ each member of $B_i$ has $d_x\ge4$ and every pair has at least eleven combined neighbours in $Z$, by §1. Thus the sum of $d_x$ on any $s\ge2$ members is at least $6s-1$. If the minimum is four, all the others have at least seven. At $n_i=39$ the pair bound is ten, so the sum on any $s\ge2$ members is at least $5s$.

In A, B and D every singleton trace vertex $w$ at $j$ has a bare edge to $j$. Indeed take another anchor $i$ with $n_i=40$ and $|B_i\cap B_j|\le 3$. This is possible since at least three indices are available and the sum of the intersection sizes over all other anchors is at most eleven. Use the star argument of [ANCHORS](ANCHORS.md) on $R_i+w$. If $wj$ is nonbare, mark just the edges from $w$ to $B_i\cap B_j$, take a free ten-set avoiding them and add $Q-i$. That would give fourteen free vertices. Thus all internal support edges have their ends among the $r_i$ shared points.

In A, (2) gives $S\ge265+3\sum g_i$. Also $\sum g_i\le \sum r_i^2/24\le 9\cdot22/24$, by Mantel and the cost of six assigned edges. Put $j=t+2u\le7$. There are $23+j$ singleton traces and $T\le9j$. If every $s_i\ge2$ then $P-T\ge6\cdot23-5-3j\ge112$. If any $s_i\le1$ then $r_i\ge8$, so $22-j=\sum r_i\ge8+4\cdot3$, yielding $j\le2$. Using $6s_i-2$ throughout gives $P-T\ge6\cdot23-10-3j\ge122$. In either case (1) gives
$$
4\cdot805\le4030-265-5\cdot112+9=3214,
$$
impossible.

In B all $r_i\le4$ by §3, so there is no gain in (1). We have $S\ge4\cdot53+40=252$. There are $24+t$ singleton traces, at most five of them in the support of size eight. Thus $P-T\ge6(24+t)-4-5-7t\ge130$. Hence
$$
4\cdot795\le4030-252-5\cdot130=3128,
$$
again impossible.

In D the same support argument gives $g_i=0$. Now $S\ge265$ and $P-T\ge6(25+t)-5-7t\ge140$, since $t\le5$. Then (1) gives
$$
4\cdot805\le4030-265-5\cdot140=3065,
$$
which is impossible.

## 5. The 39-vertex residuals in C

Here $b_i=9$ throughout. Write
$$
 A_i=\sum_{T_x=\{i\}}d_x-5s_i\ge0,\qquad M_i=m_i-151\ge0.
$$
There are $25+t$ singleton traces and $T\le7t$. Substituting these into (1) and using (2) gives
$$
 \sum_i (4M_i+5A_i+L_i-4g_i)\le 10t. \tag{3}
$$

Except at anchor 4 in the third list of §3, every $i$ has some other $j$ with $|B_i\cap B_j|\le1$. At such an $i$ at most one singleton trace vertex has a nonbare edge to $i$. Otherwise adjoin two such vertices $x,y$ to $R_j$, giving 41 vertices. Let $U=\{x,y\}\cup (B_i\cap B_j)$. If $U$ spans a triangle, mark just one of its edges. Otherwise mark every edge within $U$. These marks form a star of at most two edges, since $|U|\le3$. A free ten-set avoiding the marks accepts $Q-j$. Indeed a new maximal clique using $x$ or $y$ and an anchor could use only anchor $i$ and vertices of $U$. A single spoke is nonbare, and in the triangle case a proper face extends. All other cliques using anchors extend by $j$. This is a contradiction.

Call these four or five indices ordinary. There are at most $r_i+1$ possible endpoints of internal edges in each ordinary support. For $r_i=3$ there is no gain. For $r_i=4$, at most six internal edges of $F_i$ are possible on the five endpoints, so $g_i\le1$ and $L_i-4g_i\ge-1$.

We need a lower bound on $4M_i+5A_i$ at each ordinary support. Its $s_i$ is five or six. If one singleton has $d_x<5$, the pair bound gives $A_i\ge s_i-2$. Otherwise at least $s_i-1-A_i$ singleton vertices are bare at the anchor and have exactly five neighbours in $Z$. Suppose $A_i<s_i-3$. We can then take three such vertices. In $F_i$ each of these has degree at most five and they are pairwise nonadjacent. Any two nonadjacent vertices of $F_i$ need at least ten combined neighbours, since the nonneighbours of both, excluding the two, have independence number at most seven and order at most 27. Thus all three degrees are five and their neighbourhoods in $Z$ are disjoint.

For each of the three vertices $x$ the 33 vertices outside its closed neighbourhood induce at least 118 edges in $F_i$ by the independence bound eight. Its neighbourhood is independent, so the sum of degrees of its neighbours in $F_i$ is at most $m_i-118$. Thus their combined deficit from nine is at least $163-m_i$. The at least $s_i-1$ bare singleton vertices together contribute at least $4(s_i-1)-A_i$ further deficit, since all singleton contact counts are at least five here. Therefore
$$
351-2m_i\ge3(163-m_i)+4(s_i-1)-A_i,
\qquad m_i\ge138+4(s_i-1)-A_i.
$$
For $s_i=5$ and $A_i\le1$ this gives $4M_i+5A_i\ge12$. For $s_i=6$ and $A_i\le2$ it gives at least 28. Including the possibilities $A_i\ge s_i-3$, the lower bounds are 10 and 15 respectively.

At the one exceptional index, if present, there are at most twenty edges of $F_i[B_i]$. Therefore $g_i\le6$ and $L_i-4g_i\ge-16$. The entire left hand side of (3) is consequently bounded below in the four rows by
$$
5\cdot9=45,\qquad 2\cdot9+3\cdot15=63,\qquad 4\cdot15-16=44,\qquad 5\cdot15=75.
$$
Each exceeds $10t$ in its row. This excludes C and proves the lemma.
