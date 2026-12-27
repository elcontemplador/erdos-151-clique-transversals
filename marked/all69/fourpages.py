"""Four pages with and without an extra host edge. See PROOF.md §3."""

from bindings import lru_cache, bits, report, size, require, defaultdict, induced, edges, relabel
from products import Pages, library
from stars import X
from slots import inventory, simplify
from charges import prepare


def groups(G):
    v = defaultdict(set)
    ranks = defaultdict(set)
    for z, col in G.index.items():
        A = z[2]
        for j, k in enumerate(col):
            if A[j].bit_count() != 4:
                continue
            v[k].add((A, j))
            if 2 * size(A) >= 3 * len(A):
                ranks[A, j].add(k)
    cases = defaultdict(set)
    for (A, i), t in ranks.items():
        for k in t:
            for w in G.mates[k]:
                require(G.info[k][-2] == G.info[w][-2], "inconsistent host pages")
                for B, j in v[w]:
                    cases[A, i, B, j].add(G.info[k][-2])
    return cases


class Tight(Pages):
    """When the pages are not independent, use the actual opposite options
    from the surviving catalogue and match the host edge under the same map.
    """

    def __init__(self, G, choices):
        super().__init__(G)
        self.unions = defaultdict(list)
        for z, col in G.index.items():
            s, L, A, h = z
            for i, k in enumerate(col):
                if A[i].bit_count() != 4 or not G.info[k][-2]:
                    continue
                U = tuple(bits(A[i]))
                (e,) = edges(induced(L, U))
                for x, row in choices[z]:
                    self.unions[A, i].append(
                        (e, -1 if x < 0 else relabel(x, U), tuple(row[j] for j in U))
                    )

    @lru_cache(None)
    def limits(self, A, i, x):
        d = defaultdict(lambda: [set() for _ in range(4)])
        for e, w, s in self.unions[A, i]:
            if w == -1 or w == x:
                for r, b in zip(d[e], s):
                    r.update(b)
        return tuple((e, tuple(map(frozenset, u))) for e, u in d.items())

    def tasks(self, A, i, B, j, perm, modes, done):
        rev = tuple(perm.index(v) for v in range(4))
        for mode in modes:
            for x in range(16):
                answer = (mode, x.bit_count())
                if answer in done:
                    continue
                for e, lst in self.limits(A, i, x):
                    for f, rst in self.limits(B, j, relabel(x, rev)):
                        if relabel(e, rev) != f:
                            continue
                        require(
                            relabel(f, perm) == e and relabel(relabel(x, rev), perm) == x,
                            "page permutation",
                        )
                        job = []
                        for pos, l in enumerate(lst):
                            low = (x >> pos) & 1
                            m = mode & (1 if low else 2)
                            # No independent-set bounds here. The arguments of 22
                            # are vacuous (a score is at most 12).
                            y = self.line(l, rst[perm[pos]], low, m, (22,) * 3, (22,) * 3)
                            if y < 0:
                                break
                            job.append(y)
                        else:
                            yield tuple(job), answer


def comparisons(G, choices, path):
    data = groups(G)
    anchors = sorted({(A, i) for A, i, _, _ in data}, key=lambda a: (a != (X, 8), len(a[0]), a))
    require(len(anchors) == 49, "four-page roots")
    tests = {}
    fn = library(path)
    for extra in (False, True):
        engine = Tight(G, choices) if extra else Pages(G)
        for n, root in enumerate(anchors, 1):
            pairs = sorted(
                t
                for t, signs in data.items()
                if t[:2] == root and any(bool(u) == extra for u in signs)
            )
            for t in pairs:
                tests[(extra, *t)] = engine.compare(fn, *t)
            if pairs and (n <= 3 or n % 10 == 0 or n == len(anchors)):
                report("Product roots", int(extra), n, len(tests))
        counts = (
            sum(f == extra for f, *_ in tests),
            sum(len(d) for (f, *_), d in tests.items() if f == extra),
        )
        report("Products with host edge" if extra else "Products on independent pages", counts)
        require(counts == ((93, 20) if extra else (2276, 1235)), "product counts")
    for t, signs in data.items():
        for u in signs:
            require((bool(u), *t) in tests, "missing product")
    return tests


def assemble(G, choices, cover, tests):
    states = inventory(G, choices, cover, tests, page_key=lambda profile: bool(profile[-2]))
    require(len(states) == 8876, "split size")
    rows = simplify(states)
    require(len(rows) == 8812, "stable size")
    data = prepare(rows)
    require(tuple(map(len, data)) == (2067, 1689), "final cases")
    return data
