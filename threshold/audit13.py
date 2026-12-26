"""Independent link test using degree sequences, sets and SAT. Optional python-sat.

Unlike links13.py, this counts labelled graphs via multiplicities. Every branch
in the graph generator assigns all remaining neighbours of the next vertex,
grouping later vertices by their original degree and earlier contacts. A
binomial coefficient accounts for all choices within each such symmetric cell.
The sorted initial degrees contribute a multinomial coefficient. A new edge is
forbidden if the two ends already see a common adjacent pair of earlier vertices.
The last edge of every four-clique would be rejected in this way.

The SAT model has a Boolean per red edge and one per all-blue maximal clique.
It forbids red triangles. Each legal spoke assignment learned from a proposed
model rules out every boundary allowing that assignment. Failed boundaries are
output individually. Transfer works on explicit sets of projections and tests
all page bijections directly, without canonical forms.
"""

import time
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, factorial

from pysat.solvers import Solver


def sequences(n, limit):
    """Nonincreasing sequences of n degrees at least two with the stated edge cap."""

    def rec(old, r, left):
        if r == 0:
            if not (sum(old) % 2):
                yield tuple(old)
            return
        for d in range(2, min(old[-1] if old else n - 1, left - 2 * (r - 1)) + 1):
            yield from rec(old + [d], r - 1, left - d)

    yield from rec([], n, 2 * limit)


def possible(ds):
    """Reject nongraphical residual degree sequences by the degree-sum inequalities."""
    d = sorted(ds, reverse=True)
    return (
        not sum(d) % 2
        and min(d, default=0) >= 0
        and all(
            sum(d[:k]) <= k * (k - 1) + sum(min(k, z) for z in d[k:]) for k in range(1, len(d) + 1)
        )
    )


def patterns(ds):
    """Representatives with multiplicities for all labels. Some are isomorphic."""
    # reduce the remaining number of neighbours independently in each cell
    n = len(ds)
    a = [set() for _ in ds]
    residual = list(ds)

    def step(v, weight):
        if v == n:
            yield tuple(frozenset(r) for r in a), weight
            return
        if not residual[v]:
            yield from step(v + 1, weight)
            return
        cells = defaultdict(list)
        for u in range(v + 1, n):
            if residual[u] and not any(a[x] & a[u] & a[v] for x in a[v] & a[u]):
                cells[(ds[u], tuple(sorted(a[u])))].append(u)
        bins = list(cells.values())
        capacity = sum(map(len, bins))
        if residual[v] > capacity:
            return

        def choose(i, d, room, mult):
            if d == 0:
                if possible(residual[v + 1 :]):
                    yield from step(v + 1, mult)
                return
            if i >= len(bins):
                return
            b = bins[i]
            tail = room - len(b)
            for pick in range(max(0, d - tail), min(len(b), d) + 1):
                for u in b[:pick]:
                    a[u].add(v)
                    a[v].add(u)
                    residual[u] -= 1
                yield from choose(i + 1, d - pick, tail, mult * comb(len(b), pick))
                for u in b[:pick]:
                    a[u].remove(v)
                    a[v].remove(u)
                    residual[u] += 1

        yield from choose(0, residual[v], capacity, weight)

    initial = factorial(n)
    for count in Counter(ds).values():
        initial //= factorial(count)
    yield from step(0, initial)


def all_complete(a):
    # Iterate inclusion-maximal cliques by direct common-neighbour intersection.
    def extend(stack, candidates, blocked):
        if not candidates and not blocked:
            yield stack
        while candidates:
            x = candidates.pop()
            yield from extend(stack | {x}, candidates & a[x], blocked & a[x])
            blocked.add(x)

    yield from extend(frozenset(), set(range(len(a))), set())


def choices(red, hit, universe):
    # All choices of red spokes. Recursively hit remaining blue cliques.
    def search(group, allowed, demands):
        if not demands:
            yield group
            while allowed:
                v = allowed.pop()
                yield from search(group | {v}, allowed - red[v], [])
            return
        pivot = min(demands, key=lambda q: len(q & allowed))
        while pivot & allowed:
            v = min(pivot & allowed)
            allowed.remove(v)
            yield from search(group | {v}, allowed - red[v], [q for q in demands if v not in q])

    return search(frozenset(), set(universe), hit)


def colour_graph(n, col):
    red = [set() for _ in range(n)]
    for x, y in col:
        red[x].add(y)
        red[y].add(x)
    return red


def find_bad(a):
    n = len(a)
    M = tuple(all_complete(a))
    if next(choices(a, M, range(n)), None) is not None:
        return
    edges = sorted((x, y) for x in range(n) for y in a[x] if x < y)
    var = {e: i + 1 for i, e in enumerate(edges)}
    blue = {q: len(edges) + j + 1 for j, q in enumerate(M)}
    with Solver(name="g4") as f:
        for q, z in blue.items():
            terms = [var[e] for e in combinations(sorted(q), 2)]
            for t in terms:
                f.add_clause([-z, -t])
            f.add_clause([z] + terms)
            # K4-free, so all triangles are maximal
            if len(q) == 3:
                f.add_clause([-t for t in terms])
        while f.solve():
            model = set(f.get_model())
            col = frozenset(e for e, t in var.items() if t in model)
            hit = [q for q, z in blue.items() if z in model]
            sol = next(choices(colour_graph(n, col), hit, range(n)), None)
            if sol is not None:
                # Any failure must forbid this particular spoke set.
                f.add_clause(
                    [t for (x, y), t in var.items() if x in sol and y in sol]
                    + [z for q, z in blue.items() if not sol & q]
                )
            else:
                yield col
                f.add_clause([-t if t in model else t for t in var.values()])


def labelled(inspect=None):
    bank = {}
    totals = {}
    for n in range(3, 14):
        got = [0] * 6
        started = time.time()
        for ds in sequences(n, 13 if n >= 9 else n * (n - 1) // 2):
            if not possible(ds):
                continue
            for a, w in patterns(ds):
                if inspect is not None:
                    inspect(a)
                got[0] += 1
                got[1] += w
                failures = tuple(find_bad(a))
                if failures:
                    got[2] += 1
                    got[3] += w
                    got[4] += len(failures)
                    got[5] += w * len(failures)
                    bank[a] = (w, failures)
        totals[n] = got
        print(n, *got, round(time.time() - started, 2), flush=True)
    return bank, totals


def group_by_root(a, states):
    full = set(range(len(a)))
    M = tuple(all_complete(a))
    for root in full:
        C = sorted(a[root])
        leave = full - {root}
        pages = tuple((u, v) for u, v in combinations(range(len(C)), 2) if C[v] in a[C[u]])
        groups = defaultdict(list)
        for ix, col in enumerate(states):
            boundary = frozenset(uv for uv in col if root not in uv)
            y = frozenset(j for j, w in enumerate(C) if tuple(sorted((root, w))) in col)
            groups[boundary].append((y, ix))
        blocks = []
        unconstrained = set()
        for boundary, data in groups.items():
            requirements = [
                q for q in M if root not in q and not any(x in q and y in q for x, y in boundary)
            ]
            red = colour_graph(len(a), boundary)
            directions = frozenset(
                frozenset(j for j, w in enumerate(C) if w in sol)
                for sol in choices(red, requirements, leave)
            )
            if not directions:
                unconstrained.update(i for y, i in data)
                continue
            signature = (len(C), tuple((u, v, C[v] in red[C[u]]) for u, v in pages))
            blocks.append((signature, directions, data))
        yield unconstrained, blocks


@lru_cache(None)
def images(shape):
    size, edges = shape
    out = []
    for p in permutations(range(size)):
        remapped = tuple(sorted((min(p[u], p[v]), max(p[u], p[v]), shade) for u, v, shade in edges))
        out.append((p, (size, remapped)))
    return out


def prune(blocks, active):
    seen = defaultdict(set)
    for i, live in active.items():
        for _, cells in blocks[i]:
            for shape, X, data in cells:
                Y = frozenset(t for t, j in data if j in live)
                if Y:
                    seen[shape].add((X, Y))

    @lru_cache(None)
    def permitted(shape, need, y):
        safe = set()
        for perm, mapped in images(shape):
            if not seen[mapped]:
                continue

            def change(p, perm=perm):
                return frozenset(perm[j] for j in p)

            need2 = {change(p) for p in need}
            patterns = {change(p): p for p in y}
            for can, listed in seen[mapped]:
                if need2 <= listed and all(p in patterns for p in can):
                    safe.update(patterns[p] for p in can)
            if safe == y:
                break
        return safe

    survivors = {}
    for i, live in active.items():
        current = set(live)
        for keep, cells in blocks[i]:
            yes = set()
            for shape, X, data in cells:
                Y = frozenset(t for t, j in data if j in live)
                if not Y:
                    continue
                passes = permitted(shape, X, Y)
                yes.update(j for t, j in data if t in passes)
            if not yes:
                current.clear()
                break
            current.intersection_update(yes | keep)
            if not current:
                break
        if current:
            survivors[i] = current
    return survivors


def summary(table, live):
    print(
        "kept",
        len(live),
        sum(len(s) for s in live.values()),
        "labelled",
        sum(table[i][0] for i in live),
        sum(table[i][0] * len(s) for i, s in live.items()),
        flush=True,
    )


def check(table, observe=None):
    blocks = {}
    live = {}
    for i, (w, states) in table.items():
        live[i] = set(range(len(states)))
        blocks[i] = tuple(group_by_root(i, states))
    while True:
        summary(table, live)
        if observe is not None:
            observe(live)
        next_live = prune(blocks, live)
        if live == next_live:
            break
        live = next_live
    results = Counter()
    for a in live:
        order = len(a)
        edges = sum(map(len, a)) // 2
        tri = [q for q in all_complete(a) if len(q) == 3]
        if len(tri) > 1:
            common = set.intersection(*(set(q) for q in tri))
            if len(common) != 2 or len(tri) != 2 or any(len(a[i]) != 4 for i in common):
                raise ValueError("two triangles")
            if any(len(a[i]) != 3 for q in tri for i in q - common):
                raise ValueError("unshared vertices")
        else:
            if tri and sorted(len(a[i]) for i in tri[0]) != [3, 3, 4]:
                raise ValueError("link triangle")
            if 2 * edges > 3 * order:
                raise ValueError("density")
        results[order, edges, len(tri)] += table[a][0]
    for k in sorted(results):
        print(k, results[k])
    print("Restricting to order eight and twelve edges")
    equal = {
        graph: set(range(len(states)))
        for graph, (_, states) in table.items()
        if len(graph) == 8 and sum(map(len, graph)) == 24
    }
    while True:
        summary(table, equal)
        if observe is not None:
            observe(equal)
        if not equal:
            break
        reduced = prune(blocks, equal)
        if reduced == equal:
            raise ValueError("equality case survives")
        equal = reduced
    return results


if __name__ == "__main__":
    table, totals = labelled()
    check(table)
