"""Two small sets of marks. See RESERVES.md. No stored cases are needed."""

import sys
from functools import lru_cache
from itertools import combinations as choose
from itertools import product
from pathlib import Path
from time import perf_counter as clock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from endpoints import CASES, check_endpoints
from leaves70 import edgecount, path_code
from links13 import bits, cliques, graphs, representative, require
from profiles import placements
from supply import allowed, overlays, remap

# Here the endpoint test uses the fact that no triangle carries two
# edges of the same group. Every other shape is tested unconditionally.
SPECIAL = {
    (48, 40, 24, 6, 5, 3),
    (64, 96, 80, 48, 12, 10, 7),
    (96, 80, 72, 36, 34, 25, 7),
    (96, 96, 80, 48, 12, 11, 7),
    (128, 32, 96, 144, 72, 6, 148, 73),
    (128, 128, 192, 96, 96, 24, 28, 7),
}


def core(A):
    return representative(remap(A, [i for i, d in enumerate(A) if d]))


def standard(A):
    return allowed(A) or path_code(A) in CASES


@lru_cache(None)
def options(n, cap):
    return tuple(
        a for k in range(2, n + 1) for a in sorted(graphs(k, cap, 1)) if not any(cliques(a, 3))
    )


def shapes():
    cases = set()
    # With one empty group the marking is already standard.
    for a, b in product(options(5, 6), options(4, 3)):
        for f in overlays(a, b):
            if any(cliques(f, 3)) or standard(f):
                continue
            cases.add(core(f))
    require(len(cases) == 127 and SPECIAL <= cases, "two-set inputs")
    return sorted(cases, key=lambda L: (len(L), edgecount(L), L))


def restrictions(L):
    edges = list(cliques(L, 2))
    patterns = set()
    for p in range(1 << len(edges)):
        supports = [0, 0]
        groups = [[], []]
        for j, m in enumerate(edges):
            i = (p >> j) & 1
            supports[i] |= m
            groups[i].append(m)
        if (
            supports[0].bit_count() > 5
            or supports[1].bit_count() > 4
            or len(groups[0]) > 6
            or len(groups[1]) > 3
        ):
            continue
        banned = set()
        for row in groups:
            for x, y in choose(row, 2):
                if x & y:
                    banned.add(tuple(bits(x ^ y)))
        patterns.add(tuple(sorted(banned)))
    require(patterns, ("no partition", L))
    return sorted(patterns)


def group(L):
    n = len(L)
    a = [-1] * n

    def rec(j, m):
        if j == n:
            yield tuple(a)
        else:
            for i in bits(m):
                if L[i].bit_count() != L[j].bit_count():
                    continue
                if any((L[i] >> a[p] ^ L[j] >> p) & 1 for p in range(j)):
                    continue
                a[j] = i
                yield from rec(j + 1, m ^ (1 << i))

    yield from rec(0, (1 << n) - 1)


def images(L):
    p = list(group(L))
    n = len(L)
    N = 1 << n
    labels = bytearray(N * N)
    maps = [[sum(1 << g[i] for i in bits(m)) for m in range(N)] for g in p]
    for x in range(N):
        for y in range(x + 1):
            if labels[N * x + y]:
                continue
            yield x, y
            for z in maps:
                u, v = z[x], z[y]
                labels[N * max(u, v) + min(u, v)] = 1


def check(index, L):
    t0 = clock()
    edges = [tuple(bits(w)) for w in cliques(L, 2)]
    bans = restrictions(L) if L in SPECIAL else [()]
    cuts = sum(check_endpoints(len(L), edges, m) for m in bans)
    tested, sent, profiles, difficult, exact = placements(L, images(L))
    require(not exact, ("full profiles", L, sorted(exact)))
    print(
        index,
        len(bans),
        cuts,
        tested,
        sent,
        profiles,
        difficult,
        round(clock() - t0, 1),
        flush=True,
    )
    return len(bans), cuts, tested, sent, profiles, difficult


def main():
    rows = shapes()
    print(
        "index | endpoint tests | cuts | sizes | detailed | profiles | unresolved | seconds",
        flush=True,
    )
    start, stop = map(int, sys.argv[1:]) if sys.argv[1:] else (0, len(rows))
    require(0 <= start < stop <= len(rows), "range")
    output = [check(i, rows[i]) for i in range(start, stop)]
    print("two-set range", start, stop, "totals", *map(sum, zip(*output)), flush=True)


if __name__ == "__main__":
    main()
