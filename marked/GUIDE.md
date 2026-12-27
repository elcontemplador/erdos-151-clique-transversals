# Checking the order 70 theorem

**elcontemplador · [Erdős #151](https://erdosproblemaday.com/problem/151) · Research draft**

Read [SEVENTY](SEVENTY.md) as the main proof. For every $n\ge70$ it gives a triangle-free spanning subgraph hitting every nontrivial maximal clique in an edge, provided the original graph has no free set of size fourteen. Here a free set contains no such clique. Consequently
$$
\tau(G)\le n-\min\{H(n),14\}.
$$
The extra input $H(73)\le14$ gives the proposed inequality at orders **70, 71, 72 and 73** by taking induced subgraphs. There is no claim here that $H(73)=14$. The [earlier result](https://erdosproblemaday.com/submission/jnk52w) covers orders through 66. A separate [order-69 draft](all69/README.md) addresses that order for arbitrary graphs. Orders 67 and 68 and the full question remain outside these results.

## One route for every order in the theorem

1. **Local obstruction.** [LOCAL](../threshold/LOCAL.md) supplies the link test. The graph $G$ is minimal among counterexamples of its order. Its spanning subgraph $F$ is minimal without a certificate for its own cliques. The free-number condition is imposed on $G$ alone. Once five-cliques have been excluded, $F$ needs a vertex of degree at least nine with at least fourteen edges among its neighbours.
2. **Larger cliques.** Use the trace bounds of [HOST](../threshold/HOST.md#small-thresholds-and-traces), the [star case](ANCHORS.md#star-marks) of marked selection and [ANCHORS70](ANCHORS70.md). For the auxiliary order bound at free number nine read the first two paragraphs of ANCHORS70 §2 before its table in §1. They need only smaller free-number bounds, LOCAL and the [full-degree contact count](SEVENTY_ONE.md#2-a-short-budget-at-full-degree). Row D takes care of order 71. The other three rows concern order 70. There is no larger order in that table.
3. **Marked selection.** [PAIR](PAIR.md) gives ten vertices on 41 points avoiding a small prescribed set of edges. Its conclusion refers to maximal cliques of the whole graph. [PAIRS](paths/PAIRS.md) adds path components, including the case of ten marked endpoints. In §3 of PAIRS the stronger test uses the full eligible sides. Enlargements are tested afresh. In §5 a **single** colouring of the marked core must extend to all the ordinary components at once. [RESERVES §1](paths/RESERVES.md#1-two-groups-of-marks) adds 127 shapes with up to nine endpoints.
4. **From ten to fourteen.** In [RESERVES §§2–5](paths/RESERVES.md#2-selecting-the-leaves) keep three neighbours of a centre as leaves. Leave at least 41 points for marked selection, then add the leaves and their centre. The reserve on an adjacent pair of leaves must be separated even when the four-cycle adjustment changes a choice. For example, with adjusted values $(2,3,4)$ and one drop left, the last reserve has at most two marks forming a star. Drop its centre. The two remaining groups have at most six marks on five points and three on four, so §1 applies. The four-cycle calculation is [SUPPLY §2](SUPPLY.md#2-one-reserve).
5. **Last links.** Read [SEVENTY §§1, 3, 4](SEVENTY.md#1-the-host-and-the-link). At full degree the budget uses $4(n-14)-26\ge198$. At lower degree the extra spare point is available throughout. The calculation distinguishes the host link $L$ on the neighbours in $F$ from the actual link $A$ of $F$. It tests labelled pairs before identifying isomorphic copies of $A$. Of 47,557 initial links, 31 pass the first selection. There are 50 labelled pairs to examine and ten dense link types with failed colourings. The first transfer pass removes all ten.

This route needs only the indicated lemmas of the older proofs. The separate calculations at orders 71, 72 and 73, the four-clique-free variant, the order-61 pivot and exchange tests and the large overlay table of SUPPLY §3 can all be skipped. The numerical reserve tests used in the initial generation follow directly from RESERVES §3. The trace argument uses the classical small Ramsey bounds, [Angeltveit's upper bound](https://arxiv.org/abs/2401.00392) and the [edge minima, Tables 4–5](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i1p30/pdf/#page=11). For attribution see [CREDIT](../threshold/CREDIT.md) and [the discussion of prior work](../level14/README.md#method-and-precedents).

## Running the checks

From the repository root, use a little-endian machine, Python 3.10+ and the PySAT package named $\texttt{python-sat}$ with CaDiCaL 1.9.5 support. We tested with CPython 3.13 and $\texttt{python-sat}$ 1.9.dev27. Use GCC or Clang with C++17 for the simultaneous extension test. The scripts need no downloaded graphs, solver logs or lists of surviving cases. The order-73 graph is included in its checker.

~~~sh
c++ -O3 -std=c++17 marked/paths/close.cpp -o marked/paths/close
python3 -I -B marked/reproduce.py
~~~

On Windows give the binary the name $\texttt{close.exe}$. [The driver](reproduce.py) runs each script in a fresh process, checks the exit status and checks important lines in its output. With $\texttt{--jobs 3}$ up to three stages run in parallel and their output may interleave. A partial run explicitly lists omitted stages. Only the paths stage uses the compiled binary.

| Stage | Computation | Expected checks |
|---|---|---|
| links | [Local transfer](../threshold/links13.py) and [five-anchor traces](patterns70.py) | 515 link types to 92, equality round to zero, four trace patterns |
| marks | [Small marks](marks.py) and [four-cycle test](supply.py) | 7,541 placements on eight endpoints, 202 rooted cases |
| paths | [Controls](paths/controls.py) and [path proof](paths/check.py) | 80 controls, then 217,186,304 + 247,020,544 + 16,515,072 host visits including repetitions |
| reserves | [Two groups](paths/twosets.py) and [fourth leaf](paths/four.py) | 143 endpoint tests, 28,720 profiles, 35 exceptions leading to 77,651 placements |
| finish | [Link generation and transfer](paths/dense70.py) | $(525,10372,10)\to(186,3796,0)$ in the first round |
| example | [Kolodyazhny's graph](../level14/order73.py) | No triangles, 246,029 independent 14-sets and zero 15-sets |

For a first read one can run $\texttt{python3 -I -B marked/reproduce.py links example}$. We replayed all six stages from a fresh export with $\texttt{--jobs 3}$ on an AMD Ryzen AI Max+ 395 running other computations. Wall time was 38 min 19 s. The paths, reserves and finish stages took about 26, 37 and 26 minutes respectively with overlap. This is a timing example. The logical implications in the proof and the external Ramsey inputs require a separate reading. The [first external reading](https://erdosproblemaday.com/submission/94iu2c) returned **PARTIAL**. See the [saved runs and shorter commands](paths/REPLAY.md) for the path calculation.
