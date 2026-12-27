"""Directed link types and the three-leaf tests. See SELECTION.md.

A centre is indexed by z=(s,L,A). V[z] is the vector of its type numbers.
I[j] records (page shape, h, delta, s, *scores) for type j. For every position
of z, O[z] gives a set of possible type numbers at the opposite end.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bindings import (
    lru_cache,
    reduce,
    or_,
    bits,
    choose,
    size,
    report,
    describe,
    require,
    defaultdict,
    successful,
)


@lru_cache(120000)
def fixed(n, bare, tri):
    """n exterior vertices. Up to four following vertices are compulsory.
    Bare edges must be marked. Every retained triangle must get one mark.
    Record the best exterior counts at budgets I,H,B separately.
    """
    be = tuple(bare)
    T = tuple(tuple(q ^ (1 << i) for i in bits(q)) for q in tri)
    I = H = B = 0

    def mark(h, w, k, m):
        if k > 6 or w.bit_count() > 5:
            return 0
        small = k <= 3 and w.bit_count() <= 4
        if not h:
            return 2 if small else 1
        i = h[0]
        res = 0
        for e in T[i]:
            cnt = tuple(j for j in h if e not in T[j])
            hit = sum(1 << j for j in h if e in T[j])
            bad = any((m >> j & 1) and e in q for j, q in enumerate(T))
            if bad:
                continue
            res = max(res, mark(cnt, w | e, k + 1, m | hit))
            if res == 2:
                return 2
        return res

    for m in range((1 << n) - 1, -1, -1):
        t = m.bit_count()
        if t <= I:
            continue
        mask = m | (((1 << 4) - 1) << n)
        marks = tuple(e for e in be if e & mask == e)
        h = tuple(j for j, e in enumerate(tri) if e & mask == e)
        if not marks and not h:
            I = t
            H = max(H, t)
            B = max(B, t)
            if I == n:
                break
            continue
        if t <= H:
            continue
        v = mark(h, reduce(or_, marks, 0), len(marks), 0)
        if v:
            B = max(B, t)
            if v == 2:
                H = max(H, t)
    return I, H, B


def small(g):
    bare = tuple(
        (1 << i) | (1 << j) for i, u in enumerate(g) for j in bits(u) if i < j and not u & g[j]
    )
    tri = tuple(
        (1 << i) | (1 << j) | (1 << k)
        for i, u in enumerate(g)
        for j in bits(u)
        if i < j
        for k in bits(u & g[j])
        if j < k
    )
    return bare, tri


@lru_cache(40000)
def caps(L):
    n = len(L)
    be, tr = small(L)
    result = []
    for i, m in enumerate(L):
        rem = ((1 << n) - 1) ^ m ^ (1 << i)
        index = tuple(bits(rem))

        def red(q):
            return sum(1 << j for j, k in enumerate(index) if q >> k & 1)

        b = tuple(red(e) for e in be if not e & ~rem)
        t = tuple(red(e) for e in tr if not e & ~rem)
        result.append(fixed(len(index), b, t))
    return tuple(result)


def profile(s, L, A):
    row = []
    n = len(A)
    for i, (p, d, W) in enumerate(zip(A, L, caps(L))):
        page = (
            p.bit_count(),
            tuple(sorted(((p & A[j]).bit_count(), (p & L[j]).bit_count()) for j in bits(p))),
        )
        u = d.bit_count()
        row.append((page, n, u - p.bit_count(), s, *(x + u + s for x in W)))
    return tuple(row)


@lru_cache(80000)
def triples(L, s):
    # Independent three, retained vertices avoiding all three.
    bare, ts = small(L)
    n = len(L)
    bad = [0] * n
    for e in bare:
        u, v = bits(e)
        bad[u] |= 1 << v
        bad[v] |= 1 << u

    @lru_cache(None)
    def best(m):
        for h in ts:
            if h & m == h:
                return max(best(m ^ (1 << i)) for i in bits(h))
        for i in bits(m):
            if bad[i] & m:
                return max(best(m ^ (1 << i)), 1 + best(m & ~bad[i] ^ (1 << i)))
        return m.bit_count()

    full = (1 << n) - 1
    out = []
    for i, u in enumerate(L):
        r = full & ~((1 << (i + 1)) - 1) & ~u
        for j in bits(r):
            for k in bits(r & ~L[j] & ~((1 << (j + 1)) - 1)):
                m = full & ~(u | L[j] | L[k] | (1 << i) | (1 << j) | (1 << k))
                out.append(((i, j, k), 22 - s - best(m)))
    return tuple(out)


def compatible(a, b):
    if a[0] != b[0]:
        return False
    if a[1] + b[1] < 12 + a[0][0]:
        return False
    return a[1] + b[2] <= 13 - a[3] and b[1] + a[2] <= 13 - b[3]


def cost(a, b):
    return tuple(x + a[2] for x in b[4:7]) + (b[1] - 8 + 2 * b[3] + 2 * b[2], b[2], b[1])


def quick(rows):
    """Start with retained points disjoint from all leaf neighbourhoods."""
    report("read", describe(rows))
    by = defaultdict(set)
    table = {}
    names = {}
    for z in rows:
        layer = profile(*z)
        table[z] = tuple(names.setdefault(a, len(names)) for a in layer)
        for t, a in zip(table[z], layer):
            by[a[0]].add(t)
    info = tuple(names)
    report("profiles", len(info), len(by), max(map(len, by.values())))
    possible = tuple(frozenset(j for j in by[a[0]] if compatible(a, info[j])) for a in info)

    @lru_cache(40000)
    def lower(k, valid):
        if not valid:
            return None
        return tuple(min(r) for r in zip(*(cost(info[k], info[j]) for j in valid)))

    while True:
        keep = {}
        for z, T in table.items():
            s, L, A = z
            W = [lower(k, possible[k]) for k in T]
            if None in W:
                continue
            if (
                not s
                and 7 * len(A)
                + 4 * size(L)
                - 2 * size(A)
                + sum(t[3] for t in W)
                + 8 * max(t[4] for t in W)
                > 118
            ):
                continue
            if successful(triples(L, s), W):
                continue
            keep[z] = T
        report("quick", describe(keep))
        if keep.keys() == table.keys():
            break
        pool = {k for T in keep.values() for k in T}
        possible = tuple(t & pool if i in pool else frozenset() for i, t in enumerate(possible))
        table = keep
    require(len(info) == 1025 and len(table) == 30428, "coarse census")
    return table


@lru_cache(120000)
def margin(L, p, i):
    be, ts = small(L)
    others = ((1 << len(L)) - 1) ^ L[i] ^ (1 << i)
    w = tuple(bits(others))
    ans = [caps(L)[i]]
    for j in (1, 2, 3, 4):
        values = []
        for V in choose(bits(p), j):
            m = sum(1 << l for l in V)
            if any(L[l] & m for l in V):
                continue
            ext = w + V

            def rr(edge):
                return sum(1 << d for d, k in enumerate(ext) if edge >> k & 1)

            bare = tuple(rr(e) for e in be if not e & ~(m | others))
            tri = tuple(rr(e) for e in ts if not e & ~(m | others))
            values.append(fixed(len(w), bare, tri))
        ans.append(tuple(min(z) for z in zip(*values)) if values else (0, 0, 0))
    return tuple(ans)


def custom(s, L, A):
    n = len(L)
    ans = []
    for i, (tag, h, de, c, *_) in enumerate(profile(s, L, A)):
        q = L[i].bit_count() + s
        ans.append((tag, n, de, c, *(x + q for r in margin(L, A[i], i) for x in r)))
    return tuple(ans)


def leaves(L, A, s):
    """Keep the largest R for each leaf triple and vector of compulsory counts."""
    t = {}
    n = len(L)
    bare = tuple(sum(1 << j for j in bits(u) if not u & L[j]) for u in L)
    full = (1 << n) - 1
    for i, u in enumerate(L):
        pool = full & ~((1 << (i + 1)) - 1) & ~u
        for j in bits(pool):
            for k in bits(pool & ~L[j] & ~((1 << (j + 1)) - 1)):
                mask = 1 << i | 1 << j | 1 << k
                m = full ^ mask
                for l in (i, j, k):
                    m &= ~(bare[l] | (L[l] ^ A[l]))

                def walk(R, P):
                    a, b, d = ((R & L[l]).bit_count() for l in (i, j, k))
                    if max(a, b, d) > 4:
                        return
                    key = (i, j, k, a, b, d)
                    t[key] = min(t.get(key, 50), 22 - s - R.bit_count())
                    while P:
                        v = P & -P
                        P ^= v
                        w = v.bit_length() - 1
                        if bare[w] & R:
                            continue
                        adj = L[w] & (R | mask)
                        if any(adj & L[l] for l in bits(adj)):
                            continue
                        walk(R | v, P)

                walk(0, m)
    return tuple((i, j, k, 3 * a, 3 * b, 3 * d, v) for (i, j, k, a, b, d), v in t.items())


def over2(tests, W):
    for i, j, k, r, t, u, b in tests:
        a = W[i]
        c = W[j]
        d = W[k]
        if (
            a[r] + max(c[t + 1] + d[u + 2], c[t + 2] + d[u + 1]) >= b
            or c[t] + max(a[r + 1] + d[u + 2], a[r + 2] + d[u + 1]) >= b
            or d[u] + max(a[r + 1] + c[t + 2], a[r + 2] + c[t + 1]) >= b
        ):
            return True
    return False


def budget(z):
    """For s=1 the sentinel makes the degree-13 test vacuous."""
    s, L, A = z
    return 7 * len(A) + 4 * size(L) - 2 * size(A) if not s else -500


def cost2(a, b):
    return tuple(x + a[2] for x in b[4:]) + (b[1] - 8 + 2 * b[3] + 2 * b[2], b[2])


def initial(rows):
    """Refine the types by allowing retained neighbours at each leaf."""
    types = {}
    table = {}
    groups = defaultdict(set)
    for z in rows:
        layer = custom(*z)
        table[z] = tuple(types.setdefault(a, len(types)) for a in layer)
        for t, a in zip(table[z], layer):
            groups[a[0]].add(t)
    info = tuple(types)
    report("detailed labels", len(info), len(groups), max(map(len, groups.values())), "types")
    opts = tuple(frozenset(j for j in groups[a[0]] if compatible(a, info[j])) for a in info)
    live = {z: tuple(opts[k] for k in T) for z, T in table.items()}
    return table, info, live


def mutual(table, info, live):
    """Prune each possible opposite type separately to reciprocal closure."""

    @lru_cache(120000)
    def offers(i, S):
        v = defaultdict(set)
        for b in S:
            v[cost2(info[i], info[b])].add(b)
        return tuple(min(r) for r in zip(*v)), tuple((k, frozenset(t)) for k, t in v.items())

    @lru_cache(None)
    def tests(z):
        t = leaves(z[1], z[2], z[0])
        return t, tuple(tuple(d for d in t if i in d[:3]) for i in range(len(z[1])))

    library = {}

    def canon(s):
        u = frozenset(s)
        return library.setdefault(u, u)

    def prune(z, choices):
        if not all(choices):
            return None
        row = [offers(i, s) for i, s in zip(table[z], choices)]
        lo = [a for a, _ in row]
        price = budget(z) + sum(t[-2] for t in lo)
        if price + 8 * max(t[-1] for t in lo) > 118:
            return None
        t, affected = tests(z)
        if over2(t, lo):
            return None

        result = []
        for i, (orig, vals) in enumerate(row):
            avail = set()
            st = max(v[-1] for j, v in enumerate(lo) if j != i)
            bounds = [99] * 15
            for u, v, w, r, t, q, need in affected[i]:
                if i == v:
                    u, v = v, u
                    r, t = t, r
                if i == w:
                    u, w = w, u
                    r, q = q, r
                b = lo[v]
                c = lo[w]
                bounds[r] = min(bounds[r], need - max(b[t + 1] + c[q + 2], b[t + 2] + c[q + 1]))
                bounds[r + 1] = min(bounds[r + 1], need - max(b[t] + c[q + 2], b[t + 2] + c[q]))
                bounds[r + 2] = min(bounds[r + 2], need - max(b[t] + c[q + 1], b[t + 1] + c[q]))
            cols = tuple((j, v) for j, v in enumerate(bounds) if v < 16)
            for x, ch in vals:
                if price - orig[-2] + x[-2] + 8 * max(x[-1], st) > 118:
                    continue
                if all(x[j] < v for j, v in cols):
                    avail.update(ch)
            if not avail:
                return None
            result.append(canon(avail))
        return tuple(result)

    while True:
        keep = {}
        reverse = defaultdict(set)
        for z, r in live.items():
            w = prune(z, r)
            if w:
                keep[z] = w
                for i, t in zip(table[z], w):
                    for j in t:
                        reverse[j].add(i)
        out = {
            z: tuple(canon(t & reverse[i]) for t, i in zip(w, table[z])) for z, w in keep.items()
        }
        out = {z: tuple(map(frozenset, w)) for z, w in out.items() if all(w)}
        report("detailed", describe(out), sum(sum(map(len, t)) for t in out.values()))
        if live == out:
            break
        live = out
    return {z: table[z] for z in live}, info, live


def detailed(rows):
    V, I, O = mutual(*initial(quick(rows)))
    require(
        (len(V), len(I), sum(sum(map(len, t)) for t in O.values())) == (18022, 8004, 4843664),
        "detailed census",
    )
    return V, I, O


if __name__ == "__main__":
    from hosts import both

    detailed(both())
