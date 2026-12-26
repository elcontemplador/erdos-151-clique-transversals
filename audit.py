"""Independent arithmetic, labelled traces and local supports, with no imports
from either primary calculation. Run with Python 3.10+ and -I -B.
"""

from collections import Counter, defaultdict
from itertools import combinations as choose
from itertools import combinations_with_replacement as cwr
from itertools import product


def check(ok, *info):
    if not ok:
        raise ArithmeticError(info)


def arithmetic():
    f = dict(zip(range(31, 36), (95, 104, 118, 129, 140)))
    thresholds = (1, 3, 6, 9, 14, 18, 23, 28)
    check(all(thresholds[i - 1] + i - thresholds[i] <= 2 for i in range(1, 8)))
    check(max(thresholds[12 - q] - 1 + (q - 1) * (12 - q) - q + 2 for q in range(5, 13)) == 52)
    for r in range(31, 35):
        for k in range(35 - r):
            delta = f[r + k] - f[r] - 8 * k
            check(delta >= 3 * k - 2 * (r == 31))
            if r <= 32:
                check(2 * delta >= 9 * k - 7 * (r == 31))
    last = []
    larger = 0
    for ds in cwr(range(9), 4):
        D = sum(ds)
        for w in range(6, 10):
            for z in range(17 + w + D, 27 + min(ds)):
                r = [z + 8 - d for d in ds]
                P = sum(f[x] for x in r)
                check(min(r) >= 31 and max(r) <= 34)
                if z >= 26:
                    larger += 1
                    saving = 0 if z == 27 else min(12, 6 + 2 * (10 - w))
                    ell = 2 * max(0, ds.count(1) - 2)
                    upper = 14 * (z + w) + 32 - D + sum(d * (6 - d) for d in ds) + ell - saving
                    check(P > upper, ds, z, w, P, upper)
                    continue
                budget = 14 * (z + w) + 20 - D + sum(d * (5 - d) for d in ds) - P
                if z == 25:
                    for reps in cwr(EDGES, w - 6):
                        lower = sum((6, 3, 0)[sum(i in edge for edge in reps)] for i in Q)
                        check(budget + 2 * r.count(31) < lower)
                else:
                    last.append(2 * budget + 7 * r.count(31))
    check(larger == 15 and sorted(last) == [48, 76, 79, 120])
    for b, bound in [(8, 30), (9, 38), (10, 46)]:
        check(
            max(thresholds[b - q + 1] - 1 + (q - 1) * (b - q + 1) - q + 2 for q in range(4, b + 2))
            == bound
        )
    lower = f[34] - 24 + 3 * (f[33] - 16) - 9
    upper = 14 * (23 + 6) + 20 - 30
    check((lower, upper) == (402, 396) and lower > upper)
    print("Arithmetic checked,", larger, "large-z cases,", sorted(last))


Q = frozenset(range(4))
EDGES = tuple(map(frozenset, choose(Q, 2)))
FACETS = tuple(map(frozenset, choose(Q, 3)))


def projected(row, k):
    fixed = frozenset(range(k))
    return k, tuple(sorted(sum(2**i for i in t) for t in row if len(t & fixed) >= 2))


def labelled():
    # Build every labelled row. No graph-isomorphism test is used.
    for u in range(5):
        for v in range(9 - 2 * u):
            if 2 * u + v < 6:
                continue
            for top in cwr(FACETS, u):
                for pair in cwr(EDGES, v):
                    row = top + pair
                    for a in Q:
                        labels = [
                            frozenset(j for j, t in enumerate(row) if {a, b} <= t) for b in Q - {a}
                        ]
                        if len(set(labels)) != 3:
                            break
                    else:
                        if all(
                            any(e <= s for s in row) or all(Q - {i} in row for i in e)
                            for e in EDGES
                        ):
                            yield row


def compile_rows(rows):
    # For each possible view, cache the set of locally blockable edges
    # and the most generous cap on each new vertex.
    block = defaultdict(set)
    upper = {}
    for row in rows:
        possible = {e for e in EDGES if all(Q - {i} in row for i in e)}
        for k in (2, 3):
            key = projected(row, k)
            block[key].update(possible)
            old = frozenset(range(k))
            for i in Q - old:
                cap = 8 - sum(i in t and bool(t & old) for t in row)
                upper[key, i] = max(upper.get((key, i), -1), cap)
    return block, upper


def witness(row, block, upper):
    slots = dict(enumerate(row, 4))
    shared = [(i, j) for i, j in choose(slots, 2) if len(slots[i] & slots[j]) >= 2]
    allv = Q.union(slots)
    pairs = [e for e in EDGES if not all(Q - {i} in row for i in e)]
    for links in product((False, True), repeat=len(shared)):
        graph = {v: set(Q - {v}) for v in Q}
        for v, t in slots.items():
            graph[v] = set(t)
            for i in t:
                graph[i].add(v)
        for (u, v), present in zip(shared, links):
            if present:
                graph[u].add(v)
                graph[v].add(u)
        cap = {
            v: min(
                11 - len(graph[v]),
                12 - 2 * len(t),
                min(8 - len(graph[v] & graph[i] - Q) for i in t),
            )
            for v, t in slots.items()
        }
        forced = set(pairs)
        failed = False
        for k in (3, 2):
            for keep in choose(Q, k):
                common = set.intersection(*(graph[i] for i in keep))
                for new in choose(common - Q, 4 - k):
                    if k == 2 and new[0] not in graph[new[1]]:
                        continue
                    clique = keep + new
                    outside = allv - set(clique)
                    adjacent = [
                        frozenset(j for j, a in enumerate(clique) if a in graph[v]) for v in outside
                    ]
                    key = projected(adjacent, k)
                    if key not in block:
                        failed = True
                        break
                    for e in block[key]:
                        forced.discard(frozenset(clique[j] for j in e))
                    for j, v in enumerate(new, k):
                        cap[v] = min(cap[v], upper[key, j])
                if failed:
                    break
            if failed:
                break
        if failed:
            continue
        for e in forced:
            i, j = e
            others = graph[i] & graph[j]
            options = [v for v in others if graph[v].isdisjoint(others)]
            if not options:
                break
            if len(options) == 1:
                (v,) = options
                cap[v] = min(cap[v], 7)
        else:
            t = sum(len(f) == 3 for f in row)
            if len(row) + t < 8 or sum(cap[v] * (len(f) - 1) for v, f in slots.items()) + t >= 53:
                return True
    return False


def overlap_test():
    rows = list(labelled())
    counts = [len(rows)]
    while True:
        index = compile_rows(rows)
        rows = [row for row in rows if witness(row, *index)]
        counts.append(len(rows))
        if counts[-1] == counts[-2]:
            break
    triples = [row for row in rows if row[0] in FACETS]
    check(len(triples) == 4 and all(len(r) == 7 and set(r[1:]) == set(EDGES) for r in triples))
    check(counts == [787, 726, 254, 32, 32])
    print("Labelled projection counts", counts, flush=True)


def subsets(a):
    s = tuple(a)
    for k in range(len(s) + 1):
        for x in choose(s, k):
            yield frozenset(x)


def test_supports(extra):
    p = 3 + extra
    ports = set(range(3))
    pairs = set(range(p))
    groups = [{1}, {2}, pairs - {1, 2}]
    results = Counter()
    max_score = 22 if extra else 40
    threshold = 3 if extra else 6

    def enough(cost, y):
        return cost + 3 * y >= threshold and 2 * cost + 9 * y > max_score

    for a in range(9 - p):
        vertices = set(range(a + p))
        singles = vertices - pairs
        possible = [frozenset(e) for e in choose(pairs, 2) if frozenset(e) != {0, 3}]
        crosses = list(subsets(pairs))
        # Count each labelled list of singleton neighbourhoods.
        for cross in product(crosses, repeat=a):
            weights = [sum(i in t for t in cross) for i in pairs]
            offers = [
                {i + p for i, t in enumerate(cross) if t.isdisjoint(group)} for group in groups
            ]
            basic = sum(1 for s in offers if s)
            cost0 = a + 2 * sum(weights[:3]) - 6 + sum(weights[3:])
            if enough(cost0 + 2 * weights[:3].count(0), basic):
                continue
            base = {frozenset((i + p, j)) for i, t in enumerate(cross) for j in t}
            missing = {v for v in ports if not weights[v]}
            for start in subsets(possible):
                cost = cost0 + sum(2 * len(ports & e) + len(e - ports) for e in start)
                if enough(cost, basic):
                    continue
                if any(not any(v in e for e in start) for v in missing):
                    continue
                fixed = base | start
                for inside in subsets(tuple(frozenset(e) for e in choose(singles, 2))):
                    if any(
                        not t and not any(i + p in e for e in inside) for i, t in enumerate(cross)
                    ):
                        continue
                    gain = sum(
                        max(len(s) for s in subsets(group) if not any(e <= s for e in inside))
                        for group in offers
                    )
                    if enough(cost, gain):
                        continue
                    edges = fixed | inside
                    triangles = [
                        set(t)
                        for t in choose(vertices, 3)
                        if all(frozenset(e) in edges for e in choose(t, 2))
                    ]
                    if any(len(x & y) >= 2 for x, y in choose(triangles, 2)):
                        continue
                    bare = {e for e in edges if not any(e <= t for t in triangles)}
                    options = {
                        s & pairs
                        for s in subsets(vertices)
                        if not any(e <= s for e in edges) and all(e & s for e in bare)
                    }
                    if pairs in options or any(pairs - g in options for g in groups):
                        continue
                    score = 2 * cost + 9 * gain
                    check(cost + 3 * gain >= threshold)
                    if extra:
                        check(score >= 8)
                        results[score, frozenset(frozenset({0, 3} & s) for s in options)] += 1
                    elif not a and len(edges) == 3:
                        check(score == 12)
                        results["prism"] += 1
                    else:
                        check(score >= 34)
                        if sum(1 for s in options if len(s) == 1) >= 2:
                            results["choice"] += 1
                        else:
                            check(score == 34 and a == 2 and not inside and len(edges) == 5)
                            check(all(sum(v in e for e in edges) == 2 for v in vertices))
                            results["cycle"] += 1
    return results


def local():
    simple = test_supports(0)
    double = test_supports(1)
    count = 0
    for (a, A), (b, B) in product(double, repeat=2):
        if a + b <= 30:
            count += double[a, A] * double[b, B]
            check(any(x | y == {0, 3} for x in A for y in B))
    check(simple == Counter(prism=1, choice=15, cycle=6))
    check(sum(double.values()) == 39 and count == 388)
    print("Labelled simple supports", dict(simple))
    print("Labelled doubled supports", sum(double.values()), "ordered pairs", count)


if __name__ == "__main__":
    arithmetic()
    overlap_test()
    local()
