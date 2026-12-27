"""Adjacent leaves and the forest saving of SELECTION §6."""

from bindings import (
    lru_cache,
    reduce,
    or_,
    bits,
    report,
    describe,
    defaultdict,
    Counter,
    choose,
    has_triangle,
)
from reserves import small, fixed, mutual


def one_link(L, A, i):
    # Forbid a nonempty independent list of up to two pages in exterior reserves.
    # Record how many exterior overlaps may be charged at this end.
    n = len(L)
    be, ts = small(L)
    rem = ((1 << n) - 1) ^ L[i] ^ (1 << i)
    C = tuple(bits(A[i]))
    if not any(A[i] & A[j] for j in C):
        return {}

    @lru_cache(None)
    def marks(left, m):
        w = tuple(bits(left))
        V = tuple(bits(m))
        ext = w + V

        def rr(e):
            return sum(1 << d for d, k in enumerate(ext) if e >> k & 1)

        bare = tuple(rr(e) for e in be if not e & ~(m | left))
        tri = tuple(rr(e) for e in ts if not e & ~(m | left))
        return fixed(len(w), bare, tri)

    summary = {}
    for e in (1, 2):
        for nbr in choose(C, e):
            exclude = sum(1 << j for j in nbr)
            if any(L[j] & exclude or not A[i] & A[j] for j in nbr):
                continue
            forbidden = reduce(or_, (L[j] for j in nbr), 0)
            avail = rem & ~forbidden
            more = A[i] & ~(exclude | forbidden)
            for m in range(1 << len(C)):
                R = sum(1 << C[t] for t in bits(m))
                if R & ~more or any(L[j] & R for j in bits(R)):
                    continue
                if R.bit_count() > 4:
                    continue
                sizes = marks(avail, R)
                for flag in range(1 << e):
                    label = tuple(
                        sorted(
                            ((A[i] & A[j]).bit_count(), (A[i] & L[j]).bit_count(), flag >> d & 1)
                            for d, j in enumerate(nbr)
                        )
                    )
                    value = sum(
                        (rem & L[j]).bit_count() for d, j in enumerate(nbr) if flag >> d & 1
                    )
                    code = (label, R.bit_count())
                    cur = summary.get(code, (99, 99, 99))
                    summary[code] = tuple(min(a, value + b) for a, b in zip(cur, sizes))
    return summary


def adjcosts(V, I):
    groups = defaultdict(dict)
    for z, col in V.items():
        s, L, A = z
        if not has_triangle(A):
            continue
        for i, k in enumerate(col):
            out = groups[k]
            base = L[i].bit_count() + s
            for code, value in one_link(L, A, i).items():
                cur = out.get(code, (99, 99, 99))
                out[code] = tuple(min(a, base + b) for a, b in zip(cur, value))
    report("costs", len(groups), sum(map(len, groups.values())))
    return dict(groups)


def triples4(z):
    s, L, A = z
    n = len(A)
    full = (1 << n) - 1
    bare = tuple(sum(1 << j for j in bits(u) if not u & L[j]) for u in L)
    result = []
    for T in choose(range(n), 3):
        m = sum(1 << j for j in T)
        N = tuple((u, v) for u in T for v in T if u < v and L[u] >> v & 1)
        if not 1 <= len(N) <= 2:
            continue
        if any(not (A[u] >> v & 1 and A[u] & A[v]) for u, v in N):
            continue
        M = full ^ m
        for j in T:
            M &= ~(bare[j] | (L[j] ^ A[j]))
        best = {}

        def grow(P, R):
            key = tuple((L[j] & R).bit_count() for j in T)
            if max(key) > 4:
                return
            best[key] = min(best.get(key, 50), 22 - s - R.bit_count())
            while P:
                v = P & -P
                P ^= v
                w = v.bit_length() - 1
                if bare[w] & R:
                    continue
                adj = L[w] & (R | m)
                if any(L[j] & adj for j in bits(adj)):
                    continue
                grow(P, R | v)

        grow(M, 0)
        for mask in range(1 << len(N)):
            labels = {j: [] for j in T}
            for h, (u, v) in enumerate(N):
                take = mask >> h & 1
                c = (A[u] & A[v]).bit_count()
                labels[u].append((c, (A[u] & L[v]).bit_count(), take))
                labels[v].append((c, (A[v] & L[u]).bit_count(), 1 - take))
            for keys, v in best.items():
                result.append(
                    (*T, *((tuple(sorted(labels[j])), key) for j, key in zip(T, keys)), v)
                )
    return tuple(result)


def improve(V, I, O, P, D):
    cost = adjcosts(V, I)

    @lru_cache(None)
    def vals(k, r):
        key, p = r
        return cost.get(k, {}).get(r, (99, 99, 99)) if key else I[k][4 + 3 * p : 7 + 3 * p]

    @lru_cache(120000)
    def scores(k, S, r):
        v = I[k][2]
        return tuple(v + min(x) for x in zip(*(vals(j, r) for j in S)))

    def fee(b, c):
        return (
            max(b[0] + c[1], b[1] + c[0]),
            max(b[0] + c[2], b[2] + c[0]),
            max(b[2] + c[1], b[1] + c[2]),
        )

    def need(b, c, d):
        v, u, t = fee(b, c)
        return d - t, d - u, d - v

    def cut(v, t):
        return any(a >= b for a, b in zip(v, t))

    @lru_cache(200000)
    def allow(k, S, limits):
        v = I[k][2]
        return frozenset(
            j
            for j in S
            if all(all(t + v < u for t, u in zip(vals(j, r), value)) for r, value in limits)
        )

    W = {}
    H = Counter()
    for z, col in V.items():
        s, L, A = z
        if not has_triangle(A):
            W[z] = O[z]
            continue
        terms = triples4(z)
        limits = [{} for _ in col]

        def row(i, r):
            return scores(col[i], O[z][i], r)

        for i, j, k, a, b, c, d in terms:
            p, q, r = row(i, a), row(j, b), row(k, c)
            if cut(p, need(q, r, d)):
                H[len(A), "raw"] += 1
                break
            for l, y, v in ((i, a, need(q, r, d)), (j, b, need(p, r, d)), (k, c, need(p, q, d))):
                old = limits[l].get(y, (99, 99, 99))
                limits[l][y] = tuple(min(e, f) for e, f in zip(old, v))
        else:
            out = tuple(
                allow(k, S, tuple(sorted(l.items()))) if l else S
                for k, S, l in zip(col, O[z], limits)
            )
            if all(out):
                W[z] = out
            else:
                H[len(A), "choice"] += 1
    report("removed", H, describe(W), sum(sum(map(len, t)) for t in W.values()))
    v, i, o = mutual(V, I, W)
    return v, i, o, {z: P[z] for z in v}, {z: D[z] for z in v}
