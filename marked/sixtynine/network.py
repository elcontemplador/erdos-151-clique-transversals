"""Mutual compatibility of rooted links for the order-69 calculation."""

from collections import defaultdict
from functools import lru_cache
from census import bits, induced, initial, report, size, successful, triples
from stars import check, kind


@lru_cache(None)
def capacities(g):
    best = [0] * 3
    for m in range(1 << len(g)):
        rows = [(g[j] & m).bit_count() for j in bits(m)]
        v = sum(d > 0 for d in rows)
        e = sum(rows) // 2
        n = len(rows)
        if not v:
            best[0] = max(best[0], n)
        if v <= 4 and e <= 3:
            best[1] = max(best[1], n)
        if v <= 5 and e <= 6:
            best[2] = max(best[2], n)
    return tuple(best)


@lru_cache(None)
def labels(z):
    s, L, A, h = z
    n = len(L)
    row = []
    for i, k in enumerate(L):
        p = A[i].bit_count()
        d = k.bit_count()
        exterior = induced(L, tuple(bits(((1 << n) - 1) ^ k ^ (1 << i))))
        scores = tuple(x + d + s for x in capacities(exterior))
        row.append((p, n, d - p, s, *scores, h[i] > 8))
    return tuple(row)


def compatible(a, b):
    # The number of pages agrees. The opposite degree meets our minimum.
    if a[0] != b[0] or (a[-1] and b[1] == 8) or (b[-1] and a[1] == 8):
        return False
    return a[1] + b[2] <= 13 - a[3] and b[1] + a[2] <= 13 - b[3]


def cost(a, b):
    return tuple(x + a[2] for x in b[4:7]) + (b[1] - 8 + 2 * b[3] + 2 * b[2], b[2], b[1])


@lru_cache(12000)
def offers(a, S):
    out = defaultdict(set)
    for b in S:
        out[cost(a, b)].add(b)
    return tuple(min(r) for r in zip(*out)), tuple((k, frozenset(v)) for k, v in out.items())


def over(z, values):
    s, L, A, _ = z
    if not s:
        total = (
            7 * len(A)
            + 4 * size(L)
            - 2 * size(A)
            + sum(t[3] for t in values)
            + 4 * max(t[4] for t in values)
        )
        if total > 118:
            return True
    return successful(triples(L, s), values)


@lru_cache(5000)
def affected(L, s):
    return tuple(tuple(r for r in triples(L, s) if i in r[0]) for i in range(len(L)))


def prune(z, opts, colour, labels=labels):
    s, L, A, _ = z
    if not all(opts):
        return None
    tests = affected(L, s)
    by = [offers(a, r) for a, r in zip(labels(z), opts)]
    lo = [t[0] for t in by]
    if over(z, lo):
        return None
    total = 7 * len(A) + 4 * size(L) - 2 * size(A) + sum(t[3] for t in lo)
    result = []
    forced = 0
    for i, (_, entries) in enumerate(by):
        base = lo[i]
        m = max(t[4] for j, t in enumerate(lo) if j != i)
        allow = set()
        for val, subset in entries:
            if not s and total - base[3] + val[3] + 4 * max(m, val[4]) > 118:
                continue
            lo[i] = val
            if val != base and successful(tests[i], lo):
                continue
            allow.update(subset)
        lo[i] = base
        if not allow:
            return None
        if A[i].bit_count() >= 4 and all(b[1] == 8 for b in allow):
            forced |= 1 << i
        result.append(frozenset(allow))
    if colour and forced and not check(A, forced, pairs=False):
        return None
    return tuple(result)


def basic(rows, labels=labels, compatible=compatible):
    types = {a for z in rows for a in labels(z)}
    options = {a: frozenset(b for b in types if compatible(a, b)) for a in types}
    live = {z: tuple(options[a] for a in labels(z)) for z in rows}
    for colour in (False, True):
        while True:
            keep = {}
            rev = defaultdict(set)
            for z, t in live.items():
                proposal = prune(z, t, colour, labels)
                if proposal:
                    keep[z] = proposal
                    for a, items in zip(labels(z), proposal):
                        for b in items:
                            rev[b].add(a)
            out = {z: tuple(S & rev[a] for a, S in zip(labels(z), row)) for z, row in keep.items()}
            if live == out:
                break
            live = out
    report("After basic restrictions", len(live))
    return live


class Network:
    def __init__(self, live, labels=labels):
        self.labels = labels
        # First use our profile, the current opposite list and the three-page test.
        types = {}
        R = {}
        for z, options in live.items():
            R[z] = tuple(
                types.setdefault((a, items, kind(z[2], i)), len(types))
                for i, (a, items) in enumerate(zip(labels(z), options))
            )
        data = tuple(types)
        roots = defaultdict(set)
        for i, (a, _, _) in enumerate(data):
            roots[a].add(i)
        match = []
        for a, opts, k in data:
            match.append(
                {j for b in opts for j in roots[b] if a in data[j][1] and k + data[j][2] <= 4}
            )
        # At a common vertex the two labels corresponding to the centres
        # must occur at adjacent positions.
        adjacent = defaultdict(set)
        for z, row in R.items():
            for i, t in enumerate(row):
                adjacent[t].update(row[j] for j in bits(z[2][i]))
        middle = [set().union(*(adjacent[j] for j in m)) for m in match]
        reachable = [set().union(*(match[j] for j in m)) for m in middle]

        @lru_cache(400000)
        def bijection(U, V):
            if not U:
                return True
            return any(
                v in reachable[U[0]] and bijection(U[1:], V[:j] + V[j + 1 :])
                for j, v in enumerate(V)
            )

        # Second-level label includes the unordered list of labels on the pages.
        extended = {}
        index = {}
        for z, row in R.items():
            tags = tuple(
                (a, tuple(sorted(row[j] for j in bits(z[2][i])))) for i, a in enumerate(row)
            )
            index[z] = tuple(extended.setdefault(t, len(extended)) for t in tags)
        E = tuple(extended)
        by = defaultdict(set)
        for i, (k, _) in enumerate(E):
            by[k].add(i)
        possible = {k: set().union(*(by[j] for j in match[k])) for k in by}
        mates = [set() for _ in E]
        for i, (k, pages) in enumerate(E):
            for j in possible[k]:
                if j >= i and bijection(pages, E[j][1]):
                    mates[i].add(j)
                    mates[j].add(i)
        bijection.cache_clear()
        self.index = index
        self.mates = tuple(frozenset(m) for m in mates)
        self.info = tuple(data[k][0] for k, _ in E)
        self.kinds = tuple(data[k][2] for k, _ in E)
        self.heavy = tuple(sum(data[j][0][0] >= 4 for j in pages) for _, pages in E)

    def revise(self):
        choice = [frozenset(self.info[j] for j in M) for M in self.mates]
        strict = [all(self.kinds[j] > 1 for j in M) for M in self.mates]
        keep = {}
        for z, row in self.index.items():
            opts = prune(z, tuple(choice[k] for k in row), True, self.labels)
            if not opts:
                continue
            hard = sum(1 << i for i, k in enumerate(row) if self.info[k][0] == 3 and strict[k])
            if hard and not check(z[2], hard=hard):
                continue
            keep[z] = opts
        return keep

    def forced(self, z):
        return sum(
            1 << i
            for i, v in enumerate(self.index[z])
            if all(self.info[j][1] == 8 for j in self.mates[v])
        )


def settle(live, labels=labels):
    while True:
        graph = Network(live, labels)
        after = graph.revise()
        if live == after:
            return graph
        live = after


def build(rows, labels=labels, compatible=compatible):
    """Optional labelling and compatibility rules also support the general order-69 proof."""
    live = basic(rows, labels, compatible)
    graph = settle(live, labels)
    live = graph.revise()
    report("After matching", len(live))
    live = {z: t for z, t in live.items() if check(z[2], graph.forced(z))}
    report("After two stars", len(live))
    graph = settle(live, labels)
    report("Stable network", len(graph.index), len(graph.info), sum(map(len, graph.mates)))
    return graph


if __name__ == "__main__":
    build(initial())
