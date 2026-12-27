"""Last selection and transfer for order 71. See SEVENTY_ONE.md.

Use python3 -I -B step71.py, Python 3.10+ and python-sat.
There are no stored data or lists of surviving graphs to trust.
"""

from pathlib import Path
import sys
from itertools import combinations
from functools import lru_cache
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from supply import GOOD
from links13 import (
    bits,
    cliques,
    complete,
    require,
    representative,
    failed,
    root_blocks,
    enumerate_links,
    filter_states,
)


# At order seventy the initial spare vertex may be unavailable.
# These two extra sufficient triples are proved in paths/RESERVES.md.
ROWS = {0: ((2, 6, 6), (3, 4, 6)), **GOOD}


def basic(a, spare=1):
    n = len(a)
    d = [max(q.bit_count(), 2) for q in a]

    def walk(mask, size, x, y, z):
        while mask:
            m = mask & -mask
            mask ^= m
            j = m.bit_length() - 1
            v = d[j]
            if v >= z:
                b, c, e = y, z, v
            elif v >= y:
                b, c, e = y, v, z
            else:
                b, c, e = max(x, v), y, z
            k = size + 1
            if k >= 3:
                need = k - 3 + spare
                if need >= 5:
                    return True
                if any(b >= r and c >= s and e >= t for r, s, t in ROWS[need]):
                    return True
            if walk(mask & ~a[j], k, b, c, e):
                return True
        return False

    return walk((1 << n) - 1, 0, 0, 0, 0)


def succeeds(a, spare=1):
    # Basic sets also prune partial graphs at the floor of two.
    if basic(a, spare):
        return True
    n = len(a)
    for K in combinations(range(n), 3):
        if any(a[x] >> y & 1 for x, y in combinations(K, 2)):
            continue
        pool = ((1 << n) - 1) ^ sum(1 << l for l in K)
        for l in K:
            # A retained neighbour on an edge to a leaf needs a triangle
            # in the centre link. Other retained neighbours are unrestricted.
            for u in bits(a[l]):
                if not a[u] & a[l]:
                    pool &= ~(1 << u)

        def works(R):
            adj = [a[i] & R for i in K]
            d = [(a[i] & ~R).bit_count() for i in K]
            if min(d) < 2:
                return False
            if R.bit_count() + spare >= 5:
                return True
            row = ROWS[spare + R.bit_count()]

            def fits(terms):
                x, y, z = sorted(terms)
                return any(x >= p and y >= q and z >= r for p, q, r in row)

            if fits([2 if b and t == 3 else t for b, t in zip(adj, d)]):
                return True
            if R.bit_count() != 1 or sum(bool(b) for b in adj) != 1:
                return False
            # Alternative retained vertex on the same side.
            s = R.bit_length() - 1
            j = adj.index(R)
            if d[j] != 3:
                return False
            alt = a[s] & a[K[j]]
            for i in K:
                if i != K[j]:
                    alt &= ~a[i]
            return bool(alt) and fits(d)

        def extend(pool, R):
            while pool:
                u = pool & -pool
                pool ^= u
                if works(R | u) or extend(pool & ~a[u.bit_length() - 1], R | u):
                    return True
            return False

        if extend(pool, 0):
            return True
    return False


@lru_cache(None)
def possible_links(n, cap, low, spare=1):
    """Unlabelled K4-free graphs failing the selection test with at most cap edges, minimum degree >= low."""
    if n == 1:
        return {(0,)} if low == 0 and cap >= 0 else set()
    if n * low > 2 * cap:
        return set()
    result = set()
    for a in possible_links(n - 1, cap - low, max(0, low - 1), spare):
        degrees = tuple(m.bit_count() for m in a)
        room = cap - sum(degrees) // 2
        triangles = tuple(cliques(a, 3))
        # Attach a minimum-degree vertex. Deleting one loses at least
        # low edges and lowers every other degree by at most one.
        for d in range(low, min(room, min(degrees) + 1) + 1):
            required = sum(1 << i for i, t in enumerate(degrees) if t < d)
            left = d - required.bit_count()
            if left < 0:
                continue
            for extension in combinations(bits(((1 << (n - 1)) - 1) ^ required), left):
                m = required | sum(1 << i for i in extension)
                if any(m & t == t for t in triangles):
                    continue
                b = tuple(z | (((m >> i) & 1) << (n - 1)) for i, z in enumerate(a)) + (m,)
                if not succeeds(b, spare):
                    result.add(representative(b))
    return result


def edgecount(a):
    return sum(t.bit_count() for t in a) // 2


def candidates(g, *, labelled=False):
    """Keep every spanning subgraph with >=14 edges and the spoke condition."""
    edges = [tuple(bits(e)) for e in cliques(g, 2)]

    def walk(a, left, start):
        if all(not complete(a, row) for row in a):
            yield a if labelled else representative(a)
        if not left:
            return
        for j in range(start, len(edges)):
            i, k = edges[j]
            if min(a[i].bit_count(), a[k].bit_count()) <= 2:
                continue
            b = list(a)
            b[i] ^= 1 << k
            b[k] ^= 1 << i
            yield from walk(tuple(b), left - 1, j + 1)

    yield from walk(g, len(edges) - 14, 0)


def all_dense():
    for h, cap in ((9, 23), (10, 20), (11, 16)):
        graphs = [g for g in possible_links(h, cap, 2) if edgecount(g) >= 14]
        forms = {a for g in graphs for a in candidates(g)}
        output = []
        for a in sorted(forms):
            states = failed(a)
            if states:
                output.append((a, states))
        print(
            "dense",
            h,
            sorted(Counter(map(edgecount, graphs)).items()),
            len(forms),
            len(output),
            sum(len(s) for a, s in output),
            flush=True,
        )
        yield from output


def transfer(dense):
    # The low-edge links include every link of order eight, however dense.
    links, live = enumerate_links()
    for a, states in dense.items():
        require(a not in links, "overlap")
        live[a] = (1 << len(states)) - 1
        links[a] = tuple(root_blocks(a, states, j) for j in range(len(a)))
    while True:
        print(
            "transfer",
            len(live),
            sum(x.bit_count() for x in live.values()),
            len(live.keys() & dense.keys()),
            flush=True,
        )
        new = filter_states(links, live)
        if new == live:
            break
        live = new
    require(not live.keys() & dense.keys(), "a dense link still survives")
    print("Every link of order at least nine has at most thirteen edges.")


def main():
    transfer(dict(all_dense()))


if __name__ == "__main__":
    main()
