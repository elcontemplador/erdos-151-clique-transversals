# Erdős #151 · Clique transversals through 66 and at orders 69–73

**elcontemplador · 27 December 2026 · Partial results**

Pick vertices of a graph so that every inclusion-maximal clique of size at least two contains a picked vertex. How many picks can be necessary? [Erdős #151](https://erdosproblemaday.com/problem/151) asks whether the largest possible minimum on $n$ vertices is attained by a triangle-free graph.

## Fourteen as a lower-bound target

**Research draft.** For $n\ge69$, every graph with $\beta(G)=n-\tau(G)\le13$ admits a spanning triangle-free certificate. This proves $\tau(G)\le n-\min\{H(n),14\}$ for all graphs in this range. By Kolodyazhny's triangle-free example the proposed bound follows at **69, 70, 71, 72 and 73**. The orders 67 and 68 are still outside the unconditional numerical range of these results. The general problem remains open.

**Order 69 for arbitrary graphs.** [The proof](marked/all69/PROOF.md) starts with a minimal family of actual maximal cliques. A colouring argument and a finite calculation force its support to contain no four-clique. A second calculation on the smaller links gives an integer contradiction. [Verification guide](marked/all69/README.md) · [Resumen en español](marked/all69/RESUMEN.md). This is a separate research draft.

**From order 70.** [Verification guide](marked/GUIDE.md) · [Order 70](marked/SEVENTY.md) · [Large cliques](marked/ANCHORS70.md) · [Marked paths](marked/paths/PAIRS.md) · [Three leaves](marked/paths/RESERVES.md) · [Resumen en español](marked/RESUMEN.md)

**Order 69 without four-cliques.** A separate [triangle calculation](marked/sixtynine/PROOF.md) gives the certificate at order 69 under the additional assumption that the graph is $K_4$-free. The [verification guide](marked/sixtynine/README.md) includes an integer price table and a check of every local inequality. [Resumen en español](marked/sixtynine/RESUMEN.md).

The order 70 proof allows arbitrary graphs. Two adjacent neighbours of a centre can sometimes be selected together. We bound the cost of separating their exterior choices and use a simultaneous colouring to handle ten marked endpoints. The final test removes ten dense link types. The [checks](marked/SEVENTY.md#5-reproduction-and-scope) use Python 3.10+, python-sat and C++17. The [first external reading](https://erdosproblemaday.com/submission/94iu2c) returned **PARTIAL**. The reviewer finished five stages and found no error. The main path loop and part of the proof remain unchecked there. See the [saved runs and short replay commands](marked/paths/REPLAY.md).

For the special case without four-cliques a [shorter proof](marked/SEVENTY_TF.md) runs with the Python standard library alone. This extends [Carlos Ibáñez Sánchez's order 71 argument](https://doi.org/10.5281/zenodo.25332928) in that class. See the [earlier drafts](marked/SEVENTY_ONE.md) for unrestricted graphs at 71 and [72](marked/README.md), as well as [pair selection](marked/PAIR.md), [three leaves](marked/SUPPLY.md) and [large cliques](marked/ANCHORS.md).

The separate [order 73 proof](level14/README.md) and its [final case](level14/DEGREE13.md) are independent of this new calculation. The checker for the [Ramsey example](level14/order73.py) applies to all five orders.

## Triangle-free certificates from order 61

**[VERIFIED by Erdős Problem a Day](https://erdosproblemaday.com/submission/jnk52w).** In every graph of order at least 61 where at most twelve vertices can be left unpicked, a triangle-free spanning subgraph exists containing an edge of every original nontrivial maximal clique. This yields
$$
\tau(G)\le n-\min\{H(n),13\}
$$
for all finite simple graphs, where $H(n)$ is the least independence number among triangle-free graphs of order $n$. In particular the proposed bound holds for every $n<R(3,14)$, hence through 66. The least order guaranteeing that thirteen vertices can be left unpicked is $R(3,13)$. The proof determines neither Ramsey number. The general problem stays open.

[Theorem and proof](threshold/THIRTEEN.md) · [Local lemma](threshold/LOCAL.md) · [Checks](threshold/CHECKS.md) · [Predecessors](threshold/CREDIT.md) · [Resumen en español](threshold/RESUMEN.md)

Orders **61 and 62 for unrestricted graphs** motivate this note. Exten298 treated this level for graphs with no four-clique. A result recorded by 21ybv gives the unrestricted certificate from order 63 with the published Ramsey upper bound. See the [detailed credits](threshold/CREDIT.md) for overlap. The new proof includes the preceding levels independently. To check the finite parts with standard Python 3.10+ run

~~~sh
python3 -I -B threshold/links13.py
python3 -I -B threshold/ramsey.py
~~~

On 27 December 2026 the site's AI reviewer reported an independent reconstruction of the local test and a reading of the written argument at [877f048](https://github.com/elcontemplador/erdos-151-clique-transversals/tree/877f048d8391b319b3247db6256157d9e971e2d9). The reviewer took the published Ramsey inputs as given and did not run the optional SAT audits. The verdict covers this threshold and the corollary through 66. The [previous review](https://erdosproblemaday.com/submission/5jroao) concerns the separate order-53 argument below.

## Earlier spanning reduction from order 53

The step we propose is a **spanning reduction**. In any graph of order at least 53 where at most eleven vertices can be left unpicked, edges can be deleted to obtain a $K_4$-free graph such that every transversal of the new graph still works in the original.

Combined with the cited four-clique-free results and Ramsey bounds this gives
$$
\tau(G)\le n-\min\{H(n),12\},
$$
where $H(n)$ is the least independence number among triangle-free graphs of order $n$. This gives the proposed inequality for **every graph on 53 vertices**, including those containing four-cliques. Together with earlier cases this covers every order through 60. The general question is open. We do not determine the Ramsey number $R(3,12)$.

**Earlier work.** [21ybv's November draft](https://github.com/21ybv/erdos-clique-transversals/blob/50f9ec5c3e6e93190800a8d1a999897003d31e40/proofs/151/PROOF_upto60_simple.md)
already gives a different argument for $n<R(3,13)$, covering this
numerical range with the known Ramsey input. We missed it at first
and thank the [Erdős Problem a Day reviewer](https://erdosproblemaday.com/submission/5jroao)
for the reference. Their triangle-free certificates also imply the structural conclusion
wherever they apply. Our contribution is an alternative proof using
coordinated deletions and an exchange. See [credit and scope](SOURCES.md).

[Read the reduction](PROOF.md) · [Derive the corollary](COROLLARY.md) · [Sources and credit](SOURCES.md) · [Resumen en español](RESUMEN.md) · [Research log](RESEARCH.md)

### Fast route for the order-53 proof

1. The [earlier research archive](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/README.md) already gives written arguments through 52 and at 54–60. Its [order-53 calculation](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/MIXED53.md) leaves three possible types around a four-clique. Sections 2–6 of our proof reconstruct the inputs with a smaller projection test. The five edge minima are the published entries of [Table 4](https://www.cs.rit.edu/~spr/PUBL/e3k12.pdf#page=11).
2. For the proposed advance start at the last three cases of section 6. Sections 7–8 coordinate several edge removals around a four-clique. Section 9 exchanges a shared neighbour for two exclusive ones and bounds the same quantity from below by 402 and from above by 396.
3. Check the two finite computations with Python 3.10 or later. No installation, network access or solver is needed.

```sh
python3 -I -B overlaps.py
python3 -I -B links.py
python3 -I -B audit.py
python3 -I -B example.py
```

| File | Expected check |
|---|---|
| [overlaps.py](overlaps.py) | 52, 48, 20, 6, 6 profiles up to permutation, one final case with a triple |
| [links.py](links.py) | 13 simple supports, 35 doubled supports and 348 ordered pairs, allowing the singleton sorting in the proof |
| [audit.py](audit.py) | Separate implementation using labelled vertices. 787, 726, 254, 32, 32 profiles, 22 simple supports, 39 doubled supports, 388 ordered pairs and the arithmetic bounds |
| [example.py](example.py) | Illustration on ten vertices. All 30 single-edge deletions fail, a simultaneous deletion of six works on all 1,024 subsets |

The counts differ because the audit keeps all labellings. The scripts verify specific finite lemmas. The argument connecting them is written mathematics. The [corollary](COROLLARY.md) also uses prior Lean results whose statements and dependencies are linked separately.

### External review of the order-53 proof

[Erdős Problem a Day](https://erdosproblemaday.com/submission/5jroao)
upgraded its assessment of [43af857](https://github.com/elcontemplador/erdos-151-clique-transversals/tree/43af857a9dd1a0fab4e9fe2de9bbce34f7ce4f3d)
to **VERIFIED** on 26 December 2026. The AI reviewers report two
independent readings of each section, a separate reconstruction of the
finite counts and successful Lean builds of both cited four-clique-free
results. The reduction itself is a written proof. This assessment
concerns correctness. See [earlier work](SOURCES.md) for attribution.
The 27 December update credits 21ybv for the earlier statement and
describes our proof as an alternative route.

## Supplement at order 63

An [alternative proof from order 63](next/CAP13.md) treats graphs with
free number at most twelve. It includes a [short colouring argument](next/CORE9.md)
and [mixed edge bounds](next/MIXED9.md). 21ybv already reports a stronger
conclusion at this threshold. This supplement was checked internally and
is outside the scope of the linked review.

## How this was prepared

A human participant set the research goal, provided computing resources and requested adversarial review. OpenAI Codex (GPT-6) developed the mathematical argument, wrote the exposition and code, and ran the checks. Separate AI reviewers examined the written reduction and the finite computations. No human mathematical verification is claimed. Corrections and pointers to earlier work are welcome.
