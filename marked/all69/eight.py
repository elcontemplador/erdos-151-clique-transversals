"""The special case of two degree-eight ends on a five-page edge.

All choices of a subfamily of maximal cliques are allowed.
This calculation uses only Python and the earlier links13 routines.
"""

import sys
from pathlib import Path
from collections import defaultdict
from functools import reduce
from operator import or_

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "threshold"))
from links13 import (
    graphs,
    relabel,
    filter_states,
    maps,
    complete,
    maximal,
    colour_data,
    legal_spokes,
    bits,
    induced,
    cliques,
    require,
)


def compact_bits(m):
    return tuple(
        i * 8 + k
        for i, x in enumerate(m.to_bytes((m.bit_length() + 7) // 8, "little"))
        if x
        for k in bits(x)
    )


def condition(A, demands):
    # Can the spoke set be valid for every boundary by meeting all demands independently?
    def rec(m, i=0):
        while i < len(demands) and demands[i] & m:
            i += 1
        if i == len(demands):
            return True
        return any(not A[j] & m and rec(m | (1 << j), i + 1) for j in bits(demands[i]))

    return rec(0)


def meets(A, B):
    # Every boundary demand is a clique. A sole call finds universal success.
    if reduce(or_, B, 0) != (1 << len(A)) - 1:
        return False
    if condition(A, B):
        return False
    return True


def sublist(A, B):
    stack = [(B, 0)]
    while stack:
        b, d = stack.pop()
        if not meets(A, b):
            continue
        E, R, F = colour_data(A)
        for _, z in legal_spokes(A, b, E, R, F):
            F &= ~z
            if not F:
                break
        else:
            yield b, compact_bits(F)
            for i in range(d, len(b)):
                stack.append((b[:i] + b[i + 1 :], i))


def group(A, b, ss, w):
    common = tuple(bits(A[w]))
    other = tuple(i for i in range(len(A)) if i != w and i not in common)
    c = len(common)
    o = common + other
    g = induced(A, o)
    page = induced(A, common)
    demands = tuple(relabel(q, o) for q in b if not q >> w & 1)
    E, R, F = colour_data(g)
    choices = [0] * (1 << c)
    for s, row in legal_spokes(g, demands, E, R, F):
        choices[s & ((1 << c) - 1)] |= row
    original = tuple(cliques(A, 2))
    boundary = [original.index(sum(1 << o[j] for j in bits(e))) for e in E]
    shared = [E.index(e) for e in cliques(page, 2)]
    spokes = [original.index((1 << w) | (1 << u)) for u in common]
    clauses = sum(1 << u for u, j in enumerate(common) if (1 << j | 1 << w) in b)
    groups = defaultdict(list)
    for idx, pattern in enumerate(ss):
        groups[relabel(pattern, boundary)].append((idx, relabel(pattern, spokes)))
    skip = 0
    out = []
    for pattern, data in groups.items():
        own = tuple(s for s, row in enumerate(choices) if row >> pattern & 1)
        if not own:
            skip |= sum(1 << i for i, _ in data)
            continue
        key, transforms = maps(page, relabel(pattern, shared))
        cell = min(tr[clauses] for tr in transforms)
        forms = {
            (sum(1 << tr[s] for s in own), tuple((i, 1 << tr[t]) for i, t in data))
            for tr in transforms
            if tr[clauses] == cell
        }
        out.append(((key, cell), tuple(sorted(forms))))
    return skip, tuple(out)


def roots():
    # Order eight, two nonadjacent neighbours in every neighbourhood.
    # A successful full list also settles every sublist at once.
    vals = {}
    for A in sorted(graphs(8, 28, 2)):
        if max(map(int.bit_count, A)) < 5 or any(complete(A, r) for r in A):
            continue
        for b, ss in sublist(A, tuple(maximal(A))):
            require(max(map(int.bit_count, A)) == 5, ("six-page root", A))
            vals[A, b] = ss
    # Require reciprocity just at the specified edge, never at any other root.
    links = {
        (a, b, i): [group(a, b, ss, i)]
        for (a, b), ss in vals.items()
        for i in range(len(a))
        if a[i].bit_count() == 5
    }
    alive = {(a, b, i): (1 << len(vals[a, b])) - 1 for a, b, i in links}
    counts = [len(alive)]
    while alive:
        after = filter_states(links, alive)
        counts.append(len(after))
        require(after != alive, ("five-page pair survives", len(alive)))
        alive = after
    print("Five-page test", len(vals), "lists. Root counts", counts, flush=True)
    require((len(vals), len(links)) == (192, 252), "root count")


if __name__ == "__main__":
    roots()
