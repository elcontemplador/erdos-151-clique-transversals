# Large cliques at order 71

Use the notation of [HOST](../threshold/HOST.md), in particular the definition of a safe deletion, the sets $Z,B_i$, the exterior traces and their excess $W$. Write $U_b$ for the following upper bounds on order at free number at most $b$, for $0\le b\le9$,
$$
 0,2,5,8,13,17,22,27,35,40.
$$
See [the previous note](../level14/README.md) for the inputs. In particular any graph on 40 vertices with free number at most nine has a triangle-free certificate by [THIRTEEN](../threshold/THIRTEEN.md), so has at least 161 edges by [Goedgebeur and Radziszowski, Table 5](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i1p30/pdf/#page=12). The certificate is a subgraph on all 40 vertices with independence number at most nine.

## Star marks

The ten-vertex row of [PAIR](PAIR.md) holds on 41 vertices of an **arbitrary** graph if all the marks are incident with one vertex $w$, still with at most six marks. It is enough to work in the graph induced on those vertices. If the assertion fails, take a graph with the fewest edges on 41 vertices that fails with the specified marks. No safe deletion of unmarked edges is possible. Its maximum degree is at most ten, since removing $w$ from any open neighbourhood leaves a free set avoiding all marks. If five-clique-free this contradicts PAIR.

Take a maximal clique $Q$ of size $q\ge5$. Then $q\le10$ since a proper subset of $Q$ avoiding $w$ is free and unmarked. Use any $i\in Q$ if $w$ lies outside, and $i=w$ otherwise. A free subset of $Z\cup B_i$ after excluding $w$ joins $Q-i$ and avoids all marks, just as in HOST. Thus
$$
 41+W\le q+U_{10-q}+[w\notin Q]+(q-1)(11-q).
$$

On the other hand $W\ge 2|Q\setminus\{w\}|-2$. Apply the signature argument of HOST to anchors $Q\setminus\{w\}$ and the traces restricted to those anchors, keeping only the original exterior vertices. All edges on these anchors are unmarked. At any one anchor the signatures with the others are distinct, since a coincidence permits a safe deletion of one such edge. If there is a triple, preserve it until last as in HOST. Otherwise every pair there occurs in a trace. Indeed if it did not, the pair would occur only in $Q$ and after deletion a face missing just one endpoint would be maximal, as an exterior extension would see at least three remaining anchors. This proves the claimed lower bound. For $q=5$ the upper bound on $W$ is five with $w\in Q$ and six otherwise, below the respective lower bounds six and eight. For $6\le q\le10$ the inequalities are even stronger.

## The host

Let $G$ have $n\ge71$ vertices and free number at most thirteen, with no proper safe deletion. We show that $G$ has no five-clique. For a maximal clique of size at least seven, (H) of HOST gives an order at most 64. At size six, $|B_i|\le8$ and $z+|B_i|\le34$ by the residual-price argument of HOST. The same proof applies because the residual free number bound is again eight and each support must span an edge. Then $W\ge10$ and $n\le6+34+5\cdot8-10=70$.

Suppose $q=5$. Here each $|B_i|\le9$, each $|Z\cup B_i|\le40$ and $W\ge10$ by the five-anchor count of HOST. Consequently
$$
 71\le n\le5+40+4\cdot9-10=71.
$$
Equality requires all five supports to have size nine, $z=31$ and $W=10$. Their union has 35 members.

**Singleton traces.** Every vertex $w$ whose trace is just $\{j\}$ has a bare edge to $j$. Otherwise choose $i\ne j$ with $|B_i\cap B_j|\le2$, possible since the sum of these four intersection sizes is at most $W=10$. In $Z\cup B_i\cup\{w\}$ mark every edge from $w$ to $B_i\cap B_j$. The star result gives a free ten-set avoiding those marks. Adjoin $Q-i$. Any clique meeting the added anchors and not using $w$ extends by $i$. One using $w$ can meet only $j$ among those anchors, and cannot use another selected vertex since that would require a marked edge. The pair $wj$ itself extends by assumption. This would give fourteen free vertices. In particular every edge inside a support has both endpoints on traces of size at least two.

**Contacts with $Z$.** Write $d_x=|N(x)\cap Z|$ for each vertex on a nonempty trace. For any $x\in B_i$ we have $d_x\ge4$. For any two distinct $x,y\in B_i$ we have
$$
 |(N(x)\cup N(y))\cap Z|\ge11.
$$
In the respective cases delete the one or two chosen vertices and their neighbours in $Z$ from the 40-vertex residual. A free set of the remaining induced graph accepts the chosen vertices together with $Q-i$. Indeed a new clique meeting a chosen vertex or an added anchor cannot meet a retained vertex in $Z$ and extends by $i$. Failure of the one-vertex bound would leave at least 36 vertices, giving a free nine-set. Failure of the pair bound would leave at least 28, giving a free eight-set.

Thus at most one member of each support has fewer than six contacts with $Z$, so $D=\sum_x d_x\ge 35\cdot6-5\cdot2=200$, counting each exterior vertex with nonempty trace once. With $e=e(G[Z])$ we have $2e+D\le13\cdot31=403$, hence $e\le101$.

**Edge count.** Write $f_x$ for the trace size. Each member of a support has at most $9-d_x$ neighbours within it, by the residual free number bound of nine. Since singleton traces do not contribute to any of these internal edges, the sum of the edge counts of the five induced residuals satisfies
$$
\begin{aligned}
5\cdot161
 &\le5e+\sum_x f_xd_x+\sum_i e(G[B_i])\\
 &\le5e+D+\sum_{f_x\ge2}\left((f_x-1)d_x+\tfrac12 f_x(9-d_x)\right)\\
 &\le5e+D+9W\\
 &\le3\cdot101+403+90=796.
\end{aligned}
$$
This contradicts $5\cdot161=805$. It excludes all the larger cliques.
