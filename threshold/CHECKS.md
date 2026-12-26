# Replaying the finite statements

The local theorem and its proof are in [LOCAL.md](LOCAL.md). The labels in this note belong to the neighbours of a single vertex. The programs do **not** enumerate all graphs of order 61.

## Required link check

Use Python 3.10 or later. These commands need only its standard library. They read no downloaded files.

```sh
python3 -I -B links13.py
python3 -I -B ramsey.py
```

[links13.py](links13.py) implements the proof of the local finite lemma. It prints each link order, its number of graph types, the number with failed states and their state counts. [LOCAL.md](LOCAL.md) gives the full table. For each surviving link it tests the incidence and degree assertions, reporting a summary by order, edge count and triangle type. After applying the rank bound in the written argument, it performs a fresh test on links of order eight and size twelve. The final state set is empty. The last line should say `Link test passed.`

[ramsey.py](ramsey.py) checks only the corollary. It decodes the five published [witness graphs](CREDIT.md), counts edges, checks absence of triangles and branches on including or excluding a vertex to find independent sets. The expected results are

| Vertices | Edges | Independence number |
|---:|---:|---:|
| 39 | 167 | 9 |
| 46 | 222 | 10 |
| 52 | 283 | 11 |
| 60 | 349 | 12 |
| 66 | 420 | 13 |

## Optional examples

Run `python3 -I -B flags.py` to see two connected graphs in which every vertex has the same link, an eight-cycle with opposite chords. The program checks this at each vertex and checks a red–blue colouring with no monochromatic triangle on each graph. The triples (vertices, edges, triangles) are (17, 68, 68) and (21, 84, 84). See [the note on the classification issue](CREDIT.md). The examples play no role in the proof.

## Optional independent check

[audit13.py](audit13.py) is a second implementation. It can run alone. [compare13.py](compare13.py) runs both and compares all of the surviving states. For these two scripts only, install [python-sat](https://pypi.org/project/python-sat/) in a virtual environment. We used version `1.9.dev27`. In an activated environment run

```sh
python -m pip install python-sat==1.9.dev27
python -I -B compare13.py
```

The independent generator starts from each nonincreasing degree sequence in range and processes vertices in order. Among later vertices with equal prescribed degrees and equal earlier neighbours it suffices to try the possible **counts** of new neighbours. All choices of the same size within a cell are related by a permutation fixing the partial graph. A binomial factor restores multiplicity, and the initial degree ordering contributes a multinomial factor. The fourth vertex of a four-clique is forbidden by testing for an adjacent pair of earlier common neighbours at its last edge. Degree inequalities prune impossible remaining sequences. This gives another set of representatives with duplicates up to isomorphism.

For every candidate a satisfiability solver lists boundary states. Its variables are the red edges and the predicates that individual maximal cliques are entirely blue. It excludes all-red triangles. If a proposed boundary has a legal spoke assignment, a learned clause rules out **every** boundary admitting that same assignment. Indeed failure requires either that some internal edge of the chosen set be red or that a missed maximal clique have all edges blue. If no assignment exists, the boundary is recorded and that single edge colouring is blocked. The recursion finding assignments branches on a remaining demand, selecting a member and excluding its red neighbours.

The transfer calculation uses sets and explicit page bijections. It is independent of the bitset and canonical page implementations. Here are the counts without identifying isomorphic graphs, including the multiplicity from the degree ordering.

| Stage | Graphs with retained states | Retained states |
|---|---:|---:|
| Initial | 1,448,659,800 | 17,276,832,720 |
| First pass | 561,912,120 | 6,694,687,440 |
| Second pass | 548,828,280 | 6,630,074,640 |
| Third pass | 547,013,880 | 6,586,529,040 |
| Restart at equality | 317,520 | 1,335,600 |
| First equality pass | 22,680 | 378,000 |
| Second equality pass | 2,520 | 30,240 |
| Third equality pass | 0 | 0 |

For comparison alone we place the second calculation's inputs in the labelling of the first program. We verify an explicit isomorphism, translate every edge colouring and compare each state set after each pass. The candidate sets agreed on all 9,941 graph types, including those with no failures. The eight lists of states agreed exactly. The comparison ends with `Agreement on every graph and every boundary state.`

The comparison and SAT solver are extra checks. The main finite lemma uses the exhaustive standard-library program. None of these programs checks the written implications in the pivot argument or the published Ramsey upper bounds.
