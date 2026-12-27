"""Extra pair selections in a K4-free host, for the order-70 argument.

Run python3 -I -S -B pairs70.py. The project imports sit beside this file
and in ../threshold. See SEVENTY_TF.md for the precise claim.
"""

from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from marks import (
    bits,
    cliques,
    graphs,
    require,
    cyc6,
    tests,
    base,
    nominal,
    cover_extras,
    profile,
    choose,
)

SPECIAL = ("8", "54", "522", "333", "432", "442", "22222")
REJECT = ([1, 1, 2, 2, 2, 2, 3, 3], [1, 2, 2, 2, 2, 2, 2, 3])


def paths(code):
    out = []
    for h in map(int, code):
        p = len(out)
        for i in range(h):
            out.append((1 << (p + i - 1) if i else 0) | (1 << (p + i + 1) if i + 1 < h else 0))
    return tuple(out)


def endpoint(L):
    n = len(L)
    W = range(n)
    E = {pair: 1 << idx for idx, pair in enumerate(combinations(W, 2))}

    def clique(vertices):
        return sum(E[e] for e in combinations(vertices, 2))

    mark = sum(bit for (i, j), bit in E.items() if L[i] & (1 << j))
    T = [clique(q) for q in combinations(W, 3)]
    bad = [clique(q) for q in combinations(W, 4)]
    T0 = [u for u in T if not u & mark and not any(m & (u | mark) == m for m in bad)]
    all_pairs = (1 << len(E)) - 1

    @lru_cache(None)
    def available(red):
        forbidden = red
        for u in T:
            missing = u & ~red
            require(missing, "red triangle")
            if not (missing & (missing - 1)):
                forbidden |= missing
        return all_pairs ^ forbidden

    def colour(red, need):
        can = available(red)
        if not need:
            while can:
                # Favour edges that hit more remaining host triangles.
                e = max(
                    (i for i in E.values() if i & can),
                    key=lambda e: sum(1 for u in T0 if u & e and not u & red),
                )
                red |= e
                can = available(red)
            return red
        todo = min((u & can for u in need), key=int.bit_count)
        while todo:
            e = todo & -todo
            answer = colour(red | e, [u for u in need if not u & e])
            if answer is not None:
                return answer
            todo -= e
        return None

    cuts = []

    @lru_cache(None)
    def prove(host):
        # If every triangle induced by host is covered, then every possible
        # extension that violates the colouring must add a missed triangle.
        if any(m & host == m for m in bad):
            return
        for missed in cuts:
            if all(u & host != u for u in missed):
                break
        else:
            chosen = colour(mark, [u for u in T0 if u & host == u])
            require(chosen is not None, (L, host))
            missed = [u for u in T0 if not u & chosen]
            require(all(u & host != u for u in missed), "no progress")
            cuts.append(missed)
        for u in missed:
            prove(host | u)

    prove(mark)
    stats = len(cuts), prove.cache_info().currsize
    prove.cache_clear()
    available.cache_clear()
    return stats


def partition():
    # A K4-free graph on 10 vertices has an independent triple by
    # R(3,4)=9. Remove it and put the vertices back independently.
    tally = 0
    for H in graphs(7, 21, 0):
        edges = tuple(cliques(H, 2))
        tri = tuple(cliques(H, 3))
        clean = [x for x in range(128) if all(x & t != t for t in tri)]
        sides = [s for s in clean if s < 64 and (127 ^ s) in clean]
        require(sides, "partition")
        if any(all(((e & s) != e) for e in edges) or all(e & s for e in edges) for s in sides):
            continue
        ways = set()
        for x in clean:
            inside = [e for e in edges if e & x == e]
            feasible = 0
            for j, s in enumerate(sides):
                if all(e & s != e for e in inside) or all(e & s for e in inside):
                    feasible |= 1 << j
            ways.add(feasible)

        for a, b, c in combinations_with_replacement(ways, 3):
            require(a & b & c, "missed partition")
            tally += 1
    require(len(graphs(7, 21, 0)) == 685 and tally == 120, "partition counts")
    print("ten endpoints", len(graphs(7, 21, 0)), tally, flush=True)


def incoming():
    # The smaller t=8 list already covers the old inputs with
    # at most seven edges. Pure six-cycles are handled separately.
    for n in range(2, 9):
        for L in sorted(graphs(n, 8, 1)):
            deg = sorted(z.bit_count() for z in L)
            if sum(deg) == 16 and deg not in REJECT and not any(cliques(L, 3)) and not cyc6(L):
                yield L


def states(code):
    # Reverse each path and permute equal components.
    def seq(k):
        for v in product(range(4), repeat=k):
            if v <= v[::-1]:
                yield v

    for blocks in product(*(seq(int(k)) for k in code)):
        if any(len(A) == len(B) and A > B for A, B in zip(blocks, blocks[1:])):
            continue
        L = sum(blocks, ())
        ids = tuple(0 if d == 0 else 3 - d if d in (1, 2) else 3 for d in L)
        flipped = []
        k = 0
        for g in blocks:
            b = ids[k : k + len(g)]
            flipped.append(min(b, b[::-1]))
            k += len(g)
        if tuple(sorted(flipped, key=lambda v: (-len(v), v))) < blocks:
            continue
        yield (
            sum(1 << j for j, v in enumerate(L) if v & 1),
            sum(1 << j for j, v in enumerate(L) if v & 2),
        )


def size_test(L, t, code=None):
    """Use the two numerical tests of PAIR with no retained common vertex."""
    n = len(L)
    tested = sent = 0
    retained = set()
    full = (1 << n) - 1
    pp, ee, hh = tests(L)
    positions = states(code) if code else ((x, y) for x in range(full + 1) for y in range(x + 1))
    for x, y in positions:
        px, py = pp[x], pp[y]
        C = x & y
        if ee[C] or min(px, py) < 9 - t:
            continue
        p = px + py
        E = ee[full] - ee[x] - ee[y]
        if p + E + base(t) <= 10:
            continue
        z = n - (x | y).bit_count()
        a0 = (x ^ C).bit_count()
        b0 = (y ^ C).bit_count()
        for c in range(
            max(C.bit_count(), 2), min(t - 2 + px - a0, t - 2 + py - b0, base(t) + p + E - 1) + 1
        ):
            amin = max(0, 7 - c, 2 - (t - 9 + py), (hh[x] & ~C).bit_count())
            bmin = max(0, 7 - c, 2 - (t - 9 + px), (hh[y] & ~C).bit_count())
            total = max(amin + bmin, 10 - c)
            for a in range(amin, total - bmin + 1):
                b = total - a
                tested += 1
                if nominal(t, c, a, b, p, 0, z, E, 7):
                    continue
                if cover_extras(t, c, a, b, p, 0, E, 7, L, x, y):
                    continue
                sent += 1
                retained.update(profile(L, x, y, c, a, b, px, py))
    return tested, sent, retained


def shape(n, M):
    A = [0] * n
    for e in M:
        i, j = bits(e)
        A[i] |= 1 << j
        A[j] |= 1 << i
    return tuple(A)


@lru_cache(None)
def maximal_tf(n):
    E = list(choose((1 << n) - 1, 2))
    ans = []
    A = [0] * n
    edges = []

    def go(t):
        if t == len(E):
            if all(A[i] >> j & 1 or A[i] & A[j] for i, j in combinations(range(n), 2)):
                ans.append(frozenset(edges))
            return
        i, j = bits(E[t])
        if not A[i] & A[j]:
            A[i] |= 1 << j
            A[j] |= 1 << i
            edges.append(E[t])
            go(t + 1)
            edges.pop()
            A[i] ^= 1 << j
            A[j] ^= 1 << i
        go(t + 1)

    go(0)
    return tuple(ans)


@lru_cache(None)
def large(n, r):
    return [frozenset(e << r for e in M) for M in maximal_tf(n)]


def allowed(n, M, A, B):
    if len(M) > 8:
        return False
    H = shape(n, M)
    deg = sorted(t.bit_count() for t in H if t)
    if len(deg) > 8 or deg in REJECT:
        return False
    if any(cliques(H, 3)):
        return False
    if len(M) >= 6 and cyc6(H):
        if len(M) != 6:
            return False
        # Each alternating triple must contain two vertices within
        # the same exclusive side. Their pair was absent even in the
        # maximal extension, so cannot form an edge in the true host.
        for I in combinations([i for i in range(n) if H[i]], 3):
            mask = sum(1 << j for j in I)
            if any(H[i] & mask for i in I):
                continue
            if max((mask & A).bit_count(), (mask & B).bit_count()) < 2:
                return False
    return True


def solve(row):
    c, a, b, z, p, marks = row
    M = frozenset(e >> c for e in marks if not e & ((1 << c) - 1))
    return detailed(a, b, z, 5 + p - c + z, M)


@lru_cache(None)
def detailed(a, b, z, need, M):
    A = (1 << a) - 1
    B = ((1 << b) - 1) << a
    Z = ((1 << z) - 1) << (a + b)
    n = a + b + z
    M1 = {e for e in M if e & A == e}
    M2 = {e for e in M if e & B == e}
    options = list(choose(A | B | Z, need))
    # Prefer few crossing marks, many untouched outside points
    # and approximately equal numbers on the sides.
    options.sort(
        key=lambda s: (
            sum(e & s == e and not (e & A == e or e & B == e) for e in M),
            -(Z & s).bit_count(),
            abs((s & A).bit_count() - (s & B).bit_count()),
        )
    )
    for L in large(a, 0):
        if not L >= M1:
            continue
        for R in large(b, a):
            if not R >= M2:
                continue
            allof = L | R | M
            if not any(allowed(n, [e for e in allof if e & s == e], A, B) for s in options):
                return False
    return True


def enlarged(t, side):
    c, a, b, z, p, marks = t
    k = c + (a if side else a + b)
    low = (1 << k) - 1
    return (
        c,
        a + int(side),
        b + 1 - int(side),
        z,
        p,
        tuple((e & low) + ((e & ~low) << 1) for e in marks),
    )


def run():
    six = (34, 5, 10, 20, 40, 17)
    cases = list(incoming())
    require(len(cases) == 44, "input count")
    partition()
    small = [
        L
        for n in range(2, 9)
        for L in sorted(graphs(n, 7, 1))
        if not any(cliques(L, 3)) and not cyc6(L)
    ]
    require(len(small) == 116, "small input count")
    for group in (small, cases):
        report = [endpoint(L) for L in group]
        print("endpoints", len(group), *map(sum, zip(*report)), flush=True)
    for t, group in (
        (6, small),
        (8, small),
        (8, cases + [six]),
        (10, [L for L in small if sum(y.bit_count() for y in L) <= 12]),
    ):
        total = 0
        for L in group:
            size, sent, rest = size_test(L, t)
            require(not sent and not rest, ("numerical", t, L))
            total += size
        print("level", t, len(group), total, flush=True)
    for code in SPECIAL + ("cycle",):
        L = paths(code) if code != "cycle" else six
        if len(L) == 9:
            print("endpoints", code, *endpoint(L), flush=True)
        size, sent, rest = size_test(L, 10, None if code == "cycle" else code)
        left = [row for row in sorted(rest) if not solve(row)]
        print(code, size, sent, len(rest), len(left), flush=True)
        if code == "333":
            require(left == [(4, 3, 3, 0, 6, (17, 34, 68, 129, 258, 516))], ("exact case", left))
            for side in (True, False):
                require(solve(enlarged(left[0], side)), "enlargement")
        else:
            require(not left, (code, left))
    print("Pair checks passed.")


if __name__ == "__main__":
    run()
