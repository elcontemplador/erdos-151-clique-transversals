"""Local graph check for sections 6 to 8. No third-party modules."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product


def submasks(mask):
    s = mask
    while True:
        yield s
        if not s:
            return
        s = (s - 1) & mask


def vertices(mask):
    while mask:
        pivot = mask & -mask
        yield pivot.bit_length() - 1
        mask ^= pivot


@lru_cache(None)
def graphs(n):
    # All labelled graphs via a Gray-code walk through the edges.
    adj = [0] * n
    result = [tuple(adj)]
    edges = list(combinations(range(n), 2))
    for k in range(1, 1 << len(edges)):
        u, v = edges[(k & -k).bit_length() - 1]
        adj[u] ^= 1 << v
        adj[v] ^= 1 << u
        result.append(tuple(adj))
    return result


def independent(adj, s):
    return all(not (adj[v] & s) for v in vertices(s))


@lru_cache(None)
def alpha(adj, s):
    return max(w.bit_count() for w in submasks(s) if independent(adj, w))


def choices(adj, pairs):
    # A retained set is independent. The unretained set may contain
    # only edges lying in triangles of the support.
    full = (1 << len(adj)) - 1
    bare = [sum(1 << v for v in vertices(hood) if not (hood & adj[v])) for hood in adj]
    return frozenset(
        pick & pairs
        for pick in submasks(full)
        if independent(adj, pick) and independent(bare, full ^ pick)
    )


def links(extra):
    # Pair vertices 0,1,2 are the ports. If present, vertex 3
    # has the same trace as vertex 0. Others are active singletons.
    p = 3 + extra
    pairs = (1 << p) - 1
    groups = (1 + 8 * extra, 2, 4)
    eliminate = {pairs, *(pairs ^ g for g in groups)}
    limit = 22 if extra else 40
    lower_bound = 3 if extra else 6
    for active in range(9 - p):
        for head in graphs(p):
            if extra and (head[0] & 8):
                continue
            for cross in combinations_with_replacement(range(1 << p), active):
                # Permute the active singletons to sort their contacts
                # with the pair vertices. Their internal graph is unrestricted.
                front = tuple(
                    head[j] | sum(1 << (p + k) for k, s in enumerate(cross) if s & (1 << j))
                    for j in range(p)
                )
                if not all(front[:3]):
                    continue
                cost = active + 2 * sum(s.bit_count() - 1 for s in front[:3])
                if extra:
                    cost += front[3].bit_count()
                available = tuple(
                    sum(1 << k for k, s in enumerate(cross) if not s & g) for g in groups
                )
                min_y = sum(bool(s) for s in available)
                if 2 * cost + 9 * min_y > limit and cost + 3 * min_y >= lower_bound:
                    continue
                for back in graphs(active):
                    if any(not (a or b) for a, b in zip(cross, back)):
                        continue
                    gain = sum(alpha(back, s) for s in available)
                    score = 2 * cost + 9 * gain
                    small = cost + 3 * gain
                    if score > limit and small >= lower_bound:
                        continue
                    adj = front + tuple((u << p) | v for u, v in zip(back, cross))
                    # Two support triangles sharing an edge would give
                    # two 4-cliques sharing a triple including the anchor.
                    if any((u & adj[j]).bit_count() >= 2 for u in adj for j in vertices(u)):
                        continue
                    picks = choices(adj, pairs)
                    if picks & eliminate:
                        continue
                    if small < lower_bound:
                        raise ArithmeticError(("Section 6 bound", adj, small))
                    yield adj, score, picks


def classify_simple(adj, score, picks):
    if len(adj) == 3 and all(s.bit_count() == 2 for s in adj):
        if score != 12:
            raise ArithmeticError("Prism cost")
        return "prism"
    if score < 34:
        raise ArithmeticError(("Missing low-cost case", adj, score))
    if len(picks & {1, 2, 4}) >= 2:
        return "two possible partners"
    if len(adj) == 5 and all(s.bit_count() == 2 for s in adj) and not adj[3] & 16 and score == 34:
        # A simple 2-regular graph on five vertices is a pentagon.
        return "pentagon"
    raise ArithmeticError(("Unclassified support", adj, score, picks))


def main():
    types = Counter(classify_simple(*row) for row in links(0))
    print("Simple supports through 40", dict(types))
    doubled = list(links(1))
    trials = 0
    for adj, score, picks in doubled:
        if score < 8:
            raise ArithmeticError(("Doubled group", adj, score))
        for other, value, options in doubled:
            if score + value > 30:
                continue
            trials += 1
            if not any((a | b) & 9 == 9 for a, b in product(picks, options)):
                raise ArithmeticError(("Uncovered doubled pair", adj, other))
    print("Doubled supports through 22", len(doubled), "ordered pairs through 30", trials)
    if not doubled or not trials or len(types) != 3:
        raise ArithmeticError("Empty case list")


if __name__ == "__main__":
    main()
