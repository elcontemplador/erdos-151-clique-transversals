# Degree thirteen

Continue [the proof](README.md) with $d=13$. References to §§1–5 are to that note.

## 6. Two ways to switch pivots

Now $W$ is empty, $r=1$, and the load rules of §2 apply. A pivot of load two is exact and has its unique exact representative. Every other pivot loses at least one unit, since a strong participant is alone and otherwise there are at most two half-units. Say a pivot is **active** if its load is positive. At a pure pivot positive load means a unique participant $z_p$ having only the bare contact to $p$ and possibly one additional nonbare contact in $S$. We have
$$
B+E+\sum(2-L_s)+7(h-9)\le11.\tag{4}
$$
Call a pure extra of degree thirteen with positive load ready. Every nonready extra costs at least two by degree, nonbare degree or load loss. A nonpure one costs at least five.

Let $h=9$ or $10$ (larger values are impossible). For any pure extra $p$ with a participant, let $t$ count the core pivots and $b$ the other extras not switchable at $p$ using light witnesses. The definition of switchable includes all the other extras, even nonpure ones. Use all the switches after replacing $p$ by $z_p$. The fixed vertices are $z_p$, the $t$ core pivots and the $b$ extras. In the switch lemma notation, $|Y|\ge48+t+b$. Every vertex of $Y$ must fail to join the fixed set, by choosing on each bare edge independently an endpoint missing it. The lemma gives $t+b\ge4$ even if there are more than nine switches, by using only nine.

The union $U'$ of the neighbourhoods of $z_p$ and the $b$ extras has size at most $14+12b$ when $b>0$, since the extras share $v$, and at most thirteen when $b=0$. Each member of $Y\setminus U'$ needs a bare contact among the $t$ pivots or must see the ends of an edge there. Every core pivot contributes at most ten contacts outside $S\cup\{v\}$ (at least two neighbours in $T$), of which at most five are bare. Counting bare contacts twice gives
$$
2(34+t-11b)\le15t\quad (b\ge1),\qquad 2(34+t)\le15t\quad(b=0),
$$
allowing $v$ separately in the latter case. Thus $b=0,1$ need $t\ge6,4$ respectively. For $b=2$ we already know $t\ge2$. If both remaining extras are pure, $t=2$ is impossible. Indeed if both have degree deficit, $|U'|\le36$ so $2(52-36)>30$. Otherwise each of the two remaining core pivots has a bare witness with a degree-thirteen extra in $U'$, by §4. Then only $26$ units remain for at least $52-38=14$ vertices. For $b=3$ we need $t\ge1$.

Here is a second way to make simultaneous changes, for use at $h=9$. Let $C$ be the exact core pivots, $m=9-|C|$. Suppose a subset $M$ of core pivots has pairwise nonadjacent representatives, each individually able to replace its pivot. Use only exact representatives, except that we may also use one strong participant at a further pivot. Write $q=9-|M|$, $U=\bigcup_{p\in P}N_G(p)$ and $\sigma=49-|U|$. Since all four neighbourhoods contain $v$, $\sigma$ is the sum of the four degree deficits and the savings in that union from overlaps outside $v$. Every vertex outside $S$ and these representatives must fail to join $S\setminus M$. Indeed, if some $x$ could join it, retain each pivot missing $x$ and replace every one seeing $x$. Exact replacements miss $x$ and have no retained contacts. A strong participant with a bare spoke misses $x$ too. If the strong participant sees $x$, any clique through the participant and $x$ extends by its removed pivot since all retained contacts of that participant see the pivot. Cliques through representatives without $x$ are handled by independence of the representatives and individual replacement.

There are at least $51+q$ vertices to block. At $q=0$ this is impossible since $|U|\le49$. At $q=1$ the last core pivot needs at least $3+\sigma$ bare contacts outside $U$ and has at most five bare contacts in all. In particular this is impossible for $\sigma\ge3$, or for $\sigma\ge2$ if a full-degree pure extra gives a witness in $U$ with that pivot. For $q=2$ let $R$ be the sum over the two remaining pivots of their numbers of bare neighbours in $U\setminus\{v\}$ outside $S$. The weighted count gives
$$
2(4+\sigma)\le30-2R,\quad\text{so}\quad \sigma+R\le11. \tag{5}
$$
Whenever a full-degree pure extra exists, $\sigma\ge2$ even if another extra is nonpure. Indeed at least two of the other three extras need witnesses with it, since two cannot both have $v$ as sole bare neighbour in its neighbourhood. This also applies if the two witnesses coincide. When every extra is pure of degree thirteen, at least four pairs of extras must have witnesses. If all witnesses are light then $\sigma\ge4$ and $R\ge8$, ruling out $q=2$.

### Sharing a bare neighbour

At $s\in C$ let $J_s$ consist of the extras having light witnesses with $s$. All the following outsiders are bare neighbours of $z_s$:

* the representatives of active pure extras in $J_s$,
* light witnesses for pairs of extras in $J_s$.

For the first assertion take a light witness for $p,s$. Drop $p,s$ and insert the witness and the two representatives. The witness misses both by shared bare neighbours and retains at most one nonbare contact. Since $z_s$ has no retained contacts, the insertion works unless the representatives are joined by a bare edge. For the second, given such a witness $w$ for $p,p'$, remove $p,p',s$. Insert light witnesses for $ps,p's$, together with $w,z_s$. Each of the two former witnesses misses the other and both latter vertices by a shared bare neighbour. All three witnesses have at most one retained contact, nonbare. The exact representative has none. Thus $wz_s$ must be bare. Consequently all displayed outsiders are independent and can replace $J_s$ together. They are distinct except for explicitly repeated choices of a witness, since each light witness has exactly two bare contacts. In particular their number cannot exceed $|J_s|$. The same observation works for any subset of $J_s$ using only its own representatives and internal witnesses.

Call $x$ heavy if $k(x)\ge6$ and give it weight $\lambda_x=\lfloor(k(x)-4)/2\rfloor$. Put $L=\sum_{\rm heavy}\lambda_x\le\lfloor E/2\rfloor$. Such an $x$ has at most $2+\lambda_x$ bare contacts. When several active pure extras have pairwise nonadjacent representatives, a heavy outsider with $a$ bare contacts among them has $a\le1+\lambda_x$. Otherwise, after removing these $a$ extras, it would have at most one retained contact, nonbare, and could join together with all $a$ representatives.

We shall also use the following fact when two ready extras $p,p'$ have nonadjacent representatives. If a heavy outsider $x$ of cost at most seven has bare edges to $p,p'$ and $s\in C$, then at least one of $z_p,z_{p'}$ has a bare edge to $z_s$. Drop all three pivots. Unless such a bare edge exists, the three representatives can be added together with $x$, which misses them and retains at most one nonbare contact. We say an extra reaches $s$ if its representative sees $z_s$ by a bare edge. The exact core representatives reached by any one extra are pairwise nonadjacent and can be used as $M$. A ready extra always reaches $s$ if the pair has a light witness.

## 7. A necessary number of heavy neighbours

For an active pure extra $p$, let $j_p$ be the number of heavy outsiders with a bare edge to $p$ and let $L_p$ be their total weight. For this paragraph assume all extras are pure. In the independent neighbourhood $N_G(p)$ remove $v$ and these $j_p$ outsiders, and write $K$ for the remaining set. All $t+b$ nonswitchable pivots have only nonbare contacts in $K$, since a bare contact there would give a light witness. Thus an independent subset of them can be added to $K$. Write $\alpha_t$ for the independence number on the $t$ core pivots, so
$$
\alpha_t+b\le1+j_p+\delta(p). \tag{6}
$$
Also, for a ready $p$ the $t$ pivots need bare neighbours among the $j_p$ outsiders, and at most one of them can have any prescribed sole bare neighbour there. Hence the number of bare incidences from these outsiders to those $t$ pivots is at least $2t-j_p$, and at most $j_p+L_p$.

One boundary case is useful. If $b=2$ and $j_p+\delta(p)\le2$, (6) and $t\ge3$ force equality, $t=3$ and the three core pivots form a triangle (the link is four-clique-free). The set $K$ has size ten. At least seven of its members are the separate light witnesses for the switchable pivots and an eighth is $z_p$. Each of these eight has at most one contact among the three nonswitchable core pivots. Yet each pair of the three requires a member of $K$ forming a maximal triangle with that pair. Otherwise the pair and both unswitched extras can join $K$. The extras miss all original pivots, $K$ is independent, its cross-contacts here are nonbare and the pair itself has $v$ as a common neighbour. No one vertex of $K$ can provide maximal triangles for two pairs, since it would extend them by the third pivot. This needs three further members of $K$, impossible.

For clarity, these bounds give two consequences.

1. For a ready $p$, $j_p\le2$ leaves only $b=0,1$ by (6) and the boundary case. At $b=0$, $t\ge6$ needs $2t\le2j_p+L_p\le9$, impossible since $L\le5$. At $b=1$, $t\ge4$ needs $L_p\ge4$ and at least six core incidences. In particular every ready extra has $L_p\ge3$ regardless of $j_p$.
2. An active pure extra of degree twelve needs a heavy neighbour by a bare edge. More precisely if $j_p\le1$, then again only $b=0,1$ are possible, so $t\ge4$. At most three core pivots have no witness at all by §4. At least one of the $j_p$ heavy outsiders must therefore witness a core pair with $p$.

For $h=10$ the budget after paying for $h$ is four, so all three extras are pure and at least one is ready. Here $L\le2$, impossible by consequence 1. Henceforth $h=9$.

## 8. Nonpure extras

Write $c$ for the number of ready extras and $a_0$ for the number of nonpure extras. Then
$$
m+2L\le m+E\le 3+2c-3a_0. \tag{7}
$$
With two nonpure extras both others must be ready and $E\le1$, so all nine core pivots are switchable at a ready extra. Three nonpure extras already exceed the budget.

Suppose $a_0=1$, so $m+E\le2c$. If $p$ is ready then $j_p\ge2$ even here. Otherwise at most one core pivot is nonswitchable since core pivots need bare witnesses and cannot share a sole one. This requires $t=1,b=3$ by $t+b\ge4$. Remove $v$ and the single heavy neighbour of $p$ from $N_G(p)$. The two other pure extras and the one core pivot form an independent triple that can be added together, impossible.

The case $c=1$ is impossible since $j_p\ge2$ would give $E\ge4>2c$.

If $c=2$, there are exactly two heavy outsiders, both of cost six and both touching both ready extras by bare edges, and $m=0$. Some exact core pivot has light witnesses to both extras, so the two representatives are independent. Of the nine exact core pivots each extra can fail to reach only those served by these two heavy outsiders. Each heavy outsider accounts for at most one failure across both, by the three-pivot exchange above. Thus one reaches at least eight and $q\le1$, impossible.

For $c=3$ there are either two or three heavy outsiders. With two, both see all three ready extras by bare edges. There is a common exact core pivot with light witnesses to all three, since $m+E\le6$ and at most one core pivot can be touched by these heavy outsiders in addition to the three extras. Independence of the representatives then requires both heavy outsiders to have weight at least two, exceeding $L\le3$. With three, all have cost six and $m=0$. Again some core pivot has light witnesses to all three, since each heavy outsider accounts for at most two affected core pivots. Thus no heavy outsider has more than two bare contacts to the ready extras. Since each ready extra needs at least two such outsiders, each of the three has exactly two ready contacts. As for $c=2$, at most three failures in total give $q\le1$ for some extra.

Finally if $c=0$ we have $m=E=0$. Each pure extra is either inactive of full degree or active of degree twelve. The nonpure extra $u$ must have $uv$ bare, since otherwise an internal incidence at a core pivot opposite $u$ would be available beyond $2e$ in the accounting (the other extras are pure). This would exceed the tight budget $5+3\cdot2=11$. All extras therefore miss all other pivots. An active degree-twelve extra has $t\le3$, so $b\ge2$. Remove $v$ from its independent neighbourhood. Any two of the $b$ extra pivots with no witnesses can be added together with a core pivot having no witness, so $t=0$, contradicting $t+b\ge4$. Hence all three pure extras have full degree. Some pair has a light witness which is a bare neighbour of every exact core representative, giving $q=0$.

## 9. All extras pure with at least one ready

Here $a_0=0$ and $c>0$. By consequence 1 we have $L\ge3$, so $c\ge2$ by (7). In fact every ready extra has $j_p\ge3$. Otherwise $b=1$ and the $j_p\le2$ heavy outsiders at $p$ have weight $L_p\ge4$, forcing $c\ge3$. They have at most $j_p+L_p\le7$ bare contacts beyond $p$ and at least six go to core pivots. At least one of the other ready extras has no bare edge to any of these heavy outsiders, leaving total weight at most $5-4=1$ for it, impossible.

Let $H_0$ be the number of heavy outsiders. There are at least $3c$ bare incidences from them to ready extras and at most $2H_0+L\le3L$ bare incidences overall. Thus $L\ge c$, and as $L\le c+1$ at most three core pivots are affected. At least $9-m\ge6$ core pivots are exact by (7). Some exact pivot has light witnesses to every ready extra, so their representatives are independent. The resulting bound on the number of ready contacts at each heavy outsider gives
$$
3c\le H_0+L\le2c+2 .
$$
Hence $c=2$, $L=H_0=3$, $m\le1$, and all three heavy outsiders have bare edges to the same two ready extras $p,p'$. Each has cost at most seven.

The other two extras are inactive of full degree or active of degree twelve, as there is at most one unit left above the cost of two at each. An active degree-twelve extra must be incident by a bare edge to some heavy outsider by consequence 2 of §7. Here this is impossible. To see this, choose an exact core pivot with light witnesses to both ready extras and to this active degree-twelve extra. There are at least eight exact pivots, at most three touched by heavy outsiders, and at most three exceptions for the degree-twelve extra. Their three representatives are independent, so a heavy outsider of weight one cannot touch all three by bare edges. This contradiction proves that the two others, say $u,u'$, have full degree.

Each of the three heavy outsiders can account for at most one failure to reach an exact core pivot across $p,p'$, by the three-pivot exchange. Hence one of the two reaches all but at most one exact pivot. If $q\le1$ we are done, so assume $q=2$. Then at least two of the heavy outsiders have a bare contact to the core, since each ready extra must have a failure. Thus $R\ge6$ in (5), since the only coincident witnesses at a core pivot can be for $p,p'$.

We have $\sigma\ge6$. The three common heavy outsiders of $p,p'$ give three savings. If none touches $u,u'$ by a bare edge, those two require at least three further pair witnesses (each needs two other extras), all light and distinct. At most one of the three heavy outsiders can touch $u$ or $u'$, since two are already bare to core pivots. If the third touches $u$, that gives another saving and $u'$ still needs two distinct light witnesses. The case with $u'$ in place of $u$ is identical. This contradicts (5).

## 10. No ready extra, all pure

Now $m+E\le3$. If there is no heavy outsider, consequence 2 excludes active degree-twelve extras. At least three of the four extras must therefore be inactive of full degree, since any other extra costs at least four. Some pair of these three has a light witness, giving a common bare neighbour of all exact core representatives. We may use $M=C$. For $m\le1$ this is impossible by the union bound ($\sigma\ge2$ and there is a full-degree extra). For $m\ge2$ all four extras have full degree since otherwise $8+2+m>11$. The case $m=2$ is now excluded by (5).

If $m=3$ then $E=0$ and each nonexact core pivot has load one. Fix the light witness $w$ between two full extras $p,p'$ given above. It is a bare neighbour of every participant at every core pivot $s$, even nonexact. Indeed use the same insertion as for $J_s$ with any one such participant in place of $z_s$. The witness $w$ has no retained contact because $k(w)=4$, the two switches at $s$ miss the participant and $w$, and the participant can individually replace $s$. Thus two participants at the same pivot would be independent and could both replace it, impossible. Each load-one pivot must have a single strong participant. Add one such pivot to $M$, obtaining $q=2$ and again contradicting (5).

It remains to consider one heavy outsider $x$, of cost six or seven. Then $m\le1$ and every extra is either inactive of degree thirteen or active of degree twelve. By consequence 2 every active one needs $x$ as a witness with a core pivot, so at most two are active. If there are one or two active extras, take a member of $C$ having light witnesses to all four extras. Indeed among the at least eight exact pivots, for two active extras there are at most six exceptions without a witness and at most one more through $x$. For one active extra the bounds are three and two. Thus $J_s=P$ for this choice.

Each active extra has $t\ge4$ and $b\le1$ by consequence 2 and its proof, so it has at least two light pair witnesses with other extras. In the case of two active extras, each full-degree extra also needs two light pairs, as $x$ already touches both active extras and a core pivot. This gives at least four light pair witnesses, in addition to two representatives, impossible at $J_s$. In the case of one active extra, at most one pair can use $x$, and that pair must contain the active extra. Thus the four extras need at least $2+1+2+2=7$ incidences of light pairs and hence four light witnesses. Together with one representative this again exceeds four.

Finally suppose all four are inactive of degree thirteen. If $x$ touches at most one extra by a bare edge, some pair of the other three has a light witness giving $M=C$. If it touches no core pivot by a bare edge, all core witnesses are light and some extra pair has a light witness since at least four pairs need witnesses and $x$ can cover at most three. This again gives $M=C$. The only remaining case is two extras and one core pivot touched by $x$ via bare edges. Now at least three extra pairs have light witnesses and we can use all of $C$ except possibly that one core pivot. Thus $q\le2$. At $q=2$ we have $R\ge7$. We have $\sigma\ge4$ from the pair witnesses. If the two extras touched by $x$ also have a light witness together, then $\sigma\ge5$ and (5) is impossible. Otherwise each of the two untouched extras still needs two light pair witnesses. If they have a light witness together we get $M=C$ from that pair alone. If not, all four cross pairs need light witnesses, giving $\sigma\ge5$ and the same contradiction.

This concludes the proof for $n\ge73$.
