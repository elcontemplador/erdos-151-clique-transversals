"""Revisión independiente de §§2.1, 2.2 y 3. Python estándar, sin archivos de entrada.

Desde marked ejecutar python3 -I -S -B audit/links70.py.
Usa eliminación de un vértice de grado MÁXIMO. Compacta únicamente si halla
una biyección explícita que conserva todas las aristas.
"""

from itertools import combinations as choose, permutations, product
from collections import defaultdict, Counter


def nodes(a):
    return range(len(a))


def es(a):
    return [(v, w) for v in nodes(a) for w in a[v] if v < w]


def ind(a, s):
    return all(w not in a[v] for v, w in choose(s, 2))


def reject(a):
    """Comprobar directamente los cuatro enunciados sobre los conjuntos independientes."""
    D = list(map(len, a))
    high = {i for i in nodes(a) if D[i] >= 3}
    triples = set()
    for r in range(4, min(len(a), 7) + 1):
        for q in choose(nodes(a), r):
            if not ind(a, q):
                continue
            h = high.intersection(q)
            if r >= 5 and r + len(h) >= 7:
                return True
            if r == 4:
                if len(h) == 4:
                    return True
                if len(h) == 3:
                    if max(D[i] for i in h) >= 4:
                        return True
                    triples.add(frozenset(h))
    return any(len(t & u) == 2 for t, u in choose(triples, 2))


def fingerprints(a):
    return [
        tuple(sorted((w in a[v], len(a[w]), len(a[v] & a[w])) for w in nodes(a))) for v in nodes(a)
    ]


def same(a, f, b, g):
    options = [[w for w in nodes(b) if f[v] == g[w]] for v in nodes(a)]
    labels = sorted(nodes(a), key=lambda v: len(options[v]))
    phi = {}

    def rec():
        if len(phi) == len(a):
            return True
        x = labels[len(phi)]
        for y in options[x]:
            if y not in phi.values() and all((s in a[x]) == (t in b[y]) for s, t in phi.items()):
                phi[x] = y
                if rec():
                    return True
                del phi[x]
        return False

    return rec()


def step(parents, prune):
    bins = defaultdict(list)
    for a in parents:
        x = len(a)
        oldmax = max(map(len, a), default=0)
        for d in range(oldmax, min(6 if prune else x, x) + 1):
            avail = [v for v in nodes(a) if len(a[v]) < d]
            for S in choose(avail, d):
                if not ind(a, S):
                    continue
                new = [a[v] | {x} if v in S else a[v] for v in nodes(a)] + [set(S)]
                f = fingerprints(new)
                bucket = bins[tuple(sorted(f))]
                if not any(same(new, f, b, g) for b, g in bucket):
                    bucket.append((new, f))
    all_new = [a for bucket in bins.values() for a, _ in bucket]
    return [a for a in all_new if not reject(a)] if prune else all_new


def failed(a):
    """En un enlace sin triángulos, las puntas de cada arista precisan
    colores de radio diferentes o un color opuesto al de la arista.
    Generar la unión de subcubos de coloraciones que sí se extienden.
    """
    E = es(a)
    uncovered = set(range(1 << len(E)))
    for t in product((False, True), repeat=len(a)):
        base = 0
        flexible = []
        for j, (u, v) in enumerate(E):
            if t[u] != t[v]:
                flexible.append(1 << j)
            elif not t[u]:
                base += 1 << j
        if len(flexible) == len(E):
            return []
        ok = [base]
        for x in flexible:
            ok += [r + x for r in ok]
        uncovered.difference_update(ok)
        if not uncovered:
            return []
    return [frozenset(e for j, e in enumerate(E) if r >> j & 1) for r in sorted(uncovered)]


def four_cycle(a):
    tested = 0
    for v in nodes(a):
        if len(a[v]) != 3:
            continue
        rest = set(nodes(a)) - {v} - a[v]
        for s in choose(rest, 2):
            t = rest.difference(s)
            if ind(a, s) and ind(a, t):
                tested += 1
                assert any(a[c].intersection(s) and a[c].intersection(t) for c in a[v])
    return tested


def five_at(a, v):
    ext = set(nodes(a)) - a[v] - {v}
    for q in choose(ext, 5):
        deg = sorted(len(a[w].intersection(q)) for w in q)
        if sum(deg) <= 6 or deg == [0, 2, 2, 2, 2]:
            return q
    raise AssertionError((a, v))


def four_in(a):
    assert any(ind(a, q) and sum(len(a[v]) >= 4 for v in q) >= 2 for q in choose(nodes(a), 4))


def check():
    parents = [[]]
    tight = []
    tests = 0
    pos = 0
    for n in range(1, 14):
        parents = step(parents, n > 8)
        if n <= 8:
            admissible = [a for a in parents if min(map(len, a)) >= 2]
            bad = [a for a in admissible if failed(a)]
            print("TF", n, len(parents), "min 2", len(admissible), "fallos", len(bad), flush=True)
            if n < 8:
                assert not bad
            else:
                tests = sum(four_cycle(a) for a in bad)
                parents = [a for a in parents if not reject(a)]
        if n < 8:
            continue
        possible = [a for a in parents if min(map(len, a)) >= 2]
        mx = max(len(es(a)) for a in possible)
        assert 2 * mx <= 3 * n
        saturating = [a for a in possible if 2 * len(es(a)) == 3 * n]
        states = []
        for a in saturating:
            ls = failed(a)
            if ls:
                states.append(len(ls))
                tight.append((a, ls))
                for v in nodes(a):
                    if len(a[v]) == 2:
                        pos += 1
                        five_at(a, v)
                if n == 10:
                    four_in(a)
        print(
            "h",
            n,
            "padres",
            len(parents),
            "min 2",
            len(possible),
            "máx e",
            mx,
            "igualdad",
            len(saturating),
            "fallos",
            sorted(states),
            flush=True,
        )
    print("Biparticiones C4 ordenadas", tests, "posiciones grado 2", pos, flush=True)
    assert Counter(len(a) for a, _ in tight) == {8: 2, 10: 3}
    return [(a, ls) for a, ls in tight if len(a) == 8]


def projection(a, red, w):
    return frozenset(i for i in a[w] if (min(i, w), max(i, w)) in red)


def extensions(a, boundary, w):
    """Probar las 2^7 elecciones de radios en el extremo ausente."""
    E = [e for e in es(a) if w not in e]
    V = set(nodes(a)) - {w}
    out = set()
    for r in range(len(V) + 1):
        for choice in choose(V, r):
            if all(len(set(e).intersection(choice)) + int(e in boundary) in (1, 2) for e in E):
                out.add(frozenset(a[w].intersection(choice)))
    return out


def transfer(final, need_nonempty):
    inventory = {h: set(ls) for h, (_, ls) in enumerate(final)}
    while inventory:
        print("transferencia", len(inventory), sum(map(len, inventory.values())), flush=True)
        candidates = defaultdict(list)
        todo = defaultdict(list)
        for h, states in inventory.items():
            a = final[h][0]
            for w in nodes(a):
                by_boundary = defaultdict(dict)
                for red in states:
                    boundary = frozenset(e for e in red if w not in e)
                    y = projection(a, red, w)
                    by_boundary[boundary][y] = red
                pages = tuple(sorted(a[w]))
                assert ind(a, pages)
                for boundary, lookup in by_boundary.items():
                    X = extensions(a, boundary, w)
                    todo[h, w].append((pages, X, lookup))
                    if X:
                        candidates[len(pages)].append((pages, X, set(lookup)))
        next_round = {}
        for h, states in inventory.items():
            a = final[h][0]
            survived = states.copy()
            for w in nodes(a):
                accepted = set()
                possible = False
                for pages, X, lookup in todo[h, w]:
                    if not X:
                        accepted.update(lookup.values())
                        continue
                    Y = set(lookup)
                    unsupported = Y.copy()
                    for other, XX, YY in candidates[len(pages)]:
                        if len(XX) > len(Y) or len(YY) < len(X):
                            continue
                        for order in permutations(pages):
                            phi = dict(zip(other, order))

                            def move(A):
                                return {frozenset(phi[z] for z in pat) for pat in A}

                            preimage = move(XX)
                            if preimage <= Y and X <= move(YY):
                                unsupported -= preimage
                                possible = True
                        if not unsupported:
                            break
                    accepted.update(lookup[y] for y in Y - unsupported)
                if need_nonempty and not possible:
                    survived.clear()
                    break
                survived &= accepted
            if survived:
                next_round[h] = survived
        if next_round == inventory:
            print("punto fijo no vacío")
            return False
        inventory = next_round
    print("transferencia 0 0", flush=True)
    return True


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O. These checks use assertions.")
    final = check()
    print("Con exigencia de testigo en cada raíz")
    assert transfer(final, True)
    print("Sin esa exigencia")
    assert transfer(final, False)
