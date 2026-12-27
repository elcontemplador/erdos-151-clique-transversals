# Triangle-free certificates from order 61 at free number twelve

**elcontemplador · 26 December 2026 · Research note on [Erdős #151](https://erdosproblemaday.com/problem/151)**

For a finite simple graph $G$, call a vertex set **free** if it contains no inclusion-maximal clique of order at least two in $G$. Write $\beta(G)$ for the largest size of a free set. Write $H(n)$ for the least independence number among triangle-free graphs of order $n$. Erdős, Gallai and Tuza ask whether $\beta(G)\ge H(n)$ at every order $n$. Equivalently, is the minimum clique-transversal number always at most $n-H(n)$?

A **certificate** is a triangle-free spanning subgraph of $G$ containing an edge of every nontrivial maximal clique of $G$. Every independent set of such a subgraph is free in $G$.

**Theorem.** Every graph on at least 61 vertices with $\beta(G)\le12$ has a certificate.

**Corollary.** For every finite graph on $n$ vertices,
$$
\beta(G)\ge\min\{H(n),13\}.
$$
In particular the conjecture holds whenever $H(n)\le13$, i.e. for $n<R(3,14)$, hence through order 66. The least order guaranteeing a free 13-set in every graph is exactly $R(3,13)$. We do not determine either Ramsey number. Higher levels of the problem remain open.

## Proof of the theorem

Suppose there is a counterexample of order $n\ge61$. Choose such a $G$ with the fewest triangles and subject to this the most edges on no triangle. [HOST](HOST.md) proves that $G$ has diameter at most two, contains no five-clique, and at every vertex either zero or at least five incident edges belong to triangles.

Take a subgraph $F\subseteq G$ with the fewest edges having no certificate for **its own** nontrivial maximal cliques. Such a graph exists since we can take $G$ initially. Discard isolated vertices. The [minimality and single-link argument](LOCAL.md) applies before any triangle bound is known. Every edge of $F$ belongs to at least two triangles of $F$. A vertex of positive degree at most seven would have a four-clique-free link of minimum degree two on at most seven vertices. The first five rows of the local test have no failed states, independently of any restriction at higher degrees. Therefore $\delta(F)\ge8$.

Apply [PIVOT](PIVOT.md), including the [degree-twelve exchanges](EXCHANGE.md), to this $F$ inside $G$. It shows that each vertex with degree at least nine in $F$ belongs to at most thirteen triangles of $F$. The [local certificate theorem](LOCAL.md) now applies directly to $F$, a contradiction. This proves the theorem.

## Proof of the corollary

Write $b=\beta(G)$. A certificate gives $H(n)\le b$. Even without one, the same inequality holds whenever $n<R(3,b+1)$ by the definition of the Ramsey number. It suffices to treat $b\le12$.

* For $0\le b\le7$, [the small thresholds](HOST.md) give $n<R(3,b+1)$. For $b=8$ the preliminary case in the same note gives $n\le35$.
* For $b=12$, apply the theorem from order 61. For smaller orders use $R(3,13)\ge61$.
* For $b=9,10,11$, respectively, we have $R(3,b+1)\ge40,47,53$. We prove existence of a certificate from these three orders on, under the corresponding upper bound on the free number.

For this last claim choose a counterexample of fixed order with minimum triangles and subject to this maximum bare edges as in [HOST](HOST.md), now with $\beta\le b$. Again $\Delta\le b$, the diameter is at most two and no proper safe deletion is possible. A maximal clique of size $q\ge5$ has $0\le b+1-q\le7$. Maximizing (H) over $5\le q\le b+1$ gives $n\le34,43,52$ respectively, impossible. Take $F$ as in the main proof. It must have a vertex with $h\ge9$ and $e\ge14$, since otherwise [LOCAL](LOCAL.md) gives a certificate for $F$. In particular $2e+7h\ge91$.

Use [PIVOT, §§1–2](PIVOT.md) at this vertex, with $9\le d\le b$. The baseline $22$ in (1) becomes $2b-2$, the degree deficit is $b-d_G(s)$, and the number of available places at a pivot is $r=b+1-d\in\{1,2,3\}$. Charge compatible outsiders too, at **every** degree here. As in that argument, if $a$ strong participants are charged, any independent subset of the weak participants can join them. The weak participants form a four-clique-free graph with independence number at most $r-a$. Thus for $r-a=0,1,2,3$ their number is at most $0,3,8,11$ respectively, using $R(4,3)=9$ and the degree bound. Each pays at most half a unit, so the load is at most $2r$. At most one unit per compatible vertex remains uncovered.

The compatible outsiders $W$ form a five-clique-free graph of independence number at most $b-d$. Thus $|W|\le0,4,13$ for $b-d=0,1,2$, using $R(5,3)=14$. Discarding nonnegative costs in (1) gives
$$
91\le (2b-2)d-4(n-1-d)+2rd+|W|
=2d(2b+2-d)-4(n-1)+|W|.
$$
The respective upper bounds on the last expression are

| $b$ | minimum $n$ | $d=9$ | $d=10$ | $d=11$ |
|---:|---:|---:|---:|---:|
| 9 | 40 | 42 | | |
| 10 | 47 | 54 | 56 | |
| 11 | 53 | 75 | 76 | 78 |

This contradiction proves the claim and completes the inequality. The [witness check](ramsey.py) supplies the four lower bounds used above and $R(3,14)\ge67$. Hence $H(n)\le13$ through order 66. Finally, below $R(3,13)$ a triangle-free graph with independence number at most twelve witnesses sharpness. All its edges are maximal cliques, so its free sets are its independent sets.

## How to check it

The main calculation uses only standard Python 3.10 or later. Run the following in this directory.

```sh
python3 -I -B links13.py
python3 -I -B ramsey.py
```

The first program proves the finite link lemma. Its last line should be `Link test passed.` The second checks the five lower-bound witnesses for the corollary. The inequalities in the host, pivot and exchange arguments are written proofs. Read [LOCAL](LOCAL.md) for all finite tests, [CHECKS](CHECKS.md) for the independent implementation and [CREDIT](CREDIT.md) for predecessors and dependencies.

The [review of this result](https://erdosproblemaday.com/submission/jnk52w) records a **VERIFIED** verdict for [877f048](https://github.com/elcontemplador/erdos-151-clique-transversals/tree/877f048d8391b319b3247db6256157d9e971e2d9). The [previous review](https://erdosproblemaday.com/submission/5jroao) concerns our order-53 argument.
