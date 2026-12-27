"""Direct finite controls for the C boundary and exact-list routines.

Use all spoke sets, with no pruning and no appeal to maximal independent sets.
Here red, the spokes, and a subfamily are independently chosen bit masks.
"""

from pathlib import Path
import sys
from itertools import combinations
from functools import reduce
from operator import or_

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bindings import demands, fails, projections, fam, lib, u, require, report
from stars import W, X, fail as triangle_free_fail


def extract(value, positions):
    return sum(((value >> j) & 1) << i for i, j in enumerate(positions))


def packed(values):
    return sum(1 << j for j in set(values))


def inside(edges, S):
    return sum(1 << j for j, e in enumerate(edges) if S & e == e)


def reference(L, A):
    n = len(L)
    V = range(n)
    pairs = [(1 << i) | (1 << j) for i, j in combinations(V, 2) if A[i] >> j & 1]
    sub = [inside(pairs, S) for S in range(1 << n)]
    host = [(1 << i) | (1 << j) for i, j in combinations(V, 2) if L[i] >> j & 1]
    # Form the maximal cliques of the host by containment.
    cliques = [
        S
        for S in range(1 << n)
        if (k := S.bit_count()) >= 2 and inside(host, S).bit_count() == k * (k - 1) // 2
    ]
    B = tuple(
        S
        for S in cliques
        if all(S == T or S & T != S for T in cliques)
        and sub[S].bit_count() == S.bit_count() * (S.bit_count() - 1) // 2
    )
    require(B == demands(L, A), "potential demands")
    triangles = [e for S, e in enumerate(sub) if S.bit_count() == 3 and e.bit_count() == 3]
    disjoint = [sum(1 << j for j, q in enumerate(B) if not q & S) for S in range(1 << n)]
    lost = {}
    expected = {}
    groups = {}
    projections_at = {}
    for y in range(1 << len(pairs)):
        if any(y & d == d for d in triangles):
            continue
        miss = sum(1 << j for j, q in enumerate(B) if not y & sub[q])
        by_spokes = {}
        for S in range(1 << n):
            if y & sub[S]:
                continue
            if not (rest := disjoint[S] & miss):
                break
            by_spokes[S] = rest
        else:
            lost[y] = choice = set(by_spokes.values())
            least = [x for x in choice if all(x == z or x & z != z for z in choice)]
            expected[y] = reduce(or_, least, 0)
            for i, N in enumerate(A):
                page = [j for j in V if N >> j & 1]
                incident = [k for k, e in enumerate(pairs) if e >> i & 1]
                fixed = y & ~packed(incident)
                group = (i, fixed)
                groups.setdefault(group, set()).add(extract(y, incident))
                Xmask = packed(
                    extract(S, page)
                    for S, missing in by_spokes.items()
                    if not S >> i & 1 and not (missing & disjoint[1 << i])
                )
                shade = extract(y, [k for k, e in enumerate(pairs) if N & e == e])
                projections_at[i, y] = (Xmask, group, shade)
    Y = fails(A, B)
    require(sorted(Y) == sorted(y | (f << 32) for y, f in expected.items()), "failures")
    ok = lib.adversary(n, (u * n)(*L), (u * n)(*A))
    require(ok < 1 << 60 and bool(ok & 1) == bool(Y), "existence of failure")
    if L == A and not triangles:
        require(packed(expected) == triangle_free_fail(A), "bit-parallel comparison")
    if not Y:
        return (1 << len(pairs), 0, 0, 0, 0, 0)
    count, G = projections(A, B, Y)
    require(count == len(groups), "number of groups")
    empty = 0
    for i in V:
        for j, t in enumerate(Y):
            x, g, c = projections_at[i, t & 0xFFFFFFFF]
            require((x, packed(groups[g]), c) == tuple(map(int, G[i, j])), "projection")
            empty += x == 0
    total = 0
    valid = {}
    # For exact lists test every sublist on eight points, including lists
    # missing whole positions. A critical occurrence must miss exactly one.
    if n == 8:
        for U in range(1 << len(B)):
            total += 1
            keep = [j for j in range(len(B)) if U >> j & 1]
            Q = tuple(B[j] for j in keep)
            if reduce(or_, Q, 0) != (1 << n) - 1:
                continue
            records = []
            witnessed = 0
            for y, choice in lost.items():
                rest = {m & U for m in choice}
                if 0 in rest:
                    continue
                can = sum(m for m in rest if m.bit_count() == 1)
                witnessed |= can
                records.append(y | (extract(can, keep) << 32))
            if witnessed == U:
                valid[Q] = sorted(records)
        computed = [(q, sorted(records)) for q, records in fam(A, B, Y)]
        require(len(computed) == len(valid) and dict(computed) == valid, "exact sublists")
    return (1 << len(pairs), len(Y), len(Y) * n, empty, total, len(valid))


def controls():
    two = (226, 209, 168, 84, 42, 21, 11, 7)
    one = (232, 208, 168, 85, 42, 21, 11, 7)
    more = (224, 464, 168, 340, 298, 21, 11, 7, 26)
    cycle = tuple((1 << ((i + 1) % 8)) | (1 << ((i - 1) % 8)) for i in range(8))
    examples = [
        (cycle, cycle),
        (W, W),
        (one, W),
        (two, W),
        (one, one),
        (two, two),
        (X, X),
        (more, more),
    ]
    values = [reference(L, A) for L, A in examples]
    totals = tuple(map(sum, zip(*values)))
    report("Direct controls", len(examples), totals)
    require(
        totals == (78080, 999, 8851, 1001, 8448, 181) and values[0][1] == 0,
        "positive and negative controls",
    )


if __name__ == "__main__":
    controls()
