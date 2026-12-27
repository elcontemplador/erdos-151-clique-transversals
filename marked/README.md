# Triangle-free certificates from order 72 at free number thirteen

**Working manuscript for [Erdős #151](https://erdosproblemaday.com/problem/151) · elcontemplador**

Call a vertex set in a finite simple graph $G$ free if it contains no inclusion-maximal clique of size at least two in $G$. Write $\beta(G)$ for the largest size of a free set and $H(n)$ for the least independence number of a triangle-free graph on $n$ vertices. A certificate is a triangle-free spanning subgraph containing an edge of each such maximal clique.

**Theorem.** Every graph on $n\ge72$ vertices with $\beta(G)\le13$ has a certificate.

Thus $\beta(G)\ge\min\{H(n),14\}$ for those orders. In particular the clique-transversal bound of Erdős, Gallai and Tuza holds at both 72 and 73. Indeed an independent set in a certificate is free, while $H(72)\le H(73)\le14$ by [Kolodyazhny's example](https://www.ramseygraphs.org/graph/3-15-73-1) as checked in [the order-73 result](../level14/README.md). As before, the full conjecture remains open.

The method extends [Carlos Ibáñez Sánchez's work](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md) for graphs without four-cliques. We allow four-cliques. They complicate the lifting step, but a common neighbour lying on a four-clique can sometimes be retained. The other main inputs are the [local theorem](../threshold/LOCAL.md), [host reduction](../threshold/HOST.md) and their antecedents listed in the [previous credits](../threshold/CREDIT.md). All supplementary calculations here can be made from source.

The [order 71 extension](SEVENTY_ONE.md) builds on this proof. Its [large-clique lemma](ANCHORS.md) and final centre test add to the material below. The [order 70 theorem](SEVENTY.md) gives the next step, also for unrestricted graphs. These extensions remain subject to external review.

## Argument

Suppose there is a graph contradicting the theorem at order $n$. Choose one minimizing the number of edges. It admits no proper safe deletion, meaning one under which every old nontrivial maximal clique contains a new one. Such a deletion would preserve the upper bound on the free number, and any certificate afterwards would also work beforehand. The maximum degree is at most thirteen since every open neighbourhood is free. The argument in [§1 of the previous result](../level14/README.md) excludes every clique of size at least five at all orders $n\ge72$. It uses only these hypotheses and bounds the order in case of such a clique by 71.

Choose a spanning subgraph $F$ with as few edges as possible without a certificate for its own maximal cliques. As in LOCAL, an edge in a unique maximal clique can always be restored after deletion. Consequently every edge has two **nonadjacent** common neighbours in $F$. Every vertex of positive degree has degree at least eight in $F$ by the single-link test. The local theorem supplies a vertex $v$ with $h=d_F(v)\ge9$ whose open neighbourhood in $F$ spans at least fourteen edges of $F$.

Let $T=N_F(v)$. The graph $L=G[T]$ on $9\le h\le13$ vertices is four-clique-free, has minimum degree at least two and at least fourteen edges. Its spanning subgraph $F[T]$ also has at least fourteen edges. Every vertex of $F[T]$ has two nonadjacent neighbours in $F[T]$, by applying the edge condition to its spoke at $v$.

Take any independent set $J$ of at least three vertices in $L$, and consider the three vertices of highest $L$-degree in $J$. Their degrees in $L$ are exactly the guaranteed counts $a_i$ used in the table. If these sorted degrees dominate a triple in the table of [SUPPLY](SUPPLY.md) with cost at most $|J|-1$, the choice gives fourteen free vertices. Indeed by (1) there we delete at most
$$
19+13-|J|+(|J|-1)=31
$$
vertices, leaving 41 for [PAIR](PAIR.md). Hence no such $J$ exists.

## The centre calculation

[centre.py](centre.py) generates the possible $L$ up to relabelling. The property of **having** such an independent set is preserved under taking an induced supergraph, since its old vertices only gain degree. Thus a graph failing the test can only have parents failing it on deletion of a vertex. In the parent calculation degrees are floored at two, which is monotone and gives the true degree on all final graphs.

The generator attaches a minimum-degree vertex as in LOCAL and prunes the test at each step. The initial edge cap is $\lfloor h^2/3\rfloor$ by Turán's theorem. For an independent set of size $j$ the best three degrees suffice. Each earlier row of the table dominates an applicable threshold in the next row. From $j=6$ on every independent set suffices.

| $h$ | Remaining with 14 edges | With 15 | More than 15 |
|---|---|---|---|
| 9 | 2 | 0 | 0 |
| 10 | 9 | 0 | 0 |
| 11 | 7 | 2 | 0 |
| 12 | 3 | 1 | 0 |
| 13 | 1 | 1 | 0 |

For each such graph take it unchanged, and if it has fifteen edges also try each one-edge deletion. This covers every possible $F[T]$. Each of the 86 trials has a vertex whose neighbourhood is complete (including neighbourhoods of size below two). This contradicts the spoke condition and proves the theorem.

## Checks

Use Python 3.10+ and python-sat, here tested with CPython 3.13 and python-sat 1.9.dev27. Run the scripts from this directory. They import the earlier link module from the sibling directory `threshold`.

```
python3 -I -B marks.py
python3 -I -B supply.py
python3 -I -B centre.py
```

The first computation is specified in [PAIR](PAIR.md). It uses the CaDiCaL solver supplied by PySAT. The second checks 202 positions for a possible exterior four-cycle and 1,460,895 overlays of prescriptions as described in [SUPPLY](SUPPLY.md). The last calculation is the short centre check above. The proof also invokes LOCAL with its [separate checks](../threshold/CHECKS.md).
