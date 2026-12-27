# From the two ends of an edge to four vertices

Use [SELECTION](SELECTION.md) and its notation. The goal here is to show that $F$ contains no four-clique. This is stronger than excluding four-cliques from the list of positive requirements. The latter elimination comes first, in §5. We never need to exclude four-cliques in $G$.

A partial solution after removing vertices or edges of $F$ is a colouring without red triangles which hits all positive requirements surviving whole. Such solutions exist after any deletion of an edge or active vertex. Call a boundary at $v$ **realized** if it comes from such a solution on $F-v$. The list of demands at $v$ is denoted by $B$ when exact. Usually we know only a list $P\supseteq B$.

## 1. Two inclusions

Fix the edge $vi$. In $A=F[N_F(v)]$ fix all the colours in $A-i$. Write $C=N_F(v)\cap N_F(i)$ for its pages. Construct two sets of subsets of $C$.

* $X$ consists of the possible red spoke sets from $v$ on $C$, projecting away all other choices of spokes. Omit $vi$ and require only the demands in $P$ **avoiding** $i$. Take a red-independent set in $A-i$ hitting each of those demands that has no red edge. These are demands from the original list, with no new demand made by deleting $i$.
* $Y$ consists of the possible red sets from $i$ on $C$, as the listed failed boundaries of $v$ with this fixed part vary. The invariant is that the list includes all realized boundaries. At initialization take all failures for $P$.

For a fixed partial solution outside $\{v,i\}$, write $X_*$ for the first set using the actual list. Use primes for quantities from the opposite end. The true spoke choices on one side are independent of choices on the other while $vi$ is absent. Indeed every clique through both ends needs that edge and imposes no surviving condition. A red triangle through both ends also needs that edge.

Suppose a realized boundary at $v$ gives $y\in Y$, and remove the spokes at $i$ as well. Then $y\in X'_*$. Replacing the spokes at $i$ in any other permitted way again gives a solution with $v$ missing. Thus $X'_*\subseteq Y$. If $X_*$ is nonempty we obtain a listed boundary at the opposite end, with $X_*\subseteq Y'$. Since $X\subseteq X_*$ and likewise on the other side, a necessary test whenever $X\ne\varnothing$ is
$$
 X\subseteq Y',\qquad X'\subseteq Y. \tag{1}
$$
If the **opposite** list is exact we can additionally require $y\in X'$. With a superset at that end this last condition would be unjustified. A boundary whose $X$ is empty can be left untested at this root.

At every edge there must be some two-sided group satisfying (1). Start with a partial solution deleting only $vi$. Both true projected sets are then nonempty, and both groups are listed. For any test comparing the two sides the identifications used must be allowed to range over all permutations of $C$. The page graphs in $F$ and $G$ and the colours in the former must match. A test may forget some of these requirements as a relaxation.

This argument also proves the transfer used in [eight.py](eight.py) for [SELECTION §1](SELECTION.md#1-minimal-positive-requirements). There we use both lists exact, matching the page graph in $F$, its colours and the single-page demands.

## 2. A critical colouring for each demand

Each actual demand $q$ at $v$ has a colouring of $F$ missing only the corresponding positive requirement. At $v$ call the resulting boundary **critical for** $q$. It is realized, all edges of that requirement are blue, and the red spokes meet all other actual demands lacking a red boundary edge. Each edge of the missed clique has a page red from both ends. Otherwise turning just that edge red would solve the instance.

To compute possible critical flags at a boundary, consider the subsets of $P$ missed by legal red-independent spoke choices, counting demands already hit in the boundary as met. For each compatible choice we can enlarge the selected spokes to a maximal independent set of the red boundary. This only shrinks the missed set. Keep the inclusion-minimal missed sets. An empty one means the boundary succeeds and can be discarded. Otherwise the **union** of the minimal missed sets contains every possible critical demand. Indeed a true critical choice misses just $q$ among actual demands, and a minimal missed subset must still miss $q$ or the solution would extend.

In [links.c](links.c) the routine $\texttt{failures}$ explores all boundaries by branching on an edge colour. Reject red triangles. The partial universal-choice pruning of SELECTION §4 still applies. All edges are considered in this full enumeration. At a failed boundary return the red edge mask in the low 32 bits and the possible critical flags in the high 32 bits. In this part of the proof the graphs have at most twenty edges. All vertex and edge subsets use increasing indices, with edges ordered lexicographically by smaller then larger end.

In [boundary.py](boundary.py) begin at each row with the full potential list. Remove any demand with no critical flag anywhere and repeat. A list no longer covering all positions is impossible. The 18,022 rows yield 17,030 survivors, with 16,675 distinct pairs $(A,P)$ and 9,344,599 failed boundaries over these pairs.

### Computing the projections

For each boundary enumerate independent red spoke sets $S$, initially without a root specified. The nonempty set of still missed demands is updated at each step. For each point $i$ in all missed demands put $S\cap N_A(i)$ into $X$ at that root. The root cannot itself be in $S$. Conversely every legal choice avoiding the root's demands is found this way, since the boundary failed. The routine $\texttt{groups}$ checks that $X$ is constant within each group. It forms $Y$ by grouping on the boundary mask with all edges at that root cleared. In the initial full enumeration $X=\varnothing$ exactly when $\varnothing\in Y$. Indeed an all-blue row from $i$ allows a red spoke $vi$ if the other demands can be met. After filtering we can rely only on $\varnothing\in Y\Rightarrow X=\varnothing$.

There are 99,809,888 records indexed by boundary and root, in 36,346,259 groups. Their fields are $X,Y$ and the red edge set on the page graph of $F$. Each of the former two is a bit mask indexed by subsets on at most six pages.

## 3. Opposite degree eight

First test a possible opposite identifier of degree eight at any root with at least three pages. Require a group on each side satisfying (1), agreeing on the page graph in $F$ and its colours, and allowing the opposite identifier. The test uses only potential lists. To check for **some** meeting of two groups it suffices to keep the distinct projection triples with repetitions removed. Apply the numerical reciprocal tests in [SELECTION §5](SELECTION.md#5-using-information-at-the-other-end). We have 9,436 rows.

Now build an exact catalogue for degree eight. For each such surviving link consider every sublist of its potential demands covering all positions. Require failures and an available critical flag for each demand, computed afresh for that list. Every surviving sublist consists exclusively of two-point demands. Consequently a positive four-clique cannot have a degree-eight vertex. For each rooted catalogue entry keep both page graphs, the page colours, the set of demanded single pages on the edge, the projection pair, and the identifier. All page orders are allowed.

Whenever the opposite degree is forced to be eight, remove any three-point demand containing that position. Use the exact catalogue at that end and the potential list here. For a boundary with $X\ne\varnothing$ require a compatible opposite group satisfying (1), with $y\in X'$. The actual set of single pages demanded there must be contained in the potential set here. Retain the critical flag for a demand through this edge only when such a meeting can include that demand, even if $X$ is empty. This last test uses the solution missing just this demand, so the two true sets are nonempty. The list $Y$ can be shortened as boundaries disappear. Recompute if the potential demand list shrinks. Reinitializing to all failures on the shorter list is safe.

There remain 6,739 rows with 339,996 boundaries. Numerical pruning leaves 6,722 rows with 1,980,987 options and 339,919 boundaries. From here on counts of boundaries are over rows, with multiplicity.


## 4. Other necessary conditions before fixing the lists

### Critical flags at adjacent centres

[critical.py](critical.py) compares a demand at both ends of each of its spokes. A candidate at $vi$ specifies either one or two of the pages, according to the size of the original clique. A true demand has a critical boundary at both ends in a common colouring. Require both page graphs to agree, the same distinguished subset, the same page colours, (1) and the red intersection of §2. To implement the intersection test, merge the possible red projections over all critical boundaries with the same $X,Y$ and page colours for this particular demand. Take the union of the projected red subsets of pages on each side. These two unions must have a page in common. The two subsets witnessing this page may differ. The matching of the two opposite numerical identifiers must be allowed in both directions.

The routine $\texttt{normal}$ minimizes the page data under all permutations, then minimizes the three projection masks among ties. The routine $\texttt{moves}$ lets the other end use all symmetries preserving the page data. All these operations therefore retain a genuine meeting. Discard a demand failing this test on any spoke. Each spoke must have at least one demand, so restrict its opposite options to those supported by some demand. When a potential list shrinks, intersect the old boundary permissions with the failures and possible critical flags computed on the smaller list, renumbering flags. Repeat the numerical tests. Five rounds suffice for the recorded 3,798 rows.

### A third centre

Now label a position by its numerical identifier and its set of allowed opposite identifiers. Two labels can oppose each other only if each allows the other's identifier. For the triangle $vij$ of $F$ let $c$ be the number of vertices extending it to a four-clique in $F$. This equals $|N_A(i)\cap N_A(j)|$, independent of which corner we use as centre.

At opposite positions on $vi$ compare the two lists of labelled pages. Try all permutations matching the two page graphs and at least one possible common demand. For each page $j$ the labels describing $vj,ij$ must have possible opposites occurring together in a link centred at $j$, at adjacent positions with this same value of $c$. This is the relation $\texttt{reach}$. We can use different candidates at different pages. Of 21,187 rooted types with their labelled pages, 3,618,837 ordered pairs pass. After numerical pruning there are 3,645 rows with 889,449 options and 264,232 boundaries.

### Deciding all neighbours of degree eight at once

In [degrees.py](degrees.py), at each position separate opposite candidates of degree eight from all others. Try every choice of which positions have degree-eight neighbours, encoded by a mask. Within each choice apply the numerical lower bounds of SELECTION §§2 and 5. Each surviving mask has its own lists of allowed boundaries and critical flags. No positive four-clique can involve a position assigned degree eight.

At each assigned position use the exact degree-eight catalogue of §3. For each group consider compatible opposite entries as before. In a given mask all colours of an opposite entry's $X'$ must **simultaneously** occur in the current $Y$, and every demand of the opposite entry on this edge must still be a possible demand for that mask here. For a boundary with $X\ne\varnothing$ there must be such an entry with $y\in X'$. For each critical flag on the edge there must be such an entry with $y\in X'$ and including the specific shared demand. This uses the two true nonempty groups for a critical colouring even when the lower bound $X$ is empty.

Update boundary permissions and their critical flags, and make any demand without a flag unavailable. Eliminate a mask if possible demands no longer cover the spokes. In the exact-list version of the same procedure used later, the opposite shared list must agree exactly and **each** demand in the chosen list must retain a critical flag. Only exclusions are made. The program can stop before exhausting these implications.

Take unions over the surviving masks to restrict the row. Repeat the failure tests on any shorter potential list and prune numerically. There are 256,437 masks on 3,585 rows. Keep this table for later tests. Among the rows, 1,080 have a triangle in $A$.

## 5. Exact lists near four-cliques

If $vi$ lies on a four-clique of $F$, the link at **each** endpoint contains a triangle. At the 1,080 rows with such triangles, [families.py](families.py) can compare exact lists across all these edges. In this section a role is a position on such an edge for a given row and a given exact list.

### From potential to exact

Fix $B\subseteq P$ covering the positions. Given a listed boundary let $\mathcal M$ be the inclusion-minimal missed sets computed on $P$ as in §2. The boundary fails for $B$ exactly if every $M\in\mathcal M$ meets $B$. For a failed boundary, missing only $q$ among $B$ is possible exactly when some $M\cap B=\{q\}$. Keep the corresponding critical flags only when also allowed by the earlier tests. These statements follow since every missed set contains a minimal one and every recorded minimum is achieved. This is $\texttt{cases}$ in links.c. Require at least one surviving critical flag for every demand. There are 15,932 lists at 1,048 rows, with 5,292,551 boundaries counted over lists.

### One identification of the pages for all demands

For a role on $vi$ the shared requirements now specify an exact family of singletons and pairs on $C$. With the page graphs this determines the structural data of the role. Enforce the degree masks of §4, excluding a degree-eight participant in a demanded four-clique. Require reciprocal numerical permissions and matching structural data, up to permutation. The surviving 15,566 lists give 48,678 roles. For each, compute the distinct triples $(X,Y,\text{page colours})$ with $X\ne\varnothing$, now using the exact list. This gives 1,025,469 triples counted over roles.

For two roles and a fixed page permutation, try all group pairs with the same page colours satisfying (1). For each $p\in X,r\in X'$ with $p\cap r\ne\varnothing$ see which shared requirements they miss with $vi$ blue. A shared singleton is met if its point lies in $p\cup r$. A pair is met if it meets $p\cup r$ or its internal edge is red. If exactly one shared requirement is missed, mark that requirement as possible for this permutation.

Each actual shared requirement has a critical colouring, hence must be marked for the actual permutation. The colouring and groups may differ between requirements. The permutation must be the same throughout. In $\texttt{column_table}$ this is the intersection over requirements **inside** the loop on symmetries. Fix one structural normalization on one side and enumerate the full remaining symmetry group on the other. Projections are subsets of the pages, so their masks are transported by the induced map on all subsets.

Keep mutually supported options, checking the possibility of a common degree mask for the positions in the row. This leaves 9,720 lists, of which 489 still have a four-clique as a positive requirement. This calculation has used only the necessary colour tests on the shared edges.

### Alternating with the numerical tests

Independently apply [SELECTION §6](SELECTION.md#6-overlaps-charged-to-adjacent-leaves) to the 3,585 rows. This gives 3,068. Restrict exact lists to the new possibilities. At each role require a reciprocal opposite option of a surviving role passing the fixed-permutation test above, and check the degree masks. Take unions of local demand and opposite permissions over the surviving exact lists at each row with a triangle. Keep the other rows in the numerical tests. Repeat the critical-flag and failure tests when a list shrinks, apply numerical pruning and repeat the adjacent-leaf test.

| Round | Lists with positive four-clique before merging | Rows after numerical tests | Rows whose potential list still includes a four-clique |
|---:|---:|---:|---:|
| 1 | 81 | 2,840 | 3 |
| 2 | 70 | 2,834 | 2 |
| 3 | 70 | 2,832 | 2 |
| 4 | 0 | 2,808 | 0 |
| 5 | 0 | 2,808 | 0 |

At this stage 303 rows still have a triangle in $A$, with 4,423 candidate lists. **Every positive clique in the original family must be a triangle.** There may still be a four-clique in $F$ assembled out of edges from other requirements.


## 6. Every four-clique in F must disappear

From here use only two-point demands at each centre. Maintain, for each candidate exact list at a row with a triangle, the possible opposite identifiers at each position, failed boundaries with their critical flags, and masks specifying degree-eight positions.

Recompute failure and critical flags for the exact list, intersect with the prior permissions, and apply the exact version of the degree-eight test in §4. There remain 3,220 lists on 264 rows. The next steps are in [quartets.py](quartets.py).

### Products of projections

Consider again an edge $vi$ on a four-clique of $F$. Both ends have exact lists. For an identification of the pages matching the structural data let $D\subseteq C$ be the set of demanded single pages. For a compatible pair of groups use (1) and matching page colours. For **every** $p\in X,r\in X'$ require
$$
 p\cap r\ne\varnothing,\qquad D\setminus(p\cup r)\ne\varnothing . \tag{2}
$$
Indeed, once a common exterior solution is fixed we may choose these two spoke sets simultaneously. Failure of the first condition permits $vi$ red, failure of the second permits it blue. Either solves the whole instance.

If $D\setminus(p\cup r)=\{j\}$, setting $vi$ blue gives a solution missing exactly the triangle $vij$. Thus the group at $v$ must allow the critical flag for this demand at the boundary with colour $r$ from $i$, and the group at $i$ must allow it at the boundary with colour $p$ from $v$.

Merge groups having identical projections and page colours by taking unions of permitted critical colours for each demand. Reject a group pairing violating (2) or either critical-colour condition. As in §5 the **same** identification must support a critical occasion for each member of $D$, although the group pairing can change. Indeed the solution missing just that demand supplies such a pairing. Require mutual opposite permissions as well.

At each boundary with $X\ne\varnothing$ there must be a surviving pairing with the observed $y$ from $i$ in $X'$. If none exists discard the boundary. Drop a critical flag through this edge if no pairing supports it at that colour. Losing all flags need not discard that boundary. The test only uses boundaries with $X\ne\varnothing$ in these pairings. A true critical occasion at this edge has both sets nonempty because deleting the edge removes the sole failed requirement. Every demand must keep some critical flag. Check the positions forced to have degree eight or forced to have higher degree against the retained masks.

Five rounds of this pair test leave 1,526 lists at 174 rows. Next use five rounds each consisting of up to four pair tests, intersection with row permissions, the exact degree-eight test and numerical updates. When feeding back the exact lists to a row take the **union** of boundary permissions, matching the flags by demand. Use the same merging and adjacent-leaf operations as in §5. Intersect the individual opposite sets with the updated row options. The result is 1,037 lists at 126 rows.

### Four vertices simultaneously

Each triangle in $A$ specifies a four-clique with $v$. Order the four vertices. For each of the six edges, the page set contains the two other vertices of the four-clique. Distinguish these **in order** by the global ordering. Compatibility across the edge now uses the preceding common-permutation test with these two pages matched pointwise. One may fix one representation at one end and run over all ties at the other end, since the permissible reorderings fixing two named pages form a group. The implementation checks symmetry of the resulting permission relation.

At each corner use the three positions in order of the other global indices. For one degree mask record on all three positions the indicated neighbour degrees (eight or higher), the numerical identifier and its corresponding opposite options, and the structural and colour data with the two distinguished pages. All six pairs of these directed records must pass simultaneously, using one corner choice per vertex. The function $\texttt{verify4}$ indexes compatible corners by bit masks. Starting at the first corner choose an option for the second, intersect the remaining two sets of choices with its permissions, then check for any compatible pair between the remaining sets. This tests all six edges.

Try all six orders of the three positions at the first corner. Retain the degree-mask restriction to those three positions only if each can be supported as first in some such ordering. Record also the union of possible opposite identifiers when that position is first. Intersect the resulting conditions over all triangles at a centre. We need only these necessary conditions, so the choices at other corners may change between tests.

Two applications of this four-vertex test leave 819 lists on 44 rows. Repeat the preceding five-round procedure, adding the four-vertex test immediately after the exact degree-eight test whenever lists remain.

| Round | All rows | Rows with a triangle in $A$ | Exact lists after intersecting numerical permissions |
|---:|---:|---:|---:|
| 1 | 2,528 | 23 | 672 |
| 2 | 2,525 | 20 | 572 |
| 3 | 2,523 | 18 | 84 |
| 4 | 2,505 | 0 | 0 |
| 5 | 2,505 | 0 | 0 |

All filtering has preserved every actual row. If $F$ had a four-clique, a vertex on it would have a triangle in its link $A$. This proves that $F$ is $K_4$-free. There still are 574 rows with a triangle in $L$. The [last step](PROOF.md) keeps those rows when passing to a new minimal subgraph.
