# Application to Erdős #151

Let $H(n)$ be the minimum independence number of a triangle-free graph on $n$ vertices. It is the largest integer $k$ with $R(3,k)\le n$ for $n>0$. It is nondecreasing and increases by at most one per vertex, as one can add an isolated vertex to a minimizer.

**Corollary.** Using the [external results](SOURCES.md) and the [spanning reduction](PROOF.md), every graph $G$ on $n$ vertices satisfies
$$
\tau(G)\le n-\min\{H(n),12\}.
$$
In particular this proves the proposed bound $\tau(G)\le n-H(n)$ at order 53 and throughout the interval $0\le n\le60$.

*Proof.* It suffices to prove that graphs of order $R(3,k)$ have free sets of size $k$ for every $1\le k\le12$. Take an induced subgraph of that order whenever $k\le H(n)$. Free sets lift to the larger graph. The empty graph poses no difficulty.

The cases through eight follow from §2 of the reduction and the classical equalities for those Ramsey numbers. For $k=9,10,11$, suppose $\beta\le b=k-1$ and choose a minimum-edge safe spanning subgraph as in §3. For any surviving maximal clique of size $q\ge4$, the same argument gives
$$
n\le U_{b-q+1}+(q-1)(b-q+1)-q+2.
$$
This uses only $0\le b-q+1\le7$. The table compares its maximum over $4\le q\le b+1$ with published bounds on the selected order.

| $k$ | maximum | lower bound for $R(3,k)$ | upper bound for $R(3,k)$ |
|---:|---:|---:|---:|
|9|30|36|36|
|10|38|40|41|
|11|46|47|50|

Thus the subgraph is $K_4$-free. Its order differs from 53 and $H(n)=k\le12$. The result of SanskarX10 and contributors applies, since $8\le H(28)$ by McKay and Zhang. This gives a free $k$-set, a contradiction.

For $k=12$ we have $n=R(3,12)\ge53$ and $H(n)=12$. If $\beta\le11$, the spanning reduction gives a $K_4$-free subgraph whose free sets lift. The theorem of Exten298 and contributors for exactly these hypotheses supplies a free twelve-set. This is again a contradiction.

Finally $R(3,13)\ge61$ yields $H(n)\le12$ for all $n\le60$. A triangle-free minimizer for $H(n)$ has $\tau=n-H(n)$ because its forbidden cliques are exactly the edges. Thus the bound in this range is sharp, without deciding whether $H(53)$ is 11 or 12.

The [earlier argument by 21ybv](https://github.com/21ybv/erdos-clique-transversals/blob/50f9ec5c3e6e93190800a8d1a999897003d31e40/proofs/151/PROOF_upto60_simple.md) already covers this numerical range by a different method. Our contribution is an alternative proof of the spanning reduction. See [the source notes](SOURCES.md). The general question remains open.
