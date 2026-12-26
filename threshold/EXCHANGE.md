# The exchange at degree twelve

Continue [the pivot proof](PIVOT.md), §5. We adapt the witness exchanges of Exten298. Counting incidences with multiplicity two for bare edges lets us handle triangles among the last three fixed core vertices. It also shortens the analysis of costly outsiders.

There are nine core pivots $T$ and three other pivots $P$ in $S=N_G(v)$. A pivot is **pure** when its nonbare degree vanishes. It is **exact** when its load is two, **active** when its load is positive. Write
$$
B=\sum_{p\in P}(2\delta(p)+j(p)),\qquad
B+E+\sum_{s\in S}(2-L_s)\le5 .
$$
Here $E=\sum_{x\notin S\cup\{v\}}(k(x)-4)_+$.

Each exact pivot $s$ has a representative $z_s$ whose only contact in $S$ is a bare edge to $s$. Each active pure pivot also has a representative. If its load is one it comes from a bare contact there and just one further nonbare contact in $S$. These representatives are distinct, since their unique bare contacts are distinct. Each may be inserted individually after removing its own pivot. At least $9-(5-B-E)$ core pivots are exact.

## 1. Common bare neighbours

A witness for two pivots is an outsider with bare edges to both. Call any outsider light if $k\le5$. After dropping the pair, a light witness can join the remaining pivots since it has at most one contact left and that contact is nonbare. It is nonadjacent to either representative, sharing a bare neighbour with it. If both representatives exist and at least one is exact, they must be joined by a bare edge. Otherwise the witness and both representatives could be inserted together, as one representative has no retained contact. If the two representatives are known to be nonadjacent, the same contradiction applies even without exactness.

If $p\in P$ is pure of degree twelve, $N(p)$ is an independent twelve-set. Every vertex outside it has a bare neighbour in it, or it could be added. No two vertices outside $N(p)$ have the same sole bare neighbour there, as they are then nonadjacent and could replace it together. In particular every $s\in T$ has a witness with $p$. Indeed $s\notin N(p)$ since $pv$ is bare, $sv$ is nonbare, and all members of $N(p)-v$ lie outside $N[v]$. When all three extras are pure, each pure degree-twelve extra must have a witness with another extra. Otherwise both other extras would have $v$ as their only bare neighbour in $N(p)$. Thus when all three have degree twelve, at least two of their pairs have witnesses.

A pure extra of degree eleven has witnesses to all but at most three core pivots. Two nonadjacent core pivots lacking such witnesses could be added together to its independent eleven-set. The exceptions therefore form a clique inside the four-clique-free link at $v$.

## 2. Simultaneous replacements

For an active pure $p$ of degree twelve let $M$ be the exact core pivots $s$ for which $z_s z_p$ is bare, and put $q=9-|M|$. The representatives of $M$ are pairwise nonadjacent. Write
$$
D=S\setminus M,\quad Y=V(G)\setminus(S\cup\{z_s:s\in M\}),\quad |Y|\ge40+q .
$$
Every $x\in Y$ must fail to join $D$. Otherwise for each $s\in M$ independently choose either $s$ or $z_s$ missing $x$, possible since $sz_s$ is bare. These choices with $D$ are free, by exactness and independence of the representatives. Every added choice misses $x$, giving a free thirteen-set. Thus $x$ has a bare neighbour in $D$ or sees at least two members of $D$.

Suppose all extras are pure. Put $U=\bigcup_{p\in P}N(p)$. Then $|U|\le34$ since the three neighbourhoods contain $v$. If $q\le1$, at most four additional members of $Y$ can be blocked outside $U$, since a single remaining core pivot has at most four bare neighbours. This contradicts $|Y|\ge40$.

Here is a sharper version when all three extras have degree twelve. Then $|U|\le32$. At least two pairs have a common witness. If the witnesses coincide this still saves two in the union. For each of the $q$ remaining core pivots $s$, let $r_s$ be the number of distinct witnesses for $s$ with at least one extra. We have
$$
\sum_{s\in T\setminus M}(3-r_s)_+\le \lfloor E/2\rfloor .
$$
Indeed, the three required witnesses for $s$ can coincide only at an outsider adjacent to $a\ge2$ extras and bare to $c\ge1$ remaining core pivots. Repetition there costs at most $(a-1)c$ for the whole sum. Since $2(a+c)\le k\le9$, the possibilities $(a,c)=(2,1),(2,2),(3,1)$ satisfy $(a-1)c\le(k-4)/2$.

Each such $s$ sees $v$, at least two neighbours in $T$ by the core hypothesis, and $r_s$ bare witnesses in $U$. It therefore contributes at most $9-r_s$ contacts to $Y\setminus U$, of which at most $4-r_s$ are bare. Counting bare ones twice, each vertex of $Y\setminus U$ needs two units, so
$$
2(8+q)\le 2|Y\setminus U|\le 7q+2\lfloor E/2\rfloor .\tag{2}
$$
With $E\le5$ this is impossible at $q\le2$. When all outsiders are light the repetition term is zero, excluding even $q=3$.

## 3. If an extra has nonbare edges or degree below twelve

First, if any extra is not pure, it costs at least five by the host property. Both others are pure of degree twelve, all pivots are exact and $E=0$. Either pure extra gives $M=T$ by the light exchanges. Then $D=P$ has at most 36 neighbours in union, contradicting $|Y|\ge40$.

Now all extras are pure. At least one has degree twelve. If $B\ge4$, all are active, at least eight core pivots are exact and every witness is light. Take any degree-twelve extra and get $q\le1$, already excluded.

The remaining possibility here is $B=2$. Let $p,p'$ be the degree-twelve extras and $r$ the extra of degree eleven. If every outsider is light, there are at least six exact core pivots. If all three extras are active, take an exact core pivot having witnesses to all three, possible by §1. Each extra representative is bare to its representative, so all three are mutually nonadjacent. Some pair of extras has a witness, contradicting §1. Thus one extra is inactive, leaving at least eight exact core pivots and at least one active degree-twelve extra. This gives $q\le1$.

Otherwise there is one outsider $w$ with $k(w)\ge6$. It has cost at most seven. At least eight core pivots are exact and all extras active. A degree-twelve extra reaches every exact core pivot in the sense of $M$ unless its pair with that pivot has $w$ as witness. For both $p,p'$ to have exceptions, $w$ must have bare edges to $p,p'$ and a single exact core pivot $t$. If nine core pivots are exact we still have $q\le1$. With exactly eight, all extras are exact since $B+E\ge4$. The representatives $z_p,z_{p'}$ are nonadjacent via a common bare neighbour among the other seven exact core representatives. Drop $p,p',t$. The outsider $w$ retains at most one contact, nonbare, and is nonadjacent to their three representatives. These representatives have no retained contacts and cannot form a triangle. Unless $z_t$ has a bare edge to $z_p$ or $z_{p'}$, the three and $w$ can join the remainder. Thus one of $p,p'$ reaches all eight, a contradiction.

## 4. All three extras pure of degree twelve

A heavy outsider has $k\ge6$. There are at most two.

* With no heavy outsider, all active extra representatives are mutually nonadjacent via any common exact core representative. There are at least four exact core pivots. Since at least two pairs of extras have witnesses, one extra must be inactive by §1. This leaves at least six exact core pivots. Some extra is active, as three inactive extras would cost six. Its $M$ contains all the exact core pivots, so $q\le3$ with no repetitions, contrary to (2).
* If there is a heavy outsider and $E=2$ or $3$, there is just one such outsider $w$, of cost six or seven. At least six core pivots are exact. At most two of them can share a heavy witness with any extra, so all active extra representatives are again mutually nonadjacent via a common exact core representative. If all extras were active, all witnesses for their required pairs would have to be heavy. Then $w$ sees all three extras by bare edges. Drop them. Their representatives together with $w$ can be added simultaneously, since $w$ retains at most one nonbare contact and no bare contact, is nonadjacent to the representatives, and those representatives are mutually nonadjacent. Thus one extra is inactive, costing two, and there are two active extras and at least eight exact core pivots. Across the two active extras at most two pairs with exact core pivots can have a heavy witness, since $w$ has at most three bare contacts. One active extra reaches at least seven exact core pivots. This gives $q\le2$, contrary to (2).
* With a heavy outsider and $E\ge4$, all extras are active and at least eight core pivots are exact. A heavy outsider with $a$ bare contacts to extras and $c$ to core pivots covers $ac$ such pairs, at most four since $a+c\le4$. If there are two heavy outsiders, each has cost at most seven, so each covers at most two. Across the three extras at most four pairs can have a heavy witness. Some extra therefore misses at most one exact core pivot in its $M$. Again $q\le2$.

This finishes the degree-twelve case.
