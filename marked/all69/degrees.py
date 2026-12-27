"""Joint choices of which neighbours have degree eight.

Masks on link positions specify such a choice. During the iteration a
second level of masks denotes *sets of choices*. In particular G[j] is
the set on which boundary j remains, and H[j][q] tracks its critical flag.
"""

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
    product,
    tensor,
    fails,
    fam,
    has_triangle,
)
from reserves import mutual, cost2, budget, leaves, over2
from boundary import rootmask, heads
from critical import fast_cell


def engine(I, catalogue, exact=False):
    """For exact demand lists, require equality and a witness for every demand."""
    pool, ids = catalogue

    @lru_cache(120000)
    def map8(S):
        return sum(1 << ids[j] for j in S if I[j][1] == 8)

    @lru_cache(120000)
    def options(a, h, shade, x, t, d, r):
        return tuple(
            sorted(
                set(
                    (u, f)
                    for (u, v, f), S in pool.get((a, h, shade), {}).items()
                    if S & r and (f == d if exact else not f & ~d) and not x & ~v and not u & ~t
                )
            )
        )

    @lru_cache(120000)
    def floors(k, S):
        costs = defaultdict(list)
        for j in S:
            costs[I[j][1] == 8].append(cost2(I[k], I[j]))
        return tuple((w, tuple(map(min, zip(*col)))) for w, col in costs.items())

    @lru_cache(None)
    def small(S, allowed):
        return frozenset(j for j in S if allowed >> (I[j][1] == 8) & 1)

    def nums(z, col, O):
        low = []
        r = 118 - budget(z)
        tests = leaves(z[1], z[2], z[0])
        slots = [floors(k, S) for k, S in zip(col, O)]
        for t in product(*slots):
            v = tuple(u for a, u in t)
            if sum(q[-2] for q in v) + 8 * max(q[-1] for q in v) > r:
                continue
            if over2(tests, v):
                continue
            low.append(sum(1 << j for j, (a, b) in enumerate(t) if a))
        return tuple(low)

    def check(z, B, Y, col, O, prior=None):
        s, L, A = z
        if prior is None:
            masks = nums(z, col, O)
        else:
            never = sum(1 << j for j, t in enumerate(O) if not any(I[i][1] == 8 for i in t))
            must = sum(1 << j for j, t in enumerate(O) if all(I[i][1] == 8 for i in t))
            masks = tuple(m for m in prior if not m & never and m & must == must)
        if not masks:
            return (), (), (), ()
        n = len(A)
        active = (1 << len(masks)) - 1
        low = [sum(1 << t for t, m in enumerate(masks) if m >> j & 1) for j in range(n)]
        occ = tuple(sum(1 << k for k, q in enumerate(B) if q >> i & 1) for i in range(n))
        g = tensor(A, B, Y)
        G = [active] * len(Y)
        H = [{} for _ in Y]
        for j, k in enumerate(Y):
            for q in bits(k >> 32):
                H[j][q] = (
                    active
                    if B[q].bit_count() == 2
                    else active & ~reduce(or_, (low[i] for i in bits(B[q])), 0)
                )
        rules = []
        for i, k in enumerate(col):
            if not low[i]:
                continue
            r = map8(O[i])
            U = tuple(bits(A[i]))
            a, h = induced(A, U), induced(L, U)
            d = heads(A, i, B)
            merge = defaultdict(dict)
            root = rootmask(A, i)
            cl, ch = fast_cell(A, i)
            Q = {
                1 << l: j
                for l, u in enumerate(U)
                for j, q in enumerate(B)
                if q == ((1 << i) | (1 << u))
            }
            for j, y in enumerate(Y):
                val = cl[y & 1023] | ch[(y & 0xFFFFFFFF) >> 10]
                merge[(y & 0xFFFFFFFF) & ~root][val] = j
            for key, part in merge.items():
                sample = next(iter(part.values()))
                x, t, shade = map(int, g[i, sample])
                if not x and not any((Y[j] >> 32) & occ[i] for j in part.values()):
                    continue
                result = []
                for u, f in options(a, h, shade, x, t, d, r):
                    ids0 = tuple(part[y] for y in bits(u))
                    demand = tuple(Q[1 << w] for w in bits(f))
                    result.append((ids0, demand))
                own = tuple(part.values())
                rules.append((i, x, own, result))
        previous = ()
        possible = [active] * len(B)
        while True:
            old = tuple(G)
            for i, x, own, result in rules:
                m = active & low[i]
                if not m:
                    continue
                anyok = {j: 0 for j in own}
                each = {j: {} for j in own}
                for alt, demand in result:
                    allow = m
                    for u in alt:
                        allow &= G[u]
                    for q in demand:
                        allow &= possible[q]
                    if not allow:
                        continue
                    for j in alt:
                        anyok[j] |= allow
                        row = each[j]
                        for q in demand:
                            row[q] = row.get(q, 0) | allow
                for j in own:
                    if x:
                        G[j] &= ~m | anyok[j]
                    if G[j] & m:
                        for q in H[j]:
                            if B[q] >> i & 1:
                                H[j][q] &= ~m | each[j].get(q, 0)
            valid = [0] * len(B)
            for j, colH in enumerate(H):
                if G[j]:
                    for q, w in colH.items():
                        valid[q] |= w & G[j]
            if exact:
                for val in valid:
                    active &= val
            else:
                for i in range(n):
                    active &= reduce(or_, (valid[j] for j in bits(occ[i])), 0)
            if not active:
                return (), (), (), ()
            if old == tuple(G) and previous == (active, valid):
                break
            previous = active, valid
            possible = valid
        usable = tuple(masks[k] for k in bits(active))
        O2 = tuple(
            small(S, (2 if (active & u) else 0) | (1 if (active & ~u) else 0))
            for S, u in zip(O, low)
        )
        states = tuple(
            (y & 0xFFFFFFFF) | (sum(1 << q for q, w in H[j].items() if w & G[j] & active) << 32)
            for j, y in enumerate(Y)
            if G[j] & active
        )
        return usable, O2, states, tuple((valid[q] & active) for q in range(len(B)))

    return check


def recompute(A, B, Y):
    valid = reduce(or_, (s >> 32 for s in Y), 0)
    while valid + 1 != 1 << len(B):
        indices = tuple(bits(valid))
        Q = tuple(B[j] for j in indices)
        if reduce(or_, Q, 0) != (1 << len(A)) - 1:
            return (), ()
        W = {y & 0xFFFFFFFF: y >> 32 for y in fails(A, Q)}
        Y = tuple(
            (s & 0xFFFFFFFF) | ((relabel(s >> 32, indices) & W[s & 0xFFFFFFFF]) << 32)
            for s in Y
            if (s & 0xFFFFFFFF) in W
        )
        B = Q
        valid = reduce(or_, (s >> 32 for s in Y), 0)
    return B, Y


def masks_at_eight(data, catalogue):
    V, I, O, P, D = data
    check = engine(I, catalogue)
    C = {}
    B = {}
    L = {}
    conditions = {}
    for t, z in enumerate(V):
        m, N, Y, yes = check(z, P[z], D[z], V[z], O[z])
        if not m:
            continue
        b, y = recompute(z[2], P[z], Y)
        if not y:
            continue
        C[z] = y
        B[z] = b
        L[z] = N
        conditions[z] = m
    v, i, o = mutual(V, I, L)
    B = {z: B[z] for z in v}
    T = {z: C[z] for z in v}
    M = {z: conditions[z] for z in v}
    counts = len(v), sum(map(len, M.values())), describe(v)[2]
    report("Joint degree choices", counts)
    require(counts == (3585, 256437, 1080), "degree choices")
    return (v, i, o, B, T), M


def initial_exact(data, F, M, catalogue):
    V, I, O, P, D = data
    test = engine(I, catalogue, exact=True)
    result = {}
    h = Counter()
    E = 0
    for z, b in P.items():
        s, L, A = z
        if not has_triangle(A):
            continue
        for B, Y in fam(A, b, D[z]):
            t = z, B
            if t not in F:
                continue
            u = tuple(S & U for S, U in zip(O[z], F[t]))
            if not all(u):
                continue
            h["tests"] += 1
            h["Y"] += len(Y)
            m, w, y, a = test(z, B, Y, V[z], u, M[z])
            if not m:
                continue
            result[t] = (w, y, m)
            h["finalY"] += len(y)
            h["masks"] += len(m)
        E += 1
        if E % 75 == 0:
            report("exact", E, len(result), h)
    report("results", len(result), len(set(k[0] for k in result)), h)
    require((len(result), len({z for z, b in result})) == (3220, 264), "exact low")
    return result
