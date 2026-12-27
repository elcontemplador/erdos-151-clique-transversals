"""Host links and their spanning sublinks for the order-69 calculation.
All vertices are numbered from zero. Graphs are tuples of adjacency masks.
Python 3.10+ and the standard library.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "threshold"))
from links13 import bits, induced, representative, tables, require

T0 = time.perf_counter()


def report(*s):
    print(*s, f"({time.perf_counter() - T0:.1f} s)", flush=True)


def size(g):
    return sum(map(int.bit_count, g)) // 2


def edges(g):
    return tuple((1 << i) | (1 << j) for i, row in enumerate(g) for j in bits(row) if i < j)


def independent(g):
    def extend(avail, chosen):
        yield chosen
        while avail:
            b = avail & -avail
            avail -= b
            yield from extend(avail & ~g[b.bit_length() - 1], chosen | b)

    yield from extend((1 << len(g)) - 1, 0)


def robust(g):
    # Every two-colouring has at least two uncut edges.
    for e in edges(g):
        todo = (1 << len(g)) - 1
        while todo:
            front = todo & -todo
            while front:
                todo &= ~front
                nxt = 0
                for i in bits(front):
                    r = g[i]
                    if e >> i & 1:
                        r &= ~e
                    if r & front:
                        break
                    nxt |= r
                else:
                    front = nxt & todo
                    continue
                break
            if front:
                break
        else:
            return False
    return True


def simple(g, s):
    d = tuple(map(int.bit_count, g))
    # These conditions persist on passing to a larger induced supergraph.
    if max(d) >= 8 - s:
        return False
    for J in independent(g):
        b = J.bit_count() - 4 + s
        if b < 0:
            continue
        if b >= 4:
            return False
        x, y, z = sorted(d[i] for i in bits(J))[-3:]
        if b == 3 and z >= 3:
            return False
        if b == 2 and (y >= 3 or z >= 4):
            return False
        if b == 1 and (x >= 3 or (y >= 3 and z >= 4) or z >= 6):
            return False
        if b == 0 and y >= 3 and z >= 6:
            return False
        if sum(d[i] >= 4 for i in bits(J)) >= 4:
            return False
    return True


def grow(g, low, cap):
    # Add a new minimum-degree vertex. Its neighbourhood must be independent.
    n = len(g)
    d = tuple(map(int.bit_count, g))
    for k in range(low, min(cap - size(g), min(d) + 1) + 1):
        need = sum(1 << i for i, t in enumerate(d) if t < k)
        if need.bit_count() > k:
            continue
        for extra in combinations(bits(((1 << n) - 1) ^ need), k - need.bit_count()):
            m = need | sum(1 << i for i in extra)
            if any(g[i] & m for i in bits(m)):
                continue
            yield tuple(row | (((m >> i) & 1) << n) for i, row in enumerate(g)) + (m,)


def hosts(s):
    caps = {h: h * h // 4 if s else (118 - 7 * h) // 2 for h in range(8, 14 - s)}
    pool = {(0,)}
    for n in range(2, max(caps) + 1):
        # If h-n vertices remain, their incident edges must add at least
        # 0, 2, or 3 edges for h-n equal to 0, 1, or at least 2.
        ceilings = [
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
        low = next((i for i in range(3) if ceilings[i] >= 0), 3)
        new = set()
        for g in pool:
            for a in grow(g, low, ceilings[2]):
                if size(a) > ceilings[min(a[-1].bit_count(), 2)]:
                    continue
                if simple(a, s):
                    new.add(representative(a))
        pool = new
        if n >= 8:
            for a in sorted(pool):
                if size(a) <= caps[n] and min(map(int.bit_count, a)) >= 2 and robust(a):
                    yield a


@lru_cache(12000)
def projection(g, p):
    """For each p-bit spoke pattern, the set of boundary colourings allowing it."""
    E = edges(g)
    full, red = tables(len(E))
    rows = [0] * (1 << p)
    for m in range(1 << len(g)):
        legal = full
        for e, r in zip(E, red):
            if (m & e) == 0:
                legal &= r
            if (m & e) == e:
                legal &= ~r
            if not legal:
                break
        rows[m % (1 << p)] |= legal
    return tuple(rows)


def root(g, i):
    nbr = g[i]
    other = (1 << len(g)) - 1 ^ nbr ^ (1 << i)
    return projection(induced(g, tuple(bits(nbr)) + tuple(bits(other))), nbr.bit_count())


def can_meet_eight(g, i):
    # Necessary test for four pages when the opposite link has order eight.
    fail = once = twice = 0
    P = root(g, i)
    for j, u in enumerate(P):
        if j.bit_count() != 2:
            fail |= u
            continue
        fail |= (u & P[15 ^ j]) | (u & twice)
        twice |= u & once
        once |= u
    return bool(once & ~fail)


@lru_cache(10000)
def triples(g, s):
    need = {}
    for J in independent(g):
        for t in combinations(bits(J), 3):
            need[t] = min(need.get(t, 100), 25 - s - J.bit_count())
    return tuple(need.items())


def successful(order, values):
    # Choose the independent, medium and large reserves in all six orders.
    for (i, j, k), cost in order:
        a, b, c = values[i][:3]
        d, e, f = values[j][:3]
        h, l, m = values[k][:3]
        if max(a + max(e + m, l + f), d + max(b + m, l + c), h + max(b + f, e + c)) >= cost:
            return True
    return False


def basic(d, p, h):
    return (
        d + 2 + int(h >= 9 and p == 2),
        d + (4 if p <= 3 else 3),
        d + min(5, max(3, (8 if h >= 9 else 7) - p)),
    )


def subgraphs(g):
    E = edges(g)

    def visit(a, k):
        yield a
        for j in range(k, len(E)):
            u, v = bits(E[j])
            if min(a[u].bit_count(), a[v].bit_count()) < 3:
                continue
            b = list(a)
            b[u] ^= 1 << v
            b[v] ^= 1 << u
            yield from visit(tuple(b), j + 1)

    yield from visit(g, 0)


def initial():
    rows = []
    total = Counter()
    for s in (0, 1):
        for L in hosts(s):
            n = len(L)
            total["hosts", s, n] += 1
            d = tuple(map(int.bit_count, L))
            order = triples(L, s)
            for A in subgraphs(L):
                total["tried"] += 1
                cost = 7 * n + 4 * size(L) - 2 * size(A)
                if not s and cost > 118:
                    continue
                if not robust(A):
                    continue
                p = tuple(map(int.bit_count, A))
                if successful(order, [basic(x, y, 8) for x, y in zip(d, p)]):
                    continue
                h = tuple(
                    9 if q == 4 and not can_meet_eight(A, i) else max(8, q + 4)
                    for i, q in enumerate(p)
                )
                if not s and cost + sum(h) - 8 * n > 118:
                    continue
                if successful(order, [basic(*r) for r in zip(d, p, h)]):
                    continue
                rows.append((s, L, A, h))
    hist = tuple(sum(len(z[1]) == n for z in rows) for n in range(8, 14))
    by_order = tuple(tuple(total["hosts", s, n] for n in range(8, 14)) for s in (0, 1))
    report("Hosts", by_order, "subgraphs", total["tried"], "retained", hist)
    require(by_order == ((7, 60, 520, 605, 267, 0), (7, 25, 33, 10, 6, 0)), "host census")
    require(total["tried"] == 580306 and hist == (48, 446, 1541, 951, 217, 0), "first census")
    return tuple(rows)


if __name__ == "__main__":
    initial()
