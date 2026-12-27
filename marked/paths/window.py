"""Two ordinary centres in a minimum marked obstruction.
Boolean host clauses and a direct search for the retained vertices.
See PAIRS.md. Main entry point in profiles.py.
"""

from collections import defaultdict
from functools import lru_cache, reduce
from itertools import product
from operator import or_

from endpoints import EXCLUDED
from links13 import bits
from marks import base, choose, cyc6, require, subs
from pysat.solvers import Solver


def insert(host, var, H, c, A, B, marks, hook):
    """Both exclusive sets have their actual sizes. Existential D and colours in D-xy."""
    C = (1 << c) - 1
    x = 1 << (A | B | C).bit_length()
    y = x << 1

    def yes(*lits):
        host.add_clause(list(lits))

    def deny(*lits):
        yes(*(-v for v in lits))

    def both(*lits):
        z = var()
        for v in lits:
            yes(-z, v)
        yes(z, *(-v for v in lits))
        return z

    F = {}
    red = {}

    def new(e):
        F[e] = var()
        red[e] = var()
        yes(-red[e], F[e])

    for e in H:
        new(e)
        yes(-F[e], H[e])
        if e in marks:
            yes(red[e])
    if hook is not True:
        hook(host, var, H, F)
    for root, core in [(x, A | C), (y, B | C)]:
        for i in bits(core):
            new(root | 1 << i)
    top = var()
    yes(top)
    adm = {x: {q: var() for q in subs(C)}, y: {q: var() for q in subs(C)}}
    for root, opp, core in [(x, y, A | C), (y, x, B | C)]:
        L = core | opp
        mem = {1 << i: F[root | 1 << i] for i in bits(core)}
        mem[opp] = top
        # Degree at least eight.
        for q in choose(core, core.bit_count() - 6):
            yes(*(mem[1 << i] for i in bits(q)))
        adj = {}
        hot = {}
        cold = {}
        for e in choose(L, 2):
            u, v = (1 << i for i in bits(e))
            if e not in F:
                continue
            adj[e] = both(mem[u], mem[v], F[e])
            hot[e] = both(adj[e], red[e])
        # Every spoke of D has at least two common neighbours.
        for j in bits(L):
            v = 1 << j
            opts = [s for e, s in adj.items() if e & v]
            for i in range(len(opts)):
                yes(-mem[v], *opts[:i], *opts[i + 1 :])
            if not opts:
                yes(-mem[v])
        # Colour on D-xy is triangle-free, including the neighbourhood of
        # the root. It hits every maximal clique in D-xy by an edge.
        for e, h in hot.items():
            if e & opp:
                continue
            deny(h, *(red[root | 1 << i] for i in bits(e)))
        for q in choose(L, 3):
            es = list(choose(q, 2))
            if all(e in hot for e in es):
                deny(*(hot[e] for e in es))
        for e, h in adj.items():
            z = var()
            cold[e] = z
            yes(-z, h)
            yes(-z, -hot[e])
            more = []
            u, v = (1 << i for i in bits(e))
            for j in bits(L ^ e):
                w = 1 << j
                if (u | w) in adj and (v | w) in adj:
                    t = both(adj[u | w], adj[v | w])
                    deny(z, t)
                    if w != opp:
                        more.append(t)
            if not e & opp:
                yes(-h, hot[e], red[root | u], red[root | v], *more)
        for q in choose(L, 3):
            es = list(choose(q, 2))
            if any(e not in adj for e in es):
                continue
            # The host link has no K4.
            cold[q] = both(*(adj[e] for e in es), *(-hot[e] for e in es))
            if not q & opp:
                yes(-cold[q], *(red[root | 1 << i] for i in bits(q)))
        # A weakly legal set of spokes on the side is admissible on the page.
        for s in subs(core):
            yes(
                *(v for e, v in hot.items() if e & s == e),
                *(v for q, v in cold.items() if not q & (s | opp)),
                adm[root][s & C],
            )
        # Every assignment of root spokes must fail.
        for s in subs(L):
            yes(
                *(v for e, v in hot.items() if e & s == e),
                *(v for q, v in cold.items() if not q & s),
            )

    # There is no pair of spoke assignments that can be joined.
    common = {1 << i: both(F[x | 1 << i], F[y | 1 << i]) for i in bits(C)}
    page = {}
    for e in choose(C, 2):
        a, b = (1 << i for i in bits(e))
        page[e] = both(common[a], common[b], F[e], -red[e])
    for u, shared in common.items():
        page[u] = var()
        yes(-page[u], shared)
        for v, other in common.items():
            if u != v:
                deny(page[u], other, F[u | v])
    for s, a in adm[x].items():
        for t, b in adm[y].items():
            yes(-a, -b, *(common[1 << i] for i in bits(s & t)))
            yes(-a, -b, *(j for e, j in page.items() if not e & (s | t)))


def verify8(t, cap, case, link_filter=False):
    c, a, b, z, p, marks = case
    C = (1 << c) - 1
    A = ((1 << a) - 1) << c
    B = ((1 << b) - 1) << (a + c)
    Z = ((1 << z) - 1) << (a + b + c)
    eligible = A | B | Z | C
    n = c + a + b + z
    k = base(t) + p - c + z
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
        insert(host, var, edges, c, A, B, marks, link_filter)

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
        if len(red) == 8:
            deg = tuple(sorted(q.bit_count() for q in a if q))
            if deg in EXCLUDED:
                return False
        return len(red) < 6 or not cyc6(a)

    # A common point may be retained when it extends the triangle.
    extend = {}
    for w in bits(C):
        lit = var()
        E = [v for u, v in edges.items() if u >> w & 1 and u & C == u]
        for j in E:
            host.add_clause([-j, lit])
        host.add_clause(E + [-lit])
        extend[w] = lit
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
            ext = [extend[w] for w in bits(R & C)]
            if any(x not in model for x in ext):
                continue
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
            host.add_clause([-x for x in ext] + [i for i, E in rest if sr.isdisjoint(E)])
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


def labelings(g, E):
    adj = defaultdict(list)
    for e in E:
        i, j = bits(e)
        adj[i].append(j)
        adj[j].append(i)
    paths = []
    for i in adj:
        if len(adj[i]) != 1:
            continue
        L = [i]
        while True:
            nxt = [u for u in adj[L[-1]] if u not in L]
            if not nxt:
                break
            require(len(nxt) == 1, "not a path")
            L.append(nxt[0])
        paths.append(tuple(L))
    for L in product(*[[p for p in paths if len(p) == int(t)] for t in g]):
        flat = sum(L, ())
        if len(set(flat)) == len(flat):
            yield flat


def index(g, ks):
    result = defaultdict(set)
    for c, a, b, z, p, marks in ks:
        require(c + a == c + b == 7, "room")
        C = (1 << c) - 1
        A = ((1 << a) - 1) << c
        B = ((1 << b) - 1) << (c + a)
        require(C & reduce(or_, marks) == C, "unmarked common")
        for seq in labelings(g, marks):

            def re(mask, seq=seq):
                return sum(1 << j for j, v in enumerate(seq) if mask >> v & 1)

            for D in (C | A, C | B):
                result[re(D)].add(re(C))
    return result


def byside(g, k, db):
    c, a, b, _z, _p, marks = k
    C = (1 << c) - 1
    A = ((1 << a) - 1) << c
    B = ((1 << b) - 1) << (c + a)
    seq = next(labelings(g, marks))

    def re(mask):
        return sum(1 << j for j, v in enumerate(seq) if mask >> v & 1)

    def back(mask):
        return sum(1 << seq[i] for i in bits(mask))

    for S in (A | C, B | C):
        placed = reduce(or_, marks) & S
        forced = C | reduce(or_, (e for e in marks if e & S == e), 0)
        elig = {back(v) for v in db[re(S)]}
        require(C in elig and not forced & ~placed, "placement")
        yield S, forced, placed, elig


def check(g, k, db, extra=0):
    sets = list(byside(g, k, db))

    def hook(host, var, H, F):
        for S, forced, placed, elig in sets:
            require(not (placed & extra & forced), "optional")
            omit = S & (~placed | extra)
            for i in bits(omit):
                w = 1 << i
                tr = []
                for T in elig:
                    if T & omit:
                        continue
                    y = var()
                    tr.append(y)
                    for j in bits(S ^ w):
                        e = w | 1 << j
                        host.add_clause([-y, F[e] if T >> j & 1 else -H[e]])
                host.add_clause(tr)

    return verify8(10, 8, k, hook)


def narrow(g, rows):
    """Common marker labels for every other ordinary neighbour."""
    if not rows:
        return []
    require(g in ("433", "442"), ("unexpected special case", g))
    full = []
    for k in rows:
        c, a, b, z, _p, marks = k
        C = (1 << c) - 1
        require(c + a == c + b == 7, "full sides")
        require(
            reduce(or_, marks).bit_count() == 10 and next(labelings(g, marks), None),
            "complete marking",
        )
        if g == "442":
            for perm in labelings(g, marks):
                require(max(perm[-2:]) < c, "the marked P2 must be common")
            # Any ordinary triangle together with this fixed marked edge
            # would give a 5-clique in the host.
            if C & ~reduce(or_, marks):
                continue
        full.append(k)

    db = index(g, full)
    last = []
    for k in full:
        if check(g, k, db)[2] is None:
            continue
        c, a, b, z, _p, marks = k
        require(g == "442" and c == 4 and not z, "expected isolated pair")
        # An optional endpoint replaced in a side by a real unmarked
        # point gives another ordinary neighbour. Rule this out as well.
        optional = reduce(or_, (placed ^ forced for S, forced, placed, es in byside(g, k, db)))
        for s in subs(optional):
            if s:
                require(check(g, k, db, s)[2] is None, ("replacement", k, s))
        last.append(k)
    return last
