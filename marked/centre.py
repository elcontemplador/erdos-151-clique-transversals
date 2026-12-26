"""The order-72 centre check. See README.md."""

from pathlib import Path
import sys
from itertools import combinations
from functools import lru_cache
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from supply import GOOD
from marks import bits, cliques, complete, require, representative


def succeeds(a):
    """Independent sets, retaining the three largest available degrees."""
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
                need = k - 1
                if need >= 5:
                    return True
                if any(b >= r and c >= s and e >= t for r, s, t in GOOD.get(need, ())):
                    return True
            if walk(mask & ~a[j], k, b, c, e):
                return True
        return False

    return walk((1 << n) - 1, 0, 0, 0, 0)


@lru_cache(None)
def possible_links(n, cap, low):
    """Unlabelled K4-free graphs failing the independent-set test with at most cap edges, minimum degree >= low."""
    if n == 1:
        return {(0,)} if low == 0 and cap >= 0 else set()
    if n * low > 2 * cap:
        return set()
    result = set()
    for a in possible_links(n - 1, cap - low, max(0, low - 1)):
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
                if not succeeds(b):
                    result.add(representative(b))
    return result


def edgecount(a):
    return sum(t.bit_count() for t in a) // 2


def run():
    total = 0
    for h in range(9, 14):
        candidates = [a for a in possible_links(h, h * h // 3, 2) if edgecount(a) >= 14]
        print(h, sorted(Counter(map(edgecount, candidates)).items()), flush=True)
        for graph in candidates:
            require(edgecount(graph) <= 15, "unexamined edge count")
            for removed in [0] + (list(cliques(graph, 2)) if edgecount(graph) == 15 else []):
                L = tuple(
                    (row ^ (removed ^ (1 << j))) if removed >> j & 1 else row
                    for j, row in enumerate(graph)
                )
                require(any(complete(L, m) for m in L), ("possible link", graph, removed))
                total += 1
    print("Checked all centre links", total)


if __name__ == "__main__":
    run()
