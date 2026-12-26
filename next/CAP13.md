# A spanning reduction at order 63

This is a research draft for Erdős problem 151. Numbered sections refer to [the order-53 argument](../PROOF.md). We use the notation there. The proposed extension does not cover orders 61–62.

**Scope.** This is an alternative argument at an existing threshold.
[21ybv's summary](https://github.com/21ybv/erdos-clique-transversals/blob/50f9ec5c3e6e93190800a8d1a999897003d31e40/proofs/151/MAIN_THEOREM.md)
reports the stronger conclusion of a triangle-free certificate under
$n-m\ge3k-17$ when $m$ forces a free $(k-3)$-set. At $k=13$ we can
use $m=41$, so that condition also starts at 63. We record our proof
for the elementary colouring argument at free number nine and the
transfer of the earlier finite test. This supplement postdates
the submission concerning order 53.

**Statement.** If $\beta(G)\le12$ and $n=|G|\ge63$, there is a spanning $K_4$-free subgraph in which every free set is free in $G$.

**Larger cliques.** Take a minimum-edge safe spanning subgraph, again called $G$. Then $\Delta(G)\le12$. For maximal cliques of order $q\ge6$ the bound of §3 with $a=13-q$ gives $n\le U_a+(q-1)a-q+2\le58$. For $q=5$ we have $a=8$ and $n+W\le5+35+4\cdot8=72$. Here we use the free-nine threshold 36 as proved in [the mixed lemma](MIXED9.md).

We give a short counting version of the five-clique restriction from [NEIGHBOR](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/NEIGHBOR.md). The ten exterior pair signatures are all distinct, by the argument of [RIGIDITY](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/RIGIDITY.md). Indeed if two signatures agreed, take a blocker for the first pair. It contains the second pair, since every exterior vertex in the blocker sees both of them. The face dropping a vertex of the first pair outside the second pair has an extension missing the dropped vertex and seeing the second pair. This extender lies outside the five-clique, a contradiction.

Each anchor lies in at least three shared traces. Otherwise its four local signatures require all four two-bit strings, giving two triples and a pair without exterior extension. This pair needs a blocker, necessarily the original five-clique, requiring two extended four-faces, one containing the anchor. That would give a quadruple through it.

Write $p,t,u$ for the pair, triple and quadruple counts. If $W=p+2t+3u\le9$ then $15\le2W-t-2u$, so $t+2u\le3$. No pair has empty signature, since that would require two quadruples. The at least $10-p\ge1+2t+3u$ pairs having no pair trace therefore have distinct nonempty signatures on $t+u$ positions. For $t+u\le2$ this exceeds $2^{t+u}-1$. The last case $t=3,u=0$ requires all seven signatures, using twelve incidences, but three triples cover only nine incidences. This proves $W\ge10$, excluding five-cliques.

**Residual counts.** Fix a four-clique $Q$. Put $s_i=9-d_i$, $D=\sum d_i$, $z=n-40+W+D\ge23+W+D$, $r_i=z+s_i$. The proof of the hit assertion in §4 applies with free number nine for every residual constructed there, including the enlargements. Since $G$ has no five-clique, [the mixed lemma](MIXED9.md) applies. Thus $r_i\le40$, and $6\le W\le8$ since $W+D-\min d_i\le8$. In particular $\min d_i=0$, $D\le2$, $29\le z\le31$ and $38\le r_i\le40$. As in §5 we have
$$
4e+X+\sum_i(1+d_i)A_i
\le16z+2C+\sum_i(1+d_i)b_i+t . \tag{1}
$$
There can be at most two deficient anchors, so neither the all-deficient triple loss nor a truncation loss occurs.

**Only pair traces.** Reuse the finite rule in §6 exactly as given. The initial local upper bounds on degrees into $Z$ increase from eight and six to nine and seven respectively. Every further cap in the rule increases by one as well. At $W=8$ all deficits vanish and $z=31$. We have $\sum b_i=20+t$. Since $4e+X\ge4\cdot161$, (1) now requires $C+t\ge64$. Subtracting one from every shared-vertex cap subtracts exactly $W=8$ from the weighted cap on $C$. Thus every actual row survives the old rule requiring only $C+t\ge53$ in its old units. This follows inductively at each round because the actual matching rows are available and any extra choices only loosen the test. The [original code](../overlaps.py) and [labelled audit](../audit.py) give just the same six possibilities as in §6, up to renaming.

In the possible row with a triple vertex $x$, the proof in §6 gives at least three further neighbours of $x$ outside $Z$, so $d_Z(x)\le6$. Each of the six pair vertices has at most eight neighbours in $Z$ from its blocking triangle. Consequently $C+t\le2\cdot6+6\cdot8+1=61<64$. No triple trace remains.

**Pair costs.** Use the ports and the quantities $K_i,Y_i,k_j$ from §6. The port cap is now $10-h_i(p)-h_j(p)$ and the additional vertex cap is $9-\max(h_i,h_j)$. Thus $2C\le18W-12-\sum K_i$. With $\sum b_i=36-D-2W$ and $b_i\le6-d_i$, (1) gives
$$
4e+X+\sum_i(K_i+A_i)\le16(z+W)+24-D+\sum_i d_i(6-d_i).
$$
The enlarged residual at $j$ has at most 40 vertices and maximum degree at most nine. Its mixed count gives $e+x_j\ge f(r_j+k_j)-9k_j$. For $P=\sum_i f(r_i)$ it follows that
$$
\sum_i(K_i+A_i+cY_i)\le16(z+W)+24-D+\sum_i d_i(6-d_i)-P,
$$
where $c=2$ if $z=29$ (all four orders 38) and $c=1$ otherwise. We used $f(38),f(39),f(40)=139,151,161$ in that order. The upper bounds for the possibilities are as follows.

| $z$ | $W$ | sorted deficits | $P$ | upper |
|---:|---:|:---:|---:|---:|
|31|6|0000|644|−28|
|31|6|0001|634|−14|
|31|6|0002|622|0|
|31|6|0011|624|0|
|31|7|0000|644|−12|
|31|7|0001|634|2|
|31|8|0000|644|4|
|30|6|0000|604|−4|
|30|6|0001|592|12|
|30|7|0000|604|12|
|29|6|0000|556|28|

**Local estimates.** Use the one-anchor choices in §7. We only need types $111$ and $211$. For these types any choice containing all pair vertices, or all except one entire group, gives a safe deletion, by that section.

For $111$ write $a=A_i$, $Y=Y_i$ and $K=K_i$. A prism has $K+a=6$ and $Y=0$. Otherwise we claim
$$
K+a\ge2,\qquad K+a+2Y\ge8,\qquad K+a+Y\ge5.
$$
The last inequality follows by averaging the first two. Write $E$ for the number of edges within the three ports and $s$ for the number between ports and active singletons. Then $K=4E+2s-6$. Each port has positive degree in the support.

* With $a=0$, the only other possibility is a path on three ports. Its ends are a forbidden choice.
* Suppose $a>0$, and let $k$ be the fewest contacts with ports among these singletons. We have $Y\ge3-k$. For $E\ge2$ the first two claims follow from $K\ge2+2s$ and $s\ge k$.
* For $E=1$ the third port must see a singleton. If $a=1$, choose that port and one endpoint of the port edge. If just one endpoint sees the singleton, choose that endpoint so the edge from it to the singleton is covered. This is a forbidden choice. Thus $a\ge2$. Here $s-k\ge1$, so $K+a+2Y\ge4+a+2(s-k)\ge8$.
* For $E=0$ the ports themselves give a forbidden choice unless there is an edge between active singletons, so $a\ge2$. We have $s\ge3$. When $Y\ge3$ this suffices. For $Y=2,1,0$ at least $3-Y$ ports see all $a$ singletons, so $s\ge(3-Y)a+Y$. Substitution gives at least eight in all three cases.

For type $211$ we claim $K_i+A_i+Y_i\ge2$. If there are no active singletons and $K_i\le1$, all three ports have degree one and the extra vertex has degree one by parity. We have two disjoint edges, with no edge inside the doubled group since it contains a port. Choose the two vertices outside this group, a contradiction. If there is one active singleton and $K_i=Y_i=0$, it must see all three groups. The extra vertex is isolated and the three ports each have degree one. Choosing all pair vertices works. Larger numbers of active singletons already pay two.

**Conclusion.** For $W=6$ the four simple groups give at least 20 for $c=1$. At $W=7$ the two simple and two doubled types give at least 14. At $W=8$ a tripled pair leaves two simple types, two incident doubles leave one simple and two doubled types, and two disjoint doubles give four doubled types. Each total exceeds four. This leaves only $z=29,W=6$. All four types are simple, so no two four-cliques can share an edge. At most one anchor is a prism by the simultaneous deletion in §7. At $c=2$ the four contributions therefore total at least $6+3\cdot8=30>28$. This proves the claimed reduction.
