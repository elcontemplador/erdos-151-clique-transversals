"""Five-anchor reduction for order 69. Run with CPython 3.10+ and no data files.

The written inequalities and the interpretation of the masks are in ANCHORS.md.
A trace is a mask on the five anchors, an adjacency row is a mask on the link.
"""

from collections import Counter
from functools import lru_cache, reduce
from itertools import combinations as choose, combinations_with_replacement, permutations, product
from operator import and_, or_
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from patterns70 import ALL, BITS, PAIRS, THREES, FOURS, canonical, EXPECTED


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def bits(s):
    while s:
        b = s & -s
        yield b.bit_length() - 1
        s -= b


def mask(points):
    return sum(1 << j for j in points)


def classify(W):
    out = set()
    for u in range(W // 3 + 1):
        for t in range((W - 3 * u) // 2 + 1):
            p = W - 3 * u - 2 * t
            if 2 * p + 3 * t + 4 * u < 15:
                continue
            seen = set()
            for A in combinations_with_replacement(FOURS, u):
                for B in combinations_with_replacement(THREES, t):
                    large = A + B
                    key = canonical(large)
                    if key in seen:
                        continue
                    seen.add(key)
                    # A pair without any witness of size at least three
                    # needs its own trace unless both opposite faces extend.
                    forced = tuple(
                        e
                        for e in PAIRS
                        if not any((g & e) == e for g in large)
                        and not all((ALL ^ b) in A for b in BITS if b & e)
                    )
                    if len(forced) > p:
                        continue
                    for rest in combinations_with_replacement(PAIRS, p - len(forced)):
                        L = large + forced + rest
                        if any(sum(bool(b & g) for g in L) < 3 for b in BITS):
                            continue
                        signatures = {
                            tuple(i for i, g in enumerate(L) if (g & e) == e) for e in PAIRS
                        }
                        if len(signatures) == 10:
                            out.add(canonical(L))
    return out


def blocker_test(traces):
    for e in PAIRS:
        common = reduce(and_, (t for t in traces if t & e == e), ALL)
        if common == e:
            continue
        for b in BITS:
            if e & b and not any(g & common == common ^ b for g in traces):
                return False
    return True


@lru_cache(None)
def local(traces, i):
    # Return the multiset of local traces, and the anchor at each bit.
    return min(
        (
            tuple(
                sorted(
                    mask(k for k, j in enumerate(order) if t >> j & 1) for t in traces if t >> i & 1
                )
            ),
            order,
        )
        for order in permutations([j for j in range(5) if i != j])
    )


def views(traces):
    return [local(traces, i)[0] for i in range(5)]


def least_common(a):
    return min(sum(bool(t & b) for t in a) for b in (1, 2, 4, 8))


def maximal(G):
    # Bron-Kerbosch pivoting, including isolated vertices.
    def visit(C, P, X):
        if not P | X:
            yield C
            return
        pivot = next(bits(P | X))
        for i in bits(P & ~G[pivot]):
            yield from visit(C | 1 << i, P & G[i], X & G[i])
            P ^= 1 << i
            X |= 1 << i

    return tuple(visit(0, (1 << len(G)) - 1, 0))


def rigid(g, cliques):
    # Any retained neighbour i needs a retained member of each
    # required clique that is a nonneighbour of i (possibly i itself).
    terms = [tuple({q & ~row for q in cliques if not q >> i & 1}) for i, row in enumerate(g)]
    full = (1 << len(g)) - 1
    for omit in range(len(g)):
        S = full ^ (1 << omit)
        while S:
            old = S
            for i in bits(S):
                if any(not q & S for q in terms[i]):
                    S ^= 1 << i
            if old == S:
                return False
    return True


@lru_cache(None)
def links(a, order, k, allow_face=False):
    """Four other anchors, shared points in order a, k active singletons."""
    r = len(a)
    out = []
    base = [15 ^ (1 << j) for j in range(4)] + list(a) + [0] * k
    for x, t in enumerate(a, 4):
        for j in bits(t):
            base[j] |= 1 << x
    edges = tuple(choose(range(4, 4 + r + k), 2))
    for present in range(1 << len(edges)):
        g = base.copy()
        for e in bits(present):
            i, j = edges[e]
            g[i] |= 1 << j
            g[j] |= 1 << i
        if k and not all(g[-k:]):
            continue
        d = tuple((u >> 4).bit_count() for u in g[4:])
        if max(d) > 9 - (order - 36):
            continue
        if any(x + y > 18 - (order - 29) for x, y in choose(d, 2)):
            continue
        M = maximal(g)
        if any(t.bit_count() >= 5 for t in M):
            continue
        if rigid(g, [t for t in M if not allow_face or t != 15]):
            out.append((tuple(g), d))
    return out


def unsealed(g, k):
    # Bit j means that some active singleton can be added alone to R_j
    # without any mark. All other retained vertices of the link are
    # the shared points also seeing j.
    if not k:
        return 0
    M = maximal(g)
    return mask(
        j
        for j in range(4)
        if any(
            not any(t >> i & 1 and not t & ~((1 << i) | (g[j] & ~15)) for t in M)
            for i in range(len(g) - k, len(g))
        )
    )


def excess_ten():
    require(classify(10) == EXPECTED, "traces of excess ten")
    for a in ((1, 6, 10), (3, 5, 10)):
        counts = tuple(len(links(a, 38, k)) for k in range(3))
        require(counts == (0, 0, 2), ("three shared", a, counts))
        for g, _ in links(a, 38, 2):
            for j in range(4):
                if (g[j] >> 4).bit_count() == 1:
                    require(unsealed(g, 2) >> j & 1, ("sealed", a, j, g))
    for t in EXPECTED:
        if all(x.bit_count() == 2 for x in t):
            continue
        a = views(t)
        require(all(len(s) == 4 or s in ((1, 6, 10), (3, 5, 10)) for s in a), ("shape", t))
        require(
            any(
                sum(
                    len(a[i]) == 3 and sum((x >> i & 1) & (x >> j & 1) for x in t) == 1
                    for i in range(5)
                    if i != j
                )
                >= 2
                for j in range(5)
            ),
            ("target", t),
        )
    print("excess 10, four trace lists, two link shapes with counts 0,0,2", flush=True)


def private(t, x):
    return any(x & e == e and sum(v & e == e for v in t) == 1 for e in PAIRS)


def at_31(W, t):
    L = views(t)
    rr = list(map(len, L))
    require(min(rr) >= 4 and max(rr) <= 6, ("support", rr))
    if W == 11:
        margins = []
        for i in range(5):
            n = [40 - (j == i) for j in range(5)]
            s = [u - 31 - r for u, r in zip(n, rr)]
            P = sum(5 * x if j == i else 6 * x - 1 for j, x in enumerate(s))
            T = sum(
                7 if x.bit_count() == 3 and private(t, x) else 9 * (x.bit_count() - 2) for x in t
            )
            # At the eight-point support allow 4g <= 0,4,12 without
            # crediting any of the excess contacts at a witness.
            loss = sum(
                ((0, 0, 0, 0, 0, 4, 12)[r] if j == i else int(r >= 5)) for j, r in enumerate(rr)
            )
            margins.append(5 * (P - T) - loss - 598)
        return min(margins)
    s = [9 - r for r in rr]
    P = sum(6 * x - 1 for x in s)
    T = sum(9 * (x.bit_count() - 2) for x in t)
    # A support edge must use a trace of size at least three if
    # at most one exterior point there has trace size exactly two.
    if any(sum(x.bit_count() == 1 for x in a) < 2 for a in L):
        T -= 1
    return 5 * (P - T) - sum(int(r >= 5) for r in rr) - 545


@lru_cache(None)
def options(a):
    keep = set()
    for k in (0, 1):
        for g, d in links(a, 39, k, True):
            # Lower bound for S_i - 51 + 4 E_i. Six internal edges
            # are needed for gain 1, eight for 2, and nine for 3.
            edges = sum(d) // 2
            y = 2
            if len(d) >= 5 and edges >= 6:
                y = -1
            if len(d) >= 6 and edges >= 8:
                y = -4 if edges == 8 else -8
            drop = any(x.bit_count() == 2 and u >= 3 for x, u in zip(a, d))
            keep.add((k, unsealed(g, k), y, drop))
    return keep


def at_30(t):
    L = views(t)
    for a in sorted(L, key=len):
        if least_common(a) <= 1 and not (links(a, 39, 0) or links(a, 39, 1)):
            return None
    require(all(least_common(s) == 1 and len(s) in (4, 5) for s in L), ("bridge", t))
    require(
        all(x.bit_count() == 2 or x.bit_count() == 3 and private(t, x) for x in t), ("triple", t)
    )
    n3 = sum(x.bit_count() == 3 for x in t)
    bound = 50 + 10 * n3
    tests = []
    order = [local(t, i)[1] for i in range(5)]
    for S in range(32):
        # S is the set of anchors with an active singleton.
        rows = []
        for i, a in enumerate(L):
            opts = {}
            for k, free, y, drop in options(a):
                if k != (S >> i & 1):
                    continue
                if any(S & ~(1 << order[i][j]) & ~(1 << i) for j in bits(free)):
                    continue
                p = 9 - len(a) - k
                base = 5 * (p - 2) if p >= 4 else 0
                opts[drop] = min(opts.get(drop, 100), base + y)
            rows.append(opts)
        if all(rows):
            # All five scores are congruent to 4e modulo 5.
            for row in product(*rows):
                for h in range(5):
                    total = sum(ops[d] + (h - ops[d]) % 5 for ops, d in zip(rows, row))
                    tests.append(total + 5 * any(row))
    if not tests:
        return None
    require(min(tests) > bound, (t, min(tests), bound))
    return n3, min(tests), bound


def larger_excess():
    for W in (11, 12):
        all_rows = classify(W)
        traces = sorted(t for t in all_rows if blocker_test(t))
        if W == 11:
            require(all(x.bit_count() <= 3 for t in traces for x in t), "unexpected four-trace")
        small = {a for t in traces for a in views(t) if len(a) == 3}
        for a in small:
            require(not links(a, 39, 0), ("three shared", a))
            if W == 11:
                require(least_common(a) == 1 and not links(a, 39, 1), ("one active", a))
        next_rows = [t for t in traces if all(len(x) > 3 for x in views(t))]
        slack = min(at_31(W, t) for t in next_rows)
        counts = len(all_rows), len(traces), len(small), len(next_rows), slack
        print("excess", W, "z=31", counts, flush=True)
        require(
            counts == {11: (31, 25, 3, 3, 12), 12: (257, 170, 8, 39, 5)}[W] and slack > 0, counts
        )
        if W == 11:
            result = sorted(x for t in next_rows if (x := at_30(t)) is not None)
            print("excess 11 z=30", result, flush=True)
            require(result == [(0, 55, 50), (1, 65, 60), (2, 80, 70)], "scores")


def colours():
    for n in (4, 5):
        edge = tuple(choose(range(n), 2))
        tests = Counter()
        for S in range(1 << len(edge)):
            if n == 5 and S == 1023:
                continue
            G = [0] * n
            E = []
            for j in bits(S):
                u, w = edge[j]
                G[u] |= 1 << w
                G[w] |= 1 << u
                E.append((1 << u) | (1 << w))
            if not all(G):
                continue
            K = maximal(G)
            if n == 4:
                # The simultaneous deletion uses an independent
                # transversal through any specified bridge.
                transversals = [
                    x for x in range(16) if all(x & q for q in K) and not any(x & r == r for r in E)
                ]
                require(reduce(or_, transversals, 0) == 15, ("independent", G))
            subsets = tuple(tuple(j for j, e in enumerate(E) if q & e == e) for q in K)
            tri = [
                mask(j for j, e in enumerate(E) if e & q == e)
                for q in (mask(V) for V in choose(range(n), 3))
                if all(G[i] & q == q ^ (1 << i) for i in bits(q))
            ]
            for R in range(1 << len(E)):
                if any(R & q == q for q in tri):
                    continue
                blue = [q for q, edges in zip(K, subsets) if not any(R >> j & 1 for j in edges)]
                red = [E[j] for j in bits(R)]
                choices = [
                    x
                    for x in range(1 << n)
                    if (n != 4 or x != 15)
                    and all(x & q for q in blue)
                    and not any(x & r == r for r in red)
                ]
                u = reduce(or_, choices, 0) & 15
                require(u.bit_count() >= 3, (n, S, G, R, choices))
                tests[u.bit_count()] += 1
        print("colouring", n, sorted(tests.items()), flush=True)
        require(tests == ({4: 547} if n == 4 else {4: 39738, 3: 96}), tests)


def simultaneous():
    """All possible retained-spoke masks for the four simultaneous changes.

    Anchor 4 is unchanged. The independent-transversal condition is checked
    separately in colours(). Here use only its prescribed bit and one omission.
    """
    targets = (1, 2, 0, 4)
    options = [
        [q for q in range(32) if not q >> i & 1 and q >> j & 1 and q.bit_count() < 4]
        for i, j in enumerate(targets)
    ]
    pairs = list(choose(range(5), 2))
    trials = restored = 0
    for keep in product(*options):

        def spoke(i, j):
            return i == 4 or bool((keep[i] >> j) & 1)

        def protected(i, j):
            return i != 4 and spoke(i, j)

        remaining = {(i, j) for i, j in pairs if not (protected(i, j) or protected(j, i))}
        require(all((i < 3) != (j < 3) for i, j in remaining), "noncrossing pair")
        if not remaining:
            restored += 1
            remaining.add(next((i, j) for i, j in pairs if not (spoke(i, j) and spoke(j, i))))
        require(0 < len(remaining) < 10, "change on the anchors")
        for i, j in pairs:
            if (i, j) in remaining:
                require(not (spoke(i, j) and spoke(j, i)), "bridge triangle left")
                require(
                    not any(
                        tuple(sorted((i, x))) in remaining and tuple(sorted((j, x))) in remaining
                        for x in range(5)
                    ),
                    "anchor triangle left",
                )
            else:
                require(protected(i, j) or protected(j, i), "no bare spoke at a modified end")
        trials += 1
    require(trials == 2401 and restored == 37, "four changes")
    # Give each anchor its worst allowed set of targets (one veto).
    vetos = 0
    for omit in product(*[tuple(j for j in range(5) if i != j) for i in range(5)]):
        require(
            any(
                omit[a] != b and omit[b] != c and omit[c] != a and omit[d] != e
                for a, b, c, d, e in permutations(range(5))
            ),
            ("orientation", omit),
        )
        vetos += 1
    require(vetos == 1024, "veto count")
    print(
        "Simultaneous changes",
        trials,
        "restorations",
        restored,
        "veto functions",
        vetos,
        flush=True,
    )


if __name__ == "__main__":
    excess_ten()
    simultaneous()
    colours()
    larger_excess()
    print("All five-anchor checks passed.")
