"""Four triangle-free groups on at most three points each, with zero drops."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from census import require, report


@lru_cache(None)
def path(triple):
    a, b, c = triple
    return frozenset((frozenset((a, b)), frozenset((b, c))))


def union(paths):
    return frozenset().union(*(path(t) for t in paths))


def bad(paths):
    E = union(paths)
    points = frozenset().union(*E)
    for a, b, c in combinations(points, 3):
        if all(frozenset(e) in E for e in ((a, b), (b, c), (a, c))):
            return True
    # Without triangles, six edges on six points with all degrees two give C6.
    return len(E) == len(points) == 6 and all(sum(v in e for e in E) == 2 for v in points)


def four():
    counts = Counter()

    def visit(paths, n):
        counts[len(paths)] += 1
        require(len(paths) < 4, "four bad triples")
        # Every pair has to overlap. Introduce at most two new vertices
        # numbered consecutively from n, allowing either order.
        for t in permutations(range(n + 2), 3):
            if t[0] > t[2]:
                continue
            if any(set(t).isdisjoint(q) for q in paths):
                continue
            if n + 1 in t and n not in t:
                continue
            enlarged = paths + (t,)
            E = union(enlarged)
            if any(frozenset((a, c)) in E for a, b, c in enlarged):
                continue
            if any(not bad((u, v, t)) for u, v in combinations(paths, 2)):
                continue
            visit(enlarged, max(n, 1 + max(t)))

    visit(((0, 1, 2),), 3)
    report("Four high degrees", tuple(counts[i] for i in range(1, 5)))


if __name__ == "__main__":
    four()
