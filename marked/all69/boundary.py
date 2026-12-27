"""Failed boundary colourings and the restrictions from degree eight.

A boundary record stores its red edge mask in the low word. Bit 32+j
permits demand j as the sole missed demand. The permits are upper bounds.
See COLOUR.md for the two inclusions used below.
"""

from pathlib import Path
import sys
import zlib

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bindings import (
    lru_cache,
    reduce,
    or_,
    bits,
    report,
    describe,
    require,
    defaultdict,
    Counter,
    induced,
    relabel,
    permutations,
    edges,
    fails,
    projections,
    tensor,
    demands,
    np,
)
from reserves import mutual


@lru_cache(None)
def page_maps(page):
    return tuple(
        (
            induced(page, m),
            tuple(relabel(x, m) for x in range(1 << len(page))),
            tuple(
                edges(page).index(sum(1 << m[j] for j in bits(e))) for e in edges(induced(page, m))
            ),
        )
        for m in permutations(range(len(page)))
    )


def pivot(V):
    """Prune demands even before deciding the exact subfamilies."""
    P = {}
    M = {}
    for step, z in enumerate(V):
        s, L, A = z
        b = demands(L, A)
        while reduce(or_, b, 0) == (1 << len(A)) - 1:
            if (A, b) in M:
                P[z] = b
                break
            Y = fails(A, b)
            if not Y:
                break
            live = reduce(or_, (y >> 32 for y in Y), 0)
            if live == (1 << len(b)) - 1:
                P[z] = b
                M[A, b] = Y
                break
            b = tuple(b[j] for j in bits(live))
        if (step + 1) % 5000 == 0:
            report("Pivotal test", step + 1, len(P))
    counts = len(P), len(M), sum(map(len, M.values()))
    report("Potential demand lists, boundary keys and failures", counts)
    require(counts == (17030, 16675, 9344599), counts)
    return P, M


def packed(M):
    G = {}
    count = slots = 0
    for (A, b), Y in M.items():
        r, g = projections(A, b, Y)
        require(np.array_equal(g[:, :, 0] == 0, (g[:, :, 1] & 1) != 0), "initial zero projections")
        G[A, b] = zlib.compress(g, 1)
        count += r
        slots += len(A) * len(Y)
    report("Root groups and records", count, slots)
    require((count, slots) == (36346259, 99809888), "projections")
    return G


def unpack(G, M, A, b):
    if (A, b) not in G:
        return tensor(A, b, M[A, b])
    return np.frombuffer(zlib.decompress(G[A, b]), dtype=np.uint64).reshape(len(A), len(M[A, b]), 3)


def coarse_library(V, P, M, G):
    # At first use a superset of the real demand list on BOTH sides,
    # and ignore the extra host edges in the page graph.
    vals = defaultdict(Counter)
    for z, b in P.items():
        s, L, A = z
        if len(A) != 8:
            continue
        g = unpack(G, M, A, b)
        for i, k in enumerate(V[z]):
            page = induced(A, tuple(bits(A[i])))
            if len(page) <= 2:
                continue
            for x, y, shade in set(map(tuple, g[i].tolist())):
                require(x, "empty projection at degree eight")
                for other, tr, mo in page_maps(page):
                    key = (other, relabel(shade, mo))
                    X = sum(1 << tr[t] for t in bits(x))
                    Y = sum(1 << tr[t] for t in bits(y))
                    vals[key][X, Y] |= 1 << k
    return {k: tuple((x, y, v) for (x, y), v in t.items()) for k, t in vals.items()}


def screen(V, I, O, P, M, G):
    db = coarse_library(V, P, M, G)

    @lru_cache(1200000)
    def accept(pg, x, y, shade):
        out = 0
        for r, t, v in db.get((pg, shade), ()):
            if x & t == x and r & y == r:
                out |= v
        return out

    @lru_cache(None)
    def subset(S):
        return sum(1 << j for j in S)

    high = sum(1 << i for i, a in enumerate(I) if a[1] > 8)

    @lru_cache(140000)
    def meeting(S, b):
        if b == -1:
            return S
        return frozenset(bits(subset(S) & (b | high)))

    live = {}
    for z, b in P.items():
        s, L, A = z
        g = unpack(G, M, A, b)
        rows = []
        for i, col in enumerate(g):
            page = induced(A, tuple(bits(A[i])))
            if len(page) <= 2:
                rows.append(-1)
            else:
                cols = set(map(tuple, col.tolist()))
                rows.append(reduce(or_, (accept(page, *row) for row in cols), 0))
        variants = tuple(meeting(S, w) for S, w in zip(O[z], rows))
        if all(variants):
            live[z] = variants
    return mutual(V, I, live)


def part(A, b):
    require(len(A) == 8, "degree eight")
    stack = [(b, 0)]
    while stack:
        r, d = stack.pop()
        if reduce(or_, r, 0) != (1 << len(A)) - 1:
            continue
        S = fails(A, r)
        if not S:
            continue
        if reduce(or_, (s >> 32 for s in S), 0) == (1 << len(r)) - 1:
            yield r, S
        for i in range(d, len(r)):
            stack.append((r[:i] + r[i + 1 :], i))


def sg(D, n):
    t = 0
    for q in D:
        if q.bit_count() == 1:
            t |= q
    return t


def heads(A, i, b):
    U = tuple(bits(A[i]))
    return sg((relabel(q, U) for q in b if q >> i & 1), len(U))


def library8(V, I, P):
    stats = Counter()
    pool = defaultdict(Counter)
    ID = {}

    @lru_cache(None)
    def variants(A, b):
        return tuple((r, tensor(A, r, y)) for r, y in part(A, b))

    for (s, L, A), vec in V.items():
        if len(A) != 8:
            continue
        for r, g in variants(A, P[s, L, A]):
            stats["sub"] += 1
            require(all(q.bit_count() == 2 for q in r), "four-clique demand at eight")
            for i, k in enumerate(vec):
                C = tuple(bits(A[i]))
                al = induced(A, C)
                gl = induced(L, C)
                D = heads(A, i, r)
                require(D, "no shared demand")
                mask = 1 << ID.setdefault(k, len(ID))
                rows = set(map(tuple, g[i].tolist()))
                for (other, tr, mo), perm in zip(page_maps(al), permutations(range(len(C)))):
                    h = induced(gl, perm)
                    d = tr[D]
                    for x, y, shade in rows:
                        require(x and y, "empty group")
                        left = sum(1 << tr[j] for j in bits(x))
                        right = sum(1 << tr[j] for j in bits(y))
                        pool[other, h, relabel(shade, mo)][left, right, d] |= mask
                        stats["cases"] += 1
    stats["keys"] = len(pool)
    stats["pairs"] = sum(len(p) for p in pool.values())
    stats["id"] = len(ID)
    report("small", stats)
    return dict(pool), ID


@lru_cache(None)
def rootmask(A, i):
    return sum(1 << j for j, e in enumerate(edges(A)) if e >> i & 1)


def position(t, A, i):
    return relabel(t, tuple(bits(rootmask(A, i))))


def projectioncache(A, b, Y, g, i):
    where = {}
    r = rootmask(A, i)
    d = heads(A, i, b)
    qneigh = sum(1 << j for j, q in enumerate(b) if q >> i & 1)
    Q = tuple(
        next((1 << j for j, q in enumerate(b) if q == (1 << u) | (1 << i)), 0) for u in bits(A[i])
    )
    for j, k in enumerate(Y):
        u = (k & 0xFFFFFFFF) & ~r
        if u not in where:
            where[u] = [int(g[i, j, 0]), int(g[i, j, 2]), {}]
        where[u][2][position(k, A, i)] = j
    return d, qneigh, Q, tuple(where.values())


def inspect(V, I, O, P, M, G):
    pool, ids = library8(V, I, P)

    @lru_cache(None)
    def labels(t):
        return sum(1 << ids[h] for h in t if h in ids)

    @lru_cache(1200000)
    def match(a, h, shade, x, t, d, y, ref):
        out = crit = 0
        for (u, r, f), S in pool.get((a, h, shade), {}).items():
            if not S & ref or d & f != f or x & ~r or u & ~t or not u >> y & 1:
                continue
            out |= S & ref
            crit |= f
        return out, crit

    def check(z, b, Y):
        s, L, A = z
        g = unpack(G, M, A, b)
        test = []
        for i, k in enumerate(O[z]):
            if any(I[j][1] > 8 for j in k):
                continue
            C = tuple(bits(A[i]))
            a, h = induced(A, C), induced(L, C)
            r = labels(k)
            test.append((i, r, a, h, projectioncache(A, b, Y, g, i)))
        old = [int(t >> 32) for t in Y]
        present = set(range(len(Y)))
        while present:
            alive = present.copy()
            for i, r, a, h, (d, qneigh, Q, groups) in test:
                for x, shade, p in groups:
                    loc = [(y, j) for y, j in p.items() if j in present]
                    if not loc:
                        continue
                    t = sum(1 << y for y, j in loc)
                    for y, j in loc:
                        if not x and not old[j] & qneigh:
                            continue
                        v, w = match(a, h, shade, x, t, d, y, r)
                        if x and not v:
                            present.discard(j)
                            continue
                        old[j] &= ~qneigh | sum(Q[u] for u in bits(w))
            if alive == present:
                break
        return tuple(sorted((Y[j] & 0xFFFFFFFF) | (old[j] << 32) for j in present))

    live = {}
    cases = {}
    for t, (z, b) in enumerate(P.items()):
        s, L, A = z
        low = sum(1 << i for i, k in enumerate(O[z]) if all(I[j][1] == 8 for j in k))
        B = tuple(q for q in b if q.bit_count() == 2 or not q & low)
        while reduce(or_, B, 0) == (1 << len(A)) - 1:
            if (A, B) not in M:
                M[A, B] = fails(A, B)
            Y = M[A, B]
            if not Y:
                break
            Y2 = check(z, B, Y) if low else Y
            if not Y2:
                break
            allow = reduce(or_, (s >> 32 for s in Y2), 0)
            C = tuple(B[j] for j in bits(allow))
            if B == C:
                live[z] = B
                cases[z] = Y2
                break
            B = C
        if t % 1000 == 999:
            report(t + 1, len(live), match.cache_info())
    report("Forced eights", describe(live), sum(map(len, cases.values())))
    return live, cases, (pool, ids)


def check_eight(data):
    V, I, O = data
    P, M = pivot(V)
    G = packed(M)
    V, I, O = screen(V, I, O, P, M, G)
    require(len(V) == 9436, "possible eights")
    P, D, catalogue = inspect(V, I, O, {z: P[z] for z in V}, M, G)
    require((len(P), sum(map(len, D.values()))) == (6739, 339996), "forced eights")
    V, I, O = mutual(V, I, {z: O[z] for z in P})
    P = {z: P[z] for z in V}
    D = {z: D[z] for z in V}
    counts = len(V), sum(sum(map(len, t)) for t in O.values()), sum(map(len, D.values()))
    report("After degree eight", counts)
    require(counts == (6722, 1980987, 339919), "after degree eight")
    return (V, I, O, P, D), catalogue
