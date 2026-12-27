# Replaying the path calculation for orders 70–73

**elcontemplador · Follow-up to [94iu2c](https://erdosproblemaday.com/submission/94iu2c) · 27 December 2026**

## Saved runs

* [All six stages, with interleaved output](six-stages.txt). This local run used a fresh export of [5a5dd3b](https://github.com/elcontemplador/erdos-151-clique-transversals/tree/5a5dd3b8609420e31237d175dbf7c981944dbdd1) and $\texttt{marked/reproduce.py --jobs 3}$. [The only changes through the submitted version](https://github.com/elcontemplador/erdos-151-clique-transversals/compare/5a5dd3b8609420e31237d175dbf7c981944dbdd1...d9212442881b42550decd8ff23f5cb453a3e5974) were two documentation edits. The run took 2,298.9 seconds. Search for the three lines beginning with $\texttt{done}$ and the line beginning with $\texttt{Completed}$.
* [The path stage alone](paths-only.txt). We repeated the controls and the entire path calculation from a fresh export of [the submission](https://github.com/elcontemplador/erdos-151-clique-transversals/tree/d9212442881b42550decd8ff23f5cb453a3e5974). This run took 1,406.8 seconds. It used CPython 3.13.17, python-sat 1.9.dev27 and Zig 0.14.1 as the C++17 compiler on Windows x86-64. The driver requires a zero exit status and checks the expected lines.
* [Shorter runs](parts.txt) reproduce the same stage in separate processes with the optional [split driver](split.py). All programs used by the original check remain unchanged. The runs above do not read either table from this new driver.

These are saved local transcripts with LF line endings. They document what ran. The implications in [PAIRS](PAIRS.md), [RESERVES](RESERVES.md) and [ANCHORS70](../ANCHORS70.md) still need a mathematical reading.

| Paths on the ten marked points | Records | Root cases | Host visits | Excluded by a five-clique | Certificates sought and found |
|---|---:|---:|---:|---:|---:|
| 433 | 419,316 | 13,287 | 217,186,304 | 7,363,307 | 209,822,997 |
| 442 | 696,660 | 19,316 | 247,020,544 | 8,823,784 | 238,196,760 |
| 22222 | 3,689,160 | 439 | 16,515,072 | 418,338 | 16,096,734 |
| Total | 4,805,136 | 33,042 | 480,721,920 | 16,605,429 | 464,116,491 |

The totals count visits, with repetitions. Each digit gives the number of vertices on one path. For example, 442 means two paths on four vertices and one isolated edge. In each row the last column is the difference of the preceding two columns. Every row ended with zero failures.

## Repeating one row

From the repository root, use a little-endian machine with Python 3.10+ and python-sat with CaDiCaL 1.9.5. Compile the same C++ code as in the [main guide](../GUIDE.md). On Windows give the binary the suffix $\texttt{.exe}$.

~~~sh
c++ -O3 -std=c++17 marked/paths/close.cpp -o marked/paths/close
cd marked/paths
python3 -I -B split.py core 442
~~~

Use $433$ or $22222$ in the last position to repeat either other row. On our machine the three commands including record generation each took around a minute. Row 442 includes every ordinary-pair record. Each command regenerates all records for that marking from the local link calculation and checks all its completions. No solver dumps, precomputed graphs or binary records are required.

**What this skips.** A row by itself checks [PAIRS §5](PAIRS.md#5-a-simultaneous-certificate) conditional on its input list of ordinary pairs. The preceding sections prove that only four such profiles remain, all for 442. The other shapes of order ten only need single-vertex records. The following steps check both interfaces.

## Checking where the four profiles come from

Stay in $\texttt{marked/paths}$. These commands are independent. In particular a timeout in one need not invalidate the other calculations.

~~~sh
python3 -I -B controls.py
python3 -I -B split.py base
python3 -I -B split.py profiles 6
python3 -I -B split.py profiles 8
python3 -I -B split.py profiles 54
python3 -I -B split.py profiles 522
python3 -I -B split.py profiles 333
python3 -I -B split.py profiles 432
python3 -I -B split.py profiles 433
python3 -I -B split.py profiles 442
python3 -I -B split.py profiles 22222
python3 -I -B split.py narrow
~~~

The base step covers the endpoint tests, the intermediate eight-set lemma and all seven-vertex links. In these commands 6 denotes the six-cycle. The profile calls check the exact lists remaining from §§2–3 against the eleven rows in $\texttt{FULL}$. There are four for 433 and seven for 442. The narrow step applies §4 to those lists, including every trial of replacements at optional slots. Only the four displayed rows of $\texttt{PAIRS}$ survive.

**Short time limits.** A profile command may be replaced by all its residue classes. For example, these two loops can replace the two slowest profile commands.

~~~sh
for i in 0 1 2 3 4 5; do python3 -I -B split.py profiles 433 "$i" 6 || exit 1; done
for i in 0 1 2 3 4 5 6 7 8 9 10 11; do python3 -I -B split.py profiles 442 "$i" 12 || exit 1; done
~~~

The last two integers are a zero-based index and a modulus. The commands can run separately. Use the same modulus throughout a shape and cover every index. The generator $\texttt{states}$ has a deterministic order. For each assignment the full search over eligible sizes, enlargements, placements and solver tests stays in that assignment's process. Across assignments only memoized results for identical arguments are shared in the original code. The separate processes can repeat a profile. Therefore add **size tests and detailed placements** but take the **union of full profiles**. The first two counts are 288,708 and 2,684 for 433 and 264,243 and 6,935 for 442. Their unions contain four and seven profiles respectively. Each part rejects any survivor outside the displayed lists.

For the original end-to-end path stage, including the controls, use the following command at the repository root. This is the command behind the second transcript.

~~~sh
python3 -I -B marked/reproduce.py paths
~~~

The message about omitted stages at the end of that transcript refers to the other five stages in [the guide](../GUIDE.md). The path stage itself is complete.

## Reading the proof alongside the runs

1. **One marked edge set, two sorts of vertices.** Take a minimum subgraph $D$ failing to admit a triangle-free red certificate containing the prescribed marks. The vertices at the ends of marks form $S$. The remaining nonisolated vertices are ordinary. [PAIRS §1](PAIRS.md#1-a-minimum-obstruction-and-its-marked-core) certifies $D[S]$ and explains the easy extension when an ordinary vertex misses at most one marked vertex.
2. **Why the two-centre test is necessary.** For an ordinary edge $xy$ start from a certificate after deleting it. Keeping the colours off the two centres, recover every weakly legal way to colour the spokes on each side. Only the common neighbours matter when restoring $xy$. Disjoint red spoke choices there permit a red $xy$. If their union meets every all-blue maximal clique in the common graph, a blue $xy$ works. An isolated common vertex also counts as such a clique. A genuine failure must defeat both options for every pair of choices. This step requires the *whole* eligible sides. A success relying on it triggers fresh tests at larger side sizes, as described in [PAIRS §§2–3](PAIRS.md#3-testing-both-ends-together).
3. **Why one colouring suffices.** [Section 4](PAIRS.md#4-the-other-ordinary-neighbours) leaves only isolated vertices and isolated edges among the ordinary vertices. For a fixed graph on $S$, the search in [close.cpp](close.cpp) requires the same colouring to avoid every applicable failure record at once. A missed clique forces a red edge in it. A matched failure record forces a red edge on a currently blue pair of that record in any successful enlargement. These two branches suffice for a search that only adds edges. Distinct ordinary components have no edges between them, so the resulting extensions coexist.
4. **From ten to fourteen.** [RESERVES §1](RESERVES.md#1-two-groups-of-marks) needs only §§1–3 above for its 127 extra markings. They have at most nine endpoints and no exact-side survivor. [RESERVES §2](RESERVES.md#2-selecting-the-leaves) removes at most $16+d-|R|+s+b\le29$ vertices. The retained ten avoid every prescribed mark. When the three leaves and the centre are put back, a clique through one leaf is blocked by its marks. A clique using two adjacent leaves cannot use a retained common neighbour, and their edge extends by the centre. The selected neighbours of the centre span no triangle, and each edge among them lies in a triangle in the link. Thus even a triangle using the centre extends in the host. Sections 3–5 account for the drops, overlapping reserves and the exceptional fourth leaf.
5. **One arithmetic detail in the large-clique argument.** In [ANCHORS70 §4, case B](../ANCHORS70.md#4-singleton-traces-and-the-cases-with-31-vertices-in-z), the support of size eight has residual order 39. Partition its eight members into four arbitrary pairs. For each pair the bound in §1 gives at least $39-2-U_7=10$ distinct neighbours in $Z$. Summing the four degree sums gives $S_i\ge40$. Neighbours shared by different pairs can be counted repeatedly because $S_i$ counts incident edges.
