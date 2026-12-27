"""Revisión de los solapamientos por las siete regiones de Venn.
Desde marked ejecutar python3 -I -S -B audit/venn70.py.
Solo biblioteca estándar. Los tres soportes y sus regiones están etiquetados.
"""

from itertools import combinations as choose, permutations, product
from collections import Counter


SPECIAL = {"8", "54", "522", "333", "432", "442", "22222"}


def regions():
    for z, ab, ac, bc in product(range(5), repeat=4):
        sizes = (4 - z - ab - ac, 4 - z - ab - bc, 4 - z - ac - bc, ab, ac, bc, z)
        if min(sizes) < 0:
            continue
        parts = []
        total = 0
        for length in sizes:
            parts.append(frozenset(range(total, total + length)))
            total += length
        a, b, c, u, v, w, t = parts
        yield (a | u | v | t, b | u | w | t, c | v | w | t)


def pair(i, j):
    return (min(i, j), max(i, j))


def types(S):
    pairs = set(choose(sorted(S), 2))
    out = set()
    for i, j, k, l in permutations(S):
        matching = frozenset([pair(i, j), pair(k, l)])
        out.add(matching)
        out.add(matching | {pair(j, k)})
    assert len(out) == 15
    return [(e, pairs - e) for e in out]


def classify(E, known):
    adj = {}
    for i, j in E:
        adj.setdefault(i, set()).add(j)
        adj.setdefault(j, set()).add(i)
    if any(adj[i] & adj[j] for i, j in E):
        return None
    comps = []
    todo = set(adj)
    while todo:
        c = {todo.pop()}
        while True:
            nxt = c.union(*(adj[v] for v in c))
            if c == nxt:
                break
            c = nxt
        todo -= c
        comps.append(c)
    if len(E) <= 6 and len(adj) <= 8:
        if len(E) == len(adj) == 6 and len(comps) == 1 and all(len(n) == 2 for n in adj.values()):
            return None
        return "base"
    if any(len(n) > 2 for n in adj.values()):
        return None
    if any(sum(len(adj[v]) == 1 for v in q) != 2 for q in comps):
        return None
    code = "".join(str(r) for r in sorted(map(len, comps), reverse=True))
    if code not in SPECIAL:
        return None
    if len(adj) == 10 and any(pair(*n) not in known for n in adj.values() if len(n) == 2):
        return None
    return code


def test():
    counts = Counter()
    schemes = 0
    for triple in regions():
        schemes += 1
        A, B, C = triple
        U = A | B | C
        exceptional = A ^ B == C and len(U) == 6 and len(A & B) == len(B & C) == len(C & A) == 2
        for (x, xx), (y, yy), (z, zz) in product(*(types(S) for S in triple)):
            edges, nonedges = x | y | z, xx | yy | zz
            if edges & nonedges:
                continue
            # Un K4 supone que sus cuatro vértices tienen grado al menos tres.
            degrees = Counter(v for e in edges for v in e)
            high = sorted(i for i in U if degrees[i] >= 3)
            if any(set(choose(q, 2)) <= edges for q in choose(high, 4)):
                continue
            reasons = set()
            for i in U:
                T = [e for e in edges if i not in e]
                code = classify(T, nonedges)
                if code == "base":
                    reasons = {"base"}
                    break
                if code is not None:
                    reasons.add(code)
            if not reasons:
                assert exceptional, (triple, edges)
            counts[tuple(sorted(reasons))] += 1
    print("Venn", schemes, "casos", sum(counts.values()), "pendientes excepcionales", counts[()])
    assert (schemes, sum(counts.values()), counts[()]) == (81, 79262, 152)
    for k in sorted(counts, key=lambda x: (len(x), x)):
        print(k, counts[k])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O. These checks use assertions.")
    test()
