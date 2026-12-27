# Avoiding paths in graphs without a five-clique

**elcontemplador · Research draft for [Erdős 151](https://erdosproblemaday.com/problem/151) · 27 December 2026**

This note extends the two-centre argument of [Carlos Ibáñez Sánchez, Part II](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md), via [PAIR](../PAIR.md). The application in mind is the choice of exterior vertices at several leaves of a common centre. All graphs are finite and simple.

**Marked selection lemma.** Let $G$ have no $K_5$. Within $U\subseteq V(G)$ mark edges of $G[U]$. We seek a set of size $t$ in $U$ containing neither a marked edge nor a nontrivial inclusion-maximal clique of **the entire graph** $G$.

1. For $t=8$ and $|U|\ge28$, allow at most eight marks on at most eight endpoints, containing no triangle or six-cycle, except for the two degree lists $(1,1,2,2,2,2,3,3)$ and $(1,2,2,2,2,2,2,3)$. Degrees here ignore isolates.
2. For $t=10$ and $|U|\ge41$, in addition to the marks of PAIR, allow
   $8,54,522,333,432,433,442,22222$.
   Each digit denotes the order of one vertex-disjoint path component of the marking. Also allow a six-cycle alone if neither of its alternating triples is a triangle of $G$.

The ten-set families together are closed under vertex deletion, ignoring isolates. They do not require induced paths. The eight-set family is closed under arbitrary mark deletion. We use the Ramsey bounds of [PAIR](../PAIR.md) at the same thresholds as there. This is a finite auxiliary result and does not resolve the clique-transversal question.

## 1. A minimum obstruction and its marked core

Write $M$ for the marks and $S$ for their endpoints. A certificate on a graph containing $M$ colours all marks red, has no red triangle and meets each nontrivial maximal clique in a red edge. A certificate for $G[U]$ suffices by the Ramsey bound for the red graph. Assume a selection cannot be made, and take a spanning subgraph $D$ of $G[U]$ with the fewest edges among those containing all marks and lacking a certificate for their own maximal cliques.

We recall three facts from PAIR §§1–3. Each unmarked edge has two nonadjacent common neighbours and belongs to a maximal clique with no marks. Each positive-degree vertex outside $S$, called ordinary, has degree at least eight in $D$. If $x,y$ are adjacent ordinary vertices then
$$
d_D(x)+d_D(y)-2-|N_D(x)\cap N_D(y)|\ge10.
$$
The last fact uses a two-ended colouring test in the equality case at nine. These statements use no bound on the number of marks.

**The graph $D[S]$ has a certificate.** In a counterexample minimize its edges again. The same two conditions on unmarked edges apply. For the six-cycle there is no triangle with no mark, since a triple avoiding its six marks must be alternating. For the eight-set case, PAIR handles at most seven marks. Generate the 44 additional inputs by the minimum-degree recursion of [LOCAL](../../threshold/LOCAL.md), excluding isolates, triangles, six-cycles and the two stated exceptions.

For each of those inputs and each of the eight path lists, use [endpoints.py](endpoints.py). This uses a Boolean solver for possible hosts and another for red edges. The following description also specifies the cuts independently of any model order.

* Require the marks and forbid $K_5$. Each unmarked host edge must admit a pair of nonadjacent common neighbours. The possible demands are triangles and four-cliques with no mark. An active demand must be complete, and a triangle may be active only if it does not extend to a four-clique. Every unmarked edge must occur in an active demand.
* A possible counterexample has at least one demand because the marks themselves are triangle-free. Seek a triangle-free red graph on the complete set of pairs that contains the marks and hits all currently active demands. Greedily enlarge the red graph, always avoiding triangles.
* A counterexample must activate a demand missed by this red graph. Indeed restrict the colouring to the actual host, keeping every red hit in a genuine clique. Add that condition and repeat. The host solver runs out of models in each test. The cut counts for the paths in the listed order in our run were 8, 32, 46, 64, 46, 201, 178 and 185.

If the ordinary vertices are independent, a vertex $x$ among them sees a subset $T\subseteq S$ in $D$. When $|S\setminus T|\le1$ we can extend **any** certificate of $D[S]$ at $x$. If one vertex $w$ is omitted, give $x$ the red spokes of $w$ on $T$. Otherwise take all spokes blue. A red triangle would copy one at $w$. Every blue maximal clique on $T$ must extend by $w$ and then has a red edge to $w$. Here singleton cliques cause no difficulty since each spoke has at least two common neighbours. The same argument applies to any ordinary vertex with no ordinary neighbour. This settles independent ordinary vertices when $|S|\le9$. For ten marked vertices we will use a simultaneous choice of the core certificate in §5.

## 2. Two adjacent ordinary vertices

Take any ordinary edge $xy$ in $D$. Use the actual neighbourhoods in $G[U]$. Let $C$ be the common neighbours and $X,Y$ the eligible exclusive neighbours, excluding the centres themselves. Eligibility means that the spoke lies on a triangle in $G$. Write $c=|C|$. Then
$$
 c\ge2,\qquad c+|X|,c+|Y|\ge7,\qquad c+|X|+|Y|\ge10.
$$
Let $p_x,p_y$ be the minimum cover sizes of the marks inside the respective neighbourhoods and put $p=p_x+p_y$. The neighbourhoods are free, so their sizes are at most $t-1+p_x,t-1+p_y$.

Follow PAIR §§3–6. After the neighbourhood deletion it is enough to keep
$$
 k=g(t)+p-c,\qquad g(8)=4,\quad g(10)=5,
$$
vertices from $X\cup Y\cup C$ with suitable new marks. Apply the preceding selection at level six or eight, respectively, and adjoin $x,y$. For level six we use PAIR as written. The size tests $\texttt{nominal}$ and $\texttt{cover_extras}$ retain the old cap of seven. They use sides of order at most four, or only common points, and the same bounds on where an extra crossing edge can occur. These sufficient tests depend on triangle-freeness of the initial marks. They also work on the cycle input because the sizes and placement rules in those tests preclude any retained six-cycle. In the matching shortcut of $\texttt{cover_extras}$ with a nonpositive target, the only surviving marks when no eligible vertices are kept have both ends in $Z$. Five disjoint pairs here would require all ten endpoints in $Z$ and the marking $22222$. The initial disjointness test already accepts that assignment since $5+5=10$. The number of marked endpoints enters through the actual sets in the profiles. The bound of four on the cover of the entire marking in PAIR §2 was for the four-set base case and is not needed here.

At level eight [profiles.py](profiles.py) uses the old size enumeration through eight input edges, even including the two excluded lists in this step. There are 6,056,628 size tests, 624 detailed placements and 342 distinct profiles. At level ten enumerate assignments of marked endpoints to four classes, according as they see neither, only $x$, only $y$ or both. Reduce by reversing paths, permuting equal paths and interchanging the centres. For the cycle the same path reflection is still valid. Use all the bounds of PAIR §5.

In a detailed placement write $A,B$ for the chosen subsets of $X,Y$ of sizes $a,b$, and $Z$ for the marked points seeing neither centre. Include every endpoint incident with a mark visible on its own side. Fit as many remaining marked endpoints as possible into the chosen slots, trying all possibilities up to permutations in blocks. Some of these may be formal replacements of unmarked vertices. Dropping their extra prescriptions later can only help. A formal mark of this kind never lies inside $C\cup A$ or $C\cup B$.

The test in [window.py](window.py) uses the possible host and the possible demands of PAIR §6. It may keep any common point with a neighbour in $C$, as the triangle on the two centres then extends. The solver variable for this permission is the disjunction of its incident edge variables in $C$. All selected edges within $C$ must be marked. Seek a choice of $k+|Z|$ vertices in $C\cup A\cup B\cup Z$, preserving the marks there and hitting every active demand it contains. The output cap at level ten is now the full family in part 1 of the lemma. This family is hereditary under mark deletion, so the branching test can stop at the first inadmissible partial marking. A successful prescription excludes every model where these same common vertices are permitted and all demands on the chosen set are hit. The cut is the disjunction of the negated permissions and the demands still missed.

Increasing either exclusive size preserves an unfiltered success for all placements at the smaller sizes. When a profile fails this test we run the additional necessary conditions of §3 **only for the exact eligible sizes**, then also test the two one-sided enlargements. For those we return to the original assignment of the marked endpoints and regenerate all placements. This accounts, for example, for a previously omitted endpoint now occupying a new slot. Stop a branch at the neighbourhood size bound or once every profile at the current sizes passes without the additional conditions.

## 3. Testing both ends together

The extra test $\texttt{insert}$ is used only for the full eligible sides $A=X$ and $B=Y$. We give the certificate argument for its necessity. The constraints can admit additional models without weakening an exclusion.

Take a certificate of $D-xy$. The remaining spokes of $x$ and $y$ are all inside the two sides. Introduce variables for the possible edges of $D$ within each side, including the spokes to its centre, and for their colours in that certificate. Require presence in the host, require the visible marks and give them red. Use shared variables for common edges. The link at $x$ has vertex set $N_D(x)$, including $y$. An edge of the link must be present in $D$ and have both ends in that set. Do the same at $y$. Thus the neighbours of $y$ in the first link and of $x$ in the second are exactly
$$
 P=N_D(x)\cap N_D(y)\subseteq C.
$$
Require the vertex and minimum-degree bounds at both links. Impose absence of red triangles there and with the surviving spokes. Require a red edge in each maximal clique through $x$ in $D-xy$, and similarly through $y$. These are precisely the spoke tests on maximal cliques of the first link with $y$ removed and the second with $x$ removed. It suffices to impose the tests for pairs and triples.

In the complete first link consider all possible red spoke sets at $x$. Each must either use both ends of a red link edge or miss a maximal link clique whose every edge is blue. Otherwise just recolour those spokes, including $xy$, and obtain a certificate for $D$. These tests are Boolean clauses, one per subset of the potential neighbours. Extra positions not present in the link do not contribute. A pair in the link is maximal if it has no common neighbour there and a triple forming a triangle is automatically maximal. Each vertex of the link has at least two neighbours. The implementation needs only the forward implications from a variable claiming a missed maximal clique.

We also impose a joint test. Vary all the spokes of $x$ except $xy$, holding fixed the colours between its other neighbours. A choice is weakly legal if it uses no red link edge twice at its two ends and hits each all-blue maximal clique in the original link that omits $y$. Record the choices on the common set, and similarly at $y$. These lists are nonempty because of the starting certificate. Any two such choices combine for the original requirements that avoid $xy$. Indeed a triangle or clique using both centres would have to contain $xy$. For each pair $I,J$ of choices projected to $P$ we must therefore have both
$$
 I\cap J\ne\varnothing,\qquad
 \text{some all-blue maximal clique of }D[P]\text{ misses } I\cup J .
$$
Otherwise restore $xy$ red in the first failure or blue in the second. The maximal cliques here include isolated vertices. The graph $D[P]$ has no triangle. The code indexes choices first by subsets of $C$ and intersects with the actual common set when using them.

## 4. The other ordinary neighbours

Here is the output of the profile tests. The first numerical column counts distinct profiles failing without the exact-side test, including those from enlargements. The next column retains only failures with both sides of their actual sizes.

| Marking | Before §3 | After §3 | After §4 |
|---|---:|---:|---:|
| Six-cycle | 0 | 0 | 0 |
| $8$ | 2 | 0 | 0 |
| $54$ | 17 | 0 | 0 |
| $522$ | 4 | 0 | 0 |
| $333$ | 1 | 0 | 0 |
| $432$ | 4 | 0 | 0 |
| $433$ | 41 | 4 | 0 |
| $442$ | 81 | 7 | 4 |
| $22222$ | 1 | 0 | 0 |

All eleven survivors have $c+a=c+b=7$ and all ten marked endpoints represented. Every ordinary edge therefore has both ends of degree eight in $D$. **Every eligible exclusive spoke and every common spoke is present in $D$** at both centres. In particular every common vertex is common in $D$ as well. In $442$ the ends of the unique two-vertex path are both common in every profile, and their edge is marked. Three ordinary vertices forming a triangle together with these same two vertices would give a $K_5$. Discard any such profile with an unmarked common point. For $433$ all common points already belong to $S$.

Now fix the labels of the ten marked vertices. For each set of marked points seen in $G$ by a centre, list all common sets in the surviving profiles with that same set of points seen. Use both ends, either orientation of every marked path and any permutation of equal paths. This works also for formal replacements. All ten endpoint labels are present, so the assigned classes give the actual incidences with the centres in $G$, even if a slot holds an unmarked substitute for an ineligible point.

Suppose $w$ is an unmarked vertex on the exclusive side at $x$, occupying such a slot or one with no assigned mark. It is an ordinary neighbour in $D$. The common set for $x,w$ must occur on the corresponding list. Inside $C\cup A$ the neighbours of $w$ in $G$ are precisely this set, and the same holds in $D$. Indeed each such neighbour is common to $x,w$. In the converse direction each common point lies on a triangle with $x,w$, hence is present among the eligible and common spokes at $x$, and $y$ is not a neighbour of $w$. These common points cannot be unmarked substitutes.

The routine $\texttt{narrow}$ first adds this list constraint only for the unlabelled slots. This is necessary even if some optional slots are substitutes, since the argument used no constraints at such substitutes. For a surviving profile, it also tries every nonempty subset of the optional slots as unmarked substitutes. All such trials fail. There remain only four profiles, all for $442$ with $(c,a,b,|Z|)=(4,3,3,0)$, with real marked vertices in all slots. Hence every surviving ordinary edge is an isolated edge of the graph induced by the ordinary vertices. This leaves the possibility of several such pairs and several single vertices at the same time.

## 5. A simultaneous certificate

Take $|S|=10$. It suffices to find a certificate on $D[S]$ that permits every possible component of ordinary vertices to be added separately. The choices then work simultaneously. There are no edges in $D$ between different such components. Isolates of $D$ are immaterial and every nontrivial maximal clique wholly in $S$ remains maximal on $S$.

We use a record $(H,W,R)$ consisting of a domain of pairs on $S$, the exact set $W$ of edges present there and the set $R\subseteq W$ coloured red. Its meaning is a possible failure to extend. The list depends on the marking. Both absence and presence matter. The construction in [cores.py](cores.py) is as follows.

**Single vertex.** By §1 only a neighbourhood $T$ of size eight requires work. Take $H=\binom{T}{2}$. Generate all four-clique-free links on eight vertices of minimum degree at least two with no vertex whose neighbourhood is complete. These necessary conditions hold by §1. Generate their failed states exactly as in [LOCAL](../../threshold/LOCAL.md), requiring no red triangle and the absence of a legal red spoke set. Embed every such coloured link on $T$ in every way containing the marks there in red. In $\texttt{embeddings}$ assigning a vertex after some of its marked neighbours restricts its images to their red common neighbours. All injections meeting these rules are tried. Record the resulting edge and red sets.

**Ordinary pair.** Use the four profiles of §4. Set
$$
 H=\binom{C\cup A}{2}\ \cup\ \binom{C\cup B}{2}.
$$
Each side consists of seven actual marked vertices. The common graph has no triangle. Given a core certificate, there exists a weakly legal spoke choice on each side. In fact every four-clique-free link on seven vertices admits spokes for any triangle-free red boundary by the direct check $\texttt{seven}$, including singleton demands and with no minimum-degree restriction. Meeting the maximal cliques after removing the opposite centre suffices for weak legality.

If the pair fails, **any** such choice on the second side makes the complete first link a failed state, with the opposite centre in the degree-four position. Otherwise the resulting first-side spokes, including the edge of the pair, would complete the pair. The reverse implication with sides exchanged is equally necessary. Thus start again from the failed eight-vertex links. At each degree-four position retain the coloured graph on the other seven vertices, computing all weakly legal spoke sets there projected onto the four common vertices. Try all labellings of the common vertices and all permutations of the three exclusive vertices independently at the two ends. Require the visible marks red and equality of the coloured common graph. A record is needed only if no pair of projected choices can be joined, by the two tests in §3.

**Reduction by permutations.** The group is generated by reversals of paths and permutations of equal paths. For single vertices we need only one representative of each orbit of eight-sets, since we already try all labellings within a fixed eight-set. For ordinary pairs we retain every image. For each domain we keep all distinct records and restore all images before the simultaneous test.

**Checking the core.** If the host on $S$ has no domain on which its edges equal the edge set of a record, take any certificate from §1. Otherwise choose one such domain and edge set. It suffices to use one representative $(H,W)$ up to the group, forgetting the red set. In [close.cpp](close.cpp) start with $W\cup M$ and vary all pairs outside $H\cup M$ freely. Skip graphs containing $K_5$. For each remaining graph $B$ find a triangle-free red set $R_0$ containing the marks and meeting every nontrivial maximal clique, subject to
$$
 R_0\cap W'\ne R'\quad\text{for every record }(H',W',R')\text{ with }B\cap H'=W'.
$$
All domains apply here. To find the applicable records, first group by agreement on the pairs already fixed and then distribute to every assignment of the remaining bits consistent with that record.

Start at the marks. At a missed maximal clique branch on adding any edge of it. If all cliques are hit but an applicable forbidden record is matched, any successful enlargement must add some edge of $W'\setminus R'$. Branch on all of them. Reject red triangles throughout. A successful leaf is a core certificate extensible simultaneously to every actual component. The program finds one at every tested host.

| Marking | Records | Initial $(H,W)$ | Completions | Containing $K_5$ |
|---|---:|---:|---:|---:|
| $433$ | 419,316 | 13,287 | 217,186,304 | 7,363,307 |
| $442$ | 696,660 | 19,316 | 247,020,544 | 8,823,784 |
| $22222$ | 3,689,160 | 439 | 16,515,072 | 418,338 |

Completions count visits with repetitions. The simultaneous certificate contradicts the choice of $D$. Together with the two-centre selection at the smaller level this proves the lemma.

## Reproduction

Run the earlier [PAIR checks](../PAIR.md) first. Use a little-endian machine, Python 3.10 or later with $\texttt{python-sat}$, and a C++17 compiler supporting the usual GCC or Clang bit-count builtins. The C++ program uses ordinary bit loops unless compiled with BMI2. From this directory run

~~~sh
c++ -std=c++17 -O3 close.cpp -o close
python3 -I -B check.py
~~~

On Windows name the executable $\texttt{close.exe}$. The wrapper regenerates all the records in a temporary directory. Intermediate cut counts and times can vary with the solver version and hardware.
