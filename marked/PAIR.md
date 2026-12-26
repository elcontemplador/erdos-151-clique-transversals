# Ten vertices avoiding prescribed pairs in a five-clique-free graph

**Working draft.** This is an extension of the two-centre method of [Carlos Ibáñez Sánchez, Part II](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md), which treats four-clique-free graphs.

Let $G$ be a finite simple five-clique-free graph. Free means containing no nontrivial inclusion-maximal clique of **the entire graph** $G$. On $U\subset V(G)$ we may mark some edges of $G[U]$. A selection must avoid taking both ends of a mark. Call the marking admissible if it has at most eight endpoints, at most seven edges and contains neither a triangle nor a cycle of length six, even with chords. Write $M$ for the marks and $S$ for their endpoints.

**Claim.** With an admissible marking the following orders suffice for a free set avoiding the marks. At the last order use at most six marks.

| Free vertices sought $t$ | Order of $U$ at least | Marks at most |
|---|---|---|
| 4 | 9 | 7 |
| 6 | 18 | 7 |
| 8 | 28 | 7 |
| 10 | 41 | 6 |

The order column consists of upper bounds on $R(3,t)$, see the [Ramsey tables](https://www.ramseygraphs.org/) and [Angeltveit](https://arxiv.org/abs/2401.00392) for the last bound. The computer-assisted part is [marks.py](marks.py), using the existing [links13.py](../threshold/links13.py) and python-sat. Sections below specify the checks.

## 1. Minimal obstruction

A certificate for a graph on $U$ carrying all the marks is a triangle-free red subgraph containing all marks and meeting every nontrivial maximal clique of that graph in an edge. A certificate on $G[U]$ gives a free $t$-set avoiding all marks whenever $|U|\ge R(3,t)$, by the Ramsey bound applied to the red graph. Indeed each maximal clique of $G$ contained in $U$ stays maximal.

Suppose the desired free set fails. Choose among spanning subgraphs of $G[U]$ containing the marks a graph $F$ with as few edges as possible without a certificate for its own maximal cliques. Any deletion of one or more unmarked edges allows a colouring red on all marks and hitting all maximal cliques of $F$ that survive whole, since each surviving clique stays maximal.

Every unmarked edge belongs to a maximal clique having no marks. Otherwise delete it and restore it blue. Also its common neighbours in $F$ include a nonadjacent pair. If they form a clique, the edge occurs in a unique maximal clique, and we can restore it blue if there is another red edge there, red otherwise. In the latter case no red triangle arises.

An ordinary vertex is a vertex of positive degree in $F$ outside $S$. It has degree at least eight in $F$, by the first five rows of [the local calculation](../threshold/LOCAL.md), since none of its spokes are marked. In its link an independent set meeting all maximal cliques (even the singleton ones) would always extend a colouring, by putting red just on those spokes. In particular every vertex of that link has two adjacent nonneighbours other than itself. Otherwise that vertex and its nonneighbours are such an independent set.

## 2. At most eight marked vertices

$F[S]$ has a certificate for its own maximal cliques. Indeed in a counterexample on $S$ again minimize the edges, keeping all marks. Every edge belonging to only one maximal clique must be marked and so must every edge whose maximal cliques are already all hit by marks. Thus we can close a proposed subset of the marks repeatedly under these two rules.

The function `endpoint_test` generates all five-clique-free graphs on two through eight vertices without isolates by attaching a minimum-degree vertex, as in the previous local calculation but excluding an extension to a five-clique. The numbers up to relabelling are $1,2,7,22,117,836,10430$. Branch over mark sets covering all vertices. Start with the forced marks and add further marks in increasing order, pruning a prefix if closing it needs over seven marks or a skipped earlier edge. Test every closed admissible set. The counts including different placements on the representatives are $1,1,4,7,20,200,7541$. Begin with the marks red, select any uncovered nontrivial maximal clique and branch on each choice of a red edge of it. Reject a red triangle. Once every clique is hit, the remaining edges may be blue. Each test succeeds.

Hence $F$ has adjacent ordinary vertices. Indeed, if the ordinary vertices were independent, each would need all eight marked endpoints as neighbours. Take the certificate on $F[S]$ and colour the remaining edges blue. Any maximal clique through an ordinary vertex then comes from a maximal clique of $F[S]$ by adjoining it. Such a clique of $F[S]$ has at least two vertices because every endpoint has a mark. This gives a certificate on $F$.

The graph of marks has cover number at most four. On at most seven vertices this follows by $R(3,3)=6$ or inspection for smaller orders. On eight vertices some vertex has degree at most one by the edge bound and can be added to an independent triple among its nonneighbours. In particular any neighbourhood can be cleared of marks by deleting at most four vertices. Since each open neighbourhood is free, the ordinary degree bound proves the case $t=4$.

## 3. Two centres

For $t=6,8,10$ assume the previous row and suppose the present row fails. Choose adjacent ordinary vertices $x,y$ of $F$. All unqualified neighbourhoods here are in $G[U]$. Put
$$
 C=N(x)\cap N(y),\ c=|C|.
$$
An eligible exclusive neighbour of $x$ is a vertex of $N(x)\setminus(C\cup\{y\})$ whose edge to $x$ lies on a triangle in $G$. Write $X$ for all such vertices and $Y$ for the corresponding set at $y$. An exclusive neighbour in $F$ either remains exclusive in $G[U]$ and is eligible by §1, or has become common and is counted in $C$.

We have
$$
 c\ge2,\qquad |X|,|Y|\ge7-c,\qquad c+|X|+|Y|\ge10. \tag{1}
$$
For the last inequality let $s$ count the common neighbours in $F$. The independent-set observation in §1 gives $d_F(x),d_F(y)\ge s+3$. The left hand side is at least $d_F(x)+d_F(y)-2-s\ge9$. Equality at nine would need both degrees eight and $s=5$.

The small check `min_union` excludes that equality. Use the single-link states and the two-ended test of [LOCAL](../threshold/LOCAL.md), without any assumptions on links at other vertices. For clarity, delete just $xy$ and colour the surviving graph. At the $x$ end fix all colours except those on its own spokes, and list the choices of these spokes still satisfying all surviving clauses. Project them to the five common neighbours, giving a nonempty list $A$. Do the same at $y$ to obtain $B$. As $xy$ is absent, any choices at the two ends combine. Each projected choice in $B$ must occur as the opposite spokes in a failed state of the complete $x$ link with this same boundary, or the whole graph would extend. The reverse containment test holds with the ends exchanged. No changed edge is a mark, since both centres are ordinary. Ignoring any additional restrictions on boundary colours only enlarges the lists of failed states. Using all link graphs of order eight, minimum degree two, with no neighbour set a clique, the script finds ten graph and spoke choices with failures and five common neighbours. After grouping by the common graph and colours, none meet both containment tests. This proves (1).

Let $p_x,p_y$ be the minimum vertex cover sizes of the marks internal to $N(x),N(y)$, called visible there. Every subset of either open neighbourhood is free. Consequently $d(x)\le t-1+p_x$, and similarly at $y$. Write $p=p_x+p_y$. We have $p_x,p_y\ge9-t$. Furthermore $|X|\ge 2-(t-9+p_y)$ since at least two neighbours of $x$ in $F$ miss $y$ in $F$, and at most $d(y)-8$ are gained there in $G[U]$. The same bound with the roles exchanged holds for $Y$.

Keep $A\subseteq X,B\subseteq Y$ and optionally $D\subseteq C$ with every member of $D$ incident to an edge of $G[C]$. Remove $N(x)\cup N(y)$ except $A,B,D$, and call the survivors $R$. We have
$$
 |R|\ge |U|-2(t-1)-p+c+|A|+|B|+|D|.
$$
Keep every surviving mark and mark every edge internal to $D$. In each side $A\cup D$ and $B\cup D$, mark enough edges to meet every nontrivial maximal clique of that side. Then a free $(t-2)$-set in $R$ avoiding these marks extends by $x,y$. Indeed, a clique through just one of $x,y$ cannot be a maximal edge since all kept spokes lie on triangles. If larger and maximal, its other vertices form a nontrivial maximal clique of the appropriate side. The edge $xy$ lies on triangles. Every retained common neighbour makes a triangle on $xy$ which extends to a four-clique in $G$, and the marks on $D$ prevent any such four-clique being selected.

Thus we need an admissible marking after keeping at least
$$
 k=g(t)+p-c,\qquad g(6)=1,\quad g(8)=4,\quad g(10)=5 \tag{2}
$$
vertices of $X\cup Y\cup C$. We may delete extra vertices at a cost of one additional kept vertex each. Deletions can be made after a marking is chosen. Every maximal clique that matters and survives the deletions was already maximal in the appropriate neighbourhood, so the same lift works.

## 4. Small choices

An edge of $M$ visible from neither centre will be called extra. All other surviving marks lie inside the respective sides $A\cup D$ or $B\cup D$. Every marked endpoint on the exclusive side lying on a visible mark is eligible since that mark gives a triangle with the centre.

On $0,1,2,3,4$ vertices of a side we can hit the nontrivial maximal cliques, preserving any triangle-free internal marking, with at most
$$
 f(0),\ldots,f(4)=0,0,1,2,4
$$
marks in a triangle-free graph. Indeed a maximal edge cannot be blocked by a red two-edge path. For an untouched maximal triangle the one possible outside vertex cannot block all three edges or the triangle would extend. Add a red edge and repeat. The counts follow by the triangle-free edge bound.

Among any five vertices of a side we can take four needing at most three marks. If the graph is triangle-free, count incidences of edges with four-sets to find a four-set with at most three edges. Otherwise start from a triangle. For either fourth vertex the only way to require four marks is a diamond with its outer four-cycle already marked. Indeed, in a diamond with both triangles untouched, mark their shared edge. With only one untouched triangle there are at most two prescribed edges and one can add an outer edge of that triangle, since it lies on no other triangle in the diamond. When both triangles are already hit, four triangle-free marks require the outer cycle. A triangle with at most one additional edge needs at most three marks. If both fourth vertices fail, they have to see the same two vertices of the triangle or the original marks include that triangle. Remove one of these two common vertices. The remaining star has all its edges marked and the only possible further edge, between the two fourth vertices, extends to a hit triangle.

If $g(t)+p+e\le10$ where $e$ counts the extras, retain only exclusive vertices, of total size $\max(0,g(t)+p+e-c)$. We can first aim at $\max(0,10-c)$ and then restrict. For $c=2$ choose four from each side by the five-vertex improvement. For $c=3$ take four and three, for $c=4$ take three and three, and for $c\ge5$ split as available with at most four per side. These choices cost at most six internal marks with no six-cycle. Delete an endpoint of each extra. This also deals with the empty marking.

## 5. The size calculation

The script loops over triangle-free mark graphs without six-cycles or isolated endpoints, up to relabelling. The two subsets $x',y'$ of $S$ seen by the centres are arbitrary, ordered to remove the symmetry of the two ends. All cover sizes are calculated by choosing a vertex and either taking it or taking all its neighbours. We lower bound $c$ by two and by $|x'\cap y'|$, and by three when a mark occurs in $C$. At $c=2$ the two common vertices would be nonadjacent in $F$, which contains every mark. The upper bound from $x$ is $t-2+p_x-|x'\setminus y'|$, and similarly at $y$. Values $c\ge g(t)+p+e$ need no reserves after deleting an endpoint of each extra. The script skips the simple case in §4 immediately when there is no common mark.

For each remaining row, write $a,b$ for available exclusive sizes. Use all the lower bounds from §§3–4, including every compulsory eligible marked endpoint. By (1) it is enough to take pairs of sizes minimal under those bounds and $a+b\ge10-c$. Increasing either size leaves all previous choices available by ignoring additional vertices. There is a separate check on the one occasion when the sizes have to be exact.

**First size test.** In `nominal` choose $i,j$ exclusive vertices and $d$ common vertices incident with marks in $C$. At $d=0$ the two sides are disjoint. At $d=1$ the sides overlap only at one vertex. Charge $f(i+d)+f(j+d)$ using sides of size at most four, with the five-vertex improvement only for $d=0$. For $d=2$ take the ends of a mark in $C$, charge one less for the double count, and require $i+j+d\le5$. The union is triangle-free because the edge on the overlap was already marked, and has too few vertices for a six-cycle. For $3\le d\le5$ use only common vertices, marking all their internal edges, at most $\lfloor d^2/4\rfloor$ since $G[C]$ is triangle-free.

Spend the excess over (2) to kill extra marks. One may survive if the total bounds on marks and endpoints allow it and either $D$ is empty or at most one exclusive side is used. In the first situation it cannot create a cycle joining disjoint blocks, in the second it must use a vertex outside both neighbourhoods.

**Second size test.** The function `cover_extras` pays for a subset of the endpoints of extras to delete later. If at most one extra remains, it can use the first size test again. One may also declare $D$ empty and disregard any extras incident to $C$.

With $D$ empty, consider the case where the remaining extras form a matching. Put $Z=S\setminus(x'\cup y')$. Choose sizes $i,j$ with $i+j$ equal to (2) plus the cost of the paid subset. With $a-i,b-j$ unused positions, avoid specified endpoints of some matched edges going from the exclusive sides to $Z$, then avoid as many crossing edges between the exclusive sides as the remaining unused positions allow. Each such avoidance costs at most one unused position, even if the endpoint in question is ineligible. A matched vertex in $Z$ incident with an avoided edge ceases to count. The surviving extras cannot make a triangle, and cannot make a six-cycle if there is at most one crossing edge or $i+j\le5$. Edges using $Z$ have a leaf there. Check the two numerical caps. Again, one may make the paid deletions after the choices. Marks removed in this way need never be imposed during the intermediate construction.

## 6. The remaining profiles

For each remaining row take $a,b$ actual eligible exclusive vertices. Include all visible exclusive marked endpoints. For the other marked endpoints on each exclusive side, consider every placement putting as many of them as possible into these slots. If fewer really occur, substitute unmarked vertices for the missing ones. The added formal endpoints were on no visible marks of this side, so this only adds prescriptions on pairs between different sides or involving $Z$. Any such prescription can simply be dropped when restricting to the actual instance. The other slots are unmarked vertices. The function `profile` orders the blocks as $C,X,Y,Z$ and canonicalizes by permutations within blocks.

Use a Boolean variable for each possible edge in $C\cup X$ or $C\cup Y$, identifying common edges. Force the marks there, forbid four-cliques inside either side and triangles in $C$. Introduce possible demands with the following implications.

* A present edge of $C$ is itself a demand. This prevents a selected four-clique on $x,y$.
* A pair in one side meeting its exclusive part may be demanded only if it is an edge with no common neighbour on that side.
* A triple meeting the exclusive part may be demanded only if it is complete on that side.

We need no converse implications. A genuine counterexample can turn on all the actual maximal-clique demands. A maximal clique of the whole graph involving exactly one of the centres requires just such a demand if all its other vertices are retained. The other vertices cannot lie wholly in $C$, since the other centre would extend it.

For a proposed Boolean assignment try each set $R$ of $k+|Z|$ vertices from the profile, using only common vertices incident with a mark inside $C$. Here $k$ is (2), and we include the relevant outside vertices $Z$ in the count to pay for any we discard. Starting from the retained marks, meet all selected demands lying in $R$ by branching on an edge of an unhit demand. Enforce admissibility at every step. Once there is a solution, it may be enlarged greedily to other pairs within the same caps. It is permissible to include absent pairs and finally intersect the prescription with the host edges, since any hit inside a genuine clique survives.

Each such solution forbids a whole class of counterexamples. Add the clause requiring at least one demand in $R$ which the solution does not hit. This excludes the current assignment. Continue until the Boolean system is inconsistent or an assignment with no such solution remains. The latter case is handled separately below.

**Exact-size case.** There is just one profile left at target ten. In zero-based numbering its common vertices are $0,\ldots,3$, its exclusive sides $4,5,6$ and $7,8,9$, with $Z$ empty, $p=6$ and marks
$$
 01,\ 24,\ 35,\ 27,\ 57,\ 38.
$$
All eight endpoints are already present in the five visible marks $01,24,35,27,38$. Thus every one of them is genuine, even though formal extra endpoints were permitted earlier. If either exclusive side is larger than three, include one further eligible vertex on that side. The same test now succeeds in both cases. Otherwise the eight neighbours consisting of the other centre, the four common vertices and the three exclusive ones are all the possible $F$ neighbours of each centre. As the degrees in $F$ are at least eight, all these spokes belong to $F$.

Consequently each side must contain a spanning copy of a possible failed link of order eight, adjoining the other centre adjacent precisely to the four common vertices. Generate all the previous order-eight links and their failed states. Put the vertex of degree four representing the opposite centre in its prescribed place, permuting its neighbours and nonneighbours independently. Keep the copies containing all required marks with those marks red in some failed state. Require the presence of all the edges of at least one such copy at each side. Under these necessary conditions the same test succeeds.

## 7. Conclusion and scope

The size tests and the remaining profile tests verify the transition to each preceding row. The compatible choices lift a free set by two vertices each time. This proves the claim given the stated Ramsey inputs and the finite checks. The claim alone does not settle the clique-transversal problem.

Run `python3 -I -B marks.py` with `python-sat` installed. The code uses CaDiCaL 1.9.5 via PySAT. The number of cuts can vary with the models returned by the solver.
