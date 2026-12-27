"""Exact local demand lists at centres belonging to a four-clique of F.

See COLOUR. First compute a table of compatible pairs of rooted lists.
For each pair one permutation must support ALL shared demands.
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
    permutations,
    tensor,
    fam,
    has_triangle,
    edges,
)
from reserves import mutual
from boundary import page_maps
from critical import rem
from degrees import recompute
from adjacent import improve


def enumerate_lists(P, D):
    candidates = {}
    for z, b in P.items():
        s, L, A = z
        if not has_triangle(A):
            continue
        d = dict(fam(A, b, D[z]))
        if d:
            candidates[z] = d
    counts = (
        len(candidates),
        sum(map(len, candidates.values())),
        sum(len(y) for d in candidates.values() for y in d.values()),
    )
    report("Links, exact lists and boundaries", counts)
    require(counts == (1048, 15932, 5292551), "exact lists")
    return candidates


@lru_cache(None)
def incidence(A, L, i, qs):
    G = tuple(bits(A[i]))
    a, l = induced(A, G), induced(L, G)
    S = tuple(sorted(relabel(q, G) for q in qs))
    return a, l, S


@lru_cache(None)
def psig(key):
    a, l, S = key
    return tuple(
        ((other, induced(l, p), tuple(sorted(tr[t] for t in S))), tr, mo)
        for (other, tr, mo), p in zip(page_maps(a), permutations(range(len(a))))
    )


@lru_cache(None)
def stamp(key):
    return min(d for d, tr, mo in psig(key))


def records(V, I, O, P, D, compact, M):
    points = {}
    for z, b in compact.items():
        s, L, A = z
        K = tuple(i for i, k in enumerate(A) if any(k & A[j] for j in bits(k)))
        for Q, Y in b.items():
            strict = reduce(or_, (q for q in Q if q.bit_count() == 3), 0)
            X = tuple(m for m in M[z] if not m & strict)
            if not X:
                continue
            bits8 = reduce(or_, X, 0)
            forced = reduce(lambda a, b: a & b, X)
            roles = []
            for i in K:
                single = tuple(q for q in Q if q >> i & 1)
                sig = incidence(A, L, i, single)
                S = O[z][i]
                S = frozenset(
                    j for j in S if (bits8 >> i & 1 if I[j][1] == 8 else 1 - (forced >> i & 1))
                )
                roles.append((i, sig, V[z][i], S))
            points[z, Q] = tuple(roles)
    return points


def fix1(points, M):
    """Check the two page graphs and all shared demands before using colours."""
    while True:
        reverse = defaultdict(set)
        for k, r in points.items():
            for i, sig, j, W in r:
                a = stamp(sig)
                for w0 in W:
                    reverse[a, w0].add(j)
        nxt = {}
        for k, r in points.items():
            t = tuple((i, sig, j, S & reverse[stamp(sig), j]) for i, sig, j, S in r)
            if all(S for i, sig, j, S in t):
                nxt[k] = t
        report(
            "mutual tuples",
            len(nxt),
            len(set(k[0] for k in nxt)),
            sum(len(M[z][Q]) for z, Q in nxt),
            sum(any(q.bit_count() == 3 for q in Q) for z, Q in nxt),
        )
        if nxt == points:
            return nxt
        points = nxt


def blocks(points, C0):
    chunks = {}
    H = Counter()
    for n, ((z, Q), roles) in enumerate(points.items()):
        s, L, A = z
        Y = C0[z][Q]
        g = tensor(A, Q, Y)
        rows = []
        for i, sig, j, S in roles:
            a = set(map(tuple, g[i].tolist()))
            v = tuple((x, t, sh) for x, t, sh in a if x)
            if not v:
                break
            rows.append(v)
        if len(rows) == len(roles):
            chunks[z, Q] = tuple(rows)
            H["total"] += sum(map(len, rows))
            H["y"] += len(Y)
            H["sets"] += 1
        if n % 2500 == 2499:
            report(n + 1, H["total"], H["y"])
    report("summary", H)
    require(
        (len(chunks), sum(map(len, chunks.values())), H["total"]) == (15566, 48678, 1025469),
        "rooted families",
    )
    return chunks


@lru_cache(None)
def norm1(key):
    s = stamp(key)
    return next((tr, mo) for k, tr, mo in psig(key) if k == s)


@lru_cache(120000)
def canonical(sig, F):
    tr, mo = norm1(sig)
    return stamp(sig), tuple(sorted((rem(x, tr), rem(t, tr), relabel(sh, mo)) for x, t, sh in F))


def build(points, chunks):
    tags = {}
    parts = {}
    index = {}
    for k, data in chunks.items():
        local = []
        for (i, sig, j, S), F in zip(points[k], data):
            s, t = canonical(sig, F)
            num = parts.setdefault((s, t), len(parts))
            local.append(tags.setdefault((j, S, num), len(tags)))
        index[k] = tuple(local)
    report("extended", len(tags), len(parts))
    T = list(tags)
    doc = list(parts)

    require((len(T), len(doc), len(index)) == (20863, 15599, 15566), "root signatures")
    return T, doc, index


@lru_cache(None)
def syms(a):
    return tuple((tr, mo) for b, tr, mo in psig(a) if a == b)


@lru_cache(120000)
def move(sig, k, v):
    x, t, sh = v
    tr, mo = syms(sig)[k]
    return rem(x, tr), rem(t, tr), relabel(sh, mo)


@lru_cache(200000)
def active(a, sh, x, u):
    """For which shared demand can we miss just that one among them?"""
    demands = a[2]
    already = {e for j, e in enumerate(edges(a[0])) if sh >> j & 1}
    flags = 0
    for p in bits(x):
        for r in bits(u):
            if not p & r:
                continue
            y = p | r
            m = sum(1 << j for j, q in enumerate(demands) if not q & y and q not in already)
            if m and m & (m - 1) == 0:
                flags |= m
    return flags


def column_table(cc):
    inverted = defaultdict(Counter)
    for k, (a, F) in enumerate(cc):
        for v in F:
            inverted[a][v] |= 1 << k

    @lru_cache(None)
    def table(a, v):
        x, t, shade = v
        cols = [0] * len(a[2])
        for (u, r, h), mask in inverted[a].items():
            if h != shade or x & ~r or u & ~t:
                continue
            paid = active(a, h, x, u)
            for q in bits(paid):
                cols[q] |= mask
        return tuple(cols)

    result = []
    for i, (a, F) in enumerate(cc):
        cell = []
        for k in range(len(syms(a))):
            refs = [table(a, move(a, k, v)) for v in F]
            need = -1
            for v in zip(*refs):
                need &= reduce(or_, v, 0)
            cell.append(need)
        result.append(tuple(cell))
    report("recolour", table.cache_info(), len(cc), sum(not any(t) for t in result))
    return result


def dual(T, C, index, values, points, I, M):
    reverse = defaultdict(Counter)
    for i, (k, e, f) in enumerate(T):
        for j in e:
            reverse[j][k] |= 1 << f
    pool = []

    for i, (k, e, f) in enumerate(T):
        opposed = reduce(or_, (reverse[k].get(j, 0) for j in e), 0)
        pool.append(reduce(or_, values[f], 0) & opposed)

    report("base", len(T), sum(not v for v in pool), sum(t.bit_count() for t in pool))
    alive = index
    while True:
        reverse = defaultdict(Counter)
        present = set(t for key in alive for t in alive[key])
        for i in present:
            k, e, f = T[i]
            for j in e:
                reverse[j][k] |= 1 << f
        wishes = {}
        for i in present:
            k, e, f = T[i]
            high = low = 0
            for j in e:
                if pool[i] & reverse[k].get(j, 0):
                    if I[j][1] == 8:
                        low = 1
                    else:
                        high = 1
            wishes[i] = low * 2 + high
        keep = {}
        for key, R in alive.items():
            z, Q = key
            if not all(wishes[t] for t in R):
                continue
            required = sum(1 << i for (i, sig, j, W), t in zip(points[key], R) if wishes[t] == 2)
            forbidden = sum(1 << i for (i, sig, j, W), t in zip(points[key], R) if wishes[t] == 1)
            if not any((m & required) == required and not m & forbidden for m in M[z]):
                continue
            keep[key] = R
        report(
            "closed",
            len(keep),
            len(set(k[0] for k in keep)),
            sum(any(q.bit_count() == 3 for q in k[1]) for k in keep),
        )
        if keep.keys() == alive.keys():
            break
        alive = keep
    reciprocal = {}
    for i in present:
        k, e, f = T[i]
        reciprocal[i] = frozenset(j for j in e if pool[i] & reverse[k].get(j, 0))
    return keep, reciprocal


def match(data, M):
    V, I, O, P, D = data
    candidates = enumerate_lists(P, D)
    points = fix1(records(*data, candidates, M), candidates)
    chunks = blocks(points, candidates)
    T, C, index = build(points, chunks)
    values = column_table(C)
    alive, options = dual(T, C, index, values, points, I, M)
    counts = (len(alive), sum(any(q.bit_count() == 3 for q in Q) for z, Q in alive))
    require(counts == (9720, 489), "families with consistent page orders")
    return T, values, alive, options, points, M


def trim(data, table):
    V, I, O, P, D = data
    T, values, alive, options, points, M = table
    available = {}
    for (z, Q), labels in alive.items():
        if z not in V or not set(Q) <= set(P[z]):
            continue
        row = list(O[z])
        for u, tag in zip(points[z, Q], labels):
            row[u[0]] &= options[tag]
        if all(row):
            available[z, Q] = tuple(row)
    report("joint groups", len(available))
    cand = {}
    for key in available:
        z, Q = key
        rr = []
        for u, t in zip(points[key], alive[key]):
            i = u[0]
            rr.append((i, V[z][i], T[t][2], reduce(or_, values[T[t][2]], 0)))
        cand[key] = tuple(rr)
    before = {}
    while available != before:
        before = available
        reverse = defaultdict(Counter)
        for key, row in available.items():
            for i, k, a, f in cand[key]:
                for j in row[i]:
                    reverse[j][k] |= 1 << a
        new = {}

        @lru_cache(120000)
        def allowed(k, S, f):
            return frozenset(j for j in S if f & reverse[k].get(j, 0))

        @lru_cache(None)
        def flags(z, col):
            high = sum(1 << j for j, t in enumerate(col) if not any(I[h][1] == 8 for h in t))
            low = sum(1 << j for j, t in enumerate(col) if all(I[h][1] == 8 for h in t))
            return any(not m & high and (m & low) == low for m in M[z])

        for key, row0 in available.items():
            z, Q = key
            row = list(row0)
            for i, k, a, f in cand[key]:
                row[i] = allowed(k, row[i], f)
            if all(row) and flags(z, tuple(row)):
                new[key] = tuple(row)
        available = new
        report(
            "joint",
            len(available),
            len(set(k[0] for k in available)),
            sum(any(q.bit_count() == 3 for q in B) for z, B in available),
        )
    return available


def merge(data, allowed):
    V, I, O, P, D = data
    arms = defaultdict(list)
    for (z, B), row in allowed.items():
        arms[z].append((B, row))
    L = {}
    Y = {}
    Q = {}
    for z, col in O.items():
        if has_triangle(z[2]):
            if not arms[z]:
                continue
            R = arms[z]
            qs = set(q for B, row in R for q in B)
            valid = sum(1 << j for j, b in enumerate(P[z]) if b in qs)
            new = tuple(((t >> 32 & valid) << 32) | (t & 0xFFFFFFFF) for t in D[z])
            b, y = recompute(z[2], P[z], new)
            if not y:
                continue
            Q[z] = b
            Y[z] = y
            L[z] = tuple(frozenset().union(*vals) for vals in zip(*(row for B, row in R)))
        else:
            L[z] = col
            Y[z] = D[z]
            Q[z] = P[z]
    v, i, o = mutual(V, I, L)
    return v, i, o, {z: Q[z] for z in v}, {z: Y[z] for z in v}


def initial(data, M):
    table = match(data, M)
    d = improve(*data)
    require(len(d[0]) == 3068, "adjacent leaves")
    for it in range(5):
        allowed = trim(d, table)
        d = improve(*merge(d, allowed))
        report("Positive round", it + 1, describe(d[0]), len(allowed))
    V, I, O, P, D = d
    counts = len(V), describe(V)[2], len(allowed), sum(map(len, D.values()))
    require(counts == (2808, 303, 4423, 200414), "positive filters")
    require(all(q.bit_count() == 2 for b in P.values() for q in b), "positive four-clique")
    require(all(q.bit_count() == 2 for z, b in allowed for q in b), "surviving four-clique demand")
    return d, allowed
