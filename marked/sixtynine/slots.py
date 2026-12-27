"""Local vertex options after the colour and common-neighbour restrictions."""

from collections import defaultdict
from functools import lru_cache
from census import bits, report, size, require
from stars import clauses, singleton, W, X

codebook = {
    (384, 448, 352, 208, 296, 148, 14, 43, 23): 10,
    (384, 96, 448, 336, 168, 274, 14, 21, 45): 11,
    (192, 416, 336, 304, 140, 74, 37, 19, 14): 12,
    (320, 416, 416, 400, 104, 22, 145, 78, 15): 13,
    (384, 416, 336, 304, 140, 74, 36, 19, 15): 14,
}


def category(A, i):
    n = len(A)
    m = size(A)
    if n == 8:
        return 0 if A == W else 1 if m == 12 else 2
    if A == X:
        return 7 + i // 4
    if A in codebook:
        return codebook[A]
    if n == 9:
        return 3 if m >= 14 else 4 if m == 13 else 15
    return 5 if 2 * m >= 3 * n else 6


def split(row, facts):
    current = {row}
    for terms in facts:
        result = set()
        for r in current:
            if any(r[i][2] <= f for i, f in terms):
                result.add(r)
                continue
            for i, f in terms:
                a, p, S = r[i]
                if f & S:
                    result.add(r[:i] + ((a, p, S & f),) + r[i + 1 :])
        current = result
    return current


def restrictions(choices):
    pairs = {(z[2], x) for z in choices for x, _ in choices[z] if x >= 0 and len(z[2]) <= 9}
    table = {}
    for cnt, (A, x) in enumerate(sorted(pairs), 1):
        table[A, x] = clauses(A, x)
        if cnt % 200 == 0:
            report("Restrictions", cnt, len(pairs))
    report("Colour clauses", len(table), sum(map(len, table.values())))
    return table


def inventory(G, choices, cover, tests, page_key=None):
    def lookup(t, A, i, B, j):
        # The general proof distinguishes a possible extra host edge on the pages.
        prefix = () if page_key is None else (page_key(G.info[t]),)
        return tests[prefix + (A, i, B, j)]

    @lru_cache(None)
    def tag(z, i, x):
        A = z[2]
        k = G.index[z][i]
        p = G.info[k][0]
        four = p == 4
        single = bool(four and singleton(A, i))
        role = category(A, i)
        if role in (10, 11, 12, 13, 14):
            require(size(A) >= 13, "category")
        m = -1 if x < 0 else (x & A[i]).bit_count()
        return (role, p, k, single, (A, i, m) if four else ())

    pool = defaultdict(set)
    for z, rows in choices.items():
        for x in set(t[0] for t in rows):
            for i, k in enumerate(G.index[z]):
                pool[k].add(tag(z, i, x))

    @lru_cache(None)
    def domain(S):
        return frozenset().union(*(pool[b] for b in S))

    @lru_cache(None)
    def keep_pair(a, b):
        if a[1] != 4:
            return True
        A, i, k = a[-1]
        B, j, m = b[-1]
        if k >= 0 and m >= 0 and k != m:
            return False
        if k >= 0 and (0, k) not in lookup(a[2], A, i, B, j):
            return False
        if m >= 0 and (0, m) not in lookup(b[2], B, j, A, i):
            return False
        return True

    def extra(Bjp, p, r, t):
        B, j, m = Bjp
        return (r, p) in lookup(t, X, 8, B, j)

    states = set()
    for z, options in choices.items():
        A = z[2]
        for x, opts in options:
            row = tuple(
                (tag(z, i, x), -1 if x < 0 else (A[i] & x).bit_count(), domain(S))
                for i, S in enumerate(opts)
            )
            row = tuple(
                (a, p, S if a[1] != 4 else frozenset(b for b in S if keep_pair(a, b)))
                for a, p, S in row
            )
            if any(not t[2] for t in row):
                continue
            facts = []
            for m in cover.get((A, x), ()):
                terms = []
                for i in bits(m):
                    a, p, S = row[i]
                    sub = frozenset(b for b in S if (b[0] != 0 if a[1] == 3 else b[-2]))
                    if sub:
                        terms.append((i, sub))
                facts.append(terms)
            if A == X:
                for r in (1, 2, 3):
                    a, p, S = row[8]
                    terms = [(8, frozenset(b for b in S if extra(b[-1], p, r, b[2])))]
                    for i in range(4):
                        exceptions = frozenset(
                            b
                            for b in row[i][2]
                            if (r & 1 and b[0] in (1, 2)) or (r & 2 and b[0] == 15)
                        )
                        terms.append((i, exceptions))
                    facts.append(terms)
            for out in split(row, facts):
                states.add((A, out))
    report("Split", len(states))
    return states


def simplify(states):
    while True:
        types = set(t for A, row in states for t in row)
        book = defaultdict(set)
        for a, p, S in types:
            for b in S:
                if p >= 0:
                    book[b, p].add(a)
                    book[b, -1].add(a)
                else:
                    for m in range(-1, a[1] + 1):
                        book[b, m].add(a)
        refs = {t: (t[0], t[1], t[2] & book[t[0], t[1]]) for t in types}
        now = set()
        for A, row in states:
            new = tuple(refs[t] for t in row)
            if all(t[2] for t in new):
                now.add((A, new))
        if now == states:
            break
        states = now
    report(
        "Stable",
        len(states),
        len(types),
        len({A for A, row in states}),
        sum(len(t[2]) for t in types),
    )
    return states
