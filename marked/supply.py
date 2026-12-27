"""Independent leaves and the price of retaining exterior points.

Python 3.10+ and python-sat as for marks.py. See SUPPLY.md.
"""

import sys
from pathlib import Path
from functools import lru_cache
from itertools import combinations as choose, permutations, product

sys.path.insert(0, str(Path(__file__).resolve().parent))
from marks import bits, representative, graphs, failed, cliques, complete, require, cyc6

# Rows sorted by common-neighbour count. A larger count is helpful.
GOOD = {
    1: ((2, 4, 6), (3, 3, 4)),
    2: ((2, 3, 4), (3, 3, 3)),
    3: ((2, 2, 4), (2, 3, 3)),
    4: ((2, 2, 3),),
    5: ((2, 2, 2),),
}


def four_cycle():
    """Only the eight-neighbour case needs a link test at a leaf."""
    tested = 0
    for a in graphs(8, 28, 2):
        if any(complete(a, m) for m in a) or not failed(a):
            continue
        for j, C in enumerate(a):
            if C.bit_count() != 3:
                continue
            tested += 1
            rest = 255 ^ C ^ (1 << j)
            # If a full C4 on the four outside points is needed, its
            # two classes are independent even in the smaller link.
            for pair in choose(bits(rest), 2):
                U = sum(1 << v for v in pair)
                V = rest ^ U
                if any(a[v] & I for I in (U, V) for v in bits(I)):
                    continue
                require(
                    any(a[v] & U and a[v] & V for v in bits(C)),
                    ("possible full four-cycle", a, j, U),
                )
    require(tested == 202, "degree-three roots")
    print("spokes with three common neighbours", tested, flush=True)


def shape(n, E):
    a = [0] * n
    for u, v in E:
        a[u] |= 1 << v
        a[v] |= 1 << u
    return tuple(a)


def bip(a, b):
    return shape(a + b, product(range(a), range(a, a + b)))


def chain(n, cycle=False):
    return shape(n, ((i, (i + 1) % n) for i in range(n - 1 + cycle)))


types = {
    7: [()],
    6: [()],
    5: [bip(1, 1)],
    4: [bip(1, 2)],
    3: [bip(1, 3), chain(4)],
    2: [bip(1, 4), bip(2, 3), chain(5, True)],
}


def union(A, B, idx):
    n = max(len(A), max(idx, default=-1) + 1)
    L = list(A) + [0] * (n - len(A))
    for j, b in enumerate(B):
        for k in bits(b):
            L[idx[j]] |= 1 << idx[k]
    return tuple(L)


def allowed(L, cap=6):
    return (
        sum(bool(m) for m in L) <= 8
        and sum(m.bit_count() for m in L) <= 2 * cap
        and all(not (d & L[v]) for d in L for v in bits(d))
        and not cyc6(L)
    )


def residual(L, S):
    return tuple((w & ~S) if not (S >> j & 1) else 0 for j, w in enumerate(L))


def remap(A, idx):
    return tuple(sum((1 << j) for j, u in enumerate(idx) if A[v] >> u & 1) for v in idx)


@lru_cache(None)
def parts(B):
    # All choices of shared vertices in B. Permuting new vertices
    # or applying automorphisms of B does not change the overlay.
    m = len(B)
    forreturn = []
    for r in range(m + 1):
        ids = list(range(m))
        seen = set()
        rows = []
        for perm in permutations(ids, r):
            rest = [v for v in ids if v not in perm]
            p = perm + tuple(rest)
            R = remap(B, p)
            if R in seen:
                continue
            for order in permutations(rest):
                seen.add(remap(B, perm + order))
            rows.append(R)
        forreturn.append(rows)
    return forreturn


def overlays(A, B):
    for k, rows in enumerate(parts(B)):
        for chosen in choose(range(len(A)), k):
            o = chosen + tuple(range(len(A), len(A) + len(B) - k))
            for R in rows:
                yield union(A, R, o)


@lru_cache(None)
def pairs(A, B):
    return {(representative(g) if g else ()) for g in overlays(A, B)}


def need(L, limit, cap=6):
    if allowed(L, cap):
        return 0
    if limit == 0:
        return 100
    p = sorted(range(len(L)), key=lambda i: -L[i].bit_count())
    for i in p:
        if not L[i]:
            break
        LL = residual(L, 1 << i)
        if need(LL, limit - 1, cap) <= limit - 1:
            return limit
    return 100


def sufficient(M, d, matching_one):
    if need(M, d) <= d:
        return True
    if not matching_one:
        return False
    # In a real overlap every triangle needs all three colours. If one
    # colour is a star, a K4 and two disjoint triangles are impossible.
    Q = next(cliques(M, 4), None)
    if Q is not None:
        obs = (Q,)
    else:
        obs = next(((t, u) for t, u in choose(tuple(cliques(M, 3)), 2) if not t & u), None)
        if not obs:
            return False
    # The templates may have more edges than the actual prescriptions.
    # At least one edge in this obstruction must be missing.
    for q in obs:
        for i, j in choose(bits(q), 2):
            new = list(M)
            new[i] ^= 1 << j
            new[j] ^= 1 << i
            if not sufficient(tuple(new), d, matching_one):
                return False
    return True


def check_row(c, d):
    count = 0
    for A, B, H in product(*(types[i] for i in c)):
        A, B, H = sorted((A, B, H), key=len, reverse=True)
        for Q in pairs(A, B):
            for M in overlays(Q, H):
                count += 1
                require(sufficient(M, d, max(c) >= 4), (c, d, M))
    print("row", c, "deletions", d, "overlays", count, flush=True)
    return count


def run():
    four_cycle()
    total = sum(check_row(c, d) for d, row in GOOD.items() for c in row)
    print("All leaf checks passed", total)


if __name__ == "__main__":
    if sys.argv[1:] == ["--cycle-only"]:
        four_cycle()
    elif not sys.argv[1:]:
        run()
    else:
        raise SystemExit("usage: supply.py [--cycle-only]")
