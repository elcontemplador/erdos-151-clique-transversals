"""Boundary-colouring tests for links in a four-clique-free obstruction.
The variables in a boundary are colours of ordinary graph edges.
"""

from functools import lru_cache, reduce
from itertools import permutations, product
from operator import or_
from census import bits, edges, induced, projection, root, size, tables, require

W = (224, 208, 168, 84, 42, 21, 11, 7)
X = (448, 416, 336, 304, 140, 74, 37, 19, 15)


def relabel(x, order):
    return sum(1 << order[i] for i in bits(x))


@lru_cache(None)
def fail(A):
    return tables(size(A))[0] ^ projection(A, 0)[0]


@lru_cache(14000)
def layout(n, pos):
    # First clear the coordinates in pos. Moving by offset[y] fills in y.
    full, red = tables(n)
    zero = full ^ reduce(or_, (red[i] for i in pos), 0)
    offset = tuple(relabel(x, pos) for x in range(1 << len(pos)))
    return zero, offset


def indices(A, i):
    return tuple(k for k, e in enumerate(edges(A)) if e >> i & 1)


def groups(A, i):
    zero, offset = layout(size(A), indices(A, i))
    return zero, offset, fail(A) & zero


@lru_cache(None)
def kind(A, i):
    if A[i].bit_count() != 3:
        return 0
    z, o, ignore = groups(A, i)
    once = twice = thrice = 0
    for u in o:
        layer = (fail(A) >> u) & z & ~ignore
        thrice |= twice & layer
        twice |= once & layer
        once |= layer
    if thrice:
        return 1
    if twice:
        return 2
    return 3 if once else 4


@lru_cache(None)
def singleton(A, i):
    P = root(A, i)
    once = twice = 0
    for u in P:
        twice |= once & u
        once |= u
    return bool(once & ~twice & ~P[0] & ~P[-1])


@lru_cache(None)
def selections(g, p):
    rows = projection(g, p)
    return frozenset(
        tuple(j for j, r in enumerate(rows) if r >> k & 1) for k in range(1 << size(g))
    ) - {()}


@lru_cache(None)
def patterns(A, i, j):
    # The first block corresponds to the other neighbours of i, then those of j.
    u = tuple(bits(A[i] ^ (1 << j)))
    v = tuple(bits(A[j] ^ (1 << i)))
    extra = tuple(bits(((1 << len(A)) - 1) ^ A[i] ^ A[j]))
    k = len(u) + len(v)
    require(k + len(extra) == len(A) - 2, "adjacent roots")
    G = induced(A, u + v + extra)
    basic = selections(G, k)
    out = set()
    for a, b in product(permutations(range(len(u))), permutations(range(len(u), k))):
        move = tuple(relabel(x, a + b) for x in range(1 << k))
        out.update(tuple(sorted(move[j] for j in t)) for t in basic)
    return frozenset(out)


@lru_cache(None)
def atomic(p, q, only_W):
    return frozenset().union(
        *(
            patterns(A, i, j)
            for A in ((W,) if only_W else small_links())
            for i, k in enumerate(A)
            if k.bit_count() == p
            for j in bits(k)
            if A[j].bit_count() == q
        )
    )


@lru_cache(None)
def small_links():
    # In fact generate at n=8 directly, without running the higher orders.
    from census import grow, representative, robust

    seq = {(0,)}
    for n in range(2, 9):
        seq = {representative(H) for G in seq for H in grow(G, max(0, n - 6), n * n // 4)}
    out = tuple(sorted(A for A in seq if robust(A)))
    require(len(out) == 7 and W in out, "order-eight links")
    return out


@lru_cache(None)
def four_patterns():
    # Project both shores and every other attainable choice. Keep only
    # projections admitting a nonempty opposite blocked family.
    out = set()
    for A in small_links():
        for i, k in enumerate(A):
            if k.bit_count() != 4:
                continue
            u = tuple(bits(k))
            rest = tuple(bits(((1 << len(A)) - 1) ^ k ^ (1 << i)))
            G = induced(A, u + rest)
            for x in selections(G, 4):
                if not any(all((v & y) and (v | y) != 15 for v in x) for y in range(1, 15)):
                    continue
                for order in permutations(range(4)):
                    out.add(sum(1 << relabel(t, order) for t in x))
    return tuple(sorted(out))


def shrink(values):
    # Keep a family if at least one of its points is not covered by smaller
    # families contained in it. The operation preserves every membership test.
    out = []
    for f in sorted(values, key=int.bit_count):
        union = 0
        for g in out:
            if not (g & ~f):
                union |= g
            if union == f:
                break
        else:
            out.append(f)
    return tuple(out)


@lru_cache(None)
def join(p, q, r, left, right):
    # Two adjacent leaves. p and q count pages with the removed centre.
    # r counts pages of the edge between the leaves, including the centre.
    a = atomic(p, r, left)
    b = atomic(q, r, right)
    if not a or not b:
        return ()
    matrix = []
    top = (1 << (r - 1)) - 1
    for ix in range(1 << (p + r - 2)):
        xi = ix >> (p - 1)
        row = []
        for iy in range(1 << (q + r - 2)):
            yi = iy >> (q - 1)
            t = (ix % (1 << (p - 1))) + ((iy % (1 << (q - 1))) << (p - 1))
            z = 0
            if (xi | yi) == top:
                z |= 1 << t
            if (xi & yi) == 0:
                z |= 1 << (t + (1 << (p + q - 2)))
            row.append(z)
        matrix.append(row)
    result = set()
    for i in a:
        cols = tuple(reduce(or_, z) for z in zip(*(matrix[u] for u in i)))
        for j in b:
            mask = 0
            for v in j:
                mask |= cols[v]
            if mask:
                result.add(mask)
    return shrink(result)


@lru_cache(None)
def joined(p, q, left, right):
    return shrink(set().union(*(join(p, q, r, left, right) for r in (2, 3, 4))))


def retain(A, states, pos, choices, ignore=0):
    z, o = layout(size(A), pos)
    at = tuple((states >> k) & z for k in o)
    keep = [a & ignore for a in at]
    for family in choices:
        req = tuple(bits(family))
        active = at[req[0]]
        for k in req[1:]:
            active &= at[k]
            if not active:
                break
        if active:
            for k in req:
                keep[k] |= active
    return sum(t << k for k, t in zip(o, keep))


def live(A, states):
    if not states:
        return False
    for i in range(len(A)):
        z, o, ignore = groups(A, i)
        if not any((states >> k) & z & ~ignore for k in o[1:-1]):
            return False
    return True


def filter_single(A, states, i):
    z, o, ignore = groups(A, i)
    once = twice = 0
    for k in o:
        layer = (states >> k) & z
        twice |= once & layer
        once |= layer
    return states & sum((twice | ignore) << k for k in o)


@lru_cache(25000)
def check(A, low=0, wagner=0, no_single=0, hard=0, pairs=True):
    # low records neighbours forced to have degree 8. wagner is the subset
    # restricted to W. no_single records opposite links without a singleton.
    # hard requires at least two distinct projected patterns on three pages.
    todo = []
    E = edges(A)
    for i in bits(low | hard):
        p = A[i].bit_count()
        if low >> i & 1 and p > 4:
            return False
        if p == 4 and low >> i & 1:
            todo.append((indices(A, i), four_patterns(), groups(A, i)[2]))
        if (hard | wagner) >> i & 1:
            require(p == 3, "three-page filter")
            no_single |= 1 << i
        if not pairs or not (low >> i & 1):
            continue
        for j in bits(A[i] & low):
            if i >= j:
                continue
            q = A[j].bit_count()
            if p + q > 6:
                continue
            pos = tuple(
                k
                for a, b in ((i, j), (j, i))
                for k, e in enumerate(E)
                if e >> a & 1 and not e >> b & 1
            ) + (E.index((1 << i) | (1 << j)),)
            joint = joined(p, q, bool(wagner >> i & 1), bool(wagner >> j & 1))
            todo.append((pos, joint, 0))
    M = fail(A)
    while M:
        prev = M
        for pos, choices, ignore in todo:
            M = retain(A, M, pos, choices, ignore)
            if not M:
                return False
        for i in bits(no_single):
            M = filter_single(A, M, i)
        if M == prev:
            return live(A, M)
    return False


def subsets(mask):
    s = mask
    while True:
        yield s
        if not s:
            break
        s = (s - 1) & mask


@lru_cache(None)
def clauses(A, low):
    w = sum(1 << i for i in bits(low) if A[i].bit_count() == 3)
    p = sum(1 << i for i, r in enumerate(A) if r.bit_count() == 4)
    out = []
    for m in sorted(subsets(w | p), key=int.bit_count):
        if any((m & k) == k for k in out):
            continue
        if not check(A, low, m & w, m & p):
            out.append(m)
    return tuple(out)
