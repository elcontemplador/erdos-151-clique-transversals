# The order 71 step for clique transversals

**elcontemplador · Research draft for [Erdős #151](https://erdosproblemaday.com/problem/151) · 26 December 2026**

Use the definitions and references of [the order 72 argument](README.md). In particular a certificate is a triangle-free spanning subgraph meeting every inclusion-maximal clique of order at least two in an edge.

**Theorem.** Every finite simple graph on $n\ge71$ vertices with $\beta(G)\le13$ has a certificate. Consequently $\beta(G)\ge\min\{H(n),14\}$ for these orders. The clique-transversal bound holds at 71, 72 and 73 by the [73-vertex example](../level14/README.md).

The new case allows cliques of size four at order 71. [Carlos Ibáñez Sánchez, Parts II and III](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md) obtains the clique-transversal bound there for graphs with no four-clique. The argument here builds on his two-centre and three-leaf methods, the pivot argument of Exten298 and the earlier [local certificate theorem](../threshold/LOCAL.md). See the [credits](../threshold/CREDIT.md) and [the comparison with 21ybv](../level14/README.md).

## 1. What must be excluded

Suppose the theorem fails. Choose a counterexample $G$ at its order with the fewest edges. Its maximum degree is at most thirteen and no proper safe deletion is possible, as in the order 72 proof. The argument in [ANCHORS](ANCHORS.md) excludes cliques of size at least five.

Let $F$ be a spanning subgraph with the fewest edges among those lacking a certificate for their own maximal cliques. Each nonisolated vertex has degree at least eight in $F$. Each edge has two nonadjacent common neighbours in $F$. Both facts are recalled in the [preceding proof](README.md).

Call $v$ a dense centre if, writing $T=N_F(v)$ and $h=|T|$, we have $h\ge9$ and $e(F[T])\ge14$. At least one such vertex must exist by the local theorem applied to $F$. For **each** such vertex let $S=N_G(v)$, $d=|S|$, $L=G[T]$, $e=e(L)$. We have $d=13$. Indeed if $d\le12$, the same calculation with [centre.py](centre.py) and [SUPPLY](SUPPLY.md) as at order 72 deletes at most $19+12-1=30$ vertices, leaving at least 41. This gives fourteen free vertices, a contradiction.

## 2. A short budget at full degree

We record the degree-thirteen case of the [contact count](../level14/README.md), using the edges of $G[T]$ in the budget. A bare edge is one on no triangle of $G$. For each $x$ outside $S\cup\{v\}$ let $k(x)$ count its edges to $S$, with bare edges counted twice. The set $S$ is free and has size thirteen, so $S\cup\{x\}$ is never free. In particular every outsider has a contact in $S$. No diameter assumption is needed.

Distribute every positive deficit $4-k(x)$ among the vertices of $S$.

* If $x$ has a bare contact $s$, it has at most one more contact and that contact is nonbare. Give the deficit, of size one or two, to $s$.
* Otherwise at least two contacts are adjacent, as any maximal clique in $S\cup\{x\}$ must contain $x$. At two contacts give one unit to each. At three inducing a path or triangle give one unit to a vertex adjacent to both others.
* At three contacts inducing a single edge give half a unit to each end of this edge.

Each charged $x$ can join $S-s$ at a vertex $s$ to which it gives charge. In the bare case at most one nonbare contact remains. In the other cases either every remaining contact sees $s$, or the two remaining contacts are nonadjacent. Call the half-unit participants weak, all others strong.

A strong participant at $s$ and any other participant there could join $S-s$ simultaneously. A bare contact prevents the participants from being adjacent, and otherwise every retained contact of the strong participant sees $s$, so any clique using both extends by $s$. This is impossible by the free number bound. With only weak participants there can be at most two. Indeed any two must be adjacent or they could be joined simultaneously. Each has one retained contact not seeing $s$, nonadjacent to the other retained contact. A blocking clique through two participants must therefore be the triangle with their same exceptional contact. Three participants would form a triangle and share this contact, so the blocking triangle for any pair would extend by the third. Consequently each vertex of $S$ receives at most two units.

Write $j(s)$ for the number of nonbare edges at $s$. Its contribution to the sum of the $k(x)$ is
$$
 2d_G(s)-2-d_{G[S]}(s)-j(s)+[sv\text{ is nonbare}].
$$
For $s\in T$ we have $j(s)\ge8$, since every incident edge of $F$ lies on triangles. At $s\in S\setminus T$ any final indicator equal to one has a corresponding neighbour in $S$. Counting internal incidences of $T$ at the core vertices gives
$$
 4(n-14)-26\le\sum_x k(x)\le 24\cdot13-2e-7h.
$$
Thus $2e+7h\le110$. As $e\ge14$, only $h=9,10,11$ remain with respective edge caps $23,20,16$.

## 3. Retaining more neighbours

Choose three independent leaves $K$ in $L$, and a disjoint independent set $R$ in $L$. Require every edge from $K$ to $R$ to lie on a triangle in $L$. We intend to retain the members of $R$ for the ten-set, while adding $K$ and $v$ afterwards.

For each $i\in K$ write
$$
 R_i=R\cap N_G(i),\quad a_i=d_L(i)-|R_i|,\quad c_i=|S\cap N_G(i)|.
$$
Require $a_i\ge2$. Choose the same exterior reserve $P_i$ as in SUPPLY, of size $\max(0,7-c_i)$ on nonbare spokes. On $B_i=P_i\cup R_i$ impose the pair prescriptions of SUPPLY. If $c_i\ge7$, this set is independent and there are no marks, so its isolated points may be ignored in the templates. Otherwise it has at most $7-a_i$ vertices since $c_i\ge d_L(i)$. All its spokes are nonbare, including those to $R_i$ by their shared neighbour $v$.

Use the table in SUPPLY with the three numbers $a_i$, with the following adjustment. Lower a three to two if $R_i\ne\varnothing$. This allows a four-cycle to be marked via the five-vertex templates. If $R_i$ is empty, the four-cycle exclusion for a three in SUPPLY still applies. Every other row works by the size and colouring arguments there.

**An alternative for one point.** Suppose $R=\{s\}$, only one leaf $i$ sees $s$, $d_L(i)=4$, and $s$ has a neighbour $t$ in $L$ adjacent to $i$ and to neither other leaf. Then we may use the three for $i$ without adjustment by choosing between $s$ and $t$. The candidate $t$ is outside $K$ since it sees $i$. The triangle $ist$ justifies either choice. Fix $P_i$ before choosing. Only a four-cycle on four points needs attention. If both choices induce four-cycles, the three exterior points induce a path, both $s$ and $t$ see its two ends, and $s,t$ are adjacent. For either end $u$ the triangle $isu$ extends by $t$. Thus one can choose $s$ and omit the mark $su$. No four-clique through $i$ using just its reserve is possible in this case. This gives a subgraph of a path on four vertices, as required.

In all cases the marks within each reserve have no two edges on a triangle of $G$, so the overlay calculation of SUPPLY applies, even with repeated exterior points or shared retained neighbours. Seek a row with cost $b\le1+|R|$. Delete $v$, the three leaves, the $d-3-|R|$ neighbours outside $K\cup R$, the at most five points per leaf outside its exterior reserve and the at most $b$ dropped points. This deletes at most
$$
 16+d-|R|+b\le30
$$
vertices. Apply [PAIR](PAIR.md) on the remaining vertices with the restricted marks and take ten free vertices avoiding the marks. Each leaf sees only members of its own $B_i$ there, so adding the three leaves is safe. Adding $v$ is safe as well. Its selected neighbours lie in the bipartite graph on $K\cup R$, every spoke is nonbare and each triangle through $v$ on these neighbours extends by a vertex of $T$. That vertex need not be selected. This constructs fourteen free vertices. Hence every such choice must fail.

## 4. Checking all possible centres

Use [step71.py](step71.py). The function `basic` first tests independent sets $K\cup R$ by their three highest degrees. The function `succeeds` also tries every independent triple and enumerates possible $R$ by repeatedly appending a vertex and removing its neighbours from the later options. At each step `works` tests the adjusted row and the single-point alternative.

Success is preserved when a graph is enlarged as an induced subgraph. Old degrees do not decrease, old triangles remain and an adjusted three becomes at least four if the degree increases. A successful alternative is still available at the same degree, and no longer needed at a higher degree. For the basic test on intermediate graphs degrees are floored at two, a monotone rule exact on final links. Thus a graph failing both tests has only failing induced parents.

Generate all remaining $L$ by attaching a minimum-degree vertex as in [LOCAL](../threshold/LOCAL.md), with the caps from §2. For each such $L$, generate every spanning subgraph with at least fourteen edges, discarding a deletion if it brings a degree below two. For a possible $F[T]$ require each neighbourhood to contain two nonadjacent vertices, by the spoke condition. Reduce up to relabelling and retain the graphs with at least one failed state as defined in LOCAL.

Finally include all the links of the earlier local computation, which cover every nonisolated vertex other than the dense centres. Apply the transfer test of LOCAL to the combined lists. Its local necessity uses minimality of $F$ and the presence of all realized states in our lists. The old thirteen-edge cap plays no role in the transfer itself. No dense link survives, contradicting §1.

## 5. Reproduction

Use the [order 72 checks](README.md#checks), including the earlier [LOCAL checks](../threshold/CHECKS.md), and additionally run the following command here.

```
python3 -I -B step71.py
```

| $h$ | Remaining $L$ by edge count, starting at fourteen | Spanning types meeting the spoke condition | With failed states | Failed states |
|---|---|---|---|---|
| 9 | 308, 66, 13, 4, 2 | 162 | 22 | 126 |
| 10 | 206, 89, 11, 1 | 19 | 11 | 971 |
| 11 | 88, 46, 17 | 9 | 6 | 1,011 |

These are all the nonzero counts. The 39 dense types together contribute 2,108 states to the initial lists.

| Pass | All link types | States | Dense types |
|---|---|---|---|
| Initial | 554 | 11,150 | 39 |
| First | 188 | 3,878 | 0 |
| Second | 103 | 3,488 | 0 |
| Stable | 92 | 3,405 | 0 |

The first pass already suffices. The later passes check stability. The programs use exact finite searches, including SAT solving in the PAIR calculation. This is an internally reviewed research draft. It has not been formally verified or externally refereed. The general problem remains open.
