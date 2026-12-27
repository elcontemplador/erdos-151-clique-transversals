"""Critical demands and consistency at the third vertex of a triangle.

An entry of the form (z, i) describes the position i of the centre z.
A rooted projection records the two page graphs, the particular demand,
the boundary colour on the pages and three masks X, Y, R. The last mask
contains the projections still permitted as critical for that demand.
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
    fails,
)
from reserves import mutual
from boundary import page_maps, rootmask


@lru_cache(None)
def fast_table(mask):
    if not mask:
        return (0,)
    r = fast_table(mask >> 1)
    if mask & 1:
        return tuple(v for a in r for v in (2 * a, 2 * a + 1))
    return tuple(v for a in r for v in (a, a))


@lru_cache(None)
def compress(mask):
    low = fast_table(mask & 1023)
    r = tuple(j << ((mask & 1023).bit_count()) for j in fast_table(mask >> 10))
    return low * (1024 // len(low)), r * (max(1, 1024 // len(r)))


def fast_cell(A, i):
    # Extract the bits for a spoke colour with two lookups.
    require(sum(map(int.bit_count, A)) <= 40, "at most twenty boundary edges")
    return compress(rootmask(A, i))


@lru_cache(12000)
def perm(a, l, d, shade):
    return tuple(
        ((other, induced(l, p), tr[d], relabel(shade, mo)), tr)
        for (other, tr, mo), p in zip(page_maps(a), permutations(range(len(a))))
    )


def rem(t, tr):
    return sum(1 << tr[j] for j in bits(t))


@lru_cache(130000)
def normal(a, l, d, shade, x, t, r):
    u = perm(a, l, d, shade)
    h = min(k for k, tr in u)
    return (h, *min((rem(x, tr), rem(t, tr), rem(r, tr)) for k, tr in u if k == h))


def abstract(z, B, Y):
    s, L, A = z
    g = tensor(A, B, Y)
    out = []
    for i, k in enumerate(A):
        U = tuple(bits(k))
        a, l = induced(A, U), induced(L, U)
        qmap = {j: relabel(q, U) for j, q in enumerate(B) if q >> i & 1}
        # For each critical demand merge all possible values of y in
        # groups having exactly the same x,t,shade at this root.
        active = sum(1 << j for j in qmap)
        masks = Counter()
        low, hi = fast_cell(A, i)
        for word, (x, t, shade) in zip(Y, g[i].tolist()):
            if c := (word >> 32) & active:
                y = 1 << (low[word & 1023] | hi[(word & 0xFFFFFFFF) >> 10])
                for j in bits(c):
                    masks[j, x, t, shade] |= y
        rows = defaultdict(set)
        for (j, x, t, shade), r in masks.items():
            rows[j].add(normal(a, l, qmap[j], shade, x, t, r))
        out.append({j: tuple(r) for j, r in rows.items()})
    return tuple(out)


@lru_cache(200000)
def moves(h, x, t, r):
    a, l, d, shade = h
    return tuple(
        set((rem(x, tr), rem(t, tr), rem(r, tr)) for k, tr in perm(a, l, d, shade) if k == h)
    )


@lru_cache(None)
def union(mask):
    return reduce(or_, bits(mask), 0)


def cross(V, I, O, P, D, F):
    labels = {}
    entry = {}
    for z, col in V.items():
        fields = []
        for i, k in enumerate(col):
            a = labels.setdefault((k, O[z][i]), len(labels))
            fields.append((a, F[z][i]))
        entry[z] = fields
    tags = tuple(labels)
    report("tags", len(tags))
    reverse = defaultdict(Counter)
    for i, (k, e) in enumerate(tags):
        for j in e:
            reverse[j][k] |= 1 << i
    report("tables", sum(len(v) for v in reverse.values()))
    accept = tuple(reduce(or_, (reverse[k].get(j, 0) for j in e), 0) for k, e in tags)
    compat = defaultdict(Counter)
    for z, fields in entry.items():
        for i, (lab, opts) in enumerate(fields):
            for j, features in opts.items():
                for h, x, t, r in features:
                    compat[h][x, t, r] |= 1 << lab
    buckets = {}
    for h, data in compat.items():
        pot = Counter()
        for (x, t, r), ref in data.items():
            for a, b, c in moves(h, x, t, r):
                pot[a, b, union(c)] |= ref
        buckets[h] = tuple((a, b, c, lab) for (a, b, c), lab in pot.items())
    report(
        "classes", len(buckets), sum(map(len, buckets.values())), max(map(len, buckets.values()))
    )

    @lru_cache(500000)
    def lookup(h, x, t, r):
        b = union(r)
        return reduce(
            or_, (lab for a, y, v, lab in buckets[h] if not a & ~t and not x & ~y and b & v), 0
        )

    @lru_cache(200000)
    def pset(r):
        return frozenset(tags[j][0] for j in bits(r))

    live = {}
    Z = {}
    C = {}
    failures = {}
    for z, fields in entry.items():
        B = P[z]
        M = (1 << len(B)) - 1
        L = []
        for i, (lab, opts) in enumerate(fields):
            use = 0
            for j, q in enumerate(B):
                if not q >> i & 1:
                    continue
                match = accept[lab] & reduce(or_, (lookup(*feat) for feat in opts.get(j, ())), 0)
                if match:
                    use |= match
                else:
                    M &= ~(1 << j)
            if not use:
                break
            L.append(pset(use))
        if len(L) != len(fields):
            continue
        Y = D[z]
        while M != (1 << len(B)) - 1:
            Q = tuple(B[j] for j in bits(M))
            if reduce(or_, Q, 0) != (1 << len(fields)) - 1:
                break
            A = z[2]
            key = A, Q
            if key not in failures:
                failures[key] = {y & 0xFFFFFFFF: y >> 32 for y in fails(A, Q)}
            W = failures[key]
            Y = tuple(
                (s & 0xFFFFFFFF) | ((relabel(s >> 32, tuple(bits(M))) & W[s & 0xFFFFFFFF]) << 32)
                for s in Y
                if (s & 0xFFFFFFFF) in W
            )
            B = Q
            M = reduce(or_, (s >> 32 for s in Y), 0)
        else:
            live[z] = tuple(L)
            Z[z] = B
            C[z] = Y
    report(
        "critical",
        describe(live),
        sum(sum(map(len, t)) for t in live.values()),
        sum(P[z] != Z[z] for z in live),
        lookup.cache_info(),
    )
    return live, Z, C


def closure(data):
    V, I, O, P, D = data
    rows = {z: abstract(z, P[z], D[z]) for z in V}
    for it in range(5):
        live, B, Y = cross(V, I, O, P, D, rows)
        v, i, o = mutual(V, I, live)
        b = {z: B[z] for z in v}
        d = {z: Y[z] for z in v}
        report("Critical round", it + 1, describe(v), sum(map(len, d.values())))
        if (P, O, D) == (b, o, d):
            break
        rows = {
            z: (rows[z] if P[z] == b[z] and D[z] == d[z] else abstract(z, b[z], d[z])) for z in v
        }
        V, I, O, P, D = v, i, o, b, d
    require(len(V) == 3798 and describe(V)[-1] == 597, "critical tests")
    return V, I, O, P, D


class Relation:
    def __init__(self, V, I, O, P):
        simple = {}
        ext = {}
        index = {}
        contact = defaultdict(lambda: defaultdict(set))
        self.I = I
        self.V = V
        self.O = O
        self.P = P
        for z, col in V.items():
            s, L, A = z
            rows = tuple(simple.setdefault((k, c), len(simple)) for k, c in zip(col, O[z]))
            extv = []
            for i, k in enumerate(rows):
                G = tuple(bits(A[i]))
                a, l = induced(A, G), induced(L, G)
                pg = tuple(rows[j] for j in G)
                for j in G:
                    c = (A[i] & A[j]).bit_count()
                    contact[c][k].add(rows[j])
                D = tuple(sorted(relabel(q, G) for q in P[z] if q >> i & 1))
                tag = (k, pg, a, l, D)
                extv.append(ext.setdefault(tag, len(ext)))
            index[z] = tuple(extv)
        tags = tuple(simple)
        self.tags = tags
        self.E = tuple(ext)
        self.index = index
        rev = defaultdict(Counter)
        for i, (k, e) in enumerate(tags):
            for j in e:
                rev[j][k] |= 1 << i
        self.N = tuple(reduce(or_, (rev[k].get(j, 0) for j in e), 0) for k, e in tags)
        report("basis", len(tags), len(ext), len(set(self.N)), sum(x.bit_count() for x in self.N))
        # Two page labels must be seen together in the link of the shared vertex.
        # Record the exact number of extensions of this triangle in F.
        self.reach = {}
        for c, edges in contact.items():
            d = tuple(reduce(or_, (self.N[j] for j in edges[i]), 0) for i in range(len(tags)))
            distinct = dict.fromkeys(self.N)
            for x in distinct:
                distinct[x] = reduce(or_, (d[j] for j in bits(x)), 0)
            self.reach[c] = tuple(distinct[r] for r in self.N)
            report("reach", c, len(set(self.reach[c])), sum(r.bit_count() for r in self.reach[c]))

    def candidates(self):
        # Store only one order at the opposite end. Test all orders at this end.
        ends = Counter()
        families = Counter()
        part = [Counter() for _ in range(6)]
        demand = Counter()
        for i, (k, p, a, l, D) in enumerate(self.E):
            ends[k] |= 1 << i
            families[a, l] |= 1 << i
            for j, u in enumerate(p):
                part[j][u] |= 1 << i
            for q in D:
                demand[q] |= 1 << i

        @lru_cache(None)
        def spread(x, f):
            group = ends if f == -1 else part[f]
            return reduce(or_, (group.get(j, 0) for j in bits(x)), 0)

        @lru_cache(None)
        def arrangements(a, l, D):
            out = []
            for permu in permutations(range(len(a))):
                fam = families.get((induced(a, permu), induced(l, permu)), 0)
                if not fam:
                    continue
                allowed = reduce(or_, (demand[relabel(q, permu)] for q in D), 0)
                if fam & allowed:
                    out.append((permu, fam & allowed))
            return tuple(out)

        result = []
        for i, (k, p, a, l, D) in enumerate(self.E):
            rs = tuple(self.reach[g.bit_count()][j] for j, g in zip(p, a))
            target = spread(self.N[k], -1)
            possible = 0
            for order, m in arrangements(a, l, D):
                t = m & target
                for j, x in enumerate(order):
                    if not t:
                        break
                    t &= spread(rs[x], j)
                possible |= t
                if possible == target:
                    break
            result.append(possible)
        report(
            "final",
            len(result),
            len(set(result)),
            sum(t.bit_count() for t in result),
            sum(not t for t in result),
            spread.cache_info(),
        )
        return tuple(result)

    def keep(self, entry):
        @lru_cache(None)
        def simple(m):
            return frozenset(self.tags[self.E[j][0]][0] for j in bits(m))

        return {
            z: tuple(simple(entry[i]) for i in col)
            for z, col in self.index.items()
            if all(entry[i] for i in col)
        }


def third(data):
    V, I, O, P, D = data
    R = Relation(V, I, O, P)
    E = R.candidates()
    require(len(E) == 21187 and sum(t.bit_count() for t in E) == 3618837, "triangle support")
    W = R.keep(E)
    v, i, o = mutual(V, I, W)
    P = {z: P[z] for z in v}
    D = {z: D[z] for z in v}
    counts = len(v), sum(sum(map(len, t)) for t in o.values()), sum(map(len, D.values()))
    report("Third vertex", counts)
    require(counts == (3645, 889449, 264232), "after third vertex")
    return v, i, o, P, D
