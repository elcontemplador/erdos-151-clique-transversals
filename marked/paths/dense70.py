"""Dense links at order seventy. See ../SEVENTY.md and RESERVES.md.

Run python3 -I -B dense70.py after the marked selection checks.
The graphs and the transfer states are all generated from scratch.
"""

import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations as choose
from pathlib import Path
from time import perf_counter as clock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "threshold"))
from links13 import bits, failed, representative, require
from step71 import candidates, edgecount, possible_links, transfer


@lru_cache(None)
def sufficient(degrees, retained, size, paired, limit, missing_i, missing_j, exchanges, spare):
    """Test every possible overlap, also after replacing points to avoid a 4-cycle."""

    def test(s, extra_i, extra_j):
        drops = size + spare - s
        if drops < 0:
            return False
        adjusted = (degrees[0] + s + extra_i, degrees[1] + s + extra_j, degrees[2])
        # A four-point reserve obtained by shrinking a larger one, or
        # using a retained point, may need all four edges of a cycle.
        x, y, w = sorted(
            2 if m == 3 and ((retained >> i) & 1 or (i < 2 and s > 0)) else m
            for i, m in enumerate(adjusted)
        )
        if drops >= 4:
            return True
        if drops == 3:
            return w >= 3
        if drops == 2:
            return y >= 3 or w >= 4
        if drops == 1:
            if y >= 3 and w >= 4:
                return True
            return x >= 3 and (paired or (size == 1 and retained.bit_count() in (1, 3)))
        if y >= 3 and w >= 6:
            return True
        return paired and (x >= 4 or (x >= 3 and y >= 5))

    if not test(0, 0, 0):
        return False
    # Positive minimum intersection. Points omitted by j also disappear at i.
    for s in range(1, limit + 1):
        if not test(s, missing_j, missing_i):
            return False
    # A zero minimum can increase when we correct exterior four-cycles.
    for s in range(1, exchanges + 1):
        if not test(s, 0, 0):
            return False
    return True


def selection(L, spare, A=None):
    """Try independent or singly adjacent triples, retaining extra points."""
    n = len(L)
    full = (1 << n) - 1
    d = tuple(s.bit_count() for s in L)
    # Edges on triangles within L.
    good = [sum(1 << j for j in bits(L[i]) if L[i] & L[j]) for i in range(n)]

    def triples():
        for i, j, k in choose(range(n), 3):
            if (L[i] >> j | L[i] >> k | L[j] >> k) & 1:
                continue
            yield (i, j, k), False, 0, 0, 0, 0
        for i in range(n):
            for j in bits(good[i] & ~((1 << (i + 1)) - 1)):
                m = max(d[i], d[j])
                bound = 7 - m
                di = dj = 0
                changes = int(d[i] == 3) + int(d[j] == 3)
                common = (L[i] & L[j]).bit_count()
                if A is not None:
                    di, dj = d[i] - A[i].bit_count(), d[j] - A[j].bit_count()
                    bound = min(bound, 7 - d[i] - dj, 7 - d[j] - di)
                    if A[i] >> j & 1:
                        bound = min(bound, 3 - common)
                    if d[i] == d[j] == 4 and A[i] == A[j] and di == dj == 1:
                        bound = min(bound, 1)
                else:
                    # Either ij occurs in A or both leaves miss at least one edge.
                    bound = min(bound, max(3 - common, 6 - m))
                for k in bits(full ^ (L[i] | L[j])):
                    yield (i, j, k), True, max(0, bound), di, dj, max(0, min(changes, 7 - m))

    def retain(K, paired, limit, di, dj, changes):
        i, j, k = K
        mask = (1 << i) | (1 << j) | (1 << k)
        pool = full ^ mask
        for u in K:
            pool &= ~(L[u] ^ good[u])
        if paired:
            pool &= ~(L[i] & L[j])

        def extend(R, P):
            adj = tuple(L[u] & R for u in K)
            deg = tuple(d[u] - q.bit_count() for u, q in zip(K, adj))
            if min(deg) < 2:
                return False
            seen = sum(1 << r for r, q in enumerate(adj) if q)
            if sufficient(deg, seen, R.bit_count(), paired, limit, di, dj, changes, spare):
                return True
            while P:
                v = P & -P
                P ^= v
                w = v.bit_length() - 1
                if (L[w] ^ good[w]) & R:
                    continue
                t = (R | mask) & L[w]
                if any(L[p] & t for p in bits(t)):
                    continue
                if extend(R | v, P):
                    return True
            return False

        return extend(0, pool)

    return any(retain(*row) for row in triples())


def independent_four(L):
    high = sum(1 << k for k, m in enumerate(L) if m.bit_count() >= 3)

    def extend(P, t, u):
        while P:
            x = P & -P
            P ^= x
            if t == 3:
                if u + bool(x & high) >= 3:
                    return True
            elif extend(P & ~L[x.bit_length() - 1], t + 1, u + bool(x & high)):
                return True
        return False

    return extend((1 << len(L)) - 1, 0, 0)


def alternatives(L):
    d = [x.bit_count() for x in L]
    for i, adj in enumerate(L):
        if d[i] != 4:
            continue
        row = []
        for s in bits(adj):
            if not adj & L[s]:
                continue
            av = [
                k
                for k in range(len(L))
                if k not in (i, s) and d[k] >= 3 and not (adj | L[s]) >> k & 1
            ]
            if any(not L[u] >> v & 1 for u, v in choose(av, 2)):
                row.append(s)
        if any(L[s] >> t & 1 for s, t in choose(row, 2)):
            return True
    return False


def all_dense():
    output = {}
    for h in range(9, 13):
        for spare in (1, 0):
            t0 = clock()
            cap = h * h // 3 if spare else (114 - 7 * h) // 2
            partial = unresolved = pairs = surviving = 0
            counts = Counter()
            for L in sorted(possible_links(h, cap, 2, spare)):
                e = edgecount(L)
                if e < 14:
                    continue
                partial += 1
                if independent_four(L) or alternatives(L) or selection(L, spare):
                    continue
                unresolved += 1
                for A in candidates(L, labelled=True):
                    if not spare and 7 * h + 2 * e + 2 * (e - edgecount(A)) > 114:
                        continue
                    pairs += 1
                    if selection(L, spare, A):
                        continue
                    a = representative(A)
                    states = failed(a)
                    if not states:
                        continue
                    output[a] = states
                    surviving += 1
                    counts[edgecount(a)] += 1
            print(
                h,
                spare,
                cap,
                partial,
                unresolved,
                pairs,
                surviving,
                sorted(counts.items()),
                round(clock() - t0, 1),
                flush=True,
            )
    return output


def main():
    print(
        "order | spare | cap | initial | after selection | pairs | retained | by size | seconds",
        flush=True,
    )
    dense = all_dense()
    print("dense links", len(dense), "states", sum(map(len, dense.values())), flush=True)
    require(len(dense) == 10, "dense count")
    transfer(dense)


if __name__ == "__main__":
    main()
