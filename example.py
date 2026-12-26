"""A ten-vertex example of the simultaneous deletion in section 7.

The graph is the line graph of K_5. The proof does not depend on this script.
"""

from itertools import combinations

V = tuple(a + b for a, b in combinations("01234", 2))
E = {frozenset((u, v)) for u, v in combinations(V, 2) if set(u) & set(v)}
ALL = tuple(frozenset(s) for k in range(len(V) + 1) for s in combinations(V, k))


def forbidden(graph):
    cliques = [
        s for s in ALL if len(s) >= 2 and all(frozenset(e) in graph for e in combinations(s, 2))
    ]
    return {s for s in cliques if not any(s < t for t in cliques)}


def free_sets(graph):
    maximal = forbidden(graph)
    return {s for s in ALL if not any(c <= s for c in maximal)}


def require(ok):
    if not ok:
        raise ArithmeticError("Unexpected behaviour in the example")


# At the star at 0, mark 01 and 02. Pair 01 with 03 and 02 with 04.
# The marked vertices choose 13 and 24, respectively.
old = free_sets(E)
require(len(forbidden(E)) == 15)
require(all(free_sets(E - {edge}) - old for edge in E))
print("Unsafe single-edge deletions", len(E))
deleted = [("01", "03"), ("02", "04"), ("01", "12"), ("01", "14"), ("02", "12"), ("02", "23")]
result = E - {frozenset(pair) for pair in deleted}
new = free_sets(result)
require(len(E - result) == 6 and new <= old)
require(all(any(d <= c for d in forbidden(result)) for c in forbidden(E)))
print("All subsets", len(ALL), "free before", len(old), "free after", len(new))
print("Reduced edge count", len(result), "newly free sets", len(new - old))
