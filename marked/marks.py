"""Pair reduction in a K5-free graph. Python 3.10+ and python-sat.

Run python3 -I -B marks.py from any directory. The sole project dependency
is the neighbouring threshold/links13.py. No inputs or precomputed tables.
"""

from pathlib import Path
import sys
from itertools import product, combinations, permutations
from functools import lru_cache
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "threshold"))
from links13 import representative, graphs, cliques, bits, complete, failed, maximal, root_blocks


def require(test, reason):
    if not test:
        raise ArithmeticError(reason)


def base(t):
    return {6: 1, 8: 4, 10: 5}[t]


def subs(m):
    s = m
    while True:
        yield s
        if not s:
            break
        s = (s - 1) & m


def cyc6(a):
    for v in range(len(a)):
        for w in bits(a[v]):
            for x in bits(a[w] & ~((1 << (v + 1)) - 1)):
                for y in bits(a[x] & ~(1 << w) & ~((1 << (v + 1)) - 1)):
                    for z in bits(a[y] & ~(1 << w | 1 << x) & ~((1 << (v + 1)) - 1)):
                        if a[z] & a[v] & ~(1 << w | 1 << x | 1 << y):
                            return True
    return False


def tests(L):
    """Cover, number of edges and endpoint mask for every induced marking."""
    n = len(L)
    size = 1 << n
    p = [0] * size
    e = [0] * size
    h = [0] * size
    for m in range(1, size):
        v = (m & -m).bit_length() - 1
        a = m & (m - 1)
        p[m] = min(1 + p[a], (L[v] & a).bit_count() + p[a & ~L[v]])
        e[m] = e[a] + (L[v] & a).bit_count()
        h[m] = h[a] | (L[v] & a) | ((1 << v) if L[v] & a else 0)
    return p, e, h


@lru_cache(None)
def nominal(t, c, a, b, p, r, z, E, cap):
    """The two-side size table in PAIR.md."""
    # r marked endpoints in C of marks contained in C.
    # z vertices V0 not seen by either centre, incident with marks.
    # E count of marks visible from neither centre.
    # retain d vertices in C, i in X and j in Y.
    goal = base(t) + p - c
    f = [0, 0, 1, 2, 4]
    for d in range(min(r, 5) + 1):
        for i in range(min(4, a) + 1):
            for j in range(min(4, b) + 1):
                k = d + i + j
                if k < goal:
                    continue
                if d >= 3:
                    if i + j:
                        continue
                    internal = d * d // 4
                else:
                    if max(d + i, d + j) > 4 or (d >= 2 and k >= 6):
                        continue
                    internal = f[d + i] + f[d + j] - (d == 2)
                    if d == 0:
                        if a >= 5 and i >= 4:
                            internal -= 1
                        if b >= 5 and j >= 4:
                            internal -= 1
                if internal > cap:
                    continue
                # can pay k-goal to kill extra marks
                left = max(0, E - k + goal)
                if not left:
                    return True
                if left == 1 and k + min(z, 2) <= 8 and internal + 1 <= cap and (d <= 1 or k <= 4):
                    # a cross edge plus common D>0 may make triangle!
                    if d == 0 or i * j == 0:
                        return True
    return False


@lru_cache(None)
def endpoint_graphs(n, cap, low):
    """Unlabelled K5-free graphs with at most cap edges, minimum degree >= low."""
    if n == 1:
        return {(0,)} if low == 0 and cap >= 0 else set()
    if n * low > 2 * cap:
        return set()
    result = set()
    for a in endpoint_graphs(n - 1, cap - low, max(0, low - 1)):
        degrees = tuple(m.bit_count() for m in a)
        room = cap - sum(degrees) // 2
        triangles = tuple(cliques(a, 4))
        # Attach a minimum-degree vertex. Deleting one loses at least
        # low edges and lowers every other degree by at most one.
        for d in range(low, min(room, min(degrees) + 1) + 1):
            required = sum(1 << i for i, t in enumerate(degrees) if t < d)
            left = d - required.bit_count()
            if left < 0:
                continue
            for extension in combinations(bits(((1 << (n - 1)) - 1) ^ required), left):
                m = required | sum(1 << i for i in extension)
                if any(m & t == t for t in triangles):
                    continue
                b = tuple(z | (((m >> i) & 1) << (n - 1)) for i, z in enumerate(a)) + (m,)
                result.add(representative(b))
    return result


def edge_mask(edges, q):
    return sum(1 << j for j, e in enumerate(edges) if e & q == e)


def endpoint_cliques(a):
    for k in (4, 3, 2):
        for q in cliques(a, k):
            if not any((g & q) == q for g in a):
                yield q


def can_colour(red, needs, trs):
    """Unselected edges are implicitly blue once every positive clause is met."""
    if any(t & red == t for t in trs):
        return False
    need = min((g for g in needs if not (red & g)), key=int.bit_count, default=0)
    if not need:
        return True
    return any(can_colour(red | 1 << j, needs, trs) for j in bits(need))


def endpoint(a):
    n = len(a)
    edges = list(cliques(a, 2))
    needs = tuple(edge_mask(edges, q) for q in endpoint_cliques(a))
    trs = tuple(edge_mask(edges, q) for q in cliques(a, 3))
    full = (1 << len(edges)) - 1

    def close(m):
        while True:
            live = 0
            for g in needs:
                if not (m & g):
                    live |= g
            w = m | (full ^ live)
            if w == m:
                return m
            m = w

    forced = 0
    for i, e in enumerate(edges):
        v, w = bits(e)
        if complete(a, a[v] & a[w]):
            forced |= 1 << i

    def branch(m, start):
        if any(t & m == t for t in trs):
            return 0
        closure = close(m)
        if closure.bit_count() > 7 or ((closure ^ m) & ((1 << start) - 1)):
            return 0
        cover = 0
        for i in bits(m):
            cover |= edges[i]
        rem = ((1 << n) - 1) ^ cover
        slots = 7 - m.bit_count()
        if rem.bit_count() > 2 * slots:
            return 0
        count = 0
        if closure == m and not rem:
            marks = tuple(
                sum((edges[i] ^ (1 << j)) for i in bits(m) if edges[i] >> j & 1) for j in range(n)
            )
            if cyc6(marks):
                return 0
            require(can_colour(m, needs, trs), ("endpoint obstruction", a, marks))
            count += 1
        if slots:
            for j in range(start, len(edges)):
                if not (m >> j & 1):
                    count += branch(m | 1 << j, j + 1)
        return count

    forced = close(forced)
    if forced.bit_count() > 7:
        return 0
    return branch(forced, 0)


def endpoint_test():
    for n in range(2, 9):
        candidates = endpoint_graphs(n, n * (n - 1) // 2, 1)
        ntest = sum(endpoint(a) for a in candidates)
        print("endpoints", n, len(candidates), ntest, flush=True)


def min_union():
    # The sole numerical exception to the lower bound 10 would have two
    # links of order eight, with five common vertices. Test them together.
    rows = {}
    total = 0
    for a in graphs(8, 28, 2):
        if not any(w.bit_count() == 5 for w in a):
            continue
        if any(complete(a, m) for m in a):
            continue
        fs = failed(a)
        if not fs:
            continue
        for j, m in enumerate(a):
            if m.bit_count() != 5:
                continue
            total += 1
            for key, forms in root_blocks(a, fs, j)[1]:
                for x, data in forms:
                    y = 0
                    for _, proj in data:
                        y |= proj
                    rows.setdefault(key, set()).add((x, y))
    for L in rows.values():
        for x, y in L:
            for u, v in L:
                require(x & v != x or u & y != u, "compatible degree-eight ends")
    require(total == 10 and rows, "count at common degree five")
    print("union test", total, len(rows), sum(map(len, rows.values())), flush=True)


def cover_extras(t, c, a, b, p, r, E, cap, L, x, y):
    # explicitly try covering some extra marks
    C = x & y
    X = x ^ C
    Y = y ^ C
    Z = ((1 << len(L)) - 1) ^ (x | y)
    G = [g for g in cliques(L, 2) if g & x != g and g & y != g and (r or not (g & C))]
    for take in subs(sum(1 << j for j in range(len(L)) if any(g >> j & 1 for g in G))):
        e = [g for g in G if not (g & take)]
        cost = take.bit_count()
        if cost > E:
            continue
        if not e and nominal(t, c, a, b, p + cost, r, 0, 0, cap):
            return True
        if len(e) == 1:
            v = (e[0] & Z).bit_count()
            if nominal(t, c, a, b, p + cost, r, v, 1, cap):
                return True
        # With D empty, any surviving matching is handled by dropping
        # some of its endpoints on the exclusive sides.
        h = 0
        for g in e:
            h |= g
        if len(e) * 2 != h.bit_count():
            continue
        k = base(t) + p - c + cost
        if k <= 0:
            return True
        for i in range(min(a, k, 4) + 1):
            j = k - i
            if j > min(b, 4):
                continue
            f = [0, 0, 1, 2, 4]
            # Can avoid edges for free with unused spots.
            drop1 = a - i
            drop2 = b - j
            A = sum(bool(g & X) and bool(g & Z) for g in e)
            B = sum(bool(g & Y) and bool(g & Z) for g in e)
            W = sum(bool(g & X) and bool(g & Y) for g in e)
            for u in range(min(A, drop1) + 1):
                for v in range(min(B, drop2) + 1):
                    w = min(W, drop1 - u + drop2 - v)
                    if len(e) - u - v - w + f[i] + f[j] > cap:
                        continue
                    if k + (h & Z).bit_count() - u - v > 8:
                        continue
                    if W - w <= 1 or k <= 5:
                        return True
    return False


def enumerate_profiles(t, m0, cap):
    """Omit profiles covered by the numerical rules and keep all other placements."""
    retained = set()
    tested = sent = 0
    for n in range(2, 9):
        full = (1 << n) - 1
        for L in sorted(graphs(n, m0, 1)):
            if any(cliques(L, 3)) or cyc6(L):
                continue
            pp, ee, hh = tests(L)
            for x in range(full + 1):
                px = pp[x]
                if px < 9 - t:
                    continue
                for y in range(x + 1):
                    py = pp[y]
                    if py < 9 - t:
                        continue
                    C = x & y
                    if ee[C] == 0 and pp[x] + pp[y] + ee[full] - ee[x] - ee[y] + base(t) <= 10:
                        continue
                    p = px + py
                    z = n - (x | y).bit_count()
                    r = hh[C].bit_count()
                    E = ee[full] - ee[x] - ee[y] + ee[C]
                    a0 = (x ^ C).bit_count()
                    b0 = (y ^ C).bit_count()
                    for c in range(
                        max(C.bit_count(), 2 + bool(r)),
                        min(t - 2 + px - a0, t - 2 + py - b0, base(t) + p + E - 1) + 1,
                    ):
                        amin = max(0, 7 - c, 2 - (t - 9 + py))
                        bmin = max(0, 7 - c, 2 - (t - 9 + px))
                        # possible smallest union sizes
                        amin = max(amin, (hh[x] & ~C).bit_count())
                        bmin = max(bmin, (hh[y] & ~C).bit_count())
                        kmin = max(amin + bmin, 10 - c)
                        for a in range(amin, kmin - bmin + 1):
                            b = kmin - a
                            j = (c, min(a, b), max(a, b), p, r, z, E)
                            tested += 1
                            if nominal(t, *j, cap):
                                continue

                            if cover_extras(t, c, a, b, p, r, E, cap, L, x, y):
                                continue
                            if r and cover_extras(t, c, a, b, p, 0, E, cap, L, x, y):
                                continue
                            sent += 1
                            retained.update(profile(L, x, y, c, a, b, px, py))
    print(
        "target",
        t,
        "size rows",
        tested,
        "detailed placements",
        sent,
        "profiles",
        len(retained),
        flush=True,
    )
    return sorted(retained)


def choose(s, k):
    for q in combinations(bits(s), k):
        yield sum(1 << j for j in q)


def profile(L, x, y, c, a, b, p, q):
    """Use marked endpoints first and fill the remaining slots by dummy vertices."""
    # All endpoints visible in their own side must be eligible. Others can be
    # replaced by fresh eligible vertices with no marks touching them.
    _, _, h = tests(L)
    C = x & y
    X = x ^ C
    Y = y ^ C
    Z = ((1 << len(L)) - 1) ^ (x | y)

    def variants(slot, side, seen):
        visible = side & h[seen]
        k = min(side.bit_count(), slot) - visible.bit_count()
        for u in choose(side ^ visible, k):
            yield visible | u

    edges = tuple(cliques(L, 2))
    for U in variants(a, X, x):
        for V in variants(b, Y, y):
            if a > b:
                U1, V1, u, v = V, U, b, a
            else:
                U1, V1, u, v = U, V, a, b
            block = (C, U1, V1, Z)
            sizes = (c, u, v, Z.bit_count())
            J = C | U1 | V1 | Z
            E = [e for e in edges if e & J == e]

            # Canonical edge set within each block.
            def options():
                for perm in product(*(permutations(bits(m)) for m in block)):
                    idx = {}
                    off = 0
                    for w, d in zip(perm, sizes):
                        idx.update({old: off + i for i, old in enumerate(w)})
                        off += d
                    yield tuple(sorted(sum(1 << idx[i] for i in bits(e)) for e in E))

            yield (*sizes, p + q, min(options()))


def check(t, cap, case, link_filter=False):
    c, a, b, z, p, marks = case
    C = (1 << c) - 1
    A = ((1 << a) - 1) << c
    B = ((1 << b) - 1) << (a + c)
    Z = ((1 << z) - 1) << (a + b + c)
    eligible = A | B | Z
    for e in marks:
        if e & C == e:
            eligible |= e
    n = c + a + b + z
    k = base(t) + p - c + z
    from pysat.solvers import Solver

    host = Solver(name="cadical195")

    def deny(*args):
        host.add_clause([-m for m in args])

    top = 0

    def var():
        nonlocal top
        top += 1
        return top

    edges = {e: var() for e in choose(A | B | C, 2) if not (e & A and e & B)}
    for e in marks:
        if e in edges:
            host.add_clause([edges[e]])
    demands = []
    for q in choose(C, 3):
        deny(*(edges[e] for e in choose(q, 2)))
    for e in choose(C, 2):
        demands.append((e, edges[e], (e,)))
    for S in (A | C, B | C):
        for q in choose(S, 4):
            deny(*(edges[e] for e in choose(q, 2)))
        for kq in (2, 3):
            for q in choose(S, kq):
                if q & C == q:
                    continue
                lit = var()
                E = tuple(choose(q, 2))
                for e in E:
                    host.add_clause([-lit, edges[e]])
                if kq == 2:
                    u, v = bits(q)
                    for w in bits(S ^ q):
                        deny(lit, edges[1 << w | 1 << u], edges[1 << w | 1 << v])
                demands.append((q, lit, E))
    if link_filter:
        require((c, a, b) == (4, 3, 3), "wrong link size")
        # Only when all eligible spokes occur in F. A link on eight vertices
        # must fit among the host edges, with all its prescribed marks red.
        for side in (A, B):
            core = side | C
            required = [e for e in marks if e & core == e]
            patterns = set()
            for L in graphs(8, 28, 2):
                if any(complete(L, r) for r in L):
                    continue
                fs = failed(L)
                if not fs:
                    continue
                E = list(cliques(L, 2))
                for other, w in enumerate(L):
                    if w.bit_count() != 4:
                        continue
                    for W in permutations(bits(w)):
                        for P in permutations(bits(255 ^ w ^ (1 << other))):
                            tr = dict(zip((*W, *P), bits(core)))
                            F = [
                                sum(1 << tr[i] for i in bits(e)) if not e >> other & 1 else 0
                                for e in E
                            ]
                            if any(m not in F for m in required):
                                continue
                            mask = sum(1 << F.index(m) for m in required)
                            if any(s & mask == mask for s in fs):
                                patterns.add(tuple(sorted(e for e in F if e)))
            opts = []
            for row in patterns:
                lit = var()
                for e in row:
                    host.add_clause([-lit, edges[e]])
                opts.append(lit)
            require(bool(opts), "no link candidates")
            host.add_clause(opts)

    # A red edge set on the retained vertices. Restrict it to actual edges
    # after choosing the graph; every hit clique retains its hitting edge.
    @lru_cache(None)
    def allowed(red):
        if len(red) > cap:
            return False
        a = [0] * n
        for e in red:
            u, v = bits(e)
            if a[u] & a[v]:
                return False
            a[u] |= 1 << v
            a[v] |= 1 << u
        if sum(bool(t) for t in a) > 8:
            return False
        return len(red) < 6 or not cyc6(a)

    sub = []
    for R in choose(eligible, k):
        old = frozenset(e for e in marks if e & R == e)
        rest = [(i, E) for q, i, E in demands if q & R == q and old.isdisjoint(E)]
        sub.append((R, old, rest))

    def solution(red, needed):
        if not allowed(red):
            return None
        for E in needed:
            if red.isdisjoint(E):
                for e in E:
                    tr = solution(red | {e}, needed)
                    if tr is not None:
                        return tr
                return None
        return red

    rounds = clauses = 0
    while host.solve():
        rounds += 1
        model = set(host.get_model())
        changed = False
        for R, old, rest in sub:
            needed = [E for i, E in rest if i in model]
            sr = solution(old, needed)
            if sr is None:
                continue
            # Make the cut stronger, trying edges before triangles.
            for i, E in rest:
                if sr.isdisjoint(E):
                    for e in E:
                        if allowed(sr | {e}):
                            sr = sr | {e}
                            break
            host.add_clause([i for i, E in rest if sr.isdisjoint(E)])
            clauses += 1
            changed = True
        if not changed:
            ans = [e for e, i in edges.items() if i in model]
            host.delete()
            return rounds, clauses, ans
        if rounds >= 10000:
            raise ValueError(case)
    host.delete()
    return rounds, clauses, None


def investigate(t, m0=7, cap=7):
    cases = enumerate_profiles(t, m0, cap)
    rounds = clauses = links = 0
    for case in cases:
        r, q, ans = check(t, cap, case)
        rounds += r
        clauses += q
        if ans is None:
            continue
        require(case[:3] == (4, 3, 3), ("unresolved profile", t, case, ans))
        links += 1
        # The profile of the first seven neighbours can be extended by one
        # more on either side, ignoring marks on the new vertex only if none
        # can possibly occur. All eight old endpoints are represented here.
        c, a, b, z, p, marks = case
        require(t == 10 and p == 6 and marks == (3, 20, 40, 132, 160, 264), 'unexpected profile')
        covered = 0
        for e in marks:
            # Count only visible marks, to exclude formal endpoints.
            if not (e & 112 and e & 896):
                covered |= e
        require(covered.bit_count() == 8 and not z, "an endpoint may be missing")
        enlarged = tuple((e & 127) + ((e & ~127) << 1) for e in marks)
        for larger in ((4, 4, 3, z, p, enlarged), (4, 3, 4, z, p, marks)):
            require(check(t, cap, larger)[2] is None, ("larger side", larger))
        require(check(t, cap, case, link_filter=True)[2] is None, ("actual links", case))
    print("cut rounds", rounds, "cuts", clauses, "link profiles", links, flush=True)


if __name__ == "__main__":
    endpoint_test()
    min_union()
    investigate(6)
    investigate(8)
    investigate(10, 6)
    print("Marked reduction verified.")
