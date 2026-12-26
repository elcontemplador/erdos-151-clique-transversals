"""Optional control examples for the question about locally Wagner graphs.

The two graphs come from the October Erdős Problem a Day discussion linked
in CREDIT.md. All checks here are direct. Nothing in THIRTEEN.md uses them.
"""

from itertools import combinations, permutations, product


def check(name, vertices, adjacent, red):
    vertices = list(vertices)
    graph = {v: {u for u in vertices if adjacent(v, u)} for v in vertices}
    seen = {vertices[0]}
    for _ in vertices:
        seen.update(set().union(*(graph[v] for v in seen)))
    if len(seen) != len(vertices):
        raise ValueError("disconnected")
    for v in vertices:
        if v in graph[v] or len(graph[v]) != 8:
            raise ValueError("degree")
        # M_8 consists of a cycle and all four opposite chords.
        start, *rest = sorted(graph[v])
        for tail in permutations(rest):
            order = (start,) + tail
            if all(
                graph[u] & graph[v] == {order[i - 1], order[(i + 1) % 8], order[(i + 4) % 8]}
                for i, u in enumerate(order)
            ):
                break
        else:
            raise ValueError("not Wagner")
    e = t = 0
    for v, w in combinations(vertices, 2):
        if adjacent(v, w) != adjacent(w, v):
            raise ValueError("asymmetric")
        if w in graph[v]:
            if red(v, w) != red(w, v) or len(graph[v] & graph[w]) != 3:
                raise ValueError("edge check")
            e += 1
    for v, w, u in combinations(vertices, 3):
        if w in graph[v] and u in graph[v] & graph[w]:
            if red(v, w) == red(v, u) == red(w, u):
                raise ValueError("monochromatic triangle")
            t += 1
    print(name, len(vertices), "vertices,", e, "edges,", t, "triangles, all links Wagner, 2-coloured")


if __name__ == "__main__":
    check(
        "Paley",
        range(17),
        lambda v, w: (v - w) % 17 in (1, 2, 4, 8, 9, 13, 15, 16),
        lambda v, w: (v - w) % 17 in (1, 4, 13, 16),
    )

    # A flag (t,a) consists of line t+D and point t+a. Two flags are
    # adjacent when each point is off the other line.
    D = (0, 1, 3)

    def neighbour(x, y):
        (t, a), (u, b) = x, y
        return (t + a - u) % 7 not in D and (u + b - t) % 7 not in D

    def colour(x, y):
        (t, a), (u, b) = x, y
        gap = (u - t) % 7
        if gap > 3:
            a, b, gap = b, a, 7 - gap
        return (a, b, gap) in {(0, 0, 2), (0, 3, 1), (0, 3, 2), (1, 1, 3), (1, 3, 2)}

    check("Fano flags", product(range(7), D), neighbour, colour)
