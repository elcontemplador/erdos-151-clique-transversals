# A sparse-neighbourhood test for triangle edge colourings

The notation for free sets, hits and links is that of [the order-53 argument](../PROOF.md). We give a separate proof for the case of free number at most nine. It uses no classification of Folkman graphs.

**Proposition.** Let $H$ be a $K_4$-free graph on $r\ge36$ vertices with $\beta(H)\le9$. It admits an edge colouring with two colours in which every triangle receives both colours.

*Proof.* Suppose otherwise and take a minimal uncolourable edge set $F$, regarded as a graph on the same vertices. Every edge of $F$ belongs to a triangle of $F$, since an edge in no triangle is unrestricted. By §2 of the order-53 argument, the degree $d_v$ of each nonisolated vertex $v$ of $F$ is eight or nine, and the number of triangles of $F$ is at least its number of edges. Here $\Delta(H)\le9$ follows from the free open neighbourhoods. In what follows degrees are in $F$ unless specified.

Fix a nonisolated $v$. Write $S=N_F(v)$, $p_v$ for the number of edges of $F[S]$, and $k_v$ for the number of vertices of degree nine in $S$. At most $d_v-k_v$ vertices outside $S\cup\{v\}$ have a contact with $S$ in $E(H)\setminus E(F)$. This is because each degree-eight member of $S$ has room for only one further edge, and degree-nine members have none. Ignore these exceptional vertices. Call a remaining exterior vertex sparse if it has at most one neighbour in $S$.

Each sparse vertex can join $S$ to make a free set in $H$. Indeed $S$ itself is free, and a single edge to it belongs to a triangle. Thus there are none when $d_v=9$. When $d_v=8$ there are at most two. In fact two sparse vertices nonadjacent in $H$ could join $S$ at once. Three would therefore have to form a triangle. Any two of the three now have their edge in a triangle, so to prevent their simultaneous addition they must share a neighbour in $S$. Each has just one possible neighbour there, forcing all three to share it. This gives a four-clique in $H$.

Let $a_8=2$ and $a_9=0$. Count $F$-edges between $S$ and the exterior. Every unignored nonsparse vertex contributes at least two. Hence
$$
7d_v+k_v-2p_v\ \ge\ 2(r-1-d_v-(d_v-k_v)-a_{d_v}).
$$
At $r\ge36$ this gives
$$
2p_v\le
\begin{cases}
22-k_v & (d_v=8),\\
29-k_v & (d_v=9).
\end{cases}
$$
With $n_8,n_9$ the two counts of nonisolated vertices, $\sum k_v=9n_9$. Summing gives $2\sum p_v\le22n_8+20n_9$. On the other hand $2\sum p_v$ is six times the triangle count and therefore at least six times the edge count, namely $24n_8+27n_9$. This contradiction proves the proposition.

Two details matter here. A sparse vertex need not be a nonneighbour of $v$ in $H$. We count in the exterior of the closed **$F$**-neighbourhood. Also the argument uses the triangles of $F$ only to ensure that its edges are never maximal edges of $H$. These triangles need not themselves be maximal for that step.
