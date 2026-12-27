"""Critical colours on all pairs and consistency on four vertices.

At this stage all positive demands of an exact local list are two-sets.
A triangle of the link still describes a four-clique whose four triangles
are all forbidden in red. It links four different centres.
"""

from operator import and_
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
    relabel,
    permutations,
    tensor,
    choose,
)
from critical import rem, fast_cell
from families import stamp, psig, incidence, syms, merge
from degrees import engine
from adjacent import improve


@lru_cache(None)
def im(sig):
    h = stamp(sig)
    return tuple((tr, mo) for a, tr, mo in psig(sig) if a == h)


@lru_cache(120000)
def rep(tr, x):
    return rem(x, tr)


def describe_root(z, Q, Y, g, i):
    s, L, A = z
    source = tuple((j, q) for j, q in enumerate(Q) if q >> i & 1)
    sig = incidence(A, L, i, tuple(q for j, q in source))
    require(all(v.bit_count() == 1 for v in sig[2]), "triangle demands only")
    a = stamp(sig)
    d = a[2]
    C = tuple(bits(A[i]))
    tr, mo = im(sig)[0]
    qorder = tuple(next(j for j, q in source if tr[relabel(q, C)] == v) for v in d)
    data = defaultdict(list)
    low, high = fast_cell(A, i)
    for k, (w, (x, t, sh)) in enumerate(zip(Y, g[i].tolist())):
        if not x:
            continue
        pos = tr[low[w & 1023] | high[(w & 0xFFFFFFFF) >> 10]]
        data[x, t, sh].append((k, pos))
    out = []
    for (x, t, sh), rows in data.items():
        # Different fixed boundary parts may give the same projection lists.
        # Take an upper bound on the possible critical colours at this root.
        H = [0] * len(d)
        for k, pos in rows:
            for j, q in enumerate(qorder):
                if Y[k] >> (32 + q) & 1:
                    H[j] |= 1 << pos
        out.append(((rep(tr, x), rep(tr, t), relabel(sh, mo), tuple(H)), rows))
    return a, tuple(out), qorder


@lru_cache(150000)
def variants(a, r):
    x, t, sh, H = r
    d = a[2]
    return tuple(
        (
            rep(tr, x),
            rep(tr, t),
            relabel(sh, mo),
            tuple(rep(tr, H[next(i for i, v in enumerate(d) if tr[v] == q)]) for q in d),
        )
        for tr, mo in syms(a)
    )


@lru_cache(220000)
def relation(d, x, u):
    """Return colours witnessing a unique missed demand in both directions.
    A single combination allowing either colour on the edge invalidates the pair.
    """
    h = sum(d)
    pays = [0] * len(d)
    also = [0] * len(d)
    for p in bits(x):
        for v in bits(u):
            missed = h & ~(p | v)
            if not (p & v) or not missed:
                return
            if (missed & (missed - 1)) == 0:
                q = d.index(missed)
                pays[q] |= 1 << v
                also[q] |= 1 << p
    return tuple(pays), tuple(also)


def joint(src, V, I):
    """Test every product X times X' and propagate its critical colours."""
    grouped = defaultdict(list)
    for key, (row, Y, M) in src.items():
        z, Q = key
        s, L, A = z
        g = tensor(A, Q, Y)
        for i, k in enumerate(V[z]):
            if not any(A[j] & A[i] for j in bits(A[i])):
                continue
            a, parts, idx = describe_root(z, Q, Y, g, i)
            grouped[a].append((key, i, k, row[i], parts, idx))
    new = {k: (list(w), list(y), m) for k, (w, y, m) in src.items()}
    for a, h in grouped.items():
        tags = {}
        pool = defaultdict(Counter)
        reverse = defaultdict(Counter)
        for key, i, k, opts, parts, idx in h:
            per = []
            for j in range(len(syms(a))):
                R = tuple(sorted(variants(a, r)[j] for r, rows in parts))
                if R not in tags:
                    tag = tags[R] = 1 << len(tags)
                    for f in R:
                        pool[f[2]][f] |= tag
                per.append(tags[R])
            b = reduce(or_, per, 0)
            for w in opts:
                reverse[w][k] |= b

        @lru_cache(None)
        def supports(x, t, sh, c):
            result = defaultdict(int)
            for (u, r, _, e), mask in pool[sh].items():
                if x & ~r or u & ~t:
                    continue
                yes = relation(a[2], x, u)
                if not yes:
                    continue
                send, recv = yes
                if any(z & ~w for z, w in zip(send, c)) or any(z & ~w for z, w in zip(recv, e)):
                    continue
                for pos in bits(u):
                    result[pos, -1] |= mask
                for j, q in enumerate(send):
                    if q:
                        result[-1, j] |= mask
                    for pos in bits(q):
                        result[pos, j] |= mask
            return dict(result)

        for key, i, k, opts, parts, idx in h:
            w, y, m = new[key]
            if not y:
                continue
            prec = [supports(*r) for r, rows in parts]
            eligible = reduce(
                and_,
                (reduce(or_, (s.get((-1, j), 0) for s in prec), 0) for j in range(len(idx))),
                -1,
            )
            rec = reverse[k]
            U = frozenset(l for l in opts if rec.get(l, 0) & eligible)
            if not U:
                y.clear()
                continue
            w[i] = U
            flags = eligible & reduce(or_, (rec[l] for l in U), 0)
            for supp, (r, rows) in zip(prec, parts):
                for l, v in rows:
                    if not supp.get((v, -1), 0) & flags:
                        y[l] = -1
                        continue
                    if y[l] < 0:
                        continue
                    for j, q in enumerate(idx):
                        if y[l] >> (32 + q) & 1 and not supp.get((v, j), 0) & flags:
                            y[l] &= ~(1 << (32 + q))
        supports.cache_clear()
    result = {}
    for key, (W, Y, M) in new.items():
        z, Q = key
        active = tuple(y for y in Y if y >= 0)
        if not active or reduce(or_, (j >> 32 for j in active), 0) + 1 != 1 << len(Q):
            continue
        must = sum(1 << j for j, t in enumerate(W) if all(I[i][1] == 8 for i in t))
        never = sum(1 << j for j, t in enumerate(W) if not any(I[i][1] == 8 for i in t))
        masks = tuple(t for t in M if not t & never and t & must == must)
        if not masks:
            continue
        light = reduce(or_, masks, 0)
        dark = reduce(and_, masks)
        row = tuple(
            frozenset(k for k in u if (light >> i & 1 if I[k][1] == 8 else not dark >> i & 1))
            for i, u in enumerate(W)
        )
        result[key] = (row, active, masks)
    return result


def cliques(A):
    return tuple(
        tri for tri in choose(range(len(A)), 3) if all((A[i] >> j) & 1 for i, j in choose(tri, 2))
    )


@lru_cache(120000)
def target(sig, anchors):
    tr, _ = im(sig)[0]
    a = stamp(sig)
    fixed = tuple(tr[1 << v] for v in anchors)
    marks = tuple(tuple(r[e] for e in fixed) for r, _ in syms(a))
    return (a, min(marks)), tuple(j for j, r in enumerate(marks) if r == min(marks))


def prepare4(X, V, I):
    """Distinguish the ordered pair of pages belonging to the four-clique."""
    groups = defaultdict(dict)
    cases = {}
    choices = {}
    for key, (row, Y, M) in X.items():
        z, Q = key
        s, L, A = z
        g = tensor(A, Q, Y)
        points = {}
        ts = cliques(A)
        for i in set(i for W in ts for i in W):
            a, parts, idx = describe_root(z, Q, Y, g, i)
            sig = incidence(A, L, i, tuple(q for q in Q if q >> i & 1))
            R = tuple(
                tuple(sorted(variants(a, r)[j] for r, vals in parts)) for j in range(len(syms(a)))
            )
            points[i] = (sig, R)
        for W in ts:
            w = sum(1 << j for j in W)
            Z = set()
            dirs = {}
            for i, j, k in permutations(W):
                sig, R = points[i]
                C = tuple(bits(A[i]))
                c, r = target(sig, (C.index(j), C.index(k)))
                # One class of colour patterns up to permutations fixing
                # the two distinguished pages pointwise.
                F = tuple(sorted(set(R[t] for t in r)))
                bucket = groups[c]
                dirs[i, j, k] = bucket.setdefault(F, len(bucket))
                dirs[i, j, k] = c, dirs[i, j, k]
            for m in set(t & w for t in M):
                for i, j, k in permutations(W):
                    trip = (i, j, k)
                    roles = []
                    for u in trip:
                        a, b = tuple(t for t in trip if t != u)
                        c, f = dirs[u, a, b]
                        S = frozenset(v for v in row[u] if (I[v][1] == 8) == bool(m >> u & 1))
                        roles.append((c, f, V[z][u], S))
                    if all(t[-1] for t in roles):
                        n = choices.setdefault(tuple(roles), len(choices))
                        Z.add((n, m, i))
            cases[key, W] = tuple(Z)
    report("quartets", len(cases), len(choices), len(groups), sum(map(len, groups.values())))
    return groups, tuple(choices), cases


def supports(groups):
    result = {}
    for c, bucket in groups.items():
        a, dist = c
        D = a[2]
        pool = defaultdict(Counter)
        owners = []
        for F, id in bucket.items():
            for rows in F:
                k = 1 << len(owners)
                owners.append(id)
                for x in rows:
                    pool[x[2]][x] |= k

        @lru_cache(None)
        def compatible(x, t, sh, h):
            output = [0] * len(h)
            for (p, r, _, e), mask in pool[sh].items():
                if x & ~r or p & ~t:
                    continue
                yes = relation(D, x, p)
                if not yes:
                    continue
                send, recv = yes
                if any(z & ~w for z, w in zip(send, h)) or any(z & ~w for z, w in zip(recv, e)):
                    continue
                for j, q in enumerate(send):
                    if q:
                        output[j] |= mask
            return tuple(output)

        for F, id in bucket.items():
            accept = reduce(
                and_,
                (reduce(or_, t, 0) for t in zip(*(compatible(*w) for w in F[0]))),
                0 if not F[0] else -1,
            )
            result[c, id] = frozenset(owners[j] for j in bits(accept))
        compatible.cache_clear()
    require(
        all(f in result[c, j] for (c, f), s in result.items() for j in s),
        "asymmetric rooted supports",
    )
    report("types", len(result), sum(map(len, result.values())))
    return result


def verify4(X, V, I):
    """For a local triple, test support on all six edges of a four-clique."""
    groups, rows, cases = prepare4(X, V, I)
    A = supports(groups)

    @lru_cache(None)
    def back(c):
        out = defaultdict(Counter)
        for i, row in enumerate(rows):
            key, f, k, S = row[c]
            for j in S:
                out[key, j][k, f] |= 1 << i
        return out

    @lru_cache(None)
    def agree(a, c):
        q, f, k, s = a
        out = Counter()
        for (j, h), m in back(c)[q, k].items():
            if j in s and h in A[q, f]:
                out[j] |= m
        return dict(out)

    @lru_cache(None)
    def allagree(a, c):
        return reduce(or_, agree(a, c).values(), 0)

    @lru_cache(180000)
    def join(l, r):
        while l:
            b = l & -l
            l ^= b
            if allagree(rows[b.bit_length() - 1][2], 2) & r:
                return True
        return False

    @lru_cache(200000)
    def link(l, m, r):
        if not m or not r:
            return False
        while l:
            b = l & -l
            l ^= b
            p = rows[b.bit_length() - 1]
            a = allagree(p[1], 1) & m
            if not a:
                continue
            u = allagree(p[2], 1) & r
            if u and join(a, u):
                return True
        return False

    @lru_cache(None)
    def valid(t):
        first, second, third = rows[t]
        m = allagree(second, 0)
        r = allagree(third, 0)
        return frozenset(j for j, l in agree(first, 0).items() if link(l, m, r))

    y = defaultdict(dict)
    for (q, W), roles in cases.items():
        ok = defaultdict(Counter)
        by = defaultdict(set)
        for n, m, i in roles:
            z = valid(n)
            if z:
                ok[m][i] = 1
                by[m, i].update(z)
        accepted = set(m for m, t in ok.items() if len(t) == 3)
        scores = {j: frozenset(k for m in accepted for k in by[m, j]) for j in W}
        y[q][W] = (accepted, scores)
    report("complete", join.cache_info(), link.cache_info())
    good = {}
    for key, (row, Y, M) in X.items():
        T = list(row)
        for tri, (ok, sets) in y[key].items():
            label = sum(1 << j for j in tri)
            M = tuple(w for w in M if w & label in ok)
            if not M:
                break
            for i, u in sets.items():
                T[i] &= u
        if M and all(T):
            good[key] = tuple(T), Y, M
    report("totals", len(good), len(set(k[0] for k in good)), sum(len(v[2]) for v in good.values()))
    return good


def advance(X, V, I, O, P, D, catalogue, omit=False):
    rowtest = engine(I, catalogue, exact=True)
    valid = {}
    for key, (row, Y, M) in X.items():
        z, B = key
        if z not in V:
            continue
        row = tuple(a & b for a, b in zip(row, O[z]))
        if not all(row):
            continue
        if not omit:
            A = {w & 0xFFFFFFFF: w >> 32 for w in D[z]}
            try:
                moves = tuple(P[z].index(q) for q in B)
            except ValueError:
                continue
            Y = tuple(
                (w & 0xFFFFFFFF) | ((w >> 32 & relabel(A[w & 0xFFFFFFFF], moves)) << 32)
                for w in Y
                if w & 0xFFFFFFFF in A
            )
            if not Y or reduce(or_, (a >> 32 for a in Y)) + 1 != 1 << len(B):
                continue
        if not omit:
            m, u, y, act = rowtest(z, B, Y, V[z], row, M)
            if m:
                valid[key] = (u, y, m)
        else:
            valid[key] = (row, Y, M)
    return valid


def compact(data, X):
    """Take unions at one link to feed back to the general filters."""
    V, I, O, P, D = data
    Y = defaultdict(Counter)
    W = {}
    for (z, B), (row, words, M) in X.items():
        idx = tuple(P[z].index(q) for q in B)
        for t in words:
            Y[z][t & 0xFFFFFFFF] |= sum(1 << idx[j] for j in bits(t >> 32))
        W[z, B] = row
    T = D.copy()
    for z, col in Y.items():
        T[z] = tuple((a << 32) | k for k, a in sorted(col.items()))
    return merge((V, I, O, P, T), W)


def pair_rounds(data, X):
    V, I, *_ = data
    for _ in range(5):
        X = joint(X, V, I)
    require((len(X), len({z for z, b in X})) == (1526, 174), "critical pairs")
    return X


def quartet_rounds(data, X):
    V, I, *_ = data
    for _ in range(2):
        X = verify4(X, V, I)
    require((len(X), len({z for z, b in X})) == (819, 44), "quartets")
    return X


def propagate(data, X, catalogue, quartets=False):
    for j in range(5):
        V, I, *_ = data
        for _ in range(4):
            new = joint(X, V, I)
            if new == X:
                break
            X = new
        X = advance(X, *data, catalogue)
        if quartets and X:
            X = verify4(X, V, I)
        data = improve(*compact(data, X))
        X = advance(X, *data, catalogue, omit=True)
        report("Joint round", int(quartets), j + 1, describe(data[0]), len(X))
    if not quartets:
        require((len(X), len({z for z, b in X})) == (1037, 126), "joint pairs")
    else:
        require(not X and describe(data[0]) == (2505, 574, 0, 120), "elimination of four-cliques")
    return data, X


def eliminate(data, X, catalogue):
    X = pair_rounds(data, X)
    data, X = propagate(data, X, catalogue)
    X = quartet_rounds(data, X)
    data, X = propagate(data, X, catalogue, quartets=True)
    return data[0]
