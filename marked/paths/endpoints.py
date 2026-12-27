"""Markings on eight or ten points in graphs with no 5-clique.
See PAIRS.md. Run from any directory with Python 3.10+ and python-sat.
"""

import sys
from itertools import combinations as choose
from pathlib import Path

from pysat.solvers import Solver

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import marks as old
from links13 import bits, cliques, graphs

CASES = ("8", "54", "522", "333", "432", "433", "442", "22222")
CYCLE = "6"
EXCLUDED = {(1, 1, 2, 2, 2, 2, 3, 3), (1, 2, 2, 2, 2, 2, 2, 3)}


def sites(g):
    n, M = motif(g)
    L = [0] * n
    if g == CYCLE:
        M.append((0, n - 1))
    for i, j in M:
        L[i] |= 1 << j
        L[j] |= 1 << i
    return tuple(L)


def motif(spec):
    # Each digit is one disjoint path of that order.
    n = sum(map(int, spec))
    edges = []
    p = 0
    for h in map(int, spec):
        edges.extend((p + i, p + i + 1) for i in range(h - 1))
        p += h
    return n, edges


def endpoint_search(n, marks, S, C, banned=()):
    W = range(n)
    E = list(choose(W, 2))
    ids = {e: k + 1 for k, e in enumerate(E)}
    img = {e: 1 << k for k, e in enumerate(E)}
    red = sum(img[e] for e in marks)

    def pro(i, j):
        return ids[min(i, j), max(i, j)]

    # Each forbidden chord would give two marks of one reserve in a triangle.
    for i, j in banned:
        S.add_clause([-pro(i, j)])
    var = len(E)
    for e in marks:
        S.add_clause([ids[e]])
    for q in choose(W, 5):
        S.add_clause([-ids[e] for e in choose(q, 2)])
    for u, v in E:
        if (u, v) in marks:
            continue
        nodes = []
        for i, j in choose([k for k in W if k not in (u, v)], 2):
            var += 1
            nodes.append(var)
            for e in (pro(u, i), pro(v, i), pro(u, j), pro(v, j), -pro(i, j)):
                S.add_clause([-var, e])
        S.add_clause([-ids[u, v]] + nodes)
    tri = [sum(img[e] for e in choose(q, 2)) for q in choose(W, 3)]
    want = []
    for k in (3, 4):
        for q in choose(W, k):
            m = sum(img[e] for e in choose(q, 2))
            if m & red:
                continue
            var += 1
            for e in choose(q, 2):
                S.add_clause([-var, ids[e]])
            if k == 3:
                for i in W:
                    if i not in q:
                        S.add_clause([-var] + [-pro(i, j) for j in q])
            want.append((m, var))
    for e in E:
        if e not in marks:
            S.add_clause([-ids[e]] + [lit for m, lit in want if m & img[e]])
    # Force at least one demand in the counterexample.
    S.add_clause([lit for m, lit in want])
    for q in choose(W, 3):
        C.add_clause([-ids[e] for e in choose(q, 2)])
    for e in marks:
        C.add_clause([ids[e]])
    for k in range(1, 150001):
        if not S.solve():
            return ("pass", k)
        model = set(S.get_model())
        test = var + k
        for m, lit in want:
            if lit in model:
                C.add_clause([-test] + [ids[e] for e in E if m & img[e]])
        if not C.solve([test]):
            return ("fail", k, [e for e in E if ids[e] in model])
        a = set(C.get_model())
        sol = sum(img[e] for e in E if ids[e] in a)
        # Greedily add edges that preserve the absence of red triangles.
        weights = {e: 0 for e in E}
        for m, lit in want:
            if sol & m:
                continue
            for e in E:
                if img[e] & m:
                    weights[e] += 1
        for e in sorted(E, key=weights.get, reverse=True):
            t = sol | img[e]
            if all((t & p) != p for p in tri):
                sol = t
        S.add_clause([lit for m, lit in want if not m & sol])
        C.add_clause([-test])
    return ("limit",)


def check_endpoints(n, m, banned=()):
    with Solver(name="cadical195") as S, Solver(name="cadical195") as C:
        status = endpoint_search(n, m, S, C, banned)
    old.require(status[0] == "pass", ("endpoints", n, m, status))
    return status[1] - 1


def level_eight():
    extra = 0
    for n in range(2, 9):
        for graph in sorted(graphs(n, 8, 1)):
            deg = tuple(sorted(q.bit_count() for q in graph))
            if sum(deg) != 16 or deg in EXCLUDED:
                continue
            if any(cliques(graph, 3)) or old.cyc6(graph):
                continue
            m = [tuple(bits(e)) for e in cliques(graph, 2)]
            check_endpoints(n, m)
            extra += 1
    print("extra eight-edge inputs", extra, flush=True)
    old.require(extra == 44, "extra inputs")

    # Pass to six points with the original cap of seven marks. At
    # level eight run the size tests even on the two excluded sequences.
    return old.enumerate_profiles(8, 8, 7)


def level_ten():
    for g in CASES:
        count = check_endpoints(*motif(g))
        print("level 10, endpoints", g, "cuts", count, flush=True)


if __name__ == "__main__":
    level_ten()
