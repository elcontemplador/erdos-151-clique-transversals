"""Enumerate the two layers G[T], F[T] at an active centre. See SELECTION.md."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bindings import (
    reduce,
    or_,
    require,
    report,
    size,
    robust,
    representative,
    succeeds,
    complete,
    maximal,
    edges,
    bits,
    u,
    lib,
    children,
)

# Rows are (partial graphs of that order, completed hosts, sublinks).
EXPECTED = {
    0: (
        (6203, 2856, 918),
        (29992, 14186, 46113),
        (38872, 18103, 411003),
        (15366, 5339, 44328),
        (977, 756, 700),
    ),
    1: ((2207, 624, 211), (2277, 420, 418), (1177, 129, 70), (361, 34, 16), (18, 11, 3)),
}


def hosts(s):
    caps = {h: h * h // 3 if s else (118 - 7 * h) // 2 for h in range(8, 13)}
    pool = {(0,)}
    for n in range(2, 13):
        # If >=2 vertices are still missing their degrees require >=3 more edges.
        limits = [
            max(
                (
                    cap - (0 if h == n else 2 if h == n + 1 else 3)
                    for h, cap in caps.items()
                    if h >= n and h - n + i >= 2
                ),
                default=-1,
            )
            for i in range(3)
        ]
        new = set()
        for a in pool:
            z = lib.children69((u * len(a))(*a), len(a), s, *limits, children)
            require(0 <= z <= 1 << len(a), "child count")
            for m in children[:z]:
                b = tuple(row | ((m >> i & 1) << len(a)) for i, row in enumerate(a)) + (m,)
                new.add(representative(b))
        pool = new
        if n >= 8:
            desired = [
                a
                for a in sorted(pool)
                if size(a) <= caps[n]
                and min(map(int.bit_count, a)) >= 2
                and robust(a)
                and not succeeds(a, s)
            ]
            yield n, len(pool), desired


def sublinks(L, s):
    """Traverse edge deletions. B is the list of still permitted demands."""
    n = len(L)
    T = u * n
    base = T(*L)
    E = edges(L)
    ell = len(E)
    ends = tuple(tuple(bits(e)) for e in E)
    cap = 10**6 if s else 118 - 7 * n
    out = []

    def visit(A, B, start, m, d):
        # h_i - 8 >= max(0, 4 - n + p_i) by (1). Removing another edge increases the base cost
        # by 2 and can lower the additional terms by at most 2.
        if 4 * ell - 2 * m + sum(max(0, 4 - n + t) for t in d) > cap:
            return
        if reduce(or_, B, 0) != (1 << n) - 1:
            return
        v = lib.adversary(n, base, T(*A))
        require(v < 1 << 60, ("boundary search", L, A, v))
        if not v & 1:
            return
        if all(not complete(A, x) for x in A) and (L == A or not succeeds(L, s, A, test=2)):
            out.append((s, L, A))
        # Neither of the last two filters was used to stop recursion.
        for k in range(start, ell):
            i, j = ends[k]
            if min(d[i], d[j]) <= 2:
                continue
            w = list(A)
            w[i] ^= 1 << j
            w[j] ^= 1 << i
            t = list(d)
            t[i] -= 1
            t[j] -= 1
            nextb = tuple(x for x in B if x & E[k] != E[k])
            visit(tuple(w), nextb, k + 1, m - 1, t)

    visit(L, tuple(maximal(L)), 0, ell, tuple(map(int.bit_count, L)))
    return out


def generate(s):
    rows = []
    for n, count, graphs in hosts(s):
        start = len(rows)
        for L in graphs:
            rows.extend(sublinks(L, s))
        hist = (count, len(graphs), len(rows) - start)
        report("Census s", s, "order", n, hist)
        require(hist == EXPECTED[s][n - 8], ("census", n, s, hist))
    return rows


def both():
    rows = generate(1)
    rows.extend(generate(0))
    require(len(rows) == 503780, "initial family")
    return rows


if __name__ == "__main__":
    both()
