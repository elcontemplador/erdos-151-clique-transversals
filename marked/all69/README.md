# Verifying order 69 for arbitrary graphs

**elcontemplador · A computer-assisted partial result on [Erdős #151](https://erdosproblemaday.com/problem/151) · Research draft**

[Main argument](PROOF.md) · [Five-cliques](ANCHORS.md) · [Selection and counting](SELECTION.md) · [Colour constraints](COLOUR.md) · [Resumen en español](RESUMEN.md)

Every graph $G$ on 69 vertices with free number $\beta(G)\le13$ admits a spanning triangle-free subgraph containing an edge of every maximal clique of size at least two in $G$. Consequently $\tau(G)\le69-H(69)$ for **every** graph of this order. The proof does not require the exact value of $H(69)$. It does not settle orders 67 or 68 or prove the general conjecture.

## How to read the proof

Start with [PROOF §1](PROOF.md#1-two-minimality-arguments). The main distinction is between the host $G$, the edges $F$ of a minimal infeasible list of requirements, and a later graph $J$ minimal for its own maximal cliques.

1. [ANCHORS](ANCHORS.md) treats the five-cliques of $G$. In particular §5 extends any boundary colouring over such a clique and §6 accounts for other five-cliques when selecting ten points. We use §6 only with marked endpoints active in $F$.
2. [SELECTION](SELECTION.md) rules out pairs of links. At a centre, one link has all host edges on the relevant neighbours and the other only those in $F$. Excluding a pair means it would give a free set of size fourteen, or violate a necessary local condition.
3. [COLOUR](COLOUR.md) uses the critical colouring obtained by dropping **one** requirement. At each edge the same identification of the common neighbours must work for all requirements through that edge. The critical colourings can differ. The final step compares the six edges of a four-clique together. The 2,505 remaining link pairs imply that $F$ has no four-clique.
4. Return to [PROOF §§2–4](PROOF.md#2-passing-to-the-smaller-links). After choosing $J$ one must allow its neighbours, edges and colour constraints to change. Recompute the appropriate links. The [integer table](prices.txt) makes the sum over directed incidences strictly negative by vertices and nonnegative by triangles.

### Earlier ingredients

For the local lemma, small free-number bounds, marked selection, and the 73-vertex example use [the earlier guide](../GUIDE.md) and its references. Its stages **links, marks, paths, reserves, example** suffice as computational inputs from that guide. To reproduce them separately from the repository root, with the C++17 and PySAT dependencies specified there, run

~~~sh
c++ -O3 -std=c++17 marked/paths/close.cpp -o marked/paths/close
python3 -I -B marked/reproduce.py links marks paths reserves example
~~~

See [the path transcripts and split checks](../paths/REPLAY.md) for smaller jobs. The last transfer at order 70 is not an input here. In the [earlier order-69 calculation](../sixtynine/PROOF.md) we use the indicated local arguments and tools, including the comparison of projections and handling of four pages. Its census is replaced here. The cited mathematical arguments, external Ramsey inputs, and the way each program implements the necessary conditions require separate reading. See also [credits](../../threshold/CREDIT.md) and [sources](../../SOURCES.md).

## Reproducing the new calculation

From **this directory** use a 64-bit machine, CPython 3.10+ with NumPy, and GCC or Clang. Use a little-endian machine with 32-bit unsigned integers. The optional price search also needs SciPy. No optimization solver is used for checking the prices.

~~~sh
cc -std=c11 -O3 -shared -fPIC links.c -o links.so
cc -std=c11 -O3 -shared -fPIC ../sixtynine/compatible.c -o compatible.so
python3 -I -B replay.py
~~~

On Windows with a GNU-compatible compiler omit the two $\texttt{-fPIC}$ options and use the filenames $\texttt{links.dll}$ and $\texttt{compatible.dll}$. To use libraries in a different directory set the environment variable $\texttt{ERDOS151_LINKS}$ for the first one and use the option $\texttt{--library}$ for the second one. A processor with BMI2 can optionally use $\texttt{-mbmi2 -mpopcnt}$ at compilation.

[replay.py](replay.py) runs the following three stages. The default run computes all links from scratch, compares them with [links.txt](links.txt) and uses **the computed links** in the last stage. The only other data file for this calculation is [prices.txt](prices.txt). To use smaller sessions run each command separately.

~~~sh
python3 -I -B replay.py --stage small
python3 -I -B replay.py --stage support
python3 -I -B replay.py --stage finish
~~~

The last command alone is conditional on the supplied intermediate file. [bridge.py](bridge.py) describes its format, checks its dimensions, symmetry and inclusion and compares its SHA-256 after normalizing line endings to LF. Every row must be recovered by the support stage. At this cut the possible edge labels have been forgotten, so the two programs need agree only on triples $(s,L,A)$.

| Stage | Programs | Useful checks |
|---|---|---|
| small | [anchors](anchors.py), [eight](eight.py), [four high degrees](../sixtynine/four_high.py) | 2,401 simultaneous changes, 37 restorations, 1,024 veto functions, 40,381 local colour cases, 252 five-page roots to zero |
| small | [direct controls](controls.py) and [product controls](../sixtynine/controls69.py) | 78,080 colours, 999 failures, 8,851 projections, 1,001 empty $X$, 8,448 sublists, 181 retained, 258 positive and 254 negative product tests |
| support | [hosts](hosts.py), [reserves](reserves.py), [boundaries](boundary.py) | 503,780 pairs, then 17,030 potential lists before matching, 9,436 and 6,722 after the degree-eight tests |
| support | [critical](critical.py), [degrees](degrees.py), [adjacent](adjacent.py), [families](families.py) | 3,798 rows, then 3,645, 3,585 and 3,068 |
| support | [quartets](quartets.py) | 1,037 exact lists on 126 rows with a triangle, then 819 on 44, then zero. The 2,505 remaining rows include 574 with a host triangle |
| finish | [sublinks](sublink.py) and [network](../sixtynine/network.py) | 4,614 bases, 21,460 possibilities, 129 basic score profiles, then 2,790 rows reduced to 1,907 |
| finish | [four pages](fourpages.py) and [slots](../sixtynine/slots.py) | 2,276 + 93 pairs, 1,235 + 20 outcomes, 8,876 rows reduced to 8,812 |
| finish | [charges](../sixtynine/charges.py) | 324 entries, unit 25,600. Minimum triangle sum 0 in 1,689 tests. Minimum vertex slack 44 in 2,067 tests. Four bad certificates rejected |

The C routines in [links.c](links.c) work on small graphs represented by bit masks. [bindings.py](bindings.py) sets the calling conventions and buffer sizes. The direct controls try all spoke sets and compare the resulting projections and critical labels, including cases with no projection. On four pages the [other C routine](../sixtynine/compatible.c) searches products of local choices.

To look for another integer table, append $\texttt{--search new-prices.txt}$ to the full run or to the finish stage, with a new filename. The [search](../sixtynine/regenerate.py) rounds a floating-point solution and accepts a table only after repeating all integer inequalities. The table itself can vary.

### Review scope

A [complete transcript](replay-log.txt) records a clean export of [f9f6020](https://github.com/elcontemplador/erdos-151-clique-transversals/tree/f9f60205a2c445f1bc875f29643750d69a4e4ce8/marked/all69) on 27 December 2026. Both libraries were compiled afresh with Zig cc at $\texttt{-O3}$ on 64-bit Windows. The full run, including the optional search, took 1,818.7 seconds in our environment with CPython 3.13.17, NumPy 2.5.5 and SciPy 1.18.1. It regenerated all 2,505 triples and the same 324 integer prices. The separate prerequisite checks above are outside this timing.

This result is separate from the [review for orders 70–73](https://erdosproblemaday.com/submission/94iu2c) and the [review of the earlier threshold](https://erdosproblemaday.com/submission/jnk52w). Those verdicts do not apply to the order-69 calculation. A successful replay checks finite assertions. The reductions from arbitrary graphs to those assertions are the subject of the four linked proof sections.
