# Verifying the four-clique-free case on 69 vertices

[The proof](PROOF.md) · [Integer prices](prices.txt) · [The result for all graphs from order 70](../GUIDE.md) · [Resumen en español](RESUMEN.md)

**Scope.** The extra hypothesis here is that the host contains no four-clique. For arbitrary graphs see the [new order-69 calculation](../all69/README.md) and the [separate argument from order 70](../GUIDE.md). None of these arguments establishes the full conjecture of [Erdős #151](https://erdosproblemaday.com/problem/151).

## What the computation establishes

In an edge-minimal obstruction the triangle equations have independent columns. Therefore the number of triangles is at least the number of edges. Local counting and recolouring force the reverse strict inequality. The final [price test](charges.py) uses a list of 442 integers for directed edges in triangles. The sum over each triangle is nonnegative, yet the sum paid by any vertex is strictly below its budget. The budgets add up to six times the difference between the edge and triangle counts, in units of 25,600.

One can check the price table in a short standard-library Python program once the possible configurations are known. Establishing that the list covers every obstruction is the main part of [the proof](PROOF.md). The checker regenerates this list, including every page identification on tested edges with four common neighbours. No downloaded list, solver state or intermediate cache is used.

## Reproduce the new calculation

From **this directory** use a 64-bit machine, Python 3.10+ and a C11 compiler.

~~~sh
cc -std=c11 -O3 -shared -fPIC compatible.c -o compatible.so
python3 -B controls69.py
python3 -B verify.py
~~~

On Windows with a GNU-compatible compiler build with $\texttt{cc -std=c11 -O3 -shared compatible.c -o compatible.dll}$ and use the same Python commands. For a different library path pass the argument $\texttt{--library}$ to both scripts. Leave the local imports enabled. The only imported script outside this directory is [links13.py](../../threshold/links13.py), for four utilities on masks and labelled graphs. Its main search is not run.

| Phase | Files | Expected result |
|---|---|---:|
| Small selection | [Four high degrees](four_high.py) | 1, 15, 66, 0 prefixes |
| Initial records | [Census](census.py) | 580,306 visits, 3,203 retained |
| Matching and colour tests | [Network](network.py) and [stars](stars.py) | 2,860 → 2,047 → 1,830 → 1,828 |
| Degree choices and reserves | [Catalogue](catalogue.py) | 9,265 alternatives |
| Simultaneous restrictions | [Slots](slots.py) and [stars](stars.py) | 710 clauses on 967 inputs |
| Four common vertices | [Products](products.py) and [C routine](compatible.c) | 6,282 pairs, 2,047 outcomes in 829 pairs |
| Disjunctions and reciprocal support | [Slots](slots.py) | 7,699 → 7,642 |
| Integer checks | [Charges](charges.py) | 1,218 vertex and 2,734 triangle tests |

[Controls](controls69.py) checks spoke projections directly, preserves an example with two incomparable patterns and compares the C routine on 512 short tests against explicit Cartesian products. In the main run [verify.py](verify.py) also checks rejection of four deliberate changes. Making the price at $(3,13,3)$ equal to 4 instead of $-2$ keeps all triangle sums nonnegative but makes a vertex slack exactly zero. The test requires strict positivity there.

The optional argument $\texttt{--search fresh.txt}$ to the main program asks [regenerate.py](regenerate.py) to find and check another price table after verifying the supplied one. Only this option requires SciPy. Any set of integers passing the inequalities suffices. A different solver or a different ordering of ties may produce different prices.

## Earlier selection results used

The earlier proof supplies [PAIR](../PAIR.md), the path extension [PAIRS](../paths/PAIRS.md), [RESERVES §§1 and 5](../paths/RESERVES.md) and the [contact count](../SEVENTY_ONE.md#2-a-short-budget-at-full-degree). For the underlying computations use the prerequisites of the [earlier guide](../GUIDE.md), including Python with python-sat and a little-endian host. From the repository root run

~~~sh
c++ -O3 -std=c++17 marked/paths/close.cpp -o marked/paths/close
python3 -I -B marked/reproduce.py links marks paths reserves example
~~~

On Windows name the executable $\texttt{close.exe}$. The links stage includes [the local calculation](../../threshold/LOCAL.md) for ordinary vertices in PAIR. The example stage checks the triangle-free construction used to bound $H(69)$. The extra trace lists in the links stage are unnecessary here. The proof explains how to use these inputs at the new order. Neither a formal proof nor a human referee report is claimed.
