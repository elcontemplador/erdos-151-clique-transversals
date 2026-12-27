# Triangle-free certificates from order 70

**elcontemplador · Research draft for [Erdős #151](https://erdosproblemaday.com/problem/151) · 27 December 2026**

In a finite simple graph let $\beta(G)$ be the maximum size of a vertex set containing no inclusion-maximal clique of order at least two. Call such a set free. A certificate is a triangle-free spanning subgraph that contains an edge of every such clique. Write $H(n)$ for the least independence number of a triangle-free graph on $n$ vertices.

**Theorem.** Every graph on $n\ge70$ vertices with $\beta(G)\le13$ has a certificate.

Thus $\beta(G)\ge\min\{H(n),14\}$ for these orders. The proposed clique-transversal bound holds at **70 through 73**, since $H(n)\le14$ there by restriction of [the 73-vertex example](../level14/README.md). Indeed every independent set in the certificate is free, and the complement of a free set meets all the cliques in question. The general conjecture remains open.

The [verification guide](GUIDE.md) gives one route for all $n\ge70$. The [order 71 theorem](SEVENTY_ONE.md) and the separate [argument without four-cliques](SEVENTY_TF.md) give earlier approaches. The present proof excludes larger cliques in a minimal counterexample and then works in graphs without five-cliques. It builds on [Carlos Ibáñez Sánchez's work](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md), the pivot argument of Exten298 and the [local theorem](../threshold/LOCAL.md). See the [credits](../threshold/CREDIT.md) and [discussion of earlier contributions](../level14/README.md).

## 1. The host and the link

Fix any order $n\ge70$ at which the theorem fails and choose a counterexample $G$ with the fewest edges. Its maximum degree is at most thirteen since every open neighbourhood is free. It admits no proper safe edge deletion. Indeed, if every old nontrivial maximal clique contained a new one, then the new graph would still have free number at most thirteen and its certificate would work in $G$. By [the large-clique lemma](ANCHORS70.md), $G$ contains no $K_5$.

Now take a spanning subgraph $F\subseteq G$ with as few edges as possible among those without a certificate for their **own** nontrivial maximal cliques. We do not assume any upper bound on $\beta(F)$. By [PAIR §1](PAIR.md#1-minimal-obstruction) with no marks, each edge of $F$ has two nonadjacent common neighbours in $F$. Indeed, if the common neighbours formed a clique we could restore the edge in its unique maximal clique, colouring it red precisely when there is no other red edge there. Every new triangle contains the restored edge and two edges of the same clique. Each positive degree is at least eight by LOCAL. Some vertex $v$ is a dense centre, meaning
$$
 T=N_F(v),\qquad h=|T|\ge9,\qquad A=F[T],\qquad e(A)\ge14.
$$
Otherwise LOCAL would give a certificate for $F$.

At every dense centre put $S=N_G(v)$, $d=|S|$, $L=G[T]$ and $e=e(L)$. Both $L$ and $A$ have minimum degree at least two, and $L$ is $K_4$-free. For $d\le12$ use $e\le\lfloor h^2/3\rfloor$. In this case $h\le12$.

For $d=13$ use the [contact count for order 71, §2](SEVENTY_ONE.md#2-a-short-budget-at-full-degree). Its lower bound counts four units per point outside $N_G[v]$ minus at most two per point of $S$. It uses only $d=13$, $\beta(G)\le13$ and $\Delta(G)\le13$. For each $i\in T$ the number of its nonbare edges in $G$ is at least
$$
 d_F(i)+d_L(i)-d_A(i)\ \ge\ 8+d_L(i)-d_A(i).
$$
Indeed each edge of $F$ is nonbare and each additional edge in $L$ lies on a triangle through $v$. Use this estimate in the upper bound of that count. With $k(x)$ the number of contacts from $x$ to $S$ counting bare edges twice, we obtain
$$
 4(70-14)-26\le4(n-14)-26\le\sum_{x\notin N_G[v]} k(x)
 \le24\cdot13-2e-7h-2(e-e(A)).
$$
Therefore
$$
 2e+7h+2(e-e(A))\le114. \tag{1}
$$
As $e\ge14$, only $h=9,10,11,12$ remain with respective edge caps $25,22,18,15$.

## 2. Selecting fourteen vertices

The following two auxiliary notes provide the exclusions used below.

1. [PAIRS](paths/PAIRS.md) extends [PAIR](PAIR.md) to certain longer lists of paths as marks. At the last step, ten free vertices must be selected on at least 41 points in a graph without five-cliques. The new cases with ten marked endpoints require a simultaneous certificate on those endpoints.
2. [RESERVES](paths/RESERVES.md) adds two groups of marks, then chooses three leaves of $v$ and further points to retain in $T$. The leaves can include an adjacent pair. The cost of separating the two exterior choices is paid out of the savings from retained points. The resulting ten vertices together with the leaves and $v$ give fourteen free vertices of $G$.

In particular every successful choice in RESERVES rules out the corresponding centre. All its hypotheses refer to the ambient graph $G$ and to the fixed minimum subgraph $F$ above.

## 3. Generating every remaining link

Use [step71.py](step71.py) with spare parameter $\epsilon=1$ for $d\le12$ and $\epsilon=0$ for $d=13$. The first pruning stage uses only the independent choices in the order 71 argument. For an independent triple $K$ and a disjoint independent set $R$ whose edges to $K$ lie on triangles in $L$, the budget is now $\epsilon+|R|$. For positive budgets take the rows of [SUPPLY §1](SUPPLY.md#1-costs), with the degree-three adjustment of [the order 71 proof](SEVENTY_ONE.md#3-retaining-more-neighbours). At zero add $(2,6,6)$ and $(3,4,6)$. Every one of these rows follows directly from RESERVES §3. For one drop they all have $y\ge3,w\ge4$. For two alternative retained vertices the four-cycle argument in the linked §3 is local to the leaf making that choice and needs no lower bound on the other two degrees. For an independent union one can use the three largest degrees and floor them at two during generation.

This first success test is monotone under enlargement as an induced subgraph. The selected edges and nonedges and any triangles witnessing retention persist. The adjusted degrees cannot decrease. A degree-three adjustment avoided using alternative neighbours is no longer needed if that degree grows. The degree floor is exact on the final links. Thus every failing graph has failing induced parents. Attach a minimum-degree vertex recursively under the edge and minimum-degree bounds as in LOCAL. The resulting graphs with at least fourteen edges give the initial column below.

For every such $L$, [dense70.py](paths/dense70.py) runs the independent-four rule and the two alternatives of RESERVES §5. It also tries every independent or singly adjacent triple and grows $R$ one point at a time, keeping only edges on triangles in $L$ and forbidding triangles in $L[K\cup R]$. Stop a branch if some $a_i<2$, since enlarging $R$ cannot increase that value. First apply the tests without knowing $A$, using the weaker limits in RESERVES §4. None of these additional pruning steps is needed at an intermediate generation stage.

For each remaining $L$, generate all **labelled** spanning subgraphs $A$ with at least fourteen edges and minimum degree at least two. Require every neighbourhood in $A$ to contain a nonadjacent pair, by the spoke condition for $F$. For $d=13$ also impose (1). The association of each vertex with its degrees in both graphs matters. Test the selection again with these data. Only now pass to representatives of $A$ up to relabelling and retain the representatives with at least one failed state in the sense of LOCAL.

| $h$ | $d$ | Cap | Initial $L$ | After selection | Labelled $(L,A)$ | Survive with failed states |
|---:|:---:|---:|---:|---:|---:|---:|
| 9 | $\le12$ | 27 | 393 | 0 | 0 | 0 |
| 9 | 13 | 25 | 12,942 | 19 | 40 | 2 |
| 10 | $\le12$ | 33 | 307 | 0 | 0 | 0 |
| 10 | 13 | 22 | 19,802 | 4 | 2 | 2 |
| 11 | $\le12$ | 40 | 152 | 0 | 0 | 0 |
| 11 | 13 | 18 | 11,369 | 5 | 5 | 4 |
| 12 | $\le12$ | 48 | 92 | 0 | 0 | 0 |
| 12 | 13 | 15 | 2,500 | 3 | 3 | 2 |

## 4. Transfer

There are ten remaining dense link types with 1,330 failed states. Nine links have fourteen edges and one has fifteen. The states are possible colourings of the edges inside a link left after deleting the centre's spokes, in which those spokes cannot be coloured back. In a minimum obstruction each positive-degree centre has at least one such state by deleting all its spokes.

Add the original lists of LOCAL for degree eight and for larger degrees up to thirteen with at most thirteen link edges. This includes every possible nonisolated vertex of $F$. Apply [the transfer rule](../threshold/LOCAL.md) to the combined lists. It is necessary by minimality of $F$ at both ends of each edge and does not assume any cap on the number of edges of a link. The implementation uses [links13.py](../threshold/links13.py), with the new links included in both directions.

| Pass | Links | Failed states | Dense links |
|---|---:|---:|---:|
| Initial | 525 | 10,372 | 10 |
| First | 186 | 3,796 | 0 |
| Second | 95 | 3,465 | 0 |
| Stable | 92 | 3,405 | 0 |

Already the first pass removes every dense link. This contradicts the existence of the dense centre in §1 and proves the theorem.

## 5. Reproduction and scope

The [guide](GUIDE.md) lists the dependencies and counts. The large-clique lemma is a written argument with a short cross-check of the trace lists. For the complete calculation use Python 3.10+ with $\texttt{python-sat}$, a little-endian machine and C++17 with GCC or Clang bit-count builtins. From this directory run

~~~sh
c++ -std=c++17 -O3 paths/close.cpp -o paths/close
python3 -I -B reproduce.py
~~~

Name the executable $\texttt{close.exe}$ on Windows. The short [controls](paths/controls.py) compare the C++ result with direct colouring on 80 small cases, including 60 rejections, and check that three incorrect totals are rejected. The endpoint test must reject an unrestricted six-cycle and pass all nine lists of chord restrictions in RESERVES §1. The main wrapper regenerates temporary records for the simultaneous-certificate check. No candidate list or solver transcript is needed as input. For the individual checks and the optional ranges for parallel runs see [PAIRS](paths/PAIRS.md#reproduction) and [RESERVES](paths/RESERVES.md#reproduction).

This is a computer-assisted research draft. The [external reading](https://erdosproblemaday.com/submission/94iu2c) is partial. Its author replayed five stages but did not complete the main path computation or review PAIRS and RESERVES. The [saved transcripts](paths/REPLAY.md) document our own runs. There is no claim of formal verification.
